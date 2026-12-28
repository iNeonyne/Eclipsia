# Integrator lane — main_3d corrupt-save escalation (2026-12-28)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Chapter 1 not ready. No device/touch/visual claim.

## Verdicts
- (1) Corrupt/recovered summary preserved: **PASS (code+tests).**
  `_slot_summaries()` collapsed any `saved_at_unix<=0` summary to `{}`,
  discarding lane6's `status`+`errors`. Now `_presentable_summary()`
  collapses only truly-empty (status `empty`/absent and stamp ≤0);
  corrupt/recovered/occupied pass verbatim at any stamp.
- (2) Load refusal: **PASS (code+tests).** `_on_front_load` set state
  from `load_slot` unchecked (default state = silent new game) and
  claimed the slot before loading. Now `ok=false` returns early: no
  state swap, no `current_slot` claim, no `_start_game()`; records
  `last_load_refusal {slot, source, errors}` and surfaces damage via
  `front_end.set_slot_summaries(_slot_summaries())` + `show_title()`
  (lane6 title warning renders it). `ok=true` (incl. recovered-from-
  backup) path unchanged.
- (3) Title gating end-to-end: **PASS (data path + boot smoke) /
  device NOT RUN.** Test drives Main3D→`slot_provider`→FrontEndFlow
  (corrupt labelled Damaged, Continue/`most_recent_slot` skips it);
  headless main boot `--quit-after 90` exit 0, 0 error lines (title
  in-tree). Input-consumption gating remains lane6's PASS; no new
  input assertion claimed.

## Diff (allowed only)
`scripts/main_3d.gd`: +3 vars (test seams `slot_summary_override`,
`load_slot_override` mirroring existing `slot_summaries_override`;
`last_load_refusal`), `_presentable_summary()`, refusal branch.
New `tests/gdscript/test_integrator_main_lane.gd` (2 tests, seams
only, never real slots). No ui/*, save_game, world, combat, scene,
canon/quest, save-format change.

## Proof (batch subset, verdicts)
integrator_main 2/17, slice_ui_lane6 5/28, save_game 14/78,
ui_front_end 5/24 — **26 tests, 147 asserts, 0 failing, exit 0.**
Full Autowork: NOT RUN (subset only, per ticket).

CHANGELOG: 2026-12-28 · integrator-main (lane6 escalation) ·
main_3d slot summaries + front load · before: corrupt summary
discarded as Empty, ok=false load silently started default game →
after: status+errors preserved, damaged load refused + title warning
· proof subset PASS, full/device NOT RUN · rollback below.

Rollback: revert the main_3d.gd diff (3 hunks above); delete
test_integrator_main_lane.gd. No data migration to undo.

## Escalation / QC owed
- **FrontEndFlow lane (ui/*, forbidden here):** recovered/occupied
  with `saved_at_unix=0` (legacy unstamped save) now reach the UI
  with status intact, but `is_occupied`/`slot_summary_text` still
  label it Empty and disable load. Data honesty done; label/load
  decision is FE-owned — do not fabricate a stamp in main.
- Independent code QC (maker ≠ QC): re-run subset + full Autowork
  on frozen tree; success-load start path not re-proven by my test
  (`_apply_loaded_state` derefs player; covered by existing
  main-integration new-game test, outside this subset).
- Device touch, Neonyne visual verdict: NOT RUN.
