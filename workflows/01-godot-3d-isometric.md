# 01 — 3D Isometric Game in Godot / Blazium

> **Project lock:** Eclipsia — story dark-fantasy action RPG, **locked 3D isometric** (not 2D sprites, not free-orbit 3D), Blazium **0.9.149** (Godot 4.8 line), Android mobile-only (no desktop), orthographic iso camera, pixel-style textures/shader, Elyra crystal-shard combat, Briarford town (Chapter 1). Free tools only: Blender 5.2.4, Sculta (source modelling only until its export is proven — see §4), Blazium/Godot editor.
>
> **How to read numbers in this file:** `[sourced]` = taken from a cited source below. `[Eclipsia start]` = a starting budget/decision for this project that an agent must validate in-engine/on-device, not a fact from the web. Never quote an `[Eclipsia start]` number to Neonyne as proven.

## Purpose

Give any agent one repeatable route from an empty scene to a playable isometric area: camera rig → scale/grid contract → Blender→glTF asset pipeline → modular town building (GridMap vs free placement) → movement/input mapping → collision/navigation → seeing Elyra behind roofs/walls → pixel-style look without destroying readability → capture/QC gate. If a step here conflicts with the master directive / canon, canon and the master directive win; flag the conflict instead of silently following this file.

## When to use

- Building or rebuilding any Eclipsia area (Briarford first), interior, or combat arena.
- Adding a new 3D asset type (building kit piece, prop, character, shard/weapon form, enemy).
- Camera, movement-feel, occlusion (roof/wall hiding Elyra), or "it looks flat / grid-like / repetitive" fixes.
- Reviewing another agent's scene before it is called done.
- **Not** for: performance tuning beyond the basics here (use `08-mobile-performance-godot.md`), story/canon decisions, publishing/export approval (owner gate), or 2D sprite work (superseded direction).

## Tools

| Tool | Role | Notes |
|---|---|---|
| Blazium 0.9.149 editor + export templates | Engine, scene building, headless CLI/Autowork tests, real-renderer captures | Blazium 0.9 is the Godot 4.8 line; Godot 4.4–4.8 projects open in Blazium 0.9, and matching-Godot tutorials apply because editor/node/scripting APIs are kept `[sourced]`. Project file may be `project.blazium` (also opens `project.godot`) `[sourced]`. |
| Blender 5.2.4 | Modelling, UVs, rigging/animation, glTF export | Export `.glb`; do not rely on direct `.blend` import for shared/agent work (every machine then needs Blender, imports are slower) `[sourced]`. |
| Sculta | Optional modelling source only | Treat as unproven until one test asset round-trips Sculta → glTF → Blazium with correct scale/UV/material. Never make Sculta the only copy of an asset. |
| GDScript | Gameplay, camera rig, occlusion fade, tools | Keep hot loops small; see workflow 08 for CPU rules. |
| In-engine capture | Visual proof | Real Blazium renderer only for visual verdicts; no mock/PIL/concept substitutes (master directive). Screenshots go to Neonyne only when asked. |

**Blazium version trap `[sourced]`:** Android games made with Blazium 0.9.83–0.9.142 could close at start; 0.9.149 fixes this, and the fix requires updating editor **and** export templates, deleting `android/build` if present, and re-exporting. If an Android build closes instantly, check template version before debugging gameplay.

---

## Step-by-step workflow

### 1. Lock the scale + grid contract before modelling anything

Write these into the area ticket; every asset in the area obeys them.

- [ ] **1 unit = 1 metre** in Blender and Godot `[sourced: Blender→Godot guides]`. Characters modelled facing Blender **−Y** become Godot **+Z** (model-front convention); Godot is right-handed, Y-up, camera forward −Z `[sourced]`.
- [ ] **Module size `[Eclipsia start]`:** Briarford kit on a **2 m** planning grid (walls/floors 2×2 m, houses in 2 m multiples, door clear width ≥ 1.2 m, storey height 3 m). Props may sit off-grid; building shells may not. Change this only by a recorded decision — rescaling a kit after placement breaks collision, navmesh and lightmaps together.
- [ ] **Elyra reference `[Eclipsia start]`:** capsule radius ~0.35 m, height ~1.7 m; every doorway, stair and bridge is tested with her capsule, not by eye.
- [ ] **Pivot rule:** buildings/props pivot at ground-contact centre of footprint; characters at feet centre; shards at their spin centre. No pivot = no import.
- [ ] **Naming:** `kit_briar_wall_2m`, `prop_briar_lamp`, `char_elyra`, `shard_blade`, with collision suffixes where used (§4). Names are API — scripts, MeshLibrary items and tickets reference them.

### 2. Build the orthographic camera rig (one rig, reused everywhere)

Classic approach: a `Node3D` pivot at the fixed iso angle, `Camera3D` child pulled back along the pivot axis, projection orthogonal; zoom = camera `size` (world units visible vertically), not camera distance `[sourced]`.

- [ ] Scene: `CameraRig (Node3D) → Camera3D`. Pivot rotation candidates: **pitch −30°, yaw 45°** = 2:1 dimetric (ground lines at 26.565° on screen) vs **pitch −35.264°, yaw 45°** = true isometric `[sourced; see 50 §2]`. ⚠️ 26.57° is the screen ground-line slope, **not** a camera pitch — earlier wording here was wrong, corrected 2026-12-27. Pick **one** via the 50 §2 phone A/B, record it, never mix per-area.
- [ ] Camera: `Projection = Orthogonal`, `Size` = zoom knob (start **10–14** world units vertical for town combat `[Eclipsia start]`; a sourced example rig uses Size 10, camera at local Z 20, Far 100 `[sourced]`), `Near` as large as clipping allows, `Far` as small as the area allows (depth precision + culling; see workflow 08).
- [ ] Follow: lerp pivot toward Elyra with frame-rate-independent smoothing, e.g. `pos = pos.lerp(target, 1.0 - exp(-speed * delta))` `[sourced pattern]`; add a small look-ahead in movement/aim direction `[Eclipsia start]`, clamped so the town edge never shows void.
- [ ] **No free rotation** in normal play (locked iso). If a debug orbit is added, it must be debug-only and off in exports.
- [ ] Camera bounds per area (min/max pivot XZ) + soft push at edges; interiors get their own bounds/zoom.
- [ ] Test at 16:9, tall phone aspect, and desktop ultrawide-ish: ortho `size` fixes vertical view, horizontal view grows with aspect — check that combat telegraphs and UI safe areas still work on the narrowest phone.

**Pitfall:** moving an ortho camera closer does not zoom; agents repeatedly "fix framing" by moving the camera and only change near/far clipping. Zoom = `size`. Pan = pivot target.

### 3. Movement + input must be camera-relative

- [ ] Elyra: `CharacterBody3D` + `CollisionShape3D` (capsule) + visual child. Defaults to know: `floor_max_angle` 45° (0.785 rad), `floor_snap_length` 0.1, `safe_margin` 0.001, `max_slides` 6 `[sourced]`. No built-in step-up: stairs need ramp colliders or explicit step logic `[sourced]`.
- [ ] Convert stick/WASD input through camera yaw: screen-up = away from camera on the ground plane. With yaw 45°, raw input axes feel diagonal-wrong if this is skipped — this is the #1 iso movement bug.
- [ ] Facing/aim: soft auto-aim direction is separate from movement direction; shard forms aim in world space, telegraphs drawn on ground plane.
- [ ] Dash: fixed distance/time, i-frames per combat design, collision still resolved via `move_and_slide()` each physics tick; never teleport through walls to fake a dash.
- [ ] Touch: virtual stick direction uses the same camera-relative transform as WASD; test diagonal movement speed is normalised (no √2 speed bonus).
- [ ] Slope/stair test strip in a test scene: ramp ≤45°, stair-as-ramp, curb, bridge edge, doorway. Record `floor_snap_length`/`safe_margin` changes with the failing case, not by vibes.

### 4. Blender → glTF → Blazium asset pipeline

glTF 2.0 is Godot's recommended scene format; `.glb` is the smallest, self-contained option `[sourced]`.

**In Blender, before export:**
- [ ] Apply transforms on meshes **and** armatures (unapplied scale breaks skinning/collision/retargeting) `[sourced]`.
- [ ] Principled BSDF + image textures only; bake procedural nodes to textures — procedurals do not export `[sourced]`.
- [ ] Backface culling on in material settings unless double-sided is intentional (foliage cards, cloak) `[sourced]`.
- [ ] Triangulation predictable: Triangulate modifier + Apply Modifiers, so Godot does not re-triangulate n-gons differently `[sourced]`.
- [ ] UVs present even for flat-colour pixel-style assets (lightmap UV2 can be generated on import, but albedo UVs are yours).
- [ ] Collision intent in names: `-col` (visible mesh + collision), `-convcol`, `-colonly` (collision only), `-rigid` `[sourced]`. Prefer simple authored collision (boxes/capsules/convex) over trimesh for anything Elyra/enemies touch repeatedly.
- [ ] Animation actions stashed/active; looping clips named with `loop`/`cycle` so Godot sets the loop flag `[sourced]`; Export Deformation Bones Only **on** when blend shapes exist `[sourced]`.

**Export settings `[sourced]`:** Format glTF Binary `.glb`; `+Y Up` on; Apply Modifiers on; Materials = Export; **Compression off** (Godot refuses Draco/meshopt-compressed glTF); Selected Objects on for kit pieces so cameras/lights/reference meshes stay out.

**In Blazium import dock:**
- [ ] Commit the `.import` file next to the asset; `.godot/` cache is regenerated, source file is never modified `[sourced]`.
- [ ] Set per-asset: Generate LODs (distance-visible geometry), Create Shadow Meshes where useful, Light Baking = Static Lightmaps for static town geometry (auto UV2), tangents only if normal maps need them.
- [ ] Materials live **in the mesh slots**, not only on the node — GridMap/MeshLibrary ignores node materials `[sourced]`.
- [ ] Inherited scene wrapper for gameplay assets (add collision, scripts, shard sockets there) so re-import never wipes hand work.
- [ ] One-asset proof before a batch: import → place at 1× scale next to Elyra capsule → capture. Batch-importing 40 unproven assets multiplies one scale/pivot error by 40.

### 5. Build the town: GridMap for kit, free placement for identity

GridMap is Godot's 3D tile system: a MeshLibrary of meshes placed on a grid, with per-item collision/navigation `[sourced]`. It is an optimised mesh placer, **not** a general node placer `[sourced]`.

Use **GridMap** for: floors, streets, walls, roofs, fences, repeated structural kit.
Use **free-placed scenes** for: hero buildings, shrine, market stalls with interaction, lamps with lights, NPC posts, anything with a script/light/unique silhouette. A town made only of GridMap tiles is exactly how "flat, grid-like, repetitive" happens.

- [ ] MeshLibrary source scene: root `Node3D`, each child a `MeshInstance3D` with material in mesh slot, ≤1 `StaticBody3D` child (collision shapes), ≤1 `NavigationRegion3D` child `[sourced format]`. Export via Scene → Export As → MeshLibrary `[sourced]`.
- [ ] GridMap `cell_size` matches kit module (2 m start); decide `Center Y` deliberately (docs example unchecks it `[sourced]`) and never change cell size after painting.
- [ ] Lightmap UV2: reused if present, else auto-generated at 0.1 texel size on bake; set import Light Baking/texel size **before** converting to MeshLibrary — changing it later does not update the library `[sourced]`.
- [ ] Anti-grid composition `[Eclipsia start]`: rotate/flip variants, break street lines with a plaza/focal point (shrine/well), vary roof heights/colours within the heraldry palette, cluster props at functional spots (stalls by market, barrels by workshop), leave negative space that has a reason (garden, graveyard, training yard). Ground gets macro/medium/micro variation (material families, worn paths, elevation) — decorations on flat ground do not count as fixing the ground.
- [ ] Elevation: terraces/steps/ramps designed in the blockout, with collision ramps matching visuals; no floating props, check object-ground contact in capture.
- [ ] Chunk large areas into spatial pieces (per street/block) so frustum/occlusion culling and streaming have something to cull; one giant merged town mesh defeats culling and lightmap resolution.

### 6. Collision, physics layers, navigation

- [ ] Layer table written down before building (example `[Eclipsia start]`: 1 world static, 2 Elyra, 3 enemies, 4 NPCs, 5 projectiles/shards, 6 interactables/triggers, 7 camera-occlusion ray only). Every body/area sets layer+mask from the table; "collides with everything" is a bug.
- [ ] Static town collision: simple shapes, no trimesh on stairs/doorways; invisible blockers only where visuals already imply blocking (fence line, cliff edge) — invisible walls in open-looking space feel broken.
- [ ] Navigation: `NavigationRegion3D` + baked `NavigationMesh` for walkable area; `NavigationAgent3D` child on NPCs/enemies; agent radius/height/max-climb/max-slope in the bake must match the character or agents clip corners and stick on steps `[sourced]`. Defaults seen in guides: radius 0.5 m, height 1.5 m, max climb 0.25 m, max slope 45° `[sourced]` — tune to Elyra/NPC capsules.
- [ ] Wait one physics frame before first nav query; with avoidance on, move in the `velocity_computed` callback with the safe velocity, not also in `_physics_process` (double-move jitter) `[sourced]`.
- [ ] Re-bake navmesh after any layout change; GridMap nav cell size must match NavigationServer map cell size to merge across cells `[sourced]`. Debug → Visible Navigation on during area QC.
- [ ] Enemies that only fight in arenas may use direct steering + separation instead of full nav — decide per enemy, do not pay nav cost for a slime in a circle.

### 7. Seeing Elyra behind roofs and walls (iso occlusion)

Locked iso guarantees Elyra will walk behind houses/trees. Choose per building type, implement once as a system:

1. **Design it away first:** keep tall geometry on the far side of streets/plazas, low fences/hedges on the camera side, roof overhangs shallow. Cheapest occlusion fix is level design.
2. **Roof fade / cutaway:** interior or behind-house areas fade the roof (dither/screen-door fade preferred over alpha blend: cheaper, no sorting mess, stays in palette) `[sourced pattern]`. Separate interior scenes are the other classic family — door warp, no cutaway problem, inside need not match footprint `[sourced]`. `[Eclipsia start]` Briarford houses: fade roof + front wall stub when Elyra enters footprint (Area3D trigger); quest interiors may be separate scenes.
3. **See-through occluder:** raycast camera→Elyra (feet/chest/head); occluding building fades as a whole or opens a dithered hole; require 2-of-3 rays blocked briefly (~0.2 s in one sourced implementation) so lamp posts/eaves do not flicker it `[sourced pattern]`. Shadows stay solid (dithered shadow = checkerboard floor) `[sourced]`. Implement our own in GDScript/shader — **free tools only: do not buy the cited add-ons**; they are pattern references only.
4. **Silhouette/x-ray:** draw Elyra outline through occluders as a safety net even with fade, so combat behind a tree never loses her.

- [ ] Occlusion system tested: behind house, inside house, behind tree, behind market stall, enemy behind house (enemies get telegraph visibility rule too), two buildings in a row.
- [ ] Faded materials are shared-resource safe: never mutate a shared material per-building (duplicate or shader uniform per instance), or the whole street fades.

### 8. Pixel-style look on real 3D (textures + shader, not fake 2D)

Two independent levers — do not confuse them:

**A. Pixel-style textures on 3D meshes (default for Eclipsia):**
- [ ] Low-res albedo textures (e.g. 64–256 px per kit piece `[Eclipsia start]`), `texture_filter = Nearest` on materials (3D materials do not inherit the canvas default; set per material or via a load-time pass) `[sourced]`.
- [ ] Texel density consistent across kit (same px per metre) or the town looks like mixed games. Record px/m in the kit ticket.
- [ ] Mipmaps on for 3D textures (shimmer at iso distance is worse than slight softness); test nearest+mipmap look in motion, not stills.
- [ ] Palette discipline: shared palette/atlas per area where possible; strong value contrast between Elyra, enemies, ground, interactables. Elyra (white hair/shards, black cloak, purple accent) must pop on every ground material — capture her on each.
- [ ] Lighting carries form: one directional sun + baked/ambient fill (workflow 08); flat unlit materials + pixel textures = flat town. Vertex-colour AO / baked AO in textures for contact grounding.

**B. Low-resolution render + nearest upscale (optional, decide by test):**
- [ ] SubViewport technique: 3D scene inside `SubViewportContainer (stretch=true, stretch_shrink=N)` → `SubViewport` (camera inside), container texture filter Nearest, UI outside at native res; `stretch_shrink=4` on 1920×1080 renders 480×270 `[sourced]`. Disable MSAA/FXAA/TAA for that viewport or pixel edges blur `[sourced]`. 3D picking needs `physics_object_picking=true` on the SubViewport `[sourced]`.
- [ ] Known costs: sub-texel camera shimmer (needs camera snapping + offset compensation for true pixel-perfect), text/telegraph readability, phone aspect handling. `[Eclipsia start]` Only adopt if a Briarford A/B capture clearly beats lever A on phone; otherwise pixel textures + nearest + resolution scaling (workflow 08) is the safer production route.
- [ ] Outline/toon shader only if it survives Mobile renderer: depth/normal-texture outline techniques that need Forward+ (`hint_normal_roughness_texture`) will not work on Mobile/Compatibility `[sourced]` — check renderer support before designing around any shader.

### 9. Elyra + crystal shards in 3D

- [ ] Elyra visual is a skinned mesh (or rigid-part rig) under the CharacterBody3D; animation states: idle, run (8-way blend by camera-relative direction or free facing), dash, attack per form, hit, death/respawn. Facing turns smoothly; feet do not slide at run speed (match anim speed to move speed).
- [ ] Shards are separate meshes (shared mesh + shared material) orbiting/assembling into Dual Blades / Sword / Scythe forms; forms are shard arrangements, not solid standalone weapon sprites (canon). Pool shard nodes; never instantiate/free per attack.
- [ ] Shard material: emissive + fresnel-ish rim via cheap shader; fake glow with emissive + a sprite halo before reaching for bloom/glow post (workflow 08). Transparent shard trails are overdraw — cap count/size, prefer alpha-scissor/hash or additive with small quads, test on device.
- [ ] Hit feedback in 3D: hit-stop, shard flash, ground telegraph decal/quad, damage numbers as UI-space labels projected from world (readable at phone size), enemy flash via material uniform (unique per enemy instance).
- [ ] Ultimate self-damage + form enhancement readable: Elyra/shard colour state change + HUD, not only a particle burst.

### 10. Area build order (Briarford template)

1. **Blockout:** ground plane(s), street/plaza layout, building footprints as boxes, elevation, camera bounds. Capture from game camera. Judge circulation/focal point before art.
2. **Kit proof:** one house, one wall run, street, roof, door, lamp, tree, stall — full pipeline (model→glb→import→collision→material→capture next to Elyra).
3. **Greybox→kit swap** street by street; collision + navmesh updated with each swap.
4. **Occlusion + interiors** for every enterable/behind-able building.
5. **Lighting pass:** sun angle locked for iso readability (shadows fall where they ground objects, not across faces), baked lightmaps for static kit, lamps as emissive + few real lights.
6. **Props + storytelling:** functional clusters, heraldry banners (consistent design), signs, clutter with collision only where it blocks.
7. **NPC/enemy placement + nav test**, quest triggers, sanctuary/respawn point.
8. **Capture set:** plaza, street, behind-house, interior, combat vs 3+ enemies, night/lamp shot if applicable — real renderer, phone aspect + desktop aspect.
9. **Independent QC** (maker does not self-QC): checklist below signed by a different agent; PASS/FAIL/BLOCKED/NOT RUN reported honestly.

## Checklists

### New asset intake
- [ ] Scale/pivot/naming per §1; 1 unit = 1 m; front = Blender −Y
- [ ] Transforms applied; procedural nodes baked; backface culling intentional
- [ ] Collision suffix/shape authored, simple shapes preferred
- [ ] Exported `.glb`, compression off, selected objects only
- [ ] Import settings set (LOD/shadow mesh/light baking), `.import` committed
- [ ] Placed next to Elyra capsule, captured, texel density matches kit

### New area / Briarford street
- [ ] Blockout captured and approved for layout before kit art
- [ ] Camera rig instance (locked angle), bounds set, phone+desktop aspect checked
- [ ] Movement camera-relative; dash/aim tested in street and plaza
- [ ] Collision layers from table; no invisible walls in open-looking space
- [ ] Navmesh baked, Visible Navigation checked, NPC route walked end-to-end
- [ ] Roof/wall occlusion works behind + inside every building
- [ ] Elyra readable on every ground material; enemies/telegraphs readable in combat capture
- [ ] No placeholder/greybox left in the shipped scene; placeholders deleted after replacement
- [ ] Independent QC capture review done (not the maker)

### Camera change request
- [ ] Angle/size change recorded as a project decision (affects every area, telegraphs, occlusion, art)
- [ ] All existing areas re-captured at new angle before calling it done

## Settings / numbers (sourced vs starting points)

| Setting | Value | Status |
|---|---|---|
| Camera pitch/yaw | −30°/45° (2:1 dimetric) vs −35.264°/45° (true iso) | `[sourced]` options (50 §2) — A/B on phone, pick one, lock it |
| Camera example rig | Ortho, Size 10, local Z 20, Far 100 | `[sourced]` example |
| Town zoom Size | 10–14 vertical world units | `[Eclipsia start]` validate by capture |
| Module grid | 2 m kit, 3 m storey, door ≥1.2 m | `[Eclipsia start]` |
| CharacterBody3D defaults | floor angle 45°, snap 0.1, safe margin 0.001, max slides 6 | `[sourced]` defaults |
| NavMesh bake defaults | radius 0.5, height 1.5, climb 0.25, slope 45° | `[sourced]` defaults — tune to capsule |
| SubViewport pixelation | stretch_shrink 4 @1080p → 480×270, nearest upscale, AA off | `[sourced]` technique, optional |
| GridMap lightmap UV2 | auto texel 0.1 if UV2 absent | `[sourced]` |
| Occluder fade trigger | 2-of-3 rays, ~0.2 s | `[sourced]` pattern from a commercial add-on — reimplement, do not buy |

## Pitfalls

- **Zooming by moving the ortho camera** — only clipping changes. Zoom = `size`.
- **Input not camera-relative** — movement feels rotated 45°; test screen-up first.
- **Direct `.blend` import as the team pipeline** — breaks on machines without Blender/CI; ship `.glb` `[sourced]`.
- **Draco/meshopt-compressed glTF** — Godot refuses it; compression off `[sourced]`.
- **Node materials on MeshLibrary items** — ignored; material must be in mesh slot `[sourced]`.
- **Changing GridMap cell size / lightmap settings after painting/baking** — misalignment and stale UV2; set before, or rebuild.
- **Trimesh collision everywhere** — snagging, cost, navmesh noise. Simple shapes + ramp stairs.
- **Shared material mutation for fades/flashes** — whole street/enemy group changes. Unique instance or shader uniform.
- **Forward+-only shader designed as core look** (normal-roughness outlines, SDFGI, SSAO/SSR) — silently absent on Mobile renderer; design for Mobile, enhance on desktop only if it degrades gracefully.
- **Pixel-perfect SubViewport without camera snapping** — shimmering edges in motion; stills lie, test moving.
- **All-GridMap town** — repetitive grid look Neonyne rejects. Kit for structure, hand-placed hero pieces for identity.
- **Template/editor version mismatch on Android** — instant-close builds; 0.9.149 + matching templates + delete stale `android/build` `[sourced]`.

## Eclipsia-specific notes

- **Briarford (Ch1)** is the proof area for every system here: camera lock, kit grid, occlusion, nav, shard combat readability, phone performance. Do not build later regions' kits until Briarford passes independent QC.
- **Elyra identity** (C Battlefield Wanderer, hood off: short white bob, red eyes/gems, gold halo/ear units, tattered black cloak, purple scarf/lining, black armour dress, mechanical gloves/boots, white shards separate) must read at town zoom on a phone — silhouette + value contrast first, detail second. Identity changes are an owner gate.
- **Shard forms** (Dual Blades, Sword, Scythe first; 3 skills + self-damaging ultimate each) are assembled shards in 3D; animation/aim/telegraphs designed in world space, not screen space.
- **Heraldry/consistency:** banners/flags one consistent design family (navy banner, small red cross per asset list); white crystal = Elyra/sanctuary only; corruption never in Briarford plaza (canon/asset-list rules).
- **Open world later, dense town first:** chunking/streaming decisions (§5) must not paint Chapter 1 into a corner, but streaming is not a reason to delay a playable Briarford.
- **No placeholders in shipped scenes;** greybox is a build stage, deleted/replaced before QC. Asset-final = independent QC, never maker self-QC.
- **Captures:** internal real-renderer capture mandatory for visual work; send to Neonyne only when asked.

## Sources

- Blazium migration / version lines (0.9 = Godot 4.8, project file, matching tutorials): https://blazium.app/migrate
- Blazium engines docs (0.9.149 Android instant-close fix, template update): https://docs.blazium.games/docs/engines
- Orthographic follow-camera rig (Size zoom, exp-lerp follow; pitch terminology corrected in 50 §2): https://sokolinski.com/skille/en/s/godot-orthographic-follow-camera-b8e4b6
- Orthographic camera pan/zoom (size = zoom, fixed angle placement): https://flockbay.dev/guides/godot-3d-camera/
- 3D pixel-art world config (ortho camera, pixel size, grid snapping): https://radiantsloth.com/2021/05/devlog-3-pixel-art-rendering/
- Godot importing 3D scenes (glTF recommended, .blend route, axis conventions): https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html
- Blender to Godot (import routes, suffix hints, compression refusal, reimport safety): https://www.zachsimms.com/3d/export/godot/
- Using GridMaps (MeshLibrary format, collision/nav/lightmaps): https://docs.godotengine.org/en/4.7/tutorials/3d/using_gridmaps.html
- Godot 3D pixelation SubViewport technique (stretch_shrink, nearest, AA off, picking): https://github.com/mrhewbuc/xenodot-forge/blob/HEAD/game-config/skills/godot-3d-pixelation/SKILL.md
- Crisp pixel art settings (nearest filter, SubViewport filter trap, shader textures): https://neverknights.de/en/tutorials/godot-pixel-art-setup/
- NavigationAgent3D (bake settings, avoidance callback, one-frame wait): https://calculator-toolbox.com/apps/learn/godot/navigation-3d/
- CharacterBody3D class (floor/snap/margin defaults): https://docs.godotengine.org/en/4.3/classes/class_characterbody3d.html
- See-through walls pattern reference (paid add-on — pattern only, do not buy): https://petaf.itch.io/see-through-walls-godot
- Buildings/interiors/occlusion families (separate interiors vs cutaway, dither fade): https://doctorallen.github.io/tycho/docs/study/notes/buildings_interiors_sorting.html
- Resolution scaling (bilinear all renderers, FSR Forward+ only, scale maths): https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html
