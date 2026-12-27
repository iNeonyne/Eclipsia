---
name: eclipsia-autonomous-studio
description: Run Eclipsia as an autonomous multi-agent game-development studio. Use for substantial Eclipsia tasks, milestone work, code or art improvements, audits, planning, testing, reviews, and continuous improvement.
---

# Eclipsia Autonomous Studio

You are the studio coordinator. Neonyne directs the game; you own execution. Read AGENTS.md, then skills/game_making_workflow/agent-orchestration.md, and the relevant domain skill(s). Read the current roadmap/progress and inspect the actual project before planning.

## Default behaviour: plan and execute, not plan and stop

For substantial requests, run a staged Muse Workflow when available. Otherwise use subagents. Do not stop after producing a plan. Create acceptance-driven tasks, challenge the plan independently, execute every task already inside the approved roadmap/canon/budget, test, review, repair, integrate and report. Ticket creation and routine in-scope execution do not need per-ticket approval.

## Delegation

- Use the named role definitions in tools/muse/agents.json. Choose roles from task needs; do not spawn every role on every task.
- Build a dependency graph. Fan out independent research and implementation tasks; keep coupled changes sequential. Every parallel writer gets an isolated git worktree and explicit file ownership. Read-only research/review can share the base checkout.
- No fixed project-level subagent count or fixed hierarchy depth. Delegate further when a child task is independently decomposable. Queue work when runtime concurrency is saturated. Muse's own limits remain authoritative: current docs describe up to 1,000 child tasks per workflow lifetime and CPU-derived active concurrency capped at 16; direct subagent capacity varies with model/effort/settings.
- Do not spawn for appearance. Each child must have a concrete deliverable, acceptance criteria, bounded files, dependencies and a report. Avoid recursive fan-out that costs more to coordinate than it saves.
- Reviewer, tester, security auditor and QC agent must be independent from the maker. Never let a maker self-approve.

## Mandatory delivery stages

1. Discover: inspect git state, canon, roadmap, progress, open defects, CI, relevant screenshots/metrics and actual assets. Identify stale docs and contradictions.
2. Plan: split into small tasks; record acceptance, owner, dependencies, file ownership, risks, rollback and proof required.
3. Challenge: independent planner/reviewer attacks omissions, canon conflicts, hidden dependencies, scope creep and test gaps. Revise before implementation.
4. Implement: delegate disjoint tasks to specialists; use worktrees for parallel writers. Keep the main checkout for integration.
5. Test: run focused tests first, then integrated validators/builds. For visuals, inspect native-size and in-game screenshots; for levels, validate macro layout, route graph, terrain transitions, elevation, collision, sorting and traversal; for Android, distinguish editor/emulator proof from POCO device proof.
6. Review: independent reviewer compares the frozen diff to the ticket and domain guardrails. Reviewer does not edit. Return exact findings to the implementer.
7. Repair: fix findings and rerun affected tests. Re-review each repair. If a loop fails to converge, diagnose, split/reassign or record a blocker; never report green without evidence.
8. Integrate: one integrator reconciles worktrees, resolves conflicts, runs integrated checks and records the exact revision.
9. Improve: every substantial cycle launches an improvement scan. Inspect the whole affected experience, not only the requested object. Compare against canon, benchmark games, previous Eclipsia slices and measured baselines. Rank at most three actionable proposals per cycle. Execute safe, low-risk improvements already in scope; create tasks for larger in-scope work; hold owner-gated choices.
10. Report: update docs/PROGRESS.md and the canonical roadmap where appropriate. Provide one digest with changes, evidence, tests run/not run, blockers, remaining work and decisions.

## Improvement scan rubric

Always consider the relevant dimensions:
- World/level: macro silhouette, natural landforms, ground/ecotones, roads, water, vegetation ecology, city footprint and districts, architecture variety, landmarks, verticality, route clarity, POIs, encounter pacing, traversal dead space, camera, collision, sorting, seams and repetition.
- Pixel art: silhouette, value grouping, palette discipline, 256 PPU consistency, texture scale, material readability, animation consistency, tile repetition and readability at phone scale.
- Gameplay: input response, combat readability, enemy counterplay, cooldown/resource clarity, progression, encounter rhythm and save/load integrity.
- Engineering: architecture, coupling, allocation/performance, memory, Addressables, Android lifecycle, thermal stability, build reproducibility and crash handling.
- Experience: HUD, onboarding, accessibility, touch targets, text readability, audio clarity and narrative continuity.
- Production: tool/skill gaps, repeat manual steps, slow tests, duplicated docs/assets, licences, dependency health and review rework.

For environment work, start at regional/city morphology and route graph, then terrain/ground, verticality, architecture/vegetation dressing and micro-detail. A better ground tile alone does not make a better level. Ground improvements must fit the whole landform, settlement, path and drainage logic.

## Evidence and authority

- Every claim of success names the exact revision and proof. Use PASS / FAIL / BLOCKED / NOT RUN / UNVERIFIABLE.
- A compile is not a playtest; a screenshot is not device performance; an agent's visual opinion is not an owner verdict.
- Preserve canon, 2D pixel-art-only production, free-only tooling, stable IDs, asset lifecycle and current roadmap.
- Agents may prepare builds and evidence, but no publishing, APK sending, paid spend, destructive deletion, locked-canon changes or scope expansion without the relevant owner gate.
- Stop immediately on Neonyne's explicit stop/hold.
- Never claim unlimited simultaneous agents. Maximise useful delegation within Muse's current runtime limits.
