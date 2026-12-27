# Blazium reuse audit — 2D slice → 3D isometric mobile (2026-12-27)

Playbooks used: 50 isometric design, 01 Godot 3D isometric, 40 coding architecture (via find_playbook.py).
Scope: audit only, nothing deleted. Deleting 2D now would break the only playable/tested slice before
3D greybox replacements exist; deletion happens per-system as its 3D replacement passes tests.

## Headline

- Project today: 41 GDScript files, 17,289 lines; 13 scenes, all Node2D-rooted; **zero 3D files**
  (no .glb/.gltf/.blend in project — models so far live outside it).
- Code splits in near-thirds: **keep 4,798 lines / adapt 6,156 / delete-rewrite 5,774** (+561 test harness).
- Assets 188 MB: world 158 MB 2D PNG (1,175 PNG total), characters 13 MB, audio 14 MB, UI 4.2 MB.
- So: systems/story/UI/audio carry over; world/actors/camera/presentation are rebuilt in 3D.
  Chapter 1 cannot ship from this tree as-is; it is a systems donor + reference, not a base scene.

## KEEP as-is (dimension-free, 13 files, 4,798 lines)

| System | File | Why it survives |
|---|---|---|
| Save | scripts/save_game.gd (714) | Versioned JSON, atomic write, migration, stable IDs — no spatial types except 6 Vector2 refs to check |
| Dialogue | scripts/dialogue.gd (615) + data/*.json | CanvasLayer/Control UI, text data unchanged; portraits stay 2D UI |
| Quest | scripts/quest_second_bowl.gd (354) | Pure functions over save state, no nodes |
| Audio | scripts/audio/audio_wiring.gd (669) + assets/audio 14 MB/111 files | Buses/pool/ducking dimension-free; listening still NOT RUN |
| HUD | scripts/hud.gd (779) | CanvasLayer; rebind signals to 3D Elyra, layout/safe-area logic kept |
| Touch | scripts/touch_controls.gd (321) | Joystick+buttons, safe area, ≥64dp — mobile core, keep; aim semantics adapt |
| UI kit/journal/registry/touch policy/portrait overlay | scripts/ui/*.gd (124+124+254+199+232) | Control/RefCounted only |
| Streaming core | scripts/world/resource_streaming.gd (396) | Pure cell decisions; cell size px→metres, grid stays 2D (XZ) |
| Telegraph pool | scripts/telegraph_pool.gd (30) | Pooling pattern; pooled node type changes |
| Data | data/ dialogue/quest/portraits JSON | Story content, dimension-free |
| UI assets | assets/ui 4.2 MB (icons/portraits/panels) | 2D UI in a 3D game is normal; icon audit per Playbook 51 still owed |
| Export | export_presets.cfg Android arm64, com.eclipsia.game | Keep; target SDK/API 36 work per Playbook 35 later |
| Input actions | project.godot [input] | Actions kept; keyboard is dev-only, touch is primary |

## ADAPT — keep logic/numbers, replace 2D presentation (13 files, 6,156 lines)

- **Shard forms + combat kit** (shard_forms.gd 932 + combat/combat_kit.gd 472): cooldowns, unlocks,
  skill behaviour, damage contract, 12-shard identity law all keep. `_draw`/Vector2 layouts →
  12 MeshInstance3D shards on orbit pivots, layouts become Vector3 arrangements. Highest-value adapt.
- **Telegraphs** (telegraph.gd 493 + manager 311 + director 243): caps (≤3, ≤6 enemies), 0.45 s floor,
  pooling, boss 66/33 keep. Drawn shapes → flat decal meshes on ground plane; shape=strike-shape
  becomes mesh=hitbox (Area3D/CylinderShape3D etc.). Canvas shader danger_telegraph → spatial shader.
- **Elyra** (elyra.gd 778): HP/cooldown/form signals, dash/buffer logic keep; CharacterBody2D+
  AnimatedSprite2D → CharacterBody3D + rigged model + AnimationPlayer; screen-relative movement
  mapping is new (Playbook 50).
- **Corrupted remnant** (531): AI/state/damage keep; body/telegraph presentation → 3D.
- **Sanctuary** (182), **NPC trigger** (236): interact logic keep; Area2D→Area3D, draw→model+prompt
  (Playbook 42 interaction).
- **Combat VFX** (1,043): timing/cue logic salvageable; Vector2 drawing → GPUParticles3D/meshes/shaders.
  Expect heavy rewrite; treat as reference, not port.
- **West layout** (west_layout.gd 558): town layout data (positions/relationships) converts px→metres
  as greybox starting point; verify against Playbook 06, do not inherit grid mistakes blindly.
- **Streaming coordinator** (81): player ref Node2D→Node3D, position XZ.
- **Cast catalog** (309): cast data keep; sprite paths → model/portrait paths.

## DELETE / REWRITE — 2D world, integrator, demos (13 files, 5,774 lines)

- **main.gd (1,836)**: Node2D integrator, 184 Vector2 refs, 16 _draw. Rewrite as Node3D integrator;
  salvage wiring order/signal contracts only. This is the single biggest rewrite.
- **camera_rig.gd (104)**: Camera2D → new Camera3D iso rig (pitch A/B −30° vs −35.264°, Playbook 50).
- **west_world.gd (986), briarford_small_area.gd (779), briarford_cast_combat.gd (761)**:
  2D world assembly/y-sort/TileMap-era placement. Replace with 3D greybox→models. SHOW_WORLD_ASSETS
  already false. Salvage spawn/quest placement data into layout data before deleting.
- **Demos/tests scenes**: demo_town, living_world_demo (ditched by Neonyne — delete first),
  benchmark_scene, briarford_house_tree_test, combat_arena (salvage arena test logic), all 13 .tscn
  are Node2D-rooted; new 3D scenes replace them.
- **asset_manifest.gd (418)**: 2D sprite manifest → new 3D asset pipeline manifest (Playbook 41).
- **Capture tools** (tools/capture_*.gd, anchor/world capture): 2D captures; replace with 3D
  renderer capture rig. run_blazium.sh/proof_ladder/asset_validator patterns keep, retarget.
- **addons/pixel_light_2d**: 2D lighting, remove from project.godot plugins; 3D uses baked +
  few real lights (Playbooks 24/52). Licence record stays in docs history.
- **shaders/*.gdshader (7)**: all canvas_item. Concepts (telegraph, corruption, wind sway, shard
  trail) re-authored as spatial shaders; files deleted after replacements.
- **assets/world 158 MB + assets/characters 13 MB PNG**: not shippable in 3D build. Keep as
  reference/palette/texture-source outside the export (exclude from export or move out of project
  once 3D kit exists); do not delete unique art without Neonyne naming it. Elyra sprites = identity
  reference for the 3D model, not in-game.

## Project config changes needed (P0)

- renderer gl_compatibility → bake-off Mobile Vulkan vs Compatibility (Playbook 52), not assumed.
- Remove pixel_light_2d plugin; add 3D physics layers, msaa_3d decision, texture filter/mip policy
  for pixel textures; stretch canvas_items stays for UI.
- max_fps 120 → 60 design target, 90/120 gated modes (Playbook 29).

## Tests

- Keep: save, quest, dialogue coverage, audio, HUD, UI kit, streaming, portrait tests.
- Rewrite: combat kit/telegraph/VFX (logic asserts port, node types change), playthrough (52 checks
  re-authored against 3D greybox), autotest harness adapt.
- Delete: elyra_spriteframes, world_assembly, pixellight test.

## Deletion order (safe sequence)

1. living_world_demo (ditched) + demo/benchmark/house-tree scenes — after greybox scene exists.
2. pixel_light_2d + canvas shaders — when 3D lighting/telegraph shader lands.
3. west_world/small_area/cast_combat/main 2D — when 3D integrator + greybox pass playthrough.
4. assets/world+characters out of export — when 3D kit covers Briarford; art files themselves
   only deleted if Neonyne names them.
Each deletion: reference-check (grep preloads), tests green before/after, reported in digest.
