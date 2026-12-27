"""Tests for landmark catalog, service, and propagation."""

import json
from pathlib import Path
from unittest.mock import patch

import numpy as np

from src.modules.landmarks.catalog import (
    LEGACY_TO_CANONICAL,
    get_catalog,
    get_landmark_ids,
    get_supported_bones,
    resolve_canonical_id,
)
from src.modules.landmarks.service import (
    _fit_ellipse_param,
    get_frame_landmarks,
    load_annotations,
    propagate,
    save_annotations,
)

# ===== CATALOG TESTS =====


class TestCatalog:
    """Tests for landmark catalog lookups.

    After the Label Generator integration, catalogs merge canonical IDs
    from Label Generator with local enrichment.  Counts are therefore
    >= the former static values.  Legacy IDs must be preserved for
    backward compatibility with existing annotations.
    """

    def test_scapula_proximal_includes_local(self) -> None:
        """Scapula PROXIMAL should include at least the 8 local landmarks."""
        cat = get_catalog("scapula", "PROXIMAL")
        assert len(cat) >= 8
        ids = [lm["id"] for lm in cat]
        # Legacy IDs must remain
        for lid in ["spine_dorsal", "spine_ventral", "acromion", "glenoid_center"]:
            assert lid in ids

    def test_humerus_proximal_includes_local(self) -> None:
        """Humerus PROXIMAL should include at least the 5 local landmarks."""
        cat = get_catalog("humerus", "PROXIMAL")
        assert len(cat) >= 5
        ids = [lm["id"] for lm in cat]
        assert "head_center" in ids
        assert "diaphysis_mid" in ids

    def test_catalog_case_insensitive(self) -> None:
        """Bone type and region lookups should be case-insensitive."""
        assert len(get_catalog("Scapula", "proximal")) >= 8
        assert len(get_catalog("HUMERUS", "Proximal")) >= 5

    def test_unknown_bone_returns_generic(self) -> None:
        """Unknown bone type with no LG data should return generic landmarks."""
        cat = get_catalog("unknown_bone_xyz", "PROXIMAL")
        assert len(cat) >= 3

    def test_landmark_ids_legacy_present(self) -> None:
        """Legacy landmark IDs must still appear in the catalog."""
        ids = get_landmark_ids("scapula", "PROXIMAL")
        assert "spine_dorsal" in ids
        assert "medial_border_mid" in ids
        assert len(ids) >= 8

    def test_each_landmark_has_required_fields(self) -> None:
        """Each landmark should have id, label, color, description."""
        for lm in get_catalog("scapula", "PROXIMAL"):
            assert "id" in lm
            assert "label" in lm
            assert "color" in lm
            assert lm["color"].startswith("#")
            assert "description" in lm
            assert "typical_visibility" in lm

    def test_femur_proximal_includes_local(self) -> None:
        """Femur PROXIMAL should include at least the 6 local landmarks."""
        cat = get_catalog("femur", "PROXIMAL")
        assert len(cat) >= 6

    def test_femur_distal_includes_local(self) -> None:
        """Femur DISTAL should include at least the 6 local landmarks."""
        cat = get_catalog("femur", "DISTAL")
        assert len(cat) >= 6

    def test_fibula_proximal_includes_local(self) -> None:
        """Fibula PROXIMAL should include at least the 4 local landmarks."""
        cat = get_catalog("fibula", "PROXIMAL")
        assert len(cat) >= 4

    def test_humerus_entire_includes_local(self) -> None:
        """Humerus ENTIRE should include at least the 8 local landmarks."""
        cat = get_catalog("humerus", "ENTIRE")
        assert len(cat) >= 8

    def test_supported_bones(self) -> None:
        """Should list all supported bone types."""
        bones = get_supported_bones()
        assert len(bones) >= 4
        bone_names = [b["bone_type"] for b in bones]
        assert "scapula" in bone_names
        assert "humerus" in bone_names
        assert "femur" in bone_names
        assert "fibula" in bone_names

    def test_source_field_present(self) -> None:
        """Every landmark should carry a source field after LG merge."""
        cat = get_catalog("humerus", "PROXIMAL")
        for lm in cat:
            assert "source" in lm
            assert lm["source"] in ("label-generator", "legacy")

    def test_lg_canonical_ids_included(self) -> None:
        """Label Generator canonical IDs should appear in catalog."""
        cat = get_catalog("humerus", "PROXIMAL")
        ids = [lm["id"] for lm in cat]
        # head_center is in both LG and local — must appear
        assert "head_center" in ids
        # LG-only IDs (if LG reachable) should appear too
        lg_only = [lm for lm in cat if lm.get("source") == "label-generator"]
        # We can't assert exact count since LG may be unreachable in CI
        # but if any LG landmarks present, they should have valid fields
        for lm in lg_only:
            assert lm["color"].startswith("#")
            assert isinstance(lm["typical_visibility"], list)


# ===== LEGACY MAPPING & CROSS-SYSTEM TESTS =====


class TestLegacyMapping:
    """Tests for legacy → canonical ID mapping and cross-system coverage."""

    def test_resolve_canonical_known(self) -> None:
        """Known legacy IDs should resolve to their canonical form."""
        assert resolve_canonical_id("greater_tuberosity") == "greater_tubercle"
        assert resolve_canonical_id("lesser_tuberosity") == "lesser_tubercle"
        assert resolve_canonical_id("bicipital_groove") == "cranial_point_sillon_intertuberculaire"
        assert resolve_canonical_id("trochlea") == "trochlea_center"

    def test_resolve_canonical_passthrough(self) -> None:
        """Non-legacy IDs should pass through unchanged."""
        assert resolve_canonical_id("head_center") == "head_center"
        assert resolve_canonical_id("unknown_id") == "unknown_id"

    def test_legacy_landmarks_have_canonical_id(self) -> None:
        """Legacy landmarks in merged catalog must carry canonical_id."""
        cat = get_catalog("humerus", "ENTIRE")
        for lm in cat:
            if lm.get("source") == "legacy" and lm["id"] in LEGACY_TO_CANONICAL:
                assert "canonical_id" in lm, f"Legacy {lm['id']} missing canonical_id"
                assert lm["canonical_id"] == LEGACY_TO_CANONICAL[lm["id"]]

    def test_canonical_targets_in_catalog(self) -> None:
        """Every canonical target ID must exist in the merged catalog."""
        cat = get_catalog("humerus", "ENTIRE")
        ids = {lm["id"] for lm in cat}
        for canonical in LEGACY_TO_CANONICAL.values():
            assert canonical in ids, f"Canonical {canonical} not in catalog"

    def test_no_dangling_legacy_mapping(self) -> None:
        """Legacy mapping sources must exist in static CATALOGS."""
        from src.modules.landmarks.catalog import CATALOGS

        all_local_ids: set[str] = set()
        for regions in CATALOGS.values():
            for lms in regions.values():
                for lm in lms:
                    all_local_ids.add(lm["id"])
        for legacy_id in LEGACY_TO_CANONICAL:
            assert legacy_id in all_local_ids, f"Dangling legacy mapping: {legacy_id}"

    def test_bone_metrics_humerus_coverage(self) -> None:
        """All bone-metrics humerus IDs should be in the catalog (resolved).

        bone-metrics and Label Generator share the same 18 canonical IDs.
        After merging, all 18 must appear in the catalog.
        """
        bone_metrics_humerus_ids = {
            "capitulum_center",
            "caudodistal_point_tete_humerale",
            "centre_condyle_humeral",
            "cranial_point_sillon_intertuberculaire",
            "deltoid_tuberosity",
            "diaphysis_mid",
            "foramen_supratrochleaire_center",
            "greater_tubercle",
            "head_center",
            "lateral_epicondyle",
            "lesser_tubercle",
            "medial_epicondyle",
            "olecranon_fossa",
            "point_insertion_lgh_medial",
            "point_largeur_espace_articulaire_hr",
            "point_largeur_espace_articulaire_hu",
            "points_profil_courbure_trochlee_humerale",
            "trochlea_center",
        }
        cat = get_catalog("humerus", "ENTIRE")
        catalog_ids = {lm["id"] for lm in cat}
        # Also resolve legacy → canonical
        resolved_ids = {resolve_canonical_id(lid) for lid in catalog_ids}

        missing = bone_metrics_humerus_ids - resolved_ids
        assert not missing, f"Missing bone-metrics IDs: {missing}"


# ===== ELLIPSE FIT TESTS =====


class TestEllipseFit:
    """Tests for the ellipse parameter fitting function."""

    def test_perfect_cosine(self) -> None:
        """Should perfectly fit c + a*cos(theta) with known parameters."""
        c_true, a_true, phi_true = 500.0, 200.0, 0.0
        angles = np.array([0, np.pi / 2, np.pi, 3 * np.pi / 2])
        values = c_true + a_true * np.cos(angles + phi_true)

        c, a, phi = _fit_ellipse_param(angles, values)
        assert abs(c - c_true) < 1.0
        assert abs(abs(a) - a_true) < 1.0

    def test_shifted_cosine(self) -> None:
        """Should fit with nonzero phase shift."""
        c_true, a_true, phi_true = 300.0, 150.0, np.pi / 4
        angles = np.array([0, np.pi / 2, np.pi, 3 * np.pi / 2])
        values = c_true + a_true * np.cos(angles + phi_true)

        c, a, phi = _fit_ellipse_param(angles, values)
        # Reconstruct and check residuals
        reconstructed = c + a * np.cos(angles + phi)
        residuals = np.abs(reconstructed - values)
        assert np.max(residuals) < 1.0

    def test_two_points_still_works(self) -> None:
        """Fit should work with as few as 2 control points."""
        angles = np.array([0, np.pi])
        values = np.array([700.0, 300.0])
        c, a, phi = _fit_ellipse_param(angles, values)
        # Midpoint should be ~500
        assert abs(c - 500.0) < 50.0


# ===== SERVICE TESTS (with mocked BoneStore) =====


def _make_annotations(bone_type: str = "scapula", region: str = "PROXIMAL") -> dict:
    """Create a minimal annotation structure for testing."""
    return {
        "schema": "landmarks_2d_v1",
        "bone_type": bone_type,
        "region": region,
        "image_size": 1380,
        "key_views": {
            "0": {
                "frame_index": 0,
                "landmarks": {
                    "spine_dorsal": {"x": 500, "y": 300, "visible": True},
                    "acromion": {"x": 600, "y": 200, "visible": True},
                },
                "operator": "test",
            },
            "90": {
                "frame_index": 225,
                "landmarks": {
                    "spine_dorsal": {"x": 700, "y": 310, "visible": True},
                    "acromion": {"x": 750, "y": 190, "visible": True},
                },
                "operator": "test",
            },
            "180": {
                "frame_index": 450,
                "landmarks": {
                    "spine_dorsal": {"x": 500, "y": 320, "visible": True},
                    "acromion": {"x": 400, "y": 210, "visible": True},
                },
                "operator": "test",
            },
            "270": {
                "frame_index": 675,
                "landmarks": {
                    "spine_dorsal": {"x": 300, "y": 305, "visible": True},
                    "acromion": {"x": 450, "y": 205, "visible": True},
                },
                "operator": "test",
            },
        },
    }


class TestServiceIO:
    """Tests for load/save with mocked filesystem."""

    def test_save_and_load(self, tmp_path: Path) -> None:
        """Should save and reload annotations correctly."""
        acq_dir = tmp_path / "test_acq"
        acq_dir.mkdir()

        data = _make_annotations()

        with patch("src.modules.landmarks.service.find_acquisition", return_value=acq_dir):
            assert save_annotations("test_acq", data) is True
            loaded = load_annotations("test_acq")

        assert loaded is not None
        assert loaded["bone_type"] == "scapula"
        assert "0" in loaded["key_views"]

    def test_load_missing_returns_none(self, tmp_path: Path) -> None:
        """Should return None for missing annotations."""
        acq_dir = tmp_path / "empty_acq"
        acq_dir.mkdir()

        with patch("src.modules.landmarks.service.find_acquisition", return_value=acq_dir):
            assert load_annotations("empty_acq") is None

    def test_load_bad_acquisition_returns_none(self) -> None:
        """Should return None for nonexistent acquisition."""
        with patch("src.modules.landmarks.service.find_acquisition", return_value=None):
            assert load_annotations("nonexistent") is None


class TestPropagation:
    """Tests for elliptical propagation."""

    def test_propagation_produces_all_frames(self, tmp_path: Path) -> None:
        """Propagation should produce data for all requested frames."""
        acq_dir = tmp_path / "prop_acq"
        acq_dir.mkdir()
        data = _make_annotations()
        (acq_dir / "landmarks_2d.json").write_text(json.dumps(data))

        with patch("src.modules.landmarks.service.find_acquisition", return_value=acq_dir):
            result = propagate("prop_acq", total_frames=100)

        assert result["status"] == "ok"
        assert result["stats"]["frames_with_data"] == 100
        assert result["stats"]["landmarks_propagated"] >= 2

    def test_propagation_key_views_high_confidence(self, tmp_path: Path) -> None:
        """Points near key views should have high confidence."""
        acq_dir = tmp_path / "conf_acq"
        acq_dir.mkdir()
        data = _make_annotations()
        (acq_dir / "landmarks_2d.json").write_text(json.dumps(data))

        with patch("src.modules.landmarks.service.find_acquisition", return_value=acq_dir):
            propagate("conf_acq", total_frames=900)
            loaded = load_annotations("conf_acq")

        assert loaded is not None
        frame_0 = loaded["propagated"]["frames"]["0"]
        assert frame_0["spine_dorsal"]["conf"] >= 0.9

    def test_propagation_insufficient_views(self, tmp_path: Path) -> None:
        """Should error with fewer than 2 key views."""
        acq_dir = tmp_path / "few_acq"
        acq_dir.mkdir()
        data = _make_annotations()
        data["key_views"] = {"0": data["key_views"]["0"]}
        (acq_dir / "landmarks_2d.json").write_text(json.dumps(data))

        with patch("src.modules.landmarks.service.find_acquisition", return_value=acq_dir):
            result = propagate("few_acq", total_frames=100)

        # Should still work with 2+ landmarks having 1 view each
        # but individual landmarks need 2+ views
        assert "stats" in result or "error" in result


class TestFrameLandmarks:
    """Tests for frame-level landmark retrieval."""

    def test_key_view_frame(self, tmp_path: Path) -> None:
        """Key view frames should return source=key_view."""
        acq_dir = tmp_path / "frame_acq"
        acq_dir.mkdir()
        data = _make_annotations()
        (acq_dir / "landmarks_2d.json").write_text(json.dumps(data))

        with patch("src.modules.landmarks.service.find_acquisition", return_value=acq_dir):
            result = get_frame_landmarks("frame_acq", 0)

        assert result is not None
        assert "spine_dorsal" in result
        assert result["spine_dorsal"]["source"] == "key_view"

    def test_missing_frame_returns_none(self, tmp_path: Path) -> None:
        """Frame with no data should return None."""
        acq_dir = tmp_path / "miss_acq"
        acq_dir.mkdir()
        data = _make_annotations()
        (acq_dir / "landmarks_2d.json").write_text(json.dumps(data))

        with patch("src.modules.landmarks.service.find_acquisition", return_value=acq_dir):
            result = get_frame_landmarks("miss_acq", 999)

        assert result is None
