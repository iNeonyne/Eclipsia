# 02 — Blender Character Modelling: Stylized, Game-Ready (Elyra / Eclipsia)

## Purpose

Produce one hero character — Elyra — as a clean, deformable, textured mesh that
survives rigging, animation, and GLB export to Godot/Blazium, and that reads
clearly from a fixed isometric gameplay camera (not just in a Blender close-up).

Elyra identity to preserve in every pass: short white bob, red eyes, thin gold
halo, gold ear units, tattered black cloak with purple lining/scarf, black
armour dress, mechanical gloves and boots, and floating white crystal shards
kept as separate objects (never merged into the body mesh).

This file covers modelling → retopology → UVs → materials/baking → export
readiness. Rigging and animation live in `05-rig-animation.md`; do not start
final weights until the topology gates in this file pass.

**Route decision (make it once, write it in the .blend filename):**

| Route | When to use | Risk |
|---|---|---|
| A. Direct low-poly modelling (box/plane modelling + Subdivision preview) | Default for Elyra: stylized, hard armour panels, bob hair, cloak planes. You control edge flow from the first quad. | Slower to get organic forms (face, hands) right. |
| B. Sculpt → manual retopology | Face/head and any organic form that direct modelling keeps fighting. Sculpt rough, retopo, then detail. | Retopo is mandatory work; auto-retopo alone is not good enough for a deforming hero mesh [S1]. |
| C. Sculta primitive model as-is | **Never as final.** Use only as a proportion/blockout reference: Sculta output is not 1:1 with the design and primitive topology will not deform, UV, or shade as a hero mesh. | Shipping it = rework at rigging stage. |

Recommended hybrid for Elyra: Route A for body/outfit/hair/cloak, Route B only
for the head/face if needed. The standard character order is references →
blockout/sculpt → retopology → UVs/texturing → rigging/posing → presentation
[S2]; skipping ahead (texturing before topology is locked) is the most common
cause of redoing work.

## Tools (free only)

- **Blender 5.2.4** (installed): modelling, Sculpt Mode, Poly Build, LoopTools,
  Quadriflow Remesh, UV editor, Cycles baking, glTF exporter (built in).
- **Rigify** (bundled, must be enabled in Preferences > Add-ons): used in file 05,
  but its proportions (1 unit = 1 m) constrain modelling now.
- **TexTools** (installed, free): UV layout, texel-density get/apply, padding,
  rectify/straighten, baking helpers [S9].
- **Krita or GIMP** (free): texture painting touch-ups outside Blender, if needed.
- **Godot/Blazium editor**: the real test — import the GLB and judge Elyra at
  gameplay camera distance/angle, in scene lighting.
- Not allowed by the free-tools rule: RetopoFlow, Quad Remesher, Substance,
  paid hair/cloth add-ons. Built-in Poly Build + Shrinkwrap + Snap covers manual
  retopo; Quadriflow covers organic auto-retopo drafts [S1][S3].

## Hard numbers (budgets)

Sources disagree because platform/camera differ, so treat these as ranges and
the Eclipsia column as the project decision derived from them — verify on
device, then adjust the decision, not the sources.

| Item | Sourced range | Eclipsia decision for Elyra |
|---|---|---|
| Hero triangles, mobile | 5,000–15,000 [S1][S5]; another guide says 3,000–10,000 with ≤1024² textures [S4]; stylized mobile can be 1,000–5,000 [S6] | **LOD0 target 8,000–12,000 tris total** (body + outfit + hair + cloak, excluding shards). Isometric camera + many on-screen enemies argues for the low half; hero close-ups argue against going below ~8k. |
| LODs | LOD1 ≈ 50%, LOD2 ≈ 25% of LOD0 [S5] | LOD1 4,000–6,000; LOD2 2,000–3,000 (only build LODs after LOD0 is final; a decimated LOD must keep silhouette, joints can be cruder). |
| Texture size | Mobile character 1024², prop 512²; PC/console 2048²–4096² [S5] | Start **one 2048² atlas** for body+outfit+hair+cloak (hero, seen constantly) and test a 1024² downscale at gameplay distance; keep whichever is indistinguishable in scene. Shards share a small 512² (or plain material). |
| Texel density | Background 256–512 px/m, standard prop ~1024 px/m on 2K, hero 2048+ px/m on 4K [S10]; keep density spread ≤ ~1.3× within an asset [S1] | Pick one density for all characters (start ~1024 px/m at 2048²) and enforce with TexTools Get/Apply Density [S9]; face/hands may deliberately get more — document the exception. |
| UV island margin | 1K → 4 px, 2K → 8 px, 4K → 16 px padding [S1] | 8 px at 2048² (prevents mip bleed between black cloak and purple lining). |
| Joint loops | ≥3 loops at elbow/knee/finger knuckles [S1]; shoulder 4, ankle 2 + 1 Achilles, finger knuckle 2 [S6] | See topology table below — these are minimums, not targets to exceed everywhere. |
| Face loops | Concentric loops around eyes and mouth, ≥3 rings [S1]; mouth 3-loop minimum [S7] | Only if facial deformation/shape keys are planned; otherwise 2 rings + shape-key blink is enough at isometric distance — decide before retopo. |
| Hair locks | Anime/stylized hair = 10–30 large tapered locks over a cap, not strands [S11] | 14–22 locks for the bob (see Elyra notes). |
| Bone influences | Max 4 per vertex for game export (detail in file 05) [S12] | Topology must not *require* >4 influences anywhere (cloak hem, skirt panels). |

Count triangles, not quads: every quad becomes 2 triangles on glTF export, and
discontinuous UVs/flat shading split vertices, raising the real count [S13].
Check with Blender statistics/overlay in Edit Mode, and again on the exported
GLB in Godot.

## Step-by-step workflow

### 0. Scene setup (once per character file)

1. Units: Metric, 1 unit = 1 m. Elyra stands at origin, feet on Z = 0, facing
   **-Y** (Blender front). Godot/glTF convention: asset front is +Z in Godot,
   which means +Y rear / -Y front in Blender [S14]. Rigify metarigs also face
   -Y [S12], so this choice makes file 05 painless.
2. Decide Elyra's height in metres now (e.g. 1.65 m — project decision, lock
   it) and add a simple scale-reference cube/doorway blockout. Rigify assumes
   1 unit = 1 m and a human ≈ 2 units tall [S15]; modelling at the wrong scale
   breaks automatic weights later [S12].
3. Collections: `REF` (reference images, Sculta blockout, scale props — never
   exported), `HIGH` (sculpts), `LOW` (game meshes), `EXPORT` (only what ships).
   Name objects `elyra_body`, `elyra_hair`, `elyra_cloak`, `elyra_scarf`,
   `elyra_halo`, `elyra_ear_L/R`, `elyra_shard` (separate), etc.
4. Reference board inside the file: front/side/back of Elyra, plus 3 benchmark
   stylized isometric/ARPG characters for proportion and readability. Stylized
   proportions are typically 4–6 heads tall vs 8–9 heroic [S7] — pick Elyra's
   head-count explicitly (suggestion: ~6 heads, readable head/hair mass at
   isometric distance without going chibi) and measure the blockout against it.

### 1. Blockout (silhouette first, no detail)

1. Primitives only: head sphere/box, neck cylinder, torso tapered box, pelvis,
   upper/lower arms and legs as tapered cylinders, mitten hands, boot blocks.
   Mirror modifier on X with clipping for symmetric parts.
2. Add the identity masses immediately, as crude shapes: bob hair volume
   (sphere shell cut at jaw), halo ring, ear-unit boxes, cloak as a draped
   plane/cone behind the body, scarf torus + two tails, armour-dress skirt
   cone, oversized mechanical glove/boot blocks, shard placeholders floating
   beside her.
3. Judge only silhouette: front, side, back, and **the isometric gameplay
   angle** (set a camera matching the game: same pitch/yaw/distance). If Elyra
   is not recognisable as a black/white/purple shape with a halo at that
   distance, fix proportions now — detail will not save it.
4. Use the Sculta model here only as a measuring reference (height, limb
   lengths); do not trace its topology.
5. Gate: blockout approved from gameplay camera before any detail work.

### 2. Body modelling (Route A) / sculpt (Route B)

Route A (default):
1. Model half the body with Mirror; keep quad-dominant topology, even edge
   spacing, density only where deformation or silhouette needs it [S1].
2. A-pose, not T-pose: arms ~30–45° down from horizontal, slight bend at elbow
   and knee, legs slightly apart, fingers straight and separated. A-pose
   deforms better at the shoulder/hip and matches how the cloak/scarf hang;
   the slight limb bend also tells Rigify which way joints fold [S12].
3. Build in this order: torso → pelvis → legs → feet/boots base → arms →
   hands → neck → head. Keep limb cross-sections 8–12 vertices (12 is a good
   middle between blocky 8 and wasteful 16 for limbs) [S3].
4. Hands: mechanical gloves forgive a lot — model glove shells with segmented
   finger boxes rather than organic fingers, but keep finger separation so
   casting gestures read. Decide finger count/bones with file 05 before
   modelling (full fingers vs mitten-with-segments).

Route B (head/organic parts):
1. Sculpt rough forms only; do not detail before retopology — that work is
   thrown away. Order: rough sculpt → retopology → multires/detail → bake [S3].
2. Keep the sculpt in `HIGH`, hidden during export.

### 3. Outfit as separate meshes

Model clothing as separate objects over the body (duplicate body faces as the
base, Solidify/extrude for thickness, separate UVs from body) [S7]. For Elyra:

- **Armour dress**: hard panels (breastplate, skirt tassets) modelled as
  bevelled shells with real thickness; soft under-dress as a cone/skirt mesh.
  Delete body faces hidden under armour only at the very end (after weights
  transfer strategy is decided in file 05) — hidden faces cost tris but
  deleting early causes holes during posing tests.
- **Cloak**: single-sided plane mesh with thickness faked by a Solidify
  modifier at export or a double-sided material in Godot (see pitfalls).
  Model the tattered hem as **geometry** (zig-zag edge), not alpha texture —
  alpha sorting + mip shimmer at isometric distance looks worse and costs
  overdraw. Purple lining = separate slightly-offset inner surface or a
  second material on the back faces; a separate inner mesh is easier to
  weight and to colour-contrast.
- **Scarf**: torus/wrap around neck + two tail ribbons. Tails are separate
  meshes with their own bone chains (file 05).
- **Mechanical gloves/boots**: segmented plates over hand/forearm and
  shin/foot; each plate a closed-ish shell so gaps at joints read as
  mechanism, not holes. Keep plate edges bevelled (small bevel, 1–2 segments)
  for highlight readability.
- **Halo**: thin torus, low segment count (e.g. 24×6), gold material, separate
  object, rigid to head. Slight emissive in Godot, not in the texture.
- **Ear units**: small hard-surface boxes/cylinders at ear position, gold/dark,
  separate objects, rigid to head. They must not intersect the bob silhouette
  confusingly — check from gameplay camera.
- **Eyes**: red iris as separate small spheres/discs slightly proud of the
  head surface, or painted on the face texture with emissive mask. Separate
  geometry + emissive reads better at distance and allows blink shape keys on
  eyelids; painted eyes are cheaper. Decide once.
- **Shards**: one shard mesh (elongated octahedron/cone cluster, flat-shaded
  facets), instanced/duplicated in Godot. Never skinned, never merged.

### 4. Hair (bob)

1. Hair cap: duplicate top head faces, separate, scale out slightly [S11] —
   prevents skin showing through gaps.
2. Locks: 14–22 large tapered clumps (curve with bevel converted to mesh, or
   extruded/tapered boxes) forming the bob: fringe locks, side locks framing
   the face to jaw length, back mass. Large shapes first, small strands last;
   silhouette must read from front, side, and isometric top-down [S11].
3. Solid mesh locks, no alpha hair cards: stylized solid hair avoids alpha
   sorting/overdraw entirely and exports as ordinary mesh [S11]. White hair
   needs painted/baked shading (cool grey-blue shadow tones in texture) or it
   blows out to a white blob against bright ground — test on light and dark
   backgrounds.
4. Keep lock tips above shoulder/cloak collision zone; leave clearance so head
   turns and dash poses don't clip locks through the scarf/cloak.

### 5. Retopology (where Route B or cleanup needs it)

Manual retopo setup (hero/deforming meshes): new mesh object, Shrinkwrap
modifier (Project mode, target = sculpt), face-project snapping with project
onto self, Mirror with clipping, source shown in a contrasting colour/x-ray
[S1][S3]. Apply scale (Ctrl+A) on the sculpt first — Shrinkwrap works in world
space [S3][S6].

- Start from loops: rings around eyes, then mouth, then nose; decide pole
  placement deliberately [S3]. Keep 5-poles out of bend zones (cheek is fine,
  knee corner pinches) [S6].
- Poly Build tool for drawing quads on the surface; LoopTools Relax/Space to
  even out spacing [S3].
- Quadriflow (built-in) is acceptable for a *draft* on organic static parts,
  then hand-fix joints; Decimate is for LODs/props, not the deforming hero
  mesh — decimated triangles don't deform predictably [S1][S4].

Topology rules table (minimums):

| Area | Rule |
|---|---|
| Elbow, knee | ≥3 parallel loops in the joint, plus a holding loop each side [S1][S6] |
| Shoulder | 4 loops; deltoid loop for arm raise [S6][S7] |
| Wrist, ankle | Ankle 2 loops + 1 on Achilles side [S6]; wrist 2–3 |
| Hip | Loops following the leg crease; no star/pole in the deform zone [S3] |
| Fingers | 2 loops per knuckle [S6] |
| Spine/torso | Even loops per segment so twist/bend doesn't collapse [S6] |
| Eyes/mouth | Concentric rings (≥3 if expressions; see budget note) [S1] |
| Cloak/scarf/skirt | Regular grid (columns × rows) aligned to future bone chains — grid density = bone count + 1 per direction (file 05) |
| Everywhere | Quad-dominant in deform zones; triangles/ngons only in flat, non-deforming areas (armour plates, boot soles) [S4] |

### 6. UV unwrapping

1. Seams where hidden: under arms, inner legs, back of head under hair, under
   cloak/scarf/armour edges [S2]. Every hard edge (>~60°) should also be a UV
   seam or normal-map shading artifacts appear [S1].
2. Unwrap method: Angle Based (default, good on organic) or Minimum Stretch
   for least distortion on organics; Smart UV Project only for hard-surface
   bits [S1][S10]. TexTools Rectify/Straighten for cloak/scarf ribbons so
   stripes/trim stay straight [S9].
3. Average island scale, then pack with the pixel margin from the budget table
   (8 px at 2K) [S1]. Check with a checker texture: squares must stay square
   and same-sized across body/outfit; fix stretch before packing, not after.
4. One atlas for Elyra (body+outfit+hair+cloak) = one material = fewer draw
   calls. Reserve larger UV space for face, chest emblem/armour front, and
   cloak lining (visible from isometric top/back view); shrink soles, inner
   cloak top, scalp cap.
5. Mirrored UVs: allowed for symmetric armour/boots/gloves to save space, but
   never mirror anything with asymmetric detail (tatters, scarf tails, face).
   Remember mirrored islands share texture — damage/decals will mirror too.
6. Keep a second UV channel only if lightmapping/AO-bake-in-engine is planned;
   otherwise one clean UV set is the deliverable.

### 7. Materials, texturing, baking

1. **Principled BSDF only**, image textures (PNG/JPEG) — glTF exports Principled
   parameters and recognized image nodes; procedural node graphs do not
   survive export, so bake anything procedural to images [S13]. Channels:
   Base Color, Metallic/Roughness (packed: roughness in G, metallic in B of
   one image), Normal (tangent-space, +Y, Non-Color), Emissive [S13].
2. Palette discipline for readability: near-black cloak/armour must not be
   pure black — lift to very dark blue-grey with purple lining/scarf as the
   colour accent, white hair/shards as the light accent, gold halo/ear units
   and red eyes as small saturated accents. Check contrast against the
   brightest and darkest Chapter 1 ground.
3. Bake from high-poly if Route B was used: Cycles, Selected to Active,
   normal + AO; low mesh pushed slightly out along normals / cage or extrusion
   distance tuned so eyelids/thin parts don't tear [S3]. For Route A, bake AO
   only (cloak folds, under scarf, armour overlaps) and paint the rest.
4. Paint stylized shading into Base Color sparingly (hair shadow tones, cloak
   fold darkening) — Godot lighting still has to work at day/night; don't bake
   a fixed light direction into the albedo.
5. Backface culling: enable it on materials in Blender before export, or Godot
   imports cull-disabled materials and renders backfaces everywhere (perf cost)
   [S14]. Exception: cloak/scarf/skirt inner surfaces that must render from
   both sides — give those their own double-sided material deliberately.
6. Alpha: avoid on Elyra except possibly shard glow sprites (Godot-side).
   Tatters, hair tips, and scarf ends are geometry (see above).

### 8. Pre-rig cleanup

1. Apply all transforms (Ctrl+A > All Transforms) on every export mesh: scale
   1, rotation 0 [S12][S14].
2. Merge by Distance (default 0.0001 m) to weld duplicates; check non-manifold
   / loose geometry; recalculate normals outside. Duplicate vertices are a
   direct cause of automatic-weight failures and unweighted islands [S12].
3. Triangulate deliberately: add a Triangulate modifier (or export with Apply
   Modifiers) so triangulation is chosen in Blender, not unpredictably in
   Godot, especially around ngons [S14]. Keep the quad master in the .blend;
   triangulate only the export copy/modifier stack.
4. Modifier stack order for export meshes: Mirror (applied or exporter-applied)
   → Solidify (cloak) → Triangulate → Armature (added in file 05, never
   applied). Exporter Apply Modifiers must not apply the Armature modifier —
   verify on first export (file 05 checklist).
5. Rest pose = the A-pose modelled above. Mesh must not be deformed by bones
   at export; skeleton reset to rest pose [S14].

### 9. Animation set this mesh must support (design constraints)

Full timings/poses are in file 05. Modelling must not block any of these:

| Clip | Modelling requirement |
|---|---|
| `idle-loop` | Cloak/scarf/hair clearance at rest; breathing doesn't clip armour into chin/scarf. |
| `walk-loop`, `run-loop` | Skirt tassets + cloak hem clear the thighs/boots through full stride; boot plates don't intersect at passing pose. |
| `dash` | Deep forward lean + cloak streaming back: cloak grid must bend without stretching texture stripes; hair locks clear shoulders. |
| `attack` (combo set) | Full arm/shoulder range for shard-casting gestures; glove segments don't collapse; scarf tails clear arms. |
| `hurt` | Recoil twist: torso loops support spine twist; halo/ear units rigid (no stretch). |
| `cast` / `death` (later) | Raised-arm poses; death fall — cloak must not clip through ground plane obviously (accept some, hide with dissolve in Godot if planned). |

Pose-test the unrigged mesh by hand-rotating blockout bones or use the file 05
test poses as soon as a first rig exists; fix clipping in topology, not by
shrinking the animation.

### 10. Export settings (mesh side; rig side in file 05)

File > Export > glTF 2.0:

| Setting | Value | Why |
|---|---|---|
| Format | glTF Binary (.glb) | Single file, textures embedded, smallest; Godot recommended format [S14] |
| Include | Selected Objects (EXPORT collection only) | Keeps REF/HIGH out of the game |
| Transform > +Y Up | On | glTF/Godot are Y-up; exporter converts from Blender Z-up [S14] |
| Data > Mesh > Apply Modifiers | On | Bakes Mirror/Solidify/Triangulate as authored [S14] |
| Data > Materials | Export | Principled + image textures only [S13] |
| Data > Compression (Draco) | Off | Avoids import cost/compatibility issues in Godot [S16] |
| Backface culling | Set per material in Blender first | Prevents cull-disabled import [S14] |

Then import into Godot/Blazium, instance in a test scene with gameplay camera
and Chapter 1 lighting, and screenshot front/side/back/isometric. That
screenshot — not the Blender viewport — is the approval artifact.

## Checklists

**Blockout gate**
- [ ] Height/head-count locked, feet at Z=0, facing -Y, origin between feet
- [ ] Silhouette recognisable at isometric gameplay distance
- [ ] Identity masses present: bob, halo, ear units, cloak, scarf, armour dress, mech gloves/boots, shard placeholders

**Topology gate (before UVs)**
- [ ] Tri count within 8,000–12,000 LOD0 budget (shards excluded)
- [ ] Joint loop minimums met (table above); no poles in bend zones
- [ ] Quad-dominant deform zones; even edge spacing; limb sections 8–12 verts
- [ ] Cloak/scarf/skirt grids aligned to planned bone chains
- [ ] No internal/hidden faces except documented under-armour faces
- [ ] Merge by Distance done; normals outward; transforms applied

**UV/material gate**
- [ ] Seams hidden; hard edges are seams; checker texture even, no bad stretch
- [ ] Texel density uniform (spread ≤ ~1.3×, documented exceptions only)
- [ ] 8 px island margin at 2048²; packing efficient, face/cloak-lining prioritised
- [ ] Principled BSDF + image textures only; ORM packed G=roughness, B=metallic
- [ ] Backface culling on except deliberate double-sided cloth material
- [ ] Palette contrast checked on bright + dark ground, day + night lighting

**Export gate**
- [ ] GLB exported with table settings; only EXPORT collection included
- [ ] Imported in Godot/Blazium; scale/forward correct without manual rotation fix
- [ ] Gameplay-camera screenshots reviewed (front/side/back/isometric)

## Pitfalls

- **Detailing the sculpt before retopo** — thrown away; rough → retopo → detail [S3].
- **Auto-retopo/decimate as the hero mesh** — edge flow won't deform; manual
  retopo for anything that bends [S1][S4].
- **Modelling at wrong scale / unapplied transforms** — breaks Rigify fitting
  and automatic weights, and exports a node transform Godot must undo [S12].
- **T-pose modelling** — shoulder/hip deformation and cloak hang both suffer;
  use A-pose with slight elbow/knee bend [S12].
- **Pure-black outfit + white hair with no painted shading** — silhouette
  collapses at distance; lift blacks, shade hair, accent with purple/gold/red.
- **Alpha hair cards / alpha tatters** — sorting and overdraw for no gain on a
  stylized bob; solid locks and geometric tatters [S11].
- **Procedural materials** — silently dropped by glTF export; bake to images [S13].
- **Forgetting backface culling** — every material imports double-sided [S14].
- **Judging only in Blender close-up** — isometric distance hides face detail
  and exaggerates silhouette/contrast problems; judge in Godot.
- **Merging shards/halo into body** — they need separate motion/materials;
  keep separate objects from day one.
- **Deleting under-armour body faces too early** — holes appear in extreme
  poses; delete late, after pose tests.

## Elyra-specific notes

- **Cloak**: biggest silhouette element from isometric back/top view — spend
  tris and UV space on its shape and purple lining. Grid topology (columns ×
  rows) matching file 05 bone columns; tattered hem as geometry; hem above
  boot tops so run/dash strides don't clip. Inner lining mesh slightly offset,
  purple, double-sided material only here.
- **Hair**: white bob = light-value anchor. 14–22 solid locks + cap; fringe
  must not cover red eyes from the isometric camera (camera looks down —
  fringe reads longer than in front view; test in Godot). Paint cool shadow
  tones; keep tips clear of scarf/cloak.
- **Scarf**: purple accent at neck + two tails = secondary-motion showcase.
  Tails as ribbons with straightened UVs (TexTools Rectify) so any trim/stripe
  stays clean while bending.
- **Halo/ear units**: gold, rigid, separate; halo thin enough to read as a
  ring from above (isometric view sees it as an ellipse — check thickness).
  Ear units must read against white hair: dark outline/contrast in texture.
- **Armour dress**: hard panels over soft skirt; tassets segmented so legs can
  stride; skirt cone wide enough for run, narrow enough not to swallow cloak.
- **Mechanical gloves/boots**: segmented plates, bevelled edges, slightly
  oversized for readability; finger segments if casting gestures need them.
- **Shards**: separate white crystal mesh, flat facets, emissive handled in
  Godot; model 2–3 shard variants (long/short) for orbit variety. They are
  props/VFX, not part of the character tri budget, but keep each < ~300 tris.

## Sources

- [S1] Blender retopology & UV guide (edge flow, budgets, margins): https://www.skillopedia.ai/skills/blender-retopology-uv
- [S2] Blender character modelling roadmap (pipeline order): https://www.roadmap-creator.com/blog/blender-character-modeling-roadmap
- [S3] Sculpt → retopo → bake order, limb rings, shrinkwrap setup: https://github.com/NandoSerrano85/blender-art-skills/issues/23
- [S4] Game character creation in Blender (mobile budgets, topology for motion): https://www.bevelfish.com/blog/game-character-creation-blender
- [S5] Polycount reduction / mobile triangle targets and LOD ratios: https://www.creatuneagency.com/en/blog/reduce-polycount-ai-3d-model/
- [S6] Retopology in Blender (joint loop counts, poles, budgets): https://quickpoly.com/blog/retopology-in-blender-turn-a-dense-sculpt-into-a-game-ready-mesh
- [S7] Character artist workflow (proportions, clothing as separate mesh, hair approaches): https://github.com/stewartmoreland/blender-skills/blob/HEAD/skills/character-artist/SKILL.md
- [S8] Character retopology for game engines (quad flow, polygon budgets): https://bitsoulhosting.com/marketplace/blog/character-retopology-game-engines-high-poly-to-game-ready
- [S9] TexTools documentation (UV tools, texel density, padding): https://www.renderhjs.net/textools/blender/
- [S10] UV unwrapping in Blender (methods, texel density starting points): https://quickpoly.com/blog/uv-unwrapping-in-blender-clean-islands-even-texel-density
- [S11] Anime/stylized hair in Blender (cap + 10–30 locks): https://www.omnikit3d.com/blog/how-to-make-anime-hair-in-blender
- [S12] Blender rigging: Rigify, weights and game export (scale, facing, merge, 4 influences): https://voyager.so/blog/blender-rigging
- [S13] Blender 5.2 LTS Manual — glTF 2.0 exporter (materials, triangulation, influences): https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html
- [S14] Godot documentation — Importing 3D scenes (glTF recommended, -Y front, culling, triangulation): https://docs.godotengine.org/en/4.1/tutorials/assets_pipeline/importing_scenes.html
- [S15] Blender Manual — Rigify basic usage (metarig, 1 unit = 1 m, generate): https://docs.blender.org/manual/ja/3.0/addons/rigging/rigify/basics.html
- [S16] Blender to Godot export checklist (GLB settings, compression off, loop naming): https://app.cinevva.com/guides/blender-to-godot-export-checklist
