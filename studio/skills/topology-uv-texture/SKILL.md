---
name: topology-uv-texture
description: Eclipsia topology, retopology, UV and texture/vertex-colour work — when retopo is needed vs authored low-poly, QuadriFlow/decimate/manual choice, hard edges and split normals, palette-atlas and trim-sheet UVs, texel density at 640, vertex-colour painting, AO/normal baking, glTF export checks. Use for sculpt/AI/scan cleanup, unwrap, paint, bake, or mesh QA. Characters' deformation flow = blender-character/3d-character-modelling; prop design = 3d-environment-props.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Topology, UV & Texture (Eclipsia)

Locks win: 640 render, 64 palette, Marmor/Blender, Mobile on POCO,
candidate != done, QC >=75 + style >=75, user verdict final.
Core stance: **vertex colour / palette first, texture last.** At 640
most surfaces need flat palette blocks + baked AO, not a painted map.
Every texture added must earn its memory, draw state, and shimmer risk.

## Do you even need retopology?
- Authored low-poly (Marmor pipe, GDScript ArrayMesh, Blender box
  modelling): topology is already the design. No retopo — just QA
  (below) and UV/colour. Retopo-ing a clean prop only loses intent.
- Sculpt, AI-generated (Tripo/Hyper3D), scan, voxel conversion:
  retopo/reduce before game use. Preserve the source mesh untouched
  until the low mesh passes silhouette + colour + deformation checks;
  a remesh is a starting surface, not a finished asset.
- Target from final use: static prop (silhouette + shading only),
  deforming character (edge flow at joints/face — character skills own
  this), scatter (brutal triangle budget, LOD-friendly).

## Reduction method choice (Blender built-ins first)
- **QuadriFlow remesh**: organic/static props, scans; clean quads.
  Needs manifold input (voxel-remesh first if broken); loses UVs and
  shape keys — re-unwrap after. Inspect thin walls, holes, fingers/
  twigs for fusion; quad count lands roughly half the tri target.
- **Decimate (collapse)**: background props, LODs, AI meshes where
  shape/UVs must survive; triangles are fine for static game meshes.
  Watch boundary/silhouette drift and UV distortion; lock UV seams/
  material borders where the tool allows (planar mode for hard-surface
  with sharp/material/UV boundaries).
- **Manual retopo**: hero deforming meshes only. New mesh + Shrinkwrap
  (project) + face-project snapping over the source; loops around
  eyes/mouth, support loops at bending creases, poles away from
  curvature peaks. Expensive — justify against auto + cleanup.
- **gltfpack simplify** (`~/workspace/tools/bin/gltfpack`, meshoptimizer,
  MIT, already installed): `-si R` ratio simplification + cache/quantize
  optimisation for shipped GLBs. It merges/prunes nodes by default —
  verify node names, sockets, animations, and collision children
  survive, and re-import in Blazium before trusting output. Compressed
  modes (`-c/-cc`, KTX2 `-tc`) need loader/extension support proven in
  Blazium first; plain optimised GLB is the safe default.
- Rejected for now: paid UV packers/retopo add-ons (UVPackmaster,
  Zen UV class) and script-bearing skill packs — built-ins + this
  skill cover Chapter 1; revisit only on a named blocker, owner-approved.

## Topology QA (every mesh, any route)
- Manifold/watertight where the class needs it (Marmor `--strict`
  report: WT/NM/B, volume, bbox vs intended size); no internal faces,
  loose verts, zero-area faces, flipped normals, or non-uniform scale
  baked into the mesh. Apply transforms before UV/texel measurement.
- Triangle/vert count vs class budget (3d-environment-props); one
  material/surface per kit piece unless a second is justified.
- Hard edges: shade-flat / split normals on crisp forms (crates,
  architecture); smooth only where the form is round (canopy blobs,
  pots). Auto-smooth by angle (~40-60°) as a starting point, then
  eyeball at 640 — faceting that reads as style is fine, mush is not.
- Bevel/chamfer only edges that catch light at 640 (hero prop rims,
  step nosings); sub-pixel bevels are wasted tris and UV pain.
- Poles/ngons: harmless on flat static faces, harmful where they bend,
  shade, or bake. Triangulate before export; check the triangulation
  didn't flip a concave face's shading.

## Colour strategy (pick one per asset class, in this order)
1. **Vertex colour** (default): palette blocks, gradient/AO/wear,
   wind/tint masks in reserved channels. Zero texture memory, one
   shared material, crisp at any distance. Needs enough verts where
   colour changes — add edge loops for colour boundaries, that's the
   real cost. glTF `COLOR_0`; Godot material vertex-colour-as-albedo.
2. **Palette atlas UV**: UV islands parked on palette swatch centres
   (point-sampled). Same look, colour change = move island; risk =
   mip bleeding between swatches — pad swatches, Nearest, no/limited
   mips on the atlas, sample swatch centres never edges.
3. **Trim sheet**: one horizontally-tiling strip atlas textures a whole
   kit (beams, stone courses, roof bands, awning stripes). Make the
   sheet first, lay islands onto strips; strip heights snap to
   power-of-two; one material for the kit. Variation via vertex-colour
   dirt/moss mask + decals, or it reads samey.
4. **Unique painted texture**: hero/landmark/signage only. Small
   (256-512 class), palette-locked, Nearest. If a 512 map downsamples
   to mush at 640, it was vertex-colour work all along.
5. **Tiling PBR** (ambientCG/Poly Haven CC0): reference or heavily
   re-paletted large ground/wall only; raw realistic PBR breaks style.

## UV rules
- Seams hidden: undersides, backs, inner legs, under trim; cylinders
  cut at the back. Every intentional hard edge that will bake a normal
  map is also a UV seam, or the bake shows artifacts.
- Unwrap: angle-based with marked seams (authored), minimum-stretch
  for organics, smart/project for hard-surface dressing. Straighten
  rectangular islands so trims/pixel patterns align to the grid.
- Texel density consistent within a kit (spread <= ~1.3x); at 640 the
  absolute target is low — derive from screen size: a 1 m prop filling
  ~64 screen px needs only ~64-128 px of texture across it. Bigger
  maps buy shimmer and memory cost, not detail. State px/m chosen.
- Pack with pixel margin for mips (e.g. ~4 px at 512, ~8 px at 1024,
  scaled by lowest mip actually seen); pad island edges by extruding
  edge colour (bake margin / paint dilation) — black fringes = fail.
- Mirrored/stacked UVs save space but break unique bakes: offset the
  duplicate island +1 U during baking, restore after. Lightmap UV2
  only if lightmap baking is actually adopted; don't pay for it speculatively.
- Checker proof: grid texture on the evaluated mesh, screenshot at
  game size; stretching/seams visible there are visible to players.

## Painting & baking
- Paint routes, free first: Blender vertex paint / texture paint
  (GPL tool, output is ours), Krita (GPL-3 tool, installed; wrap-around
  mode for tileables/trim sheets), Pixelorama (MIT) for pixel patterns,
  Material Maker (MIT) for procedural tileables — then palette-lock
  the result to the 64. ArmorPaint: zlib source but paid binary —
  flagged, not adopted without owner approval. No Substance (paid).
- **Bake AO to vertex colour** (preferred): contact grounding, crevice
  darkening, canopy depth — no texture, no UV2, survives LOD. Bake
  from the high/source mesh or scene blockers; keep it warm/soft,
  never black crush (palette shadow colour, not #000).
- Normal-map bake (high->low) only for hero pieces whose relief reads
  at 640. Cage/extrusion distance tuned, margin set, tangent-space
  OpenGL convention for Godot/glTF; verify in Blazium Mobile (normal
  maps work there; the Forward+-only limit is the screen-space normal
  buffer for outlines, a different thing). If it doesn't read at 640,
  delete the map and keep the tris.
- Emission/lit windows: separate small emissive material or vertex
  channel mask + shader, day/night proof both states.
- Palette lock is a step, not a hope: quantise painted/baked colour
  to the 64 (script cleanup allowed; art itself stays authored),
  then re-proof — quantising can band gradients into stripes.

## Export checks (GLB -> Blazium)
Re-import fresh and verify: scale/orientation/pivot, material count,
vertex colours present, UV layer active, normals/tangents sane,
animations/sockets/collision naming intact, LOD generation on,
Nearest filtering set, no candidate/legacy pieces in the export.
Headless import PASS != looks right: in-scene 640 proof + independent
QC + user verdict close the asset, in that order.

Sources consulted 2026-12-30 (techniques reworded, nothing copied):
EL4CTEO/blender-skills retopology-UV material (MIT, same upstream as
installed blender-core; its scripts NOT installed — blender-core's
route table points at specialist tools that aren't on disk, so use
Blender built-ins directly), meshoptimizer/gltfpack docs (MIT),
Godot docs (vertex colour, decals, LOD), trim-sheet practice,
free-tool licence summaries (Krita GPL-3, Pixelorama/Material Maker MIT,
ArmorPaint zlib/paid binary).
