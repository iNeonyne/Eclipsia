# Elyra MC hips/midriff fix — candidate only, NOT ready/final

Input: assembly/merged-candidate. Grey+wire, no weapons, no colour/texture/UV/rig.
Nothing integrated into game or pushed. User look verdict pending.

Fixes (2 review passes + material reassign pass):
- Midriff: bodice front was behind/equal to base at z1.05-1.18 (base centre
  front -0.084..-0.094 vs bodice -0.082..-0.088), so light base showed as a
  diamond through the lacing. Pushed bodice/trim/detail front verts out up to
  20mm (gaussian z centre 1.11) so dress covers base, lacing stays on top.
- Front hips: bodice ended z~0.895 and hip flaps were side-only, leaving light
  base pelvis/thigh-top reading as shorts. Added 2 separate pointed front hip
  panels (dress_hip_front_panel_l/r, 130 polys each, solidified 6mm) z1.005
  down to tip z0.80, centre slit kept, no centre front panel. Remaining light
  triangles are bare thigh between panel tip and boot top (high-cut read).

129 separate parts / 106,498 polys, bbox 0.701x0.466x1.812 m incl. halo, feet z=0.
Marmor inspect GLB: NM=0, B=96, WT=BAD (pre-existing hidden shrink overlap, same as merged).

FAIL inherited: not 1-to-1 — bodice vest-like, small light patch at right waist
edge, fringe blocky/hairline patch, face long/round blank, scarf tails ribbons,
boot plates simple, 106k dense.
NOT RUN: user verdict, colour/texture/UV, rig/cloth, retopo/decimate, in-engine, device.

Files: elyra_mc_hips_midriff_fix.glb/.blend, fix_hips_midriff.py, stats.json,
view_1_front/2_back/3_left/4_right.png, view_front_close.png,
elyra_mc_hips_midriff_fix_same_sides_grey_wire.png.
Time ~9 min incl. 3 render passes. Tokens ~6k est.
