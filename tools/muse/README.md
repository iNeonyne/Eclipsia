# Muse Code setup for Eclipsia

Read docs/MUSE_AUTONOMOUS_STUDIO.md and .agents/skills/eclipsia-autonomous-studio/SKILL.md.

## Install and sign in

Linux/macOS:

    curl -fsSL https://dev.meta.ai/install.sh | bash
    muse --version
    cd /path/to/Eclipsia
    muse

Trust the repository when prompted. Sign in with the Muse account/API-key flow you use. Model usage is subject to that account's quota and billing. Official docs: https://dev.meta.ai/docs/muse-code

Install GitHub CLI from https://cli.github.com/ and authenticate once:

    gh auth login
    gh auth status

Use Gitleaks from tools/APPS.md.

## Run the studio

    tools/muse/run-studio.sh "Audit the current milestone and continue all approved in-scope work"

The default host wrapper creates a fresh feature branch from origin/main, runs Muse inside its OS sandbox, validates the repository, scans secrets, pushes the feature branch and opens a draft PR. It refuses to start with a dirty checkout or without gh authentication/Gitleaks.

For local-only runs:

    MUSE_AUTO_PR=0 tools/muse/run-studio.sh "Your task"

Tuning:

    MUSE_EXECUTION_CAPACITY=64
    MUSE_MAX_MODEL_STEPS=180
    MUSE_REASONING_EFFORT=ultra
    MUSE_SANDBOX_NETWORK=unrestricted

The default network mode is unrestricted egress for research; the OS sandbox remains enabled. Choose proxy-only or restricted for tighter egress (remote research may then require network approval). The runner uses --disable-approval but never --yolo or --disable-sandbox.

## Workflow setting

In Muse Code, open /settings → Tools → Workflows and select auto when the feature is present. Workflow availability depends on the current Muse build and rollout. If unavailable, the studio falls back to subagents.

## Files

- .agents/skills/eclipsia-autonomous-studio/SKILL.md — project skill.
- .muse/hooks.json — read-only session preflight hook.
- agents.json — generic and specialist agent instructions.
- STUDIO_PROMPT.md — execution contract.
- run-studio.sh — sandboxed Muse plus host-side validation/PR runner.
- verify-before-pr.sh — deterministic repository and Unity-project validation.
- skills/validate_muse_assets.py — config validation.

Never place tokens, API keys, GitHub credentials or private signing material in the repository. Never auto-merge PRs or publish APKs/releases.
