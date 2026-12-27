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
for app in muse git gh; do
  if ! command -v "$app" >/dev/null 2>&1; then
    echo "Missing required command: $app" >&2
    exit 127
  fi
done
if ! gh auth status >/dev/null 2>&1; then
  echo "Authenticate GitHub CLI first with: gh auth login" >&2
  exit 2
fi
if [[ ! -x "$ROOT/tools/bin/gitleaks" ]] && ! command -v gitleaks >/dev/null 2>&1; then
  echo "Gitleaks is required. See tools/APPS.md." >&2
  exit 127
fi
if [[ -n "$(git -C "$ROOT" status --porcelain --untracked-files=all)" ]]; then
  echo "The repository must have a clean working tree before installing autopilot." >&2
  exit 2
fi
if [[ "$ROOT" == *" "* ]]; then
  echo "Repository paths containing spaces are not supported by this systemd unit template." >&2
  exit 2
fi

echo "This installs a daily unattended Muse run at 03:30 local time."
echo "It uses your Muse account quota and can push source feature branches and open/update draft PRs."
echo "It does not merge PRs, publish releases or send APKs."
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
Description=Eclipsia autonomous Muse Code studio
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
WorkingDirectory=$ROOT
Environment=PATH=$PATH_VALUE
Environment=MUSE_AUTO_PR=1
Environment=MUSE_BASE_BRANCH=main
Environment=MUSE_REMOTE=origin
Environment=MUSE_EXECUTION_CAPACITY=64
Environment=MUSE_MAX_MODEL_STEPS=180
Environment=MUSE_REASONING_EFFORT=ultra
Environment=MUSE_SANDBOX_NETWORK=unrestricted
ExecStart=$ROOT/tools/muse/run-studio.sh Daily autonomous Eclipsia roadmap audit and approved in-scope improvement cycle
TimeoutStartSec=3h
StandardOutput=journal
StandardError=journal
EOF

cat > "$TIMER" <<'EOF'
[Unit]
Description=Daily Eclipsia autonomous Muse studio run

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
