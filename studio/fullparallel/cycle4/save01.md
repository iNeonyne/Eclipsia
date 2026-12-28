# SAVE-01 slots/recovery proof (2026-12-28)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Playbooks 20 save/streaming §5–6 (ticket said 19; 20 is the save
file), 92 death/respawn. Read cycle1 slice-ui + integrator-main.
Chapter 1 not ready; no device/visual claim.

## Verdict: PASS (code+tests) / device+full suite NOT RUN
New `tests/gdscript/test_save01_slots.gd`: 8 tests, 104 asserts,
0 failing. Real slot files stashed byte-for-byte and restored.
Pre-fix probe: 85 pass / 19 failing asserts (defects below).
Regression subset: save_game 14/78, save_corpus 21/47,
narrative_objectives_save_slots 6/89, slice_ui_lane6 5/28,
integrator_main_lane 2/17, systems_progression 7/78,
second_bowl_quest 11/190 — total with SAVE-01: **74 tests,
631 asserts, 0 failing, exit 0.**

## Proven
- 3 slots isolated: empty→occupied distinct hp/chapter/sanctuary;
  corrupting slot 1 primary+.bak leaves slots 0/2 byte-identical;
  corrupt ≠ empty, errors surfaced; invalid slot refuses.
- Recovered: corrupt primary → backup state, status `recovered`;
  0-byte primary + junk backup = `corrupt`.
- Death→sanctuary: full HP, form/flags/quest pot+deliveries/
  journal preserved, cause logged/sanitised/capped, hint at ≥3.
- First-meal+west-open atomic: live `set_flag`, validate
  rehydration, meal-true/west-false never persists diverged,
  west-only legacy stays open, neither stays shut.
- All-systems round-trip via slot 0: chapter/form/playtime/flags/
  Second Bowl complete+reward mirror/discovered/seen/journal/
  codex/death_log + `world_deltas.systems` (progression,
  inventory, cooking, crafting `to_dict`→`from_dict`, ult_debt)
  + sanctuary_ledger/interactables/cell deltas.

## Defects fixed (allowed files only)
- `save_game.gd` save: corrupt primary was rotated over the last
  good `.bak`; primary was deleted before rename (crash window);
  no tmp verification; newer-schema slot could be downgrade-loaded
  from `.bak` then clobbered by autosave. Now: tmp read-back
  verified, rotate only a validating primary, rename-over in one
  step, newer-schema load/save refused byte-identical (PB20 §6.3/§7).
- `save_game.gd`: invalid slot summary said `empty` → `invalid`;
  respawn on unvalidatable state wiped it to default claiming
  story preserved → now refuses, caller dict untouched;
  `set_flag(first_meal)` now sets west-open in the same call.
- `systems/recovery.gd`: full-HP sanctuary rest left phantom
  ult_debt; NaN/negative debt and NaN/zero-max HP unguarded.
  Full-restore sources clear debt; guards added; `clear_ult_debt()`
  added for the respawn path.
- `sanctuary.gd`: `restore_discovered` was sticky (discovery
  leaked across slot loads) and let a shrine become discovered.
  Now exact; shrine always false.

## Escalate (main_3d, forbidden here)
- `_on_player_died`: call `recovery.clear_ult_debt()` (or the
  persisted ult_debt survives death until a sanctuary rest), and
  branch on `respawn_at_sanctuary` `ok=false` (currently uses
  returned sanctuary_id/hp; state is untouched and `_persist`
  will refuse, which is safe but silent).
- Rename-over-existing + no-fsync on Android/Blazium: verify on
  device (PB20 §6.3 `[Verify]`); .bak generation is the floor.
- No quarantine/bak2/autosave slot (PB20 proposals, not built);
  death-rollback reading (B progress-persists) still undecided D2.

CHANGELOG: 2026-12-28 · SAVE-01 · slots/recovery proof + fixes ·
before: backup rotation could destroy last good save, newer save
clobberable, respawn wipe, sticky discovery, phantom ult_debt →
after: verified atomic save, refusal honesty, atomic meal/west,
exact discovery · proof subset PASS, full/device NOT RUN.

Rollback: restore pre-SAVE-01 copies of `scripts/save_game.gd`,
`scripts/sanctuary.gd`, `scripts/systems/recovery.gd` (hashes in
lane log; no save-format/schema/flag change, old saves load
unchanged); delete `tests/gdscript/test_save01_slots.gd`.

QC owed: independent code QC (maker ≠ QC) re-run subset + full
Autowork on frozen tree; integrator main_3d items above; device
save/kill/relaunch + touch + Neonyne visual verdict NOT RUN.
