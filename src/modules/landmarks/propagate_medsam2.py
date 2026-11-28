"""MedSAM2-based zone propagation for landmark contours.

Takes a contour annotation on one frame, converts to mask, propagates
through MedSAM2 across all frames, extracts contours from result masks.
Tracks progress for frontend polling.
"""

import base64
import io
import logging
import threading
import time
from typing import Any

import cv2
import httpx
import numpy as np
from PIL import Image

from src.modules.landmarks import preview_cache

logger = logging.getLogger(__name__)

MEDSAM2_URL = "http://10.0.0.73:9473"
BATCH_SIZE = 32

# Propagation job tracking
_jobs: dict[str, dict[str, Any]] = {}
_jobs_lock = threading.Lock()


def _set_job(job_id: str, **kwargs: Any) -> None:
    """Update job status thread-safely."""
    with _jobs_lock:
        if job_id not in _jobs:
            _jobs[job_id] = {}
        _jobs[job_id].update(kwargs)


def get_job_status(job_id: str) -> dict[str, Any]:
    """Get propagation job status.

    Args:
        job_id: Job identifier (acq_id:lm_id).

    Returns:
        Dict with status, progress, frames processed, results.
    """
    with _jobs_lock:
        job = dict(_jobs.get(job_id, {}))
    status = job.get("status", "idle")
    done = job.get("done", 0)
    total = job.get("total", 0)
    pct = round(100 * done / total, 1) if total > 0 else 0
    elapsed = round(time.monotonic() - job["start"], 1) if "start" in job else 0
    return {
        "status": status,
        "done": done,
        "total": total,
        "pct": pct,
        "elapsed_s": elapsed,
        "current_frame": job.get("current_frame", 0),
        "error": job.get("error"),
        "results_count": len(job.get("results", {})),
    }


def _contour_to_mask(contour: list[list[int]], img_w: int, img_h: int) -> np.ndarray:
    """Convert contour polygon to binary mask.

    Args:
        contour: List of [x, y] points.
        img_w: Image width.
        img_h: Image height.

    Returns:
        Binary mask (H, W) uint8.
    """
    mask = np.zeros((img_h, img_w), dtype=np.uint8)
    pts = np.array(contour, dtype=np.int32).reshape((-1, 1, 2))
    cv2.fillPoly(mask, [pts], 255)
    return mask


def _mask_to_png_b64(mask: np.ndarray) -> str:
    """Encode binary mask as PNG base64.

    Args:
        mask: Binary mask (H, W) uint8.

    Returns:
        Base64-encoded PNG string.
    """
    pil = Image.fromarray(mask, "L")
    buf = io.BytesIO()
    pil.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()


def _mask_to_contour(mask_data: str, mask_format: str = "png") -> dict[str, Any] | None:
    """Extract contour from a MedSAM2 result mask.

    Args:
        mask_data: Base64 PNG or RLE encoded mask.
        mask_format: "png" or "rle".

    Returns:
        Dict with contour points, area, centroid — or None.
    """
    if mask_format == "rle":
        binary = _decode_rle(mask_data)
    else:
        raw = base64.b64decode(mask_data)
        pil = Image.open(io.BytesIO(raw)).convert("L")
        binary = np.array(pil)

    if binary is None:
        return None

    _, thresh = cv2.threshold(binary, 127, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None

    largest = max(contours, key=cv2.contourArea)
    area = float(cv2.contourArea(largest))
    if area < 10:
        return None

    # Simplify
    epsilon = 0.002 * cv2.arcLength(largest, True)
    approx = cv2.approxPolyDP(largest, epsilon, True)
    if len(approx) > 50:
        epsilon = 0.004 * cv2.arcLength(largest, True)
        approx = cv2.approxPolyDP(largest, epsilon, True)

    points = [[int(p[0][0]), int(p[0][1])] for p in approx]

    M = cv2.moments(largest)
    cx = int(M["m10"] / M["m00"]) if M["m00"] > 0 else 0
    cy = int(M["m01"] / M["m00"]) if M["m00"] > 0 else 0

    return {
        "contour": points,
        "area_px": round(area, 1),
        "cx": cx,
        "cy": cy,
        "occluded": False,
    }


def _decode_rle(rle_data: Any) -> np.ndarray | None:
    """Decode RLE mask from MedSAM2 format.

    Args:
        rle_data: RLE dict with counts and size.

    Returns:
        Binary mask array or None.
    """
    if not isinstance(rle_data, dict):
        return None
    counts = rle_data.get("counts", [])
    size = rle_data.get("size", [0, 0])
    if not counts or not size:
        return None
    h, w = size
    mask = np.zeros(h * w, dtype=np.uint8)
    pos = 0
    for i, c in enumerate(counts):
        if i % 2 == 1:
            mask[pos : pos + c] = 255
        pos += c
    return mask.reshape((h, w), order="F")


def _run_propagation(
    job_id: str,
    acq_id: str,
    lm_id: str,
    seed_frame: int,
    contour: list[list[int]],
    total_frames: int,
    img_size: tuple[int, int],
) -> None:
    """Background worker: propagate contour through MedSAM2.

    Args:
        job_id: Job identifier.
        acq_id: Acquisition identifier.
        lm_id: Landmark identifier.
        seed_frame: Frame index of the seed annotation.
        contour: Seed contour points [[x,y], ...].
        total_frames: Total frames in acquisition.
        img_size: (width, height) of images.
    """
    img_w, img_h = img_size
    results: dict[int, dict[str, Any]] = {}

    # Convert contour to seed mask
    seed_mask = _contour_to_mask(contour, img_w, img_h)
    seed_mask_b64 = _mask_to_png_b64(seed_mask)

    # Store seed
    seed_area = float(cv2.contourArea(np.array(contour, dtype=np.int32)))
    results[seed_frame] = {
        "contour": contour,
        "area_px": seed_area,
        "cx": int(np.mean([p[0] for p in contour])),
        "cy": int(np.mean([p[1] for p in contour])),
        "occluded": False,
        "confidence": 1.0,
        "drift": 0.0,
    }
    _set_job(job_id, done=1, results=results, seed_area=seed_area)

    try:
        with httpx.Client(timeout=300.0) as client:
            # Propagate forward then backward
            for direction in (1, -1):
                current_idx = seed_frame
                current_mask_b64 = seed_mask_b64

                while True:
                    # Build batch
                    if direction == 1:
                        end = min(total_frames - 1, current_idx + BATCH_SIZE - 1)
                        indices = list(range(current_idx, end + 1))
                    else:
                        end = max(0, current_idx - BATCH_SIZE + 1)
                        indices = list(range(current_idx, end - 1, -1))

                    if len(indices) <= 1:
                        break

                    # Load frames as base64 JPEG (retry on miss)
                    frames_b64 = []
                    batch_ok = True
                    for idx in indices:
                        frame_bytes = preview_cache.fetch_frame(acq_id, idx)
                        if frame_bytes is None:
                            # Retry once with longer timeout
                            import time as _t

                            _t.sleep(0.5)
                            frame_bytes = preview_cache.fetch_frame(acq_id, idx)
                        if frame_bytes is None:
                            logger.warning("Skipping missing frame %d", idx)
                            batch_ok = False
                            break
                        frames_b64.append(base64.b64encode(frame_bytes).decode())

                    if not batch_ok or len(frames_b64) < 2:
                        # Skip batch but don't stop — try next batch
                        current_idx = indices[-1]
                        if (direction == 1 and current_idx >= total_frames - 1) or (
                            direction == -1 and current_idx <= 0
                        ):
                            break
                        continue

                    _set_job(job_id, current_frame=indices[-1])

                    # Call MedSAM2
                    resp = client.post(
                        f"{MEDSAM2_URL}/propagate",
                        json={
                            "frames": frames_b64,
                            "seed_frame_idx": 0,
                            "seed_mask": current_mask_b64,
                            "score_threshold": 0.0,
                            "mask_format": "png",
                        },
                    )
                    if resp.status_code != 200:
                        raise RuntimeError(f"MedSAM2 error: {resp.text[:200]}")

                    data = resp.json()
                    masks = data.get("masks", [])
                    mask_fmt = data.get("mask_format", "png")
                    fps = data.get("fps", 0)
                    logger.info(
                        "Batch %d frames dir=%+d: %.1f fps",
                        len(masks),
                        direction,
                        fps,
                    )

                    # Extract contours from masks + detect occlusion
                    for i, (frame_idx, mask_data) in enumerate(zip(indices, masks)):
                        if frame_idx == seed_frame:
                            continue
                        result = _mask_to_contour(mask_data, mask_fmt)
                        if result:
                            # Compute drift vs seed area
                            drift = abs(result["area_px"] - seed_area) / seed_area if seed_area > 0 else 0
                            result["drift"] = round(drift, 3)
                            # Occluded if area drops below 25% of seed
                            if result["area_px"] < seed_area * 0.25:
                                result["occluded"] = True
                                result["confidence"] = 0.0
                            else:
                                result["confidence"] = round(max(0, 1.0 - drift), 2)
                            results[frame_idx] = result
                        else:
                            # No contour detected → occluded
                            results[frame_idx] = {
                                "contour": [],
                                "area_px": 0,
                                "cx": 0,
                                "cy": 0,
                                "occluded": True,
                                "confidence": 0.0,
                                "drift": 1.0,
                            }

                    done = len(results)
                    _set_job(job_id, done=done, results=results)

                    # Check cancelled
                    with _jobs_lock:
                        if _jobs.get(job_id, {}).get("status") == "cancelled":
                            return

                    # Prepare next batch
                    if masks:
                        last_mask = masks[-1]
                        if mask_fmt == "rle":
                            binary = _decode_rle(last_mask)
                            if binary is not None:
                                current_mask_b64 = _mask_to_png_b64(binary)
                        else:
                            current_mask_b64 = last_mask
                    current_idx = indices[-1]

                    if (direction == 1 and current_idx >= total_frames - 1) or (direction == -1 and current_idx <= 0):
                        break

        _set_job(job_id, status="ready", done=len(results), results=results)

    except Exception as e:
        logger.error("MedSAM2 propagation failed: %s", e)
        _set_job(job_id, status="error", error=str(e), results=results)


def start_propagation(
    acq_id: str,
    lm_id: str,
    seed_frame: int,
    contour: list[list[int]],
    total_frames: int,
    img_size: tuple[int, int] = (448, 448),
) -> dict[str, Any]:
    """Start MedSAM2 propagation for a zone landmark.

    Args:
        acq_id: Acquisition identifier.
        lm_id: Landmark identifier.
        seed_frame: Seed frame index.
        contour: Seed contour [[x,y], ...].
        total_frames: Total frames.
        img_size: Image dimensions.

    Returns:
        Job status dict.
    """
    job_id = f"{acq_id}:{lm_id}"
    st = get_job_status(job_id)
    if st["status"] == "running":
        return st

    _set_job(
        job_id,
        status="running",
        done=0,
        total=total_frames,
        start=time.monotonic(),
        error=None,
        results={},
        current_frame=seed_frame,
    )

    threading.Thread(
        target=_run_propagation,
        args=(job_id, acq_id, lm_id, seed_frame, contour, total_frames, img_size),
        name=f"medsam2-prop-{acq_id[:16]}-{lm_id[:16]}",
        daemon=True,
    ).start()
    return get_job_status(job_id)


def get_propagated_contour(
    acq_id: str,
    lm_id: str,
    frame_idx: int,
) -> dict[str, Any] | None:
    """Get the propagated contour for a specific frame.

    Args:
        acq_id: Acquisition identifier.
        lm_id: Landmark identifier.
        frame_idx: Frame index.

    Returns:
        Contour data or None.
    """
    job_id = f"{acq_id}:{lm_id}"
    with _jobs_lock:
        job = _jobs.get(job_id, {})
    results = job.get("results", {})
    return results.get(frame_idx)
