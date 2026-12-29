# 60 — Character Controller, Physics & Collision (3D Movement System)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 60 — Character Controller, Physics & Collision (3D Movement System). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D24–D28 audit sync (2026-12-28):** controller/collision assumes idle **0 floating crystals** (D24), D25 identity (no ear/chest core, blue spine core back, purple scarf <15% — visual only, no collision), and Dual short pure-crystal daggers as a separate combat-only layer, idle hidden, Sword/Scythe paused (D26): no shard orbit/assembly/per-shard bodies or sweeps in live Ch1. Physics cost is read under D27 (no hard RAM cap; 12 GB class first, residency guides = WARN debt). D28: doors/gates/fences are local geometry only — no enclosing border/wall ring, sealed gates are walk-around-able `sealed_by_story` interactables, and streaming handoff is proximity-only regardless of story flags.

> Summary: 0. Core verdict (read this first); 1. Snapshot (2026-12-28, HEAD 6dff073; re-verify before quoting —…; 2. Decision questions + kill thresholds; 3. Controller architecture; 4. Collision layers/masks LAW; 5. Movement; 6. Dash collision; 7. Hitbox / hurtbox separation; 8. Enemy / NPC bodies: separation, stacking, never-block; 9. Doors, platforms, props, drops, volumes; 10. Reference games — adopt / adapt / reject; 11. Physics tick, interpolation, cost, engine choice; 12. Determinism, save positions, streaming handoff, respawn; 13. Debug visualisation + greybox test arena; 14. QC gates PHY1–PHY16 — all NOT RUN; 15. Anti-pattern ban list (instant review flags); 16. Checklist (ticket-ready); 17. Open decisions; 18. Sources.

**Gate ownership:** owner = 60 playbook maker; checker = independent agent for code/technical proof (maker ≠ checker), user look verdict for art (no art-QC gate); every gate measurable (count/threshold/capture/device rung) with evidence path, else **NOT RUN** with unblock condition. Budgets = BOUNDARIES.md pointer.
**Status:** candidate · **Date:** 2026-12-28 (header gate date) · **Chapter 1 first, not ready, Gate 1A 0/2, device NOT
RUN** (verify current in `../studio/STATUS.md`). Nothing in this file is device proof. **Boundary:** 60 **owns** the character controller,
physics bodies, collision layers/masks, movement collision (slopes/stairs/dash/doors/ platforms),
hitbox/hurtbox *collision mechanics*, separation/push rules, physics tick/interpolation for actors,
and the greybox physics test arena. 60 does **not** own: camera ([01](01-godot-3d-isometric.md)/
[50](50-isometric-game-design.md)), combat rules/telegraph timing ([07](07-combat-design.md)), enemy
AI/nav decisions ([17](17-enemy-ai.md)), feel/juice/frame data ([25](25-animation-combat-feel.md)),
code architecture ([40](40-coding-gdscript-architecture-testing-optimization.md)), terrain
production ([53](53-terrain-ground-roads-water.md)), interiors/occlusion
([43](43-interiors-roof-occlusion-transitions.md)), interaction prompts
([42](42-interaction-system-interactables.md)), balance numbers ([48](48-game-balance.md)),
NPC/companion behaviour ([47](47-ambient-npc-town-life-companion.md)), save/streaming
([20](20-save-streaming.md)), engine facts in general ([28](28-engine-blazium-godot-deep.md)). Where
those files own a number, this file summarises in ≤5 lines and links; it never re-specifies it.
**How to use:** read §0 verdict + §3 layer law before building any actor or level collision; use §13
arena + §14 gates (PHY1–PHY16) as the ticket checklist for the 3D controller spike; treat every
`[Proposal]` number as a starting value to validate in the arena, then on device. **Labels** (per
[44](44-how-to-research-game-dev.md)): `[Sourced]` cited source · `[Observed]` our own
measurement/build state · `[Inference]` reasoning, chain shown · `[Proposal]` Eclipsia rule/budget
to validate · `[Canon]` Neonyne/studio-adopted truth · `[Unknown]` explicitly not known. `[P]` in
the brief = `[Proposal]` here. Certainty is downgraded for indirectness: upstream Godot docs are a
strong prior for Blazium 0.9.149 (Godot 4.8-line fork), never proof — every load-bearing engine
claim below carries a Blazium verify spike (§11.4, PHY1).

**Canon locks this file must not contradict** `[Canon]`: mobile-only Android, landscape, floating
left joystick, soft auto-aim, dash, input buffer 200 ms; Elyra never slowed/pushed/blocked by NPCs,
NPC RVO avoidance only ≤8 walkers (47); combat caps ≤6 enemies, ≤3 major telegraphs, telegraph floor
0.45 s, boss phases 66/33 (07); idle 0 floating crystals (D24), Dual pure-crystal daggers separate combat layer / Sword/Scythe paused (D26), ultimate damages
Elyra with HP floor 1; camera pitch RECORDED −35.264°/yaw 45° (50 §2),
fixed rotation (50/01); 60 FPS design target, 90/120 gated opt-in; draw/tris budgets in BOUNDARIES.md (pointer only). Free tools only; no
signup/spend/publish.

---

## 0. Core verdict (read this first)

1. **One kinematic controller family for every actor** `[Proposal]`: Elyra, enemies, NPCs and Nia
   are all `CharacterBody3D` + one capsule + a separate `Visual` child, moved only in
   `_physics_process()` via `move_and_slide()`. No `RigidBody3D` actors, ever. Rigid bodies are
   quarantined to a short list of pushable props/debris (§9.3). This is the single decision that
   makes dash, knockback, separation and streaming deterministic enough to test headless.
2. **Grounded motion mode, always** `[Proposal]`: `MOTION_MODE_GROUNDED`, `up_direction =
   Vector3.UP`, for every walker including flying-ish enemies (they fake hover in the visual, §3.3).
   Floating mode is banned for actors — it deletes floor/slope/snap semantics the whole height-band
   design (50/53) depends on.
3. **Stairs are ramps, not steps** `[Proposal]`: visual steps + one invisible ramp collider is the
   Chapter 1 law. Godot 4 has no built-in step-up `[Sourced S6/S7]`; scripted step-up is allowed only
   as a curb-height (≤0.25 m) assist with strict guards (§5.4), never as the way a staircase works.
   Separation-ray hacks are banned (§15).
4. **Dash cannot tunnel through walls if we never teleport it** `[Inference]`: `move_and_slide()`
   sweeps the capsule along the tick's motion, so a dash resolved tick-by-tick collides and slides;
   the real tunnelling risks are discrete `Area3D` overlaps, fast `RigidBody3D` props/projectiles,
   and scripted teleports (step-up, warp, respawn). §6 does the per-tick maths and assigns each risk
   a sweep/query fix. There is no CCD toggle for `CharacterBody3D` to hide behind.
5. **Hit detection is separated from body collision** `[Proposal]`: capsules decide *blocking*;
   `Area3D` hitbox/hurtbox pairs on dedicated layers decide *damage*; telegraph strikes are timed
   shape queries, not persistent damaging areas (40 §4.7, adopted here as law §7). One hit per
   target per activation, enforced by an activation ID set.
6. **Elyra is never blocked by people** `[Canon/Proposal]`: NPC/Nia bodies are simply not in Elyra's
   collision mask. Ghost pass-through + sidestep acting (47) beats soft-push beats hard collision,
   which is rejected. Enemies are the opposite: they block and are blocked, but separation steering
   — not capsule shoving — prevents stacking (§8).
7. **Physics engine: verify, then lock, before tuning** `[Proposal]`: the project currently sets no
   `3d/physics_engine`, so it runs the default `[Observed §1]`. 28 recommends Jolt for a 4.8-line
   project; 60 agrees *conditionally* — Jolt only after the PHY1 spike proves Blazium 0.9.149 parity
   on Android for our exact feature set (CharacterBody slide, Area-vs-static, shape queries,
   margins). Tuning movement before this lock is tuning twice.
8. **60 TPS + physics interpolation ON** `[Canon-adjacent/Proposal]`: already set in `project.godot`
   `[Observed]`. Do not raise tick rate to fix dash feel or tunnelling; fix the sweep/query instead
   (§11). 120 TPS doubles physics+logic CPU against an 8.33 ms budget (28).

**Stopping rule** `[Proposal, per 44]`: this playbook stops at a testable controller contract +
arena + gates. It does not tune final speeds (25/48 own feel/balance), does not design encounters
(07/17), and does not claim any number works on a phone until PHY14/PHY15 run.

---

## 1. Snapshot (2026-12-28, HEAD 6dff073; re-verify before quoting — dirty worktree differs)

`[Observed]` read-only from HEAD files (dirty worktree ignored);
nothing was run for this update, so every PHY gate stays NOT RUN —
existence of code is not physics proof, and no PASS is claimed.

- `scenes/main.tscn` is a real 3D main scene (Node3D + `scripts/main_3d.gd` + `scripts/combat3d/player_proto.gd`, WorldEnvironment, DirectionalLight3D, CameraRig/Camera3D). The old "bare Node3D stub / no 3D controller" audit is superseded.
- A 3D controller exists: `player_proto.gd` (`Combat3DPlayerProto extends CharacterBody3D`, 489 lines) with iso movement, dash i-frames, 200 ms input buffer and `move_and_slide()`. Note its `MOVE_SPEED := 5.2` differs from locked 4.5 m/s (PB-D8) — a defect to reconcile, not a new lock. HD-2D visual controller also exists (`scripts/hd2d/elyra_hd2d_controller.gd`, AnimatedSprite3D body + weapon layer (pre-D24/D26 shard layer in existing code = non-conforming prototype, not a lock)).
- `project.godot` at HEAD: `physics_ticks_per_second=60`, `physics_interpolation=true`, `max_physics_steps_per_frame=8`, `run/max_fps=60`, landscape, `gl_compatibility` both keys. No `[layer_names]` / `3d/physics_engine` line was found by grep — layer law and engine selection remain to be proven/locked (PHY1/PHY2 NOT RUN).
- Legacy 2D scripts still exist in tree (`scripts/elyra.gd` etc.); they are not the 3D controller truth and their pixel speeds are not numbers to copy.
- Test files exist (`game/tests/gdscript/test_*.gd`, 64 files at HEAD); no test run is evidenced here. **3D physics proof is NOT RUN**: no arena/device/parity result is claimed. Every gate in §14 starts NOT RUN.

`[Inference]` Porting rule unchanged: keep state machines, buffer, cooldowns, telegraph timing and Dual-dagger combat-layer logic (D26; 12-shard form logic is paused/spec-ready only); prove every body, shape, layer and movement integration in 3D metres against §14.

## 2. Decision questions + kill thresholds

> Namespace: local decisions in this file are **60-Q<n>** (renamed from this file's former local PB-D<n> labels, Playbook cycle 3); **PB-D<n>** alone always means the BOUNDARIES locks PB-D1–PB-D15.

Per 44: decision, comparator, outcome and kill threshold written before prototyping. Each maps to a
gate in §14.

| # | Decision question | Comparator | Kill / flip threshold |
|---|---|---|---|
| 60-Q1 | Jolt vs GodotPhysics in Blazium 0.9.149? | Same arena scene, both engines, headless + Android | Flip to GodotPhysics if Jolt fails any PHY1 case (slide, snap, Area-static, cast_motion) or costs >10% more physics ms in PHY14 profile. Lock before tuning either way. |
| 60-Q2 | Ramp colliders vs scripted step-up for stairs? | Arena stair flight, both | Step-up dies if it pops/jitters visibly at 60 TPS + interpolation, or fails diagonal/corner entry once in 20 runs. Ramps are default; step-up must *earn* existence. |
| 60-Q3 | Dash through enemies: pass, slide, or stop? | Arena dash lanes vs 1/3/6 enemy capsules | Proposal: pass through enemy *bodies* during i-frames, never through world. Flip if playtest reads it as cheating through crowds or breaks encounter gating (07 decides, 60 implements). |
| 60-Q4 | Enemy-enemy blocking: hard capsules vs separation only? | 6-enemy surround test | Hard blocking dies if stacking/jitter appears or Elyra gets capsule-trapped; separation-only dies if enemies visibly overlap >0.15 m sustained. |
| 60-Q5 | Capsule radius: 0.30 / 0.35 / 0.40 m? | Doorway 1.2 m, alley, stair width tests (01 grid) | Smallest radius that still reads as body-true on phone wins; kill any radius that snags corners or lets Elyra clip visual walls. |
| 60-Q6 | Hit resolution: Area3D pairs vs shape queries at strike tick? | Melee arc + enemy-projectile cases (no live shard projectiles, D24/D26) | Areas die for any attack whose active window <2 ticks or speed >8 m/s (discrete-overlap miss, §7.2); queries die if cost exceeds §11.3 budget. Expect hybrid. |
| 60-Q7 | Moving platforms / elevators in Ch1 at all? | Scope cost vs Briarford design (06/43) | Default NO for Ch1 (§9.2). Any platform must justify itself against a ramp/door alternative. |
| 60-Q8 | Pushable RigidBody props in Ch1? | 3-crate push test on device | Default NO (§9.3). Flip only with a designed puzzle/verb that needs it and PHY14 headroom. |

Open decisions needing Neonyne/studio are collected in §17; 60-Q3 and 60-Q7/60-Q8 scope calls are
studio/Neonyne-visible, the rest are engineering spikes.

---

## 3. Controller architecture

### 3.1 Body types — the whole cast, one family `[Proposal]`

| Actor | Body | Shape | Motion mode | Notes |
|---|---|---|---|---|
| Elyra | `CharacterBody3D` | Capsule r0.35 h1.7 (60-Q5) | Grounded | Visual child rotates; capsule never does |
| Enemy (standard) | `CharacterBody3D` | Capsule r0.35–0.50 by archetype | Grounded | Boss r0.55–0.70; height ≥1.6 even if visual crouches |
| NPC (named/ambient) | `CharacterBody3D` | Capsule r0.32 h1.7 | Grounded | Not in Elyra's mask (§8.2); may be maskless vs each other |
| Nia (companion) | `CharacterBody3D` | Capsule r0.30 h1.5 | Grounded | Ghost vs Elyra always (47 §9.3); breadcrumb follower |
| Door / gate leaf | `AnimatableBody3D` | Box | — | `sync_to_physics=true`; §9.1 |
| Moving platform (if ever) | `AnimatableBody3D` | Box | — | §9.2; Ch1 default none |
| Pushable prop (if ever) | `RigidBody3D` | Box/capsule | — | §9.3; Ch1 default none |
| World static | `StaticBody3D` | Boxes/convex; concave only terrain/architecture | — | Simple shapes; no trimesh stairs/doorways (01) |
| Hitbox / hurtbox / trigger | `Area3D` | Capsule/box/cylinder per §7 | — | Detect only; never block |
| Dual dagger visual (combat only) | `Node3D` (no body) | — | — | Separate layer, idle hidden (D26); hit via Dual hitbox/query, never per-dagger body (§7.3) |
| Projectile (enemy) | `Area3D` + swept query, or query-only | Sphere r0.15–0.25 | — | §7.3; never RigidBody |

`[Sourced]` `CharacterBody3D` is the script-moved kinematic body: not affected by physics forces,
affects bodies in its path, with `move_and_slide()` wall/slope handling and `move_and_collide()` as
the lower-level option; non-uniform scale breaks it — resize shapes instead (S1). `[Inference]`
That is precisely an action-RPG actor: authored velocity, authored knockback, no solver surprises. A
`RigidBody3D` actor would import mass/friction/sleeping/joint failure modes for zero design gain in
a game with no physics puzzles `[Canon: no gear, story ARPG]`.

### 3.2 Capsule sizing vs visual `[Proposal]`

- 1 unit = 1 metre (01). Elyra capsule radius **0.35 m**, total height **1.7 m**, origin at feet
  centre, shape centre at y=0.85. Starting point from 01's reference capsule; 60-Q5 spike confirms
  0.30/0.35/0.40.
- Capsule, never box, for walkers `[Inference, S6/S7]`: the rounded bottom rolls over seams/lips
  a box catches on, and the curved side slides around corners instead of snagging. Box bodies are
  for doors, crates and architecture.
- Collision is *smaller than the visual* on purpose: cloak, hair, scarf and Dual dagger visuals have
  **no** collision. Shoulders may visually overlap a door frame by ~5–10 cm; feet may never visually
  sink into a wall. Feet-truth (50): judge overlap at the ground contact disc (radius = capsule
  radius), not at the silhouette.
- Hurtbox is smaller still (§7.1): generous to the player, honest for enemies. Body capsule ≠
  hurtbox ≠ visual — three sizes, three jobs.
- One capsule per actor. Multi-shape bodies (head + feet spheres) are banned for walkers: they
  multiply slide contacts and corner cases. Exception: a boss whose design needs a weak-point
  hurtbox gets a second *hurtbox Area*, still one body capsule.
- Never scale a body node to resize it `[Sourced S1]`; author shape resources per archetype and
  share them (56 data rules).

### 3.3 Grounded vs floating `[Proposal]`

Grounded for everyone who stands on the world, including hovering enemies and leaping attacks:
hover/leap is visual offset + authored vertical velocity, body stays grounded so floor snap, slope
rules and `is_on_floor()` keep meaning one thing. `[Sourced]` Floating mode reports every collision
as wall, `is_on_floor()` is always false, slide speed is constant, `up_direction` is ignored (S1) —
useful for space games, fatal to height-band readability here. Flying *projectiles* are
Areas/queries (§7.3), not floating bodies. If a future boss truly flies between bands, that is a new
decision with its own arena cases, not a quiet mode flip.

### 3.4 Velocity ownership — who may write `velocity` `[Proposal]`

The #1 controller bug class is two systems writing velocity. Law:

1. Exactly one writer per actor per tick: the actor's movement component, inside
   `_physics_process()`, immediately before one `move_and_slide()` call. One call per tick, never
   two (double-move jitter, 17/47 nav contract).
2. Inputs to that writer are *requests*, summed in a fixed order: `desired = locomotion (stick/AI
   steering) + knockback (decaying) + dash override (replaces locomotion, not adds) + platform carry
   (engine-added, never hand-added)`. Gravity/vertical handled in the same writer (§5.6). Animation
   never writes velocity; root motion is banned for locomotion/dash (25: in-place clips + GDScript
   velocity).
3. `velocity` is m/s and `move_and_slide()` modifies it; never multiply by delta yourself `[Sourced,
   28 §4.1]`. After the call, read `get_real_velocity()`, `is_on_floor()/is_on_wall()`,
   `get_slide_collision_count()` for state/feedback — do not re-derive motion from intended
   velocity.
4. External systems (combat knockback, cutscene, dialogue lock) call `apply_impulse(vec)`,
   `set_input_locked(bool)`, `teleport_to(pos)` on the controller — they never touch `velocity`,
   `global_position` or shapes directly. Teleport = set position + zero velocity +
   `reset_physics_interpolation()` + depenetration check (§5.5, §12).
5. Facing is separate from velocity: visual yaw turns toward facing/aim at a capped rate (25/07 own
   the rate); capsule is rotationally symmetric so facing can never cause a collision pop. Soft
   auto-aim rotates facing/attack direction, never the body shape.

### 3.5 State machine interface `[Proposal, links 40/56]`

Code state machine per 40 §4.4 (Godot State Charts deferred per 56 §10.3 — do not adopt it for the
controller). Controller exposes a small contract; combat/AI/animation consume it, never reach
inside:

```
states: idle / move / dash / attack_move / hitstun / knockback /
        falling / dead / locked (dialogue/cutscene)
inputs: move_request(Vector3 world, 0..1 magnitude), dash_request(dir),
        impulse(vec, decay), lock(bool), teleport(pos)
outputs: state_changed, landed(fall_height), hit_wall(normal, speed),
         left_ground, entered_water / exited_water (53 volumes)
queries: is_grounded(), ground_normal(), real_velocity(), facing()
```

Attack movement (lunge/step-in per form) is a velocity request with a duration, owned by combat data
(07/25), executed by the controller so it collides and slides like everything else.
Hitstun/knockback decay is controller-side so walls stop knockback honestly — an enemy knocked into
a wall stops at the wall, every time, in tests.

---

## 4. Collision layers/masks LAW

### 4.1 Layer allocation `[Proposal — extends 40 §4.7, coordinator to sync 40]`

40 proposed layers 1–12; 60 adopts them unchanged and adds 13–16 for doors/platforms, separation
sensing, water/ford and nav-obstacle use. 32 layers exist `[Sourced]`; using 16 leaves headroom.
Names go in Project Settings `[layer_names] 3d_physics/layer_N` and as constants in one
`physics_layers.gd` (40 rule: no magic numbers). Bit *n* = `1 << (n-1)` in `.tscn` integers
`[Sourced S5]`.

| # | Name | Who is on it | Job |
|---|---|---|---|
| 1 | `world_static` | Terrain, walls, props, shrine plinth | Blocks everyone |
| 2 | `player_body` | Elyra capsule | Blocking identity |
| 3 | `enemy_body` | Enemy capsules | Blocking identity |
| 4 | `npc_body` | NPC + Nia capsules | Blocking identity (not vs Elyra) |
| 5 | `player_hurtbox` | Elyra hurtbox Area | Can be hit |
| 6 | `enemy_hurtbox` | Enemy hurtbox Areas | Can be hit |
| 7 | `player_hitbox` | Elyra Dual/skill hitbox Areas | Deals hits |
| 8 | `enemy_hitbox` | Enemy melee hitbox Areas | Deals hits |
| 9 | `interactable` | Talk/door/sanctuary/pickup sensor Areas (42) | Proximity only |
| 10 | `trigger` | Quest/region/height-band volumes | Events only |
| 11 | `projectile` | Enemy projectile Areas/queries | Fast movers |
| 12 | `camera_blocker` | Occluder geometry for camera ray (01/43) | Ray only, never blocks bodies |
| 13 | `door_platform` | Door leaves, gates, platforms (Animatable) | Blocks, can move |
| 14 | `separation_sensor` | Enemy/NPC soft-separation Areas (§8) | Sensing only |
| 15 | `water_ford` | Ford/shallow-water volumes (53) | Slow/splash state |
| 16 | `nav_obstacle` | Dynamic nav obstacle proxies (17) | Nav only |

Reserved 17–32: unallocated. Allocating one is a playbook change, not a scene-local decision. Layer
0 (nothing) is for pooled/dormant actors.

### 4.2 Who collides with whom — mask matrix `[Proposal]`

Layer = what I am; mask = what I scan `[Sourced S5]`. A body collides only where its mask includes
the other's layer. Read row → column: "row's mask includes column's layer".

| Mover ↓ / Other → | world 1 | player 2 | enemy 3 | npc 4 | door 13 | water 15* |
|---|---|---|---|---|---|---|
| Elyra body | ✓ | — | ✓† | **✗ never** | ✓ | sense |
| Enemy body | ✓ | ✓ | ✓‡ | ✗ | ✓ | sense |
| NPC/Nia body | ✓ | ✗ | ✗ | ✗§ | ✓ | sense |
| Door/platform | — | — | — | — | — | — |
| Rigid prop (if any) | ✓ | ✓ | ✓ | ✗ | ✓ | — |

\* Water is an Area sensed via overlap, not body collision (§5.7). † Elyra↔enemy body collision is
**suspended during dash i-frames** (60-Q3, §6.2) by mask toggle, restored after — with depenetration
guard. ‡ Enemy↔enemy hard collision ON, but separation steering does the real work (§8.1); if 60-Q4
flips, this cell becomes ✗ and separation radius grows. § NPCs don't collide with each other either:
town lanes are choreography + avoidance ≤8 walkers `[Canon]`, not capsule traffic.

Hit/trigger sensing (Areas, one-way only — 40 law):

| Sensor ↓ / Target → | p_hurt 5 | e_hurt 6 | interact 9 | trigger 10 | world 1 |
|---|---|---|---|---|---|
| player_hitbox 7 | ✗ | ✓ | ✗ | ✗ | ✗¶ |
| enemy_hitbox 8 | ✓ | ✗ | ✗ | ✗ | ✗¶ |
| projectile 11 | ✓ (enemy proj) | ✓ (enemy strike) | ✗ | ✗ | ✓ (impact) |
| interact sensor (on Elyra, layer 0) | — | — | ✓ | — | — |
| trigger volume 10 | — | — | — | — | body 2 only |

¶ Melee hitboxes ignore walls by default (arc already authored around geometry); skills that must
not hit through walls add a world raycast per target at strike tick (§7.2), not a mask change.
Friendly fire is impossible by construction: no hitbox masks its own side's hurtbox. Nia has **no
hurtbox in Chapter 1** (noncombatant, 47 §9.5) — she cannot be hit because there is nothing to hit,
not because of an `if` check. NPCs likewise have no hurtboxes unless a quest authors one.

### 4.3 Naming, constants, validator checks `[Proposal]`

- Scene nodes named by role: `Body` (capsule shape), `Hurtbox`, `Hitbox_<form>`, `SeparationSensor`,
  `InteractSensor`. Shape resources named `capsule_elyra_r035_h170.tres` style (56 ID rules).
- `physics_layers.gd` is the only file containing layer bit literals; every scene/script references
  its constants. Grep for raw `collision_layer =` / `collision_mask =` integers outside it in review
  — a bare integer is a defect.
- Validator (headless, per 56 §6 contract; PHY2): every physics node in shipped scenes has
  layer/mask exactly matching its archetype row in §4.2; no node on layers 17–32; no mask = all-bits
  (4294967295); `platform_floor_layers` narrowed from its all-layers default `[Sourced S1]` to
  `door_platform` only; hitbox `monitorable=false`, hurtbox `monitoring=false` (§7.1); pooled actors
  layer/mask 0 + shapes disabled. Validator failure blocks the build (57 pipeline).
- Changing a layer meaning after content exists is a migration: renumbering silently re-wires every
  scene. Freeze §4.1 before Briarford collision authoring starts; that freeze is a coordinator sync
  point for 40/01/42/47 summaries.

---

## 5. Movement

### 5.1 Acceleration, friction, turning `[Proposal seeds — 25 owns feel]`

Seeds translated by ratio from the kept 2D logic (§1) into metres, to be tuned in arena + device,
never quoted as proven:

| Knob | Seed | Meaning |
|---|---|---|
| Run speed | 4.5 m/s | Full stick; analogue magnitude scales below it |
| Acceleration | 28 m/s² | 0→run in ~0.16 s; snappier than 2D ratio, touch needs it |
| Friction (stick released) | 34 m/s² | Run→stop in ~0.13 s, ~0.30 m slide-out |
| Turn behaviour | Velocity redirects, no turn-rate cap on movement | Facing visual caps separately (25); movement answers stick now |
| Air/falling control | 35% of ground accel | Falls are authored drops, not platforming (§5.6) |
| Enemy chase speed | Per archetype (17/48) | Always < Elyra run + dash escape margin (07) |
| NPC stroll/purposeful/flee | 1.2–1.6 / 1.8–2.2 / 2.6–3.2 m/s | From 47 §8.3; player always overtakes |

Implementation: `velocity.xz = velocity.xz.move_toward(target, rate*delta)` — the same shape as kept
2D code, in XZ. No exponential smoothing on locomotion (it makes stop distance frame-rate-feel
dependent and untestable); linear rates give exact stop distances for arena tests. Stick
deadzone/magnitude curve owned by 16/29; controller receives a clean 0..1 vector. Diagonal: clamp
input magnitude to 1, preserve analogue below 1 — unnormalised (1,1) is √2 ≈ 41% faster `[Sourced,
50 §6]` and is a bug, not a speedrun tech.

### 5.2 Screen-relative input `[Canon-adjacent — 50 §6 owns contract]`

Stick vector rotated by camera yaw (45°) into the ground plane, flattened Y. Same transform for dash
direction, knockback readability and aim. Camera pitch (RECORDED −35.264°) does **not** change
the input transform — yaw only — so pitch cannot break movement. Do not compensate
projection anisotropy (northward screen speed ≈0.50v at 30° pitch) with faster northward world speed
(50): dash distance, AoE escape and pursuit stay direction-true in world metres.

### 5.3 Slopes `[Proposal]`

- `floor_max_angle = 45°` default `[Sourced S1]` stays as the engine ceiling, but *authored*
  walkable slopes are far gentler: town ramps 15–25°, short terrace ramps ≤~30° (50 §7). Anything
  30–45° is a design smell requiring review; >45° is a wall/cliff by construction.
- `floor_stop_on_slope = true` (default): standing on a ramp must not slide Elyra downhill while
  reading dialogue. `floor_constant_speed`: test both in arena (PHY5); seed `true` so uphill run
  speed matches flat (touch players read speed, not physics), flip if it causes crest launch with
  snap.
- `floor_block_on_wall = true` (default) + `wall_min_slide_angle` 15° default `[Sourced S1]`:
  hitting a wall nearly head-on stops, glancing hits slide. Arena corner cases (§13) tune this only
  with a recorded failing case, never by vibes (01 rule).
- Slope speed modifiers (slow uphill) are **banned** unless 07/25 design one: hidden
  direction-dependent speed is the anisotropy trap again. Ramps are geometry, not a stamina system.

### 5.4 Stairs, steps, ledges `[Proposal — 60-Q2]`

`[Sourced]` Godot 4 `CharacterBody3D` has no built-in step climbing; a vertical step face is a wall
to `move_and_slide()` (S6, S7). One measured case (Godot 4.7.1, capsule r0.30 h1.7 at 3 m/s): steps
of 5–9 cm climbed by capsule roll-over, 10 cm+ stopped dead; ramps of 30/40/44° fine on both physics
engines, 46/50° not, exactly 45° differed by engine (S7) — `[Inference]` never author at the limit.

Law:
1. **Every staircase/terrace flight gets one invisible ramp collider** over visual steps (50/53
   agree). Ramp slope = flight rise/run, authored ≤30° where possible; visual steps have no
   collision. Feet may float/sink ≤~4 cm against step nosings mid-flight — acceptable at iso
   distance, checked in capture (PHY6).
2. **Curbs/lips ≤0.09 m** may rely on capsule roll-over; **0.10–0.25 m** thresholds (door sills,
   porch edges, ford stones) get either a micro-ramp wedge or the guarded step-up assist below.
   Anything taller is a ledge: blocked, or a designed one-way drop (§9.4).
3. **Step-up assist (only if 60-Q2 earns it):** when `move_and_slide()` reports a wall collision and
   commanded speed > 0.5 m/s, sweep the capsule with `cast_motion` at +max_step (0.25 m) forward,
   then down; accept only if landing normal is floor-like and headroom sweep is clear; move by the
   tested delta, never raw `position.y +=`. `[Sourced]` `cast_motion` returns safe/unsafe motion
   fractions and ignores shapes already overlapped (S3) — hence the down-cast must confirm a real
   landing. Guards: static/door layers only, cooldown 0.1 s, never during dash/knockback/falling,
   never onto an actor. Failure cases to test: diagonal entry, corner entry, descending (snap
   handles descent, step-up must not fight it), doorway sill with Nia following.
4. **Descending:** `floor_snap_length` seed **0.35 m** `[Proposal]` (default 0.1 `[Sourced S1]` is
   too short for ramp/stair descent at run speed: 4.5 m/s × 1/60 = 0.075 m/tick horizontal, drop per
   tick on a 30° ramp ≈ 0.043 m, but crest transitions and micro-ledges stack). Too large snap glues
   Elyra down drops she should fall — arena drop cases bound it (§13). Snap is disabled while
   dashing airborne/falling states own vertical motion, and `apply_floor_snap()` is not called
   manually outside the controller.
5. Ledge behaviour: no ledge-grab, no mantle, no jump in Chapter 1 `[Proposal — no jump verb in
   canon kits]`. Edges are walk-off drops (§5.6) or blocked by honest geometry (rail, hedge, cliff
   face per 50 elevation language). Invisible walls only where visuals already imply local blocking (01) — never as a region border (D28 walk-around).

### 5.5 Corners, wall sliding, depenetration `[Proposal]`

- Corner snag is the classic iso failure: capsule + `max_slides = 6` default `[Sourced S1]` handles
  most; authoring handles the rest — chamfer/round building corners in collision (45° wedge or
  cylinder corner post) where lanes turn, keep prop colliders out of lane desire-lines (06), never
  place a lamp collider exactly on a corner apex. Test: run the arena corner circuit at full stick
  diagonal into every corner type; any full stop on a glancing angle = FAIL.
- `safe_margin` seed **0.01 m** `[Proposal]` (default 0.001 `[Sourced S1]`: extra recovery margin;
  body at least this close is pushed out before motion). Larger margin = fewer thin-wall clips, more
  visible stand-off from walls and jitter in tight geometry. Tune only against arena thin-wall (0.15
  m fence) and tight-door cases; record the failing case with any change.
- Depenetration: `move_and_slide()` recovery handles shallow overlap. Deep overlap (teleport into
  geometry, door closing on Elyra, mask restore after dash-through-enemy) needs the controller's
  `resolve_overlap()`: `collide_shape`/`get_rest_info` query at capsule `[Sourced S3]`, push out
  along smallest penetration, max 0.5 m, else revert to last known-good position (stored every
  grounded tick on floor). Never leave an actor embedded: embedded capsule + slide = pop-out in a
  random direction, the "clipping" failure Neonyne already rejected in 2D-era builds.
- Door closing on an actor: door stops/reopens (§9.1), never crushes or shoves the actor through the
  frame.

### 5.6 Falling and height bands `[Proposal — 50 bands, 53 terrain]`

- Three playable height bands per area (50 §7): low / main / raised. Controller treats band changes
  as: ramp (walk), drop (fall), or blocked (cliff). No half-band fighting; telegraphs stay on their
  band (07/50).
- Gravity seed **22 m/s²**, terminal fall **14 m/s** `[Proposal]`: snappier than Earth, readable at
  iso scale; a 3 m terrace drop lands in ~0.52 s. No fall damage in Chapter 1 `[Proposal]` — drops
  are routing, not punishment; revisit only with design intent.
- While falling: locomotion authority 35%, dash disabled (or horizontal-only if 07 designs air-dash
  — default disabled), landing emits `landed(height)` for dust/sound (15/14) and a 60–90 ms recovery
  only for drops >2.5 m `[Proposal, 25 tunes]`.
- Walk-off vs ledge-stop: Elyra walks off honest edges freely (no invisible ledge magnet). Combat
  arenas that must contain the fight use visible barriers/gates (07 staging), not collision tricks.
- Blob/contact shadow at true XZ under every actor who can leave the ground (50 readability kit) —
  controller publishes ground position + height-above-ground for the shadow; art owns the look.

### 5.7 Water / ford `[Proposal — 53 owns production]`

Ford/shallow water is a `water_ford` Area volume (layer 15), never a body: entering sets controller
state `wading` (speed ×0.65 seed, splash events, dash allowed but shortened ×0.8 — 07/25 confirm),
exiting restores. Deep water is blocked by world geometry at the bank (visible depth change per 53),
not by an invisible wall mid-river. Current/push volumes are banned in Chapter 1: a force that moves
Elyra without her input breaks the never-pushed promise's spirit and every arena test's determinism.

---

## 6. Dash collision

### 6.1 The maths first `[Inference from seeds; 25/07 own final numbers]`

25 seeds dash duration 220–280 ms, i-frames over the middle ~60%; kept 2D logic had dash ≈2.7× run
speed. `[Proposal]` 3D seed: dash distance **3.6 m** over **0.25 s** → average 14.4 m/s,
front-loaded curve peak ≈18 m/s. Per physics tick at 60 TPS:

| Mover | Speed | Distance/tick | vs capsule Ø0.70 m | vs 0.15 m fence |
|---|---|---|---|---|
| Run | 4.5 m/s | 0.075 m | 11% | safe |
| Dash average | 14.4 m/s | 0.24 m | 34% | exceeds fence thickness |
| Dash peak | 18 m/s | 0.30 m | 43% | 2× fence thickness |
| Enemy projectile seed | 12 m/s | 0.20 m | — | exceeds fence |
| Knockback peak seed | 9 m/s | 0.15 m | 21% | equals fence |

`[Inference]` A *discrete* overlap test (teleport, then check overlap) at dash peak can jump clean
over a 0.15 m fence or land past a wall's mid-plane and depenetrate out the far side — the measured
RigidBody failure: a 0.22 m ball vs 0.05 m wall tunnelled 3/10 at 10 m/s and 9/10 at 80 m/s without
CCD, 0/10 with `continuous_cd` at every speed `[Sourced S8]`. But `move_and_slide()` is not
discrete: it sweeps the capsule along the tick motion and slides at contact `[Sourced S1,
Inference]`. **Therefore: dash resolved through `move_and_slide()` every tick cannot tunnel through
world geometry at any sane dash speed; dash implemented as position lerp/teleport can and will.**
There is no `continuous_cd` on `CharacterBody3D` — that flag is `RigidBody3D`-only `[Sourced S8]` —
so the sweep discipline *is* the CCD. Raising tick rate is the expensive wrong fix (S8: 120 TPS
still lost 6/10 balls at 40 m/s).

Rules that follow:
- Dash = timed velocity override through the normal controller writer (§3.4), direction locked at
  dash start (stick direction if held, else facing — 25), curve front-loaded, collision every tick.
- Minimum authored wall/fence collision thickness **0.20 m** `[Proposal]` even though the sweep
  protects us: protects Area sensors, projectiles and step-up casts that *are* discrete.
- Twinfall-style dash-through skills (kept logic: 3.2 u displacement, explicitly no i-frames) must
  also be swept velocity, never a teleport to the far side — same law, no exceptions for skills.

### 6.2 Through enemies? Through walls? `[Proposal — 60-Q3, 07 confirms]`

- **Walls/doors/props: never.** Dash slides along them; corner correction (§5.5) prevents
  snag-stops. A dash that ends embedded in a wall is a P0 bug, arena-tested (PHY7).
- **Enemy bodies: pass through during i-frames.** Implementation: remove `enemy_body` from Elyra's
  mask for the i-frame window only, restore after, with `resolve_overlap()` if she ends inside an
  enemy capsule (push out along dash direction to nearest free space, max 0.5 m). `[Inference]`
  Alternatives rejected: hard-stop dash (feels broken vs Hades/Death's Door roll-through `[Sourced
  S10, S12]`); permanent ghost vs enemies (removes body-blocking tactics, lets Elyra stand inside a
  boss). Enemy hitboxes still cannot hurt her during i-frames — that is hurtbox state (§7.1),
  separate from body mask, so the two systems can't desync.
- **NPCs/Nia: already ghost** (§4.2); dashing through Nia triggers her sidestep/flinch acting (47),
  no physics event needed.
- **Height breaks:** dash does not cross a drop/cliff unless the far side is same-band walkable
  within dash distance and landing sweep is clear (50 combat height rule). Default: dashing off a
  ledge becomes falling with dash momentum decayed — taught, not accidental.

### 6.3 I-frames vs collision, cancel rules `[Proposal — 25/07 own timing]`

Three separate switches, never conflated: (a) body mask vs enemies (§6.2), (b) hurtbox
active/inactive (damage), (c) input lock/cancel windows. Dash i-frames end the instant Elyra attacks
out of dash (Hades rule, adopted in 25) — controller restores hurtbox + body mask in the same tick
the attack state starts. Dash cancels basic-attack recovery, never skill startup (kept logic, 07/25
confirm). Buffered dash (200 ms `[Canon]`) fires on the first tick the state machine allows; buffer
expiry is tick-counted (12 ticks) so hitstop cannot eat it (kept logic). Cooldown/charges are combat
data (07); controller only guarantees dash cannot re-enter while `falling`/`locked`/`dead`.

---

## 7. Hitbox / hurtbox separation

### 7.1 The pattern `[Proposal, adopting 40 §4.7 components]`

`[Sourced]` Hitbox/hurtbox as `Area3D` pairs is the standard Godot pattern: areas detect overlaps
without pushing bodies; hitbox on its own layer masks only the hurtbox layer it may damage; enable
only during active frames (S9, S4, S16). 60 law:

- `HurtboxComponent extends Area3D`: layer = own hurtbox layer, mask = 0, `monitoring=false`,
  `monitorable=true`. Forwards `hurt(hit_data)` to health; knows nothing about attackers. Elyra
  hurtbox capsule r0.28 h1.5 (smaller than body — generous dodge, 07 §2.5 sourced 70–85% guidance);
  enemy hurtbox ≈ body capsule or slightly larger (generous hits). I-frames = hurtbox shape disabled
  (deferred, outside physics callbacks — 40 rule) or `monitorable=false`; pick shape-disable, one
  mechanism only.
- `HitboxComponent extends Area3D`: layer = own hitbox layer, mask = opposing hurtbox layer,
  `monitoring=true`, `monitorable=false`. Active only in the strike window; carries `HitData` from
  attack definition (56 data); **one hit per target per activation** via activation-ID set cleared
  on activate — prevents the multi-tick overlap triple-hit `[Sourced failure S9]` and weapon-layer
  double-hits.
- Damage applied once, by hurtbox owner → `HealthComponent` (40). Ultimate self-damage routes
  through Elyra's own health with `source_id=&"ultimate_self"`, HP floor 1 `[Canon]` — never through
  a hitbox that could be dodged by i-frames.
- Shapes: melee arcs = cylinder/box sector approximations authored for Dual (wide-short — 07 owns dimensions; Sword narrow-long / Scythe ring-sector shapes are paused/spec-ready only, D26). Shape height spans ground to ~1.8 m
  so band/step differences don't whiff; attacks never require aiming in Y (50 aim-on-plane).

### 7.2 Area3D vs shape queries — when each `[Proposal — 60-Q6]`

Areas update overlaps once per physics step `[Sourced, 40 §7.4]`: a hitbox moving > its own depth
per tick can skip a hurtbox entirely (discrete tunnelling, §6.1 maths). Decision rule:

| Attack kind | Mechanism | Why |
|---|---|---|
| Dual melee swings (active ≥3 ticks, reach ≤2.5 m) | Hitbox Area | Overlap persists across ticks; signals cheap |
| Skills with instant strike tick (Dawnbrand arc) | `intersect_shape` query at strike tick | One authoritative test, drawn shape = strike shape |
| Fast enemy projectiles (small) | Swept `cast_motion` or segment ray per tick | Discrete Area would tunnel (§6.1); Elyra has no thrown shards (D24/D26) |
| Enemy projectiles | Area + per-tick segment ray vs world/player | Ray catches fence/player between ticks |
| Telegraph strikes | Timed shape query at strike moment | 40 law; no persistent damaging Area |
| Ground AoE lingering (fire patch) | Area, tick damage with per-target cooldown | Persistence is the design |

`[Sourced]` Direct space-state queries (`intersect_shape`, `cast_motion`, `intersect_ray`,
`collide_shape`, `get_rest_info`) run only inside `_physics_process()`; `max_results` caps cost (S3,
40). Budget §11.3. Through-wall check: for skills flagged `blocked_by_world`, one ray Elyra→target
at strike tick against `world_static|door_platform`; blocked = no hit, with a spark/clang cue so the
player learns the rule. Default melee ignores walls (§4.2 ¶) — authored arcs in doorways must still
feel fair.

### 7.3 Dual daggers and projectiles `[Proposal]`

Dual daggers are a separate combat-only visual layer + combat state, never per-weapon bodies/Areas (idle hidden, 0 floating crystals
D24/D26) (40: one area per active attack). Dual strikes as one hitbox/query with the authored arc shape; dagger visuals have no collision
(they must never block movement or catch on doorframes). There are no orbiting/thrown/returning shards in live Ch1 — that machinery is
paused/spec-ready only and gets no collision budget, layer or sweep here. Enemy projectiles: pooled Areas (§11.3) with blob shadow + ground
ring (50), speed seed ≤12 m/s, segment-ray swept, destroyed on world impact, dodgeable by dash
i-frames (hurtbox off) and by breaking line with geometry — both must work, arena-tested (PHY9).

### 7.4 Telegraph ground shapes `[Canon timing 07; mechanics here]`

Drawn shape = strike shape, by construction (kept 2D invariant): one shape definition drives both
the ground decal mesh and the strike query. Query at strike tick tests Elyra hurtbox capsule against
the shape on its authored height band; standing on a ramp inside the drawn ellipse counts by XZ +
band, never by screen position (50). ≤3 simultaneous telegraphs `[Canon]` bounds query cost
trivially. Telegraph shapes never collide with bodies, never push, never block dash — they are
information + one timed test.

### 7.5 Friendly fire, Nia, NPCs

Impossible by mask construction (§4.2). Enemy AoE does not hurt other enemies unless a specific
authored attack opts in via a dedicated hitbox masking both hurtbox layers — opt-in per attack,
reviewed, never a global toggle. Nia/NPCs: no hurtbox in Ch1 (§4.2). Sanctuary/ interact volumes are
sensors (42), not hurtboxes; resting cannot be interrupted by a stray hitbox overlap because combat
locks out at sanctuary by state (42/07), not by collision luck.

---

## 8. Enemy / NPC bodies: separation, stacking, never-block

### 8.1 Enemy separation and stacking prevention `[Proposal — 17 owns AI]`

Hard capsules alone stack: six enemies converging on Elyra form a shoving ring, jitter, and can
capsule-trap her against a wall. Law: **steering separates, capsules only prevent
interpenetration.**
- Each enemy has a `SeparationSensor` Area (layer 14, mask 14+3, radius = body r + 0.45 m seed),
  `monitoring=true`, `monitorable=true` for peers. Overlap set maintained by signals (never polled
  per tick, 40 rule); separation force = sum of push-away vectors weighted by overlap depth, capped,
  added to steering request before the velocity writer (§3.4). 17 owns weights/ orbit slots/tokens;
  60 owns the sensor + cap so separation can never overpower knockback or push an enemy through a
  wall (capsule slide still resolves last).
- Personal-space target: sustained centre distance ≥ r1+r2+0.10 m; visible overlap >0.15 m sustained
  = FAIL (60-Q4). Boss gets larger separation radius; small enemies yield to boss (mass class in data).
- Elyra trap guard: if Elyra commanded speed >2 m/s but real speed <0.3 m/s for 0.4 s while in enemy
  contact, enemies in contact get a brief separation boost away from her escape direction
  `[Proposal]`. The player must always be able to leave a surround by dashing (§6.2 guarantees it) —
  walking out should usually work too.
- Spawn/ingress: enemies spawn non-overlapping (director checks capsule clearance via query, 17
  §8.4); spawning inside a wall or inside Elyra is a director bug the validator/arena catches.

### 8.2 Elyra never blocked — implementation `[Canon 47; mechanics here]`

Mask exclusion (§4.2) is the whole implementation: NPC/Nia layer 4 is absent from Elyra's mask and
Elyra layer 2 absent from theirs, so no contact, no push, no slowdown can occur — provable by
validator (PHY2) and arena walk-through-crowd test (PHY10), not by playtest hope. Acting sells it:
NPC yield/sidestep within 1.2 m predicted path, dash-lane/doorway POI bans, Nia flinch (47 §§8.3,
9.3). Named-NPC gentle collision for talk staging (47 open decision) is **rejected by 60** unless 47
produces a staging case masking cannot solve: one exception reintroduces villager-as-wall in exactly
the doorway where it hurts most. Dialogue lock stops Elyra by state, not by body.

### 8.3 Companion breadcrumb collision `[Proposal — 47 §9 owns behaviour]`

Nia follows Elyra's breadcrumb trail (positions recorded every 0.25 m of Elyra travel, seed) with
her own capsule colliding only with world/doors — she paths where Elyra demonstrably fit, so she
cannot wedge on geometry Elyra passed. Doorway protocol, catch-up warp, wait POIs per 47 §§9.3–9.4;
warp = controller teleport (§3.4) + interpolation reset + clearance check, masked/off-screen per 47.
Nia never blocks dash lanes, telegraph safe pockets or sanctuary approach: her follow offset yields
to authored keep-out volumes (trigger layer) in combat arenas.

---

## 9. Doors, platforms, props, drops, volumes

### 9.1 Doors and gates `[Proposal — 42 owns interaction, 43 interiors]`

- Door leaf = `AnimatableBody3D` (layer 13), box collider full leaf thickness ≥0.12 m,
  `sync_to_physics=true` so its motion is physics-stepped and carries/pushes correctly `[Sourced
  pattern S11]`. Animate rotation/position in physics process or via AnimationPlayer with physics
  callback; never teleport a closed door open.
- Opening sweep must not shove Elyra: door checks its sweep volume (shape query) before moving; if
  Elyra/Nia inside, door waits or opens the other way (authored). Closing door stops on actor
  contact (§5.5). Door state (open/closed/locked) is quest/save data (42/20); collision follows
  state, never the reverse.
- Threshold: sill ≤0.09 m roll-over or micro-ramp (§5.4); clear width ≥1.2 m (01 grid) so capsule
  Ø0.70 + Nia follow fits without scraping; doorway keep-out for NPC POIs (47).
- Interior transitions (43): in-place interiors keep one physics space — no body re-creation at the
  threshold. Scene-held interiors teleport via §12 rules. Roof fade is visual; collision never
  fades.

### 9.2 Moving platforms / elevators `[Proposal — Ch1: none, 60-Q7]`

Default Chapter 1 scope: **no moving platforms, no elevators.** Briarford is a town with
terraces/ramps/doors; platforms import carry-velocity, crush, sync and streaming-edge cases for no
canon verb. If a later chapter designs one, the contract is ready: `AnimatableBody3D` +
`sync_to_physics=true`; Elyra `platform_floor_layers` = layer 13 only (narrowed from all-layers
default `[Sourced S1]`), `platform_wall_layers=0` so walls never drag her, `platform_on_leave =
DO_NOTHING` seed (default ADD_VELOCITY launches her off a rising lift `[Sourced S11]`; ADD_UPWARD
only if a jump verb ever exists). Platform speed ≤1.5 m/s, path authored, crush check = stop
platform, never crush actor. Arena cases PHY11 stay NOT RUN until a platform exists.

### 9.3 Pushing RigidBody props `[Proposal — Ch1: none, 60-Q8]`

Default: **no pushable rigid props.** Crates/barrels are static colliders or breakable-by-attack
(health + debris visual, no body). Rationale `[Inference]`: rigid props import sleeping, stacking,
tunnelling (S8), save-state and streaming-restore questions; no canon verb needs them. If designed
later: `RigidBody3D` box, mass/friction authored, `continuous_cd=true` if it can move >2 m/s, push
via CharacterBody contact only (Elyra capsule already affects rigid bodies in its path `[Sourced
S1]`), speed cap, sleep allowed, position saved as delta or reset on cell reload (20 decides), never
required for progression gating in Ch1. Ragdoll/physical bones: out of scope for Ch1 actors; death =
animation + capsule disable.

### 9.4 One-way drops `[Proposal — 50 readability]`

Drop = authored height break: landing visible before committing, riser unclimbable (>0.25 m, no
ramp), reconnection route known (50). Mechanics: nothing special — gravity + falling state (§5.6).
Guarantees: landing area capsule-clear (validator query at authored drop points), Nia warp/route
rule (47 §9.4), enemies do not follow off drops unless archetype data says leaper (17), telegraphs
never span the break. One-way *collision* (pass up through, land on top) is banned in Ch1: iso
readability cannot sell it and it fights snap.

### 9.5 Sanctuary / interact volumes `[Link 42]`

Sanctuary plinth = static foot-box collider (kept 2D instinct); rest/prompt radius = interact sensor
Area (layer 9) with hysteresis (42 §4). Volumes never block movement. Fast-travel/death arrival
point is authored capsule-clear with facing away from plinth (§12).

---

## 10. Reference games — adopt / adapt / reject

Benchmark ≥3 references `[Canon process]`; movement/collision feel only. Certainty moderate/low:
desktop/console references, no touch, no phone thermals (44 indirectness downgrade).
Played-measurement teardowns remain owed (27); below is documentary evidence, labelled.

| Game | Evidence | Adopt | Adapt | Reject |
|---|---|---|---|---|
| **Hades** (Supergiant) | Iso hack-and-slash; dash = momentary intangibility/mobility, can phase thin walls/gaps `[Sourced S10]`; dash immunity cancelled by attacking out of it; buffering patched as first-class feel `[Sourced S13]` | Dash-through-enemies + i-frame-cancel-on-attack (§6); buffer as fairness | Thin-wall phasing → our dash slides on walls, passes only enemy bodies (local door/gate geometry must hold; no region border, D28) | Room-arena-only collision scope; we have a streaming town |
| **CrossCode / Alabaster Dawn** (Radical Fish) | Fluid multi-angle dash, hold-to-dash sprint strides, verticality + auto-jump gaps, small positioning arenas `[Sourced S14]`; 50/53 already mine height language | Dash as traversal+combat verb; height bands with honest transitions | Auto-jump → our authored drops/ramps only, no jump verb Ch1; sprint → run speed + dash, no hold-sprint (touch stick already analogue) | Puzzle-platforming precision; HTML5 tech assumptions (44) |
| **Death's Door** (Acid Nerve) | Fixed iso camera, dodge roll with generous i-frames through hits, no jump — gaps/ladders/elevation structure levels, wind-up telegraphs `[Sourced S12]` | No-jump elevation design; roll-through-hits generosity; shortcut reconnection after drops | Roll → crystal dash (faster, directional, cancel rules ours; no shard assembly, D24); ladders → ramps/stairs (touch + Nia follow) | Tank-like turning complaint in reviews `[Sourced S12]` — our movement has no turn cap (§5.1) |
| **Bastion** (Supergiant) | Authored iso stage, organic shapes against grid (50/53 teardowns) | Collision follows authored organic edges, not tile grid; arena edge honesty | Stage-set bounds → town streaming cells with open soft gating (21/D28: no border ring, proximity-only load) | Falling-off-world as routine hazard; our drops are safe routing |

Failure cases triangulated `[Sourced/Inference]`: stair-as-wall stop (S6/S7), thin-wall tunnelling
(S8), multi-tick hitbox triple-hit (S9), lift-exit launch from default `platform_on_leave` (S11),
corner snag and capsule-trap surrounds (§§5.5, 8.1 — genre-standard, arena-proven or it didn't
happen), enemy stacking ring (§8.1), dash-into-wall embed (§6.2), Area-vs-static silently not firing
under Jolt (§11.4). Each has an arena case in §13; a failure without a case is a future bug report.

---

## 11. Physics tick, interpolation, cost, engine choice

### 11.1 Tick and interpolation `[Proposal — 28 §4.3 adopted]`

- **60 TPS, interpolation ON** (already in project `[Observed]`). `[Sourced]` 3D physics
  interpolation exists since Godot 4.4, is off by default upstream, blends previous+current
  transforms per rendered frame, requires logic in `_physics_process`, forbids setting interpolated
  transforms outside the tick, and needs `reset_physics_interpolation()` after teleports; test by
  dropping to ~10 TPS to expose bugs (S2). 60 TPS at 60 FPS design / 90/120 gated opt-in `[Canon]`:
  interpolation carries the high-refresh modes; tick rate does not chase refresh.
- Every teleport path audited: spawn, sanctuary respawn, fast travel, Nia warp, cutscene placement,
  pooled reuse, streaming reposition — all via controller `teleport_to()` (§3.4) so reset cannot be
  forgotten. Camera rig interpolates consistently with Elyra or the world swims at 120 Hz (01 owns
  rig; 60 owns the requirement).
- Hitstop/time-scale: physics tick count is the clock for buffer, i-frames, telegraphs (kept logic).
  Slow-motion must scale tick delta, not skip ticks, or dash sweep distances change (§6.1).
- `max_physics_steps_per_frame=8` `[Observed]`: on a hitching phone this caps catch-up spiral; game
  slows briefly instead of tunnelling through catch-up teleports. Do not raise without device
  evidence.

### 11.2 Mobile cost budget `[Proposal — validate PHY14; 08 owns proof gate]`

Physics is CPU on the main thread's budget: 16.7 ms frame at 60 FPS, 8.33 ms at 120. `[Proposal]`
ceilings for worst combat view (≤6 enemies `[Canon]`, Elyra, Nia, ≤8 avoidance walkers `[Canon]`):
physics step + controller logic ≤ **2.0 ms** median, ≤3.0 ms p95 on the design-target device tier
(29 owns tiers). Draw-call/tri budgets cited in header, owned elsewhere. Cost drivers in order:
concave trimesh collision in dense cells, Area overlap pairs (mask breadth), shape queries per tick,
avoidance agents, rigid bodies (none by default — cheapest line in the budget). Static colliders
merged per cell where authoring allows; sleeping irrelevant for kinematic actors, mandatory for any
future rigid props. Profile with engine monitors (`TIME_PHYSICS_PROCESS`, navigation time — 40) on
device; desktop editor numbers are not evidence (44).

### 11.3 Query budgets `[Proposal — adopting 40 §7.4]`

Per tick, normal combat: ≤8 raycasts + ≤4 shape queries, hard review above. Narrowest mask,
`collide_with_areas=false` unless areas are the target, reused parameter objects + exclude-RID
arrays, smallest `max_results` (1–4, not default 32 `[Sourced S3]`). LOS/aggro checks staggered 5–10
Hz with distance/facing early-outs (17). Enabled `RayCast3D`/`ShapeCast3D` nodes cost per tick
whether read or not — prefer manager-owned direct queries; disable unused cast nodes. Separation
sensors are Areas with signal-maintained sets, not queries. Enemy-projectile sweeps count against
the shape-query budget; a skill design needing >4 simultaneous sweeps needs 07+60 review.

### 11.4 Jolt vs GodotPhysics — decision + Blazium verify spike `[Proposal 60-Q1]`

`[Sourced]` Jolt added in Godot 4.4 as alternative, then experimental without feature parity; later
secondary sources say new projects default to it from 4.6 (S15, 28 §4.2). Known differences that
bite us: `Area3D` does **not** detect `StaticBody3D`/frozen bodies by default under Jolt (opt-in
project setting; recommendation: narrow masks so few small Areas can detect statics); joint
soft-limit properties unsupported; single-body joint frame differs; Jolt uses shape `margin` as
convex radius, GodotPhysics ignores it (S15). Reported Jolt strengths: stacking stability, cylinder
reliability, ghost- collision fixes `[Verify]`. `[Unknown]` Blazium 0.9.149 parity for any of this,
and which engine our unset project actually runs.

**PHY1 spike (before any tuning):** one arena scene (§13) run headless + on Android under both
engines: capsule slide/slope/snap cases, stair-ramp ascent/descent, dash-into-wall/fence,
Area-vs-static trigger, `cast_motion` step cast, projectile segment ray, door sweep, 6-enemy
separation. Record pass/fail + physics ms per engine. Decision rule 60-Q1 (§2). Then set
`3d/physics_engine` explicitly in `project.godot` — an unset default that changes across engine
upgrades is a silent physics change. Lock is recorded in 28 + here; switching later re-runs
PHY1–PHY13 in full.

---

## 12. Determinism, save positions, streaming handoff, respawn

- **Determinism scope** `[Proposal]`: same input sequence + same tick count ⇒ same actor positions
  in headless tests (Autowork). That requires: fixed 60 TPS, no `_process` movement, no wall-clock
  timers in controller/combat, seeded RNG only outside physics, iteration order over enemies sorted
  by stable ID for separation/hit sets. Cross-device bit-determinism is **not** promised
  (float/solver differences) — tests assert positions within tolerance (≤1 cm after scripted runs),
  not bit equality.
- **Save positions** `[Link 20]`: save sanctuary/checkpoint ID + quest state, not raw mid-field
  transform (20: sanctuary is the save boundary). If a future autosave stores position, store cell
  ID + local transform + facing + band, validate capsule clearance on load, fall back to sanctuary
  if blocked. Never save velocity, dash state, or overlap state.
- **Streaming cell handoff** `[Link 20/40 §4.8]` (D28 proximity-only, story flags never gate load; D27 residency guides/WARN debt): Elyra/camera/ directors persistent; cells hold
  static collision + spawn definitions. Load ring must include collision before Elyra can reach it:
  cell collision active at READY, visuals may fade in after; unload hysteresis so a cell never
  unloads under an actor. Border test: walk/dash/knockback across every cell seam type — seam must
  be invisible to capsule (no lip, no gap, no double collider step). Actors in unloading cells are
  director-owned (17/47), never freed by cell unload.
- **Respawn at sanctuary** `[Canon death loop]`: teleport to authored arrival point, zero velocity,
  clear dash/knockback/buffer, hurtbox restored, `reset_physics_interpolation()`, clearance query
  proves capsule free, enemies reset by director (07/17). Death during dash/knockback/falling must
  not leak state into respawn (kept 2D `cancel_dash` lesson). Fast travel identical path (46/20).

---

## 13. Debug visualisation + greybox test arena

### 13.1 Debug viz `[Proposal — debug builds only, stripped in release]`

Toggleable overlays, one key/button in debug HUD: capsule wireframes coloured by layer (Elyra white,
enemy red, NPC green, door amber), hurtbox/hitbox shapes flashing on activation, velocity + facing
vectors, ground-contact disc + blob-shadow truth point, separation radii, telegraph strike shape vs
drawn shape outline, dash sweep trail (per-tick capsule ghosts), cell borders + navmesh (17),
physics ms + query count per tick readout. Screenshot/capture proof uses real Blazium renderer
(master directive); overlays are for diagnosis, never shipped visuals.

### 13.2 Greybox arena spec `[Proposal — build before Briarford collision]`

One scene, `tests/arenas/physics_arena.tscn` (path per 40/57), flat-shaded boxes, metre grid +
labelled lanes. Stations:

1. **Flat + diagonal:** 20 m lane, speed rings at dash distance, diagonal-speed check, stop-distance
   markers.
2. **Slopes:** ramps 15°/25°/30°/40°/46°, crest + descent, stand-still slide check, snap launch
   check.
3. **Stairs:** visual steps + ramp collider (rise 1.5 m, 3 m, 4.5 m flights), micro-curb
   0.05/0.09/0.15/0.25 m, door sill, diagonal and corner entry, Nia follow.
4. **Corners/walls:** 90° inside/outside corners, chamfered corner, 0.15 m fence, 0.20 m wall,
   pillar slalom, tight alley 1.0 m, doorway 1.2 m with closing door.
5. **Dash lanes:** dash into wall/fence/corner/pillar, dash through 1/3/6 enemy capsules, dash
   ending inside enemy, dash off ledge, dash across cell seam, dash in ford.
6. **Height bands:** terrace drop 1.5/3 m, one-way drop with visible landing, bridge/causeway over
   ford, band-edge telegraph.
7. **Combat:** 6-enemy surround + separation, knockback into wall/ corner/off ledge, projectile lane
   with fence cover, projectile sweep lane, telegraph shapes (circle/cone/line) on flat + ramp.
8. **Crowd:** 12 NPC walkers crossing lanes + doorway + sanctuary approach; Elyra walk/dash through;
   RVO ≤8 check (47).
9. **Volumes:** sanctuary plinth hug test, interact radius hysteresis, trigger enter/exit at dash
   speed, water ford entry/exit.
10. **Platform/prop (dormant):** lift + crate stations exist only if
    60-Q7/60-Q8 flip; otherwise station absent, gates NOT RUN.

Scripted runs (Autowork) drive Elyra/enemies with recorded input requests per station and assert end
positions/states within tolerance; human runs judge feel (25/27). Arena is permanent: every physics
bug fix adds its station case before closing.

---

## 14. QC gates PHY1–PHY16 — all NOT RUN
**Gates (2026-12-28): NOT RUN;** owner = 60 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

Makers never self-QC code (independent code QC, PB-D14); art/feel look verdict is the user's. Status 2026-12-28: **every gate NOT RUN** — a 3D controller exists at HEAD (§1) but no PHY proof has run.

| Gate | Proves | Method | Status |
|---|---|---|---|
| PHY1 | Blazium physics engine parity + lock (60-Q1) | §11.4 spike, both engines, headless + Android | NOT RUN |
| PHY2 | Layer/mask law (§4) in all shipped scenes | Headless validator | NOT RUN |
| PHY3 | Locomotion: accel/stop/diagonal/screen-relative | Arena st.1 scripted asserts | NOT RUN |
| PHY4 | Capsule size 60-Q5 + doorway/alley clearance | Arena st.4, phone-size capture | NOT RUN |
| PHY5 | Slopes: climb/stand/descent, no crest launch | Arena st.2 | NOT RUN |
| PHY6 | Stairs ramps + curbs + Nia follow (60-Q2) | Arena st.3, 20-run diagonal entry | NOT RUN |
| PHY7 | Dash: no wall tunnel/embed, enemy pass, cancel/i-frame sync | Arena st.5 scripted | NOT RUN |
| PHY8 | Hitbox/hurtbox: one-hit-per-activation, friendly-fire impossible, Nia unhittable | Arena st.7 + unit tests | NOT RUN |
| PHY9 | Enemy projectiles swept, cover works, telegraph shape=strike; Dual layer idle-hidden/0 crystals (D24/D26) | Arena st.7 | NOT RUN |
| PHY10 | Never-blocked: crowd/doorway/dash-through-Nia (47) | Arena st.8 | NOT RUN |
| PHY11 | Doors/platforms/props (only if 60-Q7/60-Q8 flip) | Arena st.4/10 | NOT RUN |
| PHY12 | Separation/stacking/trap-guard, 6-enemy surround (60-Q4) | Arena st.7 scripted + capture | NOT RUN |
| PHY13 | Streaming seams, respawn/fast-travel clearance, save-load fallback | Two-cell crossing + respawn tests | NOT RUN |
| PHY14 | Physics cost ≤ budget on target device tier (§11.2) | Device profile, worst combat view | NOT RUN |
| PHY15 | Touch feel: stick→motion latency, dash response, 90/120 interpolation smoothness | Device playtest (27 protocol) | NOT RUN |
| PHY16 | Interpolation audit: 10 TPS exposure run, teleport resets | Arena + code audit | NOT RUN |

Metrics recorded per gate run: build, engine + physics engine, device, tick rate, station, input
script ID, end-position error, physics ms median/p95, pass/fail per case. A gate without recorded
method is NOT RUN regardless of who saw it work once (44).

---

## 15. Anti-pattern ban list (instant review flags)

- Teleport/lerp dash, skill displacement or knockback (sweep or it doesn't ship). Position writes
  outside `teleport_to()`.
- `RigidBody3D` actors; rigid props required for progression (Ch1).
- Floating motion mode for walkers; per-actor motion-mode flips.
- Box capsule substitutes for walkers; multi-shape walker bodies; scaled body nodes; collision on
  cloak/hair/scarf/Dual dagger visuals.
- Everything-hits-everything masks; raw layer integers outside `physics_layers.gd`; layers 17–32
  without playbook change.
- Hitbox = body capsule; damage from body contact; persistent damaging telegraph Areas; per-dagger/per-shard
  Areas/bodies.
- Scripted step-up as staircase solution; separation-ray stair hacks (jerky, flings on descent,
  ignores floor angle — failure case §10); `floor_max_angle` raised to 90° to "fix" stairs.
- Invisible walls in open-looking space; one-way collision floors (Ch1); ledge magnets; slope speed
  modifiers without design.
- Two velocity writers; animation/root-motion locomotion; movement in `_process`; hand-added
  platform velocity; double `move_and_slide()`.
- Polling `get_overlapping_bodies()` per tick; always-on cast nodes; town-sized Areas; queries
  outside `_physics_process`.
- Tuning movement before PHY1 engine lock; quoting `[Proposal]` numbers as proven; desktop FPS as
  mobile evidence.

## 16. Checklist (ticket-ready)

- [ ] PHY1 spike run, engine locked + explicit in `project.godot`,
      recorded in 28 and §11.4.
- [ ] Layer names + `physics_layers.gd` constants; validator PHY2 in CI.
- [ ] Controller component per §3.4/§3.5; Elyra/enemy/NPC/Nia scenes
      share it; visual child separate; one capsule each.
- [ ] Arena §13 built; scripted station tests in Autowork.
- [ ] Dash swept, mask-toggle + depenetration, i-frame sync (§6).
- [ ] Hitbox/hurtbox components §7; activation-ID one-hit rule;
      telegraph drawn=strike; enemy-projectile sweeps.
- [ ] Separation sensors + trap guard; never-blocked mask proof.
- [ ] Doors Animatable + sweep check; thresholds micro-ramped.
- [ ] Teleport audit (spawn/respawn/travel/warp/pool) + interpolation
      reset; 10 TPS exposure run PHY16.
- [ ] Device profile PHY14 + touch playtest PHY15 before any
      "movement feels right" claim. Gate 1A/Chapter 1 claims stay
      with their owners; this file claims none.

## 17. Open decisions

For Neonyne/studio (not assumed): **OD1** dash-through-enemies feel (60-Q3 — studio recommends
pass-through, Neonyne sees it in arena capture before lock); **OD2** any moving
platform/elevator/pushable prop in Chapter 1 (60-Q7/60-Q8 — recommend none); **OD3** fall damage ever
(recommend none Ch1); **OD4** named-NPC gentle collision exception (47 — 60 recommends reject,
§8.2). Engineering spikes (studio-owned): 60-Q1 engine, 60-Q2 step-up assist existence, 60-Q4 enemy blocking,
60-Q5 capsule radius, 60-Q6 hybrid hit resolution confirmation, snap/safe-margin final values. Camera
pitch is recorded (50 §2); does not block this file (§5.2).

---

## 18. Sources

Accessed 2026-12-27. URLs copied verbatim from search results; doc versions noted where the URL
carries them. Upstream Godot ≠ Blazium proof (§11.4). Internal files cited by relative link above.

- **S1** CharacterBody3D class reference (Godot 4.3): motion modes, defaults (`floor_max_angle` 45°,
  `floor_snap_length` 0.1, `safe_margin` 0.001, `max_slides` 6, `wall_min_slide_angle` 15°,
  `platform_on_leave`, platform layers), `move_and_slide` semantics.
  https://docs.godotengine.org/en/4.3/classes/class_characterbody3d.html
- **S2** Physics interpolation introduction (Godot 4.4): 3D since 4.4, off by default, tick logic
  requirement, teleport reset, 10 TPS test.
  https://docs.godotengine.org/en/4.4/tutorials/physics/interpolation/physics_interpolation_introduction.html
- **S3** PhysicsDirectSpaceState3D (Godot 4.2): `cast_motion` safe/ unsafe fractions,
  `intersect_shape`, `collide_shape`, `get_rest_info`, `max_results`.
  https://docs.godotengine.org/en/4.2/classes/class_physicsdirectspacestate3d.html
- **S4** First 3D game — killing the player (Godot 4.2): Area3D hitbox, monitoring/monitorable
  usage. https://docs.godotengine.org/en/4.2/getting_started/first_3d_game/07.killing_player.html
- **S5** Godot physics tutorial (layers = what I am, masks = what I scan; monitoring/monitorable;
  Jolt default note; tested 4.8 claim by author — secondary).
  https://godotlearning.com/blog/godot-physics-tutorial
- **S6** CharacterBody3D stairs failure + raycast/shapecast step-up approaches (secondary blog).
  https://bugnet.io/blog/fix-godot-characterbody3d-stairs-climbing-stuck
- **S7** Measured stair/ramp limits, Godot 4.7.1 both engines: 5–9 cm steps climb, ≥10 cm stop; 45°
  ramp engine difference.
  https://blog.pnscripts.com/blender-level-to-godot-4-collision-scale-and-sharp-textures
- **S8** Measured RigidBody tunnelling + `continuous_cd` (Godot 4.7 test by author): 0.22 m ball vs
  0.05 m wall rates, 120 TPS still tunnels.
  https://www.pixeldreamerstudio.com/learn/fast-ball-passes-through-goal-net-thin-wall-rigidbody3d-continuous-cd/
- **S9** Hitbox/hurtbox pattern + one-hit-per-activation failure case (secondary, Godot 4).
  https://pimlo.itch.io/dungeon-combat-kit-godot/devlog/1856651/godot-4-tutorial-hitboxes-and-hurtboxes-that-never-hit-the-same-enemy-twice
- **S10** Hades dash intangibility/thin-wall phasing (encyclopaedia summary — documentary, not
  measured). https://en.wikipedia.org/w/index.php?title=Hades_(video_game)&printable=yes
- **S11** Moving platform carry: AnimatableBody3D, sync_to_physics, `platform_on_leave` launch
  failure + DO_NOTHING fix (secondary). https://www.getcarve.app/guides/moving-elevator-glb-godot
- **S12** Death's Door fixed iso, dodge i-frames, no jump, elevation design; turning complaint
  (reviews). https://www.windowscentral.com/deaths-door-xbox-pc-review ·
  https://www.newgamenetwork.com/article/2457/deaths-door-review/
- **S13** Hades input buffering patch history + dash-cancel rule (secondary analysis of patch
  notes). https://teemo.dev/game-design/hades/systems/game-feel-and-juice/
- **S14** Alabaster Dawn dash/sprint strides, verticality, arenas (preview).
  https://www.gamespot.com/articles/this-new-action-rpg-feels-like-classic-zelda-with-better-combat/1100-6539836/
- **S15** Using Jolt Physics (Godot 4.4): experimental status then, Area-vs-static opt-in, joint
  limits, shape margin differences.
  https://docs.godotengine.org/en/4.4/tutorials/physics/using_jolt_physics.html
- **S16** GDQuest hitbox/hurtbox guide (Godot 4.5+ demo): Area pattern, layer/mask wiring.
  https://www.gdquest.com/library/hitbox_hurtbox_godot4/

Internal ground truth `[Observed]` at HEAD 6dff073 (2026-12-28, read-only): `game/project.godot`, `scenes/main.tscn`,
`scripts/main_3d.gd`, `scripts/combat3d/player_proto.gd`, `scripts/hd2d/elyra_hd2d_controller.gd`; playbooks
01/07/17/25/28/40/42/47/50/53/56 + BOUNDARIES.md ownership.
