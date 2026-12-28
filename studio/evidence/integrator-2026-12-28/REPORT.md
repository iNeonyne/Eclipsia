# Integrator wiring lane — 2026-12-28 (maker report, independent QC owed)

Scope honoured: `game/scripts/main_3d.gd`, `game/scenes/ui/mobile_hud.gd`,
`game/scripts/corrupted_remnant.gd` (token-cost call site only), related
tests, this evidence dir. No asset edits, no commit/push/APK, `.github/`
untouched. Note: all three source files already carried other lanes'
uncommitted changes at lane start (`preexisting-diff-stat.txt`); diffs vs
HEAD therefore include those lanes.

## Wired

1. **Story unlock enforcement (3D path)** — `SecondBowlQuest.can_use_*`
   via main helpers `_can_use_form_id/_can_use_skill_slot/_can_use_ultimate`
   (fail-closed except Dual if quest/save missing):
   - Form swap (`_on_form_swap`, touch + keyboard `form_switch`) cycles
     only to the next unlocked form; Ch.1 Dual-only is a no-op, Ch.2
     Dual<->Sword skipping Scythe, Ch.4+ full cycle.
   - Skill/ultimate touch presses never enter the buffer when locked;
     keyboard-buffered locked presses are drained at consume in
     `_physics_process`. Dawnbrand Arc requires resonance flag; S2/S3
     stay locked (quest derivation: crystal milestones not in save);
     ultimate requires Ch.8.
   - HUD: next-form is the next *unlocked* form ("" in Ch.1, no arrow);
     story-locked skill/ultimate buttons read locked in
     `_refresh_cooldown_hud`.
   - Loaded-form restore (`_apply_loaded_state`) falls back to Dual and
     corrects `state["form"]` when the saved form is story-locked.
2. **Dialogue skip guard** — main sets `first_viewing_skip_guard = true`
   at wire time and feeds `set_seen_sequences(state.seen_dialogue)` on
   wire, on load/new game (`_apply_loaded_state`), and after every
   dialogue finish (`_sync_dialogue_seen`).
3. **Alba routing** — deferred (`offered`): first talk plays the reoffer
   line (`dlg_sq_west_second_bowl_reoffer_01`, previously unreachable
   because the offer gate fires while offered), next talk re-runs the
   full offer so accept/defer stays reachable; session flag resets on
   accept/defer choice, skip-as-defer, and load. Abandoned: first talk
   plays `select_abandon_line` (delivery-count variant), next talk calls
   `reaccept()` (gate re-checked inside), persists, and plays the
   matching reaccept line. Returns: `reoffer_line` / `abandon_line` /
   `reaccept_line` / `blocked:<reason>`.
   - Gap (not in scope files): no player-facing *abandon* initiation
     call site/UI exists yet; routing above starts from `abandoned`.
4. **Settings consumers** — MobileHud applies persisted values at boot
   and on change (`_apply_setting`): `left_handed` -> touch cluster
   mirror, `joystick_opacity` -> cluster `self_modulate` alpha (cluster
   has no joystick-only opacity property and its file is out of scope,
   so the whole cluster dims; hit areas untouched), `marker_mode`
   stored + injected into `set_screen_data`. Main connects
   `setting_changed`, boot-applies via `MobileHud.get_setting`, and
   `_screen_data` uses live `marker_mode` (hardcode `"Full"` removed).
   `haptics` gates `Input.vibrate_handheld` on enemy-hit/ultimate in
   main. `text_speed` is stored in both and main applies it if
   DialogueBox ever exposes `set_text_speed`/`text_speed` — it currently
   reveals at const `CHARS_PER_SECOND` with no such interface
   (`dialogue.gd` out of scope), so **reveal speed is unchanged until
   the dialogue lane adds that property** (wired, not faked).
   Also guarded `MobileHud._ready` viewport connect for off-tree builds.
5. **Token cost** — `corrupted_remnant.gd` passes
   `try_acquire_telegraph(self, 2 if is_boss else 1)`.
6. **Audio emitter gaps: listed, not wired.** Registry
   (`audio_event_registry.gd`, out of scope) has no events for enemy
   per-archetype alert/attack/hit/defeat or non-frontline telegraphs,
   boss rise/slam/sweep/stagger/defeat or sweep/pool telegraphs, skill
   dawnbrand cast/arc/impact/ready, sanctuary
   cleanse/secured/menu/repair, gate/repair/save/pickup/level-up/
   low-HP/ui_choice cues (full list in
   `studio/evidence/audio-2026-12-28/REPORT.md`). Dispatching
   unregistered events is silent (`unknown_event`) and direct
   `play_cue` from main would break the registry contract (gameplay
   sends events, never cue names), so these need registry events from
   the audio lane first. Existing enemy/boss/sanctuary cues in main
   (telegraph_enemy/boss, hit_weakness on death/poise, sanctuary
   heal/resonance, phase telegraph_boss) were already wired.

## Tests (Blazium 0.9.149 headless, `--aw-file=...`, logs alongside)

| Suite | Result |
|---|---|
| `test_integrator_wiring_20261228` (new, 8 tests) | PASS — 77 asserts |
| `test_gate1a_code_blockers` | PASS — 9 tests, 826 asserts |
| `test_quest_dialogue_lane` | PASS — 9 tests, 89 asserts |
| `test_ui_touch_lane_20261228` | PASS — 8 tests, 185 asserts |
| `test_story_chain_main` | PASS — 2 tests, 33 asserts |
| `test_main_integration` (updated: skip guard, unlock gates) | PASS — 8 tests, 100 asserts |
| `test_enemy01_remnant_boss` (fake coordinator cost-aware) | PASS — 10 tests, 5808 asserts |
| `test_service_region_integrator` (wake finish before skip) | PASS — 5 tests, 68 asserts |
| `test_cycle5_integrator` | PASS — 5 tests, 44 asserts |
| `test_second_bowl_quest` | PASS — 11 tests, 190 asserts |
| `test_dialogue_walk_ch1` | PASS — 6 tests, 459 asserts |
| `test_integrator_main_lane` | PASS — 2 tests, 17 asserts |

Device/playtest/listening: NOT RUN. Full autowork suite: NOT RUN
(targeted suites only, per brief).

gdlint on changed files: 31 problems (`gdlint.log`) vs 28 on HEAD
versions of the same three files — remaining are pre-existing style
categories (class-definitions-order, max-returns incl. `try_alba_interact`
which already exceeded it, max-file-lines); no parse errors.

## Risks for QC

- Alternating Alba talk (line first, beat second) is a session-state
  UX decision to keep both authored lines and accept/reaccept
  reachable; it resets on load, so a resumed deferred/abandoned quest
  replays the line once. Judge against canon/design intent.
- `joystick_opacity` dims the whole touch cluster, not stick-only.
- `text_speed` has no audible/visible effect until dialogue interface.
- Player proto itself (`try_skill/try_ultimate/set_form`) remains
  ungated; enforcement is at main input/HUD/restore per brief, so
  arena/proto-direct callers can still fire locked verbs.
- Haptics durations (40/80/60 ms) are untested on device: NOT RUN.
