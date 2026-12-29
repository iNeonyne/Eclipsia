#!/usr/bin/env python3
"""Cycle25-A previews (all 8 dirs) + maker conformance checks."""
import hashlib, json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC24 = os.path.join(ROOT, "..", "elyra-cycle24-a")
SRC21 = os.path.join(ROOT, "..", "elyra-cycle21-a")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
MC = ("body", "core", "scarf", "halo", "weapon", "effects")
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W]
POSE = json.load(open(os.path.join(ROOT, "pose_metrics.json")))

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
scarf_ghost_max = 0; scarf_max_y = {}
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
            # scarf layer only scarf: non-purple-dominant px = body ghost
            sc = load(layer(state, d, f, "scarf")).astype(int); sop = sc[..., 3] > 0
            ghost = sop & ~((sc[...,2] > sc[...,0]+12) & (sc[...,2] >= sc[...,1]+10))
            scarf_ghost_max = max(scarf_ghost_max, int(ghost.sum()))
            if state == "idle" and sop.any():
                scarf_max_y[d] = max(scarf_max_y.get(d, 0),
                                     int(np.where(sop)[0].max()))
checks["frames"] = total
checks["recomposite_exact_master_MC_order"] = f"{rec_m}/{total}"
checks["recomposite_exact_cell_MC_order"] = f"{rec_c}/{total}"
checks["purple_frac_max"] = round(float(purple_max), 4)
checks["blue_px_front_side_max"] = blue_front
checks["speckle_components_lt60px_max_per_layer"] = speckle
checks["scarf_layer_nonpurple_ghost_px_max"] = scarf_ghost_max
checks["idle_scarf_max_y"] = scarf_max_y

# idle breathing: top-of-head y + chest width + f0->f2 diff
breath = {}
for d in DIRS:
    tops, widths = [], []
    for f in range(4):
        c = load(comp("idle", d, f)); op = c[..., 3] > 0
        body = load(layer("idle", d, f, "body")); bop = body[..., 3] > 0
        tops.append(int(np.where(bop)[0].min()))
        row = np.where(bop[262])[0]
        widths.append(int(row.max()-row.min()+1) if len(row) else 0)
    a0 = load(comp("idle", d, 0)).astype(int); a2 = load(comp("idle", d, 2)).astype(int)
    breath[d] = {"head_top_y": tops, "head_rise_f0_to_f2": tops[0]-tops[2],
                 "chest_width_y262": widths,
                 "diff_px_f0_f2": int((np.abs(a0-a2).sum(2) > 0).sum())}
checks["idle_breathing"] = breath

# spine core: segment count + bbox (3 seg upper back only)
core = {}
for d in ("n", "ne", "nw"):
    c = load(layer("idle", d, 0, "core")); op = c[..., 3] > 0
    lab, n = ndimage.label(op)
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n+1)) if n else []
    ys, xs = np.where(op)
    core[d] = {"components_ge60px": int((np.array(sizes) >= 60).sum()) if n else 0,
               "bbox_y": [int(ys.min()), int(ys.max())],
               "height": int(ys.max()-ys.min()+1)}
checks["spine_core_idle"] = core

# ne/nw feet: grey/blue fragment px below y580
feet = {}
for d in ("ne", "nw"):
    c = load(comp("idle", d, 0)).astype(int); op = c[..., 3] > 0
    frag = op & (YY > 580) & (c[...,2] >= c[...,0]+15) & \
           ((c[...,:3].max(2)-c[...,:3].min(2)) < 60) & (c[...,2] > 70)
    feet[d] = int(frag.sum())
checks["idle_ne_nw_foot_fragment_px"] = feet

# walk separation ALL frames (low-band components) + anchor + arm swing
walk = {}
for d in DIRS:
    seps, anchors = [], []
    for f in range(8):
        c = load(comp("walk", d, f)); op = c[..., 3] > 0
        anchors.append(int(np.where(op)[0].max()))
        low = op & (YY > 660)
        lab, n = ndimage.label(low); cents = []
        for i in range(1, n+1):
            ys, xs = np.where(lab == i)
            if len(xs) > 150: cents.append(xs.mean())
        seps.append(round(float(max(cents)-min(cents)), 1) if len(cents) > 1 else 0.0)
    walk[d] = {"foot_sep_lowband_per_frame": seps,
               "foot_sep_min_all_frames": min(seps),
               "pose_foot_sep_min": min(POSE[f"walk_{d}_f{f}"]["foot_sep"] for f in range(8)),
               "anchor_max_y": anchors,
               "hand_x_range": POSE[f"walk_{d}_hand_x_range"],
               "hand_swing_span": round(POSE[f"walk_{d}_hand_x_range"][1]
                                        - POSE[f"walk_{d}_hand_x_range"][0], 1)}
checks["walk"] = walk
checks["walk_anchor_exact_735_all_frames"] = all(
    v == 735 for d in DIRS for v in walk[d]["anchor_max_y"])
checks["walk_diagonal_sep_min_all_frames"] = {
    d: walk[d]["foot_sep_min_all_frames"] for d in ("se", "sw", "ne", "nw")}

# hurt clutch chest not waist + recoil
hurt = {}
for d in DIRS:
    ys = [POSE[f"hurt_{d}_f{f}"]["clutch_hand"][1] for f in range(4)]
    hurt[d] = {"clutch_hand_y": ys, "waist_y_ref": 340,
               "recoil_dx_head": [POSE[f"hurt_{d}_f{f}"]["recoil_dx_head"]
                                  for f in range(4)],
               "effects_px": sum(int((load(layer("hurt", d, f, "effects"))[...,3] > 0).sum())
                                 for f in range(4))}
checks["hurt"] = hurt
checks["hurt_clutch_max_y_all"] = max(v for d in DIRS for v in hurt[d]["clutch_hand_y"])

# death heights monotonic, bottom anchor, halo-neck distance f3
death = {}
for d in DIRS:
    hs, bots = [], []
    for f in range(4):
        c = load(comp("death", d, f)); op = c[..., 3] > 0
        ys, xs = np.where(op)
        hs.append(int(ys.max()-ys.min()+1)); bots.append(int(ys.max()))
    death[d] = {"height_per_frame": hs,
                "height_monotonic_falling": all(hs[i] > hs[i+1] for i in range(3)),
                "bottom_max_y": bots,
                "halo_neck_dist_f3_pose": POSE[f"death_{d}_f3"]["halo_neck_dist"]}
checks["death"] = death

json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks, indent=1))

# ---------------- previews ----------------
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
    items = [(f"{state} {d} f{f}", comp(state, d, f))
             for d in DIRS for f in range(nf)]
    sheet(items, nf, "dark", f"preview_{state}_sequence_dark.png")
    sheet(items, nf, "town", f"preview_{state}_sequence_town.png")

items = [(f"idle {d} f{f}", comp("idle", d, f)) for d in ("e", "w") for f in range(4)]
sheet(items, 4, "dark", "preview_turnaround_ew_dark.png")
items = []
for state, d, f in (("hurt", "s", 1), ("hurt", "e", 1), ("death", "s", 1),
                    ("death", "s", 3), ("walk", "ne", 2), ("walk", "se", 6),
                    ("idle", "n", 2), ("idle", "nw", 0)):
    items.append((f"c24 {state}{d}f{f}", os.path.join(
        SRC24, state, d, f"elyra_{state}_{d}_f{f}_512x768.png")))
    items.append((f"c25 {state}{d}f{f}", comp(state, d, f)))
sheet(items, 4, "dark", "preview_before_after_dark.png")

items = []
for state, d, f in (("idle", "n", 2), ("walk", "ne", 2),
                    ("hurt", "s", 1), ("death", "se", 3)):
    for k in MC:
        items.append((f"{state}{d} {k}", layer(state, d, f, k)))
    items.append((f"{state}{d} COMP", comp(state, d, f)))
sheet(items, 7, "dark", "preview_layers_dark.png")
sheet(items, 7, "checker", "preview_layers_checker.png")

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

files = []
for base, _, names in os.walk(ROOT):
    for n in sorted(names):
        if n.endswith((".png", ".gif")):
            files.append(os.path.relpath(os.path.join(base, n), ROOT))
json.dump({"frames": total, "png_gif_count": len(files), "files": files},
          open(os.path.join(ROOT, "manifest.json"), "w"), indent=1)
print("manifest", len(files))
