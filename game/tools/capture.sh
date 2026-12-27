#!/usr/bin/env bash
# Internal QC capture (real Blazium frame). NOT for Neonyne unless asked.
# --headless = dummy rendering = blank; use Xvfb + opengl3 instead.
set -euo pipefail
PROJECT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BLAZIUM="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
OUT="${1:-$PROJECT/.qc/capture.png}"; FRAMES="${2:-90}"
mkdir -p "$(dirname "$OUT")"
xvfb-run -a -s "-screen 0 1280x720x24" timeout 120 "$BLAZIUM" --path "$PROJECT" \
  --rendering-driver opengl3 --resolution 1280x720 \
  -s res://tools/capture.gd -- "$OUT" "$FRAMES"
ls -lh "$OUT"
