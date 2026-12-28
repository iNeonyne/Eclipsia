# P0-AUD-01 — Reuse audit of 2D-era systems (verified)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Lead: Coordinator/Audit (role 01). Playbooks: 09, 10, 40 (§0, §1, §4.8–4.9,
§5–6 proof ladder), roadmap `03-ROADMAP-P0-P1.md` §2.2, ticket P0-AUD-01.
Lock: 3D isometric, pixel textures, mobile-only Android, Blazium
0.9.149/GDScript, Blender. Chapter 1 not ready, Gate 1A 0/2 — unchanged by
this audit. No publish/spend/canon edits. Project touched read-only.

## Snapshot + concurrency (read first)

- Snapshot 1: **2026-12-27T15:47:43Z** (18:47 Asia/Damascus): 5,472 files
  incl. `.godot/` cache; 2,859 excluding it. `snapshot1.json`.
- **Tree changed under the audit.** A concurrent agent deleted non-reusable
  2D material during the run: by 15:52Z `scripts/main.gd`, `camera_rig.gd`,
  demos, world assembly, canvas shaders, `pixel_light_2d`, capture tools
  were gone. Final diff 16:01Z: **115 files deleted, 1 added**
  (`docs/DELETION_2D_2026-12-27.md`), stable between 15:52Z and 16:01Z.
  `snapshot-final-diff.json`. Also edited in place: `scenes/main.tscn` is
  now an empty `Node3D` root, `run/max_fps` 120→60, pixel-light plugin
  removed from `project.godot`; renderer still `gl_compatibility`.
- Consequence: verdicts below audit the **pre-deletion snapshot** (copied
  to isolated scratch at 15:48Z for run evidence). The live tree is now a
  **donor library with no integrator** — kept systems are orphaned until a
  Node3D `Main` wires them. Live-tree tests: **NOT RUN** (running them
  would write `.godot/` cache into the shared tree; also autotest/
  playthrough reference the deleted integrator/world). The deletion owner
  / QC must re-run on the frozen post-deletion tree.

## Run evidence (scratch copy of snapshot, shared tree untouched)

Engine `0.9.149.release (4.8.dev.blazium).60a2daaec`, headless, isolated
`HOME`. Logs in this directory.

| Check | Result |
|---|---|
| Fresh `--import` (no cache) | **FAIL/timeout**: exit 124 at 300 s, 41% — 1,175 PNGs reimport. Fresh-checkout import is slow; budget for it, don't discover it at a gate. |
| `--import` with copied cache | ✅ PASS exit 0, 0 SCRIPT ERROR (`import2.log`) |
| Autowork `tests/gdscript` | ✅ **215 tests, 6,110 passing asserts, 0 failing**, exit 0 (`autowork2.log`); 34 orphaned objects (warning-grade, pre-existing) |
| Playthrough harness | ✅ **52 checks, PLAYTHROUGH PASS**, exit 0 (`playthrough.log`) |
| Main-scene smoke `--quit-after 180` | ✅ exit 0, 0 SCRIPT ERROR (`smoke.log`) |
| Device / touch feel / listening / visual | ⏳ NOT RUN (Neonyne gates; headless ≠ device) |

First Autowork attempt (183 tests, 7 failing) was **contaminated**: the
copied `.godot` class cache post-dated the concurrent deletion, so
`CameraRig`/`BriarfordCastCombat`/`WorldAssetManifest` were missing from
the cache while present in scratch code. Re-import in scratch fixed it;
the clean 215/6,110 run supersedes it. Lesson recorded, not hidden:
class-cache state must match the tree being tested (playbook 40 §6.1).

Proof rung reached (playbook 40 §6.3): **P4** for the 2D snapshot
(import + unit/scene + assembled playthrough). This proves the donor
systems work as built in 2D; it does **not** prove any of them in a 3D
scene — no 3D scene exists yet (zero `.glb/.gltf/.blend/.fbx` in project,
zero `Node3D`/`Camera3D`/`CharacterBody3D` in scripts; only Vector3 use
is particle internals in `combat_vfx.gd:827-895`).

## Inventory (snapshot, verified against existing audit)

- `scripts/`: **41 files, 17,289 lines** — existing audit exact.
  Whole project: 87 `.gd`, 22,897 lines (tests 22/3,800, tools 16/691,
  addons 6/1,007, +2 scene/asset scripts).
- Scenes: **11** `.tscn` (10 Node2D-rooted + 1 Control UI test) —
  existing audit said 13; corrected. All 10 Node2D scenes were in the
  concurrent deletion.
- Assets: 188 MB (`du`): world 158 MB, characters 13 MB, audio 14 MB
  (111 audio files: 98 wav + 13 ogg), UI 4.2 MB (252 PNG; 1,175 PNG total).
- Script base classes: 14 Node2D, 10 RefCounted, 6 Node, 3 CanvasLayer,
  2 CharacterBody2D, 2 SceneTree, 1 each Area2D/Camera2D/Control/ShardForms.
- Existing audit arithmetic verified: keep 4,798 + adapt 6,156 +
  delete/rewrite 5,774 + test harness 561 = 17,289. Its verdicts stand;
  refinements below are per-system coupling + the two corrections above.

## Verdicts per system

| System | Verdict | Files/lines | 2D coupling (named) | Evidence |
|---|---|---|---|---|
| Dialogue | **Keep** | `dialogue.gd` 614 + `data/*.json` (7 files) | CanvasLayer/Control only; 14 Vector2 = panel layout. Portraits stay 2D UI. Integrator owned flags — new Main must re-wire `dialogue_finished/choice_made` | Autowork dialogue/writer tests in 215 PASS; playthrough dialogue chain PASS |
| Quest | **Keep** | `quest_second_bowl.gd` 353 | None: RefCounted, pure functions over save dict, 0 Vector2 | `test_second_bowl_quest` 11 tests PASS; playthrough Second Bowl arc PASS |
| UI/HUD | **Adapt** (small) | `hud.gd` 778 + `ui/ui_kit` 123, `journal_codex` 123, `portrait_dialogue_overlay` 231, `dialogue_trigger_registry` 253 | CanvasLayer kept, but `bind(elyra: Elyra)` type-couples HUD to 2D Elyra (`hud.gd:374`), reads `elyra.position/facing_index/forms` (debug/cooldowns). Rebind to 3D Elyra signals + snapshot (playbook 40 §4.9); safe-area/layout logic kept. `cast_catalog.gd` 308 Adapt: data kept, SpriteFrames paths → model/portrait paths. `npc_dialogue_trigger.gd` 235 Adapt: Area2D→Area3D, sprite/prompt → model+prompt, distance logic kept | `test_hud` 6, `test_ui_kit` 4, `test_portrait_overlay` 13 PASS (2D form) |
| Touch | **Keep** (+aim adapt) | `touch_controls.gd` 320 + `ui/touch_target_policy.gd` 198 | Control; 37 Vector2 are screen-space (correct in 3D game). `joystick_vector` semantics must become camera-relative in movement code, not here. Multi-touch per index, focus-loss release already in | Policy tests in suite PASS; **device feel NOT RUN** — P1-TCH-01 |
| Audio | **Keep** | `audio/audio_wiring.gd` 668 + 111 files/14 MB | None spatial: Node, buses/pool/ducking, non-positional players. 3D positional audio (AudioStreamPlayer3D) is new work if wanted, not a port blocker | `test_audio_wiring` 11 PASS headless (Dummy audio); **listening NOT RUN** (Neonyne gate) |
| Save | **Keep** (1 adapt point) | `save_game.gd` 713 | Node, versioned JSON, atomic write/migration. Only coupling: `set_respawn_sanctuary` stores `sanctuary_pos` as Vector2 `[x,y]` (`save_game.gd:522-532`) → store XZ (Vector3 or [x,z]) with migration; sanctuary IDs/deltas/quest state dimension-free | `test_save_game` 14 + `test_save_corpus` 21 PASS |
| Combat / shards | **Adapt** (highest value, heavy) | `shard_forms.gd` 931 + `combat/combat_kit.gd` 471 (extends ShardForms) + `elyra.gd` 777 + `corrupted_remnant.gd` 530 | ShardForms extends Node2D, `_draw` layouts (43 Vector2); Elyra CharacterBody2D + AnimatedSprite2D, signals carry Vector2 origin/facing (`elyra.gd:28-29`), 200 ms buffer kept. Keep: cooldowns/unlocks/damage contract/12-shard law/skill numbers. Replace: presentation → 12 MeshInstance3D shards, CharacterBody3D + rig, camera-relative move. Telegraphs Adapt: `telegraph.gd` 492 + manager 310 + director 242 + pool 29 — caps ≤6/≤3 and 0.45 s floor in data (`telegraph_director.gd:17-19`) keep; drawn-shape=strike-shape (Geometry2D) → ground decal mesh = Area3D hitbox. `combat_vfx.gd` 1,042: **Rewrite** (72 Vector2 drawing; timing/cue logic as reference only) | `test_shard_forms` 15, `test_combat_kit` 18, telegraph/VFX 26 PASS in 2D form; 3D form NOT RUN (no 3D scene) |
| Sanctuary | **Adapt** | `sanctuary.gd` 181 | Node2D, y-sort foot-line origin, `_draw` shrine, CollisionShape2D, Vector2 range/respawn (29 Vector2). Keep: discovered/restore logic + save contract. Replace: Node3D + model + Area3D, respawn Vector3 | Covered via save/playthrough PASS (2D form) |
| Streaming | **Keep core / Adapt shell** | `world/resource_streaming.gd` 395 + `streaming_coordinator.gd` 80 + `tools/resource_streamer.gd` 148 | Core RefCounted pure cell logic (3 Vector2, grid stays 2D = XZ plane); cell size px→metres. Coordinator binds `Node2D` player (`streaming_coordinator.gd` bind/tick) → Node3D XZ. Honest bound already in code: decision loop only, **threaded load/free never proven** — that proof is still owed in 3D (playbook 40 §4.8) | `test_resource_streaming` 13 + coordinator 1 PASS; real streaming NOT RUN |
| World / integrator / camera / demos | **Drop / Rewrite** | `main.gd` 1,835, `west_world` 985, `briarford_small_area` 778, `briarford_cast_combat` 760, `camera_rig` 103, demos, `asset_manifest` 417, capture tools, 7 canvas shaders, `pixel_light_2d` 1,007 | Node2D integrator (172 Vector2), Camera2D, y-sort/sprite assembly, canvas_item shaders | **Already deleted by concurrent agent** (115 files) — matches this verdict. Salvage note: `west_layout.gd` 557 layout data was **kept** by deleter (px→metres greybox input; verify, don't inherit grid). 2D world/character PNGs (171 MB) still in tree: reference/palette only, exclude from export; delete only if Neonyne names them |
| Tests / harness | **Adapt** | tests 22 files/3,800 lines, `autotest.gd` 285, `playthrough_check.gd` 276 | Keep save/quest/dialogue/audio/HUD/UI/streaming tests; rewrite combat/telegraph/VFX node-type asserts; playthrough 52 checks re-author against 3D greybox; spriteframes/world-assembly/pixellight tests already deleted with their systems | 215/6,110 PASS on snapshot (above) |

No **Rewrite** verdict on dialogue/quest/save → per roadmap §2.2, no P1
blocker from reuse. The P1 blockers are the known ones: rig/pipeline,
camera/occlusion, touch-on-device, and now a **new Node3D integrator**
(main.gd rewrite was always required; deletion just made it immediate).

## Acceptance (ticket P0-AUD-01)

| Criterion | Verdict |
|---|---|
| Audit table complete, every system verdict Keep/Adapt/Rewrite/Drop | ✅ PASS (9 systems + world/tests above) |
| Every verdict backed by run/capture or marked NOT RUN | ✅ PASS for 2D snapshot (import/Autowork 215/playthrough 52/smoke); 3D-scene, device, listening, visual explicitly ⏳ NOT RUN |
| No "reuse assumed" rows; 2D coupling named | ✅ PASS (coupling named per row with file/line refs) |
| Project checked read-only, not broken by auditor | ✅ PASS (runs in scratch copy; shared tree only read/rsync-from) |
| Independent QC (roles/11, not auditor) | ⏳ NOT RUN — owed; maker ≠ QC |

## Blockers / follow-ups for coordinator

1. **Live tree has no integrator and untested kept systems.** Next ticket
   must wire kept systems into Node3D Main and re-run Autowork on the
   frozen post-deletion tree; expect test-count floor to drop (deleted
   tests) — record new floor, don't silently accept fewer (playbook 40 §6.2).
2. Fresh-import >300 s: any clean-room verify needs a longer budget or
   cached `.godot/`; also 171 MB 2D PNGs still imported/exported until
   excluded — export-size risk.
3. Renderer still `gl_compatibility`, max_fps now 60: P0-REN-01 bake-off
   still owed before look work.
4. QC (roles/11) verification of this audit owed before P0 exit counts it.

Evidence files: `inventory.json`, `snapshot1.json`,
`snapshot-final-diff.json`, `run-evidence.log`, `import2.log`,
`autowork.log` (contaminated attempt, kept for honesty), `autowork2.log`,
`playthrough.log`, `smoke.log`. Scratch project/home deleted after runs.
