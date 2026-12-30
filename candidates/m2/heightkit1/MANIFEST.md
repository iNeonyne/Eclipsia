# m2heightkit1 — Briarford terrain-height kit (candidate only)
Chapter 1 integration kit: organic arc terraces, curved retaining wall,
winding stone + timber stairs, switchback ramp + path, faceted cliffs,
raised stone house foundations with door steps, bridge abutments + arched
plank deck, shipped hillside ground w/ bent dirt street. No grey slab,
no checker, no flat bands (risers/strata jittered, stone courses offset).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
pipeline NOT RUN. No raw/spend/publish/push/integration. Not sent shared.
Python-authored GLBs (not Marmor/Blender, disclosed), vertex colours flat,
muted Cainos (grass #72751B, path #7C7B6E/#939189, stone #5F554C-#94928B),
metres +Y base y=0 front -Z. Each kit mesh: visual + _LOD1 + COL_ proxy.
## Contents 13 kit GLBs (+LOD1+COL each), 6794 visual tris
| name | tris | LOD1 | size m | height levels |
|---|---|---|---|---|
| height_terrace_a | 426 | 126 | 4.554x1.39x1.342 | [0.4, 0.8, 1.2] |
| height_terrace_b | 426 | 126 | 4.52x1.39x1.338 | [0.4, 0.8, 1.2] |
| height_retaining_curve | 214 | 32 | 4.4x1.37x1.897 | [1.15] |
| height_stairs_stone | 250 | 140 | 3.021x1.55x4.21 | [1.42] |
| height_stairs_timber | 362 | 150 | 1.606x2.582x3.719 | [1.43] |
| height_ramp_switchback | 294 | 102 | 3.74x1.321x3.62 | [0.67, 1.29] |
| height_cliff_a | 284 | 66 | 4.219x2.249x2.947 | [2.0] |
| height_cliff_b | 284 | 66 | 4.257x1.761x2.932 | [1.5] |
| height_foundation_a | 1136 | 762 | 4.0x0.72x4.208 | [0.55] |
| height_foundation_b | 1166 | 772 | 4.0x1.12x4.801 | [0.95] |
| height_bridge_abutments | 614 | 294 | 2.3x2.096x5.8 | [1.17, 1.5] |
| height_path_switchback | 186 | 36 | 4.342x1.425x3.932 | [1.41] |
| height_hillside_ground | 1152 | 338 | 14.225x2.373x10.235 | [0.0, 1.4, 2.0] |
Reuse verbatim (sha256-verified, labelled): reuse_house_cottage.glb <- m2housekit2/house_cottage.glb, reuse_house_elder.glb <- m2housekit2/house_elder.glb, reuse_env_tree_oak_a.glb <- m2housekit2/env_tree_oak_a.glb, reuse_env_tree_pine_b.glb <- m2housekit2/env_tree_pine_b.glb, reuse_briar_lamp_post.glb <- m2housekit2/briar_lamp_post.glb, reuse_briar_fence_gate.glb <- m2housekit2/briar_fence_gate.glb, reuse_env_bush_a.glb <- m2housekit2/env_bush_a.glb
Proof: Briarford hillside street 480x270 day+night — houses on raised
foundations at two levels, terraces/retaining/cliffs back, stone+timber
stairs, switchback ramp/path, bridge abutments front, trees/lamps/fence.
anchors.json: height levels, door/stair/path anchors per mesh.
## Maker QC 45/60 = 75.0 AT75 (maker-QC only)
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5
Style-fit blocker; Lane A verdict governs.
Fails: procedural Python forms; vertex-colour only, no textures/UV; cliff
strata still banded at zoom; COL single-box proxies untested; LOD1 segment
reduction only; painter-sort proof, night grade + lamp glow composite, no
shadows/AO; house-to-foundation fit eyeballed in proof, scale vs Elyra and
beside-real Robert-K NOT RUN; walkability/step heights not engine-tested; cliffs largely occluded by houses/trees in proof (visible in preview sheet).
