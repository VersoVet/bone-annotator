# HANDOFF — Harmonisation catalogue Label Generator

**Date** : 2026-12-27  
**Branche** : dev  
**Skill** : bone-annotator  
**Statut** : DEVELOPMENT_COMPLETE  

## Modifications

| Fichier | Description |
|---|---|
| `src/modules/landmarks/catalog.py` | LG API integration, LEGACY_TO_CANONICAL, resolve_canonical_id(), canonical_id annotation |
| `src/modules/landmarks/routes.py` | formula-status résout legacy IDs |
| `src/modules/landmarks/tests/test_landmarks.py` | 6 tests croisés mapping/couverture BM |
| `static/landmarks.html` | Source badge [L] + tooltip canonical_id |
| `HARMONIZATION_REPORT.md` | Rapport complet avec verdicts |
| `docs/missions/HARMONIZATION-LG/*` | MISSION, EXECUTIVE_SUMMARY, TECHNICAL_REPORT, TEST_REPORT, HANDOFF |

## SHA Commits

| SHA | Message |
|---|---|
| `3d2b91a` | feat(landmarks): mapping legacy→canonical IDs + tests croisés bone-metrics |
| `f3d9962` | docs: rapport d'harmonisation Label Generator PASS/FAIL/NOT RUN |
| `7515ca6` | feat(landmarks): brancher catalog sur Label Generator API canonique |
| `(pending)` | feat(landmarks): formula-status resolve, frontend source badges, mission reports |

## Signatures et contrats

- **API get_catalog()** : signatures inchangées, retour enrichi (champs `source`, `canonical_id`)
- **API resolve_canonical_id()** : nouvelle fonction publique
- **API /api/landmarks/formula-status** : résout désormais les legacy IDs (breaking fix — plus de faux négatifs)
- **LEGACY_TO_CANONICAL** : constante exportée, 4 mappings

## Versions

| Composant | Version |
|---|---|
| bone-annotator | 0.1.121 (code non déployé, dev branch seulement) |
| Label Generator | API accessible, 18 IDs humerus |
| bone-metrics | 0.1.21, 292 landmarks (18 humerus) |

## Consommateurs affectés

- **Frontend landmarks.html** : affiche source tags, pas de breaking change
- **bone-view plugin** : non affecté (utilise même API catalog)
- **bone-metrics** : non modifié
- **label-generator** : non modifié

## Blocages

Aucun blocage lié à cette mission.

## Prochaines missions possibles

1. **Vérifier LG coverage scapula/femur/fibula** — d'autres bone types peuvent avoir des gaps
2. **Plugin bone-view** — résoudre les 3 blockers (proxy whitelist, file copy, HTML registration)
3. **Campagne annotation CVAT S0** — obtenir gold annotations pour débloquer BoneSeg training
4. **Rationalisation bone-annotator** — attendre décision JP (scénarios A/B/C)

## Qualification

- **Développement** : COMPLETE
- **Tests** : 30/30 PASS (+ 237 suite complète, 4 préexistants)
- **Validation scientifique** : N/A (pas d'algorithme nouveau)
- **Déploiement** : AUCUN (branche dev uniquement)
