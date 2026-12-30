# m2elyraattack1 — Elyra attack/cast/hurt keyframes (candidate only)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No raw/spend/publish/push/integration. Not sent shared by maker.

## Maker QC
Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 8 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 9 · Cainos/Robert-K exact 5)

## Contents
- 7 keyframe poses, separate meshes, **no rig/animation claim**: attack1_windup, attack2_strike, attack3_recover, cast1_charge, cast2_release, hurt1_recoil, hurt2_stagger
- Each pose: visual GLB + `_LOD1` GLB (every-2nd-tri, face micro-parts dropped) + `COL_elyra_<pose>.glb` capsule proxy; visual also embeds COL_capsule (hide_in_game). Anchor nodes head/halo/hands/feet/weapon/chest in each GLB; `anchors.json`.
- One crystal blade only (Ch1): windup raised back w/ charge shard, strike thrust + shard trail, recover lowered; cast charge orb overhead, release orb+shard ring forward, blade parked at side; hurt recoil blade down, stagger crouch blade dropped to ground.
- Metres, +Y up, base y≈0, facing −Z, vertex colours, flat shading, no textures/UV. Tris/pose: attack1_windup 7716 (LOD1 3434), attack2_strike 8196 (LOD1 3674), attack3_recover 7576 (LOD1 3364), cast1_charge 8432 (LOD1 3792), cast2_release 9300 (LOD1 4226), hurt1_recoil 7576 (LOD1 3364), hurt2_stagger 7552 (LOD1 3352).
- Proof `proof_scene_480x270_day.png`+`_night.png`: strike centre, windup/cast-release flanking, Briarford outskirts backdrop in-script (houses glimpse shingle/timber/stone base/lit windows, faceted trees, lamps, fence, organic cobble/grass patches no checker/slab, crystal shards, rocks). `preview_sheet.png` all 7 labelled. `scene_placements.json`, `stats.json`.
- Script `m2_elyraattack1.py` in pack + workspace root. Python-authored (not Marmor/Blender); scaffold reused from `m2_elyrawalk1.py`/`m2_elyrakey2.py`, disclosed.

## Locks applied
White bob, broken segmented gold halo (missing segment), clear purple scarf wrap+front/back tails gold trim, purple petal skirt, black gloves gold trim, thigh boots gold trim, elegant adult, light tapered face #F4CCA8 readable eyes/brows.

## Honest fails
- Procedural Python forms, vertex-colour only, no textures/UV; painter-sort proof, night grade+lamp glow composite, not engine lighting.
- No rig/interpolation/hitstop/timing test; pose-to-pose flow NOT RUN. Strike read is diagonal blade+trail, thrust depth subtle front 3/4 at 480×270.
- Face small at 480×270; scarf tails dominate torso; halo tall; skirt hides leg articulation.
- LOD1 crude every-2nd-tri decimation, COL single capsule, both untested; scale vs house kit / beside-real Robert-K NOT RUN.
