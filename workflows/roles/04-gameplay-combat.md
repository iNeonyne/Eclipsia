# Role 04 — Gameplay / Combat Programming (Eclipsia)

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
> **Companion topics (61–120):** 61, 70, 73, 75–78, 85, 87, 90, 92, 93, 95–101, 103, 106, 110, 115–119 (incl. VFX-facing 70/100/106).
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> **Project frame (brief):** Eclipsia — 3D isometric dark-fantasy action RPG,
> Blazium/Godot (GDScript), Blender-authored assets, mobile-first, built by an
> agent team.
> **Companion workflows:** `../07-combat-design.md` (combat craft detail),
> `../06-level-town-design.md` (arenas), `../01-godot-3d-isometric.md`,
> `../08-mobile-performance-godot.md`, `03-level-town-design.md` (sister role).
> **Number discipline:** **(L)** locked Eclipsia rule, **(S)** sourced starting
> point to tune, **(T)** to-tune placeholder. Locked: telegraph floor
> **0.45 s**, **≤6 enemies alive / ≤3 simultaneous telegraphs**, boss phases
> **66% / 33% HP**, shard forms **Dual Blades / Sword / Scythe**, each
> **3 skills + 1 ultimate**, dash + soft auto-aim (L, master directive /
> workflow 07). Canon §32 shard law wins over generalities: weapons are
> Elyra's flying white shards visibly assembling — never solid/conventional,
> no hilt, freeze-frame countable-shards test (L).
> **Maker ≠ QC.** The agent who implements combat never passes its own gate.
> Independent QC, integrator, and Neonyne gates (publish / canon-identity /
> listening & device verdicts) sit outside this role.

---

## 1. Purpose

Own **how the game plays moment to moment**: player controller, dash, shard
forms/skills/ultimates, soft auto-aim, enemy behaviour, telegraphs, encounter
director, boss logic, hit feedback, and the data/tools that let designers
tune all of it without code edits.

The role is the bridge between design intent and a running game: gameplay
programmers implement the systems players directly interact with — combat,
movement, abilities, AI behaviour, mission logic — and translate design into
numbers (timings, buffers, windows) that other roles build around (S). For
Eclipsia, success is four contracts:

1. **Fairness contract** — every damaging threat is readable before it can
   hurt. A telegraph is a timing budget: enough milliseconds to perceive a
   cue, choose an answer, and start that answer before the blow lands (S).
   The player who gets hit can name the moment they could have answered
   differently.
2. **Responsiveness contract** — inputs answer within ~100 ms, are buffered
   through animation/hit-stop, and never vanish (S). On mobile glass, a
   two-frame delay reads as broken controls (S).
3. **Boundedness contract** — ≤6 alive, ≤3 telegraphs, ≥0.45 s tells (L) are
   enforced by systems (attack tokens, director), not by hoping content
   authors behave.
4. **Tunability contract** — every timing/radius/cooldown lives in exported
   config/resources; designers tune without touching code, and every tuning
   change is traceable to playtest logs (S).

### What this role is not

- Not combat *design* alone: it co-designs with the combat designer/planner,
  but its accountability is working, tunable, tested systems. Where one agent
  wears both hats, the design brief (Step 0) is still written before code.
- Not animation/VFX/audio production: it defines timing windows and event
  hooks; those roles author the assets that fill them.
- Not level design: it supplies metrics and encounter data; role 03 owns the
  space. It must refuse arenas that make fairness impossible, with evidence.
- Not its own QC; not a publisher. No push/release/APK without explicit
  Neonyne approval.

---

## 2. Responsibilities

### 2.1 Own end-to-end (accountable)

| Area | Accountable for |
|---|---|
| Player controller | Movement, turning, collision behaviour (slide, no corner snag), step/ramp handling, camera-follow interface |
| Dash | Distance/duration/i-frames/cooldown-or-charges/cancel rules — all in config |
| Input layer | Abstract actions over touch (mobile-only); buffering; rebindable; touch layout behaviour |
| Shard forms | Dual Blades / Sword / Scythe combo chains, branch inputs, form switch, 3 skills + ultimate per form (L structure) |
| Soft auto-aim | Deterministic target selection, steering limits, stickiness, release rules |
| Enemy AI | State machines (idle/patrol/chase/windup/active/recovery/stagger/dead), perception, navigation use, archetype behaviours |
| Telegraph system | Marker scenes/shaders, pose/audio cue hooks, exact-shape guarantee, accessibility options |
| Encounter director | Attack tokens (≤3, L), alive cap (≤6, L), ingress queue, pressure curve execution |
| Boss logic | Phase FSM at 66%/33% (L), weighted attack pools, no-repeat, transition beats, segmented HP data |
| Hit resolution | Hitbox/hurtbox layers, damage/knockback/stagger, i-frames (dash + mercy), hit-stop, feedback dispatch |
| Data model | AttackData / EnemyData / FormData / EncounterData / BossData resources, validation |
| Metrics block | Measured movement/combat metrics published to role 03, versioned |
| Telemetry & debug | Hit logs, frame-count verification, phase-start/encounter debug commands, on-screen state readout |
| Performance | Gameplay-code frame cost on mobile; pooling, allocation discipline in hot paths |

### 2.2 Contribute

- Encounter composition and arena requirements (role 03 owns space).
- Animation timing specs: startup/active/recovery per move, cancel windows,
  telegraph pose readability at iso distance.
- VFX/audio cue lists per outcome (hit/crit/block/kill/whiff/take-damage —
  each a distinct, non-colliding signature, S).
- UI data: cooldowns, form state, boss segments, refusal feedback.
- Save/progression hooks for unlocks (forms, skills) — systems role may own
  persistence; this role owns the gameplay state being saved.

### 2.3 Authority and escalation

- May refactor internals freely behind stable data/interfaces; changing a
  locked number (L), a canon shard rule, or a published metric is an
  escalation + a level re-walk trigger, never a silent tweak.
- Must push back with evidence when a design request breaks fairness,
  performance, or mobile input reality — and propose the nearest workable
  alternative (bridge role, S).
- Must report honestly: a system that runs in a grey arena is *prototype*,
  not *done*; device/touch verdicts are NOT RUN until run on device.

---

## 3. Inputs

| Input | From | Form it must arrive in |
|---|---|---|
| Combat brief per enemy/boss/form: fantasy, question asked, attack list, counters, teach→test plan | Combat design / planner | One page each, before numbers in code |
| Canon constraints | `gdd-canon.md` / master directive | Shard law (§32), forms/skills/ultimates (L), ultimate self-damage rule if canon requires it — confirmed, not assumed |
| Arena/pocket specs | Role 03 | Bounds, ingress points, safe pocket, exit lanes (O6) |
| Animation set + timing intent | Animation role | Clips with event markers; pose silhouettes readable at iso distance |
| VFX/audio cue assets | VFX/audio roles | Per-outcome signatures; telegraph sound family per enemy class |
| Camera rig + visible footprint | Engine/camera owner | Locked pitch/yaw/ortho size; acquire range must fit screen |
| Touch/UI layout | UI/UX role | Button placement/sizes, safe areas; ≥44 pt / 48 dp minimum targets (S), action buttons larger |
| Performance budget | Perf/release role | Frame budget on target device; agent/AI cost allowance |
| Reference benchmarks | Research | ≥3 reference games for substantial work (studio rule); Alabaster Dawn/CrossCode combo feel is the named reference (S) |

Missing input handling: prototype against a labelled (T) assumption in a grey
arena; never hardcode an assumption into shipped data without flagging it.

---

## 4. Outputs

| # | Output | Contents | Done when |
|---|---|---|---|
| O1 | **Data model + resources** | AttackData, EnemyData, FormData, EncounterData, BossData as Godot Resources with `@export` fields + validation (e.g. windup < 0.45 s rejected, L) | Designer tunes a fight with zero code edits |
| O2 | **Metrics block** (versioned) | Run speed, dash distance/duration/cooldown, capsule, reach per form, skill/telegraph radii, step height | Role 03 can size geometry from it; version named in level docs |
| O3 | **Player kit** | Controller, dash, input buffer, soft auto-aim, 3 forms × (combo + 3 skills + ultimate), form switch | Full loop playable in metrics arena + one real area |
| O4 | **Enemy kit** | One enemy per archetype question first, then variants; FSM + navigation + telegraphs | Each attack teachable alone; silhouette/sound distinct |
| O5 | **Encounter director** | Token pool, alive cap, ingress queue, pressure-curve data, anti-starvation priority | Caps (L) hold under stress test, incl. summons |
| O6 | **Boss framework** | Phase FSM (66/33, L), attack pools, transition beats, debug phase-start | Each phase playable alone; transitions recognisable unprompted |
| O7 | **Telegraph kit** | Shared marker scenes/material family (circle/cone/line/ring), fill = windup progress, colour/shape language table, accessibility options | Marker = exact damage area, verified by test (§8) |
| O8 | **Feedback table** | (hit tier × outcome) → hit-stop/shake/flash/VFX/sound/knockback, medium–high band, maximal reserved (S) | Outcomes distinguishable blind (audio) and muted (visual) |
| O9 | **Telemetry + test evidence** | Hit logs (attack id, warning-visible duration, channels, player state), frame-count captures, automated/headless tests where feasible | Tuning decisions cite logs, not vibes |
| O10 | **Gate report** | PASS/FAIL/NOT RUN per §8 with reproduction steps | Independent QC can re-run every check |

Code standards that are part of the output: explicit state-machine transition
tables (no boolean soup — one enum guarantees exactly one mode per physics
frame, S); frame-rate-independent logic (delta everywhere); signals/events
instead of direct UI references; logic separated from presentation so rules
can be tested without the full scene (S).

---

## 5. Workflow

Loop per feature: **Brief → Data → Grey-arena prototype → Frame-verify →
Integrate in real space → Playtest/log → Tune → QC.** Small contracts,
tested headless where possible, then one visual capture to confirm (S).

### Step 0 — Combat brief before code
Per enemy/boss/form: identity, the question it asks, attacks with phase
timings, telegraph channels, Elyra's counters (dash through? dash away?
interrupt? form-switch punish?), teach→test plan, arena needs. Enemies are
questions — fodder (count/space), tank (anchor, needs a mechanic not just
HP), ranged (forces movement), support (prioritise me), exploder (punishes
clumping); 2–3 questions at once is the sweet spot, escalate by combining
archetypes, not inflating stats (S).

### Step 1 — Data model first (Blazium/Godot)
```text
AttackData:    id, windup_s (>=0.45 L), active_s, recovery_s, cooldown_s,
               telegraph_shape (circle/cone/line/ring), radius/length/angle,
               damage, knockback, interruptible, token_cost,
               pose_anim, ground_marker_scene, audio_cue, danger_tier
EnemyData:     hp, speed, archetype, attacks[], aggro_range, leash_range,
               stagger_threshold, token_priority
FormData:      form_id, combo_steps[], skills[3], ultimate,
               cancel_windows, buffer_ms, move_speed_mult
EncounterData: spawns[] (archetype, position, ingress_delay/trigger),
               max_alive (<=6 L), max_telegraphs (<=3 L), safe_pocket, exit_lanes
BossData:      phases[] at hp [1.0, 0.66, 0.33] (L),
               attack_pool per phase, transition_beat, arena_layers per phase
```
Rules: hitboxes (`Area3D`) monitor **only** during active phase; one source
of truth drives marker, pose, sound and hitbox so they cannot drift apart;
validation rejects data that breaks locked rules. Navigation is three
problems with three owners — where it may walk (`NavigationRegion3D`/
navmesh, role 03 bake), how it gets there (`NavigationAgent3D`), what it does
(this role's state machine); the agent never moves the parent, script sets
velocity + `move_and_slide()` in `_physics_process` (Godot docs, S). Wait for
the nav map to sync before first path query (S). Avoidance (RVO) is opt-in
per agent via `velocity_computed` safe-velocity callback; it does not change
pathfinding (S).

### Step 2 — One enemy, one attack, grey arena
Metrics arena: floor rings at dash distance, reach per form, telegraph radii.
Implement the full loop: pose + marker + sound → active → recovery → punish.
Record at 60 fps, count frames first-tell→hit; real telegraph time including
animation delay must equal data (S). Escape test: reacting at first tell,
dash-away and dash-through must both work; if escape needs pre-positioning,
wind-up or radius is wrong (time needed = reaction + escape distance ÷
speed, S).

Attack phase law (S): **wind-up (readable, harmless) → active (can hurt) →
recovery (punish window)**. Cutting wind-up to make an enemy "harder" makes
an unfair enemy. Recovery 0.5–1 s after an attack so a good dodge earns a
punish hit (S).

### Step 3 — Elyra's kit, form by form
Order: movement + dash → one form basic combo → soft auto-aim → form switch
→ skills → ultimate.
- **Dash:** answers ≤~100 ms input→response, no startup delay (S); i-frame
  window, charges/cooldown, cancel rules (which animations, from which
  frame), direction rule (stick vs. facing), wall-slide — all config (T).
- **Combos:** trees/branches, not mash — tap vs. hold vs. delayed press vs.
  dash-cancel vs. form-switch at defined cancel windows (reference: hold/
  delay branches in Alabaster Dawn hands-on reports, S). Starting template
  startup 80 ms / active 60 ms / recovery 200 ms (S example, T per form).
- **Input buffering:** press slightly early is remembered, fires on first
  legal frame; 100–150 ms default, per-action overrides (S); Eclipsia start
  150 ms attack/skill, 100 ms dash (T). Buffer ages in real time and survives
  hit-stop/slow-mo/pause, or attacks "randomly" vanish (S). Mobile may need
  slightly longer windows for touch latency (S, T).
- **Hit-stop:** 2–5 frames light, 6–12 kills, hard cap ~20–30; cap cumulative
  so Dual Blades chains don't feel laggy (S).
- **Forgiveness:** hurtbox smaller than visual body (~70–85%, S), generous
  attack hitboxes, mercy i-frames 0.5–1.5 s after a hit, visibly shown (S).
- **Skills:** each answers a different question (gap-close / AoE clear /
  single-target punish / defensive), not only a damage number. Area-targeted
  skills show the player their own aim indicator.
- **Ultimate:** enhanced form state + payoff; maximal feedback reserved here
  and for boss kills (S). Any self-damage/risk element must be telegraphed in
  UI before activation (canon check, T until confirmed).
- **Shard law in code:** form switch visibly assembles shards; freeze-frame
  countable-shards test passes; no solid weapon mesh, no hilt (L). Assembly
  must read at iso distance and never use the danger colour.

### Step 4 — Soft auto-aim
Assist orientation, not decisions (S). Target selection is a pure,
deterministic query (angular distance → distance → id tiebreak) so behaviour
is replayable/debuggable (S). Starting parameters (S example, tune): cone
~70° each way around stick direction (never behind-the-back), stickiness
bonus for current target (no flicker), winding-up enemies score higher,
steering only within ~4 m, stop ~1.2 m short, turn cap ~720°/s so steering
never teleports. Acquire range well under one iso screen (T); break at
~1.5× acquire, drop after ~1.0 s without line of sight (S frame). Steering
applies during attack wind-up only. Touch: tap = auto-aim assist, directional
input = manual aim is the proven mobile pattern (S) — adapt, don't copy
blindly (T).

### Step 5 — Enemy roster + encounter director
One enemy per archetype before variants; variants change a question, not only
HP/damage. Stagger/interrupt rules explicit (which wind-ups interruptible,
poise threshold, what the player sees).
- **Attack tokens:** max 3 concurrent wind-ups (L); enemies request a token
  to enter wind-up, never attack autonomously (S pattern). Priority by
  archetype/distance/time-since-last-attack (anti-starvation); tank/boss
  attacks may cost 2 tokens (S). Token release guaranteed on strike, stagger,
  death, or leaving range — a leaked token freezes the room (S).
- **Telegraph stagger:** even within the cap, avoid same-frame double hits;
  sourced example ≥340 ms between token grants (S, T for Eclipsia).
- **Tokenless enemies** circle on an outer ring / reposition — tense visuals,
  fair readability (S); they must not block camera or exit lanes.
- **Alive cap ≤6 (L):** further spawns queue behind ingress triggers (HP
  threshold, timer, player position), never dump at frame 0 (S).
- **Pressure curve** authored per encounter: ramp → pocket → peak →
  resolution (S).

### Step 6 — Boss build
Phase 1 teaches core attacks one at a time, generous windows; 66% combines +
exactly one new mechanic; 33% intensifies/layers already-learned attacks (L
thresholds, S structure). Weighted pool + per-attack cooldowns + no-repeat
constraint. Transition: visual + audio signature in-world (no fade-to-black),
brief respite, invulnerability only if clearly shown. Segmented HP bar drawn
at 66/33 (L/S). Arena layers one at a time, visible, still inside caps (L).
Debug command starts at any phase; each phase alone must feel escapable
before the whole fight is judged (S).

### Step 7 — Feedback + accessibility pass
Feedback table (O8) keyed by tier × outcome, medium–high band, never
maximised — everything loud = nothing readable (S). Refusal feedback:
impossible action (cooldown/no resource) answers quietly ≤100 ms, rate-limited
against mashing (S). Telegraphs through ≥2 channels, never colour or sound
alone (Xbox Accessibility Guideline 103, S); shape carries meaning in
greyscale; player-configurable telegraph colours / high-contrast markers /
shake reduction where feasible (S). Test worst case: night, corruption tint,
orchard shade, bright room, muted phone.

### Step 8 — Playtest, log, tune
Log every player hit: attack id, warning-visible duration, channels active,
player state (dashing? locked in recovery?), position vs. marker. Hits with
warning < 0.45 s are unfair by construction (L/S). Also log dash
usage/success, form/skill usage share, time-to-kill per archetype, deaths
per encounter/phase, token wait times. Tuning order, cheapest/most honest
first: telegraph duration/clarity → recovery/punish window → enemy
count/composition → damage numbers last. Difficulty modes scale
telegraph/cooldown/damage multipliers, never remove telegraphs (S example:
easy telegraph ×1.5 / damage ×0.6, T).

### Step 9 — Performance + report
Profile gameplay code on target device class; pool projectiles/markers/VFX
instances; no allocations in per-frame hot paths; stagger AI thinking where
counts allow (S principle). Report: gate table (§8), evidence, metrics-block
version changes (with level re-walk warning), known issues as tickets.
PASS/FAIL/BLOCKED/NOT RUN honestly; touch/device verdict NOT RUN until run.

---

## 6. Checklist (per feature, copy into the ticket)

**Per attack**
- [ ] Wind-up/active/recovery in data; hitbox live only in active phase
- [ ] Wind-up ≥0.45 s (L), scaled up with punishment (light ~0.45–0.6 s,
      heavy ~1.0–1.5 s, lethal 1.5–2.5 s reviewed vs. counting rule, S)
- [ ] ≥2 telegraph channels; never colour alone; greyscale-readable (S)
- [ ] Ground marker = exact damage area; fill shows time-to-impact (S)
- [ ] Pose readable at iso distance, worst lighting; audio distinct per class;
      off-screen attacks add audio/edge UI
- [ ] Recovery grants punish window (0.5–1 s, S); first encounter teaches alone (S)
- [ ] Frame-counted tell→hit matches data at 60 fps (S)

**Player kit**
- [ ] Input→response ≤~100 ms; buffers per action, tested through hit-stop (S)
- [ ] Dash i-frames/distance/cooldown/cancels in config; wall-slide, no snag
- [ ] Hurtbox < visual; mercy i-frames shown (S)
- [ ] Soft-aim: cone excludes behind, stickiness, capped steering, stop distance (S)
- [ ] Each form: combo branches discoverable + in move list; 3 skills answer
      different questions; ultimate feedback reserved-tier (S)
- [ ] Shard assembly readable, countable freeze-frame, no hilt/solid weapon (L)

**Encounter / boss**
- [ ] ≤6 alive / ≤3 telegraphs enforced by tokens, incl. summons (L)
- [ ] Token release on strike/stagger/death/leash; no leak, no starvation (S)
- [ ] Composition 2–3 archetype questions; ingress staged; safe pocket (S)
- [ ] Boss 66/33 phases (L); one new mechanic per transition; no-repeat pool (S)
- [ ] Segmented HP bar; phase-start debug; victory changes world/story state

**Mobile / technical**
- [ ] Abstract action layer over touch (S)
- [ ] Touch targets ≥44 pt/48 dp, action buttons larger, safe areas respected (S)
- [ ] Multitouch: move thumb never cancels action thumb (S)
- [ ] Delta-time everywhere; state machines explicit; no UI hard-references (S)
- [ ] Pooling/no hot-path allocation; profiled on device class

---

## 7. Handoffs

| Direction | Partner | You give | You need back | Failure mode if skipped |
|---|---|---|---|---|
| In | Combat design / planner | Feasibility + cost of asks | Briefs (Step 0), canon locks | Code inventing design silently |
| In | Level/town (03) | Metrics block, arena requirements, ingress needs | Pocket specs, navmesh bake, markers | Fair systems in unfair spaces |
| In | Animation | Timing windows, cancel frames, pose-readability bar | Clips + events matching windows | Hitbox/animation drift; unreadable tells |
| In | VFX/audio | Cue list per outcome/class, danger-language table | Signatures that don't collide | Feedback noise; colour-only tells |
| In | UI/UX | Cooldown/form/boss-segment data, refusal events | Touch layout, prompts, accessibility options | Unusable mobile combat |
| Out | Writers/quests | Encounter triggers, victory/defeat events | Beat placement, unlock order | Fights disconnected from story |
| Out | Perf/release | Profiling data, pooling notes, device asks | Budget verdict, build for device test | Editor-fast, phone-slow |
| Out | Independent QC | O1–O10, debug commands, reproduction steps | PASS/FAIL with logs/captures | Maker self-QC (forbidden) |
| Out | Integrator | Metrics version + change warnings | Merge order vs. level/art work | Silent metric drift invalidating levels |

---

## 8. QC gates — PASS / FAIL criteria

Binary gates; FAIL blocks integration; NOT RUN stays NOT RUN. Evidence =
logs, frame-count captures, debug-command reproduction — not "felt good".

### Gate A — Prototype → Integration (per enemy/form/boss)
| # | Criterion | PASS | FAIL |
|---|---|---|---|
| A1 | Telegraph floor | Every damaging attack wind-up ≥0.45 s (L), frame-counted incl. anim delay | Any attack below floor or uncounted |
| A2 | Marker truth | Marker area == damage area in test (stand on edge: in = hit, out = safe) | Any mismatch |
| A3 | Channels | ≥2 channels per attack; greyscale + muted tests pass | Colour-only or sound-only tell |
| A4 | Escape/punish | React-at-tell dash escapes; good dodge earns punish hit | Escape needs pre-positioning |
| A5 | Data-driven | Timing/radius/damage tuned via resource only; validation rejects L violations | Hardcoded values in code |
| A6 | State integrity | No invalid states reachable; interrupt/stagger/death from every phase clean | Stuck, double-attack, token leak |
| A7 | Teach-alone | First-encounter version exists (solo, generous) | Debut inside a mixed pile |

### Gate B — System → Content production
| # | Criterion | PASS | FAIL |
|---|---|---|---|
| B1 | Caps under stress | ≤6 alive / ≤3 telegraphs (L) hold with summons + worst ingress | Any frame over cap |
| B2 | Token fairness | No same-frame unavoidable double-hit; no starvation/monopoly in log | Overlap hits in hit log |
| B3 | Input integrity | Buffered inputs fire through hit-stop; dash ≤~100 ms response (S) | Eaten inputs reproduced |
| B4 | Auto-aim | Never targets behind/off-screen; no flicker; steering capped (S) | Snap-to-wrong-target reproduced |
| B5 | Form viability | Each form ≥15% usage share in mixed encounters (T) or rebalance ticket filed | A form is a trap choice |
| B6 | Boss structure | 66/33 transitions (L) recognised unprompted; one new mechanic each; phases escapable solo | Phase = stat bump; unreadable transition |
| B7 | Hit-log fairness | 0 player hits with warning-visible <0.45 s (L) in playtest log | Any sub-floor hit |
| B8 | Mobile | Touch layout usable one full encounter; multitouch clean; device perf in budget | Editor/keyboard-only proof |

### Gate C — Combat done (chapter integration)
- C1: Gates A+B PASS by independent QC; maker runs = NOT RUN.
- C2: Metrics block version published; role 03 re-walked affected areas.
- C3: Tuning log archived; every number in shipped data is (L), (S)-tuned, or
  flagged (T) with an owner — no mystery values.
- C4: Accessibility options present or explicitly deferred with ticket.
- C5: No placeholder enemy/skill labelled final; candidate vs. final stated.

---

## 9. Anti-patterns

- **Warning after the hit** — a flash explaining damage is feedback, not a
  telegraph (S).
- **Naive autonomous AI** (`if dist < range and cd <= 0: attack()`) — crowd
  lunges overlap within ~150 ms and delete the player; tokens exist to
  prevent exactly this (S).
- **Colour-only / sound-only tells** — invisible to some players, muted
  phones, bright rooms (S).
- **Marker ≠ damage**, or decorative corruption borrowing the damage-marker
  language — trust in every marker dies (S).
- **Everything at once** — ingress dump + overlapping tells = unreadable; the
  failure the 6/3 caps (L) exist to prevent.
- **Stat-inflation difficulty** — same fight, more HP. Combine archetypes and
  mechanics instead (S). Boss as HP sponge with stat-bump phases likewise.
- **Delayed-swing bait everywhere** — timing trust collapses; past ~2 s tells
  players count instead of react and fights go flat (S).
- **Hit-stop eating inputs** — buffer through freeze or combos vanish (S).
- **Auto-aim playing the game** (aim + dodge for you) or its opposite,
  whiffing beside a target a step away for lack of steering (S).
- **Boolean-soup AI** — `is_chasing` + `is_returning` both true; use one enum
  state machine with explicit transitions (S).
- **Hardcoded tuning** — numbers in code mean designers queue behind
  programmers for every balance pass (S).
- **Feedback maximised** — everything loud = nothing readable (S).
- **Desktop-first input** — gamepad layout copied onto glass; simultaneous
  inputs not minimised; tiny targets (S).
- **Tuning by feel alone** — no hit logs, no frame counts, no naive testers;
  the builder cannot see their own unfairness.
- **Silent metric changes** — dash/speed tweak without version bump + level
  re-walk invalidates arenas downstream.

---

## 10. Eclipsia specifics

### Shard forms (structure L, details T)
| Form | Fantasy | Combo character | Skill questions (examples, T) | Ultimate (T) |
|---|---|---|---|---|
| Dual Blades | Shards split into twin short blades | Fastest chain, hold/delay branches, dash-cancel friendly | Gap-close flurry / cross-slash AoE / counter-step | Overdrive: faster chain + shard echoes |
| Sword | Shards assemble into one balanced blade | Medium arcs, form-switch hub | Arc wave / guard-break thrust / rising launch | Radiant edge: extended reach + wave finishers |
| Scythe | Shards assemble into a wide reaping arc | Slow, wide, reach, delayed-input branches | Sweep clear / pull-in / ground ring | Eclipse reap: huge ring + lingering shard field |

Form switch mid-combo is the branch that replaces weapon-swap in the
reference games (Alabaster Dawn: combo trees, quickly switched weapons, S):
switch inside a cancel window keeps combo flow (T), outside it is a neutral
reset. Shards visibly assemble, countable in freeze-frame, no hilt, never
solid/conventional weapons (L, canon §32). Elyra's own effects use the
crystal/white-gold family, never the danger colour; enemy damage uses the
reserved danger colour + filled ground shape + class sound + rear/coil pose
(≥2 channels, S).

### Telegraph language (fix up front, never break)
| Meaning | Colour | Shape | Sound | Pose |
|---|---|---|---|---|
| Incoming damage | Danger colour, reserved | Filled ground shape = exact hit area, filling to impact | Charge/rise per enemy class | Rears/coils toward target |
| Active now | Brighter flash + edge snap | Fill completes, edge hardens | Impact whoosh/thud | Strike pose |
| Safe/recovery | Desaturated, no danger colour | Marker gone | Falling cue / silence | Off-balance slump |
| Elyra's skills | Crystal/white-gold | Shard geometry, arcs/rings | Crystal chime family | Shard assembly motion |

### Briarford combat staging (with role 03)
- **Plaza:** no combat normally; scripted variant only, exit lanes clear.
- **Ford (first combat):** teach alone — one archetype, wind-up ≥0.45 s (L),
  start ~0.8 s (T), safe pocket on town bank → two of same → +ranged far
  bank → mixed pair at east-edge approach (introduce → develop → twist →
  conclude, S).
- **Orchard:** fodder among rows; ranged telegraphs audio + marker, never
  from hidden positions; canopy occlusion test with markers live.
- **East edge:** corruption archetypes debut one question at a time along the
  gradient; exploder/support first appear here, alone first (S).
- **Shrine terrace:** boss/mini-boss candidate; markers verified on terrace
  stone in shrine light; phases 66/33 (L), segmented bar, arena layers
  visible one at a time, caps hold with any summons.

### First tuning-pass targets (T, replace with log data)
- [ ] 0 hits with warning-visible <0.45 s (L floor, logged)
- [ ] First-ford fight: naive tester wins without healing, can describe the
      tell afterwards
- [ ] Dash-through and dash-away both viable vs. the basic attack
- [ ] Each form ≥15% usage share in mixed encounters (else rebalance
      questions, not only damage)
- [ ] Boss transitions recognised unprompted; token wait times show no
      starvation; time-to-kill per archetype within brief band

---

## 11. Sources

- Telegraphing Attacks, Traps and Hazards in Games (AppScale) — fairness,
  channels, marker truth:
  https://appscale.blog/en/blog/telegraphing-attacks-traps-hazards-game-design-2026
- The honest wind-up: telegraphed attacks as timing budget (Andrade):
  https://andradepsa.github.io/dragonfly-game/articles/telegraphing-enemy-attacks-windup-animation-audio-cues-fairness/
- Top-down Action-Adventure codex (Hayao) — ~0.45 s tell, telegraph budget,
  exit lanes, archetype escalation: https://hayao.dev/docs/codex/genre-action-adventure
- Encounter Design codex (Hayao): https://hayao.dev/docs/codex/system-encounter-design
- Lock-On / Target codex (Hayao): https://hayao.dev/docs/codex/mechanic-lock-on
- Attack Token Combat AI lab (GameSkill) — token pool, stagger, ring orbit,
  guaranteed release: https://gameskill.dev/labs/attack-token-queue
- XBOX Accessibility Guideline 103 — cues in more than one channel:
  https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-103-additional-cues
- Game Feel & Juice: Hollow Knight systems — buffers, hit-stop scale:
  http://teemo.dev/game-design/hollow-knight/systems/game-feel-and-juice/
- Input Buffering (Scylla Framework): https://scyllaframework.com/docs/modules/input/input-buffering/
- Melee combat manual — soft-lock parameters (Khymera):
  https://engine.kreative-kompas.com/docs/COMBAT.html
- Enemy Archetype Kit (Excoris):
  https://excor.is/library/enemy-archetype-kit-fodder-tank-ranged-support-and-exploder
- Boss design (Salt & Steel): https://salt-and-steel.pages.dev/docs/15/boss-design
- What gameplay programmers actually do (Polylusion) — bridge role, numbers:
  https://polylusion.com/blog/gameplay-programmer-role
- Gameplay Engineer responsibilities (Torchora) — data-driven, profiling:
  https://www.torchora.com/job-specification/gameplay-engineer
- Using NavigationAgents (Godot docs) — agent/parent split, avoidance:
  https://docs.godotengine.org/en/4.2/tutorials/navigation/navigation_using_navigationagents.html
- Designing Touch Controls That Feel Good (Paxl) — target sizes, floating
  stick, simultaneous inputs: https://paxl.co/blog/mobile-touch-controls-design
- Alabaster Dawn press kit (Radical Fish) — combo trees, switched weapons:
  https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Alabaster Dawn hands-on (RPGFan) — hold/delay combo branches:
  https://www.rpgfan.com/2026/05/04/alabaster-dawn-hands-on-preview/
- Internal: `../07-combat-design.md`, `../06-level-town-design.md`,
  `../../studio/OPERATING-CONTRACT.md` (locked
  numbers, shard law, maker≠QC, publish gates).

*Research note: web sources above were consulted for this role definition;
no signup, spend, install, or publish action was taken. Sourced numbers are
starting points to tune against Eclipsia playtests, not canon.*
