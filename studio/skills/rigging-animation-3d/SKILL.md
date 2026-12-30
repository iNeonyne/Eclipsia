---
name: rigging-animation-3d
description: >
  Rigging + skeletal/procedural animation for Eclipsia 3D-pixel characters
  in Blazium: parts-vs-skeleton decision, minimal chibi bone set, weights,
  BoneMap retargeting, AnimationTree layers, stepped 8-12fps, cape/hair
  secondary motion, CC0 clip sources. Use before rigging/animating any
  Elyra/cast/mob. Companions: low-poly-character-3d (silhouette),
  blazium-animation (Player/Tree/Tween API), 3d-character-modelling.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Rigging & Animation 3D (Eclipsia)

Judge at 640 in-engine, stepped. Candidate != done; IQC>=75 + style>=75 +
owner verdict to lock; maker never self-QC. Quality > tokens/caps.

## 1. Pick the cheapest rig that reads (decide first, write it down)
| Route | Use when | Cost/risk |
|---|---|---|
| Parts rig: separate meshes, pivot rotation in code/AnimationPlayer | Chibi/stubby limbs, rigid cloth/armour, Chapter 1 default; townsfolk, simple mobs | Cheapest, no weight defects; stiff if limbs must bend visibly |
| Skeletal (Blender/Marmor -> GLB Skeleton3D) | Elyra hero, bending elbows/knees/spine, borrowed/retargeted clips, cape chains | Weight painting + retarget traps below |
| Hybrid (default hero answer) | Skeletal body + rigid parts parented to bones (halo, blade, gloves, hair clumps, cape segments) | Best readability at 640; rigid parts never smear |

Do not build a full humanoid rig for a character whose joints are
invisible at game size. Prove stiffness is a real defect in a stepped
640 clip before upgrading parts -> skeletal.

## 2. Minimal bone set (chibi, ~20-28 deform bones)
Root (no weights, carries motion) -> Hips -> Spine -> Chest -> Neck ->
Head; Shoulder/UpperArm/ForeArm/Hand x2; UpperLeg/LowerLeg/Foot x2.
Add only if visible: Toe, Jaw/eyes (usually marks, skip), cape chain
3-5, hair/scarf chain 2-3, weapon socket (BoneAttachment3D, not a
deform bone). Fingers: skip at 640, mitten hands. Twist bones
(forearm/upper-arm) only if candy-wrap shows in stress poses.
- Joints sit at rotation pivots inside the volume, not on surface.
- Slight natural pre-bend: elbow back, knee forward, or IK flips.
- Consistent bone roll; mirrored names `.L/.R` in Blender, profile
  names after retarget (below). Scale/rotation applied, feet at
  origin, uniform scale — never squash to fit pixel look.
- Modelling pose: A-pose 30-45deg deforms shoulders best, but see
  retarget trap: borrowed clips assume T-pose rest.

## 3. Skinning / weights
- <=4 influences/vertex (mobile), normalized, prune <0.01.
- Smooth falloff over 1-2 loops at joints; 50/50 at the joint line.
  Hard 1/0 cut = crease; too wide = rubber limbs.
- Rigid things are 1.0 to one bone: halo, blade, boots, gloves,
  hair clumps, armour plates. Gradient on rigid = melting.
- Head rigid above jawline, blend only in neck. Outer side of
  elbow/knee keeps upper-bone weight longer to hold volume.
- Automatic/heat weights are a starting point, never the finish.
  Heat fails on non-manifold/kitbashed/AI meshes: fix manifold
  first, or transfer weights from a clean proxy mesh.
- Stress-pose proof before animating: arms up/T, deep elbow+knee
  bend, spine twist, head turn, crouch. Screenshot each at 640.
  Fix collapse/candy-wrap/sunken shoulder here, not in clips.
- Corrective shape keys only for a named defect visible at 640;
  each one is export+blend cost. Prefer helper bone / weight fix.

## 4. Export + Blazium import / retargeting
- GLB, deform bones only (Rigify: export DEF set, never controls/
  MCH/ORG). One Action per clip, name `idle`, `walk-loop`, etc.;
  loop suffix conventions verified against installed Blazium build.
- Sharing clips across characters needs identical bone names + rest
  pose: import with BoneMap + SkeletonProfileHumanoid (56 bones,
  17 required), bone renamer on, unique skeleton node name so track
  paths match. Animation-only GLBs import as AnimationLibrary with
  the same BoneMap.
- A-pose rest + borrowed T-pose clips = arms at wrong angle unless
  Rest Fixer "Fix Silhouette" (and axis overwrite) is on. Overwrite
  destroys original rest: keep an un-retargeted master GLB.
- Silent failures are normal: BoneMap naming missing bones, tracks
  pointing at the source file's skeleton node, missing RESET.
  After every import: play each clip, check bones actually move,
  check RESET pose, check facing (+Z glTF vs -Z gameplay: rotate
  visual root 180deg Y, not the skeleton).
- Verify all API/import-option names against installed Blazium
  0.9.149 before scripting `.import` files; enum values drift.

## 5. Clip set + AnimationTree
Chapter 1 set: idle, walk, run, attack (1 crystal blade, shards on
attack only), dash, hit, death + interact/talk if scene needs it.
No set/rig expansion before Elyra model IQC + owner verdict.
- Locomotion: in-place clips + code velocity (responsive, default).
  Root motion only for one-shots where feet must plant (dash,
  knockback, climb). Gameplay owns state/velocity; tree presents.
- Foot-slide: measure planted-foot ground speed from the clip and
  set controller/BlendSpace speed to it; retargeted bodies scale
  by Skeleton3D motion_scale. Eyeballing guarantees skating.
- Layers need explicit bone filters: glTF pads clips with all
  joints, so an unfiltered upper-body OneShot snaps unlisted bones
  to RESET. Filter defines the layer, not missing tracks.
- Blend times short (0.1-0.2s); hit/attack interrupt, locomotion
  does not. Events (hit frame, footstep, shard spawn) as method/
  signal tracks, tested, not timed by eye in code.

## 6. Stepped pixel motion + secondary
- Quantize pose updates to 8-12fps (snap animation time/pose);
  keep gameplay movement smooth underneath or character judders
  against world. Test pan + walk together for swimming.
- Anticipation/follow-through exaggerated: at 48-96px, subtle
  motion is invisible. Silhouette change per key pose or cut it.
- Cape/hair/scarf: procedural spring/lag on chain bones or parts
  (angle lag + clamp), cheaper and more controllable than cloth
  physics on POCO. No idle floating crystals (canon).
- Telegraphs RED, thick, readable stepped at 640 (combat canon).

## 7. Borrowed clips (licence-checked, reference-first)
- Quaternius Universal Animation Library 1/2: CC0 per author page
  (free portion; full kit pay-what-you-want). KayKit Character
  Animations: CC0 free tier. Both retargetable humanoid GLB/FBX.
  Verify licence file inside the actual download, record it beside
  the asset; pack licences change (some newer Quaternius = QAL).
- Mixamo: free w/ Adobe ID, royalty-free in games, no raw
  redistribution / AI training — reference/retarget source only,
  account needed, verify terms before shipping (see low-poly skill).
- Borrowed clip on chibi proportions always needs proportion pass:
  stride length, arm swing vs cape, head bob. Retarget != done.
- Never ship a recognisable borrowed clip unmodified as Elyra's
  signature move; use as timing reference, re-key hero actions.

## QC gate
Stress poses + every clip stepped at 640 in scene beside cast,
foot-slide measured, layers filtered, RESET checked, import
re-verified fresh. IQC>=75 + style>=75, owner verdict final,
POCO FPS/touch NOT RUN until device proof.
