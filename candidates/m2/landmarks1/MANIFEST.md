# m2landmarks1 — M2 landmarks candidate only

**QC46/60 = 76.7 ABOVE75 maker-QC only.** Candidate only, look Neonyne's, independent QC owed. Robert-K pipeline / in-engine / device NOT RUN. No raw store art, no spend, no publish/push/integration. Not sent shared by maker.

Direction: Robert-K 3D pixel, muted Cainos palette, careful low-poly Python (Marmor not CLI-drivable in this lane; no Blender per owner rule), vertex colours, flat shading, metres, +Y up, base y=0, facing -Z. Each GLB: visual mesh + `_LOD1` (detail-omission) + `COL_` alpha-0.35 box proxy + anchor empties.

## Contents (8 GLBs)
| file | tris | LOD1 | dims m (W×H×D) | anchors |
|---|---|---|---|---|
| land_shrine.glb | 830 | 438 | 3.7×4.05×3.1 | crystal, banner_l/r, altar |
| land_tower.glb | 932 | 508 | 3.4×7.0×3.4 | door, lantern, flag, beacon |
| land_windmill.glb | 714 | 320 | 4.6×6.1×3.4 | sail_hub, door |
| land_bridge.glb | 700 | 492 | 8.4×2.7×3.2 | lantern_l/r, deck |
| land_gate.glb | 840 | 564 | 7.6×4.95×2.2 | gate_l/r, crest, banner_l/r |
| land_crystal_spire.glb | 766 | 290 | 4.4×4.4×4.0 | crystal_tip, lantern_l/r |
| land_well.glb | 926 | 404 | 3.2×3.75×2.6 | bucket, sign |
| land_monument.glb | 746 | 372 | 3.4×4.75×3.4 | crystal, plaque |

Details: shrine pillared pavilion, shingle-row roof, crystal cluster, altar, banners, candles, trees; tower tapered stone, gallery+rail, cone roof, flag, lit windows, door; windmill white tapered body, cone cap, 4 canvas sails facing -Z, lit windows; bridge arched stone deck/parapets, piers/abutments, end lanterns; gate twin towers, wall stubs+merlons, lintel/arch passable centre, open timber doors, crest crystal, banners; crystal spire main+4 satellite teal shards, rock ring, small shards, lanterns; grand well stone ring, water, posts, shingle roof, crank, bucket, sign; monument stepped plinth, obelisk, plaque lines, pyramid cap, crystal tip, corner posts, offerings, trees.

## Proof
- `insitu_480x270_day.png` / `insitu_480x270_night.png`: all 8 landmarks clustered in one dense-but-calm scene, ground variation (paths, stepping stones, water, trees, rocks, flower/moss tufts), local software raster pixelated — not Robert-K pipeline.
- `preview_sheet.png`: 8 isolated labelled landmarks.
- `stats.json`, source `m2_landmarks1.py` (workspace root + in pack).

## Verified
- GLB parse all 8: magic/length match, nodes visual+LOD1+COL+anchors present, base ymin=0.
- Visual check preview + scene day/night: all eight silhouettes distinct and readable at 480×270 (tower/windmill sails/gate arch/bridge arc/spire/well roof/monument/shrine roof), scene dense not sparse, not noisy.

## QC /60 (maker)
Silhouette/read 8, style-fit muted Cainos/Robert-K 7, density/context 8, construction/detail 7, palette/light day-night 8, technical (GLB/LOD/COL/anchors/scale) 8 = **46/60 = 76.7**.

## Fails / NOT RUN
Procedural box/cylinder/cone construction; no textures/UV; roofs dark flat planes at distance, shingle rows subtle; LOD1 is detail-omission not decimation; single-box COL (gate/bridge passable centre not represented — needs split COL in engine); glow is vertex colour not emissive, night is grade only, no lamp pools; windmill sails static (anchor reserved), gate doors/banner/flag static; painter-sorted proof, no shadows/AO; scale vs Elyra/house and beside-real Robert-K NOT RUN; rig/anim/in-engine/device NOT RUN.
