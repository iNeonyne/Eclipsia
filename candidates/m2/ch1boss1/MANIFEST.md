# m2ch1boss1 — Chapter1 boss/elite refine (candidate only)

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Crystal golem boss (~3.05m, crown shard fan, gold-ringed chest core, shoulder crystals, forearm blades) + cultist leader (~2.0m body, tall mitre + gold band/gem, mask, cape petals, gold pauldrons, crystal-cluster staff) × idle/attack/hurt/telegraph = 8 separate keyframe GLBs, no rig/animation claim. Telegraph poses carry ground ring meshes (outer+inner torus + rim shards) + anchors; golem attack = fist slam with crack/shard burst, cultist attack = raised staff + cast orb. Metres +Y base y=0 facing -Z, vertex colours flat, muted Cainos stone/violet + corruption teal/gold. Each GLB: named parts, COL_capsule (hide_in_game), anchor_* nodes (core/head/fist/crown/staff/hands/telegraph centre). anchors.json/stats.json/scene_placements.json included. Python-authored (m2_ch1boss1.py in pack + workspace root; scaffold adapted from m2_cast3.py, eyes/shard/backdrop/render/write_glb from m2_mobch1.py), disclosed, not Marmor/Blender. All 8 GLBs re-parsed; proof/preview visually checked day+night.

| asset | height m | tris | COL r |
|---|---|---|---|
| crystal_golem_idle | 3.05 | 6684 | 0.78 |
| crystal_golem_attack | 3.05 | 7336 | 0.78 |
| crystal_golem_hurt | 2.85 | 6728 | 0.78 |
| crystal_golem_telegraph | 3.35 | 8052 | 0.78 |
| cultist_leader_idle | 2.72 | 5694 | 0.42 |
| cultist_leader_attack | 2.96 | 6810 | 0.42 |
| cultist_leader_hurt | 2.44 | 5278 | 0.42 |
| cultist_leader_telegraph | 2.74 | 7302 | 0.42 |

Proof: Briarford outskirts 480x270 day+night (golem telegraph, cultist attack + telegraph, timber houses/lit windows/fence/lamps/bent dirt path, organic ground no slab/checker); labelled preview_sheet all 8 poses.
Fails: procedural forms, vertex-colour only no textures/UV; golem stone still grey-leaning at 480x270 (moss/teal/gold accents carry it); faces small, mask eyes minimal; robe/cape petals stiff, no cloth/rig/interpolation; telegraph rings are static meshes, no shader pulse/emissive (night glow is grade only); painter-sort proof composite; COL untested, no LOD; scale vs Elyra/house and beside-real Robert-K NOT RUN.
