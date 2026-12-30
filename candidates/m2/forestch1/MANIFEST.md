# m2forestch1 — Briarford outskirts forest path kit (Ch1) candidate

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z.

## Contents
- 20 visual meshes, each with `_LOD1` + `COL_` GLB (60 GLBs) + `forestch_ground.glb` organic ground/path.
- Trees: oak/pine/birch/round/sapling (faceted canopies); bushes + berry bush; fern, grass tuft, flower patch; rock + tall rock; fallen log, stump, mushrooms; shrine (crystal + lanterns), lantern post, fence segment, Briarford signpost, path stones.
- `anchors.json` (footprint/height/LOD/COL, shrine crystal+lantern and lantern anchors), `stats.json`, `scene_placements.json` (80 placements), script `m2_forestch1.py`.
- Proof: calm clustered forest path to shrine clearing, fence/signpost toward Briarford, day+night 480x270; preview sheet of all 20 visuals.

## Verified
- All 61 GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; canopy blobs faceted but formulaic.
- LOD1 is detail-omission/reduced segments, COL is cylinder/box proxy — both untested in engine.
- Painter-sort proof, composite shadows/glow, night grade only; no engine lighting/animation.
- Signpost boards blank (no text); scale vs Elyra/house and beside-real Robert-K NOT RUN.
