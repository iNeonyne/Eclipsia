# 41 — Asset Production Pipeline + Import Validation (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 41 — Asset Production Pipeline + Import Validation. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

> Summary: 0. Verdict in one page; 1. Scope, inputs, outputs; 2. Folder layout and file ownership; 3. Naming contract; 4. Blender stage: model → UV → texture → material; 5. Budgets (mobile-only Android); 6. LOD and collision decisions; 7. Export → optimise → import; 8. Automated validation; 9. Worked examples; 10. Manifest, provenance, versioning; 11. QA gates PASS / FAIL / NOT RUN / BLOCKED; 12. Checklists (copy into tickets); 13. Anti-patterns (instant review flags); 14. Sources; 15. Open decisions / verifications (do not assume); 16. Model QC deep dive (expanded 2026-12-27); 17. 256×384 character atlas, memory + streaming production (2026-12-28).

## 0. Verdict in one page

Two pipelines, never mixed (locks: header/BOUNDARIES):
1. **Cast = 2D sprite-atlas (§17):** Elyra/NPC/enemy/boss/companion detailed 256×384, 8-dir guaranteed/16 stretch, residency atlases (spritepacker/Python+Pillow), `SpriteFrames`/`AtlasTexture` or one layered quad/actor; manifest + frame-economy + memory math (§17.2–17.9). No cast GLB/T-pose/skeleton/skinning/LOD mesh (dead scope); Elyra gloves/damage = sprite variants per 31 §6/6A, never 3D damage mesh; portraits 2D.
2. **Town = 3D GLB (§2–§16):** buildings/kit/props/terrain dressing only: `.blend` → `.glb` → validated → imported scene + `.import` → wrapper if needed → manifest. GLB is deliverable, not source; never edit imported scenes (reimport overwrites).
3. **Dual daggers = separate combat-only 2D layer, idle 0 crystals** (§17.6/§17.8, D24/D26): 2 dagger draws + 1 trail, shared atlas+material; never baked into body. Paused 12-shard route (12 draws) is spec-ready only (70); budget BOUNDARIES PB-D15 pointer only.
4. **Compression extensions banned** for engine GLBs (`KHR_draco_mesh_compression`, `EXT_meshopt_compression`, required `KHR_mesh_quantization` refused [Sourced §14]): gltfpack only `-noq`, no-`-c` (§7.2), after one-asset Blazium 0.9.149 import proof.
5. **Validation:** source audit → file audit (GLB town/atlas cast) → headless import + scene walk → gameplay-camera capture (ortho yaw 45°, pitch −35.264°, ~9 m) → Android device proof; lower PASS never substitutes higher; PASS/FAIL/NOT RUN/BLOCKED with owner+evidence (§11).
6. **QC:** independent code/technical QC (maker never self-QCs counts/import/budgets/device); no art-QC gate — user look verdict decides art, can reopen anything.

## 1. Scope, inputs, outputs

**Use for:** (a) cast sprite-atlas production/import (§17), (b) every new/changed town 3D asset + batch import/kit assembly. Cast is never 3D. **Not for:** modelling craft (`12`), sprite-cast production route (`02`, contract `121`), texture painting (`04`), art direction/palette (`30`), level layout (`06`), shader/lighting (`24`), scene perf beyond asset budgets (`08/28/29`), publishing (owner gate).

| Stage | Input (must exist first) | Output (done =) |
|---|---|---|
| Brief | Class, budget row (§5), footprint/height, pivot, texel tier, collision, LOD plan, palette family, wear, references | Written brief + manifest stub |
| Model / UV-texture | Brief, Elyra scale reference, iso camera; texel density, palette, atlas/trim plan | Clean low-poly mesh reading at gameplay zoom; UVs at density, pixel texture, Closest in Blender |
| LOD/collision | Class decision (§6) | Collision proxy/suffix or wrapper shapes; LOD route chosen |
| Export / optimise | Preset (§7.1), naming (§3); inspect report showing a real problem | `.glb` + audit numbers; smaller/merged GLB still passing §8 |
| Import / validate / ship | Preset per class (§7.3); validator (§8), capture scene | Imported scene + committed `.import` (+ wrapper); gate table with evidence; complete manifest, placeable at 1× |

**One-asset proof before any batch** `[local 01/28]`: import → place at 1× next to Elyra capsule →
capture. Batch-importing 40 unproven assets multiplies one scale/pivot/material error by 40.

## 2. Folder layout and file ownership `[Proposal]`

Adapt to the live tree; do not reorganise production folders as a side effect of an asset ticket.
Project root is `game/` with `assets/`, `scenes/`, `scripts/`, `tools/` `[local]`.

```text
assets/
  characters/<name>/     sprite atlases + SpriteFrames .tres (NO .glb), wrapper .tscn
  props/<region>/        prop_<region>_<name>_<variant>.glb
  kit/<region>/          kit_<region>_<piece>_<size>.glb, MeshLibrary
  environment/<region>/  env_<region>_<name>.glb, scatter sets
  materials/             shared external materials (.tres), atlases
  textures/<region>/     tex_<region>_<surface>_<size>.png (+ .import)
scenes/                  levels, wrapper scenes with gameplay nodes
game/tools/ (asset_validator.py exists; manifest schema = proposal)    export preset, validators, manifest schema
docs/assets/             manifest.json, licence/provenance log, palette
```

- Source `.blend` + texture sources live beside/mirrored to the GLB (same basename), never only on
  scratch; if outside the Godot project, manifest records exact source path + hash `[Proposal]`.
- `.import` sidecars are committed; `.godot/` is regenerated cache, never committed or hand-edited
  `[Sourced]`.
- One GLB per prop/kit piece (town; cast = atlas packs §17). Whole house kit-assembled in-engine
  (preferred) or one merged shell at polish **only if profiling demands it**, keeping pieces as
  source `[local 03]`.
- No placeholder/greybox in a production folder presented as progress; blockouts labelled
  `blockout_`, deleted/replaced before QC `[Canon, local 30]`.
- Binary discipline: GLB/PNG reviewed by manifest diff + capture, not binary diffs. Git/LFS/locking
  in `37`; licence provenance §10.

## 3. Naming contract

Names are API (scripts, MeshLibrary, import suffixes, material overrides, tickets); renaming after
placement breaks inherited-scene overrides and material links `[Sourced]`.

### 3.1 Canonical form `[Proposal — reconciles 01/03/28]`

Lowercase `snake_case`, no spaces, no `.001` suffixes, no version in the name (version in
git/manifest): `<class>_<region-or-owner>_<name>[_<variant>][_<size>]` — e.g. `prop_briar_well`,
`kit_briar_wall_window_2m`, `tex_char_elyra_loco_a`, `weapon_dual_dagger_l`/`weapon_dual_dagger_r` (separate combat layer, idle hidden, PB-D2), `env_briar_oak_large`,
`tex_briar_stone_wall_256`, `mat_briar_stone_wall`.

- Classes: `char_ enemy_ npc_ prop_ kit_ env_ weapon_ tex_ mat_`. `01` examples already fit; `03`
  examples (`mod_wall_window_2m`, `house_briarford_a_shell`) migrate to `kit_briar_…` /
  `prop_briar_house_a_shell` on next touch, not mass rename `[Proposal]`.
- Materials: pick **one** case convention before mass production (`28` proposes `MAT_Stone_Wall`);
  this file proposes lowercase `mat_<family>_<use>`, Blender material name identical to Godot
  external material basename (override matching is by name). Record the winner here + manifest;
  mixed case = validator FAIL `[Proposal, verify in Blazium]`.
- GLB node names: same convention (`prop_briar_well_roof`); collision suffix goes last
  (`well_collision-convcolonly`, not `prop_briar_well_col-convcolonly`). Write exactly `-col`,
  `-convcol`, `-colonly`, `-convcolonly`, `-noimp`, `-navmesh`, `-occ`, `-occonly`; never rely on
  case/separator tolerance `[Sourced, local 28]`.
- Sprite animations `<action>_<dir>` (`walk_se`), per-frame durations in manifest (§17.6–17.7); town
  GLB clips (doors/gates only) `<Clip>_loop` sets loop `[Sourced]`. **No bones/T-pose/retarget for
  cast.**
- Validator regex `[Proposal]`:
  `^(char|enemy|npc|prop|kit|env|weapon|tex|mat)_[a-z0-9]+(_[a-z0-9]+)*$` (extension excluded) +
  suffix whitelist for nodes.

### 3.2 Pivot, scale, facing contract `[local 01/03/12/28]`

- **1 unit = 1 metre**; root scale 1.0, Apply Root Scale on import; no per-asset scene scale fudges
  — fix in Blender.
- Town props face Blender **−Y** → Godot **+Z**; cast facing = sprite direction token (§17.2). Godot
  right-handed, Y-up, camera forward −Z `[Sourced]`.
- Pivots: props/buildings ground-contact centre of footprint; kit wall/floor at the kit contract's
  grid snap point (one rule per kit, in kit README); doors/gates hinge; corner pieces inner corner
  at ground; cast sprite feet centre in cell (§17.4); Dual daggers own centres (combat layer). **No pivot
  contract = no import.**
- Kit grid `[local 01/03, proposal]`: 2 m module, 1 m / 0.5 m sub-snaps, storey 3 m, door clear
  width ≥1.2 m. Change only by recorded decision (rescaling breaks collision/navmesh/lightmaps
  together).
- Elyra reference capsule ~0.35 m radius, ~1.7 m height `[local 01, proposal]`: test every
  doorway/stair/bridge/hero prop against it, not by eye.

## 4. Blender stage: model → UV → texture → material

Craft detail: `12` (modelling/UV/bake), `03` (props/kit), `02` (characters), `04` (pixel textures),
`30` (palette/material families). This section is the contract those stages must satisfy.

### 4.1 Scene setup (once per file/kit) `[local 03/12]`

- [ ] Metric units, Unit Scale 1.0; grid snap = kit grid. Non-exported `REF` collection: 1 m cube,
  Elyra capsule, well/stairs references.
- [ ] Saved iso preview camera at locked angle/zoom (pitch −35.264°, yaw 45°, ortho ~9 m — 50 §2;
  never mix per area).
- [ ] Collections: `EXPORT` (ships), `REF`/`HIGH`/sculpt/cutters (never). Export Selected Objects /
  EXPORT only.

### 4.2 Mesh cleanliness (validator-checkable)

- [ ] Transforms applied (scale 1, rotation 0); unapplied scale breaks collision/texel density
  `[Sourced]`.
- [ ] Quads where practical, tris where they save geometry; **0 n-gons** in export copy; triangulate
  deliberately (modifier + Apply Modifiers) so Godot does not re-triangulate differently `[local
  01/12]`.
- [ ] Merge by Distance; 0 loose/duplicate verts; normals outward; non-manifold = 0 for closed props
  (cloth exception documented); hidden/internal faces deleted.
- [ ] Silhouette first; flat detail in texture. Cylinder sides 8 small / 12 standard / 16 hero-only;
  bevel 1 segment, ~1–2 cm, hero edges only `[local 03, proposal]`.
- [ ] Flat shading, or smooth-by-angle (~30°) + weighted normals where a curve must shade round;
  sharp edge = UV seam.

### 4.3 UV and texel density

Texel density (px/m) **is** the pixel style: same-size texels + limited palette + Nearest `[local
04]`; drift makes neighbouring props look like different games.

- Town density lock: **128 px/m** (256 px covers 2 m). Capture proof at gameplay zoom day+night on
  phone NOT RUN (owner 41, §11 G4/G7); not re-opened per asset; hero props get silhouette/value
  contrast, **not** higher density. Cast density = 256×384 cell (§17); line-up capture (Elyra beside
  well/house) is the cohesion proof (04 EF gates, NOT RUN).
- [ ] Seams on hard edges/hidden sides/real joins, never across most-viewed face; checker squares
  square, same size, no streaks.
- [ ] Average island scale, then scale all islands to locked density; validator tolerance ±10% per
  asset `[local 12, proposal]`, exceptions documented.
- [ ] Padding + dilation ≥4 px at 256 px atlas `[local 03/04, proposal]` (mips blend 2^k blocks;
  tight islands bleed). Dilate edge colours into margin.
- [ ] Stack/mirror identical parts; mirrored text reads backwards — signs get unique UVs.
- [ ] Trim-sheet faces map to horizontal strips tiling along U, scaled by world length. **Tiling
  textures never inside a shared atlas cell** (repeat repeats whole atlas) `[local 03]`.
- [ ] UVs 0–1 except deliberate tiling; one UV set unless lightmap baking adopted (then plan
  non-overlapping UV2 from start; Godot can generate UV2 on import `[Sourced]`, retrofitting is
  rework).

### 4.4 Pixel texture and material contract

- [ ] Palette first: ~32-colour Briarford palette, ramps 3–5 hue-shifted steps, reserved accents
  first (dark `#14101C` banner + small red cross, chosen heraldry; white crystal = Elyra/sanctuary only; saturated
  purple = corruption/Elyra scarf only; blue/navy allowed, Elyra's spine core (back) is blue; no chest core (PB-D4); corruption never in Briarford plaza) `[Canon, local 04/30]`.
- [ ] POT sizes 64/128/256/512 (rectangular POT fine for trim): hero prop 256² or atlas equivalent;
  clutter cell 64–128 px; kit trim/atlas 256²; tiling wall/ground 256² (2 m at 128 px/m) `[local 04,
  proposal]`.
- [ ] PNG only, never JPEG. Crisp chain: Blender **Closest** → PNG → Godot **Nearest /
  Nearest-with-mipmaps** (one standard, §7.3); one Linear step blurs `[local 04]`.
- [ ] Principled BSDF + image textures only; procedural nodes don't export — bake first `[Sourced]`.
  Roughness ~0.8–1.0 stone/wood/cloth, metallic 0 except true metal/crystal; families per `30` §5,
  shared master materials, no per-asset copies.
- [ ] **Backface culling ON** unless double-sided whitelisted (foliage cards, cloak, hair cards);
  Blender default off → `doubleSided: true` cost everywhere `[Sourced]`.
- [ ] No normal/roughness/ORM maps by default (fight texel read, bloat GLB); add only with recorded
  reason + before/after capture `[local 03/04]`. Emissive only reserved signals (crystal,
  corruption, lamp/window, telegraph).
- [ ] Vertex colours optional (tint/dirt/fake AO, `COLOR_0`), subtle under day/night. No baked
  directional light/shadow in albedo `[local 04/30]`.
- [ ] Remove unused/disconnected texture nodes (can still embed) `[local 03]`. Alpha deliberate:
  opaque default; alpha-scissor/hash over blend on mobile `[local 28]`.

## 5. Budgets (mobile-only Android)

Eclipsia columns are starting proposals to validate on device, then tighten — never quote as
measured. Frame maths `[Sourced]`: 60 FPS = 16.67 ms, 120 FPS = 8.33 ms; design to ~70–80%
sustained, not 100% burst (thermals) `[local 28]`. POCO X6 Pro is the current test target, **not**
the minimum spec `[canon/local 08]`.

### 5.1 Per-asset budgets `[Proposal, reconciling 02/03/28]`

| Class | Tris LOD0 | Materials / surfaces | Texture | Notes |
|---|---:|---:|---|---|
| Small clutter (mug, bucket, sack) | 50–300 | 1 shared atlas | atlas cell | Merge/instance repeats; visibility range, no LOD |
| Standard prop (barrel, lamp, fence run) | 300–1,000 | 1 | atlas/trim | Fence = one segment, instanced |
| Hero/interactable prop (well, shrine, gate) | 800–2,000 | 1–2 max | 256² unique or atlas | Well is the reference piece |
| Stairs module (one flight) | 200–600 | 1 | trim/atlas | Ramp collision, never per-step |
| Modular wall/floor/roof piece | 100–500 | 1 shared | trim sheet | Whole kit = 1 material if possible |
| House shell (kit-assembled total) | 1,500–4,000 | 1–2 | trim + atlas | Exterior only unless interior is gameplay |
| Background filler / distant roof | 100–500 | 1 | atlas | Visibility range does the rest |
| Vegetation (card-based) | ≤1,000 | 1 | atlas | Alpha-scissor; chunked MultiMesh |
| Dual daggers | 0 tris (2D sprites) | 1 shared atlas/material | weapon layer pack (123) | 2 dagger draws + 1 trail; idle hidden/0 crystals; never merged/baked. Paused 12-shard route would be 12 draws (70, spec-ready only) |
| NPC / enemy / boss / Elyra | 0 tris (256×384 sprites; small enemy 192×288, boss 384×512 / huge 512×640 per 121 §8) | 1 atlas pack per residency class | §17.3–17.5 | Frame economy §17.2; no GLB/rig |

Sourced calibration: mobile guides put small props at 100–300 tris (mid-range) to 300–2,000
(general), hero props 500–2,000, visible scene 100k–250k tris, LOD1 ≈40–50%, LOD2 ≈15–25% `[Sourced
§14.6]`. Iso camera + pixel textures argue for the low end; exceeding a row needs a written reason
in the brief, not silent drift.

### 5.2 Scene budgets (worst-case view: Briarford plaza benchmark-fiction combat load) — pointer only

**Plaza label:** the plaza has no combat in gameplay (no-combat safe node, 07/17); "plaza combat" in this file always means a labelled perf-benchmark capture with capture-spawned enemies, never a gameplay encounter. The gameplay worst case is a real combat pocket (ford/orchard/east edge, 07).

Scene/perf numbers live in **BOUNDARIES.md "Single-source provisional
numbers"** (the only scene budget to quote; draw calls PB-D15) — no
second table here. This file owns per-asset budgets (§5.1) and cast
draw allocation (§17.8); render-scale presets are 52 §9.1. Quote the
BOUNDARIES row, never a copy.

- Count UI draw calls (busy HUD can eat 30–60) `[local 28]`. Automatic instancing of identical
  `MeshInstance3D` is Forward+-only — under locked **gl_compatibility** do not assume batching; use
  shared materials, merged static geometry, MultiMesh deliberately `[Sourced, local 08]`.
- File size ≠ FPS: a 900 KB GLB with 276 meshes can cost more than 1.4 MB with 6. Optimise
  node/surface count first.

### 5.3 Where the tris go inside one asset `[Proposal]`

A budget is an allocation, not a total to fill. Spend in order; cut bottom-up: **1 silhouette
curvature** (outline the iso camera sees; segment table `12`), **2 deformation** (joint/cloak/scarf
loops, `02`/`12`), **3 layer separation** (real offset surfaces stop flat reads), **4 hard-edge
highlights** (1–2 segment bevels, hero edges only), **5 interior detail** (texture first; geometry
only if it changes silhouette/light at gameplay size).

Screen-size test `[Proposal]`: at ortho ~9 m on a 1080 px-high render, 1 m ≈ 120 px vertical (1080÷9; ≈80 px at Medium render scale 0.67), Elyra's 1.7 m capsule ≈ 204 px native (≈137 px at 0.67). Tri screen area < ~4 px² or feature < ~2 px = texture territory; sub-pixel tris also
waste fragment lanes (2×2 quad shading), so dense AI/external meshes hurt twice `[Sourced §14.9]`.
Judge at gameplay camera, never beauty zoom. Calibration (candidate): our well 596 tris reads
correctly; a free 19.7k-tri well is ~33× that for close-up detail the iso camera cannot show —
external detail is salvage/reference, not a swap reason.

### 5.4 Counting honestly (tris ≠ verts ≠ primitives ≠ draw calls)

- **Tris**: triangulated, modifier-applied, evaluated mesh (1 quad = 2 tris; Subsurf L2 = ×16 faces)
  — never base-mesh quads.
- **GPU verts** > Blender verts (splits at UV seams/sharp edges/flat shading/material borders,
  `12`); measure on exported GLB.
- **Primitives/frame** = tris redrawn by shadow + prepass, typically 2–3× visible (§5.2); budget
  against this on device.
- **Draw calls** = surfaces × instances not merged/instanced; usually binding before tris. A 19k-tri
  1-mesh prop can draw cheaper than a 2k-tri 60-mesh kit — and still be wrong on
  vertex/overdraw/style.
- Record all four in manifest for hero assets; tris alone is not a performance claim. Device proof
  arbitrates (`08`).

### 5.5 External / AI / free-model triage (wireframe first)

Licence first (§10), then read the wireframe, not the render. Reject/salvage-only if: fused shell
where separable parts needed, triangulated soup with no joint loops on a deforming character,
density clumps beside bare patches, slivers/zero-area tris, non-manifold edges, interior/hidden
geometry, >3× class budget with close-up-only detail.

Route `[Sourced §14.9]`: **static prop, healthy, too dense** → Decimate Collapse in steps
(0.5→0.2→0.1), Delimit UV, protect silhouette tips, check each step (Planar for coplanar
hard-surface). **Deforming character/face/joints** → retopology (manual or quad remesh + hand-fix
joints); decimation creates no deformation loops; bake detail to texture. **Fused sculpt/scan** →
voxel remesh only as intermediate (wipes UVs; re-UV + bake); never ship raw. Merge-by-distance
before any reduction; re-check non-manifold/slivers after.

### 5.6 Wireframe review pass (one sitting, six signs)

Every hero/external asset; static props signs 1/4/6, deforming characters all six `[Sourced §14.9,
adapted]`: **1 flow follows form** (edges along folds/limbs/ridges); **2 loops ring the bends**
(joints, mouth/eyes, cloak/skirt, `02` minimums); **3 poles off bend/silhouette** (flat/hidden
only); **4 density even for the role** (no clumps beside bare patches); **5 seams agree with
structure** (hidden in turns/trim); **6 budget matches role** (§5.1; over-budget needs written
reason + device proof).

Evidence: wireframe screenshot at gameplay distance + tri/vert/surface counts + acceptance poses for
deforming meshes. Pretty render + bad wireframe = candidate, never final. Gates (all NOT RUN):
**TB1** screen-size tri audit, Briarford plaza worst view (primitives + draw calls on device);
**TB2** six-sign pass for well + one external salvage (cast is 2D sprites — no Elyra wireframe gate); **TB3** decimate-vs-retopo A/B on one
external prop (silhouette, counts, time).

### 5.7 Polygon distribution — where density lives `[Proposal]`

Density follows **screen area × curvature × deformation × focal importance × time visible ÷ copies
on screen** `[Sourced §14.10]`; uniform subdivision (blanket Subsurf) is the classic failure — add
targeted loops/clumps/folds. Gradients: adjacent zones step edge length ≤~2× per ring, transition
rings, poles flat/hidden (§5.6); a clump beside a bare patch is a defect even inside budget.

Cast allocation is **frame/atlas allocation**, not tris (§17.2–17.3; gloved-hands/damage variants are
sprite sets within that economy). Prop/building: silhouette rim/curves/roof 35–50%,
openings/functional/interact 20–30%, layer thickness/rims/contact geometry 10–15%, flat
walls/interior 10–20% (texture first), hidden/bottom/covered 0–2% (delete). Scene (worst view,
§5.2): environment/terrain 45–55%, sprite actors (draws/overdraw §17.8, not tris), interactive props
10–15%, VFX meshes ~5%, ~10% unallocated reserve. Copies multiply: 1k prop ×20 visible = hero cost —
instance/merge/LOD or cut share.

LOD redistribution: cut interior/flat first, then secondary folds, preserve silhouette last; LOD1
≈40–50%, LOD2 ≈15–25% of LOD0 `[Sourced §14.6]`; never a dense cluster in a low LOD. Audit per
hero/external asset: per-part tri table with % share, wireframe heat view at gameplay distance,
gradient/pole check, acceptance poses; zone >1.5× share needs written reason, identity zone under
share fixed before adding detail elsewhere. Gates (NOT RUN): **PD1** Elyra frame-economy audit vs
§17.2; **PD2** plaza scene-share audit on device; **PD3** LOD redistribution check on one building + one hero prop (cast has no mesh LOD, §17).

## 6. LOD and collision decisions

Decide both in the brief; "add later" = not done.

### 6.1 LOD route by class `[Sourced + proposal]`

Godot auto-generates mesh LODs on import for glTF (meshoptimizer, screen-coverage, default threshold
1 px, per-node `lod_bias`) `[Sourced]`. Hand-made `_LOD1` meshes in a GLB are **not** LODs — extra
stacked nodes; artist LODs use visibility ranges (HLOD) `[Sourced]`.

| Class | Route |
|---|---|
| Clutter / small props | No LOD meshes; `visibility_range` hide beyond gameplay distance, hard switch (fade off) on mobile |
| Standard/hero props, kit, houses | Import Generate LODs ON; verify no silhouette break/pop at gameplay zoom (iso distance is fairly constant — popping means threshold wrong, not model wrong) |
| Cast (sprites) | No mesh LOD; atlas pack residency + visibility ranges (§17.8); mip/filter per §17.5 |
| Repeated scatter (trees/rocks/fence/crystals) | Chunked MultiMesh per area/LOD band + tight AABB; MultiMesh draws all instances at one LOD and culls as a whole, so chunk spatially `[Sourced, local 28]` |
| Distant clusters / HLOD | Near detailed → far merged proxy → culled, visibility begin/end + margins, fade Disabled (alpha fade forces transparent cost) `[local 28]` |
| GridMap kit | Materials in mesh slots (node materials ignored); cell size + lightmap settings set **before** MeshLibrary conversion `[Sourced, local 01]` |

Tuning: project `mesh_lod_threshold` (higher = lower detail sooner; 0 = off), per-node `lod_bias`
(>1 keeps detail longer) `[Sourced]`; record non-defaults in manifest.

### 6.2 Collision route by class

Prefer simple authored shapes (box/capsule/cylinder/convex/ramp) over trimesh for anything touched
repeatedly (accurate but slow/snag-prone) `[Sourced, local 01]`.

| Need | Route |
|---|---|
| No blocking (small clutter, dressing) | No collision. Cheapest correct answer |
| Static prop that blocks (well, stall, crate) | Low-poly proxy mesh named `…-convcolonly` (convex, invisible) or wrapper `StaticBody3D` + primitive shapes |
| Level geometry (walls/floors/terrain chunk) | `-colonly` trimesh proxy of walkable/blocking surfaces only, or `-col` if mesh itself is the level geometry |
| Stairs | Smooth ramp box collider, never per-step; test climb with Elyra capsule + `floor_snap_length` |
| Door/gate/animated | Wrapper scene shapes on the moving part; hinge pivot |
| Cast actor | Capsule in wrapper `CharacterBody3D` (60); sprite has no collision |
| Interactable/trigger | `Area3D` in wrapper, layer/mask from the written layer table (`01` §6) |
| Navmesh / occluder helpers | `-navmesh`, `-occ`/`-occonly` only where profiled useful; occlusion culling pays mainly in dense town/interiors, per-area toggle `[local 28]` |
| Dynamic/rigid props | `-rigid` (convex) only if physics gameplay needs it; dynamic trimesh is banned |

Suffix mechanics `[Sourced]`: suffix on Blender **object/node name**, stripped by importer (name
proxies distinctly, e.g. `well_collision-convcolonly`); `-colonly` with empties doesn't work for
glTF — low-poly meshes; Import dock suffix toggles stay ON or hints silently stop (validator §8).
Invisible blockers only where visuals imply blocking.

## 7. Export → optimise → import

### 7.1 Blender export preset (scripted, versioned — artists don't hand-tweak) `[local 28]`

```text
Format: glTF Binary (.glb)        +Y Up: ON
Apply Modifiers: ON               Materials: Export
Compression (Draco): OFF          Selected Objects: ON (EXPORT only)
UVs + Normals: ON                 Tangents: only if normal maps used
Vertex Colors: ON if authored     Custom Properties: only if manifest needs extras
Cast: no GLB export — sprite atlas route §17.
Cameras/lights: OFF unless the asset is a light rig by design
```

Does not survive glTF — bake/convert first: procedural textures/node graphs, Geometry Nodes,
curves/text/metaballs as-is, physics, drivers/constraints as-is, layered materials `[local 12]`.
Remember Export Settings in the `.blend` `[Sourced]`.

### 7.2 Optimisation tools: allowed / banned (the gltfpack limits)

INSTALLED locally (BOUNDARIES Tool Status): gltfpack 1.3 and glTF Transform CLI 4.5.1 in
`~/workspace/tools/bin/` (export PATH first or full path). Web-first defaults produce files Godot
refuses; rules below override generic "optimize" advice.

**Banned for engine-bound GLBs** (until a Blazium 0.9.149 smoke test proves otherwise, recorded
here):

| Banned | Why |
|---|---|
| Blender Draco compression ON | `KHR_draco_mesh_compression` refused `[Sourced]` |
| gltfpack `-c` / `-cc` / `-cz` / `-cf` | `EXT_`/`KHR_meshopt_compression` refused `[Sourced]` |
| gltfpack default quantization; glTF Transform `quantize`, `optimize --compress quantize/draco/meshopt` | Required `KHR_mesh_quantization` refused `[Sourced §14.3]` — this corrects `22`'s "quantize-only is safest fallback" |
| gltfpack `-tc`/`-tu` (KTX2/Basis), `-tw` (WebP); glTF Transform `etc1s/uastc/webp/avif` | KTX2/Basis import is claimed `[local 22]` but unproven in Blazium + palette-shift risk for pixel art; WebP/AVIF texture extensions unproven. Status `NOT RUN`, not assumed |
| gltfpack `-mi` / glTF Transform `instance` (GPU instancing extension) | Unproven in Blazium; use Godot MultiMesh instead |
| `gltf-transform optimize` with defaults | Default `--compress meshopt` + join/flatten/simplify chain destroys names/suffixes silently |

**Allowed, with proof** (inspect before/after, re-validate, one- asset import test):

```bash
# Inspect first — always. Meshes, materials, textures, extensions.
~/workspace/tools/bin/gltf-transform inspect asset.glb
~/workspace/tools/bin/gltf-transform validate asset.glb

# Safe cleanup passes (no compression extensions):
~/workspace/tools/bin/gltf-transform dedup  in.glb out.glb
~/workspace/tools/bin/gltf-transform prune  in.glb out.glb
~/workspace/tools/bin/gltf-transform weld   in.glb out.glb
~/workspace/tools/bin/gltf-transform join   in.glb out.glb   # static only; see warnings
~/workspace/tools/bin/gltf-transform resize in.glb out.glb --width 256 --height 256

# gltfpack ONLY in no-quantization, no-compression mode:
~/workspace/tools/bin/gltfpack -i in.glb -o out.glb -noq -kn -km -r report.json
# LOD copy simplification (never the only LOD0):
~/workspace/tools/bin/gltfpack -i in.glb -o lod1.glb -noq -kn -km -si 0.5 -slb
```

Warnings that bite:

- `-noq` "produces much larger glTF files with no extensions" `[local: gltfpack -h]` — the point;
  size win from merging/pruning/cache optimisation. Godot compresses meshes on import `[Sourced]`.
- Merging/joining/flattening **destroys** collision suffix nodes, named sockets/parts, per-part fade
  splits, town animation targets. Static props/kit: merge by material. Rigged/animated town props:
  never join/flatten; keep `-kn -km`, preserve animation, test import + anim `[local 22]`.
- Simplify (`-si`, `simplify --ratio`) only LOD copies / proven over-budget statics; lock borders
  (`-slb`) on kit pieces; always capture-compare.
- Texture resize must respect texel density; prefer fixing size at paint/export (`04`).
- After any optimiser pass: extensions audit (§8) + validator + headless import + capture.
  Un-reimported optimiser output = `NOT RUN`, however small.

### 7.3 Godot/Blazium import presets per class `[Proposal]`

Set in Import dock / Advanced Import Settings; stored in committed `.import`. Prefer fixing source
over post-import config `[Sourced]`; use versioned `EditorScenePostImport` script in `game/tools/`
for repeatable enforcement (shared materials, Nearest, visibility ranges), not hand-clicking 40
assets `[Sourced]`.

| Setting | Prop/kit | House/architecture | Character/enemy | Scatter/vegetation |
|---|---|---|---|---|
| Root type/name | Node3D / asset name | Node3D | Node3D (wrapper adds body) | Node3D |
| Apply Root Scale | ON (root 1,1,1) | ON | ON | ON |
| Generate LODs | ON (hero/standard town), OFF clutter | ON | n/a cast sprites | ON per chunk mesh |
| Create Shadow Meshes | Where useful | ON | ON | OFF small/far |
| Light Baking | Static Lightmaps if baked GI adopted | Static Lightmaps | OFF (dynamic) | OFF |
| Ensure Tangents | Only if normal maps | Only if normal maps | Only if normal maps | OFF |
| Materials | External shared (`mat_…`), Extract once | External shared | External shared | External shared |
| Embedded textures | Extract (shared atlas) over embedded copies | Extract | Extract | Extract |
| Name/node-type suffixes | ON | ON | ON | ON |
| Animation | — | — | n/a cast sprites (§17 SpriteFrames; town animated props only: FPS 30, loop flags) | — |
| Wrapper scene | If script/light/interaction | If occlusion fade/interior | Always (body, capsule, sockets) | MultiMesh scene per chunk |

Texture import (extracted PNGs) `[Sourced + local 04/08]`:

- Project: `rendering/textures/vram_compression/import_etc2_astc=true`, `import_s3tc_bptc=false`
  (mobile-only). **Reimport after enabling** — setting alone ships uncompressed; the commonest false
  "compression enabled" claim `[local 08]`.
- Mipmaps ON for **3D town** textures only (+~33% memory `[Sourced]`), POT, repeat only tiling,
  clamp atlas/unique. **No blanket mips:** cast/hero atlases, UI/icons, portraits OFF (§17.5;
  `game/tools/asset_validator.py` cast lossless, `mipmaps/generate=false`).
- Compression (BOUNDARIES texture row + 57 validator): **Lossless for hero/cast atlases, small pixel
  atlases, UI/icons, portraits**; VRAM Compressed ASTC only large tiling environment/ground/wall
  town textures. Never blanket VRAM/ASTC on pixel/hero atlases; Detect-3D auto-switch must not
  override lossless cast decision `[Sourced]`.
- Material filter: **Nearest-with-mipmaps** proposal vs plain Nearest, decided once by moving-camera
  phone capture, then one standard `[local 04, verify]`. 3D materials don't inherit canvas default —
  set per material/post-import, validator-check.

### 7.4 Wrapper / inherited scenes

Imported GLB is read-only; customise via: fix in Blender → import options/suffixes → inherited scene
(overrides on renamed/deleted nodes lost) → post-import script `[Sourced]`. Gameplay nodes (extra
collision, scripts, lights, shard sockets, occlusion triggers, Area3D) live in wrapper, never
imported scene. GridMap/MeshLibrary: material in mesh slot, ≤1 StaticBody3D, ≤1 NavigationRegion3D
per item `[Sourced, local 01]`.

## 8. Automated validation

Three layers, cheapest first; each check ID + severity (`FAIL` blocks level entry; `WARN` needs
recorded waiver) + evidence. Validator is a proof claim: independent rerun required (§11).

### 8.1 Layer A — Blender source audit (headless `bpy`) `[local 12]`

Run on `.blend` before export; deterministic. Headless pattern in `12` (`--background`,
`--factory-startup`, `bpy.data` over `bpy.ops`, `--python-exit-code`).

| ID | Check | Severity |
|---|---|---|
| A01 | Object/node names match §3 regex; no `.001`; suffix whitelist | FAIL |
| A02 | Scale (1,1,1), rotation 0 on export objects; dimensions vs brief ±1 mm `[Proposal]` | FAIL |
| A03 | Pivot at contracted location ±1 mm `[Proposal]` | FAIL |
| A04 | Triangulated, modifier-applied tris ≤ class budget; actual recorded | FAIL |
| A05 | Materials ≤ budget; names `mat_…`; backface culling set or whitelisted | FAIL |
| A06 | 0 n-gons, 0 loose verts/edges, duplicate verts 0 @0.0001 m, non-manifold 0 (or documented cloth exception), normals outward | FAIL |
| A07 | UV present on every render mesh; in 0–1 or tiling-flagged; texel density ±10% of lock/candidate | FAIL |
| A08 | Texture images: PNG, POT, size per brief, Closest interpolation, palette colour count within ramp discipline | FAIL/WARN |
| A09 | No procedural-only material inputs; no disconnected image nodes; no stray maps | FAIL |
| A10 | Cast packs: §17.9 CA4 pack audit (margin/utilization/mirror/naming/import preset) | FAIL |
| A11 | Collision proxy present iff brief requires; proxy tris « render tris | FAIL |
| A12 | REF/HIGH/cutter collections excluded from EXPORT selection | FAIL |

### 8.2 Layer B — GLB file audit (no engine)

Tools: `~/workspace/tools/bin/gltf-transform inspect/validate` (Khronos validator; nonzero exit on
errors `[Sourced]`) + own GLB JSON-chunk script for Eclipsia rules. Khronos glTF-Validator CLI
optional cross-check (not installed; install on ticket per `22`) `[local 22]`.

| ID | Check | Severity |
|---|---|---|
| B01 | Spec validation: `numErrors = 0`; warnings reviewed (e.g. non-normalized weights escalated) | FAIL |
| B02 | `extensionsRequired` ∩ {Draco, EXT/KHR meshopt, KHR_mesh_quantization, KHR_texture_basisu, EXT_texture_webp/avif} = ∅ | FAIL |
| B03 | Node/mesh/material/texture/animation counts vs brief; surfaces per mesh recorded (draw-call proxy) | FAIL |
| B04 | Total tris (sum primitives) ≤ budget; per-mesh AABB vs brief dimensions; root transform identity/scale 1 | FAIL |
| B05 | Embedded images: count, format PNG, POT, max size per class; no duplicate embedded atlas copies | FAIL/WARN |
| B06 | Material flags: `doubleSided` only whitelisted; alphaMode deliberate; emissive only reserved | FAIL |
| B07 | Suffix nodes present as authored (`-colonly` etc.); no `_LOD<n>` stacked meshes unless HLOD-by-visibility design | FAIL |
| B08 | File size recorded; size jump >25% vs previous manifest entry flagged `[Proposal]` | WARN |
| B09 | Re-import into Blender (round-trip): dims/pivot/facing within tolerance, counts match report | WARN (FAIL for hero/character) |

Known-bad fixtures: 3 tiny GLBs (Draco, quantized, over-budget) must FAIL; a validator that never
failed is unproven `[Proposal, §14.5]`.

### 8.3 Layer C — Headless Blazium import + scene walk

Extends `game/tools/run_blazium.sh` + `game/tools/asset_validator.py --self-test` (verify.sh does
not exist) gate in `40`. Headless import PASS ≠ rendered proof `[local role 11]`.

```bash
# Import everything; unexpected ERROR/WARNING lines fail (allowlist reviewed)
timeout 300 ~/workspace/tools/blazium/blazium --headless --path . --import 2>&1 | tee build/logs/import.log
# Then a SceneTree script loads each manifest asset and asserts:
#  - scene loads, root name/type as contracted, scale 1,1,1
#  - MeshInstance3D count, surface count, material names = shared mat_*
#  - material texture_filter = locked Nearest standard; cull mode correct
#  - collision bodies/shapes exist iff brief requires; layers from table
#  - AABB size vs brief; front direction (+Z) probe for town props
#  - town clips present if any; cast SpriteFrames anims = manifest
#  - .import sidecar exists and matches class preset keys
# Exit nonzero on any FAIL; print counts (assets checked ≥ manifest floor)
```

| ID | Check | Severity |
|---|---|---|
| C01 | Headless import clean; log grep vs allowlist; asset count ≥ floor | FAIL |
| C02 | Imported structure matches contract (nodes, surfaces, materials, collision) | FAIL |
| C03 | Scale/pivot/facing in-engine; placed at y=0 sits on ground, no sink/float | FAIL |
| C04 | `.import` preset keys match class table (§7.3); suffix toggles ON | FAIL |
| C05 | Wrapper/inherited scene loads; script/socket/Area references resolve | FAIL |
| C06 | Capture scene renders (real renderer): day, night, gameplay zoom, phone aspect, beside Elyra + well/stairs | FAIL for visual claims |
| C07 | Worst-view scene budget counters (draw calls/primitives/VRAM) within §5.2 in test scene | WARN until device proof |

### 8.4 What automation cannot decide (judged gates)

Silhouette readability, palette/value separation (greyscale + 25%-shrink, `30`), texel-size match
beside references, shading smears, collision feel (walked, stairs climbed), animation deformation,
night readability, repetition/kit look — captures + eyes. Automation never answers "does this look
like Eclipsia": Neonyne's verdict on work that passed maker checks `[local 30]`. (Gate
ownership/status: header + §11; not restated per section.)

## 9. Worked examples

### 9.1 Well (hero prop, reference piece) `[local 03/22]`
Brief `prop_briar_well`: hero, 800–2,000 tris, 1–2 materials, 256² unique/atlas, 128 px/m, footprint ~1.6 m, pivot base centre, convex collision proxy, import LODs ON. Recipe: 12-sided stone ring (delete unseen bottom), two posts, 8-sided crank, pitched roof two slabs+ridge, rope cylinder, tapered 8-sided bucket; stone courses texture + protruding rim stones; interior dark disc. Well v2 lesson `[local 22]`: 1.41 MB/276 meshes/28k upload verts — draw calls, not tris, were cost; gltfpack `-kn -km` → 919 KB, quantize+512 → 879 KB were **size proofs only** (quantized engine-unsafe §7.2; neither proves import/look/FPS). Route: merge static parts by material (or `-noq -kn -km`), shared `mat_briar_stone_wood` + optional second, `well_collision-convcolonly`, re-run Layers A–C, capture beside Elyra day/night; until rerun import/look/device = `NOT RUN`.

### 9.2 House (kit-assembled) `[local 01/03, proposal numbers]`
Pieces `kit_briar_wall_plain_2m`, `…_wall_window_2m`, `…_wall_door_2m`, `…_corner_1m`, `…_roof_straight_2m`, `…_roof_gable_2m`, `…_floor_2m`, chimney/porch/trim; each 100–500 tris, 1 shared trim material, 256² trim at locked density, 2 m module/3 m storey/door ≥1.2 m, one roof pitch/wall thickness; assembled 1,500–4,000 tris, 1–2 materials. Roof + front-wall stub separate fade-ready pieces (occlusion `01` §7) — never join whole house into one mesh unless fade redesigned. Collision `-colonly`/GridMap; doorway tested with Elyra capsule; navmesh rebaked after layout change. Anti-grid: rotate/flip variants, roof height/colour within heraldry palette, functional prop clusters, focal plaza `[Canon]`. Validator: kit snap (no gaps/overlaps/manual offsets), trim-strip UV alignment, variants share footprint/pivot/UV.

### 9.3 Character (Elyra) — sprite pipeline only
Craft/identity `02/05/31`; contract §17 (256×384 packs, 8/16, layered quad, wrapper `CharacterBody3D`+capsule (60), 12 separate shard sprites §17.6, gloves/damage variants per 31 §6/6A, 2D portraits). No GLB/T-pose/rig/skin/LOD-mesh. Identity changes = owner gate; pipeline never "fixes" identity.

## 10. Manifest, provenance, versioning

Every production asset gets a manifest entry (JSON; schema proposal in `game/tools/`,
`asset_validator.py` exists); validator checks manifest ↔ files both ways (no orphan GLB, no missing
source). Licence provenance records kept labelled historical, never deleted in cleanups `[Canon
master ruling]`.

```json
{"id":"prop_briar_well","class":"hero_prop",
 "source_blend":"assets/props/briar/prop_briar_well.blend","glb":"assets/props/briar/prop_briar_well.glb","wrapper":"scenes/props/prop_briar_well.tscn",
 "dimensions_m":[1.6,2.4,1.6],"pivot":"base_center","tris_lod0":0,"materials":["mat_briar_stone_wood"],
 "textures":[{"file":"tex_briar_well_256.png","size":[256,256],"density_px_per_m":128,"filter":"nearest_mipmap","compression":"lossless"}],
 "collision":"convcolonly_proxy","lod":"import_generate","palette":"briarford_palette_v1",
 "provenance":{"origin":"original","licence":"project","source_url":null,"author":"agent","date":"2026-12-27"},
 "gates":{"A":"NOT RUN","B":"NOT RUN","C":"NOT RUN","capture":"NOT RUN","device":"NOT RUN"},"waivers":[]}
```

- CC0/free only if theme-fit, recoloured/reworked, logged with source URL + licence per asset;
  "free" ≠ CC0 `[Canon, local 03/04]`. Paid/signup assets/tools need explicit Neonyne exception.
- Record actuals hit, tool versions (Blender, gltfpack, glTF Transform, Blazium), export preset
  version, optimiser command line. Reproducibility = same source + preset → same counts.
- Status: `blockout / candidate / production`; no separate art-QC "final" gate `[Canon]`;
  `production` = maker checks + technical validation passed, placeable. Neonyne look verdict can
  demote to candidate.

## 11. QA gates PASS / FAIL / NOT RUN / BLOCKED

Owner = 41 maker; checker = independent agent for code/technical proof (maker ≠ checker), user look verdict for art (PB-D14); every gate measurable (count/threshold/capture/device rung) with evidence path, else NOT RUN + unblock. Budgets = BOUNDARIES pointer.

- **PASS** — ran on current files, evidence recorded (report/capture/counts); old PASS on old files
  = NOT RUN.
- **FAIL** — ran and breached; no level entry until fixed or coordinator-waived in writing
  (manifest; identity/publish/spend waivers are Neonyne gates).
- **NOT RUN** — not executed; first-class, never omitted/upgraded. Headless ≠ rendered ≠ device
  PASS.
- **BLOCKED** — cannot run; state blocker + owner + unblock. Not a softer FAIL or PASS.

| Gate | Content | Owner / checker |
|---|---|---|
| G0 Brief | Class, budget, pivot, density, collision/LOD, palette/wear, references | Maker writes; coordinator accepts |
| G1 Source audit | Layer A (§8.1) | Maker runs; independent rerun for production |
| G2 GLB audit | Layer B (§8.2) incl. extensions ban | Independent (proof claim) |
| G3 Import | Layer C (§8.3) headless + structure | Independent (proof claim) |
| G4 Capture/look | Gameplay camera day/night, phone aspect, line-up vs Elyra/well, greyscale/25% | Maker captures; Neonyne look verdict where identity/appeal in question |
| G5 Collision/nav walk | Walk around/into, stairs, doorway, nav route, occlusion behind/inside | Maker + independent spot-check |
| G6 Scene budget | Worst-view counters in test scene (§5.2) | Performance role; TEST/QC verifies |
| G7 Device proof | Android on POCO X6 Pro (+ weaker when available): FPS/frame time, draw calls, VRAM, thermal soak, touch | Performance prepares; Neonyne device/listening gate where applicable `[Canon]` |

Batch rule: gates per asset; batch report lists every asset's table — one green asset does not green
39 siblings.

## 12. Checklists (copy into tickets)

### 12.1 Maker — per asset
- [ ] Brief G0: budget row + pivot + density + collision/LOD decided; model clean (§4.2), silhouette beside Elyra + well at gameplay zoom
- [ ] UV checker/density/padding/dilation; palette pixel texture, Closest; shared `mat_…`, culling on/whitelisted, no stray maps, alpha deliberate
- [ ] Collision proxy/suffix or wrapper shapes; LOD route; named §3; preset export (§7.1); source + textures kept
- [ ] Optimiser only if inspect shows a problem, allowed commands only (§7.2); Layers A/B run, actuals in manifest
- [ ] Import preset + `.import` + wrapper if needed; capture day/night/phone; collision walked; gates table honest

### 12.2 Independent checker — per asset/batch
- [ ] Rerun Layer B + C clean (no `.godot/` trust); counts match manifest; extensions ban verified in file, not maker's claim
- [ ] Spot-check scale/pivot/facing/filter/collision in-engine; capture vs references (texel/value/palette)
- [ ] Waivers explicit; NOT RUN/BLOCKED in digest; known-bad fixtures still FAIL validator

### 12.3 Kit / batch intake
- [ ] One-asset proof PASS first; kit snap assembly; one trim/atlas + shared material; locked density every piece
- [ ] Variants share footprint/pivot/UV; repetition breakers; test street/plaza counters; MultiMesh/GridMap for repeats
- [ ] Manifest + provenance complete every piece; no placeholders shipped

### 12.4 Release/milestone asset audit
- [ ] Clean-room (fresh worktree, no `.godot/`) import + validator + count floors (`40`); worst-view device proof current, thermal soak recorded
- [ ] Compression actually reimported (`.import` + VRAM spot-check); no banned extensions in any shipped GLB (full-tree Layer B)
- [ ] APK/AAB + asset size deltas reported; publish still needs Neonyne go


## 13. Anti-patterns (instant review flags)

Web-optimiser defaults (Draco/meshopt/quantize/KTX2/WebP) in project (§7.2) · "quantize-only is
safe" (false; corrects `22`) · direct `.blend` pipeline (ship GLB) `[Sourced]` · editing imported
scene · node materials on MeshLibrary items (ignored) · unique material/texture per prop · density
drift / hero-density exceptions · one Linear step (or JPEG/bilinear) · tiling inside atlas / tight
islands without dilation · trimesh collision everywhere, per-step stairs, invisible walls · joining
away features (house roof fade, Dual daggers merged/baked, kit variants) · `_LOD1` meshes stacked in GLB ·
scene scale fudges (0.01×) · batch first, proof later · file-size FPS claims · compression enabled,
never reimported · shared-material mutation for fades/flashes (unique instance/shader uniform
`[local 01]`) · placeholder promoted by silence.

## 14. Sources

Own wording; sourced claims cite subsection, proposals labelled/not attributed. Playbooks: `README, 01, 02, 03, 04, 12, 22, 28, 30, 40`, roles `05, 06, 11, 12, 17`. URLs unchanged.

- **14.1 Godot import contract, suffixes, inherited scenes, post-import:** https://www.zachsimms.com/3d/export/godot/ · https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html · https://propsmith.app/guides/import-glb-godot · https://app.cinevva.com/guides/blender-to-godot-export-checklist
- **14.2 Blender glTF exporter (Principled, culling, apply modifiers):** https://docs.blender.org/manual/fr/2.80/addons/io_scene_gltf2.html · https://aztech3d.com/en/guides/blender-to-godot-gltf/
- **14.3 Banned extensions: Draco / meshopt / quantization refused by Godot:** https://www.zachsimms.com/3d/export/godot/ · https://games.geo.bg/assets/guides/godot-import-glb · https://games.geo.bg/assets/questions/godot-glb-required-extension-not-supported Counter-claim rejected: marketplace guide claiming native Godot Draco support contradicts above + `22`; do not follow.
- **14.4 gltfpack / glTF Transform behaviour and limits:** https://meshoptimizer.org/gltf/ · https://raw.githubusercontent.com/zeux/meshoptimizer/b2330430776a95a1545f03fc7bf16927f8cadc59/gltf/README.md Local: `~/workspace/tools/bin/gltfpack -h` (v1.3, `-noq`), `~/workspace/tools/bin/gltf-transform --help` (v4.5.1), workflow `22` well-v2 measurements.
- **14.5 Validation / CI gates (Khronos validator, budgets, fixtures):** https://raw.githubusercontent.com/emackey/glTF-Validator/main/README.md · https://docs.mint.gg/guides/automated-3d-asset-qa-pipelines-gltf-transform-cli-budgets-and-ci-guide · https://www.3d-geospatial.com/digital-twin-troubleshooting-and-reliability/data-validation-and-qa-gates/validating-gltf-assets-with-the-khronos-validator/
- **14.6 Mobile budgets, LOD, atlases (calibration, not targets):** https://gen3dly.com/blogs/mobile-game-asset-optimization · https://gameassetly.com/optimize-3d-assets-for-mobile-games/ · https://wandy3d.ai/blog/optimize-3d-models-for-mobile-games · https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html · https://appliedmanifold.com/mesh/lod-godot/
- **14.7 Texture import: ETC2/ASTC, mipmaps, Detect 3D:** https://docs.godotengine.org/cs/4.x/_sources/tutorials/assets_pipeline/importing_images.rst.txt · https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html
- **14.8 Naming / modular kit / manifest practice (adapted, own wording):** https://santantonio.sytes.net/davide/blender-stack/src/commit/3708cc1da42bec211e411077bb19f8eeb0ad431a/.claude/skills/blender-image-to-3d/references/delivery-and-acceptance.md · https://bitsoulhosting.com/marketplace/blog/modular-prop-kit-design-blender-game-environment-assets
- **14.9 Tris/wireframe/triage (2026-12-28 expansion):** (bitsoulhosting/bevelfish topology+tri calibration; Mint LOD/draw-call; meshy.cn six-sign wireframe, vendor pitch ignored; 3dgene.ai/voyager.so/creatuneagency decimate-vs-retopo; Godot internal rendering + appliedmanifold polycount — calibration only, §5.1 governs.)
- **14.10 Polygon distribution (2026-12-28 expansion):** https://truetech.dev/games-development/services/3d-modeling · https://raw.githubusercontent.com/scenario-labs/skills/HEAD/skills/dcc/blender/scenario-blender-retopology/SKILL.md · https://academy.aukimi.com/courses/2-rebuild-clean-topology-with-retopo · https://www.lowpoly3d.com/en/blog/low-poly-polygon-budgets-mobile-webgl-console · https://www.messypoly.com/learn/polygon-budgets-mobile-games · https://github.com/ryanjbrant/xrai/blob/HEAD/KnowledgeBase/_UNITY_3D_ART_OPTIMIZATION_MOBILE.md · https://gameassetly.com/optimize-3d-assets-for-mobile-games/ (§5.7 percentages are Eclipsia proposals from these + iso maths, not quoted standards.)

## 15. Open decisions / verifications (do not assume)

1. Nearest vs Nearest-with-mipmaps single standard (§7.3) — decider: moving-camera capture. (Town density is locked 128 px/m §4.3; capture proof NOT RUN G4/G7 — not re-opened here.)
2. Material name case `mat_…` vs `MAT_…` (§3.1) + external-material override proof in Blazium.
3. Blazium 0.9.149 smoke tests: banned-extension refusal, `-noq` gltfpack import, KTX2/Basis import, suffix handling, cast-as-GLB regression — record PASS/FAIL here before any ban/allowance changes.
4. Draw-call/primitives device proof vs BOUNDARIES table (pointer only) from Briarford plaza counters (§5.2) — reconciliation done 2026-12-28, proof NOT RUN.
5. Validator implementation: Layer A `bpy` + Layer B JSON checker + Layer C scene-walk + known-bad fixtures, wired into `game/tools/run_blazium.sh` + `game/tools/asset_validator.py --self-test` (verify.sh does not exist) (`40`). Until built, Layers A–C are checklists, automated-validation status `NOT RUN`.
6. Camera pitch −35.264°/yaw 45° (50 §2) recorded — capture gates use it; not open. Lossless-cast/ASTC-town split is locked (§7.3/§17.5), not open.


## 16. Model QC deep dive (expanded 2026-12-27)

**41 owns model validation** (defect catalogue + detection + evidence); `58` owns QC decision
system, `03/12` modelling craft, `54` texture craft, `52` rendering budgets, `43` occlusion, `60`
collision behaviour. Deepens gates G0–G7 (§11), does not restate budgets (§5). All thresholds
`[Proposal]` starting values, none measured yet; every gate `NOT RUN` until validator/harness exists
(§15.5).

### 16.1 Three kinds of model QC (reconciles no-art-QC-gate)

No art-QC gate (maker checks + Neonyne look verdict) and code makers never self-QC `[Canon]` — both
hold split three ways: **1 objective correctness** (automated: spec violations, NaN, unweighted
verts, negative scale, illegal collision, wrong pivot class — maker runs/fixes/re-runs; independent
rerun for production proof claims checks the *claim*, not art); **2 measured quality** (automated
measurement, threshold set once: degenerate/flipped %, UV stretch, texel variance, LOD silhouette
delta, foot-slide — threshold is versioned studio config via `58`); **3 look verdict**
(silhouette/proportions/bevel/shading/deformation — maker vs reference → Neonyne; no independent
art-QC person). Validator script is **code** (independent code QC; known-bad fixtures §8.2 + seeded
defects §16.10 prove it can fail). Valid file can still look wrong: Khronos reports spec
conformance, never intent `[Sourced §16.12]`.

**Severity `[Proposal, 58 adopts/amends]`:** S0 blocker (crash, invisible mesh, fall-through,
unweighted verts, NaN, wrong bounds/culling, illegal collision, broken import — fix before scene
entry); S1 major (visible/gameplay impact at gameplay camera — fix before Neonyne verdict); S2 minor
(close inspection only — fix if cheap, else recorded); Info (measurements/declared exceptions, never
blocking). Keys on **proportion + context**, not raw count (one flipped face on Elyra's face > 100
degenerates inside a closed rock). Declared intent downgrades to Info, never deletes record.

**Check the export, not only source** (triangulation, Z-up→Y-up, tangents, LODs happen after
Blender); every check states artefact: source / GLB / imported scene / capture.


### 16.2 Geometry defect catalogue (GEO)

Core set from Blender 3D Print Toolbox + Mesh Analysis (non-manifold, bad contiguous edges,
intersections, degenerates, distorted faces, thin geometry `[Sourced]`) — adopt selectively, never
"watertight or fail" (modular exception below).

| ID | Check | Detection | Severity `[Proposal]` |
|---|---|---|---|
| GEO-01 | Non-manifold edge (>2 faces) | Edge→face incidence, position-welded graph | S1; S0 on collision/LOD-source |
| GEO-02 | Bow-tie vertex (multiple face fans at one vertex) | Incident-face fan count | S1 — invisible in viewport, breaks simplification/normals |
| GEO-03 | Open boundary / hole | 1-face edges; loop count, length, hole-area % | Warn; S1 if hole area large or asset class is "closed". Intentional: foliage/cloth/hair cards, open containers, terrain skirts — class must declare `open_ok` |
| GEO-04 | Degenerate / zero-area triangle | Area < scale-aware epsilon, repeated index | Warn; S1 above ~1% or any on collision. glTF: geometry SHOULD NOT contain degenerates `[Sourced]` |
| GEO-05 | Duplicate vertices (position) | Spatial hash, weld tol 0.1–1 mm | Info; warn >10%. **Not auto-defect**: split normals/UV seams legitimately duplicate. Defect = unwelded where smooth intended → judged via shading capture |
| GEO-06 | Duplicate / coincident opposite faces | Same vertex set, winding-aware | S1 — z-fight flicker + wasted tris |
| GEO-07 | Loose geometry / debris components | No-face verts/edges; tiny disconnected shells vs model diagonal | S1 loose; warn debris. Floating parts may be intentional (crystal shards) — declare intent |
| GEO-08 | Internal faces | Enclosed shells, back-to-back pairs, ray parity | Warn; S1 if z-fight/bake/collision impact |
| GEO-09 | Self-intersection | BVH tri-tri, sampled/capped | Info→warn by class (see modular exception) |
| GEO-10 | Winding / flipped faces | Adjacent-face winding agreement; signed volume per closed shell | S1 — flipped face is invisible from outside under backface culling. Double-sided materials mask it: check geometry, not render |
| GEO-11 | N-gons in source | Face side count | Warn; S1 if concave, non-planar, or deforming |
| GEO-12 | Non-planar quads / distortion | Face flatness measure | Warn; S1 hero/deforming — diagonal choice changes shading/deformation |
| GEO-13 | Sliver triangles | Aspect ratio distribution (p95) | Info — slivers shimmer on mobile; measure distribution, not worst |
| GEO-14 | Unreferenced data | Unused verts/accessors/materials | Info — file hygiene; production target 0 unused objects |

**Epsilon discipline:** epsilons in metres scaled to asset size; report count **and** % (fixed
`1e-8` area means different things on 0.1 m prop vs 30 m building).

**Modular-kit exception (load-bearing):** assembled parts legitimately intersect (beam into wall).
**Render meshes:** intersections/internal faces = warning, fix only on visible artifact/budget
waste. **Collision/LOD-source/bake-target:** full severity (algorithms break). **Z-fighting never
intentional:** coincident same-facing surfaces deleted/offset ≥5 mm at iso distance `[Proposal]`,
verified in-engine (mobile depth precision).

**N-gons:** flat convex static n-gon harmless; concave can fan outside face; non-planar shades by
importer's diagonal; deforming stretches unevenly `[Sourced]`. Source may keep quads; n-gons only
flat/static/convex; export triangulated fixed method (Beauty) and **that mesh**
validated/LOD'd/baked (identical triangles editor/baker/engine). Auto: n-gon count by class;
post-export tris = expectation (n-gon → n−2).

### 16.3 Normals, tangents, bevel, silhouette (NRM)

| ID | Check | Type | Severity |
|---|---|---|---|
| NRM-01 | Face orientation consistent/outward per shell | Auto | S1 |
| NRM-02 | Normals present, unit length, no zero/NaN | Auto (validator) | S0 NaN/zero; S1 missing where smooth intended |
| NRM-03 | Tangents present where normal maps used; handedness w = ±1 exactly | Auto | S1 — engine-generated tangents = uncontrolled result |
| NRM-04 | Hard-edge/split-normal placement matches intent (sharp manufactured, smooth organic) | Judged + hard-edge share info | S2–S1 by visibility |
| NRM-05 | Weighted/custom normals survive export (Blender capture vs in-engine capture) | Judged + presence auto | S1 — silent loss is the classic "fine in Blender" failure |
| NRM-06 | Shading artifacts: pole pinching, terminator banding, smoothing leaking across hard edges, dark streaks | Judged, neutral-light capture | S2–S1 |
| NRM-07 | Backface policy: single-sided default; double-sided only declared (cards/cloth/interiors) | Auto material audit | Warn — doubles fragment cost, hides winding bugs |

glTF requires normalized normals/tangents; absent tangents MikkTSpace-generated, may differ from
intent `[Sourced]`. **Evidence:** hero assets get neutral-grey single-key-light in-engine capture at
gameplay iso + one 3/4 view (normal problems hide under textured beauty shots). At 128 px/m town
lock, shading finer than ~1 texel fights pixel texture/shimmers — form-level shading over micro
normal detail `[Proposal]`.

**Bevel/silhouette:** razor edges read fake `[Sourced]`. Tiers `[Proposal]`: primary 20–40 mm,
secondary 10–20 mm, micro 5–10 mm hero only (<~8 mm sub-texel/aliases); ≤3 tiers/asset; **same
family = same tiers**; no degenerate/non-manifold corners (GEO-04/13); flat-black silhouette at
gameplay angle, min/max zoom, phone resolution — unrecognisable silhouette won't be saved by detail.
No-bevel exceptions: crystal shards, blades, sharp stylised forms.

### 16.4 Scale, pivot, transforms (XFM)

| ID | Check | Severity |
|---|---|---|
| XFM-01 | Dimensions (m) match brief AABB ±1–2% `[Proposal]` | S1 — wrong scale breaks clearances |
| XFM-02 | Scale (1,1,1), rotation applied or declared, **no negative scale** anywhere (flips winding/normals) | S1; negative S0/S1 |
| XFM-03 | Pivot class declared + verified vs AABB: `ground` bottom-centre / `hinge` / `centre` / `grip` / `grid-corner` / `root` | S1 |
| XFM-04 | Forward/up correct after export; base/feet at y=0 | S1 |
| XFM-05 | Origin not absurdly offset (precision, culling bounds) | Warn |
| XFM-06 | Declared POSITION bounds = actual data (validator min/max mismatch) | S0 — wrong bounds = wrong frustum culling = vanishing meshes `[Sourced]` |

Run XFM on **exported file in engine space** (axis conversion is where sign/forward errors enter);
one harness (spawn at origin, measure AABB, screenshot) covers XFM-01/03/04/06. Unapplied scale
distorts bevel/solidify `[Sourced]` — XFM-02 blocks.

### 16.5 UV, texture, material QC (UV/TEX/MAT)

Screen maths `[Proposal]`: ortho ~9 m, 1080 px-high ≈ 120 screen px/m native (≈80 at Medium render scale 0.67, 52 §9.1); ground receding axis foreshortens ~0.577× (pitch −35.264°), anisotropy ≈1.73:1, mip ≈0.3 on
flat ground → ground shimmer/softening in pan even when walls crisp. **Capture includes slow
diagonal pan over ground**, not only statics. Nearest-with-mipmaps blends nearest 2 mips;
nearest-mip pops bands `[Sourced]` — project decision (52), tested once.

**UV checks:**
- **Overlap:** UV0 overlap/mirroring legitimate for declared symmetry/stack; UV2/lightmap overlap
  forbidden; undeclared overlap >0.1% used texels = FAIL; across materials = FAIL always. Rasterize
  UV tris at texture resolution.
- **Stretch:** per-triangle Jacobian σmax/σmin; visible median ≤1.15, p95 ≤1.5, max ≤2.0;
  **area-weighted** % above 1.5. Exceptions: poles, caps, undersides.
- **Texel density:** per-triangle px/m vs 128 town lock; visible area ±10% hero, ±20%
  props/buildings `[Proposal]`; median/p10/p90 + % outside band + **kit median** comparison
  (neighbour variance is what players see). Industry ~1024 px/m does not apply; value is
  consistency.
- **Seams:** hard edge needs UV seam or bakers blend opposing normals `[Sourced]`. Auto: hard edges
  without UV split (warn); seam colour discontinuity both sides after dilation+compression at mip 0
  and 2; seam length on iso-visible surfaces. Judged placement on iso-visible sides/front.
- **Mirrored UV + normal maps:** tangent.w flips sign, seam verts split, or w interpolates through 0
  → dark centreline `[Sourced]`; same MikkTSpace basis baker/engine; normal map OpenGL +Y. Capture
  symmetric asset, raking light, iso — inverted mirrored half = FAIL. No normal maps → disable
  ensure-tangents, flag stray TANGENT.
- **UDIM = FAIL** (glTF 2.0 has none; exporter splits tiles into images/materials, multiplying draws
  `[Sourced]`). UV outside 0–1 only declared tiling (Godot mesh compression only compresses UVs in
  0–1). Atlas utilization ≥60% props / ≥50% characters `[Proposal]`.
- **Padding/bleed:** gutter for deepest mip, **filled by dilation**; empty/black gutters bleed dark
  `[Sourced]`. Nearest: bleed from mip averaging + ASTC 4×4 straddling islands. Proposed: island
  separation ≥8 px, dilation ≥4 px/side, border ≥4 px, origins snapped 4 px multiples if ASTC;
  report padding overhead %. Auto bleed test: downsample mip 2/3, seam texels vs mip-0 edge colours.

**Texture checks:**
- **Compression trap:** VRAM Compressed + High Quality = ASTC mobile; without HQ = ETC2 (silent
  worst for pixel art) — assert the **pair** in `.import` `[Sourced]`. Measured damage: ETC2 changed
  44.2% pixels ≥16 levels, ASTC 4×4 3.9% + palette shift/alpha fringe `[Sourced]`. Rule (BOUNDARIES
  + validator): hero/cast/palette atlases **Lossless, no mips** any size; ASTC HQ only large tiling
  terrain/environment/non-palette town maps; ETC2 never cast/palette. Palette-exact: 0 changed
  pixels. ASTC: report % Δ>8/>16, max Δ, palette count, alpha flips (FAIL >0.1% cutout edge
  `[Proposal]`).
- **Mipmaps town 3D only** (assert flag); cast/hero OFF (§17.5); no blanket mips. Filter
  Nearest-with-mipmaps asserted on material (project Linear silently blurs). Shimmer = pan capture
  frame-difference.
- **Alpha:** histogram opaque/transparent/intermediate; intermediate >2% = warn unless declared
  soft-alpha; transparent RGB = dilated edge colour (`fix_alpha_border` checked); mip alpha erosion
  coverage drift >±10% by mip 2 = warn.
- **Basics:** POT, max size by class, colour space per role (albedo/emission sRGB, normal/ORM linear
  — assert import flags), duplicate textures by hash, constant channels → scalars, all-opaque RGBA
  flagged.

**Material/surface:** surfaces = draw calls (shadow/depth multiply). Prop 1 surface/material (max
2), kit piece ≤3, cast actor 1 layered quad (§17.6); duplicate materials (identical hash) across kit
= FAIL until shared; per-instance overrides on instanced kit scanned. **Variant signature** =
distinct (transparency, cull, normal, emission, vertex colour, blend shapes, shading); ≤12 worst
view `[Proposal]`, new signature flagged for 52. Draw budget BOUNDARIES only; report visible
surfaces + monitor count (ratio = shadow/prepass multiplication). Cutout = alpha scissor, never
blend (slowest, no shadows, unsortable; discard defeats tile-GPU early-Z — minimise, split blend own
surface) `[Sourced]`. Overdraw: transparent coverage ≤0.5× total, no single transparent >10% screen
unless VFX, alpha-scissor card waste warn >50% `[Proposal]`. >8 identical non-instanced in worst
view = warn; instance/MultiMesh repeats.

### 16.6 LOD, collision, rig, animation QC

**LOD:** Godot auto-LOD (meshoptimizer, screen-coverage, 1 px "perceptually lossless") "may
occasionally introduce rendering issues (especially in skinned meshes)" `[Sourced]`. Ortho iso:
screen size changes with zoom, not distance — most props LOD0 permanently at ~9 m, generation can
cost import time/size for little gain. Proposal: ON large buildings/terrain/multi-zoom; OFF small
props + sprite actors unless zoomed-out is real gameplay; QC asserts flag matches class. Failure
modes pop/oscillation/feature loss/UV swimming/shadow-LOD mismatch — **test in motion** (zoom sweep
strip). Auto: tris/level, silhouette-area + AABB delta at switch size, material/UV preservation,
HLOD margins non-zero. Collision never LODs with visuals unless designed.

**Collision (COL):** primitives > convex > compound > multi-hull > static trimesh cost; concave
trimesh static-only, tunnelling risk; separate from visual (`-colonly`/`-convcolonly`) `[Sourced]`;
sizing ~5–15% render tris. COL-01 exists iff gameplay requires (S0/S1); COL-02 shape legal for body,
no concave dynamic (S0); COL-03 collision vs visual AABB delta (S1); COL-04 openings preserved,
capsule-sweep doorway/arch, hull must not fill opening (S1); COL-05 floors/steps/ramps walkable, no
micro-snags (S1); COL-06 thickness vs fastest mover, CCD where needed (S1); COL-07 backface
declared; COL-08 count/budget; COL-09 winding outward, no degenerates (S1). Evidence: harness scene
per class (walk-around, doorway, step-up, slope, drop, dash-into-wall) + collision debug captures.
Behaviour ownership `60`; this is asset acceptance.

**Cast sprite QC (replaces rig/skin QC):** no skeleton/weights/influences/bone budgets. §17.9
CA1–CA8: frame economy, cell margin ≥8 px, mirror map, trim-margin restoration, direction tokens,
gloved-hands + robotic damage sets, Dual daggers separate combat layer (2 draws + trail, shared
atlas/material, no 1-draw claim), portrait pack separate. Town animated props keep clip
name/duration/loop checks. Shadow/memory: cast alpha-scissor casters pay shadow fragment cost
(§17.8); town ASTC bytes = blocks×16 B ×4/3 mips; cast lossless RGBA8 = W×H×4, no mip factor
(§17.5). Performance deltas vs empty scene = true cost; device arbitrates (52/08).

### 16.7 Import pitfalls + validator interpretation

**Suffixes are live ammunition:** `-col/-convcol/-colonly/-convcolonly`, `-occ/-occonly`,
`-navmesh`, `-rigid`, `-noimp` (deleted at import), material `-alpha` (slowest blend, no shadows),
`-vcol`, animation loop token `[Sourced]`. Scan every node/material/animation name; every hit
intentional + manifest-declared; suffix import flags match standard (partial opt-out:
`-noimp/-vcol/-loop` stay active). **`.import` drift diff** vs class preset (tangents, LODs, shadow
mesh, mesh compression, texture mode/HQ/mips) = FAIL — catches half of §16.5–16.6. Mesh compression
quantizes within surface AABB: close-zoom capture on large-AABB assets for wobble/blocky normals
`[Verify in Blazium]`. New material signature not in warmup/preload = FAIL; cold-cache first-entry
spike test `[Verify — 52 owns]`.

**glTF validator triage:** Error = FAIL any (non-unit normals/tangents, bounds mismatch, NaN/Inf,
non-normalised weights, missing tangent space, too-few texcoords). Warning = fix by default;
generated tangent space with normal maps effectively FAIL here; NPOT; bulk degenerates. Info → act
(unused objects, target 0). **Blind spots covered elsewhere:** scale/orientation, holes,
muddy/inverted maps, texel density, draw budget — conformance, not intent `[Sourced]`.

### 16.8 Visual / contextual QC (capture evidence)

**Two contact sheets:** (1) asset fills tile (detail), (2) true scale beside reference figure (scale
errors cannot hide); silhouette black-on-white ~64 px tile `[Sourced]`. Capture matrix per model
(same scene/lighting, labelled version/hash + camera/lighting preset or not comparable): 8 azimuths
at shipped pitch/zoom + front/side/top ortho; diagnostic silhouette/grayscale/clay/checker-UV
(first-of-family); true-scale lineup Elyra + door + 1 m grid; Briarford test-street day+night
crowded; phone frame physical size + 50% shrink; interaction states
(occluding/occluded/roof-faded/interior, LOD boundary); kit 0/90/180/270°. Turntable video only
hero/complex-back/animated; 8-still ring default.

**Permanent Briarford lineup + street-corner goldens:** Elyra, door, house, tree, well, stairs,
fence, lamp, stall true-scale; same kit as street. New/variant inserted into both pre-review:
door/head clearance? storey/roof heights? footprint/pivot snaps without nudging at 4 rotations? Kits
fail assembled, not part-by-part: build from snap/sockets only; joint leaks daylight → fix asset,
not instance; mixed pivots = top seam cause `[Sourced]`.

**Phone readability:** recognisable as black shape before detail; one dominant + 1–2 secondary
masses; silhouette parts exaggerated `[Sourced]`. Publish **minimum readable feature** (identity
detail thinner than X screen px = defect, from locked camera px/metre). Battery: look-away/look-back
naming ≤2 s, silhouette, grayscale/squint, three backgrounds, motion, worst pose, shuffled neighbour
lineup. Failure = shape fix, never texture detail.

**Occlusion walk (scripted clip + stills, 43/60):** Elyra behind/in-front/doorway both ways/inside
roof-faded/stairs under eave/two overlapping faded elements. Pass: never fully lost >0.5 s
`[Proposal]`; no fade pop/flicker (hysteresis) or boundary oscillation; faded roof reads as roof; no
transparency sorting inversion (Godot sorts by node position, not per-vertex `[Sourced]`); collision
unchanged. **Grounding:** pivot/bbox-min on ground every rotation; contact band all sides (missing
contact darkening = hovering `[Sourced]`); shadow direction = sun/neighbours; no baked shadow
fighting runtime light; slope/step/wall-base seating; night grounded; one grazing-angle capture (iso
hides float).

**Kit style consistency:** inconsistency breaks a set (texel/material/shape-language collage); rules
= checkable numbers, measured `[Sourced]`. One-page numeric Briarford style sheet: palette roles +
saturation/value bands, texel target ± tolerance on screen, filtering, bevel tiers, detail density,
proportion ratios, wear. Evidence: palette histogram, texel readout, lineup; out-of-band
auto-flagged pre-review. **Reference comparison:** same camera, gameplay pixel size, silhouette
before detail; board = approved reference + closest neighbour + one "not this" anti-reference; score
proportions/palette role/texel-edge, not pixel match; unseen/inferred sides declared + captured.

**Visual defect catalogue** (tell → capture → severity): floating (base gap → grazing/lineup → S1);
sinking/clipping (buried base → rotations/street → S1); z-fighting (flicker in motion → moving clip
→ S1); transparency sorting inversion (occlusion walk → S1); LOD pop (zoom sweep → S1 in play
range); fade oscillation (boundary hover → S1); seam gap/light leak (assembled backlit → S1);
pivot/rotation (4-rotation snap → S1); scale drift (lineup → S1); silhouette mush/twin (64 px sheet,
shuffled lineup → S1); palette/texel outlier (histogram/lineup → S2, S1 hero); edge-treatment drift
(crop+lineup → S2); baked-shadow fight (day/night → S1); weak contact shadow (grazing → S2/S1);
backside neglect (8-azimuth ring → S1); texture seam/stretch (checker/crop → S2/S1); interior reveal
(interior capture → S1); stair tread float/clip (character-on-stairs → S1); well water/rope sorting
+ black-hole interior (iso + occlusion → S2/S1); tree canopy sorting/trunk float/player hidden
(occlusion walk → S1).

### 16.9 Sampling, regression, acceptance workflow

**Sampling:** 100% manual ≠ zero-escape (~80–90% detection) `[Sourced]`. Rule `[Proposal]`:
automated 100% always; **visual 100%** for unique/hero/interactable/first-of-family/after process
change/interior-occlusion behaviour; sampling only parametric variants from proven generator
(stratified extremes + random middle, min 10 or 25% larger), acceptance **0 Major** — one Major →
batch 100% + generator fixed. Two clean batches → reduced; any escape → back to 100% family. Record
batch/sample IDs/seed.

**Regression:** golden scenes (lineup, street corner, occlusion, interior, night) deterministic
(fixed seed/time/frame/resolution, particles paused), perceptual diff + tolerance,
reference+new+diff stored `[Sourced]`. Revision: full matrix + containing scenes re-rendered;
intended vs unintended classified; **re-baselining needs checker approval + reason** (maker cannot
move baseline); re-run 4-rotation snap, occlusion walk, stairs, neighbour lineup as applicable;
previous approved captures kept until new passes.

**Acceptance (three roles):** (1) maker self-check (automated + matrix + defect self-assessment +
declared unseen sides); maker cannot mark own production/final. (2) Independent checker for
**technical proof claims** (counts/import/budgets/validator rerun/golden re-baseline/sampling draw)
from brief/style sheet/reference/captures, not maker summary first `[Sourced]`; PASS/FAIL/NOT
RUN/BLOCKED with defect codes + captures. Look/appeal maker → Neonyne (§16.1) at identity/style
milestones (assembled street), not blocking every model; rejection becomes style-sheet/brief change
propagated to kit. Anti-rubber-stamp: captures before commentary, checker cites captures inspected,
throughput cap, rotating pairs.

### 16.10 Seeded-defect calibration + evidence pack

Fault seeding calibrates detection (seeded faults unknown to checker; catch + false-alarm rates;
pass counts only once suite failed a planted fault `[Sourced]`). **Calibration set `[Proposal]`:**
mutated approved house/tree/well/stairs, one defect each — float 5 cm, shifted pivot, coplanar
z-fight, swapped render priority, removed contact shadow, texel ×2, palette outlier, shrunk door,
unfinished back, fade hysteresis removed, stair tread offset, flipped faces, unweighted verts,
filled doorway, mirrored-normal inversion. Blind-insert with clean controls on new checker/pipeline
or monthly; score catch/severity/false-positives per family; missing any S1 family twice →
matrix/checklist fixed + re-calibrated before Pass counts. Seeds outside production, namespaced +
hash-listed, post-run sweep verifies none leaked; rotate, hold some out from checklist authors.

**Evidence pack per asset `[Proposal, sized by class]`:** validator report (Khronos +
GEO/NRM/XFM/UV/COL auto rows, zero S0, S1 fix-or-declare) · grey + silhouette captures ·
matrix/contact sheets · lineup/street day+night · LOD zoom sweep where enabled · collision debug +
harness · **declaration block** (class, pivot class, dimensions, open/double-sided/floating intent,
collision type, LOD mode, clip metadata, symmetry/stack groups, exceptions — most checks are
file-vs-declaration). Stages: static file → headless import read-back → in-engine QC scene (static +
pan + zoom + monitor deltas + cold-cache spike) → worst-view area (52) → one report table/asset
(metric/value/threshold/PASS-WARN-FAIL/exceptions). Asset PASS ≠ area PASS.

**Open decisions:** normal maps in pixel style at all? (tangent rules) · draw-call count definition
(total-monitor vs visible) · zoom range (LOD, deepest mip, padding) · renderer/Blazium
pipeline-precompile + mesh-compression verification · threshold calibration on first Briarford batch
· validator/harness ticket (§15.5, NOT RUN). (Lossless/ASTC boundary locked §17.5.)

### 16.11 Anti-patterns (model QC)

Watertight-or-fail on render meshes (§16.2) · QC on source only · beauty-shot-only review (grey +
silhouette + lineup + context or it didn't happen) · sampling unique models in a small kit · maker
re-baselining own goldens / marking own final · threshold-free "looks fine" for measurables, and
mirror auto-failing declared style (sharp crystal props, open cards) without declaration
· validator green = model good · fixing silhouette failure with texture detail.

### 16.12 Sources for §16 (own wording; proposals labelled)

Geometry/normals/LOD/collision/rig/animation: https://docs.blender.org/manual/en/4.1/addons/mesh/3d_print_toolbox.html · https://docs.blender.org/manual/id/4.2/modeling/meshes/mesh_analysis.html · https://appliedmanifold.com/mesh/mesh-repair/ · https://www.messypoly.com/learn/non-manifold-geometry-mesh-optimization · https://meshcheck.dev/docs/checks/ · https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html · https://appliedmanifold.com/mesh/fix-ngons/ · https://docs.blender.org/manual/en/2.80/modeling/meshes/editing/normals.html · https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html · https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html · https://docs.godotengine.org/en/4.2/tutorials/physics/collision_shapes_3d.html · https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html · https://learn.sharebox.app/3d-modelling/3-2/ · https://docs.vulkan.org/tutorial/latest/Advanced_glTF/Tooling_Production_Pipeline/03_validation.html

UV/texture/material/performance/import: https://docs.mint.gg/guides/uv-unwrapping-texel-density-and-lightmaps-guide · https://gessura.com/uv-unwrapping/ · https://docs.mint.gg/guides/tangent-space-normal-maps-mikktspace-handedness-and-y-flip-math-guide · https://docs.blender.org/manual/fi/4.4/addons/import_export/scene_gltf2.html · https://docs.godotengine.org/en/4.4/classes/class_resourceimporterscene.html · https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html · https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html · https://spritepilot.com/blog/godot-vram-compression-pixel-art · https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html · https://docs.godotengine.org/en/3.2/tutorials/optimization/optimizing_3d_performance.html · https://support.arm.com/documentation/101897/0304/Optimizing-application-logic/Optimizing-the-draw-call-render-order?lang=en · https://docs.godotengine.org/en/4.3/classes/class_performance.html · https://docs.xogot.com/documentation/xogot/node_type_customization/ · https://www.spatialpack.dev/learn/fix-gltf-validation-errors · https://3dai.in/guides/gltf-validator

Visual/contextual/process (practitioner; calibration, not authority): https://meshyflix.com/team-asset-review/ · https://www.quaternionstudios.com/blog/silhouette-first · https://docs.godotengine.org/ja/4.x/_sources/tutorials/3d/3d_rendering_limitations.rst.txt · https://www.strayspark.studio/learn/tutorials/build-modular-levels-that-snap-together · https://jiahon.com.tw/en/aql-sampling-plan-c0-100-percent-inspection-decision/ · https://www.openstemlibrary.com/industrial-and-official-statistics-chapter-5 · https://bugnet.io/blog/how-to-use-visual-snapshot-testing-for-game-ui-regressions · https://coursys.sfu.ca/2026sp-cmpt-473-e1/pages/MutationSeeding · https://testmuai-qa.com/blog/llm-evaluation-framework/

## 17. 256×384 character atlas, memory + streaming production (2026-12-28)

**121 wins:** `121-hd2d-sprite-cast-contract.md` owns sprite-cast contract (cell/pivot/directions/state sets/damage variants/shard anchors/sorting/atlas packing/validator); §17 is pointer + import/residency application, never re-decides 121 numbers (conflict = this text is defect). Draw budget BOUNDARIES PB-D15 pointer only (§5.2); numbers `[Proposal]`/labelled arithmetic until §17.9 gates run — all NOT RUN.

### 17.1 Ownership — what this section does not re-decide

- `121`: cast contract — 256×384 cell (boss 384×512 / 512×640 exception), feet origin (128,368), 8
  directions guaranteed / 16 stretch **uniform per character** (partial-16 forbidden), state sets
  and frame counts (§3), damage variants, Dual-dagger anchors (paused 12-shard anchors: 70), sorting, ≤2048×2048 pack, 4 px padding +
  2 px alpha dilation, validator spec. Pointer only here.
- `41` (here): applying 121 to import presets, residency packs, naming/manifest and validation
  wiring. Generic town texture traps stay §7.3/§16.5.
- `52`: renderer/frame cost. `113`: residency/hitch. `20`: streaming rings/ceilings. `04`:
  cohesion/density. `67`: portrait craft.

**Verdict:** atlas *is* the character budget; locked format **lossless hero/cast atlases, no blanket
mips** (BOUNDARIES texture row; `asset_validator.py` cast rule via 57). Production = 121 frame sets
+ residency pack-splitting + mirror/trim where 121 allows. ASTC only large tiling town/environment.
Monolith atlas per character FAILs review; quoting ASTC cast memory math FAILs.

### 17.2 Frame economy — 121 owns the numbers (pointer only)

Frame/state counts, direction uniformity and mirroring rules are
**121 §2/§3/§8 only** — no restated economy here. Exceeding a 121 row
needs a written reason + residency re-sum (§17.3) in the same ticket.

### 17.3 Worked memory math — lossless cast, no mips `[arithmetic]`

One 256×384 frame = **98,304 px**; lossless RGBA8, mipmaps OFF = **0.375 MiB/frame** before padding
waste (MiB = 1,048,576 B; excludes driver alignment/CPU copies — measure, §17.9 CA2). ASTC cast rows
deleted (contradicted BOUNDARIES + validator; must not be quoted).

- Elyra 293 body frames ≈110 MiB frame pixels if *all* resident — never all resident: split by state
  group (§17.8). Idle+walk 80 frames ≈30 MiB pixels, packed 3× 2048² atlases (§17.4) = 48 MiB
  resident atlas space lossless/no-mips — honest cost pack-splitting, trim-with-pivot-offset (121
  §7) and state-group residency must manage.
- Named NPC ~120 f ≈45 MiB; standard enemy ~168 f ≈63 MiB; background NPC ~48 f ≈18 MiB — per
  *type*, before padding. Roster residency = distinct-types budget (§17.8), not per-instance; mirror
  pairs (121 §2) halve authored cost where asymmetry log allows.
- PNG source / `.godot/imported` size ≠ residency. Budget atlas px × 4 B (lossless, no mip factor);
  verify vs `Performance` VRAM monitors on device (`52/113`).

**Cast sub-budgets:** old ASTC-derived MiB caps void. Re-derive pinned/context/roster caps from
lossless arithmetic inside `20` ceilings at CA2/CA6, record here with date+owner; until then cast
residency **NOT RUN / unproven**, not a quotable number. POCO X6 Pro = proof device, not floor.

### 17.4 Atlas sizes + packing — 121 §7 governs (pointer)

Pack per character × state group into **≤2048×2048 atlases** (spritepacker installed), **4 px
padding + 2 px alpha dilation**, no rotation for cast frames, trim only with recorded pivot offset
(121 §7). At 264×392 pitch a 2048² atlas holds 7×5 = **35 frames**; 80-frame idle+walk needs **3
atlases** (4096×2048 holds 75, still not 80) — larger only if device proof allows, recorded in
manifest. Cell padding ≥4 px transparent left/right/top, feet origin (128,368) (121 §1); validator
FAILs edge contact. Sort packs residency class first, character second (§17.8); one pack = one
import preset (§17.5); never mix portrait/UI into gameplay cast packs.

### 17.5 Compression, mipmaps, import presets — lossless cast

Locked rule (BOUNDARIES texture row, 52 §8.1, 57 validator): **hero/cast sprite atlases lossless,
mipmaps OFF; no blanket mips; ASTC only for large tiling town/environment textures.**

| Pack class | Preset | Mips | Why |
|---|---|---|---|
| Elyra/boss/NPC/enemy albedo (hero/cast) | **Lossless** (`compress/mode=0`) | **OFF** (`mipmaps/generate=false`) | Palette/alpha exactness; validator cast rule; BOUNDARIES lossless hero atlases |
| Dual dagger layer / rig parts | Lossless, as owner cast class | OFF | In-world cast art, same rule |
| Portrait/expression, UI/icons | Lossless | OFF | Fixed UI size; mip chain is +33% for nothing |
| Large tiling town ground/wall/roof | VRAM Compressed ASTC (HQ) | ON | Bandwidth win where palette exactness is not the point (52) |
| Small palette town atlas/trim | Lossless | Per §7.3 town rule | Block artifacts shift palette colours |

- `asset_validator.py` enforces cast lossless/no-mips (57 §3); cast `.import` with VRAM compression
  or mips ON = validator FAIL, not tuning. Makers don't pick per pack.
- Alpha coverage at 50%/25% screen size checked per 121 §7/120 §8; shimmer judged in moving capture
  at locked pitch.
- Detect-3D must not override presets (§7.3); `.import` committed, diff-reviewed. ETC2 never
  cast/palette; ASTC block-size is a town-texture question (52), never cast residency lever.

### 17.6 SpriteFrames, layered quad, rig layers, portraits

- **Single-layer actors** (NPC/enemy/portrait/VFX): generated `SpriteFrames` (`.tres`) of `AtlasTexture` frames (region + margin trim restoration + `filter_clip`), script-built from pack manifest, never hand-clicked `[Sourced §17.10]`. Animation `<action>_<dir>` (`walk_se`), one speed + per-frame relative duration, loop from manifest. `AnimatedSprite3D`; pivot/offset on node (AtlasTexture/SpriteFrames carry no pivot `[Sourced]`).
- **Layered actors** (Elyra/boss albedo + normal + mask + Dual-dagger combat layer): one custom quad + spatial shader (`04` stack), **one frame-index uniform drives every layer's UV**. Three frame-synced `AnimatedSprite3D` = 3 draws + desync = reject. Mirroring flips quad UV, inverts normal.x via uniform.
- **Rig layers** (Skeleton2D/SubViewport, hero/named only, `04`): trimmed parts atlas at authored size, not full cells; rig = 16-dir/idle-breathing route, frame atlas = combat route — one per action class, recorded in manifest, never both same action.
- **Dual daggers:** 2 separate combat-only `Sprite3D` nodes + trail, idle hidden (0 floating crystals, D24/D26; Sword/Scythe paused). Never baked into body frames.
- **Portraits:** separate pack per speaking character, expressions trimmed, load on dialogue entry, unload after (§17.8); e.g. 8 expressions 512×768 lossless no-mips = 12 MiB `[Proposal]`, so trim to face/bust bbox, load per dialogue. Lossless/no-mips, never ASTC; size is `67`'s call.


### 17.7 Naming + manifest `[Proposal, extends §3]`

```text
tex_char_elyra_loco_a_2048x2048.png      (albedo pack, ≤2048² per §17.4)
tex_char_elyra_loco_n_1024x1024.png      (normal, half-res)
tex_char_elyra_loco_m_1024x1024.png      (mask, half-res)
tex_char_elyra_combat_a_2048x2048.png
tex_npc_briarford_roster_a_2048x2048.png (area roster pack; split, never 2048×4096)
tex_enemy_briar_wolf_a_2048x2048.png
tex_char_elyra_portrait_a_2048x2048.png
frames: elyra_walk_se_03  npc_alba_idle_s_01  wolf_attack_e_04
anims:  walk_se  run_nw  attack1_e  ult_s
```

Manifest entry per pack (extends §10): pack id, owner(s), residency class (§17.8), atlas px,
format/bpp, mip on/off, frame list (name, rect, margin, pivot, duration), authored dirs + mirror
map, layer companions (a/n/m), estimated resident MiB (§17.3), source hash. Validator recomputes
cast MiB from atlas px×4 B and FAILs drift >5% from manifest; estimates drifting >20% from device
monitors fixed in tooling (`20` rule).

### 17.8 Streaming residency, load/unload, draw allocation

Residency classes `[Proposal]`; rings/threading stay `20`, warm-up/hitch stay `113`:

| Class | Packs | Load trigger | Unload |
|---|---|---|---|
| Pinned | Elyra locomotion a/n/m, shard layer, HUD | Boot/title | Never in session |
| Context | Elyra combat body, equipped-form layer | Combat-capable area entry / form equip | Safe town interior, form swap (old form) |
| Area roster | NPC roster pack(s) for current + neighbour chunk | Chunk ring entry (`20`), predictive by heading | Ring exit + hysteresis (≥1 chunk beyond or ≥5 s) |
| Encounter | Enemy/boss packs from spawn table | Spawn-table arming, before aggro range | Encounter cleared + ring exit |
| Dialogue | Portrait pack | Dialogue entry (prefetch on approach) | Dialogue exit, LRU 1 character |

- Load via `ResourceLoader.load_threaded_request` from one manager; `load_threaded_get` only at
  `THREAD_LOAD_LOADED` (early get blocks like `load()`) `[Sourced, local 20]`. First draw of every
  pack warmed behind transition/fade (`113`) — **never load on first attack/telegraph/dialogue
  line**; that hitch = FAIL.
- Unload = drop **all** references (node, `SpriteFrames`, every `AtlasTexture` — one kept frame pins
  whole atlas — shader uniforms); verify VRAM returns on monitor (CA6); cached resources outliving
  cell = known leak (`20` §10.3).
- LRU cap in **MiB, not pack count** (packs differ 4×): context+roster+encounter+dialogue ≤ cast
  sub-budget (§17.3); low tier sheds roster neighbour ring + portrait LRU first, never Elyra
  pinned/active encounter.
- Fast travel/sanctuary: preload destination roster+context during transition; origin unloads after
  arrival proof (failed travel must not strand Elyra textureless).
- **Draw allocation `[Proposal, inside BOUNDARIES PB-D15]`:** cast ≤42 draws worst view — body quad
  1/actor + shadow 1/actor (alpha-scissor casters, `04`), **Dual daggers = 2 draws + 1 trail (idle 0)**, blob shadows
  instanced/merged, portrait/UI in UI count. 12 actors = 24 body/shadow + 2 Dual daggers + 1 trail (combat only; idle 0) + ≤6 blob/misc ≈33, re-summed against
  PB-D15 (pointer only) in worst view; exceeding the re-sum needs a written recount, not silent growth. Atlas sharing cuts binds/state, **not** actor draws (`52`
  §4). Tight quad to frame bbox (UV sub-rect) cuts transparent overdraw (`52` §7).

### 17.9 Validation gates — all NOT RUN (owner/checker: header + §11)

| Gate | Check | PASS shape |
|---|---|---|
| CA1 Import truth | Blazium 0.9.149: cast lossless/no-mips `.import` pair asserted by validator on a real pack; town ASTC settings recorded separately | Validator PASS on cast pack; §17.5 presets match sidecars |
| CA2 Memory truth | One 2048² lossless/no-mips cast pack on POCO: VRAM monitor delta vs §17.3 estimate (16 MiB atlas space) | Within 20%; manifest formula corrected if not; cast sub-budgets re-derived and dated |
| CA3 Look proof | Lossless/no-mips Elyra + NPC at gameplay zoom, pale/dark/busy backgrounds, moving capture (`04` EF method) | User look verdict; no ASTC cast variant to A/B |
| CA4 Pack audit | Scripted per 121: 4 px padding + 2 px dilation, ≤2048² packs, 35 frames/2048² honest count, trim pivot offsets, mirror map, naming regex, cast `.import` lossless/no-mips | 0 FAIL on Briarford roster + Elyra packs |
| CA5 Frame economy | Manifest frame counts vs **121 §3/§8**; 16-dir uniform per character or 8-dir; no form-baked body sets | Counts ≤ 121 rows or written exception + re-sum |
| CA6 Streaming drill | Ring crossing, fast travel, dialogue in/out, Dual draw/hide: load hitch log (`113`), VRAM return after unload, border-oscillation thrash count | No first-use hitch; VRAM returns ±5%; 0 thrash |
| CA7 Worst-view draws | Briarford plaza **benchmark-fiction** combat load (plaza has no gameplay combat, 07/17 — capture-spawned only; §5.2 label), design-max cast incl. Dual dagger + trail draws (combat; idle 0): total draws incl. shadow/UI/VFX; same load also counted in a real combat pocket | within BOUNDARIES PB-D15 (§5.2 pointer only) |
| CA8 Device soak | POCO + one weaker/Adreno device: FPS, thermal minute-20, PSS vs `20` ceilings, low-tier shed order | `52` gates; POCO pass alone ≠ floor proof |

### 17.10 Sources for §17

Godot texture importer (HQ→ASTC, non-HQ→ETC2, mips +33%): https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html · Android texture guidance (atlases, ASTC/ETC2): https://developer.android.com/games/optimize/textures · Play texture targeting (ASTC >80%, ETC2 >95%): https://developer.android.com/guide/playcore/asset-delivery/texture-compression · ASTC/ETC2 bpp by block size: https://gamedevcheatsheet.com/texture-compression · block/mip arithmetic: https://gamedevdb.com/blog/bc7-astc-ktx2-gpu-vram-texture-compression-guide · Godot `high_quality_mode` ASTC block sizes (verify Blazium, CA1): https://raw.githubusercontent.com/WolffsRoom/godot4-psvita/main/doc/classes/ResourceImporterTexture.xml · SpriteFrames/AtlasTexture region+margin: https://spriteworkbench.com/guides/godot-atlastexture/ · Godot integration (Pixelbolt): https://raw.githubusercontent.com/skulitom/Pixelbolt/main/docs/game-integration.md · ResourceLoader threaded load/cache: https://docs.godotengine.org/en/4.3/classes/class_resourceloader.html · POCO X6 Pro specs (Dimensity 8300-Ultra, Mali-G615, 8/12 GB): https://www.mi.com/my/product/poco-x6-pro/specs/

Local: `04` EF1–EF9 (256×384 cell, 128 px/m town, PX9 mirror, layered quad), `20` §10–11
(rings/ceilings), `52` §4/§8.1 (draws/compression), `113` (warm-up/hitch), §7.3/§16.5 (import traps,
ETC2 damage).
