# m2ch1path1 — Briarford path/terrain transition kit (Ch1) candidate

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z.

## Contents
- 18 visual meshes, each with `_LOD1` + `COL_` GLB (54 GLBs) + `ch1path_ground.glb` organic proof ground (context trees/bushes baked in, proof only).
- Dirt straight/bend/junction, cobble straight/bend/junction (signpost+lantern), forest path (roots/mushrooms), grass trail, transitions dirt↔cobble / grass↔dirt / forest↔grass, stone steps, timber steps+rail, ford stepping stones, ford plank+rope crossing, edge-stone row, mud/puddle+duckboards, dirt ramp bank with retaining stones.
- `anchors.json` (footprint/height/LOD/COL, entry/exit + junction lantern anchors), `stats.json`, `scene_placements.json` (18 placements), script `m2_ch1path1.py`.
- Proof: cobble town edge → dirt → junctions → forest floor → stream ford, steps/ramp banks, day+night 480x270; preview sheet of all 18 visuals.

## Verified
- All 55 GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; path ribbons faceted, edges jittered but formulaic.
- LOD1 is detail-omission/reduced counts, COL is thin footprint/box proxy — both untested in engine; walkable height/step logic NOT RUN.
- Water is opaque flat patches, no flow/transparency; painter-sort proof, composite glow, night grade only.
- Signpost boards blank (no text); scale vs Elyra/house and beside-real Robert-K NOT RUN.
