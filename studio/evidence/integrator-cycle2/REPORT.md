# Integrator cycle2 wiring — 2026-12-28

HEAD `123a049` + cycle2 lanes uncommitted (moving tree; other lanes'
WIP untouched). No assets/commit/APK; `workflows/`, `.github/`,
`.import` untouched. Scope honoured except one necessary file:
`game/scripts/quest_second_bowl.gd` — `story_unlocks` itself had to
read `skill_milestones` (task bullet), it cannot be done from main
alone without leaving `can_use_skill` wrong. Flagged for QC.

## Verdicts

| Area | Verdict |
|---|---|
| Story-unlock sync into 3D proto | PASS (headless) |
| S2/S3 `skill_milestones` in `story_unlocks` | PASS (headless) |
| Balance probe `debug_unlock_all` | PASS — real Sword/Scythe rows |
| `quest_abandon_requested` consumer | PASS (headless) |
| Audio emit_event routing (rows with a hook) | PASS routing (headless attempts); listening/mix NOT RUN |
| Full-suite fails `test_main_integration` ×4 + `test_integrator_wiring` ×11 | FIXED — lane interaction, NOT order dependence (reproduced targeted pre-fix: 4 + 11) |
| Full Autowork | PASS 520 tests / 37,890 asserts, 0 SCRIPT ERROR |
| Device / playtest / listening / phone speaker | NOT RUN |

## What changed

`game/scripts/main_3d.gd`:

- `_sync_story_unlocks()` = `player.apply_story_unlocks(
  quest.story_unlocks(save.state))`. Called on load
  (`_apply_loaded_state`, before form restore), new game, unlock
  beats (dialogue finish incl. resonance/chapter-close, choice,
  chapter beat, Ch2/authored zone beats, boss-death chapter
  advance), and defensively at input gates (`_on_touch_action`,
  `_on_form_swap`, `_sync_hud_combat`, buffered skill/ult consume)
  so state moved by any path still gates correctly. Replaces,
  never widens; `debug_unlock_all` untouched.
- `quest_abandon_requested` connected from MobileHud →
  `_on_quest_abandon`: Second Bowl id only, `quest.abandon`
  guards, persist + objective refresh, `quest_update` /
  `ui_denied` on refusal. `_screen_data` objectives now carry
  `quest_id`/`abandonable` for Second Bowl ids.
- Audio: `_dispatch_audio` routes through
  `audio_registry.emit_event(event, audio, duck)` (manual duck
  acquire deleted — one owner); `_dispatch_enemy_audio` /
  `_dispatch_boss_audio` wrap `emit_enemy`/`emit_boss`. Attempts
  recorded in `last_audio_event`/`audio_event_history` (capped
  64) so routing is testable off-tree where `play_cue` refuses.
- `_persist(confirm=false)` returns whether a write landed;
  `save_confirm` only on explicit save points (sanctuary rest,
  slot claim, save-and-title) after a successful write.

`game/scripts/quest_second_bowl.gd` (scope exception, above):
`story_unlocks` skill_slots = S1 base (resonance / form chapter)
+ `SaveGame.skill_milestone` tier, capped 3. Milestone before
S1/form unlock reports 0 slots (recorded in save, not lost):
the count shape would otherwise unlock Dawnbrand Arc early.
Corrupt tiers lock via `SaveGame.skill_milestone`.

`game/tools/combat_balance_playthrough.gd`: `debug_unlock_all =
true` for the form table only (+ `form_*_applied` checks), back
to false for authored Dual kills.

Tests: new `test_integrator_cycle2.gd` (+`.uid`, 4 tests / 63
asserts); `test_integrator_wiring_20261228` opacity expectation
updated to UI-cycle2 stick-only contract (cluster
`self_modulate.a` stays 1.0, `touch.joystick_opacity` = 0.5) —
that assert was the 1.0-vs-0.5 fail, a stale expectation, not a
UI regression.

## Audio 21-row table (audio-cycle2 REPORT.md)

Wired: 1 aggro alert / boss rise first-aggro only (flag reset on
leash-home revive) · 2 windup per-archetype telegraph, boss
sweep(lane)/slam(circle) · 3 strike attack / boss sweep/slam ·
4 hurt hit (hyperarmor `hit_resist` replaces; lethal owned by
defeat; boss has no hit event) · 5 died defeat + `level_up` on
real level + `pickup_material` coin · 6 poise `stagger_break` /
boss `stagger` · 7 phase boss `rise` (pick: escalation, not
telegraph) · 8 Dawnbrand cast+arc+impact-if-hit, other skills
generic · 9 `dawnbrand_ready` cooldown edge (armed only by
cooling) · 10 `low_hp_warn` ≤25% / re-arm >35% · 11 rest
`sanctuary_heal` + `sanctuary_secured` first discover only
(cleanse not faked on rest: main passes no status object, so
nothing is cleansed there) · 12 cleanse `sanctuary_cleanse`,
repair `sanctuary_repair_confirm`, refusal `repair_denied`/
`ui_denied` · 13 gate open `gate_resonance_open`, blocked gate
`gate_resonance_denied`, other blocked `ui_denied` · 14
`save_confirm` explicit points only · 15 `interact_prompt`
empty→non-empty edge · 16 `ui_choice` · 17 locked touch/keyboard
skill/ult/form `ui_denied` (locked ult now drained, never fires
late), service-screen close `ui_cancel` · 18 landing (fall
< −4 m/s, floor edge) + skid (hard reversal at speed) main
edge-detect · 21 footsteps via registry `step_*` (particles
still SurfaceResponse, no double play).

Not wired, honestly: 11 `sanctuary_menu_open/close` (no
sanctuary menu flow exists; service open stays `ui_tap`, close
`ui_cancel`) · 19 `shield_block` (no block mechanic) · 20
`analysis_complete`/`repair_start` (no such flows; repair is
instant) · `telegraph_pool` (no pool shape in attack_params) ·
`step_wood` (no wood surface tag). ShardForms S2/S3 reading
milestones also remains (systems report named it; task here was
`story_unlocks`).

## Tests (Blazium 0.9.149 headless, logs alongside)

Pre-fix targeted reproduction: `test_main_integration` 8 tests /
96 pass / **4 fail**, `test_integrator_wiring_20261228` 8 / 66 /
**11 fail** (`logs/00-pre-*`) — identical counts to the full
suite, so lane interaction (proto gating + stick-only opacity),
not order dependence.

Post-fix targeted, all PASS: `test_integrator_cycle2` 4/63,
`test_integrator_wiring_20261228` 8/78, `test_main_integration`
8/100, `test_audio04_cycle2` 7/219, `test_audio02_emitters`
6/65, `test_combat_cycle2_lead` 9/92, `test_systems_cycle2`
8/104, `test_ui_cycle2_20261228` 6/36, `test_second_bowl_quest`
11/192, `test_story_chain_main` 2/33, `test_save02_main_death`
3/34.

Balance probe PASS: form rows now real — Dual boss 23.6 s/42
hits, Sword 20.3/27, Scythe 29.1/37 (was Dual-clone rows);
authored kills + intake unchanged PASS.

Full Autowork (`--aw-dir=res://tests/gdscript`, final tree):
**520 tests, 37,890 passing asserts, 0 failing, 0 SCRIPT
ERROR**, exit 0 (`logs/full-autowork.log`). Tracked
`game/{scripts,scenes,tests,tools}` diff sha256
`2a1f294d…90bd` identical before/after the run (new test file
untracked, not in that hash). Pre-existing exit leak warnings
(249 ObjectDB instances etc.) unchanged in kind.

NOT RUN: device/Android, playtest, listening/mix, landing/skid
in-tree physics feel, `save_confirm` with persist enabled
(tests never write a real save; code path is write-gated),
gdlint (not on PATH in this shell). Independent QC owed —
maker does not self-QC.

## Files changed

- `game/scripts/main_3d.gd`
- `game/scripts/quest_second_bowl.gd` (scope exception, above)
- `game/tools/combat_balance_playthrough.gd`
- `game/tests/gdscript/test_integrator_cycle2.gd` (+ `.uid`, new)
- `game/tests/gdscript/test_integrator_wiring_20261228.gd`
  (opacity expectation)
- `studio/evidence/integrator-cycle2/` (this report + logs)

No assets touched/created. No commit/push/APK.
