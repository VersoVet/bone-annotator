# BAN-PLUGIN-001 — Audit Fonctionnel Complet

**Date**: 2026-12-26
**Auditeur**: Claude Code (Opus 4.6)
**Branche**: dev
**Scope**: bone-annotator v0.1.121, plugin bone-view, CVAT, landmarks, MedSAM2, label-generator, bone-metrics, bibliographie

---

## 1. VERDICTS PAR CATEGORIE

| # | Categorie | Verdict | Blockers |
|---|---|---|---|
| 1 | **Service bone-annotator** | **PASS** | - |
| 2 | **Service bone-view** | **PASS** | - |
| 3 | **Service label-generator** | **PASS** | - |
| 4 | **Service bone-metrics** | **PASS** | - |
| 5 | **Service CVAT** | **PASS** | - |
| 6 | **Service bone-rotation** | **PASS** | model_loaded=false (normal, charge on-demand) |
| 7 | **MedSAM2 preprocessor (OnyxGlia)** | **FAIL** | 10.0.0.8:9480 unreachable |
| 8 | **bone-annotator preprocessing** | **FAIL** | reachable=false (10.0.0.59:9480 = bone-co-learning, pas MedSAM2) |
| 9 | **Plugin deploiement bone-view** | **FAIL** | 3 blockers (proxy, fichier, registration) |
| 10 | **API landmarks CRUD** | **PASS** | Load/save/catalog fonctionnels |
| 11 | **API landmarks prefetch** | **PASS** | Endpoint repond, etat idle |
| 12 | **API landmarks propagation ellipse** | **NOT RUN** | Pas d'acquisition avec 4 key views annotees |
| 13 | **API landmarks MedSAM2** | **NOT RUN** | Preprocessor unreachable |
| 14 | **API CVAT workflow** | **PASS** | 1 task annotating, 2 users, profiles definis |
| 15 | **Coverage tracking** | **PASS** | 500 acquisitions, 1 partial, 499 none |
| 16 | **Formula status** | **PASS** | Endpoint fonctionne mais vide (ecart IDs) |
| 17 | **Label ontology consolidation** | **FAIL** | Ecarts critiques (voir section 3) |
| 18 | **Provenance bibliographique** | **FAIL** | Aucune provenance sur labels/landmarks |
| 19 | **Plugin code (plugin.js)** | **PASS** | Conforme contrat 0.1, syntaxe OK |
| 20 | **Annotations multi-os** | **NOT RUN** | Non implemente |

**Resume**: 10 PASS, 5 FAIL, 3 NOT RUN, 2 PASS avec reserve

---

## 2. SERVICES DEPLOYED — DETAIL

### 2.1 bone-annotator (10.0.0.59:9468) — PASS
```
version: 0.1.121
dependencies: bonestore=true, postgres=true, pgvector=true, cvat=true, redis=true
preprocessing: mode=local, host=10.0.0.59:9480, reachable=false
```
- Toutes les dependances backend sont saines
- Le preprocessing (MedSAM2) est declare sur port 9480 local mais ce service est bone-co-learning, pas MedSAM2

### 2.2 bone-view (10.0.0.59:9476) — PASS
```
version: 0.2.7
upstream: rotation=ok, morphometry=ok, metrics=ok
```

### 2.3 MedSAM2 — FAIL
- **OnyxGlia (10.0.0.8:9480)**: UNREACHABLE (ancien host, probablement eteint)
- **OnyxSynapse (10.0.0.59:9480)**: Repond mais c'est `bone-co-learning` (loops_total=77), PAS MedSAM2
- **Impact**: Propagation de zone MedSAM2 impossible, contour detection potentiellement affectee

### 2.4 CVAT (10.0.0.59:8080) — PASS
```
version: 2.72.0
users: jpl (id=2), admin (id=1)
tasks: 1 annotating, 5 silver tier annotations
```

---

## 3. LABEL ONTOLOGY CONSOLIDATION — FAIL (CRITIQUE)

### 3.1 Diagnostic: catalog hardcode

Le catalog de bone-annotator est **hardcode dans `src/modules/landmarks/catalog.py`** (468 lignes, dictionnaire Python statique). Il ne consomme **PAS** l'API label-generator.

```
bone-annotator catalog humerus (8 IDs):
  head_center, greater_tuberosity, lesser_tuberosity, bicipital_groove,
  diaphysis_mid, medial_epicondyle, lateral_epicondyle, trochlea

label-generator landmarks humerus (18 IDs):
  capitulum_center, head_center, diaphysis_mid, greater_tubercle,
  lesser_tubercle, medial_epicondyle, lateral_epicondyle, trochlea_center,
  deltoid_tuberosity, olecranon_fossa, + 8 autres

label-generator zones humerus (54 IDs):
  diaphyse_humerale, epiphyse_proximale, capitulum, sillon_intertuberculaire, ...
```

### 3.2 Ecarts de nommage (near-misses)

| bone-annotator ID | label-generator ID | Meme anatomie | Type |
|---|---|---|---|
| `greater_tuberosity` | `greater_tubercle` | Oui | Naming EN vs EN |
| `lesser_tuberosity` | `lesser_tubercle` | Oui | Naming EN vs EN |
| `bicipital_groove` | `sillon_intertuberculaire` | Oui | EN vs FR |
| `trochlea` | `trochlee_humerale` | Probablement | EN vs FR |

### 3.3 bone-metrics requirements vs catalogues

bone-metrics definit 17 criteres pour l'humerus necessitant **37 landmarks uniques**.

| Source | Landmarks couverts | Couverture |
|---|---|---|
| bone-annotator catalog | 2/37 (head_center, diaphysis_mid) | **5.4%** |
| label-generator landmarks | 7/37 | **18.9%** |
| **Orphelins** (ni l'un ni l'autre) | **30/37** | **81.1%** |

**30 IDs requis par bone-metrics n'existent dans aucun catalogue** :
hum_endo_caud, hum_perio_lat, trochlea_rim_point, trochlear_notch, radial_head_articular_center, anconeal_process, medial_coronoid, etc.

### 3.4 Champs manquants

| Champ | bone-annotator | label-generator | Requis |
|---|---|---|---|
| `synonyms` | Absent | Absent dans accepted-labels | Oui (affichage sans doublons) |
| `source` / provenance | Absent | Absent | Oui (DOI/Zotero) |
| `confidence` | Absent | Absent | Oui (statut scientifique) |
| `geometry_type` | `type` = point/zone | Absent | Oui (annotation geometrique) |
| `parent_id` (hierarchie) | Absent | Absent dans accepted-labels | Oui (os > portion > structure) |

### 3.5 Actions requises (non deployees)

1. **bone-annotator doit consommer label-generator** au lieu du catalog hardcode
2. **Mapping de synonymes** entre les 3 systemes (bone-annotator, label-gen, bone-metrics)
3. **Enrichir label-generator** avec les 30 IDs orphelins requis par bone-metrics
4. **Ajouter provenance** : DOI, Zotero key, page, section pour chaque label
5. **Ajouter geometry_type** dans label-generator accepted-labels
6. **Differencer** annotations geometriques (landmarks 2D) vs criteres calcules (bone-metrics)

---

## 4. PLUGIN BONE-VIEW — BLOCKERS DEPLOIEMENT

### 4.1 Proxy whitelist (BLOCKER 1)

Le proxy de bone-view est **hardcode dans `src/modules/catalog/routes.py`** :
```python
_SERVICE_URLS = {
    "bone-rotation": "http://10.0.0.59:9474",
    "bone-rotation-inference": "http://10.0.0.73:9480",
    "bone-morphometry": "http://127.0.0.1:9475",
    "bone-metrics": "http://127.0.0.1:9472",
    "bone-pipeline": "http://10.0.0.59:9471",
}
```

**`bone-annotator` est ABSENT**. Le plugin appelle `ctx.api.external('bone-annotator')` → passe par `/api/proxy/bone-annotator/...` → **404/403**.

**Note**: la configuration n'est PAS dans `config/bone-view.yaml` (pas de section proxy). Elle est dans le code Python. La doc PLUGIN_FUNCTIONAL_PARITY.md suggerait de modifier le YAML — c'est faux.

**Correctif requis** (dans bone-view, pas bone-annotator):
```python
_SERVICE_URLS["bone-annotator"] = "http://127.0.0.1:9468"
_ALLOWED_PREFIXES["bone-annotator"] = [
    "/api/landmarks/", "/api/annotation/tasks", "/health"
]
```

### 4.2 Plugin non copie (BLOCKER 2)

```
bone-view/static/plugins/ contient:
  bone-metrics-analysis/  demo-alpha/  demo-beta/  mask-fixture/
```
`bone-annotator/` absent. Le fichier `static/plugins/bone-annotator/plugin.js` existe dans le repo bone-annotator mais n'a pas ete copie/symlinke dans bone-view.

### 4.3 Plugin non enregistre (BLOCKER 3)

Aucune reference a `bone-annotator` dans les fichiers HTML de bone-view. Le plugin n'est pas `import`-e ni `register`-e.

### 4.4 Code du plugin (plugin.js) — PASS

| Check | Resultat |
|---|---|
| Champs manifest obligatoires | OK (id, name, ownerSkill, pluginVersion, contractVersion, activate, deactivate) |
| contractVersion compatible | 0.1 = 0.1 OK |
| id kebab-case | `bone-annotator` OK |
| activate() async | OK |
| deactivate() cleanup | OK (off events, null state) |
| Pas de DOM hors ctx.el | OK (utilise panels + overlays) |
| Pas de fetch() direct | OK (utilise ctx.api.external) |
| Pas de setInterval global | OK |
| Pas de window.* globals | OK |
| Syntaxe equilibree | OK (braces 324/324, parens 601/601) |
| Lignes | 1360 |

---

## 5. TESTS E2E — RESULTATS

### 5.1 Landmarks CRUD — PASS
```
GET /api/landmarks/catalog/supported → 7 bone types
GET /api/landmarks/catalog/humerus/PROXIMAL → 5 landmarks
GET /api/landmarks/acquisitions → 500 acquisitions, scanning=true
GET /api/landmarks/coverage → 500 entries (1 partial, 499 none)
GET /api/landmarks/SCAPULA_L_... → schema landmarks_2d_v1, 1 key view, 2 zones with contours
GET /api/landmarks/formula-status/scapula/PROXIMAL → repond sans erreur (0 formulas)
```

### 5.2 Annotation workflow — PASS
```
GET /api/annotation/tasks?limit=5 → 1 task (annotating)
GET /api/cvat/users → 2 users (jpl, admin)
GET /api/admin/tracking → 1 annotating, 5 silver tier
GET /api/annotation/profiles/schema → profiles morphologie, detail_osseux
```

### 5.3 MedSAM2 propagation — NOT RUN
Preprocesseur unreachable. Derniere propagation connue: contours sauvegardes sur SCAPULA_L (spine_dorsal + spine_ventral avec contours).

### 5.4 Bibliographie — PASS (partiel)
```
Biblio search "humeral head landmarks" → 3 resultats (score 0.68-0.70)
Articles pertinents trouves (Elbow Joint, 3D osteometric landmarks, forelimb morphometrics)
```
Mais aucune liaison provenance→label dans le systeme.

---

## 6. COORDINATION LABEL-ONTOLOGY-CONSOLIDATION

### 6.1 Etat actuel de la chaine labels→annotations→criteres

```
Label Generator (18 LM + 54 zones humerus)
      ↓ NE COMMUNIQUE PAS AVEC
bone-annotator (8 LM hardcodes, catalog.py)
      ↓ ECART IDS MAJEUR AVEC
bone-metrics (37 LM requis, 30 orphelins)
```

**La chaine est rompue.** Les 3 systemes utilisent des IDs independants sans mapping.

### 6.2 Consommation labels canoniques

| Type | Label Generator | bone-annotator consomme? | bone-metrics consomme? |
|---|---|---|---|
| STRUCTURE | Non present (structures=0) | Non | Non |
| ZONE | 54 (humerus) | Non (hardcode) | Non |
| LANDMARK | 18 (humerus) | Non (hardcode, 4 near-misses) | 7/37 (19%) |
| CRITERION | Non present (criteria=0) | Non applicable | Auto-defini (17 formules) |

### 6.3 Synonymes et doublons

Les near-misses (`greater_tuberosity` vs `greater_tubercle`) sont des doublons fonctionnels.
Aucun systeme de mapping synonyme n'existe. L'utilisateur pourrait voir les deux versions.

### 6.4 Hierarchie anatomique

Label-generator expose `/api/labels/anatomy` avec structure par os :
```
humerus:
  zones: 22 items
  (landmarks non structures dans la hierarchie)
```
bone-annotator organise par bone_type/region (PROXIMAL, ENTIRE, DISTAL) — hierarchie differente.

### 6.5 IDs stables pour annotations

Les annotations sauvegardes dans bone-annotator referent les IDs du catalog hardcode :
```json
{"key_views": {"0": {"landmarks": {"spine_dorsal": {"x":37,"y":92,...}}}}}
```
Un changement d'IDs (ex: migration vers label-generator canonical) **casserait les annotations existantes** sauf migration.

---

## 7. PILOTE TETE HUMERALE — Architecture prevue

### 7.1 Labels distincts requis

| Categorie | Exemples | Source |
|---|---|---|
| **Zones anatomiques** | surface articulaire, tubercules, col chirurgical, glene, interligne | label-generator zones |
| **Landmarks** | head_center, greater_tubercle, lesser_tubercle, diaphysis_mid | label-generator landmarks |
| **Regions d'interet lesionnelles** | zone_ocd, zone_lyse, zone_sclerose | A creer dans label-gen |
| **Criteres calcules** | angle Norberg, indice cortical, aire section | bone-metrics formulas |
| **Signes radiologiques** | lyse, sclerose, osteophytes, irregularites sous-chondrales | A creer (nouveau type?) |

### 7.2 Schema annotation etendu (proposition)

```json
{
  "schema": "landmarks_2d_v2",
  "bone_type": "humerus",
  "region": "PROXIMAL",
  "key_views": {
    "0": {
      "frame_index": 0,
      "landmarks": {
        "head_center": {"x": 230, "y": 180, "source": "manual", "confidence": 1.0}
      },
      "signs": {
        "osteophyte_lateral": {
          "type": "polygon",
          "contour": [[x,y],...],
          "sign_type": "osteophyte",
          "severity": "moderate",
          "view": "cranial",
          "confidence": 0.8,
          "source": "manual",
          "note": "Osteophyte bord lateral tete humerale"
        }
      }
    }
  }
}
```

### 7.3 Provenance obligatoire (contrat JP)

Chaque label/zone/landmark/critere doit porter :
```json
{
  "id": "head_center",
  "provenance": {
    "doi": "10.1016/j.rvsc.2024.105234",
    "zotero_key": "ABC123",
    "pdf_hash": "sha256:...",
    "page": 4,
    "section": "Materials and Methods",
    "paragraph": "Fourteen anatomical landmarks were defined..."
  },
  "validation_status": "validated",
  "validator": "jpl",
  "validation_date": "2026-12-15"
}
```

**Candidats sans passage source verifiable = `status: candidate`**, non proposes comme criteres canoniques.

---

## 8. CORRECTIFS IDENTIFIES (branche dev, non destructifs)

### A faire dans bone-annotator (ce repo)
1. Aucun correctif code requis pour le moment — les ecarts sont architecturaux et necessitent coordination inter-skills

### A faire dans bone-view (autre repo)
1. Ajouter `bone-annotator` dans `_SERVICE_URLS` et `_ALLOWED_PREFIXES` (catalog/routes.py)
2. Copier/symlinker `static/plugins/bone-annotator/` dans bone-view
3. Enregistrer le plugin dans le viewer HTML

### A faire dans label-generator (autre repo)
1. Ajouter les 30 IDs orphelins requis par bone-metrics
2. Creer mapping synonymes (tuberosity→tubercle, etc.)
3. Ajouter champs `geometry_type`, `source`, `confidence`, `provenance`

### A faire en coordination
1. Definir un schema ID canonique unique entre les 3 systemes
2. Migrer bone-annotator catalog.py vers consommation API label-generator
3. Script de migration des annotations existantes si IDs changent
