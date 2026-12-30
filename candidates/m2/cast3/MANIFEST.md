# m2cast3 — townsfolk refine (candidate only)

Cast2 verdict: Elyra identity reads (white bob/purple/halo) candidate noted; townsfolk still blocky, refine later. This pack is that refine. Elyra identity kept: white bob shell + fringe/locks, purple bodice, two-layer purple petal skirt, gold sash/brooch, SOLID gold torus halo + teal gem, teal crystal shard blade (one crystal blade Ch.1, shard only).
Manual/Python (script `m2_cast3.py` in pack + workspace root, sources kept), vertex colours, flat shading, muted Cainos-leaning palette. No raw store art, no spend/publish/push/integration. Look verdict Neonyne's; independent QC owed; rig/animation/in-engine/device/Robert-K pipeline NOT RUN. NOT sent shared by maker.

## Refine vs cast2 townsfolk
- Smoother construction: higher-segment lathe/ball/tube, shoulder balls, sleeve cuffs, knee-bent legs, jaw/ears/nose/mouth/brows/cheeks.
- Role poses (no more identical arms-down): innkeeper tray+mug+bread held / hand on hip + braid + apron pocket; smith hammer raised / hand on hip + apron straps + hair sides; elder book held + crystal staff with gold ring + robe folds/trim; farmer veg basket carried (veg visible) + hoe + scarf; fisher rod carried angled with line/bobber (no longer crosses neighbours) + fish basket + coat buttons; guard curved shield front with rim/boss + tabard crest/folds + cape + chin strap + spear.
- Cloth fold ridges on aprons/robe/overalls/coat/tabard (subtle tone), collars/scarf/buttons.
- Proof scene: path, rounded canopy trees, bushes, fence, lamp; lineup spacing widened so props do not cross.

## Contents
7 GLBs (metres, +Y up, facing -Z): elyra 1.99m incl halo 6628 tris, innkeeper 1.78/5224, smith 2.09 incl raised hammer/3896, elder 1.78/4760, farmer 1.80/4392, fisher 1.82/4764, guard 2.17 incl spear/4418.
Each: separated named part nodes (head/neck/eyes/brows/ears/nose/mouth/jaw, arm_upper/lower/hand/cuff/shoulder L+R, leg/boot L+R, costume + prop), anchors anchor_hand_L/R, anchor_head, anchor_weapon, COL_capsule proxy (extras hide_in_game).
Proof: lineup_480x270.png, scene_day_480x270.png, scene_night_480x270.png, preview_2x.png, stats.json, m2_cast3.py.
GLB parse verified all 7 (magic/version/length/nodes/tris). Visually verified lineup + scene day/night at 480x270: Elyra identity + all six roles distinct.

## Maker QC 46/60 = 76.7 ABOVE75 (maker only)
variety 9, silhouette/identity readability 8, palette 8, scale/proportions 7, pack/proof 9, Robert-K/Cainos exact 5.

## Fails
Still procedural low-poly: apron/tabard arc shells can read slab-flat front-on, faces crude at zoom (brow/mouth marks), arms static posed (no rig/weights/animation), petal skirt stiff, hair shells hard-edged, tri counts 3.9-6.6k per character heavy for mobile LOD-less use, renderer Pillow painter proof not Robert-K/in-engine (NOT RUN), night is grade + lit windows/lamp not engine light. Candidate only.
