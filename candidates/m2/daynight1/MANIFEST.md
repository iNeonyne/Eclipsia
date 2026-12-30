# m2daynight1 — Briarford day/night kit (Chapter 1 slice)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Metres, +Y up, base y=0, facing -Z. Each GLB: visual + `_LOD1` + `COL_` proxy + anchors
(glow anchors are named nodes matching glow_spec.json).

## Contents
- 17 GLBs, 19,446 tris: twin-arm tall lamp, short path lamp, wall sconce lamp,
  lantern post, paper-lantern festoon string (7), tripod brazier, stone brazier, torch post,
  lit window, lit double window, dark window, lit shop window + awning + door lantern,
  lit doorway (transom + twin lanterns), lit cottage, lit house, organic street ground
  (jittered grass, curving cobbles — no slab/checker), tree with canopy mini-lanterns.
- glow_spec.json: per-kind colour/radius/day+night intensity/flicker/falloff + per-prop
  glow anchors (61 glow points in proof scene). Engine lighting NOT RUN.
- anchors.json / stats.json / scene_placements.json (26 placements).
- Proof: SAME Briarford street/camera at 480x270 day + night
  (proof_scene_480x270_day.png / _night.png), preview_sheet.png. Source m2_daynight1.py.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; flames are static cones, no anim.
- Night proof is a grade + composite glow pools from glow_spec anchors, not engine lights;
  day/night transition, flicker, light radius in-engine NOT RUN.
- Painter-sort software proof, composite shadows; COL single box, LOD1 detail-omission,
  collision/Y-sort/LOD switching untested.
- Window modules are wall panels for mounting, not cut into house walls.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
