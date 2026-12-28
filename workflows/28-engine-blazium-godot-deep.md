# 28 — Engine Deep Dive: Blazium / Godot for 3D Isometric Mobile

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. Verdict in one page; 1. What Blazium is, and the fork risk; 2. Engine architecture agents must internalise; 3. Rendering: the three renderers and the decision; 4. Movement and physics; 5. Navigation `[Sourced]`; 6. Animation and skinning `[Sourced]`; 7. Instancing, LOD, culling `[Sourced]`; 8. Streaming and loading `[Sourced]`; 9. Language: GDScript vs C# vs GDExtension `[Sourced]`. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric**
> (Neonyne, 2026-12-27), **Blazium 0.9.149 + GDScript**, Android mobile-only (no desktop),
> Blender models, pixel-style textures, agents-only development on a headless
> VM, POCO X6 Pro as current test device. Canon/master directive win on
> conflict. Companion files: `01` iso camera/pipeline, `08` mobile
> performance, `11` Godot-vs-Unity choice, `20` save/streaming, `24`
> shader/lighting, `27` QA/playtest. This file is the engine itself: what it
> is, how its systems behave, where it bites, and the rules agents follow.
>
> **Labels:** `[Sourced]` documented fact with source in §16 · `[local]`
> verified in this workspace 2026-12-27 · `[Eclipsia]` proposal/budget to
> validate in-engine/on-device, never quote as proven · `[Verify]` must be
> smoke-tested in the pinned Blazium binary before designing around it,
> because Blazium docs lag the pin (see §1.3).

## 0. Verdict in one page

1. **Stay Blazium 0.9.149 pinned, GDScript, extras off except Autowork.**
   Treat it as "Godot 4.8 + free test framework + optional future
   Steam/Discord", not a platform to build on. Fork value = agent workflow
   (headless, no licence gate); fork risk = small-fork churn, already proven
   by the 0.9.83–142 Android launch-crash trap. Controls: pinning, template
   discipline, device proof, Godot-compatible core code (§1, §13, §14).
2. **Renderer: Mobile (Vulkan) primary `[Eclipsia]`, Compatibility as
   automatic fallback/low tier, Forward+ rejected for Android.** Current
   project is `gl_compatibility` `[local]` — switching now is cheap, [verify-current in `game/project.godot`; do not assert a renderer flip without checking]
   switching after Chapter 1 lighting/VFX lock is a re-light. Decide by the
   benchmark gate in §3.4, not by debate. Do not change the project setting
   without that gate + coordinator decision.
3. **Godot gives strong primitives, not a turnkey open world.** Scene
   composition, CharacterBody3D, navmesh, AnimationTree, MultiMesh,
   visibility ranges, threaded loading are solid. Cell streaming, HLOD
   authoring, spawn policy, crowd/LOD policy and profiling gates are ours
   to build (§5–§8).
4. **60 physics ticks/s + physics interpolation ON `[Eclipsia]`** for both
   60 and 120 FPS modes; frame-rate modes capped (60 default, 120 opt-in),
   dynamic resolution scaling as the thermal lever (§10, §11).
5. **Typed GDScript everywhere; C# rejected, GDExtension only as a profiled
   surgical escape hatch** (§9).
6. **Headless CLI + text files is the agent route. MCP/network editor
   services stay OFF** without security review + explicit Neonyne go
   (master directive) (§12).

---

## 1. What Blazium is, and the fork risk

### 1.1 Identity and versioning `[Sourced]`

- Free open-source 2D/3D engine built on Godot, first commit Oct 2024, MIT,
  no royalty/seat fee/revenue threshold/account. Young, small fork
  (~444 stars at crawl) vs upstream Godot.
- Two non-interchangeable lines: `blazium-dev` = Godot 4.3.2 base, releases
  **0.6.x**; `blazium_4.8` = Godot 4.8 line, releases **0.9.x**, gets new
  modules first. A project opened on one line is not the same project on
  the other; moving to an older Godot base is unsupported.
- Eclipsia pin **0.9.149** `[local]`: binary verified
  `0.9.149.release (4.8.dev.blazium).60a2daaec` at
  `~/workspace/tools/blazium/blazium` (machine-local), matching export templates
  `0.9.149.release` present. Release cadence is commit-level fast
  (0.9.155 already existed at research time) — **newer existing is not a
  reason to upgrade** (§14).
- Same editor/scenes/nodes/GDScript/C# as Godot; matching-Godot tutorials
  and addons mostly apply. Scenes, resources, autoloads, export presets,
  input map carry over; C# uses the same Godot.NET.Sdk; GDExtensions are
  checked against the Godot base version.

### 1.2 What Blazium adds `[Sourced]`

First-party modules Godot does not ship, incl.: JustAMCP (editor MCP
server), Autowork test framework, real-time multi-user editing, Steam,
Discord Social SDK, Microsoft GDK, Twitch/Kick/OBS/YouTube Playables,
SQLite/CSV/INI/ENV/JSON/JWT, Tiled + TrenchBroom importers, GOAP,
experimental Luau, experimental GDScript traits/structs, HTTP
server/RCON/Socket.IO, GIF import, optional crash reporter + analytics,
obfuscation, navmesh export, Blazium Hub + `blazium-cli`, optional
Blazium Games store. 4.8 line adds AI Context/Controller, llama.cpp,
sherpa-onnx, Anticheat, ColdStorage, voice. Some modules are off by
default or need build flags. **No built-in 3D terrain system** (Godot and
Blazium both lack one) — terrain is our code/shader problem either way.

**Eclipsia rule `[local]`:** JustAMCP/remote_control/ACP/Hub/store/crash
analytics/Steam/Discord and experimental traits/structs/Luau are **off by
default, ticket-adoption only**. `[Eclipsia]` Use only **Autowork**
(non-shipping tests) from the extras. Every other module in gameplay code
is fork lock-in + binary/attack surface + something stock Godot cannot run
(§14.2 fallback). Steam/Discord desktop tickets are dead scope (mobile-only Android; historical mention),
isolated behind a platform-services interface with a no-op implementation.
Analytics/crash modules sit **inside official export templates since
0.9.125** but stay off until enabled/consent-gated `[Sourced]` — so every
export ticket greps project settings for `application/analytics/*`,
`application/crash_reporter/*`, `blazium/justamcp/*` and store keys.
Never trust defaults across upgrades.

### 1.3 Docs lag — ground truth hierarchy `[Sourced]`

Public Blazium docs still serve 0.6.x/4.3-line pages while Eclipsia runs
0.9.149 (4.8 line). Therefore:

1. Pinned binary `--version` / `--help` and in-editor class reference.
2. Stable Godot docs for base behaviour.
3. Blazium web docs as indicative only, esp. version numbers (SDK levels).
4. A headless smoke run / device launch for anything version-sensitive.

Anything marked `[Verify]` in this file follows that ladder before use.

### 1.4 Licence `[Sourced]`

MIT like Godot; shipped game can be any licence/commercial; include
Godot + Blazium MIT notices in credits/legal screen, plus third-party
notices (fonts, audio, credited assets). Engine MIT does **not** licence
third-party platform SDKs (Steam/Discord/GDK) — check those terms
separately before enabling any such module. Blazium Games store is a
separate optional platform, not required by the engine.

### 1.5 Fork risks and mitigations

| Risk | Evidence | Control |
|---|---|---|
| Small community/bus factor, two lines to maintain | 444 stars, forked Oct 2024 `[Sourced]` | Pin + Godot-compatible core + fallback plan §14.2 |
| Fast cadence ≠ stability; upstream fixes late/different | Android start-class bug shipped 0.9.83–142 `[Sourced]` | §14.1 upgrade ticket + full re-proof, never mid-milestone |
| Module sprawl in templates | Analytics/crash in templates since 0.9.125 `[Sourced]` | Export-ticket settings grep (§1.2) |
| Addon/GDExtension compat not guaranteed | Checked vs Godot base only `[Sourced]` | Free-only rule; prefer readable GDScript addons over binary GDExtensions `[local]` |
| Docs lag pin | §1.3 | Ground-truth ladder |

---

## 2. Engine architecture agents must internalise

- **Scene = reusable tree of nodes; instanced scene = component.**
  Resources are separate shared/ref-counted data, not nodes `[Sourced]`.
  Design scenes with minimal external dependencies; inject from parent to
  child; siblings never know each other directly — a common ancestor
  mediates. "Call down, signal up": root calls children, children emit
  past-tense signals (`died`, `hit_landed`, `interacted`).
- **Composition over inheritance.** Player/enemy scenes composed of child
  components (`Health`, `Hitbox`, `Hurtbox`, `Interactor`,
  `ShardController`, `StatusEffects`) wired by the root script. Script
  inheritance shallow; scene inheritance only for true variants
  `[Eclipsia]`.
- **Root structure `[Eclipsia]`:**
  `Main → World (streamed cells) / Actors (player, active enemies/NPCs) /
  FX (pooled shards/projectiles/particles) / UI (CanvasLayer)`.
  One scene per thing (`elyra.tscn`, `enemy_*.tscn`, `cell_*.tscn`);
  non-spatial data (weapon-form stats, enemy stats, quest defs) as custom
  `Resource` `.tres`, not nodes.
- **No deep trees, no `../../` paths.** `%UniqueName` inside a scene,
  `@export` references across scenes, groups only for broadcast/query
  (`enemies`, `interactables`, `saveables`); never fetch "the player" via
  group in hot paths — inject/cache the reference.
- **Autoloads: few and boring `[Eclipsia]`.** Only systems that track
  their own data, must be global, and exist in isolation: `GameState`
  (save/progression), `SceneFlow` (loading/streaming), `Audio`,
  `Settings`, possibly a narrow `Events` bus for truly global events
  (player died, quest completed, sanctuary reached). No autoload holds
  references to level nodes. Alternatives first: `class_name` + static
  funcs, shared Resources, `static var`. Autoloads instantiate in list
  order before the main scene and survive scene changes `[Sourced]` —
  that persistence is exactly why they must stay narrow.
- **Text formats are the agent superpower.** Scenes (`.tscn`), project
  settings, import files and GDScript are diffable text; agents edit files
  + drive CLI, never GUI-click. `.godot/` import cache is regenerated,
  never hand-edited `[local]`. Commit `.import` files next to assets.

---

## 3. Rendering: the three renderers and the decision

### 3.1 Facts `[Sourced]`

| | Compatibility | Mobile | Forward+ |
|---|---|---|---|
| Backend | OpenGL ES 3.0 Android / GL 3.3 desktop / WebGL2 | RenderingDevice: Vulkan (Android), D3D12, Metal | RenderingDevice, clustered |
| Lighting | Forward, shadow lights multi-pass, **sRGB blend** (different look) | Forward single-pass, linear | Clustered forward, linear |
| Base / scaling cost | Low base, **high scaling** | Medium / medium | Highest base, lowest scaling |
| Omni/spot per mesh | 8+8 | 8+8 (256/view) | 512/cluster |
| Directional lights | 8 | 8 | 8 |
| PCSS soft shadows | ✗ | omni/spot only | all |
| ReflectionProbe | ✓ 2/mesh | ✓ 8/mesh | ✓ ≤256 scene |
| LightmapGI | Render ✓, bake needs RenderingDevice HW | ✓ | ✓ |
| VoxelGI/SDFGI/SSIL/SSR/volumetric fog | ✗ | ✗ | ✓ |
| SSAO | ✓ simplified (4.6+) `[Verify]` | ✗ | ✓ |
| Glow/bloom | ✓ simplified | ✓ full controls | ✓ |
| MSAA 3D | ✓, **no alpha-to-coverage** | ✓ + alpha-to-coverage | ✓ |
| FXAA/SMAA | ✗ | ✓ | ✓ |
| TAA/FSR2 | ✗ | ✗ | ✓ |
| Decals | ✓ 8/surface | ✓ 8/surface | ✓ clustered |
| Particle trails / SDF collision / sub-emitters | ✗ | ✓ | ✓ |
| Compute / RenderingDevice / Compositor | ✗ | ✓ (penalty on old devices) | ✓ |
| Colour/depth | LDR sRGB, 24-bit, no reverse-Z | RGB10A2, 24-bit reverse-Z | RGBA16F, 32-bit reverse-Z |
| Texture compression | ETC2 only | **ASTC** high-quality | ASTC/BPTC |
| Adaptive/Mailbox VSync | ✗ | ✓ | ✓ |
| Shader warm-up | Manual (show each material ≥1 frame) | Ubershaders + pipeline precompile (4.4+) | ✓ |

- Forward+ is desktop by design; on mobile "supported, but poorly
  optimized", clustered lighting "substantially less efficient on mobile".
- Since 4.4, Mobile/Forward+ **fall back to Compatibility automatically**
  when Vulkan/RenderingDevice is unsupported (disable via
  `rendering/rendering_device/fallback_to_opengl3`), but the fallback
  "may look different" — a safety net, not a free second target. Fallback
  does **not** trigger for devices whose Vulkan driver exists but is
  slow/buggy.
- ~85% of active Android devices support Vulkan; 64-bit devices launching
  with Android 10+ must ship Vulkan 1.1 (secondary reporting of Android
  docs). Mobile/Vulkan excludes roughly the oldest ~15%.
- GPUParticles3D *does* run in Compatibility (transform-feedback path);
  what it lacks is trails, SDF collision, sub-emitters, `emit_particle()`
  `[Verify in Blazium]`. CPUParticles3D works wider, fewer particles.
- LightmapGI is near-zero runtime cost, best for static scenes, but fully
  static, needs UV2, slow bakes, no reflections. SDFGI/VoxelGI are
  Forward+-only — **unavailable on Android in any renderer choice**.
- Switching renderer is one setting, but the real cost is re-tuning:
  lighting math, glow implementation, shadow behaviour, silently ignored
  features, texture import (ASTC vs ETC2), shader cache invalidation.
  Mobile↔Forward+ needs fewer adjustments than Compatibility↔either.

### 3.2 Current project state `[local]`

`project.godot`: `config/features=("4.8", "GL Compatibility")`,
`renderer/rendering_method="gl_compatibility"` and `.mobile` likewise,
`textures/vram_compression/import_etc2_astc=true` (ASTC half inert under
Compatibility), `msaa_2d=0` (2D only, irrelevant to 3D view),
`run/max_fps=120`, physics 60 TPS + interpolation already on,
`canvas_items` stretch + `expand` aspect, landscape, ETC2/ASTC import on.
Nothing is broken: widest reach, lowest base cost, simplified glow, no
alpha-to-coverage/FXAA/SMAA/trails/compute, sRGB shadow lighting, manual
shader warm-up duty. The risk is locking art direction, foliage technique
and VFX design to the Compatibility subset **by accident**, then paying
the re-light cost later.

### 3.3 Recommendation `[Eclipsia]`

**Mobile primary, Compatibility automatic fallback + low tier, Forward+
rejected for Android.** Iso camera = small bounded view, few dozen visible
lights, low-poly = low vertex/fragment load — exactly the "simple scene"
Mobile renders faster. Mobile buys what a crystal-shard dark-fantasy look
uses: linear lighting (predictable art direction), full glow for emissive
shards, PCSS omni/spot, alpha-to-coverage for foliage cutouts, FXAA/SMAA,
particle trails + SDF collision for shard VFX, debanding for dark
gradients, ASTC textures, ubershader anti-stutter, compute headroom.
Compatibility's reach is partly retained via automatic fallback.

- **Flip to Compatibility-only if** the defined floor device is
  pre-Vulkan/very weak Mali-class, or the §3.4 benchmark shows Mobile
  missing frame budget on the floor device while Compatibility holds it.
  Compatibility is a legitimate final answer for this art style — but then
  design inside its subset from day one (no trails/sub-emitters, alpha-hash
  or geometry foliage, ETC2, manual warm-up, sRGB look locked early).
- **Do not** run Forward+ desktop + Mobile Android via per-platform
  override unless desktop is a real shipping target: doubles look-QA,
  invites designing around SDFGI/volumetric/TAA Android never shows. Use
  Mobile in the editor too, for parity.
- Proposed settings if/when the gate passes (verify enum values in-editor):
  `rendering_method="mobile"`, `.mobile="mobile"`,
  `.web="gl_compatibility"`, `fallback_to_opengl3=true`,
  `import_etc2_astc=true` (already set), MSAA 3D 2× tier. Tier logic must
  query the **actual runtime** rendering method (fallback), not the setting.

### 3.4 Decision gate — benchmark, don't debate `[Eclipsia]`

Build one representative Briarford-density test scene (town + foliage +
8+ accent lights + shard particles + glow + fog); measure frame time,
10-min thermals, first-encounter stutter in both renderers on (a) POCO X6
Pro and (b) one genuinely low-end Vulkan device and, if reachable, one
GLES3-only device. Pick Mobile if it holds target FPS on (b) with tier
levers; Compatibility-only if it doesn't. **Record the floor device
explicitly** — "most mobiles at 120 FPS" is not testable, a device floor
(e.g. "Vulkan 1.1+, 4 GB+ RAM, Android 11+") is. Switching now is cheap
(art reset, little tuned lighting); after Chapter 1 lock it is a re-light
plus a second QA matrix.

### 3.5 Lighting/AA recipe `[Eclipsia]` (details in `24`)

One shadow-casting DirectionalLight with tight shadow max-distance around
the iso view; shadowless omni/spot accents with distance fade; ambient
from sky/gradient + sparse ReflectionProbes; baked AO/lightmaps only for
static interiors/towns (open-world day/night makes full lightmapping a
poor fit); fake contact grounding (blob decals/AO) under characters;
depth+height fog; fake volumetrics (fog planes/additive particles), never
volumetric fog. Mobile glow breaks sub-pass efficiency ("notable
performance penalty" `[Sourced]`) — budget it as measured cost, additive
sprites for small shard glints, Environment glow for hero moments.
AA tiers: MSAA 2× default (iso edges are long straight diagonals; blur-free,
tile GPUs handle it relatively well), SMAA cheaper tier on Mobile, FXAA
last resort (blur hurts stylized crispness), bilinear `scaling_3d`
0.85/0.75 as low-end lever before dropping effects. No TAA/FSR2 exists on
Android renderers — never plan on them.

---

## 4. Movement and physics

### 4.1 CharacterBody3D `[Sourced]`

Script-moved kinematic body: unaffected by physics forces, affects bodies
in its path. `move_and_slide()` = wall/slope handling; `move_and_collide()`
lower-level. `velocity` is m/s and modified by `move_and_slide()` — **do
not multiply by delta yourself**. Defaults: `floor_max_angle` 45°,
`floor_snap_length` 0.1, `safe_margin` 0.001, `max_slides` 6,
`floor_block_on_wall`, `floor_constant_speed`, `floor_stop_on_slope`,
grounded vs floating `motion_mode` (floating: every surface is a wall,
`is_on_floor()` always false), `platform_on_leave`,
`wall_min_slide_angle`. Keep scale uniform; resize collision shapes
instead. Movement in `_physics_process()`; afterwards query
`is_on_floor()/is_on_wall()`, `get_slide_collision()`,
`get_real_velocity()`, `get_platform_velocity()`. **No automatic step-up**
— stairs need ramp colliders or explicit step logic (see `01`).

`[Eclipsia]` Elyra/enemies/NPCs: `CharacterBody3D` + capsule + separate
`Visual` child (Skeleton3D/meshes) so facing rotation never rotates
collision. Code state machine (idle/move/dash/attack/hitstun/dead) drives
velocity; animation follows state, never vice versa. Dash = timed velocity
override + i-frame flag + input buffer, collision resolved every tick,
never teleport through walls. Knockback = decaying external velocity added
before `move_and_slide()`. Camera-relative input transform is mandatory
(yaw 45° makes raw axes feel diagonal-wrong — the #1 iso movement bug, `01`).
Hit detection separate from body collision: `Area3D` hitbox/hurtbox on
dedicated layers, enabled only during active frames; capsule only for
world/actor blocking. **Layer/mask matrix documented before content
production** (world / player body / enemy body / player hitbox / enemy
hitbox / interactable / projectile / trigger / camera-occlusion ray).

### 4.2 GodotPhysics vs Jolt `[Sourced]` + `[Verify]`

Jolt built-in since Godot 4.4 as alternative; marked experimental then,
later docs say new projects use it by default (4.6+ per secondary sources).
Switch: Project Settings > Physics > 3D > Physics Engine, save & restart.
API/node code unchanged; **behaviour changes**: `Area3D` does not detect
`StaticBody3D`/frozen bodies by default under Jolt (opt-in setting);
several joint soft-limit properties unsupported; single-body joint frame
differs; Jolt uses shape `margin` as convex radius, GodotPhysics ignores
it. Reported Jolt strengths: stacking stability, reliable
`CylinderShape3D`, ghost-collision fixes `[Verify]`.

`[Eclipsia]` Default to **Jolt** for a 4.8-line project, lock before tuning
movement/combat, run a physics regression scene (slopes, stairs, capsule
pushing, Area3D vs static, shard raycasts, ragdoll/physical bones,
destructibles). Eclipsia is not a rigid-body game: minimise `RigidBody3D`
to props/debris/ragdoll moments; gameplay motion stays kinematic for
determinism and feel — which also de-risks the engine choice. Simple
primitives (capsule/box/sphere/cylinder) for actors/most props; concave
trimesh only for static terrain/architecture, never moving bodies.
Profile trimesh cost on Android in a dense town cell `[Verify]`.

### 4.3 Tick rate and interpolation `[Sourced]`

Physics default 60 TPS; `_physics_process` per tick, `_process` per frame;
`max_physics_steps_per_frame` default 8. Physics interpolation (3D since
4.4) blends previous+current transforms per rendered frame, decoupling
render rate from tick rate — what makes 60 TPS smooth at 120 Hz. Off by
default upstream; **already enabled in Eclipsia project** `[local]`.
Requirements: move logic in `_physics_process`, never set interpolated
transforms outside the tick, `reset_physics_interpolation()` after every
teleport/spawn/reposition (sanctuary respawn, streaming reposition,
cutscene placement, pooled reuse — audit all). Test by temporarily
dropping tick rate to ~10 to expose interpolation bugs. Interpolation adds
input latency for tick-dependent behaviour; compensate with tick rate.
Without interpolation, tick rates that are multiples of refresh avoid
jitter. Shader-compilation stutter mitigated 4.4+ in Forward+/Mobile via
ubershaders; Compatibility still needs manual warm-up (§3.1).

`[Eclipsia]` **60 TPS + interpolation ON** for 60 and 120 FPS modes. 120 TPS
doubles physics+logic CPU for marginal gain in an iso ARPG and endangers
the 8.33 ms budget. If dash feel lags on device, try 90 TPS before 120.
Hit detection at 60 TPS = 16.7 ms granularity; with the locked 200 ms
input buffer that is acceptable — define frame data in ticks, not seconds.
Camera must interpolate/update consistently with the player or the world
swims relative to her at 120 Hz.

---

## 5. Navigation `[Sourced]`

`NavigationServer3D` holds maps of regions holding navmesh data.
`NavigationRegion3D` (mesh), `NavigationLink3D` (connections),
`NavigationAgent3D` (pathfinding + RVO avoidance helper; movement itself
is custom script), `NavigationObstacle3D` (avoidance obstacle, last resort
for constantly moving objects). Baking parses scene geometry (visual or
collision) into Recast; result is an approximation. `agent_radius`
shrinks mesh so agent centre stays safe; `cell_size` must match the map
(GridMap nav cell size must match too, or regions won't merge). Runtime
rebaking is costly: server API splits parse/bake/async-bake, but geometry
parsing from the SceneTree is always main-thread and visual-mesh data may
stall the RenderingServer. Agent: set `target_position`, call
`get_next_path_position()` every physics frame; avoidance computed before
physics — set `velocity` in `_physics_process`, move on `safe_velocity`
from `velocity_computed`, never both (double-move jitter). Wait one
physics frame before first nav query. Avoidance with many agents is
expensive; it does not change pathfinding and agents can leave navmesh
bounds or pause when RVO is unsolvable.

`[Eclipsia]` Bake navmeshes **offline per streamed cell**; ship baked
resources with the cell. Runtime rebake only for rare scripted
destruction, async, never per-frame. One world map, regions per cell so
streaming adds/removes them; adjacent cells share cell size/agent settings
and meet at borders, `NavigationLink3D` at gates/stairs/bridges/doors —
**border stitching is the classic failure, build a two-cell crossing test
early**. Standardise one humanoid agent radius/height; large monsters get
a second map or steering+collision only. AI tiers: far = no agent/no
avoidance/simplified sim; near combat = agent path following; avoidance
only for active combatants near player, capped count, separation steering
as cheaper crowd fallback. Combat movement is not pure navmesh following:
navmesh for approach/return-home, direct steering + CharacterBody for
strafe/lunge/knockback/shard attacks.

---

## 6. Animation and skinning `[Sourced]`

`AnimationPlayer` holds clips, animates almost any property (transform,
bezier, method-call, audio, sub-animation tracks), blending = fixed
cross-fade only. `AnimationTree` holds no clips; it references a player
and controls playback: BlendTree (Blend2/3 + track filters, OneShot,
TimeScale, Transition, Add2), BlendSpace1D/2D, StateMachine (`travel()`
pathfinds through intermediate states, teleports if no path), advance
conditions/expressions evaluated against `advance_expression_base_node`.
Root motion: root bone track cancelled from pose, displacement exposed
(`get_root_motion_position()`) for code to apply through physics.
Deterministic blending needs initial values; for bones that is rest pose.
Skinning compatible mode = **4 bone influences/vertex**; "All Influences"
imports up to 8, may not suit all renderers — extra weights truncated/
renormalised change deformation. Imported glTF character = `Skeleton3D` +
skinned meshes + `Skin` + `AnimationPlayer` clips. Retargeting via
`BoneMap` + `SkeletonProfileHumanoid` in advanced import settings.

`[Eclipsia]` Author to **4 influences, normalised weights**, one Skeleton3D
per character, shared humanoid bone naming/profile for cast-wide
retargeting. Starting budgets to validate: hero ~50–65 deform bones,
common enemies ~30–45, NPCs shared rigs (production proposals, not engine
limits). Per character: `AnimationPlayer` = clip library only,
`AnimationTree` = StateMachine root + BlendSpace2D locomotion + OneShot/
Add2 attack/hit layers. **Gameplay state machine in code is authoritative;
AnimationTree mirrors it** via `travel()` + blend params — advance
expressions get simple booleans/floats from code, never become a second
hidden logic layer. In-place locomotion + code velocity for ARPG control;
root motion only for authored lunges/boss/cutscene, converted to velocity
(`motion / delta`) so collision still applies. Frame data
(startup/active/recovery) in Resources, hitbox windows from code timers;
method-call tracks only for cosmetic events (footsteps/VFX/sound) so frame
data stays headless-testable. **Shards are separate instanced meshes/
particles driven by code/shader, never bones** — cheaper, matches
shard-assembly design. `BoneAttachment3D` only for held props/sockets.
Distant animation LOD: lower update rate, disable IK/look-at, simpler
clips, cull with streaming; measure Skeleton3D pose cost with many active
characters on device `[Verify]`.

---

## 7. Instancing, LOD, culling `[Sourced]`

- **MultiMesh**: GPU instancing, thousands of instances in one draw call
  (per surface). No per-instance frustum culling — all-or-none, supply
  custom AABB; spread-out instances waste rendering → chunk per area.
  One object for lights-per-object limits; blend shapes ignored;
  per-instance colour/custom data, `visible_instance_count`, shader
  `INSTANCE_ID`/`INSTANCE_CUSTOM`. GDScript fine for a few thousand;
  millions/constant updates → servers/GDExtension. Automatic instancing of
  identical MeshInstance3D exists only in Forward+ `[Verify]` — on Mobile,
  manual MultiMesh matters more.
- **GridMap**: MeshLibrary items on a 3D grid, strict format (root Node3D,
  MeshInstance3D children, material in mesh slot not node slot, ≤1
  StaticBody3D, optional navmesh per item). "Not a general-purpose node
  placer" — optimised mesh+collision+nav placer.
- **Frustum culling** automatic. **Occlusion culling**: CPU Embree
  rasterisation of occluders to low-res buffer; occludee culled only if
  fully occluded; bake occluders from MeshInstance3D only (MultiMesh/
  particles/CSG need manual occluders); no dynamic occluders; has CPU cost.
- **Automatic mesh LOD**: generated on import (meshoptimizer) for
  glTF/.blend/FBX; screen-coverage metric, default threshold 1 px,
  `mesh_lod_threshold`, per-node `lod_bias`; can break skinned meshes —
  disable per mesh if so. MultiMesh/particles draw all instances at one
  LOD from closest AABB point — another reason to chunk.
- **Visibility ranges (HLOD)**: any `GeometryInstance3D`; begin/end +
  margins against flicker; fade modes — disabled = instant/fastest,
  alpha fade forces transparent cost. One merged mesh replaces many small
  ones at distance, cutting draw calls; combines with auto LOD. Lights/
  decals have distance fade too.
- Shadow rendering re-draws casters; depth prepass + shadow passes mean
  rendered primitives are typically **2–3× scene vertex count**.
  Transparent objects sort/batch poorly — minimise, prefer alpha-scissor.

`[Eclipsia]` MultiMesh for grass/rocks/trees/fences/crystals/debris/shard
swarms, **chunked by streamed cell and LOD level**, tight AABBs, visibility
ranges. Instances have no scripts/collision: add simplified StaticBody3D
only where gameplay needs it. GridMap only where grid is diegetic
(dungeon/ruin interiors, modular walls/floors, paving kits) — organic
open world from GridMap = flat/grid/repetitive, the exact failure Neonyne
rejects; towns/fields = hand-placed scenes + MultiMesh scatter. Iso
camera = bounded frustum wedge looking down: frustum culling + streaming +
visibility ranges do most work; occlusion culling pays mainly in dense
towns/interiors — per-area toggle proven by profiling, never global
assumption. LOD stack: auto mesh LOD (props/architecture; validate
skinned separately) → visibility-range HLOD clusters (near detailed → far
merged proxy → culled) → distance fade/cull small props/decals/lights/
particles, shadow casting off far/small. Iso distance varies less than
first-person: tune ranges against actual camera height/zoom, prefer hard
switches (fade off) on mobile, margins against popping. Every cell ships:
near meshes, HLOD proxy, MultiMesh chunks per LOD, baked navmesh,
simplified collision, occluders only if profiled useful. HLOD generation
is a pipeline step, not hand work per building. Shared materials/atlases
everywhere — material/shader count drives state cost as much as mesh count.

---

## 8. Streaming and loading `[Sourced]`

`load()` blocks the calling thread. `load_threaded_request(path, hint,
use_sub_threads, cache_mode)` loads in background; poll
`load_threaded_get_status()`; `load_threaded_get()` blocks if called early.
Sub-threads can speed loading but slow the main thread. Resources cached;
cache mode controls reuse. Ubershader precompilation (4.4+ Forward+/
Mobile) reduces but does not eliminate first-use hitches.

`[Eclipsia]` Cell manager (autoload or Main-owned): cells 32–64 m starting
proposal tuned by view distance; load ring = visible + 1 margin, unload
ring larger with hysteresis; threaded requests queued by priority/
distance; instantiate + `add_child` on main thread budgeted per frame
(max N cells or max ms) because instantiation is not threaded. Persistent
actors (Elyra, party, quest-critical NPCs) live outside cells; cells hold
static geometry, props, spawn markers, nav region, triggers; spawn/despawn
+ state save on activate/deactivate. Preload/warm common enemies, shard
FX, UI, material variants during loading/sanctuary transitions; pool
projectiles/shards/hit FX, never instantiate/free in combat. Unloading
must release references; watch ResourceLoader cache retaining
textures/meshes. Fast travel/respawn = explicit loading screen with
progress, resets interpolation/nav cleanly. Details: `20`, `21`.

---

## 9. Language: GDScript vs C# vs GDExtension `[Sourced]`

Official FAQ: in most games scripting language is not the bottleneck —
algorithms, GPU, or C++ engine code (physics/rendering) are. C# and
GDScript same order of magnitude; C++ faster than both. C# faster with few
engine calls, can be slower with many API calls (marshalling), GC pauses
unpredictable; GDScript reference-counted. Languages mixable. GDScript is
the native/recommended language. C# needs .NET editor build + SDK; Android/
iOS experimental since 4.2, web unsupported in Godot 4 `[Verify Blazium
Mono]`. Typed GDScript measurably faster than untyped in tight code
(secondary claims ~2–3×, workload-dependent).

`[Eclipsia]` **All-GDScript, fully typed.** Fastest agent iteration, no .NET
Android export risk, no GC hitches. Enforce: typing, cached `@onready`
refs, no string lookups/`get_node` in `_process`/`_physics_process`, no
allocations in hot loops, squared-distance checks, staggered AI updates.
Never adopt C# for "performance" without a profile showing GDScript-bound
hot loops with few engine calls. **GDExtension (C++)** only as surgical,
profiled escape hatch (crowd steering for hundreds, shard swarm sim,
procedural cell/HLOD generation, MultiMesh buffer writes) — each adds
per-ABI Android builds (arm64 minimum) and maintenance; one small stable
API surface if ever used. Biggest Android wins are architectural: fewer
nodes, MultiMesh chunking, shared materials, LOD/HLOD, capped agents/
avoidance, pooled FX, baked lighting, Mobile renderer, disciplined
shadow/light counts.

---

## 10. Android export pipeline `[Sourced]`

- Two routes: **pre-built template APK** (editor injects project data) vs
  **Gradle build** (Android project in `res://android/build`, built fresh
  per export; native `.so` precompiled either way, no C++ toolchain).
  Gradle required for **AAB**, AAR embedding, template modification,
  Java/Kotlin SDKs, v2 plugins. All new Play uploads since Aug 2021 must
  be AAB → **Play = Gradle, mandatory**. APK fine for device testing.
- **Export templates must match editor version exactly.** Blazium stricter:
  Blazium templates only; Godot/Redot templates do not match `[local]`.
  Presets in `export_presets.cfg` (commit it); secrets in
  `.godot/export_credentials.cfg` (never commit). CLI:
  `--headless --export-release/--export-debug <preset> <path>` (path
  relative to project), `--install-android-build-template` for CI.
- JDK **17** recommended (best compatibility). Godot-stable SDK set:
  platform-tools, build-tools 36.1.0, platforms/android-36,
  cmdline-tools/latest, NDK 29, cmake 3.22.1; Linux: no distro-packaged
  SDK. Editor Settings (per-user) needs Java + Android SDK paths. Godot
  4.8 adds in-editor Android SDK Manager + auto-managed Gradle dir
  `[Verify in Blazium 0.9.149]`. Local: JDK 17 + SDK, package
  `com.eclipsia.game` `[local]`.
- **Signing:** release keystore via `keytool` (RSA, validity 10000);
  **keystore password = key password** currently required; avoid special
  characters; Export With Debug OFF for release. CI env overrides
  `GODOT_ANDROID_KEYSTORE_RELEASE_PATH/USER/PASSWORD` so passwords never
  sit in presets. Same package + different key on device = install fails
  until old app uninstalled. Keystore in Secure Vault + backup; losing
  upload key without Play App Signing is unrecoverable — decide enrollment
  at first upload. Publish/APK distribution still needs explicit Neonyne
  approval every time (master directive).
- Icons: main ≥192², adaptive fg/bg ≥432², themed monochrome ≥432²,
  safe zone = centred 66 dp circle.
- **Gradle gotcha:** assets in folders starting with `_` are excluded from
  the APK (file names fine) — silently missing content.
- **Blazium trap `[Sourced]`:** 0.9.83–0.9.142 exports install then close
  on launch (wrong start class); **0.9.149 fixes it**. Procedure: update
  editor **and** templates, delete in-project `android/build` (preserve/
  re-apply custom changes), delete any `BlaziumApp.java` shim, re-export.
  Upstream proof was emulator-only — **device launch on POCO is part of
  export proof**. Never ship/test-sign-off an APK whose editor+template
  versions aren't both in the build log.

`[Eclipsia]` Two presets minimum: `Android Debug APK` (arm64-v8a only,
debug template, deploy to POCO) and `Android Release AAB` (Gradle,
keystore via env, debug off). Arm64-only permanently unless a real device
demands arm32/x86_64 (Play requires 64-bit; POCO is arm64; halves native
size/test surface). Headless export scripted/reproducible; version
code/name stamped from one source; bump `version/code` every Play upload.
Per-build smoke: installs over previous (same key), launches, reaches
gameplay, survives background/foreground, save persists.

---

## 11. Mobile budgets, profiling, display, thermal

### 11.1 Textures ETC2/ASTC `[Sourced]`

Android export **requires** `textures/vram_compression/import_etc2_astc=
true` (already set `[local]`) — export fails without it, even with zero
textures. Per-texture: Compress Mode = VRAM Compressed for 3D (not 2D/UI);
High Quality off = ETC2 mobile, **on = ASTC mobile** (BPTC desktop);
honoured only in Forward+/Mobile, Compatibility always ETC2. ASTC supports
HDR VRAM compression, ETC2 does not. 4.8-line ASTC quality modes
(Automatic/Max Quality 4×4/Compressed 6×6/Max Compression 8×8) `[Verify]`.
Detect 3D auto-switches mipmaps+VRAM — don't rely silently, set import
presets per asset class. Mipmaps +~33% memory, required for 3D.
Alpha-coverage-preserving mipmaps for alpha-tested foliage (4.8)
`[Verify]`. Enabling ETC2/ASTC may not retroactively reimport — force
reimport if bloated. Basis Universal = lowest disk, load-time transcode
spike. Texture streaming (4.8 Forward+/Mobile, mip levels by distance vs
budget) potentially big for open world `[Verify before designing around]`.
Math: ASTC 4×4 = 8 bpp, 6×6 ≈ 3.56 bpp, 8×8 = 2 bpp; ETC2 RGB = 4 bpp,
RGBA = 8 bpp; mipmaps ×1.33. 2048² albedo ≈ 2.5 MB ASTC 6×6 resident vs
5.3 MB ETC2 RGBA vs 21 MB uncompressed.

`[Eclipsia]` Presets: 3D albedo/normal/ORM VRAM Compressed, High Quality
ON (ASTC), mipmaps on; albedo/ORM 6×6 default, 4×4 hero/close-up; normals
4×4 or 6×6 after visual check, marked as normal maps on import. Caps:
hero 2048, enemies/NPCs 1024, props 512–1024, tiling environment 1024
(2048 hero surfaces only), UI lossless/lossy crisp, icons lossless.
Power-of-two for mipmapped/compressed. Pack ORM into one texture; atlases/
shared materials across kit. glTF textures: **Extract Textures** on import
(controllable, shareable) over embedded.

### 11.2 Budgets `[Eclipsia]` — validate, then tighten (see `08`)

No official Godot numeric budget exists `[Sourced]`. Frame: 120 FPS =
8.33 ms, 60 FPS = 16.67 ms; budget CPU/GPU separately; target ~70–80% of
frame time sustained, not 100% burst (thermals). POCO X6 Pro: Dimensity
8300-Ultra, Mali-G615, 2712×1220 AMOLED 120 Hz, 8/12 GB `[Sourced]` —
native res 3.31 Mpx, ~397 Mpx/s shading at 120 FPS before overdraw, the
single biggest cost. Render scale 0.75 → 1.86 Mpx (−44%); 0.66 → ~1.44 Mpx.

| Worst-case view (town/combat) | 60 FPS mode | 120 FPS mode |
|---|---|---|
| Draw calls/frame incl. shadow/UI/VFX | [superseded — BOUNDARIES single source: design ≤120 / target ≤150 / ship-block >300] | [superseded] |
| Visible triangles pre-shadow/prepass | ≤ 500k | ≤ 300k |
| `RENDER_TOTAL_PRIMITIVES_IN_FRAME` | ≤ 1.2M | ≤ 750k |
| Skinned characters on screen | ≤ 12 | ≤ 8 |
| Shadow-casting dynamic lights | 1 dir + ≤2 local | 1 dir only |
| 3D render scale | 0.85–1.0 | 0.66–0.8 |
| Resident texture VRAM (streamed set) | ≤ 350 MB | same |

Per-asset triangles: Elyra/hero 12–20k, named NPC 8–12k, common enemy
5–10k, modular building piece 300–2.5k, prop 100–1.5k, vegetation
card-based ≤1k, shard forms ≤2k total. Starting caps at iso distance —
silhouette + texture carry detail. Hit draw calls via shared materials/
atlases, merged static HLOD per chunk, MultiMesh repeats, visibility
ranges on small props, few surfaces per character (each = draw call
×shadow), few pooled transparent VFX. Count UI draw calls (busy HUD can
eat 30–60).

### 11.3 Profiling `[Sourced]`

Debugger: Profiler (CPU per-function, GDScript only, off by default —
profiling costs), Visual Profiler (CPU+GPU rendering, excludes scripting/
physics, % hardcoded to 16.67 ms — halve mentally for 120), Monitors,
Video RAM tab. `Performance.get_monitor()`: FPS, process/physics time,
objects/primitives/draw calls in frame (primitives incl. depth+shadow,
excl. culled), VRAM used, physics bodies/pairs, node counts. **Some
monitors return 0 in release exports**, some lag up to 1 s — check before
building a release HUD. Remote deploy/debug + profiler against running
device build; desktop editor numbers do not predict Mali behaviour.

`[Eclipsia]` Toggleable debug overlay (stripped/disabled in release): FPS,
frame ms avg + 1% low, process/physics ms, draw calls, primitives, VRAM,
physics bodies, render scale, tick rate; custom monitors for streamed
chunks, active enemies, pooled VFX. Fixed benchmark scenes (town plaza
worst view, combat arena max enemies+VFX, open vista) recorded per build;
budgets enforced against these + 20–30 min soak, logged to file on device.

### 11.4 Touch, display, VSync `[Sourced]`

Native `InputEventScreenTouch` (multi-touch `index`) /
`InputEventScreenDrag`. Emulate Mouse From Touch defaults ON, Emulate
Touch From Mouse OFF (enable for desktop touch-UI testing; Eclipsia
currently emulate_touch_from_mouse=true, mouse_from_touch=false `[local]`
— decide explicitly, §11.5). Long-press on touch (4.8) `[Verify]`. Safe
area/cutouts: `DisplayServer.get_display_safe_area()` /
`get_display_cutouts()`; export `screen/edge_to_edge` (inset UI yourself),
`screen/immersive_mode`. Stretch: base 1280×720, `canvas_items` +
`expand`, anchors per corner (already set `[local]`); `canvas_items`
renders UI scaled, 3D native; `viewport` renders all at base then
upscales. Camera Keep Height (Hor+) suits landscape. Engine never changes
display resolution. POCO 20:9 (2.22:1) vs 16:9 base: design UI anchors +
iso view width for ~2.2:1, test 16:9 and 4:3-ish — check enemy aggro
range vs visible width. VSync modes Disabled/Enabled/Adaptive/Mailbox
(latter two Mobile/Forward+ only), runtime-settable. `Engine.max_fps`
0 = uncapped; **capping FPS reduces power/heat**; with VSync on, max_fps
cannot exceed refresh. HyperOS may cap per-app refresh (120 Hz "for
supported apps") — verify actual frame times on device, not settings.

### 11.5 Modes and thermal policy `[Eclipsia]`

Player modes **Battery 30 / Balanced 60 (default) / High 90 / Ultra 120**,
each pairing `max_fps` with render-scale + shadow/MSAA preset. Never ship
uncapped. Dynamic resolution: rolling frame-time window steps
`scaling_3d_scale` 1.0/0.85/0.75/0.66 with hysteresis — cheapest thermal
lever, near-invisible in iso vs frame drops. Acceptance: 30 min continuous
play on POCO at Balanced and Ultra, logged; pass = no degradation beyond
one resolution step, no thermal warnings, device holdable. Burst
benchmarks lie; Dimensity 8300-class throttles after minutes at full
GPU+120 Hz+native res. Android Thermal API (`getCurrentThermalStatus`,
`getThermalHeadroom`, poll ≤ ~10 s) has no documented Godot exposure —
needs Gradle plugin/GDExtension `[Verify]`; until then frame-time dynamic
resolution covers most benefit. Touch: track by `index` (joystick thumb
never steals ability thumb), floating-origin joystick + deadzone, ability
targets ≥ ~56 dp inside safe area clear of punch-hole corner, 200 ms
buffer applies to touch as to keys, handle touch cancel/backgrounding
(stuck joystick), palm basics. If gameplay reads touch events directly,
consider Emulate Mouse From Touch OFF to prevent double-handling — then
verify all Controls still respond in Blazium build. Lifecycle: on pause/
focus loss auto-pause, flush save, release touch; on resume reset
interpolation, never simulate the gap. Test HyperOS battery restrictions.

---

## 12. Agent workflow: headless CLI, Autowork, MCP off

### 12.1 CLI `[Sourced]`

Godot CLI inherited: `--headless` (headless display + Dummy audio),
`--import` (implies `--editor --quit`), `--export-release/--export-debug
<preset> <path>` (implies `--import`, preset must match
`export_presets.cfg`), `-s/--script`, `--check-only` parse-check,
`--quit-after N`, `--write-movie`. `--headless` required without GPU (CI).
**Agent trap: unknown CLI arguments are silently ignored, no warning** — a
typo'd flag looks like success. Every headless gate checks exit code
**and** expected artifact/output (import cache, APK + size, results JSON,
log grep `ERROR`/`SCRIPT ERROR`), never exit code alone `[Eclipsia]`.

### 12.2 Tests `[Sourced]` + `[local]`

Autowork: built-in unit/integration/simulation framework, assertions/
mocks/spies/doublers, directory discovery, JSON/JUnit export, editor/CLI/
CI, classes marked Experimental. Local invocation:
`blazium --headless --path <project> --aw-dir=res://tests/gdscript`, read
`user://autowork_results.json` `[local]`; verify new `--aw-*` flags
against pinned `--help` before relying. Keep also a plain
`-s res://tests/smoke.gd` runnable in stock Godot so fallback keeps a gate
(§14.2) `[Eclipsia]`.

### 12.3 Capture proof `[local]`

Real-renderer captures on this VM via Xvfb + opengl3, **not** `--headless`
(dummy display renders nothing). Split explicit in tickets: `--headless`
for logic/import/export/tests; Xvfb+Compatibility/opengl3 for screenshot
proof; **neither substitutes for on-device FPS/thermal/touch proof**.
Headless import is not rendering proof; desktop is not Android proof
(master directive). Internal screenshots mandatory for visual work, sent
to Neonyne only on ask, never mock/PIL/concept substitutes.

### 12.4 MCP / network services OFF `[Sourced]` + `[local]`

JustAMCP: editor MCP server, default `http://127.0.0.1:6506/mcp`, token
via `BLAZIUM_MCP_TOKEN`, localhost-only default, docs warn never expose,
disable when unused; Autowork/`--test`/`--export*` skip MCP unless
`--enable-mcp`; runtime MCP in exports opt-in. `remote_control` module:
localhost HTTP JSON API incl. `POST /v1/exec` and `/v1/eval` — remote code
execution surface in the editor. Master directive: **MCP/network editor
services off without security review + explicit Neonyne go**; headless CLI
+ Autowork is the proven route. Keep off: JustAMCP, remote_control, ACP,
multi-user editing, HTTP/RCON/Socket.IO/IRC/Twitch/Kick/OBS, Hub, store/
analytics/crash. If ever trialled: localhost-only, token in env not repo,
one project, read-only first, time-boxed, security review + go first.

---

## 13. glTF asset contract: Blender → Blazium `[Sourced]` (see `01`–`05`)

- **Conventions:** Godot right-handed, Y-up, camera forward −Z; **model
  front = +Z**, +X = model's left. In Blender character front faces **−Y**,
  +Y rear/north. `look_at(..., use_model_front=true)`, `Vector3.MODEL_*`.
  Wrong convention = backwards walking/moonwalk code. glTF 2.0 recommended,
  `.glb` smallest/self-contained. `.blend` direct import needs Blender on
  every machine/CI, unavailable in Android/web editors — export `.glb`.
  OBJ: no skinning/animation/PBR, props at most.
- **Blender export:** Principled BSDF + image textures only; procedural
  nodes do not export — bake first. **Backface culling OFF by default in
  Blender** → Cull Disabled double-sided cost everywhere; enable per
  material except whitelisted two-sided (foliage/cloth/hair cards).
  Animation exports only if active/NLA/stashed; constraints/IK/drivers
  baked/sampled; shape keys need Export Deformation Bones Only.
  Triangulate in Blender (Godot re-triangulates n-gons unpredictably);
  apply transforms on meshes **and** armatures; export skinned in rest
  pose. **Draco/meshopt compression OFF** — Godot refuses it, compresses
  itself on import `[Verify with test asset]`.
- **Import settings:** Root Type/Name, Apply Root Scale (bake scale, root
  1,1,1 preferred); Ensure Tangents (normal maps; prefer Blender
  tangents), Generate LODs, Create Shadow Meshes, Light Baking + texel
  size (Static Lightmaps generates UV2), Use Named Skins; animation FPS
  (match Blender, >30 rarely benefits), Trimming, Remove Immutable Tracks;
  embedded textures Discard/**Extract**/Basis/Uncompressed; import script
  (`EditorScenePostImport`) for automation. Advanced: per-node Skip/
  Generate Physics (primitives best; trimesh static-only slow; convex
  decomposition dynamic), Generate NavMesh/Occluder; per-mesh Save to File
  (`.res` for MultiMesh), LOD/shadow/lightmap overrides; per-material Use
  External. Name suffixes (case-sensitive): `-noimp`, `-col`, `-convcol`,
  `-colonly`, `-convcolonly`, `-navmesh`, `-rigid`, `-vehicle`, `-wheel`;
  animation names starting/ending `loop`/`cycle` import looping.
  **Never edit imported scene directly** (reimport overwrites) — inherited
  scene wrapper or externalised subresources; base nodes can't be removed
  in inherited scenes. AnimationLibrary import shares clips cast-wide.
  Retargeting needs matching bone names **and** rests: BoneMap +
  SkeletonProfileHumanoid, Remove Tracks options, Bone Renamer, Rest Fixer.
- **Eclipsia contract `[Eclipsia]`:** 1 unit = 1 metre, true-scale heights,
  Root Scale 1.0 + Apply Root Scale, no per-asset scale fudges in scenes
  (fix in Blender); front = Blender −Y; scripted export preset (`.glb`,
  +Y Up, Apply Modifiers, Materials Export, Compression off, Actions mode,
  deformation bones only) versioned, artists don't hand-tweak; shared
  material library names (`MAT_Stone_Wall`) enabling external-material
  override = draw-call strategy; humanoid bone names matching profile,
  T-pose rest, ≤4 influences, BoneMap on import; one Action per clip
  stashed to NLA, `<Clip>`/`<Clip>_loop`, import FPS 30; simplified
  `-colonly`/`-convcolonly` collision proxies, never trimesh render
  geometry for dynamic objects; import presets per class (character/prop/
  kit/vegetation) + post-import script enforcing LODs/shadow meshes/
  tangents/extracted textures/shared materials; commit `.import`.
  Validation gate per asset: triangles vs cap, surface count, texture
  sizes, bone count, AABB, front direction, loop flags — in an import test
  scene before the asset enters a level. One-asset proof before any batch.

---

## 14. Pinning, upgrade, fallback

### 14.1 Pinning/upgrade policy `[Eclipsia]`

Pin exact editor+templates (0.9.149) with SHA-256 recorded; no auto-update
via Hub/CLI `latest`; assert version string in agent preflight
(`--version` grep) before import/test/export. Upgrade only as dedicated
ticket on a branch: read changelog for Android/template/project-file
changes → bump editor+templates together → delete `android/build` +
reinstall build template → full re-proof (import, Autowork, desktop
run/capture, Android export + device cold launch + logcat clean) → merge.
Never upgrade mid-milestone or to chase a feature without need.

### 14.2 Fallback to stock Godot — keep exit cheap `[Eclipsia]`

`project.blazium` preferred, `project.godot` still accepted; converting
renames file, keeps `project.godot.bak`, reuses `.godot/` cache; after
conversion Godot/Redot won't find the project, rename `.bak` back to
return `[Sourced]`. Keeping `project.godot` live allows dual-engine work
if only shared features used — coordinator decision worth taking
explicitly (local rule currently `project.blazium` first; change needs
explicit decision, not agent drift). Fallback rules:

1. Core gameplay in plain Godot-4.8 GDScript: no traits/structs/Luau/
   `@abstract`-dependent code, no Blazium-only singletons/modules in
   gameplay path.
2. Autowork is the one accepted Blazium-only dependency (non-shipping);
   plain smoke script keeps a stock-Godot gate (§12.2).
3. Keep `project.godot.bak` current (or live `project.godot`, see above).
4. Strip/ignore `blazium/*` settings on fallback; regenerate
   `android/build` with stock templates; re-verify Android preset options.
5. Fallback is **days, not minutes**: re-import, template swap, test swap,
   device re-proof. It protects against fork death/licence/platform
   shocks, not ordinary bugs — ordinary bugs: pinning + upstream Godot
   docs/issues first.

---

## 15. Pitfalls checklist + proof gates

### 15.1 Android/engine sharp edges `[Sourced]`

1. Template/editor mismatch → broken exports/launch crashes (§10).
2. Wrong JDK (Gradle "Unsupported class file major version"), wrong SDK
   root, missing debug keystore, stale `android/build` after upgrade.
   First red line of output log is the diagnosis.
3. ETC2/ASTC gate + stale imports after enabling (§11.1).
4. Signing: keystore=password, special chars, same-package/different-key
   install block, Export With Debug left on.
5. `_`-prefixed folders excluded in Gradle builds.
6. Vulkan driver variance across OEMs/SoCs = top Mobile-renderer crash/
   artifact source; fallback changes visuals silently. Mali (POCO) vs
   Adreno vs PowerVR differ — test ≥1 Adreno device before release.
7. Shader/pipeline stutter on first material/VFX use; warm up combat VFX,
   shard forms, enemy materials during loading.
8. GPUParticles/compute features silently absent in Compatibility.
9. Permissions: declare in preset, request dangerous at runtime, minimum
   only (Play policy + trust).
10. Edge-to-edge/immersive + cutout: UI under camera/bar if safe area ignored.
11. **16 KB page sizes:** Android 15+ (API 35) targets must support 16 KB
    pages on 64-bit; from 1 Feb 2027 non-compliant Play updates blocked.
    Native `.so` ELF alignment — verify Blazium templates + every
    GDExtension/plugin `.so` (NDK r28+ default).
12. Target API treadmill: Play required API 36 for new apps/updates from
    31 Aug 2026 (secondary reporting) — confirm template `targetSdk`; if
    it lags, Play blocks regardless of game quality.
13. Case-sensitive Android filesystem: enforce lowercase `res://` paths.
14. `user://` only reliably writable; saves/settings there, never `res://`;
    test save survival across update + clear-data.
15. Audio latency varies by device/route; no rhythm-tight audio cues;
    verify audio focus on calls/notifications.
16. Unknown CLI args silently ignored (§12.1); exit code alone is not proof.
17. Package-size budget: AAB download target ≤ ~600 MB–1 GB for Chapter 1
    `[Eclipsia]`; Play Asset Delivery if exceeded = another Gradle/plugin
    integration, decide early if world size implies it.

### 15.2 Proof gates `[Eclipsia]`

- **G-Engine:** `--version` matches pin; import PASS; Autowork PASS;
  settings grep clean (analytics/crash/MCP/store off).
- **G-Renderer:** §3.4 benchmark recorded, floor device named, renderer
  decision + tier levers documented before lighting lock.
- **G-Physics:** regression scene PASS on locked engine (Jolt/GodotPhysics),
  interpolation audit (all teleports reset), dash/stair/slope cases.
- **G-Stream:** two-cell navmesh crossing + streaming load/unload soak,
  no hitch beyond budget, memory stable.
- **G-Android:** export → install over previous → cold launch on POCO →
  gameplay → background/foreground → save persists; logcat clean;
  editor+template versions in build log.
- **G-Perf:** benchmark scenes within §11.2 budgets; 30-min thermal soak
  Balanced + Ultra; actual refresh/frame times recorded.
- **G-Asset:** per-asset validation gate §13 before level entry.

### 15.3 Open verifications — do not assume `[Verify]`

1. Blazium 0.9.149: Android SDK Manager present? Template target/min SDK?
   16 KB alignment? ASTC quality modes, texture streaming, touch
   long-press, 3D physics interpolation, Jolt default, Compatibility
   GPUParticles/glow/decals/SSAO — present and working on POCO?
2. Sustained refresh + frame times on POCO Ultra (HyperOS caps, Game Turbo).
3. Mobile vs Compatibility visual/perf delta on one Adreno device.
4. Thermal API plugin worth it now, or dynamic resolution suffices Ch1?
5. Exact `--aw-*` Autowork flags in pinned binary `--help`.
6. Draco refusal + import defaults with one test asset end-to-end.

---

## 16. Sources

Blazium: https://github.com/blazium-games/blazium ·
https://blazium.app/migrate · https://blazium.app/ ·
https://blazium.app/changelog · https://blazium.app/llms.txt ·
https://docs.blazium.games/docs/engines ·
https://docs.blazium.games/docs/crash-reporting ·
https://docs.blazium.app/tutorials/editor/command_line_tutorial.html ·
https://docs.blazium.app/tutorials/editor/ai_agents.html ·
https://docs.blazium.app/classes/class_autowork.html ·
https://docs.blazium.app/classes/class_remotecontrolserver.html ·
https://docs.blazium.app/tutorials/export/exporting_for_android.html

Godot (stable unless noted): https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html ·
https://docs.godotengine.org/en/stable/engine_details/architecture/internal_rendering_architecture.html ·
https://docs.godotengine.org/en/stable/about/list_of_features.html ·
https://docs.godotengine.org/en/stable/about/faq.html ·
https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html ·
https://docs.godotengine.org/en/stable/tutorials/export/android_gradle_build.html ·
https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html ·
https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html ·
https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html ·
https://docs.godotengine.org/en/4.4/tutorials/physics/using_jolt_physics.html ·
https://docs.godotengine.org/en/4.4/tutorials/physics/interpolation/physics_interpolation_introduction.html ·
https://docs.godotengine.org/en/latest/tutorials/rendering/jitter_stutter.html ·
https://docs.godotengine.org/en/4.0/classes/class_characterbody3d.html ·
https://docs.godotengine.org/en/4.0/tutorials/navigation/navigation_introduction_3d.html ·
https://docs.godotengine.org/en/4.2/tutorials/navigation/navigation_using_navigationmeshes.html ·
https://docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationagents.html ·
https://docs.godotengine.org/en/latest/tutorials/animation/animation_tree.html ·
https://docs.godotengine.org/en/4.0/classes/class_multimesh.html ·
https://docs.godotengine.org/en/4.3/tutorials/performance/using_multimesh.html ·
https://docs.godotengine.org/en/4.6/tutorials/3d/using_gridmaps.html ·
https://docs.godotengine.org/en/4.3/tutorials/3d/occlusion_culling.html ·
https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html ·
https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html ·
https://docs.godotengine.org/en/4.2/tutorials/io/background_loading.html ·
https://docs.godotengine.org/en/4.4/tutorials/3d/global_illumination/using_lightmap_gi.html ·
https://docs.godotengine.org/en/4.3/tutorials/3d/3d_antialiasing.html ·
https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html ·
https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_images.html ·
https://docs.godotengine.org/en/4.3/tutorials/assets_pipeline/retargeting_3d_skeletons.html ·
https://docs.godotengine.org/en/4.4/tutorials/scripting/debug/the_profiler.html ·
https://docs.godotengine.org/en/4.4/classes/class_performance.html ·
https://docs.godotengine.org/en/4.4/classes/class_engine.html ·
https://docs.godotengine.org/en/latest/tutorials/inputs/input_examples.html ·
https://docs.godotengine.org/en/4.3/classes/class_displayserver.html ·
https://docs.godotengine.org/en/4.0/about/complying_with_licenses.html ·
https://docs.godotengine.org/en/latest/tutorials/editor/command_line_tutorial.html

Android/device: https://developer.android.com/games/optimize/adpf/thermal ·
https://developer.android.com/guide/practices/page-sizes ·
https://www.mi.com/my/product/poco-x6-pro/specs/ ·
https://docs.blender.org/manual/en/4.4/addons/import_export/scene_gltf2.html

Local: `tools/APPS.md` (Blazium section),
`game/project.godot`,
`game/export_presets.cfg`,
workflows `01`, `08`, `11`, `20`, `24`, `27`.
