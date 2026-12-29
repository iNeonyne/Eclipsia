#!/usr/bin/env python3
"""Cycle24-A previews (all 8 dirs) + maker conformance checks."""
import hashlib, json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC23 = os.path.join(ROOT, "..", "elyra-cycle23-a")
SRC21 = os.path.join(ROOT, "..", "elyra-cycle21-a")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
MC = ("body", "core", "scarf", "halo", "weapon", "effects")
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W]

def load(p): return np.array(Image.open(p).convert("RGBA"))
def comp(state, d, f, size="512x768"):
    return os.path.join(ROOT, state, d, f"elyra_{state}_{d}_f{f}_{size}.png")
def layer(state, d, f, k, size="512x768"):
    return os.path.join(ROOT, state, d, "layers",
                        f"elyra_{state}_{d}_f{f}_{k}_{size}.png")

checks = {}
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
checks["palette_byte_identical_to_cycle21a"] = \
    h(os.path.join(ROOT, "palette_cycle21.json")) == \
    h(os.path.join(SRC21, "palette_cycle21.json"))
checks["palette_sha256"] = h(os.path.join(ROOT, "palette_cycle21.json"))

rec_m = rec_c = total = 0
purple_max = 0.0; blue_front = 0; speckle = {}
for state, nf in STATES.items():
    for d in DIRS:
        for f in range(nf):
            total += 1
            for size, is_m in (("512x768", True), ("256x384", False)):
                shape = (768, 512, 4) if is_m else (384, 256, 4)
                rec = np.zeros(shape, np.uint8)
                for k in MC:
                    lay = load(layer(state, d, f, k, size))
                    m = lay[..., 3] > 0; rec[m] = lay[m]
                if np.array_equal(rec, load(comp(state, d, f, size))):
                    if is_m: rec_m += 1
                    else: rec_c += 1
            c = load(comp(state, d, f)).astype(int); op = c[..., 3] > 0
            r, g, b = c[..., 0], c[..., 1], c[..., 2]
            purple = (op & (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)).sum()
            purple_max = max(purple_max, purple / max(1, op.sum()))
            if d not in ("n", "ne", "nw"):
                blue_front = max(blue_front, int(
                    (op & (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)).sum()))
            for k in MC:
                lay = load(layer(state, d, f, k)); lop = lay[..., 3] > 0
                if lop.any():
                    lab, n = ndimage.label(lop)
                    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
                    speckle[k] = max(speckle.get(k, 0), int((sizes < 60).sum()))
checks["frames"] = total
checks["recomposite_exact_master_MC_order"] = f"{rec_m}/{total}"
checks["recomposite_exact_cell_MC_order"] = f"{rec_c}/{total}"
checks["purple_frac_max"] = round(float(purple_max), 4)
checks["blue_px_front_side_max"] = blue_front
checks["speckle_components_lt60px_max_per_layer"] = speckle

# idle kept: byte-identical except w
same = diff = 0
for d in DIRS:
    for f in range(4):
        if h(comp("idle", d, f)) == h(os.path.join(
                SRC23, "idle", d, f"elyra_idle_{d}_f{f}_512x768.png")):
            same += 1
        else:
            diff += 1
checks["idle_master_byte_identical_to_cycle23"] = f"{same}/32"

# e/w skirt+scarf mirror exactness (idle+walk)
ew = {}
for state, nf in (("idle", 4), ("walk", 8)):
    scarf_diff = skirt_diff = 0
    for f in range(nf):
        e = load(layer(state, "e", f, "scarf"))[:, ::-1]
        w = load(layer(state, "w", f, "scarf"))
        scarf_diff = max(scarf_diff, int(((e[..., 3] > 0) != (w[..., 3] > 0)).sum()))
        eb = load(layer(state, "e", f, "body"))[:, ::-1]
        wb = load(layer(state, "w", f, "body"))
        zone = (XX >= 300) & (YY >= 345) & (YY <= 640) if state == "walk" \
            else (XX >= 292) & (YY >= 345) & (YY <= 645)
        skirt_diff = max(skirt_diff, int(
            (((eb[..., 3] > 0) != (wb[..., 3] > 0)) & zone).sum()))
    ew[state] = {"scarf_mirror_diff_px_max": scarf_diff,
                 "skirt_zone_mirror_diff_px_max": skirt_diff}
checks["ew_turnaround_consistency"] = ew

# walk boot separation (low band components) + grey fragments leg zone
walk = {}
for d in DIRS:
    seps, grey_max = [], 0
    for f in range(8):
        c = load(comp("walk", d, f)); op = c[..., 3] > 0
        low = op & (YY > 660)
        lab, n = ndimage.label(low); cents = []
        for i in range(1, n + 1):
            ys, xs = np.where(lab == i)
            if len(xs) > 150: cents.append(xs.mean())
        seps.append(round(float(max(cents) - min(cents)), 1) if len(cents) > 1 else 0.0)
        a = c.astype(int)
        grey = op & (YY > 500) & (a[..., 2] >= a[..., 0] + 15) & \
               ((a[..., :3].max(2) - a[..., :3].min(2)) < 45) & (a[..., 2] > 80)
        grey_max = max(grey_max, int(grey.sum()))
    walk[d] = {"foot_sep_per_frame": seps, "foot_sep_max": max(seps),
               "grey_fragment_px_legzone_max": grey_max}
checks["walk"] = walk

# hurt: effects empty, steel blade px, clutch glove in chest zone
hurt = {}
for d in DIRS:
    eff = steel_max = 0
    for f in range(4):
        eff += int((load(layer("hurt", d, f, "effects"))[..., 3] > 0).sum())
        c = load(comp("hurt", d, f)).astype(int); op = c[..., 3] > 0
        steel = op & (YY > 210) & (YY < 520) & (c[..., 2] >= c[..., 0] + 18) & \
                ((c[..., :3].max(2) - c[..., :3].min(2)) < 50) & \
                (c[..., :3].mean(2) > 85) & (c[..., :3].mean(2) < 190)
        steel_max = max(steel_max, int(steel.sum()))
    hurt[d] = {"effects_px_total": eff, "steel_grey_px_max": steel_max}
checks["hurt"] = hurt

# death bbox + head height (no elongation: hair bbox h f1/f2 vs idle)
death = {}
for d in DIRS:
    frames = []
    for f in range(4):
        c = load(comp("death", d, f)); op = c[..., 3] > 0
        ys, xs = np.where(op)
        frames.append({"bbox": [int(xs.min()), int(ys.min()),
                                int(xs.max() + 1), int(ys.max() + 1)],
                       "w": int(xs.max() - xs.min() + 1),
                       "h": int(ys.max() - ys.min() + 1)})
    death[d] = frames
checks["death_bbox"] = death


# cycle24: walk anchor exact + e/w separation, hurt clutch, death heights
anchor={}
for d in DIRS:
    maxys=[]; 
    for f in range(8):
        c=load(comp("walk",d,f)); ys=np.where(c[...,3]>0)[0]
        maxys.append(int(ys.max()))
    anchor[d]=maxys
checks["walk_foot_anchor_max_y_per_frame"]=anchor
checks["walk_anchor_exact_735_all_frames"]=all(v==735 for vs in anchor.values() for v in vs)
checks["ew_foot_sep_min_nonzero"]={d:min(v for v in walk[d]["foot_sep_per_frame"] if v>0) for d in ("e","w")}
clutch={}
for d in DIRS:
    glove=[]
    for f in range(4):
        c=load(comp("hurt",d,f)).astype(int); op=c[...,3]>0
        zone=op&(YY>240)&(YY<360)&(XX>120)&(XX<392)
        dark=zone&(c[...,:3].mean(2)<45)
        glove.append(int(dark.sum()))
    clutch[d]=glove
checks["hurt_dark_glove_px_chest_zone"]=clutch
checks["death_height_per_frame"]={d:[fr["h"] for fr in death[d]] for d in DIRS}
checks["death_bottom_max_y"]={}
for d in DIRS:
    checks["death_bottom_max_y"][d]=[int(np.where(load(comp("death",d,f))[...,3]>0)[0].max()) for f in range(4)]

json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in checks.items() if k != "death_bbox"}, indent=1))

# ---------------- previews: all 8 dirs ----------------
def bg(w, h, kind):
    if kind == "dark": return Image.new("RGB", (w, h), (16, 17, 24))
    if kind == "light": return Image.new("RGB", (w, h), (232, 230, 226))
    if kind == "town":
        im = Image.new("RGB", (w, h), (52, 58, 72)); dr = ImageDraw.Draw(im)
        for i in range(0, w, 64):
            dr.line([(i, h), (i + 120, int(h * 0.55))], fill=(66, 74, 90), width=2)
        for j in range(int(h * 0.55), h, 42):
            dr.line([(0, j), (w, j)], fill=(66, 74, 90), width=2)
        dr.rectangle([0, 0, w, int(h * 0.55)], fill=(38, 44, 60))
        return im
    im = Image.new("RGB", (w, h), (200, 200, 200)); dr = ImageDraw.Draw(im)
    for y in range(0, h, 24):
        for x in range(0, w, 24):
            if (x // 24 + y // 24) % 2:
                dr.rectangle([x, y, x + 23, y + 23], fill=(140, 140, 140))
    return im

def sheet(items, cols, kind, out, cell_w=256, cell_h=400, scale=0.5):
    rows = math.ceil(len(items) / cols)
    im = bg(cols * cell_w, rows * cell_h, kind); dr = ImageDraw.Draw(im)
    for i, (label, path) in enumerate(items):
        x, y = (i % cols) * cell_w, (i // cols) * cell_h
        if path and os.path.exists(path):
            sp = Image.open(path).convert("RGBA")
            sp = sp.resize((int(sp.width * scale), int(sp.height * scale)),
                           Image.NEAREST)
            im.paste(sp, (x + (cell_w - sp.width) // 2, y + 16), sp)
        dr.text((x + 6, y + 3), label,
                fill=(255, 255, 255) if kind in ("dark", "town") else (20, 20, 20))
    im.save(os.path.join(ROOT, out)); print(out, im.size)

for state, nf in STATES.items():
    f = 2
    items = [(f"{state} {d} f{f}", comp(state, d, f)) for d in DIRS]
    for kind in ("dark", "light", "checker", "town"):
        sheet(items, 8, kind, f"preview_{state}_8dir_{kind}.png")
    # full sequence: all 8 dirs x all frames
    items = [(f"{state} {d} f{f}", comp(state, d, f))
             for d in DIRS for f in range(nf)]
    sheet(items, nf, "dark", f"preview_{state}_sequence_dark.png")
    sheet(items, nf, "town", f"preview_{state}_sequence_town.png")

# turnaround e/w + before/after fixed areas
items = [(f"idle {d} f{f}", comp("idle", d, f)) for d in ("e", "w") for f in range(4)]
sheet(items, 4, "dark", "preview_turnaround_ew_dark.png")
items = []
for state, d, f in (("death", "s", 1), ("death", "s", 2), ("walk", "ne", 2),
                    ("walk", "se", 2), ("hurt", "s", 1), ("hurt", "e", 1)):
    items.append((f"c22 {state}{d}f{f}", os.path.join(
        SRC23, state, d, f"elyra_{state}_{d}_f{f}_512x768.png")))
    items.append((f"c24 {state}{d}f{f}", comp(state, d, f)))
sheet(items, 4, "dark", "preview_before_after_dark.png")

# layers + toggle
items = []
for state, d, f in (("idle", "se", 0), ("walk", "ne", 2),
                    ("hurt", "s", 1), ("death", "se", 2)):
    for k in MC:
        items.append((f"{state}{d} {k}", layer(state, d, f, k)))
    items.append((f"{state}{d} COMP", comp(state, d, f)))
sheet(items, 7, "dark", "preview_layers_dark.png")
sheet(items, 7, "checker", "preview_layers_checker.png")

# GIFs: every state x every direction
for state, nf, dur in (("idle", 4, 220), ("walk", 8, 130),
                       ("hurt", 4, 200), ("death", 4, 320)):
    for d in DIRS:
        frames = []
        for f in range(nf):
            im = bg(256, 384, "dark")
            sp = Image.open(comp(state, d, f)).convert("RGBA") \
                .resize((256, 384), Image.NEAREST)
            im.paste(sp, (0, 0), sp); frames.append(im)
        frames[0].save(os.path.join(ROOT, f"preview_{state}_{d}.gif"),
                       save_all=True, append_images=frames[1:],
                       duration=dur, loop=0)
print("previews done")

# manifest
files = []
for base, _, names in os.walk(ROOT):
    for n in sorted(names):
        if n.endswith((".png", ".gif")):
            p = os.path.relpath(os.path.join(base, n), ROOT)
            files.append(p)
json.dump({"frames": total, "png_gif_count": len(files), "files": files},
          open(os.path.join(ROOT, "manifest.json"), "w"), indent=1)
print("manifest", len(files))
