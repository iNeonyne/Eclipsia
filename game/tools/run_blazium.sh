#!/usr/bin/env bash
# Eclipsia Blazium headless runner. Usage: run_blazium.sh [import|autowork|autotest|playthrough|run|all]
set -euo pipefail
PROJECT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
B="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
CMD="${1:-all}"
echo "Blazium: $(timeout 30 "$B" --headless --version)"
case "$CMD" in
  # Cold import measured >600s at ~94% (truth rerun 2026-12-28,
  # resume then finished in ~16s): 300s could never pass cold.
  # 1200s = ~2x measured cold time; warm imports exit in seconds.
  import)   timeout 1200 "$B" --headless --path "$PROJECT" --import ;;
  # Per-run save-slot prefix: parallel lanes' suites share user://
  # and otherwise corrupt each other's slot asserts (suitefix-cycle3).
  autowork) ECLIPSIA_SAVE_SLOT_PREFIX="${ECLIPSIA_SAVE_SLOT_PREFIX:-awtest_$$_$RANDOM}" timeout 300 "$B" --headless --path "$PROJECT" --aw-dir=res://tests/gdscript ;;
  autotest) ECLIPSIA_SAVE_SLOT_PREFIX="${ECLIPSIA_SAVE_SLOT_PREFIX:-awtest_$$_$RANDOM}" timeout 600 "$B" --headless --path "$PROJECT" --aw-dir=res://tests/gdscript ;;
  playthrough) timeout 300 "$B" --headless --path "$PROJECT" -s tools/playthrough_ch1_3d.gd ;;
  run)      timeout 300 "$B" --headless --path "$PROJECT" --quit-after "${2:-180}" ;;
  all) "$0" import; "$0" autowork; "$0" playthrough; "$0" run; echo "BLAZIUM HEADLESS ALL PASS" ;;
  *) echo "usage: $0 [import|autowork|autotest|playthrough|run|all]" >&2; exit 2 ;;
esac
