# Elyra VRoid rig/animation lane — candidate

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Status: **candidate, not final, not QC-passed.** Playbooks used: 05 Rig/Animation
(§2 rig standards, §3 skinning/deformation, §4 export, §5 Elyra set, §8/8A
secondary/springs, §14 gates) + 02 Blender Character (joint topology/deformation,
outfit layering). Inputs read-only, untouched.

## 1. Inspection (parsed VRM glTF JSON chunk + Blender 5.2.4 import)

Correction to brief: "54 bones" = humanoid-mapped bones. Actual skin joints are more.

| | Base_Female.vrm | Darkness_Shibu.vrm |
|---|---|---|
| Size | 16.3 MB | 20.4 MB |
| Nodes / skin joints | 87 / **83** (2 skins, same 83) | 154 / **149** (3 skins, same 149) |
| Humanoid-mapped | 54 (incl. UpperChest, eyes, full fingers) | 54 (same set) |
| Meshes | Face 2,054 v / Body 7,797 v; ~14,804 tris total | Face 2,339 / Body 6,648 / Hair001 15,206 v; ~33,758 tris |
| Height / rest | 1.598 m, T-pose, arms span ±0.692 m, hips y=0.910 | 1.632 m body, hair top 1.65, hips y=0.944 |
| Materials/images | 15 / 25 | 15 / 27 |
| Animations in file | 0 | 0 |
| Face morph targets | 56 targets ×10 prims | 41 targets ×10 prims |
| Blendshape groups | 15: Neutral, A/I/U/E/O, Blink(_L/_R), Angry, Fun, Joy, Sorrow, Surprised, Extra | same 15 (Neutral unbound) |
| Spring groups | 2 (Bust, Skirt) | 17 (Bust, Sleeve, Skirt, 14 hair) |
| Licence in meta | CC0, redistribution/modification allow | CC0 (otherPermissionUrl empty — verify before reuse) |

Base hierarchy (world, glTF Y-up, front = **−Z**; toes/eyes at −Z):
`Root → Hips(0.910) → Spine(0.963) → Chest(1.077) → UpperChest(1.201) → Neck(1.315) → Head(1.388)`;
shoulders/arms hang off UpperChest (UpperArm ±0.108,1.273 → Hand ±0.541,1.262);
legs off Hips (UpperLeg ±0.077,0.870 → LowerLeg 0.518 → Foot 0.103 → ToeBase z−0.085).
All node rotations identity — clean retarget source. Extra joints: bust 2/side,
skirt 3 chains/side (1 deep + `_end`), eyes, full fingers 15/hand + `_end` tips,
toe `_end`s. 21 of 83 joints carry no body weight (Root, eyes-on-body, all `_end`).

Darkness extras worth copying as *pattern*, not data: skirt chains 3 deep
(`SkirtBack/Front/Side 0→1→2`), sleeve springs, hair springs stiffness 0.4 /
drag 0.4 / hitRadius 0.012–0.024 with 10 collider groups. But its 46 hair joints
are `HairJoint-<uuid>` names — unusable as a game rig without renaming/reduction,
and 149 joints is ~2× the Elyra cap. Reference only.

Springs in Base: Bust stiff 0.75/drag 0.05; Skirt stiff 0.5/drag 0.05, hitR 0.02,
leg colliders r=0.081 ×3/side. **Bust springs are rejected for Elyra** (05 §8A:
no body jiggle) — weights merged to UpperChest, bones deleted in candidate.

Weights (unique geometry): Face 100% single-influence (Head 1,810 v, eyes 122 v
each). Body influences/vert: 1:2,079 2:2,359 3:1,515 4:1,844 → ≤2 = **57%**,
below 05 §3.1 target ≥85% ≤2. No zero-weight verts, sums = 1.0, max 4. Cleanup
pass still owed before final (Clean 0.01 → Limit Total 4 → Normalize All).

Blender import: stock glTF importer reads `.vrm` directly, no VRM addon needed
(springs/blendshape-group semantics are lost — only bones/weights/morphs survive).
Artefact: imported bone tails point +Z regardless of child direction; skinning is
correct but edit-mode bone fitting by eye will mislead. Front in Blender = +Y.

## 2. Bone map to game rig (exported candidate: 83 → 31)

Full machine-readable map: `bone_map.json` (31 renames + 52 merge/delete = 83).

Core (Godot `SkeletonProfileHumanoid` names, 05 §2.2):
`Root, Hips, Spine, Chest, UpperChest, Neck, Head, Left/RightEye,
Left/Right Shoulder/UpperArm/LowerArm/Hand, UpperLeg/LowerLeg/Foot/Toes`
= 23 incl. eyes. VRM→game is a pure rename (`J_Bip_L_UpperArm→LeftUpperArm`,
`J_Bip_L_ToeBase→LeftToes`, `J_Adj_L_FaceEye→LeftEye`, …).

Fingers simplified per 05 §2.3 (full 15/hand rejected at iso zoom):
per hand `Thumb, Index, FingerGroup` (6 total). Thumb/Index keep proximal bone,
distal weights merged into it; Middle/Ring/Little all merged into FingerGroup
(Middle1 bone). Fingers are rigid paddles — acceptable for mechanical gloves,
no curl. Revisit only if a dialogue close-up is staged (OD-5).

Deleted with weights merged: bust→UpperChest; skirt chains→same-side UpperLeg
(base skirt follows thigh; Elyra cloak/tassets get their own bones, §3);
all `_end` leaf bones (no leaf bones, 05 §2.1); finger distal bones as above.

Open family decision: **UpperChest kept** (VRM has it, torso weights lean on it —
2,368 body verts). 05 §2.2 warns adding it to one cast member breaks clip sharing
with those without; cast family must all keep or all drop it. Flagged, not decided.
No twist helper bones yet (budget allows ≤4; add forearm twists only if the
acceptance poses show candy-wrapper).

## 3. Secondary chains plan (cloak/scarf/hair, 2–3 bones each)

Not in base GLB (no such meshes yet; unweighted bones must not ship, 05 §2.3).
Added when clothing/hair lanes deliver meshes. Total planned:
31 exported + 23 secondary = **54 bones** (cap 72, target 58–66 — leaner per
this lane's 2–3-bone brief; headroom for 2 forearm twists + sockets).

| Element | Chains | Parent | Notes |
|---|---|---|---|
| Cloak | `cloak_{l,c,r}_0..2` (3 cols × 3) | UpperChest, shoulder-blade height | **Never arm bones** (05 §3.2). Hand-keyed primary, springs on rows 1–2 only |
| Scarf | `scarf_{l,r}_0..2` (2 × 3) | Neck | Root locked to wrap; tails clear of arm swing + shard orbit |
| Hair bob | `hair_lock_{l,r}_0..1`, `hair_back_0..1` (3 × 2) | Head | Cap + fringe 100% Head rigid; only lock tips blend |
| Tassets | `tasset_{l,r}` | Hips | Panel-rigid, never split 50/50 between thighs |

Waist→hem weight gradient (cloak, per column; t = 0 at waist/shoulder root,
1 at tattered hem; blend adjacent bones only, zero arm influence, lining copies
outer weights exactly):

| t | UpperChest | cloak_*_0 | cloak_*_1 | cloak_*_2 |
|---|---|---|---|---|
| 0.00 | 0.70 | 0.30 | – | – |
| 0.25 | 0.15 | 0.70 | 0.15 | – |
| 0.50 | – | 0.30 | 0.60 | 0.10 |
| 0.75 | – | – | 0.35 | 0.65 |
| 1.00 (hem) | – | – | 0.10 | 0.90 |

Scarf gradient along tail: root 100% Neck→`scarf_*_0`; then 0.7/0.3, 0.3/0.7,
tip 0.1/0.9 into `scarf_*_2`. Hair locks: cap 100% Head, lock mid 0.6 Head /
0.4 `hair_*_0`, tip 0.2/0.8 into `hair_*_1`.

Springs (05 §8/8A, only if `SpringBoneSimulator3D` verified in Blazium 0.9.149,
OD-3/R6 — currently NOT RUN): hand keys must pass with springs **off** first.
Starting tuning: cloak stiff 0.8/drag 0.60/grav 0.25, scarf 1.0/0.55/0.20,
hair 1.6/0.65/0.10, radius 0.03–0.05, capsule colliders torso + upper legs
(cloak hem vs stride), head/neck (scarf/hair). Tip caps: hair ~15°, cloak ~25°,
scarf ~30°. Centre bone set, reset on teleport/dash-snap, test 30/60/120 FPS.

## 4. Weight-transfer plan (for clothing/hair/props lanes)

1. Deliver outfit/hair meshes in T-pose, same origin/scale as base (1 unit = 1 m,
   feet at origin), separate objects: body, cloak (+lining), scarf, hair, halo,
   ear units, gloves, boots. Shards never in character file.
2. Transfer from bound body: Data Transfer, Nearest Face Interpolated, vertex
   groups only; then hand-fix: armour/glove/boot plates near-rigid (one dominant
   bone, blend only at segment gaps), halo/ear units/eyes 100% Head, cloak per
   §3 gradient (overwrite transferred weights — transfer would give arm bleed).
3. Every mesh, in order: Clean (0.01) → Limit Total 4 → Normalize All
   (Lock Active off). Report influence histogram; justify >15% at 3–4 influences.
4. Zero-weight overlay clean; hunt cross-bleed in extreme poses (chin→chest,
   thigh→thigh, cloak→arm), not in T-pose.
5. Covered-body masking per outfit layer (`hides_zones`), clearance strata
   skin 0 / under 2–4 mm / mid 5.5–8.5 / plate 10–14 / drape 15–22 mm (02).
6. Renaming bones after weighting breaks weights/actions/GLB skin together —
   bone names in `bone_map.json` are frozen for other lanes unless re-exported here.

## 5. Acceptance poses (rig gate, 05 §3.4 + 02 deformation)

Screenshot each at gameplay iso camera in Blazium (Blender close-up is not proof).
Pass = no candy-wrapper collapse, no cross-bleed, plates don't bend, cloak/scarf
clear of arms/ground, halo/ear rigid, volume loss reads as stylisation.

1. T-pose rest + arms-down idle (shoulder drop, armpit)
2. Overhead reach both arms; one arm overhead + spine side-bend
3. Arms across chest (casting), elbow 135°, wrist pronation both ways
4. Deep crouch; kneel; leg split stride (hip flexion+abduction)
5. Spine twist ±40° with head counter-turn; head turn ±60° + tilt (scarf/hair clearance)
6. Dash lean (exported `dash` f4) — cloak stream, hem vs boots
7. Attack wind-up per form (Dual Blades / Sword / Scythe silhouettes)
8. Hurt recoil; death collapse (ground clipping hidden by dissolve)
9. Sanctuary pray/kneel; sit (skirt/tasset/cloak pooling)
10. Walk/run contact frames at code speed (foot plant, no skate)

## 6. Exported candidate + test actions

`elyra_base_rig_candidate.glb` (8.3 MB) + `.blend`, built by `build_rig.py`
(headless, `xvfb-run` needed for Workbench previews; libEGL absent otherwise).
Export per 05 §4.2: GLB, +Y up, deform bones only, no leaf bones, 4 influences,
no Draco, Actions mode, reset pose bones, force sampling, rest = bind pose.

Validated by re-parsing GLB (`validate_glb.py`): 34 nodes, 1 skin × 31 joints,
Body 6 prims / Face 9 prims, 15 materials/images, face morphs pruned 56→6
(`angry, joy, sorrow, surprised, blink, mouth_a` — candidate only, source intact),
3 animations × 93 channels (31 bones × T/R/S):

- `idle_loop` 60 f @30 fps (2.0 s): breathing, arm sway, head drift. Loop seam = same pose f1/f60.
- `walk_loop` 28 f (0.93 s): contact/passing ×2, arm swing, hip bob/roll, in-place.
  Stride check: ±28° legs, leg ~0.81 m → ~1.52 m/cycle → **1.63 m/s** at 28 f.
  That's brisk; code speed must match stride or angle/rate retuned (05 §3.1).
  Foot-plant/contact NOT verified — test action, not production locomotion.
- `dash` 15 f (0.5 s): crouch f1 → burst lean f4 (hips 0.91→0.78→0.85 m) → recover.
  Forward-authored, code moves/rotates character (05 §7).

Previews: `preview_idle.png`, `preview_walk.png`, `preview_dash.png`
(Workbench texture shading; face/hair look is base-model, not Elyra identity).
Poses read correctly; dash skirt clips thigh slightly (skirt weights now follow
thigh — expected, Elyra outfit replaces it).

Pose-axis cheat sheet (probed, all rest rotations identity): local X = pitch
(+ leg forward / torso lean back), Y = swing/twist (L arm + = back, R arm + =
forward), Z = side (L arm + = down, R arm − = down). Arms-down base:
L UpperArm z+68°, R z−68°. Gotcha found: clear `animation_data.action` before
posing in script or depsgraph update overwrites the pose before keying; assign
action slot explicitly (Blender 5 layered actions).

## 7. Limits / NOT RUN

- **No Blazium import test** — BoneMap auto-map, Rest Fixer, loop flags, spring
  class existence all NOT RUN (gates R1/R2/R4/R6, OD-1/OD-3). GLB parse-valid only.
- Rest pose is VRM **T-pose**; 02/05 author A-pose, Godot profile prefers T-pose
  facing +Z while this model faces −Z (glTF). Wrapper must rotate 180° or Rest
  Fixer must normalise — decide in the R1/R2 spike, don't bake blindly.
- Mesh ~14.8k tris exceeds Elyra 8–12k budget (41) — decimation/retopo is another
  lane; rig survives it only via weight transfer (§4), not automatically.
- Weight histogram below target (57% ≤2 influences); no corrective shape keys;
  no twist bones; fingers rigid; eyes kept but look-at not wired.
- Actions are rig-proof tests: no contact pass, no secondary motion keyed
  (no cloak/scarf/hair meshes yet), no combat set. Chapter 1 bill (05 §13) untouched.
- GLB carries 15 textures (8.3 MB) — final asset pipeline will re-texture; size
  is not a shipping claim.
