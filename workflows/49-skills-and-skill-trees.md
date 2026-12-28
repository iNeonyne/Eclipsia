# 49 — Skills & Skill Trees (Active Verbs, Builds, Respec)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project:** Eclipsia — story-driven dark-fantasy action RPG, **3D isometric,
> mobile-only Android** (Neonyne locks 2026-12-27), Blazium/Godot, pixel-style
> textures. Canon/`gdd-canon.md` and the master directive win on conflict.
> **Labels:** **[L]** locked canon/Neonyne direction · **[S]** sourced
> starting point from cited research · **[P]** proposal in this file, to be
> tuned by prototype + playtest. Never present [S]/[P] as canon.
> **Related playbooks:** `07` combat (encounters/telegraphs), `25` combat
> feel/frame data, `19` economy/progression (XP/crystal/points economy),
> `48` game balance (viability/dominance/math), `34` difficulty, `16` UI/UX,
> `29` mobile-only, `33` tutorial, `40` coding. This file owns **what a
> skill is, how skills differ, and how the tree turns points into a build**.
> It does not re-decide numbers owned by `48` or currencies owned by `19`.

## 1. Purpose: four different things that get called "skills"

Confusing these four layers is how trees become shopping lists. Name the
layer in every ticket:

| Layer | What it is | Eclipsia example | Player decision |
|---|---|---|---|
| **Active skill (verb)** | A button press with timing, shape, cost, whiff | A Dual Blades gap-close flurry | "Do I press it *now*, here?" |
| **Node** | A purchasable modifier on a verb, form, or Elyra | "Flurry leaves shard echoes" | "What kind of strong am I?" |
| **Build** | The whole set of nodes + attunements + habits | Mobile dash-dancer vs planted Sword trader | "Who is my Elyra?" |
| **Loadout/attunement** | The subset active right now, changeable at sanctuary | Which capstone is attuned | "What does this fight/region ask?" |

A tree earns its place only if it makes the player **give something up** [S]:
if a finished character eventually owns everything, branches are decoration
and the honest design is a linear unlock list. Conversely, a tree whose
choices are mostly tiny percentages is "elaborate stat increases" — guides
consistently find only a handful of real decisions buried in dozens of
nodes [S]. The design target is therefore **few, legible, consequential
decisions**, with small nodes only as pacing/travel between them.

### 1.1 The tree has four jobs — and they conflict

1. **Build identity** wants exclusivity: few, large, sharply different picks.
2. **Complexity pacing** wants the opposite: broad, shallow, forgiving early
   nodes that teach one mechanic at a time.
3. **Reward delivery** wants something to click most levels, no wrong answers.
4. **Long-term goals** want a distant visible payoff (capstone) worth planning for.

Shipping all four in one undifferentiated graph produces filler with real
choices buried inside it [S]. **Eclipsia split [P]:**

- **Story unlocks deliver verbs** (new skill/form = a story beat, never
  purchasable, never missable) — this carries pacing + reward.
- **The tree delivers identity** (mutations, forks, capstones) — scarce,
  exclusive at the top.
- **Levels/crystal deliver magnitude** (smooth stat growth in `19`) — so the
  tree does not need dozens of +3% nodes to make Elyra feel stronger.

If a proposed node only exists "so the player has something to click this
level", it belongs to level growth, not the tree.

## 2. Locked frame and open decisions

**[L] Locked (canon/brief, via `07`/`19`/`48`):**

- 3 shard forms first — **Dual Blades / Sword / Scythe**; shards visibly
  assemble into the form, never a solid standalone weapon.
- Each form: basic combo + **3 skills + 1 ultimate**.
- Ultimate enhances the form, damages enemies, and **damages Elyra herself,
  never below 1 HP**.
- Dash, soft auto-aim, input buffer **200 ms**, enemy telegraphs ≥0.45 s,
  ≤6 enemies / ≤3 simultaneous telegraphs, boss phases 66%/33%.
- **No conventional gear**; power = levels + crystal progression + form mastery.
- Level cap 50 (brief); story skill beats (Dawnbrand Ch1, Cinder Halo Ch2,
  Umbral Lance Ch4, Eclipse Requiem Ch8) stay story-gated, never purchasable.
- Sanctuaries: death returns to last sanctuary; free sanctuary fast travel.
- Mobile-only: touch is the primary input; every skill must work with the
  fixed thumb layout in `29` (Attack/Dash/Skill×3/Ultimate + form swap).

**Open decisions (studio/Neonyne, flagged not assumed):**

- Shared slot cooldowns across forms vs independent cooldowns (`48` §5.2
  prefers shared slots [P]) — decide before skill data is authored.
- Exact tree size/point income (this file §7 proposes a counted candidate;
  `19` §4.2 proposes 75–85 nodes / 49 points — reconcile in one ticket).
- Respec cost: free at sanctuary [P, `19`] vs cheap coin — decide by playtest.
- How many forms/skills are actually available in Chapter 1 vs later chapters.
- Whether capstone attunement is per-form or one global attunement (§7.3).

## 3. Reference games: take / adapt / reject

Benchmark ≥3 references for substantial work (standing rule). Verdicts are
for a **single-character, story, mobile** action RPG — not a loot grinder.

| Reference | Take | Adapt | Reject for Eclipsia |
|---|---|---|---|
| **Alabaster Dawn / CrossCode** (Radical Fish) | Per-weapon trees whose payoff is new **Combat Arts** (verbs), not only stats; break-gauge synergy; timed-input branches | Per-**form** trunks; arts = skill mutations; break = one skill job among several | 8 weapons' worth of separate progression; gem/crafting layers on top (no gear [L]) |
| **Hades** (Supergiant) | Few fixed **verb sockets** (Attack/Special/Cast/Dash/Call) that all modifiers attach to; additive % pool so stacking has diminishing returns; Mirror-style pick-one-of-a-pair for identity | Sockets = Skill Slot 1/2/3 + Dash + Ultimate per form; forks = pick-one pairs | Run-random drafts as the main build system (Eclipsia is authored story, not roguelike runs) |
| **Last Epoch** | **Each active skill has its own small tree**; form/conversion/trigger nodes change what a skill *is*; trees deliberately not completable (20 points), powerful nodes mutually exclusive; limited equipped/specialised slots force choice | Per-skill mutation forks inside each form trunk (§7); slot scarcity already exists via 3 skills/form | 100+ trees' content volume; loot/gear supplying the numbers |
| **Diablo II → III → IV arc** | D2: too few points to max everything = each point shuts a door. D4: cheap tree respec, permanence pushed to slower systems | Cheap/free sanctuary respec; permanence = story unlocks + crystal investment | D2 no-respec bricked characters; D3 removing the tree entirely (no identity); guide-copying as the intended path |
| **Path of Exile** | Keystones with real tradeoffs; scarcity law (own ~10% of the web); pathing cost as a decision | 1–2 keystone-style rule nodes per form with a downside | 1,300-node web on a phone; needing a third-party planner = UX failure [S]; respec priced in regret orbs |
| **World of Warcraft (old → MoP talents)** | Lesson: huge combination spaces guarantee unbeatable + unusable builds and guide-copying; fewer, bigger picks fixed it | Small tree, big nodes, solver-checked (§14) | Talent rows copied wholesale; PvP-driven homogenisation |

**Cross-cutting sourced lessons [S]:**

- **Scarcity law:** a tree is interesting exactly to the degree you cannot
  buy all of it; the payload is opportunity cost, not node count. A common
  healthy band is affording **~40–70%** of a tree per playthrough.
- **Diversity is structural, not numerical:** strict upgrades, opaque nodes,
  and prerequisite taxes collapse builds before tuning ever gets a chance.
- **Choice overload is about complexity/uncertainty, not raw count:**
  similar, poorly explained options cause deferral, random picks, or
  guide-lookup; progressive disclosure (reveal as vocabulary is earned)
  keeps depth without front-loading it.
- **Respec policy is a values statement:** modern consensus is cheap tree
  respec + permanence elsewhere; costly respec sends players to guides first.

## 4. Designing one active skill

### 4.1 The one-page skill brief (no numbers before this exists)

Every skill gets a brief answering, in plain words:

1. **Question:** what situation is this the answer to? (gap-close, crowd
   clear, single-target punish, break, escape, setup, payoff — §5)
2. **Fantasy:** what do the shards *do*? (split, assemble, orbit, shatter,
   reform — the assembly must read at iso distance, freeze-frame countable)
3. **Input:** which thumb button, tap vs hold vs drag-aim (`29`); what the
   same slot does in the other forms (slot identity, §4.3).
4. **Shape & targeting:** cone/arc/line/ring/point; soft-aim behaviour;
   target cap; what happens on whiff (movement, recovery, refund?).
5. **Timing:** startup/active/recovery, cancel windows (dash/form-swap),
   i-frames if any, commitment class (safe / committed / all-in).
6. **Limiter:** cooldown / charges / energy / HP / condition (§6) — one
   primary limiter, named.
7. **Feedback:** animation, VFX family, audio family, hit-stop tier (`25`),
   refusal feedback when unavailable (quiet, <100 ms, rate-limited).
8. **Counterplay & failure:** which enemies punish it (armour, mobility,
   ranged), what a mistake costs, how the player learns that.
9. **Synergy tags:** setup/payoff/status/break/mobility tags (§10) — what it
   enables and what enables it.
10. **Teach moment:** where the game first asks for this skill alone, safely
    (`33`), before mixing it into real encounters.

A skill that cannot fill line 1 in one sentence is cut or merged. "Deals
damage in an arc" is not a question; "clears the swarm that surrounds you
after a dash" is.

### 4.2 Skill-budget accounting

Score every skill on: damage, AoE/target cap, break, control, mobility,
defence/i-frames, status, energy generation, availability (limiter),
commitment/whiff punishment (`48` §5.1 [P]). **Above average in ≥4
categories → pay** with longer cooldown, higher cost, narrower shape, or
greater commitment. This stops the classic dominant skill that is best
damage *and* safest *and* most available.

### 4.3 Slot identity across forms [P]

With 3 forms × 3 skills = 9 skills on 3 thumb buttons, the slot must mean
something stable or touch memory never forms (`48` §5.2, `29`):

| Slot | Job family [P] | Limiter starting point [P, from `48`] |
|---|---|---|
| Skill 1 | Reliable form expression (frequent, low commitment) | Short cooldown 4–6 s |
| Skill 2 | Utility: break / mobility / AoE / control | Cooldown 8–12 s |
| Skill 3 | Form-defining: big shape, setup or payoff | Cooldown 14–20 s |
| Ultimate | Form enhancement window + burst, HP cost [L] | Shared energy + self-damage + internal cooldown |

Within a slot, forms differ by **shape and question**, not by slot job:
e.g. Slot 2 = Dual Blades cross-slash (AoE), Sword guard-break thrust
(break), Scythe pull-in (grouping) — same thumb, same rough cadence,
different decision. Shared slot cooldowns [P] mean form-swapping changes
what the button does, never refreshes it — forms stay identities, not
cooldown containers. **Viable without swapping, advantageous with it**;
forced swapping is a chore, rewarded swapping is expression (`48`).

### 4.4 Ultimates

Ultimate = enhancement window + payoff, paid partly in Elyra's HP [L].
Design rules (numbers in `48` §5.5 / `19` §4.3, not re-decided here):

- Cost is **% of max HP**, never % of current (cheaper-when-losing is an exploit).
- Track **HP actually paid**; unpaid cost (cast at 1 HP) scales power or
  becomes healing debt — the 1 HP floor [L] must not make it free.
- Self-damage generates no energy and triggers no "on damage taken" bonuses.
- UI shows the HP cost **before** activation (ghost segment on the HP bar);
  a cost the player discovers afterwards feels like a bug.
- Each form's ultimate enhances *that form's* fantasy (speed/echoes,
  reach/waves, ring/field) — not three recolours of one burst.

## 5. Skill taxonomy: coverage without mandatory counters

Tag every skill with one primary job. The kit as a whole must cover the
jobs; no single job may become a mandatory key for a lock:

| Job | Question it answers | Trap to avoid |
|---|---|---|
| Gap-close | "That ranged enemy is shooting me" | Also being the best escape + best damage |
| Crowd clear | "I'm surrounded" | Clearing so well single-target skills die |
| Single-target punish | "The boss is broken/open" | Only usable in boss windows, dead elsewhere |
| Break/control | "That armour/shield won't crack" | Mandatory counter: wrong form = shut out (`48` double-counter ban) |
| Defensive/escape | "I misread the telegraph" | I-frames so generous dash becomes pointless |
| Setup | "Mark/group/prime them" | Setup with no payoff in the same form |
| Payoff | "Now cash it in" | Payoff that needs a specific other form (forced swap) |
| Sustain | "I'm losing slowly" | Healing that removes sanctuary/death stakes |

Rules [P]: each form covers ≥4 jobs across combo+3 skills+ultimate; each
job is covered by ≥2 forms (differently); resistance never blocks HP
damage, break, **and** status at once (`48` §5.4) — the "wrong" form still
progresses the fight, just slower.

## 6. Limiters: one primary per verb

Cooldown controls *time*, energy controls *resources*, charges control
*burst allowance*, HP controls *risk*, commitment controls *positioning*,
conditions control *setup* [S]. Assign deliberately (`48` §5.3 table):

- **Cooldown-limited** skills: decision is *when*. Failure mode:
  press-on-cooldown rotation with no thought. Cure: windows where holding
  is visibly better (break phases, incoming swarm), not longer cooldowns.
- **Resource-limited** skills: decision is *whether*. Failure: hoarding
  forever. Cure: generation tied to aggression, cap low enough to waste.
- **Charges:** decision is *spend one, keep one*. Best for dash/defence.
  Sequential refill, clear pips UI [S].
- **Caps:** passive cooldown reduction capped ~20–25% total; refunds never
  refund their own generator indefinitely (`48` [P]).
- Refused casts must say why (cooldown / no charge / no energy / wrong
  state) via icon state + quiet feedback — a grey button that stays silent
  teaches mashing [S].


## 7. Tree architecture for Eclipsia [P candidate, counted]

### 7.1 Topology choice

| Topology | Builds produced | Mobile verdict |
|---|---|---|
| Linear ladder | One, with pacing | Story unlocks already do this job |
| Pick-one tiers | Many on paper, readable | Good for shared trunk + forks |
| **Branching trunks, light cross-links** | 3 pure + 2–3 hybrids | **Chosen:** form identity, one screen per trunk |
| Open web/constellation | Dozens, mostly unintentional | Reject: comprehension + planner-tool tax [S] |
| Flat pool, loadout slots | Driven by slots | Reject: no planning horizon, no capstone goal |

Practical sourced default: **three trunks, ~five tiers deep, one cross-link
per tier**, ~15–20 meaningful nodes + capstones — small enough to balance,
broad enough that two players differ by hour three [S]. Eclipsia's trunks
are the three forms, plus a small shared Elyra trunk.

### 7.2 Counted candidate structure

Per form trunk (×3 forms):

| Element | Positions | Ownable max | Notes |
|---|---:|---:|---|
| 3 skills × mutation fork (pick A **or** B) | 6 | 3 | Fork = identity choice, §8.2 |
| 3 skills × 2 upgrade nodes | 6 | 6 | Conditional/threshold first, magnitude last |
| Ultimate fork (pick A or B) + 2 upgrades | 4 | 3 | Fork changes enhancement behaviour |
| Form mastery path | 4 | 4 | Verb/rule nodes: dash-cancel, swap bonus, status rule |
| Capstones (buy either/both, **attune one**) | 2 | 2 | Exclusivity at attunement, §7.3 |
| **Per form** | **22** | **18** | |

Shared Elyra trunk: **12 positions** — pick-one tiers for dash, sanctuary,
survival, exploration; verb/rule only, no raw +damage (`19` §4.1).

**Totals: 78 positions, 66 ownable.** Point income candidate [P, from
`19`]: 1 point/level → 49 by cap 50, +1 per form unlock. Fork/capstone
nodes cost 2 points, others 1 → full ownable cost ≈ 78–84 points, so a
finished build affords **~60%** — inside the sourced 40–70% scarcity band
[S]. Crystal essence (`19`) gates top tiers/capstones so points alone
cannot rush a capstone in Chapter 2. **Validate with the solver (§14)
before locking**; if typical builds afford >70%, cut points or raise fork
costs — do not add filler nodes to dilute.

Depth ≤5 tiers per trunk; one cross-link per tier between adjacent form
trunks (hybrid pressure valve); no node buried behind >2 prerequisite
nodes that the player would not want on their own (**prerequisite tax**
ban [S]).

### 7.3 Exclusivity: where it lives

- **Forks:** hard exclusivity (A xor B) — the highest meaning-per-node
  structure [S], and the highest respec pressure, so respec must be cheap (§12).
- **Capstones:** soft exclusivity — unlock freely, **attune one** per
  loadout at a sanctuary (`19` [P]). Open decision: per-form attunement
  vs one global. Global is the stronger identity choice; per-form is
  kinder to form-swappers. Prototype both, decide with telemetry (§16).
- **Keystones (optional, ≤1 per form):** rule flip **with a downside**
  (e.g. "shards never reform: +break, −dash charges") — build-enabling
  for some, build-breaking for others [S]. A keystone picked by >90% of
  builds is a tax, not a choice: fold it into baseline or add downside [S].

### 7.4 What is *not* in the tree

- New active skills/forms (story-gated [L]).
- Raw stat growth (levels, `19`).
- Gear/affixes/gems (no gear [L]).
- Difficulty assists (`34` — never make a player spend build points to
  make the game playable for them).
- Exploration keys that soft-lock regions (diegetic gating is world
  design, `21`; a build choice must never brick progression).

## 8. Node design

### 8.1 Node types and mix

Tag every node with exactly one type; check ratios per trunk [S]:

| Type | Does | Share by count [S/P] | Power budget |
|---|---|---|---|
| Magnitude | +number | ≤50%, cheap, low visual weight | Small |
| Conditional | +number *when* (opener/executioner/marked) | Most of the "stat" share | Medium |
| Threshold | Behaviour changes past a line (extra charge, chain at 3 stacks) | ~15% | Medium-high |
| Verb | Grants/changes an action (dash-cancel window, counter-step) | ~15–20% | High |
| Rule | Changes how a system resolves (status spreads, swap refunds) | ~10% | High |
| Capstone/keystone | Build-defining, exclusive/tradeoff | ~5% | Highest, gated |

Verb + rule nodes hold most of the power budget while being a minority by
count [S]. **Convert flats to conditionals** wherever possible:
"+15% damage" → "+30% vs enemies above 80% HP" (opener build) or "below
30%" (executioner) [S]. A conditional the player can *play around* is a
build; a flat is arithmetic.

### 8.2 Mutation forks (the per-skill tree, compressed)

Borrowed from Last Epoch's per-skill trees [S], compressed for mobile:
each skill gets **one fork** that changes what the skill *is*, in one of
these mutation families — form (shape/targeting), conversion (damage/
status type), trigger (auto/chain on condition), tempo (charges vs
cooldown, faster/weaker vs slower/heavier). Fork options must be
**sidegrades**: each wins somewhere, loses somewhere, and changes the
animation/VFX read so another player can see the choice. If one side is
picked >80% in playtests, it is a strict upgrade wearing a fork costume:
rebalance or cut the fork and make the winner baseline.

### 8.3 Ranks, diminishing returns, stacking buckets

- Prefer **1 rank, big effect** over 5 ranks of +2%. Where ranks exist
  (≤3), each rank must cross a felt breakpoint (extra target, charge,
  stack cap) — breakpoints over filler [S].
- Percentage bonuses go in **one additive pool** per bucket; rare
  multipliers are scarce and gated (Hades additive lesson [S]: ten +10%
  additive = ×2.0, multiplicative = ×2.6, twenty = ×3.0 vs ×6.7).
  Decide the tree's **total** power first (e.g. "tree ≈ ×2 damage for a
  focused build" [P]), derive per-node magnitude from it — never inflate
  node-by-node until the tree dwarfs base stats [S].
- Every modifier declares its bucket in data (§14); two nodes in the same
  bucket are visibly diminishing, which is a feature: it pushes breadth.

### 8.4 Trap and dominant node audits

- **Trap node:** real value ≪ apparent value (picked <1–2% of builds, or
  picked then regretted). A few reward reading the math; many just punish
  newcomers [S]. Fix: buff, clarify text, or cut.
- **Dominant node:** picked >90% — a tax. Fix: baseline it, add tradeoff,
  or move its power into a fork.
- **Dead branch:** a whole path no viable build takes. Prove each branch
  viable with a named build (§9) before shipping it [S].

## 9. Write the builds before drawing the tree

Highest-value step, ~20 minutes per build [S]. Write ≥6 build sentences
in player voice — 3 pure, 2 hybrid, 1 "wrong but fun" — before any node
exists. Examples [P, illustrative not canon]:

1. "I never stop dashing; Dual Blades echoes punish everything I pass."
2. "I plant with Sword, trade hits behind shard guard, break bosses fast."
3. "I sweep crowds with Scythe and spend HP on ultimates to end fights."
4. "I mark with Scythe pull, swap to Dual Blades, execute the group."
5. "I play safe: dash charges, sanctuary attunements, slow but unkillable."
6. "I live at low HP on purpose and cash ultimates as comebacks."

Every node must serve ≥1 build sentence or be cut. Every build sentence
must be **completable** within point income by its intended chapter, and
**viable** (clears anchor encounters inside `48` bands) without perfect
play. Hybrid builds must pay a real breadth cost (shallower in both
trunks) — if hybrid is strictly best, pure builds are traps.

**Synergy design [P]:** tag nodes/skills setup/payoff/status/break/
mobility/sustain. Healthy synergy = setup in one slot, payoff in another,
both inside one form (self-contained) with optional cross-form bonus.
Degenerate synergy audit: any loop that refunds its own limiter, sustains
itself indefinitely, or scales with enemy count without a cap gets a cap,
an internal cooldown, or a cut (`48` degenerate-loop audit).

## 10. Unlock pacing and teaching

- **No choice before vocabulary:** the first point arrives after the
  player has used dash + one skill in real fights; first spend offers
  3 understandable shared-trunk nodes, not 78 positions [S progressive
  disclosure]. Show the full tree for planning, but highlight only what
  is reachable and relevant now.
- **Story verbs arrive with a teach fight** (§4.1 line 10), then the tree
  branch for that skill opens — mutation choice comes after ~30+ minutes
  of using the base skill, so the fork is informed, not guessed [P].
- **Trial before commitment:** sanctuary training space / target dummies
  where a fork can be previewed (ghost allocation: place points, test,
  confirm or revert) [P]. Trial allocation is also the mobile UI pattern
  (§13): points are placed first and paid on confirm [S].
- Reward cadence: meaningful choice/unlock every ~15–30 min session
  (`48` meso band [P]); a level with no point and no unlock is a pacing
  bug to fix in `19`'s curve, not by adding filler nodes.

## 11. Respec, loadouts, and patch safety

- **Default: free full respec at any sanctuary [P]** (`19`: respec is
  grace; a tree players fear to touch is a tree they ignore). No respec
  in combat or mid-boss (per-phase build swapping deletes boss design).
- If playtests show build-hopping trivialising bosses, add a **cheap flat
  coin cost** — never scaling with level, never priced in scarce crystal.
  Price it in minutes of income: <5 min = experiment freely; 1–3 h =
  read a guide first [S]. Eclipsia target: the first band.
- **Presets:** ≥3 saved build presets, switchable at sanctuary [P] —
  experimentation without re-clicking 40 nodes on a phone.
- **Orphan safety:** refunding a node must cascade-refund or block
  dependents; recompute build state from owned node IDs, never store
  derived stats as truth [S].
- **Patch safety:** save stores owned node IDs + tree version. If a patch
  removes/rebalances nodes, auto-refund affected points + free respec;
  never strand a mid-chapter save (`48` §13). Migration is tested with
  golden saves (`40`).

## 12. Mobile tree UI/UX

The tree screen is one of the densest information displays in the game,
handed to the player when they are least equipped to parse it [S]. Rules:

- **One trunk per tab** (Dual Blades / Sword / Scythe / Elyra), shared
  centre visible; never a 78-node wall. Pinch/pan only inside a trunk,
  with a minimap strip showing where you are [P].
- **Visual weight = actual weight:** capstones/forks large with distinct
  art; magnitude nodes small, uniform, low-contrast [S]. Regional identity
  per form (colour + icon + shard silhouette) so navigation works before
  reading [S]. Colour law holds: white crystal = Elyra/sanctuary, purple
  = corruption/scarf only, red = danger/small heraldic — form colours must
  not borrow danger red for player skills (`07`).
- **States distinct without colour alone:** owned / available / locked /
  fork-excluded / selected differ by shape, fill, and icon badge [S].
  Touch targets ≥48 dp (`29`); node tap opens detail sheet, never spends.
- **Detail sheet:** plain-language effect first ("Dash leaves shard
  echoes that strike once"), exact numbers second, cost + prerequisites
  + "what this excludes" always visible. Translate stats into effects;
  naked +3 STR is not a decision [S].
- **Path planning:** tapping a distant node lights the prerequisite path
  and shows **total point cost to reach it** [S]; trial allocation with
  confirm/revert; unspent points and respec price always on screen [S].
- **Fork compare:** side-by-side A vs B with the trade stated in one line
  each ("wider, slower" vs "narrower, refunds dash"). Recommended/default
  pick marked for first-time players — an off-ramp, not a rail [S].
- **HUD:** only an unspent-points pip earns permanent HUD space; the tree
  is one press away, never nested three menus deep [S]. Spending a point
  from tree-open to confirmed ≤3 taps [P].
- Search/filter is a **failure signal** at our size: if players need it,
  the tree is too big or too opaque — shrink/clarify instead [S, PoE lesson].

## 13. Data model and implementation (Blazium/GDScript)

Data-driven, typed, validated in the build — not hand-checked (`40`):

```text
SkillDef:   id, form_id, slot (1/2/3/ult), job_tag, shape, targeting,
            startup_s, active_s, recovery_s, cancel_windows[],
            limiter {kind, cooldown_s, charges, energy_cost, hp_cost_pct},
            damage_profile, break_value, status_tags[], synergy_tags[],
            anim_id, vfx_family, audio_family, icon_id, teach_encounter_id
NodeDef:    id, trunk, tier, type (magnitude/conditional/threshold/verb/
            rule/fork/capstone/keystone), cost_points, cost_crystal,
            prereq_ids[], excludes_ids[], bucket, effect {stat, op, value,
            condition}, build_sentence_tags[], text_key, icon_id
BuildState: owned_node_ids[], attuned_capstone_ids[], preset_id,
            tree_version   # derived stats recomputed, never stored
```

**Solver/validator (run in verify, §15 gates):**

- No cycles in prerequisites; every node reachable within max points;
  every fork pair mutually exclusive in all legal allocations.
- Enumerate/sample legal builds at chapter point budgets: assert ≥6 named
  builds (§9) completable; assert no allocation affords >70% ownable cost;
  assert capstone reachable by intended chapter, not before.
- Every effect bucket total within the §8.3 power budget for greedy builds.
- Text/icon/anim/VFX/audio references exist for every skill and fork —
  a fork without its own animation/VFX read is not done (§14 cost tiers).

Activation goes through one authoritative request path (state, limiter,
target validity) returning a named refusal reason the UI can show [S];
input buffer 200 ms [L] revalidates at execution, never fires stale.

## 14. Production cost: nodes are content

Budget by type before authoring; verb/fork nodes are the expensive ones:

| Node type | Design | Code | Anim/VFX/audio | Icon/text | Test |
|---|---|---|---|---|---|
| Magnitude/conditional | S | data only | — | S | solver |
| Threshold/rule | M | small system hook | feedback cue | S | unit + play |
| Fork mutation | M | behaviour branch | **new read required** | M | playtest A/B |
| Verb/capstone/keystone | L | new mechanic | full set | M | build viability |

Cut order when scope bites (`10` MoSCoW): magnitude nodes first, then
shared-trunk breadth, then second capstone per form. **Never** cut fork
animation/VFX reads to save cost — an invisible choice is a trap node.
Chapter 1 / vertical-slice scope [P]: 1–2 forms, their 3 skills each,
one fork per skill, shared trunk tier 1–2, no capstones — prove the loop
(spend → feel difference → respec → try other side) before authoring 78
positions. Full tree is Chapter 2+ production, sized after slice verdict.

## 15. Testing and QC gates

Record PASS / FAIL / NOT RUN / BLOCKED honestly; makers never self-QC
substantial work. Gates (owner: Gameplay/Combat role + Balance Designer):

| Gate | Criterion |
|---|---|
| **S1 Brief** | Every skill has a one-page brief (§4.1); every node serves a build sentence (§9) |
| **S2 Solver** | §13 validator green: reachability, exclusivity, scarcity ≤70%, chapter budgets |
| **S3 Viability** | ≥6 named builds clear anchor encounters inside `48` bands; no form/skill dominant or chaff |
| **S4 Fork honesty** | Each fork side picked 20–80% in playtests; each side wins somewhere measurable |
| **S5 Feel/read** | Skill + fork reads at iso gameplay zoom on phone, greyscale, muted; refusal feedback <100 ms |
| **S6 UI** | First-time player spends first point unaided ≤60 s; path cost + exclusion understood (observed, `27` protocol) |
| **S7 Respec/save** | Free sanctuary respec, presets, orphan cascade, patch-migration golden saves pass |
| **S8 Device** | 9-skill rotation + form swap at 60 FPS target on POCO-class device, thermal soak (`08`/`29`) — NOT RUN until device proof |

**Telemetry (local-first, `23`):** node pick rate, fork split, live
fraction (% nodes in ≥1% of builds), build entropy, respec count, skill
cast/whiff/share per form, ultimate casts + HP paid. Red flags: pick
rate <1% (trap/dead) or >90% (tax); cast rate ~0 or always-on-cooldown;
form time share <10% or >65% (`48`). Segment by chapter/preset/skill
cohort — raw usage without context misleads (`48` §10).

**Playtest questions:** "Describe your build in one sentence" (identity
check); "What did you give up?" (opportunity cost legible?); "Which node
do you regret?" (trap detection); hover time >10 s on tree screen =
choice overload tell [S].

## 16. Anti-pattern ban list

- Filler/tax nodes gating the good stuff; +2% ranks nobody can feel.
- Strict upgrades presented as forks; opaque nodes that resolve to guessing.
- Tree completable in one playthrough (shopping list) or so scarce early
  points feel meaningless.
- Mandatory counter skills; double-counter stacking (form + element).
- Press-on-cooldown rotations; hoard-forever ultimates; self-refunding loops.
- Respec priced to punish experimentation; no-respec bricked builds.
- 78-node wall on a phone; colour-only states; naked stats; hidden path cost.
- Forks/capstones without their own animation/VFX/icon read.
- Difficulty assists or progression keys sold as build nodes.
- Balance patches that strand saves or invalidate builds without refund.

## 17. Workflow checklist (per skill / per tree change)

- [ ] Skill brief written (§4.1); job + slot + limiter named
- [ ] Budget score checked (§4.2); ≥4 above-average categories paid for
- [ ] Fork designed as sidegrade with own anim/VFX read (§8.2)
- [ ] Nodes tagged by type; trunk ratios checked (§8.1); flats → conditionals
- [ ] Build sentences updated; node serves ≥1 build (§9)
- [ ] Solver green (§13); scarcity + chapter budget verified
- [ ] Teach moment + trial preview exist (§10)
- [ ] UI states/path-cost/compare verified on phone size (§12)
- [ ] Respec/preset/migration tested (§11)
- [ ] Telemetry events added; gates S1–S8 recorded honestly (§15)

## Sources

- Skill trees & talent design — jobs, topologies, node anatomy, UX:
  https://gamedesign.gg/articles/skill-trees-and-talent-design/?utm_source=share&utm_medium=social&utm_campaign=article-share&utm_content=skill-trees-and-talent-design
- Skill trees that make builds, not shopping lists — topology, node mix,
  conditional stats, three-builds-first:
  https://gamedesignerx.com/blog/skill-trees-that-make-builds-not-shopping-lists
- Skill trees — branching unlocks, scarcity 40–70%, respec is grace:
  https://hayao.dev/docs/codex/system-skill-trees
- Implementation blueprint — topology→budget→tiers→gating→respec→instrument:
  https://teemo.dev/game-design/concepts/skill-trees/systems/implementation-blueprint/
- Definitions & core mechanics — scarcity law, share-owned:
  https://teemo.dev/game-design/concepts/skill-trees/systems/definitions-and-core-mechanics/
- Respec & build flexibility — Diablo arc, price in minutes:
  http://teemo.dev/game-design/concepts/skill-trees/systems/respec-and-build-flexibility/
- Build diversity & per-node power budget — additive vs multiplicative,
  trap/dominant nodes, entropy:
  https://teemo.dev/game-design/concepts/skill-trees/systems/build-diversity-and-per-node/
- Skill tree UX/UI — glance budget, search as verdict:
  https://teemo.dev/game-design/concepts/skill-trees/systems/ux-ui-and-accessibility/
- Skill tree design: real choices, respecs, dead ends — validator sketch:
  https://gamedevsuperpowers.com/lessons/skill-trees/
- Last Epoch skill design (developer) — per-skill trees, not completable:
  https://www.lastepochtools.com/news/article/skills-to-pay-the-bills-1333
- Last Epoch skill design process (developer post):
  https://steamcommunity.com/games/899770/announcements/detail/541107672579049330
- Hades core loop & combat inputs — five verb sockets, additive pool:
  https://teemo.dev/game-design/hades/systems/core-loop-and-combat-inputs/
- Hades damage math — additive %, crit multiplier, flat per-hit:
  https://teemo.dev/game-design/hades/systems/damage-and-build-math/
- Alabaster Dawn skill tree & gems guide — per-weapon trees, Combat Arts:
  https://games.gg/alabaster-dawn/guides/alabaster-dawn-skill-tree-and-gems-guide/
- Ability/cooldown design — limiter kinds, charges, refusal reasons:
  https://www.strayspark.studio/blog/ability-buff-system-action-rpgs-ue5
- Choice overload in games — complexity/uncertainty, progressive disclosure:
  https://simplyputpsych.co.uk/gaming-psych/why-too-much-choice-makes-games-feel-like-work
- Decision paralysis — stagger/curate/default/chunk:
  https://hayao.dev/docs/codex/antipattern-decision-paralysis
- Skill tree screen UI — path cost, trial allocation, states:
  https://www.uichallenges.design/challenges/game_skill_tree_screen
