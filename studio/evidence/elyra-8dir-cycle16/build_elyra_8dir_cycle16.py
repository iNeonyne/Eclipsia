#!/usr/bin/env python3
"""Elyra 8-dir completion, cycle16. DERIVED candidates, honestly labelled.

Owed after cycle15: idle se/e/ne/nw/sw (A/B/C x f0-f3), walk se/sw/ne/nw
(8f). e-walk already exists in cycle15 (mirror of W) and is referenced,
not duplicated.

Method (NOT hand-authored turnaround art):
- e idle  = horizontal mirror of cycle15 w idle layers (DERIVED-MIRROR).
- se/sw   = front 3/4 derivation from cycle15 s idle / S walk layers.
- ne/nw   = back  3/4 derivation from cycle15 n idle / N walk layers.
3/4 derivation = asymmetric horizontal remap (near side x0.98, far side
x0.72, nearest-neighbour so source palette is preserved), upper-body lean
toward facing (feet planted), per-layer parallax (scarf trails opposite
facing, halo leads, spine core near centre), far-side shading darkened
x0.85 and snapped back to the source palette. Walk adds a lower-leg
stride shear toward facing phased with the source cycle.
Locks inherited from cycle15 sources: no crystals/shards, no ear units,
purple scarf/lining only, blue spine core only in back-derived ne/nw,
full halo, binary alpha, <=128 colours master.
No git/commit/push/workflows/integration.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
C15 = os.path.join(ROOT, "..", "elyra-final-cycle15")
W, H = 512, 768
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_S = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def load(p): return np.asarray(Image.open(p).convert("RGBA")).copy()
def save(a, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    Image.fromarray(a.astype(np.uint8), "RGBA").save(p)

def pack(rgb):
    return (rgb[...,0].astype(np.int32)<<16)|(rgb[...,1].astype(np.int32)<<8)|rgb[...,2].astype(np.int32)
def palette_of(a):
    m = a[..., 3] > 0
    u = np.unique(pack(a[..., :3])[m])
    return np.stack([(u>>16)&255,(u>>8)&255,u&255],1).astype(np.float32)

def snap(rgb, pal):
    """rgb float Nx3 -> nearest palette colour (unique colours only)."""
    r = np.round(rgb).astype(np.int32)
    key = (r[:,0]<<16)|(r[:,1]<<8)|r[:,2]
    uk, inv = np.unique(key, return_inverse=True)
    uniq = np.stack([(uk>>16)&255,(uk>>8)&255,uk&255],1)
    d = ((uniq[:, None, :].astype(np.float32) - pal[None]) ** 2).sum(-1)
    return pal[np.argmin(d, 1)].astype(np.uint8)[inv]

def bbox(a):
    ys, xs = np.where(a[..., 3] > 0)
    return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())

_MAPS = {}
def derive(src, sign, cx_src, feet, layer="body", pal=None, phase=None):
    key = (sign, round(cx_src), feet, layer, None if phase is None else round(phase,3))
    if key not in _MAPS:
        ys = np.arange(H, dtype=np.float32); xs = np.arange(W, dtype=np.float32)
        t = np.clip((feet - ys) / 650.0, 0, 1) ** 1.5
        lean = sign * 12.0 * t
        if layer == "scarf":   lean = lean - sign * (6 + 14 * (1 - t))
        elif layer == "halo":  lean = lean + sign * 6
        elif layer == "core":  lean = lean + sign * 2
        elif layer == "skirt": lean = lean - sign * 8 * (1 - t)
        if phase is not None:
            leg = np.clip((ys - 520) / 228.0, 0, 1)
            lean = lean + sign * 16.0 * math.sin(phase) * leg
            if layer == "scarf": lean = lean - sign * 8
        dx = xs[None, :] - (256 + sign * 6) - lean[:, None]
        near = (sign * dx) > 0
        sx = np.round(cx_src + dx / np.where(near, 0.98, 0.72)).astype(np.int32)
        _MAPS[key] = (np.clip(sx, 0, W - 1), (sx >= 0) & (sx < W), near)
    sxc, valid, near = _MAPS[key]
    out = src[np.arange(H)[:, None], sxc].copy()
    out[~valid] = 0
    if layer in ("body", "skirt") and pal is not None:
        far = (~near) & (out[..., 3] > 0)
        if far.any():
            out[..., :3][far] = snap(out[..., :3][far].astype(np.float32) * 0.85, pal)
    return out

def composite(layers):
    out = np.zeros((H, W, 4), np.uint8)
    for lay in layers:
        m = lay[..., 3] > 0
        out[m] = lay[m]
    return out

def cell_of(master):
    im = Image.fromarray(master, "RGBA").resize((256, 384), Image.BOX)
    a = np.asarray(im).astype(np.float32)
    pal = palette_of(master)
    m = a[..., 3] >= 96
    out = np.zeros((384, 256, 4), np.uint8)
    if m.any():
        out[..., :3][m] = snap(a[..., :3][m], pal)
        out[..., 3][m] = 255
    return out

def metrics(a):
    m = a[..., 3] > 0
    return {"opaque_px": int(m.sum()),
            "colours": int(len(np.unique(pack(a[..., :3])[m]))) if m.any() else 0,
            "semi_transparent": int(((a[..., 3] > 0) & (a[..., 3] < 255)).sum()),
            "bbox": list(bbox(a)) if m.any() else None}

entries = []

# ---------- IDLE: A/B/C x {se,e,ne,nw,sw} x f0-f3 ----------
IDLE_SRC = {"se": ("s", +1), "sw": ("s", -1), "ne": ("n", +1), "nw": ("n", -1)}
for pose in "ABC":
    for d in ["se", "e", "ne", "nw", "sw"]:
        for f in range(4):
            if d == "e":
                srcd, method = "w", "DERIVED-MIRROR of cycle15 w"
            else:
                srcd, sign = IDLE_SRC[d]
                method = f"DERIVED-3/4 remap of cycle15 {srcd}"
            base = os.path.join(C15, "idle8", "master512", pose, srcd, "layers",
                                f"elyra_idle{pose}_{srcd}_f{f}")
            comp_src = load(os.path.join(C15, "idle8", "master512", pose, srcd,
                                         f"elyra_idle{pose}_{srcd}_f{f}_512x768.png"))
            x0, y0, x1, y1 = bbox(comp_src)
            cx_src, feet, pal = (x0 + x1) / 2, y1, palette_of(comp_src)
            layers = {}
            for name in ["body", "core", "scarf", "halo"]:
                lay = load(f"{base}_{name}_512x768.png")
                layers[name] = (lay[:, ::-1].copy() if d == "e"
                                else derive(lay, sign, cx_src, feet, name, pal))
                save(layers[name], os.path.join(
                    ROOT, "idle", "master512", pose, d, "layers",
                    f"elyra_idle{pose}_{d}_f{f}_{name}_512x768.png"))
            master = composite([layers[n] for n in ["body", "core", "scarf", "halo"]])
            save(master, os.path.join(ROOT, "idle", "master512", pose, d,
                                      f"elyra_idle{pose}_{d}_f{f}_512x768.png"))
            cell = cell_of(master)
            save(cell, os.path.join(ROOT, "idle", "cell256", pose, d,
                                    f"elyra_idle{pose}_{d}_f{f}_256x384.png"))
            entries.append({"kind": "idle", "pose": pose, "dir": d, "frame": f,
                            "method": method, "master": metrics(master),
                            "cell": metrics(cell),
                            "layers": {n: int((layers[n][..., 3] > 0).sum()) for n in layers}})

# ---------- WALK: {se,sw,ne,nw} x f0-f7 (e walk = cycle15, referenced) ----------
WALK_SRC = {"se": ("S", +1), "sw": ("S", -1), "ne": ("N", +1), "nw": ("N", -1)}
for d, (srcd, sign) in WALK_SRC.items():
    for f in range(8):
        comp_src = load(os.path.join(C15, "walk", "frames", srcd,
                                     f"elyra_walk_{srcd}_f{f}_512x768.png"))
        x0, y0, x1, y1 = bbox(comp_src)
        cx_src, feet, pal = (x0 + x1) / 2, y1, palette_of(comp_src)
        layers = {}
        for name in ["skirt", "body", "scarf"]:
            lay = load(os.path.join(C15, "walk", "layers", srcd,
                                    f"elyra_walk_{srcd}_f{f}_{name}_512x768.png"))
            layers[name] = derive(lay, sign, cx_src, feet, name, pal,
                                  phase=2 * math.pi * f / 8)
            save(layers[name], os.path.join(ROOT, "walk", "layers", d.upper(),
                                            f"elyra_walk_{d.upper()}_f{f}_{name}_512x768.png"))
        master = composite([layers[n] for n in ["skirt", "body", "scarf"]])
        save(master, os.path.join(ROOT, "walk", "frames", d.upper(),
                                  f"elyra_walk_{d.upper()}_f{f}_512x768.png"))
        cell = cell_of(master)
        save(cell, os.path.join(ROOT, "walk", "frames", d.upper(),
                                f"elyra_walk_{d.upper()}_f{f}_256x384.png"))
        entries.append({"kind": "walk", "dir": d, "frame": f,
                        "method": f"DERIVED-3/4 remap + stride shear of cycle15 {srcd} walk",
                        "master": metrics(master), "cell": metrics(cell),
                        "layers": {n: int((layers[n][..., 3] > 0).sum()) for n in layers}})

# ---------- contact sheets ----------
BG = (16, 16, 24)
def sheet(cols, rows, cw, ch, title, path, cell_fn):
    im = Image.new("RGB", (cols * cw, rows * ch + 34), BG)
    dr = ImageDraw.Draw(im)
    dr.text((8, 8), title, font=ImageFont.truetype(FONT, 19), fill=(235, 230, 210))
    for r in range(rows):
        for c in range(cols):
            img, label, col = cell_fn(r, c)
            x, y = c * cw, 34 + r * ch
            dr.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(70, 70, 90))
            if img is not None:
                im.paste(img, (x + (cw - img.width) // 2, y + 2), img)
            dr.text((x + 5, y + ch - 20), label,
                    font=ImageFont.truetype(FONT_S, 14), fill=col)
    im.save(os.path.join(ROOT, path))

def idle_cell(pose, d, f=0):
    if d in ("s", "n", "w"):
        p = os.path.join(C15, "idle8", "cell256", pose, d, f"elyra_idle{pose}_{d}_f{f}_256x384.png")
        tag, col = "grounded c15", (150, 230, 150)
    else:
        p = os.path.join(ROOT, "idle", "cell256", pose, d, f"elyra_idle{pose}_{d}_f{f}_256x384.png")
        tag = "DERIVED-mirror" if d == "e" else "DERIVED-3/4"
        col = (255, 205, 130)
    return Image.open(p).convert("RGBA"), f"{pose} {d.upper()} {tag}", col

DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
sheet(8, 3, 256, 412, "Elyra idle A/B/C f0 - 8 dirs complete (cell 256x384) - DERIVED = cycle16 candidate, not authored turnaround",
      "contact_idle_8dir_ABC_f0_dark.png",
      lambda r, c: idle_cell("ABC"[r], DIRS8[c]))

sheet(5, 4, 256, 412, "Elyra idle owed dirs f0-f3 (pose A, cell) - se/e/ne/nw/sw DERIVED cycle16",
      "contact_idle_owed_frames_A_dark.png",
      lambda r, c: (lambda t: (t[0], f"A {['se','e','ne','nw','sw'][c].upper()} f{r} {t[1].split()[-1]}", t[2]))(
          idle_cell("A", ["se", "e", "ne", "nw", "sw"][c], r)))

def walk_cell(d, f):
    if d in ("S", "N", "W", "E"):
        p = os.path.join(C15, "walk", "frames", d, f"elyra_walk_{d}_f{f}_256x384.png")
        tag = "mirror c15" if d == "E" else "grounded c15"
        col = (255, 205, 130) if d == "E" else (150, 230, 150)
    else:
        p = os.path.join(ROOT, "walk", "frames", d, f"elyra_walk_{d}_f{f}_256x384.png")
        tag, col = "DERIVED-3/4", (255, 205, 130)
    return Image.open(p).convert("RGBA"), f"{d} f{f} {tag}", col

WDIRS8 = ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]
sheet(8, 8, 256, 412, "Elyra walk 8 dirs x f0-f7 (cell 256x384) - diagonals DERIVED cycle16, E mirror cycle15",
      "contact_walk_8dir_frames_dark.png",
      lambda r, c: walk_cell(WDIRS8[r], c))

# GIF previews, diagonal walk
for d in ["SE", "SW", "NE", "NW"]:
    frames = []
    for f in range(8):
        im = Image.new("RGB", (256, 384), BG)
        spr = Image.open(os.path.join(ROOT, "walk", "frames", d,
                                      f"elyra_walk_{d}_f{f}_256x384.png")).convert("RGBA")
        im.paste(spr, (0, 0), spr); frames.append(im)
    frames[0].save(os.path.join(ROOT, f"preview_walk_{d}.gif"),
                   save_all=True, append_images=frames[1:], duration=120, loop=0)

with open(os.path.join(ROOT, "manifest.json"), "w") as fh:
    json.dump({"cycle": "elyra-8dir-cycle16",
               "status": "CANDIDATE DERIVED - not hand-authored turnaround, not integrated",
               "sources": "cycle15 idle8/walk layers, themselves from locked refs ~/workspace/elyra-res/ "
                          "(front-fixed/back-fixed/side-nocore 512x768 128c)",
               "e_walk": "already built cycle15 as mirror of W; referenced in sheets, not duplicated",
               "entries": entries}, fh, indent=1)
print(f"entries={len(entries)} idle={sum(e['kind']=='idle' for e in entries)} "
      f"walk={sum(e['kind']=='walk' for e in entries)}")
print("max master colours", max(e["master"]["colours"] for e in entries),
      "semi", sum(e["master"]["semi_transparent"] + e["cell"]["semi_transparent"] for e in entries))
print("core px by idle dir", {d: max(e["layers"]["core"] for e in entries
      if e["kind"] == "idle" and e["dir"] == d) for d in ["se", "e", "ne", "nw", "sw"]})
