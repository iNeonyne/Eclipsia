#!/usr/bin/env python3
"""Maker B: extract wagon/pool/crystal from approved concept sheet B +
new dead-tree/grave concept -> transparent HD sprites, metadata, preview."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
from scipy import ndimage

OUT = os.path.expanduser("~/workspace/your_files/ch1-hd-team/maker-b")
SHEET_B = os.path.expanduser("~/workspace/your_files/ch1-final-10-v2/concepts/concept-sheet-b-tree-wagon-pool-crystal-tiles.webp")
DEAD = os.path.join(OUT, "concepts/media-generation-hd-detailed-pixel-art-game-ass-0-6533c32f-1c90-4a9d-8996-b230bd5faa3c.webp")

# name, source, x0f, x1f, target_h, label, world_note
PICKS = [
    ("war_wagon", SHEET_B, 0.218, 0.420, 512, "War Wagon", "broken supply/war wagon, navy tarp"),
    ("corruption_pool_thorns", SHEET_B, 0.410, 0.620, 384, "Corruption Pool + Thorns", "flat ground hazard; height capped, width is footprint"),
    ("white_crystal_cluster", SHEET_B, 0.615, 0.782, 512, "White Crystal Cluster", "white crystals only, sparkles removed"),
    ("dead_tree_grave_set", DEAD, 0.0, 1.0, 512, "Dead Tree / Grave Set", "new concept, same style refs"),
]

def bg_alpha(img):
    a = np.asarray(img).astype(np.int16)
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    ref = np.median(border, axis=0)
    dist = np.sqrt(((a - ref) ** 2).sum(axis=2))
    cand = dist < 12
    lab, _ = ndimage.label(cand)
    border_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border_labels))
    return np.where(bg, 0, 255).astype(np.uint8)

def extract(src, x0f, x1f):
    img = Image.open(src).convert("RGB")
    W, H = img.size
    crop = img.crop((int(W * x0f), 0, int(W * x1f), H))
    alpha = bg_alpha(crop)
    rgba = np.dstack([np.asarray(crop), alpha])
    lab, n = ndimage.label(alpha > 0)
    sizes = ndimage.sum(alpha > 0, lab, range(1, n + 1))
    keep = [int(sizes.argmax()) + 1] if x1f in (0.782, 0.420) else [i + 1 for i, s in enumerate(sizes) if s > 600]
    mask = np.isin(lab, keep)
    rgba[~mask, 3] = 0
    ys, xs = np.where(mask)
    pad = 6
    y0, y1 = max(0, ys.min() - pad), min(H, ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(crop.size[0], xs.max() + pad + 1)
    return Image.fromarray(rgba[y0:y1, x0:x1], "RGBA")

sprites, meta = [], []
for name, src, x0f, x1f, th, label, note in PICKS:
    sp = extract(src, x0f, x1f)
    if name == "dead_tree_grave_set":  # lift slightly to match approved refs' value range
        rgb = ImageEnhance.Brightness(sp.convert("RGB")).enhance(1.10)
        rgb = ImageEnhance.Color(rgb).enhance(1.05)
        sp = rgb.convert("RGBA"); sp.putalpha(extract(src, x0f, x1f).split()[3])
    w = round(sp.size[0] * th / sp.size[1])
    sp = sp.resize((w, th), Image.NEAREST)
    sp.save(os.path.join(OUT, name + ".png"))
    sprites.append((label, sp))
    meta.append({
        "name": name, "file": name + ".png", "label": label,
        "size_px": list(sp.size), "ppu": 128,
        "pivot_foot": [0.5, 0.02],
        "world_height_units": round(th / 128, 3),
        "world_width_units": round(w / 128, 3),
        "filter": "point/nearest, no compression",
        "source": ("approved concept sheet B (ch1-final-10-v2/concepts), extracted"
                   if src == SHEET_B else "new concept in maker-b/concepts, style refs 03_ancient_tree + 01_sanctuary_shrine, extracted"),
        "note": note,
        "status": "final-candidate pending Neonyne verdict; not integrated, not Final Assets Space",
    })
    print(name, sp.size)

cell_w, cell_h = 620, 620
sheet = Image.new("RGB", (cell_w * 4, cell_h * 2), (26, 27, 34))
d = ImageDraw.Draw(sheet)
d.rectangle([0, cell_h, cell_w * 4, cell_h * 2], fill=(238, 236, 230))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
for row in range(2):
    for i, (label, sp) in enumerate(sprites):
        s = sp.copy(); s.thumbnail((cell_w - 50, cell_h - 110), Image.NEAREST)
        x = i * cell_w + (cell_w - s.size[0]) // 2
        y = row * cell_h + 25 + (cell_h - 110 - s.size[1])
        sheet.paste(s, (x, y), s)
        col = (240, 230, 200) if row == 0 else (40, 36, 30)
        tw = d.textlength(label, font=font)
        d.text((i * cell_w + (cell_w - tw) / 2, row * cell_h + cell_h - 62), label, font=font, fill=col)
sheet.save(os.path.join(OUT, "preview_dark_light.png"))
with open(os.path.join(OUT, "metadata.json"), "w") as f:
    json.dump({"ppu": 128, "pivot": "foot centre (0.5, 0.02)", "assets": meta}, f, indent=2)
print("preview", sheet.size)
