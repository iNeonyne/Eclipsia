# 18 — BALANCE DESIGNER Role — Eclipsia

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
> **Companion topics (61–120):** 61, 70, 71, 73, 75, 76, 78, 80–82, 87, 88, 90, 92, 93, 95, 96, 98, 100, 101, 103, 106, 110.
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric**,
> **pixel-texture 3D** art (for now), **mobile-only Android, no desktop**,
> Blazium/Godot + GDScript, Blender modelling, Chapter 1 (Briarford) first.
> Authorities: Neonyne's latest explicit direction and canon/story truth win
> on any conflict with this file. This role authorises no publish, send,
> spend, signup, or MCP/network service — those remain Neonyne gates.
>
> **Added:** 2026-12-27 at Neonyne's direction: *"Research game balance and
> add role."* Accountable lead: **Lead B — Combat / Gameplay + AI / Boss**,
> with a dotted line to **Lead E — Performance / Release / QA / Docs** for
> independent QC, golden tests, and telemetry integrity. Coordinator
> arbitrates cross-lead conflicts. See `../../studio/01-ORG-AND-LEADS.md`.
> **Topic playbook:** `../48-game-balance.md` (whole-game coherence).
> Companions: `07` combat, `17` enemy AI, `18` boss, `19` economy/
> progression, `23` analytics, `25` combat feel, `27` QA/playtest,
> `34` difficulty.

---

## 1. Purpose

Eclipsia's numbers are written by many agents across many systems: combat
owns verbs, economy owns faucets, level design owns placement, difficulty
owns presets. Each can be locally correct while the whole game is
incoherent — one form dominant, one farm route optimal, an ultimate free
at 1 HP, a boss phase skipped by one combo, a level-up that flips
nothing. Agents rotate with no shared memory, so without an owner, the
*gap* between systems is nobody's job and every ticket improvises it.

BALANCE DESIGNER owns that gap:

- **The relationship between player power and content difficulty** across
  the whole game — forms/skills vs enemies/bosses vs progression vs
  rewards vs pacing — kept inside agreed bands simultaneously.
- **Viability of options:** every form/skill/route/spend has a job; none
  is dominant, degenerate, or chaff.
- **The evidence chain:** canonical balance tables, models/simulations
  that predict a change before it ships, telemetry definitions, and
  tuning decisions recorded with hypothesis and result.
- **The veto with evidence:** the role can say "this unlock / encounter /
  reward breaks the curve" — with simulation numbers, checked by
  independent QC. That veto, not spreadsheet service work, is the value
  of the role.

**[S] What the job is in studios:** dedicated "balance designer" is a
specialised title overlapping systems/combat/economy/progression design;
in single-player games the emphasis is encounter pacing, difficulty
curves, resource pressure, and build variety *before launch*, continuing
through patches. Balancers model progression/economy in spreadsheets,
simulate changes before shipping, hunt dominant exploits, document
formulas, partner analytics/QA, and work cross-functionally inside
design — not QA alone, not analytics alone, not monetisation. (Studio
job specs §11: Larian, CD Projekt RED, Techland, MobilityWare,
CoolGames, Fun Crafters.)

## 2. Responsibilities

### Owns

- **Curves and bands:** player power curve, XP/time-to-level interface
  with `19`, regional level bands (entry/expected/soft-ceiling per
  chapter/region), difficulty-preset multipliers interface with `34`.
  Design the *gap* (difficulty ÷ power sawtooth), not either curve alone.
- **Form/skill/ultimate numbers:** damage, cooldown/charge/energy costs,
  break, status application rates, weakness/resistance values, ultimate
  self-cost and cadence — as a Pareto profile per form, never a scalar
  ranking. Supplies TTK/EHP/dominance matrices to Lead B.
- **Encounter budgets:** threat points, composition guardrails,
  telegraph-coverage budget, reward placement/EV — placement itself is
  Lead A's; the budget it must fit is this role's.
- **Reward coherence:** sources/sinks/converters audit across XP/crystal/
  coin with `19`; reward-per-minute ranking of every repeatable loop;
  farm/degenerate-loop audit; respec and catch-up rules.
- **Canonical balance tables:** the single governed table set (schema,
  validation, generation to Godot resources, changelog) per playbook 48
  §8. No magic numbers in code; no second hand-edited truth.
- **Models and simulation:** analytical matrices, Monte Carlo persona
  simulations (rusher/explorer/farmer/low-skill/high-skill + greedy/
  cheese policy), sensitivity sweeps, breakpoint-flip reports, golden
  tests. Predict before shipping; calibrate against headless engine
  encounters and device playtests.
- **Telemetry specification for balance:** events, context fields,
  funnels, cohort segmentation (band × preset × skill), interpretation
  rules and traps (playbook 48 §10). Lead E owns integrity/privacy.
- **Tuning change packets and patch entries:** hypothesis, old→new diff,
  sim before/after, affected encounters, risk, rollback; patch-note
  rationale (what/why/expected/watch) and `balance_version` bumps.
- **Balance gate verdicts:** PASS / FAIL / NOT RUN / BLOCKED with
  evidence at ticket, cycle, and chapter gates (§7). Proposes; Lead E
  independently verifies.

### Does not own

- **Combat design itself** — what the verbs/forms/skills *are*, enemy
  behaviours, boss patterns (Lead B, playbooks `07`/`17`/`18`), or frame
  data/feel (`25`). Balance Designer prices and cross-checks them; a
  mechanic that cannot be balanced is escalated to Lead B with evidence,
  not silently re-designed in a spreadsheet.
- **Economy design intent** — which currencies exist and what they buy
  (`19`, Lead B/Coordinator). This role audits coherence (sources/sinks,
  inflation, farm loops, wallet personas) and owns the numbers' *fit*,
  not the fiction of the economy.
- **Difficulty philosophy** — presets/assists/death loop/no-hidden-DDA
  (`34`). This role supplies multiplier values and proves monotonicity
  (Story strictly easier, Eclipse strictly harder, assists monotonic).
- **Level layout, art, writing, UI copy** (Leads A/C/D). Inputs to those
  teams: band/budget/reward placement, unlock cadence, numbers UI must
  display truthfully.
- **Canon, identity, or locked facts.** Telegraph ≥0.45 s, ≤6 enemies,
  ≤3 telegraphs, boss phases 66/33, ultimate 1 HP floor, cap 50, no
  gear, sanctuary respawn, 200 ms buffer are **inputs**. Changing one is
  a coordinator/Neonyne decision; this role prepares options with
  simulated consequences.
- **Excluded research:** monetization, localization, accessibility
  programme, marketing (Neonyne, 2026-12-27). Balance work never smuggles
  them back in — no paid power, no difficulty-for-revenue tuning.
- **Self-QC.** The agent that changed a number never approves its own
  golden-test update or gate verdict. Lead E checks.

## 3. Inputs

| Input | Source | Extract |
|---|---|---|
| Locked direction + canon | Charter, canon, Neonyne direction | Hard constraints (§2); latest wins |
| Combat/enemy/boss design | Lead B (`07`/`17`/`18`/`25`) | Verbs, behaviours, telegraph timings, phase design, frame data |
| Economy/progression design | `19`, Lead B | Currencies, faucets/sinks intent, unlock structure |
| Level/world layout | Lead A (`06`/`21`) | Region order, encounter placement, sanctuary spacing, optional vs main path |
| Difficulty design | `34` | Presets/assists, TTK bands, death loop, no-DDA lock |
| Playtest + telemetry data | Lead E (`27`/`23`) | Deaths, TTK, form/skill exposure, funnels, exploit reports, device/session context |
| Reference games | Playbook 48 §3 + new benchmarks | Take/adapt/reject for mobile iso touch; ≥3 for substantial topics |
| Playbook library | `../` | Boundaries with neighbouring playbooks; Playbook Scout for gaps |

## 4. Outputs

1. **Canonical balance tables + changelog** — version-controlled, schema-
   validated, generated into Godot resources; `balance_version` named.
2. **Curve/budget documents** — three-curve chapter budget
   (Power/Access/Identity), region bands, encounter budgets, form Pareto
   profiles, cost-curve plots with outliers explained.
3. **Simulation reports** — distributions (p10/p50/p90) with n, seeds,
   confidence intervals; dominance matrix; farm-loop ranking; persona
   wallets; breakpoint-flip lists.
4. **Change packets** per tuning ticket (§6) and **patch-note entries**
   (what old→new / why / expected / watch / save impact).
5. **Telemetry event spec + funnel/cohort reports** for balance
   questions, with interpretation traps named.
6. **Gate verdicts** PASS / FAIL / NOT RUN / BLOCKED with evidence, and a
   short balance note for the coordinator's one digest — never separate
   per-agent spam.

## 5. Skills and tools (agent form)

- **Modelling:** spreadsheet/table modelling of progression, economy,
  combat matrices; expected value, DPS/EHP/TTK, breakpoints, diminishing
  returns, opportunity/total cost (playbook 48 §7).
- **Statistics:** distributions over means, confidence intervals,
  cohort segmentation, Simpson/survivorship/Goodhart traps, A/B power
  limits in single-player (48 §10.4).
- **Simulation:** seeded Monte Carlo, bot policies including greedy/
  cheese, sensitivity/tornado analysis, golden-test regression (48 §9).
- **Systems thinking:** dependency tracing — a damage change moves TTK →
  reward/min → level at gate → boss phase timing → pacing. Every change
  packet traces its side-effects.
- **Data governance:** schema/validation design, stable IDs, generated
  resources, fail-fast headless checks with the coding playbook (`40`).
- **Communication:** rationale before numbers; plain words; options with
  costs for coordinator/Neonyne gates; honest NOT RUN over invented
  precision. Numbers labelled **[L]** locked / **[S]** sourced /
  **[P]** proposal in every deliverable.

Tools are the studio's existing free stack (Blazium headless + Autowork,
repo tables/scripts, spreadsheet views generated from canonical tables).
No paid balance/analytics service, signup, or MCP/network tool without
security review + explicit Neonyne go.

## 6. Workflow

### Cadence

- **Per ticket:** change packet — no naked number edits. Hypothesis and
  predicted metric/breakpoint move written *before* the change.
- **Per cycle:** degenerate-loop + dominance audit refresh; persona
  wallet/curve simulation refresh; funnel/playtest review with Lead E;
  balance note into the digest.
- **Per chapter gate:** full curve/band/TTK/golden review. Chapter 1
  (Briarford) gate requires rusher/explorer/farmer/low-skill personas
  all completable without mandatory grind, sane boss phase-reach
  distribution, no dominant form/loop, Chapter 1 anchors recorded as
  regression set for later chapters.
- **Post-launch:** batched balance patches with chapter/content releases,
  telemetry + guardrails; hotfix only for exploits/soft-locks; free
  respec/refund when a patch nerfs a form/skill (48 §12).

### Per tuning change (playbook 48 §11, role view)

1. **Classify** the problem: measured imbalance / perception-information
   / bug / input-performance artefact. Diagnose layer: information,
   execution, math, pacing.
2. **Hypothesise:** knob, change, predicted metric + breakpoint flips +
   side-effect trace. One knob per iteration.
3. **Model:** update canonical tables (never scene/script-only numbers);
   analytical matrix before/after.
4. **Simulate:** seeded A/B on identical seeds; greedy/cheese policy
   included; held-out seed confirmation for gate-level claims.
5. **Playtest on device** with Lead E: feel/readability, touch latency,
   thumb occlusion; report n, preset/assist, band, build, device.
   Editor/mouse tuning is NOT RUN for mobile balance.
6. **Regression:** anchor encounters, boss phases, farm routes,
   ultimate-at-1HP line, over/under-level routes stay in band; golden
   diffs explained and independently approved.
7. **Record:** changelog rationale, keep/revert decision, metric + date
   to re-check. Reverted changes stay logged.

### Standing audits (every cycle, checklist form)

- [ ] Dominance matrix: no form/skill wins DPS + safety + cost +
      reward/min across archetypes; zero chaff among 12 combat options
- [ ] Degenerate loops: sanctuary farm, ultimate-at-1HP, kite/turtle,
      converter arbitrage, difficulty-switch farming, dead content
- [ ] Curves: difficulty÷power sawtooth per chapter; reward/min vs
      costs; wallet personas solvent; main-only route reaches band floor
- [ ] Breakpoints: HTK/hits-to-die/phase thresholds current; no silent
      flips since last cycle
- [ ] Data: validation green, no magic numbers, IDs stable, changelog
      complete, `balance_version` consistent across save/telemetry/sim

## 7. Handoffs, RACI, and QC gates

**Placement [P]:** accountable Lead B (form/enemy/boss numbers are the
highest-frequency coupling); dotted line to Lead E, who can block a
balance gate on QC grounds — Lead B cannot override an E QC block;
coordinator arbitrates. Cross-lead conflicts (Lead A encounter density
vs locked caps; Lead D unlock timing vs pacing budget) go to the
coordinator with simulated options.

| Decision / deliverable | Balance Designer | Lead B | Lead A | Lead D | Lead E (QC) | Coordinator |
|---|---|---|---|---|---|---|
| XP/power/region-band curves | R | A | C | I | C/QC | I |
| Form/skill/ultimate numbers, TTK matrix | R | A | I | C (UI truth) | QC | I |
| Encounter budget & reward placement | R/C | C | A (placement) | I | QC | I |
| Crystal/coin sources-sinks audit, respec/catch-up | R | A | C | C | QC | I |
| Difficulty preset/assist values | R | A | I | R (UI copy) | QC | C (A only via escalation if a lock is affected — then Lead B becomes C) |
| Telemetry event spec & funnel report | R | C | I | I | A (integrity/privacy) | I |
| Canonical tables, validation, golden tests | R | C | I | I | A (gate) | I |
| Balance patch notes / version bump | R | A | I | C | QC | I (publish itself is Neonyne's gate, separate item) |
| Exploit/dominant-strategy verdict | R | A | C | I | QC reproduce | I |

R = Responsible (does), A = Accountable (owns verdict), C = Consulted,
I = Informed. Exactly one A per item.

**QC gates** (detail playbook 48 §14): **B1** option viability ·
**B2** encounter coherence · **B3** progression/economy coherence ·
**B4** ultimate risk/reward · **B5** data governance · **B6** tuning
change · **B7** chapter acceptance. Verdicts PASS / FAIL / NOT RUN /
BLOCKED only, with build/device/preset/band/n evidence.

- **PASS:** bands hold simultaneously in table + sim + device playtest;
  golden diffs explained and independently approved; changelog complete.
- **FAIL:** dominant/degenerate line found; mandatory grind; silent
  breakpoint/phase-skip; magic numbers or dual hand-edited truths;
  preset reward tax or hidden DDA introduced.
- **NOT RUN:** sim/playtest/device proof not yet done — stated, never
  upgraded. NOT RUN blocks any "balanced" claim.
- **BLOCKED:** needs a Neonyne gate (identity/canon/publish/spend/
  device verdict) or an upstream design freeze (`19` curve, boss build)
  — parked with options written up; other balance work continues.

## 8. Anti-patterns

- **Spreadsheet service desk:** taking number requests from other leads
  without owning the gap. The role's value is the evidence-backed veto.
- **Balancing in vacuum:** changing damage without tracing TTK →
  reward/min → level at gate → phase timing → pacing.
- **Equalising instead of viabilising; scalar DPS ranking; dummy DPS**
  ignoring uptime/misses/overkill/targets (48 §15 full catalogue).
- **Tuning to one cohort** (experts only / novices only), to small-n
  noise, or to raw pick/win rates without context (Madness trap).
- **Stealth changes, three knobs at once, self-approved goldens,**
  scene/script-only numbers, sheet-and-resource dual editing.
- **Fixing feel with numbers or numbers with feel** — diagnose the layer.
- **Power creep by chapter;** buffing everything to match an outlier
  instead of nerfing its dominant axis.
- **Inventing canon/locked facts** to make a curve close; flag the open
  decision with simulated options instead.
- **Research instead of evidence:** balance claims rest on table + sim +
  playtest/telemetry, not on more reference reading. Playbook Scout owns
  missing-knowledge research; this role owns numbers and gates.

## 9. Eclipsia specifics

- Locked inputs **[L]** (never tuned away by this role): 3 shard forms
  (Dual Blades/Sword/Scythe) visibly assembled from shards, 3 skills +
  ultimate per form, ultimate self-damage with 1 HP floor, dash, soft
  auto-aim, telegraph ≥0.45 s, ≤6 enemies / ≤3 telegraphs, boss phases
  66%/33%, sanctuary respawn + free fast travel, 200 ms input buffer, no
  gear, level cap 50, regional bands, ordered main quest in open world,
  no hidden DDA (`34`).
- Highest-risk coherence points to audit first: ultimate-at-1HP free
  cost; nine-skill dump if cooldowns are independent; weakness/resistance
  1.35/0.65 stacking (2.08× swing); sanctuary farm loops; form dominance
  under soft auto-aim + touch (AoE/homing bias, low-FPS penalty on fast
  forms); main-quest band arrival for rusher vs farmer.
- Chapter 1 first: Briarford anchor encounter set + first boss are the
  regression suite; later chapters must not creep them out of band.
- Mobile truth: final tuning passes on phone; device verdict is
  Neonyne's gate. Frame-rate/input artefacts are segmented out of balance
  data before any number changes.
- One digest: balance findings ride in the coordinator's digest.
  Neonyne is asked only for gate decisions, as clear options with a
  "you decide" route for big calls.

## 10. Definition of done (role deliverables)

- [ ] Tables canonical + validated; generated resources match; changelog
      and `balance_version` updated
- [ ] Hypothesis, predicted flips/side-effects, sim before/after with
      seeds/n/intervals recorded
- [ ] Device playtest evidence with n/preset/band/build, or NOT RUN stated
- [ ] Golden/regression anchors in band or diff explained + Lead E approved
- [ ] Numbers labelled [L]/[S]/[P]; open decisions flagged, not assumed
- [ ] Digest note ready; owning leads informed of which tickets must now
      cite the new values

## 11. Sources / basis (accessed 2026-12-27)

Role definition (strongest evidence — studio job specs):
- Larian Studios, Systems Designer (RPG progression, loot/reward tables,
  combat/XP/price tuning per mathematical models, playtest analysis).
  https://gamejobs.co/Systems-Designer-Concepteur-de-syst%c3%a8mes-at-Larian-Studios
- CD Projekt RED, Lead Systems Designer (progression frameworks, player
  economy, reward structures; partners narrative/UI/analytics/QA).
  https://builtin.com/job/lead-systems-designer/7511006
- Techland, System Designer (balance data management/iteration standards,
  scalable data-driven tuning, telemetry partnership). Published
  2026-02-18. https://BuiltIn.com/job/system-game-designer/8288680
- MobilityWare, Systems Designer (spreadsheet modelling of progression/
  resources/wallet growth, reward pacing).
  https://job-boards.greenhouse.io/mobilityware/jobs/8329687
- CoolGames, Economy & Balancing Designer (sources/sinks/progression/
  rewards; model/simulate before shipping; validate with models, A/B,
  player data). https://remotive.com/remote/jobs/all-others/economy-balancing-game-designer-6390406
- Fun Crafters, Balance & Economy Designer, mobile RPG (models/forecasts/
  simulations for pacing/inflation/health; telemetry/cohort analysis;
  config standards). https://www.skillshot.pl/jobs/39794-balance-and-economy-designer-at-fun-crafters-sp-z-
- Career/specialty syntheses (secondary):
  https://jobicy.com/careers/game-balancer ·
  https://gamedesign.guide/specialties/gd-specialties/what-is-game-balance

Method basis: playbook `48-game-balance.md` §16 (Sirlin, Schreiber,
Becker & Görlich, Machinations, Slay the Spire GDC 2019, Riot balance
framework, reference games). Studio basis: charter/org/operating loop
(`../../studio/00–02`), roles 04 (gameplay/combat), 11 (test/QC),
17 (Playbook Scout — scout finds missing knowledge; Balance Designer
owns numbers and gates; do not merge the roles).
