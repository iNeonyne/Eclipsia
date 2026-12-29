#!/usr/bin/env python3
"""Separate halo layer for chibi Elyra 8-dir at native game size.

Source: elyra-chibi-outline-1px-game-2026-12-29 cells (108x162, pivot 54,157,
1px outline). The baked halo (gold ring + purple diamond + black filled disc
from keying hole-fill) is removed from the body; hair-top outline repaired.
Halo is redrawn as a clean full ellipse ring per direction (front/back lower
arc was hidden behind hair in source, so extraction alone was incomplete),
gold with purple diamond, 1px dark outline. Halo draws BEHIND body so the
lower arc stays occluded by hair, matching source. Spring bob offsets for
idle/walk/run are in manifest.json. Candidate only, Gate 1A 0/18.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(ROOT), "elyra-chibi-outline-1px-game-2026-12-29")
DIRS = ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]
CELL = (108, 162)
PIVOT = (54, 157)
OUTLINE = (26, 10, 48, 255)

# center, rx, ry, tilt_deg (negative = right side up), diamond xy
HALO = {
    "S":  ((54, 17), 16, 6.0,   0, (54, 12)),
    "SE": ((50, 17), 15, 6.0, -14, (52, 12)),
    "E":  ((52, 16), 14, 5.5, -24, (56, 12)),
    "NE": ((49, 16), 15, 6.0, -20, (51, 12)),
    "N":  ((52, 17), 15, 6.0,   0, (53, 12)),
    "NW": ((59, 16), 15, 6.0,  20, (57, 12)),
    "W":  ((56, 16), 14, 5.5,  24, (52, 12)),
    "SW": ((58, 17), 15, 6.0,  14, (56, 12)),
}

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def ellipse_mask(center, rx, ry, tilt_deg):
    yy, xx = np.mgrid[:CELL[1], :CELL[0]]
    t = math.radians(tilt_deg)
    dx, dy = xx - center[0], yy - center[1]
    u = dx * math.cos(t) + dy * math.sin(t)
    v = -dx * math.sin(t) + dy * math.cos(t)
    return (u / rx) ** 2 + (v / ry) ** 2 <= 1.0

def body_no_halo(src, dn):
    im = np.array(src.convert("RGBA")).astype(int)
    r, g, b, a = [im[:, :, i] for i in range(4)]
    yy, xx = np.mgrid[:CELL[1], :CELL[0]]
    center, rx, ry, tilt, _ = HALO[dn]
    # baked halo disc/ring area above hair top
    erase = ellipse_mask(center, rx + 6, ry + 2.5, tilt) & (yy < 24)
    # stray gold ring fragments at sides below y=23
    gold = (a > 0) & (r > 75) & (r >= g - 5) & (g >= b) & (r - b > 28) & (yy < 27)
    erase |= ndimage.binary_dilation(gold, iterations=2) & (yy < 27)
    out = np.array(src.convert("RGBA"))
    out[erase] = (0, 0, 0, 0)
    # drop detached halo-tip fragments above hair (keep largest component)
    lab, n = ndimage.label(out[:, :, 3] > 0, structure=np.ones((3, 3)))
    if n > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        keep = 1 + int(np.argmax(sizes))
        out[(lab != keep) & (yy < 32)] = (0, 0, 0, 0)
    # repair 1px outline on exposed hair top only
    alpha = out[:, :, 3] > 0
    band = ndimage.binary_dilation(alpha) & ~alpha & (yy < 30)
    out[band] = OUTLINE
    return Image.fromarray(out)

def halo_layer(dn):
    """Clean full ellipse ring, supersampled 4x, gold + purple diamond."""
    SS = 4
    center, rx, ry, tilt, diamond = HALO[dn]
    layer = Image.new("RGBA", (CELL[0] * SS, CELL[1] * SS), (0, 0, 0, 0))
    ring = Image.new("RGBA", (CELL[0] * SS, CELL[1] * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(ring)
    cx, cy = center[0] * SS, center[1] * SS
    # dark outline ring (3px game) then gold ring (1.6px game) on top
    d.ellipse([cx - rx * SS, cy - ry * SS, cx + rx * SS, cy + ry * SS],
              outline=OUTLINE, width=3 * SS)
    # gold with simple top-light gradient via arc segments
    for k in range(72):
        a0, a1 = k * 5, k * 5 + 6
        shade = 0.75 + 0.45 * max(0.0, -math.sin(math.radians(a0 + 2.5)))
        col = (min(255, int(216 * shade)), min(255, int(170 * shade)),
               min(255, int(128 * shade)), 255)
        d.arc([cx - rx * SS, cy - ry * SS, cx + rx * SS, cy + ry * SS],
              a0, a1, fill=col, width=int(1.6 * SS))
    ring = ring.rotate(-tilt, resample=Image.BICUBIC, center=(cx, cy))
    layer.alpha_composite(ring)
    # purple diamond at anchor, gold/dark edge
    d = ImageDraw.Draw(layer)
    dx, dy = diamond[0] * SS, diamond[1] * SS
    s = 3 * SS
    d.polygon([(dx, dy - s), (dx + s * 0.75, dy), (dx, dy + s), (dx - s * 0.75, dy)],
              fill=(154, 88, 220, 255), outline=OUTLINE, width=SS)
    d.point((dx - SS, dy - SS), fill=(230, 200, 255, 255))
    return layer.resize(CELL, Image.LANCZOS)

def offset(im, dx, dy):
    out = Image.new("RGBA", CELL, (0, 0, 0, 0))
    out.alpha_composite(im, (int(round(dx)), int(round(dy))))
    return out

def transform_body(im, phase, mode):
    """Same procedural transform as outline-1px set (walk/run)."""
    if mode == "walk":
        bob = -abs(math.sin(phase)) * 2; sway = math.sin(phase) * 1
        rot = math.sin(phase) * 1.4; squash = 1 + math.cos(phase * 2) * 0.012
        lower_dx = math.sin(phase) * 2; upper_dx = -math.sin(phase) * 1
    else:
        bob = -abs(math.sin(phase)) * 6; sway = math.sin(phase) * 2
        rot = math.sin(phase) * 2.6; squash = 1 + math.cos(phase * 2) * 0.025
        lower_dx = math.sin(phase) * 4; upper_dx = -math.sin(phase) * 1
    w, h = CELL; nh = int(h * squash)
    scaled = im.resize((w, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", CELL, (0, 0, 0, 0))
    canvas.alpha_composite(scaled, (0, PIVOT[1] - int(PIVOT[1] * squash)))
    upper = Image.new("RGBA", CELL, (0, 0, 0, 0)); upper.alpha_composite(canvas, (int(round(upper_dx)), 0))
    lower = Image.new("RGBA", CELL, (0, 0, 0, 0)); lower.alpha_composite(canvas, (int(round(lower_dx)), 0))
    grad = np.zeros((CELL[1], CELL[0]), dtype='uint8')
    for y in range(CELL[1]):
        grad[y, :] = 0 if y < 105 else 255 if y > 129 else int(255 * (y - 105) / 24)
    body = Image.composite(lower, upper, Image.fromarray(grad))
    body = body.rotate(rot, resample=Image.BICUBIC, center=PIVOT)
    out = Image.new("RGBA", CELL, (0, 0, 0, 0))
    out.alpha_composite(body, (int(round(sway)), int(round(bob))))
    return out, bob, sway

# spring bob: halo lags body bob; offsets in px per frame
def spring_offsets(mode, n):
    offs = []
    for k in range(n):
        ph = 2 * math.pi * k / n
        if mode == "idle":
            dy = -2.0 * (0.5 - 0.5 * math.cos(ph)) + 1.0  # -1..+1 slow float
            dx = 0.6 * math.sin(ph)
        elif mode == "walk":
            dy = 1.6 * math.sin(ph - 0.9)   # lag behind body bob
            dx = -0.8 * math.sin(ph - 0.9)
        else:  # run
            dy = 2.8 * math.sin(ph - 1.1)
            dx = -1.4 * math.sin(ph - 1.1)
        offs.append([round(dx, 2), round(dy, 2)])
    return offs

def sheet(rows, path):
    cols = max(len(r) for r in rows)
    sh = Image.new("RGBA", (cols * CELL[0], len(rows) * CELL[1]), (0, 0, 0, 0))
    for ri, row in enumerate(rows):
        for ci, f in enumerate(row):
            sh.alpha_composite(f, (ci * CELL[0], ri * CELL[1]))
    sh.save(path); return sh

def composite(halo, body):
    out = Image.new("RGBA", CELL, (0, 0, 0, 0))
    out.alpha_composite(halo)   # halo behind body: lower arc occluded by hair
    out.alpha_composite(body)
    return out

def main():
    bodies, halos, comps = {}, {}, {}
    for i, dn in enumerate(DIRS, 1):
        src = Image.open(os.path.join(SRC, "cells_outline", f"{i}_{dn}_outline1px_108x162.png"))
        bodies[dn] = body_no_halo(src, dn)
        halos[dn] = halo_layer(dn)
        comps[dn] = composite(halos[dn], bodies[dn])
        bodies[dn].save(os.path.join(ROOT, "cells_body_no_halo", f"{i}_{dn}_body_no_halo_108x162.png"))
        halos[dn].save(os.path.join(ROOT, "cells_halo", f"{i}_{dn}_halo_108x162.png"))
    sheet([[bodies[d] for d in DIRS]], os.path.join(ROOT, "elyra_chibi_body_no_halo_8dir_108x162.png"))
    sheet([[halos[d] for d in DIRS]], os.path.join(ROOT, "elyra_chibi_halo_8dir_108x162.png"))
    sheet([[comps[d] for d in DIRS]], os.path.join(ROOT, "elyra_chibi_composite_8dir_108x162.png"))

    # layers folder: full draw-order stack at game size
    for src_name, dst_name in [("0_shadow", "0_shadow"), ("1_dash_afterimage_S", "1_dash_afterimage_S"),
                               ("3_weapon_daggers_separate", "4_weapon_daggers_separate"),
                               ("4_vfx_slash_arc_separate", "5_vfx_slash_arc_separate")]:
        Image.open(os.path.join(SRC, "layers", src_name + ".png")).save(os.path.join(ROOT, "layers", dst_name + ".png"))
    halos["S"].save(os.path.join(ROOT, "layers", "2_halo_S.png"))
    bodies["S"].save(os.path.join(ROOT, "layers", "3_body_no_halo_S.png"))

    shadow = Image.open(os.path.join(ROOT, "layers", "0_shadow.png"))
    anim_info = {}
    for mode, n, ms in [("idle", 12, 140), ("walk", 6, 120), ("run", 8, 80)]:
        offs = spring_offsets(mode, n)
        rows = []
        for dn in DIRS:
            row = []
            for k in range(n):
                ph = 2 * math.pi * k / n
                if mode == "idle":
                    body = offset(bodies[dn], 0, -1 if k in (3, 4, 5) else 0)
                else:
                    body, _, _ = transform_body(bodies[dn], ph, mode)
                row.append(composite(offset(halos[dn], offs[k][0], offs[k][1]), body))
            rows.append(row)
            if dn == "S":
                sheet([row], os.path.join(ROOT, "anim", f"S_{mode}_{n}frames_108x162.png"))
                gif = []
                for f in row:
                    bg = Image.new("RGBA", CELL, (86, 104, 78, 255))
                    bg.alpha_composite(shadow); bg.alpha_composite(f)
                    gif.append(bg.convert("RGB"))
                gif[0].save(os.path.join(ROOT, "anim", f"S_{mode}_preview.gif"),
                            save_all=True, append_images=gif[1:], duration=ms, loop=0)
        sheet(rows, os.path.join(ROOT, "anim", f"elyra_chibi_{mode}_8dir_{n}frames_108x162.png"))
        anim_info[mode] = {"frames": n, "ms_per_frame": ms,
                           "halo_spring_offsets_px": offs,
                           "sheet": f"anim/elyra_chibi_{mode}_8dir_{n}frames_108x162.png",
                           "S_preview_gif": f"anim/S_{mode}_preview.gif"}

    manifest = {
        "cell": CELL, "pivot_in_cell": PIVOT, "baseline_y": PIVOT[1],
        "directions": DIRS,
        "outline": {"color_rgba": OUTLINE, "width_px_at_game_size": 1},
        "halo": {
            "sheet": "elyra_chibi_halo_8dir_108x162.png",
            "cells_dir": "cells_halo",
            "draw_order": "behind body (lower arc occluded by hair, as source)",
            "anchors": {dn: {"center": HALO[dn][0], "rx": HALO[dn][1], "ry": HALO[dn][2],
                             "tilt_deg": HALO[dn][3], "diamond": HALO[dn][4]} for dn in DIRS},
            "spring": {"model": "offset = A*sin(2pi*t/T - lag); engine: damped spring to head anchor",
                       "stiffness": 90, "damping": 12, "mass": 1, "max_offset_px": 3,
                       "idle_amplitude_px": 1.0, "walk_amplitude_px": 1.6, "run_amplitude_px": 2.8,
                       "lag_rad_walk": 0.9, "lag_rad_run": 1.1,
                       "tilt_from_x_velocity_deg_per_px": 0.8},
            "note": "redrawn clean ellipse ring; source lower arc hidden behind hair/black disc, extraction incomplete. Diamond purple as source (lock: gold halo, diamond top).",
        },
        "body_no_halo": {"sheet": "elyra_chibi_body_no_halo_8dir_108x162.png",
                         "cells_dir": "cells_body_no_halo",
                         "note": "baked halo + black disc removed, hair-top 1px outline repaired"},
        "composite_sheet": "elyra_chibi_composite_8dir_108x162.png",
        "layers_order": ["0_shadow", "1_dash_afterimage_S", "2_halo", "3_body_no_halo",
                         "4_weapon_daggers_separate", "5_vfx_slash_arc_separate"],
        "layers_note": "halo/weapon/VFX/shadow separate, never baked into body; weapon not in idle",
        "animation": anim_info,
        "method": "procedural whole-sprite body transform + halo spring offsets; NOT true limb redraw",
        "status": "candidate only, not final, Gate 1A 0/18",
    }
    json.dump(manifest, open(os.path.join(ROOT, "manifest.json"), "w"), indent=2)

    # numbered proof, single game scale
    tw, th = CELL
    proof = Image.new("RGB", (tw * 8, th * 4 + 170), (86, 104, 78)); d = ImageDraw.Draw(proof)
    rows_def = [("1  BODY NO HALO 8-DIR", [bodies[x] for x in DIRS]),
                ("2  HALO LAYER ALONE 8-DIR", [halos[x] for x in DIRS]),
                ("3  COMPOSITE halo behind body", [comps[x] for x in DIRS])]
    y = 6
    for title, ims in rows_def:
        d.text((8, y), title, fill=(255, 255, 255), font=font(17)); y += 24
        for i, im in enumerate(ims):
            proof.paste(im, (i * tw, y), im)
            d.text((i * tw + 4, y + 2), f"{i+1} {DIRS[i]}", fill=(255, 220, 120), font=font(15))
        y += th + 8
    d.text((8, y), "4  S IDLE HALO SPRING BOB 8 OF 12 FRAMES", fill=(255, 255, 255), font=font(17)); y += 24
    offs = spring_offsets("idle", 12)
    for k in range(8):
        f = composite(offset(halos["S"], offs[k][0], offs[k][1]), bodies["S"])
        proof.paste(f, (k * tw, y), f)
        d.text((k * tw + 4, y + 2), str(k + 1), fill=(255, 220, 120), font=font(15))
    y += th + 8
    proof = proof.crop((0, 0, tw * 8, y))
    proof.save(os.path.join(ROOT, "numbered_proof_halo_layer.png"))
    print("done", proof.size)

if __name__ == "__main__":
    main()
