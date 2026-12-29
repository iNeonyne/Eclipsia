# Elyra MC face fix — candidate only, NOT ready/final

Input: assembly/hips-midriff-fix (merged candidate + hips). Candidate not
overwritten. Grey+wire, mesh only, no weapons/colour/texture/UV/rig.
Nothing integrated into game or pushed. User look verdict pending.

Fixes (2 review passes + cap pass, Blender CLI):
- Base head small deform: chin/jaw lifted up to 24mm fading to eye line
  (shorter lower face), jaw narrowed up to 8%, chin pulled back 6mm,
  gentle eye-socket indent + muzzle flatten. Cheekbones/hair/halo untouched.
- 12 separate face parts: eye/iris/pupil/lash/brow per side + tiny nose +
  mouth. Eyes flattened/inset in pass 2 (pass 1 bulged, nose read as hole);
  brows lowered to fringe gap; mouth widened/raised. Tube caps added pass 3.

141 separate parts / 111,326 polys, bbox 0.701x0.466x1.812 m incl. halo.
Marmor inspect GLB: NM=0, B=96, WT=BAD (same inherited hidden shrink
overlap as hips candidate; face parts added no new boundary).

PASS: face no longer blank — eyes/lash/brow/nose/mouth read head-close and
full-front; lower face shorter/narrower; halo/scarf/hair clearance kept.
FAIL: not 1-to-1 — eyes round/dark vs art crimson almond (texture later),
right brow hidden by fringe, nose/mouth faint, chin still pointed,
fringe blocky/hairline patch inherited, 111k dense.
NOT RUN: user verdict, colour/texture/UV, rig/cloth, retopo/decimate,
in-engine, device.

Files: elyra_mc_face_fix.glb/.blend, fix_face.py, stats.json,
view_head_front/34/side.png, view_full_front.png,
elyra_face_fix_grey_wire_sheet.png.
Time ~7 min incl. 3 render passes. Tokens ~7k est.
