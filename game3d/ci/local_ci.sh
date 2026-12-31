#!/usr/bin/env bash
# Eclipsia local CI — one command, the real gate until GitHub Actions
# activates (studio/CI-BLAZIUM.md; Actions NOT RUN, workflow-scope token).
#
#   bash game3d/ci/local_ci.sh
#
# Steps (all run; summary at end; exit 1 if any FAIL):
#   1. engine identity (pinned Blazium 0.9.149, never upstream Godot)
#   2. manifest/upload gate on changed+untracked game3d files
#      (studio/tools/pack_manifest/upload_gate.py; documented local-only
#      Elyra staging/halo GLBs excluded and named, everything else gated)
#   3. headless import + SCRIPT ERROR scrape (exit code alone is not proof)
#   4. parse own scripts (gdparse, addons excluded) + gdlint changed files
#   5. gdUnit4 suite via zero-test guard (tests must run, count > 0)
#   6. boot smoke: main scene (boot_loader -> demo) 90 frames headless
#   7. input-replay smoke: tests/smoke/replay_briarford.json vs demo scene
#
# Env: GODOT_BIN, CI_OUT, SKIP_BOOT=1, SKIP_REPLAY=1.
# Headless PASS = logic only. POCO install/FPS/touch/thermal, Android
# export, fresh-player playtest: NOT RUN here, never implied.
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_ROOT="$(cd "$PROJECT_DIR/.." && pwd)"
GODOT_BIN="${GODOT_BIN:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
OUT="${CI_OUT:-$PROJECT_DIR/ci-out}"
mkdir -p "$OUT"
cd "$REPO_ROOT" || exit 2

declare -a RESULTS=()
record() { RESULTS+=("$1|$2"); echo "== $1: $2 =="; }

scrape_errors() { # logfile -> count of SCRIPT ERROR / Parse Error lines
  grep -cE "SCRIPT ERROR|Parse Error" "$1" 2>/dev/null || true
}

# 1. engine identity -------------------------------------------------------
echo "== engine =="
if [ -x "$GODOT_BIN" ] && "$GODOT_BIN" --version >"$OUT/engine.log" 2>&1; then
  cat "$OUT/engine.log"
  if grep -q "0.9.149" "$OUT/engine.log"; then
    record "engine 0.9.149 pin" "PASS"
  else
    record "engine 0.9.149 pin" "FAIL (unexpected version, see ci-out/engine.log)"
  fi
else
  record "engine 0.9.149 pin" "FAIL (not executable: $GODOT_BIN)"
fi

# 2. manifest / upload gate ------------------------------------------------
echo "== manifest gate (changed+untracked game3d files) =="
if command -v git >/dev/null && [ -f studio/tools/pack_manifest/upload_gate.py ]; then
  git status --porcelain -- game3d | sed 's/^...//' >"$OUT/changed.txt"
  # Expand untracked directories to files; drop CI output + .godot cache.
  : >"$OUT/gate-files.txt"
  : >"$OUT/gate-excluded.txt"
  while IFS= read -r p; do
    [ -n "$p" ] || continue
    if [ -d "$p" ]; then
      find "$p" -type f >>"$OUT/gate-files.txt"
    else
      echo "$p" >>"$OUT/gate-files.txt"
    fi
  done <"$OUT/changed.txt"
  grep -vE '^game3d/(ci-out|game3d/ci-out)/|/\.godot/' "$OUT/gate-files.txt" \
    >"$OUT/gate-files.tmp" || true
  mv "$OUT/gate-files.tmp" "$OUT/gate-files.txt"
  # Documented local-only candidate GLBs (LFS budget exceeded, held local
  # in hourly uploads): named here, never silently dropped. Any OTHER
  # GLB/LFS type still blocks in the gate below.
  grep -E '^game3d/assets/models/elyra_(staging|halo)\.' "$OUT/gate-files.txt" \
    >>"$OUT/gate-excluded.txt" || true
  grep -vE '^game3d/assets/models/elyra_(staging|halo)\.' "$OUT/gate-files.txt" \
    >"$OUT/gate-files.tmp" || true
  mv "$OUT/gate-files.tmp" "$OUT/gate-files.txt"
  echo "gate files: $(wc -l <"$OUT/gate-files.txt")  excluded local-only: $(wc -l <"$OUT/gate-excluded.txt")"
  sed 's/^/  excluded-local-only: /' "$OUT/gate-excluded.txt"
  if python3 studio/tools/pack_manifest/upload_gate.py --stdin \
      <"$OUT/gate-files.txt" >"$OUT/manifest-gate.log" 2>&1; then
    cat "$OUT/manifest-gate.log"
    record "manifest gate" "PASS"
  else
    cat "$OUT/manifest-gate.log"
    record "manifest gate" "FAIL (see ci-out/manifest-gate.log)"
  fi
else
  record "manifest gate" "NOT RUN (git or upload_gate.py missing)"
fi

# 3. headless import --------------------------------------------------------
echo "== import =="
timeout 300 "$GODOT_BIN" --headless --path "$PROJECT_DIR" --import \
  >"$OUT/import.log" 2>&1
code=$?
errs="$(scrape_errors "$OUT/import.log")"
echo "import exit=$code script_errors=$errs"
if [ "$code" -eq 0 ] && [ "$errs" -eq 0 ]; then
  record "headless import" "PASS"
else
  grep -E "SCRIPT ERROR|Parse Error" "$OUT/import.log" | head -20
  record "headless import" "FAIL (exit=$code script_errors=$errs)"
fi

# 4. parse + lint -----------------------------------------------------------
echo "== parse (gdparse own scripts, addons excluded) =="
GDPARSE="$(command -v gdparse || echo "$HOME/workspace/tools/bin/gdparse")"
GDLINT="$(command -v gdlint || echo "$HOME/workspace/tools/bin/gdlint")"
if [ -x "$GDPARSE" ]; then
  if find "$PROJECT_DIR/scripts" "$PROJECT_DIR/tests" -name '*.gd' -print0 \
      | xargs -0 "$GDPARSE" >"$OUT/parse.log" 2>&1; then
    record "gdparse own scripts" "PASS"
  else
    tail -20 "$OUT/parse.log"
    record "gdparse own scripts" "FAIL (see ci-out/parse.log)"
  fi
else
  record "gdparse own scripts" "NOT RUN (gdparse missing)"
fi

echo "== gdlint changed own .gd files =="
if [ -x "$GDLINT" ] && command -v git >/dev/null; then
  { git diff --name-only HEAD -- 'game3d/scripts' 'game3d/tests' | grep '\.gd$'
    git ls-files --others --exclude-standard game3d/scripts game3d/tests | grep '\.gd$'
  } | sort -u >"$OUT/lint-files.txt"
  if [ -s "$OUT/lint-files.txt" ]; then
    # shellcheck disable=SC2046
    if "$GDLINT" $(cat "$OUT/lint-files.txt") >"$OUT/lint.log" 2>&1; then
      record "gdlint changed files" "PASS ($(wc -l <"$OUT/lint-files.txt") files)"
    else
      cat "$OUT/lint.log"
      record "gdlint changed files" "FAIL (see ci-out/lint.log)"
    fi
  else
    record "gdlint changed files" "PASS (no changed .gd files)"
  fi
else
  record "gdlint changed files" "NOT RUN (gdlint or git missing)"
fi

# 5. gdUnit4 via zero-test guard -------------------------------------------
echo "== gdUnit4 tests (zero-test guard) =="
GODOT_BIN="$GODOT_BIN" PROJECT_DIR="$PROJECT_DIR" TEST_DIR="res://tests" \
  REPORT_DIR="$OUT/reports" LOG_FILE="$OUT/tests.log" \
  timeout 300 bash studio/tools/gdunit4_zero_test_guard.sh \
  >"$OUT/guard.log" 2>&1
code=$?
cat "$OUT/guard.log"
if [ "$code" -eq 0 ]; then
  record "gdUnit4 tests" "PASS"
else
  record "gdUnit4 tests" "FAIL (guard exit=$code, see ci-out/tests.log)"
fi

# 6. boot smoke --------------------------------------------------------------
if [ "${SKIP_BOOT:-0}" = "1" ]; then
  record "boot smoke (main scene, 90 frames)" "NOT RUN (SKIP_BOOT=1)"
else
  echo "== boot smoke =="
  timeout 120 "$GODOT_BIN" --headless --path "$PROJECT_DIR" --quit-after 90 \
    >"$OUT/boot.log" 2>&1
  code=$?
  errs="$(scrape_errors "$OUT/boot.log")"
  cat "$OUT/boot.log"
  if [ "$code" -eq 0 ] && [ "$errs" -eq 0 ] \
      && grep -q "DEMO dialogue cues=" "$OUT/boot.log"; then
    record "boot smoke (main scene, 90 frames)" "PASS"
  else
    record "boot smoke (main scene, 90 frames)" \
      "FAIL (exit=$code script_errors=$errs, see ci-out/boot.log)"
  fi
fi

# 7. input-replay smoke --------------------------------------------------------
if [ "${SKIP_REPLAY:-0}" = "1" ]; then
  record "input-replay smoke" "NOT RUN (SKIP_REPLAY=1)"
else
  echo "== input-replay smoke =="
  timeout 180 "$GODOT_BIN" --headless --path "$PROJECT_DIR" \
    res://tests/smoke/smoke.tscn >"$OUT/smoke.log" 2>&1
  code=$?
  errs="$(scrape_errors "$OUT/smoke.log")"
  cat "$OUT/smoke.log"
  if [ "$code" -eq 0 ] && [ "$errs" -eq 0 ] && grep -q "^SMOKE PASS" "$OUT/smoke.log"; then
    record "input-replay smoke" "PASS"
  else
    record "input-replay smoke" \
      "FAIL (exit=$code script_errors=$errs, see ci-out/smoke.log)"
  fi
fi

# summary ---------------------------------------------------------------------
echo
echo "================ LOCAL CI SUMMARY ================"
fails=0
for r in "${RESULTS[@]}"; do
  printf '%-42s %s\n' "${r%%|*}" "${r#*|}"
  case "${r#*|}" in FAIL*) fails=$((fails + 1));; esac
done
echo "NOT RUN: POCO install/FPS/touch/thermal, Android export with addons,"
echo "         fresh-player playtest, GitHub Actions, independent QC (owed)"
echo "Chapter 1 NOT READY, Slice Proof NOT PASSED (unchanged by CI PASS)"
if [ "$fails" -eq 0 ]; then
  echo "LOCAL CI PASS"
  exit 0
fi
echo "LOCAL CI FAIL ($fails step(s))"
exit 1
