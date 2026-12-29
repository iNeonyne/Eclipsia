# Elyra ready 3D rig example — 2026-12-29 (candidate)

User wants a 3D rig (not 3D model): Elyra 2D sprite parts attached to a 3D skeleton, video style.

## Shown
- `rig_skeleton_diagram_numbered.png` — A: Mixamo-style skeleton over reassembled parts;
  B: 19 numbered parts -> bone each hangs from.
- `unity_rig_prototype_numbered.png` — in-engine Unity render (7000.0.0b2, EclipsiaProof):
  1 idle + skeleton overlay, 2 run key pose, 3 attack key pose + slash arc.
  Bones rotated in code; parts are alpha-cutout quads childed to bones.
  Builder: `unity/EclipsiaProof/Assets/Eclipsia/Editor/RigExampleBuilder.cs`,
  scene `Assets/Eclipsia/RigExample/RigExample.unity`, parts copied to
  `Assets/Eclipsia/RigExample/Parts/` (19 PNGs, crystal VFX excluded).

## Skeleton used
Mixamo bone naming (mixamorig:Hips/Spine/Spine1/Spine2/Neck/Head, Left/Right
Shoulder/Arm/ForeArm/Hand, UpLeg/Leg/Foot) built as a Transform hierarchy in Unity,
plus extra spring bones `halo_bone`, `scarf_tail_01` (cloak hangs from shoulders).
No mesh. This hierarchy is ready to be replaced by / retargeted from a real
Mixamo FBX (needs Adobe ID download) or Mesh2Motion CC0 skeleton.

## Mesh2Motion download — NOT used
Attempted free CC0 download (no account) via sparse git clone of the Mesh2Motion
app repo into `mesh2motion/` here. The result failed an execution-risk check, so
its content was not imported, loaded, copied, or processed. It sits untouched;
parent/user decides whether to approve processing it or delete it. Mixamo needs
an Adobe account sign-in (browser task for parent), not done here.

## Honest flaws / NOT RUN
- Poses are hand-set key poses in code, not Mixamo/Mesh2Motion animation clips.
  Fluid motion, springs, dash, direction turn (parts edge-on / yaw-lock /
  texture swap per direction) NOT RUN — that is the real gate.
- S direction parts only; rough cuts/painted-under approximation from the S pack
  show at joints (black pelvis band at waist, cloak tops, scarf slices).
- Run legs mostly hidden by cloak/centre panel; cloak bell still hides stride.
- Screen L/R naming (front view), not character L/R.
- Candidate only, not final/integrated. Chapter 1 NOT READY, Gate 1A 0/18,
  strictly-final art 0. No push/APK.
