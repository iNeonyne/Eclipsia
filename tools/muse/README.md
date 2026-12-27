# Muse Code setup for Eclipsia

Muse Code is the primary coding-agent runtime. Read docs/MUSE_AUTONOMOUS_STUDIO.md and .agents/skills/eclipsia-autonomous-studio/SKILL.md first.

## Install
Follow Meta's current official install and authentication guide: https://dev.meta.ai/docs/muse-code

Do not copy credentials into this repository. Do not disable Muse's sandbox or approval protections just to make a run appear more autonomous.

## Run
From the repository root:

    tools/muse/run-studio.sh "Audit the current milestone, fix approved defects, test, review, and improve"

The launcher loads agents.json on every muse exec, sets agents.execution_capacity to 64 by default (override with MUSE_EXECUTION_CAPACITY), and tells the lead to execute the complete studio loop. Muse may queue work or enforce a lower active limit based on model/effort, account, CPU and workflow availability.

For an interactive session, pass the definitions on startup:

    muse --agents "$(cat tools/muse/agents.json)"

For direct headless work without the wrapper:

    muse exec --agents "$(cat tools/muse/agents.json)" \
      "Load eclipsia-autonomous-studio and run the complete plan-build-test-review-improve loop."

## Validation

    python3 -m json.tool tools/muse/agents.json >/dev/null
    bash -n tools/muse/run-studio.sh
    muse skills list
    muse skills validate .agents/skills/eclipsia-autonomous-studio

Check the installed Muse version's current CLI help before changing flags. The launcher intentionally does not force unsafe auto-approval, disable sandboxing, push branches, publish releases, send APKs, spend money or delete user data.
