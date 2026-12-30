# m2pass1 — candidate only, NOT sent shared
Maker QC **45/60 = 75.0 AT75** (variety 9 · silhouette 8 · palette/style 7 ·
scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5). Look Neonyne's,
independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker,
no raw/spend/publish/push/integration.

## Contents
44 GLBs, 13,573 tris total. Metres, +Y, base y=0, facing -Z, vertex colours, flat shading.
- **30 reused envkit2 verbatim** (byte-identical copies, sha256-checked in script):
  trees/bushes/rocks/grass/flowers/ground patches/path stones/pebbles/stump/log/fern/mushrooms.
- **14 new pass meshes**: pass_cliff_a 660t, pass_cliff_b 660t, pass_boulder_c 252t, pass_pine_tall_d 874t, pass_pine_wind_e 384t, pass_shrine_f 658t, pass_bridge_g 732t, pass_cairn_h 332t, pass_signpost_i 227t, pass_rope_fence_j 375t, pass_retaining_wall_k 448t, pass_lantern_post_l 171t, pass_steps_m 264t, pass_ground_switchback 2576t.
  Cliffs = stacked jittered strata + ledges + talus + moss; pines = tiered cones +
  canopy blobs (tall) / bent trunk + asymmetric canopy (wind); shrine = stone plinth/
  steps, timber pillars, shingle gable roof, crystal altar, hanging lanterns, banners;
  bridge = arched stone deck + timber rails + piers + lanterns; cairn/signpost/rope
  fence/retaining wall/lantern post/steps as named. pass_ground_switchback is the
  world-baked terraced terrain (place at 0,0,0): organic rise, side/back mountains,
  stream gorge, worn switchback tread + dirt shoulders flattened onto the path.
- `scene_placements.json` 163 placements (with terrain y): bridge over foreground
  stream, 5 switchback traverses with cairns/signposts/lanterns/steps/retaining
  walls/rope fences at turns, shrine hero on top plateau, cliffs/boulders flanking,
  pine forest back/sides, undergrowth + grass/flower path edging.
- `proof_scene_480x270_day.png` / `_night.png` (lantern pools + moon, snow-peak
  backdrop), `preview_sheet.png` (44 numbered, NEW marked), `anchors.json`
  (collision cylinders/walk-surface/walkthrough, shrine crystal/lantern + bridge
  anchors, LOD1 notes — no LOD meshes), `stats.json`, `m2_pass1.py`.

## Verified
All 44 GLBs re-parsed post-write (magic/length/tri-count match); reused 30
sha256-identical to envkit2. Visually checked day+night 480x270: pale switchback
zigzag reads bottom-to-shrine, bridge foreground, shrine roof/plateau, cliffs and
pine walls frame, stream left; dense calm, no checker/slab ground. Iterated 4x:
zoomed out, shrank/thinned pines blocking path+shrine, widened/lightened tread,
capped side-mountain rise, greened slopes, fixed preview labels.

## Fails / NOT RUN
Procedural Python forms (not Marmor/Blender); side slopes still smooth olive walls
at frame edges, terrain island edge visible, mid-path rocky/busy where retaining
walls+steps cluster, shrine crystal/banners mostly hidden under roof at proof
angle, pine cones smooth, vertex-colour only (no textures), painter-sort proof
with composite backdrop/shadows/night pools — not Robert-K pipeline. COL/LOD
untested, scale vs Elyra/house and beside-real Robert-K NOT RUN. Candidate only.
