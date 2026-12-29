# 07 — Action Combat Design + Implementation Workflow (Telegraphs, Dash, Combos)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 07 — combat rules + telegraph timing floor. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D24–D28 audit sync (2026-12-28):** idle **0 floating crystals** (D24); Elyra identity = D25 locked refs (no ear units, no chest/side core, blue segmented spine core on back, purple scarf + inside lining <15% — BOUNDARIES PB-D4 pointer, combat never re-specifies her look); live weapon = Dual pure-crystal daggers, separate combat-only layer, idle hidden, Sword/Scythe paused (D26, body below already conforms). **No hard RAM cap (D27):** the ≤6-alive / ≤3-telegraph bounds are design bounds, not memory caps; device proof on the 12 GB class first, ~512 MiB sprite / ~1.5–2 GB game guides, over = WARN debt. **No borders (D28):** arena pressure/staging never becomes a border/wall ring or story-flag load gate — regions stay proximity-loaded and eligible regardless of story flags; gating = `sealed_by_story` locks + quest refusal + band scaling only (06/21 own placement).

## 1. Purpose

A repeatable workflow to design, implement and tune combat that is:

1. **Fair:** every damaging threat is readable before it can hurt — the player
   who gets hit can name the moment they could have answered differently.
2. **Fast and expressive:** dash, soft auto-aim, and Dual = short
   pure-crystal daggers with glowing white cracks, separate combat-only
   layer, idle hidden — 0 floating idle crystals (PB-D2; LEDGER D24/D26).
   Sword/Scythe are PAUSED, spec-ready only, no chapter schedule; their
   3-skills + ultimate rows below are paused design, not a live kit (L).
3. **Bounded:** max **6 enemies alive**, max **3 simultaneous telegraphs**,
   telegraph **floor 0.45 s**, boss phases at **66% / 33% HP** (all L).
4. **Data-driven:** every timing/radius in exported config/resources, tunable
   without code edits, logged in playtests.

Core law: **telegraphing is fairness.** A telegraph warns *before* a threat can
hurt; feedback after a hit only teaches once the price is paid. Making danger
readable is not making the game easier — it makes the player blame themselves
and retry instead of blaming the game (AppScale telegraphing guide, S).

## 2. Principles

### 2.1 Every attack has three phases

**Wind-up (anticipation) → Active (can hurt) → Recovery (cannot hurt, punish
window).** The wind-up is the part the player reads; it is a design element,
not dead time. Cutting it to make an enemy "harder" makes an unfair enemy (S).
The damage zone must be incapable of hurting anyone outside the active phase —
no "hitbox was on before the animation" bugs (S).

State shape per enemy attack (S):

```text
Idle → Windup (player in range; telegraph visible/audible)
Windup → Active (telegraph time elapsed)
Active → Recovery (hit window closes)
Recovery → Idle (cooldown done)
Windup → Idle (interrupted / staggered, if the attack is interruptible)
```

### 2.2 Telegraph through at least two channels, never colour alone

Five channels (S): **animation pose, ground marker (flat quad; Decal only per 15/24 limits), audio cue,
environmental change, UI/haptic.** Best telegraphs stack ≥2. Xbox Accessibility
Guideline 103: important cues in more than one channel, not colour or sound
alone; colour-conveyed content also needs shape/pattern/icon/label (S).

Eclipsia telegraph language (fix up front, never break it, S):

| Meaning | Colour | Shape | Sound | Pose |
|---|---|---|---|---|
| Incoming damage area | **RED, locked (PB-D5)** — reserved for this only; never purple/blue/white fill | Filled ground shape = exact hit area, filling as impact nears | Charge/rise cue per enemy class | Enemy rears/coils toward target |
| Active now | Brighter RED/flash variant + edge snap | Fill completes, edge hardens | Impact whoosh/thud | Strike pose |
| Safe / recovery | Desaturated, no red | Marker gone | Falling cue / silence | Off-balance slump |
| Elyra's own skills | Crystal/white-gold family, never red | Dual dagger geometry, arcs/rings (combat layer only; idle hidden, PB-D2) | Crystal chime family | Dagger draw/strike motion — never floating-shard assembly |

Rules: **telegraph colour is locked RED (PB-D5)** — accessibility varies shape/pattern/edge/motion/contrast, never hue away from red. One colour per meaning, one shape per threat type, one sound family per
enemy class, and a defined look for "active" so warning→real is unmistakable
(S). If harmless things flash the danger colour, the flash stops meaning
anything (S). Ground marker must match damage **exactly** (S). Test in worst
lighting (night, corruption tint, orchard shade) and in greyscale: shape must
carry the meaning without colour (S).

### 2.3 Scale the tell with punishment and speed

- Light attacks need less tell, heavy/lethal attacks much more (S ranges in §5).
- If the game speeds up, telegraphs must fire earlier in **distance**, not only
  time (S).
- **Teach it once, alone:** first encounter with a threat = only thing
  happening; then combine (S). Stacking unrelated threats first means the
  player cannot tell what killed them (S).
- A tell can be too generous: past ~2 s players count instead of react and the
  fight goes flat (S). Delayed-swing bait is fun once per fight; everywhere, it
  destroys trust in timing (S).

### 2.4 The telegraph budget drives encounter size

Fix the tell duration first and derive enemy density from it — enough space to
read every live threat at once. Overlapping unreadable tells are the core
unfairness of reactive combat (Hayao action-adventure codex, S). Eclipsia's
budget is locked: **0.45 s floor, ≤3 simultaneous telegraphs, ≤6 enemies (L)**
— an **attack-token** system enforces it (§3 Step 5), composition does the rest.

Enemies are **questions**, archetypes ask different ones (S): fodder (space/
count pressure), tank (anchor, needs a mechanic — shield/stagger/weak point,
not just HP), ranged (forces movement/target switching), support (prioritise
me), exploder (punishes clumping/corners). Two or three questions at once is
the sweet spot; one question is a grind (S). Escalate by **combining
archetypes**, not inflating stats (S).

Encounters are sentences, not piles: composition, ingress order, pressure
curve, safe pocket, exit lanes, resolution. Pressure and pocket — a rhythm,
not a constant scream; everything-at-once ingress erases the read; no safe
pocket turns a long fight into attrition (Hayao encounter design, S).

### 2.5 Dash is a verb, not an escape button

- Dash must answer within ~100 ms total input-to-response; never add startup
  delay to movement inputs (game-feel numbers, S).
- Forgiveness is read as fairness: input buffering, generous player hitboxes,
  hurtbox smaller than the visual body (~70–85% in sourced examples, S),
  mercy i-frames after a hit (0.5–1.5 s sourced range, S).
- Dash design questions to lock in config (T values, §5): distance, duration,
  i-frame window inside it, cooldown/charges, cancel rules (which animations
  it can cancel, from which frame), direction rules (movement stick vs.
  facing), collision behaviour (slide along walls, no corner snagging).
- A good dodge must **earn** something: enemy recovery 0.5–1 s after an attack
  so dodging well grants a punish hit (S).

### 2.6 Soft auto-aim assists orientation, not decisions

Lock-on/soft-aim turns chaotic melee into a readable duel, but perfect assist
removes the fight: it should aid orientation, not aim *and* dodge for you
(Hayao lock-on codex, S). Soft lock = camera nudge + aim assist + auto-release,
as opposed to hard rigid orbit (S).

Target selection is a **pure, deterministic query**: given roster, player
facing/stick direction, return one target by total ordering (angular distance,
then distance, then id tiebreak) so behaviour is replayable and debuggable (S).
Sourced example parameters to start from (S, tune): soft-lock cone ~70° each
way around stick direction (never targets someone behind), current target gets
a small stickiness bonus so choice does not flicker, winding-up enemies score
higher, approach/steering only within ~4 m, stop ~1.2 m short, turn rate capped
(~720°/s example) so steering never teleports (Khymera manual, S). Another
sourced frame: acquire ~15 m / one screen, break at 1.5× acquire, drop after
1.0 s without line of sight (Hayao, S) — for Eclipsia's iso screen, acquire
range should be well under one screen (T).

### 2.7 Combos: trees and branches, not mash

Reference feel: Alabaster Dawn has combo trees and 8 quickly switched weapons
(press kit, S); hands-on reports combos built on **holding** mid-combo to change
the finisher and **delaying inputs** to change later hits, with mashing working
early but forced learning later (RPGFan, S). Eclipsia translation (L structure,
T details):

- Live form: **Dual** (fast, close, many hits) — pure-crystal daggers on a
  separate combat-only layer, idle hidden, 0 floating crystals (PB-D2).
  **Sword** (balanced, arcs, control) and **Scythe** (slow, wide, reach) are
  PAUSED/spec-ready only (D26): no shard-assembly animation, no form-switch
  branch, and no encounter may require them until a later decision unpauses
  them. Existing 12-shard code is non-conforming prototype material.
- Dual: basic combo chain + **3 skills + 1 ultimate** (L); paused forms keep
  the same row shape on paper only. Skills differ
  by question (gap-close, AoE clear, single-target punish, defensive), not
  only by damage number.
- Branch inputs: tap vs. hold vs. delayed press vs. dash-cancel (form-switch only if a paused form is later unpaused, PB-D2)
  at defined cancel windows. Every branch must be discoverable in a safe
  training space and shown in the move list.
- **Input buffering makes combos feel responsive:** a press slightly early is
  remembered and fires on the first legal frame (cancel window opening).
  Sourced defaults: 100–150 ms buffer, per-action overrides (S). Hollow
  Knight reference: attack buffer 100 ms (S). Eclipsia canon lock: **200 ms input buffer** (supersedes the sourced 100–150 ms range above; see BOUNDARIES.md).
- Hit-stop sells weight but must buffer inputs through the freeze or attacks
  "randomly" vanish (S). Durations are 25 §5's ms tiers (owner; the sourced
  2–5 f light / 6–12 f kill / ~20–30 f cap scale is reference only and must
  not be authored as Eclipsia numbers — at 60 fps its cap exceeds 25's ~180 ms ceiling).
- Every outcome reads differently: hit / crit / block / parry / kill / whiff /
  take-damage each get a distinct, non-colliding feedback signature; total
  feedback tuned to a medium–high band, never maximised (combat-design guide,
  S). Reserve maximal feedback (slow-mo finisher) for rare tagged events (S).

### 2.8 Bosses: teach, combine, intensify

- Phase FSM on HP thresholds over a weighted attack pool with per-attack
  cooldowns and a no-repeat constraint (never same attack twice in a row) (S).
- **Phase 1 teaches** core attacks one at a time with generous windows;
  **phase 2 combines** + one new mechanic; **phase 3 intensifies** — faster,
  layered combinations the player has already learned individually (S).
- Each phase transition introduces **exactly one** new attack/mechanic, with a
  visual + audio signature, in the gameplay space (no fade-to-black), and
  gives a brief respite (S).
- Segmented HP bar communicates phase structure before it unfolds (S) — with
  Eclipsia thresholds at 66% / 33% (L), draw the segments at those points.
- Arena pressure layers (hazards, summons, shrinking safe zone) added one at a
  time and made visible (S). Summons still obey ≤6 alive / ≤3 telegraphs (L).
- Victory changes state: exit opens, upgrade/story beat, music shift (S).

## 3. Step-by-step workflow

### Step 0 — Combat brief per enemy/boss/live form (Dual; paused forms spec-only, PB-D2)

One page each: fantasy/identity, the question it asks (§2.4), attack list with
phase timings, telegraph channels per attack, counters available to Elyra
(dash through? dash away? interrupt? Dual punish?), teach→test plan,
arena needs. No numbers in code before this page exists.

### Step 1 — Data model first (Godot/Blazium)

Define resources/config, all `@export`-tunable per attack (S: exported wind-up
a designer can tune without touching code):

```text
AttackData:  id, windup_s, active_s, recovery_s, cooldown_s,
             telegraph_shape (circle/cone/line/ring), radius/length/angle,
             damage, knockback, interruptible, token_cost,
             pose_anim, ground_marker_scene, audio_cue, danger_tier
EnemyData:   hp, speed, archetype, attacks[], aggro_range, leash_range,
             stagger_threshold, token_priority
FormData:    form_id, combo_steps[], skills[3], ultimate,
             cancel_windows, buffer_ms, move_speed_mult
EncounterData: spawns[] (archetype, position, ingress_delay/trigger),
             max_alive (≤6 L), max_telegraphs (≤3 L), safe_pocket, exit_lanes
BossData:    phases[] at hp thresholds [1.0, 0.66, 0.33] (L),
             attack_pool per phase, transition_beat, arena_layers per phase
```

Implementation rules:

- Hitboxes (`Area3D` in 3D) monitor **only** during active phase (S pattern:
  phase enum + timers; hurt area enabled iff phase == ACTIVE).
- Telegraph marker scene is shared/reused (one shader/material family), scaled
  to the exact damage shape; fill amount = windup progress (S).
- Timers/animation events drive phases from the same data the marker uses —
  one source of truth, so marker, pose, sound and hitbox cannot drift apart.
- Input buffer: timestamped ring buffer, real-time aging (honest under
  hit-stop/slow-mo/pause), consume on first legal frame, per-action windows
  (S). One slot per action, newest press replaces old (S).
- Soft auto-aim: pure scoring function (§2.6) run on attack start (and skill
  start), steering applied during wind-up window only, stop distance short of
  target, capped turn/step speed (S).

### Step 2 — Prototype one enemy, one attack, grey arena

- Metrics arena: floor rings at dash distance, melee reach for the live form (Dual only, D26),
  telegraph radii; walls at arena height (greybox method, workflow 06).
- Implement the full loop: pose + marker + sound → active → recovery → punish.
- Record at 60 fps, count frames from first tell to hit: verify real telegraph
  time including animation delay equals data (S).
- Bot/self test: can a player reacting at first tell always escape by dash,
  and sometimes punish? If escape requires pre-positioning, wind-up or radius
  is wrong (time needed = reaction + escape distance ÷ speed, S formula).

### Step 3 — Build Elyra's kit (Dual live; Sword/Scythe paused, PB-D2)

Order: movement + dash → Dual basic combo → soft auto-aim → skills →
ultimate. No form-switch step until a paused form is unpaused. Per live form:

1. Combo chain with cancel windows marked on the timeline (startup/active/
   recovery per step, all in config; sourced shape example: startup 80 ms /
   active 60 ms / recovery 200 ms as a starting template, S/T).
2. Branch inputs (hold/delay/dash-cancel) at defined windows.
3. 3 skills, each answering a different question; cooldown/resource cost in
   data; telegraphs *for the player* (aim indicator) where area-targeted.
4. Ultimate: enhanced Dual state + big payoff; maximal feedback reserved here
   and for boss kills (S). Self-damage/risk element if canon requires it must
   be telegraphed to the player in UI before activation (T — confirm canon).
5. Whiff behaviour: attacking air still moves/turns predictably; soft-aim
   never snaps to off-screen or behind-the-back targets (S cone rule).

### Step 4 — Enemy roster by archetype

Build one enemy per archetype question (§2.4) before variants. Per enemy:
silhouette distinct at iso distance, one sound family, attacks taught alone
first (S). Variants change a question (new attack, new resistance), not only
HP/damage. Stagger/interrupt rules explicit: which attacks can be interrupted
in wind-up, what poise threshold, what the player sees when it happens.

### Step 5 — Encounter director (tokens)

- **Attack tokens (canon §5.7 via 61; enforcement 17):** pool **1 in Chapter 1, 2 standard, 3 late-game** — the ≤3 simultaneous-telegraph cap (L) is a separate ceiling, never the Ch1 pool size. Enemies request a token to
  enter wind-up; priority by archetype/distance/time-since-last-attack;
  tank/boss attacks may cost 2 tokens only when the pool is ≥2 (in Ch1 a brute/boss simply holds the single token).
- **Alive cap:** ≤6 (L); further spawns queue behind ingress triggers
  (HP threshold, timer, player position), never dump all at frame 0 (S).
- Pressure curve authored per encounter: ramp → pocket → peak → resolution
  (S). Safe pocket position checked against telegraph radii.
- Exit lanes obstacle-free; no prop/pillar in door lanes (S).

### Step 6 — Boss build

1. Attack pool per phase; phase 1 = teach (generous windows), 66% = combine +
   one new mechanic, 33% = intensify/layer (L thresholds, S structure).
2. Transition beat in-world: signature sound/visual, brief respite,
   invulnerability only if clearly shown (S).
3. Segmented HP bar at 66/33 (L/S). Debug command to start at any phase;
   play each phase alone until every attack feels escapable, then whole fight
   (S).
4. Arena layers one at a time, visible, still inside token/alive caps (L/S).

### Step 7 — Feedback pass (juice with a ceiling)

- Feedback table keyed by (hit tier × outcome): hit-stop, shake, flash, VFX,
  sound, knockback — medium–high band, maximal tier reserved (S).
- Distinct signatures: hit/crit/block/parry/kill/whiff/take-damage (S).
- Refusal feedback: impossible action (cooldown/no resource) answers quietly
  within 100 ms — click/icon shake, rate-limited against mashing (S).
- Accessibility options: RED telegraph high-contrast edge/pattern choices (hue stays locked red, PB-D5),
  shake reduction, buffer/dash leniency sliders where feasible (S principle:
  no cue by colour alone; shape/pattern/edge/contrast options, hue locked RED PB-D5, S).

### Step 8 — Playtest, log, tune

Log every player hit with: attack id, telegraph visible duration before hit,
channels active, player state (dashing? locked in recovery?), position vs.
marker. Sort by warning-visible time — hits under the floor are unfair by
construction (S). Also log: dash usage/success, Dual skill usage share (paused-form share only if unpaused),
time-to-kill per archetype, deaths per encounter/phase, token wait times.

Tuning order (cheapest, most honest first): telegraph duration/clarity →
recovery/punish window → enemy count/composition → damage numbers last.
Difficulty modes scale telegraph/cooldown/damage multipliers, never remove
telegraphs (S: hard mode may shorten, not delete; sourced example multipliers
easy telegraph ×1.5 / damage ×0.6, S/T).

## 4. Checklists

### 4.1 Per attack

- [ ] Wind-up / active / recovery defined in data; hitbox live only in active
- [ ] Wind-up ≥ 0.45 s floor (L), scaled up with damage (S)
- [ ] ≥2 telegraph channels; never colour alone; shape carries meaning (S)
- [ ] Ground marker = exact damage area; fill shows time-to-impact (S)
- [ ] Pose readable at iso gameplay distance, worst lighting, greyscale (S)
- [ ] Audio cue distinct per enemy class; off-screen attacks add audio/edge UI
- [ ] Recovery grants a punish window after a good dodge (0.5–1 s, S)
- [ ] First encounter teaches this attack alone (S)
- [ ] Frame-counted tell→hit time matches data at 60 fps capture (S)

### 4.2 Dash / movement / auto-aim

- [ ] Input→response ≤ ~100 ms; no startup delay on movement (S)
- [ ] Buffer windows set per action (attack/skill/dash) and tested through
      hit-stop (S)
- [ ] Dash i-frames, distance, cooldown/charges, cancel rules in config (T)
- [ ] Hurtbox < visual body; attack hitboxes generous (S)
- [ ] Soft-aim cone excludes behind-the-back targets; stickiness prevents
      flicker; steering capped, stop distance respected (S)
- [ ] Mercy i-frames after taking a hit, visibly shown (S)

### 4.3 Encounter / boss

- [ ] ≤6 alive, ≤3 simultaneous telegraphs, enforced by tokens (L)
- [ ] Composition = 2–3 archetype questions; ingress staged (S)
- [ ] Pressure curve with safe pocket; exit lanes clear (S)
- [ ] Boss phases at 66% / 33% (L); one new mechanic per transition (S)
- [ ] No-repeat attack selection + per-attack cooldowns (S)
- [ ] Segmented boss HP bar; phase-start debug command (S)
- [ ] Victory changes world/story state (S)

## 5. Metrics summary

| Metric | Value | Kind |
|---|---|---|
| Telegraph floor (any damaging attack) | **0.45 s** | **L** |
| Max enemies alive / simultaneous telegraphs | **6 / 3** | **L** |
| Boss phase thresholds | **66% / 33% HP** | **L** |
| Live forms / skills per live form / ultimate | **1 (Dual) / 3 / 1**; Sword/Scythe paused spec-ready (PB-D2) | **L** |
| Light-attack wind-up | 0.3–0.6 s → Eclipsia uses ≥0.45 s of this range | S, clipped by L |
| Heavy-attack wind-up | ~1.0–1.5 s; past ~2 s players count, not react | S |
| Boss telegraphs: light / moderate / lethal | 25 §9 classes govern (light 0.45–0.60 … boss lethal 1.40–2.20 s; >2.2 review) | 25 owner; sourced 0.4–0.6/1.5–2.5 clipped by canon floor + 25 ceiling |
| Enemy recovery after attack | 34 §6.1: trash ≥0.8 s, elite ≥0.6, boss ≥0.7 after big attacks | 34 owner |
| Input buffer | **200 ms canon lock** (sourced range 100–150 ms is reference only) | Canon |
| Coyote/leniency reference | ~40 ms Hollow Knight ledge window vs. 100–150 ms typical platformers | S (only if jumping exists) |
| Hit-stop | 25 §5 ms tiers (light 25–40 … ultimate 140–180 rare; cumulative ≤120 ms/500 ms) | 25 owner |
| Mercy i-frames after hit | 0.5–1.5 s | S |
| Player hurtbox vs. visual | ~70–85% | S |
| Soft-lock cone / approach / stop (example) | 70° each way / within 4 m / stop 1.2 m, turn cap ~720°/s | S example, tune (T) |
| Lock acquire / break / LOS drop (example) | ~15 m / 1.5× acquire / 1.0 s | S example; Eclipsia acquire < 1 screen (T) |
| Attack timing template | startup 80 ms / active 60 ms / recovery 200 ms | S example (T per live form) |
| Dash distance/duration/cooldown, skill cooldowns, damage/HP | — | T: set in metrics block, tune from logs |

## 6. Pitfalls

- **Warning after the hit** — a flash explaining damage is feedback, not a
  telegraph (S).
- **Colour-only or sound-only tells** — invisible to some players, muted
  phones, bright rooms (S).
- **Telegraph camouflaged by art** — danger palette shared with props/
  corruption decoration; clutter near hazards (S).
- **Marker ≠ damage** — any mismatch destroys trust in every marker (S).
- **Everything at once** — ingress dump + overlapping tells = unreadable, the
  exact failure the 6/3 caps (L) exist to prevent (S).
- **Stat-inflation difficulty** — same fight, more HP. Combine archetypes and
  mechanics instead (S).
- **Delayed-swing bait everywhere** — timing trust collapses (S).
- **Hit-stop eating inputs** — buffer through freeze or combos vanish (S).
- **Auto-aim playing the game** — assist orientation, not decisions (S);
  also the opposite: swings whiffing beside a target a step to the side
  because steering was never implemented (S).
- **Feedback maximised** — everything loud = nothing readable; juice has a
  ceiling (S).
- **Boss = HP sponge with phases as stat bumps** — phases must change the
  questions asked, one new mechanic at a time (S).
- **Tuning by feel alone** — no hit logs, no frame counts, no naive testers;
  the builder cannot see their own unfairness (S).

## 7. Eclipsia / Briarford application

### 7.1 Form identities (Dual live L; Sword/Scythe paused/spec-ready, PB-D2)

| Form | Fantasy | Combo character | Skill questions (examples, T) | Ultimate (T) |
|---|---|---|---|---|
| Dual (LIVE) | Short pure-crystal daggers, glowing white cracks, separate combat-only layer, idle hidden | Fastest chain, hold/delay branches, dash-cancel friendly | Gap-close flurry / cross-slash AoE / counter-step | Overdrive: faster chain + dagger echoes |
| Sword (PAUSED) | Spec-ready only — no shard assembly, no schedule | Medium arcs | Arc wave / guard-break thrust / rising launch | Radiant edge: extended reach + wave finishers |
| Scythe (PAUSED) | Spec-ready only — no shard assembly, no schedule | Slow, wide, reach, delayed-input branches | Sweep clear / pull-in / ground ring | Eclipse reap: huge ring + lingering field |

Form-switch mid-combo (the reference games' weapon-swap branch, S) is
paused with Sword/Scythe (PB-D2) — do not build, teach, or gate on it.
Dual dagger draw/strike must read at iso distance and never use the danger
colour; idle shows 0 floating crystals.

### 7.2 Briarford combat staging

- **Plaza:** no combat in normal state — safe node, readability of safety is
  part of the town design (workflow 06). Festival/threatened variants may
  stage a scripted fight only with exit lanes to shrine/orchard kept clear.
- **Ford (first combat):** teach alone — one archetype, one attack, generous
  wind-up (≥0.45 s L, start ~0.8 s T), open ground, safe pocket on the town
  bank. Then develop: two of same; twist: + ranged on far bank; conclude:
  mixed pair at east-edge approach.
- **Orchard:** fodder among rows; rows break line of sight — ranged enemies
  here must telegraph with audio + marker, never from hidden positions.
  Canopy occlusion test with markers active.
- **East edge:** corruption enemies introduced one question at a time along
  the gradient; exploder/support archetypes debut here, alone first (S).
  Danger colour language matches corruption visuals *only* for actual damage
  areas — decorative corruption must not borrow the exact marker shape/colour.
- **Shrine terrace:** boss/mini-boss arena candidate — terrace edges as arena
  boundary, steps as ingress, vista as backdrop; verify telegraph markers on
  terrace stone in shrine lighting, and that south-edge geometry never hides
  the player or a marker.

### 7.3 First tuning pass targets (T, replace with log data)

- [ ] 0 player hits with warning-visible time < 0.45 s (L floor, logged, S)
- [ ] First-ford fight: naive tester wins without healing, can describe the
      tell afterwards
- [ ] Dash-through and dash-away both viable answers to the basic attack
- [ ] Each Dual skill ≥15% usage share in mixed encounters (else a skill is
      a trap choice — rebalance questions, not only damage); paused forms
      have no usage target until unpaused
- [ ] Boss phase transitions recognised by testers unprompted (signature
      works, S)

## 8. Sources

- Telegraphing Attacks, Traps and Hazards in Games (AppScale Blog):
  https://appscale.blog/en/blog/telegraphing-attacks-traps-hazards-game-design-2026
- "I never saw that coming": telegraphed attacks in games (AI Game Dev):
  https://aigamedev.ai/tutorials/telegraphed-attacks-in-games/
- Top-down Action-Adventure (Zelda-like) — Design Codex (Hayao):
  https://hayao.dev/docs/codex/genre-action-adventure
- Encounter Design — Design Codex (Hayao):
  https://hayao.dev/docs/codex/system-encounter-design
- Lock-On / Target — Design Codex (Hayao):
  https://hayao.dev/docs/codex/mechanic-lock-on
- XBOX Accessibility Guideline 103 — additional channels for visual and audio
  cues:
  https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-103-additional-cues
- Game Feel & Juice: Hollow Knight systems (Game Design Lab):
  http://teemo.dev/game-design/hollow-knight/systems/game-feel-and-juice/
- Input Buffering (Scylla Framework documentation):
  https://scyllaframework.com/docs/modules/input/input-buffering/
- Melee combat manual — targeting: free-flow and lock-on (Khymera):
  https://engine.kreative-kompas.com/docs/COMBAT.html
- Enemy Archetype Kit — Fodder, Tank, Ranged, Support and Exploder (Excoris
  Library):
  https://excor.is/library/enemy-archetype-kit-fodder-tank-ranged-support-and-exploder
- Boss Design (Salt & Steel):
  https://salt-and-steel.pages.dev/docs/15/boss-design
- Boss Fight Design for Indie Shmups: Phases, Tells, and Player Communication
  (Flukz):
  https://flukz.org/devlog/boss-fight-design-indie-shmup/
- Boss AI Design (Build with AI Today):
  https://buildwithaitoday.com/track/gamedev/learn/gd2-boss_ai_design
- Alabaster Dawn press kit (Radical Fish Games):
  https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Alabaster Dawn Hands-On: Modern Retro Done Right (RPGFan):
  https://www.rpgfan.com/2026/05/04/alabaster-dawn-hands-on-preview/
