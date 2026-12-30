# m2harbor1 — harbor town biome candidate

Candidate only, maker-QC only, look Neonyne's, independent QC owed, in-engine/Robert-K NOT RUN.
No raw store art, no spend/publish/push/integration. Python GLBs (not Marmor/Blender), vertex colours flat, metres +Y base y=0 facing -Z, muted Cainos.

## Contents
- 27 GLBs, 8077 tris total: 6 new harbor meshes (warehouse_a/b, harbor_house, crane with hanging crate, quay_wall, cargo_pile) + 21 coast1 meshes reused as source geometry in-script (dock, sail/row boats, crates, barrels, net rack, lamp, bollards, rocks, gulls, foam, sand, dune grass, buoy, fish stall, anchor, lighthouse, water, pine).
- Scene: 86 placements — warehouse/house back row, stone quay wall segments, 2 cranes, 2 docks, sail/row boats, cargo piles/crates/barrels, fish stalls, net racks, lamps/bollards, lighthouse headland, gulls, pines/rocks. Curved shoreline, stone quay + plaza ground variation, water front. Dense calm, no checker/slab ground (visually verified day+night).
- proof_scene_480x270_day.png / _night.png (480x270, night lamp pools composite), preview_sheet.png (all 27 numbered), stats.json, anchors.json (collision proposals, lamp/mooring anchors, LOD1 notes; no LOD meshes), scene_placements.json, m2_harbor1.py source.
- Verified: all GLBs re-parsed post-write (magic/length/tri-count asserted), base y=0.

## QC (maker, /60 vs 75 bar)
- Variety/coverage 9, silhouette/read 8, palette/style-fit 8, density/context 8, pack/proof 8, Cainos/Robert-K exact 5 = **46/60 = 76.7 ABOVE75 maker-QC only**. Style-fit blocker remains: procedural forms vs Robert-K reference.

## Fails
Procedural Python boxes/blobs, vertex-colour only no textures, warehouse roofs coarse shingle strips, crane rope thin, water opaque flat no anim, gulls small, painter-sort proof composite backdrop/shadows/night pools (not Robert-K pipeline), COL/LOD untested, scale vs Elyra/house + beside-real NOT RUN.
