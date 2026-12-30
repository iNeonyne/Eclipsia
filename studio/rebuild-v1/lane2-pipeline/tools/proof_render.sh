#!/usr/bin/env bash
# Proof render: import + render 480x270 internal -> 1280x720, verify non-blank.
# Usage: tools/proof_render.sh [out.png]   (default proof/proof_480x270_to_1280x720.png)
set -euo pipefail
BASE="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-$BASE/proof/proof_480x270_to_1280x720.png}"
BLAZIUM="${BLAZIUM:-$HOME/workspace/tools/bin/blazium}"
mkdir -p "$(dirname "$OUT")"
echo "== import =="
timeout 180 xvfb-run -a "$BLAZIUM" --editor --path "$BASE/project" --import --quit
echo "== render =="
timeout 180 xvfb-run -a "$BLAZIUM" --path "$BASE/project" --resolution 1280x720 -- --out="$OUT"
test -s "$OUT" || { echo "FAIL: no proof PNG written"; exit 1; }
echo "== verify =="
python3 "$BASE/tools/verify_proof.py" "$OUT"
echo "NOTE: desktop GL Compatibility proof only. Mobile renderer + POCO FPS/thermal/touch = NOT RUN."
