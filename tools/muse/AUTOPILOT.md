# Optional daily Muse autopilot (Linux/systemd)

The normal runner is on-demand. To let Eclipsia's studio wake up once a day, this repository includes an opt-in systemd user timer.

## Enable

From the repository root, after Muse Code and GitHub CLI are installed/authenticated:

    tools/muse/install-autopilot.sh

The installer checks Muse, Git, GitHub CLI authentication, Gitleaks and a clean checkout. It displays the side effects and asks you to type YES before installing/enabling a daily 03:30 local-time timer with up to 15 minutes of random delay.

Each run:
- checks the roadmap, open issues/PRs, current progress and available in-scope improvements;
- plans, delegates, builds, tests, independently reviews, repairs and improves;
- reuses an existing open draft PR on a muse/studio-* branch where possible;
- otherwise creates a new dedicated feature branch and draft PR after tests and secret scans.

The service uses the Muse account already authenticated for the same Linux user. Model use consumes that account's quota/plan. The OS sandbox remains enabled; network egress is unrestricted by default for research and GitHub operations. You may edit the service's MUSE_SANDBOX_NETWORK value to proxy-only or restricted.

## Monitor and disable

    systemctl --user status eclipsia-muse-studio.timer
    systemctl --user list-timers
    journalctl --user -u eclipsia-muse-studio.service

Disable and remove the user timer:

    tools/muse/install-autopilot.sh --uninstall

The installer does not enable user lingering. The timer therefore runs while the user systemd manager is active; enabling linger is a separate machine-level decision.

A daily run never merges a PR, pushes directly to main, publishes an APK/release, spends money or changes locked canon. A human must still review/merge the draft PR and approve release actions.
