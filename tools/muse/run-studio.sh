#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

usage() {
  echo "Usage: tools/muse/run-studio.sh \"Describe the Eclipsia task or milestone\"" >&2
  echo "This runner works on the current local checkout. It never fetches, pushes, opens PRs or publishes releases." >&2
}
if [[ $# -eq 0 ]]; then usage; exit 2; fi
if ! command -v muse >/dev/null 2>&1; then
  echo "Muse Code CLI is missing. Install: curl -fsSL https://dev.meta.ai/install.sh | bash" >&2
  exit 127
fi
if ! git rev-parse --show-toplevel >/dev/null 2>&1; then
  echo "Run this command inside the local Eclipsia Git working copy." >&2
  exit 2
fi

AGENTS_FILE="$ROOT/tools/muse/agents.json"
PROMPT_TEMPLATE="$ROOT/tools/muse/STUDIO_PROMPT.md"
VERIFY="$ROOT/tools/muse/verify-local.sh"
if [[ ! -s "$AGENTS_FILE" || ! -s "$PROMPT_TEMPLATE" || ! -s "$VERIFY" ]]; then
  echo "Muse studio files are incomplete. Re-check the local Eclipsia checkout." >&2
  exit 2
fi
python3 -m json.tool "$AGENTS_FILE" >/dev/null

if [[ "${MUSE_REQUIRE_CLEAN:-0}" == "1" && -n "$(git status --porcelain --untracked-files=all)" ]]; then
  echo "Scheduled Muse run skipped: local working tree is dirty." >&2
  exit 0
fi

CAPACITY="$(printenv MUSE_EXECUTION_CAPACITY || true)"
MAX_STEPS="$(printenv MUSE_MAX_MODEL_STEPS || true)"
NETWORK="$(printenv MUSE_SANDBOX_NETWORK || true)"
EFFORT="$(printenv MUSE_REASONING_EFFORT || true)"
if [[ -z "$CAPACITY" ]]; then CAPACITY=64; fi
if [[ -z "$MAX_STEPS" ]]; then MAX_STEPS=180; fi
if [[ -z "$NETWORK" ]]; then NETWORK=unrestricted; fi
if [[ -z "$EFFORT" ]]; then EFFORT=ultra; fi

for value in "$CAPACITY" "$MAX_STEPS"; do
  if ! [[ "$value" =~ ^[0-9]+$ ]]; then
    echo "Execution capacity and max model steps must be integers." >&2
    exit 2
  fi
done
if (( CAPACITY < 1 || CAPACITY > 64 )); then
  echo "MUSE_EXECUTION_CAPACITY must be 1..64 (lead included)." >&2
  exit 2
fi
if (( MAX_STEPS < 1 || MAX_STEPS > 1000 )); then
  echo "MUSE_MAX_MODEL_STEPS must be 1..1000." >&2
  exit 2
fi
case "$NETWORK" in
  proxy-only|restricted|unrestricted) ;;
  *) echo "MUSE_SANDBOX_NETWORK must be proxy-only, restricted or unrestricted." >&2; exit 2 ;;
esac

PROMPT_FILE="$(mktemp /tmp/eclipsia-muse-prompt.XXXXXX)"
cleanup() { rm -f "$PROMPT_FILE"; }
trap cleanup EXIT

cat "$PROMPT_TEMPLATE" > "$PROMPT_FILE"
{
  echo
  echo "## Current local run"
  echo "Repository: Eclipsia local working copy"
  echo "Current branch: $(git branch --show-current 2>/dev/null || echo detached)"
  echo "Current revision: $(git rev-parse --short HEAD)"
  echo "Task: $*"
} >> "$PROMPT_FILE"

echo "Running Muse against the current local Eclipsia checkout."
echo "No GitHub fetch, push, PR, release or APK upload is part of this run."
echo "Direct-agent capacity ceiling: $CAPACITY total including the lead."
echo "Muse OS sandbox remains enabled. Network mode: $NETWORK."

muse exec \
  --trust-workspace \
  --disable-approval \
  --sandbox-network "$NETWORK" \
  --reasoning-effort "$EFFORT" \
  --max-model-steps "$MAX_STEPS" \
  --agents "$(cat "$AGENTS_FILE")" \
  -c "agents.execution_capacity=$CAPACITY" \
  --prompt-file "$PROMPT_FILE"

if [[ "\${MUSE_VERIFY_AFTER_RUN:-1}" == "1" ]]; then
  echo "Running local repository and Unity-project validation..."
  bash "$VERIFY"
else
  echo "Local post-run validation skipped by MUSE_VERIFY_AFTER_RUN=0."
fi

echo "Local Muse run complete. All code remains in the current local checkout."
