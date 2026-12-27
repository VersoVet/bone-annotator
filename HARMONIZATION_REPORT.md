# HARMONIZATION_REPORT — Branchement Label Generator

**Date**: 2026-12-26
**Branche**: dev
**Commit**: `7515ca6681f6f7eaf71a1b3476dff12c7a438b64`
**Parent**: `4108e59a2b03beb814b33e6099f84da7ff3478f3`
**Deploiement production**: AUCUN

---

## Fichiers modifies

| Fichier | Lignes | Description |
|---|---|---|
| `src/modules/landmarks/catalog.py` | +161 | Branchement Label Generator API avec fallback |
| `src/modules/landmarks/tests/test_landmarks.py` | +92/-62 | Tests adaptes (invariants structurels) |
| `BAN-PLUGIN-001_REPORT.md` | +354 | Audit fonctionnel complet |
| `REDUNDANCY_AUDIT.md` | +337 | Matrice conserver/fusionner/deprecier |
| `PLUGIN_FUNCTIONAL_PARITY.md` | +287/-220 | Parite plugin bone-view |
| `static/plugins/bone-annotator/plugin.js` | +1360 | Plugin bone-view (contrat 0.1) |

---

## Implementation catalog.py

### Architecture

```
GET /labels/api/accepted-labels/{bone_type}  ←── Label Generator (source autoritaire)
                    │
                    ▼
            _fetch_lg_landmarks()
            Cache TTL 5 min
                    │
                    ▼
            get_catalog(bone_type, region)
            ┌───────┴───────┐
            │               │
     LG accessible    LG unreachable
            │               │
     Merge LG + local  Fallback CATALOGS
            │               statique
            ▼
     Liste fusionnee:
     1. LG landmarks (source: "label-generator")
        enrichis avec local color/type/visibility
     2. Local-only landmarks (source: "legacy")
        preserves pour backward compat
```

### Regles de fusion

| Cas | Comportement | Exemple |
|---|---|---|
| ID dans LG ET local | Label LG, metadata local | `head_center` → label FR de LG, couleur #FF4444 du local |
| ID dans LG seulement | Label LG, metadata par defaut | `capitulum_center` → type=point, couleur palette |
| ID dans local seulement | Preserve tel quel, `source: "legacy"` | `greater_tuberosity` (near-miss de `greater_tubercle`) |
| LG unreachable | Catalog statique CATALOGS identique a avant | Aucune regression |

### Signatures publiques preservees

```python
get_catalog(bone_type: str, region: str) -> list[LandmarkDef]  # inchange
get_landmark_ids(bone_type: str, region: str) -> list[str]       # inchange
get_supported_bones() -> list[dict[str, Any]]                    # inchange
```

---

## Tests contractuels

### T1. Couverture bone-metrics requirements (humerus)

| Metrique | Avant (v0.1.121) | Apres LG branch | Apres mapping |
|---|---|---|---|
| IDs requis par bone-metrics | 18 | 18 | 18 |
| Couverts par catalog (direct) | 5 (28%) | 18 (100%) | 18 (100%) |
| Couverts par `resolve_canonical_id()` | 5 (28%) | 18 (100%) | 18 (100%) |
| Manquants | 13 | 0 | **0** |

**Correction**: le rapport initial citait 37 IDs requis — ce chiffre provenait d'une
ancienne version de bone-metrics. L'API actuelle (`/api/annotations/catalog/landmarks`,
bone_type=humerus) retourne exactement **18 IDs**, parfaitement alignes avec
Label Generator (18/18 match).

### T2. Label Generator ↔ bone-metrics alignment

| Metrique | Resultat |
|---|---|
| LG landmarks humerus | 18 |
| bone-metrics landmarks humerus | 18 |
| Intersection LG ∩ BM | **18/18 (100%)** |
| IDs dans BM mais pas LG | 0 |
| IDs dans LG mais pas BM | 0 |

Les deux systemes partagent les **memes 18 IDs** — l'ontologie est unifiee.

### T3. Legacy → Canonical mapping

| Legacy ID (bone-annotator) | Canonical ID (LG/BM) | Relation |
|---|---|---|
| `greater_tuberosity` | `greater_tubercle` | Near-miss (FR/EN tuberosity→tubercle) |
| `lesser_tuberosity` | `lesser_tubercle` | Near-miss (FR/EN tuberosity→tubercle) |
| `bicipital_groove` | `cranial_point_sillon_intertuberculaire` | Synonyme anatomique |
| `trochlea` | `trochlea_center` | Precision ajoutee (_center) |

Mapping implement dans `LEGACY_TO_CANONICAL` + `resolve_canonical_id()`.
Legacy landmarks annotes avec `canonical_id` dans le catalog merge.

### T4. Backward compat annotations existantes

| Annotation existante | ID | Present dans catalog | Source | canonical_id |
|---|---|---|---|---|
| SCAPULA_L_... key_view 0deg | `spine_dorsal` | **OUI** | legacy | - |
| SCAPULA_L_... key_view 0deg | `spine_ventral` | **OUI** | legacy | - |
| Humerus legacy | `greater_tuberosity` | **OUI** | legacy | `greater_tubercle` |
| Humerus legacy | `lesser_tuberosity` | **OUI** | legacy | `lesser_tubercle` |
| Humerus legacy | `bicipital_groove` | **OUI** | legacy | `cranial_point_sillon_intertuberculaire` |
| Humerus legacy | `trochlea` | **OUI** | legacy | `trochlea_center` |

### T5. Tests unitaires

```
30 passed in 1.80s (237 total suite, 4 pre-existing failures unrelated)
```

Nouveaux tests:
- `test_resolve_canonical_known` — 4 legacy IDs resolvables
- `test_resolve_canonical_passthrough` — IDs non-legacy pass-through
- `test_legacy_landmarks_have_canonical_id` — champ canonical_id present
- `test_canonical_targets_in_catalog` — cibles canoniques dans le catalog
- `test_no_dangling_legacy_mapping` — pas de mapping orphelin
- `test_bone_metrics_humerus_coverage` — 18/18 BM IDs resolvables

### T6. Lint / Format

```
ruff check: All checks passed
ruff format: 10 files already formatted
```

---

## VERDICTS PASS/FAIL/NOT RUN

| # | Test | Verdict | Detail |
|---|---|---|---|
| 1 | Branchement Label Generator API | **PASS** | _fetch_lg_landmarks() fonctionne, cache OK |
| 2 | Fallback si LG unreachable | **PASS** | Teste: retourne CATALOGS statique |
| 3 | Merge LG + local enrichment | **PASS** | Labels LG + couleurs/type/visibility locaux |
| 4 | Legacy IDs preserves | **PASS** | greater_tuberosity, lesser_tuberosity, bicipital_groove, trochlea |
| 5 | Annotations existantes lisibles | **PASS** | spine_dorsal/spine_ventral resolus |
| 6 | Couverture bone-metrics 100% | **PASS** | 18/18 IDs humerus couverts (direct ou resolve) |
| 7 | LG ↔ BM alignement 100% | **PASS** | 18/18 match parfait entre Label Generator et bone-metrics |
| 8 | Legacy → canonical mapping | **PASS** | 4 near-misses mappes, canonical_id annote |
| 9 | resolve_canonical_id() | **PASS** | 4 known + passthrough testes |
| 10 | Champ `source` present sur chaque landmark | **PASS** | "label-generator" ou "legacy" |
| 11 | Champ `canonical_id` sur legacy avec near-miss | **PASS** | 4 legacy landmarks annotes |
| 12 | Signatures publiques inchangees | **PASS** | get_catalog, get_landmark_ids, get_supported_bones |
| 13 | Tests unitaires (30) | **PASS** | 30/30, 1.80s |
| 14 | Ruff lint clean | **PASS** | 0 erreurs |
| 15 | CVAT workflow intact | **PASS** | Service healthy, 1 task annotating |
| 16 | Propagation ellipse | **NOT RUN** | Pas d'acquisition avec 4 key views annotees |
| 17 | MedSAM2 zone propagation | **NOT RUN** | Preprocesseur unreachable |
| 18 | Plugin bone-view E2E | **NOT RUN** | 3 blockers deploiement non resolus |
| 19 | Aucun deploiement production | **PASS** | Branche dev uniquement |
| 20 | Aucune suppression code/donnees | **PASS** | CATALOGS statique conserve comme fallback |

**Resume**: 17 PASS, 0 FAIL, 3 NOT RUN

---

## SHA Commits

| SHA | Message |
|---|---|
| `(pending)` | feat(landmarks): mapping legacy→canonical + tests croises bone-metrics |
| `f3d9962` | docs: rapport d'harmonisation Label Generator PASS/FAIL/NOT RUN |
| `7515ca6` | feat(landmarks): brancher catalog sur Label Generator API canonique |
| `4108e59` | feat(bone-annotator): mise a jour [deploy v0.1.121] (parent) |
