# m2briarstreet2 — Briarford street DIRECTED FIX (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_briarstreet1.py; not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each new GLB: visual + `_LOD1` + `COL_` proxy + anchors. Same GLB names as v1 = drop-in replacement.

## Directed fix vs m2briarstreet1 (Lane A defect)
- Foreground blank house backs BLOCKED the street in v1 proof -> v2 composition: houses only on
  far side with fronts to camera + angled detailed side houses at far edges; foreground is low
  props only (stall/well/cart/fences/lamps/crates). Street/lane open centre-frame, no tall blocker.
- Ground was checker-patchy (alternating grass boxes) -> v2: single muted base + overlapping
  irregular organic discs in close greens/dirt (random pos/size/rotation), continuous dirt ribbon
  under a curving jittered cobble lane, dirt spurs to doors. No grid, no checker, no slab.
- Houses no longer blank from any angle: back (+Z) timber + lit windows + flower boxes and side
  windows added; shingle rows on both roof slopes.

## Contents
- 14 new GLBs, 25,866 tris: 4 house variants (cottage/tall/wide/narrow) + shopfront —
  shingle-row roofs, timber framing all sides, stone bases, lit windows w/ shutters+flower boxes,
  varied roof/wall/door colours, chimneys, dormers, porch, lean-to wood store, striped shop awning+sign.
- Street kit: organic street ground (above), fence run, lamp, market stall, crates/barrels,
  signpost, tree, well, cart.
- 6 reused GLBs verbatim (sha256 match verified): env_bush_a.glb (from m2housekit2), env_flower_rose_b.glb (from m2housekit2), town_hedge.glb (from m2housekit2), town_garden_plot.glb (from m2housekit2), briar_bench.glb (from m2briarford1), briar_woodpile.glb (from m2briarford1).
- anchors.json / stats.json / scene_placements.json (34 named placements, open street,
  far-side houses, shopfront/stall/well/lamps/fences/trees, low foreground only).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene), preview_sheet.png. Source m2_briarstreet2.py beside meshes.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Fix check: no foreground house backs in proof; ground organic no checker (visually verified day+night).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; shingles/timber are stepped boxes.
- Painter-sort software proof, composite shadows/glow, night is a grade + lit windows, not engine light.
- COL single box per prop, LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Side houses at frame edges are partly cropped in proof (intentional framing, full meshes in pack).
- Reused GLB fails carry over; reused items not in proof scene.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
