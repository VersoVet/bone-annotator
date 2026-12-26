/**
 * bone-annotator — Bone View plugin for 2D landmark annotation & MedSAM2 propagation.
 *
 * Features:
 *  - Landmark overlay: points (circles) and zones (bbox + contour polygons)
 *  - Landmark palette panel: catalog from bone-annotator, visual state tracking
 *  - Formula status panel: formula completeness from bone-metrics
 *  - Key view navigation: jump to calibrated angles (0/90/180/270 deg)
 *  - MedSAM2 zone propagation: contour propagation with drift monitoring via jobs
 *  - Ellipse-based point propagation across all frames
 *  - Timeline track: per-frame annotation coverage
 *  - CVAT task summary panel
 *  - Keyboard shortcuts: Tab, S, P, Z, Delete, Escape
 *
 * Contract version: 0.1
 * Owner skill: bone-annotator
 */

// --- Constants ---

const LM_COLORS_FALLBACK = [
  '#ef4444', '#f59e0b', '#22c55e', '#3b82f6', '#8b5cf6', '#ec4899',
  '#14b8a6', '#f97316', '#06b6d4', '#a855f7', '#10b981', '#e11d48',
];

const DRIFT_WARN = 0.3;
const DRIFT_PAUSE = 0.5;
const DRAG_THRESHOLD = 6;
const HANDLE_SIZE = 8;

// --- Helpers ---

function lmColor(lm, idx) {
  return lm.color || LM_COLORS_FALLBACK[idx % LM_COLORS_FALLBACK.length];
}

function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

// --- Plugin ---

export default {
  id: 'bone-annotator',
  name: 'Bone Annotator — Landmarks 2D & Propagation',
  ownerSkill: 'bone-annotator',
  pluginVersion: '0.1.0',
  contractVersion: '0.1',
  capabilities: ['overlay', 'panel', 'timeline', 'jobs'],
  supportedAcquisitionTypes: [],
  requiredServices: [
    { id: 'bone-annotator', healthEndpoint: '/health' },
  ],
  icon: 'crosshair',

  // ==================== INTERNAL STATE ====================

  _ctx: null,
  _ba: null,              // bone-annotator external API client
  _catalog: [],           // landmark definitions [{id, label, color, type}]
  _annotations: null,     // full annotation document from bone-annotator
  _calibration: null,     // {views: {"0": {frame_index}, ...}}
  _selectedLmIdx: 0,      // index into _catalog
  _typeOverrides: {},     // lmId -> "point" | "zone" (user toggled)
  _frameIdx: 0,
  _acqId: null,
  _boneType: null,
  _region: null,
  _formulas: [],          // formula status from bone-metrics
  _tasks: [],             // CVAT annotation tasks
  _handlers: {},

  // Interaction state
  _dragging: null,        // {lmId, startX, startY}
  _dragMoved: false,
  _drawingZone: null,     // {lmId, x0, y0, x1, y1}
  _resizing: null,        // {lmId, corner, rect}
  _draggingVertex: null,  // {lmId, vertexIdx}
  _selectedVertex: null,
  _vertexDragMoved: false,

  // Propagation state
  _propJob: null,         // Job instance
  _propOverlay: null,     // {acqId, lmId}
  _propResults: {},       // frameIdx -> {contour, drift, confidence, ...}
  _propStopped: false,

  // ==================== LIFECYCLE ====================

  async activate(ctx) {
    this._ctx = ctx;
    this._annotations = null;
    this._calibration = null;
    this._selectedLmIdx = 0;
    this._typeOverrides = {};
    this._formulas = [];
    this._tasks = [];
    this._propOverlay = null;
    this._propResults = {};
    this._propStopped = false;
    this._dragging = null;
    this._drawingZone = null;
    this._resizing = null;
    this._draggingVertex = null;
    this._selectedVertex = null;
    this._handlers = {};

    this._frameIdx = ctx.frame?.index || 0;
    this._acqId = ctx.acquisition?.acquisition_id || null;
    this._boneType = ctx.acquisition?.bone_type || '';
    this._region = ctx.acquisition?.anatomical_region || '';

    this._ba = ctx.api.external('bone-annotator');

    // Load data in parallel
    await Promise.all([
      this._loadCatalog(),
      this._loadAnnotations(),
      this._loadCalibration(ctx),
      this._loadFormulas(),
      this._loadTasks(),
    ]);

    // Set key views on player if calibrated
    this._applyKeyViews(ctx);

    // --- Overlay: landmarks ---
    ctx.overlays.addLayer('landmarks', (drawCtx, transform) => {
      this._renderLandmarks(drawCtx, transform);
    }, { visible: true, zIndex: 20, opacity: 0.95 });

    // --- Overlay: propagation contour ---
    ctx.overlays.addLayer('propagation', (drawCtx, transform) => {
      this._renderPropagation(drawCtx, transform);
    }, { visible: true, zIndex: 15, opacity: 0.85 });

    // --- Overlay: zone drawing preview ---
    ctx.overlays.addLayer('zone-draw', (drawCtx, transform) => {
      this._renderZoneDrawPreview(drawCtx, transform);
    }, { visible: true, zIndex: 25, opacity: 0.7 });

    // --- Panel: landmark palette (left) ---
    ctx.panels.register({
      id: 'landmark-palette',
      title: 'Landmarks',
      position: 'left',
      order: 0,
      render: (el) => this._renderPalettePanel(el),
    });

    // --- Panel: tools & formulas (right) ---
    ctx.panels.register({
      id: 'tools-formulas',
      title: 'Outils & Formules',
      position: 'right',
      order: 0,
      render: (el) => this._renderToolsPanel(el),
    });

    // --- Panel: tasks (right) ---
    ctx.panels.register({
      id: 'cvat-tasks',
      title: 'Taches CVAT',
      position: 'right',
      order: 10,
      render: (el) => this._renderTasksPanel(el),
    });

    // --- Timeline: annotation coverage ---
    const total = ctx.frame?.total || 100;
    const coverageValues = this._buildCoverageTimeline(total);
    ctx.timeline.addTrack('annotation-coverage', {
      label: 'Landmarks',
      color: '#e67e22',
      type: 'bar',
      values: coverageValues,
      yRange: [0, 'auto'],
    });

    // --- Keyboard shortcuts ---
    ctx.keyboard.register('Tab', () => this._advanceLandmark(), 'Next landmark');
    ctx.keyboard.register('KeyS', () => this._saveAnnotations(), 'Save annotations');
    ctx.keyboard.register('KeyP', () => this._propagateEllipse(), 'Propagate (ellipse)');
    ctx.keyboard.register('KeyZ', () => this._propagateZoneMedSAM2(), 'Propagate zone (MedSAM2)');
    ctx.keyboard.register('Delete', () => this._handleDelete(), 'Delete landmark/vertex');
    ctx.keyboard.register('Escape', () => this._handleEscape(), 'Cancel/deselect');

    // --- Events ---
    this._handlers.frameChanged = (idx) => {
      this._frameIdx = idx;
      ctx.overlays.render();
      this._refreshPanels();
    };
    ctx.player.on('frame-changed', this._handlers.frameChanged);

    this._handlers.click = (e) => {
      if (this._dragging || this._drawingZone || this._resizing) return;
      this._onImageClick(e);
    };
    ctx.viewer.on('click', this._handlers.click);

    this._handlers.dragStart = (e) => this._onDragStart(e);
    this._handlers.dragMove = (e) => this._onDragMove(e);
    this._handlers.dragEnd = (e) => this._onDragEnd(e);
    ctx.viewer.on('drag-start', this._handlers.dragStart);
    ctx.viewer.on('drag-move', this._handlers.dragMove);
    ctx.viewer.on('drag-end', this._handlers.dragEnd);

    ctx.overlays.render();
  },

  async deactivate() {
    if (this._ctx) {
      const ctx = this._ctx;
      if (this._handlers.frameChanged) ctx.player.off('frame-changed', this._handlers.frameChanged);
      if (this._handlers.click) ctx.viewer.off('click', this._handlers.click);
      if (this._handlers.dragStart) ctx.viewer.off('drag-start', this._handlers.dragStart);
      if (this._handlers.dragMove) ctx.viewer.off('drag-move', this._handlers.dragMove);
      if (this._handlers.dragEnd) ctx.viewer.off('drag-end', this._handlers.dragEnd);
    }
    this._catalog = [];
    this._annotations = null;
    this._calibration = null;
    this._formulas = [];
    this._tasks = [];
    this._propOverlay = null;
    this._propResults = {};
    this._handlers = {};
    this._ctx = null;
    this._ba = null;
  },

  onAcquisitionChanged(newAcq) {
    // Plugin will be re-activated with new context
  },

  onFrameChanged(idx) {
    this._frameIdx = idx;
    if (this._ctx?.overlays) this._ctx.overlays.render();
  },

  // ==================== DATA LOADING ====================

  async _loadCatalog() {
    if (!this._boneType || !this._region) return;
    try {
      this._catalog = await this._ba.get(
        `/api/landmarks/catalog/${encodeURIComponent(this._boneType)}/${encodeURIComponent(this._region)}`,
      );
    } catch (e) {
      console.warn('[bone-annotator] Failed to load catalog:', e);
      this._catalog = [];
    }
  },

  async _loadAnnotations() {
    if (!this._acqId) return;
    try {
      const data = await this._ba.get(`/api/landmarks/${encodeURIComponent(this._acqId)}`);
      if (data.status === 'empty') {
        this._annotations = {
          schema: 'landmarks_2d_v1',
          bone_type: this._boneType,
          region: this._region,
          key_views: {},
        };
      } else {
        this._annotations = data;
      }
    } catch (e) {
      console.warn('[bone-annotator] Failed to load annotations:', e);
      this._annotations = {
        schema: 'landmarks_2d_v1',
        bone_type: this._boneType,
        region: this._region,
        key_views: {},
      };
    }
  },

  async _loadCalibration(ctx) {
    if (!this._acqId) return;
    // Use bone-view's acquisition context for key views if available
    if (ctx.acquisition?.calibrated_key_views) {
      const views = {};
      for (const kv of ctx.acquisition.calibrated_key_views) {
        views[String(kv.anatomical_angle)] = { frame_index: kv.frame_index };
      }
      this._calibration = { views };
      return;
    }
    // Fallback: estimate from frame count
    const n = ctx.frame?.total || 900;
    this._calibration = {
      views: {
        '0': { frame_index: 0 },
        '90': { frame_index: Math.round(n / 4) },
        '180': { frame_index: Math.round(n / 2) },
        '270': { frame_index: Math.round(3 * n / 4) },
      },
    };
  },

  async _loadFormulas() {
    if (!this._boneType || !this._region) return;
    try {
      const data = await this._ba.get(
        `/api/landmarks/formula-status/${encodeURIComponent(this._boneType)}/${encodeURIComponent(this._region)}`,
      );
      this._formulas = data.formulas || [];
    } catch (e) {
      this._formulas = [];
    }
  },

  async _loadTasks() {
    if (!this._acqId) return;
    try {
      const data = await this._ba.get(
        `/api/annotation/tasks?limit=10&acquisition_id=${encodeURIComponent(this._acqId)}`,
      );
      this._tasks = data.tasks || data || [];
    } catch (e) {
      this._tasks = [];
    }
  },

  _applyKeyViews(ctx) {
    if (!this._calibration?.views || !ctx.player) return;
    const views = Object.entries(this._calibration.views)
      .map(([deg, v]) => ({
        anatomical_angle: parseInt(deg),
        frame_index: v.frame_index,
        label: { 0: 'cranial', 90: 'lateral', 180: 'caudal', 270: 'medial' }[deg] || `${deg}deg`,
      }))
      .sort((a, b) => a.anatomical_angle - b.anatomical_angle);
    try {
      ctx.player.setKeyViews(views);
    } catch (e) {
      console.warn('[bone-annotator] setKeyViews not available:', e);
    }
  },

  // ==================== ANNOTATION HELPERS ====================

  _lmType(lm) {
    return this._typeOverrides[lm.id] || lm.type || 'point';
  },

  _getLandmarksForFrame(frameIdx) {
    if (!this._annotations) return {};
    const idx = frameIdx ?? this._frameIdx;
    // Check key views
    for (const kv of Object.values(this._annotations.key_views || {})) {
      if (kv.frame_index === idx) return kv.landmarks || {};
    }
    // Check propagated
    const pf = (this._annotations.propagated || {}).frames || {};
    return pf[String(idx)] || {};
  },

  _isKeyViewFrame(frameIdx) {
    const idx = frameIdx ?? this._frameIdx;
    if (!this._calibration?.views) return false;
    return Object.values(this._calibration.views).some(v => v.frame_index === idx);
  },

  _currentKeyViewDeg() {
    if (!this._calibration?.views) return null;
    for (const [deg, v] of Object.entries(this._calibration.views)) {
      if (v.frame_index === this._frameIdx) return deg;
    }
    return null;
  },

  _ensureKeyView() {
    if (!this._annotations) {
      this._annotations = {
        schema: 'landmarks_2d_v1',
        bone_type: this._boneType,
        region: this._region,
        key_views: {},
      };
    }
    let kv = this._currentKeyViewDeg();
    if (!kv) kv = String(this._frameIdx);
    if (!this._annotations.key_views[kv]) {
      this._annotations.key_views[kv] = {
        frame_index: this._frameIdx,
        landmarks: {},
        operator: 'bone-view',
      };
    }
    if (this._annotations.key_views[kv].frame_index !== this._frameIdx) {
      for (const [k, v] of Object.entries(this._annotations.key_views)) {
        if (v.frame_index === this._frameIdx) { kv = k; break; }
      }
      if (this._annotations.key_views[kv].frame_index !== this._frameIdx) {
        kv = String(this._frameIdx);
        this._annotations.key_views[kv] = {
          frame_index: this._frameIdx,
          landmarks: {},
          operator: 'bone-view',
        };
      }
    }
    return kv;
  },

  _getKeyViews() {
    if (!this._calibration?.views) return [];
    return Object.entries(this._calibration.views)
      .map(([deg, v]) => ({ deg, frame_index: v.frame_index }))
      .sort((a, b) => parseInt(a.deg) - parseInt(b.deg));
  },

  _getViewAnnotationCount(deg) {
    if (!this._annotations || !this._calibration?.views?.[deg]) return 0;
    const frameIdx = this._calibration.views[deg].frame_index;
    for (const kv of Object.values(this._annotations.key_views || {})) {
      if (kv.frame_index === frameIdx) return Object.keys(kv.landmarks || {}).length;
    }
    return 0;
  },

  // ==================== OVERLAYS ====================

  _renderLandmarks(drawCtx, transform) {
    if (!this._annotations || !this._catalog.length) return;
    const lms = this._getLandmarksForFrame();
    const isKV = this._isKeyViewFrame();
    const scale = transform.scale || 1;

    for (let i = 0; i < this._catalog.length; i++) {
      const lm = this._catalog[i];
      const pt = lms[lm.id];
      if (!pt) continue;

      const color = lmColor(lm, i);
      const isSelected = i === this._selectedLmIdx;
      const alpha = pt.conf != null ? pt.conf : (isKV ? 1.0 : 0.5);

      if (pt.w != null && pt.h != null) {
        this._drawZone(drawCtx, pt, color, lm.label, isSelected, alpha, scale);
      } else {
        this._drawPoint(drawCtx, pt.x, pt.y, color, lm.label, isSelected, alpha, scale);
      }
    }
  },

  _drawPoint(drawCtx, x, y, color, label, selected, alpha, scale) {
    const r = Math.max(4, (selected ? 10 : 7) / scale);
    const fontSize = Math.max(9, 11 / scale);

    drawCtx.save();
    drawCtx.globalAlpha = alpha;

    // Outer ring
    drawCtx.beginPath();
    drawCtx.arc(x, y, r + 2 / scale, 0, Math.PI * 2);
    drawCtx.strokeStyle = '#000';
    drawCtx.lineWidth = 2 / scale;
    drawCtx.stroke();

    // Filled circle
    drawCtx.beginPath();
    drawCtx.arc(x, y, r, 0, Math.PI * 2);
    drawCtx.fillStyle = color;
    drawCtx.fill();
    drawCtx.strokeStyle = '#fff';
    drawCtx.lineWidth = 1.5 / scale;
    drawCtx.stroke();

    // Label
    drawCtx.font = `bold ${fontSize}px sans-serif`;
    drawCtx.textAlign = 'left';
    drawCtx.fillStyle = '#fff';
    drawCtx.shadowColor = '#000';
    drawCtx.shadowBlur = 3 / scale;
    drawCtx.fillText(label, x + r + 4 / scale, y + 4 / scale);
    drawCtx.shadowBlur = 0;

    // Selection ring
    if (selected) {
      drawCtx.beginPath();
      drawCtx.arc(x, y, r + 6 / scale, 0, Math.PI * 2);
      drawCtx.strokeStyle = '#fff';
      drawCtx.lineWidth = 1 / scale;
      drawCtx.setLineDash([3 / scale, 3 / scale]);
      drawCtx.stroke();
      drawCtx.setLineDash([]);
    }

    drawCtx.restore();
  },

  _drawZone(drawCtx, pt, color, label, selected, alpha, scale) {
    const { x, y, w, h, contour } = pt;

    drawCtx.save();
    drawCtx.globalAlpha = alpha;

    // Bounding box
    drawCtx.strokeStyle = color;
    drawCtx.lineWidth = (selected ? 2 : 1) / scale;
    drawCtx.setLineDash(contour ? [4 / scale, 4 / scale] : (selected ? [6 / scale, 3 / scale] : []));
    drawCtx.strokeRect(x, y, w, h);

    // Fill if no contour
    if (!contour) {
      drawCtx.fillStyle = color;
      drawCtx.globalAlpha = alpha * 0.1;
      drawCtx.fillRect(x, y, w, h);
      drawCtx.globalAlpha = alpha;
    }

    // Contour polygon
    if (contour && contour.length > 2) {
      drawCtx.beginPath();
      drawCtx.moveTo(contour[0][0], contour[0][1]);
      for (let i = 1; i < contour.length; i++) drawCtx.lineTo(contour[i][0], contour[i][1]);
      drawCtx.closePath();
      drawCtx.strokeStyle = '#00ff88';
      drawCtx.lineWidth = 2 / scale;
      drawCtx.setLineDash([]);
      drawCtx.stroke();
      drawCtx.fillStyle = '#00ff88';
      drawCtx.globalAlpha = alpha * 0.1;
      drawCtx.fill();
      drawCtx.globalAlpha = alpha;

      // Vertex handles (selected zone only)
      if (selected) {
        for (let i = 0; i < contour.length; i++) {
          const [vx, vy] = contour[i];
          const isSelVtx = this._selectedVertex?.vertexIdx === i;
          const r = (isSelVtx ? 6 : 4) / scale;
          drawCtx.beginPath();
          drawCtx.arc(vx, vy, r, 0, Math.PI * 2);
          drawCtx.fillStyle = isSelVtx ? '#ff4444' : '#fff';
          drawCtx.fill();
          drawCtx.strokeStyle = isSelVtx ? '#fff' : '#00ff88';
          drawCtx.lineWidth = (isSelVtx ? 2 : 1.5) / scale;
          drawCtx.stroke();
        }
      }
    }

    // Label
    drawCtx.setLineDash([]);
    drawCtx.font = `bold ${Math.max(9, 11 / scale)}px sans-serif`;
    drawCtx.textAlign = 'left';
    drawCtx.fillStyle = '#fff';
    drawCtx.shadowColor = '#000';
    drawCtx.shadowBlur = 3 / scale;
    drawCtx.fillText(label, x + 2 / scale, y - 4 / scale);
    drawCtx.shadowBlur = 0;

    // Centroid cross
    const cx = x + w / 2, cy = y + h / 2;
    drawCtx.strokeStyle = color;
    drawCtx.lineWidth = 1 / scale;
    drawCtx.beginPath();
    drawCtx.moveTo(cx - 6 / scale, cy);
    drawCtx.lineTo(cx + 6 / scale, cy);
    drawCtx.moveTo(cx, cy - 6 / scale);
    drawCtx.lineTo(cx, cy + 6 / scale);
    drawCtx.stroke();

    // Resize handles (selected bbox)
    if (selected) {
      const hs = HANDLE_SIZE / scale;
      drawCtx.fillStyle = '#fff';
      drawCtx.strokeStyle = color;
      drawCtx.lineWidth = 1 / scale;
      for (const [hx, hy] of [[x, y], [x + w, y], [x, y + h], [x + w, y + h]]) {
        drawCtx.fillRect(hx - hs / 2, hy - hs / 2, hs, hs);
        drawCtx.strokeRect(hx - hs / 2, hy - hs / 2, hs, hs);
      }
    }

    drawCtx.restore();
  },

  _renderPropagation(drawCtx, transform) {
    if (!this._propOverlay || !this._propResults[this._frameIdx]) return;
    const data = this._propResults[this._frameIdx];
    if (!data.contour || data.contour.length < 3) return;

    const scale = transform.scale || 1;
    const drift = data.drift || 0;
    const color = drift < DRIFT_WARN ? '#00ff88' : drift < DRIFT_PAUSE ? '#ffc107' : '#ff4444';

    drawCtx.save();

    // Contour
    drawCtx.beginPath();
    drawCtx.moveTo(data.contour[0][0], data.contour[0][1]);
    for (let i = 1; i < data.contour.length; i++) drawCtx.lineTo(data.contour[i][0], data.contour[i][1]);
    drawCtx.closePath();
    drawCtx.strokeStyle = color;
    drawCtx.lineWidth = 2.5 / scale;
    drawCtx.stroke();
    drawCtx.fillStyle = color;
    drawCtx.globalAlpha = 0.1;
    drawCtx.fill();
    drawCtx.globalAlpha = 1;

    // HUD
    const fs = Math.max(10, 12 / scale);
    drawCtx.fillStyle = 'rgba(0,0,0,0.8)';
    drawCtx.fillRect(5 / scale, 5 / scale, 260 / scale, 40 / scale);
    drawCtx.font = `bold ${fs}px sans-serif`;
    drawCtx.fillStyle = color;
    drawCtx.fillText(
      `Frame ${this._frameIdx}  A=${data.area_px || '?'}px  Drift=${(drift * 100).toFixed(0)}%  Conf=${((data.confidence || 0) * 100).toFixed(0)}%`,
      10 / scale, 22 / scale,
    );

    // Centroid
    if (data.cx != null && data.cy != null) {
      drawCtx.beginPath();
      drawCtx.arc(data.cx, data.cy, 5 / scale, 0, Math.PI * 2);
      drawCtx.fillStyle = color;
      drawCtx.fill();
      drawCtx.strokeStyle = '#fff';
      drawCtx.lineWidth = 1 / scale;
      drawCtx.stroke();
    }

    drawCtx.restore();
  },

  _renderZoneDrawPreview(drawCtx, transform) {
    if (!this._drawingZone) return;
    const lm = this._catalog.find(l => l.id === this._drawingZone.lmId);
    if (!lm) return;

    const scale = transform.scale || 1;
    const x = Math.min(this._drawingZone.x0, this._drawingZone.x1);
    const y = Math.min(this._drawingZone.y0, this._drawingZone.y1);
    const w = Math.abs(this._drawingZone.x1 - this._drawingZone.x0);
    const h = Math.abs(this._drawingZone.y1 - this._drawingZone.y0);
    const color = lmColor(lm, this._catalog.indexOf(lm));

    drawCtx.save();
    drawCtx.globalAlpha = 0.6;
    drawCtx.strokeStyle = color;
    drawCtx.lineWidth = 2 / scale;
    drawCtx.setLineDash([6 / scale, 3 / scale]);
    drawCtx.strokeRect(x, y, w, h);
    drawCtx.fillStyle = color;
    drawCtx.globalAlpha = 0.08;
    drawCtx.fillRect(x, y, w, h);
    drawCtx.restore();
  },

  // ==================== INTERACTIONS ====================

  _getNative(e) {
    if (e.native) return e.native;
    if (this._ctx?.viewer?.screenToNative) {
      return this._ctx.viewer.screenToNative(e.clientX, e.clientY);
    }
    return { x: 0, y: 0 };
  },

  _findNearestLandmark(mx, my, threshold) {
    const lms = this._getLandmarksForFrame();
    let best = null;
    let bestDist = threshold || 15;
    for (const lm of this._catalog) {
      const pt = lms[lm.id];
      if (!pt) continue;
      const cx = pt.w != null ? pt.x + pt.w / 2 : pt.x;
      const cy = pt.h != null ? pt.y + pt.h / 2 : pt.y;
      const d = Math.hypot(mx - cx, my - cy);
      if (d < bestDist) { bestDist = d; best = lm.id; }
    }
    return best;
  },

  _findContourVertex(mx, my, threshold) {
    const lm = this._catalog[this._selectedLmIdx];
    if (!lm) return null;
    const lms = this._getLandmarksForFrame();
    const pt = lms[lm.id];
    if (!pt?.contour || pt.contour.length < 3) return null;
    const thr = threshold || 8;
    for (let i = 0; i < pt.contour.length; i++) {
      const [vx, vy] = pt.contour[i];
      if (Math.hypot(mx - vx, my - vy) < thr) return { lmId: lm.id, vertexIdx: i };
    }
    return null;
  },

  _findZoneCorner(mx, my) {
    const lm = this._catalog[this._selectedLmIdx];
    if (!lm) return null;
    const lms = this._getLandmarksForFrame();
    const pt = lms[lm.id];
    if (!pt || pt.w == null) return null;
    const hs = HANDLE_SIZE + 4;
    const corners = [
      { id: 'tl', hx: pt.x, hy: pt.y },
      { id: 'tr', hx: pt.x + pt.w, hy: pt.y },
      { id: 'bl', hx: pt.x, hy: pt.y + pt.h },
      { id: 'br', hx: pt.x + pt.w, hy: pt.y + pt.h },
    ];
    for (const c of corners) {
      if (Math.abs(mx - c.hx) < hs && Math.abs(my - c.hy) < hs) {
        return { corner: c.id, lmId: lm.id, rect: { ...pt } };
      }
    }
    return null;
  },

  _onImageClick(e) {
    const { x, y } = this._getNative(e);

    // If a landmark is near, select it instead of placing
    const nearId = this._findNearestLandmark(x, y);
    if (nearId) {
      const idx = this._catalog.findIndex(l => l.id === nearId);
      if (idx >= 0) {
        this._selectedLmIdx = idx;
        this._refreshPanels();
        this._ctx.overlays.render();
      }
      return;
    }

    // Place point landmark
    const lm = this._catalog[this._selectedLmIdx];
    if (!lm || this._lmType(lm) === 'zone') return;

    const kv = this._ensureKeyView();
    this._annotations.key_views[kv].landmarks[lm.id] = { x, y, visible: true };
    this._advanceLandmark();
    this._ctx.overlays.render();
  },

  _onDragStart(e) {
    const { x, y } = this._getNative(e);

    // Priority 1: contour vertex
    const vtx = this._findContourVertex(x, y);
    if (vtx) {
      this._selectedVertex = vtx;
      this._draggingVertex = vtx;
      this._vertexDragMoved = false;
      e.preventDefault?.();
      return;
    }
    if (this._selectedVertex) { this._selectedVertex = null; }

    // Priority 2: zone resize handles
    const corner = this._findZoneCorner(x, y);
    if (corner) {
      this._resizing = corner;
      e.preventDefault?.();
      return;
    }

    // Priority 3: drag existing landmark
    const nearId = this._findNearestLandmark(x, y);
    if (nearId) {
      this._dragging = { lmId: nearId, startX: x, startY: y };
      this._dragMoved = false;
      const idx = this._catalog.findIndex(l => l.id === nearId);
      if (idx >= 0) this._selectedLmIdx = idx;
      e.preventDefault?.();
      return;
    }

    // Priority 4: start zone drawing
    const lm = this._catalog[this._selectedLmIdx];
    if (lm && this._lmType(lm) === 'zone') {
      this._drawingZone = { lmId: lm.id, x0: x, y0: y, x1: x, y1: y };
      e.preventDefault?.();
    }
  },

  _onDragMove(e) {
    const { x, y } = this._getNative(e);

    // Vertex drag
    if (this._draggingVertex) {
      this._vertexDragMoved = true;
      const kv = this._ensureKeyView();
      const pt = this._annotations.key_views[kv].landmarks[this._draggingVertex.lmId];
      if (pt?.contour?.[this._draggingVertex.vertexIdx]) {
        pt.contour[this._draggingVertex.vertexIdx] = [x, y];
        this._ctx.overlays.render();
      }
      return;
    }

    // Zone resize
    if (this._resizing) {
      const kv = this._ensureKeyView();
      const pt = this._annotations.key_views[kv].landmarks[this._resizing.lmId];
      if (pt) {
        const r = this._resizing.rect;
        if (this._resizing.corner === 'tl') { pt.x = x; pt.y = y; pt.w = r.x + r.w - x; pt.h = r.y + r.h - y; }
        else if (this._resizing.corner === 'tr') { pt.y = y; pt.w = x - pt.x; pt.h = r.y + r.h - y; }
        else if (this._resizing.corner === 'bl') { pt.x = x; pt.w = r.x + r.w - x; pt.h = y - pt.y; }
        else if (this._resizing.corner === 'br') { pt.w = x - pt.x; pt.h = y - pt.y; }
        if (pt.w < 10) pt.w = 10;
        if (pt.h < 10) pt.h = 10;
        this._ctx.overlays.render();
      }
      return;
    }

    // Landmark drag
    if (this._dragging) {
      if (Math.hypot(x - this._dragging.startX, y - this._dragging.startY) > DRAG_THRESHOLD) {
        this._dragMoved = true;
      }
      if (this._dragMoved) {
        const kv = this._ensureKeyView();
        const pt = this._annotations.key_views[kv].landmarks[this._dragging.lmId];
        if (pt) {
          if (pt.w != null) {
            pt.x += x - this._dragging.startX;
            pt.y += y - this._dragging.startY;
          } else {
            pt.x = x;
            pt.y = y;
          }
          this._dragging.startX = x;
          this._dragging.startY = y;
          this._ctx.overlays.render();
        }
      }
      return;
    }

    // Zone drawing
    if (this._drawingZone) {
      this._drawingZone.x1 = x;
      this._drawingZone.y1 = y;
      this._ctx.overlays.render();
    }
  },

  _onDragEnd(e) {
    const { x, y } = this._getNative(e);

    // Vertex drag end
    if (this._draggingVertex) {
      if (!this._vertexDragMoved) this._selectedVertex = this._draggingVertex;
      this._draggingVertex = null;
      this._vertexDragMoved = false;
      this._ctx.overlays.render();
      return;
    }

    // Zone resize end
    if (this._resizing) {
      const lmId = this._resizing.lmId;
      this._resizing = null;
      this._ctx.overlays.render();
      this._refreshPanels();
      this._detectContourForZone(lmId);
      return;
    }

    // Landmark drag end
    if (this._dragging) {
      const lmId = this._dragging.lmId;
      const wasDrag = this._dragMoved;
      this._dragging = null;
      this._dragMoved = false;
      this._ctx.overlays.render();
      this._refreshPanels();
      if (wasDrag) {
        const lms = this._getLandmarksForFrame();
        const pt = lms[lmId];
        if (pt?.w != null) this._detectContourForZone(lmId);
      }
      return;
    }

    // Zone drawing end
    if (this._drawingZone) {
      const zx = Math.min(this._drawingZone.x0, x);
      const zy = Math.min(this._drawingZone.y0, y);
      const zw = Math.abs(x - this._drawingZone.x0);
      const zh = Math.abs(y - this._drawingZone.y0);
      const lmId = this._drawingZone.lmId;
      this._drawingZone = null;

      if (zw > 10 && zh > 10) {
        const kv = this._ensureKeyView();
        this._annotations.key_views[kv].landmarks[lmId] = {
          x: zx, y: zy, w: zw, h: zh,
          cx: Math.round(zx + zw / 2), cy: Math.round(zy + zh / 2),
          visible: true,
        };
        this._advanceLandmark();
        this._ctx.overlays.render();
        this._detectContourForZone(lmId);
      } else {
        this._ctx.overlays.render();
      }
    }
  },

  async _detectContourForZone(lmId) {
    if (!this._acqId) return;
    const kv = this._ensureKeyView();
    const pt = this._annotations.key_views[kv].landmarks?.[lmId];
    if (!pt || pt.w == null) return;
    try {
      const result = await this._ba.post(
        `/api/landmarks/preview/${encodeURIComponent(this._acqId)}/detect-contour`,
        { frame_idx: this._frameIdx, x: pt.x, y: pt.y, w: pt.w, h: pt.h },
      );
      if (result.contour) {
        pt.contour = result.contour;
        pt.area_px = result.area_px;
        if (result.centroid) { pt.cx = result.centroid.x; pt.cy = result.centroid.y; }
        this._ctx.overlays.render();
      }
    } catch (e) {
      console.warn('[bone-annotator] Contour detection failed:', e);
    }
  },

  // ==================== ACTIONS ====================

  _advanceLandmark() {
    const lms = this._getLandmarksForFrame();
    for (let i = 0; i < this._catalog.length; i++) {
      const idx = (this._selectedLmIdx + 1 + i) % this._catalog.length;
      if (lms[this._catalog[idx].id] == null) {
        this._selectedLmIdx = idx;
        this._refreshPanels();
        return;
      }
    }
    // All placed on this frame
    this._refreshPanels();
  },

  _handleDelete() {
    if (this._selectedVertex) {
      const kv = this._ensureKeyView();
      const pt = this._annotations.key_views[kv].landmarks?.[this._selectedVertex.lmId];
      if (pt?.contour?.length > 3) {
        pt.contour.splice(this._selectedVertex.vertexIdx, 1);
        this._selectedVertex = null;
        this._ctx.overlays.render();
      }
    } else {
      const lm = this._catalog[this._selectedLmIdx];
      if (!lm || !this._annotations) return;
      for (const kv of Object.values(this._annotations.key_views)) {
        if (kv.frame_index === this._frameIdx && kv.landmarks?.[lm.id]) {
          delete kv.landmarks[lm.id];
          this._ctx.overlays.render();
          this._refreshPanels();
          return;
        }
      }
    }
  },

  _handleEscape() {
    if (this._selectedVertex) { this._selectedVertex = null; }
    else if (this._drawingZone) { this._drawingZone = null; }
    else if (this._dragging) { this._dragging = null; this._dragMoved = false; }
    this._ctx.overlays.render();
  },

  async _saveAnnotations() {
    if (!this._acqId || !this._annotations) return;
    try {
      await this._ba.post(
        `/api/landmarks/${encodeURIComponent(this._acqId)}`,
        this._annotations,
      );
      this._refreshPanels();
    } catch (e) {
      console.error('[bone-annotator] Save failed:', e);
    }
  },

  async _propagateEllipse() {
    if (!this._acqId || !this._annotations) return;
    await this._saveAnnotations();
    try {
      const total = this._ctx.frame?.total || 900;
      await this._ba.post(
        `/api/landmarks/${encodeURIComponent(this._acqId)}/propagate`,
        { total_frames: total },
      );
      // Reload annotations with propagated data
      await this._loadAnnotations();
      this._updateTimeline();
      this._ctx.overlays.render();
      this._refreshPanels();
    } catch (e) {
      console.error('[bone-annotator] Propagation failed:', e);
    }
  },

  async _propagateZoneMedSAM2() {
    if (!this._acqId || !this._annotations || !this._ctx.jobs) return;
    const lm = this._catalog[this._selectedLmIdx];
    if (!lm) return;

    const lms = this._getLandmarksForFrame();
    const pt = lms[lm.id];
    if (!pt?.contour || pt.contour.length < 3) return;

    await this._saveAnnotations();

    const total = this._ctx.frame?.total || 900;
    const acqId = this._acqId;
    const lmId = lm.id;

    this._propOverlay = { acqId, lmId };
    this._propResults = {};
    this._propStopped = false;

    // Create job
    const job = this._ctx.jobs.create({ label: `MedSAM2 ${lmId}` });
    this._propJob = job;

    try {
      await job.start({
        startUrl: null, // Manual control - we drive polling ourselves
      });
    } catch {
      // job.start may not support empty opts; we'll drive manually
    }

    // Launch propagation on bone-annotator
    try {
      await this._ba.post(
        `/api/landmarks/preview/${encodeURIComponent(acqId)}/propagate-zone`,
        {
          lm_id: lmId,
          seed_frame: this._frameIdx,
          contour: pt.contour,
          total_frames: total,
          img_w: this._ctx.viewport?.nativeWidth || 448,
          img_h: this._ctx.viewport?.nativeHeight || 448,
        },
      );
    } catch (e) {
      console.error('[bone-annotator] MedSAM2 launch failed:', e);
      this._propOverlay = null;
      return;
    }

    // Poll and display results
    await this._runPropDisplay(acqId, lmId, total);
  },

  async _runPropDisplay(acqId, lmId, totalFrames) {
    let displayCursor = 0;

    while (!this._propStopped) {
      if (!this._acqId || this._acqId !== acqId) break;

      let st;
      try {
        st = await this._ba.get(
          `/api/landmarks/preview/${encodeURIComponent(acqId)}/propagate-zone/${encodeURIComponent(lmId)}`,
        );
      } catch {
        await sleep(500);
        continue;
      }

      const done = st.done || 0;

      // Fetch new frames
      while (displayCursor < done && !this._propStopped) {
        let data;
        try {
          data = await this._ba.get(
            `/api/landmarks/preview/${encodeURIComponent(acqId)}/propagate-zone/${encodeURIComponent(lmId)}/frame/${displayCursor}`,
          );
        } catch {
          displayCursor++;
          continue;
        }

        if (data.status !== 'not_available') {
          this._propResults[displayCursor] = data;

          // Navigate to frame
          this._ctx.player.goTo(displayCursor);
          await sleep(40);

          // Auto-pause on high drift
          const drift = data.drift || 0;
          if (drift >= DRIFT_PAUSE && !data.occluded) {
            this._propStopped = true;
            this._refreshPanels();
            return;
          }
        }
        displayCursor++;
        await sleep(20);
      }

      if (st.status === 'ready') {
        this._propStopped = true;
        this._refreshPanels();
        break;
      }
      if (st.status === 'error') {
        this._propStopped = true;
        this._refreshPanels();
        break;
      }
      await sleep(500);
    }
  },

  async _resumePropagation() {
    if (!this._acqId || !this._propOverlay) return;
    const lm = this._catalog[this._selectedLmIdx];
    if (!lm) return;
    const lms = this._getLandmarksForFrame();
    const pt = lms[lm.id];
    if (!pt?.contour || pt.contour.length < 3) return;

    const acqId = this._propOverlay.acqId;
    const lmId = this._propOverlay.lmId;
    const total = this._ctx.frame?.total || 900;
    this._propStopped = false;

    try {
      await this._ba.post(
        `/api/landmarks/preview/${encodeURIComponent(acqId)}/propagate-zone/${encodeURIComponent(lmId)}/resume`,
        {
          frame_idx: this._frameIdx,
          contour: pt.contour,
          total_frames: total,
          img_w: this._ctx.viewport?.nativeWidth || 448,
          img_h: this._ctx.viewport?.nativeHeight || 448,
        },
      );
    } catch (e) {
      console.error('[bone-annotator] Resume failed:', e);
      return;
    }

    await this._runPropDisplay(acqId, lmId, total);
  },

  // ==================== PANELS ====================

  _refreshPanels() {
    if (!this._ctx) return;
    this._ctx.panels.update('landmark-palette', (el) => this._renderPalettePanel(el));
    this._ctx.panels.update('tools-formulas', (el) => this._renderToolsPanel(el));
    this._ctx.panels.update('cvat-tasks', (el) => this._renderTasksPanel(el));
  },

  _renderPalettePanel(el) {
    const catalog = this._catalog;
    const lms = this._getLandmarksForFrame();
    const isKV = this._isKeyViewFrame();
    const nPlaced = Object.keys(lms).length;

    // Key views status
    const keyViews = this._getKeyViews();
    let kvHtml = '';
    if (keyViews.length) {
      kvHtml = '<div style="padding:4px 8px;border-bottom:1px solid #2a2d3a;">';
      kvHtml += '<div style="font-size:9px;color:#8b8d98;text-transform:uppercase;margin-bottom:4px;">Vues cles</div>';
      kvHtml += '<div style="display:flex;gap:3px;flex-wrap:wrap;">';
      for (const v of keyViews) {
        const count = this._getViewAnnotationCount(v.deg);
        const total = catalog.length || 1;
        const isCurrent = this._frameIdx === v.frame_index;
        const isDone = count >= total;
        const borderColor = isCurrent ? '#e67e22' : (isDone ? '#22c55e' : (count > 0 ? '#f59e0b' : '#3a3d4a'));
        kvHtml += `<button class="ba-kv-btn" data-frame="${v.frame_index}" style="
          padding:2px 6px;border-radius:3px;border:1px solid ${borderColor};
          background:${isCurrent ? '#e67e2233' : 'transparent'};color:${borderColor};
          cursor:pointer;font-size:10px;font-family:monospace;
        ">${v.deg}deg (${count}/${total})</button>`;
      }
      kvHtml += '</div></div>';
    }

    // Header
    let html = `<div style="padding:6px 8px;font-size:11px;color:#8b8d98;border-bottom:1px solid #2a2d3a;">
      ${nPlaced}/${catalog.length} sur frame ${this._frameIdx} ${isKV ? '<span style="color:#e67e22;">[Vue cle]</span>' : ''}
    </div>`;
    html += kvHtml;

    // Landmark chips
    for (let i = 0; i < catalog.length; i++) {
      const lm = catalog[i];
      const placed = lms[lm.id] != null;
      const isActive = i === this._selectedLmIdx;
      const color = lmColor(lm, i);
      const type = this._lmType(lm);

      html += `<div class="ba-lm-item" data-idx="${i}" data-lm="${lm.id}" style="
        display:flex;align-items:center;gap:6px;padding:5px 8px;cursor:pointer;font-size:11px;
        border-left:3px solid ${isActive ? color : 'transparent'};
        background:${isActive ? color + '22' : (placed ? '#22c55e11' : 'transparent')};
        opacity:${placed && !isActive ? '0.6' : '1'};
      ">
        <span style="width:8px;height:8px;border-radius:50%;background:${color};flex-shrink:0;"></span>
        <span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#e4e4e7;">${lm.label || lm.id}</span>
        <span style="font-size:9px;color:#8b8d98;">${type === 'zone' ? '[R]' : ''}</span>
      </div>`;
    }

    el.innerHTML = html;

    // Event: click landmark chip
    el.querySelectorAll('.ba-lm-item').forEach(item => {
      item.addEventListener('click', () => {
        this._selectedLmIdx = parseInt(item.dataset.idx);
        this._selectedVertex = null;
        this._refreshPanels();
        this._ctx.overlays.render();
      });
      item.addEventListener('contextmenu', (ev) => {
        ev.preventDefault();
        const lmId = item.dataset.lm;
        const cur = this._lmType(this._catalog[parseInt(item.dataset.idx)]);
        this._typeOverrides[lmId] = cur === 'zone' ? 'point' : 'zone';
        this._refreshPanels();
      });
    });

    // Event: key view buttons
    el.querySelectorAll('.ba-kv-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const frame = parseInt(btn.dataset.frame);
        this._ctx.player.goTo(frame);
      });
    });
  },

  _renderToolsPanel(el) {
    let html = '';

    // Action buttons
    html += '<div style="padding:8px;display:flex;flex-direction:column;gap:6px;border-bottom:1px solid #2a2d3a;">';
    html += '<button id="ba-save" style="padding:5px 10px;border-radius:4px;border:none;background:#22c55e;color:#fff;cursor:pointer;font-size:11px;">Sauvegarder (S)</button>';
    html += '<button id="ba-prop-ellipse" style="padding:5px 10px;border-radius:4px;border:none;background:#e67e22;color:#fff;cursor:pointer;font-size:11px;">Propager ellipse (P)</button>';
    html += '<button id="ba-prop-medsam" style="padding:5px 10px;border-radius:4px;border:none;background:#2ecc71;color:#fff;cursor:pointer;font-size:11px;">Propager zone MedSAM2 (Z)</button>';

    // Resume button (visible when paused)
    if (this._propOverlay && this._propStopped) {
      html += '<button id="ba-resume" style="padding:5px 10px;border-radius:4px;border:none;background:#3498db;color:#fff;cursor:pointer;font-size:11px;">Reprendre propagation</button>';
    }

    // Propagation status
    if (this._propOverlay) {
      const nResults = Object.keys(this._propResults).length;
      const statusColor = this._propStopped ? '#f59e0b' : '#22c55e';
      html += `<div style="font-size:10px;color:${statusColor};padding:2px 0;">
        MedSAM2: ${nResults} frames ${this._propStopped ? '(pause)' : '(en cours...)'}
      </div>`;
    }

    html += '</div>';

    // Formulas
    html += '<div style="padding:8px;">';
    html += '<div style="font-size:9px;color:#8b8d98;text-transform:uppercase;margin-bottom:6px;">Formules</div>';
    if (this._formulas.length === 0) {
      html += '<div style="font-size:11px;color:#555;">Aucune formule</div>';
    } else {
      for (const f of this._formulas) {
        const ok = f.satisfied;
        const borderColor = ok ? '#22c55e' : '#ef4444';
        html += `<div style="padding:6px;margin-bottom:4px;border-radius:4px;background:#1a1d23;border-left:3px solid ${borderColor};font-size:11px;">
          <div style="font-weight:600;color:#e4e4e7;">${f.name || f.id}</div>
          <div style="font-size:10px;color:#8b8d98;">${f.landmarks_needed?.length || 0} LM</div>
          ${!ok && f.missing?.length ? `<div style="font-size:10px;color:#ef4444;">Manquants: ${f.missing.join(', ')}</div>` : ''}
        </div>`;
      }
    }
    html += '</div>';

    el.innerHTML = html;

    // Events
    el.querySelector('#ba-save')?.addEventListener('click', () => this._saveAnnotations());
    el.querySelector('#ba-prop-ellipse')?.addEventListener('click', () => this._propagateEllipse());
    el.querySelector('#ba-prop-medsam')?.addEventListener('click', () => this._propagateZoneMedSAM2());
    el.querySelector('#ba-resume')?.addEventListener('click', () => this._resumePropagation());
  },

  _renderTasksPanel(el) {
    if (!this._tasks.length) {
      el.innerHTML = '<div style="padding:12px;color:#8b8d98;font-size:11px;text-align:center;">Aucune tache CVAT pour cette acquisition</div>';
      return;
    }

    const statusColors = {
      created: '#718096', preparing: '#d69e2e', annotating: '#3182ce',
      reviewing: '#d69e2e', validated: '#38a169', rejected: '#e53e3e', failed: '#e53e3e',
    };

    let html = '';
    for (const t of this._tasks) {
      const color = statusColors[t.status] || '#718096';
      html += `<div style="padding:6px 8px;border-bottom:1px solid #2a2d3a;font-size:11px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="color:#e4e4e7;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${t.profile_id || t.id}</span>
          <span style="font-size:9px;padding:1px 6px;border-radius:3px;background:${color}33;color:${color};font-weight:600;">${t.status}</span>
        </div>
        ${t.cvat_url ? `<div style="font-size:9px;color:#58a6ff;margin-top:2px;">CVAT</div>` : ''}
        ${t.annotated_frames != null ? `<div style="font-size:9px;color:#8b8d98;">${t.annotated_frames}/${t.frame_count || '?'} frames</div>` : ''}
      </div>`;
    }
    el.innerHTML = html;
  },

  // ==================== TIMELINE ====================

  _buildCoverageTimeline(total) {
    const values = new Array(total).fill(null);
    if (!this._annotations) return values;

    // Key views
    for (const kv of Object.values(this._annotations.key_views || {})) {
      const idx = kv.frame_index;
      if (idx >= 0 && idx < total) {
        values[idx] = Object.keys(kv.landmarks || {}).length;
      }
    }

    // Propagated frames
    const frames = (this._annotations.propagated || {}).frames || {};
    for (const [idxStr, lms] of Object.entries(frames)) {
      const idx = parseInt(idxStr);
      if (idx >= 0 && idx < total) {
        values[idx] = Object.keys(lms || {}).length;
      }
    }

    return values;
  },

  _updateTimeline() {
    if (!this._ctx?.timeline) return;
    const total = this._ctx.frame?.total || 100;
    const values = this._buildCoverageTimeline(total);
    this._ctx.timeline.updateTrackData('annotation-coverage', values);
  },
};
