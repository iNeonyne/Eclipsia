#!/usr/bin/env python3
"""Validator: shard count (connected components), min gap, palette, PPU/dims, bounds.
CANDIDATE check only — passing here is not final QC."""
import colorsys, json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree

OUT = os.path.dirname(os.path.abspath(__file__))
PPU, CELL = 256, 768
results, failures = {}, []

def check(name, cond, detail=""):
    results[name] = {"pass": bool(cond), "detail": detail}
    if not cond:
        failures.append(f"{name}: {detail}")

def components(alpha):
    mask = alpha > 0
    lab8, n8 = ndimage.label(mask, structure=np.ones((3,3), int))
    lab4, n4 = ndimage.label(mask)  # 4-connectivity
    return mask, lab8, n8, n4

def min_gap(lab, n):
    mask = lab > 0
    best = 1e9
    for i in range(1, n+1):
        others = mask & (lab != i)
        dist = ndimage.distance_transform_edt(~others)
        best = min(best, float(dist[lab == i].min()))
    return best  # centre-to-centre px; gap = best-1

def palette_stats(img):
    px = np.asarray(img)
    opaque = px[px[:, :, 3] > 0][:, :3].astype(float) / 255.0
    mx, mn = opaque.max(axis=1), opaque.min(axis=1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-9), 0)
    # hue via colorsys on unique colours (few)
    uniq, counts = np.unique((opaque*255).astype(np.uint8), axis=0, return_counts=True)
    bad = 0
    for (r, g, b), c in zip(uniq, counts):
        h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
        if s > 0.25 and (h < 0.04 or h > 0.75):  # saturated red/purple/magenta
            bad += int(c)
    whiteish = float(np.mean((mx > 0.75) & (sat < 0.25)))
    return {"opaque_px": int(len(opaque)), "unique_colours": int(len(uniq)),
            "saturated_red_purple_px": bad, "whiteish_fraction": round(whiteish, 3)}

for form in ["dual", "sword", "scythe"]:
    for fr in ["00_freeze", "01_windup", "02_strike", "03_recover"]:
        name = f"{form}_{fr}"
        path = os.path.join(OUT, "frames", name + ".png")
        img = Image.open(path).convert("RGBA")
        dpi = img.info.get("dpi", (0, 0))[0]
        alpha = np.asarray(img)[:, :, 3]
        mask, lab, n8, n4 = components(alpha)
        gap = min_gap(lab, n8) - 1 if n8 > 1 else -1
        ys, xs = np.where(mask)
        margin = int(min(xs.min(), ys.min(), CELL-1-xs.max(), CELL-1-ys.max()))
        pal = palette_stats(img)
        results[name] = {"size": list(img.size), "dpi": round(float(dpi),1),
                         "components_8conn": int(n8), "components_4conn": int(n4),
                         "min_gap_px": round(gap,1), "margin_px": margin, **pal}
        check(name+"_count12", n8 == 12 and n4 == 12, f"8conn={n8} 4conn={n4}")
        check(name+"_gap", gap >= 4, f"min_gap={gap:.1f}px final")
        check(name+"_dims_ppu", img.size == (CELL, CELL) and abs(dpi - PPU) < 2,
              f"size={img.size} dpi={dpi} cell_units={CELL/PPU}")
        check(name+"_margin", margin >= 6, f"margin={margin}px")
        check(name+"_palette", pal["saturated_red_purple_px"] == 0 and pal["whiteish_fraction"] > 0.55,
              str(pal))

# Pool sheet: 12 components, size classes by bbox height (vertical shards)
pool = Image.open(os.path.join(OUT, "sheets", "pool_12shards_4L5M3S.png")).convert("RGBA")
mask, lab, n8, n4 = components(np.asarray(pool)[:, :, 3])
heights = sorted(int((lab == i).any(axis=1).sum()) for i in range(1, n8+1))
# final lengths L128 M96 S64 (notched base -> slightly less); classify by thirds
cls = {"L": sum(1 for h in heights if h > 108), "M": sum(1 for h in heights if 78 < h <= 108),
       "S": sum(1 for h in heights if h <= 78)}
results["pool"] = {"size": list(pool.size), "components": int(n8), "bbox_heights": heights, "classes": cls}
check("pool_count12", n8 == 12, f"n={n8}")
check("pool_4L5M3S", cls == {"L":4,"M":5,"S":3}, str(cls))

for form in ["dual", "sword", "scythe"]:
    sh = Image.open(os.path.join(OUT, "sheets", f"{form}_sheet_4frames.png"))
    check(f"{form}_sheet_dims", sh.size == (CELL*4, CELL), str(sh.size))

# Manifest allocation sums
man = json.load(open(os.path.join(OUT, "manifest.json")))
for form, alloc in [("dual",{"left_blade":4,"right_blade":4,"orbit":4}),
                    ("sword",{"blade":7,"guard":2,"orbit":3}),
                    ("scythe",{"blade":6,"haft":4,"counter_orbit":2})]:
    check(f"{form}_allocation", man["forms"][form]["allocation"] == alloc,
          str(man["forms"][form]["allocation"]))

out = {"status": "CANDIDATE validator — not final QC", "pass": not failures,
       "failures": failures, "results": results}
json.dump(out, open(os.path.join(OUT, "validation.json"), "w"), indent=2)
for k, v in results.items():
    if isinstance(v, dict) and "components_8conn" in v:
        print(f"{k:18s} comp={v['components_8conn']} gap={v['min_gap_px']}px margin={v['margin_px']}px "
              f"dpi={v['dpi']} whiteish={v['whiteish_fraction']} red/purple_px={v['saturated_red_purple_px']}")
print("pool", results["pool"])
print("PASS" if not failures else "FAIL: " + "; ".join(failures))
sys.exit(0 if not failures else 1)
