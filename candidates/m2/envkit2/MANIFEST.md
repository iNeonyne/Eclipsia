# m2envkit2 — M2 environment kit, context fix (candidate only)

Lane B ART+ENV, M2 studio rebuild. Fixes Lane A FAIL75 on m2envkit1:
"proof sparse flat diamond, ground empty" — denser clustered placement,
ground variation, calm readability kept. **Candidate only, look verdict
Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN**
(proof is a Python software render at 480×270, not the engine).
No raw store art, no spend/publish/push/integration. Not sent shared.

## Method (honest)
envkit1's 20 GLBs reused **verbatim** (byte-identical copies, hash-checked
in build; parsed back for proof rendering). 10 new Python-generated GLBs
(`m2_envkit2.py`, source kept in pack), **not** Marmor/Blender — disclosed.
Vertex colours, flat shading, muted Cainos-leaning palette. Metres, +Y up,
base y=0, facing -Z.

## What changed vs envkit1 proof
- 107 placements (was 20, each variant once): back treeline + far row,
  mid-left/mid-right clusters, path-flank grass/flower groups, foreground
  corners, edge clusters. Centre S-curve path kept clear for readability.
- Ground fills frame to a horizon (camera-aligned varied ground, no
  floating diamond): low-frequency olive/moss/dry variation, dirt path
  shoulders, warm stepping-stone path fading at back.
- New ground-variation meshes placed throughout: moss/dirt/dry-grass
  patches, leaf litter, path stones, path pebbles; plus fern clump, stump,
  fallen log, mushroom cluster for cluster density.
- Contact shadows under non-flat placements; distant hill/pine backdrop
  (proof backdrop only, not a shipped mesh).
- Night: same scene, warm still-light pools (composite proof only).

## Contents — 30 meshes, 4960 tris total
| mesh | tris | size m (x×y×z) | origin |
|---|---|---|---|
| env_bush_a | 224 | 1.66×0.858×1.207 | reused envkit1 verbatim |
| env_bush_berry_b | 296 | 1.662×0.858×1.259 | reused envkit1 verbatim |
| env_bush_small_d | 224 | 1.377×0.712×1.261 | reused envkit1 verbatim |
| env_bush_wide_c | 224 | 1.942×1.158×1.305 | reused envkit1 verbatim |
| env_flower_cream_a | 234 | 0.632×0.532×0.519 | reused envkit1 verbatim |
| env_flower_gold_c | 234 | 0.539×0.543×0.727 | reused envkit1 verbatim |
| env_flower_lilac_d | 234 | 0.522×0.568×0.565 | reused envkit1 verbatim |
| env_flower_rose_b | 234 | 0.657×0.587×0.616 | reused envkit1 verbatim |
| env_grass_a | 78 | 0.59×0.499×0.527 | reused envkit1 verbatim |
| env_grass_dense_c | 114 | 0.576×0.445×0.742 | reused envkit1 verbatim |
| env_grass_sparse_d | 42 | 0.649×0.553×0.513 | reused envkit1 verbatim |
| env_grass_tall_b | 66 | 0.484×0.665×0.711 | reused envkit1 verbatim |
| env_rock_a | 148 | 1.327×0.96×0.999 | reused envkit1 verbatim |
| env_rock_bare_d | 106 | 1.259×1.1×1.106 | reused envkit1 verbatim |
| env_rock_flat_c | 148 | 1.628×0.6×1.269 | reused envkit1 verbatim |
| env_rock_tall_b | 148 | 0.827×1.56×0.711 | reused envkit1 verbatim |
| env_tree_birch_c | 252 | 2.453×3.8×1.629 | reused envkit1 verbatim |
| env_tree_oak_a | 346 | 3.243×4.15×2.565 | reused envkit1 verbatim |
| env_tree_pine_b | 93 | 2.099×3.7×2.099 | reused envkit1 verbatim |
| env_tree_round_d | 213 | 3.126×2.95×2.457 | reused envkit1 verbatim |
| env_ground_moss | 30 | 1.958×0.04×1.486 | new envkit2 |
| env_ground_dirt | 30 | 1.514×0.04×1.463 | new envkit2 |
| env_ground_drygrass | 30 | 2.106×0.04×1.436 | new envkit2 |
| env_leaf_litter | 142 | 1.694×0.058×1.361 | new envkit2 |
| env_path_stones | 240 | 0.744×0.11×2.048 | new envkit2 |
| env_path_pebbles | 128 | 1.362×0.09×2.138 | new envkit2 |
| env_fern_clump | 84 | 1.034×0.712×1.107 | new envkit2 |
| env_stump | 192 | 0.97×0.52×0.815 | new envkit2 |
| env_fallen_log | 132 | 1.9×0.54×0.6 | new envkit2 |
| env_mushroom_cluster | 294 | 0.514×0.36×0.446 | new envkit2 |

All 30 GLBs re-parsed after write/copy (magic/length/tri count verified).

## Proof
- `proof_scene_480x270_day.png` / `_night.png` — 107-placement clustered
  scene, visually checked day+night: dense but calm, path readable,
  ground varied, no sparse/flat-diamond/empty-ground read.
- `preview_sheet.png` — all 30 isolated, NEW tagged, tri counts.
- `scene_placements.json` — the 107 proof placements (mesh/x/z/scale/rot).
- `anchors.json` — footprint/height, collision cylinder (trees/rocks/
  stump/log) or walkthrough, LOD1 notes, y-sort base origin.
- `stats.json` — per-mesh tris/size/bytes/origin.

## COL / LOD
Collision proposals in anchors.json only, **not engine-tested**. LOD1:
halve blob rings/segments, drop berries/petals/pebbles, grass/flower/fern
to crossed cards, ground patches to decals. No LOD meshes shipped.

## Maker QC 47/60 = 78.3 ABOVE75 (maker-QC only, style-fit blocker)
variety 8 · silhouette/faceted 8 · palette muted 8 · density/context 8 ·
pack/proof 8 · Robert-K/Cainos exact 5.
Fails: procedural Python forms, canopy blobs repeat across variants;
vertex colour only, no bark/leaf texture; pine tiers smooth cones;
flowers/grass read small at 480×270; ground patches can read as flat
plates at some angles; proof renderer painter-sort, backdrop/shadows/
night pools are composites, not engine light; scale vs Elyra/house
unproven in-engine; beside-real Robert-K NOT RUN.
