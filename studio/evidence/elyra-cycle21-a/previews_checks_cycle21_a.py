#!/usr/bin/env python3
"""Cycle21-a previews (dark/light/checker/town-mock) + criteria checks."""
import hashlib, json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}; DIAG = {"se", "ne", "nw", "sw"}
STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
pal = {tuple(c) for c in json.load(open(os.path.join(ROOT, "palette_cycle21.json")))["colours_rgb"]}

def load(p): return np.array(Image.open(p).convert("RGBA"))
def path(state, d, f, suf="512x768"):
    return os.path.join(ROOT, state, d, f"elyra_{state}_{d}_f{f}_{suf}.png")
def layer_path(state, d, f, k, suf="512x768"):
    return os.path.join(ROOT, state, d, "layers", f"elyra_{state}_{d}_f{f}_{k}_{suf}.png")
def is_blue(r, g, b): return (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)
def is_purple(r, g, b): return (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)

checks = {"criteria": {}, "states": {}, "failures": []}

# ---- per-frame / layer checks
for state, nf in STATES.items():
    agg = {"frames": 0, "feet_bottom": set(), "off_palette_px": 0, "semi_px": 0,
           "purple_pct_max": 0, "blue_frontside_max": 0, "blue_back_min": 10**9,
           "recon_exact_master": 0, "recon_exact_cell": 0,
           "body_purple_px": 0, "body_blue_px": 0, "scarf_halo_core_overlap_px": 0,
           "halo_ring_px_range": [10**9, 0], "core_frontside_px_max": 0,
           "edge_dark_frac_max": 0, "edge_lum_median_min": 10**9,
           "detached_max": 0, "layer_files": 0, "cell_feet_bottom": set(),
           "core_bbox_h_max": 0, "body_scarf_overlap_pct_max": 0,
           "halo_components_max": 0, "head_top_range_max": 0}
    for d in DIRS:
        for f in range(nf):
            a = load(path(state, d, f)); op = a[..., 3] > 128
            agg["frames"] += 1
            ys, xs = np.where(op)
            agg["feet_bottom"].add(int(ys.max() + 1))
            agg["semi_px"] += int(((a[..., 3] > 0) & (a[..., 3] < 255)).sum())
            uniq, cnts = np.unique(a[op][:, :3], axis=0, return_counts=True)
            agg["off_palette_px"] += int(sum(int(n) for x, n in zip(uniq, cnts)
                                             if tuple(x) not in pal))
            r, g, b = (a[..., i].astype(int) for i in range(3))
            blue = int((op & is_blue(r, g, b)).sum())
            pur = int((op & is_purple(r, g, b)).sum())
            agg["purple_pct_max"] = max(agg["purple_pct_max"],
                                        round(100 * pur / max(op.sum(), 1), 2))
            if d in BACK: agg["blue_back_min"] = min(agg["blue_back_min"], blue)
            else: agg["blue_frontside_max"] = max(agg["blue_frontside_max"], blue)
            edge = op & ~ndimage.binary_erosion(op)
            lum = a[..., :3].astype(int).mean(2)
            agg["edge_dark_frac_max"] = max(agg["edge_dark_frac_max"],
                                            round(float((lum[edge] < 40).mean()), 3))
            agg["edge_lum_median_min"] = min(agg["edge_lum_median_min"],
                                             float(np.median(lum[edge])))
            lab, n = ndimage.label(op)
            if n > 1:
                sizes = sorted((int((lab == i).sum()) for i in range(1, n + 1)),
                               reverse=True)
                # halo is legitimately detached; second-largest beyond halo
                agg["detached_max"] = max(agg["detached_max"],
                                          sizes[2] if len(sizes) > 2 else 0)
            for suf in ("512x768", "256x384"):
                lays = {k: load(layer_path(state, d, f, k, suf))
                        for k in ("body", "scarf", "halo", "core")}
                agg["layer_files"] += 4
                rec = lays["body"].copy()
                for k in ("scarf", "core", "halo"):
                    m = lays[k][..., 3] > 0; rec[m] = lays[k][m]
                if np.array_equal(rec, load(path(state, d, f, suf))):
                    agg["recon_exact_master" if suf == "512x768"
                        else "recon_exact_cell"] += 1
                if suf == "512x768":
                    body = lays["body"]; bop = body[..., 3] > 0
                    br, bg, bb = (body[..., i].astype(int) for i in range(3))
                    agg["body_purple_px"] += int((bop & is_purple(br, bg, bb)).sum())
                    agg["body_blue_px"] += int((bop & is_blue(br, bg, bb)).sum())
                    masks = {k: lays[k][..., 3] > 0 for k in ("scarf", "halo", "core")}
                    agg["scarf_halo_core_overlap_px"] += int(
                        (masks["scarf"] & masks["halo"]).sum() +
                        (masks["scarf"] & masks["core"]).sum() +
                        (masks["halo"] & masks["core"]).sum())
                    hp = int(masks["halo"].sum())
                    agg["halo_ring_px_range"] = [min(agg["halo_ring_px_range"][0], hp),
                                                 max(agg["halo_ring_px_range"][1], hp)]
                    if d not in BACK:
                        agg["core_frontside_px_max"] = max(
                            agg["core_frontside_px_max"], int(masks["core"].sum()))
                    if masks["core"].any():
                        yy = np.where(masks["core"])[0]
                        agg["core_bbox_h_max"] = max(agg["core_bbox_h_max"],
                                                     int(yy.max() - yy.min() + 1))
                    scarf_px = int(masks["scarf"].sum())
                    if scarf_px:
                        ov = int(((lays["body"][..., 3] > 0) & masks["scarf"]).sum())
                        agg["body_scarf_overlap_pct_max"] = max(
                            agg["body_scarf_overlap_pct_max"],
                            round(100 * ov / scarf_px, 1))
                    _, nh = ndimage.label(masks["halo"])
                    agg["halo_components_max"] = max(agg["halo_components_max"], nh)
                else:
                    cell = load(path(state, d, f, suf))
                    agg["cell_feet_bottom"].add(
                        int(np.where(cell[..., 3] > 0)[0].max() + 1))
    agg["feet_bottom"] = sorted(agg["feet_bottom"])
    agg["cell_feet_bottom"] = sorted(agg["cell_feet_bottom"])
    checks["states"][state] = agg

# ---- diag width / head (idle f0)
def band_width(a, y0, y1):
    xs = np.where((a[y0:y1, :, 3] > 0).any(0))[0]
    return int(xs.max() - xs.min() + 1)
widths = {}
for d in DIRS:
    a = load(path("idle", d, 0))
    widths[d] = {"head_60_170": band_width(a, 60, 170),
                 "torso_240_360": band_width(a, 240, 360),
                 "bbox": band_width(a, 0, 768)}
card_torso = (widths["s"]["torso_240_360"] + widths["n"]["torso_240_360"]) / 2
head_med = float(np.median([widths[d]["head_60_170"] for d in DIRS]))
checks["widths_idle_f0"] = widths
checks["criteria"]["diag_torso_width_pct_vs_cardinal"] = {
    d: round(100 * (widths[d]["torso_240_360"] / card_torso - 1), 1) for d in DIAG}
checks["criteria"]["head_width_pct_vs_median"] = {
    d: round(100 * (widths[d]["head_60_170"] / head_med - 1), 1) for d in DIRS}

# ---- sequences: diffs, duplicates, head/foot joints
def head_centroid(a):
    lum = a[..., :3].astype(int).mean(2)
    hair = (a[..., 3] > 0) & (np.mgrid[0:768, 0:512][0] > 35) & \
           (np.mgrid[0:768, 0:512][0] < 210) & (lum > 105)
    ys, xs = np.where(hair)
    return float(xs.mean()), float(ys.mean())
def foot_halves(a):
    op = a[..., 3] > 0
    out = []
    for lo, hi in ((0, 256), (256, 512)):
        sub = op[640:, lo:hi]
        ys, xs = np.where(sub)
        out.append((float(xs.mean() + lo), float(ys.mean() + 640)) if len(xs) else (0, 0))
    return out
seq = {}
for state, nf in STATES.items():
    seq[state] = {}
    for d in DIRS:
        frames = [load(path(state, d, f)) for f in range(nf)]
        hashes = [hashlib.sha256(fr.tobytes()).hexdigest()[:12] for fr in frames]
        diffs = []
        pairs = [(i, i + 1) for i in range(nf - 1)]
        if state in ("idle", "walk"):
            pairs.append((nf - 1, 0))
        for i, j in pairs:
            x, y = frames[i], frames[j]
            diffs.append(int(((x[..., 3] > 0) != (y[..., 3] > 0)).sum() +
                             (np.abs(x[..., :3].astype(int) -
                                     y[..., :3].astype(int)).sum(2) > 60).sum()))
        heads = [head_centroid(fr) for fr in frames]
        tops = [int(np.where(fr[..., 3] > 0)[0].min()) for fr in frames]
        head_travel = max(float(np.hypot(h[0] - heads[0][0], h[1] - heads[0][1]))
                          for h in heads)
        feet = [foot_halves(fr) for fr in frames]
        foot_sep = [round(float(np.hypot(a[0] - b[0], a[1] - b[1])), 1)
                    for a, b in feet]
        seq[state][d] = {"hashes_unique": len(set(hashes)), "diffs": diffs,
                         "diff_ratio_max_min": round(max(diffs) / max(min(diffs), 1), 2),
                         "head_travel_px": round(head_travel, 1),
                         "foot_sep_px": foot_sep, "foot_sep_max": max(foot_sep),
                         "foot_sep_range": round(max(foot_sep) - min(foot_sep), 1),
                         "bbox_tops": tops}
checks["sequences"] = seq
checks["criteria"]["idle_no_duplicates"] = all(
    seq["idle"][d]["hashes_unique"] == 4 for d in DIRS)
checks["criteria"]["walk_foot_sep_max_min_over_dirs"] = min(
    seq["walk"][d]["foot_sep_max"] for d in DIRS)
checks["criteria"]["hurt_head_travel_min_over_dirs"] = min(
    seq["hurt"][d]["head_travel_px"] for d in DIRS)
checks["criteria"]["death_head_travel_min_over_dirs"] = min(
    seq["death"][d]["head_travel_px"] for d in DIRS)

# halo interior: dark disc pixels inside ring inner ellipse (idle, all dirs)
disc_max = 0
for d in DIRS:
    a = load(path("idle", d, 0)); halo = load(layer_path("idle", d, 0, "halo"))
    ys, xs = np.where(halo[..., 3] > 0)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    yy, xx = np.mgrid[0:768, 0:512]
    inner = ((xx - cx) / 44) ** 2 + ((yy - cy) / 13) ** 2 < 1
    lum = a[..., :3].astype(int).mean(2)
    disc_max = max(disc_max, int((inner & (a[..., 3] > 0) & (lum < 60)).sum()))
checks["criteria"]["halo_interior_dark_disc_px_max_idle"] = disc_max

for state, agg in checks["states"].items():
    if agg["off_palette_px"] or agg["semi_px"] or agg["body_purple_px"] or \
       agg["scarf_halo_core_overlap_px"] or agg["purple_pct_max"] >= 15 or \
       agg["recon_exact_master"] != agg["frames"] or \
       agg["recon_exact_cell"] != agg["frames"]:
        checks["failures"].append(state)
json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks, indent=1))

# ---------- previews ----------
def bg_canvas(w, h, kind):
    if kind == "dark":
        return Image.new("RGB", (w, h), (16, 17, 24))
    if kind == "light":
        return Image.new("RGB", (w, h), (232, 230, 224))
    if kind == "checker":
        im = Image.new("RGB", (w, h), (255, 255, 255))
        dr = ImageDraw.Draw(im)
        for y in range(0, h, 16):
            for x in range(0, w, 16):
                if (x // 16 + y // 16) % 2:
                    dr.rectangle([x, y, x + 15, y + 15], fill=(185, 185, 190))
        return im
    # town mock: warm dusk gradient, building silhouettes, cobble ground (mock, not in-engine)
    im = Image.new("RGB", (w, h), (58, 48, 62))
    dr = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h
        dr.line([(0, y), (w, y)], fill=(int(88 - 40 * t), int(66 - 26 * t),
                                        int(84 - 30 * t)))
    for i, (bx, bw, bh) in enumerate([(0, 150, 300), (170, 120, 240), (320, 170, 330),
                                      (520, 130, 260), (680, 180, 310), (880, 140, 250),
                                      (1040, 200, 320), (1280, 160, 270), (1470, 220, 330)]):
        bx = bx * w // 1700; bw = bw * w // 1700
        dr.rectangle([bx, h - 150 - bh * h // 640, bx + bw, h - 150],
                     fill=(44, 38, 52))
        for wy in range(h - 140 - bh * h // 640, h - 180, 42):
            for wx in range(bx + 14, bx + bw - 14, 34):
                if (wx + wy) % 3:
                    dr.rectangle([wx, wy, wx + 12, wy + 18], fill=(214, 164, 74))
    dr.rectangle([0, h - 150, w, h], fill=(52, 48, 58))
    for y in range(h - 150, h, 22):
        dr.line([(0, y), (w, y)], fill=(38, 35, 44))
    for x in range(0, w, 46):
        dr.line([(x, h - 150), (x - 30, h)], fill=(38, 35, 44))
    return im

def sheet(items, cols, cw, ch, out, kind="dark"):
    rows = (len(items) + cols - 1) // cols
    im = bg_canvas(cols * cw, rows * ch, kind)
    dr = ImageDraw.Draw(im)
    label_col = (30, 30, 36) if kind == "light" else (225, 225, 235)
    for i, (label, p) in enumerate(items):
        x, y = (i % cols) * cw, (i // cols) * ch
        spr = Image.open(p).convert("RGBA")
        spr.thumbnail((cw - 10, ch - 34))
        im.paste(spr, (x + (cw - spr.width) // 2, y + 28), spr)
        dr.text((x + 7, y + 8), label, fill=label_col)
    im.save(os.path.join(ROOT, out), optimize=True)
    print(out)

for state, nf in STATES.items():
    f = {"idle": 2, "walk": 2, "hurt": 1, "death": 1}[state]
    items = [(f"{state} {d} f{f}", path(state, d, f)) for d in DIRS]
    for kind in ("dark", "light", "checker", "town"):
        sheet(items, 8, 212, 400, f"preview_{state}_8dir_{kind}.png", kind)
    sheet([(f"{state} {d} f{ff}", path(state, d, ff))
           for d in ("s", "e", "n") for ff in range(nf)],
          nf, 212, 400, f"preview_{state}_sequence_dark.png", "dark")
    sheet([(f"{state} {d} f{ff}", path(state, d, ff))
           for d in ("s", "e") for ff in range(nf)],
          nf, 212, 400, f"preview_{state}_sequence_town.png", "town")
# death full sequence all dirs
sheet([(f"death {d} f{f}", path("death", d, f)) for d in DIRS for f in range(4)],
      4, 212, 400, "preview_death_all_dark.png", "dark")
# layers toggle: s + n, idle f2 / hurt f1 / walk e f2
items = []
for state, d, f in (("idle", "s", 2), ("idle", "n", 2), ("hurt", "s", 1), ("walk", "e", 2)):
    for k in ("body", "scarf", "halo", "core"):
        items.append((f"{state} {d} {k}", layer_path(state, d, f, k)))
    items.append((f"{state} {d} COMPOSITE", path(state, d, f)))
sheet(items, 5, 212, 400, "preview_layers_checker.png", "checker")
sheet(items, 5, 212, 400, "preview_layers_dark.png", "dark")
# halo + hurt zooms on checker (nearest)
for name, p, box in [
        ("preview_halo_zoom_checker.png", path("idle", "s", 2), (150, 0, 380, 230)),
        ("preview_halo_zoom_n_checker.png", path("idle", "n", 2), (150, 0, 380, 230)),
        ("preview_hurt_zoom_checker.png", path("hurt", "s", 1), (120, 120, 420, 560))]:
    spr = Image.open(p).convert("RGBA").crop(box)
    canvas = bg_canvas(spr.width * 3, spr.height * 3, "checker")
    spr = spr.resize((spr.width * 3, spr.height * 3), Image.NEAREST)
    canvas.paste(spr, (0, 0), spr)
    canvas.save(os.path.join(ROOT, name), optimize=True)
    print(name)
# before/after diagonal + dark separation (cycle20 vs cycle21)
src20 = os.path.join(ROOT, "..", "elyra-cycle20")
items = []
for d in ("se", "nw", "sw", "s"):
    items.append((f"c20 idle {d}", os.path.join(src20, "idle", d,
                                                f"elyra_idle_{d}_f0_512x768.png")))
    items.append((f"c21 idle {d}", path("idle", d, 2)))
sheet(items, 8, 212, 400, "preview_before_after_dark.png", "dark")
# GIFs idle/walk s+e on dark
for state, nf in (("idle", 4), ("walk", 8)):
    for d in ("s", "e", "se"):
        frames = []
        for f in range(nf):
            canvas = bg_canvas(256, 384, "dark")
            spr = Image.open(path(state, d, f, "256x384")).convert("RGBA")
            canvas.paste(spr, (0, 0), spr)
            frames.append(canvas)
        frames[0].save(os.path.join(ROOT, f"preview_{state}_{d}.gif"),
                       save_all=True, append_images=frames[1:],
                       duration=160 if state == "walk" else 280, loop=0)
        print(f"preview_{state}_{d}.gif")
print("previews done")
