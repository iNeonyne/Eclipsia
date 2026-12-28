# Chapter 1 playable-route evidence — 2026-12-28 (specialist 3)

Engine: Blazium `0.9.149.release (4.8.dev.blazium).60a2daaec`
(`~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64`), headless,
mobile-only Android / HD-2D direction unchanged. HEAD `ead539cfd91cd76429264f4cb30c8878a7e8c00c`.
No game code/assets edited by this lane; no commit/push/APK. Evidence only here.

## Honest headline

- **Route walk: NO-TELEPORT, PASS (headless, scripted).** `tools/playthrough_ch1_3d.gd`
  exit 0, 35/35 checks PASS, `max_step_m=0.397` (< 0.5 m asserted), 0 SCRIPT ERROR/ERROR lines.
  Movement is real Input actions + `move_and_slide` collision along authored waypoints
  (spawn→ford→shrine→boss→Alba→Millow→ford→cart→Alba), `Engine.time_scale=3`.
- **But not a fresh-player run:** dialogue finished programmatically (`dialogue._finish(false)`),
  boss killed by direct `take_damage(99999)`, player HP topped to 9999 per leg,
  `persist_enabled=false` / `load_save_on_ready=false` (no real save read/write in route).
  Route proof ≠ combat-balance, reading, or save proof.
- **Combat: PASS headless, TELEPORT-STAGED.** `tools/combat_balance_playthrough.gd` exit 0,
  BALANCE PASS. Player/enemy are placed 6 m apart per fight (staging teleport, stated in
  script header); kills themselves are real Input attack/dash vs live AI/telegraphs, no
  direct damage, no HP top-up during fights.
- **Chapter 1 / Gate 1A: unchanged, NOT READY** (per `studio/CURRENT.md`,
  `GATE1A-AUDIT-2026-12-28.md`: 0/2). Nothing here upgrades a gate.

## Tree caveat (blocker for frozen-tree claims)

Runs were on HEAD `ead539c` **plus concurrent uncommitted changes by other lanes**
(mtimes 08:55–09:03 UTC, during/just before these runs; not made by this lane):
`game/scripts/combat3d/input_buffer.gd`, `game/scripts/elyra.gd`, `game/scripts/main_3d.gd`,
`game/scripts/save_game.gd`, `game/scripts/shard_forms.gd`,
`game/scripts/vfx/telegraph_marker_3d.gd`, plus pre-existing
`.github/workflows/studio-workflow.yml`. Results are therefore **not pure-`ead539c`
frozen-tree evidence**; rerun on a frozen tree (TRUTH-01) before citing as such.

## Per beat / system

| Beat / system | Verdict | Evidence |
|---|---|---|
| Wake dialogue starts, wake flag | PASS (scripted finish) | playthrough `wake_starts`, `wake_flag` |
| Meal gate closed early (no sequence break) | PASS | `meal_gate_closed_early` |
| Walk spawn→plaza→ford pocket, first-fight proximity beat | PASS no-teleport | `walk_to_ford`, `first_fight` |
| Found/chained dialogue, found flag | PASS (scripted finish) | `found_chained`, `found_flag` |
| Walk ford→shrine terrace; early Briarford escort seen | PASS no-teleport | `walk_to_shrine`, `early_briarford_escort_seen` |
| Sanctuary/shrine trigger, naming chain, Elyra named, boss staged | PASS (trigger API, not touch interact) | `sanctuary`, `named_flag`, `boss_staged` |
| Walk shrine→boss pocket, boss intro | PASS no-teleport | `walk_to_boss`, `boss_intro` |
| Boss death → outro → outro flag; west shut before meal | PASS logic only — death dealt directly, **boss combat in-route NOT RUN** | `boss_dead`, `outro_starts`, `outro_flag`, `west_shut_before_meal` |
| Walk boss→Alba; meal → west opens | PASS | `walk_to_alba`, `meal`, `meal_flag_west_open` |
| Second Bowl offer/accept choice, take pot | PASS (choice signal emitted programmatically) | `offer`, `take_pot` |
| Deliveries Millow → ford → cart, each walked | PASS no-teleport | `walk_to_millow`, `sq_second_bowl_millow`, `walk_to_ford_delivery`, `sq_second_bowl_ford`, `walk_to_cart`, `sq_second_bowl_cart` |
| Return to Alba, quest complete, close, chapter→2 | PASS | `walk_to_alba_home`, `complete`, `quest_complete`, `close`, `chapter2` |
| No-teleport assertion | PASS `max_step_m=0.397 < 0.5` | `no_teleport_max_step_lt_0.5m` |
| Dialogue data: every sequence/choice branch walked, conditional selectors | PASS unit | `test_dialogue_walk_ch1` 6 tests/459 asserts; `test_story_chain_main` 2/33; `test_second_bowl_quest` 11/190; `test_gameplay_quest_lane` 5/33; `test_ch1_playthrough` 2/24 |
| Combat forms (dual_blades/sword/scythe) vs frontline+boss, real kills | PASS headless, teleport-staged; TTK frontline 2.9–3.1 s, boss 20.3–33.6 s, boss HP lost 22–66 | `02-combat_balance.log` |
| All authored Ch1 (+Ch2) enemies real-killed, TTK gates, telegraph dash-out | PASS headless, teleport-staged | `kill_*`/`ttk_*` all PASS; intake probe: passive bruiser HP lost 96 over 40 s, not one-shot |
| Skills per form (3/form), Dawnbrand lock→resonance unlock, 200 ms buffer | PASS unit | `test_shard_forms` 15/1685, `test_combat_kit` 17/149, `test_combat3d` 17/186 |
| Ultimate: self-damage floor 1 HP, enhancements, cooldown doubling, NaN safety | PASS unit (not fired in route walk) | same three suites above |
| Gate 1A form scope (Dual Blades + Dawnbrand only, Form hidden) | **FAIL / unreconciled** — 3 forms integrated and fightable headless; scope decision CF-1 still open per GATE1A audit G4. Not a code crash; fixer/coordinator decision. | combat log (sword/scythe kills) + audit |
| Shrine/sanctuary rest (heal/save via registry), sanctuary discovery/fast-travel logic | PASS unit/integration; **in-route touch interact NOT RUN** | `test_main_integration` 8/95, `test_save_game` 14/78 |
| Save/load: round-trip, slots, corrupt/hostile sanitise, flag persistence | PASS unit; **real user save in route NOT RUN** (persist off by design) | `test_save_game` 14/78, `test_save01_slots` 8/104 |
| Death/respawn at sanctuary, ult-debt clear, no-save restore | PASS unit/integration | `test_save02_main_death` 3/34, `test_main_integration` 8/95 |
| Fresh-player / uncoached playtest | NOT RUN | — |
| Device (POCO) FPS/thermal/install, APK BUILT | NOT RUN (no APK built/sent) | — |
| Touch controls on device, safe-area | NOT RUN | — |
| Listening / audio verdict | NOT RUN | — |
| Neonyne visual/look verdict | NOT RUN | — |

Targeted Autowork total: **108 tests / 3,070 passing asserts / 0 failing** across the
12 files above (full suite not rerun by this lane; truth lane owns that).

## Blockers / friction for fixer lane (precise)

1. **Cold-cache import exceeds tooling timeouts.** First playthrough attempt on a tree
   without `game/.godot/global_script_class_cache.cfg` failed immediately:
   `SCRIPT ERROR: Parse Error: Could not find type "Main3D"` (`tools/playthrough_ch1_3d.gd`,
   log `01-…` was overwritten by the successful rerun; error reproduced in lane transcript).
   `--import` then timed out at 300 s (`logs/00-import.log`, exit 124, ~44% reimport)
   under parallel-lane CPU contention; a concurrent lane's 600 s import also ran long.
   `game/tools/run_blazium.sh` (import timeout 300) and `proof_ladder.sh` (600) will
   false-FAIL on cold cache. Fixer: raise/parameterise import timeout or pre-warm cache;
   document that playthrough requires a prior import.
2. **Moving tree** (see caveat): six game scripts changed by other lanes mid-run.
   Frozen-tree rerun needed for citable evidence.
3. **In-route gaps by design:** boss combat, dialogue reading/choices via UI, shrine
   touch-interact, and real save/load are not exercised by the route walk — covered
   only by the separate combat tool (teleport-staged) and unit suites.

## Logs

`logs/00-env.txt`, `logs/00-import.log` (timeout, see blocker 1),
`logs/01-playthrough_ch1_3d.log`, `logs/02-combat_balance.log`,
`logs/03-*.log` / `04-*.log` / `05-*.log` (targeted Autowork files).

Commands (from `game/`):
`blazium --headless --path . -s tools/playthrough_ch1_3d.gd`;
`blazium --headless --path . -s tools/combat_balance_playthrough.gd`;
`blazium --headless --path . --aw-file=res://tests/gdscript/<file>.gd`.

## Cleanup / git status

Removed 63 untracked `*.import` files generated by the import attempts and one
generated `.uid`. `game/.godot/` is gitignored (`game/.gitignore:2`) and was **left in
place deliberately**: other lanes were actively running Blazium against this tree and
cold re-import exceeds 300–600 s; deleting the shared cache would break parallel work.
It contributes no git dirt. Final `git status --porcelain` in lane report.
