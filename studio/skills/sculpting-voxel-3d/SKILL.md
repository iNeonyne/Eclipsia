---
name: sculpting-voxel-3d
description: >
  Sculpting, voxel and retopology routes for Eclipsia 3D-pixel:
  Marmor SDF melt, Blender voxel remesh/dyntopo/multires via MCP or
  headless, QuadriFlow vs manual retopo, vengi voxel props/trees,
  greedy meshing, when NOT to sculpt. Use for organic forms, rocks,
  trees, mobs, generated-mesh cleanup. Companions: marmor-character,
  blender-character, sculta-marmor-3d, 3d-character-modelling.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Sculpting & Voxel 3D (Eclipsia)

Honest limit: agents script geometry (Marmor pipe, bpy, voxel CLI)
with render feedback — no hand brush sculpting. Recipes below are
chosen for scriptability. Judge at 640; HQ closeup secondary.
Candidate != done; IQC>=75 + style>=75 + owner verdict.

## Pick route by form, not habit
| Form | Route |
|---|---|
| Elyra/cast body, cloth, hair | Marmor SDF melt + sheets (marmor-character) or Blender shaped mesh (blender-character); sculpt only as corrective |
| Organic mob/creature, rock, statue | Blockout -> voxel remesh fuse -> sculpt passes -> retopo |
| Tree/foliage/prop voxel look | vengi voxel -> mesh, or Marmor/Python clusters; careful low-poly default |
| Hard-surface building/prop | Modelled mesh/ArrayMesh, never sculpt/voxel (mushy edges) |
| AI/generated mesh cleanup | Voxel remesh to manifold -> retopo/decimate -> palette |

Sculpting adds detail noise at 640 fast. If silhouette + flat
colour blocks already read, stop: detail that dies in pixelation
is waste. Concept before model, always.

## Blender sculpt pipeline (MCP live or headless bpy)
Order: blockout proportions -> fuse -> secondary forms -> detail
-> retopo -> bake/paint. Never detail before proportions lock.
1. Voxel Remesh fuses intersecting primitives into one watertight
   mesh. Voxel size ~1/100 of subject height to start; refine in
   <=1.5x steps. Smaller = denser + slower; past ~2-5M tris the
   viewport/script loop crawls. Adaptivity 0, Preserve Volume on.
2. Dyntopo only for loose additive sketching (horns, spikes):
   it makes triangles, destroys UVs + vertex groups, and the
   result cannot be rigged/animated directly. Never final topo.
3. Multires only AFTER clean retopo: subdivide 3-4 levels, sculpt
   detail on top, base level stays the game cage, bake normal/AO
   high->low if detail survives at 640 (usually it does not —
   test bake value in-engine before spending the pass).
4. Brush discipline scripted: broad forms (grab/clay strips),
   then creases, then smooth last. Stroke radius >=3 edge lengths
   or surfaces sawtooth. Symmetry on until asymmetry is authored.
- MCP: small chunks, viewport screenshot after each visual change,
  actually look. Headless: script beside .blend, render proof.
  Verify bpy operator names against Blender 5.2.4; ops need
  context, prefer bpy.data where possible (blender-core).

## Retopology (sculpt -> game mesh)
Budget first, then build down: hero char flag >15k tris, mob
3-8k, prop 0.5-3k starting ranges — guardrails, quality first.
- Deforming (character/mob): manual retopo, loops around eyes/
  mouth/joints, shrinkwrap-project onto sculpt. Auto remesh
  loops do not follow deformation and collapse at joints.
- Static (rock/statue/ornament): QuadriFlow remesh, Preserve
  Sharp + symmetry, target face count set; or voxel remesh +
  decimate if faceted look fits pixel style.
- Decimate alone: fast, triangles, uneven — LODs/background only.
- Cleanup gate: merge by distance, non-manifold check, loose/
  interior faces deleted, normals out, scale applied, origin at
  feet/root, no n-gons in deforming mesh. Keep `_High` sculpt and
  `_Low` game mesh in same file, same transform, separate
  collections; high never ships.

## Marmor SDF sculpt-equivalent
Melted unions (`weld`/smooth sdf_union, blend ~half thinner limb)
are the scripted sculpt: cross-section lofts + smooth joins beat
stacked primitives. `to_mesh(voxel=~1/4 thinnest radius)`, then
smooth verts to kill voxel steps before paint. Sculpt order in
Marmor same as Blender: swellings -> creases -> detail -> smooth.
Marmor is GPL-3.0-or-later: use binary + read bundled guides on
demand (`marmor skills NAME`), never copy its text/code into repo
or skills. Keep `.pipe` source beside GLB (sculta-marmor-3d).

## Voxel route (vengi, MIT, installed)
`~/workspace/tools/bin/vengi-voxconvert` / `vengi-voxedit`
(0.4 CLI wrappers; see tools/ENV.md for version/GLIBC note).
- Good for: trees, rocks, chunky props, blockout masses, palette
  experiments. Weak for: Elyra/cast (voxel cubes fight chibi
  silhouette + cape/hair; careful low-poly is the law there).
- Palette-lock voxels to 64-colour palette from the start;
  recolouring a finished voxel model is a repaint.
- Export mesh, not cubes: greedy meshing merges coplanar faces
  (huge tri saving vs per-voxel cubes); hidden-face culling
  minimum. Verify exporter settings produce merged faces, count
  tris, compare vs budget. One material/atlas for all voxel props
  or draw calls explode (lod-optimization-3d).
- Voxel size = texel decision: voxel edge should land near 1
  screen pixel at 640 in typical view, else shimmer/mush. Test
  in-engine stepped pan, not in editor render.
- Animation: voxel parts rig (separate node meshes, pivot swing)
  only; skinned voxel deformation destroys the cube read.
- Alternatives rejected: MagicaVoxel free but closed/no
  redistribution, Win/Mac; Goxel GPL-3.0, quiet since 2024;
  Qubicle paid. vengi MIT + CLI + glTF export wins for agents.

## Generated/AI mesh intake
Tripo/Hyper3D/etc output is a sculpt, not a game asset: manifold
check -> voxel remesh if broken -> retopo/decimate to budget ->
re-palette to 64 -> rig check (rigging-animation-3d) -> 640 proof.
Free-plan terms/public-output rules checked before reliance.

## QC gate
Silhouette grey front/side/back + in-scene 640 stepped proof,
tri/material/draw count, manifold + retopo loop check if
deforming, palette check. IQC>=75 + style>=75, owner verdict
final, POCO NOT RUN until device proof.
