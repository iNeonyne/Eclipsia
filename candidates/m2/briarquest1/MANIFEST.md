# m2briarquest1 — Briarford quest scene kit (Ch1 candidate)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No raw/spend/publish/push/integration. Python-authored (not Marmor/Blender), vertex colours
flat shading, metres +Y base y=0 facing -Z. Scaffold helpers + Elyra builder adapted from
m2_elyrakey2.py (own studio pack), disclosed in script. Respawn after prior agent died on
daemon restart; stale partial GLBs from that run remain in the folder, excluded from zip.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 ·
Cainos/Robert-K exact 5

## Contents (11 assets, each visual + _LOD1 + COL_ proxy GLB = 33 GLBs)
- elyra_dialogue_listen / _point / _bow — white bob, broken segmented gold halo, purple
  scarf+petal skirt, black gloves gold trim, thigh boots, light tapered face, clear scarf
- elder_dialogue_talk / _point — grey-blue robe, white beard, circlet, crystal staff
- alba_dialogue_talk (mug) / _offer (tray, mugs, bread) — auburn bun, apron dress
- quest_board — posts, shingle cap, 6 pinned notices w/ ink lines, lantern, quest crystal
- shrine_crystal — stone plinth/ring, crystal cluster + shards, gold inlay, candles, flowers
- plaza_props — bench, lamp, crates/barrel/sacks, signpost, flower pots
- plaza_ground — organic grass patches + jittered cobble disc/path, tufts/flowers (no checker/slab)
- anchors.json / stats.json / scene_placements.json; proof 480x270 day+night; preview_sheet
- script m2_briarquest1.py (pack + workspace root)

Proof visually checked: elder/Elyra/Alba read centre at 480x270, quest board left,
shrine crystal right, houses backdrop, organic cobble/grass, no blank foreground.

## Honest fails
- Procedural forms, vertex-colour only, no textures/UV; dialogue poses are baked keyframe
  meshes, no rig/animation/dialogue-system claim.
- LOD1 = every-2nd-tri decimation, COL = capsule proxy; both untested in engine.
- plaza_ground still heavy (25,460 tris) and ymin -0.343 (flattened base below grade).
- Painter-sort proof, composite night glow/grade; backdrop houses are in-script context,
  not pack assets. Notice ink is abstract lines, no text. Scale vs house kit and
  beside-real Robert-K NOT RUN.
