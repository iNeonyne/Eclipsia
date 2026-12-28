# 17 — Enemy AI Workflow (Perception, Brains, Steering, Tokens)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Purpose and hard bounds; 2. Architecture: five layers, one direction of authority; 3. Choosing the brain technology; 4. Brain states: the shared skeleton; 5. Perception: senses with numbers you can say out loud; 6. Navigation and steering; 7. Isometric height: terraces, stairs, and the Y axis; 8. Encounter director: tokens, slots, cooldowns; 9. Roles and archetypes; 10. Data model: everything tunable, nothing buried. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project:** Eclipsia — 3D isometric story action RPG, Godot/Blazium
> (Blazium 0.9.149, Godot 4.8 line — see workflow 01), Android mobile-only (no desktop).
> **Companions:** 07 combat design (telegraphs/dash/forms — this file is the
> *brain* that drives those attacks), 01 iso camera/nav basics, 06 level
> design (arenas, ingress, safe pockets), 08 mobile performance.
> **Status of numbers:** **(L) Locked Eclipsia rule** from the brief,
> **(S) Sourced starting point** from a cited source, **(T) To-tune
> placeholder** to be replaced by playtest/simulation data. Never present
> (S)/(T) as locked canon. Canon + master directive win on conflict.

## 1. Purpose and hard bounds

Build enemies that feel alive and dangerous while staying **readable,
fair, and cheap on a phone**. The player who takes a hit must be able to
say what they saw, what they could have done, and why it was their fault.
Cleverness that the player cannot perceive is wasted budget; unfairness
the player *can* perceive is worse than simple AI.

Locked bounds every system below must enforce, not merely respect (L):

| Bound | Value | Enforced by |
|---|---|---|
| Enemies alive at once | **≤ 6** | Encounter director spawn queue (§8) |
| Simultaneous telegraphs (wind-ups that can hurt) | **≤ 3** | Attack-token pool (§8) |
| Telegraph floor, any damaging attack | **≥ 0.45 s** | Attack data validation (§10) |
| Player answers always available | **Dash + soft auto-aim** | Enemy tracking limits (§9.3) |

Design corollaries:

- With at most 6 bodies and 3 live threats, Eclipsia does **not** need
  crowd simulation, flow fields, or utility-AI scoring over dozens of
  options. It needs six well-staged individual decisions. Spend the
  budget on staging, animation, and sound, not on search depth.
- Difficulty comes from **combination and composition** (which questions
  are asked together, workflow 07 §2.4), shorter recovery, and tighter
  token pacing — never from shrinking a telegraph below the floor (L),
  removing a tell, or letting a fourth enemy wind up.
- Every AI state the player is expected to react to must be **visible or
  audible from gameplay zoom**. A state that only exists in a debug panel
  is a bug waiting for a playtester to find it.

## 2. Architecture: five layers, one direction of authority

Keep the layers separate so each can be tested, tuned, and replaced
without rewriting the others. Data flows down; events flow up.

```text
┌──────────────────────────────────────────────────────────────┐
│ 5. ENCOUNTER DIRECTOR  (one per encounter, not per enemy)    │
│    spawn queue (≤6 L) · attack tokens (≤3 telegraphs L) ·    │
│    pressure curve · ingress triggers · regional band (§11)   │
├──────────────────────────────────────────────────────────────┤
│ 4. PERCEPTION  (per enemy, staggered tick)                   │
│    sight cone + LOS · hearing/noise · damage memory ·        │
│    awareness meter · last-known position · pack alerts (§5)  │
├──────────────────────────────────────────────────────────────┤
│ 3. BRAIN  (per enemy: FSM / state chart / behaviour tree)    │
│    decides intent: patrol / investigate / chase / orbit /    │
│    wind up / strike / recover / stagger / flee / return (§4) │
├──────────────────────────────────────────────────────────────┤
│ 2. STEERING + NAVIGATION  (per enemy, physics tick)          │
│    NavigationAgent3D route · local steering/separation ·     │
│    orbit slots · arrive/flee shaping · height rules (§6–7)   │
├──────────────────────────────────────────────────────────────┤
│ 1. BODY + PRESENTATION  (per enemy)                          │
│    CharacterBody3D move_and_slide · animation state ·        │
│    telegraph marker/pose/sound · hitbox live only in active  │
└──────────────────────────────────────────────────────────────┘
```

Rules that keep the layers honest:

1. **The brain never moves the body directly.** It writes an *intent*
   (goal position or slot, desired speed band, facing wish, attack
   request). Steering turns intent into velocity; the body integrates it.
   This is what lets a simulation harness (§13) drive brains without
   rendering, and lets animation/feel tuning happen without touching
   decisions.
2. **The director owns anything scarce.** Tokens, spawn slots, and
   "who may be loud right now" (barks) are granted centrally. An enemy
   that decides on its own to attack is the classic route to six
   simultaneous swings.
3. **Perception is the only source of target knowledge.** The brain
   reads a blackboard (`target`, `last_known_pos`, `awareness`,
   `time_since_seen`) written by perception. Code that reads Elyra's
   live position for an enemy that cannot currently sense her is
   omniscience — it feels like cheating even when it is only a shortcut.
   The one legitimate exception is *committed* attacks: once a wind-up
   starts, its aim may track within strict limits (§9.3) because the
   telegraph is showing the player that tracking.
4. **Presentation mirrors state, never leads it.** Marker, pose, and
   sound are driven from the same phase timer that enables the hitbox
   (workflow 07 §3 Step 1). If the marker can disagree with the hitbox,
   it eventually will, in front of a player.

### 2.1 Scene shape per enemy (starting point, T)

```text
Enemy (CharacterBody3D)            enemy.gd — body, health, stagger
├── CollisionShape3D               capsule; hurtbox = this body
├── Visual (Node3D)                model/sprite rig, facing rotation
├── NavigationAgent3D              route + optional RVO avoidance (§6)
├── Perception (Node)              senses, awareness, blackboard writes
├── Brain (Node)                   FSM/state chart/BT player (§4)
├── AttackHitbox (Area3D)          monitoring = false outside ACTIVE
├── TelegraphMarker (Node3D)       pooled ground shape, shared material
└── Audio (AudioStreamPlayer3D)    class sound family, bark channel
```

One shared `CombatDirector` node per encounter (or one autoload-scoped
service reset per encounter) holds tokens, the roster, and metrics
logging. Enemies register on spawn, unregister on death/leash-return —
and token release must happen in that same cleanup path (§8.3).

## 3. Choosing the brain technology

Godot/Blazium ships no behaviour-tree or hierarchical-state-machine
runtime, so the choice is: hand-rolled FSM, or one of three addons.
All three addons below are MIT-licensed (S), but licence is not the
risk — **version coupling to the engine line is**. Eclipsia is on the
Godot 4.8 line via Blazium 0.9.149 (workflow 01), and AI addons are
exactly the kind of dependency that lags an engine bump or breaks an
Android export.

| Option | Shape | Strengths | Risks / costs |
|---|---|---|---|
| **Hand-rolled FSM** (GDScript enum + transition table) | States as code, transitions explicit | Zero dependency; trivially deterministic and unit-testable; enough for ≤6 enemies with shared archetypes | State explosion if every archetype grows unique substates; no visual debugger unless we build a state label overlay (cheap, §13) |
| **Godot State Charts** (derkork) | Hierarchical/parallel states as nodes, declarative guarded transitions, delayed transitions for cooldowns, built-in debug view; GDScript (S) | Hierarchy kills state explosion (e.g. `Alive > Combat > Windup`); inactive states don't tick; code touches one `StateChart` class, so removal is survivable (S) | Node-count per enemy (fine at 6); authoring in editor is slower for agents than text; verify 4.8/Blazium + Android export in the spike |
| **Beehave** (bitbrain) | Pure-GDScript behaviour tree; composites/decorators/leaves as scene-tree nodes; blackboard; runtime debugger; tick-rate control (S) | No native code, so export risk is low; tree-in-scene-tree is inspectable; cooldown/repeater decorators map to attack pacing | GDScript tick cost per tree (budget §12); 4.8 support was not confirmed in sources checked — verify; trees get wide when attack logic needs many guards |
| **LimboAI** (limbonaut) | C++ behaviour trees **and** hierarchical state machines, visual editor + debugger, blackboard plans; GDExtension or engine-module build (S) | Fastest tick; BT-inside-HSM hybrid is the most expressive option for bosses; polished debugger (S) | **Hard version coupling:** releases target specific Godot lines (e.g. 1.9.x → Godot 4.8, 1.8.x → 4.6/4.7 in sources checked, S); GDExtension must load in Blazium *and* in the Android export — unproven until spiked; module build means a custom engine, which conflicts with the stock-Blazium route |

### 3.1 Recommendation (phased, reversible)

1. **Chapter 1 / vertical slice: hand-rolled FSM + blackboard, shared
   across archetypes, parameterised by data (§10).** Six enemies, five
   archetypes, one boss pattern — an FSM with ~10 states covers it, is
   fully deterministic for simulation testing, and adds no dependency
   to the riskiest phase of the project. Build the debug overlay
   (state + awareness + token) on day one; that replaces most of what
   an addon debugger would give us.
2. **Spike State Charts and LimboAI in parallel, time-boxed, before
   committing** — only if a concrete pain appears (boss phases +
   summons + arena layers is the likely trigger). Spike exit criteria,
   all must pass: loads in Blazium 0.9.149 editor, exports to Android
   and runs on the test phone, one archetype rebuilt with identical
   behaviour, tick cost measured with 6 enemies (§12), and a written
   removal plan. A spike that only proves "it runs in the editor"
   proves nothing.
3. **Never mix two brain systems in one enemy.** BT-inside-HSM via
   LimboAI is one system; FSM-plus-Beehave is two debuggers, two
   blackboards, and no owner when they disagree.
4. Whichever is chosen, the **blackboard schema and intent interface
   (§2) stay ours**. If the brain is ever swapped, perception, steering,
   director, and presentation must not change. That interface is the
   insurance policy; keep it small and typed.

Utility AI (score every action, pick the best) is deliberately **not**
recommended here: with ≤3 simultaneous threats, scoring adds tuning
surface and nondeterministic-feeling choices without adding readable
behaviour. Revisit only for non-combat NPC routines, which are a
different problem.

## 4. Brain states: the shared skeleton

One skeleton for all archetypes; archetypes differ in parameters,
attack lists, and which optional states they enable (§9). Fewer, named,
player-legible states beat a bespoke graph per enemy.

```text
                 ┌──────────── damage / pack alert ───────────┐
                 ▼                                            │
  Dormant ──► Patrol/Idle ──► Suspicious ──► Chase/Engage ───┤
     ▲            ▲  ▲            │              │  │         │
     │            │  │            ▼              │  ├─► Orbit/Wait (no token)
  Return ◄── Search (LKP) ◄── lost sight        │  ├─► Windup ─► Active ─► Recovery
     ▲                                            │  └─► Reposition (ranged band)
     └────────────── leash exceeded ──────────────┘
  Any state ──► Stagger (poise broken) ──► Chase/Engage or Recovery
  Any state ──► Dead (release token, unregister, loot/story hook)
  Optional: Flee (low HP, cowardly archetypes) · Phase (boss, 66/33% L)
```

State contracts (entry / exit / player-visible signal):

| State | Enters when | Leaves when | Player must see/hear |
|---|---|---|---|
| Dormant | Spawned off-stage, encounter not triggered | Ingress trigger | Nothing (not yet in play); spawn-in must itself be telegraphed if on-screen (rise/portal/bark, never pop-in beside Elyra) |
| Patrol/Idle | Encounter live, no stimulus | Awareness > suspicious threshold | Legible route or idle fidget; facing shows cone direction |
| Suspicious | Partial awareness or noise | Awareness full → Chase; decays → Patrol | Stop, turn toward stimulus, "?"-equivalent pose/sound (diegetic, not UI text) |
| Chase/Engage | Target confirmed | In attack band + token → Windup; no token → Orbit; sight lost → Search; leash → Return | Alert bark/pose once per enemy, weapon raised, faster gait |
| Orbit/Wait | Wants to attack, no token (§8) | Token granted; target leaves band | Circling at slot radius, taunt/pacing animation — threat displayed, not hidden |
| Windup | Token held, in range/arc, cooldown ready | Timer → Active; interrupted (if interruptible) → Stagger/Recovery | **Telegraph: pose + ground marker + sound, ≥0.45 s (L)** |
| Active | Windup elapsed | Hit window closes | Strike pose, marker flash/edge snap, impact sound; hitbox live only here |
| Recovery | Active ends | Timer → Chase/Orbit; token released at defined point (§8) | Off-balance slump, marker gone — the punish window is visible |
| Search | Sight lost, LKP held | Reacquire → Chase; budget expires → Return | Moves to LKP, looks around — searching reads differently from patrolling |
| Return | Leash exceeded / search expired | Arrives home → Patrol | Disengages visibly; ignores new stimuli until home (except damage) to stop leash ping-pong |
| Stagger | Poise broken by player hits | Timer → Chase (with brief stagger immunity, T) | Flinch/knockback, distinct sound; token released immediately |
| Flee | HP threshold (archetype opt-in) | Reaches safe point / cornered → Chase | Turns and runs — must not flee through the camera or into another encounter's trigger |

Transition discipline:

- **Hysteresis everywhere a threshold is crossed both ways** (aggro
  range < lose range, suspicious enter > exit, ranged band inner <
  outer). Without it, enemies flicker on boundaries and players read
  flicker as bugginess.
- **Minimum state dwell times** (T: 0.25–0.5 s for Chase/Orbit/Search)
  so a brain cannot oscillate faster than animation can show.
- **Interrupt priority is explicit:** Dead > Stagger > leash-Return >
  Windup-completion. Decide per attack whether Windup is interruptible
  (workflow 07); uninterruptible wind-ups need longer telegraphs and
  visible poise (armour flash) so the player learns "don't try".
- **Bosses reuse the skeleton** with a phase layer on top (66% / 33%
  HP, L): phase changes swap the attack pool and add one mechanic
  (workflow 07 §2.8); they do not get a second bespoke brain.

## 5. Perception: senses with numbers you can say out loud

Perception answers three questions only: *is there a target, where was
it last confirmed, and how sure am I?* Everything else is brain.

### 5.1 Sight

- **Cone + range + line of sight**, all three required for full
  confirmation. Starting values (T, tune at iso zoom): cone ~100–120°
  (wider than a stealth game — this is an action RPG, enemies should
  join fights they can see), sight range ~12–16 m (inside one screen;
  an enemy that aggros from off-screen attacks from off-screen),
  close-range bubble ~2.5–3 m that ignores the cone so Elyra cannot
  stand on an enemy's shoulder unnoticed (S pattern).
- **LOS ray** from enemy eye height (~1.4–1.7 m, T) to Elyra's chest,
  against the occluder layer only (walls, large props, terrain) —
  never against other enemies or Elyra's own shards. One ray per
  perception tick is enough at this scale; multi-ray (head/chest/feet)
  is stealth-game fidelity we do not need (S contrast).
- **Height matters in iso** (§7): an enemy on a terrace sees over a
  low wall that blocks an enemy below it. Eye height + LOS ray gives
  this for free *if* occluder collision matches the visual silhouette.
  A decorative railing with full-height collision creates invisible
  blindness; audit occluders against art (workflow 06).
- **Awareness meter, not a binary switch** (S pattern): 0–100,
  filling faster when Elyra is close, moving fast, or dashing;
  draining slower than it fills when sight breaks. Thresholds:
  ~30 → Suspicious, 100 → Chase. In practice most Chapter 1 enemies
  should confirm quickly once Elyra is in the open (fill ≤0.5 s at
  mid-range, T) — the meter exists to make *edges* graceful (brief
  glimpses, orchard rows, doorway crossings), not to make a stealth
  game. Damage taken sets awareness to 100 instantly: being hit by an
  unseen attacker must aggro, or ranged Elyra play becomes free.
- **Facing is information.** The cone follows the visual model's
  facing, and turn rate is capped (T: 180–360°/s by archetype) so the
  player can read where an enemy is looking and slip past a patrol.
  Instant snap-turning to Elyra is omniscience with extra steps.

### 5.2 Hearing and noise

- Gameplay emits **noise events** `(position, radius, kind)`: sprint/
  dash landing (small), shard skills and ultimates (large), breaking
  props, boss roars, a dying enemy's cry. Enemies inside the radius
  gain awareness and a stimulus position; they do **not** gain a
  confirmed target through walls.
- Noise is how fights escalate honestly: Elyra's ultimate in the
  orchard pulling the next patrol is fair *because* the player caused
  a loud event and hears the answering barks. Silent chain-aggro
  through three rooms is not.
- Cap hearing through occluders with a simple rule (T): if LOS is
  blocked, effective radius ×0.5. Full acoustic modelling is out of
  scope; a stated approximation beats an accidental one.

### 5.3 Memory, last-known position, search

- While sight is confirmed, `last_known_pos` updates every perception
  tick. When sight breaks, the enemy chases the LKP, then searches:
  check LKP, then 2–3 nearby points biased along Elyra's last seen
  velocity, inside a hard budget (T: 4–8 s for action-RPG pace — far
  shorter than stealth-game searches, S contrast), then Return.
- **Memory decays; it does not expire silently.** Search → Suspicious
  → Patrol is the de-escalation path, each step visible (§4). An enemy
  that snaps from hunting to idle the frame a timer ends looks broken.
- The brain must never steer to Elyra's live position while in Search.
  Pathing to the LKP uses navigation (§6) — straight-line steering
  into the wall between enemy and LKP is the single most common
  "dumb AI" screenshot; navmesh routing to LKP is the fix.

### 5.4 Pack alerts and aggro sharing

- When an enemy confirms Elyra, allies within a pack radius (T:
  8–12 m, same encounter group only) are raised to **Suspicious with
  the stimulus position**, after a short delay (T: 0.3–0.6 s) — not
  straight to Chase. They still confirm with their own senses. This
  gives the player a beat to break the chain and makes one mistake
  survivable (S pattern).
- Encounter groups are authored, not emergent: an enemy belongs to
  exactly one encounter id; alerts never cross encounter boundaries,
  doors, or height bands (§7) unless the encounter design says so.
  Open-world neighbours joining because a radius overlapped is how
  a 6-enemy cap (L) gets silently violated in spirit.
- **Leash:** each enemy has a home (spawn/patrol anchor) and leash
  radius (T: 18–25 m, authored per encounter). Beyond it: Return,
  threat cleared, ignore stimuli until home (damage still re-aggros).
  Optional heal-on-return only where kiting exploits are proven in
  playtest — default off, it feels punitive when discovered.
- **Target choice is trivial by design:** one player. The only
  targeting decisions are *whether* Elyra is confirmed and *where* to
  aim a committed attack (§9.3). Do not build a threat table for a
  single-player game; if summons/allies ever exist, revisit then.

### 5.5 Perception tick budget

Perception runs on a **staggered tick**, not every physics frame:
each enemy checks senses every 0.1–0.2 s (T) with a per-enemy phase
offset, cheap distance test before any raycast. At ≤6 enemies this is
nearly free, but the habit protects the open world, where dormant
patrols exist outside encounters (§12). Wind-up/active timing, by
contrast, is physics-frame exact — fairness timers never stagger.


## 6. Navigation and steering

Navigation answers *which route*; steering answers *how the body moves
along it this frame*. Conflating them produces enemies that vibrate on
waypoints, orbit Elyra forever, or stack into one capsule.

### 6.1 NavigationAgent3D contract (Godot/Blazium)

- `NavigationRegion3D` + baked `NavigationMesh` describe where an
  agent's **centre** may stand; `NavigationAgent3D` (child of the
  enemy) requests a path to `target_position` and yields the next
  waypoint via `get_next_path_position()`; **our code** sets velocity
  and calls `move_and_slide()` — the agent never moves the body (S).
- Call `get_next_path_position()` **once every physics frame** while
  following a path; it advances internal waypoint logic (S). Wait one
  physics frame after spawn/region changes before the first query —
  the navigation map syncs on physics frames, and querying early
  returns empty paths that look like AI bugs (S).
- **Repath on change, not on a timer alone:** set a new target when
  the goal moved beyond a threshold (T: 1.0–1.5 m), the state changed,
  or the path finished/stalled. Resetting the path every frame can
  make the actor stutter or spin (S). A slow safety repath (T: 1 s)
  catches dynamic blockers.
- Tune `path_desired_distance` (waypoint acceptance, T: 0.4–0.6 m) and
  `target_desired_distance` (arrival, per intent: attack band, slot,
  patrol point) separately. Defaults of 1.0 m are too coarse for melee
  positioning at iso scale (S defaults noted, T values ours).
- **Stall detection is mandatory:** if commanded speed > threshold but
  actual displacement over 0.5 s is near zero, the enemy is wedged —
  repath once, then sidestep to a nearby navmesh point, then (last
  resort) fade-teleport to the nearest valid point *only if
  off-screen*. A wedged enemy in view destroys encounter credibility
  faster than any balance error. Log every stall with position (§13).

### 6.2 Baking the navmesh for iso levels

Bake parameters describe the body the mesh is legal for (S):

| Parameter | Meaning | Eclipsia starting point (T) |
|---|---|---|
| `agent_radius` | Clearance eroded from walls/ledges at bake | 0.45–0.55 m (body capsule + small margin) |
| `agent_height` | Minimum vertical clearance | ~1.8 m; must be a multiple of `cell_height` or it rounds up |
| `agent_max_climb` | Step height joined across surfaces | Match authored step/terrace risers (measure, §7) |
| `agent_max_slope` | Steepest walkable incline | Just above steepest authored ramp; not the 45° default if ramps are gentler |
| `cell_size` / `cell_height` | Bake voxel resolution; must match the navigation map | 0.25 m default; finer only where doorways demand it (bake cost + mesh size) |

Rules:

- **One bake profile per body class.** If a large brute (radius 0.8 m)
  shares a mesh baked for 0.5 m, it will path through gaps it cannot
  physically fit and wedge. Either bake for the largest body that
  uses the area, use separate navigation layers/regions per class, or
  keep brutes in authored arenas with hand-checked routes. Decide per
  archetype in its brief (§9), not after it wedges in a doorway.
- The avoidance radius (§6.3) is **not** the bake radius: bake radius
  is legality (doorways), avoidance radius is preferred spacing and
  may be slightly wider (S).
- Bake from collision that matches visuals; decorative geometry with
  no collision must not carve the mesh, and invisible blockers must
  carve it. Re-bake is part of level change checklists (workflow 06);
  a stale navmesh after moving a wall is a silent AI regression.
- Debug with visible navigation + path lines in editor runs; verify
  connectivity between every spawn, patrol point, LKP-search area, and
  Elyra's likely positions **before** art polish. Unreachable patrol
  points are found by the connectivity test (§13), not by players.
- Runtime re-baking (destructibles, opened gates) is allowed but
  budgeted: bake on a thread, swap regions, and never during a
  telegraph. Prefer authored region enable/disable toggles for doors
  and bridges — cheaper and deterministic.

### 6.3 Local steering: separation, arrive, orbit

On top of the nav waypoint, blend small steering terms (all XZ-plane;
height handled by body physics + §7):

```text
desired = seek/arrive(waypoint or slot)
        + separation(neighbours within ~1.2 m, strongest term)
        + slot-keeping (orbit tangent + radial correction, §8.2)
        + wall-slide bias (context probes, only if needed)
velocity = move_toward(velocity, desired * speed, accel * delta)
```

- **Arrive, don't seek, for stopping goals:** taper speed inside an
  arrive radius so enemies settle into attack band/slot instead of
  overshooting and orbiting Elyra (S). Seek is only for through-goals
  (charge attacks, flee paths).
- **Separation is non-negotiable** even with RVO avoidance: six
  enemies converging on one point must read as six bodies. Options:
  (a) `NavigationAgent3D` avoidance (`avoidance_enabled`, radius,
  neighbour distance/count, time horizon; feed desired velocity, use
  the `velocity_computed` safe velocity, S), or (b) hand-rolled
  separation from the director's roster (≤6 distance checks — trivial
  cost, fully deterministic, easier to simulate). **Start with (b);**
  adopt RVO only if playtests show stacking that separation + slots
  cannot fix, because RVO output can push agents off-mesh and its
  tuning interacts with `max_speed` assumptions (S). If RVO is used,
  cap `neighbor_distance` and `max_neighbors` — defaults (50 m / 10)
  are crowd-scale, not six-enemy scale (S defaults, T caps ours).
- **Context steering** (interest/danger rays in 8 directions, S) is a
  tool for cluttered spaces without good navmesh. With authored
  navmesh + slots it is usually redundant; add danger probes only
  where enemies must skirt dynamic props, and budget the rays (§12).
- **Turn rate and acceleration are characterisation:** a brute that
  pivots instantly feels weightless and unfair; a skirmisher that
  cannot turn feels broken. Per-archetype caps (T) on turn °/s and
  accel, applied in steering, shown in animation (lean, footwork).
- **Facing ≠ velocity:** orbiters face Elyra while strafing; chargers
  face their charge line; searchers face their look points. The brain
  supplies a facing wish; steering rate-limits it.

## 7. Isometric height: terraces, stairs, and the Y axis

Iso cameras hide height differences that gameplay must respect. Most
"AI is cheating / AI is stuck" reports in iso games are height bugs.

1. **Height bands.** Author each encounter area into walkable height
   bands (ground, terrace, balcony, ford bed…). Perception, pack
   alerts, attack legality, and token priority all check band
   compatibility: a melee enemy one band below Elyra with no stair
   route is *not* in attack range even if XZ distance is 1 m. Attack
   range checks use 3D distance **and** `|ΔY| ≤ attack.max_height_delta`
   (T: ~0.6 m melee, larger for ranged with LOS).
2. **Stairs and ramps are navmesh, not hope.** `agent_max_climb` and
   `agent_max_slope` (§6.2) must join the surfaces the level designer
   intended, and only those. Verify each stair/terrace edge in the
   connectivity test: path exists up, path exists down, no path off a
   ledge the design calls a wall. Ledge drops, ladders, and jumps are
   explicit `NavigationLink3D` connections with their own traversal
   animation/state — never emergent from a generous climb value.
3. **Ground markers on slopes and steps.** The telegraph shape is
   projected onto the walkable surface (decal/shader conforming to
   terrain), clipped at band edges, and must match the damage volume's
   XZ footprint at Elyra's height. A marker that renders on the
   terrace while the hitbox covers the ground below (or vice versa)
   breaks the marker = damage contract (workflow 07). Test every
   attack on flat, ramp, stair, and band-edge placements.
4. **Occlusion asymmetry.** South-side walls/props hide enemies and
   markers from the iso camera. AI rules: no wind-up may *start*
   while the enemy is fully occluded from camera unless its marker +
   sound are already readable; spawns/ingress prefer visible edges;
   ranged enemies reposition to LOS rather than firing through
   canopy/walls. Pair with level rules (workflow 06: no tall
   occluders in south lanes of combat areas).
5. **Separation and slots ignore Y only within a band.** Two enemies
   on different terraces at the same XZ are not neighbours; separation
   checks include `|ΔY|` so they don't shove each other through a
   retaining wall.
6. **Falling and knockback off bands:** if knockback pushes an enemy
   off its band, it lands, takes a beat (recovery/stagger, T), and
   repaths — it does not slide up the wall back to its slot. Elyra
   knocking an enemy off a terrace is a legitimate, satisfying answer;
   the AI must honour it instead of undoing it.
7. **Flying/hovering archetypes** (if any) still path on a height
   offset above the navmesh with band rules for attacks; free 3D
   flight pathfinding is out of scope for Chapter 1.

## 8. Encounter director: tokens, slots, cooldowns

The director is where fairness is *enforced*. Individual enemies ask;
the director decides who may threaten Elyra, when, and from where.

### 8.1 Attack tokens (≤3 telegraphs, L)

- An enemy may enter Windup **only while holding a token**. Pool size
  = 3 (L), but composition usually runs below it: 2 melee + 1 ranged
  is a readable default (T); a brute/boss heavy attack may cost 2
  tokens (S pattern) so one big question replaces two small ones.
- **Separate sub-pools by threat kind** (melee / ranged / area) inside
  the total cap, so three ranged wind-ups cannot crowd out all melee
  pressure or vice versa. Sub-pool sizes are encounter data (T).
- **Grant spacing:** even with tokens free, stagger grants so two
  impacts cannot land on the same frame (S pattern; T: ≥0.3 s between
  grants, and predicted impact times ≥0.35 s apart). The player
  answers threats *sequentially* — dash, reposition, dash — which is
  exactly the skill Eclipsia tests.
- **Priority scoring** for the next grant, highest first (T weights):
  in camera view and in Elyra's facing hemisphere; in its preferred
  band/range already (no long walks with a token held); longest
  waiting (anti-starvation); archetype weight (support/brute slightly
  up); recently attacked (penalty, so the same enemy cannot monopolise).
  Deterministic tiebreak by enemy id — simulation replays must match.
- **Token hold limits:** a token expires if Windup hasn't started
  within T: 1.5–2.5 s (path blocked, Elyra kited away) and returns to
  the pool. No enemy may hold a token while searching, returning, or
  staggered.
- Difficulty (§11) may change *pacing* (grant spacing, sub-pool mix,
  cooldowns) but never the pool ceiling (L) or telegraph floor (L).

### 8.2 Orbit slots: what tokenless enemies do

Waiting must look like menace, not idling. Each engaged enemy without
a token is assigned a **slot**: an angle around Elyra at its preferred
radius (melee T: 3.5–5 m, varied per enemy so the ring isn't a
perfect circle; ranged: its firing band, §9). Slots are assigned by
the director to spread angles (avoid two enemies sharing a lane),
prefer the camera-visible hemisphere, and reassign slowly (T: on
grant/death/large Elyra movement, with hysteresis) so enemies don't
shuffle constantly. Slot movement = radial correction + slow tangent
drift (direction per enemy, occasionally reversing) + separation
(§6.3). Tokenless enemies may taunt, bark (throttled, one speaker at
a time), and feint *without* a telegraph marker — feints must never
borrow the danger shape/colour, or real telegraphs stop meaning
anything (workflow 07 §2.2).

### 8.3 Cooldowns, at three levels

| Level | What it paces | Starting point (T) |
|---|---|---|
| Per-attack cooldown | Same move again (boss pools, ranged shots) | 1.5–4 s by power; starts at Recovery end |
| Per-enemy attack cooldown | Any attack by this enemy | 0.8–2 s after Recovery; prevents token re-grant to the same enemy instantly |
| Director grant spacing / reuse delay | Global threat rhythm | ≥0.3 s between grants; a returned token rests briefly before reuse in calm phases, not at all in peak phase (pressure curve) |

Cooldowns run only while the enemy is engaged (a patrol enemy's first
attack after aggro should not be delayed by a cooldown that ticked
during patrol — or, deliberately, a short first-attack delay after
aggro, T: 0.4–0.8 s, gives the player the "I see you" beat; choose
per archetype and state it in the brief). **Token release is
guaranteed** on: Recovery end (normal), stagger, death, leash-return,
state exit for any reason, encounter reset. Implement release in one
cleanup function called from every exit path, and assert in debug
builds that pool + held = 3 (L) every frame. A leaked token silently
turns a 3-threat fight into a 2-threat fight; a double-release turns
it into an unfair one. Both are P0 bugs.

### 8.4 Spawning and ingress

- Alive cap 6 (L) includes dormant-but-present enemies in the
  encounter area; further waves queue behind triggers (HP threshold,
  kill count, Elyra crossing a line, timer) and enter from authored
  ingress points (doors, ford banks, orchard rows) with a readable
  arrival (sound + visible entry), never materialising inside Elyra's
  dash radius or behind south occluders.
- Pressure curve per encounter (workflow 07): ramp → pocket → peak →
  resolution. The director implements it as phases adjusting grant
  spacing/sub-pools/ingress, authored in encounter data — not as
  emergent hope.
- Encounter reset (Elyra death → sanctuary, canon) restores roster,
  tokens, cooldowns, and awareness to authored initial state;
  half-alerted leftovers after respawn are a fairness bug.

## 9. Roles and archetypes

Archetypes are **questions** (workflow 07 §2.4). Each needs: fantasy,
the question, preferred band/range, attacks (each ≥0.45 s telegraph,
L), token cost, counters Elyra has, teach-alone moment, and failure
look (what it must never do). Build one per question before variants;
variants change the question, not only HP.

| Archetype | Question it asks | Behaviour signature | Token / pacing | Counterplay to protect |
|---|---|---|---|---|
| **Skirmisher / fodder** | "Can you manage space and count?" | Fast approach, short melee combo, orbits close, low poise | 1 token, short cooldown; the filler between bigger questions | Dash through, wide Scythe arcs, stagger interrupts |
| **Brute / tank** | "Can you commit to a long punish?" | Slow advance, huge telegraphed arcs/slams, high poise, armour flash on uninterruptible wind-ups | Heavy attack costs 2 tokens; long recovery = the reward | Bait, dash out, punish recovery; never a pure HP sponge — needs stagger/weak-point mechanic |
| **Ranged / caster** | "Will you move and switch targets?" | Holds firing band (T: 7–11 m), strafes, repositions when Elyra closes or LOS breaks; projectile/area telegraphs with travel time | Ranged sub-pool; longer per-attack cooldown | Close distance, break LOS, dash the projectile line; must not fire from occlusion or off-screen without audio + edge cue |
| **Charger / lunger** | "Can you sidestep a line?" | Lines up at mid-range, long line telegraph, committed charge, wall-crash stagger if it misses into geometry | 1–2 tokens by damage; long reposition cooldown | Sidestep/dash across the line; baiting into walls is a designed answer, so crash state must exist |
| **Support / buffer** | "Will you prioritise me?" | Stays behind allies, heals/buffs/shields with visible channel telegraph on the *ally*; flees when cornered | Support actions consume a token too (a heal is a threat); capped concurrent buffs | Target-switch, interrupt the channel; buff must be visible and removable, never invisible stat inflation |
| **Exploder / volatile** | "Will you keep your distance?" | Approaches, arms with growing marker + rising sound, detonates; death may arm a smaller blast if telegraphed | 1 token from arming start (the telegraph *is* the attack) | Dash away, kill at range, knock it into its allies; blast marker = exact radius, always |
| **Stalker / flanker** (later chapters) | "Are you watching your back?" | Prefers slots outside Elyra's facing, attacks from flank after a longer, louder telegraph | 1 token; grant priority penalty when off-camera (director compensates, §8.1) | Audio cue + marker must compensate for off-facing origin; never silent backstab damage |
| **Boss / mini-boss** | "Have you learned the combination?" | Phase pools at 66/33% (L), no-repeat attack selection, arena layers, summons inside caps (L) | May hold 2 tokens for signature attacks; summons share the pool | Phase 1 teaches, later phases combine (workflow 07 §2.8); debug phase-start required |

Composition guidance (T): 2–3 questions per encounter; teach each
archetype alone first; escalate by combining known questions and
tightening pacing, not by stat inflation. A roster where every enemy
is a skirmisher with different HP is one question asked six times.

### 9.1 Attack selection inside an archetype

Weighted choice among attacks whose range/arc/cooldown conditions are
met, with no-repeat for bosses and a repeat penalty for regulars.
Conditions are checked *before* requesting a token (don't hold a
token while discovering no attack is legal). Randomness uses a seeded
per-encounter RNG so simulation runs reproduce (§13); weights are
data (§10), not code branches.

### 9.2 Stagger, poise, and interruption

Poise threshold per archetype; player hits accumulate stagger damage
(decaying over time, T); break → Stagger state, token released,
brief stagger immunity after so Dual Blades cannot stun-lock. Which
wind-ups are interruptible is per-attack data with a visible tell
(poise flash vs. armour flash). Elyra's form identity matters:
Dual Blades builds stagger fast, Scythe breaks in fewer hits (T,
workflow 07) — enemy poise values are tuned against that, not in
isolation.

### 9.3 Respecting dash and soft auto-aim

- **Aim commits at wind-up start** (or a defined tracking window early
  in wind-up) with a capped tracking turn rate (T: brute ~45°/s,
  skirmisher ~120°/s). After commit, the marker shows the final area
  and does not follow Elyra. Perfect tracking through a dash is the
  fastest way to teach players that dashing doesn't work.
- **Dash is not read by the AI.** Enemies do not gain awareness,
  accuracy, or token priority because Elyra dashed; they may react to
  the *result* (new position) through normal perception. Anti-dash
  attacks (delayed second swing covering the dash landing) are
  authored attacks with their own telegraphs, introduced late and
  taught alone — never a hidden property of basic attacks.
- **Soft auto-aim needs stable targets:** enemies in Windup/Active do
  not teleport, swap slots, or jitter; slot reassignment (§8.2) is
  slow and never during Elyra's attack steering window. An enemy that
  slides sideways out of a committed combo feels like the game
  stealing hits.
- Recovery windows (T: 0.5–1.0 s, workflow 07) are sized so
  dash-out → punish is real for every form, including slow Scythe.

## 10. Data model: everything tunable, nothing buried

```text
EnemyData (Resource):  id, archetype, hp, poise, speed_bands{patrol,chase,orbit},
                       turn_rate, accel, capsule_radius, nav_class,
                       sight_range, sight_cone_deg, bubble_radius,
                       hearing_mult, awareness_fill/drain, pack_radius,
                       leash_radius, search_budget_s, attacks[],
                       token_cost_default, bark_set, loot/story hooks
AttackData (Resource): id, windup_s (>=0.45 L, validated), active_s,
                       recovery_s, cooldown_s, range_band[min,max],
                       arc_deg, max_height_delta, telegraph_shape,
                       radius/length/angle, damage, knockback,
                       interruptible, tracking_turn_rate, commit_at_s,
                       token_cost, token_pool(melee/ranged/area),
                       pose_anim, marker_scene, audio_cue, danger_tier
EncounterData:         id, region_band, roster[(enemy, spawn, ingress_trigger)],
                       max_alive (<=6 L, validated), token_pools{melee,ranged,area}
                       (sum <=3 L, validated), grant_spacing_s,
                       pressure_phases[], safe_pocket, exit_lanes, reset_policy
RegionBandData:        band_id, level_range[min,max], stat_mult_curve,
                       composition_table, variant_unlocks (§11)
```

Validation on load (debug + CI): windup ≥ 0.45 (L); token pools sum
≤ 3 (L); roster alive ≤ 6 (L); every attack has marker + pose + sound;
every spawn/patrol point is on navmesh and connected (§13). A data
file that violates a locked bound fails loudly at load, not quietly
in a playtest.


## 11. Difficulty and regional scaling

Eclipsia is open-world with an ordered main-quest chain and regional
bands (canon). Enemy difficulty must make geography readable: a
dangerous place looks dangerous, returning stronger feels stronger,
and wandering early is risky but not a wall of invisible numbers.

### 11.1 Bounded regional bands (recommended model)

- Each region/subregion has an authored **level band** `[min, max]`
  tied to expected arrival (S: bounded hybrid scaling). Encounters
  scale *inside* the band only — e.g. enemy level =
  `clamp(elyra_level + offset, band_min, band_max)` with offset ≤ 0
  for story-route areas (T) — and freeze or soften after first
  discovery so return trips show growth.
- **Scale the encounter, not just the stat block** (S): inside the
  band, higher rolls swap in variants (armoured skirmisher, caster
  with a second spell), richer compositions, and better rewards.
  HP/damage-only scaling makes every region feel identical and turns
  fights into sponges; composition scaling teaches new questions.
- Keep a few deliberately **over-band** places (a corrupted ruin off
  the Chapter 1 road) and **under-band** safe pockets (Briarford
  plaza: no combat, workflow 06/07). Their danger/safety is
  communicated by art, barks, quest text, and enemy silhouette —
  never discovered by dying to a reskinned fodder with 10× damage.
- Scale from **combat-relevant power** (level + crystal progression),
  not total character level alone, so non-combat progression cannot
  silently make fights harder (S caution).
- Bosses and story encounters are **fixed** (authored stats, phase
  pools), with at most a narrow band adjustment. A story boss that
  scales to whatever Elyra did before it cannot be taught or tuned.

### 11.2 What difficulty settings may and may not touch

| Lever | Easy | Normal | Hard | Never (L) |
|---|---|---|---|---|
| Telegraph duration | ×1.3–1.5 (T) | ×1.0 | ×0.9, still ≥0.45 s floor | Below 0.45 s; removing a channel |
| Grant spacing / cooldowns | Longer | Baseline | Shorter | Pool > 3; alive > 6 |
| Enemy damage / HP | ×0.6–0.8 (T) | ×1.0 | ×1.2–1.4 (T) | One-shot basic attacks |
| Recovery (punish window) | Longer | Baseline | Shorter | Zero punish window |
| Composition | Fewer simultaneous questions | Baseline | Added variant/question | Untaught archetype debut in a crowd |
| Awareness fill / pack radius | Slower/smaller | Baseline | Faster/larger | Omniscience; cross-encounter chain-aggro |

Harder = less recovery, tighter pacing, richer composition (S
principle: shorten the punish window and add questions, keep wind-ups
readable). Accessibility options (marker contrast/colour, shake,
buffer leniency — workflow 07) are separate from difficulty and never
gated behind it.

### 11.3 Anti-frustration valves (authored, visible)

- Repeated deaths to one encounter may offer (never silently apply):
  longer telegraphs for that encounter, an extra sanctuary/shrine
  hint, or a story-consistent assist. Silent dynamic difficulty that
  players detect destroys trust in every other number.
- Mercy rules already in combat (post-hit i-frames, workflow 07) are
  part of AI fairness: token grants pause briefly after Elyra takes a
  hit (T: 0.4 s) so a second impact cannot chain during hit-stun.

## 12. Performance on mobile

Six engaged enemies is a small load; the open world around them is
the risk. Budget AI so it never becomes the frame's problem
(workflow 08 owns renderer/device budgets; this section owns AI cost).

- **Tick tiers by relevance:**
  | Tier | Who | Brain | Perception | Steering/nav |
  |---|---|---|---|---|
  | Engaged | In encounter, aware | Every physics frame (timers exact) | 0.1 s staggered | Every physics frame |
  | Nearby | In encounter area / patrol, unaware | 0.2–0.5 s | 0.2 s staggered | Physics frame only while moving |
  | Dormant | Outside encounter/streaming radius | Off (state frozen) | Off | Off; body physics sleeping/disabled |
  Tier changes are director/streaming decisions with hysteresis, never
  per-frame distance flicker.
- **Stagger everything periodic** (perception rays, repaths, slot
  reassignment, bark checks) with per-enemy phase offsets; six
  enemies doing raycasts on the same frame is a self-inflicted spike
  (S: spreading periodic work cuts worst-frame cost sharply).
- **Cheap tests before expensive ones:** squared-distance → cone dot
  product → LOS ray only if both pass. Cache node references at
  ready; no scene-tree searches, string lookups, or allocations in
  per-frame AI code; reuse arrays/dictionaries for neighbour lists.
- **Physics bodies:** one capsule per enemy; hitbox `Area3D`
  monitoring only during Active (§2.1); telegraph markers pooled and
  shared-material (no per-enemy shader instances); projectiles pooled.
  Sleeping/dormant bodies must not generate collision pairs.
- **Navigation cost:** paths are short and few; the risk is repath
  storms (everyone repathing when Elyra crosses a cell). Repath
  thresholds (§6.1) + stagger solve it. Navmesh size is a memory/
  streaming cost: bake per region/chunk aligned with world streaming,
  not one continent-wide mesh.
- **Animation** is usually the real per-enemy cost (skinning, blend
  trees). AI states should drive a small shared animation graph;
  distant/dormant enemies freeze or LOD animation before AI logic is
  ever cut — a frozen patrol at 40 m is invisible, a stupid engaged
  enemy at 4 m is not.
- **Measure on device:** AI + physics CPU with 6 engaged enemies in
  the heaviest Chapter 1 arena, on the test phone, in a thermal soak
  (workflow 08), reporting p95/worst frame — not editor FPS. Target
  (T): AI logic < 1 ms/frame engaged, no AI-caused frame > 2× median.
  If physics tick rate is ever lowered for performance, telegraph/
  active timing must be re-validated frame-by-frame — fairness timers
  are specified in seconds and must survive tick changes.

## 13. Testing and simulation

AI bugs are timing bugs; they need harnesses, not hope.

### 13.1 Deterministic simulation harness (headless)

- Run encounters without rendering: fixed physics tick, seeded RNG
  (attack choice, slot drift, bark selection), scripted Elyra bots.
  Same seed + same inputs ⇒ same outcome; a failing seed is a
  reproducible bug report.
- **Bot policies** (each exposes a different failure):
  | Bot | Behaviour | Catches |
  |---|---|---|
  | Stationary | Stands in arena | Token leaks, telegraph overlap, DPS/time-to-kill, impact spacing |
  | Kiter | Runs a fixed loop, never attacks | Leash, stall/wedge, search/return, slot stability |
  | Dasher | Dashes on telegraph start (reaction-delayed variants: 0.25/0.4 s) | Telegraph fairness: escapable at human reaction + dash startup? |
  | Brawler | Soft-aim attacks nearest, dashes sometimes | Stagger lock, poise tuning, form usage, clear time |
  | Wanderer | Random walk with seed | Wedges, navmesh holes, band-edge falls, chain-aggro |
- **Assertions every run:** alive ≤ 6 (L); live telegraphs ≤ 3 (L);
  every wind-up ≥ 0.45 s (L); impact spacing ≥ grant-spacing rule;
  token pool conservation (§8.3); no enemy wedged > 2 s; no attack
  started while attacker fully occluded without marker+sound; no
  damage outside Active phase. Any assertion failure fails CI with
  seed + encounter id.
- **Metrics per encounter:** clear time, damage taken by bot policy,
  hits by attack id with warning-visible duration, token wait time
  distribution, state occupancy (enemies stuck in Orbit/Search are
  tuning smells), stall count/positions, repath count.

### 13.2 Static and editor checks

- Navmesh connectivity: every spawn, patrol point, ingress, and
  search point reachable from every other point in its encounter;
  band edges join only where authored (§7). Run on level save/CI.
- Data validation (§10) in CI; archetype brief completeness (teach
  moment, counters, failure look) in review.
- Debug overlay in development builds: per-enemy state, awareness,
  token holder highlight, slot positions, LKP marker, nav path,
  height band. Toggleable, never in release UI. Most AI tuning
  sessions should be watchable with the overlay on and the game
  slowed to 0.25×.

### 13.3 Human playtest protocol

- **Naive testers, teach-alone first:** first encounter with each
  archetype/attack in isolation; afterwards the tester describes the
  tell and the counter unprompted. If they cannot, the telegraph —
  not the tester — failed (workflow 07).
- Log every player hit with attack id, warning-visible time,
  channels active, player state, marker position vs. player position.
  Sort by warning-visible time; anything under the 0.45 s floor (L)
  is unfair by construction, whatever the data file claims — measure
  from first visible/audible tell in capture, including animation
  delay.
- Greyscale + muted + bright-room passes for marker readability;
  worst-lighting areas (night, corruption tint, orchard shade);
  south-occlusion check in every arena.
- Device pass on the test phone: touch dash + soft-aim under real
  latency, thermal soak in the heaviest arena (§12), 30/60/120 Hz
  behaviour of telegraph timing (seconds, not frames, everywhere).

## 14. Step-by-step workflow

1. **Brief the archetype** (one page, §9 fields). No code before the
   question, counters, and teach moment are written.
2. **Data first:** `EnemyData`/`AttackData` resources with validation
   (§10); greybox body + marker + placeholder pose/sound that already
   obey the telegraph language (workflow 07 §2.2).
3. **Skeleton states** (§4) with debug overlay; patrol → suspicious →
   chase → orbit → windup/active/recovery → search/return, driven by
   perception blackboard only.
4. **Steering/nav** in a metrics arena (rings at dash distance, attack
   bands, slot radii; flat + ramp + terrace + doorway): arrive,
   separation, slots, stall detection, band rules (§6–7).
5. **Director integration:** tokens, sub-pools, grant spacing,
   cooldowns, ingress, pressure phases (§8); assertion suite green
   in simulation with stationary + dasher bots (§13).
6. **Teach-alone encounter**, then pairs, then full composition;
   naive-tester pass per archetype before it joins mixed encounters.
7. **Regional placement:** band assignment, variant/composition table,
   over/under-band neighbours, leash/home authoring (§11).
8. **Performance + device pass** (§12), then independent QC
   (makers never self-QC): simulation report, hit-log review,
   overlay capture, device numbers — PASS/FAIL/BLOCKED/NOT RUN
   honestly, per studio process.

## 15. Checklists

### 15.1 Per enemy / archetype

- [ ] Brief written: question, band/range, counters, teach moment, failure look
- [ ] Silhouette + sound family distinct at iso zoom; facing readable
- [ ] All attacks in data; wind-up ≥ 0.45 s (L); marker = damage area
- [ ] Perception numbers authored (cone/range/bubble/awareness), not defaults
- [ ] Poise/stagger/interrupt rules explicit and visible
- [ ] Nav class matches body radius; doorway/terrace routes verified
- [ ] Token cost + sub-pool assigned; cooldowns at all three levels (§8.3)
- [ ] Search/return/leash behaviour tested (kite it, hide from it)
- [ ] Simulation: dasher bot escapes every attack at 0.4 s reaction (T)
- [ ] Naive tester describes tell + counter after teach-alone fight

### 15.2 Per encounter

- [ ] Alive ≤ 6, telegraphs ≤ 3, enforced by director + assertions (L)
- [ ] 2–3 archetype questions; ingress staged; pressure curve authored
- [ ] Safe pocket + exit lanes clear of markers, props, south occluders
- [ ] Slots spread, visible-hemisphere preferred; no shared lanes
- [ ] Pack alerts stay inside encounter; leashes don't cross neighbours
- [ ] Height bands checked: attacks legal only within ΔY, markers on
      correct surface, stairs join only where intended
- [ ] Reset restores roster/tokens/awareness exactly
- [ ] Hit-log review: zero hits with warning-visible < 0.45 s (L)

### 15.3 Brain-technology / dependency gate

- [ ] FSM default; any addon (State Charts/Beehave/LimboAI) spiked in
      Blazium editor **and** Android export on device before adoption
- [ ] Version pin recorded against Blazium/Godot line; upgrade = re-spike
- [ ] Blackboard + intent interface owned by us; removal plan written
- [ ] Tick cost measured with 6 engaged enemies on device (§12)

## 16. Pitfalls

- **Omniscience by shortcut** — reading Elyra's live position while
  searching, snap-turning, perfect dash tracking. Players feel it
  instantly and call it cheating, because it is.
- **Everyone attacks at once** — no tokens, or tokens leaked/double-
  released. The caps (L) exist because overlapping tells are unreadable.
- **Waiting enemies look broken** — no slots/taunts, so tokenless
  enemies idle, stack, or shuffle. Menace must be staged.
- **Straight-line chase into walls** — steering to LKP/target without
  navmesh routing; the classic dumb-AI screenshot.
- **Height blindness** — XZ-only range checks, markers on the wrong
  terrace, separation shoving enemies through retaining walls.
- **Off-screen/off-camera damage** — ranged/flanker attacks starting
  occluded without audio/marker compensation.
- **State flicker** — thresholds without hysteresis or dwell time;
  animation cannot show what the brain cannot hold.
- **Chain-aggro across the map** — pack radius crossing encounter,
  door, or band boundaries; one mistake becomes a wipe.
- **Stat-sponge scaling** — regional difficulty as HP multipliers;
  composition and variants are the honest levers (§11).
- **Addon-first architecture** — adopting a behaviour-tree dependency
  before proving it exports to Android on the Blazium line, or mixing
  two brain systems in one enemy.
- **Tuning by feel alone** — no simulation assertions, no hit logs,
  no naive testers. The builder cannot see their own unfairness.

## 17. Chapter 1 / Briarford application (starting plan, T)

- **Ford (first combat):** one skirmisher, teach-alone, generous
  wind-up (~0.8 s), open ground, safe pocket on the town bank
  (workflow 07 §7.2). Then two skirmishers (slots + tokens become
  visible), then + ranged on the far bank (band + LOS + height delta
  across the ford bed).
- **Orchard:** skirmishers among rows; awareness edges and search
  behaviour get exercised by row occlusion; ranged here must
  reposition for LOS, never fire through canopy.
- **East edge / corruption gradient:** charger and exploder debut
  alone, then combined; over-band ruin nearby as the readable
  "not yet" place (§11.1), communicated by silhouette and barks.
- **Shrine terrace:** brute mini-boss on the terrace band; slam
  markers tested on terrace stone and steps; knock-off-the-terrace
  honoured (§7.6); summons, if any, inside caps (L).
- **Plaza:** no combat; patrol/idle NPC behaviour only — perception
  and barks must not turn townsfolk into a stealth system.

## 18. Sources

- Using NavigationAgents — Godot Engine documentation:
  https://docs.godotengine.org/en/4.0/tutorials/navigation/navigation_using_navigationagents.html
- NavigationAgent3D class reference — Godot Engine documentation:
  https://docs.godotengine.org/en/4.3/classes/class_navigationagent3d.html
- 3D Pathfinding in Godot 4: Complete Setup (Vav Labs) — bake
  parameters, radius distinctions:
  https://vav-labs.com/blog/3d-pathfinding-in-godot/
- Behavior Trees in Godot with LimboAI — tree structure, BTPlayer,
  blackboard:
  https://abratabia.com/godot/behavior-trees-limboai.php
- LimboAI overview — BT + HSM, GDExtension/module, version coupling:
  https://hysenlabs.com/projects/limbonaut-limboai
- Beehave overview — GDScript trees in scene tree, blackboard,
  debugger, tick rate:
  https://docsearch.algolia.com/mcp/docs/repo/bitbrain/beehave
- Godot State Charts (derkork) — hierarchy, guarded/delayed
  transitions, debug view:
  https://github.com/derkork/godot-statecharts
- Godot State Charts manual — usage and examples:
  https://derkork.github.io/godot-statecharts/
- Field Notes: Design — Game AI (telegraphs, attack tokens, barks):
  https://calculator-toolbox.com/apps/learn/game-ai/field-notes-design/
- Suspicious, Alert, Hunting: Designing Enemy AI States Players Can
  Read — perception numbers, awareness, readable states:
  https://gamedesignerx.com/blog/suspicious-alert-hunting-designing-enemy-ai-states-players-can-read
- Context Steering, Patrol Paths & Telegraphed Enemy Encounters in
  Godot 4 — context steering, orbit slots, token pacing:
  https://gamecrew.ai/techniques/godot/enemy-npc-ai-steering
- Godot 4 Context-based steering Tutorial (Godot Recipes):
  https://kamera25.github.io/godot_recipes/4.x/ai/context_map/index.html
- Steering and agent movement — arrive/separation, steering vs.
  navigation composition:
  https://regiellis.github.io/godot-mcp-go/docs/guides/ai-steering/
- Enemy behavior and targeting (Heroes of Hammerwatch systems) —
  aggro/leash ranges, alert propagation, attack cooldowns:
  https://teemo.dev/game-design/heroes-of-hammerwatch/systems/enemy-behavior-and-targeting/
- Level Scaling vs Fixed-Level Enemies in RPGs — bounded regional
  bands, composition scaling:
  https://macmyths.com/level-scaling-vs-fixed-level-enemies-which-rpg-system-is-better/
- Optimizing Godot for Mobile — A Field Guide — renderer, throttling
  periodic work, frame budgets:
  https://slicker.me/godot/mobile-optimization.html
- Art Direction & Visual Language: Hades systems — telegraph/silhouette
  hierarchy in isometric action:
  https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
