"""Landmark 2D annotation REST API routes.

Provides endpoints for catalog lookup, CRUD operations on landmark
annotations, propagation, and coverage reporting.
"""

import asyncio
import logging
from typing import Any

import httpx
from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from src.modules.landmarks import preview_cache
from src.modules.landmarks.acq_index import get_index, is_scanning
from src.modules.landmarks.catalog import get_catalog, get_supported_bones
from src.modules.landmarks.contour import detect_contour
from src.modules.landmarks.service import (
    get_coverage_summary,
    get_frame_landmarks,
    load_annotations,
    propagate,
    save_annotations,
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/landmarks", tags=["landmarks"])

BONE_METRICS_URL = "http://10.0.0.59:9472"


# --- Static routes FIRST (before /{acq_id} catch-all) ---


@router.get("/acquisitions")
async def acquisitions_index(refresh: bool = False) -> dict[str, Any]:
    """Get cached acquisition index with background refresh.

    Args:
        refresh: Force synchronous rescan.
    """
    return await asyncio.to_thread(get_index, refresh)


@router.get("/acquisitions/status")
async def acquisitions_scan_status() -> dict[str, Any]:
    """Check if a background scan is in progress."""
    return {"scanning": is_scanning()}


@router.get("/catalog/supported")
async def supported_bones() -> list[dict[str, Any]]:
    """List all supported bone types and regions."""
    return get_supported_bones()


@router.get("/catalog/{bone_type}/{region}")
async def catalog(bone_type: str, region: str) -> list[dict[str, Any]]:
    """Get landmark catalog for a bone type and region.

    Args:
        bone_type: Bone type (e.g. scapula, humerus).
        region: Anatomical region (e.g. PROXIMAL).
    """
    result = get_catalog(bone_type, region)
    if not result:
        raise HTTPException(404, f"No catalog for {bone_type}/{region}")
    return result


@router.get("/coverage")
async def coverage() -> list[dict[str, Any]]:
    """Get annotation coverage across all acquisitions."""
    return get_coverage_summary()


@router.get("/formula-status/{bone_type}/{region}")
async def formula_status(bone_type: str, region: str) -> dict[str, Any]:
    """Check which formulas are satisfiable with current landmarks.

    Calls bone-metrics to get formula requirements and cross-references
    with the landmark catalog.

    Args:
        bone_type: Bone type.
        region: Anatomical region.
    """
    cat = get_catalog(bone_type, region)
    available_ids = {lm["id"] for lm in cat}

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            resp = await client.get(
                f"{BONE_METRICS_URL}/api/criteria/{bone_type}/requirements",
            )
            if resp.status_code != 200:
                return {
                    "bone_type": bone_type,
                    "region": region,
                    "error": "bone-metrics unavailable",
                    "formulas": [],
                }
            requirements = resp.json()
    except Exception as e:
        logger.warning("bone-metrics unreachable: %s", e)
        return {
            "bone_type": bone_type,
            "region": region,
            "error": str(e),
            "formulas": [],
        }

    formulas: list[dict[str, Any]] = []
    for req in requirements if isinstance(requirements, list) else []:
        needed = set(req.get("landmarks", []))
        satisfied = needed.issubset(available_ids)
        missing = list(needed - available_ids)
        formulas.append(
            {
                "id": req.get("id", ""),
                "name": req.get("name", ""),
                "landmarks_needed": list(needed),
                "satisfied": satisfied,
                "missing": missing,
            }
        )

    return {
        "bone_type": bone_type,
        "region": region,
        "available_landmarks": list(available_ids),
        "formulas": formulas,
    }


# --- Cache routes (before dynamic /{acq_id}) ---


@router.get("/preview/{acq_id}/frame/{idx}")
async def preview_frame(acq_id: str, idx: int) -> Response:
    """Serve a cached preview frame, fetching from bone-rotation on miss.

    Args:
        acq_id: Acquisition identifier.
        idx: Frame index.
    """
    data = await asyncio.to_thread(preview_cache.fetch_frame, acq_id, idx)
    if data is None:
        raise HTTPException(404, "Frame not available")
    cached = preview_cache.get_cached_frame(acq_id, idx) is not None
    return Response(
        content=data,
        media_type="image/jpeg",
        headers={"X-Cache": "HIT" if cached else "MISS", "Cache-Control": "public, max-age=3600"},
    )


@router.post("/preview/{acq_id}/detect-contour")
async def detect_contour_endpoint(
    acq_id: str,
    body: dict[str, Any],
) -> dict[str, Any]:
    """Detect bone contour inside a bounding box on a frame.

    Args:
        acq_id: Acquisition identifier.
        body: {frame_idx, x, y, w, h}.
    """
    frame_idx = int(body.get("frame_idx", 0))
    image_bytes = await asyncio.to_thread(preview_cache.fetch_frame, acq_id, frame_idx)
    if image_bytes is None:
        raise HTTPException(404, "Frame not available")
    result = await asyncio.to_thread(
        detect_contour,
        image_bytes,
        int(body["x"]),
        int(body["y"]),
        int(body["w"]),
        int(body["h"]),
    )
    if "error" in result:
        return result
    return result


@router.post("/preview/{acq_id}/prefetch")
async def start_prefetch(acq_id: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
    """Start background prefetch of all frames for an acquisition.

    Args:
        acq_id: Acquisition identifier.
        body: Optional body with total_frames.
    """
    total = 900
    if body and "total_frames" in body:
        total = int(body["total_frames"])
    return preview_cache.start_prefetch(acq_id, total)


@router.get("/preview/{acq_id}/prefetch")
async def prefetch_status(acq_id: str) -> dict[str, Any]:
    """Get prefetch job progress.

    Args:
        acq_id: Acquisition identifier.
    """
    return preview_cache.job_status(acq_id)


# --- Dynamic routes with path params ---


@router.get("/{acq_id}")
async def get_annotations(acq_id: str) -> dict[str, Any]:
    """Get all landmark annotations for an acquisition.

    Args:
        acq_id: Acquisition identifier.
    """
    data = load_annotations(acq_id)
    if data is None:
        return {"acq_id": acq_id, "status": "empty"}
    return data


@router.post("/{acq_id}")
async def save(acq_id: str, body: dict[str, Any]) -> dict[str, Any]:
    """Save landmark annotations for an acquisition.

    Args:
        acq_id: Acquisition identifier.
        body: Full annotation data.
    """
    if "schema" not in body:
        body["schema"] = "landmarks_2d_v1"
    ok = save_annotations(acq_id, body)
    if not ok:
        raise HTTPException(500, "Failed to save annotations")
    return {"status": "saved", "acq_id": acq_id}


@router.post("/{acq_id}/propagate")
async def propagate_landmarks(
    acq_id: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Propagate key-view landmarks to all frames.

    Args:
        acq_id: Acquisition identifier.
        body: Optional body with total_frames override.
    """
    total_frames = 900
    if body and "total_frames" in body:
        total_frames = int(body["total_frames"])

    result = propagate(acq_id, total_frames)
    if "error" in result:
        raise HTTPException(400, result["detail"])
    return result


@router.get("/{acq_id}/frame/{idx}")
async def frame_landmarks(acq_id: str, idx: int) -> dict[str, Any]:
    """Get landmarks for a specific frame.

    Args:
        acq_id: Acquisition identifier.
        idx: Frame index.
    """
    result = get_frame_landmarks(acq_id, idx)
    if result is None:
        return {"acq_id": acq_id, "frame_idx": idx, "landmarks": {}}
    return {"acq_id": acq_id, "frame_idx": idx, "landmarks": result}
