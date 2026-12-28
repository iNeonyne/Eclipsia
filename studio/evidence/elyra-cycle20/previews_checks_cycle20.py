#!/usr/bin/env python3
"""Cycle20 previews + own conformance checks (candidate, look NOT RUN)."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "attack": 6, "hurt": 4}
pal = {tuple(c) for c in json.load(open(os.path.join(ROOT, "palette_cycle20.json")))["colours_rgb"]}

def load(p): return np.array(Image.open(p).convert("RGBA"))
def is_blue(r, g, b): return b > 100 and b > r + 40 and b > g + 25 and r <= g + 10
def is_purple(r, g, b): return r > 50 and b > r + 10 and b > g + 30 and r > g

checks = {"palette_colours": len(pal), "states": {}, "failures": []}
for state, nf in STATES.items():
    agg = {"frames": 0, "feet_bottom_master": set(), "max_detached_idle": 0,
           "blue_frontside_max": 0, "blue_back_min": 10**9, "purple_pct_max": 0,
           "off_palette_px": 0, "semi_alpha_px": 0, "layer_files": 0,
           "core_px_frontside": 0, "weapon_px_idle_walk_hurt": 0}
    for d in DIRS:
        for f in range(nf):
            base = f"elyra_{state}_{d}_f{f}"
            a = load(os.path.join(ROOT, state, d, base + "_512x768.png"))
            c = load(os.path.join(ROOT, state, d, base + "_256x384.png"))
            assert a.shape == (768, 512, 4) and c.shape == (384, 256, 4), base
            op = a[..., 3] > 128
            ys, xs = np.where(op)
            agg["frames"] += 1
            agg["feet_bottom_master"].add(int(ys.max() + 1))
            agg["semi_alpha_px"] += int(((a[..., 3] > 0) & (a[..., 3] < 255)).sum())
            uniq, cnts = np.unique(a[op][:, :3], axis=0, return_counts=True)
            agg["off_palette_px"] += int(sum(int(n) for x, n in zip(uniq, cnts)
                                             if tuple(x) not in pal))
            r, g, b = (a[..., i].astype(int) for i in range(3))
            blue = int((op & (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)).sum())
            pur = int((op & (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)).sum())
            agg["purple_pct_max"] = max(agg["purple_pct_max"], round(100 * pur / op.sum(), 2))
            if d in ("n", "ne", "nw"): agg["blue_back_min"] = min(agg["blue_back_min"], blue)
            else: agg["blue_frontside_max"] = max(agg["blue_frontside_max"], blue)
            if state == "idle":
                lab, n = ndimage.label(op)
                sizes = sorted((int((lab == i).sum()) for i in range(1, n + 1)), reverse=True)
                agg["max_detached_idle"] = max(agg["max_detached_idle"], sizes[1] if len(sizes) > 1 else 0)
            for k in ("body", "scarf", "halo", "core", "weapon"):
                for suf in ("512x768", "256x384"):
                    p = os.path.join(ROOT, state, d, "layers", f"{base}_{k}_{suf}.png")
                    assert os.path.exists(p), p
                    agg["layer_files"] += 1
                lay = load(os.path.join(ROOT, state, d, "layers", f"{base}_{k}_512x768.png"))
                if k == "core" and d not in ("n", "ne", "nw"):
                    agg["core_px_frontside"] += int((lay[..., 3] > 0).sum())
                if k == "weapon" and state != "attack":
                    agg["weapon_px_idle_walk_hurt"] += int((lay[..., 3] > 0).sum())
    agg["feet_bottom_master"] = sorted(agg["feet_bottom_master"])
    checks["states"][state] = agg
    if agg["off_palette_px"] or agg["semi_alpha_px"] or agg["core_px_frontside"] \
       or agg["weapon_px_idle_walk_hurt"] or agg["purple_pct_max"] >= 15 \
       or agg["feet_bottom_master"] != [736]:
        checks["failures"].append(state)
json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks, indent=1))

# ---- previews on dark bg
def sheet(items, cols, cw, ch, path):
    rows = (len(items) + cols - 1) // cols
    im = Image.new("RGB", (cols * cw, rows * ch), (16, 17, 24))
    dr = ImageDraw.Draw(im)
    for i, (label, p) in enumerate(items):
        x, y = (i % cols) * cw, (i // cols) * ch
        spr = Image.open(p).convert("RGBA")
        spr.thumbnail((cw - 8, ch - 28))
        im.paste(spr, (x + (cw - spr.width) // 2, y + 24), spr)
        dr.text((x + 6, y + 6), label, fill=(220, 220, 230))
    im.save(path, optimize=True)

for state, nf in STATES.items():
    f = {"idle": 0, "walk": 2, "attack": 4, "hurt": 1}[state]
    sheet([(f"{state} {d} f{f}", os.path.join(ROOT, state, d, f"elyra_{state}_{d}_f{f}_512x768.png"))
           for d in DIRS], 8, 256, 420, os.path.join(ROOT, f"preview_{state}_8dir_dark.png"))
sheet([(f"attack s f{f}", os.path.join(ROOT, "attack", "s", f"elyra_attack_s_f{f}_512x768.png"))
       for f in range(6)], 6, 256, 420, os.path.join(ROOT, "preview_attack_s_sequence.png"))
sheet([(f"hurt s f{f}", os.path.join(ROOT, "hurt", "s", f"elyra_hurt_s_f{f}_512x768.png"))
       for f in range(4)] + [(f"hurt n f{f}", os.path.join(ROOT, "hurt", "n", f"elyra_hurt_n_f{f}_512x768.png"))
       for f in range(4)], 8, 256, 420, os.path.join(ROOT, "preview_hurt_sequence.png"))
# layers on checkerboard (attack s f4 + idle n f0 core)
items = []
for state, d, f in (("attack", "s", 4), ("idle", "n", 0)):
    for k in ("body", "scarf", "halo", "core", "weapon"):
        items.append((f"{state} {d} {k}", os.path.join(ROOT, state, d, "layers",
                      f"elyra_{state}_{d}_f{f}_{k}_512x768.png")))
sheet(items, 5, 256, 420, os.path.join(ROOT, "preview_layers_dark.png"))
# scarf before/after (cycle18 idle B s/n/e f0 vs cycle20 idle f0)
src = os.path.join(ROOT, "..", "elyra-merge-cycle18")
items = [("c18 s", f"{src}/candidates/idle/cardinal/B/s/elyra_idleB_s_f0_512x768.png"),
         ("c20 s", os.path.join(ROOT, "idle/s/elyra_idle_s_f0_512x768.png")),
         ("c18 n", f"{src}/candidates/idle/cardinal/B/n/elyra_idleB_n_f0_512x768.png"),
         ("c20 n", os.path.join(ROOT, "idle/n/elyra_idle_n_f0_512x768.png")),
         ("c18 e", f"{src}/candidates/idle/8dir/B/e/elyra_idleB_e_f0_512x768.png"),
         ("c20 e", os.path.join(ROOT, "idle/e/elyra_idle_e_f0_512x768.png"))]
sheet(items, 6, 256, 420, os.path.join(ROOT, "preview_scarf_before_after.png"))
print("previews done")
