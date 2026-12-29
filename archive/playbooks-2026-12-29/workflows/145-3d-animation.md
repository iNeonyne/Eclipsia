# 145 — 3D Animation: Clips, Locomotion, Combat, Secondary & QC

> Locks: **3D detailed anime (user 2026-12-29; supersedes HD-2D/toon; BOUNDARIES PB-D1–PB-D15, PB-D1 amended 2026-12-29)**, RED telegraphs, Unity URP proof, Android-only. Data as of 2026-12-29, web-researched; re-verify tool claims before use (136).
> Owner: 3D clip authoring/retarget/export/Blazium playback QC; rig/weights = 144, mesh = 138/140/142/143, texture = 141, combat timing/feel = 07/25, motion ledger = 135, art review = 126. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. MC merged candidate stopped by user; no mob/character 3D models until user says.** Animation production/integration/device NOT RUN; user's look verdict decides feel/identity.
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

Animation is where a candidate becomes a character — or exposes
every mesh/rig shortcut. A clip is done (100%) only with named
checks no-FAIL (loop, foot contact, root, clip manifest, import,
state transitions) + maker conformance packet (126; no
independent art-QC gate, PB-D14) + integrated + user's look/feel
verdict. A playing clip is never shown as done.

## 1. Gates and lane rules (hard)

1. **No animation before mesh + rig lock.** Retopo/UV/texture
   order per 141/144; weights built on a changing mesh are
   rework. Bend test (144) passes before clip production.
2. **No mob/character 3D models until user says** (2026-12-29).
   This Playbook is preparation only; MC candidate is stopped.
   Do not start NPC/enemy/MC animation production on spec.
3. **One clip, one action, one name.** Blender action = engine
   clip. Never `Action.001`, never one mega-timeline sliced by
   frame numbers in code.
4. **In-place vs root motion decided per clip before authoring**
   (§5). Mixing by accident = moonwalk / runaway character.
5. **M2 = meshes only** (user 2026-12-29): no textures, no
   characters/mobs, no send/show below 90% QC/reviews =
   ≥90% applicable items + zero hard failures (foot skate,
   loop pop, wrong identity/feel, user rejection cannot be
   averaged away). 90% is a send threshold, not PASS/done.
6. **Game size + phone first.** Judge at gameplay camera/size
   on device-class frame budget, not Blender close-up. Detail
   invisible at game size is cut, not polished.

## 2. Clip set — Chapter 1 minimum

Author in this order; each tier gates the next:

| Tier | Clips | Notes |
|---|---|---|
| A locomotion | idle (A regal / B ready / C gentle), walk, run, dash, turn-in-place | Elyra idle arc A→C locked; dash is gameplay verb (07) |
| B combat | attack chain (dual blades parked — no weapons in current MC presentation), hurt, death, ultimate | Weapon clips only when user re-approves weapons; timing windows from 07/25, never invented in Blender |
| C interaction | talk/idle variants, sit, meal, pickup, door, shrine/pray | Chapter 1 beats: sanctuary, Briarford meal/close |
| D secondary | hair/scarf/skirt follow-through (§7) | Layered, never baked into A–C until approved |
| E face | blink, expression shape-key clips (143) | Basis flat-neutral; softening arc |

NPC/enemy sets are **not** in scope until user lifts the
no-character-models rule; when lifted, shared humanoid clip
library first, per-character variants only where identity reads.

## 3. Blender authoring

- **Pose-to-pose, key poses first:** contact / down / passing /
  up for walk; anticipation / strike / follow-through / settle
  for combat. Breakdowns after extremes read; polish last.
- **Loops close exactly:** first and last pose identical, clip
  range excludes the duplicated end frame (key frame N+1 as
  copy of 1, range ends at N) or the loop stutters.
- **Frame rate fixed project-wide** (30 fps authoring default;
  record in clip manifest). FPS mismatch plays at wrong speed
  with no error — silent defect.
- **Curves, not just keys:** Graph Editor pass on hips/root
  (no linear pops), feet (planted = flat, no drift), head
  (counter-rotation). Stepped preview to check poses, spline
  for final.
- **Silhouette at game size:** extremes must read from gameplay
  camera; if the pose needs a close-up to read, it fails.
- **NLA for review, actions for export:** stack strips to
  preview blends in Blender; engine blending is AnimationTree's
  job (§8), not baked NLA.
- **No Blender MCP** (user 2026-12-29). Blender CLI/scripts or
  GUI only.

## 4. Locomotion specifics

- Walk cycle: 4 key poses/leg, second half mirrored half-cycle
  offset. Stride length × cadence = ground speed; record both
  in manifest so code speed matches feet (anti-skate contract).
- Run: flight phase, forward lean, arm swing up; not a sped-up
  walk. Dash: anticipation crouch → burst → settle; distance
  and duration from combat design (07), root or code-driven
  per §5 decision.
- Turns: turn-in-place clips or code rotation + lean; never
  rotate a walk cycle and call it a turn at game size.
- Starts/stops: idle↔walk/run transition clips or blend times
  tuned in AnimationTree; foot pop at transitions is a FAIL.
- 8-direction movement: one forward set + character rotation
  (3D), **not** 8 authored direction sets (that was HD-2D).
  Strafe/backpedal clips only if combat design requires them.

## 5. Root motion vs in-place

| | In-place | Root motion |
|---|---|---|
| Moves character | Code/capsule | Root bone delta |
| Feet | Skate if code speed ≠ stride×cadence | Planted by construction |
| Control | Responsive, predictable, netcode/AI friendly | Authored distance/turns, harder to interrupt |
| Use for | Idle/walk/run loops (default) | Dash, attack lunges, knockback, death, cutscene moves |

Rules: default locomotion **in-place** with manifest ground
speed; root motion only where authored displacement *is* the
feel. Root bone at origin/floor, separate from hips (144).
Blazium: set root motion track, read delta via AnimationTree
API, apply through physics body — never let visual root and
capsule diverge. Record per-clip choice in manifest; a clip
with unrecorded root behaviour fails QC.

## 6. Mixamo / library retarget

- Mixamo: free with Adobe ID; clips on Mixamo skeleton, no
  game root bone by default. Verify licence terms at download
  time and record source/licence/date in manifest (136).
- Routes, cheapest first: (1) upload own character so
  proportions match; (2) manual FBX import — fix 0.01 scale
  and `mixamorig:` prefix once, stack actions; (3) retarget
  in Blender (free Rokoko plugin; Auto-Rig Pro Remap is paid —
  approval required); (4) Blazium/Godot import retarget with
  BoneMap + SkeletonProfileHumanoid, import as AnimationLibrary.
- Addons age fast: Adobe's Blender add-on targets old Blender;
  community Mixamo Rig / root-motion extensions list limited
  Blender versions — **re-verify compatibility with installed
  Blender before relying**; manual import always works.
- Retarget QC: rest pose match (T vs A), foot contact after
  transfer, hand/prop sockets, spine twist, no scale drift.
  Library motion is a starting point: re-time/re-pose to
  Elyra's arc (regal stillness ≠ generic idle bounce).
- CC0 libraries (e.g. Quaternius Universal Animation Library)
  are alternatives; same licence-record rule.

## 7. Secondary motion — hair, scarf, skirt

- Bone chains (144) + spring/verlet follow-through, **not**
  full cloth sim on phone. Hair clumps (142), scarf tails,
  skirt panels each get short chains (2–4 bones).
- Reactive motion (lag, settle, sway) = springs; story beats
  (cape flare on landing, hair whip reveal) = hand-keyed.
- Tune stiffness/damping per chain: hair light/fast, scarf
  heavy/slow, skirt heaviest. Buzzing = stiffness too high;
  helmet read = chains missing or over-damped.
- Colliders: simple capsule/sphere proxies (head, torso,
  thighs) so chains don't clip body; clipping at game size
  is a FAIL, micro-clipping in close-up is noted, not chased.
- Deterministic bake option: bake secondary into clips for
  cutscenes/hero moments; runtime springs for gameplay.
  Record which per clip.
- Halo: rigid, parented to head with lag only if approved;
  broken segmented halo must not deform.

## 8. Blazium import & playback

- Export GLB: +Y up, apply transforms, deformation bones
  only, actions/NLA strips as named clips, root motion per
  §5. One skeleton, clips as AnimationLibrary where shared.
- AnimationTree: StateMachine for states (idle/walk/run/dash/
  attack/hurt/death), BlendSpace1D for speed, OneShot for
  attacks/hurt over locomotion, blend filters for upper-body
  layers. Transitions: immediate vs at-end vs crossfade —
  chosen per pair, recorded.
- Code drives parameters (speed, state) from gameplay truth;
  animation never decides gameplay timing — hit windows,
  cancel windows, i-frames live in combat data (07/25) and
  clips are authored to match.
- Events: footstep/hit/VFX markers as animation method/call
  tracks or code timers — one system, recorded, not both.
- Import QC in-engine screenshot/video at gameplay camera;
  Blender preview alone never passes a clip.

## 9. Mobile budgets (provisional, device proof replaces)

- Bones: hero ≤ 80 incl. secondary chains; NPC/enemy ≤ 50
  (when authorised). Fewer is better; every bone is skinning
  cost per vertex influence (≤4 influences, glTF default).
- Clips: hero set ≤ 40 clips Chapter 1; keyframe reduction/
  curve simplification on export, error-checked visually.
- Update rate: full-rate hero/near, reduced/distance-culled
  far NPCs; AnimationTree process mode set deliberately.
- No per-frame allocations in animation code; pooled state
  objects (115/118).
- Budgets are proposals until device FPS proof; stricter
  number wins interim (BOUNDARIES tie-break 3).

## 10. QC gates

Per clip, all must pass or clip is candidate only:

1. Loop closes, no pop (locomotion/idle).
2. Feet planted, no skate at manifest ground speed.
3. Root behaviour matches manifest (§5).
4. Silhouette reads at game size/camera.
5. Secondary chains settle, no buzz, no body clipping.
6. Transitions to/from neighbours pop-free.
7. Import: clip names, skeleton, scale, facing correct in
   Blazium; in-engine capture attached.
8. Timing matches combat/design data where applicable.
9. Licence/source recorded for any library motion.
10. User look/feel verdict.

Fail examples: moonwalk, T-pose flash on transition, hair
helmet, scarf through torso, attack that reads as dance,
idle bounce breaking Elyra's regal stillness.

## 11. Manifest & handoff

Every clip ships with manifest row: name, tier, frames/fps,
loop?, root mode, ground speed, source (authored/Mixamo/CC0 +
licence), skeleton version, secondary mode (spring/baked),
design timing ref, QC status, user verdict. Motion ledger
(135) is the record; no manifest = not done.

## Sources (2026-12-29, re-verify before use)

- Godot AnimationTree docs: https://docs.godotengine.org/en/latest/tutorials/animation/animation_tree.html
- Blender game rig/walk/export: https://mekaigames.com/devlog/blender-rig-animate-game-character
- Blender→Godot GLB workflow: https://bitsoulhosting.com/marketplace/blog/blender-to-godot-4-glb-export-workflow-guide
- Mixamo→Blender routes/versions: https://app.cinevva.com/guides/mixamo-to-blender-2026
- Mixamo retarget alternatives: https://tools.belchamber.us/articles/blender/mixamo-retargeting-and-alternatives/
- Secondary motion springs: https://www.masterallarts.com/learn/threejs-from-zero/s3-05-procedural-animation/
