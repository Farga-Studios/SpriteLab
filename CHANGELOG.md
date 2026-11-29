# Changelog

## 0.7.0 · Aprobada para publicación / Approved for release

- ES · Cambio de tema e idioma en caliente con el proyecto abierto. El inspector agrupa alineación, edición múltiple y guías. Comparte Design System 1.0 y la identidad oficial de Farga Studios. El actualizador sigue en 0.3.0.
- EN · Switch theme and language with the project open. The inspector groups alignment, batch editing and guides. Uses Design System 1.0 and official Farga Studios branding. The updater remains at 0.3.0.

- ES · Aceptación de Windows completada desde 0.6.11, incluida la restauración y la conservación de preferencias.
- EN · Windows acceptance completed from 0.6.11, including rollback and preference retention.

## 0.6.8 — Update foundation
- Authenticated manifest and bounded checksum-verified installer download; startup and manual check.
- Pending pinned public key, distribution setup, automatic installation/restart and rollback acceptance.

## 0.6.7 — User documentation and Windows distribution
- Spanish and English user guides.
- Per-user Inno Setup installer with optional desktop shortcut, existing icon and bilingual wizard.
- Private CI artifact includes installer and portable ZIP with checksums. No public release.

## 0.6.5 — SL7 polish acceptance candidate
- Keyboard shortcut reference, import/export/validation shortcuts, visible keyboard focus and dialog default actions.
- Localized tooltip and automation names, updated About text; preserve original logo.
- Delivery 5 candidate pending CI, Windows UI/translation audit and performance checks.

## 0.6.3 — Localized diagnostics and reports
- Extend English translations to diagnostic messages, reports and remaining reviewed editor/processing messages.
- Preserve diagnostic codes, user content and export schema. Add language regression tests.

## 0.6.2 — Preview and translation refinement
- Reuse checkerboard drawing and upload preview RGBA directly to bitmap rather than PNG round-trip.
- Extend English catalog across timeline, validation, grid and dialogs; translate common dynamic status messages.
- Remaining diagnostics, accessibility and visual acceptance pending.

## 0.6.1 — SL7 visual foundation (delivery 5, first increment)
- Shared caption and dialog shell with hover/pressed close states, consistent dark palette and Escape dismissal.
- Initial Spanish/English resource catalog and persistent language preference, applied on restart.
- Remaining translation coverage, visual QA, performance and accessibility work follow before 0.6.5. Existing logo retained pending review.

## 0.6.0 — SL6 acceptance candidate
- SHA-256 manifest and verification before publication; explicit verification command.
- Incomplete-export markers and non-destructive recovery of abandoned staging directories.
- Profile and animation validation, PNG option isolation; regression tests and acceptance checklist.

## 0.5.9 — Export profiles, batch and animated GIF
- Save/load/delete named local export profiles; select active sheet or batch of eligible sheets.
- Corrected raster preview and animated RGBA preview; GIF89a native encoding, scale/speed/background/repetition and clip/direction selection.
- Staged batch publication, cancellation dialog, bounded GIF work and duration. CI and manual verification pending.

## 0.5.5 — Export foundation (delivery 2)
- Export selected frame, all individual frames, corrected sheet, or sheet with animations and JSON.
- Bake offsets per fixed-size cell, count visible clipped pixels; anchors exported in corrected local coordinates.
- Preserve animation occurrence order, direction and duration. New output directory, staged writes, no source overwrite.
- Regression tests; profiles, preview, batch and extended recovery follow in delivery 3.

## 0.5.0 — SL5 acceptance candidate
- Preserve exact RGBA on derived PNG encoding, independent of platform bitmap premultiplication.
- Encode in background with cancellation, bounded progress callbacks, reset stale preview, context-sensitive input controls.
- Regression tests for PNG bytes, alpha endpoints, progress and mid-job cancellation.
- Acceptance remains pending CI and manual checks.

## 0.4.6 — Native processing workflow (0.4.4–0.4.6)
- Original/result previews with cell, row, whole-sheet and custom range scopes; four native operations.
- Background processing, progress, cancellation, error reporting, stale-result invalidation.
- Import processed PNG as independent new resource with preserved grid; source untouched. No automatic transfer of clips, offsets or anchors.
- SL5 acceptance pending CI and manual tests.

## 0.4.3 — Native image processing foundation
- Replace optional Python integration with dependency-free C# RGBA processing.
- Pure per-cell transparent RGB cleanup, alpha threshold and horizontal/vertical mirroring, with validation, cancellation and progress contracts.
- Remove Python configuration UI, implementation and tests; existing projects remain unchanged. Old local preferences are left untouched.
- Add core regression tests. Processing UI and derived resource import follow in 0.4.4–0.4.6.

## 0.4.2 — Optional Python configuration
- Tools > Configure Python: choose executable, verify Python 3, save per-user settings independently of projects.
- Cancel and timeout support; missing interpreter does not block core editor.
- Settings round-trip and missing executable tests. Actual Pipeline CLI integration pending contract verification.

## 0.4.1 — Integrated title bar and optional adapter foundation
- Main window caption integrated with menu, icon and dark palette, native resize border retained; minimize, maximize/restore, close, drag and double-click.
- Initial optional Python probe isolated in Infrastructure. No pipeline command assumed or invoked; contract verification pending.
- SL4 0.4.0 CI green reported by user; manual acceptance pending. New CI and visual checks pending.

## 0.4.0 — SL4 acceptance candidate
- Harden initialization-time editor events, drag cancellation and timeline bounds checks.
- Reset batch selection at sheet/grid boundaries and synchronize initial guide settings.
- Show actual offset in frame inspector; improve preview margins and dedicated history/replacement icons.
- Consolidated acceptance checklist and roadmap. Manual and CI gates remain open.

## 0.3.8 — Frame replacement and edit history (0.3.7–0.3.8)
- Replace individual animation occurrences with another cell from the same sheet; preserve position and timing, original PNG unchanged.
- Bounded 64-step undo/redo for offsets, anchor changes, batch alignment and animation edits; new edits invalidate redo.
- History is session-only and scoped to the current sheet/grid; reset on resource switch, grid changes or project opening. Saving retains history until a boundary.
- Core tests and guided acceptance; CI pending.

## 0.3.6 — Anchors, magnetic snapping and batch editing (0.3.4–0.3.6)
- Persistent per-cell anchors with numeric coordinates and center/bottom presets; schema 7 when anchors exist.
- Drag snapping to enabled guides within 3 source pixels; automatic alignment from raw visible bounds or anchor.
- Explicit cell ranges, current row/direction selection, atomic absolute/relative offsets and anchor edits.
- Core regression tests and manual instructions; CI pending.

## 0.3.3 — SL4 editor foundations, offsets and guides
- Sparse per-cell offset metadata in schema 6, legacy schema 1–5 readable; original source PNG unchanged.
- Numeric X/Y and drag editing in frame preview, corrected playback and onion previews.
- Cell outline, center, ground and custom guide overlays; independent of source pixels.
- Automated core tests and guided manual checks. CI and Windows acceptance pending.

## 0.3.0.3 — Visual consistency
- Shared tool-window palette matching the main workspace, with bordered grid assistant panels and readable detail text.
- Refined original vector icons with consistent 24-unit coordinates, rounded strokes and fixed visual proportions; retain tooltips and accessibility names.
- 0.3.0.2 manual acceptance: 16/16 passed, CI not confirmed. New CI and visual retest pending.

## 0.3.0.2 — Toolbar and playback usability
- Shared vector toolbar icons and tooltips, including accessibility names and dynamic play/pause.
- Millisecond timeline seeking with variable durations, repeated occurrences and playback synchronization.
- Resizable two-panel grid suggestion dialog with independent preview zoom.
- 0.3.0.1 manual checks all passed per user; new CI and targeted usability retest pending.

## 0.3.0.1 — Assisted grid and acceptance fixtures
- Rank exact grid divisors using alpha projections, preview candidates, apply only with confirmation and existing clip protection.
- 0.3.0 CI green, 6/29 manual checks passed; new CI and remaining checks pending.

## 0.3.0 — SL3 acceptance candidate
- Compact diagnostic toolbar and increase default panel height; clear incomplete results on validation failure.
- Reject validation grids above 65,536 cells before pixel extraction to bound per-cell analysis memory; viewer remains unchanged.
- Add cross-detector/report regression and grid-limit tests. 0.2.7.1 CI green confirmed by user; 0.3.0 CI and manual acceptance pending.

## 0.2.7.1 — Diagnostic filter compilation fix
- Remove invalid escaped quotes from interpolation introduced in 0.2.6; calculate filtered count separately. Retain report export from 0.2.7. CI pending.

## 0.2.7 — Validation reports
- Export an unfiltered active-sheet diagnostic snapshot as JSON or UTF-8 text, including metadata, global totals, one-based cell references and explicit omitted count.
- Export invalidated with diagnostics, no project edits; protect the project manifest from report overwrite. Three Core tests. CI and GUI acceptance pending.

## 0.2.6 — Visual diagnostic filters
- Filter diagnostics by category and display optional color-coded cell markers on the sheet, with combined categories and a legend.
- Preserve navigation and full summary; markers cover retained findings only, and truncation notice remains visible. Three Core tests; CI and GUI checks pending.

## 0.2.5 — Animation consistency diagnostics
- Review transparent occurrences, similar direction labels, unspecified directions in multi-track clips and defensive reference/timing checks.
- Preserve free labels, unequal track lengths and deliberate repeated frames. Shared bounded diagnostic list. Five Core tests; CI and manual verification pending.

## 0.2.4 — Visible bounds and alignment review
- Measure cell-local nontransparent bounding boxes and show dimensions/margins in the frame inspector after validation.
- Compare consecutive nonempty occurrences within each direction: advisory center/base shift (20% of cell axis, minimum 2 px) and visible size change (30%, minimum 2 px).
- Share the bounded diagnostics list, retain complete counts and invalidate results when project changes. Four Core tests. CI and manual verification pending.

## 0.2.3 — Exact duplicate cells
- Compare nonempty cells using normalized transparent RGBA, hash lookup and exact collision verification. Reference the first matching cell in sheet order.
- Report duplicates separately from edge warnings; clean count excludes cells with any warning. Empty cells and repeated animation occurrences are not duplicate findings.
- Four additional Core tests. CI and manual verification pending.

## 0.2.2 — SL3 alpha and border diagnostics
- Report exact touched cell edges and complete sheet counts even when the finding list is capped.
- Distinguish possible clipping from confirmed errors; transparent cells remain review warnings.
- Improve diagnostics summary and default panel height. Four additional Core tests. CI and manual validation pending.

## 0.2.1.9 — Final SL2 usability review
- Named project save dialog with automatic child folder creation; safe confirmed overwrite of valid existing SpriteLab projects with revision protection and manifest backup. Non-project occupied directories remain protected.
- Rename project metadata without moving folder; timeline heading, per-frame number/time, Spanish inspector and implicit direction labels.
- Destination validation tests; CI and targeted acceptance pending.

## 0.2.1.8 — SL2 regression candidate
- Synchronize action availability with sheet/clip state; keep existing clip when applying identical grid dimensions.
- Show selected occurrence duration in timeline, wrap resource controls and trim long status/project labels.
- Reuse RGBA conversion for both onion neighbors and disclose tint fallback in UI.
- Record previous manual feedback and targeted retest checklist. No new SL3 work. CI and Windows retest pending.

## 0.2.1.7 — Onion skin and save feedback
- Optional red/green alpha-preserving onion overlays, numerical opacity.
- Save As to a new empty folder with independent project identity; never silently overwrite another project. Same folder uses normal revision protection.
- Persistent save status and error indicator. Two infrastructure tests. CI and manual validation pending.

## 0.2.1.6 — Visual timeline editing
- Drag visible occurrences to reorder; move left/right, duplicate, remove and insert by sheet cell number.
- Preserve exact occurrence timing through moves and duplicates; new occurrences use automatic timing.
- Protect last occurrence, disable edits during playback, retain textual sequence editor. Four Core tests. CI and GUI acceptance pending.

## 0.2.1.5 — SL2 workspace organization
- Split inspector into sheet, preview and frame tabs; automatically reveal sheet configuration on import and preview on clip selection.
- Move track selection, direction operations and timing fields into animation timeline; wrap controls and allow vertical scrolling.
- Increase default timeline height. Keep bounded splitters and reset layout. CI and visual retest pending.

## 0.2.1.4 — SL2 manual feedback fixes
- Keep active animation when selecting a cell in its sequence; explicitly deselect clip when inspecting another cell. Add deselect button.
- Unify new sheet import with sheet switching; restore invalid grid inputs and provide explicit reset.
- Restore selected clip/direction after resource rename.
- Bound panel sizes, clip overflowing content, add reset layout command.
- Three selection regression tests. CI and manual retest required.

## 0.2.1.3 — SL2 acceptance candidate
- Add historical schema 1–4 migration integration tests, source/backup checks and future-schema write protection.
- Move elapsed-time accumulator to testable Core; distinguish pause on last frame from natural completion and retain elapsed time from last timer tick across pause.
- Document manual acceptance gate; CI and Windows checks pending. No new SL3 features.

## 0.2.1.2 — SL2 usability and timing consolidation
- Core tracks retain FPS and per-occurrence timing; schema 5 mapping preserves them.
- Editable ordered cell sequences with repeat support, keyboard playback/navigation, integer preview zoom and middle-button pan.
- Three regression tests added; UI/CI acceptance still pending. SL3 remains frozen.

## 0.2.1.1 — SL2 architecture consolidation
- Schema 5 stores frame IDs and ordered ID references rather than cell-index tracks; validates against the Core project model.
- Schemas 1–4 remain readable; saving explicitly upgrades to schema 5. Stable IDs are derived from immutable sheet/cell identity. Viewer remains a grid adapter; editing arbitrary source rectangles and occurrence timing in Core are not yet implemented.
- Freeze further SL3 features until SL2 acceptance. CI and manual testing pending.

## 0.2.1 — 2026-11-26 (SL3 initial)
- Add local RGBA scan for transparent cells and nonzero alpha at cell edges.
- Navigable warning list, bounded results, cancellation and invalidation on sheet/grid change.
- Findings are heuristic warnings, not artistic approval. No schema change. CI and GUI validation pending.

## 0.2.0 — 2026-11-26 (SL2 candidate)
- Timeline displays actual ordered clip occurrences, including repeated cells, and supports direct occurrence selection.
- Monotonic accumulated preview clock with cycle skipping and variable durations; UI tick resolution remains approximate.
- Guard navigation during busy operations. Schema 4 unchanged.
- SL2 acceptance not yet confirmed: CI, manual flow and full domain Frame-ID migration remain outstanding.

## 0.1.6 — 2026-11-26
- Add previous/next pose overlays with adjustable opacity in the frame inspector, available when playback is paused or stopped.
- Respect direction sequence and loop setting at boundaries; keep overlays out of live playback and persistent metadata.
- Enlarge frame preview to 160 DIP. Add neighbor lookup tests; CI and GUI checks pending.

## 0.1.5 — 2026-11-26
- Add per-track FPS (1–60) and optional per-occurrence preview duration (1–60000 ms), persisted in schema 4.
- Update timer interval per occurrence and allow blank duration to restore FPS default. Older schemas remain readable; older applications cannot open schema 4.
- Add timing validation and regression tests. No gameplay timing semantics. CI and manual verification pending.

## 0.1.4 — 2026-11-26
- Add fixed 8 FPS playback of the selected direction, pause, stop, loop and occurrence navigation.
- Synchronize the frame inspector and sheet highlight with playback; pause before workspace operations.
- Add Core cursor regression tests. No project schema change; variable timing and dedicated clip timeline pending.
- CI and manual verification pending.

## 0.1.3 — 2026-11-25
- Add multiple named direction tracks to sheet-bound clips, assign or replace a track from the selected row, select and remove tracks.
- Read schemas 1 and 2; write schema 3. Existing clips without tracks retain their sequence as the default none track until explicitly assigned.
- Preserve clip IDs and PNGs; keep transitional cell-index representation. Playback and full Core frame-ID mapping remain pending. CI and manual validation pending.

## 0.1.2 — 2026-11-25
- Create named clips from selected grid rows, select and remove clips.
- Save clips in schema 2; read existing schema 1 projects. Older versions cannot open schema 2 files.
- Block resource removal and grid changes while referenced by clips.
- Transitional sheet/cell references, not full Core Frame-ID tracks; playback and directions pending. CI and GUI verification pending; previous icon build not independently confirmed.

## 0.1.1 — 2026-11-25
- Add owner-selected blue pixel S icon with golden selection cell to the Windows executable and Avalonia window.
- Embed a compact 64px rendition derived from the supplied artwork; full-resolution branding assets are distributed separately.
- Update portable artifact naming. Owner reported green CI for 0.1.0; new build verification pending.

## 0.1.0 — 2026-11-25 (candidate)
- Add clickable cell thumbnails following the active selection, and rename/remove resource actions without deleting source files.
- Add self-contained Windows x64 portable build, executable smoke check, ZIP and checksum in private CI.
- Owner reported green CI for 0.0.9. Candidate build and manual validation pending.

## 0.0.9 — 2026-11-25
- Fix ambiguous Core/Avalonia PixelRect in frame preview and rename the resource list to avoid hiding StyledElement.Resources. Owner reported green CI.
- Center the sheet, add integer fit and Ctrl+wheel zoom, and show selected frame preview.
- Replace duplicate resource label with count, add save/open shortcuts and three-choice unsaved dialog.
- Preserve four-component assembly versions where applicable.
- Add four infrastructure tests covering round-trip, backup/conflict, source integrity and PNG header rejection.
- Owner manually demonstrated PNG viewing, grid selection, zoom and project reopen on Windows in previous build. New changes pending CI and GUI checks.

## 0.0.8.1 — 2026-11-25
- Allow later .NET 10 SDK feature bands, including 10.0.404, without selecting .NET 11.
- Update all three Avalonia packages to 11.3.18 to resolve the patched Tmds.DBus.Protocol dependency (GHSA-xrw6-gwf8-vvr9).
- Enable direct and transitive NuGet auditing in CI and fail restore on high or critical vulnerability warnings. CI verification pending.

## 0.0.8 — 2026-11-25
- Add initial local project storage backend: schema-versioned JSON, multiple source entries, immutable PNG copies and SHA-256 checks.
- Add cooperative writer lock, revision conflict detection, temporary manifest and backup replacement.
- Connect project open/save, multi-sheet selection, per-sheet grid settings and unsaved-change confirmation to the existing storage backend.
- Preserve the UUID source naming scheme and cooperative writer lock. Full domain serialization, recovery workflow and infrastructure tests remain pending. CI verification pending.

## 0.0.7 — 2026-11-25
- Fix CS0104 in sheet hit testing by explicitly using the Core PixelPoint type; replace a single-item count assertion with Assert.Single (xUnit2013). Rebuild pending.
- Add configurable rectangular grid, optional grid overlay and mouse cell selection.
- Show cell coordinates and navigate previous/next cells; no animation playback or metadata editing yet.
- Add compact Core grid hit testing and seven regression cases.
- Require exact grid divisibility; preserve prior grid on invalid input. CI and manual verification pending.

## 0.0.6 — 2026-11-25
- Add read-only PNG import with bounded input and header validation.
- Add temporary single-sheet preview, checkerboard and integer zoom 100–800%.
- Show filename, resolution and import errors; preserve previous preview on failed decode.
- No project persistence or grid selection yet. Owner reported green CI; manual verification pending.

## 0.0.5 — 2026-11-25
- Add xUnit regression coverage for Core geometry, grid extraction, anchors, references and immutable session snapshots.
- Run unit tests in Windows CI before the non-interactive smoke check.
- No application features or runtime dependencies changed. Owner reported green CI.

## 0.0.4 — 2026-11-25
- Add immutable project, asset, frame, clip, track and marker model.
- Add integer geometry, anchor positioning and rectangular grid splitting.
- Add structural reference checks and single-writer revisioned project snapshots.
- Document model boundaries; no file persistence, UI integration or unit tests yet.
- Owner reported green CI before starting 0.0.5.

## 0.0.3 — 2026-11-25
- Add the initial dark Avalonia desktop window in Spanish.
- Add resizable explorer, viewer, inspector, timeline and diagnostics panels.
- Add Exit, About and assembly-derived version display.
- Disable unimplemented commands; no sprite import or editing yet.
- Make CI smoke check non-interactive. Owner reported green CI; manual GUI verification pending.

## 0.0.2 — 2026-11-25
- Establish the three-project .NET 10 solution and reference graph.
- Configure a provisional pinned Avalonia baseline.
- Add Windows CI for restore, Release build and console smoke check.
- Document build instructions. Owner reported green CI before starting 0.0.3.

## 0.0.1 — 2026-11-25
- Record eight proposed architecture decisions and the implementation roadmap.
- Establish the independent desktop-tool scope.
- No application code or build verification yet.

### 0.6.8 organization integration follow-up
- Explicit installer handoff after pending project confirmation; installed/portable distinction and parent-process wait.
- No automatic rollback or signed release published.
