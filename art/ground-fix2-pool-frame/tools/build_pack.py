#!/usr/bin/env python3
"""Ground fix round 2 Maker A pack builder (candidate only).

Generates, from copies of the integrated candidate tiles:
  pool/decal_pool_corruption_{a,b,c}.png  1280x1024 ground-rect
      UV decals (u = footprint x, v = footprint y) replacing the
      flat bright-purple wash diamonds in GreyboxLevelBuilder.
  repetition/tiles/ground_{dirt,marble,rock}_*.png  de-checkered
      variant copies (mean/value/vein/motif transforms).
  proofs/*.png + metrics.json  before/after boards + measured
      checks. Frame decals come from tools/frame_fix.py.

Nothing in the Unity project is edited. Deterministic seeds.
"""
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUND = pathlib.Path.home() / (
    "workspace/Eclipsia/Assets/Resources/Production256/Ground")
PROD = pathlib.Path.home() / "workspace/Eclipsia/Assets/Resources/Production"
METRICS = {}


# ---------------------------------------------------------------- noise
def value_noise(shape, cells, seed):
    rng = np.random.default_rng(seed)
    small = rng.random((cells + 1, cells + 1)).astype(np.float32)
    im = Image.fromarray((small * 255).astype("uint8")).resize(
        (shape[1], shape[0]), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0


def fbm(shape, seed, octaves=(4, 9, 19, 41)):
    out, amp, tot = np.zeros(shape, np.float32), 1.0, 0.0
    for i, c in enumerate(octaves):
        out += value_noise(shape, c, seed + i * 131) * amp
        tot += amp
        amp *= 0.55
    return out / tot


def ground_coords(shape=(256, 512)):
    h, w = shape
    px = (np.arange(w) + 0.5 - w / 2) / (w / 2)
    py = (h / 2 - np.arange(h) - 0.5) / (h / 2) * 0.5
    dx, dy = np.meshgrid(px, py)
    return dx / 2 + dy, dy - dx / 2


def load_ground(name):
    return np.asarray(Image.open(GROUND / f"{name}.png")
                      .convert("RGBA")).astype(np.float32)


def save_rgba(arr, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.clip(arr, 0, 255).astype("uint8"),
                    "RGBA").save(path)


def lum(rgb):
    return rgb @ np.array([0.2126, 0.7152, 0.0722], np.float32)


def _box_blur(a, radius, axis):
    pad = [(0, 0)] * a.ndim
    pad[axis] = (radius, radius)
    ap = np.pad(a, pad, mode="edge")
    c = np.cumsum(ap, axis=axis, dtype=np.float64)
    c = np.pad(c, [(1, 0) if i == axis else (0, 0)
                   for i in range(a.ndim)], mode="constant")
    hi = [slice(None)] * a.ndim
    lo = [slice(None)] * a.ndim
    hi[axis] = slice(2 * radius + 1, None)
    lo[axis] = slice(None, -(2 * radius + 1))
    return ((c[tuple(hi)] - c[tuple(lo)])
            / (2 * radius + 1)).astype(np.float32)


def masked_blur(rgb, mask, radius):
    """Normalised blur (3 box passes ~ Gaussian), mask-aware so
    transparent diamond corners do not darken edges."""
    m = mask.astype(np.float32)
    num = rgb * m[:, :, None]
    den = m[:, :, None]
    for _ in range(3):
        for axis in (0, 1):
            num = _box_blur(num, radius, axis)
            den = _box_blur(den, radius, axis)
    return num / np.maximum(den, 1e-4)


# ---------------------------------------------------------------- pool
def make_pool(variant, seed, cleansed=False):
    """Ground-rect UV decal, 1280x1024 (256 px per ground unit at
    the largest 5x4 footprint; smaller pools just sample finer).
    Lobed body + broken crust rim + scorched halo + broken crust
    dashes ON the footprint perimeter, so drawn extent == hazard
    extent without a flat rectangle."""
    h, w = 1024, 1280
    yy, xx = np.mgrid[0:h, 0:w]
    u = (xx + 0.5) / w * 2 - 1          # footprint x, -1..1
    v = 1 - (yy + 0.5) / h * 2          # footprint y, -1..1
    r = np.sqrt(u * u + v * v)
    th = np.arctan2(v, u)
    rng = np.random.default_rng(seed)
    p = rng.uniform(0, 6.283, 4)
    # Lobed boundary: reaches 0.92-0.97 of the half-extent on
    # several bearings, pinches to ~0.62 between lobes.
    boundary = (0.80 + 0.105 * np.sin(3 * th + p[0])
                + 0.06 * np.sin(5 * th + p[1])
                + 0.04 * np.sin(8 * th + p[2])
                + 0.025 * np.sin(13 * th + p[3]))
    # Tendril spikes on three bearings.
    for ang, width, reach in ((p[0], 0.16, 0.16),
                              (p[1] + 2.4, 0.12, 0.13),
                              (p[2] + 4.2, 0.20, 0.11)):
        dth = np.arctan2(np.sin(th - ang), np.cos(th - ang))
        boundary += reach * np.exp(-(dth / width) ** 2)
    boundary = np.clip(boundary, 0.58, 0.975)
    d = r - boundary                    # <0 inside pool body
    n1 = fbm((h, w), seed + 7)
    n2 = fbm((h, w), seed + 23, (7, 17, 37, 79))
    d += (n2 - 0.5) * 0.045             # ragged edge, not a curve

    rgb = np.zeros((h, w, 3), np.float32)
    alpha = np.zeros((h, w), np.float32)

    # --- scorched halo (outside body, fading, streaky)
    halo = np.clip(1 - (d - 0.03) / 0.17, 0, 1)
    halo = halo ** 1.6 * (0.45 + 0.75 * n1)
    halo_col = np.array([52, 44, 50], np.float32) \
        + (n2[:, :, None] - 0.5) * 22
    m = (d > 0.03) & (halo > 0.04)
    rgb[m] = halo_col[m]
    alpha[m] = np.clip(halo[m] * 150, 0, 150)

    # --- crust rim: near-black violet-brown, broken by noise gaps
    rim = (d > -0.035) & (d <= 0.045)
    gaps = n1 > 0.78                    # rim worn through here
    crust_col = np.array([34, 29, 38], np.float32) \
        + (n2[:, :, None] - 0.5) * 30
    fleck = (n2 > 0.86) & rim           # pale ash flecks in crust
    crust_col[fleck] = [128, 118, 104]
    m = rim & ~gaps
    rgb[m] = crust_col[m]
    alpha[m] = 242
    m = rim & gaps                      # gap = dark body shows
    rgb[m] = [44, 36, 60]
    alpha[m] = 235

    # --- pool body: dark, desaturated violet, deep centre.
    # Old wash colour was (77,31,107) at alpha .42/.26 over pale
    # ground = bright lavender. Body here is opaque and darker
    # than the corrupted field (mean lum 62): lum ~34-46.
    body = d <= -0.02
    depth = np.clip(-d / 0.55, 0, 1)
    deep = np.array([30, 25, 47], np.float32)
    edge = np.array([52, 42, 70], np.float32)
    col = edge[None, None, :] * (1 - depth[:, :, None]) \
        + deep[None, None, :] * depth[:, :, None]
    col += (n1[:, :, None] - 0.5) * 26 + (n2[:, :, None] - 0.5) * 14
    grain = value_noise((h, w), 320, seed + 61)
    col += (grain[:, :, None] - 0.5) * 13
    # Still sheen: sparse soft arcs, never bright, no sky reflect.
    sheen = np.clip((n1 - 0.68) * 3.2, 0, 1) \
        * np.clip(1 - np.abs(d + 0.16) / 0.22, 0, 1)
    col += sheen[:, :, None] * np.array([26, 24, 34], np.float32)
    # Posterise lightly for pixel-art banding.
    col = np.round(col / 6) * 6
    rgb[body] = col[body]
    alpha[body] = 255
    # Bubbles: sparse, small, dim.
    for _ in range(22):
        bx, by = rng.uniform(-0.72, 0.72, 2)
        if np.hypot(bx, by) > 0.72:
            continue
        cx, cy = int((bx + 1) / 2 * w), int((1 - by) / 2 * h)
        rad = int(rng.integers(3, 8))
        y0, y1 = max(0, cy - rad), min(h, cy + rad + 1)
        x0, x1 = max(0, cx - rad), min(w, cx + rad + 1)
        sub_y, sub_x = np.mgrid[y0:y1, x0:x1]
        disc = (sub_x - cx) ** 2 + (sub_y - cy) ** 2 <= rad * rad
        region = (slice(y0, y1), slice(x0, x1))
        keep = disc & body[region]
        rgb[region][keep] = [82, 74, 102]
        alpha[region][keep] = 255

    # --- cleansed sector (variant c): pale scar + young growth
    if cleansed:
        sector = np.clip(1 - np.abs(
            np.arctan2(np.sin(th - 0.5), np.cos(th - 0.5))) / 0.85,
            0, 1)
        scar = sector * np.clip(1 - np.abs(d - 0.10) / 0.16, 0, 1)
        m = scar > 0.25
        pale = np.array([158, 148, 128], np.float32)
        blend = np.clip(scar[:, :, None] * 0.85, 0, 0.85)
        rgb[m] = (rgb[m] * (1 - blend[m])
                  + pale * blend[m])
        alpha[m] = np.maximum(alpha[m], scar[m] * 190)
        growth = m & (n2 > 0.82)
        rgb[growth] = [92, 122, 70]
        alpha[growth] = np.maximum(alpha[growth], 200)

    # --- perimeter extent dashes ON the footprint boundary.
    # Broken crust segments (coverage ~55%) following the rect
    # edge: the hazard extent stays readable, no filled rect.
    edge_dist_px = np.minimum(
        np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy))
    # Arclength parameter around the rect, in px.
    # Arclength by nearest edge (top/right/bottom/left).
    dists = np.stack([yy, w - 1 - xx, h - 1 - yy, xx])
    nearest = dists.argmin(0)
    arc = np.choose(nearest, [xx, w + yy, w + h + (w - xx),
                               2 * w + h + (h - yy)])
    perim = 2 * (w + h)
    dash_1d = np.zeros(perim, bool)
    pos = int(rng.integers(0, 60))
    while pos < perim:
        seg = int(rng.integers(70, 160))
        dash_1d[pos:pos + seg] = True
        pos += seg + int(rng.integers(55, 120))
    dash = dash_1d[np.clip(arc.astype(int), 0, perim - 1)]
    band = (edge_dist_px <= 7) & dash
    rgb[band] = [30, 26, 34]
    alpha[band] = 228
    flecks = (edge_dist_px >= 10) & (edge_dist_px <= 13) & dash \
        & (n2 > 0.55)
    rgb[flecks] = [120, 110, 96]
    alpha[flecks] = np.maximum(alpha[flecks], 110)

    out = np.dstack([rgb, alpha])
    out[alpha < 1] = 0
    save_rgba(out, ROOT / f"pool/decal_pool_corruption_{variant}.png")

    body_mask = alpha > 200
    sat = (rgb.max(2) - rgb.min(2)) / np.maximum(rgb.max(2), 1)
    METRICS[f"pool_{variant}"] = {
        "size": [w, h],
        "body_coverage_of_footprint_pct":
            round(float(body_mask.mean()) * 100, 1),
        "body_mean_rgb": [round(float(x), 1)
                          for x in rgb[body_mask].mean(0)],
        "body_mean_lum": round(float(lum(rgb)[body_mask].mean()), 1),
        "body_p95_lum": round(float(
            np.percentile(lum(rgb)[body_mask], 95)), 1),
        "body_mean_saturation": round(float(sat[body_mask].mean()), 3),
        "magenta_px": int(((rgb[:, :, 0] > 150)
                           & (rgb[:, :, 2] > 150)
                           & (rgb[:, :, 1] < 90)
                           & (alpha > 10)).sum()),
        "perimeter_dash_coverage_pct": round(float(
            dash[edge_dist_px <= 2].mean()) * 100, 1),
        "boundary_radius_min_max": [round(float(boundary.min()), 2),
                                    round(float(boundary.max()), 2)],
    }
    return out


# ------------------------------------------------------- repetition tiles
def edge_ramp():
    gx, gy = ground_coords()
    dist = np.minimum(0.5 - np.abs(gx), 0.5 - np.abs(gy))
    return np.clip(dist / 0.03, 0.35, 1.0)[:, :, None]


def de_checker(name, lowfreq_k, blur_r, dark_pull, bright_pull,
               value=1.0, stain=None, seed=5, desat=0.0,
               dark_thresh=24, bright_thresh=30, source=None):
    """Mean/value/vein transform on a copy of one base tile.
    Low-frequency value deviation compressed (kills patch/slab
    checker), dark motif (spots/grout/cracks) and bright motif
    pulled toward local mean, global value scaled, optional
    per-variant soft stain. Alpha untouched; transform strength
    ramps down at the diamond edge so tessellation holds."""
    a = load_ground(name)
    if source is not None:
        a = source
    rgb, alpha = a[:, :, :3], a[:, :, 3]
    mask = alpha > 128
    orig_mean = rgb[mask].mean(0)
    blur = masked_blur(rgb, mask, blur_r)
    ramp = edge_ramp()
    k = 1 - (1 - lowfreq_k) * ramp
    out = blur + (rgb - blur)          # start identity
    out = rgb * 0 + (orig_mean + (blur - orig_mean) * k
                     + (rgb - blur))
    l = lum(out)
    mean_l = lum(orig_mean[None, :])[0]
    dark = mask & (l < mean_l - dark_thresh)
    bright = mask & (l > mean_l + bright_thresh)
    pull = np.zeros_like(l)
    pull[dark] = dark_pull
    pull[bright] = bright_pull
    pull = (pull * ramp[:, :, 0])[:, :, None]
    out = out * (1 - pull) + blur * pull
    if desat:
        grey = lum(out)[:, :, None]
        out = out * (1 - desat) + grey * desat
    if stain is not None:
        cx, cy, rad, col, strength = stain
        gx, gy = ground_coords()
        fall = np.clip(1 - np.hypot(gx - cx, gy - cy) / rad, 0, 1)
        fall = (fall ** 2 * strength * ramp[:, :, 0])[:, :, None]
        out = out * (1 - fall) + np.array(col, np.float32) * fall
    out *= value
    # Renormalise mean to value-scaled original (variants equal).
    shift = orig_mean * value - out[mask].mean(0)
    out[mask] += shift * ramp[mask]
    result = np.dstack([out, alpha])
    result[~mask] = a[~mask]
    return load_ground(name), result  # before = integrated tile


def tile_metrics(a):
    rgb, mask = a[:, :, :3], a[:, :, 3] > 128
    l = lum(rgb)
    qs = []
    for ys in ((0, 128), (128, 256)):
        for xs in ((0, 256), (256, 512)):
            m = np.zeros_like(mask)
            m[ys[0]:ys[1], xs[0]:xs[1]] = True
            qs.append(float(l[m & mask].mean()))
    blur_l = lum(masked_blur(rgb, mask, 18))
    return {
        "mean_rgb": [round(float(x), 1) for x in rgb[mask].mean(0)],
        "mean_lum": round(float(l[mask].mean()), 1),
        "quadrant_lum_spread": round(max(qs) - min(qs), 1),
        "lowfreq_lum_std": round(float(blur_l[mask].std()), 1),
        "dark_px_pct_lum_lt_52": round(
            float((l[mask] < 52).mean()) * 100, 1),
        "bright_px_pct_lum_gt_150": round(
            float((l[mask] > 150).mean()) * 100, 1),
    }


def repetition_tiles():
    jobs = []
    # Dirt: checker was internal spot/contrast motif (means were
    # already equal at lum 83). Compress low-freq + spot pull.
    for i, v in enumerate("abc"):
        jobs.append((f"ground_dirt_{v}", dict(
            lowfreq_k=0.32, blur_r=18, dark_pull=0.52,
            bright_pull=0.28, dark_thresh=13, seed=11 + i)))
    # Marble: slab checker + value. Value x0.86 (lum 145 -> ~125,
    # still lightest ground but below actors), grout/vein pull,
    # distinct soft stain per variant; c/d get stronger vein fade
    # + stain so the exact mirror of a/b is broken.
    stains = {
        "a": (-0.18, 0.14, 0.42, [138, 130, 116], 0.30),
        "b": (0.16, -0.12, 0.40, [126, 128, 124], 0.30),
        "c": (0.20, 0.18, 0.50, [154, 140, 108], 0.68),
        "d": (-0.20, -0.16, 0.48, [108, 118, 116], 0.68),
    }
    # c/d were exact mirrors of a/b (flipX/flipY, diff 0.0).
    # Rebuild them as ground-space half composites (a|b, b/a);
    # the seam hides under the slab grout cross. New vein
    # arrangement, no mirror kaleidoscope when variants alternate.
    ma, mb = load_ground("ground_marble_a"), load_ground("ground_marble_b")
    gx, gy = ground_coords()
    blend_x = np.clip((gx + 0.06) / 0.12, 0, 1)[:, :, None]
    blend_y = np.clip((gy + 0.06) / 0.12, 0, 1)[:, :, None]
    comp_c = ma * (1 - blend_x) + mb * blend_x
    comp_d = mb * (1 - blend_y) + ma * blend_y
    comp_c[:, :, 3] = ma[:, :, 3]
    comp_d[:, :, 3] = ma[:, :, 3]
    sources = {"c": comp_c, "d": comp_d}
    for i, v in enumerate("abcd"):
        jobs.append((f"ground_marble_{v}", dict(
            lowfreq_k=0.30, blur_r=22,
            dark_pull=0.74 if v in "ab" else 0.86, dark_thresh=15,
            bright_pull=0.38, value=0.86, stain=stains[v],
            seed=31 + i, source=sources.get(v))))
    # Rock: repeated triangle/crack motif, quadrant spread 16.
    # Crack seams lifted to shadow, facets compressed, speckle
    # desaturated.
    for i, v in enumerate("abc"):
        jobs.append((f"ground_rock_{v}", dict(
            lowfreq_k=0.42, blur_r=16, dark_pull=0.70, dark_thresh=17,
            bright_pull=0.32, desat=0.18, seed=51 + i)))
    for name, kw in jobs:
        before, after = de_checker(name, **kw)
        save_rgba(after, ROOT / f"repetition/tiles/{name}.png")
        METRICS[name] = {"before": tile_metrics(before),
                         "after": tile_metrics(after)}
    # Mirror-identity check: c was exact flipX(a), d flipY(b).
    for src, dst, axis in (("ground_marble_a", "ground_marble_c", 1),
                           ("ground_marble_b", "ground_marble_d", 0)):
        a = np.asarray(Image.open(
            ROOT / f"repetition/tiles/{src}.png").convert("RGBA")
        ).astype(float)
        c = np.asarray(Image.open(
            ROOT / f"repetition/tiles/{dst}.png").convert("RGBA")
        ).astype(float)
        flipped = np.flip(a, axis=axis)
        mask = c[:, :, 3] > 128
        METRICS[f"mirror_break_{dst}"] = {
            "mean_abs_diff_vs_flipped_source_after":
                round(float(np.abs(c[:, :, :3]
                                   - flipped[:, :, :3])[mask]
                            .mean()), 1),
            "before": 0.0,
        }


if __name__ == "__main__":
    make_pool("a", seed=101)
    make_pool("b", seed=202)
    make_pool("c", seed=303, cleansed=True)
    repetition_tiles()
    (ROOT / "metrics-tiles.json").write_text(
        json.dumps(METRICS, indent=1))
    print(json.dumps(METRICS, indent=1))
