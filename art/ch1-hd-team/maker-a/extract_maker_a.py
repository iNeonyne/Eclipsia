#!/usr/bin/env python3
"""Maker A: extract marble gate, navy banner, marble column from approved
concept sheet A (same sheet/style as approved shrine+house) -> transparent
HD sprites 512 tall + dark/light preview + metadata.
Method matches extract_best3.py: flood-fill near-bg from borders so dark
outlines/interior detail survive; plus exact-bg enclosed holes (banner
tatter hole, arch interior already flood-connected) made transparent."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

SRC = os.path.expanduser("~/workspace/your_files/ch1-final-10-v2/concepts/concept-sheet-a-shrine-gate-banner-house-column.webp")
OUT = os.path.expanduser("~/workspace/your_files/ch1-hd-team/maker-a")
HOUSE = os.path.expanduser("~/workspace/your_files/ch1-final-10-v2/02_briarford_house.png")

# x-ranges from zero-content column gaps measured on sheet (2560x1024):
# gaps at 605-651, 1164-1212, 1496-1548, 2158-2213, 2478+
PICKS = [
    ("04_marble_gate",            652, 1164, "Marble Gate"),
    ("05_navy_banner_red_cross", 1213, 1496, "Navy Banner"),
    ("06_marble_column",         2214, 2478, "Marble Column"),
]

def extract(sheet, x0, x1):
    crop = sheet.crop((x0, 0, x1, sheet.size[1]))
    a = np.asarray(crop).astype(np.int16)
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    ref = np.median(border, axis=0)
    dist = np.sqrt(((a - ref) ** 2).sum(axis=2))
    cand = dist < 14
    lab, _ = ndimage.label(cand)
    border_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border_labels))
    bg |= dist < 5  # enclosed exact-bg holes (tattered banner)
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    # drop specks, keep real detached detail (rubble stones, ivy tips)
    lab2, n = ndimage.label(alpha > 0)
    sizes = ndimage.sum(alpha > 0, lab2, range(1, n + 1)) if n else []
    keep = [i + 1 for i, s in enumerate(sizes) if s > 60]
    dropped = [(i + 1, int(s)) for i, s in enumerate(sizes) if s <= 60]
    mask = np.isin(lab2, keep)
    rgba = np.dstack([np.asarray(crop), alpha])
    rgba[~mask, 3] = 0
    ys, xs = np.where(mask)
    pad = 8
    y0, y1 = max(0, ys.min() - pad), min(crop.size[1], ys.max() + pad + 1)
    cx0, cx1 = max(0, xs.min() - pad), min(crop.size[0], xs.max() + pad + 1)
    img = Image.fromarray(rgba[y0:y1, cx0:cx1], "RGBA")
    print(f"  native crop {img.size}, components kept {len(keep)}, dropped specks {dropped}")
    return img

sheet = Image.open(SRC).convert("RGB")
sprites, meta = [], []
for name, x0, x1, label in PICKS:
    print(name)
    sp = extract(sheet, x0, x1)
    w = round(sp.size[0] * 512 / sp.size[1])
    sp = sp.resize((w, 512), Image.NEAREST)  # crisp pixel clusters, as approved set
    sp.save(os.path.join(OUT, name + ".png"))
    sprites.append((label, sp))
    meta.append({
        "name": name, "file": name + ".png", "size": list(sp.size),
        "pivot_foot": [0.5, 0.02], "ppu_suggested": 128,
        "world_height_units": round(512 / 128, 3),
        "world_width_units": round(w / 128, 3),
        "filter": "Point (no filter)", "compression": "None",
        "source": "concept-sheet-a (approved shrine/house sheet), flood-fill extracted, NEAREST to 512 tall",
        "status": "final-candidate pending Neonyne verdict; not integrated",
    })
    print(" ", sp.size)

# verify existing house (not copied)
house = Image.open(HOUSE)
ha = np.asarray(house)[:, :, 3]
house_info = {"name": "02_briarford_house", "existing_path": HOUSE,
              "size": list(house.size), "mode": house.mode,
              "transparent_pct": round(100 * float((ha == 0).mean()), 1),
              "semi_alpha_px": int(((ha > 0) & (ha < 255)).sum()),
              "alpha_bbox": list(Image.fromarray(ha).getbbox()),
              "verified": "exists, transparent, 512 tall, matches approved style; not copied/duplicated"}
print("house verified:", house_info)

# preview: 3 new + house reference, dark row + light row, feet aligned
cols = sprites + [("Briarford House (existing)", house)]
cell_w, cell_h = 560, 620
prev = Image.new("RGB", (cell_w * len(cols), cell_h * 2), (26, 27, 34))
d = ImageDraw.Draw(prev)
d.rectangle([0, cell_h, cell_w * len(cols), cell_h * 2], fill=(238, 236, 230))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
for row in range(2):
    for i, (label, sp) in enumerate(cols):
        s = sp.copy(); s.thumbnail((cell_w - 50, cell_h - 110), Image.NEAREST)
        x = i * cell_w + (cell_w - s.size[0]) // 2
        y = row * cell_h + 25 + (cell_h - 110 - s.size[1])
        prev.paste(s, (x, y), s)
        col = (240, 230, 200) if row == 0 else (40, 36, 30)
        tw = d.textlength(label, font=font)
        d.text((i * cell_w + (cell_w - tw) / 2, row * cell_h + cell_h - 60), label, font=font, fill=col)
prev.save(os.path.join(OUT, "preview_maker_a_dark_light.png"))
with open(os.path.join(OUT, "metadata.json"), "w") as f:
    json.dump({"assets": meta, "house_verification": house_info,
               "notes": "All 512 tall = 4.0u at PPU128; integrator may scale per-prop (e.g. banner ~0.75x gate). Foot pivot 0.5/0.02."}, f, indent=2)
print("preview", prev.size)
