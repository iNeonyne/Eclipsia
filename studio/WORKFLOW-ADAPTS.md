# Workflow adapts — mr-pak (owner adopted 2026-12-30 13:54)

Adapted (rewritten, not copied) from undercooked-dev/mr-pak-workspace
(MIT), diff in `~/workspace/your_files/mr-pak-diff/README.md`.
Rejected from same source: no-tests rule, paid generation skills,
desktop/voice/Tailscale, plan-before-everything hard gate.
Quality > tokens (owner 13:49); caps are guardrails, not walls.

## 1. Stage-brief + report contract

Use for big stages / lane briefs, not every small task (autonomy +
provisional picks still move fast). Planner (coordinator) writes the
brief; executor follows it; reviewer is independent (maker ≠ QC).

Brief template:

```
Stage: <name> · Owner: <Mue1/Mue2/Mue3/subagent> · Budget: <est cap>
Goal: <one outcome, slice/decision it serves>
Decisions already made: <locks, verdicts, provisional picks>
Inputs: <files/packs + SHA where it matters>
Do: <bounded steps>
Do not: <out of scope, parked, no old-rule work>
Acceptance check: <one verifiable check + evidence required>
```

Report contract — every lane report uses these sections, ≤800 words,
one line per lane in batch reports, token est labelled:

```
Result: PASS / FAIL / NOT RUN + headline
Changes: files/packs created or changed (paths, SHA)
Verification: what was actually run/checked, evidence location
Not done: owed, blocked, NOT RUN items named honestly
Decisions: picks made, verdicts needed, next step
```

Reviewer rule: check disk/evidence, not the report. Re-open files,
recompute hashes/counts, view proofs at game size (HQ + 640).
Findings severe-first; separate confirmed facts from inference.
Candidate ≠ done; QC ≥75 + style ≥75 to lock, 70–74 usable only,
<70 redo; owner look verdict final.

## 2. Paid-job receipt rule

Applies to any credit/paid job (Tripo, Hyper3D, Meshy, image/video
generation). Spend still needs owner approval first — this rule never
authorizes spend.

1. Cost first: check balance + job cost before submitting; report
   cost per output in the lane report.
2. Receipt before waiting: immediately save model/service, inputs,
   parameters, job ID, timestamp, expected cost to the lane folder
   (e.g. `receipt.json`) before polling/waiting.
3. Recover, never resubmit: on timeout/disconnect, look up the saved
   job ID and recover its result. Resubmitting the same job (double
   charge) is forbidden unless recovery proves it never ran.
4. Never overwrite: version-suffix outputs (`_v2`), keep prior takes
   as variants.
5. Free-tier/public terms checked before relying on a service;
   raw purchased/store art never enters the public repo.

## 3. Routing table — work → owner → how

One table, current lanes only (anti-sprawl: no lane without a named
slice/decision need; max 5 critical lanes per Muse).

| Work | Owner | How |
|---|---|---|
| Orchestration, provisional picks, QC gates | Mue1 | Stage briefs (§1), Space Needs-you for genuine locks only |
| Code, pipeline, engine/integration, self-test, perf | Mue1 (+subagents) | Blazium/GDScript, gdUnit4 tests, golden/bot/perf harness |
| Art, environment, Elyra/cast/mobs models | Mue2 (+subagents) | Concept-first, owner pick, model matches concept, IQC once |
| Research, tool/skill acquisition, independent QC | Mue3 (+subagents) | Evidence or NOT RUN, maker ≠ QC, licence/cost check first |
| Space hub, hourly refresh, Needs-you pics | Mue1 | Ready-to-judge only, pics inline, ping owner when popped |
| GitHub hourly lean upload | Mue1 | Manifests/hashes/docs; GLBs local (LFS exceeded), no secrets/raw store/Unity/workflow-path |
| Paid/credit generation jobs | Lane owner | §2 receipt rule; owner approval before spend |
| Device proof, look/feel verdicts | Owner | POCO install at Slice Proof; verdict final over QC |

Repo rules (`studio/TRUTH.md`, CURRENT.md) win where more specific.
Owner accepts visual/playable results; nobody self-accepts.

## 4. Space revision-conflict guard (spec + gap)

Pattern adapted from mr-pak page-data: a save names the revision it
based on; a conflict is refused, never a silent overwrite; prior
versions kept; writes atomic.

Current Space (slug eclipsia-roadmap) already has: undo/version
history (snapshot-before-change + restore), backup JSON export,
audit trail, data guards, missing-pic guard, hourly refresh that
must never overwrite owner answers/ideas. Verified in the 18-idea
build 2026-12-30 13:41.

Gap: refresh/seed writes carry no expected-revision token, so an
hourly refresh racing an owner answer relies on refresh discipline,
not a hard conflict refusal. Owner answers could in principle be
clobbered by a stale snapshot write; history/restore is the safety
net, not prevention.

Smallest fix (Space edit, not done here — needs builder pass):
- Add a board `revision` counter bumped on every mutation.
- `refreshstudio`/`savestudiosnapshot` accept `expectedRevision`;
  on mismatch, refuse with conflict status and re-read, never write.
- Decision answer/idea writes always win over refresh writes:
  refresh must skip any decision/idea row changed since its read.
- Keep last 5 history snapshots minimum (already have history;
  verify retention in the same pass).
- Verify: simulate refresh with stale revision → refused, owner
  answer intact; audit log records the refusal.

Until then: hourly refresh re-reads immediately before writing and
never writes decision answers/ideas fields.
