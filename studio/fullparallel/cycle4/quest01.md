# QUEST-01 — Ch1 flag/dialogue validation (maker, QC owed)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Scope: Ch1 only; Ch2 dialogue NOT authorised, none written. Playbooks
13 §7, 66 §4/6.1/8/12/13, 114. No canon/story outcome, main_3d, or
quest_second_bowl semantics touched.

## PASS / FAIL
- PASS: 22 sequences (15 main + 7 Second Bowl), 169 entries
  (167 spoken + 2 choice nodes), 0 duplicate IDs, 0 unreachable
  lines, 0 cycles, 0 missing speakers/lines, 0 forbidden terms,
  speakers ⊆ actors_present (Nia silent-but-present in boss intro).
- PASS matrix: 18 flags, 18 writer refs, 49 reader refs,
  0 read-never-set, 0 requires∩forbids. Early 6/6 seen-only
  (`flag_early_*_seen`, solo pre-found / escort post-found pre-meal).
- PASS: Autowork full suite exit 0 incl. new
  `tests/gdscript/test_quest01_lint.gd` (6 tests: lint, seeded-error
  drill CL4, speakers/counts, main-chain+early walk subset,
  Second Bowl gate/conditional refusal, npc prompt_disabled).
  Test/assert counts NOT captured (tail-only log); exit leaks noted.
- FAIL (reported, not edited): line budget 13 §7 — 
  `dlg_ch1_close_want_01` 92 chars > 90 hard fail. Codex body
  15 words vs 40–150 budget. Writer/continuity fix owed; lint
  ticket does not rewrite authored text.
- WAIVED in data: `state_sq_west_second_bowl_complete` derived
  mirror (66 §4.1); `flag_shared_table_set` set-never-read in code
  today, `future:world_table_staging` reader owed (SaveGame only
  mirrors it). Naming choice single-option waiver declared (66 V5).

## Fixed
- Data: `ch1_briarford.on_finish_sets` += `flag_region_west_open`
  (was missing vs triggers/quest code); Second Bowl complete
  `on_finish_sets` += completion mirror + `flag_shared_table_set`;
  all 7 sq trigger rules now require meal+west-open and declare
  `quest_guard` (pot/deliveries/cart/staging not flag-expressible;
  SecondBowlQuest authoritative — registry flags alone never start
  a delivery); index main counting rule clarified (123+1 choice).
- `dialogue_trigger_registry.gd`: duplicate sequence/trigger/rule
  IDs and empty rule ID are load errors (were silent overwrites);
  choice-option speakers counted; `validate()` now enforces matrix
  (dead/read-never-set), early seen-only, grammar, play_window,
  conditional declaration, quest_guard, speaker staging;
  `can_fire` fails closed (`ungated_sequence`) for non-main
  non-Second-Bowl sequences; returned arrays are duplicates.
- `npc_dialogue_trigger.gd`: `prompt_enabled=false` while near no
  longer shows prompt or fires (`prompt_disabled`); was bypassable.

## Reported defects (forbidden-touch owners)
- Second Bowl chain sound via quest machine (offer→either-order
  deliveries→cart→staging→complete/reward-once, retirement ch2+),
  but trigger data alone under-declared it (now declared, above).
  `ch1_close` requires only first meal: resting retires Second
  Bowl unfinished — authored ageing, integrator/continuity confirm.
- `ch1_boss_intro` sets no flag: once-only rests on seen_dialogue;
  SaveGame seen-backfill omits it and early sequences (early still
  guarded by seen flags; boss intro could re-fire pre-defeat on a
  save missing seen). SaveGame owner fix owed.
- Registry `can_fire` Second Bowl gate checks quest_state only;
  pot/delivery/cart/staging remain quest-machine gate — integrators
  must call both (now stated in data `quest_guard`).

## QC owed / NOT RUN
Independent code QC (maker ≠ QC), writer budget fixes, world reader
for shared-table flag, frozen-tree Autowork counts, device/touch/
playtest/listening/Neonyne verdict: NOT RUN. Gate 1A unchanged 0/2;
Chapter 1 NOT READY.

## Rollback
Pre-edit copies in `/tmp/quest01-backup/` (ephemeral; hashes:
main 5cd79515, sq b0d5c9b7, index 493250ad, triggers 488504eb,
registry ba539086, npc 02c9227f). Restore those 6 files and delete
`tests/gdscript/test_quest01_lint.gd` to revert fully.
