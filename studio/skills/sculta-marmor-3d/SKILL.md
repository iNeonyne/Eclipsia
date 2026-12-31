---
name: sculta-marmor-3d
description: >
  Eclipsia headless scripted 3D: Marmor 0.8.0 (GPL, AndreaDev3D) and Sculta
  0.6.0 (MIT) pipe-language modelling — full language, sculpt/multires,
  subdivision, remesh, painting/materials, bake, game_ready LOD/collision,
  joints/animation/shape keys, MCP, render/inspect/fit proof, GLB export.
  Use for characters (see marmor-character), props, environment, blockouts.
  Candidate never final without IQC>=85 + owner verdict.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", created: "2026-12-30"}
---

# Sculta + Marmor (scripted headless 3D) — comprehensive

> Current direction: 3D pixel art at 640, Chapter 1 slice first. Characters
> ARE in scope (owner 2026-12-30: Marmor, then Blender+MCP also yes).
> Old "2D top-down / no character 3D" lines are dead. Quality > tokens/caps;
> caps are guardrails, device proof decides. 64-colour palette.
> Models judged at 640 pixel in-engine, HQ secondary, uniform scale only.

## Installed truth (verified 2026-12-30)
- **Marmor 0.8.0** `~/workspace/tools/bin/marmor` + `marmor-mcp` (MCP
  initialize probe PASS, serverInfo marmor-mcp 0.8.0). Latest release;
  **0.9 pending with colour-loss fixes** — verify colours in every export
  until then (cape vertex-colour ignored in-engine was our instance).
- **Sculta 0.6.0** `~/workspace/tools/bin/sculta` (+ `sculta-mcp`), MIT.
  Plain exact props; Marmor when sculpt/paint/animation/game_ready needed.
- Marmor GPL-3.0-or-later: binary use fine; read bundled guides for
  technique, never copy bundled text/code into repo/skills.
- **Benchmark honesty (upstream's own, Dec 2026):** Marmor ~72x faster than
  headless Blender, but blind judges preferred Blender models 31/36 vs
  Marmor 3/36 (more detail); from reference picture Marmor behind, colour
  faults noted. Use Marmor for speed/blockout/props/environment; expect
  Blender refinement for hero head/face/hair. Speed ≠ quality.

## Learn on demand (do not guess syntax)
- `marmor --help` CLI; `marmor spec` core language (~1.1k tokens);
  `marmor spec --topic T`: bevel deform curves uv remesh scene surface fit
  edit modifiers topo procedural sculpt attributes materials painting
  baking tiling materials_list.
- `marmor skills` lists 21 topics; `marmor skills NAME` prints one:
  core, modeling, organic, reference, topology, uv, texturing,
  environments, game-assets, hard-surface, vehicles, weapons-props,
  characters, faces, materials, rendering, animation, modular-kits,
  film-assets, engines, performance. Read the topic before the lane.
- MCP: `marmor-mcp` stdio, tools eval/inspect/tx/export; `scene=true` on
  export = all parts. CLI equivalent for everything; CLI is our default.

## CLI workflow
```bash
~/workspace/tools/bin/marmor eval --strict --scene --out a.glb --render a.png a.pipe
~/workspace/tools/bin/marmor lint --strict --critique a.pipe   # contact/craft lint
~/workspace/tools/bin/marmor inspect a.glb [--json]            # measure mesh
~/workspace/tools/bin/marmor render --scene --view iso+wire --out v.png a.pipe
~/workspace/tools/bin/marmor fit --ref calib.json --out fit.png a.pipe  # vs reference
```
- `--scene` or only last part exports (classic silent-loss bug). `_tmp`
  prefix = helper, excluded from scene. Keep `.pipe` beside GLB.
- Views: quad/front/back/right/left/top/iso; overlays `+wire +tris +clay
  +density +rig +photo +light=...`; clip `iso@open:0.8`; `.gif` = moving.
  Measured ortho `--scale PX_PER_UNIT --size WxH --center` for pixel-fit
  proof; `--eye/--look` first-person; `--mode mask` silhouette.
- Exit codes: 0 ok, 1 script/IO, 2 usage, 3 strict manifold fail, 4 fit fail.
- `--draft` fast textures for looking; `--timings` slow statements;
  `--json` machine report. Exports: glb/usdz/usda/obj/stl/3mf/step/blend.

## Language core (own-words summary; spec wins)
- Z-up, metres default (`units("mm")` etc), watertight. `name = expr | op`,
  multi-line `|`, `def f()=`, comprehensions, math/noise/voronoi, selectors
  by name/region (`vertical top_rim sides "z>0.4" "tag:x" "attr:w>0.5"`),
  never by face number.
- Prims: box cyl cone sphere icosphere torus pipe revolve extrude2d loft
  sheet gear arc_tube tube thread text3d. `at=`/`rot=` placement, lists =
  many instances.
- Ops: add/cut/intersect (+`blend=` smooth), `weld(b,r)` SDF melt, mirror,
  array/radial, shell, bevel/fillet by edge class, extrude/inset by face
  class, transform/hook/shrinkwrap (drape cloth onto body), conform/on.
- Deform/modifiers/topo: bend/twist/taper/lattice/wave, skin, screw,
  wireframe, decimate, loop_cut, grid_fill, bridge, dissolve, knife/imprint
  (panel lines, patches on curved hulls), bisect, convex_hull.

## Sculpt / subdivision / remesh (practice-verified 2026-12-30)
- `subsurf(levels, crease=)` Catmull-Clark; creases via `crease(edge,w)`.
  `subdivide(n)` flat midpoint (no volume change) to feed deformers.
- `multires(levels)` cage + detail levels; edit shown level with
  displace/sculpt/smooth, `multires_level(n)` switch, cage edits carry
  detail. `apply_base/rebuild_subdiv/unsubdivide/multires_apply`.
- `sculpt(strokes, brush=, radius=, strength=, symmetry="x")`: Blender-style
  brushes (draw clay inflate crease smooth flatten pinch grab snake_hook
  pose cloth boundary mask paint...). Points snap to surface; strength is
  squared per dab — proof inflate moved max 0.018 at strength 0.5 r=0.18,
  so push strength/radius harder than intuition, verify displacement in log.
  Order: broad swell → crease → fine → gentle smooth. Radius >=3 edge lengths.
- `remesh(voxel_size=|"auto")` heal dirty meshes watertight;
  `remesh(mode="quad", faces=N, preserve_sharp=, symmetry="x")` all-quad
  retopo (proof: sphere→800 quads, WT ok); blocks/smooth/sharp modes.
- Topology rule: quads + loops only where bending/deforming; decimate/
  LOD elsewhere; bake high detail onto low (`bake(from=high)`).

## Painting / materials / bake
- Paint = 3D layer stack, no UV/seams until bake. Without bake, exports
  show plain colours (log says so) — **bake or it didn't happen**.
- `smart_mat(name, color=, age=, wear=, seed=, scale="real")` ~150 library
  materials; `paint(color, mask=, pattern=, blend=)` masks: noise cells
  bands veins edges cavities crevices ridges up/down/occlusion; patterns:
  stripes checker bricks hex weave scales panels...; `stroke=[pts]` paint
  lines. Weathering: edge_wear dirt dust rust scratches wet snow moss peel.
- Eclipsia use: flat stylized zones, 64 palette, gradient by height mask
  (cape black→purple), crevice dark / ridge light, 3-5 layers max.
  Realistic PBR library mostly off-style; skin/gold/cloth bases only.
- `bake(resolution=, focus=[...], ao_pose=)` one shared texture set =
  one draw call; `mesh_maps(show="curvature"|"ao"|...)` debug views.
- UV topic only when image texture/decal/lightmap needed; texel density
  judged at 640, not HQ.

## Game packaging / animation
- `game_ready(target_tris=, texture_size=, lods=[1,.5,.25],
  collision="convex_parts", engine="godot")` → LOD0/1/2 + collision node
  (proof: rock 1280/640/320 tris + convcolonly, PASS). Reports tris/draws/
  texture memory/outline match. Joint parts stay separate on pivots.
  Draw-call guardrail ≤500 target (quality-first, POCO decides).
- Scene: `group("a/b")` hierarchy, `pivot(at)`, `joint(parent,"revolute",
  axis=,limits=)`, `socket(name,at=,facing=)` (ANCHOR_* equivalent),
  `inst(proto,at=[...])` shared-mesh instances, `separate(by="material")`.
- Animation: `animate("clip","part",[(t,deg)...],loop=true)` joints;
  bones turn/move/scale; shape keys `shape=[(t,v)...]` (jawOpen etc).
  Proof wave clip PASS. Timing: anticipation/overshoot/overlap, planted
  feet, idle breath/tail lag; stepped 8-12fps feel for pixel look.
- Faces: shape keys for blink/talk/expression, eyelids follow eyeball,
  mouth with real inside; only if close-up dialogue needs it — at 640
  most facial shapes are invisible, spend accordingly.
- Attributes: `attr/vgroup/vcolor/shape_key/armature/bone/pose` stored
  data; weights by position function or data_transfer body→cloth.

## Topic routing (what each guide is for)
- Characters/faces → marmor-character skill + eyes-hair spec.
- Organic (trees/creatures/rocks): melt limbs, sculpt order, paint grown
  surfaces. Reference: measure concept, outline fit in numbers (`fit`).
- Environments/modular-kits: px-per-metre first, tiling/trim sheets,
  walkable doors/stairs, player-eye checks, draw calls.
- Hard-surface/weapons/vehicles: bevel by viewing distance, pivots/travel,
  real sizes, wear where hands touch. Film-assets: mostly not us.
- Engines/performance: axes/units, Godot collision names, budgets per
  platform, merge-vs-instance draw calls, test-card importer check.
- Rendering: clay/wireframe fault-finding renders, photo only for look-dev.

## Practice proofs (2026-12-30, all strict PASS)
`~/workspace/your_files/marmor-learning/`: sculpt.pipe (multires+inflate/
crease), subdiv_remesh.pipe (subsurf cage + quad remesh 800), paint.pipe
(smart_mat+band paint+bake 512), anim.pipe (joint+wave loop),
gameready.pipe (LOD0/1/2+collision godot). Renders + GLBs beside scripts.

## QC gate
Strict eval PASS + WT=ok NM=0 + bbox/volume match + render reviewed +
640 in-engine proof + independent IQC>=85 + owner verdict. Watertight ≠
looks right; render ≠ in-game; maker never self-QC; candidate ≠ done.
