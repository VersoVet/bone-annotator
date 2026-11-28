"""Landmark 2D annotation service: CRUD and elliptical propagation.

Handles loading/saving landmarks from BoneStore and propagating
key-view annotations to all frames via ellipse fitting.
"""

import json
import logging
from pathlib import Path
from typing import Any

import numpy as np
from scipy.optimize import least_squares

from src.modules.bonestore.service import BONESTORE_ROOT, find_acquisition
from src.modules.landmarks.catalog import get_catalog, get_landmark_ids

logger = logging.getLogger(__name__)

LANDMARKS_FILE = "landmarks_2d.json"


def _acq_path(acq_id: str) -> Path | None:
    """Resolve acquisition directory path.

    Args:
        acq_id: Acquisition identifier.

    Returns:
        Path to acquisition directory or None.
    """
    return find_acquisition(BONESTORE_ROOT, acq_id)


def load_annotations(acq_id: str) -> dict[str, Any] | None:
    """Load landmark annotations from BoneStore.

    Args:
        acq_id: Acquisition identifier.

    Returns:
        Annotation data dict or None if not found.
    """
    acq_dir = _acq_path(acq_id)
    if acq_dir is None:
        return None
    lm_path = acq_dir / LANDMARKS_FILE
    if not lm_path.exists():
        return None
    try:
        with lm_path.open() as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        logger.error("Failed to load landmarks for %s: %s", acq_id, e)
        return None


def save_annotations(acq_id: str, data: dict[str, Any]) -> bool:
    """Save landmark annotations to BoneStore.

    Args:
        acq_id: Acquisition identifier.
        data: Full annotation data dict.

    Returns:
        True if saved successfully.
    """
    acq_dir = _acq_path(acq_id)
    if acq_dir is None:
        return False
    lm_path = acq_dir / LANDMARKS_FILE
    try:
        with lm_path.open("w") as f:
            json.dump(data, f, indent=2)
        logger.info("Saved landmarks for %s", acq_id)
        return True
    except OSError as e:
        logger.error("Failed to save landmarks for %s: %s", acq_id, e)
        return False


def _fit_ellipse_param(
    angles_rad: np.ndarray,
    values: np.ndarray,
) -> tuple[float, float, float]:
    """Fit c + a*cos(theta + phi) to observed values at given angles.

    Args:
        angles_rad: Array of angles in radians (N,).
        values: Observed coordinate values (N,).

    Returns:
        Tuple (center, amplitude, phase).
    """
    # Initial guess: center = mean, amplitude from range, phase = 0
    c0 = float(np.mean(values))
    a0 = float((np.max(values) - np.min(values)) / 2.0)

    def residuals(params: np.ndarray) -> np.ndarray:
        c, a, phi = params
        return c + a * np.cos(angles_rad + phi) - values

    result = least_squares(
        residuals,
        x0=np.array([c0, a0, 0.0]),
        method="trf",
    )
    c, a, phi = result.x
    return float(c), float(a), float(phi)


def propagate(
    acq_id: str,
    total_frames: int,
) -> dict[str, Any]:
    """Propagate key-view landmarks to all frames via ellipse fitting.

    For each landmark, the 4 key views (0, 90, 180, 270 deg) provide
    control points. We fit x(theta) = cx + ax*cos(theta+phix) and
    y(theta) = cy + ay*cos(theta+phiy) to interpolate all frames.

    Args:
        acq_id: Acquisition identifier.
        total_frames: Total number of frames in the acquisition.

    Returns:
        Dict with propagated frames data and stats.
    """
    data = load_annotations(acq_id)
    if data is None:
        return {"error": "no_annotations", "detail": "No annotations found"}

    key_views = data.get("key_views", {})
    if len(key_views) < 2:
        return {"error": "insufficient_views", "detail": "Need at least 2 key views"}

    bone_type = data.get("bone_type", "")
    region = data.get("region", "")
    landmark_ids = get_landmark_ids(bone_type, region)

    # Collect control points per landmark
    propagated_frames: dict[str, dict[str, Any]] = {}
    stats: dict[str, Any] = {"landmarks_propagated": 0, "frames_total": total_frames}

    for lm_id in landmark_ids:
        angles: list[float] = []
        x_vals: list[float] = []
        y_vals: list[float] = []

        for view_key, view_data in key_views.items():
            lm_data = view_data.get("landmarks", {}).get(lm_id)
            if lm_data is None or not lm_data.get("visible", True):
                continue
            angle_deg = float(view_key)
            angles.append(np.radians(angle_deg))
            x_vals.append(float(lm_data["x"]))
            y_vals.append(float(lm_data["y"]))

        if len(angles) < 2:
            continue

        angles_arr = np.array(angles)
        x_arr = np.array(x_vals)
        y_arr = np.array(y_vals)

        cx, ax, phix = _fit_ellipse_param(angles_arr, x_arr)
        cy, ay, phiy = _fit_ellipse_param(angles_arr, y_arr)

        # Propagate to all frames
        for frame_idx in range(total_frames):
            theta = (frame_idx / max(total_frames - 1, 1)) * 2 * np.pi
            px = cx + ax * np.cos(theta + phix)
            py = cy + ay * np.cos(theta + phiy)

            # Confidence: 1.0 at key views, decays with distance
            min_dist = min(abs(theta - a) for a in angles)
            conf = max(0.3, 1.0 - min_dist / np.pi)

            frame_key = str(frame_idx)
            if frame_key not in propagated_frames:
                propagated_frames[frame_key] = {}
            propagated_frames[frame_key][lm_id] = {
                "x": round(float(px), 1),
                "y": round(float(py), 1),
                "conf": round(float(conf), 2),
            }

        stats["landmarks_propagated"] += 1

    # Update annotation data
    data["propagated"] = {
        "method": "ellipse_fit",
        "frames": propagated_frames,
    }
    save_annotations(acq_id, data)

    stats["frames_with_data"] = len(propagated_frames)
    return {"status": "ok", "stats": stats}


def get_frame_landmarks(
    acq_id: str,
    frame_idx: int,
) -> dict[str, Any] | None:
    """Get landmarks for a specific frame (key view or propagated).

    Args:
        acq_id: Acquisition identifier.
        frame_idx: Frame index.

    Returns:
        Dict of landmark_id -> {x, y, conf, source} or None.
    """
    data = load_annotations(acq_id)
    if data is None:
        return None

    result: dict[str, Any] = {}

    # Check key views first (they have priority)
    for view_key, view_data in data.get("key_views", {}).items():
        if view_data.get("frame_index") == frame_idx:
            for lm_id, lm_data in view_data.get("landmarks", {}).items():
                result[lm_id] = {**lm_data, "conf": 1.0, "source": "key_view"}
            return result

    # Fall back to propagated
    propagated = data.get("propagated", {}).get("frames", {})
    frame_data = propagated.get(str(frame_idx))
    if frame_data:
        for lm_id, lm_data in frame_data.items():
            result[lm_id] = {**lm_data, "source": "propagated"}
    return result if result else None


def get_coverage_summary() -> list[dict[str, Any]]:
    """Get annotation coverage across all acquisitions.

    Returns:
        List of dicts with acq_id, bone_type, region, status, key_views count.
    """
    from src.modules.bonestore.service import list_acquisitions

    acquisitions = list_acquisitions()
    coverage: list[dict[str, Any]] = []

    for acq in acquisitions:
        acq_id = acq["id"]
        bone_type = acq["bone_type"]
        region = acq["region"].upper()

        catalog = get_catalog(bone_type, region)
        if not catalog:
            continue

        data = load_annotations(acq_id)
        if data is None:
            status = "none"
            key_views_done = 0
            landmarks_placed = 0
        else:
            key_views = data.get("key_views", {})
            key_views_done = len(key_views)
            landmarks_placed = sum(len(v.get("landmarks", {})) for v in key_views.values())
            has_propagated = "propagated" in data
            total_expected = len(catalog) * 4
            if landmarks_placed >= total_expected and has_propagated:
                status = "complete"
            elif landmarks_placed > 0:
                status = "partial"
            else:
                status = "none"

        coverage.append(
            {
                "acq_id": acq_id,
                "bone_type": bone_type,
                "region": region,
                "status": status,
                "key_views_done": key_views_done,
                "landmarks_placed": landmarks_placed,
                "landmarks_expected": len(catalog) * 4,
                "has_propagated": data is not None and "propagated" in data,
            }
        )

    return coverage
