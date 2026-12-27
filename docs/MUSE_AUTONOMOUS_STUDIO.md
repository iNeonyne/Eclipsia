# Eclipsia autonomous studio — Muse Code

## What this provides

Muse Code is Eclipsia's primary coding-agent runtime. The lead plans work, delegates to task-selected specialists, tests, requests independent review, repairs defects, integrates and runs a whole-game improvement scan. Approved roadmap work proceeds without per-ticket permission.

## Install and authenticate

On Linux/macOS:

    curl -fsSL https://dev.meta.ai/install.sh | bash
    muse --version
    cd /path/to/Eclipsia
    muse

On first run, trust the Eclipsia workspace and authenticate with the account or API-key flow you use for Muse. Model usage/quota follows that account; installing the CLI does not mean model inference is unlimited.

Install GitHub CLI for automatic PR delivery:

    # Install from https://cli.github.com/
    gh auth login
    gh auth status

Install/use Gitleaks as documented in tools/APPS.md. The launcher refuses automatic source delivery when GitHub CLI authentication or Gitleaks is missing. No credentials belong in this repository.

## Run

From a clean checkout:

    tools/muse/run-studio.sh "Audit the current milestone, fix approved issues, test, review and improve"

By default the launcher:
1. Fetches the remote base branch and creates a fresh muse/studio-* feature branch.
2. Runs Muse headlessly with the project trusted, approvals skipped, the OS sandbox retained, custom agents loaded and a bounded model-step count.
3. Runs repository and game validators after Muse exits.
4. Stages only repository changes, rejects build/signing artifacts, runs redacted Gitleaks scans, commits and pushes the feature branch.
5. Opens a draft PR. It never pushes to or merges into main.

Requires a clean working tree. To do local work without a push or PR:

    MUSE_AUTO_PR=0 tools/muse/run-studio.sh "Your task"

To tune resource and security settings:

    MUSE_EXECUTION_CAPACITY=32 MUSE_MAX_MODEL_STEPS=120 MUSE_SANDBOX_NETWORK=proxy-only tools/muse/run-studio.sh "Your task"

Supported variables:
- MUSE_EXECUTION_CAPACITY: 1–64 total agents in the root direct-agent tree, including the lead. Default 64.
- MUSE_MAX_MODEL_STEPS: model-step ceiling for a single headless run. Default 180.
- MUSE_REASONING_EFFORT: Muse reasoning level. Default ultra.
- MUSE_SANDBOX_NETWORK: unrestricted, proxy-only, or restricted. Default unrestricted for remote research; the OS filesystem sandbox stays enabled. Use proxy-only/restricted for tighter egress, understanding that remote research may stop for network approval or fail.
- MUSE_AUTO_PR: default 1. Set 0 for local-only execution.
- MUSE_BASE_BRANCH / MUSE_REMOTE: default main / origin.

The launcher uses --disable-approval but deliberately does not use --yolo or --disable-sandbox. Unrestricted network grants outbound access; it does not remove workspace filesystem confinement. Review the current Muse permissions documentation before changing this posture: https://dev.meta.ai/docs/muse-code/permissions

## Team and subagent limits

Named specialists are in tools/muse/agents.json. They are selectable roles, not a mandatory static-size team. The lead should dispatch only useful roles and can delegate nested tasks when they are independently decomposable.

Muse's documented limits are distinct:
- Direct subagents: capacity 1–64 agents in a single root tree, including the lead. All descendants share the same capacity pool; Eclipsia defaults to 64 total.
- Workflows: up to 1,000 child-task calls over a workflow's lifetime; active child concurrency is CPU-derived and capped at 16. Wider batches queue.
- Workflow support varies by installed build and rollout. Enable Muse Code's Workflows setting to auto under /settings → Tools → Workflows when available. If absent, the lead must use bounded subagents and the same gates.

There is no Eclipsia-imposed fixed team-size or hierarchy-depth cap. "Unlimited simultaneous agents" is not a real runtime capability, and child calls beyond direct capacity are rejected rather than becoming additional concurrent workers.

## Built-in Muse observers

Current Muse builds provide background observers for memory recall, skill recall, goal tracking and verification, enabled by default. The project does not duplicate these with redundant always-running agents. The named improvement-scout is a task specialist that performs the evidence-led whole-game improvement audit.

## Project automation

- .agents/skills/eclipsia-autonomous-studio/SKILL.md: mandatory project workflow.
- .muse/hooks.json: read-only SessionStart workspace preflight; it does not run builds or mutate files.
- tools/muse/STUDIO_PROMPT.md: reusable execution contract.
- tools/muse/agents.json: specialist and generic child-agent definitions.
- tools/muse/run-studio.sh: sandboxed headless run plus host-side validation, Gitleaks and draft PR delivery.
- tools/muse/verify-before-pr.sh: deterministic repository and game validation.
- skills/validate_muse_assets.py: checks definitions/hooks/runner/docs.

## Improvement scope

The improver must inspect whole experiences, not merely the object named in the request: region morphology, natural terrain, ground and ecotones, roads, settlements/cities, districts, landmarks, verticality, vegetation, POIs, traversal, combat spaces, camera/readability, collision/sorting, art cohesion, gameplay, performance, UX, story, audio, tools and skills. Ground improvement is the reference for evidence-based investigation, not a limit on the audit scope.

## Approval boundaries

Automatic: discovery, research, planning, ticket creation, role assignment, in-scope implementation, testing, independent reviews, repair loops, integration, documentation, feature-branch push and draft PR creation after checks.

Still gated: changes to locked canon/identity or scope, subjective final look/feel verdicts, paid spend, destructive deletion, release/publishing/store actions, APK send, and resuming after an explicit stop. No auto-merge. No APK/release publication. A PR is proposed source, not a shipped game.
