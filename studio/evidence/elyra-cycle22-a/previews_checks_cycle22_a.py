#!/usr/bin/env python3
"""Cycle22-A previews + maker conformance checks (not independent QC)."""
import hashlib, json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC21 = os.path.join(ROOT, "..", "elyra-cycle21-a")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
MC_ORDER = ("body", "core", "scarf", "halo", "weapon", "effects")
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W]

def load(p):
    return np.array(Image.open(p).convert("RGBA"))

def comp_path(state, d, f, size="512x768"):
    return os.path.join(ROOT, state, d, f"elyra_{state}_{d}_f{f}_{size}.png")

def layer_path(state, d, f, k, size="512x768"):
    return os.path.join(ROOT, state, d, "layers",
                        f"elyra_{state}_{d}_f{f}_{k}_{size}.png")

def recomposite(state, d, f, size):
    shape = (768, 512, 4) if size == "512x768" else (384, 256, 4)
    rec = np.zeros(shape, np.uint8)
    for k in MC_ORDER:
        lay = load(layer_path(state, d, f, k, size))
        m = lay[..., 3] > 0
        rec[m] = lay[m]
    return rec

# ---------------- checks ----------------
checks = {}
# palette canonical
h22 = hashlib.sha256(open(os.path.join(ROOT, "palette_cycle21.json"), "rb").read()).hexdigest()
h21 = hashlib.sha256(open(os.path.join(SRC21, "palette_cycle21.json"), "rb").read()).hexdigest()
checks["palette_byte_identical_to_cycle21a"] = (h22 == h21)
checks["palette_sha256"] = h22

rec_master = rec_cell = total = 0
purple_max = 0.0
blue_front_max = 0
speckle = {}
toggle_hole = {}
for state, nf in STATES.items():
    for d in DIRS:
        for f in range(nf):
            total += 1
            for size, counter in (("512x768", "m"), ("256x384", "c")):
                rec = recomposite(state, d, f, size)
                want = load(comp_path(state, d, f, size))
                if np.array_equal(rec, want):
                    if counter == "m":
                        rec_master += 1
                    else:
                        rec_cell += 1
            comp = load(comp_path(state, d, f)).astype(int)
            op = comp[..., 3] > 0
            r, g, b = comp[..., 0], comp[..., 1], comp[..., 2]
            purple = (op & (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)).sum()
            purple_max = max(purple_max, purple / max(1, op.sum()))
            if d not in ("n", "ne", "nw"):
                blue = (op & (b > 100) & (b > r + 40) & (b > g + 25)
                        & (r <= g + 10)).sum()
                blue_front_max = max(blue_front_max, int(blue))
            for k in MC_ORDER:
                lay = load(layer_path(state, d, f, k))
                lop = lay[..., 3] > 0
                if lop.any():
                    lab, n = ndimage.label(lop)
                    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
                    small = int((sizes < 60).sum())
                    speckle[k] = max(speckle.get(k, 0), small)
            # toggle hole: body underpaint under scarf/core in central torso
            body = load(layer_path(state, d, f, "body"))[..., 3] > 0
            central = (np.abs(XX - 256) < 102) & (YY > 120) & (YY < 560)
            for k in ("scarf", "core"):
                lay = load(layer_path(state, d, f, k))[..., 3] > 0
                m = lay & central
                if m.sum() > 100:
                    cov = (body & m).sum() / m.sum()
                    toggle_hole[k] = min(toggle_hole.get(k, 1.0), float(cov))
checks["frames"] = total
checks["recomposite_exact_master_MC_order"] = f"{rec_master}/{total}"
checks["recomposite_exact_cell_MC_order"] = f"{rec_cell}/{total}"
checks["purple_frac_max"] = round(float(purple_max), 4)
checks["blue_px_front_side_max"] = blue_front_max
checks["speckle_components_lt60px_max_per_layer"] = speckle
checks["body_underpaint_coverage_central_min"] = {
    k: round(v, 4) for k, v in toggle_hole.items()}

def bbox(op):
    ys, xs = np.where(op)
    return [int(xs.min()), int(ys.min()), int(xs.max() + 1), int(ys.max() + 1)]

def head_centroid(comp):
    lum = comp[..., :3].astype(int).mean(2)
    hair = (comp[..., 3] > 0) & (YY > 35) & (YY < 215) & (lum > 105)
    ys, xs = np.where(hair)
    return float(xs.mean()), float(ys.mean())

# diagonal 3/4 metrics: torso near/far asymmetry + eye/core offset
diag = {}
for d in ("se", "sw", "ne", "nw"):
    comp = load(comp_path("idle", d, 0)).astype(int)
    op = comp[..., 3] > 0
    sx = 1 if d in ("se", "ne") else -1
    rows = op[250:380]
    xs = np.where(rows.any(0))[0]
    left_w = 256 - xs.min(); right_w = xs.max() - 256
    near = right_w if sx > 0 else left_w
    far = left_w if sx > 0 else right_w
    r, g, b = comp[..., 0], comp[..., 1], comp[..., 2]
    red = op & (r > 110) & (r > g + 45) & (r > b + 45) & (YY > 82) & (YY < 132)
    lab, n = ndimage.label(red)
    eyes = []
    for i in range(1, n + 1):
        yy, xx = np.where(lab == i)
        if len(xx) >= 8:
            eyes.append([round(float(xx.mean()), 1), int(len(xx))])
    core = load(layer_path("idle", d, 0, "core"))
    core_cx = None
    if (core[..., 3] > 0).any():
        core_cx = round(float(np.where(core[..., 3] > 0)[1].mean()), 1)
    # similarity to frontal/back copy (cycle21 same dir + cardinal)
    a = op
    sims = {}
    for ref_state, ref_d in (("idle", d),):
        ref = load(os.path.join(SRC21, ref_state, ref_d,
                                f"elyra_{ref_state}_{ref_d}_f0_512x768.png"))[..., 3] > 0
        sims["iou_vs_cycle21_same_dir"] = round(
            float((a & ref).sum() / max(1, (a | ref).sum())), 3)
    diag[d] = {"torso_near_far_ratio": round(float(near / max(1, far)), 3),
               "eyes_x_px": eyes, "core_cx": core_cx, **sims}
checks["diagonal_3q"] = diag

# walk stride / arm swing / bob / scarf lag
walk = {}
for d in DIRS:
    feet_sep, bob, scarf_cx, arm_cx = [], [], [], []
    for f in range(8):
        comp = load(comp_path("walk", d, f))
        op = comp[..., 3] > 0
        low = op & (YY > 660)
        lab, n = ndimage.label(low)
        cents = []
        for i in range(1, n + 1):
            ys, xs = np.where(lab == i)
            if len(xs) > 150:
                cents.append(xs.mean())
        feet_sep.append(round(float(max(cents) - min(cents)), 1) if len(cents) > 1 else 0.0)
        bob.append(head_centroid(comp)[1])
        scarf = load(layer_path("walk", d, f, "scarf"))
        m = (scarf[..., 3] > 0) & (YY > 380)
        scarf_cx.append(float(np.where(m)[1].mean()) if m.any() else 256.0)
        body = load(layer_path("walk", d, f, "body"))
        m = (body[..., 3] > 0) & (YY > 380) & (YY < 520) \
            & (np.abs(XX - 256) > 55)
        arm_cx.append(float(np.where(m)[1].mean()) if m.any() else 256.0)
    walk[d] = {"foot_sep_max": max(feet_sep),
               "head_bob_range": round(max(bob) - min(bob), 1),
               "scarf_tail_cx_range": round(max(scarf_cx) - min(scarf_cx), 1),
               "arm_band_cx_range": round(max(arm_cx) - min(arm_cx), 1)}
checks["walk"] = walk

# idle breathing
idle = {}
for d in DIRS:
    hashes, chest_w, head_y = set(), [], []
    for f in range(4):
        p = comp_path("idle", d, f)
        hashes.add(hashlib.sha256(open(p, "rb").read()).hexdigest())
        comp = load(p); op = comp[..., 3] > 0
        xs = np.where(op[240:360].any(0))[0]
        chest_w.append(int(xs.max() - xs.min()))
        head_y.append(head_centroid(comp)[1])
    idle[d] = {"unique": len(hashes), "chest_w_range": max(chest_w) - min(chest_w),
               "head_y_range": round(max(head_y) - min(head_y), 1)}
checks["idle"] = idle

# hurt travel
hurt = {}
for d in DIRS:
    heads = [head_centroid(load(comp_path("hurt", d, f))) for f in range(4)]
    travel = max(math.hypot(x - heads[3][0], y - heads[3][1]) for x, y in heads)
    hurt[d] = {"head_travel_vs_f3": round(travel, 1)}
checks["hurt"] = hurt

# death grounded prone
death = {}
for d in DIRS:
    frames = []
    for f in range(4):
        comp = load(comp_path("death", d, f))
        bb = bbox(comp[..., 3] > 0)
        frames.append({"bbox": bb, "w": bb[2] - bb[0], "h": bb[3] - bb[1]})
    death[d] = frames
checks["death_bbox"] = death

json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks, indent=1)[:4000])

# ---------------- previews ----------------
def bg_canvas(w, h, kind):
    if kind == "dark":
        return Image.new("RGB", (w, h), (16, 17, 24))
    if kind == "light":
        return Image.new("RGB", (w, h), (232, 230, 226))
    if kind == "town":
        im = Image.new("RGB", (w, h), (52, 58, 72))
        dr = ImageDraw.Draw(im)
        for i in range(0, w, 64):
            dr.line([(i, h), (i + 120, int(h * 0.55))], fill=(66, 74, 90), width=2)
        for j in range(int(h * 0.55), h, 42):
            dr.line([(0, j), (w, j)], fill=(66, 74, 90), width=2)
        dr.rectangle([0, 0, w, int(h * 0.55)], fill=(38, 44, 60))
        return im
    im = Image.new("RGB", (w, h), (200, 200, 200))
    dr = ImageDraw.Draw(im)
    for y in range(0, h, 24):
        for x in range(0, w, 24):
            if (x // 24 + y // 24) % 2:
                dr.rectangle([x, y, x + 23, y + 23], fill=(140, 140, 140))
    return im

def sheet(items, cols, kind, out, cell_w=256, cell_h=400, scale=0.5):
    rows = math.ceil(len(items) / cols)
    im = bg_canvas(cols * cell_w, rows * cell_h, kind)
    dr = ImageDraw.Draw(im)
    for i, (label, path) in enumerate(items):
        x, y = (i % cols) * cell_w, (i // cols) * cell_h
        if path and os.path.exists(path):
            sp = Image.open(path).convert("RGBA")
            sp = sp.resize((int(sp.width * scale), int(sp.height * scale)),
                           Image.NEAREST)
            im.paste(sp, (x + (cell_w - sp.width) // 2, y + 16), sp)
        dr.text((x + 6, y + 3), label,
                fill=(255, 255, 255) if kind in ("dark", "town") else (20, 20, 20))
    im.save(os.path.join(ROOT, out))
    print(out, im.size)

for state, nf in STATES.items():
    f = 2 if state != "walk" else 2
    items = [(f"{state} {d} f{f}", comp_path(state, d, f)) for d in DIRS]
    for kind in ("dark", "light", "checker", "town"):
        sheet(items, 8, kind, f"preview_{state}_8dir_{kind}.png")
    seq_dirs = ["s", "se", "e", "ne", "n"]
    items = [(f"{state} {d} f{f}", comp_path(state, d, f))
             for d in seq_dirs for f in range(nf)]
    sheet(items, nf, "dark", f"preview_{state}_sequence_dark.png")
    sheet(items, nf, "town", f"preview_{state}_sequence_town.png")

# diagonal zoom (head/torso crop, 1:1 master crop scaled)
items = []
for d in DIRS:
    items.append((f"idle {d}", comp_path("idle", d, 0)))
sheet(items, 8, "dark", "preview_diag_compare_dark.png", cell_w=300, cell_h=560, scale=0.62)

# before/after diagonals cycle21 vs cycle22
items = []
for d in ("se", "sw", "ne", "nw"):
    items.append((f"c21 {d}", os.path.join(SRC21, "idle", d,
                                           f"elyra_idle_{d}_f0_512x768.png")))
    items.append((f"c22 {d}", comp_path("idle", d, 0)))
sheet(items, 8, "dark", "preview_before_after_diag_dark.png")

# layers sheet: 6 layers + composite, 3 cases
items = []
for state, d, f in (("idle", "se", 0), ("idle", "ne", 0), ("hurt", "s", 1),
                    ("death", "se", 3)):
    for k in MC_ORDER:
        items.append((f"{state}{d} {k}", layer_path(state, d, f, k)))
    items.append((f"{state}{d} COMP", comp_path(state, d, f)))
sheet(items, 7, "dark", "preview_layers_dark.png")
sheet(items, 7, "checker", "preview_layers_checker.png")

# toggle sheet: composite minus each layer (idle se + death se f3)
for state, d, f, tag in (("idle", "se", 0, "idle_se"), ("death", "se", 3, "death_se")):
    tmp_items = []
    for drop in MC_ORDER:
        rec = np.zeros((H, W, 4), np.uint8)
        for k in MC_ORDER:
            if k == drop:
                continue
            lay = load(layer_path(state, d, f, k))
            m = lay[..., 3] > 0
            rec[m] = lay[m]
        p = os.path.join(ROOT, f"_toggle_{tag}_minus_{drop}.png")
        Image.fromarray(rec).save(p)
        tmp_items.append((f"minus {drop}", p))
    tmp_items.append(("full", comp_path(state, d, f)))
    sheet(tmp_items, 7, "dark", f"preview_toggle_{tag}_dark.png")
    for _, p in tmp_items[:-1]:
        os.remove(p)

# GIFs
for state, nf, dur in (("idle", 4, 220), ("walk", 8, 130),
                       ("hurt", 4, 200), ("death", 4, 320)):
    for d in ("s", "se", "e", "ne"):
        frames = []
        for f in range(nf):
            im = bg_canvas(256, 384, "dark")
            sp = Image.open(comp_path(state, d, f)).convert("RGBA") \
                .resize((256, 384), Image.NEAREST)
            im.paste(sp, (0, 0), sp)
            frames.append(im)
        frames[0].save(os.path.join(ROOT, f"preview_{state}_{d}.gif"),
                       save_all=True, append_images=frames[1:],
                       duration=dur, loop=0)
print("previews done")
