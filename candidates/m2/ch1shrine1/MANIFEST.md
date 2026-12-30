# m2ch1shrine1 — Briarford outskirts shrine/crystal quest kit (Ch1) candidate

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; scaffold adapted from `m2_forestch1.py`, no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z.

## Contents
- 19 visual meshes, each with `_LOD1` + `COL_` GLB (57 GLBs) + `shrine_ground.glb` organic ground/path/clearing.
- Hero crystal shard shrine (stepped dais, stone arch, violet/teal shard cluster, offering ledge bowls+candles, corner lanterns), stone circle, standing stones (crystal inlay), offering bowls, banner posts (crystal emblem), lantern posts, crystal clusters, prayer cairns, rope barrier, altar table (runner/book/bowls/candles), faceted oak/pine, bush/fern/grass/flowers/rock, path stones, Briarford signpost.
- `anchors.json` (footprint/height/LOD/COL, crystal tip/core, quest interact, lantern/banner/altar/circle anchors), `stats.json`, `scene_placements.json` (68 placements), script `m2_ch1shrine1.py`.
- Proof: calm shrine clearing in stone circle at path end, banners/lanterns/altar/rope barrier, trees framing, day+night 480x270; preview sheet of all 19 visuals.

## Verified
- All 58 GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; crystal/banner/cloth forms formulaic, no cloth sim.
- LOD1 is detail-omission/reduced segments, COL is cylinder/box proxy — both untested in engine; stone-circle COL is one box over the ring (walk-through centre not modelled).
- Painter-sort proof, composite shadows/glow, night grade only; no engine lighting/animation, crystal glow is composite.
- Signpost boards blank (no text); scale vs Elyra/house and beside-real Robert-K NOT RUN.
