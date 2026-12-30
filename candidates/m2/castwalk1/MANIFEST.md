# m2castwalk1 — Briarford townsfolk walk refine (candidate only)

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 8 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 9 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration. Not sent shared.

## Contents
- 24 GLBs: elder, alba_innkeeper, smith, guard, farmer, merchant × 4 walk keyframes
  (walk1_contact_L, walk2_pass_L, walk3_contact_R, walk4_pass_R).
- Leg swing about hip (±0.46 rad contact), boot pitch, arm counter-swing,
  bob (pass +0.045 m), forward lean, lateral sway. Keyframe meshes only —
  no rig/animation claim; interpolation NOT RUN (walk_cycle.json: order, 6 fps suggested).
- Metres +Y, base y=0, facing -Z, vertex colours flat, muted Cainos,
  tapered lathe/tube bodies (not boxes), distinct hats/aprons/tools per role.
- 3,896–5,476 tris per GLB; each COL_capsule (hide_in_game) + anchors
  (hand/head/tool/foot_L/foot_R phase-aware/hip) in GLB nodes + anchors.json.
- stats.json, scene_placements.json, walk_cycle.json, m2_castwalk1.py source.
- Builders/scaffold/backdrop adapted from m2_townsfolk1.py (exec of definition
  sections only, townsfolk1 not rebuilt); Python-authored, disclosed — not Marmor/Blender.

## Proof
- proof_scene_480x270_day.png / _night.png: Briarford street, timber houses
  shingle rows/stone base/lit windows, stalls, well, lamps, organic cobble,
  8 walkers in mixed phases; stride/roles read at 480x270. Visually checked, iterated.
- preview_sheet.png: labelled 6 roles × 4 phases grid.
- All 24 GLBs re-parsed in script (magic/length/COL asserted).

## Fails / NOT RUN
- Procedural forms, vertex-colour only, no textures/UV.
- Robe/coat hems (elder, Alba, merchant) partly hide legs; boots carry the stride.
- Hand props rotate with lean only, not arm swing; staff/spear/hammer stay stiff.
- No knee-bend articulation (whole-leg rotation), faces minimal at 480x270.
- Painter-sort proof, night grade/glow composite, not engine lighting.
- COL untested, no LOD; scale vs Elyra/house, beside-real Robert-K, in-engine NOT RUN.
