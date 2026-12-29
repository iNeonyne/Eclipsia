# 144 — Character Rigs & Bones: Skeleton, Weights, Cloth/Hair Chains, Retarget & QC

> Locks: **3D detailed anime (user 2026-12-29; supersedes HD-2D/toon; BOUNDARIES PB-D1–PB-D15, PB-D1 amended 2026-12-29)**, RED telegraphs, Unity URP proof, Android-only. Data as of 2026-12-29, web-researched; re-verify tool claims before use (136).
> Owner: 3D character rig/bones/weights/secondary-motion route + QC; mesh = 138/142/143, part split = 140, texture/UV = 141, 2D rig/animation = 05, combat feel = 25, Blender craft = 12. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. MC merged candidate only, MC work stopped after merge (user 2026-12-29); rig NOT RUN.** No weapons now; no mob/character 3D models until user says.
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

A rig is the skeleton inside the mesh: bones at the joints,
weights saying how much each bone moves each vertex, controls
for posing, and secondary chains for hair/cloth. Rig quality
is invisible in a still and obvious in motion — candy-wrapper
elbows, collapsing shoulders, skirt through legs. This
Playbook is the route and the gates; it authorizes no rig
production by itself.

Done (100%) = mesh-pass + user look verdict first, named rig
checks no-FAIL (bone list/counts, weights, bend test, export
audit, in-engine + device proof) + maker conformance packet
(126; no independent art-QC gate, PB-D14) + integrated +
user verdict. A rigged candidate is never shown as done.

## 1. Order of work (hard)

1. **Mesh lock before rig.** Concept → A-pose ref → mesh →
   review/fix → user look verdict → retopo/decimate → UV →
   texture (141) → rig → animate → game. Texture before rig
   is the default because UV seams/islands are easier to judge
   unposed and painters need the final surface; rigging a mesh
   that later changes shape invalidates weights. Exception:
   a throwaway bend-test rig on a copy to prove topology
   deforms, labelled proof-only, never the production rig.
2. **MC stopped.** Elyra merged candidate (hair/face/hips
   fixes merged, no weapons) is parked until user restarts MC
   work. Do not rig, retopo, UV or texture her on momentum.
3. **No weapons now** (user 2026-12-29): daggers parked as
   separate parts. Rig hands empty/relaxed; add hand sockets
   (§4) so weapons can attach later without re-rigging.
4. **M2 = meshes only, no characters** (user 2026-12-29):
   M2 makes Chapter 1 building/vegetation/terrain/prop
   meshes, no textures, no send/show below 90% QC/reviews
   (≥90% applicable items + zero hard failures; 90% is a send
   threshold, not PASS). No mob/NPC/character 3D models —
   by either Muse — until user says. Rigging is Lane A work
   when restarted.
5. **One rig owner.** Skin weights are a continuous field
   across joints; never split weight painting across parallel
   lanes by body region (140). Parallel lanes may prepare
   bone-chain specs, bend-test poses and QC scripts.
6. **Blender CLI, no Blender MCP** (user ban 2026-12-29).
   Marmor rigging is unproven locally (joints exist on paper,
   no skinned-character proof): Blender is the rig finisher.

## 2. Elyra rig locks

- Adult woman, short white bob (142), crimson eyes (143),
  detailed broken segmented halo approved candidate, purple
  scarf, black fighting dress, no centre front panel,
  gloves, thigh boots, bare upper arms, robo subtle.
- **Just 3 short blue spine cores, upper-back only, back
  view only** (supersedes older 8-orb wording). Cores/bezel
  are rigid parts: 100% weight to nearest spine/chest bone,
  never bending, never visible front/side in any pose —
  bend test must check twist poses for core leak.
- Halo is a rigid separate part parented to head with a
  small offset; it must not intersect hair in nod/tilt poses.
  Optional slow bob is animation, not physics.
- Scarf tails, skirt panels and hair clumps get bone chains
  (§6); they must not clip legs/body in run/dash poses.
- No floating crystals in idle. No ear units, no chest core.
- Expression arc flat-neutral → soft human: Basis shape is
  neutral; softening via shape keys (143), not bone rig.
  Face bones optional and late; shape keys first for games.

## 3. Bones — naming, hierarchy, counts, placement

### 3.1 Naming (freeze before first weight)

- ASCII, unique, no spaces. Side suffix `.L` / `.R` in
  Blender (mirror tools and Rigify depend on it); export
  mapping to engine names is a table, not a rename by hand.
- Prefix by layer: `DEF-` deforming (only these export),
  `MCH-` mechanism, `ORG-` metarig copy, controls unprefixed
  or `CTRL-`. **Never weight vertices to control/MCH bones.**
- Secondary chains: `hair_<clump>_01..`, `scarf_tail_l_01..`,
  `skirt_<panel>_01..`, numbered root→tip.
- Sockets: `socket_hand.L/R`, `socket_back`, `socket_head`
  (empty bones, no weights).
- Keep a bone manifest in the candidate README: name, parent,
  layer, deform yes/no, chain, purpose. Renaming after
  weights/animation exist is a breaking change — version it.

### 3.2 Hierarchy (humanoid core)

```
root (origin, no weights, root motion)
└ hips
  ├ spine → chest → upper_chest → neck → head
  │   ├ shoulder.L → upper_arm.L → forearm.L → hand.L → fingers
  │   ├ shoulder.R → upper_arm.R → forearm.R → hand.R → fingers
  │   ├ hair chains (parent: head)
  │   ├ scarf chains (parent: upper_chest/neck)
  │   └ socket_head / halo offset (parent: head)
  ├ thigh.L → shin.L → foot.L → toe.L
  ├ thigh.R → shin.R → foot.R → toe.R
  └ skirt chains (parent: hips)
```

- Spine 3–5 bones, neck 1–2. Twist bones on upper arm and
  forearm prevent candy-wrapping on rotation.
- Godot/Blazium retarget profile (SkeletonProfileHumanoid)
  has 56 bones, 17 required (hips, spine, head, shoulder/
  upper/lower arm/hand, upper/lower leg/foot per side).
  Name/map to it if borrowed clips are ever used; A-pose
  rigs need Fix Silhouette at import or borrowed clips hold
  arms at the wrong angle. Verify in Blazium, not from docs.
- Root at origin, feet at z=0 in Blender (Y-up on glTF
  export), facing −Y in Blender / +Z in glTF, scale 1,
  rotation 0, transforms applied before skinning.
  Non-uniform bone scale animation breaks engines — banned.

### 3.3 Counts (provisional mobile budgets, device proof owed)

| Character tier | Deform bones | Notes |
|---|---|---|
| Hero (Elyra) | ≤ 80 total incl. hair/cloth chains | Core ~35–45 with fingers; chains share the rest |
| Story NPC | ≤ 60 | Fewer fingers/chains |
| Ambient NPC / enemy | ≤ 45 | Mitten hands OK at game size |
| Crowd/background | ≤ 30 | No fingers, no chains |

- Fingers cost 15 bones per hand full set; hero only, and
  only if hands read at game camera. Otherwise 3-bone
  mitten (thumb + two finger groups).
- Every deform bone is per-frame CPU/GPU skinning cost on
  phone; count is a budget, not a target. Stricter wins
  until device proof (BOUNDARIES provisional numbers).
- Influences: **≤4 bones per vertex**, normalized, weights
  <0.01 removed. Godot default skinning cuts beyond 4, so
  authoring 8 silently changes deformation in-engine.

### 3.4 Placement

- Joints sit at the **pivot of rotation inside the volume**,
  not on the surface: hip pivot inside pelvis, shoulder at
  ball centre, elbow/knee on the hinge axis.
- Slight natural bend at elbow (back) and knee (forward) in
  rest pose so IK solves the right way.
- A-pose 30–45° rest deforms shoulders better than T-pose
  for anime proportions; pick one rest pose project-wide
  and record it — retargeting depends on it.
- Bone roll: consistent axis down each chain (Blender
  recalculate roll), mirrored L/R. Bad roll = twisted
  deformation that weight painting cannot fix.
- Hair chain roots inside the scalp volume, scarf roots
  under the cowl wrap, skirt roots at waistband — roots
  buried so rotation never opens a visible gap.

## 4. Build routes

| Route | Use | Risk |
|---|---|---|
| A. Rigify (Blender, free, built-in) | Hero/NPC humanoid: fit Basic Human metarig, generate, skin, export DEF-only game skeleton | Full rig ~246 bones with controls; must strip to deform skeleton for export; face rig off for games, shape keys instead |
| B. Hand-built armature | Simple/ambient/enemy, full control of count/names | Slow; IK/FK + constraints by hand |
| C. Mixamo auto-rig (Adobe, free w/ Adobe ID) | Fast proof, borrowed mocap clips, NPC/enemy base | Humanoid biped only; one connected mesh works best (detached parts fail); no custom chains/face; FBX round-trip; raw files must not be redistributed — compiled game use royalty-free per Adobe FAQ, re-verify before shipping |
| D. Generator rigs (Tripo etc.) | Proof only | Credit cost needs user approval; weights/topology usually need Blender cleanup; free-plan licence limits |
| E. Marmor joints | Not proven | No skinned-character proof locally; do not plan production on it |

Recommended: **Rigify → DEF game skeleton** for Elyra when
MC restarts; Mixamo only as animation reference/proof or
ambient base after licence re-check. Ready-made agent skill
found online: `blender-character-rigging` (Rigify metarig,
DEF/MCH/control layers, heat + proxy skinning fallback,
weight rules, deformation stress tests) — reference only,
vet licence/source before adopting any of it (129).

Skinning: automatic (heat) weights first; on non-manifold/
kitbashed/AI meshes heat fails silently leaving unweighted
verts — check for zero-weight vertices explicitly, use
proxy/voxel transfer or manual assignment for rigid parts
(eyes, brows, halo, cores, boot plates = 100% one bone).

## 5. Weight painting rules

- Smooth falloff across joints: ~50/50 at the joint line,
  fading over 1–2 edge loops. Hard cut = crease; too wide
  = rubber limbs. Topology must have loops at joints
  (retopo before rig, §1) — weights cannot save bad loops.
- Elbow/knee: outer side weighted to upper bone longer to
  keep volume; helper/corrective bone or corrective shape
  key for sharp bends (dash crouch, kneel).
- Shoulder: blend clavicle + upper arm + chest; test arms
  overhead. Armpit is the classic failure — check first.
- Hips: front crease tight, back/glutes soft. Skirt panels
  weighted to skirt chains, not thighs, or they glue to legs.
- Head rigid above jawline (100% head), neck blends smooth.
  Hair cap rigid to head; clumps blend into chains (§6).
- Paint one side, mirror with flipped group names, then
  fix intentional asymmetry. Paint with the joint bent —
  rest-pose painting hides the defects.
- Normalize + limit to 4 influences as the last step of
  every session; save a weights-only backup before cleanup.

## 6. Cloth & hair bone chains (secondary motion)

Clothes do not move by themselves: skirt/scarf/hair motion
comes from bone chains + spring/jiggle simulation or
hand-keyed follow-through, layered on body animation.

- Chain per moving part: hair clump groups (not every
  clump — group by silhouette: fringe, side locks, back
  bob), scarf front tail, scarf back tails, skirt side/
  back panels. 2–4 bones per chain is enough at game size;
  more bones = more cost, rarely more read.
- Weights fade root→tip (root stiff, tip free). Chain root
  parented to head/chest/hips per §3.2.
- Simulation: spring-bone style (stiffness, damping,
  gravity, angle limits) with capsule colliders on thighs/
  shins/head/shoulders so panels stay off the body.
  Blazium/Godot has no built-in spring-bone system assumed
  — options are a small custom solver, an addon (vet +
  device proof), or **baking** secondary motion to
  keyframes per clip. Baking is safest for mobile and
  export; live sim is prettier and riskier. Decide by
  proof slice, not preference.
- Hand-key hero beats (landing flare, reveal whip);
  physics/spring for reactive settle. Combine: keyed
  swoosh + simulated settle.
- Elyra specifics: bob is short — hair motion subtle, side
  locks must not eat the face; scarf tails long — main
  secondary read, must clear spine cores and skirt; skirt
  panels side/back only, centre slit must stay open in
  run/dash (no panel glued across legs).
- FAIL signs: chains through body, panel gaps flying apart,
  infinite jiggle (damping too low), hair through halo,
  scarf through cores. Angle limits + colliders before
  more bones.

## 7. Mixamo / retargeting

- Borrowed clips only retarget cleanly when bone names +
  rest pose agree. Routes: Godot BoneMap +
  SkeletonProfileHumanoid at import (Rest Fixer, Fix
  Silhouette for A-pose), or retarget in Blender onto the
  production rig and bake.
- Mixamo upload: FBX/OBJ/ZIP, bipedal humanoid, markers
  chin/wrists/elbows/knees/groin; download FBX binary,
  with skin first clip, without skin after, in-place for
  game root motion. Dense meshes decimate first.
- Mocap clips are reference, not final animation: anime
  proportions + game feel (25) need keyframe cleanup,
  holds and exaggeration. Idle A/B/C poses are approved
  direction; clips must hit them, not replace them.
- Licence: re-read Adobe Mixamo FAQ before any commercial
  ship; never redistribute raw Mixamo FBX/asset packs.
  Record source/licence per clip in the motion ledger (135).

## 8. Bend test & QC gates

No rig passes on a rest-pose screenshot. Bend test sheet,
same renderer/camera, grey + wire and textured when ready:

1. Arms: T/A rest, overhead, forward punch, elbow full
   bend, wrist twist, shoulder shrug.
2. Legs: knee full bend, kneel, split stride, toe point,
   hip rotation.
3. Spine: bend forward/back, twist L/R (spine-core leak
   check), side bend, head nod/tilt/turn (halo/hair check).
4. Game poses: idle A/B/C, run cycle extremes, dash crouch,
   hurt flinch, meal sit (Chapter 1 close).
5. Secondary: run stop (scarf/skirt settle), spin (hair),
   dash (tails trail, no body clip).

Numeric checks: bone count vs §3.3, influences ≤4,
normalized weights, zero unweighted verts, no weights on
control/MCH/socket bones, rest pose/scale/origin audit,
export audit (one skeleton, DEF bones only, glTF metres
Y-up, textures embedded per 141), in-engine import +
AnimationPlayer/Tree proof, device FPS with full cast
count. PASS/FAIL/NOT RUN per item; NOT RUN needs owner +
unblock condition. Independent code QC for scripts/tools;
look/motion verdict is the user's (PB-D14).

## 9. Mobile budgets & performance

- Skinning cost scales with verts × influences × characters
  on screen. Hero LOD0 30–36k tris (decimate test) with
  ≤80 bones is the provisional ceiling; ambient/enemy far
  lower. LOD1/2 may drop chains/fingers entirely.
- Animation compression, clip count and bone count are
  size budget (124): bake at 30 fps, keyframe reduction on
  export, no per-frame keys on static bones.
- Secondary sim, if live, budgets per character and turns
  off beyond a distance/count threshold. Baked chains cost
  only bones.
- Proof on the user's 12 GB phone class, optimize/stream,
  no hard RAM cap; emulator/headless is partial proof only.

## 10. Sources (web research 2026-12-29, re-verify per 136)

- blender-character-rigging skill (Rigify/DEF layers/weight
  rules/stress tests): https://www.skillopedia.ai/skills/blender-character-rigging
- Blender rigging guide (Rigify, auto weights, game export):
  https://voyager.so/blog/blender-rigging
- Godot 4 humanoid BoneMap / SkeletonProfileHumanoid:
  https://cosindra.ai/guides/rig-character-for-godot
- Godot character import checklist (4 influences, metres):
  https://playermotion.games/game-ready-lab/guides/godot-character-import-checklist
- Mixamo licence/use summaries (verify Adobe FAQ directly):
  https://www.omnikit3d.com/blog/is-mixamo-free
- Cloth/hair bone dynamics (chains, colliders, settings):
  https://docs.sparcles.dev/latest/manual/animation/bone-dynamics/
- Jiggle/spring secondary motion + bake:
  https://doc.thirdrez.com/docs/kinetiq-engine/physics/jiggle-bones

## 11. Checklist (copy into ticket)

- [ ] Mesh-pass + user look verdict recorded; MC/mob restart
      explicitly approved by user
- [ ] Retopo loops at joints; decimate/LOD targets set
- [ ] UV/texture done or bend-test-only label applied (141)
- [ ] Rest pose, facing, origin, scale frozen + recorded
- [ ] Bone manifest: names/layers/hierarchy/count vs budget
- [ ] Joints at pivots, rolls consistent, L/R mirrored
- [ ] Sockets placed (hands/back/head); no weapons attached
- [ ] Skinning: heat/proxy, zero unweighted verts checked
- [ ] Weights: ≤4 influences, normalized, rigid parts 100%
- [ ] Hair/scarf/skirt chains + colliders/limits; bake vs
      live-sim decision recorded
- [ ] Bend test sheet PASS (arms/legs/spine/game/secondary)
- [ ] Spine cores back-only in twist; halo clears hair
- [ ] Export audit: DEF only, one skeleton, glTF audit
- [ ] In-engine proof + device FPS; user motion verdict
