# 15 — Team Leading: Leadership, Standups, Reviews, Feedback, Conflict, Motivation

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
> **Companion topics (61–120):** 62, 66, 68, 74, 84, 98, 104, 112.
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> How to *run* the Eclipsia studio team once it exists: leadership style,
> cadence (standups/planning/reviews/retrospectives), feedback, conflict,
> motivation, and what big-studio practice does and does not transfer.
> Companion file: `14-team-making.md` (structure, roles, RACI, scaling).
>
> Eclipsia context: Neonyne directs (vision/identity/gates, from mobile,
> does not code, does not control agents). The coordinator leads the
> agent studio: briefs leads, leads brief specialists, independent QC
> verifies, coordinator integrates and sends Neonyne one honest digest
> per cycle. Chapter 1 first. Canon and the master directive win on
> conflict with this file. This is a workflow reference, not canon.

---

## 1. Purpose

Team leading is the daily conversion of structure (file 14) into shipped,
proven game. Its jobs:

1. **Clarity** — everyone (every agent brief) knows the goal, their
   scope, what done means, and what they must not touch.
2. **Flow** — work moves in small playable slices; blockers surface
   early and get an owner the same cycle.
3. **Quality** — reviews inspect the *game* (build/capture/playthrough),
   not status theatre; makers never self-QC code/proof claims.
4. **Learning** — each cycle ends with 1–3 owned process experiments,
   so the same failure (flat ground, inconsistent banners, unproven
   "done") does not repeat at higher agent counts.
5. **Trust** — Neonyne can believe the digest: PASS/FAIL/BLOCKED/
   NOT RUN mean exactly what they say, every time.

For an agent team, "leadership" is mostly *written*: briefs, specs,
checklists, decision records, digests. Subagents have no shared memory
and no hallway conversations; if leadership isn't in the brief and the
record, it didn't happen.

---

## 2. Leadership model for Eclipsia

### 2.1 Who leads what

| Leader | Leads | Style in one line |
|---|---|---|
| **Neonyne** (director) | Vision, identity, gates, taste verdicts | Decides the few big things; delegates the rest openly |
| **Coordinator** (producer/integrator) | The studio cycle: tickets, sequencing, integration, digest | Servant-leader to leads, hard-nosed about proof and scope |
| **Leads** (5) | Their craft domain + their specialists/pods | Player-coach: sets standard, briefs, reviews, unblocks |
| **QC/reviewer** | The verdict on work they did not make | Independent, evidence-only, no diplomacy discount |

### 2.2 Situational leadership (match style to task readiness)

No single style fits all work. The Hersey/Blanchard situational model —
instruct → persuade/coach → involve → delegate, depending on competence
and commitment *for that specific task* — maps cleanly onto agents [1]:

- **Instruct** (new role, risky/irreversible, canon-adjacent): exact
  spec, exact files, exact checklist, small ticket, tight review.
- **Coach** (role proven once): goal + constraints + examples, agent
  proposes approach in its report, lead reviews approach and result.
- **Involve** (proven specialist function): agent chooses method within
  spec; lead reviews outcome and evidence only.
- **Delegate** (standing role + rubric + gate): ticket is outcome +
  definition of done; coordinator sees it only in the digest.

Failure mode to avoid: delegating like it's proven when it's actually
first-time (vague brief → inconsistent assets), or instructing forever
(coordinator becomes the bottleneck for every pixel). Readiness is
per-task, not per-agent: the same function can be delegated for props
and instructed for Elyra's identity.

### 2.3 The five dynamics (what actually makes teams effective)

Google's Project Aristotle (180 teams, two years) found *how* a team
works matters more than *who* is on it, ranking: (1) psychological
safety, (2) dependability, (3) structure and clarity, (4) meaning,
(5) impact [2][3]. Agent-studio translation:

1. **Psychological safety → honest reporting.** Agents/leads must be
   able to report FAIL, BLOCKED, NOT RUN, "the brief was wrong", or
   "this looks bad" without penalty. The moment honest bad news is
   punished (or argued away), reports become optimistic fiction and
   Neonyne gets surprised. Coordinator rule: thank the messenger,
   fix the system, never shoot the verdict.
2. **Dependability → tickets finish or escalate.** A ticket ends in
   delivered+evidence, or an explicit blocker with an owner — never
   silent drift or partial work reported as done.
3. **Structure & clarity → RACI + briefs + definition of done**
   (file 14 §5–6). Ambiguity is a leadership defect, not an agent defect.
4. **Meaning → connect tickets to the game.** Briefs name the pillar/
   chapter/player moment the work serves ("Briarford plaza must read
   as safe-but-watched before the first sanctuary beat"), not just files.
5. **Impact → show the playable difference.** Digest leads with what
   changed in the game, with proof, before process detail.

High safety + high standards is the target quadrant: safety without
standards is comfort; standards without safety is silence-then-surprise.
Safe teams have *more* productive conflict about ideas, not less [3].

### 2.4 Director–coordinator contract (Neonyne interface)

- Neonyne gives direction, ideas, identity/taste verdicts, gate go/no-go.
  Coordinator converts direction into roadmap/tickets and reports back
  in the approved format: Gate 1A + Chapter 1 progress, Done, Proof
  (PASS/FAIL/NOT RUN), Visual, Review, Blocked, Next with ETA.
- Big decisions are asked **one by one**, plain words, clear options +
  a "you decide" route. Small details are decided by the studio and
  reported, not asked.
- "Stop / hold / wrap up" stops work at once; resume needs explicit go.
  Latest direction supersedes earlier direction on the same point —
  name the change in the digest so nobody works to a dead rule.
- Screenshots only when Neonyne asks; when asked, real Blazium-renderer
  captures only. Internal capture/inspection for visual work is
  mandatory regardless.
- Never ask Neonyne to do dev/editor steps, control agents, or judge
  internal checks as readiness. Chapter-ready is claimed only on
  gate + playthrough + device proof.

---

## 3. Cadence: the five meeting types (agent translation)

Small studios need five distinct session types; mixing their jobs is
what makes meetings useless — a standup becomes status recital, a
review becomes a design argument, a retro becomes blame [4][5].
Eclipsia runs these as written artefacts in the cycle, not calls:

| Session | Job | Eclipsia form | Output |
|---|---|---|---|
| **Daily coordination / standup** | Expose blockers, dependencies, handoffs | Coordinator's cycle board check; leads report blockers only | Unblocked owners, paired follow-ups, updated risks |
| **Planning / refinement** | Choose + clarify next slice | Ticket decomposition against roadmap doc 06 | Ordered tickets, acceptance conditions, realistic commitment |
| **Review / playtest / show-and-tell** | Inspect the working game, gather feedback | Build + capture + playthrough review by non-makers | Evidence, feedback separated from commitments, priority changes |
| **Retrospective** | Improve how the team works | End-of-cycle retro note | 1–3 owned experiments for next cycle |
| **Decision session** | Resolve one consequential question | Decision record (options, decider, rationale, rejected) | Recorded decision + next actions |

Every session/artefact has: one purpose, a named owner, the relevant
build/board/spec attached, and an ending artefact (decision, action
owner, or learning). If it produces none of those, it was status theatre.

### 3.1 Standup (coordination, not reporting)

Human baseline: ≤15 minutes, same time, blockers and handoffs, not
manager-by-manager status [4][5]. Some game producers run it 3×/week,
feature-based rather than role-based: "the plaza is blocked on the
well prop" beats "art did X, code did Y" [6].

Eclipsia standup = coordinator's mid-cycle sweep, three questions per
active ticket/pod:

1. What playable outcome is this moving, and is it still on track?
2. What is blocked / waiting / conflicting (files, spec, canon, gate)?
3. Who owns unblocking it, by when (this cycle)?

Rules: blockers get an owner immediately; problem-solving moves to a
decision session with only the people who can resolve it; anything
Neonyne-gated is batched for the digest, not dripped. Async written
updates beat synchronous ceremony for art/audio specialists whose work
doesn't change hourly [6] — for agents, the ticket report *is* the update.

### 3.2 Planning

- Plan in **vertical slices** (playable feature: code + art + audio +
  performance + proof), not discipline batches [6]. A sprint/cycle goal
  is a player-visible sentence: "Elyra can dash through Briarford plaza,
  shards assemble to Dual Blades, 60 fps on device" — not "combat tasks".
- Refinement clarifies acceptance conditions *before* commitment:
  spec, canon pointers, file ownership, QC gate, evidence required.
- Commit to less than capacity; leave slack for review/integration/
  fixes. A plan with no slack is a plan to report FAIL late.
- New ideas mid-cycle go to the backlog/idea log judged against
  pillars; they do not enter the running cycle. Producer/coordinator
  protects the cycle from mid-sprint direction changes — including
  well-meant ones — by queueing them visibly, not by ignoring them.

### 3.3 Review (inspect the game)

- Review the **build**, in the real renderer/camera, on device where
  the claim needs it. Slides, file lists and agent self-reports are
  not review material.
- Separate three things explicitly: **evidence** (what the build does),
  **feedback** (opinions/taste), **commitments** (what changes next).
  Feedback does not become a commitment until the accountable lead/
  coordinator records it as one [4].
- Reviewers are non-makers for code/proof claims. Art: maker checks
  suffice for production-usable (master ruling 5), Neonyne's look
  verdict overrides.
- Playtest review asks what the *product* taught us; retro asks what
  the *process* taught us; planning decides what's next. Keep them apart.

### 3.4 Retrospective

- End of cycle, blameless, evidence-based: what shipped, what failed,
  where did rework/duplication/blocking actually occur?
- Output is **1–3 experiments** with an owner and a check date
  ("briefs for environment art now include scale reference capture;
  check next cycle's rejection rate"), not a wish list [4][5].
- Track experiment outcomes in the next retro; unmeasured process
  changes accumulate into ritual.
- Recurring retro themes (same blocker 3 cycles) escalate to a
  structure change in file 14 terms: new role, merged role, new gate,
  smaller pods — not louder exhortation.

---

## 4. Feedback

### 4.1 Principles

- Feedback directs attention to the **task**, not the person/agent
  identity: task-level feedback improves performance; self-level
  feedback ("you're sloppy") triggers defensiveness and teaches nothing
  (Feedback Intervention Theory) [7].
- Specific, timely, observable. "Banners inconsistent" is a headline;
  feedback is which banner, against which reference, what differs
  (palette/shape/symbol), and what "fixed" looks like.
- Positive feedback is equally specific: name what to repeat
  ("fringe 0, scale matches cottage set, reads at gameplay zoom —
  this is the template"), or good behaviour won't recur reliably [1][7].
- Critical feedback is private/direct to the maker + lead; praise can
  be public in the digest. Coordinator models receiving feedback:
  when a lead/agent says the brief/spec was wrong, treat it as data.

### 4.2 SBI format (Situation–Behaviour–Impact) + agreement

Adapted from the SBI model [1][7][8] for ticket review comments:

> **Situation:** In the Briarford plaza capture at gameplay zoom…
> **Behaviour:** …the banner pole's navy/red-cross heraldry differs
> from the gate banner's palette and symbol size…
> **Impact:** …so the plaza reads as two factions, breaking the
> consistency rule and the lore look.
> **Agreement:** Rework to the heraldry reference in the asset list;
> re-capture same camera; lead re-checks consistency only.

For agents, SBI feedback goes into the *next brief* as well as the
review: ephemeral agents can't remember being told, so the correction
must land in the role card/checklist/spec, or it will be re-taught
every spawn. Feedback that only lives in chat is feedback to nobody.

### 4.3 Feedback loops by artefact

| Artefact | Feedback owner | Loop |
|---|---|---|
| Code | Reviewer (non-maker) + tests | Review comments → fix → re-test → integrate |
| Design spec | Lead + QC/playtest | Hypothesis → prototype → playtest evidence → revise/kill |
| Art asset | Maker checks + lead consistency + Neonyne look verdict | Capture in scene at zoom → compare family → accept/rework |
| Dialogue/story | Writer lead (voice/canon) | Read-aloud/voice-card check → continuity pass |
| Audio | Lead + Neonyne listening verdict | Mix in scene context, not solo file |
| Process | Retro | Experiment → measure → keep/revert |

Kill criteria are feedback too: a prototype that fails its hypothesis
is a successful experiment and a dead feature. Record the cut + reason
so it isn't re-pitched blindly next cycle.

---

## 5. Conflict

Conflict is inevitable in cross-discipline work (design vs narrative,
art vs performance, scope vs quality). The goal is fast, typed,
recorded resolution — not absence of disagreement.

### 5.1 Diagnose the type first

- **Task conflict** (what is right?): healthy, encourage it. Resolve
  with evidence: prototype, capture, playtest, benchmark, budget numbers.
- **Process conflict** (how/who/when?): resolve with RACI + coordinator
  decision. Recurring process conflict = structure problem (file 14).
- **Relationship conflict** (trust/respect; for agents: contradictory
  instructions, duplicated/overwritten work, perceived sabotage):
  resolve by fixing the interface — file ownership, brief boundaries,
  hub-and-spoke communication — not by exhorting agents to cooperate.
  Uncoordinated agents sharing a codebase reliably produce collision
  and mutual interference; coordination must be designed, not assumed.

### 5.2 Resolution ladder

1. **Evidence round** (timeboxed): each side states claim + evidence +
   what would change their mind. No evidence → prototype/spike ticket.
2. **Accountable decider** (RACI A for that row) decides; dissent is
   recorded in the decision record. Disagree-and-commit: after the
   decision, everyone builds the decided thing; relitigating needs
   new evidence, not louder repetition.
3. **Coordinator arbitration** for cross-lead/scope/schedule conflicts.
4. **Neonyne** only for canon/identity/publish/spend/verdict gates —
   presented as options + recommendation + consequences, one decision
   at a time.

Thomas–Kilmann modes as a diagnostic: competing (win/lose — only for
gates/safety), accommodating (yield — cheap concession, preserve
relationship), avoiding (defer — only with a revisit date),
compromising (split — watch for incoherent design), collaborating
(win/win — default for task conflict with time to prototype) [8].
Beware compromise-as-design: half of two combat systems is not a
combat system. Prefer a decider + evidence over averaging opinions.

### 5.3 Decision records

Every consequential decision: date, decider (RACI A), decision,
options considered, rationale/evidence, what was rejected and why,
revisit trigger. Stored with canon/docs/roadmap as appropriate.
This is what stops the studio re-deciding camera, shard count, or
heraldry every cycle — and what lets Neonyne see *why* without
re-litigating *what*.

---

## 6. Motivation

### 6.1 Humans (Neonyne, and any future human collaborators)

Self-Determination Theory (Deci & Ryan): intrinsic motivation rests on
**autonomy** (having a say), **competence** (getting better, sensing
progress) and **relatedness** (belonging, being valued), plus meaning
[1][9][10]. Leadership implications:

- You cannot inject motivation; you create conditions and remove
  demotivators. Demotivators first: vague goals, shifting scope
  without acknowledgement, unproven "done" claims, being asked to do
  dev/agent-management work, decisions re-litigated after the fact.
- Autonomy: real choices on big things (options + "you decide"),
  no fake consultation on already-decided things.
- Competence/progress: visible, honest progress (gate bars, playable
  difference, proof) — not activity counts.
- Relatedness/meaning: show the game becoming the game Neonyne
  directed; credit direction decisions in the digest ("your hood-off
  Elyra call is what made the cast read consistently").
- Recognition is specific or it is noise (see §4.1).

### 6.2 Agents (the honest translation)

Agents do not have morale; they have briefs, context, tools and
evaluation. "Motivating" an agent team means engineering those four:

| Human need | Agent equivalent | Coordinator action |
|---|---|---|
| Autonomy | Bounded discretion | State outcome + constraints; let method vary inside spec; widen bounds as rubric scores prove out (§2.2) |
| Competence | Capability + context | Right skills/workflows named in brief, canon pointers, examples of good, tools that work; fix broken tooling instead of blaming output |
| Relatedness | Shared vision | Pillars/player moment in every brief; consistency references (cast/world family) so output belongs to one game |
| Meaning/impact | Visible outcome | Ticket tied to gate/chapter; result shown in build/digest, not filed and forgotten |
| Recognition | Recorded good patterns | Promote good output to template/example in role card; name it in digest/retro |

Anti-motivators for agents are equally concrete: contradictory briefs,
missing canon, no definition of done, review that only says "bad",
scope that changes mid-ticket without a new ticket, and evaluation
criteria revealed after delivery. Each one manufactures rework that
looks like agent failure and is actually leadership failure.

### 6.3 Crunch and pace

Big-studio crunch — sustained overtime to rescue a schedule — is a
leadership failure mode, not a rite of passage: it trades quality,
health and retention for the appearance of progress, and the bugs it
creates cost more than the hours bought. Agent translation: surge
spawning, skipped QC, and "just integrate it" pressure at cycle end.
Eclipsia rule: pace is set by acceptance + proof capacity; if the
gate cannot be met honestly, cut scope or move the claim — never
borrow from QC, device proof, or Neonyne's verdict gates. A honest
FAIL this cycle is cheaper than a false PASS that poisons the next five.

---

## 7. What big studios do — and what transfers

| Big-studio practice | Transfers to Eclipsia? | Form here |
|---|---|---|
| Directors (game/creative) + executive producer split: what vs when | Yes | Neonyne (what/identity) vs coordinator (when/scope/integration) |
| Discipline leads owning craft standards | Yes | Five leads as craft homes (file 14 §3) |
| Milestone/greenlight gates with exit criteria | Yes | Gate 1A, chapter gates, vertical-slice verdict; binary, checkable |
| Vertical slice as quality ruler | Yes | Slice first, production copies it; no mass content before ruler |
| Feature pods / strike teams inside departments | Yes | Temporary pods, 3–6, one accountable lead |
| Daily standups, sprint planning/review/retro | Adapted | Written cycle artefacts, blocker sweep, build review, retro experiments (§3) |
| Producer protecting team from mid-sprint changes | Yes | Coordinator queues direction changes visibly into next cycle |
| Dedicated QA department, certification, localisation teams | Scaled | Independent QC function now; specialist functions only when phase needs them |
| Hundreds of specialists, hyper-specialisation | No (yet) | Surge = more small pods + more QC/integration, never one giant pod |
| Publisher milestone payments, marketing/live-ops org | Not now | Publish/spend stays Neonyne-gated; no standing release machinery |
| Crunch culture, heroics | Never | §6.3; honest FAIL over false PASS |

The pattern: big studios survive scale by *small accountable units,
written interfaces, gates with exit criteria, and a producer function
that says no*. Those four transfer at any size. Headcount, hierarchy
depth and ceremony volume do not.

---

## 8. Workflow: leading one cycle

1. **Kickoff (planning)** — coordinator publishes cycle outcome,
   tickets, RACI, gates; leads confirm feasibility or push back with
   evidence *before* commitment.
2. **Brief** — leads spawn specialists with minimum viable briefs
   (file 14 §5.4); situational style set per task readiness (§2.2).
3. **Coordinate (standup sweep)** — mid-cycle: blockers, dependencies,
   conflicts; owners assigned same cycle; Neonyne-gated items batched.
4. **Review** — build/capture/playthrough inspected by non-makers;
   SBI feedback; evidence vs feedback vs commitments separated.
5. **Integrate + verdict** — coordinator integrates; PASS/FAIL/
   BLOCKED/NOT RUN per ticket; chapter/gate claims only on full proof.
6. **Digest** — one digest to Neonyne, approved format, decisions
   asked one by one with options + recommendation.
7. **Retro** — 1–3 owned experiments; feedback written into role
   cards/checklists/specs; decision records filed.
8. **Next cycle** — studio keeps moving to next ticketed cycle until
   chapter truly ready, genuine blocker needs Neonyne, or Neonyne stops it.

---

## 9. Checklist (coordinator + leads, per cycle)

- [ ] Cycle goal is a player-visible sentence; tickets map to RACI rows.
- [ ] Briefs carry objective/format/tools/boundaries/done/evidence/stop rules.
- [ ] Leadership style matched to task readiness (instruct→delegate).
- [ ] Blocker sweep done; every blocker has an owner and a cycle deadline.
- [ ] Conflicts typed (task/process/relationship) and on the ladder (§5.2).
- [ ] Review inspected the build, by non-makers; feedback is SBI + written
      into briefs/checklists, not only chat.
- [ ] Statuses honest: PASS/FAIL/BLOCKED/NOT RUN, proof attached.
- [ ] Digest is one message, approved format, decisions batched one-by-one.
- [ ] Retro produced 1–3 owned experiments; last cycle's experiments checked.
- [ ] No crunch borrowing: QC/device/verdict gates intact; scope cut before proof cut.

---

## 10. Handoffs

| From → To | Artefact | Must contain |
|---|---|---|
| Coordinator → Leads | Cycle plan | Outcome, tickets, gates, decision asks pending |
| Lead → Specialist | Brief + feedback | Spec, examples of good, prior SBI corrections in writing |
| Specialist → Lead | Report | Result, evidence, honest status, blockers, risks |
| Maker → Reviewer/QC | Review package | Build/artefact, spec, evidence, known NOT RUN items |
| Reviewer → Maker/Lead | Verdict | PASS/FAIL + SBI feedback + exact fix/agreement |
| Leads → Coordinator | Pod verdicts | Integrated status, conflicts, escalations |
| Coordinator → Neonyne | Digest | Progress bars, Done, Proof, Visual, Review, Blocked, Next+ETA, decisions |
| Retro → Next cycle | Experiments + updated docs | Owner, measure, check date; role cards/checklists amended |

---

## 11. QC gates (team-leading)

| Gate | Pass condition | Fail action |
|---|---|---|
| Clarity gate | Every active ticket has owner, scope, done, evidence defined | Pause ticket; fix brief (leadership defect, not agent defect) |
| Blocker gate | No blocker older than one sweep without owner/escalation | Coordinator arbitrates or batches to Neonyne digest |
| Review gate | Build inspected by non-maker; evidence attached | Claim downgraded to NOT RUN until inspected |
| Feedback gate | Corrections written into role card/checklist/spec | Retro experiment; re-teaching expected otherwise |
| Conflict gate | Decision recorded with decider + rationale + revisit trigger | Escalate one rung; no silent relitigation |
| Honesty gate | Digest statuses match evidence; FAIL/BLOCKED/NOT RUN used freely | Coordinator rewrites digest; investigate reporting incentives |
| Pace gate | QC/device/verdict gates intact at cycle end | Cut scope/move claim; never borrow from proof |
| Learning gate | Retro experiments owned + previous ones measured | Process debt named in digest Blocked section |

---

## 12. Anti-patterns

- **Status theatre** — standups/reviews that recite activity instead of
  exposing blockers or inspecting the build [4][5][6].
- **Mixing session jobs** — review becomes design argument, retro
  becomes blame, planning becomes solution-design [4][5].
- **Punishing bad news** — FAIL/BLOCKED argued away once, never
  reported honestly again (safety collapse, §2.3).
- **Self-level feedback** — "sloppy/bad agent" instead of task-level
  SBI with an agreement [7].
- **Feedback only in chat** — ephemeral agents never receive it twice;
  same error respawns forever.
- **Compromise-as-design** — averaging two incompatible systems
  instead of evidence + accountable decider (§5.2).
- **Relitigation** — decided things reopened without new evidence;
  decision records ignored.
- **Mid-cycle scope injection** — new ideas entering the running cycle
  instead of the backlog; producer failing to protect the cycle.
- **Heroic crunch / surge-and-skip-QC** — borrowing from proof to
  hit a date (§6.3).
- **Motivation by exhortation** — urging effort while briefs stay
  vague, tools stay broken and criteria stay hidden (§6.2).
- **Digest spam / decision drip** — per-agent updates and scattered
  questions to Neonyne instead of one digest, decisions one by one.
- **Internal-check readiness** — claiming chapter-ready on agent
  self-reports without gate + playthrough + device proof.

---

## 13. Sources

1. Leadership styles, situational leadership, SBI feedback, SDT
   motivation — https://www.trainingsbot.com/kurs/fuehrung
2. Google Project Aristotle: five dynamics, psychological safety first
   (180 teams) — https://john1hsu.github.io/business-knowledge-graph/articles/google-project-aristotle.html
3. Project Aristotle summary; safety + standards, productive conflict — https://www.lvlupperformance.com/blog/psychological-safety-teams
4. Small-studio meetings: five session types, standup ≤15 min,
   review vs retro vs planning — https://vgsources.com/how-small-game-studios-can-run-effective-meetings/
5. Lean meeting system for small game studios; every meeting needs
   an owner/output — https://sekin.in/a-lean-meeting-system-for-small-game-studios-that-keeps-development-moving/
6. Agile that works for game teams: feature-based slices/standups,
   ceremony fit by discipline — https://gamedevproducer.com/posts/agile-game-development-what-actually-works-in-practice/
7. Feedback Intervention Theory, SBI, SDT in performance feedback — https://performance-management.yuvijen.com/2-managing-performance-across-levels/9-feedback-counselling.html
8. Leadership/team dynamics: SDT, Tuckman stages, Thomas–Kilmann
   conflict modes, SBI — https://everydaypsy.com/article/leadership-and-team-dynamics-what-psychology-reveals-about-influencing-others/
9. Purpose/ownership/autonomy/feedback and motivation (SDT,
   goal-setting) — https://demo.lxp.fi/mobie/en/courses/developing-organizational-change-motivation-and-employee-learning-readiness/lessons/strengthening-motivation-building-learning-readiness-and-sustaining-change/topics/creating-purpose-ownership-autonomy-and-feedback-to-strengthen-motivation/
10. SDT (autonomy/competence/relatedness) and SBI in workplace
    motivation — https://www.world-business-magazines.com/how-to-create-a-positive-work-environment-that-fosters-motivation/

> Source quality note: [2][3] report Google's internal study (large,
> but one company; dynamics, not universal law). [7][8][9][10] summarise
> peer-reviewed theory (SDT, Feedback Intervention Theory) via
> practitioner pages. [4][5][6] are practitioner guides — cadence
> numbers are starting points to tune from Eclipsia cycle data.
> Agent translations in §2.3/§6.2 are this file's adaptation, labelled
> as such, not findings from the sources.
