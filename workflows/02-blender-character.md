# 02 — Blender Character Modelling: Stylized, Game-Ready (Elyra / Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — Purpose; Tools (free only); Hard numbers (budgets); Step-by-step workflow; Checklists; Pitfalls; Elyra-specific notes; Human models deep dive (2026-12-28); Sources. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **SUPERSEDED-for-Elyra banner (2026-12-28):** Elyra/NPC cast is now
> detailed 2D sprites (256×384, 8 guaranteed / 16 stretch; owners 31/04,
> rig 05 §16D). This file's 3D-Elyra modelling route, Elyra tri budgets
> (8–12k etc.) and ortho-12 m reads are **superseded for the 2D cast** and
> kept as historical craft reference. **Blender remains current for the
> isometric 3D town/props** (03/12/69) and any approved 3D set dressing.

## Purpose

[Historical 3D-Elyra route — superseded, see banner] Produce one hero character — Elyra — as a clean, deformable, textured mesh that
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
- **TexTools** (NOT INSTALLED locally; historical/research mention): UV layout, texel-density get/apply, padding,
  rectify/straighten, baking helpers [S9].
- **Krita or GIMP** (NOT INSTALLED locally; historical/research mention): texture painting touch-ups outside Blender, if needed.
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
| Hero triangles, mobile [superseded for 2D Elyra cast — no Elyra tris in current direction] | 5,000–15,000 [S1][S5]; another guide says 3,000–10,000 with ≤1024² textures [S4]; stylized mobile can be 1,000–5,000 [S6] | **LOD0 target 8,000–12,000 tris total** (body + outfit + hair + cloak, excluding shards). Isometric camera + many on-screen enemies argues for the low half; hero close-ups argue against going below ~8k. |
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
- **Halo** (concept-locked 2026-12-28): NOT a torus/wire. Flat broken
  ribbon band, floating and tilted (~21° pitch, ~13° roll, screen-right
  dips in front view), incomplete circle: 4 long arcs (~116°/70°/58°/58°)
  with 12–14° gaps, tapered notched ends, one small diamond fragment.
  Outer Ø ≈1.1× hair width, centre ~25 mm behind crown, ribbon ~26 mm
  wide × ~7 mm thick, chamfered edges, dark-bronze edge rails, runic
  glyph insets (dark recess + warm emissive core; geometry dialogue,
  fewer gameplay). Gold `#C9A44D` metallic, bronze `#6E5220` recesses,
  slight warm emissive in Godot. Merge by material (≤4 meshes), rigid
  100% Head bone, separate from body/shards. Acceptance: broken gold
  ellipse reads greyscale at gameplay iso, ≥3 px band, no hair intersect.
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

## Human models deep dive (2026-12-28)

Ownership: 02 owns human modelling craft; 31 cast identity, 05 rig/animation,
41 pipeline/QC, 54 texture painting. [S]=sourced, [P]=Eclipsia proposal.
Gates HM1–HM6 at end, all NOT RUN.

### Proportions & iso readability
- [S] Realistic adult ≈7.5 heads, heroic ≈8, stylized ≈5–6; fewer heads reads
  younger/cuter regardless of face detail [S17][S18].
- [P] At ortho 12 m [superseded → ortho ~9 m] / pitch −35.264°, a 1.70 m human is ~11–12% of screen
  height; head ≈17 px at 7.5 heads, ≈21 px at 6 heads (1080p). Face anatomy
  cannot carry identity in gameplay — silhouette, hair mass, palette and
  signature gear do.
- [P] Adults 6–6.5 heads (Elyra ~6.5, avoid childlike); elves 7–7.5 slender,
  dwarves 4.5–5 broad, beastfolk 5.5–7 (ears/muzzle/tail mass counts),
  artificial beings off-canon only where silhouette shows construction.
  Keep adult head size broadly consistent; vary leg:torso, shoulder/pelvis
  width, posture — separates species/height from age.
- [P] Exaggerate head/hair, shoulders, hands, feet, signature equipment;
  preserve negative space arm↔torso and between legs; no limb-to-torso
  tangents, no uniform limb thickness (blob in silhouette test).

### Anatomy landmarks that survive
- [S] Bony anchors: sternal notch, clavicles/acromion, costal arch, iliac
  crest/ASIS, greater trochanter, olecranon, wrist styloids, patella, tibial
  crest, unequal malleoli; elbow ≈ waist, wrist ≈ crotch, fingertips
  mid-thigh [S18].
- [P] Elevated camera sees top/front: trapezius slope, deltoid cap, clavicle
  line, forearm taper, dorsal hand, ribcage-vs-pelvis tilt, iliac crest,
  front thigh, patella, shin crest, foot length/toe direction. Omit or
  bake-only: nipples, navel, ab segmentation, small tendons/striations.
- [P] Body variation on independent axes, not male/female templates: stature,
  leg:torso, shoulder width, pelvis width, ribcage depth, limb girth, muscle
  placement, fat location, posture, age (spinal curve, shoulder slope, sag —
  not just grey hair). Occupation/life history explains bodies.

### Face, hands, feet density
- [S] Animatable face: ~3 concentric loops per eye, 3 elliptical mouth loops,
  poles at corners not lids/lips/nose tip [S19]. Hands: loops at every
  knuckle, webbing, palm cupping, thumb-base flow [S19].
- [P] Spend face density only if dialogue close-ups use the same mesh;
  otherwise socket/brow/nose/jaw planes + painted/atlas eyes-brows-mouth
  (blink/talk/angry swaps). Species ears/horns/hair read better than nostrils.
- [P] Elyra hands get disproportionate density (skin→robotic damage is
  identity): healthy/damaged on same cage/silhouette, enlarged palm,
  thicker/shorter fingers, clear thumb opposition. NPCs mitten+thumb;
  hero thumb+index+grouped fingers. Feet = wedge + toe-cap silhouette.

### Joint topology & deformation
- [S] Elbow/knee ≈3 hinge loops; shoulder 3–5 rings into chest/back/armpit;
  hip ≈4 loops/fan through groin/buttock; wrist/ankle ≈2. Poles away from
  joint centres/creases; loops closer inside a bend [S19][S20].
- [S] Linear-blend skinning loses volume (90° blend ≈71% radius; 180° twist
  collapses, "candy-wrapper") — topology alone cannot fix shoulder/hip/
  forearm-twist/neck [S21].
- [P] Gate topology on acceptance poses, not T-pose: arms overhead/across,
  elbow 135°, deep crouch, hip flexion+abduction, wrist pronation, head
  turn/tilt. Corrective shapes/helper bones first: shoulder/armpit, hip/
  groin, elbow/knee volume, forearm twist. Clothing inherits joint loops.

### Base mesh & cast variant system
- [S] Modular parts need one skeleton/rest pose and identical seam rings
  (neck/waist/wrist/ankle) so one animation set drives all mixes [S22].
  Morphs need identical topology/vertex order; clothing/hair need matching
  morphs; Godot blend-shape data can explode VRAM with many keys — bake
  unused keys [S23].
- [P] 2–3 archetypes (slim/average/broad, shared topology), not 29 unique
  bodies. Author variation as Blender shape keys, **bake per named character
  at export**; live keys only Elyra (blink/brow/mouth/damage, ≤6, head/hands
  separate meshes). Height/posture via bone scale + stance, not morphs.
- [P] Anti-clone recipe (data, per NPC): archetype + baked morph mix + hair +
  outfit slots + palette/skin/hair colour + posture/idle + one signature
  prop/scar. Validate cast side-by-side in silhouette.

### Outfit layering & clipping
- [S] Slots head/torso/hands/legs/feet + hair/outfit/gear; covered triangles
  must be masked per layer or layered clothing clips/wastes [S24]; clearance
  strata skin 0 / under ~2–4 mm / mid ~5.5–8.5 / plate ~10–14 / drape
  ~15–22 mm, weight-copy from skin for soft garments [S25].
- [P] Every outfit declares `hides_zones[]`; assembler toggles pre-sliced
  body submeshes (no runtime mesh surgery). Cuff/belt overlap bands hide
  seams. Clipping QC is combinatorial: top×bottom×hair×extreme animations.

### Clothing 3D volume — never flat (2026-12-28)

- [P] Verdict: flat clothing is a **geometry failure**, not a texture
  failure. Painted folds on a body-duplicate shell still read 2D at iso.
  Volume stack, in order: (1) garment silhouette masses, (2) ease off
  skin, (3) real thickness/rims at openings, (4) fold geometry that
  changes outline/light, (5) separated layers, (6) raised trim/seams,
  (7) painted value/material last. No later step rescues a skipped one.
- [S] Start fitted garments from extracted body faces pushed out by ease;
  loose garments from patterns/cloth drape; then retopo, weight-copy and
  pose-check [S47][S48]. [P] Ease starting points: fitted cloth 5–10 mm,
  jacket/dress 10–20 mm, armour/drape uses strata above (10–22 mm).
  Clothing must bridge anatomy (armpit, crotch, waist hollow), never trace
  every rib/muscle — tracing skin is the main "painted-on" tell [S47].
- [S] Thickness: fabric shell ~2–4 mm, leather/armour ~5–10 mm; model
  visible hems/cuffs/collars/open edges, avoid doubling invisible inner
  shell everywhere [S47][S48]. [P] Iso exaggeration: at ortho 12 m [superseded → ortho ~9 m] real
  3 mm is sub-pixel, so visible rims/hems/collar edges get 6–12 mm visual
  thickness, bevelled 1–2 segments to catch a highlight; inner lining
  (Elyra purple) is a real offset surface at hem/front opening, not a
  backface colour trick alone.
- [S] Fold grammar before sculpting: mark anchors (shoulder, waistband,
  belt, cuff), tension zones, compression zones and gravity; a fold has
  peak/ridge/valley and volume is sculpted before carving the valley
  line [S47]. Stylized = fewer, broader folds with clear cadence, locked
  anchors/collision logic [S49][S50]. [P] Elyra/cast fold budget: primary
  folds in geometry (cloak/skirt amplitude ~15–35 mm, spacing ~40–90 mm;
  torso/sleeve ~8–20 mm), secondary folds normal/painted AO, tertiary
  weave/stitch/embroidery texture only. A fold that changes silhouette
  can never be a normal map [S47].
- [S] Blender routes: manual sculpt (Grab silhouette, Clay Strips/Inflate
  volume, Draw Sharp valleys), Cloth Brush/Filter for local simulated
  folds (masked vertices pin anchors), Multires for bakeable detail
  [S47][S51]; full cloth sim only as a drape donor on even quads, then
  retopo — never runtime sim for cast clothing [S52]. [P] No Marvelous/
  CLO dependency (paid); pattern logic is borrowed, tools stay Blender.
- [P] Layer separation sells depth: skin < under-dress < armour dress <
  cloak < scarf, each stratum visibly offset with shadow gap and overlap
  bands (belt over dress hem, cuff over sleeve, scarf over cloak mantle,
  pauldron over cloak). Trim that catches light (gold piping, belt,
  buckles, collar edge) is geometry; stitching/filigree is texture.
  Elyra check: black cloak, purple lining, black armour and purple scarf
  must separate by value + gap + rim light, not colour alone.
- [S] Retopo follows joints + garment construction, not every wrinkle;
  silhouette folds stay geometry, micro-folds bake [S47][S48]. [P]
  Weights: fitted layers copy body weights; skirt/cloak/scarf tails get
  own 2–3-bone chains with waist→hem gradient (05 owns rig); rigid
  plates 100% one bone. Clothing gets ~35–50% of hero tri budget —
  silhouette spend, not wrinkle spend. LOD1 keeps fold family/hem shape,
  drops secondary folds first [S50].
- [P] Flatness QC (HM12): greyscale gameplay-camera capture — garment
  masses, layer gaps and hem thickness read without colour/texture;
  turntable front/side/back/iso-top; acceptance poses with no
  poke-through; hem/cuff/collar rims visible; no alpha-dependent
  silhouette. Fail = add ease/thickness/fold geometry, never more paint.

### Skin, hair, eyes (stylized mobile)
- [P] No SSS/PBR skin: pixel-texture albedo, painted AO under hair/chin,
  2-step toon ramp, one rim term; skin tone = palette swap. Hair = solid
  sculpted clumps, 2–3 painted value bands, no alpha cards (sorting/overdraw
  + pixel style) [S26]. Vertex-colour masks (main/secondary/accent) recolour
  shared materials cheaply.

### LOD & damage state
- [S] Godot auto-LOD can round faces/thin parts and glitch skinned meshes;
  manual LODs via Visibility Ranges are the alternative [S27].
- [P] Ortho 12 m [superseded → ortho ~9 m] ≈ constant screen size: LOD value is crowd count, not
  distance. LOD0 hero/named; LOD1 ~50% (fingers→mitten, hair merged,
  face texture-only) background NPCs. Never auto-decimate Elyra.
- [P] Damage: same topology, shader mask blends skin→robotic (colour/
  roughness/emissive cracks) by health threshold; swap meshes only hands/
  forearms/face plates where silhouette changes, swapped during hit-flash
  to hide pop. No wound render-targets on mobile.

### Blender workflow (human-specific)
1. References locked (turnaround, §Prompt making) → blockout at final scale
   (1 unit = 1 m), A-pose, Mirror modifier on body/head, apply before
   asymmetric detail. Collections: `BODY / OUTFIT / HAIR / PROPS / REF`
   (REF non-render, non-export).
2. Sculpt or box-model primary forms → retopo (Poly Build + Shrinkwrap +
   Snap; Quadriflow draft only) with joint/face/hand loops above → check
   acceptance poses with a throwaway Rigify fit before UVs.
3. Shape keys authored on archetype (body/face variants, correctives);
   duplicate+bake per character for export; keep master .blend with keys.
4. UV one atlas per character class; Data Transfer / weight-copy from body
   to outfit layers; Vertex Weight Proximity or manual paint at joints.
5. Materials: Principled → bake to image textures (glTF drops procedural);
   vertex-colour masks for palette swaps. Export GLB, verify in Blazium at
   gameplay camera, silhouette + acceptance poses, before calling candidate.
- Headless/scripted builds: deterministic scripts + preview renders at iso
  pitch; maker visual passes, Neonyne look verdict (no art-QC gate).

### Image-to-3D (free only)
- [S] Single image invents unseen sides: flattened back, smeared texture,
  fused fingers/limbs, mirrored asymmetry, baked shadows. Multi-view
  (front/side/back aligned, same light/framing) roughly halves silhouette
  error; misaligned views are worse than single [S28][S29].
- [S] Output = dense irregular triangles, scattered UVs, melted face/hands/
  accessories; retopo + re-UV + repaint mandatory for animated characters
  [S30]. Lighting bakes into albedo; uneven texel density [S31].
- [S] Free/open: TripoSR (MIT), InstantMesh (Apache-2.0/conditions),
  Hunyuan3D open weights (community licence limits), Meshy free CC BY 4.0 —
  verify licence at use; no paid API/signup [S32].
- [P] Verdict (matches local test ~50k faces/fragments/cleanup): reference/
  blockout/proportion check for Elyra; NPC use only after full retopo/UV/
  repaint/rig — saves sculpting, not pipeline steps. Never ship raw output.
  Log tool/date/licence/input provenance per asset (41 owns manifest).

### Prompt making (concept, turnaround, image-to-3D input)
- [S] Turnaround: exact panel count/order (front 0°/side 90°/back 180°),
  orthographic, neutral pose, same scale/ground line, identity lock
  (face/hair/proportions/outfit/colours/asymmetry side), plain background,
  even light, no text [S33]. Image-to-3D input: one uncropped subject,
  A-pose arms 30–45° clear of torso, legs apart, plain background, soft even
  light (hard shadows bake in as dents), chunky shapes; thin straps/chains/
  flyaway hair merge [S34]. For image-input tools the image is the brief;
  prompt box may not reach the model [S35].
- [P] Three prompt types: (a) concept — identity+silhouette+palette+mood,
  drama/props allowed; (b) turnaround — identity-lock block reused verbatim
  + presentation block, generate from approved anchor, one view per
  generation if sheet drifts; (c) image-to-3D — clean A-pose regeneration,
  no cape/props/weapon in hand, hair as solid masses, neutral expression,
  matte colours; crop views separately for multi-view.
- Negatives: `no text, watermark, extra limbs/fingers, fused arms, cropped
  feet, perspective, cast shadow, busy background, jewellery/chains,
  transparent fabric, action pose, duplicate character`.
- Failures to check: identity drift between panels, mirrored asymmetry,
  height/proportion change, back-view outfit redesign, age/beautification.
- Elyra turnaround template: "Orthographic character turnaround, exactly 3
  full-body views side by side, front/side/back, same scale, shared ground
  line. Same character: young woman, short white bob, red eyes, thin gold
  halo, tattered black cloak, purple scarf, black armour dress, mechanical
  gloves/boots. Neutral A-pose, arms clear of torso, neutral expression,
  identical outfit/colours/asymmetry in every view, plain light-grey
  background, even flat lighting, no props, no text, no shadow."

### Reference study: semi-realistic anime heroine (general lessons only)
Studied from public previews + the official modeller interview [S36][S37];
**no model downloaded, no mesh/design element copied.** Distinctive elements
of any copyrighted character (visor, logos/embroidery, signature cutouts,
weapon, exact hair+dress combination) are never reused — only general craft:
- [S] Benchmark-first: the rough model locked silhouette, proportions,
  shader design, bone count/control of moving parts and mass-production cost
  before high-detail sculpting; game model = raw polygons + baked contour/
  colour/material maps from the high model, budgeted for 60 fps [S36].
  [P] Elyra equivalent: lock 6.5-head proportions, material zones, cloak/
  scarf/hair bone counts and tri/draw-call budget on the blockout; detail
  passes may not change those without re-approval.
- [P] Value masses carry the read: light hair/skin vs dark outfit vs one
  accent. Elyra at iso is mostly seen from above/back, so the dark cloak
  must not become a black triangle — break it with purple lining visible at
  edges/in motion, gold trim lines, fold value bands, and light anchors
  (white bob, halo, white shards) spaced around the silhouette. Lift blacks
  toward blue/violet; pure black kills fold detail on phone screens.
- [P] Proportions: console heroines ~7.5 heads with long legs read elegant
  at close camera; at ortho 12 m [superseded → ortho ~9 m] that head is ~17 px and legs thin out.
  Keep Elyra ~6.5 heads, but borrow the *ratios*: longer leg share, narrow
  waist placement, sloping shoulders, small ribcage — elegance from ratios,
  readability from head/hair/hand/foot exaggeration. A/B a 6.8-head variant
  only as candidate for Neonyne look verdict.
- [S] Hair = cap + 10–30 large tapered locks, thick root → sharp tip,
  grouped fringe/sides/back, 1–2 painted highlight bands, no strands
  [S11][S38]. [P] From iso top view the bob reads as a disk: vary the
  outline with chopped tips and negative gaps, keep fringe above red eyes,
  side locks frame (never cover) the face, back mass clears scarf/cloak.
- [P] Dress/cloak forms: fitted torso against a flared lower triangle is
  the readable shape; volume at shoulders (pauldrons/cloak mantle) balances
  hip/hem width. Elyra: split cloak into back panels + tassets with stride
  openings so legs read in run/dash; hem detail as geometry silhouette,
  fine lace/embroidery as texture only (alpha lace = sorting/overdraw on
  mobile). Inner layer mesh under skirt/cloak so no holes at any pose.
- [S] Dark cloth quality comes from material response (velvet-like sheen),
  tuned so no single element overpowers the whole [S37]. [P] Elyra zones:
  matte cloak with faint sheen rim, glossier armour/boots, smooth skin,
  painted hair highlight, emissive only shards/gems/eyes. ≤4–5 material
  zones, merged by material; fan-model tri counts (77k–3.1M) are not a
  mobile target — budget in Hard numbers above governs.
- [P] Topology/normals: smooth forms need clean loops + edited normals —
  soft cheek/hair/cloth shading, sharp jaw/armour edges via split normals,
  poles hidden under hair/trim. Separate meshes: hair, cloak panels, scarf
  tails, armour, boots/gloves, shards; seams hidden under trim/cuffs.
  Covered body triangles deleted (hides_zones), not just hidden.
- [P] Rig/deformation: soft parts get bone chains, not cloth sim — cloak
  columns, scarf tails, hair tips, skirt/tassets each 2–3 bones with
  waist→hem weight gradient, thigh capsule colliders, lag tuned in dash/
  turn/crouch acceptance poses. Rigid plates (pauldron, boot, ear units,
  halo) 100% one bone. Shoulder/hip correctives before detail modelling.
- [P] Iso detail budget: spend on silhouette, hem shape, hair outline,
  trim contrast, shard placement. Face micro-detail, fingers, embroidery
  and lace are invisible at gameplay size — texture/paint them, never
  geometry. Check greyscale + gameplay-camera capture, not beauty render.
- Elyra differentiators stay mandatory and visible: red eyes (no visor),
  gold halo + ear units, purple scarf/lining, tattered cloak, armour
  dress, skin hands full-health, 12 white shards. If a reference study
  makes her read as the reference character, it failed — revert.

### VRoid models as cast templates (2026-12-28)

- [P] Verdict: VRoid = **template/body/face/hair donor**, never ship raw.
  Value is clean anime face/hair topology, humanoid rig, expressions and
  spring-bone setup; Elyra/cast identity, clothing volume, materials and
  mobile budgets are rebuilt in Blender and exported as plain GLB.
- [S] Format: `.vrm` is binary glTF 2.0 (GLB) + avatar extensions —
  humanoid bone map, expressions, look-at, licence meta; VRM 1.0 splits
  `VRMC_vrm` / `VRMC_materials_mtoon` / `VRMC_springBone` /
  `VRMC_node_constraint`, faces +Z; VRM 0.x is one `VRM` block, faces −Z
  [S39]. Renaming a copy to `.glb` exposes mesh/skin/morphs, but generic
  importers ignore MToon/spring/expressions — inspection only, not intake.
- [S] Licence law (corrects loose "VRoid = CC0" talk): CC0 only for named
  models — β Ver AvatarSample_1–4, HairSample_Male/Female, Sendagaya
  Shino, Sakurada Fumiriya [S40]. AvatarSample_A/B/C and VRoidPreset_A–Z
  are **not CC0**; they carry pixiv conditions [S40][S41]. Current Studio
  base/preset/clothing content is pixiv-provided content, not CC0, broadly
  licensed for use incl. commercial games, but a player-facing character
  creator needs separate pixiv licence [S41]. Per-file rule: log exact
  model name, source URL, licence text/date and VRM meta in the manifest
  (41 owns manifest); unknown licence = reference only, never base mesh.
  BOOTH/VRoid Hub user models: per-seller terms, assume no redistribution.
- [P] Intake pipeline: (1) licence check first; (2) import via VRM Add-on
  for Blender (free) into a donor collection, keep original untouched;
  (3) audit tris/materials/bones/shape keys/UVs/facing/scale (1 unit=1 m,
  feet origin, Blender −Y front per §0 — VRM 0.x −Z imports flipped);
  (4) rebuild: proportions to cast archetype (Elyra ~6.5 heads), delete
  covered body tris (hides_zones), replace outfit with volumetric clothing
  (below), re-UV/atlas, repaint to colour law; (5) prune rig/expressions/
  springs to budget; (6) export plain GLB, verify in Blazium gameplay
  camera. `.vroid` project files cannot be re-edited from exported VRM
  [S42] — keep donor source + licence log, edits live in Blender.
- [S] Clothing: VRoid outfits are layered meshes over skin with skin masks
  hiding body under cloth [S43]; export "Delete Transparent Meshes" strips
  hidden tris and poke-through [S42][S44]. [P] Eclipsia clothing must read
  3D, never flat: separate meshes with real thickness (Solidify/extrude),
  fold geometry at silhouette/hem, layered strata with clearance (dress <
  armour < cloak < scarf), trim as geometry where it catches light, fine
  embroidery/lace texture-only. Weight-transfer from body + smooth at
  shoulder/hip; clipping matrix HM3 in acceptance poses, not rest pose.
- [S] Optimization: hair is the trap — procedural hair can exceed 50k tris;
  Studio export can reduce polygons/materials/bones, combine hair, delete
  transparent meshes [S42][S44]. [P] Budgets stay Hard numbers above:
  Elyra LOD0 8–12k tris total, NPCs lower by tier, ≤4–5 material zones
  merged by material, one atlas (2048 hero test vs 1024), alpha-clip
  (cutoff ~0.5) for hair/lash edges, never stacked alpha-blend. Decimate
  before shape keys are final — morph data is per-vertex, decimating after
  breaks expressions; prune expressions to blink + few emotions for
  dialogue close-ups, delete the rest (iso gameplay sees none).
- [S] Rig/animation: VRM humanoid map (55 bones defined, 15 required in
  1.0 [S39]) retargets via Godot `SkeletonProfileHumanoid` + BoneMap at
  import; A-pose needs Fix Silhouette [S45]. Spring bones = hair/skirt/
  scarf secondary motion with sphere/capsule colliders [S39]. [P] Keep
  spring chains only where iso-visible (hair tips, scarf tails, cloak
  panels 2–3 bones each); bake or bone-chain the rest per 05 §8A — no
  cloth sim, no per-NPC spring cost in crowds. Finger/eye/jaw bones only
  for hero/dialogue cast.
- [S] Engine route: godot-vrm addon imports VRM 0.x/1.0 + MToon + spring
  bones in Godot 4, but spring needs optimization and node constraints are
  buggy with retargeting [S46]. [P] Default = Blender → plain GLB (no new
  runtime dependency, MToon converted to our toon/pixel materials, shade
  colour tinted not black). godot-vrm only as a spike if spring/expression
  runtime proves cheaper than baked chains — spike verdict before adoption,
  Blazium 0.9.149 compatibility unproven.
- [P] Cast system: 2–3 VRoid-derived archetypes (adult F/M, teen/child
  proportion edit, elder via posture/face/hair) + variant recipe (hair,
  outfit, palette, proportions) per 31 anti-clone audit HM4. Elf/dwarf/
  beastfolk = ear/horn/tail parts + proportion edits on archetypes, not
  new bases. Child NPCs: proper child proportions + modest outfit, never
  scaled-down adult. Enemy humanoids share archetype rig, corrupted
  material/parts swap.
- Pitfalls: white hair blows out (painted cool shadow bands); pure-black
  cloak kills folds on phones (lift to blue/violet); MToon outlines =
  extra pass, bake/paint instead; transparent-mesh deletion can eat
  eyelash/brow edges — inspect face after; shape-key names differ 0.x
  (Joy/A/I/U) vs 1.0 (happy/aa/ih/ou) [S39]; never join rigged meshes
  across material zones needed for damage-state swaps.

### Hair deep dive — our models (2026-12-28)
Ownership: 02 owns hair modelling/construction; 31 identity/cast look, 05
spring-bone motion tuning, 24/30 shading/palette, 41 licence/manifest.
Verdict: **solid opaque locks are production hair** for mobile iso; alpha
cards only as ≤2 hero flyaways/wispy tips/fringe-lash edges in
alpha-scissor/MASK, never BLEND or stacked alpha; Blender curves/groom are authoring guides converted to tapered mesh,
never exported raw. Solid stylized clumps avoid sorting/overdraw and read
at gameplay size; cards/groom cost more and strand detail mips/shimmers
away [S53][S54][S26].

#### Construction recipe (every character)
1. **Scalp cap** slightly proud of skull, hairline shaped per character,
   coloured as hair shadow — no bald gaps from iso top view, where crown/
   parting is the most-seen surface. Exclude ears from the shell or side
   locks bowl outward; elf/beastfolk ears pierce gaps in the silhouette.
2. **Primary clumps** over cap: tapered wedges, roots tucked under cap,
   tips uneven, neighbour widths varied ≥1.5×, no parallel lines, no
   50/50 splits (push 70/30), flare-then-taper. Overlap layers — clumps
   all at one height read as a textured cap/helmet, not hair.
3. **Signature clump(s): 1–2 only** (ahoge, long side lock, braid, tuft) —
   the silhouette identifier. Flyaways max 2, hero only.
4. **Value pass:** 3 values only (base / hue-shifted shadow / highlight);
   a 4th tone muddies. Shadow hue-shifts cool (blue/purple) or warm, never
   mixed with black. Highlight = one broken band following the skull curve
   above the eye line, split across 2–3 clumps — strand stripes and
   unbroken bands read as a plastic wig [S58]. Darkest value at roots,
   underside, and hair-to-collar contact (occlusion sells 3D volume
   against clothes, same as clothing folds).
5. **Separation:** hair bottom edge must differ in value from collar/cloak
   behind it; if equal, add rim/highlight edge or change length so tips
   land on a contrasting garment zone.

#### Lock counts & budgets [Proposal, validate on device]
Longer hair = more layers, never thinner locks; lock width stays ≥~4 cm
so it survives a ~35 px head at ortho 12 m [superseded → ortho ~9 m]. Primary clumps excl. cap:
buzz/crop 5–9 · short spiky 12–18 · **bob 16–20 (fringe 4, sides 2/side,
back 6–8)** · shoulder 16–23 · long 20–28 in 2 layers · ponytail/bun/
braid 12–20 · curly/volume 18–28 bumps · child 9–12 rounder/bigger ·
elder 6–12 flatter · dwarf beard 5 major clumps + 3 lower lobes or 2–3
braids (beard is the dwarf mass; hair pulled back/shaved sides).
Hair tris: Elyra 1,500–2,500 · named cast 800–1,800 · background NPC
400–1,000 · far LOD merged helmet 300–700. One opaque material/draw
(+1 only if inverted-hull outline ships); texture inside the character
atlas, broad streaks only — fine strands shimmer at iso size. UV
convention V=root→tip, U=across lock (root AO, tip lightening, highlight
mask, dye/corruption tint all ride V). Vertex colours for root AO.

#### Fringe / sides / back / parting / volume
- Fringe 3–5 clumps, unequal widths, off-centre part default; blunt
  curtain fringe reserved for 1–2 severe/refined characters. Fringe edge
  clears or deliberately shadows eyes, never tangent to the eye line.
- Side locks are the iso identity feature: vary length class per character
  (cheek / jaw / collarbone / tucked). Back terminus is a designed shape
  (pointed V, blunt bar, twin points, braid) — backs are seen constantly;
  no uniform horizontal rim.
- Parting is a top-down graphic (centre/side/zigzag/swept/double), one
  per character, recorded in the cast sheet. Volume class flat/normal/
  big + shape language round (soft/young) / square (sturdy/dwarf/elder) /
  triangle (sharp/elf/danger); crown height +10–15% over realistic.

#### Colour & cast anti-clone system
- Pure white hair reserved for Elyra + artificial beings; elders warm
  grey at mid value so age ≠ supernatural signal. Black hair needs
  blue/purple-shifted shadow + strong highlight band or it blobs against
  dark clothes. One accent only (dyed tip/streak/accessory) at the lower
  edge. Faction/region coded by treatment (braids/rings/cuts/coverings),
  not colour alone.
- Every named character gets a hair-matrix row: mass shape, length class,
  parting, fringe type, side-lock length, back terminus, texture
  (straight/wavy/curly/spiky), value class. **No two named characters
  share >2 axes**, none share the (mass+length+value) triple. Gate render:
  black-filled + greyscale + gameplay-size lineup, identifiable without
  colour or face.
- Species/age: elf long sleek fewer larger locks, ears through gaps;
  beastfolk ear tufts + cheek-fur clumps, mane volume big, tail echoes
  hair; artificial geometric/symmetrical panel clumps + one wrong element
  (symmetry is the tell); child round mass, higher fringe, twin-tails/
  buns rationed as youth signal; teen asymmetry/spikes/dyed tip; elder
  reduced volume/receding/bun, beard/brow mass compensates. Avoid
  F=long/M=short for everyone — at least one long-haired man and one
  short-haired woman in named cast.

#### Elyra hair spec
Chin/jaw bob as one solid bell, wider at jaw than crown, slight inward
tip curl; 16–20 clumps, back terminus soft uneven points echoing the
tattered cloak (round language, triangle accents stay shards/cloak). One
side lock longer (asymmetry reads in iso); off-centre part; ahoge only
if no other named character has one. Fringe clears red eyes fully; side
locks notch around gold ear units; halo keeps a clear air gap above a
flatter crown, gold warm/saturated against hair value so the ring
separates. Base off-white (never pure white — blowout on pale ground/UI),
highlight pure-white broken crown band, shadow pale lavender-grey tying
to scarf/lining; bob tips land against dark cloak/scarf, not pale neck.
Motion: rigid-ish bell, max 2–3 tip clumps on springs — big swings break
the back/above silhouette that identifies her.

#### VRoid hair intake & technical route
VRoid native hair (25–130 cards; procedural hair can exceed 50k tris
before reduction [S59][S53]) is **reference/blockout, not shipping
geometry**. VRoid group taxonomy (Front/Back/Side/Extensions/Ahoge/Base
scalp coat) is a useful organising scheme only. Intake: import VRM via
free VRM Add-on for Blender (Blender does not simulate VRM springs [S56]),
keep original as reference, rebuild/merge into cap/fringe/sides/back/
movable tails, delete hidden interior geometry, reduce cross-sections
(3–4 sides wisps, 5–6 major locks) and length segments, rebuild UVs/
weights, export production GLB. Plain GLB carries no functional VRM
spring physics/MToon — motion is recreated natively: GLB mesh/skeleton +
Blazium `SpringBoneSimulator3D` chains in the character scene (verify
class/API in 0.9.149, Playbook 05 §8A [S57]); godot-vrm only as
prototyping route until Android/import/perf proven.
- Rig: cap/fringe roots 100% head; bob tips optional 2-bone chains; long
  locks 3–4 bones; ponytail/braid 4–6; hero 8–16 spring chains, named
  NPC 4–8, background 0–4/off. Each chain unbranched (no Y chains).
  Weights ≤4 influences, aim 1–2/vertex, root→tip gradient, no abrupt
  steps. Rest pose authored with clearance from face/shoulders/chest.
  Colliders: head sphere/capsule + neck/chest capsule + shoulder capsules
  for long hair. Tune chain/rest → colliders → drag → stiffness →
  gravity/wind last; test dash, fast turn, teleport, camera cut, blend.
- Normals: smooth per lock, weighted/split normals for clean terminator,
  cap normals blended toward head-sphere field so mass shades as one
  volume; sharper breaks at separations/tips. Merged one-mesh hair keeps
  inverted-hull outlines closed (hard edges split hulls).
- LOD: LOD0 full locks/springs; LOD1 interior/small locks removed,
  segments reduced, springs reduced/off; LOD2 merged helmet, no springs/
  outline. Hand-author hero LODs; auto-LOD only NPC after silhouette/
  weight/normal check (Playbook 41). Crowds reuse LOD1/2 + palette swaps.
- Export checklist: curves converted to mesh, scale/rotation applied,
  skeleton scale 1, influences ≤4 normalized, normals/UVs/vertex colours
  exported, procedural materials baked, opaque material, MASK not BLEND
  for wisps, double-sided only cards/thin locks, sRGB base colour.
  Validate GLB counts, reimport in Blazium, test springs/outline/LOD at
  gameplay camera before candidate.
- A/B proof ticket when Elyra hair is built: (1) optimized VRoid locks,
  (2) hand-rebuilt solid locks same silhouette, (3) +alpha-scissor
  flyaways only if (2) too blunt. Compare iso silhouette, tris, draws,
  spring stability, outline, frame time; expected winner (2).

### Gates (all NOT RUN)
- HM1 proportion/silhouette at gameplay camera (cast side-by-side).
- HM2 acceptance-pose deformation (shoulder/hip/elbow/knee/twist).
- HM3 outfit clipping matrix (slots × extreme animations).
- HM4 cast anti-clone recipe audit (no two named NPCs same silhouette).
- HM5 image-to-3D intake (licence logged, retopo/UV/repaint done, no raw ship).
- HM6 prompt-sheet consistency (identity/asymmetry/proportions across views).
- HM7 reference-study originality + iso value-mass test (greyscale gameplay
  capture; Elyra differentiators read, no copied distinctive elements).
- HM8 hair silhouette/value test (black-fill + greyscale + gameplay-size
  lineup; fringe/side/back/parting read, 3-value separation, Elyra white
  bob vs halo/cloak/pale ground).
- HM9 hair clipping/spring test (dash/turn/teleport/camera-cut; no face/
  shoulder/cloak clip, bell silhouette intact, chain/collider cost).
- HM10 VRoid hair intake (licence logged, rebuilt solid locks within
  budget, one material, GLB reimport + Blazium capture; no raw VRoid ship).
- HM11 hair anti-clone matrix audit (no two named characters >2 axes
  shared; species/age reads without colour/face).
- HM12 clothing volume (greyscale iso masses/layer gaps/rim thickness read;
  fold geometry at silhouette; acceptance-pose poke-through clean).
- HM13 VRoid intake (licence logged per file, volumetric clothing, budgets,
  Blazium gameplay-camera capture; no raw VRM shipped).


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
- [S17] Character silhouette & readability (head units, iso): https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/
- [S18] Life drawing / human anatomy landmarks & proportions: https://abljobs.com/knowledge/bfa/life-drawing-and-human-anatomy-for-artists/
- [S19] Topology reference (face/hand/joint loops): https://github.com/73k-y/3d-workflow-pipeline/blob/HEAD/TOPOLOGY_REFERENCE.md
- [S20] Topology tips for animation: https://3dmodelingservice.com/topology-tips-for-animation/
- [S21] Linear-blend skinning volume loss: https://mercemay.com/articles/computer-graphics/animation/linear-blend-skinning-volume-loss/
- [S22] Modular characters from rigged models: https://hatchery3d.com/blog/modular-characters-from-rigged-models
- [S23] Godot blend-shape VRAM / baking keys: https://forum.godotengine.org/t/extreme-vram-use-for-meshes-with-blendshapes/128808
- [S24] Layered clothing occlusion/masking: https://athiangames.com/docs/dynamic-mesh-occluder/layered-clothing
- [S25] RPG armour/cloth layering, clearance strata: https://docs.mint.gg/guides/rpg-character-armor-and-cloth-layering-preventing-clipping-and-weights-guide
- [S26] Readability at speed/distance (hair clumps): https://sarahclaritystudios.com/chapter-3-readability-at-speed-and-distance/
- [S27] Godot mesh LOD documentation: https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html
- [S28] Single-image vs multi-view image-to-3D: https://jream.com/learn/3d-modeling-and-spatial/ai-3d-generation/single-image-vs-multiview-inputs
- [S29] Multi-view alignment: https://www.tencentcloud.com/techpedia/146882
- [S30] AI concept to game-ready character (retopo mandatory): https://www.creatuneagency.com/en/blog/ai-concept-to-game-ready-3d-character/
- [S31] AI production-ready assets reality check: https://medium.com/@neil_harrison/can-ai-create-production-ready-3d-assets-a-reality-check-1e19f639a34d
- [S32] Meshy vs Tripo vs Hunyuan licences: https://vi3w.in/guides/meshy-vs-tripo-vs-hunyuan
- [S33] Character sheet / turnaround prompt: https://lumiying.com/resource/character-sheet-prompt
- [S34] Best images for image-to-3D: https://freakyjolly.com/best-images-for-image-to-3d/
- [S35] Prompting image-to-3D (image is the brief): https://help.layer.ai/articles/8007256752-prompt-tripo-for-image-to-3d
- [S36] Official character-modeller interview, benchmark rough model → high model → game model, bones/shader/cost locked early: https://blog.playstation.com/archive/2017/04/03/an-exclusive-look-at-the-creation-of-nier-automatas-2b
- [S37] Velvet cloth material response / tuning balance: https://80.lv/articles/the-artists-behind-nier-automata
- [S38] Anime hair as large tapered locks, cap + clumps, toon bands: https://www.omnikit3d.com/blog/how-to-make-anime-hair-in-blender

- [S39] VRM format/extensions/humanoid bones, 0.x vs 1.0: https://mint.gg/guides/what-is-a-vrm-file
- [S40] pixiv FAQ sample-model conditions, CC0 list vs AvatarSample_A–C: https://vroid.pixiv.help/hc/en-us/articles/4402614652569-Do-VRoid-Studio-s-sample-models-come-with-conditions-of-use
- [S41] VRoid Studio guidelines, provided content not CC0, creator licence: https://vroid.com/en/studio/guidelines
- [S42] pixiv VRM export feature, reduce polygons/materials/bones: https://vroid.pixiv.help/hc/en-us/articles/15760756822297-I-want-to-learn-more-about-the-VRM-export-feature
- [S43] pixiv skin masks, outfit/skin mesh layers: https://vroid.pixiv.help/hc/en-us/articles/4405516267033-How-to-use-Skin-Masks
- [S44] VRoid export optimization, hair/material reduction: https://docs.mint.gg/guides/vroid-studio-custom-anime-3d-avatars-vrm-blendshapes-and-glb-workflow-guide
- [S45] Godot humanoid retarget BoneMap/SkeletonProfileHumanoid: https://godotengine.org/article/animation-retargeting-in-godot-4-0/
- [S46] godot-vrm importer/MToon/spring support + limits: https://github.com/V-Sekai/godot-vrm/
- [S53] Real-time hair cards vs solid clumps vs groom, budgets, alpha traps: https://docs.mint.gg/guides/3d-hair-cards-alpha-maps-anisotropic-shading-and-realtime-glb-characters-guide
- [S54] Hair cards production guide, masked vs translucent, overdraw, mobile budgets: https://hexarstudios.com/blog/real-time-hair/hair-cards-real-time-characters-guide/
- [S55] VRoid official — decrease hair polygons: https://vroid.pixiv.help/hc/en-us/articles/360013210674-How-to-decrease-the-number-of-hair-polygons
- [S56] VRM in Blender import/fixes/export, spring bones not simulated in Blender: https://shapeweld.com/guides/vrm-in-blender
- [S57] Blazium SpringBoneSimulator3D class docs (verify in 0.9.149): https://docs.blazium.app/classes/class_springbonesimulator3d.html
- [S58] Anime hair highlight band craft: https://vidar.games/posts/anime-hair-highlight/
- [S59] CHARM VRoid dataset analysis, 25–130 hair cards per hairstyle: https://arxiv.org/html/2509.21114v1
- [S47] Clothing fold sculpting game workflow, anchors/tension/compression/gravity, silhouette folds geometry, thickness: https://vkgamedev.com/blog/sculpt-clothing-folds-blender-zbrush
- [S48] Blender clothing, ease offset/thickness, weight transfer, layered clothing, pose poke-through: https://www.skillopedia.ai/skills/blender-clothing
- [S49] Stylized 3D clothing, fewer broader folds, exaggerated readable forms: https://saharkhazeni.artstation.com/blog/WBaEL/the-stylized-approach-in-3d-clothing-design-for-games-and-animation
- [S50] Stylizing folds while keeping structure, anchors/cadence/LOD family: https://sarahclaritystudios.com/chapter-4-stylizing-folds-while-keeping-structure/
- [S51] Blender Cloth brush, masked pins, local simulation: https://3dxdev.com/blenders-cloth-brush-the-sculpt-tool-that-simulates-fabric-while-you-draw/
- [S52] Cloth simulation game characters, sim donor vs bone-driven runtime: https://bitsoulhosting.com/marketplace/blog/cloth-simulation-game-characters-blender-unity-unreal-godot
