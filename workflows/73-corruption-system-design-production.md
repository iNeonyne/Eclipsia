# 73 — Corruption System: Design, Production, and Chapter 1 Scope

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only); narrative → 13 words/system, 59 truth/reveal, 62–66 structure/arcs/scene/branching/state (roles/02+13).
> **Summary card:** Corruption system: stage ladder, spread/cleanse/sever/absorb rules. 59 owns truth/reveal, 70 shard/absorb presentation.
> **NOT RUN owner:** roles/02 + roles/04 + roles/13. **Unblock:** ladder adopted and owner files (45/61) migrated by integrator sync.

> **Project lock:** Eclipsia — dark-fantasy action RPG, **3D isometric**, pixel-texture style, **mobile-only
> Android**, Blazium 0.9.149 / GDScript. Chapter 1 first (Briarford / West). Canon (`gdd-canon.md`) + master
> directive + Neonyne's latest direction win over this file on any conflict. Publish / spend / identity / device
> / listening gates need Neonyne's go. Excluded and never re-proposed here: localization, accessibility,
> marketing, monetization.
>
> **Boundary — owns:** corruption as *one* cross-domain system: the unified stage ladder and its mapping from
> the scattered ladders, spread and cleansing rules as *system* rules, gameplay effect per stage, the shared
> visual language (shape + value + motion, purple discipline in use), sanctuary interaction, story-gating caps
> for what each chapter may show, the corruption data/state model, production cost of the system, and its QC
> gates. **Does not own:** lore truth, reveal order, and what corruption *is* (59); vegetation execution,
> scatter, and grass states (45); which enemies exist, their jobs, and roster composition (61); colour law
> itself (30); combat rules, telegraph timing, and encounter caps (07); numeric balance (48); environment
> storytelling and dressing grammar (32); shard/absorb presentation craft
> ([70](70-elyra-shard-forms-production.md) — 12 separate 2D crystal sprites;
> this file states only the corruption-side contract 70 must satisfy). **Supersedes:** nothing. Where 45 §12.3 and 61 §8.1 number stages
> differently, §3 below proposes one ladder and a migration mapping; until the studio adopts it and Scout syncs
> the owners, 45 and 61 keep their local numbering inside their own execution sections and this file is the
> translation table, not a silent override. **Status:** researched 2026-12-27;
> BOUNDARIES ownership row present (integrated as topic owner). Every gate
> in §14 is **NOT RUN**. Nothing here is verified in-engine or on device.
> README/ROUTER/studio/finder sync is integrator-owned — verify there;
> content remains proposal until adopted.

Labels used throughout, per 44: `[Canon]` = locked in canon or restated from the owner Playbook that carries the
lock; `[Sourced]` = external evidence with verbatim URL in §17; `[Proposal]` = this file's recommendation,
reversible until adopted; `[Verify]` = checkable claim not yet checked in Blazium/device/capture; `[Unknown]` =
canon or design gap nobody may silently fill. A proposal repeated in three files is still a proposal.

---

## 1. Verdict in one page

1. **Corruption is one system with four separate axes, not one number.** `[Proposal]` Every corrupted thing
   carries: **stage** (how overwritten it is, §3), **activity** (dormant / active / spreading / severed),
   **reversibility class** (place, person, or full — §4.3, from canon), and **regional expression** (how
   West/South/East/North/Center wear it, 61 §8.3). Collapsing these into "corruption level 3 = stronger enemy,
   more purple, harder zone" is the failure this file exists to prevent.
2. **One stage ladder, names primary, numbers secondary.** `[Proposal]` Clean → Trace → Touched → Overwritten →
   Consumed → Entity-Touched, plus **Restored-Scarred** as an orthogonal post-cleansing state, not a stage.
   This reconciles 45's four vegetation stages and 61's five enemy stages without deleting either file's
   distinctions (§3.2 mapping).
3. **Spread is authored, never simulated against the player in Chapter 1.** `[Proposal]` No real-time tile
   conversion, no timer eating the map while the player explores. Corruption advances or retreats on story state
   changes, in pre-baked zone states. Terraria proves simulated spread works — and proves its cost: containment
   labour and base anxiety that Eclipsia's authored story cannot afford (§2.2).
4. **Cleansing is permanent for places, partial for people, impossible for the fully corrupted — and scars
   always remain.** `[Canon]` via 59 §3. Any mechanic that lets the player scrub a person back to untouched, or
   a cleansed place back to pristine, breaks canon no matter how good it feels.
5. **Stage reads in greyscale: shape first, value second, motion third, purple confirms.** `[Proposal]`,
   extending 61 §8.2 and 45 §17.8. If a stage only reads as "more purple," it fails. Purple is a reserved signal
   (30 §4.1); spending it as the only channel bankrupts the signal.
6. **Chapter 1 shows traces, not the truth.** `[Proposal]` caps in §10: plaza zero (canon), ambient Trace,
   placed Touched, remnant core Overwritten, Consumed rare and placed, Entity-Touched never. The entity does not
   notice Elyra until Nia's death at the end of Chapter 3 `[Canon]` — Chapter 1 corruption must therefore behave
   like weather and wounds, not like a mind hunting the player.
7. **No Elyra corruption meter in Chapter 1.** `[Proposal]` Pools are readable hazard ground under 07's
   telegraph law; exposure bookkeeping, resistance gear, and cure consumables are rejected for Chapter 1 (§2,
   §6.4). Elyra's relationship to corruption is a story reveal spent over twelve chapters, not a HUD bar spent
   in the first hour.
8. **The system is cheap if built as shared kit, ruinous if built per asset.** `[Proposal]` One corruption
   material family (30 §5.1), one growth/prop kit, one pool/hazard construction, pre-baked vegetation state
   swaps (45 §17.8), stage as data on existing enemies (61) — §12 costs it. Per-enemy bespoke corruption art is
   the budget trap.

**Decision question this file answers** (44 §1.1): *In Eclipsia Chapter 1 on mobile, does one unified
stage/activity/reversibility model — authored spread, permanent place-cleansing with scars, greyscale-readable
stages, purple spent only as confirmation — let a player read "how far gone is this place/creature/person, and
what can still be saved" from a single phone-frame capture, without a corruption meter and without breaking the
reveal spine?* Kill threshold: if blind capture review (§14, gate C2) cannot sort stages or keeps reading
corruption as decoration/element, the visual language — not the caps — gets redesigned before more content is
built on it.

---

## 2. Reference games — take / adapt / reject

Four systems, four different answers to "what does corruption *do*." Evidence is wiki/guide-level (mechanics
documentation), certainty **moderate** for mechanics, **low** for intent — no developer postmortem was found for
any of the four in this pass `[Unknown]`, so nothing below claims why a studio chose a rule, only what the rule
observably is and what it would cost Eclipsia. URLs verbatim in §17.

### 2.1 Hollow Knight — the Infection `[Sourced]`

Observable system: a single reserved hue (orange) marks the antagonistic force across eyes, growths, pustules,
and areas; progression is visible on bodies (eyes first, then masses overtaking the form); a known area
(Forgotten Crossroads) transforms into its infected version mid-game after a story trigger, so the player
revisits a safe place and reads the change; early infection can be halted in individuals, full infection is not
cured person-by-person — resolution is at the source, in the ending.

- **Take:** one hue, closed vocabulary, spent nowhere else — the direct ancestor of Eclipsia's purple law (30
  §4.1, 61 §2.5). Also take the *revisit transformation*: a place the player knows changing state is worth more
  than a new corrupted place (§10.4, §32 before/after states).
- **Adapt:** body progression eyes→masses becomes Eclipsia's posture→distortion progression (§7.2); Hollow
  Knight is 2D side-view, so its read is silhouette-in-profile — Eclipsia must re-prove the read at iso pitch,
  in a crowd of six, at phone size (61 §7.5).
- **Reject:** infection-as-dream/memory metaphysics. Eclipsia corruption is overwriting by an outside entity
  `[Canon]`; borrowing dream logic would invent canon. Also reject hit-particle colour as a primary tell — too
  small at iso zoom to carry stage information.

### 2.2 Terraria — the Corruption `[Sourced]` (the failure/dissenting case)

Observable system: a purple biome that converts vulnerable blocks within a radius, slowly before Hardmode
(grass/thorns, adjacency) and aggressively after (many block types, three-tile reach); containment by three-tile
trenches and sunflowers; cleansing by Purification Powder (small) and the Clentaminator spray (large, through
blocks); boss kills change spread rate; the biome changes enemy spawns and can displace NPCs and eat progression
areas if ignored.

- **Take:** the *legibility of the boundary* — players can see exactly where corruption ends and plan around it;
  and the principle that cleansing tools scale with progression (small early, large late).
- **Adapt:** boundary legibility becomes Eclipsia's authored gradient with a readable edge (§5.2, 32 §4.2:
  gradients, not cliffs — but the edge itself must still be findable). Tool scaling becomes story-gated
  cleansing scope (§5.3), not a spray gun.
- **Reject, firmly:** real-time simulated spread in an authored story RPG. It converts exploration into property
  defence, punishes the player for doing Chapter 1 slowly, and would eventually threaten Briarford plaza — which
  canon forbids absolutely. Reject also total purification to pristine: Terraria blocks revert to originals;
  Eclipsia cleansed places keep scars `[Canon]`. Reject percentage-of-world purity reporting; it turns
  corruption into homework (59 §10 already rejects global-% completion for the same reason).

### 2.3 Tears of the Kingdom — Gloom (and Breath of the Wild — Malice) `[Sourced]`

Observable system: Gloom is hazard ground and enemy-infused damage that *locks* hearts — max health reduced
until cleansed at a Lightroot, sunny food, or leaving the Depths; resistance via food/armour; infused monsters
deal the same locked damage; the substance also decayed the world's weapons. Malice, its predecessor, is black-
purple pools that damage on touch, with destructible eyeball nodes whose destruction removes the surrounding
pool, and possessed creatures freed by destroying their nodes.

- **Take:** Malice's **node** idea — a corrupted patch has a heart the player can act on, so cleansing is a verb
  with a target, not a mop. Adapted as the anchor (§5.3). Also take Gloom's lesson that corruption damage should
  feel *different in kind* from ordinary damage, not just bigger.
- **Adapt:** "different in kind" without a second health economy. Eclipsia has no hearts to lock and no
  conventional gear `[Canon]`, so resistance armour/food is unavailable by canon, not merely by taste. The
  difference-in-kind must come from presentation and rules the player can state (§6.4), owned numerically by 48.
- **Reject:** the exposure/locked-max-HP meter for Chapter 1 (see §1.7); reject weapon decay — Elyra's shards
  are never looted/forged/equipped and no god grants power `[Canon]`, so gear-rot has nothing legal to attach
  to; reject eyeballs literally — mimicry in Eclipsia is always *wrong* `[Canon]`, and a neat functional eye-
  organ reads as designed biology, which is a canon claim nobody has made `[Unknown]`.

### 2.4 Genshin Impact — the Withering `[Sourced]`

Observable system: bounded zones anchored by a Tumor with branches; standing in the zone accumulates a Decay
gauge (with a zone minimum that cannot be reduced) that cuts resistance and max HP and kills at full stacks held
too long; safe pockets (Candles of Life) drain the gauge; clearing is a fixed ritual — destroy branches with a
granted tool, defeat the summoned guardian, destroy the Tumor — after which the zone is cleared permanently and
never expands in gameplay despite lore saying it recurs.

- **Take:** three things. (a) **Permanent clear, no regrowth in gameplay** — matches canon's permanent cleansed
  sanctuaries. (b) The **zone minimum**: some places are simply worse and no amount of care makes them safe — a
  clean way to grade zones without new mechanics. (c) **Safe pockets inside danger** as authored geography.
- **Adapt:** the ritual becomes Eclipsia's anchor-severance (§5.3) but must not become a fixed three-step
  checklist repeated per zone; the Withering's identical ritual is its known fatigue risk, and Eclipsia zones
  are story places, not respawning content. Safe pockets become sanctuary reach and severed ground (§8), not
  candles.
- **Reject:** the Decay gauge itself for Chapter 1 (same reasoning as Gloom, §6.4), party-wide stat shaving as
  the corruption feel, and red as corruption colour — red is danger/eyes/heraldic cross in Eclipsia `[Canon]`,
  so a red corruption would collide with telegraphs.

---

## 3. The unified stage ladder

### 3.1 Canon floor the ladder must not break

From 59 §3 (summary; canon wins): corruption is **overwriting**, not an element and not Void; the entity wants
to consume/overwrite the world, learns only via corruption/hosts, mimicry is always wrong, never resurrection,
cannot create or resurrect a person; **full corruption is irreversible** and destroys original intelligence (61
§8.1); partial corruption can only be slowed/severed at cost; Severance cannot purge a fast lethal living-body
wound; cleansed sanctuaries are permanent and scars remain; regions visibly change after cleansing and god
deaths; corruption never in Briarford plaza; purple = corruption + Elyra's scarf/lining only, white crystal =
Elyra/sanctuary only (30 §4.1).

Anything beyond that floor — transmission route, incubation, whether corruption needs a host to spread, what
severance physically is, who can perform it, what it costs — is `[Unknown]` until writers/canon rule. This file
designs *around* those unknowns and flags every place a mechanic would accidentally answer one (§15).

### 3.2 The ladder `[Proposal]`

| Stage | Name | One-line definition | Purple | Agency / identity |
|---|---|---|---|---|
| C0 | **Clean** | Untouched; natural/regional read | None | Full |
| C1 | **Trace** | Stressed, wrong at the edges; something has passed or is near | None, or a single placed accent | Full; unaware or uneasy |
| C2 | **Touched** | One wrong thing is now part of it: vein, crack, growth, eye | Present, localised | Full, but marked; can be slowed/severed at cost |
| C3 | **Overwritten** | Posture/form wrong; original still readable underneath | In cracks/eyes/residue, structural accents | Compromised; personhood is the writers' call, never assumed gone |
| C4 | **Consumed** | Silhouette distorted/fused; original barely readable | Structural; growth is load-bearing | Original intelligence destroyed `[Canon]` for creatures; for persons this is the irreversible line |
| C5 | **Entity-Touched** | Reality distortion, wrongful mimicry, rift language | Plus wrongness no palette explains | A channel, not a creature; 59 governs |
| R | **Restored-Scarred** | Cleansed place (or severed person) after the fact | Absent or dead traces only | Place: permanent, scarred. Person: themselves, marked forever |

Rules of the ladder:

- **Names are the API.** Content, tickets, and data use `trace`, `touched`, …; numbers exist only for ordering
  and validator comparisons. This is deliberate: the old files' numbers conflict, the names mostly do not.
- **R is not C0 and not a stage.** A restored place must never read as never-touched (§7.4). 45's "sanctuary-
  restored" vegetation is R-state vegetation, which is why it never belonged on the same axis as its stages 1–3.
- **Stage is not difficulty, HP, or reward tier.** A C2 creature can be the hardest fight in a chapter and a C4
  the easiest; composition and jobs (61, 07) decide difficulty. The moment stage inflates stats by formula,
  players learn to read stage as a level number and stop reading it as story.
- **Stage is not morality.** C2–C3 persons remain persons until canon says otherwise (Maren). Enemy roster use
  must never imply stage-2 people are farmable monsters (61 §8.1, restated as system law).
- **Skipping is allowed in placement, not in meaning.** A zone may place C4 beside C1 if story demands (a
  consumed brute at a trace-level road), but the *gradient* rule (§5.2) then owes the player an explanation in
  geography — a pool, a ruin, a corpse — not silence.

### 3.3 Migration mapping (45 and 61 keep working)

| Old reference | Meaning there | Unified |
|---|---|---|
| 45 §12.3 stage 1 Stressed | desaturated, drooping, dry, **no purple yet** | **C1 Trace** |
| 45 §12.3 stage 2 Touched | purple veining, purple-tipped dead branches, flowers gone | **C2 Touched** |
| 45 §12.3 stage 3 Corrupted | dead black-purple trees, ash/purple ground overwrite, no healthy green | **C4 Consumed** (vegetation passes through C3 as blackened, half-dead stands — 45 to confirm the C3 vegetation read when it next edits `[Verify]`) |
| 45 §12.3 stage 4 Sanctuary-restored | healthy green returns, pale/gold accents | **R Restored-Scarred** (45's version must gain the scar read, §7.4) |
| 45 §17.8 Corrupted grass | thorn-kinked, purple tips/veins only, tendril edge | **C2–C3** by density; the tendril edge *is* the C1→C2 gradient |
| 61 §8.1 stage 0 Untouched | natural palette, correct posture | **C0 Clean** |
| 61 §8.1 stage 1 Touched | one wrong thing, posture mostly correct | **C2 Touched** (61 has no Trace tier for enemies; C1 creatures are ambient/foreshadowing only, §6.2) |
| 61 §8.1 stage 2 Overwritten | posture wrong, armour/cloth readable | **C3 Overwritten** |
| 61 §8.1 stage 3 Consumed | silhouette distorted/fused | **C4 Consumed** |
| 61 §8.1 stage 4 Entity-touched | reality distortion, mimicry | **C5 Entity-Touched** |

Cost of adoption: one rename pass in 45/61 when Scout syncs, plus validator enum update (§11). Benefit: a
designer can now say "this valley is C2, its soldiers are C3, its pool heart is C4" and every discipline means
the same thing. Until adoption, tickets must cite stage by name *and* file ("Touched (45 §12.3 s2 / 73 C2)") —
ambiguous bare numbers are a review flag.

### 3.4 The other three axes

- **Activity** `[Proposal]`: `dormant` (present, not spreading, may be ancient), `active` (harming/spreading
  now), `spreading` (authored to advance on a story beat), `severed` (cut off from source; stage frozen, may
  decay to R for places only via cleansing). Activity is what makes two C3 zones feel different: a dormant C3
  ruin is archaeology, an active C3 pool is a threat. Chapter 1 default is dormant/active; `spreading` requires
  a named story beat (§10).
- **Reversibility class** `[Canon-derived]`: `place` (cleansable, permanent, scarred), `person-partial`
  (slow/sever at cost, never reverse), `full` (irreversible). Assigned by writers per entity, never inferred
  from stage alone — a C3 place and a C3 person have opposite futures and the game must never blur them.
- **Regional expression** `[Canon via 61 §8.3]`: West purple pools + remnant soldiers; South drought-cracks +
  thorn beasts; East crystal veins through stone + corrupted dragon-like beings in high places; North frozen
  black ice + memory echoes; Center reality distortion and wrongful mimicry. Expression changes material and
  silhouette family; it never changes stage meaning, purple law, or reversibility. East's crystal veins are
  corruption growth, **never** Elyra's white crystal — the single most dangerous visual collision in the game
  (§7.5).

---

## 4. What corruption is allowed to mean (story contract)

59 owns truth and reveal; this section is the system-side contract that keeps mechanics from leaking truth
early.

### 4.1 The reveal spine as a mechanic budget `[Canon]`

- Aevon created Elyra; Elyra learns this **only in the finale, from Aevon**. Aevon sacrificed their body as
  trap/anchor, is dead, and their consciousness is trapped in the corpse the entity controls.
- The entity **first notices Elyra at Nia's death, end of Chapter 3**. Before that, corruption cannot react to
  Elyra *personally*: no targeted ambushes by the entity's will, no voice, no mimicry of people she knows, no
  corruption that "recognises" her shards. Hazards may be dangerous; they may not be *interested*.
- Ending order: kill/free Aevon → absorb/destroy corruption → lose powers/crystals → quiet helping life.
  Therefore no mid-game mechanic may let Elyra absorb corruption as a routine resource, cleanse the world
  wholesale, or spend corruption as currency — each would spend the ending early. (Absorb presentation contract:
  §9.)
- Corrupted gods are killed; Ashkar is the one normal god Elyra kills. Stage language for gods is writers'/59
  territory `[Unknown]` — this file forbids only one thing: a god rendered as a big C4 enemy with a stage label
  in data the player can infer. Boss craft is 18.
- Maren Holt: travelling healer, suspects Elyra's identity until church scouts name her in Chapter 3; epilogue
  corrupted arm/hand, cannot use healing magic, learns plant healing, **never cured**. When the arm is
  corrupted, and by what, is `[Unknown]` in the material given to this file — no mechanic, item, or sanctuary
  interaction may be designed that would obviously have prevented or cured it (§8.3).

### 4.2 Knowledge caps per chapter (system view)

What the *systems* may show, independent of dialogue (59/13 own words):

| Chapter band | Max stage shown | Entity presence | Cleansing shown |
|---|---|---|---|
| Ch.1 | C4 rare/placed; no C5 | None personal; dormant/active hazard only | Sanctuary safety; at most one small severance/cleansing beat if writers place it `[Unknown]` |
| Ch.2–3 | C4 placed; C5 foreshadow only if 59 approves | Still un-noticing until Nia's death (end Ch.3) | Place-cleansing introduced as story, scars visible |
| Ch.4–8 | C5 in bounded places | Noticing; learning via hosts `[Canon]` | Severance at cost; partial-person cases |
| Ch.9–11 | C5 widening; Center grammar | Active opposition | Regional change after cleansing/god deaths `[Canon]` |
| Ch.12 | Finale grammar | Confrontation via Aevon | Absorb/destroy; then powers lost — systems must support a post-power epilogue state |

Rows beyond Chapter 1 are `[Proposal]` scaffolding for data design (§11), not story commitments; writers may
move any boundary, and the data model must survive the move without rework.

### 4.3 Persons: the Maren rule

`[Proposal]` system law, from canon: **a corrupted person is a person with a condition, not an enemy with a
stage.** Concretely: person-stage is never shown in UI, never used as a targeting/aggro input, never summarised
by a bestiary-style label, and never resolved by combat. Partial corruption in a person may change what they can
do (Maren loses healing magic) and what they must learn instead (plants) — that is character writing (13/59),
and systems' only job is to not contradict it: no cure item, no sanctuary reset, no "purify" verb targeting
people. If a future design needs Elyra to *help* a partially corrupted person, the verb is sever/slow at a cost
writers name, and the mark remains visible afterwards (R-state person read, §7.4).

---

## 5. Spread and cleansing rules

### 5.1 Spread: authored states, story-triggered `[Proposal]`

- The world is divided into **corruption zones** (authored volumes with a stage, activity, expression, and
  anchor — §11). A zone's state changes only on named story/quest events, never on timers, random rolls, or
  player absence. Returning after ten hours away finds the world as the story left it.
- Between states, transition is a **beat, not a simulation**: pre-baked before/after planting and dressing swaps
  (45 §17.8 mechanics, 32 §7.4 before/after lists), ideally witnessed or discovered as change (Hollow Knight's
  revisit lesson, §2.1), never watched creeping tile by tile.
- Spread direction is authored along geography that means something — road, river, battlefield, ruin, sanctuary
  reach failing — so the map of corruption is also a map of history (32 cause/effect). Random radial blobs are
  an anti-pattern (§13).
- What corruption *needs* in order to spread (host, proximity, death, belief, time) is `[Unknown]`. Zone
  authoring must therefore record a `spread_rationale` in plain words per zone, so that when canon rules, zones
  that contradict the ruling are findable by grep instead of by memory.

### 5.2 Gradients and edges `[Proposal]`, after 32 §4.2 and 45 §12.3

- Every zone boundary is a **gradient over distance**: C4 core → C3 → C2 → C1 trace → C0, with an ash/dead
  buffer at the outer edge (45's ash buffer + lobed spread). The player should feel leaving safety before being
  told, and should be able to point at where "it starts."
- Lobed, irregular edges; no circles, no straight lines, no grid alignment. Edge shape follows terrain features
  (§5.1).
- The one hard boundary in the game is canon: **corruption stops before Briarford plaza, absolutely** —
  validator-enforced zero (§11.3), in every state, including story states that threaten Briarford. Threat may
  approach the gate; purple may not enter the plaza. If a future chapter's story wants that broken, it is a
  canon change needing Neonyne/writers, not a level-design decision.
- Sanctuary reach (§8) is the other hard edge, and it must read as *held*, not as a gradient that happens to
  stop: ordered planting, maintained ground, white crystal only at the sanctuary itself.

### 5.3 Cleansing and severance `[Proposal]` inside canon

Three distinct verbs; never merge them in UI, data, or dialogue vocabulary (13 owns the words; this file owns
the distinction):

1. **Sever** — cut a zone/creature/person-partial off from its source or anchor. Stage freezes; activity becomes
   `severed`. For places, severing is the prerequisite to cleansing; for persons, severing is the *maximum* help
   and the mark remains. Cost and performer are `[Unknown]` canon — design must leave a cost slot (§11) rather
   than assuming free.
2. **Cleanse** — places only. Zone becomes R Restored-Scarred, permanently. Vegetation/dressing swap to R-state
   (45), scars remain (dead trees standing, cracked stone, memorial, changed planting), region visibly changes
   `[Canon]`. No re-corruption of a cleansed sanctuary `[Canon]`; whether a cleansed non-sanctuary place can be
   re-corrupted by later story is `[Unknown]` — data must allow it, Chapter 1 must not use it.
3. **Absorb/destroy** — finale only (§9). Not a verb the player owns during the campaign.

Anchor design (adapted Malice node / Withering Tumor, §2.3–2.4): an active zone may have an **anchor** — a
growth, pool heart, corrupted structure, or creature — whose defeat/destruction enables severance. Rules: the
anchor is readable as the zone's heart from its silhouette and placement, not from a marker alone; destroying it
is a combat or exploration act under 07/61 rules, not a separate minigame; the ritual shape varies by place (no
fixed three-branch checklist, §2.4); and an anchor is never a person. Whether *every* zone has an anchor, and
what anchors are in truth, is `[Unknown]` — Chapter 1 may use at most the pool-heart form already implied by
61's Pool Acolyte habitat, and even that needs writers' placement (§10).

### 5.4 What spread/cleansing may never do

- Never punish absence, slowness, or backtracking (no Terraria clock).
- Never gate the main path behind optional cleansing; knowledge-as-key only in small doses (59 §10), never the
  only gate.
- Never cleanse as currency grind: no corruption essence, shards-from-corruption, or purity percentage. Rewards
  for cleansing are the place itself changed, routes opened, people safer, story — plus ordinary progression
  systems owned by 19/49, which must not denominate in corruption.
- Never resurrect or restore a person via cleansing `[Canon]`.
- Never let cleansing erase history: R-state keeps scars, and NPC memory of the corrupted time is writers'
  material, not reset by a flag.

---

## 6. Gameplay effects per stage

Combat rules, telegraphs, and caps are 07; roster jobs are 61; numbers are 48. This section states only what
stage *means* for play.

### 6.1 Places and ground

| Stage | Ground/place effect `[Proposal]` |
|---|---|
| C0 Clean | Normal traversal; sanctuary/town rules as authored |
| C1 Trace | No mechanical effect. Pure read: stressed planting, dead patches, wrong quiet. Teaching layer |
| C2 Touched | Placed hazards only (a pool edge, a growth blocking a path); traversal otherwise normal; first purple is a reveal, not a tax |
| C3 Overwritten | Hazard ground is a real route-planning factor: pools/cracks shape arenas and paths; safe ground is authored and readable |
| C4 Consumed | Ground itself is the encounter's second opponent, inside 07's telegraph budget — hazard shapes obey the same shape=strike honesty as enemy telegraphs |
| C5 Entity-Touched | Place rules may break (mimicry, wrong geometry) only as authored story beats under 59; never as random modifiers |
| R Restored | Safe traversal; scars are dressing and memory, not hazards, unless writers place a specific remnant |

Hazard-ground honesty: pool edge = danger edge, exactly, with a visible fringe the player can stand on safely
while learning (Malice's safe fringe, §2.3, adapted). Damage cadence, grace period, and whether pools damage,
slow, or both are 48/07 numbers `[Proposal: brief grace on first contact so a brush is a warning, standing is a
cost — test, don't assume]`. Dash across a pool must be a designed question with a designed answer per
placement, not an accident of pool width (07 §2.5).

### 6.2 Creatures and enemies

- Stage expresses itself through **posture, silhouette, and behaviour flavour**, never through stat multipliers
  (§3.2). A C3 remnant still believes in formation (61's Standard Remnant) — that organisational horror is the
  effect; +20% HP is not.
- C1 creatures are ambient/foreshadowing (wrong-quiet wildlife, a stressed beast that flees) and are not combat
  roster entries. If it can be fought, it is C2+ and belongs to 61.
- Behaviour differences by stage must stay inside the job contract (61 §4): a C4 rusher still telegraphs as a
  rusher. Stage may add *one* readable behaviour twist per type (relentlessness, pool affinity, formation-
  keeping), authored with the type, reviewed in the same capture set (61 §9.6 elite/rare rule applied to stage).
- Corruption pools and stage interact: e.g. Pool Acolyte's habitat teaches "pools are dangerous ground" (61
  §6.5). Whether standing in a pool empowers enemies is `[Proposal: no in Chapter 1]` — it doubles the hazard
  read and invites kiting exploits; revisit only with a playtest question attached.
- Death of a corrupted creature: dissipate/residue read (61 §9.1 death clip), never gore-dependent, never a
  lootable corruption item. Whether killing corrupted creatures spreads, seeds, or cleanses anything is
  `[Unknown]` canon — default: it does none of those; the zone state is the zone state.

### 6.3 Persons

No mechanical stage effects on named persons beyond what writers author per character (§4.3). Ambient NPCs in a
C2+ place show it through behaviour and dressing (47 owns ambient life; 32 owns dressing), not through a hidden
infection timer. There is no NPC corruption simulation, no villager-turning event system, and no quarantine
management minigame in Chapter 1 `[Proposal]` — if a later chapter wants one, it is a new system proposal
against this file, with canon rulings first.

### 6.4 Elyra and exposure — the rejected meter

`[Proposal]` Chapter 1 has **no exposure gauge, no locked HP, no resistance stat, no cure consumable**. Reasons,
in order: canon gives Elyra no gear and a finale absorb that must not be pre-spent (§4.1); Gloom/Withering
gauges work in games whose health economy can absorb a second currency, and Eclipsia's cannot without 48
redesigning around it; a meter teaches players that corruption is a resource to manage, when Chapter 1 must
teach that corruption is a *wrongness to read*. Elyra takes ordinary hazard consequences from pools (§6.1) and
ordinary combat consequences from enemies (07). Whether Elyra *can* be corrupted, is immune, or is something
else entirely is `[Unknown]` and finale-adjacent — no Chapter 1 system may imply an answer, including by
omission of a meter being read as immunity: dialogue and UI simply never raise the question in Chapter 1 (59
rationing).

Revisit trigger: if playtest shows pool hazard reads as ordinary lava with purple paint — i.e. difference-in-
kind (§2.3) failed — the fix order is presentation first, rules second, meter last, and a meter proposal must
come with 48 numbers and a canon ruling on Elyra's nature.

---

## 7. Visual language — shape + value + motion, purple confirms

Colour law is 30 §4.1 and is not re-tabled here. This section is how corruption *uses* its reserved colour
without spending the reserve.

### 7.1 The four channels, in priority order `[Proposal]`

1. **Shape.** Stage distorts silhouette: droop and sparsity (C1), one asymmetric growth/vein/crack (C2), posture
   wrong and growth structural in places (C3), fused/distorted outline, original barely readable (C4), wrong
   geometry/mimicry (C5). Test: black-shape line-up per stage at gameplay zoom (61 §7.1 method), sorted blind.
2. **Value.** Corruption darkens and desaturates its host before it purples it: ash-grey, blackened bark,
   drained ground (45 C1–C2, §17.8 root colours). Corrupted masses sit *below* the local ground band or carry
   the darkest darks in frame, while purple emissive is the accent inside that darkness (30 §5.1 corruption
   material: mid/wet, purple emissive, dark mass, never white). Test: greyscale capture still sorts stages and
   separates pool edge from ground.
3. **Motion.** Healthy = coherent wind, ordered sway (45 §17.8); corrupted = irregular phase, stiff jitter,
   droop that does not recover, growths that pulse out of sync with wind. Motion difference must survive at
   phone size and must never hide telegraphs (45 anti-pattern). Test: motion clip, not stills (45 GR4).
4. **Purple.** Confirmation and focus only: veins, tips, cracks, pool hearts, eyes. Purple area grows with stage
   (61 §8.2) but is budgeted (§7.3) and never appears as flat body colour, elemental VFX, or decoration. First
   purple in Chapter 1 is a designed reveal beat (32 §7.3), framed and unmistakable, before the first corruption
   enemy.

Sound is the fifth channel (14 owns craft): corrupted places lose ordinary ambient life before they gain
corruption sound; a wrong-quiet C1 that players notice is worth more than a C3 drone. Audio never carries stage
alone (07 §2.2 two-channel rule, applied to stage reads).

### 7.2 Stage reads by domain

| Stage | Vegetation (45 executes) | Creature/enemy (61 executes) | Place/architecture (32 executes) | Person (31/13 execute) |
|---|---|---|---|---|
| C1 Trace | desaturated, drooping, sparse, dry; no purple | ambient only; wrong behaviour, correct body | wear level rises (30 §5.3 L2→L3 edge), lamps fewer, maintenance stops | unease; no mark |
| C2 Touched | purple veining, purple-tipped dead branches, flowers gone | one wrong thing; posture mostly correct | purple creep on one structure, pool edge present | one mark; themselves; slow/sever possible at cost |
| C3 Overwritten | blackened half-dead stands, ash ground, green only in pockets `[Verify with 45]` | posture wrong, armour/cloth readable, purple in cracks/eyes | collapse with creep direction, heraldry fallen, no human light | writers' call per character; never a roster read |
| C4 Consumed | dead black-purple trees, ash/purple overwrite, no healthy green | silhouette fused/distorted, growth structural | ruin grammar fully corruption, not ancient (32 §4.2) | irreversible line; not a person any more in system terms — writers govern any exception |
| C5 Entity-Touched | wrong growth, mimicry of healthy forms | reality distortion, wrongful mimicry | geometry/memory wrongness, authored beats only | channel/host questions are 59's; no template |
| R Restored | healthy green returns, pale/gold accents, **dead scar trees remain standing** | n/a (creatures do not restore) | repaired with visible difference, memorial, changed use | mark remains, life rebuilt around it (Maren's plants) |

Ancient ≠ corrupted (32 §4.2): old divine/Center ruin decays by time, moss, and white-crystal remnants where
canon allows; corruption decays by purple creep and wrong growth. A ruin brief states which grammar it uses;
mixing both everywhere makes both meaningless.

### 7.3 Purple budget `[Proposal — prove in capture, then lock numbers]`

- **Per screen:** one dominant saturated accent per scene focus (30 §4.2). In a corruption scene that accent is
  the pool heart/anchor or the highest-stage creature — not every growth at once. If everything glows, nothing
  is the heart.
- **Per asset:** purple is veins/tips/cracks/eyes, a minority of surface area at C2–C3, structural but still not
  flat-fill at C4 (61 §8.2). Elyra's scarf must remain findable in a C3 fight: no enemy or growth may use scarf-
  like purple cloth masses (61 §7.3).
- **Per zone:** purple density follows the gradient (§5.2); the C1 ring is purple-free so the C2 edge reads as a
  threshold.
- **Emissive:** corruption purple emissive never out-glows sanctuary white in the same frame (30 §5.1: white
  crystal is the brightest emissive; nothing else may out-glow it). Night captures are mandatory — purple
  emissive at night is where budgets go to die.
- **Shadow violet** stays desaturated (30 §4.5): a shadow ramp that reads as corruption is a palette defect, not
  atmosphere.

### 7.4 The scar read (R-state) `[Proposal]`

Restored must read as *healed*, not *reset*: dead trees left standing among new green, cracked stone repaired
with different stone, planting that is tended but young, a memorial or changed building use, banners re-hung but
not identical. 45's sanctuary-restored vegetation and 32's before/after lists gain one line each: **name the
scar**. A cleansed place with no scar fails review even if beautiful, because it teaches players that cleansing
erases — the exact lesson canon forbids for persons. The same rule in miniature: severed persons keep the mark;
restored places keep the scar; the visual rhyme is intentional and writers may use it.

### 7.5 Known collision risks

- **East crystal veins vs white crystal** (§3.4): corruption crystal is dark-mass + purple emissive, angular-
  wrong, growing *through* stone; sanctuary crystal is white, brightest in frame, ordered. Never the same
  silhouette family, never white corruption crystal, never purple sanctuary crystal. Any capture where a tester
  hesitates is a fail.
- **Elyra's scarf vs corruption purple:** scarf is cloth, worn, moving with her; corruption purple is
  vein/crack/pool, attached to hosts. No purple cloth on enemies/NPCs, no purple banners, no purple roofs (30
  §4.1).
- **Danger red vs corruption:** telegraphs own red (07/30). Corruption effects never flash red; pool active
  states use shape/edge/motion change, not a red fill.
- **Navy heraldry vs corruption dark:** fallen navy banners in C3+ places read by absence and damage (32 §4.1),
  not by turning purple.
- **Regional expressions vs stage meaning:** South drought-cracks and North black ice must still sort as C1–C4
  by shape/value/motion with purple confirmation, or the region has invented a second system. Each region's
  first zone passes the same blind sort (§14 C2) before its kit multiplies.

---

## 8. Sanctuary interaction

Sanctuary facts `[Canon via 59/BOUNDARIES]`: heal/repair/save/skill/fast-travel; white crystal =
sanctuary/Elyra only; cleansed sanctuaries permanent, scars remain; fast travel sanctuary→sanctuary; death
returns Elyra to last sanctuary as gameplay only, never referenced in-world. Sanctuary count and spacing are
`[Unknown]`/21-owned; this section owns only the corruption interface.

### 8.1 Reach and boundary `[Proposal]`

- Each sanctuary has an authored **reach**: ground that is C0 or R, ordered planting (45 sanctuary grass state:
  soft, ordered, never white blades), maintained paths, no corruption hazard, no hostile habitat. Reach radius
  is level design (06/21), recorded in zone data (§11) so validators can assert no corruption zone overlaps it.
- The boundary reads as *held*: a tended edge, a gate, a shrine line, planting change — the player learns
  "inside this, I am safe" from geography, then the UI may confirm. Enemies do not cross it; if a story beat
  besieges a sanctuary, that is a scripted exception with writers' names on it, and the plaza rule still holds
  for Briarford.
- A corrupted/uncleansed sanctuary (if writers place one) is a zone with an anchor (§5.3): sever → cleanse →
  R-state sanctuary, permanent thereafter. Whether Chapter 1 contains one is `[Unknown]`; the data model
  supports it either way.

### 8.2 What sanctuary does to corruption states

| Target | Sanctuary effect |
|---|---|
| Elyra | Heal/repair/save/skill/travel `[Canon]`; no exposure to clear (§6.4); no corruption status removed because none is tracked |
| Zone inside reach | Held at C0/R; cannot advance while sanctuary stands `[Proposal]` |
| Zone outside reach | Unaffected; sanctuary use is not remote cleansing |
| Corrupted person brought there | Safety, care, slowing at most — never cure (§4.3). Maren rule is absolute |
| Severed place | May complete cleansing only via its authored beat, not by proximity alone `[Proposal]` |

### 8.3 The Maren test

Before any sanctuary/cleansing feature ships, ask: *if this existed in the epilogue, would Maren's arm be cured,
preventable, or trivial?* If yes, the feature contradicts canon and is cut or re-scoped, however good it feels.
The same test with Elyra substituted guards the finale: *if this existed in Chapter 1, would the absorb/destroy
ending still be necessary?*

---

## 9. Elyra absorb — presentation contract (link to Playbook 70)

Absorb/destroy corruption is the ending's second movement, after kill/free Aevon and before losing powers
`[Canon]`. Presentation craft belongs to Playbook 70; this file states
the corruption-side contract any absorb presentation must satisfy, and designs no absorb mechanic for the
campaign.

- **Not a resource verb.** No absorb button, gauge, or stockpile during Chapters 1–11. If a mid-game beat shows
  Elyra interacting with corruption directly, it is authored, bounded, and costly, and writers rule on what it
  implies about her nature before it is built `[Unknown]`.
- **Direction of flow reads correctly.** Corruption moves *into* Elyra / is destroyed through her, at visible
  cost, and does not make her stronger in any system the player can spend. Purple may touch her silhouette in
  that moment precisely because the scarf has carried the colour all game — the rhyme is available to
  70/writers; whether it is used is their call, not this file's.
- **White stays white.** Shards/crystal never turn purple as a power-up read; if corruption overwhelms crystal
  visually, it is as damage and loss, preceding the loss of powers, not as an upgrade form.
- **Aftermath is playable.** Systems must support post-absorb, post-power epilogue state: zones R/scarred at
  scale, no shard forms, quiet-life content. Data flags for world-state (§11) must not assume corruption zones
  exist forever.
- **No early tutorial.** Chapter 1 must not teach absorb-shaped inputs (hold-to-drain, channel-on-pool) that
  players will read as a promise. Sever/cleanse interactions, if any in Chapter 1, use ordinary interaction
  grammar (42).

---

## 10. Story gating — what Chapter 1 may show

Chapter 1 is West/Briarford: battlefield memory, a maintained village, remnant enemies, pools at the edge of the
known. Caps below are `[Proposal]` except where marked canon; writers (13/59) may tighten them, and loosening
any cap needs a named reason recorded in the zone brief.

### 10.1 Hard caps

- **Briarford plaza: zero corruption, zero purple** `[Canon]`. Includes props, planting, VFX, enemy ingress, and
  story states. Validator-enforced (§11.3).
- **Briarford maintained core: C0**, with C1 trace allowed only as authored edge dressing (a stressed garden at
  the gate, not the plaza) if writers want the gradient to start inside the palisade.
- **Stage ceiling: C4 rare and placed** (61's Consumed: Pool Acolyte habitat, Brute, pool ruins), **no C5, no
  mimicry of persons, no entity voice/attention** (§4.1). Stage mix default: ambient C1, placed C2, remnant core
  C3.
- **First-sighting beat before first corruption enemy** (32 §7.3): framed purple creep on dead tree/fence at the
  village edge, learned in safety, then met as danger. The beat is a teaching asset; cutting it for scope
  requires replacing the teaching, not deleting it.
- **No cleansing of a person, no cure item, no absorb, no exposure meter** (§§4.3, 6.4, 9). At most one small
  place-severance/cleansing beat, and only if writers place it; Chapter 1 can ship with cleansing shown only as
  sanctuary safety, and the system still works.

### 10.2 Traces cap — how much purple Chapter 1 spends `[Proposal]`

Purple is a budget across the chapter, not only per screen (§7.3):

- Count **purple-bearing placements** (growths, pools, creep props, C2+ creature accents) per area in the zone
  brief; Briarford core areas: 0; edge/road areas: single digits, each placed; pool ruins / battlefield heart:
  the chapter's one dense spend.
- A player crossing Briarford → gate → road → first pool should meet purple in that order: none → trace (no
  purple) → first vein → pool. If a route audit finds purple earlier than the first-sighting beat, the
  placement is wrong regardless of how it looks.
- Screenshot test: any Chapter 1 capture of Briarford must pass 30's reserved-colour sample (no saturated purple
  that is not Elyra's scarf); any capture outside must show purple only where the zone brief says it is.

### 10.3 Teaching order `[Proposal]`

1. Safe home reads safe (plaza grammar, 32 §7.1).
2. Trace: stressed/dead planting, wrong quiet — noticed, not explained.
3. First purple: placed creep, framed, no enemy.
4. Pool as hazard ground: fringe, grace, dash question (§6.1).
5. C2/C3 remnant enemies: posture read, job read (61 teaching order).
6. Sanctuary reach: held boundary, safety geography.
7. C4 placed: pool heart/Brute — the chapter's ceiling, seen as exception. Each step is one new idea (33 owns
   onboarding craft); combining steps 4+5 in the first pool fight is allowed only after each has been met alone
   (07 teach-once-alone rule).

### 10.4 Change over Chapter 1

Briarford before/after states (32 §7.4) may move the *edge* — barricade, lamps, banners, notice board — but
never the plaza's zero. If corruption threatens Briarford in story, it threatens from outside the held boundary
and the drama is defence/preparedness, not purple in the plaza. A revisit-transformation (§2.1) is available at
the edge/road scale: a known C1 trace becoming C2 after a beat is the largest Chapter 1 spread event this file
recommends.

---

## 11. Data and state model (Blazium / GDScript)

Content data schemas and validation craft are 56; coding craft is 40; save/streaming implementation is 20. This
section owns the corruption entities and their invariants. All code below is `[Proposal]` sketch, `[Verify]`
against Blazium 0.9.149 before use — upstream Godot behaviour is moderate-certainty evidence, not proof (44 §3).

### 11.1 Entities

```gdscript
# CorruptionZoneDef (Resource, authored, versioned with content)
id: StringName            # stable, never reused
stage: Stage              # CLEAN TRACE TOUCHED OVERWRITTEN CONSUMED ENTITY
activity: Activity        # DORMANT ACTIVE SPREADING SEVERED
expression: StringName    # west_pool, south_thorn, east_vein, north_ice, center_wrong
anchor_id: StringName     # "" if none; anchor is never a person
reversibility: StringName # place | person_partial | full (persons: writers only)
spread_rationale: String  # plain words, grep-able (§5.1)
chapter_gate: int         # earliest chapter this state may be shown
scar_note: String         # required if cleansable: what remains (§7.4)
cost_slot: StringName     # sever/cleanse cost key; "" = undecided [Unknown]
```

```gdscript
# CorruptionZoneState (save data, per zone id)
state: StringName         # as_authored | severed | cleansed_r | story_variant:<id>
story_flag: StringName    # event that put it here; "" = initial
```

- **Stage lives on zones and on creature/person definitions, not on instances**, except where a story beat
  promotes a specific individual (then it is a named variant with writers' sign-off, not a random roll).
- **Persons have no stage field in gameplay data.** If writers need to track a person's condition, it is a story
  flag owned by 13/59 content, invisible to combat/AI/UI systems (§4.3). This is a schema-level guarantee, not a
  convention.
- **Elyra has no corruption field.** No exposure, resistance, or absorb stockpile in save data Chapter 1 (§6.4).
  Adding one later is a schema migration with a canon ruling attached.
- Zone geometry is authored volumes/masks aligned with chunking and scatter masks (45 §17.4: one mask field,
  multiple outputs; 26 scatter; 53 ground). Corruption mask, keep-clear mask, and plaza-zero mask are the same
  authoring surface, validated together.

### 11.2 Runtime behaviour

- Hazard ground (pools/cracks) uses `Area3D` detection or authored ground-mask sampling — pick one per hazard
  class and record it. `Area3D` emits `body_entered`/`body_exited` when `monitoring` is true, and overlap lists
  update once per physics step, so signal-driven state (entered → grace timer → tick) is preferred over per-
  frame polling `[Sourced]` (§17). `[Verify]` in Blazium with the real controller (60 owns bodies/layers;
  corruption hazards get a named layer, never a borrowed one).
- No per-frame zone simulation. State changes are event-driven (story flag → swap pre-baked chunk/dressing
  variants → update mask). Idle cost of the corruption system should be indistinguishable from zero outside
  hazard areas `[Proposal; Verify by profile, 08 owns the gate]`.
- Visual state swaps reuse 45's mechanics: instance-colour/tint sets, pre-baked two-state chunks for Chapter 1
  corruption edge, flower/fruit chunk toggles, ground tint changing in step with planting (45 §17.8). Smooth
  shader-driven stage morphing is later work, only if a beat needs witnessed transition, and must re-prove
  readability mid-morph.
- Enemy stage presentation is data on the EnemyDef (61 §11): stage enum + growth/prop attachments + one
  behaviour twist flag. No separate "corrupted version" scene per type unless silhouette genuinely changes (61
  §9.5 variant rules).

### 11.3 Validators `[Proposal, extends 41/45/56 validation]`

Fail the build/content check when:

1. Any corruption mask, purple albedo/emissive asset, or C1+ zone intersects the Briarford plaza volume — in any
   story state.
2. A zone's `chapter_gate` is later than the chapter that places it, or C5 appears before its gate, or `ENTITY`
   stage lacks a 59 sign-off field.
3. A cleansable zone has an empty `scar_note`; a `SPREADING` zone has no named story beat; any zone has an empty
   `spread_rationale`.
4. A person definition carries a gameplay stage field; an anchor references a person; a cure/purify verb targets
   persons.
5. Purple appears in a healthy-region atlas cell / non-corruption material (45 §13.3 palette check, extended to
   props and cloth).
6. A sanctuary reach volume overlaps an active corruption zone.
7. Stage enum values are bare integers in authored content (names are the API, §3.2) or old 45/61 numbers appear
   without the §3.3 mapping comment during migration.

Validators check legality, not quality: silhouette, gradient feel, and scar readability are judged gates (§14),
per 41 §8.4's division.

### 11.4 Save, streaming, determinism

Zone states are small flag sets in save data (20 owns format); chunk streaming loads the variant matching
current state, deterministically — re-entering an area reproduces identical planting/dressing for the same state
(45 GR8 determinism applied to corruption states). No corruption state may depend on visit order, frame timing,
or random seed. Death/ respawn at sanctuary (gameplay only) does not reset zone states, severance progress, or
anchor defeats unless a boss/encounter rule (18/ 07) explicitly says so for that encounter.

---

## 12. Production cost

Costs are relative units until the studio measures its own velocity (61 §9.4 honesty rule); first finished zone
sets the unit. Agent parallelism speeds wall-clock, not QC.

### 12.1 Shared kit (build once, Chapter 1)

| Item | Shape | Relative cost `[Proposal]` |
|---|---|---|
| Corruption material family | shared master material(s): dark mass + purple emissive veins, pool surface, crack/creep decal-or-mesh set (30 §5.1, 15 VFX craft) | 1× (includes night/day proof captures) |
| Growth/prop kit | veins, thorn growths, pool-heart anchor, dead-tree variants, creep props — modular attachments, not per-asset sculpts (03 craft) | 1–1.5× |
| Vegetation state set | C1/C2/C3–C4/R variants for West species via tint + pre-baked chunk swaps (45) | 0.5× if 45 states land as designed; 2× if per-species remodels creep in |
| Hazard ground | pool mesh/material + Area3D/mask hookup + fringe/grace logic + telegraph-honesty proof | 0.5× |
| Zone data + validators | §11 schema, mask authoring, validator rules 1–7 | 0.5×, saves multiples later |
| Enemy stage attachments | growths/posture variants on existing rigs (61 cost tiers S–M per type) | inside 61's Chapter 1 bill, not additive, if §11.2 data rule holds |

### 12.2 Per-zone cost

A new zone at an existing stage/expression: placement, gradient authoring, dressing list, capture set — **S**. A
zone introducing a new expression (first South thorn zone, first East vein): kit extension + blind-sort proof —
**M–L**, budgeted as kit work, not level work. A C5 zone: writers/59-led, bespoke, **L+**, never templated.
Cleansing variants double a zone's dressing/planting states (before + R), not its geometry; budget the R state
when the zone is authored, not when the cleansing beat is written.

### 12.3 Cost traps

- Per-enemy bespoke corruption sculpts (use attachments + posture).
- Per-zone unique materials/shaders (one family, parameterised).
- Smooth stage-morph shaders before pre-baked swaps are proven insufficient.
- Simulated spread (Terraria envy) — a simulation team, a containment UX, and a canon conflict, bought to solve
  a problem authored states already solve.
- Building C5/Center grammar during Chapter 1 "for later." Later has its own chapter budget; Chapter 1 pays for
  C1–C4 West only.

---

## 13. Anti-patterns (instant review flags)

Detection test in brackets; any one blocks "final" status.

1. **Purple = stage.** Stage unreadable in greyscale. [Greyscale sort]
2. **Purple decoration.** Purple flowers, cloth, roofs, banners, or "pretty" growths in healthy areas.
   [Reserved-colour sample, 30]
3. **Plaza leak.** Any corruption/purple in Briarford plaza, any state. [Validator §11.3.1 + capture]
4. **Recolour corruption.** Same asset, purple tint, called a stage. [Black-shape line-up unchanged = fail]
5. **Stat-stage.** HP/damage/speed multiplied by stage. [Data audit]
6. **Meter creep.** Exposure/resistance/cure economy appearing without canon ruling + 48 numbers. [Schema audit
   §11.1]
7. **Cure creep.** Any verb/item/sanctuary effect that un-marks a person. [Maren test §8.3]
8. **Pristine cleansing.** R-state with no scar. [Scar note + capture]
9. **Simulated spread.** Timers/random conversion eating the map. [Design doc grep: spread without named story
   beat]
10. **Checklist ritual.** Identical sever/cleanse steps per zone. [Compare two zone briefs side by side]
11. **Interested corruption (pre-Ch.4).** Entity attention, voice, or personal mimicry before Nia's death. [59
    review]
12. **White corruption / purple sanctuary.** Colour-law inversion, including East veins reading as sanctuary
    crystal. [Capture pair]
13. **Red corruption.** Corruption flashing/filling danger red. [Telegraph audit with 07]
14. **Gradient cliff.** C4 touching C0 with no trace ring or geographic explanation. [Route audit §10.2]
15. **Anchor person.** A humanoid heart that must be killed to cleanse. [Data validator §11.3.4]
16. **Absorb tutorial.** Hold-to-drain inputs taught in Chapter 1. [Input audit with 42/16]
17. **Stage-labelled people.** UI/bestiary/data exposing person stage. [Schema + UI audit]
18. **Ancient/corrupted blur.** Ruin using both grammars without a brief ruling. [32 brief check]

---

## 14. QC gates — all NOT RUN

Independent QC decides final status; makers never self-QC (58). Real Blazium-renderer captures, internal unless
Neonyne asks. Editor/desktop numbers are not device proof (08/29).

| Gate | Pass condition | Status |
|---|---|---|
| C1 Canon legality | Validators §11.3 pass on Chapter 1 content; plaza zero in all states; no person-stage data; chapter gates respected | NOT RUN |
| C2 Blind stage sort | Independent viewers sort C1–C4 captures (vegetation, enemy, place) by stage in greyscale, then colour; mis-sorts diagnosed by channel (§7.1) | NOT RUN |
| C3 Purple discipline | Reserved-colour sample passes Briarford (scarf only) and zone captures (purple only where briefed); night captures included; sanctuary white out-glows corruption | NOT RUN |
| C4 Route/teaching audit | Briarford→gate→road→pool route meets §10.3 order; first purple precedes first corruption enemy; traces cap respected | NOT RUN |
| C5 Hazard honesty | Pool edge = danger edge; fringe safe; grace/tick/dash answers as designed; readable with 6 enemies + 3 telegraphs at phone size (07/61 worst case) | NOT RUN |
| C6 Sanctuary boundary | Reach reads held without UI; no hostile habitat inside; boundary legible day/night | NOT RUN |
| C7 State-swap integrity | Sever/cleanse/R swaps deterministic, scar present, ground+planting change in step, re-entry identical, save/load preserves | NOT RUN |
| C8 Performance | Worst corruption screen within draw/tris budgets (BOUNDARIES), hazard areas idle-cheap, device profile on named floor device | NOT RUN |
| C9 Story-gate review | 59/13 confirm no entity attention, no cure/absorb implication, Maren + finale tests (§8.3) pass | NOT RUN |
| C10 Regional expression (later) | First non-West zone passes C2 sort with its own material family before kit multiplies | NOT RUN |

---

## 15. Open decisions and unknowns

Decisions for studio/Neonyne (proposals above stand until ruled otherwise); unknowns are canon gaps for writers
— designing around them is required, filling them silently is forbidden.

**Open decisions**

- OD-1 Adopt the §3.2 ladder and renumber 45/61 on next edit, or keep dual numbering with the §3.3 mapping
  permanently? (Scout sync either way; bare numbers banned meanwhile.)
- OD-2 Does Chapter 1 contain a place-severance/cleansing beat, or only sanctuary safety? (Writers; §10.1 allows
  either.)
- OD-3 Pool hazard feel: damage, slow, or both; grace length; dash answer. (07/48 numbers, playtest question
  attached.)
- OD-4 Purple budget numbers per screen/zone after first captures (§7.3): lock values or keep qualitative with
  capture review?
- OD-5 Hazard detection: Area3D vs ground-mask sampling per hazard class (§11.2), after Blazium controller proof
  (60).
- OD-6 C3 vegetation read confirmation with 45 (§3.3) and scar additions to 45 R-state / 32 before-after lists
  (§7.4).
- OD-7 Whether cleansed non-sanctuary places can ever be re-corrupted by later story (data allows; usage
  undecided).

**Unknowns (canon — do not invent)**

- `[Unknown]` Transmission/spread mechanism: what corruption needs to advance, and whether zones can spread
  without hosts.
- `[Unknown]` Severance: who can perform it, how, at what cost; whether Elyra's shards are involved before the
  finale.
- `[Unknown]` Anchors in truth: whether zones have hearts, and what a pool heart *is*.
- `[Unknown]` Elyra's nature vs corruption: immune, vulnerable, or other — finale-adjacent, never implied by
  systems.
- `[Unknown]` When/how Maren's arm is corrupted; what partial corruption feels like and how it progresses in a
  person.
- `[Unknown]` God corruption staging (Morvain/Thalor corrupted, Ashkar normal) and Seraphine's relation to
  corruption/sanctuaries.
- `[Unknown]` Sanctuary count, spacing, origin, and why reach holds.
- `[Unknown]` Entity learning limits via hosts; what C5 mimicry may show, chapter by chapter (59 governs).

---

## 16. Checklist (copy into tickets)

**Zone ticket**
- [ ] Stage/activity/expression/reversibility by name (§3); chapter gate
- [ ] Spread rationale in plain words; story beat if `SPREADING`
- [ ] Gradient authored C-core→C1 ring→C0; edge follows geography
- [ ] Purple placements counted against traces cap (§10.2); plaza zero
- [ ] Anchor (if any) readable by silhouette/placement; never a person
- [ ] Scar note if cleansable; R-state budgeted with the zone
- [ ] Sanctuary reach non-overlap checked; habitat respects boundary
- [ ] Captures: day/night, greyscale, worst-case fight if arena
- [ ] Validators §11.3 pass; independent QC gate named (§14)

**Creature/enemy ticket (with 61 checklist)**
- [ ] Stage by name; posture/silhouette carries it before purple
- [ ] One behaviour twist maximum, inside job contract
- [ ] No scarf-cloth, white-hair, halo, or shard shapes borrowed
- [ ] Death dissipate read; no corruption loot; no stat-stage

**Person ticket (with 13/59)**
- [ ] No gameplay stage field; condition is story flag only
- [ ] Maren test passed for any help/care mechanic (§8.3)
- [ ] Mark remains after severance; life rebuilt, not reset

**Chapter gate ticket**
- [ ] Stage ceiling and entity-attention cap for the chapter (§4.2)
- [ ] First-sighting/teaching order audited on the real route (§10.3)
- [ ] C1–C9 gates scheduled with independent QC; NOT RUN until run

---

## 17. Sources

Researched 2026-12-27. URLs copied verbatim from search results; wiki/guide sources document mechanics, not developer intent (§2 certainty note). Local owners cited by file/section in text: 07, 30, 32, 44, 45, 59, 61, BOUNDARIES.

- Hollow Knight — Infection: https://hollowknight.wiki/w/Infection
- Terraria — Corruption spread/containment/cleansing: https://howtovideogame.com/terraria-how-to-stop-corruption-spread/ and https://terraria.fandom.com/wiki/Clentaminator
- Tears of the Kingdom — Gloom: https://www.polygon.com/zelda-tears-of-the-kingdom-guide/23714761/gloom-resistance-how-to-resist/ and https://zelda.fandom.com/wiki/Gloom
- Breath of the Wild — Malice: https://www.zeldadungeon.net/wiki/index.php?title=Malice&oldid=377291
- Genshin Impact — the Withering: https://genshin-impact.fandom.com/wiki/The_Withering and https://game8.co/games/Genshin-Impact/archives/386240
- Godot Area3D (upstream; `[Verify]` in Blazium 0.9.149): https://docs.godotengine.org/en/4.3/classes/class_area3d.html

`[Unknown]` evidence gaps: no developer postmortem/GDC source for any reference corruption system was retrieved in this pass; intent claims are absent by design. Playbook 70 landed in the same batch; §9 is a contract for its owner file, not a summary of it.
