# m2farm1 — farm biome (M2 candidate only)

**Maker QC 45/60 = 75.0 AT75** (variety 9 · silhouette 8 · palette/style 8 · scale/read 7 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No raw store art, no spend/publish/push/integration.

Low-poly Robert-K direction, muted Cainos palette, Python-authored GLBs (not Marmor/Blender), vertex colours, flat shading, metres +Y up, base y=0, facing −Z. 23 meshes, 11256 tris total, 59 scene placements (`scene_placements.json`), collision/LOD1 proposals in `anchors.json`, per-mesh stats in `stats.json`. All GLBs re-parsed post-write (magic/length/tri-count match).

Contents: gambrel-roof barn (board walls, X-brace double doors, hay loft + pulley, lit windows, lean-to hay shelter, weathervane), banded silo, fence run + ajar gate with sign board, wheat patch (30 stalks + grain heads), veg rows on soil ridges, pumpkin patch, scarecrow with crow, round hay bale (rope bands), hay stack, stone well (roller/bucket/shingle roof), spoked-wheel cart loaded hay/pumpkins/sacks, water trough, chicken coop + ramp, chickens ×2 colourways, cow (patches/horns/udder/collar), pig (curly tail, mud patch), apple orchard tree + harvest basket, crates/sacks, beehive + bees, soil/grass patches.

Proof: `proof_scene_480x270_day.png` / `_night.png` — barn+silo back, wheat field left with scarecrow/hay, veg/pumpkin rows right, orchard, fences+gate, curved dirt lane, well/cart/coop yard, cows/pigs/chickens pasture, ground fills frame, night warm still-light pools (composite). `preview_sheet.png` 23 numbered meshes. Visually verified day+night at 480×270: barn X-doors/silo/wheat/veg/fences read, calm density, no slab/checker ground (soft field rows only).

| mesh | tris | size m (x×y×z) |
|---|---|---|
| farm_barn | 1396 | 7.46×5.88×5.445 |
| farm_silo | 308 | 1.94×6.07×1.97 |
| farm_fence_run | 196 | 3.741×1.256×0.186 |
| farm_fence_gate | 158 | 2.926×1.69×0.785 |
| farm_wheat_patch | 1116 | 2.523×0.961×2.136 |
| farm_veg_rows | 1350 | 2.595×0.67×2.236 |
| farm_pumpkin_patch | 878 | 2.569×0.706×1.939 |
| farm_scarecrow | 388 | 2.12×2.42×0.799 |
| farm_hay_bale | 448 | 1.691×1.155×1.269 |
| farm_hay_stack | 148 | 2.4×2.612×2.399 |
| farm_well | 490 | 2.213×2.68×1.768 |
| farm_cart | 854 | 2.18×1.921×3.803 |
| farm_trough | 204 | 1.92×0.74×0.68 |
| farm_chicken_coop | 460 | 2.421×2.39×2.903 |
| farm_chicken_white | 200 | 0.413×0.7×0.758 |
| farm_chicken_brown | 200 | 0.413×0.7×0.758 |
| farm_cow | 698 | 1.16×1.748×2.832 |
| farm_pig | 426 | 1.911×1.201×1.984 |
| farm_orchard_tree | 444 | 3.33×3.962×2.082 |
| farm_crates_sacks | 363 | 2.394×1.54×1.375 |
| farm_beehive | 144 | 1.37×1.85×1.2 |
| farm_soil_patch | 174 | 2.118×0.32×2.287 |
| farm_grass_patch | 213 | 2.549×0.548×1.685 |

Fails: procedural Python forms; wheat patch still noisy/pale at 480×270 and tri-heavy (1116t); field row striping strong in back field; veg patch busy bottom-right; animals/chickens small, static, no rig/animation; barn roof slabs segmented-regular, lean-to hidden in proof angle; vertex-colour only, no textures/UV; proof is Pillow painter-sort composite (backdrop hills, contact shadows, night pools), not Robert-K pipeline; COL/LOD1 proposals untested; scale vs Elyra/house NOT RUN.
