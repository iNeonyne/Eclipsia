# PERF-04 TouchLayer draws (Studio Production) — 2026-12-28

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Maker proof only; independent QC owed. Ch1 NOT ready, Gate 1A 0/2.
Budget: draws ≤120 design / >150 review / >300 ship-block incl.
shadow/UI. Device/FPS/touch-feel NOT RUN (llvmpipe counts only).

## Diagnosis
TouchLayer = MobileTouchCluster (scenes/ui/mobile_hud.gd), 24 of
UI 38 at plaza: joystick disc/ring/knob (3) + 7 visible buttons
× plate/ring/label (21); interact already hidden until available.
Legacy TouchControls (not instanced in main) cost 36 if used:
joystick 4 + 8 × plate/ring/label-outline/label.

## Changes (allowed files only)
- `scripts/ui/mobile_touch_cluster.gd` `_draw` only: merged
  triangle batches via `canvas_item_add_triangle_array`. Idle =
  **2 draws**: all geometry (plates, rings, cooldown sweep,
  joystick ghost) as one vertex-coloured batch with 1.25u
  alpha-feather rims replacing draw_circle/arc AA; all labels as
  glyph quads from the font atlas (TextServer) in one batch.
  +1 joystick batch only while stick held, +1 lock-slash batch
  only while a locked button shows, +1 per non-ASCII label
  (draw_string fallback, no partial quads). Static button/label
  batches cached behind a layout/state signature, so joystick
  drags never rebuild buttons. Disabled cluster now draws 0.
  Sizes/positions/hit areas (≥48dp floor, FORM 56dp nominal),
  joystick, form/interact/dash/attack routing and hidden-cluster
  `_input` gating untouched.
- `scripts/touch_controls.gd` `_draw` only: same batching
  (36→2 draws if ever instanced), font-outline second pass
  removed; plate darkened (translucent colour → dark plate +
  coloured ring) so white labels keep contrast without outline.
  MIN_TARGET_DP/layout/routing untouched.

## Proof (tools/perf_worst_view.gd, Xvfb/llvmpipe, 1280×720)
Before (my baseline, = perf03): plaza **183 = shadow 36 + UI 38
+ main 109**; spawn 177, alba_door 170, ford 114.
After (2 runs identical): plaza **162 = shadow 37 + UI 16 +
main 109**; spawn 152, alba_door 170, ford 114 (cluster not
drawn at those spots in either run). UI −22 is exactly this
lane (TouchLayer 24→2, CompactHud 14 unchanged); shadow +1 /
spawn extra −3 is concurrent-lane drift, not this lane —
frozen rerun owed. UI prims 1558→3014 (feathered rims; trivial
vs 159.6k total). Verdict: **FAIL vs ≤120 design and >150
review; PASS vs 300 ship-block.** Remaining owners: main 109,
shadow 37, CompactHud 14, TouchLayer 2.
Visual: internal captures (cluster with interact/cooldown/
locked-slash, legacy cluster) inspected — plates/rings/labels/
sweep/slash/ghost all render, labels readable, no outline.
Tests: lane6+touch subset (test_slice_ui_lane6, ui_front_end,
ui_kit, hud, portrait_overlay, ch1_code_qa) **43 tests, 366
asserts, 0 failing, EXIT 0**. Full Autowork NOT RUN.

CHANGELOG: 2026-12-28 · PERF-04 · TouchLayer draws · plaza UI
38→16 (TouchLayer 24→2), total 183→162 combined llvmpipe probe
· proof perf_worst_view before/after + captures + subset above
· rollback: revert `_draw` sections of the two files (pre-edit
copies were in /tmp/perf04-before/, ephemeral — use VCS/diff).

QC owed: independent QC (maker ≠ QC), frozen-tree rerun, full
Autowork, Neonyne look/readability verdict (feathered rims,
legacy dark plate), device FPS/touch/readability NOT RUN.
