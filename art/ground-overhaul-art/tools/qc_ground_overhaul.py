#!/usr/bin/env python3
"""Maker-side QC for ground overhaul candidate pack.
Checks: size, hard alpha, diamond opaque count, per-tile + pack palette,
duplicates, palette law (pure white / bright red / purple outside corruption /
navy outside church), diamond tessellation holes/overlaps, opposite-edge
seam discontinuity vs interior gradient, mean luminance by material
(quiet-ground / road hierarchy evidence). Writes qc-results.json.
Independent QC still decides final; this is maker evidence only.
"""
import json, os, hashlib, math
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 512, 256
yy, xx = np.mgrid[0:H, 0:W]
_row = np.minimum(np.arange(H), 255 - np.arange(H))
MASK = np.abs(xx - 255.5) <= (1 + 2 * _row)[:, None]

def xy(s, t):
    return (256 + 256 * (s - t), 128 * (s + t))

def seam_metric(arr):
    """Mean |diff| between opposite-edge samples (s~0 vs s~1, t~0 vs t~1)
    vs interior neighbour gradient. Periodic fields => seam ~ interior."""
    rgb = arr[:, :, :3].astype(np.float32)
    def sample(s, t):
        x, y = xy(s, t)
        xi = int(np.clip(round(x), 0, W - 1)); yi = int(np.clip(round(y), 0, H - 1))
        return rgb[yi, xi]
    diffs = []
    for f in np.linspace(0.06, 0.94, 45):
        diffs.append(np.abs(sample(0.004, f) - sample(0.996, f)).mean())
        diffs.append(np.abs(sample(f, 0.004) - sample(f, 0.996)).mean())
    # interior gradient baseline (horizontal neighbours inside diamond)
    inside = MASK[:, :-1] & MASK[:, 1:]
    gvals = np.abs(rgb[:, 1:] - rgb[:, :-1]).mean(axis=2)[inside]
    return float(np.mean(diffs)), float(np.percentile(gvals, 95))

def main():
    manifest = json.load(open(os.path.join(ROOT, "manifest.json")))
    assets = manifest["assets"]
    fails, warns = [], []
    hashes = {}
    pack_palette = set()
    lum_by_material = {}
    seam_rows = []
    for a in assets:
        path = os.path.join(ROOT, a["path"])
        im = Image.open(path)
        if im.size != (W, H):
            fails.append(f"{a['name']}: size {im.size}")
            continue
        arr = np.asarray(im.convert("RGBA"))
        alpha = np.unique(arr[:, :, 3])
        if not set(alpha.tolist()) <= {0, 255}:
            fails.append(f"{a['name']}: semi-alpha {alpha}")
        opaque = arr[:, :, 3] > 0
        if a["role"] != "decal_transparent":
            if opaque.sum() != 65536:
                fails.append(f"{a['name']}: opaque {opaque.sum()} != 65536")
            if not (opaque == MASK).all():
                fails.append(f"{a['name']}: opaque mask != diamond")
        else:
            if opaque.sum() == 0:
                fails.append(f"{a['name']}: empty decal")
            if (opaque & ~MASK).any():
                warns.append(f"{a['name']}: decal pixels outside diamond "
                             f"({int((opaque & ~MASK).sum())})")
        px = arr[opaque][:, :3].astype(int)
        cols = np.unique(px.reshape(-1, 3), axis=0)
        pack_palette.update(map(tuple, cols.tolist()))
        if len(cols) > 200:
            fails.append(f"{a['name']}: {len(cols)} colours > 200")
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if h in hashes:
            fails.append(f"{a['name']}: duplicate of {hashes[h]}")
        hashes[h] = a["name"]
        # palette law
        r, g, b = px[:, 0], px[:, 1], px[:, 2]
        pure_white = int(((r == 255) & (g == 255) & (b == 255)).sum())
        bright_red = int(((r > 170) & (g < 95) & (b < 95) & (r - g > 90)).sum())
        purple = int(((r > 65) & (b > 85) & (g < np.minimum(r, b) - 22)).sum())
        navy = int(((b > 75) & (r < 62) & (g < b - 22) & (b - r > 38)).sum())  # blue-dominant; teal water excluded
        if pure_white:
            fails.append(f"{a['name']}: {pure_white} pure-white px (Elyra only)")
        if bright_red:
            fails.append(f"{a['name']}: {bright_red} bright-red px (danger/heraldic)")
        if purple and "corrupt" not in a["name"]:
            fails.append(f"{a['name']}: {purple} purple px outside corruption")
        if navy and "church" not in a["name"]:
            warns.append(f"{a['name']}: {navy} navy-metric px outside church tile")
        lum = float((0.2126 * r + 0.7152 * g + 0.0722 * b).mean())
        lum_by_material.setdefault(a["material"], []).append(round(lum, 1))
        if a["role"] in ("material_base", "road_straight"):
            seam, grad = seam_metric(arr)
            seam_rows.append(dict(name=a["name"], seam=round(seam, 2),
                                  interior_grad=round(grad, 2),
                                  ratio=round(seam / max(grad, 0.01), 2)))
    # tessellation: coverage of diamond mask on lattice
    cw, ch = 3072, 1536
    cover = np.zeros((ch, cw), np.int32)
    for i in range(5):
        for j in range(5):
            ox, oy = 1024 + (i - j) * 256, 256 + (i + j) * 128
            cover[oy:oy+H, ox:ox+W] += MASK
    centre = cover[640:896, 1280:1792]
    holes = int((centre == 0).sum()); overlaps = int((centre > 1).sum())
    if holes:
        fails.append(f"tessellation holes in centre region: {holes}")
    seam_rows.sort(key=lambda d: -d["ratio"])
    result = dict(
        status="maker QC only - independent QC decides final",
        assets=len(assets), fails=fails, warns=warns,
        pack_palette_colours=len(pack_palette),
        max_colours_per_tile=max(a.get("colours", 0) for a in assets),
        tessellation=dict(centre_region_px=int(centre.size), holes=holes,
                          overlap_px=overlaps,
                          note="overlap px are shared edge pixels of abutting diamonds"),
        seam_worst_10=seam_rows[:10],
        seam_median_ratio=float(np.median([d["ratio"] for d in seam_rows])) if seam_rows else None,
        mean_luminance_by_material={k: round(float(np.mean(v)), 1)
                                    for k, v in sorted(lum_by_material.items())},
    )
    with open(os.path.join(ROOT, "qc-results.json"), "w") as f:
        json.dump(result, f, indent=1)
    print(json.dumps({k: result[k] for k in
                      ("assets", "pack_palette_colours", "max_colours_per_tile",
                       "tessellation", "seam_median_ratio")}, indent=1))
    print("FAILS", len(fails)); [print(" ", x) for x in fails[:30]]
    print("WARNS", len(warns)); [print(" ", x) for x in warns[:30]]
    print("seam worst:", seam_rows[:5])
    print("luminance:", result["mean_luminance_by_material"])

if __name__ == "__main__":
    main()
