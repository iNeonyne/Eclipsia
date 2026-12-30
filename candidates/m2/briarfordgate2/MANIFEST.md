# m2briarfordgate2 — Briarford gate/entrance (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_towngate1.py, not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each NEW GLB: visual + `_LOD1` (detail-omission) + `COL_` box proxy + anchor nodes.

## Contents
- 15 new GLBs, 8,890 tris: twin-tower gatehouse (shingle cone roofs, timber gallery,
  lit windows, banner/crest, raised portcullis, open doors, threshold), wall run + broken wall
  (battlements, arrow slits, lanterns, moss), guard posts, banner posts, signpost, lantern pair
  with bunting, wall stairs, barricade, market stall, cart, crates/barrels, cottage houses
  (backdrop inside gate), well, fence runs.
- 30 reused envkit2 GLBs verbatim (trees/bushes/grass/flowers/rocks/ground patches),
  labelled in stats.json; reused GLBs keep their original single-mesh form (no LOD1/COL added).
- Organic worn dirt path with irregular width + scattered stones through gate — no checker/slab.
  Foreground kept open: fences/sign/lanterns at path sides, no blank house backs blocking view;
  cottage houses read as backdrop beyond the gate.
- anchors.json / stats.json / scene_placements.json (89 placements).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene 480x270), preview_sheet.png.
  Source m2_briarfordgate2.py beside meshes and in pack.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 7 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; shingles/timber are stepped boxes.
- Painter-sort software proof, composite shadows/glow, night grade + lantern glow, not engine light.
- COL single box per new prop, LOD1 detail-omission subset; collision/Y-sort/LOD switching untested.
- Roofs dominate proof; guard-post roofs partly occlude path foreground; signpost boards blank (no text); portcullis/doors baked pose, no hinge animation claim.
- Reused envkit2 fails carry over; scale vs Elyra, beside-real Robert-K, in-engine, device NOT RUN.
- No raw store art, no spend/publish/push/integration.
