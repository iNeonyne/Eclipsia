# Suitefix cycle 3 — full-suite failing asserts: diagnosis + fix (maker, QC owed)

HEAD 123a049, cycle-2/3 uncommitted tree. No git add/commit/push, no
workflows/ touched, no assets. Changes in game/ only (list below).

## Verdict

Not a cycle-2 pin break and not a game bug: **cross-process
shared-state races**. Parallel lanes run full Autowork suites against
the same `user://` directory, and every named failing file touches a
fixed shared path:

- `test_save01_slots` (17–19) + `test_narrative_objectives_save_slots`
  (2): both use the REAL save slots via `SaveGame.slot_path(0..2)`
  (slot 0 = `user://eclipsia_save.json`). One process stashes/clears/
  corrupts slots while another asserts byte-stability / isolation.
- `test_save_corpus` (2–3): fixed `user://eclipsia_save_corpus_test.json`.
- `test_dialogue_walk_ch1` (17 in one run): fixed
  `user://eclipsia_dialogue_walk_test.json` save/load round-trip
  mid-quest; a foreign write/cleanup there cascades into the
  downstream flag/journal asserts.
- `test_ui_touch_lane_20261228` (2): fixed `user://ui_touch_lane_test.cfg`;
  a concurrent run's persisted left_handed/marker_mode breaks the
  fresh-panel default asserts.

Cycle-2 code checked and cleared: `skill_milestones` in
default_state/validate/slot_summary, dialogue `text_speed`/
`chars_per_second`, stick-only `joystick_opacity` — no stale pins;
single-process runs pass with them in place. Varying test counts
(526–530 in the brief, 530→532 during this lane) are lanes adding
tests mid-flight, which also means runs started mid-edit can fail
transiently for unrelated reasons.

## Evidence (run-summaries.txt)

Before fix:
- Single run: 530 tests, 38,387 passing, **0 failing** (another
  lane's suite overlapped part of it and it still passed — race
  windows are narrow/timing-dependent).
- Two simultaneous full runs (reproduction): **46 and 42 failing
  asserts**, all 88 in `test_cycle4_integrator.test_save_streaming_soak`
  (fixed `user://cycle4_soak.json`, 200 round-trips — widest window).
  Same-timing writes mask the narrower slot/cfg windows, which is
  why offset lane runs instead hit save01/corpus/dialogue/ui_touch.
- Two runs staggered 25 s: both 532 / 38,404 / 0 (window missed).

After fix:
- Single: 532 / 38,404 / **0 failing**, 0 SCRIPT ERROR.
- Two simultaneous (the mode that reproduced 46/42): both
  532 / 38,404 / **0 failing**.
- Two staggered 12 s: both 532 / 38,404 / **0 failing**.

## Fix (game/ only, minimal)

- `game/scripts/save_game.gd`: `slot_path()` honours
  `ECLIPSIA_SAVE_SLOT_PREFIX` (valid-identifier only) →
  `user://<prefix>_slot<N>.json`. Unset in production: paths
  byte-identical to before. Bonus: suite runs no longer touch a
  player's real slots at all.
- `game/tools/run_blazium.sh`: autowork/autotest set a per-invocation
  prefix (`awtest_$$_$RANDOM`, respects a preset value).
- Pid-unique test paths (`OS.get_process_id()`):
  `test_save_corpus.gd`, `test_dialogue_walk_ch1.gd`,
  `test_ui_touch_lane_20261228.gd`, `test_cycle4_integrator.gd`
  (soak), plus same-pattern `test_audio02_emitters.gd` and
  `test_ui_cycle2_20261228.gd` (untracked cycle-2 file).

No assert weakened, no pin changed, no production behaviour change
when the env var is unset.

## Residual / owed

- Direct Blazium invocation bypassing `run_blazium.sh` still shares
  real slots — lanes must use the runner (or set the env var).
- `test_save_game.gd` (`eclipsia_save_game_test.json`) and
  `test_integrator_wiring_20261228.gd` (`test_integrator_settings.cfg`)
  still use fixed paths; left alone because both files carry other
  lanes' uncommitted edits. Pid-ify when those land.
- Default `SAVE_PATH` writes and real `user://settings.cfg` remain
  shared across processes; no test asserts on them (checked), so
  they are noise, not failures — but a future assert there would
  reintroduce this class.
- Independent QC owed (maker ≠ QC). Device/playtest: NOT RUN.
