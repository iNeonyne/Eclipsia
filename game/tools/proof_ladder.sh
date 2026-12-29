#!/usr/bin/env bash
# Eclipsia Blazium proof ladder (Cycle 8). Usage:
#   proof_ladder.sh [--with-apk <out.apk>] [--json <out.json>]
# Rungs: STATIC -> IMPORTED -> AUTOTEST -> RUNTIME -> BUILT -> DEVICE.
# Import-before-autotest is enforced (2026-12-29): if IMPORTED
# fails, AUTOTEST/RUNTIME/BUILT are NOT RUN (blocked), never run
# against an unimported tree — missing .ctex files otherwise
# cascade into thousands of fake test failures (see
# studio/evidence/lazybind-atlas-code-2026-12-29/).
# DEVICE is always NOT RUN here (needs Neonyne go + real phone).
# Exit 1 if any run rung fails. Local only: never sends/publishes.
set -uo pipefail
PROJECT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
B="${BLAZIUM:-$HOME/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64}"
APK=""; JSON=""
while [ $# -gt 0 ]; do case "$1" in
  --with-apk) APK="$2"; shift 2;; --json) JSON="$2"; shift 2;;
  *) echo "usage: $0 [--with-apk out.apk] [--json out.json]" >&2; exit 2;; esac; done
declare -A R
run() { local rung="$1"; shift; echo "== $rung: $*"
  # Cold import measured >600s (truth rerun 2026-12-28); IMPORTED
  # gets 1200s, every other rung keeps 600s.
  local limit=600; [ "$rung" = IMPORTED ] && limit=1200
  if timeout "$limit" "$@" >"/tmp/eclipsia-ladder-$rung.log" 2>&1; then R[$rung]=PASS
  else R[$rung]=FAIL; tail -n 20 "/tmp/eclipsia-ladder-$rung.log"; fi
  echo "$rung ${R[$rung]}"; }
echo "Blazium: $(timeout 30 "$B" --headless --version 2>/dev/null)"
run STATIC python3 "$PROJECT/tools/residency_audit.py"
run IMPORTED "$B" --headless --path "$PROJECT" --import
if [ "${R[IMPORTED]}" = PASS ]; then
  run AUTOTEST "$B" --headless --path "$PROJECT" --aw-dir=res://tests/gdscript
  grep -E "Tests Run|Passing|Failing" /tmp/eclipsia-ladder-AUTOTEST.log || true
  run RUNTIME "$B" --headless --path "$PROJECT" --quit-after 180
else
  R[AUTOTEST]=NOT_RUN; R[RUNTIME]=NOT_RUN
  echo "AUTOTEST NOT RUN (blocked: IMPORTED ${R[IMPORTED]}; import-before-autotest enforced)"
  echo "RUNTIME NOT RUN (blocked: IMPORTED ${R[IMPORTED]})"
fi
if [ -n "$APK" ] && [ "${R[IMPORTED]}" != PASS ]; then
  R[BUILT]=NOT_RUN; echo "BUILT NOT RUN (blocked: IMPORTED ${R[IMPORTED]})"
elif [ -n "$APK" ]; then
  mkdir -p "$(dirname "$APK")"
  run BUILT "$B" --headless --path "$PROJECT" --export-debug "Android" "$APK"
  if [ "${R[BUILT]}" = PASS ] && [ -f "$APK" ]; then
    ls -l "$APK"; sha256sum "$APK"
    AAPT="$(find "$HOME/workspace/tools/android-sdk/build-tools" -maxdepth 2 -name aapt2 2>/dev/null | sort -V | tail -1)"
    [ -n "$AAPT" ] && "$AAPT" dump badging "$APK" 2>/dev/null | head -3 || true
  else R[BUILT]=FAIL; fi
else R[BUILT]=NOT_RUN; echo "BUILT NOT RUN (no --with-apk)"; fi
R[DEVICE]=NOT_RUN; echo "DEVICE NOT RUN (POCO install/FPS/thermal need Neonyne go)"
FAIL=0; for k in STATIC IMPORTED AUTOTEST RUNTIME BUILT; do
  [ "${R[$k]:-NOT_RUN}" = FAIL ] && FAIL=1; done
if [ -n "$JSON" ]; then mkdir -p "$(dirname "$JSON")"
  printf '{"engine":"Blazium 0.9.149","STATIC":"%s","IMPORTED":"%s","AUTOTEST":"%s","RUNTIME":"%s","BUILT":"%s","DEVICE":"NOT_RUN"}\n' \
    "${R[STATIC]}" "${R[IMPORTED]}" "${R[AUTOTEST]}" "${R[RUNTIME]}" "${R[BUILT]}" > "$JSON"
  cat "$JSON"; fi
[ "$FAIL" = 0 ] && echo "PROOF LADDER PASS (device NOT RUN)" || echo "PROOF LADDER FAIL"
exit "$FAIL"
