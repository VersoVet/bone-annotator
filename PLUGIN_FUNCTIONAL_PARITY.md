# PLUGIN_FUNCTIONAL_PARITY — bone-annotator plugin pour bone-view

**Date**: 2026-12-09
**Plugin version**: 0.1.0
**Contract version**: 0.1
**Statut**: Phase 1 complete

---

## 1. Matrice de parite fonctionnelle

| Fonctionnalite | standalone (landmarks.html) | plugin bone-view | Parite | Notes |
|---|---|---|---|---|
| **Affichage frame** | Canvas direct, frame buffer 20 ahead | Via `ctx.cache` / `ctx.viewer` du socle | Equivalent | Le socle gere le cache et le rendu d'image |
| **Overlay landmarks points** | drawPoint() sur canvas | Overlay layer `landmarks` | Complet | Rendu identique : cercles colores, labels, selection ring |
| **Overlay landmarks zones** | drawZone() bbox + contour + handles | Overlay layer `landmarks` | Complet | Bbox, contour vert, vertex handles, resize corners |
| **Overlay propagation** | drawContourOnCanvas() / drawOccludedOverlay() | Overlay layer `propagation` | Complet | HUD drift/conf, couleur adaptive, centroid |
| **Overlay zone preview** | drawingZone en cours de dessin | Overlay layer `zone-draw` | Complet | Rectangle dashed pendant le drag |
| **Palette landmarks** | Chips HTML dans .palette | Panel `landmark-palette` (left) | Complet | Chips, couleurs, selection, [R] zone, right-click toggle |
| **Key view navigation** | Boutons deg avec badges done/partial | Dans panel palette + `ctx.player.setKeyViews()` | Complet | Boutons de navigation + statut par vue |
| **Click placement (point)** | canvas click -> annotations.key_views | `ctx.viewer.on('click')` -> _annotations.key_views | Complet | Auto-advance au landmark suivant |
| **Drag landmark** | mousedown/move/up sur canvas | `ctx.viewer.on('drag-*')` | Complet | Threshold 6px, re-detect contour apres move |
| **Zone drawing** | mousedown -> drag rectangle | drag-start -> zone preview overlay | Complet | Min 10x10px, auto contour detect |
| **Zone resize** | Corner handles tl/tr/bl/br | Corner handles via drag events | Complet | Re-detect contour apres resize |
| **Contour vertex edit** | Double-click add, drag move, Suppr delete | drag-start vertex, Delete key | Complet | Vertex selection, min 3 points |
| **Contour detection** | POST detect-contour | Via `ctx.api.external()` | Complet | Meme endpoint bone-annotator |
| **Save** | Ctrl+S -> POST /{acq_id} | KeyS -> POST /{acq_id} via external API | Complet | |
| **Propagation ellipse** | P -> POST /{acq_id}/propagate | KeyP -> POST via external API | Complet | Reload annotations apres |
| **MedSAM2 propagation** | POST propagate-zone + poll display | KeyZ -> jobs API + poll display | Complet | Drift monitoring, auto-pause, resume |
| **MedSAM2 resume** | Resume button -> POST resume | Panel button -> _resumePropagation() | Complet | Reprise depuis frame corrigee |
| **Formula status** | Panel droit, GET formula-status | Panel `tools-formulas` (right) | Complet | Satisfied/missing avec detail |
| **Cache prefetch** | startPrefetch() + poll progress bar | Delegue au socle `ctx.cache` | Adapte | Le socle gere son propre cache serveur |
| **Frame slider** | input[range] + transport bar | `ctx.player` du socle | Equivalent | Navigation par player API |
| **Play/pause** | Space -> startPlay/stopPlay 15fps | Delegue au socle player | Equivalent | FPS et controles geres par bone-view |
| **Acquisition list** | Sidebar avec filtres bone/region | Delegue au socle (acquisition selector) | Non applicable | bone-view gere la selection d'acquisition |
| **Coverage badges** | GET /coverage -> sidebar badges | Timeline track `annotation-coverage` | Adapte | Timeline bar chart au lieu de badges sidebar |
| **CVAT task panel** | annotations.html (page separee) | Panel `cvat-tasks` (right) | Reduit | Resume des taches, pas de creation/edition complete |
| **Active learning** | learning.html (page separee) | Non implemente | A faire (Phase 2) | Suggestions depuis boneseg module |
| **Training monitor** | training.html (page separee) | Non implemente | Hors scope | Fonctionnalite backend-only, pas de sens dans un viewer |
| **Settings** | settings.html (page separee) | Non implemente | Hors scope | Configuration admin, pas pertinent dans le viewer |

---

## 2. Adaptations architecturales

### 2.1 Systeme de coordonnees

| Standalone | Plugin |
|---|---|
| `canvasCoords(e)` via `getBoundingClientRect()` | `ctx.viewer.screenToNative()` ou `e.native` |
| Coordonnees canvas brutes | Coordonnees native (image originale) |
| `canvas.width/height` fixe | `ctx.viewport.nativeWidth/Height` dynamique |

### 2.2 Rendu des overlays

| Standalone | Plugin |
|---|---|
| `ctx.drawImage()` + dessin direct | Overlay layers separees par responsabilite |
| Un seul canvas, tout melange | 3 layers : `landmarks`, `propagation`, `zone-draw` |
| z-order implicite (ordre de dessin) | z-index explicite par layer |
| `draw()` global appele partout | `ctx.overlays.render()` declenche tous les layers |

### 2.3 Communication avec bone-annotator

| Standalone | Plugin |
|---|---|
| `fetch('/api/landmarks/...')` directe (same-origin) | `ctx.api.external('bone-annotator').get(...)` |
| URL relative | Passe par le proxy same-origin de bone-view |
| Pas d'AbortController | AbortController automatique via PluginHost |

### 2.4 Navigation

| Standalone | Plugin |
|---|---|
| `slider.value = idx`, `goToFrame()` | `ctx.player.goTo(idx)` |
| `startPlay()` / `stopPlay()` | `ctx.player.play()` / `ctx.player.pause()` |
| Key view buttons custom | `ctx.player.setKeyViews()` + boutons dans panel |

---

## 3. Prerequis de deploiement

### 3.1 Proxy bone-view (OBLIGATOIRE)

bone-annotator doit etre ajoute dans `config/bone-view.yaml` :

```yaml
proxy:
  allowed_services:
    bone-annotator:
      base_url: http://10.0.0.59:9468
      allowed_prefixes:
        - /api/landmarks/
        - /api/annotation/tasks
        - /health
```

### 3.2 Enregistrement dans bone-view viewer.html

```html
<script type="module">
  import PluginHost from '/static/core/plugin-host.js';
  import BoneAnnotator from '/static/plugins/bone-annotator/plugin.js';

  const host = new PluginHost(coreModules);
  host.register(BoneAnnotator);
</script>
```

### 3.3 Copie des fichiers plugin

Le fichier `static/plugins/bone-annotator/plugin.js` doit etre copie ou symlinke dans le repertoire static de bone-view au deploiement :

```
bone-view/static/plugins/bone-annotator/plugin.js
```

---

## 4. Limitations connues (Phase 1)

| Limitation | Impact | Resolution prevue |
|---|---|---|
| Pas de double-click pour ajouter vertex contour | Pas de viewer `dblclick` event dans le contrat 0.1 | Attendre contrat 0.2 ou utiliser panel button |
| CVAT tasks en lecture seule | Pas de creation/edition de taches | Phase 2 : panel etendu avec actions |
| Pas d'active learning suggestions | Pas de suggestions BoneSeg | Phase 2 : panel avec decisions et alertes |
| Propagation MedSAM2 sans prefetch serveur | Le socle gere son cache, pas de prefetch bone-annotator explicite | Verification si cache socle suffit |
| Pas de toast notifications | Le contrat 0.1 ne fournit pas de systeme de toast | Feedback via panel status text |

---

## 5. Feuille de route

### Phase 2 (planifiee)
- [ ] Active learning panel : suggestions BoneSeg, decisions accept/reject
- [ ] CVAT task actions : creation, pre-annotation, sync, validation
- [ ] Double-click vertex ajout (si contrat 0.2)
- [ ] Propagation overlay enrichi : occluded frames, resume inline

### Phase 3 (future)
- [ ] Validation campaign via `ctx.validation` (workflow de validation integre)
- [ ] Export annotations (download JSON/CSV)
- [ ] Multi-landmark propagation batch
