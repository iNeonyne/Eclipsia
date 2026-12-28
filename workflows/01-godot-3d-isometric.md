# 01 — 3D Isometric Game in Godot / Blazium

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project lock (2026-12-28):** Eclipsia — story dark-fantasy action RPG, **HD-2D: detailed 2D cast (Elyra/NPC 256×384 sprites, 8 directions guaranteed / 16 stretch) in an isometric 3D town** (ortho ~9 m, 128 px/m; not free-orbit 3D, not a 3D Elyra), Blazium **0.9.149** (Godot 4.8 line) + GDScript, Android mobile-only (no desktop), 12 white crystal shards as separate 2D sprites, Briarford town (Chapter 1). Local tools present: Blazium + Blender + Git LFS only (Sculta etc. NOT INSTALLED locally).
>
> **How to read numbers in this file:** `[Sourced]` = taken from a cited source below. `[Proposal — start]` = a starting budget/decision for this project that an agent must validate in-engine/on-device, not a fact from the web. Never quote an `[Proposal — start]` number to Neonyne as proven.

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns scene presentation/sorting (§11–§12) and the EF7/EF8 grounding/shared-light mechanics; 04 owns the cohesion numbers (density ratio, value/saturation bands, selout, H-scale).


## Purpose

Give any agent one repeatable route from an empty scene to a playable isometric area: camera rig → scale/grid contract → Blender→glTF asset pipeline → modular town building (GridMap vs free placement) → movement/input mapping → collision/navigation → seeing Elyra behind roofs/walls → pixel-style look without destroying readability → capture/QC gate. If a step here conflicts with the master directive / canon, canon and the master directive win; flag the conflict instead of silently following this file.

## When to use

- Building or rebuilding any Eclipsia area (Briarford first), interior, or combat arena.
- Adding a new 3D asset type (building kit piece, prop, character, shard/weapon form, enemy).
- Camera, movement-feel, occlusion (roof/wall hiding Elyra), or "it looks flat / grid-like / repetitive" fixes.
- Reviewing another agent's scene before it is called done.
- **Not** for: performance tuning beyond the basics here (use `08-mobile-performance-godot.md`), story/canon decisions, publishing/export approval (owner gate), or 2D sprite authoring craft (04/31/05 §16D–§16E own it; this file owns in-engine HD-2D presentation §11–§12).

## Tools

| Tool | Role | Notes |
|---|---|---|
| Blazium 0.9.149 editor + export templates | Engine, scene building, headless CLI/Autowork tests, real-renderer captures | Blazium 0.9 is the Godot 4.8 line; Godot 4.4–4.8 projects open in Blazium 0.9, and matching-Godot tutorials apply because editor/node/scripting APIs are kept `[Sourced]`. Project file may be `project.blazium` (also opens `project.godot`) `[Sourced]`. |
| Blender 5.2.4 | Modelling, UVs, rigging/animation, glTF export | Export `.glb`; do not rely on direct `.blend` import for shared/agent work (every machine then needs Blender, imports are slower) `[Sourced]`. |
| Sculta (NOT INSTALLED locally) | Historical/research mention only | Treat as unproven until one test asset round-trips Sculta → glTF → Blazium with correct scale/UV/material. Never make Sculta the only copy of an asset. |
| GDScript | Gameplay, camera rig, occlusion fade, tools | Keep hot loops small; see workflow 08 for CPU rules. |
| In-engine capture | Visual proof | Real Blazium renderer only for visual verdicts; no mock/PIL/concept substitutes (master directive). Screenshots go to Neonyne only when asked. |

**Blazium version trap `[Sourced]`:** Android games made with Blazium 0.9.83–0.9.142 could close at start; 0.9.149 fixes this, and the fix requires updating editor **and** export templates, deleting `android/build` if present, and re-exporting. If an Android build closes instantly, check template version before debugging gameplay.

---

## Step-by-step workflow

### 1. Lock the scale + grid contract before modelling anything

Write these into the area ticket; every asset in the area obeys them.

- [ ] **1 unit = 1 metre** in Blender and Godot `[Sourced: Blender→Godot guides]`. Characters modelled facing Blender **−Y** become Godot **+Z** (model-front convention); Godot is right-handed, Y-up, camera forward −Z `[Sourced]`.
- [ ] **Module size `[Proposal — start]`:** Briarford kit on a **2 m** planning grid (walls/floors 2×2 m, houses in 2 m multiples, door clear width ≥ 1.2 m, storey height 3 m). Props may sit off-grid; building shells may not. Change this only by a recorded decision — rescaling a kit after placement breaks collision, navmesh and lightmaps together.
- [ ] **Elyra reference `[Proposal — start]`:** capsule radius ~0.35 m, height ~1.7 m; every doorway, stair and bridge is tested with her capsule, not by eye.
- [ ] **Pivot rule:** buildings/props pivot at ground-contact centre of footprint; characters at feet centre; shards at their spin centre. No pivot = no import.
- [ ] **Naming:** `kit_briar_wall_2m`, `prop_briar_lamp`, `char_elyra`, `shard_blade`, with collision suffixes where used (§4). Names are API — scripts, MeshLibrary items and tickets reference them.

### 2. Build the orthographic camera rig (one rig, reused everywhere)

Classic approach: a `Node3D` pivot at the fixed iso angle, `Camera3D` child pulled back along the pivot axis, projection orthogonal; zoom = camera `size` (world units visible vertically), not camera distance `[Sourced]`.

- [ ] Scene: `CameraRig (Node3D) → Camera3D`. Pivot rotation candidates: **pitch −30°, yaw 45°** = 2:1 dimetric (ground lines at 26.565° on screen) vs **pitch −35.264°, yaw 45°** = true isometric `[Sourced; see 50 §2]`. ⚠️ 26.57° is the screen ground-line slope, **not** a camera pitch — earlier wording here was wrong, corrected 2026-12-27. Pick **one** via the 50 §2 phone A/B, record it, never mix per-area.
- [ ] Camera: `Projection = Orthogonal`, `Size` = zoom knob (current lock ortho **~9 m** vertical for town; older 10–14 start superseded `[Proposal — start]`; a sourced example rig uses Size 10, camera at local Z 20, Far 100 `[Sourced]`), `Near` as large as clipping allows, `Far` as small as the area allows (depth precision + culling; see workflow 08).
- [ ] Follow: lerp pivot toward Elyra with frame-rate-independent smoothing, e.g. `pos = pos.lerp(target, 1.0 - exp(-speed * delta))` `[Sourced pattern]`; add a small look-ahead in movement/aim direction `[Proposal — start]`, clamped so the town edge never shows void.
- [ ] **No free rotation** in normal play (locked iso). If a debug orbit is added, it must be debug-only and off in exports.
- [ ] Camera bounds per area (min/max pivot XZ) + soft push at edges; interiors get their own bounds/zoom.
- [ ] Test at 16:9 and tall phone aspects (mobile-only; no desktop target): ortho `size` fixes vertical view, horizontal view grows with aspect — check that combat telegraphs and UI safe areas still work on the narrowest phone.

**Pitfall:** moving an ortho camera closer does not zoom; agents repeatedly "fix framing" by moving the camera and only change near/far clipping. Zoom = `size`. Pan = pivot target.

### 3. Movement + input must be camera-relative

- [ ] Elyra: `CharacterBody3D` + `CollisionShape3D` (capsule) + visual child. Defaults to know: `floor_max_angle` 45° (0.785 rad), `floor_snap_length` 0.1, `safe_margin` 0.001, `max_slides` 6 `[Sourced]`. No built-in step-up: stairs need ramp colliders or explicit step logic `[Sourced]`.
- [ ] Convert touch-stick input through camera yaw (editor WASD is debug only, never a target): screen-up = away from camera on the ground plane. With yaw 45°, raw input axes feel diagonal-wrong if this is skipped — this is the #1 iso movement bug.
- [ ] Facing/aim: soft auto-aim direction is separate from movement direction; shard forms aim in world space, telegraphs drawn on ground plane.
- [ ] Dash: fixed distance/time, i-frames per combat design, collision still resolved via `move_and_slide()` each physics tick; never teleport through walls to fake a dash.
- [ ] Touch: virtual stick direction uses the camera-relative transform; test diagonal movement speed is normalised (no √2 speed bonus).
- [ ] Slope/stair test strip in a test scene: ramp ≤45°, stair-as-ramp, curb, bridge edge, doorway. Record `floor_snap_length`/`safe_margin` changes with the failing case, not by vibes.

### 4. Blender → glTF → Blazium asset pipeline

glTF 2.0 is Godot's recommended scene format; `.glb` is the smallest, self-contained option `[Sourced]`.

**In Blender, before export:**
- [ ] Apply transforms on meshes **and** armatures (unapplied scale breaks skinning/collision/retargeting) `[Sourced]`.
- [ ] Principled BSDF + image textures only; bake procedural nodes to textures — procedurals do not export `[Sourced]`.
- [ ] Backface culling on in material settings unless double-sided is intentional (foliage cards, cloak) `[Sourced]`.
- [ ] Triangulation predictable: Triangulate modifier + Apply Modifiers, so Godot does not re-triangulate n-gons differently `[Sourced]`.
- [ ] UVs present even for flat-colour pixel-style assets (lightmap UV2 can be generated on import, but albedo UVs are yours).
- [ ] Collision intent in names: `-col` (visible mesh + collision), `-convcol`, `-colonly` (collision only), `-rigid` `[Sourced]`. Prefer simple authored collision (boxes/capsules/convex) over trimesh for anything Elyra/enemies touch repeatedly.
- [ ] Animation actions stashed/active; looping clips named with `loop`/`cycle` so Godot sets the loop flag `[Sourced]`; Export Deformation Bones Only **on** when blend shapes exist `[Sourced]`.

**Export settings `[Sourced]`:** Format glTF Binary `.glb`; `+Y Up` on; Apply Modifiers on; Materials = Export; **Compression off** (Godot refuses Draco/meshopt-compressed glTF); Selected Objects on for kit pieces so cameras/lights/reference meshes stay out.

**In Blazium import dock:**
- [ ] Commit the `.import` file next to the asset; `.godot/` cache is regenerated, source file is never modified `[Sourced]`.
- [ ] Set per-asset: Generate LODs (distance-visible geometry), Create Shadow Meshes where useful, Light Baking = Static Lightmaps for static town geometry (auto UV2), tangents only if normal maps need them.
- [ ] Materials live **in the mesh slots**, not only on the node — GridMap/MeshLibrary ignores node materials `[Sourced]`.
- [ ] Inherited scene wrapper for gameplay assets (add collision, scripts, shard sockets there) so re-import never wipes hand work.
- [ ] One-asset proof before a batch: import → place at 1× scale next to Elyra capsule → capture. Batch-importing 40 unproven assets multiplies one scale/pivot error by 40.

### 5. Build the town: GridMap for kit, free placement for identity

GridMap is Godot's 3D tile system: a MeshLibrary of meshes placed on a grid, with per-item collision/navigation `[Sourced]`. It is an optimised mesh placer, **not** a general node placer `[Sourced]`.

Use **GridMap** for: floors, streets, walls, roofs, fences, repeated structural kit.
Use **free-placed scenes** for: hero buildings, shrine, market stalls with interaction, lamps with lights, NPC posts, anything with a script/light/unique silhouette. A town made only of GridMap tiles is exactly how "flat, grid-like, repetitive" happens.

- [ ] MeshLibrary source scene: root `Node3D`, each child a `MeshInstance3D` with material in mesh slot, ≤1 `StaticBody3D` child (collision shapes), ≤1 `NavigationRegion3D` child `[Sourced format]`. Export via Scene → Export As → MeshLibrary `[Sourced]`.
- [ ] GridMap `cell_size` matches kit module (2 m start); decide `Center Y` deliberately (docs example unchecks it `[Sourced]`) and never change cell size after painting.
- [ ] Lightmap UV2: reused if present, else auto-generated at 0.1 texel size on bake; set import Light Baking/texel size **before** converting to MeshLibrary — changing it later does not update the library `[Sourced]`.
- [ ] Anti-grid composition `[Proposal — start]`: rotate/flip variants, break street lines with a plaza/focal point (shrine/well), vary roof heights/colours within the heraldry palette, cluster props at functional spots (stalls by market, barrels by workshop), leave negative space that has a reason (garden, graveyard, training yard). Ground gets macro/medium/micro variation (material families, worn paths, elevation) — decorations on flat ground do not count as fixing the ground.
- [ ] Elevation: terraces/steps/ramps designed in the blockout, with collision ramps matching visuals; no floating props, check object-ground contact in capture.
- [ ] Chunk large areas into spatial pieces (per street/block) so frustum/occlusion culling and streaming have something to cull; one giant merged town mesh defeats culling and lightmap resolution.

### 6. Collision, physics layers, navigation

- [ ] Layer table written down before building (example `[Proposal — start]`: 1 world static, 2 Elyra, 3 enemies, 4 NPCs, 5 projectiles/shards, 6 interactables/triggers, 7 camera-occlusion ray only). Every body/area sets layer+mask from the table; "collides with everything" is a bug.
- [ ] Static town collision: simple shapes, no trimesh on stairs/doorways; invisible blockers only where visuals already imply blocking (fence line, cliff edge) — invisible walls in open-looking space feel broken.
- [ ] Navigation: `NavigationRegion3D` + baked `NavigationMesh` for walkable area; `NavigationAgent3D` child on NPCs/enemies; agent radius/height/max-climb/max-slope in the bake must match the character or agents clip corners and stick on steps `[Sourced]`. Defaults seen in guides: radius 0.5 m, height 1.5 m, max climb 0.25 m, max slope 45° `[Sourced]` — tune to Elyra/NPC capsules.
- [ ] Wait one physics frame before first nav query; with avoidance on, move in the `velocity_computed` callback with the safe velocity, not also in `_physics_process` (double-move jitter) `[Sourced]`.
- [ ] Re-bake navmesh after any layout change; GridMap nav cell size must match NavigationServer map cell size to merge across cells `[Sourced]`. Debug → Visible Navigation on during area QC.
- [ ] Enemies that only fight in arenas may use direct steering + separation instead of full nav — decide per enemy, do not pay nav cost for a slime in a circle.

### 7. Seeing Elyra behind roofs and walls (iso occlusion)

Locked iso guarantees Elyra will walk behind houses/trees. Choose per building type, implement once as a system:

1. **Design it away first:** keep tall geometry on the far side of streets/plazas, low fences/hedges on the camera side, roof overhangs shallow. Cheapest occlusion fix is level design.
2. **Roof fade / cutaway:** interior or behind-house areas fade the roof (dither/screen-door fade preferred over alpha blend: cheaper, no sorting mess, stays in palette) `[Sourced pattern]`. Separate interior scenes are the other classic family — door warp, no cutaway problem, inside need not match footprint `[Sourced]`. `[Proposal — start]` Briarford houses: fade roof + front wall stub when Elyra enters footprint (Area3D trigger); quest interiors may be separate scenes.
3. **See-through occluder:** raycast camera→Elyra (feet/chest/head); occluding building fades as a whole or opens a dithered hole; require 2-of-3 rays blocked briefly (~0.2 s in one sourced implementation) so lamp posts/eaves do not flicker it `[Sourced pattern]`. Shadows stay solid (dithered shadow = checkerboard floor) `[Sourced]`. Implement our own in GDScript/shader — **free tools only: do not buy the cited add-ons**; they are pattern references only.
4. **Silhouette/x-ray:** draw Elyra outline through occluders as a safety net even with fade, so combat behind a tree never loses her.

- [ ] Occlusion system tested: behind house, inside house, behind tree, behind market stall, enemy behind house (enemies get telegraph visibility rule too), two buildings in a row.
- [ ] Faded materials are shared-resource safe: never mutate a shared material per-building (duplicate or shader uniform per instance), or the whole street fades.

### 8. Pixel-style look on real 3D (textures + shader, not fake 2D)

Two independent levers — do not confuse them:

**A. Pixel-style textures on 3D meshes (default for Eclipsia):**
- [ ] Low-res albedo textures (e.g. 64–256 px per kit piece `[Proposal — start]`), `texture_filter = Nearest` on materials (3D materials do not inherit the canvas default; set per material or via a load-time pass) `[Sourced]`.
- [ ] Texel density consistent across kit (same px per metre) or the town looks like mixed games. Record px/m in the kit ticket.
- [ ] Mipmaps on for 3D textures (shimmer at iso distance is worse than slight softness); test nearest+mipmap look in motion, not stills.
- [ ] Palette discipline: shared palette/atlas per area where possible; strong value contrast between Elyra, enemies, ground, interactables. Elyra (white hair/shards, black cloak, purple accent) must pop on every ground material — capture her on each.
- [ ] Lighting carries form: one directional sun + baked/ambient fill (workflow 08); flat unlit materials + pixel textures = flat town. Vertex-colour AO / baked AO in textures for contact grounding.

**B. Low-resolution render + nearest upscale (optional, decide by test):**
- [ ] SubViewport technique: 3D scene inside `SubViewportContainer (stretch=true, stretch_shrink=N)` → `SubViewport` (camera inside), container texture filter Nearest, UI outside at native res; `stretch_shrink=4` on 1920×1080 renders 480×270 `[Sourced]`. Disable MSAA/FXAA/TAA for that viewport or pixel edges blur `[Sourced]`. 3D picking needs `physics_object_picking=true` on the SubViewport `[Sourced]`.
- [ ] Known costs: sub-texel camera shimmer (needs camera snapping + offset compensation for true pixel-perfect), text/telegraph readability, phone aspect handling. `[Proposal — start]` Only adopt if a Briarford A/B capture clearly beats lever A on phone; otherwise pixel textures + nearest + resolution scaling (workflow 08) is the safer production route.
- [ ] Outline/toon shader only if it survives Mobile renderer: depth/normal-texture outline techniques that need Forward+ (`hint_normal_roughness_texture`) will not work on Mobile/Compatibility `[Sourced]` — check renderer support before designing around any shader.

### 9. Elyra + crystal shards in 3D — SUPERSEDED for Elyra/shards (2026-12-28: 2D sprite Elyra 256×384, 12 shards as separate 2D sprites; §11–§12 govern. Kept as historical 3D reference)

- [ ] [SUPERSEDED for Elyra — current: detailed 2D sprite visual child, 256×384, 8 guaranteed / 16 stretch directions] Elyra visual was a skinned mesh (or rigid-part rig) under the CharacterBody3D; animation states: idle, run (8-way blend by camera-relative direction or free facing), dash, attack per form, hit, death/respawn. Facing turns smoothly; feet do not slide at run speed (match anim speed to move speed).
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
8. **Capture set:** plaza, street, behind-house, interior, combat vs 3+ enemies, night/lamp shot if applicable — real renderer, phone aspects (16:9 + tall).
9. **Independent QC** (maker does not self-QC): checklist below signed by a different agent; PASS/FAIL/BLOCKED/NOT RUN reported honestly.

### 11. 2D sprite characters in the 3D iso world (HD-2D research, 2026-12-28)

> **Exists already — no new Playbook.** This topic was already owned here
> (engine presentation) + `04` (HD-2D reference, previously *reject
> sprite-in-3D*) + `30/31` (look/identity) + `05/25` (animation). Neonyne
> stopped 3D MC model work 2026-12-28. **Current direction lock
> (2026-12-28): HD-2D detailed 2D cast is the direction** (header above);
> the research/proposal framing below is historical. Gates HD1–HD5 below
> NOT RUN (owner: 01; unblock: run the in-engine A/B and record evidence;
> art look = user's verdict, no independent art-QC gate).

**Verdict (2026-12-28 lock, supersedes the ranking that followed):**
**HD-2D detailed 2D cast ranked first** — Elyra/NPC gameplay sprites
256×384, 8 directions guaranteed / 16 stretch, 12 shards as separate 2D
sprites, in the isometric 3D town (ortho ~9 m, 128 px/m). Historical
ranking kept for reference only: **(A) [superseded]** 3D Elyra/enemies +
sprite townsfolk; **(B)** sprite Elyra body (now the locked form, full
cast not locomotion-only); **(C) [superseded]** sprites pre-rendered from
a 3D rig. The old "reject full sprite cast" workload argument is
superseded as direction (cost maths below remain planning input):
Elyra full scope ≈195 frames/dir-set → 975 unique mirrored 8-dir (1,560
unmirrored), enemies 868–1,736; DQIII cut a battle-animation feature for
pixel bandwidth, Eiyuden rationed cast animation, Hades II left
pre-rendered sprites for real-time 3D `[Sourced]`. Perf/memory do **not**
decide it (sprite Elyra ≈3 draws vs 3D 12 surfaces; atlas ASTC ~4 MiB);
animation workload × identity does.

**Node/settings starting point `[Sourced docs + Eclipsia start]`:**
- `AnimatedSprite3D` default; `QuadMesh`+`StandardMaterial3D` only if
  normal/emission maps prove necessary; MultiMesh+shader only crowds.
- Vertical quad: `billboard=FIXED_Y`, or `DISABLED` + manual yaw to locked
  camera azimuth (deterministic shadow plane; billboards face the scene
  camera in shadow pass, undefined with multiple cameras `[Sourced]`).
  Reject `BILLBOARD_ENABLED` for bodies (depth geometry corrected in §12.2:
  full billboard = one constant-depth plane; vertical quad head is nearer
  in depth than feet). Vertical quad foreshortens ×0.816; A/B `scale.y` 1.0/1.12/1.225
  about feet pivot (1.225 = square texels, door-height head).
- `alpha_cut=DISCARD`, threshold 0.5 (test 0.35–0.5): depth-writes, no
  sorting pops, casts shadow; alpha-blend cannot cast `[Sourced]`.
  Translucent scarf-glow/aura = separate blended sprite, no shadow.
  Opaque-prepass only if Discard destroys silhouette; hash shimmers mobile.
- `shaded=true` A/B vs unshaded+zone `modulate` tint; paint albedo
  near-neutral or baked+dynamic double-darkens. Normal maps: hero/boss
  only, generated; mirrored dirs must flip normal X. Existing derived
  normal/emissive sprite sheets (285 MiB resident as-is) are dropped —
  pack emissive mask small, ASTC atlas, 192×224–288 cells, 4–8 px atlas
  padding/extrude, mipmaps on.
- Grounding = real cast shadow **+** contact blob (r 0.32–0.42 m) always:
  shadow sells direction, blob sells exact feet for telegraphs/dodging.
  Sun azimuth 30–60° off camera azimuth, elevation ~50–65°,
  `SHADOW_ORTHOGONAL`, shadow max distance ~40 m not 100 m default.
  Octopath/Star Ocean R grounding came from point-light/shader shadows,
  not sprite detail `[Sourced]`.
- Directions: Elyra/NPC 8 guaranteed / 16 stretch (older NPC-4 / enemy-4–8 counts superseded).
  Mirroring 8→5 flips scarf/halo/clasp/damage asymmetry — identity
  verdict. Sector hysteresis 5–8°, preserve frame progress on row switch,
  constant feet pivot, walk rate matched to stride or feet slide.
- Elyra construction: body sprite; halo separate 3D/sprite (never baked
  per frame); scarf/cloak layered; **12 shards stay separate nodes**
  (orbit/assemble/light; §12 supersedes "real 3D" — current working form
  is 12 separate white 2D crystal sprites); damage state = overlay/palette/emissive cracks, never
  second full set. Bloom thresholded on shards/halo/VFX only; gameplay
  DOF/tilt-shift rejected mobile (telegraph readability + fill cost;
  DQIII dialled DOF back `[Sourced]`), cutscene/sanctuary only.
- Risks: facing quantisation vs continuous shard aim; plane slicing at
  wall corners (capsule ≥0.35 m, visual offset ≤0.08 m test); height/
  stairs foot-pivot tracking; flat lighting tint vs form; whole-quad
  stagger. Depth buffer handles roof/wall occlusion per-pixel; roof
  cutaway volumes preferred over material fade (blend pipeline cost).

**Existing assets (audited 2026-12-28):** `ch1-assets/elyra/` 464 frames
16-dir (band transforms, no limb articulation, 5-shard layer — not canon
12); `cast_enemies_vfx_ui/` 8 NPC + 9 enemy single-pose sets; new
`elyra-2d-mc/char_elyra_mc_2d.png` 877×1446 single pose = style candidate,
~6× oversampled for gameplay. None is an animation-ready set.

**Prototype before any pivot:** one Briarford street/plaza scene, Elyra
8-dir idle/walk placeholder + 20 NPC sprites + 12 3D shards + door/stairs/
bridge/roof-behind test; A/B billboard mode, scale.y, shaded, alpha mode,
shadow/blob, night lamp; capture gameplay camera + POCO device.
Gates: **HD1** feet planted/no slicing all facings; **HD2** proportion/
identity Neonyne verdict incl. mirroring; **HD3** shadow+blob agree,
telegraphs readable; **HD4** 60 fps/20 NPCs/draws/memory on device;
**HD5** frame budget signed before cast commitment. All NOT RUN.

Sources: Godot SpriteBase3D https://docs.godotengine.org/en/stable/classes/class_spritebase3d.html ·
Octopath https://www.unrealengine.com/spotlights/octopath-traveler-s-hd-2d-art-style-and-story-make-for-a-jrpg-dream-come-true ·
Octopath II https://www.unrealengine.com/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style ·
Triangle Strategy https://nintendoeverything.com/triangle-strategy-devs-on-how-the-game-uses-accurate-hd-2d/ ·
Star Ocean R https://www.pushsquare.com/features/interview-star-ocean-the-second-story-r-devs-on-remaking-an-underrated-ps1-psp-rpg ·
DQIII bandwidth https://www.inverse.com/gaming/dragon-quest-3-remake-interview-hd-2d-final-fantasy-vi ·
Hades II https://www.digipen.edu/showcase/news/hades-2-graphic-programmer

## 12. HD-2D depth / sorting / occlusion contract (Scout topic 2, 2026-12-28)

> **Scope / no duplication:** §11 owns whether sprite-in-3D is adopted and
> its art/animation cost; `43` owns roof/interior reveal policy and state
> machine; `50` owns design-level depth readability + ISO-8 test intent;
> `55` owns dialogue staging. This section owns only the **engine contract**:
> exact node/material/depth/priority rules so a 2D Elyra, 12 separate white
> 2D crystals, NPCs/enemies and 3D town sort correctly. Working context
> `[Proposal — start]`: ortho camera `size = 9` (supersedes §2's 10–14 start
> for current captures, not a lock), Elyra sprite canvas **256×384**, mobile
> Android, Blazium 0.9.149 / Godot 4.x semantics. All gates §12.8 **NOT RUN**.

### 12.1 Mental model — there is no Y-sort in 3D

- **No `z_index`, no Y-sort node, no CanvasItem rules** for `Sprite3D` /
  `AnimatedSprite3D` / meshes. 2D Y-sort sorts whole sprites by feet
  screen-Y (painter's algorithm); in 3D the **depth buffer resolves opaque
  pixels per-pixel** `[Sourced]`. Feet-truth (50) is preserved by putting
  the node origin at the feet (§12.2), not by sorting code.
- **Opaque + alpha-scissor/hash** geometry: drawn in opaque pass, depth
  test **and** depth write on. Draw order does not decide visibility;
  nearest surface per pixel wins. This is the only correct way for bodies
  to pass in front of/behind each other, trees, walls and roofs.
- **Alpha-blend** geometry: drawn **after** all opaque, sorted
  **back-to-front by node origin** (or AABB centre if
  `sorting_use_aabb_center`), **not per-vertex/per-pixel** `[Sourced]`.
  Two overlapping blended quads therefore flip as a whole when their
  origins cross — the classic HD-2D sorting pop. Blended things must be
  small, non-interpenetrating, and never carry gameplay silhouettes.
- `render_priority` (−128…127 `[Sourced]`) only reorders **transparent**
  draws relative to each other; it does **not** move anything in front of
  opaque geometry, and on `SpriteBase3D` it only applies when
  `alpha_cut = ALPHA_CUT_DISABLED` `[Sourced]`. Raising Elyra's priority
  to "fix" a roof hiding her does nothing — she is scissor/opaque-pass.
- `VisualInstance3D.sorting_offset` is in **metres**: higher = sorted as
  if nearer / drawn on top of same-spot transparent objects `[Sourced]`.
  It changes sort order only, never the depth buffer.
- Ortho depth is linear along camera forward; size does not shrink with
  distance, so depth separation must be real world separation. Keep
  `near` as large / `far` as small as the area allows (mobile depth
  buffers may be 16-bit; coplanar surfaces z-fight) `[Sourced]`. Never
  place two visible surfaces coplanar and "fix" it with priority.
- Sort-depth key for reasoning/tests:
  `d = dot(world_pos − camera_pos, camera_forward)`; smaller `d` = nearer.
  For a ground point at fixed camera yaw this is a fixed linear mix of
  X/Z plus a height term — moving "north/far" and moving **up** both
  change `d`. That height term is §12.2's main trap.

### 12.2 Actor quad geometry (Elyra 256×384, NPC, enemy)

- **Billboard mode:** bodies use `billboard = FIXED_Y` (yaw to camera,
  quad stays vertical) or `DISABLED` + manual yaw to the locked camera
  azimuth `[Eclipsia start, §11]`. Reject full `BILLBOARD_ENABLED` for
  bodies: the quad becomes one **constant-depth plane** through the
  origin, tilted back at camera pitch — the whole body slices as a unit
  against walls/rails/shards and its feet leave the ground plane.
  `FIXED_Y` quad depth varies with height: at pitch 35.264° the head of
  a 1.7 m quad is `1.7·sin(35.264°) ≈ 0.98 m` nearer in depth than the
  feet `[derived]`. Consequence: a low wall/rail/prop can correctly hide
  feet while the head draws in front of a farther tall object — and a
  wall plane intersecting the quad cuts it along a diagonal. Keep the
  quad plane at capsule centre and let collision (radius ≥0.35 m, §11)
  keep it out of wall/rail planes; never offset the visual toward camera
  to cheat occlusion (breaks feet-truth and door/stair alignment).
- **Origin = feet ground point**, always: node at capsule base, sprite
  `offset.y = +192 px` for a 256×384 canvas whose feet sit on the bottom
  edge (offset = feet-row distance from canvas centre in px; recompute if
  padding/feet row changes; `offset.y` up = +Y world `[Sourced]`).
  `sorting_use_aabb_center = false` on actors so any blended child layer
  sorts by feet, not by belly-height AABB centre `[Proposal — start]`.
- **Scale `[derived, Eclipsia start]`:** quad height `384·pixel_size`.
  For 1.7 m quad: `pixel_size ≈ 0.00443`, quad width ≈1.13 m, projected
  height at pitch 35.264° ≈1.39 m ≈ **15.4% of ortho-9 screen height**.
  For square-texel compensation (×1.225, §11): `pixel_size ≈ 0.00542`,
  quad ≈1.39×2.08 m, projected ≈1.70 m ≈ **18.9% of screen height**, head
  depth lead ≈1.20 m. Pick by §11 A/B; record `pixel_size` per cast
  family — mixing per-character `pixel_size` breaks relative height.
  Canvas width is mostly transparent padding: crop atlases tight where
  possible, because discard still costs fragment/overdraw on mobile tile
  GPUs even where pixels are thrown away.
- `fixed_size = false`, `no_depth_test = false`, `double_sided = false`
  (quad always faces camera azimuth; backface is never legitimately
  seen), `shaded` per §11 A/B, `texture_filter` nearest + mipmaps per
  §8/§11. `cast_shadow = ON` only with scissor/hash (blend cannot cast
  `[Sourced]`); contact blob always (§11).

### 12.3 Alpha mode decision table (exact)

| Mode | Depth write | Sorts per-pixel | Casts shadow | Use in Eclipsia | Ban |
|---|---|---|---|---|---|
| Opaque (`TRANSPARENCY_DISABLED`) | yes | yes | yes | 3D town, roofs, walls, stairs, bridges, trunks, solid props | — |
| Alpha scissor / `ALPHA_CUT_DISCARD`, threshold 0.5 (test 0.35–0.5) | yes | yes | yes | **Elyra/NPC/enemy bodies, crystal cores, canopy cards, fences, banners, sprite props** — hard silhouette, no sorting pops `[Sourced]` | soft/glowing edges (they will be cut) |
| Alpha hash / `ALPHA_CUT_HASH` | yes | yes (dithered) | yes | Roof/canopy dither-fade alternative (43), hair-like fringe only if scissor destroys silhouette | bodies (shimmer on mobile, §11); large screen areas |
| Depth pre-pass (`TRANSPARENCY_ALPHA_DEPTH_PRE_PASS` / `ALPHA_CUT_OPAQUE_PREPASS`) | opaque pixels only | mostly | yes | Only if a body layer truly needs soft alpha **and** scissor failed the §11 test; pay the extra pass consciously | default choice; crowds |
| Alpha blend (`TRANSPARENCY_ALPHA` / `ALPHA_CUT_DISABLED`) | **no** (depth test on, `depth_draw_never`/disabled) | **no — per-object origin** | **no** `[Sourced]` | Glow/aura/trails, telegraph fill, water/glass, particles, blob shadow quad, x-ray, prompts | bodies, roofs, walls, canopy, anything that must occlude or be occluded correctly |

Shader equivalents `[Sourced]`: `depth_draw_opaque` = scissor/opaque
behaviour, `depth_draw_never` + `blend_mix`/`blend_add` = blend layer,
`depth_prepass_alpha` = depth pre-pass, `depth_test_disabled` = x-ray/
prompt only. A custom shader that writes `ALPHA < 1` without discard is
blend, whatever it is named — audit by render mode, not by intent.

### 12.4 Render-priority + sorting-offset bands (transparent only)

Exact bands `[Proposal — start]`; gaps are for future layers, do not invent
per-asset values. Higher = drawn later = in front of other transparent.

| Priority | Layer | Depth test / write | `sorting_offset` |
|---|---|---|---|
| −20 | Water surface, glass panes | test on / write off | 0 |
| −10 | Telegraph fill, AoE ground fill | test on / write off | 0 (raise quad 0.02–0.03 m off ground instead of offset) |
| −5 | Blob/contact shadow quad, ground ring | test on / write off | 0 |
| 0 | Default blend: banner cloth, scarf-glow, aura | test on / write off | 0 |
| +5 | Crystal trails, projectile trails | test on / write off | 0 |
| +10 | Crystal glow halos, impact glow (additive) | test on / write off | +0.03 vs own core only |
| +20 | Hit/heal VFX, particles that must read over bodies | test on / write off | 0 |
| +30 | X-ray silhouette (Elyra/enemy through occluder, 43) | **test off** / write off | 0 |
| +40 | Interact prompt / `Label3D` nameplate that must never hide | **test off** / write off | 0 |

Rules: (1) scissor/opaque layers keep priority 0 — it is ignored there
and setting it hides bugs. (2) `sorting_offset` only as a same-spot
tie-break, `|offset| ≤ 0.10 m` for gameplay layers (decals excepted,
§12.5); needing more means the geometry/origin is wrong. (3) `no_depth_test`
layers still lose to transparent drawn **after** them — that is why x-ray
+30 / prompt +40 sit above all blend VFX. (4) Priority never substitutes
for 43's roof fade: a blended glow behind a roof is correctly depth-
blocked by the roof; only x-ray/prompt layers may show through.

### 12.5 Entity rules table

| Entity | Node / geometry | Alpha | Origin / sorting | Occlusion rule |
|---|---|---|---|---|
| Elyra body | `AnimatedSprite3D`, `FIXED_Y`, 256×384 | scissor 0.5 | feet origin, AABB-centre sort off, priority 0 | Depth vs town exact; behind roof = hidden until 43 fade + x-ray +30 |
| 12 white crystals | **12 separate `Sprite3D`**, `FIXED_Y` (same plane family as body), each at real orbit/assemble position | core scissor; glow child blend +10 | each own origin at crystal centre; never one merged sheet (single origin = whole-form sort pop) | Crystal behind body is depth-hidden by body, in front covers body — both correct; assembled blade/scythe overlap resolves per-pixel |
| Halo / scarf layer | separate sprite, `FIXED_Y` | scissor (halo), blend 0 (scarf glow) | follows head/torso anchor, not feet | Must not use priority to jump over roofs |
| NPC / enemy body | as Elyra, own canvas/`pixel_size` family | scissor | feet origin | Crowd overlap per-pixel, no per-actor priority; enemy telegraph visibility per 43/50 |
| Tree | 3D trunk opaque + canopy cards (crossed quads) scissor, or 3D canopy | scissor only | trunk base origin; canopy `sorting_use_aabb_center = true` if any blend layer added | Canopy bottom above head height or canopy is a 43 fade group; crossed cards intersecting an actor slice diagonally — keep cards out of walk lanes |
| Prop (3D) | mesh opaque | opaque/scissor for cutout parts | base-contact pivot (§1) | Low camera-side props may hide feet only where 50 allows (never in combat) |
| Prop (sprite) | `Sprite3D` `FIXED_Y` | scissor | base-contact origin | Same as actor quad: no blend props in walk space |
| Roof / wall / front stub | 3D mesh, split groups (43) | opaque; fade = Bayer discard / alpha-hash in opaque pass | building origin; fade per-instance uniform | **Alpha-blend building banned** (43): sorted, no shadow, washes palette. Discarded fragments reveal Elyra; remaining fragments still depth-write |
| Stairs | 3D steps opaque + ramp collider (§3) | opaque | — | Actor origin Y = floor height on ramp; quad must not intersect step nosings/side wall — capsule clearance decides, test DS-6 |
| Bridge | deck + underside + rails as separate opaque/scissor groups | opaque deck, scissor rails | — | Over/under decided by real depth (deck thickness modelled); actor under bridge hidden by deck except x-ray; actor on bridge never depth-fights deck (feet origin on deck top) |
| Telegraph / blob / ring | ground quad or `Decal` | blend −10/−5, or decal | centre origin | Decal: Mobile/Forward+ only, ≤8 per mesh on Mobile, `cull_mask` excludes actors/props, short projection extents, `sorting_offset` is a guideline not strict priority `[Sourced]`; quad: raise 0.02–0.03 m, conform/clip at height edges (50) |
| Particles / trails | `GPUParticles3D` billboard | blend/additive +5…+20 | emitter origin; `sorting_use_aabb_center = false` for controlled order `[Sourced]` | Depth test on so roofs/walls occlude; cap screen area (overdraw, 50/08) |
| Prompt / nameplate | `Label3D` or UI projection | blend +40, `no_depth_test` | head anchor + offset (55: survives depth sorting, clear of thumbs) | Only layer allowed to ignore depth besides x-ray |

### 12.6 Failure modes to recognise on sight

- **Whole-sprite pop** when two characters cross → a body is blend, not
  scissor. Fix alpha mode, never priority.
- **Head through roof / feet behind wall, body sliced diagonally** →
  quad plane intersecting geometry (§12.2 height-depth term) or full
  billboard. Fix clearance/placement/billboard mode, never offset.
- **Glow visible through house** → glow has `no_depth_test` or priority
  was mistaken for depth. Depth test back on.
- **Crystal form flips front/back as one sheet** → crystals merged into
  one transparent sprite or sharing one origin. Split into 12 nodes.
- **Telegraph under floor / z-fighting shimmer** → coplanar quad. Raise
  0.02–0.03 m or use decal; tighten camera near/far.
- **Faded roof still hides Elyra in stripes** → fade material is blend
  (depth-sorted, no discard) or discard threshold wrong. Bayer/hash
  discard in opaque pass (43).
- **Shadow is a rectangle** → blend body (no shadow) replaced by quad
  shadow, or scissor threshold eating silhouette. Scissor + blob (§11).
- **Canopy eats actor head** → crossed card plane through walk lane.
  Raise canopy, move card, or make it a fade group.
- **Prompt under VFX** → priority band violation (§12.4); prompts +40.

### 12.7 Sorting failure test scene (permanent, extends 50 ISO-8)

One Briarford-like test street, real Blazium renderer, ortho size 9,
phone aspect, captured in motion (stills lie). Each case: walk Elyra
through, both directions, with 12 crystals orbiting + assembled.

| ID | Setup | Pass condition |
|---|---|---|
| DS-1 | Elyra crosses NPC + enemy, all 4 diagonal approaches | No whole-sprite pop; nearer body wins per-pixel at every overlap |
| DS-2 | Elyra behind house, inside house, behind tree, behind stall (43 matrix) | Fade + x-ray reveal; glow/telegraph depth-blocked correctly; no prompt loss |
| DS-3 | Crystals orbit: behind body / in front / assembled blade + scythe through enemy + wall corner | Per-crystal occlusion correct; no sheet flip; glow never through wall |
| DS-4 | Low wall, fence, market counter in front of feet; tall banner behind | Feet hidden only by design (50), head/body order correct, no diagonal slice |
| DS-5 | Bridge: Elyra on deck, under deck, enemy under while Elyra on top | Over/under by depth; telegraph on correct level only |
| DS-6 | Stairs up/down + landing + rail, dash on stairs | Feet planted on ramp height, quad never intersects nosing/rail plane |
| DS-7 | Telegraph + blob + ring + trail + heal VFX overlapping on slope/stair edge | Band order §12.4 holds; edge readable; no z-fight shimmer |
| DS-8 | Faded roof + canopy + particles + damage numbers + prompt together | No strobe, prompt on top, numbers readable, roof shadow solid (43) |
| DS-9 | 20 NPC sprites + Elyra + enemy group in plaza, camera pan | No pops, no AABB culling vanish (set `extra_cull_margin` on glow/particles if culled), 60 fps target on device (08) |

### 12.8 Gates — all NOT RUN

- **DS-G1** DS-1…DS-9 captured in real Blazium renderer at ortho 9,
  reviewed by non-maker. **NOT RUN.**
- **DS-G2** Elyra `pixel_size` / scale.y A/B (§11 HD1–HD2) with §12.2
  numbers; identity/mirroring verdict is Neonyne's. **NOT RUN.**
- **DS-G3** POCO device: plaza worst case (DS-9) frame time + overdraw
  with discard bodies + blend glow stack. **NOT RUN.**
- **DS-G4** Roof/canopy fade interaction (DS-2/DS-8) signed against 43
  gates I1–I2. **NOT RUN.**

Sources (§12): SpriteBase3D (billboard, alpha_cut, render_priority limits,
offset, no_depth_test): https://docs.godotengine.org/en/4.0/classes/class_spritebase3d.html ·
Transparency sorting + depth precision (origin sort, scissor advice,
near/far): https://godot-docs-cn.pages.dev/_sources/tutorials/3d/3d_rendering_limitations.rst.txt ·
VisualInstance3D sorting_offset / sorting_use_aabb_center: https://docs.godotengine.org/en/4.3/classes/class_visualinstance3d.html ·
Material render_priority range/scope: https://docs.godotengine.org/en/stable/classes/class_material.html ·
BaseMaterial3D transparency/depth-draw modes: https://docs.godotengine.org/en/4.1/classes/class_basematerial3d.html ·
StandardMaterial3D transparency guide (blend no shadow, scissor foliage,
depth pre-pass): https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html ·
Spatial shader depth render modes: https://docs.godotengine.org/en/4.4/tutorials/shaders/shader_reference/spatial_shader.html ·
Decals (Mobile limit, cull_mask, sorting guideline): https://docs.godotengine.org/en/4.2/tutorials/3d/using_decals.html ·
GeometryInstance3D cast_shadow modes: https://docs.godotengine.org/en/4.1/classes/class_geometryinstance3d.html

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
- [ ] Camera rig instance (locked angle), bounds set, phone aspects checked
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
| Camera pitch/yaw | −30°/45° (2:1 dimetric) vs −35.264°/45° (true iso) | `[Sourced]` options (50 §2) — A/B on phone, pick one, lock it |
| Camera example rig | Ortho, Size 10, local Z 20, Far 100 | `[Sourced]` example |
| Town zoom Size | ~9 m vertical (10–14 superseded) | `[Proposal — start]` validate by capture |
| Module grid | 2 m kit, 3 m storey, door ≥1.2 m | `[Proposal — start]` |
| CharacterBody3D defaults | floor angle 45°, snap 0.1, safe margin 0.001, max slides 6 | `[Sourced]` defaults |
| NavMesh bake defaults | radius 0.5, height 1.5, climb 0.25, slope 45° | `[Sourced]` defaults — tune to capsule |
| SubViewport pixelation | stretch_shrink 4 @1080p → 480×270, nearest upscale, AA off | `[Sourced]` technique, optional |
| GridMap lightmap UV2 | auto texel 0.1 if UV2 absent | `[Sourced]` |
| Occluder fade trigger | 2-of-3 rays, ~0.2 s | `[Sourced]` pattern from a commercial add-on — reimplement, do not buy |

## Pitfalls

- **Zooming by moving the ortho camera** — only clipping changes. Zoom = `size`.
- **Input not camera-relative** — movement feels rotated 45°; test screen-up first.
- **Direct `.blend` import as the team pipeline** — breaks on machines without Blender/CI; ship `.glb` `[Sourced]`.
- **Draco/meshopt-compressed glTF** — Godot refuses it; compression off `[Sourced]`.
- **Node materials on MeshLibrary items** — ignored; material must be in mesh slot `[Sourced]`.
- **Changing GridMap cell size / lightmap settings after painting/baking** — misalignment and stale UV2; set before, or rebuild.
- **Trimesh collision everywhere** — snagging, cost, navmesh noise. Simple shapes + ramp stairs.
- **Shared material mutation for fades/flashes** — whole street/enemy group changes. Unique instance or shader uniform.
- **Forward+-only shader designed as core look** (normal-roughness outlines, SDFGI, SSAO/SSR) — silently absent on Mobile renderer; design for Mobile renderer only (mobile-only; no desktop enhance path).
- **Pixel-perfect SubViewport without camera snapping** — shimmering edges in motion; stills lie, test moving.
- **All-GridMap town** — repetitive grid look Neonyne rejects. Kit for structure, hand-placed hero pieces for identity.
- **Template/editor version mismatch on Android** — instant-close builds; 0.9.149 + matching templates + delete stale `android/build` `[Sourced]`.

## Eclipsia-specific notes

- **Briarford (Ch1)** is the proof area for every system here: camera lock, kit grid, occlusion, nav, shard combat readability, phone performance. Do not build later regions' kits until Briarford passes independent QC.
- **Elyra identity** (C Battlefield Wanderer, hood off: short white bob, red eyes/gems, gold halo/ear units, tattered black cloak, purple scarf/lining, black armour dress, mechanical gloves/boots, white shards separate) must read at town zoom on a phone — silhouette + value contrast first, detail second. Identity changes are an owner gate.
- **Shard forms** (Dual Blades, Sword, Scythe first; 3 skills + self-damaging ultimate each) are assembled shards in 3D; animation/aim/telegraphs designed in world space, not screen space.
- **Heraldry/consistency:** banners/flags one consistent design family (navy banner, small red cross per asset list); white crystal = Elyra/sanctuary only; corruption never in Briarford plaza (canon/asset-list rules).
- **Open world later, dense town first:** chunking/streaming decisions (§5) must not paint Chapter 1 into a corner, but streaming is not a reason to delay a playable Briarford.
- **No placeholders in shipped scenes;** greybox is a build stage, deleted/replaced before QC. Code/proof QC is independent; art-final look = user's verdict (no independent art-QC gate).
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
