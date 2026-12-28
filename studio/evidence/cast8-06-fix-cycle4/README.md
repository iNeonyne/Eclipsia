# CAST8-06 fix cycle4 — telegraph/blob band order (maker)

Date: 2026-12-28. Maker lane only; **independent QC recheck owed**
(maker does not self-QC). Fixes the narrow FAIL in
`studio/evidence/qc-cycle4-sort-lazy/README.md`. No git
add/commit/push, no `workflows/` edits, no asset edits.
Capture/device/playtest/listening/look: **NOT RUN**.

## Band swap (121 §6 over 01 §12.4 proposal)

- `game/scripts/hd2d/env_fit.gd`: `PRIORITY_BLOB=-10`,
  `PRIORITY_TELEGRAPH=-5` (was -5/-10). Fill/rim at
  `PRIORITY_TELEGRAPH+1=-4` stays under body 0; blob now draws
  first, telegraph after it, so a cast shadow blob can no longer
  darken/hide the telegraph at the feet (121 §6 must-never-hide).
  All runtime consumers read the constants (Elyra/NPC/enemy blobs,
  arena decal, main-path marker — grep re-verified, no literals).
- **Stale doc flag (not edited, wave owns `workflows/`):**
  `workflows/01-godot-3d-isometric.md` §12.4 table still lists
  telegraph -10 / blob -5 and needs amending to blob -10 /
  telegraph -5 (fill/rim -4) to match code + 121 §6.
- Stale code comments updated: `env_fit.gd` band comment,
  `telegraph_decal.gd` _build comment, `telegraph_marker_3d.gd`
  _init comment, plus `elyra_hd2d_controller.gd` blob comment
  ("after telegraph fill (-10)" → blob -10 before telegraph).
- Test asserts flipped: `test_cast8_06_sorting.gd` decal +
  marker order asserts now `blob < telegraph fill/rim < body`.
  Also flipped the identical stale order assert in
  `test_hd2d_envfit_lane.gd` (`test_sorting_bands_contract`,
  "-5 band" label → "-10 band") — it asserted the old order and
  would fail on the swap; flagged here as beyond the named file.

## D5 fill colour (clear, fixed)

D5 is unambiguous, so the purple fill was fixed, not left:
`workflows/BOUNDARIES.md:21` "red = danger/hostile telegraphs…
**Telegraphs are RED** (shape+colour, never purple fill)";
`workflows/15-vfx.md` §2/§7.3 same (purple stays on enemy body,
never the marker). `telegraph_marker_3d.gd`:
`COL_FILL` corruption purple (0.45,0.15,0.85,0.38) →
danger red (0.85,0.10,0.20,0.38), matching `combat_vfx.gd`
`COL_DANGER_FILL`; `COL_EDGE` near-white violet →
(1.0,0.30,0.32,0.95) matching `COL_DANGER_RIM`. Alphas and the
white-gold player-aim variant unchanged. Added a sorting-test
assert that marker fill/rim are red-dominant (r > b).
Look/readability of the new red on device: NOT RUN, user verdict.

## Tests (isolated `--aw-dir` copies, removed after)

- `test_cast8_06_sorting.gd` isolated: **4 tests, 28 passing
  asserts, 0 failing, exit 0** (incl. HP-bar test, which QC
  could not instantiate in the then-current tree).
- Targeted telegraph/envfit isolated
  (`test_combat01_telegraph.gd` + `test_combat_telegraph_vfx.gd`
  + `test_hd2d_envfit_lane.gd`): **38 tests, 2411 passing
  asserts, 0 failing, exit 0** (594 orphaned objects reported by
  the runner; pre-existing test hygiene, not asserted on).
- Full suite: NOT RUN (targeted only, per lane scope).

## Files touched

`game/scripts/hd2d/env_fit.gd`,
`game/scripts/combat3d/telegraph_decal.gd` (comment),
`game/scripts/vfx/telegraph_marker_3d.gd`,
`game/scripts/hd2d/elyra_hd2d_controller.gd` (comment),
`game/tests/gdscript/test_cast8_06_sorting.gd`,
`game/tests/gdscript/test_hd2d_envfit_lane.gd`, this evidence.
