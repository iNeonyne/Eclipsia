# Optional daily local Muse autopilot (Linux/systemd)

The normal runner is on-demand. Autopilot is **opt-in only**: do not install
or enable the timer until Neonyne explicitly asks for it. Installing requires
typing YES; that opt-in can be withdrawn at any time (see disable below).

## Enable

From the local Eclipsia repository root, after Muse Code is installed and
authenticated, and only with Neonyne's explicit go:

    tools/muse/install-autopilot.sh

The installer checks Muse, Git, the local repository and a clean checkout.
It displays the side effects and asks you to type YES before installing/
enabling a daily 03:30 local-time timer with up to 15 minutes of random delay.

## Defaults and guards (every run)

- Safe defaults: capacity 16 (Muse pool maximum is 64 including the lead;
  escalate per task only when the dependency graph justifies it, never by
  habit), 60 model steps, reasoning effort high, sandbox network
  **proxy-only**, and **approval ON**. `--disable-approval` is an explicit
  per-run opt-in only (`MUSE_DISABLE_APPROVAL=1` set deliberately for that
  run); it is never a default and never set for autopilot.
- **Stop-flag:** before doing anything, the run checks the standing-stop
  flags (`.eclipsia-stop` at the repository root, or
  `~/.config/eclipsia/STOP`). If either exists — Neonyne has said
  stop/hold — the run exits without working. Resuming after an explicit
  stop is owner-gated; only Neonyne's explicit go clears the flag.
- **Lockfile:** the run takes a lockfile shared with interactive studio
  runs, so autopilot and a live session never work the tree at once. If
  the lock is held, the run skips.
- **No catch-up:** the timer uses `Persistent=false`, never
  `Persistent=true`. A missed run
  (machine off, lock held, stop-flag set, dirty tree) is skipped, never
  caught up later.
- The timer also skips itself when the working tree is dirty, so it will
  not overlap with unfinished manual edits. Use the on-demand runner for
  normal interactive development:

    tools/muse/run-studio.sh "Your task"

Each run works **inside the local working copy only**:
- inspects local roadmap, progress, defects, code and tests;
- researches relevant reference games and current practices;
- plans, delegates, implements, tests, independently reviews, repairs and improves;
- leaves code and commits in local Git history;
- never contacts GitHub, fetches or pushes source, creates PRs, uploads APKs or publishes releases.

The service uses the Muse account already authenticated for the same Linux
user. Model use consumes that account's quota/plan; the defaults above are
the daily budget, and raising them is a per-task decision, not a new
default. The OS sandbox remains enabled.

## Digest and evidence retention

After each run (including skipped/blocked runs), leave **one short daily
digest** for Neonyne — no per-agent spam: date, exact revision, done /
blocked (named blocker) / next, checks as PASS / FAIL / BLOCKED / NOT RUN /
UNVERIFIABLE, and capacity/steps actually used. NOT RUN is never PASS: if
any required check did not run, the digest verdict is downgraded and names
the missing checks. Internal evidence captures (real Unity captures at the
exact revision, for QC/review) are stored locally with the run log;
progress screenshots to Neonyne stay **off** unless he asks — evidence
captures are not sent as progress updates. Keep each run's log, digest and
evidence locally under the run's date/revision; autopilot run logs may be
rotated after 90 days, but milestone evidence is never silently deleted.

## Milestone mirror

GitHub is only the archive mirror. After a major milestone is complete and
Neonyne gives the owner-go at the mirror prompt (typing the exact milestone
id; anything else aborts), the coordinator runs one of:

    tools/muse/mirror-milestone.sh <milestone-id> <signed-apk-path>
    tools/muse/mirror-milestone.sh <milestone-id> --no-apk

The APK is **optional**: `--no-apk` mirrors a source/docs milestone without
forcing an APK build. When an APK is included, its signing certificate must
match the pinned expected release-certificate SHA-256 and debug
certificates are rejected — `apksigner` proving *a* signature is not
enough. The mirror runs final local validators (NOT RUN is never PASS),
checks Gitleaks, pushes the source snapshot and a unique milestone tag, and
uploads the APK plus SHA-256 checksum to a **draft** GitHub release. A
partial failure (tag/push/release) must be resumable by re-running the same
command — no force-push, no reused-tag dead end, no manual history surgery.
The draft stays unpublished until Neonyne gives a separate explicit
publish go. Routine coding sessions do not use GitHub, and autopilot never
runs the mirror.

## Monitor and disable

    systemctl --user status eclipsia-muse-studio.timer
    systemctl --user list-timers
    journalctl --user -u eclipsia-muse-studio.service

Disable and remove the user timer:

    tools/muse/install-autopilot.sh --uninstall

The installer does not enable user lingering. The timer therefore runs while
the user systemd manager is active; enabling linger is a separate
machine-level decision.
