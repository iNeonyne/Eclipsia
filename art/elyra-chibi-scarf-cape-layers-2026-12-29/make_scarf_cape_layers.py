#!/usr/bin/env python3
"""Separate scarf + cape layers for chibi Elyra 8-dir at native game size.

Source: elyra-chibi-halo-layer-headfix-2026-12-29 body-no-halo cells +
halo cells (108x162, pivot 54,157, 1px outline). Scarf (purple wrap +
tail) and cape (dark panels + purple flame lining) are cut out of the
body by per-direction polygon zones + colour masks; arms/legs/torso are
protected polygons so the cape keeps arm/leg-shaped occlusion holes.
Body gets a painted-under band (nearest-colour extension, 3px into cape,
4px into scarf) so spring shifts do not open background gaps.
Draw order: shadow, dash, halo, cape, body, scarf. Weapon/VFX excluded
(user: not yet). Spring lag offsets baked into idle/walk/run anim;
engine spring NOT RUN. Candidate only, Gate 1A 0/18.
"""
import importlib.util, json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ROOT)
SRC = os.path.join(ART, "elyra-chibi-halo-layer-headfix-2026-12-29")
HALO_SRC = os.path.join(ART, "elyra-chibi-halo-layer-2026-12-29")

spec = importlib.util.spec_from_file_location(
    "halo", os.path.join(HALO_SRC, "make_halo_layer.py"))
halo = importlib.util.module_from_spec(spec); spec.loader.exec_module(halo)
DIRS, CELL, PIVOT, OUTLINE = halo.DIRS, halo.CELL, halo.PIVOT, halo.OUTLINE

# ---- per-direction zones (x,y in 108x162 cell) ---------------------------
# cape zones: where cape pixels may live. protect: body shapes in front of
# cape (arms/legs/torso) kept in body, leaving occlusion holes in cape.
CAPE = {
 "S":  [[(42,62),(28,76),(23,116),(28,152),(43,148),(45,104),(44,74)],
        [(66,62),(80,76),(85,116),(80,152),(65,148),(63,104),(64,74)]],
 "SE": [[(45,62),(29,78),(25,120),(31,154),(47,146),(49,100),(48,72)],
        [(64,66),(80,88),(82,128),(74,152),(63,140),(61,94)]],
 "E":  [[(56,61),(39,72),(31,112),(34,154),(53,146),(56,100),(56,72)]],
 "NE": [[(38,62),(70,62),(84,104),(77,154),(31,154),(24,104)]],
 "N":  [[(38,62),(70,62),(84,104),(77,154),(31,154),(24,104)]],
 "NW": [[(38,62),(70,62),(84,104),(77,154),(31,154),(24,104)]],
 "W":  [[(52,61),(69,72),(77,112),(74,154),(55,146),(52,100),(52,72)]],
 "SW": [[(63,62),(79,78),(83,120),(77,154),(61,146),(59,100),(60,72)],
        [(44,66),(28,88),(26,128),(34,152),(45,140),(47,94)]],
}
PROTECT = {
 "S":  [[(42,64),(36,70),(32,94),(37,104),(44,94),(45,74)],
        [(66,64),(72,70),(76,94),(71,104),(64,94),(63,74)],
        [(44,64),(64,64),(64,108),(44,108)],
        [(43,104),(53,104),(53,158),(43,158)],
        [(55,104),(65,104),(65,158),(55,158)]],
 "SE": [[(47,64),(40,71),(37,97),(43,105),(49,92),(50,73)],
        [(62,66),(71,73),(74,97),(68,103),(61,90)],
        [(45,64),(65,64),(65,108),(45,108)],
        [(44,104),(54,104),(54,158),(44,158)],
        [(56,104),(65,104),(64,158),(55,158)]],
 "E":  [[(55,63),(76,63),(74,112),(62,112),(60,158),(54,158),(53,104)]],
 "NE": [[(41,66),(35,74),(32,98),(38,105),(44,92)],
        [(67,66),(73,74),(76,98),(70,105),(64,92)],
        [(47,64),(61,64),(60,92),(54,100),(48,92)],
        [(44,106),(53,106),(53,158),(44,158)],
        [(55,106),(64,106),(64,158),(55,158)]],
 "N":  [[(41,66),(35,74),(32,98),(38,105),(44,92)],
        [(67,66),(73,74),(76,98),(70,105),(64,92)],
        [(47,64),(61,64),(60,92),(54,100),(48,92)],
        [(44,106),(53,106),(53,158),(44,158)],
        [(55,106),(64,106),(64,158),(55,158)]],
 "NW": [[(41,66),(35,74),(32,98),(38,105),(44,92)],
        [(67,66),(73,74),(76,98),(70,105),(64,92)],
        [(47,64),(61,64),(60,92),(54,100),(48,92)],
        [(44,106),(53,106),(53,158),(44,158)],
        [(55,106),(64,106),(64,158),(55,158)]],
 "W":  [[(53,63),(32,63),(34,112),(46,112),(48,158),(54,158),(55,104)]],
 "SW": [[(61,64),(68,71),(71,97),(65,105),(59,92),(58,73)],
        [(46,66),(37,73),(34,97),(40,103),(47,90)],
        [(43,64),(63,64),(63,108),(43,108)],
        [(43,104),(52,104),(53,158),(44,158)],
        [(54,104),(64,104),(64,158),(54,158)]],
}
# scarf tail zones (wrap is the saturated-purple band y54..69)
TAIL = {
 "S":  [],
 "SE": [[(44,60),(34,68),(31,96),(36,108),(44,92),(46,70)]],
 "E":  [[(50,60),(40,68),(37,100),(43,112),(50,94),(52,70)]],
 "NE": [[(44,60),(36,66),(34,84),(40,90),(45,76)]],
 "N":  [],
 "NW": [[(64,60),(72,66),(74,84),(68,90),(63,76)]],
 "W":  [[(58,60),(68,68),(71,100),(65,112),(58,94),(56,70)]],
 "SW": [[(64,60),(74,68),(77,96),(72,108),(64,92),(62,70)]],
}
WRAP_X = {"S": (36, 74), "SE": (37, 73), "E": (42, 72), "NE": (37, 72),
          "N": (37, 72), "NW": (36, 71), "W": (36, 66), "SW": (35, 71)}
ANCHOR = {  # scarf wrap anchor, cape shoulder anchor
 "S": ((54, 62), (54, 66)), "SE": ((54, 62), (54, 66)),
 "E": ((56, 62), (54, 66)), "NE": ((54, 62), (54, 66)),
 "N": ((54, 62), (54, 66)), "NW": ((54, 62), (54, 66)),
 "W": ((52, 62), (54, 66)), "SW": ((54, 62), (54, 66)),
}

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def poly_mask(polys):
    m = Image.new("L", CELL, 0)
    d = ImageDraw.Draw(m)
    for p in polys:
        d.polygon(p, fill=255)
    return np.array(m) > 0

def keep_components(mask, min_size):
    lab, n = ndimage.label(mask, structure=np.ones((3, 3)))
    if n == 0:
        return mask
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = [i + 1 for i, s in enumerate(sizes) if s >= min_size]
    return np.isin(lab, keep)

def separate(src, dn):
    im = np.array(src.convert("RGBA")).astype(int)
    r, g, b, a = [im[:, :, i] for i in range(4)]
    alpha = a > 40
    yy, xx = np.mgrid[:CELL[1], :CELL[0]]
    # protected features: hair/skin (light), red eyes, gold trim
    light = alpha & (r > 145) & (g > 105) & (b > 90) & (r >= g - 10)
    red = alpha & (r > 95) & (g < 85) & (b < 95) & (r > b + 35)
    gold = alpha & (r > 90) & (g > 55) & (b < 95) & (r > b + 30) & (yy > 60)
    protected = light | red | gold
    saturated = alpha & (b > 68) & (b - r > 26) & (r > g + 10) & (r < 170)
    purpleish = alpha & (b > r + 4) & (r >= g - 6) & (b > 42) & (r < 180)

    # --- scarf: saturated purple wrap band + tail zones, grown 1px into
    # adjacent purple/dark outline, holes filled inside wrap band
    x0, x1 = WRAP_X[dn]
    # full wrap shape (dark folds included), hair/skin excluded
    wrap_poly = [(x0 + 5, 57), (x1 - 5, 57), (x1, 61), (x1 - 5, 68),
                 (x0 + 5, 68), (x0, 61)]
    wrap_zone = poly_mask([wrap_poly])
    tail_zone = poly_mask(TAIL[dn]) if TAIL[dn] else np.zeros_like(alpha)
    tail_seed = (saturated | (purpleish & (yy < 84))) & tail_zone & ~protected & ~poly_mask(PROTECT[dn])
    tail = tail_seed | (ndimage.binary_dilation(tail_seed) & alpha
                        & tail_zone & (purpleish | ((r < 70) & (g < 60)
                        & (b < 110))) & ~protected
                        & ~poly_mask(PROTECT[dn]))
    scarf = (alpha & wrap_zone & ~light & ~red) | keep_components(tail, 12)
    scarf = keep_components(scarf, 12)

    # --- cape: polygon zones minus scarf/protected features/protect polys
    cape = alpha & poly_mask(CAPE[dn]) & ~scarf & ~protected \
        & ~poly_mask(PROTECT[dn])
    cape = keep_components(cape, 25)
    cape = ndimage.binary_closing(cape, structure=np.ones((3, 3))) & alpha \
        & ~scarf & ~protected & ~poly_mask(PROTECT[dn])
    cape = keep_components(cape, 25)

    # --- layers with fresh 1px outline on cut boundaries
    def layer(mask):
        out = np.zeros((CELL[1], CELL[0], 4), dtype=np.uint8)
        out[mask] = np.array(src.convert("RGBA"))[mask]
        band = ndimage.binary_dilation(mask) & ~mask
        out[band] = OUTLINE
        return Image.fromarray(out)
    scarf_im, cape_im = layer(scarf), layer(cape)

    # --- body: original minus scarf/cape + painted-under bands
    body = np.array(src.convert("RGBA"))
    removed = scarf | cape
    body[removed] = (0, 0, 0, 0)
    remain = body[:, :, 3] > 0
    # nearest remaining-body colour extension into removed area
    _, inds = ndimage.distance_transform_edt(~remain, return_indices=True)
    dist = ndimage.distance_transform_edt(~remain)
    under_cape = cape & (dist <= 3)
    under_scarf = scarf & (dist <= 4)
    src_arr = np.array(src.convert("RGBA"))
    for zone, darken in [(under_cape, 0.82), (under_scarf, 0.94)]:
        ys, xs = np.where(zone)
        near = src_arr[inds[0][ys, xs], inds[1][ys, xs]].astype(float)
        near[:, :3] *= darken
        near[:, 3] = 255
        body[ys, xs] = near.astype(np.uint8)
    # painted neck under scarf wrap (skin top, dress bottom)
    nx0, nx1 = (49, 59) if dn not in ("E", "W") else ((55, 63) if dn == "E" else (45, 53))
    for y in range(57, 68):
        for x in range(nx0, nx1 + 1):
            if scarf[y, x]:
                body[y, x] = (232, 178, 168, 255) if y <= 62 else (24, 18, 38, 255)
    # drop detached cape-tip shards left in body (keep main + large parts)
    lab, ncomp = ndimage.label(body[:, :, 3] > 0, structure=np.ones((3, 3)))
    if ncomp > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, ncomp + 1))
        main = 1 + int(np.argmax(sizes))
        drop = np.isin(lab, [i + 1 for i, s in enumerate(sizes)
                             if i + 1 != main and s < 170])
        body[drop] = (0, 0, 0, 0)
    # 1px outline where painted-under meets transparency
    alpha_b = body[:, :, 3] > 0
    band = ndimage.binary_dilation(alpha_b) & ~alpha_b & removed
    body[band] = OUTLINE
    stats = {"scarf_px": int(scarf.sum()), "cape_px": int(cape.sum()),
             "body_px": int((body[:, :, 3] > 0).sum()),
             "underpaint_px": int(under_cape.sum() + under_scarf.sum())}
    return Image.fromarray(body), scarf_im, cape_im, stats

def composite(halo_im, cape_im, body_im, scarf_im):
    out = Image.new("RGBA", CELL, (0, 0, 0, 0))
    out.alpha_composite(halo_im)
    out.alpha_composite(cape_im)
    out.alpha_composite(body_im)
    out.alpha_composite(scarf_im)
    return out

# spring lag offsets: cape lags most, scarf less, halo as before
def lag_offsets(mode, n, amp, lag):
    offs = []
    for k in range(n):
        ph = 2 * math.pi * k / n
        if mode == "idle":
            dy = amp * math.sin(ph - lag); dx = 0.5 * amp * math.sin(ph - lag)
        else:
            dy = amp * math.sin(ph - lag); dx = -0.45 * amp * math.sin(ph - lag)
        offs.append([round(dx, 2), round(dy, 2)])
    return offs

SPRING = {  # mode: (cape amp, cape lag, scarf amp, scarf lag)
    "idle": (0.7, 0.8, 0.5, 0.6),
    "walk": (2.2, 1.0, 1.4, 0.8),
    "run":  (3.6, 1.2, 2.4, 1.0),
}

def main():
    bodies, scarfs, capes, halos, comps, stats = {}, {}, {}, {}, {}, {}
    for i, dn in enumerate(DIRS, 1):
        src = Image.open(os.path.join(
            SRC, "cells_body_no_halo", f"{i}_{dn}_body_no_halo_108x162.png"))
        bodies[dn], scarfs[dn], capes[dn], stats[dn] = separate(src, dn)
        halos[dn] = Image.open(os.path.join(
            SRC, "cells_halo", f"{i}_{dn}_halo_108x162.png"))
        comps[dn] = composite(halos[dn], capes[dn], bodies[dn], scarfs[dn])
        bodies[dn].save(os.path.join(ROOT, "cells_body", f"{i}_{dn}_body_108x162.png"))
        scarfs[dn].save(os.path.join(ROOT, "cells_scarf", f"{i}_{dn}_scarf_108x162.png"))
        capes[dn].save(os.path.join(ROOT, "cells_cape", f"{i}_{dn}_cape_108x162.png"))
        halos[dn].save(os.path.join(ROOT, "cells_halo", f"{i}_{dn}_halo_108x162.png"))
    for name, d in [("body", bodies), ("scarf", scarfs), ("cape", capes),
                    ("halo", halos), ("composite", comps)]:
        halo.sheet([[d[x] for x in DIRS]],
                   os.path.join(ROOT, f"elyra_chibi_{name}_8dir_108x162.png"))

    for name in ["0_shadow", "1_dash_afterimage_S"]:
        Image.open(os.path.join(SRC, "layers", name + ".png")).save(
            os.path.join(ROOT, "layers", name + ".png"))
    halos["S"].save(os.path.join(ROOT, "layers", "2_halo_S.png"))
    capes["S"].save(os.path.join(ROOT, "layers", "3_cape_S.png"))
    bodies["S"].save(os.path.join(ROOT, "layers", "4_body_S.png"))
    scarfs["S"].save(os.path.join(ROOT, "layers", "5_scarf_S.png"))

    shadow = Image.open(os.path.join(ROOT, "layers", "0_shadow.png"))
    anim_info = {}
    for mode, n, ms in [("idle", 12, 140), ("walk", 6, 120), ("run", 8, 80)]:
        camp, clag, samp, slag = SPRING[mode]
        coffs = lag_offsets(mode, n, camp, clag)
        soffs = lag_offsets(mode, n, samp, slag)
        hoffs = halo.spring_offsets(mode, n)
        rows = []
        for dn in DIRS:
            row = []
            for k in range(n):
                ph = 2 * math.pi * k / n
                if mode == "idle":
                    dy = -1 if k in (3, 4, 5) else 0
                    body = halo.offset(bodies[dn], 0, dy)
                    cape = halo.offset(capes[dn], coffs[k][0], dy + coffs[k][1])
                    scarf = halo.offset(scarfs[dn], soffs[k][0], dy + soffs[k][1])
                else:
                    body, _, _ = halo.transform_body(bodies[dn], ph, mode)
                    cape, _, _ = halo.transform_body(capes[dn], ph, mode)
                    scarf, _, _ = halo.transform_body(scarfs[dn], ph, mode)
                    cape = halo.offset(cape, coffs[k][0], coffs[k][1])
                    scarf = halo.offset(scarf, soffs[k][0], soffs[k][1])
                row.append(composite(
                    halo.offset(halos[dn], hoffs[k][0], hoffs[k][1]),
                    cape, body, scarf))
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
        anim_info[mode] = {
            "frames": n, "ms_per_frame": ms,
            "cape_spring_offsets_px": coffs,
            "scarf_spring_offsets_px": soffs,
            "halo_spring_offsets_px": hoffs,
            "sheet": f"anim/elyra_chibi_{mode}_8dir_{n}frames_108x162.png",
            "S_preview_gif": f"anim/S_{mode}_preview.gif"}

    manifest = {
        "cell": CELL, "pivot_in_cell": PIVOT, "baseline_y": PIVOT[1],
        "directions": DIRS,
        "outline": {"color_rgba": OUTLINE, "width_px_at_game_size": 1},
        "source_set": "elyra-chibi-halo-layer-headfix-2026-12-29 (kept as variant)",
        "layers_order": ["0_shadow", "1_dash_afterimage_S", "2_halo",
                         "3_cape", "4_body", "5_scarf"],
        "layers_note": "weapon/VFX excluded (user: not yet); halo/cape/scarf "
                       "separate, never baked into body",
        "body": {"sheet": "elyra_chibi_body_8dir_108x162.png",
                 "cells_dir": "cells_body",
                 "note": "no halo/scarf/cape; painted-under band 3px into "
                         "cape, 4px into scarf (nearest-colour, darkened)"},
        "scarf": {"sheet": "elyra_chibi_scarf_8dir_108x162.png",
                  "cells_dir": "cells_scarf",
                  "draw_order": "above body (wrap over torso/hair bottom)",
                  "anchors_wrap_xy": {d: ANCHOR[d][0] for d in DIRS},
                  "spring": {"model": "damped spring to neck anchor; baked "
                                      "lag offsets in animation",
                             "stiffness": 110, "damping": 14, "mass": 1,
                             "max_offset_px": 3}},
        "cape": {"sheet": "elyra_chibi_cape_8dir_108x162.png",
                 "cells_dir": "cells_cape",
                 "draw_order": "behind body, arm/leg occlusion holes kept",
                 "anchors_shoulder_xy": {d: ANCHOR[d][1] for d in DIRS},
                 "spring": {"model": "damped spring to shoulder anchor + "
                                     "rotation from x-velocity; baked lag "
                                     "offsets in animation",
                            "stiffness": 70, "damping": 10, "mass": 1,
                            "max_offset_px": 4,
                            "tilt_from_x_velocity_deg_per_px": 1.2}},
        "halo": {"sheet": "elyra_chibi_halo_8dir_108x162.png",
                 "cells_dir": "cells_halo",
                 "draw_order": "behind cape/body"},
        "composite_sheet": "elyra_chibi_composite_8dir_108x162.png",
        "pixel_counts": stats,
        "animation": anim_info,
        "method": "polygon-zone + colour-mask cut from headfix body; "
                  "procedural whole-sprite body transform + per-layer "
                  "spring lag offsets; NOT true limb/cloth redraw, "
                  "engine spring NOT RUN",
        "status": "candidate only, not final, Gate 1A 0/18",
    }
    json.dump(manifest, open(os.path.join(ROOT, "manifest.json"), "w"), indent=2)

    # numbered proof at game scale
    tw, th = CELL
    rows_def = [("1  BODY no halo/scarf/cape 8-DIR", [bodies[x] for x in DIRS]),
                ("2  SCARF LAYER ALONE 8-DIR", [scarfs[x] for x in DIRS]),
                ("3  CAPE LAYER ALONE 8-DIR", [capes[x] for x in DIRS]),
                ("4  COMPOSITE halo+cape+body+scarf", [comps[x] for x in DIRS])]
    proof = Image.new("RGB", (tw * 8, th * 5 + 150), (86, 104, 78))
    d = ImageDraw.Draw(proof)
    y = 6
    for title, ims in rows_def:
        d.text((8, y), title, fill=(255, 255, 255), font=font(17)); y += 24
        for i, im in enumerate(ims):
            proof.paste(im, (i * tw, y), im)
            d.text((i * tw + 4, y + 2), f"{i+1} {DIRS[i]}",
                   fill=(255, 220, 120), font=font(15))
        y += th + 8
    d.text((8, y), "5  S RUN 8 FRAMES cape/scarf/halo spring lag",
           fill=(255, 255, 255), font=font(17)); y += 24
    camp, clag, samp, slag = SPRING["run"]
    coffs = lag_offsets("run", 8, camp, clag)
    soffs = lag_offsets("run", 8, samp, slag)
    hoffs = halo.spring_offsets("run", 8)
    for k in range(8):
        ph = 2 * math.pi * k / 8
        body, _, _ = halo.transform_body(bodies["S"], ph, "run")
        cape, _, _ = halo.transform_body(capes["S"], ph, "run")
        scarf, _, _ = halo.transform_body(scarfs["S"], ph, "run")
        f = composite(halo.offset(halos["S"], hoffs[k][0], hoffs[k][1]),
                      halo.offset(cape, coffs[k][0], coffs[k][1]), body,
                      halo.offset(scarf, soffs[k][0], soffs[k][1]))
        proof.paste(f, (k * tw, y), f)
        d.text((k * tw + 4, y + 2), str(k + 1), fill=(255, 220, 120), font=font(15))
    y += th + 8
    proof = proof.crop((0, 0, tw * 8, y))
    proof.save(os.path.join(ROOT, "numbered_proof_scarf_cape_layers.png"))
    print("done", proof.size, json.dumps(stats))

if __name__ == "__main__":
    main()
