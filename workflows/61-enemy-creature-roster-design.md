# 61 — Enemy & Creature Roster Design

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
> **Summary card:** Roster owner: which enemies/creatures exist, combat jobs, composition, corruption stages, per-enemy cost. Ch1 proposal: 7 regular types + elite/rare/boss family reuse.
> **NOT RUN owner:** roles/04 + roles/05. **Unblock:** in-engine captures at gameplay zoom + Neonyne look verdict; device proof for swarm cost.

> **Status:** researched and written 2026-12-27; BOUNDARIES ownership
> row present (integrated as topic owner). Index/router/count sync is
> integrator-owned — verify there, do not re-claim candidate status.
> Content below remains proposal until its gates pass.
> Every device, playtest and visual verdict named here is **NOT RUN** until proved otherwise.
>
> **Scope:** Eclipsia — mobile-only Android, landscape, 3D isometric
> dark-fantasy action RPG in Blazium 0.9.149 (Godot 4.8-line fork) +
> GDScript, pixel-texture art, 60 FPS design target, directed by
> Neonyne. Chapter 1 (West / Briarford) first.
>
> **Boundary — this file OWNS:** which enemies and creatures exist,
> their combat jobs, silhouette and telegraph language at roster
> level, corruption stages as a roster/visual system, habitat and
> placement logic, production cost per enemy, variant/reskin economy,
> and how many enemies each chapter needs.
>
> **This file does NOT own** (summarise + link only, never re-specify
> their numbers): enemy AI behaviour, perception, navigation and
> attack tokens ([17](17-enemy-ai.md)); boss design
> ([18](18-boss-design.md)); combat rules and telegraph timing
> ([07](07-combat-design.md)); character look and cast style family
> ([31](31-character-design.md)); balance numbers
> ([48](48-game-balance.md)); skills ([49](49-skills-and-skill-trees.md));
> lore truth ([59](59-lore-worldbuilding-canon-continuity.md));
> writing and naming conventions
> ([13](13-game-writing-story-dialogue-lore-quests.md)); animation
> craft ([05](05-rig-animation.md), [25](25-animation-combat-feel.md));
> VFX construction ([15](15-vfx.md)); audio ([14](14-audio-music.md)).
> Also linked where needed: level/town layout
> ([06](06-level-town-design.md)), world/regions
> ([21](21-world-design-open-world.md)), isometric contract and
> telegraph shapes ([50](50-isometric-game-design.md)), content data
> ([56](56-content-authoring-tools-data-design.md)), research method
> ([44](44-how-to-research-game-dev.md)).
>
> Canon (`gdd-canon.md`), the master directive, and Neonyne's latest
> direction win on any conflict with this file. Roster entries below
> are proposals unless canon names them; names are working names for
> writers to approve or replace. Canon/identity is a Neonyne gate;
> writers may revise within the dark-fantasy vision and must record
> changes in canon/docs.

**Labels** (per [44](44-how-to-research-game-dev.md), never blur them): `[Canon]` Neonyne/studio-adopted truth · `[Sourced]` stated by a cited source · `[Observed]` our own measurement/playtest with build and method · `[Inference]` reasoning from evidence, chain shown · `[Proposal]` / `[P]` an Eclipsia rule or roster entry derived from sources — adopt, then validate · `[Unknown]` explicitly not known. A proposal quoted later as a fact is a defect.

---

## 0. Decision question and core verdict

**Decision question** `[Proposal framing, per 44 §1]`: In Eclipsia Chapter 1 on a landscape phone, with at most 6 enemies alive, at most 3 simultaneous telegraphs, a 0.45 s telegraph floor, 1 attack token in Chapter 1 (canon §5.7), and Elyra's three shard forms as the only weapon system, how many distinct enemy types does Chapter 1 need so that every fight asks a new question, every form stays useful without a mandatory counter, and the agent studio can actually produce each enemy to final quality — and how fast may the roster grow afterwards?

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

Why seven and not fewer `[Inference]`:

- Canon §5.7 already names ten roles (swarm, front-line, rusher,
  kiter, caster, shield, bruiser, support, summoner, sniper) plus elite as a modifier. A Chapter 1 that teaches fewer than about two-thirds of that alphabet leaves the boss exam ([18](18-boss-design.md) §2) examining verbs the chapter never taught, or forces Chapter 2 to teach basics and new systems at once.
- With ≤6 bodies and ≤3 telegraphs `[Canon]`, variety cannot come
  from crowd size. It must come from composition: which 2–3 jobs are combined. Seven jobs give 21 pairs and 35 triples before terrain, ingress order, and elite/rare modifiers — more distinct fights than Chapter 1 has encounters `[Inference]`.
- Each enemy is a full production unit (model, rig, animation set,
  VFX, audio, AI hookup, QC — §9). Seven is already the largest roster the studio can plausibly finish to final quality for Chapter 1 without placeholders, given strictly-final art is currently zero and Gate 1A was 0/2 [historical snapshot 2026-12-27 — verify current state in studio/STATUS.md] `[Observed: project status as briefed 2026-12-27]`. A twelfth enemy type bought with a palette-swap shortcut costs more trust than it buys variety (§3.4).

Why not more `[Inference]`: the three deferred canon roles — **sniper, summoner, and a true splitter** — each add a second-order problem (off-screen threat, spawn economy, body-count economy) that Chapter 1's single attack token and tutorial load cannot absorb. They are Chapter 2–3 introductions (§2.3), where they arrive as the new idea of their chapter instead of noise in Chapter 1.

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

`[Inference]` A finished game at roughly 30 regular types plus 12 chapter bosses and optional bosses is the right order of magnitude for this production model. Benchmark: *Hades* ships 36 enemy kinds and 9 bosses across four regions, with its first region using 8 types in ordinary chambers `[Sourced: secondary compilation of wiki data, §16]` — a first-area count of 7–8 is therefore normal for a polished action game, not a compromise. *Hollow Knight* counts 47 bosses including variations `[Sourced: wiki, §16]`, but it is a hand-drawn 2D game with a far cheaper per-enemy pipeline; copying its count into a 3D rigged pipeline is the roster-bloat failure case (§3.4).

Hard rule `[Proposal]`: **no chapter adds a type whose job is already covered in that region unless it replaces an older type in the encounter tables.** Roster size is a budget spent against production and player memory, not a score.

### 0.3 What "done" means for a roster entry

An enemy type is not done when its model exists. It is done when: silhouette passes the black-shape test beside Elyra and its packmates (§7), telegraph language is unique in the roster (§7.4), it has been introduced alone before it is combined (§5), its EnemyDef validates (§11), and independent QC — never the maker — passes it in a real Blazium capture at gameplay zoom (§12). Until then it is a candidate, labelled as such in every report.

---

## 1. Locked inputs this roster is built inside

Summarised once, owned elsewhere; if any line here disagrees with canon or the owner Playbook, canon/owner wins and this file is the defect.

- `[Canon]` Elyra: short white bob, red eyes/gems, thin gold halo and
  gold ear units, tattered black cloak (hood down), purple scarf and lining only, black armour dress, mechanical gloves/boots. Her 12 white shards visibly assemble into Dual Blades, Sword, or Scythe — never solid standalone weapons. Each form has 3 skills + 1 ultimate; the ultimate also damages Elyra herself with an HP floor of 1. Dash and soft auto-aim are always available. Element weakness/resistance exists; no enemy is ever immune. Input buffer is 200 ms.
- `[Canon]` Combat caps: ≤6 enemies alive, ≤3 simultaneous major
  telegraphs, telegraph floor 0.45 s, boss phases at 66% / 33% HP. Attack tokens: 1 in Chapter 1, 2 standard, 3 late-game (canon §5.7; enforcement owned by [17](17-enemy-ai.md)).
- `[Canon]` Colour law: white crystal = Elyra/sanctuary only; purple
  = corruption plus Elyra's scarf/lining; red = danger, Elyra's eyes/gems, and the small heraldic cross; navy = banners, route, church. Corruption is purple, is not an element, and never appears in Briarford plaza.
- `[Canon]` Corruption: an outside entity that consumes/overwrites
  the world; full corruption is irreversible and destroys original intelligence; early corruption can be slowed/stabilised, never reversed. Corrupted gods are killed in later chapters. Nia dies at the end of Chapter 3 shielding Elyra from a strong corrupted dragon-like monster; the entity first notices Elyra then.
- `[Canon]` World: five regions — West (humans/battlefield, opening;
  Briarford, Aldenmere, Millow, Veywatch Post), South (beastfolk), East (dwarves/dragons), North (elves), Center (mixed, artificial beings, ruined divine capital). Species concentrations are never exclusive except dragons in the East. Ordered main-quest chain with diegetic gating.
- `[Canon]` No conventional gear; progression is levels + crystal.
  Death returns Elyra to the last sanctuary; sanctuaries are no-aggro. Enemy levels are displayed; everything scales inside regional bands (numbers owned by [48](48-game-balance.md)).
- `[Canon]` Analysis/bestiary: attacking an enemy gradually reveals
  weakness/resistance; bestiary records region + named spawn areas + spawn conditions, never fake pinpoint spawns, and does not track defeat counts (canon §5.5). Roster consequence: every type needs a stable identity, habitat text, and weakness data (§11).
- `[Canon]` Rare variants: different appearance, stronger stats,
  roughly 5% random replacement in their region, more XP and better materials, subtle-but-readable visual difference with shape/glow redundancy (never colour alone), identified by appearance with **no marker** (canon §5.6). Numbers owned by [48](48-game-balance.md); the look rules are §9.6 here.

`[Unknown]` and flagged, not invented: final enemy names (writers), the Chapter 1 boss's exact appearance/mechanics (canon §17.1 says identity is locked, details are not), where the Chapter 3 dragon-like monster is met, and every per-enemy balance number.

---

## 2. Reference games — adopt / adapt / reject

Triangulation per [44](44-how-to-research-game-dev.md): each reference is asked one precise question, and failure cases are included on purpose. Full URLs in §16.

### 2.1 Hades (Supergiant) — adopt the regional alphabet, reject the reskin debt

- `[Sourced]` 36 enemy kinds, 9 bosses; first region (Tartarus)
  fills ordinary chambers with 8 types, all able to appear as armoured Elites whose armour prevents stagger until broken; mini-boss-reserved types have no ordinary Elite variant.
- `[Sourced]` A console review praised the game while noting each
  area has about a dozen types but "a fair amount of those are reskins of other enemies or the same enemy but with a different weapon/attack", and repetition showed across 30+ hours.
- **Adopt:** one regional alphabet of ~7–8 jobs per area; elite as a
  modifier layer on ordinary types, not new types; a reserved mini-boss tier.
- **Adapt:** Hades can field far more simultaneous bodies than
  Eclipsia's ≤6 cap, so its swarm and spawner densities do not transfer; composition, not count, must carry Eclipsia fights.
- **Reject:** reskin-as-content. In Eclipsia a variant must change
  the question (§9.5) or it is not counted, not announced, and not shipped as variety.

### 2.2 CrossCode / Alabaster Dawn (Radical Fish) — adopt job-vs-form, reject mandatory counters

- `[Sourced]` Alabaster Dawn encounters revolve around break bars
  filled by combos plus affinity/weapon weakness; multiple enemies per fight make target choice ("which to break first") the core decision, with weapon/affinity swapping mid-combo.
- `[Sourced]` Hands-on reporting credits enemy quantity, placement,
  and attack delays for keeping repeated battles dynamic, while noting elemental answers can become effectively required.
- **Adopt:** enemies designed against a swapping weapon system;
  placement and attack pacing as roster tools, not afterthoughts.
- **Adapt:** Elyra has 3 forms, not 8 weapons; each job gets a
  *favoured* form and two *viable* forms (§4.2), never a required one. Canon already forbids enemy immunity; this file extends the spirit to jobs: no job may be unanswerable in the "wrong" form.
- **Reject:** weakness so strong that ignoring it makes encounters
  "genuinely unpleasant" `[Sourced phrasing]` as a design goal. Multipliers are owned by [48](48-game-balance.md); the roster rule is that job readability, not element matching, gates success.

### 2.3 Death's Door (Acid Nerve) — adopt the miniature-exam introduction

- `[Sourced]` Reviewers describe each new foe as a miniature boss
  fight while its mechanics are learned, then the same foe fought three at once "without breaking a sweat"; shelled enemies that roll can be lured into other foes, and target prioritisation (ranged first, fodder first) drives waves.
- **Adopt:** introduce-alone-then-combine pacing (§5); enemies whose
  attack can be turned against packmates as a designed interaction, flagged per entry in §6.
- **Adapt:** Death's Door is a compact authored game; Eclipsia's
  open world needs habitat logic (§10) so introductions happen on the main route even when the player wanders.
- **Reject:** nothing structural; its small roster is evidence that
  few, deep types beat many shallow ones `[Inference]`.

### 2.4 Children of Morta (Dead Mage) — adopt family/region identity, reject procedural dilution

- `[Sourced]` A story-driven action RPG about a family defending
  their home against the Corruption, with procedurally generated dungeons and character swapping between runs.
- **Adopt:** corruption as a visible regional identity — each
  region's corrupted family looks like that region ruined (canon already specifies per-region corruption expression, §8.3).
- **Reject:** procedural encounter assembly as the primary author.
  Eclipsia encounters are authored sentences (§5.3); generation may scatter ambient packs inside authored habitat rules (§10), never invent compositions. (Generation craft itself is owned by [26](26-procedural-generation.md).)

### 2.5 Hollow Knight (Team Cherry) — adopt reserved colour, reject count envy

- `[Sourced]` Terrain is desaturated almost to monochrome so strong
  colours each mean exactly one thing; silhouette-first, flat value, hard outline; 47 bosses counting variations.
- **Adopt:** reserved-colour discipline — Eclipsia's colour law (§1)
  is the same idea and the roster must never spend purple, white crystal, or danger red on decoration.
- **Reject:** importing its enemy/boss count. Hand-drawn 2D sprites
  and rigged 3D models have different unit costs (§9.4); count without pipeline is how rosters bloat.

### 2.6 Diablo (Blizzard) — reject the affix-and-grind model

- `[Sourced]` Elite affixes (champion/rare modifiers stacking to
  four) multiply variety cheaply, with composition groupings to prevent unkillable combinations.
- `[Sourced]` Player criticism, in the failure-case leg: when every
  monster can carry every affix, "every mob blurs into a pool of same-ness", monster identity and environmental storytelling are lost, and effects fill the screen until nothing is readable.
- **Reject for Eclipsia:** random affix stacks, loot-grind reward
  loops, and screen-filling effect density. Eclipsia's elite is a single authored modifier with one visible behaviour change (§9.6), inside ≤6/≤3 caps, for a story campaign — not an endless farm. The one Diablo lesson kept: composition rules that forbid unanswerable combinations (§5.3) `[Inference]`.

---

## 3. Principles

### 3.1 An enemy is a question; a roster is a curriculum

`[Sourced]` Design guidance converges: give each enemy one job — swarmer tests movement, tank tests focus, ranged tests closing in, shielded tests angles, splitter tests priority — write every enemy as a card with the same fields so gaps show, and grow the roster introduce → combine → twist. A second source frames it as one verb per enemy: the roster teaches the combat system, tells are the real content, and encounters are sentences built from that vocabulary.

`[Proposal]` Eclipsia translation: every roster entry must state, in one sentence, the question it asks and the verb that answers it ("Can you stop hitting the front and move?" — flank/dash). If two entries have the same sentence, one is cut or merged. Fiction is the wrapper; the job is the design — but in Eclipsia the wrapper must also satisfy canon (remnant soldiers replaying the war in the West, thorn beasts in the South, and so on, §8.3).

### 3.2 Five-to-ten jobs, sharply separated

`[Sourced]` A compact role vocabulary — tank, skirmisher, artillery, swarm, support — covers almost every action game; compositions (tank+artillery, support+swarm, skirmisher+tank) create the emergent problems, and roles that overlap muddy the read.

`[Proposal]` Eclipsia uses canon's ten-role alphabet (§4.1) because canon already adopted it, but separation is enforced the same way: adjacent jobs must differ in at least two of {range band, speed band, silhouette mass, telegraph shape, target priority}. A rusher and a front-liner that differ only in HP are one enemy wearing two names.

### 3.3 Difficulty from composition, never from hiding information

`[Canon + Proposal]` Escalation order is fixed: (1) combine known jobs, (2) change terrain/ingress, (3) elite modifier, (4) shorter recovery / tighter token pacing inside owner limits ([07](07-combat-design.md), [17](17-enemy-ai.md), [48](48-game-balance.md)). Never: shrink a telegraph below 0.45 s, remove a tell, add a fourth simultaneous telegraph, or inflate HP until the fight is a sponge. The player who is hit must be able to name what they saw and what they could have done.

### 3.4 Failure cases this file exists to prevent

- **Roster bloat** `[Inference from §2.1/§2.5]`: count grows faster
  than production/QC capacity; late types ship as candidates, placeholders creep back, and Chapter 1 never finishes. Detection: §12 job-coverage audit shows duplicate questions.
- **Palette swaps sold as variety** `[Sourced: Hades review §2.1]`:
  same silhouette, same job, new colour. Detection: black-shape test (§7.1) — if the swap is invisible in silhouette and job, it is a variant at best (§9.5), never a new type.
- **Every enemy does everything** `[Sourced: Diablo criticism
  §2.6]`: affixes/abilities smeared across the roster until no type has identity and the screen is unreadable. Detection: telegraph vocabulary audit (§7.4) — one shape, one meaning, one owner job.
- **Unreadable swarm on a phone** `[Inference]`: many small bodies
  plus thumbs, HUD, and iso occlusion hide the one wind-up that matters. Detection: worst-case capture test (§7.5) at gameplay zoom with 6 bodies and 3 telegraphs.
- **Same job, five costumes** `[Sourced: role-overlap warning
  §3.2]`: five chasers with different hats. Detection: the one-sentence question test (§3.1).
- **Support/spawner without priority read** `[Inference]`: a buffer
  or spawner the player cannot identify becomes invisible difficulty. Detection: priority-target test — a first-time player must point at the correct first target within 2 s of ingress (§12).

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

- One primary job per type. A secondary flavour is allowed only if
  it does not change target priority (e.g. a bruiser whose slam leaves a brief hazard is still a bruiser; a bruiser that also buffs the pack is two jobs and is cut in half).
- Kiter vs caster vs sniper are separated by *what the player does*:
  chase the kiter, vacate the caster's ground shape, break the sniper's line. If playtesters answer all three the same way, the roster has one ranged job with three costumes (§3.4).
- Support and summoner never share a pack with each other, and at
  most one of either per pack `[Canon §5.7: at most 1 support or summoner per pack]`.
- At most 2 same-answer roles per pack `[Canon §5.7]`; threat-budget
  composition (standard pack 8–12 points, peak 14–18) is canon working mechanics, owned numerically by [48](48-game-balance.md).

### 4.2 Jobs mapped to Elyra's three forms — favoured, never mandatory

`[Proposal]` Dual Blades = fast, close, many hits; Sword = balanced arcs and control; Scythe = slow, wide, reach (form identity owned by [07](07-combat-design.md) / [49](49-skills-and-skill-trees.md)). The roster's job is to make switching *attractive*, never required:

| Job | Favoured form | Why | Viable in other forms because |
|---|---|---|---|
| Front-line | Sword | arc control, safe punish | any form punishes recovery |
| Rusher | Dual Blades | dash-punish speed, quick reposition | Sword/Scythe punish the same whiff, slower |
| Swarm | Scythe | wide clear | Dual Blades clear by speed; Sword by arc |
| Shield | Scythe | reach around/over the guard arc `[P]` | flanking works in every form |
| Kiter | Dual Blades | gap-close and stick | Sword control skills; Scythe reach |
| Caster | Dual Blades | interrupt before cast completes | dash-in punish works for all |
| Sniper | Sword | balanced close + control | dash timing is form-independent |
| Support | Dual Blades | fastest priority kill | any form kills it; slower = harder, not blocked |
| Summoner | Sword | clear summons + pressure source | Scythe clears wider; Blades kill source faster |
| Bruiser | Scythe | reach outside slam radius, big punish | Blades weave in/out; Sword is the safe middle |

Audit rule `[Proposal]`: if telemetry or playtest shows one form above ~70% usage against a job, or a job effectively unkillable in a form, that is a roster/balance defect to fix with [48](48-game-balance.md) — not a player error. Form-usage metrics are §11.3. Ultimate interaction: no regular enemy may require an ultimate (it costs Elyra HP `[Canon]`); ultimates are for elite, bruiser, and boss punish windows the player chooses.

### 4.3 Creature tiers — what kind of thing is it?

`[Proposal]` Every entry also carries a tier, which controls look, habitat, and story weight. Tiers are not difficulty ranks; a creature-tier swarm can kill a careless player.

| Tier | Meaning | Examples `[P]` | Look rules |
|---|---|---|---|
| Creature | natural wildlife, not corrupted | field beasts, orchard pests (non-hostile variants exist) | regional natural palette; no purple; readable as animal |
| Corrupted | once-living, overwritten | remnant soldiers, thorn beasts, dragon-like | corruption stage language (§8); purple budget by stage |
| Artificial | made beings / constructs | sanctuary wardens gone wrong, forge constructs (later arcs) | crafted materials, seams/joints; never Elyra's white-crystal language; artificial *people* are free people `[Canon]` and are never roster fodder |
| Church / human | organised people hunting Elyra | scout-hunters (Ch.3+) `[P]` | navy/red-cross heraldry budget; human silhouettes; writers own who and why |
| God-touched / god | divine remnant or corrupted god | retinues (Arc 2), corrupted gods, Aevon corpse finale | unique silhouette, boss/mini-boss handling via [18](18-boss-design.md); never a regular pack member |

Ethical/story guardrail `[Canon + Proposal]`: artificial beings and named peoples are people. Roster entries may include hostile constructs and hostile organised hunters as writers approve, but never "artificial-being fodder" or a species-as-enemy shortcut; species concentrations are non-exclusive `[Canon]`, so habitat text must never imply "this species = enemy".

---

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

Each step's first fight is winnable by carelessness-avoidance only; deaths there mean the tell failed, not the player (§12). Because the world is open, habitat gating (§10) must keep untaught jobs off the early wandering radius, or a curious player meets the support before the front-line and learns nothing except confusion `[Inference]`.

### 5.2 Pacing budget

`[Proposal]` One new job per story beat, never two in one encounter or one area. Between introductions, at least two combination fights re-use the new job with older ones. Chapter 1's seven introductions therefore need roughly 7 teach + 14 combine + gauntlet/boss beats; if the chapter's encounter count cannot hold that, cut a job to Chapter 2 rather than compressing teaching. A job introduced in the last third of a chapter must be examined by that chapter's boss or deferred — untaught-and-unexamined is dead production.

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

Forbidden compositions `[Proposal]`: support + summoner together; sniper + caster + support (three priority targets = no priority); bruiser + shield + support in Chapter 1 (three space-deniers, one token, no safe pocket); any pack whose correct answer is "stand still and trade"; any pack that only works if a specific form is equipped (§4.2). Ingress is staggered — everything-at-once erases the read `[Sourced via 07]`. Spawn-in must be visible/audible, never behind the camera or inside a thumb zone (§7.5).

---

## 6. Chapter 1 roster — counted proposal

All names are working names `[P]` for writers to approve/replace ([13](13-game-writing-story-dialogue-lore-quests.md) owns naming; canon/identity gate applies). "Size" is height/mass relative to Elyra at gameplay zoom. Cost tiers are defined in §9.4 (S/M/L). Corruption stages are defined in §8.1. Every entry: one question, one primary job, unique telegraph shape (§7.4), habitat outside Briarford plaza, no white crystal, purple only as corruption, danger red only as telegraph/eyes budget (§7.3).

### 6.1 Remnant Soldier — front-line `[Canon family, P entry]`

- **Canon basis:** remnant soldiers endlessly replaying the war in
  the West; Aldenmere's inner streets held by remnant soldiers and corruption pools `[Canon]`. A corrupted-remnant enemy already exists in project code (`scripts/corrupted_remnant.gd`, normal + boss modes, drawn-shape-equals-strike-shape telegraphs) `[Observed: code read 2026-12-27]`. This entry is its roster contract; behaviour detail stays with [17](17-enemy-ai.md).
- **Question:** Can you read a swing and punish the recovery?
- **Silhouette:** upright humanoid, one pauldron oversized, broken
  sword arm held low, head bowed then snapping up on aggro. Triangle-dominant, posture wrong ([31](31-character-design.md) shape language). Size 1.0× Elyra.
- **Telegraph:** narrow frontal sector (ground shape = strike
  shape), sword raised overhead — the roster's reference tell.
- **Corruption:** stage 2 (overwritten soldier, §8.1); purple in
  cracks/eyes/pool residue, armour still navy/rust readable.
- **Habitat:** Awakening Battlefield, ruin pockets, Aldenmere outer
  districts. Never Briarford plaza; village edge only as a story beat writers approve.
- **Form interaction:** favours Sword; teaches punish windows for
  all forms. Weakness data per analysis system `[Canon §5.5]`; code currently labels remnants weak to Radiance as working data `[Observed]` — balance owns whether that stands ([48](48-game-balance.md)).
- **Cost:** M (humanoid rig shared with 6.4/6.6). **Reuse:** the
  family rig and animation base for Banner Warden, Standard Remnant, and the boss variant — the single most valuable rig in Chapter 1.

### 6.2 Husk Runner — rusher / charger `[P]`

- **Question:** Can you sidestep a committed line instead of
  backpedalling?
- **Silhouette:** hunched quadruped-leaning humanoid husk, long
  arms, head low and forward; reads horizontal where the Soldier reads vertical. Size 0.9×, lower profile.
- **Telegraph:** long thin line on the ground, body coiled, audible
  scrape before the lunge; line locks at wind-up start (tracking limits owned by [17](17-enemy-ai.md)). Whiff = long recovery, crash into terrain/other enemies is a designed interaction `[P, after Death's Door §2.3]` — writers/QC confirm it reads as intentional, not a bug.
- **Corruption:** stage 2–3; more overwritten than the Soldier,
  less armour, more distortion. The stage difference must read at phone size (§8.2) or both entries collapse to stage 2.
- **Habitat:** roads and open plains between Briarford, Millow,
  Veywatch; ambush from ruin edges with audible cue, never silent off-screen spawn.
- **Form interaction:** favours Dual Blades dash-punish; Scythe
  punishes the whiff from reach.
- **Cost:** M (new posture on humanoid rig if proportions allow,
  else L — rig decision §9.3). **Reuse:** South thorn-beast rusher variant in Chapter 2 if silhouette job stays identical (§9.5).

### 6.3 Grave Mites — swarm `[P]`

- **Question:** Can you clear space without tunnel-visioning one
  target?
- **Silhouette:** low, round-triangular bodies, oversized jaw/
  mandible read, short legs; unmistakably not humanoid. Size 0.4–0.6× Elyra. In a pack they read as one moving texture with individual jaw snaps.
- **Telegraph:** individual small circle + jaw-open pose; pack
  attacks are token-limited so at most the canon telegraph budget is ever live `[Canon caps]`. No pack-wide simultaneous lunge.
- **Corruption:** stage 1–2 creature-corrupted `[P]`: battlefield
  carrion things touched by pools. Writers decide origin; roster requires only that they are not cute, not Elyra-adjacent, and not purple blobs (§7.3).
- **Habitat:** orchard/field edges, battlefield remains, ruin
  floors. Explicitly **not Briarford plaza** and not inside homes; a village-edge incursion is a story beat, not ambient placement.
- **Form interaction:** favours Scythe wide clear; Dual Blades
  clear by speed. This is the anti-single-target exam.
- **Cost:** S–M (simple rig, few animations, instanced thinking
  §9.2). **Reuse:** regional swarm variants (South thorn mites, North frost mites) by silhouette tweak + behaviour knob, counted as variants not new types.

### 6.4 Banner Warden — shield `[P]`

- **Question:** Can you stop hitting the front and take the angle?
- **Silhouette:** broad rectangle, tower shield with torn navy
  banner cloth (navy budget: route/church `[Canon]` — writers confirm heraldry use), helm crest horizontal. Widest Chapter 1 silhouette. Size 1.1×, wide.
- **Telegraph:** short wide frontal arc (shield slam) + shield-raise
  pose; frontal hits spark/clang with a distinct sound family so "wrong side" is audible ([14](14-audio-music.md) owns craft). Guard breaks by flank, dash-through timing, or interrupt point — never by raw DPS race (interrupt rules canon §5.7, owned by [07](07-combat-design.md)/[17](17-enemy-ai.md)).
- **Corruption:** stage 2; the banner is the tragedy — a soldier
  still holding a position nobody ordered. Writers own that read.
- **Habitat:** ruin pockets, gate/bridge chokepoints on the Millow
  road, Aldenmere outer streets. Placement needs flank space; a Warden in a corridor with no angle is a wall, not a question ([06](06-level-town-design.md) owns the space).
- **Form interaction:** favours Scythe reach around the guard;
  flanking answers in every form (§4.2).
- **Cost:** M (Soldier rig + shield prop + guard animations).
  **Reuse:** church-hunter shield variant in later arcs only if writers want the rhyme; silhouette must then change enough to read human, not remnant.

### 6.5 Pool Acolyte — caster / kiter `[P]`

- **Question:** Can you close distance or vacate marked ground
  before the cast lands?
- **Silhouette:** tall, thin, stooped over a corruption-pool staff/
  growth; vertical line with a round pool-orb accent. Size 0.9×, narrow. Must not read as Elyra (no white, no halo shape, no scarf silhouette — §7.3).
- **Telegraph:** ground circle at Elyra's position (caster) with
  rising audio pitch; rooted while casting, retreats between casts (kiter flavour, one job: ranged pressure). Projectile, if any, is slow, large, and dashable — sniper speed is Chapter 2's job.
- **Corruption:** stage 3; pool-touched, growths where hands were.
  Purple budget highest among regular Chapter 1 types, still shape-led (§8.2).
- **Habitat:** corruption-pool ruins, Aldenmere inner-edge pockets.
  Never near sanctuary, never in Briarford. Its habitat teaches "pools are dangerous ground" before any text says so.
- **Form interaction:** favours Dual Blades interrupt; Scythe
  punishes from outside the circle.
- **Cost:** M (humanoid rig variant + cast animations + ground-shape
  VFX link [15](15-vfx.md)). **Reuse:** regional caster variants (South thorn-caller, North echo-caller) with new ground-shape flavour inside the same vocabulary (§7.4).

### 6.6 Standard Remnant — support `[P]`

- **Question:** Can you kill the multiplier first while the pack
  pressures you?
- **Silhouette:** Soldier family, but carrying a tall standard pole
  with torn navy cloth — the tallest regular silhouette in Chapter 1, visible over packmates. Size 1.0× + standard height. The standard is the priority read; if playtesters cannot point at it first (§3.4), the entry fails QC.
- **Telegraph:** buff pulse = expanding ring from the standard +
  cloth flare + distinct audio cue; buffed packmates gain a visible rim/shape cue (never colour alone). The Standard itself has only a weak frontal poke — its threat is the pack.
- **Corruption:** stage 2. The horror is organisational: something
  still believes in formation. Writers own the implication.
- **Habitat:** Veywatch road, Aldenmere edge, battlefield muster
  points. Always with a pack; alone it teaches nothing.
- **Form interaction:** favours Dual Blades priority kill; every
  form can kill it, slower forms pay in pack pressure.
- **Cost:** S–M (Soldier rig + standard prop + pulse VFX/audio).
  **Reuse:** elite-support is forbidden in Chapter 1 (one modifier lesson at a time); later arcs may combine under §5.3 rules.

### 6.7 Battlefield Brute — bruiser `[P]`

- **Question:** Can you wait out the big swing and commit to the
  long punish window?
- **Silhouette:** massive rectangle-triangle, oversized weapon arm
  or maul growth, small head; the only regular type that dwarfs Elyra. Size 1.5–1.8×.
- **Telegraph:** large circle slam and wide sector sweep, longest
  wind-ups in the regular roster, longest recovery. Two attacks maximum in Chapter 1; a third attack is mini-boss territory ([18](18-boss-design.md)).
- **Corruption:** stage 3; armour fused with growth, silhouette
  distortion is the stage read.
- **Habitat:** Aldenmere outer edge, battlefield centre pockets,
  late-Chapter 1 gauntlet. Arena must grant a safe pocket and exit lanes (§5.3); never in tight village streets.
- **Form interaction:** favours Scythe reach; Dual Blades weave;
  ultimate window is a player choice, never a requirement (§4.2).
- **Cost:** L (new proportions/rig, slam VFX, audio weight).
  **Reuse:** elite Brute = Chapter 1 mini-boss encounter without a new type (§6.8); regional bruiser variants in later arcs.

### 6.8 Elite and rare treatments (modifiers, not types)

- **Elite** `[Canon modifier; P treatment]`: +scale, one added
  behaviour (e.g. Soldier gains a second swing; Runner feints the line once — late Chapter 1 only), visible armour/glow redundancy with shape change, skull-free readable marking that does not spend danger red as decoration. Elite Brute and elite Standard packs are Chapter 1's mini-boss beats; a named mini-boss with phases belongs to [18](18-boss-design.md).
- **Rare variant** `[Canon §5.6]`: ~5% random replacement, stronger,
  subtle-but-readable difference (glow/colour shift plus shape redundancy), **no marker**, better rewards, never a progression gate. Roster rule: rare treatment is authored per type (what changes visually) at the same time as the type, not bolted on later (§9.6).

### 6.9 The Chapter 1 boss boundary

`[Canon]` Chapter 1's boss is the corrupted battlefield remnant on the Western Awakening Battlefield; exact appearance, mechanics, and attack set are not locked (canon §17.1). `[Observed]` Project code already implements a boss mode for the remnant (phases at 66%/33%, sector sweep added in phase 2, fissure line in phase 3, wind-up floor respected). That code is a candidate implementation, not a canon lock on look or moveset.

Roster position `[Proposal]`: the boss is the remnant family's apex — same silhouette language scaled and distorted, so the exam reads as "the Soldier, perfected by corruption" — while moveset, phases, arena, and tuning are owned by [18](18-boss-design.md). This file owns only: it must examine Chapter 1's seven jobs' answers, it must not introduce a required verb the chapter never taught, and its production reuses the remnant rig family (§9.3) so Chapter 1 pays for one hero rig, not two. Open decision OD-2 (§14) tracks appearance/mechanics approval.

---

## 7. Silhouette and readability rules

Character look and cast family are owned by [31](31-character-design.md); this section is the roster-level contract enemies must satisfy inside that family. Iso contract and ground-shape vocabulary are owned by [50](50-isometric-game-design.md); telegraph timing by [07](07-combat-design.md).

### 7.1 The black-shape test, roster edition

`[Proposal]` Fill every Chapter 1 type solid black at gameplay zoom, in motion poses, beside Elyra, Nia, and its likely packmates. A type passes only if a viewer who has met it once can name its job from outline alone. Test from the isometric camera, not front view; test in a crowd of 6; test the wind-up pose, not only idle. Two types sharing dominant shape **and** palette slot fail as a pair even if each passes alone (after [31](31-character-design.md) §2.2). Chapter 1 shape assignments: Soldier vertical-triangle, Runner horizontal, Mites low-round, Warden wide-rectangle, Acolyte thin-vertical with orb, Standard tall-pole, Brute massive. No two share a primary read `[P]`.

### 7.2 Size bands

`[Proposal]` Relative to Elyra's height at gameplay zoom: swarm 0.4–0.6×, standard humanoid 0.9–1.1×, shield wide 1.1×, bruiser 1.5–1.8×, boss ≥1.8× or arena-scaled per [18](18-boss-design.md). Nothing hostile may be smaller than swarm band (it vanishes under thumbs/HUD) and nothing regular may exceed bruiser band (it becomes a boss read). Size is a job signal: players must learn "big = slow, long punish; small = many, clear space" and the roster must never lie about it. A fast bruiser or a tanky mite breaks the language for every later chapter.

### 7.3 Value and colour separation

- `[Canon]` Colour law (§1) is a budget, not a suggestion: white
  crystal only Elyra/sanctuary, purple only corruption + Elyra's scarf, red only danger/eyes/small cross, navy only banners/route/church.
- `[Proposal]` Enemies separate from ground by **value first**
  (darker or lighter mass than the local ground family), hue second. West ground is warm cracked stone, white marble, green reclaim `[Canon]`; remnant armour (dark steel, rust, navy cloth) must hold against all three, in day and night lighting, and in greyscale capture. If it only reads in colour, it does not read.
- `[Proposal]` Elyra must remain the findable figure in any fight:
  white bob + shards + purple scarf is her reservation ([31](31-character-design.md) §6). No enemy may use white hair mass, halo/ring head shapes, scarf-like purple cloth, or floating white shard shapes. Nia and companions must not share a hostile silhouette; companion design is owned by [47](47-ambient-npc-town-life-companion.md) / 31, roster rule is simply: if it could be mistaken for an enemy, it fails, and vice versa.
- `[Sourced]` Reserved colour only works if the reserve is real
  (§2.5): danger red on a harmless decoration, purple on a pretty flower, or white crystal on a loot prop each spend the language the roster depends on. Environment dressing is owned by [32](32-environment-storytelling.md); roster QC flags violations it spots (§12).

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

Rules: drawn shape = strike shape exactly `[Canon working contract, observed in remnant code]`; fill/progress shows time to impact; active moment has a distinct edge/flash state; harmless rings (buff) must differ in shape **and** motion from damage shapes; a shape reused in a later chapter keeps its meaning or is retired, never silently repurposed. Pose tells must differ in the first ~0.25 s of wind-up between attacks a player might confuse (after [18](18-boss-design.md) §3.2). Audio cue family per job ([14](14-audio-music.md)): charge scrape, cast rise, standard pulse, shield clang — sound carries the tell when the enemy is at screen edge, but never carries it alone.

### 7.5 Phone-size worst case

`[Proposal]` Every type is judged in the worst capture, not the best: landscape phone frame, gameplay zoom, 6 bodies, 3 live telegraphs, thumbs/HUD zones masked, night or corruption-tinted lighting, greyscale copy beside the colour copy. Pass = jobs, priority target, and live telegraph shapes are nameable in 2 s by someone who has finished Chapter 1's teaching beats. Mobile readability evidence: silhouette clarity and value contrast over texture detail at arm's length on a ~6-inch screen `[Sourced §16]`; a mobile boss slash that failed readability was fixed by ground shape synced to hitbox + stretchable wind-up pose, not by damage changes `[Sourced §16]`. Spawn/ingress must never place a wind-up under a thumb zone or off-camera without an audio cue.

---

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

Stage is story information: a region's stage mix tells the player how far gone it is before dialogue does. Chapter 1 stays at stages 1–3 with stage 3 rare and placed (pool ruins, Brute), so later chapters still have somewhere to go. Maren's corrupted arm/hand `[Canon]` is a person at stage 1–2 who remains himself — roster enemies must never imply that stage 2 people are simply monsters to farm; writers own that line ([13](13-game-writing-story-dialogue-lore-quests.md), [59](59-lore-worldbuilding-canon-continuity.md)).

### 8.2 Purple budget

`[Proposal]` Purple area grows with stage but **shape carries the stage, purple confirms it**: stage reads in greyscale from posture and distortion alone. Purple never appears as flat body colour (that reads as Elyra's scarf family or as decoration), never as elemental VFX, and never in Briarford plaza `[Canon]`. Corruption pools, cracks, and growths share one material language across environment and enemies so "pool = danger ground" transfers (environment craft owned by [32](32-environment-storytelling.md) / [53](53-terrain-ground-roads-water.md)).

### 8.3 Regional families (canon expression, roster translation)

`[Canon]` Per-region corruption: West purple pools + remnant soldiers; South drought-cracks + thorn beasts from corrupted wildlife; East crystal veins through stone + corrupted dragon-like beings in high places (crystal here is corruption growth, never Elyra's white crystal — writers/art must keep that distinction absolute); North frozen black ice + memory echoes; Center reality distortion and wrongful mimicry.

`[Proposal]` Each region gets a family: 2–3 job slots re-skinned by silhouette-level redesign (not palette), plus 1–2 genuinely new jobs per chapter (§0.2). Family identity = material + posture + habitat, job identity = silhouette + telegraph shape. A South thorn-beast rusher may share the Runner's line telegraph (meaning preserved) but must not share its outline. Dragon-like beings are East-concentrated `[Canon]`; the Chapter 3 dragon-like monster that kills Nia `[Canon]` therefore needs writer placement care — foreshadow with stage-1/2 signs (tracks, shed growth, a lesser corrupted wyrm-thing `[P]`) chapters before the event, never a surprise species. Open decision OD-4 (§14).

---

## 9. Production pipeline and cost per enemy

Craft owners: modelling [02](02-blender-character.md) / [12](12-blender-3d-modeling-deep.md), rig/animation [05](05-rig-animation.md), pixel textures [04](04-pixel-textures-3d.md) / [54](54-hand-painted-pixel-texture-production.md), import budgets [41](41-asset-pipeline-import-validation.md), VFX [15](15-vfx.md), audio [14](14-audio-music.md), AI hookup [17](17-enemy-ai.md). This section owns the roster-level bill: what one enemy costs and what may be shared.

### 9.1 Minimum animation set per type

`[Proposal]` No type ships below this set; missing clips are placeholder debt and block "final" status:

| Clip | Purpose | Notes |
|---|---|---|
| idle | habitat life, pre-aggro read | posture carries stage (§8.1) |
| move | chase/reposition | speed band readable from gait |
| wind-up (per attack) | the tell | stretchable to tuning without re-authoring `[Sourced §7.5]` |
| attack / active | strike pose | hitbox live only here ([07](07-combat-design.md)) |
| recovery | punish window | off-balance read, distinct from idle |
| hit / stagger | feedback + interrupt read | direction-aware if rig allows |
| death | resolution + corruption dissipate | never gore-dependent; writers/art own tone |
| aggro / alert | state change read | head snap, standard raise, jaw open — job-specific |

Boss/mini-boss additions (phase transition, roar/recovery) belong to [18](18-boss-design.md). Ambient-only creatures may drop attack clips but then may never become hostile by data flip.

### 9.2 VFX, audio, AI hookup checklist per type

`[Proposal]` Per type, authored together, not sequentially discovered: telegraph ground shape (pooled, shared material), active flash, hit spark family, death dissipate, buff/status rim if applicable; audio families for aggro, wind-up, active, hit, death, plus one idle/habitat cue; AI hookup = job parameters, attack list, token behaviour, leash/home, pack role ([17](17-enemy-ai.md) owns behaviour). Swarm types additionally need a pack-cost check: 6 bodies at 60 FPS design target with telegraphs live, on the named low-end floor device — device proof is NOT RUN until measured ([08](08-mobile-performance-godot.md) owns the gate).

### 9.3 Shared rig / skeleton strategy

`[Proposal]` Chapter 1 pays for three rigs, not seven:

| Rig | Types | Sharing rule |
|---|---|---|
| Humanoid remnant | Soldier, Warden, Standard, Acolyte (posture variant), boss variant | one skeleton, proportion/posture/prop differences; animation base shared, wind-ups job-specific |
| Husk / quadruped-lean | Runner (+ later thorn-beast) | separate posture rig; do not force onto humanoid if gait lies |
| Small creature | Mites (+ regional swarms) | simple rig, pack-instanced thinking |
| Bruiser | Brute | own proportions; may derive from humanoid skeleton scaled only if silhouette still passes §7.1 |

A shared rig is an economy only if silhouettes stay distinct; the moment sharing makes two jobs read alike, the saving is false and a new rig is cheaper than a confused player `[Inference]`. Retargeting/animation reuse rules are owned by [05](05-rig-animation.md).

### 9.4 Cost tiers with agent-time honesty

`[Sourced]` External anchors: a stylised 3D character traditionally runs roughly 35–40 hours concept-to-in-engine for one artist, with savings concentrated in blockout/sculpt/texture and near-zero savings in retopology of deforming areas, rigging, and engine setup; a medium indie team estimate puts one 3D enemy (concept, model, texture, rig, animation, VFX, SFX, behaviour) at 1–4 person-months depending on quality bar. These are human-team anchors, not Eclipsia agent measurements `[Inference]`.

`[Proposal]` Eclipsia tiers, stated as relative production units until the studio measures its own velocity (first finished enemy sets the unit; report actuals, never quote this table as fact):

| Tier | Shape | Chapter 1 examples | Relative cost |
|---|---|---|---|
| S | variant on existing rig: prop, posture, 2–3 new clips, pulse/rim VFX | Standard Remnant, rare treatments | 0.3–0.5× |
| M | new silhouette on shared rig family, full clip set, own telegraph/audio | Soldier (first, includes rig), Warden, Acolyte, Mites | 1× (Soldier 1.5× with rig) |
| L | new rig/proportions, heavy VFX/audio, mini-boss capable | Brute, Runner if rig splits, boss variant | 1.8–2.5× |

Chapter 1 bill `[Inference]`: roughly 7–9 M-units including the boss variant and elite/rare treatments. That is the real Chapter 1 content budget; any ticket adding an eighth regular type must name what it displaces. Agent parallelism speeds wall-clock, not QC: independent review, capture proof, and playtest remain serial gates (§12), and makers never self-QC.

### 9.5 Variant and reskin rules

`[Proposal]` A variant may change: material/palette family, regional growths/props, one behaviour knob (speed band, attack count, buff target), habitat, stage. A variant must keep: job, telegraph shape meaning, size band, priority read. A variant must change silhouette enough to pass §7.1 as a different creature in its region. Palette-only change = same enemy, counted once, never announced as new. Job change = new type, counted and taught as new. Elite and rare are modifiers (§6.8), never variants. Every variant entry records `variant_of` in its EnemyDef (§11) so the roster audit can count honestly.

### 9.6 Elite/rare authoring rule

`[Proposal]` Elite behaviour change and rare visual change are authored with the base type, reviewed in the same capture set. Retrofitting them later is how markers, colour-only reads, and unanswerable stacks happen (§2.6). One elite behaviour per type in Chapter 1; stacking elite + rare on one spawn is forbidden until balance/QC prove the read survives ([48](48-game-balance.md)).

---

## 10. Placement, habitat, density, respawn

World/region structure owned by [21](21-world-design-open-world.md), town/level layout by [06](06-level-town-design.md), navigation/fast travel by [46](46-map-navigation-fast-travel-quest-tracking.md). This section owns where roster types may live and how often the player meets them.

### 10.1 Habitat logic

`[Proposal]` Every type declares: region(s), named spawn areas, spawn conditions (story phase, corruption state, time/weather if used), and forbidden zones. This is also the bestiary contract `[Canon §5.5]`: region + named areas + conditions, never pinpoint guarantees. Rules:

- Briarford plaza and sanctuary interiors: no hostile spawns, no
  corruption `[Canon]`. Village safety is a story promise; breaking it is a writer-approved set piece, never ambient placement.
- Teaching order is protected by habitat (§5.1): untaught jobs do
  not ambient-spawn inside the early wandering radius.
- Habitat must make fiction sense: Wardens at chokepoints,
  Acolytes at pools, Standards at muster points, Mites at remains and field edges, Runners on roads/open ground where a line charge has room, Brutes where a safe pocket exists.
- Species/region concentration is never exclusivity `[Canon]`:
  a type may appear outside its home region with a fiction reason (migration, corruption spread, church movement) recorded in its EnemyDef; dragons remain East-concentrated `[Canon]`.
- After cleansing/god-death region changes `[Canon]`, habitat
  tables change with the region: cleansed areas lose stage-3 types first. Roster tables are versioned by story phase (§11).

### 10.2 Density and encounter frequency

`[Proposal]` Density is measured in fights per route-minute and jobs per fight, not bodies per square metre. Ambient packs are small (2–4), authored encounters carry the teaching/combination load, and empty road is a pacing tool — constant combat flattens both story and reads `[Inference]`. No ambient pack may exceed the §5.3 recipes; ambient does not mean uncomposed. Fast-travel routes (sanctuary to sanctuary `[Canon]`) must not force re-clearing the same gauntlet on every trip; respawn rules below carry that.

### 10.3 Respawn and the sanctuary death loop

`[Canon]` Death returns Elyra to the last sanctuary; leash/reset restores a regular enemy and closes chip-damage exploits; boss and collected rewards never reset that way (canon §5.7). `[Proposal]` Roster rules inside that: regular packs respawn on sanctuary rest/death-return or region re-entry after a story beat, not on a short timer in view of the player; elite/rare rolls re-roll on respawn; authored teaching encounters do not respawn as teaching (they become ambient composition or stay cleared, per quest state owned by [13](13-game-writing-story-dialogue-lore-quests.md)). Farming audit: if a respawning pack is the best XP/material source in its chapter, that is a degenerate loop for [48](48-game-balance.md) §6.3 to break — story grants the majority of progression so farming is never required `[Canon §6.1 direction]`. Roster contribution: no type may be both the easiest kill and the best reward in its region.

---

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
  status              candidate|qc_passed|final (independent QC only)
```

### 11.2 Validation rules `[Proposal]`

A roster entry fails validation when: job or tier missing; telegraph shape outside the vocabulary or already owned by a different meaning; any wind-up below the canon floor; habitat includes a forbidden zone (plaza/sanctuary) without a writer-approved set-piece flag; variant without `variant_of`; elite/rare treatment missing for a regular type; name still a working name at final status; `status=final` without independent QC record. Validation proves consistency, not fun — playtest gates (§12) prove the rest ([56](56-content-authoring-tools-data-design.md) §6.4 makes the same distinction).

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
| Production honesty | candidate/final counts match QC records | final claimed without capture [58] |
| Farming loop | story progression dominates rewards | one pack is the best farm [48] |

Playtest method and proof ladder are owned by [27](27-qa-playtest.md); QC verdicts by [58](58-qc-quality-control.md). Metrics without a recorded build, device, and method are `[Unknown]`, not `[Observed]`.

---

## 12. QC gates — all NOT RUN

`[Proposal]` Independent code QC; makers never self-QC code. Art has no independent art-QC gate — maker conformance + Neonyne look verdict decide art. Every gate below is **NOT RUN** as of 2026-12-27 (Chapter 1 not ready, Gate 1A 0/2 [historical snapshot — verify in studio/STATUS.md], device NOT RUN). A gate passes on evidence — real Blazium capture at gameplay zoom, named build, named device where relevant — never on intention.

| Gate | Check | Evidence |
|---|---|---|
| ROS1 | Black-shape roster test (§7.1): 7 types + Elyra + Nia, motion poses, iso view | capture set, independent naming test |
| ROS2 | Telegraph vocabulary audit (§7.4): one shape/one meaning, drawn = strike | frame-stepped capture per attack |
| ROS3 | Worst-case phone capture (§7.5): 6 bodies, 3 telegraphs, greyscale pair | phone-frame capture, 2 s naming test |
| ROS4 | Teaching order (§5.1): each job met alone before combined, on main route and wandering radius | route playthrough record |
| ROS5 | Composition legality (§5.3): caps, token, exclusivity, forbidden recipes | encounter table audit + playthrough |
| ROS6 | Priority read: support/caster identified as first target | first-time-player observation |
| ROS7 | Form viability (§4.2): every job beatable in every form, favoured ≠ required | playtest matrix 7 jobs × 3 forms |
| ROS8 | Corruption stage read (§8): stages separable in greyscale, purple budget held, plaza clean | capture set + habitat audit |
| ROS9 | Production completeness (§9.1–9.2): clip set, VFX, audio, AI hookup per type | per-type checklist, independent sign-off |
| ROS10 | Performance: worst pack at 60 FPS design target on floor device | device measurement ([08](08-mobile-performance-godot.md)) |
| ROS11 | Data validation (§11.2) clean; bestiary habitat text matches placement | validator output |
| ROS12 | Rare/elite read (§6.8): noticeable without marker, no colour-only signal | capture pair normal/rare/elite |

Failing ROS1–ROS3 blocks "final" for the type; failing ROS4–ROS7 blocks chapter readiness claims; ROS10 blocks any performance claim. Report format follows the studio digest: PASS / FAIL / BLOCKED / NOT RUN per gate, no blended percentages.

---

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
| Final status without independent QC | ROS9 record missing or maker-signed |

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
[ ] Rig family + full clip set (§9.1, §9.3)
[ ] VFX + audio family + AI hookup listed (§9.2)
[ ] Elite behaviour + rare treatment authored (§6.8)
[ ] EnemyDef validates; bestiary fields present (§11)
[ ] Cost tier + what it displaces if roster grows (§9.4)
[ ] ROS gates scheduled with independent QC (§12)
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
| OD-3 | Husk Runner rig: humanoid posture variant or separate rig (§9.3) | rig/animation [05](05-rig-animation.md) | Runner production |
| OD-4 | Chapter 3 dragon-like monster: placement, foreshadowing line, lesser wyrm-thing approval (§8.3) | writers + [59](59-lore-worldbuilding-canon-continuity.md); canon gate | Chapter 2 roster lock |
| OD-5 | Church/human hunter enemies: who, why, from which chapter (§4.3) | writers; canon gate | Chapter 3 roster lock |
| OD-6 | Grave Mites origin and tone (carrion creature vs corrupted pest) | writers | Mites final art |
| OD-7 | Banner heraldry on Warden/Standard: navy cloth use approval (§6.4/§6.6) | writers/art [31](31-character-design.md) | Warden/Standard final art |
| OD-8 | Sniper/summoner/splitter exact Chapter 2 forms (South family) | roster + writers | Chapter 2 planning |
| OD-9 | Elite marking language that spends no reserved colour (§6.8) | art [30](30-art-direction-bible.md) / [31](31-character-design.md) | elite production |
| OD-10 | Measured agent production unit (§9.4) after first finished enemy | studio integrator | any roster growth ticket |

No open decision here blocks starting the Remnant Soldier family rig, which every Chapter 1 path needs. OD-1/OD-2 block calling anything by a final name or look.

---

## 15. Worked example — one fight, read end to end

`[Proposal]` Veywatch road, mid-Chapter 1, recipe "Priority" (§5.3): 1 Standard Remnant + 2 Remnant Soldiers ingress first, 1 Husk Runner joins as wave 2. The player sees the tall standard over the Soldiers (priority read, ROS6), hears the pulse ring, and must choose: dash past the Soldiers' sectors to kill the Standard in Dual Blades, or clear a Soldier first while buffed. The Runner's line then forces movement exactly when the player wants to stand and finish the Standard. Every tell is a different shape (sector, ring, line), at most one wind-up is live under Chapter 1's token until the design graduates, Elyra stays findable by white bob and shards, and no form is required — Scythe clears the Soldiers wider but reaches the Standard slower. If a playtester dies here and cannot say which shape hurt them, the fight — not the player — is sent back (§12 ROS3/ROS5).

---

## 16. Sources (accessed 2026-12-27; URLs copied verbatim)

Internal: canon `gdd-canon.md` §5.5–5.7, §6.1, §7.3, §11, §17.1; project code `scripts/corrupted_remnant.gd` (read 2026-12-27); Playbooks [06](06-level-town-design.md), [07](07-combat-design.md), [17](17-enemy-ai.md), [18](18-boss-design.md), [21](21-world-design-open-world.md), [31](31-character-design.md), [44](44-how-to-research-game-dev.md), [48](48-game-balance.md), [50](50-isometric-game-design.md), [56](56-content-authoring-tools-data-design.md), [59](59-lore-worldbuilding-canon-continuity.md), BOUNDARIES.md.

External:

- Enemy archetypes as a small role vocabulary; compositions;
  overlap muddies the read: https://hayao.dev/docs/codex/system-enemy-archetypes
- Readability hierarchy, salience, silhouette before colour:
  https://hayao.dev/docs/codex/pattern-readability
- One job per enemy; enemy cards; introduce/combine/twist:
  https://www.tyrbo.ai/enemy-design-document
- One verb per enemy; roster as curriculum; tells as content:
  https://gamedesignerx.com/blog/one-verb-per-enemy-building-a-roster-that-teaches-your-combat-system
- Enemy archetype framework, pressure/payoff (lead, not load-bearing):
  https://www.jonwalker.design/portfolio-docs/enemy-archetypes
- Hades enemy/boss counts, Tartarus 8 types, Elite armour:
  https://teemo.dev/game-design/hades/systems/enemies-and-bosses-reference/
- Hades reskin/repetition criticism (failure case):
  https://www.xboxtavern.com/hades-review/
- Hades regional design principles (level/enemy co-design):
  https://kotaku.com/hades-level-design-is-less-random-than-it-seems-1845254545
- Alabaster Dawn break bars, affinity/weapon swapping, target choice:
  https://powerupgaming.co.uk/2026/05/12/alabaster-dawn-early-access-review/
- Alabaster Dawn hands-on: placement/delays, forced learning:
  https://www.rpgfan.com/2026/05/04/alabaster-dawn-hands-on-preview/
- Death's Door enemy behaviour, prioritisation, rolling shells:
  https://www.tech-gaming.com/deaths-door/
- Death's Door new-foe-as-miniature-exam pacing:
  https://geektogeekmedia.com/geekery/video-games/weekly-cheapery-deaths-door-a-dreary-delight/
- Children of Morta corruption premise, procedural dungeons:
  https://gamescape.buzz/articles/games-like-cult-of-the-lamb/
- Hollow Knight boss count including variations:
  https://hollowknight.wiki/mw/index.php?title=Bosses_(Hollow_Knight)&oldid=97797
- Hollow Knight reserved colour / silhouette-first pipeline:
  http://teemo.dev/game-design/hollow-knight/systems/art-direction-and-visual-language/
- Diablo elite affix composition groupings:
  https://www.diablowiki.net/Boss_mods
- Diablo affix same-ness criticism (failure case):
  https://us.forums.blizzard.com/en/d4/t/monster-abilities-should-be-specific-to-monster-type/224298
- Diablo affix stacking criticism (failure case):
  https://us.forums.blizzard.com/en/d4/t/the-elite-affix-stacking-is-absurd/83807?page=2
- Per-enemy production stages and 1–4 person-month anchor:
  https://www.gamedeveloper.com/business/how-i-run-my-indie-studio-part-2-content
- Stylised character hours by stage; where savings do/don't occur:
  https://meshyflix.com/concept-to-3d-indie-workflow/
- Character pipeline stages; silhouette change cost grows downstream:
  https://sunstrikestudios.com/en/blog/how-game-characters-are-made/
- Mobile readability: silhouette/value over texture detail:
  https://funfatstudios.com/blog/1970s-grindhouse-saul-bass-game-art-direction/
- Mobile boss telegraph failure and fix (ground shape + wind-up):
  https://kwtgames.com/projects/king-davids-battles.html

Source quality note `[per 44 §2]`: counts for Hades/Hollow Knight come from wiki-derived compilations, not developer publications, and are used only as order-of-magnitude benchmarks. Production anchors are human-team estimates used as relative-cost reasoning, not Eclipsia measurements. Forum criticism is used as a failure-case signal, not as design authority. No source here settles canon, balance numbers, or device performance; those remain with their owners and NOT RUN gates.
