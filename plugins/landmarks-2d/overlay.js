/**
 * Landmark overlay renderer and interaction handler.
 *
 * Renders points, zones (rectangles + contours), handles drag, resize,
 * vertex editing — all in native image coordinates via OverlayEngine.
 */

const DRAG_THRESHOLD = 6;
const HANDLE_SIZE = 8;
const VERTEX_HIT = 8;

export class LandmarkOverlay {
  constructor(plugin) {
    this._p = plugin;
    this._dragging = null;    // {lmId, startX, startY}
    this._dragMoved = false;
    this._resizing = null;    // {lmId, corner, origRect}
    this._drawingZone = null; // {lmId, x0, y0, x1, y1}
    this._draggingVertex = null;
    this._vertexMoved = false;
    this._hoverInfo = null;   // cursor hint
  }

  cancelDrawing() {
    this._drawingZone = null;
    this._dragging = null;
    this._resizing = null;
    this._draggingVertex = null;
  }

  render(ctx, transform) {
    const plugin = this._p;
    const catalog = plugin.catalog;
    const lms = plugin.getCurrentLandmarks();
    const scale = transform.scale || 1;
    const selIdx = plugin.selectedLmIdx;

    // Draw all landmarks
    catalog.forEach((lm, i) => {
      const pt = lms[lm.id];
      if (!pt) return;
      const selected = i === selIdx;
      const alpha = pt.conf != null ? pt.conf : 1.0;

      if (pt.w != null && pt.h != null) {
        this._drawZone(ctx, scale, pt, lm, selected, alpha);
      } else {
        this._drawPoint(ctx, scale, pt.x, pt.y, lm.color, lm.label, selected, alpha);
      }
    });

    // Drawing zone preview
    if (this._drawingZone) {
      const lm = catalog.find(l => l.id === this._drawingZone.lmId);
      if (lm) {
        const z = this._drawingZone;
        const x = Math.min(z.x0, z.x1), y = Math.min(z.y0, z.y1);
        const w = Math.abs(z.x1 - z.x0), h = Math.abs(z.y1 - z.y0);
        ctx.save();
        ctx.strokeStyle = lm.color;
        ctx.lineWidth = 2 / scale;
        ctx.setLineDash([6 / scale, 3 / scale]);
        ctx.strokeRect(x, y, w, h);
        ctx.restore();
      }
    }
  }

  _drawPoint(ctx, scale, x, y, color, label, selected, alpha) {
    const r = (selected ? 10 : 7) / scale;
    ctx.save();
    ctx.globalAlpha = alpha;
    // Circle
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.fill();
    ctx.strokeStyle = '#fff';
    ctx.lineWidth = 1.5 / scale;
    ctx.stroke();
    // Label
    ctx.font = `bold ${12 / scale}px sans-serif`;
    ctx.fillStyle = '#fff';
    ctx.strokeStyle = '#000';
    ctx.lineWidth = 3 / scale;
    ctx.strokeText(label, x + r + 4 / scale, y + 4 / scale);
    ctx.fillText(label, x + r + 4 / scale, y + 4 / scale);
    // Selection ring
    if (selected) {
      ctx.beginPath();
      ctx.arc(x, y, r + 4 / scale, 0, Math.PI * 2);
      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 1 / scale;
      ctx.setLineDash([3 / scale, 3 / scale]);
      ctx.stroke();
    }
    ctx.restore();
  }

  _drawZone(ctx, scale, pt, lm, selected, alpha) {
    const { x, y, w, h, contour } = pt;
    ctx.save();
    ctx.globalAlpha = alpha;

    // Bounding box
    ctx.strokeStyle = lm.color;
    ctx.lineWidth = (selected ? 2 : 1) / scale;
    ctx.setLineDash(contour ? [4 / scale, 4 / scale] : []);
    ctx.strokeRect(x, y, w, h);

    // Contour polygon
    if (contour && contour.length > 2) {
      ctx.beginPath();
      ctx.moveTo(contour[0][0], contour[0][1]);
      for (let i = 1; i < contour.length; i++) ctx.lineTo(contour[i][0], contour[i][1]);
      ctx.closePath();
      ctx.strokeStyle = '#00ff88';
      ctx.lineWidth = 2 / scale;
      ctx.setLineDash([]);
      ctx.stroke();
      ctx.fillStyle = '#00ff88';
      ctx.globalAlpha = alpha * 0.1;
      ctx.fill();
      ctx.globalAlpha = alpha;

      // Editable vertices
      if (selected) {
        const selVtx = this._p.selectedVertex;
        for (let i = 0; i < contour.length; i++) {
          const [vx, vy] = contour[i];
          const isSel = selVtx && selVtx.vertexIdx === i;
          const r = (isSel ? 6 : 4) / scale;
          ctx.beginPath();
          ctx.arc(vx, vy, r, 0, Math.PI * 2);
          ctx.fillStyle = isSel ? '#ff4444' : '#fff';
          ctx.fill();
          ctx.strokeStyle = isSel ? '#fff' : '#00ff88';
          ctx.lineWidth = (isSel ? 2 : 1.5) / scale;
          ctx.stroke();
        }
      }
    }

    // Label
    ctx.setLineDash([]);
    ctx.font = `bold ${11 / scale}px sans-serif`;
    ctx.fillStyle = '#fff';
    ctx.strokeStyle = '#000';
    ctx.lineWidth = 3 / scale;
    ctx.strokeText(lm.label, x + 2 / scale, y - 4 / scale);
    ctx.fillText(lm.label, x + 2 / scale, y - 4 / scale);

    // Centroid
    const cx = x + w / 2, cy = y + h / 2;
    ctx.strokeStyle = lm.color;
    ctx.lineWidth = 1 / scale;
    ctx.beginPath();
    ctx.moveTo(cx - 6 / scale, cy);
    ctx.lineTo(cx + 6 / scale, cy);
    ctx.moveTo(cx, cy - 6 / scale);
    ctx.lineTo(cx, cy + 6 / scale);
    ctx.stroke();

    // Resize handles
    if (selected) {
      const hs = HANDLE_SIZE / scale;
      ctx.fillStyle = '#fff';
      ctx.strokeStyle = lm.color;
      for (const [hx, hy] of [[x, y], [x + w, y], [x, y + h], [x + w, y + h]]) {
        ctx.fillRect(hx - hs / 2, hy - hs / 2, hs, hs);
        ctx.strokeRect(hx - hs / 2, hy - hs / 2, hs, hs);
      }
    }

    ctx.restore();
  }

  // === Interaction handlers ===

  handleClick(nx, ny) {
    if (this._drawingZone || this._dragging || this._resizing) return;
    const plugin = this._p;
    const lm = plugin.catalog[plugin.selectedLmIdx];
    if (!lm || plugin.lmType(lm) === 'zone') return;
    if (this._findNearest(nx, ny)) return; // Near existing → was drag
    const kv = plugin.ensureKeyView();
    plugin.annotations.key_views[kv].landmarks[lm.id] = { x: nx, y: ny, visible: true };
    plugin.nextLandmark();
    plugin.refresh();
  }

  handleDragStart(nx, ny) {
    const plugin = this._p;

    // Vertex?
    const vtx = this._findVertex(nx, ny);
    if (vtx) {
      this._draggingVertex = vtx;
      this._vertexMoved = false;
      plugin.selectedVertex = vtx;
      plugin.refresh();
      return;
    }

    // Corner resize?
    const corner = this._findCorner(nx, ny);
    if (corner) {
      this._resizing = corner;
      return;
    }

    // Near landmark → drag
    const nearId = this._findNearest(nx, ny);
    if (nearId) {
      this._dragging = { lmId: nearId, startX: nx, startY: ny };
      this._dragMoved = false;
      const idx = plugin.catalog.findIndex(l => l.id === nearId);
      if (idx >= 0) plugin.selectedLmIdx = idx;
      plugin.refresh();
      return;
    }

    // Zone draw
    const lm = plugin.catalog[plugin.selectedLmIdx];
    if (lm && plugin.lmType(lm) === 'zone') {
      this._drawingZone = { lmId: lm.id, x0: nx, y0: ny, x1: nx, y1: ny };
    }
  }

  handleDragMove(nx, ny) {
    const plugin = this._p;

    if (this._draggingVertex) {
      this._vertexMoved = true;
      const kv = plugin.ensureKeyView();
      const pt = plugin.annotations.key_views[kv]?.landmarks?.[this._draggingVertex.lmId];
      if (pt?.contour?.[this._draggingVertex.vertexIdx]) {
        pt.contour[this._draggingVertex.vertexIdx] = [nx, ny];
        plugin.refresh();
      }
      return;
    }

    if (this._resizing) {
      const kv = plugin.ensureKeyView();
      const pt = plugin.annotations.key_views[kv]?.landmarks?.[this._resizing.lmId];
      if (pt) {
        const r = this._resizing.origRect;
        if (this._resizing.corner === 'tl') { pt.x = nx; pt.y = ny; pt.w = r.x + r.w - nx; pt.h = r.y + r.h - ny; }
        else if (this._resizing.corner === 'tr') { pt.y = ny; pt.w = nx - pt.x; pt.h = r.y + r.h - ny; }
        else if (this._resizing.corner === 'bl') { pt.x = nx; pt.w = r.x + r.w - nx; pt.h = ny - pt.y; }
        else if (this._resizing.corner === 'br') { pt.w = nx - pt.x; pt.h = ny - pt.y; }
        if (pt.w < 10) pt.w = 10;
        if (pt.h < 10) pt.h = 10;
        plugin.refresh();
      }
      return;
    }

    if (this._dragging) {
      const d = this._dragging;
      if (Math.hypot(nx - d.startX, ny - d.startY) > DRAG_THRESHOLD) this._dragMoved = true;
      if (this._dragMoved) {
        const kv = plugin.ensureKeyView();
        const pt = plugin.annotations.key_views[kv]?.landmarks?.[d.lmId];
        if (pt) {
          if (pt.w != null) { pt.x += nx - d.startX; pt.y += ny - d.startY; }
          else { pt.x = nx; pt.y = ny; }
          d.startX = nx; d.startY = ny;
          plugin.refresh();
        }
      }
      return;
    }

    if (this._drawingZone) {
      this._drawingZone.x1 = nx;
      this._drawingZone.y1 = ny;
      plugin.refresh();
    }
  }

  handleDragEnd(nx, ny) {
    const plugin = this._p;

    if (this._draggingVertex) {
      if (!this._vertexMoved) plugin.selectedVertex = this._draggingVertex;
      this._draggingVertex = null;
      plugin.refresh();
      return;
    }

    if (this._resizing) {
      const lmId = this._resizing.lmId;
      this._resizing = null;
      plugin.refresh();
      this._detectContour(lmId);
      return;
    }

    if (this._dragging) {
      const lmId = this._dragging.lmId;
      const wasDrag = this._dragMoved;
      this._dragging = null;
      this._dragMoved = false;
      plugin.refresh();
      if (wasDrag) {
        const lms = plugin.getCurrentLandmarks();
        if (lms[lmId]?.w != null) this._detectContour(lmId);
      }
      return;
    }

    if (this._drawingZone) {
      const z = this._drawingZone;
      const lmId = z.lmId;
      this._drawingZone = null;
      const zx = Math.min(z.x0, nx), zy = Math.min(z.y0, ny);
      const zw = Math.abs(nx - z.x0), zh = Math.abs(ny - z.y0);
      if (zw > 10 && zh > 10) {
        const kv = plugin.ensureKeyView();
        plugin.annotations.key_views[kv].landmarks[lmId] = {
          x: zx, y: zy, w: zw, h: zh,
          cx: Math.round(zx + zw / 2), cy: Math.round(zy + zh / 2),
          visible: true,
        };
        plugin.nextLandmark();
        plugin.refresh();
        this._detectContour(lmId);
      } else {
        plugin.refresh();
      }
    }
  }

  handlePointerMove(nx, ny) {
    // Could update cursor hint if needed
  }

  handleDblClick(nx, ny) {
    // Add vertex to contour edge
    const plugin = this._p;
    const lm = plugin.catalog[plugin.selectedLmIdx];
    if (!lm) return;
    const kv = plugin.ensureKeyView();
    const pt = plugin.annotations.key_views[kv]?.landmarks?.[lm.id];
    if (!pt?.contour || pt.contour.length < 3) return;

    let bestDist = 20, bestIdx = -1;
    const c = pt.contour;
    for (let i = 0; i < c.length; i++) {
      const [ax, ay] = c[i];
      const [bx, by] = c[(i + 1) % c.length];
      const d = this._distToSegment(nx, ny, ax, ay, bx, by);
      if (d < bestDist) { bestDist = d; bestIdx = i; }
    }
    if (bestIdx >= 0) {
      pt.contour.splice(bestIdx + 1, 0, [nx, ny]);
      plugin.selectedVertex = { lmId: lm.id, vertexIdx: bestIdx + 1 };
      plugin.refresh();
    }
  }

  // === Private helpers ===

  _findNearest(mx, my, threshold = 15) {
    const lms = this._p.getCurrentLandmarks();
    let best = null, bestDist = threshold;
    for (const lm of this._p.catalog) {
      const pt = lms[lm.id];
      if (!pt) continue;
      const cx = pt.w != null ? pt.x + pt.w / 2 : pt.x;
      const cy = pt.w != null ? pt.y + pt.h / 2 : pt.y;
      const d = Math.hypot(mx - cx, my - cy);
      if (d < bestDist) { bestDist = d; best = lm.id; }
    }
    return best;
  }

  _findVertex(mx, my) {
    const plugin = this._p;
    const lm = plugin.catalog[plugin.selectedLmIdx];
    if (!lm) return null;
    const lms = plugin.getCurrentLandmarks();
    const pt = lms[lm.id];
    if (!pt?.contour) return null;
    for (let i = 0; i < pt.contour.length; i++) {
      const [vx, vy] = pt.contour[i];
      if (Math.hypot(mx - vx, my - vy) < VERTEX_HIT) return { lmId: lm.id, vertexIdx: i };
    }
    return null;
  }

  _findCorner(mx, my) {
    const plugin = this._p;
    const lm = plugin.catalog[plugin.selectedLmIdx];
    if (!lm) return null;
    const lms = plugin.getCurrentLandmarks();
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
        return { lmId: lm.id, corner: c.id, origRect: { ...pt } };
      }
    }
    return null;
  }

  async _detectContour(lmId) {
    const plugin = this._p;
    const kv = plugin.ensureKeyView();
    const pt = plugin.annotations.key_views[kv]?.landmarks?.[lmId];
    if (!pt || pt.w == null) return;
    const acqId = plugin.ctx.acquisition?.acquisition_id;
    const frameIdx = plugin.ctx.frame?.index ?? 0;
    try {
      const result = await plugin.api.post(
        `/api/landmarks/preview/${acqId}/detect-contour`,
        { frame_idx: frameIdx, x: pt.x, y: pt.y, w: pt.w, h: pt.h },
      );
      if (result.contour) {
        pt.contour = result.contour;
        pt.area_px = result.area_px;
        pt.cx = result.centroid.x;
        pt.cy = result.centroid.y;
        plugin.refresh();
      }
    } catch (e) {
      console.warn('Contour detection failed:', e);
    }
  }

  _distToSegment(px, py, ax, ay, bx, by) {
    const dx = bx - ax, dy = by - ay;
    const len2 = dx * dx + dy * dy;
    if (len2 < 1) return Math.hypot(px - ax, py - ay);
    let t = ((px - ax) * dx + (py - ay) * dy) / len2;
    t = Math.max(0, Math.min(1, t));
    return Math.hypot(px - (ax + t * dx), py - (ay + t * dy));
  }
}
