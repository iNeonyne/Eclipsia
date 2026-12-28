#!/usr/bin/env python3
"""Generated tree (white bg) -> transparent game sprites + modular split.
No pipeline/QC: white removal, defringe, trim, tree/ground split, previews."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

SRC = Path.home() / "workspace/imagine_media/media-generation-make-a-new-original-game-tree-0-87d5b43c-f5a2-4d08-b6f9-7db1e948c609.webp"
OUT = Path(__file__).parent
GAME_H = 640          # sprite height px in game
SPLIT_Y = 1075        # original-image y where ground patch begins
GROUND_TOP = 1040     # ground sprite crop top (includes grass tufts)

rgb = np.asarray(Image.open(SRC).convert("RGB")).astype(np.int16)
h, w, _ = rgb.shape
mn, mx = rgb.min(2), rgb.max(2)

# --- background: near-white, low saturation, connected to border ---
cand = (mn > 230) & ((mx - mn) < 28)
lab, ncomp = ndimage.label(cand)
border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
sizes_c = ndimage.sum(cand, lab, range(1, ncomp + 1))
# border-connected bg + enclosed white gaps (>100px); small white flowers kept
big = np.where(sizes_c > 100)[0] + 1
bg = np.isin(lab, np.union1d(border[border > 0], big))
fg = ~bg
# drop tiny specks, fill tiny holes
fg = ndimage.binary_opening(fg, np.ones((3, 3)))
lab2, n = ndimage.label(fg)
sizes = ndimage.sum(fg, lab2, range(1, n + 1))
fg = np.isin(lab2, np.where(sizes > 200)[0] + 1)
# defringe: erode 2px at full res removes white-blended rim (dark outline survives)
fg_er = ndimage.binary_erosion(fg, np.ones((3, 3)), iterations=2)

def rgba(mask):
    a = np.where(mask, 255, 0).astype(np.uint8)
    return np.dstack([rgb.astype(np.uint8), a])

full = rgba(fg_er)

# --- trim ---
ys, xs = np.where(fg_er)
x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
trim = full[y0:y1, x0:x1]
scale = GAME_H / trim.shape[0]

def resize(arr, s=scale):
    im = Image.fromarray(arr)
    return im.resize((round(arr.shape[1] * s), round(arr.shape[0] * s)), Image.LANCZOS)

sprite = resize(trim)
sprite.save(OUT / "tree_full.png")
Image.fromarray(trim).save(OUT / "tree_full_source.png")

# pivot: bottom tip of ground diamond (centroid x of lowest rows), in game-sprite px
bot = fg_er[y1 - 6:y1]
pivot_x = float(np.where(bot.any(0))[0].mean() - x0) * scale
pivot = (round(pivot_x), GAME_H - 1)

# --- modular split ---
R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
brown = (R > G + 12) & (R > B + 28) & (R > 55) & fg_er   # trunk/roots/branches
yy = np.arange(h)[:, None]

# tree-only: everything above split + brown roots below it (dilated to keep outline)
roots = ndimage.binary_dilation(brown, np.ones((5, 5))) & fg_er & ~( (G > R + 25) & (G > 90) )
tree_mask = fg_er & ((yy < SPLIT_Y) | roots)
# drop floating stones/flowers below split: keep trunk component + anything above split
lab3, n3 = ndimage.label(tree_mask)
trunk_lab = lab3[900, 850]
keep_labs = [trunk_lab]
for i in range(1, n3 + 1):
    ys_i = np.where(lab3 == i)[0]
    if len(ys_i) and ys_i.min() < SPLIT_Y - 40:
        keep_labs.append(i)
tree_mask = np.isin(lab3, keep_labs)
tree_arr = rgba(tree_mask)[y0:y1, x0:x1]
tree_sprite = resize(tree_arr)
tree_sprite.save(OUT / "tree_only.png")

# ground-only: iso diamond patch; trunk/roots removed + bright-grass inpaint
from PIL import ImageDraw as _ID
poly = Image.new("L", (w, h), 0)
_ID.Draw(poly).polygon([(345, 1310), (800, 1085), (1255, 1310), (820, 1487)], fill=255)
diamond = np.asarray(poly) > 0
greenish = (G > R + 15) & (G > 70)
g_mask = diamond & (fg_er | ndimage.binary_fill_holes(fg_er & (yy >= GROUND_TOP)))
g_mask |= fg_er & greenish & (yy >= GROUND_TOP) & ndimage.binary_dilation(diamond, np.ones((25, 25)))
g_mask = ndimage.binary_closing(g_mask, np.ones((9, 9))) & (yy >= GROUND_TOP)
remove = g_mask & ~greenish & ~((np.abs(R - B) < 45) & (mn > 95) & (mx - mn < 70))  # keep stones/flowers
remove |= ndimage.binary_dilation(brown, np.ones((9, 9))) & g_mask
g_rgb = rgb.copy()
keep = g_mask & greenish & (G > 110)          # bright grass only as fill source
_, idx = ndimage.distance_transform_edt(~keep, return_indices=True)
filled = g_rgb[idx[0], idx[1]]
rng = np.random.default_rng(7)
grass = g_rgb[keep]
# clustered jitter: sample in 6px blocks for leaf-cluster texture
by, bx = np.where(remove)
block_key = (by // 6) * 10000 + (bx // 6)
uniq, inv = np.unique(block_key, return_inverse=True)
jitter = grass[rng.integers(0, len(grass), size=len(uniq))][inv]
g_rgb[remove] = (0.35 * filled[remove] + 0.65 * jitter).astype(np.int16)
# soften fill boundary
g_img = Image.fromarray(g_rgb.astype(np.uint8)).filter(__import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(1.2))
g_rgb2 = np.asarray(g_img).astype(np.int16)
g_rgb[remove] = g_rgb2[remove]
g_alpha = np.where(g_mask, 255, 0).astype(np.uint8)
ground_arr = np.dstack([g_rgb.astype(np.uint8), g_alpha])
gys, gxs = np.where(g_mask)
gx0, gx1, gy0, gy1 = gxs.min(), gxs.max() + 1, gys.min(), gys.max() + 1
ground_crop = ground_arr[gy0:gy1, gx0:gx1]
ground_sprite = resize(ground_crop)
ground_sprite.save(OUT / "ground_patch.png")
# ground pivot (same world point, ground-sprite coords)
g_pivot = (round((pivot_x / scale + x0 - gx0) * scale), ground_sprite.height - 1)
# tree placement offset so tree+ground recompose: ground top-left rel. to tree sprite
g_offset = (round((gx0 - x0) * scale), round((gy0 - y0) * scale))

# --- previews ---
def preview(name, bgc):
    W, H = sprite.width + 80, GAME_H + 80
    im = Image.new("RGB", (W, H), bgc)
    im.paste(sprite, (40, 40), sprite)
    d = ImageDraw.Draw(im)
    px, py = 40 + pivot[0], 40 + pivot[1]
    d.line([(px - 14, py), (px + 14, py)], fill=(255, 60, 60), width=3)
    d.line([(px, py - 14), (px, py + 14)], fill=(255, 60, 60), width=3)
    im.save(OUT / name)

preview("preview_dark.png", (24, 28, 38))
preview("preview_light.png", (240, 242, 245))

# modular preview: ground + tree recomposed, and parts side by side
W = sprite.width * 2 + ground_sprite.width + 160
im = Image.new("RGB", (W, GAME_H + 80), (24, 28, 38))
im.paste(ground_sprite, (40 + g_offset[0], 40 + g_offset[1]), ground_sprite)
im.paste(tree_sprite, (40, 40), tree_sprite)
im.paste(tree_sprite, (sprite.width + 80, 40), tree_sprite)
im.paste(ground_sprite, (sprite.width * 2 + 120, GAME_H + 40 - ground_sprite.height), ground_sprite)
im.save(OUT / "preview_modular.png")

manifest = {
    "source": str(SRC), "source_size": [w, h],
    "trim_box_original": [int(x0), int(y0), int(x1), int(y1)],
    "tree_full.png": {"size": list(sprite.size), "pivot_px": list(pivot),
                      "footprint": "ground diamond, bottom tip = pivot"},
    "tree_only.png": {"size": list(tree_sprite.size), "pivot_px": list(pivot)},
    "ground_patch.png": {"size": list(ground_sprite.size), "pivot_px": list(g_pivot),
                         "offset_in_tree_sprite_px": list(g_offset)},
    "scale_from_source": round(scale, 4),
}
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
