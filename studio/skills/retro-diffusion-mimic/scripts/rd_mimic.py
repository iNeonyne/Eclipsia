#!/usr/bin/env python3
"""
rd_mimic.py v2 — free, local mimic of the *observable* Retro Diffusion pipeline.

Retro Diffusion itself is a hosted, paid, trained diffusion service. This tool
does NOT copy its model, weights, code, or assets, and it does not generate a
character from a text prompt. It mimics what their output guarantees and what
their Pixel Fixer does to off-grid art, using only Pillow + NumPy:

  1. background removal (border flood, auto/white/#hex) + fringe decontamination
  2. pixel-grid estimation (gradient-period autocorrelation)
  3. grid-snap downscale: per-cell medoid/mode of opaque pixels, never bilinear
  4. palette lock: deterministic farthest-point k-means in OKLab over unique
     colours, sqrt-count + saturation weighting so big saturated areas (cape)
     cannot hog slots and tiny accents (red eyes, gold) still earn one;
     optional fixed palette in/out, optional Bayer ordered dither
  5. cleanup levels: specks/holes (1), + isolated-pixel majority (2)
  6. optional 1px selout outline *inside* the colour budget
  7. batch mode: directory of frames -> one shared palette (no flicker)
  8. sheet mode: atlas JSON + GIF from a CxR sheet
  9. QA report: colours, alpha, fringe, isolated %, reconstruction error,
     palette usage, warnings

Usage:
  rd_mimic.py in.png out.png --height 240 --colors 32
  rd_mimic.py in.png out.png --preset elyra --outline --preview prev.png
  rd_mimic.py in.png out.png --palette palette.txt        # fixed palette
  rd_mimic.py in.png out.png --palette-out palette.gpl    # export palette
  rd_mimic.py frames/ out_frames/ --height 240 --colors 32  # batch, shared
  rd_mimic.py sheet.png sheet_out.png --sheet 4x2 --no-crop --height 512
"""
import argparse, json, os, sys
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageOps


def load_image(path):
    return np.array(ImageOps.exif_transpose(Image.open(path)).convert("RGBA"))

VERSION = "2.0"
PRESETS = {  # height, colors, cleanup
    "elyra":   (240, 32, 1),   # measured sweet spot for Elyra-class detail
    "hero":    (320, 48, 1),
    "sprite":  (128, 24, 1),
    "icon":    (64, 16, 2),
    "tile":    (32, 16, 2),
}


# ---------- colour helpers ----------
def srgb_to_oklab(rgb):
    rgb = np.asarray(rgb, dtype=np.float64) / 255.0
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
    lab = np.asarray(lab, dtype=np.float64)
    l = lab[..., 0] + 0.3963377774 * lab[..., 1] + 0.2158037573 * lab[..., 2]
    m = lab[..., 0] - 0.1055613458 * lab[..., 1] - 0.0638541728 * lab[..., 2]
    s = lab[..., 0] - 0.0894841775 * lab[..., 1] - 1.2914855480 * lab[..., 2]
    l, m, s = l ** 3, m ** 3, s ** 3
    lin = np.stack([
        +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    ], axis=-1)
    srgb = np.where(lin <= 0.0031308, lin * 12.92,
                    1.055 * np.clip(lin, 0, None) ** (1 / 2.4) - 0.055)
    return np.clip(np.round(srgb * 255), 0, 255).astype(np.uint8)


def parse_hex(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"bad hex colour: {s!r}")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(c):
    return "#%02x%02x%02x" % tuple(int(v) for v in c)


def pack(rgb):
    rgb = np.asarray(rgb, dtype=np.int32)
    return (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]


def unpack(p):
    p = np.asarray(p, dtype=np.int32)
    return np.stack([(p >> 16) & 255, (p >> 8) & 255, p & 255], axis=-1).astype(np.uint8)


def unique_colors(rgb):
    """rgb: (N,3) -> (unique (M,3) uint8, counts), fast packed-int path."""
    p, counts = np.unique(pack(rgb), return_counts=True)
    return unpack(p), counts


# ---------- palette files ----------
def load_palette(spec):
    """Fixed palette from a file (.txt hex lines, .gpl, .json list or QA
    report with 'palette') or a comma-separated hex list."""
    cols = []
    if os.path.isfile(spec) and spec.endswith(".png"):
        px = np.array(Image.open(spec).convert("RGB")).reshape(-1, 3)
        cols = [tuple(c) for c in unique_colors(px)[0]]
    elif os.path.isfile(spec):
        text = open(spec).read()
        if spec.endswith(".json"):
            data = json.loads(text)
            items = data["palette"] if isinstance(data, dict) else data
            cols = [parse_hex(x) if isinstance(x, str) else tuple(x) for x in items]
        elif spec.endswith(".gpl"):
            for line in text.splitlines():
                parts = line.split()
                if len(parts) >= 3 and all(p.isdigit() for p in parts[:3]):
                    cols.append(tuple(int(p) for p in parts[:3]))
        else:
            for tok in text.replace(",", " ").split():
                try:
                    cols.append(parse_hex(tok))
                except ValueError:
                    pass
    else:
        cols = [parse_hex(t) for t in spec.split(",") if t.strip()]
    if len(cols) < 2:
        raise SystemExit(f"palette {spec!r}: found {len(cols)} colours, need >= 2")
    # dedupe, keep order
    seen, out = set(), []
    for c in cols:
        if c not in seen:
            seen.add(c); out.append(c)
    return np.array(out, dtype=np.uint8)


def save_palette(path, palette):
    if path.endswith(".gpl"):
        lines = ["GIMP Palette", "Name: rd-mimic", "Columns: 8", "#"]
        lines += [f"{r:3d} {g:3d} {b:3d}\t{to_hex((r, g, b))}" for r, g, b in palette]
        open(path, "w").write("\n".join(lines) + "\n")
    elif path.endswith(".json"):
        json.dump([to_hex(c) for c in palette], open(path, "w"), indent=2)
    elif path.endswith(".png"):
        n = len(palette); cell = 24
        img = np.zeros((cell, cell * n, 3), np.uint8)
        for i, c in enumerate(palette):
            img[:, i * cell:(i + 1) * cell] = c
        Image.fromarray(img).save(path)
    else:
        open(path, "w").write("\n".join(to_hex(c) for c in palette) + "\n")


# ---------- background ----------
def remove_background(rgba, bg="auto", tol=42):
    """Border-connected flood of bg-coloured pixels -> transparent.
    Interior pixels of the same colour (eye highlights) survive.
    bg: auto (border median) | white | none | #hex. Real alpha is trusted
    unless bg is an explicit #hex/white."""
    if bg not in ("auto", "white", "none") and not bg.startswith("#"):
        raise SystemExit(f"--bg must be auto|white|none|#hex, got {bg!r}")
    if bg.startswith("#"):
        try:
            parse_hex(bg)
        except ValueError:
            raise SystemExit(f"--bg bad hex colour: {bg!r}")
    if bg == "none":
        return rgba.copy(), 0, None
    if rgba[..., 3].min() < 250 and bg == "auto":
        return rgba.copy(), 0, None
    rgb = rgba[..., :3].astype(int)
    h, w = rgb.shape[:2]
    if bg == "white":
        bg_col = np.array([255, 255, 255])
    elif bg.startswith("#"):
        bg_col = np.array(parse_hex(bg))
    else:  # auto
        border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
        bg_col = np.median(border, axis=0).astype(int)
    dist = np.sqrt(((rgb - bg_col) ** 2).sum(axis=2))
    near = dist <= tol
    if bg_col.min() > 240:  # white-ish: also catch grey AA fringe of the bg
        near |= (rgb.min(axis=2) > 255 - 36) & (rgb.max(axis=2) - rgb.min(axis=2) < 18)
    # C-speed flood via Pillow: fill border-connected near-bg with 128
    # .copy(): fromarray buffers are read-only, floodfill would silently no-op
    mask_img = Image.fromarray((near * 255).astype(np.uint8)).copy()
    border_xy = ([(x, 0) for x in range(w)] + [(x, h - 1) for x in range(w)]
                 + [(0, y) for y in range(h)] + [(w - 1, y) for y in range(h)])
    for xy in border_xy:
        if mask_img.getpixel(xy) == 255:
            ImageDraw.floodfill(mask_img, xy, 128, thresh=0)
    bg_mask = np.array(mask_img) == 128
    out = rgba.copy()
    out[bg_mask, 3] = 0
    return out, int(bg_mask.sum()), tuple(int(v) for v in bg_col)


def crop_to_content(rgba, pad=2):
    ys, xs = np.where(rgba[..., 3] > 0)
    if len(xs) == 0:
        raise SystemExit("no opaque pixels after background removal")
    y0, y1 = max(0, ys.min() - pad), min(rgba.shape[0], ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(rgba.shape[1], xs.max() + pad + 1)
    return rgba[y0:y1, x0:x1]


def estimate_grid(rgba):
    g = rgba[..., :3].astype(float).mean(axis=2)
    gx = np.abs(np.diff(g, axis=1)).mean(axis=0)
    gx = gx - gx.mean()
    denom = float(np.dot(gx, gx)) + 1e-9
    best, best_s = None, -1.0
    for p in range(2, 17):
        s = float(np.dot(gx[:-p], gx[p:]) / denom)
        if s > best_s:
            best, best_s = p, s
    return best, round(best_s, 3)


# ---------- grid-snap downscale ----------
def grid_snap(rgba, out_w, out_h, alpha_thresh=0.35, mode="medoid"):
    """Each output pixel = a real painted colour from its source cell.
    medoid: unique colour nearest the count-weighted median (default).
    mode:   most common exact colour. median: weighted median (may invent).
    Never bilinear/Lanczos: averaging invents muddy colours + AA fringe."""
    h, w = rgba.shape[:2]
    out = np.zeros((out_h, out_w, 4), np.uint8)
    y_bounds = [(int(oy * h / out_h), max(int((oy + 1) * h / out_h), int(oy * h / out_h) + 1))
                for oy in range(out_h)]
    x_bounds = [(int(ox * w / out_w), max(int((ox + 1) * w / out_w), int(ox * w / out_w) + 1))
                for ox in range(out_w)]
    for oy, (y0, y1) in enumerate(y_bounds):
        strip = rgba[y0:y1]
        for ox, (x0, x1) in enumerate(x_bounds):
            cell = strip[:, x0:x1].reshape(-1, 4)
            opaque = cell[cell[:, 3] > 128]
            if len(opaque) == 0 or len(opaque) < alpha_thresh * len(cell):
                continue
            cols, counts = unique_colors(opaque[:, :3])
            if mode == "mode":
                pick = cols[np.argmax(counts)]
            else:
                # count-weighted median per channel over unique colours
                order = np.argsort(cols, axis=0)
                med = np.empty(3)
                for ch in range(3):
                    c_sorted = counts[order[:, ch]]
                    cum = np.cumsum(c_sorted)
                    med[ch] = cols[order[np.searchsorted(cum, cum[-1] / 2), ch], ch]
                if mode == "median":
                    pick = np.clip(np.round(med), 0, 255).astype(np.uint8)
                else:  # medoid
                    pick = cols[np.argmin(((cols.astype(float) - med) ** 2).sum(axis=1))]
            out[oy, ox, :3] = pick
            out[oy, ox, 3] = 255
    return out


def decontaminate_fringe(rgba, bg_col):
    """Boundary pixels that are desaturated blends toward the background
    (AA fringe) take the nearest interior neighbour colour instead.
    Saturated/light-but-coloured edges (skin, lavender hair) are kept."""
    if bg_col is None:
        return rgba, 0
    out = rgba.copy()
    bg = np.array(bg_col, dtype=float)
    fixed = 0
    for _ in range(2):
        mask = out[..., 3] > 0
        eroded = mask.copy()
        eroded[1:] &= mask[:-1]; eroded[:-1] &= mask[1:]
        eroded[:, 1:] &= mask[:, :-1]; eroded[:, :-1] &= mask[:, 1:]
        boundary = mask & ~eroded
        rgb = out[..., :3].astype(int)
        desat = (rgb.max(axis=2) - rgb.min(axis=2)) < 28
        dist_bg = np.sqrt(((rgb.astype(float) - bg) ** 2).sum(axis=2))
        fringe = boundary & desat & (dist_bg < 110)
        ys, xs = np.where(fringe)
        changed = 0
        h, w = mask.shape
        for y, x in zip(ys, xs):
            neigh = [tuple(out[y + dy, x + dx, :3])
                     for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))
                     if 0 <= y + dy < h and 0 <= x + dx < w
                     and eroded[y + dy, x + dx]]
            if neigh:
                out[y, x, :3] = max(set(neigh), key=neigh.count)
                changed += 1
        fixed += changed
        if not changed:
            break
    return out, fixed


# ---------- palette lock ----------
def build_palette(px_rgb, colors):
    """Deterministic weighted k-means in OKLab over unique colours.
    Weight = sqrt(count) * (1 + 3*chroma): sqrt stops a huge saturated
    cape hogging slots with near-duplicate reds (v1 flaw), chroma term
    still lets tiny accents (eyes/gold) earn a slot. Farthest-point init,
    no RNG -> identical output every run."""
    cols, counts = unique_colors(px_rgb)
    if len(cols) <= colors:
        return cols
    lab = srgb_to_oklab(cols.astype(float))
    chroma = np.hypot(lab[:, 1], lab[:, 2])
    weight = np.sqrt(counts.astype(float)) * (1.0 + 3.0 * chroma)
    # farthest-point init, distance scaled by sqrt(weight)
    centers = [lab[np.argmax(weight)]]
    d2 = ((lab - centers[0]) ** 2).sum(axis=1)
    for _ in range(colors - 1):
        score = d2 * np.sqrt(weight)
        nxt = int(np.argmax(score))
        centers.append(lab[nxt])
        d2 = np.minimum(d2, ((lab - lab[nxt]) ** 2).sum(axis=1))
    centers = np.array(centers)
    labels = np.full(len(lab), -1)
    for _ in range(60):
        new = np.empty(len(lab), int)
        for i in range(0, len(lab), 8192):
            d = ((lab[i:i + 8192, None, :] - centers[None]) ** 2).sum(axis=2)
            new[i:i + 8192] = d.argmin(axis=1)
        if (new == labels).all():
            break
        labels = new
        for k in range(colors):
            sel = labels == k
            if sel.any():
                centers[k] = np.average(lab[sel], axis=0, weights=weight[sel])
            else:  # reseed empty cluster at worst-served colour
                d = ((lab - centers[labels]) ** 2).sum(axis=1)
                centers[k] = lab[int(np.argmax(d * weight))]
    palette = oklab_to_srgb(centers)
    # merge near-duplicate centres (rounding / split clusters): a slot
    # serving a colour <0.02 dE from another is wasted; return fewer
    # colours rather than fake ones
    lab_p = srgb_to_oklab(palette.astype(float))
    keep = []
    for i in range(len(palette)):
        if all(np.sqrt(((lab_p[i] - lab_p[j]) ** 2).sum()) >= 0.02 for j in keep):
            keep.append(i)
    uniq, _ = unique_colors(palette[keep])
    return uniq


BAYER4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6],
                   [3, 11, 1, 9], [15, 7, 13, 5]], dtype=float) / 16.0 - 0.5


def apply_palette(rgba, palette, dither=0.0):
    """Map opaque pixels to nearest palette colour in OKLab.
    dither>0: Bayer4 ordered dither on lightness (amount ~0.03-0.06),
    for smooth cape/sky gradients. Off by default: flat is cleaner."""
    out = rgba.copy()
    mask = rgba[..., 3] > 0
    if not mask.any():
        return out
    lab = srgb_to_oklab(rgba[mask][:, :3].astype(float))
    if dither > 0:
        ys, xs = np.where(mask)
        lab = lab.copy()
        lab[:, 0] += BAYER4[ys % 4, xs % 4] * dither
    pal_lab = srgb_to_oklab(palette.astype(float))
    labels = np.empty(len(lab), int)
    for i in range(0, len(lab), 8192):
        d = ((lab[i:i + 8192, None, :] - pal_lab[None]) ** 2).sum(axis=2)
        labels[i:i + 8192] = d.argmin(axis=1)
    out[mask, :3] = palette[labels]
    return out


def reconstruction_error(before, after):
    mask = before[..., 3] > 0
    if not mask.any():
        return {}
    a = srgb_to_oklab(before[mask][:, :3].astype(float))
    b = srgb_to_oklab(after[mask][:, :3].astype(float))
    d = np.sqrt(((a - b) ** 2).sum(axis=1))
    return {"recon_deltaE_mean": round(float(d.mean()), 4),
            "recon_deltaE_p95": round(float(np.percentile(d, 95)), 4),
            "recon_deltaE_max": round(float(d.max()), 4)}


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


def cleanup(rgba, level=1, hole_max=12):
    """level 0: binary alpha only. 1: + specks/holes (default, preserves
    1px filigree). 2: + isolated-pixel majority (v1 behaviour, cleaner
    but erases genuine detail — icons/tiles)."""
    out = rgba.copy()
    stats = {"specks_removed": 0, "hole_px_filled": 0, "isolated_fixed": 0}
    if level >= 1:
        removed = 0
        for cells in components(out[..., 3] > 0):
            if len(cells) <= 2:
                cols = np.array([out[y, x, :3] for y, x in cells]).astype(int)
                sat = (cols.max(axis=1) - cols.min(axis=1)).max()
                if sat < 60:  # keep saturated specks/shards (halo, gold)
                    for y, x in cells:
                        out[y, x, 3] = 0; removed += 1
        stats["specks_removed"] = removed
        holes = 0
        h, w = out.shape[:2]
        for cells in components(out[..., 3] == 0):
            touches = any(y in (0, h - 1) or x in (0, w - 1) for y, x in cells)
            if not touches and len(cells) <= hole_max:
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
    if level >= 2:
        fixed = 0
        h, w = out.shape[:2]
        for _ in range(2):
            src = out.copy()
            for y in range(1, h - 1):
                for x in range(1, w - 1):
                    if src[y, x, 3] == 0:
                        continue
                    nb = [tuple(src[y + dy, x + dx, :3])
                          for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))
                          if src[y + dy, x + dx, 3] > 0]
                    if len(nb) >= 3 and tuple(src[y, x, :3]) not in nb:
                        maj = max(set(nb), key=nb.count)
                        if nb.count(maj) >= 3:
                            out[y, x, :3] = maj; fixed += 1
        stats["isolated_fixed"] = fixed
    out[..., 3] = np.where(out[..., 3] > 0, 255, 0)
    out[out[..., 3] == 0, :3] = 0  # no RGB bleed under transparency
    return out, stats


def add_outline(rgba, color):
    out = rgba.copy()
    mask = rgba[..., 3] > 0
    dil = mask.copy()
    dil[1:] |= mask[:-1]; dil[:-1] |= mask[1:]
    dil[:, 1:] |= mask[:, :-1]; dil[:, :-1] |= mask[:, 1:]
    ring = dil & ~mask
    out[ring, :3] = color; out[ring, 3] = 255
    return out, int(ring.sum())


# ---------- QA ----------
def qa(rgba, requested_colors=None):
    mask = rgba[..., 3] > 0
    px = rgba[mask][:, :3]
    cols, counts = unique_colors(px)
    order = np.argsort(-counts)
    cols, counts = cols[order], counts[order]
    fringe = int((px.min(axis=1) > 245).sum())
    # desaturated boundary px: grey/purple AA fringe the near-white
    # metric misses (saturated/light-coloured edges excluded)
    eroded = mask.copy()
    eroded[1:] &= mask[:-1]; eroded[:-1] &= mask[1:]
    eroded[:, 1:] &= mask[:, :-1]; eroded[:, :-1] &= mask[:, 1:]
    rgb_i = rgba[..., :3].astype(int)
    desat_boundary = int((mask & ~eroded
                          & ((rgb_i.max(axis=2) - rgb_i.min(axis=2)) < 20)
                          & (rgb_i.min(axis=2) > 150)).sum())
    # isolated px, vectorised via packed colours
    packed = np.where(mask, pack(rgba[..., :3]), -1)
    centre = packed[1:-1, 1:-1]
    same = ((centre == packed[:-2, 1:-1]) | (centre == packed[2:, 1:-1])
            | (centre == packed[1:-1, :-2]) | (centre == packed[1:-1, 2:]))
    iso = int((mask[1:-1, 1:-1] & ~same).sum())
    # palette usage: slots serving <0.1% of pixels are near-wasted
    usage_pct = 100 * counts / max(mask.sum(), 1)
    warnings = []
    if requested_colors and len(cols) > requested_colors:
        warnings.append(f"colors {len(cols)} > requested {requested_colors}")
    if fringe:
        warnings.append(f"{fringe} near-white fringe px (check on dark bg)")
    iso_pct = round(100 * iso / max(mask.sum(), 1), 2)
    if iso_pct > 18:
        warnings.append(f"isolated px {iso_pct}% high: detail too fine for size, "
                        "enlarge sprite or cut detail, don't clean harder")
    wasted = int((usage_pct < 0.1).sum())
    if wasted:
        warnings.append(f"{wasted} palette slot(s) used by <0.1% of px")
    if sorted(np.unique(rgba[..., 3]).tolist()) not in ([0, 255], [255]):
        warnings.append("alpha not binary")
    return {
        "size": [int(rgba.shape[1]), int(rgba.shape[0])],
        "opaque_px": int(mask.sum()),
        "colors": int(len(cols)),
        "alpha_values": sorted(int(a) for a in np.unique(rgba[..., 3])),
        "near_white_px": fringe,
        "desat_boundary_px": desat_boundary,
        "isolated_px": iso,
        "isolated_pct": iso_pct,
        "palette": [to_hex(c) for c in cols],
        "palette_usage_pct": [round(float(u), 2) for u in usage_pct],
        "warnings": warnings,
    }


def make_preview(rgba, path, scale=0):
    """Native sprite xN nearest on dark / checker / magenta panels —
    fringe and alpha holes show on at least one of them."""
    h, w = rgba.shape[:2]
    if scale <= 0:
        scale = max(1, round(720 / max(h, 1)))
    big = np.repeat(np.repeat(rgba, scale, axis=0), scale, axis=1)
    bh, bw = big.shape[:2]
    panels = []
    for kind in ("dark", "checker", "magenta"):
        if kind == "dark":
            bg = np.full((bh, bw, 3), (24, 20, 34), np.uint8)
        elif kind == "magenta":
            bg = np.full((bh, bw, 3), (255, 0, 255), np.uint8)
        else:
            yy, xx = np.mgrid[0:bh, 0:bw]
            chk = ((xx // (8 * scale)) + (yy // (8 * scale))) % 2 == 0
            bg = np.where(chk[..., None], 200, 120).astype(np.uint8).repeat(3, axis=2)
        a = (big[..., 3:4] > 0)
        panels.append(np.where(a, big[..., :3], bg))
    Image.fromarray(np.concatenate(panels, axis=1)).save(path)
    return scale


# ---------- pipeline ----------
def content_box(rgba, pad=2):
    ys, xs = np.where(rgba[..., 3] > 0)
    if len(xs) == 0:
        raise SystemExit("no opaque pixels after background removal")
    return (max(0, ys.min() - pad), min(rgba.shape[0], ys.max() + pad + 1),
            max(0, xs.min() - pad), min(rgba.shape[1], xs.max() + pad + 1))


def prepare(src, args, box=None, nobg=None, bg_info=None):
    """bg removal -> crop -> grid-snap -> fringe decontamination.
    box/nobg/bg_info let batch mode share one union crop box across
    frames, so every frame lands on the same canvas (no jitter)."""
    grid, strength = estimate_grid(src)
    if nobg is None:
        nobg, bg_px, bg_col = remove_background(src, args.bg, args.bg_tol)
    else:
        bg_px, bg_col = bg_info
    if args.no_crop:
        work = nobg
    elif box is not None:
        work = nobg[box[0]:box[1], box[2]:box[3]]
    else:
        work = crop_to_content(nobg)
    ch, cw = work.shape[:2]
    out_h = args.height
    if args.width and not args.pad:
        out_w = args.width
    else:
        out_w = max(1, round(cw * out_h / ch))
    snapped = grid_snap(work, out_w, out_h, args.alpha_thresh, args.snap)
    snapped, fringe_fixed = decontaminate_fringe(snapped, bg_col)
    info = {"source_size": [int(src.shape[1]), int(src.shape[0])],
            "source_colors": int(len(unique_colors(src[src[..., 3] > 0][:, :3])[0]))
            if (src[..., 3] > 0).any() else 0,
            "estimated_source_grid_px": grid, "grid_strength": strength,
            "background_px_removed": bg_px,
            "background_color": to_hex(bg_col) if bg_col else None,
            "fringe_px_decontaminated": fringe_fixed}
    return snapped, info


def finish(snapped, palette, args, outline_color):
    locked = apply_palette(snapped, palette, args.dither)
    recon = reconstruction_error(snapped, locked)
    cleaned, stats = cleanup(locked, args.cleanup, args.hole_max)
    outline_px = 0
    if args.outline:
        cleaned, outline_px = add_outline(cleaned, outline_color)
        cleaned[cleaned[..., 3] == 0, :3] = 0
    if args.pad and args.width:
        if cleaned.shape[1] > args.width or cleaned.shape[0] > args.height:
            raise SystemExit(f"pad canvas {args.width}x{args.height} smaller than "
                             f"sprite {cleaned.shape[1]}x{cleaned.shape[0]}")
        canvas = np.zeros((args.height, args.width, 4), np.uint8)
        x0 = (args.width - cleaned.shape[1]) // 2
        y0 = args.height - cleaned.shape[0]  # feet at bottom
        canvas[y0:y0 + cleaned.shape[0], x0:x0 + cleaned.shape[1]] = cleaned
        cleaned = canvas
    return cleaned, {**stats, "outline_px": outline_px, **recon}


def resolve_palette(snapped_list, args):
    """Fixed palette, or build one (shared across batch). Outline colour
    is reserved inside the budget: build colors-1, then append it.
    With a fixed palette the outline reuses its darkest colour."""
    outline_color = parse_hex(args.outline_color)
    if args.palette:
        palette = load_palette(args.palette)
        if args.outline:
            lab = srgb_to_oklab(palette.astype(float))
            outline_color = tuple(palette[int(np.argmin(lab[:, 0]))])
        return palette, outline_color
    budget = args.colors - (1 if args.outline else 0)
    pooled = np.concatenate([s[s[..., 3] > 0][:, :3] for s in snapped_list])
    palette = build_palette(pooled, budget)
    if args.outline and tuple(outline_color) not in [tuple(c) for c in palette]:
        palette = np.vstack([palette, np.array([outline_color], np.uint8)])
    return palette, outline_color


def sheet_outputs(rgba, out_path, sheet):
    cols, rows = (int(v) for v in sheet.lower().split("x"))
    h, w = rgba.shape[:2]
    if w % cols or h % rows:
        raise SystemExit(f"sheet {sheet} does not divide output {w}x{h}")
    fw, fh = w // cols, h // rows
    frames, atlas = [], {"frame_w": fw, "frame_h": fh, "cols": cols, "rows": rows,
                         "frames": []}
    for r in range(rows):
        for c in range(cols):
            frames.append(Image.fromarray(rgba[r * fh:(r + 1) * fh, c * fw:(c + 1) * fw]))
            atlas["frames"].append({"index": r * cols + c, "x": c * fw, "y": r * fh,
                                    "w": fw, "h": fh})
    stem = os.path.splitext(out_path)[0]
    json.dump(atlas, open(stem + "_atlas.json", "w"), indent=2)
    frames[0].save(stem + ".gif", save_all=True, append_images=frames[1:],
                   duration=120, loop=0, transparency=0, disposal=2)
    return {"atlas": stem + "_atlas.json", "gif": stem + ".gif",
            "frame_size": [fw, fh]}


def main():
    ap = argparse.ArgumentParser(description="Retro Diffusion mimic v" + VERSION)
    ap.add_argument("input", help="image, or directory of frames (batch)")
    ap.add_argument("output", help="output PNG, or directory (batch)")
    ap.add_argument("--preset", choices=sorted(PRESETS), help="size/colors/cleanup preset")
    ap.add_argument("--height", type=int, default=None)
    ap.add_argument("--width", type=int, default=0, help="0 = keep aspect")
    ap.add_argument("--colors", type=int, default=None)
    ap.add_argument("--cleanup", type=int, choices=(0, 1, 2), default=None)
    ap.add_argument("--hole-max", type=int, default=12,
                    help="max enclosed-hole px to fill (0 = off; watch scarf loops)")
    ap.add_argument("--snap", choices=("medoid", "mode", "median"), default="medoid")
    ap.add_argument("--alpha-thresh", type=float, default=0.35,
                    help="min opaque fraction for a cell to survive (0-1)")
    ap.add_argument("--bg", default="auto", help="auto | white | none | #hex")
    ap.add_argument("--bg-tol", type=float, default=42)
    ap.add_argument("--no-crop", action="store_true", help="keep full canvas (sheets)")
    ap.add_argument("--outline", action="store_true", help="1px selout, inside colour budget")
    ap.add_argument("--outline-color", default="#2b1833")
    ap.add_argument("--dither", type=float, default=0.0,
                    help="Bayer dither amount, try 0.04 (0 = off)")
    ap.add_argument("--palette", default="", help="fixed palette file or hex list")
    ap.add_argument("--palette-out", default="", help=".txt/.gpl/.json/.png")
    ap.add_argument("--pad", action="store_true", help="pad to --width x --height, feet bottom")
    ap.add_argument("--sheet", default="", help="CxR e.g. 4x2 -> atlas JSON + GIF")
    ap.add_argument("--preview", default="", help="dark/checker/magenta preview PNG")
    ap.add_argument("--preview-scale", type=int, default=0)
    ap.add_argument("--report", default="", help="write QA JSON here")
    ap.add_argument("--seed", type=int, default=7, help="ignored (deterministic since v2)")
    args = ap.parse_args()

    ph, pc, pcl = PRESETS.get(args.preset, (240, 32, 1))
    args.height = args.height or ph
    args.colors = args.colors or pc
    args.cleanup = pcl if args.cleanup is None else args.cleanup
    if args.colors < 2 or args.height < 4:
        raise SystemExit("--colors >= 2 and --height >= 4 required")
    if args.width < 0:
        raise SystemExit("--width must be >= 0")
    if not 0 < args.alpha_thresh <= 1:
        raise SystemExit("--alpha-thresh must be in (0, 1]")
    if not 0 <= args.dither <= 0.2:
        raise SystemExit("--dither must be in [0, 0.2] (try 0.04)")
    if not 0 <= args.bg_tol <= 200:
        raise SystemExit("--bg-tol must be in [0, 200]")
    if args.hole_max < 0:
        raise SystemExit("--hole-max must be >= 0")
    if not os.path.exists(args.input):
        raise SystemExit(f"input not found: {args.input}")
    if args.pad and not args.width:
        raise SystemExit("--pad needs --width")
    if args.sheet and args.pad:
        raise SystemExit("--sheet and --pad conflict")

    if os.path.isdir(args.input):  # ---- batch: shared palette + canvas
        if args.preview or args.sheet:
            raise SystemExit("--preview/--sheet not supported in batch mode")
        exts = (".png", ".jpg", ".jpeg", ".webp")
        files = sorted(f for f in os.listdir(args.input) if f.lower().endswith(exts))
        if not files:
            raise SystemExit(f"no images in {args.input}")
        stems = [os.path.splitext(f)[0] for f in files]
        if len(set(stems)) != len(stems):
            raise SystemExit("batch output name collision (same stem, diff ext)")
        os.makedirs(args.output, exist_ok=True)
        srcs = [(f, load_image(os.path.join(args.input, f))) for f in files]
        sizes = {s.shape[:2] for _, s in srcs}
        if len(sizes) != 1:
            raise SystemExit(f"batch frames must share one size, got {sorted(sizes)}")
        nobgs = [(f, src, *remove_background(src, args.bg, args.bg_tol))
                 for f, src in srcs]
        box = None
        if not args.no_crop:  # union box: same canvas/alignment every frame
            boxes = [content_box(n) for _, _, n, _, _ in nobgs]
            box = (min(b[0] for b in boxes), max(b[1] for b in boxes),
                   min(b[2] for b in boxes), max(b[3] for b in boxes))
        prepared = [(f, *prepare(src, args, box=box, nobg=nobg,
                                  bg_info=(bg_px, bg_col)))
                    for f, src, nobg, bg_px, bg_col in nobgs]
        palette, outline_color = resolve_palette([p[1] for p in prepared], args)
        req = len(palette) if args.palette else args.colors
        reports = []
        for f, snapped, info in prepared:
            done, finfo = finish(snapped, palette, args, outline_color)
            if not (done[..., 3] > 0).any():
                raise SystemExit(f"{f}: output has 0 opaque px (alpha-thresh/bg?)")
            out_path = os.path.join(args.output, os.path.splitext(f)[0] + ".png")
            Image.fromarray(done).save(out_path)
            reports.append({"input": f, "output": out_path, **info, **finfo,
                            **qa(done, req)})
        report = {"mode": "batch", "frames": len(files),
                  "shared_palette": [to_hex(c) for c in palette],
                  "requested_colors": args.colors, "files": reports}
        if args.palette_out:
            save_palette(args.palette_out, palette)
        print(json.dumps(report, indent=2))
        if args.report:
            json.dump(report, open(args.report, "w"), indent=2)
        return

    # ---- single image
    src = load_image(args.input)
    snapped, info = prepare(src, args)
    palette, outline_color = resolve_palette([snapped], args)
    done, finfo = finish(snapped, palette, args, outline_color)
    if not (done[..., 3] > 0).any():
        raise SystemExit("output has 0 opaque px (alpha-thresh/bg?) — nothing written")
    if args.sheet:  # validate before writing any artefact
        cols, rows = (int(v) for v in args.sheet.lower().split("x"))
        if done.shape[1] % cols or done.shape[0] % rows:
            raise SystemExit(f"sheet {args.sheet} does not divide output "
                             f"{done.shape[1]}x{done.shape[0]} — nothing written")
    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    Image.fromarray(done).save(args.output)
    req = len(palette) if args.palette else args.colors
    report = {"mode": "single", "input": args.input, "output": args.output,
              **info, "requested_colors": req,
              "cleanup_level": args.cleanup, "snap": args.snap,
              "dither": args.dither, **finfo, **qa(done, req)}
    if args.sheet:
        report.update(sheet_outputs(done, args.output, args.sheet))
    if args.preview:
        report["preview"] = args.preview
        report["preview_scale"] = make_preview(done, args.preview, args.preview_scale)
    if args.palette_out:
        save_palette(args.palette_out, palette)
        report["palette_out"] = args.palette_out
    print(json.dumps(report, indent=2))
    if args.report:
        json.dump(report, open(args.report, "w"), indent=2)


if __name__ == "__main__":
    main()
