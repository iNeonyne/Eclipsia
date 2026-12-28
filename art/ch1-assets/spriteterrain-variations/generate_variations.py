#!/usr/bin/env python3
"""Eclipsia SpriteTerrain tile variations (candidate, pending independent QC).

Sources: ../ground/west_ground_*_full.png (512x256 full-bleed seamless).
Method: SpriteTerrain's documented half-shift cosine seamless algorithm
(reimplemented here; the tool CLI itself was not executed), plus toroidal
rolls / flips / rot180 (seam-preserving), worn/dry/mossy alternate sources,
periodic-noise hybrid patch blends, hue-safe HSV value/saturation grades
(no hue shift: purple corruption and white sanctuary semantics preserved),
a seamlessified zoom crop, a fine 2x2 mosaic, and periodic mottling.
No PixelLab, no publish, no game-code edits.
"""
import hashlib, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "ground")
W, H = 512, 256

# material -> (primary, alternate/worn, [extra sources with tiling class])
MATERIALS = {
    "warm_cracked":    ("warm_cracked", "warm_cracked_worn", []),
    "cracked":         ("cracked_marble", "cracked_marble_worn", []),
    "dirt_a":          ("dirt_dark", "dirt_dark_worn", []),
    "dirt_b":          ("dirt_mid", "dirt_mid_worn", []),
    "dirt_c":          ("dirt_light", "dirt_light_worn", []),
    "grass":           ("grass", "grass_worn",
                        [("grass_dry", "field"), ("grass_dry_worn", "field")]),
    "grass_edge":      ("grass_edge", "grass_edge_worn", []),
    "stone_path":      ("stone_path", "stone_path_worn",
                        [("stone_path_mossy", "field"), ("stone_path_mossy_worn", "field")]),
    "sanctuary":       ("sanctuary", "sanctuary_worn",
                        [("sanctuary_apron", "feature_non_tiling")]),
    "boss_floor":      ("boss_floor", "boss_floor_worn",
                        [("boss_floor_arena", "feature_non_tiling")]),
    "corruption":      ("corruption", "corruption_worn",
                        [("corruption_rim", "transition")]),
    "cliff":           ("cliff", "cliff_worn", []),
    "plaza":           ("plaza", "plaza_worn",
                        [("plaza_mossy", "field"), ("plaza_mossy_worn", "field")]),
    "corruption_deep": ("corruption_deep", "corruption_deep_worn", []),
    "road_worn":       ("road_worn", "road_worn_worn", []),
    "ash":             ("ash", "ash_worn", []),
}

def load(name):
    p = os.path.join(SRC, f"west_ground_{name}_full.png")
    im = Image.open(p).convert("RGB")
    assert im.size == (W, H), (p, im.size)
    return np.asarray(im).astype(np.float32), os.path.basename(p)

def roll(a, dx, dy):
    return np.roll(a, shift=(dy, dx), axis=(0, 1))

def quiet_roll(a, nominal_dx, nominal_dy, search=56):
    """Toroidal offset crop whose new edges fall on quiet rows/columns
    (avoids cutting a slab joint at the tile edge; continuity is exact
    either way because the source is toroidal-seamless)."""
    colpair = np.abs(a - np.roll(a, 1, axis=1)).mean(axis=(0, 2))  # pair (x-1,x)
    rowpair = np.abs(a - np.roll(a, 1, axis=0)).mean(axis=(1, 2))  # pair (y-1,y)
    def best(nominal, pair, n):
        cands = [(nominal + d) % n for d in range(-search, search + 1)]
        return min(cands, key=lambda v: pair[(n - v) % n] / max(pair.mean(), 1e-9)
                   + 0.001 * abs(((v - nominal + n // 2) % n) - n // 2))
    dx, dy = best(nominal_dx, colpair, W), best(nominal_dy, rowpair, H)
    return roll(a, dx, dy), dx, dy

def seamlessify_cosine(a):
    """SpriteTerrain half-shift cosine: blend the 4 half-shifted copies with
    cosine weights (0 at edges, 1 at centre) so opposite edges become
    originally-adjacent columns/rows -> seamless on both axes."""
    x = np.arange(W); y = np.arange(H)
    wx = (0.5 - 0.5 * np.cos(2 * np.pi * x / W))[None, :, None]
    wy = (0.5 - 0.5 * np.cos(2 * np.pi * y / H))[:, None, None]
    return (a * wx * wy
            + roll(a, W // 2, 0) * (1 - wx) * wy
            + roll(a, 0, H // 2) * wx * (1 - wy)
            + roll(a, W // 2, H // 2) * (1 - wx) * (1 - wy))

def periodic_noise(seed, fx=(1, 2, 3), fy=(1, 2)):
    """Smooth perfectly-periodic value noise in [0,1] (integer frequencies)."""
    rng = np.random.default_rng(seed)
    x = np.arange(W)[None, :] / W; y = np.arange(H)[:, None] / H
    n = np.zeros((H, W))
    for i in fx:
        for j in fy:
            ph = rng.uniform(0, 2 * np.pi)
            n += np.sin(2 * np.pi * (i * x + j * y) + ph) / (i + j)
    n -= n.min(); n /= (n.max() + 1e-9)
    return n[:, :, None].astype(np.float32)

def smoothstep(t):
    return t * t * (3 - 2 * t)

def grade_hsv(a, v_scale=1.0, s_scale=1.0, contrast=1.0):
    """Hue-safe grade: scale saturation/value in HSV only, hue untouched."""
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("HSV")
    h, s, v = [np.asarray(c).astype(np.float32) for c in im.split()]
    s = np.clip(s * s_scale, 0, 255)
    v = np.clip((v - 127.5) * contrast + 127.5, 0, 255)
    v = np.clip(v * v_scale, 0, 255)
    out = Image.merge("HSV", [Image.fromarray(c.astype(np.uint8)) for c in (h, s, v)])
    return np.asarray(out.convert("RGB")).astype(np.float32)

def seam_metrics(a):
    sx = np.abs(a[:, 0] - a[:, -1]).mean()
    sy = np.abs(a[0, :] - a[-1, :]).mean()
    ix = np.abs(np.diff(a, axis=1)).mean()
    iy = np.abs(np.diff(a, axis=0)).mean()
    return {
        "seam_x_mean_abs": round(float(sx), 3),
        "seam_y_mean_abs": round(float(sy), 3),
        "interior_x_mean_abs": round(float(ix), 3),
        "interior_y_mean_abs": round(float(iy), 3),
        "seam_x_ratio": round(float(sx / max(ix, 1e-9)), 3),
        "seam_y_ratio": round(float(sy / max(iy, 1e-9)), 3),
        # same PASS rule as ground REPORT_GROUND.md
        "seam_pass": bool(sx <= max(14, 2 * ix) and sy <= max(14, 2 * iy)),
    }

def variants_for(mat, base, alt, seed0):
    """22 uniform field variants: (suffix, array, transform description)."""
    n1 = periodic_noise(seed0 + 1)
    n2 = periodic_noise(seed0 + 2, fx=(2, 3, 5), fy=(1, 3))
    mask = 0.10 + 0.80 * smoothstep(n1)         # hybrid patch blend 10-90%
    mask_inv = 0.10 + 0.80 * smoothstep(1 - n2)
    # zoom crop: toroidal 320x160 window, upscale, cosine-seamlessify;
    # search crop origin for quiet tile edges
    best_zoom, best_score = None, 1e18
    for oy in range(24, 73, 12):
        for ox in range(64, 129, 16):
            zsrc = roll(base, ox, oy)[:160, :320]
            z = np.asarray(Image.fromarray(np.clip(zsrc, 0, 255).astype(np.uint8))
                           .resize((W, H), Image.LANCZOS)).astype(np.float32)
            z = seamlessify_cosine(z)
            m = seam_metrics(z)
            score = m["seam_x_ratio"] + m["seam_y_ratio"]
            if score < best_score:
                best_zoom, best_score = z, score
    zoom = best_zoom
    off = [quiet_roll(base, dx, dy) for dx, dy in
           [(128, 64), (192, 96), (384, 32), (64, 192)]]
    alt_off = quiet_roll(alt, 160, 80)
    hyb_base = quiet_roll(base, 256, 128)[0]
    hyb_alt = quiet_roll(alt, 64, 160)[0]
    mottle_src = quiet_roll(alt, 224, 112)[0]
    # fine mosaic: base at half size tiled 2x2 (seamless, finer pattern)
    small = np.asarray(Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
                       .resize((W // 2, H // 2), Image.LANCZOS)).astype(np.float32)
    mosaic = np.tile(small, (2, 2, 1))
    return [
        ("base",          base,                        "seamless base (source as-is, seam-verified)"),
        ("flip_h",        base[:, ::-1],               "horizontal flip"),
        ("rot180",        base[::-1, ::-1],            "rotate 180"),
        ("flip_v",        base[::-1, :],               "vertical flip"),
        ("offset_a",      off[0][0],                   f"toroidal offset crop roll({off[0][1]},{off[0][2]}) quiet-edge"),
        ("offset_b",      off[1][0],                   f"toroidal offset crop roll({off[1][1]},{off[1][2]}) quiet-edge"),
        ("offset_c",      off[2][0],                   f"toroidal offset crop roll({off[2][1]},{off[2][2]}) quiet-edge"),
        ("offset_d",      off[3][0],                   f"toroidal offset crop roll({off[3][1]},{off[3][2]}) quiet-edge"),
        ("alt",           alt,                         "alternate/worn source, seam-verified"),
        ("alt_flip",      alt[:, ::-1],                "alternate source horizontal flip"),
        ("alt_rot180",    alt[::-1, ::-1],             "alternate source rotate 180"),
        ("alt_offset",    alt_off[0],                  f"alternate source toroidal offset roll({alt_off[1]},{alt_off[2]}) quiet-edge"),
        ("hybrid_patch",  base * (1 - mask) + alt * mask,
                                                       "periodic-noise patch blend base/alternate"),
        ("hybrid_patch_inv", hyb_base * (1 - mask_inv) + hyb_alt * mask_inv,
                                                       "inverse periodic-noise patch blend, offset sources"),
        ("grade_light",   grade_hsv(base, v_scale=1.07, s_scale=0.96),
                                                       "hue-safe grade: value +7%, saturation -4%"),
        ("grade_dark",    grade_hsv(base, v_scale=0.92, s_scale=1.04),
                                                       "hue-safe grade: value -8%, saturation +4%"),
        ("grade_rich",    grade_hsv(base, v_scale=0.96, s_scale=1.16, contrast=1.10),
                                                       "hue-safe grade: saturation +16%, contrast +10%, value -4%"),
        ("grade_muted",   grade_hsv(base, v_scale=1.03, s_scale=0.82, contrast=0.96),
                                                       "hue-safe grade: saturation -18%, value +3%, contrast -4%"),
        ("zoom_in",       zoom,                        "320x160 toroidal crop upscaled, half-shift cosine seamlessified"),
        ("fine_mosaic",   mosaic,                      "half-size base tiled 2x2 (finer repeat)"),
        ("mottle_a",     np.clip(base * (0.90 + 0.20 * n1), 0, 255),
                                                       "periodic low-frequency value mottle +/-10%"),
        ("mottle_b",     np.clip(mottle_src * (0.88 + 0.24 * n2), 0, 255),
                                                       "alternate quiet offset + periodic value mottle +/-12%"),
    ]

def main():
    entries, counts = [], {}
    thumbs = {}   # mat -> [(label, PIL thumb)]
    for mi, (mat, (primary, alternate, extras)) in enumerate(MATERIALS.items()):
        base, base_file = load(primary)
        alt, alt_file = load(alternate)
        vs = variants_for(mat, base, alt, seed0=1000 * (mi + 1))
        # extra dry/mossy/rim/feature sources where they exist
        for ei, (ename, tclass) in enumerate(extras):
            earr, efile = load(ename)
            vs.append((f"extra_{ename.split('_')[-1]}", earr,
                       f"extra source {efile} ({tclass})"))
            qarr, qdx, qdy = quiet_roll(earr, 176, 88)
            vs.append((f"extra_{ename.split('_')[-1]}_offset", qarr,
                       f"extra source {efile} toroidal offset roll({qdx},{qdy}) quiet-edge ({tclass})"))
        counts[mat] = len(vs)
        thumbs[mat] = []
        for vi, (suffix, arr, desc) in enumerate(vs, start=1):
            arr8 = np.clip(arr, 0, 255).astype(np.uint8)
            fname = f"{mat}_v{vi:02d}_{suffix}.png"
            path = os.path.join(HERE, fname)
            Image.fromarray(arr8).save(path)
            sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
            tclass = "field"
            if "feature_non_tiling" in desc: tclass = "feature_non_tiling"
            elif "(transition)" in desc: tclass = "transition"
            entries.append({
                "file": fname, "material": mat, "index": vi, "variant": suffix,
                "transform": desc, "tiling_class": tclass,
                "size": [W, H], "pivot": [256, 128], "variant_day": "day",
                "sources": [base_file, alt_file],
                "mean_abs_diff_vs_base": round(float(np.abs(arr - base).mean()), 3),
                **seam_metrics(arr.astype(np.float32)),
                "sha256": sha, "status": "candidate_pending_independent_qc",
            })
            thumbs[mat].append((f"v{vi:02d} {suffix}",
                                Image.fromarray(arr8).resize((128, 64), Image.LANCZOS)))
        print(mat, len(vs))

    # contact sheet: one row per material
    label_w, tw, th, pad = 150, 128, 64, 6
    cols = max(len(v) for v in thumbs.values())
    sheet = Image.new("RGB", (label_w + cols * (tw + pad) + pad,
                              len(MATERIALS) * (th + 22 + pad) + pad), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)
    except Exception:
        font = small = ImageFont.load_default()
    for ri, mat in enumerate(MATERIALS):
        y = pad + ri * (th + 22 + pad)
        d.text((8, y + th // 2 - 8), mat, fill=(235, 235, 235), font=font)
        for ci, (label, thumb) in enumerate(thumbs[mat]):
            x = label_w + ci * (tw + pad)
            sheet.paste(thumb, (x, y))
            d.text((x + 2, y + th + 4), label, fill=(200, 200, 200), font=small)
    sheet.save(os.path.join(HERE, "contact_sheet.png"))

    field = [e for e in entries if e["tiling_class"] == "field"]
    manifest = {
        "task": "SpriteTerrain tile variations, 16 materials",
        "status": "candidate_pending_independent_qc",
        "method": ("SpriteTerrain documented half-shift cosine seamless algorithm "
                   "reimplemented in generate_variations.py (tool CLI not executed); "
                   "toroidal rolls/flips/rot180; worn/dry/mossy alternate sources; "
                   "periodic-noise hybrid patch blends; hue-safe HSV value/saturation "
                   "grades (no hue shift); seamlessified zoom crop; fine mosaic; mottling"),
        "source_dir": "../ground (west_ground_*_full.png, 512x256)",
        "size": [W, H], "pivot": [256, 128],
        "counts_per_material": counts,
        "total_variants": len(entries),
        "field_variants": len(field),
        "field_seam_pass": sum(1 for e in field if e["seam_pass"]),
        "seam_pass_rule": "seam mean abs diff <= max(14, 2x interior adjacent diff), both axes",
        "contact_sheet": "contact_sheet.png",
        "entries": entries,
    }
    with open(os.path.join(HERE, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    print("TOTAL", len(entries), "field", len(field),
          "field seam pass", manifest["field_seam_pass"])

if __name__ == "__main__":
    main()
