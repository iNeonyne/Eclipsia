#!/usr/bin/env python3
"""Cycle18 cast fix: hard-alpha / feet / edge / death repair of the
cycle16 enemy candidate (448 frames, 4 sets x attack7+hurt2+death5 x 8dir).
Evidence only; no game/art writes, no git, no integration.

Art changes (no validator waiver, validator itself untouched):
- attack/hurt/death0: alpha binarised at >=129 (semi glow/shadow fringe
  removed, arc/flash core kept), baked near-black contact shadow
  (RGB max<=20, y>=348) removed, alpha trimmed at feet line y=368 and
  2px cell border. Body position/scale unchanged.
- death1/2/3: un-faded by binarising at the frame's fade level
  (65/33/24) so the dissolve dither reads as disintegration instead of
  translucency; body sunk +4/+10/+22px; grounded ash mound (dome of
  granular texture sampled from that direction's death0 lower body,
  desaturated/darkened) grows 14/24/36px under it.
- death4: original frame was particles+shadow only (0% opaque).
  Rebuilt as remains: death2 body squashed to 50% height, widened 5%,
  darkened/desaturated, on a 50px ash mound, original purple particles
  (alpha>=65) kept above the mound. Engine fade-out is runtime's job;
  the sprite itself ends on a grounded heap.
Deterministic (seeded mound texture). PIL + NumPy only.
"""
import hashlib, json, os
import numpy as np
from PIL import Image, ImageDraw

ROOT = "/home/hatch/workspace/Eclipsia"
SRC = f"{ROOT}/studio/evidence/cast-gaps-cycle16/candidate/frames"
EV = f"{ROOT}/studio/evidence/cast-fix-cycle18"
W, H, FEET = 256, 384, 368
SETS = ["pool_acolyte", "standard_remnant", "battlefield_brute",
        "corrupted_remnant_boss"]
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
ANIMS = [("attack", 7), ("hurt", 2), ("death", 5)]


def load(s, anim, d, i):
    return np.asarray(Image.open(
        f"{SRC}/{s}/{anim}8/{s}_{anim}_{d}_{i}.png").convert("RGBA")).copy()


def clean(a, thr):
    rgb = a[:, :, :3].astype(int)
    al = a[:, :, 3]
    shadow = np.zeros(al.shape, bool)
    shadow[348:, :] = (rgb[348:].max(axis=2) <= 20) & (al[348:] > 0)
    keep = (al >= thr) & ~shadow
    out = np.zeros_like(a)
    out[keep] = a[keep]
    out[keep, 3] = 255
    out[FEET:] = 0
    out[:2] = 0
    out[:, :2] = 0
    out[:, 254:] = 0
    return out


def mound(src_fixed, height, seedkey, darken):
    al = src_fixed[:, :, 3] > 0
    ys, xs = np.where(al)
    x0, x1, y1 = xs.min(), xs.max() + 1, ys.max() + 1
    strip = src_fixed[max(0, y1 - 80):y1, x0:x1]
    pool = strip[strip[:, :, 3] > 0][:, :3].astype(float)
    lum = pool.mean(axis=1)
    pool = pool[(lum > 18) & (lum < 190)]
    if len(pool) == 0:
        pool = np.array([[60, 50, 55]], float)
    rng = np.random.default_rng(
        int(hashlib.sha256(seedkey.encode()).hexdigest()[:8], 16))
    mw = int((x1 - x0) * 0.94)
    cx = (x0 + x1) // 2
    dx = min(max(2, cx - mw // 2), 254 - mw)
    t = (np.arange(mw) - (mw - 1) / 2) / max(1, mw / 2)
    prof = np.sqrt(np.maximum(0.0, 1 - t * t))
    hh = np.clip((height * (0.25 + 0.75 * prof)
                  + rng.integers(-2, 3, mw)).astype(int), 2, height)
    rows = np.arange(height)[:, None]          # 0=top of mound box
    mask = rows >= (height - hh)[None, :]
    idx = rng.integers(0, len(pool), (height, mw))
    tex = pool[idx]
    grey = tex.mean(axis=2, keepdims=True)
    tex = tex * 0.55 + grey * 0.45
    depth = np.clip((rows - (height - hh)[None, :])
                    / np.maximum(1, hh)[None, :], 0, 1)
    tex = tex * (darken * (0.72 + 0.38 * depth))[:, :, None]
    canvas = np.zeros((H, W, 4), np.uint8)
    box = canvas[FEET - height:FEET, dx:dx + mw]
    box[mask, :3] = np.clip(tex[mask], 0, 255).astype(np.uint8)
    box[mask, 3] = 255
    canvas[FEET - height:FEET, dx:dx + mw] = box
    return canvas


def over(base, top):
    out = base.copy()
    m = top[:, :, 3] > 0
    out[m] = top[m]
    return out


def shift(a, dy):
    out = np.zeros_like(a)
    out[dy:] = a[:-dy]
    out[FEET:] = 0
    return out


_cache = {}


def death0(s, d):
    if (s, d) not in _cache:
        _cache[(s, d)] = clean(load(s, "death", d, 0), 129)
    return _cache[(s, d)]


def fix_frame(s, anim, d, i):
    if anim in ("attack", "hurt") or (anim == "death" and i == 0):
        return clean(load(s, anim, d, i), 129)
    if anim == "death" and i in (1, 2, 3):
        thr = {1: 65, 2: 33, 3: 24}[i]
        mh = {1: 14, 2: 24, 3: 36}[i]
        dy = {1: 4, 2: 10, 3: 22}[i]
        body = shift(clean(load(s, anim, d, i), thr), dy)
        return over(mound(death0(s, d), mh, f"{s}{d}{i}", 0.62), body)
    # death4 remains heap
    src = clean(load(s, "death", d, 2), 33)
    ys, xs = np.where(src[:, :, 3] > 0)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    crop = Image.fromarray(src[y0:y1, x0:x1])
    nw = min(252, int(crop.width * 1.05))
    nh = int(crop.height * 0.5)
    sq = np.asarray(crop.resize((nw, nh), Image.NEAREST)).astype(float)
    grey = sq[:, :, :3].mean(axis=2, keepdims=True)
    sq[:, :, :3] = (sq[:, :, :3] * 0.6 + grey * 0.4) * 0.62
    heap = np.zeros((H, W, 4), np.uint8)
    dx = (W - nw) // 2
    heap[FEET - nh:FEET, dx:dx + nw] = sq.astype(np.uint8)
    out = over(mound(death0(s, d), 50, f"{s}{d}4", 0.58), heap)
    orig = load(s, "death", d, 4)
    rgb = orig[:, :, :3].astype(int)
    pm = (orig[:, :, 3] >= 65) & (rgb[:, :, 2] > rgb[:, :, 0])
    pm[FEET - 50:] = False
    out[pm] = orig[pm]
    out[pm, 3] = 255
    out[FEET:] = 0
    out[:2] = 0
    out[:, :2] = 0
    out[:, 254:] = 0
    return out


def metrics(a):
    """Per-file checks mirroring sprite_validator enemy tier thresholds."""
    al = a[:, :, 3]
    ys, xs = np.where(al > 0)
    opaque = float((al > 128).mean() * 100)
    semi_n = int(((al > 0) & (al <= 254)).sum())
    semi = semi_n / max(1, int((al > 128).sum()) + semi_n) * 100
    bb = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
    sel = ys >= bb[3] - 32
    cx = float(xs[sel].mean() + 0.5)
    fails, warns = [], []
    if not 5 <= opaque <= 85:
        fails.append(f"opaque {opaque:.2f}%")
    if semi > 5:
        fails.append(f"semi {semi:.2f}%")
    elif semi > 3:
        warns.append(f"semi {semi:.2f}%")
    if bb[0] < 2 or bb[1] < 2 or bb[2] > W - 2 or bb[3] > H - 2:
        fails.append(f"edge bbox={bb}")
    elif min(bb[0], bb[1], W - bb[2]) < 4:
        warns.append(f"padding bbox={bb}")
    if abs(bb[3] - FEET) > 12:
        fails.append(f"feet bottom {bb[3]}")
    elif abs(bb[3] - FEET) > 4:
        warns.append(f"feet bottom {bb[3]}")
    if abs(cx - W / 2) > 40:
        fails.append(f"feet_cx {cx:.0f}")
    elif abs(cx - W / 2) > 16:
        warns.append(f"feet_cx {cx:.0f}")
    if any(al[y, x] > 0 for x, y in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1))):
        fails.append("corner")
    return {"opaque_pct": round(opaque, 2), "semi_pct": round(semi, 2),
            "bbox": bb, "feet_cx": round(cx, 1),
            "fails": fails, "warns": warns}


def main():
    summary = {}
    hashes = {}
    dup_cross_dir = []
    for s in SETS:
        summary[s] = {}
        for anim, n in ANIMS:
            ms = []
            for d in DIRS:
                outd = f"{EV}/candidate/frames/{s}/{anim}8"
                os.makedirs(outd, exist_ok=True)
                for i in range(n):
                    a = fix_frame(s, anim, d, i)
                    p = f"{outd}/{s}_{anim}_{d}_{i}.png"
                    Image.fromarray(a).save(p)
                    digest = hashlib.sha256(open(p, "rb").read()).hexdigest()
                    if digest in hashes and hashes[digest][0] != d:
                        dup_cross_dir.append([p, hashes[digest][1]])
                    hashes.setdefault(digest, (d, p))
                    m = metrics(a)
                    m.update(dir=d, frame=i)
                    ms.append(m)
            summary[s][anim] = {
                "files": len(ms),
                "opaque_pct": [min(m["opaque_pct"] for m in ms),
                               max(m["opaque_pct"] for m in ms)],
                "semi_pct_max": max(m["semi_pct"] for m in ms),
                "bbox_x0_min": min(m["bbox"][0] for m in ms),
                "bbox_y0_min": min(m["bbox"][1] for m in ms),
                "bbox_x1_max": max(m["bbox"][2] for m in ms),
                "bbox_bottom": [min(m["bbox"][3] for m in ms),
                                max(m["bbox"][3] for m in ms)],
                "feet_cx": [min(m["feet_cx"] for m in ms),
                            max(m["feet_cx"] for m in ms)],
                "file_fails": [m for m in ms if m["fails"]],
                "warn_count": sum(len(m["warns"]) for m in ms),
                "warn_files": sum(1 for m in ms if m["warns"]),
            }
            print(s, anim, summary[s][anim]["opaque_pct"],
                  "fails", len(summary[s][anim]["file_fails"]),
                  "warns", summary[s][anim]["warn_count"])
    summary["_duplicate_cross_direction"] = dup_cross_dir
    json.dump(summary, open(f"{EV}/metrics.json", "w"), indent=1)
    # contact sheet: attack strike, hurt, death 0-4 (s dir), 4 sets
    cols = [("attack", 3), ("hurt", 0)] + [("death", i) for i in range(5)]
    sheet = Image.new("RGBA", (len(cols) * 128, len(SETS) * 212),
                      (24, 24, 32, 255))
    dr = ImageDraw.Draw(sheet)
    y = 0
    for s in SETS:
        dr.text((6, y + 2), s + "  attack3 hurt0 death0-4 (s)",
                fill=(255, 220, 150, 255))
        y += 20
        for j, (anim, i) in enumerate(cols):
            im = Image.open(
                f"{EV}/candidate/frames/{s}/{anim}8/{s}_{anim}_s_{i}.png")
            sheet.alpha_composite(im.resize((128, 192)), (j * 128, y))
        y += 192
    sheet.convert("RGB").save(f"{EV}/candidate/contact_sheet.png")
    print("wrote", EV)


if __name__ == "__main__":
    main()
