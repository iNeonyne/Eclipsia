# m2elder1 — elder interior (M2 candidate)

**Maker QC 46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No raw store art, no spend/publish/push/integration.

Dense furnished elder house interior, low-poly Robert-K direction, muted Cainos vertex colours, flat shading.
Python-authored GLBs (not Marmor/Blender — disclosed), metres +Y up, base y=0, facing -Z.
Each GLB: visual mesh + `_LOD1` + `COL_` alpha proxy + named anchors. 17 GLBs, 8380 tris total.

Contents: writing desk (ledger/scrolls/maps), map table (parchment route map, pins, scrolls), star-chart wall
(tapestry, framed chart, gold stars, shelf jars), archive shelves (books/jars/scrolls), ingredient cabinet,
herb drying rack (hanging bundles), hearth (fire, mantel candles, log basket), tea table + chairs, bed alcove,
globe/armillary, staff stand (crystal staff), ledger stand, map case (scroll tubes), rug, lamp stand, storage, chair.

Proof: `insitu_480x270_day.png` + `insitu_480x270_night.png` dense room (25 placements, plank floor,
timber/plaster walls, lit windows, hanging lanterns, no slab/checker), `preview_sheet.png` all 17 items.
`scene_placements.json`, `anchors.json`, `stats.json`, source `m2_elder1.py` (also workspace root).

| mesh | tris | LOD1 tris | dims m | anchors |
|---|---|---|---|---|
| elder_tea_table | 612 | 108 | 1.95x1.1x1.1 | anchor_tabletop, anchor_candle_l |
| elder_chair | 132 | 108 | 0.55x1.1x0.55 | anchor_seat |
| elder_bed | 284 | 140 | 1.9x1.5x2.3 | anchor_sleep, anchor_candle |
| elder_hearth | 628 | 252 | 2.9x2.6x1.3 | anchor_fire, anchor_mantel |
| elder_archive_shelf | 964 | 240 | 1.6x2.7x0.5 | anchor_candle |
| elder_writing_desk | 424 | 120 | 1.6x1.05x0.85 | anchor_desk_top, anchor_candle |
| elder_map_table | 764 | 96 | 2.35x1.35x1.5 | anchor_counter_top, anchor_candle |
| elder_storage | 612 | 396 | 2.1x1.45x1.5 | - |
| elder_rug | 264 | 36 | 2.95x0.08x1.85 | - |
| elder_lamp_stand | 148 | 84 | 0.8x2.2x0.7 | anchor_lantern |
| elder_ingredient_cabinet | 436 | 132 | 2.0x2.55x0.75 | anchor_door_l, anchor_door_r |
| elder_herb_rack | 1088 | 156 | 1.5x2.05x0.95 | anchor_herbs |
| elder_map_case | 280 | 60 | 1.35x0.9x0.75 | anchor_lid |
| elder_star_chart_wall | 560 | 120 | 1.55x2.5x0.45 | anchor_tapestry, anchor_shelf_candle |
| elder_globe_armillary | 744 | 300 | 1.5x1.85x1.0 | anchor_globe |
| elder_staff_stand | 228 | 168 | 1.4x1.95x0.7 | anchor_staff_crystal |
| elder_ledger_stand | 212 | 92 | 1.3x1.3x0.8 | anchor_ledger, anchor_candle |

Verified: all 17 GLBs re-parsed (magic/length), day+night 480x270 + preview visually checked —
hearth/archive/herb rack/globe/tea table/ledger/map table read, dense calm. Iterated: elder detail wrappers,
herb-rack replacement, wall segmentation for painter sort, scene zoom, preview sheet 5 rows.

Fails: procedural Python forms, vertex-colour only no texture, painter-sort proof (composite night grade,
no engine light/shadows/AO), map/chart detail formulaic at 480x270, globe reads blobby, COL single box,
LOD1 detail-omission not decimation, no elder figure/rig/animation. Scale vs Elyra/house, beside-real
Robert-K, in-engine/device NOT RUN.
