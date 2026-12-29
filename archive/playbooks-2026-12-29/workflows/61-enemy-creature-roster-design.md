# 61 — Enemy & Creature Roster Design

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: Roster owner: which enemies/creatures exist, combat jobs, composition, corruption stages, per-enemy cost. Ch1 proposal: 7 regular types + elite/rare/boss family reuse. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = roles/04 + roles/05; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**61 resolution:** Enemies are **2D sprites** (HD-2D cast family, 256×384 frame contract 8/16 dirs) — production spec pointer: **[121](121-hd2d-sprite-cast-contract.md) (new enemy-sprite spec)**; no 3D enemy models/rigs/skinning. Telegraphs are **RED** (fill+edge+pose/audio); purple = corruption/scarf only, never danger. #14101C + small red-cross heraldry (PB-D4). Damage robotics LOCKED for Elyra; black cloth gloves with gold trim (torn by damage).

## 0. Decision question and core verdict

**Decision question** `[Proposal framing, per 44 §1]`: In Eclipsia Chapter 1 on a landscape phone, with at most 6 enemies alive, at most 3 simultaneous telegraphs, a 0.45 s telegraph floor, 1 attack token in Chapter 1 (canon §5.7), and Elyra's Dual pure-crystal daggers (separate combat layer, 0 idle crystals; Sword/Scythe paused, PB-D2) as the live weapon system, how many distinct enemy types does Chapter 1 need so that every fight asks a new question…

### 0.1 The verdict, counted

`[Proposal]` **Chapter 1 needs 7 regular enemy types, 1 elite modifier, 1 rare-variant treatment, and 1 boss that reuses a regular enemy's family.** Not 12, not 20. The seven:

| # | Working name `[P]` | Job | First taught |
|---|---|---|---|
| 1 | Remnant Soldier | front-line chaser | opening battlefield |
| 2 | Husk Runner | rusher / charger | Briarford outskirts road |
| 3 | Grave Mite (pack) | swarm | orchard / field edge |
| 4 | Banner Warden | shield | ruin pocket, pre-Millow |
| 5 | Pool Acolyte | kiter / caster (ranged) | corruption-pool ruin |
| 6 | Standard Remnant | support (buffs pack) | Veywatch road / Aldenmere edge |
| 7 | Battlefield Brute | bruiser (mini-boss capable) | late Chapter 1 gauntlet |

Plus, not counted as new types: the **elite modifier** `[Canon: elite as modifier, §5.7]`, the **rare variant** `[Canon §5.6]`, and the **corrupted battlefield remnant boss** `[Canon §17.1]`, which is the large, phase-driven member of the remnant family (design owned by [18](18-boss-design.md), §6.9 below).

- Canon §5.7 already names ten roles (swarm, front-line, rusher, kiter, caster, shield, bruiser, support, summoner, sniper) plus elite as a modifier.
- With ≤6 bodies and ≤3 telegraphs `[Canon]`, variety cannot come from crowd size. It must come from composition: which 2–3 jobs are combined. Seven jobs give 21 pairs and 35 triples before terrain, ingress order, and elite/rare modifiers — more distinct fights than Chapter 1 has encounters `[Inference]`.
- Each enemy is a full production unit (2D sprite set per 121, animation set, VFX, audio, AI hookup, QC — §9). Seven is already the largest roster the studio can plausibly finish to `production` quality (58 §11A.1) for Chapter 1 without placeholders, given Neonyne-look-approved art is currently zero and Gate 1A was 0/2…
### 0.2 Roster growth across the three arcs

`[Proposal]` Growth is front-loaded with teaching, then slows; later chapters buy **combinations and regional families**, not raw count. Cumulative regular types (bosses excluded, elite/rare are modifiers, regional variants counted only when job or silhouette changes — §9.5):

| Arc | Chapters | New regular types | Cumulative | What the growth buys |
|---|---|---|---|---|
| Arc 1 | Ch.1 | 7 | 7 | the job alphabet, taught one at a time |
| Arc 1 | Ch.2 | +3 (sniper, summoner, splitter) | 10 | second-order problems; South thorn-beast family |
| Arc 1 | Ch.3 | +3 | 13 | East corrupted dragon-like line foreshadowed then met; church-hunter human enemies `[P]` |
| Arc 1 | Ch.4 | +2–3 | 15–16 | first god-touched tier; arc exam combinations |
| Arc 2 | Ch.5–8 | +8–10 (2–3/chapter) | 23–26 | North memory-echo family, artificial-being constructs, corrupted-god retinues |
| Arc 3 | Ch.9–12 | +6–8 (1–2/chapter) | 29–34 | Center reality-distortion family, entity-touched tier, finale recombinations |

`[Inference]` A finished game at roughly 30 regular types plus 12 chapter bosses and optional bosses is the right order of magnitude for this production model.

### 0.3 What "done" means for a roster entry

An enemy type is not done when its sprite set exists. It is done when: silhouette passes the black-shape test beside Elyra and its packmates (§7), telegraph language is unique in the roster (§7.4), it has been introduced alone before it is combined (§5), its EnemyDef validates (§11), and maker conformance + Neonyne look verdict (no independent art-QC gate; independent code QC for code/proof) pass it in a real Blazium capture at gameplay zoom (§12).

## 1. Locked inputs this roster is built inside

Summarised once, owned elsewhere; if any line here disagrees with canon or the owner Playbook, canon/owner wins and this file is the defect.

- `[Canon, D25 locked refs]` Elyra: white jaw-length bob, red eyes/gems, full gold halo, no ear units, no chest/side core, blue segmented spine core on the back (8 orbs as drawn, gold-framed), purple scarf wrap + long tail and inside lining (<15%), black variant-C combat gown (high slits, long side panels, bare arms, dress gold minimal, no centre panel), black cloth gloves with gold trim, armoured thigh boots with gold knee diamonds/bands, heeled. Her Dual short pure-crystal daggers (white, never purple) on a separate combat layer, 0 idle crystals; Sword/Scythe paused (D24/D26) — Dual is the only live form (3 skills + 1 ultimate);
- `[Canon]` Combat caps: ≤6 enemies alive, ≤3 simultaneous major telegraphs, telegraph floor 0.45 s, boss phases at 66% / 33% HP. Attack tokens: 1 in Chapter 1, 2 standard, 3 late-game (canon §5.7; enforcement owned by [17](17-enemy-ai.md)).
- `[Canon]` Colour law: white crystal = Elyra/sanctuary only; purple = corruption plus Elyra's scarf/lining; red = danger, Elyra's eyes/gems, and the small heraldic cross; #14101C + red cross = banners, route, church (chosen heraldry); blue = Elyra's blue segmented spine core on back (no chest core) (blue/navy allowed, PB-D4). Corruption is purple, is not an element, and never appears in Briarford plaza.
- `[Canon]` Corruption: an outside entity that consumes/overwrites the world; full corruption is irreversible and destroys original intelligence; early corruption can be slowed/stabilised, never reversed. Corrupted gods are killed in later chapters. Nia dies at the end of Chapter 3 shielding Elyra from a strong corrupted dragon-like monster;
- `[Canon]` World: five regions — West (humans/battlefield, opening; Briarford, Aldenmere, Millow, Veywatch Post), South (beastfolk), East (dwarves/dragons), North (elves), Center (mixed, artificial beings, ruined divine capital). Species concentrations are never exclusive except dragons in the East. Ordered main-quest chain with open soft gating only (D28: no borders/wall ring/story-flag load gate).
- `[Canon]` No conventional gear; progression is levels + crystal. Death returns Elyra to the last sanctuary; sanctuaries are no-aggro. Enemy levels are displayed; everything scales inside regional bands (numbers owned by [48](48-game-balance.md)).
- `[Canon]` Analysis/bestiary: attacking an enemy gradually reveals weakness/resistance; bestiary records region + named spawn areas + spawn conditions, never fake pinpoint spawns, and does not track defeat counts (canon §5.5). Roster consequence: every type needs a stable identity, habitat text, and weakness data (§11).
- `[Canon]` Rare variants: different appearance, stronger stats, roughly 5% random replacement in their region, more XP and better materials, subtle-but-readable visual difference with shape/glow redundancy (never colour alone), identified by appearance with **no marker** (canon §5.6). Numbers owned by [48](48-game-balance.md); the look rules are §9.6 here.
`[Unknown]` and flagged, not invented: final enemy names (writers), the Chapter 1 boss's exact appearance/mechanics (canon §17.1 says identity is locked, details are not), where the Chapter 3 dragon-like monster is met, and every per-enemy balance number.

## 2. Reference games — adopt / adapt / reject

- Take/adapt/reject verdicts retained as headings; research essay trimmed: 2.1 Hades (Supergiant) — adopt the regional alphabet, reject the reskin debt; 2.2 CrossCode / Alabaster Dawn (Radical Fish) — adopt job-vs-form, reject mandatory counters; 2.3 Death's Door (Acid Nerve) — adopt the miniature-exam introduction; 2.4 Children of Morta (Dead Mage) — adopt family/region identity, reject procedural dilution; 2.5 Hollow Knight (Team Cherry) — adopt reserved colour, reject count envy; 2.6 Diablo (Blizzard) — reject the affix-and-grind model.
- Sources for this section: 0 URL(s) retained (2026-12-27); file total 23 pre-trim URLs, none retained (§16) — re-verify before quoting (44).

## 3. Principles

### 3.1 An enemy is a question; a roster is a curriculum

`[Sourced]` Design guidance converges: give each enemy one job — swarmer tests movement, tank tests focus, ranged tests closing in, shielded tests angles, splitter tests priority — write every enemy as a card with the same fields so gaps show, and grow the roster introduce → combine → twist.

`[Proposal]` Eclipsia translation: every roster entry must state, in one sentence, the question it asks and the verb that answers it ("Can you stop hitting the front and move?" — flank/dash). If two entries have the same sentence, one is cut or merged. Fiction is the wrapper;

### 3.2 Five-to-ten jobs, sharply separated

`[Sourced]` A compact role vocabulary — tank, skirmisher, artillery, swarm, support — covers almost every action game; compositions (tank+artillery, support+swarm, skirmisher+tank) create the emergent problems, and roles that overlap muddy the read.

`[Proposal]` Eclipsia uses canon's ten-role alphabet (§4.1) because canon already adopted it, but separation is enforced the same way: adjacent jobs must differ in at least two of {range band, speed band, silhouette mass, telegraph shape, target priority}. A rusher and a front-liner that differ only in HP are one enemy wearing two names.

### 3.3 Difficulty from composition, never from hiding information

`[Canon + Proposal]` Escalation order is fixed: (1) combine known jobs, (2) change terrain/ingress, (3) elite modifier, (4) shorter recovery / tighter token pacing inside owner limits ([07](07-combat-design.md), [17](17-enemy-ai.md), [48](48-game-balance.md)).

### 3.4 Failure cases this file exists to prevent

- **Roster bloat** `[Inference from §2.1/§2.5]`: count grows faster than production/QC capacity; late types ship as candidates, placeholders creep back, and Chapter 1 never finishes. Detection: §12 job-coverage audit shows duplicate questions.
- **Palette swaps sold as variety** `[Sourced: Hades review §2.1]`: same silhouette, same job, new colour. Detection: black-shape test (§7.1) — if the swap is invisible in silhouette and job, it is a variant at best (§9.5), never a new type.
- **Every enemy does everything** `[Sourced: Diablo criticism §2.6]`: affixes/abilities smeared across the roster until no type has identity and the screen is unreadable. Detection: telegraph vocabulary audit (§7.4) — one shape, one meaning, one owner job.
- **Unreadable swarm on a phone** `[Inference]`: many small bodies plus thumbs, HUD, and iso occlusion hide the one wind-up that matters. Detection: worst-case capture test (§7.5) at gameplay zoom with 6 bodies and 3 telegraphs.
- **Same job, five costumes** `[Sourced: role-overlap warning §3.2]`: five chasers with different hats. Detection: the one-sentence question test (§3.1).
- **Support/spawner without priority read** `[Inference]`: a buffer or spawner the player cannot identify becomes invisible difficulty. Detection: priority-target test — a first-time player must point at the correct first target within 2 s of ingress (§12).
---

## 4. Combat-job taxonomy

### 4.1 The ten canon jobs, defined as roster contracts

`[Canon]` role names from §5.7; `[Proposal]` contracts below. Range and speed bands are relative to Elyra (1.0 = her speed / melee reach); exact numbers belong to [48](48-game-balance.md) and [17](17-enemy-ai.md).

| Job | Question it asks | Range | Speed | Mass vs Elyra | Priority |
|---|---|---|---|---|---|
| Front-line | Can you read a swing and punish recovery? | melee | ~0.8 | 1.0 | normal |
| Rusher | Can you sidestep a committed line? | melee, lunging | burst >1.0 | 0.9 | high when winding |
| Swarm | Can you clear space without tunnel vision? | melee | ~0.9 | 0.4–0.6 | low each, high as pack |
| Shield | Can you stop hitting the front? | melee | ~0.6 | 1.1, wide | normal |
| Kiter | Can you close distance under fire? | mid, retreats | ~0.9 | 0.9 | high |
| Caster | Can you leave the marked ground? | mid–far, rooted while casting | ~0.5 | 0.9 | high |
| Sniper | Can you break line of sight / dash the shot? | far | ~0.5 | 0.9 | highest |
| Support | Can you kill the multiplier first? | mid, behind pack | ~0.7 | 1.0, tall marker | highest |
| Summoner | Can you end the source, not the symptoms? | mid–far | ~0.5 | 1.1 | highest |
| Bruiser | Can you commit to a long punish window safely? | melee, wide arcs | ~0.6 | 1.5–1.8 | normal, space-denying |
| Elite (modifier) | Can you re-read a known job under pressure? | inherits | inherits | +10–15% scale `[P]` | raised |

Rules `[Proposal]`:

- One primary job per type. A secondary flavour is allowed only if it does not change target priority (e.g. a bruiser whose slam leaves a brief hazard is still a bruiser; a bruiser that also buffs the pack is two jobs and is cut in half).
- Kiter vs caster vs sniper are separated by *what the player does*: chase the kiter, vacate the caster's ground shape, break the sniper's line. If playtesters answer all three the same way, the roster has one ranged job with three costumes (§3.4).
- Support and summoner never share a pack with each other, and at most one of either per pack `[Canon §5.7: at most 1 support or summoner per pack]`.
- At most 2 same-answer roles per pack `[Canon §5.7]`; threat-budget composition (standard pack 8–12 points, peak 14–18) is canon working mechanics, owned numerically by [48](48-game-balance.md).
### 4.2 Jobs mapped to Elyra's forms — favoured, never mandatory (Dual live; Sword/Scythe rows spec-ready while paused, PB-D2)

`[Proposal]` Dual Blades = fast, close, many hits; Sword = balanced arcs and control; Scythe = slow, wide, reach (form identity owned by [07](07-combat-design.md) / [49](49-skills-and-skill-trees.md)). The roster's job is to make switching *attractive*, never required:

| Job | Favoured form | Why | Viable in other forms because |
|---|---|---|---|
| Front-line | Sword | arc control, safe punish | any form punishes recovery |
| Rusher | Dual Blades | dash-punish speed, quick reposition | Sword/Scythe punish the same whiff, slower |
| Swarm | Scythe | wide clear | Dual Blades clear by speed; Sword by arc |
| Shield | Scythe | reach around/over the guard arc `[P]` | flanking works with Dual (paused forms spec-ready) |
| Kiter | Dual Blades | gap-close and stick | Sword control skills; Scythe reach |
| Caster | Dual Blades | interrupt before cast completes | dash-in punish works for all |
| Sniper | Sword | balanced close + control | dash timing is form-independent |
| Support | Dual Blades | fastest priority kill | any form kills it; slower = harder, not blocked |
| Summoner | Sword | clear summons + pressure source | Scythe clears wider; Blades kill source faster |
| Bruiser | Scythe | reach outside slam radius, big punish | Blades weave in/out; Sword is the safe middle |

Audit rule `[Proposal]`: if telemetry or playtest shows one form above ~70% usage against a job, or a job effectively unkillable in a form, that is a roster/balance defect to fix with [48](48-game-balance.md) — not a player error. Form-usage metrics are §11.3. Ultimate interaction: no regular enemy may require an ultimate (it costs Elyra HP `[Canon]`);

### 4.3 Creature tiers — what kind of thing is it?

`[Proposal]` Every entry also carries a tier, which controls look, habitat, and story weight. Tiers are not difficulty ranks; a creature-tier swarm can kill a careless player.

| Tier | Meaning | Examples `[P]` | Look rules |
|---|---|---|---|
| Creature | natural wildlife, not corrupted | field beasts, orchard pests (non-hostile variants exist) | regional natural palette; no purple; readable as animal |
| Corrupted | once-living, overwritten | remnant soldiers, thorn beasts, dragon-like | corruption stage language (§8); purple budget by stage |
| Artificial | made beings / constructs | sanctuary wardens gone wrong, forge constructs (later arcs) | crafted materials, seams/joints; never Elyra's white-crystal language; artificial *people* are free people `[Canon]` and are never roster fodder |
| Church / human | organised people hunting Elyra | scout-hunters (Ch.3+) `[P]` | #14101C/red-cross heraldry budget; human silhouettes; writers own who and why |
| God-touched / god | divine remnant or corrupted god | retinues (Arc 2), corrupted gods, Aevon corpse finale | unique silhouette, boss/mini-boss handling via [18](18-boss-design.md); never a regular pack member |

Ethical/story guardrail `[Canon + Proposal]`: artificial beings and named peoples are people. Roster entries may include hostile constructs and hostile organised hunters as writers approve, but never "artificial-being fodder" or a species-as-enemy shortcut; species concentrations are non-exclusive `[Canon]`, so habitat text must never imply "this species = enemy".

## 5. Introduction order and encounter composition

### 5.1 Teach one job, then combine

`[Sourced]` Introduce alone in a safe space, isolate (2–3 of the same), combine with known jobs, then twist (elite/terrain). First encounter with a threat is the only thing happening; stacking unrelated threats first means the player cannot tell what hurt them (also [07](07-combat-design.md) §2.3).

`[Proposal]` Chapter 1 teaching order (main route, diegetic — the world teaches, no pop-up lecture; onboarding craft owned by [33](33-tutorial-onboarding.md)):

| Step | Place `[P]` | New job | Teaching shape |
|---|---|---|---|
| 1 | Awakening Battlefield | front-line (Remnant Soldier) | 1, then 2; dash + punish recovery |
| 2 | Road to Briarford | rusher (Husk Runner) | 1 on open road; sidestep the line |
| 3 | Briarford outskirts / orchard edge | swarm (Grave Mites) | pack of 3–4, no other job; wide clear. **Never in the plaza** `[Canon]` |
| 4 | Ruin pocket toward Millow | shield (Banner Warden) | 1 + 1 front-line; flank, don't trade |
| 5 | Corruption-pool ruin | caster/kiter (Pool Acolyte) | 1 alone at range; close or vacate ground |
| 6 | Veywatch road | support (Standard Remnant) | support + 2 front-line; kill the standard first |
| 7 | Aldenmere outer edge | bruiser (Battlefield Brute) | 1 bruiser, generous arena; long punish windows |
| 8 | Western battlefield return | boss (corrupted remnant) | exam of steps 1–7, [18](18-boss-design.md) |

### 5.2 Pacing budget

`[Proposal]` One new job per story beat, never two in one encounter or one area. Between introductions, at least two combination fights re-use the new job with older ones. Chapter 1's seven introductions therefore need roughly 7 teach + 14 combine + gauntlet/boss beats; if the chapter's encounter count cannot hold that, cut a job to Chapter 2 rather than compressing teaching.

### 5.3 Composition recipes inside the caps

`[Proposal]` Recipes are sentences: pressure, safe pocket, exit lanes, resolution ([07](07-combat-design.md) §2.4). All recipes respect ≤6 alive, ≤3 telegraphs, Chapter 1's single attack token, ≤2 same-answer roles, ≤1 support/summoner `[Canon]`.

| Recipe | Composition | Question |
|---|---|---|
| Duel | 1 front-line or rusher | read one tell |
| Pair pressure | 2 front-line, staggered ingress | choose a punish side |
| Line + anchor | 1 rusher + 1 shield | sidestep into whose arc? |
| Clear the field | 4–5 swarm + 1 front-line | space vs focus |
| Dig out | 1 shield + 1 caster behind | flank while ground is marked |
| Priority | 1 support + 2 front-line + 1 rusher (wave 2) | kill order under pressure |
| Heavy weather | 1 bruiser + 2 swarm | punish window vs chip |
| Gauntlet | waves: front-line → rusher+shield → support pack | endurance of reads, sanctuary before/after |

Forbidden compositions `[Proposal]`: support + summoner together; sniper + caster + support (three priority targets = no priority); bruiser + shield + support in Chapter 1 (three space-deniers, one token, no safe pocket); any pack whose correct answer is "stand still and trade"; any pack that only works if a specific form is equipped (§4.2).

## 6. Chapter 1 roster — counted proposal

All names are working names `[P]` for writers to approve/replace ([13](13-game-writing-story-dialogue-lore-quests.md) owns naming; canon/identity gate applies). "Size" is height/mass relative to Elyra at gameplay zoom. Cost tiers are defined in §9.4 (S/M/L). Corruption stages are defined in §8.1.

### 6.1 Remnant Soldier — front-line `[Canon family, P entry]`

- **Canon basis:** remnant soldiers endlessly replaying the war in the West; Aldenmere's inner streets held by remnant soldiers and corruption pools `[Canon]`. A corrupted-remnant enemy already exists in project code (`scripts/corrupted_remnant.gd`, normal + boss modes, drawn-shape-equals-strike-shape telegraphs) `[Observed: code read 2026-12-27]`.
- **Question:** Can you read a swing and punish the recovery?
- **Silhouette:** upright humanoid, one pauldron oversized, broken sword arm held low, head bowed then snapping up on aggro. Triangle-dominant, posture wrong ([31](31-character-design.md) shape language). Size 1.0× Elyra.
- **Telegraph:** narrow frontal sector (ground shape = strike shape), sword raised overhead — the roster's reference tell.
- **Corruption:** stage 2 (overwritten soldier, §8.1); purple in cracks/eyes/pool residue, armour still white-cloth/rust readable.
- **Habitat:** Awakening Battlefield, ruin pockets, Aldenmere outer districts. Never Briarford plaza; village edge only as a story beat writers approve.
- **Form interaction:** favours Sword (paused/spec-ready); teaches punish windows for live Dual. Weakness data per analysis system `[Canon §5.5]`; code currently labels remnants weak to Radiance as working data `[Observed]` — balance owns whether that stands ([48](48-game-balance.md)).
- **Cost:** M (humanoid sprite template shared with 6.4/6.6). **Reuse:** the family sprite template (121) and animation base for Banner Warden, Standard Remnant, and the boss variant — the single most valuable template in Chapter 1.
### 6.2 Husk Runner — rusher / charger `[P]`

- **Question:** Can you sidestep a committed line instead of backpedalling?
- **Silhouette:** hunched quadruped-leaning humanoid husk, long arms, head low and forward; reads horizontal where the Soldier reads vertical. Size 0.9×, lower profile.
- **Telegraph:** long thin line on the ground, body coiled, audible scrape before the lunge; line locks at wind-up start (tracking limits owned by [17](17-enemy-ai.md)). Whiff = long recovery, crash into terrain/other enemies is a designed interaction `[P, after Death's Door §2.3]` — writers/QC confirm it reads as intentional, not a bug.
- **Corruption:** stage 2–3; more overwritten than the Soldier, less armour, more distortion. The stage difference must read at phone size (§8.2) or both entries collapse to stage 2.
- **Habitat:** roads and open plains between Briarford, Millow, Veywatch; ambush from ruin edges with audible cue, never silent off-screen spawn.
- **Form interaction:** favours Dual Blades dash-punish; Scythe punishes the whiff from reach.
- **Cost:** M (new posture on humanoid template if proportions allow, else L — template decision §9.3). **Reuse:** South thorn-beast rusher variant in Chapter 2 if silhouette job stays identical (§9.5).
### 6.3 Grave Mites — swarm `[P]`

- **Question:** Can you clear space without tunnel-visioning one target?
- **Silhouette:** low, round-triangular bodies, oversized jaw/ mandible read, short legs; unmistakably not humanoid. Size 0.4–0.6× Elyra. In a pack they read as one moving texture with individual jaw snaps.
- **Telegraph:** individual small circle + jaw-open pose; pack attacks are token-limited so at most the canon telegraph budget is ever live `[Canon caps]`. No pack-wide simultaneous lunge.
- **Corruption:** stage 1–2 creature-corrupted `[P]`: battlefield carrion things touched by pools. Writers decide origin; roster requires only that they are not cute, not Elyra-adjacent, and not purple blobs (§7.3).
- **Habitat:** orchard/field edges, battlefield remains, ruin floors. Explicitly **not Briarford plaza** and not inside homes; a village-edge incursion is a story beat, not ambient placement.
- **Form interaction:** favours Scythe wide clear; Dual Blades clear by speed. This is the anti-single-target exam.
- **Cost:** S–M (simple sprite set, few animations, atlas/batching thinking §9.2). **Reuse:** regional swarm variants (South thorn mites, North frost mites) by silhouette tweak + behaviour knob, counted as variants not new types.
### 6.4 Banner Warden — shield `[P]`

- **Question:** Can you stop hitting the front and take the angle?
- **Silhouette:** broad rectangle, tower shield with torn #14101C banner cloth (#14101C/red-cross budget: route/church `[Canon]` — writers confirm heraldry use), helm crest horizontal. Widest Chapter 1 silhouette. Size 1.1×, wide.
- **Telegraph:** short wide frontal arc (shield slam) + shield-raise pose; frontal hits spark/clang with a distinct sound family so "wrong side" is audible ([14](14-audio-music.md) owns craft).
- **Corruption:** stage 2; the banner is the tragedy — a soldier still holding a position nobody ordered. Writers own that read.
- **Habitat:** ruin pockets, gate/bridge chokepoints on the Millow road, Aldenmere outer streets. Placement needs flank space; a Warden in a corridor with no angle is a wall, not a question ([06](06-level-town-design.md) owns the space).
- **Form interaction:** favours Scythe reach around the guard; flanking answers with Dual (§4.2).
- **Cost:** M (Soldier template + shield prop + guard animations). **Reuse:** church-hunter shield variant in later arcs only if writers want the rhyme; silhouette must then change enough to read human, not remnant.
### 6.5 Pool Acolyte — caster / kiter `[P]`

- **Question:** Can you close distance or vacate marked ground before the cast lands?
- **Silhouette:** tall, thin, stooped over a corruption-pool staff/ growth; vertical line with a round pool-orb accent. Size 0.9×, narrow. Must not read as Elyra (no white, no halo shape, no scarf silhouette — §7.3).
- **Telegraph:** ground circle at Elyra's position (caster) with rising audio pitch; rooted while casting, retreats between casts (kiter flavour, one job: ranged pressure). Projectile, if any, is slow, large, and dashable — sniper speed is Chapter 2's job.
- **Corruption:** stage 3; pool-touched, growths where hands were. Purple budget highest among regular Chapter 1 types, still shape-led (§8.2).
- **Habitat:** corruption-pool ruins, Aldenmere inner-edge pockets. Never near sanctuary, never in Briarford. Its habitat teaches "pools are dangerous ground" before any text says so.
- **Form interaction:** favours Dual Blades interrupt; Scythe punishes from outside the circle.
- **Cost:** M (humanoid template variant + cast animations + ground-shape VFX link [15](15-vfx.md)). **Reuse:** regional caster variants (South thorn-caller, North echo-caller) with new ground-shape flavour inside the same vocabulary (§7.4).
### 6.6 Standard Remnant — support `[P]`

- **Question:** Can you kill the multiplier first while the pack pressures you?
- **Silhouette:** Soldier family, but carrying a tall standard pole with torn white cloth — the tallest regular silhouette in Chapter 1, visible over packmates. Size 1.0× + standard height. The standard is the priority read; if playtesters cannot point at it first (§3.4), the entry fails QC.
- **Telegraph:** buff pulse = expanding ring from the standard + cloth flare + distinct audio cue; buffed packmates gain a visible rim/shape cue (never colour alone). The Standard itself has only a weak frontal poke — its threat is the pack.
- **Corruption:** stage 2. The horror is organisational: something still believes in formation. Writers own the implication.
- **Habitat:** Veywatch road, Aldenmere edge, battlefield muster points. Always with a pack; alone it teaches nothing.
- **Form interaction:** favours Dual Blades priority kill; Dual can kill it; paused forms would pay in pack pressure if unpaused.
- **Cost:** S–M (Soldier template + standard prop + pulse VFX/audio). **Reuse:** elite-support is forbidden in Chapter 1 (one modifier lesson at a time); later arcs may combine under §5.3 rules.
### 6.7 Battlefield Brute — bruiser `[P]`

- **Question:** Can you wait out the big swing and commit to the long punish window?
- **Silhouette:** massive rectangle-triangle, oversized weapon arm or maul growth, small head; the only regular type that dwarfs Elyra. Size 1.5–1.8×.
- **Telegraph:** large circle slam and wide sector sweep, longest wind-ups in the regular roster, longest recovery. Two attacks maximum in Chapter 1; a third attack is mini-boss territory ([18](18-boss-design.md)).
- **Corruption:** stage 3; armour fused with growth, silhouette distortion is the stage read.
- **Habitat:** Aldenmere outer edge, battlefield centre pockets, late-Chapter 1 gauntlet. Arena must grant a safe pocket and exit lanes (§5.3); never in tight village streets.
- **Form interaction:** favours Scythe reach; Dual Blades weave; ultimate window is a player choice, never a requirement (§4.2).
- **Cost:** L (new proportions/template, slam VFX, audio weight). **Reuse:** elite Brute = Chapter 1 mini-boss encounter without a new type (§6.8); regional bruiser variants in later arcs.
### 6.8 Elite and rare treatments (modifiers, not types)

- **Elite** `[Canon modifier; P treatment]`: +scale, one added behaviour (e.g. Soldier gains a second swing; Runner feints the line once — late Chapter 1 only), visible armour/glow redundancy with shape change, skull-free readable marking that does not spend danger red as decoration. Elite Brute and elite Standard packs are Chapter 1's mini-boss beats;
- **Rare variant** `[Canon §5.6]`: ~5% random replacement, stronger, subtle-but-readable difference (glow/colour shift plus shape redundancy), **no marker**, better rewards, never a progression gate. Roster rule: rare treatment is authored per type (what changes visually) at the same time as the type, not bolted on later (§9.6).
### 6.9 The Chapter 1 boss boundary

`[Canon]` Chapter 1's boss is the corrupted battlefield remnant on the Western Awakening Battlefield; exact appearance, mechanics, and attack set are not locked (canon §17.1). `[Observed]` Project code already implements a boss mode for the remnant (phases at 66%/33%, sector sweep added in phase 2, fissure line in phase 3, wind-up floor respected).

Roster position `[Proposal]`: the boss is the remnant family's apex — same silhouette language scaled and distorted, so the exam reads as "the Soldier, perfected by corruption" — while moveset, phases, arena, and tuning are owned by [18](18-boss-design.md).

## 7. Silhouette and readability rules

Character look and cast family are owned by [31](31-character-design.md); this section is the roster-level contract enemies must satisfy inside that family. Iso contract and ground-shape vocabulary are owned by [50](50-isometric-game-design.md); telegraph timing by [07](07-combat-design.md).

### 7.1 The black-shape test, roster edition

`[Proposal]` Fill every Chapter 1 type solid black at gameplay zoom, in motion poses, beside Elyra, Nia, and its likely packmates. A type passes only if a viewer who has met it once can name its job from outline alone. Test from the isometric camera, not front view; test in a crowd of 6; test the wind-up pose, not only idle.

### 7.2 Size bands

`[Proposal]` Relative to Elyra's height at gameplay zoom: swarm 0.4–0.6×, standard humanoid 0.9–1.1×, shield wide 1.1×, bruiser 1.5–1.8×, boss ≥1.8× or arena-scaled per [18](18-boss-design.md). Nothing hostile may be smaller than swarm band (it vanishes under thumbs/HUD) and nothing regular may exceed bruiser band (it becomes a boss read).

### 7.3 Value and colour separation

- `[Canon]` Colour law (§1) is a budget, not a suggestion: white crystal only Elyra/sanctuary/Dual daggers, purple only corruption + Elyra's scarf/inside lining (<15%), red only danger/eyes/small cross, #14101C+red-cross only banners/route/church (chosen heraldry); blue/navy allowed (PB-D4), Elyra's spine core (back) is blue; no chest core — no enemy borrows that core glow.
- `[Proposal]` Enemies separate from ground by **value first** (darker or lighter mass than the local ground family), hue second. West ground is warm cracked stone, white marble, green reclaim `[Canon]`; remnant armour (dark steel, rust, white cloth) must hold against all three, in day and night lighting, and in greyscale capture.
- `[Proposal]` Elyra must remain the findable figure in any fight: white jaw-length bob + full gold halo + purple scarf is her reservation ([31](31-character-design.md) §6; 0 floating crystals, D24). No enemy may use white hair mass, halo/ring head shapes, scarf-like purple cloth, or floating white shard shapes. Nia and companions must not share a hostile silhouette;
- `[Sourced]` Reserved colour only works if the reserve is real (§2.5): danger red on a harmless decoration, purple on a pretty flower, or white crystal on a loot prop each spend the language the roster depends on. Environment dressing is owned by [32](32-environment-storytelling.md); roster QC flags violations it spots (§12).
### 7.4 Telegraph shape vocabulary — one shape, one meaning

`[Proposal]` Ground shapes are a small fixed vocabulary (shape craft owned by [50](50-isometric-game-design.md) §9, timing by [07](07-combat-design.md)). Roster assigns ownership:

| Shape | Meaning | Chapter 1 owner |
|---|---|---|
| Narrow sector | frontal melee swing | Remnant Soldier |
| Long thin line | committed charge/lunge | Husk Runner |
| Small circle | swarm bite / point slam | Grave Mites |
| Wide short arc | shield slam / guard space | Banner Warden |
| Circle at player position | cast landing zone | Pool Acolyte |
| Expanding ring | buff pulse (not damage) | Standard Remnant |
| Large circle + wide sector | bruiser slam/sweep | Battlefield Brute |
| Fissure line | boss phase mechanic | Remnant boss ([18](18-boss-design.md)) |

Rules: drawn shape = strike shape exactly `[Canon working contract, observed in remnant code]`; fill/progress shows time to impact; active moment has a distinct edge/flash state; harmless rings (buff) must differ in shape **and** motion from damage shapes; a shape reused in a later chapter keeps its meaning or is retired, never silently repurposed.

### 7.5 Phone-size worst case

`[Proposal]` Every type is judged in the worst capture, not the best: landscape phone frame, gameplay zoom, 6 bodies, 3 live telegraphs, thumbs/HUD zones masked, night or corruption-tinted lighting, greyscale copy beside the colour copy. Pass = jobs, priority target, and live telegraph shapes are nameable in 2 s by someone who has finished Chapter 1's teaching beats.

## 8. Corruption stages and regional families

### 8.1 Stage language

`[Canon]` Full corruption is irreversible, destroys original intelligence, and turns species monstrous; early corruption can be slowed/stabilised, never reversed; corruption is not an element and must stay visually distinct from Elyra's white crystals. `[Proposal]` Four readable stages for roster use:

| Stage | Name `[P]` | Read at phone size | Roster use |
|---|---|---|---|
| 0 | Untouched | natural/regional palette, correct posture | creatures, human hunters, ambient wildlife |
| 1 | Touched | one wrong thing: purple crack, growth, eye change; posture mostly correct | early-area creatures, foreshadowing, rare-variant base |
| 2 | Overwritten | posture wrong, armour/cloth still readable, purple in cracks/eyes/residue | Chapter 1 remnant family core |
| 3 | Consumed | silhouette distorted/fused, original identity barely readable, purple growth structural | Acolyte, Brute, late-area and boss-adjacent types |
| 4 | Entity-touched | reality distortion, mimicry wrongness, rift language | Center/Arc 3 only; writers + [59](59-lore-worldbuilding-canon-continuity.md) govern |

Stage is story information: a region's stage mix tells the player how far gone it is before dialogue does. Chapter 1 stays at stages 1–3 with stage 3 rare and placed (pool ruins, Brute), so later chapters still have somewhere to go.

### 8.2 Purple budget

`[Proposal]` Purple area grows with stage but **shape carries the stage, purple confirms it**: stage reads in greyscale from posture and distortion alone. Purple never appears as flat body colour (that reads as Elyra's scarf family or as decoration), never as elemental VFX, and never in Briarford plaza `[Canon]`.

### 8.3 Regional families (canon expression, roster translation)

`[Canon]` Per-region corruption: West purple pools + remnant soldiers; South drought-cracks + thorn beasts from corrupted wildlife; East crystal veins through stone + corrupted dragon-like beings in high places (crystal here is corruption growth, never Elyra's white crystal — writers/art must keep that distinction absolute); North frozen black ice + memory echoes;

`[Proposal]` Each region gets a family: 2–3 job slots re-skinned by silhouette-level redesign (not palette), plus 1–2 genuinely new jobs per chapter (§0.2). Family identity = material + posture + habitat, job identity = silhouette + telegraph shape. A South thorn-beast rusher may share the Runner's line telegraph (meaning preserved) but must not share its outline.

## 9. Production pipeline and cost per enemy

Craft owners: enemy 2D sprite spec 121 (new), animation [05](05-rig-animation.md)/[25](25-animation-combat-feel.md), import budgets [41](41-asset-pipeline-import-validation.md), VFX [15](15-vfx.md), audio [14](14-audio-music.md), AI hookup [17](17-enemy-ai.md).

### 9.1 Minimum animation set per type

`[Proposal]` No type ships below this set; missing clips are placeholder debt and block "final" status:

| Clip | Purpose | Notes |
|---|---|---|
| idle | habitat life, pre-aggro read | posture carries stage (§8.1) |
| move | chase/reposition | speed band readable from gait |
| wind-up (per attack) | the tell | stretchable to tuning without re-authoring `[Sourced §7.5]` |
| attack / active | strike pose | hitbox live only here ([07](07-combat-design.md)) |
| recovery | punish window | off-balance read, distinct from idle |
| hit / stagger | feedback + interrupt read | direction-aware (8/16 dirs) |
| death | resolution + corruption dissipate | never gore-dependent; writers/art own tone |
| aggro / alert | state change read | head snap, standard raise, jaw open — job-specific |

Boss/mini-boss additions (phase transition, roar/recovery) belong to [18](18-boss-design.md). Ambient-only creatures may drop attack clips but then may never become hostile by data flip.

### 9.2 VFX, audio, AI hookup checklist per type

`[Proposal]` Per type, authored together, not sequentially discovered: telegraph ground shape (pooled, shared material), active flash, hit spark family, death dissipate, buff/status rim if applicable; audio families for aggro, wind-up, active, hit, death, plus one idle/habitat cue;

### 9.3 shared 2D sprite template/atlas strategy (121)

`[Proposal]` Chapter 1 pays for three rigs, not seven:

| Sprite template family (121) | Types | Sharing rule |
|---|---|---|
| Humanoid remnant | Soldier, Warden, Standard, Acolyte (posture variant), boss variant | one 256×384 template/atlas, proportion/posture/prop differences; animation base shared, wind-ups job-specific |
| Husk / quadruped-lean | Runner (+ later thorn-beast) | separate posture template; do not force onto humanoid if gait lies |
| Small creature | Mites (+ regional swarms) | simple sprite set, pack atlas/batching |
| Bruiser | Brute | own proportions; may derive from humanoid template scaled only if silhouette still passes §7.1 |

A shared template is an economy only if silhouettes stay distinct; the moment sharing makes two jobs read alike, the saving is false and a new template is cheaper than a confused player `[Inference]`. Sprite/animation reuse rules: 121 + [05](05-rig-animation.md).

### 9.4 Cost tiers with agent-time honesty

`[Sourced, historical anchor — does NOT transfer]` A stylised 3D character traditionally runs roughly 35–40 hours concept-to-in-engine for one artist; Eclipsia enemies are 2D sprites (121), so retopology/rigging/skinning savings in that anchor are irrelevant here and it must never be quoted as an Eclipsia per-enemy cost.

`[Proposal]` Eclipsia tiers, stated as relative production units until the studio measures its own velocity (first finished enemy sets the unit; report actuals, never quote this table as fact):

| Tier | Shape | Chapter 1 examples | Relative cost |
|---|---|---|---|
| S | variant on existing template: prop, posture, 2–3 new clips, pulse/rim VFX | Standard Remnant, rare treatments | 0.3–0.5× |
| M | new silhouette on shared 2D sprite template (121), full clip set, own telegraph/audio | Soldier (first, includes template), Warden, Acolyte, Mites | 1× (Soldier 1.5× with template) |
| L | new template/proportions, heavy VFX/audio, mini-boss capable | Brute, Runner if template splits, boss variant | 1.8–2.5× |

### 9.5 Variant and reskin rules

`[Proposal]` A variant may change: material/palette family, regional growths/props, one behaviour knob (speed band, attack count, buff target), habitat, stage. A variant must keep: job, telegraph shape meaning, size band, priority read. A variant must change silhouette enough to pass §7.1 as a different creature in its region.

### 9.6 Elite/rare authoring rule

`[Proposal]` Elite behaviour change and rare visual change are authored with the base type, reviewed in the same capture set. Retrofitting them later is how markers, colour-only reads, and unanswerable stacks happen (§2.6). One elite behaviour per type in Chapter 1;

## 10. Placement, habitat, density, respawn

World/region structure owned by [21](21-world-design-open-world.md), town/level layout by [06](06-level-town-design.md), navigation/fast travel by [46](46-map-navigation-fast-travel-quest-tracking.md). This section owns where roster types may live and how often the player meets them.

### 10.1 Habitat logic

`[Proposal]` Every type declares: region(s), named spawn areas, spawn conditions (story phase, corruption state, time/weather if used), and forbidden zones. This is also the bestiary contract `[Canon §5.5]`: region + named areas + conditions, never pinpoint guarantees. Rules:

- Briarford plaza and sanctuary interiors: no hostile spawns, no corruption `[Canon]`. Village safety is a story promise; breaking it is a writer-approved set piece, never ambient placement.
- Teaching order is protected by habitat (§5.1): untaught jobs do not ambient-spawn inside the early wandering radius.
- Habitat must make fiction sense: Wardens at chokepoints, Acolytes at pools, Standards at muster points, Mites at remains and field edges, Runners on roads/open ground where a line charge has room, Brutes where a safe pocket exists.
- Species/region concentration is never exclusivity `[Canon]`: a type may appear outside its home region with a fiction reason (migration, corruption spread, church movement) recorded in its EnemyDef; dragons remain East-concentrated `[Canon]`.
- After cleansing/god-death region changes `[Canon]`, habitat tables change with the region: cleansed areas lose stage-3 types first. Roster tables are versioned by story phase (§11).
### 10.2 Density and encounter frequency

`[Proposal]` Density is measured in fights per route-minute and jobs per fight, not bodies per square metre. Ambient packs are small (2–4), authored encounters carry the teaching/combination load, and empty road is a pacing tool — constant combat flattens both story and reads `[Inference]`. No ambient pack may exceed the §5.3 recipes; ambient does not mean uncomposed.

### 10.3 Respawn and the sanctuary death loop

`[Canon]` Death returns Elyra to the last sanctuary; leash/reset restores a regular enemy and closes chip-damage exploits; boss and collected rewards never reset that way (canon §5.7). `[Proposal]` Roster rules inside that: regular packs respawn on sanctuary rest/death-return or region re-entry after a story beat, not on a short timer in view of the player;

## 11. Data model, validation, and roster audit

Data format, IDs, and validation layers are owned by [56](56-content-authoring-tools-data-design.md); balance numbers by [48](48-game-balance.md); telemetry schema by [23](23-analytics-telemetry.md). This section sketches the roster fields those systems must carry.

### 11.1 EnemyDef sketch `[Proposal]`

```text
EnemyDef
  id                  stable, never reused (56 owns grammar)
  display_name_key    writers own the name; working name until then
  job                 front_line|rusher|swarm|shield|kiter|caster|
                      sniper|support|summoner|bruiser
  tier                creature|corrupted|artificial|church|god_touched
  corruption_stage    0..4
  size_band           swarm|standard|wide|bruiser|boss
  silhouette_id       black-shape test reference
  telegraph_shapes[]  from the §7.4 vocabulary only
  attacks[]           id, shape, windup>=0.45 (07 owns timing),
                      interruptible?, token cost (17 owns tokens)
  form_favoured       dual_blades|sword|scythe|none (never required)
  element_weak[] / element_resist[]   (48 owns multipliers; never immune)
  habitat             regions[], spawn_areas[], conditions, forbidden[]
  pack_rules          max_same_answer, support/summoner exclusivity
  variant_of          null or base EnemyDef id
  elite_behaviour     one authored change or null
  rare_treatment      visual change description or null
  rig_id / anim_set   production references (05/41 own budgets)
  audio_family        (14 owns craft)
  bestiary            habitat text key, analysis thresholds (canon §5.5)
  story_phase_min/max habitat versioning (§10.1)
  status              candidate|conformance_checked|final (maker conformance + Neonyne look verdict; no art-QC gate)
```

### 11.2 Validation rules `[Proposal]`

A roster entry fails validation when: job or tier missing; telegraph shape outside the vocabulary or already owned by a different meaning; any wind-up below the canon floor; habitat includes a forbidden zone (plaza/sanctuary) without a writer-approved set-piece flag; variant without `variant_of`; elite/rare treatment missing for a regular type;

### 11.3 Roster audit metrics

`[Proposal]` Run at each chapter milestone; owners in brackets.

| Metric | Healthy sign | Defect sign |
|---|---|---|
| Job coverage | every canon job taught before examined | boss examines untaught verb [18] |
| Duplicate questions | one sentence per type (§3.1) | two types, same sentence |
| Dominant enemy | no type >~35% of chapter kills/time | one type is the chapter |
| Form usage per job | favoured form leads, others viable | >~70% one form, or a form unusable [48] |
| Priority read | first-target choice matches design | support/caster ignored or invisible |
| Death attribution | players name the tell they missed | "unfair / didn't see it" cluster [27] |
| Telegraph overlap | ≤3 live, shapes nameable in capture | shape confusion pairs (§7.4) |
| Production honesty | `blockout / candidate / production` counts match maker/technical-validation records; Neonyne-look-approved counted separately | `production` claimed without capture/validation, or look approval claimed without Neonyne's verdict [58 §11A.1, PB-D14] |
| Farming loop | story progression dominates rewards | one pack is the best farm [48] |

Playtest method and proof ladder are owned by [27](27-qa-playtest.md); QC verdicts by [58](58-qc-quality-control.md). Metrics without a recorded build, device, and method are `[Unknown]`, not `[Observed]`.

## 12. QC gates — all NOT RUN
**Gates (2026-12-28): NOT RUN;** owner = roles/04 + roles/05; checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

`[Proposal]` Independent code QC; makers never self-QC code. Art has no independent art-QC gate — maker conformance + Neonyne look verdict decide art. Every gate below is **NOT RUN** as of 2026-12-28 (header/§12 gate date; Chapter 1 not ready, Gate 1A 0/2, device NOT RUN — verify current in `../studio/STATUS.md`).

| Gate | Check | Evidence |
|---|---|---|
| ROS1 | Black-shape roster test (§7.1): 7 types + Elyra + Nia, motion poses, iso view | capture set, independent naming test |
| ROS2 | Telegraph vocabulary audit (§7.4): one shape/one meaning, drawn = strike | frame-stepped capture per attack |
| ROS3 | Worst-case phone capture (§7.5): 6 bodies, 3 telegraphs, greyscale pair | phone-frame capture, 2 s naming test |
| ROS4 | Teaching order (§5.1): each job met alone before combined, on main route and wandering radius | route playthrough record |
| ROS5 | Composition legality (§5.3): caps, token, exclusivity, forbidden recipes | encounter table audit + playthrough |
| ROS6 | Priority read: support/caster identified as first target | first-time-player observation |
| ROS7 | Form viability (§4.2): every job beatable with live Dual daggers (Sword/Scythe legs DEFERRED/paused, D26 — no 3-form matrix until unpaused) | playtest matrix 7 jobs × Dual |
| ROS8 | Corruption stage read (§8): stages separable in greyscale, purple budget held, plaza clean | capture set + habitat audit |
| ROS9 | Production completeness (§9.1–9.2): clip set, VFX, audio, AI hookup per type | per-type checklist, independent sign-off |
| ROS10 | Performance: worst pack at 60 FPS design target on floor device | device measurement ([08](08-mobile-performance-godot.md)) |
| ROS11 | Data validation (§11.2) clean; bestiary habitat text matches placement | validator output |
| ROS12 | Rare/elite read (§6.8): noticeable without marker, no colour-only signal | capture pair normal/rare/elite |

Failing ROS1–ROS3 blocks "final" for the type; failing ROS4–ROS7 blocks chapter readiness claims; ROS10 blocks any performance claim. Report format follows the studio digest: PASS / FAIL / BLOCKED / NOT RUN per gate, no blended percentages.

## 13. Anti-pattern ban list and checklist

### 13.1 Banned, with detection test

| Anti-pattern | Detection test |
|---|---|
| Palette swap counted as a new enemy | invisible in black-shape + job audit (§7.1, §9.5) |
| Two types, same one-sentence question | §3.1 sentence table has a duplicate |
| Mandatory form/element counter | ROS7 matrix has an unusable cell |
| Telegraph shape reused with a new meaning | §7.4 vocabulary audit |
| Colour-only signal (stage, rare, buff, danger) | greyscale capture loses the information |
| Support/summoner without priority read | ROS6 first-target test fails |
| Swarm that hides wind-ups | ROS3 worst-case capture fails |
| Enemy stealing Elyra's identity shapes/colours | §7.3 reservation check in ROS1 set |
| Corruption in Briarford plaza / sanctuary | habitat audit (§10.1) |
| Species-as-enemy or artificial-people-as-fodder | tier review with writers (§4.3) |
| HP sponge instead of a question | fight length grows, decisions don't [48] |
| Random affix stacks / effect-screen density | elite has >1 behaviour change in Ch.1 (§9.6) |
| New type without displacing something | Chapter 1 bill (§9.4) has no named trade |
| `production` status without maker conformance + technical-validation evidence, or look approval claimed without Neonyne's verdict (PB-D14) | ROS9 record missing, or status/verdict fields maker-invented |

### 13.2 Per-enemy checklist (copy into the ticket)

```text
[ ] One-sentence question + primary job (§3.1, §4.1)
[ ] Tier + corruption stage, writers aware (§4.3, §8.1)
[ ] Silhouette passes black-shape beside packmates (§7.1)
[ ] Size band honest (§7.2); colour budget legal (§7.3)
[ ] Telegraph shape from vocabulary, unique meaning (§7.4)
[ ] Favoured form named; other forms viable (§4.2)
[ ] Habitat + forbidden zones + teaching step (§5.1, §10.1)
[ ] Composition recipes it may join (§5.3)
[ ] Sprite template family (121) + full clip set (§9.1, §9.3)
[ ] VFX + audio family + AI hookup listed (§9.2)
[ ] Elite behaviour + rare treatment authored (§6.8)
[ ] EnemyDef validates; bestiary fields present (§11)
[ ] Cost tier + what it displaces if roster grows (§9.4)
[ ] ROS gates scheduled with independent code QC + Neonyne look verdict (§12)
```

### 13.3 Chapter roster checklist

```text
[ ] Counted types + modifiers + boss, no double-counting variants
[ ] Every job taught alone before combined; boss examines only taught verbs
[ ] No forbidden compositions in encounter tables
[ ] Regional family identity without palette swaps
[ ] Stage mix tells the region's story; plaza/sanctuary clean
[ ] Audit metrics (§11.3) recorded with build/device/method
[ ] Open decisions (§14) updated; canon changes recorded by writers
```

---

## 14. Open decisions

| ID | Decision | Owner / gate | Needed before |
|---|---|---|---|
| OD-1 | Final names for the 7 Chapter 1 types (working names in §6) | writers; canon/identity gate | bestiary/dialogue lock |
| OD-2 | Chapter 1 boss appearance/mechanics (identity canon, details open) | [18](18-boss-design.md) + writers; identity gate | boss production |
| OD-3 | Husk Runner template: humanoid posture variant or separate template (§9.3) | 121/animation [05](05-rig-animation.md) | Runner production |
| OD-4 | Chapter 3 dragon-like monster: placement, foreshadowing line, lesser wyrm-thing approval (§8.3) | writers + [59](59-lore-worldbuilding-canon-continuity.md); canon gate | Chapter 2 roster lock |
| OD-5 | Church/human hunter enemies: who, why, from which chapter (§4.3) | writers; canon gate | Chapter 3 roster lock |
| OD-6 | Grave Mites origin and tone (carrion creature vs corrupted pest) | writers | Mites final art |
| OD-7 | Banner heraldry: RESOLVED — #14101C + red cross chosen heraldry (studio LEDGER D14, BOUNDARIES approvals record; PB-D4/PB-D5 palette) | writers/art 31 apply, no open decision | Warden/Standard final art |
| OD-8 | Sniper/summoner/splitter exact Chapter 2 forms (South family) | roster + writers | Chapter 2 planning |
| OD-9 | Elite marking language that spends no reserved colour (§6.8) | art [30](30-art-direction-bible.md) / [31](31-character-design.md) | elite production |
| OD-10 | Measured agent production unit (§9.4) after first finished enemy | studio integrator | any roster growth ticket |

No open decision here blocks starting the Remnant Soldier family sprite template (121), which every Chapter 1 path needs. OD-1/OD-2 block calling anything by a final name or look.

## 15. Worked example — one fight, read end to end

`[Proposal]` Veywatch road, mid-Chapter 1, recipe "Priority" (§5.3): 1 Standard Remnant + 2 Remnant Soldiers ingress first, 1 Husk Runner joins as wave 2. The player sees the tall standard over the Soldiers (priority read, ROS6), hears the pulse ring, and must choose: dash past the Soldiers' sectors to kill the Standard in Dual Blades, or clear a Soldier first while buffed.

## 16. Sources (accessed 2026-12-27; URLs copied verbatim)

- Sources: 23 pre-trim URL(s) (2026-12-27), not retained — re-verify before quoting (44).
