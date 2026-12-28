# 09 — Game Design Studio Process: GDD + Preproduction

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Precedence (audit order 1, 2026-12-28): latest Neonyne direction > canon §36/§32 > master process directive > owner Playbook (BOUNDARIES) > B-pilot (studio 02 §11 / Playbook 39 §19) beats older research-first / blocked-agent-prep sections.**

> How big studios do game design documentation and preproduction, scaled down for Eclipsia.
> Eclipsia context used here: story-driven dark-fantasy action RPG, HD-2D detailed 2D cast in isometric 3D town (ortho ~9 m), Blazium 0.9.149 + GDScript, Android mobile-only (no desktop), Elyra crystal-shard combat (Dual Blades / Sword / Scythe, 3 skills + ultimate each, dash, soft auto-aim), Briarford Chapter 1, 5 regions, 12-chapter outline, solo director Neonyne (does not code) + AI agents.
> This file does **not** overwrite canon or existing docs. Canon/story truth and the master process directive in the workspace still win on conflict. This is a workflow reference: how to document, decide, prototype, and prove — before building lots of content.

---

## 1. Purpose

A Game Design Document (GDD) in a big studio is not a novel about the game. It has three jobs:

1. **Express the vision** — what the player feels, in one page anyone can read in 90 seconds.
2. **Describe the contents** — systems, content counts, rules, edge cases, so art, code, audio, UI and QA make the same assumptions.
3. **Plan how it will be built** — scope, milestones, risks, open questions, and what is explicitly *not* being built.

Modern studio practice has moved away from one frozen 200–500 page document nobody reads. The working model now is:

- **A short, living core GDD** (vision, pillars, core loop, scope) that is always current.
- **One page / one spec per feature or system**, linked from the core, each with a hypothesis and a test.
- **Separate structures for narrative and balance**: narrative as a wiki (arcs, branching, localisation), balance as tables/diagrams (resource flows, curves, scaling) — not prose.
- **A decision log**: every major decision records who decided, what, why, and what was rejected. Cut features stay recorded with their reason, so they are not re-pitched blindly.
- **Validation by play, not by writing**: a feature is not "designed" because it is written well. It is validated only when someone who did not build it has played it.

For Eclipsia this matters more, not less, because the team is AI agents. Agents have no shared memory between sessions unless it is written down, dated, and findable. The GDD is the shared memory. Without it, every agent re-invents combat numbers, Briarford layout logic, and Elyra's identity — and consistency, Neonyne's hard rule, is lost.

**Rule of thumb:** if a decision would cost more than an hour to redo if two agents guessed differently, write it in the GDD/feature spec before building. If it is cheap and reversible, prototype it and write down the result.

---

## 2. Studio phases

Big studios (AAA and large AA) use roughly the same phase names, borrowed from film. Definitions vary by studio/publisher — there is no industry standards body — so every project must publish its own exit criteria for each phase and hold to them. The pattern below is the common one.

| Phase | Core question | Main output | Exit gate (must be true to leave) |
|---|---|---|---|
| **Concept** | Is this idea worth prototyping? | One-pager / pitch deck (5–20 slides), pillars draft, reference games, audience, platform | Director/publisher greenlight to prototype; concept question written in one sentence |
| **Preproduction** | Can we build this, at what quality, for what cost? | GDD, greybox prototypes, art direction proof, technical proof, production plan, vertical slice | Core loop validated by external playtest; vertical slice at near-final quality; scope/schedule/team size estimated from slice data |
| **Production** | Build all the content to the slice's quality bar | Content in waves, weekly/bi-weekly playable builds, feature specs per system | All planned systems implemented (→ Alpha) |
| **Alpha** | Is it feature-complete and playable start to finish? | Full game playable, placeholder content allowed, bugs expected | Every major system present and connected end-to-end; no new features after this point without a formal change |
| **Beta** | Is it content-complete and stable? | All levels/characters/items/story in, focus shifts to bug fixing, balance, performance, polish | Content locked; only fixes/tuning/polish; known crashers under an agreed count |
| **Gold / Release candidate** | Would we ship this exact build? | Release candidate builds, QA sign-off, store/certification assets | Zero blocker bugs; final QA approval; signed off for distribution |
| **Launch + Live** | What do real players do? | Release, telemetry, patches, DLC/live ops if planned | — |

### 2.1 Concept (days to a few weeks in a big studio; hours–days for Eclipsia)

- One-line pitch: genre + player verb + goal + twist. Example shape: "[Genre] where you [verb] to [goal], but [twist]."
- Player fantasy in the player's words ("I am…"), not a feature list.
- 3–5 design pillars (see §5), each with what it *rules out*.
- Audience, platforms, session length, 2–3 reference games (and how Eclipsia differs).
- The **concept question**: the one thing the proof-of-concept must answer. For Eclipsia, a candidate shape is: *"Does switching crystal-shard forms mid-fight (Dual Blades/Sword/Scythe) feel fast and readable in locked isometric view on a phone touchscreen?"* — to be confirmed by Neonyne, not assumed here.
- Explicit non-goals / "not doing" list. This is often the most useful line on the page.

Do not write lore, level lists, or skill tables in concept. If the concept question fails, all of that is waste.

### 2.2 Preproduction (the most important phase, and the one most often skipped)

Preproduction is where the most important design decisions are made and where scope, art direction, technical requirements, schedule and team size are established. A small senior team does this; the full production team is **not** hired/assigned until preproduction proves the game.

Typical preproduction work, in order:

1. **Paper / greybox prototype of the core loop** — programmer art, no story, no menus, no music. One question only: is the loop fun / readable / controllable?
2. **Prototype each risky system separately** (combat feel, camera, touch controls, streaming, save) — one question per prototype, ugly on purpose, timeboxed.
3. **Art direction proof** — one character, one environment corner, one enemy, at final quality, in engine, in the real camera. Not concept art alone.
4. **Technical proof** — engine (Godot/Blazium), target devices (Android mobile-only (no desktop)), frame-rate target on minimum-spec hardware, asset pipeline, build pipeline that produces an installable build someone else can run.
5. **GDD v1 + feature specs for core systems** + content inventory with counts (how many regions, chapters, enemy types, skills — numbers, not adjectives).
6. **Vertical slice** (see §8) — the end of preproduction.
7. **Production plan re-estimated from slice data** — how long did 5–10 finished minutes actually take? Multiply honestly. This number, not the pre-slice guess, is the schedule.

**Preproduction exit deliverables:** GDD (signed off), greybox→slice build, production plan. If any one is missing, production is guessing.

### 2.3 Production

- Content is built in waves against the vertical slice as the quality template ("slice is the ruler, production copies it").
- Work is organised in sprints (typically 1–3 weeks) inside milestones. Each sprint ends with a playable build, not a status report.
- Weekly internal builds; regular playtests (see §9); design reviews (see §10).
- Producer/coordinator tracks scope ruthlessly. Cuts happen on a schedule (e.g. monthly scope review), not in a panic at the end.
- New ideas go to an idea log / backlog and are judged against pillars. They do not enter production directly.

### 2.4 Alpha → Beta → Gold

- **Alpha = feature complete.** Playable start to finish, all systems present and connected, placeholder content allowed, many bugs. New features are discouraged/forbidden after alpha; adding one re-opens estimation.
- **Beta = content complete.** Every level, character, weapon/form, quest that will ship exists in the build. Work is bug fixing, balancing, performance, polish, localisation, accessibility. Outside players are often invited here (closed beta).
- **Code/content freeze → release candidates.** Only essential fixes allowed, to avoid introducing new problems late.
- **Gold (gold master)** = the build approved as final for distribution/store submission, with QA sign-off, store assets, icons, descriptions, and platform requirements met. The term is a holdover from disc manufacturing; digitally it means "locked."

The two transitions that slip most often are alpha→beta and beta→gold, usually because "feature complete" and "content complete" were never defined in binary, checkable terms.

---

## 3. How big studios actually organise design docs

| Tier | Document | Length | Audience | Update rule |
|---|---|---|---|---|
| 1 | **One-pager** (pitch, pillars, core loop, audience, platform, USP, non-goals) | 1 page | Everyone, incl. director/publisher | Always current; dated |
| 2 | **Core GDD** (vision, systems overview, world/story structure, art/audio direction, tech constraints, scope counts, milestones, risks) | ~10–40 pages depending on scope | Leads, all disciplines | Living; change log with date + reason |
| 3 | **Feature / system specs** (one per system: combat, dash, auto-aim, sanctuary/save, dialogue, inventory…) | 1 page to a few pages each | The people building that feature + QA | Updated when the feature changes; hypothesis → result recorded |
| 4 | **Content specs** (level/quest/enemy/character sheets, dialogue tables, balance tables) | Tables, not prose | Content builders, localisation, QA | Data-driven; versioned with the build |
| 5 | **Decision log + cut list** | Running list | Everyone, future team | Append-only; never delete a cut reason |

Key habits:

- **Living wiki, not static file.** Each feature has its own page/card. A GDD without a date and owner goes stale quietly.
- **Intent vs implementation.** Write design intent ("combat rewards timing and positioning over raw stats") in the GDD; write implementation numbers ("dash i-frames: X ms at 60 fps") in the feature spec / balance table, where they can change without rewriting the vision.
- **Counts beat adjectives.** "5 regions, 12 chapters, 3 weapon forms × (3 skills + 1 ultimate)" is checkable. "A rich, varied world with deep combat" is not.
- **Diagrams carry the page.** Core loop flowchart, screen flow, level map, resource-flow diagram. A page that is all text is often a sign the idea is not clear yet (Stone Librande's one-page designs argument).
- **Mark unknowns explicitly** (e.g. `[O]` = open question) so they can be found and closed, instead of being silently assumed differently by different people/agents.

---

## 4. GDD structure template (copy-ready)

Copy this into a new GDD or use it to audit the existing Eclipsia docs. Leave a heading with `[O]` rather than deleting it — an empty heading is information.

```markdown
# [GAME] — Game Design Document
Owner: [name/role] | Version: [x.y] | Last updated: [YYYY-MM-DD] | Status: Concept / Preproduction / Production
[O] = open question, not yet decided

## 0. One-pager (must fit one page)
- Pitch (one sentence): 
- Player fantasy (one sentence, player's words):
- Genre / subgenre:
- Platforms / engine / performance target:
- Audience (who, what they already play):
- Session length:
- Reference games (2-3) + how we differ:
- USP (why this game, not another):
- Non-goals / Not doing:

## 1. Design pillars (3-5, see §5)
| # | Pillar (experience, not feature) | What it rules out | Example feature that serves it | Example idea it would cut |
|---|---|---|---|---|

## 2. Core loop (see §6)
- 30-second loop (verbs with arrows):
- 5-minute loop:
- Session loop:
- Long-term / chapter loop:
- Flowchart/diagram link:
- Win / lose / fail state + what happens next (respawn, save):

## 3. Player verbs, controls, camera
- Verbs (5-8 max): move / dash / attack / skill / ultimate / interact / ...
- Controls (touch only — mobile-only Android; editor keyboard/mouse is debug, not a target):
- Camera rules (locked isometric: angle, follow, zoom, occlusion, clipping):
- Accessibility planned from day one:

## 4. Systems overview
| System | One-line rule | Key interactions | Design risk | Spec link | Status (idea/prototype/validated/cut) |
|---|---|---|---|---|---|
<!-- combat, form-switching, dash, auto-aim, progression, economy, sanctuary/save, dialogue/quests, enemy AI, ... -->

## 5. World, story, characters (summary only; detail in narrative wiki)
- Setting, tone, themes:
- Story structure (acts/chapters, main quest chain):
- Regions/zones (count + one line each):
- Main characters (one line + link to character page):
- Dialogue format (text only?), localisation plan:

## 6. Level / content structure
- World structure (open / hub / mission / chapter):
- Content inventory WITH COUNTS: regions, chapters, quests, enemy types, bosses, skills, items, hours:
- Pacing: early / mid / late game, difficulty curve intent:
- Tutorial / onboarding (first 30s, first 5 min, first session):

## 7. Progression & balance (tables, not prose)
- What the player earns / spends / unlocks:
- Resource flows (source -> sink table):
- Power curve intent (linear/tiered/...):
- Balance tables link; simulation/tuning method:

## 8. Art & audio direction
- Art style (3 words + reference board link):
- Readability rules (silhouette, contrast, colour language):
- Animation rules:
- Music/SFX direction, feedback hierarchy:
- UI/UX: screen list + flow diagram, HUD (what is always visible):

## 9. Technical constraints
- Engine/version, target devices, min spec, fps target:
- Pipelines (art, level, dialogue, build):
- Save system, offline/online, backend (or none):
- Performance budgets: quote only the BOUNDARIES authoritative perf table
  (draws ≤120/>150/>300, tris ≤250k, primitives ≤750k; owners 52/41/29/08) —
  never a second budget table in a GDD/spec:

## 10. Scope & production plan
- Launch scope vs later scope (two columns, one line per feature):
- Milestones with exit criteria (concept / slice / alpha / beta / gold):
- Team/roles, who owns what:
- Risks (top 5) + mitigation:
- Open questions the prototype/slice must answer:

## 11. Playtest & success measures
- Playtest plan link (questions, cadence):
- What counts as success at each milestone:

## 12. Change log
| Date | Change | Reason | Decided by |
|---|---|---|
```

---

## 5. Design pillars

Pillars are **short statements of the experience the game must deliver**, used as a filter for every idea. They are feelings/principles, not features: "tense and claustrophobic" is a pillar; "has a flashlight" is a feature that might serve it.

How studios write good pillars:

- **3 to 5 maximum.** More than five and nothing is a priority.
- Each pillar states **what it rules out**, so it can say no. Test: name a plausible feature the pillar would cut. If you cannot, the pillar is decoration.
- Pillars are **frozen at concept/preproduction sign-off** in large studios and change rarely, in the open. Retire a pillar rather than silently rewriting it; features that served only that pillar must be re-linked or cut.
- Every feature must serve **at least one active pillar**. A feature linked to no pillar is the first question at design review.
- Every pillar needs at least one must/should feature delivering it, or the game does not deliver the pillar.
- When pillars conflict, state in advance **which one wins**.

Useful pillar-writing frames (pick one, do not mix all):

- **Goal / Main interaction / Tension** (one sentence each).
- **Theme / Experience goal / Core loop / Innovation**.
- **MDA aesthetics first**: pick the felt experience (Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, Submission), then work backwards to mechanics. Designers work Mechanics→Dynamics→Aesthetics; players experience it in reverse.

### Eclipsia pillar candidates (for Neonyne to approve/edit — not canon until approved)

Drafted only from the context given for this file, as an example of the format:

| # | Pillar (experience) | Rules out | Serves it | Would cut |
|---|---|---|---|---|
| 1 | **Shards become weapons in your hands** — fast, readable form-switching combat is the fantasy | Slow menu-based weapon swapping; solid standalone weapons that hide the shards | Dual Blades/Sword/Scythe assembly animation, dash, soft auto-aim | A crafting system for separate physical swords |
| 2 | **A dark story you walk through** — Briarford and the 5 regions feel lived-in and mournful, not like arenas | Empty open space, repetitive grid towns, lore only in menus | Chapter quest chain, sanctuary rhythm, distinct regional architecture | Procedurally generated filler quests with no story |
| 3 | **Readable and beautiful on a phone** (mobile-only) — locked isometric clarity at a glance | Tiny text, low-contrast enemies blending into ground, camera fighting the player | Strong silhouettes, contrast, touch-first HUD | Dense PC-only UI panels |
| 4 | **Power costs Elyra** — ultimates and crystal progression carry a price (per existing canon direction) | Free power with no trade-off; grind with no new choices | Ultimate self-cost, crystal progression choices | Pure stat-grind gear treadmill |

If Neonyne changes a pillar, record it in the change log and re-check every feature linked to it.

---

## 6. Core loop

The core loop is **the smallest chain of verbs the player repeats**, written with arrows. If you cannot write the verb loop, you do not have a game yet. If the core loop is not fun/readable in ~60 seconds with placeholder art, polish will not save it — prototype this first, always.

Studios describe **nested loops**:

| Scale | Question | Eclipsia example shape (to validate, not canon) |
|---|---|---|
| Seconds | Input → feedback | Move → dash → shard strike → hit feedback |
| Minutes | Challenge → reward | Fight pack → switch form for the situation → skill/ultimate → clear area |
| Session (20–60 min) | Goal → progress | Explore Briarford outskirts → quest beat → sanctuary (save/heal/story) → new area/enemy |
| Chapter / long-term | Growth → new choices | Chapter quest chain → crystal progression / new skill → harder region → story revelation |

Write each loop as verbs, then check:

- [ ] Last action feeds back into the first (it is a loop, not a list).
- [ ] Each mechanic has **rules + feedback + cost/trade-off** (what you can do, what happens when you do it, what you give up).
- [ ] Fail state is defined and fair: player understands why they died and what to try next; respawn/save point is clear.
- [ ] The loop works on phone touch (the only target input) — editor keyboard/mouse proves nothing.
- [ ] A stranger can do the loop without being told, after the onboarding you actually plan to ship.

---

## 7. Feature spec template (one page per feature)

Big studios do not put every detail in the core GDD. Each feature/system gets a one-pager that moves through states: **Idea → One pager → In review → In prototype → Result in → Validated**, with **Cut** as an honest ending. A feature is validated only by play.

```markdown
# Feature: [name]
Owner: [role/agent] | Status: Idea/One-pager/In-review/In-prototype/Result-in/Validated/Cut
Pillar(s) served: [numbers] | Priority: Must/Should/Could/Won't (MoSCoW) | Core? [yes/no]
Last updated: [date]

## What the player does (verbs, from player's point of view)
## Why it serves its pillar(s) (one or two lines)
## Hypothesis (why it will be fun/needed, as a testable guess)
## Sketch / diagram (map, screen layout, loop arrows — the diagram carries the page)
## Rules (exact behaviour, numbers in a table)
| Parameter | Value | Notes |
|---|---|---|
## Controls / UI / feedback (input, HUD, VFX, SFX, haptics)
## Edge cases (what happens when: interrupted, spammed, used on slope/edge,
   during dialogue, at 0 HP, with no target, on touch...)
## Interactions with other systems (combat, save, progression, story gating)
## Content needed (assets, animations, sounds, text — with counts)
## Prototype test (smallest build that tests the hypothesis; one question)
## Pass criteria (binary, a stranger could mark pass/fail)
## Result (what players actually did/felt, date, build version) — required before Validated
## Review note (who decided what and why; if cut, why it died)
## Open questions [O]
```

Worked mini-example (format only; numbers are placeholders to be tuned):

```markdown
# Feature: Dash
Pillars: 1 (shard combat), 3 (readable on phone) | Must | Core: yes
Player does: taps dash / presses key, Elyra bursts in move/facing direction,
  shards trail behind her.
Hypothesis: dash makes isometric combat feel fast and lets players escape
  telegraphed attacks without a block button.
Rules: distance [O] m, duration [O] ms, cooldown [O] ms, i-frames [O] ms,
  cancels: basic attack yes / skill [O] / ultimate no.
Edge cases: dash into wall (slide/stop?), dash off ledge, dash during
  form-switch, double-tap on touch must not trigger by accident.
Pass: new player dodges the Briarford brute's telegraphed slam within
  3 attempts without being told dash cancels it.
Result: [empty until playtested — cannot be Validated without this]
```

Same template applies to: form-switching, each skill/ultimate (12 specs: 3 forms × 3 skills + 3 ultimates), soft auto-aim, sanctuary/save, dialogue/quest, enemy types, boss, map/fast-travel, settings/accessibility.

---

## 8. Vertical slice criteria

A vertical slice is **a short piece of the game built to near-final quality through every layer** — input, movement/combat, level, art, animation, audio, UI, save/pause, and an installable build that runs on a machine/device that is not the developer's. It is not a marketing demo and not a horizontal slice (all areas greyboxed, nothing finished).

- **Content narrow, quality deep.** Cut by removing instances (one area, few enemy types), never by removing layers.
- Typical size: ~3–10 minutes for a small team (long enough to show the loop twice); larger narrative games may use 15–30 minutes. Pick duration first, derive content from it.
- It has two jobs: **quality bar** (later content copies it) and **budget ruler** (actual time taken recalibrates the whole schedule).
- Do not start a slice until the core loop has passed greybox playtesting. Spending slice budget on unvalidated fun is the most expensive mistake.
- A prototype asks *"is this fun?"*; a vertical slice asks *"can this team build the whole game at this quality, and what does content cost?"*

### 8.1 Layer test (Eclipsia slice = Briarford, Chapter 1 opening)

| Layer | In slice? | Eclipsia slice definition |
|---|---|---|
| Input & controls | Yes, final | Touch only (mobile-only); dash, form-switch, skills reachable without claw grip |
| Core verbs | Yes, all | Move, dash, basic attack, form-switch, at least 1 skill per form + 1 ultimate shown, interact, sanctuary use |
| Camera | Yes, final | Locked isometric follow, no clipping through buildings, enemies readable at phone size |
| Content breadth | No — one instance each | One Briarford area/quest chain, 2 enemy types + at most 1 mini-boss/brute, one sanctuary |
| Art quality | Yes, for slice content only | Elyra final-quality in slice, slice enemies/environment final style/lighting/VFX; nothing greyboxed that the player can see |
| Audio | Yes, minimum viable set | Core combat/UI SFX, 1 music loop, 1 ambience bed |
| UI | Yes, real | HUD (HP, form, skill cooldowns), pause, dialogue box for one conversation; main menu may be a simple start button |
| Save/progression | Mechanism, not content | Sanctuary checkpoint that actually saves and reloads; death → return to sanctuary |
| Build pipeline | Yes, non-negotiable | Installable Android build (no desktop build), installed/run by someone other than the builder, version number on screen |
| Options/credits/localisation | No (unless a pillar) | Later milestone; keep strings in a table from the start |

Explicitly **not** in the slice (write this list down): other 4 regions, chapters 2–12 content, full skill trees, inventory depth, cutscenes, settings breadth.

### 8.2 Binary exit criteria (5–12, no more)

Vague criteria ("combat feels good", "performance acceptable") are how slices slip for a month. Rewrite each until a stranger can mark pass/fail:

- [ ] A new player installs the build, starts, and finishes the slice quest chain without developer help.
- [ ] A new player defeats the slice brute/mini-boss within 3 attempts, having discovered dash/form-switch from the game itself.
- [ ] Frame rate holds the agreed target (state the number and device) through the full slice path, measured twice on target hardware — not only in the editor.
- [ ] Death returns Elyra to the sanctuary with correct state; closing and reopening the game reloads that save.
- [ ] Every visible asset in the slice is final-style (no placeholder/greybox visible to the player).
- [ ] 5 outside players play it; results recorded (finished? understood goal/controls? would keep playing — why/why not?).
- [ ] Actual time/cost to make the slice is recorded and the full production estimate is recalculated from it.
- [ ] Slice review held with a decision recorded: **build this game / change the design / stop** — with reasoning in the decision log.

Freeze the slice spec once agreed. New ideas during the slice go to the idea log, not into the milestone ("infinite slice" failure mode). Keep the final integration/hardening period sacred: no new features, only build/install/fix/playtest.

---

## 9. Playtest loop

Playtesting is not asking "was it fun?" and it is not QA. **QA checks the game works as built; playtesting checks what was built works for players.**

Ground rules used by studios:

1. **Hypothesis/question before people.** One narrow question per round, written down with what a pass looks like, before recruiting. E.g. "Can a new player finish the Briarford opening without asking for help?" not "is it fun?"
2. **Watch behaviour, not opinions.** What players do is evidence; what they say is context. If they say the tutorial was clear after being stuck for two minutes, behaviour wins.
3. **Small and frequent.** ~5 testers per round surfaces most qualitative problems for one audience segment; several small rounds across versions beat one large round, because each round tests your fixes. Quantitative claims (completion rates, averages) need far more people — below ~20, report counts ("3 of 5"), not percentages.
4. **Fresh eyes for onboarding.** Do not reuse the same testers for first-time questions. The team cannot un-know the game; internal passes are sanity checks, not playtests.
5. **Facilitator does not help, hint, or react.** Same short intro for everyone: we are testing the game, not you; I will not help. Ask them to think aloud. Record with consent.
6. **Fix the biggest problem, then retest.** Triage by evidence: how many hit it, how badly it blocked them, does it break a pillar?

Loop: **hypothesis → recruit target players → script/tasks → observe (timecoded notes: time, behaviour, verbatim, stuck/misunderstanding/emotion) → triage → fix → regression retest.**

Cadence by phase:

| Phase | Playtest question shape |
|---|---|
| Greybox prototype | Does the core action feel good? Do players want to do it again? |
| Vertical slice | Do players understand goal, controls, main systems without help? |
| Production / alpha | Pacing, difficulty spikes/drag, where do players die/quit/get lost? |
| Beta | Stability, balance, onboarding at scale, accessibility |

For Eclipsia: Neonyne playtesting on the target phone is a director verdict gate (feel, readability, identity), but it does not replace fresh-eye testers for onboarding — Neonyne already knows the game. Agent-run automated tests, screenshots, and simulated players are supplements/leads, never a substitute for a human playing the build. Label every result PASS / FAIL / NOT RUN honestly; never present internal checks as playtest proof.

Playtest note template:

```markdown
# Playtest [date] — build [version] — question: [one question]
Pass looks like: [observable criterion]
Testers: [n, profile, fresh/repeat] | Device: [named Android phone]
| Time | Tester | Behaviour observed | Verbatim | Type (stuck/misunderstood/emotion/question) |
|---|---|---|---|---|
Findings (by evidence count): 1... 2... 3...
Decisions: fix / adjust / cut / retest — owner + date
```

---

## 10. Design reviews & decision process

- **Weekly design review** (in production; per cycle for an agent team): go through the review queue — new one-pagers and prototype results. For each feature the lead/director decides: **prototype it / rework / cut it / mark validated**, with a review note (who, what, why).
- First question for any feature: **which pillar does it serve?** No pillar → rework or cut.
- Review checklist before any major change:
  - [ ] Aligned with pillars? Core loop clearer or more complicated?
  - [ ] Learning cost + production cost worth it? What gets cut to pay for it?
  - [ ] Balance/economy knock-on effects assessed? Tables updated?
  - [ ] Edge cases and interactions with other systems written?
  - [ ] Player validation plan: who, when, how, pass criteria?
  - [ ] Scope counts updated (content inventory still true)?
- **One decision-maker per area.** Committees produce averaged design. For Eclipsia: Neonyne decides identity/canon/publish/spend and feel verdicts; the coordinator/design lead decides within pillars and records it; makers never self-QC their own work as final.

---

## 11. Checklists

### 11.1 Concept exit
- [ ] One-pager current and dated; pitch, fantasy, audience, platforms, references
- [ ] 3–5 pillars, each with "rules out"; conflict priority stated
- [ ] Concept question in one sentence; non-goals list written
- [ ] Director greenlight recorded

### 11.2 Preproduction exit
- [ ] Core loop greybox validated by outside players (result recorded)
- [ ] Risky systems prototyped (camera, touch controls, combat, save, streaming/perf)
- [ ] Art direction proof in engine, in real camera, on target device
- [ ] GDD v1 + core feature specs + content inventory with counts
- [ ] Vertical slice passes binary exit criteria (§8.2)
- [ ] Production plan/schedule recalculated from slice actuals; risks listed

### 11.3 Feature ready to build
- [ ] One-pager fits one screen/page; pillar link; MoSCoW priority
- [ ] Hypothesis + prototype test + binary pass criteria
- [ ] Rules table, edge cases, system interactions, content counts
- [ ] Reviewed: prototype / rework / cut decision recorded

### 11.4 Feature validated / done
- [ ] Played by someone who did not build it; result recorded with build version
- [ ] Pass criteria met or design changed and retested
- [ ] Balance tables, GDD, and content counts updated
- [ ] Independent QC (not the maker) signed off; screenshots/build proof captured internally

### 11.5 Alpha / Beta / Gold
- [ ] Alpha: feature-complete, playable start→finish, systems connected
- [ ] Beta: content-complete, feature/content locked, bug/balance/perf focus
- [ ] Freeze: only essential fixes; release candidates built and tested
- [ ] Gold: zero blockers, QA sign-off, store/platform assets ready, director approval to publish

### 11.6 GDD health (monthly / per milestone)
- [ ] One-pager and pillars still true? Dated within this milestone?
- [ ] Every live feature serves a pillar; cut list has reasons
- [ ] Narrative in wiki structure, balance in tables — not mixed prose
- [ ] Open questions `[O]` reviewed: closed, or owned with a date
- [ ] Change log up to date; no decision living only in chat/memory

---

## 12. Pitfalls

| Pitfall | What it looks like | Antidote |
|---|---|---|
| **The 200-page fiction** | Beautiful GDD written before any prototype, treated as settled truth | Document what you have reason to believe; mark hypotheses; update after playtests |
| **Nobody reads it** | GDD goes stale in a month; features creep because nothing says no | One-pager + one page per feature; pillars as filter; weekly review |
| **Feature / scope creep** | "Just one more feature" repeatedly; no counts, no non-goals | MoSCoW, launch-vs-later columns, content counts, cut to pay for adds |
| **Horizontal slice** | All 5 regions greyboxed, nothing finished; proves size, not quality | Vertical slice: narrow content, deep quality, every layer |
| **Infinite slice** | Every review adds a criterion; slice never finishes | Freeze spec; new ideas to idea log; sacred hardening period |
| **Slice proves nothing** | Slice demos the parts you were already confident about | Point the slice at the biggest unknown (for Eclipsia: touch shard combat readability) |
| **Publisher/demo slice** | Built to impress a meeting/screenshot, not to be played | Honest playable build first, capture second; stranger installs and plays it |
| **Vague done** | "Combat feels good", "nearly done" meaning 3 different things | Binary exit criteria a stranger can mark pass/fail |
| **Playtesting opinions** | Asking friends "was it fun?", helping testers, reusing testers for onboarding | One question, fresh target players, silent observation, behaviour over words |
| **Designing in prose** | Balance/lore/dialogue all in paragraphs; numbers unfindable | Balance = tables/diagrams; dialogue = localisation tables; narrative = wiki |
| **No decision trace** | Same idea re-pitched monthly; nobody knows why combat works this way | Decision log + cut list with reasons, append-only |
| **Skipping preproduction** | Full content production before loop/art/tech are proven; expensive rework | Small prepro team, prototypes, slice, then scale content |
| **Alpha/beta drift** | New features in beta; content added after "lock" | Publish phase exit criteria; formal change process after alpha |
| **Placeholder = final confusion** | Greybox/candidate shown or counted as finished | Label every asset/feature: placeholder / candidate / validated / final (independent QC) |

---

## 13. Scaling down for Neonyne + AI agent team

Big-studio process assumes departments, a publisher, and money burning per month. Eclipsia has one director who does not code, AI agents who do, and no publisher gate. Keep the discipline, shrink the ceremony:

**Keep exactly as studios do:**
- One-pager, pillars with "rules out", core loop in verbs, non-goals.
- One page per feature with hypothesis → prototype → result → validated/cut.
- Vertical slice before mass content (Briarford Chapter 1 slice before regions 2–5 / chapters 2–12 content).
- Binary exit criteria, decision log, cut list, change log with dates.
- Playtest loop with fresh eyes; behaviour over opinions; PASS/FAIL/NOT RUN honesty.
- Independent QC: the agent that made a thing never marks it final.

**Shrink:**
- GDD core to ~10–20 pages equivalent in markdown; feature specs are the real depth. Markdown in the repo is the wiki — versioned, diffable, agent-readable. No Confluence/Notion needed.
- Design review = coordinator review per work cycle, one digest to Neonyne, not per-agent spam. Neonyne is asked only for gates: identity/canon, publish/send/spend, listening/device/feel verdicts, resume-after-stop.
- Milestones are chapter-shaped: Concept → Briarford slice → Chapter 1 alpha (feature-complete Ch1) → Chapter 1 beta (content-complete Ch1) → Chapter 1 gold-candidate build for Neonyne's device verdict. Repeat the alpha/beta pattern per chapter/region wave; do not build all 12 chapters horizontally.
- Estimates from slice actuals: record how many agent-cycles a finished Briarford area/quest/enemy actually took, then forecast the next area from that, not from optimism.

**Agent-specific rules:**
- Every agent brief names: pillar(s) served, feature spec link, pass criteria, what is out of scope, and what proof to return (build version, internal screenshot capture, test result). Agents return evidence, not adjectives.
- No agent invents canon, numbers, or identity details to fill a gap — mark `[O]`, propose options, or ask via the coordinator. Writers may revise story only within the agreed dark-fantasy vision, recorded in canon/docs and reported.
- Parallelise by disjoint scopes (one agent per feature/area/system) with a single integrator; parallel work on the same feature without a spec is how consistency dies.
- Screenshots/captures for internal visual QC are mandatory for visual work (real engine renderer); sending them to Neonyne follows Neonyne's current instruction, and mock/concept images are never presented as in-game proof.
- Because agents rotate, the docs *are* the team memory: if it is not in the GDD/spec/decision log, assume the next agent does not know it.
- Benchmark at least 3 reference games for substantial work, and record what was borrowed/rejected and why — in the feature spec, not in chat.

**Suggested Eclipsia document set (mapping studio tiers to existing docs, without overwriting them):**
1. One-pager (new, 1 page) — pitch, pillars, loop, non-goals.
2. Core GDD = existing handoff docs 00–07 + canon, audited against §4 template; gaps marked `[O]`.
3. Feature specs folder — one file per system/skill/enemy/quest type, using §7.
4. Content inventory table — 5 regions, 12 chapters, quests, enemies, skills, with counts and status.
5. Decision log + cut list — append-only.
6. Playtest log — one entry per round, using §9 template.
7. Slice spec — Briarford slice definition + binary criteria (§8), frozen once approved.

---

## 13A. Genre position: ARPG played, JRPG told (added 2026-12-27)

**Verdict [Proposal, canon-consistent]: Eclipsia is a JRPG story played
as an ARPG** — say "story-driven action RPG", never bare "ARPG"
(loot/build expectations) or "JRPG" (party/turn-based expectations).
Player promise: a complete dark-fantasy journey in your pocket —
master Elyra's living crystal shards, protect towns that remember
you, uncover why the gods fell, chapter by chapter, no gear grind.

| Take / adapt / reject | Rule |
|---|---|
| Take (JRPG) | Chapter spine: town/sanctuary → compact open region → ruin → boss → emotional turn; named heroine, fixed cast, forward momentum over plot volume |
| Take (ARPG) | Environment tells first (ruins, corruption, enemy placement before dialogue); visible world change after helping (CrossCode/Alabaster, Death's Door economy) |
| Adapt | Party → recurring ensemble (Nia/Maren/Selene/town casts: meals, sanctuary scenes, chapter companionship; no party AI/balance) |
| Adapt | Gear/loot → shard identity: forms/skills/ultimates visibly change silhouette, movement, tactics — "Elyra becomes…", not numbers up |
| Adapt | Hades reactive lines on death/boss loss/quest done, budget-capped; NieR/Xenoblade recontextualisation via places/memories, never mandatory replay |
| Reject | Diablo treadmill (random loot, affixes, endgame grind); classic JRPG friction (turn-based, random encounters, grinding, filler, text walls); pure-ARPG minimalism (silent Elyra, vibe-only bosses) |

Traps: open-world dilution of chapter urgency (soft gating, landmarks);
text-wall melodrama (emotion playable: protection, loss, food/rest,
town consequences); invisible progression (every chapter a visible
form/skill/world change); sanctuary as menu (reflection + reactions,
not punishment); scope (reuse regions transformed, not 12 continents).
Mobile session layers [Proposal]: 3–5 min fight/quest, 15–25 min
story beat, longer boss/chapter, instant resume. Gates GEN1–GEN3
(genre-expectation read, chapter visible-change audit, session-layer
playtest) **NOT RUN**. Storytelling craft itself: 13; foreshadowing
13 §10A; chapter load 62.



## 13B. Autonomous design workflow (added 2026-12-28)

Design-side verdict; loop mechanics owned by 39 §18, token caps 74.
**Automate production + verification, never direction/taste:** agents
execute bounded tickets against pillars/specs/binary criteria (§§5–8);
Neonyne keeps identity/canon, publish/spend, device/listening/feel
verdicts. Planner→executor→independent verifier; critics grounded in
executable gates (tests, bots, captures), not LLM opinion; simulated
play hunts measurable defects (stuck/exploit/unreachable), never judges
fun/story/readability or final balance. Missing canon/spec escalates —
agents never invent to fill gaps. Bounded repair rounds, checkpoint/
resume, hard token/time budgets with reserve gate, golden regression
suite. Reject autonomous creative director, taste-debate swarms,
self-play balancing. Gates AU1–AU5 (39 §18) **NOT RUN**.

## 13C. Vibe-coding B pilot — design side (Neonyne approved 2026-12-28)

Mechanics owned by 39 §19; this is the design intent only. **Vibe Spike**
= disposable design prototype judged by look/feel, never production
foundation. **Studio Production** = spec/pillars/binary criteria first
(§§5–8). Slice focus: Briarford wake → ford → first fight → sanctuary →
Alba meal → Second Bowl walked + device-proven before new production
scope without an offsetting cut; Neonyne-directed research/model work
and Neonyne override anytime (B pilot, not the C hard freeze).
Neonyne verdicts arrive as decision packets (39 §19.4 item 14): pic/
build, what changed, 2–3 options, recommendation, exact decision.
Gates VB1–VB5 (39 §19) **NOT RUN**; pilot reports after one cycle.

## 14. Sources

Full URLs as returned by web search/open during research for this file (2026-12-27). No signups, downloads, or spending were used.

- Game Design Document Template — structure, pillars, living wiki, narrative vs balance separation: https://gamedesign.guide/practice/practice/game-design-document-template
- Free Game Design Document Template — six sections, pillars as goal/interaction/tension: https://www.ihaveagameidea.com/game-design-document-template/
- Game design document template with example — vision/pillars/core loop/scope, preproduction short version: https://vaiz.com/blog/game-design-document
- Game design document: what to include, with a template — five areas, pillars as filter: https://katal.games/explore/game-design-document/
- How Are Video Games Made? — preproduction and milestone list (prototype → gold master): https://www.albany.edu/cehc/communications/how-are-video-games-made
- Unity Production Milestones — preproduction/vertical slice/alpha/beta/gold deliverables: https://pctechmag.com/2026/06/unity-production-milestones-what-each-stage-should-deliver/
- Development Milestone Terms: Alpha, Beta and Gold — no industry standard, common definitions: https://cwin-ok.work/glossary/development-milestone-terms-alpha-beta-and-gold/
- Practical Game Design: Production Schedule and Milestones — concept/preproduction/production/alpha/beta/gold phases: https://www.packtpub.com/en-ro/product/practical-game-design-9781787121799/chapter/introducing-the-game-production-process-1/section/production-schedule-and-milestones-ch01lvl1sec14
- Essential Game Production Glossary — vertical slice, prototype, preproduction, alpha/beta/gold exit checks: https://gamedevproducer.com/posts/game-production-glossary-terms-every-producer-should-know/
- Game Design Handbook (Ludo Atlas) — design process, nested core loops, pillars, MDA, design review checklist: https://huanmoovo.github.io/ludo-atlas/en/docs/fundamentals/game-design/
- Game design docs: how teams run it (Process Cookbook) — pillars, one-pager features, weekly design review, validated only by play: https://processcookbook.org/r/game-design-docs
- Game Development Studio Wiki — concept/prototype/preproduction/production/alpha-beta-polish phases: https://www.thriv.es/lab/blog/game-development-lets-start/
- One-Page Game Design Document — Stone Librande one-page designs, not-doing list: https://santoshicreation.in/learn/one-page-game-design-document
- Playtesting (Ludo Atlas) — hypothesis first, behaviour over opinions, small frequent rounds: https://huanmoovo.github.io/ludo-atlas/en/docs/pipelines/playtesting/
- How to Playtest Your Game — one question, fresh testers, watch first ask second: https://letsplaytest.com/guides/how-to-playtest-your-game
- Playtesting: How to Plan, Run and Use a Game Playtest — playtesting vs QA, planning around one question: https://mythstead.com/playtesting
- How and Why to Write a Great Game Design Document — living document, intent vs implementation, scope control, over-documenting before prototype: https://www.swaatgamer.com/how-and-why-to-write-a-great-game-design-document-daddbde70ffdbbf4774b
- Vertical Slice (Ludo Atlas) — quality bar + budget ruler, when to do/hold off: https://huanmoovo.github.io/ludo-atlas/en/playbooks/vertical-slice/
- The Vertical Slice: Defining a Milestone Your Team Can Actually Finish — layer test, binary exit criteria, failure modes: https://gamedesignerx.com/blog/the-vertical-slice-defining-a-milestone-your-team-can-actually-finish
- Vertical Slice: What It Is, With Examples — prototype vs slice vs demo, what goes in: https://yuvalgg.com/game-development/what-is-a-vertical-slice
- What Is a Vertical Slice in Game Development? — prototype vs slice vs MVP criteria: https://www.capermint.com/knowledge-base/vertical-slice/

- ARPG/JRPG expansion (2026-12-27): https://questnewsroom.com/jrpg-vs-western-rpg-differences/ · https://plotgist.com/article/what-is-an-action-rpg/ · https://screenrant.com/deaths-door-game-review · https://gamerant.com/hades-story-awards/
