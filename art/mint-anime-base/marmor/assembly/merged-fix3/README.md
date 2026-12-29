# Elyra MC merged fix3 — candidate only, NOT ready/final

Merge (one integrator, Blender CLI): face-fringe fix2 base (jaw/fringe/face)
+ bodice-scarf fix3 parts (17 bodice/trim/detail/clasp/strap/scarf objects
swapped in) + boots-feet fix (8 old flat plates/heels removed, 48 new detail
parts in). Grey+wire same-sides (1 front 2 back 3 left 4 right) + head front.
No weapons/texture/UV/rig. Nothing integrated/pushed. User verdict pending.
MC work stopped after this merge (1h limit from 12:00).

190 separate parts / 117,132 polys, bbox 0.701x0.478x1.812 m incl. halo,
feet z=0, weapons 0, duplicate names 0. Marmor inspect GLB: 117,122 tris,
NM=0, B=96, WT=BAD (pre-existing hidden shrink overlap, same as merged-latest;
merge added no new boundary), 5% slivers.

PASS: all three fixes together — diagonal fringe + brows/eyes visible,
fuller diagonal scarf with twisting tattered tails, narrower bodice waist,
layered knee shields/chevrons/shin detail/ankle cross/heel on boots,
open back 3 spine cores clear of tails, no centre front panel, halo clear,
empty relaxed hands, boots grounded. No duplicates/fix lost/new clipping seen.
FAIL inherited: not 1-to-1 — fringe jagged/blocky, chin pointed, bodice
vest-like with small waist light patch, scarf tails still ribbons, shin
plates light slabs, heel short, 117k dense (retopo/decimate owed).
NOT RUN: user verdict, colour/texture/UV, rig/cloth, retopo, in-engine, device.

Files: elyra_mc_merged_fix3.glb/.blend, merge_fix3.py, stats.json,
view_1_front/2_back/3_left/4_right.png, view_head_front.png,
elyra_mc_merged_fix3_same_sides_grey_wire.png.
