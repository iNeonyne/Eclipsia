#!/usr/bin/env python3
"""Elyra walk cycle candidate — cycle15 lane3.

Procedural cutout/warp candidate from the three locked 512x768 refs
(front-fixed / back-fixed / side-nocore). NOT hand-authored final art,
NOT integrated, no git. Detached white shards/crystals in the refs are
removed (largest connected component only) per lane instruction
"no crystals".

Method: each ref is split into body / skirt-sway / scarf-sway layers
(colour+geometry zones, holes in the body underlay nearest-filled).
Each layer is warped per frame by a smooth displacement field
(nearest-neighbour sampling, so source palette is preserved) and
composited skirt -> body -> scarf. 8 frames/direction.
Directions built: S (front), N (back), W (side, facing left),
E (mirror of W). Diagonals SE/SW/NE/NW: plan only, NOT RUN
(see REPORT.md / plan_8dir.png).
"""
import hashlib, json, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

OUT = Path(__file__).resolve().parent
REFS = {
    "S": Path.home() / "workspace/elyra-res/front-fixed-512x768-128c.png",
    "N": Path.home() / "workspace/elyra-res/back-fixed-512x768-128c.png",
    "W": Path.home() / "workspace/elyra-res/side-nocore-512x768-128c.png",
}
H, Wd = 768, 512
Y, X = np.mgrid[0:H, 0:Wd]
NFRAMES = 8
BG = (16, 18, 32, 255)


def load_body(path, direction=""):
    """RGBA sprite = largest non-black component (drops all detached
    shards/crystals and specks). Returns (rgba, removed_px, ncomp)."""
    a = np.array(Image.open(path).convert("RGB"))
    mask = a.max(axis=2) > 0
    lab, n = ndimage.label(mask, structure=np.ones((3, 3)))
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    body = lab == int(np.argmax(sizes))
    rgba = np.dstack([a, np.where(body, 255, 0).astype(np.uint8)])
    rgba[~body] = 0
    if direction == "W":
        # white shard touching the scarf tail tip in the side ref
        white = (a.min(axis=2) > 150) & (X > 415) & (Y > 370)
        removed_extra = int((white & body).sum())
        rgba[white] = 0
        print("side white shard tip px erased", removed_extra)
    return rgba, int(mask.sum() - body.sum()), int(n)


def purple_mask(rgba):
    a = rgba[:, :, :3].astype(int)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    return (rgba[:, :, 3] > 0) & (b > 70) & (b > g + 25) & (r > g + 15)


def box(x0, x1, y0, y1):
    return (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)


def smooth(mask, sigma):
    w = ndimage.gaussian_filter(mask.astype(float), sigma)
    return np.clip(w / (w.max() + 1e-9), 0, 1) if w.max() > 0 else w


def ramp(y0, y1):
    return np.clip((Y - y0) / float(y1 - y0), 0, 1)


# ---- layer zones per view -------------------------------------------
def zones(direction, rgba):
    alpha = rgba[:, :, 3] > 0
    purp = purple_mask(rgba)
    if direction == "S":
        scarf = purp & ((Y < 225) | (box(318, 512, 200, 505)))
        skirt = alpha & (Y >= 345) & (Y <= 685) & ((X < 205) | (X > 305))
        skirt &= ~box(140, 195, 345, 470) & ~box(312, 362, 345, 470)  # arms/hands
    elif direction == "N":
        scarf = purp & ((Y < 215) | (X < 178))
        skirt = alpha & (Y >= 350) & (Y <= 685) & ((X < 202) | (X > 318))
        skirt &= ~box(158, 208, 350, 475) & ~box(300, 352, 350, 475)
    else:  # W side, facing left
        scarf = purp & ((Y < 215) | box(282, 512, 195, 512))
        skirt = alpha & (Y >= 335) & (Y <= 690) & ((X > 272) | box(0, 198, 380, 690))
        skirt &= ~box(218, 282, 335, 500)  # arm/hand column
    scarf = ndimage.binary_dilation(scarf, iterations=2) & alpha & (Y >= 140)
    skirt = (skirt & alpha & ~scarf)
    return scarf, skirt


def split_layers(rgba, scarf_m, skirt_m):
    alpha = rgba[:, :, 3] > 0
    body = rgba.copy()
    body[scarf_m | skirt_m] = 0
    # fill interior holes of the underlay (scarf neck over torso etc.)
    remain = body[:, :, 3] > 0
    bg_lab, _ = ndimage.label(~remain, structure=np.ones((3, 3)))
    border = set(np.unique(np.concatenate(
        [bg_lab[0], bg_lab[-1], bg_lab[:, 0], bg_lab[:, -1]]))) - {0}
    holes = (~remain) & ~np.isin(bg_lab, list(border))
    if holes.any():
        _, idx = ndimage.distance_transform_edt(~remain, return_indices=True)
        filled = body[tuple(idx)]
        body[holes] = filled[holes]
        body[holes, 3] = 255
    skirt = np.where(skirt_m[:, :, None], rgba, 0).astype(np.uint8)
    scarf = np.where(scarf_m[:, :, None], rgba, 0).astype(np.uint8)
    return body, skirt, scarf, int(holes.sum())


# ---- displacement fields --------------------------------------------
def weights(direction, scarf_m, skirt_m):
    w = {}
    w["hem"] = smooth(skirt_m & (Y > 470), 16)
    w["tail"] = smooth(scarf_m & (Y > 225), 14) * ramp(225, 480)
    w["neck"] = smooth(scarf_m & (Y <= 240), 12)
    w["upper"] = smooth(box(120, 392, 110, 330), 26)
    w["hip"] = smooth(box(120, 392, 300, 510), 26)
    w["halo"] = smooth(box(150, 362, 0, 78), 10)
    if direction in ("S", "N"):
        cx = 256
        w["legL"] = smooth(box(178, cx, 405, 768), 20)
        w["legR"] = smooth(box(cx, 338, 405, 768), 20)
        w["armL"] = smooth(box(128, 205, 195, 475), 13)
        w["armR"] = smooth(box(308, 385, 195, 475), 13)
    else:
        w["thigh"] = smooth(box(185, 292, 400, 580), 14)
        w["shin"] = smooth(box(185, 292, 540, 768), 14)
        w["foot"] = smooth(box(170, 300, 630, 768), 12)
        w["arm"] = smooth(box(215, 288, 195, 505), 13)
        w["torso"] = smooth(box(165, 310, 100, 400), 24)
    return w


def fields(direction, w, theta):
    """Return {layer: (dx, dy)} displacement fields for one frame."""
    s, c = math.sin(theta), math.cos(theta)
    bob = 3.0 * math.cos(2 * theta)          # low at contact, high at passing
    F = {k: [np.zeros((H, Wd)), np.zeros((H, Wd))] for k in ("body", "skirt", "scarf")}
    if direction in ("S", "N"):
        sgn = 1.0 if direction == "S" else -1.0
        liftL, liftR = max(0.0, s) * 10, max(0.0, -s) * 10
        b = F["body"]
        b[1] += bob + w["halo"] * 2.5 * math.cos(theta - 0.7)
        b[0] += sgn * s * (5 * w["hip"] - 3 * w["upper"])
        b[1] -= liftL * w["legL"] + liftR * w["legR"]
        b[0] += -2.5 * (liftL / 10) * w["legL"] + 2.5 * (liftR / 10) * w["legR"]
        b[1] += sgn * s * 6 * (w["armR"] - w["armL"])   # arm counter-swing
        b[0] += sgn * s * 3 * (w["armL"] - w["armR"])
        k = F["skirt"]
        k[1] += bob * 0.85
        k[0] += sgn * s * 5 * w["hip"] + math.sin(theta - 0.7) * 9 * w["hem"]
        k[0] += np.sign(X - 256) * (2 + 2 * math.cos(2 * theta)) * w["hem"]
        t = F["scarf"]
        t[1] += bob * 0.9 + math.cos(theta - 1.0) * 7 * w["tail"]
        t[0] += -sgn * s * 3 * w["neck"] + math.sin(theta - 1.0) * 14 * w["tail"]
    else:  # W facing left; E is mirrored afterwards
        b = F["body"]
        b[1] += bob + w["halo"] * 2.5 * math.cos(theta - 0.7) - max(0.0, c) * 15 * w["foot"]
        b[0] += -4 * w["torso"] - s * (15 * w["thigh"] + 36 * w["shin"]) + s * 17 * w["arm"]
        b[1] += -abs(s) * 4 * w["arm"]
        k = F["skirt"]
        k[1] += bob * 0.85 + math.cos(theta - 0.8) * 5 * w["hem"]
        k[0] += (7 + math.sin(theta - 0.8) * 15) * w["hem"] + s * 4 * w["hip"]
        t = F["scarf"]
        t[1] += bob * 0.9 - math.cos(theta - 1.2) * 9 * w["tail"]
        t[0] += -4 * w["neck"] + (6 + math.sin(theta - 1.2) * 21) * w["tail"]
    return {k: (v[0], v[1]) for k, v in F.items()}


def warp(rgba, dx, dy):
    sx = np.clip(np.round(X - dx).astype(int), 0, Wd - 1)
    sy = np.clip(np.round(Y - dy).astype(int), 0, H - 1)
    out = rgba[sy, sx].copy()
    valid = (X - dx >= 0) & (X - dx < Wd) & (Y - dy >= 0) & (Y - dy < H)
    out[~valid] = 0
    return out


def over(base, top):
    m = top[:, :, 3] > 0
    out = base.copy(); out[m] = top[m]
    return out


def runtime(master):
    """256x384: 2x2 dominant/average-of-opaque, snapped to master palette."""
    a = master.reshape(384, 2, 256, 2, 4).astype(float)
    alpha = a[:, :, :, :, 3] / 255.0
    cnt = alpha.sum(axis=(1, 3))
    col = (a[:, :, :, :, :3] * alpha[:, :, :, :, None]).sum(axis=(1, 3))
    col = np.divide(col, cnt[:, :, None], out=np.zeros_like(col), where=cnt[:, :, None] > 0)
    pal = np.unique(master[master[:, :, 3] > 0][:, :3], axis=0).astype(float)
    flat = col.reshape(-1, 3); snapped = np.empty_like(flat)
    for i in range(0, len(flat), 8192):
        d = ((flat[i:i + 8192, None, :] - pal[None]) ** 2).sum(axis=2)
        snapped[i:i + 8192] = pal[d.argmin(axis=1)]
    out = np.dstack([snapped.reshape(384, 256, 3),
                     np.where(cnt >= 2, 255, 0)[:, :, None]]).astype(np.uint8)
    out[out[:, :, 3] == 0] = 0
    return out


def on_bg(rgba, bg=BG):
    im = Image.new("RGBA", (rgba.shape[1], rgba.shape[0]), bg)
    im.alpha_composite(Image.fromarray(rgba))
    return im.convert("RGB")


def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def main():
    metrics = {"status": "CANDIDATE procedural warp, not final/integrated",
               "frames_per_direction": NFRAMES, "directions_built": ["S", "N", "W", "E"],
               "directions_plan_only_NOT_RUN": ["SE", "SW", "NE", "NW"], "views": {}}
    composites, layer_samples = {}, {}
    for direction, ref in REFS.items():
        rgba, removed, ncomp = load_body(ref, direction)
        scarf_m, skirt_m = zones(direction, rgba)
        body, skirt, scarf, holes = split_layers(rgba, scarf_m, skirt_m)
        w = weights(direction, scarf_m, skirt_m)
        layers = {"body": body, "skirt": skirt, "scarf": scarf}
        frames = []
        for f in range(NFRAMES):
            F = fields(direction, w, 2 * math.pi * f / NFRAMES)
            warped = {k: warp(layers[k], *F[k]) for k in layers}
            comp = over(over(warped["skirt"], warped["body"]), warped["scarf"])
            frames.append((comp, warped))
        composites[direction] = frames
        layer_samples[direction] = frames[2][1]
        ys, xs = np.where(rgba[:, :, 3] > 0)
        metrics["views"][direction] = {
            "ref": str(ref), "ref_sha256": hashlib.sha256(ref.read_bytes()).hexdigest(),
            "ref_bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
            "detached_crystal_speck_px_removed": removed, "components_in_ref": ncomp,
            "scarf_layer_px": int(scarf_m.sum()), "skirt_layer_px": int(skirt_m.sum()),
            "underlay_holes_filled_px": holes}
    # E = mirror of W
    composites["E"] = [(c[:, ::-1].copy(), {k: v[:, ::-1].copy() for k, v in ly.items()})
                       for c, ly in composites["W"]]
    layer_samples["E"] = composites["E"][2][1]
    metrics["views"]["E"] = {"derived": "horizontal mirror of W (scarf side flips)"}

    order = ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]
    for direction in ("S", "N", "W", "E"):
        fdir = OUT / "frames" / direction; fdir.mkdir(parents=True, exist_ok=True)
        ldir = OUT / "layers" / direction; ldir.mkdir(parents=True, exist_ok=True)
        stats = []; rt_frames = []
        for f, (comp, warped) in enumerate(composites[direction]):
            Image.fromarray(comp).save(fdir / f"elyra_walk_{direction}_f{f}_512x768.png")
            rt = runtime(comp); rt_frames.append(rt)
            Image.fromarray(rt).save(fdir / f"elyra_walk_{direction}_f{f}_256x384.png")
            for k, ly in warped.items():
                Image.fromarray(ly).save(ldir / f"elyra_walk_{direction}_f{f}_{k}_512x768.png")
            alpha = comp[:, :, 3] > 0
            lab, n = ndimage.label(alpha, structure=np.ones((3, 3)))
            sizes = sorted(np.bincount(lab.ravel())[1:], reverse=True)
            ys, xs = np.where(alpha)
            stats.append({"frame": f, "bbox": [int(xs.min()), int(ys.min()),
                                               int(xs.max()), int(ys.max())],
                          "opaque_px": int(alpha.sum()),
                          "components": int(n),
                          "largest_detached_px": int(sizes[1]) if len(sizes) > 1 else 0,
                          "colours": int(len(np.unique(comp[alpha][:, :3].astype(np.int32) @ [65536, 256, 1])))})
        metrics["views"][direction]["frame_stats"] = stats
        gif = [on_bg(rt) for rt in rt_frames]
        gif[0].save(OUT / f"preview_walk_{direction}.gif", save_all=True,
                    append_images=gif[1:], duration=120, loop=0)

    # contact sheet: rows = built directions, cols = frames
    cw, ch, lab_h = 176, 264, 26
    sheet = Image.new("RGB", (cw * 8, (ch + lab_h) * 4), (10, 11, 20))
    d = ImageDraw.Draw(sheet)
    for r, direction in enumerate(("S", "N", "W", "E")):
        for f, (comp, _) in enumerate(composites[direction]):
            thumb = on_bg(comp).resize((cw, ch), Image.NEAREST)
            sheet.paste(thumb, (f * cw, r * (ch + lab_h) + lab_h))
        d.text((6, r * (ch + lab_h) + 5),
               f"walk {direction}  f0..f7  (512x768 master, 8f @120ms)",
               fill=(235, 230, 220), font=font(16))
    sheet.save(OUT / "contact_sheet_walk.png")

    # layer sheet: frame 2, body / skirt / scarf / composite
    lw, lh = 224, 336
    lsheet = Image.new("RGB", (lw * 4, (lh + lab_h) * 4), (24, 24, 30))
    d = ImageDraw.Draw(lsheet)
    for r, direction in enumerate(("S", "N", "W", "E")):
        cols = [layer_samples[direction]["body"], layer_samples[direction]["skirt"],
                layer_samples[direction]["scarf"], composites[direction][2][0]]
        for ci, arr in enumerate(cols):
            lsheet.paste(on_bg(arr, (24, 24, 30, 255)).resize((lw, lh), Image.NEAREST),
                         (ci * lw, r * (lh + lab_h) + lab_h))
        for ci, name in enumerate(("body", "skirt sway", "scarf sway", "composite f2")):
            d.text((ci * lw + 6, r * (lh + lab_h) + 5), f"{direction} {name}",
                   fill=(235, 230, 220), font=font(16))
    lsheet.save(OUT / "contact_sheet_layers.png")

    # 8-dir plan diagram
    cell, ph = 300, 450
    plan = Image.new("RGB", (cell * 3, ph * 3), (10, 11, 20))
    d = ImageDraw.Draw(plan)
    grid = {"NW": (0, 0), "N": (1, 0), "NE": (2, 0), "W": (0, 1), "E": (2, 1),
            "SW": (0, 2), "S": (1, 2), "SE": (2, 2)}
    for direction, (gx, gy) in grid.items():
        x0, y0 = gx * cell, gy * ph
        if direction in composites:
            thumb = on_bg(composites[direction][0][0]).resize((cell, ph - 34), Image.NEAREST)
            plan.paste(thumb, (x0, y0 + 34))
            d.text((x0 + 8, y0 + 8), f"{direction} BUILT 8f candidate",
                   fill=(150, 240, 170), font=font(19))
        else:
            d.rectangle([x0 + 14, y0 + 48, x0 + cell - 14, y0 + ph - 14],
                        outline=(120, 120, 140), width=3)
            d.text((x0 + 8, y0 + 8), f"{direction} PLAN ONLY - NOT RUN",
                   fill=(240, 190, 120), font=font(19))
            for i, line in enumerate(["needs diagonal ref or",
                                      "3/4 authoring pass;",
                                      "reuse phase/layer rig,",
                                      "scarf trails opposite",
                                      "travel, skirt lag 0.7rad"]):
                d.text((x0 + 34, y0 + 150 + i * 34), line,
                       fill=(200, 200, 210), font=font(19))
    d.text((cell + 40, ph + 190), "ELYRA 8-DIR WALK PLAN\ncycle15 candidate\nno crystals",
           fill=(235, 230, 220), font=font(26))
    plan.save(OUT / "plan_8dir.png")

    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps({k: v.get("frame_stats") for k, v in metrics["views"].items()}, indent=1))
    print("views:", {k: {kk: vv for kk, vv in v.items() if kk != "frame_stats"}
                     for k, v in metrics["views"].items()})


if __name__ == "__main__":
    main()
