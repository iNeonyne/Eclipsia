# Audio cycle 2 — registry emitters + death double-duck — 2026-12-28

Scope ONLY: `game/scripts/audio/`, `game/tests/gdscript/test_audio*.gd`,
this evidence dir. HEAD `123a049`. No new audio files (existing 92 cues /
111 files), no asset creation/push, no commit/APK, `.github/workflows/`
and `main_3d.gd` untouched (main patches listed below for integrator).

## Verdicts

| Area | Verdict |
|---|---|
| Registry events for missing emitters | PASS (headless) — 19 → 80 events |
| One-shot cue coverage | PASS — 79/79 one-shot cues have ≥1 event; 5 music + 8 ambience via state/zone maps |
| Emitter API (`emit_event`/`emit_enemy`/`emit_boss`) | PASS (headless) |
| Death double-duck | PASS (code) — was −15 dB stacked, now −10 dB total; ear tuning NOT RUN |
| Gameplay actually emitting new events | FAIL until integrator applies main_3d list below (by design, out of scope) |
| Listening / mix / phone speaker | NOT RUN (always) |
| Real-tree test run | NOT RUN — scratch harness, see Method |
| `test_audio02_emitters`, `test_audio_vfx_registry`, `test_ui_phone_audio` | NOT RUN (need Main3D/VFX/UI classes) |

## What changed

`audio_event_registry.gd`:

- **+61 events** (80 total; `telegraph_enemy` kept as legacy generic
  alias of the frontline cue, hence 80 events / 79 distinct cues):
  per-archetype telegraphs (`telegraph_frontline/rusher/shield/swarm`,
  `telegraph_boss_sweep/pool`), enemy families × alert/attack/hit/defeat
  (16), boss `rise/slam/sweep/stagger/defeat`, Dawnbrand
  `cast/arc/impact/ready`, sanctuary `cleanse/secured/menu_open/
  menu_close/repair_confirm`, `gate_resonance_open/denied`,
  `repair_start/complete/denied`, `save_confirm`, `pickup_material`,
  `low_hp_warn`, `level_up`, `analysis_complete`, `shield_block`,
  `stagger_break`, `landing`, `skid`, `interact_prompt`,
  `ui_cancel/denied/choice/skip`, footsteps `step_stone/grass/marble/
  dirt/ford/wood` (wood still has no surface tag — event ready).
  Cooldowns 30–1000 ms per family (alert 300, hit 60, defeat 200,
  telegraph 50, low-hp 1000, boss rise/defeat 1000…); bus/priority
  pinned to `AudioWiring.bus_for_cue/cue_priority` by `validate()`.
- **Archetype alias table** `ARCHETYPE_CUE_FAMILY`: pack families are
  frontline/rusher/shield/swarm, game spawns frontline/rusher/caster/
  bruiser/boss. Provisional alias by elimination — bruiser→shield
  (heavy/armoured), caster→swarm (remaining family) — so every
  archetype keeps a distinct telegraph identity. Dedicated
  caster/bruiser cues need asset approval; ear check owed.
  shield/swarm identity-mapped for future archetypes.
- **Emitter API**: `emit_event(event, wiring, duck_controller=null,
  now_ms=-1)` = `dispatch()` + acquires the event's controller-owned
  duck timed by new `duck_s` field (ultimate/death 1.2 s, matching
  main's current manual acquire); wiring-owned ducks (dialogue/
  telegraph) never bus-acquired. Result adds `duck_acquired`.
  `emit_enemy(archetype, verb, …)` / `emit_boss(verb, …)` resolve via
  `enemy_event()`/`boss_event()`; unknown archetype/verb/boss-verb
  fails as `unknown_enemy_event`/`unknown_boss_event`, never a silent
  frontline default. `dispatch()` contract unchanged for legacy callers.
- **`validate()` invariants added**: every one-shot cue covered by ≥1
  event (the cycle-D "68 files unwired" failure mode now fails loud),
  `duck_s` only on controller-owned ducks and in range, alias tables
  resolve, death double-duck guard (below).

`audio_wiring.gd`:

- **Death double-duck fix**: `death_transition` removed from
  `PRIORITY_DUCK_CUES`. Before: wiring priority duck (−5 dB music
  player, 0.7 s) + controller death profile (−10 dB Music bus, main
  acquires 1.2 s) = **−15 dB**, stepping up to −10 mid-respawn when
  the priority window expired. After: death profile alone =
  `DEATH_MUSIC_DUCK_DB` **−10 dB Music / −8 dB Ambience**, smooth
  attack 0.3 s / release 1.5 s. `validate()` pins profile value and
  that the death cue does not priority-duck. Telegraphs, player
  hurt and `boss_slam` still priority-duck. Tuning proposal only —
  listening NOT RUN. Note: if a future caller dispatches
  `elyra_death` without acquiring the death profile (legacy
  `dispatch()` path, no controller), music no longer dips at all;
  `emit_event(..., duck)` is the supported path.
- Priority tier 2 extended (voice stealing): `dawnbrand_impact`,
  `low_hp_warn`, `stagger_break`, `boss_defeat`, enemy `*_defeat` —
  a footstep (tier 4) can no longer steal these.

`audio_duck_controller.gd`: unchanged.

Tests: new `test_audio04_cycle2.gd` (+`.uid`), 7 tests / 219 asserts —
coverage counts, archetype/boss mapping + aliases + unknown-fails,
emit dispatch/cooldown separation per archetype, Dawnbrand/sanctuary/
gate/save/pickup/low-hp/UI/step spot table, duck acquisition rules,
death no-double-duck. `test_audio01_wiring.gd` event count 19 → 80.

## Method

Scratch harness as cycle 1 (real tree cold-cache/import cost; other
lanes active in tree): `/tmp/eclipsia-audio-cycle2`, byte-identical
copies of the 3 audio scripts + 4 test files + `assets/audio/`
(hashes in `sha256.txt`). Blazium headless `--aw-file=...`, logs in
`logs/`, no errors/warnings beyond test names:

- `test_audio04_cycle2`: 7 tests / 219 asserts PASS
- `test_audio01_wiring`: 6 / 217 PASS (was 95; registry loop grew)
- `test_audio_wiring`: 11 / 658 PASS
- `test_audio03_hardening`: 10 / 53 PASS

## main_3d call sites needed (integrator; line anchors at HEAD 123a049, may shift)

Helper first: extend `_dispatch_audio` (main_3d:1150) to route through
`audio_registry.emit_event(event, audio, duck)` and **delete its manual
`duck.acquire(profile, 1.2)`** (emit_event acquires; doing both just
resets the timer, but one owner only). Add `_dispatch_enemy_audio(enemy,
verb)` / `_dispatch_boss_audio(verb)` wrappers over `emit_enemy`/
`emit_boss` with the same null guards.

| # | Site (main_3d anchor) | Emit |
|---|---|---|
| 1 | `_update_aggro_leash` aggro false→true transition (~2220, `was` vs `entry["aggroed"]`) | `emit_enemy(enemy.archetype, &"alert")`; boss instead: `emit_boss(&"rise")` on first aggro only (guard flag on entry) |
| 2 | `_tick_one_enemy` windup grant (~2339 `enemy.begin_windup()`, replaces `telegraph_boss`/`telegraph_enemy` at 2343) | boss: `emit_boss(&"telegraph_slam"/&"telegraph_sweep"/&"telegraph_pool")` by `params2["shape"]`/phase (integrator picks mapping); else `emit_enemy(enemy.archetype, &"telegraph")` |
| 3 | `_tick_one_enemy` strike resolution (`enemy.begin_active()`, ~2298) | boss slam/sweep shape → `emit_boss(&"slam"/&"sweep")`; else `emit_enemy(..., &"attack")` |
| 4 | `_on_enemy_hurt` (1325; keep `hit_resist` hyperarmor branch) | non-lethal: `emit_enemy(enemy.archetype, &"hit")` (cooldown collapses multi-hit) |
| 5 | `_on_region_enemy_died` (1343; replace `hit_weakness` at 1362) | boss → `emit_boss(&"defeat")`, else `emit_enemy(..., &"defeat")`; keep quest/XP/coin flow. `gain_xp` returns levels gained — if >0 also `level_up`; coin/material grant → `pickup_material` |
| 6 | `enemy.poise_broken` connect (529; currently `hit_weakness`) | boss → `emit_boss(&"stagger")`, else `stagger_break` (needs enemy bound like `hurt`/`died`) |
| 7 | `enemy.phase_changed` connect (531; currently `telegraph_boss`) | `emit_boss(&"rise")` or `&"stagger"` — integrator/design pick; not a telegraph |
| 8 | `_on_player_skill` (1285; form/slot currently ignored) | Dawnbrand skill (identify via `Combat3DFormKit.skill(form, slot)`): `dawnbrand_cast` on use, `dawnbrand_arc` + (`dawnbrand_impact` if hits>0) instead of generic swing/hit; other skills unchanged |
| 9 | `_refresh_cooldown_hud` (1128) or `_tick_audio_state` (1265) | edge-detect Dawnbrand cooldown >0 → 0 (was locked/cooling, now usable): `dawnbrand_ready` once per cycle |
| 10 | `_on_player_health` (1321) | edge-detect crossing ≤25% HP downward (and re-arm above ~35%): `low_hp_warn` |
| 11 | `try_world_interact` sanctuary branch (1643–1680) | rest success: `sanctuary_cleanse` (statuses cleared) and/or `sanctuary_secured` on first discover; menu open/close around service screen (`open_service_screen` 1719 / `service_screen.closed` connect ~800): `sanctuary_menu_open/close` when sanctuary-sourced, else `ui_tap` as now |
| 12 | `_on_service_requested` (1754) | `cleanse` service success → `sanctuary_cleanse`; `repair_town_object` success → `sanctuary_repair_confirm` (or `repair_complete`); paid-refusal branch (1761) → `repair_denied`/`ui_denied` by service |
| 13 | `try_world_interact` door/gate kinds + blocked returns (1653/1658) | gate open success → `gate_resonance_open`; blocked gate → `gate_resonance_denied`; other blocked → `ui_denied` |
| 14 | `_persist` (650) after successful write only | `save_confirm` — **caution**: `_persist` fires constantly (quest beats, services); gate to explicit save points (sanctuary rest, slot claim 899) or it will chirp on every persist. Registry cooldown 500 ms is not enough alone |
| 15 | `_on_current_interactable` (1459) | avail id changes empty→non-empty: `interact_prompt` (edge only, not per-frame) |
| 16 | `_on_choice_made` (1919) success | `ui_choice` |
| 17 | Blocked/locked action presses (`_on_touch_action` 2110 / `_can_use_skill_slot` 1046 refusals) | `ui_denied`; cancel/back paths → `ui_cancel`; dialogue skip already plays `ui_skip` via UiKit (dialogue.gd:884, outside main) |
| 18 | Player landing/skid | no main hook exists (player_proto gravity ~486, no landing signal): needs combat-lane signal or main edge-detect `is_on_floor` + fall speed → `landing`; hard direction reversal at speed → `skid`. NOT main-only |
| 19 | `shield_block` | no block mechanic found in main/combat3d (hyperarmor resist uses `hit_resist`): emit only when a block/parry verb lands; do not fake it from resist |
| 20 | `analysis_complete`, `repair_start` | no analysis/repair-start flow in main yet: emit at those systems' completion/start when they land |
| 21 | Footsteps `_tick_surface` (1637) | optional: route `SurfaceResponse` through `step_*` events; `step_wood` needs a wood surface tag in SurfaceResponse (VFX lane) first |

Until 1–17 land, new events are registered/tested but silent in game —
same honest state as cycle 1, now with the emitter API ready.

## Files changed

- `game/scripts/audio/audio_event_registry.gd` (modified)
- `game/scripts/audio/audio_wiring.gd` (modified)
- `game/tests/gdscript/test_audio04_cycle2.gd` (+ `.uid`, new)
- `game/tests/gdscript/test_audio01_wiring.gd` (event count)
- `studio/evidence/audio-cycle2/` (this report, logs, sha256.txt)

No assets touched/created. No commit/push/APK.
