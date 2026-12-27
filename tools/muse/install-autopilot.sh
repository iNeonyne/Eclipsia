#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
UNIT_DIR="$HOME/.config/systemd/user"
SERVICE="$UNIT_DIR/eclipsia-muse-studio.service"
TIMER="$UNIT_DIR/eclipsia-muse-studio.timer"

if [[ "$#" -gt 0 && "$1" == "--uninstall" ]]; then
  systemctl --user disable --now eclipsia-muse-studio.timer 2>/dev/null || true
  systemctl --user stop eclipsia-muse-studio.service 2>/dev/null || true
  rm -f "$SERVICE" "$TIMER"
  systemctl --user daemon-reload
  echo "Eclipsia Muse autopilot disabled and removed."
  exit 0
fi

if [[ "$(uname -s)" != "Linux" ]] || ! command -v systemctl >/dev/null 2>&1; then
  echo "This installer requires Linux with systemd user services." >&2
  exit 1
fi
if ! systemctl --user show-environment >/dev/null 2>&1; then
  echo "The systemd user manager is unavailable in this session." >&2
  exit 1
fi
for app in muse git; do
  if ! command -v "$app" >/dev/null 2>&1; then
    echo "Missing required command: $app" >&2
    exit 127
  fi
done
if ! git -C "$ROOT" rev-parse --show-toplevel >/dev/null 2>&1; then
  echo "This is not a Git working copy." >&2
  exit 2
fi
if [[ -n "$(git -C "$ROOT" status --porcelain --untracked-files=all)" ]]; then
  echo "Start autopilot from a clean local working copy. The scheduled job will preserve that clean-check rule." >&2
  exit 2
fi
if [[ "$ROOT" == *" "* ]]; then
  echo "Repository paths containing spaces are not supported by this systemd unit template." >&2
  exit 2
fi

echo "This installs a daily unattended Muse run at 03:30 local time."
echo "It works only in the local Eclipsia checkout and uses your Muse account quota."
echo "It does not contact GitHub, push branches, create PRs, publish releases or upload APKs."
echo "A scheduled run skips itself when the local working tree is dirty, avoiding interference with manual work."
echo "Defaults are deliberately modest: capacity 16, 60 model steps, reasoning effort high, proxy-only network."
echo "No catch-up: Persistent=false, so a missed run is skipped, never made up later."
echo "Stop flags: if $ROOT/.eclipsia-stop or $HOME/.config/eclipsia/STOP exists, the service refuses to start (ExecStartPre), so the timer never resumes work after an explicit stop. Remove the stop flag only on the owner's explicit go."
echo "The runner takes a flock lockfile so an autopilot run cannot overlap an interactive studio run, and appends a one-line digest to its digest log after each run."
echo "Type YES to install and enable the timer, or anything else to cancel:"
read -r answer
if [[ "$answer" != "YES" ]]; then
  echo "Cancelled; no service or timer was installed."
  exit 0
fi

mkdir -p "$UNIT_DIR"
MUSE_BIN_DIR="$(dirname "$(command -v muse)")"
PATH_VALUE="$MUSE_BIN_DIR:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"

cat > "$SERVICE" <<EOF
[Unit]
Description=Eclipsia autonomous local Muse Code studio
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
WorkingDirectory=$ROOT
Environment=PATH=$PATH_VALUE
Environment=MUSE_REQUIRE_CLEAN=1
Environment=MUSE_EXECUTION_CAPACITY=16
Environment=MUSE_MAX_MODEL_STEPS=60
Environment=MUSE_REASONING_EFFORT=high
Environment=MUSE_SANDBOX_NETWORK=proxy-only
ExecStartPre=/usr/bin/test ! -e $ROOT/.eclipsia-stop
ExecStartPre=/usr/bin/test ! -e $HOME/.config/eclipsia/STOP
ExecStart=$ROOT/tools/muse/run-studio.sh Daily autonomous local Eclipsia roadmap audit and approved in-scope improvement cycle
TimeoutStartSec=3h
StandardOutput=journal
StandardError=journal
EOF

cat > "$TIMER" <<'EOF'
[Unit]
Description=Daily local Eclipsia autonomous Muse studio run

[Timer]
OnCalendar=*-*-* 03:30
RandomizedDelaySec=15m
Persistent=false
Unit=eclipsia-muse-studio.service

[Install]
WantedBy=timers.target
EOF

systemctl --user daemon-reload
systemctl --user enable --now eclipsia-muse-studio.timer
echo "Installed. Check: systemctl --user status eclipsia-muse-studio.timer"
echo "Logs: journalctl --user -u eclipsia-muse-studio.service"
echo "Each run is guarded by the runner's flock lockfile (no overlap with interactive runs) and appends a one-line digest to the runner digest log; check the journal for the digest line."
echo "Stop flags honoured before every run: $ROOT/.eclipsia-stop and $HOME/.config/eclipsia/STOP (create either to halt autopilot; Persistent=false means missed runs are not caught up)."
echo "Disable: tools/muse/install-autopilot.sh --uninstall"
echo "The timer runs while your user manager is active. User lingering is not enabled automatically."
