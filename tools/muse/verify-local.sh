#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

echo "== Muse configuration =="
python3 -m json.tool tools/muse/agents.json >/dev/null
python3 skills/validate_muse_assets.py
bash -n tools/muse/run-studio.sh tools/muse/install-autopilot.sh tools/muse/mirror-milestone.sh
python3 -c "import ast, pathlib; [ast.parse(pathlib.Path(p).read_text()) for p in ['skills/validate_muse_assets.py','skills/validate_workflow_assets.py','skills/validate_skills.py']]"

echo "== Shared workflow and skill validation =="
python3 skills/validate_workflow_assets.py
python3 skills/validate_skills.py

echo "== Unity project static validators =="
if [[ -f game/Tools/run_validators.py ]]; then
  (cd game && python3 Tools/run_validators.py)
else
  echo "NOT RUN: game/Tools/run_validators.py is not present."
fi

echo "== Unity project self-tests =="
if [[ -f game/Tools/run_self_tests.sh ]]; then
  (cd game && bash Tools/run_self_tests.sh)
else
  echo "NOT RUN: game/Tools/run_self_tests.sh is not present."
fi

echo "== Local diff hygiene =="
git diff --check
echo "PASS: local validation finished. Unity Editor compile/EditMode/PlayMode and POCO tests remain separate evidence gates."
