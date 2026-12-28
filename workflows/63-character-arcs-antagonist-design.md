# 63 — Character Arcs & Antagonist Design: Earning Change in Playable Scenes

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
> **Overlap-cluster boundary:** narrative → 13 words/system, 59 truth/reveal, 62–66 structure/arcs/scene/branching/state (roles/02+13).
> **Summary card:** Character arcs over chapters, antagonist dramaturgy, arc quotas/ledgers. 18 owns boss mechanics, 31 owns look.
> **NOT RUN owner:** roles/02 + roles/13. **Unblock:** arc ledgers adopted via canon path (59).

Researched 2026-12-27 (arc theory · antagonist/boss dramaturgy · reference games Hades / CrossCode / Hollow Knight / Genshin
Impact). Direction: Eclipsia is a **3D isometric, pixel-textured, dark-fantasy action RPG, mobile-only Android**, Blazium, agent
studio, Chapter 1 (Briarford/West) first, authored 12-chapter outline (not a hard limit) `[Canon]`. Canon
(`../story/gdd-canon.md`) is story truth, the master directive is process authority, Neonyne's latest
direction wins over both. **This Playbook invents no canon** — every scene, beat and quota below that is not already in canon is
a `[Proposal]` for the writers/continuity editor to adopt, revise or reject through the normal canon path (59 §13). Excluded,
never researched or re-proposed here: localization, accessibility, marketing, monetization.

**Labels:** `[Canon]` locked in gdd-canon/BOUNDARIES · `[Sourced]` supported by a cited source in §20 · `[Proposal]` Eclipsia
recommendation/threshold, not measured, not canon until recorded · `[Unknown]` deliberately open — do not fill silently.
Certainty: moderate for named craft models (Weiland/Truby via secondary summaries) and for Hades/Hollow Knight analyses; low for
SEO craft blogs and community-post evidence (Genshin) — used as failure-mode signals only, never authority, never copied
verbatim.

**Boundaries — who owns what.** This Playbook owns **arc design over chapters and antagonist dramaturgy**: want/need/wound/lie
per character, which playable scenes earn each turn, antagonist presence before any reveal, boss-as-character, arc ledgers and
scene quotas, grief-arc handling, epilogue closure. It does **not** re-own: dialogue/voice/quest text and
relationships-without-a-meter execution (**13**, esp. §3.7 authored stages — summarised in §5, never re-tabled), truth tiers /
reveal rationing / who-knows-what governance (**59** — 63 schedules *character* turns inside 59's rationing caps, it never moves
a cap), character look/silhouette/cast family (**31**), boss mechanics/phases/telegraphs/arena (**18** — 63 supplies the person,
18 supplies the fight), companion follower behaviour (**47** — 63 supplies what Nia's presence must *mean*, 47 how she moves),
cutscene staging (**55**), ambient NPC behaviour (**47**), content data/IDs (**56**). One-line test: **63 = who changes, in
which playable scene, paid for by which earlier scene; 13 = how they say it; 59 = what is true and when it may be known; 18 =
how the fight works; 31 = how they look.** If this file and an owner file disagree, the owner wins (BOUNDARIES rule 3) and the
copy here is a defect to report.

---

## 1. Verdict in one page

Eclipsia's cast endpoints are unusually well locked — who dies, who lives maimed, who secretly protects, who succeeds, what the
entity wants, how it ends `[Canon, §2]`. What review found missing is the *middle*: several arcs are **asserted, not earned**.
Selene is declared a warm older-sister ally, Seraphine a secret protector, Maren a man who relearns healing through plants — but
the ordinary shared scenes that would make a player *believe* those sentences are mostly unwritten, Seraphine has recognition
(Ch.9) with no post-recognition payoff, Maren's herbal relearning is unstaged, Elyra's rest is tracked far more weakly than her
food, and there is no setup/payoff ledger to catch any of it. An endpoint without staged middles reads as a wiki summary,
however good the endpoint is.

Six rules carry most of the weight:

1. **An arc is a sequence of choices under rising pressure, shown in playable scenes — not a trait list** `[Sourced, §20.1]`. If
   a turn cannot name the scene where the character *does* the new thing at a cost, it is not yet an arc beat; it is a note.
   Dialogue may name a change only after play has shown it once.
2. **Want / need / wound / lie, one sentence each, or the character is not ready to write** `[Sourced, Weiland model §3]`. The
   lie shapes the want; the need is the truth the want cannot supply; the wound explains the lie without excusing it. Flat-arc
   and negative-arc characters get the same sheet — the entity and Ashkar included (§9.6–9.7).
3. **Ordinary scenes are load-bearing, not filler.** Meals, errands, mending, waiting, being taught a small skill: these are
   where attachment is actually built, and therefore where death, betrayal and protection get their price `[Canon: Nia ordinary
   life before Ch.3 death is already a locked requirement]`. Quotas in §14 make "we'll add warmth later" impossible to say
   honestly.
4. **Antagonist presence without early reveals = pressure, traces and other people's behaviour, never confirmation** `[Proposal
   inside 59 caps]`. The entity is felt through corruption behaving *directedly*, gods through stances enacted on Elyra, church
   factions through what each third *does* to her — long before any of them is explained (§6). Presence is a ladder with a
   rationing ceiling per chapter; climbing faster than 59 allows is a leak.
5. **A boss is a character whose argument is the moveset** `[Sourced §20.2; mechanics owned by 18]`. Before the fight the player
   should be able to say what this person wants and why they cannot simply stop; after it, something in the world or a
   relationship must be visibly different. A boss remembered only for difficulty has failed as an antagonist.
6. **Every setup is a debt; every payoff needs a creditor** `[Sourced, Chekhov §20.5]`. The arc ledger (§14) records setup →
   payoff pairs with chapter, scene and owner. An unpaid setup at chapter lock, or a payoff with no setup, is a defect with the
   same status as a broken quest flag.

**Chapter 1 scope:** earn, in play, exactly four things — Elyra is a person being fed before she is a weapon being hunted; Nia
has a place at a table and in a village that will grieve her; Maren is kind, fallible and already withholding something;
something in the West is *wrong in a directed way* without anyone naming it. No Ch.1 scene states or implies Elyra's origin,
Seraphine's protection, or the entity's nature `[Canon/59]`. If Ch.1 ships with those four earned, Ch.3's death and Ch.9's
recognitions have something to spend.

---

## 2. Canon locks this system works inside

Summary only — `gdd-canon.md` wins; do not re-table beyond this. Chapter references are the 12-chapter working outline (canon
§22.6 / §23–24), revisable in count, not in locked beats.

- **Elyra** `[Canon]`: android girl, wakes nameless/amnesiac on the Western Awakening Battlefield; created by Aevon to protect
  the world from the outside entity — **learns this only in the Ch.12 finale, from Aevon**; hints allowed, confirmation never
  before. Purpose caps: "made to kill a god" Ch.5 → partial Ch.8 → free choice Ch.11 → creator/motive Ch.12 (59 owns rationing).
  Cold, reserved, instinctively protective → still quiet, more expressive, chooses her own purpose. Can eat/drink/rest and
  **learns to enjoy food and rest** as becoming a person. Ordinary want: Alba's soup and a table people return to; keeps the
  recipe from Ch.1, tries it with each region's ingredients. Name: Nia names her **Elyra**; original name **Aurelith** recovered
  later; she keeps Elyra, and re-chooses it herself at the Ch.9 grave prologue. Ending order: kill/free Aevon → absorb/destroy
  corruption → lose powers/crystals → quiet life helping people, keeps the name. No post-credits.
- **Nia** `[Canon]`: brave, stubborn Briarford girl; Sister Alba is her aunt/guardian, Maren her late mother's friend. Names
  Elyra, travels with her early. **Dies end of Ch.3 shielding Elyra** from a strong corrupted dragon-like monster, because
  Elyra's capped output cannot sustain Cinder Halo at that scale (it succeeded, brief and local, protecting Nia in Ch.2) and
  Severance cannot purge a fast lethal wound in a living body — the limit is the world's, not a failure of love. Crystals
  destabilise; **the entity first notices Elyra then**. Alba and Briarford grieve her too; grave at Briarford. Ordinary life
  (meals, jokes, naming, first food) before death is a locked requirement, not a nicety.
- **Maren Holt** `[Canon]`: a man, travelling healer. Only *suspects* Elyra's identity from forbidden texts; Ch.3 scouts
  *accuse* her (a claim she can doubt); Maren privately confirms his suspicion and **says nothing**. Leaves Ch.4 chasing
  records; traces Ch.6 unsent letter → Ch.7 missing page → sealed Corvin reliquary opened with his healing hand. Returns Ch.9
  partially corrupted: **corrupted arm/hand, healing magic lost, starts learning plant/herbal healing**; confesses (owns
  silence/choice/guilt; Corvin owns the trap). Lives; present in epilogue; cost permanent and visible — never cured, never
  "returns healthy".
- **Seraphine** `[Canon]`: Radiance goddess, **protects Elyra secretly, not openly**; clues the player can notice before Elyra
  (sanctuary light); recognised by Elyra alone in Ch.9; recognition never confirms creator/motive. Exact form, motive and reveal
  timing beyond that: `[Unknown]` — §9.5 proposes staging, not facts.
- **Selene / Corvin / church** `[Canon]`: church worships all eight gods as a pantheon, never monolithic, **split three ways
  over Elyra** — protect (Selene's circle), hunt (scouts incl. Captain Vey, following orders, later doubts), use (Corvin's
  loyalists, pursuing his secret divine-power/human-control agenda, which is personal, not doctrine). Selene: successor, warm
  older-sister ally, genuinely protective of Elyra *as a person*, treats her as an equal, teases her, never raises Nia's death
  unless Elyra does; bounded knowledge (prophecy belief; does not know creator/motive/trapped consciousness); dead-drop contact
  Ch.6; takes power Ch.9. Corvin: previous leader, artificially enhanced, fears/tries to control Elyra, boss Ch.9. **Conflict
  flagged `[Unknown]`:** the studio brief for this Playbook states "Corvin lives, defeated Ch.9"; canon §14.2 still says the
  previous leader is killed in a mid-game boss fight. §9.8 is written to the brief (defeated, lives) and lists the canon edit as
  an open decision (§19) — writers must not author either fate as settled until continuity records one.
- **Eight lesser gods** `[Canon]`: one order under Aevon, scattered as **individuals** after the sacrifice; Protector/Purist are
  later philosophy labels, never blocs, never predict a stance. Stances: Seraphine secretly protects; Sylune neutral-life (helps
  only if Elyra protects the living); Lirien sympathetic grief/memory ally; Bramok tests, respects endurance; Ashkar hunts her
  as abomination; Thalor opportunistic (aim her at the entity); Morvain cold containment; Vexara use-then-discard. Exactly three
  lesser gods die: corrupted Morvain Ch.7 (mercy, thaw), **Ashkar — the one normal god Elyra kills**, Ch.10, openly challenging
  her, refusing stand-down, killed defending people; cost = colder forges/hearths, fear — corrupted Thalor Ch.11. Corruption
  exploits a stance, never creates or excuses it. Skill unlocks resonate; that god notices; no god grants power.
- **Outside entity** `[Canon]`: **unnamed deliberately**, intelligent predator, wants to consume/overwrite the world; learns
  only via corruption/hosts; mimicry always *wrong*, never resurrection; first notices Elyra at Nia's death; hunts her because
  she can kill gods/free Aevon **and** because her personhood offends it. Beats: Arc I unnoticed → Arc II testing (presses
  allies/sanctuaries, counters spammed skills, sound-only mimicry) → Arc III hunting the person (Nia voice Ch.8 ending, shape
  Ch.10, Aevon-mimic Ch.12, each refused). Aevon: dead, consciousness trapped in the entity-controlled corpse; finale kill frees
  Aevon and removes the anchor. Death→sanctuary respawn is gameplay only; no character knows or references it.
- **Supporting cast** `[Canon]`: speaking production cast = core five + Alba, Vey, Runa, Pip, Branka, Kaizhar, Letha, Jun/Sol (+
  gods as shrine/voice beats, Aevon finale). Pip refuses to be kept as Nia-debt (no naming/shield/death parallel). Artificial
  beings are free people, not Elyra's siblings. One-scene local figures get no recurring arc (§8 scope tiers).

**Review findings this Playbook must fix as proposals** (brief): Selene/Seraphine/Maren arcs asserted not earned → §9.3–9.5
staged middles; few ordinary shared scenes → §5 + quotas §14; Seraphine no post-recognition payoff → §9.5; Maren herbal
relearning unstaged → §9.3; Elyra rest tracked weaker than food → §11; no setup/payoff ledger → §14. Each fix is `[Proposal]`
until recorded in canon/docs.

---

## 3. Arc theory, adapted to a playable 12-chapter game

### 3.1 The sheet vocabulary `[Sourced]`

The working model is K.M. Weiland's, via secondary summaries (§20.1): a **lie** (false belief, one sentence, stated as common
sense by the character), a **ghost/wound** (past event that taught it; explains, never excuses), a **want** (outer goal the lie
makes attractive; what they think will quiet the ache), a **need** (the truth as it applies to them; usually what the lie says
to avoid), a **truth** (thematic opposite of the lie; what the climax proves), and a **normal world** where the lie goes
unchallenged. Want and need must pull in different directions for at least part of the story, or there is no inner conflict,
only errands. Arc types: positive change (lie → truth), flat (holds truth under pressure, changes others), and negative
(disillusionment / fall / corruption — truth glimpsed and refused, or lie embraced harder). Truby's split of need into
psychological (hurts self) and moral (hurts others) is kept as a check: a need that costs nobody anything is probably a
preference.

Adaptations for Eclipsia `[Proposal]`:

- **The wound may be unwritten history.** Elyra's ghost is literally partitioned memory; the sheet records what the *writers*
  know (private canon, 59) separately from what Elyra/player may know by chapter. Never let sheet knowledge leak into early
  scenes.
- **The want must be pursuable in play.** "Find out who made me" is pursuable (travel, ask, unlock). "Be loved" is not; "keep a
  table people return to" is (cook, host, return, repair). If the player cannot spend verbs on the want, rewrite the want.
- **The need must be refusable in play at least once.** Elyra can refuse food, refuse rest, refuse the seat saved for her — and
  the game must let the refusal stand in the scene (13 §3.7 witnessed acts), or acceptance later means nothing.
- **One lie per major character, stated in their own idiom.** Two lies = two arcs = split scenes. Secondary characters may share
  a *theme* (grief, personhood, ordinary life `[Canon themes]`) but never the same lie sentence.

### 3.2 Arc beats mapped to chapters, not acts `[Proposal]`

Weiland's beat map (normal world → inciting challenge → lie's tactics half-work → midpoint glimpse of truth → lie fails
completely → choice → climax acts on truth → new normal) is compressed/expanded onto the 12-chapter spine. Per major character,
the sheet (§8) must place: **establish** (lie working, cost visible) · **first crack** (lie punished or truth glimpsed, small) ·
**escalation** (old tactics at higher price) · **midpoint glimpse** (truth seen, not yet chosen) · **darkest point / lie fails**
· **choice** (want vs need, in play, costly either way) · **proof** (new behaviour under old pressure) · **new normal**
(ordinary scene showing the change without comment). Not every character needs all eight on-screen; every *core* character needs
establish, midpoint, choice and proof on-screen, and the rest either on-screen or explicitly ledgered as off-screen with a trace
(letter, rumour, changed place — §6.3). Chapter endings already vary (boss / revelation / world change / protagonist change
`[Canon]`); arc beats should *ride* those endings, not compete with them: at most one character's choice beat per chapter
climax, others get cracks or proofs in the chapter body.

### 3.3 What "earned" means — the three tests `[Proposal]`

A turn is earned when it passes all three, checked by someone other than its writer (makers never self-QC):

1. **Setup test:** an earlier playable scene planted the capacity, relationship or object the turn spends (§14 ledger row
   exists).
2. **Cost test:** the character gives something up, risks something, or is seen failing first. Costless growth is assertion.
3. **Witness test:** another character (or the world state) behaves differently afterwards because of it. Change nobody notices
   did not happen in the fiction, only in the outline.

---

## 4. Earning arcs in playable scenes

### 4.1 Scene types that can carry a turn `[Proposal]`

Dialogue-only scenes can *name* a turn; they cannot be its only evidence. Ranked by earning power on a phone, in iso view, text
only:

| Scene type | Player verb | Earns | Example shape (proposal) |
|---|---|---|---|
| **Shared task** | carry, mend, gather, escort, cook | competence, trust-in-danger | Elyra holds the lamp / carries water while Nia works; success is ordinary |
| **Being cared for** | sit, eat, accept repair, sleep | trust-at-rest (13 §3.7) | Alba serves; player chooses sit / stand / leave; scene honours the choice |
| **Teaching / being taught** | repeat a small skill badly, then less badly | humility, lineage, debt | Maren shows a knot/poultice; later Elyra uses it on someone else |
| **Refusal + return** | decline, walk away, come back unprompted | choice, repair | Elyra refuses the seat Ch.1, takes it Ch.2 without being asked |
| **Witnessed cost** | watch / fail to prevent / pay | grief, guilt, resolve | Severance shown working on a pool, failing on a wound — limit learned in play |
| **Ritual repeated** | same act, changed meaning | time passing, attachment | soup cooked per region; grave visited; sanctuary light noticed |
| **Disagreement + repair** | argue via choices, then act | relationship depth without meter | Maren/Elyra clash over the hunt; repair is an act, not an apology line |
| **Absence made visible** | return to a changed place/seat/routine | loss, antagonist pressure | Nia's place at table empty; Maren's chair unused Ch.5–8 |

Rules: (a) every core arc beat (§3.2) uses one of these types, named on the sheet; (b) a beat whose only verb is "advance
dialogue" is demoted to a *naming* scene and needs a playable partner scene; (c) optional scenes may deepen a beat but never
gate it — a player who skips every optional talk must still have witnessed enough for Ch.3 grief, Ch.9 confession and Ch.11
choice to land (13 §3.7 priority order, restated once); (d) scenes are short — one idea, phone-legible, skippable with a
one-line summary that still records the witnessed act in the ledger (59 phone rules apply to lore; the same budget discipline
applies here `[Proposal]`).

### 4.2 Choice without branching endings `[Canon + Proposal]`

Fixed authored story, no branching endings `[Canon]`. Arc choice is therefore **how**, not **whether**: sit or stand, eat now or
carry it for later, tell Maren the dream or not, visit the grave before the church or after. The plot converges; the *witnessed
acts* differ, and later scenes cite the specific act (13: callbacks cite specific rituals/phrases; mandatory rituals supply
callback material for skippers). This is state-recorded consequence (13 T0/T1), not a tree. Never offer a choice the fiction
then ignores — an ignored choice is worse than no choice, because it teaches the player that Elyra's inner life is decorative.

### 4.3 Failure as arc material `[Proposal]`

Elyra's capped output, Severance's limit, Maren's lost magic, Selene's political ground lost by silence: canon is full of
*structural* failures that are not anyone's fault and *chosen* failures that are. Keep them distinct on the sheet. Structural
failure earns acceptance arcs (grief, limits); chosen failure earns guilt/repair arcs. Blurring them — making Nia's death
Elyra's "failure of love", or Maren's silence mere bad luck — breaks both arcs and is a QC defect (CHR7).

---

## 5. Ordinary scenes, shared scenes, rituals

The review's central finding is a shortage of ordinary shared life. This section is the supply system; 13 owns the words and the
no-meter stages (`Stranger → Tolerated → Trusted in danger → Trusted at rest → Known`), 47 owns follower/ambient behaviour. 63
owns **which ordinary scenes must exist, for whom, by when, and what they are saving up for.**

### 5.1 Definitions `[Proposal]`

- **Ordinary scene:** no boss, no reveal, no quest-critical information; people doing the work of staying alive together. Stakes
  are social (embarrassment, gratitude, being seen tired).
- **Shared scene:** Elyra and one other named character, both with a verb (not Elyra watching a monologue). A scene where the
  other character could be replaced by a signpost is not shared.
- **Ritual:** an ordinary act repeated ≥3 times across the game with changed meaning (refused → accepted → offered to another →
  grief callback). Rituals are the cheapest attachment technology available to a text-only mobile game: same staging, new
  weight.

### 5.2 Ritual inventory (proposals inside canon threads)

| Ritual | Canon thread | Proposed beats (refuse→accept→give→grieve/close) |
|---|---|---|
| Alba's soup / table | first meal Ch.1, recipe kept, regional tries, epilogue echo `[Canon]` | served→sits→cooks badly (South)→cooks for others→epilogue table |
| Rest at sanctuary / being seen tired | learns rest `[Canon]`; §11 | stands watch→sits→sleeps while another keeps watch→offers watch to Maren |
| Name use | Nia names Elyra; "El" unique to Nia `[Canon]` | Elyra answers late→answers→re-chooses name Ch.9→introduces herself in epilogue |
| Grave visit | Briarford grave `[Canon]` | carried there→returns Ch.9→tends it→leaves something ordinary, not a weapon |
| Sanctuary light | Seraphine clues `[Canon]` | unnoticed→player notices→Elyra notices Ch.9→Elyra leaves light for another (§9.5) |
| Maren's hands | healing hand → corrupted hand `[Canon]` | heals→withholds→opens reliquary (trace)→herbal hands, slower, teaching (§9.3) |
| Selene's teasing / tea | older-sister bond, jokes taken literally `[Canon]` | dead-drop formality→tease misread→tease understood→Elyra teases back, badly, once |

Each ritual gets a ledger row (§14) with first/middle/last instance; a ritual with only first+last is a callback without a
middle and reads as manipulation.

### 5.3 Ordinary-scene quotas

Quotas live in §14.2 with the ledger; the principle here: **attachment is budgeted like combat content.** A chapter that
introduces a character who will die, betray, confess or be recognised within three chapters must spend ordinary scenes on them
*now*, while nothing is at stake, or pay compound interest later in exposition.

---

## 6. Antagonist presence without early reveals

59 owns what may be known by when. This section owns how an antagonist **presses on play** inside those caps. The failure modes
are symmetric: absent antagonist (stakes asserted in codex text) and leaked antagonist (early confirmation that spends the
finale).

### 6.1 The presence ladder `[Proposal]`

Climb one rung per arc phase, never skip, never climb past 59's cap:

1. **Trace** — the world is marked: corrupted ground, a road nobody uses, a register with a page removed. No agent implied.
2. **Direction** — traces point somewhere / behave *as if* aimed: corruption spreads toward sanctuaries, hunt orders arrive
   faster than rumour should travel. An agent is implied, unnamed.
3. **Cost to others** — named people pay: a village moves, a scout doubts, Maren's letter stops. The antagonist now has victims
   the player knows.
4. **Address** — it responds to Elyra specifically: counters a spammed skill, sound-only mimicry, a god's stance enacted on her.
   Still no nature/creator confirmation.
5. **Confrontation** — boss-as-character (§7): wants stated in behaviour, refusal possible, consequence visible.
6. **Recognition** — Elyra (not only the player) understands who/what she has been dealing with. Rationed by 59; for the entity
   and Aevon this is finale territory `[Canon]`.

Each antagonist force gets a ladder row per chapter on its sheet (§9.6–9.8). A chapter where a force drops a rung without a
story reason (defeat, withdrawal, deception) reads as the writers forgetting it — ledger it or stage the withdrawal.

### 6.2 Three antagonist kinds, three dramaturgies `[Proposal]`

- **The entity (predator, not person-yet):** presence = corruption behaving with *attention*. It learns only via
  corruption/hosts `[Canon]`, so every escalation must be traceable to something it could have observed — the ledger records
  *what it learned, from what host/trace, when*. Mimicry is always wrong in a specific, learnable way (voice without breath,
  shape without weight) so refusal is a skill the player practises (Ch.8 voice → Ch.10 shape → Ch.12 Aevon-mimic `[Canon]`), not
  a cutscene opinion. Never give it a name, a face that settles, or a motive speech before canon allows; its "want" is shown as
  appetite + offence at personhood.
- **Gods (persons with stances):** presence = a stance enacted before it is explained. Sylune helps only if the living are
  protected; Bramok tests; Morvain contains; Ashkar hunts. The player should be able to describe a god's stance from behaviour
  one chapter before any text labels it. Corrupted gods: stance first, corruption as the stance gone wrong over time `[Canon]` —
  Morvain's preservation and Thalor's opportunism are shown *uncorrupted* before they are fought corrupted, or the kill is pest
  control, not tragedy.
- **Church factions (institution split three ways `[Canon]`):** presence = three different *treatments* of Elyra,
  distinguishable in play without a faction lecture: protect = warnings, dead-drops, doors left open; hunt = scouts, orders,
  Vey's doubt growing in behaviour; use = reliquaries, records, offers that price her. Every church scene must be assignable to
  exactly one third, or explicitly staged as a clash between thirds; "the church" acting as one body is a canon defect.

### 6.3 Off-screen antagonists and absent allies `[Proposal]`

Absence is staged, not skipped: letters that stop, a chair unused, a shrine light that does or does not answer, hunt orders
hardening after Morvain `[Canon]`. Each absent core character gets ≥1 trace per chapter of absence (quota §14.2), and traces
must *change* (unsent letter → missing page → reliquary) — a repeated identical trace is wallpaper. This is also how Maren
(Ch.5–8) and Seraphine (Ch.1–8) stay present without scenes the rationing forbids.

### 6.4 What presence must never do

Confirm Elyra's creator/motive early; name or face the entity; resurrect or truly return Nia (mimicry only, always wrong); make
corruption an element, a power-up with no cost, or curable in full; let a god grant Elyra power; reference respawn/death-return;
turn Protector/Purist into blocs; make the church monolithic. `[Canon]` — restated as the never-list every antagonist scene is
checked against (CHR4).

---

## 7. Boss-as-character

18 owns phases (66/33), telegraphs (≥0.45 s), arena, exam ledger. 63 owns the person the exam is about. A boss brief is
incomplete until both halves exist; neither half may contradict the other (a merciful god with an executioner's moveset needs a
reason).

### 7.1 The character half of the boss brief `[Proposal]`

For every named boss, before mechanics lock:

- **Want in this room:** what they are trying to achieve *here*, beyond "stop Elyra" — contain, test, recruit, purge, buy time,
  be witnessed. Secondary motive that complicates the first `[Sourced §20.2]`.
- **Why they cannot simply stop:** the lie/stance/duty that makes standing down impossible for them (Ashkar refuses stand-down
  `[Canon]`; Morvain's preservation; Corvin's control agenda).
- **What the player already knows:** ≥2 prior ladder rungs (§6.1) or traces; a boss introduced in their arena is a stranger with
  a health bar.
- **Argument of the moveset:** each phase (18) should be readable as the character escalating their argument — containment
  tightening, judgement widening, control slipping — not only "+speed/+damage". 63 writes the argument sentence per phase; 18
  decides how it plays.
- **Refusal / mercy / recognition beat:** where canon allows, a moment Elyra tries the non-lethal verb first (move the fight,
  offer stand-down, name the person inside the corruption) and it fails for a stated reason. This is what makes the kill a
  choice the character made, not a door the game locked.
- **Aftermath delta:** one visible world/relationship change within the same chapter (thaw, colder forges, hardened hunt orders,
  Selene takes power `[Canon]` examples) plus one delayed delta ledgered for later. No delta = the boss was a toll booth.

### 7.2 Worked shapes (canon bosses, proposal staging)

- **Ch.1 corrupted battlefield remnant** `[Canon boss; form Unknown]`: not a person — the anti-boss. Its job is direction
  without an agent (ladder rung 2): corruption behaving as if the battlefield still has orders. Do not give it a voice, a name
  or a grievance; save personhood for later bosses so the contrast teaches.
- **Morvain Ch.7 / Thalor Ch.11 (corrupted gods):** stance shown clean first (§6.2), fight as stance-gone-wrong, kill as mercy /
  refusal respectively, aftermath delta immediate `[Canon]`.
- **Corvin Ch.9:** the control argument — a man who prices persons as instruments, fighting a person who is learning she is not
  one. Enhancements revealed progressively `[Canon §14.2]`; fate (defeated-and-lives per brief vs killed per canon §14.2) is
  `[Unknown]`, §19 — staging must work for the recorded decision, not assume it.
- **Ashkar Ch.10 (normal god):** the hardest dramaturgy in the game: he is *right* that she can kill gods, wrong about what she
  is. Open challenge, stand-down refused, people endangered by the fight itself `[Canon]`. Elyra's refusal/mercy beat and the
  colder-forges aftermath are mandatory, or the game endorses god-killing as progress.
- **Aevon-corpse / entity Ch.12:** mimic refused in gameplay → real Aevon speaks → player-verb kill/free → absorb → lose powers
  `[Canon]`. The boss argument is personhood itself: the entity offers her the weapon's ending; she performs the person's.

---

## 8. Per-character arc sheet — template and scope tiers

### 8.1 Scope tiers `[Proposal]`

- **Tier A (full sheet + quotas):** Elyra, Nia, Maren, Selene, Seraphine, entity, Corvin. Arc beats per §3.2, ledger rows, QC.
- **Tier B (half sheet):** each lesser god, Alba, Vey, Runa, Pip, Branka, Kaizhar, Letha, Jun/Sol. Want/need/lie + establish,
  midpoint/crack, proof; ordinary-scene quota smaller (§14.2).
- **Tier C (no arc):** one-scene local figures `[Canon demoted cast]`. One want, one scene, no repeat-bark arc, no ledger debt.
  Promoting a Tier C figure to recurring requires a sheet first.

### 8.2 Template (copy per character; keep to one page + beat table)

```text
CHARACTER / tier / chapters present / absent-with-traces
Canon locks (cite sections; nothing here may contradict them):
Lie (one sentence, in their idiom):
Ghost/wound (writers know / character knows / player may know by ch.):
Want (pursuable in play) / Need (truth; psychological + moral cost):
Truth the climax proves through them:
Arc type: positive / flat / negative (which) / predator (entity only)
Ordinary want (small, repeatable, losable):
Ritual(s) owned (first / middle / last instance):
Relationship stage path (13 §3.7) per chapter, with witnessed acts:
Knowledge boundary (59): knows / suspects / must never confirm early:
Antagonist ladder rung per chapter (if antagonist force):
Beats: establish · first crack · escalation · midpoint glimpse ·
  lie fails · choice · proof · new normal
  (each: chapter, scene type §4.1, setup ledger ID, cost, witness)
Setup/payoff debts owned (IDs, §14):
Never-list for this character:
Epilogue state (one ordinary image, §13):
Open / Unknown (do not fill silently):
```

Sheet rules: lie and want in the character's own words, not theme words; every beat names a scene type; absence chapters name a
trace; the epilogue image is ordinary (a table, a garden, hands at work), never a throne, a statue or a summary speech.

---

## 9. Filled arc sheets — proposals inside canon

Canon facts are labelled; everything else is `[Proposal]` staging for writers/continuity to adopt or replace. Beat chapters
follow the working outline; if chapters renumber, beats move with their locks.

### 9.1 Elyra — protagonist, Tier A

- **Lie `[Proposal]`:** "If I am useful and undemanding, I may stay." (Weapon's version of belonging; stated never, behaved
  always.)
- **Ghost:** partitioned creation/purpose `[Canon, private]`; on the surface, waking among the dead with no name and no one
  expecting her. Player learns surface first; truth Ch.12 only `[Canon]`.
- **Want:** who made me / what am I for — pursuable via travel, sanctuaries, records, gods. **Ordinary want `[Canon]`:** Alba's
  soup and a table people return to. The two wants must compete for scene time; if the identity want eats every scene, the
  ordinary want is a poster, not an arc.
- **Need:** to be a person by choice, including being fed, resting, grieving and staying — psychological cost: accepting care
  she cannot repay in usefulness; moral cost: refusing the weapon's ending when it would be cleaner (Ch.11–12 `[Canon]`).
- **Beats `[Proposal staging]`:** establish Ch.1 (stands at Alba's table; eats standing / refuses seat; keeps recipe — first
  crack: she *keeps* something useless). Escalation Ch.2 (trusted in danger before trusted at rest: Cinder succeeds for Nia
  `[Canon]`; still cannot sleep while watched). Lie fails Ch.3 (usefulness does not save Nia; Severance limit witnessed in
  play). Midpoint glimpse Ch.5–6 ("made to kill a god" `[Canon cap]` vs soup attempted, failed kindly, eaten anyway by others).
  Darkest Ch.8 (Aurelith fragment; Nia-voice mimicry refused — she chooses the living person's grief over the weapon's
  numbness). Choice Ch.9 (re-chooses name Elyra at grave `[Canon]`) and Ch.11 (free choice earned by home/table want `[Canon]`).
  Proof Ch.10/Ch.12 (tries to move the Ashkar fight; performs kill/free as a person, then absorbs and loses powers `[Canon]`).
  New normal: epilogue meal she helps make, seated, tired, fed (§13).
- **Rest thread:** §11 — tracked with the same ledger rigour as food.
- **Never:** early creator confirmation; quippy voice (13); respawn awareness; powers returning after epilogue `[Canon]`.

### 9.2 Nia — companion, Tier A (Ch.1–3, presence thereafter)

- **Lie `[Proposal]`:** "If I am brave enough, nobody has to leave me behind." **Ghost:** mother dead, Alba guardian, Maren the
  mother's friend `[Canon]` — a child already practised at loss, which is why she names a stranger instead of fearing her.
- **Want:** to be taken seriously / to go where the story is going. **Need:** to be a child whose place is kept whether or not
  she is useful — shown by Alba's table, her errands, her room/place in Briarford `[Canon requirement]`, so her death removes a
  *place*, not only a companion slot (47 owns follower behaviour; 63 owns the place).
- **Beats:** establish Ch.1 (herb run, naming, table place, jokes — ordinary life first `[Canon]`); crack/escalation Ch.2
  (ordinary shared life; protected successfully by Cinder — she learns Elyra can keep her safe, which Ch.3 must then break
  honestly, not by Elyra's failure of love); choice/death end Ch.3 shielding Elyra `[Canon]` — staged as her lie's final form
  *and* her need met: she is not left behind; she chooses. Writers must hold both readings; a purely noble or purely reckless
  staging flattens her.
- **After death:** presence via grave, Alba's grief, name ritual, recipe, mimicry refusals (voice Ch.8, shape Ch.10 `[Canon]`) —
  each callback cites a specific mandatory ritual (§5.2), never a generic "remember Nia" line. Pip is never her replacement
  `[Canon]`. **Never:** resurrection/true return; death used only to power Elyra up; grief skipped because optional scenes were
  skipped.

### 9.3 Maren Holt — mentor/healer, Tier A (fix: asserted → earned)

- **Lie `[Proposal]`:** "If I find the true record, I can protect people without ever having to speak." Knowledge as substitute
  for courage. **Ghost:** family kept forbidden texts for generations; Nia's mother his friend `[Canon]` — he has buried people
  his knowledge did not save.
- **Want:** proof that protects Elyra / a way to heal corruption `[Canon]`. **Need:** to speak while uncertain and to heal
  slowly, with hands, without magic — psychological cost: confession; moral cost: staying present after failing, instead of
  leaving to research.
- **Earning the middle `[Proposal]`:** Ch.1–2 ordinary competence (heals small things, teaches Elyra a knot/poultice, is teased
  by Nia, eats at Alba's table as family, not as exposition); Ch.3 silence staged as a *visible* withheld act (he starts to
  speak to Elyra after Vey's accusation, chooses the record instead — player witnesses the choice, Elyra does not yet understand
  it); Ch.4 leaving framed as love and evasion at once; Ch.5–8 traces that change (§6.3) including one trace where his herbal
  knowledge — pre-corruption, ordinary — helps someone off-screen, planting the epilogue skill before it is a necessity; Ch.9
  return, confession owning silence/choice/guilt `[Canon]`, and **herbal relearning staged, not summarised**: first attempt
  fails (wrong preparation, corrupted hand unsteady), he is taught by someone he once would have taught (Alba/Runa/Letha per
  region `[Proposal]`), he treats a minor injury slowly and adequately Ch.10–11, and only then is he shown teaching Elyra or
  another. Epilogue: hands at work, cost visible `[Canon]`.
- **Never:** returns healthy/cured; lies about knowing (he suspects, then privately confirms suspicion only `[Canon]`);
  confession absolves him in one scene — repair is witnessed acts after it.

### 9.4 Selene — sister-ally, Tier A (fix: asserted → earned)

- **Lie `[Proposal]`:** "If I never lay destiny on her, I have not used her." (Her vow `[Canon §23.2]` as both virtue and
  evasion: withholding interpretation protects Elyra and also protects Selene from being refused.) **Ghost:** close friendship
  with Corvin, opposed his methods, secretly sabotaged experiments `[Canon]` — she has already chosen persons over institution
  once, at cost, unwitnessed.
- **Want:** Elyra alive, free and unweaponised; church held together without Corvin's agenda. **Need:** to be *known* by Elyra
  as a person who withheld things, and to accept being judged for it — warmth that never risks refusal is management, not
  sisterhood.
- **Earning the middle `[Proposal]`:** before any meeting, protect-third behaviour reaches Elyra anonymously (warning that
  costs Selene ground, door left open, hunt order delayed — player can attribute, Elyra cannot); Ch.6 dead-drop `[Canon]` staged
  as formality with one human leak (tease misread literally `[Canon]` trait, food/tea ritual §5.2 begun at a distance); one
  ordinary shared scene before Ch.9 power change — not a briefing: she feeds Elyra, mends something, is tired and seen tired —
  so "older sister" is witnessed before it is useful; Ch.9 takes power `[Canon]` and immediately spends it protecting Elyra at
  political cost, then answers for her silence when Elyra names it `[Canon §23.2]` — repair by act, not apology. Post-Ch.9: she
  never raises Nia unless Elyra does `[Canon]`, and the one time Elyra does, Selene's job is witness, not comfort-speech.
  Epilogue: present as person, not only as office `[Proposal]`.
- **Never:** knows creator/motive; destiny speech; warmth asserted by narration/other characters instead of staged; romance
  framing.

### 9.5 Seraphine — secret protector, Tier A (fix: post-recognition payoff)

- **Canon:** Radiance, secretly protects, clues player notices before Elyra, recognised by Elyra alone Ch.9, never confirms
  creator/motive; form/motive/timing beyond that `[Unknown]`. The sheet therefore proposes *staging functions*, not motives:
  whatever continuity records as her motive must be playable through these beats or the beats change.
- **Lie `[Proposal, writers-only until recorded]`:** "Protection that is never seen cannot become another chain." (A god who
  watched Aevon's order break may fear owning Elyra by helping her openly — proposal only; do not author as fact.) **Want:**
  Elyra survives to choose. **Need:** to be recognised and *refusable* — protection Elyra cannot decline is another form of the
  weapon's life.
- **Earning it `[Proposal]`:** Ch.1–4 traces only (sanctuary light behaving kindly, Dawnbrand resonance ambiguity `[Canon
  traces]`), each with a mundane alternative explanation so the player *suspects* without confirmation; Ch.5 sanctuary-light
  clue `[Canon]`; Ch.6–8 protection acquires cost visible to player (light dimmer elsewhere, a shrine gone dark, Alba's prayers
  answered differently) so it is sacrifice, not ambient benevolence; Ch.9 recognition by Elyra alone `[Canon]` staged as Elyra
  naming the pattern and *thanking or refusing* — player verb, both honoured; **post-recognition payoff Ch.10–12 (the missing
  piece):** Elyra can now ask, and Seraphine can now decline or set a price; one scene where protection is withheld because
  Elyra chooses the risk (Ashkar stand-down attempt, or entering Center) and Seraphine respects the choice — proving protection
  was of a person, not an asset; epilogue trace: Elyra leaves light/a meal for another, ritual transferred (§5.2). If continuity
  records a different motive, keep the refuse/price/respect structure — it is what makes recognition a relationship instead of a
  reveal.
- **Never:** open protection before Ch.9; creator/motive confirmation; power-granting; solving a boss/plot problem for her (soft
  god magic complicates and exacts prices, 59).

### 9.6 Outside entity — antagonist, Tier A (predator sheet)

- **Lie/truth:** flat-negative; it does not arc, it *learns*. Sheet fields translate: want = consume/overwrite, and Elyra
  specifically (god-killer + personhood offence `[Canon]`); wound = none — do not give it a sympathetic ghost; need =
  anchor/hosts, finite attention, learns only via corruption `[Canon]` — these limits are the player's hope and must stay hard.
- **Learning ledger `[Proposal]`:** every escalation records observed source (host, trace, spammed skill, sanctuary cleansed) →
  new behaviour (counter, mimicry attempt, pressure on allies). An escalation with no observed source is omniscience and breaks
  the predator contract. Mimicry wrongness is consistent and learnable (§6.2); each refusal (Ch.8/10/12 `[Canon]`) is a player
  verb practised earlier at smaller scale.
- **Presence by arc `[Canon beats]`:** I unnoticed (traces/direction only; Ch.3 killer not sent by it) → II testing (address
  rung) → III hunting the person (confrontation rung; recognition rationed to finale). **Never:** name, settled face, motive
  speech, resurrection, early confirmation (§6.4).

### 9.7 The eight gods — Tier B group sheet (individual stances)

One half-sheet each (§8.1); group rules here. Each god: stance enacted before labelled (§6.2); unlock resonance = they notice
Elyra `[Canon]`, staged as a behaviour change, not a power gift; ordinary trace in their region (shrine practice, people's
habits) so the god exists in mortal life, not only in boss arenas. Deaths: Morvain (mercy/thaw), Ashkar (normal god, fear/colder
forges), Thalor (corrupted, refused use) `[Canon]` — each with §7.1 boss brief and aftermath delta. Survivors (Seraphine §9.5,
Sylune, Lirien, Bramok, Vexara) each need a post-Ch.11 stance beat `[Proposal]`: the world after god-deaths must show remaining
gods *reacting as individuals* — gratitude, fear, opportunism, withdrawal — never a united pantheon verdict. Vexara's
use-then-discard refused Ch.11 `[Canon]` is her proof beat; corrupting Vexara would blur Void ≠ corruption `[Canon]` and is
forbidden staging.

### 9.8 Corvin and the church thirds — Tier A/B

- **Corvin lie `[Proposal]`:** "Persons are safest when someone strong decides what they are for." Ghost: gods' mistakes
  destroyed the world `[Canon belief]`; enhancement as self-proof. Want: divine power under human control, Elyra controlled/used
  `[Canon]`. Need (refused — negative arc): to trust a person he cannot price. Presence: use-third traces (reliquary, records,
  offers) long before Ch.9 boss; Selene friendship/sabotage `[Canon]` shown in one ordinary trace (kept object, unfinished
  game/meal ritual) so his defeat costs Selene something visible. Fate `[Unknown]` §19.
- **Church thirds** each get a treatment signature (§6.2) and one named face in play (Selene / Vey / Corvin-loyalist)
  `[Proposal]`; Vey's doubt arc (orders → doubt `[Canon]`) is Tier B: establish competence and decency Ch.3, crack via an order
  that harms ordinary people, proof via a small disobedience that costs him — never a sudden defection speech.

### 9.9 Alba — Tier B, the ordinary-life anchor

Warm village priestess of Seraphine, not church-political, gives first meal `[Canon]`; Nia's aunt/guardian. Arc function:
flat-arc truth-holder (ordinary life is worth defending) whose grief after Ch.3 proves the table was real. Beats: feed Elyra →
keep Nia's place → grieve without turning Elyra into a replacement daughter → teach the recipe properly / be cooked for in
epilogue echo `[Proposal]`. Never: exposition priestess; Seraphine's mouthpiece (she must not confirm protection she does not
know about).

---

## 10. Arc beats per chapter — the weave

One character's choice beat per chapter climax (§3.2); everyone else gets crack, proof, trace or ordinary scene. `[Proposal]`
weave inside canon chapter locks — the table is a scheduling tool, not new canon.

| Ch | Canon spine (summary) | Arc choice / climax owner | Ordinary + trace obligations |
|---|---|---|---|
| 1 | Wake, Nia names Elyra, Alba first meal, Dawnbrand, remnant boss | Elyra first crack (keeps recipe) | Nia table place; Maren competence; entity trace only |
| 2 | Cinder succeeds protecting Nia; ordinary shared life | Nia trusted-in-danger; Elyra not yet at rest | ≥2 ordinary shared scenes; Maren teaches small skill |
| 3 | Vey accusation; Severance limit; Nia dies; entity notices | Nia choice/death; Maren silence witnessed | Alba grief begins; grave; no comic release after |
| 4 | South; Pip refuses Nia-debt; Maren leaves; soup fails kindly | Elyra grief carried, not cured | Pip ordinary scene (not replacement); Maren leaving = love+evasion |
| 5 | Ashkar hunt-sign; Aegis; "made to kill a god"; Seraphine clue | Elyra midpoint glimpse | Seraphine cost trace begins; Maren absence trace 1 |
| 6 | Stoneheart; Stormstep/Thalor trial; Selene dead-drop; unsent letter | Selene formality + human leak | Thalor stance clean; Maren herbal trace off-screen |
| 7 | Kill corrupted Morvain; thaw; hunt hardens; missing page | Morvain mercy; world reacts | Gods react individually; Selene spends ground anonymously |
| 8 | Tidebound; Eclipse climax; Aurelith fragment; Nia-voice refused | Elyra darkest point + refusal | Rest ritual under pressure; Seraphine protection priced |
| 9 | Grave, name re-chosen; Maren returns/confesses; Corvin boss; Selene power; Seraphine recognised | Elyra choice (name); Maren confession; Selene answers for silence | Ordinary shared scene Selene/Elyra before power change |
| 10 | Kaizhar terms; kill Ashkar defending people; Nia-shape refused | Elyra mercy attempted, cost stands | Maren herbal attempt fails then adequate; forges colder |
| 11 | Kill corrupted Thalor; Vexara refused; free choice | Elyra free choice (table want earned) | Survivors' stance beats; soup cooked for others |
| 12 | Aevon-mimic refused; creator revealed by Aevon; kill/free→absorb→lose powers; epilogue meal | Elyra personhood proof; Seraphine respects refusal | Epilogue closure per §13; no post-credits |

Weave rules `[Proposal]`: a chapter with a boss *and* a revelation owes the player an ordinary scene after, not before only
(return of life, 13 §3.9); grief chapters (4, 9 prologue) cap antagonist ladder climbs so mourning is not interrupted by
escalation; if a beat moves chapter, its setup ledger rows move first and are re-checked (§14).

---

## 11. Elyra's food and rest — tracked as one arc, two threads

Canon: she learns to enjoy food **and** rest `[Canon]`; review finding: rest is tracked weaker than food. Fix: one ledger, two
threads, equal rigour `[Proposal]`.

- **Food thread `[Canon spine]`:** served (Alba) → keeps recipe → tries regional ingredients (South failure, East forge-bread,
  North broth, Center ration garden) → cooks for others → epilogue meal. Each instance records: who fed whom, seated/standing,
  chosen or endured, what was refused. Refusals are data, not failures.
- **Rest thread `[Proposal spine, same shape]`:** stands watch while others sleep (Ch.1) → sits, does not sleep (Ch.2) → sleeps
  badly after Ch.3, wakes reaching for crystals → accepts a watch kept by another (South/East) → chooses rest before a fight she
  could prepare for instead (North/Ch.8) → offers watch to Maren/Selene (Ch.9–10) → epilogue: sleeps / rests in company, fragile
  body, real need for food/rest after absorption `[Canon §24.11]`.
- **Parity rule:** every chapter with a food instance owes a rest instance or a ledgered reason (siege, grief insomnia staged as
  such). Sanctuary rest as a *system* (heal/save/fast travel, canon §16) does not count as the arc thread unless a scene stages
  being seen tired / trusting a watch — system use is not witnessed change.
- **Player verbs:** sit/stand, eat/carry, sleep/keep watch, accept/ refuse — honoured in-scene, cited later (§4.2). Never punish
  refusal with stats; the cost is relational and narrative only. No hunger/fatigue meter: this is personhood, not survival sim
  `[Proposal; meters rejected §15]`.

---

## 12. Death and grief arc handling

Nia's death is the load-bearing loss; Morvain/Ashkar/Thalor deaths and Aevon's freeing are its echoes. `[Sourced]` grief in
games lands through participatory attachment — the player did things *with* the character, so loss is partly the player's — and
through memorial interaction rather than exposition (§20.4). Rules `[Proposal]` inside canon:

1. **Attachment before loss, in mandatory scenes.** Ordinary shared scenes Ch.1–2 (§14 quotas) are not optional garnish; a
   skipper must still grieve. Optional scenes deepen, never gate (13).
2. **The death is a choice with a limit, not a punishment.** Nia chooses; Severance/Cinder limits are world-rules shown in play
   beforehand `[Canon]`; Elyra's guilt is real and *misplaced*, and the arc is learning that distinction (Maren stops her hand
   `[Canon]` — stage it, do not summarise it).
3. **Grief has a body and a place.** Carrying, grave at Briarford, Alba's grief, empty table place, recipe kept `[Canon + §5]`.
   Memorial verbs (visit, tend, leave something ordinary) repeat with changed meaning; grief is not a debuff with a timer.
4. **Grief is not linear and not cured.** Ch.4 carries it south; Pip refuses replacement `[Canon]`; Runa teaches grief is not
   weakness `[Canon cast]`; Ch.8 voice-mimicry and Ch.10 shape-mimicry test it; Ch.9 name re-choice integrates it. Acceptance =
   preserving memory while living `[Canon §13.2]`, never "moving on" as deletion.
5. **Other people's grief counts.** Alba, Maren, Briarford grieve Nia; elves/forges react to god-deaths; Selene grieves Corvin
   whatever his fate. A death only Elyra mourns shrinks the world.
6. **Tone discipline:** no quip/comic release immediately after death, confession or mimicry refusal (13 §3.9); next ordinary
   moment carries return of life. No respawn reference ever `[Canon]` — narrative death is irreversible precisely where
   mechanical death is not, and the game must never blur that.
7. **God-deaths are grief too.** Morvain mercy, Ashkar cost, Thalor refusal each get an aftermath delta and a witness who mourns
   or fears (§7.1) — otherwise Elyra's arc teaches that killing persons is progress, contradicting her need.

---

## 13. Epilogue arc closure

Canon epilogue: quiet life helping people, memorial garden, shared table, meal echoing Alba's first meal, Maren present with
permanent cost, powers never return, no travelling-alone ending, no post-credits `[Canon]`. Closure rules `[Proposal]`:

- **Every Tier A/B sheet ends in one ordinary image** (§8.2), staged or traced in the epilogue sequence: Elyra seated and fed at
  a table she helped set; Maren's hands teaching herbal work; Selene present as person; Seraphine's light left for another
  traveller; Alba's recipe cooked by Elyra for Alba; Nia's place kept without being a shrine that stops life; gods remaining as
  individuals, capitals remaining, shared life healing `[Canon]`.
- **Closure is proof under old pressure, miniaturised:** Elyra is offered usefulness (a task only a weapon could do) and chooses
  the ordinary helping verb instead; she is tired and rests; she introduces herself by the name she kept. One scene, three
  proofs.
- **Debts closed or explicitly left open:** ledger (§14) shows every setup paid, transferred to epilogue ritual, or recorded as
  deliberately open (entity pushed back, not destroyed `[Canon]` — the one honest open debt; do not close it with a sequel
  hook).
- **No summary speeches.** If a character must explain how they changed, the change was not staged; fix the middle, not the
  epilogue. Final image is the meal, not a monument.

---

## 14. Arc ledgers and scene quotas

### 14.1 Setup/payoff ledger `[Proposal; Sourced principle §20.5]`

One ledger for arc debts (distinct from 59's lore registry and 13's quest flags; cross-reference IDs, never duplicate rows).
Fields:

```text
ID (ARC-<char>-<nn>) · character(s) · type (setup/payoff/ritual/
  trace/ladder) · chapter+scene planted · planted as (present-tense
  function, camouflage) · payoff chapter+scene · payoff verb ·
  cost · witness · status (open/paid/transferred/open-by-design) ·
  owner writer · QC checker (never the writer)
```

Rules: (a) every payoff names its setup; every setup names its payoff chapter or is cut at chapter lock — an unfired gun and an
orphan payoff are both defects; (b) plant with present-tense function (soup is lunch before it is symbolism) and touch three
times where the gap exceeds two chapters (introduce → reuse casually → fire); (c) entity learning rows (§9.6) and antagonist
ladder rows (§6.1) live in the same ledger so escalation is auditable; (d) ledger is checked at every chapter lock and milestone
contradiction pass (with 59 §13), by continuity/QC, not by the scene writer.

### 14.2 Scene quotas `[Proposal thresholds — validate in playtest]`

Minimums per chapter unless a ledgered exception is approved:

| Quota | Minimum | Why |
|---|---|---|
| Ordinary shared scenes (Elyra + named character, both verbs) | ≥2 / chapter; ≥3 in Ch.1–2 | attachment supply (§5) |
| Ordinary scene after boss/revelation climax | ≥1 | return of life (§10) |
| Food instance + rest instance (Elyra) | ≥1 each / chapter (§11 parity) | personhood arc tracked |
| Trace per absent Tier A character | ≥1 / chapter, changing | absence staged (§6.3) |
| Antagonist ladder move (one force) | ≤1 rung / chapter; ≥1 trace | presence without leak (§6.1) |
| Tier B character ordinary scene | ≥1 / chapter present | stance shown, not labelled |
| Ritual instance (any §5.2 ritual) | ≥1 / chapter | middles, not just callbacks |
| Choice beats at chapter climax | exactly ≤1 owner | weave (§10) |

Quotas are floors for *staged* scenes, not line counts; a quota met by dialogue-only scenes fails §4.1. If production cannot
meet a quota, cut scope elsewhere or record the debt — never silently redefine "ordinary scene" to fit what was built.

### 14.3 Chapter lock checklist (arc portion)

- [ ] Every Tier A/B beat scheduled this chapter staged as playable
scene type (§4.1), with cost + witness (§3.3).
- [ ] Ledger: setups planted, payoffs fired, orphans/unfired = 0 or
recorded exceptions with owner + date.
- [ ] Quotas §14.2 met or exception ledgered.
- [ ] Antagonist ladder moves ≤ cap; never-list §6.4 checked.
- [ ] Food/rest parity §11; ritual middle present.
- [ ] Knowledge boundaries (59) re-checked against every new scene.

---

## 15. Reference verdicts — take / adapt / reject

Benchmarked ≥3 reference games per studio rule; own-wording synthesis, URLs in §20. Certainty limits stated; community evidence
is a failure-mode signal, not proof.

- **Hades (Supergiant) — TAKE the mechanism, REJECT the volume.** Relationships advance through short, reactive,
  eligibility-gated conversations on return to a hub; repetition is the narrative engine; absence in the hub is felt `[Sourced
  §20.3]`. Adapt: sanctuary/table returns as Elyra's hub rhythm, finite specific talks consumed once, witnessed acts over gift
  grind (already 13 §3.7). Reject: 22k-line volume, voice-acted delivery assumptions, nectar-style gift economy — Eclipsia is
  text-only, mobile, authored 12 chapters; copy eligibility+priority logic at a fraction of the volume, never the volume itself.
  Boss-as-relationship (repeated Megaera/Hades encounters changing meaning) adapts to god stance encounters before boss fights
  (§6.2).
- **CrossCode (Radical Fish) — TAKE ordinary companionship.** Attachment built through party small-talk, races, work complaints,
  guild life between dungeons; a largely non-speaking protagonist characterised by how others talk *with* her and by expressive
  reaction `[Sourced §20.3]`. Adapt: Nia/Maren/Alba ordinary scenes with both verbs (§5), Elyra's literalism as reaction comedy
  (13), town/guild-equivalent routines that change after world events. Reject: MMO-frame meta layers and volume of optional
  banter as a substitute for mandatory attachment scenes before Ch.3.
- **Hollow Knight (Team Cherry) — TAKE boss-as-character economy, REJECT obscurity as delivery.** Hornet: two boss
  confrontations that test, then trust, then aid — character conveyed through encounter design and sparse appearances, mourning
  shown in place `[Sourced §20.3]`. Adapt: god encounters as stance tests before boss fights; sparse Seraphine traces;
  settlements visibly changing as progress readout. Reject: Souls-style lore obscurity for main arc beats — Eclipsia's authored
  story must be comprehensible without a wiki (59 rule, restated); ambiguity for meaning, never for what happened to whom.
- **Genshin Impact character quests — REJECT the structure, TAKE the warning.** Community criticism repeatedly targets optional
  character quests that sit outside the main story, change no relationship or world state, and reduce to errands/slice-of-life
  dates `[Sourced, low certainty §20.3]`. Adapt as anti-pattern: no Tier A/B arc beat may live only in optional content;
  ordinary scenes must change a stage, a ritual meaning or a world state (§5), or they are filler however charming. Also reject
  companion-as-exposition-mascot (Paimon failure mode): Nia never restates scenes or explains Elyra to herself (13).
- **Arc theory (Weiland/Truby via summaries) — TAKE vocabulary, ADAPT beats to chapters** (§3). Reject rigid act percentages for
  a 12-chapter game and any sheet filled with theme words instead of playable wants.
- **Villain/boss design writing — TAKE** motivation + secondary motive + closed-loop encounter (lead-up, behaviour, exit,
  aftermath) and "boss remembered only for difficulty = failed antagonist" `[Sourced §20.2]`. Reject evil-for-evil's-sake and
  sympathy-by-backstory-dump: Ashkar/Corvin earn complexity through enacted stance and refusal beats, not a sad monologue.

---

## 16. Agent workflow

1. **Sheet before scenes.** No Tier A/B dialogue is final without an arc sheet (§8.2) and voice card (13/canon); sheet owner ≠
   scene writer ≠ QC checker.
2. **Weave before chapter writing.** Chapter outline assigns choice owner, quotas, ladder moves and ledger rows (§10/§14) before
   dialogue drafting; dialogue written first will always spend the budget on exposition.
3. **Ordinary scenes scheduled like bosses:** named owner, staging needs (55/47), ledger IDs, acceptance test (§3.3). "Warmth
   pass later" is not a plan.
4. **Antagonist scenes checked against never-list (§6.4) + 59 caps** by continuity before staging; a leak found after staging is
   a rewrite, not a line edit.
5. **Ledger updated in the same change** as any scene added, cut or moved; chapter lock runs §14.3. Studio sync rule applies:
   index/ ROUTER/finder/BOUNDARIES/STATUS updates are the Scout's same-change job when this Playbook lands — not done until
   synced.
6. **Playtest questions (27 owns method):** can the player say what Nia's place was, what Maren withheld, why Selene is trusted,
   what Seraphine did, what Ashkar believed, and when Elyra last rested — without opening a codex? Wrong answers locate the
   missing scene.

---

## 17. QC gates — PASS / FAIL / NOT RUN / BLOCKED

All gates **NOT RUN** at writing (no chapter content has been through this system). Independent QC only; makers never self-QC. A
gate passes on staged/played evidence, never on outline intent.

| Gate | Test | Status |
|---|---|---|
| CHR1 Sheet completeness | Every Tier A/B character has §8.2 sheet; lie/want one sentence, playable; knowledge boundary vs 59 | NOT RUN |
| CHR2 Earned turns | Each core beat passes setup/cost/witness (§3.3) in staged scenes | NOT RUN |
| CHR3 Ordinary supply | Quotas §14.2 met Ch.1–2 before Nia death content locks | NOT RUN |
| CHR4 Antagonist rationing | Ladder ≤ caps; never-list §6.4; no early creator/entity/Seraphine confirmation | NOT RUN |
| CHR5 Boss-as-character | §7.1 brief complete per named boss; aftermath delta staged same chapter | NOT RUN |
| CHR6 Ledger integrity | Orphan payoffs = 0; unfired setups = 0 or recorded exceptions; entity learning sourced | NOT RUN |
| CHR7 Grief handling | §12 rules; skipper still grieves; no replacement, no cure, no respawn reference | NOT RUN |
| CHR8 Food/rest parity | §11 threads both ledgered per chapter; rest not system-only | NOT RUN |
| CHR9 Asserted-arc fixes | Selene/Seraphine/Maren middles staged (§9.3–9.5) incl. post-recognition payoff + herbal relearning | NOT RUN |
| CHR10 Epilogue closure | §13 ordinary images staged; debts closed/open-by-design; no summary speech | NOT RUN |

---

## 18. Anti-patterns (detection test each)

- **Asserted warmth:** narration/other characters say she is loved/ trusted/sisterly. *Test:* name the ordinary shared scene.
  None = defect.
- **Death as power-up:** companion dies, protagonist unlocks, grief skipped. *Test:* grave/place/ritual callbacks ledgered?
  (§12)
- **Replacement child:** new companion fills dead one's slot/rituals. *Test:* Pip rule — refusal staged, rituals not
  transferred. `[Canon]`
- **Secret protector as plot armour:** unseen help solves problems. *Test:* cost visible, refusable, never solves boss/plot
  (§9.5).
- **Confession absolution:** one speech repairs years of silence. *Test:* witnessed repair acts after confession (§9.3–9.4).
- **Boss stranger:** introduced in arena, remembered for difficulty. *Test:* §7.1 brief + ≥2 prior rungs + aftermath delta.
- **Monolithic church / bloc gods:** institution or pantheon acts as one. *Test:* assign scene to one third / one god's stance
  (§6.2).
- **Mimicry resurrection:** wrongness softens until return feels real. *Test:* consistent learnable wrongness; refusal is a
  verb.
- **Optional-only arc:** key beat in skippable quest/talk. *Test:* skipper path still passes CHR2/CHR7. (Genshin warning §15)
- **Meter in disguise:** repeatable gifts/talks farm a threshold. *Test:* 13 §3.7 — authored stages, finite talks, witnessed
  acts.
- **Rest as system only:** sanctuary menu counts as personhood. *Test:* §11 parity ledger, being-seen-tired scenes exist.
- **Ledger rot:** setups planted in cut scenes, payoffs orphaned by renumbering. *Test:* CHR6 at every chapter lock, same-change
  sync.
- **Epilogue speech:** change explained instead of shown. *Test:* §13 ordinary image per character, final image is the meal.

---

## 19. Open decisions

For Neonyne / continuity / writers through the canon path; none filled silently here.

1. **Corvin fate conflict `[Unknown]`:** brief says lives, defeated Ch.9; canon §14.2 says killed mid-game. Record one; §9.8
   staging adapts either way, epilogue image depends on it.
2. **Seraphine form/motive/timing `[Unknown, Canon]`:** §9.5 proposes staging functions only. Motive must be recorded before
   Ch.5 clue content locks, or clues cannot be checked for fairness.
3. **Adopt/revise quotas §14.2** as production floors, with playtest (27) validation of scene length/count on phone.
4. **Elyra lie sentence §9.1** and each Tier A lie: writers confirm or replace — but one sentence each, in idiom, before Ch.1
   lock.
5. **Selene ordinary shared scene placement** (before Ch.9, §9.4) and its staging cost (new location vs existing church lands).
6. **Maren herbal teacher** (Alba/Runa/Letha, §9.3) — choice changes regional weave and who witnesses his repair.
7. **Rest-thread staging budget:** which rest instances need new animation/staging (55/47/05) vs reuse of sanctuary/table
   staging.
8. **Ledger home:** file/tool and ID registry ownership (56 data vs continuity doc) — one ledger, cross-referenced, not
   duplicated.

---

## 20. Sources (researched 2026-12-27, own-wording synthesis)

URLs copied verbatim from search results. Secondary summaries are labelled as such; SEO/community sources are failure-mode
signals.

### 20.1 Arc theory
- Character arc patterns (Weiland model summary): https://rockmountain.media/lab/patterns/writing/character-arc
- Character arcs guide (lie/ghost/want/need, arc types): https://pathofprose.com/guides/character-arcs/
- Character craft survey (want/need, lie/wound, Truby split): https://www.zachsimms.com/writing/fiction/character/
- Arc beat map (midpoint, lie fails, climax choice): https://bookclb.com/character-arc/

### 20.2 Antagonist / boss dramaturgy
- Villain design (motivation, boss as closed loop): https://gdad.wiki/wiki/game-design/narrative-worldbuilding/villain-design
- Memorable villains (motive/contradiction/weight; tabletop, adapted):
  https://tabletopcuration.com/rpg-tabletop/building-memorable-villains-beyond-evil-for-evils-sake
- Boss fights from the villain's POV (Nefarious, Game Developer):
  https://www.gamedeveloper.com/design/designing-boss-fights-from-the-bad-guy-s-pov-in-i-nefarious-i-

### 20.3 Reference games
- Hades relationship progression case study: https://datafield.dev/video-game-design/part-05/chapter-21/case-study-02.html
- Hades narrative systems (dialogue volume, gating clocks):
  https://teemo.dev/game-design/hades/systems/narrative-theme-and-worldbuilding/
- Hades family story / repetition analysis (Polygon): https://Www.Polygon.com/analysis/454550/hades-best-video-game-story
- CrossCode pillars / companionship analysis:
  https://gamingbolt.com/crosscode-deciphering-the-pillars-of-an-action-rpg-classic/amp
- CrossCode review (party small-talk, guild life): https://www.dualshockers.com/crosscode-review/
- Hollow Knight Hornet boss case study: https://datafield.dev/video-game-design/part-06/chapter-26/case-study-02.html
- Genshin character-quest criticism (community post, low certainty):
  https://www.facebook.com/itqan.madani/posts/pfbid0i5FLZoZL6nySCBvm5wgG2bzDTwBUdwxdWrDpyFbqS3ezjkED9NSGGtrWsAxQVZc1l

### 20.4 Death and grief in games
- Grief design-space analysis (DiGRA 2025): https://dl.digra.org/index.php/dl/article/download/2475/2468/2504
- Death in video games (narrative vs mechanical death, scholarship): https://en.wikipedia.org/wiki/Death_in_video_games
- Emotional investment / participatory grief (secondary): https://www.socratopia.app/library/game-design-en/chapter-7

### 20.5 Setup and payoff
- Chekhov's gun, primary-source check: https://deckle.studio/wiki/workflow/organization/chekhovs-gun/
- Setup/payoff ledger method (structured state, paid_by):
  https://github.com/hoodini/ai-agents-skills/blob/HEAD/skills/director/references/22-plot-mechanics-setups-payoffs.md
- Two-column setup/payoff audit, three touches: https://authr.app/en/blog/trope-chekhovs-gun/
