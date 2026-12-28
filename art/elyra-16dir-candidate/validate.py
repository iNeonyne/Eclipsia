#!/usr/bin/env python3
"""Validate Elyra 16-dir candidate: counts, alpha, cell, pivot, parts coverage."""
from PIL import Image
import json, os, sys
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, PIVOT = 640, 1024, (320, 1014)
results = []
def check(name, ok, detail=""):
    results.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (" | " + detail if detail else ""))

man = json.load(open(f"{ROOT}/manifest.json"))
dirs = man["directions"]
check("manifest 16 directions", len(dirs) == 16, str(len(dirs)))
check("8 authored + 8 derived",
      sum(d["kind"] == "authored" for d in dirs) == 8 and
      sum(d["kind"] == "derived" for d in dirs) == 8)
check("angles cover 0..337.5 step 22.5",
      [d["angle_deg_from_s_clockwise"] for d in dirs] == [i * 22.5 for i in range(16)])
check("crystal count == 12", man["crystals"]["count"] == 12 and
      len(man["crystals"]["orbit_layout"]) == 12)

heights, feet_cx = [], []
for d in dirs:
    im = Image.open(f"{ROOT}/{d['pose']}").convert("RGBA")
    a = np.array(im)[:, :, 3]
    check(f"{d['dir']} cell {W}x{H}", im.size == (W, H), str(im.size))
    corners = [a[0, 0], a[0, -1], a[-1, 0], a[-1, -1]]
    check(f"{d['dir']} transparent corners", max(corners) == 0, str(corners))
    bb = im.getchannel("A").getbbox()
    check(f"{d['dir']} baseline at pivot y", abs(bb[3] - PIVOT[1]) <= 2,
          f"bbox_bottom={bb[3]} pivot_y={PIVOT[1]}")
    heights.append(bb[3] - bb[1])
    feet = a[int(H * 0.93):, :] > 40
    ys, xs = np.where(feet)
    cx = float(xs.mean()) if len(xs) else -1
    feet_cx.append(cx)
    check(f"{d['dir']} feet centroid near pivot x", abs(cx - PIVOT[0]) <= 70,
          f"feet_cx={cx:.0f} pivot_x={PIVOT[0]}")
    semi = float(((a > 8) & (a < 247)).mean())
    check(f"{d['dir']} semi-alpha fringe < 3%", semi < 0.03, f"{semi:.4f}")
    # parts exist + recomposite coverage of full alpha
    union = np.zeros((H, W), dtype=np.uint8)
    for p in man["part_order_back_to_front"]:
        pim = Image.open(f"{ROOT}/{d['parts'][p]}").convert("RGBA")
        assert pim.size == (W, H), (d["dir"], p, pim.size)
        union = np.maximum(union, np.array(pim)[:, :, 3])
    full_a = a
    covered = float((union[full_a > 40] > 40).mean())
    check(f"{d['dir']} 8 parts cover >=99% of pose alpha", covered >= 0.99,
          f"coverage={covered:.4f}")

check("pose height spread <= 24px", max(heights) - min(heights) <= 24,
      f"min={min(heights)} max={max(heights)}")
check("feet centroid spread <= 90px", max(feet_cx) - min(feet_cx) <= 90,
      f"min={min(feet_cx):.0f} max={max(feet_cx):.0f}")

atlas = Image.open(f"{ROOT}/{man['atlas']}")
check("atlas 2560x1024 (8x2 of 320x512)", atlas.size == (2560, 1024), str(atlas.size))
sheet = Image.open(f"{ROOT}/{man['sheet_alpha']}")
check("sheet 2560x4096 (4x4 of 640x1024)", sheet.size == (2560, 4096), str(sheet.size))
for label, rel, size in [
    ("orbit back layer", man["crystals"]["orbit_back"], (W, H)),
    ("orbit front layer", man["crystals"]["orbit_front"], (W, H)),
]:
    im = Image.open(f"{ROOT}/{rel}")
    check(label + " cell+alpha", im.size == size and im.mode == "RGBA", f"{im.size} {im.mode}")
n_clips = sum(1 for d in dirs for k in ("idle", "walk")
              if os.path.exists(f"{ROOT}/{man['clips'][d['dir']][k]}"))
check("32 clip strips (idle+walk x16)", n_clips == 32, str(n_clips))
n_dash = sum(1 for d in dirs if os.path.exists(f"{ROOT}/{man['dash'][d['dir']]}"))
check("16 dash poses", n_dash == 16, str(n_dash))
n_combat = sum(1 for v in man["combat_contact"].values()
               if os.path.exists(f"{ROOT}/{v}"))
check("6 combat contact poses (dual/sword/scythe x SE,S)", n_combat == 6, str(n_combat))
n_parts = sum(1 for d in dirs for p in d["parts"].values()
              if os.path.exists(f"{ROOT}/{p}"))
check("128 part PNGs (8 parts x16 dirs)", n_parts == 128, str(n_parts))

fails = [r for r in results if r["result"] == "FAIL"]
summary = {"checks": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results}
json.dump(summary, open(f"{ROOT}/validation.json", "w"), indent=1)
print(f"\n{summary['pass']}/{summary['checks']} PASS, {summary['fail']} FAIL")
sys.exit(1 if fails else 0)
