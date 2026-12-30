# m2briarterrace1 — Briarford terraced street/height integration (candidate only)
Chapter 1 integration kit: shipped hillside street ground w/ bent dirt
street, organic arc terrace levels, curved stone + timber-crib retaining
walls, winding stone + timber stairs, cobble ramp + switchback ramp,
raised stone house foundations with door steps, stepped garden beds,
stone drain channel w/ timber grates, organic paved landing plaza.
Houses backdrop (reuse, shingle/timber/stone base/lit windows).
No checker, no slab, no grey bands, no blank foreground blockers —
foreground is open plaza/ramp/drain/garden, houses read at back levels.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
pipeline NOT RUN. No raw/spend/publish/push/integration. Not sent shared.
Python-authored GLBs (not Marmor/Blender, disclosed), scaffold adapted
from m2_heightkit1.py; terrace/retaining/stairs/foundation builders
adapted, timber retaining/cobble ramp/garden/drain/plaza new.
Vertex colours flat, muted Cainos (grass #72751B, path #7C7B6E/#939189,
stone #5F554C-#94928B), metres +Y base y=0 front -Z.
Each kit mesh: visual + _LOD1 + COL_ proxy.
## Contents 14 kit GLBs (+LOD1+COL each), 7248 visual tris
| name | tris | LOD1 | size m | height levels |
|---|---|---|---|---|
| terrace_street_ground | 1152 | 338 | 14.233x2.358x10.218 | [0.0, 1.4, 2.0] |
| terrace_level_a | 426 | 126 | 4.569x1.39x1.481 | [0.4, 0.8, 1.2] |
| terrace_level_b | 426 | 126 | 4.587x1.39x1.472 | [0.4, 0.8, 1.2] |
| terrace_retaining_stone | 214 | 32 | 4.4x1.37x1.927 | [1.15] |
| terrace_retaining_timber | 224 | 32 | 4.4x1.2x1.779 | [1.0] |
| terrace_stairs_stone | 250 | 140 | 3.021x1.55x4.21 | [1.42] |
| terrace_stairs_timber | 362 | 150 | 1.606x2.582x3.719 | [1.43] |
| terrace_ramp_cobble | 350 | 60 | 2.626x1.21x4.114 | [1.1] |
| terrace_ramp_switchback | 294 | 102 | 3.74x1.321x3.62 | [0.67, 1.29] |
| terrace_foundation_a | 1126 | 732 | 4.024x0.72x4.199 | [0.55] |
| terrace_foundation_b | 1136 | 752 | 4.056x1.12x4.809 | [0.95] |
| terrace_garden_beds | 724 | 324 | 3.8x1.688x2.789 | [0.4, 0.82, 1.24] |
| terrace_drain_channel | 230 | 50 | 2.199x0.66x3.6 | [0.54] |
| terrace_landing_plaza | 334 | 148 | 3.711x0.56x2.969 | [0.14] |
Reuse verbatim (sha256-verified, labelled): reuse_house_cottage.glb <- m2briarstreet2/briar_house_cottage.glb, reuse_house_tall.glb <- m2briarstreet2/briar_house_tall.glb, reuse_house_wide.glb <- m2briarstreet2/briar_house_wide.glb, reuse_house_narrow.glb <- m2briarstreet2/briar_house_narrow.glb, reuse_briar_tree.glb <- m2briarstreet2/briar_tree.glb, reuse_briar_lamp.glb <- m2briarstreet2/briar_lamp.glb, reuse_briar_fence_run.glb <- m2briarstreet2/briar_fence_run.glb, reuse_env_bush_a.glb <- m2briarstreet2/env_bush_a.glb, reuse_briar_bench.glb <- m2briarstreet2/briar_bench.glb
Proof: Briarford terraced street 480x270 day+night — houses on raised
foundations at back levels, terraces/retaining behind, stone+timber
stairs, cobble + switchback ramps, garden beds, drain, landing plaza
open foreground, trees/lamps/fence/bench, calm density.
anchors.json: height levels, door/stair/path anchors per mesh.
scene_placements.json: integration placements for proof composition.
## Maker QC 45/60 = 75.0 AT75 (maker-QC only)
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5
Style-fit blocker; Lane A verdict governs.
Fails: procedural Python forms; vertex-colour only, no textures/UV;
terrace risers still banded at zoom; COL single-box proxies untested;
LOD1 segment reduction only; painter-sort proof, night grade + lamp glow
composite, no shadows/AO; house-to-foundation fit eyeballed in proof,
scale vs Elyra and beside-real Robert-K NOT RUN; walkability/step/ramp
heights not engine-tested; drain water is dark stone insets, no flow; terraces/retaining partly occluded by houses/trees in proof (clear in preview sheet); ground reads as floating island edge at frame sides.
