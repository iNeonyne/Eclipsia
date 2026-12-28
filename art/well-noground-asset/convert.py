#!/usr/bin/env python3
"""Generated well-no-ground (white bg) -> transparent well-only game sprite."""
import json, shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

SRC = Path.home() / "workspace/imagine_media/media-generation-high-detail-isometric-pixel-ar-0-a58b54f0-49eb-4d0f-93e4-7e918a8ca015.webp"
OUT = Path(__file__).parent
GAME = Path.home() / "workspace/Eclipsia-Godot/assets/world/west/props/west_well.png"
GAME_H = 512

rgb = np.asarray(Image.open(SRC).convert("RGB")).astype(np.int16)
h, w, _ = rgb.shape
mn, mx = rgb.min(2), rgb.max(2)
cand = (mn > 230) & ((mx - mn) < 28)
lab, _ = ndimage.label(cand)
border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
bg = np.isin(lab, border[border > 0])
fg = ndimage.binary_opening(~bg, np.ones((3, 3)))
lab2, n = ndimage.label(fg)
sizes = ndimage.sum(fg, lab2, range(1, n + 1))
fg = np.isin(lab2, np.where(sizes > 200)[0] + 1)
fg = ndimage.binary_erosion(fg, np.ones((3, 3)), iterations=2)

full = np.dstack([rgb.astype(np.uint8), np.where(fg, 255, 0).astype(np.uint8)])
ys, xs = np.where(fg)
x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
trim = full[y0:y1, x0:x1]
scale = GAME_H / trim.shape[0]
sprite = Image.fromarray(trim).resize(
    (round(trim.shape[1] * scale), GAME_H), Image.LANCZOS)
sprite.save(OUT / "well_noground.png")
Image.fromarray(trim).save(OUT / "well_noground_source.png")
GAME.parent.mkdir(parents=True, exist_ok=True)
sprite.save(GAME)

bot = fg[y1 - 8:y1]
pivot = (round(float(np.where(bot.any(0))[0].mean() - x0) * scale), GAME_H - 1)

for name, bgc in [("preview_dark.png", (24, 28, 38)), ("preview_light.png", (240, 242, 245))]:
    im = Image.new("RGB", (sprite.width + 80, GAME_H + 80), bgc)
    im.paste(sprite, (40, 40), sprite)
    d = ImageDraw.Draw(im)
    px, py = 40 + pivot[0], 40 + pivot[1]
    d.line([(px - 14, py), (px + 14, py)], fill=(255, 60, 60), width=3)
    d.line([(px, py - 14), (px, py + 14)], fill=(255, 60, 60), width=3)
    im.save(OUT / name)

manifest = {
    "source": str(SRC), "source_size": [w, h],
    "trim_box_original": [int(x0), int(y0), int(x1), int(y1)],
    "west_well.png": {"size": list(sprite.size), "pivot_px": list(pivot),
                      "ground": "none - well only",
                      "project_path": "assets/world/west/props/west_well.png"},
    "scale_from_source": round(scale, 4),
}
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
