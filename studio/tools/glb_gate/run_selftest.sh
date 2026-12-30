#!/usr/bin/env bash
# glb_gate + visual-regression self-test. Fixtures are generated in /tmp,
# never committed (GLBs stay local). Exit 0 only if good PASSes, bad and
# inverted FAIL, identical image diff=0 PASSes and mutated image FAILs.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
FIX="${TMPDIR:-/tmp}/glb_gate_fixtures"
fail=0
python3 "$HERE/make_fixtures.py" "$FIX" || exit 2

echo "== good.glb (expect PASS, exit 0)"
python3 "$HERE/glb_gate.py" "$FIX/good.glb" --profile building --uv-padding 0.00195
[ $? -eq 0 ] || { echo "SELFTEST FAIL: good.glb did not PASS"; fail=1; }

echo "== bad.glb (expect FAIL, exit 1)"
python3 "$HERE/glb_gate.py" "$FIX/bad.glb" --profile building
[ $? -eq 1 ] || { echo "SELFTEST FAIL: bad.glb did not FAIL"; fail=1; }

echo "== inverted.glb (expect FAIL, exit 1)"
python3 "$HERE/glb_gate.py" "$FIX/inverted.glb"
[ $? -eq 1 ] || { echo "SELFTEST FAIL: inverted.glb did not FAIL"; fail=1; }

echo "== visual regression (expect identical PASS diff 0, mutated FAIL diff>0)"
python3 - "$FIX" <<'PY'
from PIL import Image, ImageDraw
import sys
img = Image.new("RGB", (640, 360), (40, 60, 90))
d = ImageDraw.Draw(img); d.rectangle([100, 80, 300, 280], fill=(200, 170, 60))
img.save(sys.argv[1] + "/proof_640.png")
mut = img.copy(); ImageDraw.Draw(mut).rectangle([320, 0, 639, 179], fill=(255, 0, 255))
mut.save(sys.argv[1] + "/proof_640_mutated.png")
PY
python3 "$HERE/../visual_regression/golden_compare.py" \
  "$FIX/proof_640.png" "$FIX/proof_640.png" --diff-out "$FIX/diff_identical.png"
[ $? -eq 0 ] || { echo "SELFTEST FAIL: identical image did not PASS"; fail=1; }
python3 "$HERE/../visual_regression/golden_compare.py" \
  "$FIX/proof_640.png" "$FIX/proof_640_mutated.png" --diff-out "$FIX/diff_mutated.png"
[ $? -eq 1 ] || { echo "SELFTEST FAIL: mutated image did not FAIL"; fail=1; }

[ $fail -eq 0 ] && echo "SELFTEST PASS" || echo "SELFTEST FAIL"
exit $fail
