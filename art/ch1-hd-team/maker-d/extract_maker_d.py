#!/usr/bin/env python3
"""Maker D village props: extract 6 HD detailed pixel props from concept sheets.
Flood-fill near-background from borders -> transparent, keep components, resize
to proportional HD heights (tallest 512), PPU 128 metadata, dark+light preview."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

BASE = os.path.expanduser("~/workspace/your_files/ch1-hd-team/maker-d")
A = os.path.join(BASE, "concepts/media-generation-hd-detailed-pixel-art-game-ass-0-24a754ee-2e41-4478-9da4-bdca8d790ee2.webp")
B = os.path.join(BASE, "concepts/media-generation-hd-detailed-pixel-art-game-ass-0-1f6ceff6-1eb8-4790-85bd-34004060ae27.webp")
PPU = 128

# name, label, sheet, x0f, x1f, target_height_px, notes
PICKS = [
    ("01_briarford_signpost", "1 Signpost", A, 0.00, 0.275, 448, "oak post, carved boards, lantern, navy pennant red cross"),
    ("02_briarford_market_stall", "2 Market Stall", A, 0.285, 0.655, 512, "navy/cream awning, red cross valance, produce, barrel/crates"),
    ("03_briarford_fence_segment", "3 Fence Segment", A, 0.66, 1.00, 320, "split-rail + picket, briar roses, ivy"),
    ("04_briar_bush_grass_tuft", "4 Bush / Grass Tuft", B, 0.00, 0.325, 384, "briar bush, ferns, grass, white wildflowers"),
    ("05_battlefield_rubble_pile", "5 Rubble Pile", B, 0.33, 0.67, 320, "white marble column, red tiles, tiny purple corruption shard"),
    ("06_briarford_well", "6 Village Well", B, 0.675, 1.00, 512, "stone well, red tile roof, crank, bucket, lantern"),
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

def extract(sheet, x0f, x1f):
    img = Image.open(sheet).convert("RGB")
    W, H = img.size
    crop = img.crop((int(W*x0f), 0, int(W*x1f), H))
    alpha = bg_alpha(crop)
    rgba = np.dstack([np.asarray(crop), alpha])
    lab, n = ndimage.label(alpha > 0)
    if n:
        sizes = ndimage.sum(alpha > 0, lab, range(1, n+1))
        keep = [i+1 for i, s in enumerate(sizes) if s > 120]
        mask = np.isin(lab, keep)
        rgba[~mask, 3] = 0
    else:
        mask = alpha > 0
    ys, xs = np.where(mask)
    pad = 6
    y0, y1 = max(0, ys.min()-pad), min(H, ys.max()+pad+1)
    x0, x1 = max(0, xs.min()-pad), min(crop.size[0], xs.max()+pad+1)
    return Image.fromarray(rgba[y0:y1, x0:x1], "RGBA")

sprites, meta = [], []
for name, label, sheet, x0f, x1f, th, notes in PICKS:
    sp = extract(sheet, x0f, x1f)
    w = round(sp.size[0] * th / sp.size[1])
    sp = sp.resize((w, th), Image.NEAREST)
    sp.save(os.path.join(BASE, name + ".png"))
    sprites.append((label, sp))
    meta.append({
        "name": name, "file": name + ".png", "label": label,
        "size_px": list(sp.size), "ppu": PPU,
        "world_height_u": round(th / PPU, 3),
        "world_width_u": round(w / PPU, 3),
        "pivot": {"x": 0.5, "y": 0.0, "anchor": "bottom-centre foot/base"},
        "filter": "point/nearest", "compression": "none",
        "style": "HD detailed pixel, isometric dimetric, ch1-final-10-v2 approved family",
        "notes": notes, "status": "final-candidate pending Neonyne verdict, not integrated",
    })
    print(name, sp.size, "world_h", th/PPU)

# preview: 3 cols, dark section (2 rows) + light section (2 rows)
cell_w, cell_h = 560, 620
sheet = Image.new("RGB", (cell_w*3, cell_h*4), (26, 27, 34))
d = ImageDraw.Draw(sheet)
d.rectangle([0, cell_h*2, cell_w*3, cell_h*4], fill=(238, 236, 230))
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
except Exception:
    font = ImageFont.load_default()
for section in range(2):  # 0 dark, 1 light
    for i, (label, sp) in enumerate(sprites):
        col, row = i % 3, section*2 + i//3
        s = sp.copy(); s.thumbnail((cell_w-50, cell_h-110), Image.NEAREST)
        x = col*cell_w + (cell_w - s.size[0])//2
        y = row*cell_h + 25 + (cell_h - 110 - s.size[1])
        sheet.paste(s, (x, y), s)
        c = (240, 230, 200) if section == 0 else (40, 36, 30)
        tw = d.textlength(label, font=font)
        d.text((col*cell_w + (cell_w-tw)/2, row*cell_h + cell_h - 58), label, font=font, fill=c)
sheet.save(os.path.join(BASE, "maker-d-preview-dark-light.png"))
with open(os.path.join(BASE, "maker-d_manifest.json"), "w") as f:
    json.dump({"ppu": PPU, "props": meta}, f, indent=2)
print("preview", sheet.size)
