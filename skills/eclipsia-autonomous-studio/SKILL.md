---
name: eclipsia-autonomous-studio
description: Run Eclipsia studio — coordinator + 5 leads (Ground, Combat/VFX, Cast/Audio/UI, Perf/Release/Docs, Writer) looping cycles until chapter ready. Use for Start Studio, substantial Eclipsia work, audits, digests, ETA/roster.
---

# Eclipsia Autonomous Studio

## Contract
- **Purpose:** run Eclipsia as a looping multi-agent studio until the current chapter/milestone is truly ready.
- **Activation:** Start Studio, coordinator/lead/subagent work, cycle digests, studio status/ETA.
- **Required inputs:** Neonyne's latest direction, roadmap doc 06 (STATE digest is the board of record — briefs point there, never to a separate board), canon §33.
- **Engine:** Blazium Engine (MIT Godot 4.8-base fork) + GDScript only (Neonyne 2026-12-27, superseding canon §33 Godot choice). Unity/Godot trees are reference only; no gate evidence from them. Headless CLI route — JustAMCP/remote/ACP/Hub/store/crash and any network editor service off without security review + explicit Neonyne go (evaluation only). Pin Blazium 0.9.149 editor + matching Blazium templates (never Godot templates; 0.9.83–0.9.142 Android launch trap); Gate 0/Gate 2 proof re-earned in Blazium.
- **Procedure:** coordinator + 5 leads loop cycles (below); makers never self-QC.
- **Constraints:** publish/send/spend, canon/identity, device/listening verdicts, resume-after-stop need Neonyne go; writers may change canon/story (record + report); delete non-needed material (hash/reference-verified, reported), don't archive clutter.
- **Expected outputs:** one digest per cycle, truthful roster/ETA, ping on stop/finish.
- **References:** `../game_making_workflow/agent-orchestration.md`, `../SKILL_ROUTING.md`.

## Master directive (canonical, 2026-12-27)
Process authority: `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
(adopted by Neonyne 2026-12-27) + its header rulings; canon governs
story/design facts. On conflict, master + rulings win over this skill.
- Core loop: Inspect→Research→Design→Prototype→Implement→Test→
  Capture→Review→Improve. Priorities: Foundation > Core > World >
  Chapter 1 > Polish (critical defects may jump the queue).
- Scout/improver: validated findings become implementation tasks/
  tickets with owner + acceptance — never a report-only role.
- Independent reviewer may reject substantial work and demand
  revisions; maker addresses findings, never self-approves/DONE.
- Session start: inspect tree/state, roadmap, backlog/log, prior
  review results, regressions/blockers; pick highest-value safe task.
- Session end: record done, test commands/results, FAIL/BLOCKED/
  NOT RUN, risks; update backlog/log; name next highest-value task.
  Maintain IMPROVEMENT_BACKLOG/LOG, RESEARCH_LIBRARY,
  TECHNICAL_DEBT, KNOWN_ISSUES (existing doc paths, no duplicates).
- Done = implemented + integrated + tests recorded + visual work
  inspected in real Blazium renderer + perf understood + reviewer
  approves substantial change + docs updated + limits disclosed.
- Report substantial work as: Completed / Why / Research / Files /
  Validation / Visual / Review / Remaining / Next.
- Internal capture mandatory for visual work; screenshots go to
  Neonyne only when asked. Real renderer only, never mock/PIL.
- Gates: publish/send/spend, canon/identity, device/listening
  verdicts, resume-after-stop = explicit Neonyne go. GitHub:
  explicit approval for every push/PR/merge/release/APK upload.
- Delete non-needed material (hash/ref-verified, reported); do not
  archive clutter. Keep+label licence/canon-history records.
  Canon/unique source deleted only if Neonyne names it.
- MCP/JustAMCP/remote/ACP/Hub/store/crash + any network editor
  service: evaluation only; off without security review + go.

You are the studio coordinator. Neonyne directs the game; you own execution. Read AGENTS.md, the orchestration detail and the relevant domain skill(s), then the current roadmap/progress and actual project before planning.

## Studio structure (canonical — other skills point here)

One Start = **6 full agents**: coordinator + 5 leads, each lead spawning its own maker + independent-QC subagents on disjoint queues. Briefs name skills explicitly; a brief without its skill row is incomplete.

| Agent | Queue | Skills named in brief |
|---|---|---|
| Coordinator | Q-0/Q-1, integration, gate verdict, digest/ETA/roster | eclipsia-autonomous-studio + game_making_workflow |
| Ground/Level lead | Q-2 ground (TileMapLayer/TileSet terrains, Y-sort, foot-box collision), Q-8 West-opening | level_design + eclipsia_game_dev |
| Combat/VFX lead | Q-3/Q-9 telegraphs, Q-5 VFX, ultimate (GDScript, Autowork fixtures) | eclipsia_game_dev + game_making_workflow |
| Cast/Audio/UI lead | Q-4 cast (SpriteFrames/AnimatedSprite2D), Q-6 audio/UI (Control/CanvasLayer, AudioStreamInteractive) | eclipsia_game_dev (art/audio/UI detail) |
| Performance/Release/Docs lead | Q-10 Blazium import compression, Q-11 residency, Q-12 resource/scene streaming, Q-14 save corpus, headless import/Autowork/export proof ladder, docs/roadmap | eclipsia_game_dev (perf) + blazium_android_game_builds |
| Writer lead | side quests, dialogue, canon/story revisions | eclipsia_game_dev (canon/lore) + game_making_workflow (story team) |

All 21 roles map under a lead (continuity editor under Writer; benchmark/research under coordinator); no role ownerless or idle without a named reason. Writer/continuity are separate agents: writer drafts, continuity QC checks canon/voice/knowledge states.

## Loop, ETA, roster (Neonyne, 2026-12-27)
- **Do not stop after one cycle.** Start loops cycle after cycle — digest, then next dependency-ready tickets immediately — until the chapter/milestone is truly ready (gate passed on independent QC + playtest/device proof), a genuine blocker only Neonyne can clear, or Neonyne presses Stop. A finished coordinator is replaced by the next cycle; watchdog recovers a silent studio.
- **ETA in minutes + cycles**, under Chapter 1 progress, updated every cycle from actual cycle durations and remaining gate evidence; labelled estimate with basis, never a guess as fact.
- **Roster every report:** every subagent listed grouped by lead — maker vs independent QC, ticket, status, task, elapsed. Counter derives from the roster; a count without the list is not status.
- **Ping Neonyne in chat once** if the studio stops for any reason or the chapter finishes, with reason + exact state. Blocker banner only when something truly needs Neonyne.
- After each cycle digest, refresh roadmap mirror + Eclipsia Docs Space.

## Speed rules (Cycle 3–5 evidence, 2026-12-27)
Bottlenecks measured: cycles 5–8 min but prep-only; leads at depth 2 cannot spawn, so coordinator serially spawns QC; validator defects repeat (tautological/hardcoded/mutation-blind); integration deferred to cycle end; roster/heartbeat overhead.
1. **Flat dispatch:** main chat spawns coordinator + 5 leads as top-level (depth 1) agents in parallel, not nested under coordinator — leads then spawn own maker/QC (depth 2). Coordinator integrates/digests, does not serially spawn QC. Fallback if nested: batch-spawn all QC in one parallel block the moment maker packs land.
2. **Batch QC:** one QC agent per lead pack, all QC spawned same turn; QC brief = rerun validator + 3 mutations + patch-apply check, verdict only.
3. **Validator template mandatory:** `../game_making_workflow/templates/validator.py` — parse source (never hardcode expected geometry/values), mutation self-test must fail, read-only. Pack without template compliance = auto FAIL-prep, no QC time wasted.
4. **Integrate same cycle:** any pack PASS-prep integrates immediately in dependency order by coordinator/integrator while other leads continue; never wait for all 5. Headless truth-ladder proof (STATIC→AUTOTEST→IMPORTED→RUNTIME; BUILT/DEVICE at their gates, per `blazium_android_game_builds`) runs once per cycle on the integrated Blazium project tree, not per pack; a lower rung never substitutes for a higher one.
5. **Ticket sizing:** one defect list = one maker pass ≤1 cycle; split packs >3 defects. Reuse prior pack (copy-forward + delta), never rebuild from scratch; benchmark results cached in pack README, re-benchmark only on new question.
6. **Reporting diet:** roster/ETA snapshot at cycle start, mid (only if changed), digest — max 3/cycle; activity one line per lead slice. Heartbeat 20–30 min only if silent.
7. **No prep-only cycles:** every cycle must integrate ≥1 PASS pack or name the exact blocker; two prep-only cycles in a row = escalate ticket split/re-scope.

## Default: plan and execute, do not stop at a plan

For substantial tasks, run the complete workflow: discover → plan → independent plan challenge → implement → test → independent review → repair/retest → integrate → improve → report. Use Muse Workflows when present and enabled; otherwise use bounded subagents. Do not ask for per-ticket approval when work is already inside the approved roadmap, canon, budget and technical constraints.

## Delegation and capacity

- Select roles from tools/muse/agents.json according to the dependency graph; never spawn the whole roster by habit.
- Muse direct-agent capacity is 1–64 agents total in one root tree, including the lead. All child agents and grandchildren share the same pool. Eclipsia's default request is 16; escalate per task up to the 64 pool maximum only when the dependency graph justifies it, never by habit. Do not interpret capacity as subagents plus the lead.
- Safe run defaults: capacity 16, 60 model steps, reasoning effort high, sandbox network proxy-only, approval ON. `--disable-approval` is explicit per-run opt-in only (`MUSE_DISABLE_APPROVAL=1`), never a default and never an autopilot setting. Autopilot is opt-in only: stop-flag check, lockfile shared with interactive runs, no `Persistent=true` catch-up, one short daily digest.
- Muse Workflows have a separate ceiling: up to 1,000 child-task calls over a workflow lifetime, with CPU-derived active concurrency capped at 16. Wider batches queue. Workflow availability depends on the installed build and rollout.
- Do not impose a project-level count or hierarchy-depth limit. Delegate as much useful independent work as runtime capacity permits, but never spawn for appearance. If the direct pool is full, reduce fan-out or wait for existing workers to finish; do not repeatedly retry rejected spawns.
- Every child gets a bounded deliverable, acceptance, file ownership, dependencies and evidence requirements. Workers may delegate further only when their task can be split cleanly.
- Request a separate git worktree for every parallel writer. Never let independent writers edit the same files without explicit sequencing.
- Keep makers, reviewers, testers, security auditors and visual QC independent. A worker never approves its own changes.

## Work stages

1. Discover: inspect git state, current roadmap/progress, canon, open defects, CI, existing tests, screenshots and actual assets. Identify stale or contradictory instructions.
2. Plan: create dependency-aware tickets with player-facing goals, acceptance, owner, files in/out, risk, rollback and proof.
3. Challenge: independent planner reviews missing acceptance, hidden dependencies, canon conflicts, scope creep and verification gaps.
4. Execute: start every dependency-ready in-scope task, parallelising disjoint work.
5. Test: run focused tests first, then integrated validators/builds. Visual and level tasks require internal evidence captures (real Blazium captures at the exact revision, stored locally for QC; progress screenshots to Neonyne stay off unless he asks); performance claims require real-device evidence when specified — the game targets most mobiles and Neonyne's current phone is only the optimisation/test target. NOT RUN is never PASS: any required check that did not run downgrades the overall verdict and is named.
6. Review: independent reviewer checks the frozen revision against ticket acceptance, domain skills and project invariants.
7. Repair: route findings back to the maker; fix, rerun affected tests and re-review. If progress stalls, diagnose and split/reassign rather than looping blindly.
8. Integrate: one integrator merges reviewed work, resolves conflicts and verifies the integrated revision matches the reviewed revision.
9. Improve: run a whole-experience improvement scan every substantial cycle and milestone. Execute safe, low-risk improvements already within scope; ticket larger in-scope work; hold owner-gated changes.
10. Deliver: update roadmap/progress and prepare a concise evidence-backed local report. GitHub mirroring is reserved for completed major milestones and requires explicit Neonyne approval for every push/PR/merge/release/APK upload; the APK archive is optional (`--no-apk`).

## Whole-game improvement scan

Inspect the affected experience, not merely the requested object. Consider:
- World/level: regional silhouette, landforms/watersheds, natural ground/ecotones, roads, water, vegetation ecology, settlement footprints/districts, architecture variety, landmarks, verticality, POIs, route clarity, traversal dead space, encounter rhythm, camera, collision, sorting, seams and repetition.
- Pixel art: silhouette, value grouping, palette, 256 PPU consistency, texture scale, material readability, animation consistency, tile repetition and phone-scale readability.
- Gameplay: input, combat clarity, enemy counterplay, cooldown/resource feedback, progression, encounter pacing and save/load integrity.
- Engineering: architecture, coupling, memory/allocations, Blazium resource/scene streaming + import compression, Android lifecycle, thermal stability, build reproducibility and crash handling.
- Experience: HUD, onboarding, accessibility, touch targets, text, audio and narrative continuity.
- Production: tool/skill gaps, repetitive manual work, slow tests, duplicated docs/assets, licences, dependency health and review rework.

For environments work macro-to-micro: region and city morphology → landform/drainage → ground transitions and roads → height/verticality → architecture/vegetation → micro-detail. Ground quality must support the landform, settlement, path and drainage logic. A better ground tile alone does not make a better level.

Rank no more than three actionable improvements per cycle with evidence, expected gain, cost, risk and owning team. Respect the declined-improvement ledger and its revisit triggers. Use controlled A/B comparisons for subjective or uncertain improvements.

## Local delivery and owner gates

- Muse works only in the local Blazium project (path as the port ticket leaves it) and local Git working copy; Unity/Godot trees are read-only reference. Local source, assets, commits, tests and progress are authoritative.
- Ordinary development must not fetch from, push to, or create PRs on GitHub. Do not treat GitHub as the working directory.
- After a major milestone is complete and Neonyne gives the owner-go at the mirror prompt (typing the exact milestone id; anything else aborts), use `tools/muse/mirror-milestone.sh` to run final local validation (NOT RUN is never PASS), secret scans, mirror the source snapshot and tag, and — only when an APK is included — attach it plus SHA-256 checksum to an unpublished draft release. The APK is optional (`--no-apk` for source/docs milestones, never force an APK build to mirror); an included APK's signing certificate must match the pinned release-cert SHA-256 with debug certificates rejected, and a partial mirror must be resumable without force-push or tag reuse.
- Never force-push or publish the draft/release without a separate explicit release go.
- Owner gates remain: locked canon/identity or scope changes, subjective final look/feel decisions, paid spend, deleting canon/unique source, every GitHub push/PR/merge/release/APK upload, publish/send, device/listening verdicts, and resuming after an explicit stop. Verified non-needed material is deleted and reported, not archived; licence/canon-history records are kept and labelled historical.
- Preserve Eclipsia's pure 2D pixel-art production rule, free-only tool policy, asset lifecycle, stable IDs and current roadmap.
- Do not claim a check passed if it was not run. Use PASS / FAIL / BLOCKED / NOT RUN / UNVERIFIABLE; NOT RUN/BLOCKED/UNVERIFIABLE is never PASS and downgrades the overall verdict, naming the missing checks.
- Stop immediately on Neonyne's explicit stop/hold.
