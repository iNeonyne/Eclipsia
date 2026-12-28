# 39 — Agents Working in Parallel: Decomposition, Coordination, Integration

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. The verdict in one page; 1. When parallel helps vs hurts (evidence); 2. Topology: hub-and-spoke, never all-to-all; 3. Decomposition: a DAG, not a ticket pile; 4. Critical path and scheduling; 5. Contracts, stubs, and mocks: decouple before fan-out; 6. Shared state: a ledger, not a conversation; 7. Briefs and handoffs; 8. File ownership, isolation, and conflicts; 9. WIP limits and bottleneck management. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Precedence (audit order 1, 2026-12-28): latest Neonyne direction > canon §36/§32 > master process directive > owner Playbook (BOUNDARIES) > B-pilot (studio 02 §11 / Playbook 39 §19) beats older research-first / blocked-agent-prep sections.**

> Eclipsia Studio Playbook. How the coordinator + 5 leads + subagents work
> at the same time without colliding, duplicating, or producing volume that
> never becomes a finished game. Researched 2026-12-27 in four parallel
> tracks (evidence, decomposition/scheduling, coordination/conflicts,
> game-dev application) — this file is itself an example of the pattern:
> parallel readers, one writer, one synthesis.
>
> **Companions:** `roles/14-team-making.md`, `roles/15-team-leading.md`,
> `roles/16-agents-game-making.md` (topology, roles, ticket lifecycle),
> `studio/02-OPERATING-LOOP.md` (the cycle), `10-roadmap-…`
> (milestones/gates), `27-qa-playtest.md` (proof). This file covers only
> the parallelism mechanics those files assume.
>
> **Authority:** workflow reference, not canon. Master directive
> (`game/docs/MASTER_AGENT_INSTRUCTIONS.md`, canon
> §35) governs process; `gdd-canon.md` governs story/design. Current
> direction (Neonyne, 2026-12-27): **3D isometric, pixel-texture style,
> mobile-only Android, Blazium/Godot, Blender models.** Briefs must state
> direction explicitly until older docs are reconciled.
>
> **Evidence labels:** `[S#]` = source in §16. Vendor numbers and
> preprints are labelled. Thresholds marked *(Eclipsia proposal)* are
> starting values to calibrate from real cycle data (§13), not researched
> constants.

---

## 0. The verdict in one page

1. **Parallelise reads freely; parallelise writes only across disjoint
   ownership.** Research, benchmarking, code search, asset variants, and
   independent review fan out well. A Godot scene, Blender file, shared
   script, registry, or design document has exactly **one writer at a
   time**. This is the convergent finding of both the pro-multi-agent
   evidence (Anthropic's research system [S1]) and the sceptical evidence
   (Cognition: parallel writers make conflicting implicit decisions;
   multi-agent works when extra agents contribute intelligence while
   writes stay single-threaded [S2]).
2. **Task structure decides the sign, not agent count.** The largest
   controlled study (Kim et al., 180–260 configurations, standardized
   budgets) found centralized coordination **+80.8%** on decomposable
   tasks and **−39% to −70%** on sequential reasoning tasks — every
   multi-agent variant degraded the sequential ones [S3]. Adding agents
   to coupled work makes it worse, measurably.
3. **Parallelism buys wall-clock and breadth, at a token price.**
   Anthropic's multi-agent research beat a single agent by 90.2% on an
   internal eval while using ~15× the tokens of chat (~3.75× the single
   agent it beat); token usage alone explained ~80% of performance
   variance [S1]. Matched-compute coding studies find a single strong
   agent matching or beating multi-agent systems at up to ~3× lower cost
   [S4]. Budget tokens per ticket like money.
4. **The ceiling is serial work: integration, judgement, proof.**
   Amdahl's law: if planning + integration + QC verdict + Neonyne gates +
   device proof are 20% of a cycle, infinite workers cap speedup at 5× —
   before coordination costs, which grow with agent count (Brooks:
   pairwise channels = N(N−1)/2). The lever is shrinking the serial
   fraction with contracts, disjoint ownership, and automated checks —
   not raising N from 6 to 16 or 64 [S5].
5. **Most parallel failures are organisational.** MAST (1,642 annotated
   multi-agent traces): system design 44.2%, inter-agent misalignment
   32.3%, verification 23.5%; top modes are step repetition, unaware of
   termination, disobeying specification, weak verification [S6]. Vague
   briefs, no stop condition, and self-QC — not model intelligence.
6. **Finished-but-unmerged work is inventory, not progress.** Parallel
   production without matching QC/integration capacity grows a queue.
   Staff for the bottleneck; when review is full, producers help finish
   instead of starting more (§9).
7. **Neonyne never manages agents.** Coordinator owns count, roles,
   parallelism, tickets, integration order, and the one digest. Neonyne
   gates only: publish/send/spend, canon/identity, listening/device
   verdicts, resume-after-stop. Capacity (16 default, up to 64 on ask) is
   a ceiling, not a target.

**The one-sentence rule:** *fan out exploration and disjoint production
against frozen contracts; serialise shared decisions, shared files, and
integration; verify independently; measure accepted output, not activity.*

---

## 1. When parallel helps vs hurts (evidence)

### 1.1 The pro case — breadth-first research

Anthropic's production Research system: a lead agent plans, spawns
parallel subagents with separate context windows, synthesizes condensed
findings [S1].

- +90.2% vs single agent on their internal research eval (vendor-reported,
  internal eval, budgets not matched — carry the caveat whenever quoted).
- Parallel subagent + parallel tool calls cut research time up to 90% on
  complex queries: the wall-clock gain is real when subtasks are
  independent.
- Scaling guidance: simple fact = 1 agent, few tool calls; comparison =
  2–4 subagents; complex sweep = 10+ with divided responsibilities. Their
  early failure mode was spawning ~50 subagents for simple questions.
- Subagents save work to files and return short references, not raw
  transcripts — compression is the mechanism.

**Eclipsia fit:** benchmarking ≥3 reference games, tool/engine research,
lore/asset research, independent QC passes, genuinely different concept
variants. **Not** a justification for "5 leads therefore 5× faster
Chapter 1."

### 1.2 The controlled case — task structure decides

Kim et al., *Towards a Science of Scaling Agent Systems* [S3]:

- Decomposable task: centralized coordination +80.8% vs single agent.
- Sequential planning: every multi-agent variant −39% to −70%.
- Capability saturation: once single-agent baseline exceeds ~45% accuracy,
  added coordination gave diminishing/negative returns in their model
  (empirical threshold across their benchmarks, not a universal constant).
- Error amplification: independent (uncoordinated) agents amplified
  errors 17.2×; centralized coordination contained it to 4.4×. Unchecked
  parallel output propagates mistakes.
- Tool-coordination trade-off: tool-heavy tasks suffer disproportionately
  from coordination overhead under fixed budgets.
- Their predictive model chose the best architecture for 87% of held-out
  configurations — task properties (decomposability, sequential
  dependency, tool count) predict the answer; agent count does not.

### 1.3 The coding case — single writer is hard to beat

Matched-compute comparisons on SWE-bench-style work [S4]: a single
well-tuned agent matched or beat multi-agent systems, up to ~3× cheaper
and lower median latency; the same workflow run as sequential turns in
one context scored as well or better — **the workflow carries the gain,
not context separation**. Exceptions: document search, weaker/older
models that cannot sustain a long run, and tail latency (parallelism
improves p90 wall-clock at higher cost). Cognition's practitioner account
agrees: parallel subagents embed implicit decisions (style, naming, edge
cases, scale) that conflict — their Flappy Bird example: one agent builds
background/pipes, another the bird, each locally good, jointly incoherent
[S2]. Their updated position: read-only search subagents and
coder + independent-reviewer loops work; parallel-writer swarms do not.

**Eclipsia translation:** a gameplay feature touching shared scenes,
scripts, and state gets one strong writer. Parallelism's coding value is
wall-clock on disjoint modules plus independent review — not quality per
token. Two agents editing the same scene, tilemap, rig, or character =
implicit-decision collision.

### 1.4 Perception vs measurement

METR's early-2025 RCT: experienced developers took 19% longer with AI
tools while believing they were ~20% faster (METR marks the result dated;
directional lesson stands) [S7]. "Agents everywhere" feels like progress.
Measure cycle time to *verified* outcome (§13), never agent count, tokens,
lines, assets generated, or reports written.

### 1.5 Decision table

| Task shape | Parallel? | Shape |
|---|---|---|
| Breadth-first research, benchmarking, audits | **Yes** | Orchestrator + parallel readers, one synthesis |
| Disjoint files/assets, frozen contract/bible | **Yes** | Parallel makers, 1 integrator |
| Variants / best-of-N with clear rubric | **Yes** | Generate in parallel, judge serially |
| Independent QC / review / playtest | **Yes** | Fresh-context reviewer, never the maker |
| Read-only scouts feeding one writer | **Yes** | Scouts explore, writer decides |
| Same mechanical change, many folders | **Yes, after one exemplar** | Prove pattern once, then fan out |
| Tightly coupled scene/system/level coherence | **No** | Single owner, full context |
| Sequential decision chain (A→B→C) | **No** | Chain with gates, one owner per step |
| Both sides change shared type/schema/config/scene | **Not yet** | Shared part first, freeze, then split |
| Depends on an undecided decision | **Not yet** | Decide, write down, then split |
| Strong single agent already does it well | **Usually no** | Save the tokens |
| Simple/small task | **No** | Faster to do than to brief + review |

**The implicit-decision test** (ask before every fan-out): *what decisions
will each agent make silently, and where are they written down so they
cannot diverge?* If the answer is "in the brief/contract/bible, with
numbers," fan out. If "they'll figure it out," sequence under one owner.

---

## 2. Topology: hub-and-spoke, never all-to-all

```
Neonyne (director: direction + gates only)
   │
Coordinator (plan, contracts, ledger, integration order, digest)
   ├── Lead A Ground/Level ── subagents (own domain only)
   ├── Lead B Combat/VFX ──── subagents
   ├── Lead C Cast/Audio/UI ─ subagents
   ├── Lead D Perf/Release/Docs ─ subagents (+ Test/QC function)
   └── Lead E Writer ──────── subagents
```

Rules:

1. **One coordinator owns** plan, contract/canon decisions, task ledger,
   integration order, final digest. The coordinator does not also carry a
   heavy production load — coordinator saturation is a serial bottleneck
   (§9).
2. **Each lead owns one disjoint domain** and may spawn subagents only
   inside it. Leads run top-level in parallel so each can spawn maker/QC;
   a coordinator serially spawning everyone's QC becomes the critical
   path.
3. **No peer-to-peer negotiation between leads.** Cross-domain needs go up
   to the coordinator, who updates the contract/ledger and re-dispatches.
   Peer chat creates O(N²) channels, token inflation, and consensus drift.
4. **Subagents are leaf workers**, depth ≤2 (coordinator → lead →
   subagent). A subagent that needs work outside its scope reports it as
   a proposed ticket; it does not recruit peers.
5. **Cap active writers, not just agents.** Many readers/researchers;
   *(Eclipsia proposal)* ≤3–4 concurrent writers on coupled code, 1
   integrator at a time. Review capacity is the real limit: three agents
   produce three diffs someone must still read [S8].
6. **Effort scales with the dependency graph**, not the roster. 1
   sequential task = 1 agent; 2–5 independent tickets = 2–5 agents; ~12
   only for wide disjoint sweeps. Beyond DAG width, agents add queue and
   coordination cost, not speed.

Topology failure modes to watch: vague briefs → duplication/gaps;
supervisor bottleneck → everything waits on coordinator; hierarchy
"telephone game" → information loss per level (mitigate: durable ledger
artifacts, §6, not relayed summaries).

---

## 3. Decomposition: a DAG, not a ticket pile

Model the cycle's work as a directed acyclic graph: nodes are
deliverables, edges are genuine prerequisites. A task starts when its
predecessors are done; unrelated tasks are parallel candidates.

### 3.1 Rules

1. **Explore before decomposing.** Read-only scouts first: module
   boundaries, shared files, existing interfaces, contention points.
   Decomposition from memory invents false boundaries.
2. **MECE ownership:** every part of the objective covered once; no two
   active tickets mutate the same file/scene/asset.
3. **Edges must be real.** Ask "what artefact must exist before this can
   start?" Habitual ordering ("art before code because always") creates
   false dependencies and destroys parallelism. Contracts/stubs (§5)
   remove most false edges.
4. **No cycles.** If A needs B and B needs A, extract a shared contract,
   stub, or decision ticket that both depend on.
5. **Re-plan on divergence.** When a worker discovers a new dependency or
   invalid assumption, update the graph and notify affected lanes — do
   not let agents continue against stale assumptions.
6. **Partition by vertical value first:** one owner delivers a thin
   playable behaviour end-to-end (one enemy type: scene + script + asset
   hookup + test). Then subsystem/directory. Horizontal layers (all art,
   then all code, then all UI) only sparingly — nothing is playable until
   every layer joins, so integration risk concentrates at the end.
7. **INVEST tickets:** Independent, Negotiable, Valuable, Estimable,
   Small, Testable. One ticket = one verifiable deliverable, one owner,
   one main system/scene/asset family, fits one focused agent session
   without the whole project history. Split if it touches multiple shared
   scenes, several unrelated systems, or roughly >8–12 files *(proposal)*.
   Too-small tickets are also harmful: spawn + context + handoff + review
   overhead exceeds the work — batch tiny same-owner changes.
8. **Unestimable = spike.** Time-boxed, output is a decision, prototype
   evidence, or revised DAG — not production work by stealth.

Standard decomposition pattern:
`scout (read-only) → contract freeze → parallel implementation →
independent verification → integration → audit`.

### 3.2 Ticket fields (parallel-safe)

Every ticket that may run beside others declares:

```text
id / owner lead / objective (one sentence) / pillar served
depends_on[]            genuine prerequisites only
write_scope[]           files/dirs/scenes exclusively owned
do_not_touch[]          explicit exclusions, incl. integrator hotspots
contract                consumed/produced, with version (§5)
acceptance              binary PASS/FAIL criteria + evidence required
qc_by                   independent reviewer (named now, not later)
budget                  steps / time / tokens; stop condition
output                  artefact paths + handoff format (§7)
cut_order               what is dropped first if the cycle runs long
```

A ticket missing write_scope or acceptance is not dispatchable in
parallel. Vague tickets ("improve combat") are returned; testable tickets
("dash i-frames pass the timing test in playbook 07, proven by automated
test + capture") go out.

---

## 4. Critical path and scheduling

The **critical path** is the longest dependency chain; its length is the
shortest possible completion time even with unlimited agents. Zero-slack
tasks delay the milestone if they slip; accelerating side work does not
move the finish date.

Likely Chapter 1 chain (illustrative — recompute per cycle):

```text
identity/style contract → Elyra production asset + rig/animation
→ combat implementation against that asset → scene integration
→ independent visual/gameplay QC → fixes → capture/device proof
```

Parallel lore, props, UI exploration, or extra regions do not shorten
that chain unless they remove work or uncertainty from it. Do not
celebrate many completed side tickets while the critical chain stalls.

### Scheduling rules

1. **Ready-set dispatch, not rigid waves.** Maintain `ready / running /
   blocked / in-review / done` sets. Whenever capacity frees, start the
   ready task with the longest downstream chain (critical-path priority),
   then milestone value and risk. Hard wave barriers make the whole pool
   wait for the slowest straggler.
2. **Fan-in barriers only where synthesis needs all inputs** — final
   integration, comparative variant selection, milestone verdict.
3. **Protect the critical path:** strongest agent, earliest review,
   fastest unblocking, first claim on shared resources (integrator,
   renderer capture, device).
4. **Straggler handling:** unrelated branches proceed; time-box, split,
   replace, or explicitly descope the straggler. Never let one lane's
   silence stall the studio — heartbeat/stall detection (§11).
5. **Recompute slack** after major completions/slips; yesterday's side
   path becomes critical without announcement.
6. **One visible buffer** before a milestone instead of invisible padding
   in every ticket.
7. **Blocked ≠ idle.** A blocked agent reports BLOCKED immediately with
   the blocker named; its lead reassigns it to unblocked work (Chapter 2
   preparation included) instead of letting it wait. Scope discoveries
   become proposed tickets, not silent expansions.

### Batch vs pipeline parallelism — run both

- **Batch/fan-out:** many independent items, same operation — benchmark 3
  games, asset variants, audit separate directories, side quests against
  frozen lore, test separate scenes.
- **Pipeline:** items flow through stages —
  `design → build → independent QC → integrate → capture/proof`. While A
  is in QC, B is built, C is designed. Throughput is set by the slowest
  stage; adding builders before a saturated QC/integration stage only
  grows the queue (§9).

---

## 5. Contracts, stubs, and mocks: decouple before fan-out

Before parallel implementation, freeze the smallest contract that lets
both sides proceed independently:

| Domain | Contract contents |
|---|---|
| Godot scene | path, node names, signals, exported properties, groups, collision layers, animation names, resource types |
| Code | signatures, data schema, error/empty behaviour, state ownership |
| Art/Blender | dimensions, world scale, pivot/origin, orientation, naming, texture size/budget, palette/material refs, export format |
| Writing/UI | string IDs, required fields, tone/length constraints, missing-text behaviour |
| Audio | event names, loop points, format, loudness target, trigger contract |

Rules:

1. **One contract, one owner, versioned.** Briefs cite contract version +
   base state. Contract change mid-wave = stop affected workers,
   broadcast, re-dispatch. Finishing against stale assumptions is rework
   by design.
2. **Consumers build against an exact stub/mock**, including empty/error
   cases. A contract test proves both sides honour the same shape.
3. **Stubs are test doubles, not placeholders.** Named replacement ticket
   + removal check; never shipped, never counted as done, deleted once
   replaced.
4. **Hero-asset gate before batch art:** one representative asset approved
   at actual isometric camera distance, in-engine, on real ground/lighting,
   before parallel family production. Ten inconsistent variants are slower
   than one approved family produced in parallel.
5. **Shared libraries have one owner** — materials, atlases, lighting rig,
   ground-transition kit, UI theme, sonic identity. Parallel workers
   consume them; they do not fork them.

Decoupling pattern:

```text
lead freezes contract → producer builds real implementation
                      → consumer builds against stub in parallel
→ contract test → integrator swaps stub for real artefact
```

---

## 6. Shared state: a ledger, not a conversation

Chat history is not shared state. Use durable, structured, versioned
artifacts. Minimum blackboard *(Eclipsia proposal, adapt paths to studio
layout)*:

```text
ledger/plan.md        goal, facts, guesses, decisions, frozen contracts + versions
ledger/tasks.*        task records + state (coordinator-written)
ledger/ownership.md   path/glob → owner; read-only areas; integrator hotspots
ledger/status.md      coordinator digest source: state per task, blockers, next
handoffs/<task-id>.md worker report: status, files, evidence, concerns
```

Task record: `id, title, owner, lead, state, depends_on, write_scope[],
read_scope[], contract_version, branch/worktree, lease_expires, heartbeat,
output_paths[], done_criteria, qc_by, verdict`.

State machine, enforced by the coordinator — workers report, they do not
rewrite orchestration state:

```text
pending → claimed → running → reported → qc → approved/rejected
        → integrated → done        ↘ blocked / failed (with reason)
```

A worker saying DONE moves a task to `reported`, never `done`. Review does
not imply integration; approved work is integrated explicitly (§10).

Rules:

- **Single writer per shared file.** If many agents must log, each writes
  its own file (`events/<agent>.jsonl`); coordinator compacts. Shared
  append-only files otherwise block merges (`merge=union` in
  `.gitattributes` only where line order truly does not matter).
- **Decision log is append-only and coordinator-written.** Workers
  propose; coordinator records. Exceptions live in the ledger, not in a
  summary that omits them.
- **Record ruled-out paths** so another worker does not rediscover the
  same dead end.
- **Share decisions, isolate exploration.** Every worker gets: goal,
  canon constraints, frozen contract, ownership map, style/identity
  references, what is decided/ruled out, other lanes' objectives in one
  line each. Workers do not get: peers' raw exploration, long logs,
  unverified guesses, full chat history, secrets, unrelated domains.
  Isolation keeps contexts focused and stops one hallucination becoming
  team-wide fact; the ledger prevents the coherence loss isolation
  otherwise causes.
- **Claim before work**, with lease (§8), so two workers cannot take the
  same task. Coordinator deduplicates briefs by objective + write-scope
  overlap before dispatch; overlapping scopes = merge tasks or sequence
  them.

---

## 7. Briefs and handoffs

Vague delegation is the top parallel failure: duplicated work, gaps,
misunderstood scope [S1][S6]. Every parallel brief contains:

```text
TASK-ID / LEAD / BASE-STATE / CONTRACT-VERSION
OBJECTIVE     one sentence; what decision/artefact this enables
CONTEXT       paths/links; facts known/decided; ruled-out approaches;
              playbooks to read first (named files; checklist = ticket items)
SCOPE         write_scope[] (exclusive) / read_only[] / do_not_touch[]
TOOLS         use / avoid; sources; no publish/push/spend; no canon change
OUTPUT        exact format + path for large artefacts; summary + evidence back
DONE WHEN     verifiable criteria (tests, headless run, capture, validator, counts)
BUDGET        max steps/time/tokens; stop and report, don't guess
RETURN        DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
              + files changed, commands run + results, evidence paths,
                PASS/FAIL/NOT RUN/BLOCKED per claim, concerns, next step
```

- **Scale effort explicitly** in the brief (1 agent / 2–4 / wide sweep).
- **Handoffs are artefacts, not chat logs:** branch/commit or output path,
  gate command, one-line result. Large outputs live in files; the report
  carries lightweight references. Passing whole transcripts is the
  telephone game with extra tokens.
- **Clarification rule:** a worker missing a decision reports
  NEEDS_CONTEXT with the exact question and options; it does not invent
  canon, identity, or interface decisions to keep moving. The lead answers
  from the ledger or escalates to coordinator; unrelated lanes continue.
- **Termination criteria in every brief.** Not knowing when to stop is a
  top-3 multi-agent failure mode [S6]. "Done when X, evidence Y, budget
  Z" — all three, always.

---

## 8. File ownership, isolation, and conflicts

Two agents in one working tree = **lost update**: both read at t=0, the
second write silently overwrites the first, no conflict marker, both
report success. Most orchestration setups do not lock files by default.
Three preventions, in preference order: **(1) separate copies + deliberate
merge, (2) one owner/lock at a time, (3) version-check before save**
(refuse if changed since read; re-read and redo).

### 8.1 Ownership rules

- **One writer per `.tscn`, `.tres`, `.blend`, script, generated asset
  set, and shared document.** Split by files touched, not only by topic.
- **Integrator owns hotspots:** `project.godot`, autoload registration,
  input map, main scene composition, shared registries/indexes/barrel
  files, export presets, roadmap/canon docs, manifest/index files.
  Feature workers request hotspot changes via a small change-request
  ticket; they never edit them opportunistically.
- **Split large scenes into instanced sub-scenes** so level, props,
  encounters, and UI own separate files. Parallel level work = different
  sub-scenes/areas, never the same plaza scene. Other lanes deliver
  props/scripts/data as separate files for the integrator to place.
- **Blender partitioned by asset/collection**, one owner per `.blend`;
  downstream Godot work consumes a versioned export, not the live file.
- **Unique output paths per task** (`out/<task-id>/…`, variants named by
  task/seed). No two generators write the same PNG/scene path.
- Commit `.uid` and `.import` companions with their assets/scripts;
  move/rename through Godot-aware tooling so references stay intact.
  Never hand-edit UIDs or copy a scene file without regenerating UID.

### 8.2 Asset classes decide policy

| Class | Examples | Policy |
|---|---|---|
| Mergeable text | `.gd`, shaders, JSON/CSV data, text config | Normal branch/merge + tests |
| Structured but fragile | Godot `.tscn`, `.tres` | Single owner per scene; small sub-scenes; verify by opening/headless import after merge; clean text merge can still be semantically wrong |
| Opaque binary | `.blend`, `.kra`, audio projects | Exclusive lock, never parallel-edit same file; no merge exists |

Godot has no built-in file locking. `.tscn` text helps — different
children/properties often auto-merge — but node reordering rewrites large
regions (make it deliberate and announced), and line-merge can insert
conflict markers that make a scene unparseable. For binaries, Git LFS
`lockable` where available; otherwise the lease manifest (§8.3) is the
lock, enforced by the coordinator before dispatch.

### 8.3 Shared filesystem discipline

When subagents share one filesystem (no worktree isolation):

1. Disjoint write scopes are mandatory, checked before dispatch.
2. **Lease locks with TTL** for any unavoidable shared path: claim before
   edit, owner + expiry recorded, fail fast on conflict, auto-expire so a
   crashed agent does not wedge the file. Prompt-only "please don't
   collide" is not a concurrency mechanism.
3. Hash/mtime check before writing shared docs; atomic write via temp
   file + rename; never whole-file rewrite from a stale read.
4. **Forbidden in shared checkout:** `git add .`, branch switching,
   `git stash`/`stash pop` (stash belongs to the repo — one agent can pop
   another's), `git checkout -- .`, mass formatters/renames, deleting
   others' untracked files.
5. One Godot editor/headless import per project dir; parallel
   renders/exports get unique temp dirs and output names.

### 8.4 Git worktrees (when available)

Worktree per writing agent is the standard isolation: separate directory +
own branch, shared `.git` object store [S8][S9]. Name branches by
agent+task (`agent/ground/briarford-plaza`); agents never work on `main`.

Worktrees do **not** solve:

- **Merge-time conflicts** on shared files (changelog, registries, shared
  config): each branch fine alone, conflict on second merge.
- **Semantic conflicts:** clean merge, both test suites pass, combined
  result broken — branches disagree on signatures, units, data shapes,
  node paths. Git compares lines, not behaviour. Defence: frozen
  contracts (§5) + integrated testing (§10).
- **Shared machine state:** ports, local DBs, editor locks, render jobs,
  temp dirs, `.git/config`/hooks, stash. Assign per-worktree
  ports/temp/output; budget disk/RAM — 3–4 active worktrees is a practical
  cap on a small machine *(practitioner guidance)*.
- **Untracked files don't come along:** `.env`, import cache, local config
  copied deliberately or regenerated by a setup step in the brief. Never
  copy real secrets into worktrees an agent does not need.

Note the standing Eclipsia constraint: GitHub is a milestone archive
mirror; every push/PR/merge/release needs explicit Neonyne approval, never
force-push. Local branches/worktrees for isolation are a coordinator
decision; publishing them is not.

---

## 9. WIP limits and bottleneck management

Kanban pull principle: work enters a stage only when that stage has
capacity under an explicit WIP limit. Little's Law:
`cycle time = WIP ÷ throughput` — more started work means longer waits
unless throughput rises proportionally.

Theory of Constraints sequence: **identify** the bottleneck (queue grows
before it, idle after it) → **exploit** (never starve it; keep rework and
ambiguity out) → **subordinate** (WIP limits elsewhere) → **elevate** (add
reviewer/integrator capacity, automate checks, simplify entry criteria) →
**repeat** (the bottleneck moves).

Likely Eclipsia bottlenecks: independent QC, integration into the main
scene, renderer capture, coordinator decisions, physical device sessions —
not subagent count. Evidence agrees: high-AI-adoption teams merged ~2×
the PRs while review time rose ~91% [S10]; controlled multi-agent coding
ranged 21% faster to 39% slower with more volume and some quality
degradation [S11].

Starting WIP caps *(Eclipsia proposal — tune from §13 metrics)*:

- Per lead: 2–3 active writer subagents; more only for read-only fan-out.
- Per shared artefact: 1 writer. Integrator: 1 merge at a time.
- Awaiting independent QC: cap 5 slices. Awaiting integration: cap 3.
- Critical-path expedite lane: 1 item, explicitly displacing lower work.
- QC/integration at cap → leads stop starting production; agents shift to
  fixes, reviews, tests, contracts, critical-path unblocking.

**Add-an-agent test:** spawn only if there is a ready, disjoint, valuable
ticket *and* downstream QC/integration capacity. Otherwise the agent
creates queue, not progress. Spawning more agents to fix a coordination
problem is banned (§15).

---

## 10. Integration: serial, small, frequent

1. **One integrator, sequential merges.** Merge one approved slice at a
   time; run the gate; then the next. Never merge two untested branches
   together and debug the combination.
2. **Fail-closed deterministic gate before merge:** script exits non-zero
   on any failure; no live-API/random-port/time dependence. Headless
   import + startup smoke + script-error scan + relevant tests + asset
   validators + conflict-marker scan.
3. **Test the combination, not just the pieces** — semantic conflicts only
   appear integrated. Re-run proof on the integrated tree, in-scene.
   Only integrated, QC-passed work counts as Done; the game stays runnable
   after every integration.
4. **Small batches, integrated as soon as contract tests pass** — do not
   save integration for the end of a wave. DORA trunk-based guidance
   (small batches, frequent merge, few active branches, no integration
   phase) translated to Eclipsia: every cycle, no lead hoards unintegrated
   work [S12].
5. **Generated/lock files have one owner** who regenerates after merge
   (`*.import`, atlases, manifests, lockfiles). Workers do not hand-merge
   generated files.
6. **Integration failure is high-priority work** — it blocks the pipeline
   and reveals contract drift early. It jumps the queue ahead of new
   production.
7. **Cleanup is part of done:** remove worktree/branch, kill orphan
   processes, release leases, update ledger. Agents leave debris; debris
   is next cycle's collision.

---

## 11. Failure, recovery, idempotency

Production agent properties: durability, safe retries, timeouts/budgets,
observability, kill switch.

- **Checkpoint at step boundaries:** task state, files produced, hashes,
  next step. A crashed run resumes from checkpoint, not from scratch. The
  plan itself persists in the ledger so context truncation cannot lose it.
- **Idempotent writes:** doing it twice = doing it once. Deterministic
  output paths by task-id; check exists + hash before regenerating;
  generation jobs keyed by `task-id + seed + contract_version` so retry
  does not duplicate assets; side effects carry idempotency keys.
- **Retry policy:** transient (rate limit, network, lock held) → backoff
  + jitter + cap. Malformed/unauthorised/spec error → do not retry;
  return BLOCKED. Retrying a spec error manufactures confident wrong work.
- **Dead-letter, don't vanish:** failed/blocked tasks park in the ledger
  with error + evidence, lease released, partial outputs quarantined in
  `out/<task-id>/` — never half-merged into the main tree.
- **Stall/loop detection:** heartbeat + progress check; no progress for N
  steps → coordinator replans, or kills and re-dispatches with a corrected
  brief (Magentic-One outer/inner loop pattern [S13]). Step repetition is
  the #1 MAST failure mode [S6] — detect it mechanically where possible.
- **Budgets per task:** steps, tokens, wall-clock, retries. A runaway
  branch starves itself, not the studio.
- **Kill switch:** coordinator can stop a lane/wave and release leases
  without corrupting the shared tree — possible only because writes were
  scoped and partials quarantined. Neonyne Stop/hold = all building stops
  at once, exact state reported, resume needs explicit go.
- **Repeated failure rule:** same thing fails QC twice → stop retrying
  the approach; re-benchmark, re-scope, or cut, and say which in the
  digest. Reviewing better up front beats fix cycles.

---

## 12. Verification in parallel

- **Maker never self-QCs substantial work** (code, systems, proof claims,
  playthrough, performance/device). Art has no independent QC gate —
  maker checks style family, contrast, silhouette at gameplay zoom,
  palette discipline, clean export; Neonyne's look/identity verdict can
  reopen anything. Audio/device feel: agents measure and prepare;
  verdict is Neonyne's gate.
- **Fresh-context reviewer** who did not write the diff; models rate their
  own output higher. Different lens where it matters: correctness vs
  visual vs performance vs continuity.
- **Deterministic gates before LLM review:** headless import/run, tests,
  asset validators (scale, pivot, normals, UV, texture budget, collision),
  naming/UID/`.import` checks, real-renderer capture for visual work.
  LLM review judges what scripts cannot: style consistency, spatial
  readability, canon fit.
- **Batch QC in parallel:** one QC agent per lead pack, all spawned the
  same turn makers land — QC must not become a serial queue behind the
  coordinator.
- **Structured verdict:** `PASS | FAIL | BLOCKED | NOT RUN` + evidence
  paths + specific defects. "Looks good" is not a verdict. Rejected work
  returns to its owner with the defect list — not silently fixed by the
  integrator, which hides the maker error rate.
- **QC the integrated result again** after merge (§10), and playtest
  blind: interaction failures are invisible in code and in isolated
  assets.

### Build/test farm shape (no spend)

- **Fast lane, every ticket:** headless import + startup smoke, error
  scan, unit tests for deterministic systems.
- **Parallel shards:** asset validators, golden-scene captures, save/load
  and combat-math tests, dialogue/continuity lint, performance traces —
  sharded by scene/system so failures name an owner.
- **Limited heavy concurrency:** one full build/export at a time on the
  VM; cache engine/templates/imports. Unlimited Blender/build/test jobs
  create a hidden serial queue and resource failures.
- **Device lane is serial:** booked physical-device slots — install →
  smoke → route → 20–30 min thermal/frame-time capture → log bundle.
  Emulators do not prove thermals. Device proof is a scheduled resource,
  not an afterthought; sustained p95/p99 frame time, not average FPS.

---

## 13. Metrics: prove parallelism pays

Never report agents spawned, assets generated, lines written, or reports
filed as speed. Measure accepted, integrated outcomes per cycle:

| Metric | Definition | Reveals |
|---|---|---|
| Cycle time | Ticket start → integrated in playable build (median + p85) | Real wall-clock speed |
| Lead time | Artefact-ready → device-testable build | Integration/build bottleneck |
| Throughput | Accepted tickets/cycle, by lead and size class | Whether fan-out adds finished work |
| Parallel efficiency | Serial estimate ÷ (workers × wall-clock), comparable batches | Diminishing returns |
| Review wait / queue age | Finished work waiting for QC/integration | Coordinator/reviewer saturation |
| First-pass QC rate | Pass without rework ÷ submitted | Brief/contract quality |
| Rework rate | Reopened/QC-failed ÷ accepted; rework time ÷ total | Hidden cost of volume |
| Conflict rate | Merges with conflicts ÷ merges + resolution minutes | Ownership discipline |
| Escaped defects | Found in playtest/device after QC PASS, by severity | QC effectiveness |
| Asset acceptance | Accepted ÷ produced; style-drift rejections separately | Art-direction bottleneck |
| Cost per accepted ticket | Tokens/agent-time ÷ accepted tickets | Whether fan-out is worth it |

**Decision rule:** increase parallelism only if cycle time falls *without*
rework rate, conflict minutes, queue age, or escaped defects rising. If
throughput rises but queue age rises faster, the next agent is QC or
integration capacity, not another producer. Run internal A/Bs on
comparable batches (same asset family, serial vs parallel) before raising
standing caps — no external study measures isometric level coherence, art
consistency, or playfeel; Eclipsia claims need Eclipsia data.

### Observability minimum

Every task: id, parent-id, lead, owner, state, heartbeat, lease,
branch/worktree, base state, contract version, files changed, gate
results, QC verdict, tokens/time if available, blocker, next action.
Status is **derived from ledger + evidence**, not worker claims. One
coordinator digest per cycle (Gate 1A + Chapter 1 bars, Done, Proof,
Visual, Review, Blocked, Next) — never per-agent spam. Alert on drift,
not single events: repeated QC failure in a lane, rising conflict rate,
duplicate claims, lease expiries.

---

## 14. Game-dev parallelism map (Eclipsia)

Parallelise breadth; serialise judgement.

| Work | Parallel | Serial / single-owner |
|---|---|---|
| Research/benchmarks | Separate games/questions/tech | Synthesis + decision record |
| Props/environment | Families/variants after style lock; LOD/collision/UV/texture passes | Hero asset, palette/material library, scale/pivot conventions, look verdict |
| Levels/zones | Districts, interiors, encounter pockets, dressing in separate sub-scenes | Hub/main scene, streaming boundaries, nav, lighting rig, quest-critical layout |
| Code systems | Isolated abilities, enemy behaviours, UI screens, tools, tests — against frozen interfaces | Core architecture, shared state, input/camera/combat-feel loop, save format, autoloads |
| Writing | Side quests, barks, lore entries, continuity checks | Main-arc causality, character voice, canon, final polish |
| Audio | SFX families, ambience, stems/variants, cleanup, loudness | Sonic identity, final mix, feedback hierarchy, listening verdict |
| QC/review | Tests, validators, captures, continuity, traces, regression hunts | Final PASS/FAIL, playtest judgement, device/release verdict |
| Integration | Pre-checks only | Merge, semantic-conflict resolution, playable sign-off |
| Art direction | Production after hero/style approval | Taste gate: silhouette, palette, material, lighting, detail density |
| Playtest/fun | Bug-finding, telemetry clustering, synthetic input, regression | Fun, feel, difficulty, pacing judgement |
| Device proof | Build variants, log analysis | Physical hardware: sustained frame time, thermals, touch feel |
| Single scene/binary | Split into sub-scenes/data files | Exclusive lock; one owner at a time |

### Asset pipeline as a factory line (Blender → Blazium)

1. **Serial gate 0 — contract:** manifest per asset (name, scale, pivot,
   collision role, LODs, texture budget, palette, source/licence, status).
2. **Serial gate 1 — hero asset** approved in-engine at iso distance.
3. **Parallel production:** whole families per worker, own files, no
   shared `.blend`.
4. **Parallel deterministic processing:** separate Blender processes for
   pivot/UV/LOD/collision/naming/GLB export; one failure does not stop
   the batch.
5. **Parallel validation:** scale, floor contact, normals, manifold, UV
   overlap, texture memory, triangle budget, materials, collision;
   round-trip re-import + in-engine contact sheet.
6. **Serial gate 2 — family QC:** independent reviewer compares the family
   side-by-side for style drift; then integration.

### Lead staffing shape

- **Coordinator:** decomposition, contracts, integration queue, synthesis
  — protect this capacity; do not overload with production.
- **Ground/Level:** parallel zones/props after kit lock; serial hub scene,
  streaming, lighting.
- **Combat/VFX:** parallel abilities/enemies/VFX families against frozen
  combat interfaces; serial feel tuning.
- **Cast/Audio/UI:** parallel character assets, SFX/stems, UI screens;
  serial identity, mix, UI system.
- **Performance/Release/Docs:** parallel validators, traces, build
  shards, docs; serial device verdict, release build. Owns Test/QC
  function.
- **Writer:** parallel side content + continuity checks; serial canon,
  main arc, voice.

---

## 15. Anti-patterns (ban list)

1. **Maximum agents as a goal.** Coordination tax outgrows benefit; vague
   briefs duplicate research and overlap edits.
2. **Parallel work before contracts.** No interface/schema/style/hero lock
   = parallel rework.
3. **Many hands in one scene, `.blend`, material, or core script.** Split
   files or lock ownership.
4. **Long-lived branches / big-bang integration.** Conflicts and semantic
   breakage arrive together at the worst moment.
5. **Maker self-QC; "tests pass = done."** Passing tests does not prove
   mergeability, feel, or visual quality.
6. **Volume metrics.** Assets/reports up, accepted playable content flat =
   inventory, not progress.
7. **Finished work sitting unmerged.** Not in the playable build = does
   not count.
8. **Parallel variants before taste is locked.** Inconsistent families are
   slower than one approved family produced in parallel.
9. **Build-farm contention.** Unlimited heavy jobs on one VM = hidden
   serial queue + resource failures.
10. **Coordinator as sole memory.** Decomposition, decisions, and
    integration state live in durable files, not one agent session.
11. **Group-chat coordination.** Shared transcript as blackboard; peer
    negotiation; consensus drift.
12. **Spawning agents to fix a coordination problem.** Fix the contract,
    ownership, or queue first.
13. **Adding agents to a late, coupled milestone** (Brooks): ramp-up +
    coordination exceed added output; it gets later.
14. **Retry loops on spec errors; silent scope expansion; status by
    assertion.** All three manufacture confident wrong work.

---

## 16. Checklists

### Coordinator — before dispatch

- [ ] Task passes §1.5 table + implicit-decision test
- [ ] DAG current; dependencies real; critical path identified
- [ ] Contracts frozen + versioned; stubs where consumers would wait
- [ ] Write scopes disjoint; hotspots integrator-only; ownership map updated
- [ ] Briefs complete (§7): objective/context/scope/output/done/budget/return
- [ ] QC reviewer + integrator named; WIP caps have room (§9)
- [ ] Leases/worktrees/branches assigned; base state recorded
- [ ] Token/time budget per ticket; termination criteria explicit

### Worker — before reporting

- [ ] Stayed inside write_scope; hotspot needs reported, not edited
- [ ] Acceptance criteria run; evidence paths recorded
- [ ] PASS/FAIL/NOT RUN/BLOCKED per claim, honestly
- [ ] Output paths unique/idempotent; partials quarantined if blocked
- [ ] Handoff artefact written (§7); concerns named, not buried

### QC — verdict

- [ ] Fresh context; judged against acceptance + contract, not maker's summary
- [ ] Deterministic gate results checked, then judgement criteria
- [ ] Structured verdict + specific defects + evidence

### Integrator — merge

- [ ] One slice at a time; gate green before and after merge
- [ ] Integrated tree tested in-scene; game runnable
- [ ] Generated files regenerated by owner; cleanup done; ledger updated

### Coordinator — end of cycle

- [ ] Metrics recorded (§13); caps/topology adjusted from data, not feel
- [ ] One digest to Neonyne; blockers as options; gates named
- [ ] Ledger/decision log current; next ready-set dispatched

---

## 17. Sources

Evidence quality varies; vendor posts and preprints are labelled in text.
Numbers must not be quoted without their caveats.

- [S1] Anthropic, *How we built our multi-agent research system* (2025) —
  orchestrator-workers, +90.2% internal eval, ~15× tokens, effort scaling,
  parallel-call time cuts. https://www.anthropic.com/engineering/multi-agent-research-system
- [S2] Cognition, *Don't Build Multi-Agents* (2025) and *Multi-Agents:
  What's Actually Working* — implicit decisions, single-threaded writes,
  read-only subagents, coder+reviewer. https://cognition.com/blog/multi-agents-working
- [S3] Kim et al., *Towards a Science of Scaling Agent Systems*,
  arXiv:2512.08296 — controlled architectures × task structure; +80.8%
  decomposable, −39–70% sequential, ~45% saturation, error amplification
  17.2× vs 4.4×. https://arxiv.org/abs/2512.08296
- [S4] Matched-compute single vs multi-agent coding comparisons
  (preprints/secondary summaries, 2026) — single agent matches/beats
  multi at lower cost on SWE-bench-style tasks; workflow > context
  separation. Treat as directional, not settled.
- [S5] Amdahl's law / Universal Scalability Law / Brooks's law applied to
  agent teams — serial fraction caps speedup; coherence/communication
  costs grow with N. https://cloudparts.dev/concepts/amdahls-law/
- [S6] Cemri et al., *Why Do Multi-Agent LLM Systems Fail?* (MAST,
  NeurIPS 2025) — 1,642 traces; design 44.2% / misalignment 32.3% /
  verification 23.5%. 
- [S7] METR, early-2025 AI-experienced-OS-dev RCT — 19% slower, believed
  20% faster; marked dated by METR.
  https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- [S8] Practitioner guides to parallel coding agents with git worktrees —
  ownership briefs, review as bottleneck, worktree traps.
  https://wanodev.com/guides/parallel-agents-git-worktrees ·
  https://dev.to/nimblegate/git-worktrees-for-parallel-ai-coding-agents-what-they-fix-and-what-they-dont-4921 ·
  https://flaviocopes.com/parallel-agent-conflicts/
- [S9] Worktree isolation + frozen contracts + fail-closed gates
  (practitioner). https://umbrel.sbs/en/posts/run-multiple-ai-coding-agents-safely-git-worktrees/
- [S10] Faros/Workday AI-adoption telemetry summaries — PR volume ~2×,
  review time +91% (secondary summary; directional).
- [S11] CodeCRDT / concurrent-agent coding study, arXiv:2510.18893 —
  outcomes 21% faster to 39% slower, volume up, quality mixed.
- [S12] DORA, trunk-based development capability — small batches, frequent
  merge, no integration phase. https://dora.dev/capabilities/trunk-based-development/
- [S13] Microsoft Magentic-One — Task Ledger + Progress Ledger, stall
  detection and replanning.
  https://microsoft.github.io/autogen/0.4.4/user-guide/agentchat-user-guide/magentic-one.html
- [S14] OpenAI, *A Practical Guide to Building Agents*; Anthropic,
  *Building Effective Agents* — single agent first; sectioning/voting
  parallelization; orchestrator-workers; evaluator-optimizer with clear
  criteria.
- [S15] Kanban WIP/pull, Little's Law, Theory of Constraints; critical
  path method (CPM/PERT) — scheduling and bottleneck mechanics (§4, §9).
- [S16] Godot scene-merge / version-control practitioner notes — `.tscn`
  fragility, sub-scene splitting, UID/`.import` discipline, binary
  locking (§8.2).

*Open calibration questions for the studio (not decided here): standing
writer cap per lead, QC/integration WIP caps, token budget per ticket
class, and whether local worktrees are adopted for coupled code — all to
be set from §13 metrics after the first measured cycles.*

---

## 18. Autonomous game-design workflow (added 2026-12-28)

**Verdict:** automate production + verification, never direction/taste.
Evidence supports agents executing bounded, verifiable tickets; it does
not support autonomous game direction, story quality, or "fun" judgement.
Neonyne keeps identity/canon, publish/spend, device/listening/feel
verdicts, resume-after-stop. Design intent lives in 09; this section owns
the autonomous loop mechanics. Token caps: 74. Roadmap/gates: 10.

### 18.1 What evidence says [Sourced]
- Structured SOP roles + artefacts (MetaGPT) and executable feedback beat
  free-form agent chat; gains are on short coding tasks, tokens rise, UI
  work weak — relevant warning for iso ARPG. ChatDev: prototype-grade.
- DAG planner + controller + state manager (VillagerAgent, Minecraft)
  beat loose coordination; gains plateau ~4 agents, resource competition
  at 8. Ticket graphs + disjoint scopes, not ever-larger swarms.
- Tool interface > personas: SWE-agent's purpose-built search/edit/test
  interface beat shell-only by 10.7 pts (SWE-bench Lite). Invest in
  Blazium headless commands, logs, captures, harnesses before new roles.
- Critics need external evidence: intrinsic self-correction can degrade
  reasoning. Critic loops work grounded in tests/validators/captures/
  checkable rubrics, not another LLM's opinion.
- Simulated play finds measurable defects (stuck spots, exploits,
  unreachable content, coverage, difficulty estimates); it does not
  capture feel, story impact, readability, or fun. LLM self-play noisy +
  expensive: bug-hunting instrument, never final balancing.
- Hype check: GameGPT-style genre-template generation lacks convincing
  benchmark/ablation/cost proof — architecture inspiration only. MAST:
  41–86.7% failure across 7 multi-agent systems (repetition,
  reasoning–action mismatch, ignored specs, shallow verification).

### 18.2 The autonomous cycle [Proposal]
1. **Ticket contract first:** objective, pillar/spec link, allowed +
   forbidden paths/tools, output format, evidence required, budget,
   exit condition, rollback. Out-of-scope discoveries queue as tickets,
   never done opportunistically — drift is only measurable vs written
   scope. Missing canon/spec = clarification gate: escalate, never invent.
2. **Planner → executor → independent verifier**, joined by structured
   tickets, acceptance criteria, dependency DAG, state ledger (§§3,6).
   Maker never QCs own work; LLM judge only with binary rubric calibrated
   against independent labels, never sole gate for visual/final status.
3. **Executable gates, binary PASS/HOLD:** deterministic first (Blazium
   import/run, Autowork, save/quest golden JSON, nav/softlock bots,
   combat TTK/damage sims, perf monitors), then real-renderer screenshot
   goldens at fixed seed/resolution/time with small diff tolerance,
   baselines on same renderer. Two suites: capability (new Ch1 behaviour)
   + regression (must stay ~100%); start 20–50 goldens from real
   failures; every escaped bug becomes a permanent regression case.
   Never edit tests/acceptance/goldens to make a run pass.
4. **Checkpoint/resume:** durable state outside context — `state.json` +
   progress log + immutable acceptance list (agents flip only `passes`).
   Atomic write (temp→rename) per ticket: run ID, status, halt reason,
   tokens/time, files changed, next step. Commit per accepted ticket =
   rollback. Resume: read progress + log, smoke test first, pick ONE
   failing item. Idempotency keys on side-effecting steps.
5. **Four hard budgets, harness-enforced not model-judged:** cumulative
   tokens, per-turn cap, step/tool cap, wall-clock cap; check before
   each call with worst-case reserve. Token-reserve gate: never start a
   ticket unless reserve ≥ build + independent QC + digest; ~70% spend
   = no new tickets; ~90% = checkpoint + stop cleanly. Max 2–3 repair
   rounds; stop/escalate after 3 failed tactics, repeated near-identical
   calls, or an interval with no new evidence. Kill switch checked
   between tool calls. (Neonyne's 10M-token reserve is this gate.)
6. **Human-in-loop by risk tier:** reversible = run free + log; bounded
   = run + sample review; irreversible = pause. Approval hash-bound to
   exact action, saved in state (no idle process waiting); resume
   re-verifies hash.
7. **Observability, lightweight:** one JSONL trace per run (agent,
   ticket, tool calls, duration, tokens, retries, tests, approvals,
   halt reason) + per-cycle metrics (accepted tickets, cost/accepted,
   retry rate, regression pass rate). Alert on changes (looping, context
   growth, papered-over errors); redact secrets. Plain files + git
   before any framework/SaaS.
8. **Simulated personas as instruments:** scripted/deterministic bots
   first; LLM personas second, paired with game state + captures,
   reporting defects/metrics only.

### 18.3 Reject list
Autonomous creative director; genre-template game generation; large
free-chat swarms debating taste; LLM judges declaring art/story/feel/fun
final; self-play balancing without human calibration + scalar objective;
unbounded reflection/consensus/reviewer loops; unbounded "loop until
done" with model self-judging completion/budget; one giant session with
in-memory-only state; cherry-picked pass@k; exact 0% pixel-diff across
renderers; headless-blank screenshots as visual proof; all agents with
all tools/paths.

**Gates AU1–AU5 NOT RUN:** ticket-contract audit (scope/evidence/budget
present), checkpoint-resume drill (kill mid-cycle, resume clean),
budget-gate drill (reserve stops new tickets), golden-suite regression
(capability + regression pass rates recorded), simulated-play defect
yield (bot-found vs human-found). Numbers above labelled sourced/
proposal; calibrate from cycle metrics (§13).

Sources (2026-12-28): https://arxiv.org/abs/2310.08067 ·
https://arxiv.org/abs/2406.05720 · https://arxiv.org/html/2405.15793 ·
https://zi-yue-1129.github.io/ai-wiki/engineering/agents/metagpt/ ·
https://rillor.com/insights/why-multi-agent-llm-systems-fail ·
https://lyte-code.com/applied-ai/ai-c4-05-critic-and-refiner/ ·
https://manalens.dev/blog/ai-automated-playtesting ·
https://engineeringpath.vercel.app/ai-eng/agent-engineering/long-running-agents/ ·
https://ai.nal.co.jp/en/articles/agents-long-running-and-guardrails ·
https://www.codestreaks.com/guides/how-to-test-ai-agents ·
https://mr-rwdy.com/posts/orchestration-guardrails-and-tracing-keeping-agents-on-track ·
https://github.com/youichi-uda/godot-qa

## 19. Vibe-coding B pilot (Neonyne approved 2026-12-28, one cycle)

**Pilot, not permanent:** run items 1–14 below for one studio cycle,
report metrics (§19.4) in that cycle's digest, then keep/tune/drop by
evidence. No new Playbook; 39 owns lane/promotion/WIP/isolation mechanics,
09 §13C design/slice intent, 74 §10.1 cost/fresh-context/research-stop.
Pure vibe coding (accept AI output unreviewed) is for disposable spikes
only; reviewed + tested + explained AI work is studio production.

### 19.1 Two lanes + promotion gate
1. **Lane label on every ticket:** `Vibe Spike` (fast prototype/tool/
   variant, disposable, timeboxed, may not merge into production) or
   `Studio Production` (spec → ticket → small chunk → test/capture →
   independent review → integrator). Unlabelled = not Ready.
2. **Promotion gate:** a spike becomes production only after reuse/
   duplicate check, spec + acceptance written, tests/capture added,
   independent review, and a named rollback point. Otherwise delete it
   (hash/reference-verified, reported) or keep it labelled reference.
   "Worked in the demo" never promotes save/quest/combat/streaming code.

### 19.2 Slice focus, senses, traceability
3. **One playable slice focus (B, not hard freeze):** until Briarford
   wake → ford → first fight → sanctuary → Alba meal → Second Bowl is
   walked without teleports and proven on device, new production scope
   needs an offsetting cut. Research/model variants continue only if
   they unblock that slice or Neonyne directs them (override anytime).
4. **Agent senses harness before more agents:** one standard packet per
   gameplay ticket — deterministic input replay / walked route, real
   Blazium capture contact sheet, state/flag dump, draw calls/
   primitives/frame time, log scan, PASS/FAIL/NOT RUN summary. Agents
   coding blind is the main game-specific failure. No MCP/network
   editor service without separate security review + Neonyne go.
5. **Tiered traceability:** production tickets carry requirement IDs
   `R1…Rn`, each mapped to a test/capture/evidence line. Spike tickets
   use the short form only: question, timebox, keep/kill signal, expiry.

### 19.3 Flow: WIP, frozen proof, isolation, freshness, reuse, tests
6. **WIP cap by review capacity, not agent capacity (pilot numbers):**
   research ≤4 parallel; code production 2–3 lanes unless truly disjoint
   systems; art/model parallel by part with one integrator. Unreviewed
   queue growing = stop spawning, integrate/review first.
7. **Frozen-tree integration windows:** integration/QC runs on a frozen
   tree/hash; no lane edits shared surfaces during proof; every digest
   names tree/build identity. Count drift invalidates the proof.
8. **Isolation pilot:** code lanes prefer isolated worktree/lane folder,
   integrator merges one at a time with a semantic-conflict check after
   each merge. Shared scene/project/canon files stay single-owner.
   Local only — no GitHub push implied. Pilot one cycle; do not rebuild
   the studio around it yet.
9. **Fresh-context rule:** production executors start fresh with a lean
   brief + exact Playbook sections + external checklist (74); the long
   coordinator context is never dumped into workers. After compaction or
   repeated failed tactics, restart from ticket/state file.
10. **Reuse/duplication/refactor budget:** before code/model/research,
    search existing Playbook/model/code first and state "exists / gap"
    (tell Neonyne first where the standing rule requires it). Each cycle
    reserves a hardening slice: duplication removal, refactor, obsolete
    deletion, regression tests.
11. **Independent test ownership, core only:** for save/quest/combat/
    streaming/dialogue, acceptance tests are written or approved by the
    reviewer before/without maker code. Makers never weaken tests/
    goldens to pass; every escaped bug becomes a permanent regression.

### 19.4 Metrics, research stop, decision packets
12. **Metrics that matter (pilot report):** accepted tickets, tokens
    per accepted ticket, rework rounds, escaped defects, review-queue
    age, worst-view draw calls/primitives, walked-route PASS/FAIL,
    device FPS when run. Never agent count, lines, model count, or
    research pages as progress.
13. **Research stop rule:** research only when it unblocks a named
    ticket, prevents duplication, or Neonyne asks; list proposals to
    Neonyne first before adding Playbooks/models/tools; every research
    output ends with a "change / no change / ticket" decision.
14. **Neonyne decision packets:** one packet per verdict — pic/build,
    what changed, 2–3 options, recommendation, cost/risk, exact
    decision needed, "you decide" route. No code questions.

**GiantWaffle discipline (audit order 1):** every ticket carries the
touch/don't-touch map, design-doc pointer, CHANGELOG line and playable-by
cycle from `studio/07-BEHAVIOUR-TOUCH-MAP.md`; NOT-RUN aging
(`studio/04` §4) applies to VB/AU gates and all proof claims.

**Unchanged by this pilot:** Playbooks, independent code QC, proof
ladder, 10M-token reserve, Neonyne gates, no art-QC gate (maker checks
+ Neonyne look verdict), MCP/network services off, no GitHub/APK/
publish, no swarming the same file/scene/model (parts-only parallelism).

**Gates VB1–VB5 NOT RUN:** VB1 lane labels + promotion gate audited on
one cycle's tickets; VB2 senses packet produced for one gameplay ticket
(replay + capture + state + perf + log scan); VB3 WIP caps + frozen-tree
proof held for one integration window (digest names tree/build);
VB4 isolation pilot merge queue completed without semantic-conflict
escape; VB5 pilot metrics reported and keep/tune/drop decided with
Neonyne before any rule becomes permanent.
