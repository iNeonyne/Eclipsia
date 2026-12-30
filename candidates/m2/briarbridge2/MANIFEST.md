# m2briarbridge2 — Briarford bridge/ford integration (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_briarfordgate2.py, not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each NEW GLB: visual + `_LOD1` (detail-omission) + `COL_` box proxy + anchor nodes.

## Contents
- 15 new GLBs, 7,025 tris: arched timber bridge (plank deck, arc side beams,
  post+double rails, cross braces, approach ramps, crown lanterns/banner), stone abutments
  both banks, centre pier, ford stepping stones, lamp posts + bunting lamp pair, signpost,
  fence runs, cottage houses (backdrop beyond far bank), reed/cattail clumps, bank rocks,
  waterwheel glimpse, crates/barrels, cart, willows with drooping strands.
- 30 reused envkit2 GLBs verbatim (trees/bushes/grass/flowers/rocks/ground patches),
  labelled in stats.json; reused GLBs keep their original single-mesh form (no LOD1/COL added).
- Wandering river band with flow-streak water, sandy/muddy banks, organic dirt path both
  sides with irregular width + scattered stones — no checker/slab. Foreground open: fences/
  sign/lamps at path sides, no blank house backs blocking view; cottages backdrop only.
- anchors.json / stats.json / scene_placements.json (71 placements).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene 480x270), preview_sheet.png.
  Source m2_briarbridge2.py beside meshes and in pack.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 7 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; planks/shingles stepped boxes.
- Water is flat opaque ground colour with painted streaks — no flow/reflection/transparency.
- Painter-sort software proof, composite shadows/glow, night grade + lantern glow, not engine light.
- COL single box per new prop (deck COL blocks walkway as one box — needs walkable split),
  LOD1 detail-omission subset; collision/Y-sort/LOD switching/stepping logic untested.
- Bridge rails segmented straight runs, slight arc faceting; signpost boards blank (no text);
  waterwheel static baked pose, no rotation claim; willow strands are blades, not alpha cards.
- Reused envkit2 fails carry over; scale vs Elyra, beside-real Robert-K, in-engine, device NOT RUN.
- No raw store art, no spend/publish/push/integration.
