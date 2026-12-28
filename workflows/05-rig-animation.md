# 05 — Rigging + Animation Craft (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. Verdict in one page; 1. Reference games / pipelines — take / adapt / reject; 2. Rig standards; 3. Skinning / weights craft; 4. Authoring workflow: Blender → GLB → Blazium; 5. Animation sets, counted per class; 6. AnimationTree design in Blazium; 7. Root motion vs code motion — decision; 8. Secondary motion: cloak / scarf / hair / halo; 8A. Jiggle physics (2026-12-27 research). Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Boundary header.** This file **owns** rig/animation craft: skeleton
> standards, bone naming/budgets, skinning/weights, clip sets, AnimationTree
> structure, root-vs-code motion, secondary motion, animation LOD/update
> rates, and the Blender→GLB→Blazium rig validation route.
> It does **not** own: combat feel/frame data/cancels/hitstop
> ([25](25-animation-combat-feel.md) — this file authors clips *to* 25's
> millisecond data, never the reverse); character modelling/topology
> ([02](02-blender-character.md), deep technique
> [12](12-blender-3d-modeling-deep.md)); character look/cast family
> ([31](31-character-design.md)); asset budgets/import presets/optimiser law
> ([41](41-asset-pipeline-import-validation.md) — numbers quoted here are
> summaries, 41's tables win); VFX construction/trails/telegraphs
> ([15](15-vfx.md)); shard presentation/assembly motion
> ([70-elyra-shard-forms-production.md](70-elyra-shard-forms-production.md), new — this file
> owns only the body gesture and the sync marker the shards key off);
> enemy roster/jobs ([61](61-enemy-creature-roster-design.md)); NPC/companion
> behaviour ([47](47-ambient-npc-town-life-companion.md)); dialogue staging
> ([55](55-cutscene-dialogue-staging.md)). Canon + master directive +
> Neonyne's latest direction win over this file. Excluded, never re-propose:
> localization, accessibility, marketing, monetization.
>
> **Scope lock** `[Canon]`: Blazium 0.9.149/GDScript, 3D isometric,
> **mobile-only Android**, pixel-texture style, Chapter 1 (Briarford/West)
> first. Elyra identity: short white bob, red eyes/gems, thin gold halo +
> gold ear units, tattered black cloak (purple lining), purple scarf, black
> armour dress, skin hands at full health with robotic internals
> revealed when damaged (Neonyne 2026-12-27), mechanical boots, **12 white shards as a separate
> unskinned system** — never merged, never weighted to the body. Cast: 29
> named characters + enemies; one style family is a hard rule, and the rig
> family below is how that rule survives production.
>
> **Labels** (per [44](44-how-to-research-game-dev.md)): `[Canon]` adopted
> truth · `[Sourced]` cited source states it · `[Proposal]` Eclipsia rule
> derived from sources, validate before quoting as fact · `[Verify]` must be
> proven in Blazium 0.9.149 / on device before reliance. Certainty is
> moderate at best until the §14 gates run: most engine evidence is upstream
> Godot 4.x documentation, not Blazium-on-device measurement.

> **SUPERSEDED banner (2026-12-28): §§0–16C 3D-Elyra rig/animation
> content is superseded for the current HD-2D detailed 2D cast**
> (Elyra/NPC 256×384 sprites, 8 guaranteed / 16 stretch). Current route:
> **§16D 2D rig + §16E 2D animation** below (and 31/04 for design/craft).
> §§0–16C remain historical/reference craft (e.g. any approved 3D town
> props/creatures) — do not build a 3D Elyra from them.

## 0. Verdict in one page

1. **Two skeletons, always.** The Blender authoring rig (Rigify controls,
   IK/FK, MCH/ORG) is not the shipped skeleton. What ships is a single-root,
   deform-bones-only export skeleton with canonical names (§2). Managing
   that difference is the whole job `[Sourced S1]`.
2. **One humanoid skeleton family for the whole cast** `[Proposal]`: same
   core bone names, hierarchy, and rest convention for Elyra, named cast,
   crowd, and humanoid enemies; bespoke rigs only where anatomy/posture
   genuinely differs (Runner husk, Mites, Brute proportions, bosses,
   creatures). Shared clips are the only way 29 named characters + a roster
   fit a Chapter-1-first schedule (§2.4).
3. **Code motion, in-place clips** `[Proposal, aligned with 25 §13]`:
   CharacterBody3D velocity moves every combatant; clips sell it. Root
   motion is reserved for cinematics/phase transitions if ever (§7).
4. **Secondary motion is bone chains first**: hand-keyed primary poses +
   `SpringBoneSimulator3D` inertial follow-through where it proves cheap
   `[Verify]`; shader sway only for micro-detail; runtime cloth/physics
   bones rejected for Chapter 1 (§8).
5. **Animation is a counted bill, not a vibe**: Chapter 1 floor = **107 new
   authored clips** (§13), of which Elyra is 29. Anything added names what
   it displaces.
6. **Nothing here is proven yet.** Every gate in §14 is **NOT RUN** until a
   rigged character imports into Blazium and is captured at gameplay camera
   on device. Internal Blender success is not readiness.

## 1. Reference games / pipelines — take / adapt / reject

Benchmark rule: ≥3 references, including a failure/dissenting case
([44](44-how-to-research-game-dev.md) §4). Indirectness is named per row:
none of these is Blazium/Android-iso exactly, so all transfers are
`[Proposal]` until §14 runs.

| Reference | Evidence | Take | Adapt | Reject |
|---|---|---|---|---|
| **Hades / Hades II** (Supergiant) — iso action, closest genre neighbour | Hades: 3D models forced to match 2D portrait authority, retopologised to deform/render fast, almost all NPCs derived from **two base models** customised per character `[Sourced S24]`. Hades II: move to real-time 3D characters enabled turn animations + leaning blends and smoother transitions vs Hades' pre-rendered tank-turn `[Sourced S25]` | Base-model/base-rig derivation for NPCs (§2.4); portrait/silhouette authority judged at gameplay camera; lean/turn blending as locomotion polish | Their frame volume (≈942k character/enemy frames in Hades `[Sourced S24]`) is a pre-render artefact — Eclipsia's equivalent investment is clip quality + blend tuning, not frame count | Pre-rendered sprites (dead scope: Eclipsia is real-time 3D); per-character bespoke everything |
| **Genshin Impact** (HoYoverse) — mobile anime ARPG, secondary-motion ceiling | Extracted-asset analysis of one character reports an 87-node rig mapped to a humanoid standard and hundreds of clips `[Sourced S26, low certainty: third-party extraction, not a dev source]`; community rig breakdowns show dense hair/cloth bone groups | Humanoid-standard mapping as the sharing contract; hair/cloth as organised bone groups with dedicated controls; expression shape-key sets | Scale the *idea* down hard: Elyra's bob/cloak/scarf get §8 budgets, not strand-level rigs; expression set is §9-minimal | 87–200+ bone hero rigs and 500-clip libraries on our schedule/device floor; treating extracted numbers as targets |
| **VRM / spring-bone ecosystem** — secondary-motion standard | `VRMC_springBone`: verlet-style chain simulation with stiffness/drag/gravity per joint + sphere/capsule colliders, evaluated after animation, no physics world `[Sourced S31]`; Godot's `SpringBoneSimulator3D` is the same family (stiffness/drag/gravity, joint radius vs `SpringBoneCollision3D`) `[Sourced S23]` | Spring chains + simple colliders for scarf/hair/cloak hem; parameters stored per chain, tuned once per character class | Cloak is a 2D sheet, not 1D chains — springs drive columns, hand keys own the big silhouette (§8.2) | Full cloth simulation as the primary garment system on mobile; per-strand hair |
| **Unity Humanoid / Unreal retargeting** — shared-skeleton pipelines (dissenting scale check) | Retargeting = map bones to a shared set, measure rotation from each rest pose, scale travel by hip-height ratio, fix contacts; it only works cleanly between compatible hierarchies `[Sourced S30]`; old Unity mobile guidance: ~30 bones good quality on mobile, single skinned mesh, few materials `[Sourced S29, dated — direction only]` | One skeleton asset/contract per family; rest-pose discipline; contact fixing as a named step | Godot's importer BoneMap does the mapping at import (§2.5) instead of a runtime avatar system | Assuming retargeting rescues mismatched proportions/postures for free — it degrades fast across hierarchies `[Sourced S30]`; mocap-library dependence |

Failure case kept in view: straight Rigify DEF export measured 40 bones in
**10 separate hierarchies** with B-Bone curvature displacing vertices up to
21 mm vs the Blender pose; a single-root B-Bones-off copy re-imported within
0.4 mm `[Sourced S1]`. That measurement, not taste, is why §2/§4 exist.

## 2. Rig standards

### 2.1 The two-skeleton contract `[Proposal]`

| | Authoring rig (Blender only) | Export skeleton (ships in GLB) |
|---|---|---|
| Contents | Rigify controls, IK/FK, ORG/MCH, pole targets, constraint stacks | Deform bones only, one root, one hierarchy |
| Names | Rigify names (`DEF-…`, `.L`/`.R`) — mirror tools depend on them | Canonical Eclipsia names (§2.2), no `DEF-`, no numeric suffixes |
| B-Bones | As generated | **Off** (segments = 1) `[Sourced S1]` |
| Leaf/tip bones | n/a | **None** — Add Leaf Bones off; phantom tips break attachment/IK expectations `[Sourced S8]` |
| Scale | 1 unit = 1 m (Rigify assumption `[Sourced S11]`) | Root scale 1,1,1; no negative/mirrored scale anywhere in the chain |
| Fate | Kept in the .blend forever with the metarig | Regenerated/baked per export; never hand-edited in Godot |

Route choice (decide once per character class, record in the ticket):
**A. Exporter route** — glTF *Export Deformation Bones Only* on, animation
baked by the exporter `[Sourced S4]`; required if the mesh has shape keys or
shading breaks `[Sourced S13]`. **B. Game-skeleton copy route** — duplicate
DEF bones into one clean tree, rebind weights by name, bake Actions onto it;
the measured-safe route `[Sourced S1]`. Try A first on the Elyra spike;
if bone count/hierarchy/pose verification (§12) fails, B becomes the
standard and A is banned for characters. `[Verify]` — this decision is
explicitly **not yet made by evidence**.

### 2.2 Bone naming `[Proposal]`

Core humanoid bones use **Godot `SkeletonProfileHumanoid` names** so the
importer BoneMap auto-maps by pattern and shared AnimationLibraries attach
without per-character mapping labour. The profile has 56 bones, 17 required
`[Sourced S20]`; auto-mapping uses pattern matching and recommends common
English bone names `[Sourced S19]`.

```
Root                        ground origin, no weights, code-motion anchor
└─ Hips                     pelvis; position track lives here
   ├─ Spine ─ Chest ─ Neck ─ Head
   │            ├─ LeftShoulder ─ LeftUpperArm ─ LeftLowerArm ─ LeftHand
   │            └─ RightShoulder ─ RightUpperArm ─ RightLowerArm ─ RightHand
   ├─ LeftUpperLeg ─ LeftLowerLeg ─ LeftFoot ─ LeftToes
   └─ RightUpperLeg ─ RightLowerLeg ─ RightFoot ─ RightToes
```

- Required core (22): Root, Hips, Spine, Chest, Neck, Head, per side
  Shoulder/UpperArm/LowerArm/Hand, UpperLeg/LowerLeg/Foot/Toes.
  `UpperChest` only if a character's torso length/posture needs a third
  spine segment — adding it to one cast member breaks clip sharing with
  those without it, so it is a family-level decision, not per character.
- Optional core: twist helpers `LeftUpperArmTwist` etc. (≤4, arms first —
  forearm twist is where candy-wrapper shows in casting gestures);
  simplified fingers (§2.3); `LeftEye`/`RightEye`/`Jaw` only if §9 chooses
  bone eyes over texture/shape-key eyes.
- Secondary/accessory bones: `snake_case` with class prefix and side/index,
  e.g. `cloak_c0_r0…cloak_c3_r3`, `scarf_l_0…3`, `scarf_r_0…3`,
  `hair_lock_l_0…1`, `tasset_l`, `prop_weapon`, `socket_shard_orbit`
  (non-deforming attachment markers are bones only if they must follow the
  skeleton; otherwise wrapper-scene nodes, §6.4). ASCII only, unique,
  no `.001` accidents — a `.001` suffix in an export is a validator FAIL.
- Authoring-rig names stay Rigify's; the rename to canonical names happens
  in the export step (route B) or via BoneMap rename (route A,
  §2.5). Never rename authoring bones casually: bone-name changes break
  weights, Actions, and GLB skin together `[local tools/blender-addons]`.

### 2.3 Bone-count budgets per class `[Proposal]`

Calibration: ~30 bones = good mobile quality in dated Unity guidance
`[Sourced S29]`; mocap-mobile guidance targets <40 bones/character
`[Sourced S28]`; Genshin-class rigs (87+) are the rejected ceiling (§1).
Eclipsia spends bones where the iso camera can see them: cloak/scarf
silhouette over fingers/face. Tri budgets are 41's (Elyra 8–12k, enemy
5–10k, ≤12 skinned on screen `[Canon/41]`); bone budgets must fit inside
that scene, not just per character.

| Class | Core | Fingers | Secondary | Total target | Hard cap |
|---|---:|---:|---:|---:|---:|
| Elyra | 22 + ≤4 twist | 6 (per hand: thumb, index, finger-group) | cloak 16, scarf 8, hair ≤6, tassets ≤4 | 58–66 | **72** |
| Named cast (Nia, Maren, …) | 22 + ≤2 twist | 0–6 | garment/hair 4–10 | 30–40 | **44** |
| Crowd villager | 22 | 0 | ≤4 (apron/hat sway) | 22–26 | **30** |
| Humanoid enemy (Soldier family) | 22 | 0 | cloth/prop 1–8 | 25–34 | **40** |
| Husk Runner | bespoke 24–30 | 0 | ≤4 | 26–34 | **38** |
| Grave Mites | bespoke 10–14 | — | jaw ≤2 | 12–16 | **18** |
| Battlefield Brute | 22 scaled proportions + ≤4 | 0–2 | growth/cloth ≤6 | 28–36 | **42** |
| Boss | 22–30 | 0–6 | ≤14 | 36–50 | **56** |

Rules: exceeding a cap needs a written reason + device proof, not silent
drift. Fingers: full 15-per-hand profile fingers are **rejected** for
Chapter 1 — at iso zoom, segmented mechanical gloves posed as
thumb/index/group read as casting gestures; full fingers cost 30 bones and
weight-painting time nobody can see. Revisit only for a dialogue close-up
that §9/55 actually stages. Every bone must be weighted by *something* or
be a named socket; unweighted deform bones are deleted before export
(they still cost evaluation).

### 2.4 Shared cast rig vs bespoke `[Proposal]`

Decision rule: **share unless sharing lies.** A shared skeleton is an
economy only while silhouettes/postures stay distinct; the moment two jobs
read alike because of the rig, a new rig is cheaper than a confused player
(61 §9.3, same rule). Chapter 1 pays for these rig families (61 §9.3):

| Family | Members | Sharing rule |
|---|---|---|
| Cast humanoid | Elyra (superset), Nia, Maren, named cast, crowd | Identical core names/hierarchy/rest; Elyra adds secondary superset; crowd is the subset. Locomotion/idle/talk library shared, posture/phase offsets per character |
| Remnant humanoid | Soldier, Banner Warden, Standard Remnant, Pool Acolyte (posture variant), boss variant | One skeleton; proportion/posture/prop differences; wind-ups job-specific, base shared (61 §6) |
| Husk | Runner (+ later thorn-beast) | Bespoke posture rig; do not force onto humanoid if the gait lies |
| Small creature | Grave Mites (+ regional swarms) | Simple rig, pack thinking (§10) |
| Bruiser | Battlefield Brute | Own proportions; derive from humanoid only if black-shape test still passes (61 §7.1) |

Proportion bands are the sharing enabler: cast heights/postures stay inside
31's family bands so one clip library retargets with hip-height scaling
only. A character designed outside the band is automatically a bespoke-rig
ticket with its own clip bill — design (31) and rig (05) sign that together
*before* modelling, not after weighting.

### 2.5 Retargeting in Blazium (BoneMap) `[Sourced + Verify]`

Godot plays animation by bone path; sharing clips across skeletons requires
matching bone names **and** bone rests, which the scene importer fixes via
BoneMap + SkeletonProfile `[Sourced S19]`. Mechanics that matter:

- Advanced Import Settings → select `Skeleton3D` → Retarget → `bone_map`
  with `SkeletonProfileHumanoid`; missing/duplicate/wrong-parent mappings
  flag magenta/red `[Sourced S19]`.
- Remove Tracks options for shared AnimationLibraries: *Unimportant
  Positions* strips position tracks except root/scale-base bones (Hips in
  the humanoid profile) — disabling it can change body shape unpredictably
  because Godot 4 animations include Bone Rest in transform values
  `[Sourced S19]`. For Eclipsia: **on** for shared libraries.
- Rest Fixer: profile reference pose is T-pose facing +Z, Y-up, +Y along
  parent→child joint `[Sourced S19]`. *Overwrite Axis* unifies rests and is
  the key sharing option, but can ruin a model whose original rest matters
  `[Sourced S19]`.
- **Rest-pose conflict to resolve `[Verify]`:** 02/05 author in A-pose
  (shoulder deformation, cloak hang, Rigify fold direction), 41 §9.3 says
  "T-pose rest", and Godot docs prefer T-pose import because Bone Rest
  should sit near the midpoint of movable range for deterministic blending
  `[Sourced S3]`. These are reconcilable — model/bind in A-pose, let Rest
  Fixer (Fix Silhouette for A-pose rigs) normalise rests at import — but
  nobody has proven that chain in Blazium 0.9.149. **Open decision OD-1
  (§15):** spike both, capture blend behaviour at arm extremes, then lock
  one convention in 02/05/41 together. Until then, no cast-wide production.
- Retargeting fixes names/rests/hip-height travel; it does **not** fix
  hands-through-body on wider characters, shoulder drop from rest mismatch,
  or foot skate from unscaled stride `[Sourced S30]`. Contact pass (§5.3)
  is mandatory per character even with a perfect BoneMap.
- Non-humanoid families (Husk/Mites/creatures) get a custom
  SkeletonProfile exported from the skeleton if they ever share clips
  across variants `[Sourced S19]`; Chapter 1 default is per-family
  libraries, no cross-family retargeting.

## 3. Skinning / weights craft

### 3.1 Hard numbers

| Item | Number | Source / note |
|---|---|---|
| Bone influences per vertex | **Max 4**, weights sum to 1.0 | glTF/game standard; exporter warns values other than 4 or 8 may display incorrectly `[Sourced S4][S5]` |
| Influence histogram target `[Proposal]` | ≥85% of verts ≤2 influences; 3–4 only at shoulders/hips/cloak roots | Skinning cost scales with bones × verts × influences `[Sourced S28]`; validator reports the histogram, maker justifies the tail |
| Weight cleanup order | Clean (limit 0.01) → Limit Total 4 → Normalize All (Lock Active **off**) | Order matters; locked groups keep values during normalize `[Sourced S1][S6]` |
| Joint loops in mesh | ≥3 elbow/knee, 4 shoulder, 2+1 ankle, 2/knuckle | Prerequisite from 02 `[Sourced S7]`; rigging cannot fix missing loops — send it back to 02 |
| Authoring frame rate | 30 fps in Blender; Godot import FPS matches | Project decision; higher bake FPS buys little through interpolation and costs size `[Sourced S8][S21]` |
| Stride-speed match | `speed (m/s) = stride length (m/cycle) × cycles/s` | Compute per walk/run clip; code speed or playback scale derives from it, or feet slide |

### 3.2 Binding

1. Preconditions from 02 — do not rig a failing mesh: origin at feet,
   facing **-Y** in Blender (→ +Z front in Godot), height in metres locked,
   A-pose with slight elbow/knee bend (tells Rigify fold direction
   `[Sourced S1]`), transforms applied, Merge by Distance done, normals
   out. Duplicate vertices and wrong scale are leading causes of
   automatic-weight failure ("Bone Heat Weighting: failed to find
   solution") and silently unweighted islands `[Sourced S1]`.
2. Separate objects: body/outfit, hair, cloak, scarf, halo, ear units.
   Shards excluded from the character file/export entirely `[Canon]`.
3. Metarig choice: **Basic Human** (no face/fingers) is the Chapter 1
   default `[Proposal]` — §2.3 finger simplification is added as extra
   chains. Human metarig only if a staged close-up proves the need;
   switching later means re-weighting hands, so record the choice.
4. Fit order: spine up the centre slightly toward the back (last spine =
   head, two before = neck); legs at real joint positions, knee slightly
   forward, heel bones at ground-contact height; arms inside the mesh
   where joints bend, not at the silhouette edge; delete bones the
   character doesn't have `[Sourced S1]`.
5. Extra chains go **on the metarig** (cloak columns, scarf tails, hair
   locks, tassets) so they regenerate with the rig — pick this one method
   and stay with it. Cloak roots parent to chest/spine at shoulder-blade
   height, **never to arm bones**, or the cloak rises on every attack
   `[Sourced S10]`. Keep the metarig forever; regeneration overwrites the
   rig and needs metarig + rig visible; back up the .blend before
   regenerating after weighting `[Sourced S11]`.
6. Generate, then bind body first (Ctrl+P → With Automatic Weights;
   bone-heat is a ~80% first guess, not an answer `[Sourced S6]`), then
   outfit, hair, cloak, scarf. Floating/overlapping pieces (armour plates,
   halo, ear units) often fail heat weighting: transfer weights from the
   bound body (Data Transfer, Nearest Face Interpolated) or assign rigid
   pieces manually `[Sourced S6]`. Halo/ear units/eyes: 100% Head bone —
   a vertex group survives GLB export where Child-Of constraints don't
   `[Sourced S1]`.

### 3.3 Weight painting rules

Pose before you paint; clear pose (Alt+R/G/S) between tests. Find
unweighted vertices with the Zero Weights overlay (All) — unweighted verts
silently stay in rest position, the classic floating-eyebrow bug
`[Sourced S1]`. Auto Normalize on. By area:

- **Shoulders/hips:** smooth gradients, no hard 0→1 steps (candy-wrapper
  twist); check arm overhead and leg in full stride. Twist helpers (§2.2)
  take the rotational gradient so the deltoid/thigh doesn't collapse.
- **Elbows/knees:** weight centred on the joint loops from 02; the crease
  loop belongs mostly to the child bone, the loop above mostly to parent.
- **Chin/collar, inner thighs, armpits:** remove cross-bleed (chin→chest,
  left thigh→right leg) `[Sourced S12]`. Cross-bleed is invisible in rest
  pose and grotesque in motion — hunt it in extremes, not in T/A-pose.
- **Armour plates / glove / boot segments:** near-rigid (one bone
  dominant) so plates don't bend like rubber; blend only at segment gaps.
  Mechanical segmentation is a weight pattern as much as a modelling one.
- **Cloak:** top row ~100% chest/spine root, gradient down each column;
  **zero** arm influence; lining mesh gets copied weights from the outer
  cloak or it separates in motion. Tattered hem row weights mostly to the
  last bone row — hem is the sway showcase.
- **Scarf/hair:** gradient along each chain, root locked to neck/head.
  Hair cap 100% Head; only lock tips blend into hair chains.
- **Skirt/tassets:** panel-rigid to its tasset bone or pelvis/thigh blend;
  never let a panel split 50/50 between thighs or it webs in stride.

Cleanup sequence on **every** mesh, in order `[Sourced S6]`: Weights →
Clean (All Groups, limit 0.01, Keep Single) → Limit Total (All Groups, 4)
→ Normalize All (Lock Active off). Skipping it means the exporter truncates
influences its own way and the skin deforms differently in Godot than in
Blender `[Sourced S1]`.

### 3.4 Deformation stress test (rig gate)

Extreme poses, screenshot each, fix weights not poses: overhead reach,
deep crouch, spine twist both ways, dash lean, attack wind-up per form,
head turn ±60° (scarf/hair clearance), leg split stride, kneel. Pass =
no candy-wrapper collapse, no cross-bleed, no plate bending, cloak/scarf
clear of arms/ground, halo/ear units rigid, volume loss at joints reads
as stylisation not injury. Judged at gameplay camera in Blazium, not only
Blender close-up — iso distance hides face detail and exaggerates
silhouette problems (02). Corrective shape keys are **deferred**
`[Proposal]`: they export as blendshapes and cost per-vertex data; only
add one when a named pose fails the stress test and weights cannot fix it,
and record it in the manifest (41).

## 4. Authoring workflow: Blender → GLB → Blazium

### 4.1 Clip authoring craft

Pose-to-pose at 30 fps: key extremes first, check silhouette at gameplay
camera, then in-betweens/curves. Anticipation before strikes, fast strike,
held follow-through, overshoot/settle on secondary parts `[Sourced S14]`.
Player attacks: short startup, weight in recovery — frame data itself is
25's (author in ms, contact frame, cancel windows); this file's job is
that the clip's poses land on 25's timestamps. Per-clip rules:

- Key all deform-relevant controls on frame 1, or rely on exporter
  *Reset pose bones between actions* (on) so unkeyed bones don't leak
  poses between clips `[Sourced S4]`.
- Hips bob/sway only; Root stays at origin in in-place clips (§7). No
  forward drift fighting code movement.
- Secondary motion keyed last, lagging 2–4 frames behind direction
  changes, overshooting slightly on stops (before spring pass, §8).
- Feet: flat contact, no skating — foot-plant frames checked against
  stride speed (§3.1); toe roll on push-off if boot topology allows.
- Loop seam: first/last pose identical, no doubled contact pose; verify
  over 10 s playback `[Sourced S14]`.
- Combo chaining: end pose of hit *n* ≈ start pose of hit *n+1* per form;
  form-switch clips start/end in a neutral combat stance all three forms
  share, so switching never pops.
- Enemy wind-ups are authored **stretchable**: a held anticipation pose
  with clean in/out so tuning telegraph duration (≥0.45 s floor `[Canon]`,
  25 §9) is a timescale/hold edit, not a re-author (61 §9.1).

### 4.2 Actions, naming, export

- One Action per clip, named `snake_case` with `_loop` suffix on loops:
  Godot sets the loop flag for names containing the `loop`/`cycle` token
  `[Sourced S13][S16]`; verify after import, set Loop Mode manually if
  missed. Fake-user on every Action so Blender doesn't purge them.
- Export mode: Animation → **Actions** (each Action = one Godot
  animation), *Export all Armature Actions* on, *Reset pose bones* on,
  *Optimize Animation Size* on `[Sourced S16]`. NLA-strip route is the
  alternative `[Sourced S8]` — pick one, test with two clips, commit.
  Missing animations in Godot almost always means actions weren't
  stashed/exported as the chosen mode expects `[Sourced S8]`.
- Headless discipline (tools/blender.md): enable Rigify explicitly in
  script, `--python-exit-code 1` mandatory, assert exit 0 **and** an `OK`
  line **and** fresh output file. Metarig *fitting* remains judgement
  work (Xvfb GUI); generation/binding/cleanup/export are scriptable once
  the metarig exists `[local tools/blender-addons]`. Anything repeatable
  discovered in GUI becomes a script afterwards.

Export settings (rig/animation side; mesh side in 02 §10):

| Setting | Value | Why |
|---|---|---|
| Format | glTF Binary (.glb) | One file; Godot-recommended `[Sourced S13]` |
| Selected Objects | On (meshes + armature only) | Keeps metarig/REF/HIGH out `[Sourced S8]` |
| +Y Up | On | Godot/glTF Y-up `[Sourced S13]` |
| Apply Modifiers | On | Mirror/Solidify/Triangulate baked; Armature must remain as skin — verify |
| Use Rest Position Armature | On | Rest pose = bind pose `[Sourced S4]` |
| Export Deformation Bones Only | On | Drops controls/MCH/ORG; required with shape keys `[Sourced S4][S13]` |
| Add Leaf Bones | Off | No phantom tip bones `[Sourced S8]` |
| Bone Influences | 4 | Matches weight cleanup `[Sourced S4]` |
| Compression (Draco) | **Off** | Godot refuses Draco/meshopt/quantization `[Canon/41]` |
| Animation Mode / all Actions / Reset Pose / Optimize Size | Actions / On / On / On | `[Sourced S16][S4]` |
| Sampling | Force sampling on | Constraints/IK baked to keyframes; drivers/constraints don't export as-is `[Sourced S17]` |

Post-export optimisation, if any: **only** `gltfpack -noq -kn -km`
`[Canon/41]`. Never join/flatten rigged characters — joining destroys
skeleton structure, animation targets, and named sockets (41 §7.2). Any
optimiser output that has not re-imported and re-played its clips is
NOT RUN, however small it is.

### 4.3 Import + wrapper scene

1. GLB into project; Godot builds `Skeleton3D`, skinned `MeshInstance3D`s,
   `AnimationPlayer` with every clip `[Sourced S8][S16]`. Import dock:
   animation on, FPS 30, *Remove Immutable Tracks* on (strips tracks that
   only hold default values, reducing size/memory `[Sourced S21]`),
   *Trimming* **off** for combat clips (it can eat authored anticipation
   holds at clip heads — 25's startup data must survive import verbatim)
   `[Proposal]`, root Node3D, scale 1 unit = 1 m, facing +Z front (use
   `use_model_front`/`Vector3.MODEL_*` in code, don't rotate the mesh
   `[Sourced S13]`).
2. BoneMap/retarget settings per §2.5 where the family shares libraries;
   `.import` sidecar committed (41) — import settings are code.
3. Wrapper scene (41 §7.4): `CharacterBody3D` (code movement, capsule —
   never imported from Blender) → character instance → `AnimationTree`
   (§6) → sockets/attachments. Material overrides (halo glow, eye
   emissive) live on the wrapper so re-import never wipes them.
4. Shards: separate pooled scene (70/15 own presentation); parented to a
   `BoneAttachment3D` only if a form must follow a hand/chest bone,
   default free orbit around the character root. Never skinned `[Canon]`.
5. Validation (§12) before anyone calls it done: bone list, clip list,
   loop flags, pose match at extremes, gameplay-camera capture.

## 5. Animation sets, counted per class

Lengths at 30 fps authoring; combat timings are re-expressed in ms by 25's
data — frame counts here are authoring guidance, not frame data.

### 5.1 Elyra (hero set)

| Clip | Loop | Length | Notes |
|---|---|---|---|
| `idle_loop` | Yes | 60–90 f | Breathing, weight shift, scarf/cloak micro-sway; shard orbit is 70-side |
| `idle_combat_loop` | Yes | 45–60 f | Raised guard stance all forms return to; switch clips bridge through it |
| `walk_loop` / `run_loop` | Yes | 24–32 / 18–24 f | Contact→down→passing→up `[Sourced S15]`; run = lean + airborne moment, not fast walk `[Sourced S14]`; record stride speed |
| `dash` | No | 12–18 f | Crouch 2–3 f → burst lean → brake; forward-authored, code rotates/moves; cloak/hair lag hard |
| `hurt` / `death` / `revive` | No | 12–18 / 45–75 / 30–45 f | One strong recoil pose beats three soft ones `[Sourced S14]`; death dissolve/fade hides ground clipping (15); revive = sanctuary return |
| `interact`, `talk_idle_loop`, `sanctuary_pray_loop`, `cast_channel_loop` | Mix | 20–45 f | Village/dialogue/sanctuary verbs; talk idle is posture, not lip-sync (§9) |
| Form basics | No | per 25 | Dual Blades 4 hits, Sword 3, Scythe 3 `[Canon forms; counts Proposal/25]` — gesture + body arc; shard assembly syncs to contact marker (70) |
| `form_switch` ×3 | No | 6–9 f each | One per destination form; burst-apart/reassemble is shard-side, body sells the pivot |
| Skills / ultimates | No | per 25 | 3 skills + 1 ultimate per form `[Canon]`; Chapter 1 floor vs reserve split in §13 |

Turn/strafe: iso ARPG rotates the whole character; add strafe/backpedal
clips **only** if combat locks facing (aim mode) — open decision OD-4.
Lean-into-turn blending (Hades II lesson, §1) is a BlendSpace/additive
polish item, not new clips, and only after locomotion passes §14.

### 5.2 Named cast / companion / crowd

- **Nia (companion, 47 owns behaviour):** `idle_loop`, `walk_loop`,
  `run_loop` (catch-up uses run + playback scale), `talk_loop`,
  `react_point`, `react_flinch`, `crouch_hide_loop`, `sit_loop`,
  `hurt` = **9**. She is present/readable/helpful, not a combatant in
  Chapter 1 ambient play (47) — no attack set; adding one is a combat
  decision (07), not an animation shortcut.
- **Maren (healer):** `idle_loop`, `walk_loop`, `talk_loop`,
  `heal_channel_loop`, `heal_release`, `kneel_tend_loop`, `hurt` = **7**.
  Corrupted arm/hand is identity/canon territory — rig consequence only:
  that arm's clips favour guarded, economical motion; writers/31 own the
  read, 05 owns that it deforms cleanly.
- **Crowd shared library (authored once, retargeted):** `idle_loop` ×3
  variants (phase-offset so a plaza never breathes in unison),
  `walk_loop`, `carry_walk_loop`, `talk_gesture` ×2, `work_sweep_loop`,
  `work_hammer_loop`, `work_stir_loop`, `sit_loop` = **11**. Per-villager
  variation = variant choice + phase + playback-rate jitter, never
  per-villager clips.
- **Named cast beyond Chapter 1** inherit cast-humanoid library + 2–4
  signature clips each (verb pose, talk variant, hurt/death if combat
  touches them). Budget that in the chapter bill, not as surprise debt.

### 5.3 Enemies (minimum set, 61 §9.1)

No type ships below: idle, move, aggro/alert, per-attack wind-up→strike→
recovery (authored as one clip with marked phases or split clips —
split preferred `[Proposal]`: wind-up hold-stretch and recovery cancel
rules differ), hit/stagger, death. Direction-aware hurt (front/back
variants) only where the rig/posture makes direction readable; otherwise
one strong hurt + code knockback direction. Death = collapse + corruption
dissipate (15), never gore-dependent. Boss/mini-boss additions (phase
transition at 66/33 `[Canon]`, roar, special) belong to 18's kit, authored
here. Contact pass per type: feet planted at move speed, wind-up
silhouette readable black-filled at iso zoom beside Elyra (61 §7.1),
telegraph pose = ground-marker shape's promise (25/15 own the marker).

## 6. AnimationTree design in Blazium

Facts: `AnimationTree` contains no animations; it blends clips from a
linked `AnimationPlayer` `[Sourced S3]`. Root types: BlendTree (graph of
blend nodes), StateMachine (states + transitions), BlendSpace1D/2D
(continuous blending) `[Sourced S3]`. Blend2/Blend3 support per-track
**filters** for layering; OneShot executes a sub-animation once and returns,
with fade in/out and filters `[Sourced S3]`. StateMachine transitions are
Immediate / Sync (seek to old playback position) / At End, with Xfade time,
auto-advance conditions, and `travel()` pathfinding (teleports if no path)
`[Sourced S3]`. Deterministic blending needs initial values: missing bone
tracks blend from Bone Rest, missing property tracks from `RESET`
`[Sourced S3]` — another reason rests (§2.5) are a production contract.

### 6.1 Elyra tree `[Proposal]`

```
AnimationTree (root: BlendTree)
├─ StateMachine "Base"
│   ├─ Locomotion (BlendSpace1D: idle 0 ─ walk ─ run, by speed)
│   ├─ Dash            (Immediate in, At End → Locomotion)
│   ├─ Attack          (per-form sub-state-machines, code-driven cancels)
│   ├─ Skill / Ultimate
│   ├─ Hurt            (Immediate, interrupts Attack/Skill per 25 rules)
│   └─ Death → Revive  (At End chain, code-gated)
├─ OneShot "Interact"   (filtered: upper body; legs keep locomotion)
└─ Blend2 "AimLean"     (additive-style lean/look offset, filtered spine/head)
```

Rules:
- **State machine owns discrete modes; blend spaces own continuous
  variation; filters own independent regions.** Don't encode speed as
  states or attacks as blend positions.
- Combat transitions: Xfade 0.05–0.12 s `[Proposal/25 §13]`; locomotion
  crossfades longer. Attack states never use At End where a cancel must
  interrupt — cancels are code-driven from 25's data timers, the tree
  follows. `travel()` is for locomotion/dialogue states, not for combat
  interrupts that must land next frame.
- Sync transitions for walk↔run phase matching inside BlendSpace1D
  (points phase-aligned at authoring: same contact foot at same phase).
- OneShot only where upper/lower split is proven needed (interact while
  moving, talk gesture). Every filtered layer is a debugging surface:
  a track filtered out of the base but present in the layer (or vice
  versa) blends from rest and can snap — filter sets are reviewed like
  code, listed in the wrapper scene notes.
- **Events:** contact/VFX/audio trigger from combat state machine at
  data-defined times (25), never solely from animation method tracks
  (they break under blending/timescale). Animation tracks may carry
  secondary flavour only: footsteps, cloth settle, blink.
- Playback speed is a tuning knob with a leash: locomotion scale from
  stride math (§3.1), combat scale only inside 25's ms tolerances.
  Timescale/hitstop is global presentation (25), not per-clip fudging.

### 6.2 Enemy / NPC trees `[Proposal]`

- Enemy: flat StateMachine (Idle, Move, Aggro, Windup, Strike, Recover,
  Hurt, Death) mirroring AI states (17 owns behaviour; tree mirrors, never
  decides). Windup state playback rate = telegraph duration control;
  commit point is a data time, pose locks visibly before Strike (25 §2).
  One tree resource shared per type; per-instance parameters only —
  AnimationTree node resources are shared between instances, so setting
  values on nodes directly affects every instance `[Sourced S3]`; use
  `parameters/…` paths from code.
- NPC/crowd: BlendSpace1D locomotion + OneShot gesture/work states;
  phase offsets via seek on spawn. No per-villager trees.
- Dialogue: talk state + LookAt head offset (§9) driven by staging (55);
  tree exposes the state, staging owns who looks at whom.

### 6.3 What the tree must never do

Decide gameplay (hit active, i-frames, tokens), store tuning constants
that belong in 25/07 data, hide a missing clip behind a blend (a state
with no clip is a FAIL, not a crossfade), or grow a second shadow state
machine in code that disagrees with the tree. One source of truth per
question: data for timing, tree for pose selection, code for displacement.

## 7. Root motion vs code motion — decision

`[Proposal, aligned with 25 §13]` **Code motion everywhere in gameplay.**
In-place clips + GDScript velocity; dash distance, knockback, combo
step-in are tunable numbers, not baked curves. Godot can extract root
motion (`get_root_motion_position()` etc. fed to `move_and_slide`)
`[Sourced S3]`, and it buys exact foot-floor matching — at the cost of
making every displacement an animation edit, fighting soft auto-aim
step-in, and complicating cancel/buffer responsiveness (200 ms buffer
`[Canon]`). At iso zoom with a contact shadow, stride-matched code motion
reads correctly; root motion's precision is invisible and its rigidity is
not.

| Case | Motion owner |
|---|---|
| Locomotion, dash, combo step-in, knockback (Elyra/enemies) | Code velocity; clip in place, stride-matched |
| Enemy lunge/charge (Runner) | Code along locked line; clip sells coil/release; crash interaction is physics, not clip |
| Hurt/death | Code knockback/dissolve; clip recoil/collapse in place |
| Boss phase transition, cinematic beats (55) | Root motion *allowed* if staging needs exact placement — named exception per beat, reviewed |
| Dialogue/interact alignment | Code steering to slot; clip gesture only |

Hips translation inside clips is still authored (bob, sway, crouch depth,
lunge lean) — only net travel is removed. If a future move genuinely
needs authored travel (grab, vault), it enters as a named exception with
its own gate, not a quiet root-motion clip in the library.

## 8. Secondary motion: cloak / scarf / hair / halo

### 8.1 Technique decision matrix `[Proposal]`

| Technique | Cost | Determinism | Reads at iso? | Verdict |
|---|---|---|---|---|
| Hand-keyed bone chains | Zero runtime; authoring per clip | Full; loops clean | Yes — big silhouette owned by animator | **Default primary** for cloak/scarf in every clip |
| Spring bones (`SpringBoneSimulator3D`) | Per-joint CPU, no physics world; colliders cheap spheres/capsules `[Sourced S23][S31]` | Reactive; varies with motion, needs tuning | Yes for lag/overshoot/settle | **Layer on top** `[Verify cost in Blazium]` for scarf tails, hair locks, cloak hem columns |
| Shader vertex sway | GPU vertex, near-free | Procedural, phase-based | Micro only; breaks silhouette logic if large | Idle micro-sway on hems/foliage-like trims only; never the cloak's main motion (24 owns shader look) |
| Blender cloth sim baked to bones | Per-clip authoring + bake; 3–6 bones per flow direction is the garment norm `[Sourced S9]` | Baked = deterministic | Yes | Only if hand-keyed cloak fails review on a hero clip; loops made seamless manually |
| Runtime cloth / PhysicalBone ragdoll | Physics bodies, solver, tuning, mobile risk | Non-deterministic | Untamable at our scale | **Rejected Chapter 1**; death is authored + dissolve, not ragdoll |

Spring facts to design inside: `SpringBoneSimulator3D` is a
`SkeletonModifier3D` — modification runs **after** AnimationMixer playback
`[Sourced S22]`, so springs react to the animated pose and clips keep
their say. Per-joint stiffness (recovery to initial pose; 0 = never
returns), drag, gravity, radius vs `SpringBoneCollision3D` children;
values can follow damping curves along the chain `[Sourced S23]`.
Scaled skeleton/simulator misbehaves — parent Skeleton3D and bones stay
unscaled `[Sourced S23]`, which §2 already mandates. Whether the class
exists with this exact API in **Blazium 0.9.149** is `[Verify]` (docs
found are Godot 4.4 / Blazium 0.6-line) — spike before designing around it.

### 8.2 Per-element recipe `[Proposal]`

- **Cloak (16 bones, 4×4 grid):** hand keys own streaming/whip/snap
  silhouettes per clip (dash streams, attack whips opposite the strike,
  hurt snaps forward). Springs, if proven, drive only the bottom two rows
  with high drag so the hem settles instead of repeating identically;
  column roots stay keyed. Colliders: capsule pair for thighs/boots so
  hem doesn't clip legs in stride. Purple lining follows by copied
  weights (§3.3), never its own simulation.
- **Scarf tails (2×4):** cheapest "alive" signal in idle. Light hand keys
  (direction changes, attack flourish) + spring follow-through; keep
  tails clear of arm swing and of shard-orbit space (70). Stiffness
  gradient: stiff at wrap, loose at tip (damping curve).
- **Hair bob (≤6):** side-lock/back-mass chains, dash/attack follow-
  through only; idle motion ≤1–2° or none. Locks never clip scarf wrap
  in head turns (stress test §3.4). Fringe is rigid Head weight — a
  springy fringe over red eyes reads as a bug at iso zoom.
- **Halo / ear units:** rigid Head attachments, zero secondary bones.
  Optional wrapper-script bob/tilt for halo life — **not** baked into
  body clips, or it fights head animation; amplitude tiny, disabled in
  dialogue close-ups if staging asks. Ear-unit gems: emissive material
  (24/15), not motion.
- **Tassets/skirt:** panel bones hand-keyed with stride; springs only if
  panels read dead in run capture. **Enemy cloth** (Warden/Standard
  banner): 2–4 bone chain, hand-keyed flare on telegraph/buff pulse —
  the flare is a gameplay cue (61), so it must be deterministic, never
  spring-random.

Tuning order: hand keys pass review with springs **off** first; springs
then add life within caps (max deviation angle per chain recorded in the
ticket). A clip that only works with springs on is unfinished — Low tier
and animation-LOD (§10) will turn them off.

## 8A. Jiggle physics (2026-12-27 research)

Jiggle = tasteful secondary motion only. **No body jiggle** (chest/
hip/thigh) — rejected outright for Elyra/cast. §8 technique matrix
governs; this section adds tuning, world props and stability law.

### 8A.1 Availability `[Sourced/Verify]`

`SpringBoneSimulator3D` added Godot 4.4 (VRM spring-bone family):
`SkeletonModifier3D`, per-joint stiffness/drag/gravity, dedicated
`SpringBoneCollision3D` colliders independent of PhysicsServer, no
Y-branched chains, scaled skeletons misbehave. Defaults stiffness
1.0 / drag 0.4 / gravity 0 / radius 0.02. Blazium 0.9 is Godot
4.8-based, but verify `ClassDB.class_exists("SpringBoneSimulator3D")`
in the actual 0.9.149 build before rigging around it (OD-3).

### 8A.2 Starting tuning `[Proposal, VRM ranges Sourced]`

VRM-style ranges: bangs stiffness 2.0–3.0/drag 0.6–0.8, side hair
1.0–2.0/0.5–0.7, ribbons/small props 1.5–2.5/0.5–0.7, gravity
0–0.3. Elyra starts: hair 1.6/0.65/g0.10; scarf 1.0/0.55/g0.20;
heavy tattered cloak 0.8/0.60/g0.25, radius 0.03–0.05 m, capsule
colliders head/torso/upper-leg. Chains: cloak 3 columns×4 (never one
branched chain), scarf 2×3, hair 4–6 groups×2–3 (§8.2 counts stand).
Tip-deflection caps at iso zoom: hair ~15°, cloak ~25°, scarf ~30°.
Jitter fix order: raise drag first, then lower stiffness, then check
colliders. Halo/ear units rigid; shards procedural critically-damped
follow, never jiggle (70: weapons read precise, not rubbery).

### 8A.3 World jiggle: shader, not skeletons `[Proposal]`

Trees/banners/grass use vertex-shader wind (24 owns shader look, 45
owns vegetation): anchor trunk/banner-top, displace by height/UV,
phase from world position so neighbours desync and gusts travel.
Amplitudes: crown 0.02–0.05 m, banner hem 0.05–0.12 m, grass
0.01–0.03 m; base 0.8–1.6 rad/s + weaker second sine; MultiMesh via
instance phase/vertex colour. Hanging signs/lanterns: one pendulum
rotation or 2-bone chain. Soft props (sacks/mushrooms): squash on
hit/landing only, never continuous jiggle. Full cloth/PhysicalBone
simulation and redundant jiggle addons rejected (§8.1).

### 8A.4 Stability, LOD, budget `[Proposal]`

Variable timesteps change spring behaviour `[Sourced]` — test the
same run/turn/dash/teleport at 30/60/120 FPS; clamp custom verlet
delta ≤1/30 s, fixed 60 Hz steps, max 3 substeps, `reset()` after
teleports/cutscene snaps, centre bone set so world translation
doesn't drag cloth. LOD via modifier `active`/`influence`
`[Sourced]`: Elyra always on; NPC full <18 m, reduced 18–30 m, off
>30 m; shader wind fades >40 m, silhouettes kept. Budget: Elyra
≤12 chains/40 joints, NPC ≤6 chains, ≤300 active spring joints and
≤4 colliders/character on screen — profile, don't assume negligible.
Squash-stretch: volume-preserving `[Sourced]`; Elyra 3–6% landing/
dash 80–150 ms, soft enemies/props 8–12%; never scale skeleton root.

Anti-patterns: low drag + high stiffness, identical phase on every
chain, no colliders, keyed bones fighting the solver, gravity so
high cloth never recovers, teleport without reset, bone-simulated
distant foliage, amplitude judged in close-up instead of iso zoom.

### 8A.5 Gates — all NOT RUN

| Gate | Proof |
|---|---|
| JG1 | SpringBone class/API/cost verified in Blazium 0.9.149 (with R6/OD-3) |
| JG2 | 30/60/120 FPS identical-motion capture: no jitter/explosion, caps held |
| JG3 | Teleport/dash/cutscene reset: no cloth snap-through or lingering drag |
| JG4 | LOD distances + joint budget profiled on device; clips pass springs-off (§8.2) |

## 9. Facial / expression — minimal by design

Iso gameplay camera cannot read micro-expression; dialogue staging (55)
decides how close the camera ever gets. Chapter 1 set `[Proposal]`:

- **Shape keys (Elyra/Nia/Maren only):** `blink`, `brow_raise`,
  `brow_furrow`, `mouth_open`, `mouth_smile`, `mouth_frown`, `eyes_closed`
  = 7. Blink also drives idle life (randomised 2–6 s, suppressed in
  combat states). Shape keys require deform-bones-only export (§2.1) and
  add per-vertex cost — heads only, never full-body keys.
- **Eyes:** red-eye read is material/emissive + geometry silhouette;
  gaze via head LookAt offset in dialogue (SkeletonModifier family
  `[Sourced S22]`), not eye bones, unless staging proves a close-up.
  Crowd/enemies: painted eyes, no keys, no blink (distance hides it;
  Mites jaw is the exception — it's a telegraph).
- **No lip-sync** `[Canon: text dialogue]`; talk clips are head/body
  posture + mouth_open flutter at most. Expression changes are staging
  beats (55) keyed to dialogue lines, authored as pose/shape-key holds,
  not a facial rig performance.
- Cast consistency: same 7-key set and naming for every named character
  who gets keys, so staging data is portable; a character needing an
  eighth key is a family decision.

## 10. Animation LOD + update rates

Scene law: ≤12 skinned on screen at 60 FPS design `[Canon/41]`; plaza
peak wants 14–20 bodies incl. Elyra+Nia (47) — the difference is exactly
what animation LOD must absorb, or the plaza design changes. Techniques
from practice: distant characters update every 2nd/4th/8th frame, bone
LOD strips fingers/face/secondary first, significance = distance + screen
size + gameplay role `[Sourced S27]`; skinning cost scales with bones ×
verts × influences `[Sourced S28]`.

### 10.1 Tiers `[Proposal]`

| Tier | Who | Update | Secondary | Mesh |
|---|---|---|---|---|
| A — hero/combat | Elyra, Nia, enemies in combat (≤6 `[Canon]`), boss | Every frame | Springs on | LOD0 |
| B — near | Named NPCs in dialogue/interact range, enemies alerted | Every frame (30 Hz anim eval acceptable `[Verify]`) | Springs on, reduced chains | LOD0 |
| C — mid | Crowd in view, idle enemies | 15 Hz, staggered by instance hash | Springs off; hand-keyed sway remains | LOD0/LOD1 |
| D — far/off-focus | Crowd at plaza edge, habitat idle | 7.5 Hz or frozen pose + phase jump on re-entry | Off | LOD1/LOD2, visibility range |

Rules: tier by **screen height + role**, not metres alone (iso camera
distance is near-constant; zoom states matter). Stagger C/D updates across
frames — twelve characters updating on the same frame is a spike, not a
saving. Telegraphing enemies are always Tier A regardless of distance:
fairness never LODs (25). Tier transitions must not pop pose: update-rate
changes keep phase, spring on/off blends influence over ~0.2 s
(`SkeletonModifier3D.influence` exists for this `[Sourced S22]`).
Implementation route `[Verify]`: AnimationTree/Player callback modes and
manual advance in Blazium 0.9.149, measured — do not assume an
"animator culling mode" exists because Unity has one.

### 10.2 Bone/mesh LOD honesty

True bone LOD (same mesh, fewer evaluated bones) is not a switch we have
proven in Blazium; mesh LODs on skinned characters need proof before use
(auto-LOD can break skinned meshes, 41 §6.1) `[Verify]`. Chapter 1
strategy is therefore: **right-size rigs per class from the start**
(§2.3 — crowd rigs are already the LOD), update-rate tiers above, and
hand LOD1 ≈50% / LOD2 ≈25% meshes via visibility ranges only after LOD0
is final (02/41). Mites are the pack-cost test: 6 bodies + telegraphs at
60 FPS on the low-end floor device (61 §9.2) — NOT RUN until measured.

## 11. Compression / import settings (animation data)

- **Author lean:** 30 fps keys, extremes + sparse in-betweens; dense
  per-frame keys only where baked (spring/cloth conversions). Curve
  simplification tolerance is an authoring choice with a visual gate —
  simplified attack clips must still hit 25's contact timestamps.
- **Exporter:** Optimize Animation Size on `[Sourced S16]`; sampling
  forced so IK/constraints bake `[Sourced S17]`.
- **Importer:** Remove Immutable Tracks on `[Sourced S21]`; FPS 30;
  Trimming off for combat (§4.3); loop flags verified per clip.
- **Runtime/library:** shared AnimationLibraries per family (§2.5) loaded
  once, not duplicated per character GLB `[Proposal]` — clip data in
  every villager file is memory and patch-size waste. Whether Blazium
  exposes per-Animation compression (half-float track packing is claimed
  for Godot 4 in secondary sources `[Sourced S32, low certainty]`) is
  `[Verify]`; do not design budgets around it.
- **Size accounting `[Proposal]`:** report per character: clip count,
  total seconds, GLB bytes, imported library bytes. Rough uncompressed
  scale: 30 fps × bones × (pos+rot) floats adds up fast — a 60-bone,
  2 s clip is ~10k floats before compression `[Inference from S28
  arithmetic]`; the bill in §13 is also a memory bill. Banned
  compression extensions (Draco/meshopt/quantization/KTX2-unproven) stay
  banned `[Canon/41]` — animation size is solved by authoring and track
  removal, not by an optimiser Godot refuses.

## 12. Validation: Blender → GLB → Blazium

Three layers, cheapest first (41 §8 owns the general validator; these are
the rig/animation checks it must include). Each check prints numbers;
"looked fine" is not a check.

**Layer A — Blender source audit (headless bpy):** bone count vs class cap
(§2.3); canonical names present, no `.001`, no DEF/control bones in export
set; single root; rest pose convention recorded; every mesh: influences
≤4, histogram reported (§3.1), weights sum 1.0 ±ε, zero unweighted verts,
cloak arm-influence = 0; Action list = clip bill for the character, loop
suffixes correct, fake-users set; transforms applied, scale 1.

**Layer B — GLB file audit (no engine):** extensions audit (no
Draco/meshopt/quantization — FAIL if present `[Canon/41]`); skin joint
count = export bone count; animation count/names/durations match Layer A;
no leaf bones; file bytes recorded. `gltfpack -noq -kn -km` only, and
only with before/after audit + re-import (41 §7.2). Never join rigged
characters.

**Layer C — Blazium import + scene walk (headless):** scene loads, root
scale 1, Skeleton3D bone names = canonical list, AnimationPlayer clip
list + loop flags + lengths > 0, BoneMap mappings complete (no magenta
`[Sourced S19]`), wrapper sockets resolve, `.import` sidecar matches
class preset. Then the judged gate automation cannot do: gameplay-camera
capture set (idle/walk/run/dash/attack extremes/hurt, front/side/back/
iso, day/night) reviewed by someone who did not make it. Internal
real-Blazium-renderer capture is mandatory for visual work; sent to
Neonyne only on ask `[Canon master ruling]`.

Pose-match spot check: dash + one attack extreme captured in Blender and
Blazium side by side; vertex/pose deviation beyond a few mm means the
export route (§2.1) is wrong, not that the animator should compensate.

## 13. Chapter 1 animation bill `[Proposal]`

Counted floor — new authored clips, shared-library reuse already deducted.
Enemy names/jobs are 61's working proposal; if roster changes, recount,
don't hand-wave.

| Owner | Clips | Count |
|---|---|---:|
| Elyra locomotion/verbs | idle, idle_combat, walk, run, dash, hurt, death, revive, interact, talk_idle, sanctuary_pray, cast_channel | 12 |
| Elyra form basics | Dual Blades ×4, Sword ×3, Scythe ×3 | 10 |
| Elyra form switch | ×3 (one per destination form) | 3 |
| Elyra skills/ultimate (Ch1 floor) | 1 skill per form + 1 ultimate enhance | 4 |
| **Elyra subtotal** | | **29** |
| Nia | §5.2 set | 9 |
| Maren | §5.2 set | 7 |
| Crowd shared library | §5.2 set (authored once) | 11 |
| Remnant Soldier (family base) | idle, move, aggro, attack, elite attack 2, hurt, stagger, death | 8 |
| Banner Warden (new on Soldier rig) | guard idle/move variant, shield slam, guard-break stagger, hurt, death variant | 5 |
| Standard Remnant (new) | buff pulse, poke, hurt, death variant | 4 |
| Pool Acolyte (new) | idle, move, aggro, cast wind-up, cast release, hurt, death | 7 |
| Husk Runner (bespoke rig) | idle, move, aggro/scrape, lunge wind-up, lunge, crash recover, hurt, death | 8 |
| Grave Mites (bespoke rig) | idle, move, aggro/jaw, lunge, hurt, death | 6 |
| Battlefield Brute (own proportions) | idle, move, aggro, slam, sweep, stagger, hurt, death, elite roar | 9 |
| Boss variant (new on remnant rig) | phase transition, roar, special attack, death | 4 |
| **Chapter 1 floor total** | 29 + 9 + 7 + 11 + 51 | **107** |

Reserve (authored when unlocks/chapters demand, counted now so nobody
pretends they're free): remaining Elyra skills ×6 + ultimate variants ×2
= **8**, taking the full Elyra kit to 37 and the known total to **115**.
Elite/rare treatments reuse clips + VFX/material change (61 §6.8) — zero
new clips budgeted; an elite needing a new clip displaces something above.
Shape-key sets (§9): Elyra/Nia/Maren ×7 keys. Spring chains: Elyra 4
groups, named cast ≤2, enemies banner-only. Every clip above also owes:
stride/contact data where it moves, phase markers where it attacks,
capture set entry (§12). A clip without its capture is candidate, not done.

Sequencing `[Proposal]`: (1) Elyra spike rig + idle/walk/run/dash/attack-1
through the full §12 pipeline — proves export route, rest pose, BoneMap,
tree, springs before cast production. (2) Soldier family rig + set —
proves sharing. (3) Nia/Maren/crowd on cast library. (4) Bespoke rigs
(Runner/Mites/Brute). (5) Full Elyra kit. Parallelising before step 1
passes multiplies rework by the number of characters started.

## 14. QC gates — PASS / FAIL / NOT RUN

Makers never self-QC proof claims; independent checker + capture/log
evidence. **All gates are NOT RUN today** — no rigged character has passed
through Blazium in this playbook's evidence. That is the honest status,
not a formality.

| Gate | Criterion | Status |
|---|---|---|
| R1 Export route | Route A vs B decided by spike (§2.1): bone count/hierarchy/pose deviation measured in Blazium | NOT RUN |
| R2 Rest pose | A-pose bind + Rest Fixer vs T-pose rest decided (OD-1); blend extremes captured | NOT RUN |
| R3 Skinning | §3.4 stress test + Layer A audit pass on Elyra; histogram within §3.1 | NOT RUN |
| R4 Sharing | One locomotion library plays on Elyra/Nia/crowd + Soldier/Warden/Standard via BoneMap; contact pass per character | NOT RUN |
| R5 Tree behaviour | §6 trees: cancels interrupt, OneShot filters clean, no rest-pose snaps; scripted state tests | NOT RUN |
| R6 Secondary motion | Springs exist/cost in Blazium 0.9.149 measured; clips pass with springs off; deviation caps held | NOT RUN |
| R7 LOD/update | Plaza peak (14–20 bodies) + 6-enemy combat at 60 FPS design on floor device; tier pops absent | NOT RUN |
| R8 Readability | Black-shape + desaturate/shrink motion test at iso zoom (61 §7.1, 25 §12); wind-ups nameable | NOT RUN |
| R10 Locomotion | §16A.2 stride/phase/foot-slide checker-floor pass, all speeds/directions | NOT RUN |
| R11 Transitions | §16A.3 blend table + transition matrix, no pops, masks validated post-retarget | NOT RUN |
| R12 Procedural | §16A.4 lean/IK/look-at/springs cost measured; clips read with layer off | NOT RUN |
| R13 Damage/form read | §16A.6 damage states + form transition silhouette at phone size | NOT RUN |
| R14 Control rig | §16B.1 bake fidelity + IK/FK/space switching exercised on Elyra spike | NOT RUN |
| R15 Deformation metrics | §16B.4 pose-sweep numbers in Blender + Blazium, Preserve Volume off | NOT RUN |
| R16 Creature/prop rigs | §16B.5 inside §2.3 caps; props pivot-only unless exception recorded | NOT RUN |
| R17 Runtime IK | §16B.7 modifier existence/cost in Blazium 0.9.149; clips read modifiers-off | NOT RUN |
| R9 Bill honesty | §13 clip count vs shipped manifest; missing clip = placeholder debt, blocks "final" | NOT RUN |

Feel gates F1–F7 are 25's; asset gates are 41's; this file's R-gates are
the rig/animation subset and do not substitute for either.

## 15. Anti-patterns + open decisions

**Anti-patterns (instant review flags):**
- Exporting the animation rig (hundreds of control bones, broken
  hierarchies) or trusting automatic weights without pose/zero-weight
  checks `[Sourced S1]`.
- B-Bones left on in the export skeleton; leaf bones on; `.001` names;
  renaming authoring bones after weighting.
- Cloak weighted to arms; lining weights not copied; scarf tails in
  shard-orbit space; halo motion baked into body clips.
- Per-character bespoke rigs/clips for crowd/named cast (schedule death);
  palette-swap "new" enemies with identical motion reads.
- Root-motion gameplay clips; hips drifting forward in in-place clips;
  code speed ≠ stride speed (foot skating shipped as "style").
- Animation method tracks as sole contact trigger; tree deciding
  gameplay; At End transitions where cancels must interrupt.
- Springs/cloth carrying a telegraph or any fairness cue; clips that
  only work with secondary simulation on.
- Full finger/face rigs nobody can see at iso zoom; corrective shape
  keys as a substitute for weight craft.
- Joining/flattening rigged GLBs, Draco/meshopt/quantize "optimisation",
  optimiser output never re-imported `[Canon/41]`.
- Judging animation in Blender front view; calling internal checks
  "Chapter 1 ready".

**Open decisions (owner + resolving test):**
- **OD-1 Rest pose** (05+02+41): A-pose bind + Fix Silhouette vs T-pose
  rest. Spike both on Elyra, capture arm-extreme blends (R2).
- **OD-2 Export route** (05+41): exporter deform-only vs game-skeleton
  copy. Spike measurement decides (R1).
- **OD-3 Spring bones in Blazium 0.9.149** (05+28): class/API/cost
  existence proof; fallback is hand-keyed-only secondary (R6).
- **OD-4 Strafe/aim-lock clips** (07+25+05): only if combat locks facing;
  else rotate-character locomotion stands.
- **OD-5 Finger simplification** (05+31+55): thumb/index/group vs full
  fingers, decided by the closest staged dialogue camera, not preference.
- **OD-6 Animation update-rate mechanism** (05+28+08): callback modes /
  manual advance proof + plaza measurement (R7).
- **OD-7 Elyra skill/ultimate Chapter 1 unlock split** (07/49+05):
  floor 4 vs full 12 in §13 — design decides, bill recounts.

## 16. Checklist (copy into tickets)

**Rig gate (before animation)**
- [ ] Class + family + bone cap named; metarig fitted inside mesh, extras on metarig
- [ ] All meshes bound; zero-weight overlay clean; cross-bleed hunted in extremes
- [ ] Clean → Limit Total 4 → Normalize All (Lock Active off) on every mesh; histogram reported
- [ ] Cloak zero arm influence; lining = copied weights; halo/ear/eyes 100% Head; plates near-rigid
- [ ] §3.4 stress poses screenshotted; metarig + backup .blend kept

**Animation gate (per clip)**
- [ ] Named per §5, `_loop` where looping, fake-user set; length/phase markers recorded
- [ ] Silhouette readable at iso gameplay camera (black-shape where enemy)
- [ ] Loop seam invisible 10 s; stride speed recorded; feet planted at code speed
- [ ] Contact/cancel timestamps match 25 data; combo in/out poses chain
- [ ] Secondary motion lags/settles, passes with springs off, no body/ground clipping

**Export/import gate**
- [ ] Rest pose cleared; §4.2 settings; only meshes + armature selected; gltfpack rule obeyed
- [ ] Layer A/B/C audits (§12) printed and attached; bone/clip/loop lists match bill
- [ ] BoneMap complete; wrapper scene owns body/tree/sockets/material overrides
- [ ] Gameplay-camera capture set reviewed by independent checker; R-gate status updated honestly

## 16A. Animation deep dive (2026-12-27 research)

Researched in 3 lean tracks (craft/locomotion · Blazium engine technique ·
content/production). This section owns animation *craft and content*;
25 still owns combat timing/feel numbers, 70 owns shard assembly motion,
47 NPC behaviour, 61 enemy jobs. All gates below NOT RUN.

### 16A.1 Principles translated to iso/mobile `[Proposal]`

- Staging = silhouette from the gameplay camera: every key pose passes
  black-filled, greyscale, at actual phone size, in 4 screen-relative
  facings (toward/away/left/right). Negative space required between
  arm–torso, legs, cloak and shard-weapon; limbs held inside the body
  outline fail `[Sourced S33]`.
- Pose-to-pose: author 3–6 story poses first (anticipation, extreme,
  contact, recoil, settle), then in-betweens. Exaggerate key poses
  10–30% past reference, not timing; spend it on spine line-of-action,
  shoulder counter-rotation, cloak flare, shard spread — feet/contacts
  stay honest.
- Spacing: close keys = slow, wide = fast; ease into/out of rest, but
  impacts have no ease-in — fastest spacing immediately before contact.
  A pose meant to be read holds ≥83 ms; read-hold ≈170 ms `[Sourced S34]`.
- Squash/stretch: body only 3–5% spine/hip compression on landing/heavy
  recoil, volume-preserving; shards/cloak may stretch more; never squash
  feet through ground.
- Arcs/overlap: plot head, hands, shard tips; offset chain joints 1–2
  frames at 30 fps root→tip, more for cloak/hair tips. Clear support
  foot, weight shift, no twinning/mirrored limbs, asymmetry in every key.

### 16A.2 Locomotion craft `[Proposal]`

- Cycle: contact→down→passing→up per step, mirrored. Walk ≈0.8–1.0 s,
  run ≈0.55–0.8 s with flight phase; walk always one foot down
  `[Sourced S35]`. Hip bob 2–4% of height walk, 4–7% run, shaped
  sharp-at-passing/flat-at-down, never sine. Arm swing ±25–30° walk,
  ±45–55° run (adapted).
- Stride law: `ground_speed = stride_distance_per_cycle / cycle_seconds`;
  planted foot travels backward at exactly character speed or it skates.
  Runtime `speed_scale = clamp(actual/authored, 0.85, 1.15)`; beyond
  that blend walk↔run. Validate foot-slide in cm/s on a checker floor,
  all speeds/directions.
- Start/stop/turn: facing = movement direction, so no 8-way strafe
  except lock-on/backpedal (OD-4). BlendSpace1D idle–walk–run +
  procedural lean; dedicated start (first-step contact), stop
  (plant+settle, cancellable ≤120 ms), idle turn-in-place only >60°.
  Moving turns = yaw-rate-capped facing + banking, not turn clips.
  Backpedal = reversed cycle at 0.7× stride, torso twisted to target.
- No anticipation on player locomotion/dash — reads as input lag.
  Anticipation budget belongs to enemies (16A.6).

### 16A.3 Blending, layering, tree architecture

- Per-transition blend times, never one global value `[Proposal]`:
  idle→walk 0.15 s, walk→run 0.20 s, run→stop 0.18 s, attack entry
  0.03–0.08 s / exit 0.08–0.15 s, hit/dash interrupt 0.03–0.08 s,
  attack→locomotion 0.12 s. Locomotion crossfades 0.15–0.25 s feel
  natural generally `[Sourced S36]`; smooth `blend_position`, never set raw.
- Phase sync: walk/run/backpedal share normalized phase so feet stay in
  phase through blends (Sync switch mode only between phase-matched
  locomotion). Immediate for interrupts; AtEnd + auto-advance only for
  uninterrupted actions.
- Layer stack: base locomotion → masked upper-body OneShot (spine/arms/
  head; hips/legs excluded) → additive lean/breathing/flinch
  (`AnimationNodeAdd2`, delta-authored from neutral, clamp [-1,1],
  exclude root/hip translation, test negative amounts) → IK/look-at →
  spring bones. Feather mask weights (hips 0, spine .35, chest .7,
  neck/head/arms 1) or a waist seam shows at iso distance. Additive
  clips authored as absolute poses double-apply — validation check.
- Tree shape: Elyra/bosses = BlendTree root (locomotion/action
  StateMachine + filtered upper-body Blend2 + OneShot reactions +
  Add2/Add3 aim/lean/hit). Ordinary enemies/NPCs = simple StateMachine
  or AnimationPlayer only. BlendSpace1D when body rotates to movement;
  BlendSpace2D only for lock-on strafe; 8 directional clips are waste
  in iso play.
- Gameplay code owns authoritative state; tree mirrors it. Prefer
  explicit GDScript conditions over `advance_expression` (wrong base
  node fails silently). `travel()` A* may pass through unwanted states —
  direct transitions for hit/death interrupts `[Verify API in Blazium]`.
- OneShot needs explicit fire/abort/fade-out handling. Filters are
  track-path based: after retarget/rename, regenerate + validate every
  mask; a missing path silently removes the layer.
- Events: GLB import does not preserve gameplay events — add method
  tracks via import/post-import script or separate resources, never
  hand-edit imported scenes. Method tracks for footsteps/audio/VFX
  only, never authoritative hitboxes/damage/i-frames/combo windows
  (blending/aborts/seeking alter firing; gameplay timelines keyed to
  state time are deterministic). `callback_mode_method = Deferred`
  unless immediate is proven; test skipped frames at low FPS
  `[Sourced S37]`.

### 16A.4 Procedural layer: lean, IK, look-at, springs

- Lean: `lean = atan2(horizontal_acceleration, gravity)` distributed
  across spine, lower joints more `[Sourced S38]`; scale 0.3–0.5×, cap
  12° run / 18° dash-exit, smooth ~120 ms. Sells start/stop/turn
  without extra clips.
- Foot IK: two-bone + pelvis drop to lowest foot, weight from contact
  curves (full planted, reduced swing/flight/dash). Elyra + large
  enemies/bosses + close NPCs on slopes/steps only; disable beyond
  anim-LOD distance and on flat arenas. IK is correction on FK: with IK
  off, base clip still reads on flat ground. Cap FABRIK iterations,
  pole/magnet targets, fade `influence`, never toggle abruptly.
- Look-at: head yaw ±35°, pitch ±20°, ~60% head / 40% chest, fade out
  during attacks/dash; NPCs look at Elyra only inside interaction
  radius. Unclamped look-at = owl-head bug.
- Modifiers: prefer `SkeletonModifier3D` family (run in child order
  after pose evaluation, `active`/`influence`) over `_process()` bone
  overrides `[Sourced S22]`. `[Verify]` in Blazium 0.9.149:
  `SkeletonIK3D` deprecation, `TwoBoneIK3D`/`IKModifier3D`,
  `LookAtModifier3D` availability/defaults, modifier order, GDScript
  `_process_modification()` mobile cost — upstream IK changed 4.4–4.6.
- Springs: physics for reactive secondary, hand-key story beats
  (landing flare, reveal whip). Damping ratio ζ≈0.5–0.8 `[Sourced S39]`.
  Budgets: Elyra cloak 3 chains×4 bones, hair 2×3, scarf 1×3, colliders
  vs torso/legs only; NPCs ≤1 chain, crowd none. Stiffness decreases
  root→tip; angle limits mandatory (explosion/clipping at hitches).
  Shards: procedural lag/orbit springs (ζ≈0.6) trailing hand targets,
  snap to authored weapon-form poses on cast — never spring-simulate
  the formed weapon (70 owns assembly).

### 16A.5 Root motion, retargeting, libraries

- Code motion stands (§7). If root motion is ever used (lunge, knockback,
  boss charge): dedicated horizontal `Root` bone (selecting Hips cancels
  vertical bob → foot/ground mismatch), `callback_mode_process =
  Physics`, consume `get_root_motion_position()/rotation()` exactly once
  per physics tick, derive velocity for `move_and_slide()`. Consuming in
  idle + physics or during manual `advance()` = double movement. Blended
  extraction drifts — test attack→idle/hit for drift/stall/rotation leak.
- Shared libraries portable only if skeleton node name/path, renamed
  bones, rest pose and `AnimationPlayer.root_node` match. Namespace:
  `elyra/attack_01`, `humanoid/walk`. Humanoids share BoneMap +
  SkeletonProfileHumanoid + rest-fixing; animation-only GLBs strip
  non-bone/unimportant-position/unmapped tracks. Non-humanoid bosses get
  custom SkeletonProfiles, never forced humanoid. Loop mode at import or
  `-loop` naming; commit `.import`, test GLB replacement keeps settings
  `[Sourced S19, S40]`.

### 16A.6 Content: beyond the combat set

- Elyra non-combat `[Proposal, bill impact counted before adoption]`:
  3 idle tiers (alert / relaxed town / exhausted), look-around,
  sit→eat (curious first bite, enjoy, too-hot, offer), drink, sleep/wake,
  sanctuary kneel→hands-to-crystal→rise, interact variants (pick up,
  push door, lever, read, hand-over, receive, point, nod/shake, shrug,
  wave, beckon), emotion set (grief bow, startle, relief exhale,
  hand-on-heart, fidget — suppressed/robotic early, fuller later: the
  character arc told in animation), knockdown→get-up ×3 directions.
- NPC by archetype, not one generic set: vendor (counter lean, weigh,
  wrap, coin count, beckon, refuse), guard (patrol pause, spear rest,
  salute, challenge, alarm run), healer (bandage, mortar, forehead
  check, carry bowl), worker (hammer, saw, carry with load-shift, wipe
  brow), elder/child, mourner/worshipper. Enter/exit transitions for
  every sit/lean/kneel/work loop — missing transitions are where town
  life pops. Per-instance phase offset + ±4% time-scale, never synced.
- Enemies/bosses beyond attacks: spawn/emerge, patrol variants,
  notice→alert, investigate, lose-target search, stagger/poise-break,
  limb-injured, enrage, phase transition, flee, death ×2, corpse settle,
  boss intro/victory/defeat.
- Enemy anticipation by tier `[Proposal, 25 owns final numbers]`:
  trash 300–450 ms, elite 450–650 ms, boss heavy 700–1000 ms, ending in
  a held peak pose whose silhouette differs from idle and from that
  enemy's other attacks; telegraph time > active time; same attack =
  same tell/timing every time; phase 2 = new pose vocabulary, never old
  poses retimed. Reads with audio muted and VFX off; decal/audio are
  redundancy anchored to anticipation start `[Sourced S41]`.
- Damage-state animation `[Canon identity: human body + skin hands at
  full health, robotic internals revealed when damaged]`: thresholds
  ~70/40/15% HP drive additive limp + arm-clutch + head-tilt over
  locomotion (additives preserve base clips), exposed-internals
  secondary (panel flap, cable sway, spark-twitch, eye flicker —
  exaggerate posture, internals are tiny at iso zoom), shard orbit
  destabilises at low HP (wobble, dropped-shard recovery; 70 owns
  shards), healing/rest reverses states in reverse order, visibly.
  Ultimate self-damage flinch integrates into the form pose.
- Shard-form transition is animation, not VFX (70 choreographs shards,
  05 owns body): scatter stagger 20–30 ms/shard, arc paths, overshoot →
  regroup → snap-assemble with 2–3 frame hold + per-form pose (Dual
  Blades low/crouched, Sword upright, Scythe wide stance). Specify
  cancel window, interrupt behaviour, moving vs standing, idle orbit
  per form. Form identity reads from silhouette alone in <0.3 s at iso.

### 16A.7 Production workflow + mocap verdict

- Per clip: reference video → timing chart (anticipation/contact/settle)
  → 3–6 thumbnail silhouettes from game camera → stepped blocking
  (approve timing) → breakdowns → spline/curve clean → offset/overlap →
  polish. No polish before blocking sign-off `[Sourced S42]`.
- Mocap adopt: NPC ambient/dialogue/eating/work loops (naturalism wins,
  cleanup cheap). Reject: Elyra combat, shard transitions, bosses
  (stylised exaggeration, iso readability, precise cancel frames;
  cleanup exceeds keyframing). Free sources with provenance ledger per
  clip (source, licence, retarget skeleton, cleanup edits): Mixamo
  royalty-free commercial incl. games, no raw redistribution/AI training
  `[Sourced S43]`; CMU free incl. commercial, may not resell data
  `[Sourced S44]`. Never ship free-tier AI video-mocap output
  (Rokoko Vision/DeepMotion/Plask) without licence check.
- Review pack per clip (independent reviewer): key-pose contact sheet,
  onion-skin strip, black-silhouette pass, slow-mo 0.25×/0.5× + real
  speed at iso camera/phone size, loop seam, foot-slide/root-drift
  measure, transition-matrix test (every state→every state, no pops),
  muted/no-VFX telegraph test, crowd desync check. Findings tagged
  blocker/visible/pause-only with frame numbers; fix one batch, confirm
  once `[Sourced S45]`.

### 16A.8 Performance tiers

Mesh LOD/visibility range does not stop skeleton/AnimationTree
evaluation. Tiers `[Proposal]`: near = full tree + modifiers/IK,
physics callback only if root motion requires; mid = state
machine/player, no IK/look-at, idle callback; far =
`callback_mode_process = Manual`, `advance(accumulated)` staggered
10–20 Hz; off-screen = deactivate mixer/modifiers (gameplay movement
continues in code), `VisibleOnScreenNotifier3D/Enabler3D` with
hysteresis. `deterministic=false` unless replay requires. Profile
10/25/50 animated characters on target phone — AnimationTree + unculled
skeletons are the crowd cost `[Sourced S46]`.

Gates: **R10** locomotion stride/phase/foot-slide checker-floor pass;
**R11** transition matrix + blend table, no pops; **R12** procedural
layer (lean/IK/look-at/springs) cost + off-state readability;
**R13** damage-state + form-transition silhouette read at phone size.
All **NOT RUN**.


## 16B. Rig deep dive (2026-12-27 research)

Researched in 3 lean tracks (control-rig design · deformation methods ·
creature/prop rigs + tooling). §§2–3 already own the two-skeleton contract,
bone budgets, naming, skinning rules and retargeting; this section fills the
gaps *inside* the authoring rig and beyond humanoids. 02 owns topology,
41 owns budgets/import law, 61 enemy jobs, 70 shard assembly. Where a track
proposal exceeded §2.3 caps, §2.3 wins (stricter budget, BOUNDARIES rule).

### 16B.1 Control rig: what the animator touches `[Proposal]`

The export skeleton is §2; this is the Blender-side control rig that drives
it. Rigify limbs already provide IK↔FK blending, snapping both ways,
space/parent switching preserving world transform, rotational or classic
poles, and IK stretch `[Sourced S47]`.

- **Defaults for iso/mobile:** arms FK (readable arcs), legs IK (planted
  feet), head/chest FK. Switch IK/FK only at contact, direction change, or
  pose extreme; snap first, then key the slider **and** both control sets
  on the same frame. Never leave the blend between 0.01–0.99 except a
  deliberate transition of ≤3 frames at the 30 fps bake — partial blends
  cause foot skate and elbow drift.
- **Poles:** Rigify rotational pole by default (fewer stray controls);
  classic pole only for authored leg poses. Leg poles parent to root, arm
  poles to chest; keep the pole ~0.4–0.6 m from the joint and never let it
  cross the limb plane mid-clip.
- **Space switching, capped at 4:** `World/Root`, `Pelvis`, `Chest`,
  `Target/Prop`. Hands: Root/Chest; feet: Root only; head target:
  Chest/World. More spaces = more untestable animation states. Shards are
  unskinned `[Canon]`, so shard sockets get space targets
  (`Hand_L/R`, `Back`, `World`) in engine code/`BoneAttachment3D`, never
  exported constraints.
- **Spine:** FK spine is the game standard; spline-IK is film overkill
  `[Sourced S48]`. Elyra: pelvis + 3 FK spine controls + chest, pelvis/
  chest counter-rotation authored; optional spline/tweak layer in Blender
  only, baked out. No runtime spline.
- **Stretch:** IK stretch default 0; allow 1.00–1.08× limb length in
  attacks/dash, hard cap 1.10×, cross-section preserved by
  `1/sqrt(stretch)`. Spine squash only as hit-react 0.97–1.03× — pixel
  texture stretching reads as error, not cartoon life. Never scale deform
  bones non-uniformly for export; Godot inherits scale differently from
  Blender `[Sourced S50]`.
- **Feet/hands as properties, not bone hunts:** one `foot_roll` per foot
  (−25° heel → 0 flat → +45° ball → toe break) + `bank ±20°` `[Sourced
  S51]`; one `curl` + one `spread` driver per hand, individual fingers
  FK-only for hero poses. Damage characterisation without extra bones:
  undamaged skin hand full curl; damaged hand curl capped ~70% with one
  finger lagging (same skeleton both states `[Canon identity]`).
- **Constraint stack order, fixed:** space/Child-Of → IK/FK blend →
  twist/volume helpers → Limit Rotation/Location → correctives. Drivers
  only for numbers (influence, curl, roll, stretch); constraints for
  spatial relationships. No Python driver expressions — `var`, `1-var`,
  clamped arithmetic only, for portability/audit `[Sourced S52]`.
- **Property UI contract:** every animator property has range, default,
  description; floats normalised 0–1 except angles in degrees; grouped on
  the limb-root "gear" bone (`ik_fk`, `stretch`, `pole`, `space`,
  `foot_roll`, `curl`). Mechanism bones hidden in a locked collection;
  animator touches controls + properties only.
- **Bake test (hard rule):** drivers/constraints do not survive glTF
  export `[Sourced S17]`. Every control feature must sample to keyframes
  within 1 mm / 0.001 rad of the live rig on the §3.4 test poses, or it
  does not ship.

### 16B.2 Twist bones, joint placement, roll

- Twist bones sit parallel as children of the segment, outside the IK
  chain, receiving ~half the end rotation `[Sourced S49]`: forearm←hand,
  shin←foot, upper-arm/thigh undoing half. Budget inside §2.3 twist
  allowance: arm = forearm + upper-arm (2/side max); damaged/robotic side
  0–1 (rigid plating must not wrinkle — sell damage with joint limits,
  slight lag, asymmetric range). Legs: shin twist only if bare skin/cloth
  shows; skip under boots/armour. Weight twist over the distal half only,
  gradient 0% at elbow → ~75% at wrist, never a seam.
- **Pivot placement:** inside the volume — elbow/knee ~55–60% toward the
  back, hip inside pelvis, shoulder at top of arm `[Sourced S53]`.
  Slight pre-bend so bend/IK direction is unambiguous (aligns §3.2).
- **Roll:** bone Y along the limb, one primary bend axis per chain,
  mirrored bones get mirrored roll (not copied). Roll errors surface as
  twist popping in IK and asymmetric deformation — audit in the pose
  sweep (§16B.4), not by eye in rest pose.
- **Topology reminders for 02:** hinges 3 loops (pivot ± ~10% limb length)
  + inner-bend wedge; ball joints radial loops, no long triangles crossing
  the crease; forearm 4–6 length loops for twist; poles parked outside
  creases; even quad density across the joint (density cliff = pinch
  line); clothing/armour gets its own joint loops `[Sourced S53]`.

### 16B.3 Deformation methods: what actually ships

- **Linear Blend Skinning only.** glTF skinning is LBS; Blender *Preserve
  Volume* (dual-quaternion) does not export, so author and QC with it
  **OFF** or elbows/wrists collapse only in-game `[Sourced S54]`. DQS is
  banned as a production dependency; use it (and Corrective Smooth /
  delta mush, also a Blender-only modifier `[Sourced S57]`) purely as a
  visual target when sculpting correctives/helper bones. A custom DQS
  shader is rejected: it breaks standard materials/shadows for a gain
  invisible at iso zoom. Fix order: topology → twist/helper bones →
  correctives.
- **Morph targets/blendshapes do ship:** glTF stores POSITION/NORMAL/
  TANGENT deltas with animatable weights; Godot exposes
  `set_blend_shape_value()`; morphs apply **before** skinning (deltas live
  in bind/rest space) `[Sourced S13][S55][S56]`. Export requires
  *Export Deformation Bones Only* or shading breaks `[Sourced S13]`.
  Blendshapes are ignored in MultiMesh — crowd NPCs get bones only.
- **Correctives/PSD:** sculpt the fix posed, convert to rest-space delta
  (bundled Corrective Shape Keys add-on / CrazySpace); never hand-sculpt
  rest expecting the posed result `[Sourced S58]`. Budget: ≤8–12 hero
  (shoulder raise, elbow flex, hip flex, knee flex, forearm twist, neck),
  0–4 NPC, inside §9's shape-key set. Single-axis only; full RBF
  pose-space is overkill at iso distance. Export shape-key normals/
  tangents or shading stays frozen.
- **Corrective drivers, two sanctioned routes:** (a) bake morph weight
  into each clip — default; (b) one GDScript `SkeletonModifier3D` mapping
  joint angle → `set_blend_shape_value()` — hero only `[Verify]`.
  Blender drivers never export (§16B.1 bake test applies).
- **Weight transfer/mirror discipline:** Mirror Vertex Group needs a
  perfectly X-symmetric rest mesh; Flip Group Names + All Groups, Topology
  Mirror only as approximation; Transfer Weights needs co-located
  source/target, By Name `[Sourced S59]`. After any transfer/mirror:
  re-run Clean → Limit Total 4 → Normalize (§3.3), audit centre-line
  verts (symmetric 50/50), hand-fix asymmetric gear/hair. Transfer is a
  start, never final.

### 16B.4 Deformation testing with numbers `[Proposal]`

Extends §3.4/§12 Layer A. Automated pose sweep — single-joint **and**
combos (shoulder+elbow+twist, hip+knee+ankle, spine+shoulder; correctives
fail combos first) — scored in Blender and Blazium capture:

- Joint cross-section area retention ≥85% at 90° bend, ≥75% at max.
- Edge stretch p95 ≤1.5×, compression ≥0.5×; zero normal flips or
  silhouette self-intersections.
- Morph weight monotonic with joint angle; influence audit 100% ≤4.
- Morphs×verts memory + Android frame cost logged per character.
- Calibrate thresholds once on Elyra, then apply cast-wide; thresholds
  are proposals until that calibration exists.

### 16B.5 Creature, prop and mechanical rigs `[Proposal]`

One deform skeleton per family; share clips only within identical
topology/names (§2.4). §2.3 caps stand: Husk 38, Mites 18, Brute 42,
Boss 56 — track proposals above cap (six 3-segment mite legs, 80-bone
boss) are rejected unless a written exception + device proof replaces
the cap. Inside cap: tail 4–6 bones (baked FK for attacks, spring only
idle), jaw 1 hinge (teeth/tongue rigid; tongue 2–3 boss only), wing =
shoulder→elbow→wrist→2 finger spars, membrane weighted to spars, no
feather bones. Multi-legs: baked gait cycles with phase offsets;
procedural stepping only for near-camera hero variants. Rigify ships
free Basic Quadruped/Cat/Wolf/Horse/Shark metarigs `[Sourced S60]` —
creature route is Rigify, not a paid auto-rigger.

**Props default to no skeleton.** Separate `Node3D` pivots animated by
`AnimationPlayer`/code avoid skinned-mesh cost and LOD complications:
door/gate hinge + latch pivots (collision follows door state); house
static with door/shutter/sign pivots, never whole-house skinning; tree
static + vertex-shader sway (hero tree optionally 3-bone canopy chain);
well crank + bucket pivots, rope as stretched cylinder (3–4-bone rope
only if swing is visible); banner pole static + 3×2 bone-grid cloth or
shader wave, spring chain hero-only; weapons/shards rigid on sockets.
Flexible chain weapons (if ever): 5–8 bones + spring/IK.

**Facial stays §9-minimal:** jaw 1 + brow/eyelid ≤1/side named/boss,
enemies jaw only; eyes emissive/texture swap unless gaze matters;
3–6 blendshapes (blink, brow, snarl, mouth-open) over a facial rig,
morph cost verified before broad adoption `[Verify]`.

### 16B.6 Tools verdict (free only)

- **Rigify** (bundled): production route, humanoid + creature metarigs.
- **Mixamo:** free with Adobe ID, bipedal humanoids only, royalty-free in
  compiled commercial games; never redistribute raw rigs/clips
  `[Sourced S43]`. Base-clip reference for remnant/brute; useless for
  mites/quadrupeds.
- **AccuRIG:** free Windows humanoid rigger, but sources conflict on
  commercial clarity — verify current Reallusion EULA before any
  production use `[Verify]`; not adopted.
- **Auto-Rig Pro:** paid — excluded under the free-only rule `[Canon]`.

### 16B.7 Runtime IK/modifiers in Blazium `[Verify]`

Godot 4.6-line adds `TwoBoneIK3D` (pole required, twist via pole
direction), `CCDIK3D` (short constrained chains), `FABRIK3D` (longer
chains, can flip/zig-zag near root), `SplineIK3D`; 4.4 added
`LookAtModifier3D` + `SpringBoneSimulator3D` `[Sourced S61][S62]`.
Blazium 0.9.149 class presence/property names must be proven in the
installed build before pipeline code relies on them (extends OD-3).

Mobile caps `[Proposal]`: Elyra ≤3 runtime solvers (2× TwoBoneIK feet +
1× LookAt chest/head); NPCs 0–1, off off-screen/beyond 25 m; no
CCD/FABRIK/Jacobian in production (boss tail/cinematic exceptions named
per ticket). Modifier order: IK → LookAt → springs; never two modifiers
owning one bone without a test scene. Ramp `influence` 0.1–0.2 s, clamp
foot target ±0.35 m vertical from authored pose. Authored clips must
read correctly with all runtime IK off — IK is polish, never structure.
Budget by simultaneous instances, not asset alone (12 mites × 18 bones
is the §2.3-cap arithmetic; profile worst-case encounter on device,
§10/41 own the numbers).

### 16B.8 Modular rigging, versioning, migration `[Proposal]`

Rigify metarigs are assemblies of sub-rig chains recombined per
character `[Sourced S63]`; treat ours as modules: `limb_arm`,
`limb_leg`, `spine`, `hand`, `foot`, `head`, `socket_shard`
(non-deform). Each module declares interface parent, chain length,
exported deform bones, properties, version. **Edit the metarig +
regenerate; never hand-edit the generated rig.** Custom tweaks live in
one idempotent post-generation script, re-runnable after regeneration.
Control naming gap-fill (deform naming is §2.2): `CTRL_<part>_<L|R>_<fn>`,
mechanism `MCH_…`, properties `snake_case`; where Rigify generates its
own names, keep them and maintain an alias map in the script.

Rig semver, stamped as armature custom property + export manifest:
`MAJOR` = deform hierarchy/rest/roll change (breaks clips, needs
migration); `MINOR` = added control/module/property (old clips play);
`PATCH` = limits/defaults/constraint fix. File
`<name>_rig_v<MAJOR>.<MINOR>.<PATCH>.blend`. Migration: MINOR/PATCH —
regenerate, re-bake, diff the §3.4 pose suite; MAJOR — old→new bone
mapping table, batch-retarget/bake all clips, keep the previous rig
until every clip passes. Never rename a deform bone in a MINOR.

Automated rig validation additions to §12 (fail, not warn): zero-length
bones, non-unit scale anywhere, clip tracks targeting absent bones,
missing sockets, modifier targets/poles absent or iteration caps unset,
AABB/culling wrong at pose extremes, imported scene fails to play any
clip headlessly.

Gates: **R14** control-rig bake fidelity (≤1 mm/0.001 rad, IK/FK switch
+ space menu exercised); **R15** deformation metrics (§16B.4 sweep in
Blender + Blazium, Preserve Volume off); **R16** creature/prop rigs
inside §2.3 caps, props pivot-only unless exception recorded;
**R17** runtime IK/modifier existence + cost in Blazium 0.9.149, clips
read with modifiers off. All **NOT RUN**.

## 16C. Playable character focus (2026-12-28 research) — SUPERSEDED for 2D Elyra (see banner; §16D/§16E govern)

Owner split: **05** playable rig/deformation/animation contract; 02 mesh/
identity, 25 feel/timing numbers, 60 controller/collision, 70 shards,
55 dialogue staging, 41 budgets/import. A playable character is not an
NPC with more clips: the player owns the timeline, input can arrive in
any state, and every clip is judged by *control returned*, not beauty
alone `[Sourced S64][S65]`. NPC/cutscene fidelity rules never override
Elyra responsiveness; commitment is a chosen dial per verb (25), never
an accident of clip length.

### 16C.1 Control/display decoupling `[Proposal]`

- **State machine is gameplay, AnimationTree is display.** Combat/
  controller code owns state, timers, hitboxes, i-frames, cancel
  windows; tree blends to match. Animation events may *report* contact/
  footfall, never *decide* whether input is accepted.
- Every verb declares in data (25): startup, active/contact, recovery,
  **control-return frame**, cancel-into list, buffer behaviour. Canon
  input buffer 200 ms; buffered dash/attack/skill fires first legal
  frame, stale buffer expires visibly (no late surprise action).
- Follow-through plays only if no new input: recovery is interruptible
  at control-return, dash cancels earliest, form-switch/skill later,
  ultimate most committed (self-damage identity) — exact ms in 25.
- Latency budget: input sample → state change same tick; pose response
  (lean/flash/shard flare) ≤2 frames at 60 FPS; full clip crossfade
  0.08–0.15 s locomotion, shorter combat. Measure on device; a pretty
  0.25 s blend that eats the dash is a FAIL.
- **Code motion default** (§7): capsule/velocity/facing owned by 60;
  clips in-place, stride length × playback rate = capsule speed (foot
  skate test), turn rate capped + lean additive, dash displacement
  code-driven with clip selling crouch→burst→brake. Root motion only
  named exceptions (hurt knockback arc, death, sanctuary rise) with
  code override/clamp so walls never lose to animation `[S64][S66]`.

### 16C.2 Rig for play, not portrait `[Proposal]`

- Elyra target §2.3 stands: 58–66 bones, hard cap 72. Spend on
  cloak 16 / scarf 8 / hair ≤6 / tassets ≤4 (iso silhouette), twist
  arms, simplified fingers (thumb/index/group); full VRoid spring/
  finger/face bone sets are donor data, pruned before ship.
- Sockets are gameplay: shard orbit/assembly anchors (70), chest gem,
  halo/ear rigid Head, footfall markers, hurt-flash material zones.
  Socket names/transforms identical across dialogue/gameplay/far
  densities or swap is banned.
- Capsule ≠ mesh: cloak/shards/halo never collide; visual width may
  exceed capsule only where occlusion fade + door/street widths (06/43)
  prove no snag read. Feet at origin, facing convention, scale 1,
  unscaled skeleton (§2/§8) on every density.
- Runtime modifiers capped §16B.7: ≤3 solvers Elyra (foot IK only if
  terrain proves need, LookAt dialogue), springs secondary only;
  clips must read with all modifiers OFF (low tier).

### 16C.3 Deformation acceptance (playable poses)

LBS is runtime reality; volume loss/candy-wrap at twist is maths, not
weight-paint failure `[Sourced S67]`. Fix order: joint placement →
loops (§3/02) → twist bones/gradient weights → ≤6 corrective morphs
(shoulder raise, elbow bend, hip flex, wrist twist, cloak stride,
scarf turn) driven by joint angle → clip pose limits. DQS/PSD systems
are not assumed in Blazium `[Verify]`; never author relying on them.
Acceptance = playable extremes, not T-pose: dash crouch/brake, each
form basic contact pose, hurt recoil, sanctuary kneel, talk gesture,
walk stride extremes, head-turn + scarf, arms overhead cast. Score
§16B.4 metrics + zero cloak/scarf/hair/shard interpenetration at
gameplay camera *and* dialogue framing; rigid plates (pauldron, boot,
arm guard, halo, ear units) stay rigid — bending armour reads broken.

### 16C.4 Animation set priority (Elyra)

Build order, each playable before next polish: (1) idle/walk/run/dash/
turn-lean/stop; (2) hurt/death/revive; (3) Dual Blades basics +
form-switch (Chapter 1 slice), then Sword/Scythe basics; (4) skills/
ultimates per 25/70; (5) interact/talk/sanctuary/cast; (6) damage-state
posture/limp variants (~70/40/15% HP, §16A) + expression set §9.
Locomotion BlendSpace1D by capsule speed, state machine for modes,
OneShot/additive upper-body only where legs must keep playing
`[Sourced S66]`; strafe/backpedal only if aim-lock decision (OD-4)
lands. Secondary: hand-keyed cloak/scarf primary, springs settle only
(§8); shard motion is 70 code, body sells pivot/contact.

### 16C.5 Gameplay ↔ dialogue density swap

One source, many densities (52 §17): quality master (~100k, Neonyne
direction) → dialogue → gameplay iso → far proxy. Swap contract:
identical skeleton names/rest, clip names, socket transforms, material
zones/colour law, expression key names (§9), origin/facing/height;
swap preserves state, clip phase, facing, HP/damage mask, shard form.
Dialogue density spends face/eyes/hair/upper outfit; gameplay spends
silhouette/cloak/scarf/shards, face simple. Swap only at dialogue
staging beats (55), never mid-combat; preload dialogue density, no
hitch >1 frame budget on device. Fewer tris with same mesh/material/
bone count is **not** a gameplay optimisation — merge by material,
prune bones, atlas (41/52) or it does not ship.

### 16C.6 Elyra audit 2026-12-28 (measured, candidate v4)

| File | Tris | Meshes | Mats | Joints | Clips |
|---|---:|---:|---:|---:|---|
| `elyra_dialogue.glb` | 96,638 | 79 | 23 | 149 | idle/walk/dash |
| `elyra_gameplay.glb` | 51,507 | 79 | 23 | 149 | idle/walk/dash |

Verdict: shape candidate only, **not playable-ready**. 149 joints =
2.1× hard cap 72 (unpruned VRoid donor rig); 79 meshes/23 materials
unchanged by decimation, so draw/skinning cost barely moved; hero set
missing run/combat/hurt/death/talk/sanctuary (§5.1); deformation,
Blazium import, in-engine iso/dialogue capture, device FPS NOT RUN.
Next playable ticket order: prune/rename rig to §2.2/§2.3 → merge/
atlas → locomotion+dash playable in greybox → deformation extremes →
Dual Blades slice → dialogue swap proof. Shape/texture passes (02)
continue in parallel on the master; they do not block rig pruning.

Gates **PC1–PC5 NOT RUN**: PC1 input→pose latency + buffer/cancel
matrix on device; PC2 foot-skate/turn/stop at gameplay camera;
PC3 deformation extremes both framings; PC4 dialogue↔gameplay swap
phase/state continuity, no hitch; PC5 worst-view device FPS town +
Elyra + 6 enemies at shipped density.


## 16D. Rigging 2D designs — skeletal cutout + mesh deform (2026-12-28 research)

Owner split: **05** 2D rig/deformation/animation contract; 30/31 identity
and concept goal, 04 pixel density/sampling, 01/52 HD-2D presentation in
the 3D world, 25 timing/feel, 41 atlas/import/budgets, 70 shard motion.
Neonyne direction 2026-12-28: 3D MC model work stopped; 2D Elyra follows
concept art; ask was how to rig 2D designs and whether facing can be
smoother than 8 directions. This section is a **proposal/spike plan**, not
a canon/style lock and not proof: no 2D rig has been built or device-run.

### 16D.1 Verdict

Yes — a 2D design can be rigged like a puppet. Bones move layered art
pieces; optional mesh vertices + weights bend soft pieces (cloak, scarf,
hair, skirt) instead of rotating them as stiff cards `[Sourced S68][S72]`.
The catch: **one flattened PNG is not a rig-ready character.** The current
2D Elyra (`your_files/elyra-2d-mc/char_elyra_mc_2d.png`, 877×1446) is a
look target / single pose. Full motion needs the same design re-authored
as separated layers with hidden overlap painted under joints; weights
cannot separate pixels that overlap in one flat image (arm over chest,
cloak over leg) without smearing the neighbour `[Sourced S73]`.

Recommended Elyra mode = **hybrid**:
- **Rigid cutout** for face/head, halo, ear units, pauldrons, arm guards,
  hands, bone panel, thigh armour, boots — armour bending reads broken.
- **Mesh-deformed** for cloak panels + lining, scarf wraps/tails, hair
  locks, dress skirt/tassets, detached sleeves — silhouette motion lives
  here, exactly where the 3D candidate read blocky.
- **Code-driven separate layer** for the 12 white shards (70): never bake
  shards into the body rig; orbit/assembly stays gameplay code.

### 16D.2 Three modes — pick lightest that survives the poses

| Mode | Construction | Use | Failure |
|---|---|---|---|
| Whole-figure mesh | One mesh over flat art, rigid cores + local joint weights | Idle breathe/sway, dialogue bust, small gestures only | Large bends drag overlapping pixels; no draw-order change |
| Rigid cutout | Layered parts, each parented to a bone, pivot at joint | NPCs, enemies, armour-heavy cast, fast production | Wooden cloth/hair; visible seams without hidden caps |
| Hybrid mesh cutout | Layered parts; soft parts get triangulated mesh + weights | Elyra + named cast hero motion | Most authoring; weight/triangulation defects need pose sweeps |

Declare an amplitude budget per joint before cutting (max bend degrees /
displacement at source pixels) and test on the real mesh; exceeding it
means redrawn frames or a new directional set, not wider weight falloff
`[Sourced S73]`. Redraw/frame animation remains correct for extreme
silhouette changes (ultimate, death collapse, big cloak flare).

### 16D.3 Native Blazium/Godot route (default, free)

Godot's built-in 2D skeletal system is the default: `Skeleton2D` +
`Bone2D` hierarchy, `Polygon2D` textured meshes assigned to the skeleton,
per-vertex bone weights painted in the UV editor, rest pose overwritten
once setup is final, `AnimationPlayer`/`AnimationTree` keying bone
transforms `[Sourced S68]`. Rigid pieces are `Sprite2D` children of bones;
bending pieces are `Polygon2D` siblings with skeleton + weights. Internal
triangulation must be authored across bends (extra vertices / polygon
hints) — automatic outline triangulation bends unpredictably `[S68]`.

HD-2D bridge into the 3D town (01/52 own presentation numbers):
1. **Live rig:** 2D rig inside a `SubViewport` (transparent bg) →
   `ViewportTexture` on a `Sprite3D` billboard at feet pivot. SubViewports
   are Godot's supported route for rendering 2D elements in a 3D game
   `[Sourced S71]`. Cost = one extra render target/pass **per live
   character**; reserve for Elyra + at most a few named cast on screen.
2. **Baked atlas:** author/rig once, bake clips × directions to sprite
   atlas frames, play on `Sprite3D`/`AnimatedSprite3D`. Cheapest runtime,
   best for NPC crowds/enemies; loses live IK/procedural lean unless
   baked variants exist.
3. Never fake it by overlaying `Node2D` on the 3D scene — no depth,
   occlusion or sorting against town geometry.

`SpriteBase3D` gives billboard modes, `alpha_cut` discard/opaque-prepass
and `alpha_scissor_threshold` for sorting/shadow sanity `[Sourced S70]`;
fixed-Y billboard + alpha-scissor + nearest sampling is the starting
proposal, A/B against full billboard at iso pitch −35.264° (04/52).
Contact shadow/blob + lighting tint sell ground contact; a flat sprite
with no shadow floats no matter how good the rig is.

### 16D.4 Elyra rig spec `[Proposal]`

- Source canvas: author at 2× gameplay display height minimum, feet
  origin, consistent ground line + head height across every direction/
  clip; downscale with nearest/cluster rules (04), never smooth-blur
  pixel clusters.
- Layers (back→front slots): cloak back panels, lining, scarf tails,
  back hair, legs/boots, skirt/tassets, torso/armour, bone panel, arms/
  guards/hands, scarf wraps, head/face, front hair locks, halo, ear
  units, chest gem. Every cut gets **hidden-cap overlap** painted under
  the joint (starting rule 6–10% of limb width at source res) so bends
  never open transparent holes `[Sourced S72][S73]`.
- Bones 28–38 hero: root/hips/spine/chest/neck/head, shoulder/upper/
  fore/hand ×2, thigh/shin/foot ×2, cloak columns ×3 (2 bones each),
  scarf tail ×2–3, hair locks ×3–4, skirt ×2. NPC 16–24, crowd baked.
  Mobile skeletal guidance converges on ~20–40 bones humanoid `[S72]`.
- Mesh density only where bending: cloak/scarf/hair/skirt grids with
  vertex rings across fold lines; rigid parts stay quads. Weights:
  ≤3 influences/vertex hero, ≤2 NPC, prune near-zero weights — vertex
  transform cost scales with vertices × influences `[Sourced S74]`.
- Draw order is an animated state, not a fixed tree: arm behind/in-front
  of cloak, scarf over/under pauldron, leg crossing skirt. Native route
  = discrete `z_index`/visibility keys at occlusion beats; pop hidden by
  switching during fast motion or behind cloak mass `[Sourced S75]`.
- IK: `SkeletonModification2DTwoBoneIK` exists for arms/legs but the
  modification classes are **experimental** in Godot docs — spike in
  Blazium 0.9.149 before depending on them `[Sourced S69]`. FK clips
  must read correctly with IK off (low tier / fallback), same rule as
  §16C.2. Procedural layer after clips: breathing, turn lean, dash
  squash, cloak/scarf spring lag (code springs on tip bones, §8A tuning
  spirit), hurt flash via modulate/material zone.
- Face: swap sprites (eyes/mouth/brows) on head bone, dialogue set
  larger; never mesh-deform the face at gameplay size.

### 16D.5 Directions — smoother than 8 `[Proposal]`

A 2D rig animates **within one facing**; it cannot truly rotate the
drawing. Smooth facing = more authored/baked facings + transition tricks:
- **8 directions guaranteed:** Elyra/NPC default. **16 = stretch** (not guaranteed) —
  sector step 22.5°, turn pops mostly hidden by cloak/hair mass + lean.
  **32:** bake-only hero experiment; storage/authoring doubles again for
  small visible gain at iso gameplay size. 64/continuous = 3D model or
  rendered-sprite territory, rejected for hand-authored 2D cast.
- Authoring shortcut: mirror left/right halves where design allows
  (Elyra asymmetric scarf/cloak/hair clip breaks pure mirroring — mirror
  body, hand-fix asymmetric slots), share one skeleton/clip set across
  directions when bone names + part topology match, re-pose per facing.
- Transitions: nearest-sector switch with hysteresis (no flicker on
  boundary), 80–120 ms turn lean/squash, cloak/scarf lag sells rotation;
  alpha crossfade between facings only as a short turn effect — held
  crossfades ghost double silhouettes and break pixel clusters.
- Facing is gameplay state (60): movement vector → sector; attack/aim
  facing may override locomotion facing (soft-aim, 07/25).

### 16D.6 Free tools verdict

| Tool | Verdict |
|---|---|
| **Blazium/Godot native Skeleton2D** | **Default.** Free, no runtime licence/plugin, AnimationTree reuse `[S68]` |
| Krita (already kept) | Layered part authoring + hidden caps; export layers to atlas |
| COA Tools 2 (Blender addon, GPL-3.0) | **NOT INSTALLED locally** (historical claim: installed 2026-12-28) (2.2.1, Blender 5.2.4 enable PASS) as authoring aid only `[S76]`; repo Godot importer unverified for Blazium — own converter/bake to native Skeleton2D, prove round-trip on one NPC before adopting |
| Pixelorama 1.2.5 (MIT) + LibreSprite 1.3 (GPL-2.0) | **NOT INSTALLED locally** (historical/research mention): bigger-sprite frame/tag/palette authoring + headless sheet export; Krita likewise NOT INSTALLED locally (not primary painting locally) |
| Importality 0.4.0 (MIT, editor-only) + rectpack 0.2.2 (Apache-2.0) | **NOT INSTALLED locally** (historical claim: installed 2026-12-28), not integrated: Pixelorama/LibreSprite/Krita → SpriteFrames/AnimatedSprite3D; deterministic atlas packing, we own .tres generation |
| DragonBones / LoongBones | Legacy editor, runtimes open but Godot path unproven; successor is paid cloud — **not** the free pipeline `[S77]` |
| Spine | Paid + runtime licence terms — reference craft only, rejected under free-only rule |
| Rigby2D / OpenBone (new open-source claims) | Watch/spike only: beta, no Android arm64 build — gated on device proof before any production dependence `[S78]` |
| Live2D / Rive / Synfig / OpenToonz | Rejected: proprietary/free-tier traps, no Linux/Godot runtime, or bake-only |

Installs above were Neonyne-directed 2026-12-28 (research + install
useful, licence-checked, record tools/APPS.md + Playbook 22).

### 16D.7 Mobile budgets + production order `[Proposal]`

- Live-rig characters on screen: Elyra + ≤3 named; everyone else baked
  atlas. SubViewport starting size = display height ×2, power-of-two-ish,
  update only when visible/animating (115 tick staggering).
- Per hero: ≤38 bones, ≤1,500 mesh vertices, ≤3 influences, 1 atlas
  (parts packed, trim transparent margins — transparent pixels still
  cost fill `[S74]`), ≤24 draw items before viewport composite.
- Build order: (1) layered Elyra S-facing rig + idle/walk/dash proof in
  Briarford plaza capture; (2) 8-direction set + turn test; (3) 16-dir
  A/B vs 8 at gameplay camera, Neonyne look verdict; (4) combat poses
  Dual Blades contact + hurt/death; (5) NPC template from same skeleton
  (Nia/Maren/Alba 2D assets exist as look targets); (6) bake pipeline
  for crowds. Shards stay code (70) through every step.

Gates **R2D1–R2D6 NOT RUN**: R2D1 layered-parts + hidden-cap audit (no
holes at joint extremes); R2D2 bend sweep every joint vs amplitude
budget, gameplay + dialogue framing; R2D3 in-engine Briarford capture
billboard/alpha/shadow/occlusion vs town; R2D4 8-vs-16 direction turn
test + Neonyne verdict; R2D5 device FPS/thermal live-rig Elyra + town +
6 baked enemies; R2D6 COA/importer spike round-trip or explicit reject.


## 16E. 2D animation — HD-2D rig + frame-by-frame combat (2026-12-28 research)

Owner split: **05** 2D animation method/clip set/frame maths; 04 pixel
density/cell size (256×384 Elyra cell, 04 environment-fit EF1–EF9; 128×160 superseded), 01 HD-2D
presentation in the 3D world, 25 timing/feel numbers (ms, contact frame,
hitstop), 07 combat data, 41 atlas/import, 70 shard forms. Neonyne
direction 2026-12-28: HD-2D style liked, better/bigger 2D characters,
MC 2D, crystals 2D, **start 8 directions, more later** — this supersedes
§16D.5's 16-dir-first proposal and 01 §11's 3D-shard option where they
conflict. Proposal only: no clip set built, gates A2D1–A2D6 NOT RUN.

### 16E.1 What the reference games actually do `[Sourced]`

HD-2D references do **not** bone-rig their pixel characters. Octopath
characters are redrawn 2D pixel art against 3D backgrounds; I reused
animations across skills, II bought per-skill animations + taller bodies
only after I succeeded, 0 capped recruitables at 30+ because every
character needs illustration + pixel art + abilities + effects
`[S79][S80][S81]`. DQIII spends on front-facing monsters and hides party
action behind first-person execution `[S82]`; Triangle Strategy rations
character animation, portraits carry expression, HD-2D "costs more than
you'd think" `[S83]`; Live A Live redrew sparing decisive frames and
still doubled expected movements `[S84]`; Star Ocean R re-lit inherited
sprites with a dedicated shader instead of re-animating `[S85]`; Eiyuden
proves bigger-than-Octopath sprites viable only by simplifying field
acting across 100+ characters `[S86]`. Sea of Stars (not HD-2D) is the
direction warning: 8 angles + ~60 navigation animations per character
before combat `[S87]`. No official sprite-FPS/frame-count spec was found
for any of them — exact "Octopath walks at X fps" claims are unproven.

Lesson: their economy is redrawn key poses + reused poses + whole-sprite
translation (lunge/hop/knockback) + effects/camera/light carrying motion
+ portraits for emotion + hard limits on directions/cast/visibility.
A Skeleton2D rig is **not** how Octopath does it; for Eclipsia it is a
production shortcut that must not destroy the pixel silhouette (§16E.3).

### 16E.2 Verdict: rig the body, redraw the extremes `[Proposal]`

Pure frame-by-frame Elyra at 8 directions = ~1,120 unique paintings
(lean, mirrored; §16E.5) and every timing/identity edit repaints ×5
authored facings. Pure rig = rubbery armour, smeared overlaps, no true
facing change (§16D). Hybrid, per clip:

| Clip | Method | Why |
|---|---|---|
| Idle / walk / talk / NPC ambient | Rig-only (+ face swaps) | Long screen time, low amplitude; interpolation smoothness beats drawing count |
| Dash, form switch, hurt, enemy telegraph | Rig + procedural (squash, cloak lag, flash, knockback) | Speed/effects mask interpolation; telegraph = silhouette hold, not frame count |
| Basic attack contact | Rig + 2D shard trail/arc; redraw only if capture reads weak | Basics repeat; trail is the smear (25 §4) |
| Skill / Scythe contact | Redrawn smear/contact pose (partial: arm+cloak+arc), body rigged | Contact frame keys hitstop/VFX/audio (25 §2); silhouette sells weight |
| Ultimate ×3, death | Redrawn key poses on rig body | Extreme silhouette/cloak flare/collapse exceeds joint amplitude budget (§16D.2) |

Net redrawn budget ≈40 partial poses/direction × 5 authored ≈200
attachment swaps vs 1,120 full frames. Part-swap library (discrete keys,
never mesh-deformed): hands (relaxed/open/fist/grip/damaged-robotic/
smear), faces (neutral/blink/hurt/determined/casting; back facings omit),
cloak/scarf flare poses (dash/spin/landing/ultimate), torso twist/lunge
extremes `[S88][S89]`. Rigid parts rotate; soft continuous surfaces
(cloak/scarf/hair/skirt) mesh-deform; joints need painted hidden overlap
or bends open transparent holes `[S88]`. Crystals are a separate 2D
rig/sprite layer (Neonyne: crystals 2D), never baked into body frames —
assembly/orbit/trails/form swaps stay code (70), rendered in Elyra's
viewport for exact layering unless depth vs enemies proves otherwise.

### 16E.3 Combat pose craft `[Sourced + Proposal]`

Phase order: anticipation → smear → held contact → follow-through →
recovery → overshoot/settle. Elyra: ≤1 anticipation pose, visible answer
next rendered frame (25 §1); weight lives in contact hold + recovery.
Enemies: anticipation is the telegraph — held readable silhouette
(raised weapon, widened stance, coiled body) ≥0.45 s floor `[Canon]`,
ground marker/audio only as redundant channels `[S90]`. A smear is a
distorted **drawing** replacing in-betweens (elongated form, multiples,
trail/blob), opaque in the object's own bright colours, ~30–60 ms,
connecting real arc positions, then a sharp contact pose already
displaced past the target `[S90][S91]`. Never stretch the normal arm/
cloak texture as a fake smear. Recovery uses a different arc from the
strike and must not read as idle before control returns (25 §2).
Hitstop freezes attacker+victim animation clocks on the **contact pose**
(not the smear), input buffer/UI/camera stay real-time; starting tiers
light 40–60 / medium 70–100 / heavy 130–200 ms, capped so multi-hit
shard attacks don't stutter `[S92]` (25 §5 owns final numbers).
Dead Cells precedent: pose-to-pose keys, minimal interpolation, VFX
carry movement, bake frames for shipping — cheap retiming in authoring,
simple playback at runtime `[S93]`.

### 16E.4 Timing: ms timeline, uneven holds — never flat fps

Gameplay timing is ms (25 §2); drawing rate is per-clip. Sprite
convention 8–15 drawings/s, 12 = "on twos" default, idle 2–6 / walk
4–8 / attack 3–8 unique drawings `[S94][S95]`. Decisive constraint:
Dual Blades startup 60–90 ms (25 §3) is shorter than one 12 fps hold
(83 ms) — uniform-fps playback cannot represent Eclipsia combat; contact
lands late or anticipation vanishes. Combat = key poses on an ms
timeline: anticipation ≤16.7 ms after press, smear/contact 30–50 ms at
the exact hitbox timestamp, recovery easing out. Rates: idle ~8,
walk 12 (8 drawings = 667 ms cycle; ground speed = stride ÷ cycle or
feet slide), dash 15–24-equivalent, talk 8 + face swaps, death 12 with
held tail. 24 fps judders at 60 Hz display (2.5 holds/drawing); fine
for one-shot contact sequences timed in ms, not loops. A rig keys this
natively; baked frames must preserve per-frame durations
(`SpriteFrames` relative duration ÷ fps), never flat fps `[S96]`.

### 16E.5 Frame + memory maths (planning, validate on first direction)

Unique poses/direction, lean set: locomotion/social 36 (idle4 walk8
dash5 talk4 hurt2 death8 switch5) + combat 188 (3 forms × basics/
skills/ultimate) = **224/dir; combat is 84% of the budget**. Rich set
278/dir. × directions: 8-dir mirrored (5 authored S/SE/E/NE/N) lean
**1,120**, unmirrored 1,792, 16-dir mirrored 2,016. Named NPC 110,
common enemy 220, boss 425 (mirrored). Cast multiplication kills pure
frame-by-frame: 10 enemy types = 2,200 paintings, 29 named NPCs =
3,190. Mirroring saves 37.5% (8→5) but flips Elyra's asymmetric scarf/
cloak/hair clip — accept for locomotion, hand-fix asymmetric slots on
the rig, unmirrored only for ultimate/death/talk close-ups; Neonyne
mirror verdict owed (04). Rig cost model: parts sets + 5 directional
rigs + keyframed poses retargeted across facings + ~200 redrawn partials
≈180–300 frame-equivalents vs 1,120 painted ≈4–6× cheaper, more at
larger cells; new character on same skeleton ≈15–30% of first. Texture
area ~140× less (parts atlas vs frame cells) `[S97]`.

Memory (trimmed ~50% after padding, mips ×4/3): baked lean Elyra
ASTC 6×6 ≈15.6 MiB at 256-tall cells, 35 MiB at 384, 62 MiB at 512 —
01 §11's "~4 MiB" does not survive bigger cells. At 04's proposed
128×160 [superseded → 256×384] hero cell it falls to ~6 MiB, so **cell size (04) decides
whether baked Elyra is resident-viable; authoring volume (1,120
paintings) is the cost either way**. Rigged parts atlas ≤2 MiB even at
512 lossless — hero can afford lossless/ASTC 4×4 palette-exact; ASTC
8×8 on character alpha presumed guilty, ETC2 never for characters (41).
Proposed resident caps: Elyra ≤16 MiB, enemy type ≤4 MiB, NPC ≤2 MiB.
Verify Blazium 0.9.149 exposes ASTC block-size control before budgeting
6×6; if absent, baked sets pay 4×4 rates (2.25×) `[Verify]`.

### 16E.6 Godot implementation shape `[Proposal]`

- Elyra (+ ≤3 named on screen): live hybrid rig in `SubViewport` →
  `Sprite3D` fixed-Y billboard, alpha-scissor, contact blob (01/§16D.3).
  One `AnimationPlayer` keys bones **and** discrete part-swap/frame
  tracks (update mode Discrete — continuous tries to blend non-existent
  frames) plus method/VFX/audio sync `[S98]`.
- NPCs/enemies: same rig authored once, baked pose-to-pose to atlas,
  `AnimatedSprite3D` + `SpriteFrames` with per-frame durations;
  `AnimationPlayer` drives combat sync (hitbox/telegraph/flash) `[S96][S98]`.
- Each direction = own part set/pose library sharing bone names, pivots,
  timing, clip structure; a rig cannot rotate a drawing into a new
  facing. Sector switch with hysteresis, preserve clip phase, feet
  pivot constant (§16D.5).
- Risks to prototype first: viewport alpha sorting vs roofs/props,
  pixel shimmer from rotating/deforming parts at phone size (mesh deform
  warps the pixel grid under nearest filtering `[S99]`), diagonal cloak
  cost, live-Elyra vs baked-enemy style match, fill-rate of large
  transparent viewports over the 3D town.

Gates **A2D1–A2D6 NOT RUN**: A2D1 one-direction (S) Elyra rig idle/walk/
dash + Dual contact capture in Briarford at gameplay camera; A2D2 8-dir
turn + mirror-asymmetry Neonyne verdict; A2D3 combat ms-timeline proof
(contact pose timestamp = hitbox, hitstop tiers, telegraph ≥0.45 s);
A2D4 redrawn-pose set (ultimate/death/smear) vs rig-only A/B capture;
A2D5 atlas/resident-memory audit vs caps + Blazium ASTC block check;
A2D6 POCO device FPS/thermal live Elyra + 6 baked enemies + town.


## Sources

- [S1] Blender rigging: Rigify, weights and game export (DEF bones, 4 influences, single-hierarchy/B-Bone measurements): https://voyager.so/blog/blender-rigging
- [S2] Rigging in Blender for games (enable Rigify, automatic weights, weight painting): https://cada-edu.com/guides/rigging-in-blender-how-to-rig-a-character-for-games?hs_amp=true
- [S3] Godot documentation — Using AnimationTree (blend spaces, root motion, deterministic blending, T-pose preference): https://docs.godotengine.org/en/4.4/tutorials/animation/animation_tree.html
- [S4] Blender 5.2 LTS Manual — glTF 2.0 exporter (deform bones only, bone influences, reset pose): https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html
- [S5] Rigging overview (max 4 influences, weights sum to 1): https://github.com/roble3/cc-blender-skill/blob/HEAD/knowledge/10-rigging/00-overview.md
- [S6] Blender rigging from scratch (weight cleanup sequence, data transfer for accessories): https://docs.mint.gg/guides/blender-rigging-from-scratch-armatures-ik-fk-switches-and-bone-constraints-guide
- [S7] Retopology in Blender (joint loop counts): https://quickpoly.com/blog/retopology-in-blender-turn-a-dense-sculpt-into-a-game-ready-mesh
- [S8] Godot 4 AnimationPlayer from Blender GLB (NLA/actions, leaf bones off, import FPS): https://bitsoulhosting.com/marketplace/blog/godot-4-animationplayer-skeletal-animation-blender-glb-workflow
- [S9] Cloth simulation for game characters (bake to bones, pin group, proxy collision): https://bitsoulhosting.com/marketplace/blog/cloth-simulation-game-characters-blender-unity-unreal-godot
- [S10] Cape/chain/tail bone counts and weight rules: https://gameslash.app/en/item/ai-3d-model-to-game-character-claude-blender-12-steps
- [S11] Blender Manual — Rigify basic usage (metarig types, generate, 1 unit = 1 m, regeneration): https://docs.blender.org/manual/ja/3.0/addons/rigging/rigify/basics.html
- [S12] AI character to game-ready model (Rigify prep, weight bleed cleanup, deform-only export): https://getimgai.org/blog/turn-ai-character-art-into-game-ready-3d-models
- [S13] Godot documentation — Importing 3D scenes (glTF, facing, loop token, shape-key warning): https://docs.godotengine.org/en/4.1/tutorials/assets_pipeline/importing_scenes.html
- [S14] Animation timing/frame budgets (anticipation, strike, recovery, loop seams): https://skillmd.com/skills/kyh/animation
- [S15] Sprite animation presets (walk/run/dash/attack/hurt phase vocabulary): https://github.com/yuki001/game-dev-skills/blob/HEAD/skills/game-image-generation-rules/references/sprite-sheet/sprite-animation-presets.md
- [S16] Blender to Godot export checklist (Actions mode, +Y Up, compression off, loop naming): https://app.cinevva.com/guides/blender-to-godot-export-checklist
- [S17] Blender–Godot glTF export reference (sampling, what doesn't export): https://github.com/buckster123/hermes-vr-devkit/blob/HEAD/skills/blender-godot-pipeline/references/gltf-export.md
- [S19] Godot documentation — Retargeting 3D Skeletons (BoneMap, Rest Fixer, remove tracks; 4.0 page, verify against Blazium): https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/retargeting_3d_skeletons.html
- [S20] Godot documentation — SkeletonProfile (humanoid profile bone counts): https://docs.godotengine.org/en/4.1/classes/class_skeletonprofile.html
- [S21] Godot documentation — ResourceImporterScene (animation FPS, remove immutable tracks, trimming): https://docs.godotengine.org/en/4.4/classes/class_resourceimporterscene.html
- [S22] Godot documentation — SkeletonModifier3D (post-animation modification, influence): https://docs.godotengine.org/en/4.4/classes/class_skeletonmodifier3d.html
- [S23] Blazium documentation — SpringBoneSimulator3D (stiffness/drag/gravity, colliders, unscaled warning; docs version ≠ 0.9.149, verify): https://docs.blazium.app/classes/class_springbonesimulator3d.html
- [S24] Hades art direction/pipeline analysis (two base models, portrait authority, frame volume): https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- [S25] Hades II real-time 3D transition (turn/lean blending, smoother transitions): https://www.digipen.edu/showcase/news/hades-2-graphic-programmer
- [S26] Genshin Impact extracted-asset analysis, one character (rig/clip scale; low certainty, third-party): https://github.com/4163/faruzan-assets
- [S27] Animation LOD systems (update rates, bone LOD tiers, significance): https://mocaponline.com/blogs/mocap-news/animation-lod-performance-guide
- [S28] Mobile game animation constraints (bone/influence targets, skinning cost): https://mocaponline.com/blogs/mocap-news/mobile-game-animation-guide
- [S29] Unity Manual — Modeling Characters for Optimal Performance (dated; ~30-bone mobile guidance): https://docs.unity.cn/520/Documentation/Manual/ModelingOptimizedCharacters.html
- [S30] Unreal Engine — Intro to Animation Retargeting (shared skeleton requirement, translation scaling): https://www.unrealengine.com/blog/intro-to-animation-retargeting-in-ue4
- [S31] VRM SpringBone physics system (verlet chains, colliders, parameter model): https://deepwiki.com/vrm-c/vrm.dev/4.3-springbone-physics-system
- [S32] Skeletal animation compression across engines (Godot track reduction/compression claims; low certainty, verify): https://bitsoulhosting.com/marketplace/blog/skeletal-animation-compression-unity-unreal-godot
- [S33] Animation principles for games / silhouette readability: https://rigmatik.com/blog/animation-principles-for-games · https://www.creatuneagency.com/en/blog/character-silhouette-and-readability/
- [S34] Timing and spacing rules (read-hold): https://pixeli.pebbly.space/knowledge/rules/40-timing-and-spacing
- [S35] Walk cycle key poses / walk-and-run: https://cada-edu.com/guides/walk-cycle-animation-key-poses-frames-and-looping-for-games · https://pixeli.pebbly.space/knowledge/rules/42-walk-and-run
- [S36] Godot 4 AnimationTree character guide (crossfade times): https://bitsoulhosting.com/marketplace/blog/godot-4-animationtree-character-animation-guide
- [S37] Godot AnimationMixer (callback modes): https://docs.godotengine.org/en/4.3/classes/class_animationmixer.html
- [S38] Physics-driven lean: https://docs.vulkan.org/tutorial/latest/Advanced_glTF/Procedural_Animation_IK/06_physics_driven_lean.html
- [S39] Hair/cloth physics (damping): https://spritestudio.app/docs/workflows/hair-and-cloth-physics
- [S40] Godot import configuration (loop, settings): https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html
- [S41] Telegraphing enemy attacks (wind-up fairness): https://andradepsa.github.io/dragonfly-game/articles/telegraphing-enemy-attacks-windup-animation-audio-cues-fairness/
- [S42] Blocking→spline→polish workflow: https://cgiacademyhub.com/blog/animacion-3d-blocking-spline-polish
- [S43] Mixamo licence (royalty-free commercial): https://community.adobe.com/mixamo-694
- [S44] CMU mocap database licence: https://mocap.cs.cmu.edu/
- [S45] Motion QA method: https://skillmd.com/skills/arhen/motion-film-qa
- [S46] Crowd animation performance (forum): https://forum.godotengine.org/t/performance-of-crowds-of-animated-rigged-characters-in-3d/130409/4
- [S47] Blender Manual — Rigify rig features (IK/FK blend, snapping, space switching, poles, stretch): https://docs.blender.org/manual/uk/4.1/addons/rigging/rigify/rig_features.html
- [S48] Character rigging basics (FK spine standard, spline-IK film overkill): https://mocaponline.com/blogs/mocap-news/character-rigging-basics-guide
- [S49] Skeleton/twist-bone setup (parallel twist bones, ~half rotation): https://locomotion.pablopx.com/docs/skeletons.html
- [S50] Godot forum — bone scale inheritance vs Blender: https://forum.godotengine.org/t/scaling-issue-in-3d-project/149181
- [S51] Azri rig extras (foot roll/bank/toe controls): https://www.gameanim.com/book/tutorials/azri-rig-extras/
- [S52] Blender Studio — drivers/custom properties for IK/FK switching: https://studio.blender.org/training/blender-fundamentals-45-lts/blender_4-5_lts_rigging_drivers/
- [S53] Blender rigging + weights guide (joint placement, hinge loops, twist gradients, quadruped budgets): https://skillmd.com/skills/anthonyhanba-boop/blender-rigging-weights
- [S54] Animation/rigging fundamentals (glTF LBS, Preserve Volume/DQS does not export): https://www.zachsimms.com/3d/fundamentals/animation-rigging/
- [S55] Godot MeshInstance3D (blend shape values): https://docs.godotengine.org/en/4.3/classes/class_meshinstance3d.html
- [S56] Blend shapes glossary (morphs apply before skinning, rest-space deltas): https://www.npcmotion.com/glossary/blend-shapes
- [S57] Blender Manual — Corrective Smooth / delta mush (modifier, not exportable): https://docs.blender.org/manual/vi/2.92/modeling/modifiers/deform/corrective_smooth.html
- [S58] Blender Studio — rig with shape keys (posed sculpt → corrective delta): https://studio.blender.org/blog/rig-with-shape-keys-like-never-before/
- [S59] Blender Manual — weight paint editing (mirror/transfer rules): https://docs.blender.org/manual/en/3.6/sculpt_paint/weight_paint/editing.html
- [S60] Auto-rigging tools survey (Rigify creature metarigs, Mixamo/AccuRIG/Auto-Rig Pro verdicts): https://vibegamer.io/blog/ai-auto-rigging-3d-characters
- [S61] Godot TwoBoneIK3D / FABRIK3D class docs: https://docs.godotengine.org/en/stable/classes/class_twoboneik3d.html · https://docs.godotengine.org/en/4.6/classes/class_fabrik3d.html
- [S62] Godot 4.6 IK/procedural animation overview (CCDIK/FABRIK/SplineIK additions): https://www.strayspark.studio/blog/godot-46-inverse-kinematics-procedural-animation
- [S63] Blender Manual — Rigify metarigs (sub-rig recombination): https://docs.blender.org/manual/en/4.0/addons/rigging/rigify/metarigs.html
- [S64] Responsive game animation: player owns timeline, cancel windows, root vs in-place, IK correction: https://falcon.so/resources/game-design/game-animation
- [S65] Responsiveness beats fidelity — cancel windows/control-return, commitment as design dial: http://adventuresincausality.com/principles/GDC-L1-ANIM-0002/
- [S66] Godot AnimationTree architecture: state machine modes, BlendSpace1D speed, OneShot upper-body, root-motion extraction: https://github.com/jacobelder/jakes-skills/blob/HEAD/game-development/references/animation-trees.md
- [S67] Character skinning techniques: LBS volume loss/candy-wrap, DQS, corrective/PSD fixes: https://game-ace.com/blog/game-character-skinning/
- [S79] Octopath II HD-2D interview (2D pixel characters, 3D backgrounds, camera/Sequencer): https://www.unrealengine.com/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style
- [S80] Octopath II taller bodies, per-skill animations vs I reuse: https://www.nintendolife.com/news/2022/10/octopath-traveler-ii-devs-aimed-to-make-its-hd-2d-visuals-picture-perfect
- [S81] Octopath 0 recruitable cap tied to per-character production: https://www.square-enix-games.com/en_EU/news/interview-octopath-traveler-0-developers-talk-town-building-ultimate-techniques-more
- [S82] DQIII HD-2D battle presentation / monster animation spend: https://www.nintendolife.com/reviews/nintendo-switch/dragon-quest-iii-hd-2d-remake
- [S83] Triangle Strategy HD-2D cost/proportion limits: https://www.nintendolife.com/news/2022/05/triangle-strategy-producers-talk-hd-2d-and-why-other-devs-havent-used-it
- [S84] Live A Live sparing frames, doubled movements: https://www.polygon.com/23278977/live-a-live-hd-2d-remake-square-enix-jrpg · https://nintendoeverything.com/live-a-live-dev-on-how-long-the-remake-has-been-in-the-works/
- [S85] Star Ocean R preserved sprites + pixel shader: https://www.inverse.com/gaming/star-ocean-second-story-r-interview-developers-square-enix
- [S86] Eiyuden bigger sprites, simple field acting, portraits: https://www.gamerbraves.com/eiyuden-chronicle-hundred-heroes-review-echoing-classic-marred-with-flaws/
- [S87] Sea of Stars 8 angles, ~60 navigation animations/character: https://www.nintendolife.com/features/i-dont-want-to-copy-paying-homage-to-childhood-rpgs-with-sea-of-stars
- [S88] 2D part separation, rigid vs mesh-deform, hidden overlap: https://quivo.in/blog/spine-2d-part-separation
- [S89] Slot/attachment swaps inside skeletal rigs: https://en.esotericsoftware.com/forum/d/17719-best-practices-for-character-art
- [S90] Attack phases, smears, contact/recovery craft: https://pixeli.pebbly.space/knowledge/rules/44-attacks-and-impacts
- [S91] Pixel motion smears: https://skillmd.com/skills/2meterscale/pixel-motion-smears.md
- [S92] Hitstop tiers, per-actor freeze, buffer during freeze: https://gamedesignerx.com/blog/hit-feedback-in-frames-designing-impact-with-hit-stop-shake-and-knockback
- [S93] Dead Cells pose-to-pose authoring, baked sprite shipping: https://fxrnd.tistory.com/106
- [S94] Sprite fps conventions 8–15, 12 default: https://smarttoolkit.app/blog/understanding-sprite-animation
- [S95] Walk/attack unique-drawing ranges: https://spriteforge.live/blog/how-many-frames-walk-cycle
- [S96] Godot SpriteFrames per-frame duration / AnimatedSprite3D: https://docs.godotengine.org/en/4.1/classes/class_spriteframes.html · https://docs.godotengine.org/en/4.3/classes/class_animatedsprite3d.html
- [S97] Skeletal vs sprite-sheet size/cost comparisons: https://esotericsoftware.com/spine-demos · https://boneloom.com/guides/skeletal-vs-sprites
- [S98] Godot AnimationPlayer discrete frame tracks vs AnimatedSprite: https://spriteworkbench.com/guides/godot-animatedsprite-vs-animationplayer/ · https://spriteworkbench.com/guides/godot-animation-from-images/
- [S99] Pixel cutout rig grid-warp risk: https://github.com/haingt-dev/godot-pixel-cutout-rig/blob/HEAD/docs/WHY-CUTOUT-RIG.md
- Internal: [02](02-blender-character.md), [12](12-blender-3d-modeling-deep.md), [15](15-vfx.md), [25](25-animation-combat-feel.md), [31](31-character-design.md), [41](41-asset-pipeline-import-validation.md), [44](44-how-to-research-game-dev.md), [47](47-ambient-npc-town-life-companion.md), [61](61-enemy-creature-roster-design.md), [70-elyra-shard-forms-production.md](70-elyra-shard-forms-production.md) (new), [BOUNDARIES](BOUNDARIES.md), tools/blender.md, tools/blender-addons.md. Canon/master directive win on conflict.
