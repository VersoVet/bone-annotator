/**
 * Propagation manager for landmarks plugin.
 *
 * Handles ellipse-fit propagation (points) and MedSAM2 propagation (zones)
 * with real-time progress, drift monitoring, occlusion detection,
 * and interactive correction.
 */

const DRIFT_PAUSE = 0.5;

export class PropagationManager {
  constructor(plugin) {
    this._p = plugin;
    this._running = false;
    this._stopped = false;
    this._activeJob = null; // {acqId, lmId}
  }

  async propagateEllipse() {
    const p = this._p;
    if (!p.annotations) return;
    await p.save();
    const acqId = p.ctx?.acquisition?.acquisition_id;
    const total = p.ctx?.frame?.total || 900;
    p._panel.updatePropBar(0, 'Propagation ellipse...');

    try {
      const result = await p.api.post(
        `/api/landmarks/${acqId}/propagate`,
        { total_frames: total },
      );
      // Reload annotations
      const data = await p.api.get(`/api/landmarks/${acqId}`);
      if (data.status !== 'empty') p._annotations = data;
      p._panel.updatePropBar(100,
        `Ellipse: ${result.stats?.landmarks_propagated || 0} LM, ${result.stats?.frames_with_data || 0} frames`);
      p.refresh();
    } catch (e) {
      p._panel.updatePropBar(0, 'Erreur: ' + e.message, '#c0392b');
    }
  }

  async propagateMedSAM2() {
    const p = this._p;
    if (!p.annotations) return;
    const lm = p.catalog[p.selectedLmIdx];
    if (!lm) return;

    const lms = p.getCurrentLandmarks();
    const pt = lms[lm.id];
    if (!pt?.contour || pt.contour.length < 3) {
      console.warn('No contour for MedSAM2 propagation');
      return;
    }

    await p.save();
    const acqId = p.ctx?.acquisition?.acquisition_id;
    const total = p.ctx?.frame?.total || 900;
    const frameIdx = p.ctx?.frame?.index ?? 0;

    // Ensure frame cache is ready
    p._panel.updatePropBar(0, 'Verification cache...');
    try {
      await p.api.post(`/api/landmarks/preview/${acqId}/prefetch`, { total_frames: total });
      // Poll cache until ready
      for (let i = 0; i < 600; i++) {
        const st = await p.api.get(`/api/landmarks/preview/${acqId}/prefetch`);
        if (st.status === 'ready') break;
        if (st.status === 'error') throw new Error(st.error);
        p._panel.updatePropBar(st.pct || 0, `Cache: ${st.done || 0}/${st.total || '?'}`);
        await this._sleep(1000);
      }
    } catch (e) {
      p._panel.updatePropBar(0, 'Cache erreur: ' + e.message, '#c0392b');
      return;
    }

    // Start propagation
    p._panel.updatePropBar(0, 'MedSAM2: lancement...');
    this._running = true;
    this._stopped = false;
    this._activeJob = { acqId, lmId: lm.id };

    try {
      await p.api.post(`/api/landmarks/preview/${acqId}/propagate-zone`, {
        lm_id: lm.id,
        seed_frame: frameIdx,
        contour: pt.contour,
        total_frames: total,
        img_w: p.ctx?.viewport?.nativeWidth || 448,
        img_h: p.ctx?.viewport?.nativeHeight || 448,
      });
    } catch (e) {
      p._panel.updatePropBar(0, 'Erreur: ' + e.message, '#c0392b');
      this._running = false;
      return;
    }

    // Sequential display loop
    await this._displayLoop(acqId, lm.id, total);
  }

  async resume() {
    const p = this._p;
    if (!this._activeJob) return;
    const lm = p.catalog[p.selectedLmIdx];
    if (!lm) return;
    const lms = p.getCurrentLandmarks();
    const pt = lms[lm.id];
    if (!pt?.contour || pt.contour.length < 3) return;

    const { acqId, lmId } = this._activeJob;
    const total = p.ctx?.frame?.total || 900;
    const frameIdx = p.ctx?.frame?.index ?? 0;
    this._stopped = false;
    this._running = true;
    p._panel.showResumeButton(false);
    p._panel.updatePropBar(0, 'MedSAM2: reprise...');

    try {
      await p.api.post(`/api/landmarks/preview/${acqId}/propagate-zone/${lmId}/resume`, {
        frame_idx: frameIdx,
        contour: pt.contour,
        total_frames: total,
        img_w: p.ctx?.viewport?.nativeWidth || 448,
        img_h: p.ctx?.viewport?.nativeHeight || 448,
      });
    } catch (e) {
      p._panel.updatePropBar(0, 'Erreur: ' + e.message, '#c0392b');
      this._running = false;
      return;
    }

    await this._displayLoop(acqId, lmId, total, frameIdx);
  }

  stop() {
    this._stopped = true;
    this._running = false;
  }

  get isRunning() { return this._running; }

  // === Private ===

  async _displayLoop(acqId, lmId, totalFrames, startFrom = 0) {
    const p = this._p;
    let cursor = startFrom;
    const driftTrack = new Array(totalFrames).fill(null);

    while (!this._stopped) {
      // Poll status
      let st;
      try {
        st = await p.api.get(`/api/landmarks/preview/${acqId}/propagate-zone/${lmId}`);
      } catch (e) { await this._sleep(500); continue; }

      const done = st.done || 0;

      // Display new frames
      while (cursor < done && !this._stopped) {
        let data;
        try {
          data = await p.api.get(`/api/landmarks/preview/${acqId}/propagate-zone/${lmId}/frame/${cursor}`);
        } catch (e) { cursor++; continue; }

        if (data.status === 'not_available') { cursor++; continue; }

        const drift = data.drift || 0;
        const occluded = data.occluded || false;

        // Navigate to frame and render
        p.ctx?.player?.goTo(cursor);
        await this._sleep(40);

        // Draw overlay via dedicated contour layer
        this._drawPropContour(data, cursor, occluded, drift);

        // Update drift timeline
        driftTrack[cursor] = Math.round(drift * 100);
        p.ctx?.timeline?.updateTrackData('landmark-drift', driftTrack);

        // Update progress bar
        const color = drift < 0.3 ? undefined : drift < DRIFT_PAUSE ? '#ffc107' : '#c0392b';
        const label = occluded
          ? `Frame ${cursor}/${totalFrames} — OCCULTEE`
          : `Frame ${cursor}/${totalFrames} A=${data.area_px} drift=${(drift * 100).toFixed(0)}%`;
        p._panel.updatePropBar((cursor / totalFrames) * 100, label, color);

        // Auto-pause on high drift
        if (drift >= DRIFT_PAUSE && !occluded) {
          this._stopped = true;
          this._running = false;
          p._panel.showResumeButton(true);
          p._panel.updatePropBar(
            (cursor / totalFrames) * 100,
            `PAUSE — drift ${(drift * 100).toFixed(0)}% — Corrigez frame ${cursor}`,
            '#c0392b',
          );
          return;
        }

        cursor++;
        await this._sleep(20);
      }

      if (st.status === 'ready') {
        p._panel.updatePropBar(100, `MedSAM2: ${done} frames en ${st.elapsed_s}s`);
        this._running = false;
        break;
      }
      if (st.status === 'error') {
        p._panel.updatePropBar(0, 'Erreur: ' + (st.error || '?'), '#c0392b');
        this._running = false;
        break;
      }

      await this._sleep(500);
    }
  }

  _drawPropContour(data, frameIdx, occluded, drift) {
    const p = this._p;
    // Add a temporary overlay layer for propagation preview
    p.ctx?.overlays?.addLayer('prop-preview', (ctx, transform) => {
      const scale = transform.scale || 1;
      if (occluded) {
        ctx.save();
        ctx.fillStyle = 'rgba(0,0,0,0.5)';
        ctx.fillRect(0, 0, transform.nativeWidth, transform.nativeHeight);
        ctx.font = `bold ${16 / scale}px sans-serif`;
        ctx.fillStyle = '#888';
        ctx.textAlign = 'center';
        ctx.fillText('ZONE OCCULTEE', transform.nativeWidth / 2, transform.nativeHeight / 2);
        ctx.restore();
        return;
      }
      if (!data.contour || data.contour.length < 3) return;

      const color = drift < 0.3 ? '#00ff88' : drift < 0.5 ? '#ffc107' : '#ff4444';
      ctx.save();
      ctx.beginPath();
      ctx.moveTo(data.contour[0][0], data.contour[0][1]);
      for (let i = 1; i < data.contour.length; i++) ctx.lineTo(data.contour[i][0], data.contour[i][1]);
      ctx.closePath();
      ctx.strokeStyle = color;
      ctx.lineWidth = 2.5 / scale;
      ctx.stroke();
      ctx.fillStyle = color;
      ctx.globalAlpha = 0.1;
      ctx.fill();
      ctx.globalAlpha = 1;

      // HUD
      ctx.fillStyle = 'rgba(0,0,0,0.8)';
      const hudW = 260 / scale, hudH = 50 / scale;
      ctx.fillRect(5 / scale, 5 / scale, hudW, hudH);
      ctx.font = `bold ${12 / scale}px sans-serif`;
      ctx.fillStyle = color;
      ctx.fillText(`Frame ${frameIdx}  A=${data.area_px}px`, 10 / scale, 22 / scale);
      ctx.fillText(`Drift: ${(drift * 100).toFixed(1)}%  Conf: ${((data.confidence || 0) * 100).toFixed(0)}%`,
        10 / scale, 40 / scale);

      // Centroid
      ctx.beginPath();
      ctx.arc(data.cx, data.cy, 5 / scale, 0, Math.PI * 2);
      ctx.fillStyle = color;
      ctx.fill();
      ctx.restore();
    }, { visible: true, zIndex: 30 });

    p.ctx?.overlays?.render();
  }

  _sleep(ms) {
    return new Promise(r => setTimeout(r, ms));
  }
}
