# MISSION — Harmonisation catalogue Label Generator

**Mission**: Finaliser l'intégration du catalogue Label Generator API, mapping IDs legacy → canonical, tests croisés bone-metrics, frontend dev.

**Skill**: bone-annotator  
**Branche**: dev  
**Période**: 2026-12-26 — 2026-12-27  
**Dispatched**: Forge missions 5d2c356d-7ef + 3242b64e-a5d  

## Contexte

Le catalogue de landmarks de bone-annotator (`src/modules/landmarks/catalog.py`) était un catalogue statique hardcodé, non connecté à Label Generator (source autoritaire des IDs anatomiques). bone-metrics et Label Generator partageaient déjà 18 IDs canoniques pour l'humérus, mais bone-annotator utilisait des IDs différents (near-misses : `greater_tuberosity` vs `greater_tubercle`, etc.).

## Objectifs

1. Brancher le catalogue sur l'API Label Generator comme source autoritaire
2. Mapper les IDs legacy (bone-annotator) vers les IDs canoniques (LG/BM)
3. Préserver la compatibilité avec les annotations CVAT existantes
4. Tests croisés démontrant la couverture bone-metrics 100%
5. Frontend : affichage source (canonical vs legacy) dans la palette
6. Corriger `formula-status` pour résoudre les IDs legacy

## Périmètre

- **Autorisé** : code catalog.py, routes.py, tests, frontend landmarks.html, rapports
- **Interdit** : déploiement production, modification bone-metrics/label-generator, suppression de code/données

## Contraintes

- Annotations CVAT existantes : intactes
- Fallback statique si Label Generator unreachable
- Pas de modification des signatures publiques existantes
- Aucun accès production

## Dépendances

- Label Generator API (10.0.0.59:9466)
- bone-metrics API (10.0.0.59:9472)
- CVAT (10.0.0.59:8080)

## Critères d'acceptation

- [x] Label Generator API branchée avec cache TTL 5min
- [x] Fallback graceful si LG unreachable
- [x] Legacy IDs préservés (backward compat)
- [x] Legacy → canonical mapping documenté et testé
- [x] 18/18 bone-metrics humerus IDs couverts
- [x] 30+ tests unitaires PASS
- [x] Zéro régression
- [x] Frontend affiche source tag
- [x] formula-status résout les legacy IDs
- [x] Rapports SHA et preuves
