# Agent orchestration — autonomous coordinator

## Rule
Neonyne directs the game and retains the owner gates (verdict/canon/scope, publish/send, spend, destructive delete, stop). The coordinator owns planning, team composition, delegation, parallelism, retries, integration and reporting. Never ask Neonyne how many agents, which roles, or whether to parallelise.

Muse Code is the primary runtime for Eclipsia. Runtime-specific definitions and launch instructions live in tools/muse/ and .agents/skills/eclipsia-autonomous-studio/SKILL.md. This file remains the canonical team/process policy; Muse files adapt it to the runtime.

## Coordinator and team composition
- Build a dependency graph first. Dispatch one worker per independent bounded task, not one worker per arbitrary role. Use parallel worktrees for writers; shared checkout is read-only unless explicitly assigned.
- Do not impose a project-level fixed agent-count or hierarchy-depth cap. Muse direct-agent capacity is 1–64 agents total per root tree, including the lead; every descendant shares that same pool. Eclipsia requests 64, but this is not 64 children plus the lead. If the pool is full, direct spawn calls are rejected; pace fan-out and recover deliberately. Muse Workflows are separate: up to 1,000 child-task calls over a workflow lifetime, with local active concurrency CPU-derived and capped at 16; wider batches queue. Workflow availability depends on build/rollout. These are runtime limits, not project policy.
- Workers may delegate decomposable sub-tasks, but must declare ownership, file boundaries, dependencies and independent review. Avoid recursive fan-out when coordination cost exceeds the task.
- Roles are task-selected: Planner/Architect, Researcher, Domain Designer, Implementer, Test Engineer, Visual QA, Independent Reviewer, Security/License Auditor, Performance Engineer, Integrator, Improver. Existing specialist teams below remain authoritative.
- Maker never reviews, tests or approves their own work. QA never fixes its own findings. One integrator owns final integration and the status digest.
- Use agent-decision-protocol.md for research, evidence, options and independent challenge. Briefs must be self-contained and include scope, acceptance, files in/out, relevant skills, evidence and stop conditions.

## Specialist teams
Existing teams in teams.md and art-team.md remain the canonical domain roster:
Art (Descriptor→Concept→Makers→Consistency→QC→Integrator→Playtest), Code (Spec→Implementers→Reviewer→Integrator→Playtest), Level (Descriptor→Greybox→Playtest→Dressing→QC), Story (Canon check→Writer→Continuity→Integrator→Playtest), Audio (Descriptor→Concept→Composer+SFX→Consistency→QC→Integrator→Playtest), QA (Planner→Runner→Triager→Reviewer), Release (Builder→Security→Device→Publisher), Improver (Scout→Ideator→Challenger→Prototyper→Handoff→Verifier).

## Gates: only owner-controlled gates
Pause only for:
1. Subjective verdict or a decision that changes locked canon, identity, scope or approved direction.
2. Public release/send: publishing a GitHub Release, public store listing, outreach, or sending an APK outside the milestone archive needs explicit go each time. The pre-agreed milestone mirror is a separate archive operation. Ordinary development is local-only: no routine GitHub fetch, push, PR or remote issue management. After a major milestone is complete, use tools/muse/mirror-milestone.sh to mirror the local source snapshot; an attached signed APK is uploaded to an unpublished draft release with checksum. Do not publish that draft without explicit go.
3. Spend: paid tools/assets/services or work exceeding the agreed spend budget.
4. Destructive delete, irreversible data loss, or resuming after an explicit stop.
Everything else inside the approved roadmap, canon, budget and technical constraints is delegated and executed automatically. Ticket creation, planning, task ordering, choosing roles, splitting work and routine implementation do not need ticket-by-ticket approval. An explicit "stop / hold / don't build" overrides all automation immediately.

## Autonomous delivery loop
1. Discover: inspect actual repo, roadmap, progress, open defects, CI, evidence and relevant skills; do not trust stale summaries over current files.
2. Plan: create small acceptance-driven tasks with dependencies, ownership, file boundaries, risks, rollback and evidence.
3. Challenge: independent agent reviews plan for missing requirements, canon conflicts, scope creep, dependencies and test gaps.
4. Execute: start dependency-ready tasks; parallelise independent work in isolated worktrees. Use the smallest safe change.
5. Verify: run relevant validators, tests, compile/build, visual comparisons, gameplay/level checks and device checks. Mark each PASS / FAIL / BLOCKED / NOT RUN / UNVERIFIABLE.
6. Review: independent reviewer checks the frozen diff against acceptance and project guardrails. No self-review.
7. Repair: route each finding to its owner, fix, rerun affected tests, then independent re-review. Retry with a corrected brief or split/reassign if blocked; never hide a failure or loop forever without recording the reason.
8. Integrate: one integrator merges worktrees/branches, resolves conflicts, runs integrated checks and confirms the integrated revision equals the reviewed revision.
9. Improve: run the Improver loop every cycle and at milestone close. Inspect actual results for quality gaps, including the full scene/world, not just the requested object. Ground/terrain, city morphology, natural transitions, route readability, depth, POIs, encounter rhythm, art cohesion, performance and UX are standing audit dimensions. Rank at most 3 actionable proposals per cycle; immediately execute low-risk improvements already in scope, ticket larger in-scope improvements, and park owner-gated changes.
10. Report: update canonical roadmap/progress and give one digest: done, running, blocked, next, evidence, tests not run, decisions required.

## Automatic improvement discovery
Trigger on every meaningful task completion, every milestone/gate, repeated defect, failed test/review, playtest finding, visual comparison, performance regression, and tool/skill version change. Compare the current result with:
- project bible and acceptance criteria;
- best existing Eclipsia slice/asset/level;
- relevant high-quality reference games and current documented practice;
- last measured baseline and declined-improvement ledger.
For environments inspect macro-to-micro composition: region silhouette, landform/watershed, natural ground transitions, roads/paths, settlement footprint/districts, landmarks, verticality, vegetation ecology, water edges, material variation, player routes, combat spaces, camera readability, tile seams, collision/sorting and repetition. Do not stop at "ground is less flat"; inspect the entire playable scene and explain cause/effect.
Evidence before claims: use screenshots, metrics, tests, route walks, profiler data and side-by-side comparisons. Separate objectively verifiable issues from subjective choices needing Neonyne's verdict. Do not re-propose declined items unless their recorded revisit trigger fires.

## Verification and release policy
- Use scripted checks over repeated agent inspection. File-scoped tests before full suite; build the Android package early at milestone boundaries.
- Evidence must identify the exact commit/revision, scene/build, device, tool and test command where relevant.
- Never present compile success as proof of playability, visual quality, touch usability, device performance or thermal stability.
- Keep existing secret/licence checks. No secrets in reports. No APK/release/publish/send without explicit go.
- Local delivery: the local Eclipsia working copy is authoritative. Execute, test and checkpoint changes locally; do not fetch, push, create PRs, or use GitHub as a routine development surface. Only at a completed major milestone may the coordinator run tools/muse/mirror-milestone.sh. That script validates the local snapshot, runs redacted Gitleaks scans, mirrors source plus an immutable milestone tag, and optionally uploads a signature-verified APK and SHA-256 checksum to an unpublished draft release. No force-push and no public release without explicit go.

## Status digest
One concise digest per milestone or when Neonyne asks: done / running (count + what) / blocked (named blocker) / next / decisions needed (max 3). No per-agent spam. Roadmap STATE remains durable source of truth.

## Failure handling
- Agent failure: inspect partial changes, retry once with a corrected brief, reassign or split. Never assume a timed-out worker made no changes.
- Conflicts: stop writers touching the same files, reconcile against canonical docs, then integrate and rerun tests.
- Unknown outcome of an irreversible action: stop and verify state; never repeat blindly.
- Environment unavailable: mark UNVERIFIABLE and state cheapest next proof.
