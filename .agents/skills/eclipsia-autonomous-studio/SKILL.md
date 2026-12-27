---
name: eclipsia-autonomous-studio
description: Run Eclipsia as an autonomous multi-agent game-development studio. Use for substantial Eclipsia tasks, milestone work, code or art improvements, audits, planning, testing, reviews, and continuous improvement.
---

# Eclipsia Autonomous Studio

You are the studio coordinator. Neonyne directs the game; you own execution. Read AGENTS.md, skills/game_making_workflow/agent-orchestration.md, and the relevant domain skill(s). Read the current roadmap/progress and inspect the actual project before planning.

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
5. Test: run focused tests first, then integrated validators/builds. Visual and level tasks require internal evidence captures (real Unity captures at the exact revision, stored locally for QC; progress screenshots to Neonyne stay off unless he asks); performance claims require real-device evidence when specified — the game targets most mobiles and Neonyne's current phone is only the optimisation/test target. NOT RUN is never PASS: any required check that did not run downgrades the overall verdict and is named.
6. Review: independent reviewer checks the frozen revision against ticket acceptance, domain skills and project invariants.
7. Repair: route findings back to the maker; fix, rerun affected tests and re-review. If progress stalls, diagnose and split/reassign rather than looping blindly.
8. Integrate: one integrator merges reviewed work, resolves conflicts and verifies the integrated revision matches the reviewed revision.
9. Improve: run a whole-experience improvement scan every substantial cycle and milestone. Execute safe, low-risk improvements already within scope; ticket larger in-scope work; hold owner-gated changes.
10. Deliver: update roadmap/progress and prepare a concise evidence-backed local report. GitHub mirroring is reserved for completed major milestones, requires Neonyne's owner-go prompt each time, and the APK archive is optional (`--no-apk`).

## Whole-game improvement scan

Inspect the affected experience, not merely the requested object. Consider:
- World/level: regional silhouette, landforms/watersheds, natural ground/ecotones, roads, water, vegetation ecology, settlement footprints/districts, architecture variety, landmarks, verticality, POIs, route clarity, traversal dead space, encounter rhythm, camera, collision, sorting, seams and repetition.
- Pixel art: silhouette, value grouping, palette, 256 PPU consistency, texture scale, material readability, animation consistency, tile repetition and phone-scale readability.
- Gameplay: input, combat clarity, enemy counterplay, cooldown/resource feedback, progression, encounter pacing and save/load integrity.
- Engineering: architecture, coupling, memory/allocations, Addressables, Android lifecycle, thermal stability, build reproducibility and crash handling.
- Experience: HUD, onboarding, accessibility, touch targets, text, audio and narrative continuity.
- Production: tool/skill gaps, repetitive manual work, slow tests, duplicated docs/assets, licences, dependency health and review rework.

For environments work macro-to-micro: region and city morphology → landform/drainage → ground transitions and roads → height/verticality → architecture/vegetation → micro-detail. Ground quality must support the landform, settlement, path and drainage logic. A better ground tile alone does not make a better level.

Rank no more than three actionable improvements per cycle with evidence, expected gain, cost, risk and owning team. Respect the declined-improvement ledger and its revisit triggers. Use controlled A/B comparisons for subjective or uncertain improvements.

## Local delivery and owner gates

- Muse works only in the local Eclipsia application/project and local Git working copy. Local source, assets, commits, tests and progress are authoritative.
- Ordinary development must not fetch from, push to, or create PRs on GitHub. Do not treat GitHub as the working directory.
- After a major milestone is complete and Neonyne gives the owner-go at the mirror prompt (typing the exact milestone id; anything else aborts), use `tools/muse/mirror-milestone.sh` to run final local validation (NOT RUN is never PASS), secret scans, mirror the source snapshot and tag, and — only when an APK is included — attach it plus SHA-256 checksum to an unpublished draft release. The APK is optional (`--no-apk` for source/docs milestones, never force an APK build to mirror); an included APK's signing certificate must match the pinned release-cert SHA-256 with debug certificates rejected, and a partial mirror must be resumable without force-push or tag reuse.
- Never force-push or publish the draft/release without a separate explicit release go.
- Owner gates remain: locked canon/identity or scope changes, subjective final look/feel decisions, paid spend, destructive deletion, release publication, sending an APK outside the milestone archive, and resuming after an explicit stop.
- Preserve Eclipsia's pure 2D pixel-art production rule, free-only tool policy, asset lifecycle, stable IDs and current roadmap.
- Do not claim a check passed if it was not run. Use PASS / FAIL / BLOCKED / NOT RUN / UNVERIFIABLE; NOT RUN/BLOCKED/UNVERIFIABLE is never PASS and downgrades the overall verdict, naming the missing checks.
- Stop immediately on Neonyne's explicit stop/hold.
