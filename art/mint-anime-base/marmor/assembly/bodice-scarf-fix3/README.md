# Elyra MC bodice/scarf fix3 — candidate only, NOT ready/final

Input: merged-latest. Blender CLI grey+wire same-sides (1 front 2 back 3 left
4 right) + torso front. No weapons/texture/UV/rig. Nothing integrated/pushed.
User look verdict pending. Timeboxed lane, stopped after 2 passes.

Review vs art: bodice vest-like/straight waist, scarf cowl thin, tails straight
ribbons vs art layered diagonal wrap + long flowing tattered tails.

Pass 1: bodice hourglass cinch, bust lobes, underbust tuck, diagonal neckline,
front fold ripple; scarf cowl/wraps fuller (+5.5%) with fold ripple and stronger
diagonal tilt; tails twist, taper to shredded tips, curled edges, travelling
wave, longer tips, back tails sweep back/out (spine clear). Added diagonal seam
tubes — review: read as sticks/cage, removed in pass 2.
Pass 2: seam tubes removed; bodice waist sides pushed out to cover light base
patch (patch smaller, still visible front-left waist).

Stats: 150 separate parts / 112,828 polys, bbox 0.701x0.478x1.812 m incl. halo,
feet z=0, weapons 0. Marmor inspect pass1 GLB: 113,592 tris, 5% slivers
(pass2 same part count as merged-latest; inspect not rerun).

PASS: scarf fuller/diagonal, tails twist/taper/flow vs boards, waist narrower,
locks kept (no centre front panel, open back 3 spine cores clear of tails,
halo clear, boots grounded).
FAIL: not 1-to-1 — bodice still vest-like with cage lacing, small waist light
patch remains, scarf tails still ribbons not cloth, 113k dense.
NOT RUN: user verdict, colour/texture/UV, rig/cloth, retopo, in-engine, device.

Files: elyra_mc_bodice_scarf_fix3.glb/.blend, fix_bodice_scarf.py, stats.json,
view_1_front/2_back/3_left/4_right.png, view_torso_front.png,
elyra_mc_bodice_scarf_fix3_same_sides_grey_wire.png.
Time ~7 min Blender+renders. Tokens ~6k est.
