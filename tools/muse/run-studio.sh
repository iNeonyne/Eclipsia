#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

usage() {
  echo "Usage: tools/muse/run-studio.sh [--disable-approval] [--ignore-stop] \"Describe the Eclipsia task or milestone\"" >&2
  echo "This runner works on the current local checkout. It never fetches, pushes, opens PRs or publishes releases." >&2
  echo "Approval is ON by default. --disable-approval (or MUSE_DISABLE_APPROVAL=1) is an explicit per-run opt-in." >&2
  echo "Defaults: capacity 16, max model steps 60, network proxy-only, reasoning effort high" >&2
  echo "(override via MUSE_EXECUTION_CAPACITY, MUSE_MAX_MODEL_STEPS, MUSE_SANDBOX_NETWORK, MUSE_REASONING_EFFORT)." >&2
}

DISABLE_APPROVAL=0
IGNORE_STOP=0
TASK_WORDS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --disable-approval) DISABLE_APPROVAL=1; shift ;;
    --ignore-stop) IGNORE_STOP=1; shift ;;
    -h|--help) usage; exit 0 ;;
    --) shift; TASK_WORDS+=("$@"); break ;;
    --*)
      echo "Unknown option: $1 (put the task after -- if it starts with --)" >&2
      usage; exit 2
      ;;
    *) TASK_WORDS+=("$1"); shift ;;
  esac
done
if [[ ${#TASK_WORDS[@]} -eq 0 ]]; then usage; exit 2; fi
TASK="${TASK_WORDS[*]}"

if [[ "${MUSE_DISABLE_APPROVAL:-}" == "1" ]]; then
  DISABLE_APPROVAL=1
elif [[ -n "${MUSE_DISABLE_APPROVAL:-}" && "${MUSE_DISABLE_APPROVAL}" != "0" ]]; then
  echo "WARNING: MUSE_DISABLE_APPROVAL='${MUSE_DISABLE_APPROVAL}' is not recognised; approval stays ON." >&2
  echo "Set MUSE_DISABLE_APPROVAL=1 (or pass --disable-approval) to opt out explicitly." >&2
fi

# --- Daily digest ------------------------------------------------------------
START_TS="$(date +%s)"
DIGEST_DIR="$HOME/.local/state/eclipsia"
DIGEST_LOG="$DIGEST_DIR/digests.log"
DIGEST_DONE=0
PROMPT_FILE=""
finish() {
  local rc=$?
  trap - EXIT
  if [[ -n "$PROMPT_FILE" ]]; then rm -f "$PROMPT_FILE"; fi
  if [[ "$DIGEST_DONE" -eq 0 ]]; then
    DIGEST_DONE=1
    local duration=$(( $(date +%s) - START_TS ))
    local clean_task
    clean_task="$(printf '%s' "$TASK" | tr '\n\r\t' '   ' | cut -c1-200)"
    if mkdir -p "$DIGEST_DIR" 2>/dev/null; then
      printf '%s exit=%s duration=%ss task=%s\n' \
        "$(date '+%Y-%m-%d %H:%M:%S %z')" "$rc" "$duration" "$clean_task" \
        >> "$DIGEST_LOG" 2>/dev/null || true
    fi
  fi
  exit "$rc"
}
trap finish EXIT

# --- Stop flag ----------------------------------------------------------------
STOP_FLAGS=()
if [[ -e "$ROOT/.eclipsia-stop" ]]; then STOP_FLAGS+=("$ROOT/.eclipsia-stop"); fi
if [[ -e "$HOME/.config/eclipsia/STOP" ]]; then STOP_FLAGS+=("$HOME/.config/eclipsia/STOP"); fi
if [[ ${#STOP_FLAGS[@]} -gt 0 ]]; then
  if [[ "$IGNORE_STOP" -eq 1 ]]; then
    echo "WARNING: --ignore-stop given; running despite stop flag(s): ${STOP_FLAGS[*]}" >&2
  else
    echo "Refusing to run: stop flag present (${STOP_FLAGS[*]})." >&2
    echo "Work was explicitly stopped. Remove the flag after an owner resume go," >&2
    echo "or pass --ignore-stop explicitly for this one run." >&2
    exit 3
  fi
fi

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
  echo "Scheduled Muse run skipped: local working tree is dirty."
  exit 0
fi

# --- Defaults (sane, escalate per task via env) --------------------------------
CAPACITY="${MUSE_EXECUTION_CAPACITY:-16}"
MAX_STEPS="${MUSE_MAX_MODEL_STEPS:-60}"
NETWORK="${MUSE_SANDBOX_NETWORK:-proxy-only}"
EFFORT="${MUSE_REASONING_EFFORT:-high}"

for value in "$CAPACITY" "$MAX_STEPS"; do
  if ! [[ "$value" =~ ^[0-9]{1,4}$ ]]; then
    echo "Execution capacity and max model steps must be integers." >&2
    exit 2
  fi
done
CAPACITY=$((10#$CAPACITY))
MAX_STEPS=$((10#$MAX_STEPS))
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
case "$EFFORT" in
  low|medium|high|ultra) ;;
  *) echo "MUSE_REASONING_EFFORT must be low, medium, high or ultra." >&2; exit 2 ;;
esac

# --- Lockfile (one studio run per checkout) ------------------------------------
if ! command -v flock >/dev/null 2>&1; then
  echo "flock is required to guard against concurrent studio runs." >&2
  exit 127
fi
GIT_DIR="$(git rev-parse --absolute-git-dir 2>/dev/null || true)"
if [[ -n "$GIT_DIR" && -d "$GIT_DIR" ]]; then
  LOCK_FILE="$GIT_DIR/eclipsia-studio.lock"
else
  LOCK_FILE="/tmp/eclipsia-studio.lock"
fi
exec 9>"$LOCK_FILE"
if ! flock -n 9; then
  echo "Refusing to run: another studio run holds $LOCK_FILE." >&2
  echo "Wait for it to finish; do not delete the lock file while a run is active." >&2
  exit 4
fi

PROMPT_FILE="$(mktemp /tmp/eclipsia-muse-prompt.XXXXXX)"

cat "$PROMPT_TEMPLATE" > "$PROMPT_FILE"
{
  echo
  echo "## Current local run"
  echo "Repository: Eclipsia local working copy"
  echo "Current branch: $(git branch --show-current 2>/dev/null || echo detached)"
  echo "Current revision: $(git rev-parse --short HEAD)"
  echo "Task: $TASK"
} >> "$PROMPT_FILE"

APPROVAL_ARGS=()
echo "Running Muse against the current local Eclipsia checkout."
echo "No GitHub fetch, push, PR, release or APK upload is part of this run."
echo "Direct-agent capacity ceiling: $CAPACITY total including the lead."
echo "Max model steps: $MAX_STEPS. Reasoning effort: $EFFORT."
echo "Muse OS sandbox remains enabled. Network mode: $NETWORK."
if [[ "$DISABLE_APPROVAL" -eq 1 ]]; then
  APPROVAL_ARGS=(--disable-approval)
  echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!" >&2
  echo "WARNING: approval is DISABLED for this run by explicit opt-in" >&2
  echo "(--disable-approval or MUSE_DISABLE_APPROVAL=1). Actions that would" >&2
  echo "normally need an approval card will proceed without one." >&2
  echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!" >&2
else
  echo "Approval: ON (default)."
fi

RUN_RC=0
muse exec \
  --trust-workspace \
  "${APPROVAL_ARGS[@]+"${APPROVAL_ARGS[@]}"}" \
  --sandbox-network "$NETWORK" \
  --reasoning-effort "$EFFORT" \
  --max-model-steps "$MAX_STEPS" \
  --agents "$(cat "$AGENTS_FILE")" \
  -c "agents.execution_capacity=$CAPACITY" \
  --prompt-file "$PROMPT_FILE" || RUN_RC=$?

if [[ "$RUN_RC" -ne 0 ]]; then
  echo "Muse run failed with exit code $RUN_RC; skipping post-run validation." >&2
  exit "$RUN_RC"
fi

if [[ "${MUSE_VERIFY_AFTER_RUN:-1}" == "1" ]]; then
  echo "Running local repository and Unity-project validation..."
  VERIFY_RC=0
  bash "$VERIFY" || VERIFY_RC=$?
  if [[ "$VERIFY_RC" -ne 0 ]]; then
    echo "Post-run validation failed with exit code $VERIFY_RC." >&2
    exit "$VERIFY_RC"
  fi
else
  echo "Local post-run validation skipped by MUSE_VERIFY_AFTER_RUN=0."
fi

echo "Local Muse run complete. All code remains in the current local checkout."
