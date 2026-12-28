#!/usr/bin/env python3
"""Elyra 16-dir stretch: 8 intermediate idle dirs -> 256x384 sprites,
intermediate atlas, combined 16-dir atlas+preview (existing 8 read-only),
separate white-crystal shard layers. Candidate only, QC-gated integration.
WNW = horizontal mirror of ENE (generated WNW duplicated NW; mirror of the
right back-profile is the true left back-profile intermediate)."""
import glob, os
import numpy as np
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
SRC = sorted(glob.glob(f"{OUT}/source/*2f22939c*.webp"))[0]  # corrected sheet
CORE = os.path.join(os.path.dirname(OUT), "elyra-8dir", "directions")
DIRS = ["sse", "ese", "ene", "nne", "nnw", "wnw", "wsw", "ssw"]
ORDER16 = ["s","sse","se","ese","e","ene","ne","nne",
           "n","nnw","nw","wnw","w","wsw","sw","ssw"]
CW, CH, BASE = 256, 384, 368

im = Image.open(SRC).convert("RGB"); W, H = im.size
arr = np.asarray(im).astype(np.int16)
r, g, b = arr[...,0], arr[...,1], arr[...,2]
key = (r>150)&(b>150)&(g<110)&((r-g)>90)
fringe = (~key)&(r>120)&(b>120)&((r-g)>60)&((b-g)>60)
arr[fringe,0] = g[fringe]+40; arr[fringe,2] = g[fringe]+40
sheet = Image.fromarray(np.dstack([arr.clip(0,255).astype(np.uint8),
                                   np.where(key,0,255).astype(np.uint8)]), "RGBA")

os.makedirs(f"{OUT}/directions", exist_ok=True)
os.makedirs(f"{OUT}/shards", exist_ok=True)
cells = {}
for i, d in enumerate(DIRS):
    cx, cy = (i%4)*(W//4), (i//4)*(H//2)
    cell = sheet.crop((cx, cy, cx+W//4, cy+H//2))
    fig = cell.crop(cell.getchannel("A").getbbox())
    s = min((CW-8)/fig.width, 350/fig.height)
    fig = fig.resize((round(fig.width*s), round(fig.height*s)), Image.LANCZOS)
    canvas = Image.new("RGBA", (CW, CH), (0,0,0,0))
    canvas.alpha_composite(fig, ((CW-fig.width)//2, BASE-fig.height))
    cells[d] = canvas
cells["wnw"] = cells["ene"].transpose(Image.FLIP_LEFT_RIGHT)  # see docstring
for d in DIRS:
    cells[d].save(f"{OUT}/directions/elyra_{d}.png")
    a = np.asarray(cells[d]); rgb = a[...,:3].astype(np.int16)
    mx, mn = rgb.max(2), rgb.min(2)
    mask = (a[...,3]>10)&(mn>185)&((mx-mn)<45)
    ys, _ = np.where(a[...,3]>10); top, fh = ys.min(), ys.max()-ys.min()
    mask[:top+int(fh*0.16), 90:166] = False  # keep white hair
    shards = np.zeros_like(a); shards[mask] = a[mask]
    Image.fromarray(shards).save(f"{OUT}/shards/elyra_{d}_shards.png")

def atlas(names, cols, path):
    rows = (len(names)+cols-1)//cols
    at = Image.new("RGBA", (CW*cols, CH*rows), (0,0,0,0))
    for i, d in enumerate(names):
        img = cells[d] if d in cells else Image.open(f"{CORE}/elyra_{d}.png")
        at.alpha_composite(img, ((i%cols)*CW, (i//cols)*CH))
    at.save(path); return at

atlas(DIRS, 4, f"{OUT}/elyra_intermediate8_atlas_256x384.png")
atlas(ORDER16, 4, f"{OUT}/elyra_16dir_atlas_256x384.png")

# labelled preview: dark top 2 rows, light bottom 2 rows, NEW = intermediate
prev = Image.new("RGB", (CW*4, CH*4), (24,22,34))
dr = ImageDraw.Draw(prev)
for i, d in enumerate(ORDER16):
    x, y = (i%4)*CW, (i//4)*CH
    if i >= 8: prev.paste((232,230,238), (x, y, x+CW, y+CH))
    img = cells[d] if d in cells else Image.open(f"{CORE}/elyra_{d}.png")
    prev.paste(img, (x, y), img)
    tag = d.upper() + (" *NEW" if d in cells else "")
    dr.text((x+10, y+8), tag, fill=(255,220,120) if i<8 else (60,40,90))
prev.save(f"{OUT}/elyra_16dir_preview.png")
for d in DIRS:
    print(d, cells[d].size, cells[d].getchannel("A").getbbox())
print("done")
