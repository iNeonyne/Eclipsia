# 08 — Rig / Animation Artist (Eclipsia)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).
> **Companion topics (61–120):** 61, 67, 70, 86, 100, 106, 110, 120 (HD-2D sprite directions/animation; 3D rig only where a topic owner requires it).
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> Role definition for HD-2D cast sprite animation (256×384, 8-dir
> guaranteed / 16 stretch) plus 3D isometric Blender (Rigify) →
> Godot/Blazium rig work only where a topic owner requires it. Companion workflow: `../05-rig-animation.md`
> (Elyra numbers/export steps live there; this file defines *who owns what*).
> **Canon flag:** the master directive (`MASTER_AGENT_INSTRUCTIONS.md`, canon
> §35) still says pure 2D isometric pixel art and "do not convert to 3D".
> This role only activates if/when Neonyne explicitly adopts the 3D-iso
> direction; until then it is research/planning, not a licence to rebuild.

## 1. Purpose

Make characters and creatures move believably and read clearly from the
isometric gameplay camera: build the control rig animators pose in Blender,
the clean deform skeleton Godot actually receives, the skin weights between
them, and the animation clips (locomotion, combat, reactions) that gameplay
blends in a state machine. The core insight of the role: **the rig you
animate is not the skeleton you export** — managing that difference without
losing the pose is the job.

Success looks like: Elyra idles, runs, dashes and attacks with weight, no
foot sliding, no cloak clipping, no stretched mesh in engine, and every clip
blends in/out without pops at gameplay zoom on a phone.

## 2. Responsibilities

**Owns**
- Rig design: metarig choice/fitting (Rigify Basic Human vs Human), extra
  chains (cloak grid, scarf tails, hair, halo/ear-unit attachment bones),
  IK/FK setup, constraints, control naming/layers.
- Skinning: weight painting, ≤4 influences/vertex, normalize, deformation
  tests at joint extremes; corrective shape keys only where weights can't win.
- Export skeleton: single-root hierarchy of deform (DEF) bones only,
  B-Bones off, rest pose correct, bone names stable across re-exports
  (Godot blends/retargets by bone path/name — renaming breaks clips).
- Animation clips: blocking → spline → polish; loops, root-motion vs
  in-place tagging, stride-speed data, contact frames, anticipation/
  follow-through, secondary motion (cloak/scarf/hair).
- Clip library + naming + state-machine contract with gameplay programming:
  states, transitions, blend times, interrupt rules, additive layers.
- Godot-side setup spec: `Skeleton3D`, `AnimationPlayer`/`AnimationTree`,
  BoneMap/`SkeletonProfileHumanoid` if sharing clips, attachment points
  (hands, halo, shard orbit origin — shards themselves are VFX, not skinned).
- Animation budgets: bone count, clip count/length, keyframe density.

**Does not own**
- Mesh topology (modelling — but this role specifies joint loops and rejects
  meshes that can't deform), textures, combat *design* numbers (damage,
  telegraph timing floors — canon §32: telegraph ≥0.45 s), gameplay code.
- Identity verdicts: Elyra's look is Neonyne's; motion *feel* verdicts that
  need device/playtest proof are not self-certified (makers never self-QC
  proof claims).

## 3. Inputs

| Input | From | Must contain |
|---|---|---|
| Finished mesh | Character modelling | A-pose, slight elbow/knee bend, facing −Y, feet at origin, metres, transforms applied, joint loops (≥3 elbow/knee, 4 shoulder), separate objects: body, hair, cloak, scarf, halo, ear units |
| Animation list | Game design/combat | States + priority: idle, walk, run, dash, attacks per shard form, hurt, death, cast/interact; which are loops, which interruptible |
| Gameplay timings | Combat design | Startup/active/recovery frames, telegraph floor, dash distance/duration, move speeds (for stride match) |
| Camera | Level/tech | Iso angle + zoom; poses are judged in this camera, not front view |
| Reference | Research | ≥3 reference games for substantial work; video reference for weight/timing |
| Budgets | Performance | Bone/clip budgets for mobile skinning cost |

Reject meshes with unapplied transforms, duplicate vertices, intersecting
geometry where auto-weights must solve (Rigify auto-weights fail/garbage on
intersecting parts), or missing joint loops — rigging cannot fix topology.

## 4. Outputs

- Blender source: metarig + generated Rigify rig + actions, versioned;
  regeneration must not destroy hand-painted weights (document the method).
- Exported GLB per character: deform bones only, baked/stashed actions,
  +Y-up, no Draco compression (Godot can't open it), rest pose preserved.
- Clip manifest: name (`elyra_run_loop`, `elyra_attack_dualblades_01`),
  frames/fps (author 30 fps; Godot import FPS must match), loop flag
  (`loop`/`cycle` in action name sets Godot loop), root-motion or in-place,
  stride length + matched move speed, contact frames, blend-in/out times.
- Godot scene setup notes: AnimationTree states/transitions, BoneMap if
  retargeting, attachment bone names for weapons/VFX.
- Review captures: turntable + gameplay-camera playblasts of each clip in
  the real renderer (internal inspection mandatory; to Neonyne only on ask).

## 5. Workflow

1. **Inspect mesh** — scale, orientation, loops, separate parts; pose-test
   concept: which joints must reach which extremes for combat?
2. **Fit metarig** — spine/leg/arm chains inside the mesh at real joints,
   slight bends telling Rigify fold direction; add Elyra chains (cloak
   4×4 grid start, 2 scarf chains ×4, hair 0–6 bones) to the metarig so
   they regenerate with the rig; delete unused bones (face/breast/fingers
   decision recorded — switching later means re-weighting).
3. **Generate + bind** — Generate Rig, parent with automatic weights as a
   *starting point only*; rigid parts (halo, ear units, mechanical glove/
   boot shells) get 100% single-bone weights, no smooth blending.
4. **Weight polish** — pose extremes (arms up, deep crouch, twist ±180°
   worst joint), fix candy-wrapper collapse, volume loss, cloak/scarf
   intersections; Clean → Limit Total 4 → Normalize All, in that order.
5. **Animation plan** — clip map vs gameplay states before keyframing:
   entry/exit poses that blend, interrupt points, root-motion policy
   (in-place locomotion driven by code; root motion only where exact
   distance matters, e.g. dash/roll — decided per clip, tagged in manifest).
6. **Block** — key poses + breakdowns in stepped mode; judge silhouette and
   timing in the iso camera at gameplay scale; anticipation, overshoot,
   holds placed deliberately. Combat: telegraph pose must read ≥0.45 s.
7. **Spline + polish** — smooth curves, arcs, overlapping action (cloak/
   scarf/hair lag the body), foot contacts locked (no skating), settles;
   stride length measured and matched to code move speed
   (`speed = stride × cycles/sec`) or playback scale set from it.
8. **Export** — stash every action to NLA (only active/stashed actions
   export), Export Deformation Bones Only, single-root game skeleton,
   B-Bones off (curved B-Bones displaced vertices up to ~21 mm vs Blender
   pose in testing; single-root copy re-imported within ~0.4 mm), bake
   constraints to keys, GLB into Godot.
9. **In-engine validation** — Skeleton3D/AnimationPlayer import, BoneMap
   check (no red/magenta unmapped bones if retargeting), AnimationTree
   blends, play every transition, check clipping vs ground/props, foot
   slide at real move speed, performance with max on-screen characters
   (canon: ≤6 enemies / ≤3 telegraphs).
10. **Document + hand off** — manifest, known compromises, re-export recipe.

## 6. Checklist

**Rig**
- [ ] Metarig fitted in metres, −Y front, feet at origin, transforms applied
- [ ] Extra chains (cloak/scarf/hair/attachments) regenerate with the rig
- [ ] Weights: ≤4 influences, sum 1.0, no unweighted islands, rigid parts 100%
- [ ] Extreme-pose test passed (twist, crouch, arms overhead, dash lean)
- [ ] Export skeleton: deform only, one root, B-Bones off, stable bone names

**Animation**
- [ ] Every clip in manifest: loop/root-motion tag, fps, stride/speed, blends
- [ ] Blocking approved in iso camera before polish (silhouette reads small)
- [ ] Feet contact-locked; no skating at matched speed; loops seamless
- [ ] Entry/exit poses blend with neighbours; interrupt points defined
- [ ] Secondary motion lags, never leads; cloak/scarf don't clip body/ground
- [ ] Combat telegraphs ≥0.45 s and readable from behind/above, not just front

**Export/engine**
- [ ] Actions stashed to NLA; loop naming correct; GLB, +Y up, no Draco
- [ ] Re-import pose matches Blender (spot-check joints, not just rest pose)
- [ ] AnimationTree transitions play without pops; attachments follow bones
- [ ] Bone/clip count within mobile budget; tested with full enemy count

## 7. Handoffs

- **← Modelling:** mesh + loop spec compliance; returns deformation defects
  with pose screenshots (topology fixes belong to modelling).
- **← Combat/design:** state list, timings, telegraph/dash specs; returns
  clips whose timing *is* the spec — design changes mean re-blocking, not
  just playback-speed hacks.
- **→ Gameplay programming:** clip manifest + state/transition/blend contract,
  root-motion tags, attachment bone names, event frames (hit frame, footstep,
  shard-assemble moment) as data, not tribal knowledge.
- **→ VFX:** shard orbit/assemble timing hooks, dash trail start/end frames,
  hurt/death beats; shards are never skinned to the body.
- **→ Level:** capsule height, step/ledge expectations, slope behaviour
  (foot IK only if budget allows — authored FK must read correctly without it).
- **→ QA/performance:** bone counts, clip inventory, worst-case scene recipe.
- **→ Coordinator/Neonyne:** digest entry; device/playtest feel verdicts
  flagged as NOT RUN until actually proven on device.

## 8. QC gates

| Gate | Pass condition | Fail example |
|---|---|---|
| Deformation | No collapse/clipping at pose extremes | Elbow candy-wrapper, cloak through legs |
| Export fidelity | Engine pose = Blender pose; one root, deform only | Control bones exported; mesh stretches in Godot |
| Readability | Action reads in iso camera at phone size, all facings | Attack only readable from front |
| Contacts | No foot slide; loops seamless; ground contact kept | Run cycle skating at code speed |
| Blending | All state transitions pop-free; interrupts work | Idle→attack snap |
| Timing | Telegraph ≥0.45 s; hit frames match design data | Pretty clip, wrong startup frames |
| Budget | Bones/clips within mobile skinning budget | 246-bone Rigify rig shipped raw |

## 9. Anti-patterns

- Exporting the full Rigify control rig (hundreds of bones, multiple
  hierarchies) instead of a single-root deform skeleton.
- Trusting automatic weights as final; weighting intersecting geometry and
  blaming the rig.
- Animating in front view for an isometric game; polishing detail before
  blocking reads at gameplay scale.
- Root motion fighting code-driven movement (rubber-banding), or in-place
  clips run at unmatched speed (skating).
- Renaming bones/actions casually after gameplay code references them.
- ~~One clip per direction (8/16-direction sprite thinking)~~
  [SUPERSEDED anti-pattern — removed for the HD-2D cast 2026-12-28]:
  Elyra/NPCs are detailed 2D sprites (256×384) and direction sets are
  required work — 8 directions guaranteed / 16 stretch, one consistent
  cell/baseline/pivot per direction (05/120). This anti-pattern survives
  only for genuinely 3D-rigged town/creature assets where a topic owner
  requires a rig; there the mesh turns and direction is a camera/aim
  question.
- Paid auto-riggers/Mixamo dependency as the pipeline foundation (free-only
  rule; account/service risk) — reference study is fine, dependency is not.
- Cloth simulation shipped as simulation on mobile instead of baked to bones.
- Self-certifying "feels good" without device/playtest proof.

## 10. Eclipsia specifics

- **Elyra:** tattered black cloak + purple scarf = the secondary-motion
  signature; white bob follow-through without scarf clipping; gold halo/ear
  units rigid; mechanical gloves/boots segmented shells. Human-look/robot-
  parts-at-low-health variant is still awaiting Neonyne verdict — don't rig
  for it unasked.
- **Shard weapons (canon §32):** Dual Blades / Sword / Scythe are flying
  white shards visibly assembling — no hilt, no solid weapon mesh skinned to
  the hand. Animation must sell assembly/dispersal beats and pass the
  freeze-frame countable-shards test; each form 3 skills + ultimate
  (self-damage, never below 1 HP) needs distinct silhouette per form.
- **Cast sharing:** 29 named characters + enemies — one humanoid skeleton
  standard + BoneMap retargeting where proportions allow; creatures
  (dragons, corrupted beasts) get bespoke rigs, budgeted separately.
  Nia/Maren etc. reuse locomotion; hero clips stay Elyra-only.
- **Combat readability:** ≤6 enemies, ≤3 telegraphs, soft auto-aim, 200 ms
  input buffer — animations must cancel/blend within buffer-friendly windows
  and telegraphs must read over the player's own cloak/shard motion.
- **Mobile:** skinning cost scales with bones × characters; keep exported
  skeletons lean (~40 deform bones Basic Human + Elyra chains), author at
  30 fps, test on POCO X6 Pro-class hardware before claiming performance.

## 11. Sources

- Rigify → game export measured study (DEF bones, B-Bone displacement, 4-weight limit): https://voyager.so/blog/blender-rigging
- Blender→Godot character pipeline lessons (deform-only export, rigid parts): https://dredyson.com/my-how-to-build-a-3d-character-journey-what-i-learned-after-6-months-of-rigging-modeling-and-animating-a-robot-from-scratch-in-blender-and-godot-a-complete-real-world-case-study-with-prov/
- Mixamo/Rigify into Godot (game-friendly DEF hierarchy, export settings): https://griestopf.github.io/Visual3/topic_03_rigify_mixamo/index.html
- Blender→Godot 4 GLB checklist (NLA stash, loop naming, +Y up, no Draco): https://app.cinevva.com/guides/blender-to-godot-export-checklist
- Rigify to Godot steps + BoneMap/SkeletonProfileHumanoid: https://cosindra.ai/compare/godot-auto-rigging
- Blender rig to engines compared (deform-only switches, rest pose): https://cosindra.ai/blog/blender-rig-to-unreal-unity-godot
- Godot docs, importing 3D scenes (glTF recommended, −Y front convention): https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html
- Game animation workflow (blocking/spline/polish, root vs in-place, state machines): https://cada-edu.com/guides/animation
- Animation systems checklist (IK/FK layering, blending, budgets): https://github.com/rondorkerin/gamestack/blob/HEAD/plugins/gamestack/skills/animation-systems/CHECKLIST.md
- Studio animation pipeline (clip map, transitions, validation): https://kelvarisstudios.com/studio-animation-3d/
- Isometric direction/readability notes (silhouette at small size, anchor point): https://gridwright.store/blog/isometric-character-animation-pixel-art
- Internal: `../05-rig-animation.md`, master directive canon §32/§35.
