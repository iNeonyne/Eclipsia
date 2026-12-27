# Muse Code setup for Eclipsia

Read docs/MUSE_AUTONOMOUS_STUDIO.md and .agents/skills/eclipsia-autonomous-studio/SKILL.md.

## Install and sign in

Linux/macOS:

    curl -fsSL https://dev.meta.ai/install.sh | bash
    muse --version
    cd /path/to/Eclipsia
    muse

Trust this local repository when prompted. Sign in with the Muse account/API-key flow you use. Model usage follows your account's quota and billing. Official docs: https://dev.meta.ai/docs/muse-code

## Run against the local app/project

    tools/muse/run-studio.sh "Audit the current milestone, fix approved defects, test, review and improve"

This runs Muse from the current local Eclipsia working copy. It preserves the current branch and uncommitted local work. No GitHub fetch, source push, PR, release or APK upload occurs during normal development.

For an interactive Muse session:

    muse

For a headless local run:

    tools/muse/run-studio.sh "Your task"

Resource tuning:

    MUSE_EXECUTION_CAPACITY=64
    MUSE_MAX_MODEL_STEPS=180
    MUSE_REASONING_EFFORT=ultra
    MUSE_SANDBOX_NETWORK=unrestricted

The default network mode is unrestricted egress so research agents can inspect reference-game material. Muse's OS sandbox remains enabled; do not use --yolo or --disable-sandbox. For tighter network access, use proxy-only or restricted.

## Workflow setting

In Muse Code, open /settings → Tools → Workflows and select auto when the feature is present. Workflow availability depends on the current Muse build and rollout. If unavailable, the studio falls back to bounded direct subagents.

## Files

- .agents/skills/eclipsia-autonomous-studio/SKILL.md — project operating contract.
- .muse/hooks.json — read-only session preflight.
- tools/muse/agents.json — specialist and reference-researcher roles.
- tools/muse/STUDIO_PROMPT.md — complete plan/build/test/review/improve contract.
- tools/muse/run-studio.sh — local-only headless Muse runner.
- tools/muse/verify-local.sh — local repository and Unity-project validation.
- tools/muse/install-autopilot.sh / AUTOPILOT.md — optional local-only daily timer.
- tools/muse/mirror-milestone.sh — major milestone/source/APK archive mirror.
- skills/validate_muse_assets.py — Muse configuration validator.
- docs/REFERENCE_GAME_STUDIES.md — reference-game research and implemented lessons.

## GitHub policy

GitHub is a mirror, not the working directory. Mirror only a completed major milestone and its signed APK when available:

    tools/muse/mirror-milestone.sh <milestone-id> [signed-apk-path]

The script validates locally, scans for secrets and uploads the source snapshot. An APK is uploaded to an unpublished draft release with its checksum. No per-ticket pushes or PRs; no automatic publication.
