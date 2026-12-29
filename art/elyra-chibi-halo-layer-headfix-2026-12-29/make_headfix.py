#!/usr/bin/env python3
"""Fix missing hair-top on chibi Elyra halo-layer set.

Defect in elyra-chibi-halo-layer-2026-12-29: removing the baked halo disc
(erase ellipse, yy<24) sliced the hair dome flat at y=24 across ~20px and
left small dark outline nubs at the top corners (SE/E/SW). The head looked
like a piece was missing from the top.

Fix: rebuild a rounded hair dome cap per direction. Dome curve is a
parabola peaking at y=22 (outline y=21), merging into the existing hair
tops at the sides. Fill colour is sampled from the hair column below so
strands continue upward. Dark pixels above the dome curve (nubs, old flat
outline) are cleared, then a fresh 1px outline is drawn on the cap only.
Halo layer, spring offsets and animation transforms are reused unchanged
from the original set. Candidate only, Gate 1A 0/18.
"""
import importlib.util, json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ROOT)
ORIG = os.path.join(ART, "elyra-chibi-halo-layer-2026-12-29")

spec = importlib.util.spec_from_file_location(
    "halo", os.path.join(ORIG, "make_halo_layer.py"))
halo = importlib.util.module_from_spec(spec); spec.loader.exec_module(halo)
DIRS, CELL, PIVOT, OUTLINE = halo.DIRS, halo.CELL, halo.PIVOT, halo.OUTLINE

# dome centre x, half-width, peak hair y per direction (measured from the
# flat-cut span and hair bbox of each original body cell)
DOME = {
    "S":  (54.5, 18, 22), "SE": (53.0, 18, 22), "E":  (56.0, 17, 22),
    "NE": (54.0, 17, 22), "N":  (53.0, 18, 22), "NW": (53.0, 17, 22),
    "W":  (50.0, 17, 22), "SW": (54.5, 18, 22),
}

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def fix_head(body, dn):
    im = np.array(body.convert("RGBA")).astype(int)
    r, g, b, a = [im[:, :, i] for i in range(4)]
    hair = (a > 40) & (r > 150) & (g > 140) & (b > 160)
    tops = {}
    for x in range(CELL[0]):
        col = np.where(hair[:70, x])[0]
        if len(col):
            tops[x] = int(col.min())
    cx, rx, peak = DOME[dn]
    out = np.array(body.convert("RGBA"))
    # dome curve: peak at centre, +8px at the rim where it meets side hair
    def curve(x):
        t = (x - cx) / rx
        return peak + 8.0 * t * t
    # 1) clear dark nubs / old flat outline above the dome (keep hair)
    for y in range(30):
        for x in range(CELL[0]):
            if out[y, x, 3] > 0 and not hair[y, x] and y < curve(x) - 1:
                if abs(x - cx) <= rx + 6:
                    out[y, x] = (0, 0, 0, 0)
    # 2) fill cap between dome curve and existing hair top, strand-sampled
    for x in range(CELL[0]):
        if abs(x - cx) > rx or x not in tops:
            continue
        y0 = int(round(curve(x)))
        y1 = tops[x]  # fill down to (and over) old flat top row
        if y0 > y1:
            continue
        sample_y = min(tops[x] + 5, 69)
        base = im[sample_y, x].copy()
        if base[3] == 0 or not hair[sample_y, x]:
            base = np.array([228, 222, 240, 255])
        for y in range(y0, y1 + 1):
            shade = 1.02 - 0.04 * (y - y0) / max(1, y1 - y0 + 1)
            col = np.clip(base[:3] * shade, 0, 255).astype(int)
            out[y, x] = (col[0], col[1], col[2], 255)
    # 3) fresh 1px outline on the repaired cap boundary only
    alpha = out[:, :, 3] > 0
    band = ndimage.binary_dilation(alpha) & ~alpha
    yy, xx = np.mgrid[:CELL[1], :CELL[0]]
    cap_zone = (yy < 30) & (np.abs(xx - cx) <= rx + 2)
    out[band & cap_zone] = OUTLINE
    return Image.fromarray(out)

def main():
    bodies, halos, comps, before = {}, {}, {}, {}
    for i, dn in enumerate(DIRS, 1):
        src = Image.open(os.path.join(
            ORIG, "cells_body_no_halo", f"{i}_{dn}_body_no_halo_108x162.png"))
        before[dn] = src
        bodies[dn] = fix_head(src, dn)
        halos[dn] = Image.open(os.path.join(
            ORIG, "cells_halo", f"{i}_{dn}_halo_108x162.png"))
        comps[dn] = halo.composite(halos[dn], bodies[dn])
        bodies[dn].save(os.path.join(
            ROOT, "cells_body_no_halo", f"{i}_{dn}_body_no_halo_108x162.png"))
        halos[dn].save(os.path.join(
            ROOT, "cells_halo", f"{i}_{dn}_halo_108x162.png"))
    halo.sheet([[bodies[d] for d in DIRS]],
               os.path.join(ROOT, "elyra_chibi_body_no_halo_8dir_108x162.png"))
    halo.sheet([[halos[d] for d in DIRS]],
               os.path.join(ROOT, "elyra_chibi_halo_8dir_108x162.png"))
    halo.sheet([[comps[d] for d in DIRS]],
               os.path.join(ROOT, "elyra_chibi_composite_8dir_108x162.png"))

    for name in ["0_shadow", "1_dash_afterimage_S"]:
        Image.open(os.path.join(ORIG, "layers", name + ".png")).save(
            os.path.join(ROOT, "layers", name + ".png"))
    halos["S"].save(os.path.join(ROOT, "layers", "2_halo_S.png"))
    bodies["S"].save(os.path.join(ROOT, "layers", "3_body_no_halo_S.png"))

    shadow = Image.open(os.path.join(ROOT, "layers", "0_shadow.png"))
    anim_info = {}
    for mode, n, ms in [("idle", 12, 140), ("walk", 6, 120), ("run", 8, 80)]:
        offs = halo.spring_offsets(mode, n)
        rows = []
        for dn in DIRS:
            row = []
            for k in range(n):
                ph = 2 * math.pi * k / n
                if mode == "idle":
                    body = halo.offset(bodies[dn], 0, -1 if k in (3, 4, 5) else 0)
                else:
                    body, _, _ = halo.transform_body(bodies[dn], ph, mode)
                row.append(halo.composite(
                    halo.offset(halos[dn], offs[k][0], offs[k][1]), body))
            rows.append(row)
            if dn == "S":
                halo.sheet([row], os.path.join(
                    ROOT, "anim", f"S_{mode}_{n}frames_108x162.png"))
                gif = []
                for f in row:
                    bg = Image.new("RGBA", CELL, (86, 104, 78, 255))
                    bg.alpha_composite(shadow); bg.alpha_composite(f)
                    gif.append(bg.convert("RGB"))
                gif[0].save(os.path.join(ROOT, "anim", f"S_{mode}_preview.gif"),
                            save_all=True, append_images=gif[1:],
                            duration=ms, loop=0)
        halo.sheet(rows, os.path.join(
            ROOT, "anim", f"elyra_chibi_{mode}_8dir_{n}frames_108x162.png"))
        anim_info[mode] = {"frames": n, "ms_per_frame": ms,
                           "halo_spring_offsets_px": offs,
                           "sheet": f"anim/elyra_chibi_{mode}_8dir_{n}frames_108x162.png",
                           "S_preview_gif": f"anim/S_{mode}_preview.gif"}

    manifest = {
        "cell": CELL, "pivot_in_cell": PIVOT, "baseline_y": PIVOT[1],
        "directions": DIRS,
        "outline": {"color_rgba": OUTLINE, "width_px_at_game_size": 1},
        "head_fix": {
            "defect": "halo-disc removal sliced hair dome flat at y=24, "
                      "dark nubs at top corners (SE/E/SW)",
            "fix": "rounded dome cap rebuilt per direction, peak hair y=22, "
                   "strand-sampled fill, nubs cleared, fresh 1px cap outline",
            "dome_params_cx_rx_peak": DOME,
            "source_set": "elyra-chibi-halo-layer-2026-12-29 (kept as variant)",
        },
        "halo": {"sheet": "elyra_chibi_halo_8dir_108x162.png",
                 "cells_dir": "cells_halo",
                 "draw_order": "behind body (lower arc occluded by hair)"},
        "body_no_halo": {"sheet": "elyra_chibi_body_no_halo_8dir_108x162.png",
                         "cells_dir": "cells_body_no_halo"},
        "composite_sheet": "elyra_chibi_composite_8dir_108x162.png",
        "layers_order": ["0_shadow", "1_dash_afterimage_S", "2_halo",
                         "3_body_no_halo"],
        "layers_note": "weapon/VFX not included yet (user); halo/shadow "
                       "separate, never baked into body",
        "animation": anim_info,
        "method": "procedural whole-sprite body transform + halo spring "
                  "offsets; NOT true limb redraw",
        "status": "candidate only, not final, Gate 1A 0/18",
    }
    json.dump(manifest, open(os.path.join(ROOT, "manifest.json"), "w"), indent=2)

    # numbered proof at game scale + head inspection zoom row
    tw, th = CELL
    proof = Image.new("RGB", (tw * 8, th * 3 + 150 + 260), (86, 104, 78))
    d = ImageDraw.Draw(proof)
    rows_def = [("1  BODY NO HALO 8-DIR (head fixed)", [bodies[x] for x in DIRS]),
                ("2  COMPOSITE halo behind body", [comps[x] for x in DIRS])]
    y = 6
    for title, ims in rows_def:
        d.text((8, y), title, fill=(255, 255, 255), font=font(17)); y += 24
        for i, im in enumerate(ims):
            proof.paste(im, (i * tw, y), im)
            d.text((i * tw + 4, y + 2), f"{i+1} {DIRS[i]}",
                   fill=(255, 220, 120), font=font(15))
        y += th + 8
    d.text((8, y), "3  S IDLE HALO SPRING BOB 8 OF 12 FRAMES",
           fill=(255, 255, 255), font=font(17)); y += 24
    offs = halo.spring_offsets("idle", 12)
    for k in range(8):
        f = halo.composite(halo.offset(halos["S"], offs[k][0], offs[k][1]),
                           bodies["S"])
        proof.paste(f, (k * tw, y), f)
        d.text((k * tw + 4, y + 2), str(k + 1),
               fill=(255, 220, 120), font=font(15))
    y += th + 8
    d.text((8, y), "4  HEAD ZOOM before (top) / fixed (bottom), S SE E N",
           fill=(255, 255, 255), font=font(17)); y += 24
    for j, dn in enumerate(["S", "SE", "E", "N"]):
        for r, src in enumerate([before[dn], bodies[dn]]):
            crop = src.crop((24, 8, 84, 62)).resize((120, 108), Image.NEAREST)
            proof.paste(crop, (j * 216 + 8, y + r * 112), crop)
        d.text((j * 216 + 8, y + 228), dn, fill=(255, 220, 120), font=font(15))
    proof = proof.crop((0, 0, tw * 8, y + 252))
    proof.save(os.path.join(ROOT, "numbered_proof_headfix.png"))
    print("done", proof.size)

if __name__ == "__main__":
    main()
