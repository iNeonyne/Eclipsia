#!/usr/bin/env python3
"""P0-TEX-01 analysis: 100% crops, pan-shimmer metric, filter diff, ASTC offline test."""
import os, subprocess, json
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(ROOT, "captures"); ANA = os.path.join(ROOT, "analysis")
os.makedirs(ANA, exist_ok=True)
res = {}

# --- 100% crops: front-wall region of each station (native px, then 2x nearest for viewing)
img = Image.open(os.path.join(CAP, "day_p35_264_mipmap.png")).convert("RGB")
img_n = Image.open(os.path.join(CAP, "day_p35_264_nearest.png")).convert("RGB")
# station centres approx from layout; crop 520x420 around each block
centres = {"32": (760, 330), "64": (1230, 520), "128": (1690, 720)}
sheet = Image.new("RGB", (520*3, 420*2), (20, 20, 20))
for row, im in enumerate([img_n, img]):  # row0 nearest, row1 mipmap
    for col, (d, (cx, cy)) in enumerate(centres.items()):
        crop = im.crop((cx-260, cy-210, cx+260, cy+210))
        sheet.paste(crop, (col*520, row*420))
        if row == 1:
            crop.resize((1040, 840), Image.NEAREST).save(os.path.join(ANA, f"crop_{d}pxm_mipmap_2x.png"))
sheet.save(os.path.join(ANA, "contact_nearest_top_mipmap_bottom_32_64_128.png"))

# --- shimmer: pan 1 screen-px steps; excess change beyond pure translation.
# Compare frame i shifted back by cumulative pan px vs frame 0, per screen third.
def arr(p): return np.asarray(Image.open(p).convert("RGB")).astype(np.int16)
for filt in ["nearest", "mipmap"]:
    frames = [arr(os.path.join(CAP, f"pan_{filt}_{i}.png")) for i in range(8)]
    # pan moves target +x world; screen shift approx: dx_screen = pan_m * 90 * cos45 ~0.71px/step in x, plus y component.
    # Instead of assuming, measure raw consecutive-frame change in textured regions (excl. sky):
    # a perfectly stable sampling changes only at moving edges; shimmer changes interiors.
    thirds = [(0, 780), (780, 1560), (1560, 2340)]
    per_third = []
    for (x0, x1) in thirds:
        diffs, changed = [], []
        for i in range(1, 8):
            a = frames[i-1][:, x0:x1]; b = frames[i][:, x0:x1]
            d = np.abs(a - b).max(axis=2)
            mask = np.abs(a - np.array([140, 166, 191])).max(axis=2) > 25  # non-sky in frame i-1
            diffs.append(float(d[mask].mean()))
            changed.append(float((d[mask] > 12).mean() * 100))
        per_third.append({"mean_abs_diff": round(float(np.mean(diffs)), 3),
                          "pct_px_changed_gt12": round(float(np.mean(changed)), 2)})
    res[f"pan_shimmer_{filt}"] = {"thirds_32_64_128approx": per_third}

# --- nearest vs mipmap still diff (same pose)
a, b = arr(os.path.join(CAP, "day_p35_264_nearest.png")), arr(os.path.join(CAP, "day_p35_264_mipmap.png"))
d = np.abs(a - b).max(axis=2)
res["nearest_vs_mipmap_still_p35"] = {"mean_abs_diff": round(float(d.mean()), 3),
                                      "pct_px_changed_gt12": round(float((d > 12).mean() * 100), 2)}

# --- ASTC offline encode/decode error on the 128px/m (256px) stone + wood test cards
astc = os.path.expanduser("~/workspace/tools/bin/astcenc")
for name in ["stone", "wood"]:
    src = os.path.join(ROOT, "project", "textures", f"test_{name}_128pxm.png")
    orig = np.asarray(Image.open(src).convert("RGB")).astype(np.int16)
    for block in ["4x4", "6x6", "8x8"]:
        enc = os.path.join(ANA, f"{name}_{block}.astc"); dec = os.path.join(ANA, f"{name}_{block}_decoded.png")
        subprocess.run([astc, "-cl", src, enc, block, "-thorough"], capture_output=True)
        subprocess.run([astc, "-dl", enc, dec], capture_output=True)
        if os.path.exists(dec):
            got = np.asarray(Image.open(dec).convert("RGB")).astype(np.int16)
            err = np.abs(orig - got)
            res[f"astc_{name}_{block}"] = {
                "bytes": os.path.getsize(enc),
                "mean_abs_err": round(float(err.mean()), 2),
                "max_err": int(err.max()),
                "pct_px_err_gt12": round(float((err.max(axis=2) > 12).mean() * 100), 2),
                "unique_colours": len(Image.open(dec).convert("RGB").getcolors(1000000)),
                "orig_unique_colours": len(Image.open(src).convert("RGB").getcolors(1000000)),
            }
# memory table (RGBA8 + mips x1.333; ASTC bpp: 4x4=8, 6x6=3.56, 8x8=2)
res["memory_KB_with_mips"] = {}
for size in [128, 256, 512, 1024]:
    px = size * size
    res["memory_KB_with_mips"][str(size)] = {
        "lossless_rgba8": round(px * 4 * 1.333 / 1024),
        "astc4x4": round(px * 1.0 * 1.333 / 1024),
        "astc6x6": round(px * 0.444 * 1.333 / 1024),
        "astc8x8": round(px * 0.25 * 1.333 / 1024),
    }
# screen texel size at ortho 12, 1080 vertical
res["screen_px_per_texel_ortho12_1080p"] = {str(d): round(90 / d, 2) for d in (32, 64, 128)}
res["screen_px_per_texel_ortho10"] = {str(d): round(108 / d, 2) for d in (32, 64, 128)}
res["screen_px_per_texel_ortho14"] = {str(d): round(1080/14 / d, 2) for d in (32, 64, 128)}

print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ANA, "metrics.json"), "w"), indent=1)
