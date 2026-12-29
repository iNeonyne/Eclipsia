# Elyra MC merged latest — candidate only, NOT ready/final

Merge (one integrator, Blender CLI): hips-midriff candidate + face-fix parts
(face-fix assembly already contained hips) with hair v2 (56 parts) removed and
hair v3 (65 parts / 5,970 tris) attached, slenderized x0.94/y0.97 to match
merged body proportions. Grey+wire, no weapons, no colour/texture/UV/rig.
Nothing integrated into game or pushed. User look verdict pending.

150 separate parts / 112,828 polys, bbox 0.701x0.466x1.812 m incl. halo,
feet z=0. Marmor inspect GLB: NM=0, B=96, WT=BAD (pre-existing hidden shrink
overlap inside glove/boot, same as hips/face candidates; hair swap added no
new boundary).

Review (same-sides 1 front 2 back 3 left 4 right + head close): all fixes
present together — hair v3 bob/fringe/side locks, face eyes/lash/brow/nose/
mouth, detailed broken halo clear of head, scarf front tail, bodice seams/
lacing with midriff covered, front hip panels with centre slit (no centre
front panel), open back with just 3 spine cores clear of scarf tails, relaxed
empty fingers, boots grounded. No duplicates, no fix lost, no obvious new
clipping/floating from hair swap; eyes visible under fringe.

FAIL inherited: not 1-to-1 — right brow partly hidden by fringe, chin pointed,
eyes round/dark (texture later), small light patch right waist edge, bodice
vest-like, scarf tails ribbons, boot plates simple, 113k dense
(retopo/decimate owed).
NOT RUN: user verdict, colour/texture/UV, rig/cloth, retopo, in-engine, device.

Files: elyra_mc_merged_latest.glb/.blend, merge_latest.py, stats.json,
view_1_front/2_back/3_left/4_right.png, view_head_front/34.png,
elyra_mc_merged_latest_same_sides_grey_wire.png.
Time ~2 min merge+render+inspect. Tokens ~5k est.
