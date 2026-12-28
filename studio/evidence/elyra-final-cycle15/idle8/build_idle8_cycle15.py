#!/usr/bin/env python3
"""Elyra lane2 cycle15: 8-dir idle A/B/C candidates from locked refs.

Grounded dirs only: s (front-fixed), n (back-fixed), w (side-nocore,
faces viewer-left). se/e/ne/nw/sw are OWED - no mirroring, no fake
diagonals. Floating white shards in refs removed (no crystals lock).
Integer/nearest transforms only: master palette stays a subset of the
source 128 colours, alpha stays binary. Pose A/B/C differentiation is
transform-derived candidate motion (bob/lean/tilt/scarf sway), NOT
hand-authored limb re-posing - that remains owed.
"""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.expanduser("~/workspace/elyra-res")
SOURCES = {"s": "front-fixed-512x768-128c.png",
           "n": "back-fixed-512x768-128c.png",
           "w": "side-nocore-512x768-128c.png"}
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
OWED = [d for d in DIRS8 if d not in SOURCES]
POSES = {"A": "regal", "B": "ready", "C": "gentle"}
W, H = 512, 768

def extract(path):
    im = np.array(Image.open(path).convert("RGB")).astype(int)
    near_black = im.sum(2) < 42
    lab, _ = ndimage.label(near_black)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(border))
    # remove floating shards: keep largest component + halo (top gold comp)
    lab2, n = ndimage.label(fg)
    sizes = ndimage.sum(fg, lab2, range(1, n + 1))
    keep = {int(np.argmax(sizes)) + 1}
    r, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    gold_top = (r > 110) & (g > 70) & (b < 110) & (np.arange(H)[:, None] < 110)
    for c in np.unique(lab2[gold_top]):
        if c and sizes[c - 1] > 200:
            keep.add(int(c))
    mask = np.isin(lab2, list(keep))
    # stray shard bridged to figure by dark pixels (front ref, x~350,y~90):
    # drop bright components lying wholly outside the figure core band
    bright = mask & (im.sum(2) > 500)
    lab3, n3 = ndimage.label(bright)
    for c in range(1, n3 + 1):
        ys, xs = np.where(lab3 == c)
        if len(ys) > 30 and (xs.min() > 345 or xs.max() < 150):
            mask[max(0, ys.min()-4):ys.max()+5, max(0, xs.min()-4):xs.max()+5] = False
    removed = int(fg.sum() - mask.sum())
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[:, :, :3] = im
    rgba[:, :, 3] = mask * 255
    return rgba, removed

def split_layers(rgba, direction):
    im = rgba[:, :, :3].astype(int)
    r, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    alpha = rgba[:, :, 3] > 0
    yy = np.arange(H)[:, None]
    halo = alpha & (yy < 110) & (r > 100) & (g > 60) & (b < 120) & (r > b + 40)
    purple = alpha & ~halo & (b > g + 40) & (r > g + 20) & (b > 45)
    core = np.zeros_like(alpha)
    if direction == "n":  # spine core: back only
        xx = np.arange(W)[None, :]
        core = (alpha & ~halo & ~purple & (b > r + 35) & (g > r + 12)
                & (yy > 160) & (yy < 390) & (xx > 225) & (xx < 300))
    body = alpha & ~halo & ~purple & ~core
    out = {}
    for name, m in [("body", body), ("halo", halo), ("scarf", purple), ("core", core)]:
        layer = np.zeros_like(rgba)
        layer[m] = rgba[m]
        out[name] = layer
    return out

def row_shift(layer, dy_of_y, dx_of_y):
    """Integer per-row translation (nearest, palette-safe)."""
    out = np.zeros_like(layer)
    for y in range(H):
        dy, dx = int(round(dy_of_y(y))), int(round(dx_of_y(y)))
        ty = y + dy
        if 0 <= ty < H:
            if dx == 0:
                out[ty] = layer[y]
            elif dx > 0:
                out[ty, dx:] = layer[y, :-dx]
            else:
                out[ty, :dx] = layer[y, -dx:]
    return out

def weight(y, top=300, bottom=470):
    return float(np.clip((bottom - y) / (bottom - top), 0, 1))

# pose motion tables, frames f0..f3 (loop)
MOTION = {
    # bob: upper-body dy; lean: top dx (x-facing dirs scaled); tilt: head dx; sway: scarf-tail dx
    "A": dict(bob=[0, -2, -4, -2], lean=0, tilt=0, sway=[0, 1, 2, 1], halo=[0, -1, -2, -1]),
    "B": dict(bob=[6, 3, 0, 3], lean=10, tilt=0, sway=[0, -3, -5, -3], halo=[4, 2, 0, 2]),
    "C": dict(bob=[0, -3, -5, -3], lean=2, tilt=6, sway=[0, 3, 5, 3], halo=[0, -2, -3, -2]),
}

def pose_frame(layers, pose, direction, f):
    m = MOTION[pose]
    facing = -1 if direction == "w" else 1  # w faces viewer-left
    lean = m["lean"] * (facing if direction == "w" else 0.4)
    def dy(y): return m["bob"][f] * weight(y)
    def dx(y):
        head = float(np.clip((230 - y) / 230, 0, 1))
        return lean * weight(y) + m["tilt"] * head
    out = {}
    for name, layer in layers.items():
        if name == "halo":
            out[name] = row_shift(layer, lambda y: m["bob"][f] * 1.0 + m["halo"][f],
                                  lambda y: lean + m["tilt"])
        elif name == "scarf":
            out[name] = row_shift(
                layer, dy,
                lambda y: dx(y) + m["sway"][f] * float(np.clip((y - 260) / 300, 0, 1)))
        else:
            out[name] = row_shift(layer, dy, dx)
    return out

def composite(layers):
    out = np.zeros((H, W, 4), np.uint8)
    for name in ["body", "scarf", "core", "halo"]:
        m = layers[name][:, :, 3] > 0
        out[m] = layers[name][m]
    return out

_PAL_CACHE = {}
def to_cell(rgba):
    """512x768 -> 256x384, colours snapped to master palette, binary alpha."""
    key = rgba.tobytes().__hash__()
    im = Image.fromarray(rgba, "RGBA")
    small = im.resize((256, 384), Image.BOX)
    alpha = np.array(small)[:, :, 3] >= 128
    pal = np.unique(rgba[rgba[:, :, 3] > 0][:, :3].astype(np.int32) @ np.array([65536, 256, 1]))
    pal_rgb = np.stack([(pal >> 16) & 255, (pal >> 8) & 255, pal & 255], 1).astype(np.uint8)
    pal_im = Image.new("P", (1, 1))
    flat = pal_rgb.flatten().tolist()
    pal_im.putpalette(flat + [0] * (768 - len(flat)))
    q = small.convert("RGB").quantize(palette=pal_im, dither=Image.Dither.NONE).convert("RGB")
    out = np.zeros((384, 256, 4), np.uint8)
    out[:, :, :3] = np.array(q)
    out[:, :, 3] = alpha * 255
    return out

def save(arr, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(arr, "RGBA").save(path, compress_level=1)

def metrics(arr):
    m = arr[:, :, 3] > 0
    ys, xs = np.where(m)
    cols = len(np.unique(arr[m][:, :3].astype(np.int32) @ np.array([65536,256,1]))) if m.any() else 0
    return dict(opaque_px=int(m.sum()), colours=int(cols),
                semi_transparent=int(((arr[:, :, 3] > 0) & (arr[:, :, 3] < 255)).sum()),
                bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if m.any() else None)

def main():
    manifest = {"cycle": "elyra-final-cycle15/idle8", "sources": SOURCES,
                "grounded_dirs": list(SOURCES), "owed_dirs": OWED,
                "poses": POSES, "frames_per_pose_dir": 4,
                "master": "512x768", "cell": "256x384", "palette_max": 128,
                "locks": "no crystals (ref shards removed), no ear units, purple scarf/lining, spine core back(n) only, halo full",
                "entries": []}
    comps = {}; cells = {}
    for direction, src in SOURCES.items():
        rgba, removed = extract(os.path.join(REFS, src))
        layers = split_layers(rgba, direction)
        print(direction, src, "shard_px_removed", removed,
              {k: int((v[:, :, 3] > 0).sum()) for k, v in layers.items()})
        for pose in POSES:
            for f in range(4):
                fl = pose_frame(layers, pose, direction, f)
                comp = composite(fl)
                comps[(pose, direction, f)] = comp
                base = f"elyra_idle{pose}_{direction}_f{f}"
                save(comp, f"{ROOT}/master512/{pose}/{direction}/{base}_512x768.png")
                for lname, layer in fl.items():
                    save(layer, f"{ROOT}/master512/{pose}/{direction}/layers/{base}_{lname}_512x768.png")
                cell = to_cell(comp); cells[(pose, direction, f)] = cell
                save(cell, f"{ROOT}/cell256/{pose}/{direction}/{base}_256x384.png")
                manifest["entries"].append(dict(pose=pose, dir=direction, frame=f,
                                                master=metrics(comp), cell=metrics(cell),
                                                layers={k: int((v[:, :, 3] > 0).sum()) for k, v in fl.items()}))
    # ---- contact sheets ----
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    font_s = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    BG = (18, 18, 24)
    def sheet(rows, cols, cw, ch, title):
        img = Image.new("RGB", (cols * cw, rows * ch + 44), BG)
        d = ImageDraw.Draw(img); d.text((12, 10), title, font=font, fill=(240, 235, 220))
        return img, d
    # 1: 8-dir x ABC (f0), owed panels explicit
    cw, ch = 256, 384 + 34
    img, d = sheet(3, 8, cw, ch, "Elyra idle A/B/C - 8 dirs f0 (cell 256x384) - OWED = not authored, no mirror")
    for ri, pose in enumerate(POSES):
        for ci, direction in enumerate(DIRS8):
            x, y = ci * cw, 44 + ri * ch
            d.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(70, 70, 90))
            if direction in SOURCES:
                cell = Image.fromarray(cells[(pose, direction, 0)], "RGBA")
                img.paste(cell, (x, y), cell)
                label = f"{pose} {POSES[pose]} {direction.upper()} grounded"
                col = (180, 230, 180)
            else:
                d.line([x + 20, y + 60, x + cw - 20, y + 340], fill=(120, 60, 60), width=3)
                d.line([x + cw - 20, y + 60, x + 20, y + 340], fill=(120, 60, 60), width=3)
                d.text((x + 78, y + 185), "OWED", font=font, fill=(240, 150, 150))
                label = f"{pose} {POSES[pose]} {direction.upper()} OWED"
                col = (240, 150, 150)
            d.text((x + 8, y + 388), label, font=font_s, fill=col)
    img.save(f"{ROOT}/contact_8dir_ABC_f0_dark.png")
    # 2: idle frames, grounded dirs
    rows = [(p, dr) for p in POSES for dr in ["s", "w", "n"]]
    img, d = sheet(len(rows), 4, cw, ch, "Elyra idle frames f0-f3 - grounded dirs s/w/n (cell 256x384)")
    for ri, (pose, direction) in enumerate(rows):
        for f in range(4):
            x, y = f * cw, 44 + ri * ch
            d.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(70, 70, 90))
            cell = Image.fromarray(cells[(pose, direction, f)], "RGBA")
            img.paste(cell, (x, y), cell)
            d.text((x + 8, y + 388), f"{pose} {POSES[pose]} {direction.upper()} f{f}", font=font_s, fill=(220, 220, 220))
    img.save(f"{ROOT}/contact_idle_frames_ABC_grounded_dark.png")
    # 3: layers f0 pose A s/w/n on checkerboard
    img, d = sheet(3, 5, cw, ch, "Elyra idleA f0 layers: composite/body/scarf-purple/core/halo (checker = transparent)")
    for ri, direction in enumerate(["s", "w", "n"]):
        rgba, _ = extract(os.path.join(REFS, SOURCES[direction]))
        fl = pose_frame(split_layers(rgba, direction), "A", direction, 0)
        panels = [("composite", comps[("A", direction, 0)])] + [(k, fl[k]) for k in ["body", "scarf", "core", "halo"]]
        for ci, (name, arr) in enumerate(panels):
            x, y = ci * cw, 44 + ri * ch
            for ty in range(0, 384, 16):
                for tx in range(0, 256, 16):
                    c = (52, 52, 60) if (tx // 16 + ty // 16) % 2 else (34, 34, 42)
                    d.rectangle([x + tx, y + ty, x + tx + 15, y + ty + 15], fill=c)
            cell = Image.fromarray(to_cell(arr), "RGBA") if (arr[:, :, 3] > 0).any() else None
            if cell is not None:
                img.paste(cell, (x, y), cell)
            else:
                d.text((x + 70, y + 185), "EMPTY", font=font, fill=(200, 200, 200))
            d.text((x + 8, y + 388), f"A {direction.upper()} {name}", font=font_s, fill=(220, 220, 220))
    img.save(f"{ROOT}/contact_layers_A_f0_checker.png")
    with open(f"{ROOT}/manifest.json", "w") as fh:
        json.dump(manifest, fh, indent=1)
    worst = max(e["master"]["colours"] for e in manifest["entries"])
    print("entries", len(manifest["entries"]), "max master colours", worst,
          "semi max", max(e["master"]["semi_transparent"] for e in manifest["entries"]))

if __name__ == "__main__":
    main()
