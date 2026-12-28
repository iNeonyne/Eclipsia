# 25 — Animation + Combat Feel / Game-Feel Juice (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric**
> (locked ortho camera, not free-orbit), Blazium 0.9.149 (Godot 4.x line) /
> GDScript, Android mobile-only (no desktop). Elyra fights with **flying white crystal shards
> that visibly assemble** into **Dual Blades / Sword / Scythe** (never solid
> conventional weapons, no hilt, freeze-frame countable-shards test). Each form:
> 3 skills + an ultimate that enhances the form and damages Elyra herself
> (never below 1 HP). Dash + soft auto-aim. Chapter 1 first.
>
> **Locked numbers this file must never break `[Canon]`:** enemy telegraph
> **floor 0.45 s**; **≤6 enemies alive**; **≤3 simultaneous telegraphs**;
> **input buffer 200 ms**; boss phases **66% / 33% HP** (workflow 18).
>
> **How to read numbers:** `[Canon]` = locked, do not tune away.
> `[Sourced]` = from a cited source in §17. `[Proposal]` = Eclipsia starting
> value to validate in-engine + on device; never quote it as proven.
> If this file conflicts with canon / master directive, canon wins — flag it.
>
> **Companions:** `05-rig-animation.md` (rig/clips), `07-combat-design.md`
> (when attacks may hurt, tokens, combos), `15-vfx.md` (how effects are built,
> reserved colours: white/gold = Elyra/sanctuary, purple = corruption/danger),
> `18-boss-design.md` (phases/arena), `14-audio-music.md`, `08-mobile-performance`.
> **This file owns:** how combat *feels in time* — anticipation, frame data,
> hitstop, shake, cancels, buffer behaviour, VFX/audio sync, iso readability
> of motion. It does not own damage numbers, VFX construction, or boss kits.
>
> **Known conflict to reconcile (integrator):** workflow 07 §2.7/§5 lists a
> 150 ms attack / 100 ms dash buffer as a tuning start. The locked buffer is
> **200 ms `[Canon]`** — 07 should be updated to match; until then this file
> and canon govern. Do not silently implement 100/150 ms.

---

## 1. The one asymmetry that runs everything

**Elyra is instant. Enemies are readable.** That single rule resolves most
feel arguments:

- **Player attacks get almost no wind-up.** Sourced guidance: player attacks
  get no anticipation or ≤50 ms, or controls feel laggy; the first frame after
  the press must already be strike/smear/shard-motion `[Sourced]`. Elyra's
  anticipation is *visual richness inside an immediate response* — shards
  snap toward the form, cloak/cloth lags, body coils — never a delay before
  something happens. Press → visible answer within ~100 ms total
  input-to-response `[Sourced, 07]`, ideally first motion next rendered frame.
- **Enemy attacks are mostly wind-up.** Telegraph floor 0.45 s `[Canon]`,
  scaled up with punishment (§9). Enemy anticipation is a *gameplay signal*,
  not decoration: silhouette change + ground marker + audio, ≥2 channels,
  never colour alone `[canon/07]`.
- **Weight lives after contact, not before it (for Elyra).** Hitstop, held
  impact pose, follow-through, recovery length, audio body, shake — that is
  where Dual Blades vs Scythe weight is expressed. A heavy form that is slow
  to *start* feels broken; a heavy form that is slow to *recover* feels heavy.
- **Juice is layered, tiered, and capped.** Every meaningful hit stacks
  several channels at once (flash + sparks + hitstop + shake + sound +
  knockback) `[Sourced: Vlambeer]` — but tiers separate routine from rare,
  or constant max juice becomes sensory fatigue and hides telegraphs
  `[Sourced]`. Routine Dual Blades hits are *light*; kills, Scythe finishers,
  ultimates, and Elyra being hit are *loud*. If everything screams, nothing does.
- **Feedback never changes outcomes.** Shake/hitstop/flash are presentation.
  Hitboxes, telegraph timing, and damage are data (§13) and must be identical
  with juice toggled off. This is also the A/B test (§14).

Benchmarks (≥3, per studio rule): **Hades** (iso action, dash-centric,
middle-ground juice, directional hit FX, input buffering treated as a feature
in patches `[Sourced]`), **Hollow Knight** (restrained feedback, 100 ms attack
buffer reference `[Sourced, 07]` — Eclipsia's buffer is longer by canon),
**Dead Cells** (upper bound: generous feedback that can overwhelm — the
ceiling to stay under `[Sourced]`), plus Vlambeer's *Art of Screenshake* as
the technique canon `[Sourced]`.

## 2. Timing model: author in milliseconds, never frames

Eclipsia design target is 60 FPS; 120 is gated opt-in (29/52). Frame counts halve in meaning
between 60 and 120 Hz, so:

- **All gameplay timing is authored in seconds/ms** in data resources
  (startup, active, recovery, cancel points, hitstop, buffer). Frame counts
  in this file are *60 fps equivalents for discussion only* (1 f ≈ 16.7 ms).
- Verify feel at **30 / 60 / 120 fps** (Gate F5). A move tuned only at 120
  will feel mushy at 30; hitstop defined in frames will double at 30.
- Every attack (Elyra, enemy, boss) has the same anatomy:

```
[anticipation/startup] → [active] → [follow-through] → [recovery] → actionable
        │                     │              │               │
   shards assemble /     hitbox on,     pose overshoots,  cancel windows
   enemy telegraphs      contact frame  cloth/shards lag  open here (§7)
```

- **Contact frame** = first active frame where hit can register. VFX flash,
  audio transient, hitstop, and shake all key off *this* moment, not off
  animation start (§11).
- **Commit point** (enemies): the moment after which the attack's direction/
  area no longer tracks Elyra. Must be *before* active, visibly (pose locks,
  marker stops following). Tracking that continues into active frames is the
  classic "unfair homing" complaint.
- **Actionable frame**: first moment a buffered input may fire. Recovery
  animation may continue past it as pure follow-through (blend out) — the
  player must never wait for cloth to settle before they can act.

## 3. Per-form feel identity + starting frame data `[Proposal]`

Forms must feel different in *rhythm*, not just damage. Starting data below
is a tuning seed for the metrics arena, not canon. All values ms at any fps.

| | Dual Blades | Sword | Scythe |
|---|---|---|---|
| Fantasy | Fast, many small cuts, mobility | Balanced, deliberate arcs | Slow, huge sweeps, commitment |
| Basic combo | 4 hits, branching | 3 hits | 3 hits, wide arcs |
| Startup (hit 1) | 60–90 | 110–150 | 180–260 |
| Active per hit | 70–110 | 100–140 | 130–190 |
| Recovery (mid-combo) | 90–140 | 160–220 | 260–380 |
| Recovery (combo ender) | 220–300 | 320–420 | 520–700 |
| Hitstop on connect | 25–40 (light tier) | 45–65 | 70–100 |
| Trauma add on connect | 0.08–0.15 | 0.18–0.28 | 0.30–0.45 |
| Knockback | Small, keeps enemy in combo | Medium, repositions | Large, clears space |
| Dash-cancel opens | Early recovery | Mid recovery | Late recovery (commitment is the cost) |
| Shard motion | Shards orbit/streak, reassemble per cut | Shards form blade, hold shape through arc | Shards form long crescent, trail lingers |
| Audio character | Bright, short, crystalline ticks | Mid body, clean ring | Low whoosh, deep body, long tail |

Rules that keep the table honest:

- **Startup is sacred:** never lengthen startup to make a form "feel heavy"
  (see §1). Scythe's 180–260 ms startup is the *ceiling* and must be filled
  with immediate shard-assembly motion + a rising whoosh so the press is
  answered instantly even though contact comes later. If playtesters call
  Scythe unresponsive, cut startup and add recovery — not the reverse.
- **Recovery is the price.** Ender recovery is where Elyra is punishable;
  dash-cancel (§7) is the skilled escape, priced per form above.
- **Form switch is a combat verb, not a menu.** Switch animation: shards
  burst apart and reassemble, 180–280 ms total `[Proposal]`, usable as a
  cancel from mid/late recovery (§7), brief shard-flash on completion so the
  new form reads at iso zoom. Switching must never be so slow that players
  pick one form forever, nor so free that form identity dissolves. Test:
  switch mid-combo in the arena and confirm the new form's first hit lands
  with its own startup, not a leftover timer.
- **Skills** (3 per form) sit one tier above basics: longer startup is
  allowed *only* with a clear player-side tell (shard gather, aim indicator
  white-gold per 15 §2.3) and a bigger payoff. **Ultimates** get the full
  stack (§6/§11 top tier) plus the self-damage beat made readable: a brief
  purple/red pulse on Elyra + distinct audio sting at activation, so the
  player learns "this costs me" from feedback, never from a wiki. Ultimate
  never drops Elyra below 1 HP `[Canon]`.
- **Shard law in motion:** at any freeze-frame, shards are countable separate
  crystals assembling the shape — no solid blade, no hilt `[Canon]`. Trails
  (15 §6) may streak between shard positions but must not fuse them into a
  solid weapon silhouette. This is a feel issue too: the *assembly* is
  Elyra's anticipation language, replacing a conventional wind-up.

## 4. Anticipation + animation craft (3D iso specifics)

Classic principles, translated for small-on-screen 3D:

- **Counter-movement first (enemies + heavy player moves):** anticipation
  goes opposite the strike — pull back before lunging, coil before sweeping.
  Rule of thumb: anticipation ≈ ⅓ the main action's length `[Sourced]`.
  For enemies this *is* the telegraph pose; exaggerate silhouette (raised
  weapon, widened stance, lowered centre) because at iso zoom the outline
  is what reads, not facial detail `[Sourced]`.
- **Hold the extremes, rush the in-betweens:** timing, not frame count, is
  the feel `[Sourced]`. Ease-out of anticipation (slow build), near-instant
  strike (smear/trail covers the gap), held impact pose (hitstop lives
  here), ease into recovery with overshoot past neutral, then settle.
  Linear interpolation through a swing = weightless, however good the model.
- **Power chain:** hips → torso → shoulder → arm → shard tip, each lagging
  ~1 frame (at 60 fps) behind the previous `[Sourced pattern]`. In 3D this
  is keyframed offset, not simulation. Shards lag *most* — they are flying
  crystals, their slight delay behind the hand sells both weight and magic.
- **Follow-through + secondary motion:** cloak, scarf, hair, and loose
  shards continue 2–4 frames after the body stops, overshoot, settle with
  diminishing amplitude `[Sourced]`. Elyra's tattered cloak is her biggest
  readability asset in motion — it must trail *opposite* dash/attack
  direction so direction reads from silhouette alone.
- **Squash & stretch: pose, not jelly.** In 3D, do not scale Elyra's mesh
  like a cartoon (breaks the dark-fantasy tone and the shard silhouette).
  Get compression from pose: crouch depth, shoulder drop, root height
  ±3–6% `[Proposal]` on land/impact, stretch from full extension at strike
  apex. Enemies (especially corrupted, non-humanoid) may squash more —
  corruption is allowed to look wrong.
- **Smear = shard trail + arc mesh, not deformed limbs.** One fast arc
  (15 §6) at strike speed; the arc's leading edge is the hitbox edge.
  An arc prettier/wider than the hitbox is a lie that teaches wrong spacing.
- **Hit reactions:** first frame strongest — target already displaced at
  contact, flash on target, knockback starts *after* hitstop releases
  `[Sourced pattern]`. Light enemies flinch per hit (Dual Blades rhythm);
  heavy/boss enemies flinch only on tier thresholds (stagger meter), else
  Elyra's fastest form stun-locks the boss — a feel *and* balance failure.
- **Deaths:** brief hitstop (kill tier, §5) → dissolve/collapse with
  permanence where cheap (decal residue, dropped shards/corruption stain)
  `[Sourced: Vlambeer permanence]`. Death must never hide a live telegraph
  underneath it (15 §1.3).

## 5. Hitstop (freeze frames)

Sourced scale: light hits 2–5 f, kills 6–12 f at 60 fps, hard cap ~20–30 f;
Hades ≈4 f basic / 7–8 f heavy as a middle-ground reference `[Sourced]`.
Eclipsia tiers `[Proposal, inside sourced range]`:

| Tier | When | Duration |
|---|---|---|
| Light | Dual Blades basic connect | 25–40 ms |
| Medium | Sword basic, skills | 45–65 ms |
| Heavy | Scythe basic/ender, heavy skill | 70–100 ms |
| Kill / stagger-break | Killing blow, boss stagger | 100–140 ms |
| Ultimate / phase break | Ultimate connect, boss phase transition hit | 140–180 ms, rare only |
| Elyra hurt | Enemy hit lands on Elyra | 60–90 ms + red vignette pulse |

Hard rules:

- **Local, not global, by default `[Proposal]`:** freeze attacker + victim
  (their animation + movement), let the rest of the world — including other
  enemies' telegraph timers — keep running. Rationale: with ≤6 enemies and
  ≤3 telegraphs `[Canon]`, global freeze on every Dual Blades cut would
  stutter the whole fight and let fast forms stall boss telegraphs.
  Global slow-mo is reserved for ultimate/kill-last-enemy moments.
  *Gate F3 must A/B local vs global in a 6-enemy fight before locking.*
- **Buffer through the freeze:** inputs pressed during hitstop enter the
  200 ms buffer (§7) and fire on release. Hitstop that eats inputs is the
  #1 cause of "my dash didn't come out" `[Sourced, 07]`.
- **Cap the cumulative:** rapid multi-hit (Dual Blades, multi-target Scythe)
  must not chain freezes into a slideshow. Cap total hitstop per rolling
  500 ms window `[Proposal: ≤120 ms]`, and only the highest tier in a
  simultaneous multi-target hit applies (once, not per enemy).
- **Never on:** damage-over-time ticks, ambient hazards, or anything the
  player must react to *during* the freeze. Never longer than ~180 ms —
  past that it reads as a frame drop, not impact `[Sourced pattern, 15]`.
- **Implementation:** one time-scale manager owns all freeze/slow-mo
  requests (priority + duration, always restores, even if attacker dies
  mid-freeze — 15 §1.4). No system writes `Engine.time_scale` directly.
  Local freeze = per-actor animation/movement timescale, not engine scale.

## 6. Screenshake (trauma model)

Use Squirrel Eiserloh's trauma system `[Sourced]`, not fixed-duration shake:

- `trauma` ∈ [0,1]; events **add** trauma (table in §3; Elyra hurt
  +0.35–0.55 `[Proposal]`; boss slam nearby +0.4–0.6); trauma decays
  **linearly** (~1.2–1.8 /s `[Proposal]`); visible shake = **trauma²**
  (small hits barely move the camera, stacked hits escalate perceptibly).
- Offset sampled from **smooth noise** (Godot `FastNoiseLite`), never
  per-frame random jitter `[Sourced]`. Directional bias: kick opposite/
  along the hit direction for melee reads better than omnidirectional
  `[Sourced pattern]`.
- **3D iso caveat:** Eiserloh's rule is rotation-only shake in 3D
  (translation parallaxes wrongly) `[Sourced]`. Eclipsia's camera is ortho
  iso at fixed angle — large rotation breaks the iso read and telegraph
  geometry. Starting point `[Proposal]`: tiny rotation (≤0.6° roll,
  ≤0.4° pitch/yaw at trauma=1) + small camera-plane translation
  (≤0.12 world units), applied to a shake rig *around* the clean base
  camera, never moving the base camera itself `[Sourced]`. Gate F3 judges
  whether translation survives at gameplay zoom or rotation-only wins.
- **Ceilings:** shake must never move a telegraph edge enough to misjudge
  safe/unsafe, and never stack with hitstop into motion sickness.
  Accessibility: shake intensity slider incl. **off** `[Sourced pattern]`;
  game must remain fully readable at 0 (shake is seasoning, not signal —
  the *only* shake-carried information allowed is "something heavy happened",
  which audio/flash also carry).

## 7. Input buffer (200 ms `[Canon]`) + cancel windows

Sourced defaults elsewhere run 80–150 ms (Hollow Knight attack buffer
100 ms) `[Sourced]`; Eclipsia's locked **200 ms** is deliberately forgiving
— mobile touch latency + slower Scythe rhythms justify it, but it must be
*disciplined* or Elyra acts on stale intent:

- **One slot, newest press wins**, timestamped in real time (ages honestly
  through hitstop/slow-mo/pause) `[Sourced pattern, 07]`. A press fires on
  the first legal frame inside its window: cancel-window opening, recovery
  end, dash end, landing. Expired presses die silently — never fire late.
- **Priority when multiple intents compete** `[Proposal, lock in config]`:
  dash > skill/ultimate > form switch > basic attack > movement.
  Rationale: defence must win ties; a buffered attack must never override a
  buffered dash pressed after it (newest-wins already handles order; priority
  handles same-frame).
- **Clear the buffer on:** death, cutscene/dialogue start, pause menu,
  form-lock states. Stale buffered actions firing after a cutscene is a
  known bug class `[Sourced pattern]`.
- **Every press gets an answer within ~100 ms** `[Sourced]`: if the action
  is illegal (cooldown, no resource), quiet refusal feedback — icon pulse /
  soft click, rate-limited against mashing. Silence reads as dropped input.
- **200 ms risk to watch:** at Dual Blades speed, 200 ms spans a whole hit
  cycle — mashing can queue unintended combo branches. Mitigation is
  *branch design* (07 §2.7: branches on tap/hold/delay/dash-cancel, not on
  raw press count) + newest-wins. Gate F4 tests mash behaviour explicitly.
  If mashing still misfires, the fix is branch/cancel design, **not**
  shrinking the canon buffer without Neonyne's go.

Cancel windows `[Proposal]` — commitment with an escape hatch. Sourced
pattern: dodge may cancel the last 30–40% of recovery; startup/active stay
locked `[Sourced]`:

| From | Into basic (next combo hit) | Into dash | Into form switch | Into skill |
|---|---|---|---|---|
| Basic startup/active | ✗ | ✗ | ✗ | ✗ |
| Basic recovery, first half | ✓ (combo timing) | per form (§3) | ✗ | ✗ |
| Basic recovery, second half | ✓ | ✓ all forms | ✓ | ✓ |
| Skill recovery | ✗ | ✓ late half | ✓ late half | ✗ (no skill chaining) |
| Dash | ✓ dash-attack variant | — (charges/cooldown govern) | ✓ at dash end | ✓ at dash end |
| Ultimate | ✗ until end | ✗ | ✗ | ✗ |
| Hit reaction (Elyra) | ✗ | ✓ after mercy window opens | ✗ | ✗ |

- **Dash-attack** is a first-class move (Hades' most-repeated aggressive
  input `[Sourced]`): buffered attack consumed at dash tail, strike starts
  from dash end position, direction = dash direction or soft-aim target.
  Dash i-frames end the instant Elyra attacks out of it (Hades rule
  `[Sourced]`) — invulnerable aggression must not be free. Whether Eclipsia
  adopts that exact rule is a 07 decision; whichever way, it must be
  *consistent and taught*, not discovered by dying.
- **Enemy cancels/feints:** allowed only if the cancel point is visibly
  distinct from the real commit point (different pose/audio), else it reads
  as unfair `[Sourced]`. Boss feints are a phase-3 spice (§10), never a
  Chapter 1 basic enemy behaviour.

## 8. Dash feel

- **Instant start, no startup delay** `[Sourced, 07]`; acceleration curve is
  front-loaded (fast in, ease out) so distance is covered early — the player
  feels escaped *now*, not at dash end.
- Starting seed `[Proposal]`: duration 220–280 ms, i-frames covering the
  middle ~60% (not the tail — tail vulnerability is what makes dash timing
  a skill), cooldown/charges per 07 config. Direction: movement input if
  held, else facing/soft-aim. Generous corner/ledge correction (dash that
  clips geometry slides along it, never sticks) `[Sourced pattern]`.
- **Feedback:** shard/cloak trail + brief afterimage or streak (white-gold,
  15), whoosh audio with fast attack, tiny FOV/ortho-size punch is *not*
  available in ortho — use trail + dust ring at start point instead.
  No hitstop/shake on dash itself (it's movement, light tier).
- **Refusal + readiness:** dash on cooldown pressed → refusal feedback (§7);
  dash recharge complete → subtle audio/visual tick. Players must be able
  to *feel* dash availability without staring at HUD.
- Mercy i-frames after Elyra is hit: 0.5–1.5 s sourced range `[Sourced, 07]`,
  shown by blink/tint, movement free. Pick in 07 config; this file only
  requires it be *visible* — invisible mercy reads as enemy misses.

## 9. Telegraphs: spending the 0.45 s floor well

Floor 0.45 s `[Canon]` is a *minimum for the fastest, lightest* enemy hit,
not a default. Scale with punishment + reposition demand `[Sourced]`:

| Attack class | Telegraph `[Proposal]` | Notes |
|---|---|---|
| Light melee (small damage, dash escapes) | 0.45–0.60 s | Floor applies; pose + marker |
| Standard melee / projectile | 0.60–0.90 s | Audio cue joins |
| Heavy / AoE / unblockable | 0.90–1.40 s | Must allow walk-out, not only dash-out |
| Boss lethal / arena-wide | 1.40–2.20 s | Safe pocket must be reachable; >2.2 s needs explicit review (18) |

Budget the player's time honestly: 0.45 s must cover *notice* (cue onset →
attention) + *identify* (which attack/where) + *decide* + *input* (touch
latency on Android is real) + *dash startup*. That is why the floor only
works for light attacks with an unmistakable cue, and why cue **onset** —
the first readable change — is what the 0.45 s is measured from, not
animation start. Frame-step capture proves it (Gate F2): mark cue onset,
commit point, active frame; if hitbox activates before the pose/marker
reads, the telegraph is lying `[Sourced]`.

With **≤3 simultaneous telegraphs `[Canon]`**, also stagger their *onsets*
(≥150 ms apart `[Proposal]`) so three cues don't land as one unreadable
flash, and enforce via encounter tokens (07 §2.4) — the token system, not
enemy AI goodwill, guarantees the cap. Overlapping markers must remain
separable: edge lines stay bright where fills overlap; if two markers fully
cover the safe pocket, the encounter is wrong however legal each attack is.

## 10. Boss phases: feel across 66% / 33%

(Structure/kit in 18; this section is timing/feel only.)

- **Phase transition = grace point:** brief boss invulnerable/repositioning
  beat (1.2–2.0 s `[Proposal]`), Elyra free to heal/reposition, music/VFX
  shift carries the message. Never transition *into* an instant attack.
- **Intensify by combination, not by shrinking telegraphs.** Phase 2 adds a
  second attack chained after a known one; phase 3 adds feints (fair per
  §7), summons (still ≤6/≤3 `[Canon]`), arena pressure. Telegraph durations
  may compress *slightly* only on attacks the player has already learned,
  and **never below the 0.45 s floor** `[Canon]`. Compressing the earliest
  readable frame of a *new* attack is guesswork design `[Sourced]`.
- **Teach → test → combine** (07/18): each phase's new move appears first
  alone, generous telegraph, wide safe zone; only then in combos.
- **Stagger/break moments** are the player's juice payoff: kill-tier hitstop,
  boss collapses to a punishable pose, audio duck + sting. If Elyra's
  heaviest Scythe ender during stagger doesn't feel like the best hit in the
  game, the tier table (§5) is miscalibrated.
- Death attribution test: after a boss death, the player should be able to
  name the attack and the cue they missed `[Sourced]`. "I don't know what
  hit me" = telegraph failure, logged as a bug, not a skill issue.

## 11. VFX + audio sync: one contact moment, many layers

The hit is a ~250 ms layered event (15 §1.4). Sync rules:

| Time rel. contact | Layer |
|---|---|
| −startup→0 | Whoosh rises with swing (pitch/volume ramp); shard trail; enemy: telegraph audio already sounding from cue onset |
| t = 0 | **Contact:** damage, hitstop starts, target flash, spark burst at exact contact point, audio transient, shake trauma added |
| 0–60 ms | Directional sparks along hit vector; slash arc at full brightness |
| 40–140 ms | Ring/debris/dust; knockback begins as hitstop releases |
| 80–200 ms | Shake decays; damage number (small, peripheral — Hades reduced theirs `[Sourced]`); health-bar ghost drains |
| 150–250 ms | Audio tail, embers, decal residue; anything *peaking* after ~150 ms reads as a separate event `[Sourced pattern]` |

- **Audio anatomy:** transient (sharp crack, marks contact) + body (low-mid
  thump, weight) + tail (material ring/decay) `[Sourced]`. Transient lands
  on the exact contact frame — a few frames late reads soft `[Sourced]`.
  Body may nudge 5–15 ms after transient for weight; beyond ~50 ms layers
  separate into two hits `[Sourced]`. Keep lows mono (phone speakers)
  `[Sourced]`.
- **Variation:** 2–3 takes per repeated hit + pitch variation ±~5%
  `[Proposal]`; identical samples machine-gun during Dual Blades combos.
  Voice-limit per family; when many hits stack, scale volume ~1/√n rather
  than clipping `[Sourced pattern]`. Telegraph cues and Elyra-hurt sting
  have priority and duck music/tails — the cue the player must hear wins.
- **Telegraph audio** starts at cue onset, timbrally distinct per attack
  *category* (melee/ranged/AoE/grab) at minimum `[Sourced]`; two attacks
  sharing a wind-up sound are unreadable by ear. Positional pan for
  off-screen threats.
- **Form audio identity** (§3 table) must be distinguishable eyes-closed:
  a listener should name the form from basic-combo audio alone (Gate F6).
- **Muted-phone test:** every audio-carried cue has a visual twin (§9
  ≥2 channels). Audio is redundancy, never sole carrier `[canon/07]`.

## 12. Isometric readability of motion

Iso-specific failure modes and their fixes:

- **Ground truth:** every character has a blob/contact shadow + (in combat)
  a subtle ground ring. In iso, the feet/shadow are where position is
  judged; a floating-looking Elyra makes every dodge feel unfair. Telegraph
  markers are ground-projected exact shapes (15 §2.1) — the marker edge is
  the damage edge, verified by standing on it.
- **North/south asymmetry:** attacks toward the top of screen (away) read
  compressed; attacks toward camera occlude Elyra. Compensate: arc meshes
  and markers carry the read (not just limb pose); enemy wind-up silhouettes
  must read from the *fixed* camera angle specifically — author/check poses
  in-engine at gameplay zoom, never only in Blender front view.
- **Occlusion:** roofs/trees/walls between camera and combat fade or cut
  away; an enemy telegraphing from behind geometry must still warn via
  marker + audio (15 §2.2). Elyra never fully hidden during combat.
- **Value hierarchy in motion:** brightest = most important (15 §1.1).
  Elyra's white-gold shards + cloak silhouette must pop against Briarford
  ground, corruption purple, and night. Desaturate-and-shrink test (15)
  applies to *moving* capture, not just stills.
- **Facing:** movement/aim is continuous (soft auto-aim, 07), animation
  facing blends smoothly; attack arcs snap to aim direction at startup,
  then lock at commit. 8 guaranteed / 16 stretch direction sprite thinking applies to the HD-2D cast (2026-12-28) —
  but *pose readability* at diagonal facings must be checked, diagonals are
  where iso silhouettes collapse.
- **Camera:** follow with lookahead toward movement/aim, eased (asymptotic
  smoothing, frame-rate independent: `1 − exp(−rate·delta)` `[Sourced
  pattern]`); camera must not lag so far that telegraphs at screen edge are
  unreadable, nor lead so far Elyra leaves centre during boss AoEs.
  No camera rotation during combat, ever — telegraph geometry is learned
  against a fixed frame.

## 13. Implementation shape (Blazium/GDScript)

- **Data first:** one `AttackData` resource per move: `startup_s, active_s,
  recovery_s, cancel_dash_s, cancel_combo_s, cancel_switch_s, hitstop_tier,
  trauma_add, knockback, telegraph_s, telegraph_shape, audio_cue_id,
  vfx_id`. Animation clips are authored to match data; data is truth when
  they disagree (fix the clip). (Extends 07 Step 1.)
- **AnimationTree** state machine for locomotion/combat states, BlendSpace
  for locomotion, OneShot overlays only where upper/lower split is proven
  needed `[Sourced pattern]`. Transition crossfades short (0.05–0.12 s
  combat `[Proposal]`; the 0.15–0.25 s locomotion default `[Sourced]` is too
  soft for attack starts). Attack states never use AtEnd switch mode where a
  cancel must interrupt — cancels are code-driven from data timers, the tree
  follows.
- **Code displacement over root motion** for Elyra/enemies in combat:
  in-place clips + GDScript velocity (dash distance, knockback, combo
  step-in are tunable numbers, not baked curves) `[Sourced pattern]`.
  Root motion reserved for boss cinematics/phase transitions if ever.
  Combo step-in (small forward move per basic hit, soft-aim assisted) is
  essential feel — whiffing at point-blank because of 10 cm is infuriating;
  step-in + generous player hitboxes, smaller Elyra hurtbox (~70–85% of
  visual `[Sourced pattern]`) is the forgiveness stack.
- **Events:** contact/VFX/audio triggered from the combat state machine at
  data-defined times, *not* solely from animation method tracks (tracks
  break under blending/timescale). Animation events may add secondary
  flavour (cloth, footsteps) only.
- **Managers:** `TimeScaleManager` (hitstop/slow-mo), `TraumaCamera`
  (shake rig), `InputBuffer` (200 ms, §7), `FeedbackDirector` (maps
  hit tier × outcome → hitstop/shake/flash/VFX/audio from one table, 07
  Step 7). One table, tuned in one place — no per-enemy juice constants
  scattered in scripts.
- **Determinism for tests:** combat timers run on physics delta with
  timescale applied explicitly; automated arena tests can step fixed dt
  and assert telegraph duration, cancel legality, buffer expiry.

## 14. Tuning workflow (how feel gets proven, not argued)

1. **Metrics arena first** (07 Step 2): floor rings at dash distance, form
   reaches, telegraph radii; one enemy, one attack, grey. Tune Elyra's kit
   against a dummy that flashes/hitstops correctly before any real enemy.
2. **Juice toggles:** debug switches per layer (hitstop/shake/flash/sparks/
   audio/numbers). Toggle each off in turn; if removing a layer changes
   nothing anyone can feel, cut or fix that layer `[Sourced pattern]`.
   All-off must still be *playable and fair* (§1) — juice adds feel, never
   carries fairness.
3. **Frame-step capture:** record 60 fps (real Blazium renderer, internal;
   sent to Neonyne only on ask per master ruling), step through contact
   frames, verify cue onset → commit → active timings against data.
4. **Log, don't vibe:** per player-hit: attack id, telegraph visible
   duration, channels active, Elyra state (dashing? recovery-locked?),
   buffer contents. Per session: dash success rate, form usage share,
   death attribution. Tune in order: telegraph clarity → cancel/buffer →
   hitstop/shake tiers → VFX density (cheapest/most honest first, 07).
5. **Device proof:** POCO X6 Pro (current test phone, not min spec) —
   touch latency, 30/60/120 fps feel, muted + bright-sunlight readability,
   thermal after 10 min of 6-enemy fights. Editor feel is not phone feel.
6. **Blind A/B:** two builds differing in one tier value; tester picks
   without knowing which. Feel arguments end with data or stay `[Proposal]`.

## 15. Checklists

### Per Elyra move
- [ ] Press answered visually next frame; contact timing matches data
- [ ] Shards countable at freeze-frame; assembly reads as anticipation
- [ ] Startup/active/recovery/cancels in `AttackData`, clip matches data
- [ ] Hitstop tier + trauma + audio family assigned from FeedbackDirector
- [ ] Buffered next input (attack/dash/switch) fires correctly through hitstop
- [ ] Whiff vs hit feel different (whoosh only vs full stack)
- [ ] Reads at gameplay zoom, diagonal facing, muted, desaturated

### Per enemy/boss attack
- [ ] Telegraph ≥0.45 s from cue onset `[Canon]`, scaled to punishment (§9)
- [ ] ≥2 channels, never colour alone; silhouette pose is primary
- [ ] Marker edge = damage edge (stood-on-it test); commit point visible
- [ ] Audio cue distinct per category, starts at cue onset
- [ ] Token-gated: cannot exceed ≤3 telegraphs / ≤6 alive `[Canon]`
- [ ] Safe pocket exists and is reachable by the intended verb (walk/dash)
- [ ] Death attribution: tester can name attack + missed cue

### Feel pass (whole kit)
- [ ] Juice toggles tested layer by layer; all-off still fair
- [ ] Cumulative hitstop cap holds in 6-enemy Dual Blades mash
- [ ] Shake at max trauma doesn't misplace telegraph edges; shake=0 playable
- [ ] 200 ms buffer: mash test, stale-input test, cutscene-clear test
- [ ] Form identity by rhythm + audio alone (eyes-closed test)
- [ ] 30/60/120 fps + device + muted + sunlight passes

## 16. Gates (PASS / FAIL / NOT RUN — makers never self-QC proof claims)

| Gate | Criterion |
|---|---|
| **F1 Frame-data truth** | Every shipped move has `AttackData`; frame-step capture matches data ±1 frame at 60 fps |
| **F2 Telegraph fairness** | All enemy attacks ≥0.45 s cue→active, ≥2 channels, marker=hitbox, tokens enforce ≤6/≤3 under stress spawn |
| **F3 Juice tiers** | Local-vs-global hitstop A/B decided with evidence; tiers distinguishable blind; cumulative cap + shake ceilings hold in 6-enemy fight |
| **F4 Buffer/cancels** | 200 ms buffer + cancel matrix (§7) pass scripted tests incl. mash, hitstop, cutscene-clear; dash priority verified |
| **F5 Frame-rate independence** | Same move timings (±5%) and acceptable feel at 30/60/120 fps on device |
| **F6 Identity/readability** | Forms distinguishable by rhythm/audio; iso tests pass (occlusion, diagonals, desaturate-shrink, muted) |
| **F7 Boss phase feel** | Transitions are grace points; intensification by combination; no telegraph below floor; death attribution ≥ tester can name cause |

A move/enemy/boss is not "done" on animation existing — it is done when its
gate rows pass with capture/log evidence. Until then: candidate, honestly
labelled. (Art final-status rules are governed by master ruling 5; these
gates govern *combat proof*, which makers still never self-QC.)

## 17. Pitfalls (each has shipped in a real game; don't repeat)

- Heavy = slow startup (feels broken) instead of slow recovery (feels heavy).
- Global hitstop on fast forms → slideshow + stalled telegraphs.
- Buffer without priority/clearing → stale actions, dash overridden by attack.
- Shake carrying information; shake moving telegraph edges; no off switch.
- Arc/marker prettier than hitbox; tracking into active frames; feint cancel
  indistinguishable from commit.
- Juice arms race: every hit max tier → fatigue, hidden telegraphs, numbers
  covering hazards.
- Authoring/checking poses in Blender front view; shipping iso-unreadable
  silhouettes. Checking feel only in editor at 120 fps with a mouse.
- Animation method tracks as the only contact trigger (breaks under blend/
  timescale); root motion making dash/knockback untunable.
- Identical hit samples at Dual Blades rate; telegraph cues sharing a sound;
  audio as sole channel on a phone that is probably muted.

## 18. Sources

- Vlambeer, Jan Willem Nijman — *The Art of Screenshake* (2013): layered
  feedback, hitstop/sleep, shake, permanence. Summary:
  https://github.com/ivala2081/vibe-game/blob/HEAD/taste/vlambeer-juice.md
- Squirrel Eiserloh — *Math for Game Programmers: Juicing Your Cameras With
  Math* (GDC 2016): trauma, trauma², noise, 3D rotation shake.
  https://archive.org/stream/GDC2016Eiserloh/GDC2016-Eiserloh_djvu.txt ·
  https://nick-vas.github.io/hyperdot/docs/gdc/juicing-your-cameras.html
- Hades feel/input analysis (buffering patches, dash i-frame rule, dash-strike,
  directional hit FX, readability patches):
  https://teemo.dev/game-design/hades/systems/game-feel-and-juice/ ·
  https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- Damage-feedback comparison Hollow Knight / Dead Cells / Hades (hitstop
  frame ranges, tiering, fatigue):
  https://www.rozgames.com/article/damage-feedback-visual-language-hits-kills
- Anticipation/timing/power-chain/hitstop craft:
  https://pixeli.pebbly.space/knowledge/rules/44-attacks-and-impacts ·
  https://spritestudio.app/docs/workflows/anticipation-and-follow-through ·
  https://www.sprite-ai.art/guides/animation-principles
- Input buffer / cancel windows / forgiveness numbers:
  https://gamedesignerx.com/blog/coyote-time-and-the-input-buffer-writing-a-control-spec-instead-of-guessing ·
  https://gamineai.com/blog/input-buffering-and-coyote-time-in-2d-a-godot-4-and-unity-friendly-timing-primer ·
  https://mcpi.app/servers/vibedgames/skill?uri=skill://game-feel/SKILL.md
- Telegraph design (channels, wind-up scaling, silhouette-first, audio cue
  timing, death attribution):
  https://appscale.blog/en/blog/telegraphing-attacks-traps-hazards-game-design-2026
- Impact audio (transient/body/tail, contact-frame sync, layer offsets, mono):
  https://bgm.cotorano.com/blog/impactful-hit-sound-effects/ ·
  https://musicpromptai.com/articles/layering-impact-sounds/
- Godot AnimationTree / root-motion patterns:
  https://playermotion.games/playbook/godot-animationtree ·
  https://github.com/jacobelder/jakes-skills/blob/HEAD/game-development/references/animation-trees.md
- Internal: `07-combat-design.md`, `15-vfx.md`, `18-boss-design.md`,
  master directive + canon (locks). Where web sources disagree with canon
  (e.g. buffer length, telegraph floor), canon governs and is marked.
