# m2ch1arena1 — Briarford outskirts combat arena kit (Ch1) candidate

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z. Scaffold adapted from own m2_forestch1.py.

## Contents
- 29 visual meshes, each with `_LOD1` + `COL_` GLB (87 GLBs) + `arena_ground.glb` organic clearing ground (dirt/dry centre, stone rim, path mouth toward Briarford).
- Arena kit: segmented telegraph ring (amber, r1.7m), violet ring (r1.15m), telegraph cone, telegraph lane; crystal cluster + single violet shard; cover rock, broken pillar, crate stack, barrel, banner posts, braziers; shrine, lantern posts, fence segments; oak/pine/round trees, bush, fern, grass, flowers, rocks, fallen log.
- Silhouettes for scale/read proof: Elyra (white bob, broken segmented gold halo, purple scarf + petal skirt, black gloves gold trim, thigh boots, crystal blade), wolf, slime, cultist — keyframe silhouettes only, no rig/animation claim.
- `anchors.json` (footprint/height/LOD/COL, shrine crystal+lanterns, lantern, Elyra halo/blade/scarf, telegraph ring centres/radii, brazier flame), `stats.json`, `scene_placements.json` (67 placements), script `m2_ch1arena1.py`.
- Proof: Briarford outskirts clearing, shrine back-centre, banners/braziers, telegraphs under Elyra/mobs, fences at arena mouth, tree line, calm edge density, day+night 480x270; preview sheet of all 29 visuals.

## Verified
- All 88 GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements; visually checked.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; canopy/telegraph/crystal forms formulaic, telegraphs flat opaque (no shader pulse/transparency).
- Elyra/mob silhouettes are proof-scale keyframes, face minimal at 480x270, no rig/animation/interpolation claim.
- LOD1 is detail-omission/reduced segments, COL is cylinder/box proxy (telegraph COL is thin box, walk-through intent untested) — both untested in engine.
- Painter-sort proof, composite shadows/glow, night grade only; no engine lighting/animation.
- Scale vs house and beside-real Robert-K NOT RUN.
