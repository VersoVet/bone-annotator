/**
 * Landmark panel UI components for Bone View plugin.
 *
 * Renders palette, tools, key-view status, and formula status
 * in PanelManager side panels.
 */

export class LandmarkPanel {
  constructor(plugin) {
    this._p = plugin;
    this._paletteEl = null;
    this._toolsEl = null;
    this._keyViewsEl = null;
    this._formulasEl = null;
    this._formulas = [];
  }

  update() {
    if (this._paletteEl) this.renderPalette(this._paletteEl);
    if (this._keyViewsEl) this.renderKeyViews(this._keyViewsEl);
  }

  renderPalette(el) {
    this._paletteEl = el;
    const p = this._p;
    const lms = p.getCurrentLandmarks();
    const catalog = p.catalog;

    el.innerHTML = `<div style="padding:8px;">
      ${catalog.map((lm, i) => {
        const placed = lms[lm.id] != null;
        const t = p.lmType(lm);
        const sel = i === p.selectedLmIdx;
        return `<div class="lm-chip" data-idx="${i}" style="
          display:flex;align-items:center;gap:6px;padding:4px 8px;margin:2px 0;
          border-radius:6px;cursor:pointer;font-size:12px;
          background:${sel ? '#3a3d4a' : '#2a2d3a'};
          border:1px solid ${sel ? '#e67e22' : 'transparent'};
          opacity:${placed ? 0.6 : 1};">
          <span style="width:10px;height:10px;border-radius:50%;background:${lm.color};flex-shrink:0;"></span>
          <span style="color:#e4e4e7;flex:1;">${lm.label}</span>
          ${t === 'zone' ? '<span style="font-size:9px;color:#888;">[R]</span>' : ''}
          ${placed ? '<span style="font-size:9px;color:#22c55e;">&#10003;</span>' : ''}
        </div>`;
      }).join('')}
      <div style="margin-top:8px;font-size:10px;color:#666;">
        Clic: selectionner | Clic droit: point↔cadre
      </div>
    </div>`;

    // Bind events
    el.querySelectorAll('.lm-chip').forEach(chip => {
      chip.onclick = () => {
        p.selectedLmIdx = parseInt(chip.dataset.idx);
        p.refresh();
      };
      chip.oncontextmenu = (e) => {
        e.preventDefault();
        const lm = catalog[parseInt(chip.dataset.idx)];
        if (lm) p.toggleLmType(lm);
      };
    });
  }

  renderTools(el) {
    this._toolsEl = el;
    el.innerHTML = `<div style="padding:8px;display:flex;flex-direction:column;gap:6px;">
      <button id="lm-btn-save" style="padding:6px 12px;background:#e67e22;color:#fff;border:none;border-radius:4px;cursor:pointer;font-size:12px;">
        Sauvegarder (Ctrl+S)
      </button>
      <button id="lm-btn-prop-ellipse" style="padding:6px 12px;background:#3b82f6;color:#fff;border:none;border-radius:4px;cursor:pointer;font-size:12px;">
        Propager ellipse (P)
      </button>
      <button id="lm-btn-prop-medsam" style="padding:6px 12px;background:#22c55e;color:#fff;border:none;border-radius:4px;cursor:pointer;font-size:12px;">
        Propager zone MedSAM2 (M)
      </button>
      <button id="lm-btn-resume" style="padding:6px 12px;background:#3498db;color:#fff;border:none;border-radius:4px;cursor:pointer;font-size:12px;display:none;">
        Reprendre propagation
      </button>
      <button id="lm-btn-next" style="padding:6px 12px;background:#2a2d3a;color:#e4e4e7;border:1px solid #3a3d4a;border-radius:4px;cursor:pointer;font-size:12px;">
        Vue suivante (N)
      </button>
      <div id="lm-prop-bar" style="display:none;height:16px;background:#1a1d23;border-radius:8px;overflow:hidden;position:relative;">
        <div id="lm-prop-fill" style="height:100%;width:0;background:#e67e22;transition:width .3s;border-radius:8px;"></div>
        <span id="lm-prop-label" style="position:absolute;top:0;left:0;right:0;bottom:0;font-size:9px;line-height:16px;text-align:center;color:#ccc;"></span>
      </div>
    </div>`;

    // Bind buttons
    el.querySelector('#lm-btn-save').onclick = () => this._p.save();
    el.querySelector('#lm-btn-prop-ellipse').onclick = () => this._p._propagation?.propagateEllipse();
    el.querySelector('#lm-btn-prop-medsam').onclick = () => this._p._propagation?.propagateMedSAM2();
    el.querySelector('#lm-btn-resume').onclick = () => this._p._propagation?.resume();
    el.querySelector('#lm-btn-next').onclick = () => this._p.goToNextView();
  }

  renderKeyViews(el) {
    this._keyViewsEl = el;
    const p = this._p;
    const keyViews = p.ctx?.acquisition?.calibrated_key_views || [];
    const totalLm = p.catalog.length || 1;
    const currentFrame = p.ctx?.frame?.index ?? 0;

    let doneCount = 0;
    const rows = keyViews.map(kv => {
      const count = p._countLandmarksAtFrame(kv.frame_index);
      const isCurrent = currentFrame === kv.frame_index;
      const complete = count >= totalLm;
      if (complete) doneCount++;
      const color = complete ? '#22c55e' : count > 0 ? '#ffc107' : '#666';
      return `<div data-frame="${kv.frame_index}" style="
        display:flex;align-items:center;gap:8px;padding:4px 8px;cursor:pointer;
        border-radius:4px;border:1px solid ${isCurrent ? '#e67e22' : 'transparent'};
        background:${isCurrent ? '#3a3d4a' : 'transparent'};">
        <span style="color:${color};font-weight:bold;font-size:12px;">${kv.anatomical_angle || kv.label || '?'}°</span>
        <span style="color:#888;font-size:11px;">${count}/${totalLm}</span>
        ${complete ? '<span style="color:#22c55e;font-size:10px;">&#10003;</span>' : ''}
      </div>`;
    }).join('');

    el.innerHTML = `<div style="padding:8px;">
      ${rows || '<div style="color:#666;font-size:12px;">Pas de calibration</div>'}
      <div style="margin-top:6px;font-size:11px;color:#888;">${doneCount}/${keyViews.length} vues completes</div>
    </div>`;

    el.querySelectorAll('[data-frame]').forEach(row => {
      row.onclick = () => p.ctx?.player?.goTo(parseInt(row.dataset.frame));
    });
  }

  async loadFormulas(boneType, region) {
    try {
      const data = await this._p.api.get(`/api/landmarks/formula-status/${boneType}/${region}`);
      this._formulas = data.formulas || [];
    } catch (e) {
      this._formulas = [];
    }
    if (this._formulasEl) this.renderFormulas(this._formulasEl);
  }

  renderFormulas(el) {
    this._formulasEl = el;
    if (!this._formulas.length) {
      el.innerHTML = '<div style="padding:8px;color:#666;font-size:12px;">Aucune formule configuree</div>';
      return;
    }
    el.innerHTML = `<div style="padding:8px;">
      ${this._formulas.map(f => {
        const ok = f.satisfied;
        const color = ok ? '#22c55e' : '#ef4444';
        return `<div style="padding:6px;margin:3px 0;border-radius:4px;background:#2a2d3a;border-left:3px solid ${color};font-size:12px;">
          <div style="font-weight:600;color:#e4e4e7;">${f.name || f.id}</div>
          <div style="color:#888;font-size:10px;">${f.landmarks_needed.length} landmarks</div>
          ${!ok ? `<div style="color:#ef4444;font-size:10px;">Manquants: ${f.missing.join(', ')}</div>` : ''}
        </div>`;
      }).join('')}
    </div>`;
  }

  updatePropBar(pct, label, color) {
    const bar = this._toolsEl?.querySelector('#lm-prop-bar');
    const fill = this._toolsEl?.querySelector('#lm-prop-fill');
    const lbl = this._toolsEl?.querySelector('#lm-prop-label');
    if (!bar) return;
    bar.style.display = '';
    fill.style.width = pct + '%';
    if (color) fill.style.background = color;
    lbl.textContent = label;
  }

  showResumeButton(show) {
    const btn = this._toolsEl?.querySelector('#lm-btn-resume');
    if (btn) btn.style.display = show ? '' : 'none';
  }
}
