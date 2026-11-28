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

    Returns specific catalog if available, otherwise generic landmarks.

    Args:
        bone_type: Bone type (e.g. 'scapula', 'humerus').
        region: Anatomical region (e.g. 'PROXIMAL').

    Returns:
        List of landmark definitions. Generic fallback if no specific catalog.
    """
    bone_cat = CATALOGS.get(bone_type.lower(), {})
    specific = bone_cat.get(region.upper(), [])
    if specific:
        return specific
    return GENERIC_LANDMARKS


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
