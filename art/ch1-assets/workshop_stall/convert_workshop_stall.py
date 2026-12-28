"""Cutout v2: fix white fringe/halo + enclosed white bits (Neonyne: cut not good).

v1 flaws: binary closing + hole-fill preserved enclosed white, despill only
mn>225 within 2px, no choke -> pale anti-aliased edge survived downscale.

v2: border-connected neutral near-white bg + enclosed neutral near-white
components (background seen through posts/awning), iterative peeling of pale
neutral edge layers, drop pale neutral disconnected components (baked smoke),
alpha unmix/despill in edge band, premultiplied downscale, alpha>=0.6 choke,
final output-size peel + enclosed near-white component removal.
Cream/warm subject (awning stripes, garlic, cheese) is protected by the
spread (saturation) condition: background/fringe is neutral, subject is warm.
"""
from PIL import Image, ImageDraw
import numpy as np, json, hashlib, os
from scipy import ndimage

SRC = [
 ("west_house_workshop",
  "/home/hatch/workspace/imagine_media/media-generation-high-quality-production-game-a-0-34526f8e-dae6-4e7d-9bb9-fefa8e5354af.webp",
  "assets/world/west/buildings/west_house_workshop.png",
  "/home/hatch/workspace/Eclipsia-Godot/assets/world/west/buildings"),
 ("west_market_stall",
  "/home/hatch/workspace/imagine_media/media-generation-high-quality-production-game-a-0-b3193e9c-d43f-48a0-a199-f9397964b0e6.webp",
  "assets/world/west/props/west_market_stall.png",
  "/home/hatch/workspace/Eclipsia-Godot/assets/world/west/props"),
]
OUT = "/home/hatch/workspace/your_files/ch1-assets/workshop_stall"
TARGET_H = 640
rows, imgs = [], {}

def edge_of(mask):
    return mask & ndimage.binary_dilation(~mask)

for name, path, rel, proj in SRC:
    im = Image.open(path).convert("RGB")
    a = np.array(im).astype(np.float32)
    mn, spread = a.min(2), a.max(2) - a.min(2)

    # 1) background: border-connected neutral near-white
    cand = (mn >= 240) & (spread <= 18)
    lab, n = ndimage.label(cand)
    border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bg = np.isin(lab, border[border != 0])
    # enclosed neutral near-white = background seen through object
    cand2 = (mn >= 228) & (spread <= 20)
    lab2, n2 = ndimage.label(cand2 & ~bg)
    for i in range(1, n2 + 1):
        comp = lab2 == i
        if comp.sum() > 250:
            bg |= comp
    mask = ~bg

    # 2) drop tiny specks + pale neutral disconnected components (baked smoke)
    lab3, n3 = ndimage.label(mask)
    if n3 > 1:
        sizes = ndimage.sum(mask, lab3, range(1, n3 + 1))
        main = int(np.argmax(sizes)) + 1
        for i in range(1, n3 + 1):
            if i == main:
                continue
            comp = lab3 == i
            if sizes[i - 1] < 60 or (mn[comp].mean() > 135 and spread[comp].mean() < 28):
                mask &= ~comp

    # 3) iterative peel of pale neutral edge layers (the halo)
    for _ in range(8):
        e = edge_of(mask)
        peel = e & (((mn > 168) & (spread < 42)) | ((mn > 212) & (spread < 62)))
        if not peel.any():
            break
        mask &= ~peel
    # one plain choke layer where edge is still brightish
    e = edge_of(mask)
    mask &= ~(e & (mn > 195) & (spread < 55))

    # 4) alpha + despill unmix in edge band
    alpha = mask.astype(np.float32)
    band = mask & ndimage.binary_dilation(~mask, iterations=3)
    pale = band & (spread < 55) & (mn > 150)
    est = np.clip(1.0 - (mn - 150) / 105.0, 0.3, 1.0)
    alpha[pale] = np.minimum(alpha[pale], est[pale])
    rgb = a.copy()
    m = alpha > 0
    for c in range(3):
        rgb[:, :, c] = np.where(m, (a[:, :, c] - (1 - alpha) * 255) / np.maximum(alpha, 0.001), 0)
    rgb = np.clip(rgb, 0, 255)

    ys, xs = np.where(alpha > 0.05)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    rgb, alpha = rgb[y0:y1, x0:x1], alpha[y0:y1, x0:x1]
    h, w = alpha.shape
    nw = round(w * TARGET_H / h)
    pre = np.dstack([rgb * alpha[:, :, None], alpha * 255]).astype(np.uint8)
    small = np.array(Image.fromarray(pre, "RGBA").resize((nw, TARGET_H), Image.LANCZOS)).astype(np.float32)
    sa = small[:, :, 3] / 255
    out = np.zeros_like(small)
    for c in range(3):
        out[:, :, c] = np.where(sa > 0, small[:, :, c] / np.maximum(sa, 0.001), 0)
    keep = sa >= 0.6  # choke
    out[:, :, 3] = np.where(keep, 255, 0)
    out[~keep] = 0
    out = np.clip(out, 0, 255).astype(np.uint8)

    # 5) output-size cleanup: peel pale neutral edge, remove enclosed white bits
    for _ in range(3):
        al = out[:, :, 3] > 0
        r = out[:, :, :3].astype(int)
        omn, osp = r.min(2), r.max(2) - r.min(2)
        peel = edge_of(al) & (omn > 205) & (osp < 38)
        if not peel.any():
            break
        out[peel] = 0
    al = out[:, :, 3] > 0
    r = out[:, :, :3].astype(int)
    omn, osp = r.min(2), r.max(2) - r.min(2)
    white = al & (omn > 232) & (osp < 20)
    # only enclosed bits: not touching the outer boundary of the sprite bbox
    lab4, n4 = ndimage.label(white)
    removed = 0
    for i in range(1, n4 + 1):
        comp = lab4 == i
        if comp.sum() >= 4:
            out[comp] = 0
            removed += int(comp.sum())

    # remove disconnected neutral remnants (smoke wisps severed by peeling) + specks
    al = out[:, :, 3] > 0
    lab5, n5 = ndimage.label(al)
    if n5 > 1:
        sizes5 = ndimage.sum(al, lab5, range(1, n5 + 1))
        main5 = int(np.argmax(sizes5)) + 1
        r = out[:, :, :3].astype(int)
        omn, osp = r.min(2), r.max(2) - r.min(2)
        for i in range(1, n5 + 1):
            if i == main5:
                continue
            comp = lab5 == i
            if sizes5[i - 1] < 10 or (sizes5[i - 1] < 2000 and omn[comp].mean() > 115 and osp[comp].mean() < 30):
                out[comp] = 0
    al = out[:, :, 3] > 0
    ys, xs = np.where(al)
    out = out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    H, W = out.shape[:2]
    last = np.where(out[H - 1, :, 3] > 0)[0]
    pivot = [int(round(last.mean())) if len(last) else W // 2, H - 1]
    img = Image.fromarray(out, "RGBA")
    imgs[name] = (img, pivot)
    for d in (OUT, proj):
        os.makedirs(d, exist_ok=True)
        img.save(os.path.join(d, name + ".png"), optimize=True)

    r = out[:, :, :3].astype(int)
    omn, osp = r.min(2), r.max(2) - r.min(2)
    al = out[:, :, 3] > 0
    e = edge_of(al)
    stats = {
        "edge_px": int(e.sum()),
        "edge_mn_gt_220": int((e & (omn > 220)).sum()),
        "edge_mn_gt_235": int((e & (omn > 235)).sum()),
        "near_white_opaque_px": int((al & (omn > 245) & (osp < 12)).sum()),
        "enclosed_white_removed_px": removed,
    }
    rows.append({"name": name, "variant": "day", "file": rel,
                 "source": os.path.basename(path),
                 "source_sha256": hashlib.sha256(open(path, 'rb').read()).hexdigest(),
                 "size": [W, H], "pivot": pivot, "transparent": True,
                 "ground_shadow": False, "light_direction": "upper-left",
                 "status": "test candidate, not final",
                 "alpha_values": sorted(set(np.unique(out[:, :, 3]).tolist())),
                 "cutout": "v2 edge-peel+despill+choke", **stats})
    print(name, W, H, "pivot", pivot, stats)

json.dump({"variant": "day", "assets": rows}, open(os.path.join(OUT, "manifest.json"), "w"), indent=2)

for label, bgc in [("dark", (24, 26, 34, 255)), ("light", (240, 240, 238, 255))]:
    cw = sum(imgs[n][0].width for n, _, _, _ in SRC) + 60
    canvas = Image.new("RGBA", (cw, TARGET_H + 40), bgc)
    d = ImageDraw.Draw(canvas)
    x = 20
    for name, _, _, _ in SRC:
        img, piv = imgs[name]
        canvas.alpha_composite(img, (x, 20))
        px, py = x + piv[0], 20 + piv[1]
        d.line([px - 14, py, px + 14, py], fill=(255, 40, 40, 255), width=3)
        d.line([px, py - 14, px, py + 14], fill=(255, 40, 40, 255), width=3)
        x += img.width + 20
    canvas.convert("RGB").save(os.path.join(OUT, f"preview_{label}.png"))

# zoomed edge-crop proof on dark: awning/post gap, garlic, roof/chimney, stall right edge
crops = [
    ("west_market_stall", (330, 0, 588, 260)),    # awning top-right + post gap
    ("west_market_stall", (120, 180, 380, 420)),  # garlic / hanging herbs gap
    ("west_house_workshop", (300, 0, 560, 260)),  # chimney / roof edge
    ("west_house_workshop", (0, 60, 260, 320)),   # roof left edge
]
tiles = []
for name, box in crops:
    img, _ = imgs[name]
    box = (box[0], box[1], min(box[2], img.width), min(box[3], img.height))
    crop = img.crop(box)
    tile = Image.new("RGBA", crop.size, (24, 26, 34, 255))
    tile.alpha_composite(crop)
    tiles.append(tile.resize((crop.width * 2, crop.height * 2), Image.NEAREST))
W = max(t.width for t in tiles)
H = sum(t.height for t in tiles) + 10 * (len(tiles) + 1)
sheet = Image.new("RGB", (W + 20, H), (10, 10, 14))
y = 10
for t in tiles:
    sheet.paste(t.convert("RGB"), (10, y))
    y += t.height + 10
sheet.save(os.path.join(OUT, "preview_edge_zoom_dark.png"))
print("done")
