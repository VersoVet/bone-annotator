"""Disk-based JPEG preview cache stored inside BoneStore acquisitions.

Caches frame previews as JPEG inside each acquisition directory
({acq_path}/preview_cache/00000.jpg). This makes the cache available
to all skills that access BoneStore (bone-rotation, bone-3d, bone-metrics).
"""

import logging
import threading
import time
from pathlib import Path
from typing import Any

import httpx

from src.modules.bonestore.service import BONESTORE_ROOT, find_acquisition

logger = logging.getLogger(__name__)

CACHE_DIR_NAME = "preview_cache"
ROTATION_URL = "http://10.0.0.59:9474"
MAX_WORKERS = 8

# Job tracking
_jobs: dict[str, dict[str, Any]] = {}
_jobs_lock = threading.Lock()


def cache_dir(acq_id: str) -> Path | None:
    """Return preview cache directory inside the acquisition.

    Args:
        acq_id: Acquisition identifier.

    Returns:
        Path to cache directory, or None if acquisition not found.
    """
    acq_path = find_acquisition(BONESTORE_ROOT, acq_id)
    if acq_path is None:
        return None
    return acq_path / CACHE_DIR_NAME


def cached_path(acq_id: str, index: int) -> Path | None:
    """Return path to cached frame file.

    Args:
        acq_id: Acquisition identifier.
        index: Frame index.

    Returns:
        Path to JPEG file (may not exist yet), or None.
    """
    d = cache_dir(acq_id)
    if d is None:
        return None
    return d / f"{index:05d}.jpg"


def get_cached_frame(acq_id: str, index: int) -> bytes | None:
    """Read cached frame if it exists.

    Args:
        acq_id: Acquisition identifier.
        index: Frame index.

    Returns:
        JPEG bytes or None if not cached.
    """
    p = cached_path(acq_id, index)
    if p is not None and p.is_file() and p.stat().st_size > 0:
        return p.read_bytes()
    return None


def write_cached_frame(acq_id: str, index: int, data: bytes) -> None:
    """Write frame to cache atomically.

    Args:
        acq_id: Acquisition identifier.
        index: Frame index.
        data: JPEG bytes.
    """
    d = cache_dir(acq_id)
    if d is None:
        return
    d.mkdir(parents=True, exist_ok=True)
    dst = d / f"{index:05d}.jpg"
    tmp = d / f"{index:05d}.jpg.tmp"
    tmp.write_bytes(data)
    tmp.replace(dst)


def fetch_frame(acq_id: str, index: int) -> bytes | None:
    """Fetch frame from bone-rotation and cache it.

    Args:
        acq_id: Acquisition identifier.
        index: Frame index.

    Returns:
        JPEG bytes or None on failure.
    """
    cached = get_cached_frame(acq_id, index)
    if cached:
        return cached
    try:
        with httpx.Client(timeout=10.0) as client:
            resp = client.get(
                f"{ROTATION_URL}/api/calibration/{acq_id}/frame/{index}",
            )
            if resp.status_code == 200:
                data = resp.content
                write_cached_frame(acq_id, index, data)
                return data
    except Exception as e:
        logger.warning("Failed to fetch frame %s/%d: %s", acq_id, index, e)
    return None


def cache_count(acq_id: str) -> int:
    """Count cached frames for an acquisition.

    Args:
        acq_id: Acquisition identifier.

    Returns:
        Number of cached JPEG files.
    """
    d = cache_dir(acq_id)
    if d is None or not d.exists():
        return 0
    return sum(1 for f in d.iterdir() if f.suffix == ".jpg" and f.stat().st_size > 0)


# === PREFETCH JOBS ===


def _set_job(acq_id: str, **kwargs: Any) -> None:
    """Update job status thread-safely."""
    with _jobs_lock:
        if acq_id not in _jobs:
            _jobs[acq_id] = {}
        _jobs[acq_id].update(kwargs)


def job_status(acq_id: str) -> dict[str, Any]:
    """Get prefetch job status.

    Args:
        acq_id: Acquisition identifier.

    Returns:
        Dict with status, done, total, pct, elapsed_s.
    """
    with _jobs_lock:
        job = _jobs.get(acq_id, {})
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
        "error": job.get("error"),
    }


def _run_prefetch(acq_id: str, total_frames: int) -> None:
    """Background worker: fetch and cache all frames for an acquisition.

    Args:
        acq_id: Acquisition identifier.
        total_frames: Total number of frames.
    """
    from concurrent.futures import ThreadPoolExecutor, as_completed

    done = 0
    _set_job(acq_id, total=total_frames, done=0)

    # Find missing frames
    missing = []
    for i in range(total_frames):
        if get_cached_frame(acq_id, i) is None:
            missing.append(i)
        else:
            done += 1
    _set_job(acq_id, done=done)

    if not missing:
        _set_job(acq_id, status="ready", done=total_frames)
        return

    def fetch_one(idx: int) -> bool:
        """Fetch a single frame."""
        try:
            with httpx.Client(timeout=15.0) as client:
                resp = client.get(
                    f"{ROTATION_URL}/api/calibration/{acq_id}/frame/{idx}",
                )
                if resp.status_code == 200 and len(resp.content) > 100:
                    write_cached_frame(acq_id, idx, resp.content)
                    return True
        except Exception:
            pass
        return False

    try:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futures = {pool.submit(fetch_one, idx): idx for idx in missing}
            for future in as_completed(futures):
                if future.result():
                    done += 1
                _set_job(acq_id, done=done)
                with _jobs_lock:
                    if _jobs.get(acq_id, {}).get("status") == "cancelled":
                        return
        _set_job(acq_id, status="ready", done=done)
    except Exception as e:
        logger.error("Prefetch failed for %s: %s", acq_id, e)
        _set_job(acq_id, status="error", error=str(e))


def start_prefetch(acq_id: str, total_frames: int) -> dict[str, Any]:
    """Start background prefetch for an acquisition.

    Args:
        acq_id: Acquisition identifier.
        total_frames: Total number of frames.

    Returns:
        Current job status.
    """
    st = job_status(acq_id)
    if st["status"] in ("running", "ready"):
        return st

    _set_job(
        acq_id,
        status="running",
        done=0,
        total=total_frames,
        start=time.monotonic(),
        error=None,
    )

    threading.Thread(
        target=_run_prefetch,
        args=(acq_id, total_frames),
        name=f"lm-prefetch-{acq_id[:24]}",
        daemon=True,
    ).start()
    return job_status(acq_id)
