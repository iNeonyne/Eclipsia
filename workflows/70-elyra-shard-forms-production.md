# 70 — Elyra Shard Forms Production (12-Shard Presentation System)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only); animation craft/feel → 05/25 + roles/08 (HD-2D direction sets: 8 guaranteed / 16 stretch).
> **Summary card:** Elyra shard-forms presentation: 12 white crystal shards as separate 2D sprites assembling into Dual Blades/Sword/Scythe. 07 rules, 48 numbers, 15 VFX construction.
> **NOT RUN owner:** roles/04 + roles/08. **Unblock:** in-engine shard prototype capture + Neonyne look verdict; device perf proof.

```yaml
name: elyra-shard-forms-production
description: Produce Elyra's 12 flying shards — accounting, orbit, assembly, silhouettes,
  per-skill/ultimate beats, sync, Blazium architecture, cost, QC. Use for shard tickets.
status: integrated topic owner (BOUNDARIES)  # content proposal; every gate in §17 is NOT RUN
owner_role: Combat/VFX lead (presentation) with Cast/Audio/UI for sync
created: 2026-12-27
last_verified: 2026-12-27  # sources read this date; nothing run in-engine
review_due: on first in-engine shard prototype, or camera-pitch decision
volatility: medium  # design stable, engine APIs re-verify
decision_it_supports: how the 12 shards are staged, built and proven
```
**Scope.** Eclipsia — dark-fantasy action RPG, Blazium 0.9.149/GDScript, 3D isometric,
**mobile-only Android**, pixel-texture, Chapter 1 first. This file is the
**presentation/production owner** for the shard forms: where each of the 12 shards is, how it
moves, what the player reads, how it is built, what it costs, and how it is proven. It is not
the rules.

**Boundary header (BOUNDARIES.md).** Owns: shard accounting, orbit/idle choreography,
assembly/disassembly staging, form silhouettes as staged shard arrangements, per-skill +
ultimate *presentation beats*, shard trail/material/emissive discipline in use, shard
implementation architecture and cost. Does **not** own: combat rules/encounters/telegraph floor
(**07**), numbers incl. ultimate cost (**48**), skill tree/slots/unlocks (**49**), VFX
construction recipes/budgets (**15**), feel/frame data/hitstop/buffer behaviour (**25**), Elyra
look/identity (**31**), colour law (**30**), collision/hitbox mechanics (**60**), enemy roster
(**61**), renderer cost (**52**), device proof (**08/29**). Where this file repeats an owner's
number it is a ≤5-line summary + link; the owner wins on conflict. Newer dedicated file beats
older general one.

**Labels.** `[Canon]` locked truth · `[Sourced]` stated by a cited source or an owner Playbook ·
`[Proposal]` Eclipsia rule/budget derived here — adopt, then validate · `[Verify]` must be
checked in Blazium 0.9.149 / on device before anyone relies on it. Never quote a `[Proposal]` as
proven.

**Canon locks this file is built inside** `[Canon]`: Elyra's **12** flying white crystal shards
visibly assemble into **Dual Blades / Sword / Scythe** — never solid standalone weapons, never a
hilt; each form **3 skills + 1 ultimate**; ultimate enhances the form **and** damages Elyra,
floor **1 HP** (48 governs cost: 10–15% max-HP test range, HP-actually-paid scaling or healing
debt, cadence 45–75 s); dash, soft auto-aim, telegraph **≥0.45 s**, **≤6 enemies / ≤3
telegraphs**, boss phases **66/33**, input buffer **200 ms**; white crystal = Elyra/sanctuary
only, purple = corruption + Elyra's scarf, red = eyes/gems/danger. Elyra identity `[Canon, 31
§6]`: short white bob, red eyes/gems, thin gold halo, gold ear units, tattered black cloak (hood
off/down), purple scarf/lining, black armour dress, mechanical gloves/boots, shards a separate
layer, no blue outfit. Budgets `[Sourced, BOUNDARIES]`: Elyra is a detailed 2D sprite (256×384, 8 dirs guaranteed / 16 stretch — no Elyra mesh/tris budget; 8–12k tris and ≤12 skinned are superseded 3D-cast numbers),
draw calls ≤120 design target (target ≤150 (BOUNDARIES tiers), >300 ship-block), ≤250k visible tris worst view, 60
FPS design target. Excluded, never re-propose: localization, accessibility, marketing,
monetization.

**Known conflicts flagged, not silently resolved.**
1. 15 §8.1/25 §3 stage ultimate self-damage as a purple(-red) pulse on
   Elyra; the colour law reserves purple for corruption + scarf. §10.4
   proposes a dark-red cost beat instead — integrator/owners to rule
   (open decision D1). Until ruled, do not ship purple-on-Elyra as final.
2. 15 §11 quotes an older draw-call ceiling; BOUNDARIES ≤120 design
   governs (stricter wins). This file budgets shards inside ≤120.
3. 15 §8.1 assembly 0.25–0.45 s vs 25 §3 form-switch 180–280 ms: §6.3
   reconciles them (readable silhouette early, settle later, actionable
   before settle) — owners to confirm.
4. Camera pitch is undecided (−30° vs −35.264°, BOUNDARIES/50/01). Every
   silhouette rule in §7 must pass at **both** pitches until decided.

## 0. Core verdict (read this first)

1. **The count is the contract.** `[Proposal]` There are always exactly
   12 shard instances, each in exactly one named state, and every form,
   skill and ultimate is an *allocation of those 12* — nothing spawns,
   despawns, duplicates or hides inside a hilt. A freeze-frame must let a
   reviewer count separate crystals forming the shape `[Canon test,
   15 §8/25 §3]`. If a beat needs a 13th crystal, the beat is wrong.
2. **Three presentation states, not two.** `[Proposal]` Orbit (explore/
   idle) → **Ready** (form assembled, combat idle) → Strike (slots
   animated through an attack). Without Ready, every basic attack would
   pay a full assembly inside a 60–260 ms startup `[Sourced, 25 §3]` and
   either feel laggy or cheat by teleporting shards. Ready is where form
   identity lives between swings.
3. **Assembly is anticipation, never a tax.** `[Sourced, 25 §1]` Elyra is
   instant: press → visible shard motion next frame, contact on the data
   timeline. Assembly overlaps startup/active; it never gates the input,
   never eats the 200 ms buffer, and the player is actionable before the
   last shard settles.
4. **Silhouette separates the forms; colour does not.** `[Sourced,
   15 §8.2]` All three forms are white-gold. Dual = two separated
   clusters, Sword = one long line, Scythe = one wide crescent with
   empty centre. If a greyscale phone-size capture cannot name the form,
   fix arrangement/arc — never brightness.
5. **12 separate 2D crystal sprites, never MeshInstance3D.** `[2026-12-28
   lock, per 120]` Each white crystal shard is its own 2D sprite so count,
   assembly and per-shard identity stay readable; do not merge them into
   one MultiMesh/mesh or bake them into Elyra's body sprite. Budget their
   draws inside the BOUNDARIES tiers (design ≤120 / target ≤150 /
   ship-block >300); trails/arcs are 15's VFX construction, pooled.
6. **Shards are visual only.** `[Sourced, 60 §7.3]` No shard bodies, no
   per-shard Areas, no collision. One hitbox/query per attack; thrown
   shards strike as one swept group query. Orbiting shards must never
   block movement or catch on doorframes.
7. **Nothing here is proven.** No shard prototype, capture, device run or
   playtest exists yet. Every gate in §17 is **NOT RUN**; this file is a
   candidate production spec, not a done claim.

## 1. Decision questions + kill thresholds

Per 44 (decision-first research): this file exists to answer, in order —

| # | Question | Kill / rework threshold |
|---|---|---|
| Q1 | Can 12 countable shards read as three distinct forms at phone zoom, both candidate pitches? | Greyscale capture: form not nameable in 1 s → arrangement rework, not VFX |
| Q2 | Can assembly/switch feel instant inside 25's frame data? | Press→first shard motion >1 frame, or switch delays first hit → staging rework |
| Q3 | Can shards stay readable without hiding Elyra, enemy wind-ups or telegraphs (≤3)? | Any worst-case capture (§17) where a telegraph edge/wind-up is covered → cut trail/arc/opacity first |
| Q4 | Does the system fit ≤120 draw calls / 60 FPS design on device? | Shard system >8 draw calls typical or measurable frame cost in worst fight → batching rework (§13) |
| Q5 | Can Ch1 ship forms in stages without placeholder shards? | A stage that needs a solid weapon mesh or fake extra shards → cut the stage, never fake the count |

Research method `[Sourced, 44]`: owner Playbooks read first (07, 15, 25, 31, 48, 49, 60, 61,
BOUNDARIES); ≥3 reference games with take/adapt/reject (§3, incl. failure readings); Godot docs
for implementation claims, each marked `[Verify]` for Blazium 0.9.149 because the docs read are
Godot 4.0–stable, not the fork. No reference game was played for this file — teardowns are from
cited secondary/primary pages, so feel claims about them are `[Sourced]`-as-reported, not
`[Observed]`.

## 2. Locked inputs (summary + link; owners govern)

- **Form jobs** `[Sourced, 48 §5.1/07 §7.1]`: Dual Blades = fast
  single-target pressure + mobility, short reach, low break/hit; Sword =
  balanced reach, precision/counter, stable boss performance; Scythe =
  wide arcs, pull/grouping, high break/burst, slow commitment. No form
  wins every axis; presentation must *show* the trade (reach, width,
  speed) honestly — arc/marker wider than hitbox is a lie `[Sourced,
  25 §4]`.
- **Slot jobs** `[Sourced, 49 §4.3]`: Skill 1 = reliable form expression
  (short cooldown), Skill 2 = utility break/mobility/AoE/control,
  Skill 3 = form-defining big shape/setup/payoff, Ultimate = enhancement
  window + burst at HP cost. Shared slot cooldowns are 49/48's preferred
  model `[Proposal there]`; presentation consequence here: switching
  form changes what a slot *looks like*, never refreshes it, so switch
  staging must not imply a refresh (no cooldown-ready flash on switch).
- **Frame data seeds** `[Sourced, 25 §3]`: startup Dual 60–90 ms, Sword
  110–150, Scythe 180–260 (ceiling, filled with assembly motion);
  recovery is the price, ender recovery longest on Scythe; hitstop/
  trauma tiers per form. This file stages shards *inside* those windows;
  it does not retime them.
- **Telegraph language** `[Sourced, 07 §2.2/15 §2]`: enemy danger =
  purple ground fill (exact area) + bright edge + pose/audio, ≥2
  channels; Elyra's skills = white-gold shard geometry/arcs, never the
  danger colour, player aim indicator white-gold and gone on release.
- **Enemy side** `[Sourced, 61 §7]`: enemies separate by silhouette/value,
  no enemy uses white hair/halo/scarf-purple/floating white shards;
  worst case = 6 bodies + 3 telegraphs + thumbs/HUD masked. Shard
  staging is judged in that frame, not in an empty arena.
- **Collision** `[Sourced, 60 §7]`: hitbox/hurtbox Areas, one hit per
  target per activation, ultimate self-damage routed through Elyra's
  health with HP floor 1, never through a dodgeable hitbox.

## 3. Reference games — take / adapt / reject

Benchmark ≥3 for substantial work `[Canon standing rule]`; six read here because form-switching
and floating-weapon presentation are different problems and no single reference solves both.
Verdicts are for a single-character, story, mobile iso action RPG.

### 3.1 Alabaster Dawn / CrossCode (Radical Fish) — the switch-flow benchmark
`[Sourced]` 8 weapons across 4 elements, combo trees, weapons "quickly switched between at any
time", switchable mid-combat/mid-combo, Combat Arts per weapon tree, hold/delay inputs change
combo branches (press kit + hands-on, Sources).
- **Take:** switching as a combo verb, not a menu; branch inputs
  (hold/delay) instead of more buttons — right for thumbs; per-form
  payoff verbs (Combat Arts ≈ our Skill 3/ultimate beats).
- **Adapt:** 8 weapons → 3 forms; element layer deleted (colour law
  forbids elemental recolour of white crystal); switch staging must
  carry identity that their instant weapon-swap gets for free from
  distinct weapon sprites — our shards must *become* the new silhouette
  visibly (§6).
- **Reject:** 8 separate trees/loadout management; puzzle-only counters;
  any presentation where the weapon appears fully formed with no
  assembly (breaks the countable-shards law).

### 3.2 Hades (Supergiant) — the iso-identity benchmark
`[Sourced]` Six Infernal Arms, each a distinct playstyle/rhythm; four Aspects per weapon that
change look and function, chosen before a run; iso camera, dash-centric combat (PC Gamer,
Sources; feel detail in 25).
- **Take:** form identity as rhythm + silhouette at iso zoom; a form
  must be nameable from motion alone; restrained juice tiers so routine
  hits stay light `[Sourced, 25 §1]`.
- **Adapt:** Aspect-style transformation (look + behaviour change
  together) → our ultimate enhancement: same 12 shards, re-spaced wider,
  gold-edged, new beats — never a recoloured burst `[Sourced, 49 §4.4]`.
- **Reject:** pre-run-only weapon choice. Eclipsia switches mid-fight
  `[Canon form system]`; Hades gives no staging answer for the switch
  itself, so do not cite it for transition timing.

### 3.3 Devil May Cry 5 (Capcom) — the complexity ceiling (failure reading)
`[Sourced]` Dante switches melee weapons, guns and four Styles on the fly, mid-combo; mastery is
rotation/cancel fluency across a large loadout (PC Gamer preview; guides, Sources).
- **Take:** proof that instant switching can be expressive and that
  switch-as-cancel is a real skill verb (our switch from late recovery,
  25 §7 matrix).
- **Adapt:** one switch input cycling 3 forms with a short lockout
  `[Sourced, 48 §5.2: 0.8–1.5 s starting range]` — expression without a
  rotation-tracking exam on a phone.
- **Reject:** loadout breadth as depth. `[Proposal inference]` On mobile
  iso with ≤3 telegraphs to read, DMC-scale option count spends the
  attention budget that fairness needs. If playtesters cannot state
  which form they are in, we have imported DMC's failure, not its depth.

### 3.4 Final Fantasy XV — Armiger (Square Enix) — the floating-arsenal ultimate
`[Sourced]` Armiger summons spectral royal arms that orbit Noctis, auto-attack the target,
enhance speed/strength for a timed window; royal arms drain Noctis (wiki/guide, Sources).
- **Take:** orbiting weapons as an *ultimate-state* read — the halo of
  blades says "enhanced" before any number does; a draining cost tied
  to the arsenal is thematically adjacent to Elyra's self-damaging
  ultimate `[Canon]`.
- **Adapt:** orbit ring widens/lifts only in ultimate (§10.4); cost beat
  is explicit and previewed (49 §4.4), not a silent drain.
- **Reject:** auto-attacking weapons. `[Proposal]` Shards that strike on
  their own remove player agency and break hit attribution ("what hit
  that enemy?"); every shard strike must trace to a pressed verb.
  Also reject thirteen distinct ornate weapons — Elyra has 12 *identical-
  family* crystals; variety comes from arrangement, not per-shard design.

### 3.5 NieR: Automata (PlatinumGames) — floating weapons, honest gap
`[Sourced]` 2B's weapons float behind her back without touching it (magnetic fields in fiction),
switch on the fly between weapon sets; the Pod hovers separately as a ranged/support unit
(GameSpot/Game Informer, Sources).
- **Take:** the visible gap between body/hand and weapon sells "flying,
  commanded" better than any glow; rest position behind the shoulders
  keeps the face/torso clear — directly informs our orbit bias (§5.2).
- **Adapt:** gap discipline in Ready forms: anchor shard floats a clear
  gap from the mechanical glove, never gripped (§7.2). Pod-like
  separation: shards are not a pet — no shard gets a face, voice or
  independent targeting.
- **Reject:** solid standalone weapons (canon ban) and a second floating
  companion system competing for the same screen space.

### 3.6 Kingdom Hearts III — Formchange (Square Enix) — transformation staging
`[Sourced]` Formchange transforms the Keyblade into other weapon forms with new abilities/combos
for a timed duration, usually with an outfit/colour change signalling the form (KH Wiki,
Sources).
- **Take:** transformation as a staged event with a duration read;
  form change alters combo *shape*, not only stats.
- **Adapt:** duration/enhancement read via shard spacing + gold edge +
  halo brightening `[Sourced, 15 §8.1]`, all inside the white-gold
  family.
- **Reject:** outfit recolour as the form signal. Elyra's identity stack
  (white bob, purple scarf, black cloak) is locked `[Canon, 31 §6]`;
  forms must read from shards alone, and colour-coding forms would
  collide with the reserved palette.

**Cross-cutting synthesis** `[Proposal]`: Alabaster proves switch-flow, Hades proves iso
identity, DMC5 marks the complexity ceiling, Armiger proves orbit-as-ultimate, NieR proves the
honest gap, KH3 proves staged transformation. None proves countable-shard assembly — that is
Eclipsia's own problem, and §4–§7 are where it is solved or fails.

## 4. The 12-shard accounting system (the count never lies)

### 4.1 Shard identity
`[Proposal]` Shards have persistent identity so transitions can be choreographed instead of
shuffled:

| Class | IDs | Count | Role in arrangements |
|---|---|---|---|
| Anchor (large) | A1, A2 | 2 | Base/centre of a form; nearest the guiding hand; last to leave, first to lock |
| Medium | M1–M4 | 4 | Edge/spine structure; carry the silhouette line |
| Small | S1–S6 | 6 | Tip, fan and filler; fastest movers, lead thrown/flight beats |

- One shared crystal sprite family, three scale bands via per-sprite
  transform scale `[Proposal]`; 2–3 sprite variants maximum, each shard
  stays a separate 2D sprite (never MeshInstance3D/MultiMesh). Facet/pixel-
  texture treatment is 30/04/54's; this file only requires a dark facet
  plane + pale-gold edge so white reads on white marble (§11.3).
- Identity is for choreography/debug, never gameplay: no shard has its
  own damage, cooldown or health. Losing a shard is not a mechanic
  `[Proposal]` — story beats that scatter/dim shards (death, sanctuary)
  return all 12, visibly.
- Size must not lie about power: a small shard striking is not a weaker
  hit. Hit tiers come from the move data (25), shown by arc/flash/
  hitstop, not by which crystal touched the enemy.

### 4.2 States and the invariant
`[Proposal]` Every shard is in exactly one state at all times; the director (§13) asserts the
sum in debug builds every frame:

| State | Meaning | Visible? |
|---|---|---|
| `ORBIT` | In an orbit slot around Elyra (§5) | Yes |
| `READY` | Locked in a form slot, combat idle (§7) | Yes |
| `TRANSIT` | Flying between slots (assembly/switch/recall) | Yes, with trail |
| `STRIKE` | In a form slot animated through an attack arc | Yes |
| `FLIGHT` | Thrown/projectile beat of a skill (§9) | Yes, with trail |
| `FIELD` | Lingering placed beat (ring/field skills) | Yes, dimmed |
| `RETURN` | Streaming back to orbit/ready after a beat | Yes, with trail |

Invariant: `ORBIT+READY+TRANSIT+STRIKE+FLIGHT+FIELD+RETURN = 12`, always. Banned states: hidden,
despawned, inside-hilt, duplicated-echo. Ultimate "echoes" `[Sourced example, 07 §7.1]` may
exist only as translucent arc/ghost-trail residue that no viewer could mistake for a crystal —
if a freeze-frame reviewer counts it as a shard, it is cut `[Proposal]`.

Occlusion honesty: from some angles a shard will pass behind Elyra or an enemy; the count test
is judged on staged captures at gameplay pitch (§17), where arrangements must avoid stacking
shards along the camera axis. Accounting truth (12 exist) plus arrangement discipline (12
separable in the capture) together satisfy "countable" `[Proposal]`.

### 4.3 Form allocations (Ready state)
`[Proposal]` Starting allocations — tune arrangement, never the total:

| Form | Allocation | Arrangement read |
|---|---|---|
| **Dual Blades** | 6 + 6 (each: 1A + 2M + 3S) | Two short clusters, one per hand side, tips forward-down; clear gap between clusters and between each anchor and its glove |
| **Sword** | 10 blade (2A + 4M + 4S) + 2S counterweight orbit at the off-shoulder | One long aligned line; the 2 orbit shards stay visibly *off* the blade line so the blade count reads as one weapon, not a fan |
| **Scythe** | 9 crescent (1A + 4M + 4S) + 3 inner counter-arc (1A + 2S) near the guiding hand | Wide curved crescent, empty centre (negative space is the read); no shaft — the inner arc implies the grip point without a pole/hilt |

Rules: anchors sit at the structural base of each cluster; tips are small shards (fastest visual
point); no allocation may place shards in a straight line *through* Elyra's body; form bounding
shapes are §7.1. Skill allocations (§9) temporarily re-split these 12 and must return to the
form allocation or orbit by beat end — a skill may never end with a shard unaccounted for.

### 4.4 Assignment: which shard goes to which slot
`[Proposal]` Deterministic, side-preserving assignment so transitions never cross the body
randomly:

1. Slots are authored per form/skill with class tags (A/M/S) and side
   tags (L/R/centre). Assignment matches class first, then minimises
   travel distance from current positions, then prefers same-side.
2. Anchors move least: A1/A2 keep their form-base roles across switches
   where possible (Dual↔Sword: A1 stays lead-hand base).
3. Assignment is computed once at beat start from a snapshot — never
   re-solved mid-flight (re-solving causes visible mind-changing).
4. Same input state → same assignment (replayable/debug, after 07's
   deterministic target-selection pattern `[Sourced]`). No RNG in
   choreography; variation comes from authored stagger/phase offsets.

## 5. Orbit / idle choreography

### 5.1 Orbit geometry
`[Proposal]` Orbit is a broken halo arc, not a full ring — a full ring collides with Elyra's
thin gold halo `[Canon]` and puts crystals in front of her face.

- 12 slots on a tilted ellipse behind/around the shoulders: radius
  ~0.55–0.75 m from body axis, height band shoulder-to-head-top,
  front sector (±50° around facing) kept empty in idle.
- Slot spacing uneven by design (golden-angle phase offsets) so the arc
  reads as a constellation, not a UI ring; anchors sit lowest/nearest
  the shoulders, small shards highest.
- Slow drift: whole arc rotates ≤10°/s in exploration idle, counter-
  bob per shard (amplitude ≤3 cm, period 2–3 s, phase-offset). Idle
  sparkle rare and dim `[Sourced, 15 §8.1]` — idle never competes with
  a telegraph.
- Shard orientation: long axis tangent to the ellipse, tips outward;
  slow self-rotation only in sanctuary/dialogue beats, never in combat
  (rotation noise hides form changes).

### 5.2 Context states
`[Proposal]` One orbit system, parameterised per context; transitions blend parameters, never
snap slots:

| Context | Radius/height | Motion | Emissive (§11) |
|---|---|---|---|
| Exploration | Wide, high | Drift + bob, lag behind movement (spring, §13.3) | Low |
| Combat (no form ready / between fights) | Tight, shoulder height | Drift stops; shards orient tips toward facing | Medium |
| Village/dialogue | Low, behind back, wide | Near-still, slow bob only | Lowest — Elyra reads without shards `[Sourced, 31 §6]` |
| Sanctuary | Converge to a slow vertical ring around Elyra | Rising motes are 15's; shards brighten + re-form | Warm peak, then settle |
| Dash | Tuck close, streamlined behind cloak line | Trails streak; silhouette = speed `[Sourced, 15 §8.1]` | Medium flare on dash-through i-frames |
| Low HP / hurt | Droop: height −15%, drift slows | No scatter (scatter = death only) | Dimmed, red gem pulse is Elyra's, not shards' |
| Death | Scatter outward + dim, then sanctuary pull `[Sourced, 15 §7.3]` | All 12 accounted in scatter + return | Fade to sanctuary white-gold |
| Cutscene | Director-authored slots per beat (55 owns staging) | Scripted, skippable beats must end in a legal state | Per beat |

Facing rule: orbit is authored relative to Elyra's facing, but slot *world* positions spring
toward targets — on a fast turn, shards sweep around her instead of teleporting with the facing
flip. Front-sector emptiness is judged in screen space at both pitches: a shard crossing the
face/torso centre in idle capture = FAIL (§17).

### 5.3 Movement coupling
`[Proposal]` Orbit pivot follows Elyra's root with lag (critically damped spring, §13.3); shards
trail opposite acceleration like the cloak `[Sourced, 25 §4 follow-through]`, overshoot ≤6 cm,
settle ≤300 ms. At sprint/dash speed the arc streams behind; it never lags so far that shards
leave the readable cluster around Elyra or cross a telegraph marker she is standing beside.
Teleport/respawn/fast-travel: clear trail history and snap orbit to Elyra (15 §6.2 trail rule) —
a trail line across the arena is a defect.

## 6. Assembly / disassembly / switch transitions

### 6.1 Transition catalogue
`[Proposal]` Five transitions cover everything; skills reuse them (§9):

| Transition | From → To | Total presentation | Readable silhouette by | Actionable |
|---|---|---|---|---|
| Assemble | Orbit → Ready | 300–420 ms | 140–180 ms | Immediately (attack may start; shards finish during startup) |
| Switch | Ready A → Ready B | 240–320 ms | 110–150 ms | Per 25 cancel matrix; first hit uses new form's startup |
| Disperse | Ready → Orbit | 350–500 ms | n/a (identity leaving) | Immediately; never blocks movement/dash |
| Recall | Flight/Field → Ready/Orbit | 250–400 ms | n/a | Skill data governs (49/07) |
| Ultimate enhance | Ready → Enhanced Ready | 350–500 ms staged beat (§10.4) | 200 ms | Ultimate data governs; cost beat inside it |

### 6.2 Path and timing craft
`[Proposal]`, inside 15 §8.1 (curved paths, ease-out, overshoot/settle, lock glint) and 25 §3
(switch 180–280 ms class):

- Paths are quadratic curves bowing *outward* from the body (never
  through Elyra/enemies where avoidable); stagger 12–25 ms per shard by
  travel distance, anchors first out / last in.
- Ease: fast departure, ease-out arrival, overshoot ≤4 cm, settle
  wobble one cycle ≤80 ms. Linear flight reads cheap `[Sourced,
  15 §1.3]`; excessive overshoot reads as loss of control.
- Lock moment: small glint + grouped chime (2–3 chimes per assembly,
  never 12 — §10.2). The glint marks "form ready" for the player and
  for capture review.
- Trails during transit: short ribbon streaks (§11.1), dying on lock;
  a transit trail must not draw the *next* form's arc before it exists.
- Interruption: dash/hurt/new switch/ultimate re-targets shards from
  current transforms with current velocities — never snap back to a
  transition start. Latest intent wins (buffer discipline, 25 §7);
  a queued switch pressed during assembly replaces the target form.
- Form persistence: Ready holds through a fight; Disperse only after
  combat ends (no enemy aggro for 2.5–4 s `[Proposal]`, tune with 07
  encounter pacing) or on dialogue/sanctuary entry. Dispersing between
  every swing is banned — it taxes readability and frame data.

### 6.3 Reconciling 15 vs 25 timings
`[Proposal]` 15's 0.25–0.45 s is *full settle*; 25's 180–280 ms is *switch-as-verb*. Both hold
if: silhouette readable ≤150 ms, gameplay actionable at the cancel point, last shard settles
≤420 ms as pure follow-through. Any implementation that makes the player wait for settle before
acting fails Q2 regardless of how pretty it is.

## 7. Form silhouettes at phone zoom / iso pitch

### 7.1 Screen-space targets
`[Proposal]` Author and judge in screen space at shipped ortho size, render scale 0.67 Medium
preset `[Sourced, BOUNDARIES/52]`, both candidate pitches (−30° / −35.264°), landscape phone
frame with thumbs/ HUD masked `[Sourced, 61 §7.5]`. Elyra height on screen = 1.0 unit:

| Form | Bounding read | Key separations |
|---|---|---|
| Dual Blades | Two clusters, combined width ~1.1–1.3, each cluster length ~0.55–0.7 | Cluster-to-cluster gap ≥0.18; anchor-to-glove gap visible; clusters at different heights in idle Ready (asymmetry = speed) |
| Sword | One line length ~1.25–1.45, diagonal at rest (~35–50° to horizontal in screen space) | Blade line never vertical (merges with halo/body) nor horizontal (merges with ground/telegraphs); counterweight pair clearly off-line |
| Scythe | Crescent diameter ~1.3–1.5, arc opening toward facing | Empty centre ≥0.45 across; crescent tips at clearly different heights; inner counter-arc inside the opening, not closing it |

- Minimum shard screen size: small shards ≥6 px long axis at 1080p-wide
  render before scaling `[Proposal, Verify on device]`; below that,
  countability is fiction. Minimum inter-shard gap in Ready ≥2 px so
  crystals separate instead of fusing into a solid weapon `[Canon]`.
- Diagonal facings are the collapse case `[Sourced, 25 §12]`: capture
  8 facings × 3 forms × 2 pitches; north-facing (away) forms compress,
  south-facing (toward camera) forms occlude Elyra — arc meshes and
  slot heights compensate, limb pose alone does not.
- Greyscale + desaturate-shrink test `[Sourced, 15 §1.1/31 §5]`:
  form nameable, Elyra findable (white bob + scarf band + cloak mass),
  shards separable from hair (hair is a cap mass; shards are discrete
  points with gaps — never arrange shards as a second hair-like arc
  directly above the head).

### 7.2 Pose coupling (hands guide, never grip)
`[Proposal]` Elyra's arms/hands *conduct* the shards: open mechanical gloves, palms toward
anchor shards, visible air gap at all times. No fist-around-hilt pose in any form, skill or
ultimate — a gripping pose implies a hilt the canon forbids. Per form: Dual = both arms active,
alternating lead; Sword = lead arm extended, off-arm counterbalances with the 2 orbit shards;
Scythe = two-hand conducting sweep, body rotation carries the crescent. Power chain
hips→torso→shoulder→arm→ shard tip, shards lag most `[Sourced, 25 §4]`. Clip craft is 05's; this
file owns the gap rule and the conducting-pose requirement.

### 7.3 Ready idle per form
`[Proposal]` Ready is not frozen: Dual clusters micro-orbit (±2 cm, opposite phase — restless);
Sword line breathes (tip sway ≤3 cm, slow); Scythe crescent slowly precesses (≤5°/s) like a held
threat. Motion amplitudes stay below telegraph-pose salience: a Ready form must never look like
an enemy wind-up or like Elyra is attacking when she is not.

## 8. Basic combos — presentation beats

`[Proposal]` staging inside 25 §3 frame data and 07 §7.1 combo character (Dual 4-hit branching,
Sword 3-hit, Scythe 3-hit wide). Combo rules/branches are 07's; this is what the shards do:

| Form | Beat pattern per hit | Shard behaviour |
|---|---|---|
| Dual Blades | Alternating cluster strikes; 4th hit = both clusters cross | Striking cluster streaks (trail + arc), other cluster counter-swings small; shards re-space within cluster per cut, never fully disperse; ender: clusters cross and hold 80–120 ms (readable X) |
| Sword | Wide arc → reverse arc → thrust/overhead ender | Blade line holds through arcs (slots rotate as a rigid-ish line with tip lag); ender compresses spacing toward tip (gather read) then releases |
| Scythe | Sweep → back-sweep → full spin ender | Crescent rotates around Elyra, inner arc counter-rotates; ender = 360° ring arc, longest trail residue `[Sourced, 15 §6.2 ≤~0.35 s]` |

- First hit from Orbit: nearest 4–6 shards (lead cluster/blade section)
  arrive by contact; the rest complete the form during active/recovery.
  Contact never waits for all 12 `[Proposal, from 25 §1]`.
- Whiff vs hit must differ `[Sourced, 25 §15]`: whiff = whoosh + arc
  only; hit = contact flash/sparks/hitstop tier. Shards do not slow on
  whiff (no fake resistance) and do not pass through enemies on hit
  without the flash marking contact point.
- Dash-attack: shards tuck during dash (§5.2), strike cluster leads out
  of the tuck; i-frame end rule is 07/25's, staging shows it by trail
  flare ending at strike start.

## 9. Per-skill presentation beats (3 slots × 3 forms)

Skill jobs/limiters are 49's, questions/examples 07 §7.1's `[Proposal there]`; working labels
below are presentation shorthand, **not canon names**. Every skill follows the same beat grammar
`[Proposal]`: **Gather** (shards re-split, player-side tell) → **Commit** (lock glint, aim
indicator dies) → **Strike** (contact sync, §10) → **Return** (shards stream to Ready
allocation). Gather is the player's own telegraph: white-gold, thin, never purple `[Sourced, 15
§2.3]`.

### 9.1 Dual Blades skills (speed/mobility expression)
| Slot | Working beat | Allocation during strike | Presentation notes |
|---|---|---|---|
| S1 reliable | Gap-close flurry: Elyra dashes through target line, clusters strike in passing | 5+5 clusters, 2S lead in flight ahead | Lead shards mark the path before Elyra moves (aim read); afterimage ghosts are 15's, capped; ends behind target in Ready |
| S2 utility | Cross-slash AoE around Elyra | 6+6 cross through centre, X hold at contact | X silhouette distinct from basic ender by wider radius + ground dust arc (15); never a ground fill (telegraph confusion, §12) |
| S3 defining | Counter-step: shards form a fan before Elyra; on trigger, fan collapses into a piercing line | 8 fan (2A+3M+3S) + 4 guard orbit → 12 line | Fan = readable "waiting" state, dimmed; collapse is the loudest Dual beat; whiff/timeout returns fan to Ready without strike flash |

### 9.2 Sword skills (precision/break expression)
| Slot | Working beat | Allocation during strike | Presentation notes |
|---|---|---|---|
| S1 reliable | Arc wave: blade swings, a white-gold wave leaves the tip | 10 blade + 2 counterweight; wave is arc mesh, not shards | Wave must not contain crystal shapes (count law); wave edge = hitbox edge (60/07 dimensions) |
| S2 utility | Guard-break thrust: shards compress to a point, gold flare, line strike | 12 converge to one spear-line, anchors at rear | Compression gather is long enough to read as break intent; impact = ring pulse + heavy spark tier (15 §7.1); shield enemies show clang/spark cue if resisted (61 shield job) |
| S3 defining | Rising launch: blade under-swings, shards fan upward at contact | 10 blade → 7 blade + 5 upward fan | Fan marks launch direction; enemy airborne read is enemy animation's (05/61), shards return before enemy lands |

### 9.3 Scythe skills (reach/control expression)
| Slot | Working beat | Allocation during strike | Presentation notes |
|---|---|---|---|
| S1 reliable | Sweep clear: wide crescent sweep, knockback | 9 crescent + 3 inner, as Ready | Widest basic-class arc; ground dust arc sells radius; recovery pose holds crescent open (commitment read, 25) |
| S2 utility | Pull-in: crescent hooks outward, shards stream inward dragging enemies | 6 hook arc flight + 6 anchor arc at Elyra | Inward stream direction is the information: trails point *toward* Elyra; pulled enemies' motion is 60/17's, shard stream must not cover their telegraphs (§12) |
| S3 defining | Ground ring: shards plant in a ring around Elyra, pulse once, return | 12 ring `FIELD`, evenly spaced, dimmed | Ring is discrete crystals + thin etched line, **never** a filled disc (that is enemy-telegraph language); pulse = edge brightening travelling around, then recall |

### 9.4 Skill staging rules (all nine)
- `[Proposal]` Gather duration scales with slot: S1 80–140 ms, S2
  140–220 ms, S3 220–340 ms, inside startup data (25 owns the numbers;
  if data and gather disagree, data wins and gather compresses).
- Aim indicators (where area-targeted) show during Gather only, die at
  Commit `[Sourced, 15 §2.3]`; soft-aim target bracket never covers the
  enemy's own telegraph.
- Refusal (cooldown/no resource) answers quietly <100 ms `[Sourced,
  25 §7]`: icon pulse + shards micro-flinch toward Gather then settle —
  never a half-assembly that looks like a cast.
- Interrupted skill (hurt/dash-cancel per 25 matrix): shards return
  from current positions; no strike flash, no contact audio. The player
  must be able to tell "cancelled" from "missed" by presentation alone.

## 10. Ultimates, sync points, audio

### 10.1 Ultimate presentation (enhancement, not a fourth form)
`[Canon]` Ultimate enhances the current form and damages Elyra (floor 1 HP); 48 owns
cost/cadence, 49 owns slot rules. Staging `[Proposal]`:

| Form ultimate | Enhanced allocation | Beat |
|---|---|---|
| Dual Blades | 6+6 clusters re-spaced wider, tips gold-edged; flurry ring of arcs around Elyra | Speed read: cluster micro-orbit doubles, trails lengthen slightly `[Sourced, 15 §8.1]`, combo arcs leave ghost residue (non-crystal) |
| Sword | 12 blade (counterweight pair joins the line — longest Sword read) | Reach read: extended line + wave finishers on enders; gather compression faster, flare brighter |
| Scythe | 10 crescent + 2 inner; crescent diameter +20% | Ring read: giant crescent sweeps + lingering shard field is `FIELD` allocation of real shards, counted, dimmed |

Enhancement must be readable at a glance vs normal Ready (spacing + gold edge + halo brightening
+ one ground ring pulse on activation `[Sourced, 15 §8.1]`) and must end visibly: gold edge
fades over 300–500 ms, spacing relaxes to Ready — no pop, no sudden dim mid-swing.
Duration/cooldown presentation (HUD) is 16's; shard spacing is the in-world timer backup.

### 10.2 Sync-point template (animation + VFX + audio)
`[Proposal]` staging on 25 §11 / 15 §1.4 contact timeline. One contact moment, many layers; data
timers trigger, animation tracks only add flavour `[Sourced, 25 §13]`:

| Time | Shards/animation | VFX (15 builds) | Audio (14 builds) |
|---|---|---|---|
| Press (t−startup) | First shard motion next frame; conducting pose starts | Trail emitters wake | Whoosh begins, rises with swing |
| Gather/lock | Lock glint on anchor shards | Small convergence sparkle, capped | Grouped crystal chime (2–3 notes, form-pitched) |
| Contact (t=0) | Strike cluster at full extension; hitstop tier starts | Contact flash + directional sparks at exact point | Transient crack on the frame; body 5–15 ms after |
| t+40–140 ms | Follow-through overshoot; cloak/scarf lag | Ring/dust; knockback as hitstop releases | Tail ring/decay, form family |
| Settle | Slots relax to Ready spacing | Embers fade ≤250 ms total | Silence — next cue owns the ear |

Form audio identity `[Sourced, 25 §3/§11]`: Dual bright short ticks, Sword mid clean ring,
Scythe low whoosh/deep body — distinguishable eyes-closed (25 Gate F6). Assembly chimes pitch by
form (Dual highest, Scythe lowest) so a switch is audible muted-screen; telegraph cues and
Elyra-hurt sting duck shard audio, never the reverse. Variation 2–3 takes + pitch ±~5%
`[Sourced, 25 §11]`; 12 simultaneous shard sounds is banned (voice limit per family).

### 10.3 Ultimate activation beat (cost must read)
`[Proposal]` Sequence, total 350–500 ms, inside ultimate data:
1. **Preview** (before press): HP ghost segment shows cost `[Sourced,
   49 §4.4]` — UI, 16 owns; shards idle-normal, no pre-glow that
   implies free power.
2. **Commit** (press): shards pull inward tight (gather), halo dims for
   ~80 ms — a held breath; input answered immediately.
3. **Cost paid**: HP bar drains to the paid amount at the same frame as
   a dark-red fracture flash across shard edges + low sting; Elyra
   flinches small (not a hurt reaction — no knockback, no mercy
   i-frame confusion). HP-actually-paid scaling/debt display is 48/16's;
   staging shows *that* payment happened, sized by paid fraction
   (brighter/wider enhancement when fully paid `[Proposal]`).
4. **Enhance**: shards burst to enhanced spacing, gold edge on, ground
   ring pulse once, music/VFX tier up (14/15). First enhanced strike
   may begin during this beat per data — enhancement is not a cutscene.
5. **End**: §10.1 fade; if Elyra is at 1 HP, shards droop-dim briefly
   (danger read) without implying death.

### 10.4 The purple-on-Elyra conflict (D1)
15 §8.1 stages self-damage as purple-dark crackle on Elyra, 25 §3 as purple/red pulse. Colour
law `[Canon]`: purple = corruption + scarf. `[Proposal]` Interim staging in §10.3 uses dark-red
(danger family) so the cost reads as *harm to Elyra*, not corruption touching her — a story
distinction writers may not want blurred. Owners (15/25/30) + integrator to rule; whichever
colour wins, it appears **only** at the cost-paid frame, never as a lingering ultimate tint, and
never on the ground.

## 10A. Transformation staging (2026-12-27 research)

Transformation = form switch + ultimate enhancement. Existing timings
govern (§6.1 catalogue, §10.3 ultimate beat); this section adds the
staging beats inside them. Cinematic routine form-changes are
**rejected**: no camera cut/zoom, slow-motion, body swap or i-frames
on a routine switch; Genshin-class 1.5–2.0 s burst cutscenes are not
the model for repeated iso mobile combat `[Proposal]`.

### 10A.1 Three-beat structure `[Sourced pattern]`

Anticipation → main peak → dissipation (§15 §1.3 in 15-vfx). Peak
brightness/size lands on the swap/contact frame; dissipation never
competes with the peak. First visible response <100 ms from press so
input feels simultaneous `[Sourced]`.

### 10A.2 Routine switch beats `[Proposal, inside §6.1 240–320 ms]`

1. **Anticipation 0–90 ms:** shards detach, pull inward, white edge
   brightens (15 §16.3 tier); Elyra keeps moving — switch never roots
   her (speed factor is 07/25 data, staging must not imply a stop).
2. **Main 90–150 ms:** 1–2-frame white silhouette flash of the
   *weapon only* (never Elyra's body), shards lock into the new
   silhouette (readable by 110–150 ms per §6.1), small ring +
   24–40 sparks (15 §11 budget).
3. **Dissipation to ≤320 ms:** halo/trails fade while attack/dash
   input is already accepted (buffer 200 ms `[Canon]`).

Cancel/commit: before the flash, dash cancels the switch (no
cooldown penalty implied by staging); after the flash the form is
committed, dash cancels recovery, attack buffers. Re-switch lockout
~350 ms `[Proposal]` prevents shard-state thrash; movement is never
locked. Interruption re-targets from current transforms (§6.2).

### 10A.3 Ultimate transformation `[Canon §10.3 governs]`

The 350–500 ms cost/enhance beat stands — research's longer
900–1,200 ms staging is rejected as cutscene creep; first enhanced
strike may begin during the beat. Additions adopted: peak flash is
weapon-only, red self-damage pulse lands exactly at enhancement
activation (§10.4 colour ruling pending), ≤80–120 particles + one
large halo, no per-shard lights, camera impulse ≤0.15° optional.
I-frames, if any, are 07/48 data — staging never grants them.

### 10A.4 Gates — all NOT RUN

| Gate | Proof |
|---|---|
| TR1 | Frame-counted switch: response <100 ms, silhouette ≤150 ms, actionable per §6.3 |
| TR2 | Cancel matrix capture: pre-flash dash-cancel, post-flash commit, buffered attack |
| TR3 | Ultimate beat: cost frame = red pulse frame = HP drain frame (§10.3) |
| TR4 | Worst case: switch/ultimate under 3 telegraphs hides no edge/wind-up (§12) |

## 11. Trails, material, emissive discipline

Construction recipes/budgets are 15's (§6 trails, §11 budgets); this section is the
shard-specific discipline those recipes must satisfy.

### 11.1 Trails
- `[Proposal]` One batched ribbon system for all shard trails (§13.4),
  not 12 `GPUParticles3D` emitters. Trail lifetime 0.12–0.25 s shard
  streaks, ≤~0.35 s Scythe residue `[Sourced, 15 §6.2]`; taper + fade
  both; white core → pale-gold edge; trail never brighter than the
  shard head; trails die with their beat and clear on teleport/recall.
- Swing arcs are authored arc meshes matching hitbox sweep `[Sourced,
  15 §6.1]`, pooled (≤2 alive: current + fading previous). Arc opacity
  capped so enemies/telegraphs behind the arc stay readable (§12);
  arc leading edge brightest, tail fades — direction is information.
- Trail width in screen terms: streak ≤ shard length; a trail wider
  than the crystal fuses shards into a solid ribbon weapon `[Canon
  risk]` and fails the count test.

### 11.2 Material
- `[Proposal]` One shared crystal material for all 12 shards, all forms,
  all states. Per-shard variation via instance custom data (emissive
  phase/amount) only — no per-shard unique materials, no per-shard
  lights `[Sourced, 15 §8.1]`. Shared-material uniform bugs (all shards
  flash together) are prevented by instance data, tested two-shard
  `[Sourced, 15 §13.3 pattern]`.
- Pixel-texture facets `[Canon style]`: flat facet planes with painted
  value steps, nearest-filter discipline per 04/54; no smooth
  glass/realistic refraction (Mobile renderer cost + style break).
  Transparency: shards are opaque. Translucent crystal over telegraphs
  is an occlusion/readability failure and a sorting/overdraw cost;
  glow comes from emissive + edge, not alpha `[Proposal]`.

### 11.3 Emissive tiers (white reserved)
`[Proposal]` Emissive is a state signal with a ceiling, inside 24's lighting look and 15's value
hierarchy (brightest = most important):

| Tier | When | Read |
|---|---|---|
| E0 dim | Dialogue/village, `FIELD` lingering | Present, quiet; Elyra/enemies outrank shards |
| E1 idle | Orbit exploration | Soft white, gold edge faint |
| E2 ready | Combat Ready/Strike | Clear white core, gold edge; below telegraph edge brightness |
| E3 peak | Contact frame, lock glint, ultimate activation (≤120 ms) | Brief peak, then decay — never sustained |
| E4 enhanced | Ultimate window | Gold edge sustained, core at E2 (edge, not core, carries enhancement) |

White-on-white: Briarford marble/sanctuary/snow backgrounds must not swallow shards — dark facet
plane + gold edge + contact shadow carry separation `[Proposal]`; capture test on bright plaza
stone `[Sourced, 31 §5 three-background]`. Night: shard emission rises via global
quality/lighting value `[Sourced, 15 §10]` but telegraph edge rises more — danger always
outranks beauty. No bloom dependence: the read must survive glow off / Low tier `[Sourced, 15
§11 quality scaling]`; never scale shard count, telegraphs or hit-flash by tier.

## 12. Hit readability vs telegraphs (the fairness interface)

`[Canon]` ≤3 simultaneous telegraphs, ≥0.45 s floor. Shard presentation is the largest white
moving object in the fight; it must never spend the player's telegraph attention. Rules
`[Proposal]`, enforcing 07/15:

1. **Ground belongs to danger.** Elyra's effects never paint a filled
   ground shape. Player areas read as discrete shards, thin etched
   lines, arcs in the air, or aim indicators that die at commit.
   Sanctuary rings (white-gold, slow) are the one ground exception and
   never appear mid-telegraph as a combat effect.
2. **Occlusion budget.** In worst-case capture (ultimate + 3 telegraphs
   + 6 enemies), shard/arc/trail pixels may not cover: any telegraph
   edge segment, any enemy wind-up silhouette, Elyra's body centre.
   Fix order: arc opacity → trail length → spark count → shard spacing.
   Never fix by dimming telegraphs.
3. **Value order.** Telegraph edge > contact flash > shard core (E2) >
   trails > ambient. If a screenshot's brightest object is a trail,
   the frame fails `[Sourced, 15 §1.1]`.
4. **Motion separation.** Enemy wind-ups are pose + filling marker;
   Elyra's gathers are inward shard convergence. A gather must not
   mimic a wind-up silhouette (no rearing crystal mass above an enemy)
   and shard flight paths must not cross *through* a telegraph marker
   in a way that hides its fill progress.
5. **Hit attribution.** Contact flash/sparks at the exact contact point,
   directional spray along hit vector `[Sourced, 15 §7.1]`; multi-target
   Scythe hits flash per enemy but hitstop applies once, highest tier
   `[Sourced, 25 §5]`. Damage numbers small/peripheral or off — numbers
   masking hazards is a known failure `[Sourced, 15 §1.3]`.
6. **Elyra hurt vs Elyra hitting** must differ in colour, screen
   response and sound `[Sourced, 15 §7.2]`: purple spray + vignette +
   sting when hurt; white-gold sparks, no vignette, when hitting.
   Ultimate cost beat (§10.3) is a third, distinct signature — smaller
   than hurt, never confused with enemy damage.
7. **Boss phases 66/33** `[Canon]`: phase transition is a grace beat
   `[Sourced, 25 §10]`; shards return to Ready during it (no lingering
   `FIELD` ring under the boss), ultimate duration pause/refund rules
   are 48's — staging never shows enhancement expiring *because* of a
   transition the player could not control.

## 13. Implementation architecture (Blazium/GDScript)

Craft owners: coding architecture 40, content data 56, engine facts 28, VFX pooling 15 §12,
collision 60. This section is the shard-specific shape those owners implement inside. All engine
API claims `[Verify]` in Blazium 0.9.149 — docs read are Godot 4.x (Sources).

### 13.1 Node shape
`[Proposal]`
```text
Elyra (CharacterBody3D, 60 owns body/capsule)
├── Visual (Node3D)                  # detailed HD-2D Elyra sprite 256×384, 8-dir (05/25/120)
│   └── ElyraSprite                  # 2D sprite in 3D town; facing/pivot anchors read-only (§13.2)
├── ShardDirector (Node3D)           # orbit pivot; owns all shard state
│   ├── ShardSprites ×12             # 12 separate 2D crystal sprites, never MeshInstance3D
│   ├── ShardTrails                  # pooled VFX trails (15 builds)
│   └── ArcPool                      # pooled arc VFX (15 builds)
├── HitboxComponent (Area3D, 60 §7)  # one per attack, never per shard
└── HurtboxComponent (Area3D, 60 §7)
```
- Shards are **not** baked into Elyra's sprite and not children of her
  visual node: the director is a pivot sibling to the visual, so shard
  transforms are authored/simulated in Elyra-local space and never
  inherit sprite-frame accidents. Each shard remains a separate 2D
  sprite at all times (count law).
- Hand/facing anchors are read from Elyra's current sprite facing +
  authored anchor offsets (§7.2) — there is no skeleton/bone attachment
  for the HD-2D cast. Shards spring toward slots defined relative to
  anchors/facing; they are never parented to the sprite (parenting
  would snap shards to frame changes and break transit).

### 13.2 Data model
`[Proposal]` Resources authored as data (56 schemas/IDs), tuned without code edits `[Sourced, 07
Step 1]`:
```text
FormDef        id, allocation[12]{class,side}, ready_slots[12]{pos,rot,scale},
               ready_idle params, audio family, arc mesh ids
SkillPresDef   skill_id (49), gather/strike/return allocations + timings,
               arc id, vfx id, audio id, sync offsets
UltimatePresDef form_id, enhanced slots, activation beat timings, end fade
OrbitDef       context params (§5.2): radius, height, drift, emissive tier
```
Slot transforms are authored in Elyra-local space (facing = −Z or project convention, 60/50 own
axes) and validated: 12 slots, class counts match §4.1, no slot inside body capsule, min
inter-slot gap (§7.1), front- sector rule for orbit. Validator runs in CI/headless (57) — a form
def with 11 slots fails the build, not playtest.

### 13.3 Director update
`[Proposal]`
- Fixed 12-slot state arrays (preallocated packed arrays: position,
  velocity, target slot, state, phase). Per frame: compute target
  transforms from current beat (orbit/ready/strike curve), integrate
  critically-damped springs / curve blends, write 12 instance
  transforms + custom data. **No per-frame allocation**: no new arrays/
  dictionaries/strings in the loop, cached node refs, typed GDScript,
  `StringName` constants `[Sourced pattern, 15 §12.1]`.
- Presentation update in `_process` (visual), gameplay timers on physics
  delta with explicit timescale `[Sourced, 25 §13]`; hitstop freezes
  strike-slot animation + Elyra/enemy actors locally, telegraph timers
  keep running `[Sourced, 25 §5 proposal — Gate F3 decides]`. Shard
  springs must not advance during local freeze or contact poses smear.
- Deterministic assignment (§4.4) + seeded phase offsets only; no RNG
  in update. Debug overlay: state counts (assert =12), slot gizmos,
  freeze/step, form/skill id, emissive tier — debug builds only,
  stripped in release `[Sourced pattern, 60 §13.1]`.

### 13.4 Rendering choices
- **Shards:** 12 separate 2D sprites `[2026-12-28 lock]`, one node per
  crystal, transforms/emissive-tier driven by ShardDirector
  `[Verify sprite node/API in Blazium 0.9.149]`. Never MeshInstance3D,
  never MultiMesh, never merged into one mesh/sprite. Visibility bounds
  must cover orbit+form extents or shards cull at screen edges — set
  generously, test at edges. Shadow casting: off by default
  `[Proposal]` (12 small crystals, shadow cost + noisy shadows);
  grounding comes from Elyra's contact shadow. Revisit only with
  capture proof that form height reads wrong.
- **Trails:** custom ribbon mesh rebuilt per frame from ring-buffered
  shard positions, all 12 ribbons in one surface/draw. `ImmediateMesh`
  is designed for simple geometry that changes often and is inefficient
  for complex geometry `[Sourced, Godot docs]` — 12 ribbons × ≤16
  points is the intended scale; preallocate buffers, cap points
  `[Sourced, 15 §6.1]`. Alternative `GPUParticles3D` trails
  (`trail_enabled` + `RibbonTrailMesh` + `use_particle_trails`
  `[Sourced, Godot docs]`) are 15's recipe for projectile heads; for 12
  persistent shards they cost an emitter/draw each and complicate
  recall-clearing — rejected here, `[Verify]` if 15 contests.
- **Arcs/sparks/rings:** pooled via VfxManager `[Sourced, 15 §12]`;
  prewarm + shader-compile at load/area entry so first assembly/ultimate
  never hitches. Pool exhaustion logs loud in dev; never steal a
  telegraph or Elyra's form shards `[Sourced, 15 §12.1]`.
- **Hit detection:** one hitbox Area or shape query per attack, thrown
  shards one swept group query `[Sourced, 60 §7.2/§7.3]`. Shard
  transforms never drive damage; a shard visually touching an enemy
  outside the active window deals nothing, and the arc/hitbox agreement
  test (§17) keeps that from feeling like a lie.

### 13.5 Performance cost (budget, not measurement)
`[Proposal]` starting caps inside BOUNDARIES totals; 08/52 own proof:

| Item | Draw calls | Tris | Notes |
|---|---|---|---|
| 12 shard sprites | 12 sprites (count inside BOUNDARIES draw tiers) | n/a — 2D sprites, no tris | Separate from Elyra's 256×384 body sprite; never merged/baked |
| Trail ribbons | 1 | ≤1k | Transparent: overdraw-capped by width/lifetime (§11.1) |
| Swing arc (pooled) | 1 (2 peak) | ≤0.5k | Additive, short-lived |
| Sparks/flash/ring (pooled, 15) | 1–3 | particle caps 15 §11 | Worst frame = ultimate + 6 enemies + 3 telegraphs |
| **Shard system typical / peak** | **≤5 / ≤8** | **≤4k** | Of ≤120 design draw calls; CPU: 12 springs + ribbon rebuild, measure — target <0.2 ms `[Verify]` |

Quality scaling order `[Sourced, 15 §11]`: spark counts → trail points → arc residue →
emissive/glow → render scale (52). Never: shard count, form silhouette, telegraphs, hit-flash.
Low tier = same game, plainer.

## 14. Failure modes (what bad looks like, how to detect it)

| Failure | Cause | Detection / fix order |
|---|---|---|
| Solid weapon read | Slots too tight, trails too wide, arc too opaque | Freeze-frame count test → widen gaps → narrow trails → cut arc opacity |
| Shards occlude Elyra face/torso | Orbit front sector filled; south-facing form slots | 8-facing capture → bias slots back/side, raise/lower bands |
| Shards hide enemy wind-up/telegraph | Arc/trail/spark coverage in worst frame | §12 occlusion capture → opacity/length/count cuts, never telegraph dimming |
| Visual noise / everything white | E3 peak sustained; idle sparkle; ambient competing | Value-order screenshot → emissive tiers → ambient duck in combat (15) |
| Form unnameable | Allocations too similar; bounding shapes overlap | Greyscale name test → arrangement (§7.1), not brightness/colour |
| Switch feels laggy | Waiting for settle; assembly before startup | Frame-step press→motion→contact → §6.3 staging |
| Shard count lies | Echo crystals, wave with crystal shapes, hidden shard | Accounting assert + freeze count → cut echo/wave shapes |
| Trail line across arena | Teleport/recall without history clear | Respawn/fast-travel test → clear ring buffers (15 §6.2) |
| All shards flash together | Shared material uniform instead of instance data | Two-shard test → instance custom data (§11.2) |
| First ultimate hitches | Shader compile / pool instance on first use | First-use profile → prewarm (15 §12) |
| Shards cull at screen edge | Sprite visibility bounds too small | Edge-of-screen capture → widen bounds (§13.4) |
| Ultimate cost invisible / confusing | Cost beat merged with hurt feedback; purple read as corruption | Naive tester: "what did that cost you?" → §10.3/§10.4 |
| Scythe reads as corruption | Crescent + purple-adjacent staging; ground fill ring | Colour audit: scythe stays white-gold `[Sourced, 15 §8.2]`; ring = discrete shards (§9.3) |
| Dual clusters merge into one blob | Clusters too close at diagonal facing | Diagonal capture → cluster gap/height asymmetry (§7.1) |

## 15. Chapter 1 / vertical-slice scope

How many forms/skills Ch1 contains is an open 49 decision; canon Ch1 story beats include
Dawnbrand waking in Ch1 `[Canon, 49 §2]`. Staging order `[Proposal]` — each stage
shippable-looking, no placeholder solid weapon at any stage (Q5):

| Stage | Build | Proves |
|---|---|---|
| VS-A | Orbit (all contexts §5.2) + Sword Ready + basic combo + assemble/disperse | Count, silhouette, gap rule, 12-separate-2D-sprite architecture, capture harness |
| VS-B | Dual Blades Ready/basic + Switch Sword↔Dual + dash tuck | Switch staging, assignment, cancel integration (25) |
| VS-C | Scythe Ready/basic + S1 skills all forms | Third silhouette, gather grammar, telegraph coexistence |
| VS-D | S2/S3 skills all forms + Sword ultimate (cost beat) | Full beat catalogue, ultimate staging, worst-case frame |
| Ch1 final | All 3 forms, 3 skills + ultimate each, sanctuary/death/dialogue orbit states | Chapter-complete kit; remaining ultimates reuse §10.1 pattern |

Cut order if time squeezes `[Proposal]`: S3 presentation complexity first (simpler allocation,
same job), then ultimate variant beats — never cut a form's basic silhouette, switch, or the
count discipline. A form that exists only as a menu icon with no Ready staging is not "in" — say
so in the digest instead of implying coverage.

Production cost honesty `[Proposal]`: per form ≈ allocation/slot authoring + Ready idle + 3–4
combo beats + 3 skill beats + ultimate beat + audio family + captures. The expensive part is
iteration at phone zoom, not mesh modelling (one crystal sprite family, 12 separate sprites). Budget tickets by beat count (3
forms × ~8 beats = 24 beats + orbit contexts), each beat with capture evidence; makers never
self-QC (§17).

## 16. Anti-patterns (ban list — instant review flags)

- Solid weapon mesh, hilt, grip pose, or shards fused by glow/trail into
  one silhouette `[Canon]`.
- Spawning/despawning/duplicating shards; echo crystals; crystal shapes
  inside waves/projectiles that inflate the count.
- Per-shard nodes with own materials/lights/particles; per-shard
  hitboxes; shard collision blocking movement `[Sourced, 60 §7.3]`.
- Assembly gating input, eating the 200 ms buffer, or dispersing to
  orbit between swings.
- Colour-coding forms (elemental tints) or purple/red form identity —
  reserved palette `[Canon]`; form = silhouette + rhythm + audio.
- Filled ground shapes for Elyra's areas; lingering white rings that
  read as sanctuary/telegraph; trails brighter than shard heads.
- Sustained E3 emissive, bloom-dependent readability, translucent
  shards over telegraphs.
- RNG choreography, mid-flight re-assignment, snap-to-start on
  interrupt, teleporting orbit slots on facing flip.
- Authoring/checking forms in Blender front view or editor zoom only;
  beauty captures as proof `[Sourced, 15 §13/25 §12]`.
- Quoting this file's `[Proposal]` numbers as proven, or owners' numbers
  from here instead of from 07/15/25/48/49.

## 17. QC gates — all NOT RUN

Independent QC decides final status; makers never self-QC `[Canon master ruling]`. Internal
real-Blazium-renderer capture is mandatory for visual work; screenshots go to Neonyne only on
ask. Until a gate runs with evidence in the ticket, its status is **NOT RUN** — not "basically
done". Capture set per 15 §13.1 (gameplay zoom, real scene, freeze- frames, desaturated+shrunk,
noon/dusk/night, worst case together, overdraw view, 60 fps video scrub).

| Gate | Criterion | Status |
|---|---|---|
| SH1 Count | Freeze-frames (orbit, each Ready, mid-switch, each skill strike, each ultimate): reviewer counts 12 separate crystals; accounting assert =12 in debug run | NOT RUN |
| SH2 Form identity | Greyscale phone-size captures, 8 facings × 3 forms × both pitches: form named ≤1 s, Elyra findable, face/torso unoccluded | NOT RUN |
| SH3 Instant response | Frame-step: press→first shard motion ≤1 frame; contact on data timeline ±1 frame at 60 fps; switch first-hit uses new form startup | NOT RUN |
| SH4 Telegraph coexistence | Worst frame (ultimate + 6 enemies + 3 telegraphs, night + rain): §12 occlusion/value rules hold; telegraph edge = damage edge (07/15 tests) | NOT RUN |
| SH5 Arc/hitbox agreement | Arc edge vs hitbox edge stand-tests per form/skill; whiff/hit presentation differ; no shard-touch damage outside active window | NOT RUN |
| SH6 Ultimate cost read | Naive tester states cost + enhancement unprompted; cost beat distinct from hurt; 1 HP cast staging matches 48 paid/debt rule | NOT RUN |
| SH7 Audio identity | Eyes-closed form naming from combo + switch chimes; muted-phone visual twins complete (25 F6) | NOT RUN |
| SH8 Performance | Device (POCO X6 Pro current target, not min spec): shard system ≤8 draw calls peak, frame time holds in worst fight, no first-use hitch, 10-min thermal check (08 owns method) | NOT RUN |
| SH9 Interrupt robustness | Scripted dash/hurt/switch/ultimate interrupts at every beat phase: no snap, no lost shard, no stale trail, buffer behaviour per 25 F4 | NOT RUN |
| SH10 Context states | Village/dialogue/sanctuary/death/respawn/fast-travel orbit states: Elyra reads without shards where required; trail history cleared | NOT RUN |

## 18. Open decisions

| # | Decision | Owner / needed by |
|---|---|---|
| D1 | Ultimate cost-beat colour: dark-red (this file) vs purple-dark (15/25) vs other | 15/25/30 + integrator; before VS-D |
| D2 | Camera pitch −30° vs −35.264° (silhouette targets re-checked after) | 50/01 + Neonyne device A/B; before form final |
| D3 | Ch1 form/skill availability vs full kit (§15 stages assume full kit by Ch1 final) | 49/Lead B; before Ch1 scope lock |
| D4 | Shared slot cooldowns confirmation (presentation assumes no refresh flash on switch) | 48/49/07; before skill data authoring |
| D5 | Disperse delay after combat (2.5–4 s seed) + manual disperse input existence | 07/16; VS-A tuning |
| D6 | Shard shadow casting on/off; emissive tier values in shipped lighting | 24/15 + capture proof; VS-A |
| D7 | Trail implementation contest: batched ribbon (here) vs GPUParticles trails (15 recipe) | 15 + prototype measure; VS-A |
| D8 | Skill working beats §9 vs final skill designs/names (07/49/writers) | Lead B; beats re-staged if jobs change |
| D9 | Local vs global hitstop effect on shard springs | 25 Gate F3; before feel lock |

## 19. Checklist (copy into the ticket)

Per form/skill/ultimate beat:
- [ ] Allocation sums to 12; class/side tags valid; validator green
- [ ] Gather → Commit → Strike → Return beats staged; return ends in
      Ready allocation or Orbit, nothing unaccounted
- [ ] Silhouette nameable greyscale at phone zoom, both pitches,
      diagonal facings; gaps (§7.1) hold; anchor-glove gap visible
- [ ] Press answered next frame; contact sync (flash/sparks/audio/
      hitstop) on data timeline; whiff ≠ hit; refusal quiet <100 ms
- [ ] Arc edge = hitbox edge; no filled ground shape; occlusion/value
      rules (§12) hold in worst-case capture
- [ ] Trail/emissive inside §11 tiers; white-gold only; no purple/red
      except ruled cost/hurt beats; Low tier read unchanged
- [ ] Interrupt paths (dash/hurt/switch) re-target without snap;
      trail history cleared on teleport/recall
- [ ] Draw calls/tris inside §13.5; pooled VFX prewarmed; no per-frame
      allocation in director update
- [ ] Capture set attached (15 §13.1); gate rows claimed honestly
      PASS/FAIL/NOT RUN; independent reviewer named

Per release of this system: SH1–SH10 evidence or explicit NOT RUN list in the digest;
BOUNDARIES/ROUTER/index sync is the integrator's same- change duty `[Canon standing rule]` —
this file landing alone is not "synced".

## 20. Sources (accessed 2026-12-27; URLs verbatim from search results)

Internal owners (read first): `BOUNDARIES.md`, `44-how-to-research-game-dev.md`,
`07-combat-design.md`, `15-vfx.md`, `25-animation-combat-feel.md`, `31-character-design.md`,
`48-game-balance.md`, `49-skills-and-skill-trees.md`, `60-character-controller-physics-collision.md`,
`61-enemy-creature-roster-design.md`. Canon/master directive win on conflict.

Reference games:
- Alabaster Dawn press kit (Radical Fish Games):
  https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Hades weapons/aspects (PC Gamer):
  https://www.pcgamer.com/how-to-upgrade-hades-weapons-tier-list-titan-blood
- Devil May Cry 5 Dante switching (PC Gamer):
  https://www.pcgamer.com/devil-may-cry-5-is-shaping-up-to-be-an-exceptional-return-for-the-series/
- Armiger / royal arms (Final Fantasy Wiki):
  https://finalfantasy.fandom.com/wiki/Armiger
- NieR: Automata weapon/Pod presentation (GameSpot):
  https://www.gamespot.com/articles/nier-automata-feels-like-a-platinum-games-classic/1100-6440908/
- Formchange (Kingdom Hearts Wiki):
  https://www.khwiki.com/Formchange

Engine: verify sprite/VFX APIs in Blazium 0.9.149 before use.
(Historical/superseded 2026-12-28: MultiMesh / BoneAttachment3D /
ImmediateMesh shard architecture is dead scope — shards are 12
separate 2D sprites, never MeshInstance3D.)

Evidence honesty: reference claims are from the pages above, not from playing the games; no
in-engine prototype/capture/device run exists yet. Staging numbers are `[Proposal]` seeds inside
owner frame data, to be falsified by SH1–SH10.
