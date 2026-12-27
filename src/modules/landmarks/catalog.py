"""Landmark catalog per bone_type and region.

Fetches canonical landmark IDs from Label Generator API and enriches
them with local annotation metadata (color, geometry type, visibility).
Falls back to the static catalog when Label Generator is unreachable.
"""

import logging
import time
from typing import Any

import httpx

logger = logging.getLogger(__name__)

# Each landmark: id, label, color, description, typical_visibility (degrees)
LandmarkDef = dict[str, Any]

# ---------------------------------------------------------------------------
# Label Generator integration
# ---------------------------------------------------------------------------

LABEL_GENERATOR_URL = "http://10.0.0.59:9466"
_CACHE_TTL_S = 300  # 5 minutes
_FETCH_TIMEOUT_S = 5.0

# Cache: bone_type -> (timestamp, landmarks_list)
_lg_cache: dict[str, tuple[float, list[dict[str, str]]]] = {}

# Default palette for landmarks not in the local enrichment catalog.
_DEFAULT_COLORS = [
    "#ef4444",
    "#f59e0b",
    "#22c55e",
    "#3b82f6",
    "#8b5cf6",
    "#ec4899",
    "#14b8a6",
    "#f97316",
    "#06b6d4",
    "#a855f7",
    "#10b981",
    "#e11d48",
]


def _fetch_lg_landmarks(bone_type: str) -> list[dict[str, str]] | None:
    """Fetch accepted landmarks from Label Generator for a bone type.

    Args:
        bone_type: Bone type (e.g. 'humerus').

    Returns:
        List of ``{id, label}`` dicts, or None on failure.
    """
    now = time.monotonic()
    cached = _lg_cache.get(bone_type)
    if cached and (now - cached[0]) < _CACHE_TTL_S:
        return cached[1]

    url = f"{LABEL_GENERATOR_URL}/labels/api/accepted-labels/{bone_type}"
    try:
        resp = httpx.get(url, timeout=_FETCH_TIMEOUT_S)
        if resp.status_code != 200:
            logger.warning("Label Generator %s returned %s", url, resp.status_code)
            return cached[1] if cached else None
        data = resp.json()
        landmarks = data.get("landmarks", [])
        _lg_cache[bone_type] = (now, landmarks)
        return landmarks
    except Exception as exc:
        logger.warning("Label Generator unreachable (%s): %s", url, exc)
        return cached[1] if cached else None


CATALOGS: dict[str, dict[str, list[LandmarkDef]]] = {
    "scapula": {
        "PROXIMAL": [
            {
                "id": "spine_dorsal",
                "type": "point",
                "label": "Spine dorsal",
                "color": "#FF4444",
                "description": "Extrémité dorsale de l'épine scapulaire",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "spine_ventral",
                "type": "point",
                "label": "Spine ventral",
                "color": "#FF8800",
                "description": "Extrémité ventrale de l'épine scapulaire",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "acromion",
                "type": "point",
                "label": "Acromion",
                "color": "#FFAA00",
                "description": "Processus acromion",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "glenoid_center",
                "type": "point",
                "label": "Glenoid center",
                "color": "#44FF44",
                "description": "Centre de la cavité glénoïde",
                "typical_visibility": [0, 180],
            },
            {
                "id": "coracoid",
                "type": "point",
                "label": "Coracoid",
                "color": "#4444FF",
                "description": "Processus coracoïde",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "cranial_angle",
                "type": "point",
                "label": "Cranial angle",
                "color": "#FF44FF",
                "description": "Angle crânial de la scapula",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "caudal_angle",
                "type": "point",
                "label": "Caudal angle",
                "color": "#44FFFF",
                "description": "Angle caudal de la scapula",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "medial_border_mid",
                "type": "zone",
                "label": "Medial border mid",
                "color": "#88FF44",
                "description": "Point médian du bord médial",
                "typical_visibility": [90, 270],
            },
        ],
    },
    "humerus": {
        "PROXIMAL": [
            {
                "id": "head_center",
                "type": "point",
                "label": "Head center",
                "color": "#FF4444",
                "description": "Centre de la tête humérale",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "greater_tuberosity",
                "type": "point",
                "label": "Greater tuberosity",
                "color": "#FF8800",
                "description": "Tubercule majeur (trochiter)",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "lesser_tuberosity",
                "type": "point",
                "label": "Lesser tuberosity",
                "color": "#FFAA00",
                "description": "Tubercule mineur (trochin)",
                "typical_visibility": [90, 180, 270],
            },
            {
                "id": "bicipital_groove",
                "type": "zone",
                "label": "Bicipital groove",
                "color": "#44FF44",
                "description": "Gouttière bicipitale (sillon intertuberculaire)",
                "typical_visibility": [0, 180],
            },
            {
                "id": "diaphysis_mid",
                "type": "zone",
                "label": "Diaphysis mid",
                "color": "#4444FF",
                "description": "Point médian de la diaphyse proximale",
                "typical_visibility": [0, 90, 180, 270],
            },
        ],
        "ENTIRE": [
            {
                "id": "head_center",
                "type": "point",
                "label": "Head center",
                "color": "#FF4444",
                "description": "Centre de la tête humérale",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "greater_tuberosity",
                "type": "point",
                "label": "Greater tuberosity",
                "color": "#FF8800",
                "description": "Tubercule majeur (trochiter)",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "lesser_tuberosity",
                "type": "point",
                "label": "Lesser tuberosity",
                "color": "#FFAA00",
                "description": "Tubercule mineur (trochin)",
                "typical_visibility": [90, 180, 270],
            },
            {
                "id": "bicipital_groove",
                "type": "zone",
                "label": "Bicipital groove",
                "color": "#44FF44",
                "description": "Gouttière bicipitale (sillon intertuberculaire)",
                "typical_visibility": [0, 180],
            },
            {
                "id": "diaphysis_mid",
                "type": "zone",
                "label": "Diaphysis mid",
                "color": "#4444FF",
                "description": "Point médian de la diaphyse proximale",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "medial_epicondyle",
                "type": "zone",
                "label": "Medial epicondyle",
                "color": "#FF44FF",
                "description": "Épicondyle médial",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "lateral_epicondyle",
                "type": "zone",
                "label": "Lateral epicondyle",
                "color": "#44FFFF",
                "description": "Épicondyle latéral",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "trochlea",
                "type": "zone",
                "label": "Trochlea",
                "color": "#88FF44",
                "description": "Trochlée humérale",
                "typical_visibility": [0, 180],
            },
        ],
    },
    "femur": {
        "PROXIMAL": [
            {
                "id": "femoral_head_center",
                "type": "point",
                "label": "Femoral head center",
                "color": "#FF4444",
                "description": "Centre de la tête fémorale",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "greater_trochanter",
                "type": "point",
                "label": "Greater trochanter",
                "color": "#FF8800",
                "description": "Grand trochanter",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "lesser_trochanter",
                "type": "point",
                "label": "Lesser trochanter",
                "color": "#FFAA00",
                "description": "Petit trochanter",
                "typical_visibility": [90, 270],
            },
            {
                "id": "fovea_capitis",
                "type": "point",
                "label": "Fovea capitis",
                "color": "#44FF44",
                "description": "Fovéa de la tête fémorale",
                "typical_visibility": [0, 180],
            },
            {
                "id": "neck_midpoint",
                "type": "point",
                "label": "Neck midpoint",
                "color": "#4444FF",
                "description": "Point médian du col fémoral",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "diaphysis_mid",
                "type": "zone",
                "label": "Diaphysis mid",
                "color": "#FF44FF",
                "description": "Point médian de la diaphyse proximale",
                "typical_visibility": [0, 90, 180, 270],
            },
        ],
        "DISTAL": [
            {
                "id": "medial_condyle",
                "type": "zone",
                "label": "Medial condyle",
                "color": "#FF4444",
                "description": "Condyle médial",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "lateral_condyle",
                "type": "zone",
                "label": "Lateral condyle",
                "color": "#FF8800",
                "description": "Condyle latéral",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "intercondylar_fossa",
                "type": "zone",
                "label": "Intercondylar fossa",
                "color": "#FFAA00",
                "description": "Fosse intercondylaire",
                "typical_visibility": [0, 180],
            },
            {
                "id": "medial_epicondyle",
                "type": "zone",
                "label": "Medial epicondyle",
                "color": "#44FF44",
                "description": "Épicondyle médial",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "lateral_epicondyle",
                "type": "zone",
                "label": "Lateral epicondyle",
                "color": "#4444FF",
                "description": "Épicondyle latéral",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "diaphysis_mid",
                "type": "zone",
                "label": "Diaphysis mid",
                "color": "#FF44FF",
                "description": "Point médian de la diaphyse distale",
                "typical_visibility": [0, 90, 180, 270],
            },
        ],
    },
    "fibula": {
        "PROXIMAL": [
            {
                "id": "fibular_head",
                "type": "point",
                "label": "Fibular head",
                "color": "#FF4444",
                "description": "Tête de la fibula",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "fibular_neck",
                "type": "point",
                "label": "Fibular neck",
                "color": "#FF8800",
                "description": "Col de la fibula",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "styloid_process",
                "type": "point",
                "label": "Styloid process",
                "color": "#FFAA00",
                "description": "Processus styloïde",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "diaphysis_mid",
                "type": "zone",
                "label": "Diaphysis mid",
                "color": "#44FF44",
                "description": "Point médian de la diaphyse proximale",
                "typical_visibility": [0, 90, 180, 270],
            },
        ],
        "DISTAL": [
            {
                "id": "lateral_malleolus_tip",
                "type": "point",
                "label": "Lateral malleolus tip",
                "color": "#FF4444",
                "description": "Pointe de la malléole latérale",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "malleolar_fossa",
                "type": "zone",
                "label": "Malleolar fossa",
                "color": "#FF8800",
                "description": "Fosse malléolaire",
                "typical_visibility": [0, 180],
            },
            {
                "id": "diaphysis_mid",
                "type": "zone",
                "label": "Diaphysis mid",
                "color": "#FFAA00",
                "description": "Point médian de la diaphyse distale",
                "typical_visibility": [0, 90, 180, 270],
            },
        ],
        "ENTIRE": [
            {
                "id": "fibular_head",
                "type": "point",
                "label": "Fibular head",
                "color": "#FF4444",
                "description": "Tête de la fibula",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "lateral_malleolus_tip",
                "type": "point",
                "label": "Lateral malleolus tip",
                "color": "#FF8800",
                "description": "Pointe de la malléole latérale",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "diaphysis_mid",
                "type": "zone",
                "label": "Diaphysis mid",
                "color": "#FFAA00",
                "description": "Point médian de la diaphyse",
                "typical_visibility": [0, 90, 180, 270],
            },
        ],
    },
}


# ---------------------------------------------------------------------------
# Legacy → Canonical ID mapping
# ---------------------------------------------------------------------------
# Near-miss IDs from the original static catalog that map to canonical
# (Label Generator / bone-metrics) IDs.  Used to:
# 1. Tag legacy landmarks with their canonical equivalent
# 2. Resolve annotations made with legacy IDs to canonical ones
LEGACY_TO_CANONICAL: dict[str, str] = {
    "greater_tuberosity": "greater_tubercle",
    "lesser_tuberosity": "lesser_tubercle",
    "bicipital_groove": "cranial_point_sillon_intertuberculaire",
    "trochlea": "trochlea_center",
}


def resolve_canonical_id(landmark_id: str) -> str:
    """Resolve a landmark ID to its canonical form.

    If the ID is a known legacy near-miss, return the canonical
    Label Generator / bone-metrics ID.  Otherwise return as-is.

    Args:
        landmark_id: Original landmark ID (may be legacy).

    Returns:
        Canonical landmark ID.
    """
    return LEGACY_TO_CANONICAL.get(landmark_id, landmark_id)


GENERIC_LANDMARKS: list[LandmarkDef] = [
    {
        "id": "proximal_tip",
        "type": "point",
        "label": "Proximal tip",
        "color": "#FF4444",
        "description": "Extremite proximale",
        "typical_visibility": [0, 90, 180, 270],
    },
    {
        "id": "distal_tip",
        "type": "point",
        "label": "Distal tip",
        "color": "#FF8800",
        "description": "Extremite distale",
        "typical_visibility": [0, 90, 180, 270],
    },
    {
        "id": "diaphysis_mid",
        "type": "zone",
        "label": "Diaphysis mid",
        "color": "#4444FF",
        "description": "Zone mediane de la diaphyse",
        "typical_visibility": [0, 90, 180, 270],
    },
    {
        "id": "widest_point",
        "type": "point",
        "label": "Widest point",
        "color": "#44FF44",
        "description": "Point le plus large",
        "typical_visibility": [0, 90, 180, 270],
    },
]


def get_catalog(bone_type: str, region: str) -> list[LandmarkDef]:
    """Return the landmark catalog for a bone type and region.

    Merges canonical IDs from Label Generator with local enrichment
    metadata (color, type, visibility).  Falls back to the static
    ``CATALOGS`` dict when Label Generator is unreachable.

    Merge rules:
    - Label Generator landmarks are authoritative for ID and label.
    - Local enrichment adds color, type, description, typical_visibility.
    - Local-only landmarks (not in LG) are preserved for backward
      compatibility with existing annotations, tagged ``source: legacy``.
    - LG-only landmarks (not in local) get default metadata.

    Args:
        bone_type: Bone type (e.g. 'scapula', 'humerus').
        region: Anatomical region (e.g. 'PROXIMAL').

    Returns:
        List of landmark definitions. Generic fallback if no specific
        catalog exists and Label Generator is unreachable.
    """
    bt = bone_type.lower()
    rg = region.upper()

    # Local enrichment catalog for this bone/region
    local_list = CATALOGS.get(bt, {}).get(rg, [])
    local_by_id: dict[str, LandmarkDef] = {lm["id"]: lm for lm in local_list}

    # Fetch canonical landmarks from Label Generator
    lg_landmarks = _fetch_lg_landmarks(bt)

    if lg_landmarks is None:
        # LG unreachable — pure local fallback
        if local_list:
            return local_list
        return GENERIC_LANDMARKS

    # Build merged catalog: LG order first, then local-only extras
    merged: list[LandmarkDef] = []
    seen_ids: set[str] = set()

    for idx, lg_lm in enumerate(lg_landmarks):
        lg_id = lg_lm["id"]
        seen_ids.add(lg_id)
        local = local_by_id.get(lg_id)

        if local:
            # LG + local match: canonical label from LG, metadata from local
            merged.append(
                {
                    "id": lg_id,
                    "type": local.get("type", "point"),
                    "label": lg_lm.get("label", local.get("label", lg_id)),
                    "color": local.get("color", _DEFAULT_COLORS[idx % len(_DEFAULT_COLORS)]),
                    "description": local.get("description", ""),
                    "typical_visibility": local.get("typical_visibility", [0, 90, 180, 270]),
                    "source": "label-generator",
                }
            )
        else:
            # LG-only: canonical landmark not yet enriched locally
            merged.append(
                {
                    "id": lg_id,
                    "type": "point",
                    "label": lg_lm.get("label", lg_id),
                    "color": _DEFAULT_COLORS[idx % len(_DEFAULT_COLORS)],
                    "description": "",
                    "typical_visibility": [0, 90, 180, 270],
                    "source": "label-generator",
                }
            )

    # Append local-only landmarks (backward compat for existing annotations)
    for lm in local_list:
        if lm["id"] not in seen_ids:
            entry: LandmarkDef = {**lm, "source": "legacy"}
            canonical = LEGACY_TO_CANONICAL.get(lm["id"])
            if canonical:
                entry["canonical_id"] = canonical
            merged.append(entry)

    if not merged:
        return GENERIC_LANDMARKS

    return merged


def get_landmark_ids(bone_type: str, region: str) -> list[str]:
    """Return ordered landmark IDs for a bone type and region.

    Args:
        bone_type: Bone type.
        region: Anatomical region.

    Returns:
        List of landmark ID strings.
    """
    return [lm["id"] for lm in get_catalog(bone_type, region)]


def get_supported_bones() -> list[dict[str, Any]]:
    """Return all supported bone_type/region combinations.

    Includes bone types known locally.  Label Generator coverage is
    resolved lazily when ``get_catalog`` is called for a specific
    bone_type/region pair.

    Returns:
        List of dicts with bone_type, regions, and landmark counts.
    """
    result: list[dict[str, Any]] = []
    for bone_type, regions in CATALOGS.items():
        counts: dict[str, int] = {}
        for rg, lms in regions.items():
            # Use merged count when LG is available, else local
            merged = get_catalog(bone_type, rg)
            counts[rg] = len(merged)
        result.append(
            {
                "bone_type": bone_type,
                "regions": list(regions.keys()),
                "landmark_counts": counts,
            }
        )
    return result
