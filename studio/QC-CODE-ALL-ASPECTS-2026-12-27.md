# QC — Code All-Aspects Integration (independent, not maker)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.

Date: 2026-12-27 · Project: `game/ (historical name Eclipsia-Godot)` · Blazium 0.9.149 · Verify-only; no code edits.

## Re-run proof (this QC)
| Aspect | Verdict | Evidence |
|---|---|---|
| Import | PASS | `tools/run_blazium.sh import` exit 0, 0 error/failed lines (adb daemon refusal only) |
| Autowork full | PASS* | exit 0; **259 tests, 5718 passing asserts, 0 failing** (29 files, `tests/gdscript/`) |
| Main headless run | PASS | `run 180` exit 0, no script errors; `BRIARFORD_MODELS placed=57 col_converted=26`. Title gates physics (`main_3d.gd:1187`), so this proves compose/boot, not gameplay |
| Device/APK/listening/visual/playtest | NOT RUN | No device, APK, rendered capture, or human play in this QC |

*Hygiene FAIL inside Autowork exit: 10,524 orphaned objects, 247 ObjectDB instances + RID leaks (18 body/7 area/25 shape/50 mesh…). Asserts pass; leak ownership unproven — do not call the suite clean.

## main_3d wiring spot-checks
| Claim | Verdict | Evidence |
|---|---|---|
| Front-end slots | PASS | Boot title + HUD hidden `main_3d.gd:163-165`; slot_provider + continue/load/new/delete/settings connected `:447-454`; 3 summaries, empty=`saved_at_unix<=0` `:466-478`; new claims slot via `_persist` `:512-523`; delete removes slot/.bak/.tmp `:526-535`; save-and-title `:545-551`. Covered `test_main_integration.gd:154-176` |
| HUD bind | PASS | Scene instanced, 9 signals connected `:324-336`; screen provider + dialogue bind when in-tree `:339-342`; `_bind_hud`→`bind_elyra(player)` + touch full-rect workaround `:356-368`; form/shards/cooldown sync `:633-658`; objective text `:390-404` |
| Combat forms / ult floor | PASS | 3 forms Dual/Sword/Scythe, form-swap `:1088-1092`, HUD row rebind `:689-702`; ult refused at hp≤1, `paid=minf(cost,hp-1.0)`, hp floor 1 by construction `player_proto.gd:272-287`; cost 15%/8s/20s CD `form_kit.gd:71-72`; ult debt noted `:705-712`. Test `:228-232` |
| Death respawn | PASS | `died`→`_on_player_died` `:463`, `SaveGame.respawn_at_sanctuary`, teleport+full HP+ledger discover+persist `:734-758`. Test: hp5+50dmg→MAX_HP at briarford `test_main_integration.gd:179-192` |
| Objective fail | PASS (routing) | Ch2 window→Ch2 machine, else Second Bowl `fail_objective`, retry-in-place, persist only on ok `:763-782`. Note: no-objective case honestly refuses (test `:193-199`); no in-game caller of `fail_current_objective` found in main — routing exists, trigger not wired |
| WorldSystems | PASS | Instanced, `auto_tick=false`, focus/camera paths, chunk/interactable signals `:438-446`; main-driven `update_focus`/ford/surface `:792-835`; sanctuary rest via registry+ledger `:837-880`. Test `:203-216`. Chunk plan is plan-only (`:784-785`), streaming execution not proven in main |
| Audio/VFX dispatch | PASS (dispatch) | Registry+duck: only ultimate/death profiles acquired `:662-671`; events exist in registry (elyra_death/telegraph_boss/shard_assemble… `audio_event_registry.gd:20-34`); VFX pooled spawns exist `vfx_manager.gd:34,135-193`, called on hit/skill/form/ult/telegraph/sanctuary/surface. Audibility/look NOT RUN |
| Systems save round-trip | PASS | progression/inventory/cooking/crafting `to_dict` + recovery `ult_debt` + ledger/interactables in `world_deltas.systems` `:569-591`, restored `:595-630`; survives `SaveGame.validate` (test `:161-176`). Disk slot write itself not exercised by integration test (`persist_enabled=false` seam) |
| Day/night | NOT IMPLEMENTED (as claimed) | Header `:32`; only static Sun in `main.tscn:20`; `light_budget.gd` is budget/validator referencing a future DayNight, no cycle driver wired in main |
| Consumable model | UNDECIDED (as claimed) | `CONSUMABLE_MODEL="undecided"` `balance_tables.gd:13`; field heal refused `recovery.gd:29-33`; recorded in save, not wired `main_3d.gd:33-34,576` |
| Ch2 dialogue gap | CONFIRMED GAP | Quest machine + objective-fail routed `:417,767-769`, but no Ch2 dialogue/zone triggers in main (`:35-37`); `data/dialogue_index.json:32` MISSING, beats `sequence_id null` `data/quests/ch2_cinder_halo.json:89`. Ch2 scene content cannot start from main |

## Defects / risks (file:line)
1. **P2 leak hygiene:** Autowork exit orphans/RID leaks above; owner unknown.
2. **P3 title gating incomplete:** physics gated `:1187`, but `_unhandled_input` interact `:1262-1264` and touch handlers `:1071-1092` are not `game_started`-gated; pre-start input can buffer/interact (spawn is out of Alba range, so impact low, unproven on device).
3. **P3 silent load fallback:** `_on_front_load` `:502-510` ignores `load_slot` ok/errors; corrupt/invalid slot silently becomes default state in that slot.
4. **P3 HUD workaround debt:** touch cluster size-0 fix lives in main `:360-365`, sibling fix owed in `scenes/ui/mobile_hud.gd`; `bind_elyra` there `:135-136` has no null guard (main's `_hud_ready` covers it).
5. **Coverage honesty:** integration tests are off-tree with persist disabled; real slot disk I/O, in-tree title→game, touch, audio output, and rendered VFX are NOT RUN here.

## Readiness (honest)
Code integration claims verified above are substantially true. **Gate 1A: 0/2, not passed. Chapter 1: NOT ready.** This QC adds code-level PASS only; playthrough, visual, device/FPS/touch, listening, and Neonyne verdicts remain NOT RUN, and Ch2 dialogue, day/night, and consumable model remain open by design. Nothing here authorises publish/APK/push.
