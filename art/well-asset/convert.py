#!/usr/bin/env python3
"""Generated well (white bg) -> transparent game sprites + modular split."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

SRC = Path.home() / "workspace/imagine_media/media-generation-high-detail-isometric-pixel-ar-0-1de31881-fb22-4507-872d-8d29da480c26.webp"
OUT = Path(__file__).parent
GAME_H = 512

rgb = np.asarray(Image.open(SRC).convert("RGB")).astype(np.int16)
h, w, _ = rgb.shape
mn, mx = rgb.min(2), rgb.max(2)
R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]

cand = (mn > 230) & ((mx - mn) < 28)
lab, ncomp = ndimage.label(cand)
border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
sizes_c = ndimage.sum(cand, lab, range(1, ncomp + 1))
big = np.where(sizes_c > 150)[0] + 1  # enclosed white gaps too (no big white parts on well)
bg = np.isin(lab, np.concatenate([border[border > 0], big]))
fg = ~bg
fg = ndimage.binary_opening(fg, np.ones((3, 3)))
lab2, n = ndimage.label(fg)
sizes = ndimage.sum(fg, lab2, range(1, n + 1))
fg = np.isin(lab2, np.where(sizes > 200)[0] + 1)
fg_er = ndimage.binary_erosion(fg, np.ones((3, 3)), iterations=2)

def rgba(mask, src_rgb=None):
    a = np.where(mask, 255, 0).astype(np.uint8)
    return np.dstack([(rgb if src_rgb is None else src_rgb).astype(np.uint8), a])

full = rgba(fg_er)
ys, xs = np.where(fg_er)
x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
trim = full[y0:y1, x0:x1]
scale = GAME_H / trim.shape[0]

def resize(arr, s=scale):
    im = Image.fromarray(arr)
    return im.resize((round(arr.shape[1] * s), round(arr.shape[0] * s)), Image.LANCZOS)

sprite = resize(trim)
sprite.save(OUT / "well_full.png")
Image.fromarray(trim).save(OUT / "well_full_source.png")

bot = fg_er[y1 - 6:y1]
pivot_x = float(np.where(bot.any(0))[0].mean() - x0) * scale
pivot = (round(pivot_x), GAME_H - 1)

yy = np.arange(h)[:, None] * np.ones((1, w))
xx = np.ones((h, 1)) * np.arange(w)[None, :]
# well base curve: keep well above it, grass/path below/outside excluded
base_pts = [(0, 780), (330, 810), (450, 870), (480, 1150), (620, 1265),
            (960, 1258), (1110, 1170), (1150, 870), (1290, 830), (1600, 780)]
base_y = np.interp(np.arange(w), [p[0] for p in base_pts], [p[1] for p in base_pts])[None, :]
well_mask = fg_er & (yy < base_y)
# drop grass tufts/flowers detached at sides below roofline
well_mask &= ~((yy > 830) & (xx < 440) & (G > R + 15))
well_mask &= ~((yy > 830) & (xx > 1160) & (G > R + 15))
lab3, n3 = ndimage.label(well_mask)
sizes3 = ndimage.sum(well_mask, lab3, range(1, n3 + 1))
well_mask = np.isin(lab3, np.where(sizes3 > 500)[0] + 1)
well_sprite = resize(rgba(well_mask)[y0:y1, x0:x1])
well_sprite.save(OUT / "well_only.png")

# ground-only diamond; well footprint inpainted grass, cobble path kept
poly = Image.new("L", (w, h), 0)
ImageDraw.Draw(poly).polygon([(55, 1135), (800, 765), (1545, 1135), (800, 1535)], fill=255)
diamond = np.asarray(poly) > 0
g_mask = diamond & (fg_er | ndimage.binary_fill_holes(fg_er & (yy >= 700)))
g_mask = ndimage.binary_closing(g_mask, np.ones((9, 9))) & diamond
greenish = (G > R + 15) & (G > 70)
dark_edge = fg_er & (mn < 110) & (G > B - 45) & (yy > 1050)
stone = (np.abs(R - B) < 40) & (mn > 80) & (mx - mn < 65) & (yy > 950) & ((xx < 520) | (yy > 1240))
flower = (mn > 150) & (yy > 900)
keep_px = greenish | stone | flower
remove = g_mask & ~keep_px
remove |= g_mask & (yy < base_y - 10) & ~greenish
# blue well stones inside footprint
remove |= g_mask & (B > R + 12) & (yy < 1290) & (xx > 440) & (xx < 1170) & ~greenish
g_rgb = rgb.copy()
keep = g_mask & greenish & (G > 110)
_, idx = ndimage.distance_transform_edt(~keep, return_indices=True)
filled = g_rgb[idx[0], idx[1]]
rng = np.random.default_rng(7)
grass = g_rgb[keep]
by, bx = np.where(remove)
block_key = (by // 6) * 10000 + (bx // 6)
uniq, inv = np.unique(block_key, return_inverse=True)
jitter = grass[rng.integers(0, len(grass), size=len(uniq))][inv]
g_rgb[remove] = (0.85 * (0.35 * filled[remove] + 0.65 * jitter)).astype(np.int16)
g_blur = np.asarray(Image.fromarray(g_rgb.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.int16)
g_rgb[remove] = g_blur[remove]
ground_arr = rgba(g_mask, g_rgb)
gys, gxs = np.where(g_mask)
gx0, gx1, gy0, gy1 = gxs.min(), gxs.max() + 1, gys.min(), gys.max() + 1
ground_sprite = resize(ground_arr[gy0:gy1, gx0:gx1])
ground_sprite.save(OUT / "ground_patch.png")
g_pivot = (round((pivot_x / scale + x0 - gx0) * scale), ground_sprite.height - 1)
g_offset = (round((gx0 - x0) * scale), round((gy0 - y0) * scale))

def preview(name, bgc):
    im = Image.new("RGB", (sprite.width + 80, GAME_H + 80), bgc)
    im.paste(sprite, (40, 40), sprite)
    d = ImageDraw.Draw(im)
    px, py = 40 + pivot[0], 40 + pivot[1]
    d.line([(px - 14, py), (px + 14, py)], fill=(255, 60, 60), width=3)
    d.line([(px, py - 14), (px, py + 14)], fill=(255, 60, 60), width=3)
    im.save(OUT / name)

preview("preview_dark.png", (24, 28, 38))
preview("preview_light.png", (240, 242, 245))

W = sprite.width * 2 + ground_sprite.width + 160
im = Image.new("RGB", (W, GAME_H + 80), (24, 28, 38))
im.paste(ground_sprite, (40 + g_offset[0], 40 + g_offset[1]), ground_sprite)
im.paste(well_sprite, (40, 40), well_sprite)
im.paste(well_sprite, (sprite.width + 80, 40), well_sprite)
im.paste(ground_sprite, (sprite.width * 2 + 120, GAME_H + 40 - ground_sprite.height), ground_sprite)
im.save(OUT / "preview_modular.png")

manifest = {
    "source": str(SRC), "source_size": [w, h],
    "trim_box_original": [int(x0), int(y0), int(x1), int(y1)],
    "well_full.png": {"size": list(sprite.size), "pivot_px": list(pivot),
                      "footprint": "ground diamond, bottom tip = pivot"},
    "well_only.png": {"size": list(well_sprite.size), "pivot_px": list(pivot)},
    "ground_patch.png": {"size": list(ground_sprite.size), "pivot_px": list(g_pivot),
                         "offset_in_well_sprite_px": list(g_offset)},
    "scale_from_source": round(scale, 4),
}
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
