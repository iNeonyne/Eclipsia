#!/usr/bin/env python3
"""Previews + maker conformance checks for cycle18 merge (candidate)."""
import json, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
ROOT = pathlib.Path.home() / "workspace/Eclipsia"; EV = ROOT / "studio/evidence"
OUT = pathlib.Path(__file__).resolve().parent
BG = (16, 17, 24, 255)
try: FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except Exception: FONT = ImageFont.load_default()
try: SMALL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
except Exception: SMALL = FONT

def img(p): return Image.open(p).convert("RGBA")
def panel(im, w, h, label, bg=BG):
    c = Image.new("RGBA", (w, h), bg); d = ImageDraw.Draw(c)
    s = min((w - 8) / im.width, (h - 44) / im.height)
    r = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.NEAREST if s >= 1 else Image.LANCZOS)
    c.alpha_composite(r, ((w - r.width) // 2, 40 + (h - 44 - r.height) // 2))
    d.text((8, 8), label, fill=(235, 235, 240, 255), font=SMALL); return c
def sheet(panels, cols, path):
    w, h = panels[0].size; rows = (len(panels) + cols - 1) // cols
    s = Image.new("RGBA", (w * cols, h * rows), BG)
    for i, p in enumerate(panels): s.paste(p, ((i % cols) * w, (i // cols) * h))
    s.save(path); print(path.name, s.size)
def checker(w, h, cell=16):
    a = np.zeros((h, w, 4), np.uint8)
    yy, xx = np.mgrid[0:h, 0:w]; m = ((xx // cell) + (yy // cell)) % 2 == 0
    a[m] = (70, 70, 78, 255); a[~m] = (42, 42, 50, 255); return Image.fromarray(a)

# 1 before/after: layers16 | colour16 (cyan bar) | merge18, per view (cells)
panels = []
for view in ["front", "back", "side"]:
    panels.append(panel(img(EV / f"elyra-final-cycle16/layers/elyra_{view}_cell_256x384.png"), 300, 440, f"{view} layers16 registered"))
    panels.append(panel(img(EV / f"elyra-final-cycle16/colour/elyra_{view}_cell_256x384.png"), 300, 440, f"{view} colour16 composite"))
    panels.append(panel(img(OUT / f"static/elyra_{view}_cell_256x384.png"), 300, 440, f"{view} MERGE18"))
sheet(panels, 3, OUT / "preview_merge_before_after_dark.png")

# 2 spine detail 3x crop
panels = []
for label, p in [("layers16 detailed orbs", EV / "elyra-final-cycle16/layers/elyra_back_master_512x768.png"),
                 ("colour16 cyan bar (rejected)", EV / "elyra-final-cycle16/colour/elyra_back_master_512x768.png"),
                 ("MERGE18 faceted orbs", OUT / "static/elyra_back_master_512x768.png")]:
    crop = img(p).crop((205, 150, 330, 350)).resize((375, 600), Image.NEAREST)
    panels.append(panel(crop, 400, 660, label))
sheet(panels, 3, OUT / "preview_spine_detail_3x.png")

# 3 layers checkerboard + underpaint offset (back+front)
panels = []
for view in ["front", "back", "side"]:
    for name in ["skirt", "body", "scarf", "core-glow", "halo_h0"]:
        lay = img(OUT / f"static/elyra_{view}_{name}_cell_256x384.png")
        c = checker(256, 384); c.alpha_composite(lay)
        panels.append(panel(c, 280, 440, f"{view} {name}"))
sheet(panels, 5, OUT / "preview_layers_checkerboard.png")
panels = []
for view in ["front", "back", "side"]:
    c = Image.new("RGBA", (512, 768), BG)
    for name, dx, dy in [("skirt", -16, 0), ("body", 0, 0), ("scarf", 16, 6), ("core-glow", 0, 0), ("halo_h4", 0, 0)]:
        lay = img(OUT / f"static/elyra_{view}_{name}_512x768.png")
        tmp = Image.new("RGBA", (512, 768), (0, 0, 0, 0)); tmp.alpha_composite(lay, (dx, dy)); c.alpha_composite(tmp)
    panels.append(panel(c, 340, 560, f"{view} offset skirt-16 scarf+16 haloH4"))
sheet(panels, 3, OUT / "preview_underpaint_offset.png")

# 4 halo damage head crops
panels = []
for view in ["front", "back"]:
    for i in range(5):
        c = Image.new("RGBA", (512, 768), BG)
        for name in ["skirt", "body", "scarf", "core-glow", f"halo_h{i}"]:
            c.alpha_composite(img(OUT / f"static/elyra_{view}_{name}_512x768.png"))
        panels.append(panel(c.crop((150, 0, 370, 220)).resize((440, 440), Image.NEAREST), 460, 500, f"{view} halo H{i}"))
sheet(panels, 5, OUT / "preview_halo_damage.png")

# 5 candidate 8-dir contact: idle A f0 + walk f0 (cells, dark)
def find(pat):
    hits = sorted(OUT.glob(pat)); assert hits, pat; return hits[0]
panels = []
for d in ["s", "se", "e", "ne", "n", "nw", "w", "sw"]:
    p = find(f"candidates/idle/**/elyra_idleA_{d}_f0_256x384.png")
    panels.append(panel(img(p), 280, 440, f"idle A {d} f0"))
for d in ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]:
    p = find(f"candidates/walk/**/elyra_walk_{d}_f0_256x384.png")
    panels.append(panel(img(p), 280, 440, f"walk {d} f0"))
sheet(panels, 8, OUT / "preview_candidates_8dir_dark.png")

# 6 portraits before/after (all 8 expressions, small)
panels = []
for p in sorted((EV / "elyra-portraits-cycle16/portraits").glob("*.png")):
    panels.append(panel(img(p), 260, 500, "before " + p.stem[15:]))
    panels.append(panel(img(OUT / "candidates/portraits/portraits" / p.name), 260, 500, "MERGE18 " + p.stem[15:]))
sheet(panels, 4, OUT / "preview_portraits_before_after.png")

# ---------- checks ----------
pal = {tuple(c) for c in json.loads((OUT / "palette_cycle18.json").read_text())["colours_rgb"]}
checks = {}
for view in ["front", "back", "side"]:
    master = np.array(img(OUT / f"static/elyra_{view}_master_512x768.png")).astype(int)
    layers = {n: np.array(img(OUT / f"static/elyra_{view}_{n}_512x768.png")).astype(int)
              for n in ["skirt", "body", "scarf", "core-glow", "halo_h0"]}
    recon = np.zeros_like(master)
    for n in ["skirt", "body", "scarf", "core-glow", "halo_h0"]:
        m = layers[n][..., 3] > 0; recon[m] = layers[n][m]
    alpha = master[..., 3] > 0
    lab, ncomp = ndimage.label(alpha, np.ones((3, 3)))
    sizes = sorted(ndimage.sum(alpha, lab, range(1, ncomp + 1)).astype(int), reverse=True) if ncomp else []
    cell = np.array(img(OUT / f"static/elyra_{view}_cell_256x384.png")).astype(int)
    head = cell[40:70, 95:165]
    crimson = int(sum((head[..., :3] == c).all(axis=2).sum()
                      for c in [(122,10,22),(168,18,32),(205,30,44),(232,62,70)]))
    checks[view] = {
        "reconstruction_exact": bool((recon == master).all()),
        "master_colours": len({tuple(c) for c in master[alpha, :3].tolist()}),
        "off_palette_master_px": int(sum(1 for c in map(tuple, master[alpha, :3].tolist()) if c not in pal)),
        "alpha_components": int(ncomp), "largest_components": [int(x) for x in sizes[:3]],
        "bbox": [int(v) for v in Image.fromarray(master.astype(np.uint8)).getchannel("A").getbbox()],
        "feet_bottom": int(np.where(alpha.any(axis=1))[0].max()) + 1,
        "cell_head_crimson_ramp_px": crimson,
        "core_glow_px": int((layers["core-glow"][..., 3] > 0).sum()),
        "semi_alpha_px": int(((master[..., 3] > 0) & (master[..., 3] < 255)).sum()),
    }
# spine detail: distinct colours + bright-blue run width in spine crop (bar = wide flat run)
back = np.array(img(OUT / "static/elyra_back_master_512x768.png")).astype(int)
crop = back[175:325, 235:300]
blue = (crop[..., 2] > 140) & (crop[..., 2] > crop[..., 0] + 50) & (crop[..., 3] > 0)
runs = []
for row in blue:
    run = best = 0
    for v in row: run = run + 1 if v else 0; best = max(best, run)
    runs.append(best)
checks["spine"] = {"crop_distinct_colours": len({tuple(c) for c in crop[crop[..., 3] > 0, :3].tolist()}),
                   "bright_blue_px": int(blue.sum()), "max_bright_blue_row_run": int(max(runs)),
                   "rows_with_bright_blue": int(sum(1 for r in runs if r > 0))}
# candidate palette membership (all sprite masters+cells)
off = files = 0
for p in sorted((OUT / "candidates").rglob("*.png")):
    if "portraits" in p.parts: continue
    a = np.array(img(p)).astype(int); m = a[..., 3] > 0; files += 1
    off += sum(1 for c in {tuple(x) for x in a[m, :3].tolist()} if c not in pal)
checks["candidates"] = {"sprite_files": files, "off_palette_distinct_colours_total": int(off)}
checks["palette_count"] = len(pal)
(OUT / "checks.json").write_text(json.dumps(checks, indent=1))
print(json.dumps(checks, indent=1))
