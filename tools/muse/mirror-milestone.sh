#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

usage() {
  echo "Usage: tools/muse/mirror-milestone.sh <milestone-id> <signed-apk-path>" >&2
  echo "This is the only normal GitHub source-mirror path. Use only after a major milestone is complete." >&2
}
if [[ $# -ne 2 ]]; then usage; echo "A signed APK is required for every mirrored major milestone." >&2; exit 2; fi

MILESTONE="$1"
APK_INPUT="$2"
if ! [[ "$MILESTONE" =~ ^[A-Za-z0-9][A-Za-z0-9._-]{0,39}$ ]]; then
  echo "Milestone ID may contain only letters, numbers, dot, underscore and hyphen." >&2
  exit 2
fi

REMOTE="${ECLIPSIA_MIRROR_REMOTE:-origin}"
MIRROR_BRANCH="${ECLIPSIA_MIRROR_BRANCH:-main}"
TAG="milestone-$MILESTONE"

if ! git rev-parse --show-toplevel >/dev/null 2>&1; then
  echo "Run inside the local Eclipsia Git working copy." >&2
  exit 2
fi
if ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI is required only for milestone/APK mirroring. Install from https://cli.github.com/." >&2
  exit 127
fi
if ! gh auth status >/dev/null 2>&1; then
  echo "Authenticate GitHub CLI before mirroring: gh auth login" >&2
  exit 2
fi
GITLEAKS=""
for candidate in \
  "$ROOT/tools/bin/gitleaks" \
  "$HOME/workspace/tools/apps/bin/gitleaks" \
  "$HOME/workspace/tools/bin/gitleaks"; do
  if [[ -x "$candidate" ]]; then
    GITLEAKS="$candidate"
    break
  fi
done
if [[ -z "$GITLEAKS" ]] && command -v gitleaks >/dev/null 2>&1; then
  GITLEAKS="$(command -v gitleaks)"
fi
if [[ -z "$GITLEAKS" ]]; then
  echo "Gitleaks is required for milestone mirroring. See tools/APPS.md." >&2
  exit 127
fi
"$GITLEAKS" version >/dev/null

if [[ -n "$(git status --porcelain --untracked-files=all)" ]]; then
  echo "Refusing to mirror an uncommitted workspace. Complete and commit the milestone locally first." >&2
  exit 2
fi
if ! git remote get-url "$REMOTE" >/dev/null 2>&1; then
  echo "Git remote '$REMOTE' is not configured." >&2
  exit 2
fi
if git ls-remote --exit-code "$REMOTE" "refs/tags/$TAG" >/dev/null 2>&1; then
  echo "Milestone tag $TAG already exists remotely. Never overwrite a milestone snapshot." >&2
  exit 2
fi
if git show-ref --verify --quiet "refs/tags/$TAG"; then
  echo "Milestone tag $TAG already exists locally. Never reuse milestone IDs." >&2
  exit 2
fi

echo "Refreshing GitHub mirror base (no source edits are fetched into the local working copy)..."
git fetch --no-tags "$REMOTE" "$MIRROR_BRANCH"
REMOTE_REF="refs/remotes/$REMOTE/$MIRROR_BRANCH"
if git show-ref --verify --quiet "$REMOTE_REF"; then
  if ! git merge-base --is-ancestor "$REMOTE_REF" HEAD; then
    echo "Local milestone is not a fast-forward of $REMOTE/$MIRROR_BRANCH. Reconcile history manually; this script never force-pushes." >&2
    exit 3
  fi
fi

echo "Running final local validation..."
bash "$ROOT/tools/muse/verify-local.sh"
git diff --check

echo "Scanning repository files for secrets with fully redacted output..."
"$GITLEAKS" dir --redact --no-banner .
echo "Scanning Git history for secrets with fully redacted output..."
"$GITLEAKS" git --redact --no-banner .

APK=""
CHECKSUM_FILE=""
TEMP_DIR=""
if [[ -n "$APK_INPUT" ]]; then
  if [[ ! -f "$APK_INPUT" || "$APK_INPUT" != *.apk ]]; then
    echo "APK path must exist and end in .apk." >&2
    exit 2
  fi
  if ! command -v apksigner >/dev/null 2>&1; then
    echo "apksigner is required to verify a signed APK before mirroring." >&2
    exit 127
  fi
  APK="$(cd "$(dirname "$APK_INPUT")" && pwd)/$(basename "$APK_INPUT")"
  echo "Verifying APK signature..."
  apksigner verify --verbose "$APK" >/dev/null
  TEMP_DIR="$(mktemp -d /tmp/eclipsia-apk-mirror.XXXXXX)"
  CHECKSUM_FILE="$TEMP_DIR/SHA256SUMS.txt"
  (cd "$(dirname "$APK")" && sha256sum "$(basename "$APK")") > "$CHECKSUM_FILE"
fi

echo "Creating immutable local milestone tag $TAG..."
git tag -a "$TAG" -m "Eclipsia milestone $MILESTONE"

echo "Mirroring source snapshot to $REMOTE/$MIRROR_BRANCH and tag $TAG..."
git push "$REMOTE" "HEAD:refs/heads/$MIRROR_BRANCH" "refs/tags/$TAG"

if [[ -n "$APK" ]]; then
  NOTES="$TEMP_DIR/release-notes.md"
  cat > "$NOTES" <<EOF
# Eclipsia milestone $MILESTONE

This is a **draft archive mirror**, not a published release.

- Source snapshot: $TAG
- Source branch: $REMOTE/$MIRROR_BRANCH
- APK: $(basename "$APK")
- SHA-256: $(awk '{print $1}' "$CHECKSUM_FILE")

Unity Editor/PlayMode, device installation, touch, FPS and thermal claims are only valid when their evidence is attached to the local milestone report.
EOF
  echo "Uploading signed APK and checksum to an unpublished GitHub draft release..."
  gh release create "$TAG" \
    "$APK#Eclipsia-$MILESTONE.apk" \
    "$CHECKSUM_FILE#SHA256SUMS.txt" \
    --draft \
    --title "Eclipsia milestone $MILESTONE" \
    --notes-file "$NOTES"
  echo "Draft archive created. It is not public until a human publishes it."
fi

if [[ -n "$TEMP_DIR" ]]; then rm -rf "$TEMP_DIR"; fi
echo "Milestone mirror complete. Local development remains authoritative; GitHub is the milestone/archive mirror only."
