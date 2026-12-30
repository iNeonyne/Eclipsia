# m2mobch1 — Chapter 1 mobs refine (candidate only)

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · density/context 7 · pack/proof 9 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline
NOT RUN. No slab/checker, no raw/spend/publish/push/integration. Not sent shared.

## Contents
18 GLBs = 6 mobs × idle/attack/hurt keyframe meshes (separate GLBs, **no rig/
animation claim**): slime, wolf, boar, sprite, golem, cultist.
Metres, +Y, base y=0, facing −Z, vertex colours flat, muted Cainos + corruption
teal/violet accents. Each GLB: named part nodes, `COL_capsule` proxy
(hide_in_game), `anchor_*` nodes (mouth/head/core/orb/staff_top/fists/wings).
`anchors.json`, `stats.json`, `scene_placements.json`, script `m2_mobch1.py`
(Python-authored, disclosed; primitives adapted from m2_cast3.py — no
Marmor/Blender claimed).
Heights: slime 0.66–1.16 m, wolf 1.42, boar 1.24, sprite 1.44–1.64 (hover),
golem 2.18 (attack fist 2.62), cultist 1.92–2.35 (staff). 2,212–4,586 tris each.
Poses read distinctly: slime squash/spike/open-mouth vs flattened X-eye hurt;
wolf lunge/teeth/glow-eye vs tucked tail/flat ears; boar lowered charge/tusks;
sprite orb-forward vs drooped wings; golem raised fist vs cracked/dim core;
cultist staff-raise cast vs hunched. Faces, claws, tusks, wings, mask, crystal
cores modelled, not grey boxes.

## Proof
`proof_scene_480x270_day.png` + `_night.png`: Briarford outskirts — houses
(shingle/timber/stone/lit windows), fence, signpost, lamps, trees, bent dirt
path, organic ground (no slab/checker), 8 mob placements. `preview_sheet.png`:
all 18 poses labelled. Day+night+preview visually checked, iterated once
(wolf legs, scene crowding, slime spikes, sprite wings, golem crop).
All 18 GLBs re-parsed (magic/length/COL/anchors asserted).

## Fails / NOT RUN
Procedural Python forms, vertex-colour only, no textures/UV; painter-sort proof,
night grade + lamp glow composite, not engine lighting; COL capsule crude and
untested, no LOD; keyframe meshes only — no rig, skinning, interpolation or
in-engine animation; wolf/sprite partly occluded in proof scene; sprite wings
pale at 480×270; scale vs Elyra, beside-real Robert-K, in-engine NOT RUN.
