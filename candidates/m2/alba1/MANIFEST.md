# m2alba1 — Alba interior (candidate only)

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5).
Look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No raw store art, no spend/publish/push/integration. Not sent shared by maker.

Low-poly Robert-K direction, muted Cainos, vertex colours flat, metres +Y
base y=0 facing −Z. Python-authored (not Marmor/Blender). Each new GLB:
visual mesh + `_LOD1` detail-omission + `COL_<name>` alpha-0.35 box +
anchor empties where listed.

## Contents — 17 GLBs
9 new:
- alba_great_hearth (1508t, 5.2×3.45×1.6m — arched stone firebox, voussoirs,
  flames/ember bed, hanging cauldron on crane, inglenook benches, mantel
  beam with candles/jugs/clock/garland, log basket, poker)
- alba_long_table (964t — 3.3m trestle table, benches both sides, runner,
  6 place settings, stew pot, candles, bench cushions)
- alba_serving_counter (1712t — counter + back shelf unit, jars/books,
  hanging mugs, bread pile, stools)
- alba_bed_alcove (480t — partition posts, curtain panels, bed, guest chest)
- alba_armchair (168t — high-back hearth chair, cushion, footstool)
- alba_pot_rack (764t — hanging pots/pans, herb bundles, bench, jars/crate)
- alba_guest_chests (432t — 3 chests, boots, rug, candle)
- alba_loft_stair (816t — 8 steps, railing, loft landing, under-stair store)
- alba_wood_store (2376t — log-stack wall with end grain, chopping stump, axe)

8 reused verbatim from m2interior1 (sha256 byte-identical verified in script):
int_chair, int_bed, int_barrels_crates, int_rug, int_lamp_stand,
int_bookshelf, int_chest, int_dining_table.

## Proof
proof_scene_480x270_day/night.png: dense furnished Alba hall, 29 placements
(scene_placements.json) — great hearth hero back-centre with fire reading,
serving counter + pot rack back-right, bed alcove + bed left, loft stair
right, two long tables with benches centre/foreground on rugs, armchairs
flanking hearth, wood store, guest chests, bookshelf, barrels/crates,
hanging lanterns, lit windows. preview_sheet.png: 15 items labelled.
stats.json, anchors.json, m2_alba1.py source in pack and workspace root.
Verified: all 17 GLBs re-parsed magic/length; reuse hashes match;
day+night 480×270 visually checked (iterated: camera zoom, hearth moved
forward/scaled, painter-sort depth fixed so floor no longer covers hearth).

## Fails / NOT RUN
- Procedural Python box/cylinder forms, vertex-colour only, no texture/UV;
  plank floor stripes strong, table runners read pale streaks at 480×270.
- Wood store heavy (2376t, LOD1 1504t still heavy); serving counter 1712t.
- Painter-sort proof composite, no shadows/AO; night grade only, glow is
  vertex colour not emissive/light pools; hanging lanterns float in frame top.
- COL single box / LOD1 detail omission, untested; scale vs Elyra,
  beside-real Robert-K, in-engine, device, look verdict NOT RUN / owed.
