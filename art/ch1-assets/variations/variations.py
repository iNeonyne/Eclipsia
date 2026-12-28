#!/usr/bin/env python3
"""Eclipsia deterministic variation generator + unified manifest system.

From any cut asset (binary-alpha RGBA PNG + optional _n normal + _e emissive)
produce, deterministically (seed = sha256(name|variant|transform)):
  flip            horizontal mirror (pivot mirrored, normal R inverted)
  palette         hue-isolated palette swap; palette semantics protected
                  (white crystal / purple corruption+scarf / red / navy
                  pixels are byte-identical after the swap, verified)
  scale           integer upscale (nearest) / integer downscale (area avg
                  + alpha threshold, recorded lossy). Non-integer refused.
  cluster         seeded arrangement of flipped/palette/scaled copies,
                  painter-sorted by foot-Y, placements in manifest
  run/corner/end  fence/wall tiling pieces + socket/step/collision metadata
  ground masks    2:1 diamond transition edge (NE/SE/SW/NW) + corner masks
                  with seeded organic wobble; composite A-over-B helper

Normal/emissive are regenerated per variant: geometric transforms are applied
to the source _n/_e (exact; palette swap leaves geometry untouched so the
normal is carried, emissive hues shift with the diffuse). --normal-mode regen
instead re-runs spritefusion-sprite-normals on each variant diffuse.
Emissive alpha is normalised to diffuse alpha (some team files ship opaque).

Manifest: one schema (manifest_schema.json) merging every team's format
(assets as list/dict/str, normal|normal_file, key|key_colour|key_color, ...).
Validation: duplicate file+pixel hashes, binary alpha, sizes, fringe==0,
interior key, normal/emissive size+alpha match, protected-pixel invariance,
palette-semantic entrants, transparent corners, <=4096px.

No publish. Candidate status only; final = independent QC (master ruling 5).
"""
import argparse, hashlib, json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

SCHEMA_VERSION = "1.0.0"
NORMAL_TOOL = os.path.expanduser("~/workspace/tools/bin/spritefusion-sprite-normals")

# ---------------------------------------------------------------- colour ---
def hsv_u8(rgba):
    """PIL HSV (C-speed): H 0..255 (=deg*255/360), S,V 0..255."""
    return np.asarray(Image.fromarray(rgba[..., :3]).convert("HSV")).astype(np.int16)

def protected_masks(rgba, hsv=None):
    """Palette-semantics masks (canon/ASSET_LIST_CH1 colour law)."""
    hsv = hsv_u8(rgba) if hsv is None else hsv
    h = hsv[..., 0] * 360.0 / 255.0
    s, v = hsv[..., 1] / 255.0, hsv[..., 2] / 255.0
    opaque = rgba[..., 3] > 0
    R, B = rgba[..., 0].astype(np.int16), rgba[..., 2].astype(np.int16)
    return {
        "white_crystal": opaque & (v > 0.82) & (s < 0.18),
        "purple_corruption": opaque & (h >= 255) & (h <= 330) & (s > 0.25) & (v > 0.08) & (R > B * 0.45),  # B>>R navy shading excluded
        "red": opaque & ((h < 14) | (h > 346)) & (s > 0.35) & (v > 0.15),
        "navy": opaque & (h >= 205) & (h <= 262) & (s > 0.30) & (v < 0.55) & (B > R + 20),
    }, hsv

def protected_any(rgba, hsv=None):
    masks, hsv = protected_masks(rgba, hsv)
    out = np.zeros(rgba.shape[:2], bool)
    for m in masks.values():
        out |= m
    return out, masks

def palette_swap(rgba, band_center, band_halfwidth, delta_deg):
    """Shift hues inside one isolated band (cosine falloff). Protected
    semantic pixels never move (byte-identical, verified). Only moved
    pixels round-trip through HSV (recorded lossy)."""
    hsv = hsv_u8(rgba)
    masks, _ = protected_masks(rgba, hsv)
    prot = np.zeros(rgba.shape[:2], bool)
    for m in masks.values():
        prot |= m
    opaque = rgba[..., 3] > 0
    h_deg = hsv[..., 0] * 360.0 / 255.0
    dist = np.abs((h_deg - band_center + 180) % 360 - 180)
    moved = opaque & ~prot & (hsv[..., 1] > 20) & (dist < band_halfwidth)
    out = rgba.copy()
    if moved.any():
        w = 0.5 * (1 + np.cos(np.pi * dist[moved] / max(band_halfwidth, 1e-6)))
        new_hsv = hsv.copy()
        new_h = (h_deg[moved] + delta_deg * w) % 360
        ch = new_hsv[..., 0].copy()
        ch[moved] = np.round(new_h * 255 / 360)
        new_hsv[..., 0] = ch
        rgb = np.asarray(Image.fromarray(
            new_hsv.astype(np.uint8), "HSV").convert("RGB"))
        out[..., :3] = np.where(moved[..., None], rgb, rgba[..., :3])
    out[~opaque] = 0
    prot_changed = int((prot & np.any(out[..., :3] != rgba[..., :3], -1)).sum())
    after, _ = protected_any(out)
    def purple_look(arr):
        hh = hsv_u8(arr)
        hd = hh[..., 0] * 360.0 / 255.0
        return (arr[..., 3] > 0) & (hd >= 245) & (hd <= 330) & (hh[..., 1] > 46)
    entrant_mask = (after & ~prot & opaque) | (purple_look(out) & ~purple_look(rgba))
    entrants = int(entrant_mask.sum())
    if entrants:  # revert: a swap must never create new semantic colour
        out[entrant_mask] = rgba[entrant_mask]
        after, _ = protected_any(out)
        entrants = int(((after & ~prot & opaque)
                        | (purple_look(out) & ~purple_look(rgba))).sum())
    return out, {"band_center_deg": band_center, "band_halfwidth_deg": band_halfwidth,
                 "delta_deg": delta_deg, "pixels_moved": int(moved.sum()),
                 "protected_px": int(prot.sum()),
                 "protected_changed_px": prot_changed,
                 "semantic_entrants_px": entrants, "semantic_entrants_reverted_px": int(entrant_mask.sum()),
                 "protected_by_class": {k: int(m.sum()) for k, m in masks.items()}}

def auto_palette_params(rgba):
    """Dominant non-protected saturated hue band; first delta (fixed
    preference order) with ~no semantic entrants. Decided on a stride-3
    subsample (deterministic), applied full-res by caller."""
    sub = rgba[::3, ::3]
    hsv = hsv_u8(sub)
    prot, _ = protected_any(sub, hsv)
    sel = (sub[..., 3] > 0) & ~prot & (hsv[..., 1] > 64) & (hsv[..., 2] > 38)
    if sel.sum() < 50:
        return None
    hist, _ = np.histogram(hsv[..., 0][sel] * 360.0 / 255.0, bins=36, range=(0, 360))
    center = float(hist.argmax() * 10 + 5)
    opaque = max(int((sub[..., 3] > 0).sum()), 1)
    best = None
    for delta in (35, -35, 60, -60, 25, -25, -15, 15):
        out, st = palette_swap(sub, center, 45, delta)
        hh = hsv_u8(out)
        hd = hh[..., 0] * 360.0 / 255.0
        sickly = int(((hd >= 55) & (hd <= 95) & (hh[..., 1] > 64)
                      & (sub[..., 3] > 0)).sum()) if center < 60 else 0
        score = st["semantic_entrants_reverted_px"] * 4 + sickly
        if st["pixels_moved"] > 0.02 * opaque and (best is None or score < best[0]):
            best = (score, delta)
    return (center, 45, best[1]) if best else (center, 45, 25)

# ----------------------------------------------------------------- image ---
def load_rgba(path):
    return np.asarray(Image.open(path).convert("RGBA")).copy()

def save_rgba(arr, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    Image.fromarray(arr.astype(np.uint8), "RGBA").save(path, compress_level=3)

def sha256_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def pixel_hash(arr):
    return hashlib.sha256(arr.shape.__repr__().encode() + arr.tobytes()).hexdigest()

def seed_for(*parts):
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:16], 16)

def erode(mask):
    m = mask.copy()
    m[1:, :] &= mask[:-1, :]; m[:-1, :] &= mask[1:, :]
    m[:, 1:] &= mask[:, :-1]; m[:, :-1] &= mask[:, 1:]
    m[0, :] = m[-1, :] = m[:, 0] = m[:, -1] = False
    return m

def edge_mask(alpha):
    return alpha & ~erode(alpha)

def flip(rgba):
    return rgba[:, ::-1].copy()

def flip_normal(nrm):
    out = flip(nrm)
    op = out[..., 3] > 0
    out[..., 0] = np.where(op, 255 - out[..., 0].astype(np.int16), 0).astype(np.uint8)
    return out

def scale_int(rgba, factor):
    """factor>1 integer upscale nearest; factor<-1 integer downscale by
    |factor| (area average, alpha thresholded back to binary: lossy)."""
    if factor == 0 or factor == 1 or factor == -1:
        raise ValueError("scale factor must be integer with |f|>=2")
    h, w = rgba.shape[:2]
    if factor > 1:
        return np.repeat(np.repeat(rgba, factor, 0), factor, 1)
    k = -factor
    hh, ww = h // k * k, w // k * k
    a = rgba[:hh, :ww].astype(np.float32)
    a = a.reshape(hh // k, k, ww // k, k, 4).mean(axis=(1, 3))
    alpha = np.where(a[..., 3] >= 128, 255, 0).astype(np.uint8)
    # un-premultiply-ish: average RGB only over opaque source px per block
    src = rgba[:hh, :ww].astype(np.float32)
    op = (src[..., 3:4] > 0).astype(np.float32)
    rgb = (src[..., :3] * op).reshape(hh // k, k, ww // k, k, 3).sum(axis=(1, 3))
    cnt = op.reshape(hh // k, k, ww // k, k, 1).sum(axis=(1, 3))
    rgb = np.where(cnt > 0, rgb / np.maximum(cnt, 1), 0)
    out = np.dstack([np.clip(np.round(rgb), 0, 255).astype(np.uint8), alpha])
    out[alpha == 0] = 0
    return out

def normalise_emissive(em, diffuse_alpha):
    out = em.copy()
    keep = diffuse_alpha > 0
    out[..., 3] = np.where(keep, 255, 0).astype(np.uint8)
    out[~keep] = 0
    return out

def composite(placements):
    """placements: [{arr, pivot:(x,y), at:(x,y)}] foot-Y painter order.
    Binary alpha => overwrite where opaque. Returns (canvas, origin_pivot)."""
    items = sorted(placements, key=lambda p: p["at"][1])
    minx = min(p["at"][0] - p["pivot"][0] for p in items)
    miny = min(p["at"][1] - p["pivot"][1] for p in items)
    maxx = max(p["at"][0] - p["pivot"][0] + p["arr"].shape[1] for p in items)
    maxy = max(p["at"][1] - p["pivot"][1] + p["arr"].shape[0] for p in items)
    canvas = np.zeros((int(maxy - miny), int(maxx - minx), 4), np.uint8)
    for p in items:
        x0 = int(p["at"][0] - p["pivot"][0] - minx)
        y0 = int(p["at"][1] - p["pivot"][1] - miny)
        arr = p["arr"]
        region = canvas[y0:y0 + arr.shape[0], x0:x0 + arr.shape[1]]
        m = arr[..., 3] > 0
        region[m] = arr[m]
    return canvas, (-int(minx), -int(miny))

def cluster_variant(diffuse, normal, emissive, pivot, name, count=4, pal=None):
    """Seeded cluster: copies at iso offsets (dx, dx/2-ish jitter), mixed
    flip / palette / integer-downscale. Deterministic per asset name."""
    rng = np.random.default_rng(seed_for(name, "cluster", count))
    w, h = diffuse.shape[1], diffuse.shape[0]
    pal = pal if pal is not None else auto_palette_params(diffuse)
    variants = [(diffuse, normal, emissive, pivot, "base")]
    variants.append((flip(diffuse), flip_normal(normal) if normal is not None else None,
                     flip(emissive) if emissive is not None else None,
                     (w - 1 - pivot[0], pivot[1]), "flip"))
    if pal:
        d2, _ = palette_swap(diffuse, *pal)
        e2 = palette_swap(emissive, *pal)[0] if emissive is not None else None
        variants.append((d2, normal, e2, pivot, "palette"))
    d3 = scale_int(diffuse, -2)
    variants.append((d3, scale_int(normal, -2) if normal is not None else None,
                     scale_int(emissive, -2) if emissive is not None else None,
                     (pivot[0] // 2, pivot[1] // 2), "scale_down2"))
    layers = {0: [], 1: [], 2: []}
    placements = []
    spread_x = max(w * 0.8, 80)
    for i in range(count):
        vi = int(rng.integers(0, len(variants)))
        d, n, e, pv, label = variants[vi]
        dx = int((i - (count - 1) / 2) * spread_x / max(count - 1, 1) * 1.6
                 + rng.integers(-w // 12, w // 12 + 1))
        dy = int(abs(dx) * 0.28 + rng.integers(-h // 40, h // 20 + 1))
        at = (dx, dy)
        placements.append({"variant": label, "at_px": list(at),
                           "foot_y": dy, "sort_order": 0})
        for li, arr in enumerate((d, n, e)):
            if arr is not None:
                layers[li].append({"arr": arr, "pivot": pv, "at": at})
    outs, origin = [], None
    for li in range(3):
        if layers[li]:
            c, origin = composite(layers[li])
            outs.append(c)
        else:
            outs.append(None)
    order = sorted(range(count), key=lambda i: placements[i]["foot_y"])
    for rank, i in enumerate(order):
        placements[i]["sort_order"] = rank
    return outs[0], outs[1], outs[2], origin, placements

def run_pieces(diffuse, normal, emissive, pivot, step=None, count=3):
    """Fence/wall tiling: run (repeat along step), corner (run + mirrored
    run meeting at corner pivot), end (single piece, end sockets).
    Default step assumes a 2:1 up-right run asset: (+0.85W, -0.425W)."""
    down = 1
    while diffuse.shape[1] // down * 5 > 3800 and down < 8:
        down *= 2
    if down > 1:
        diffuse = scale_int(diffuse, -down)
        normal = scale_int(normal, -down) if normal is not None else None
        emissive = scale_int(emissive, -down) if emissive is not None else None
        pivot = (pivot[0] // down, pivot[1] // down)
        step = (step[0] // down, step[1] // down) if step else None
    w = diffuse.shape[1]
    step = step or (int(w * 0.85), -int(w * 0.425))
    def build(specs):
        layers = {0: [], 1: [], 2: []}
        for arrs, pv, at in specs:
            for li, arr in enumerate(arrs):
                if arr is not None:
                    layers[li].append({"arr": arr, "pivot": pv, "at": at})
        outs, origin = [], None
        for li in range(3):
            if layers[li]:
                c, origin = composite(layers[li]); outs.append(c)
            else:
                outs.append(None)
        return outs, origin
    base = (diffuse, normal, emissive)
    mir = (flip(diffuse), flip_normal(normal) if normal is not None else None,
           flip(emissive) if emissive is not None else None)
    mir_pivot = (w - 1 - pivot[0], pivot[1])
    run_specs = [(base, pivot, (step[0] * i, step[1] * i)) for i in range(count)]
    run_out, run_org = build(run_specs)
    corner_specs = [(base, pivot, (step[0] * i, step[1] * i)) for i in (0, 1)] + \
                   [(mir, mir_pivot, (-step[0] * i, step[1] * i)) for i in (1, 2)]
    corner_out, corner_org = build(corner_specs)
    meta = {
        "run": {"role": "run", "source_scale_down": down, "axis": "NE-SW (2:1 up-right)", "step_px": list(step),
                "join_overlap_px": w - abs(step[0]), "pieces": count,
                "sockets": [{"name": "start", "at_px": [0, 0], "dir": [-step[0], -step[1]]},
                            {"name": "end", "at_px": [step[0] * (count - 1), step[1] * (count - 1)],
                             "dir": list(step)}],
                "collision": {"type": "polyline", "points_px": [[0, 0],
                              [step[0] * (count - 1), step[1] * (count - 1)]],
                              "half_width_px": max(8, w // 32)}},
        "corner": {"role": "corner", "source_scale_down": down, "axis": "NE + NW arms from corner pivot",
                   "step_px": list(step), "join_overlap_px": w - abs(step[0]),
                   "sockets": [{"name": "arm_ne", "at_px": [step[0] * 2, step[1] * 2], "dir": list(step)},
                               {"name": "arm_nw", "at_px": [-step[0] * 2, step[1] * 2],
                                "dir": [-step[0], step[1]]}],
                   "collision": {"type": "polyline", "points_px": [
                       [-step[0] * 2, step[1] * 2], [0, 0], [step[0] * 2, step[1] * 2]],
                       "half_width_px": max(8, w // 32)}},
        "end": {"role": "end", "source_scale_down": down, "axis": "NE-SW (2:1 up-right)", "step_px": list(step),
                "join_overlap_px": w - abs(step[0]),
                "sockets": [{"name": "join", "at_px": list(step), "dir": list(step)},
                            {"name": "terminus", "at_px": [0, 0], "dir": [-step[0], -step[1]],
                             "cap": "end_post (authored post in source piece; no extra art)"}],
                "collision": {"type": "polyline", "points_px": [[0, 0], list(step)],
                              "half_width_px": max(8, w // 32)}},
    }
    return {"run": (run_out, run_org), "corner": (corner_out, corner_org),
            "end": (list(base), pivot)}, meta

# --------------------------------------------------------- ground masks ----
def _value_noise(rng, shape, cells=12):
    small = rng.random((cells, cells)).astype(np.float32)
    im = Image.fromarray((small * 255).astype(np.uint8)).resize(
        (shape[1], shape[0]), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0

def ground_masks(w=512, h=256, seed=1, band=0.34):
    """Transition masks for a 2:1 ground diamond. Each mask: white where
    material B replaces A, organic seeded boundary, binary alpha.
    Edge masks cover one diamond edge; corner masks one diamond corner."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = (w - 1) / 2, (h - 1) / 2
    u = (xx - cx) / (w / 2)          # -1..1
    v = (yy - cy) / (h / 2)
    diamond = (np.abs(u) + np.abs(v)) <= 1.0
    noise = (_value_noise(rng, (h, w), 10) - 0.5) * 0.55 + \
            (_value_noise(rng, (h, w), 26) - 0.5) * 0.25
    # signed distance-ish fields: >0 toward the named edge/corner
    fields = {
        "edge_ne": u - v, "edge_se": u + v,
        "edge_sw": -u + v, "edge_nw": -u - v,
        "corner_n": -v, "corner_e": u, "corner_s": v, "corner_w": -u,
    }
    masks = {}
    for name, f in fields.items():
        m = diamond & ((f + noise * band) > (1 - band))
        rgba = np.zeros((h, w, 4), np.uint8)
        rgba[m] = (255, 255, 255, 255)
        masks[name] = rgba
    return masks, diamond

def ground_composite(mat_a, mat_b, mask):
    out = mat_a.copy()
    m = mask[..., 3] > 0
    out[m] = mat_b[m]
    return out

# -------------------------------------------------------------- quality ----
def key_fringe(rgba, key_hex):
    """Edge/interior key-colour residue. Magenta uses the team metric
    min(R,B)-G; other keys use colour distance."""
    alpha = rgba[..., 3] > 0
    edge = edge_mask(alpha)
    rgb = rgba[..., :3].astype(np.int16)
    if key_hex and key_hex.upper().lstrip("#") == "FF00FF":
        m = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
        # guard: magenta key has R~B; purple corruption has B>>R and must
        # not false-positive as key residue (team metric alone would).
        keyish = (np.abs(rgb[..., 0] - rgb[..., 2]) < 0.4 * np.maximum(m, 1))
        return int((edge & (m > 60) & keyish).sum()), \
            int((alpha & (m > 120) & keyish).sum()), \
            "magenta min(R,B)-G edge>60/opaque>120 + |R-B|<0.4m guard"
    if key_hex:
        k = np.array([int(key_hex.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)])
        dist = np.sqrt(((rgb - k) ** 2).sum(-1))
        return int((edge & (dist < 90)).sum()), int((alpha & (dist < 60)).sum()), \
            "key colour distance edge<90 / opaque<60"
    return None, None, "no key colour recorded"

def quality_checks(rgba, key_hex=None, normal=None, emissive=None, ground=False):
    alpha = rgba[..., 3]
    opaque = alpha > 0
    fringe, interior, metric = key_fringe(rgba, key_hex)
    masks, _ = protected_masks(rgba)
    checks = {
        "size_px": [int(rgba.shape[1]), int(rgba.shape[0])],
        "binary_alpha": sorted(np.unique(alpha).tolist()) in ([0, 255], [255]),
        "alpha_values": sorted(int(x) for x in np.unique(alpha)),
        "opaque_px": int(opaque.sum()),
        "coverage_pct": round(100 * float(opaque.mean()), 2),
        "edge_px": int(edge_mask(opaque).sum()),
        "fringe_px": fringe, "fringe_zero": (fringe == 0) if fringe is not None else None,
        "interior_key_px": interior, "fringe_metric": metric,
        "transparent_corners": bool(not opaque[0, 0] and not opaque[0, -1]
                                    and not opaque[-1, 0] and not opaque[-1, -1])
        if not ground else None,
        "max_dim_le_4096": bool(max(rgba.shape[:2]) <= 4096),
        "palette_semantic_px": {k: int(m.sum()) for k, m in masks.items()},
    }
    if normal is not None:
        checks["normal_size_match"] = normal.shape[:2] == rgba.shape[:2]
        checks["normal_alpha_match"] = bool(np.array_equal(normal[..., 3] > 0, opaque))
        checks["normal_binary_alpha"] = sorted(np.unique(normal[..., 3]).tolist()) in ([0, 255], [255])
    if emissive is not None:
        checks["emissive_size_match"] = emissive.shape[:2] == rgba.shape[:2]
        checks["emissive_alpha_within_diffuse"] = bool(
            not np.any((emissive[..., 3] > 0) & ~opaque))
        checks["emissive_px"] = int(((emissive[..., 3] > 0)
                                     & np.any(emissive[..., :3] > 0, -1)).sum())
    hard = [checks["binary_alpha"], checks["max_dim_le_4096"],
            checks.get("normal_size_match", True), checks.get("emissive_size_match", True),
            checks.get("emissive_alpha_within_diffuse", True)]
    if fringe is not None:
        hard.append(fringe == 0)
    checks["pass"] = bool(all(hard))
    return checks

def clean_interior_key(rgba, key_hex):
    """Replace interior key-residue pixels (magenta metric) with the mean
    of non-key neighbours, iterated. Returns (out, px_cleaned)."""
    if not key_hex or key_hex.upper().lstrip("#") != "FF00FF":
        return rgba, 0
    out = rgba.copy()
    rgb = out[..., :3].astype(np.int16)
    m = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
    bad = (out[..., 3] > 0) & (m > 120) & \
        (np.abs(rgb[..., 0] - rgb[..., 2]) < 0.4 * np.maximum(m, 1))
    n = int(bad.sum())
    for _ in range(64):
        if not bad.any():
            break
        good = (out[..., 3] > 0) & ~bad
        acc = np.zeros(out.shape[:2] + (3,), np.float32)
        cnt = np.zeros(out.shape[:2], np.float32)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            g = np.roll(good, (dy, dx), (0, 1))
            acc += np.roll(out[..., :3].astype(np.float32), (dy, dx), (0, 1)) * g[..., None]
            cnt += g
        fill = bad & (cnt > 0)
        if not fill.any():
            break
        out[..., :3] = np.where(fill[..., None],
                                np.clip(acc / np.maximum(cnt, 1)[..., None], 0, 255).astype(np.uint8),
                                out[..., :3])
        bad = bad & ~fill
    return out, n

def derive_collision(rgba, pivot):
    """Footprint ellipse from opaque px in the bottom band above pivot."""
    h, w = rgba.shape[:2]
    band = rgba[max(0, pivot[1] - max(8, h // 16)):pivot[1] + 1, :, 3] > 0
    xs = np.where(band.any(0))[0]
    fw = int(xs.max() - xs.min() + 1) if len(xs) else w // 4
    return {"type": "ellipse_footprint", "derived": True, "needs_review": True,
            "center_px": [int(pivot[0]), int(pivot[1])],
            "size_px": [fw, max(8, fw // 2)], "iso_ratio": "2:1"}

# ------------------------------------------------------------- manifest ----
def _first(d, *keys):
    for k in keys:
        if d.get(k) not in (None, ""):
            return d[k]
    return None

def _key_colour(raw):
    s = " ".join(str(raw.get(k) or "") for k in
                 ("key_colour", "key_color", "key", "key_hex"))
    m = re.search(r"#?([0-9A-Fa-f]{6})", s)
    name = re.sub(r"#?[0-9A-Fa-f]{6}", "", s).strip(" #") or None
    if not m:  # infer from cut route text / magenta source filename
        blob = " ".join(str(raw.get(k) or "") for k in
                        ("cutout", "pixfix_cmd", "pipeline", "magenta_source",
                         "source_magenta", "source"))
        m2 = re.search(r"chroma[-_ ]?key\s*#?([0-9A-Fa-f]{6})", blob, re.I)
        if m2:
            return {"name": name, "hex": "#" + m2.group(1).upper()}
        if "magenta" in blob.lower():
            return {"name": name or "magenta (inferred)", "hex": "#FF00FF"}
    return {"name": name, "hex": ("#" + m.group(1).upper()) if m else None}

def normalise_entry(raw, team, base_dir):
    """Any team's entry -> unified schema entry. Missing facts stay null
    and are listed in quality.missing_fields (never invented)."""
    if isinstance(raw, str):
        raw = {"name": raw}
    name = raw.get("name") or raw.get("id") or os.path.splitext(os.path.basename(
        str(_first(raw, "file") or "unknown")))[0]
    diffuse = _first(raw, "file")
    normal = _first(raw, "normal_file", "normal")
    emissive = _first(raw, "emissive_file", "emissive")
    if not (isinstance(normal, str) and normal.endswith(".png")):
        normal = None
    if not (isinstance(emissive, str) and emissive.endswith(".png")):
        emissive = None
    if not isinstance(diffuse, str):
        diffuse = None
    # fall back to conventional filenames on disk
    for attr, suffix in (("diffuse", ".png"), ("normal", "_n.png"), ("emissive", "_e.png")):
        cur = {"diffuse": diffuse, "normal": normal, "emissive": emissive}[attr]
        if not cur and os.path.exists(os.path.join(base_dir, name + suffix)):
            if attr == "diffuse": diffuse = name + suffix
            elif attr == "normal": normal = name + suffix
            else: emissive = name + suffix
    pivot = raw.get("pivot")
    if not (isinstance(pivot, (list, tuple)) and len(pivot) == 2
            and all(isinstance(v, (int, float)) for v in pivot)):
        pivot = None
    if not pivot and raw.get("foot_row_y") is not None and raw.get("size"):
        pivot = [raw["size"][0] // 2, raw["foot_row_y"]]
    size = raw.get("size") or (raw.get("final") or {}).get("size") or \
        ([raw["w"], raw["h"]] if raw.get("w") and raw.get("h") else None)
    entry = {
        "name": name,
        "variant": raw.get("variant") or "day",
        "team": team,
        "status": raw.get("status") or "candidate, not final (independent QC pending)",
        "description": raw.get("description"),
        "key_colour": _key_colour(raw),
        "cut_route": _first(raw, "cutout", "cut_route", "pipeline"),
        "files": {"diffuse": diffuse, "normal": normal, "emissive": emissive},
        "size_px": size,
        "pivot": ({"x": int(pivot[0]), "y": int(pivot[1]),
                   "anchor": raw.get("pivot_anchor") or "bottom_front_footprint",
                   "note": raw.get("pivot_note")} if pivot else None),
        "collision": raw.get("collision"),
        "sort": raw.get("sort") or ({"mode": "ground", "y_offset_px": 0, "layer": "ground"}
                if "_ground_" in name or raw.get("kind") in ("field", "transition")
                else {"mode": "foot_y", "y_offset_px": 0, "layer": "world"}),
        "hash": {"sha256": None, "pixel_sha256": None,
                 "source_sha256": raw.get("source_sha256")},
        "source": {"prompt": _first(raw, "source_prompt", "prompt"),
                   "source_file": _first(raw, "source", "source_webp", "magenta_source",
                                         "source_magenta"),
                   "reference": raw.get("reference")},
        "lossy_steps": raw.get("lossy_steps") or _infer_lossy(raw),
        "light_direction": raw.get("light_direction") or "upper-left",
        "ground_shadow_baked": raw.get("ground_shadow", False),
        "provenance": {"parent": raw.get("parent"), "transform": raw.get("transform"),
                       "params": raw.get("params"), "seed": raw.get("seed")},
        "quality": {}, "consistency": {},
        "_base_dir": base_dir,
    }
    return entry

def _infer_lossy(raw):
    text = " ".join(str(raw.get(k) or "") for k in ("cutout", "pipeline", "cut_route"))
    steps = []
    for label, pat in (("pixfix_grid_snap", r"grid-size 2|grid snap"),
                       ("chroma_key_cut", r"chroma"),
                       ("despill_choke", r"despill|choke"),
                       ("binary_alpha_threshold", r"binary alpha"),
                       ("trim", r"trim"), ("quantize", r"quantize(?!.*no-quantize)")):
        if re.search(pat, text, re.I):
            steps.append({"step": label, "lossy": True, "detail": "inferred from cut_route text"})
    return steps

def enrich_entry(entry):
    """Fill hash/size/pivot/collision/quality from the diffuse on disk."""
    base = entry.pop("_base_dir", ".")
    missing = []
    path = os.path.join(base, entry["files"]["diffuse"]) if entry["files"]["diffuse"] else None
    if path and os.path.exists(path):
        rgba = load_rgba(path)
        entry["size_px"] = [int(rgba.shape[1]), int(rgba.shape[0])]
        entry["hash"]["sha256"] = sha256_file(path)
        entry["hash"]["pixel_sha256"] = pixel_hash(rgba)
        if not entry["pivot"]:
            entry["pivot"] = {"x": rgba.shape[1] // 2, "y": rgba.shape[0] - 1,
                              "anchor": "bottom_front_footprint",
                              "note": "derived: bottom-centre (team manifest had no pivot)"}
            missing.append("pivot (derived bottom-centre)")
        if not entry["collision"]:
            entry["collision"] = derive_collision(
                rgba, (entry["pivot"]["x"], entry["pivot"]["y"]))
        nrm = emi = None
        for kind in ("normal", "emissive"):
            p = os.path.join(base, entry["files"][kind]) if entry["files"][kind] else None
            if p and os.path.exists(p):
                if kind == "normal": nrm = load_rgba(p)
                else: emi = load_rgba(p)
            elif entry["files"][kind]:
                missing.append(f"{kind}_file_missing_on_disk")
        entry["quality"] = quality_checks(rgba, entry["key_colour"]["hex"], nrm, emi)
        entry["consistency"] = {
            "light_direction": entry["light_direction"],
            "projection": "2:1 dimetric isometric",
            "palette_semantics_px": entry["quality"]["palette_semantic_px"],
            "ground_shadow_baked": entry["ground_shadow_baked"],
            "fringe_zero": entry["quality"]["fringe_zero"],
        }
    else:
        missing.append("diffuse_file_missing_on_disk")
        entry["quality"] = {"pass": False, "reason": "diffuse missing"}
    for field, val in (("key_colour.hex", entry["key_colour"]["hex"]),
                       ("cut_route", entry["cut_route"]),
                       ("source.prompt", entry["source"]["prompt"]),
                       ("source.source_file", entry["source"]["source_file"]),
                       ("hash.source_sha256", entry["hash"]["source_sha256"])):
        if not val:
            missing.append(field)
    entry["quality"]["missing_fields"] = missing
    return entry

def merge_manifests(paths):
    """Merge team manifests (any format) -> unified entries + merge report.
    Duplicate (name,variant): richest entry wins, others listed."""
    entries, report = {}, {"inputs": [], "skipped": [], "duplicate_entries": []}
    for path in paths:
        team = os.path.basename(os.path.dirname(os.path.abspath(path))) or "root"
        try:
            data = json.load(open(path))
        except Exception as e:
            report["skipped"].append({"path": path, "reason": f"unreadable: {e}"})
            continue
        assets = data if isinstance(data, list) else \
            (data.get("assets") or data.get("files")) if isinstance(data, dict) else None
        if assets is None:
            report["skipped"].append({"path": path, "team": team,
                                      "reason": "no assets list/dict (test/tool manifest)"})
            continue
        if isinstance(assets, dict):
            raws = []
            for nm, v in assets.items():
                v = dict(v); v.setdefault("name", nm)
                files = v.get("files") or []
                for f in files:
                    if f.endswith("_n.png"): v.setdefault("normal_file", f)
                    elif f.endswith("_e.png"): v.setdefault("emissive_file", f)
                    elif f == nm + ".png": v.setdefault("file", f)
                v.setdefault("variant", data.get("variant", "day"))
                raws.append(v)
        else:
            raws = assets
        # team-level defaults (key colour / cut route / pipeline) inherit
        defaults = {k: data[k] for k in ("key_colour", "key_color", "key", "key_hex",
                                          "cutout", "pipeline", "variant", "pivot")
                    if isinstance(data, dict) and k in data}
        report["inputs"].append({"path": path, "team": team, "entries": len(raws)})
        for raw in raws:
            if isinstance(raw, dict):
                raw = {**defaults, **raw}
            e = normalise_entry(raw, team, os.path.dirname(os.path.abspath(path)))
            key = (e["name"], e["variant"])
            richness = sum(1 for v in json.dumps(e, default=str).split("null") ) \
                + len(json.dumps(e, default=str))
            if key in entries:
                report["duplicate_entries"].append(
                    {"name": e["name"], "variant": e["variant"], "team": team,
                     "from": os.path.basename(path)})
                if richness <= entries[key][0]:
                    continue
            entries[key] = (richness, e)
    merged = [enrich_entry(e) for _, e in sorted(entries.values(),
                                                 key=lambda t: (t[1]["name"], t[1]["variant"]))]
    return merged, report

def duplicate_hash_groups(entries, extra_files=()):
    """Groups sharing file sha256 or pixel sha256 (canonical-copy rule)."""
    groups = {}
    for e in entries:
        for kind in ("sha256", "pixel_sha256"):
            h = e["hash"].get(kind)
            if h:
                groups.setdefault((kind, h), []).append(f"{e['name']}:{e['variant']}")
    for label, path in extra_files:
        if os.path.exists(path):
            groups.setdefault(("sha256", sha256_file(path)), []).append(label)
            groups.setdefault(("pixel_sha256", pixel_hash(load_rgba(path))), []).append(label)
    return [{"kind": k, "hash": h, "members": sorted(set(m))}
            for (k, h), m in sorted(groups.items()) if len(set(m)) > 1]

# ------------------------------------------------------------- generate ----
def make_entry(parent, variant, diffuse, normal, emissive, pivot, out_dir,
               transform, params, lossy, extra=None, normal_mode="transform"):
    name = parent["name"]
    stem = f"{name}__{variant}"
    files = {"diffuse": stem + ".png",
             "normal": stem + "_n.png" if normal is not None else None,
             "emissive": stem + "_e.png" if emissive is not None else None}
    save_rgba(diffuse, os.path.join(out_dir, files["diffuse"]))
    if normal is not None:
        if normal_mode == "regen" and os.path.exists(NORMAL_TOOL):
            subprocess.run([NORMAL_TOOL, "--force", "-o",
                            os.path.join(out_dir, files["normal"]),
                            os.path.join(out_dir, files["diffuse"])],
                           check=True, capture_output=True)
            normal = load_rgba(os.path.join(out_dir, files["normal"]))
            normal = normalise_emissive(normal, diffuse[..., 3])
            save_rgba(normal, os.path.join(out_dir, files["normal"]))
        else:
            save_rgba(normal, os.path.join(out_dir, files["normal"]))
    if emissive is not None:
        emissive = normalise_emissive(emissive, diffuse[..., 3])
        save_rgba(emissive, os.path.join(out_dir, files["emissive"]))
    e = json.loads(json.dumps(parent))  # deep copy
    e.update({"variant": variant, "files": files,
              "size_px": [int(diffuse.shape[1]), int(diffuse.shape[0])],
              "pivot": {"x": int(pivot[0]), "y": int(pivot[1]),
                        "anchor": "bottom_front_footprint", "note": None},
              "collision": derive_collision(diffuse, pivot),
              "lossy_steps": (parent.get("lossy_steps") or []) + lossy,
              "provenance": {"parent": f"{name}:{parent['variant']}",
                             "transform": transform, "params": params,
                             "seed": seed_for(name, variant, transform),
                             "normal_route": normal_mode,
                             "emissive_route": "transformed from source emissive, "
                                               "alpha normalised to diffuse"}})
    e["hash"] = {"sha256": sha256_file(os.path.join(out_dir, files["diffuse"])),
                 "pixel_sha256": pixel_hash(diffuse),
                 "source_sha256": parent["hash"].get("sha256")}
    e["quality"] = quality_checks(diffuse, parent["key_colour"]["hex"], normal, emissive)
    e["quality"]["missing_fields"] = parent.get("quality", {}).get("missing_fields", [])
    e["consistency"] = {"light_direction": parent["light_direction"],
                        "projection": "2:1 dimetric isometric",
                        "palette_semantics_px": e["quality"]["palette_semantic_px"],
                        "ground_shadow_baked": False,
                        "fringe_zero": e["quality"]["fringe_zero"]}
    if extra:
        e.update(extra)
    return e

CLUSTERABLE = ("tree", "bush", "tuft", "rock", "rubble", "well", "lamp",
               "banner", "grave", "spear", "reed", "wheat", "flower")
RUNNABLE = ("fence", "wall", "terrace")

def generate_pack(entries, src_dir, out_dir, normal_mode="transform"):
    os.makedirs(out_dir, exist_ok=True)
    out_entries, sheet_rows = [], []
    for parent in entries:
        name = parent["name"]
        dpath = os.path.join(src_dir, parent["files"]["diffuse"] or "")
        if not os.path.exists(dpath):
            continue
        diffuse = load_rgba(dpath)
        diffuse, cleaned = clean_interior_key(diffuse, parent["key_colour"]["hex"])
        if cleaned:
            print(f"  interior key cleanup {name}: {cleaned}px", flush=True)
        def _load(kind):
            p = os.path.join(src_dir, parent["files"][kind] or "")
            return load_rgba(p) if parent["files"][kind] and os.path.exists(p) else None
        normal, emissive = _load("normal"), _load("emissive")
        if emissive is not None:
            emissive = normalise_emissive(emissive, diffuse[..., 3])
        pivot = (parent["pivot"]["x"], parent["pivot"]["y"])
        w = diffuse.shape[1]
        row = [("base", diffuse)]
        # flip
        e = make_entry(parent, "flip", flip(diffuse),
                       flip_normal(normal) if normal is not None else None,
                       flip(emissive) if emissive is not None else None,
                       (w - 1 - pivot[0], pivot[1]), out_dir, "flip_h", {},
                       [{"step": "mirror", "lossy": False}], normal_mode=normal_mode)
        out_entries.append(e); row.append(("flip", flip(diffuse)))
        # palette
        pal = auto_palette_params(diffuse)
        if pal:
            d2, st = palette_swap(diffuse, *pal)
            e2 = palette_swap(emissive, *pal)[0] if emissive is not None else None
            e = make_entry(parent, "palette", d2, normal, e2, pivot, out_dir,
                           "palette_swap_hue_isolated", st,
                           [{"step": "hue_swap", "lossy": True,
                             "detail": "original colours replaced in band; "
                                       "protected semantics byte-identical"}],
                           normal_mode=normal_mode)
            e["quality"]["palette_protection"] = st
            e["quality"]["pass"] = bool(e["quality"]["pass"]
                                        and st["protected_changed_px"] == 0)
            out_entries.append(e); row.append(("palette", d2))
        # integer downscale
        d3 = scale_int(diffuse, -2)
        e = make_entry(parent, "scale_down2", d3,
                       scale_int(normal, -2) if normal is not None else None,
                       scale_int(emissive, -2) if emissive is not None else None,
                       (pivot[0] // 2, pivot[1] // 2), out_dir, "scale_integer",
                       {"factor": -2},
                       [{"step": "integer_downscale_2", "lossy": True,
                         "detail": "area average + alpha threshold 128"}],
                       normal_mode=normal_mode)
        out_entries.append(e); row.append(("scale/2", d3))
        # cluster
        if any(k in name for k in CLUSTERABLE):
            cd, cn, ce, org, placements = cluster_variant(
                diffuse, normal, emissive, pivot, name, pal=pal)
            e = make_entry(parent, "cluster", cd, cn, ce, org, out_dir,
                           "cluster_arrangement", {"placements": placements},
                           [{"step": "composite_copies", "lossy": True,
                             "detail": "occluded pixels of rear copies lost"}],
                           extra={"cluster_placements": placements},
                           normal_mode=normal_mode)
            out_entries.append(e); row.append(("cluster", cd))
        # fence/wall run+corner+end
        if any(k in name for k in RUNNABLE):
            pieces, meta = run_pieces(diffuse, normal, emissive, pivot)
            for role in ("run", "corner", "end"):
                (pd, pn, pe), org = pieces[role]
                e = make_entry(parent, f"fence_{role}", pd, pn, pe, org, out_dir,
                               f"tiling_{role}", meta[role],
                               [{"step": "composite_copies", "lossy": True,
                                 "detail": "join overlap occludes rear piece"}]
                               if role != "end" else [],
                               extra={"tiling": meta[role],
                                      "collision": meta[role]["collision"]},
                               normal_mode=normal_mode)
                out_entries.append(e)
                if role in ("run", "corner"):
                    row.append((role, pd))
        sheet_rows.append((name, row))
        print("variant pack:", name, flush=True)
    # ground transition masks (+ internal composite proof on flat materials)
    masks, diamond = ground_masks(seed=seed_for("west_ground", "transition"))
    mask_entries = []
    for mname, marr in masks.items():
        save_rgba(marr, os.path.join(out_dir, f"ground_transition_{mname}.png"))
        mask_entries.append({"name": "west_ground_transition", "variant": mname,
                             "file": f"ground_transition_{mname}.png",
                             "size_px": [512, 256], "pivot": {"x": 256, "y": 128,
                             "anchor": "diamond_centre"},
                             "hash": {"sha256": sha256_file(os.path.join(
                                 out_dir, f"ground_transition_{mname}.png")),
                                 "pixel_sha256": pixel_hash(marr)},
                             "quality": {"binary_alpha": True,
                                         "mask_coverage_pct": round(
                                             100 * float((marr[..., 3] > 0).mean()), 2),
                                         "inside_diamond_only": bool(not np.any(
                                             (marr[..., 3] > 0) & ~diamond))},
                             "provenance": {"transform": "ground_transition_mask",
                                            "seed": seed_for("west_ground", "transition"),
                                            "params": {"band": 0.34}}})
    return out_entries, mask_entries, sheet_rows, masks

def contact_sheet(rows, masks, path, cell=300):
    cols = max(len(r) for _, r in rows)
    sheet = Image.new("RGB", (cols * cell, (len(rows) + 1) * (cell + 22)), (24, 26, 34))
    dr = ImageDraw.Draw(sheet)
    def paste(arr, cx, cy, label):
        im = Image.fromarray(arr.astype(np.uint8))
        im.thumbnail((cell - 12, cell - 12))
        bg = Image.new("RGBA", (cell - 12, cell - 12), (52, 58, 72, 255))
        bg.alpha_composite(im, ((bg.width - im.width) // 2, bg.height - im.height))
        sheet.paste(bg.convert("RGB"), (cx + 6, cy + 20))
        dr.text((cx + 8, cy + 5), label, fill=(255, 255, 255))
    for ri, (name, row) in enumerate(rows):
        for ci, (label, arr) in enumerate(row):
            paste(arr, ci * cell, ri * (cell + 22), f"{name} {label}")
    # mask row: composite proof, grass-green A / dirt-brown B (internal test)
    h, w = 256, 512
    _, diamond = ground_masks(seed=1)
    a = np.zeros((h, w, 4), np.uint8); a[diamond] = (86, 150, 62, 255)
    b = np.zeros((h, w, 4), np.uint8); b[diamond] = (140, 102, 66, 255)
    for ci, (mname, marr) in enumerate(list(masks.items())[:cols]):
        paste(ground_composite(a, b, marr), ci * cell, len(rows) * (cell + 22),
              f"ground {mname} (test mats)")
    sheet.save(path, compress_level=3)
    return path

# -------------------------------------------------------------- selftest ---
def self_test():
    rng = np.random.default_rng(7)
    img = np.zeros((64, 64, 4), np.uint8)
    img[8:56, 8:56] = (60, 160, 60, 255)          # foliage green (swappable)
    img[8:20, 8:20] = (245, 245, 250, 255)        # white crystal
    img[8:20, 44:56] = (110, 30, 170, 255)        # purple corruption
    img[44:56, 8:20] = (200, 30, 30, 255)         # red
    img[44:56, 44:56] = (25, 35, 95, 255)         # navy
    out, st = palette_swap(img, 120, 45, -50)
    assert st["protected_changed_px"] == 0, st
    assert st["pixels_moved"] > 0
    assert flip(img).shape == img.shape and np.array_equal(flip(flip(img)), img)
    assert scale_int(img, 2).shape == (128, 128, 4)
    assert scale_int(img, -2).shape == (32, 32, 4)
    try:
        scale_int(img, 0); raise AssertionError("non-integer/zero scale accepted")
    except ValueError:
        pass
    masks, diamond = ground_masks(seed=3)
    assert len(masks) == 8
    for m in masks.values():
        assert not np.any((m[..., 3] > 0) & ~diamond)
        cov = float((m[..., 3] > 0).mean())
        assert 0.01 < cov < 0.45, cov
        assert set(np.unique(m[..., 3])) <= {0, 255}
    m2, _ = ground_masks(seed=3)
    assert all(np.array_equal(masks[k], m2[k]) for k in masks), "masks not deterministic"
    c1 = cluster_variant(img, None, None, (32, 63), "test_tree")
    c2 = cluster_variant(img, None, None, (32, 63), "test_tree")
    assert pixel_hash(c1[0]) == pixel_hash(c2[0]), "cluster not deterministic"
    pieces, meta = run_pieces(img, None, None, (32, 63))
    assert meta["corner"]["collision"]["type"] == "polyline"
    q = quality_checks(img, "#FF00FF")
    assert q["binary_alpha"] and q["fringe_zero"]
    print("SELF-TEST PASS: palette protection, flip, integer scale, masks x8 "
          "deterministic, cluster deterministic, run/corner/end meta, fringe0")
    return True

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("cmd", choices=["all", "merge", "generate", "validate", "self-test"])
    ap.add_argument("--src", default=os.path.expanduser(
        "~/workspace/your_files/ch1-assets/batch10"))
    ap.add_argument("--manifests", nargs="*", default=None,
                    help="team manifest paths (default: src + sibling teams)")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(
        os.path.abspath(__file__)), "out"))
    ap.add_argument("--normal-mode", choices=["transform", "regen"], default="transform")
    a = ap.parse_args()
    if a.cmd == "self-test":
        self_test(); return
    self_test()
    paths = a.manifests
    if not paths:
        root = os.path.dirname(os.path.abspath(a.src))
        paths = sorted(os.path.join(root, d, f) for d in os.listdir(root)
                       if os.path.isdir(os.path.join(root, d))
                       for f in os.listdir(os.path.join(root, d))
                       if f.startswith("manifest") and f.endswith(".json"))
    merged, report = merge_manifests(paths)
    batch = [e for e in merged if e["team"] == os.path.basename(
        os.path.abspath(a.src)) and e["quality"].get("pass") is not None
        and e["files"]["diffuse"] and os.path.exists(
            os.path.join(a.src, e["files"]["diffuse"]))]
    os.makedirs(a.out, exist_ok=True)
    variants, mask_entries, rows, masks = [], [], [], {}
    if a.cmd in ("all", "generate"):
        variants, mask_entries, rows, masks = generate_pack(
            batch, a.src, a.out, a.normal_mode)
        contact_sheet(rows, masks, os.path.join(a.out, "contact_sheet_variations.png"))
    all_entries = merged + variants
    extra = [(f"file:{f}", os.path.join(a.src, f)) for f in os.listdir(a.src)
             if f.endswith(".png") and not f.startswith(("preview", "contact"))
             and "_magenta" not in f]
    dupes = duplicate_hash_groups(all_entries, extra)
    validation = {
        "schema_version": SCHEMA_VERSION,
        "merged_entries": len(merged), "batch_entries": len(batch),
        "variant_entries": len(variants), "ground_masks": len(mask_entries),
        "merge_report": report,
        "duplicate_hash_groups": dupes,
        "failures": [{"name": e["name"], "variant": e["variant"],
                      "quality": {k: e["quality"].get(k) for k in
                                  ("pass", "binary_alpha", "fringe_px",
                                   "interior_key_px", "normal_alpha_match",
                                   "emissive_alpha_within_diffuse",
                                   "missing_fields")}}
                     for e in all_entries if not e["quality"].get("pass")],
        "fringe_nonzero": [f"{e['name']}:{e['variant']}" for e in all_entries
                           if e["quality"].get("fringe_px") not in (0, None)],
        "interior_key_nonzero": [
            {"asset": f"{e['name']}:{e['variant']}",
             "px": e["quality"]["interior_key_px"]}
            for e in all_entries if e["quality"].get("interior_key_px")],
        "missing_source_prompt": [e["name"] for e in merged
                                  if not e["source"]["prompt"]],
    }
    json.dump({"schema_version": SCHEMA_VERSION, "variant_default": "day",
               "assets": all_entries, "ground_transition_masks": mask_entries},
              open(os.path.join(a.out, "manifest_unified.json"), "w"), indent=1)
    json.dump(validation, open(os.path.join(a.out, "validation_report.json"), "w"),
              indent=1)
    print(json.dumps({k: validation[k] for k in
                      ("merged_entries", "batch_entries", "variant_entries",
                       "ground_masks", "fringe_nonzero", "interior_key_nonzero")},
                     indent=1))
    print("duplicate groups:", json.dumps(dupes, indent=1))
    print("failures:", len(validation["failures"]),
          [f["name"] + ":" + f["variant"] for f in validation["failures"]])
    print("out:", a.out)

if __name__ == "__main__":
    main()
