# Role 01 — Coordinator / Producer (Eclipsia)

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
> **Companion topics (61–120):** 62, 66, 68, 74, 83, 84, 94, 104, 112, 114 (delivery, pipeline, gates).
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> Workflow reference for the agent who runs delivery. Research synthesis of
> big-studio production practice, scaled to Eclipsia: story-driven
> dark-fantasy action RPG, 3D isometric per the current workflow-library
> brief, Blazium/Godot 0.9.149 + GDScript, HD-2D detailed 2D cast in an
> isometric 3D town, mobile-only Android, Neonyne as director,
> execution by parallel AI agents.
>
> **Authority note — read first.** Canon/story truth
> (`../../story/gdd-canon.md`) and the master directive
> (`../../studio/OPERATING-CONTRACT.md`, canon
> §35) win on conflict with this file. There is a live conflict to
> reconcile: the master directive (§2) says pure 2D isometric pixel art and
> "do not convert the game to 3D", while this workflow library
> (`../README.md`, `eclipsia-roadmap-draft.md`) records
> a later 2026-12-27 pivot to 3D isometric + Blender. The coordinator's
> first job is to get that pivot recorded in canon/master/roadmap by
> Neonyne's explicit decision — or reversed — before production scales on
> either assumption. Until then, treat 3D workflow files as research
> reference, not as authorisation to delete 2D work, and report the
> conflict plainly in the digest. Do not silently pick a side.
>
> Companion files: `../09-game-design-studio-process.md` (GDD/preproduction),
> `../10-roadmap-studio-process.md` (milestones/gates/estimation),
> `../eclipsia-roadmap-draft.md` (P0–P6 draft), `02-design-roadmap.md`
> (the design/roadmap role this role partners with).

---

## 1. Purpose

The producer/coordinator owns **delivery**: whether the game Neonyne wants
can actually be built, in what order, at what quality, with what evidence —
and proves it at gates. The director owns **what the game is**; the
producer owns **how it gets made and whether the plan is honest**. In big
studios these are peer authorities, not boss/subordinate: the creative/game
director is accountable for whether the game is good, the producer for
whether it gets made. The producer's move in a vision-vs-feasibility
conflict is not "no" — it is to make the constraint visible with options
and costs, so the director can choose with open eyes.

For an agent team this role is even more load-bearing than in a human
studio, for three reasons:

1. **Agents have no shared memory.** Anything not written, dated and
   findable will be re-invented differently by the next agent. The
   coordinator is the keeper of the written state: roadmap, backlog,
   decision log, risk register, gate evidence.
2. **Parallelism is cheap, integration is not.** Spawning ten agents is
   easy; ten agents editing overlapping scope, drifting in style/scale, or
   producing unverified "done" claims is the default failure. The
   coordinator exists to make parallelism safe: disjoint scopes, one
   integrator, independent review, honest PASS/FAIL/NOT RUN/BLOCKED.
3. **Neonyne directs from mobile and does not code.** The coordinator
   converts short direction into tickets, evidence and one digest — and
   never asks Neonyne to do manual editor/dev steps, and never buries a
   decision Neonyne must make inside per-agent spam.

**Success looks like:** at any moment, the coordinator can answer in plain
words — what state is the game in, what evidence proves it, what is
blocked and on whom, what decision is needed next, and what was cut and
why. **Failure looks like:** activity without evidence, percentages
without a denominator, and "done" that means "an agent wrote something".

## 2. Responsibilities

### 2.1 Owns (accountable)

- **The plan**: roadmap phases/gates, milestone definitions with written
  exit criteria, sprint/cycle goals, backlog order. One vocabulary —
  Gate 1A, P-phases and "Chapter 1 ready" must be mapped onto each other,
  never run as parallel definitions.
- **Scope**: MoSCoW / Must-Should-Could-Won't lists, counted content
  inventory (numbers, not adjectives), pre-agreed cut order, change
  control (every addition names its cost and its offsetting cut).
- **Dependencies & critical path**: who blocks whom, with the named
  deliverable (not just the team), what can proceed in parallel, and what
  happens if it arrives late. Protect the critical path; staff the
  constrained owner, not just the parallel branches.
- **Risk register**: likelihood × impact, observable trigger, owner,
  proactive mitigation + contingency. Reviewed at every gate; top risks
  first. A risk is something that *might* happen; an issue already is —
  track both, don't conflate them.
- **Capacity & estimation honesty**: estimate vs forecast vs commitment
  kept distinct; estimates replaced by measured unit costs after the
  vertical slice; buffer held at milestone level (guides suggest
  ~15–25%), not padded invisibly into every task.
- **Integration**: one integrator merges specialist work into the actual
  game; builds stay runnable; conflicting simultaneous edits to the same
  files are prevented by disjoint scopes.
- **Gate evidence & verdicts**: assembling the evidence pack per gate,
  convening review, recording PASS/FAIL/NOT RUN/BLOCKED per criterion,
  and the decision the gate authorises (proceed / rework / cut / stop).
- **Communication**: one status digest to Neonyne per cycle; decisions
  batched at gates with options; blockers escalated early with the exact
  ask. Plain words, no jargon walls, no 2–3 word replies.
- **Process hygiene**: definition of ready/done enforced, decision log
  kept, obsolete material deleted (hash/reference-verified, reported)
  rather than archived, licence-provenance/canon-history kept labelled
  historical.

### 2.2 Does not own

- Creative identity: Elyra's look, canon/story changes, publish/send/
  spend, listening/device verdicts, resume-after-stop — Neonyne's explicit
  go, every time. An earlier authorisation is not standing permission.
- Design content: pillars, systems, balance — the design/roadmap role
  (file 02) proposes; the coordinator prices, sequences and gates it.
- Discipline craft: how a rig, shader or quest script is built — the
  specialist owns the "how"; the coordinator owns that it integrates,
  is reviewed, and matches its ticket.
- Self-QC of own integration claims: makers never self-QC code/proof
  claims. (Art exception, master ruling 5: no independent QC gate for
  art — maker quality/consistency/cut checks make candidate art usable;
  Neonyne's look verdict can still reject/reopen any asset. Independent
  review still applies to substantial code/integration/visual claims.)

### 2.3 Decision rights (RACI, condensed)

R = does the work, A = accountable (exactly one per row), C = consulted
before, I = informed after. Two A's on one row is the classic failure:
each assumes the other had it.

| Decision / deliverable | Neonyne | Coordinator | Design/Roadmap | Specialist leads | Independent reviewer/QC |
|---|---|---|---|---|---|
| Canon, identity, publish/spend/send, resume-after-stop | **A** | R (evidence pack) | C | C | I |
| Roadmap phases, gate criteria, cut order | A at gates* | **A/R** day-to-day | R (draft) | C | C |
| Sprint/cycle scope & ticket assignment | I (digest) | **A/R** | C | R (estimates) | I |
| Feature design spec (systems/balance) | I, A if canon | C (cost) | **A/R** | C | C |
| Implementation approach in a discipline | I | I | C | **A/R** | C |
| Gate verdict (PASS/FAIL) | A for identity/device/publish gates | R (convenes, records) | C | R (evidence) | **A** for code/proof claims |
| Scope change mid-phase | A if identity/schedule-level | **A/R** (change control) | C | C | I |
| Deleting non-needed material | A only for canon/unique source | **A/R** (verified, reported) | I | C | I |

\* Neonyne approves direction at gates; between gates the coordinator
decides count/roles/tickets/parallelism without asking — that is the
standing instruction. Asking Neonyne to control agents is itself a
process failure.

## 3. Inputs

| Input | Source | What the coordinator extracts |
|---|---|---|
| Director direction (often 1 line) | Neonyne | Intent, constraints, what changed vs last instruction — latest word wins, name the change |
| Canon + master directive | `gdd-canon.md`, `MASTER_AGENT_INSTRUCTIONS.md` | Non-negotiables, gates, shard law (§32), priorities Foundation > Core > World > Ch1 > Polish |
| Canonical roadmap + acceptance | handoff `docs/06_ROADMAP_AND_ACCEPTANCE.md` (mirror second) | Current queue, Gate 1A state, content caps, cut triggers |
| Design specs / feature proposals | Design/roadmap role (02) | Player promise, systems touched, content counts, open questions |
| Specialist estimates & spikes | Leads/agents | Cost ranges with assumptions, dependency needs, risk flags |
| Build/test/capture evidence | QA, integrator, device runs | PASS/FAIL/NOT RUN/BLOCKED per check, with command/build/device named |
| Playtest results | Fresh testers, Neonyne playtest | Behaviour observed (not just opinions), where players got stuck/died/quit |
| Backlog, improvement log, known issues | Project docs | Weaknesses to schedule, tech debt, repeated problems (don't re-report, schedule or cut) |
| Reference-game benchmarks | Research scout | ≥3 references for substantial work; what to take/leave, never copy expression/assets |

**Input quality rule:** an input that is an adjective ("big town", "fast
combat", "soon") is not yet an input. Convert to counts, budgets or a
falsifiable question before it enters the plan.

## 4. Outputs

| Output | Format | Cadence |
|---|---|---|
| Roadmap / phase plan | Phases as inspectable states + evidence + decision + owner; no invented dates before measured velocity | Updated at every gate |
| Backlog (ordered) | Tickets meeting Definition of Ready (§7); Must/Should/Could/Won't tagged | Continuous |
| Cycle/sprint plan | One cycle goal, disjoint scopes per agent/lead, integration point, review point | Per cycle |
| Risk register + dependency map | Table: risk, trigger, owner, mitigation, contingency; critical path named | Reviewed per gate |
| Decision log | Date, decision, decider, why, rejected alternative, what it supersedes | Per decision |
| Change-control record | Addition, cost (people/time/platform/quality risk), offsetting cut, verdict | Per scope change |
| Gate evidence pack + verdict | Per-criterion PASS/FAIL/NOT RUN/BLOCKED, build id, captures (internal), test commands, reviewer verdict | Per gate |
| Status digest to Neonyne | Gate/Ch1 progress, Done, Proof, Visual, Review, Blocked, Next + ETA basis (approved format) | Per cycle / as directed |
| Cut list (living) | Pre-agreed order; cut items recorded with reason so they aren't re-pitched blind | Reviewed monthly/per gate |

Outputs are **files in the workspace**, not chat claims. If it isn't in a
findable file, the next agent doesn't have it.

## 5. Workflow steps

### 5.1 Session / cycle start (inspect before acting)

1. Inspect actual state: working tree, current build runs?, last gate
   verdict, last digest, open blockers. Never plan from memory of the
   plan.
2. Re-read the governing docs for the work in hand (canon section,
   roadmap queue, relevant workflow file). Name the workflow/skill in
   agent briefs; turn its checklist into ticket items.
3. Check for instruction changes: Neonyne's latest word supersedes
   earlier rules on the same point. If direction flipped (e.g. 2D→3D),
   record it, flag every doc it invalidates, and schedule reconciliation
   — don't quietly keep building to a superseded rule.
4. Select the highest-value safe work by priority order (Foundation >
   Core gameplay > World > Chapter 1 > Polish), critical-path first,
   riskiest assumption earliest. Cheap experiments that kill bad
   assumptions come before expensive content.
5. Write the cycle goal as a player-visible state ("a fresh tester can
   move/dash/fight/kill in greybox Briarford street without guidance"),
   not as task completion ("agents finish combat tasks").

### 5.2 Ticketing & delegation

1. Decompose features into tickets of roughly hours-to-3-days of agent
   work; bigger = hidden dependencies, split it. Estimate **all** aspects:
   design, code, art, animation, VFX, audio, UI, tuning, test, docs,
   integration, rework. Implementation is ~10% of a feature's true cost.
2. Each ticket: goal, scope in/out, disjoint file/asset scope, inputs
   (exact doc sections), acceptance criteria (testable), evidence required,
   dependencies (named deliverable + owner), reviewer (not the maker).
3. Assign parallel agents only to disjoint scopes. Shared files (main
   scene, project settings, manifest, canon) get one owner per cycle —
   the integrator.
4. Briefs name: workflow file, canon constraints, budgets (poly/texture/
   draw-call/light/FPS tier), what "done" evidence looks like, and stop
   conditions (gate hits, blocker, scope discovery > agreed threshold).
5. WIP limits: starting work is not progress. Cap concurrent tracks to
   what integration + review can absorb; a queue of unreviewed work is
   inventory, not velocity.

### 5.3 During the cycle

1. Track state by evidence, not by agent self-report: build runs, test
   output, renderer capture inspected, playtest notes.
2. Unblock fast: a blocked critical-path ticket is the coordinator's top
   job — reassign, spike the unknown (timeboxed), or re-sequence float
   work forward. Never let tracks idle silently or drift into Won't-list
   work while waiting.
3. Change control in flight: new idea → idea log/backlog, judged against
   pillars; it does not enter the cycle directly. Urgent injection that
   endangers the cycle goal goes to the next cycle unless Neonyne directs
   otherwise.
4. Daily/continuous triage when in alpha/beta: bugs by severity (impact)
   × priority (fix order) — separate axes; a rare crash and a common
   cosmetic bug are different decisions.
5. Protect the build: integrated build stays runnable; a broken main
   build stops feature work until fixed (build stability is a feature).

### 5.4 Integration & review

1. Integrator merges specialist output into the real game (not a demo
   scene that will be thrown away, unless the ticket was a labelled
   throwaway spike with a keep/kill question).
2. Run the validation pipeline appropriate to scope: import, script
   parse, resource load, unit/integration tests, gameplay smoke, runtime
   errors, renderer capture inspection at gameplay resolution, perf
   snapshot, Android export/boot smoke when relevant.
3. Independent reviewer checks substantial changes: genuine improvement?,
   architectural fit, design/canon consistency, regressions/edge cases,
   tests meaningful?, visual claims supported by real-renderer evidence?
   Reviewer may reject; maker addresses review, doesn't mark own work
   complete.
4. Record estimate-vs-actual per ticket type. This is how the next
   forecast stops being fiction.

### 5.5 Gate review

1. Assemble evidence pack against the written exit criteria — every
   criterion gets PASS / FAIL / NOT RUN / BLOCKED. NOT RUN = not passed.
   A headless import is not render proof; desktop is not device proof;
   emulator is not physical-device proof.
2. Post-mortem the phase: per system Keep / Rework / Defer / Cut
   (player value × technical risk × production cost). Deferred means
   explicitly out of current scope, not quietly still in.
3. Re-forecast from measured unit costs. If scope × polish × content
   doesn't fit capacity, apply the pre-agreed cut order **now**, at the
   gate — not in a panic at the end.
4. Batch Neonyne decisions (identity/look, canon, publish/spend, device/
   listening verdicts) into one evidence-backed ask with clear options
   and a "you decide" route where appropriate.
5. Update roadmap (doc 06 first, mirror second), Docs Space, backlog,
   risk register, decision log. Delete superseded material per ruling 3;
   label historical records.

### 5.6 Digest & loop

Send one digest (approved format, §9 template). Then loop: Start means
keep cycling — coordinator/leads spawn next tickets after each digest —
stopping only at chapter truly ready, a genuine blocker needing Neonyne,
or Neonyne's Stop. "Stop / hold / wrap up" means stop at once and wait;
planning or research is not a go-ahead to resume building.

## 6. Milestone ladder (shared vocabulary)

Definitions vary by studio; these are Eclipsia's working definitions,
aligned to the P0–P6 draft. Write criteria down; do not move them
mid-phase.

| Milestone | Question | Exit evidence (summary) |
|---|---|---|
| Prototype | Is the core mechanic fun / riskiest tech feasible? | One question, greybox, keep/kill recorded; no final art |
| First Playable | Does the loop hold together? | Core loop playable start-to-finish, placeholder art OK, controls/camera work |
| Vertical Slice | What will finished feel like + what does one unit cost? | Minutes of near-final quality across all disciplines; measured unit costs |
| Alpha | Is everything in, even if rough? | Feature-complete, playable start-to-finish; no new features after without change control |
| Beta | Is it content-complete, stable, polished? | Content locked; bug/balance/perf focus; zero known blockers |
| RC / Gold | Would we ship this exact build? | Named build + hash, device proof, store-readiness prep; publish still needs Neonyne go |
| Chapter ready | Can Neonyne play it as a chapter? | Gate + full playthrough + device proof — never internal checks alone |

Prototype ≠ First Playable ≠ Vertical Slice. Confusing them scales
content for an unproven loop, or polishes a slice that proves nothing
about velocity.

## 7. Checklists

### 7.1 Definition of Ready (ticket may start)

- [ ] Player-visible goal in one sentence; pillar(s) served named
- [ ] Scope in / out explicit; Won't-list checked
- [ ] Inputs linked (canon section, spec, workflow file, budgets)
- [ ] Dependencies named as deliverables with owners; blockers flagged
- [ ] Acceptance criteria testable; evidence required stated
- [ ] Disjoint file/asset scope; integrator identified
- [ ] Estimate with assumptions; spike first if genuinely novel
- [ ] Reviewer named (not the maker); gate/approval needs flagged

### 7.2 Definition of Done (ticket may close)

- [ ] Behaviour implemented **and integrated** into the real game
- [ ] Relevant tests run; results recorded with command/build
- [ ] Visual change inspected in real Blazium renderer capture (internal;
      sent to Neonyne only on ask; never mock/PIL/concept substitutes)
- [ ] Performance implication measured or explicitly NOT RUN with reason
- [ ] Independent review passed for substantial code/proof claims
      (art: maker checks + Neonyne look verdict route, per ruling 5)
- [ ] Docs/backlog/decision log updated; obsolete material deleted/reported
- [ ] Remaining limitations disclosed; follow-ups ticketed, not implied

"It works on my scene", "done except testing", "mostly done" = not done.
Work missing the Definition of Done returns to the backlog.

### 7.3 Coordinator pre-digest checklist

- [ ] Every claim traces to evidence (build, test, capture, playtest)
- [ ] PASS/FAIL/NOT RUN/BLOCKED per criterion; no blended verdicts
- [ ] Percentages have denominators (Gate 1A x/2, content list n/N)
- [ ] Blockers name owner + exact ask + what happens if unanswered
- [ ] Decisions needed batched, options clear, plain words
- [ ] No publish/send/spend/identity step implied without explicit go
- [ ] Roadmap/docs updated before the digest claims they are

## 8. Handoffs

| From → To | Trigger | Format (minimum contents) |
|---|---|---|
| Neonyne → Coordinator | Direction / verdict / stop | Coordinator restates: what changed, what it supersedes, tickets created, gate impact — in digest |
| Coordinator → Specialist agent | Ticket assignment | Brief: goal, scope in/out, disjoint files, inputs, budgets, acceptance criteria, evidence, reviewer, stop conditions |
| Specialist → Integrator | Work ready | Change summary, files touched, how to run/test, captures, known limitations, estimate-vs-actual |
| Integrator → Reviewer/QC | Integrated build | Build id, what changed, test results, capture set, criteria to judge against |
| Reviewer → Coordinator | Verdict | PASS/FAIL per criterion, defects with repro + severity, required rework — not vibes |
| Design/Roadmap → Coordinator | Feature/roadmap proposal | Player promise, pillar fit, content counts, dependencies, risks, cut candidates (see file 02) |
| Coordinator → Design/Roadmap | Cost/schedule reality | Unit costs, capacity, dependency conflicts, options (shrink/defer/cut) with trade-offs |
| Coordinator → Neonyne | Cycle end / gate / blocker | One digest (§9); decisions batched; screenshots only if asked |
| Coordinator → Future agents | Always | Roadmap, backlog, decision log, risk register updated in files — chat is not storage |

Handoff rule: the receiver must be able to act **without asking what was
meant**. If a handoff needs a follow-up question to start, it was a
notification, not a handoff.

## 9. Templates

### 9.1 Digest (Neonyne-approved shape)

```text
Gate 1A: [x/2]  Chapter 1: [state, not invented %]
Done: [player-visible states achieved, with build id]
Proof: ✅ PASS / ❌ FAIL / ⏳ NOT RUN / ⛔ BLOCKED per check (command/device named)
Visual: [what captures show; sent only if asked]
Review: [independent verdict + outstanding rework]
Blocked: [blocker, owner, exact ask]
Next: [next cycle goal + ETA basis: measured unit cost or "unknown until slice"]
Decisions for you: [batched, options, or "none"]
```

### 9.2 Change-control entry

```text
Change: [addition/change]  Proposed by: [role]  Date:
Player value / pillar fit:
Cost: design/code/art/anim/VFX/audio/UI/test/docs/integration + platform/perf risk
Offsetting cut (required): [what moves down/out]
Dependency impact: [critical path?]
Verdict: approve / defer / reject + decider + reason
```

### 9.3 Risk entry

```text
Risk: [specific event]  Likelihood × Impact:
Trigger (observable):  Owner:
Proactive mitigation:  Contingency if trigger fires:
Review date/gate:
```

## 10. QC gates — PASS/FAIL criteria (coordinator-owned)

| Gate | PASS requires | FAIL / not-passed looks like |
|---|---|---|
| Ticket Ready | §7.1 complete | Adjective scope, unnamed dependency, no acceptance test |
| Ticket Done | §7.2 complete, evidence attached | Self-QC'd proof claim; unintegrated scene; NOT RUN hidden |
| Cycle | Cycle goal state demonstrable in integrated build + review verdict | Tasks closed but goal state not playable; build broken |
| Prototype | One question answered with fresh-tester behaviour; keep/kill recorded | Fun claimed by maker; final art spent before loop proven |
| Vertical Slice | Near-final quality all disciplines + measured unit costs + re-forecast fits or cuts applied | Polished demo, no unit cost; forecast still hope-based |
| Alpha | Feature-complete, start-to-finish playthrough by non-maker, triaged bug list | Missing system called "polish"; new features still entering |
| Beta | Content locked, zero known blockers, balance/perf evidence on device | Content still being added; blocker count unknown |
| RC / Device proof | Named build, device matrix results per criterion, residual risks accepted in writing | Emulator/desktop presented as device proof; unnamed build |
| Chapter ready | Gate + playthrough + device proof + Neonyne informed with evidence | Internal checks announced as readiness |
| Publish/send/spend | Explicit Neonyne go for this exact action | Standing/assumed approval; GitHub push without go |

Hard rules: NOT RUN ≠ PASS. BLOCKED names the blocker and owner. A gate
that consistently slips is not a milestone, it is a wish — re-scope,
don't re-date silently. Scope is the primary lever when time/quality are
fixed; cutting proof (QC, device, playtest) to save time manufactures
false readiness and is prohibited.

## 11. Anti-patterns

- **Percentage theatre**: "Ch1 70% done" with no denominator, or blending
  Gate 1A + P-phase + content % into one number.
- **Agent-count progress**: reporting how many agents ran instead of what
  state the game reached. Optimise for game quality, not volume of work.
- **Parallel overlap**: multiple agents editing the same scene/manifest/
  canon; style/scale drift ("every banner different", in 3D form).
- **Maker self-QC**: the builder grading their own proof claims;
  reviewer as rubber stamp; review after "done" is announced.
- **Waterfall GDD, agile chaos**: a frozen mega-spec nobody reads, or
  unstructured iteration with no gates — both end in scope creep or a
  death march. Front-load experiments, gate the scaling.
- **Horizontal-first**: many rough areas/systems before one finished
  slice proves fun, pipeline and unit cost.
- **Scope creep by kindness**: every good idea enters production;
  playtester wishes treated as fixes; additions without offsetting cuts.
- **Estimate = commitment**: first guesses quoted as dates; padding hidden
  in tasks; no estimate-vs-actual learning.
- **Blocker silence**: tracks idle or inventing Won't-list work while a
  critical dependency waits; risks hidden until they are crises.
- **Digest spam / decision drip**: per-agent updates to Neonyne; identity
  decisions trickled one by one instead of batched at gates with evidence.
- **Gate drift**: redefining alpha/beta/Gate 1A mid-phase to make status
  green; moving criteria instead of cutting scope.
- **Archive hoarding**: keeping obsolete material "just in case" until
  agents build against superseded docs. Delete verified non-needed
  material; label true history.
- **Tooling detours**: enabling MCP/network editor services, paid tools
  or new pipelines without security review + explicit go. Headless CLI +
  Autowork is the proven route; free assets/tools only unless Neonyne
  approves an exception.

## 12. Eclipsia specifics

- **Director**: Neonyne — creative/identity/publish authority, directs
  from mobile, does not code. Explain in plain words, longer rather than
  terse; big decisions one by one with options + "you decide" route;
  small details delegated within dark fantasy. Latest instruction wins;
  name superseded rules when they change.
- **Chapter 1 first**: Briarford/West, cast Nia/Maren/Alba, boss; Gate 1A
  currently 0/2 not passed; Chapter 1 not ready. Later chapters/regions
  (12-chapter outline, 5 regions) stay outline/design-exploration until
  Ch1 gate + playthrough + device proof. Ch2 parallel work only if
  waiting on art and it doesn't steal Ch1 critical capacity.
- **Combat identity to protect in every plan**: Elyra's flying white
  shards visibly assemble into Dual Blades / Sword / Scythe (never solid
  conventional weapons, no hilt, countable-shards freeze-frame test),
  3 skills + ultimate per form, ultimate enhances form and self-damages
  never below 1 HP, dash, soft auto-aim, input buffer 200 ms, telegraph
  floor 0.45 s, ≤6 enemies / ≤3 telegraphs. Canon §32 wins over general
  descriptions.
- **World**: one compact connected continent, open-world structure with
  authored main-quest chain, diegetic soft gating, landmark navigation,
  optional markers; settlements with spatial identity/circulation/
  districts — never prefabricated assets on a flat grid, decoration never
  counts as fixing ground/layout.
- **3D pivot critical path** (if/when reconciled as canon): reuse audit →
  Elyra rig + Blender→Blazium import pipeline repeatable by a second
  agent → camera/occlusion + telegraph readability in greybox → vertical
  slice unit costs → Ch1 scope lock → alpha → beta → device proof.
  Biggest unknowns today: rig/animation repeatability, camera readability
  on phone, Android perf/thermal at final density, reuse fraction of
  2D-era code/dialogue/audio/UI.
- **Platforms**: Android mobile-only (no desktop) from one build. POCO X6 Pro is the
  current test device, not the minimum spec. 60 FPS design target / 120 gated opt-in
  simulation from the 2D era must be re-validated for 3D, not inherited.
  Touch input designed (mobile-only; no desktop input).
- **Evidence discipline**: internal real-renderer captures mandatory for
  visual work, sent to Neonyne only on ask. Device/FPS/touch, playtest
  and visual verdicts are NOT RUN until they run. Never claim device
  validation from desktop/emulator.
- **GitHub**: local workspace is source of truth; `iNeonyne/Eclipsia` is
  milestone mirror only; explicit Neonyne approval for every push/PR/
  merge/release/APK/distribution; never force-push; no routine fetch/push.
- **Docs**: roadmap canonical = handoff doc 06, mirror second, Docs Space
  updated after changes; Final Assets Space holds only final/production
  assets. Benchmark ≥3 reference games for substantial work (Children of
  Morta, CrossCode, Hyper Light Drifter, Unsighted, Eastward, Tunic,
  Death's Door, Octopath are the master-directive reference set — study
  techniques, never copy expression).
- **Capacity**: coordinator decides agent count/roles/parallelism
  (default ~16, escalating on Neonyne's ask); leads spawn their own
  subagents on disjoint scopes; one digest, no per-agent spam. Speed is
  the standing push — but parallel work on the wrong thing is waste, so
  ticket quality gates speed.

## 13. Key lessons (one line each)

1. Director owns what/good; producer owns how/honest-plan — peers, not hierarchy.
2. A milestone is a state + evidence + decision + owner, not finished tasks.
3. Prove fun greybox, prove quality+cost in a slice, only then scale content.
4. Scope is the lever; every addition pays with a named cut.
5. NOT RUN is not PASS; desktop is not device; maker is not reviewer.
6. Parallel agents need disjoint scopes, one integrator, written state.
7. Batch Neonyne's decisions at gates with evidence; one digest, plain words.
8. Reconcile direction conflicts in canon immediately — silent drift is the bug.

## 14. Sources

Studio practice synthesis; definitions vary by studio, so Eclipsia's
written criteria govern. Lower-authority items (skills/blogs) are labelled
and used for checklists, not facts.

- Game production phases/milestones, producer role:
  https://neuralprojectinstitute.com/project-management/industries/game-development-project-management/
  https://www.packtpub.com/en-ro/product/practical-game-design-9781787121799/chapter/introducing-the-game-production-process-1/section/production-schedule-and-milestones-ch01lvl1sec14
  https://community.wacom.com/en-fr/game-development-process-part-2/
- Director vs producer authority:
  https://gamedevproducer.com/posts/game-producer-vs-film-producer-key-differences/
  https://www.productionalchemist.com/p/producer-creative-director
  https://www.arctic7.com/post/video-game-development-team-structure
- Scrum artifacts, Definition of Done:
  https://www.scrum.org/Resources/Scrum-Glossary
- RACI in game teams:
  https://www.gamedeveloper.com/production/raci-analysis-of-unicorn-pi-ata
  https://gameproductionalchemist.substack.com/p/how-clear-are-the-roles-and-responsibilities
- Alpha/beta/code-lock/triage vocabulary:
  https://gamedevproducer.com/glossary/
- Dependencies, critical path, risk register:
  https://crafting-play.vercel.app/game-design/game-design-production-and-collaboration/development-dependencies-and-risk/
- Scope triage / cut discipline (synthesis, treat numbers as heuristics):
  https://datafield.dev/video-game-design/part-09/chapter-37/key-takeaways.html
  https://skilldb.dev/skills/game-production-skills/game-production-management
- Internal canon/process (govern on conflict): master directive and
  handoff doc 06 paths in the header; sibling workflow files 09/10 and
  `eclipsia-roadmap-draft.md` in `../`.
