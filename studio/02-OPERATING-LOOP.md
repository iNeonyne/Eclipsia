# Eclipsia Studio — Operating Loop

> **Precedence:** see `OPERATING-CONTRACT.md` §1 (process authority; exact order there — do not restate). `workflows/BOUNDARIES.md` = playbook/subject ownership only.

> Companion to `00-CHARTER.md` and `01-ORG-AND-LEADS.md`.
> Playbooks at committed HEAD `123a049`: `workflows/` (119 topics,
> 01–120) + `roles/` (16 roles, 01–18) + `tools/` (27 tool files);
> finder `find_playbook.py` (132 routes) / `ROUTER.md`; overlaps
> resolved by `BOUNDARIES.md`. Parallel `workflows/` fix wave is
> mid-sync uncommitted (excluded from cycle-2 commit); its counts
> are not cited as committed.
> The loop runs itself. Neonyne is needed only at the gates in Charter §4.

## 1. The cycle

```
Direction → Playbook Scout sweep → Tickets → Benchmark (≥3 games)
   → Build (disjoint scopes) → Independent QC → Integrator
   → One digest → Next cycle
```

One cycle is one pass around that loop, ending in a digest. Cycles repeat
back-to-back — the studio does not stop between cycles to ask permission to
continue. It stops only when (a) the chapter is truly ready (§8), (b) a
genuine blocker needs Neonyne and no unblocked work remains, or (c) Neonyne
says Stop. After a Stop, resuming needs Neonyne's explicit go.

## 2. Direction

Input is Neonyne's direction (often short), the roadmap, and the previous
cycle's digest (failures, blockers, next steps). The coordinator restates
the cycle goal in plain words: what will be true at the end of this cycle
that is not true now, and how it will be proven. New ideas are judged
against the pillars (Charter §3); ideas serving no pillar go to the backlog
with the reason recorded, not into production. Big story/identity questions
are prepared as one clear decision with options and a "you decide" route —
they never block unrelated work.

**Playbook Scout sweep (role 17).** Before tickets are cut, the scout
checks the cycle's planned work against the Playbooks index: covered,
scattered, or missing. A missing playbook the work depends on becomes a
research ticket first (in depth, independently checked, indexed — role 17
§6); a gap the work does not depend on is scored into the gap backlog and
the accepted risk recorded. Small fixes inside an already-covered system
skip the sweep. Deep gap audits run at each milestone/gate. The scout
never re-proposes Neonyne-excluded research (localization, accessibility,
marketing, monetization), and research never silently displaces build
capacity — every addition names what it displaces.

**Standing rule (Neonyne, 2026-12-27): always update the studio as we add
Playbooks.** Landing a Playbook and syncing the studio are one change, not
two: index, ROUTER/finder routes, BOUNDARIES ownership, studio README
counts/newest line, `00`/`01`/`02` headers, lead ownership/RACI when it
changes, `STATUS.md`, and affected roadmap/tickets all update together
(checklist: `studio/README.md`; Scout role 17 §6 definition of done). A
Playbook whose studio sync is missing is not Done and does not pass QC.

## 3. Tickets

The coordinator and leads split the cycle goal into tickets. Every ticket
has:

- **Goal** in plain words, and the pillar(s) it serves.
- **One accountable lead** (RACI, `01-ORG-AND-LEADS.md` §4) and the
  specialist role(s) doing the work.
- **Disjoint scope:** exact files/scenes/assets/systems it may touch, and
  explicitly what it must not touch. No two tickets in a cycle share a
  scope; shared files get one named editor.
- **Playbooks to read first**, named by file (role + topic). Find them via
  `workflows/ROUTER.md` or
  `python3 workflows/find_playbook.py "<task>"` — never guess
  from memory. The playbook checklist becomes ticket items.
- **Touch map:** allowed/forbidden files/systems + escalation per
  `07-BEHAVIOUR-TOUCH-MAP.md`; no touch map = not Ready.
- **Definition of done:** binary pass criteria a stranger could mark
  PASS/FAIL, including the evidence to return (test output, real-renderer
  capture, measurement, playtest note).
- **QC route:** who independently checks it (code/systems/proof claims), or
  the maker-check list (art). Named now, not later.
- **Dependencies and cut order:** what it waits on, and what gets cut first
  if the cycle runs long. Every addition names what it displaces.

Tickets are sized so a specialist can finish and prove one inside a cycle.
Vague tickets ("improve combat") are sent back; testable tickets ("dash
i-frames pass the timing test in playbook 07, proven by automated test +
capture") go out.

## 4. Benchmark — at least three reference games

Before substantial work (new system, area, enemy/boss type, UI flow, art
family), the owning lead benchmarks **≥3 reference games** and records, in
the ticket or design note:

- what each reference does and why it works (with captures/notes, not
  memory);
- what Eclipsia **takes**, what it **adapts** to 3D-isometric touch play,
  and what it **rejects** and why;
- the resulting Eclipsia-specific numbers/rules that the build will be
  judged against.

Benchmarking is research, not copying: Eclipsia's identity, story, and style
stay its own. Small fixes and tuning inside an already-benchmarked system
do not need a fresh benchmark; the ticket says so explicitly.

## 5. Build — disjoint scopes, in parallel

Leads spawn specialists per the spawn rules (`01-ORG-AND-LEADS.md` §6).
Agents read their playbooks and existing scope first, then build:
Inspect → Research → Design → Prototype → Implement → Test → Capture →
Review → Improve. Greybox/blockout is a labelled internal step only —
never shipped, never counted, deleted once replaced (Charter §6). A blocked
agent reports BLOCKED immediately with the blocker named; its lead reassigns
it to unblocked work (Chapter 2 preparation included) instead of letting it
wait. Scope discoveries become proposed tickets, not silent expansions.

## 6. Independent QC

- **Code, systems, proof claims, playthroughs, performance/device results:**
  verified by someone who did not make them (Lead E's Test/QC function, or
  a named independent agent). The maker running their own tests is required
  but never sufficient. QC re-runs the ticket's pass criteria and reports
  PASS / FAIL / NOT RUN / BLOCKED with evidence.
- **Art:** no independent art-QC gate. The maker checks style family,
  contrast, silhouette at gameplay zoom, pixel-texture/palette discipline,
  and clean export; candidate art passing those checks is production-usable.
  **Neonyne's look verdict** can reopen anything, and identity choices are
  Neonyne's gate.
- **Audio and device feel:** agents measure (loudness, frame rate, thermals,
  input latency) and prepare listening/device builds; the final verdict is
  Neonyne's gate.
- FAIL is a normal result, not a disgrace: the ticket returns to the maker
  with the failure evidence, or is cut/re-scoped by the coordinator with the
  reason recorded. Nothing is marked PASS on hope.

## 7. Integrator and digest

One **integrator** per change — never its maker — integrates QC-passed work
into the game, resolves conflicts (escalating to the coordinator, never
last-editor-wins), and runs the smoke check: the game boots, the chapter
path still plays, no regressions in touched systems. Only integrated,
QC-passed work counts as Done.

The coordinator then sends **one digest** (never per-agent spam), in plain
words, in the approved format:

- **Gate 1A** and **Chapter 1** progress bars (with denominators);
- **Done** — integrated and QC-passed this cycle;
- **Proof** — PASS ✅ / FAIL ❌ / NOT RUN ⏳ / BLOCKED 🚧 per claim, with
  evidence;
- **Visual** — what changed on screen (real-renderer captures only when
  Neonyne asks for screenshots);
- **Review** — QC and playtest findings, including failures;
- **Blocked** — blockers, owners, and any Neonyne gate decisions needed,
  as clear options;
- **Next** — next cycle's goal and tickets, with ETA.

Docs, roadmap mirror, decision log, and the Docs Space are updated in the
same cycle as the work they describe (Lead E), not "later".

## 8. When a chapter is truly ready

The loop for a chapter ends only when **all** of these hold, each with
evidence in the digest:

1. Playable start to finish on a real Android device, final quality, **no
   placeholders** anywhere in the chapter.
2. Independent QC PASS on systems, content, and the full playthrough;
   playtest done by someone who did not build it.
3. Performance/device proof on target phones (frame rate, thermals, loads)
   and Neonyne's device verdict.
4. Art passed maker checks and Neonyne's look verdict; audio passed
   Neonyne's listening verdict.
5. Docs/roadmap/canon current; known issues listed honestly.

Until then the honest status is "not ready", however green internal checks
look. Publishing or sending the ready chapter is still a separate Neonyne
gate — ready does not mean released.

## 9. Stop, blocker, and failure handling

- **Neonyne Stop/hold/wrap up:** all building stops at once; the coordinator
  reports exactly what state everything is in (including partial edits) and
  waits. Resume needs explicit go (Charter §4).
- **Genuine blocker:** named in the digest with options and costs. The
  studio keeps working on everything unblocked; it only fully stops if no
  unblocked work remains.
- **Repeated failure:** if the same thing fails QC twice, the coordinator
  stops re-trying the same approach — re-benchmark, re-scope, or cut, and
  say which in the digest. Reviewing better up front beats fix cycles.
  Max 2–3 repair rounds per ticket (39 §18.2); then escalate/cut.

## 10. Autonomous loop mechanics (Playbook 39 §18, added 2026-12-28)

Automate production + verification, never direction/taste (09 §13B).
Neonyne keeps identity/canon, publish/spend, device/listening/feel
verdicts, resume-after-stop (§9, Charter §4).

1. **Ticket contract first** (§3 + `05` template): objective, spec link,
   allowed/forbidden paths+tools, evidence, budget, exit, rollback.
   Out-of-scope discoveries queue as tickets, never done opportunistically.
   Missing canon/spec = clarification gate — escalate, never invent.
2. **Planner → executor → independent verifier** via structured tickets +
   dependency DAG + state ledger; disjoint scopes, not bigger swarms
   (gains plateau ~4 agents). Maker never self-QCs; LLM judge only with
   binary rubric, never sole visual/final gate.
3. **Executable gates, binary PASS/HOLD:** deterministic first (import/run,
   Autowork, golden JSON, nav/softlock bots, TTK sims, perf), then
   same-renderer screenshot goldens. Capability + regression suites
   (20–50 goldens from real failures); every escaped bug becomes a
   permanent regression. Never edit tests/goldens to pass.
4. **Checkpoint/resume:** durable state outside context (`state.json` +
   progress log + immutable acceptance list), atomic writes, commit per
   accepted ticket, smoke-test-first resume, idempotency keys on
   side-effecting steps.
5. **Four hard budgets** (tokens, per-turn, steps/tools, wall-clock),
   checked before each call. Token-reserve gate: never start a ticket
   unless reserve ≥ build + independent QC + digest (Neonyne's 10M
   reserve); ~70% spend = no new tickets, ~90% = checkpoint + stop.
   Kill switch checked between calls.
6. **Human-in-loop by risk tier:** reversible = run + log; bounded =
   run + sample review; irreversible = pause for the §2 gate go,
   hash-bound to the exact action and saved in state.
7. **Observability:** one JSONL trace per run + per-cycle metrics
   (accepted tickets, cost/accepted, retry rate, regression pass rate).
   Plain files first; redact secrets.
8. **Simulated play = defect instrument only** (stuck/exploit/unreachable/
   coverage), deterministic bots first; never feel/story/fun verdicts.

Reject: autonomous creative director, genre-template generation, taste
swarms, self-play balancing, unbounded reflection/loops, in-memory-only
state, cherry-picked pass@k, headless-blank screenshots as proof.
Gates AU1–AU5 (contract audit, checkpoint-resume drill, budget-gate
drill, golden-suite rates, simulated-play yield) NOT RUN.

## 11. Vibe-coding B pilot (Playbook 39 §19, Neonyne approved 2026-12-28)

One-cycle pilot of items 1–14, then report + keep/tune/drop with
Neonyne before anything becomes permanent. Every ticket is labelled
`Vibe Spike` (disposable, timeboxed, never merges directly) or
`Studio Production` (spec → small chunk → test/capture → independent
review → integrator); promotion gate per 39 §19.1. Slice focus:
Briarford wake → Second Bowl walked + device-proven; new production
scope needs an offsetting cut, Neonyne-directed research/model work
excepted, Neonyne override anytime. Senses packet (replay/walked route
+ real capture + state/flag dump + draws/primitives/frame time + log
scan) on gameplay tickets before adding agents. WIP caps: research ≤4,
code 2–3 lanes, art/model by part + one integrator; frozen-tree proof
windows naming tree/build identity; isolation pilot (worktree/lane
folder, merge one at a time, semantic-conflict check, local only);
fresh-context executors; exists/gap check + hardening slice each cycle;
reviewer-owned acceptance tests for save/quest/combat/streaming/
dialogue; metrics = accepted tickets, tokens/accepted, rework, escaped
defects, review-queue age, worst-view draws, walked-route verdict,
device FPS when run; research stop rule; Neonyne decision packets.
Unchanged: gates, proof ladder, token reserve, no art-QC gate, MCP off,
no publish/GitHub/APK, parts-only parallelism. Gates VB1–VB5 NOT RUN. NOT-RUN aging (`04` §4) and GiantWaffle
discipline (`07-BEHAVIOUR-TOUCH-MAP.md`: design-doc pointer, CHANGELOG,
touch map, quick playable turnaround) apply every cycle of the pilot.

## Contract pointer (2026-12-28)

[OPERATING-CONTRACT.md](OPERATING-CONTRACT.md) is the canonical lifecycle and precedence contract. This file remains supporting process history; follow the contract where older instructions differ.
