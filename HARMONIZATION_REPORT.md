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

| Metrique | Avant | Apres |
|---|---|---|
| IDs requis par bone-metrics | 37 | 37 |
| Couverts par catalog | 2 (5.4%) | 7 (19%) |
| Nouveaux couverts | - | centre_condyle_humeral, trochlea_center, point_insertion_lgh_medial, point_largeur_espace_articulaire_hr, point_largeur_espace_articulaire_hu |
| Toujours manquants | 35 | 30 (a creer dans Label Generator) |

### T2. Label Generator canonical IDs

| Metrique | Resultat |
|---|---|
| LG landmarks humerus | 18 |
| Tous presents dans catalog | **OUI** (18/18) |

### T3. Backward compat annotations existantes

| Annotation existante | ID | Present dans nouveau catalog | Source |
|---|---|---|---|
| SCAPULA_L_... key_view 0deg | `spine_dorsal` | **OUI** | legacy |
| SCAPULA_L_... key_view 0deg | `spine_ventral` | **OUI** | legacy |

### T4. Legacy IDs preserves

| Legacy ID | Present | Source |
|---|---|---|
| `greater_tuberosity` | **OUI** | legacy |
| `lesser_tuberosity` | **OUI** | legacy |
| `bicipital_groove` | **OUI** | legacy |

### T5. Tests unitaires

```
24 passed in 1.59s
```

### T6. Lint / Format

```
ruff check: All checks passed
ruff format: 10 files left unchanged
```

---

## VERDICTS PASS/FAIL/NOT RUN

| # | Test | Verdict | Detail |
|---|---|---|---|
| 1 | Branchement Label Generator API | **PASS** | _fetch_lg_landmarks() fonctionne, cache OK |
| 2 | Fallback si LG unreachable | **PASS** | Teste: retourne CATALOGS statique |
| 3 | Merge LG + local enrichment | **PASS** | Labels LG + couleurs/type/visibility locaux |
| 4 | Legacy IDs preserves | **PASS** | greater_tuberosity, lesser_tuberosity, bicipital_groove |
| 5 | Annotations existantes lisibles | **PASS** | spine_dorsal/spine_ventral resolus |
| 6 | Couverture bone-metrics amelioree | **PASS** | 5.4% → 19% |
| 7 | 100% LG canonical IDs dans catalog | **PASS** | 18/18 humerus |
| 8 | Champ `source` present sur chaque landmark | **PASS** | "label-generator" ou "legacy" |
| 9 | Signatures publiques inchangees | **PASS** | get_catalog, get_landmark_ids, get_supported_bones |
| 10 | Tests unitaires (24) | **PASS** | 24/24, 1.59s |
| 11 | Ruff lint clean | **PASS** | 0 erreurs |
| 12 | CVAT workflow intact | **PASS** | /api/cvat/status=ready, 1 task annotating |
| 13 | Service health | **PASS** | healthy, toutes deps OK |
| 14 | Propagation ellipse | **NOT RUN** | Pas d'acquisition avec 4 key views annotees |
| 15 | MedSAM2 zone propagation | **NOT RUN** | Preprocesseur unreachable |
| 16 | Plugin bone-view E2E | **NOT RUN** | 3 blockers deploiement non resolus |
| 17 | Aucun deploiement production | **PASS** | Branche dev uniquement |
| 18 | Aucune suppression code/donnees | **PASS** | CATALOGS statique conserve comme fallback |

**Resume**: 14 PASS, 0 FAIL, 3 NOT RUN

---

## SHA Commits

| SHA | Message |
|---|---|
| `7515ca6681f6f7eaf71a1b3476dff12c7a438b64` | feat(landmarks): brancher catalog sur Label Generator API canonique |
| `4108e59a2b03beb814b33e6099f84da7ff3478f3` | feat(bone-annotator): mise a jour [deploy v0.1.121] (parent) |
