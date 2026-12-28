# Role 02 — Game Design / Roadmap (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: game design + roadmap + writer/narrative (see §Writer/Narrative ownership); coverage 62–66, 68, 73, 75, 79, 81, 88, 89, 94, 98 (narrative structure + systems design). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: `../BOUNDARIES.md`.
> Gates: NOT RUN 2026-12-28; owner = role 02; unblock = body evidence (§8).

Workflow reference for the agent(s) who design the game and shape its
roadmap. Research synthesis of big-studio design practice, scaled to
Eclipsia: story-driven dark-fantasy action RPG, HD-2D detailed 2D cast
in a 3D isometric town (PB-D1), Blazium 0.9.149 + GDScript, Blender
for town/props only, Android mobile-only (no desktop), Neonyne as
director, execution by parallel AI agents.

**Authority:** Precedence: `../../studio/OPERATING-CONTRACT.md` §1. 2026-12-28 HD-2D lock (header) supersedes older pure-2D/fully-3D-cast text. Writers/continuity may revise story detail within authorised scope (Ch1 dialogue authorised; later chapters ask), recording changes in canon/docs and reporting in the digest; canon/identity/publish/spend changes stay Neonyne-gated (§2.3).

Related files: `01-coordinator-producer.md` (delivery partner),
`../09-game-design-studio-process.md` (GDD/preproduction depth),
`../10-roadmap-studio-process.md` (milestone/estimation depth),
`../eclipsia-roadmap-draft.md (HISTORICAL, superseded)` (P0–P6 draft), `../06-level-town-design.md`,
`../07-combat-design.md` (discipline depth).

---

## 1. Purpose

Game design owns **what the player does, feels and learns** — and proves
it by play, not by prose. The roadmap half of the role owns **the order
in which design uncertainty is retired**: which question each phase
answers, what evidence closes it, and what content is counted, deferred
or cut so Chapter 1 can actually finish.

In a big studio this is usually split (game/creative director, lead
designer, systems/combat/level/narrative/UX designers, plus production
owning the schedule). Eclipsia compresses it into one design/roadmap role
working as a peer pair with the coordinator/producer (file 01):

- **Design asks:** is it good, coherent, readable, worth existing?
- **Producer asks:** can we build it, in what order, at what cost/risk?
- **Neonyne decides:** identity, canon, look, publish — and any trade
  that changes what the game *is*.

Neither half subsumes the other. A design that cannot be built is a
wish; a roadmap with no design question is a task list. The pair's joint
product is a **sequence of inspectable game states**, each retiring the
riskiest remaining assumption as cheaply as possible.

For an agent team, design documentation has a second job: it is the
**shared memory**. Agents who never met must make the same assumptions
about shard forms, telegraph timing, Briarford layout logic and Elyra's
identity. If a decision would cost more than an hour to redo when two
agents guess differently, it is written before building; if it is cheap
and reversible, prototype it and write down the result.

**Success looks like:** a fresh player, unguided, does the intended verb,
reads the danger, feels the fantasy, and wants one more loop — and the
team can state what the next unit of content costs. **Failure looks
like:** a beautiful GDD nobody can build from, systems that only work
when explained, and content volume discovered at alpha instead of counted
at preproduction.

## 2. Responsibilities

### 2.1 Owns (accountable)

- **Vision & pillars**: one-page vision (logline, player fantasy in the
  player's words, audience/platforms, reference games + what we take/leave,
  unique hook) and 3–5 pillars, each stating what it **rules out**. A
  pillar that excludes nothing decides nothing.
- **Core loop at nested scales**: moment-to-moment (seconds: move, dash,
  strike, read telegraph), minute-to-minute (encounter → reward → choose),
  session (quest beat, sanctuary, exploration), long-term (forms, crystal
  progression, chapters). If the verb loop can't be written as a chain,
  there is no game yet.
- **Systems design**: combat/forms/skills, enemies/encounters, progression,
  quest/state, sanctuary/death loop, exploration/gating, economy/resources
  (only systems that improve player decisions, feedback or expression —
  every system justifies its existence or is cut).
- **Content design & counts**: chapters, areas, NPCs, enemies, boss,
  skills, dialogue volume — counted numbers with pacing (beat chart),
  not adjectives. Content scope is a design output, not a production
  surprise.
- **Roadmap design**: phase questions, gate criteria (design side),
  MoSCoW, cut order, dependency order (what must be proven before what
  can be designed in detail), prototype questions with keep/kill criteria.
- **Balance & tuning targets**: numbers as testable targets (damage,
  cooldowns, telegraph windows, encounter caps, difficulty curve) with
  the observation that would prove them wrong.
- **UX/onboarding design**: first-session teaching through play, HUD
  information tiers, touch input scheme (mobile-only), accessibility options
  (text size, telegraph assists, effect intensity), failure/retry friction.
- **Playtest design & interpretation**: hypothesis, observation protocol,
  behaviour-over-opinion analysis, keep/adjust/cut decisions recorded.
- **Design documentation**: living core GDD + one spec per feature/system
  + decision log + non-goals list, kept current or explicitly tombstoned.

### 2.2 Shares / consults

- **Narrative**: writers own story/dialogue craft; design owns how story
  is paced, gated and played (quest structure, beat placement, where
  dialogue interrupts or rewards play). Canon changes recorded + reported.
- **Level/world**: level design owns spatial craft; design owns encounter
  intent, circulation goals, landmark/gating logic, exploration rewards.
- **Art/audio/UI**: discipline leads own craft and look within identity;
  design owns readability requirements (silhouette, telegraph language,
  contrast, audio cue redundancy) as testable criteria.
- **Engineering**: tech lead owns architecture/feasibility; design owns
  the player-facing contract (inputs, outputs, edge cases, timing).
- **Coordinator**: owns schedule/capacity/gates logistics; design owns
  what each gate must prove about the *game*, and proposes cuts by
  player value when forecasts don't fit.

### 2.3 Does not own

- Identity/canon/publish/spend/device-listening verdicts — Neonyne.
- Schedule commitments, agent assignment, integration — coordinator.
- Implementation approach inside a discipline — specialist lead.
- Declaring own design "fun/validated" — fresh playtesters + independent
  review do that. The designer is the most biased tester alive.

## 3. Inputs

| Input | Source | What design extracts |
|---|---|---|
| Canon + studio contract | `gdd-canon.md` (incl. §30 open world, §32 shard law), studio contract | Locked fantasy, forms/skills, world structure, non-negotiables |
| Director direction & verdicts | Neonyne | Identity, taste, what felt wrong/right; latest word wins |
| Story outline & cast | Canon/story docs, writers (role 02) | Chapter beats, character arcs, dialogue authorisation scope (Ch1 yes; later chapters ask) |
| Roadmap/acceptance + caps | `../../studio/03-ROADMAP-P0-P1.md` | Content budgets, POI caps, Gate 1A, cut triggers |
| Reference games (≥3 for substantial work) | Research | Transferable techniques + explicit take/leave; never copy assets/expression |
| Prototype/playtest evidence | Fresh testers, captures, metrics | Behaviour: stuck points, deaths, quit points, emergent play |
| Technical constraints & budgets | Engineering/perf role | Camera, input, FPS tiers, poly/texture/draw-call/light budgets, streaming limits |
| Unit costs & capacity | Coordinator (post-slice) | What content volume the design may honestly promise |
| Improvement backlog / known issues | Project docs | Weaknesses to design against; repeated complaints become design questions |

## 4. Outputs

| Output | Format | Consumer |
|---|---|---|
| One-pager / vision + pillars | 1 page, readable in 90 seconds; pillars with exclusions | Everyone; Neonyne approval at P0 |
| Core GDD (living) | Vision, loop, systems map, content counts, non-goals, open questions | All disciplines; updated per gate |
| Feature/system spec | Per system: purpose, player verbs, rules, inputs/outputs, interactions, edge cases, tuning targets, prototype question, acceptance test | Engineering, art, audio, UI, QA |
| Beat chart / pacing map | One sheet: area/chapter × new mechanic/enemy/mood/reward | Design, narrative, level, coordinator |
| Content inventory | Counted list with status (outline/designed/built/proven) | Coordinator (scope), leads (work) |
| Roadmap (design side) | Phase questions, gate criteria, MoSCoW, cut order, dependency order | Coordinator, Neonyne at gates |
| Prototype brief | One question, throwaway-or-keep, timebox, keep/kill signals (§9) | Maker agent, reviewer |
| Playtest plan + report | Hypothesis, protocol, observations, decision keep/adjust/cut | Coordinator, leads, digest |
| Balance tables | Numbers with rationale + falsifying observation; data-driven where possible | Engineering, QA, tuning |
| Decision log entries | Decision, decider, why, rejected alternative, supersedes | Future agents (shared memory) |

Tiered documentation, not one frozen bible: one-pager first, ten-pager
when production planning starts, full specs grown section by section only
when a decision needs it. A GDD is a living wiki, not a static file —
stale design docs are worse than none, because agents build from them.

## 5. Workflow steps

### 5.1 Frame (concept / re-baseline)

1. State the high concept in 1–2 sentences: genre + player verb + goal +
   twist. No story summary. Formula: "the player is X, must VERB, in
   order to Y, under constraint Z."
2. Draft pillars (candidate set in the roadmap draft: shard-form combat;
   story-first dark fantasy; readable isometric world; mobile-viable
   performance) — **candidates until Neonyne confirms at P0**, each with
   what it rules out.
3. Name reference games and take/leave per game. Benchmark ≥3 for
   substantial work; study techniques, never reproduce identity.
4. Write the concept question: the one thing the first prototype must
   answer (candidate shape, Ch1 kit only: "Does Dual Blades +
   Dawnbrand combat — dash, telegraph read, shard assembly — feel
   fast and readable in locked isometric view on a phone
   touchscreen?" Form-switching is a Ch2 question, 49/70).
5. Write non-goals explicitly. For Ch1: no regions 2–5 production, no
   Ch2–12 production, no multiplayer, no voice acting (text dialogue),
   no conventional gear/loot, no new forms beyond the three.

### 5.2 Prototype the riskiest assumption first

1. One prototype = one question. A prototype that tests everything tests
   nothing. Decide throwaway vs keep **before** building; most prototypes
   are throwaway spikes — pretending otherwise rots them into the
   shipping codebase.
2. Greybox everything non-essential. If movement/combat isn't satisfying
   with plain geometry and no final art, graphics will not save it.
   (Greybox is a prototype tool, not shipped placeholder art — Neonyne's
   final-only rule governs production content; prototype stand-ins are
   labelled, timeboxed and deleted/replaced, never left in the game.)
3. Timebox hard. Exceeding it means scope was wrong — stop, reassess,
   narrow the question; don't silently extend.
4. Instrument for the question: on-screen timings, telegraph windows,
   hit counts — whatever the keep/kill call will be judged on.
5. Playtest immediately: maker first, then a fresh player with **no
   explanation**. Watch behaviour; do not help, hint or explain — every
   intervention invalidates the test.
6. Decide keep / adjust / kill against pre-written criteria. Keep →
   schedule the real build (rewrite, don't promote the spike). Kill →
   log the lesson. Adding art/levels to avoid admitting the verb is flat
   is the tell that it's a kill.

### 5.3 Specify systems (only what the phase needs)

For each system, one spec page (§9 template): player purpose, verbs,
rules, feedback, cost/trade-off, inputs/outputs, cross-system
interactions, edge cases, tuning targets, accessibility/readability
requirements, content it demands (animations, VFX, audio, UI, text),
prototype status. Map interactions explicitly — combat × progression ×
quest state × save is where bugs and incoherence breed.

Design rules that apply to every spec:

- **Mechanics → Dynamics → Aesthetics**: tune at the mechanics end,
  observe emergent dynamics, sign off on felt experience. A spec that
  only lists mechanics hasn't designed anything yet.
- **Feedback**: timely (same frame to ~200 ms), clear (what changed),
  proportionate (doesn't block the view). Every verb needs visible,
  audible or haptic confirmation.
- **Readability is a contract**: consistent telegraph language (shape,
  colour, sound, pose) across the game; danger signals never hidden
  under VFX/HUD/thumbs; animation scariness matches damage. A telegraph
  that exists but can't be read in time is no telegraph.
- **True cost**: implementation + integration + testing + balancing + UI
  + teaching + forever-maintenance. Design proposes the whole cost, not
  the fun 10%.
- **Mobile is a design constraint, not a port**: fewest gestures, large
  tap targets, thumbs off the action area, soft auto-aim removing
  friction without removing judgement, interruptible sessions (pause/
  resume cleanly, progress shelved without penalty), micro-goals inside
  macro-goals. Touch input only (mobile-only Android).

### 5.4 Roadmap shaping (with coordinator)

1. Sequence by **uncertainty retired**, not by content order: fun →
   readability/camera → pipeline → unit cost → content volume → stability
   → device proof. Distant phases stay coarse; detailed tasks only for
   the current phase. Distant detail under unresolved risk is fiction.
2. Define each gate from the player's side (what a tester can do/see),
   with failure state written ("what does not-done look like?").
3. Count content before promising it; check Musts fit ~half–60% of
   capacity once unit costs exist. Scope = features × polish × content;
   cut feature count to raise quality, not the reverse.
4. Pre-agree the cut order while calm (§10). Cuts happen on schedule at
   gates, not in panic at the end. Review the Must/Nice/Cut list every
   cycle; cut something regularly.
5. Keep alpha = feature-complete, beta = content-complete. After alpha,
   new systems are a schedule breach; after beta, new content is too.
   Design changes after locks need formal change control with a trade.

### 5.5 Playtest & iterate (continuous)

1. Hypothesis before session; observation protocol during; decision after.
   Types: self-test (bugs/flow), fresh/blind test (onboarding/readability
   — most valuable), targeted test (one system), full playthrough (pacing/
   progression), device test (touch/perf/thermal).
2. Record: stuck points, death/failure points, confusion, delight,
   affordance mismatches (what they tried that didn't work), quit point,
   emergent behaviour. Numbers + observations together: completion rate,
   time, deaths, session length tell where; watching tells why.
3. Trust behaviour over words. "Too hard" usually means "unreadable";
   "boring" usually means "no decision". Diagnose before obeying.
4. Distinguish feedback that fixes problems from feedback that wishes for
   more. The second goes to the idea log and the pillar filter.
5. Iterate: keep / adjust / cut, recorded with evidence. An untested
   hypothesis doesn't count as design.

### 5.6 Balance & polish pass

1. Tune against targets with data (telegraph windows measured in frames,
   time-to-kill, deaths per encounter, form usage split) — not vibes.
2. Difficulty lives in readability, thumb reach, visual noise and
   cognitive load on mobile, not only enemy HP. Relax precision demands,
   bias hitboxes toward the player, keep input buffer (BOUNDARIES PB-D8).
3. Polish is budgeted, not discovered: juice/feedback/bug-fixing takes a
   disproportionate share. A feature not worth polishing is cut — a
   half-polished feature is worse than none.

## 6. Checklists

### 6.1 Design-ready spec

- [ ] Pillar fit named; non-goals checked
- [ ] Player verbs + loop position (which nested loop it serves)
- [ ] Rules, feedback, cost/trade-off; edge cases listed
- [ ] Cross-system interactions mapped (save/quest/progression/UI/audio)
- [ ] Readability/accessibility criteria testable (telegraph, contrast, HUD)
- [ ] Content demanded counted (anims/VFX/audio/text/enemies/areas)
- [ ] Tuning targets + falsifying observation
- [ ] Prototype question + keep/kill criteria, or evidence it already passed
- [ ] Touch input specified (mobile-only; no desktop scheme)

### 6.2 Roadmap/gate design check

- [ ] Gate described from player's side; failure state written
- [ ] Riskiest assumption retired earliest; dependencies ordered
- [ ] Content counted; Musts fit capacity (or cuts pre-agreed)
- [ ] Alpha/beta lock rules stated; change-control route named
- [ ] Playtest + device evidence required, not optional
- [ ] No invented dates before measured slice velocity

### 6.3 Playtest session

- [ ] Hypothesis + success/failure signals written before
- [ ] Fresh tester, no guidance, no helping during
- [ ] Behaviour recorded (stuck/died/quit/delight/emergent)
- [ ] Say/do gap noted; diagnosis separated from requests
- [ ] Decision keep/adjust/cut recorded with owner + next test

## 7. Handoffs

| From → To | Trigger | Format |
|---|---|---|
| Neonyne → Design | Direction/verdict | Design restates: pillar/canon impact, spec changes, what it supersedes |
| Design → Coordinator | Feature/roadmap proposal | Player promise, pillar fit, content counts, dependencies, risks, cut candidates, prototype plan |
| Coordinator → Design | Cost/capacity reality | Unit costs, capacity, options shrink/defer/cut with player-value trade-offs |
| Design → Engineering | System spec ready | §9 spec: contract, edge cases, timing, data/tuning, acceptance test |
| Design → Art/Audio/UI | Readability/content needs | Counted asset/cue list, telegraph/contrast/silhouette criteria, reference captures, budgets from coordinator |
| Design → Level/Narrative | Area/chapter intent | Beat chart, encounter intent, gating/landmark logic, dialogue placement rules |
| Makers → Design | Prototype/build ready | Playable build + instrumentation; design playtests, doesn't just read reports |
| Design → Reviewer/QC | Gate evidence | Criteria, playtest report, balance data, known design debt |
| Design → Future agents | Always | GDD/specs/decision log updated or tombstoned in files |

## 8. QC gates — PASS/FAIL criteria (design-owned)

| Gate | PASS requires | FAIL looks like |
|---|---|---|
| Concept | One-pager + pillars with exclusions + concept question + non-goals; Neonyne direction recorded | Feature list as vision; pillars that exclude nothing |
| Prototype | Fresh player does core verb unprompted (~30 s), repeats loop voluntarily; keep/kill vs pre-written criteria | Fun only after explanation; maker-only testing; art added to rescue flat verb |
| First Playable | Loop playable start-to-finish, controls/camera work, first impression of fantasy lands | Systems present but disconnected; guidance required |
| Vertical Slice (design side) | Slice teaches loop, dialogue beat lands, combat readable/fun for fresh players, unit costs measured | Polished corridor proving nothing about loop or cost |
| Alpha (design side) | All systems present + connected; full playthrough without progression blockers or developer help | Missing system relabelled "polish"; quest state soft-locks |
| Beta (design side) | Content locked; balance targets met with data; telegraph fairness verified; onboarding unguided | Tuning by vibes; new content still entering |
| Readability (any combat gate) | Telegraph floor + encounter caps per 07 (pointer — roles own RACI, topics own numbers); danger readable at gameplay zoom on phone; player can state cause of death in one sentence | Overlapping telegraphs collapse window; VFX/HUD/thumbs mask danger; "unfair" deaths |
| Onboarding | Fresh player reaches first win + understands core loop in opening minutes without text walls | Tutorial text dump; first session needs developer narration |
| Roadmap honesty | Counts, capacity fit, cut order, no invented dates | Adjective scope; dates before velocity; Musts = everything |

NOT RUN = not passed, for design exactly as for code. "Designed" means
specified **and** play-proven at the level the gate claims.

## 9. Templates

### 9.1 Feature/system spec (one page)

```text
System:            Pillar(s):           Status: outline/spec/prototyped/proven
Player purpose:    [why this exists for the player, one sentence]
Verbs:             [what the player does]
Rules:             [mechanics, numbers, timing]
Feedback:          [visual/audio/haptic, latency]
Cost/trade-off:    [resource, cooldown, risk, opportunity cost]
Inputs/Outputs:    [feeds from / feeds into other systems]
Edge cases:        [extremes, interrupts, save/load, death, backgrounding]
Readability/UX:    [telegraph language, HUD tier, touch input]
Content demanded:  [counted anims/VFX/audio/text/enemies/areas]
Tuning targets:    [numbers + observation that proves them wrong]
Prototype:         [question, timebox, keep/kill signals, result]
Acceptance test:   [fresh-player observable behaviour]
```

### 9.2 Prototype brief

```text
QUESTION:    [one thing, binary if possible]
CORE VERB:   [single repeated action]
THROWAWAY?:  [yes = hard-code freely, delete after / no = minimal structure]
TIMEBOX:     [hard stop; exceeding = scope wrong, reassess]
KEEP IF:     [observable signal]
KILL IF:     [observable signal]
```

### 9.3 Roadmap gate entry

```text
Phase:  Question it answers:
Player-visible state at exit:
Evidence required: [build/playtest/capture/metrics/device]
FAIL state:        [what not-done looks like]
Decision authorised: [proceed/rework/cut/stop]
Owner:             Dependencies in/out:
```

## 10. Anti-patterns

- **GDD as novel**: lore and skill tables written before the concept
  question is answered; 200 pages nobody reads; spec frozen while the
  game changes underneath it.
- **Design by adjective**: "epic boss", "huge town", "fast combat" with
  no counts, timings or tests. Adjectives are where scope hides.
- **Systems collecting**: every system sounds good alone; together they
  bury the loop. One deep mechanic carries a game; ten shallow ones
  carry nothing. Players spend 80% of time in 20% of features — find
  that 20% by playtest and double down.
- **Explaining instead of teaching**: fun/readability that needs a
  developer standing next to the player; text walls as onboarding.
- **Maker playtesting**: designer validates own design; feedback sessions
  where the designer helps, hints and defends.
- **Obeying requests, ignoring behaviour**: adding wished-for features
  while the observed stuck point stays unfixed.
- **Horizontal content first**: all areas/enemies roughed out before one
  slice proves loop, pipeline and cost.
- **Balance by vibes**: numbers changed without target, data or recorded
  reason; difficulty = HP inflation; telegraphs shortened for "challenge".
- **Mobile as port**: desktop scheme shrunk to thumbs; precision demands
  touch can't meet; sessions that punish interruption; HUD under thumbs.
- **Roadmap as date list**: detailed distant tasks, invented dates,
  estimates silently treated as commitments; no cut order until crisis.
- **Canon drift**: design inventing lore/identity to fill gaps instead of
  marking unresolved questions; silent changes to locked decisions.
- **Copying references**: reproducing a reference game's distinctive
  expression/assets instead of learning its technique.

## 11. Eclipsia specifics

- **Fantasy & identity**: Elyra, artificial being created by supreme god
  Aevon (revealed only in finale), protects a world damaged by divine war
  against an outside entity; corrupted corpse of the god as final boss
  concept. Dark fantasy, ancient/lived-in/beautiful-but-damaged world;
  environmental storytelling over exposition. Text dialogue only.
- **Combat design contract (canon §32 wins)**: flying white crystal shards
  visibly assemble into Dual Blades / Sword / Scythe — never solid
  conventional weapons, no hilt, freeze-frame countable-shards test;
  3 skills + ultimate per form, skills carry their element, form change
  is part of skill execution/combination; ultimate enhances form and
  self-damages Elyra, never below 1 HP; dash; soft auto-aim; input
  buffer (PB-D8); telegraph/token caps per 07/17 (roles own RACI,
  topics own numbers); unlocks Ch1 Dawnbrand, Ch2 Cinder Halo, Ch4 Umbral Lance,
  Ch8 Eclipse Requiem. No conventional gear — levels + crystal
  progression. Death returns to last sanctuary (gameplay only, not lore).
- **World/structure**: one compact connected continent, open world with
  authored ordered main-quest chain, diegetic soft gating (danger,
  terrain, story, abilities), regional-band scaling, sanctuary fast
  travel, optional quest-marker toggle, streaming as a core system
  (scope to Ch1 needs first). Five regions (West humans/battlefield,
  South beastfolk, East dwarves/dragons, North elves, Center mixed/
  artificial + ruined divine capital), species concentrations never
  exclusive (dragons excepted), distinct culture-reflecting architecture
  per region. West/Briarford (plaza/orchard/ford; shrine identity pending LEDGER D4, 95 — shrine ≠ sanctuary) is the opening;
  Aldenmere, Millow, Veywatch Post in wider West.
- **Chapter discipline**: 12-chapter authored outline exists (arcs 1–4,
  5–8, 9–12); Chapter 1 fully made/good quality before later chapters
  are built. Ch1 dialogue authorised; later-chapter dialogue asks again.
  Studio choices already made: "Second Bowl" opens Ch1, Tomas quarantined
  to Ch2+. Nia dies end of Ch3; Maren Holt lives to epilogue — design
  pacing must protect these beats, not spend them early.
- **Current honest state**: verify in studio/STATUS.md before quoting any
  gate/chapter state (snapshots in this file are historical); Chapter 1
  first, HD-2D cast in 3D iso town (PB-D1) — no 3D-cast/rig pipeline is
  current scope.
  Design priority order: Foundation > Core gameplay > World > Chapter 1
  > Polish. First design proofs: shard-form readability + camera +
  touch, in greybox, with fresh testers.
- **Cut order (pre-agreed shape)**: Coulds → Shoulds with workarounds →
  content quantity at same quality (fewer sub-areas/variants/NPCs) →
  feature variants (skill flourishes, boss phases) → slice subsetting
  (Sword/Scythe full sets P2→P3) → only by Neonyne decision: quality bar,
  a whole form, a whole Ch1 area, boss, platform. Never cut telegraph
  readability, playtest/QC, device proof, save integrity.
- **Reference set** (studio contract): Children of Morta (iso atmosphere/
  readability), CrossCode (world/puzzles), Hyper Light Drifter (visual
  language/combat), Unsighted (structure/encounters), Eastward (detailed
  settlements), Tunic (connectivity/secrets), Death's Door (pacing/
  composition), Octopath Traveler (detail/lighting/depth). Benchmark ≥3
  for substantial work; record take/leave.
- **Presentation rules design must enforce**: strong contrast, elements
  must not blend, consistent style/scale across cast and props, volume/
  depth not flatness, no visible grid/checkerboard, landmark navigation,
  organic streets/alleys, purposeful plazas. Concept/example before
  building where practical; genuinely different variants, lore-following.

## 12. Key lessons (one line each)

1. Design is hypothesis testing: spec → prototype → fresh play → keep/adjust/cut.
2. Pillars must rule things out, or they decide nothing.
3. Greybox fun first; slice proves quality + unit cost; then scale content.
4. Count content early; scope = features × polish × content; cut count, not quality.
5. Readability is a contract: telegraphs, contrast, HUD/thumbs never mask danger.
6. Mobile constraints (touch, interruption, session) are design inputs, not ports.
7. Roadmap = uncertainty retired in order, gates from the player's side.
8. Behaviour over words; maker is never the validator of own design.

## 13. Sources

Studio practice synthesis; Eclipsia canon/master/roadmap govern on
conflict. Heuristic numbers from blogs/skills are starting assumptions to
replace with measured Eclipsia data. Accessed dates were not
recorded — re-verify before quoting.

- GDD structure, pillars, core loop, living document:
  https://gamedesign.guide/practice/practice/game-design-document-template
  https://vaiz.com/blog/game-design-document
  https://gamedesignerx.com/blog/game-design-document
  https://theory.adabrain.studio/en/gamedesign/gdd
- Playtesting as hypothesis testing, say/do gap, observation protocol:
  https://learning.nepa-ai.com/257-playtesting-iteration
- Design process, nested loops, MDA, iteration:
  https://huanmoovo.github.io/ludo-atlas/en/docs/fundamentals/game-design/
- Prototype discipline, kill criteria:
  https://deska.dev/skills/gamedev-skills/awesome-gamedev-agent-skills/prototype-fast
- Mobile design, touch/session/readability:
  https://sunstrikestudios.com/en/blog/mastering_mobile_game_design_in_2025/
  https://www.littlelegendgame.com/mobile-action-rpg-controls-session-length-design-trade-offs.html
- Readability/telegraph fairness heuristics (Hades case study):
  https://www.theseus.fi/bitstreams/e011aaf2-4b1d-4698-8ba7-956babfde381/download
- Production phases/milestones context:
  https://www.packtpub.com/en-ro/product/practical-game-design-9781787121799/chapter/introducing-the-game-production-process-1/section/production-schedule-and-milestones-ch01lvl1sec14
  https://neuralprojectinstitute.com/project-management/industries/game-development-project-management/
- Scope/cut discipline (synthesis, heuristics only):
  https://datafield.dev/video-game-design/part-09/chapter-37/key-takeaways.html
- Internal canon/process (govern on conflict): studio contract, canon,
  sibling workflow files 06/07/09/10
  and `eclipsia-roadmap-draft.md (HISTORICAL, superseded)` in `../`.

## Writer / Narrative ownership (role 02 — no separate writer role)

Role 02 is the accountable owner for writing/narrative delivery; role 13
owns canon/continuity records, role 09 owns dialogue UI presentation,
role 05 owns 2D portraits. Topic files own craft rules (13 writing
system, 59 lore, 62–66 structure/arcs/scene/branching/state, 64 line
craft, 67 portraits); this section owns RACI/handoffs only.

- **Owns:** narrative structure and chapter beats; quest/dialogue
  authorisation scope (Chapter 1 dialogue authorised; later chapters
  need Neonyne go); writer briefs (voice, word budgets, knowledge
  tiers, choice classes); naming; journal/codex content; foreshadowing
  plant/payoff ledger handoff to role 13.
- **Decides (A):** scene/quest structure within canon; dialogue system
  requirements handed to gameplay (04) and UI (09). Canon/identity
  changes stay Neonyne-gated; writers may revise story detail within
  authorised scope, recorded in canon/docs + digest.
- **Handoffs:** → 13 continuity check before text locks; → 09 text
  surfaces (2D portraits, text-only dialogue, no voice acting);
  → 04/16 narrative-state flags and reachability proof (topic 66);
  → 10 audio cues for dialogue/stingers. Cooking Ch1, healing
  sanctuary+draughts, and shard law are canon inputs, not writer
  inventions.
- **Gate:** text is done when continuity (13) passes, flags are
  reachable in-engine, and strings fit the 09 UI at accessibility text
  scales — prose quality alone is not a PASS. Code/state claims get
  independent code QC (11); look/identity verdicts are Neonyne's.

