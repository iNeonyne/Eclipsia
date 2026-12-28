# Eclipsia P0 buildings batch A — candidates, not final

MODELS-NEEDED-CH1 P0 items 5/6/7. Script-driven Blender 5.2.4 headless
(`build_buildings.py`, reruns all three + contact sheet). Playbooks 03/69/04/41
sections: silhouette-first, 2 m module, 3 m storey, ~40° roofs, pixel
textures 128 px Closest, 1 unit = 1 m, origin ground centre, front = Blender
-Y (Godot +Z). Style/palette/scale anchored to existing
`house-blender-no-textures` (warm cream stone, terracotta tile, brown timber,
teal shutters/door, yellow emissive windows, chunky bevels; ~7.4×6.2 m,
5.5 m ridge) and `tree-3agents` (faceted bright-green blobs, ~5 m).
House/tree not remade. No characters, no purple corruption, white crystal
shrine only, max one navy banner with small red cross per prop.

| Model | LOD0 tris (budget) | LOD1 tris | COL tris | BBox m (incl. dressing) |
|---|---|---|---|---|
| prop_briar_inn (B4) | 4,240 (2,500–5,000) | 1,622 | 24 | 10.12 × 8.24 × 9.98 |
| prop_briar_cottage_alba (B5) | 3,796 (1,500–4,000) | 1,481 | 24 | 7.85 × 9.09 × 6.76 |
| prop_briar_shrine (B2) | 3,820 (2,000–4,000) | 1,526 | 60 | 8.60 × 7.40 × 6.50 |

Each: `.blend` + `.glb` (textures embedded, also in `textures/`), merged by
material (~17 LOD0 objects), separate meshes for inn blank hanging sign,
banners, shrine floating crystal + 2 shards. Collision proxy mesh
`COL-colonly` (Godot suffix per playbook 41; simple boxes, step/platform +
walls/columns/altar on shrine). LOD1 = decimate 0.45 duplicates named
`*_LOD1`, hide_render in .blend.

## Limits / not done
- Candidates only: no independent QC, no Blazium import/device/playtest proof.
- GLB contains LOD0 + LOD1 + COL stacked (glTF has no hide flag): engine
  wrapper must set visibility ranges / hide LOD1 at near range; COL relies on
  Godot `-colonly` import suffix being enabled.
- Box-primitive UVs are cross-layout subregions, so pixel textures read as
  cropped patterns per face (banner/sign fixed to full-face UV); texel density
  is approximate, not locked 64 px/m. No normal/emissive maps (emissive is
  material-level on windows/lanterns/crystal).
- Roofs are geometry shingle rows over a flat-texel prism; thatch/tile read
  chunky at iso but rows can look slatted close-up. Shrine crystal sits in the
  front bay over the altar; partly occluded by columns at some iso angles.
- 3 visual passes used (contact sheet `preview.png`, Cycles iso, all three);
  final banner-UV/crystal-bay fix rebuilt after pass 3, not re-inspected.
