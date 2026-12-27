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
Environment=MUSE_EXECUTION_CAPACITY=64
Environment=MUSE_MAX_MODEL_STEPS=180
Environment=MUSE_REASONING_EFFORT=ultra
Environment=MUSE_SANDBOX_NETWORK=unrestricted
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
Persistent=true
Unit=eclipsia-muse-studio.service

[Install]
WantedBy=timers.target
EOF

systemctl --user daemon-reload
systemctl --user enable --now eclipsia-muse-studio.timer
echo "Installed. Check: systemctl --user status eclipsia-muse-studio.timer"
echo "Logs: journalctl --user -u eclipsia-muse-studio.service"
echo "Disable: tools/muse/install-autopilot.sh --uninstall"
echo "The timer runs while your user manager is active. User lingering is not enabled automatically."
