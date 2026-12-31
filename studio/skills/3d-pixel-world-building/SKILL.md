---
name: 3d-pixel-world-building
description: 3D pixel world building in Blazium — modular low-poly buildings, terraced terrain/height, Watabou settlement layout in 3D, ProtonScatter density, interiors, collision, occlusion/fade behind buildings, MultiMesh/LOD budgets. Use for towns, terrain, props placement in 3D-pixel direction.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

> STALE MIRROR — SUPERSEDED (2026-12-31): operative skill is
> `~/workspace/custom-skills/3d-pixel-world-building/SKILL.md`. QC lock bar is now
> independent QC >=85 visual AND >=85 style (70-84 usable only,
> <70 redo; owner verdict final; maker never self-QC), superseding
> any 75/80/90 bar below. Kept as history, not authority.

# 3D Pixel World Building (Eclipsia, candidate)

## Layout law (carries from iso)
- Settlements start from a good Watabou natural roll reference, adapted
  to canon/height, never grid/arena skeletons. Briarford anchors: west
  ford/bridge entry, Market Green, Alba's Hearth. Azgaar = region plan.
- Height is mandatory: terraces/cliffs/stairs/ramps/bridges/retaining,
  not flat slab. No checker ground, no diorama slab edge in frame.
- Context-first: exact plot/neighbours/elevation/door/path/collision/
  scale/palette/light; proof in situ at game size.

## Building route
- ArrayMesh/GDScript modular assembly (walls, roofs both ridges, doors,
  windows lit, chimneys) + Marmor/Python props (well, stall, fence).
- Density beats detail: clutter, crates, barrels, signs, laundry, wood
  piles. Flat colour + toon bands; add vertex-colour/palette edge detail
  before textures. Texture only large readable patterns (roof bands).
- ProtonScatter 4.2.0 staged `~/workspace/tools/godot-addons/proton_scatter_src/`
  (MIT @7198cc0; demo textures not redistributable — don't ship them):
  scatter rocks/grass/props with exclusion shapes; bake/freeze before
  export if runtime cost shows. NOT integrated yet.
- Terrain: modular terraced meshes for Chapter 1 slice (authored height).
  Terrain3D (MIT, GDExtension) = later option for large landscapes;
  clone timed out 2026-12-30, NOT installed; HTerrain (MIT GDScript)
  alternative. Heightmap terrain fights crisp terraces — justify first.

## Gameplay geometry
- Collision = visible mesh footprint; door/path widths tested with
  character controller, not eyeballed.
- Occlusion: character behind building must not disappear — fade/roof
  cutaway/silhouette+ring (iso occlusion QC78 design carries as spec).
- Interiors: separate scenes or roof-hide; anchors for NPC/props.
- Navigation: NavigationRegion3D baked per area; stairs/bridges tested.

## Performance
- MultiMesh for trees/rocks/grass/fence repeats; chunk by area so
  frustum/occlusion culling can work (instances in one MultiMesh can't
  be culled individually).
- Shared materials, few texture atlases, LOD/visibility ranges on props.
- Occlusion culling baked occluders for interiors/dense town (Mobile
  benefits most; MultiMesh/CSG not baked as occluders).
- Budgets are chosen limits, state them; device proof decides.
