# Optional daily local Muse autopilot (Linux/systemd)

The normal runner is on-demand. To let Eclipsia's studio wake up once a day, this repository includes an opt-in systemd user timer.

## Enable

From the local Eclipsia repository root, after Muse Code is installed and authenticated:

    tools/muse/install-autopilot.sh

The installer checks Muse, Git, the local repository and a clean checkout. It displays the side effects and asks you to type YES before installing/enabling a daily 03:30 local-time timer with up to 15 minutes of random delay.

Each run works **inside the local working copy only**:
- inspects local roadmap, progress, defects, code and tests;
- researches relevant reference games and current practices;
- plans, delegates, implements, tests, independently reviews, repairs and improves;
- leaves code and commits in local Git history;
- never contacts GitHub, fetches or pushes source, creates PRs, uploads APKs or publishes releases.

The timer skips itself when the working tree is dirty, so it will not overlap with unfinished manual edits. Use the on-demand runner for normal interactive development:

    tools/muse/run-studio.sh "Your task"

The service uses the Muse account already authenticated for the same Linux user. Model use consumes that account's quota/plan. The OS sandbox remains enabled. Network egress is unrestricted by default so research tools can access current game-development sources; the setting can be changed to proxy-only or restricted.

## Milestone mirror

GitHub is only the archive mirror. After a major milestone is complete, the coordinator runs:

    tools/muse/mirror-milestone.sh <milestone-id> [signed-apk-path]

The mirror script runs final local validators, checks Gitleaks, pushes the source snapshot and a unique milestone tag, and optionally uploads a signature-verified APK plus SHA-256 checksum to a **draft** GitHub release. The draft stays unpublished until a human chooses to publish it. Routine coding sessions do not use GitHub.

## Monitor and disable

    systemctl --user status eclipsia-muse-studio.timer
    systemctl --user list-timers
    journalctl --user -u eclipsia-muse-studio.service

Disable and remove the user timer:

    tools/muse/install-autopilot.sh --uninstall

The installer does not enable user lingering. The timer therefore runs while the user systemd manager is active; enabling linger is a separate machine-level decision.
