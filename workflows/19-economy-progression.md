# 19 — Economy & Progression Workflow (Levels, Crystals, Forms, Sanctuaries)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project:** Eclipsia — story-driven dark-fantasy action RPG, Blazium 0.9.149 / GDScript,
> 3D isometric pixel-texture, Android mobile-only, open world with an ordered main-quest chain.
> **Process authority:** `game/docs/MASTER_AGENT_INSTRUCTIONS.md`;
> story/design truth: `gdd-canon.md`. On conflict, those win over this file.
> **Labels used everywhere:** **(L)** locked Eclipsia rule from canon/brief ·
> **(A)** assumption stated in the brief, not yet a Neonyne gate decision ·
> **(S)** sourced starting point from a cited guide · **(P)** proposal in this file,
> to be tuned by spreadsheet + playtest. Never present (A)/(S)/(P) as canon.

## 1. Purpose and non-goals

Design, implement and tune an economy that makes Elyra feel stronger because she
*learned and chose*, not because she farmed or bought power:

1. **No conventional gear (L).** No swords/armour drops, no rarity loot treadmill,
   no vendor-trash. Power comes from levels + crystal progression + form mastery.
2. **Level cap 50 (L, brief).** Levels are pacing and permission, not the whole game.
3. **Crystal-shard forms (L):** Dual Blades / Sword / Scythe first; shards visibly
   assemble into the form (never a solid standalone weapon sprite); each form has
   **3 skills + 1 ultimate**; the ultimate enhances the form, damages enemies, and
   **also damages Elyra herself, never below 1 HP** (canon §32 / master ruling 4).
4. **Sanctuaries (L):** death returns Elyra to the last sanctuary; free
   sanctuary-to-sanctuary fast travel once discovered.
5. **Premium, no ads / no IAP (A).** This file assumes a paid game with no rewarded
   ads, no premium currency, no energy/stamina timers, no paid skips. If Neonyne
   changes the business model, §5 and §11 must be re-approved — do not quietly
   bolt a hard currency onto a tuned premium economy.
6. **Regional-band scaling (L direction):** the open world is readable by place;
   a dangerous region stays dangerous until Elyra is ready, and returning stronger
   must visibly feel stronger.

**Non-goals:** live-service retention loops, dailies/weeklies, battle passes,
gacha, player trading, auction houses, seasonal currencies. A premium story game
still has an economy — prices, rewards and upgrade costs decide pacing and whether
choices mean anything — but its only goals are fun and pacing (S: DEV economy guide).

## 2. The three resources (and only three)

Keep the wallet legible on one screen. Every extra currency is a tax on a mobile
player's attention and a new inflation surface.

| Resource | Spent? | Earned from | Buys | Job |
|---|---|---|---|---|
| **XP / Level 1–50** (L) | No — accumulates | Quests (majority), kills, exploration, bosses | Automatic stat growth + 1 skill point/level (P) | Pacing: "am I ready for this region?" |
| **Crystal essence** (P name; crystal progression is L) | Yes | Bosses, corrupted elites, sanctuary rites, first-clear side quests, exploration shards | Form tiers, skill-tree capstones, ultimate upgrades, sanctuary attunements | Choice: "which form of strong am I?" |
| **Coin** (P) | Yes | Quests, selling gathered materials, chests, NPC gifts | Consumables, services, cosmetics, respec (cheap), map/lore items | Friction & flavour: small decisions between big ones |

Rules:

- **No conversion coin → crystal essence, and no crystal → XP (P).** One-way or
  no conversion is what stops a farmable soft currency from buying scarce
  progression (S: virtual-economy guides). If a conversion is ever added, cap it
  hard and re-run §10 simulation first.
- **XP is never lost on death, never spent, never bought (P).** Losing levels is
  the fastest way to make a story player quit; death already costs position/time.
- **Crystal essence is finite-by-design but not missable-forever (P):** the total
  earnable in a chapter must exceed the cost of a focused build (§5.3), and any
  missed source must have a later, slower repeatable route (corrupted-elite
  respawns at sanctuaries, §6) so a player can never soft-lock their build.
- **Coin must always have a sink (S).** A currency with no repeatable, desirable
  sink inflates until rewards feel meaningless. Coin sinks scale with wealth
  (consumable tiers, cosmetics, sanctuary restoration) — §5.2.

## 3. XP curve: design time-to-level first, numbers second

### 3.1 Method (S + P)

An XP requirement means nothing until divided by how fast XP is earned:
`time-to-level (TTL) = XP-to-next ÷ XP-rate-at-that-level` (S: progression-curves
definitions; Carve XP guide). So the workflow is:

1. **Pick TTL targets by level band** (how the game should *feel*).
2. **Pick a curve shape** for XP-to-next. Power curves `base × level^k` with
   k ≈ 1.5–2.2 are the RPG staple; exponential curves get very steep near the cap;
   linear curves make late levels feel bunched (S: Carve). For a 50-cap story game,
   a gentler k is right because quest XP, not kill XP, is the main faucet (§8).
3. **Derive the faucet** (quest/kill/boss XP) from TTL, not the other way round.
4. **Round to readable numbers** — two significant figures; players see these (S).
5. **Flag walls:** any level taking >1.6× the previous level's TTL (after the
   first few) is investigated by hand (S: Carve). A wall is usually a rounding
   jump, a faucet that stopped growing, or a zone change.
6. **Solve for total length** by adjusting k/base until cumulative TTL hits the
   target runtime; total time grows monotonically with k, so this converges fast (S).

### 3.2 Worked example (P — all numbers to tune)

**TTL targets (P):** level 2 inside the first few minutes (teach the loop),
~12 min/level at level 5, ~21 min at 10, ~32 min at 20, flattening near
~45 min/level late. Formula used for the table:
`TTL_minutes(L) = 3 + 45 × (1 − e^(−(L−1)/18))`.
Early levels fast, milestone reward every ~5 levels, no reward gap longer than
~15 minutes of play early on (S: XP-curve tricks guide).

**Curve (P):** `XP_to_next(L) = round2sf(80 × L^1.40)`, cap 50.

| Level L | XP to next | TTL target | Implied XP/hour | Cumulative XP | Cumulative hours* |
|---:|---:|---:|---:|---:|---:|
| 1 | 80 | 3.0 min | 1,600 | 80 | 0.1 |
| 2 | 210 | 5.4 min | 2,320 | 290 | 0.1 |
| 5 | 760 | 12.0 min | 3,811 | 1,980 | 0.6 |
| 10 | 2,000 | 20.7 min | 5,795 | 9,360 | 2.1 |
| 15 | 3,500 | 27.3 min | 7,685 | 23,860 | 4.2 |
| 20 | 5,300 | 32.3 min | 9,833 | 46,760 | 6.7 |
| 25 | 7,200 | 36.1 min | 11,954 | 78,960 | 9.6 |
| 30 | 9,400 | 39.0 min | 14,456 | 121,560 | 12.7 |
| 35 | 12,000 | 41.2 min | 17,478 | 175,360 | 16.1 |
| 40 | 14,000 | 42.8 min | 19,606 | 241,360 | 19.6 |
| 45 | 17,000 | 44.1 min | 23,132 | 318,360 | 23.3 |
| 49 | 19,000 | 44.9 min | 25,405 | 390,360 | 26.2 |

\* Cumulative hours = sum of TTL targets to *finish* that level, assuming the
player earns at the implied rate (main quest + a normal share of side content).
**Total to cap ≈ 390,360 XP ≈ 26 hours at target pace (P).** A main-story-only
player should reach the finale around level 42–46 in ~20–24 h; cap 50 is for
side-quest/exploration players, not a requirement to see the ending (P). If the
story grows, stretch TTL targets — do not just raise k, which punishes late game.

Sanity checks to run on any retune (S/P):

- Level 2 in ≤5 min, level 5 in ≤45 min of first-session play.
- No TTL wall >1.6× previous level (levels ≥5).
- Last 5 levels together ≤25% of total XP (avoid the "final level is a third of
  the game" trap seen in steep curves, S).
- Chapter-end level bands (§6.2) reachable on main quest + ~30% side content,
  without repeat-kill farming. This is the anti-grind contract (§7).

### 3.3 Stat growth per level (P)

Levels must be *felt* but must not outrun regional bands. Proposal: smooth
percentage growth, no breakpoints hidden in the level itself (breakpoints live
in the skill tree, §4):

```text
MaxHP(L)   = round(120 × 1.045^(L-1))    L1=120, L10≈178, L20≈277, L30≈430, L50≈1,037
BaseDPS(L) = 18 × 1.05^(L-1)             L1=18,  L10≈28,  L20≈46,  L30≈74,  L50≈197
```

- Player damage grows ~5%/level, HP ~4.5%/level; enemy HP/damage in a band grow
  at the same rate *inside* the band so on-level TTK stays in its target range
  (§10.2). If enemy HP grows faster than player DPS, TTK creeps up every level
  and the game feels spongier the longer it runs (S: balancing guide).
- **Damage formula: ratio/divisive, not subtractive (P/S).** Subtractive
  `damage − armour` collapses under long progression (hits fall to 1 or explode).
  Use `final = raw × 100 / (100 + defence)` style mitigation with a defence cap,
  so +defence always helps and never grants immunity.
- **Level-difference modifier, capped (P):** fighting above your band hurts,
  fighting below it is satisfying, but neither is binary:
  `modifier = clamp(1 + 0.06 × (attacker_level − defender_level), 0.55, 1.60)`.
  A +5-level enemy deals ~30% more and takes ~23% less — scary, not impossible;
  returning 10 levels later you deal 60% more — a clear return-and-conquer payoff
  without one-shotting story content. Tune the 0.06; keep the caps.

### 3.4 Implementation notes (Blazium/GDScript)

- Ship the curve as a **generated table in a data resource** (CSV/JSON → `.tres`),
  not a formula evaluated ad hoc in gameplay code, so designers can hand-adjust
  milestone levels and the sheet stays the source of truth (S: implementation
  blueprint). Store **cumulative XP** on the save; derive level from the table.
- `grant_xp()` must loop over multi-level jumps (a boss + quest turn-in can cross
  several levels), firing unlocks per level, then route overflow at cap (§4.4).
- All faucet multipliers (catch-up, rested, difficulty) apply to the *grant*,
  never rewrite the table.

## 4. Skill tree: forms are the build

### 4.1 Structure (P, on L form skeleton)

Three form trunks (Dual Blades / Sword / Scythe) + one shared Elyra trunk
(dash, sanctuary, survival, exploration). Each form trunk: its 3 skills (L),
each skill with 2–3 upgrade nodes, 1 ultimate node chain (L), and 1 capstone.
Shared trunk: verb/rule nodes only (extra dash charge, longer i-frames,
sanctuary attunement slots), no raw +damage.

Design rules (S: skill-tree guides):

- **Scarcity creates identity.** A player should afford ~40–70% of the whole
  tree in one playthrough — enough to specialise, not to complete. A tree you
  eventually own entirely is a shopping list, not a build.
- **Capstones are mutually exclusive in effect** (P): e.g. Dual Blades capstone
  "shards orbit and strike on dash" vs Scythe capstone "harvested enemies refund
  ultimate charge" — you can unlock both late, but only *attune* one capstone
  per form loadout at a sanctuary. Exclusivity at the top, freedom at the bottom.
- **Node mix ≈ 50% stat / 30% verb / 15% rule / 5% capstone by count,** but verb
  and rule nodes hold most of the power budget (S). Convert flat stats to
  conditional stats where possible (`+30% vs enemies above 80% HP` = an opener
  build; `+30% below 30% HP` = an executioner build) — conditionals create
  builds, flats create arithmetic.
- **No filler gates:** burying the good node behind 8 tax nodes reads as grind.
  Depth ≤5 tiers per trunk, one cross-link per tier (S: three-trunk default).
- **Write the three builds first** (P): "I stay mobile, Dual Blades, never stop
  dashing" / "I plant with Sword and trade hits behind shard guard" / "I sweep
  crowds with Scythe and spend HP on ultimates." Every node must serve a build
  sentence or be cut.
- **Respec is grace (S):** free at any sanctuary (P), coin cost only if playtests
  show build-hopping trivialises bosses — and even then, cheap and flat, never
  scaling with level. A tree players fear to touch is a tree they ignore.
  Premium story game: experimentation is content.

### 4.2 Points economy (P)

- **1 skill point per level** → 49 points by cap, plus 1 point at each form
  unlock (story beat, L unlocks: Ch1 Dawnbrand, Ch2 Cinder Halo, Ch4 Umbral
  Lance, Ch8 Eclipse Requiem are story/skill beats — keep them story-gated,
  never purchasable).
- Tree size target: ~75–85 purchasable nodes total, so 49 points ≈ 60% —
  inside the 40–70% scarcity band (S). Crystal essence (§5) gates the top
  tiers so points alone cannot rush a capstone in Chapter 2.
- Early game: points arrive faster than meaningful choices (levels 1–5 in
  ~40 min) — front-load shared-trunk verb nodes so first spends feel great.

### 4.3 Ultimates and self-damage (L mechanic, P numbers)

Ultimate = form enhancement window + burst, paid partly in Elyra's own HP.
This is the signature risk/reward verb; tune it as an economy, not just a cooldown:

```text
Ultimate charge: 0–100, gained by dealing damage (1 per 1.5% of enemy max HP dealt, P),
                 small gain on perfect dash/parry, none from taking damage (P —
                 do not reward getting hit).
Activation:      requires 100 charge; enhances form for 12 s (P): +40% damage,
                 skills gain their enhanced behaviour, shards visibly multiply.
Self-damage:     8% of max HP on activation + 1.5% max HP/s while enhanced (P),
                 total ≈ 26% max HP if the window runs full. NEVER below 1 HP (L).
                 Self-damage cannot be mitigated by defence/difficulty (P), but
                 Story difficulty halves it (§9).
Refund rule:     kills during the window refund 1% max HP each, cap 10% (P) —
                 aggression is the sustain, hiding is not.
```

QC traps: ultimate at 1 HP must still activate (L floor); self-damage must not
trigger death, death-cam, or "killed by" telemetry; charge must not persist
through death at full (proposal: keep 50%, so death is a setback, not a reset);
boss phase transitions must not eat the enhanced window unfairly (pause drain
during boss cutscene/phase invulnerability, P).

### 4.4 After cap 50 (P)

Overflow XP converts to coin at a poor rate and to a cosmetic "radiance rank"
counter with sanctuary/cosmetic unlocks only — no power. Post-cap power creep
would invalidate regional bands and boss tuning. (Prestige/paragon power is a
live-service tool; this is a story game, A.)

## 5. Crystal & coin economy: sources and sinks

### 5.1 Method (S)

List every source (faucet) and sink (drain) per currency, note whether each is
**capped/one-time or open-ended/repeatable**, and whether the sink **scales**
with the player. Balance is the ratio: source-to-sink near 1.0 in steady state;
>1 early (saving feels good), sustained >1 late = inflation, sustained <0.8 =
pinch and churn (S: currency-system guides). For a finite premium game, also
check the **lifetime totals**: total earnable vs total sink cost across a whole
playthrough, for story-only / typical / completionist players.

### 5.2 Source/sink tables (P)

**Crystal essence — sources**

| Source | Type | Share of chapter income (P) |
|---|---|---:|
| Boss / corrupted-god first kill | One-time, large | 35% |
| Corrupted elites (first kill) | One-time, medium | 25% |
| Side-quest first completion | One-time, small–medium | 20% |
| Exploration shard clusters / hidden sanctuaries | One-time, small | 15% |
| Corrupted-elite respawn (sanctuary rite, §6) | Repeatable, slow, diminishing | 5% (catch-up only) |

**Crystal essence — sinks**

| Sink | Cost shape (P) |
|---|---|
| Form tier upgrades (10 tiers/form) | Geometric: `round(20 × 1.55^(tier−1))` = 20, 31, 48, 74, 115, 179, 277, 430, 666, 1,033; one form maxed ≈ 2,873 |
| Skill-tree top tiers / capstone attunement | Flat per node, chapter-gated |
| Ultimate upgrades (charge rate, window, refund) | Geometric, 5 ranks |
| Sanctuary attunements (extra heal charges, map reveal, rested bonus) | One-time per sanctuary tier |
| Cosmetic shard trails / cloak trims | Late-game surplus sink, no power |

Worked lifetime check (P): maxing all three forms costs ≈ 3 × 2,873 = 8,619
essence before capstones/ultimates. Set total earnable across 12 chapters at
≈ 11,000–12,000 for a completionist, ≈ 7,500 for a typical player, ≈ 5,000
story-only. Result: typical player maxes one form + takes a second to tier ~7;
completionist maxes everything and still has a cosmetic sink; story-only player
maxes their main form — **nobody is blocked from finishing, nobody must farm.**
Re-derive these totals from the actual chapter/quest count in the sheet (§10);
the ratios are the design, the totals are arithmetic.

**Coin — sources:** quest rewards, chests, selling gathered herbs/materials
(gathering is flavour, never required), NPC gratitude. **Coin — sinks:**
consumables (heal draughts, antidotes, shard-oil buffs), inn/food scenes
(story + rested bonus), map/lore purchases, sanctuary restoration (visual +
attunement unlock), cosmetics, respec if ever priced. Coin income scales with
region band so prices can scale too; keep a basic heal draught at ~2% of a
typical hour's coin income at every band (P) so consumables never become
either free or unaffordable.

### 5.3 Chapter budget rule (P)

For each chapter, the sheet must show: essence earnable (story / typical /
completionist), essence cost of the intended build step that chapter, and the
running balance. **Gate: story-only balance never goes negative against the
intended step, and typical-player surplus never exceeds one full form tier.**
That single rule prevents both "I had to grind" and "currency is meaningless".

## 6. Regional scaling & sanctuaries

### 6.1 Bounded hybrid scaling (S + P)

Full level scaling makes every region feel the same and can make levelling feel
pointless or even harmful; fully fixed levels make out-of-order exploration a
wall. The strong default for open-world single-player RPGs is **bounded hybrid**:
each area has an authored level band, encounters adjust only inside that band,
adjustment freezes/reduces after discovery, and a few deliberately over- and
under-levelled places are preserved (S: level-scaling comparison).

Eclipsia implementation (P):

```text
enemy_level = clamp(player_level + encounter_offset, band_min, band_max)
encounter_offset: fodder −2, standard 0, elite +2, boss = authored fixed level
freeze: once a sanctuary in the area is attuned, band_max stops rising for
        already-discovered sub-areas (returning feels like growth)
```

- Scale **composition before stats** (S): a higher-band version of a camp adds a
  corrupted variant, a shield-bearer, a second telegraph type — not just +HP.
  HP/damage inflation alone is the least expressive scaling.
- **Diegetic gating (L direction):** corruption density, enemy silhouettes,
  NPC warnings and sanctuary distance signal danger before numbers do. Optional
  quest-marker toggle exists (L); enemy level display is a settings toggle (P),
  default on for elites/bosses, off for fodder.
- Bosses and story encounters: **authored fixed level** (P), never scaled to the
  player. A boss you out-levelled by doing side quests should be easier — that
  is the reward for side content. A boss you rush under-levelled should be hard
  but beatable with skill + ultimate self-damage plays.

### 6.2 Chapter / region bands (P — align with writers' chapter plan)

| Chapter | Intended level band | Notes |
|---|---:|---|
| 1 (Briarford / West opening) | 1–10 | Dawnbrand beat; no corruption in plaza (canon) |
| 2 | 9–15 | Cinder Halo beat |
| 3–4 | 14–23 | Umbral Lance Ch4 |
| 5–6 | 22–31 | Mid-game form choice should be committed |
| 7–8 | 30–38 | Eclipse Requiem Ch8 |
| 9–10 | 37–44 | Second form near-max for typical player |
| 11–12 (finale) | 43–50 | Story-only ~44–46 must be viable; 50 = completionist |

Bands overlap by 2 levels so a player one chapter "behind" is challenged, not
walled, and catch-up (§7) closes the gap inside one session.

### 6.3 Sanctuaries as economy nodes (L + P)

Sanctuary = checkpoint, heal, level-up/skill spend, respec, form loadout +
capstone attunement, fast-travel node, rested-bonus source (P), corrupted-elite
rite board (repeatable essence catch-up, P). Resting respawns normal enemies
(S: bonfire pattern) — but **not** elites/bosses/quest targets, and respawned
fodder gives diminished XP/coin after the first clear of that sub-area (§7),
so rest-farming is never the optimal route. Death: respawn at last sanctuary,
keep XP/essence/coin/quest progress (P), lose position and 50% ultimate charge.
No corpse-run currency recovery — that tension belongs to a different game;
Eclipsia's tension is the ultimate self-damage decision, not wallet anxiety.

Fast travel is free and unlimited between attuned sanctuaries (L). Do not add a
travel fee sink; it punishes exploration, the exact behaviour side rewards fund.

## 7. Anti-grind contract

The promise (P, testable in QC §12): **a player who does the main quest and
roughly a third of side content is always inside the intended band, and no
repeatable activity is ever the fastest way to progress.**

Mechanisms:

1. **Quest XP is the majority faucet** (§8): ~55% main quest, ~20% side quests,
   ~15% bosses/elites/exploration, ~10% normal kills (P). Killing the same camp
   is deliberately the worst XP/hour in the game.
2. **Repeat-kill diminishing returns (P):** same spawn group, 2nd clear in a
   session 50% XP/coin, 3rd+ 25%, floor at 10% (never zero — zero feels broken).
   Resets on chapter advance or 30 min elsewhere.
3. **Over-level taper (P):** kills >5 levels below Elyra give 25% XP, >10 below
   give 10%. Under-level bonus: kills above band give +10% XP per level above,
   cap +50% — reward bravery, not farming.
4. **Catch-up (S + P):** if Elyra is below the current chapter band minimum,
   quest/kill XP × `clamp(1 + 0.10 × (band_min − level), 1, 1.6)` until she
   re-enters the band. Catch-up multipliers apply to grants, never the table,
   and switch themselves off — the player should never need to know the formula.
5. **Rested bonus, gentle (S + P):** resting/eating at a sanctuary or inn grants
   +25% kill/quest XP for the next 20 minutes of play, bankable to 60 min, no
   real-time accrual. (Real-time rested XP is a retention tool for live games;
   in a premium game it would punish binge-playing the story. Session-based only.)
6. **No daily/weekly anything (A).** No login rewards, no streaks, no energy.
   Content missed today is identical tomorrow.
7. **Side content is horizontal first (P):** side quests pay in essence, lore,
   cosmetics, attunements and build options before raw XP, so skipping them
   costs variety, not viability.

## 8. Quest & reward design

Reward every quest from the sheet, by band and type — never hand-type numbers
into quest data (P). Using §3.2's implied XP/hour at band level `L`:

| Reward type | XP formula (P) | Essence | Coin | Example at L20 (9,833 XP/h) |
|---|---|---|---|---:|
| Main-quest beat (~45 min) | 0.41 × XP/hour | Chapter budget | Medium | ≈ 4,050 XP |
| Side quest (~15 min) | 0.18 × XP/hour | Small–medium | Medium | ≈ 1,770 XP |
| Exploration discovery | 0.05 × XP/hour | Small (first time) | Small | ≈ 490 XP |
| Elite kill | 0.03 × XP/hour | Medium (first) | Small | ≈ 295 XP |
| Boss kill | 0.10 × XP/hour + story beat | Large | Large | ≈ 980 XP |
| Standard enemy kill | XP/hour × 0.10 ÷ 45 kills/h | — | Tiny | ≈ 22 XP |

Check the shares: in one on-band hour (1 main beat + 1 side quest + ~45 kills +
exploration) XP ≈ 4,050 + 1,770 + 990 + 490 ≈ 7,300, i.e. below the 9,833
target — headroom for elites/bosses and imperfect play, exactly as intended.
If playtest XP/hour runs >15% over target, cut kill XP first, quest XP last:
quests are the story, kills are the filler.

Reward presentation (P): show XP/essence/coin on quest complete with the level
bar animating; preview "next unlock" (skill point, form tier, capstone) on the
level-up card. Level-up is an event — brief slow-down, shard burst, sound, card
naming what improved (S) — not a number quietly changing. Full heal on level-up
only outside boss arenas (P), to avoid level-up-as-potion boss cheese; inside
boss fights, heal 25%.

Choice rewards (P): where a quest offers a choice, offer *build* choices
(essence vs cosmetic vs attunement) of equal sheet value, never "correct" power
vs flavour. Writers own the fiction; the sheet owns the equivalence.

## 9. Difficulty & accessibility

Difficulty changes **pressure**, never rewards (P): XP/essence/coin identical on
all settings, no achievement locks, no save-file marks. Shaming players out of
assists helps nobody (S: Celeste assist-mode analysis).

Presets (P) + granular axes (S: action-RPG accessibility guide — presets for a
starting point, independent controls for the specific barrier):

| Axis | Story | Standard (default) | Hard |
|---|---|---|---|
| Enemy damage | ×0.6 | ×1.0 | ×1.35 |
| Enemy HP | ×0.85 | ×1.0 | ×1.15 |
| Telegraph floor | 0.65 s | 0.45 s (L floor) | 0.45 s (L floor — never below) |
| Ultimate self-damage | ×0.5 | ×1.0 | ×1.0 |
| Heal charges at sanctuary | +2 | base | base |
| Enemy aggression / simultaneous attackers | reduced | base (≤6 alive, ≤3 telegraphs, L) | base caps, faster recovery |

Granular assists, any preset (P): incoming-damage slider 50–150%, outgoing-damage
slider 75–150%, dash i-frame extension, soft auto-aim strength (L feature),
input-buffer display, game-speed 80–100% (accessibility, not a cheat), boss
retry from arena entrance vs sanctuary. Changing difficulty mid-game is free
and instant except inside a boss attempt (applies next attempt).

Hard mode must add *decisions*, not just HP (P): extra elite variants, tighter
ultimate-charge economy, fewer heal charges — spongier enemies alone is the
classic failure. New Game+ (P, post-launch scope): keep forms/cosmetics, bands
shift +8 levels, essence sinks become cosmetic/attunement only.

## 10. Balancing spreadsheet method

### 10.1 One source of truth (S + P)

Every gameplay number lives in tables with units — one row per thing, one column
per stat — never scattered across prefabs/scripts/level files (S: balancing
guide). Sheets (CSV in repo, exported to Blazium resources by script):

```text
01_levels.csv      level, xp_to_next, cum_xp, ttl_target_min, xp_per_hour, hp, base_dps, skill_points_cum
02_forms.csv       form, tier, essence_cost, damage_mult, skill_unlocks, ult_params
03_skills.csv      node_id, trunk, tier, cost_points, cost_essence, type(stat/verb/rule/capstone), effect, build_sentence
04_enemies.csv     enemy_id, role(fodder/standard/elite/boss), band_min, band_max, hp, dps, xp, coin, essence
05_quests.csv      quest_id, chapter, type, band_level, xp, essence, coin, est_minutes, xp_per_hour_check
06_economy.csv     chapter, essence_in(story/typical/completionist), essence_out_intended, balance, coin_in, coin_out, ratio
07_encounters.csv  encounter_id, area, band, composition, threat_points, ttk_total, ttd, verdict
08_difficulty.csv  axis, story, standard, hard, assist_range
```

Export rule: gameplay code reads only exported resources; a balance change is a
CSV edit + export + sheet-version bump in the commit message. No hard-coded
HP/damage/XP in GDScript (QC grep, §12).

### 10.2 Combat math targets (S + P)

```text
Expected DPS  = damage_per_hit × hits_per_second × (1 + crit_chance × (crit_mult − 1))
Effective DPS = Expected DPS × uptime × accuracy × mitigation_factor
TTK           = enemy_effective_HP ÷ player_effective_DPS
TTD           = player_effective_HP ÷ enemy_effective_DPS   (and hits-to-die)
```

- **Uptime matters:** a sheet that assumes attacking 100% of the fight overstates
  DPS by 30–50% and ships sponge enemies (S). Use uptime 0.55 (Dual Blades),
  0.45 (Sword), 0.50 (Scythe) as starting values (P), replaced by playtest
  measurement (§11).
- **TTK targets, on-level, Standard (P, from S ranges):** fodder 1–3 s,
  standard 4–8 s, elite 15–25 s, boss phase 45–90 s. Derive enemy HP from
  `HP = effective_DPS_at_band × target_TTK`, never guess HP then hope.
- **TTD targets (P):** standard enemy kills Elyra in 6–8 hits early, 5–7 late;
  elite 4–5 hits; boss heavy attack 3 hits, light attack 6+. Fair = player TTK
  clearly shorter than enemy TTD, with room for mistakes (S).
- **Spike check (S):** plot total encounter TTK per area/chapter; any area
  >1.6× neighbours is a wall until proven otherwise.
- **Change by halves/doubles first (S):** a 5% tweak is invisible in playtest.
  When a number is wrong, ×2 or ÷2, play, then close in.

### 10.3 Simulation before playtest (S + P)

Spreadsheet cells give one answer; play has randomness. Before each chapter
locks, run a Monte-Carlo script (Python, in repo) over three player archetypes
— story-only, typical, completionist — with randomised quest completion, deaths,
ultimate usage and uptime drawn from playtest distributions. Outputs: level at
each chapter gate (p10/p50/p90), essence balance curve, coin balance, deaths
per boss. **Gate (P): p10 story-only player enters every chapter inside its
band; p90 completionist never exceeds band_max + 3.** Simulation catches economy
problems before players do (S); playtest then checks what math cannot — feel.

## 11. Telemetry & playtest

### 11.1 Telemetry (P; privacy-first, premium game)

Local-first: counters stored in the save, shown to the player in a journal page;
any upload is opt-in, anonymous, and documented. No ads/IAP means no retention
telemetry is needed — measure *where the design fails*, not whether players return.

Events (name, key payload, question it answers — pattern S: telemetry guides):

| Event | Payload | Question |
|---|---|---|
| `level_up` | level, chapter, playtime, xp_source_mix | TTL real vs target; wall levels |
| `quest_complete` | quest_id, level, minutes, deaths | Reward/hour; under/over-level entry |
| `player_died` | area, killer_id, level, band, ult_charge | Under-scaled vs out-played |
| `boss_attempt` | boss_id, attempt_n, duration, hp_left, ult_uses | Gate pass rate; self-damage deaths (≈0 required) |
| `essence_spent` | node/tier, balance_before/after | Sink health; hoarding vs starvation |
| `skill_picked` | node_id, offered_context, respec_count | Pick rate; dead nodes; trap choices |
| `form_used` | form, minutes, kills | Form balance; one-form dominance |
| `sanctuary_rest` | sanctuary_id, level, balance | Farm loops; travel patterns |
| `difficulty_changed` | from, to, chapter, deaths_recent | Where Standard fails players |

Derived KPIs with alert thresholds (P): median TTL per level vs target (±25%);
% players entering chapter below band_min (<10%); boss median attempts
Standard 2–5, p90 ≤12; essence balance at chapter end (typical) within one
tier cost; respec rate >0 (healthy experimentation) but <1/chapter median;
form usage share no form >60% of combat time across the cohort.

### 11.2 Playtest protocol (P)

1. **Internal:** Autowork/headless bot runs scripted routes per chapter —
   verifies faucets fire, no negative balances, no soft-locks. Bots prove
   arithmetic, never feel.
2. **Fresh-eyes human:** 5–7 players per chapter milestone, think-aloud,
   record deaths/drop-off/session length (S: difficulty-balancing workflow).
   At least 2 non-action-RPG players (Story difficulty must work) and 1
   completionist (economy ceiling must hold).
3. **Death-rate rule (S/P):** >40% of Standard players dying >5 times on one
   non-boss encounter → reduce pressure (composition first, stats second) or
   add a sanctuary/heal charge before it.
4. **Grind audit:** ask every tester "did you ever repeat content to get
   stronger?" Any yes is a bug against §7, filed with their level/band data.
5. Makers never self-QC balance claims (master directive): the person who tuned
   a chapter does not sign its balance gate.

## 12. QC checklist (PASS / FAIL / NOT RUN, per chapter)

**Curve & faucets**
- [ ] TTL table regenerated from sheet; no wall >1.6× (levels ≥5); level 2 ≤5 min in a fresh save.
- [ ] Story-only simulation p10 enters chapter in-band; completionist p90 ≤ band_max+3.
- [ ] Quest rewards all sheet-derived; no hand-typed XP/essence/coin in quest data (grep).
- [ ] Multi-level grant, cap overflow, catch-up on/off, rested expiry all unit-tested.

**Economy**
- [ ] Chapter essence budget: story balance ≥0 vs intended step; typical surplus ≤1 tier.
- [ ] No coin→essence or essence→XP conversion exists in code/UI.
- [ ] Repeat-kill diminishing returns + over-level taper verified in-game; rest-farm XP/hour < quest XP/hour.
- [ ] Balances cannot go negative; spend is atomic (no partial tier purchase); save/load preserves balances exactly.

**Forms / ultimates / tree**
- [ ] Each form: 3 skills + ultimate present; shards visibly assemble (freeze-frame countable-shards test, canon §32).
- [ ] Ultimate at 1 HP activates, self-damage never kills, never triggers death telemetry.
- [ ] Respec free at sanctuary, refunds points + essence exactly, capstone attunement exclusive.
- [ ] No node is a strict upgrade of its neighbour; pick-rate dead nodes reviewed after playtest.

**Scaling / sanctuaries / difficulty**
- [ ] Enemy level always inside band; boss level fixed; freeze-after-attunement works.
- [ ] Death → last sanctuary, progress kept, 50% ult charge; fast travel free both ways.
- [ ] All difficulty presets + assists change pressure only; rewards identical; telegraph floor never <0.45 s.
- [ ] ≤6 enemies alive, ≤3 simultaneous telegraphs in every encounter (L caps).

**Proof**
- [ ] Headless Autowork run + real-renderer capture inspected internally (master ruling 1; sent to Neonyne only on ask).
- [ ] Playtest report with TTL/death/balance numbers attached; independent reviewer sign-off.
- [ ] Sheet version, simulation output and telemetry snapshot committed with the balance change.

## 13. Open proposals for Neonyne / studio decision

Labelled (P)/(A) — none of these are canon until decided:

1. **(A) Premium, no ads/IAP** — confirm; it shapes every sink in §5.
2. **(P) Currency names:** "crystal essence" and "coin" are placeholders; writers
   to name within lore (white crystal is Elyra/sanctuary only, canon — essence
   must not read as harvesting Elyra).
3. **(P) Runtime target:** ~26 h to cap at target pace, finale viable at 44–46.
   If chapters run longer, stretch TTL, not k.
4. **(P) Death penalty:** position + 50% ult charge only. Harder option
   (coin loss %) available as a Hard-mode toggle, never default.
5. **(P) Rested bonus:** session-based +25%/20 min from sanctuary rest/food.
6. **(P) Post-cap:** cosmetic radiance ranks only, no power paragon.

## Sources

Own wording throughout; sources informed method and starting ranges only.

- XP curve by play time, power-curve shapes, rounding, wall detection, solving for length: https://www.getcarve.app/guides/xp-curve-level-progression-formula
- XP curve calculator, exponent effects, cumulative vs per-level cost: https://calcimator.com/calculators/creative-media/xp-curve
- Level-50 curve pacing examples, early-level generosity: https://gameidealab.com/xp-level-curve-calculator
- Requirement vs cumulative curve, TTL identity, faucet/soft-cap vocabulary: http://teemo.dev/game-design/concepts/progression-curves/systems/definitions-and-core-mechanics/
- Progression implementation blueprint, multi-level grants, rested defaults: https://teemo.dev/game-design/concepts/progression-curves/systems/implementation-blueprint/
- Fast early levels, catch-up XP, milestone rewards, level-up as event: https://aigamedev.ai/tutorials/xp-curve-formula/
- Currency systems, sources/sinks, source-to-sink ratio, inflation: https://heroiclabs.com/blog/how-in-game-currencies-work-and-why-live-economies-break/
- Economy design method, premium games have economies too: https://practicaldev-herokuapp-com.freetls.fastly.net/aplusgamesstudio/game-economy-design-currencies-sources-and-sinks-2g80
- Virtual economy design, capped vs open-ended sources, scaling sinks: https://moonetix.com/academy/monetization/virtual-economy-design
- Economy loops, simulation catching problems early: https://dev.to/hiroshi_takamura_c851fe71/how-to-design-a-game-economy-sources-sinks-loops-and-balance-j05
- Source-to-sink ratio bands, late-game inflation control: https://www.eshannaithani.com/blogs/unity-mobile-game-economy-design
- Level scaling vs fixed enemies, bounded hybrid scaling: https://pcnmobile.com/level-scaling-vs-fixed-level-enemies-which-rpg-system-is-better/
- Enemy level scaling variations (zone-locked, lagged, optional upscaling): https://compendium.tallmove.com/scaling/enemy-level-scaling
- Anti-grind signs, rested XP, quest-led levelling, skippable chores: https://worldofclaudecraft.com/mmorpgs/no-grind
- Skill-tree scarcity, exclusivity, respec as grace: https://hayao.dev/docs/codex/system-skill-trees
- Skill-tree pillars, node quality, breakpoints over +1% filler: https://gamineai.com/blog/how-to-design-skill-trees-and-progression-systems-that-keep-players-hooked
- Tree topology, node-type mix, conditional stats, three-builds-first: https://gamedesignerx.com/blog/skill-trees-that-make-builds-not-shopping-lists
- Skill trees as sacrifice/identity vs pacing split: https://gamedesign.gg/articles/skill-trees-and-talent-design/?utm_source=share&utm_medium=social&utm_campaign=article-share&utm_content=skill-trees-and-talent-design
- Balancing tables with units, DPS/TTK, TTK target bands, simulation percentiles: https://mythstead.com/game-balancing
- Power curve, TTK/TTD targets, spike check, double-or-halve tuning: https://aigamedev.ai/tutorials/difficulty-curve-game-design/
- Effective DPS with uptime/accuracy, deriving HP from TTK: https://skillmd.com/skills/bindaksu/gamedev-combat-designer
- Damage formula families, expected damage, TTK workflow: https://www.moddb.com/members/sujoy1790840510/blogs/the-math-behind-game-balance-damage-formulas-explained
- Difficulty tuning workflow, death-rate thresholds, externalised tuning data: https://buildwithaitoday.com/track/gamedev/learn/gd-difficulty_balancing
- Granular assists, presets plus independent controls in action RPGs: https://www.cloudspress.com/how-to-make-combat-more-approachable-in-action-rpgs-without-removing-the-challenge/
- Celeste assist mode, no punishment framing: https://www.marty64.net/vg101/pages/case-studies/celeste-assist-mode.html
- Telemetry event-schema pattern (event, payload, question): https://teemo.dev/game-design/dead-cells/systems/telemetry-analytics-and-balance-method/
- Metrics-driven balance, pick rate conditioned on offer: https://teemo.dev/game-design/slay-the-spire/systems/telemetry-analytics-and-balance-method/
- Bonfire checkpoint pattern, rest respawns enemies, death returns to checkpoint: https://en.wikipedia.org/wiki/Bonfire_(Dark_Souls)
