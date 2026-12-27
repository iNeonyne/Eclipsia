# Eclipsia — using Blazium's strengths properly (audit + migration tickets)

> **Engine (canon §34, Neonyne 2026-12-27): Blazium Engine 0.9.149
> + GDScript, used fully** — MIT Godot fork on the Godot 4.8 line
> (latest stable 2026-12-26), superseding same-day Godot 4.8 (§33,
> history) and Unity. No account/royalty; `--headless` automation;
> Android export needs matching Blazium templates, never Godot
> templates. This audit was performed under Godot 4.8 earlier the
> same day (counts/evidence below are that snapshot, i.e. history);
> Blazium inherits the Godot-family feature surface named here, but
> every ticket/proof must be re-run/re-earned in Blazium, NOT
> inherited. Gate 1A 0/2, Chapter 1 not ready, device NOT RUN.
> Renamed from `GODOT-STRENGTHS.md` 2026-12-27.

Audit date: 2026-12-27 (snapshot ~05:28 UTC; integrator was running in
parallel, so counts are of the tree at audit time and may drift by a few
lines). Scope: `project.godot`, `scenes/`, `scripts/*.gd`, `tools/`,
`export_presets.cfg`. This doc only — no code was changed for it.

Engine baseline (already correct, keep; re-verify in Blazium): Blazium Engine 0.9.149 (Godot 4.8 line),
GDScript only, no addons, Compatibility renderer
(`gl_compatibility` + `gl_compatibility` mobile), 1280×720
`canvas_items`/`expand` stretch, nearest canvas texture filter,
`import_etc2_astc=true`, MSAA 2D off, 60 Hz physics + physics
interpolation, `run/max_fps=120`, landscape, InputMap actions defined in
`project.godot` (opens unchanged in Blazium; `project.blazium` conversion is a toolchain step; 13 actions incl. `skill_2/3`, `form_switch`, `ultimate`).

## Verdict in one paragraph

The code is **excellent typed GDScript wrapped around an almost entirely
code-built game**. Typing, signals, `_physics_process` discipline,
y-sort, and the headless autotest are genuinely engine-native (Godot-family) and above
average. But the things this engine family is *for* — scenes as reusable node trees,
`TileMapLayer` + `TileSet`, `AnimationPlayer`/`AnimatedSprite2D`,
particles, 2D lights, shaders, custom `Resource`s, threaded loading,
groups, named physics layers — are at **zero usage**. One 7-line scene
instantiates one 974-line `main.gd` that builds the world, actors, HUD
wiring, props, blockers and ground painting in code, and six `_draw()`
overrides repaint procedural shapes every frame. That was the right
bootstrap for an agents-only, no-manual-editor pipeline (it runs with no
assets and is fully headless-testable), but it is now the ceiling:
every new area/enemy/prop multiplies `main.gd`, nothing is inspectable
or reusable as a scene, ground can't be authored/streamed as tiles, and
animation/VFX/lighting have no native home. The migration below is
ranked so each ticket pays for the next; none of it requires giving up
headless/agent operation — `.tscn`/`.tres` are text and diffable.

## Evidence (grep counts, scripts/*.gd unless stated)

11 scripts, 4,057 lines. Per file: main 974, elyra 547, shard_forms 477,
corrupted_remnant 452, dialogue 400, save_game 347, touch_controls 249,
hud 210, sanctuary 150, autotest 148, camera_rig 103.

### Already engine-native (keep, don't regress; re-verify in Blazium)

| Strength | Evidence |
|---|---|
| Typed GDScript | 217 funcs, **215 with `->` return type** (rest are multiline signatures); **198/198 func args typed**; 552 vars, **141 explicit `: Type` + 411 inferred `:=`, 0 untyped `=`**; 35 `Array[T]`; 9/11 scripts have `class_name`; 3 enums; 98 consts; 62 `&"StringName"` literals |
| Signals over polling/coupling | 30 signal declarations (26 with typed params), 42 `.emit(`, 20 `.connect(` (callable refs + `bind` + 2 lambdas), 0 string-based `emit_signal` |
| Physics discipline | 4 `_physics_process` (elyra, remnant, camera, main) vs 7 `_process`; movement via `CharacterBody2D.velocity` + `move_and_slide()` (2 call sites, both actors); camera deliberately on physics tick with interpolation (camera_rig.gd:56) |
| Y-sort | `y_sort_enabled` in main.tscn + 11 code sites (world, elyra, boss, sanctuary, prop holders); `z_index` used sparingly (6: telegraph −1, shadow −1, shards +1, label 30); CanvasLayer stack HUD 10 / touch 20 / dialogue 30 |
| Headless testing | `tools/run_headless.sh` (`--headless --import`, `-- --autotest`, `--quit-after N`, `--export-debug`); autotest.gd 17 `_check` calls awaiting `physics_frame`, exit 0/1; main.gd `--greybox-check` 16 `check.call` structural checks; save/dialogue self-validation |
| Input | InputMap actions + 200 ms buffer in elyra.gd; touch emits the same action names via signal; `emulate_touch_from_mouse=true` for desktop |
| Data/save | Versioned JSON save with atomic write/.bak/migration (save_game.gd, 13 `FileAccess`, `user://`); dialogue JSON validated at load; `ResourceLoader.exists()` guard before every texture `load()` (5 sites) so the game runs asset-less |
| Deferred safety | 7 `call_deferred`, 10 `await`, 4 `queue_free`, `top_level` camera, `process_mode` touched once (pause during dialogue) |

### Absent (count = 0) — the migration surface

| Engine strength | Count | What happens instead today |
|---|---|---|
| Scenes (`.tscn`) | **1 file, 7 lines** (single Node2D + main.gd) | 63 `.new()` constructions, 50 `add_child(`; `preload` loads **scripts** (10), never scenes; `PackedScene`/`instantiate()` 0 |
| `@export` / `@onready` / `@tool` | 0 / 0 / 0 | All tuning is consts; all node refs are code-created vars; nothing inspector-editable, no editor-time preview |
| `TileMapLayer` / `TileSet` (`.tres`) | 0 / 0 (0 `.tres` in project) | Ground is `main._draw()` polygons/rects (30 `draw_` calls in main.gd) + code-placed prop sprites; 115 PNGs incl. a full `assets/tiles/` set are not tiles yet |
| `AnimationPlayer` / `AnimatedSprite2D` / `AnimationTree` / `Tween` | 0 / 0 / 0 / 0 | Animation is manual timers + `_process` + `queue_redraw()` (14 sites; sanctuary/shard_forms/elyra/remnant redraw **every frame unconditionally**); 6 `_draw()` overrides, 67 `draw_*` calls total |
| `GPUParticles2D` / `CPUParticles2D` | 0 / 0 | Shard orbit, dash ghosts, pulses are hand-drawn in `_draw()` |
| `PointLight2D` / `CanvasModulate` / `LightOccluder2D` | 0 / 0 / 0 | Mood is clear colour + flat `Color` constants; no sanctuary glow, no corruption light, no day/night hook |
| Shaders (`.gdshader`, `ShaderMaterial`) | 0 | Hit-flash/pulse/telegraph fill are CPU colour math + redraws |
| Custom `Resource` data | 0 | Balance/dialogue/save state are untyped `Dictionary` (97 mentions, 76 `.get("…")` string-key lookups, 0 `Dictionary[K,V]`); form kits, enemy stats, sanctuary defs live in code consts/dicts |
| Threaded loading | `load_threaded_*` 0 | Synchronous `load()` ×5 behind `exists()`; fine for one area, a hitch per area/texture set at open-world scale |
| Groups | `add_to_group`/`get_nodes_in_group`/`is_in_group` 0 | Main keeps typed arrays (`enemies`, `sanctuaries`) and mediates everything; combat is distance/arc math in main, not areas |
| `Area2D` | 0 | No hit/hurt boxes, interact zones, or triggers as physics objects; sanctuary range + strike arcs are manual geometry (correct shapes, but re-implemented) |
| Named physics layers | no `[layer_names]`, `collision_layer/mask` 0 | Everything is layer 1 / mask 1: player, enemies, props, barriers all collide with everything; filtering is impossible until named |
| Autoloads | 0 | Save/dialogue/HUD are Main-owned children reached via `main.get("…")` string lookups in autotest; no global services (also no god-object — see "not to copy") |
| `Performance` monitors | 0 | HUD debug overlay shows FPS + derived frame ms + physics frame count only (hud.gd:128); no draw calls, object count, process/physics ms, memory |
| Audio nodes | `AudioStreamPlayer`/`AudioServer` 0 | No audio yet at all (known gap; native home is players + buses, ticket G9) |
| `VisibleOnScreenNotifier2D`, `NavigationAgent2D`, `RayCast2D` | 0 | No culling/streaming hooks, no nav (chase is straight-line steering), no LOS checks |
| Warnings-as-errors | no `[debug] gdscript/warnings` in project.godot | Typing discipline is by convention; nothing stops an untyped regression landing |

Weak-typing residue worth naming: returns of bare `Dictionary`/`Array`
(dialogue ×6, save_game ×10, shard_forms `form_data()`, main
`_seen_dialogue()`), and autotest reaching into privates via
`main.get("elyra")`, `touch.get("_enabled")`, `hud.get("_form_label")`.
Fine today; both are symptoms of "no scenes, no Resources, Main owns all".

## Ranked migration tickets

Order = leverage ÷ risk. Each keeps `--autotest`/`--greybox-check`
green and headless; makers ≠ QC as usual. Effort: S ≤ half day,
M ≈ 1–2 days, L ≈ multi-day (agent time, incl. tests).

### G1 — Named physics layers + Area2D hit/hurt/interact (S–M) — do first
Everything on layer 1 is the single most expensive habit to unwind later
(every body added before this needs revisiting). Add `[layer_names]`
2d_physics: 1 world, 2 player_body, 3 enemy_body, 4 player_hit,
5 enemy_hit, 6 interact, 7 sanctuary. Set layer/mask on the 7 existing
`CollisionShape2D` sites; convert strike arcs + sanctuary range to
`Area2D` + `CollisionShape2D` (sector = `CollisionPolygon2D` from the
existing `_make_attack_shape` points, so drawn = strike stays literally
true) with `body_entered`/`area_entered` signals. Keep manual arc math
as the autotest oracle during transition. Acceptance: autotest +
greybox pass; a prop blocker no longer collides with enemy hit areas;
layer table documented in this file's successor/README.

### G2 — Scene-ify actors and UI, keep code as behaviour (M)
One `.tscn` per existing class: `elyra.tscn`, `corrupted_remnant.tscn`,
`sanctuary.tscn`, `hud.tscn`, `touch_controls.tscn`, `dialogue.tscn`,
each with its script on the root and static children (CollisionShape2D,
Sprite2D, CanvasLayer contents, labels/buttons) authored in the scene;
dynamic parts (choice buttons, cooldown bars) stay code-built inside
them. Main `preload`s PackedScenes and `instantiate()`s. This is the
core engine strength — composition + reuse + inspector visibility — and
it deletes most of the 63 `.new()`/50 `add_child` and the
`main.get("…")` string lookups (typed `@onready var x: Elyra = $Elyra`
or unique-name `%Elyra`). `.tscn` is text: agents can author/review it
headless, `--import` validates it. Acceptance: main.gd shrinks ≥25%;
zero `get("…")` for own children; autotest unchanged-green.
Do **not** scene-ify procedurally-generated greybox props yet (G3/G4
replace them).

### G3 — TileMapLayer ground (M–L) — replaces `_draw()` ground
Author a `TileSet` `.tres` (isometric/dimetric tile shape matching the
locked projection, physics layer for blockers, y-sort origin per tile)
from `assets/tiles/`; ground = 2–3 `TileMapLayer`s (ground, road/detail,
corruption overlay) under the y-sorted world; props that must sort with
actors stay Sprite2D scenes (G2 pattern), flat ground props become tiles
or `TileMapLayer` scene-collection tiles. Deletes main's
`_draw_road/_draw_corruption_pools/_draw_border_bands` repaint cost,
gives batching (one draw per layer/atlas vs per-shape canvas items),
terrain autotiling for organic transitions, and — critically for the
open-world direction — a streamable unit (G6). Acceptance: greybox
visual parity screenshot (when Neonyne asks), draw calls in debug
overlay (G7) drop, `--greybox-check` updated to assert tile cells
instead of draw state. Watch: pixel-art tiles + `canvas_items` stretch
can seam at fractional zoom — keep nearest filter (already), consider
`rendering/textures/canvas_textures/default_texture_filter` per-texture
overrides only where needed, and test at 120 Hz panel resolutions.

### G4 — AnimationPlayer/AnimatedSprite2D + Tween, kill per-frame redraw (M)
Elyra/remnant frame animation → `AnimatedSprite2D` + `SpriteFrames`
`.tres` (16-dir atlas rows already exist) or `AnimationPlayer` tracks
over a Sprite2D if squash/flash/shard timing must sync; sanctuary pulse,
telegraph fill, dash ghosts, HUD messages → `Tween`/`AnimationPlayer`.
Goal: `_process` + `queue_redraw()` only where truly continuous
(shard orbit), `set_process(false)` when idle/dead/off-screen.
`_draw()` remains only for telegraphs/debug (shape-truth) — that's a
legitimate Blazium use. Acceptance: no unconditional per-frame
`queue_redraw` in sanctuary/elyra/remnant; process ms in overlay (G7)
measured before/after.

### G5 — Custom Resources for data, typed dictionaries where JSON stays (M)
`class_name FormData extends Resource`, `EnemyData`, `SanctuaryData`,
`SkillData` as `.tres` under `data/`; `@export` fields replace const
clusters and `form_data()` Dictionary archaeology. Dialogue/save stay
JSON (authoring + versioning reasons are sound) but get typed wrappers:
parse once into typed arrays/objects at load, so the 76 `.get("…")`
string lookups collapse to the loader boundary. Also flip on
`debug/gdscript/warnings/untyped_declaration` etc. as warnings now,
errors once clean — protects the 100%-typed-args record mechanically.
Acceptance: balance tweak = edit `.tres`, no code change; warnings
clean headless.

### G6 — Threaded streaming for areas (M, before second area exists)
`ResourceLoader.load_threaded_request()` + `load_threaded_get_status()`
poll in a small `AreaStreamer` (autoload candidate, G8) for
PackedScene areas + their textures; `CACHE_MODE_REUSE` for shared
atlases. Sanctuary-to-sanctuary travel already exists as teleport —
make it the loading boundary (fade via CanvasLayer + Tween, G4) so the
open world never hitches on synchronous `load()`. Acceptance: headless
test loads a dummy second area threaded and asserts status transitions;
no `load()` of textures on the gameplay path.

### G7 — Performance monitors + profiler habit (S)
Extend HUD debug overlay with `Performance.get_monitor()`:
`TIME_FPS`, `TIME_PROCESS`, `TIME_PHYSICS_PROCESS`,
`RENDER_TOTAL_DRAW_CALLS_IN_FRAME`, `RENDER_TOTAL_OBJECTS_IN_FRAME`,
`OBJECT_COUNT`, `MEMORY_STATIC`. Add a `--perf-check` headless mode
(fixed frames, prints monitors, optional budget assert) beside
`--autotest`; document remote-debug/profiler use against a debug APK
(editor Profiler + Monitors tabs) for device truth — headless numbers
are CPU-logic only, never device FPS proof. This is the evidence base
every other ticket's "faster" claim needs, esp. 120 FPS target.

### G8 — Autoloads, sparingly (S, after G2/G6)
Exactly the cross-scene services: `Save` (save_game), `Dialogue`
(data + state, box stays a scene), maybe `AreaStreamer` (G6) and an
`Audio` bus owner (G9). Not gameplay state, not a `GameManager`
god-object — Main/area scenes keep owning actors and mediation.
Acceptance: autotest drops `main.get("save_game")` etc.

### G9 — Particles, lights, shaders — Compatibility-budgeted (M)
Native VFX home, with mobile Compatibility limits respected (below):
`GPUParticles2D` for shard trails/corruption motes/sanctuary sparkle
(small counts, one-shot bursts pooled by reuse — `restart()`, not
instantiate-per-hit), `CPUParticles2D` fallback profile for low-end;
`CanvasModulate` for area mood + a few `PointLight2D` (sanctuary,
corruption pools, boss) with shadows **off** by default;
`canvas_item` shaders for hit-flash, telegraph pulse, corruption
shimmer instead of CPU redraw. Acceptance: device frame time on POCO
X6 Pro at 120 Hz cap with lights/particles on vs off (G7 monitors);
no shader uses screen-texture reads in gameplay (see limits).

### G10 — Groups + notifiers for scale-out (S, with G3/G6)
`add_to_group("enemies"/"sanctuaries"/"interactables")` as the
discovery mechanism once areas stream (Main's arrays become per-area);
`VisibleOnScreenNotifier2D` to `set_process(false)`/pause animation
off-screen; `NavigationRegion2D`/`NavigationAgent2D` only when enemy
pathing around props actually fails playtest — straight-line steering
is fine for the battlefield and navmesh baking is real cost.

## Compatibility renderer on mobile — what it means here

- Compatibility (OpenGL ES 3.0-class) is the right call for broad
  Android + 120 FPS: lowest overhead, no Vulkan driver variance. Cost:
  no Forward+ features (SDFGI, volumetric fog, clustered lighting,
  MSAA 3D niceties) — all irrelevant to 2D pixel art. Don't switch
  renderers chasing effects this game doesn't need.
- 2D lights work, but each `PointLight2D` with shadows renders shadow
  maps; keep shadow-casting lights rare/none, prefer baked glow sprites
  + `CanvasModulate` tint. Light count, not light existence, is the
  budget.
- `GPUParticles2D` in Compatibility is supported but heavier per
  particle than Forward+ and lacks some sub-emitter/collision fidelity;
  small counts + `CPUParticles2D` low-end profile is the safe pattern.
  Particle *draw* cost (big soft sprites, overdraw) usually dominates —
  keep textures small, alpha area tight.
- Shaders: `canvas_item` shaders are cheap; `hint_screen_texture`
  (reading the framebuffer) forces a copy and kills tile-based mobile
  GPUs' bandwidth — avoid in gameplay, reserve for rare full-screen
  moments if ever. Prefer `COLOR`/`UV`-only effects.
- Overdraw is the real mobile tax for this art style: full-screen
  translucent `_draw` polygons, stacked CanvasLayers, and big glow
  sprites cost more than draw calls. TileMapLayer batching (G3) +
  tight alpha bounds help more than any renderer switch.
- ETC2/ASTC import is already on; as atlases grow, set per-texture
  compression/mipmaps deliberately (pixel art: nearest, mipmaps only
  where minification shimmer actually shows).

## What NOT to copy from Unity habits

- **No scene-per-screen / DontDestroyOnLoad managers.** Blazium scenes
  compose; autoloads are for true services only (G8). A `GameManager`
  singleton owning actors is how Main got to 974 lines — don't formalise it.
- **No prefab-variant thinking.** Blazium's answer is scene inheritance /
  instanced scenes with exported overrides + Resources (G2/G5), not
  deep variant trees.
- **No Update()-everything.** `_process` is render-frame; gameplay on
  `_physics_process`, visuals on AnimationPlayer/Tween/signals, idle
  nodes `set_process(false)`. Current 4-physics/7-process split is
  close; G4 finishes it.
- **No stringly-typed wiring** (`GetComponent("…")`, tag strings,
  `SendMessage`): typed signals (already good), groups with
  `StringName`, `@onready`/`%UniqueName` refs. The `main.get("…")`
  autotest lookups are the last of this — G2/G8 remove them.
- **No ScriptableObject envy / no JSON-for-everything either:**
  Resources are Blazium's data asset (G5); JSON stays only where
  authoring/versioning genuinely wins (dialogue, save).
- **No Addressables-scale streaming machinery** for a 2D game:
  `load_threaded_request` + area scenes (G6) is the whole answer;
  don't build a bundle/catalog system.
- **No Animator-state-machine maximalism:** AnimationPlayer +
  code-driven state (already the pattern in remnant/elyra) beats an
  AnimationTree graph until blend complexity demands it.
- **No physics for everything:** manual arc/distance math was correct
  for telegraph truth; Area2D (G1) is for filtering/signals, not to
  simulate what geometry already decides. Keep drawn = strike.
- **No editor-only workflow:** everything above stays text-authorable
  and headless-verifiable (`--import`, autotest, greybox/perf checks).
  If a migration step can't be proven headless, it's the wrong step
  for this studio.

## Already-right list (protect in review)

Typed-everything GDScript; signal-first wiring; physics-tick camera +
interpolation; y-sort with foot-pivot discipline; CanvasLayer UI stack;
InputMap + buffered actions shared by touch/keyboard; asset-optional
boot via `ResourceLoader.exists()`; versioned save with migration;
deterministic headless autotest + greybox check with real exit codes;
Compatibility + nearest + ETC2/ASTC + MSAA-off mobile settings;
no addons, no C#, no GDExtension — nothing to licence or break.
