# 48 — Game Balance (Whole-Game Coherence: Forms, Encounters, Progression, Rewards)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. What "balanced" means for Eclipsia; 2. The coherence map — ten balance types; 3. Reference games — take / adapt / reject; 4. Principles (the short list every ticket is judged against); 5. Combat/build balance across options; 6. Progression, pacing, and reward balance; 7. Math methods; 8. Data governance — one source of truth for agents; 9. Simulation and sensitivity analysis; 10. Telemetry, playtest metrics, and interpretation traps. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric,
> pixel-texture 3D** art (for now), **mobile-only Android, no desktop**,
> Blazium 0.9.149 / Godot + GDScript, Blender modelling, Chapter 1
> (Briarford) first. Researched 2026-12-27 in three parallel tracks
> (theory/methods · reference games + combat/build balance ·
> progression/pacing/rewards + the balance-designer job), synthesised by
> one writer.
> **Authority:** Neonyne's latest direction and canon/story truth win over
> this file. Publish/send/spend, canon/identity, listening/device verdicts
> are Neonyne gates.
> **Labels:** **[L]** locked canon/brief · **[S]** sourced (URL in §16) ·
> **[P]** Eclipsia proposal — a starting hypothesis to prove by simulation
> + device playtest, never quoted as a proven fact. **[Synthesis]** =
> standard inference combining cited sources. Combined labels (e.g.
> [S/P]) mean sourced pattern, Eclipsia values proposed.
> **Owner role:** Balance Designer, `roles/18-balance-designer.md`
> (accountable Lead B, dotted line to Lead E for independent QC).
>
> **Boundaries — read this first.** This file is the *coherence layer*: how
> locally-correct numbers are checked **against each other** so one system
> does not silently break another. It does not re-specify:
> `07` combat design (what the verbs are) · `17` enemy AI · `18` boss
> patterns · `19` economy/progression (XP/crystal/coin faucets, sinks,
> curves) · `25` combat feel/frame data · `34` difficulty (presets,
> assists, TTK bands, death loop, no hidden DDA). Where those files own a
> number, this file owns the **cross-check**: dominance, breakpoints,
> reward-per-minute, phase-skips, degenerate loops, and whether all bands
> hold *simultaneously*.
> **Out of scope:** monetization, localization, accessibility programme,
> marketing (Neonyne exclusions, 2026-12-27).

---

## 1. What "balanced" means for Eclipsia

**Working definition [P]:** Eclipsia is balanced when, at the intended
level band, difficulty preset, and player-skill tier:

1. all three shard forms and their skills remain **viable** in some
   recurring situation;
2. no form / skill / route / ultimate-use pattern is **dominant or
   degenerate** across most encounters;
3. failure is attributable to **readable** player decisions/execution —
   not hidden numbers, RNG, touch input, or unavoidable overlap; and
4. progression, economy, encounter, and pacing curves stay inside their
   agreed bands **at the same time**.

Why this shape:

- **[S]** Sirlin: balance = "a reasonably large number of options
  available to the player are viable — especially during high-level
  play," split into viable options during play and fairness of starting
  options. Viable options must be meaningful, materially different, and
  not dominated; they need not be exactly equal. (Definitions 2001–02,
  article 2014; GDC 2009.)
- **[S]** Becker & Görlich (2020), reviewing 14 practitioner
  publications, found **no single consensus definition**; the Adams
  formulation they cite — fair, neither too easy nor too hard, player
  skill the most important factor, chance must not make skill
  irrelevant, avoid dominant strategies — is the closest fit for a
  single-player action RPG.
- **[S]** Schreiber (GDC 2016): balance is creating the **appearance of
  fairness** — part math, part systems, part psychology. A mathematically
  fair death the player cannot explain still fails.
- **[Synthesis]** Balance is therefore a property of **relationships**,
  not of a number in isolation: damage vs HP vs telegraph time vs
  dash/buffer vs reward vs respawn cost vs next-region band. A "correct
  DPS" can still be incoherent if it makes ultimates free, farming
  optimal, or a boss phase skippable.

### 1.1 Single-player fairness ≠ PvP fairness

| Concept | PvP meaning [S] | Eclipsia translation [P] |
|---|---|---|
| Starting fairness | Equal-skill players, different picks, ~equal win chance | Forms are switchable, so the analogue is **build/route fairness**: crystal investment in one form, or a legal open-world detour, must not silently brick the player at the next main-quest gate |
| Viable options | Many meaningful choices, counters exist | Each form/skill has recurring situations where it is the right pick **and** where it is wrong. Equal usage % is not required — 33/33/33 form usage is a smell, not a goal |
| Local unfairness | Local situations need not be fair; global outcome matters; checkmate/lame-duck are separate problems (Sirlin) | One enemy may hard-counter Scythe; one boss phase may favour Sword. Good if telegraphed, switchable/escapable, and not the whole chapter. A long "lame-duck" (outcome decided, minutes left to act out) is always cut |
| Perceived fairness | Appearance matters as much as math | Every death explainable in one sentence. Locked contracts — telegraph ≥0.45 s, ≤6 enemies, ≤3 simultaneous telegraphs, 200 ms buffer **[L]** — are fairness contracts, not knobs to silently violate for difficulty |

Eclipsia is **maximally asymmetric player-vs-game** by design (Elyra vs
enemies differ in HP, telegraphs, dash, respawn). Never balance Elyra
against an enemy as if equal. Balance instead: (1) player options vs
each other, (2) player power vs encounter budget, (3) reward vs
risk/time, (4) present power vs future band.

### 1.2 Vocabulary — use these words exactly

- **Meaningful choice:** options differ materially, the player has the
  information to choose, outcomes differ, and the best choice changes
  with situation. Options that do the same thing, lose to one move, or
  do nothing add learning cost without depth **[S, Sirlin]**.
- **Dominant strategy:** strictly better than alternatives regardless of
  state; "its very existence reduces the strategy of the game"
  **[S, Sirlin]**. *Near-dominant* = best in almost all relevant states,
  even if a theoretical counter exists that is impractical on touch.
- **Degenerate strategy / cheese:** a repeatable pattern that wins while
  rendering intended mechanics irrelevant (corner-camping, infinite
  stunlock, safe-spot sniping, grind-to-trivialise, ultimate-at-1HP
  loop). Legal but collapses the possibility space to one efficient —
  often boring — line. Fix by redesigning incentives, not by punishing
  optimisation **[S/Synthesis]**.
- **Exploit/bug:** unintended rule interaction. Fix the bug; only keep a
  degenerate-but-legal line if it is skill-expressive, bounded, and not
  the default route for normal players.
- **Solved:** a recognisable best action for every situation. Eclipsia
  should be *learnable* (telegraph → response) but not *solved* at form
  level ("always Scythe, always ultimate at X%").
- **Trap/chaff options:** useless options are cut or buffed, not kept
  for count **[S, Sirlin]**. Eclipsia has 3 forms × (3 skills +
  ultimate) = 12 named combat options — small enough that **zero chaff**
  is a realistic gate. Every one needs a job.
- **Boring optimal:** safety pays more than risk, time is free
  (waiting/grinding = pure upside), the flashy tool is strictly worse
  than the safe poke. Fixes: pay out the fun/expressive line, tax the
  degenerate one, diminishing returns on grind, cost the clock
  **[S, practitioner]**.

**Dominance test [P] — flag an option if it is simultaneously**
(1) highest effective DPS/TTK, (2) safest (range/AoE/control/i-frame/
uptime), (3) cheapest (cooldown/self-damage/opportunity), and
(4) best reward-per-minute, across most encounter archetypes. Winning on
one axis is identity; winning on all axes is dominance.

### 1.3 Transitive, intransitive, orthogonal, situational

- **Transitive [S]:** A > B > C in the same role; balance by cost —
  better costs more, costs ≈ benefits on a cost curve (Schreiber).
  Eclipsia: higher level > lower, later crystal tier > earlier. Transitive
  power must be paid in time, risk, resource, or opportunity, or earlier
  content/options die.
- **Intransitive [S]:** rock-paper-scissors cycle; each beats one, loses
  to another; no single best. **[P]** The three forms should be
  primarily intransitive/situational, not transitive: no form may be a
  strictly better version of another at the same level/cost.
- **Orthogonal difference [S]:** differ in ≥2 dimensions or hold a unique
  capability, so they cannot be ranked on one scalar. If forms differ
  only in DPS, players find the max and stop switching.
- **Situational [S]:** fixed cost, value changes by situation;
  versatility itself has value; switching cost prices versatility.
  **[P]** State the switching model before interpreting usage telemetry:
  if switching is free/instant/safe, the *set of three forms* is the real
  option and per-form usage will be spiky by design; if switching has
  animation/risk/cooldown, commitment matters. (§5.2 proposes the model.)
- **Perfect imbalance [S]** (Extra Credits, 2012): small deliberate
  imbalances + counters create discovery. **[Synthesis]** Only the weak
  form applies here: slight situational edges encourage switching.
  Single-player has no opponent meta to self-correct, so perfect
  imbalance must never excuse a dominant form — the game itself must
  supply the counters (enemy mix, spacing, armour, mobility, telegraph
  shapes).

## 2. The coherence map — ten balance types

Use this as the audit checklist. Every row needs an owner playbook, a
metric, a band, and a named cross-system side-effect.

| # | Type | Question | Eclipsia coherence risk |
|---|---|---|---|
| 1 | Player vs game | Can the intended skill tier clear the intended band with intended mistakes? | Telegraph/dash/buffer/auto-aim make sheet DPS unreachable on touch — or soft auto-aim + AoE makes positioning irrelevant |
| 2 | Options vs each other | Is every form/skill/route viable, none dominant? | One form best DPS + AoE + safety; one skill never pressed; ultimate always correct |
| 3 | Progression | Does power growth match band growth to cap 50 **[L]**? | Level/crystal growth outruns regional bands (trivial) or lags (wall/grind); no gear **[L]** means fewer catch-up levers |
| 4 | Economy | Sources/sinks/converters stable? (detail `19`) | Best farm route pays XP + crystal + coin simultaneously → dominant route; death/sanctuary loop becomes farm or punishment spiral |
| 5 | Pacing/intensity | Fight/rest/reward/story rhythm over minutes and chapters? | Per-enemy TTK correct but encounter density makes the chapter exhausting; boss phases 66/33 **[L]** correct but total duration + run-back = lame-duck |
| 6 | Spatial/route | Open-world order vs ordered main quest **[L]**? | Legal detour over-levels the main quest; early entry to a high band is an unreadable one-shot instead of a legible soft gate; fast travel removes risk/cost entirely |
| 7 | Risk/reward | Is the harder option paid proportionally? | Ultimate self-damage never below 1 HP **[L]**: at low HP the cost → 0, so "stay at 1 HP and ultimate" may become optimal (§5.5) |
| 8 | Skill/execution | Does better play reliably improve outcome? | 200 ms buffer + auto-aim compress the skill gap (good on mobile) but must not erase form identity or let random overlap decide deaths |
| 9 | Information | Can the player predict cost/benefit before committing? | Hidden shadow costs — recovery, switch lock, self-damage scaling, band scaling — feel unfair even when the math is fair |
| 10 | Temporal/meta | Does balance hold early/mid/late and after patches? | Power creep: each chapter's new skill/enemy/reward raises the ceiling and obsoletes Chapter 1 forms/content |

**Feedback loops [S]:** model pools/sources/drains/converters/gates
(Machinations, Dormans/Adams 2012); positive feedback spirals,
negative feedback stabilises. **[P]** Draw one loop diagram for the
whole game, not per system:

```
fight → XP/crystal/coin → level/form power → faster, safer fights → more reward/min   (positive)
damage → death → sanctuary → time/run-back → less power                                (negative)
```

Audit rule: every positive loop has a named **brake** (regional bands,
diminishing XP when over-level, crystal costs, caps); every negative
loop has a named **recovery path** (respawn/fast travel, retained
progress per `19`/`34`); no **deadlock** — a resource needed to earn
itself with no income from zero.

## 3. Reference games — take / adapt / reject

Benchmark rule: ≥3 reference games for substantial work. Four studied;
all system facts **[S]** (sources §16), all Eclipsia translations **[P]**.

### 3.1 Alabaster Dawn / CrossCode (Radical Fish) — form jobs and break

- **[S]** Alabaster Dawn: 4 elements × 8 weapons, 2 slotted per element,
  in-combat switching; weapons differentiated by role (balanced pressure,
  guard-break, reach, fast combos, safe ranged, AoE) with **break
  pressure and animation commitment** as first-class axes.
- **[S]** CrossCode: elemental modes change stats/arts/passives/status,
  not just damage colour; Combat Arts cost 1/3/6 SP — blue SP recharges,
  further SP is earned by attacking (baseline rotation always available,
  expensive arts require engagement); Elemental Load forces Neutral at
  100% to prevent camping one element; many enemies/bosses have specific
  **break conditions** (weak spot, element, parry, environment) — the
  counter is knowledge + execution, not only a multiplier.
- **Take:** distinct form jobs; break/stagger as a second balance axis (a
  low-DPS form stays valuable if it creates punish windows); cheap/
  medium/expensive skill tiers; enemy-specific break conditions.
- **Adapt:** twin-stick aiming and a dense art pool are too input-heavy
  for mobile iso touch — Skill 1/2/3 keep the same thumb position in
  every form. Replace hard Elemental Overload with soft swap incentives;
  never force a form change during a boss telegraph.
- **Reject:** 8 weapons × separate trees (depth lives inside 3 forms, no
  gear); puzzle-only counters in ordinary combat (a required form may
  gate a secret, never a normal kill).

### 3.2 Hades (Supergiant) — limiters and opportunity cost

- **[S]** 6 weapons, 24 Aspects (flat stats to moveset rewrites to
  high-risk variants, e.g. life-steal for sharply reduced max life);
  five combat slots each with a **different limiter** — free attacks,
  Bloodstone magazine Cast, charge Dash, banked God Gauge Call (spend
  one charge now vs save for Greater Call); a boon claims a slot, so
  choosing damage means not choosing defence/status; God Mode is
  transparent, opt-in damage resistance (20% +2%/death, cap 80%) with
  patterns unchanged.
- **Take:** different verbs, different limiters (§5.3); one shared
  ultimate gauge across forms; slot-based build choices with visible
  opportunity cost; risk variants with visible compensation; assist that
  preserves learned patterns (aligns with `34`).
- **Adapt:** Hades is run-based and expects repeated death; Eclipsia is
  story/open-world with sanctuaries — permanent power must not depend on
  dying. Any failure-indexed help is offered/visible/expiring (`34`
  sanctuary mercy), never hidden.
- **Reject:** random drafting as the main build system (authored,
  respecifiable choices instead); damage-taken as a major ultimate
  charger without caps — it rewards face-tanking, worst with a
  self-damaging ultimate and 1 HP floor.

### 3.3 Genshin Impact (mobile action) — application rate and resistance

Monetisation/gacha excluded by direction; combat systems only.

- **[S]** Elemental application has **internal cooldowns** (~2.5 s or
  every third hit, skill-dependent) so fast multi-hit characters do not
  automatically dominate reactions; bursts need energy **and** cooldown
  (costs ~40–90); rotations ~20 s shaped by cooldown/buff windows;
  resistance converts to a multiplier with diminishing returns outside
  the normal bracket; dash i-frames ~0.15–0.20 s with a penalty window.
- **Take:** status/energy application rate balanced **separately from hit
  rate** (otherwise Dual Blades wins every status system by hit count);
  diminishing returns on resistance shred/vulnerability; ultimate =
  energy + minimum cooldown.
- **Adapt:** one character, not a party — "rotation" means form/skill
  sequencing; energy gain must be readable (hits, break, dash-through),
  never particle bookkeeping. Weakness is communicated by silhouette +
  icon + hit feedback, not colour alone (small iso phone screen).
- **Reject:** artifact stat-stacking, energy-recharge thresholds,
  snapshotting, hidden optimisation layers; hard elemental immunity on
  ordinary enemies.

### 3.4 Dead Cells + Hollow Knight — conditional power and shared pools

- **[S]** Dead Cells: many weapons deal much higher critical damage when
  a condition holds (stunned/rooted/behind) — a conditional weapon only
  beats an unconditional one if the condition holds often enough (cited
  example ≈44% uptime to match); strong builds loop condition-creator →
  converter → cooldown refund, so **uptime, not tooltip damage**, is the
  balance problem; cooldown reduction was redesigned from passive to
  active triggers; Rally recovery (80% of recent loss recoverable, heal
  = 12% of damage dealt, capped per hit) rewards aggression; flask
  refills scarce at higher difficulty — difficulty via recovery before
  enemy damage.
- **[S]** Hollow Knight: spells and Focus healing share one SOUL pool
  (33 of 99 each); Focus roots ~1.14 s and can be interrupted; charms
  constrained by notch cost. Healing is balanced because it **competes**
  with offence for energy, time, position, and build slots.
- **Take:** conditional-damage uptime accounting; active, capped cooldown
  refunds; healing that competes with something desirable; flask-charge
  attrition between sanctuaries.
- **Adapt:** permanent crystal progression must not require three pieces
  to align before a form works — every form functions before synergy.
  Rally-style recovery fits the self-damaging ultimate thematically, but
  self-damage must not be fully recoverable by immediate aggression or
  the cost disappears.
- **Reject:** exponential colour-stat scaling; "next hit kills you"
  curse as routine ultimate cost (locked floor is 1 HP; risk must be
  legible and recoverable).

## 4. Principles (the short list every ticket is judged against)

1. **Viability over equality.** Every option has a job, a best situation,
   a worst situation, and a counter. Equal numbers with different skins
   is failure. **[S/P]**
2. **Design the gap, not the curves.** Felt challenge ≈ content
   difficulty ÷ player power; plot the ratio across the chapter and
   require a sawtooth (spike, dip after unlock), not a trend to trivial
   or brutal. **[S/P]**
3. **Price the total cost.** Resource + time + expected HP + opportunity
   + shadow cost (recovery, switch lock, touch-input difficulty). A
   DPS-neutral skill that is safer is dominant; a DPS-positive skill
   that is input-hard on mobile may be chaff. **[S/P]**
4. **Different verbs, different limiters.** Cooldowns, charges, energy,
   health cost, commitment, condition/uptime — mixing limiters creates
   timing decisions; one limiter for everything creates press-when-lit.
   **[S]**
5. **Counters open play, not just HP bars.** Break, expose, interrupt,
   displace, change behaviour — before reaching for a bigger multiplier.
   **[S/P]**
6. **No mandatory answers.** Any form can solve any normal encounter —
   slower and riskier with the wrong form. Hard immunity is at most a
   telegraphed boss-phase mechanic. **[P, consistent with `34`]**
7. **Err weak with new options.** Too-weak is ignored; too-strong deletes
   every other option. Buff the floor before raising the ceiling;
   nerf the outlier's dominant axis, preserving identity. **[S]**
8. **One knob per iteration, hypothesis first.** Predicted metric move
   written before the change; side-effects traced (§11–12). **[S/P]**
9. **Distributions, not means; context, not raw rates.** Median + p90,
   segmented by band × preset × skill cohort. Raw usage/win-rate without
   context lies (§10). **[S]**
10. **Numbers live in one governed table set.** If a balance number
    exists only in a scene/script, it does not exist for balancing
    (§8). **[P]**

## 5. Combat/build balance across options

Locked frame **[L]**: Dual Blades / Sword / Scythe, shards visibly
assemble (never a solid standalone weapon), 3 skills + ultimate per
form, ultimate enhances the form and damages Elyra (floor 1 HP), dash,
soft auto-aim, telegraph ≥0.45 s, ≤6 enemies / ≤3 telegraphs, boss
phases 66%/33%, input buffer 200 ms, no gear. Frame data/feel: `25`.
TTK/hits-to-die bands: `34` §6.1. This section balances the options
*against each other* inside that frame.

### 5.1 Form identity — a Pareto profile, not a ranking [P]

Starting identity hypothesis (jobs belong to `07`; coherence rule is
that no form wins every axis):

| Form | Strength | Weakness | Primary balance axes |
|---|---|---|---|
| Dual Blades | Fast single-target pressure, mobility, frequent small skill windows | Short reach, weaker crowd control, low break per hit | Uptime, safety through movement, status application |
| Sword | Balanced reach, reliable precision/counter, stable boss performance | Less AoE than Scythe, less speed than Dual Blades | Reliability, break, defensive utility |
| Scythe | Wide arcs, pull/grouping, high break and burst | Slow commitment, poor recovery, weaker vs fast single targets | AoE, control, burst, risk |

Neutral-condition targets **[P]** — controlled arena, same enemy set,
same level/crystal progression; starting bands to falsify in playtest:

- Sustained single-target effective DPS: all forms within **±7%** of
  median.
- Burst over a 3 s punish window: within **±15%**; Scythe may lead if
  its recovery risk is highest.
- AoE clear vs 4–6 weak enemies: Scythe may be **15–25% faster**, but
  must be slower or riskier vs one mobile elite.
- Break/stagger output: Sword/Scythe may lead by **20–30%** if Dual
  Blades leads mobility/status uptime.
- Damage taken: no form is both fastest **and** safest. Top-quartile
  clear time + bottom-quartile damage taken across most encounters =
  dominant, even if tooltip DPS looks equal.
- Form time share in mixed encounters: roughly **20–50% per form**
  across a chapter; <10% = probably dead content, >65% = investigate.
  Exclude/segment tutorial and boss-specific encounters.

**Skill-budget accounting [P]:** score every skill on damage, AoE/target
cap, break, control, mobility, defence/i-frames, status application,
energy generation, availability (cooldown/charge), and animation
commitment/whiff punishment. Above average in ≥4 categories → longer
cooldown, higher cost, narrower hitbox, or greater commitment.

### 5.2 The nine-skill problem [P]

3 forms × 3 skills = 9 skills + ultimates. If every skill has an
independent cooldown and swapping is free, optimal play dumps all nine
in sequence — forms become cooldown containers, not identities.

**Preferred structure [P]: shared slot cooldowns.**

- Skill Slot 1/2/3 share a cooldown family across forms; swapping
  changes what the slot does, never instantly refreshes it.
- Form swap is fast with a short lockout (**0.8–1.5 s** starting range)
  against accidental/degenerate swapping.
- Ultimate energy is shared across forms.
- A small swap bonus may reward intentional switching; it must never be
  required for basic viability. **Viable without swapping, advantageous
  with it** — forced swapping is a chore, rewarded swapping is expression.

Alternative (independent cooldowns + 2.5–4 s swap cooldown + post-swap
penalty) preserves nine cooldowns but makes touch rotation-tracking
harder. Shared slots are cleaner on mobile; whichever is chosen is a
Lead B design decision recorded in `07`, and telemetry interpretation
(§10) must state the model.

### 5.3 Limiters — assign each verb its own [P]

| Limiter | Best for | Decision it creates | Failure mode |
|---|---|---|---|
| Cooldown | Rotation skills, predictable boss windows | Use now or save for the opening? | Press-on-cooldown; empty downtime |
| Energy | Ultimate, powerful optional skills | Spend now or bank for bigger? | Hoarding; opaque generation; snowball |
| Charges | Dash, defensive/mobility tools | Spend one, keep one for danger? | Banking trivialises hard moments; UI must be clear |
| Health cost | Ultimate enhancement | Trade future safety for present power? | Free at 1 HP; discourages use when losing (§5.5) |
| Commitment | Heavy/Scythe attacks | Is this opening long enough? | Feels unresponsive if recovery is long |
| Condition/uptime | Break punish, marked target | Can I create and exploit the state? | Tooltip power that never occurs |

Starting allocation **[P]** (tune with `25` frame data): basics free and
the primary energy generator; Skill 1 short cooldown **4–6 s** (reliable
form expression); Skill 2 **8–12 s** (utility/break/mobility/AoE);
Skill 3 **14–20 s** (form-defining); dash **2 charges**, sequential
refill; ultimate = shared energy + self-damage + minimum internal
cooldown; healing = flask charges refilled at sanctuary, not a cooldown
skill. Passive cooldown reduction capped at **20–25%** total; active
refunds capped per second and never refunding their own generator
indefinitely **[S pattern, Dead Cells]**.

### 5.4 Weakness/resistance multipliers — 1.35 / 0.65 is a major counter

Arithmetic first **[P analysis]**: weakness 1.35× vs resisted 0.65× is a
**2.08× swing** between right and wrong choice; resisted TTK is ~54%
longer than neutral, weakness TTK ~26% shorter. Stacked with break
vulnerability, crit, ultimate enhancement, and status vulnerability, it
becomes a build/encounter gate.

Rules **[P]**:

- **1.35 / 0.65 only for a clearly communicated major weakness/
  resistance**, never the default for every enemy.
- Ordinary preference: weakness **1.15–1.25×**, resistance **0.80–0.90×**.
- Major shield/core/break interaction may raise **break damage**
  1.5–2.0× while HP damage stays 1.15–1.35× — the counter opens play
  (§4.5) instead of only shortening the bar.
- Cap combined vulnerability (weakness + break + status) at roughly
  **1.75–2.0×** before crit/ultimate, unless the encounter is explicitly
  a short punish phase. Never let form counter + element + broken state
  + ultimate + status + crit all stack uncapped on one hit.
- Resistance must not reduce HP damage, break, **and** status all at
  once; the "wrong" form still builds break or applies a reduced status,
  or it feels completely shut out.
- Rotate which form is favoured across enemy families; mixed groups
  carry conflicting incentives. One form is never the universal answer.
- **Double-counter ban:** if forms are the counter system, do not add a
  second mandatory elemental counter on top. Form = range/shape/speed/
  break; weakness = which skill type/status works best; any form can
  solve the encounter.

### 5.5 Ultimate economy and the 1 HP exploit

Locked: ultimate enhances the form, damages Elyra, never below 1 HP
**[L]**. Main exploit: at 1 HP the health cost is zero, so optimal play
can become deliberately dropping to low HP → free ultimate → heal/finish
→ repeat. Second exploit: ultimate at full HP → immediate heal turns
self-damage into a flask tax.

Controls **[P]** (mechanism is Lead B's call in `07`; Balance Designer
supplies the expected-value table and the gate):

- Cost as **% of maximum HP** (starting test range **10–15%**), never %
  of current HP, which gets cheaper as HP falls.
- Track **HP actually paid**. If little/nothing was paid, scale ultimate
  power/duration (e.g. 60% at zero paid → 100% at full cost) **or**
  convert unpaid cost to visible healing debt (grey HP-bar segment).
  Either preserves the 1 HP floor and comeback use while removing the
  free full-power ultimate.
- Self-damage generates no ultimate energy, triggers no "on taking
  damage" bonuses, and is not Rally-recoverable unless explicitly
  designed and taught.
- Energy sources: dealing damage and breaking enemies (primary);
  dash-through/counter (secondary); damage taken zero or small+capped;
  nothing from invulnerable phase-transition bosses, scenery, or
  infinitely respawning adds.
- Starting cadence: one ultimate per **45–75 s** of active combat
  (~once per major encounter phase; 2–4 in a 3-minute boss), minimum
  ultimate cooldown **20–30 s** against add-farming, ultimate damage
  **15–25%** of total boss damage for an average clear (>35% = rest of
  kit underpowered or ultimate too frequent).
- Report ultimate value as damage/control gained **per HP paid** at
  100% / 50% / 25% / 1 HP. Track HP before/after, HP paid, death within
  5 s after cast, time at 1 HP, casts per boss phase, phase-skip events.
- Boss phase protection: one ultimate must not skip an entire 66%/33%
  phase at on-band level. If a threshold is crossed mid-ultimate, the
  phase triggers and remaining duration continues, or damage caps
  briefly during transition — but never long invulnerability that wastes
  a self-damaging ultimate; pause duration or refund part of the cost.

### 5.6 Dash, control/status, healing — balance axes (detail in 07/25/34)

Starting targets **[P]**, all subordinate to locked telegraph/cap/buffer
contracts:

- **Dash:** duration 0.22–0.28 s, i-frames 0.16–0.20 s (~60–75%),
  vulnerable recovery 0.06–0.12 s, 2 charges refilling 1.6–2.2 s each
  sequentially; direction = stick, else facing/soft-aim; cancels basic
  recovery, not every heavy recovery, or commitment disappears. One dash
  escapes one telegraph, not the arena; two dashes escape a bad
  double-telegraph and leave Elyra open to the third. Measure dash by
  outcome: avoided / repositioned / travelled / accidental / into damage.
- **Crowd control diminishing returns** (same enemy): 100% → 50% → 25% →
  immune 8–12 s. Bosses/elites: immune to ordinary stun/root/pull
  displacement, control converts to **break gauge** instead — CC skills
  never become dead buttons. Slow capped ~30% move / 20% attack speed,
  strongest source only; vulnerability +15–20%, strongest only; DoT
  contribution capped ~20–30% of sustained DPS unless it is the form's
  identity; status application internal cooldown **0.5–1.0 s per enemy
  per status** so hit rate ≠ application rate **[S pattern, Genshin]**.
- **Enemy control on Elyra:** no hard stun in normal combat; slow/
  displacement/brief lockout/telegraphed root with dash escape; never
  root/slow + 3 telegraphs with no escapable gap; post-hit
  invulnerability ~0.6–1.0 s against multi-enemy instant deletion.
- **Healing/attrition:** flask 2–3 charges in Chapter 1, 35–45% max HP
  each, 0.8–1.2 s use, movable at reduced speed or dash-cancellable
  (early cancel = partial heal or refund + lockout, never silent full
  consumption for zero healing); refilled at sanctuary. A normal
  sanctuary-to-sanctuary route consumes 0–2 charges for an average
  player. Returning after every encounter = healing too scarce or travel
  too safe/profitable; ignoring sanctuaries = healing too plentiful or
  damage too low. Enemy health drops, if any, are capped per encounter —
  no infinite sustain.

### 5.7 Encounter and boss budgets

Enemy count is a ceiling, not a budget **[L caps; P method]**. Budget
each encounter as a vector: Σ enemy EHP, Σ landed-DPS potential,
telegraph-overlap seconds, space denial, reward EV, expected clear
time, expected HP cost, death probability by skill tier. Two 6-enemy
encounters can differ 3× in budget by mix/spacing/telegraph sync.

Threat points **[P starting values]**: weak chaser 1, fast harasser 2,
ranged 2, charger/heavy 3, support 3, elite 4–5; Chapter 1 encounter
budget ~6–10 points by arena/progression. Composition guardrails **[P]**:
≤2 ranged, ≤1 support (unless the fight is about target priority), ≤2
chargers with overlapping telegraphs; support output capped/interruptible
so it never sustains an elite indefinitely; reinforcements spawn when
active budget drops, never instantly refill to six; telegraph coverage
of escape routes is budgeted separately from enemy count.

Every role needs **≥2 answers** (ranged: dash approach / pull /
projectile cut / cover; shield: break / flank / pull / ultimate;
support: burst / interrupt / pull / status; harasser: AoE / slow /
counter / dash; charger: dash through / break / bait into terrain). If
only one form answers a common role, that form is mandatory — FAIL.

Boss coherence **[P]** (patterns/phases in `18`, TTK in `34`): each form
can clear without swapping at on-band level; clear-time spread within
~±15% at comparable skill; no form takes <half another's damage while
also clearing faster; each phase (100–66 / 66–33 / 33–0) contains a
punish window fit for Skill 3 or partial ultimate, a mobility mechanic,
an AoE/target-switch mechanic if adds appear, and a break opportunity
(break window starting range 3–5 s); adds count toward the 6/3 caps;
boss HP is never balanced around perfect ultimate use — average players
waste/delay ultimates because of self-damage, and that is correct play
to price in.

## 6. Progression, pacing, and reward balance

Detail owners: `19` (curves/faucets/sinks), `21` (regions), `34`
(bands as challenge). This section is the cross-check.

### 6.1 Three tracks, designed gap, sawtooth

- **[S]** Split progression into **Power** (numbers), **Access** (new
  verbs/spaces), **Identity** (build choices with opportunity cost).
  Most indie progression is ~90% Power because it is easiest to table;
  budget Access/Identity independently. Working cadence: one new toy per
  session, introduce → complicate → combine → retire.
- **[S]** The XP curve's real job is **time between rewards**: choose
  intervals first, solve for XP; total XP to max ÷ measured XP/min must
  land inside target playtime; no single level a multiple of the average
  cost. (Method detail in `19`.)
- **[S]** Felt challenge ≈ difficulty ÷ power, target near but slightly
  below 1; if power grows ~8%/level, enemies must grow exponentially or
  fights trivialise in ~10 levels; full 1:1 scaling keeps the ratio flat
  forever and levelling feels pointless. The fix is **banded scaling /
  authored zones**: inside a zone power outpaces difficulty (hard on
  arrival, easy at end), next zone resets difficulty ahead — a sawtooth.
  Bounded hybrid scaling with some deliberately over/under-levelled
  places is the recommended open-world form (also `34` §8).
- **[P]** Per chapter, author a **three-curve budget by session-beat**
  before numbers: Access granted, Identity choice, Power granted (%). A
  beat granting only Power is a pacing debt. Cap 50 **[L]** spans the
  whole game; define entry/expected/soft-ceiling level band per
  chapter/region; **main-quest XP alone reaches band minimum** (the
  anti-grind guarantee), side content moves toward band maximum and is
  never required. Horizontal unlocks (skills, counters, identity) carry
  late progression more than raw % damage, or cap-50 growth forces
  exponential enemy HP and TTK bloat in mobile sessions.
- **[P]** Simulate the sawtooth: plot player power (level + crystal
  build) vs content difficulty and the ratio across Chapter 1; require
  oscillation — spike at boss phases, dip after unlock — not a trend.
  Deliberate walls are allowed only if chosen and signposted in fiction.

### 6.2 Reward cadence and currency roles

Starting cadence targets **[P, playtest to falsify]**:

| Layer | Chapter 1 target | Note |
|---|---|---|
| Micro | XP/coin/crystal feedback most encounters | No empty fights; every fight pays something legible |
| Meso | Meaningful choice/unlock every ~15–30 min session | Skill, crystal node, sanctuary, shortcut, lore beat with mechanical consequence |
| Macro | Form/ultimate/story power beat per chapter segment | Access, not +5% |
| Level-up | Frequent early, stretching later, never >1 session without payoff | Solve XP from desired minutes/level at measured XP/min per persona |

Currency roles must stay distinct (`19` owns values): **XP** = time/
level pacing, **crystal** = scarce identity/power choice (authored,
mostly non-farmable), **coin** = consumable/convenience sink pressure.
If all three farm from the same respawning pack, they collapse into one
currency with three icons. **[S]** Sources without sinks inflate; sinks
without sources soft-lock; a converter strictly better in all states is
a dead option — table every resource × sources/sinks/converters/caps.
Wallet simulation shows balances at chapter beats for rusher / explorer /
farmer personas: nobody unable to afford the intended sink, farmer
unable to buy out future chapters.

### 6.3 Degenerate-loop audit — run every balance pass [P]

1. **Sanctuary farm:** rest/respawn respawns a pack near a sanctuary →
   best reward/minute in the region? Measure return-per-minute of
   *every* repeatable loop; the best loop must not beat the intended
   progression loop by a wide margin and must decay (diminishing XP
   below band, crystal never from respawns, coin bounded by sink
   relevance).
2. **Ultimate at 1 HP:** value per HP actually paid at 100/50/10% HP
   (§5.5); deliberate self-damage and low-HP camping audited by greedy
   bot + expert playtest.
3. **Form dominance:** one form best DPS + safety + AoE + boss damage →
   situational-optimality matrix must show each form winning some
   archetypes, losing others (§5.1).
4. **Kite/turtle:** max-range safe poke with no clock pressure.
   Telegraphs ≥0.45 s **[L]** must not make passive play optimal;
   aggression funds resources (energy/charge) that safety cannot cash.
5. **Converter arbitrage:** coin→item→sell, crystal refund/rebuy,
   respec-then-farm. Any converter cycle with net positive return = P0
   exploit.
6. **Overlevel trivialisation / underlevel wall:** farmer bursts through
   66/33 phases; rusher hits a wall whose only catch-up is grind. Both
   are pacing failures of opposite sign.
7. **Difficulty-switch farming:** farm easy, claim/spend hard (§6.5
   prevents it by design).
8. **Dead content (mirror hunt):** resource with no use, harder monster
   rewarding less, unlock arriving after it stops mattering, skill never
   worth its slot.

Test question for every loop **[S]**: "If a rational player discovers
this, is there any reason to do anything else?" Fix strategies that
collapse choice; do not punish optimisation itself.

### 6.4 Respec and catch-up [P]

- **[S]** Shipped spectrum: cheap flat respec (weight without trap),
  finite gated respec items (deliberate), free-early/scaling-cost.
  Purpose: fix mistakes, adapt, experiment without restarting.
- **[P]** Eclipsia: **respec at sanctuary, cheap-to-free for crystal
  allocation, never farm-gated** — no gear and three forms means build
  identity *is* crystal/form investment; punishing respec punishes
  experimenting with the core fantasy. Flat coin at most, first respec
  free, **free respec/refund after any balance patch that nerfs a
  form/skill** (§12). No respec in combat (per-phase build swapping
  collapses identity); sanctuary-only preserves commitment per expedition.
- **Catch-up** is for under-band/returning players, not parity: main-
  quest XP floor to band minimum; transparent XP multiplier below region
  band, diminishing above (shown in UI — not hidden DDA, `34` §5); a
  newly unlocked form starts viable (baseline nodes or shared level
  scaling), never a level-1 grind tax; soft caps on stacked crystal
  stats so single-stat builds cannot degenerate and all three forms'
  identity choices stay live.

### 6.5 Difficulty presets interaction (values in 34)

- **[S]** Transparent adaptation precedents: Hades God Mode (opt-in,
  numbers shown, patterns unchanged), Celeste Assist Mode (granular
  switches). **[P]** Presets/assists are explicit, described, changeable
  at sanctuary/settings, never secret — any adaptive help is opt-in with
  visible numbers or it violates the no-hidden-DDA lock (`34`).
- **[P] Presets never change XP/crystal/coin rates.** Easier = less
  reward punishes story players and creates switch-farming; harder =
  more reward makes hard the farm mode. Same rewards, different
  challenge; recognition (cosmetic/achievement) only.
- Balance on **Standard first**; Story/Eclipse are multipliers +
  composition tweaks inside the locked caps, validated by the same
  TTK/death simulations — not separately authored games. Telemetry always
  segments by preset/assist or balance data is uninterpretable.

## 7. Math methods

### 7.1 Derive backwards from target experience

Do not start "Sword does 37 damage." Start: target TTK band per enemy
role at on-band level (`34`), hits-to-die for Elyra, encounter
duration/HP cost, time-to-next-level/crystal. Derive HP/damage/
cooldowns. **Bands, not points** — uptime, misses, dashing, auto-aim,
and overlap vary. **[Synthesis]**

### 7.2 Core formulas

```
Expected value:    EV = Σ p(outcome) × value(outcome)
At-least-once:     P = 1 − (1−p)^n
Raw DPS:           damage_per_hit × hits_per_second
Effective DPS:     raw DPS × hit_rate × uptime × targets_hit_factor
                   × (1 + crit_chance×(crit_mult−1)) × mitigation_factor
Effective HP:      EHP = HP / (1 − damage_reduction)        [% mitigation]
Continuous TTK:    target_EHP / effective_DPS
Hits-to-kill:      HTK = ceil(target_HP / damage_after_mitigation_per_hit)
Discrete TTK:      (HTK−1)/landed_hits_per_second + first_hit_delay
Time-to-die:       Elyra_EHP / enemy_effective_DPS_vs_Elyra
Reward rate:       EV(reward) / (clear_time + travel + expected_death_cost)
```

Corrections that decide real balance **[Synthesis]**:

- **Uptime is the hidden multiplier.** Sheet DPS assumes attacking 100%
  of the fight; real play dashes, repositions, waits out telegraphs,
  swaps, recovers. At 50% uptime, real TTK doubles. Measure uptime per
  form; never compare Scythe AoE and Dual Blades on single-target dummy
  DPS alone.
- **Targets-hit factor:** report single-target DPS *and* pack DPS at
  2/3/6 enemies (locked max 6), overlap assumptions stated.
- **Overkill waste:** final-hit excess is wasted; slow big hits waste
  more against low-HP fodder.
- **Enemy DPS vs Elyra** is landed DPS, not sheet DPS: telegraphs, the
  3-telegraph cap, dash, spacing, and AI attack tokens (`17`) decide
  it. Report **HP cost per encounter** and **hits taken per clear**
  alongside time-to-die.
- **Variance, not just EV:** equal-EV reliable vs swingy — swingy needs
  higher EV or a distinct job and must not decide boss clears by luck.
  Many small chances beat few high-stakes chances when skill must
  dominate **[S, Adams tradition]**.
- **Conditional power is priced by uptime** **[S, Dead Cells]**: double
  damage vs broken enemies is balanced by break frequency × window
  length, not by tooltip.

### 7.3 Breakpoints — where smooth math lies

HTK is discrete: damage increases do nothing until they cross
`ceil(HP/damage)`, then TTK drops by a whole attack interval **[S]**.
The model must show, per form/skill vs each enemy role at band entry/
mid/exit: HTK and discrete+continuous TTK; Elyra hits-to-die per attack
type; boss damage-to-66%/33% and whether one combo/ultimate skips a
phase mechanic; the exact level where HTK drops — a level that flips no
HTK/TTK/HP-cost anywhere feels dead even if % DPS rose.

**Gate [P]: no silent breakpoint crossing.** Every buff/nerf report
lists which HTK / hits-to-die / phase thresholds flip, for which bands.

### 7.4 Curves, diminishing returns, stacking

Choose formula *shape* before values **[Synthesis]**: linear (readable,
inside a band), polynomial `a·level^b, b≈1.5` (XP-cost staple),
exponential (harsh for a cap-50 main curve — walls, huge numbers),
asymptotic `reduction = stat/(stat+K)` (note EHP then grows linearly;
% diminishes, EHP per point does not). Multiplicative stacking
(×1.5³) explodes; additive buckets (1+0.5+0.5+0.5) are controllable —
reserve true multipliers for few loud effects (ultimate). Flat
subtraction (`damage−defense`) is hostage to incoming hit size: OP vs
fodder, useless vs boss; avoid as sole mitigation across levels 1–50.

**Whole-game curve audit [P]:** one chart, levels 1–50 / regions in
main-quest order — player effective DPS, Elyra EHP, enemy EHP, enemy
landed DPS, XP/min, crystal/min, coin/min — normalised to Chapter 1
entry = 1.0. Coherence = ratios stay in band while absolutes grow.
Flag player DPS outgrowing enemy EHP for >1 region (trivialisation),
lagging (sponge/wall), or reward/min growing while costs do not
(inflation). **Power creep** counter: per-chapter power budget,
sidegrades/new axes over vertical upgrades, buff floor over raise
ceiling; with no gear and fixed forms, creep concentrates in new
skills, crystal tiers, and enemy-HP inflation "keeping up."

### 7.5 Total cost and the numéraire

**[S]** Transitive balance converts costs/benefits to one numéraire,
aiming costs ≈ benefits; choice itself has a price (price an X-or-Y
option at its best branch); situational/shadow costs include sunk
prerequisites and foreclosed actions (Schreiber).

```
total_cost = resource cost (cooldown, crystal, coin, XP time)
           + time cost (startup+recovery+travel+run-back, seconds)
           + risk cost (expected HP loss = P(hit)×damage; self-damage)
           + opportunity cost (form/skill/route not taken; dash/ult unavailable)
           + shadow cost (switch lock, positioning, auto-aim risk, touch difficulty)
```

Numéraire: **seconds** (best for action coherence), HP, or % of
encounter budget. Compare skills as DPS *and* HP-cost-per-clear.
Encounter budget vector (§5.7) is checked against locked caps; boss
budget splits by phase — time, HP cost, ultimate availability, whether
transition resets/creates resources.

## 8. Data governance — one source of truth for agents

**[S]** Balance/economy designers maintain models/sheets/simulations deep
enough to predict a change before it ships, with configuration standards
and repeatable tuning processes (studio job specs, §16); Godot Resources
separate data from logic, CSV suits bulk records, JSON suits tool
exchange; fail-fast load-time schema/cross-reference validation with
file/entry/field diagnostics and automated DPS/TTK/economy probes catch
broken pacing before playtest.

**[P] Eclipsia rules — critical because agents rotate with no shared
memory:**

1. **One canonical, version-controlled table set in the repo**
   (CSV/JSON + schema): player curve, XP curve, forms/skills/ultimates,
   enemies, encounters, rewards, prices/sinks, region bands, preset
   multipliers. Godot `.tres`/resources are **generated** from it. A
   spreadsheet is a generated view/model reconciled to it — never a
   second hand-edited truth. Hand-editing both sheet and `.tres` is a
   governance failure.
2. **No magic numbers in GDScript** for balance values; code reads the
   registry. Exceptions need Balance Designer + Lead B sign-off recorded
   in the table changelog.
3. **Validation on every change (fail-fast, headless):** schema/types,
   ranges, NaN/negative, foreign keys (enemy→abilities/rewards,
   encounter→region band), monotonic XP/power curves, weights >0,
   unlock reachability/no cycles, locked caps (≤6 enemies, ≤3
   telegraphs, telegraph ≥0.45 s, ultimate 1 HP floor logic), boss
   thresholds 66/33 present.
4. **Golden tests:** deterministic seeded snapshots — TTK matrix,
   XP-to-cap per persona, wallet at chapter beats, form-dominance
   matrix, best farm-loop return/minute. Diff beyond agreed tolerance
   blocks integration until Balance Designer explains and independent QC
   (Lead E) approves the new golden. **The agent that changed a number
   never approves its own golden update.**
5. **Change packet per tuning ticket:** hypothesis, old→new diff,
   simulation before/after, affected encounters, breakpoint flips,
   risk, rollback value.
6. **IDs stable forever;** renaming an ID is a migration. Deprecated
   rows are marked, not deleted, while saves may reference them.
7. **Model structure:** one row per thing, one column per stat, unit in
   every header (dmg/hit, hits/s, s, HP, %); inputs / formulas /
   assumptions visually distinct; dummy DPS and effective DPS are
   separate columns with uptime/hit-rate/targets assumptions shown;
   outlier flags (>X% off cost curve, HTK flip, reward/min outlier) are
   investigation triggers, not auto-nerfs. Few hand-tuned **anchors**
   (Chapter 1 entry Elyra, reference enemy roles, target bands); the
   rest derives by curve, so an anchor change re-derives visibly.

## 9. Simulation and sensitivity analysis

**[S]** When interactions exceed closed-form math, simulate thousands of
seeded runs and read the **distribution** (median, p10/p90, tails), not
the mean — balance bugs live in the tail; bots are a flashlight, not an
oracle. Monte Carlo answers multi-step probability/distribution
questions averages cannot. Source-extracted simulation principle: no
hand-copied numbers in the sim — parse the canonical tables/resources at
startup so designer edits are reflected; calibrate the abstract sim
against headless engine "golden cells" before sign-off; report verdicts
with confidence intervals. **Use simulation to rule things out,
playtesting to rule things in.**

### 9.1 Three layers, cheapest first [P]

1. **Analytical:** TTK / hits-to-kill / EHP / DPS-per-cost matrix —
   3 forms × skills/ultimate × enemy archetypes × level band × preset.
   Flags dominance and TTK outliers instantly.
2. **Monte Carlo abstract combat + economy:** personas (story rusher,
   explorer, farmer, low-skill, high-skill) × seeded runs; distributions
   (p10/p50/p90) for time-to-level, wallet at beats, deaths/encounter,
   boss phase reach, ultimate usage, form time/damage share. Bot policies
   include a **greedy/cheese policy** (optimal form/skill/ultimate,
   low-HP ultimate line, best farm loop) and a random floor: if greedy
   finds a dominant line, humans will; if random ≈ greedy, decisions do
   not matter. Include a touch-input error model (reaction-time
   distribution, auto-aim target error, buffer use).
3. **Headless Blazium calibration:** golden encounters run in-engine to
   verify the abstract sim is not lying about telegraphs, movement, AI.
   Abstract DPS ≠ shipped balance without this; device proof remains a
   Neonyne gate.

### 9.2 Simulation discipline [S/P]

- Deterministic from seed; same seed + config twice = identical log
  (CI test). Tune on seed set A, confirm on held-out set B.
- Report n and confidence interval. Clear-rate near 50%: 95% CI
  half-width ≈ `1.96√(p(1−p)/n)` — n=100 → ±10 pts, 400 → ±5,
  1000 → ±3.1. Small-n "balance" is noise.
- One primary metric + hypothesis written before the run; other metrics
  are exploratory (multiple-comparison false alarms).
- Calibrate bot reaction/uptime/error against playtest telemetry; when
  sim and telemetry disagree, fix the model before tuning the game.

### 9.3 Sensitivity analysis [P]

For each major parameter (form damage, skill cooldown, ultimate
self-damage, enemy HP/damage, XP/crystal reward, band scaling): sweep
−20/−10/−5/0/+5/+10/+20%; record TTK/HTK flips, death%, HP cost,
reward/min, time-to-level; **tornado-rank** by outcome swing — largest
swing gets tightest control/review, low-sensitivity knobs are safe
flavour. Small input → large outcome jump = breakpoint, phase-skip, or
degenerate threshold: move design away from the cliff or make it
intentional/readable (level-up HTK drop). Pairwise sweeps for known
interactions: damage×cooldown, ultimate damage×self-damage, enemy
count×telegraph overlap, reward×clear time, auto-aim×AoE size. Good
tuning sits on a **broad plateau**, not a knife-edge optimum that only
works at exact level/skill/input.

## 10. Telemetry, playtest metrics, and interpretation traps

Evidence hierarchy **[Synthesis]**: live telemetry > observed playtest >
simulation > spreadsheet > intuition — each answers a different
question (math = what the system does, sim = distribution under assumed
behaviour, playtest = why/feels, telemetry = how often/for whom).
Numbers tell what; observation tells why.

**[S] Slay the Spire lesson** (Giovannetti, GDC 2019): balance = every
card/relic/monster has a place, not equal strength; run-summary metrics
+ high-volume feedback; **data can lie** — a card looked overpowered
because it appeared late in already-won runs; difficulty tiers cohort
metrics by skill; watching play reveals boring optimal loops metrics
miss. Eclipsia analogue: condition every metric on context (band,
preset/assist, encounter, form availability, entry HP, attempt number).
Scythe used in easy packs will look OP; Sword used on bosses will look
weak — raw form win-rate without context is the Madness trap.

### 10.1 Minimum event set [P] (schema detail in 23)

Local-first, opt-in, minimised, no account; same schema in playtest
builds (local log export) and live so data are comparable. Context on
every event: `balance_version`, build, chapter/region, level, form,
preset/assist flags. Events: session start/end; sanctuary reached;
quest start/complete; encounter start/win/death/flee (composition,
duration, HP left, ultimate used, damage taken by source); boss phase
reached (66/33); level-up (time since last); crystal/coin earn/spend by
source/sink; respec; form/skill usage; difficulty change; tutorial step.
Funnels: install → first control → first fight → first sanctuary →
first form unlock → Chapter 1 boss attempt → Chapter 1 complete, drop-off
segmented by preset. Privacy: opt-in, declared in Play Data Safety,
deletable (`35`/`38`); balance never justifies tracking identity/location.

### 10.2 Metrics that mean something [P]

Per encounter/boss, by band × preset × skill cohort: clear%, death%,
median + p90 clear time, median HP cost, hits taken, form/skill damage
share, ultimate casts + HP paid + HP at cast, quit%. Per form/skill:
usage share **conditioned on encounter archetype**, damage share,
clear% and HP cost when primary form — never raw global usage alone.
Per route/region: entry level vs band, reward/min, deaths/min,
time-to-next-gate. Funnel drop-off spikes locate walls/confusion.

**Red flags:** skill cast rate near 0 or always on cooldown; ultimate
cast overwhelmingly at 1 HP; one farm route best in all currencies;
deaths concentrated in one overlapping-telegraph combo; p90 clear time
≫ median (variance/input problem); expert ≈ novice clear% (skill does
not matter) or novice 0% / expert 100% with no middle (binary wall).

### 10.3 Dominance detection — pick rate is not enough

Form switching means measuring **exposure and contribution**: form time
share, damage share, basic-vs-skill damage share, casts/min, hit/whiff
rate, damage per cast, break/min, energy/min, damage taken and deaths
per form, death within 2 s after a skill/ultimate, boss attempts/clears/
clear time by majority form, HP/flasks remaining, swaps per encounter,
time at low/1 HP, ultimate HP paid by phase — all with encounter type,
composition, band, level, and device/frame-rate context.

| Pattern | Likely meaning | First investigation |
|---|---|---|
| High use + high success | Probably dominant | Safety, AoE, break, energy — not only DPS |
| High use + low success | Popular / easy / newly unlocked | Tutorial order, visual appeal, execution difficulty |
| Low use + high success | Specialist / counter-pick | Expert-only or enemy-specific success? |
| Low use + low success | Weak, unclear, or uncomfortable | Hitbox, animation, button placement, feedback — before buffing damage |
| High damage share + low time share | Burst/ultimate dumping | Cooldown independence, swap behaviour |
| Low damage share + high time share | Filler form / weak skills | Are basics carrying the form? |
| High clear rate + long clear time | Safe but slow | Acceptable if another form is fast but risky |
| Low clear rate + fast successful clears | High execution ceiling | Novice vs expert segmentation |

Pitfalls: unlock-order and novelty bias; encounter forcing (many shielded
enemies inflates Sword); skill segmentation (averaging hides both
cohorts); survivorship (abandoned forms stop generating failure data);
Simpson's paradox (form used in harder regions looks weaker); soft-aim
bias (wide AoE/homing benefits); frame-rate/input bias (low-FPS devices
penalise fast forms and precise dash); build confounding (crystal
passives, not base form); small samples (rate near 50%: n=100 → ±9.8
pts, 400 → ±4.9, 1000 → ±3.1, 2500 → ±2.0); single-player win rate is
not 50% — target is a designed clear rate per encounter/cohort; damage
share is not value (pull/interrupt/break may decide the fight).

**Decision rule [P]:** never buff/nerf from one metric. Require ≥3
signals — e.g. form time share >55% in mixed encounters, clear time
≥15% faster than median, damage taken no higher than median, persisting
across ≥2 compositions and ≥2 skill segments — then change **one major
lever** first (cooldown, energy, break, AoE cap, recovery, or damage).

Small playtests find *existence* of problems (confusion, cheese,
unreadable telegraph), not population rates. Never quote % from n=5 as
balance proof; always state n, preset/assist state, band, build, device.

### 10.4 A/B limits in single-player [S/P]

**[S]** Game A/B is bounded by concurrent players; small heterogeneous
cohorts make significance hard; detecting a 2% lift needs ~45,000/arm,
a 25% difficulty change ~300/arm; a flat result at low power means "no
evidence," not "no difference"; sometimes the correct answer is do not
test. **[P]** Eclipsia likely never has traffic for small-effect A/B, and
story content cannot be A/B'd without contamination/spoilers. Evidence
ladder instead: simulation → segmented internal playtest → closed-beta
funnel → live telemetry with pre-registered guardrails → sequential
patch with rollback criteria. True A/B only for large-effect, reversible,
non-narrative questions (tutorial step, preset default) with a power
calculation *before* running. Never A/B difficulty secretly — violates
no-hidden-DDA (`34`).

## 11. Tuning workflow (per change)

1. **Problem brief:** observed metric + cohort + context. Classify:
   measured imbalance, perception/information problem, bug, or
   input/performance artefact. Diagnose the layer first — information,
   execution, math, or pacing. (Unreadable telegraph "fixed" by lowering
   damage still feels unfair; sponge enemy "fixed" with hit-stop is
   still slow.)
2. **Hypothesis:** knob, change, predicted metric move, predicted
   breakpoint flips, predicted side-effects traced through dependencies
   (damage → TTK → reward/min → level at gate → boss phase timing →
   pacing).
3. **Smallest lever first:** cost/cooldown/recovery/range/telegraph
   clarity before raw damage/HP; one variable per experiment where
   possible; single-digit-% numeric changes unless a breakpoint crossing
   is the explicit intent **[S pattern, live-service patch craft]**.
4. **Model → sim → playtest:** table prediction (§7–8), seeded sim A/B
   on identical seeds (§9), human playtest on device for feel/readability
   (editor/mouse tuning is NOT RUN for mobile balance — touch latency,
   thumb occlusion, and the 200 ms buffer are part of reaction windows).
5. **Regression suite:** anchor encounters (Chapter 1 Briarford set),
   boss phases, farm routes, ultimate-at-1HP line, over/under-level
   routes — all must stay in band; golden tests updated only with
   independent QC approval (§8).
6. **Changelog:** rationale before numbers, old→new values, expected
   effect, metric to watch, keep/revert decision and check date. No
   stealth balance changes. Reverted changes stay logged so they are not
   re-tried by amnesia.
7. **Freeze windows:** no balance changes during chapter acceptance
   playtest except blocker fixes, or results are uninterpretable.

Cadence **[P]**: tuning pass per encounter when built, per chapter when
assembled, and after any `19` power-curve change (player DPS/HP change
invalidates every TTK until re-checked) or `07`/`25` timing change
(uptime/cooldown change invalidates effective DPS).

## 12. Balance patches, versioning, and trust

- **[S]** Riot balance framework: monitor over/underperformance across
  skill groups; overperforming in *any* group → nerf candidate,
  underperforming in *all* → buff candidate; consistent measurable
  definitions reduce subjective bias. Patch-note craft: rationale before
  numbers, specific old→new, predictable cadence, digestible scope.
- **[P]** `balance_version` (e.g. `bal-2026.12.1`) embedded in save,
  telemetry, sim reports, and patch notes; named separately from game
  version. Every entry: **what (old→new), why (data/observation),
  expected effect, what will be watched, save/build impact**.
- **Save trust:** existing builds remain legal; removed/heavily nerfed
  node/skill → auto-refund + free respec; never strand a mid-chapter
  save under-band by patch.
- **Cadence:** batched with chapter/content releases; hotfix only for
  exploits/soft-locks. Slower than live-service, higher trust stakes —
  players bought a story game, not a meta.
- **No remote-config dependency** for an offline-capable story game
  unless Neonyne explicitly approves an online requirement. Tuning ships
  in versioned patches; hot-reload tuning is a development tool. If
  remote config is ever added: signed, versioned, default-safe offline,
  visible `balance_version`, never changes a fight mid-encounter.

## 13. Checklists

**Per form/skill/ultimate:**
- [ ] Named job, best situation, worst situation, counter-situation
- [ ] Budget scored (§5.1); ≥4 above-average axes priced
- [ ] Limiter assigned (§5.3); conditional power priced by uptime
- [ ] Effective DPS (uptime/hit-rate/targets stated), not dummy DPS
- [ ] Breakpoint flips listed vs each enemy role, band entry/mid/exit
- [ ] Ultimate: value per HP paid at 100/50/25/1 HP (§5.5)

**Per encounter/boss:**
- [ ] Budget vector + threat points; locked caps ≤6 / ≤3 / ≥0.45 s **[L]**
- [ ] Every role has ≥2 answers; no mandatory form
- [ ] TTK/HP-cost/death% inside `34` bands per cohort and preset
- [ ] Reward EV and reward/min vs alternatives; farm-loop check
- [ ] Boss: per-phase budget, phase-skip test, adds inside caps

**Per progression/reward change:**
- [ ] Three-curve budget (Power/Access/Identity) for the beat
- [ ] Persona wallets (rusher/explorer/farmer) solvent at chapter beats
- [ ] Main-quest-only route reaches band minimum without grind
- [ ] Positive loop brake + negative loop recovery named; no deadlock
- [ ] Preset reward rates unchanged (§6.5)

**Per tuning change:**
- [ ] Change packet (§8.5): hypothesis, diff, sim before/after, flips,
      affected encounters, risk, rollback
- [ ] Validation + golden tests pass or diff explained + QC-approved
- [ ] Played on device; n, preset/assist, band, build reported
- [ ] Changelog rationale + keep/revert metric and date

## 14. QC gates

Verdicts only **PASS / FAIL / NOT RUN / BLOCKED**, with build, device,
preset/assist state, band, and n as evidence. Maker never self-QCs;
Balance Designer proposes, Lead E verifies (§8, role 18 §7).

| Gate | PASS requires | FAIL examples |
|---|---|---|
| B1 Option viability | Every form/skill/ultimate has job/best/worst/counter; none wins DPS + safety + cost + reward/min across archetypes; greedy/cheese bot + expert playtest cannot clear anchors with one line without material HP/time penalty | Dominant form; chaff skill; cost-curve outlier with no written reason |
| B2 Encounter coherence | Anchor TTK/HTK, HP cost, death%, clear time median/p90 in band for novice/median/expert at band entry/mid/exit; locked contracts verified in build; top death causes are readable single decisions | Overlap/auto-aim/input deaths; phase skipped by one combo at on-band level |
| B3 Progression/economy coherence | Rusher/explorer/farmer/main-only sims arrive at each gate in band; no route dominates all currencies/min; over-level detour and under-level rush both playable/readable; loops braked, no deadlock | Mandatory grind; sanctuary farm best in region; converter arbitrage |
| B4 Ultimate risk/reward | Value per HP paid reported at 100/50/25/1 HP; low-HP line tested by greedy bot + expert; staying at low HP is intended+priced+readable or not optimal | Free full-power ultimate at 1 HP; nobody presses ultimate / every fight requires it |
| B5 Data governance | Canonical tables only; validation passes; no magic numbers; IDs stable; golden diffs explained + independently approved | Scene/script-only numbers; sheet and `.tres` both hand-edited; self-approved golden |
| B6 Tuning change | Hypothesis, predicted flips + side-effects, sim A/B same seeds, device playtest, regression anchors, changelog, keep/revert metric | Three knobs at once; stealth change; tuning claimed from editor/mouse |
| B7 Chapter acceptance | Table, sim, and telemetry/playtest agree within stated model error (disagreement = model fix, not ignored); Chapter 1 anchors still in band after later additions; no chaff, dominant/degenerate line, lame-duck, or farm route making intended play the challenge run | Power-creep regression; model/telemetry disagreement unexplained |

BLOCKED examples: player power curve from `19` unfixed (TTK unprovable),
boss unbuilt, no device build. Name blocker/owner. NOT RUN blocks any
"balanced" claim.

## 15. Anti-patterns and open decisions

**Anti-patterns:**
- Equalising instead of viabilising — identical DPS, 33/33/33 usage,
  forms feel the same.
- Scalar ranking — DPS only, ignoring safety/AoE/control/input.
- Dummy DPS — ignoring uptime/misses/overkill/targets.
- Breakpoint blindness — silent HTK/phase flips; dead-feeling levels.
- Multiplicative stacking exploding late game; flat-subtraction defence.
- Positive loop without brake; punishment spiral; grind as the optimal
  solution; free ultimate at 1 HP; checkmate/lame-duck encounters.
- Hidden shadow costs; telemetry without context (Madness trap);
  mean-only analysis; tuning to experts only or novices only.
- Power creep by chapter; balancing in vacuum without dependency trace;
  over-tuning to small-n noise; fixing feel with numbers or numbers
  with feel.
- Nine-skill dump; mandatory counter; double/triple counter stacking;
  passive CDR collapse; status-by-hit-count; permanent crowd control;
  boss CC immunity with no break conversion; free-cooldown healing;
  infinite-support sustain; colour-only weakness communication; hidden
  energy rules; build traps with no respec; phase invulnerability
  wasting a self-damaging ultimate.
- Difficulty-switch farming; preset reward taxes; secret DDA/A/B.

**Open decisions (flagged, not assumed):**
1. Shared slot cooldowns (§5.2) vs independent cooldowns + swap penalty
   — Lead B decision in `07`; telemetry model depends on it.
2. Ultimate unpaid-cost mechanism: power scaling vs healing debt vs
   other (§5.5); exact self-cost % and energy cadence.
3. Weakness/resistance default values and combined-vulnerability cap
   (§5.4) once enemy families exist.
4. Form job assignment final (which form leads break/AoE/mobility) and
   whether break/stagger is a core axis or boss-only.
5. Healing model: flask-only vs flask + limited Rally recovery; whether
   self-damage is ever recoverable.
6. Respec cost (free vs flat coin) and catch-up multiplier visibility.
7. Canonical table format/location and generation route to `.tres`
   (with `40` coding architecture); golden-test tolerance values.
8. Telemetry consent/default and event schema freeze (with `23`/`38`);
   balance claims before telemetry exist rest on sim + playtest only.

## 16. Sources (accessed 2026-12-27)

Theory/methods:
- Sirlin, *Balancing Multiplayer Games* Pt.1 Definitions / Pt.2 Viable
  Options (2014; definitions 2001–02); GDC 2009 handout.
  https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions ·
  https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options
- Becker & Görlich, *What is Game Balancing?* ParadigmPlus, 2020-04-21.
  https://paradigmplus.itiud.org/volume1/number1/becker/
- Schreiber, *A Course About Game Balance*, GDC 2016; transitive/
  situational course notes (2010 course, secondary notes 2011).
  https://www.youtube.com/watch?v=tR-9oXiytsk ·
  https://bowling-bash.blogspot.com/2011/03/literature-game-balance-ch3-transitive.html ·
  https://bowling-bash.blogspot.com/2011/04/literature-game-balance-ch6-situational.html
- Dormans/Adams, Machinations & internal economies (2012), summarised:
  https://www.gamedeveloper.com/design/emergent-mechanic-design-for-video-games-with-procedural-content
- Giovannetti (MegaCrit), *Slay the Spire: Metrics Driven Design and
  Balance*, GDC 2019 (secondary summary).
  https://nick-vas.github.io/hyperdot/docs/gdc/slay-the-spire-metrics-driven-balance.html
- Riot, */dev: Life of a Patch* (2019) and balance framework summary
  (2020-06). https://www.leagueoflegends.com/en-gb/news/dev/dev-life-of-a-patch/ ·
  https://www.surrenderat20.net/2020/06/red-post-collection-dev-balance.html?m=1
- Practitioner math/sim (undated unless noted; synthesis, not authority):
  https://mythstead.com/game-balancing ·
  https://gamedesignerx.com/blog/damage-formulas-that-keep-every-stat-worth-taking ·
  https://marcindudek.dev/blog/balancing-games-with-monte-carlo/ ·
  https://datafield.dev/video-game-design/part-07/chapter-32/ ·
  https://gdad.wiki/wiki/game-design/systems-design/probability-for-designers

Reference games:
- Alabaster Dawn (Steam store page, Radical Fish); CrossCode official
  wiki Combat Arts / Elements. https://store.steampowered.com/app/3110760/ ·
  https://crosscode.fandom.com/wiki/Combat_Arts · https://bw.hanabi.so/crosscode/wiki/Heat
- Hades systems references (weapons/aspects, slots, God Mode).
  https://teemo.dev/game-design/hades/systems/weapons-and-aspects-reference/ ·
  https://teemo.dev/game-design/hades/systems/difficulty-heat-and-god-mode/
- Genshin Impact combat/resistance/energy guides (systems only).
  https://ntgame.com/en/genshin/combat/ · https://genshin-impact.fandom.com/wiki/RES
- Dead Cells build/mechanics references; Hollow Knight combat reference.
  https://teemo.dev/game-design/dead-cells/systems/how-a-build-fits-together/ ·
  https://deadcells.fandom.com/wiki/Mechanics ·
  https://teemo.dev/game-design/hollow-knight/systems/combat-and-movement-abilities/

Progression/role/process:
- Power curves, banded scaling, sources/sinks (practitioner synthesis).
  https://gamedesignerx.com/blog/power-curves-and-unlock-gates-how-to-pace-progression-without-grind ·
  http://teemo.dev/game-design/concepts/progression-curves/systems/power-vs-difficulty-scaling/ ·
  https://www.cloudspress.com/level-scaling-vs-fixed-level-enemies-which-rpg-system-is-better/ ·
  https://machinations.io/selected-models/game-economy
- Respec/catch-up precedents; Hades God Mode / Celeste Assist summaries.
  https://fuxology.com/rpgs-with-the-best-respec-systems/ ·
  https://www.marty64.net/vg101/pages/case-studies/hades-god-mode.html
- A/B limits: AAAI 2017 Cox-model paper; small-studio power maths.
  https://cdn.aaai.org/ojs/12941/12941-52-16458-1-2-20201228.pdf ·
  https://hyperstone.ai/blog/ab-testing-small-studios/
- Studio job specs (balance/systems/economy designer responsibilities):
  Larian, CD Projekt RED, Techland, MobilityWare, CoolGames, Fun Crafters
  — URLs in `roles/18-balance-designer.md` §11.

*Source-quality note:* Sirlin/Schreiber/Becker & Görlich, GDC talks, Riot
framework, and studio job specs are the strongest sources. Reference-game
system details come from store pages, wikis, and systems analyses —
accurate for structure, not a substitute for playing the games.
Practitioner blogs are synthesis. **Every Eclipsia number in this file is
[P]** until simulation + device playtest prove it; locked facts are [L]
only where marked.
