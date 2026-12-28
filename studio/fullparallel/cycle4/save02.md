# SAVE-02 main death hook (2026-12-28)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


## Verdict: PASS (code+tests) / device+full suite NOT RUN
Pre-fix probe (new test): 12 pass / 7 failing asserts.
Post-fix subset, exit 0: **62 tests, 464 asserts, 0 failing** —
save02_main_death 3/34, save01_slots 8/104, save_game 14/78,
save_corpus 21/47, narrative_objectives_save_slots 6/89,
main_integration 8/95, integrator_main_lane 2/17.
(One main_integration run showed 8 `npc_staging.gd:82 flip_h`
script errors from a concurrent lane's in-flight edit; clean
re-run 8/95 PASS. Not touched — forbidden here.)
Chapter 1 not ready; no device/visual claim.

## Change (`scripts/main_3d.gd` only + new test)
- `_on_player_died` calls `recovery.clear_ult_debt()` (guarded
  helper) before any persist, on every path incl. save==null:
  persisted `world_deltas.systems.ult_debt` is 0 after death.
- `respawn_at_sanctuary` ok=true: unchanged behaviour — sanctuary
  teleport/ledger discover/glow/`sanctuary_heal`, persist,
  objective/audio refresh; refusal record cleared.
- ok=false (unvalidatable/newer-schema): honest branch — wake
  in-session at returned HP, velocity zero, telegraph cancelled,
  combat/close holds cleared, death audio + audio-state refresh
  kept; **no** persist/sync, teleport, ledger discover, glow or
  sanctuary-heal claim. Surfaced via new `last_respawn_refusal`
  {slot, reason, errors, cause}, `push_warning`, and objective
  chip text ("Your save could not be restored… not overwritten")
  until a successful respawn/load/new game clears it.
- Title/continue safe: `current_slot`/`game_started` untouched on
  refusal; `_persist` now refuses to sync live values into
  unvalidatable state at all (validate-first), so save-and-title
  cannot mutate it in memory either — state dict byte-identical
  across death + save-and-title in test; continue into a loadable
  slot clears refusal and starts. Slot/load/shadow/audio logic
  otherwise untouched.

CHANGELOG: 2026-12-28 · SAVE-02 · main death hook · before:
ult_debt survived death until sanctuary rest, respawn ok=false
silent (persist sync mutated unvalidatable state) → after: debt
cleared pre-persist, refusal branched/surfaced, no wipe/teleport,
title/continue safe · proof subset PASS, full/device NOT RUN.

Rollback: restore pre-SAVE-02 `scripts/main_3d.gd`
(sha256 375cf678…bf29 → 0fad996f…066); delete
`tests/gdscript/test_save02_main_death.gd`. No save-format/schema
change; old saves load unchanged.

QC owed: independent code QC (maker ≠ QC) re-run subset + full
Autowork on frozen tree; device death/save/kill/relaunch + touch
+ Neonyne visual verdict NOT RUN.
