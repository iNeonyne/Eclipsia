#!/usr/bin/env python3
"""Cycle7 Elyra dash+portraits candidate validator. Pixel Pass: foot drift,
loop seam, halo, palette. Usage: validate...py [pack_root] (default: script dir).
Exit 0 = no FAIL (WARN allowed, listed). NOT a final-promotion check."""
import sys, json, pathlib
import numpy as np
from PIL import Image

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent
DIRS = [["S", "SE", "E", "NE"], ["N", "NW", "W", "SW"]]
fails, warns, report = [], [], {}

def check(ok, label, warn=False):
    (warns if warn else fails).append(label) if not ok else None
    print(("PASS " if ok else ("WARN " if warn else "FAIL ")) + label)
    return ok

def palette(im):
    a = im[:, :, 3] > 8
    r, g, b = [im[:, :, i].astype(int) for i in range(3)]
    n = max(int(a.sum()), 1)
    return {
        "opaque": n,
        "blue_strict": int((a & (b > 120) & (b > r + 40) & (b > g + 40)).sum()),
        "magenta_pure": int((a & (r > 200) & (g < 80) & (b > 200)).sum()),
        "mauve_class": int((a & (r > 100) & (b > 100) & ((np.minimum(r, b) - g) > 50)).sum()),  # saturated mauve; purple scarf/lining is canon, magenta_pure is the hard gate
        "purple_class": int((a & (b > r) & (r > g) & (b > 60)).sum()),
        "semi_alpha": int(((im[:, :, 3] > 0) & (im[:, :, 3] < 255)).sum()),
        "unique_rgb_opaque": int(len(np.unique((im[:,:,0].astype(np.int32)<<16)|(im[:,:,1].astype(np.int32)<<8)|im[:,:,2].astype(np.int32))[a]))) if False else int(len(np.unique(((im[:,:,0].astype(np.int32)<<16)|(im[:,:,1].astype(np.int32)<<8)|im[:,:,2])[a]))),
    }

for pi in range(2):
    name = f"CHAR_ElyraCHoodOff_Dash_Sheet_P{pi}_256.png"
    p = ROOT / "dash" / name
    if not check(p.exists(), f"{name} exists"):
        continue
    im = np.array(Image.open(p).convert("RGBA"))
    check(im.shape == (3072, 2048, 4), f"{name} 2048x3072 (got {im.shape[1]}x{im.shape[0]})")
    pal = palette(im); report[name] = {"palette": pal, "dirs": {}}
    check(pal["blue_strict"] == 0, f"{name} palette blue_strict=0 (got {pal['blue_strict']})")
    check(pal["magenta_pure"] == 0, f"{name} palette magenta_pure=0 (got {pal['magenta_pure']})")
    check(pal["mauve_class"] / pal["opaque"] < 0.006,
          f"{name} palette saturated-mauve<0.60% opaque (got {100*pal['mauve_class']/pal['opaque']:.3f}%, scarf highlight bound)")
    for row, d in enumerate(DIRS[pi]):
        cells = [im[row*768:(row+1)*768, c*512:(c+1)*512] for c in range(4)]
        feet, bbox_cx, foot_cx, halos, tops = [], [], [], [], []
        for cell in cells:
            a = cell[:, :, 3] > 8
            ys, xs = np.where(a)
            feet.append(int(ys.max()) + 1); tops.append(int(ys.min()))
            bbox_cx.append(round(float((xs.min() + xs.max()) / 2), 1))
            fy, fx = np.where(a[616:640]); foot_cx.append(round(float(fx.mean()), 1))
            r, g, b = [cell[:, :, i].astype(int) for i in range(3)]
            gold = a & (r > 150) & (g > 100) & (g < 220) & (b < 110) & (r > b + 70)
            top = gold[ys.min():ys.min()+70]
            ty, tx = np.where(top)
            halos.append({"gold_top70": int(top.sum()),
                          "gold_w": int(tx.max() - tx.min() + 1) if len(tx) else 0})
            check(xs.min() > 0 and xs.max() < 511 and ys.min() > 0,
                  f"{d} cell no edge touch (x {xs.min()}..{xs.max()})")
        xor = [int(((cells[i][:, :, 3] > 8) ^ (cells[(i+1) % 4][:, :, 3] > 8)).sum()) for i in range(4)]
        report[name]["dirs"][d] = {"foot_y": feet, "bbox_cx": bbox_cx, "foot_cx": foot_cx,
                                   "tops": tops, "halo": halos, "alpha_xor": xor,
                                   "loop_seam_f3_f0": xor[3]}
        check(feet == [640]*4, f"{d} foot row 640 all frames (got {feet})")
        check(all(abs(x - 256) <= 6 for x in bbox_cx),
              f"{d} bboxCx within 256+-6, no whole-body drift (got {bbox_cx})")
        drift = max(foot_cx) - min(foot_cx)
        check(drift <= 30, f"{d} footCx drift {drift:.1f}px <=30 (foot_cx {foot_cx})", warn=True)
        check(xor[3] < 16000, f"{d} loop seam f3->f0 xor {xor[3]} <16000 (internal {xor[:3]})")
        check(xor[3] <= max(xor[:3]), f"{d} loop seam not largest transition (seam {xor[3]} vs internal {xor[:3]})", warn=True)
        check(all(h["gold_top70"] >= 70 and h["gold_w"] >= 60 for h in halos),
              f"{d} halo gold present all frames (counts {[h['gold_top70'] for h in halos]}, widths {[h['gold_w'] for h in halos]})")
        check(len({cells[i].tobytes() for i in range(4)}) == 4, f"{d} 4 distinct frames")

for who in ["elyra", "nia", "maren"]:
    p = ROOT / "portraits" / f"portrait_{who}.png"
    if not check(p.exists(), f"portrait_{who} exists"):
        continue
    im = np.array(Image.open(p).convert("RGBA"))
    pal = palette(im); report[f"portrait_{who}"] = pal
    check(im.shape == (464, 464, 4), f"portrait_{who} 464x464 (got {im.shape[1]}x{im.shape[0]})")
    if im.shape == (464, 464, 4):
        blocks = im.reshape(232, 2, 232, 2, 4)
        uniform = bool((blocks == blocks[:, :1, :, :1, :]).all())
        check(uniform, f"portrait_{who} every 2x2 block uniform (lossless 232 slot downscale)")
    check(pal["semi_alpha"] == 0, f"portrait_{who} semi_alpha=0 (got {pal['semi_alpha']})")
    check(pal["magenta_pure"] == 0, f"portrait_{who} magenta_pure=0")
    check(pal["blue_strict"] / pal["opaque"] < 0.0005,
          f"portrait_{who} blue<0.05% (got {pal['blue_strict']}px)")
    if who == "elyra":
        r, g, b = [im[:, :, i].astype(int) for i in range(3)]
        gold = (im[:, :, 3] > 8) & (r > 150) & (g > 100) & (g < 220) & (b < 110) & (r > b + 70)
        gy, gx = np.where(gold[:140])
        check(int(gold[:140].sum()) >= 200 and len(gx) and gx.max() - gx.min() >= 80,
              f"portrait_elyra halo gold top140 count={int(gold[:140].sum())} width={int(gx.max()-gx.min()+1) if len(gx) else 0}")

print(f"\n{len(fails)} FAIL / {len(warns)} WARN")
for w in warns: print("WARN:", w)
for f in fails: print("FAIL:", f)
(ROOT / "validator_report.json").write_text(json.dumps(
    {"fails": fails, "warns": warns, "report": report}, indent=1))
sys.exit(1 if fails else 0)
