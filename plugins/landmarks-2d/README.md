# Landmarks 2D — Bone View Plugin

Plugin d'annotation de landmarks 2D anatomiques pour Bone View.

## Installation

### 1. Enregistrement dans Bone View

Ajouter dans `bone-view/static/universal.html` :

```js
// Import
import Landmarks2D from '/api/proxy/bone-annotator/plugins/landmarks-2d/plugin.js';

// Register
pluginHost.register(Landmarks2D);
```

### 2. Configuration proxy

Le plugin est servi via le proxy Bone View :
- URL: `/api/proxy/bone-annotator/plugins/landmarks-2d/plugin.js`
- Service: bone-annotator (10.0.0.59:9468)

### 3. Services requis

| Service | URL | Utilisation |
|---------|-----|-------------|
| bone-annotator | 10.0.0.59:9468 | Landmarks API, contour detection, propagation |
| bone-rotation | 10.0.0.59:9474 | Calibration key views |
| MedSAM2 | 10.0.0.73:9473 | Zone propagation |

## Structure

```
landmarks-2d/
├── manifest.json      — Manifest plugin (contrat v0.1)
├── plugin.js          — Point d'entree (export default)
├── overlay.js         — Rendu + interactions canvas
├── panel.js           — Panels lateraux (palette, outils, formules)
├── propagation.js     — Propagation ellipse + MedSAM2
└── README.md          — Ce fichier
```

## Fonctionnalites

- Placement de points et zones (rectangles + contours)
- Detection de contour OpenCV auto
- Propagation MedSAM2 avec suivi drift
- Correction interactive (pause auto sur drift > 50%)
- Detection d'occlusion (zone invisible)
- Timeline drift + status
- Raccourcis clavier (Tab, Suppr, Escape, P, M, N, Ctrl+S)

## Rollback

Supprimer l'import dans universal.html pour desactiver le plugin.
Le frontend historique reste disponible a /annotate/landmarks.
