#!/usr/bin/env bash
# Eclipsia Blazium headless runner. Usage: run_blazium.sh [import|autowork|autotest|playthrough|run|all]
set -euo pipefail
PROJECT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
B="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
CMD="${1:-all}"
echo "Blazium: $(timeout 30 "$B" --headless --version)"
case "$CMD" in
  import)   timeout 300 "$B" --headless --path "$PROJECT" --import ;;
  autowork) timeout 300 "$B" --headless --path "$PROJECT" --aw-dir=res://tests/gdscript ;;
  autotest) timeout 600 "$B" --headless --path "$PROJECT" --aw-dir=res://tests/gdscript ;;
  playthrough) timeout 300 "$B" --headless --path "$PROJECT" -s tools/playthrough_ch1_3d.gd ;;
  run)      timeout 300 "$B" --headless --path "$PROJECT" --quit-after "${2:-180}" ;;
  all) "$0" import; "$0" autowork; "$0" playthrough; "$0" run; echo "BLAZIUM HEADLESS ALL PASS" ;;
  *) echo "usage: $0 [import|autowork|autotest|playthrough|run|all]" >&2; exit 2 ;;
esac
