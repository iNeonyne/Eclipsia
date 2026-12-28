#!/usr/bin/env python3
"""Elyra HD-2D 8-direction candidate art builder (Lane A).
Sources (read-only): existing transparent 2D MC (S), concept sheet back (N)
and side (E, flipped to face right). SE/NE are derived 3/4 turns
(squash+shear+side shading) - candidate approximation, not hand-painted.
SW/W/NW are runtime mirrors. Cell 128x160 (Playbook 04 hero tier),
feet baseline y=150, centre x=64. Layered parts with hidden caps:
each part expands under higher-z neighbours with nearest-colour fill,
so joint rotation does not open transparent holes (Playbook 05 16D).
"""
import json, math, os
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.expanduser("~/workspace/your_files/hd2d-elyra-8dir")
CELL = (128, 160); BASE_Y = 150; CX = 64
BODY_H = 132  # halo top -> feet, inside 160 cell (body ~120)

def components(mask):
    """Label connected components (4-conn) via BFS on downsampled? full res ok."""
    h, w = mask.shape
    lab = np.zeros((h, w), np.int32); cur = 0; sizes = {}
    for sy in range(h):
        row = mask[sy]
        for sx in range(w):
            if row[sx] and lab[sy, sx] == 0:
                cur += 1; q = deque([(sy, sx)]); lab[sy, sx] = cur; n = 0
                while q:
                    y, x = q.popleft(); n += 1
                    for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                        ny, nx = y+dy, x+dx
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and lab[ny, nx] == 0:
                            lab[ny, nx] = cur; q.append((ny, nx))
                sizes[cur] = n
    return lab, sizes

def keep_main_and_halo(rgba, min_frac=0.02):
    a = rgba[:, :, 3] > 128
    lab, sizes = components(a)
    if not sizes: return rgba
    main = max(sizes, key=sizes.get)
    keep = np.zeros_like(a)
    for k, n in sizes.items():
        if k == main or n > sizes[main] * min_frac:
            # keep only components whose centroid is in upper 30% (halo) besides main
            if k == main:
                keep |= lab == k
            else:
                ys, _ = np.where(lab == k)
                if ys.mean() < rgba.shape[0] * 0.30:
                    keep |= lab == k
    out = rgba.copy(); out[~keep] = 0
    return out

def bg_remove(rgb):
    """Flood-fill cream background from borders (colour-distance gated)."""
    h, w, _ = rgb.shape
    f = rgb.astype(np.int16)
    # background = bright, low saturation
    mx = f.max(2); mn = f.min(2)
    bg_like = (mx > 205) & ((mx - mn) < 42)
    seen = np.zeros((h, w), bool); q = deque()
    for x in range(w):
        for y in (0, h-1):
            if bg_like[y, x] and not seen[y, x]: seen[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w-1):
            if bg_like[y, x] and not seen[y, x]: seen[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = y+dy, x+dx
            if 0 <= ny < h and 0 <= nx < w and bg_like[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True; q.append((ny, nx))
    rgba = np.dstack([rgb, np.where(seen, 0, 255).astype(np.uint8)])
    return keep_main_and_halo(rgba)

def trim(rgba):
    a = rgba[:, :, 3] > 128
    ys, xs = np.where(a)
    return rgba[ys.min():ys.max()+1, xs.min():xs.max()+1]

def to_cell(rgba, flip=False):
    im = Image.fromarray(trim(rgba), "RGBA")
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    scale = BODY_H / im.height
    nw = max(1, round(im.width * scale))
    if nw > 118:
        scale = 118 / im.width; nw = 118
    nh = round(im.height * scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    cell = Image.new("RGBA", CELL, (0, 0, 0, 0))
    cell.alpha_composite(im, (CX - nw // 2, BASE_Y - nh))
    return cell

def quantize_selout(cell, colours=36):
    arr = np.array(cell).astype(np.float32)
    alpha = arr[:, :, 3]
    px = np.array(cell)[:, :, :3][alpha > 128]
    strip = Image.fromarray(px.reshape(1, -1, 3), "RGB")
    qstrip = strip.quantize(colors=colours, method=Image.MEDIANCUT).convert("RGB")
    qarr = np.zeros((CELL[1], CELL[0], 3), np.uint8)
    qarr[alpha > 128] = np.array(qstrip).reshape(-1, 3)
    q = Image.fromarray(qarr, "RGB")
    out = np.dstack([np.array(q), np.where(alpha > 128, 255, 0).astype(np.uint8)])
    # selout: darken silhouette edge pixels toward violet-black
    a = out[:, :, 3] > 0
    edge = a.copy()
    inner = a.copy()
    inner[1:-1, 1:-1] = a[1:-1,1:-1] & a[:-2,1:-1] & a[2:,1:-1] & a[1:-1,:-2] & a[1:-1,2:]
    edge = a & ~inner
    blended = out[edge, :3].astype(np.float32) * 0.45 + np.array([18, 12, 30], np.float32) * 0.55
    snaps = np.array([[16,14,24],[24,18,36],[38,26,52],[52,36,66],[70,50,80]], np.float32)
    idx = np.argmin(((blended[:, None, :] - snaps[None]) ** 2).sum(2), axis=1)
    out[edge, :3] = snaps[idx].astype(np.uint8)
    out[out[:, :, 3] == 0] = 0
    return Image.fromarray(out, "RGBA")

def draw_halo(cell, kind="front"):
    """Redraw broken gold halo arc (identity anchor, Playbook 31) - the
    downscaled source halo is sub-pixel and vanishes."""
    im = cell.copy(); d = ImageDraw.Draw(im)
    cx = CX + (4 if kind.startswith("diag") else 0)
    rx, ry, cy = (12, 5, 21) if kind == "side" else (16, 6, 20)
    box = [cx - rx, cy - ry, cx + rx, cy + ry]
    d.arc(box, start=155, end=385, fill=(58, 40, 14, 255), width=4)
    d.arc(box, start=155, end=385, fill=(212, 164, 62, 255), width=2)
    d.arc(box, start=200, end=330, fill=(244, 205, 110, 255), width=1)
    return im

def derive_three_quarter(cell, facing_right=True, squash=0.84, shear=0.045, shade_lo=0.82):
    """SE from S / NE from N: squash, shear head toward facing, shade far side."""
    arr = np.array(cell)
    im = Image.fromarray(arr, "RGBA")
    w, h = im.size
    # horizontal squash about centre
    sq = im.resize((round(w * squash), h), Image.LANCZOS)
    canvas = Image.new("RGBA", CELL, (0, 0, 0, 0))
    canvas.alpha_composite(sq, (CX - sq.width // 2 + (3 if facing_right else -3), 0))
    # shear: top shifts toward facing, feet stay (affine x' = x + k*(h-y))
    k = shear if facing_right else -shear
    canvas = canvas.transform(CELL, Image.AFFINE, (1, k, -k * BASE_Y, 0, 1, 0),
                              resample=Image.BILINEAR)
    a = np.array(canvas).astype(np.float32)
    # far-side shading gradient (left darker when facing right)
    xs = np.linspace(0, 1, CELL[0])[None, :, None]
    shade = shade_lo + (1 - shade_lo) * (xs if facing_right else 1 - xs)
    a[:, :, :3] *= shade
    a[a[:, :, 3] <= 128] = 0; a[a[:, :, 3] > 128, 3] = 255
    return Image.fromarray(a.astype(np.uint8), "RGBA")

# ---- layered parts -------------------------------------------------------
# part: (z, pivot cell coords, region fn kind)
PARTS = [
    ("cloak", 0, (64, 46)),
    ("leg_l", 1, (56, 98)),
    ("leg_r", 2, (72, 98)),
    ("torso", 3, (64, 92)),
    ("arm_l", 4, (46, 58)),
    ("arm_r", 5, (82, 58)),
    ("scarf", 6, (64, 50)),
    ("head", 7, (64, 44)),
    ("halo", 8, (64, 24)),
]
Z = {p[0]: p[1] for p in PARTS}

def region_masks(kind):
    """Partition cell into part ownership (priority order applied last-wins
    from low to high). kind: front/back/side/diag_f/diag_b."""
    h, w = CELL[1], CELL[0]
    yy, xx = np.mgrid[0:h, 0:w]
    m = {p[0]: np.zeros((h, w), bool) for p in PARTS}
    cx = CX + (4 if kind.startswith("diag") else 0)
    side = kind == "side"
    # cloak: everything low/outer by default
    m["cloak"][:] = True
    # legs: lower centre columns
    if side:
        m["leg_l"] = (yy > 96) & (xx > cx - 16) & (xx < cx + 4)
        m["leg_r"] = (yy > 96) & (xx >= cx + 4) & (xx < cx + 22)
    else:
        m["leg_l"] = (yy > 96) & (xx > cx - 20) & (xx < cx)
        m["leg_r"] = (yy > 96) & (xx >= cx) & (xx < cx + 20)
    # torso: centre band shoulders->hips (incl skirt panel front)
    tw = 13 if side else 17
    m["torso"] = (yy > 50) & (yy <= 112) & (np.abs(xx - cx) < tw)
    if kind in ("front", "diag_f"):
        m["torso"] |= (yy > 84) & (yy <= 122) & (np.abs(xx - cx) < 10)
    # arms: side bands shoulder->hand
    if side:
        m["arm_r"] = (yy > 52) & (yy <= 104) & (xx >= cx + 2) & (xx < cx + 24)
        m["arm_l"] = (yy > 52) & (yy <= 104) & (xx > cx - 24) & (xx < cx - 12)
    else:
        m["arm_l"] = (yy > 52) & (yy <= 102) & (xx <= cx - tw + 2) & (xx > cx - 34)
        m["arm_r"] = (yy > 52) & (yy <= 102) & (xx >= cx + tw - 2) & (xx < cx + 34)
    # scarf: neck band + tails (purple-ish handled by colour below for front)
    m["scarf"] = (yy > 40) & (yy <= 58) & (np.abs(xx - cx) < (20 if not side else 18))
    # head: top centre; halo: very top band
    hw = 17 if side else 19
    m["head"] = (yy > 16) & (yy <= 46) & (np.abs(xx - cx) < hw)
    m["halo"] = yy <= 20
    # resolve overlaps low->high z (higher wins ownership)
    owner = np.full((h, w), "", dtype=object)
    for name, z, _ in sorted(PARTS, key=lambda p: p[1]):
        owner[m[name]] = name
    return owner

def expand_under(arr, own, owner, name, px=7):
    """Grow part mask into higher-z-owned silhouette pixels, nearest colour.
    Hidden at rest (covered by higher z), revealed at joint rotation."""
    alpha = arr[:, :, 3] > 0
    allowed = alpha & np.vectorize(lambda o: Z.get(o, -1) > Z[name])(owner)
    mask = own.copy()
    colour = np.zeros_like(arr); colour[own] = arr[own]
    frontier = deque(zip(*np.where(own)))
    dist = np.where(own, 0, 999)
    while frontier:
        y, x = frontier.popleft()
        if dist[y, x] >= px: continue
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = y+dy, x+dx
            if 0 <= ny < CELL[1] and 0 <= nx < CELL[0] and not mask[ny, nx] \
               and allowed[ny, nx] and dist[ny, nx] > dist[y, x] + 1:
                mask[ny, nx] = True; dist[ny, nx] = dist[y, x] + 1
                colour[ny, nx] = colour[y, x]; colour[ny, nx, 3] = 255
                frontier.append((ny, nx))
    return colour, mask

def split_parts(cell, kind):
    arr = np.array(cell)
    owner = region_masks(kind)
    alpha = arr[:, :, 3] > 0
    parts = {}
    for name, z, pivot in PARTS:
        own = (owner == name) & alpha
        if name == "cloak":  # leftover silhouette (halo-band non-gold etc.)
            covered = np.isin(owner, [p[0] for p in PARTS if p[0] != "halo"])
            own = alpha & (~covered | (owner == "cloak"))
        if name == "halo":
            own = alpha & (np.mgrid[0:CELL[1], 0:CELL[0]][0] <= 22)
            # halo must not steal hair top: keep only gold-ish pixels there
            r, g, b = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int)
            own &= (r > 110) & (r > b + 25)
        img, mask = expand_under(arr, own, owner, name)
        if name in ("head", "halo"):
            img = np.zeros_like(arr); img[own] = arr[own]; mask = own
        parts[name] = (Image.fromarray(img, "RGBA"), int(mask.sum()), int(own.sum()))
    return parts

def draw_shard(size, seed):
    rng = np.random.default_rng(seed)
    w, h = size
    im = Image.new("RGBA", (w * 4, h * 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = w * 2, h * 2
    pts = [(cx, 2), (cx + w * 1.5, cy - h * 0.4), (cx + w * 0.7, h * 4 - 4),
           (cx - w * 0.5, h * 4 - 8), (cx - w * 1.5, cy)]
    d.polygon(pts, fill=(238, 244, 255, 255), outline=(70, 80, 110, 255), width=5)
    d.polygon([pts[0], pts[1], (cx, cy)], fill=(255, 255, 255, 255))
    d.polygon([(cx, cy), pts[2], pts[3]], fill=(196, 214, 240, 255))
    d.line([pts[0], (cx, cy), pts[3]], fill=(150, 170, 205, 255), width=4)
    return im.resize((w, h), Image.LANCZOS)

def main():
    os.makedirs(f"{ROOT}/art", exist_ok=True)
    mc = np.array(Image.open(os.path.expanduser(
        "~/workspace/your_files/elyra-2d-mc/char_elyra_mc_2d.png")).convert("RGBA"))
    sheet = Image.open(os.path.expanduser(
        "~/workspace/user/files/1000536271_2_pbko.png")).convert("RGB")
    back = bg_remove(np.array(sheet.crop((392, 150, 618, 955))))
    side = bg_remove(np.array(sheet.crop((622, 158, 788, 955))))  # faces left
    cells = {
        "S": quantize_selout(to_cell(keep_main_and_halo(mc))),
        "N": quantize_selout(to_cell(back)),
        "E": quantize_selout(to_cell(side, flip=True)),
    }
    cells["SE"] = quantize_selout(derive_three_quarter(cells["S"]))
    cells["NE"] = quantize_selout(derive_three_quarter(cells["N"]))
    # 16-dir extension (Neonyne 2026-12-28): 9 authored S..N, mirror rest.
    # SSE/NNE = shallow turn; ESE/ENE = deeper turn toward true side E.
    cells["SSE"] = quantize_selout(derive_three_quarter(
        cells["S"], squash=0.93, shear=0.022, shade_lo=0.90))
    cells["NNE"] = quantize_selout(derive_three_quarter(
        cells["N"], squash=0.93, shear=0.022, shade_lo=0.90))
    cells["ESE"] = quantize_selout(derive_three_quarter(
        cells["S"], squash=0.70, shear=0.075, shade_lo=0.74))
    cells["ENE"] = quantize_selout(derive_three_quarter(
        cells["N"], squash=0.76, shear=0.075, shade_lo=0.74))
    order = ["S", "SSE", "SE", "ESE", "E", "ENE", "NE", "NNE", "N"]
    cells = {k: cells[k] for k in order}
    kinds = {"S": "front", "SSE": "diag_f", "SE": "diag_f", "ESE": "diag_f",
             "E": "side", "ENE": "diag_b", "NE": "diag_b", "NNE": "diag_b", "N": "back"}
    for dn, kd in kinds.items():
        cells[dn] = draw_halo(cells[dn], kd)
    manifest = {"cell": CELL, "baseline_y": BASE_Y, "centre_x": CX,
                "authored": list(cells), "mirrored": {"SSW": "SSE", "SW": "SE", "WSW": "ESE", "W": "E",
                          "WNW": "ENE", "NW": "NE", "NNW": "NNE"},
                "parts": [{"name": n, "z": z, "pivot": p} for n, z, p in PARTS],
                "directions": {}}
    for dname, cell in cells.items():
        cell.save(f"{ROOT}/art/elyra_{dname}.png")
        os.makedirs(f"{ROOT}/parts/{dname}", exist_ok=True)
        parts = split_parts(cell, kinds[dname])
        info = {}
        # rest composite check
        comp = Image.new("RGBA", CELL, (0, 0, 0, 0))
        for name, z, pivot in sorted(PARTS, key=lambda p: p[1]):
            img, total, own = parts[name]
            img.save(f"{ROOT}/parts/{dname}/{name}.png")
            comp.alpha_composite(img)
            info[name] = {"own_px": own, "with_cap_px": total, "cap_px": total - own}
        comp.save(f"{ROOT}/art/elyra_{dname}_composite.png")
        a1 = np.array(cell)[:, :, 3] > 0; a2 = np.array(comp)[:, :, 3] > 0
        diff = int((a1 ^ a2).sum())
        colours = len({tuple(px) for px in np.array(cell)[a1][:, :3]})
        manifest["directions"][dname] = {"parts": info, "composite_alpha_diff_px": diff,
                                         "colours": colours, "silhouette_px": int(a1.sum())}
        print(dname, "silhouette", int(a1.sum()), "colours", colours, "comp_diff", diff,
              "caps", {k: v["cap_px"] for k, v in info.items()})
    # 12 separate 2D white crystal shards
    os.makedirs(f"{ROOT}/shards", exist_ok=True)
    sizes = [(14, 26), (11, 20), (16, 30), (9, 16), (12, 22), (10, 18),
             (15, 28), (9, 15), (12, 21), (11, 19), (13, 24), (8, 14)]
    for i, s in enumerate(sizes):
        draw_shard(s, 100 + i).save(f"{ROOT}/shards/shard_{i:02d}.png")
    manifest["shards"] = 12
    with open(f"{ROOT}/parts_manifest.json", "w") as f:
        json.dump(manifest, f, indent=1)
    print("shards 12 done")

if __name__ == "__main__":
    main()
