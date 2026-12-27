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

    MUSE_EXECUTION_CAPACITY=16
    MUSE_MAX_MODEL_STEPS=60
    MUSE_REASONING_EFFORT=high
    MUSE_SANDBOX_NETWORK=proxy-only

These are the defaults. The Muse direct-agent pool maximum is 64 including
the lead; escalate capacity/steps/effort per task only when the dependency
graph justifies it, never by habit or as a new default. The default network
mode is proxy-only. **Approval is ON by default**; `--disable-approval` is
an explicit per-run opt-in only (`MUSE_DISABLE_APPROVAL=1` set deliberately
for that run) and is never a default or an autopilot setting. Muse's OS
sandbox remains enabled; do not use --yolo or --disable-sandbox.

Post-run verification is honest: PASS / FAIL / BLOCKED / NOT RUN /
UNVERIFIABLE, and NOT RUN is never PASS — if any required check did not run
(including a missing validator), the overall verdict is downgraded and
names the missing checks. Internal evidence captures (real Unity captures
at the exact revision, for QC/review) are stored locally; progress
screenshots to Neonyne stay off unless he asks.

## Workflow setting

In Muse Code, open /settings → Tools → Workflows and select auto when the feature is present. Workflow availability depends on the current Muse build and rollout. If unavailable, the studio falls back to bounded direct subagents.

## Files

- .agents/skills/eclipsia-autonomous-studio/SKILL.md — project operating contract.
- .muse/hooks.json — read-only session preflight.
- tools/muse/agents.json — specialist roles (incl. audio-designer, ui-designer, release-engineer) and reference-researcher roles.
- tools/muse/STUDIO_PROMPT.md — complete plan/build/test/review/improve contract.
- tools/muse/run-studio.sh — local-only headless Muse runner.
- tools/muse/verify-local.sh — local repository and Unity-project validation.
- tools/muse/install-autopilot.sh / AUTOPILOT.md — optional local-only daily timer.
- tools/muse/mirror-milestone.sh — major milestone/source/APK archive mirror.
- skills/validate_muse_assets.py — Muse configuration validator.
- docs/REFERENCE_GAME_STUDIES.md — reference-game research and implemented lessons.

## GitHub policy

GitHub is a mirror, not the working directory. Mirror only a completed
major milestone, and only after Neonyne gives the owner-go at the mirror
prompt (typing the exact milestone id; anything else aborts). The APK is
optional — `--no-apk` mirrors a source/docs milestone without forcing an
APK build:

    tools/muse/mirror-milestone.sh <milestone-id> <signed-apk-path>
    tools/muse/mirror-milestone.sh <milestone-id> --no-apk

The script validates locally (NOT RUN is never PASS), scans for secrets and
uploads the source snapshot. When an APK is included, its signing
certificate must match the pinned expected release-certificate SHA-256 and
debug certificates are rejected; the APK goes to an unpublished draft
release with its checksum. A partial failure must be resumable by
re-running the same command, without force-push or tag reuse. No per-ticket
pushes or PRs; no automatic publication — publishing the draft needs a
separate explicit go.
