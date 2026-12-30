# m2elyrawalk1 — Elyra walk cycle refine (candidate only)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No raw/spend/publish/push/integration. Not sent shared by maker.

## Maker QC
Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 8 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 9 · Cainos/Robert-K exact 5)

## Contents
- 6 walk keyframe GLBs, separate meshes, **no rig/animation claim**:
  `elyra_walk1_contact_L`, `walk2_down_L`, `walk3_pass_L`,
  `walk4_contact_R`, `walk5_down_R`, `walk6_pass_R` (loop order as listed)
- Each: named parts (hair_bob/fringe/locks, head/eyes/brows/cheeks, scarf_wrap/band/
  tail_front/tail_front2/tail_back/trim/gem, halo_segmented, torso/bodice/sash,
  skirt_petals/under/upper, arms puff/black gloves/gold cuffs, thigh boots+gold trim,
  crystal_blade held down), anchor nodes (head/halo/hands/feet/weapon/chest),
  `COL_capsule` collision proxy (hide_in_game). 7,576 tris/pose, height ~1.95–2.04 m incl. halo.
- Metres, +Y up, base y≈0, facing −Z, vertex colours, flat shading, no textures/UV.
- `anchors.json`, `stats.json`, `scene_placements.json` (walk order + proof placements).
- Proof: `proof_scene_480x270_day.png` + `_night.png` — contact_L centre,
  pass_L / contact_R flanking, Briarford street backdrop built in-script
  (houses shingle/timber/stone base/lit windows, trees, lamps, fence, organic cobbles).
- `preview_sheet.png` — all 6 phases labelled.
- Script `m2_elyrawalk1.py` in pack + workspace root. Python-authored (not Marmor/Blender);
  scaffold reused from `m2_elyrakey2.py`, disclosed.

## Locks applied
White bob, broken segmented gold halo (missing segment gap), clear purple scarf
wrap + front/back tails with gold trim, purple petal skirt, black gloves gold trim,
thigh boots gold trim, elegant adult proportions, light tapered face (#F4CCA8)
with readable eyes/brows. Arms counter-swing vs legs, dy bob (contact/down low,
pass high), skirt/scarf sway alternates per phase, blade held down throughout.

## Honest fails
- Procedural Python forms, vertex-colour only, no textures/UV; painter-sort proof
  render, night grade + lamp glow composite, not engine lighting.
- Front 3/4 proof: stride partly hidden by long petal skirt + scarf tails;
  walk phase read is clearest in preview sheet / legs below skirt, subtle at 480×270.
- No rig, no interpolation, no foot-slide/stride-length test; loop smoothness NOT RUN.
- Face small at 480×270; halo tall; scarf tails dominate torso front.
- COL single capsule proxy, no LOD1; scale vs house kit / beside-real Robert-K NOT RUN.
