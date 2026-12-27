#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
ORIG_PWD="$PWD"
cd "$ROOT"

usage() {
  echo "Usage: tools/muse/mirror-milestone.sh <milestone-id> [--no-apk|<signed-apk-path>] [--dry-run] [--allow-debug-cert]" >&2
  echo "This is the only normal GitHub source-mirror path. Use only after a major milestone is complete." >&2
  echo "Owner go is required: interactively type the milestone id when prompted," >&2
  echo "or set ECLIPSIA_OWNER_GO=<milestone-id> for a non-interactive run." >&2
  echo "With a non-default ECLIPSIA_MIRROR_REMOTE/ECLIPSIA_MIRROR_BRANCH, the" >&2
  echo "confirmation must be '<milestone-id> <remote> <branch>' instead." >&2
}

MILESTONE=""
APK_INPUT=""
NO_APK=0
DRY_RUN=0
ALLOW_DEBUG_CERT=0

for arg in "$@"; do
  case "$arg" in
    --no-apk)
      if [[ -n "$APK_INPUT" ]]; then
        echo "--no-apk cannot be combined with an APK path." >&2; usage; exit 2
      fi
      NO_APK=1
      ;;
    --dry-run) DRY_RUN=1 ;;
    --allow-debug-cert) ALLOW_DEBUG_CERT=1 ;;
    -h|--help) usage; exit 0 ;;
    --*)
      echo "Unknown option: $arg" >&2; usage; exit 2
      ;;
    *)
      if [[ -z "$MILESTONE" ]]; then
        MILESTONE="$arg"
      elif [[ -z "$APK_INPUT" && "$NO_APK" -eq 0 ]]; then
        APK_INPUT="$arg"
      else
        echo "Unexpected extra argument: $arg" >&2; usage; exit 2
      fi
      ;;
  esac
done

if [[ -z "$MILESTONE" ]]; then
  usage; exit 2
fi
if ! [[ "$MILESTONE" =~ ^[A-Za-z0-9][A-Za-z0-9._-]{0,39}$ ]]; then
  echo "Milestone ID may contain only letters, numbers, dot, underscore and hyphen." >&2
  exit 2
fi
# An omitted APK means a source-only milestone, same as --no-apk.
if [[ -z "$APK_INPUT" ]]; then
  NO_APK=1
fi
# Resolve a relative APK path against the caller's directory first.
if [[ "$NO_APK" -eq 0 && ! -f "$APK_INPUT" && -f "$ORIG_PWD/$APK_INPUT" ]]; then
  APK_INPUT="$ORIG_PWD/$APK_INPUT"
fi
if [[ "$NO_APK" -eq 0 && ( ! -f "$APK_INPUT" || "$APK_INPUT" != *.apk ) ]]; then
  echo "APK path must exist and end in .apk (or use --no-apk for a source-only milestone)." >&2
  exit 2
fi

REMOTE="${ECLIPSIA_MIRROR_REMOTE:-origin}"
MIRROR_BRANCH="${ECLIPSIA_MIRROR_BRANCH:-main}"
TAG="milestone-$MILESTONE"
OVERRIDE=0
if [[ "$REMOTE" != "origin" || "$MIRROR_BRANCH" != "main" ]]; then
  OVERRIDE=1
fi

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "DRY RUN: argument validation only; nothing will be fetched, pushed or released."
  echo "Plan for milestone '$MILESTONE':"
  echo "  1. Require owner go (type the milestone id, or ECLIPSIA_OWNER_GO=<milestone-id>)."
  if [[ "$OVERRIDE" -eq 1 ]]; then
    echo "     Non-default mirror target override: remote='$REMOTE' branch='$MIRROR_BRANCH'"
    echo "     Confirmation would have to be: $MILESTONE $REMOTE $MIRROR_BRANCH"
  fi
  echo "  2. Require a clean tree; resume from .git/eclipsia-mirror-$MILESTONE.state if present."
  echo "  3. Fetch $REMOTE/$MIRROR_BRANCH and require local HEAD to be a fast-forward (never force-push)."
  echo "  4. Run tools/muse/verify-local.sh and redacted gitleaks dir + history scans."
  if [[ "$NO_APK" -eq 1 ]]; then
    echo "  5. Source-only milestone (--no-apk): no APK verification, no draft release."
  else
    echo "  5. Verify APK signature with apksigner; pin cert SHA-256 if ECLIPSIA_EXPECTED_CERT_SHA256"
    echo "     or tools/muse/expected-cert-sha256.txt is set; refuse Android debug certs"
    echo "     unless --allow-debug-cert is given."
  fi
  echo "  6. Create (or reuse own recorded) annotated tag $TAG and push HEAD + tag to $REMOTE/$MIRROR_BRANCH."
  if [[ "$NO_APK" -eq 0 ]]; then
    echo "  7. Upload APK + SHA256SUMS.txt to an unpublished draft GitHub release for $TAG."
  fi
  echo "Dry run complete. Re-run without --dry-run to execute."
  exit 0
fi

if ! git rev-parse --show-toplevel >/dev/null 2>&1; then
  echo "Run inside the local Eclipsia Git working copy." >&2
  exit 2
fi
GIT_DIR="$(git rev-parse --absolute-git-dir 2>/dev/null || true)"
if [[ -z "$GIT_DIR" || ! -d "$GIT_DIR" ]]; then GIT_DIR="$ROOT/.git"; fi
HEAD_SHA="$(git rev-parse HEAD)"
STATE_FILE="$GIT_DIR/eclipsia-mirror-$MILESTONE.state"

# --- Resumable state -------------------------------------------------------
# Key=value lines, parsed (never sourced). Stages: tagged, pushed, released.
# push-failed means a push failed and the just-created local tag was removed
# again (it had not reached the remote), so a rerun recreates it cleanly.
STATE_STAGE=""
STATE_HEAD=""
STATE_REMOTE=""
STATE_BRANCH=""
STATE_TAG_CREATED_BY_US=0
STATE_APK_SHA256=""
if [[ -f "$STATE_FILE" ]]; then
  while IFS='=' read -r key value || [[ -n "$key" ]]; do
    case "$key" in
      stage) STATE_STAGE="$value" ;;
      head) STATE_HEAD="$value" ;;
      remote) STATE_REMOTE="$value" ;;
      branch) STATE_BRANCH="$value" ;;
      tag_created_by_us) STATE_TAG_CREATED_BY_US="$value" ;;
      apk_sha256) STATE_APK_SHA256="$value" ;;
      milestone|tag) : ;;
      *) : ;;
    esac
  done < "$STATE_FILE"
  case "$STATE_STAGE" in
    tagged|pushed|released|push-failed) ;;
    *)
      echo "Mirror state file $STATE_FILE has unknown stage '$STATE_STAGE'. Inspect it manually; refusing to guess." >&2
      exit 2
      ;;
  esac
  if [[ -n "$STATE_HEAD" && "$STATE_HEAD" != "$HEAD_SHA" ]]; then
    echo "Milestone $MILESTONE was already recorded at commit $STATE_HEAD, but HEAD is now $HEAD_SHA." >&2
    echo "Milestone IDs are never reused for a different snapshot. Use a new milestone id." >&2
    exit 2
  fi
  if [[ -n "$STATE_REMOTE" && ( "$STATE_REMOTE" != "$REMOTE" || "$STATE_BRANCH" != "$MIRROR_BRANCH" ) ]]; then
    echo "Milestone $MILESTONE was recorded for $STATE_REMOTE/$STATE_BRANCH, not $REMOTE/$MIRROR_BRANCH." >&2
    echo "Resume with the recorded target, or use a new milestone id." >&2
    exit 2
  fi
  echo "Resuming milestone $MILESTONE from recorded stage: $STATE_STAGE"
fi

APK=""
APK_SHA256=""
if [[ "$NO_APK" -eq 0 ]]; then
  APK="$(cd "$(dirname "$APK_INPUT")" && pwd)/$(basename "$APK_INPUT")"
  APK_SHA256="$(sha256sum "$APK" | awk '{print $1}')"
  if [[ -n "$STATE_APK_SHA256" && "$STATE_APK_SHA256" != "$APK_SHA256" ]]; then
    echo "APK for milestone $MILESTONE differs from the APK recorded in $STATE_FILE." >&2
    echo "Refusing to swap the milestone artifact. Use the recorded APK or a new milestone id." >&2
    exit 2
  fi
fi

write_state() {
  local stage="$1" tmp
  tmp="$(mktemp "$GIT_DIR/.eclipsia-mirror-state.XXXXXX")"
  {
    echo "milestone=$MILESTONE"
    echo "tag=$TAG"
    echo "stage=$stage"
    echo "head=$HEAD_SHA"
    echo "remote=$REMOTE"
    echo "branch=$MIRROR_BRANCH"
    echo "tag_created_by_us=$STATE_TAG_CREATED_BY_US"
    if [[ -n "$APK_SHA256" ]]; then
      echo "apk_sha256=$APK_SHA256"
    elif [[ -n "$STATE_APK_SHA256" ]]; then
      echo "apk_sha256=$STATE_APK_SHA256"
    fi
  } > "$tmp"
  mv "$tmp" "$STATE_FILE"
  STATE_STAGE="$stage"
}

if [[ -n "$(git status --porcelain --untracked-files=all)" ]]; then
  echo "Refusing to mirror an uncommitted workspace. Complete and commit the milestone locally first." >&2
  exit 2
fi
if ! git remote get-url "$REMOTE" >/dev/null 2>&1; then
  echo "Git remote '$REMOTE' is not configured." >&2
  exit 2
fi

# Local tag: reuse only our own recorded tag pointing at HEAD; anything else
# is a pre-existing tag we must never overwrite or silently adopt.
LOCAL_TAG_EXISTS=0
if git show-ref --verify --quiet "refs/tags/$TAG"; then
  LOCAL_TAG_EXISTS=1
  TAG_TARGET="$(git rev-list -n 1 "$TAG")"
  if [[ "$STATE_TAG_CREATED_BY_US" != "1" ]]; then
    echo "Milestone tag $TAG already exists locally and was not recorded as created by this script. Never reuse milestone IDs." >&2
    exit 2
  fi
  if [[ "$TAG_TARGET" != "$HEAD_SHA" ]]; then
    echo "Recorded milestone tag $TAG points at $TAG_TARGET, not HEAD $HEAD_SHA. Refusing to move it." >&2
    exit 2
  fi
  echo "Reusing recorded local tag $TAG (points at HEAD)."
fi

# --- Tooling checks (local only, before owner go) ---------------------------
if [[ "$NO_APK" -eq 0 ]] && ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI is required to upload the APK draft release. Install from https://cli.github.com/." >&2
  exit 127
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

# --- APK signature, cert pinning, debug-cert refusal -----------------------
if [[ "$NO_APK" -eq 0 ]]; then
  if ! command -v apksigner >/dev/null 2>&1; then
    echo "apksigner is required to verify a signed APK before mirroring." >&2
    exit 127
  fi
  echo "Verifying APK signature..."
  CERT_OUTPUT=""
  if ! CERT_OUTPUT="$(apksigner verify --verbose --print-certs "$APK" 2>&1)"; then
    echo "apksigner verification FAILED for $APK:" >&2
    echo "$CERT_OUTPUT" >&2
    exit 2
  fi
  CERT_DNS="$(printf '%s\n' "$CERT_OUTPUT" | sed -n 's/.*certificate DN: //p')"
  CERT_DIGESTS="$(printf '%s\n' "$CERT_OUTPUT" \
    | sed -n 's/.*certificate SHA-256 digest: //p' \
    | tr -d ':[:space:]' | tr '[:upper:]' '[:lower:]')"
  if [[ -z "$CERT_DIGESTS" ]]; then
    echo "Could not read a signer certificate SHA-256 digest from apksigner output. Refusing to mirror." >&2
    exit 2
  fi
  echo "APK signer certificate DN(s):"
  printf '%s\n' "$CERT_DNS" | sed 's/^/  /'
  echo "APK signer certificate SHA-256 digest(s):"
  printf '%s\n' "$CERT_DIGESTS" | sed 's/^/  /'

  if printf '%s\n' "$CERT_DNS" | grep -qi 'CN=Android Debug'; then
    if [[ "$ALLOW_DEBUG_CERT" -eq 1 ]]; then
      echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!" >&2
      echo "WARNING: --allow-debug-cert given; mirroring an APK signed with the" >&2
      echo "Android DEBUG certificate. This is NOT a release signature." >&2
      echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!" >&2
    else
      echo "Refusing to mirror: APK is signed with the Android debug certificate (CN=Android Debug)." >&2
      echo "Sign with the release keystore, or pass --allow-debug-cert explicitly if this is intentional." >&2
      exit 2
    fi
  fi

  EXPECTED_CERT=""
  EXPECTED_CERT_SOURCE=""
  if [[ -n "${ECLIPSIA_EXPECTED_CERT_SHA256:-}" ]]; then
    EXPECTED_CERT="$ECLIPSIA_EXPECTED_CERT_SHA256"
    EXPECTED_CERT_SOURCE="ECLIPSIA_EXPECTED_CERT_SHA256"
  elif [[ -f "$ROOT/tools/muse/expected-cert-sha256.txt" ]]; then
    EXPECTED_CERT="$(grep -v '^[[:space:]]*#' "$ROOT/tools/muse/expected-cert-sha256.txt" \
      | grep -v '^[[:space:]]*$' | head -n 1 || true)"
    EXPECTED_CERT_SOURCE="tools/muse/expected-cert-sha256.txt"
  fi
  if [[ -n "$EXPECTED_CERT" ]]; then
    EXPECTED_CERT="$(printf '%s' "$EXPECTED_CERT" | tr -d ':[:space:]' | tr '[:upper:]' '[:lower:]')"
    if ! [[ "$EXPECTED_CERT" =~ ^[0-9a-f]{64}$ ]]; then
      echo "Expected cert SHA-256 from $EXPECTED_CERT_SOURCE is not a 64-digit hex digest. Fix it before mirroring." >&2
      exit 2
    fi
    if ! printf '%s\n' "$CERT_DIGESTS" | grep -qx "$EXPECTED_CERT"; then
      echo "Refusing to mirror: APK signer cert SHA-256 does not match the pinned digest from $EXPECTED_CERT_SOURCE." >&2
      echo "  pinned: $EXPECTED_CERT" >&2
      echo "  actual: $(printf '%s' "$CERT_DIGESTS" | tr '\n' ' ')" >&2
      exit 2
    fi
    echo "Signer cert matches pinned SHA-256 from $EXPECTED_CERT_SOURCE."
  else
    echo "WARNING: no expected cert SHA-256 pinned (ECLIPSIA_EXPECTED_CERT_SHA256 unset and" >&2
    echo "tools/muse/expected-cert-sha256.txt absent). Any non-debug signature will pass." >&2
    echo "Pin the release cert digest above before the first real milestone mirror." >&2
  fi
fi

# --- Owner go ---------------------------------------------------------------
echo
echo "Milestone mirror summary:"
echo "  milestone: $MILESTONE (tag $TAG)"
echo "  commit:    $HEAD_SHA"
echo "  target:    $REMOTE/$MIRROR_BRANCH"
if [[ "$OVERRIDE" -eq 1 ]]; then
  echo "  WARNING: non-default mirror target from ECLIPSIA_MIRROR_REMOTE/ECLIPSIA_MIRROR_BRANCH:" >&2
  echo "           remote='$REMOTE' branch='$MIRROR_BRANCH' (defaults are origin/main)" >&2
fi
if [[ "$NO_APK" -eq 1 ]]; then
  echo "  APK:       none (source-only milestone; no draft release)"
else
  echo "  APK:       $APK"
  echo "  APK SHA-256: $APK_SHA256 (uploaded to an unpublished draft release)"
fi
if [[ -n "$STATE_STAGE" ]]; then
  echo "  resume:    recorded stage '$STATE_STAGE' in $STATE_FILE"
fi

EXPECTED_GO="$MILESTONE"
if [[ "$OVERRIDE" -eq 1 ]]; then
  EXPECTED_GO="$MILESTONE $REMOTE $MIRROR_BRANCH"
fi

if [[ -n "${ECLIPSIA_OWNER_GO:-}" ]]; then
  if [[ "$ECLIPSIA_OWNER_GO" != "$EXPECTED_GO" ]]; then
    echo "Refusing to mirror: ECLIPSIA_OWNER_GO does not exactly match the required confirmation." >&2
    if [[ "$OVERRIDE" -eq 1 ]]; then
      echo "With a non-default target it must be '<milestone-id> <remote> <branch>'." >&2
    else
      echo "It must be exactly the milestone id." >&2
    fi
    exit 3
  fi
  echo "Owner go accepted from ECLIPSIA_OWNER_GO."
elif [[ -t 0 ]]; then
  echo "Owner go required. This pushes source + tag to $REMOTE/$MIRROR_BRANCH$([[ "$NO_APK" -eq 0 ]] && echo ' and uploads the APK to a draft release')."
  printf "Type '%s' to proceed: " "$EXPECTED_GO"
  read -r TYPED_GO || TYPED_GO=""
  if [[ "$TYPED_GO" != "$EXPECTED_GO" ]]; then
    echo "Refusing to mirror: typed confirmation did not match. Nothing was pushed." >&2
    exit 3
  fi
  echo "Owner go accepted."
else
  echo "Refusing to mirror: no owner go. Run interactively and type the milestone id," >&2
  echo "or set ECLIPSIA_OWNER_GO=<milestone-id> for a non-interactive run." >&2
  exit 3
fi

if [[ "$STATE_STAGE" == "released" ]]; then
  echo "Milestone $MILESTONE already mirrored and draft release created (stage: released). Nothing to do."
  exit 0
fi
if [[ "$STATE_STAGE" == "pushed" && "$NO_APK" -eq 1 ]]; then
  echo "Milestone $MILESTONE already mirrored source-only (stage: pushed). Nothing to do."
  echo "Re-run with an APK path if a draft release should still be created for $TAG."
  exit 0
fi

# --- External checks ---------------------------------------------------------
if [[ "$NO_APK" -eq 0 ]] && ! gh auth status >/dev/null 2>&1; then
  echo "Authenticate GitHub CLI before mirroring: gh auth login" >&2
  exit 2
fi

REMOTE_TAG_TARGET="$(git ls-remote "$REMOTE" "refs/tags/$TAG^{}" 2>/dev/null | awk '{print $1}')"
if [[ -z "$REMOTE_TAG_TARGET" ]]; then
  # Lightweight remote tag (no peel line): fall back to the ref itself.
  REMOTE_TAG_TARGET="$(git ls-remote "$REMOTE" "refs/tags/$TAG" 2>/dev/null | awk '{print $1}')"
fi
if [[ -n "$REMOTE_TAG_TARGET" ]]; then
  if [[ -n "$STATE_STAGE" && "$REMOTE_TAG_TARGET" == "$HEAD_SHA" ]]; then
    echo "Remote tag $TAG already points at HEAD (recorded milestone); resuming."
  else
    echo "Milestone tag $TAG already exists remotely and does not match this recorded milestone. Never overwrite a milestone snapshot." >&2
    exit 2
  fi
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

TEMP_DIR=""
cleanup() {
  if [[ -n "$TEMP_DIR" && -d "$TEMP_DIR" ]]; then rm -rf "$TEMP_DIR"; fi
}
trap cleanup EXIT

CHECKSUM_FILE=""
if [[ "$NO_APK" -eq 0 ]]; then
  TEMP_DIR="$(mktemp -d /tmp/eclipsia-apk-mirror.XXXXXX)"
  CHECKSUM_FILE="$TEMP_DIR/SHA256SUMS.txt"
  (cd "$(dirname "$APK")" && sha256sum "$(basename "$APK")") > "$CHECKSUM_FILE"
fi

# --- Tag ---------------------------------------------------------------------
if [[ "$LOCAL_TAG_EXISTS" -eq 0 ]]; then
  echo "Creating immutable local milestone tag $TAG..."
  git tag -a "$TAG" -m "Eclipsia milestone $MILESTONE"
  LOCAL_TAG_EXISTS=1
  STATE_TAG_CREATED_BY_US=1
  write_state "tagged"
elif [[ "$STATE_STAGE" != "pushed" ]]; then
  write_state "tagged"
fi

# --- Push --------------------------------------------------------------------
if [[ "$STATE_STAGE" == "pushed" ]]; then
  echo "Source + tag already pushed (recorded stage: pushed); skipping push."
else
  echo "Mirroring source snapshot to $REMOTE/$MIRROR_BRANCH and tag $TAG..."
  if ! git push "$REMOTE" "HEAD:refs/heads/$MIRROR_BRANCH" "refs/tags/$TAG"; then
    echo "Push FAILED for milestone $MILESTONE." >&2
    # A multi-ref push is not atomic: check whether the tag reached the
    # remote before deciding whether the local tag is an orphan.
    PUSHED_TAG_TARGET="$(git ls-remote "$REMOTE" "refs/tags/$TAG^{}" 2>/dev/null | awk '{print $1}')"
    if [[ -z "$PUSHED_TAG_TARGET" ]]; then
      PUSHED_TAG_TARGET="$(git ls-remote "$REMOTE" "refs/tags/$TAG" 2>/dev/null | awk '{print $1}')"
    fi
    if [[ "$PUSHED_TAG_TARGET" == "$HEAD_SHA" ]]; then
      write_state "tagged"
      echo "The tag $TAG did reach $REMOTE, so the local tag is kept (not an orphan)." >&2
      echo "Fix the push problem, then re-run the same command to resume." >&2
    elif [[ "$STATE_TAG_CREATED_BY_US" == "1" ]]; then
      git tag -d "$TAG" >/dev/null
      write_state "push-failed"
      echo "Removed the just-created local tag $TAG (it was never pushed), so no orphan remains." >&2
      echo "Fix the push problem, then re-run the same command; it will recreate the tag and retry." >&2
    else
      echo "Local tag $TAG was not created by this script; leaving it untouched." >&2
      echo "Fix the push problem, then re-run the same command to resume." >&2
    fi
    exit 4
  fi
  write_state "pushed"
fi

# --- Draft release -----------------------------------------------------------
if [[ "$NO_APK" -eq 0 ]]; then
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
  RELEASE_EXISTS=0
  if gh release view "$TAG" >/dev/null 2>&1; then
    RELEASE_EXISTS=1
  fi
  if [[ "$RELEASE_EXISTS" -eq 1 ]]; then
    IS_DRAFT="$(gh release view "$TAG" --json isDraft --jq .isDraft 2>/dev/null || echo unknown)"
    if [[ "$IS_DRAFT" != "true" ]]; then
      echo "A non-draft release for $TAG already exists. Refusing to modify a published release." >&2
      exit 2
    fi
    echo "Draft release for $TAG already exists (partial earlier run); uploading APK + checksum to it..."
    if ! gh release upload "$TAG" \
      "$APK#Eclipsia-$MILESTONE.apk" \
      "$CHECKSUM_FILE#SHA256SUMS.txt" \
      --clobber; then
      echo "Draft release upload FAILED. Source + tag are pushed and kept (stage: pushed)." >&2
      echo "Re-run the same command to resume only the release step." >&2
      exit 4
    fi
  else
    echo "Uploading signed APK and checksum to an unpublished GitHub draft release..."
    if ! gh release create "$TAG" \
      "$APK#Eclipsia-$MILESTONE.apk" \
      "$CHECKSUM_FILE#SHA256SUMS.txt" \
      --draft \
      --title "Eclipsia milestone $MILESTONE" \
      --notes-file "$NOTES"; then
      echo "Draft release creation FAILED. Source + tag are pushed and kept (stage: pushed)." >&2
      echo "Re-run the same command to resume only the release step; do not create a new milestone id." >&2
      exit 4
    fi
  fi
  write_state "released"
  echo "Draft archive created. It is not public until a human publishes it."
fi

echo "Milestone mirror complete. Local development remains authoritative; GitHub is the milestone/archive mirror only."
