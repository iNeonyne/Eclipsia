#!/usr/bin/env bash
# gdUnit4 zero-test guard — Eclipsia (owner-adopted 2026-12-30, workflow
# research item 5). Why: gdUnit4 (like GUT) can exit 0 having run ZERO
# tests (wrong/empty test dir) — a green CI that tested nothing. Verified
# trap in selftest lane3 (GUT empty-dir exit 0; gdUnit4 documented same).
# This wrapper fails unless ALL hold:
#   1. an "Overall Summary: N test cases | E errors | F failures" line exists
#   2. N > 0            (the zero-test guard itself)
#   3. E == 0 and F == 0
#   4. gdUnit4 exit code == 0 (100=failures, 101=orphans/warnings,
#      103=headless refused — all treated as FAIL here, never masked)
#   5. a JUnit results.xml was produced under the report dir
#
# Usage:
#   GODOT_BIN=/path/to/BlaziumEditor PROJECT_DIR=game3d \
#     bash studio/tools/gdunit4_zero_test_guard.sh
#   TEST_DIR=res://tests REPORT_DIR=game3d/ci-out/reports TIMEOUT=300 \
#     bash studio/tools/gdunit4_zero_test_guard.sh [-- <extra gdUnit4 args>]
#   bash studio/tools/gdunit4_zero_test_guard.sh --parse-log <tests.log>
#     (validate an existing gdUnit4 log only; no engine run, no results.xml
#      check — for debugging CI artefacts)
#
# Exit: 0 = tests really ran and passed; 1 = guard FAIL (reason printed);
#       2 = usage/setup error (missing engine/project/gdUnit4 addon).
# Requires: project already imported (CI runs --headless --import first)
# and gdUnit4 vendored at <PROJECT_DIR>/addons/gdUnit4/ (v6.2.3 pin,
# selftest lane3). Tests are for code logic; art = visual QC + owner verdict.
set -u

strip_ansi() { sed 's/\x1b\[[0-9;]*m//g' "$1"; }

# check_summary <logfile> -> prints summary, returns 0/1
check_summary() {
  local log="$1" summary total errors failures
  summary=$(strip_ansi "$log" | grep -oE \
    "Overall Summary: [0-9]+ test cases \| [0-9]+ errors \| [0-9]+ failures" \
    | tail -1)
  if [ -z "$summary" ]; then
    echo "ZERO-TEST GUARD FAIL: no 'Overall Summary' line in $log — tests did not run. Common causes: project not imported first (--headless --import builds the class cache gdUnit4 needs), wrong TEST_DIR, or gdUnit4 output format changed (re-verify against pinned v6.2.3)"
    return 1
  fi
  total=$(echo "$summary"    | grep -oE "[0-9]+ test cases" | grep -oE "[0-9]+")
  errors=$(echo "$summary"   | grep -oE "[0-9]+ errors"     | grep -oE "[0-9]+")
  failures=$(echo "$summary" | grep -oE "[0-9]+ failures"   | grep -oE "[0-9]+")
  echo "gdUnit4 summary: $summary"
  if [ "$total" -eq 0 ]; then
    echo "ZERO-TEST GUARD FAIL: 0 test cases executed — refusing green. Check TEST_DIR / test discovery (test_*.gd under the scanned path)."
    return 1
  fi
  if [ "$errors" -ne 0 ] || [ "$failures" -ne 0 ]; then
    echo "ZERO-TEST GUARD FAIL: $errors errors, $failures failures"
    return 1
  fi
  return 0
}

if [ "${1:-}" = "--parse-log" ]; then
  [ -n "${2:-}" ] && [ -f "$2" ] || { echo "usage: $0 --parse-log <tests.log>" >&2; exit 2; }
  check_summary "$2" && echo "ZERO-TEST GUARD PASS (log only)" || exit 1
  exit 0
fi

GODOT_BIN="${GODOT_BIN:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
PROJECT_DIR="${PROJECT_DIR:-game3d}"
TEST_DIR="${TEST_DIR:-res://tests}"
REPORT_DIR="${REPORT_DIR:-$PROJECT_DIR/ci-out/reports}"
# gdUnit4 resolves -rd relative to the project dir, so a relative
# REPORT_DIR lands in $PROJECT_DIR/$PROJECT_DIR/... and the results.xml
# check below false-fails. Absolutize before passing it to the engine.
case "$REPORT_DIR" in /*) ;; *) REPORT_DIR="$PWD/$REPORT_DIR" ;; esac
LOG_FILE="${LOG_FILE:-$PROJECT_DIR/ci-out/tests.log}"
TIMEOUT="${TIMEOUT:-300}"
[ "${1:-}" = "--" ] && shift

[ -x "$GODOT_BIN" ] || { echo "ZERO-TEST GUARD SETUP FAIL: engine not executable: $GODOT_BIN" >&2; exit 2; }
[ -f "$PROJECT_DIR/project.godot" ] || { echo "ZERO-TEST GUARD SETUP FAIL: no project.godot under PROJECT_DIR=$PROJECT_DIR" >&2; exit 2; }
[ -f "$PROJECT_DIR/addons/gdUnit4/bin/GdUnitCmdTool.gd" ] || {
  echo "ZERO-TEST GUARD SETUP FAIL: gdUnit4 not vendored at $PROJECT_DIR/addons/gdUnit4/ (merge selftest lane3 first — see studio/CI-BLAZIUM.md)" >&2; exit 2; }

mkdir -p "$REPORT_DIR" "$(dirname "$LOG_FILE")"
echo "== gdUnit4 via zero-test guard: $TEST_DIR in $PROJECT_DIR =="
# </dev/null: gdUnit4 can drop into a debug> prompt and hang otherwise.
timeout "$TIMEOUT" "$GODOT_BIN" --headless --path "$PROJECT_DIR" \
  -s res://addons/gdUnit4/bin/GdUnitCmdTool.gd --ignoreHeadlessMode \
  -a "$TEST_DIR" -rd "$REPORT_DIR" "$@" </dev/null >"$LOG_FILE" 2>&1
code=$?
strip_ansi "$LOG_FILE" | grep -E "Overall Summary|Exit code" || true

check_summary "$LOG_FILE" || exit 1
if [ "$code" -ne 0 ]; then
  echo "ZERO-TEST GUARD FAIL: gdUnit4 exit $code (100=failures, 101=orphans/warnings, 103=headless refused; log: $LOG_FILE)"
  exit 1
fi
if ! find "$REPORT_DIR" -name results.xml -print -quit | grep -q .; then
  echo "ZERO-TEST GUARD FAIL: no JUnit results.xml under $REPORT_DIR"
  exit 1
fi
echo "ZERO-TEST GUARD PASS: tests executed (>0), 0 errors/failures, exit 0, results.xml present"
exit 0
