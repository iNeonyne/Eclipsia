#!/usr/bin/env bash
set -euo pipefail
PROJECT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BLAZIUM="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
OUT="${1:-$HOME/workspace/your_files/eclipsia-small-area/briarford-small-area.png}"
FRAMES="${2:-150}"
mkdir -p "$(dirname "$OUT")"
xvfb-run -a -s "-screen 0 1280x720x24" timeout 120 "$BLAZIUM" --path "$PROJECT" \
  --rendering-driver opengl3 --resolution 1280x720 \
  -s res://tools/capture_small_area.gd -- "$OUT" "$FRAMES"
ls -lh "$OUT"
