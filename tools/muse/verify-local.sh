#!/usr/bin/env bash
# Local validation with honest verdicts:
#   PASS       - every check ran and passed (exit 0)
#   FAIL       - at least one check ran and failed (exit 1)
#   INCOMPLETE - no failures, but n checks were NOT RUN (exit 4)
# NOT RUN is never PASS: a missing validator/self-test downgrades the verdict.
set -uo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

failures=0
not_run=0

run_step() {
  local label="$1"; shift
  if "$@"; then
    echo "PASS: $label"
  else
    echo "FAIL: $label (exit $?)"
    failures=$((failures + 1))
  fi
}

echo "== Muse configuration =="
run_step "agents.json parses" bash -c 'python3 -m json.tool tools/muse/agents.json >/dev/null'
run_step "validate_muse_assets.py" python3 skills/validate_muse_assets.py
run_step "bash -n studio scripts (including verify-local.sh itself)" \
  bash -n tools/muse/run-studio.sh tools/muse/install-autopilot.sh \
          tools/muse/mirror-milestone.sh tools/muse/verify-local.sh
run_step "validator scripts parse" python3 -c "import ast, pathlib; [ast.parse(pathlib.Path(p).read_text()) for p in ['skills/validate_muse_assets.py','skills/validate_workflow_assets.py','skills/validate_skills.py']]"

echo "== Shared workflow and skill validation =="
run_step "validate_workflow_assets.py" python3 skills/validate_workflow_assets.py
run_step "validate_skills.py" python3 skills/validate_skills.py

# Locate the Unity game project across layouts, in order:
#   1. game/                     (repository layout)
#   2. $ECLIPSIA_GAME_DIR        (explicit override)
#   3. ~/workspace/Eclipsia      (live layout)
# The first candidate containing Tools/run_validators.py wins.
GAME_DIR=""
for candidate in "$ROOT/game" "${ECLIPSIA_GAME_DIR:-}" "$HOME/workspace/Eclipsia"; do
  if [[ -n "$candidate" && -f "$candidate/Tools/run_validators.py" ]]; then
    GAME_DIR="$candidate"
    break
  fi
done

echo "== Unity project static validators =="
if [[ -n "$GAME_DIR" ]]; then
  echo "Game project: $GAME_DIR"
  run_step "Unity project static validators ($GAME_DIR)" \
    bash -c 'cd "$1" && python3 Tools/run_validators.py' _ "$GAME_DIR"
else
  echo "NOT RUN: no game project with Tools/run_validators.py found (checked game/, \$ECLIPSIA_GAME_DIR, ~/workspace/Eclipsia)."
  not_run=$((not_run + 1))
fi

echo "== Unity project self-tests =="
if [[ -n "$GAME_DIR" && -f "$GAME_DIR/Tools/run_self_tests.sh" ]]; then
  run_step "Unity project self-tests ($GAME_DIR)" \
    bash -c 'cd "$1" && bash Tools/run_self_tests.sh' _ "$GAME_DIR"
else
  echo "NOT RUN: Tools/run_self_tests.sh not present in the detected game project${GAME_DIR:+ ($GAME_DIR)}."
  not_run=$((not_run + 1))
fi

echo "== Local diff hygiene =="
run_step "git diff --check" git diff --check

echo "== Verdict =="
if (( failures > 0 )); then
  echo "FAIL: local validation finished with $failures failed check(s) and $not_run NOT RUN. Unity Editor compile/EditMode/PlayMode and real-device tests remain separate evidence gates."
  exit 1
fi
if (( not_run > 0 )); then
  echo "INCOMPLETE: $not_run NOT RUN (all checks that ran passed, but NOT RUN is not PASS). Unity Editor compile/EditMode/PlayMode and real-device tests remain separate evidence gates."
  exit 4
fi
echo "PASS: local validation finished; every check ran and passed. Unity Editor compile/EditMode/PlayMode and real-device tests remain separate evidence gates."
exit 0
