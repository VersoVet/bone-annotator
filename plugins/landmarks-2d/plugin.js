/**
 * Landmarks 2D — Bone View Plugin
 *
 * Anatomical landmark annotation (points + zones/contours) with
 * MedSAM2 propagation and OpenCV contour detection.
 *
 * Owner: bone-annotator
 * Contract: Bone View Plugin v0.1
 */

import { LandmarkOverlay } from './overlay.js';
import { LandmarkPanel } from './panel.js';
import { PropagationManager } from './propagation.js';

const ANNOTATOR_SERVICE = 'bone-annotator';

export default {
  id: 'landmarks-2d',
  name: 'Landmarks 2D',
  ownerSkill: 'bone-annotator',
  pluginVersion: '0.1.0',
  contractVersion: '0.1',
  capabilities: ['overlay', 'panel', 'timeline', 'keyboard', 'jobs'],
  requiredServices: [
    { id: 'bone-annotator', healthEndpoint: '/health' },
  ],
  icon: 'target',

  // Internal state
  _ctx: null,
  _api: null,
  _overlay: null,
  _panel: null,
  _propagation: null,
  _catalog: [],
  _annotations: null,
  _selectedLmIdx: 0,
  _selectedVertex: null,
  _typeOverrides: {},

  async activate(ctx) {
    this._ctx = ctx;
    this._api = ctx.api.external(ANNOTATOR_SERVICE);

    // Load catalog for this acquisition
    const acq = ctx.acquisition;
    const boneType = acq.bone_type;
    const region = (acq.anatomical_region || 'entire').toUpperCase();

    try {
      this._catalog = await this._api.get(`/api/landmarks/catalog/${boneType}/${region}`);
    } catch (e) {
      this._catalog = [];
    }

    // Load existing annotations
    try {
      const data = await this._api.get(`/api/landmarks/${acq.acquisition_id}`);
      this._annotations = data.status === 'empty' ? null : data;
    } catch (e) {
      this._annotations = null;
    }
    if (!this._annotations) {
      this._annotations = {
        schema: 'landmarks_2d_v1',
        bone_type: boneType,
        region: region,
        image_size: acq.native_width || 448,
        key_views: {},
      };
    }

    // Create sub-modules
    this._overlay = new LandmarkOverlay(this);
    this._panel = new LandmarkPanel(this);
    this._propagation = new PropagationManager(this);

    // Register overlay
    ctx.overlays.addLayer('landmarks', (drawCtx, transform) => {
      this._overlay.render(drawCtx, transform);
    }, { visible: true, zIndex: 20, opacity: 1.0 });

    // Register panels
    ctx.panels.register({
      id: 'landmark-palette',
      title: 'Landmarks',
      position: 'right',
      order: 0,
      render: (el) => this._panel.renderPalette(el),
    });

    ctx.panels.register({
      id: 'landmark-tools',
      title: 'Outils',
      position: 'right',
      order: 1,
      render: (el) => this._panel.renderTools(el),
    });

    ctx.panels.register({
      id: 'key-views',
      title: 'Vues cles',
      position: 'right',
      order: 2,
      render: (el) => this._panel.renderKeyViews(el),
    });

    ctx.panels.register({
      id: 'formula-status',
      title: 'Formules',
      position: 'right',
      order: 3,
      render: (el) => this._panel.renderFormulas(el),
    });

    // Timeline: drift track for propagation
    ctx.timeline.addTrack('landmark-drift', {
      label: 'Drift %',
      color: '#f59e0b',
      type: 'line',
      values: new Array(ctx.frame?.total || 100).fill(null),
      yRange: [0, 100],
    });

    // Timeline: annotation status per frame
    ctx.timeline.addTrack('landmark-status', {
      label: 'Annotated',
      color: '#22c55e',
      type: 'status',
      values: this._buildStatusTrack(),
    });

    // Event handlers
    this._clickHandler = (e) => this._overlay.handleClick(e.nativeX, e.nativeY);
    this._dragStartHandler = (e) => this._overlay.handleDragStart(e.nativeX, e.nativeY);
    this._dragMoveHandler = (e) => this._overlay.handleDragMove(e.nativeX, e.nativeY);
    this._dragEndHandler = (e) => this._overlay.handleDragEnd(e.nativeX, e.nativeY);
    this._pointerMoveHandler = (e) => this._overlay.handlePointerMove(e.nativeX, e.nativeY);
    this._dblClickHandler = (e) => this._overlay.handleDblClick(e.nativeX, e.nativeY);

    ctx.viewer.on('click', this._clickHandler);
    ctx.viewer.on('drag-start', this._dragStartHandler);
    ctx.viewer.on('drag-move', this._dragMoveHandler);
    ctx.viewer.on('drag-end', this._dragEndHandler);
    ctx.viewer.on('pointer-move', this._pointerMoveHandler);

    // Keyboard shortcuts
    ctx.keyboard.register('ctrl+s', () => this.save(), 'Sauvegarder annotations');
    ctx.keyboard.register('Tab', () => this.nextLandmark(), 'Landmark suivant');
    ctx.keyboard.register('Delete', () => this.deleteSelected(), 'Supprimer selection');
    ctx.keyboard.register('Escape', () => this.cancelAction(), 'Annuler action');
    ctx.keyboard.register('p', () => this._propagation.propagateEllipse(), 'Propager (ellipse)');
    ctx.keyboard.register('m', () => this._propagation.propagateMedSAM2(), 'Propager zone (MedSAM2)');
    ctx.keyboard.register('n', () => this.goToNextView(), 'Vue suivante');

    // Load formulas
    this._panel.loadFormulas(boneType, region);

    // Set key views from calibration
    if (acq.calibrated_key_views) {
      ctx.player.setKeyViews(acq.calibrated_key_views);
    }

    this.refresh();
  },

  async deactivate() {
    // Cleanup event handlers
    if (this._ctx?.viewer) {
      this._ctx.viewer.off('click', this._clickHandler);
      this._ctx.viewer.off('drag-start', this._dragStartHandler);
      this._ctx.viewer.off('drag-move', this._dragMoveHandler);
      this._ctx.viewer.off('drag-end', this._dragEndHandler);
      this._ctx.viewer.off('pointer-move', this._pointerMoveHandler);
    }
    this._overlay = null;
    this._panel = null;
    this._propagation = null;
    this._catalog = [];
    this._annotations = null;
    this._ctx = null;
  },

  onFrameChanged(frameIndex) {
    this._selectedVertex = null;
    this.refresh();
  },

  onAcquisitionChanged(newCtx) {
    // Will be re-activated by PluginHost
  },

  // === Public API (used by sub-modules) ===

  get ctx() { return this._ctx; },
  get api() { return this._api; },
  get catalog() { return this._catalog; },
  get annotations() { return this._annotations; },
  get selectedLmIdx() { return this._selectedLmIdx; },
  set selectedLmIdx(v) { this._selectedLmIdx = v; },
  get selectedVertex() { return this._selectedVertex; },
  set selectedVertex(v) { this._selectedVertex = v; },

  lmType(lm) {
    return this._typeOverrides[lm.id] || lm.type || 'point';
  },

  toggleLmType(lm) {
    const cur = this.lmType(lm);
    this._typeOverrides[lm.id] = cur === 'zone' ? 'point' : 'zone';
    this.refresh();
  },

  getCurrentLandmarks() {
    if (!this._annotations) return {};
    const idx = this._ctx?.frame?.index ?? 0;
    for (const kv of Object.values(this._annotations.key_views || {})) {
      if (kv.frame_index === idx) return kv.landmarks || {};
    }
    const pf = (this._annotations.propagated || {}).frames || {};
    return pf[String(idx)] || {};
  },

  ensureKeyView() {
    const idx = this._ctx?.frame?.index ?? 0;
    for (const [k, kv] of Object.entries(this._annotations.key_views || {})) {
      if (kv.frame_index === idx) return k;
    }
    const key = String(idx);
    this._annotations.key_views[key] = {
      frame_index: idx, landmarks: {}, operator: 'user',
    };
    return key;
  },

  async save() {
    if (!this._annotations) return;
    const acqId = this._ctx?.acquisition?.acquisition_id;
    if (!acqId) return;
    try {
      await this._api.post(`/api/landmarks/${acqId}`, this._annotations);
      this._updateStatusTrack();
    } catch (e) {
      console.error('Save failed:', e);
    }
  },

  nextLandmark() {
    const lms = this.getCurrentLandmarks();
    for (let i = 0; i < this._catalog.length; i++) {
      const idx = (this._selectedLmIdx + 1 + i) % this._catalog.length;
      if (lms[this._catalog[idx].id] == null) {
        this._selectedLmIdx = idx;
        this.refresh();
        return;
      }
    }
    // All placed on this frame → go to next view
    this.goToNextView();
  },

  deleteSelected() {
    if (this._selectedVertex) {
      const kv = this.ensureKeyView();
      const pt = this._annotations.key_views[kv]?.landmarks?.[this._selectedVertex.lmId];
      if (pt?.contour?.length > 3) {
        pt.contour.splice(this._selectedVertex.vertexIdx, 1);
        this._selectedVertex = null;
        this.refresh();
      }
    } else {
      const lm = this._catalog[this._selectedLmIdx];
      if (!lm) return;
      const idx = this._ctx?.frame?.index ?? 0;
      for (const [k, kv] of Object.entries(this._annotations.key_views || {})) {
        if (kv.frame_index === idx && kv.landmarks?.[lm.id]) {
          delete kv.landmarks[lm.id];
          this.refresh();
          return;
        }
      }
    }
  },

  cancelAction() {
    this._selectedVertex = null;
    this._overlay?.cancelDrawing();
    this.refresh();
  },

  goToNextView() {
    if (!this._ctx?.player) return;
    const keyViews = this._ctx.acquisition?.calibrated_key_views || [];
    const currentIdx = this._ctx.frame?.index ?? 0;
    const totalLm = this._catalog.length || 1;

    for (const kv of keyViews) {
      if (kv.frame_index <= currentIdx) continue;
      const count = this._countLandmarksAtFrame(kv.frame_index);
      if (count < totalLm) {
        this._ctx.player.goTo(kv.frame_index);
        return;
      }
    }
    // Wrap around
    for (const kv of keyViews) {
      const count = this._countLandmarksAtFrame(kv.frame_index);
      if (count < totalLm) {
        this._ctx.player.goTo(kv.frame_index);
        return;
      }
    }
  },

  refresh() {
    this._ctx?.overlays?.render();
    this._panel?.update();
  },

  // === Private helpers ===

  _countLandmarksAtFrame(frameIdx) {
    for (const kv of Object.values(this._annotations?.key_views || {})) {
      if (kv.frame_index === frameIdx) return Object.keys(kv.landmarks || {}).length;
    }
    return 0;
  },

  _buildStatusTrack() {
    const total = this._ctx?.frame?.total || 100;
    const values = new Array(total).fill(0);
    for (const kv of Object.values(this._annotations?.key_views || {})) {
      const idx = kv.frame_index;
      if (idx >= 0 && idx < total) {
        values[idx] = Object.keys(kv.landmarks || {}).length > 0 ? 1 : 0;
      }
    }
    return values;
  },

  _updateStatusTrack() {
    this._ctx?.timeline?.updateTrackData('landmark-status', this._buildStatusTrack());
  },
};
