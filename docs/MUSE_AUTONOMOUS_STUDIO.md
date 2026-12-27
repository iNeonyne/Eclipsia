# Eclipsia autonomous studio — Muse Code

## Operating model

**Local first. GitHub is an archive mirror only.**

Muse Code works against the local Eclipsia Unity project and the local Git working copy. It does not use GitHub as its development workspace, does not fetch at the start of ordinary sessions, and does not push every ticket or create routine PRs. Local commits, branches, tests, assets and progress are the authoritative development state.

Only after a major milestone is complete does the team mirror that milestone to GitHub. Every mirrored major milestone includes its signed APK; the mirror script uploads the APK and SHA-256 checksum to an unpublished draft GitHub release. It is not a public release until a human publishes it.

## Install and authenticate

On Linux/macOS:

    curl -fsSL https://dev.meta.ai/install.sh | bash
    muse --version
    cd /path/to/Eclipsia
    muse

On first run, trust the Eclipsia workspace and authenticate with the account or API-key flow you use for Muse. Model use follows that account's quota and billing; installing the CLI does not make inference unlimited.

Official installation and usage: https://dev.meta.ai/docs/muse-code

## Run locally

From the local repository root:

    tools/muse/run-studio.sh "Audit Eclipsia's current milestone, fix approved defects, test, review and improve"

The runner:
1. Uses the current local working copy, branch, commits and uncommitted changes.
2. Loads project instructions, Muse skill, custom child-agent definitions and the task contract.
3. Runs Muse headlessly with the OS sandbox still enabled and a bounded model-step count.
4. Delegates independent tasks to child agents/workflows; writing children should request isolated Muse-managed worktrees.
5. Runs local validators and self-tests after Muse exits.
6. Leaves all source changes and commits local. There are no GitHub fetches, pushes, PRs or APK uploads in this routine path.

Muse Code is also available interactively: `muse` from the local Eclipsia directory. The same project rules, skills and hooks load after workspace trust.

## Resource settings

Supported environment variables:
- `MUSE_EXECUTION_CAPACITY`: 1–64 agents in the root direct-agent tree, including the lead. Default 64. Every descendant shares the same pool.
- `MUSE_MAX_MODEL_STEPS`: model-step ceiling for a single headless run. Default 180.
- `MUSE_REASONING_EFFORT`: Muse reasoning level. Default ultra.
- `MUSE_SANDBOX_NETWORK`: unrestricted, proxy-only or restricted. Default unrestricted for remote reference research. The OS filesystem sandbox remains on.
- `MUSE_VERIFY_AFTER_RUN`: default 1; set 0 only when you intentionally want to skip post-run local validators.
- `MUSE_REQUIRE_CLEAN`: default 0. Set 1 for scheduled runs so autopilot skips when local manual changes are uncommitted.

Muse direct-agent capacity is 1–64 agents in the root tree, including the lead; the default is 8, and Eclipsia explicitly requests the maximum 64. Every descendant shares that pool and the host scheduler may queue accepted children. Muse Workflows are separate: up to 1,000 child-task calls over a workflow's lifetime, with CPU-derived active concurrency capped at 16. The team has no project-level fixed headcount or nesting cap; work is limited by the Muse runtime and model quota. Enable Workflows to `auto` under `/settings` → Tools → Workflows when available; otherwise the coordinator uses direct subagents.

## Built-in Muse capabilities

Muse Code already has four background observers for memory recall, skill recall, goal tracking and verification. They are enabled by default on current builds. Eclipsia uses those built-ins rather than creating duplicate always-running agents. Project-specific custom skills live under `.agents/skills/`, lifecycle hooks under `.muse/hooks.json`, and reusable team definitions in `tools/muse/agents.json`.

## Project automation files

- `.agents/skills/eclipsia-autonomous-studio/SKILL.md`: mandatory project operating contract.
- `.muse/hooks.json`: read-only SessionStart workspace preflight.
- `tools/muse/STUDIO_PROMPT.md`: reusable execution contract.
- `tools/muse/agents.json`: specialist and generic child-agent definitions, including game-reference research roles.
- `tools/muse/run-studio.sh`: local Muse execution; never touches GitHub.
- `tools/muse/verify-local.sh`: local validation.
- `tools/muse/install-autopilot.sh`: optional daily local-only systemd timer.
- `tools/muse/mirror-milestone.sh`: explicit milestone-only source/APK mirror.
- `skills/validate_muse_assets.py`: checks definitions, hooks and local runner.

## Learn from similar games — then implement

Every substantial design, level, art, gameplay or UX task must consider relevant comparison games. The team should:
1. Select the most relevant references for the actual problem (not always the same games).
2. Dispatch independent research agents to study at least three useful references when meaningful.
3. Prioritise official developer postmortems, developer interviews, design breakdowns and direct gameplay evidence; record URLs, publication dates and what was directly observed.
4. Extract reusable principles rather than copying art, code, characters, layouts, audio, stories or distinctive proprietary expression.
5. Map each lesson to an Eclipsia-specific change and a falsifiable hypothesis.
6. Prototype the smallest meaningful slice, then independently compare it against the current Eclipsia baseline.
7. Implement only improvements that satisfy tests, playtests and the project's visual, technical, lore and mobile constraints.
8. Record adopted/rejected lessons and the reason in `docs/REFERENCE_GAME_STUDIES.md` so future tasks can build on them instead of rediscovering them.

Starting references: Children of Morta (closest isometric pixel action-RPG and 2D production workflow), CrossCode (combat, movement, puzzle/encounter logic and progression), Hyper Light Drifter (responsive combat, visual storytelling and environmental mood), Unsighted (interconnected city routes and shortcuts), and Eastward (town density and environmental storytelling). Each is a source of selected techniques, not a template.

## Milestone mirror (the only routine GitHub connection)

After a major milestone is fully validated locally:

    tools/muse/mirror-milestone.sh <milestone-id> <signed-apk-path>

The mirror:
- requires a clean local working tree and final validation;
- runs redacted Gitleaks directory and history scans;
- refuses reused milestone tags and non-fast-forward source updates;
- pushes source to the configured mirror branch and tags the milestone;
- optionally verifies a signed APK with `apksigner`, creates a SHA-256 file and uploads both to a **draft GitHub release**.

Draft releases are not published automatically. There is no routine GitHub PR or per-ticket push. Never force-push, rewrite the mirror history, publish a release or send an APK outside the explicit milestone mirror workflow.

## Optional daily local autopilot

Linux/systemd instructions: `tools/muse/AUTOPILOT.md`. This timer runs only against the local checkout. It skips dirty working trees. It does not contact GitHub. It uses your Muse account quota and can be disabled at any time.

## Approval boundaries

Automatic inside approved scope: discovery, research, planning, ticket creation, role assignment, in-scope implementation, testing, independent reviews, repair loops, integration, local commits, progress updates and improvement proposals.

Still owner-gated: locked canon/identity or scope changes, subjective final look/feel decisions, paid spend, destructive deletion, release publication, sending an APK outside the milestone mirror archive, and resuming after an explicit stop. A draft archive upload is not a public release.
