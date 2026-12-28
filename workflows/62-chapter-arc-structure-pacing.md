# 62 — Chapter & Arc Structure: Pacing, Hooks, Load Balance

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
> **Summary card:** Chapter/arc structure, hooks, per-chapter load balance, recap/re-entry shape. 13 owns words, 59 owns reveal truth.
> **NOT RUN owner:** roles/02 + roles/13. **Unblock:** adopted chapter beat sheets recorded in canon/docs.

Researched 2026-12-27 (episodic/chapter design · act structure and interest-curve theory · reference
games Hades / CrossCode / Alabaster Dawn / Hollow Knight / Genshin Impact · mobile session and
re-entry design), synthesised by one writer. Direction: Eclipsia is a **3D isometric,
pixel-textured, dark-fantasy action RPG, mobile-only Android** (Neonyne locks 2026-12-27), Blazium
0.9.149, agent studio, Chapter 1 (Briarford/West) first. Canon
(`../story/gdd-canon.md`) is story/design truth, the master directive is process
authority, Neonyne's latest direction wins over both. **This Playbook invents no canon and enacts no
story change** — it is the macro-structure system (chapter/arc shape over time) plus labelled
proposals for known load problems. Writers may revise canon within the dark-fantasy vision by
recording it in canon/docs + digest; nothing here is revised until they do. Excluded, never
researched here: localization, accessibility, marketing, monetization.

**Labels:** `[Canon]` locked in gdd-canon/BOUNDARIES · `[Sourced]` supported by a cited source in
§23 · `[Proposal]` Eclipsia recommendation/threshold, not measured · `[Unknown]` deliberately open —
do not fill silently. Certainty: moderate for author/developer-stated methods (Telltale postmortem,
Sanderson lectures, Schell's interest curve as reported), low–moderate for review-based pacing
claims (CrossCode, Alabaster Dawn Early Access, Genshin community reports) and for mobile session
medians, which describe mostly casual titles and are used here only as an interruption constraint,
never as a chapter-length target (§12).

**Boundaries — who owns what.** This Playbook owns **macro story structure over time**: the
12-chapter / 3-arc shape, act turns, chapter open/close beat sheets, hooks and cliffhangers,
per-chapter load budgets (scenes / words / bosses / reveals / new systems as *counts*), escalation
ladders, midpoint and finale/epilogue structure, chapter/session length targets, and recap/re-entry
shape. It does **not** re-own: dialogue, quest writing and word-budget execution (**13** — 62 sets
how much load a chapter may carry, 13 words it), what is true and when it may be known, truth tiers
and reveal rationing (**59** — 62 schedules the slot a reveal lands in, 59 decides its content and
cap), scene staging/camera/skip mechanics (**55**), world/regions/routes/gating and sanctuary
spacing (**21**), roadmap/milestones/gates/cut order (**10**), boss mechanics (**18**), tutorial
method (**33**), map/journal UX (**46**), save implementation (**20**). Where those files own a
table, this file summarises in ≤5 lines and links; it never keeps a second copy. One-line test: **62
= when, how much, and in what order over 12 chapters; 59 = what is true; 13 = how it is said; 55 =
how the scene is staged; 21 = where the player walks; 10 = when the studio builds it.** Coordinator
to add the BOUNDARIES/ROUTER/finder row — not done here.
---

## 1. Verdict in one page

Eclipsia's story content is unusually complete for its stage: a 12-chapter / 3-arc outline
(Awakening Ch.1–4, Revelation Ch.5–8, Truth Ch.9–12), every chapter with a boss or trial, every
named fate settled, reveal caps and an ending order all recorded `[Canon §12, §22.6, §23–§25, §28]`.
What it does not yet have is a *load discipline*: nobody owns how much a chapter may carry, what its
ending must pull toward, or how long it may run on a phone. The known review findings are all
load-shape failures, not content failures: Ch.1 ends warm and closed with nothing pulling to Ch.2;
Ch.9 stacks five major beats; Ch.2 and Ch.5 are thin beside their neighbours; the first god death
lands at Ch.7, so god-killing — the game's central promise — is back-loaded; Ch.11's Thalor risks
reading as a repeat of Ch.10's Ashkar. This Playbook is the system that makes those visible on one
page and fixable without rewriting canon by accident.

Five rules carry most of the weight:

1. **Satisfying close, then tantalise** `[Sourced, Telltale postmortem]`: a chapter ends by
  *completing* its own promise, then adds one small forward pull — a question, a decision's cost
  arriving, a door now open. Not a mid-action cut, not a closed warm scene with no pull. Ch.1
  currently does the second; §16 gives fix options that keep the meal.
2. **Promise → progress → payoff, per arc and per chapter** `[Sourced, Sanderson]`: every chapter
  makes one dominant promise early, shows countable progress toward it, and pays it off in the
  currency promised. A chapter that only progresses somebody else's promise (thin Ch.2/Ch.5 risk) or
  pays off five promises at once (Ch.9) fails this audit before any dialogue is written.
3. **Load is budgeted like art or frame time** `[Proposal]`: each chapter carries a counted load —
  major beats, reveals, new systems/forms, bosses/trials, new speaking cast, new places — against
  caps (§7–§8). Overload is moved, split across a chapter boundary, or demoted to a trace; it is
  never solved by writing faster or cutting rests.
4. **The interest curve is fractal** `[Sourced, Schell]`: hook, rising sawtooth peaks with real
  rests, climax, short resolution — at encounter, session, chapter, arc and game scale
  simultaneously. Quiet chapters and quiet scenes are structure, not filler; two peaks of the same
  *kind* in a row read as one long peak (the Thalor-after-Ashkar risk).
5. **Chapters are built for interruption and return** `[Proposal from mobile/re-entry sources]`: a
  chapter is 4–7 sittings of 15–25 minutes, each sitting ending at a beat boundary, and a player
  returning after days is re-oriented in under two minutes by recap + journal, not by replaying
  tutorial. Length is a pacing decision, not a content brag (§12–§13).

**Chapter 1 scope:** Ch.1 is the promise chapter. It must prove combat, sanctuary, naming, ordinary
life and corruption in one sitting-sized arc, and end with a pull into Ch.2 that costs no new canon
(§16). Everything else in this file is pattern and budget for chapters whose dialogue is not yet
authorised — structure only, no new scenes or lines.
---

## 2. Canon locks this structure works inside

Summary only — `gdd-canon.md` wins; do not re-table beyond this. Section refs are canon sections.

- **Shape** `[Canon §12, §22.6, §23–§25]`: 12 chapters, arcs I Awakening (1–4) / II Revelation (5–8)
  / III Truth (9–12); count is a working outline, not a hard limit. Route West 1–3 → South 4–5 →
  East 6 → North 7 → Inland Sea 8 → West grave + church lands 9 → East return 10 → Center 11–12,
  inside an open world with an ordered main-quest chain and diegetic soft gating (§30; routes/gating
  owned by 21).
- **Reveal spine** `[Canon]`: Aevon created Elyra to protect the world from the outside entity;
  Elyra learns this **only in the Ch.12 finale, from Aevon** — hints allowed, no earlier
  confirmation. Purpose caps: "made to kill a god" Ch.5 → partial Ch.8 → free choice Ch.11 → creator
  Ch.12 (content/caps owned by 59; 62 only schedules the slots).
- **Fixed beats** `[Canon]`: Dawnbrand/Dual Blades Ch.1 via sanctuary resonance; Cinder Halo/Sword
  Ch.2 as first protection choice for Nia, and it *succeeds*; Nia dies end of Ch.3 shielding Elyra
  from Ashwing; entity first notices Elyra then; Umbral Lance/Scythe Ch.4; Eclipse Requiem Ch.8;
  Maren returns partially corrupted Ch.9; Corvin is defeated Ch.9 and **lives**; exactly three
  lesser gods die (Morvain Ch.7, Ashkar Ch.10 — the one normal god — Thalor Ch.11); Ch.8 has **no
  boss by design** (Echo trial).
- **Ending order** `[Canon §15, §24.11–12]`: refuse the Aevon-mimic → real Aevon reveals
  creator/motive → player verb kill/free Aevon → absorb/destroy corruption → lose powers/crystals →
  quiet helping life, keeps the name Elyra, meal/garden epilogue echoing Alba's first meal. No
  post-credits scene, powers never return.
- **Elyra's want** `[Canon §24.9, §28.2]`: Alba's soup and a table people return to, kept from Ch.1,
  tried per region, earned at Ch.11's free choice and the epilogue. False belief: *if she becomes
  strong/useful enough, she earns her place and no one dies for her.* Chapter structure is audited
  against both (§4, §15).
- **Authorisation** `[Canon]`: Ch.1 dialogue authorised; later chapters are outline only. This
  Playbook proposes structure for them; it drafts nothing.

**Known load findings this file must answer** `[Proposal inputs, from review]`: weak Ch.1 ending
hook (wake → naming → Dawnbrand → Remnant → first meal, nothing pulls to Ch.2); overloaded Ch.9
(grave choice + Maren confession + Corvin boss + Selene power + Seraphine recognition); thin
Ch.2/Ch.5; god-kill escalation back-loaded (first death Ch.7); Thalor Ch.11 repeat risk after Ashkar
Ch.10. Note canon §28.7 already redistributed some load without moving events (Ch.9 ends on Corvin
confined + Selene's cost, consequences play in Ch.10's opening; Vexara's offer moved before Thalor
in Ch.11) — §15–§17 build on that, they do not undo it.
---

## 3. First principles

- **But/therefore, never "and then"** `[Sourced, act-structure surveys]`: each chapter exists
  because the previous chapter's ending caused it. Test: summarise the 12 chapters as one chain
  joined only by *but* and *therefore*. Any chapter joined by *and then* is either thin (nothing in
  it causes the next) or a travel chapter wearing a title.
- **Promise, progress, payoff** `[Sourced, Sanderson]`: openings promise (tone, story, character,
  structure); middles show signposted progress in the promise's own currency; payoffs answer the
  exact promise made, bigger than expected but inevitable in hindsight. Applies per thread, per
  chapter, per arc, per game. Readers/players quit where progress signposts stop — which on a phone
  means they simply never reopen the app.
- **Interest curve, fractal** `[Sourced, Schell]`: hook early, peaks and valleys rising overall,
  rest before the climax, climax highest, short resolution, leave them wanting more. Intensity has
  *kinds* (action, grief, wonder, dread, warmth); vary the kind, not only the height. A flat middle
  and a declining end are the two classic failures — Eclipsia's risks are a flat Ch.2/Ch.5 and a
  Ch.9 so peaked that Ch.10–11 cannot top it except by volume.
- **Episode = small complete story + forward pull** `[Sourced, Telltale; serial-writing surveys]`:
  each instalment needs its own want, obstacle and change, and an ending that lands — then one
  tantalising extra. The cliffhanger is a *debt instrument*: every open question is borrowed
  attention that must be repaid on schedule (§6). Piling up mystery boxes without opening any is the
  known failure mode; the healthy version opens one box to reveal a bigger, better-defined one.
- **Open loops hold memory; closed loops release it** `[Sourced, Zeigarnik effect as reported in
  serial-hook survey]`: an interrupted task is remembered, a completed one is filed away. That is
  why a fully closed chapter ending (meal eaten, recipe kept, day done) releases the player, and why
  the fix is one deliberately open loop after the close — not removing the close.
- **Structure is enforced by wiring, bent by the player** `[Sourced, game-structure surveys]`: in an
  open world the player may wander for an hour between beats, die five times at a boss, or return
  after a month. Chapter shape must survive all three: beats wait at their places, rests are
  reachable, recap restores context (§13). Urgency that the world ignores ("hurry!" while the player
  farms) is a pacing lie; schedule urgency only where the chapter can honour it.
---

## 4. Acts inside arcs: the 12-chapter shape

Three acts and three arcs are not the same partition, and forcing them to coincide is how middles
sag `[Proposal]`. Canon arcs are thematic (Awakening / Revelation / Truth); act turns are mechanical
(commitment, midpoint reversal, all-is-lost, final commitment). Map both, keep both honest:

| Beat | Classic position | Eclipsia candidate `[Canon beats, Proposal mapping]` |
|---|---|---|
| Catalyst | ~10% | Ch.1 wake + Dawnbrand resonance: the world notices her back |
| Break into Act 2 | ~25% | End Ch.3: Nia dies, entity notices Elyra — no return to being nobody |
| Midpoint reversal | ~50% | Ch.6–7: records hunt + first god death (Morvain) — hunter becomes hunted by gods/church |
| All is lost | ~75% | Ch.9: Maren corrupted, church confrontation — every protector is compromised or silent |
| Break into Act 3 | ~85% | Ch.11: free choice enacted (serve, then open) before knowing the truth |
| Climax + final image | 100% | Ch.12 kill/free → absorb → lose powers → shared table |

Reading the map exposes the real shape problem: Eclipsia's Act 1 is long and strong (Ch.1–3), its
midpoint is late and quiet until Ch.7, and its Act 3 (Ch.10–12) carries two god deaths plus the
finale in three chapters. That is the structural form of "god-kill escalation back-loaded" — not a
missing boss, a missing *escalation ladder* before Ch.7 (§9).

**Arc jobs** `[Proposal, inside Canon arc themes]`:

- **Arc I (1–4) Awakening — promise and price.** Promise: a named person, a table, a weapon that is
  her body. Progress currency: belonging (name given → place at table → protected someone → lost
  her). Arc payoff: Ch.3's death proves the false belief wrong at maximum cost; Ch.4 is the arc's
  falling action (grief carried south, Scythe earned by *not* killing) — do not let Ch.4 read as Arc
  II's throat-clearing.
- **Arc II (5–8) Revelation — investigation.** Promise: answers exist and can be hunted. Progress
  currency: knowledge with caps (made to kill a god → records → archive gap → Aurelith fragment +
  Eclipse). Arc payoff: Ch.8's power climax paired with a *refusal* (Nia-voice mimicry) — she gains
  the ultimate and declines the past. Risk: investigation arcs sag when each chapter only adds a
  clue; each Arc II chapter must also change her *status* (hunted, noticed, feared), not only her
  information.
- **Arc III (9–12) Truth — consequence and choice.** Promise: every silent knower pays on-page.
  Progress currency: cost made visible (Maren's arm, colder forges, Selene's spent authority, finite
  Seraphine). Arc payoff: choice before truth (Ch.11), truth after choice (Ch.12), power
  surrendered, place kept. Risk: consequence stacked faster than the player can feel it (Ch.9) —
  spread payment across chapter boundaries, never across one scene.

**Turn discipline** `[Proposal]`: every arc ends on a turn that redefines the next arc's question
(Ch.4: *can she keep going?* → Ch.5: *what was she made for?*; Ch.8: *what is she?* → Ch.9: *who
will stand with her?*). If an arc ending only raises stakes without changing the question, it is an
escalation, not a turn, and the next arc will feel like more of the same at higher volume.
---

## 5. Chapter anatomy: open and close beat sheets

A chapter is authored from its two ends inward `[Proposal]`: write the close first (what changed,
what pulls forward), then the open (what promise, what re-orientation), then the middle only has to
connect them. 13 owns the one-page beat sheet gate before dialogue; 62 owns what the sheet must
contain structurally. Summary of 13's gate, not a copy: beat sheet approved by continuity before
dialogue tokens, turn written first `[13 §8]`.

**Chapter-open beat sheet** (first ~10 minutes) `[Proposal]`:

1. **Re-orientation beat** — place, person, want, in play, not in a recap card: Elyra doing the
  chapter's ordinary thing (cooking, mending, walking a road) where the chapter will later hurt.
  Returning players get context; continuous players get a rest after the last climax.
2. **Promise beat** — the chapter's dominant question stated as a playable goal (reach, protect,
  learn, refuse), with its progress currency visible: a road, a person, a sealed place, a name in a
  register.
3. **Complication seed** — the obstacle's first sign, cheap and deniable (wrong birdsong, a missing
  page, a cold forge). Seeds are traces, not scenes; they cost no load.
4. **First verb** — the player does the chapter's signature action early at low stakes (shield,
  sever, serve, hold), so the climax can demand it at high stakes. New systems are taught here or
  not at all (§8).

**Chapter-close beat sheet** (last ~10 minutes) `[Proposal]`:

1. **Climax verb** — the boss/trial/choice enacts the chapter's argument in play (protect a person,
  cut anchors not throats, hold ground, refuse). If the climax could be swapped with another
  chapter's boss without changing its meaning, the chapter has no argument yet.
2. **World-change beat** — one visible, permanent change the player can revisit: thaw, colder
  forges, a statue laid down as grave marker, a register page missing. Regions never stay static
  after god deaths/cleansing `[Canon]`; the close is where that is *shown*, once, clearly.
3. **Emotional landing** — the table beat, grave beat, or road beat where cost is felt at human
  scale. Short. Never two landings competing in one close (Ch.9 risk).
4. **Forward pull** — exactly one open loop (§6), sized to the gap: chapter pull < arc pull < finale
  pull. Then stop. Anything after the pull dilutes it.

**Middle discipline** `[Proposal]`: middle scenes exist to make the climax verb necessary and the
landing earned. Each middle beat must either raise the cost of the climax, remove an easier option,
or deepen the person the landing is about. A middle beat doing none of these is side content wearing
main-quest clothes — demote it to a side quest (2 per region `[Canon §24.10]`) or a trace.
---

## 6. Hooks and cliffhangers: taxonomy, rotation, debt

**Hook types** `[Sourced taxonomy, Proposal mapping]` — rotate shapes; the same shape twice in a row
teaches the player to discount it:

| Type | Shape | Eclipsia-safe example form (no new canon) |
|---|---|---|
| Interruption | something arrives before resolution | a bell, a rider, a light staying lit after she leaves |
| Revelation | information reframes what came before | a register page missing exactly where her name belongs |
| Decision | she chooses; cost is visibly coming | she keeps the recipe / takes the road south |
| Reversal | safe place/person is not safe | sanctuary light answers *before* she arrives |
| Countdown | a deadline is set in-world | pass closes, thaw comes, hunt orders harden |
| Refusal echo | she declines the wrong thing; it will ask again | mimicry refused — wrongness escalates next time |

**Rules** `[Proposal]`:

1. **One pull per chapter close.** Two pulls halve each other; the player remembers neither. Arc
  closes may carry one pull plus one *echo* (a motif returning changed), never two questions.
2. **The pull must be caused by the chapter**, not stapled on. A mysterious stranger unrelated to
  the chapter's verb is a trailer, not a hook. Test: delete the chapter; if the hook still works, it
  belongs to another chapter.
3. **Repay on schedule.** Every hook enters a hook ledger (question as player phrases it · chapter
  opened · chapter repaid or escalated · owner) — the scheduling twin of 59's mystery ledger, which
  owns answers and caps. A hook may escalate once (question sharpens) before it must pay or be
  honestly closed as wonder `[59 §10]`.
4. **No fake peril.** Do not end on danger the next chapter dissolves in its first minute, and never
  on a death the game will reverse — mimicry is never resurrection `[Canon]`, and hooks must not
  imply otherwise.
5. **Warm closes still pull.** Eclipsia's signature close is the table; the pull after it should be
  small, specific and slightly wrong (one empty chair noticed, one name asked after, one light still
  burning) — dread at domestic scale is this game's cliffhanger register, not explosions.
6. **Chapter-open hooks count too.** The first ten minutes re-hook returning players (§13); a
  chapter that opens with travel and talk before any verb spends its hook budget on geography.

**Debt ceiling** `[Proposal]`: at any chapter close, open main-arc questions the player is actively
carrying ≤4 (origin, entity attention, Maren, church — roughly canon's own set). A fifth open
question requires closing or merging one. This is the load budget applied to curiosity.

---

## 7. Load balancing: counting what a chapter carries

Load is not length. A short chapter can be overloaded (Ch.9) and a long one light (exploration with
one beat). Count **major beats**: irreversible or identity-changing events the player must remember
next chapter `[Proposal]`:

| Load unit | Weight | Examples in canon |
|---|---|---|
| Major beat (death, betrayal, confession, power change) | 3 | Nia dies; Maren confesses; Selene takes power |
| Reveal at cap (new truth tier reached) | 3 | "made to kill a god" Ch.5; creator Ch.12 |
| Boss/trial with argument | 2 | Gate-Widow; Thornmother; Echo trial |
| New form/system/ultimate | 2 | Sword Ch.2; Scythe Ch.4; Eclipse Ch.8 |
| New region/hub first entry | 2 | South Ch.4; Center Ch.11 |
| New speaking cast (recurring) | 1 each | Runa; Branka; Jun/Sol |
| World-change shown | 1 | thaw Ch.7; colder forges Ch.10 |
| Trace/seed/echo | 0 | wrong birdsong; missing page |

**Caps** `[Proposal, validate in playtest]`:

- Chapter load **6–10**; arc-climax chapters (3, 8, 12) may reach **11**; no chapter exceeds 11
  without coordinator scope decision. Below 6 is thin — allowed only as a deliberate rest chapter
  whose lightness is the point and whose close still pulls.
- **One weight-3 beat per chapter** as default; two only at arc climax, and then nothing else above
  weight 1 joins them. Ch.9 currently carries three weight-3 beats plus a boss — the definition of
  overload (§17).
- **One new system/form per chapter**, taught in the open, demanded in the climax, never introduced
  in the close. Canon already obeys this except Ch.6 (Stoneheart + Stormstep, spaced by play `[Canon
  §25.3]`) — treat Ch.6 as the exception that must prove spacing works.
- **New speaking cast ≤2 per chapter** (canon Ch.1 ledger cap `[Canon §31.2]`, generalised here as
  proposal); one-scene figures still count. Cast is load because every speaker is a name the
  returning player must re-learn.
- **Rests are load-bearing.** Every chapter contains ≥1 rest beat (table, road, sanctuary, ordinary
  work) after its highest peak and before its close. Removing rests to fit load is banned (§21);
  move load instead.

**Rebalancing moves, cheapest first** `[Proposal]`: demote a beat to a trace (shown, not scen'd) →
move its *consequence* across the chapter boundary (canon §28.7 pattern) → move the beat itself to a
thin neighbour → split the chapter (count is not hard canon) → cut. Moving a beat changes
who-knows-what and reveal caps, so every move is a 59 review, and moving an event is a canon
revision for writers to record — 62 proposes, never moves.

---

## 8. Per-chapter budgets

Word execution is owned by 13; summary only: full-chapter main 2,500–4,000 spoken words (300–450
lines), side quest 250–400 each, barks 60–100 lines, journal/codex 1,500–2,500 words; 4,000 words
≈27 min pure reading is the mobile ceiling `[13 §8]`. 62 budgets *counts around* those words:

| Budget | Standard chapter | Arc climax (3/8/12) | Rest/thin-by-design |
|---|---|---|---|
| Major scenes (staged, 55 tiers) | 5–7 | 6–8 | 4–5 |
| Spoken words (13 ceiling applies) | 2,500–3,500 | 3,000–4,000 | 2,000–3,000 |
| Bosses/trials with argument | 1 | 1 (Ch.8: trial, no boss `[Canon]`) | 1, lower intensity kind |
| Weight-3 beats | ≤1 | ≤2 | 0–1 |
| Reveals at new cap | ≤1 | ≤1 | 0 |
| New forms/systems | ≤1 | ≤1 | 0–1 |
| New speaking cast | ≤2 | ≤2 | ≤2 |
| New places (hub-scale) | ≤1 | ≤1 | ≤1 |
| Side quests newly unlocked | ≤1 | 0 after climax beat | ≤1 |
| Forward pulls at close | 1 | 1 + 1 echo | 1 |

Notes `[Proposal]`: Ch.1 measured ≈1,300 spoken words `[13 §8]` — correctly below standard, because
Ch.1's load is teaching, not text; do not inflate Ch.1 words to match later chapters. No new quest
starts after the climax beat in Ch.8/Ch.11 `[Canon §28.10]`, generalised: the close is for landing
and pull, never for opening errands. Optional bosses/dungeons are exploration load, not chapter
load, but a chapter whose optional content dwarfs its main path will *feel* thin however the table
reads — audit felt length in playtest, not only counted load (§20).

---

## 9. Escalation ladders: five dials, never all at once

Escalation is not one dial labelled "bigger". Eclipsia has five, and a chapter should turn **one or
two** while holding or resting the others `[Proposal]`:

1. **Stakes** — who is endangered: Elyra → Nia/table → village → region → world. Canon turns this at
  Ch.3 (personal), Ch.7 (regional thaw/hunt), Ch.10–12 (world).
2. **God proximity** — names in prayers → hunt-sign/remnant → trial/help → confrontation → death →
  corpse. This is the back-loaded dial: proximity stays low until Ch.7.
3. **Entity attention** — unnoticed (Arc I) → testing (Arc II) → hunting the person (Arc III)
  `[Canon §23.8]`. The best-behaved dial; one trace per chapter, escalating in wrongness, refusals
  differing in verb `[Canon §28.6]`.
4. **System power** — Dual Blades → Sword → Scythe → abilities → Eclipse → loss of all of it. Turns
  Ch.1, 2, 4, 5–8, then reverses Ch.12. Front-loaded by design; that is correct — power is the
  promise, cost is the plot.
5. **Emotional cost** — belonging gained → lost → carried → chosen → surrendered. Turns at every
  table beat; the dial that must never rest for two chapters running.

**God-kill back-loading, diagnosed** `[Proposal]`: the promise "made to kill a god" is capped at
Ch.5 `[Canon]`, but the first god *death* is Ch.7 and two of three deaths sit in Ch.10–11. The
problem is not the death dates — Morvain-as-mercy, Ashkar-as-defence, Thalor-as-weaponisation is a
strong moral ladder (kill solves → kill costs → kill refused-as-tool) `[Canon §28.2]`. The problem
is that Ch.1–6 offer no god *confrontation* at any scale, so the player's mental model of gods is
built from prayers and remnants for half the game. Fix by turning proximity, not by moving deaths
(§17): hunt-sign that hunts back, a trial that can be failed, help with a price, a sealed place that
shows a god's philosophy before his chapter — several already exist as canon traces `[Canon §28.8]`;
structure must schedule them as chapter beats with verbs, not lore.

**Escalation anti-rule** `[Proposal]`: never turn stakes, proximity and cost in the same chapter
unless it is an arc climax. Ch.9 turns cost (Maren), stakes (church) and proximity (Seraphine
recognised) plus a boss — three dials and a fight. Ch.10 then must top it with a god death, and
Ch.11 with another, which is how Thalor becomes a repeat: not similar content, similar *dial
settings*.

---

## 10. Midpoint, reversal, all-is-lost

- **Midpoint (Ch.6–7)** `[Proposal mapping]`: the midpoint must change the game's question, not only
  its difficulty. Canon gives two candidate turns: Ch.6 records hunt (investigation becomes
  deliberate) and Ch.7 Morvain death (she can kill a god; the world reacts). Structure them as one
  two-chapter midpoint: Ch.6 false victory (records within reach, help accepted from Thalor — the
  opening corruption later uses `[Canon §23.3]`), Ch.7 true reversal (mercy kill, thaw, hunt orders
  harden). False victory then reversal is the classic midpoint shape `[Sourced]`; canon already
  contains both halves, they need scheduling as a pair, with Ch.6's close pulling specifically into
  the archive and Ch.7's close landing on world reaction, not on Frostveil.
- **Reversal quality test** `[Proposal]`: a reversal is surprising yet inevitable — planted,
  re-readable, and it changes what earlier scenes *meant* without making them false (59's reveal
  discipline, applied to structure). "Made to kill a god" (Ch.5) passes: Dawnbrand resonance,
  outward-facing soldier ring and Maren's silence re-read cleanly. Any future turn that requires
  earlier text to have lied to the player fails.
- **All-is-lost (Ch.9)** `[Proposal mapping]`: the low point is not a bigger boss; it is every
  support compromised at once — Maren corrupted and confessing, Selene's silence costing her circle,
  Corvin's records opened, Seraphine's protection recognised but finite. That is exactly why Ch.9
  overloads: all-is-lost *wants* everything at once. The structural answer is to let Ch.9 be the low
  point in *feeling* while moving payment/consequence into Ch.10's opening leg (already canon §28.7)
  and demoting at least one Ch.9 beat to trace or prologue (§17). Low point ≠ longest chapter.
- **Dark-night rest** `[Proposal]`: between all-is-lost and break-into-Act-3 there must be a genuine
  rest where the new plan forms from what was learned — canon places this inside Ch.11 (Jun/Sol,
  ration table, serve-then-open). Protect it: no new quest, no boss, no reveal may colonise the
  Ch.11 open. If Ch.10's consequences need room, they take Ch.10's close, not Ch.11's open.

---

## 11. Finale and epilogue structure

Canon ending order is fixed (§2); structure's job is pacing the verbs so each lands before the next
begins `[Proposal]`:

1. **Refusal first, in gameplay** — Aevon-mimic refused by verb, not cutscene `[Canon §25.10, §28]`:
  it calls her Aurelith and offers obedience; the real Aevon calls her Elyra and offers freedom. The
  contrast *is* the reveal's staging; do not explain it in dialogue before or after.
2. **Reveal with the choice already made** — creator/motive told by Aevon `[Canon]`, recalled
  against Ch.11's already-enacted free choice, so truth confirms a person rather than creating a
  weapon. Exposition splits across corpse approach (fragments confirming nothing early) and spoken
  reveal `[Canon §28.9]`; cap the spoken reveal at one scene, then give the player the verb.
3. **Kill/free as sustained player input** at the core, not cutscene only `[Canon §24.11]`. Then a
  rest beat — however brief — before absorption. Two climaxes back-to-back with no valley read as
  one; the valley is where she chooses the second one.
4. **Absorption as defended channel**, threat = corruption surging to the anchorless core `[Canon
  §28.9]`; cleansed sanctuaries lower mechanical load, never story outcome. Forms fail to assemble
  mid-morph before the summon attempt `[Canon §28.1]` — loss of body, paced as its own beat.
5. **Loss, then ordinary need** — crystals dark, core scar, trembling hands, real hunger/rest
  `[Canon §24.11]`. The first post-power verb should be small and human (eat, sit, be helped),
  echoing Ch.1's first meal in reverse: then she was fed before she was known; now she is known and
  fed anyway.
6. **Epilogue as playable quiet, not cast parade** — Garden Rows memorial garden, shared table,
  Maren/Alba/Selene/ Jun/Sol present, Vey on the road, Corvin at his waystation, regional faces by
  letter/visit `[Canon §25.10, §28.9]`. Length cap `[Proposal]`: epilogue ≤10% of Ch.12's length;
  every additional farewell scene after the meal dilutes the final image. End on the meal. No
  post-credits, powers never return `[Canon]`.

**Finale load audit** `[Proposal]`: Ch.12 carries refusal, reveal, kill/free, absorb, loss, epilogue
— six major beats, load ≈11, legal only because it is the finale and because no new system, cast or
place joins it. Anything proposed for Ch.12 that is not on that list is rejected by default; its
home is Ch.11's open or nowhere.

---

## 12. Mobile session and chapter length

**Reject the casual median as a target** `[Sourced + Proposal]`: reported median mobile sessions of
~3–5 minutes describe mostly casual titles; designing Eclipsia chapters to that median would shred a
story RPG into errands. Adapt it as what it actually is — an **interruption constraint**: the player
*may* stop at any moment, the phone may ring, the bus may arrive. Structure must make stopping
costless and returning obvious, at any beat boundary.

**Length targets** `[Proposal, validate on device/playtest]`:

| Unit | Target | Why |
|---|---|---|
| Beat (scene/encounter/rest) | 3–8 min | one verb, one turn; interruptible after |
| Sitting (one play session) | 15–25 min | 3–4 beats, ends at a boundary, one pull |
| Chapter main path | 75–120 min | 4–7 sittings; arc climax up to ~150 |
| Chapter with side/optional | +30–60 min | player's choice, never required |
| Whole main story | ~18–24 h | 12 chapters at above rates |
| Whole game, thorough | ~28–36 h | side quests, optional bosses, exploration |

Anchors `[Sourced]`: Alabaster Dawn plans ~7 chapters / ~40 h with Early Access covering to mid-Ch.2
in 6–10 h — i.e. ~5 h chapters, too long for Eclipsia's mobile-only, agent-built scope; adopt its
revelation pacing, reject its chapter length. CrossCode's 60+ h with late pacing sag (three dungeons
back-to-back in Ch.8, momentum loss from Ch.7) is the cautionary tale for chapter-length creep.
Genshin Archon chapters ballooning from ~1.5 h to 14+ h of dialogue/cutscene alone, with
filler-then-rush complaints, is the cautionary tale for word-load creep — 13's ceiling exists
precisely to refuse that future.

**Session-shape rules** `[Proposal]`:

- Every sitting should be able to end on a *boundary the game recognises*: sanctuary, table, road
  camp, chapter close. Autosave continuously (20 owns mechanism); never make replaying a beat the
  price of an interruption.
- No uninterruptible stretch >10 min: boss + outro + landing + pull must contain at least one honest
  stopping point, and skip/fast-forward behaviour is 55's contract.
- Chapter length variance is information: players budget commitment from Ch.1. Keep standard
  chapters within ±30% of each other; arc climaxes may exceed, rest chapters may undershoot, both
  deliberately and rarely.
- Travel is pacing, not padding: a road leg that turns no dial (§9) and plants no trace is cut or
  becomes fast travel. Open-world wandering between beats is the player's rest — never punish it
  with urgency theatre.

---

## 13. Recap and re-entry after days away

A returning player has lost **context, not skill** `[Sourced, re-entry design survey]`: in order,
the goal, where they were, what their build can do, who the named person is and why they matter, and
only lastly controls — usually the recently unlocked ones. Re-teaching movement insults; re-stating
the goal rescues.

**Three lapse windows** `[Sourced tiers, Proposal mapping]`:

| Gap | Treatment |
|---|---|
| <1 day | Objective line only; recap here is friction |
| 1–14 days | Objective restatement + one-line story-so-far + build/form summary on load |
| 15+ days | Full recap: chapter, place, goal, open question, forms/abilities, map state |

**Recap content discipline** `[Sourced recap surveys, Proposal]`: 5–8 sentences / ≤150 words, past
tense, ending on the open question that pulls forward: where she stood, the 2–3 beats that mattered,
what changed because of them, names needed next, the hanging question. Never recap what Elyra
doesn't know; never recap loot, fights move-by-move, or every NPC met. Journal know/claim/unknown +
chapter recap entries are 59's system `[59 §10]`; 62 sets when they surface: chapter close writes
the recap, load screen and journal surface it, chapter open *enacts* it in play (§5) so continuous
players never read what they just lived.

**Save slot as first recap screen** `[Sourced, Proposal]`: chapter + place name (not slot index),
active objective verbatim in one line, real-world date, forms unlocked, single progress number. A
screenshot at save time does more geographic recall than any text — adopt if 20/16 confirm cost;
otherwise place-name + objective is the floor.

**Re-entry verb** `[Proposal]`: first action after a long gap should be a low-stakes use of the
newest form/ability in a safe place (sanctuary resonance, road encounter scaled kindly), not a boss
retry or a dialogue wall. If the player stopped mid-boss, offer the sanctuary, the recap and the
choice — never silent respawn into the fight.

**Test** `[Proposal]`: 7-days-away test (59's phone rule, restated as structure gate ARC9): a tester
who has not played for a week states goal, place, next action and open question in <2 minutes from
load screen + journal alone.

---

## 14. Reference verdicts: take / adapt / reject

- **Telltale episodic (Tales of Monkey Island postmortem)** `[Sourced]`: *Take* — plan the season
  arc first, design each episode's questions and cliffhanger early, end on a satisfying conclusion
  then tantalise with a little more, let relationships unfold across instalments. *Adapt* — 2–4 h
  episodes become 75–120 min chapters; speculation hooks become domestic-scale pulls (§6). *Reject*
  — release-cadence thinking; Eclipsia ships whole, so hooks serve sittings and returns, not months
  of waiting.
- **Hades** `[Sourced]`: *Take* — story gated on multiple clocks so it never runs dry or ahead;
  short exchanges (2–4 lines) respecting attention; failure pays narrative; important news outranks
  small talk. *Adapt* — clocks become chapter/arc/entity-attention; sanctuary return carries one
  reactive beat, capped. *Reject* — volume (>21,000 lines / ~300k words) and run-structure; Eclipsia
  is authored chapters, and copying Hades volume instead of mechanism is already a named failure in
  13.
- **CrossCode** `[Sourced]`: *Take* — encyclopedia/recap as returning-player infrastructure; short
  dialogue sequences keeping emotional investment without text mountains; element/form unlocks as
  chapter punctuation. *Adapt* — temple-per-element becomes form/ability-per-chapter with argument
  bosses. *Reject* — 60+ h length, story untouched for 10–15 h stretches, late-game dungeon stacking
  and pacing sag; Eclipsia's caps (§7–§8, §12) exist to refuse exactly this shape.
- **Alabaster Dawn** `[Sourced, Early Access — structure only]`: *Take* — revelation pacing that
  teases snippets of the past and lets questions breathe; wake-into-ruined- world opening that
  stakes situation clearly; settlement rebuilding as visible progress. *Adapt* — highlighted mystery
  terms become journal know/claim/unknown (59). *Reject* — ~5 h chapters / ~40 h total for
  mobile-only scope; maximalist systems-upon-systems as chapter load. `[Unknown]`: full-game chapter
  shape until release.
- **Hollow Knight** `[Sourced]`: *Take* — capability unlocks that retroactively reshape known
  places; hub that repopulates as a progress readout (Briarford/Garden Rows table); bosses as
  narrative signifiers, not obstacles. *Adapt* — ability-gating becomes diegetic soft gating (21)
  plus form verbs. *Reject* — implicit-only story delivery; Eclipsia has an authored 12-chapter
  story with a finale reveal and must teach its main path plainly (59's ambiguity rule).
- **Genshin Impact** `[Sourced]`: *Take* — region-chapter identity, archive/term systems, chapter
  titles as promises. *Adapt* — Archon-Quest-per-region becomes arc-per-region-cluster with return
  legs (Ch.9–10). *Reject* — dialogue-block chapters, filler-then-rush pacing, forced side quests
  gating the main chain at inappropriate moments, length doubling per chapter. Eclipsia has no live
  cadence to fill; length is cost.
- **Serial/TV and screenwriting craft** `[Sourced]`: *Take* — but/therefore chaining, midpoint as
  false victory/defeat, hook-shape rotation, re-entry paragraph. *Adapt* — percentages become
  chapter positions, never page counts; the player controls duration. *Reject* — mid-action freeze
  cliffhangers and mystery-box pile-up; both punish the interrupted mobile player.

---

## 15. Eclipsia application: 12-chapter load table (proposal)

Scored with §7 weights from canon beats `[Canon beats, Proposal scores]`. Load = counted major load,
not quality. Words/scenes budgets per §8; lengths per §12.

| Ch | Title / place `[Canon]` | Load | Weight-3 | Boss/trial | New system | Pull type (proposed) |
|---|---|---|---|---|---|---|
| 1 | Ashes of the West | 8 | — | Remnant (2) | Dual Blades | **missing — fix §16** |
| 2 | The Marble Ruin | 5 | — | Gate-Widow (2) | Sword/Cinder | decision |
| 3 | What the Dead Leave | 11 | Nia dies | Ashwing (event) | Severance | reversal (entity notices) |
| 4 | Kingdom of Dust | 7 | — | Thornmother (2) | Scythe | interruption |
| 5 | The Ember Remnant | 6 | made to kill a god | remnant standard | Aegis Bloom | revelation |
| 6 | Fortresses of Stone | 8 | — | Drowned Counterweight (2) | Stoneheart + Stormstep | countdown (pass/records) |
| 7 | The Frozen Archive | 9 | Morvain dies | Morvain (2) | Frostveil | reversal (hunt hardens) |
| 8 | Inland Sea / Eclipse Memory | 9 | — | Echo trial (2), no boss | Tidebound + Eclipse | refusal echo (voice) |
| 9 | The Hollow Choir | **13** | grave choice, Maren confession, Selene power | Corvin (2) | — | **overloaded — fix §17** |
| 10 | The Dragon's Terms | 10 | Ashkar dies | Ashkar (2) | — | decision (terms bind) |
| 11 | Capital of Ruin | 9 | free choice | Thalor (2) | — | countdown (heart gate) |
| 12 | Corpse of God / Eclipsia | 11 | creator reveal, loss | Aevon corpse | — (loss) | none — final image |

**Diagnosis** `[Proposal]`:

- **Ch.1 (8, no pull):** load is healthy; shape is not. Every beat closes (wake answered, name
  given, weapon woken, boss broken, meal eaten). A chapter of closures with no open loop is a demo,
  not a first chapter. Fix is one pull, not more content (§16).
- **Ch.2 (5, thin):** Cinder succeeds, ordinary life shown, Gate-Widow laid down — all
  *confirmation* beats. Nothing in Ch.2 causes Ch.3 except proximity. It needs a causal seed with a
  verb: Nia's want advanced by a risk taken for someone else `[Canon §28.4]` scheduled as the
  chapter's middle turn, and a close pull that makes Ch.3's accusation feel arrived-at, not
  scheduled.
- **Ch.5 (6, thin-but-capped):** reveal at cap plus Aegis plus hunt-sign is real load; thinness is
  *felt* — South repeats Ch.4's region and grief register. Fix is kind change, not count: Ch.5's win
  condition is the stabilisation choice (protect water/people vs chase the standard, cost either
  way) `[Canon §28.7]` — schedule it as climax verb, and let Sylune's help follow a protection
  choice that costs something `[Canon §28.8]`.
- **Ch.9 (13, overloaded):** three weight-3 beats + boss + Seraphine recognition + Vey's turn. Even
  after canon §28.7 moved consequences to Ch.10, the chapter asks the player to grieve, forgive,
  fight, and re-found a church in one sitting-set. Relief options §17.
- **God ladder:** proximity dial flat Ch.1–4, remnant Ch.5, trial/help Ch.6, deaths Ch.7/10/11.
  Escalation exists on paper; felt escalation starts at Ch.7. §17 options turn proximity earlier
  without moving a single death.
- **Ch.10→11:** both load 9–10, both god-death chapters, both East/Center return-leg.
  Differentiation must be verb and kind: Ch.10 action/defence in public, Ch.11 refusal/choice at a
  table then a gate. If Ch.11 opens with travel and talk, it reads as Ch.10 again (§17).

---

## 16. Chapter 1 hook fix: options (proposals, no canon enacted)

Constraint set `[Canon]`: wake → meet Nia/Maren → sanctuary/Dawnbrand/Dual Blades → naming →
Remnant boss → Briarford first meal → close. Corruption never in Briarford plaza; church minimal in
Ch.1; Tomas/Vey do not speak in Ch.1; Second Bowl opens after first meal; Seraphine clue already
exists (sanctuary light stays lit after Elyra leaves `[Canon §25.10]`). The meal stays — it is the
game's thesis. The pull goes **after** the meal, small and specific.

- **Option A — The light that stayed (recommended).** After the meal, Elyra passes the
  sanctuary/shrine on an ordinary errand (Second Bowl's first door) and the light is still lit — or
  lights before she reaches it, one chapter early against canon's Ch.5 placement, so this variant
  needs writer ruling. No dialogue explains it. Pull type: reversal. Cost: zero new cast/places;
  reuses an existing Seraphine trace. Risk: too subtle for some players — acceptable; journal
  records it as unknown.
- **Option B — The register question.** Alba enters "Elyra" in the sanctuary register beside
  ordinary names `[Canon §25.7]`; the facing page/earlier entry is damaged, removed, or written in a
  hand Maren recognises and does not discuss. Pull type: revelation (small). Cost: one prop beat;
  Maren silence planted earlier, paying Ch.3/Ch.9. Risk: must not imply creator confirmation —
  damage, not answers (59 review required).
- **Option C — Nia's want, witnessed.** Close on Nia asking — plainly, as a person, not prophecy —
  to be trusted with the Millow herb run alone / a healer's place `[Canon §28.4]`, and Alba/Maren
  not answering. Pull type: decision (cost coming). Cost: none; advances the want whose Ch.3 end
  must hurt. Risk: reads as warmth unless the non-answer is staged as a held beat (55).
- **Option D — The road not taken.** From Briarford's edge, Aldenmere's gate/banners visible, a
  scavenger sign or relic-seller's mark fresh on the road — the Marble Ruin (Ch.2) named as a place
  people now avoid. Pull type: countdown/interruption. Cost: vista + trace; no Tomas dialogue
  (quarantined Ch.2+ `[Canon]`). Risk: travel hook is the weakest kind; pair with A or C, never
  alone.
- **Option E — Recipe with a missing line.** Alba's soup recipe, kept by Elyra `[Canon]`, has one
  ingredient/instruction Elyra cannot read or Alba will not explain until she has "stayed a while".
  Pull type: decision. Cost: none. Risk: cute over dread; only if tone audit wants Ch.1 to end
  warm-with-a-thread rather than uneasy.

**Recommendation** `[Proposal]`: **A + C** — one uncanny trace (world pulling) and one human want
(person pulling), meal untouched between them. Two pulls normally violate §6; here they are one pull
in two registers (something noticed her; someone is counting on her), and Ch.2 must repay C (Nia's
risk) while escalating A by trace only. Writers choose/record; 62 does not enact. Whichever option
is chosen, Ch.2's open must answer its *feeling* within ten minutes, or the hook was decoration.

---

## 17. Relief and strengthening options (proposals)

### Ch.9 relief — move payment, demote, or split

Canon §28.7 already moved Selene-power consequences and Vey's accountability into Ch.10's opening.
Remaining load: grave prologue/choice, Maren return + confession, Corvin boss, Selene takes power,
Seraphine recognition.

1. **Demote Seraphine recognition to trace + journal** (cheapest): the missing register page is
  *seen* in Ch.9, recognised in a quiet Ch.10 road beat when the light fails / page cannot be
  removed twice `[Canon §28.8 finite protection]`. Recognition delayed one chapter costs nothing and
  gives Ch.10's open a beat that is not consequence-admin.
2. **Split Maren across the boundary**: return + visible cost ends Ch.8's aftermath or opens Ch.9;
  confession proper lands after Corvin, as the landing beat, not before the boss.
  Confession-before-boss makes the boss an interruption; confession-after makes it the price.
3. **Grave prologue as chapter-open rest, capped**: keep choosing the name again `[Canon §24.3]` but
  budget it as the open rest beat (§5), not a weight-3 scene — short, playable, no new information.
  If it grows dialogue, it moves to Ch.8's close as echo.
4. **Selene takes power as world-change, not scene**: shown in one beat (records opened, office
  stripped, Corvin confined `[Canon §25.5]`), consequences already in Ch.10. Her silence-naming cost
  stays on-page `[Canon §28.5]`; the institutional mechanics do not need a second scene.
5. **Split Ch.9 into 9a/9b** (count is not hard canon): grave + Maren + confession / Corvin + Selene
  + Vey. Most honest, most expensive: new chapter title, recap, length audit, roadmap impact (10).
  Only if options 1–4 still leave load >11 in playtest.

Recommended: **1 + 2 + 4**, target load 13 → 10, no event moved, no canon changed — scheduling and
demotion only, recorded by writers if adopted.

### Thin Ch.2 / Ch.5 — add causality and kind, not volume

- Ch.2: schedule Nia's risk-for-someone-else as middle turn; Gate-Widow climax verb stays *shield a
  person*; close pull = decision (she will be trusted / she will go anyway) causing Ch.3's exposure.
  Load 5 → 6–7 by weight, words unchanged.
- Ch.5: stabilisation choice as climax verb; Ashkar hunt-sign *hunts back* once (proximity dial);
  Seraphine second-sanctuary-light trace as close echo. Load stays 6, felt weight rises. Do not add
  a second boss or a second reveal — thinness here is register, not count.

### God escalation — turn proximity before Ch.7

Without moving any death `[Proposal]`: Ch.2 Gate-Widow's gate shrine shows a god's domain misused at
mortal scale; Ch.4 Thornmother severing frightens clans because the Scythe shape is recognised; Ch.5
hunt-standard actively marks her (already canon) and the mark has a cost in play; Ch.6 Thalor's
trial/help can be *failed or refused* at a price, and Morvain's preservation philosophy is met in a
sealed place on the Ch.6–7 road `[Canon §28.8]` scheduled as a beat with a verb (open it or leave it
sealed), not a lore room. By Ch.7 the player has been marked, helped, priced and warned by gods —
the first death escalates a relationship, it does not introduce one.

### Thalor Ch.11 — differentiate by verb, kind, and open

Ashkar Ch.10: public, daylight, defence of people who refuse to leave, heat and drawn corruption,
kill costs warmth. Thalor Ch.11 must invert every term `[Proposal]`: private/gate, storm-rift,
weaponisation refused before the fight (Vexara's offer first, while help is still needed `[Canon
§28.7]`), table open as dark-night rest, fight verb = *hold the gate / refuse the offered shape*,
not out-damage a god again. If Thalor's fight plays as Ashkar with lightning, structure has failed
however good the boss is (18 owns mechanics; 62 owns the inversion requirement). Seraphine finite,
terms' price binding into Ch.11–12 `[Canon §28.8]` — schedule both as traces in Ch.11's middle so
the chapter's load is consequence, not repetition.

---

## 18. Agent workflow: chapter structure brief

Before any chapter's dialogue, scenes or level beats are authored, its structure brief exists on one
page `[Proposal]`. Makers never self-QC structure; continuity (59) and an independent reviewer check
the brief.

```text
CHAPTER n — title / place / arc
Promise (one sentence, player's words):
Progress currency (what visibly counts up):
Driving question (Elyra's, canon §28.2 pattern):
Open beats: re-orientation / promise / seed / first verb
Climax verb (argument in play):
Landing (table/grave/road, one only):
World-change shown:
Forward pull (type, caused by this chapter):
Load count (§7) + weight-3 beats named:
Dial turned (§9, max two):
New system/cast/place (caps §8):
Hook ledger: opened / repaid / escalated
Reveal slot (cap per 59, content not stated here):
Length target (§12) + sitting boundaries:
Recap written at close (≤150 words, ends on question):
```

Workflow `[Proposal]`: brief → load/hook audit against neighbours (never audit a chapter alone) → 59
reveal-slot check → 13 beat sheet → 55 staging → build → playtest felt length and pull recall (§20)
→ record decisions. Rebalancing a chapter re-audits both neighbours and the hook ledger in the same
change. Chapter count, titles and order changes are canon revisions: writers record them in
canon/docs + digest; roadmap impact goes to 10.

---

## 19. Checklists

**Per chapter (brief stage):**

- [ ] Promise in player's words; progress currency visible
- [ ] But/therefore link from previous close; causes next open
- [ ] Open: re-orientation, promise, seed, first verb (§5)
- [ ] Climax verb enacts the chapter's argument; unswappable
- [ ] One landing, one world-change shown, one forward pull
- [ ] Load counted; caps §7–§8 met or scope decision recorded
- [ ] ≤2 escalation dials turned; rest beat after highest peak
- [ ] Hook ledger updated; open questions ≤4; repayments due
- [ ] New system taught in open, demanded in climax, not in close
- [ ] Length/sittings per §12; stopping points honest
- [ ] Recap drafted at close; save-slot fields complete

**Per arc:**

- [ ] Arc promise/progress/payoff distinct from neighbours
- [ ] Arc turn changes the question, not only the stakes
- [ ] Midpoint/false-victory and all-is-lost scheduled (§10)
- [ ] God/entity/system/cost dials each turn ≥once per arc
- [ ] Table/want beat present; false belief tested once
- [ ] No two chapters share climax verb + kind + register

**Whole game:**

- [ ] 12-chapter load table current; no chapter >11 unapproved
- [ ] Every hook repaid, escalated once, or closed as wonder
- [ ] Finale load audit (§11); epilogue ≤10% of Ch.12
- [ ] Ch.1 pull chosen/recorded; Ch.2 answers its feeling
- [ ] Ch.9 relief adopted or split decided; Thalor inversion briefed

---

## 20. QC gates — PASS / FAIL / NOT RUN / BLOCKED

All gates **NOT RUN** until the relevant chapter exists in game and is playtested; no gate passes on
documents alone where it says in-game. Makers never self-QC.

| Gate | Check |
|---|---|
| ARC1 Load | Every chapter brief scored (§7); caps met or coordinator scope decision recorded; neighbours re-audited |
| ARC2 Promise | Cold reader states each chapter's promise, progress currency and payoff from briefs alone; thin/overloaded chapters flagged |
| ARC3 Hook | Hook ledger complete; one pull per close, caused by its chapter; open questions ≤4; repayments on schedule |
| ARC4 Ch.1 pull | Playtesters finishing Ch.1 state what they expect/want in Ch.2 unprompted (≥4/5); meal still lands as thesis |
| ARC5 Arc turns | Midpoint reversal and all-is-lost identified by cold readers; arc questions change at Ch.4/Ch.8 boundaries |
| ARC6 Escalation | Dial audit (§9): god proximity felt before Ch.7; no chapter turns >2 dials outside arc climax |
| ARC7 Differentiation | Adjacent boss/trial chapters differ in verb, kind and register; Thalor-after-Ashkar inversion verified in play |
| ARC8 Length/session | Timed main-path chapter lengths within §12 bands; sittings end at recognised boundaries; interruption loses no beat |
| ARC9 Re-entry | 7-days-away test: goal/place/next action/open question stated <2 min from load + journal; recap ≤150 words, ends on question |
| ARC10 Finale | Ending order paced per §11 in game; reveal one scene; epilogue ends on meal; no post-credits/power return |

---

## 21. Anti-patterns / ban list (detection test each)

1. **Closed warm ending.** Chapter completes everything and pulls nothing. *Test: player can
  summarise next chapter only as "more".* (Ch.1 today.)
2. **Stapled cliffhanger.** Hook unrelated to chapter's verb. *Test: delete chapter, hook still
  works.*
3. **Mystery-box pile-up.** Questions opened faster than repaid. *Test: open questions >4 at any
  close.*
4. **Fake peril / reversed death.** Danger dissolved in next open; death implied reversible. *Test:
  hook's threat gone in <10 min of next chapter.*
5. **Load by volume.** Overload "solved" by longer chapter, faster dialogue, cut rests. *Test: load
  >11 or rest beat missing.*
6. **Thin confirmation chapter.** Beats only confirm prior chapter. *Test: but/therefore chain
  breaks; nothing causes the next chapter.* (Ch.2/Ch.5 risk.)
7. **Same peak twice.** Adjacent climaxes share verb, kind and register. *Test: swap bosses, meaning
  unchanged.* (Thalor-after-Ashkar risk.)
8. **All dials at once.** Stakes + proximity + cost + boss in one non-climax chapter. *Test: §9
  audit.* (Ch.9.)
9. **Filler-then-rush.** Long low-load front, compressed climax. *Test: climax verb first appears in
  final 15%.*
10. **Urgency theatre.** World shouts hurry, player wanders, nothing changes. *Test: delay one hour
  in-world, no consequence and no acknowledgement.*
11. **Travel padding.** Road leg turns no dial, plants no trace. *Test: replace leg with fast
  travel, nothing lost.*
12. **Recap as minutes.** Chronological everything-list. *Test: >150 words, or ends on summary not
  question.*
13. **Tutorial re-entry.** Returning player re-taught movement instead of goal. *Test: first minute
  after 15+ days contains control popups before objective.*
14. **Finale colonisation.** New system/cast/quest proposed for Ch.12. *Test: not on §11 list —
  rejected by default.*
15. **Structure by spreadsheet alone.** Load table green, felt length/pull recall red. *Test:
  ARC4/ARC8 playtest overrides counted load every time.*

Banned outright `[Proposal]`: mid-action freeze endings; hooks implying resurrection; removing rests
to fit load; new quest starts after a chapter's climax beat; chapter length creep without
coordinator scope decision; treating any number in this file as measured fact before playtest.

---

## 22. Open decisions

Ch.1 pull option (A+C recommended §16) — writers/Neonyne · Ch.9 relief package vs split (§17) ·
Ch.2/Ch.5 strengthening scheduling · god-proximity beats Ch.2–6 verb design · Thalor inversion brief
with 18 · chapter length bands confirmation after Ch.1 timed playtest (§12) · total game length
target (18–24 h main proposal) · recap surfacing UX with 16/46 and save-screenshot cost with 20 ·
hook ledger home (canon/docs vs content data, 56) · whether rest chapters are ever deliberate in a
12-chapter game · Alabaster Dawn full structure `[Unknown]` until release. Each decided via
structure brief + record, not filled by drift; canon-changing choices recorded by writers in
canon/docs + digest.

---

## 23. Sources(researched 2026-12-27, own-wording synthesis)

Episodic/serial structure: Telltale postmortem
https://www.gamedeveloper.com/game-platforms/postmortem-highlights-behind-the-scenes-of-i-tales-of-monkey-island-i-
· https://en.wikipedia.org/wiki/Tales_of_Monkey_Island · serial hook/Zeigarnik/mystery-box survey
https://loreoftheember.com/en/blog/010-serial-hook-narrative-design/ · engagement-led design (Bond opening,
cliffhanger) https://gdad.wiki/wiki/game-design/service-design/engagement-led-design · serialised-story
template/hook rotation
https://www.taleweekly.co.uk/planning-a-serialised-story-a-6-part-outline-template-for-online-readers/

Act structure / interest curve / promise-progress-payoff:
https://learn.sharebox.app/storytelling-in-games/1-2/ · https://learn.sharebox.app/storytelling-in-games/3-1/
· https://gdad.wiki/wiki/game-design/systems-design/interest-curves · https://islandclass.org/tag/narrative/ ·
https://thetimferrissshow.podplaybooks.com/frameworks/promise-progress-payoff-sanderson ·
https://sagascope.com/en/glossary/promise-progress-payoff ·
https://www.septembercfawkes.com/2024/10/promise-progress-payoff-in-stories-acts.html (low–moderate certainty
practitioner/secondary sources labelled as such in text; Sanderson/Schell via reporting.)

Reference games: Hades https://teemo.dev/game-design/hades/systems/narrative-theme-and-worldbuilding/ ·
https://datafield.dev/video-game-design/part-05/chapter-21/case-study-02.html ·
https://gamedevsuperpowers.com/case-studies/breathing-life-into-greek-myth-the-dialogue-of-hades/ · CrossCode
pacing reviews https://www.vgchartz.com/games/gamereviewdisp.php?id=223972&reviewid=444255 ·
https://www.cubed3.com/games/reviews/nintendo-switch/cross-code · https://rpgamer.com/review/crosscode-review/
· Alabaster Dawn (Early Access, structure only)
https://game8.co/articles/reviews/alabaster-dawn-review-early-access ·
https://www.rpgfan.com/2026/05/04/alabaster-dawn-hands-on-preview/ ·
https://insertcoingamer.com/en/reviews/alabaster-dawn · Hollow Knight
https://teemo.dev/game-design/hollow-knight/systems/narrative-theme-and-worldbuilding/ · Genshin
chapter-length/pacing reports https://gamefaqs.gamespot.com/boards/303765-genshin-impact/80692952 ·
https://www.hoyolab.com/article/45247671?reply=1

Mobile session / re-entry / recap: https://egmatic.com/blog/mobile-game-ui-design-patterns-that-convert ·
https://game-designers.net/casual-mobile-game-design ·
https://gamedesignerx.com/blog/welcome-back-designing-re-entry-for-players-who-put-your-game-down-for-three-weeks
· https://masterlens.io/guides/previously-on-recap · https://storywright.io/guides/session-recaps (session
medians are casual-market figures, used only as interruption constraint — §12.)

Local: `gdd-canon.md` §§12, 15, 22.6, 23–25, 28, 30–31, Playbooks 13/21/55/59/10, BOUNDARIES.md. No
signup/spend/publish. Gates ARC1–ARC10 NOT RUN.
