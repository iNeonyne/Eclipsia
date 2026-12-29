# Elyra MC merged candidate — candidate only, NOT ready/final

One integrator merge, grey+wire, no weapons, no colour/texture/UV/rig.
Nothing integrated into game or pushed. User look verdict pending.

Merge: boots/gloves/proportions lane as base (44 parts kept, old dress/scarf
21 removed) + dress/scarf fix2 parts (27, incl. 6 seam tubes) + hair v2 (56).
Dress/scarf and hair slenderized x0.94/y0.97 to match boots-lane proportions.
Total 127 separate parts / 106,238 polys, bbox 0.701x0.466x1.812 m incl. halo,
feet z=0. No dagger parts (daggers_spine__* = spine, kept).

Review same-sides 1 front 2 back 3 left 4 right: all fixes present together —
bob hair + side locks, halo clear, scarf front tail, bodice seams/lacing,
skirt side/back panels no centre front panel, open back 3 spine cores clear of
scarf tails, relaxed fingers empty hands, boots grounded heel/toe, thigh
poke-through gone. No duplicates, no fix lost, no obvious new clipping.
Marmor inspect GLB: NM=0, B=96, WT=BAD (pre-existing hidden shrink overlap).

FAIL inherited: not 1-to-1 — front hips shorts-like/base patches, bodice
vest-like midriff base shows through lacing, fringe blocky/hairline patch,
face long/round blank, scarf tails ribbons, boot plates simple, 106k dense.
NOT RUN: user verdict, colour/texture/UV, rig/cloth, retopo/decimate,
in-engine, device.

Files: elyra_mc_merged_candidate.glb/.blend, merge_elyra.py, merged_stats.json,
view_1_front/2_back/3_left/4_right.png, elyra_mc_merged_same_sides_grey_wire.png.
Time ~8 min incl. renders. Tokens ~6k est.
