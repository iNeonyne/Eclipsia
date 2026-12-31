#!/usr/bin/env python3
"""
rd_mimic.py — free, local mimic of the *observable* Retro Diffusion pipeline.

Retro Diffusion itself is a hosted, paid, trained diffusion service. This tool
does NOT copy its model, weights, code, or assets, and it does not generate a
character from a text prompt. It mimics what their output guarantees and what
their Pixel Fixer does to off-grid art, using only Pillow + NumPy:

  1. background removal (edge flood, white/light) + fringe decontamination
  2. pixel-grid estimation (gradient-period autocorrelation)
  3. grid-snap downscale: per-cell medoid of opaque pixels, never bilinear
  4. palette lock: weighted k-means in OKLab, saturation-weighted so small
     accents (red eyes, gold) survive; no dithering by default
  5. cleanup: binary alpha, stray-speck removal, tiny-hole fill,
     isolated-pixel majority fix (halo shards / saturated specks kept)
  6. optional 1px selout outline
  7. QA report: colour count, alpha values, white-fringe px, isolated px,
     estimated source grid, palette hexes

Usage:
  rd_mimic.py in.png out.png --height 240 --colors 32
  rd_mimic.py in.png out.png --height 128 --colors 32 --outline
  rd_mimic.py in.png out.png --width 256 --height 256 --colors 64 --pad
"""
import argparse, json, sys
from collections import deque
import numpy as np
from PIL import Image


# ---------- colour: sRGB <-> OKLab (Björn Ottosson matrices) ----------
def srgb_to_oklab(rgb):
    rgb = rgb.astype(np.float64) / 255.0
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    l = 0.4122214708 * lin[..., 0] + 0.5363325363 * lin[..., 1] + 0.0514459929 * lin[..., 2]
    m = 0.2119034982 * lin[..., 0] + 0.6806995451 * lin[..., 1] + 0.1073969566 * lin[..., 2]
    s = 0.0883024619 * lin[..., 0] + 0.2817188376 * lin[..., 1] + 0.6299787005 * lin[..., 2]
    l, m, s = np.cbrt(l), np.cbrt(m), np.cbrt(s)
    return np.stack([
        0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
        1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
        0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s,
    ], axis=-1)


def oklab_to_srgb(lab):
    l = lab[..., 0] + 0.3963377774 * lab[..., 1] + 0.2158037573 * lab[..., 2]
    m = lab[..., 0] - 0.1055613458 * lab[..., 1] - 0.0638541728 * lab[..., 2]
    s = lab[..., 0] - 0.0894841775 * lab[..., 1] - 1.2914855480 * lab[..., 2]
    l, m, s = l ** 3, m ** 3, s ** 3
    lin = np.stack([
        +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    ], axis=-1)
    srgb = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.clip(lin, 0, None) ** (1 / 2.4) - 0.055)
    return np.clip(np.round(srgb * 255), 0, 255).astype(np.uint8)


# ---------- background ----------
def remove_background(rgba, tol=18):
    """Flood-fill near-white from the border -> transparent. Interior whites
    (eye highlights, hair shine) are kept because they are not border-connected."""
    rgb = rgba[..., :3].astype(int)
    h, w = rgb.shape[:2]
    near_white = (rgb.min(axis=2) > 255 - tol * 2) & (rgb.max(axis=2) - rgb.min(axis=2) < tol)
    if rgba[..., 3].min() < 250:  # already has real alpha: trust it
        return rgba.copy(), 0
    bg = np.zeros((h, w), bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near_white[y, x] and not bg[y, x]:
                bg[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near_white[y, x] and not bg[y, x]:
                bg[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and near_white[ny, nx] and not bg[ny, nx]:
                bg[ny, nx] = True; q.append((ny, nx))
    out = rgba.copy()
    out[bg, 3] = 0
    return out, int(bg.sum())


def crop_to_content(rgba, pad=2):
    ys, xs = np.where(rgba[..., 3] > 0)
    if len(xs) == 0:
        raise SystemExit("no opaque pixels after background removal")
    y0, y1 = max(0, ys.min() - pad), min(rgba.shape[0], ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(rgba.shape[1], xs.max() + pad + 1)
    return rgba[y0:y1, x0:x1]


# ---------- grid estimation ----------
def estimate_grid(rgba):
    """Autocorrelation of gradient magnitude; pseudo-pixel AI art shows a
    weak period at its fake pixel size. Returns (period_px, strength)."""
    g = rgba[..., :3].astype(float).mean(axis=2)
    gx = np.abs(np.diff(g, axis=1)).mean(axis=0)
    gx = gx - gx.mean()
    best, best_s = None, -1
    for p in range(2, 17):
        s = float(np.dot(gx[:-p], gx[p:]) / (np.dot(gx, gx) + 1e-9))
        if s > best_s:
            best, best_s = p, s
    return best, round(best_s, 3)


# ---------- grid-snap downscale ----------
def grid_snap(rgba, out_w, out_h, alpha_thresh=0.35):
    """Each output pixel = medoid (most central real colour) of the opaque
    source pixels in its cell. Medoid, not average: averages invent muddy
    in-between colours; a medoid is a colour that was actually painted."""
    h, w = rgba.shape[:2]
    out = np.zeros((out_h, out_w, 4), np.uint8)
    for oy in range(out_h):
        y0, y1 = int(oy * h / out_h), max(int((oy + 1) * h / out_h), int(oy * h / out_h) + 1)
        for ox in range(out_w):
            x0, x1 = int(ox * w / out_w), max(int((ox + 1) * w / out_w), int(ox * w / out_w) + 1)
            cell = rgba[y0:y1, x0:x1].reshape(-1, 4)
            opaque = cell[cell[:, 3] > 128]
            if len(opaque) < alpha_thresh * len(cell) or len(opaque) == 0:
                continue
            px = opaque[:, :3].astype(float)
            med = np.median(px, axis=0)
            pick = opaque[np.argmin(((px - med) ** 2).sum(axis=1))]
            out[oy, ox, :3] = pick[:3]
            out[oy, ox, 3] = 255
    return out


# ---------- palette lock ----------
def palette_lock(rgba, colors, seed=7, iters=40):
    mask = rgba[..., 3] > 0
    px = rgba[mask][:, :3]
    if len(np.unique(px, axis=0)) <= colors:
        return rgba, np.unique(px, axis=0)
    lab = srgb_to_oklab(px.astype(float))
    # saturation weight: tiny saturated accents (eyes/gold) must earn a slot
    chroma = np.hypot(lab[:, 1], lab[:, 2])
    weight = 1.0 + 6.0 * chroma
    rng = np.random.default_rng(seed)
    # k-means++ init, weighted
    centers = [lab[rng.choice(len(lab), p=weight / weight.sum())]]
    d2 = ((lab - centers[0]) ** 2).sum(axis=1)
    for _ in range(colors - 1):
        p = weight * d2
        centers.append(lab[rng.choice(len(lab), p=p / p.sum())])
        d2 = np.minimum(d2, ((lab - centers[-1]) ** 2).sum(axis=1))
    centers = np.array(centers)
    labels = np.zeros(len(lab), int)
    for _ in range(iters):
        # assign in chunks (memory-safe)
        new = np.empty(len(lab), int)
        for i in range(0, len(lab), 8192):
            d = ((lab[i:i + 8192, None, :] - centers[None]) ** 2).sum(axis=2)
            new[i:i + 8192] = d.argmin(axis=1)
        if (new == labels).all():
            labels = new; break
        labels = new
        for k in range(colors):
            sel = labels == k
            if sel.any():
                centers[k] = np.average(lab[sel], axis=0, weights=weight[sel])
    palette = oklab_to_srgb(centers)
    out = rgba.copy()
    out[mask, :3] = palette[labels]
    used = np.unique(palette[labels], axis=0)
    return out, used


# ---------- cleanup ----------
def components(mask):
    h, w = mask.shape
    seen = np.zeros_like(mask)
    comps = []
    for sy in range(h):
        for sx in range(w):
            if mask[sy, sx] and not seen[sy, sx]:
                q, cells = deque([(sy, sx)]), []
                seen[sy, sx] = True
                while q:
                    y, x = q.popleft(); cells.append((y, x))
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            ny, nx = y + dy, x + dx
                            if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                                seen[ny, nx] = True; q.append((ny, nx))
                comps.append(cells)
    return comps


def cleanup(rgba):
    out = rgba.copy()
    stats = {}
    # stray specks: 1px always, 2px unless saturated (halo shards are gold)
    removed = 0
    for cells in components(out[..., 3] > 0):
        if len(cells) <= 2:
            cols = np.array([out[y, x, :3] for y, x in cells]).astype(int)
            sat = (cols.max(axis=1) - cols.min(axis=1)).max()
            if len(cells) == 1 or sat < 60:
                for y, x in cells:
                    out[y, x, 3] = 0; removed += 1
    stats["specks_removed"] = removed
    # tiny enclosed holes (not border-connected transparent, <=12px)
    holes = 0
    h, w = out.shape[:2]
    for cells in components(out[..., 3] == 0):
        touches = any(y in (0, h - 1) or x in (0, w - 1) for y, x in cells)
        if not touches and len(cells) <= 12:
            neigh = []
            for y, x in cells:
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and out[ny, nx, 3] > 0:
                        neigh.append(tuple(out[ny, nx, :3]))
            if neigh:
                fill = max(set(neigh), key=neigh.count)
                for y, x in cells:
                    out[y, x, :3] = fill; out[y, x, 3] = 255; holes += 1
    stats["hole_px_filled"] = holes
    # isolated pixel (differs from all 4 neighbours) -> neighbour majority
    fixed = 0
    for _ in range(2):
        src = out.copy()
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                if src[y, x, 3] == 0:
                    continue
                nb = [tuple(src[y + dy, x + dx, :3]) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))
                      if src[y + dy, x + dx, 3] > 0]
                if len(nb) >= 3 and tuple(src[y, x, :3]) not in nb:
                    maj = max(set(nb), key=nb.count)
                    if nb.count(maj) >= 3:
                        out[y, x, :3] = maj; fixed += 1
    stats["isolated_fixed"] = fixed
    out[..., 3] = np.where(out[..., 3] > 0, 255, 0)
    return out, stats


def add_outline(rgba, color=(43, 24, 51)):
    out = rgba.copy()
    mask = rgba[..., 3] > 0
    dil = mask.copy()
    dil[1:] |= mask[:-1]; dil[:-1] |= mask[1:]
    dil[:, 1:] |= mask[:, :-1]; dil[:, :-1] |= mask[:, 1:]
    ring = dil & ~mask
    out[ring, :3] = color; out[ring, 3] = 255
    return out, int(ring.sum())


def qa(rgba):
    mask = rgba[..., 3] > 0
    px = rgba[mask][:, :3]
    cols, counts = np.unique(px, axis=0, return_counts=True)
    order = np.argsort(-counts)
    fringe = int(((px.min(axis=1) > 245)).sum())
    iso = 0
    h, w = mask.shape
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if mask[y, x]:
                nb = [tuple(rgba[y + dy, x + dx, :3]) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))
                      if mask[y + dy, x + dx]]
                if nb and tuple(rgba[y, x, :3]) not in nb:
                    iso += 1
    return {
        "size": [int(w), int(h)],
        "opaque_px": int(mask.sum()),
        "colors": int(len(cols)),
        "alpha_values": sorted(int(a) for a in np.unique(rgba[..., 3])),
        "near_white_px": fringe,
        "isolated_px": iso,
        "isolated_pct": round(100 * iso / max(mask.sum(), 1), 2),
        "palette": ["#%02x%02x%02x" % tuple(c) for c in cols[order]],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input"); ap.add_argument("output")
    ap.add_argument("--height", type=int, default=240, help="native sprite height")
    ap.add_argument("--width", type=int, default=0, help="native width (0 = keep aspect)")
    ap.add_argument("--colors", type=int, default=32)
    ap.add_argument("--outline", action="store_true", help="add 1px dark-plum selout")
    ap.add_argument("--pad", action="store_true", help="pad to --width x --height canvas, feet at bottom")
    ap.add_argument("--report", default="", help="write QA JSON here")
    a = ap.parse_args()

    src = np.array(Image.open(a.input).convert("RGBA"))
    grid, strength = estimate_grid(src)
    nobg, bg_px = remove_background(src)
    cropped = crop_to_content(nobg)
    ch, cw = cropped.shape[:2]
    out_h = a.height
    out_w = a.width if (a.width and not a.pad) else max(1, round(cw * out_h / ch))
    snapped = grid_snap(cropped, out_w, out_h)
    locked, _ = palette_lock(snapped, a.colors)
    cleaned, stats = cleanup(locked)
    outline_px = 0
    if a.outline:
        cleaned, outline_px = add_outline(cleaned)
    if a.pad and a.width:
        canvas = np.zeros((a.height, a.width, 4), np.uint8)
        x0 = (a.width - cleaned.shape[1]) // 2
        y0 = a.height - cleaned.shape[0]
        canvas[y0:y0 + cleaned.shape[0], x0:x0 + cleaned.shape[1]] = cleaned
        cleaned = canvas
    Image.fromarray(cleaned).save(a.output)
    report = {
        "input": a.input, "output": a.output,
        "source_size": [int(src.shape[1]), int(src.shape[0])],
        "source_colors": int(len(np.unique(src[src[..., 3] > 0][:, :3], axis=0))),
        "estimated_source_grid_px": grid, "grid_strength": strength,
        "background_px_removed": bg_px,
        "requested_colors": a.colors, "outline_px": outline_px,
        **stats, **qa(cleaned),
    }
    print(json.dumps(report, indent=2))
    if a.report:
        with open(a.report, "w") as f:
            json.dump(report, f, indent=2)


if __name__ == "__main__":
    main()
