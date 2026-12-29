# 139 — Marmor Workflow: Fast Props, Textures, LODs & Collision

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only). Data as of 2026-12-29, live-verified; re-verify version before use (136).
> Owner: Marmor/Sculta prop production; image→3D = 138, Blender craft = 12, import = 41, bake = 134, texture = 141, art review = 126. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES. No Blender MCP (user rule 2026-12-29).
> Gates: NOT RUN as full pipeline; local proofs §5/§8.

Marmor output is a **candidate**, never final. Done (100%) =
validator no-FAIL + zero standing BLOCKER (126) + integrated +
hero/identity look verdict recorded. No independent art-QC gate:
maker conformance + Lane B/M2 conformance review + user verdict.
Scope: town/props. Cast is 2D HD-2D (41 §0); Elyra 3D parts here
are candidate exploration, not production direction.

## 1. What Marmor is (verified 2026-12-29)

- Pure-Rust headless 3D engine for AI agents, CLI + MCP + WASM,
  no GPU. Fork/modified version of Forma (now **Sculta**),
  GPL-3.0-or-later. Repo: AndreaDev3D/Marmor (~52 stars, young,
  <1.0 — pin versions, keep scripts so assets stay reproducible).
- Installed here: **0.8.0** at `~/workspace/tools/bin/marmor` +
  `marmor-mcp`, SHA-256 verified vs GitHub release. Free.
- 0.8.0 adds: 146 smart materials, PBR painting/baking, animation
  clips, shape keys, sockets, joints, USD export, path-traced
  renders, 21 built-in agent skills (`marmor skills [NAME]`).
- **Marmor vs Sculta vs Blender** (local tests 2026-12-29):
  - Sculta 0.6.0: fastest (~12ms/run bench, ~3.6× Marmor), best
    for blockouts + simple material-only pieces (halo texture
    winner). No game_ready/baked PBR/animation/sockets.
  - Marmor: default for **textured town/props** — `game_ready()`
    LODs + Godot collision + baked textures in one call.
  - Blender CLI: finisher — sculpt, rig, animate, UV, retopo,
    complex materials. far slower for simple props (halo mesh+texture
    67s vs Marmor 3.2s, §6); reserve for complex work. **No Blender MCP.**
  - Neither Marmor nor Sculta sculpts Elyra/characters to quality:
    Tripo → Blender cleanup (138). Characters parked until good
    models + user restart.
- Dialects diverged: Sculta scripts are **not** fully portable to
  Marmor (e.g. `bevel()` args differ). Port = retest, not copy.

## 2. Before writing a script

1. Load `marmor` core + at most two topic skills named in the
   brief (`marmor-game-assets` + `marmor-engines` for anything
   shipped; record which). Vendor guidance never overrides
   BOUNDARIES/41/30. Spec: `marmor spec [--topic ...]`.
2. State the spec first (140 §3.1 contract): dimensions (m),
   origin/pivot, front/up axis + sign, bbox + fit tolerance,
   tri/texture/material budget, collision type, renderer preset.
   Budgets are 41 §5.1, not catalogue median: clutter 50–300,
   standard prop 300–1,000, hero prop (well) 800–2,000 tris,
   1–2 materials, 256²/atlas. Exceeding a row needs a written
   reason in the brief. Well lesson: Marmor well 5,892 tris /
   21 meshes vs current town well 608 tris / 2 meshes — a remake
   ~10× the incumbent is a FAIL until justified, not an upgrade.
3. **Mesh-approval gate (hard, 140 P0-2):** grey mesh approved +
   frozen by hash before any texture/LOD/collision polish.
   Texture on an unapproved mesh is disposable candidate only.
   Approver: coordinator vs kit spec (props), user look verdict
   (hero/identity silhouette).
4. Reference image: measure proportions from it, fix lock conflicts
   in the spec before modelling (138 §1). Elyra locks = 138 §2.

## 3. Modelling rules (proven locally)

- Batch the whole part/assembly into 1–2 `eval` calls; parametric
  scalars + `def` macros + comprehensions. `_tmp` helpers stay out
  of exports. Never boolean-merge separate parts just to preview —
  `--scene` exports/renders all named parts.
- **Always `--scene`** for multi-part export/render; without it only
  the last-modified part exports (silent data loss).
- Strict mode default: watertight manifold enforced, auto-rollback
  on failure. Exit codes: 0 ok, 1 script/IO, 2 CLI, 3 strict fail,
  4 fit tolerance. `--critique` = craftsmanship lint + contact
  checks; run it before delivery.
- Curved parts need explicit segments + union + `smooth(35)`;
  low segments + flat shading = striations (halo defect).
  Segment caps by diameter: <0.3 m → 12–16, 0.3–1 m → 16–24,
  >1 m → 24–32; higher only hero silhouette, written reason.
  (`torus(96,24)` ≈ 4,600 tris — one part can blow the budget.)
  Bevel segments 1 default, 2 hero edges only. Pre-flight tri
  estimate Σ parts×segments×bevel×copies in spec; per-part tri
  table + % share in README; part >25% or decorative repeats
  >15% = justify or remodel.
- Attach ornaments so they interpenetrate the body; floating/
  detached parts are a decisive FAIL (Marmor halo v1 finial).
  Check side/iso views, not just front.
- Units metres, Z-up in script; GLB exports Y-up. Feet/base at
  z=0, origin at pivot the game needs (grip for weapons, hinge
  for doors — joint pivot = real hinge, model closed/at rest).
- **Contact is numeric, not visual.** Every part either overlaps
  its support by ≥10 mm or is a declared floater (halo). Air gaps
  are FAIL: well crank floated 55–80 mm from roller, roof ~100 mm
  above post tops. Check the support chain end-to-end (roof→posts
  →base→ground; crank→axle→posts; rope→drum→bucket handle) in
  side view + part bbox table, not front view alone.
- **Openings/containers are hollow.** Wells, buckets, barrels,
  chests: inner wall descending below rim, dark interior, liquid
  disc below rim, open top + handle where held. A capped solid
  reads as a lid/tabletop at game size (well FAIL). Delete unseen
  interior below liquid/ground line; keep the visible depth.
- **One detail system per surface.** Geometry blocks OR texture
  courses OR normal detail — never geometry + same-pattern
  texture (well stone plaques + cobble texture = stickers).
  Repeated units: fewer, larger, staggered, mostly flush;
  uniform protruding rectangles read as drawers, not masonry.
- **Tri allocation follows screen size.** Decoration (finials,
  rim beads, bands, bevels) ≤20% of budget; no part <0.1 m may
  cost more than the main body. Segment counts by radius:
  small round parts 10–16 seg, hero curves 32–48, `smooth(35)`
  on round parts (flat-shaded cylinders read faceted). Well:
  blocks alone were 44% of 5,892 tris — upside-down budget.
- **Game-size readability test before texture:** render at town
  iso camera, ~96/128/192 px tall + black silhouette. Must read
  instantly (well = bucket over dark opening, not roofed stall).
  Thin ropes/slats <2 px at game size: thicken 2–3× or delete.
  Roof/awning must not hide the functional opening from iso.
- Moving parts: one motion per `joint(...)`; riders get
  `joint("parent","fixed")`; test `clearance()` closed / 5–10° /
  half / full open. `game_ready` refuses `inst` copies — use real
  parts or `array(..., union=false)`.

## 4. Materials & textures

- Plain coloured metal/stone/glass = **material-only** (`mat(...)`
  PBR factors, 0 texture maps): leanest, correct. Baked maps on
  plain gold = wasted payload (halo: 1024 bake → mostly empty
  atlas). Bake only when paint/wear/decals/lettering exist.
- Marmor colour reads darker/browner than Sculta for same values
  (sRGB + studio light darkens high metallic). Halo fix: gold
  (0.72,0.55,0.29)→(0.85,0.66,0.34), metallic 0.9→0.65,
  roughness 0.35→0.30. Judge hue vs ref, not numbers.
- Emissive subtle; `emissiveFactor=1,1,1` = in-engine bloom risk.
  In-engine glow is NOT RUN until Blazium screenshot proves it.
- `smart_mat(...)` for wear/rust/dirt; 146-material library via
  `marmor spec --topic materials_list`. Textures decide file size:
  halving `texture_size` ≈ 3× smaller GLB. Texture per 41: hero 256²/atlas, standard atlas;
  state texel density px/m (town 128). 512+ needs proof.
- Palette freeze before texture from 30 §4 swatches (hex in
  spec; normal palette, minimal gold). Roofs desaturated
  slate/thatch, never red/salmon (RED = telegraphs). Reference
  hue never overrides palette law. Tile rows need value
  contrast or they do not exist.
- No transmission/volume materials for water/glass on mobile
  (unproven cost in Blazium): simple PBR + alpha/emissive lift;
  animated shader is an in-engine step, NOT RUN until shown.
- Preview lighting ≠ shipped look. Render quad at 1024 for review;
  `+wire` grey mesh first, textured second. `+photo` path-trace
  can time out (>60s locally) — optional, never blocking.

## 5. game_ready() — last statement

```text
game_ready(target_tris=2000, texture_size=512, lods=[1.0],
           collision="convex", name="dagger", engine="godot")
```

- **LOD warning (41 §6.1):** hand-made LOD meshes stacked in one
  GLB are NOT LODs in Godot/Blazium — plain import renders LOD0+
  LOD1 overlapping (well FAIL). Default `lods=[1.0]` + import
  Generate LODs ON (standard/hero) or visibility_range (clutter).
  Multi-LOD `game_ready` output only with a proven HLOD
  visibility-range wrapper + in-engine screenshot.
- **Collision:** prune to 1 proxy (hero: base+posts+roof merged
  convex or wrapper primitives), named `…-convcolonly` with
  hyphen exactly (41 §3). 20 per-part collision nodes (well,
  incl. rope/finial/tiles) = FAIL. Verify in-engine that suffix
  nodes do not render; NOT RUN until screenshot + walk test.
- **Draw calls:** merge by material to 1–2 visible surfaces
  (41 budget). 21 parts ≠ 21 draw calls in the shipped GLB.

- Proven locally: dagger LOD0 556 / LOD1 278 tris, Godot collision
  `dagger_convcolonly` 76 tris, 1 draw call, 512 baked, 1.49s.
  Halo: LOD0 1,288 / LOD1 654, collision 114 tris, 0.68s.
- `target_tris` = spec budget ≤ 41 class cap, never raised to
  preserve a bloated source (well set 6000 = waste preserved).
  Source over cap = remodel before game_ready.
- `game_ready` is optional: material-only winners export
  `--scene` GLB directly + wrapper collision/import LOD.
  Bake only when paint/wear/decals justify atlas+bytes.
- `collision`: ≤3 shapes total; `"convex"`/`"box"`/`"none"`.
  `"convex_parts"` banned for town props unless brief names
  each hull (well: 20 hulls/818 tris). No collision on roof/
  ornament/rope/bucket/tiles. See-through parts (water/glass)
  excluded from game_ready, added in wrapper.
- Export audit: parse GLB JSON (nodes/materials/images/
  extensionsUsed) + `marmor inspect --json` WT/NM/sliver%.
  `OK`/exit 0 with WT=BAD = FAIL recorded (well WT=BAD,
  NM=1727, 22% slivers). Strict PASS proves source only.
  Extension allowlist: transmission/ior/volume = FAIL unless
  gl_compatibility capture proves it. Draw calls counted
  in-engine per frame, never from bake report.
- While iterating: `--draft`, `texture_size=512`, `lods=[1.0]`;
  full call once at the end. `--timings` finds slow lines;
  bake cache on by default (`marmor cache`, `--no-cache`).
- Verify export: `marmor inspect file.glb` (note: multi-LOD GLB
  inspect merges nodes — per-part strict check inside game_ready
  is the watertight proof), count visible meshes/materials/tris
  vs 41 §5.1 row + incumbent asset, re-import in Blazium (41),
  screenshot beside incumbent at game camera or NOT RUN stated.
  Compare numbered, same renderer preset (140 §3.6).

## 6. Speed & token discipline

Local halo test 2026-12-29 (mesh+texture scope; 140 §9 mesh-
only scope differs — do not compare tables): Sculta 0.47s/~12k
tokens, Marmor 3.2s/~10k, Blender CLI 67s/~26k. Assertion-only,
no log on disk: future runs log method (scope/size/n) in README. Engine time is
milliseconds; agent reference-checking dominates. Short pipe
scripts beat Blender Python on tokens. Once a script exists,
reruns ≈ 0 tokens — always save the `.marmor` script beside the
GLB + renders in `art/<name>/` with README (spec, version, date).

## 7. QC checklist (per candidate)

Gate order: spec → grey mesh → mesh approval (hash) → texture →
game_ready package → Blazium import → user verdict. A later stage
PASS never rescues an earlier stage FAIL.

- [ ] Spec/dimensions/budget stated; script saved beside output
- [ ] Grey wire quad + textured quad inspected (front/right/back/iso)
- [ ] Strict PASS, watertight, `--critique` clean or defects named
- [ ] No floating/detached parts; support chain numeric (≥10 mm
      overlap or declared floater), side view + bbox table
- [ ] Openings hollow, containers open; game-size silhouette test
- [ ] One detail system per surface; decoration ≤20% of tris
- [ ] Budget vs 41 §5.1 row AND incumbent asset (tris/meshes/size)
- [ ] Material-only unless paint exists; emissive subtle
- [ ] LOD route = import Generate/visibility (no stacked LODs);
      1 collision proxy `-convcolonly`; 1–2 visible surfaces
- [ ] Export audit: GLB JSON + inspect WT/NM/slivers + extensions
- [ ] README log: hashes, AABB spec vs measured, per-part tris,
      materials/maps/bytes, critique+inspect output, gate
      verdicts, wall time/tokens/iterations
- [ ] GLB re-import PASS; Blazium screenshot or NOT RUN
- [ ] Device (12GB class) or NOT RUN; user look verdict pending
- [ ] Candidate labelled candidate until integrated + verdict

## 8. Current local state (2026-12-29)

- Marmor 0.8.0 + Sculta 0.6.0 installed, smoke PASS.
- Dagger game_ready PASS: `art/marmor-test/`.
- Elyra halo: Sculta thick texture winner; Marmor fixed-look
  version `art/elyra-halo-test/marmor/thick/fixed/` is
  material-only 4,786 tris with NO game_ready proof (LOD/
  collision numbers in §5 belong to pre-fix thick version).
  Candidate only, no look verdict recorded.
- Town well remake: mesh+texture FAIL review 2026-12-29
  (`art/town-well-marmor/`, 5,892 tris vs incumbent 608):
  sealed interior, floating crank/roof, stone plaques, closed
  bucket, salmon roof, 20 collision nodes, stacked LODs.
  Fix list in §3–§5 above; candidate only, not integrated.
- Nothing Marmor-made is integrated or final yet. Full pipeline
  (mesh gate → texture → Blazium → device → verdict) NOT RUN.
