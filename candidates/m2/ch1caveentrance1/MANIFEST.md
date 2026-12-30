# m2ch1caveentrance1 — Briarford outskirts cave entrance kit (Ch1) candidate

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker/grey bands, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z. Scaffold adapted from own m2_ch1arena1.py (Mesh/render/GLB core + tree/crystal/Elyra builders renamed cave_).

## Contents
- 25 visual meshes, each with `_LOD1` + `COL_` GLB (75 GLBs) + `cave_ground.glb` organic ground (winding path to mouth, dirt apron, rocky cliff foot, no checker).
- Cave kit: faceted cliff segments A/B (jittered rock stacks, moss ledges, strata), dark arched cave mouth (recessed near-black arch, inner glow crystals, arch stones, stalactites, rubble threshold), torch posts, brazier, warning sign (rust triangle glyph, no text), rubble piles, path stones, rope fence, mine cart, crystal cluster + violet shard.
- Context: oak/pine faceted trees, bush, fern, grass, flowers, rocks, fallen log, crate stack, barrels, fence segments; Elyra silhouette for scale/read (white bob, broken segmented gold halo, purple scarf + petal skirt, black gloves gold trim, thigh boots, crystal blade) — keyframe silhouette only, no rig/animation claim.
- `anchors.json` (footprint/height/LOD/COL, mouth centre/threshold/inner crystal, torch/brazier flames, sign face, Elyra halo/blade/scarf), `stats.json`, `scene_placements.json` (56 placements), script `m2_ch1caveentrance1.py`.
- Proof: cliff wall across back with dark mouth centre, torches flanking, crystals/rubble at cliff feet, winding path + warning sign foreground, trees flanking, calm edge density, day+night 480x270; preview sheet of all 25 visuals.

## Verified
- All 76 GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements; visually checked.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; cliff is blob-stack faceted, not sculpted rock; cave mouth is a dark arch inset, not a true hollow interior/cave system.
- Inner crystals/stalactites simple; torch flame static octa, no animation/flicker claim.
- Elyra silhouette proof-scale keyframe, face minimal at 480x270, no rig/animation claim.
- LOD1 detail-omission/reduced segments (cliff_b reuses cliff_a form rotated in scene), COL box/cylinder proxy — both untested in engine; mouth COL blocks opening (door/transition logic owed).
- Painter-sort proof, composite shadows/glow, night grade only; no engine lighting.
- Scale vs house and beside-real Robert-K NOT RUN.
