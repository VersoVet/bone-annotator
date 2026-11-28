"""Landmark catalog per bone_type and region.

Defines the canonical set of anatomical landmarks with colors,
descriptions, and typical visibility across the four key views.
"""

from typing import Any

# Each landmark: id, label, color, description, typical_visibility (degrees)
LandmarkDef = dict[str, Any]

CATALOGS: dict[str, dict[str, list[LandmarkDef]]] = {
    "scapula": {
        "PROXIMAL": [
            {
                "id": "spine_dorsal",
                "label": "Spine dorsal",
                "color": "#FF4444",
                "description": "Extrémité dorsale de l'épine scapulaire",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "spine_ventral",
                "label": "Spine ventral",
                "color": "#FF8800",
                "description": "Extrémité ventrale de l'épine scapulaire",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "acromion",
                "label": "Acromion",
                "color": "#FFAA00",
                "description": "Processus acromion",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "glenoid_center",
                "label": "Glenoid center",
                "color": "#44FF44",
                "description": "Centre de la cavité glénoïde",
                "typical_visibility": [0, 180],
            },
            {
                "id": "coracoid",
                "label": "Coracoid",
                "color": "#4444FF",
                "description": "Processus coracoïde",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "cranial_angle",
                "label": "Cranial angle",
                "color": "#FF44FF",
                "description": "Angle crânial de la scapula",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "caudal_angle",
                "label": "Caudal angle",
                "color": "#44FFFF",
                "description": "Angle caudal de la scapula",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "medial_border_mid",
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
                "label": "Head center",
                "color": "#FF4444",
                "description": "Centre de la tête humérale",
                "typical_visibility": [0, 90, 180, 270],
            },
            {
                "id": "greater_tuberosity",
                "label": "Greater tuberosity",
                "color": "#FF8800",
                "description": "Tubercule majeur (trochiter)",
                "typical_visibility": [0, 90, 270],
            },
            {
                "id": "lesser_tuberosity",
                "label": "Lesser tuberosity",
                "color": "#FFAA00",
                "description": "Tubercule mineur (trochin)",
                "typical_visibility": [90, 180, 270],
            },
            {
                "id": "bicipital_groove",
                "label": "Bicipital groove",
                "color": "#44FF44",
                "description": "Gouttière bicipitale (sillon intertuberculaire)",
                "typical_visibility": [0, 180],
            },
            {
                "id": "diaphysis_mid",
                "label": "Diaphysis mid",
                "color": "#4444FF",
                "description": "Point médian de la diaphyse proximale",
                "typical_visibility": [0, 90, 180, 270],
            },
        ],
    },
}


def get_catalog(bone_type: str, region: str) -> list[LandmarkDef]:
    """Return the landmark catalog for a bone type and region.

    Args:
        bone_type: Bone type (e.g. 'scapula', 'humerus').
        region: Anatomical region (e.g. 'PROXIMAL').

    Returns:
        List of landmark definitions. Empty if no catalog found.
    """
    bone_cat = CATALOGS.get(bone_type.lower(), {})
    return bone_cat.get(region.upper(), [])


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

    Returns:
        List of dicts with bone_type and regions.
    """
    result: list[dict[str, Any]] = []
    for bone_type, regions in CATALOGS.items():
        result.append(
            {
                "bone_type": bone_type,
                "regions": list(regions.keys()),
                "landmark_counts": {r: len(lms) for r, lms in regions.items()},
            }
        )
    return result
