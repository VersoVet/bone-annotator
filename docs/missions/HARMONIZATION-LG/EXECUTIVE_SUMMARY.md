# EXECUTIVE SUMMARY — Harmonisation catalogue Label Generator

**Verdict** : COMPLET — 18/18 IDs bone-metrics couverts, 0 régression, 0 déploiement production.

## Résultats principaux

1. **Ontologie unifiée humerus** : bone-annotator, Label Generator et bone-metrics partagent désormais les mêmes 18 IDs canoniques. Le gap ontologique est résolu.

2. **Mapping legacy → canonical** : 4 near-misses identifiés et mappés :
   - `greater_tuberosity` → `greater_tubercle`
   - `lesser_tuberosity` → `lesser_tubercle`
   - `bicipital_groove` → `cranial_point_sillon_intertuberculaire`
   - `trochlea` → `trochlea_center`

3. **Frontend** : palette landmarks affiche `[L]` pour les legacy, tooltip avec `canonical_id` pour les near-misses.

4. **formula-status** corrigé pour résoudre les IDs legacy avant cross-reference bone-metrics.

## Limites

- **Autres bone types** (scapula, femur, fibula) : Label Generator n'a peut-être pas encore tous les IDs. Le fallback statique fonctionne.
- **Ancienne mémoire** citait 37 IDs requis — c'était faux. bone-metrics a exactement 18 IDs humerus (vérifié API 2026-12-27).
- **3 tests NOT RUN** : MedSAM2 propagation (preprocesseur unreachable), plugin bone-view E2E (3 blockers), propagation elliptique (pas d'acquisition annotée).

## Blocages

Aucun blocage. Décision JP en attente sur scénarios rationalisation (A/B/C) — cette mission n'impacte pas cette décision.

## Suites

- Vérifier couverture LG pour scapula, femur, fibula (hors scope mission)
- Résoudre les 3 blockers plugin bone-view (hors scope mission)
- Campagne annotation CVAT S0 pour obtenir gold annotations (hors scope mission)
