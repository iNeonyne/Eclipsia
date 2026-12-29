# Role 14 — Team Making + Leading: Structure, Roles, RACI, Capacity, Scaling (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: team making + leading (ex-15) + single RACI/capacity truth; coverage 62, 66, 68, 74, 84, 88, 98, 104, 112, 114. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this role; unblock = body evidence.

How to *build* the Eclipsia studio team: which roles exist, who owns what,
how a new role/agent is "hired" (defined, briefed, trialled, evaluated),
and how the team scales without collapsing into coordination overhead.
Team leading (ex-role 15) is merged into this file (§Leading).

Eclipsia context: Neonyne is the director (creative/identity/publish
authority, directs from mobile, does not code). The coordinator (main
agent) is producer + integrator: it decides agent count, roles, tickets
and parallelism, and gives Neonyne one status digest, not per-agent spam.
Team leads spawn their own specialist subagents on disjoint scopes.
Chapter 1 first, fully made before later chapters (Chapter 2 only in
parallel if waiting). Capacity default ~16 agents, escalating toward 64
only when Neonyne asks for more. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Canon is `../../story/gdd-canon.md`. This is a workflow reference, not canon.

---

## 1. Purpose

Team making answers four questions before any work starts:

1. **Coverage** — are all functions the game needs owned by somebody?
2. **Ownership** — for every decision/deliverable, is there exactly one
   accountable owner and a named doer?
3. **Composition** — is the team the right *shape* for the current phase
   (prototype / vertical slice / production / live), not just the right size?
4. **Scaling** — when we add agents, does output actually rise, or only
   coordination cost, duplicated work and merge conflicts?

The failure this prevents is the classic one already seen in Eclipsia's
history: many agents producing work in parallel that does not integrate,
assets judged inconsistent because no single role owned consistency,
internal checks reported as readiness because no role owned the honest
verdict, and Neonyne being asked to control agents instead of directing
the game. Structure is not bureaucracy here — for ephemeral subagents
with no shared memory, the written role/brief/RACI *is* the team.

**Core principle:** hire (define) roles against *functions and decisions*,
not against enthusiasm or headcount. A role exists because a recurring
decision or deliverable needs an owner. If nobody can name the decision
a role owns, the role does not exist yet.

---

## 2. The five functions every game team needs

Research on studio structure converges on the same baseline: every game
team, regardless of size, needs five functions covered — **engineering,
design, art, QA, and production**. Below five or six people one person
wears two hats; skipping a function outright is how projects stall
(no producer → missed milestones; no dedicated QA → bugs reach players;
three disciplines stacked on one generalist → quality ceiling).
See Sources [1][3].

Translated to Eclipsia's agent studio, with the extra functions a
story RPG needs:

| Function | Owns (decisions + deliverables) | Eclipsia home |
|---|---|---|
| **Direction** | Vision, pillars, identity, canon gates, publish/spend go/no-go | Neonyne (director). Never delegated. |
| **Production** | Roadmap, tickets, sequencing, scope/cuts, digest, integration | Coordinator (producer + integrator) |
| **Design** | Systems, combat, economy/progression, encounter/level rules, tuning | Combat/VFX lead + Ground/Level lead |
| **Engineering** | Gameplay code, engine/tools, build pipeline, performance budgets | Specialist programmers under leads; Performance/Release/Docs lead for budgets/builds |
| **Art** | Art direction, asset consistency, animation/VFX look, UI look | Cast/Audio/UI lead + Ground/Level lead (environment) |
| **Narrative** | Canon upkeep, main story, dialogue, side quests, lore consistency | Writer lead (lore / main-story / side-quest writers) |
| **Audio** | Music, SFX, mix, listening proof preparation | Cast/Audio/UI lead |
| **QA / Proof** | Test plans, playthrough, device proof, honest PASS/FAIL/NOT RUN verdicts | Independent QC / test specialists — never the maker |
| **Release / Docs** | Builds, versioning, changelog, Docs Space, roadmap mirror | Performance/Release/Docs lead |

Rules:

- A function with no named owner is a **gap to close this cycle**, not a
  note for later. The coordinator's first job each cycle is a coverage check.
- One agent may hold two functions only if the conflict is named
  (e.g. maker + own QC is a forbidden combination for code/proof claims;
  see §11). Art has **no independent art-QC gate** (PB-D14); status
  vocabulary is `../58-qc-quality-control.md` §11A.1
  (`blockout / candidate / production`). `production` — the only
  term for production-usable/placeable — is declared by the lead
  (RACI §6.1) once maker conformance + technical validation pass;
  with no independent art-QC gate, it does **not** wait for Neonyne,
  and it is not final/look-approved. Neonyne's look/identity verdict
  is separate and can reject/reopen any asset, including
  `production` art; no lead/maker may declare art final or
  look-approved. Independent QC re-runs deterministic/spec proof and
  QCs art-loading code only — never the look.
- Titles vary wildly between studios ("producer", "director", "lead"
  mean different things in different places). In Eclipsia briefs, always
  define the role by its decisions/deliverables, never by title alone.

---

## 3. Three tiers: directors, leads, specialists

Big studios organise by discipline under a few directors: a game/creative
director shapes the game, an executive producer/producers run delivery,
each discipline has a lead who sets craft standards, and specialists do
the hands-on work. The chart separates *what the game is* from *when it
ships* [4][5]. Agent-studio frameworks mirror this in three tiers —
directors (vision), department leads (domain ownership), specialists
(execution) — each with defined responsibilities, escalation paths and
quality gates [2].

Eclipsia's version:

```
Neonyne — Director
  Owns: vision, identity, canon/identity gates, publish/send/spend,
        listening/device verdicts, resume-after-stop, final look verdicts
  Does NOT: control agents, assign tickets, do dev/editor steps
        |
Coordinator — Producer + Integrator (main agent)
  Owns: roadmap execution, ticket decomposition, agent count/roles/
        parallelism, scope cuts within Neonyne's direction, integration,
        honest PASS/FAIL/BLOCKED/NOT RUN digest (one digest, no spam)
        |
  +-- Ground/Level lead      world, levels, ground, environment art
  +-- Combat/VFX lead        combat systems, enemies, VFX, feel
  +-- Cast/Audio/UI lead     characters, animation, audio, UI/UX
  +-- Performance/Release/Docs lead  perf budgets, builds, docs, release prep
  +-- Writer lead            lore, main story/dialogue, side quests
        |
Specialist subagents (ephemeral, one ticket, disjoint scope)
  gameplay programmer, level designer, pixel artist, animator,
  sound designer, writer, QA tester, performance analyst, researcher...
        |
Independent QC / reviewers (never the maker of the thing reviewed)
```

Tier rules:

- **Delegation flows down one tier at a time.** Neonyne directs the
  coordinator; the coordinator briefs leads; leads brief specialists.
  A specialist never takes direction from another specialist — conflicts
  go up to the shared lead/coordinator (hub-and-spoke, §6).
- **Escalation is typed, not vibes.** Design-vs-narrative → Writer lead +
  relevant lead, then coordinator; design-vs-feasibility → coordinator
  facilitates, lead decides craft, coordinator decides scope;
  schedule/scope → coordinator; quality-gate disagreement → QC lead
  function, then coordinator; anything touching canon/identity/publish/
  spend/listening/device verdict → Neonyne. (Pattern adapted from agent
  coordination maps [6].)
- **Leads are player-coaches with a cap.** A lead who also builds must
  keep enough capacity to brief, review and integrate their specialists.
  If a lead's review queue is the bottleneck, they stop making and only
  lead, or the pod splits (§7).
- **Specialists are disposable, roles are durable.** Subagents are
  ephemeral and start with fresh context; the *role definition + brief
  template + checklist* persists in files/skills so the next agent in
  that role performs like the last good one.

---

## 4. Pods: feature teams vs discipline teams

Studios run two structures at once:

- **Discipline (craft) home** — art, engineering, design, audio, QA.
  Owns standards, tools, consistency, hiring/trial rubrics. In Eclipsia:
  the five leads are the craft homes.
- **Feature pod (strike team)** — a temporary cross-discipline group
  assembled around one playable outcome, e.g. "Briarford plaza playable
  slice": level designer + environment artist + gameplay programmer +
  QA tester, coordinated by one lead. Work is organised as vertical
  slices (playable feature with art + code + performance), not
  role-based batches ("all the art", then "all the code").

Pod rules for Eclipsia:

1. One pod = one playable outcome + one accountable lead + a definition
   of done that includes proof (capture/playthrough/test), not just files.
2. Pod size 3–6 agents. Larger outcome → split into two pods with an
   explicit interface (shared spec, file ownership map), not one big pod.
3. Every pod member keeps their craft lead for standards; the pod lead
   owns sequencing and the verdict. If those conflict, coordinator decides.
4. Pods dissolve at the gate/digest. Leftover work returns to the backlog;
   it does not silently continue ("studio does not stop" means the
   coordinator spawns the *next* ticketed cycle, not that pods drift).

**Conway's-law warning:** the game's architecture will mirror the team
structure. If combat, level and UI agents never share a spec, the game
will have three incompatible assumptions about e.g. shard behaviour,
camera and HUD. Countermeasure: one shared feature spec + one integrator
(coordinator) + interface contracts written before parallel work starts.

---

## 5. "Hiring": defining and trialling a role (agent or human)

Eclipsia "hires" mostly by spawning agents, but the discipline is the
same as human hiring, and the evidence transfers: structured assessment
beats unstructured impression. A 2022 re-analysis (Sackett et al.,
*Journal of Applied Psychology*) puts corrected predictive validity at
~0.42 for structured interviews, ~0.33 for work samples, ~0.19 for
unstructured interviews [7][8]. Translation: a fixed brief + a real
trial ticket scored on a rubric beats "this agent/role felt good".

### 5.1 Role definition (write before spawning)

Every recurring role gets a one-page role card (file or skill section):

- **Purpose** in one sentence ("Owns Briarford ground/level readability
  so the plaza reads at gameplay zoom on a phone").
- **Decisions owned** (A in RACI) and **decisions never owned**
  (gates that stay with Neonyne/coordinator).
- **Inputs** (canon sections, specs, skills, tools, reference games —
  benchmark ≥3 reference games for substantial work).
- **Outputs** (exact artefacts + format + where they live).
- **Quality bar** (checklist/QC gate it must pass, §8).
- **Interfaces** (who it hands to, who it must consult, file/scope
  boundaries it must not cross).
- **Trial ticket** (the work sample, §5.2) and **rubric** (§5.3).

### 5.2 Trial ticket = work sample

- A reduced version of the real job: real constraints, real tools,
  incomplete information, a deliverable that can be judged without
  weeks of setup [9]. Example shapes: one prop set in-style at scale;
  one combat skill implemented + captured; one side-quest dialogue
  scene in voice; one level corner greyboxed + playtested.
- Timeboxed and scoped so failure is cheap. For human candidates this
  means short and paid; for agents it means one ticket, bounded tool
  calls, disjoint files.
- The trial tests the *role definition* as much as the agent: if two
  agents fail the same trial the same way, the brief/spec is wrong —
  fix the brief before spawning a third.

### 5.3 Evaluation rubric (score the same way every time)

Score 1–5, evidence-linked, no global impressions:

| Criterion | What "good" looks like |
|---|---|
| Correctness | Meets spec/canon; no invented canon/identifiers |
| Craft quality | Meets the discipline checklist (style, scale, performance…) |
| Consistency | Matches existing cast/world/system family, not just itself |
| Proof | Supplies capture/test/playthrough evidence, honest NOT RUN where unproven |
| Handoff | Report is complete: what, where, how verified, open risks |
| Scope discipline | Stayed inside file/scope boundaries; flagged, didn't freelance |

- **Promote** (role becomes standing, brief template saved), **revise**
  (role card/brief fixed, retrial), or **retire/merge** (function folded
  into another role). Record the decision; don't keep zombie roles.
- For a human hire (if Eclipsia ever hires): same loop — structured
  questions tied to the role, one short work sample, portfolio walk-
  through ("brief to final, what would you change now?"), rubric scored
  before discussion [7][9]. Never unpaid production work as a "test".

### 5.4 Onboarding pack (every spawn)

Subagents start with fresh context and know only their brief [10][11].
The brief is the onboarding. Minimum viable brief:

1. Objective (one outcome) + why it matters (pillar/chapter/gate).
2. Output format + exact file paths + report shape.
3. Tools/sources/skills to use (name the Eclipsia skills/workflows).
4. Boundaries: scope owned, scope explicitly *not* owned, gates.
5. Canon/spec excerpts or pointers — never assume shared memory.
6. Definition of done + QC gate + what evidence to return.
7. Stop/escalate conditions (blocker, canon conflict, gate needed).

Vague delegation ("research combat", "make Briarford good") reliably
produces duplicated work, gaps and inconsistent assumptions [10][11].

---

## 6. RACI for Eclipsia

RACI = **Responsible** (does the work), **Accountable** (answers for the
result, signs off — exactly one per row), **Consulted** (input before,
two-way), **Informed** (told after, one-way) [12][13][14].

Non-negotiable rules [12][13][14]:

- Exactly **one A** per deliverable/decision. Two As = nobody decides,
  or both decide differently. No A = orphan work.
- At least one R; keep Rs few and named (a role, not "the team").
- Cs are occasional and few (≤3–5); a C on every row is a bottleneck
  in disguise. Is are one-way and selective; everyone-informed = noise.
- Rows are deliverables/decisions (verb + object), not vague areas.
  10–30 meaningful rows per matrix; separate matrices per phase if needed.
- Check columns too: one role with A/R on every row is a single point
  of failure (in Eclipsia: watch the coordinator column).
- RACI is reviewed at gates and when roles change; a stale RACI is
  theatre. Attach it to the decision record/backlog, don't weaponise
  it for blame [13].

### 6.1 Eclipsia RACI (standing)

N = Neonyne, C = Coordinator, L = relevant Lead, S = Specialist(s),
Q = Independent QC/reviewer, W = Writer lead.

| Deliverable / decision | N | C | L | S | Q | W |
|---|---|---|---|---|---|---|
| Vision, pillars, identity (Elyra/cast look) | **A** | R | C | I | I | C |
| Canon/story change (within dark-fantasy vision) | I* | C | C | I | I | **A/R** |
| Canon/identity gate change | **A** | R | C | I | I | C |
| Roadmap & chapter scope (topic 10 + `../../studio/03-ROADMAP-P0-P1.md`) | I | **A/R** | C | I | I | C |
| Cycle tickets, agent count/roles/parallelism | I | **A/R** | C | I | I | I |
| Feature/system spec | I | C | **A** | R | C | C |
| Implementation (code/content in scope) | I | I | **A** | R | I | I |
| Code review / merge-to-mainline integration | I | **A** | R | R | C | I |
| Art `production` status (production-usable/placeable; maker conformance + technical validation, 58 §11A.1; no art-QC gate, PB-D14) | I† | I | **A** | R | C‡ | I |
| Art look/identity verdict (separate from `production` status; can reject/reopen) | **A** | R | C | I | — | I |
| Audio asset + mix | I | I | **A** | R | C | I |
| Listening verdict (audio final) | **A** | R | C | I | C | I |
| Device/FPS/touch verdict | **A** | R | C | I | C | I |
| Playthrough / QA sign-off claim | I | **A** | C | I | R | I |
| Chapter-ready claim (gate + playthrough + device) | **A** | R | C | I | C | C |
| Delete asset/material (hash/ref-verified; standing state: NOT approved, BOUNDARIES — needs explicit Neonyne go each time) | **A** | R | R | R | C | I |
| Delete canon/unique source | **A** | R | C | I | I | C |
| Publish/send/spend, GitHub push/PR/release/APK | **A** | R | C | I | C | I |
| Docs Space / roadmap mirror update | I | **A** | R | R | I | C |
| Digest to Neonyne (one per cycle) | I | **A/R** | C | I | C | I |

\* Writers may revise canon/story within the vision, recorded in
canon/docs and reported in the digest (Neonyne, 2026-12-27); identity
and gate changes still need Neonyne's explicit go.
† `production` use does not wait for Neonyne's verdict; that verdict
can still reject/reopen any asset at any time. Screenshots are sent
only when Neonyne asks (internal real-renderer capture is still
mandatory for visual work).
‡ Q re-runs deterministic/spec proof and QCs art-loading code
(58 §11A.1 matrix); Q never gives a look verdict or art gate.

How to use it: before a cycle, coordinator checks every ticket maps to
a row with one A; any ticket whose A is Neonyne is batched into the
digest as a clear decision ask (options + recommendation), never
sprinkled as per-agent questions. Any ticket with no row gets a row
first, work second.

Variants worth knowing: **DACI** (Driver/Approver/Contributors/Informed)
suits product decisions; **RAPID** suits irreversible ones. RACI is
enough for Eclipsia if the one-A rule holds; don't stack frameworks.

---

## 7. Scaling: when more agents help, and when they hurt

### 7.1 Human-team evidence (the shape transfers)

- Communication channels grow quadratically: n(n−1)/2. 5 people = 10
  paths, 10 = 45, 20 = 190. Brooks' law: adding people to a late
  project makes it later, because onboarding + coordination eat the
  gain [15][16].
- Research converges on ~4–6 for deep collaboration, 6–8 for autonomous
  product teams, hard ceiling ~10 before coordination exceeds value;
  Amazon's two-pizza rule (~6–10) is the same heuristic [16][17].
  Dunbar layers (~5 inner, ~15 trusted, ~50, ~150) are suggestive, not
  precise law — later re-analysis found very wide confidence intervals,
  so use them as shape, not scripture [15].
- Game teams grow in steps by phase: prototype 2–4 generalists,
  vertical slice 5–9 with first specialists, full production 10–30+
  dedicated disciplines, live-ops a smaller retooled crew [1].
  AAA at 300–700+ people is hyper-specialised with sub-leads and small
  cross-domain groups inside the mass [18] — the unit of work stays
  small even when the studio is huge.

### 7.2 Agent-team scaling (what is different)

Agents remove salary/meeting costs but add their own scaling laws:

- **Parallelism pays on breadth-first, independent work** (research
  facets, disjoint assets/files, separate regions/systems). It taxes
  tightly-coupled work (one combat feel, one plaza composition, one
  shared file) where integration is the real task [10][11].
- **Token/attention cost is real:** multi-agent setups use roughly
  15× the tokens of a chat interaction (~4× a single agent) in
  Anthropic's reported system [10]. Scale effort to complexity:
  simple fact = 1 agent; comparison = 2–4; complex divided work =
  10+ only with clearly divided responsibilities [10][11].
- **The bottlenecks move, they don't vanish:** coordinator synthesis,
  integrator merge/review queue, QC capacity, and Neonyne's decision
  attention become the constraint. Set concurrency by *accepted
  deliveries and the human decision queue*, not by how many agents
  can be spawned.
- **Context isolation is both feature and cost:** each subagent's
  fresh context prevents contamination but means every brief must
  carry objective, output format, tool/source guidance and boundaries
  [10][11]. Brief-writing quality is the scaling limit before agent
  count is.
- **File/scope ownership is the merge strategy:** disjoint scopes,
  one writer per file/area per cycle, interfaces specified up front.
  Two agents editing the same system "in parallel" is serial rework
  with extra steps.

### 7.3 Eclipsia scaling ladder

| Stage | Shape | Add agents when… | Stop adding when… |
|---|---|---|---|
| Prototype / proof | Coordinator + 2–4 specialists | A risky question needs a parallel spike | Questions are sequential (answer changes next ticket) |
| Vertical slice | Coordinator + leads + pods of 3–6 (≈16 capacity) | Slice has independent facets (level/combat/cast/UI) | Review/integration queue > maker output |
| Chapter production | Leads each running pods; QC scaled with makers | Content waves are templated by the slice (ruler exists) | Consistency rejections rise — fix template/brief, not headcount |
| Surge (Neonyne asks more, toward 64) | More pods, never bigger pods; extra QC + integrator capacity first | Backlog is deep, disjoint and well-specified | Digest/decision queue for Neonyne grows; acceptance rate falls |
| Live / post-launch (future) | Smaller retooled crew: content cadence + player data | — | — |

Scaling rules:

1. **Scale pods, not pod size.** Split at 6–7; give each pod its own
   accountable lead and interface spec.
2. **Scale QC/review with makers** (roughly 1 reviewer per pod, never
   the maker for code/proof). Unreviewed output is inventory, not progress.
3. **Scale integrator capacity before maker capacity** in a surge:
   second integrator function or stricter file ownership, else merges
   become the late project Brooks warned about.
4. **Watch acceptance rate, rework rate and escaped defects**, not
   agents spawned or files produced. If acceptance falls as count
   rises, the constraint is briefs/specs/consistency — fix those.
5. **Never add agents to a late, coupled, ill-specified task** to
   "catch up". Cut scope or sequence it; parallelism on confusion
   manufactures confident, inconsistent work faster.

### 7.4 Span of control

- Coordinator directly briefs ≤5 leads (current structure) — inside
  the ~5 high-coordination limit [15][16].
- Each lead runs ≤5–6 active specialists/pods at once; beyond that,
  split the domain or add a sub-lead function (e.g. environment vs
  characters under art-heavy phases).
- Neonyne's span is 1: the coordinator. Any structure that routes
  many agents' questions to Neonyne has failed, however fast it spawns.

---

## 8. Workflow: making a team for a cycle

1. **Inspect** — read roadmap/gate state, last digest, retro experiments,
   open blockers. What is the one playable outcome this cycle?
2. **Coverage check** — five functions + narrative/audio/QC owned?
   Gaps become role cards/trial tickets before production tickets.
3. **Decompose** — slice the outcome into pods/tickets with disjoint
   scopes, file ownership, interfaces, definition of done, QC gate.
   Benchmark ≥3 reference games for substantial new work.
4. **RACI check** — every ticket maps to a row, one A, named R,
   Cs ≤3–5, Neonyne-gated items batched as decision asks.
5. **Staff** — assign leads; leads spawn specialists with full briefs
   (§5.4). New/changed role → trial ticket + rubric first (§5.2–5.3).
6. **Run** — mid-cycle blocker sweep; conflicts up the ladder
   (Leading §Feedback and conflict below; ex-role 15 merged here); scope changes queued, not injected.
7. **Review + integrate** — non-maker QC, capture/playthrough/device
   evidence as the claim requires; coordinator integrates; honest
   PASS/FAIL/BLOCKED/NOT RUN per ticket.
8. **Digest + retro** — one digest to Neonyne in approved format;
   1–3 process experiments; role cards/RACI updated where reality
   disagreed with the chart.

---

## 9. Checklist (coordinator, before spawning)

- [ ] Cycle outcome is one player-visible sentence tied to gate/chapter.
- [ ] All functions owned; no orphan function, no maker=self-QC (code/proof).
- [ ] Pods are 3–6, one accountable lead each, disjoint file/scope map.
- [ ] Every ticket: objective, output format/paths, tools/skills,
      boundaries, canon pointers, definition of done, evidence, stop rules.
- [ ] RACI: one A per ticket; Neonyne As batched as decision asks.
- [ ] New role → role card + trial ticket + rubric ready.
- [ ] QC/reviewer capacity staffed before maker capacity.
- [ ] Concurrency set by acceptance/integration capacity, not spawn capacity.
- [ ] Benchmarks (≥3 reference games) named for substantial work.
- [ ] Digest slot and retro slot exist before work starts.

---

## 10. Handoffs

| From → To | Artefact | Must contain |
|---|---|---|
| Neonyne → Coordinator | Direction | Intent, constraints, gates; coordinator restates as roadmap/tickets |
| Coordinator → Lead | Pod brief | Outcome, scope/files, interfaces, RACI row, definition of done, QC gate |
| Lead → Specialist | Ticket brief | §5.4 minimum viable brief + role card + checklist |
| Specialist → Lead | Report | What/where, evidence (capture/test), PASS/FAIL/NOT RUN, risks, open questions |
| Maker → QC | Review package | Build/artefact + spec + evidence; QC verdict independent |
| Lead → Coordinator | Pod verdict | Integrated result, honest status, blockers, decision asks |
| Coordinator → Neonyne | One digest | Gate/Ch1 progress, Done, Proof, Visual, Review, Blocked, Next+ETA |
| Cycle → Next cycle | Retro + updated role cards/RACI/briefs | Experiments with owners; corrections written where future agents will read them |

Handoff rule: the receiver should be able to act without asking the
sender anything. If they must ask, the handoff — not the receiver — failed.

---

## 11. QC gates (team-making)

**Gates: NOT RUN 2026-12-28; owner = role 14; unblock = a staffed cycle run against the table below (independent code/proof QC, PB-D14).**

| Gate | Pass condition | Fail action |
|---|---|---|
| Coverage gate | Every function has a named owner this cycle | Create/assign role before production tickets |
| Brief gate | Ticket has objective/format/tools/boundaries/done/evidence | Do not spawn; rewrite brief |
| RACI gate | One A, named R, Cs ≤5, gates identified | Reassign; batch Neonyne decisions |
| Trial gate | New role passes trial ticket on rubric | Revise role card/brief and retrial, or retire role |
| Pod gate | Pod ≤6, disjoint scopes, one lead, playable outcome | Split pod or re-slice outcome |
| Scaling gate | Acceptance/rework stable as count rises; QC+integrator staffed | Freeze spawning; fix briefs/templates; add review capacity |
| Integration gate | Non-maker QC verdict + evidence for every claim | Ticket returns to maker; status stays FAIL/NOT RUN |
| Digest gate | One digest, honest statuses, decisions batched | Coordinator rewrites; no per-agent spam to Neonyne |

---

## 12. Anti-patterns

- **Headcount as progress** — reporting agents spawned/files produced
  instead of accepted, integrated, proven outcomes.
- **Two As / no A** — diffused ownership; both decide or neither does [13][14].
- **Everyone consulted/informed** — consultation overhead and noise
  dressed as inclusiveness [12][13].
- **Title-only roles** — "art director agent" with no decisions,
  outputs or quality bar defined.
- **Generalist stacking** — one role holding design+art+code+QA until
  quality caps and every queue waits on it [1].
- **Maker self-QC** (code/proof) — internal checks reported as readiness.
- **Big-pod scaling** — one 20-agent pod instead of four pods of five;
  quadratic coordination inside a single outcome [15][16].
- **Parallel edits, same files** — merge conflicts and silent overwrites
  sold as speed.
- **Zombie roles** — roles kept after their decision/deliverable vanished.
- **RACI theatre** — matrix written once, never reviewed at gates [13].
- **Neonyne as dispatcher** — routing agent management to the director
  instead of the coordinator.
- **Hiring by vibe** — unstructured impression over structured brief +
  trial + rubric [7][8]; for humans, unpaid production "tests" [9].
- **Adding agents to late coupled work** — Brooks' law with tokens [15].

---


## Leading the team (merged from role 15, 2026-12-28)

Role 15 is merged into this role; this section carries its unique
content. RACI/capacity truth stays §6–§7 above — leading applies it,
never forks it. Roles 01/16 point here.

### Who leads what
Neonyne (director): vision, identity, gates, taste verdicts — decides
the few big things, delegates the rest openly. Coordinator
(producer/integrator): tickets, sequencing, integration, one digest —
servant-leader to leads, hard-nosed about proof/scope. Leads: craft
domain + specialists, player-coach (standard, briefs, review,
unblock). Independent QC: verdict on work they did not make,
evidence-only, no diplomacy discount (code/proof; art `production`
status per 58 §11A.1, no art-QC gate — Neonyne look verdict is
separate and can reject/reopen).

### Situational leadership (per task, not per agent)
Instruct (new/risky/canon-adjacent: exact spec/files/checklist, small
ticket, tight review) → coach (proven once: goal+constraints+examples)
→ involve (proven specialist: method free within spec) → delegate
(standing role+rubric+gate: outcome+definition of done, digest only).
Delegating unproven work and instructing proven work forever are both
leadership failures; the same function can be delegated for props and
instructed for Elyra's identity.

### Five dynamics (Project Aristotle, agent translation)
1. Psychological safety → honest reporting: FAIL/BLOCKED/NOT RUN/
   "the brief was wrong" without penalty; thank the messenger, fix
   the system, never shoot the verdict. 2. Dependability → tickets
   finish with evidence or escalate with a named blocker/owner.
3. Structure & clarity → RACI + briefs + definition of done (§5–§6);
   ambiguity is a leadership defect. 4. Meaning → briefs name the
   pillar/chapter/player moment served, not just files. 5. Impact →
   digest leads with the playable difference + proof. Target: high
   safety + high standards.

### Director–coordinator contract
Neonyne: direction, ideas, identity/taste verdicts, gate go/no-go.
Coordinator converts to roadmap/tickets; reports Gate 1A + Chapter 1
progress, Done, Proof (PASS/FAIL/NOT RUN), Visual, Review, Blocked,
Next with ETA. Big decisions asked one by one, plain words, options +
"you decide" route; small details decided by the studio and reported.
Stop/hold/wrap-up stops work at once; resume needs explicit go; latest
direction supersedes earlier on the same point — name the change.
Screenshots only on ask (real renderer only); internal capture still
mandatory. Never ask Neonyne to do dev steps, control agents, or judge
internal checks as readiness; chapter-ready = gate + playthrough +
device proof only.

### Cadence (five session types, as written artefacts)
Daily coordination (blockers only, ≤15-min equivalent, feature-based)
→ unblocked owners; planning/refinement (against studio roadmap) →
ordered tickets + acceptance; review/playtest (non-makers inspect the
build) → evidence, feedback ≠ commitments; retrospective → 1–3 owned
experiments; decision session → decision record (options, decider =
RACI A, rationale, rejected). Every artefact: one purpose, named
owner, build/board attached, ending artefact — else status theatre.
Commit to less than capacity; leave slack for review/integration.

### Feedback (SBI) and conflict
Feedback = Situation–Behaviour–Impact + agreed next action, about the
artefact, with evidence attached; separate feedback from commitments
in reviews. Process conflict (how/who/when): resolve with RACI +
coordinator. Product conflict: RACI A decides; dissent recorded in
the decision record, then everyone executes the decision. Every
consequential decision: date, decider (RACI A), decision, rationale,
rejected options — stored where future agents will read it.

### Motivation, pace, crunch
Neonyne's motivation is protected by one digest, batched decisions,
and never making the director manage agents. Agent "motivation" =
clear briefs, fast honest feedback, visible impact in the digest.
Pace is set by acceptance + proof capacity, not spawn capacity; if
review/integration queue grows, freeze spawning and fix briefs.
Crunch (surge toward 64) only on Neonyne's ask, with QC+integrator
capacity staffed first (§7); sustained crunch that lowers acceptance
rate is a scope problem — cut scope, don't add agents.

### Leading one cycle (checklist)
- [ ] Cycle goal is a player-visible sentence; tickets map to RACI rows
- [ ] Briefs: outcome, scope/files, interfaces, definition of done, gate
- [ ] QC/integrator capacity reserved before makers land
- [ ] Blockers surfaced same cycle; decisions recorded with decider
- [ ] Review by non-makers; feedback separated from commitments
- [ ] Digest: playable difference first, PASS/FAIL/NOT RUN honest
- [ ] Retro: 1–3 owned experiments; role cards/RACI updated if reality moved

Gates (NOT RUN 2026-12-28; owner = role 14; unblock = §11 evidence): RACI gate (one A, named R, Cs ≤5), scaling gate (acceptance/
rework stable as count rises), honesty gate (bad news travels fast).
Anti-patterns: status theatre, RACI theatre, feedback as taste
without evidence, punishing FAIL reports, delegating unproven work,
coordinator as bottleneck for every pixel. Sources carried from
role 15: Hersey/Blanchard situational leadership; Google Project
Aristotle; cadence/feedback/conflict literature — full list in git
history of the deleted ex-role-15 file (merged into this role
2026-12-28).


## 13. Sources

1. Game development team structure by stage; five functions; prototype/
   slice/production/live shapes — https://www.juegostudio.com/blog/game-development-team-structure
2. Agent studio hierarchy (directors/leads/specialists), team orchestration
   pods, quality gates — https://github.com/bullish0x/GameStudio
3. Studio anatomy by project size; producer/QA roles — https://studiokrew.com/blog/inside-a-game-development-studio/
4. Studio organisation: directors vs executive producer, discipline leads — https://querychart.io/org-templates/game-studio-team-structure
5. How game companies structure disciplines and sub-teams — https://www.manillagames.com/game-development-companies/
6. Agent coordination/delegation map, typed escalation paths — https://git.tako.place/takotori/project-d/-/blob/62588d9c23d998e64f164c85a989b5553fb7d2ae/.claude/docs/agent-coordination-map.md
7. Interview design for game studios; Sackett et al. (2022) validities:
   structured ~0.42, work sample ~0.33, unstructured ~0.19 — https://www.playdawn.com/resources/library/interview-design-guide-for-games-studios
8. Structured interview vs work sample, incremental validity — https://clarity-hire.com/blog/structured-interview-vs-work-sample-test
9. Hiring a game programmer: problem-first brief, paid role-relevant
   work sample, portfolio limits — https://morvexagames.com/hire-game-programmer/
10. Anthropic multi-agent research system (orchestrator-worker, brief
    contents, effort scaling, ~15× token cost), summarised — https://nssa.io/tech/ai-agent-engineering-series-extra-multi-agent-research-system/
11. Coordinator-subagent pattern: fresh context, hub-and-spoke,
    observability/error handling — https://inexconnect.com/blog/claude-multi-agent-coordinator
12. RACI definitions and clean-matrix rules — https://riskwindowpm.com/resources/guides/raci-matrix
13. RACI common mistakes (multiple As, stale matrix, blame) — https://www.e-no.co/en/articles/raci-matrix-common-mistakes-and-how-to-avoid-them/
14. RACI faults: two As, no R, everyone consulted — https://haldeninstitute.com/library/raci-matrix
15. Brooks/Dunbar/network theory on coordination limits, with caveats — https://davidamitchell.github.io/Research/research/2026-03-12-team-size-limits-brooks-dunbar-network-theory.html
16. Team-size research synthesis (Hackman, Ringelmann, two-pizza, Brooks) — https://www.questworks.io/blog/right-team-size-research.html
17. Communication channels n(n−1)/2 and organisational growth — https://robmostly.online/blog/why-communication-gets-harder-as-organizations-grow
18. Development roles; AAA hyper-specialisation, small cross-domain groups — https://userpages.cs.umbc.edu/olano/493/roles.md.html

> Source quality note: [1][3][4][5][9] are practitioner/vendor guides —
> useful for shapes and role lists, not evidence. [7][8][15][16] report
> peer-reviewed/research findings with caveats. [10][11] summarise
> Anthropic's production report. Numbers above are labelled with their
> source strength; validate Eclipsia-specific thresholds (pod size,
> concurrency, acceptance rate) from cycle data, not from these pages.
