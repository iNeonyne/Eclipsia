# 41 — Asset Production Pipeline + Import Validation (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
> **Script-status truth:** `verify.sh` / `validate_content.py` / `autotest.gd` below are **proposals / not yet built** as named files — real entry points are `game/tools/run_blazium.sh` (incl. its `autotest` subcommand), `game/tools/proof_ladder.sh`, and `game/.autoworkconfig.json`.
>
> **Summary card (long file, >800 lines):** covers — 0. Verdict in one page; 1. Scope, inputs, outputs; 2. Folder layout and file ownership `[Proposal]`; 3. Naming contract; 4. Blender stage: model → UV → texture → material; 5. Budgets (mobile-only Android); 6. LOD and collision decisions; 7. Export → optimise → import; 8. Automated validation; 9. Worked examples. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Precedence (audit order 1, 2026-12-28): latest Neonyne direction > canon §36/§32 > master process directive > owner Playbook (BOUNDARIES) > B-pilot (studio 02 §11 / Playbook 39 §19) beats older research-first / blocked-agent-prep sections.**

> **Project lock:** Eclipsia — 3D isometric story action RPG, Blazium
> 0.9.149 (Godot 4.8 line) / GDScript, Blender models, pixel-style
> textures, **mobile-only Android, no desktop** (Neonyne lock
> 2026-12-27; file `29` — this supersedes desktop mentions in older
> files `01`/`08`/`22`). Chapter 1 / Briarford first. Free tools only;
> no signup, spend, publish, or external upload without explicit
> Neonyne go. Canon + master directive win on any conflict.
>
> **How to read labels:** `[Sourced]` = cited external source (§14).
> `[Canon]` = Neonyne/canon direction. `[local]` = verified on this
> machine / in existing playbooks. `[Proposal]` = Eclipsia starting
> rule that must be proven in-engine/on-device before anyone quotes it
> as fact. `[Verify]` = open check, status `NOT RUN` until run.
>
> **Why this file exists:** Playbook Scout gap audit (role 17,
> Priority 1): the Blender → GLB → Godot route was scattered across
> `01, 03, 04, 12, 22, 28, 37, 38`. This file is the **one route**:
> brief → model → UV/texture → LOD/collision → GLB → optimisation
> limits → Godot import → automated validation → in-engine/device
> proof → manifest/provenance. Craft depth stays in `02/03/04/12/30`;
> this file owns the contract between stages and the gates.

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns import validation/budgets; declared texel density is validated against 04 EF1 (never silently upscaled 64→128) and character atlas/memory against §17 + 04 EF9 device leg.


## 0. Verdict in one page

1. **One asset, one route, one manifest.** Every production asset is:
   source `.blend` (+ texture sources) → exported `.glb` → validated
   GLB → imported scene + `.import` sidecar → inherited/wrapper scene
   if gameplay needs nodes → manifest entry with budgets actually hit
   and licence provenance. No side routes (direct `.blend` import,
   OBJ, hand-copied meshes) for production assets `[Proposal, after
   sourced Godot guidance §14.1]`.
2. **GLB is a deliverable, not the source of truth.** The `.blend`,
   texture sources (`.kra`/`.ptex`/PNG), and manifest are truth;
   GLB and `.godot/imported/` are regenerated outputs. Never edit an
   imported scene directly — reimport overwrites it `[Sourced]`.
3. **Compression extensions are banned for engine-bound GLBs.**
   Godot 4 refuses `KHR_draco_mesh_compression` and
   `EXT_meshopt_compression` `[Sourced, local 22]`, and — the trap
   older files understate — also refuses required
   `KHR_mesh_quantization` `[Sourced §14.3]`. Therefore gltfpack
   **defaults are unsafe** (quantization on); only the `-noq`,
   no-`-c` route in §7 may touch engine-bound files, and only after
   a one-asset import proof. Assume Blazium = stock Godot here until
   smoke-tested on 0.9.149 `[local 22, verify]`.
4. **Draw calls and materials hurt before triangles do.** Local proof:
   well v2 GLB 1.41 MB, 276 meshes / 28k upload verts — merging was
   the main win, not tri count `[local 22]`. Budget materials,
   surfaces, and node count first; triangles second.
5. **Validation is three cheap layers, then eyes, then device.**
   Blender audit (source) → GLB audit (file) → headless Blazium
   import + scene walk (engine) → gameplay-camera capture (look) →
   Android device proof (perf/thermal). A pass at a lower layer
   never substitutes for a higher one. Report each gate
   `PASS / FAIL / NOT RUN / BLOCKED` honestly (§11).
6. **No art-QC gate, but proof claims are independently checked**
   `[Canon 2026-12-27, roles 05/06/11]`: candidate art passing maker
   checks may proceed; Neonyne's identity/look verdict still wins
   and can reopen anything. Technical validation results (counts,
   import, budgets, device) are proof claims — makers never
   self-QC those; an independent agent reruns the validator.

## 1. Scope, inputs, outputs

**Use for:** every new/changed 3D asset — prop, kit piece, house,
character, enemy, shard form, vegetation, scatter set — and every
batch import, kit assembly, or "why did this import wrong / run slow
on phone" investigation. **256×384 character atlas/memory/streaming
production is §17** (Scout approved topic 4, 2026-12-28).

**Not for:** modelling craft (`12`), character topology (`02`),
texture painting (`04`), art direction/palette law (`30`), level
layout (`06`), shader/lighting design (`24`), scene perf tuning
beyond asset budgets (`08/28/29`), publishing (owner gate).

| Stage | Input (must exist before starting) | Output (definition of done for the stage) |
|---|---|---|
| Brief | Class, budget row (§5), footprint/height, pivot rule, texel tier, collision need, LOD plan, palette family, wear level, reference pieces | Written brief in ticket + manifest stub |
| Model | Brief, Elyra scale reference, iso preview camera | Clean low-poly mesh, silhouette reads at gameplay zoom |
| UV/texture | Locked/candidate texel density, palette, atlas/trim plan | UVs at density, pixel texture, Closest in Blender |
| LOD/collision | Class LOD/collision decision (§6) | Collision proxy/suffix or wrapper shapes; LOD route chosen |
| Export | Export preset (§7.1), naming (§3) | `.glb` + audit report numbers |
| Optimise (optional) | Inspect report showing a real problem | Smaller/merged GLB that still passes §8 checks |
| Import | Import preset per class (§7.3) | Imported scene, `.import` committed, wrapper if needed |
| Validate | Validator (§8), capture scene | Gate table PASS/FAIL/NOT RUN/BLOCKED with evidence |
| Ship to level | All gates green or explicitly waived | Manifest entry complete; asset placeable at 1× scale |

**One-asset proof before any batch** `[local 01/28]`: import → place
at 1× next to Elyra capsule → capture. Batch-importing 40 unproven
assets multiplies one scale/pivot/material error by 40.

## 2. Folder layout and file ownership `[Proposal]`

Adapt to the live tree; do not reorganise production folders as a
side effect of an asset ticket. Current project root is
`game/` with `assets/`, `scenes/`, `scripts/`,
`tools/` `[local]`.

```text
assets/
  characters/<name>/     char_<name>.glb (+ .import), wrapper .tscn
  props/<region>/        prop_<region>_<name>_<variant>.glb
  kit/<region>/          kit_<region>_<piece>_<size>.glb, MeshLibrary
  environment/<region>/  env_<region>_<name>.glb, scatter sets
  materials/             shared external materials (.tres), atlases
  textures/<region>/     tex_<region>_<surface>_<size>.png (+ .import)
scenes/                  levels, wrapper scenes with gameplay nodes
tools/asset_pipeline/    export preset, validators, manifest schema
docs/assets/             manifest.json, licence/provenance log, palette
```

Rules:

- Source `.blend` + texture sources live **beside or mirrored to**
  the GLB (same basename), never only on one agent's scratch path.
  If sources must stay outside the Godot project (size), the
  manifest records the exact source path + hash `[Proposal]`.
- `.import` sidecars are committed; `.godot/` is regenerated cache,
  never committed, never hand-edited `[Sourced]`.
- One GLB per prop / kit piece / character. A whole house may be
  kit-assembled in-engine (preferred during layout) or one merged
  shell at polish **only if profiling demands it**, keeping the
  piece version as source `[local 03]`.
- No placeholder/greybox file in a production folder presented as
  progress; blockouts are labelled `blockout_` and deleted/replaced
  before QC `[Canon, local 30]`.
- Binary discipline: GLB/PNG changes are reviewed by manifest diff +
  capture, not by eyeballing binary diffs. Git/LFS and locking
  rules live in file `37`; licence provenance in §10 here.

## 3. Naming contract

Names are API: scripts, MeshLibrary items, import suffixes, external
material overrides, and tickets reference them. Renaming after
placement breaks inherited-scene overrides and material links
`[Sourced]`.

### 3.1 Canonical form `[Proposal — reconciles 01/03/28]`

Lowercase `snake_case`, no spaces, no `.001` Blender suffixes, no
version numbers in the asset name (version lives in git/manifest):

```text
<class>_<region-or-owner>_<name>[_<variant>][_<size>]
prop_briar_well            kit_briar_wall_window_2m
prop_briar_lamp            kit_briar_stairs_flight_4step
char_elyra                 enemy_briar_wolf_corrupted
shard_blade                env_briar_oak_large
tex_briar_stone_wall_256   mat_briar_stone_wall
```

- Classes: `char_ enemy_ npc_ prop_ kit_ env_ shard_ tex_ mat_`.
  Existing `01` examples (`kit_briar_wall_2m`, `prop_briar_lamp`,
  `char_elyra`, `shard_blade`) already fit; `03` examples
  (`mod_wall_window_2m`, `house_briarford_a_shell`) should migrate
  to `kit_briar_…` / `prop_briar_house_a_shell` on next touch, not
  in a mass rename `[Proposal]`.
- Materials: `28` proposes shared names like `MAT_Stone_Wall` for
  external-material override. Pick **one** case convention before
  mass production; this file proposes lowercase `mat_<family>_<use>`
  to match files, with the Blender material name identical to the
  Godot external material basename (override matching is by name).
  Whichever wins, record it here and in the manifest — mixed case
  is a validator FAIL `[Proposal, verify in Blazium]`.
- Node names inside the GLB: same convention for meaningful nodes
  (`prop_briar_well_roof`, `…_crank`); collision proxies carry the
  Godot suffix (§6.2): `prop_briar_well_col-convcolonly` style is
  **wrong** — suffix goes last: `well_collision-convcolonly`.
  Suffixes are case-sensitive in `28`'s account; other guides report
  case/separator tolerance — write exactly `-col`, `-convcol`,
  `-colonly`, `-convcolonly`, `-noimp`, `-navmesh`, `-occ`,
  `-occonly` and never rely on tolerance `[Sourced, local 28]`.
- Animation clips: `<Clip>` / `<Clip>_loop` (loop/cycle token sets
  Godot loop flag; `-loop` ending is stripped) `[Sourced]`. One
  Action per clip, stashed to NLA `[local 28]`.
- Bones: humanoid names matching the retarget profile, T-pose rest,
  ≤4 influences `[local 28]`; detail in `02/05`.
- Validator regex `[Proposal]`:
  `^(char|enemy|npc|prop|kit|env|shard|tex|mat)_[a-z0-9]+(_[a-z0-9]+)*$`
  for files (extension excluded), plus suffix whitelist for nodes.

### 3.2 Pivot, scale, facing contract `[local 01/03/12/28]`

- **1 unit = 1 metre** in Blender and Godot. Root scale 1.0, Apply
  Root Scale on import; no per-asset scale fudges in scenes — fix
  in Blender.
- Character front faces Blender **−Y** → Godot **+Z** model front;
  Godot is right-handed, Y-up, camera forward −Z `[Sourced]`.
- Pivots: props/buildings at ground-contact centre of footprint;
  kit wall/floor pieces at the grid snap point the kit contract
  states (centre-base or corner — one rule per kit, written in the
  kit README); doors/gates at hinge; corner pieces inner corner at
  ground; characters feet centre; shards spin centre. **No pivot
  contract = no import.**
- Kit grid `[local 01/03, proposal]`: 2 m planning module, 1 m /
  0.5 m sub-snaps, storey 3 m, door clear width ≥1.2 m. Change only
  by recorded decision — rescaling a kit after placement breaks
  collision, navmesh, and lightmaps together.
- Elyra reference capsule ~0.35 m radius, ~1.7 m height
  `[local 01, proposal]`: every doorway, stair, bridge, and hero
  prop is tested against her capsule, not by eye.

## 4. Blender stage: model → UV → texture → material

Craft detail: `12` (modelling/UV/bake), `03` (props/kit), `02`
(characters), `04` (pixel textures), `30` (palette/material
families). This section is the contract those stages must satisfy.

### 4.1 Scene setup (once per file/kit) `[local 03/12]`

- [ ] Metric units, Unit Scale 1.0; grid snap = kit grid.
- [ ] Non-exported `REF` collection: 1 m cube, Elyra capsule,
      well/stairs reference pieces for scale + texel comparison.
- [ ] Saved isometric preview camera at the locked game angle/zoom
      (pitch decision in `01`/`50`: −30°/45° dimetric vs −35.264°/45° true iso — pick
      one, record it, never mix per area `[Verify]`).
- [ ] Collections: `EXPORT` (ships), `REF`/`HIGH`/sculpt/cutters
      (never ships). Export is Selected Objects / EXPORT only.

### 4.2 Mesh cleanliness (validator-checkable)

- [ ] Transforms applied on meshes **and** armatures (scale 1,
      rotation 0); unapplied scale breaks skinning, collision,
      retargeting, and texel density `[Sourced]`.
- [ ] Quads where practical, tris where they save geometry; **0
      n-gons** in export copy; triangulate deliberately (modifier +
      Apply Modifiers) so Godot does not re-triangulate differently
      `[local 01/12]`.
- [ ] Merge by Distance; 0 loose/duplicate verts; normals outward;
      non-manifold = 0 for closed props (cloth sheets documented
      exception); hidden/internal faces deleted.
- [ ] Silhouette first: spend tris where the outline curves/breaks;
      flat detail belongs in texture. Cylinder sides 8 small / 12
      standard / 16 hero-only; bevel 1 segment, ~1–2 cm, hero edges
      only `[local 03, proposal]`.
- [ ] Flat shading for facets or smooth-by-angle (~30°) + weighted
      normals where a curve must shade round; sharp edge = UV seam.

### 4.3 UV and texel density

Texel density (texture pixels per metre) **is** the pixel style:
same-size texels on every surface + limited palette + Nearest
sampling `[local 04]`. Density drift is the fastest way to make
neighbouring props look like different games.

- Candidate lock `[local 03/04, NOT RUN]`: **64 px/m [superseded → 128 px/m town]** primary
  (256 px texture covers 4 m — one house wall), tested against
  32 px/m (chunkier, 256 px = 8 m) and 128 px/m (finer, 256 px =
  2 m) on well/stairs at gameplay zoom, day + night, phone
  resolution. Until that capture test is recorded, every density
  number is a proposal. Hero props do **not** get higher density —
  they get silhouette/value contrast.
- Known conflict to resolve in the same test: `02` proposes ~1024
  px/m character density on a 2048² atlas (painted-style number),
  while `04/30` argue one shared pixel tier. Atlas size ≠ density;
  the line-up capture (Elyra beside well/house) decides whether
  characters share the world tier or carry a documented hero tier
  (`30` §9.2). Do not mass-produce cast textures before this
  `[Verify]`.
- [ ] Seams on hard edges / hidden sides / real joins, never across
      the most-viewed face; checker test: squares square, same size
      everywhere, no streak stretching.
- [ ] Average island scale, then scale all islands together to the
      locked density; validator tolerance ±10% per asset
      `[local 12, proposal]`, exceptions documented (face/hands).
- [ ] Padding + dilation: ≥4 px at 256 px atlas `[local 03/04,
      proposal]`; mip levels blend 2^k blocks, so tight islands
      bleed neighbour colours at distance. Dilate edge colours into
      the margin.
- [ ] Stack/mirror identical parts (crate sides, steps, pickets);
      mirrored text/signage reads backwards — signs get unique UVs.
- [ ] Trim-sheet faces map to horizontal strips, tiling along U,
      scaled by world length. **Tiling textures never live inside a
      shared atlas cell** (repeat wrap repeats the whole atlas) —
      own texture or geometry cut to stay in-cell `[local 03]`.
- [ ] UVs in 0–1 except deliberate tiling; one UV set unless
      lightmap baking is adopted, in which case plan non-overlapping
      UV2 from the start (Godot can generate UV2 on import for
      static lightmaps `[Sourced]`, but retrofitting density/UV2
      after placement is rework).

### 4.4 Pixel texture and material contract

- [ ] Palette before painting: ~32-colour Briarford palette, ramps
      of 3–5 hue-shifted steps, reserved accents first (navy banner
      + small red cross; white crystal = Elyra/sanctuary only;
      saturated purple = corruption/Elyra scarf only; corruption
      never in Briarford plaza) `[Canon, local 04/30]`.
- [ ] Power-of-two sizes: 64/128/256/512 (rectangular POT fine for
      trim). Standard: hero prop unique 256² or atlas equivalent;
      clutter atlas cell 64–128 px worth; kit trim/atlas 256²;
      tiling wall/ground 256² tileable (4 m tile at 64 px/m [superseded → 128 px/m town])
      `[local 04, proposal]`.
- [ ] PNG only, never JPEG (invented colours break palette).
      Crisp chain: Blender Image Texture **Closest** → PNG → Godot
      **Nearest / Nearest-with-mipmaps** (one standard, §7.3). One
      Linear step anywhere blurs the look `[local 04]`.
- [ ] Principled BSDF + image textures only; procedural nodes do
      not export — bake to textures first `[Sourced]`. Roughness
      high (~0.8–1.0 stone/wood/cloth), metallic 0 except true
      metal/crystal accents; material families per `30` §5, shared
      master materials, no per-asset copies.
- [ ] **Backface culling ON** per material unless double-sided is
      whitelisted (foliage cards, cloak, hair cards). Blender
      default is culling off → `doubleSided: true` → double-sided
      cost everywhere `[Sourced]`.
- [ ] No normal/roughness/ORM maps by default in the pixel look
      (they fight the texel read and bloat the GLB); add only with
      recorded reason + before/after capture `[local 03/04]`.
      Emissive only for reserved signals (crystal, corruption,
      lamp/window, telegraph).
- [ ] Vertex colours optional/cheap (tint, base dirt, fake AO),
      exported as `COLOR_0`, subtle enough that day/night lighting
      still works. No baked directional light/shadow in albedo —
      engine light does day/night `[local 04/30]`.
- [ ] Remove unused/disconnected texture nodes — they can still
      embed in the GLB `[local 03]`. Alpha mode deliberate:
      opaque default; alpha-scissor/hash preferred over blend on
      mobile (sorting/overdraw) `[local 28]`.

## 5. Budgets (mobile-only Android)

Sources disagree because platform/camera differ; Eclipsia columns
are starting proposals to validate on device, then tighten — never
quote them as measured facts. Frame maths `[Sourced]`: 60 FPS =
16.67 ms, 120 FPS = 8.33 ms; design to ~70–80% sustained, not 100%
burst (thermals) `[local 28]`. POCO X6 Pro is the current test
target, **not** the minimum spec `[canon/local 08]`.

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
| Shard forms (total) | ≤2,000 | 1 shared | small/plain | Shared mesh+material, pooled |
| Common enemy / NPC | 5,000–10,000 / 8,000–12,000 | 1–2 | 512–1024² atlas | `28` caps; iso distance argues low half |
| Elyra / hero / boss | 8,000–12,000 (boss to 15,000) | 1–3 | 1024–2048² atlas test | `02` decision; density tier `[Verify]` §4.3 |

Sourced calibration: mobile guides put small props at 100–300 tris
(mid-range) to 300–2,000 (general), hero props 500–2,000, visible
scene 100k–250k tris, LOD1 ≈40–50%, LOD2 ≈15–25% `[Sourced
§14.6]`. Eclipsia's iso camera + pixel textures argue for the low
end; exceeding a row needs a written reason in the brief, not
silent drift.

### 5.2 Scene budgets (worst-case view: Briarford plaza combat)

| Metric | Design target `[Proposal]` | Hard review | Source of tension |
|---|---:|---:|---|
| Draw calls incl. shadow/UI/VFX | **design ≤120** | **target ≤150; ship-block >300** (BOUNDARIES single source) | BOUNDARIES authoritative table (52/41/29); 150/180/350/500 superseded |
| Visible tris pre-shadow | ≤250k | >500k | `28` ≤500k/300k by mode; sourced scene 100–250k |
| Rendered primitives/frame | **≤750k** (60) | **>750k review; >1.2M ship-block unproven** | 250k visible × ≤3 shadow/prepass redraw; BOUNDARIES table |
| Skinned characters on screen | ≤12 (60) / ≤8 (120) | — | `28` |
| Shadow-casting dynamic lights | 1 dir + ≤2 local (60); 1 dir (120) | — | Lamps mostly emissive/fake `[local 08]` |
| Resident texture VRAM (streamed set) | ≤350 MB | — | `28`; pixel textures should land far below |
| 3D render scale | **0.67 Medium preset @60** (design range 0.67–0.85; Low 0.50 / High 0.85 presets) | — | 52 §9.1 owns presets; UI native res |

- Count UI draw calls (busy HUD can eat 30–60) `[local 28]`.
  Automatic instancing of identical `MeshInstance3D` is Forward+-
  only — on Mobile/Android do not assume batching; use shared
  materials, merged static geometry, and MultiMesh deliberately
  `[Sourced, local 08]`.
- File size ≠ FPS. A 900 KB GLB with 276 meshes can cost more than
  a 1.4 MB GLB with 6 meshes. Optimise node/surface count first.

### 5.3 Where the tris go inside one asset `[Proposal]`

A budget is an allocation, not a total to fill. Spend in this order;
cut from the bottom up:

1. **Silhouette curvature** — outline the iso camera actually sees
   (roof ridge, cloak hem, hair bell, well ring). A curve that reads
   as a polygon corner at gameplay size needs sides; one that does
   not, does not (segment table: `12` Topology).
2. **Deformation** — joint/cloak/scarf loops (`02`/`12`); geometry
   that bends needs rings, geometry that does not, does not.
3. **Layer separation** — real offset surfaces where layers overlap
   (lining, skirt over legs, trim bands); this is what stops
   clothing/props reading flat (`02` clothing volume).
4. **Hard-edge highlights** — 1–2 segment bevels on hero edges only.
5. **Interior detail** — last; texture/normal/paint first, geometry
   only if it changes silhouette or catches light at gameplay size.

Screen-size test `[Proposal]`: at ortho 12 m [superseded → ortho ~9 m] on a ~1080p phone,
1 m ≈ 90 px vertical, Elyra ≈ 160 px, her head ≈ 25 px. Any tri
whose screen area is < ~4 px², or feature < ~2 px, is texture
territory — geometry there is waste and can shimmer. Sub-pixel tris
also waste fragment lanes (GPUs shade 2×2 quads), so dense
AI/external meshes hurt twice: vertex cost + quad overdraw
`[Sourced §14.15]`. Judge at gameplay camera, never beauty zoom.

Worked calibration (ours, candidate): well 596 tris reads correctly
(bucket, water, roof, collision); a free 19.7k-tri well is ~33×
that for close-up stone detail the iso camera cannot show. Ours
wins; external detail is salvage/reference, not a reason to swap.

### 5.4 Counting honestly (tris ≠ verts ≠ primitives ≠ draw calls)

- **Tris**: triangulated, modifier-applied, evaluated mesh — never
  base-mesh quads (1 quad = 2 tris; Subsurf L2 = ×16 faces).
- **GPU verts** > Blender verts: splits at UV seams, sharp edges,
  flat shading, material borders (`12` Vertex splits). Measure on
  the exported GLB.
- **Primitives/frame** (engine monitor) = tris redrawn by shadow +
  prepass, typically 2–3× visible tris (§5.2). Budget against this
  on device, not the Blender number.
- **Draw calls** = surfaces × instances not merged/instanced;
  usually the binding mobile cost before tris (§5.2). A 19k-tri
  1-mesh external prop can be cheaper to draw than a 2k-tri
  60-mesh kit — and still wrong for us on vertex/overdraw/style.
- Record all four in the manifest for hero assets; tris alone is
  not a performance claim. Device proof arbitrates (`08`).

### 5.5 External / AI / free-model triage (wireframe first)

Before download-as-production (licence first, §10/Playbook 41
provenance): read the wireframe, not the render. Reject or
salvage-only if: fused single shell where we need separable parts
(hair/dress/hands), triangulated soup with no joint loops on a
deforming character, density clumps beside bare patches, slivers/
zero-area tris, non-manifold edges, interior/hidden geometry,
>3× our class budget with detail only visible in close-up.

Route by job `[Sourced §14.15]`:
- **Static prop, healthy mesh, too dense** → Decimate Collapse in
  steps (0.5→0.2→0.1), Delimit UV, protect silhouette tips,
  silhouette-check each step. Planar for coplanar hard-surface.
- **Deforming character / face / joints** → retopology (manual or
  quad remesh + hand-fix joints); decimation preserves shape/UVs
  but creates no deformation loops. Bake detail to texture.
- **Fused sculpt/scan** → voxel remesh only as intermediate; it
  wipes UVs, needs re-UV + bake. Never ship raw.
- Merge-by-distance before any reduction: split-vertex GLBs
  decimate into shreds. Re-check non-manifold/slivers after.

### 5.6 Wireframe review pass (one sitting, six signs)

Run on every hero/external asset; static props need signs 1/4/6,
deforming characters all six `[Sourced §14.15, adapted]`:

1. **Flow follows form** — edges stream along folds/limbs/ridges,
   not across them; tris sit on flat stretches.
2. **Loops ring the bends** — joints, mouth/eyes if animated,
   cloak columns, skirt panels (`02` minimums).
3. **Poles off bend/silhouette** — 3/5-edge verts in flat/hidden
   areas only; a pole in a crease pinches when animated.
4. **Density even for the role** — no clumps beside bare patches;
   gradual gradients, every loop earns its place (`12`).
5. **Seams agree with structure** — UV cuts hide in turns/trim,
   not across a cheek or cloak front.
6. **Budget matches role** — §5.1 class row; over-budget needs a
   written reason + device proof, not a nicer render.

Evidence: wireframe screenshot at gameplay distance + tri/vert/
surface counts + acceptance poses for deforming meshes. A pretty
render with bad wireframe is a candidate, never final.

Gates (all NOT RUN): **TB1** screen-size tri audit on Briarford
plaza worst view (primitives + draw calls on device); **TB2**
wireframe six-sign pass recorded for Elyra + well + one external
salvage; **TB3** decimate-vs-retopo A/B on one external prop
(silhouette at gameplay camera, counts, time).

### 5.7 Polygon distribution — where density lives `[Proposal]`

Distribution is not uniform. Density follows, in order: **screen
area × curvature × deformation × focal importance × time visible**,
divided by **copies on screen**. Flat, hidden, covered, or
texture-readable areas get the least; silhouette curves, bends,
layer rims, and identity features get the most `[Sourced §14.16]`.
Uniform subdivision is the classic failure: it multiplies flat
areas exactly as much as folds/face/hair, so a 100k-tri model can
still look plain where it matters and wasteful where it does not.
Add tris as targeted loops/clumps/folds, never blanket Subsurf.

Gradients: adjacent zones step edge length by ≤~2× per ring;
use transition rings, poles in flat/hidden areas (§5.6). A density
clump beside a bare patch is a defect even inside budget.

Hero character allocation (iso gameplay camera, % of total;
scale to any total — 12k runtime or Neonyne's 100k quality master):

| Zone | Share | Why |
|---|---:|---|
| Dress/cloak/scarf/armour (folds, layers, hems) | 32–42% | Biggest silhouette mass; flat clothing reads 2D (`02`) |
| Hair (cap + solid clumps) | 12–18% | Identity + top-of-head is most-seen iso surface |
| Legs/feet/boots | 10–14% | Stride silhouette, knee/ankle bends |
| Arms/hands | 8–12% | Elbow/wrist bends; skin hands are an Elyra tell |
| Head/face/eyes | 8–12% | Focal, but ~25 px at gameplay — less than close-up games |
| Torso/body visible under clothing | 5–10% | Mostly covered; delete covered geometry |
| Halo/ear units/gems/shards/trim props | 5–10% | Small, rigid, identity — crisp, not dense |

NPC/enemy: shift ~5% from face/hair to clothing silhouette.
Child/elder/species variants keep the same shares; proportions
change, distribution logic does not. Face ≈3× body *density*
(tris per area) is a close-up calibration `[Sourced §14.16]` —
at iso distance cap it by the screen-size test (§5.3).

Prop/building allocation: silhouette rim/curves/roof 35–50%,
openings/functional/interact parts 20–30%, layer thickness/rims/
contact shadow geometry 10–15%, flat walls/interior detail
10–20% (texture first), hidden/bottom/covered 0–2% (delete).

Scene allocation (worst view, §5.2 envelope): environment/terrain
45–55%, characters 25–35%, interactive props 10–15%, VFX meshes
~5%, keep ~10% unallocated reserve. Copies multiply: a 1k prop
×20 visible costs like a hero character — instance/merge/LOD it
or cut its share. One 100k hero alone is ~40% of the 250k scene
target: quality master ≠ shipped density until device proof.

LOD redistribution: cut interior/flat first, then secondary folds,
preserve silhouette + deformation loops last. LOD1 ≈40–50%,
LOD2 ≈15–25% of LOD0 `[Sourced §14.6]`; shares shift toward
silhouette as total falls. Never concentrate a dense cluster in
a low LOD.

Audit (per hero/external asset): per-part tri table with % share,
wireframe heat view at gameplay distance, gradient/pole check,
acceptance poses. Any zone >1.5× its share needs a written
reason; any identity zone under share is fixed before adding
detail elsewhere. Gates (NOT RUN): **PD1** Elyra per-part
distribution audit vs table; **PD2** plaza scene-share audit on
device; **PD3** LOD redistribution check (silhouette kept,
interior cut first) on one character + one building.


## 6. LOD and collision decisions

Decide both in the brief. "Add LOD/collision later" means the asset
is not done.

### 6.1 LOD route by class `[Sourced + proposal]`

Godot generates automatic mesh LODs on import for glTF scenes
(meshoptimizer, screen-coverage metric, default threshold 1 px,
per-node `lod_bias`) `[Sourced]`. Hand-made `_LOD1` meshes inside a
GLB are **not** treated as LODs — they arrive as extra stacked
nodes; artist LODs use visibility ranges (HLOD) instead
`[Sourced]`.

| Class | Route |
|---|---|
| Clutter / small props | No LOD meshes; `visibility_range` hide beyond gameplay distance, hard switch (fade off) on mobile |
| Standard/hero props, kit, houses | Import Generate LODs ON; verify no silhouette break/pop at gameplay zoom (iso distance is fairly constant — popping means threshold wrong, not model wrong) |
| Characters/enemies | Generate LODs only after skinned-mesh proof (auto-LOD can break skinned meshes `[Sourced]`); else hand LOD1 ≈50%, LOD2 ≈25% via visibility ranges. Build LODs only after LOD0 is final |
| Repeated scatter (trees/rocks/fence/crystals) | Chunked MultiMesh per area/LOD band + tight AABB; MultiMesh draws all instances at one LOD and culls as a whole, so chunk spatially `[Sourced, local 28]` |
| Distant clusters / HLOD | Near detailed → far merged proxy → culled, visibility begin/end + margins, fade Disabled (alpha fade forces transparent cost) `[local 28]` |
| GridMap kit | Materials in mesh slots (node materials ignored); cell size + lightmap settings set **before** MeshLibrary conversion `[Sourced, local 01]` |

Tuning knobs: project `mesh_lod_threshold` (higher = lower detail
sooner; 0 = off), per-node `lod_bias` (>1 keeps detail longer)
`[Sourced]`. Record non-default values in the manifest.

### 6.2 Collision route by class

Prefer simple authored shapes (box/capsule/cylinder/convex/ramp)
over trimesh for anything Elyra/enemies touch repeatedly; trimesh
is accurate but slow and snag-prone `[Sourced, local 01]`.

| Need | Route |
|---|---|
| No blocking (small clutter, dressing) | No collision. Cheapest correct answer |
| Static prop that blocks (well, stall, crate) | Low-poly proxy mesh named `…-convcolonly` (convex, invisible) or wrapper `StaticBody3D` + primitive shapes |
| Level geometry (walls/floors/terrain chunk) | `-colonly` trimesh proxy of walkable/blocking surfaces only, or `-col` if mesh itself is the level geometry |
| Stairs | Smooth ramp box collider, never per-step; test climb with Elyra capsule + `floor_snap_length` |
| Door/gate/animated | Wrapper scene shapes on the moving part; hinge pivot |
| Character/enemy | Capsule in wrapper `CharacterBody3D`; no mesh collision suffix |
| Interactable/trigger | `Area3D` in wrapper, layer/mask from the written layer table (`01` §6) |
| Navmesh / occluder helpers | `-navmesh`, `-occ`/`-occonly` only where profiled useful; occlusion culling pays mainly in dense town/interiors, per-area toggle `[local 28]` |
| Dynamic/rigid props | `-rigid` (convex) only if physics gameplay needs it; dynamic trimesh is banned |

Suffix mechanics `[Sourced]`: suffix on the Blender **object/node
name**; importer strips it (body may share the visual name — name
proxies distinctly, e.g. `well_collision-convcolonly`);
`-colonly` with Blender empties does not work for glTF — use
low-poly meshes; Import dock name/node-type suffix toggles must
stay ON or hints silently stop applying (validator checks §8).
Invisible blockers only where visuals already imply blocking.

## 7. Export → optimise → import

### 7.1 Blender export preset (scripted, versioned — artists don't hand-tweak) `[local 28]`

```text
Format: glTF Binary (.glb)        +Y Up: ON
Apply Modifiers: ON               Materials: Export
Compression (Draco): OFF          Selected Objects: ON (EXPORT only)
UVs + Normals: ON                 Tangents: only if normal maps used
Vertex Colors: ON if authored     Custom Properties: only if manifest needs extras
Characters: Export Deformation Bones Only ON, leaf bones OFF,
            bone influences ≤4, rest pose, Actions/NLA mode
Cameras/lights: OFF unless the asset is a light rig by design
```

What does not survive glTF — bake/convert first: procedural
textures/node graphs, Geometry Nodes, curves/text/metaballs as-is,
physics, drivers/constraints as-is, layered materials
`[local 12]`. Remember Export Settings in the `.blend` so the
preset travels with the source `[Sourced]`.

### 7.2 Optimisation tools: allowed / banned (the gltfpack limits)

NOT INSTALLED locally (historical claim `[local 22]`): gltfpack 1.3, glTF Transform CLI 4.5.1. Both are
web-first tools whose defaults produce files Godot refuses. The
rules below override any generic "optimize" advice.

**Banned for engine-bound GLBs** (until a Blazium 0.9.149 smoke test
proves otherwise, recorded here):

| Banned | Why |
|---|---|
| Blender Draco compression ON | `KHR_draco_mesh_compression` refused `[Sourced]` |
| gltfpack `-c` / `-cc` / `-cz` / `-cf` | `EXT_`/`KHR_meshopt_compression` refused `[Sourced]` |
| gltfpack default quantization; glTF Transform `quantize`, `optimize --compress quantize/draco/meshopt` | Required `KHR_mesh_quantization` refused `[Sourced §14.3]` — this corrects `22`'s "quantize-only is safest fallback" |
| gltfpack `-tc`/`-tu` (KTX2/Basis), `-tw` (WebP); glTF Transform `etc1s/uastc/webp/avif` | KTX2/Basis import is claimed `[local 22]` but unproven in Blazium + palette-shift risk for pixel art; WebP/AVIF texture extensions unproven. Status `NOT RUN`, not assumed |
| gltfpack `-mi` / glTF Transform `instance` (GPU instancing extension) | Unproven in Blazium; use Godot MultiMesh instead |
| `gltf-transform optimize` with defaults | Default `--compress meshopt` + join/flatten/simplify chain destroys names/suffixes/skeletons silently |

**Allowed, with proof** (inspect before/after, re-validate, one-
asset import test):

```bash
# Inspect first — always. Meshes, materials, textures, extensions.
tools/gltf/node_modules/.bin/gltf-transform inspect asset.glb
tools/gltf/node_modules/.bin/gltf-transform validate asset.glb

# Safe cleanup passes (no compression extensions):
gltf-transform dedup  in.glb out.glb
gltf-transform prune  in.glb out.glb
gltf-transform weld   in.glb out.glb
gltf-transform join   in.glb out.glb   # static only; see warnings
gltf-transform resize in.glb out.glb --width 256 --height 256

# gltfpack ONLY in no-quantization, no-compression mode:
tools/bin/gltfpack -i in.glb -o out.glb -noq -kn -km -r report.json
# LOD copy simplification (never the only LOD0):
tools/bin/gltfpack -i in.glb -o lod1.glb -noq -kn -km -si 0.5 -slb
```

Warnings that bite:

- `-noq` "produces much larger glTF files with no extensions"
  `[local: gltfpack -h]` — that is the point. Size win then comes
  from merging/pruning/cache optimisation, not compression. Godot
  compresses meshes itself on import `[Sourced]`.
- Merging/joining/flattening **destroys**: collision suffix nodes,
  named sockets/parts scripts look up, per-part fade splits
  (roof/wall occlusion), animation targets, skeleton structure.
  Static props/kit: merge by material. Characters/rigged: never
  join/flatten skeleton; keep `-kn -km`, preserve animation, test
  import + anim `[local 22]`.
- Simplify (`-si`, `simplify --ratio`) only for LOD copies or
  proven over-budget statics; lock borders (`-slb`) on kit pieces
  or gaps open between neighbours; always capture-compare.
- Texture resize must respect texel density: shrinking a texture
  without shrinking its world coverage is density drift. Prefer
  fixing size at paint/export time (`04`).
- After any optimiser pass: extensions audit (§8 A-checks) +
  validator + headless import + capture. An optimiser output that
  has not re-imported is `NOT RUN`, however small it is.

### 7.3 Godot/Blazium import presets per class `[Proposal]`

Set in Import dock / Advanced Import Settings; stored in `.import`
sidecar (commit it). Prefer fixing source data over post-import
configuration `[Sourced]`. Use an `EditorScenePostImport` script
for repeatable enforcement (shared materials, Nearest filter,
visibility ranges) rather than hand-clicking 40 assets
`[Sourced]` — and version that script in `tools/asset_pipeline/`.

| Setting | Prop/kit | House/architecture | Character/enemy | Scatter/vegetation |
|---|---|---|---|---|
| Root type/name | Node3D / asset name | Node3D | Node3D (wrapper adds body) | Node3D |
| Apply Root Scale | ON (root 1,1,1) | ON | ON | ON |
| Generate LODs | ON (hero/standard), OFF clutter | ON | Only if skinned proof PASS | ON per chunk mesh |
| Create Shadow Meshes | Where useful | ON | ON | OFF small/far |
| Light Baking | Static Lightmaps if baked GI adopted | Static Lightmaps | OFF (dynamic) | OFF |
| Ensure Tangents | Only if normal maps | Only if normal maps | Only if normal maps | OFF |
| Materials | External shared (`mat_…`), Extract once | External shared | External shared | External shared |
| Embedded textures | Extract (shared atlas) over embedded copies | Extract | Extract | Extract |
| Name/node-type suffixes | ON | ON | ON | ON |
| Animation | — | — | FPS 30, loop flags, trim, remove immutable tracks | — |
| Wrapper scene | If script/light/interaction | If occlusion fade/interior | Always (body, capsule, sockets) | MultiMesh scene per chunk |

Texture import (extracted PNGs) `[Sourced + local 04/08]`:

- Project: `rendering/textures/vram_compression/import_etc2_astc=true`,
  `import_s3tc_bptc=false` (mobile-only). **Reimport after
  enabling** — the setting alone ships uncompressed textures; this
  is the most common false "we enabled compression" claim
  `[local 08]`.
- Per texture: mipmaps ON for 3D (distance shimmer control; +~33%
  memory `[Sourced]`), POT size, repeat only for tiling, clamp for
  atlas/unique.
- Compression per class `[local 04, proposal]`: test **Lossless**
  first for small palette/atlas textures (256² RGBA8 = 256 KB,
  ~341 KB with mips — tiny; block artifacts can shift palette
  colours), VRAM Compressed (ETC2/ASTC) for large tiling
  ground/wall and character atlases. Compare side-by-side for
  colour shift; lock per class, not per whim. Detect-3D auto-
  switching to VRAM Compressed must not silently override the
  pixel-atlas decision `[Sourced]`.
- Material filter: **Nearest-with-mipmaps** starting proposal vs
  plain Nearest, decided once by moving-camera phone capture, then
  one standard for all pixel materials `[local 04, verify]`.
  3D materials do not inherit the canvas default — set per material
  / post-import pass and validator-check it.

### 7.4 Wrapper / inherited scenes

Imported GLB is read-only; customise via (in preference order):
fix in Blender → import options/suffixes → inherited scene (added
nodes/property overrides survive reimport; overrides on renamed/
deleted nodes are lost) → post-import script `[Sourced]`. Gameplay
nodes (collision shapes beyond suffixes, scripts, lights, shard
sockets, occlusion triggers, Area3D) live in the wrapper, never in
the imported scene. GridMap/MeshLibrary items: material in mesh
slot, ≤1 StaticBody3D, ≤1 NavigationRegion3D per item
`[Sourced, local 01]`.

## 8. Automated validation

Three layers, cheapest first. Each check has an ID, a severity
(`FAIL` blocks level entry; `WARN` needs a recorded waiver), and
evidence (report file/line). The validator is a proof claim:
independent rerun required (§11).

### 8.1 Layer A — Blender source audit (headless `bpy`) `[local 12]`

Run on the `.blend` before export; deterministic (same input →
same report). Skeleton pattern lives in `12` (headless rules:
`--background`, `--factory-startup`, `bpy.data` over `bpy.ops`,
`--python-exit-code`).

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
| A10 | Characters: ≤4 influences, deform bones named per profile, rest pose, actions stashed, loop names | FAIL |
| A11 | Collision proxy present iff brief requires; proxy tris « render tris | FAIL |
| A12 | REF/HIGH/cutter collections excluded from EXPORT selection | FAIL |

### 8.2 Layer B — GLB file audit (no engine)

Tools: `gltf-transform inspect/validate` (validate runs the
official Khronos validator; exits nonzero on errors `[Sourced]`),
plus a small own script parsing the GLB JSON chunk for Eclipsia
rules the spec validator cannot know. Khronos glTF-Validator CLI
is an optional cross-check (not installed; install on ticket per
`22` policy) `[local 22]`.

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

Known-bad fixtures: keep 3 tiny GLBs (Draco-compressed, quantized,
over-budget) and assert the validator FAILs them; a validator that
has never failed anything is unproven `[Proposal, after sourced
CI practice §14.5]`.

### 8.3 Layer C — Headless Blazium import + scene walk

Extends the `tools/verify.sh` gate in `40` (import stage + log
grep + count floors). Headless import PASS is not rendered proof
`[local role 11]`.

```bash
# Import everything; unexpected ERROR/WARNING lines fail (allowlist reviewed)
timeout 300 blazium --headless --path . --import 2>&1 | tee build/logs/import.log
# Then a SceneTree script loads each manifest asset and asserts:
#  - scene loads, root name/type as contracted, scale 1,1,1
#  - MeshInstance3D count, surface count, material names = shared mat_*
#  - material texture_filter = locked Nearest standard; cull mode correct
#  - collision bodies/shapes exist iff brief requires; layers from table
#  - AABB size vs brief; front direction (+Z) probe for characters/props
#  - animation clips present, loop flags, length > 0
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

Silhouette readability, palette/value separation (greyscale +
25%-shrink tests, `30`), texel-size match beside reference pieces,
shading smears, collision feel (walked, stairs climbed), animation
deformation, night readability, repetition/kit look. These need
captures + eyes. Automation narrows the question; it never
answers "does this look like Eclipsia" — that is Neonyne's verdict
on work that already passed maker checks `[local 30]`.

## 9. Worked examples

### 9.1 Well (hero prop, reference piece) `[local 03/22]`

Brief: `prop_briar_well`, hero class, 800–2,000 tris, 1–2
materials, 256² unique/atlas, 64 px/m [superseded → 128 px/m town] candidate, footprint ~1.6 m,
pivot base centre, collision convex proxy, import LODs ON.
Recipe: 12-sided stone ring (outer/inner wall, rim annulus, delete
unseen bottom), two posts, 8-sided crank cylinder, pitched roof
two slabs + ridge, rope thin cylinder, tapered 8-sided bucket;
stone courses from texture + protruding rim stones; interior dark
disc, not modelled depth.

Pipeline lessons from the existing well v2 `[local 22]`: 1.41 MB
GLB with 276 meshes / 28k upload verts means the model was built
from many small objects — draw calls, not tris, were the cost.
gltfpack `-kn -km` → 919 KB and glTF Transform quantize+512
textures → 879 KB were **size proofs only**: the quantized output
is now known engine-unsafe (§7.2), and neither number proves
import, look, or FPS. Correct route: merge static parts by
material in Blender (or `-noq -kn -km` gltfpack), one shared
`mat_briar_stone_wood` atlas material + optional emissive-free
second material, `well_collision-convcolonly` cylinder-ish proxy,
re-run Layers A–C, capture beside Elyra day/night. Gate status
until that rerun: import/look/device = `NOT RUN`.

### 9.2 House (kit-assembled) `[local 01/03, proposal numbers]`

Brief: `kit_briar_wall_plain_2m`, `…_wall_window_2m`,
`…_wall_door_2m`, `…_corner_1m`, `…_roof_straight_2m`,
`…_roof_gable_2m`, `…_floor_2m`, chimney/porch/trim pieces; each
100–500 tris, 1 shared trim material, 256² trim sheet at locked
density, 2 m module / 3 m storey / door ≥1.2 m, one roof pitch,
one wall thickness. Assembled house total 1,500–4,000 tris, 1–2
materials. Roof + front-wall stub are separate fade-ready pieces
(occlusion, `01` §7) — therefore **never join the whole house into
one mesh** unless fade is redesigned; joining is exactly the
optimisation that breaks the feature. Collision: wall/floor
`-colonly` proxies or GridMap item collision; doorway tested with
Elyra capsule; navmesh rebaked after layout change. Anti-grid:
rotate/flip variants, roof height/colour variation within
heraldry palette, functional prop clusters, focal plaza — a town
of identical GridMap houses is the rejected flat/grid look
`[Canon]`. Validator extras: kit snap test assembly (no
gaps/overlaps/manual offsets), trim-strip UV alignment, variant
pieces share footprint/pivot/UV layout with base piece.

### 9.3 Character (Elyra) — pipeline notes only

Craft in `02/05/31`; pipeline contract: `char_elyra.glb`, 8–12k
tris, deform-bones-only export, ≤4 influences, T-pose rest,
`<Clip>_loop` naming, wrapper `CharacterBody3D` + capsule +
shard sockets, shards separate shared mesh/material pooled (never
instantiate/free per attack `[local 01]`), identity lock C
Battlefield Wanderer hood-off `[Canon]` — identity changes are an
owner gate, pipeline never "fixes" identity. Auto-LOD on skinned
mesh and texture density tier are `[Verify]` (§4.3/§6.1) before
cast-wide production.

## 10. Manifest, provenance, versioning

Every production asset gets a manifest entry (JSON, schema in
`tools/asset_pipeline/`); the validator checks manifest ↔ files
both ways (no orphan GLB, no missing source). Licence provenance
records are kept labelled historical and never deleted in cleanups
`[Canon master ruling]`.

```json
{
  "id": "prop_briar_well",
  "class": "hero_prop",
  "source_blend": "assets/props/briar/prop_briar_well.blend",
  "glb": "assets/props/briar/prop_briar_well.glb",
  "wrapper": "scenes/props/prop_briar_well.tscn",
  "dimensions_m": [1.6, 2.4, 1.6],
  "pivot": "base_center",
  "tris_lod0": 0, "materials": ["mat_briar_stone_wood"],
  "textures": [{"file": "tex_briar_well_256.png", "size": [256, 256],
                "density_px_per_m": 64, "filter": "nearest_mipmap",
                "compression": "lossless"}],
  "collision": "convcolonly_proxy",
  "lod": "import_generate",
  "palette": "briarford_palette_v1",
  "provenance": {"origin": "original", "licence": "project",
                 "source_url": null, "author": "agent", "date": "2026-12-27"},
  "gates": {"A": "NOT RUN", "B": "NOT RUN", "C": "NOT RUN",
            "capture": "NOT RUN", "device": "NOT RUN"},
  "waivers": []
}
```

- CC0/free material only if theme-fit, recoloured/reworked, and
  logged with source URL + licence per asset; "free" ≠ CC0
  `[Canon, local 03/04]`. Paid/signup assets/tools need explicit
  Neonyne exception.
- Record budgets **actually hit**, tool versions (Blender, gltfpack,
  glTF Transform, Blazium), export preset version, and optimiser
  command line if any. Reproducibility = same source + same preset
  → same counts.
- Status vocabulary: `blockout / candidate / production`. No
  separate art-QC "final" gate `[Canon]`; `production` means maker
  checks + technical validation passed and the asset is placeable.
  Neonyne look verdict can demote any asset back to candidate.

## 11. QA gates PASS / FAIL / NOT RUN / BLOCKED

Definitions (honest reporting, roles 11/12):

- **PASS** — check ran on the current tree/files, evidence recorded
  (report path, capture, counts). Old PASS on old files = NOT RUN.
- **FAIL** — check ran and breached; asset does not enter a level
  until fixed or waived in writing by coordinator (waiver recorded
  in manifest; identity/publish/spend waivers are Neonyne gates).
- **NOT RUN** — check not executed. First-class result, never
  omitted, never upgraded by optimism. Headless PASS ≠ rendered
  PASS ≠ device PASS.
- **BLOCKED** — cannot run; state blocker + owner + what unblocks
  (missing tool, undecided density lock, no device). BLOCKED is
  not a softer FAIL and not a PASS.

| Gate | Content | Owner / checker |
|---|---|---|
| G0 Brief | Class, budget, pivot, density tier, collision/LOD plan, palette/wear, references | Maker writes; coordinator accepts |
| G1 Source audit | Layer A (§8.1) | Maker runs; independent rerun for production |
| G2 GLB audit | Layer B (§8.2) incl. extensions ban | Independent (proof claim) |
| G3 Import | Layer C (§8.3) headless + structure | Independent (proof claim) |
| G4 Capture/look | Gameplay camera day/night, phone aspect, line-up vs Elyra/well, greyscale/25% tests | Maker captures; Neonyne look verdict where identity/appeal is in question |
| G5 Collision/nav walk | Walk around/into, stairs climb, doorway, nav route, occlusion behind/inside | Maker + independent spot-check |
| G6 Scene budget | Worst-view counters in test scene (§5.2) | Performance role; TEST/QC verifies claim |
| G7 Device proof | Android build on POCO X6 Pro (+ weaker device when available): FPS/frame time, draw calls, VRAM, thermal soak, touch | Performance prepares; Neonyne device/listening verdict gate where it applies `[Canon]` |

Batch rule: gates are per asset; a batch report lists every asset's
gate table. One green asset does not green its 39 siblings.

## 12. Checklists (copy into tickets)

### 12.1 Maker — per asset

- [ ] Brief (G0) written; budget row + pivot + density + collision/LOD decided
- [ ] Model clean (§4.2); silhouette reads at gameplay zoom beside Elyra + well
- [ ] UV checker + density + padding/dilation; palette-locked pixel texture, Closest
- [ ] Materials shared `mat_…`, culling on/whitelisted, no stray maps, alpha deliberate
- [ ] Collision proxy/suffix or wrapper shapes; LOD route set
- [ ] Named per §3; exported with preset (§7.1); source + textures kept
- [ ] Optimiser only if inspect shows a problem; allowed commands only (§7.2)
- [ ] Layers A/B run; numbers recorded in manifest (actuals, not targets)
- [ ] Import preset applied; `.import` present; wrapper if gameplay nodes needed
- [ ] Capture day/night/phone aspect; collision walked; gates table filled honestly

### 12.2 Independent checker — per asset/batch

- [ ] Rerun Layer B + C from clean state (no `.godot/` cache trust); counts match manifest
- [ ] Extensions ban verified in file, not from maker's claim
- [ ] Spot-check scale/pivot/facing/material filter/collision in-engine
- [ ] Capture reviewed against reference pieces (texel, value, palette family)
- [ ] Waivers explicit; NOT RUN/BLOCKED carried into digest, not hidden
- [ ] Known-bad fixtures still FAIL the validator (validator itself proven)

### 12.3 Kit / batch intake

- [ ] One-asset proof PASS before batch; kit snap test assembly built
- [ ] One trim/atlas + one shared material; every piece at locked density
- [ ] Variants share footprint/pivot/UV; repetition breakers available
- [ ] Test street/plaza counters measured; MultiMesh/GridMap used for repeats
- [ ] Manifest complete for every piece; provenance logged; no placeholders shipped

### 12.4 Release/milestone asset audit

- [ ] Clean-room verify (fresh worktree, no `.godot/`) import + validator + count floors (`40`)
- [ ] Worst-view device proof current on frozen tree; thermal soak recorded
- [ ] Texture compression actually reimported (spot-check `.import` + VRAM counters)
- [ ] No banned extensions in any shipped GLB (full-tree Layer B scan)
- [ ] APK/AAB size + asset size deltas reported; publish still needs Neonyne go

## 13. Anti-patterns (instant review flags)

- **Web-optimiser defaults on engine files** — Draco/meshopt/
  quantize/KTX2/WebP output dropped into the project; import fails
  or, worse, silently empties. (§7.2)
- **"Quantize-only is safe"** — false for Godot; required
  `KHR_mesh_quantization` is refused. Corrects `22`.
- **Direct `.blend` as team pipeline** — every machine/CI needs
  Blender; slower, unreproducible. Ship GLB. `[Sourced]`
- **Editing the imported scene** — reimport wipes it. Wrapper/
  inherited/post-import script instead.
- **Node materials on MeshLibrary items** — ignored; material in
  mesh slot.
- **Unique material/texture per prop** — draw-call and bind spam;
  shared atlas/trim/master materials.
- **Density drift / hero-density exceptions** — mismatched texels
  read as different games.
- **One Linear step** — Blender Closest but engine Linear (or JPEG,
  bilinear scale) blurs the pixel look.
- **Tiling inside atlas, tight islands without dilation** — whole-
  atlas repeat; mip bleed fringes at distance.
- **Trimesh collision everywhere; per-step stair collision;
  invisible walls in open-looking space.**
- **Joining away features** — merged house breaks roof fade;
  flattened character breaks skeleton/sockets; merged kit breaks
  variants. Optimisation must know the feature list.
- ** `_LOD1` meshes stacked in GLB** expecting engine LOD — extra
  drawn nodes. Import LODs or visibility-range HLOD.
- **Scale fudges in scenes** (0.01× node to fix Blender units) —
  breaks collision/nav/lightmap assumptions. Fix in Blender.
- **Batch first, proof later** — 40 assets, one shared error.
- **File-size FPS claims** — smaller GLB ≠ faster frame; counters +
  device or it is NOT RUN.
- **Compression enabled, never reimported** — uncompressed textures
  ship while the ticket claims ASTC.
- **Shared-material mutation for fades/flashes** — whole street/
  enemy group changes. Unique instance or shader uniform `[local 01]`.
- **Placeholder promoted by silence** — blockout left in shipped
  scene; label, replace, delete.

## 14. Sources

Own wording throughout. Sourced claims cite the subsection;
Eclipsia proposals are labelled and not attributed to sources.
Existing playbooks consulted: `README, 01, 02, 03, 04, 12, 22, 28,
30, 40` and roles `05, 06, 07, 11, 12, 17` (Scout gap: this file).

### 14.1 Godot import contract, suffixes, inherited scenes, post-import
- https://www.zachsimms.com/3d/export/godot/
- https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html
- https://propsmith.app/guides/import-glb-godot
- https://app.cinevva.com/guides/blender-to-godot-export-checklist

### 14.2 Blender glTF exporter (Principled, culling, apply modifiers)
- https://docs.blender.org/manual/fr/2.80/addons/io_scene_gltf2.html
- https://aztech3d.com/en/guides/blender-to-godot-gltf/

### 14.3 Banned extensions: Draco / meshopt / quantization refused by Godot
- https://www.zachsimms.com/3d/export/godot/
- https://games.geo.bg/assets/guides/godot-import-glb
- https://games.geo.bg/assets/questions/godot-glb-required-extension-not-supported
- Counter-claim rejected as unreliable SEO: a marketplace guide
  claiming native Godot Draco support contradicts Godot-facing
  guides above and local file `22`; do not follow it.

### 14.4 gltfpack / glTF Transform behaviour and limits
- https://meshoptimizer.org/gltf/
- https://raw.githubusercontent.com/zeux/meshoptimizer/b2330430776a95a1545f03fc7bf16927f8cadc59/gltf/README.md
- Local: `tools/bin/gltfpack -h` (v1.3, `-noq` wording),
  `gltf-transform --help` (v4.5.1 command list), workflow `22`
  well-v2 measurements.

### 14.5 Validation / CI gates (Khronos validator, budgets, fixtures)
- https://raw.githubusercontent.com/emackey/glTF-Validator/main/README.md
- https://docs.mint.gg/guides/automated-3d-asset-qa-pipelines-gltf-transform-cli-budgets-and-ci-guide
- https://www.3d-geospatial.com/digital-twin-troubleshooting-and-reliability/data-validation-and-qa-gates/validating-gltf-assets-with-the-khronos-validator/

### 14.6 Mobile budgets, LOD, atlases (calibration, not targets)
- https://gen3dly.com/blogs/mobile-game-asset-optimization
- https://gameassetly.com/optimize-3d-assets-for-mobile-games/
- https://wandy3d.ai/blog/optimize-3d-models-for-mobile-games
- https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html
- https://appliedmanifold.com/mesh/lod-godot/

### 14.15 Tris/wireframe/triage (2026-12-28 expansion)
- Mobile character/prop tri calibration + edge-flow/pole rules:
  bitsoulhosting character topology guide; bevelfish Blender character
  guide (mobile 3k–10k). Calibration only; §5.1 rows govern.
- Draw calls/micro-tri quad overdraw, LOD ratios/screen thresholds:
  Mint LOD/draw-call guide (docs.mint.gg). Vendor guide, numbers
  cross-checked against §5.2, not adopted wholesale.
- Six-sign wireframe inspection: meshy.cn good-topology page
  (vendor disclosure noted; signs adapted, generation pitch ignored).
- Decimate vs retopology measured: 3dgene.ai retopology-vs-decimation;
  voyager.so AI retopology; creatuneagency polycount reduction.
  Static=decimate, deforming=retopo+bake; merge verts first.
- Godot LOD/meshoptimizer/primitives monitor: Godot docs internal
  rendering architecture; appliedmanifold Godot polycount guide.

### 14.16 Polygon distribution (2026-12-28 expansion)
- Density uneven by camera/deformation (face/hands more, back/
  lower legs less), silhouette consciously distributed:
  https://truetech.dev/games-development/services/3d-modeling
- Face ~3× body density, head/hands/body calibration, loops are
  the budget: https://raw.githubusercontent.com/scenario-labs/skills/HEAD/skills/dcc/blender/scenario-blender-retopology/SKILL.md
- Curvature-adaptive density, silhouette over interior, judge at
  screen size: https://academy.aukimi.com/courses/2-rebuild-clean-topology-with-retopo ·
  https://www.lowpoly3d.com/en/blog/low-poly-polygon-budgets-mobile-webgl-console
- Scene-envelope allocation by system, copies/role/screen size,
  vertex cost: https://www.messypoly.com/learn/polygon-budgets-mobile-games
- Micro-tri screen-area waste, LOD cut flat first/keep silhouette:
  https://github.com/ryanjbrant/xrai/blob/HEAD/KnowledgeBase/_UNITY_3D_ART_OPTIMIZATION_MOBILE.md ·
  https://gameassetly.com/optimize-3d-assets-for-mobile-games/
- Percentages in §5.7 are Eclipsia proposals derived from the
  above + iso camera maths, not quoted industry standards.

### 14.7 Texture import: ETC2/ASTC, mipmaps, Detect 3D
- https://docs.godotengine.org/cs/4.x/_sources/tutorials/assets_pipeline/importing_images.rst.txt
- https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html

### 14.8 Naming / modular kit / manifest practice (adapted, own wording)
- https://santantonio.sytes.net/davide/blender-stack/src/commit/3708cc1da42bec211e411077bb19f8eeb0ad431a/.claude/skills/blender-image-to-3d/references/delivery-and-acceptance.md
- https://bitsoulhosting.com/marketplace/blog/modular-prop-kit-design-blender-game-environment-assets

## 15. Open decisions / verifications (do not assume)

1. Texel density lock 32 vs 64 vs 128 px/m + character tier
   (§4.3). Decider: well/stairs/Elyra line-up capture, phone frame.
2. Nearest vs Nearest-with-mipmaps single standard (§7.3).
   Decider: moving-camera capture.
3. Material name case convention `mat_…` vs `MAT_…` (§3.1) +
   external-material override proof in Blazium.
4. Blazium 0.9.149 smoke tests: banned-extension refusal,
   `-noq` gltfpack output import, KTX2/Basis import, suffix
   handling, auto-LOD on skinned Elyra. Each recorded PASS/FAIL
   here before the corresponding ban/allowance changes.
5. Lossless vs VRAM-compressed per texture class (§7.3) with
   palette-shift comparison captures.
6. Draw-call/primitives device proof against BOUNDARIES authoritative
   table (≤120 / >150 / >300; primitives ≤750k) from Briarford plaza
   device counters (§5.2) — reconciliation done 2026-12-28, proof NOT RUN.
7. Validator implementation ticket: Layer A `bpy` audit + Layer B
   JSON-chunk checker + Layer C scene-walk script + known-bad
   fixtures, wired into `tools/verify.sh` (`40`). Until built,
   Layers A–C are checklists, and automated-validation status is
   `NOT RUN` — this playbook does not claim the tooling exists.
8. Camera pitch lock (`01`) — affects every capture gate above.

## 16. Model QC deep dive (expanded 2026-12-27)

Researched in 3 parallel tracks (geometry/rig/animation ·
UV/texture/material/performance · visual/contextual) and stored
here because **41 owns model validation**; `58` owns the QC
decision system (severity policy, verdicts, escapes), `03/12`
own modelling craft (how to fix), `54` texture craft, `52`
rendering budgets, `43` occlusion, `60` collision behaviour.
This section is the **defect catalogue + detection method +
evidence** for models. It does not restate budgets (§5) or
gates G0–G7 (§11); it deepens what each gate actually checks.
All thresholds are `[Proposal]` starting values to calibrate on
the first real Briarford assets — none is a measured Eclipsia
result yet, and every gate below is `NOT RUN` until the
validator/harness exists (§15.7).

### 16.1 Three kinds of model QC (reconciles no-art-QC-gate)

`[Canon]` No art-QC gate: maker checks + Neonyne look verdict.
`[Canon]` Code makers never self-QC. Both hold if QC is split:

1. **Objective correctness (automated, deterministic)** — spec
   violations, NaN, unweighted verts, negative scale, illegal
   collision type, wrong pivot class. A script reporting these
   is a compiler error, not a taste gate. Maker runs, fixes,
   re-runs. Independent rerun still required for production
   proof claims (§0.6) — that checks the *claim*, not the art.
2. **Measured quality (automated measurement, threshold set
   once)** — degenerate %, flipped %, UV stretch, texel
   variance, LOD silhouette delta, foot-slide distance. The
   tool measures; the threshold is studio config owned via
   `58`, versioned, not re-judged per asset.
3. **Look verdict (judged)** — silhouette, proportions, bevel
   readability, shading beauty, deformation believability.
   Maker self-check against reference → Neonyne verdict.
   No independent art-QC person is inserted here.

The validator script itself is **code**: independent code QC
applies to it, and its known-bad fixtures (§8.2) plus the
seeded-defect set (§16.10) prove it can fail. The model is
art; the checker is code. A valid file can still look wrong —
Khronos validation reports Errors/Warnings/Info/Hints about
spec conformance, never intent `[Sourced §16.12]`.

**Severity mapping `[Proposal, 58 adopts/amends]`:** S0
blocker (crash, invisible mesh, fall-through, unweighted
verts, NaN, wrong bounds/culling, illegal collision, broken
import — fix before scene entry); S1 major (visible/gameplay
impact at gameplay camera — fix before Neonyne look verdict,
so the verdict is about art, not bugs); S2 minor (close
inspection only — fix if cheap, else recorded, Neonyne may
accept); Info (measurements + declared-intent exceptions —
recorded, never blocking). Severity keys on **proportion +
context**, not raw count: one flipped face on Elyra's face
outweighs 100 degenerate tris inside a closed rock. Declared
intent downgrades to Info, never deletes the record — a later
maker must be able to tell design from accident.

**Check the export, not only the source.** Triangulation, axis
conversion (Blender Z-up → engine Y-up), tangent generation
and LOD generation all happen after Blender. QC that only
inspects the `.blend` misses exactly the failures players see.
Every automated check below states which artefact it runs on:
source / GLB / imported scene / in-engine capture.

### 16.2 Geometry defect catalogue (GEO)

Blender's 3D Print Toolbox + Mesh Analysis define the core
set: non-manifold edges (edge must connect exactly 2 faces),
bad contiguous edges, intersections, degenerate faces/edges,
distorted (non-flat) faces, thin geometry `[Sourced]`. Those
modes target 3D printing — adopt selectively, never
"watertight or fail" (see modular exception below).

| ID | Check | Detection | Severity `[Proposal]` |
|---|---|---|---|
| GEO-01 | Non-manifold edge (>2 faces) | Edge→face incidence, position-welded graph | S1; S0 on collision/LOD-source/skinned |
| GEO-02 | Bow-tie vertex (multiple face fans at one vertex) | Incident-face fan count | S1 — invisible in viewport, breaks simplification/normals |
| GEO-03 | Open boundary / hole | 1-face edges; loop count, length, hole-area % | Warn; S1 if hole area large or asset class is "closed". Intentional: foliage/cloth/hair cards, open containers, terrain skirts — class must declare `open_ok` |
| GEO-04 | Degenerate / zero-area triangle | Area < scale-aware epsilon, repeated index | Warn; S1 above ~1% or any on skinned/collision. glTF: geometry SHOULD NOT contain degenerates `[Sourced]` |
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

**Epsilon discipline:** state epsilons in metres, scaled to
asset size; report count **and** % so severity keys on
proportion. A fixed `1e-8` area threshold means different
things on a 0.1 m prop and a 30 m building.

**Modular-kit exception (load-bearing for Eclipsia).** Parts
assembled in-game legitimately intersect (beam into wall,
roof over gable). Demanding manifold everywhere fights the
art direction. Rule: **render meshes** — intersections/
internal faces = warning, fix only on visible artifact or
material budget waste; **collision, LOD-source, skinned and
bake-target meshes** — full severity, because downstream
algorithms actually break. **Z-fighting is never
intentional:** coincident same-facing surfaces are deleted or
offset ≥5 mm at iso view distance `[Proposal]` and verified
in-engine (mobile depth precision), not just in Blender.

**N-gons/triangulation:** engines draw triangles; a flat
convex n-gon on a static prop is harmless, concave can
fan-triangulate outside the face, non-planar shades by
whichever diagonal the importer picked, deforming n-gons
stretch unevenly `[Sourced]`. Rule: source may keep quads;
n-gons only flat/static/convex; export copy triangulated
with a fixed method (Beauty), and **that triangulated mesh**
is what gets validated, LOD'd and baked — editor, baker and
engine must see identical triangles. Automated: n-gon count
by class; post-export tri count = expectation (n-gon → n−2).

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

glTF requires normalized normals/tangents; absent tangents
are MikkTSpace-generated and can differ from authoring
intent, causing seam shading differences `[Sourced]`.
**Evidence standard:** hero/character assets get a neutral-
grey, single-key-light in-engine capture at gameplay iso
angle + one 3/4 view. Normal problems hide under textured
multi-light beauty shots; they show immediately on grey.
At 64 px/m [superseded → 128 px/m town] one texel ≈ 1.56 cm — shading detail finer than
~1 texel fights the pixel texture and shimmers; prefer
form-level shading (bevels, weighted normals on large
faces) over micro normal detail `[Proposal]`.

**Bevel/silhouette:** real edges catch highlights; razor
edges read as fake `[Sourced]`. Proposed tiers at 64 px/m [superseded → 128 px/m town]:
primary 20–40 mm, secondary 10–20 mm, micro 5–10 mm hero
only (narrower than ~8 mm is sub-texel and mostly aliases).
QC points: ≤3 tiers per asset; **same family = same tiers**
(mixed bevel widths across a kit read as different games
faster than low poly counts); bevels create no degenerate/
non-manifold corners (GEO-04/13); flat-black silhouette
capture at gameplay angle, min/max zoom, phone resolution —
unrecognisable as silhouette = detail will not save it.
Declared no-bevel exceptions: crystal shards, blades,
intentionally sharp stylised forms.

### 16.4 Scale, pivot, transforms (XFM)

| ID | Check | Severity |
|---|---|---|
| XFM-01 | Dimensions (m) match brief AABB ±1–2% `[Proposal]` | S1 — wrong scale breaks clearances |
| XFM-02 | Scale (1,1,1), rotation applied or declared, **no negative scale** anywhere (flips winding/normals) | S1; negative S0/S1 |
| XFM-03 | Pivot class declared + verified vs AABB: `ground` bottom-centre / `hinge` / `centre` / `grip` / `grid-corner` / `root` | S1 |
| XFM-04 | Forward/up correct after export; base/feet at y=0 | S1 |
| XFM-05 | Origin not absurdly offset (precision, culling bounds) | Warn |
| XFM-06 | Declared POSITION bounds = actual data (validator min/max mismatch) | S0 — wrong bounds = wrong frustum culling = vanishing meshes `[Sourced]` |

Run XFM on the **exported file in engine space**, not only
Blender — axis conversion is where sign/forward errors
enter. One harness ("spawn at origin, measure AABB,
screenshot") covers XFM-01/03/04/06 for every asset.
Unapplied scale also distorts bevel/solidify (local-space
modifiers) `[Sourced]` — another reason XFM-02 blocks.

### 16.5 UV, texture, material QC (UV/TEX/MAT)

Derived screen maths `[Proposal, from P0 locks]`: 12 m
ortho on 1080 px-high display ≈ 90 screen px/m; 64 px/m [superseded → 128 px/m town]
texture magnifies ~1.4× on vertical surfaces (mip 0, chunky
Nearest — intended pixel look; QC must not flag
"magnified"). Ground receding axis foreshortens ~0.577×
(pitch −35.264°), anisotropy ≈1.73:1, mip ≈0.3 on flat
ground → ground shimmer/softening along receding axis
during pan even when walls are crisp. **Capture must
include a slow diagonal pan over ground**, not only statics.
Nearest-with-mipmaps blends nearest 2 mips; nearest-mip
filtering pops bands on ground `[Sourced]` — project
decision (52), tested once, not per asset.

**UV checks:**
- **Overlap:** UV0 overlap/mirroring legitimate for declared
  symmetry/stack groups (doubles density); UV2/lightmap
  overlap forbidden; undeclared overlap >0.1% used texels =
  FAIL; overlap across different materials = FAIL always.
  Rasterize UV tris at texture resolution to measure.
- **Stretch:** per-triangle Jacobian anisotropy σmax/σmin;
  proposed visible-surface median ≤1.15, p95 ≤1.5, max ≤2.0;
  report **area-weighted** % above 1.5 (tri-count weighting
  is gameable). Declared exceptions: poles, caps, undersides.
- **Texel density:** per-triangle px/m vs 64 target; hero/
  character visible area ±10% (58–70), props/buildings ±20%
  (51–77) `[Proposal]`; report median/p10/p90 + % area
  outside band, and compare against **kit median** —
  variance between neighbouring props is what players see.
  Industry hero densities (~1024 px/m) do not apply; the QC
  value is consistency, not sharpness.
- **Seams:** every hard edge needs a UV seam or bakers blend
  opposing normals across border texels `[Sourced]`. Auto:
  hard edges without UV split (warn list); seam colour
  discontinuity sampled both sides after dilation+compression
  at mip 0 and mip 2; seam length on iso-visible surfaces.
  Judged: seam placement on the two iso-visible building
  sides + character front — metrics can't judge "seam down
  the nose."
- **Mirrored UV + normal maps:** mirroring flips winding;
  tangent.w must flip sign and seam verts split, or w
  interpolates through 0 → dark centreline `[Sourced]`.
  Baker/engine same tangent basis (MikkTSpace); normal map
  OpenGL +Y (DirectX −Y inverts bevels in Godot). Capture:
  symmetric asset, raking light, iso camera — inverted
  mirrored half = FAIL. If pixel style uses no normal maps,
  tangents are dead weight: disable ensure-tangents for
  those classes, flag stray TANGENT attributes.
- **UDIM = FAIL.** glTF 2.0 has no UDIM; Blender exporter
  splits tiles into multiple images/materials, silently
  multiplying draw calls `[Sourced]`. UV outside 0–1 only
  for declared tiling materials (also: Godot mesh
  compression only compresses UVs inside 0–1). Atlas
  utilization ≥60% props / ≥50% characters `[Proposal]`,
  else texture is a size class too big.
- **Padding/bleed:** gutter sized for deepest mip sampled
  and **filled by dilation**; empty/black gutters bleed as
  dark seams `[Sourced]`. Eclipsia: Nearest has no bilinear
  tap at mip 0 — bleed comes from mip averaging + ASTC 4×4
  blocks straddling islands. Proposed: island separation
  ≥8 px, dilation ≥4 px/side, border ≥4 px, island origins
  snapped to 4 px multiples if ASTC. Report padding overhead
  % (small textures pay proportionally more — feeds atlas
  vs per-asset decision in 54). Auto bleed test: downsample
  to mip 2/3, seam-adjacent texels vs mip-0 edge colours.

**Texture checks:**
- **Compression trap:** Godot VRAM Compressed + High Quality
  = ASTC mobile; without High Quality = ETC2 — silent worst
  option for pixel art. QC reads `.import` and asserts the
  **pair**, not just the mode `[Sourced]`. Measured pixel-art
  damage: ETC2 changed 44.2% pixels by ≥16 levels, ASTC 4×4
  3.9% but still shifted palette + alpha fringe risk
  `[Sourced]`. Proposal: palette albedo ≤512 px → Lossless
  (512²+mips 1.33 MiB, palette-exact); ASTC HQ only large
  atlases >1024/terrain/non-palette maps; ETC2 never.
  Palette-exact assets: 0 changed pixels vs source. ASTC
  assets: report % pixels Δ>8/>16, max Δ, palette count
  before/after, alpha-threshold flips (FAIL >0.1% cutout
  edge pixels `[Proposal]`).
- **Mipmaps required** for all 3D textures (import flag
  assert); material filter = Nearest-with-mipmaps asserted
  on the material (project default Linear silently blurs
  pixel look). Shimmer test = pan capture frame-difference.
- **Alpha:** histogram opaque/transparent/intermediate;
  intermediate >2% covered texels = warn unless declared
  soft-alpha; transparent-texel RGB must be dilated edge
  colour (`fix_alpha_border` state checked); mip alpha
  erosion — coverage % per mip vs mip 0, drift >±10% by
  mip 2 = warn (foliage shrinking/thickening at zoom-out).
- **Basics:** POT dimensions; max size by class; colour
  space per role (albedo/emission sRGB, normal/ORM linear —
  invisible in file checks, assert import flags); duplicate
  textures by content hash = merge candidate; constant
  channels replaced by scalars; all-opaque RGBA flagged.

**Material/surface checks:** surfaces = draw calls (shadow/
depth passes multiply). Proposed: prop 1 surface/material
(max 2), kit piece ≤3, Elyra ≤4; duplicate materials
(identical parameter hash) across kit = FAIL until shared;
per-instance overrides on instanced kit pieces scanned
(break sharing + pipeline precompilation). **Variant
signature** = distinct (transparency, cull, normal on/off,
emission, vertex colour, skinning, blend shapes, shading)
combinations; proposed ≤12 signatures worst view; new
signature flagged for 52. ≤120 draw calls is the total-monitor
count incl. shadow/UI/VFX (BOUNDARIES table); report both
visible surfaces and monitor count; ratio exposes shadow/
prepass multiplication. Transparency: cutout = alpha
scissor never blend (blend slowest, no shadow casting,
unsortable; discard/alpha-test defeats tile-GPU early-Z —
minimise, split blend into own surface) `[Sourced]`.
Overdraw metrics: transparent screen-coverage ≤0.5× total,
no single transparent surface >10% screen unless VFX,
alpha-scissor card waste (transparent texel fraction) warn
>50% — fix with tighter card geometry `[Proposal]`.
Repeated identical props instanced/MultiMesh; >8 identical
non-instanced in worst view = warn.

### 16.6 LOD, collision, rig, animation QC

**LOD:** Godot auto-LOD (meshoptimizer, screen-coverage,
default 1 px threshold "perceptually lossless") "may
occasionally introduce rendering issues (especially in
skinned meshes)" `[Sourced]`. Ortho iso: distance doesn't
change screen size, only zoom does — most props sit at LOD0
permanently at fixed 12 m, so generation can cost import
time/size for little gain. Proposal: LODs ON large
buildings/terrain/multi-zoom assets; OFF small props +
skinned characters unless zoomed-out is a real gameplay
state; QC asserts import flag matches class. Failure modes:
pop (silhouette jump), threshold oscillation (needs
hysteresis margins), feature loss, UV swimming, shadow-LOD
mismatch — **test in motion** (zoom sweep frame strip),
static screenshots reveal none of it. Auto: tris per level,
silhouette-area + AABB delta between adjacent levels at
switch size, material/UV preservation, manual HLOD margins
non-zero. Collision never LODs with visuals unless designed.

**Collision (COL):** primitives > convex > compound >
multi-hull > static trimesh in cost; concave trimesh
static-only, hollow-shell tunnelling risk; separate
collision from visual (`-colonly`/`-convcolonly`)
`[Sourced]`; sizing heuristic ~5–15% render tris.
Checks: COL-01 exists iff gameplay requires (S0/S1);
COL-02 shape type legal for body (no concave dynamic, S0);
COL-03 collision vs visual AABB delta (invisible walls /
clip-through overhangs, S1); COL-04 openings preserved —
capsule-sweep doorway/arch test, convex hull must not fill
designed opening (S1); COL-05 floors/steps/ramps walkable
within controller limits, no trimesh micro-snags (S1);
COL-06 thickness vs fastest mover (dash/projectile
tunnelling, CCD where needed, S1); COL-07 backface policy
declared; COL-08 count/budget; COL-09 collision winding
outward, no degenerates (S1). Evidence: standard harness
scene per class — walk-around, doorway, step-up, slope,
drop, dash-into-wall + collision debug captures. Eyeballing
collision in Blender is how invisible walls ship. (Behaviour
ownership: `60`; this is asset-side acceptance.)

**Rig/skin (RIG):** ≤4 influences, weights sum 1, joints at
rotation pivots, consistent/mirrored bone roll, deform
bones only exported, transforms applied before binding
`[Sourced]`. Checks: RIG-01 every vert weighted, normalised
±ε, ≤4 influences, stray <0.01 pruned (zero-weight S0);
RIG-02 no control-bone weights, bone count budget; RIG-03
naming/.L/.R/hierarchy vs skeleton template, root at floor;
RIG-04 axes/roll + rest pose vs template; RIG-05 joint
placement (x-ray capture, judged); RIG-06 scale applied,
bind = rest (S0/S1); RIG-07 **stress-pose sheet** — fixed
named pose library (full bends, twist, shoulder, hip,
spine) captured at iso angle for every character:
volume loss, candy-wrapper, pinching, intersection, texture
stretch; RIG-08 weight-gradient smoothness (no single-vert
islands); RIG-09 accessories/cloth/hair/shards follow,
rigid parts 100% one bone; RIG-10 skinned LOD explicitly
approved + checked in motion.

**Animation (ANM):** ANM-01 metadata name/duration/fps/loop/
root-mode declared = file; ANM-02 loop seam pose+velocity
delta per bone below threshold; ANM-03 root motion: in-place
≈zero translation, root-motion travels declared distance;
ANM-04 foot slide: planted-foot world velocity ≈0, stride
vs gameplay speed; ANM-05 no undeclared bone-scale, no
quaternion flips; ANM-06 interpolation intentional, no
accidental linear/stepped; ANM-07 contacts without float/
penetration, COG over support; ANM-08 key-pose silhouette
at iso angle; ANM-09 blends in/out in-engine; ANM-10
gameplay timing markers (hit/i-frames/events/cancel windows)
aligned — animation is gameplay data; ANM-11 deformation +
clipping during clip; ANM-12 export/import diff (names,
channels, duration unchanged, S0/S1). ANM-02/03/04/05/12
fully automatable from exported data; 07/08/09/11 are
look-verdict frame-strip evidence.

**Skinning/shadow/memory cost QC:** max/average influences,
% verts >2 influences, bone count (proposed Elyra ≤64,
enemy ≤40), skinned verts × avg influences cost score,
blend-shape count/memory; report skinned tris separately
from static in worst-view budget (skinned again in shadow
pass). Shadow: casting surfaces/tris, double-sided casters
declared only, alpha-scissor casters pay fragment cost in
shadow pass, blend materials cannot cast (cross-check
material mode vs cast intent = defect), small props
(<~16 px screen / <0.15 m) cast off by default `[Proposal]`.
Memory: ASTC bytes = blocks×16 B, ×4/3 mips; lossless
RGBA8 W×H×4×4/3 (512² 1.33 MiB vs ASTC 4×4 0.33 MiB;
1024² 5.33 vs 1.33 MiB); mesh estimate verts×attributes +
indices + LOD/shadow/blend sets, with imported resource
size as ground truth. In-engine: Performance monitor deltas
vs empty scene (draw calls, primitives incl. shadow/depth
2–3×, texture/video/buffer memory) = asset's true cost.

### 16.7 Import pitfalls + validator interpretation

**Name suffixes are live ammunition:** `-col/-convcol/
-colonly/-convcolonly`, `-occ/-occonly`, `-navmesh`,
`-rigid`, `-noimp` (deleted at import), material `-alpha`
(forces slowest blend, no shadows), `-vcol`, animation
loop token `[Sourced]`. QC scans every node/material/
animation name against suffix list; every hit intentional +
manifest-declared. Assert suffix import flags match standard
(partial opt-out surprises: `-noimp/-vcol/-loop` stay active).
**`.import` drift diff** vs class preset (tangents, LODs,
shadow mesh, mesh compression, texture mode/HQ/mips) = FAIL
— this single check catches half of §16.5–16.6. Mesh
compression quantizes within surface AABB: close-zoom
capture on large-AABB assets for vertex wobble/blocky
normals `[Verify in Blazium]`. Shader/pipeline: new material
signature not in warmup/preload list = FAIL; cold-cache
first-entry frame-spike test `[Verify renderer/Blazium
pipeline-precompile status — 52 owns]`.

**glTF validator triage:** Error = spec violation, viewers
may refuse → FAIL any. Notable: non-unit normals/tangents,
bounds min/max mismatch, NaN/Inf accessor, non-normalised
weights, missing tangent space, too-few texcoords. Warning
= legal but portability-hostile → default fix; generated
tangent space with normal maps is effectively FAIL here
(each runtime shades differently); NPOT; bulk degenerates.
Info → still act: unused objects, production target 0.
**Blind spots QC covers elsewhere:** wrong scale/orientation,
holes, muddy/inverted maps, texel density, draw-call
budget — validator checks conformance, not intent `[Sourced]`.

### 16.8 Visual / contextual QC (capture evidence)

**Two contact sheets:** (1) asset fills tile (detail), (2)
true scale beside reference figure (scale errors cannot
hide); sort by category; silhouette sheet black-on-white at
~64 px tile — unidentifiable there won't read in game
`[Sourced]`. Proposed capture matrix per model (same
scene/lighting, labelled model version/hash + camera/lighting
preset or it is not comparable evidence): 8 azimuths at
shipped pitch/zoom + front/side/top ortho; diagnostic
silhouette/grayscale/clay/checker-UV (first-of-family);
true-scale lineup with Elyra + door marker + 1 m grid;
Briarford test-street context day+night crowded; phone frame
at physical size + 50% shrink; interaction states
(occluding/occluded/roof-faded/interior, LOD boundary);
kit pieces at 0/90/180/270° (pivot/seam/direction errors).
Turntable video only hero/complex-back/animated — 8-still
ring is default (cheaper to diff/annotate).

**Permanent Briarford lineup + street-corner golden scenes:**
Elyra, door, house, tree, well, stairs, fence, lamp, stall
true-scale on real ground; same kit assembled as street.
New/variant model inserted into both before review. Checker
answers: door/head clearance believable? storey/roof heights
consistent? footprint/pivot snaps without nudging at all
four rotations? Modular kits fail assembled, not part-by-
part: test building from snap/sockets only, no nudging; joint
leaks daylight → fix asset, not instance; mixed pivot
conventions are the top seam cause `[Sourced]`.

**Phone readability:** recognisable as solid black shape
before detail; one dominant + 1–2 secondary masses;
silhouette parts exaggerated because true proportions vanish
on phone `[Sourced]`. Compute px/metre from locked camera,
publish **minimum readable feature** (identity-carrying
detail thinner than X screen px = defect). Battery:
look-away/look-back naming ≤2 s, silhouette, grayscale/
squint, three backgrounds, motion, worst pose not idle,
shuffled neighbour lineup distinction. Failure = shape fix,
never "add texture detail."

**Occlusion walk (scripted clip + stills, with 43/60):**
Elyra behind/in-front/crossing doorway both ways/inside
roof-faded/on stairs under eave/behind two overlapping
faded/transparent elements. Pass: player never fully lost
>0.5 s `[Proposal]`; fade no pop/flicker (hysteresis);
boundary-hover jitter does not oscillate; faded roof still
reads as roof; no transparency sorting inversion vs canopy/
water/windows (Godot sorts transparents by node position,
not per-vertex `[Sourced]`); collision unchanged in all
states. **Grounding:** pivot/bbox-min exactly on ground at
every rotation; contact band all sides (missing contact
darkening = hovering tell `[Sourced]`); cast direction =
scene sun/neighbours; no baked texture shadow fighting
runtime light (double shadow = defect); slope/step/wall-base
seating; night still grounded; one grazing-angle capture
for contact line — iso alone hides float.

**Kit style consistency:** inconsistency, not individual
quality, breaks a set — texel density varying, mixed
material response/shape language read as collage; rules must
be checkable numbers, measured not eyeballed `[Sourced]`.
One-page numeric Briarford style sheet: palette roles +
saturation/value bands, texel target ± tolerance measured
on screen, filtering rule, bevel/edge tiers, detail-density
(quiet vs detailed surfaces), proportion ratios, wear level.
Evidence: palette histogram vs sheet, texel readout, lineup
shot; out-of-band numbers auto-flagged before visual review.
**Reference comparison:** same camera, gameplay pixel size,
silhouette before detail; board = approved reference +
closest approved neighbour + one "not this" anti-reference;
score silhouette proportions/palette role/texel-edge, not
pixel match; unseen/inferred sides declared + captured —
undeclared invention on unseen side = changes requested.

**Visual defect catalogue** (defect → tell → catching
capture → severity): floating (bright base gap → grazing/
lineup → S1); sinking/clipping (buried base → rotations/
street → S1); z-fighting (coplanar flicker in motion →
moving clip → S1); transparency sorting inversion (→
occlusion walk → S1); LOD pop (→ zoom-sweep clip → S1 in
play range); fade oscillation (→ boundary hover → S1);
seam gap/light leak (→ assembled backlit → S1); pivot/
rotation error (→ 4-rotation snap → S1); scale drift (→
lineup → S1); silhouette mush/twin (→ 64 px sheet, shuffled
lineup → S1); palette/texel outlier (→ histogram/lineup →
S2, S1 hero); edge-treatment drift (→ crop+lineup → S2);
baked-shadow fight (→ day/night context → S1); weak contact
shadow (→ grazing → S2/S1); backside neglect (→ 8-azimuth
ring → S1); texture seam/stretch (→ checker/crop → S2/S1);
interior reveal defect (hollow walls on fade → interior
capture → S1); stair tread float/clip (→ character-on-stairs
clip with 60 → S1); well water/rope sorting + black-hole
interior (→ iso + occlusion still → S2/S1); tree canopy
sorting/trunk float/player hidden (→ occlusion walk → S1).

### 16.9 Sampling, regression, acceptance workflow

**Sampling:** 100% manual inspection is not zero-escape
(fatigue ~80–90% detection) `[Sourced]`; choose by missed-
defect cost + process stability. Eclipsia rule `[Proposal]`:
automated checks 100% always; **visual QC 100%** for every
unique model, hero/interactable, first-of-family, after any
process/tool change, any interior/occlusion behaviour
(Briarford kit is small — sampling uniques saves little);
sampling only parametric variants from a proven generator
(stratified: every parameter extreme + random middle, min
10 or 25% whichever larger), acceptance number **0 Major** —
one Major in sample → whole batch 100% + generator fixed.
Two clean batches → reduced; any in-game escape → back to
100% for that family. Record batch/sample IDs/random seed —
auditable, not cherry-picked.

**Regression:** golden scenes (lineup, street corner,
occlusion marks, interior, night) rendered deterministically
(fixed seed/time/frame/resolution, particles paused),
perceptual diff with tolerance, reference+new+diff stored
`[Sourced]`. On revision: full capture matrix + containing
scenes re-rendered; checker classifies intended vs
unintended change; **golden re-baselining requires checker
approval with recorded reason** — maker cannot silently move
the baseline. Revision re-runs 4-rotation snap, occlusion
walk, stairs traversal, neighbour lineup as applicable.
Previous approved captures kept until new version passes.

**Acceptance (three roles, no Neonyne per-model gate):**
(1) maker self-check — automated checks + capture matrix +
defect self-assessment + declared unseen sides/weaknesses;
maker cannot mark own model production/final. (2)
Independent checker for **technical proof claims** (counts,
import, budgets, validator rerun, golden re-baseline, batch
sampling draw) working from brief/style sheet/reference/
captures, not maker summary first — a checker reading only
the cover note adds a name, not a control `[Sourced]`;
verdict PASS/FAIL/NOT RUN/BLOCKED with defect codes +
capture evidence. Look/appeal remains maker → Neonyne
(§16.1), checked at identity/style milestones (assembled
street), not blocking every model; a Neonyne rejection
becomes a style-sheet/brief change propagated to the kit.
Anti-rubber-stamp: captures before maker commentary, checker
cites captures inspected, throughput cap per session,
rotating maker/checker pairs.

### 16.10 Seeded-defect calibration + evidence pack

Fault seeding calibrates detection: seeded faults unknown to
checker, catch rate per family + false-alarm rate on clean
controls; a pass is evidence only once the same suite failed
on a planted fault `[Sourced]`. **Eclipsia calibration set
`[Proposal]`:** mutated copies of approved house/tree/well/
stairs, one defect each — float 5 cm, shifted pivot,
coplanar z-fight overlay, swapped render priority, removed
contact shadow, texel ×2, palette saturation outlier, shrunk
door, unfinished back, fade hysteresis removed, stair tread
offset, flipped faces, unweighted verts, filled doorway,
mirrored-normal inversion. Blind-insert with clean controls
on new checker/pipeline or monthly; score catch rate +
severity accuracy + false positives per family; missing any
S1 family twice → capture matrix/checklist fixed and
re-calibrated before Pass verdicts count. Seeds live outside
production assets, namespaced + hash-listed, post-run sweep
verifies none leaked into game; rotate seeds, hold some out
from checklist authors.

**Evidence pack per asset `[Proposal, sized by class]`:**
validator report (Khronos + GEO/NRM/XFM/UV/COL/RIG/ANM auto
rows, zero S0, S1 fix-or-declare) · grey-shading + silhouette
captures · capture matrix/contact sheets · lineup/street
context day+night · LOD zoom sweep where enabled · collision
debug + harness result · stress-pose sheet / animation frame
strips where skinned/animated · **declaration block** (class,
pivot class, dimensions, open/double-sided/floating intent,
collision type, LOD mode, skeleton/clip metadata, symmetry/
stack groups, exceptions). Most automated checks are "file
vs declaration" — without the declaration QC can only guess
intent. Pipeline stages: static file → headless import
read-back → in-engine QC scene (static + pan + zoom +
monitor deltas + cold-cache spike) → worst-view area stage
(52) → one report table per asset (metric/value/threshold/
PASS-WARN-FAIL/exceptions). Asset PASS ≠ area PASS.

**Open decisions:** normal maps in pixel style at all?
(drives tangent rules) · lossless/ASTC boundary size ·
draw-call count definition (total-monitor vs visible) ·
zoom range (drives LOD, deepest mip, padding) · renderer/
Blazium pipeline-precompile + mesh-compression verification
· threshold calibration on first Briarford batch · validator/
harness implementation ticket (§15.7, still NOT RUN).

### 16.11 Anti-patterns (model QC)

- **Watertight-or-fail on render meshes** — print rules
  fighting modular kit design (§16.2 exception).
- **QC on source only** — export/import failures unseen.
- **Beauty-shot-only review** — normals/scale/backside
  defects hide; grey + silhouette + lineup + context or it
  didn't happen.
- **Sampling unique models** to save time in a small kit.
- **Maker re-baselining own goldens / marking own final.**
- **Threshold-free "looks fine"** for measurable defects;
  and its mirror, **auto-failing declared style** (sharp
  crystals, floating shards, open cards) without reading
  the declaration.
- **Validator green = model good** — conformance ≠ intent.
- **Fixing silhouette failure with texture detail.**

### 16.12 Sources for §16 (own wording; proposals labelled)

Geometry/normals/LOD/collision/rig/animation:
https://docs.blender.org/manual/en/4.1/addons/mesh/3d_print_toolbox.html ·
https://docs.blender.org/manual/id/4.2/modeling/meshes/mesh_analysis.html ·
https://appliedmanifold.com/mesh/mesh-repair/ ·
https://www.messypoly.com/learn/non-manifold-geometry-mesh-optimization ·
https://meshcheck.dev/docs/checks/ ·
https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html ·
https://appliedmanifold.com/mesh/fix-ngons/ ·
https://docs.blender.org/manual/en/2.80/modeling/meshes/editing/normals.html ·
https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html ·
https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html ·
https://docs.godotengine.org/en/4.2/tutorials/physics/collision_shapes_3d.html ·
https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html ·
https://learn.sharebox.app/3d-modelling/3-2/ ·
https://docs.vulkan.org/tutorial/latest/Advanced_glTF/Tooling_Production_Pipeline/03_validation.html

UV/texture/material/performance/import:
https://docs.mint.gg/guides/uv-unwrapping-texel-density-and-lightmaps-guide ·
https://gessura.com/uv-unwrapping/ ·
https://docs.mint.gg/guides/tangent-space-normal-maps-mikktspace-handedness-and-y-flip-math-guide ·
https://docs.blender.org/manual/fi/4.4/addons/import_export/scene_gltf2.html ·
https://docs.godotengine.org/en/4.4/classes/class_resourceimporterscene.html ·
https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html ·
https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html ·
https://spritepilot.com/blog/godot-vram-compression-pixel-art ·
https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html ·
https://docs.godotengine.org/en/3.2/tutorials/optimization/optimizing_3d_performance.html ·
https://support.arm.com/documentation/101897/0304/Optimizing-application-logic/Optimizing-the-draw-call-render-order?lang=en ·
https://docs.godotengine.org/en/4.3/classes/class_performance.html ·
https://docs.xogot.com/documentation/xogot/node_type_customization/ ·
https://www.spatialpack.dev/learn/fix-gltf-validation-errors ·
https://3dai.in/guides/gltf-validator

Visual/contextual/process (several practitioner sources —
numbers are calibration starting points, not authority):
https://meshyflix.com/team-asset-review/ ·
https://www.quaternionstudios.com/blog/silhouette-first ·
https://docs.godotengine.org/ja/4.x/_sources/tutorials/3d/3d_rendering_limitations.rst.txt ·
https://www.strayspark.studio/learn/tutorials/build-modular-levels-that-snap-together ·
https://jiahon.com.tw/en/aql-sampling-plan-c0-100-percent-inspection-decision/ ·
https://www.openstemlibrary.com/industrial-and-official-statistics-chapter-5 ·
https://bugnet.io/blog/how-to-use-visual-snapshot-testing-for-game-ui-regressions ·
https://coursys.sfu.ca/2026sp-cmpt-473-e1/pages/MutationSeeding ·
https://testmuai-qa.com/blog/llm-evaluation-framework/

## 17. 256×384 character atlas, memory + streaming production (2026-12-28)

> Scout approved topic 4. Context `[canon/local 04]`: detailed 2D
> cast in the 3D iso world, Elyra gameplay cell **256×384**,
> detailed v3 portrait, crystals 2D; NPC/enemy same cell is the
> working context for this section. **8 directions guaranteed, 16 = stretch.** Draw budget: **design ≤120 /
> target ≤150 / ship-block >300** (BOUNDARIES single source) (§5.2). Every number below is `[Proposal]` or
> labelled arithmetic until the §17.9 gates run — **all NOT RUN**.

### 17.1 Ownership — what this section does not re-decide

- `41` (here): frame/atlas production contract — frame economy,
  pack sizes, packing, naming/manifest, per-pack import preset,
  character residency sub-budgets, validation. Generic texture
  traps stay §7.3/§16.5; this section applies them to characters.
- `52`: renderer, filtering doctrine, ASTC-vs-lossless look,
  draw-call/thermal proof. `113`: residency/hitch contract,
  warm-up, spike log. `20`: streaming rings, threaded loading,
  PSS/texture ceilings. `04`: cast↔environment cohesion, density
  ratio, grounding/shared light, mirror-asymmetry verdict (PX9).
  `67`: portrait craft. Conflict → stricter number wins, record it.

**Verdict:** at 256×384 the atlas *is* the character budget.
Uncompressed full-set residency is arithmetically impossible
(§17.3); production = lean frame sets + ASTC + packs split by
residency + mirror/trim for non-hero cast. A single monolith
atlas per character, or lossless gameplay atlases, FAIL review.

### 17.2 Frame economy — lean core sets `[Proposal]`

Authored frames, 8-dir, before mirroring. Counts are starting
budgets to A/B in-engine (feel owners: `25/47/61`), not canon;
exceeding a row needs a written reason + memory re-sum (§17.3).

| Set | Breakdown | Frames |
|---|---|---:|
| Elyra locomotion (always resident) | idle 8×2, walk 8×6, run 8×6, dash 8×3, hurt/death 8×2 | **152** |
| Elyra combat body (shared across shard forms) | light combo 3 hits ×8×5, skill cast 8×6, ultimate 8×8, interact/heal 8×4 | **264** |
| Elyra total lean | locomotion + combat body | **416** |
| NPC core | idle 8×2, walk 8×6, gesture 8×2, hurt/death shared 8 | **88** |
| Enemy core | idle 8×2, move 8×6 (walk/run = playback-rate scale), attack 8×5, hurt/death 8×2 | **120** |
| Boss core | idle 8×4, move 8×6, attacks 3×8×6, hurt/death 16 | **240** |

Rules that keep the table true:

- **Never bake form × direction × combo.** Elyra's body combat
  set is shared; Dual Blades/Sword/Scythe differ by the shard/
  weapon layer pack (§17.6), only the equipped form resident.
  Baking 3 forms of body combat triples 264 → 792 frames.
- **Mirror before authoring more:** author 5 directions
  (S, SE, E, NE, N), mirror 3 (SW, W, NW) = ×0.625 frames.
  Default for NPC/enemy; Elyra/boss author 8 only if the PX9
  asymmetry verdict (scarf, halo, shard side) demands it.
  Mirrored normal layer needs normal.x inverted in shader
  (§17.6) or light comes from the wrong side.
- **16-dir is locomotion-only stretch:** idle/walk/run at
  16 dirs adds (2+6+6)×8 = **+112 frames** over 8-dir for Elyra
  (+14.0 MiB ASTC 4×4+mips, §17.3); combat/dash/hurt stay 8-dir
  with sector snap. Prefer rig/interpolated in-betweens (§17.6)
  over 112 hand-authored frames. 16-dir combat = reject.
- Held poses over unique frames: anticipation/impact/recovery
  timing via per-frame duration (§17.6), smear/afterimage via
  shader/VFX layer — not extra 256×384 cells.
- Direction tokens: `n ne e se s sw w nw` (16-dir adds
  `nne ene ese sse ssw wsw wnw nnw`). Sector boundaries and
  hysteresis are gameplay (`60`), the atlas just names them.

### 17.3 Worked memory math — raw vs compressed `[arithmetic]`

One frame = 256×384 = **98,304 px**. Mip chain ≈ ×4/3 (+33%)
`[Sourced §17.10]`. MiB = 1,048,576 B. Estimates exclude
driver alignment, SpriteFrames/AtlasTexture resources, and
CPU-side copies — measure, don't quote (§17.9 CA2).

| Format | bpp | Per frame base | Per frame +mips | 152 f (Elyra loco) | 416 f (Elyra lean) | 88 f (NPC) |
|---|---:|---:|---:|---:|---:|---:|
| RGBA8 lossless/uncompressed | 32 | 0.375 MiB | **0.500 MiB** | 76.0 MiB | **208.0 MiB** | 44.0 MiB |
| ASTC 4×4 / ETC2 RGBA | 8 | 0.094 MiB | **0.125 MiB** | 19.0 MiB | **52.0 MiB** | 11.0 MiB |
| ASTC 6×6 | 3.56 | 0.042 MiB | 0.056 MiB | 8.4 MiB | 23.1 MiB | 4.9 MiB |
| ASTC 8×8 | 2 | 0.023 MiB | 0.031 MiB | 4.8 MiB | 13.0 MiB | 2.8 MiB |
| ETC2 RGB (no alpha — unusable for cast) | 4 | 0.047 MiB | 0.063 MiB | — | — | — |

Read the table as the design constraint:

- Elyra lean albedo alone: **208 MiB lossless vs 52 MiB
  ASTC 4×4+mips** — lossless gameplay atlases are dead on
  arrival against `20` texture ceilings (≤180/260/380 MiB
  low/mid/high for *everything*). Lossless survives only for
  portraits/UI (§17.5) and small palette textures (§16.5).
- Even ASTC 4×4 Elyra-total (52 MiB) + normal/mask layers
  (§17.6: +9.0 MiB at half-res) = **≈61 MiB if all resident** —
  hence pack-splitting (§17.8): locomotion pack ≈22.3 MiB
  all-layers always-resident; combat pack ≈38.7 MiB loaded by
  context, not by default.
- Distinct-type residency is the town/encounter killer:
  3 NPC types + 4 enemy types unmirrored/untrimmed ASTC 4×4
  albedo = 3×11 + 4×15 = **93 MiB**. Lever stack `[Proposal,
  multiplicative estimate]`: mirror ×0.625 × trim-to-bbox
  ×~0.6 (avg bbox ≈160×340 = 55% of cell; measure per set)
  × ASTC 6×6 ×0.444 ≈ **×0.17** → ≈16 MiB for the same roster.
  Each lever needs its quality gate (§17.9); none is free.
- PNG source size and `.godot/imported` size are **not**
  residency. Budget from format bpp × atlas px × 4/3, verify
  against `Performance` VRAM monitors on device (`52/113`).

**Cast sub-budgets `[Proposal, inside 20 ceilings]`:**
Elyra always-resident ≤24 MiB all layers; NPC+enemy resident
pool ≤32 MiB mid / ≤16 MiB low (distinct types, after levers);
portraits ≤8 MiB; **total cast ≤64 MiB mid / ≤32 MiB low**.
POCO X6 Pro (8/12 GB, Mali-G615 `[Sourced §17.10]`) is the
proof device, **not** the floor — budgets are set POCO-class
and below, per `20` tier table.

### 17.4 Atlas sizes + packing `[Proposal]`

Pack unit = residency unit. Prefer 2048-wide packs: fine
streaming granularity, fast threaded load, no all-or-nothing
4096² (21.3 MiB ASTC 4×4+mips / 85.3 MiB RGBA+mips resident
to show one frame).

| Atlas | Grid frames (untrimmed) | RGBA8+mips | ASTC 4×4+mips | ASTC 6×6+mips | Use |
|---|---:|---:|---:|---:|---|
| 2048×1536 | 32 (8×4) | 16.0 MiB | 4.0 MiB | 1.8 MiB | One animation × 8-dir block (4 f/dir) |
| **2048×3072** | **64 (8×8)** | 32.0 MiB | **8.0 MiB** | 3.6 MiB | **Default pack**: walk+run, or combat chunk |
| 4096×3072 | 128 (16×8) | 64.0 MiB | 16.0 MiB | 7.1 MiB | Elyra locomotion class only, if load proof passes |
| 2048×4096 | 80 grid (8×10, 93.8% util) | 42.7 MiB | 10.7 MiB | 4.7 MiB | Trimmed MaxRects roster pack |
| 4096×4096 | 160 grid | 85.3 MiB | 21.3 MiB | 9.5 MiB | Cap; boss/hero only with written reason |

Packing rules:

- **Cap 4096 per side** until floor-device max-texture proof;
  never 8192 character atlases `[Proposal]`.
- Untrimmed grid for Elyra locomotion/combat (pivot stability,
  trivial frame-index UV maths §17.6). Trimmed MaxRects +
  recorded margin/offset for NPC/enemy/portrait/rig parts,
  where the ×~0.6 saving pays for the manifest complexity.
  Trimmed frame without margin restoration = FAIL (feet swim).
- **Safe margin inside the cell:** art bbox ≤240×368, ≥8 px
  transparent border, alpha-border dilation/extrude on pack.
  At iso zoom the cast minifies ~1.8× (384 authored → ~210
  screen px at ortho 9 m/1080p `[local 04]`), so mip 1–2 is
  sampled in normal play; 8 px gutter survives mip 2 bleed
  and ASTC 4×4 blocks straddling cells. Art touching a cell
  edge = packer FAIL, not an artist note.
- Sort packs by residency class first, character second
  (§17.8): a pack must never mix always-resident locomotion
  with boss-only ultimate frames.
- Utilization gate: ≥85% grid packs (2048×3072 = 100% by
  construction), ≥70% trimmed packs, else repack smaller —
  empty atlas px still cost full bpp.
- One pack = one import preset (§17.5). Mixing portrait
  (lossless, no mips) into a gameplay pack forces the worst
  preset on both.

### 17.5 Compression, mipmaps, import presets `[Sourced + proposal]`

Engine facts `[Sourced §17.10]`: Godot VRAM Compressed +
`compress/high_quality=true` → ASTC on mobile; `false` → ETC2.
Project `rendering/textures/vram_compression/import_etc2_astc
=true` + **reimport** (§7.3 trap). ASTC is the preferred
primary on modern Android, ETC2 the fallback; ASTC support
>80% of Play devices, ETC2 >95% `[Sourced]`. Newer Godot
lines expose `compress/high_quality_mode` (ASTC 4×4 max
quality / 6×6 compressed / 8×8 max compression, automatic by
channel count) — **verify it exists in Blazium 0.9.149**
before any preset below relies on 6×6/8×8 (§17.9 CA1); if
absent, ASTC = 4×4 only and §17.3 6×6/8×8 rows are void.

| Pack class | Preset `[Proposal]` | Mips | Why |
|---|---|---|---|
| Elyra/boss albedo | VRAM Compressed, HQ, ASTC 4×4 | ON | Detailed painterly cell, alpha edge quality; ETC2 alpha damage §16.5 |
| NPC/enemy albedo | VRAM Compressed, HQ, ASTC 6×6 test (4×4 if look fails) | ON | Roster residency lever; smaller on screen, crowd distance |
| Normal layer (half-res 128×192/f) | ASTC 6×6 test | ON | Soft lighting response, not identity detail (`04`) |
| Mask layer (half-res, channel-packed) | ASTC 8×8 test | ON | Rim/emissive/shard masks are low-frequency |
| Portrait/expression | Lossless, no VRAM compression | OFF if fixed UI size | UI-scale, palette/face exactness; mip chain is +33% for nothing at fixed size |
| Rig parts / shard layer | As albedo class of owner | ON | In-world, minified like body |

- **ETC2 is a floor-device decision, not a preset:** ETC2 RGBA
  costs the same 8 bpp as ASTC 4×4 with worse alpha/palette
  behaviour (§16.5 measured damage). Open decision: ASTC-
  required minimum spec vs ETC2 build variant vs dual-format
  shipping — Godot export/Play texture-targeting support for
  dual variants is `[Verify]`, do not assume it (`52` §8.1).
- Mipmaps ON for every in-world pack (bandwidth/cache/shimmer
  `[Sourced]`); alpha-coverage preservation on import
  (`mipmaps/preserve_alpha_test_coverage` where available)
  `[Verify in Blazium]` — alpha-scissor cast thinning at
  zoom-out is the failure it prevents.
- Filter per class is asserted from the `52/04` decision
  (detailed ≠ chunky pixel: nearest is not assumed); the
  validator checks the locked value, makers don't pick per pack.
- Detect-3D auto-switching must not override these presets
  (§7.3); `.import` sidecars are committed and diff-reviewed.

### 17.6 SpriteFrames, layered quad, rig layers, portraits

- **Single-layer actors** (NPC/enemy/portrait/VFX): generated
  `SpriteFrames` (`.tres`) of `AtlasTexture` frames — region +
  margin (trim restoration) + `filter_clip` — built by script
  from the pack manifest, never hand-clicked per frame
  `[Sourced §17.10]`. Animation name = `<action>_<dir>`
  (`walk_se`), one speed per animation + per-frame relative
  duration for held poses, loop flags from the manifest.
  `AnimatedSprite3D` playback; pivot/offset on the node, since
  AtlasTexture/SpriteFrames carry no pivot `[Sourced]`.
- **Layered actors** (Elyra/boss: albedo + normal + mask +
  shard layer): one custom quad + spatial shader (`04` stack),
  **one frame-index uniform drives every layer's UV** from the
  same grid/manifest rect. Three `AnimatedSprite3D` nodes
  frame-synced by script = 3 draws + desync risk = reject.
  Mirroring flips quad UV and inverts normal.x via uniform.
- **Rig layers** (Skeleton2D/SubViewport, hero/named only per
  `04`): parts live in a trimmed parts atlas (limb/cloak/hair
  pieces at authored size, not full 256×384 cells per part);
  rig is the 16-dir/idle-breathing route, frame atlas is the
  combat route — a character uses one per action class,
  recorded in the manifest, never both for the same action.
- **Crystals/shards:** separate shared layer pack + one
  MultiMesh for all shards (`04`); never baked into body
  frames (form swap would re-bake the body set, §17.2).
- **Portraits:** separate pack per speaking character,
  expressions trimmed, loaded on dialogue entry (§17.8),
  unloaded after; example arithmetic `[Proposal]`: 8
  expressions at 512×768 lossless no-mips = 8×1.5 = 12 MiB —
  over the 8 MiB portrait sub-budget, so trim expressions to
  face/bust bbox or ASTC 4×4 test (8×0.375 = 3.0 MiB) with a
  face-quality gate. Portrait size itself is `67`'s call.

### 17.7 Naming + manifest `[Proposal, extends §3]`

```text
tex_char_elyra_loco_a_2048x3072.png      (albedo pack)
tex_char_elyra_loco_n_1024x1536.png      (normal, half-res)
tex_char_elyra_loco_m_1024x1536.png      (mask, half-res)
tex_char_elyra_combat_a_2048x3072.png
tex_npc_briarford_roster_a_2048x4096.png (area roster pack)
tex_enemy_briar_wolf_a_2048x3072.png
tex_char_elyra_portrait_a_2048x2048.png
frames: elyra_walk_se_03  npc_alba_idle_s_01  wolf_attack_e_04
anims:  walk_se  run_nw  attack1_e  ult_s
```

Manifest entry per pack (extends §10): pack id, owner(s),
residency class (§17.8), atlas px, format/bpp, mip on/off,
frame list (name, rect, margin, pivot, duration), authored
dirs + mirror map, layer companions (a/n/m paths), estimated
resident MiB (formula §17.3), source hash. Validator
recomputes MiB from px×bpp×4/3 and FAILs drift >5% from the
manifest claim; estimates drifting >20% from device monitors
get fixed in tooling (`20` rule).

### 17.8 Streaming residency, load/unload, draw allocation

Residency classes `[Proposal]`; rings/threading stay `20`,
warm-up/hitch stay `113`:

| Class | Packs | Load trigger | Unload |
|---|---|---|---|
| Pinned | Elyra locomotion a/n/m, shard layer, HUD | Boot/title | Never in session |
| Context | Elyra combat body, equipped-form layer | Combat-capable area entry / form equip | Safe town interior, form swap (old form) |
| Area roster | NPC roster pack(s) for current + neighbour chunk | Chunk ring entry (`20`), predictive by heading | Ring exit + hysteresis (≥1 chunk beyond or ≥5 s) |
| Encounter | Enemy/boss packs from spawn table | Spawn-table arming, before aggro range | Encounter cleared + ring exit |
| Dialogue | Portrait pack | Dialogue entry (prefetch on approach) | Dialogue exit, LRU 1 character |

- Load via `ResourceLoader.load_threaded_request` from one
  manager; `load_threaded_get` only at `THREAD_LOAD_LOADED`
  (early get blocks like `load()`) `[Sourced, local 20]`.
  First draw of every pack is warmed behind a transition/
  fade (`113`) — **never load on first attack, telegraph, or
  dialogue line**; that hitch is a FAIL, not a tuning note.
- Unload = drop **all** references: node, `SpriteFrames`,
  every `AtlasTexture` (one kept frame pins the whole atlas),
  shader uniforms. Verify VRAM actually returns on the
  monitor (§17.9 CA6); cached resources outliving the cell
  is the known leak shape (`20` §10.3).
- LRU cap in **MiB, not pack count** (packs differ 4×):
  context+roster+encounter+dialogue ≤ cast sub-budget
  (§17.3); low tier sheds roster neighbour ring and portrait
  LRU first, never Elyra pinned or active-encounter packs.
- Fast travel/sanctuary: preload destination roster+context
  during the transition; origin packs unload after arrival
  proof, not before (failed travel must not strand Elyra
  textureless).
- **Draw allocation `[Proposal, inside ≤120 design]`:** cast
  ≤30 draws worst view — body quad 1/actor + shadow pass
  1/actor (alpha-scissor casters only, `04`), crystals 1
  MultiMesh total, blob shadows instanced/merged, portrait/UI
  counted in UI. 12 actors ≈ 25 cast draws; a 13th actor or a
  per-actor weapon-layer draw needs the view re-summed against
  120/150, not waved through. Atlas sharing cuts texture
  binds/state, **not** actor draws in 3D (`52` §4) — do not
  claim otherwise in tickets. Tight quad geometry to frame
  bbox (UV sub-rect) to cut transparent overdraw (`52` §7).

### 17.9 Validation gates — all NOT RUN

| Gate | Check | PASS shape |
|---|---|---|
| CA1 Import truth | Blazium 0.9.149: `high_quality_mode` 6×6/8×8 exists? alpha-coverage mip setting? ETC2/ASTC dual-variant export? | Recorded yes/no per item; presets §17.5 revised to match |
| CA2 Memory truth | One 2048×3072 pack per format on POCO: VRAM monitor delta vs §17.3 estimate | Within 20%; manifest formula corrected if not |
| CA3 Look A/B | ASTC 4×4 vs 6×6 vs lossless Elyra + NPC at gameplay zoom, pale/dark/busy backgrounds (`04` EF method) | Neonyne look verdict; per-class format locked |
| CA4 Pack audit | Scripted: cell margin ≥8 px, utilization, trim margins, mirror map, naming regex, `.import` preset pair (mode+HQ) | 0 FAIL on Briarford roster + Elyra packs |
| CA5 Frame economy | Manifest frame counts vs §17.2 rows; 16-dir only locomotion; no form-baked body sets | Counts ≤ rows or written exception + re-sum |
| CA6 Streaming drill | Ring crossing, fast travel, dialogue in/out, form swap: load hitch log (`113`), VRAM return after unload, border-oscillation thrash count | No first-use hitch; VRAM returns ±5%; 0 thrash |
| CA7 Worst-view draws | Briarford plaza combat, design-max cast: total draws incl. shadow/UI/VFX | ≤120 design (150 = review, §5.2) |
| CA8 Device soak | POCO + one weaker/Adreno device: FPS, thermal minute-20, PSS vs `20` ceilings, low-tier shed order | `52` gates; POCO pass alone ≠ floor proof |

### 17.10 Sources for §17

- Godot texture importer (HQ→ASTC mobile, non-HQ→ETC2, mips
  +33%, VRAM Compressed for 3D): https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html
- Android texture guidance (atlases, mipmaps +33%, ASTC
  primary / ETC2 fallback): https://developer.android.com/games/optimize/textures
- Play texture-format targeting (ASTC >80%, ETC2 >95% device
  support, block-size trade-off): https://developer.android.com/guide/playcore/asset-delivery/texture-compression
- ASTC/ETC2 bpp by block size (4×4=8, 6×6=3.56, 8×8=2,
  ETC2 RGBA=8): https://gamedevcheatsheet.com/texture-compression
  and block/mip arithmetic: https://gamedevdb.com/blog/bc7-astc-ktx2-gpu-vram-texture-compression-guide
- Godot `high_quality_mode` ASTC block sizes (verify in
  Blazium, CA1): https://raw.githubusercontent.com/WolffsRoom/godot4-psvita/main/doc/classes/ResourceImporterTexture.xml
- SpriteFrames/AtlasTexture region+margin, pivot on node:
  https://spriteworkbench.com/guides/godot-atlastexture/
  and https://raw.githubusercontent.com/skulitom/Pixelbolt/main/docs/game-integration.md
- ResourceLoader threaded load/cache semantics:
  https://docs.godotengine.org/en/4.3/classes/class_resourceloader.html
- POCO X6 Pro (Dimensity 8300-Ultra, Mali-G615, 8/12 GB):
  https://www.mi.com/my/product/poco-x6-pro/specs/
- Local: `04` §environment-fit EF1–EF9 (256×384 cell, 128 px/m town density proposal, PX9
  mirror verdict, layered-quad stack), `20` §10–11 (rings,
  ceilings), `52` §4/§8.1 (draws, compression), `113`
  (warm-up/hitch), §7.3/§16.5 above (import traps, ETC2 damage).
