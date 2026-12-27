# Eclipsia autonomous studio — Muse Code

## Purpose
Muse Code is the primary agent runtime for Eclipsia. The studio coordinator plans and executes approved in-scope work; specialist agents research, design, implement, test, review and improve in parallel where dependencies permit. This adapts the canonical team policy in skills/game_making_workflow/; it does not replace project canon or domain skills.

## Start here
1. Install and authenticate Muse Code using Meta's official documentation: https://dev.meta.ai/docs/muse-code
2. Open the Eclipsia repository and trust the project only after inspecting its scripts and hooks.
3. Run muse skills list and confirm eclipsia-autonomous-studio is discovered from .agents/skills/.
4. Validate the role definitions with python3 -m json.tool tools/muse/agents.json and bash -n tools/muse/run-studio.sh.
5. Run: tools/muse/run-studio.sh "Audit the current milestone and continue all approved in-scope work".

The launcher passes tools/muse/agents.json on every headless run, because Muse agent definitions are supplied per run rather than persisted globally. It requests execution capacity 64 by default; override with MUSE_EXECUTION_CAPACITY=8 or another value from 1–64. Active concurrency is still constrained by model, effort, account, CPU and runtime.

## Team design
The named agents in tools/muse/agents.json are selectable specialists, not a mandatory fixed-size roster. The lead assigns only roles needed for the dependency graph:
- Planning/research: studio-planner, research-scout.
- Design: level-designer, pixel-art-director, gameplay-designer.
- Implementation: unity-engineer.
- Verification: test-engineer, visual-qa, code-reviewer, performance-engineer, continuity-editor.
- Continuous improvement: improvement-scout.
- Integration/reporting: integrator.

A worker can further delegate independent subtasks when it materially helps. Every child needs a bounded deliverable, file ownership, acceptance and evidence. Parallel writers must use isolated worktrees. Reviewers and testers are independent from makers.

## Actual concurrency limits
"Unlimited subagents" is not a literal runtime capability. Eclipsia imposes no arbitrary team-size or hierarchy-depth policy: it can create as many useful task agents as Muse can support, queueing excess work. Meta's current Muse documentation states:
- Workflows can create up to 1,000 child tasks over one workflow's lifetime.
- Active workflow-child concurrency is CPU-derived and capped at 16.
- Direct subagent concurrency depends on model/effort and can be configured up to 64; default capacity is lower.
- Some workflow features depend on the installed build and rollout.

These are Muse platform limits, not project-imposed caps. Check current official custom agents, workflows and extending/automation documentation before changing runtime settings:
https://dev.meta.ai/docs/muse-code/agents
https://dev.meta.ai/docs/muse-code/workflows
https://dev.meta.ai/docs/muse-code/extending

## Automatic work loop
The coordinator must not merely write a plan and stop. For a substantial task it should:
1. Inspect repo state, canon, roadmap, progress, open defects, tests and screenshots.
2. Plan and independently challenge a dependency-aware task graph.
3. Start all ready independent tasks in isolated worktrees.
4. Test changes with the narrowest relevant validators first.
5. Run independent code, visual, level, narrative or performance review as applicable.
6. Route findings back to the maker; repair, retest and re-review.
7. Integrate reviewed work and run integrated validation on the frozen revision.
8. Run the continuous-improvement scan, including whole-scene/world improvements.
9. Update roadmap/progress and deliver one evidence-backed digest.

For a new level, inspect macro-to-micro: region silhouette, terrain and watersheds, ground/ecotones, roads, water, settlement/city morphology, landmarks, verticality, vegetation, POIs, route readability, encounter spaces, collision, sorting and streaming seams. Do not treat ground texture as the entire level.

## Automation boundaries
Automatic inside approved scope: research, planning, ticket creation, task splitting, role assignment, implementation, local commits, tests, review loops, documentation/progress updates and improvement proposals.

Still owner-gated: locked canon or identity changes, subjective final look/feel verdicts, scope expansion, paid spend, destructive deletion, publishing/releases, sending APKs, and resuming after a stop. Never commit secrets or paid assets. Never convert this setup into scheduled source pushes or releases.

## Notes
- Muse Workflows are preferred for parallel groups and dependent stages. If unavailable, use subagents and maintain the same explicit stage gates.
- Do not assume every worker inherits the lead's context. Include repo paths, canon, ticket scope, acceptance and evidence in each handoff.
- Prefer fewer useful agents over spawning every named role. Agent count is a means, not a quality metric.
- Never report PASS when a check was not run; use PASS / FAIL / BLOCKED / NOT RUN / UNVERIFIABLE.
