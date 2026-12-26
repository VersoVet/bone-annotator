# AUDIT DE REDONDANCE — bone-annotator vs bone-morphometry / bone-view

**Date**: 2026-12-26
**Directive**: JP — Architecture minimale, audit non destructif
**Branche**: dev (aucun deploiement)

---

## 1. INVENTAIRE COMPARATIF

### 1.1 Chiffres cles

| Metrique | bone-annotator | bone-morphometry |
|---|---|---|
| Version deployee | 0.1.121 | 0.1.80 |
| Port | 9468 | 9475 |
| Modules | 17 | 22 |
| Endpoints REST | ~95 | ~60 |
| Pages UI | 5 (index, annotations, landmarks, learning, settings) | 1 (review.html) + archives |
| Tables PostgreSQL | 8 | ~5 |
| Acquisitions traitees | 1 task annotating, 5 silver annotations | 110 cached, 28 experiment sets, GT-01 finalise |
| MedSAM2 | Zone propagation (host unreachable) | Segmentation core hybrid (10.0.0.73:9473, actif) |
| CVAT | Full lifecycle (create/sync/delete/users/projects) | Export-only (primitives → shapes) |
| Plugin bone-view | Developpe, non deploye (3 blockers) | Deploye et fonctionnel |
| Activite recente | Faible (1 task en cours) | Forte (28 benchmark sets dec. 2026) |

### 1.2 Perimetre fonctionnel

```
                     bone-annotator                    bone-morphometry
                     ┌──────────────────┐             ┌──────────────────────┐
ANNOTATION HUMAINE   │ CVAT lifecycle   │             │                      │
                     │ Task workflow    │             │                      │
                     │ Frame annotations│             │                      │
                     │ Quality tiers    │             │                      │
                     ├──────────────────┤             ├──────────────────────┤
LANDMARKS 2D         │ Catalog (hardcode)│            │                      │
                     │ Key views        │             │                      │
                     │ Propagation      │             │                      │
                     │ Contour editing  │             │                      │
                     ├──────────────────┤             ├──────────────────────┤
SEGMENTATION IA      │ Pre-annot YOLO   │  RECOUVREMENT │ Hybrid OTSU+MedSAM2│
                     │ MedSAM2 zone     │  <────────>   │ Batch propagation  │
                     │ SAM proxy        │             │ Fusion smart        │
                     │                  │             │ Mask generations    │
                     ├──────────────────┤             ├──────────────────────┤
REVIEW / VALIDATION  │ Task validate    │  RECOUVREMENT │ Review V2 bundle   │
                     │ (accept/reject)  │  <────────>   │ GT campaigns       │
                     │                  │             │ Benchmark verdicts  │
                     │                  │             │ QC-01/GT-02         │
                     ├──────────────────┤             ├──────────────────────┤
ML TRAINING          │ YOLO dataset     │             │                      │
                     │ Training jobs    │             │                      │
                     │ Active learning  │             │                      │
                     ├──────────────────┤             ├──────────────────────┤
MORPHOMETRIE         │ Formula status   │  RECOUVREMENT │ Primitives fitting │
                     │ (read-only)      │  <────────>   │ bone-metrics bridge│
                     │                  │             │ Angle profiles     │
                     │                  │             │ SSM atlas          │
                     │                  │             │ Criteria mgmt      │
                     ├──────────────────┤             ├──────────────────────┤
INFRA / CACHE        │ Frame imaging    │  RECOUVREMENT │ Preview cache      │
                     │ PNG cache        │  <────────>   │ Thumbnail HDF5     │
                     │ Prefetch         │             │ BoneStore SDK      │
                     │ Sources (NFS)    │             │ Local cache sync   │
                     ├──────────────────┤             ├──────────────────────┤
DASHBOARD/EVENTS     │ SSE pipeline     │             │                      │
                     │ Embeddings       │             │                      │
                     │ Dashboard metrics│             │                      │
                     └──────────────────┘             └──────────────────────┘
```

---

## 2. MATRICE CONSERVER / FUSIONNER / DEPRECIER

### Legende
- **C** = CONSERVER dans bone-annotator (brique unique, valeur prouvee)
- **F** = FUSIONNER vers bone-morphometry (redondant, morphometry fait mieux)
- **D** = DEPRECIER (supprimer a terme, faible valeur)
- **M** = MIGRER vers autre skill (bone-view, label-generator, etc.)

| # | Fonction bone-annotator | Module | Verdict | Justification | Risque migration |
|---|---|---|---|---|---|
| 1 | CVAT full lifecycle | annotation, cvat | **D** | JP demande etude abandon CVAT ; bone-morphometry ne l'utilise que pour export one-way ; 1 seule task active | Moyen — 1 task en cours, 5 annotations silver existantes |
| 2 | Annotation task workflow | annotation | **D** | Couplage CVAT ; bone-morphometry Review V2 + GT campaigns couvrent la validation | Moyen — table annotation_tasks a preserver |
| 3 | Pre-annotation YOLO/CPU | annotation | **D** | Lié au workflow CVAT ; bone-morphometry hybrid pipeline est superieur | Faible — 0 training runs actifs |
| 4 | MedSAM2 zone propagation (landmarks) | landmarks | **C** | Usage different de morphometry : propagation contour interactif frame-par-frame pour landmarks | Nul — independant |
| 5 | Landmarks 2D catalog + annotations | landmarks | **C** | Brique UNIQUE : annotation manuelle de points anatomiques sur key views | Nul |
| 6 | Landmarks key view navigation | landmarks | **C** | Essentiel pour annotation landmarks, lie a bone-rotation calibration | Nul |
| 7 | Landmarks propagation ellipse | landmarks | **C** | Interpolation temporelle des points entre key views — unique | Nul |
| 8 | Contour detection (Otsu local) | landmarks | **C** | Detection locale dans bbox, complementaire a MedSAM2 | Nul |
| 9 | Formula status (bone-metrics bridge) | landmarks | **C** | Read-only check des formules satisfiables — utile pour guidage | Nul |
| 10 | BoneSeg active learning | boneseg | **F→bone-co-learning** | Pipeline active learning (catalog sync, suggestions, decisions) ; bone-co-learning (port 9480) est deja actif | Moyen — tables learning_decisions, test_sets |
| 11 | ML YOLO dataset export | ml | **F→bone-ml** | bone-ml (9463) est le service ML dédié ; l'export est un wrapper | Faible |
| 12 | ML training jobs | ml | **F→bone-ml** | Wrapper autour de ml-compute ; bone-ml gere deja | Faible |
| 13 | Frame imaging / PNG cache | imaging | **F→bone-view** | bone-view et bone-morphometry ont deja leurs propres caches | Faible |
| 14 | Sources / BoneStore browsing | sources, bonestore | **F→bone-pipeline** | bone-pipeline (9471) est le service BoneStore dédié | Faible |
| 15 | Embeddings pgvector | embeddings | **D** | Pas d'usage constate (stats endpoint, bone_atlas collection) | Nul — pas de donnees |
| 16 | Dashboard SSE events | dashboard | **D** | Pas de consommateur connu | Nul |
| 17 | Labels proxy (label-generator) | labels | **M→label-generator** | Proxy transparent, les consommateurs peuvent appeler label-gen directement | Nul |
| 18 | Admin / settings | admin | **D** si annotator deprecie | Lie au lifecycle annotator | Faible |
| 19 | Preparation (imaging-sdk) | preparation | **F→bone-morphometry** | bone-morphometry a ses propres pipelines de preparation | Faible |
| 20 | SAM/MedSAM2 proxy | annotation | **F→bone-morphometry** | bone-morphometry est le proprietaire MedSAM2 | Faible |
| 21 | Plugin bone-view (plugin.js) | static/plugins | **C** si landmarks conserves | Plugin landmarks pour bone-view — utile si landmarks survit | Nul |
| 22 | CVAT label sync | cvat | **D** | Lie a CVAT | Faible |

### Resume des verdicts

| Verdict | Count | Fonctions |
|---|---|---|
| **CONSERVER (C)** | 7 | Landmarks 2D (catalog, annotations, key views, propagation ellipse, contour, MedSAM2 zone, formula status) + plugin bone-view |
| **FUSIONNER (F)** | 7 | Active learning → bone-co-learning, ML → bone-ml, imaging → bone-view, sources → bone-pipeline, preparation → morphometry, SAM proxy → morphometry |
| **DEPRECIER (D)** | 7 | CVAT lifecycle, task workflow, pre-annotation, embeddings, dashboard SSE, label proxy, admin |
| **MIGRER (M)** | 1 | Labels proxy → label-generator direct |

---

## 3. ANALYSE CVAT — ETUDE ABANDON

### 3.1 Couplage actuel

bone-annotator est PROFONDEMENT couple a CVAT :

| Composant | Dependance CVAT |
|---|---|
| `src/modules/cvat/` | 10 endpoints d'API CVAT directe |
| `src/modules/annotation/routes.py` | Task create/delete/sync via CVAT |
| `src/modules/annotation/background.py` | prepare_and_upload cree des tasks CVAT |
| `src/modules/annotation/cvat_sync.py` | Sync bidirectionnel CVAT ↔ PostgreSQL |
| `bone_annotations.annotation_tasks` | Colonne `cvat_task_id` |
| `bone_annotations.cvat_projects` | Table entiere = mapping bone_type → CVAT project |
| `boneseg/active-learning/run` | Cree des tasks CVAT automatiquement |
| `annotations.html` | UI de gestion des tasks CVAT |

### 3.2 Donnees en jeu

| Donnee | Volume | Risque perte |
|---|---|---|
| annotation_tasks | 1 (annotating) | Faible — 1 seule task |
| frame_annotations (silver) | 5 | Moyen — annotations manuelles |
| cvat_projects | ~1-2 | Nul — config |
| CVAT server tasks | Quelques-unes | A archiver avant abandon |

### 3.3 Ce que CVAT apporte que bone-morphometry n'a pas

| Capacite CVAT | Alternative bone-morphometry |
|---|---|
| Annotation frame-par-frame avec outils dessin | Review V2 viewer + MedSAM2 guided segmentation |
| Multi-annotateur (assignee) | Pas d'equivalent (single operator) |
| Label management (project-level) | label-generator (externe) |
| Import/export standard (CVAT XML, COCO, YOLO) | GOLD package export + NFS |
| Historique annotations (undo/redo) | Pas d'equivalent |

### 3.4 Plan d'abandon CVAT propose

**Phase 1 — Gel (immediate, sans modification)**
- Ne plus creer de nouvelles tasks CVAT
- Completer la task en cours (#1 annotating)
- Exporter les annotations existantes (frame_annotations) vers backup

**Phase 2 — Decouplage (si decision JP positive)**
- Desactiver les endpoints CVAT dans bone-annotator (flag config, pas suppression code)
- Remplacer le workflow d'annotation par bone-morphometry Review V2 pour la validation des masques
- Conserver les landmarks 2D (aucun lien CVAT)

**Phase 3 — Nettoyage (long terme)**
- Supprimer les modules cvat/, annotation/background.py, annotation/cvat_sync.py
- Migrer les frame_annotations utiles vers le schema bone-morphometry
- Retirer CVAT du health check

### 3.5 Rollback

Si l'abandon CVAT echoue :
1. Le code CVAT n'est PAS supprime (desactive par flag)
2. Les donnees PostgreSQL sont intactes
3. Le serveur CVAT reste installe
4. Reactiver = changer un flag de config

---

## 4. ARCHITECTURE MINIMALE PROPOSEE

### 4.1 Cible

```
bone-view (UI host, port 9476)
├── Plugin bone-metrics-analysis  — Landmarks metrique + compute
├── Plugin bone-annotator         — Landmarks 2D annotation + propagation
├── Plugin bone-review            — Review masques (bone-morphometry)
└── Socle viewer + cache + overlays + timeline

bone-morphometry (port 9475) — PROPRIETAIRE
├── Segmentation (hybrid OTSU+MedSAM2, fusion-smart)
├── Mask generations (versioned, HDF5)
├── Review V2 (bundle .pack, thumbnail+mask+axes)
├── Validation campaigns (GT-01, GT-02, QC)
├── Benchmark human verdicts
├── Morphometry (primitives, angles, SSM)
├── CVAT export (one-way, si necessaire)
└── Correction MedSAM2

bone-annotator (port 9468) — COUCHE LEGERE (si valeur prouvee)
├── Landmarks 2D (catalog, key views, propagation ellipse, contour)
├── MedSAM2 zone propagation (interactif)
├── Formula status bridge (bone-metrics)
└── Plugin bone-view

label-generator (port 9466) — PROPRIETAIRE TAXONOMIE
├── Labels canoniques (zones, landmarks, structures, criteria)
├── Provenance scientifique (DOI/Zotero)
└── Export CVAT/YOLO/COCO

bone-metrics (port 9472) — PROPRIETAIRE MESURES
├── Formules morphometriques
├── Compute depuis primitives/landmarks
└── Criteres + classification
```

### 4.2 Modules bone-annotator a SUPPRIMER si architecture minimale

| Module actuel | Taille (endpoints) | Remplacement |
|---|---|---|
| annotation/ (workflow CVAT) | 16 endpoints | bone-morphometry Review V2 |
| cvat/ | 10 endpoints | Abandon CVAT |
| boneseg/ (active learning) | 11 endpoints | bone-co-learning (deja actif) |
| ml/ (YOLO training) | 7 endpoints | bone-ml (deja actif) |
| imaging/ (frame cache) | 9 endpoints | bone-view cache |
| sources/ (BoneStore) | 3 endpoints | bone-pipeline |
| preparation/ | 5 endpoints | bone-morphometry |
| embeddings/ | 4 endpoints | Pas d'usage |
| dashboard/ | 7 endpoints | Pas de consommateur |
| data/ | 0 endpoints | Legacy |
| storage/ | 0 endpoints | Partiel — garder pg_utils pour landmarks |
| admin/ | 5 endpoints | Reduit au minimum |

**Resultant**: bone-annotator passerait de ~95 endpoints a ~20 (landmarks + health + plugin)

### 4.3 Ce qui RESTE dans bone-annotator minimal

```
bone-annotator-light/
├── src/
│   ├── main.py                    # FastAPI minimal
│   ├── core/routes.py             # /health, /ready, /pages
│   └── modules/
│       └── landmarks/             # 18 endpoints CONSERVES
│           ├── routes.py
│           ├── service.py
│           ├── catalog.py         # → A migrer vers label-generator
│           ├── acq_index.py
│           ├── contour.py
│           ├── preview_cache.py
│           └── propagate_medsam2.py
├── static/
│   ├── landmarks.html             # UI standalone (garde pour dev/debug)
│   └── plugins/bone-annotator/    # Plugin bone-view
└── manifest.json
```

---

## 5. DEPENDANCES ET RISQUES MIGRATION

### 5.1 Dependances sortantes de bone-annotator (qui consomme bone-annotator?)

| Consommateur | Endpoint consomme | Impact si bone-annotator disparait |
|---|---|---|
| bone-view plugin | /api/landmarks/* | BLOQUE — plugin ne fonctionne plus |
| bone-morphometry | /api/cvat/export (indirect) | NUL — morphometry a son propre export |
| Dashboard Onyx | /health, /pages | COSMETIC — service disparait du portail |
| Aucun autre skill | - | - |

**Conclusion**: seul bone-view plugin depend de bone-annotator. Si landmarks migre dans bone-morphometry, le plugin doit etre repointe.

### 5.2 Risques

| Risque | Impact | Mitigation |
|---|---|---|
| Perte des 5 frame_annotations silver | Donnees manuelles perdues | Backup PostgreSQL avant migration |
| Task CVAT #1 en cours abandonnee | Annotation incomplete | Completer la task d'abord |
| Plugin bone-view non deploye | Pas de regression | Plugin jamais ete en production |
| IDs landmarks orphelins (ontologie) | Annotations existantes incompatibles | Script de mapping ID avant migration |
| Serveur CVAT inutile | Ressources gaspillees | Peut etre eteint (pas d'autre consommateur) |

---

## 6. VERDICTS PASS/FAIL/NOT RUN

| # | Test | Verdict | Detail |
|---|---|---|---|
| 1 | bone-annotator service sain | **PASS** | v0.1.121, toutes deps OK sauf preprocessing |
| 2 | bone-morphometry service sain | **PASS** | v0.1.80, pg=true |
| 3 | bone-morphometry Review V2 fonctionnel | **PASS** | 110 acq cached, 8 avec masks+thumb+axes |
| 4 | bone-morphometry Benchmark actif | **PASS** | 28 experiment sets, strategies multiples |
| 5 | bone-morphometry GT campaigns | **PASS** | GT-01 avec 2 samples final (SAM-assisted) |
| 6 | bone-morphometry MedSAM2 segmentation | **PASS** | Host 10.0.0.73:9473 actif (GPU) |
| 7 | bone-annotator MedSAM2 propagation | **FAIL** | Host unreachable (10.0.0.8:9480 eteint, 10.0.0.59:9480 = bone-co-learning) |
| 8 | bone-annotator CVAT workflow | **PASS** | 1 task annotating, CVAT v2.72.0 operationnel |
| 9 | bone-annotator usage reel significatif | **FAIL** | 1 task, 5 silver, 0 training, 0 gold |
| 10 | bone-annotator plugin bone-view deploye | **FAIL** | 3 blockers (proxy, fichier, registration) |
| 11 | Label ontology coherente 3 systemes | **FAIL** | 81% orphan rate bone-metrics, 4 near-misses, catalog hardcode |
| 12 | Redondance segmentation identifiee | **PASS** | morphometry = owner, annotator = wrapper |
| 13 | Redondance review identifiee | **PASS** | morphometry Review V2 >> annotator validate task |
| 14 | Briques uniques identifiees | **PASS** | Landmarks 2D = unique a bone-annotator |
| 15 | Plan rollback defini | **PASS** | Flag-based disable, pas de suppression code |
| 16 | Donnees existantes preservees | **PASS** | Aucune suppression, audit non destructif |
| 17 | Pas de duplication code morphometry | **PASS** | Aucun code copie |
| 18 | bone-annotator ML training actif | **FAIL** | 0 training runs, 0 datasets exportes |
| 19 | bone-annotator active learning actif | **FAIL** | catalog_total=0, test_set_total=0 |
| 20 | bone-morphometry remplace validation CVAT | **PASS** | GT campaigns + benchmark verdicts |

**Resume**: 11 PASS, 6 FAIL, 0 NOT RUN

---

## 7. RECOMMANDATION

### Scenario A — bone-annotator MINIMAL (recommande)
Conserver uniquement le module landmarks (18 endpoints, ~300 LOC utiles).
Deprecier tout le reste. bone-morphometry est proprietaire de la segmentation et de la review.
**Effort**: Faible (flag disable, pas de refactoring)

### Scenario B — ABSORPTION dans bone-morphometry
Migrer landmarks dans bone-morphometry comme module supplementaire.
bone-annotator disparait completement.
**Effort**: Moyen (migration code + plugin repointing + tests)

### Scenario C — Statu quo
Ne rien changer. bone-annotator continue a exister avec ses 95 endpoints sous-utilises.
**Effort**: Nul, mais dette technique croissante

### Decision requise de JP avant toute action :
1. Conserver bone-annotator comme couche legere landmarks ? (Scenario A)
2. Absorber landmarks dans bone-morphometry ? (Scenario B)
3. Abandonner CVAT ? (Phase 1 gel immediat possible sans risque)
4. Migrer le catalog hardcode vers label-generator ? (prerequis ontologie)
