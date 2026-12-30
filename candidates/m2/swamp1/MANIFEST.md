# m2swamp1 — swamp biome (M2 candidate only)

**Maker-QC 46/60 = 76.7 ABOVE75 (maker-QC only).** Candidate only; look verdict
Neonyne's, independent QC owed, in-engine/Robert-K pipeline/device NOT RUN.
No raw store art, no spend/publish/push/integration. Not sent shared.

## Contents — 28 GLBs, 6,798 tris (20 new + 8 reused envkit2 verbatim)
Metres, +Y up, base y=0 (posts/roots extend below for submerged placement),
facing -Z, vertex colours, flat shading, muted Cainos. Python-authored
(`m2_swamp1.py`, in pack + workspace root); no Marmor/Blender claim.
All GLBs re-parsed (magic/length/tri-count) after write; see `stats.json`.

| mesh | tris | size m (x,y,z) | origin |
|---|---|---|---|
| env_bush_a | 224 | 1.66 x 0.858 x 1.207 | reused envkit2 verbatim |
| env_bush_berry_b | 296 | 1.662 x 0.858 x 1.259 | reused envkit2 verbatim |
| env_grass_dense_c | 114 | 0.576 x 0.445 x 0.742 | reused envkit2 verbatim |
| env_grass_tall_b | 66 | 0.484 x 0.665 x 0.711 | reused envkit2 verbatim |
| env_fern_clump | 84 | 1.034 x 0.712 x 1.107 | reused envkit2 verbatim |
| env_mushroom_cluster | 294 | 0.514 x 0.36 x 0.446 | reused envkit2 verbatim |
| env_flower_cream_a | 234 | 0.632 x 0.532 x 0.519 | reused envkit2 verbatim |
| env_flower_lilac_d | 234 | 0.522 x 0.568 x 0.565 | reused envkit2 verbatim |
| swamp_dead_tree_a | 422 | 3.24 x 3.668 x 1.546 | new swamp1 |
| swamp_dead_tree_b | 202 | 2.767 x 3.107 x 1.348 | new swamp1 |
| swamp_mangrove_c | 402 | 3.511 x 3.802 x 2.4 | new swamp1 |
| swamp_willow_d | 272 | 3.03 x 3.67 x 2.32 | new swamp1 |
| swamp_reeds_a | 244 | 1.121 x 1.515 x 1.067 | new swamp1 |
| swamp_reeds_b | 172 | 1.043 x 1.113 x 0.952 | new swamp1 |
| swamp_lily_patch | 384 | 1.829 x 0.203 x 1.483 | new swamp1 |
| swamp_water_patch | 120 | 3.134 x 0.037 x 2.276 | new swamp1 |
| swamp_boardwalk_straight | 396 | 1.55 x 1.588 x 3.113 | new swamp1 |
| swamp_boardwalk_corner | 357 | 2.975 x 2.11 x 2.938 | new swamp1 |
| swamp_boardwalk_ramp | 234 | 1.5 x 0.975 x 2.757 | new swamp1 |
| swamp_lantern_post | 108 | 0.923 x 2.085 x 0.515 | new swamp1 |
| swamp_stilt_hut | 348 | 3.285 x 4.13 x 3.54 | new swamp1 |
| swamp_moss_rock | 172 | 1.792 x 1.02 x 1.21 | new swamp1 |
| swamp_stump_shrooms | 486 | 1.413 x 0.985 x 1.098 | new swamp1 |
| swamp_fallen_log | 195 | 2.747 x 0.953 x 0.701 | new swamp1 |
| swamp_heron | 242 | 0.521 x 1.751 x 2.316 | new swamp1 |
| swamp_fog_wisp | 192 | 2.869 x 0.64 x 1.283 | new swamp1 |
| swamp_shrine_stone | 145 | 1.42 x 2.08 x 0.965 | new swamp1 |
| swamp_rowboat | 159 | 2.099 x 0.69 x 3.65 | new swamp1 |

Plus `anchors.json` (footprint/height, collision + boardwalk deck walk-surface
proposals, lantern/door/window/crystal anchors, LOD1 notes — no LOD meshes),
`stats.json`, `scene_placements.json` (86 placements), `preview_sheet.png`
(28 numbered), proof 480x270 day+night.

## Proof scene
S-curve boardwalk (straight/corner/ramp segments, rope rails, lantern posts)
crossing calm faceted water with mud/moss islands — no slab, no checkerboard.
Stilt hut back-left, crystal shrine stone right, rowboat + herons, dead trees /
mangroves / willows with hanging moss forming back+side walls, reeds/cattails
and lily patches flanking the walk, moss rocks/stumps/logs, fog wisps low over
water plus translucent fog bands. Night: warm still-light pools at boardwalk
lanterns + hut window, shrine crystal glow, fireflies (composite proof only).
Visually verified at 480x270 day+night: boardwalk curve, hut, dead-tree
silhouettes, reeds and lantern pools read; centre water stays calm.

## Maker-QC 46/60
Silhouette 8/10, palette/style-fit 7/10, density/context 8/10, detail 7/10,
technical (parse/base/anchors) 9/10, proof readability 7/10.

## Fails / NOT RUN
- Procedural Python forms; vertex-colour only, no textures/UV, no water/fog
  shader or animation; fog wisp is opaque vertex-colour geometry (proof renders
  it translucent — engine material/transparency NOT RUN).
- Canopy blobs repeat; hut walls plain, roof shingle strips crude; boardwalk
  centre reads busy where reeds overlap rails at 480x270.
- Heron/boat small at proof size; lily/water patches can read flat at zoom.
- Proof is Pillow painter-sort software render, not Robert-K pipeline/in-engine;
  COL/LOD/scale beside Elyra/house NOT RUN.
