# M2 rest24 QC + Chapter 1 consistency — candidate only

Unzipped to `art/m2-ch1-rest24/`. Zip contains 60 GLBs = first 35 + test_crate + **24 new**. Grey 60, wire 60, scripts 60, maker QC json 33. **No manifest in zip**; Lane A manifest generated from GLBs (`manifest-lane-a.csv/json`).

## Rest24 technical
- 24/24 present: arch_ruin_variant, barn, boulder, bridge, broken_wall, cliff_rock, column_fallen, fern, flowers, gatehouse, grass_tuft, house, inn, mushroom_cluster, oak, path_stone, pine, platform, reeds, shop_front, stairs, tower_base, vine, well_house.
- Visual tris 252–1466, median 618. Over 900 prop budget: bridge 1466, gatehouse 1304, inn 1206, well_house 964 — large buildings/set-pieces, acceptable only under building budget, not prop budget.
- COL node 24/24, COL tris 12–108. Path_stone COL 108 vs 328 visual is wasteful.
- Base origin PASS: minY 0.000 all 24. Mesh-only PASS: 0 images/textures.
- Floating PASS at bbox-contact level: 0 detached-above-ground components. Exact contact not proven; many components per mesh (unwelded appliqué pieces).
- Game-size identity: PASS bridge, gatehouse, house, inn, barn, shop, stairs, tower, oak, pine, reeds, mushroom, cliff, broken_wall, arch, column, platform, path_stone, well_house, grass. WEAK/FAIL: boulder reads smooth ball, fern reads agave/spiky plant, flowers read alien mushroom stalks, vine reads dead tree.

## Consistency/feel, all 59 (35+24) vs old variants
- PASS: one family feel — chunky stylised low-poly, bevelled boxes, faceted rocks/trees, readable silhouettes, consistent grey preview scale language. Better matched set than old mixed runtime models; old different models keep as variants per user.
- FAIL detailed-anime bar: buildings are plain toy boxes with slab walls, minimal trim/windows/doors; house/inn/shop_front/barn near-identical massing; gatehouse/tower read castle-toy. Detail is appliqué, not integrated architecture.
- Vegetation inconsistent: oak/tree blob canopy vs pine stacked cones vs fern agave vs vine dead tree vs flowers mushroom stalks. Bush/hay from first35 already weak.
- Tri economy upside-down on small nature: fern 860, vine 826, flowers 772, reeds 612 for sub-1.5m plants vs house 484 for 5.6m building. LOD/decimate owed before integration.
- Scale language mostly sane metres, but buildings 5–9m vs props; bridge/gatehouse are set-pieces, placement/COL in-engine NOT RUN.
- NOT RUN: in-engine import, COL behaviour, LOD, UV/texture, device, user look verdict. Candidate only, nothing integrated/deleted/pushed.

Verdict: technical PASS with budget notes, package FAIL (no manifest), visual/consistency PASS as stylised candidate set, FAIL as final detailed Chapter 1 art.
