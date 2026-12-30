# m2briarroof1 — Briarford roof/house variant kit (Chapter 1 slice)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Metres, +Y up, base y=0, facing -Z. Each new GLB: visual + `_LOD1` + `COL_` proxy + anchors.

## Contents
- 16 new GLBs, 26,012 tris: 6 roof/house variants (steep gable, low shingle+porch,
  twin dormer+double chimney, hip, narrow tall, lean-to+awning) + shop awning variant —
  shingle-row roofs at varied pitches/colours, dormers (single+twin), chimneys (single+double),
  timber gables/framing, stone bases, lit windows w/ shutters+flower boxes, varied doors, awnings.
- Street kit: organic street ground (jittered grass facets, curving cobble lane, dirt verges,
  tufts/flowers — no slab/checker), fence run, lamp, market stall, crates/barrels, signpost,
  tree, well, cart.
- 4 reused GLBs verbatim (sha256 match verified): env_bush_a.glb (from m2housekit2), env_flower_rose_b.glb (from m2housekit2), town_hedge.glb (from m2housekit2), town_garden_plot.glb (from m2housekit2).
- anchors.json / stats.json / scene_placements.json (26 placements, dense calm street,
  houses both sides of lane, shopfront/stall/well/lamps/fences/trees).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene), preview_sheet.png. Source m2_briarroof1.py.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; shingles/timber are stepped boxes.
- Painter-sort software proof, composite shadows/glow, night is a grade + lit windows, not engine light.
- COL single box per prop, LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Reused GLB fails carry over; reused items not in proof scene.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
