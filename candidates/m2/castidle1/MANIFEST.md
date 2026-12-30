# m2castidle1 — Briarford townsfolk idle/activity poses (candidate only)

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration. Not sent shared.

## Contents
- 32 GLBs: elder, alba_innkeeper, smith, guard, farmer, merchant, herbalist,
  priest × 4 keyframes (idle1, idle2_breath, activity1_<act>_windup,
  activity2_<act>; acts: point/serve/hammer/salute/hoe/offer/sort/bless).
- Arm + hand-prop rotation about shoulder X (activity2 armR -1.05 rad),
  torso lean, bob, sway, small stance shift. Keyframe meshes only — no
  rig/animation claim; interpolation NOT RUN (pose_cycle.json).
- Metres +Y, base y=0, facing -Z, vertex colours flat, muted Cainos,
  tapered lathe/tube bodies (not boxes), distinct hats/hair/aprons/tools.
- 3,896–5,900 tris per GLB; each COL_capsule (hide_in_game) + anchors
  (hand/head/tool/foot_L/foot_R/hip) in GLB nodes + anchors.json.
- stats.json, scene_placements.json, pose_cycle.json, m2_castidle1.py source.
- Builders/scaffold/backdrop adapted from m2_townsfolk1.py via
  m2_castwalk1.py structure (exec of definition sections only);
  Python-authored, disclosed — not Marmor/Blender.

## Proof
- proof_scene_480x270_day.png / _night.png: Briarford street, timber houses
  shingle rows/stone base, organic cobble, 8 townsfolk in idle/activity
  poses; roles/tools read at 480x270. Visually checked.
- preview_sheet.png: labelled 8 roles × 4 poses grid.
- All 32 GLBs re-parsed in script (magic/length/COL asserted).

## Fails / NOT RUN
- Procedural forms, vertex-colour only, no textures/UV.
- Idle1 vs idle2_breath difference is subtle at 480x270 (bob/sway only).
- Activity is generic arm/prop swing per role, not bespoke acted motion;
  no elbow/knee articulation (whole-arm rotation), faces minimal.
- Robe/dress hems partly hide legs; some props rotate stiffly with arm.
- Painter-sort proof, night grade/glow composite, not engine lighting.
- COL untested, no LOD; scale vs Elyra/house, beside-real Robert-K,
  in-engine NOT RUN.
