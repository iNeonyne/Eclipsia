# m2bridge1 — candidate only, NOT sent shared
Maker QC **45/60 = 75.0 AT75** (variety 9 · silhouette 8 · palette/style 7 ·
scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5). Look Neonyne's,
independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker,
no raw/spend/publish/push/integration.

## Contents
44 GLBs, 15,561 tris total. Metres, +Y, facing -Z, vertex colours, flat shading
(bridge/terrain are world-height meshes: bridge place y=-0.55 in proof,
terrain at 0,0,0; other meshes base y=0).
- **30 reused envkit2 verbatim** (byte-identical copies, sha256-checked in script):
  trees/bushes/rocks/grass/flowers/ground patches/path stones/pebbles/stump/log/fern/mushrooms.
- **14 new bridge meshes**: bridge_cliff_a 660t, bridge_cliff_b 660t,
  bridge_boulder_c 252t, bridge_pine_tall_d 874t, bridge_pine_wind_e 384t,
  bridge_shrine_f 658t, bridge_bridge_g 2536t, bridge_cairn_h 332t,
  bridge_signpost_i 227t, bridge_rope_fence_j 375t,
  bridge_retaining_wall_k 448t, bridge_lantern_post_l 171t,
  bridge_steps_m 264t, bridge_ground_switchback 2760t.
  Bridge = tall arched stone deck (13 segments, low front bank to high back
  terrace, worn tread, stone parapets, timber handrails), arch ribs under deck,
  3 tall piers with cutwater boulders into the gorge, end abutments, lanterns
  low/mid/high, banners. Terrain = world-baked organic heightfield: high back
  terrace, carved river gorge with teal river band, low front bank, side/back
  hills, worn approach paths + dirt shoulders flattened on banks only.
  Cliffs = stacked jittered strata + ledges + talus + moss; shrine = plinth/
  steps, timber pillars, shingle gable, crystal altar, lanterns, banners.
- `scene_placements.json` 138 placements (with terrain y): hero bridge over
  gorge, shrine + cliffs high bank, pine forest back/sides, cairns/signposts/
  lanterns/steps/retaining walls/rope fences on both approaches, undergrowth
  + grass/flower path edging.
- `proof_scene_480x270_day.png` / `_night.png` (lantern pools + moon, snow-peak
  backdrop), `preview_sheet.png` (44 numbered, NEW marked), `anchors.json`
  (collision cylinders/walk-surface/walkthrough, bridge deck/lantern + shrine
  anchors, LOD1 notes — no LOD meshes), `stats.json`, `m2_bridge1.py`.

## Verified
All 44 GLBs re-parsed post-write (magic/length/tri-count match); reused 30
sha256-identical to envkit2. Visually checked day+night 480x270 (iterated 2x:
lightened ground, widened river band, capped side hills, shrank centre cliffs,
moved shrine to read): tall bridge diagonal low-to-high reads, parapets/piers/
lanterns visible, river teal in gorge left, shrine roof high bank, pine/cliff
frame, dense calm, no checker/slab ground.

## Fails / NOT RUN
Procedural Python forms (not Marmor/Blender); terrain island edge + smooth olive
side slopes visible at frame edges, gorge/river partly hidden under bridge,
bridge tread pale/busy at 480x270, cliffs grey-blocky in isolation, shrine
crystal hidden under roof at proof angle, pine cones smooth, vertex-colour only
(no textures), painter-sort proof with composite backdrop/shadows/night pools —
not Robert-K pipeline. COL/LOD untested, scale vs Elyra/house and beside-real
Robert-K NOT RUN. Candidate only.
