#!/usr/bin/env python3
"""Build transparent 512x768 master cells from generated Elyra sheets.
White background removed by border flood-fill (protects white hair/halo interior).
Candidate only."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from collections import deque
import os, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "elyra-8dir-fix-2026-12-29")
os.makedirs(os.path.join(OUT, "cells"), exist_ok=True)
os.makedirs(os.path.join(OUT, "prototype-cells"), exist_ok=True)

DIR_SRC = os.path.join(BASE, "media-generation-redraw-the-character-in-the-fi-0-08d347a6-d81c-4791-9539-0fbc87f8692c.webp")
PROTO_SRC = os.path.join(BASE, "media-generation-using-the-top-left-front-figur-0-c779f2a0-1a4f-4f8f-9772-a15e1342aab2.webp")
DIRS = ["1 FRONT", "2 FRONT-LEFT", "3 LEFT", "4 BACK-LEFT",
        "5 BACK", "6 BACK-RIGHT", "7 RIGHT", "8 FRONT-RIGHT"]
POSES = ["1 IDLE", "2 RUN", "3 DASH", "4 ATTACK"]

def remove_bg(im):
    """Alpha from border-connected near-white flood fill, feathered edge."""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    h, w, _ = a.shape
    near_white = (a.min(axis=2) > 235) & ((a.max(axis=2) - a.min(axis=2)) < 18)
    bg = np.zeros((h, w), bool)
    dq = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near_white[y, x] and not bg[y, x]:
                bg[y, x] = True; dq.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near_white[y, x] and not bg[y, x]:
                bg[y, x] = True; dq.append((y, x))
    while dq:
        y, x = dq.popleft()
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = y+dy, x+dx
            if 0 <= ny < h and 0 <= nx < w and near_white[ny, nx] and not bg[ny, nx]:
                bg[ny, nx] = True; dq.append((ny, nx))
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    # soften: pixels adjacent to bg with high luminance get partial alpha (fringe control)
    lum = a.mean(axis=2)
    edge = np.zeros_like(bg)
    edge[1:, :] |= bg[:-1, :]; edge[:-1, :] |= bg[1:, :]
    edge[:, 1:] |= bg[:, :-1]; edge[:, :-1] |= bg[:, 1:]
    fringe = edge & ~bg & (lum > 200)
    alpha[fringe] = 110
    rgb = np.asarray(im.convert("RGB")).copy()
    # Fill enclosed transparent holes ringed mostly by purple (white gaps baked
    # into cloak lining) with dark purple; genuine gaps between limbs stay clear.
    transp = alpha == 0
    seen = np.zeros_like(transp)
    for sy in range(h):
        for sx in range(w):
            if not transp[sy, sx] or seen[sy, sx]:
                continue
            comp, dq2 = [], deque([(sy, sx)]); seen[sy, sx] = True
            touches_border = False
            while dq2:
                y, x = dq2.popleft(); comp.append((y, x))
                if y in (0, h-1) or x in (0, w-1):
                    touches_border = True
                for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    ny, nx = y+dy, x+dx
                    if 0 <= ny < h and 0 <= nx < w and transp[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True; dq2.append((ny, nx))
            if touches_border or len(comp) > 4000:
                continue
            ring = []
            for y, x in comp:
                for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    ny, nx = y+dy, x+dx
                    if 0 <= ny < h and 0 <= nx < w and alpha[ny, nx] > 0:
                        ring.append(rgb[ny, nx].astype(int))
            if ring:
                ring = np.array(ring)
                purple = ((ring[:, 2] > ring[:, 0] + 20) & (ring[:, 2] > 60)).mean()
                if purple > 0.45:
                    for y, x in comp:
                        rgb[y, x] = (52, 14, 92); alpha[y, x] = 255
    # Recolour opaque near-white patches baked into cloak lining (below hair zone,
    # ringed by purple/black) to dark purple.
    white_op = (alpha > 0) & (rgb.min(axis=2) > 238) & \
               ((rgb.max(axis=2).astype(int) - rgb.min(axis=2).astype(int)) < 20)
    seen2 = np.zeros_like(white_op)
    for sy in range(h):
        for sx in range(w):
            if not white_op[sy, sx] or seen2[sy, sx]:
                continue
            comp, dq3 = [], deque([(sy, sx)]); seen2[sy, sx] = True
            while dq3:
                y, x = dq3.popleft(); comp.append((y, x))
                for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    ny, nx = y+dy, x+dx
                    if 0 <= ny < h and 0 <= nx < w and white_op[ny, nx] and not seen2[ny, nx]:
                        seen2[ny, nx] = True; dq3.append((ny, nx))
            if len(comp) > 6000 or np.mean([c[0] for c in comp]) < 0.35 * h:
                continue
            ring = []
            for y, x in comp:
                for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    ny, nx = y+dy, x+dx
                    if 0 <= ny < h and 0 <= nx < w and alpha[ny, nx] > 0 and not white_op[ny, nx]:
                        ring.append(rgb[ny, nx].astype(int))
            if ring:
                ring = np.array(ring)
                dark_purple = (((ring[:, 2] > ring[:, 0] + 15) & (ring[:, 2] > 50)) |
                               (ring.max(axis=1) < 90)).mean()
                if dark_purple > 0.3:
                    for y, x in comp:
                        rgb[y, x] = (52, 14, 92)
    out = np.dstack([rgb, alpha])
    return Image.fromarray(out, "RGBA")

def split_grid(path, cols, rows):
    im = Image.open(path).convert("RGB")
    W, H = im.size
    cells = []
    for r in range(rows):
        for c in range(cols):
            box = (round(c*W/cols), round(r*H/rows), round((c+1)*W/cols), round((r+1)*H/rows))
            cells.append(remove_bg(im.crop(box)))
    return cells

def trim(im):
    bbox = im.getchannel("A").getbbox()
    return im.crop(bbox), bbox

def master_cells(cells, target_h=640, max_w=448, baseline=700):
    trimmed = [trim(c)[0] for c in cells]
    max_h = max(t.height for t in trimmed)
    scale = target_h / max_h
    out, stats = [], []
    for t in trimmed:
        s = min(scale, max_w / t.width)
        nw, nh = max(1, round(t.width*s)), max(1, round(t.height*s))
        fig = t.resize((nw, nh), Image.LANCZOS)
        cell = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        cell.alpha_composite(fig, ((512-nw)//2, baseline-nh))
        out.append(cell)
        stats.append({"src_w": t.width, "src_h": t.height, "fig_w": nw, "fig_h": nh,
                      "scale": round(s, 4), "baseline": baseline})
    return out, stats

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def sheet(cells, labels, cols, cell_w, cell_h, path, bg=(24, 24, 34, 255)):
    rows = (len(cells) + cols - 1) // cols
    label_h = 34
    img = Image.new("RGBA", (cols*cell_w, rows*(cell_h+label_h)), bg)
    d = ImageDraw.Draw(img)
    f = font(20)
    for i, (cell, lab) in enumerate(zip(cells, labels)):
        x, y = (i % cols)*cell_w, (i//cols)*(cell_h+label_h)
        small = cell.resize((cell_w, cell_h), Image.LANCZOS)
        img.alpha_composite(small, (x, y))
        d.rectangle([x, y+cell_h, x+cell_w, y+cell_h+label_h], fill=(10, 10, 16, 255))
        d.text((x+10, y+cell_h+6), lab, fill=(255, 255, 255, 255), font=f)
        d.rectangle([x, y, x+cell_w-1, y+cell_h+label_h-1], outline=(90, 90, 120, 255))
    img.convert("RGB").save(path)

def transparent_sheet(cells, cols, path):
    rows = (len(cells) + cols - 1) // cols
    img = Image.new("RGBA", (cols*512, rows*768), (0, 0, 0, 0))
    for i, cell in enumerate(cells):
        img.alpha_composite(cell, ((i % cols)*512, (i//cols)*768))
    img.save(path)

report = {}
# 8 directions
cells8, stats8 = master_cells(split_grid(DIR_SRC, 4, 2))
for i, cell in enumerate(cells8):
    cell.save(os.path.join(OUT, "cells", f"elyra_dir{i+1}_512x768.png"))
transparent_sheet(cells8, 4, os.path.join(OUT, "elyra_8dir_master_512x768_transparent.png"))
sheet(cells8, DIRS, 4, 384, 576, os.path.join(OUT, "elyra_8dir_numbered.png"))
sheet(cells8, DIRS, 4, 256, 384, os.path.join(OUT, "elyra_8dir_numbered_game_size.png"))
report["directions"] = stats8

# prototype poses (wide poses: fit width, baseline shared)
# Poses are not on equal quarters; split at measured white gaps between figures.
_proto = Image.open(PROTO_SRC).convert("RGB")
_bounds = [0, 408, 1032, 1708, _proto.width]
_proto_cells = [remove_bg(_proto.crop((_bounds[i], 0, _bounds[i+1], _proto.height)))
                for i in range(4)]
cells_p, stats_p = master_cells(_proto_cells, target_h=620, max_w=472)
for i, cell in enumerate(cells_p):
    cell.save(os.path.join(OUT, "prototype-cells", f"elyra_pose{i+1}_512x768.png"))
transparent_sheet(cells_p, 4, os.path.join(OUT, "elyra_prototype_master_512x768_transparent.png"))
sheet(cells_p, POSES, 4, 384, 576, os.path.join(OUT, "elyra_prototype_numbered.png"))
sheet(cells_p, POSES, 4, 256, 384, os.path.join(OUT, "elyra_prototype_numbered_game_size.png"))
report["prototype"] = stats_p

with open(os.path.join(OUT, "stats.json"), "w") as fh:
    json.dump(report, fh, indent=2)
print(json.dumps(report, indent=2))
print("OUT", OUT)
