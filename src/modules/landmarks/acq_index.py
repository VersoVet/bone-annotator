"""Acquisition index for landmarks: cached scan of BoneStore.

Builds and caches an index of all acquisitions with their bone_type/region.
First load scans BoneStore fully; subsequent loads return cache and refresh
in background.
"""

import json
import logging
import threading
import time
from pathlib import Path
from typing import Any

from src.modules.bonestore.service import BONESTORE_ROOT, list_acquisitions

logger = logging.getLogger(__name__)

INDEX_PATH = Path("/opt/onyx/skills/bone-annotator/data/lm_acq_index.json")
_scan_lock = threading.Lock()
_scanning = False
_last_scan: float = 0.0


def _build_index() -> dict[str, Any]:
    """Scan BoneStore and build acquisition index.

    Returns:
        Dict with acquisitions list and metadata.
    """
    acqs = list_acquisitions(BONESTORE_ROOT)
    # Deduce unique bone_type/region combos
    combos: dict[str, set[str]] = {}
    for a in acqs:
        bt = a.get("bone_type", "unknown")
        region = a.get("region", "unknown").upper()
        if bt not in combos:
            combos[bt] = set()
        combos[bt].add(region)

    bone_types = []
    for bt, regions in sorted(combos.items()):
        bone_types.append(
            {
                "bone_type": bt,
                "regions": sorted(regions),
                "count": sum(1 for a in acqs if a.get("bone_type") == bt),
            }
        )

    return {
        "acquisitions": acqs,
        "bone_types": bone_types,
        "total": len(acqs),
        "scanned_at": time.time(),
    }


def _save_index(index: dict[str, Any]) -> None:
    """Save index to disk cache.

    Args:
        index: Index data to save.
    """
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = INDEX_PATH.with_suffix(".tmp")
    with tmp.open("w") as f:
        json.dump(index, f)
    tmp.replace(INDEX_PATH)
    logger.info("Acquisition index saved: %d acquisitions", index["total"])


def _load_cached() -> dict[str, Any] | None:
    """Load cached index from disk.

    Returns:
        Cached index or None.
    """
    if not INDEX_PATH.exists():
        return None
    try:
        with INDEX_PATH.open() as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None


def _background_scan() -> None:
    """Run BoneStore scan in background thread."""
    global _scanning, _last_scan
    try:
        index = _build_index()
        _save_index(index)
        _last_scan = time.time()
    except Exception as e:
        logger.error("Background scan failed: %s", e)
    finally:
        with _scan_lock:
            _scanning = False


def get_index(force_refresh: bool = False) -> dict[str, Any]:
    """Get acquisition index, with background refresh.

    On first call (no cache), does a synchronous scan.
    On subsequent calls, returns cache and triggers background refresh.

    Args:
        force_refresh: Force a synchronous rescan.

    Returns:
        Index with acquisitions, bone_types, scanning status.
    """
    global _scanning, _last_scan

    cached = _load_cached()

    if force_refresh or cached is None:
        # First load or forced: synchronous scan
        with _scan_lock:
            _scanning = True
        try:
            index = _build_index()
            _save_index(index)
            _last_scan = time.time()
            index["scanning"] = False
            return index
        finally:
            with _scan_lock:
                _scanning = False

    # Return cache immediately, trigger background refresh
    with _scan_lock:
        is_scanning = _scanning
        if not is_scanning:
            _scanning = True
            threading.Thread(
                target=_background_scan,
                name="lm-acq-scan",
                daemon=True,
            ).start()

    cached["scanning"] = True
    return cached


def is_scanning() -> bool:
    """Check if a background scan is in progress.

    Returns:
        True if scanning.
    """
    with _scan_lock:
        return _scanning
