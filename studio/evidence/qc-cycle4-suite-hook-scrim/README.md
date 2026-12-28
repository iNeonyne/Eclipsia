# Independent QC cycle4 — suitefix + residency-hook + navy-scrim (cycle3 makers)

QC made none of this. Read-only inspection + one headless Autowork
re-run; no git add/commit/push, no source edits (this file only).
Maker evidence read: `suitefix-cycle3/`, `residency-hook-cycle3/`,
`navy-scrim-cycle3/` READMEs.

## Re-run (all lanes)

`bash game/tools/run_blazium.sh autowork` (Blazium 0.9.149 headless):
**532 tests, 38,404 passing asserts, 0 failing, exit 0, 0 SCRIPT
ERROR** — exactly the makers' claimed totals. (Exit-time leaked-
instance/RID warnings and 56,733 orphaned objects present in log;
pre-existing suite noise, not attributed to these lanes.)
Device/playtest/listening/APK/look verdict: **NOT RUN**.

## Lane 1 — suitefix: PASS

- Env guard `game/scripts/save_game.gd:690-702`: `slot_path()` returns
  the prefixed path only when `ECLIPSIA_SAVE_SLOT_PREFIX`
  `is_valid_identifier()` (:698-700) — empty/unset, slash/dot/digit-
  leading values all fall through to `SAVE_PATH if slot == 0 else
  "user://eclipsia_save_slot%d.json"`, byte-identical to HEAD's
  `slot_path` (verified vs `git show HEAD:...:621-625`). Identifier
  charset admits no `/` or `.`, so no path escape. Out-of-range slot
  still `""` (:691-692) before the env read.
- Runner `game/tools/run_blazium.sh:15-16`: autowork/autotest set
  `awtest_$$_$RANDOM` (valid identifier), preset value respected via
  `${VAR:-...}`. Production/`run`/`playthrough` paths untouched.
- Pid-unique paths verified at: `test_save_corpus.gd:9`,
  `test_dialogue_walk_ch1.gd:158`, `test_ui_touch_lane_20261228.gd:334`,
  `test_cycle4_integrator.gd:149`, `test_audio02_emitters.gd:108`,
  `test_ui_cycle2_20261228.gd:8` (untracked). Cleanup sites updated to
  the same pid path (audio02, ui_touch) — no stale fixed-path removal.
- No assert weakened: `git diff` of the five tracked test files is
  path-string-only (13+/7−); zero assert lines touched. Maker's
  concurrent-run reproduction/fix evidence (`run-summaries.txt`:
  46+42 failing before → 0/0 simultaneous and staggered after) is
  consistent with the mechanism; QC re-ran single suite only
  (concurrent re-run NOT RUN by QC).
- Residuals as disclosed, confirmed still present:
  `test_save_game.gd:4` fixed `eclipsia_save_game_test.json`,
  `test_integrator_wiring_20261228.gd:247` fixed
  `test_integrator_settings.cfg`; direct Blazium invocation bypassing
  the runner still shares real slots.

## Lane 2 — residency hook: PASS

`game/scripts/main_3d.gd`:
- Latch state :253-254; `_preload_hd2d_streamed` :371-378 double-call
  guard, re-entry clears `_hd2d_release_pending` (:375), null/fallback
  controller guarded (:376-378).
- `_release_hd2d_streamed` :386-393: latch cleared first, refusal
  (`release_streamed_group()` false — controller
  `elyra_hd2d_controller.gd:333-335` refuses mid-streamed-action or
  preload-in-flight) recorded as pending, never forced; null/fallback
  clears pending (:388-391).
- `_tick_hd2d_residency` :400-406: aggro (`_aggro_state()["any"]`) →
  preload; else pending → retry every tick; else latched +
  `_combat_hold_left <= 0` → release. Hold refreshed/decayed in
  `_tick_audio_state` :1443-1446 (`COMBAT_HOLD_S` 4.0, :99), and tick
  order in `_physics_process` :2715-2716 is audio-then-residency, so
  exit reads the fresh hold. Branch order also means re-aggro during
  a pending release re-preloads and cancels the release (correct).
- Immediate release points all on success paths only: title :996
  (`_on_save_and_title`), death→sanctuary respawn :1634 (after the
  refusal early-return), sanctuary rest :1904, fast travel :2088
  (inside `verdict.ok` + known-place guard, hold zeroed :2087).
- Tests `test_elyra_residency_cycle3.gd:159` (fake seam: no-aggro
  no-op, latch, hold gate, refusal+retry, re-entry cancel, immediate
  release, null safety) and `:210` (real controller 13→21→13 pages)
  read and included in the green re-run above.
- Known bounds stand as maker disclosed (title-refused release waits
  for next start; post-anim release may cost one sync reload).
  VRAM return / combat-entry hitch / device: NOT RUN. G6 unchanged.

## Lane 3 — navy scrim: PASS

- Token `game/scripts/ui/ui_kit.gd:24`
  `SCRIM := Color(0.06, 0.05, 0.038)` = INK (:17) × 0.4
  (0.0376→0.038 rounding), warm r>g>b, alpha 1.0 base.
- Exactly 9 swap sites, alphas preserved vs maker table:
  dim `front_end_flow.gd:60` 0.78, `map_objective_journal_screen.gd:175`
  0.72, `pause_settings_panel.gd:82` 0.72, `service_screen.gd:79` 0.72;
  outline `ui_kit.gd:82` 0.9, `compact_hud.gd:187` 0.9,
  `dialogue_choice_polish.gd:41` 0.9; button disc
  `touch_controls.gd:381` 0.85/0.62, `mobile_touch_cluster.gd:602`
  variable `alpha` (from `_alpha_for`, :597) unchanged.
  `Color(SCRIM, a)` overrides alpha only — role/alpha semantics kept.
- No navy literals remain in the class: grep over all `game/**/*.gd`
  for the three literals + `#101E4A/#0B1226/#1E2A5A` = NONE; hue-band
  scan (200–235°, sat ≥0.25, val ≤0.65) over the 9 edited files = 0.
  Whole-game scan leaves 6 out-of-scope hits only (capture tools ×2,
  arena slate `arena.gd:53`, cast cloak `cast_catalog.gd:342`,
  heraldry C_NAVY + env `greybox_briarford.gd:23,37`) — D14/other
  lanes, correctly untouched. `panel_navy.png` asset path remains
  (D14 asset pass), not a colour literal.
- Full-suite re-run green covers the UI tests incl. TouchControls'
  new `UiKit` reference resolving. On-device warm-vs-navy look:
  NOT RUN (Neonyne's call).

## Verdict

| Lane | Verdict |
|---|---|
| suitefix-cycle3 | **PASS** (concurrent re-run NOT RUN by QC; residuals disclosed) |
| residency-hook-cycle3 | **PASS** (device/VRAM/hitch NOT RUN) |
| navy-scrim-cycle3 | **PASS** (device look NOT RUN) |
