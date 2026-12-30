# m2interior1 — M2 interior kit (candidate only)

**Maker QC 46/60 = 76.7 (bar 75), maker-QC only.** Look verdict Neonyne's, independent QC owed.
Robert-K pipeline / in-engine / device NOT RUN — proof is local Python software raster at 480×270, pixelated 2×.
No raw store art, no spend, no publish, no push, no integration. Not sent shared by maker.

## Contents
14 GLBs, 5456 tris total. Metres, +Y up, base y=0, facing −Z,
vertex colours, flat shading (computed face normals), muted Cainos palette.
Each GLB: visual mesh + `_LOD1` (detail-omission variant) + `COL_<name>` alpha-0.35 box proxy
(material `COL_proxy`) + anchor empties where listed. `stats.json` + `anchors.json` included.
Source `m2_interior1.py` in pack and workspace root. Python low-poly construction;
Marmor not CLI-drivable in this lane, no Blender used (owner rule).

| item | tris | LOD1 | dims m (w×h×d) | anchors |
|---|---|---|---|---|
| int_dining_table | 512 | 108 | 1.95×1.1×1.1 | anchor_tabletop, anchor_candle_l |
| int_chair | 132 | 108 | 0.55×1.1×0.55 | anchor_seat |
| int_bed | 284 | 140 | 1.9×1.5×2.3 | anchor_sleep, anchor_candle |
| int_hearth | 628 | 252 | 2.9×2.6×1.3 | anchor_fire, anchor_mantel |
| int_bookshelf | 852 | 240 | 1.6×2.7×0.5 | anchor_candle |
| int_desk | 304 | 120 | 1.6×1.05×0.85 | anchor_desk_top, anchor_candle |
| int_counter | 572 | 96 | 2.35×1.35×1.5 | anchor_counter_top, anchor_candle |
| int_barrels_crates | 612 | 396 | 2.1×1.45×1.5 | — |
| int_rug | 264 | 36 | 2.95×0.08×1.85 | — |
| int_lamp_stand | 148 | 84 | 0.8×2.2×0.7 | anchor_lantern |
| int_wardrobe | 208 | 132 | 2.0×2.55×0.75 | anchor_door_l, anchor_door_r |
| int_kitchen_stove | 424 | 144 | 1.9×2.25×1.0 | anchor_fire, anchor_hob |
| int_chest | 156 | 60 | 1.35×0.9×0.75 | anchor_lid |
| int_wall_decor | 360 | 120 | 1.55×2.5×0.45 | anchor_tapestry, anchor_shelf_candle |

Items: dining table (cloth, plates, pot, candles, bread), chair (cushion), bed (blanket/pillow/
bedside crate+candle), hearth (stone, mantel, fire cones, log basket, poker), bookshelf
(books/jars/plant/candle), desk (ledger, drawers, inkwell), counter (jars, stools), barrels/crates/
sacks, rug (border/diamonds/fringe), lamp stand, wardrobe, kitchen stove (flue, ember door, wood box),
chest, wall decor (tapestry, framed map, wall shelf — floor-standing proof panel, hang via anchors).

## Proof
- `insitu_480x270_day.png` / `insitu_480x270_night.png`: dense furnished room — plank floor,
  plaster+timber walls, lit windows, hanging lanterns, hearth/stove/wardrobe back row,
  table+4 chairs on rug centre, bed left, desk+bookshelf right, counter+stools front-right,
  barrels/crates corners. Visually verified day+night: dense, not sparse/grid.
- `preview_sheet.png`: 14 items isolated, labelled.

## QC breakdown (maker, /60)
Silhouette/read at 480×270 8 · density/context 8 · palette/style-fit 8 ·
detail/dressing 8 · technical (GLB parse, LOD/COL/anchors, scale) 8 · proof/composition 6 = **46/60 = 76.7**

## Fails / NOT RUN
- Procedural box/cylinder forms, no textures/UV; wood reads flat brown, plank floor stripes strong.
- Proof painter-sorted, no shadows/AO; night is grade only, glow is vertex colour not emissive/light pools.
- Hearth fire partly occluded in scene angle; chimney breast reads as grey slab.
- LOD1 is detail omission, not decimation; COL is single box, dressing may exceed it slightly.
- Wall decor is a proof panel, not a wall-hung asset yet; rug fringe/diamonds crude at 480×270.
- Robert-K pipeline, in-engine, collision behaviour, device, look verdict: NOT RUN / owed.
