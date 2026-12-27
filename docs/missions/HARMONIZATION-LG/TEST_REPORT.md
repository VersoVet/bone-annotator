# TEST REPORT — Harmonisation catalogue Label Generator

**Environnement** : OnyxDendrite (10.0.0.13), Python 3.12.3, pytest 9.1.1  
**Venv** : /opt/onyx/venv  
**Date** : 2026-12-27  
**Branche** : dev  

## Tests exécutés

### Suite landmarks (30 tests)

```
pytest src/modules/landmarks/tests/test_landmarks.py -v
30 passed in 1.89s
```

| Classe | Tests | Résultat |
|---|---|---|
| TestCatalog | 13 | 13 PASS |
| TestLegacyMapping | 6 | 6 PASS |
| TestEllipseFit | 3 | 3 PASS |
| TestServiceIO | 3 | 3 PASS |
| TestPropagation | 3 | 3 PASS |
| TestFrameLandmarks | 2 | 2 PASS |

### Tests croisés ajoutés (détail)

| Test | Résultat | Vérifie |
|---|---|---|
| test_resolve_canonical_known | **PASS** | 4 legacy IDs → canonical |
| test_resolve_canonical_passthrough | **PASS** | Non-legacy IDs inchangés |
| test_legacy_landmarks_have_canonical_id | **PASS** | Champ canonical_id présent |
| test_canonical_targets_in_catalog | **PASS** | Cibles canoniques dans catalog |
| test_no_dangling_legacy_mapping | **PASS** | Pas de mapping orphelin |
| test_bone_metrics_humerus_coverage | **PASS** | 18/18 IDs bone-metrics couverts |

### Suite complète (241 tests)

```
pytest tests/ src/modules/*/tests/ -q
237 passed, 4 failed in 8.37s
```

**4 échecs préexistants** (non liés à cette mission) :
- `test_qdrant_config` — ImportError `get_qdrant_config` (refactor config antérieur)
- `test_api_config_endpoint` — Clé `qdrant` absente de config
- `test_api_dependencies_endpoint` — 503 (dépendances locales)
- `test_config_loads` — Attribut `QDRANT_HOST` (refactor config)

**Preuve de non-régression** : vérifié avec `git stash` → mêmes 4 échecs sur commit parent.

### Lint

```
ruff check src/modules/landmarks/ — All checks passed
ruff format --check src/modules/landmarks/ — 10 files already formatted
```

## Tests NOT RUN

| Test | Raison |
|---|---|
| Propagation elliptique E2E | Pas d'acquisition avec 4 key views annotées |
| MedSAM2 zone propagation | Preprocesseur unreachable (OnyxGlia down) |
| Plugin bone-view E2E | 3 blockers déploiement non résolus |
| Frontend landmarks.html | Pas de serveur dev démarré (Synapse) |

## Services vérifiés

| Service | État | Méthode |
|---|---|---|
| Label Generator (9466) | **OK** | curl API, 18 landmarks humerus |
| bone-metrics (9472) | **OK** | curl API, 18 landmarks humerus (catalog) |
| bone-annotator (9468) | **healthy** | curl /health |
| CVAT (8080) | **OK** | health check |
