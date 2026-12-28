# 18 — Boss Design Workflow (Phases, Telegraphs, Arena, Tuning)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project:** Eclipsia — 3D isometric action RPG, Godot/Blazium, Android mobile-only (no desktop).
> **Companion:** [07-combat-design.md](07-combat-design.md) owns general combat
> (dash, tokens, forms, encounter rules). This file owns the boss layer on top.
> **Status of numbers:** **(L)** locked Eclipsia rule from the brief,
> **(S)** sourced starting point from a cited reference, **(P)** Eclipsia
> proposal written for this workflow, **(T)** to-tune placeholder that playtest
> data must replace. Never quote (S)/(P)/(T) numbers as canon or proven fact.
> Canon/story truth and the master directive win on any conflict.

Locked inputs this file is built around (L):

- Boss phases change at **66% and 33% HP**.
- Every damaging telegraph is at least **0.45 s** from first readable tell to
  the moment it can hurt — in every phase, at every difficulty.
- Elyra fights with flying crystal shards that assemble into three forms —
  **Dual Blades, Sword, Scythe** — each with 3 skills + 1 ultimate.
- Chapter 1's boss is the **corrupted battlefield remnant**; its exact
  appearance, attacks and mechanics are **unresolved in canon**, so the worked
  example in §13 is a proposal (P), not a lock.
- Encounter caps from workflow 07 still apply inside a boss arena: **≤6 enemies
  alive, ≤3 simultaneous telegraphs**, enforced by attack tokens.

---

## 1. Boss pillars

Write these on the one-page boss brief before any numbers exist. A boss that
breaks a pillar is redesigned, not rebalanced.

1. **A boss is an exam, not a wall.** It tests verbs the chapter already
   taught — dash timing, form switching, reading ground shapes, punishing
   recovery. It must never be the first place a required verb appears.
   Reference guides converge on this: list what the player should already own
   and where they learned it; if an attack demands something absent from that
   ledger, teach it earlier or cut the attack (S).
2. **Readable before it is hard.** Difficulty comes from combinations,
   spacing and tempo — never from hiding information. A player who dies
   should be able to say what they will do differently next attempt.
3. **Every attack is a question with a known answer.** Dash through, dash
   away, walk out, interrupt, switch form and punish — each move in the pool
   names its intended answers on the brief. An attack with no answer the
   player owns yet does not ship.
4. **Phases change the fight, not just the numbers.** 66% and 33% each add
   exactly one new idea and recombine old ones. A phase that is only "+20%
   speed, +20% damage" is a stat bump wearing a phase costume.
5. **The arena is half the boss.** Shape, hazards, sightlines and the seal
   that closes the fight in are designed with the moveset, not decorated
   afterwards (S).
6. **Spectacle serves the read.** Music, VFX, camera and animation sell scale
   and story, but the silhouette tell and the ground shape stay legible at
   gameplay zoom on a phone screen, in the worst lighting the arena has.
7. **Retry is cheap, learning is the cost.** Death returns Elyra to the last
   sanctuary (canon); the walk back and any intro must be short and skippable,
   so attempts teach instead of taxing (S).

## 2. The exam ledger (do this first)

Before designing attacks, fill in the ledger for the chapter the boss closes:

| Verb / read | Where taught | Where practised | Boss use |
|---|---|---|---|
| Dash through a line/cone | first telegraphed enemy | mixed encounters | phase 1 core answer |
| Walk out of a ground circle | hazard / AoE enemy | arena-style fights | punish positioning |
| Form switch mid-combo | form unlock beat | elite fights | punish windows, barrier |
| Skill / ultimate timing | skill unlock | mini-boss | stagger & phase burst |
| Reading two telegraphs at once | token-capped packs | pre-boss gauntlet | phase 2–3 layering |

Rules:

- Every boss attack maps to a ledger row. No row → no attack.
- The boss may **combine** ledger rows in later phases; it may not introduce
  a new row. The single exception is the one new mechanic per phase
  transition (§5), and even that must be a recombination or a clearly
  signalled variation, taught safely on first use.
- Optional/hidden bosses may examine deeper rows (specific form/skill
  strategies) because the player chose them; main-story bosses examine only
  what the main path guaranteed.

## 3. Moveset design

### 3.1 Pool size and roles

A boss needs a small pool used with intent, not a long list used at random.
Proposal for a main boss (P): **5–7 attacks total across all phases**, built
from these roles:

| Role | Job in the fight | Typical shape |
|---|---|---|
| Pressure poke | Keeps Elyra honest at mid-range; cheap, frequent | Short line / narrow cone |
| Space claim | Takes floor away, forces repositioning | Circle / ring / lingering zone |
| Chase / gap-closer | Punishes camping at range | Dash-lunge with line telegraph |
| Heavy punish-bait | Big damage, long recovery — the reward window | Wide arc / slam circle |
| Signature | The move players remember and describe afterwards | Unique shape + sound |
| Phase mechanic | The one new idea at 66% / 33% (§5) | Barrier, summons, hazard layer |

Phase 1 uses about three of these (S: teach the vocabulary with ~3 attacks,
generous tells, long recoveries). Later phases add, never replace wholesale —
the player keeps their hard-won reads and the fight escalates by addition (S).

### 3.2 Attack anatomy

Every attack is three segments — **wind-up → active → recovery** (S). The
wind-up is the promise the player reads; the recovery is the reward for
reading it. For each attack, the brief records:

```text
id, role, phase(s) available, range band (close/mid/far),
windup_s (>= 0.45 L), active_s, recovery_s, cooldown_s,
telegraph shape + exact size, damage tier, knockback,
pose tell, ground marker, audio cue, intended answers (dash/walk/interrupt),
punish window granted, interruptible? stagger cost, token cost
```

Design rules:

- **Silhouettes must differ early.** If two attacks share the same opening
  pose, the player is guessing, not reading (S). Check the first ~0.25 s of
  each wind-up side by side; they must already be distinguishable.
- **Punishment scales the warning.** The harder a hit lands, the longer and
  clearer its tell (S). Nothing one-shots Elyra from full health, and the
  biggest hit in the fight has the most generous wind-up in the fight.
- **Recovery is a contract.** After a whiffed heavy attack the boss is
  punishable for a real window (S: roughly 0.5–1.0 s for ordinary enemies;
  boss heavies at the top of or above that range, P/T). If dodging well earns
  nothing, players stop dodging well and start trading.
- **Hitboxes exist only while active.** No damage before the active segment,
  none after it, and the ground marker matches the damage area exactly (S).
  Frame-step a capture to prove marker, pose, sound and hitbox agree.
- **Feints are late-game spice.** A delayed swing or fake-out is fun once the
  base attack is learned; before that it destroys trust in every tell (S).
  No feints in a Chapter 1 boss (P).

### 3.3 Selection AI

The boss brain is a weighted picker over the current phase's pool, constrained
so the fight feels authored rather than random (S pattern):

- **Range bands:** each attack declares the distance band it is valid in;
  outside it, the boss repositions or picks a chase/space move instead of
  whiffing at air.
- **No-repeat + cooldowns:** never the same attack twice in a row; signature
  and phase-mechanic moves carry long personal cooldowns.
- **Token cost:** boss attacks can cost 2 of the 3 telegraph tokens (workflow
  07), so a boss heavy plus summoned adds can never stack three unreadable
  threats at once (L caps).
- **Anti-camp / anti-hug valves:** if Elyra stays far, gap-closers gain
  weight; if she hugs the boss's back, a turning space-claim gains weight.
  Weight shifts are gradual and invisible — the boss adapts, it does not
  rubber-band damage.
- **Deterministic fairness:** randomness chooses *which* question is asked,
  never *whether* the question was readable. Telegraph timing and shapes are
  identical every attempt; that consistency is what makes learning possible
  (S, Hades reference: patterns must stay consistent to stay fair).

## 4. Crystal forms vs the boss

The boss is where the three forms prove they are three playstyles, not three
skins. Design each phase so every form has a job, and no form is mandatory.

| Form | Boss job (P) | Risk it carries |
|---|---|---|
| Dual Blades | Fast punish in short recoveries; builds stagger quickly | Must stay close; greedy strings eat the next wind-up |
| Sword | Balanced punish + skill answers to space-claims | Medium commitment on skill animations |
| Scythe | Wide arcs clear adds / hit through barrier gaps; reach vs large boss | Slowest recovery; whiffing is expensive |

Rules:

- **No hard form lock on a main boss.** A phase may *favour* a form (barrier
  that Scythe arcs chew faster, adds that Dual Blades delete), but every form
  must be able to finish the fight. Hard locks belong, if anywhere, to
  optional bosses with environmental warnings beforehand.
- **Form switching is a punish verb.** At least one recovery window per phase
  should be long enough to switch form *and* land a skill — that is the
  moment the exam rewards the chapter's core lesson.
- **Ultimates are phase tools.** The ultimate enhances the form and damages
  Elyra herself (canon; amount/lethality is combat-lead tuning). Boss design
  must therefore offer *safe* ultimate windows (long recoveries, stagger,
  transition respites) and telegraph the self-damage cost in UI before
  activation. Never design a phase that *requires* an ultimate to pass a DPS
  check — that turns a choice into a tax.
- **Stagger / break pressure:** sustained aggression fills a visible stagger
  or break meter; filling it opens a long punish window (reference:
  Alabaster Dawn's break pressure, where the stagger window matters more
  than raw damage, S). This rewards staying in, balances hit-and-run
  camping, and gives Dual Blades an identity. The meter, its decay, and
  what fills it must be readable on the boss HP bar.

## 5. Phases at 66% / 33%

### 5.1 Three jobs

| Phase | HP band (L) | Job | Design rule |
|---|---|---|---|
| 1 — Read | 100–66% | Teach the boss's vocabulary | ~3 attacks, longest tells, longest recoveries, no adds or trivial adds |
| 2 — Combine | 66–33% | Pressure with combinations | Same attacks + **one** new mechanic; chained sequences, shorter gaps |
| 3 — Exam | 33–0% | Final test at tempo | **Nothing new**; tighter spacing, layered known threats, one signature emphasis |

The phase-3 rule is the hard one (S): a move first seen at 20% boss HP, when
the player is low and the attempt is long, reads as a cheat even if it is
technically fair. Everything in phase 3 was taught in phases 1–2; only the
tempo and combinations rise. Telegraphs may shorten toward the floor but
**never below 0.45 s (L)** — shorten gaps and recoveries before touching
wind-ups, and clamp any multiplier with a `max(windup × factor, 0.45)` guard
so tuning can never silently break the floor.

### 5.2 Transitions are grace points

Crossing 66% or 33% triggers a transition beat in the gameplay space — no
fade-to-black (workflow 07). The transition must:

- **Be unmissable:** signature pose/roar, colour or corruption shift, arena
  change, a music layer entering (§9). Testers should name the phase change
  unprompted.
- **Clear live threats:** leftover projectiles, zones and hitboxes from the
  old phase are removed or made harmless. Dying to a leftover during the
  transition cutscene is the classic unfair death (S).
- **Give a breath:** a short respite (P: ~1.0–1.5 s, T) where the boss
  repositions and Elyra can heal, switch form or re-grip. Input pressed
  during the beat is buffered, not eaten.
- **Teach the new mechanic safely:** the first use of the phase-2 mechanic is
  isolated and generously telegraphed, exactly like a phase-1 teach, before
  it starts combining.
- **Show invulnerability honestly:** if the boss cannot be hurt during the
  beat, that state is visibly distinct (barrier shell, desaturated material,
  "immune" hit feedback) — never silent damage-eating.

### 5.3 Communicating structure

- Segmented HP bar with visible breaks at 66% and 33% (L thresholds), so the
  player can plan ultimates and healing around known turning points.
- Phase identity in the bar (icon/colour shift) plus the in-world signature;
  colour is never the only channel (§7).
- Debug tooling: start-at-phase command, invulnerable-Elyra toggle, and
  attack-forcing buttons, so each phase is playtested alone before the whole
  fight is judged (S).

## 6. Arena design (isometric specifics)

- **Seal the fight visibly.** When the boss triggers, exits close with a
  diegetic barrier (crystal/corruption wall, portcullis, collapsed rubble) so
  the player understands the contract: this space, this boss, no leaving.
  The seal must read as a wall, not decoration, and must never trap Elyra in
  a telegraph with no escape lane.
- **Size from the moveset.** Derive arena radius from the largest telegraph
  plus a dash distance plus margin (P): every space-claim must leave at
  least one reachable safe pocket from any starting position. Prove it with
  the escape test in §7, not by eye.
- **Iso sightlines:** no tall prop, pillar or wall segment may occlude Elyra,
  the boss, or a ground marker at gameplay camera angle. Foreground
  occluders fade or are banned inside the arena; the camera never loses the
  boss during its own attack (S fairness rail).
- **Floor is a canvas.** Ground markers need a floor that contrasts with the
  danger colour and with Elyra's crystal effects, in day, night and
  corruption tint. Busy floor detail under a telegraph is a readability bug.
- **Hazards are a phase layer, added one at a time** (S): lingering zones,
  edge danger, destructible cover, sanctuary-crystal props. Each hazard gets
  its own telegraph language and obeys the token cap.
- **Adds obey the caps.** Summons are a pressure valve, not a second boss:
  total alive ≤6 and simultaneous telegraphs ≤3 including the boss (L).
  Adds enter through visible ingress points, never on top of Elyra.
- **Retry geometry:** sanctuary → arena path is short, enemy-light, and the
  intro beat is skippable after first viewing. Death-to-control target
  under ~10 s of non-gameplay (S rail, P for Eclipsia).

## 7. Telegraphs and the 0.45 s floor

### 7.1 Budget the player's time, not just the animation

A telegraph is only as long as the time between the *identifying* cue — the
moment the player can tell which attack this is — and the last moment a
defensive input can still protect them. First motion that could be three
different attacks buys no decision time (S). So:

```text
usable tell = windup - time-to-identify
must cover  = notice + decide + input latency + dash startup
```

The 0.45 s floor (L) is the minimum wind-up for the *lightest* boss attack.
Scale up with punishment (S ranges, clipped by L):

| Attack tier | Wind-up (S/P) | Example |
|---|---|---|
| Light poke | 0.45–0.60 s | narrow cone swipe |
| Standard | 0.60–0.90 s | lunge, space-claim circle |
| Heavy / high damage | 0.90–1.40 s | slam, wide arc |
| Signature / arena-wide | 1.20–2.00 s | barrier burst, ring wave |

Past ~2 s players stop reacting and start counting, and the fight goes flat
(S) — anything longer needs an explicit design reason (charging a barrier
the player can interrupt, for example). Mobile touch input and smaller
screens argue for the generous end of every band (P); validate on device at
gameplay zoom, not on a desktop monitor.

### 7.2 Channels

Stack at least two channels per attack; never colour alone (S: Xbox
Accessibility Guideline 103 — important cues in more than one sensory
channel, colour never carries information by itself):

1. **Pose/silhouette** — the boss's body announces the attack family.
2. **Ground marker** — exact damage shape, filling as impact nears.
3. **Audio cue** — distinct onset per attack family; survives clutter and
   covers anything near the screen edge.
4. **VFX/environment** — corruption gathering, dust, light shift.
5. **UI/haptic** — edge indicator for off-screen threats, optional rumble.

One colour per meaning, one shape per threat type, one sound family per boss
(workflow 07). Elyra's crystal effects stay in their white/gold family and
never borrow the danger colour. Test every telegraph in greyscale, at night
lighting, and with sound off — each single-channel loss must still leave a
readable fight.

### 7.3 Fairness rails (all must pass)

- No attack can kill Elyra from full health; no unavoidable damage exists —
  every attack has at least one answer she already owns (S).
- No two attacks share an indistinguishable opening pose (S).
- No off-screen or occluded attack without an on-screen indicator + audio.
- Escape test: from the worst legal position, reacting at the identifying
  cue, Elyra can always dash/walk to safety; sometimes she can also punish.
  If escape needs pre-positioning, the wind-up or radius is wrong.
- Phase transitions clear threats and buffer input (§5.2).
- Heal windows exist: at least one recovery per phase is long enough to use
  a healing item / sanctuary mechanic safely (S).
- The same attack is the same speed and shape on attempt 1 and attempt 20.

## 8. Learning curve — across the chapter and across attempts

**Across the chapter:** the boss's vocabulary is pre-taught by ordinary
enemies. Each boss attack family has a weaker ancestor earlier in the chapter
(same shape language, slower, alone), then combinations in packs, then a
mini-boss or elite that pairs two families. By the boss door, the player has
seen every *shape*; only this boss's combinations are new.

**Across attempts:** the intended curve is recognition → survival → punish →
mastery. Design for it explicitly:

- Attempt 1 should usually reach phase 2 or die learning one clear lesson —
  a first-attempt death in the first 15 s to an unreadable move is a design
  failure, not difficulty (P).
- Deaths should move later across attempts and change cause. Same attack,
  same spot, five attempts running = telegraph or tuning problem; check the
  death heatmap before blaming the player (S).
- Optional mercy, labelled as proposal (P/T): after repeated deaths at the
  same phase, offer — never force — a small assist (extra healing charge,
  slightly longer telegraphs, reduced boss damage). Difficulty/assist
  options scale numbers; they never delete telegraphs (workflow 07; Game
  Accessibility Guidelines recommend difficulty choice and fine-tuning
  variables, S). Any assist must be visible and player-chosen, not hidden
  rubber-banding that makes wins feel stolen.

## 9. Health and damage tuning (proposals)

All numbers in this section are **(P) proposals / (T) to-tune** unless marked
(L)/(S). Derive, don't guess (S): start from target fight length and Elyra's
*realistic* damage output while dodging, not her training-dummy DPS.

### 9.1 Boss HP from fight length

```text
boss HP = realistic DPS x contact time
contact time = target fight length x uptime fraction (P: 0.55-0.70)
```

Worked example (P/T, replace with measured values): if Elyra's realistic
output at Chapter 1 level/crystal progression output is ~40 DPS (no gear, canon) and the target first-clear fight is
~150 s with 0.6 uptime, boss HP ≈ 40 × 90 = **3,600 HP**, split by the locked
thresholds into roughly 1,224 / 1,188 / 1,188 per phase. Phase lengths stay
near-even; a much shorter phase 3 reads as a sprint and is acceptable only if
deliberate (S). Re-derive whenever form damage changes — HP is a *duration*
decision wearing a number.

Targets to validate in playtest (P): first clear 2–4 minutes for a Chapter 1
main boss; expert repeat clear under ~90 s; no phase longer than ~90 s on a
first clear. If the fight runs long, cut HP before cutting telegraphs.

### 9.2 Boss damage as a fraction of Elyra

Express boss damage in "hits to kill Elyra from full", not raw numbers, so it
survives level scaling (P/T):

| Tier | Damage (P) | Hits to kill |
|---|---|---|
| Light poke | 8–12% of Elyra max HP | ~9–12 |
| Standard | 15–20% | ~5–7 |
| Heavy | 25–35% | ~3–4 |
| Signature | 35–45%, longest tell | ~2–3, never 1 |

Chapter 1 sits at the gentle end of every band (P): it is the first exam, and
its job is to teach boss literacy for the whole game. Later chapters may
tighten toward the harsh end. Mercy i-frames after a hit (workflow 07)
prevent one mistake becoming a stun-lock death spiral.

### 9.3 Stagger, barrier and scaling

- **Stagger threshold (P/T):** fillable in roughly 20–35 s of sustained
  aggression, decaying when Elyra plays passive; reward is a 3–5 s punish
  window. Tune so a passive player still wins slowly and an aggressive
  player wins fast — both are valid answers.
- **Barrier HP (P/T):** if a phase mechanic raises a barrier (§13), its HP is
  a *time* budget too: ~6–10 s of focused damage to break, with the boss's
  charge attack interruptible by breaking it. Barrier damage must show
  cracks/feedback per hit — silent immunity reads as a bug.
- **Scaling:** main bosses scale with chapter/level band so story progress
  is never hard-walled by stats; optional bosses scale too, with danger from
  mechanics and level offset plus environmental warnings (canon). Never use
  HP inflation as the difficulty knob — composition and tempo first,
  numbers last (workflow 07 tuning order).

## 10. Presentation: intro, music, VFX, defeat

- **Intro:** short, in-world, skippable after first view. It establishes
  silhouette, scale, name/title card and the story stake — then hands over
  control with Elyra in a safe position and the boss's first attack being a
  phase-1 teach, not an ambush.
- **Music:** layered adaptive score (P): exploration layer → boss layer on
  seal → added percussion/choir or tempo layer at 66% → stripped, desperate
  layer at 33% → resolution on defeat. Layer changes land on musical bar
  boundaries, and the transition signature sound cuts through the mix.
  Separate volume controls for music / effects / cues (S accessibility).
- **VFX budget:** corruption and crystal effects must not cover ground
  markers or the boss's tell pose. Danger information renders on top;
  spectacle renders underneath. Cap simultaneous particles for mobile
  thermals (workflow 08) and prove frame rate on device during the busiest
  phase-3 moment, not in an empty arena.
- **Hit feedback:** distinct signatures for hit / stagger / barrier-crack /
  immune / phase-break, so the player always knows what their damage did.
  Maximal feedback (slow-mo, big shake) is reserved for phase breaks,
  stagger and the killing blow (workflow 07).
- **Defeat beat:** the boss's death changes state — barrier/seal drops,
  exit opens, story/memory beat, reward (crystal skill, ability, material).
  Victory must visibly alter the world, not just empty a bar (S).

## 11. Implementation shape (Godot/Blazium)

Data-driven, one source of truth per attack (workflow 07 §3):

```text
BossData:    hp, phases[3] at thresholds [1.0, 0.66, 0.33] (L),
             attack_pool per phase, transition_beat, arena_layers,
             stagger_threshold, music_layers, intro/defeat beats
AttackData:  as workflow 07 (windup/active/recovery, shape, damage tier,
             pose, marker, audio, token_cost, cooldown, range band)
```

- Boss brain = explicit state machine (idle/reposition → wind-up → active →
  recovery → stagger → transition → defeated); animation state machine
  (AnimationTree) is driven by it, never the reverse. Timers and animation
  events read the same AttackData the marker uses, so tell, sound and hitbox
  cannot drift apart.
- Movement uses NavigationAgent3D on a baked arena navmesh for repositioning;
  attacks themselves are authored motion (root motion or scripted dashes)
  with collision sliding, never navmesh steering mid-swing.
- Every tuning value is exported/config, editable without code changes, and
  logged with playtest telemetry (§12). Telegraph floor clamp
  `max(windup, 0.45)` is enforced in code, not by designer discipline.
- Automated checks: a headless test asserts every attack's wind-up ≥ 0.45 s,
  marker shape == hitbox shape, phase thresholds == 0.66/0.33, and token
  caps hold with max adds. A scripted dodge-bot that reacts at the
  identifying cue must survive every attack — if the bot dies, humans die
  unfairly (S pattern).

## 12. Playtest metrics

Log per attempt, per phase (P; metric types S): attempts to first clear,
time per phase, deaths by attack id, death positions (heatmap), damage taken
by tier, form/skill/ultimate usage share, stagger procs, healing used,
telegraph-visible time before each hit taken, and a 1–5 post-fight fairness
rating plus "what killed you / what will you change?" in the player's words.

Healthy signals (P/T targets for a Chapter 1 main boss — replace with real
data, never present as proven):

| Metric | Healthy sign (P) | Red flag |
|---|---|---|
| Attempts to first clear (median) | 2–5 | >10, or 1 for everyone (too easy / no exam) |
| First attempt reaches | phase 2, or a clear single lesson | death <15 s to an unread move |
| Deaths by attack | spread across pool, moving later | one attack >40% of deaths after attempt 3 |
| Hits taken with <0.45 s visible tell | zero — impossible by construction | any occurrence = bug, stop and fix |
| Fairness rating | ≥4/5 median | "random", "couldn't see it", "unavoidable" in words |
| Form usage | all three forms appear across testers | one form >80% (others have no job) |
| Fight length, first clear | 2–4 min | >5 min (HP sponge) or <60 s (no phases felt) |
| Retry friction | death → control <10 s non-gameplay | unskippable intro, long runback |

Method: fresh players each iteration (not the designer), think-aloud,
recorded captures frame-stepped for any "unfair" death, heatmap reviewed
before numbers change. Tune in order: telegraph clarity → recovery/punish →
composition/tempo → damage/HP last.

## 13. Worked proposal: Chapter 1 boss — corrupted battlefield remnant

**Status: proposal (P). Canon locks only that this boss exists, is a
corrupted battlefield remnant, and its mechanics are unresolved.** Nothing
here becomes canon without the normal approval gates.

Fantasy: a war-machine / banner-knight remnant of the old battlefield, held
together by corruption — it fights like the war it died in: charges, banner
plants that claim ground, and a crystal-corruption barrier it hides behind
while it gathers itself. It examines dash-through, ground-shape reading,
form-switch punishing, and (at 66%) breaking a barrier under time pressure —
all ledger verbs from Chapter 1.

| Phase | Pool (P) | New idea |
|---|---|---|
| 1 (100–66%) | Lance charge (line, dash-through), banner slam (circle, walk out), sweeping arc (cone, dash away) | — teaches vocabulary |
| 2 (66–33%) | Phase-1 pool + **barrier**: boss plants banner, raises corruption barrier, charges a ring-wave behind it; break barrier to interrupt, or survive the wave in the safe pocket | Barrier + interrupt choice |
| 3 (33–0%) | Same pool, chained charge→arc, banner zones linger, tempo up, tells clamp at floor | Nothing new — exam |

Barrier rules (P): barrier HP ≈ 6–10 s of focused damage (§9.3); cracks show
progress; Scythe arcs and Sword skills chew it fastest but every form can
break it; if the charge completes, the ring-wave is a signature-tier
telegraph (≥1.2 s) with a marked safe pocket — failing the interrupt is a
lesson, not a wipe. Arena: a battlefield clearing / shrine terrace sealed by
corruption walls when the remnant wakes; broken banners and rubble at the
edges only, floor kept readable. Defeat drops the seal and opens the road
onward — the boss is the chapter's progression barrier in story terms too,
so the reward beat (memory/ability reveal) lands here.

## 14. Anti-patterns

- **HP sponge with stat-bump phases** — longer is not harder, it is slower.
- **New move in phase 3** — the cheat-feeling death (§5.1).
- **Same opening pose, different attacks** — guessing, not reading.
- **Telegraph shorter than the floor via multipliers** — clamp in code (L).
- **Adds that break token/alive caps** — unreadable threat stacking.
- **Silent immunity / unbreakable-feeling barrier** — always show feedback.
- **Mandatory form or ultimate DPS check on a main boss** — choice tax.
- **Occluding props / busy floor / VFX over markers** — iso readability bugs.
- **Long runback + unskippable intro** — retry tax kills learning.
- **Hidden rubber-banding** — assists are offered and visible, or absent.

## 15. QC checklist

Independent QC (maker never self-QCs); record PASS / FAIL / NOT RUN / BLOCKED.

- [ ] Exam ledger complete; every attack maps to a taught verb
- [ ] Pillars (§1) reviewed against the brief; no pillar broken
- [ ] Pool 5–7 attacks with roles; phase 1 ≈ 3 teaches (P/S)
- [ ] Every wind-up ≥ 0.45 s (L), scaled by tier, clamp enforced in code
- [ ] Opening poses distinguishable within ~0.25 s, side-by-side checked
- [ ] ≥2 telegraph channels per attack; greyscale / muted / night tests pass
- [ ] Marker == hitbox exactly; hitbox live only while active; frame-stepped
- [ ] Escape test passes from worst legal position for every attack
- [ ] Phases at 66% / 33% (L); one new mechanic at 66%, nothing new at 33%
- [ ] Transitions clear threats, buffer input, give respite, read unprompted
- [ ] Segmented HP bar at 66/33; start-at-phase debug works
- [ ] Arena seal readable; no occlusion of Elyra/boss/markers; safe pocket
      reachable from anywhere; adds inside ≤6 alive / ≤3 telegraphs (L)
- [ ] All three forms viable; no mandatory form/ultimate; stagger readable
- [ ] HP derived from fight-length math; damage in hits-to-kill bands (P/T)
- [ ] Music layers at seal/66/33/defeat; intro skippable; retry <10 s (P)
- [ ] Device proof: frame rate + readability at gameplay zoom on phone
- [ ] Playtest metrics logged (§12); death heatmap reviewed; fairness ≥4/5
- [ ] Automated checks green: floor, shapes, thresholds, token caps, dodge-bot

## Sources

Reference and authoritative sources consulted (own wording throughout;
numbers labelled (S) are starting points from these, not guarantees):

- GameDesignerX — Boss Fights That Teach: Phases, Tells and the Numbers
  Behind the Encounter (exam framing, three phase jobs, tell grammar,
  HP-from-duration budgeting, fairness rails):
  https://gamedesignerx.com/blog/boss-fights-that-teach-phases-tells-and-the-numbers-behind-the-encounter
- Hayao Design Codex — Boss Design, the set-piece fight (read/pressure/
  desperation arc, transition grace, dodge-bot proof):
  https://hayao.dev/docs/codex/system-boss-design
- AppScale — Telegraphing Attacks, Traps and Hazards in Games (wind-up as
  design element, five channels, marker == damage):
  https://appscale.blog/en/blog/telegraphing-attacks-traps-hazards-game-design-2026
- Microsoft — Xbox Accessibility Guideline 103, Additional channels for
  visual and audio cues (never colour alone):
  https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103
- Game Accessibility Guidelines — Full list (difficulty choice, fine-tuning
  variables, no essential info by colour alone):
  https://gameaccessibilityguidelines.com/full-list/
- Radical Fish Games — Alabaster Dawn press kit (deep combat, quickly
  switched weapons, large boss fights; break-pressure reference via guides):
  https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- GameSpot — Hades Changes What It Means To Be A Roguelike (Supergiant on
  difficulty vs surprise, progress through failure):
  https://www.gamespot.com/articles/hades-changes-what-it-means-to-be-a-roguelike/1100-6483420/
- Game Developer — Boss Fights Will Never Be The Same (pattern consistency
  as the basis of fairness; variation layered on top):
  https://www.gamedeveloper.com/design/boss-fights-will-never-be-the-same
- AllOfAlpha — Designing Boss Fights That Teach Through Failure (layered
  cues, isolation→combination→mastery, attempts/fairness metrics):
  https://allofalpha.com/alpha-library/designing-boss-fights-that-teach-through-failure-a-game-design-guide/print
- Internal: [07-combat-design.md](07-combat-design.md) (locked caps, forms,
  tokens, tuning order) and handoff docs 01/03 (Chapter 1 boss identity,
  mechanics unresolved).
