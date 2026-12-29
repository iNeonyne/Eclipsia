#!/usr/bin/env bash
# Eclipsia Blazium headless runner. Usage: run_blazium.sh [import|autowork|autotest|playthrough|gate1a|run|all]
#
# Import-before-autotest is enforced, not advisory (2026-12-29):
# every command that loads project resources (autowork, autotest,
# playthrough, run) runs a headless --import first and fails closed
# if it fails. Skipping import on a tree with unimported assets
# gives a missing-.ctex cascade that masquerades as test failures
# (cycle-20 lazybind FAIL; a pre-import full-suite run measured
# 672 tests / 33,016 failing asserts — see
# studio/evidence/lazybind-atlas-code-2026-12-29/). There is no
# skip flag; direct --aw-* invocations outside this runner must
# import first themselves. `all` imports once, then runs the rest.
set -euo pipefail
PROJECT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
B="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
CMD="${1:-all}"
echo "Blazium: $(timeout 30 "$B" --headless --version)"

do_import() {
  # Cold import measured >600s at ~94% (truth rerun 2026-12-28,
  # resume then finished in ~16s): 300s could never pass cold.
  # 1200s = ~2x measured cold time; warm imports exit in seconds.
  echo "== import (enforced before $CMD) =="
  timeout 1200 "$B" --headless --path "$PROJECT" --import
}
# Per-run save-slot prefix: parallel lanes' suites share user://
# and otherwise corrupt each other's slot asserts (suitefix-cycle3).
do_autowork() { ECLIPSIA_SAVE_SLOT_PREFIX="${ECLIPSIA_SAVE_SLOT_PREFIX:-awtest_$$_$RANDOM}" timeout "$1" "$B" --headless --path "$PROJECT" --aw-dir=res://tests/gdscript; }
do_playthrough() { timeout 300 "$B" --headless --path "$PROJECT" -s tools/playthrough_ch1_3d.gd; }
# Gate 1A route proof persists a fresh save: isolated per-run slot
# prefix is mandatory (the proof itself refuses without one).
do_gate1a() { ECLIPSIA_SAVE_SLOT_PREFIX="${ECLIPSIA_SAVE_SLOT_PREFIX:-gate1a_$$_$RANDOM}" timeout 600 "$B" --headless --path "$PROJECT" -s tools/gate1a_route_proof.gd; }
do_run() { timeout 300 "$B" --headless --path "$PROJECT" --quit-after "${2:-180}"; }

case "$CMD" in
  import)      do_import ;;
  autowork)    do_import; do_autowork 300 ;;
  autotest)    do_import; do_autowork 600 ;;
  playthrough) do_import; do_playthrough ;;
  gate1a)      do_import; do_gate1a ;;
  run)         do_import; do_run "$@" ;;
  all) do_import; do_autowork 300; do_playthrough; do_run; echo "BLAZIUM HEADLESS ALL PASS" ;;
  *) echo "usage: $0 [import|autowork|autotest|playthrough|gate1a|run|all]" >&2; exit 2 ;;
esac
