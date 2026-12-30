---
name: multi-agent-orchestration
description: >
  Parallel multi-agent / subagent orchestration for Eclipsia studio —
  lane splitting, disjoint ownership, briefs, heartbeats, IQC separation,
  stuck-loop breaker, Mue1/Mue2/Mue3 routing, honest status. Use when
  starting/restarting studio, fanning out lanes, or work stalls/duplicates.
  QC method = independent-qc; pipeline design = asset-pipeline-design.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Multi-agent orchestration (Eclipsia)

Owner rules 2026-12-30: max parallel, none idle, **no lane limit, no
token budget** (quality priority; 10M hard stop+upload still stands),
character making Mue1 only, no Blender, engine-look proofs only,
map-planner layouts, Space is hub, ping only Needs-you/blockers.
Roles: Mue1 orchestrator/code/pipeline/characters/QC gates;
Mue2 art/environment (no characters); Mue3 research/QC/acquisition.

## Split by disjoint ownership, not by topic vibes
- One lane = one deliverable + one owner + files nobody else writes.
  Overlap (two lanes editing same scene/atlas/skill) = merge pain and
  duplicate candidates; split by asset/folder/system instead.
- Critical path first: lanes must serve Slice Proof / pending owner
  decision. Anti-sprawl: no spec/bookkeeping refill lanes, prune
  stale, dedupe before spawning. Parallel ≠ busywork.
- Maker ≠ reviewer, always: IQC lane is a different agent than maker,
  named QC only. Three-reviewer loops for hero assets; scores honest,
  never inflated toward target.

## Brief contract (every lane, short, points to files)
Goal + done-definition, inputs/refs (exact paths), constraints
(owner locks that apply), output paths, proof required (in-engine
640 / temporal sequence / tests), report format (PASS/FAIL/NOT RUN,
defects upfront, candidate ≠ done). Self-contained: subagents do
not inherit transcript — include every fact they need, nothing more.
Stage-brief + reviewer-checks-disk: claims verified against files,
hashes, renders — not taken on report wording.

## Running the board
- Spawn independent lanes in one batch; dependent lanes wait for the
  artifact they consume (concept → model → IQC → integration).
- Heartbeat on start + on completion; quiet lane ≠ stuck lane —
  check last-activity before declaring stuck, report running time
  and last activity honestly, never fabricate progress/ETA.
- No polling loops: results arrive via handoff. Coordinator
  synthesises, dedupes, and restates the full deliverable — parent
  may not see child reports.
- Rule/direction change = audit all running lanes immediately, stop
  superseded work even if almost done, confirm stopped vs running
  with justification. "Stop" stops scoped work now, files preserved.
- Blockers surface immediately with options; Needs-you only when
  ready to judge (complete pics/options/QC, no placeholders).

## Quality loops without waste
- Fix loops max ~3 rounds; same defect 2 rounds or ≤2-pt gain =
  stuck-loop breaker: stop, fresh root-cause / change approach /
  owner call. Combine defects into one pass, no micro-fix chains.
- Temporal proof for anything moving; odiff/visual-regression so
  only changed packs go to IQC. Manifest per pack (sha/tris/draws/
  validator/IQC/licence) so lanes hand off data, not prose.
- Paid/credit/script-bearing work: owner go-ahead naming cost/risk
  first, receipt with job ID, recover never resubmit. Publish/
  spend/delete/force-push always owner.
- Hourly GitHub upload sweeps docs/skills/studio (gate blocks GLB/
  raw art/secrets/workflow); success to Space, failure pinged.
