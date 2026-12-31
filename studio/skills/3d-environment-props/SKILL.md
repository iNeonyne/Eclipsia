> REBASED 2026-12-31: 1080p, QC85+85 below85 do not show owner unless asked, money excluded, GitHub centre PROPS-ENV-PIPELINE incl. Sunset style (voxel diorama, timber, warm radial lamp pools, fog/fake tilt-shift, dense detail, tiny sprite, own implementation) + env validator style gate. Parametric/no hand-drawn. 640 below = history.

---
name: 3d-environment-props
description: Eclipsia 3D environment and prop construction — hero/modular/dressing/scatter taxonomy, modular kit grid/sockets/pivots, prop silhouette recipes at 640, vegetation geometry vs alpha cards, ground/path blending, decals, variation, collision proxies, LOD/MultiMesh/visibility budgets on POCO. Use when making or placing buildings' parts, props, clutter, trees, rocks, fences, market dressing. Layout/terrain = 3d-pixel-world-building; mesh cleanup/UV/paint = topology-uv-texture; render/camera = 3d-pixel-art.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# 3D Environment & Props (Eclipsia)

Locks win: 640 internal render, 64-colour palette, Marmor/Blender/code
routes, Mobile renderer on POCO, candidate != done, QC >=85 + style >=85,
maker never self-QC, user look verdict final, device proof before scale.
Detail without noise: density of readable shapes, not surface fiddliness.
At 640 a prop is judged by silhouette + 2-4 colour blocks; anything
smaller than ~2 screen px is decoration for the maker, not the player.

## Taxonomy first (decides budget, route, proof)
- **Hero/landmark** (Alba's Hearth front, well, bridge, shrine): unique,
  context-first, concept/reference approved before build, in-situ proof.
- **Modular kit** (walls, roofs, stairs, fences, stalls): grid-snapped
  pieces that combine; one shared material/atlas; tested in combination,
  not alone.
- **Dressing** (crates, barrels, sacks, signs, laundry, wood piles):
  reusable, cheap, variation by transform/tint; fills plots so towns
  read lived-in, never blocks door/path.
- **Scatter** (grass tufts, pebbles, flowers, rubble): MultiMesh,
  visibility-ranged, no collision, no individual nodes.

Chosen starting budgets (guardrails, device proof decides, state when
exceeded for quality): dressing 50-400 tris, scatter 20-200, modular
piece 100-800, hero prop 500-2500, tree 300-1500. One material per kit;
draw calls matter more than tris on POCO — merge/instance before
decimating a readable silhouette into mush.

## Modular kit rules
- One grid for the kit (e.g. 0.5 m / 1 m module, wall height, door
  1x2.2 m class): pieces snap with no gaps/overlaps at joints; test a
  corner, a T-junction, and a height change, not just a straight run.
- Pivot = placement logic: ground-centre for props/scatter (stands on
  terrain with zero offset), hinge edge for doors/gates, socket point
  for attachables (lantern on post, sign on bracket). Name sockets in
  the source (.pipe/.blend/GDScript), not from memory.
- Origin/orientation/scale consistent across the kit (forward = -Z in
  Godot convention, 1 unit = 1 m, transforms applied before export).
- Roof/wall/trim overhangs hide seams; a deliberate shadow gap or trim
  strip beats two flush planes z-fighting. Offset coplanar faces.
- Variant by parameter/seed (Marmor/Python) or tint/rotation/scale
  0.9-1.1 — never by forking near-duplicate meshes that drift apart.

## Prop construction (silhouette recipes)
- Block the big masses first, proof at 640 in context, then add the
  one detail that names the object (barrel hoops, crate cross-brace,
  well crank + bucket, stall awning stripes). If it needs a label to
  read, fix silhouette/colour, not texture detail.
- Exaggerate: chunky legs/posts, oversized handles/knobs, readable
  gaps between parts. Thin real-world proportions vanish at 640.
- Colour-block from the 64 palette via vertex colour / palette atlas
  (see topology-uv-texture); texture only for large patterns (awning
  stripes, roof bands, sign glyphs). Flat grounds, busy objects.
- Grounding: contact shadow/AO baked to vertex colour or a blob decal,
  slight embed into ground (no floating, no hard intersection line
  through a path). Floating parts = automatic QC fail.
- Interactables read differently from dressing: consistent accent
  colour/light, clear approach space, collision matches visible bulk.

## Vegetation
- At 640 chunky geometry usually beats alpha cards: blob/icosphere
  canopy clusters + tapered trunk read as stylised trees, sort cleanly,
  cast honest shadows, no alpha overdraw. Try geometry first.
- Cards when needed (grass, reeds, leafy fringe): alpha **scissor**
  (cutout), never alpha blend for mass foliage (sorting + overdraw on
  tile GPUs); trim card geometry tight to the leaf shape — transparent
  pixels cost like visible ones; double-sided; threshold tuned in
  engine (~0.3 starting point), Nearest filtering.
- Canopy shading: bend card/blob normals toward canopy centre
  (radial normals) so the crown shades as one volume, not confetti.
- Wind: weight in a reserved vertex-colour channel (0 trunk/base,
  1 tips) + shader sway; stepped/quantised time to match pixel motion.
  Reserve the channel in the palette plan — don't also use it for tint.
- Grass/ground cover: root colour near ground colour, tip lighter;
  MultiMesh in area chunks, short visibility range with fade margin.

## Ground, paths, blending
- Paths are authored shapes (spline/ribbon mesh or painted vertex
  colour on subdivided ground), edges softened by scatter stones/tufts,
  not a hard texture rectangle. Path width tested with the controller.
- Vertex-colour blending (dirt/moss/wear masks) breaks tiling for free;
  keep masks chunky — fine noise becomes shimmer at 640.
- Decals (Godot `Decal`, Mobile + Forward+, not Compatibility):
  weathering, mud, posters, blob shadows, rugs. Projected, so they
  follow underlying geometry; set cull mask/layers so a ground decal
  doesn't paint the props standing on it. Distance-fade small decals.
- Terrace/cliff edges get retaining stones, roots, or trim geometry —
  a raw stretched ground texture on a cliff face is a QC fail.

## Placement & density
- Dress in clusters with a reason (work corner, market stall spill,
  woodpile by the hearth), leave negative space on paths/greens.
  Uniform scatter everywhere = noise; empty plots = unfinished.
- Vary rotation, scale, tint per instance (MultiMesh instance colour);
  mirrored/rotated kit pieces hide repetition. Fixed seed per area so
  proofs are reproducible.
- Scatter with exclusion shapes (paths, doors, interiors, water):
  ProtonScatter staged (MIT, demo textures not shippable) or own
  seeded GDScript; bake/freeze placement if runtime cost shows.

## Collision, LOD, culling
- Collision proxy simpler than visual mesh: box/capsule/convex hull per
  prop class; scatter gets none; fences/hedges block as one run.
  Door/path widths and stair steps tested with the character, in scene.
- Godot import LOD generation on for GLBs; tune threshold/bias only
  when popping is seen in proof. Small dressing: visibility range end
  + fade margin instead of hand-made LODs. Hero/landmark: no fade-out.
- MultiMesh chunked by area (no per-instance frustum culling; one
  giant batch defeats culling and forces worst-case LOD). Tight
  custom AABB per chunk. Shared materials across the whole kit.
- Shadows: only casters that read at 640; tiny scatter cast = off.
  Static town dressing prefers baked/blob contact shadow over real
  shadow-map cost. Count shadow-casting lights before adding props.

## Reference / donor assets (cherry-pick, licence per item)
Check first whether an existing asset fills the role with small changes
(owner rule); adapt to palette/silhouette, never ship recognisable
generic kits as final Eclipsia art.
- Kenney kits — CC0 (asset pages), reference/test/donor geometry.
- Quaternius — CC0 on some packs, QAL on others (commercial use OK,
  no redistributing/reselling the assets): read the pack page, record
  which licence the exact download carried. QAL files stay out of any
  public repo asset dump.
- KayKit free packs — CC0 per pack page; gradient-atlas style must be
  re-paletted to the 64 before it can pass style QC.
- Poly Haven / ambientCG — CC0, realistic PBR: texture/HDRI reference
  only; raw realism breaks the pixel look if shipped as-is.
Record source + licence + what was changed in the asset ledger row.

## Proof / QC gate
In-situ screenshot at 640 (upscaled Nearest) day + night/lamp light,
neighbours visible, character for scale; wireframe/budget numbers;
collision walk test; draw-call count before/after for scatter/kit.
FAIL axes named (silhouette, palette, floating, z-fight, path blocked,
overdraw). Candidate until integration + user verdict + device proof.

Sources consulted 2026-12-30 (techniques reworded, nothing copied):
Godot docs (Decal, MultiMesh, LOD/visibility), trim-sheet/modular-kit
practice, alpha-scissor foliage practice, CC0 library licence pages
(Kenney/Quaternius/KayKit/Poly Haven/ambientCG summaries).
