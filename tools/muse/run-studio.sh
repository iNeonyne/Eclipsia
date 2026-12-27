#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "\${BASH_SOURCE[0]}")/../.." && pwd)"
AGENTS_FILE="$ROOT/tools/muse/agents.json"

if ! command -v muse >/dev/null 2>&1; then
  echo "Muse Code CLI (muse) is not installed or not on PATH." >&2
  echo "Install it using the official instructions: https://dev.meta.ai/docs/muse-code" >&2
  exit 127
fi
if [[ ! -f "$AGENTS_FILE" ]]; then
  echo "Missing Muse agent definitions: $AGENTS_FILE" >&2
  exit 2
fi
if [[ $# -eq 0 ]]; then
  echo "Usage: tools/muse/run-studio.sh \"Describe the Eclipsia task or milestone\"" >&2
  exit 2
fi

cd "$ROOT"
PROMPT="Load the project skill eclipsia-autonomous-studio. Run the full autonomous studio loop: discover, plan, independently challenge, implement, test, independently review, repair, integrate, run the improvement scan, and report. Execute all work inside the approved Eclipsia roadmap/canon/budget without per-ticket approval. Use Muse Workflows when available; otherwise delegate specialist subagents. Isolate parallel writers in worktrees. Do not stop after planning. Preserve all owner gates. Task: $*"

# Capacity is a runtime ceiling, not a promise of simultaneous workers.
# Muse enforces model/effort/account and CPU limits; excess workflow tasks queue.
CAPACITY="\${MUSE_EXECUTION_CAPACITY:-64}"
if ! [[ "$CAPACITY" =~ ^[0-9]+$ ]] || (( CAPACITY < 1 || CAPACITY > 64 )); then
  echo "MUSE_EXECUTION_CAPACITY must be an integer from 1 to 64." >&2
  exit 2
fi

exec muse exec --agents "$(cat "$AGENTS_FILE")" -c "agents.execution_capacity=$CAPACITY" "$PROMPT"
