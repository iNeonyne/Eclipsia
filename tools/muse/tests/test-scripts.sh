#!/usr/bin/env bash
# Behavioural tests for tools/muse scripts (improvement 6: behaviour, not strings).
#
# Everything runs in a temp sandbox with stubbed muse/gh/git/gitleaks/apksigner
# first on PATH and a temp HOME. No real push, upload, release, install or
# network call can happen: the stubs only log their arguments to $CALLS.
#
# Usage: bash tools/muse/tests/test-scripts.sh
# Exit: 0 = all PASS, 1 = at least one FAIL, 4 = some NOT RUN (none failed).
set -uo pipefail

SRC_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
TMP="$(mktemp -d /tmp/eclipsia-script-tests.XXXXXX)"
trap 'rm -rf "$TMP"' EXIT
BIN="$TMP/bin"
HOME_T="$TMP/home"
CALLS="$TMP/calls.log"
mkdir -p "$BIN" "$HOME_T/.config/eclipsia"
: > "$CALLS"
export CALLS

passed=0; failed=0; not_run=0
ok()   { echo "PASS: $1"; passed=$((passed + 1)); }
bad()  { echo "FAIL: $1"; failed=$((failed + 1)); }
skip() { echo "NOT RUN: $1"; not_run=$((not_run + 1)); }

# --- Stubs (log-only; never touch network/GitHub) ---------------------------
cat > "$BIN/muse" <<'STUB'
#!/usr/bin/env bash
echo "muse $*" >> "$CALLS"
printf 'muse-arg: %s\n' "$@" >> "$CALLS"
exit 0
STUB
cat > "$BIN/git" <<'STUB'
#!/usr/bin/env bash
echo "git $*" >> "$CALLS"
case "$*" in
  *ls-remote*) exit 2 ;;                       # tag does not exist remotely
  *show-ref*) exit 1 ;;                        # tag/ref does not exist locally
  *rev-parse*--show-toplevel*) pwd; exit 0 ;;
  *rev-parse*--short*) echo abc1234; exit 0 ;;
  *branch*--show-current*) echo main; exit 0 ;;
  *status*--porcelain*) exit 0 ;;              # clean tree
  *remote*get-url*) echo "https://example.invalid/Eclipsia.git"; exit 0 ;;
  *) exit 0 ;;
esac
STUB
for tool in gh gitleaks apksigner; do
  cat > "$BIN/$tool" <<STUB
#!/usr/bin/env bash
echo "$tool \$*" >> "\$CALLS"
exit 0
STUB
done
chmod +x "$BIN"/*

# Clean environment: stub PATH first, temp HOME, no inherited MUSE_* defaults.
run_clean() { env -i PATH="$BIN:/usr/bin:/bin" HOME="$HOME_T" CALLS="$CALLS" "$@"; }

make_sandbox() { # make_sandbox <dir>: copy studio scripts into a fake repo root
  mkdir -p "$1/tools/muse" "$1/skills"
  cp "$SRC_ROOT/tools/muse/run-studio.sh" "$SRC_ROOT/tools/muse/mirror-milestone.sh" \
     "$SRC_ROOT/tools/muse/verify-local.sh" "$SRC_ROOT/tools/muse/install-autopilot.sh" \
     "$SRC_ROOT/tools/muse/agents.json" "$SRC_ROOT/tools/muse/STUDIO_PROMPT.md" \
     "$1/tools/muse/" 2>/dev/null
}

# --- Runner: safe defaults ---------------------------------------------------
if [[ -f "$SRC_ROOT/tools/muse/run-studio.sh" ]]; then
  R="$TMP/runner"; make_sandbox "$R"
  : > "$CALLS"
  out="$(run_clean MUSE_VERIFY_AFTER_RUN=0 bash "$R/tools/muse/run-studio.sh" "behavioural test task" 2>&1)"; code=$?
  if [[ $code -eq 0 ]] && grep -q '^muse ' "$CALLS"; then
    ok "runner invokes stubbed muse (exit 0)"
  else
    bad "runner invokes stubbed muse (exit $code; output: $out)"
  fi
  if grep -qx 'muse-arg: --disable-approval' "$CALLS"; then
    bad "runner default args contain no --disable-approval"
  else
    ok "runner default args contain no --disable-approval"
  fi
  if grep -Eq '^muse-arg: .*execution_capacity=16$|^muse-arg: --capacity$' "$CALLS"; then
    ok "runner default capacity is 16"
  else
    bad "runner default capacity is 16 (args: $(grep '^muse ' "$CALLS" | cut -c1-200))"
  fi
  if grep -qx 'muse-arg: proxy-only' "$CALLS"; then
    ok "runner default network is proxy-only"
  else
    bad "runner default network is proxy-only"
  fi
  if grep -Eq '^muse-arg: (--max-model-steps=60|60)$' "$CALLS" && grep -qx 'muse-arg: --max-model-steps' "$CALLS" || grep -qx 'muse-arg: --max-model-steps=60' "$CALLS"; then
    ok "runner default max model steps is 60"
  else
    bad "runner default max model steps is 60"
  fi
  if grep -qx 'muse-arg: high' "$CALLS"; then
    ok "runner default reasoning effort is high"
  else
    bad "runner default reasoning effort is high"
  fi

  # --- Runner: approval bypass only via explicit opt-in ----------------------
  optin_ok=0
  for attempt in env flag allow-flag; do
    : > "$CALLS"
    case "$attempt" in
      env)        run_clean MUSE_VERIFY_AFTER_RUN=0 MUSE_DISABLE_APPROVAL=1 \
                    ECLIPSIA_DISABLE_APPROVAL=1 MUSE_ALLOW_DISABLE_APPROVAL=1 \
                    ECLIPSIA_ALLOW_DISABLE_APPROVAL=1 \
                    bash "$R/tools/muse/run-studio.sh" "opt-in test task" >/dev/null 2>&1 ;;
      flag)       run_clean MUSE_VERIFY_AFTER_RUN=0 \
                    bash "$R/tools/muse/run-studio.sh" --disable-approval "opt-in test task" >/dev/null 2>&1 ;;
      allow-flag) run_clean MUSE_VERIFY_AFTER_RUN=0 \
                    bash "$R/tools/muse/run-studio.sh" --allow-disable-approval "opt-in test task" >/dev/null 2>&1 ;;
    esac
    if grep -qx 'muse-arg: --disable-approval' "$CALLS"; then optin_ok=1; break; fi
  done
  if [[ $optin_ok -eq 1 ]]; then
    ok "runner opt-in adds --disable-approval (via $attempt)"
  else
    bad "runner opt-in adds --disable-approval (no env/flag opt-in worked)"
  fi

  # --- Runner: stop flag refuses ---------------------------------------------
  touch "$R/.eclipsia-stop" "$HOME_T/.config/eclipsia/STOP"
  : > "$CALLS"
  out="$(run_clean MUSE_VERIFY_AFTER_RUN=0 bash "$R/tools/muse/run-studio.sh" "should refuse" 2>&1)"; code=$?
  rm -f "$R/.eclipsia-stop" "$HOME_T/.config/eclipsia/STOP"
  if [[ $code -ne 0 ]] && ! grep -q '^muse ' "$CALLS"; then
    ok "runner refuses to run when a stop flag exists (exit $code, muse not called)"
  else
    bad "runner refuses to run when a stop flag exists (exit $code; output: $out)"
  fi
else
  skip "runner tests (run-studio.sh missing)"
fi

# --- Mirror: dry-run + owner-go ----------------------------------------------
if [[ -f "$SRC_ROOT/tools/muse/mirror-milestone.sh" ]]; then
  M="$TMP/mirror"; make_sandbox "$M"
  printf '#!/usr/bin/env bash\nexit 0\n' > "$M/tools/muse/verify-local.sh"  # stub: not under test here
  printf 'fake apk\n' > "$M/dummy.apk"
  MILESTONE="test-milestone"

  # Dry-run: owner-go supplied (stdin and/or env variants), expect exit 0 and
  # zero push/release calls in the stub log.
  dry_ok=0; dry_pushed=0
  for form in "--dry-run $MILESTONE --no-apk" "$MILESTONE --no-apk --dry-run" \
              "$MILESTONE --dry-run --no-apk" "--dry-run $MILESTONE dummy.apk" \
              "$MILESTONE dummy.apk --dry-run"; do
    for go in stdin env; do
      : > "$CALLS"
      # shellcheck disable=SC2086 # $form is a fixed word list above
      if [[ "$go" == stdin ]]; then
        out="$(printf '%s\nYES\n' "$MILESTONE" | run_clean bash "$M/tools/muse/mirror-milestone.sh" $form 2>&1)"; code=$?
      else
        out="$(run_clean ECLIPSIA_OWNER_GO="$MILESTONE" OWNER_GO="$MILESTONE" \
                 ECLIPSIA_MIRROR_OWNER_GO="$MILESTONE" \
                 bash "$M/tools/muse/mirror-milestone.sh" $form </dev/null 2>&1)"; code=$?
      fi
      if grep -Eq '^git .*push|^gh .*release' "$CALLS"; then dry_pushed=1; fi
      if [[ $code -eq 0 ]] && ! grep -Eq '^git .*push|^gh .*release' "$CALLS"; then
        dry_ok=1; break 2
      fi
    done
  done
  if [[ $dry_pushed -eq 1 ]]; then
    bad "mirror --dry-run makes no push/release calls (stub log shows a push/release call)"
  elif [[ $dry_ok -eq 1 ]]; then
    ok "mirror --dry-run makes no push/release calls (form: $form, owner-go via $go)"
  else
    bad "mirror --dry-run makes no push/release calls (no dry-run form succeeded; last exit $code, output: $out)"
  fi

  # Without owner-go: must abort (non-zero, owner/confirm wording, no push/release).
  nogo_ok=0; nogo_pushed=0; last_out=""
  for form in "$MILESTONE --no-apk" "$MILESTONE dummy.apk"; do
    : > "$CALLS"
    # shellcheck disable=SC2086
    out="$(run_clean bash "$M/tools/muse/mirror-milestone.sh" $form </dev/null 2>&1)"; code=$?
    last_out="$out"
    if grep -Eq '^git .*push|^gh .*release' "$CALLS"; then nogo_pushed=1; fi
    if [[ $code -ne 0 ]] && ! grep -Eq '^git .*push|^gh .*release' "$CALLS" \
       && grep -qiE 'owner|confirm|explicit go|refus|abort' <<<"$out"; then
      nogo_ok=1; break
    fi
  done
  if [[ $nogo_pushed -eq 1 ]]; then
    bad "mirror without owner-go aborts (stub log shows it pushed/released anyway)"
  elif [[ $nogo_ok -eq 1 ]]; then
    ok "mirror without owner-go aborts (form: $form)"
  else
    bad "mirror without owner-go aborts (no owner-go refusal seen; last output: $last_out)"
  fi
else
  skip "mirror tests (mirror-milestone.sh missing)"
fi

# --- verify-local: NOT RUN is INCOMPLETE (exit 4), never PASS -----------------
if [[ -f "$SRC_ROOT/tools/muse/verify-local.sh" ]]; then
  V="$TMP/verify"; make_sandbox "$V"
  for v in validate_muse_assets.py validate_workflow_assets.py validate_skills.py; do
    printf 'import sys; sys.exit(0)\n' > "$V/skills/$v"
  done
  # No game/ in sandbox, temp HOME has no workspace/Eclipsia, override points nowhere.
  out="$(run_clean ECLIPSIA_GAME_DIR="$TMP/no-such-game" bash "$V/tools/muse/verify-local.sh" 2>&1)"; code=$?
  if [[ $code -eq 4 ]] && grep -q 'INCOMPLETE: [0-9]* NOT RUN' <<<"$out" \
     && ! grep -q '^PASS: local validation' <<<"$out"; then
    ok "verify-local NOT RUN verdict is INCOMPLETE with exit 4"
  else
    bad "verify-local NOT RUN verdict is INCOMPLETE with exit 4 (exit $code; output tail: $(tail -3 <<<"$out"))"
  fi
  if grep -q 'real-device' <<<"$out" && ! grep -q 'POCO' <<<"$out"; then
    ok "verify-local uses real-device wording (no POCO)"
  else
    bad "verify-local uses real-device wording (no POCO)"
  fi

  # All present and passing -> PASS exit 0 (repo game/ layout detected).
  mkdir -p "$V/game/Tools"
  printf 'import sys; sys.exit(0)\n' > "$V/game/Tools/run_validators.py"
  printf '#!/usr/bin/env bash\nexit 0\n' > "$V/game/Tools/run_self_tests.sh"
  out="$(run_clean bash "$V/tools/muse/verify-local.sh" 2>&1)"; code=$?
  if [[ $code -eq 0 ]] && grep -q '^PASS: local validation' <<<"$out"; then
    ok "verify-local PASS (exit 0) only when every check ran and passed"
  else
    bad "verify-local PASS (exit 0) only when every check ran and passed (exit $code; output tail: $(tail -3 <<<"$out"))"
  fi

  # Live layout via $ECLIPSIA_GAME_DIR is honoured when game/ is absent.
  rm -rf "$V/game"
  mkdir -p "$TMP/live-game/Tools"
  printf 'import sys; sys.exit(0)\n' > "$TMP/live-game/Tools/run_validators.py"
  printf '#!/usr/bin/env bash\nexit 0\n' > "$TMP/live-game/Tools/run_self_tests.sh"
  out="$(run_clean ECLIPSIA_GAME_DIR="$TMP/live-game" bash "$V/tools/muse/verify-local.sh" 2>&1)"; code=$?
  if [[ $code -eq 0 ]] && grep -q "$TMP/live-game" <<<"$out"; then
    ok "verify-local detects game project via \$ECLIPSIA_GAME_DIR (live layout)"
  else
    bad "verify-local detects game project via \$ECLIPSIA_GAME_DIR (exit $code; output tail: $(tail -3 <<<"$out"))"
  fi
else
  skip "verify-local tests (verify-local.sh missing)"
fi

echo "== Summary: $passed PASS, $failed FAIL, $not_run NOT RUN =="
if [[ $failed -gt 0 ]]; then exit 1; fi
if [[ $not_run -gt 0 ]]; then exit 4; fi
exit 0
