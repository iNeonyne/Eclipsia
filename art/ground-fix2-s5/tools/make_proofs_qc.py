#!/usr/bin/env python3
"""Proof sheets + measured QC for S5 candidate art. Mock assemblies are
labelled MOCK -- they are not in-engine screenshots."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.expanduser("~/workspace/your_files/ground-fix2-s5")
TILES = os.path.join(ROOT, "tiles"); PROOFS = os.path.join(ROOT, "proofs")
GROUND = os.path.expanduser("~/workspace/Eclipsia/Assets/Resources/Production256/Ground")
os.makedirs(PROOFS, exist_ok=True)

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def tile(name): return Image.open(os.path.join(TILES, name + ".png")).convert("RGBA")
def base(name): return Image.open(os.path.join(GROUND, name + ".png")).convert("RGBA")

REP = ["cliff_strata_west_a", "cliff_strata_marble_a", "skirt_grass_s_a",
       "skirt_grass_w_a", "skirt_marble_s_a", "skirt_marble_cracked_sw_a",
       "trim_grass_n_a", "trim_marble_ne_a", "decal_contact_ao_s_a",
       "decal_contact_ao_n_a", "stair_tread_west_a", "stair_riser_west_a",
       "decal_foundation_edge_s_a", "decal_foundation_corner_sw_a",
       "decal_threshold_stone_s_a", "decal_wallfoot_s_a",
       "decal_contact_shadow_actor_a", "decal_contact_shadow_large_a"]

def contact(bg, label, fname):
    cols, tw, th = 3, 512, 256
    rows = (len(REP) + cols - 1) // cols
    img = Image.new("RGB", (cols * tw, rows * (th + 34) + 44), bg)
    d = ImageDraw.Draw(img)
    fg = (20, 20, 20) if bg == (255, 255, 255) else (235, 235, 235)
    d.text((14, 10), label, fill=fg, font=font(24))
    # ground underlay for transparent decals: alternating grass/cobble
    for i, name in enumerate(REP):
        cx, cy = (i % cols) * tw, 44 + (i // cols) * (th + 34)
        under = base("ground_grass_a" if i % 2 == 0 else "ground_cobble_a")
        img.paste(under, (cx, cy), under)
        t = tile(name); img.paste(t, (cx, cy), t)
        d.text((cx + 8, cy + th + 6), name, fill=fg, font=font(19))
    img.save(os.path.join(PROOFS, fname))

contact((255, 255, 255), "S5 candidate tiles on WHITE (grass/cobble underlay) - candidate, 0 final",
        "contact-white.png")
contact((24, 24, 28), "S5 candidate tiles on DARK (grass/cobble underlay) - candidate, 0 final",
        "contact-dark.png")

# ---- edge / assembly checks (MOCK, labelled) ----
# Terrace front: row of skirt_grass_s over cliff strata face over lower
# grass + foot AO row; trim_n back row; corner; stair run; foundation.
Wpx, Hpx = 2048, 1536
img = Image.new("RGB", (Wpx, Hpx), (28, 30, 28))
d = ImageDraw.Draw(img)
d.rectangle([0, 0, Wpx, 52], fill=(12, 12, 12))
d.text((16, 12), "MOCK ASSEMBLY - NOT IN-ENGINE - edge/tessellation check only, candidate 0 final",
       fill=(255, 220, 120), font=font(26))

def paste(im, x, y): img.paste(im, (int(x), int(y)), im)

# A: terrace top row (grass) + skirt_s x4, cliff face band, foot AO + lower grass
d.text((16, 62), "A terrace front: skirt_grass_s x4 (a/b/a/b) + cliff_strata_west + decal_contact_ao_n foot row",
       fill=(235, 235, 235), font=font(22))
for i in range(4):
    x, y = 16 + i * 256, 300 - i * 128
    paste(base("ground_grass_a"), x, y)
    paste(tile("skirt_grass_s_a" if i % 2 == 0 else "skirt_grass_s_b"), x, y)
face = tile("cliff_strata_west_a").resize((2048, 300), Image.NEAREST)
# shade like SE cliff tint (0.58,0.50,0.48)
arr = np.asarray(face).astype(float); arr[..., 0] *= 0.58; arr[..., 1] *= 0.50; arr[..., 2] *= 0.48
img.paste(Image.fromarray(arr.astype(np.uint8)), (16, 470))
for i in range(4):
    x, y = 16 + i * 256, 770 - i * 128
    paste(base("ground_grass_a"), x, y)
    paste(tile("decal_contact_ao_n_a" if i % 2 == 0 else "decal_contact_ao_n_b"), x, y)

# B: back coping trim row + corner pieces
d.text((16, 880), "B back coping: trim_marble_n x2 + trim_marble_ne corner + skirt_marble_cracked_sw corner",
       fill=(235, 235, 235), font=font(22))
for i, nm in enumerate(["trim_marble_n_a", "trim_marble_n_a",
                        "trim_marble_ne_a", "skirt_marble_cracked_sw_a"]):
    x = 16 + i * 512
    paste(base("ground_marble_a" if i < 3 else "ground_marble_cracked_a"), x, 916)
    paste(tile(nm), x, 916)

# C: stair run mock (tread/riser strips) + foundation/threshold + shadow row
d.text((16, 1196), "C stair tread/riser strips | foundation+threshold on cobble | contact shadow on grass/dirt/cobble/corrupted",
       fill=(235, 235, 235), font=font(22))
for i in range(5):
    y = 1232 + i * 56
    paste(tile("stair_riser_west_a").crop((0, 190, 512, 256)).resize((512, 26), Image.NEAREST), 16, y + 30)
    paste(tile("stair_tread_west_a").crop((0, 120, 512, 256)).resize((512, 30), Image.NEAREST), 16, y)
paste(base("ground_cobble_a"), 560, 1232); paste(tile("decal_foundation_corner_sw_a"), 560, 1232)
paste(base("ground_cobble_a"), 560, 1280 + 208 - 256 + 48)
paste(base("ground_packed_a"), 1088, 1232); paste(tile("decal_threshold_stone_s_a"), 1088, 1232)
for i, g in enumerate(["ground_grass_a", "ground_dirt_a", "ground_cobble_a", "ground_corrupted_a"]):
    x = 1616
    y = 1232 + (i % 2) * 140
    if i >= 2: x = 1616  # stack 2x2 small
    small_g = base(g).resize((256, 128), Image.NEAREST)
    small_s = tile("decal_contact_shadow_actor_a").resize((256, 128), Image.NEAREST)
    paste(small_g, 1616 + (i % 2) * 208, 1232 + (i // 2) * 140)
    paste(small_s, 1616 + (i % 2) * 208, 1232 + (i // 2) * 140)
    # foot anchor cross at shadow centre
    cx, cy = 1616 + (i % 2) * 208 + 128, 1232 + (i // 2) * 140 + 66
    d.line([cx - 10, cy, cx + 10, cy], fill=(255, 80, 80), width=2)
    d.line([cx, cy - 10, cx, cy + 10], fill=(255, 80, 80), width=2)
img.save(os.path.join(PROOFS, "edge-check-mock.png"))
img.resize((Wpx // 2, Hpx // 2), Image.LANCZOS).save(os.path.join(PROOFS, "edge-check-mock-50pct.png"))
img.convert("L").convert("RGB").save(os.path.join(PROOFS, "edge-check-mock-grayscale.png"))

# ---- measured QC ----
qc = {"tiles": {}, "checks": {}}
names = sorted(f[:-4] for f in os.listdir(TILES) if f.endswith(".png"))
for name in names:
    im = tile(name); a = np.asarray(im).astype(int)
    alpha = a[..., 3]; opaque = alpha > 10
    rgb = a[..., :3][opaque]
    # forbidden hues: magenta/purple-dominant outside corrupted lip, pure red
    purple = int(((rgb[:, 2] > rgb[:, 0] + 18) & (rgb[:, 2] > rgb[:, 1] + 18)).sum()) if len(rgb) else 0
    qc["tiles"][name] = {
        "size": list(im.size),
        "alpha_coverage_pct": round(100 * opaque.mean(), 1),
        "max_alpha": int(alpha.max()),
        "mean_rgb_opaque": [round(float(rgb[:, i].mean()), 1) for i in range(3)] if len(rgb) else None,
        "purple_dominant_px": purple,
        "colours": int(len(np.unique(rgb.reshape(-1, 3), axis=0))) if len(rgb) else 0,
    }
# seamless wrap: cliff strata left/right + top/bottom edge diff
for name in ["cliff_strata_west_a", "cliff_strata_west_b", "cliff_strata_marble_a"]:
    a = np.asarray(tile(name)).astype(int)
    qc["checks"][name + "_wrap_lr_meanabs"] = round(float(np.abs(a[:, 0, :3] - a[:, -1, :3]).mean()), 2)
    qc["checks"][name + "_wrap_tb_meanabs"] = round(float(np.abs(a[0, :, :3] - a[-1, :, :3]).mean()), 2)
# skirt row continuity: right edge strip vs left edge strip of same tile
for name in ["skirt_grass_s_a", "skirt_marble_s_a", "trim_marble_n_a"]:
    a = np.asarray(tile(name)).astype(int)
    qc["checks"][name + "_edge_lr_meanabs"] = round(
        float(np.abs(a[:, :6, :3] - a[:, -6:, :3]).mean()), 2)
# contact shadow: max alpha + centre of mass vs foot anchor (256,132)
for name in ["decal_contact_shadow_actor_a", "decal_contact_shadow_small_a",
             "decal_contact_shadow_large_a"]:
    a = np.asarray(tile(name))[..., 3].astype(float)
    ys, xs = np.mgrid[0:256, 0:512]
    qc["checks"][name] = {
        "max_alpha": int(a.max()),
        "alpha_centroid": [round(float((a * xs).sum() / a.sum()), 1),
                           round(float((a * ys).sum() / a.sum()), 1)],
        "foot_anchor": [256, 132]}
qc["checks"]["tile_count"] = len(names)
qc["checks"]["all_512x256"] = all(qc["tiles"][n]["size"] == [512, 256] for n in names)
with open(os.path.join(ROOT, "qc.json"), "w") as f:
    json.dump(qc, f, indent=1)
print(json.dumps(qc["checks"], indent=1))
bad = [n for n in names if qc["tiles"][n]["purple_dominant_px"] > 400
       and "corrupted" not in n]
print("purple-heavy (non-corrupted):", bad)
print("proofs:", os.listdir(PROOFS))

for name in ["cliff_strata_west_a", "cliff_strata_marble_a", "stair_tread_west_a"]:
    t = tile(name)
    im2 = Image.new("RGB", (1024, 512), (24, 24, 28))
    for i in range(2):
        for j in range(2):
            im2.paste(t, (i * 512, j * 256), t)
    im2.save(os.path.join(PROOFS, f"tile2x2-{name}.png"))
