---
name: lod-optimization-3d
description: >
  LOD + optimization for Eclipsia 3D-pixel in Blazium on POCO: draw-call
  guardrail quality-first, chunk culling/HLOD, MultiMesh, merging,
  auto mesh LOD, impostors, shadow/overdraw budgets, gltfpack,
  texture compression. Use when building world/props or FPS/draw calls
  are questioned. Companions: blazium-performance (profiling),
  3d-pixel-world-building, android-device-proof.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# LOD & Optimization 3D (Eclipsia)

Quality first: budgets are guardrails, not walls. Exceed with
coordinator approval + device evidence; never cut visible quality
to hit a number. Candidate != done; IQC>=75 + owner verdict.

## The Eclipsia twist: fixed ortho camera changes everything
640x360 SubViewport, orthographic, near-constant camera distance.
Classic distance-LOD barely fires. The real levers, in order:
1. Don't draw it: frustum + chunk/room culling, occlusion.
2. Draw it once: merge static geometry, MultiMesh repeats.
3. Draw it cheap: fewer materials/shaders, no alpha overdraw,
   few shadow casters, small textures.
4. Simplify geometry last: at 640, tris are rarely the bottleneck;
   draw calls, overdraw and shadow passes are. A 20k-tri merged
   building can cost less than twenty 200-tri props.

## Budgets (starting guardrails, POCO X6 Pro class)
- Draw calls: <=500 adopted guardrail for slice scene; investigate
  >300, prove on device before accepting >500. Count shadow pass
  separately — casters roughly double their calls.
- Real lights: <=8, fake pools otherwise (style law). Transparent
  objects: count them; each is a sort + overdraw cost.
- Tris: no hard cap; flag hero char >15k, prop >3k, building >20k
  for justification, not automatic rejection.
- Textures: 64-colour palette, flat colour/vertex colour first;
  atlas shared materials; ASTC/ETC2 VRAM compression on Android,
  Nearest where pixel-crisp, mipmaps on anything minified.
Measure with Monitors (draw calls, primitives, frame/physics ms)
+ visual profiler before/after, one change at a time. Editor FPS
is not evidence; POCO proof is (android-device-proof).

## Culling & HLOD
- Chunk the world (street/room/terrace cells): VisibleOnScreen /
  visibility notifiers or manual chunk toggling by player cell.
  Whole-map-always-drawn is the default failure.
- OccluderInstance3D with baked simple occluders (building shells,
  cliffs) where interiors/behind-wall geometry is heavy. CPU
  raster occlusion: only pays if it culls a lot; measure.
- visibility_range_begin/end (+ margins, fade Disabled = fastest;
  Self/Dependencies fade forces transparency) for hand-made LOD
  swaps and small-prop fade-out. With ortho camera, drive ranges
  by screen size / cell distance, test the switch at 640: a pop
  invisible at 640 is acceptable, a silhouette pop is not.
- HLOD: distant cluster (houses, forest edge) swaps to one merged
  low mesh / impostor card. Build from LOD2 parts, same palette.

## Instancing & merging (biggest draw-call lever)
- MultiMeshInstance3D for repeats: trees, rocks, fence, grass,
  lamps, crates. One draw per mesh+material. Chunk MultiMeshes
  per cell or frustum culling is all-or-nothing for the whole set.
  Per-instance colour via instance colours, not new materials.
- Merge static, same-material geometry per chunk (buildings,
  trim, ground detail) into few ArrayMeshes. Keep collision as
  separate simple shapes; never collide against render mesh.
- Shared materials everywhere: one material = one batch group.
  Unique material per prop silently multiplies calls + shader
  compiles. Palette material library, instance uniforms for tint.
- Animated/skinned things cannot merge; keep their part count low
  (see rigging-animation-3d hybrid rig).

## Mesh LOD generation
- Godot/Blazium auto mesh LOD on import (meshoptimizer-based):
  screen-error threshold (~1px default) + per-node LOD bias.
  Good default for organic props; check silhouette at 640, auto
  simplify eats thin parts first (halo segments, rails, branches).
- Hand LODs when silhouette matters: LOD0 full, LOD1 ~40-50%,
  LOD2 ~10-15% / impostor. Each level ~3x lighter than previous.
  Preserve outline-critical edges; drop interior detail first.
- gltfpack 1.3 installed (`~/workspace/tools/bin/gltfpack`, MIT):
  `-si R` simplify ratio, merges meshes, quantizes, resamples
  animation. CAUTION: `-c/-cc` needs EXT_meshopt_compression and
  `-tc` KHR_texture_basisu support in Blazium — verify import of
  a test file before pipeline use; uncompressed output is safe.
  Never gltfpack the master; output is a derived shipping file,
  re-import + visual diff at 640 mandatory.
- Decimate in Blender/Marmor for source-level LODs; keep LODs as
  named variants, never overwrite LOD0 (variants kept, owner rule).

## Shadows, transparency, overdraw
- Shadow casters: hero + buildings + big props only. Small props,
  grass, trim: cast off, fake blob/AO decal instead. One
  directional shadow, tight ortho shadow camera to visible cell.
- Alpha cards (foliage, effects): overdraw at 640 still costs fill;
  alpha-scissor/cutout over blend where possible, trim card
  bounds tight to silhouette, limit stacked layers.
- Outline pass (inverted hull) doubles character draws: count it.
  Depth-outline shader only if renderer supports it on Mobile.

## Streaming / memory
- Load per chapter/cell, free far cells; no whole-world residency
  assumption, no hard RAM cap either — measure POCO resident.
- GLBs local until QC-pass (LFS budget); shipping pack contains
  only locked assets, no candidates/legacy variants.

## QC gate
Report per scene: draw calls (main+shadow), tris, transparent
count, lights, texture MB, frame ms editor + POCO (or NOT RUN).
Before/after numbers for every optimization claim; visual diff
at 640 proving quality did not drop. IQC>=75 + owner verdict.
