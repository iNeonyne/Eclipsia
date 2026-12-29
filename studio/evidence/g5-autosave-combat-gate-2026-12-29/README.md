# G5 S-10 never-mid-combat autosave gating (2026-12-29, maker)

Gate 1A 0/18, Chapter 1 NOT READY, strictly-final art 0. No push/APK.

## Change
- `game/scripts/main_3d.gd`: autosave (`_persist(false)`) requested
  while any enemy is aggroed writes nothing, sets
  `autosave_pending_combat`, verdict reason
  `autosave_deferred_combat`. `_tick_autosave_deferred()` (called
  per physics tick) flushes on first no-aggro tick; `_persist`
  re-checks. Manual save (`confirm=true`) bypasses and supersedes
  pending autosave.
- `game/scripts/save_game.gd`: comment updated (gating in Main3D).
- New test `game/tests/gdscript/test_g5_autosave_combat_gate_20261229.gd` (2 tests).

## Proof (headless, import first, prefix-isolated slots)
- New test: PASS 2 tests / 16 asserts / 0 failing, 0 SCRIPT ERROR/[FAIL].
- Neighbours PASS: persist honesty 3/27, G5 checksum 6/40,
  gate1a G5 cycle12 8/73.
- Full suite run before test-index fix: 746 tests, only the 4
  asserts of this new test failing (test cleared wrong enemy
  entry); not rerun full after fix.

## Still owed / NOT RUN
Independent QC, throttle interval ruling, backup ring size ruling,
S-12 allocation/integrity, frozen-tree, device/FPS/touch, listening,
playtest, look verdict. G5 still NOT PASS.
