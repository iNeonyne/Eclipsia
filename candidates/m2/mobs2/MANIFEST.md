# m2mobs2 — mob fix for mobs1 FAIL75 (candidate only)

Fixes Lane A FAIL75 "blocky/grey, detail lost": bevelled octagonal tapered
prisms + lathe/ball curved forms + tapered tube limbs (no plain boxes),
strong per-mob colour separation (indigo wolf / mint-gold sprite / rust-bone
husk / moss-bark bramble / sandstone-teal golem / purple-bronze boss, pale
face plates + bellies), enlarged eyes with dark sockets, brows, teeth/fangs/
tusks, long pale/teal claws, ringed glowing cores. Boss silhouette/scale kept.
Manual/Python vertex-colour flat GLBs, metres +Y facing -Z, separated named
nodes, anchors (head/bite/core/claw/fist/cast), COL_capsule proxy.
Look verdict Neonyne's, independent QC owed, rig/anim/in-engine/device NOT RUN.
No raw store art, spend, publish, push, or integration. NOT SENT (parent sends).

## Contents (6 GLBs)
| mob | height m | tris | parts | read at 480 |
|---|---|---|---|---|
| corruption_wolf | 1.36 | 2858 | 33 | indigo, cream face/belly, amber eyes, fangs, teal spines |
| shard_sprite | 1.62 | 2322 | 18 | mint core, pale face, gold halo/wing tips, orbit shards |
| husk | 1.86 | 4092 | 25 | rust hood/cloth, bone face/ribs, red eyes, long claws |
| bramble_beast | 1.44 | 5198 | 33 | moss/leaf back, cream face/tusks/claws, berries |
| crystal_golem | 1.92 | 4652 | 31 | sandstone (not grey), ringed teal core, knuckles/toes |
| remnant_warden_boss | 3.04 | 5354 | 38 | purple cape, bronze trim/horns, cyan crown/core/claws |

Proof: lineup_480x270.png, scene_day_480x270.png, scene_night_480x270.png,
preview_2x.png (960x540 nearest). Source m2_mobs2.py kept + in zip. stats.json.

## Verified
GLB parse all 6 (magic/version/length match, nodes/anchors/COL present).
Visually checked lineup + scene day/night at 480x270: six silhouettes distinct,
faces/eyes/claws/cores read day and night, boss ~1.6x husk, no grey wash,
organic path/ground patches (no checker/slab), contact shadows.

## Maker QC 47/60 = 78.3 ABOVE75 (maker-QC only)
variety 9 · silhouette 9 · palette/style 8 · scale/read 8 · pack/proof 8 ·
Cainos/Robert-K exact 5 = 47/60.

## Fails / blockers
Tri counts 2.3k-5.4k/mob heavy for mobile (detail bought with geometry; LOD/
decimation owed), still procedural faceted forms, sprite halo/wing read
ring-like at small size, wolf darkest of set, static poses, no rig/weights/
animation/LOD, vertex colour only (no textures/UV), Pillow painter proof not
Robert-K pipeline, COL capsule proxy only. Rig/anim/in-engine/device NOT RUN.
