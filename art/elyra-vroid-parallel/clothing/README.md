# Elyra clothing — CANDIDATE, not final

Built procedurally (existing uploaded parts not reused: different rig/proportions,
44k tris; reshaping would cost more than clean procedural lofts).

## Fit / scale
- 1:1 over VRoid `Base_Female.vrm` (measured: height 1.598 m, T-pose,
  hips 0.91, chest 1.20, neck 1.316, shoulder x ±0.108 z 1.273,
  elbow ±0.327, wrist ±0.541, hip ±0.077, knee z 0.518, ankle z 0.103).
- For 1.65–1.79 m final height: scale whole assembled character ×1.03–×1.12.
- Blender Z-up, front = +Y; GLB export front = −Z, matching the VRM.
  All transforms baked, origin at ground centre. No armature/weights yet —
  integrator must weight-copy from body (cloak/scarf/skirt need 2–3 bone
  chains per playbook; rigid pauldrons/boots 100% one bone).

## Parts (GLB tris verified by parsing exported files)
| file | objects | tris |
|---|---|---|
| elyra_armour_dress.glb | 9 | 3,736 |
| elyra_cloak.glb | 16 | 3,168 |
| elyra_scarf.glb | 5 | 3,192 |
| elyra_boots.glb | 14 | 3,916 |
| elyra_armguards.glb | 12 | 3,536 |
| elyra_clothing_all.glb | 56 | 17,548 |

Plus `elyra_clothing.blend`, `build_clothing.py` (deterministic rebuild +
preview), `preview/{front,back,side,iso}.png` (iso = ortho pitch −35.264°,
yaw 45°; Cycles CPU — Workbench unavailable headless, no libEGL).
Preview body is the raw Base_Female (teal hair, white shirt sleeves are the
base's own, NOT in clothing exports).

## Construction (real volume, no cards)
- Layered strata: dress (innermost) < cloak < scarf (outermost), each offset.
- Folds are geometry: angular fold displacement on dress/skirt/boot lofts,
  ripple displacement on cloak/scarf/tasset panels, displaced scarf wraps.
- Solidify thickness applied: dress/cloak 3.5–4.5 mm, lining 2.5 mm,
  scarf tails 5 mm. Tattered hems are geometry teeth.
- Cloak = 5 split panels (centre-back, 2 side-back, 2 front drapes), each
  black outer shell + separate purple lining shell inset 7 mm, visible at
  front opening/edges/hem. Inner skirt shell prevents see-through at stride.
- Canon: black armour dress, purple ONLY scarf + lining, gold trim/clasps,
  red gems, hands left skin (armguards stop at wrist), no shards/halo/hair
  (other lanes). Concept sheet's white dress panel / purple crystals NOT
  followed — task canon overrides.

## Limits / known flaws (honest)
- Candidate blockout-plus, not sculpted: cloak back reads slab-like, scarf
  front tail stiff, dress skirt pleats regular, boot feet blocky.
- No textures/UV painting (flat Principled colours; simple loft/panel UVs),
  no normal/emissive maps, no weights/rig, no acceptance-pose or clipping
  test (T-pose fit only), no Blazium import test. Gates NOT RUN.
- Dress hides_zones: torso+hips+upper thigh; assembler should mask covered
  body. Boots cover to mid-thigh (z 0.745).
