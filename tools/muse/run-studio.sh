#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

usage() {
  echo "Usage: tools/muse/run-studio.sh \"Describe the Eclipsia task or milestone\"" >&2
  echo "Set MUSE_AUTO_PR=0 to run locally without pushing or opening a PR." >&2
}
if [[ $# -eq 0 ]]; then usage; exit 2; fi
if ! command -v muse >/dev/null 2>&1; then
  echo "Muse Code CLI is missing. Install: curl -fsSL https://dev.meta.ai/install.sh | bash" >&2
  exit 127
fi
if ! command -v git >/dev/null 2>&1; then
  echo "git is required." >&2
  exit 127
fi

AGENTS_FILE="$ROOT/tools/muse/agents.json"
PROMPT_TEMPLATE="$ROOT/tools/muse/STUDIO_PROMPT.md"
VERIFY="$ROOT/tools/muse/verify-before-pr.sh"
if [[ ! -s "$AGENTS_FILE" || ! -s "$PROMPT_TEMPLATE" || ! -s "$VERIFY" ]]; then
  echo "Muse studio files are incomplete. Re-check the repository checkout." >&2
  exit 2
fi
python3 -m json.tool "$AGENTS_FILE" >/dev/null

AUTO_PR="$(printenv MUSE_AUTO_PR || true)"
if [[ -z "$AUTO_PR" ]]; then AUTO_PR=1; fi
BASE_BRANCH="$(printenv MUSE_BASE_BRANCH || true)"
if [[ -z "$BASE_BRANCH" ]]; then BASE_BRANCH=main; fi
REMOTE="$(printenv MUSE_REMOTE || true)"
if [[ -z "$REMOTE" ]]; then REMOTE=origin; fi
TASK="$*"

if [[ -n "$(git status --porcelain --untracked-files=all)" ]]; then
  echo "Refusing to start with a dirty working tree. Commit, stash, or move existing changes first." >&2
  exit 2
fi

GITLEAKS=""
if [[ "$AUTO_PR" == "1" ]]; then
  if ! command -v gh >/dev/null 2>&1; then
    echo "GitHub CLI (gh) is required for automatic PR creation. Install from https://cli.github.com/ or set MUSE_AUTO_PR=0." >&2
    exit 127
  fi
  if ! gh auth status >/dev/null 2>&1; then
    echo "GitHub CLI is not authenticated. Run 'gh auth login' or set MUSE_AUTO_PR=0." >&2
    exit 2
  fi
  if [[ -x "$ROOT/tools/bin/gitleaks" ]]; then
    GITLEAKS="$ROOT/tools/bin/gitleaks"
  elif command -v gitleaks >/dev/null 2>&1; then
    GITLEAKS="$(command -v gitleaks)"
  else
    echo "Gitleaks is required before automatic source delivery. See tools/APPS.md." >&2
    exit 127
  fi
fi

BRANCH=""
EXISTING_PR_URL=""
if [[ "$AUTO_PR" == "1" ]]; then
  git fetch "$REMOTE" "$BASE_BRANCH"
  OPEN_STUDIO_BRANCH="$(gh pr list --state open --json headRefName,isDraft --jq '.[] | select(.isDraft == true) | select(.headRefName | startswith("muse/studio-")) | .headRefName' | head -n 1)"
  if [[ -n "$OPEN_STUDIO_BRANCH" ]]; then
    BRANCH="$OPEN_STUDIO_BRANCH"
    git fetch "$REMOTE" "$BRANCH"
    if git show-ref --verify --quiet "refs/heads/$BRANCH"; then
      git switch "$BRANCH"
      git merge --ff-only "$REMOTE/$BRANCH"
    else
      git switch --create "$BRANCH" "$REMOTE/$BRANCH"
    fi
    EXISTING_PR_URL="$(gh pr view "$BRANCH" --json url --jq .url)"
    echo "Continuing existing draft PR: $EXISTING_PR_URL"
  else
    BRANCH="muse/studio-$(date -u +%Y%m%d-%H%M%S-%N)"
    git switch --create "$BRANCH" "$REMOTE/$BASE_BRANCH"
  fi
else
  CURRENT_BRANCH="$(git branch --show-current)"
  if [[ -z "$CURRENT_BRANCH" ]]; then
    echo "Detached HEAD: create a branch before running in local-only mode." >&2
    exit 2
  fi
  if [[ "$CURRENT_BRANCH" == "$BASE_BRANCH" ]]; then
    BRANCH="muse/studio-local-$(date -u +%Y%m%d-%H%M%S-%N)"
    git switch --create "$BRANCH"
  else
    BRANCH="$CURRENT_BRANCH"
  fi
fi
BASE_SHA="$(git rev-parse HEAD)"

PROMPT_FILE="$(mktemp /tmp/eclipsia-muse-prompt.XXXXXX)"
BODY_FILE="$(mktemp /tmp/eclipsia-muse-pr.XXXXXX)"
VALIDATION_LOG="$(mktemp /tmp/eclipsia-muse-validation.XXXXXX)"
cleanup() {
  rm -f "$PROMPT_FILE" "$BODY_FILE" "$VALIDATION_LOG"
}
trap cleanup EXIT

cat "$PROMPT_TEMPLATE" > "$PROMPT_FILE"
{
  echo
  echo "## Current run"
  echo "Repository: iNeonyne/Eclipsia"
  echo "Base branch: $BASE_BRANCH"
  echo "Working branch: $BRANCH"
  echo "Task: $TASK"
} >> "$PROMPT_FILE"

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

echo "Starting Muse autonomous studio on $BRANCH (capacity ceiling $CAPACITY including lead)."
echo "The Muse OS sandbox remains enabled. Network mode: $NETWORK."
muse exec \
  --trust-workspace \
  --disable-approval \
  --sandbox-network "$NETWORK" \
  --reasoning-effort "$EFFORT" \
  --max-model-steps "$MAX_STEPS" \
  --agents "$(cat "$AGENTS_FILE")" \
  -c "agents.execution_capacity=$CAPACITY" \
  --prompt-file "$PROMPT_FILE"

if [[ "$(git branch --show-current)" != "$BRANCH" ]]; then
  echo "Muse changed the coordinator checkout branch unexpectedly; refusing delivery." >&2
  exit 3
fi
if [[ -z "$(git status --porcelain --untracked-files=all)" && "$(git rev-parse HEAD)" == "$BASE_SHA" ]]; then
  echo "No repository changes or commits were produced; no PR was created."
  exit 0
fi

echo "Running repository and game validation..."
bash "$VERIFY" 2>&1 | tee "$VALIDATION_LOG"

if [[ "$AUTO_PR" != "1" ]]; then
  echo "Local-only run complete and validated. No push or PR was attempted."
  exit 0
fi

echo "Staging working-tree changes..."
git add -A
if [[ -n "$(git diff --cached --name-only)" ]]; then
  git diff --cached --check
  if [[ -z "$(git config user.name)" || -z "$(git config user.email)" ]]; then
    echo "Git author identity is missing. Set git config user.name and user.email before automatic PR delivery." >&2
    exit 2
  fi
  git commit -m "feat: autonomous Eclipsia studio delivery"
fi

if [[ "$(git rev-parse HEAD)" == "$BASE_SHA" ]]; then
  echo "No committed repository changes exist; no PR was created."
  exit 0
fi

echo "Checking changed file types..."
while IFS= read -r -d '' path; do
  case "$path" in
    *.apk|*.aab|*.keystore|*.jks|*.unitypackage|*.p12|*.pfx|*.env|*.env.*|*/Library/*|*/Logs/*|Library/*|Logs/*)
      echo "Refusing source delivery of prohibited generated/secret artifact: $path" >&2
      exit 3
      ;;
  esac
done < <(git diff --name-only -z "$BASE_SHA"...HEAD)

echo "Scanning changed files for secrets (100% redacted)..."
while IFS= read -r -d '' path; do
  "$GITLEAKS" dir --redact --no-banner "$path"
done < <(git diff --name-only --diff-filter=ACMRT -z "$BASE_SHA"...HEAD)

git diff --check "$BASE_SHA"...HEAD
echo "Scanning new commit history for secrets..."
"$GITLEAKS" git --redact --no-banner --log-opts="$BASE_SHA..HEAD" .

git push --set-upstream "$REMOTE" "$BRANCH"

PR_TITLE="$(printenv MUSE_PR_TITLE || true)"
if [[ -z "$PR_TITLE" ]]; then
  PR_TITLE="Eclipsia autonomous studio: $(printf '%s' "$TASK" | cut -c1-60)"
fi
{
  echo "## Autonomous studio delivery"
  echo
  echo "Task: $TASK"
  echo
  echo "Branch: $BRANCH"
  echo
  echo "## Changes"
  git diff --stat "$REMOTE/$BASE_BRANCH"...HEAD
  echo
  echo "## Validation"
  cat "$VALIDATION_LOG"
  echo
  echo "Gitleaks scans passed with redacted output."
  echo
  echo "This PR was opened as a draft. It is not merged and does not publish an APK or release."
} > "$BODY_FILE"
if [[ -n "$EXISTING_PR_URL" ]]; then
  gh pr edit "$EXISTING_PR_URL" --title "$PR_TITLE" --body-file "$BODY_FILE"
  echo "Existing draft PR updated: $EXISTING_PR_URL"
else
  gh pr create --draft --base "$BASE_BRANCH" --head "$BRANCH" --title "$PR_TITLE" --body-file "$BODY_FILE"
  echo "Draft PR created."
fi
echo "No merge or release was performed."
