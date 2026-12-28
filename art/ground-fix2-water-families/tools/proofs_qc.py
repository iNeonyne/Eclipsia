#!/usr/bin/env python3
"""Proofs + maker QC for ground-fix2-water-families. Candidate only."""
import json, os
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.expanduser("~/workspace/Eclipsia/Assets/Resources/Production256/Ground")
W, H = 512, 256


def load(rel):
    return Image.open(os.path.join(ROOT, rel)).convert("RGBA")


def proj(name):
    return Image.open(os.path.join(PROJ, name + ".png")).convert("RGBA")


def field(tiles, cols, rows, bg=(38, 44, 40)):
    """Iso field: tile (i,j) offset (256(i-j), 128(i+j)); tiles fn(i,j)."""
    cw, ch = 256 * (cols + rows), 128 * (cols + rows)
    img = Image.new("RGBA", (cw, ch), bg + (255,))
    for j in range(rows):
        for i in range(cols):
            x = 256 * (i - j) + 256 * (rows - 1)
            y = 128 * (i + j)
            img.alpha_composite(tiles(i, j), (x, y))
    return img


def label(img, text):
    out = Image.new("RGB", (img.width, img.height + 26), (24, 24, 24))
    out.paste(img.convert("RGB"), (0, 26))
    ImageDraw.Draw(out).text((8, 6), text, fill=(255, 230, 150))
    return out


def stack(imgs):
    out = Image.new("RGB", (max(i.width for i in imgs),
                            sum(i.height for i in imgs)), (24, 24, 24))
    y = 0
    for i in imgs:
        out.paste(i, (0, y)); y += i.height
    return out


def contact(rels, cols, title):
    rows = (len(rels) + cols - 1) // cols
    sheet = Image.new("RGB", (W * cols, (H + 24) * rows), (30, 32, 30))
    d = ImageDraw.Draw(sheet)
    for k, rel in enumerate(rels):
        x, y = (k % cols) * W, (k // cols) * (H + 24)
        bg = Image.new("RGBA", (W, H), (86, 92, 88, 255))
        bg.alpha_composite(load(rel))
        sheet.paste(bg.convert("RGB"), (x, y + 24))
        d.text((x + 6, y + 6), os.path.basename(rel), fill=(255, 230, 150))
    return label(sheet, title)


def main():
    P = os.path.join(ROOT, "proofs"); os.makedirs(P, exist_ok=True)
    # --- before/after channel: silt banks + deep channel, same layout
    def channel(deep, silt, foam=None):
        def pick(i, j):
            if j == 0 or j == 3:
                return silt[(i + j) % len(silt)]
            return deep[i % len(deep)]
        img = field(pick, 6, 4)
        return img
    before = channel([proj("ground_water_deep_a"), proj("ground_water_deep_b")],
                     [proj("ground_silt_a"), proj("ground_silt_b")])
    after = channel([load(f"tiles/water/ground_water_deep_{v}.png") for v in "abc"],
                    [load(f"tiles/water/ground_silt_{v}.png") for v in "abc"])
    # foam decals on after channel edge row
    stack([label(before, "BEFORE channel (project tiles): full-length flow streaks"),
           label(after, "AFTER channel (fix2): broken short flow marks, quieter silt")
           ]).save(f"{P}/before-after-channel.png")
    # --- before/after marsh 3x3
    mb = field(lambda i, j: proj(f"ground_marsh_pool_{'ab'[(i+j)%2]}"), 3, 3)
    ma = field(lambda i, j: load(f"tiles/water/ground_marsh_pool_{'abc'[(i+2*j)%3]}.png"), 3, 3)
    stack([label(mb, "BEFORE marsh 3x3 (project a/b)"),
           label(ma, "AFTER marsh 3x3 (fix2 a/b/c, de-checkered)")]).save(
        f"{P}/before-after-marsh.png")
    # --- tessellation / edge check: mixed fields, count alpha holes inside
    checks = {}
    for name, fn in [
        ("water_deep", lambda i, j: load(f"tiles/water/ground_water_deep_{'abc'[(i+2*j)%3]}.png")),
        ("marsh", lambda i, j: load(f"tiles/water/ground_marsh_pool_{'abc'[(i+2*j)%3]}.png")),
        ("field_crop", lambda i, j: load("tiles/families/ground_field_a.png")),
        ("graves", lambda i, j: load(f"tiles/families/ground_graves_{'abc'[(i+j)%3]}.png")),
        ("cleansed", lambda i, j: load(f"tiles/families/ground_cleansed_{'abc'[(i+2*j)%3]}.png")),
        ("ford", lambda i, j: load(f"tiles/families/ground_ford_gravel_{'abc'[(i+j)%3]}.png")),
    ]:
        img = field(fn, 4, 4, bg=(255, 0, 255))
        a = np.array(img)
        # interior crop away from diamond silhouette
        crop = a[300:700, 500:1500]
        holes = int(((crop[:, :, 0] == 255) & (crop[:, :, 1] == 0)
                     & (crop[:, :, 2] == 255)).sum())
        checks[name] = {"tessellation_holes_interior": holes}
        label(img, f"tessellation 4x4 {name} (magenta = hole)").save(
            f"{P}/tessellation-{name}.png")
    # --- contact sheets
    water = [f"tiles/water/{n}" for n in sorted(os.listdir(f"{ROOT}/tiles/water"))]
    fam = [f"tiles/families/{n}" for n in sorted(os.listdir(f"{ROOT}/tiles/families"))]
    pieces = [f"tiles/pieces/{n}" for n in sorted(os.listdir(f"{ROOT}/tiles/pieces"))]
    decals = [f"tiles/decals/{n}" for n in sorted(os.listdir(f"{ROOT}/tiles/decals"))]
    contact(water, 3, "water rework (candidate)").save(f"{P}/contact-water.png")
    contact(fam, 3, "owed families: field/graves/shrine/ford/cleansed (candidate)").save(
        f"{P}/contact-families.png")
    contact(pieces + decals, 4, "crossing/millrace pieces + foam decals (candidate)").save(
        f"{P}/contact-pieces-decals.png")
    anim = ([f"tiles/anim/anim_water_deep_a_f{f}.png" for f in range(4)]
            + [f"tiles/anim/anim_water_shallow_a_f{f}.png" for f in range(4)]
            + [f"tiles/anim/anim_marsh_pool_a_f{f}.png" for f in range(4)]
            + [f"tiles/anim/decal_foam_edge_e_f{f}.png" for f in range(4)])
    contact(anim, 4, "flipbooks f0-f3: deep / shallow / marsh / foam_e").save(
        f"{P}/contact-anim.png")
    # animated GIF previews (channel strip, 160 ms/frame)
    frames = []
    for f in range(4):
        img = channel([load(f"tiles/anim/anim_water_deep_a_f{f}.png")],
                      [load("tiles/water/ground_silt_a.png"),
                       load("tiles/water/ground_silt_b.png")])
        frames.append(img.convert("RGB").resize((img.width // 2, img.height // 2),
                                                 Image.NEAREST))
    frames[0].save(f"{P}/anim-channel-preview.gif", save_all=True,
                   append_images=frames[1:], duration=160, loop=0)
    # grayscale + 50% of after channel
    g = after.convert("L").convert("RGB")
    half = after.convert("RGB").resize((after.width // 2, after.height // 2),
                                        Image.NEAREST)
    stack([label(g, "AFTER channel grayscale (value check)"),
           label(half, "AFTER channel 50% (phone-scale check)")]).save(
        f"{P}/after-channel-gray-50.png")

    # --- QC over manifest
    man = json.load(open(f"{ROOT}/manifest.json"))
    fails, warns = [], []
    ys, xs = np.mgrid[0:H, 0:W]
    u, v = (xs + 0.5 - 256) / 256, (ys + 0.5) / 128
    s, t = (u + v) / 2, (v - u) / 2
    diamond = (s >= 0) & (s < 1) & (t >= 0) & (t < 1)
    stats = {}
    for e in man["assets"]:
        px = np.array(load(e["path"]))
        if px.shape != (H, W, 4):
            fails.append(f"{e['name']}: size {px.shape}")
        alpha = px[:, :, 3]
        if set(np.unique(alpha)) - {0, 255}:
            fails.append(f"{e['name']}: non-hard alpha")
        opaque = alpha > 0
        if e["role"] in ("base", "piece", "anim") and not (opaque == diamond).all():
            fails.append(f"{e['name']}: diamond mask mismatch "
                         f"{int((opaque != diamond).sum())} px")
        if e["role"].endswith("decal") and (opaque & ~diamond).any():
            fails.append(f"{e['name']}: decal outside diamond")
        rgb = px[:, :, :3][opaque].astype(int)
        lum = 0.299 * rgb[:, 0] + 0.587 * rgb[:, 1] + 0.114 * rgb[:, 2]
        if lum.max() > 205:
            fails.append(f"{e['name']}: near-white lum {lum.max():.0f}")
        purple = ((rgb[:, 2] > rgb[:, 0] + 18) & (rgb[:, 0] > rgb[:, 1] + 12)).mean()
        red = ((rgb[:, 0] > rgb[:, 1] + 45) & (rgb[:, 0] > rgb[:, 2] + 45)).mean()
        if purple > 0.001:
            fails.append(f"{e['name']}: purple {purple:.3%}")
        if red > 0.001:
            fails.append(f"{e['name']}: red {red:.3%}")
        if e["mean_luminance"] > 125 and not e["role"].endswith("decal"):
            warns.append(f"{e['name']}: mean lum {e['mean_luminance']}")
        stats[e["name"]] = {"mean_lum": e["mean_luminance"],
                            "bright_gt150_pct": round(float((lum > 150).mean() * 100), 2)}
    # flow-line metric: longest bright run along a row, before vs after deep
    def longest_bright_run(img):
        px = np.array(img).astype(int)
        lum = 0.299 * px[:, :, 0] + 0.587 * px[:, :, 1] + 0.114 * px[:, :, 2]
        bright = (lum > 118) & (px[:, :, 3] > 0)
        best = 0
        for row in bright:
            run = 0
            for b in row:
                run = run + 1 if b else 0
                best = max(best, run)
        return best
    flow = {"before_deep_a_longest_bright_row_run_px":
            longest_bright_run(proj("ground_water_deep_a")),
            "after_deep_a_longest_bright_row_run_px":
            longest_bright_run(load("tiles/water/ground_water_deep_a.png")),
            "before_shallow_a_mean_lum": None, "after_shallow_a_mean_lum":
            stats["ground_water_shallow_a"]["mean_lum"],
            "before_silt_a_mean_lum": None,
            "after_silt_a_mean_lum": stats["ground_silt_a"]["mean_lum"]}
    for key, name in [("before_shallow_a_mean_lum", "ground_water_shallow_a"),
                      ("before_silt_a_mean_lum", "ground_silt_a")]:
        px = np.array(proj(name)).astype(int)
        op = px[:, :, 3] > 0
        lum = (0.299 * px[:, :, 0] + 0.587 * px[:, :, 1]
               + 0.114 * px[:, :, 2])[op]
        flow[key] = round(float(lum.mean()), 1)
    qc = {"status": "candidate", "final": 0, "assets": len(man["assets"]),
          "fails": fails, "warns": warns, "tessellation": checks,
          "flow_metrics": flow, "per_tile": stats}
    json.dump(qc, open(f"{ROOT}/qc-results.json", "w"), indent=1)
    print(json.dumps({"fails": fails, "warns": warns, "tessellation": checks,
                      "flow": flow}, indent=1))


if __name__ == "__main__":
    main()
