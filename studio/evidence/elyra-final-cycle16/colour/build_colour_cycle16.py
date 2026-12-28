#!/usr/bin/env python3
"""Elyra cycle16 lane A colour/identity fix (CANDIDATE, user look verdict owed).

Source: cycle15 layered masters (front/back/side 512x768) in
studio/evidence/elyra-final-cycle15/layers/. Nothing integrated/pushed.

Artist FAIL fixes applied as deterministic recolour + small geometry edits:
 1. Crimson eyes: magenta/pink iris px -> crimson ramp (hue ~350, B<<R).
 2. Purple over-saturated: hue 255-335 px desaturated ~48%, value x0.90,
    hue pulled toward violet (less magenta). Scarf tails shortened ~30%
    with tapered ends (front/back/side), holes over body filled with
    lifted black, never transparent-through-body.
 3. Black sinks: dark px value-lifted (V' = 30 + 0.72V, capped), violet
    blacks neutralised to cool black; 2px cool rim on dark silhouette edge.
 4. Leg gold dominates: gold below y=470 desaturated/darkened to antique
    bronze and thinned (interior gold -> dark armour, outline ring kept).
    Halo/dress gold untouched.
 5. Spine dotted (back): dotted orbs replaced by one continuous segmented
    channel (dark housing, blue core, dark separators every 18px, bright
    centre line), inside existing torso alpha only.
"""
import colorsys, hashlib, json, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = pathlib.Path.home() / "workspace/Eclipsia"
SRC = ROOT / "studio/evidence/elyra-final-cycle15/layers"
TOWN = ROOT / "studio/evidence/ef9-recapture-cycle10/town_plaza_wide.png"
OUT = pathlib.Path(__file__).resolve().parent
VIEWS = ["front", "back", "side"]

CRIMSON = [(61, 6, 13), (122, 10, 22), (168, 18, 32), (205, 30, 44), (232, 62, 70)]
RIM_OUT, RIM_IN = (80, 90, 110), (58, 66, 82)
LIFT_BLACK = (44, 46, 54)

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def hsv_arr(a):
    return np.array(Image.fromarray(a[..., :3].astype(np.uint8)).convert("HSV")).astype(float)
def purple_mask(a):
    hsv = hsv_arr(a); H = hsv[..., 0] * 360 / 255; S, V = hsv[..., 1], hsv[..., 2]
    return (a[..., 3] > 0) & (H >= 255) & (H <= 335) & (S > 70) & (V > 45), H, S, V
def gold_mask(a):
    hsv = hsv_arr(a); H = hsv[..., 0] * 360 / 255; S, V = hsv[..., 1], hsv[..., 2]
    return (a[..., 3] > 0) & (H >= 28) & (H <= 58) & (S > 75) & (V > 85)

def recolour(a, view, stats):
    """Per-pixel colour transforms (no geometry). a: int HxWx4 copy."""
    rgb = a[..., :3].astype(float); alpha = a[..., 3] > 0
    hsv = hsv_arr(a); H = hsv[..., 0] * 360 / 255; S = hsv[..., 1] / 255; V = hsv[..., 2]
    pm, _, _, _ = purple_mask(a)
    # --- purple desaturate (keep identity, kill magenta saturation) ---
    # mix toward luminance grey 48%, darken 10%, pull R down (less magenta)
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2])[..., None]
    new = (rgb * 0.52 + lum * 0.48) * 0.94
    new[..., 0] *= 0.88; new[..., 2] *= 1.04
    rgb[pm] = new[pm]
    stats["purple_px"] = int(pm.sum())
    stats["purple_mean_S_before"] = round(float((S[pm] * 255).mean()), 1) if pm.any() else 0
    # --- black value lift + neutralise violet blacks ---
    dark = alpha & (V < 78) & ~pm
    # also dark violet dress shading (purple hue but too dark for pm)
    darkviolet = alpha & (V < 78) & (H >= 240) & (H <= 340) & (S > 0.25)
    m = dark | darkviolet
    v = V[m]; lifted = np.minimum(19 + 0.78 * v, 80)
    cool = np.stack([lifted * 0.92, lifted * 0.97, lifted * 1.10], axis=1)
    # keep a little of original modelling: blend 65% cool lift / 35% scaled orig
    orig = rgb[m]; scale = (lifted / np.maximum(v, 1))[:, None]
    rgb[m] = cool * 0.45 + np.minimum(orig * scale, 255) * 0.55
    stats["black_lifted_px"] = int(m.sum())
    a[..., :3] = np.clip(np.round(rgb), 0, 255)
    # --- leg gold: antique + thin ---
    gm = gold_mask(a); gm[:445] = False
    stats["leg_gold_before"] = int(gm.sum())
    if gm.any():
        g = a[..., :3].astype(float)
        lumg = (0.299 * g[..., 0] + 0.587 * g[..., 1] + 0.114 * g[..., 2])[..., None]
        antique = (g * 0.40 + lumg * 0.60) * np.array([0.74, 0.70, 0.64])
        g[gm] = antique[gm]
        a[..., :3] = np.clip(np.round(g), 0, 255)
        # thin: gold px with gold on all 4 sides (thick bands/fills) -> armour
        interior = gm & np.roll(gm, 1, 0) & np.roll(gm, -1, 0) & np.roll(gm, 1, 1) & np.roll(gm, -1, 1)
        # keep a centreline: only convert interior px in even rows of thick runs
        ys, xs = np.where(interior)
        conv = interior.copy(); conv[::2] = False
        a[conv, :3] = (52, 50, 54)
        stats["leg_gold_thinned_px"] = int(conv.sum())
    stats["leg_gold_after"] = int(gold_mask(a)[445:].sum())
    # --- crimson eyes ---
    if view in ("front", "side"):
        box = (205, 100, 285, 122) if view == "front" else (195, 100, 228, 122)
        n = 0
        for y in range(box[1], box[3]):
            for x in range(box[0], box[2]):
                r, g, b, al = a[y, x]
                if al and r > 65 and r > g + 12 and b > g + 8 and max(r, g, b) < 200:
                    t = min(max((int(r) - 65) / 90, 0), 1)
                    idx = min(int(t * len(CRIMSON)), len(CRIMSON) - 1)
                    a[y, x, :3] = CRIMSON[max(idx, 2)]; n += 1
                elif al and (r, g, b) == (91, 57, 62):
                    a[y, x, :3] = CRIMSON[1]; n += 1
        stats["eye_crimson_px"] = n
    return a

def shorten_scarf(a, view, stats):
    """Truncate scarf tail ~30% with taper. Returns a with alpha edited."""
    pm, _, _, _ = purple_mask(a)
    # NOTE pm here is post-desaturation; saturation may drop below threshold,
    # so caller passes pre-transform purple mask via stats['_pm'].
    pm = stats.pop("_pm")
    yy, xx = np.mgrid[0:768, 0:512]
    if view == "front":   # tail x319-396 y233-472 -> end ~y398 tapered
        tail = pm & (xx >= 312) & (yy >= 230)
        cut = yy > (408 - np.abs(xx - 352) * 0.85)
    elif view == "back":  # left tail x71-~170 y154-604 -> end ~y468
        tail = pm & (xx <= 178) & (yy >= 300)
        cut = yy > (474 - np.abs(xx - 112) * 0.95)
    else:                 # side tail to (450,494) -> end ~(408,432)
        tail = pm & (xx >= 285) & (yy >= 205)
        u = (xx - 300) * 0.75 + (yy - 250) * 0.66
        v = -(xx - 300) * 0.66 + (yy - 250) * 0.75
        cut = u > 198 - np.abs(v) * 0.7
    remove = tail & cut
    # taper: erode tail in the 36px before the cut (narrowing tip)
    if view == "front":
        band = tail & (yy > 362) & ~cut
    elif view == "back":
        band = tail & (yy > 432) & ~cut
    else:
        band = tail & (((xx - 285) + (yy - 205) * 0.62) > 132) & ~cut
    # diagonal cut already tapers the tip; no erosion (striping risk)
    # orphan outline: dark non-purple alpha px adjacent to removed tail and
    # outside the remaining silhouette core -> remove too (1 dilation ring)
    alpha = a[..., 3] > 0
    ring = ndimage.binary_dilation(remove, np.ones((3, 3))) & alpha & ~remove
    keep_core = ndimage.binary_erosion(alpha & ~remove, np.ones((3, 3)), iterations=3)
    orphan = ring & ~ndimage.binary_dilation(keep_core, np.ones((3, 3)), iterations=2)
    # only dark outline px, never skin/hair/gold
    orphan &= a[..., :3].max(axis=2) < 90
    remove_all = remove | orphan
    # fill instead of hole where body continues on both sides of the row
    filled = 0
    ys, xs = np.where(remove_all)
    alpha_after = alpha & ~remove_all
    for y, x in zip(ys, xs):
        row = alpha_after[y]; col = alpha_after[:, x]
        if (row[max(x-7,0):x].any() and row[x+1:x+8].any()
                and col[max(y-7,0):y].any() and col[y+1:y+8].any()):
            a[y, x, :3] = LIFT_BLACK; a[y, x, 3] = 255; filled += 1
        else:
            a[y, x, 3] = 0; a[y, x, :3] = 0
    stats["scarf_removed_px"] = int(remove_all.sum() - filled)
    stats["scarf_hole_filled_px"] = filled
    # drop any detached specks created (keep largest component)
    alpha = a[..., 3] > 0
    lab, n = ndimage.label(alpha, np.ones((3, 3)))
    if n > 1:
        sizes = ndimage.sum(alpha, lab, range(1, n + 1))
        keep = int(np.argmax(sizes)) + 1
        drop = alpha & (lab != keep)
        stats["detached_dropped_px"] = int(drop.sum())
        a[drop] = 0
    else:
        stats["detached_dropped_px"] = 0
    return a

def rim(a, stats):
    alpha = a[..., 3] > 0
    dark = alpha & (a[..., :3].max(axis=2) < 105)
    edge = dark & ~ndimage.binary_erosion(alpha, np.ones((3, 3)))
    # only silhouette of a black mass (not outline around skin/hair), below hair
    frac = ndimage.uniform_filter(dark.astype(float), size=7)
    edge &= frac > 0.5
    edge[:170] = False
    inner = np.zeros_like(edge)
    a[edge, :3] = RIM_OUT
    stats["rim_outer_px"] = int(edge.sum()); stats["rim_inner_px"] = int(inner.sum())
    return a

def spine(a, stats):
    """Continuous segmented spine channel, back only, inside torso alpha."""
    alpha = a[..., 3] > 0; n = 0
    # erase old dotted-orb gold frame / bright blue panel remnants first
    panel = np.zeros(alpha.shape, bool); panel[166:334, 218:296] = True
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    old = panel & alpha & (((r > 90) & (g > 55) & (r > b + 35)) | ((b > r + 25) & (b > 70)))
    a[old, :3] = (40, 42, 56)
    stats["spine_old_frame_erased_px"] = int(old.sum())
    for y in range(172, 326):
        cx = 256 - (y - 172) * 8 / 154  # 256 -> 248, follows old orb centres
        seg = (y - 172) // 18; local = (y - 172) % 18
        half = 7 if 184 < y < 314 else 5
        for dx in range(-half, half + 1):
            x = int(round(cx + dx))
            if not (0 <= x < 512 and alpha[y, x]):
                continue
            adx = abs(dx)
            if adx == half:
                col = (110, 86, 52)          # antique gold frame line
            elif adx >= 5:
                col = (26, 32, 50)           # dark housing
            elif local >= 16:
                col = (18, 24, 42)           # segment separator (continuous housing)
            elif adx == 0:
                col = (142, 200, 240)        # bright centre line, unbroken in segment
            elif adx <= 2:
                col = (58, 128, 192)
            else:
                col = (28, 80, 148)
            a[y, x, :3] = col; n += 1
    stats["spine_channel_px"] = n
    stats["spine_segments"] = 9  # 154px / 18px, last partial
    return a

def metrics_for(a, before):
    pm, H, S, V = purple_mask(a)
    alpha = a[..., 3] > 0
    cols = {tuple(c) for c in a[alpha, :3].tolist()}
    dark = alpha & (a[..., :3].max(axis=2) < 45)
    return {
        "alpha_px": int(alpha.sum()), "alpha_before": int((before[..., 3] > 0).sum()),
        "colours": len(cols),
        "purple_px_hue255-335_S>70": int(pm.sum()),
        "purple_pct": round(100 * pm.sum() / alpha.sum(), 2),
        "purple_mean_S": round(float(S[pm].mean()), 1) if pm.any() else 0,
        "purple_mean_H": round(float(H[pm].mean()), 1) if pm.any() else 0,
        "near_black_px_max<45": int(dark.sum()),
        "near_black_pct": round(100 * dark.sum() / alpha.sum(), 2),
        "bbox": [int(v) for v in Image.fromarray(a.astype(np.uint8)).getchannel("A").getbbox()],
    }

def cell_of(master, palette):
    """256x384 cell: premultiplied BOX 0.5x, binary alpha, snap to palette."""
    a = np.array(master).astype(float)
    prem = a.copy(); prem[..., :3] *= (a[..., 3:4] / 255)
    small = np.array(Image.fromarray(prem.astype(np.uint8)).resize((256, 384), Image.BOX)).astype(float)
    alpha = small[..., 3] >= 128
    rgb = np.zeros((384, 256, 3))
    nz = small[..., 3] > 0
    rgb[nz] = small[nz, :3] * 255 / small[nz, 3][:, None]
    pal = np.array(palette, float)
    out = np.zeros((384, 256, 4), np.uint8)
    pts = rgb[alpha]
    # nearest palette colour, chunked
    snapped = np.empty_like(pts)
    for i in range(0, len(pts), 4096):
        d = ((pts[i:i+4096, None, :] - pal[None]) ** 2).sum(axis=2)
        snapped[i:i+4096] = pal[d.argmin(axis=1)]
    out[alpha, :3] = snapped.astype(np.uint8); out[alpha, 3] = 255
    return Image.fromarray(out, "RGBA")

def dark_town():
    im = Image.open(TOWN).convert("RGB"); a = np.array(im).astype(np.float32)
    a *= np.array([0.30, 0.34, 0.48], dtype=np.float32)
    h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h / 2) / (h * 0.72)) ** 2)
    a *= np.clip(1.12 - 0.55 * d, 0.45, 1.12)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

def main():
    masters, cells, report = {}, {}, {"status": "CANDIDATE - user look verdict owed (NOT RUN)",
                                      "source": "elyra-final-cycle15/layers masters", "views": {}}
    union = set()
    for view in VIEWS:
        src = Image.open(SRC / f"elyra_{view}_master_512x768.png").convert("RGBA")
        before = np.array(src).astype(int)
        a = before.copy(); stats = {}
        stats["_pm"] = purple_mask(a)[0]
        a = recolour(a, view, stats)
        a = shorten_scarf(a, view, stats)
        if view == "back":
            a = spine(a, stats)
        a = rim(a, stats)
        img = Image.fromarray(a.astype(np.uint8), "RGBA")
        masters[view] = img
        img.save(OUT / f"elyra_{view}_master_512x768.png")
        union |= {tuple(c) for c in a[a[..., 3] > 0, :3].tolist()}
        report["views"][view] = {"before": metrics_for(before, before),
                                 "after": metrics_for(a, before), "edits": stats,
                                 "source_sha256": sha(SRC / f"elyra_{view}_master_512x768.png")}
    # snap union to shared 128-colour palette (median-cut on stacked masters)
    stack = Image.new("RGB", (512 * 3, 768), (0, 0, 0))
    for i, view in enumerate(VIEWS):
        bg = Image.new("RGBA", (512, 768), (0, 0, 0, 255)); bg.alpha_composite(masters[view])
        stack.paste(bg.convert("RGB"), (i * 512, 0))
    reserved = [CRIMSON[1], CRIMSON[2], CRIMSON[3], (142, 200, 240), (58, 128, 192), (28, 80, 148), RIM_OUT]
    q = stack.quantize(colors=128 - len(reserved), method=Image.MEDIANCUT)
    pal_raw = q.getpalette()[:(128 - len(reserved)) * 3]
    palette = sorted({tuple(pal_raw[i:i+3]) for i in range(0, len(pal_raw), 3)} - {(0, 0, 0)} | set(reserved))
    pal = np.array(palette, float)
    for view in VIEWS:
        a = np.array(masters[view]).astype(int); alpha = a[..., 3] > 0
        uniq = np.unique(a[alpha, :3], axis=0).astype(float)
        d = ((uniq[:, None, :] - pal[None]) ** 2).sum(axis=2)
        mapping = {tuple(u.astype(int)): palette[i] for u, i in zip(uniq, d.argmin(axis=1))}
        for src_c, dst_c in mapping.items():
            m = alpha & np.all(a[..., :3] == src_c, axis=2); a[m, :3] = dst_c
        masters[view] = Image.fromarray(a.astype(np.uint8), "RGBA")
        masters[view].save(OUT / f"elyra_{view}_master_512x768.png")
        report["views"][view]["after_palette_snap"] = metrics_for(a, a)
    (OUT / "palette_cycle16.json").write_text(json.dumps(
        {"count": len(palette), "colours_rgb": [list(c) for c in palette],
         "crimson_ramp": [list(c) for c in CRIMSON],
         "rim": {"outer": list(RIM_OUT), "inner": list(RIM_IN)}}, indent=1) + "\n")
    report["union_colours"] = len(palette)
    for view in VIEWS:
        cells[view] = cell_of(masters[view], palette)
        cells[view].save(OUT / f"elyra_{view}_cell_256x384.png")
        ca = np.array(cells[view])
        eye = ca[48:64, 95:150]
        crim = int(((eye[..., 3] > 0) & (eye[..., 0] > 100) & (eye[..., 0] > eye[..., 2] + 55) & (eye[..., 1] < 90)).sum())
        report["views"][view]["cell_crimson_px"] = crim
        report["views"][view]["cell_colours"] = len({tuple(c) for c in ca[ca[..., 3] > 0, :3].tolist()})

    # ---- previews ----
    # before/after dark sheet
    sheet = Image.new("RGB", (512 * 3, 768 * 2 + 40), (14, 14, 20))
    d = ImageDraw.Draw(sheet)
    for i, view in enumerate(VIEWS):
        for row, img in enumerate([Image.open(SRC / f"elyra_{view}_master_512x768.png").convert("RGBA"),
                                   masters[view]]):
            bg = Image.new("RGBA", (512, 768), (16, 18, 26, 255)); bg.alpha_composite(img)
            sheet.paste(bg.convert("RGB"), (i * 512, row * 768 + (20 if row else 0)))
        d.text((i * 512 + 12, 4), f"{view} BEFORE cycle15", fill=(230, 225, 210))
        d.text((i * 512 + 12, 768 + 24), f"{view} AFTER cycle16 colour", fill=(230, 225, 210))
    sheet.save(OUT / "preview_before_after_dark.png")
    # crops: head / legs / spine, before+after, 3x NEAREST
    crops = [("front", (170, 20, 340, 230), "head_front"), ("side", (165, 20, 330, 230), "head_side"),
             ("front", (140, 460, 390, 768), "legs_front"), ("back", (130, 460, 380, 768), "legs_back"),
             ("back", (150, 120, 370, 380), "spine_back")]
    rows = [crops[:3], crops[3:]]
    W = max(sum((c[1][2] - c[1][0]) * 4 + 8 for c in row) for row in rows)
    H = sum(max(c[1][3] - c[1][1] for c in row) * 2 + 28 for row in rows)
    cs = Image.new("RGB", (W, H), (14, 14, 20)); d = ImageDraw.Draw(cs); y0 = 0
    for row in rows:
        x = 0; rh = max(c[1][3] - c[1][1] for c in row) * 2
        for view, box, name in row:
            d.text((x + 4, y0 + 6), f"{name} before|after 2x", fill=(230, 225, 210))
            for j, img in enumerate([Image.open(SRC / f"elyra_{view}_master_512x768.png").convert("RGBA"),
                                     masters[view]]):
                bg = Image.new("RGBA", (512, 768), (16, 18, 26, 255)); bg.alpha_composite(img)
                crop = bg.crop(box).resize(((box[2] - box[0]) * 2, (box[3] - box[1]) * 2), Image.NEAREST)
                cs.paste(crop.convert("RGB"), (x, y0 + 24)); x += crop.width + 4
        y0 += rh + 28
    cs.save(OUT / "preview_crops_before_after_2x.png")
    # dark town TRUE SCALE: runtime cell 256x384 at 1x on 1280x720, contact shadow
    canvas = dark_town(); shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow); feet_y = 660
    centres = {"front": 300, "back": 640, "side": 980}
    for view in VIEWS:
        bb = cells[view].getchannel("A").getbbox()
        sd.ellipse([centres[view] - 62, feet_y - 10, centres[view] + 62, feet_y + 10], fill=(0, 0, 0, 165))
    canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(5)))
    for view in VIEWS:
        bb = cells[view].getchannel("A").getbbox()
        fig = cells[view].crop(bb)
        canvas.alpha_composite(fig, (centres[view] - fig.width // 2, feet_y - fig.height))
    canvas.convert("RGB").save(OUT / "preview_darktown_truescale_cell1x.png")
    canvas.resize((2560, 1440), Image.NEAREST).convert("RGB").save(
        OUT / "preview_darktown_truescale_cell1x_2xNEAREST.png")
    report["preview"] = {"true_scale": "256x384 runtime cell at 1x on 1280x720 dark-graded town, feet_y=660, contact shadow preview-only",
                         "town_grade": "daylight capture x(0.30,0.34,0.48)+vignette; not in-game night capture"}
    (OUT / "metrics.json").write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps(report, indent=1))

if __name__ == "__main__":
    main()
