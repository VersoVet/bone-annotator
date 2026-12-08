# Bone Annotator - Landmarks Frontend Functional Parity Matrix

Mapping of the existing `landmarks.html` single-page app (1305 LOC) to Bone View (BV) plugin components.

---

## Status Legend

| Status | Meaning |
|--------|---------|
| **DIRECT_MAP** | Maps directly to an existing BV component with no or minimal configuration |
| **PANEL_CUSTOM** | Requires a custom panel registered in BV's PanelManager |
| **OVERLAY_CUSTOM** | Requires a custom render function for BV's OverlayEngine |
| **ENDPOINT_REUSE** | Existing backend endpoint, call via ServiceClient |
| **EXTENSION_NEEDED** | Requires a new BV core capability (file a request) |
| **NOT_NEEDED** | Handled natively by BV core, no plugin code required |

---

## Parity Matrix

| # | Feature | Sub-feature | Current Implementation | BV Component(s) | Status | Notes |
|---|---------|-------------|----------------------|------------------|--------|-------|
| **1** | **Acquisition Browser** | | Sidebar with dynamic index | AcquisitionProvider | **NOT_NEEDED** | BV core handles catalog, thumbnails, filters |
| 1a | | BoneStore scan (cached) | `GET /api/landmarks/acquisitions` | AcquisitionProvider.catalog | **NOT_NEEDED** | Provider fetches and caches catalog |
| 1b | | Bone type / region filters | Custom `<select>` dropdowns | AcquisitionProvider.filters | **NOT_NEEDED** | Built-in filter UI |
| 1c | | Coverage badges (complete/partial/none) | DOM badge per acquisition | AcquisitionProvider | **PANEL_CUSTOM** | Custom badge renderer needed to show annotation coverage per acquisition |
| 1d | | Background scan indicator | Animated CSS spinner | AcquisitionProvider | **NOT_NEEDED** | Provider shows loading state natively |
| **2** | **Frame Navigation** | | Slider + keyboard | SequencePlayer | **NOT_NEEDED** | Core playback component |
| 2a | | Frame slider (0..N) | `<input type="range">` | SequencePlayer.slider | **NOT_NEEDED** | Built-in scrubber |
| 2b | | Play/pause (Space, 15 fps) | `setInterval` loop | SequencePlayer.play() | **DIRECT_MAP** | Configure `fps: 15` |
| 2c | | Arrow keys (+/-1, Shift +/-10) | `keydown` handler | SequencePlayer + KeyboardManager | **DIRECT_MAP** | Default bindings, Shift modifier configurable |
| 2d | | Home/End keys | `keydown` handler | SequencePlayer | **DIRECT_MAP** | Built-in first/last frame |
| 2e | | Frame buffer (Map cache, pre-warm 20) | JS `Map` + prefetch loop | FrameCache | **DIRECT_MAP** | Configure `prefetchAhead: 20` |
| **3** | **Key View Navigation** | | Calibrated angle buttons | SequencePlayer + PanelManager | **PANEL_CUSTOM** | |
| 3a | | Key view buttons (0/90/180/270) | 4 buttons calling `goToFrame()` | SequencePlayer.setKeyViews() | **DIRECT_MAP** | Pass frame indices from bone-rotation calibration |
| 3b | | Per-view status (done/partial/empty) | Color-coded badges | PanelManager | **PANEL_CUSTOM** | Custom status panel counting placed landmarks per view |
| 3c | | "Vue suivante" auto-advance | Button + logic to find next incomplete | PanelManager | **PANEL_CUSTOM** | Custom logic to scan views for missing landmarks |
| 3d | | Auto-jump on view completion | Event after last landmark placed | SequencePlayer + custom event | **PANEL_CUSTOM** | Listen for landmark-complete event, trigger setKeyView(next) |
| **4** | **Landmark Catalog** | | Dynamic from API per bone/region | PanelManager | **PANEL_CUSTOM** | |
| 4a | | Catalog fetch per bone_type/region | `GET /api/landmarks/catalog/{type}/{region}` | ServiceClient | **ENDPOINT_REUSE** | Existing endpoint |
| 4b | | Two types: point and zone | Conditional render logic | PanelManager | **PANEL_CUSTOM** | Custom catalog panel with type icons |
| 4c | | Generic fallback for unknown types | Default landmark list | ServiceClient | **ENDPOINT_REUSE** | Backend handles fallback |
| 4d | | Toggle point/zone via right-click | `contextmenu` handler | InteractionManager | **EXTENSION_NEEDED** | BV needs right-click context menu support on overlay items |
| **5** | **Point Landmarks** | | Click-to-place circles | OverlayEngine + InteractionManager | **OVERLAY_CUSTOM** | |
| 5a | | Click to place | `canvas.onclick` | InteractionManager.onClick | **DIRECT_MAP** | Register click handler on canvas |
| 5b | | Drag to move (6px threshold) | `mousedown/move/up` with distance check | InteractionManager.onDrag | **DIRECT_MAP** | Configure `dragThreshold: 6` |
| 5c | | Color-coded circles with labels | `ctx.arc()` + `ctx.fillText()` | OverlayEngine.addRenderFunc() | **OVERLAY_CUSTOM** | Custom render: circle + label per landmark |
| 5d | | Auto-advance to next unplaced | JS logic after placement | Custom event handler | **PANEL_CUSTOM** | On place event, update catalog selection to next empty |
| 5e | | Delete with Suppr | `keydown` Suppr handler | KeyboardManager | **DIRECT_MAP** | Bind Delete key to remove selected landmark |
| **6** | **Zone Landmarks (Rectangles)** | | Drag-to-draw + handles | OverlayEngine + InteractionManager | **OVERLAY_CUSTOM** | |
| 6a | | Draw rectangle (mousedown-drag-mouseup) | Canvas mouse events | InteractionManager | **DIRECT_MAP** | Register drag-draw mode |
| 6b | | Resize via corner handles | 4 handle hit-test + drag | InteractionManager | **OVERLAY_CUSTOM** | Custom hit-test for 4 corner handles |
| 6c | | Move by dragging center | Center hit-test + offset drag | InteractionManager | **OVERLAY_CUSTOM** | Custom hit-test for rect interior |
| 6d | | Auto contour detection (OpenCV) | Calls detect-contour endpoint | ServiceClient | **ENDPOINT_REUSE** | POST /api/landmarks/preview/{acq}/detect-contour |
| **7** | **Contour Polygon Editing** | | Vertex manipulation | OverlayEngine + InteractionManager | **OVERLAY_CUSTOM** | Most complex feature, needs dedicated interaction logic |
| 7a | | Vertices as editable points | Render small circles on polygon | OverlayEngine.addRenderFunc() | **OVERLAY_CUSTOM** | Custom polygon vertex renderer |
| 7b | | Select vertex (click, highlight red) | Hit-test on vertex positions | InteractionManager | **OVERLAY_CUSTOM** | Custom hit-test within vertex radius |
| 7c | | Drag vertex to reshape | Vertex drag + polygon update | InteractionManager | **OVERLAY_CUSTOM** | Update polygon array on drag |
| 7d | | Delete vertex (Suppr, min 3) | Keyboard + array splice | KeyboardManager | **DIRECT_MAP** | Bind to existing Delete handler with min-vertex guard |
| 7e | | Add vertex (double-click on edge) | Point-to-segment distance calc | InteractionManager | **EXTENSION_NEEDED** | BV needs double-click event support; edge insertion requires segment distance math |
| 7f | | Point-to-segment distance | Geometric calculation | Custom util | **OVERLAY_CUSTOM** | Pure math, bundle with overlay code |
| **8** | **Contour Detection (OpenCV)** | | Backend CLAHE + Otsu | ServiceClient | **ENDPOINT_REUSE** | |
| 8a | | POST detect-contour | CLAHE + Gaussian + Otsu pipeline | ServiceClient | **ENDPOINT_REUSE** | POST /api/landmarks/preview/{acq}/detect-contour |
| 8b | | Returns polygon + area + centroid | JSON response parsing | ServiceClient | **ENDPOINT_REUSE** | Parse into overlay polygon data |
| **9** | **MedSAM2 Zone Propagation** | | Frame-by-frame propagation | JobManager + OverlayEngine + TimelineEngine | Mixed | Most complex workflow |
| 9a | | Propagate contour across frames | Background job submission | JobManager | **DIRECT_MAP** | POST /api/landmarks/preview/{acq}/propagate-zone |
| 9b | | Progress tracking | Polling job status | JobManager.onProgress | **DIRECT_MAP** | Built-in progress bar |
| 9c | | Sequential frame display with contour | Frame advance + overlay update | SequencePlayer + OverlayEngine | **OVERLAY_CUSTOM** | Sync frame display with propagated contour data |
| 9d | | Drift monitoring (area stability) | Area comparison vs seed frame | TimelineEngine | **DIRECT_MAP** | Feed area ratios into timeline track |
| 9e | | Occlusion detection (area < 25%) | Threshold check on area ratio | Custom logic | **PANEL_CUSTOM** | Alert panel when area drops below threshold |
| 9f | | Auto-pause on high drift (> 50%) | Pause propagation job | JobManager + custom handler | **PANEL_CUSTOM** | Listen for drift event, call JobManager.pause() |
| 9g | | Interactive correction + resume | Edit contour then resume job | InteractionManager + JobManager | **EXTENSION_NEEDED** | BV JobManager needs pause/resume/inject-correction protocol |
| **10** | **Frame Preview Cache** | | Server-side JPEG cache | FrameCache + ServiceClient | **DIRECT_MAP** | |
| 10a | | JPEG cache in preview_cache/ | BoneStore directory | Server-side | **ENDPOINT_REUSE** | GET /api/landmarks/preview/{acq}/frame/{idx} |
| 10b | | Background prefetch (8 workers) | POST prefetch endpoint | ServiceClient | **ENDPOINT_REUSE** | POST /api/landmarks/preview/{acq}/prefetch |
| 10c | | Progress bar during prefetch | Polling prefetch status | JobManager or FrameCache | **DIRECT_MAP** | GET /api/landmarks/preview/{acq}/prefetch (status) |
| **11** | **Formula Status Panel** | | Cross-reference with bone-metrics | PanelManager + ServiceClient | **PANEL_CUSTOM** | |
| 11a | | Green/red indicators per formula | DOM list with status icons | PanelManager | **PANEL_CUSTOM** | Custom panel rendering formula checklist |
| 11b | | Fetch formula requirements | GET /api/landmarks/formula-status/{type}/{region} | ServiceClient | **ENDPOINT_REUSE** | Existing endpoint |
| **12** | **Save/Load Annotations** | | JSON in BoneStore | ServiceClient | **ENDPOINT_REUSE** | |
| 12a | | Save annotations | POST /api/landmarks/{acq} | ServiceClient | **ENDPOINT_REUSE** | Existing endpoint |
| 12b | | Load annotations | GET /api/landmarks/{acq} | ServiceClient | **ENDPOINT_REUSE** | Existing endpoint |
| 12c | | Save button in UI | Toolbar button | PanelManager | **PANEL_CUSTOM** | Toolbar with save/load actions + Ctrl+S binding |
| **13** | **Ellipse Propagation** | | scipy ellipse fit, 4 views to all | JobManager + ServiceClient | **ENDPOINT_REUSE** | |
| 13a | | Trigger propagation | POST /api/landmarks/{acq}/propagate | ServiceClient | **ENDPOINT_REUSE** | Existing endpoint |
| 13b | | Progress tracking | Job polling | JobManager | **DIRECT_MAP** | Built-in progress |
| **14** | **Keyboard Shortcuts** | | Global keydown handlers | KeyboardManager | **DIRECT_MAP** | |
| 14a | | Space: play/pause (or stop propagation) | Conditional on state | KeyboardManager | **DIRECT_MAP** | Register with mode-aware callback |
| 14b | | Tab: next landmark | Cycle landmark selection | KeyboardManager | **DIRECT_MAP** | Bind Tab to catalog.selectNext() |
| 14c | | Suppr: delete selected | Context-dependent delete | KeyboardManager | **DIRECT_MAP** | Already handled (5e, 7d) |
| 14d | | Ctrl+S: save | Trigger save action | KeyboardManager | **DIRECT_MAP** | Bind to ServiceClient.save() |
| 14e | | P: propagate | Trigger propagation | KeyboardManager | **DIRECT_MAP** | Bind to propagation action |
| 14f | | Escape: cancel / deselect | Reset active tool state | KeyboardManager | **DIRECT_MAP** | Bind to tool.cancel() |
| 14g | | Arrows: frame navigation | Frame step | KeyboardManager + SequencePlayer | **DIRECT_MAP** | Already handled (2c) |

---

## Summary by Status

| Status | Count | Percentage |
|--------|-------|------------|
| **NOT_NEEDED** | 8 | 17% |
| **DIRECT_MAP** | 18 | 38% |
| **ENDPOINT_REUSE** | 10 | 21% |
| **PANEL_CUSTOM** | 11 | 23% |
| **OVERLAY_CUSTOM** | 9 | 19% |
| **EXTENSION_NEEDED** | 3 | 6% |

> Note: Some sub-features have multiple statuses (e.g., OVERLAY_CUSTOM + ENDPOINT_REUSE). Percentages are based on 47 total sub-features and may exceed 100% due to overlap.

---

## Implementation Priority

### Phase 1 - Core Viewing (zero custom code)

Features that work out-of-the-box with BV core configuration:

- Acquisition browser (1) -- AcquisitionProvider
- Frame navigation + slider (2) -- SequencePlayer
- Frame cache + prefetch (10) -- FrameCache + ServiceClient
- Basic keyboard shortcuts (14) -- KeyboardManager

**Effort**: Plugin config only. No custom rendering.

### Phase 2 - Point Landmarks

Requires first custom overlay and interaction code:

- Landmark catalog panel (4a-4c) -- PANEL_CUSTOM
- Point placement + drag + delete (5) -- OVERLAY_CUSTOM + DIRECT_MAP
- Save/load annotations (12) -- ENDPOINT_REUSE + PANEL_CUSTOM
- Key view navigation (3) -- PANEL_CUSTOM + DIRECT_MAP

**Effort**: ~1 custom overlay render function, ~2 custom panels, ServiceClient wiring.

### Phase 3 - Zone Landmarks + Contour Editing

Most complex interaction layer:

- Rectangle draw + resize + move (6) -- OVERLAY_CUSTOM
- Contour polygon editing (7) -- OVERLAY_CUSTOM (heaviest)
- Contour detection call (8) -- ENDPOINT_REUSE
- Formula status panel (11) -- PANEL_CUSTOM

**Effort**: ~2 overlay render functions, polygon vertex interaction system, 1 panel.

### Phase 4 - Propagation Workflows

Background job management:

- MedSAM2 zone propagation (9) -- JobManager + OVERLAY_CUSTOM + EXTENSION_NEEDED
- Ellipse propagation (13) -- ENDPOINT_REUSE + JobManager
- Drift monitoring + auto-pause (9d-9g) -- TimelineEngine + PANEL_CUSTOM

**Effort**: JobManager integration, drift timeline, correction-resume protocol (needs BV extension).

---

## BV Extension Requests

Three capabilities need to be added to BV core:

### 1. Right-click Context Menu on Overlay Items (Feature 4d)

**What**: InteractionManager should emit a `contextmenu` event with the overlay item under cursor, allowing plugins to show a context menu (e.g., toggle point/zone type).

**Workaround**: Use a toolbar toggle button instead of right-click. Acceptable but less ergonomic.

### 2. Double-click on Canvas (Feature 7e)

**What**: InteractionManager should emit a `dblclick` event with canvas coordinates, so plugins can implement "add vertex on edge" for polygon editing.

**Workaround**: Use a dedicated "Add Vertex" mode button. Functional but slower workflow.

### 3. JobManager Pause/Resume with Correction Injection (Feature 9g)

**What**: JobManager needs a protocol to pause a running background job, allow the user to edit intermediate results (contour correction), then resume the job from the corrected state.

**Workaround**: Stop the job entirely, manually edit, restart from the corrected frame. Loses progress context.

---

## Backend Endpoints Referenced

All existing endpoints that the BV plugin will call via ServiceClient:

| Endpoint | Method | Feature | Notes |
|----------|--------|---------|-------|
| `/api/landmarks/acquisitions` | GET | 1 | Acquisition catalog |
| `/api/landmarks/catalog/{bone_type}/{region}` | GET | 4 | Landmark definitions |
| `/api/landmarks/{acq}` | GET | 12 | Load saved annotations |
| `/api/landmarks/{acq}` | POST | 12 | Save annotations |
| `/api/landmarks/{acq}/propagate` | POST | 13 | Ellipse propagation |
| `/api/landmarks/preview/{acq}/frame/{idx}` | GET | 10 | Frame image |
| `/api/landmarks/preview/{acq}/prefetch` | POST/GET | 10 | Prefetch frames |
| `/api/landmarks/preview/{acq}/detect-contour` | POST | 8 | OpenCV contour detection |
| `/api/landmarks/preview/{acq}/propagate-zone` | POST | 9 | MedSAM2 propagation |
| `/api/landmarks/formula-status/{bone_type}/{region}` | GET | 11 | Formula requirements |

No new backend endpoints are required. All interaction is through existing APIs.

---

## Risk Assessment

| Risk | Impact | Mitigation |
|------|--------|------------|
| Contour polygon editing complexity | High -- most interaction-heavy feature, 6 sub-features | Isolate in dedicated overlay module; consider reusing an existing polygon editor lib |
| MedSAM2 correction-resume protocol | Medium -- needs BV core extension | Implement stop-edit-restart as interim; file BV extension request early |
| Right-click not available in BV | Low -- only affects type toggle UX | Use toolbar button as equivalent |
| Overlay render performance with many vertices | Medium -- dense contours (15-40 points) on every frame | Use dirty-flag rendering; only redraw on change |
| Frame cache memory on long sequences | Low -- FrameCache handles eviction | Configure max cache size in BV plugin config |
