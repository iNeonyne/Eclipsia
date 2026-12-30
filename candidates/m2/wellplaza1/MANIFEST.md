# m2wellplaza1 — Briarford well plaza (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Metres, +Y up, base y=0, facing -Z. Each new GLB: visual + `_LOD1` + `COL_` proxy + anchors.

## Contents
- 20 new GLBs, 37,638 tris. Plaza core: hero well (stone ring, water, shingle
  roof, rope+bucket), organic oval cobble plaza ground (jittered cobble rings, dirt rim, lane
  stubs, grass tufts/flowers — no slab/checker), benches, lamps, notice board (pinned notes,
  lantern), market stalls, planters, bunting, buckets, signpost, crates/barrels, cart, fences, trees.
- Houses backdrop: 4 house variants (cottage/tall/wide/narrow) + shopfront — shingle-row roofs,
  timber framing, stone bases, lit windows w/ shutters+flower boxes, chimneys, dormers, porch,
  lean-to, striped shop awning+sign. Street ground variant also included.
- 6 reused GLBs verbatim (sha256 match verified): env_bush_a.glb (from m2housekit2), env_flower_rose_b.glb (from m2housekit2), town_hedge.glb (from m2housekit2), town_garden_plot.glb (from m2housekit2), briar_bench.glb (from m2briarford1), briar_woodpile.glb (from m2briarford1).
- anchors.json / stats.json / scene_placements.json (35 placements, dense calm plaza,
  well centre ringed by benches/planters/lamps, notice+signpost, stalls flanking, houses behind).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene), preview_sheet.png. Source m2_wellplaza1.py.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; shingles/timber/cobbles stepped forms.
- Cobble plaza reads grey/noisy at 480x270 and grass facets checker-leaning in foreground.
- Painter-sort software proof, composite shadows/glow, night is a grade + lit windows/lamps, not engine light.
- COL single box per prop, LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Notice text is drawn lines, bunting static stiff pennants, water flat disc; no animation.
- Reused GLB fails carry over; reused items not in proof scene.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
