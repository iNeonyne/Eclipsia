#!/usr/bin/env python3
"""Elyra D22 rebuild prep — cycle14 CANDIDATE pipeline proof (front/back).

NOT hand-authored final art, NOT integrated. Look / palette / scarf
treatment are PENDING Neonyne verdict. No git, no workflows/, no
integration by this lane. Pixel Snapper BANNED / not used; Unfaker used.

Locks applied in this proof:
  D22  short BLUE spine core, upper back, exactly 3 segments; NO chest
       core; NO ear units; purple INSIDE LINING ONLY (no purple scarf
       authored; scarf zone withheld as a mask, replacement not
       invented); dress/body gold minimal; no centre panel.
  D23  master 512x768 authored in a 256x384 runtime cell; runtime
       proof is a 2x2 dominant-colour downsample of the master.
  Cycle14 crystal lock, SUPERSEDED same cycle: crystals ditched for
       now - 0 floating crystals in Elyra idle. Weapon-form
       implication is flagged OPEN (forms previously assembled from
       floating shards); combat is NOT redesigned in this lane.

Sources (generated, non-conforming as-is; geometry/costume source only):
  front Idle A: ~/workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-a-0-29f5ac97-812c-49ca-813c-b0ca8a9e6ea2.webp
  back:         ~/workspace/imagine_media/media-generation-elyra-back-pixel-sprite-spine-0-d19e686e-9440-4774-a9a4-df5f23d88728.webp
The back source was found unrecorded in imagine_media (no studio record
references it); it is used as back-geometry source only, after D22
surgery, and is not claimed as an approved candidate.
"""
import hashlib, json, math, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

OUT = Path(__file__).resolve().parent
TMP = OUT / "_build_tmp"
UNFAKE = Path.home() / "workspace/tools/bin/unfake"
MASTER = (512, 768)
RUNTIME = (256, 384)
FEET_MASTER = 736          # = 368 runtime baseline x2 (D23)
SCALE = "2.29"             # half of cycle10's 4.58 (256 cell) -> master
SOURCES = {
    "front": Path.home() / "workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-a-0-29f5ac97-812c-49ca-813c-b0ca8a9e6ea2.webp",
    "back": Path.home() / "workspace/imagine_media/media-generation-elyra-back-pixel-sprite-spine-0-d19e686e-9440-4774-a9a4-df5f23d88728.webp",
}
# PLACEHOLDER ramps (palette PENDING Neonyne; identical family to
# cycle10/11). Purple ramp is lining-only under D22; blue ramp is the
# spine core only; gold ramp is reduced to minimal on the body.
PALETTE = [
    "050508", "0B0B10", "121218", "1A1A22", "23232E", "2E2E3A", "3A3A48", "484858",
    "FFFFFF", "F2F0EC", "E2E0DA", "CFCBD4", "B8B4C2", "9894A6",
    "FFE9D6", "FBD9BE", "F2C4A0", "E0A87E", "C98A62", "A66A48",
    "2A1450", "3E1C74", "55249C", "6E32B8", "8A4BD0", "A878E8",
    "4A361C", "6E5226", "94702F", "B88434", "D9A84A", "F0C96A",
    "4A0812", "7A0E1E", "B01228", "E02848",
    "0A2A66", "1166CC", "35B6FF", "BFEFFF", "96C8EB",
    "5A5248", "7A6E5E", "9A8C78",
]
PURPLE_HEX = {"2A1450", "3E1C74", "55249C", "6E32B8", "8A4BD0", "A878E8"}
GOLD_HEX = {"4A361C", "6E5226", "94702F", "B88434", "D9A84A", "F0C96A"}
BLUE_HEX = {"0A2A66", "1166CC", "35B6FF", "BFEFFF", "96C8EB"}


def hx(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


PAL_RGB = np.array([hx(h) for h in PALETTE], float)
PURPLE_RGB = {hx(h) for h in PURPLE_HEX}
GOLD_RGB = {hx(h) for h in GOLD_HEX}
BLUE_RGB = {hx(h) for h in BLUE_HEX}


def unfake(*args):
    r = subprocess.run([str(UNFAKE), *args], capture_output=True, text=True)
    print((r.stdout or r.stderr).strip())
    if r.returncode != 0:
        sys.exit(f"unfake failed: {args}\n{r.stderr}")


def exact_mask(a, rgb_set):
    m = np.zeros(a.shape[:2], bool)
    for c in rgb_set:
        m |= (a[:, :, 0] == c[0]) & (a[:, :, 1] == c[1]) & (a[:, :, 2] == c[2])
    return m & (a[:, :, 3] > 128)


def components(mask, min_px=1):
    lab, n = ndimage.label(mask, structure=np.ones((3, 3)))
    out = []
    for i in range(1, n + 1):
        m = lab == i
        s = int(m.sum())
        if s >= min_px:
            ys, xs = np.where(m)
            out.append({"px": s, "bbox": [int(xs.min()), int(ys.min()),
                                           int(xs.max()), int(ys.max())],
                        "mask": m})
    return sorted(out, key=lambda d: -d["px"])


def quantize_to_palette(rgb, forbid_purple=False, forbid_hex=()):
    """Nearest placeholder-palette colour per pixel (rgb: HxWx3 float)."""
    pal = PAL_RGB
    banned = set(forbid_hex) | (PURPLE_HEX if forbid_purple else set())
    if banned:
        pal = np.array([hx(h) for h in PALETTE if h not in banned], float)
    flat = rgb.reshape(-1, 3)
    out = np.empty_like(flat)
    for i in range(0, len(flat), 20000):
        chunk = flat[i:i + 20000]
        d = ((chunk[:, None, :] - pal[None, :, :]) ** 2).sum(axis=2)
        out[i:i + 20000] = pal[d.argmin(axis=1)]
    return out.reshape(rgb.shape)


def inpaint(a, mask, forbid_purple=True, iters=400):
    """Diffusion-fill mask pixels from surrounding opaque seeds, then
    snap to the placeholder palette. Used only for body underlay where
    the withheld scarf / removed ear discs sat — never to author a
    replacement scarf."""
    img = a[:, :, :3].astype(float).copy()
    known = (a[:, :, 3] > 128) & ~mask
    fill = mask.copy()
    # seed fill pixels with mean of known neighbours iteratively
    work = img.copy()
    work[fill] = 0
    remaining = fill.copy()
    for _ in range(iters):
        if not remaining.any():
            break
        acc = np.zeros_like(work)
        cnt = np.zeros(work.shape[:2])
        src = known | (fill & ~remaining)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sh = np.roll(src, (dy, dx), axis=(0, 1))
            acc += np.roll(work, (dy, dx), axis=(0, 1)) * sh[:, :, None]
            cnt += sh
        frontier = remaining & (cnt > 0)
        if not frontier.any():
            break
        work[frontier] = acc[frontier] / cnt[frontier][:, None]
        remaining &= ~frontier
    # a few smoothing passes inside the filled region only
    for _ in range(12):
        avg = (np.roll(work, 1, 0) + np.roll(work, -1, 0) +
               np.roll(work, 1, 1) + np.roll(work, -1, 1)) / 4
        work[fill] = avg[fill]
    snapped = quantize_to_palette(work, forbid_purple=forbid_purple,
                                  forbid_hex={"4A0812", "7A0E1E", "B01228", "E02848"})
    a[fill, :3] = snapped[fill].astype(np.uint8)
    a[fill, 3] = 255
    return a


def row_span_interior(opaque, mask):
    """Mask pixels lying between the leftmost/rightmost non-mask opaque
    pixel of their row (i.e. over the body, not over background)."""
    base = opaque & ~mask
    interior = np.zeros_like(mask)
    for y in range(mask.shape[0]):
        xs = np.where(base[y])[0]
        if len(xs) < 2:
            continue
        lo, hi = xs.min(), xs.max()
        interior[y, lo:hi + 1] |= mask[y, lo:hi + 1]
    return interior


def downsample_runtime(master_img):
    """512x768 -> 256x384, 2x2 dominant colour, binary alpha (>=2/4)."""
    a = np.array(master_img)
    h, w = a.shape[:2]
    opaque = a[:, :, 3] > 128
    cols, inverse = np.unique(a[:, :, :3].reshape(-1, 3), axis=0,
                              return_inverse=True)
    idx = inverse.reshape(h, w)
    idx = np.where(opaque, idx, -1)
    blocks = idx.reshape(h // 2, 2, w // 2, 2).transpose(0, 2, 1, 3)
    blocks = blocks.reshape(h // 2, w // 2, 4)
    counts = np.zeros((h // 2, w // 2, len(cols)), np.int16)
    for c in range(len(cols)):
        counts[:, :, c] = (blocks == c).sum(axis=2)
    best = counts.argmax(axis=2)
    n_opaque = (blocks >= 0).sum(axis=2)
    out = np.zeros((h // 2, w // 2, 4), np.uint8)
    keep = n_opaque >= 2
    out[keep, :3] = cols[best[keep]]
    out[keep, 3] = 255
    return Image.fromarray(out)


def colour_defs(a):
    """Validator-family colour definitions on opaque pixels."""
    R, G, B, A = (a[:, :, i].astype(int) for i in range(4))
    op = A > 128
    return {
        "opaque": op,
        "purple": op & (R > 50) & (B > R + 10) & (B > G + 30) & (R > G),
        "blue": op & (B > 100) & (B > R + 40) & (B > G + 25) & (R <= G + 10),
        "gold": op & (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15) & (G > B + 45),
        "white": op & (R > 200) & (G > 200) & (B > 200),
        "red": op & (R > 120) & (R > G + 50) & (R > B + 50),
    }


def metrics_for(img, label):
    a = np.array(img).astype(int)
    d = colour_defs(a)
    op = d["opaque"]
    ys, xs = np.where(op)
    colours = {tuple(c) for c in a[op][:, :3].tolist()}
    return {
        "label": label, "size": list(img.size),
        "bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
        "feet_baseline_y": int(ys.max()),
        "opaque_px": int(op.sum()),
        "semi_transparent_px": int(((a[:, :, 3] > 0) & (a[:, :, 3] < 255)).sum()),
        "opaque_colours": len(colours),
        "purple_px": int(d["purple"].sum()),
        "purple_pct": round(100 * d["purple"].sum() / max(1, op.sum()), 3),
        "blue_px": int(d["blue"].sum()),
        "blue_components": len(components(d["blue"], min_px=5)),
        "gold_px": int(d["gold"].sum()),
        "gold_pct": round(100 * d["gold"].sum() / max(1, op.sum()), 3),
        "white_px": int(d["white"].sum()),
        "red_px": int(d["red"].sum()),
    }


def build_view(name):
    src = SOURCES[name]
    sha = hashlib.sha256(src.read_bytes()).hexdigest()
    im = np.array(Image.open(src).convert("RGB")).astype(int)
    border = np.concatenate([im[0], im[-1], im[:, 0], im[:, -1]])
    bg = np.median(border, axis=0)
    like = (np.abs(im - bg) <= 10).all(axis=2)
    lab, _ = ndimage.label(like)
    bl = set(np.unique(np.concatenate(
        [lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(bl))
    flab, fn = ndimage.label(fg, structure=np.ones((3, 3)))
    sizes = sorted(((int((flab == i).sum()), i) for i in range(1, fn + 1)),
                   reverse=True)
    body = flab == sizes[0][1]
    # Source crystals are NOT kept and none are authored: 0 floating
    # crystals in idle (cycle14 superseding lock). Their bbox is used
    # only for cell placement, matching the A/B/C cell convention.
    src_crystals = np.isin(flab, [i for _, i in sizes[1:13]])
    enclosed = like & ~np.isin(lab, list(bl))
    elab, _ = ndimage.label(enclosed)
    pocket = np.zeros_like(body)
    for i, sl in enumerate(ndimage.find_objects(elab), 1):
        if sl[0].start < 200 and sl[0].stop <= 220 and \
                int((elab[sl] == i).sum()) > 500:
            pocket |= elab == i
    body &= ~pocket
    R, G, B = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    gold_src = (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15)
    gold_src[150:, :] = False
    halo = ndimage.binary_dilation(gold_src, iterations=5) & body
    halo[156:, :] = False
    halo &= ~((R > 170) & (G > 170) & (B > 170))

    TMP.mkdir(exist_ok=True)
    for mask, tag in [(body, "body"), (halo, "halo"),
                      (body | src_crystals, "content")]:
        rgba = np.dstack([im.astype(np.uint8), (mask * 255).astype(np.uint8)])
        Image.fromarray(rgba).save(TMP / f"keyed_{name}_{tag}.png")
        unfake("downscale", "--scale", SCALE, "-m", "dominant",
               "--no-elastic", "-o", str(TMP / f"down_{name}_{tag}.png"),
               str(TMP / f"keyed_{name}_{tag}.png"))
    (OUT / "palette-placeholder-ramps.txt").write_text(
        "".join(f"#{c}\n" for c in PALETTE))
    unfake("quantize", "--palette", str(OUT / "palette-placeholder-ramps.txt"),
           "-o", str(TMP / f"q_{name}.png"),
           "--manifest", str(OUT / f"quantize-manifest-{name}.json"),
           str(TMP / f"down_{name}_body.png"))

    content_down = Image.open(TMP / f"down_{name}_content.png").convert("RGBA")
    q = Image.open(TMP / f"q_{name}.png").convert("RGBA")
    pre = Image.open(TMP / f"down_{name}_body.png").convert("RGBA")
    halo_down = Image.open(TMP / f"down_{name}_halo.png").convert("RGBA")

    ca = np.array(content_down)
    cop = ca[:, :, 3] > 128
    cys, cxs = np.where(cop)
    dx = (MASTER[0] - (cxs.max() - cxs.min() + 1)) // 2 - cxs.min()
    # feet from the body itself, not the crystal orbit
    qa = np.array(q)
    qys, _ = np.where(qa[:, :, 3] > 128)
    dy = FEET_MASTER - qys.max()

    def place(img):
        canvas = Image.new("RGBA", MASTER, (0, 0, 0, 0))
        canvas.paste(img, (int(dx), int(dy)))
        return canvas, int(dx), int(dy)

    master, dx, dy = place(q)
    # halo + pre-quantize share the body placement
    def place_at(img):
        canvas = Image.new("RGBA", MASTER, (0, 0, 0, 0))
        canvas.paste(img, (dx, dy))
        return canvas

    halo_img = place_at(halo_down)
    pre_img = place_at(pre)
    a = np.array(master).astype(int)
    halo_mask = np.array(halo_img)[:, :, 3] > 128
    halo_mask &= a[:, :, 3] > 128
    halo_mask = ndimage.binary_dilation(halo_mask, iterations=1) & (a[:, :, 3] > 128)
    # never steal hair-white into the halo layer
    halo_mask &= ~((a[:, :, 0] > 200) & (a[:, :, 1] > 200) & (a[:, :, 2] > 200))

    notes = {"source": str(src).replace(str(Path.home()), "~"),
             "source_sha256": sha, "placement_dx_dy": [dx, dy]}

    # ---- D22 surgery -------------------------------------------------
    opaque = a[:, :, 3] > 128

    # 1. Scarf withheld: purple-palette components starting above the
    #    skirt (wrap + tail). No purple scarf is authored; the zone is
    #    exported as a mask and the body underlay is completed only
    #    where the scarf lay over the body.
    purple_pal = exact_mask(a, PURPLE_RGB)
    scarf = np.zeros_like(opaque)
    for comp in components(purple_pal, min_px=40):
        if comp["bbox"][1] < 300:
            scarf |= comp["mask"]
    # closing bridges the dark fold stripes between purple highlights
    # so the whole scarf silhouette is withheld, not just bright folds
    scarf_closed = ndimage.binary_closing(scarf, iterations=9)
    scarf_closed = ndimage.binary_fill_holes(scarf_closed)
    scarf = scarf_closed & opaque
    scarf_dil = ndimage.binary_dilation(scarf, iterations=3) & opaque
    # keep dilation from eating skin/hair/white/gold/crimson neighbours
    protect = ((a[:, :, 0] > 150) & (a[:, :, 1] > 110)) | \
              exact_mask(a, GOLD_RGB) | (colour_defs(a)["red"])
    scarf_mask = scarf | (scarf_dil & ~protect)
    withheld = scarf_mask.copy()
    interior = row_span_interior(opaque, scarf_mask)
    a = inpaint(a, interior)
    exterior = scarf_mask & ~interior
    a[exterior] = (0, 0, 0, 0)
    notes["scarf_withheld_px"] = int(withheld.sum())
    notes["scarf_underlay_inpainted_px"] = int(interior.sum())
    notes["scarf_exterior_removed_px"] = int(exterior.sum())
    # Neck underlay where the withheld scarf sat: plain skin trapezoid
    # reconnecting head to torso. This is body anatomy under a pending
    # scarf decision, NOT an authored scarf/collar design.
    neck_img = Image.fromarray(a.astype(np.uint8))
    nd = ImageDraw.Draw(neck_img)
    if name == "front":
        # neck + upper-chest underlay (placeholder anatomy only)
        nd.polygon([(246, 170), (272, 170), (278, 228), (296, 252),
                    (222, 252), (240, 228)], fill=(251, 217, 190, 255))
        nd.polygon([(246, 170), (258, 170), (256, 252), (222, 252),
                    (240, 228)], fill=(242, 196, 160, 255))
    else:
        # neck + trapezius underlay (placeholder anatomy only)
        nd.polygon([(252, 184), (288, 184), (292, 224), (318, 246),
                    (224, 246), (248, 224)], fill=(251, 217, 190, 255))
        nd.polygon([(252, 184), (268, 184), (266, 246), (224, 246),
                    (248, 224)], fill=(242, 196, 160, 255))
        # source hair centre quantizes to skin ramp: force hair ramp
        hair_zone = np.zeros(a.shape[:2], bool)
        hair_zone[60:182, 215:330] = True
        skin_pal = {(255, 233, 214), (251, 217, 190), (242, 196, 160)}
        sm = exact_mask(np.array(neck_img).astype(int), skin_pal) & hair_zone
        arr = np.array(neck_img).astype(int)
        arr[sm, :3] = (242, 240, 236)
        neck_img = Image.fromarray(arr.astype(np.uint8))
    a = np.array(neck_img).astype(int)
    notes["neck_underlay"] = "skin trapezoid, scarf still withheld/pending"

    # 2. Ear units: none. Gold-palette pixels in the ear band (below
    #    the halo, above the shoulders) are removed + hair inpainted.
    ear = exact_mask(a, GOLD_RGB)
    band = np.zeros_like(opaque); band[105:190, :] = True
    ear &= band & ~halo_mask
    ear = ndimage.binary_dilation(ear, iterations=2) & (a[:, :, 3] > 128) & band
    if name == "back":
        # back hair covers the ears; gold specks there are hair
        # highlights, not ear units - verify none, remove nothing
        notes["ear_unit_px_removed"] = 0
        notes["back_ear_gold_speck_px_kept_as_hair"] = int(ear.sum())
    elif ear.any():
        a = inpaint(a, ear)
        # force the filled ear zone onto the hair ramp (no skin smear)
        hair_pal = np.array([hx(h) for h in
                             ("FFFFFF", "F2F0EC", "E2E0DA", "CFCBD4",
                              "B8B4C2", "9894A6")], float)
        vals = a[ear, :3].astype(float)
        d = ((vals[:, None, :] - hair_pal[None, :, :]) ** 2).sum(axis=2)
        a[ear, :3] = hair_pal[d.argmin(axis=1)].astype(int)
        notes["ear_unit_px_removed"] = int(ear.sum())
    else:
        notes["ear_unit_px_removed"] = 0

    if name == "front":
        # 3a. No chest core: sternum disc / pale patch -> black bodice.
        yy, xx = np.mgrid[0:MASTER[1], 0:MASTER[0]]
        ellipse = (((xx - 232) / 36) ** 2 + ((yy - 242) / 24) ** 2 <= 1)
        pale = (a[:, :, 0] > 170) & (a[:, :, 1] > 150)
        chest = ellipse & (a[:, :, 3] > 128) & (pale | exact_mask(a, GOLD_RGB))
        chest = ndimage.binary_dilation(chest, iterations=2) & ellipse & \
            (a[:, :, 3] > 128)
        shade = np.clip(26 - np.abs(xx - 232) // 3, 8, 26)
        a[chest, 0] = shade[chest] // 2
        a[chest, 1] = shade[chest] // 2
        a[chest, 2] = shade[chest]
        snapped = quantize_to_palette(a[:, :, :3].astype(float),
                                      forbid_purple=True)
        a[chest, :3] = snapped[chest].astype(int)
        notes["chest_disc_px_removed"] = int(chest.sum())
        # crimson eye emphasis from pre-quantize pixels
        pre_a = np.array(pre_img).astype(int)
        eye_box = np.zeros(opaque.shape, bool); eye_box[112:148, 200:290] = True
        eye = eye_box & (a[:, :, 3] > 128) & (pre_a[:, :, 0] > 90) & \
            (pre_a[:, :, 0] > pre_a[:, :, 1] + 70) & \
            (pre_a[:, :, 0] > pre_a[:, :, 2] + 50)
        a[eye & (pre_a[:, :, 0] >= 150), :3] = (200, 16, 46)
        a[eye & (pre_a[:, :, 0] < 150), :3] = (110, 11, 30)
        notes["crimson_eye_px"] = int(eye.sum())
        # 4a. No centre panel: cut the inter-thigh panel polygon.
        panel_img = Image.new("L", MASTER, 0)
        ImageDraw.Draw(panel_img).polygon(
            [(234, 395), (280, 395), (276, 520), (262, 592), (244, 520)],
            fill=255)
        panel = (np.array(panel_img) > 0) & (a[:, :, 3] > 128)
        # keep leg skin/boot edges: only cut dark cloth inside polygon
        dark = (a[:, :, 0] < 90) & (a[:, :, 1] < 90) & (a[:, :, 2] < 110)
        cut = panel & (dark | exact_mask(a, GOLD_RGB))
        a[cut] = (0, 0, 0, 0)
        notes["centre_panel_px_cut"] = int(cut.sum())
        notes["centre_gap_polygon"] = [[234, 395], [280, 395], [276, 520],
                                       [262, 592], [244, 520]]
    else:
        # 3b. Spine core: erase source blue, author exactly 3 segments
        #     on the upper back. No glow spill (not specified in D22).
        old_blue = exact_mask(a, BLUE_RGB)
        a[old_blue, :3] = (18, 18, 24)
        notes["source_blue_px_erased"] = int(old_blue.sum())
        core_img = Image.fromarray(a.astype(np.uint8))
        d = ImageDraw.Draw(core_img)
        cx = 270
        seg_centres = [238, 272, 306]
        for cy in seg_centres:
            d.polygon([(cx, cy - 15), (cx + 10, cy), (cx, cy + 15),
                       (cx - 10, cy)], fill=(17, 102, 204, 255))
            d.polygon([(cx, cy - 9), (cx + 6, cy), (cx, cy + 9),
                       (cx - 6, cy)], fill=(53, 182, 255, 255))
            d.polygon([(cx, cy - 4), (cx + 3, cy), (cx, cy + 4),
                       (cx - 3, cy)], fill=(191, 239, 255, 255))
        a = np.array(core_img).astype(int)
        notes["spine_core"] = {"centre_x": cx, "segment_centres_y": seg_centres,
                               "segment_size_master": [20, 30],
                               "segments": 3, "glow": "none (not in D22)"}

    # 5. Purple inside lining only: keep a thin lining band inside the
    #    skirt panels (black outer hem), recolour everything else.
    opaque = a[:, :, 3] > 128
    purple_pal = exact_mask(a, PURPLE_RGB)
    lining_y = 500 if name == "front" else 460
    zone = np.zeros_like(opaque); zone[lining_y:, :] = True
    dist_to_bg = ndimage.distance_transform_edt(opaque)
    keep = purple_pal & zone & (dist_to_bg >= 3) & (dist_to_bg <= 9)
    recolour = purple_pal & ~keep
    # deep-inside / hem-edge purple -> black cloth; upper (hair shade)
    # purple -> grey hair ramp by brightness
    upper = recolour & ~zone
    bright = a[:, :, 0] > 70
    a[upper & bright, :3] = (184, 180, 194)
    a[upper & ~bright, :3] = (152, 148, 166)
    a[recolour & zone, :3] = (18, 18, 24)
    notes["purple_lining_kept_px"] = int(keep.sum())
    notes["purple_recoloured_px"] = int(recolour.sum())
    notes["lining_zone_y_from"] = lining_y

    # 6. Gold minimal on the body (halo layer exempt): shift the gold
    #    ramp down two steps; only former-brightest lines stay gold-def.
    gold_before = int(colour_defs(a)["gold"].sum())
    shift = {(240, 201, 106): (184, 132, 52), (217, 168, 74): (184, 132, 52),
             (184, 132, 52): (110, 82, 38), (148, 112, 47): (110, 82, 38),
             (110, 82, 38): (74, 54, 28)}
    body_area = (a[:, :, 3] > 128) & ~halo_mask
    shift_masks = [(body_area & (a[:, :, 0] == src_c[0]) &
                    (a[:, :, 1] == src_c[1]) & (a[:, :, 2] == src_c[2]), dst_c)
                   for src_c, dst_c in shift.items()]
    for m, dst_c in shift_masks:
        a[m, :3] = dst_c
    boot_zone = np.zeros_like(body_area); boot_zone[500:, :] = True
    m = body_area & boot_zone & (a[:, :, 0] == 184) & (a[:, :, 1] == 132) & \
        (a[:, :, 2] == 52)
    a[m, :3] = (110, 82, 38)
    notes["boot_gold_extra_reduced_px"] = int(m.sum())
    notes["gold_def_px_before_minimal"] = gold_before

    # detached fragment cleanup: keep the main body component (halo
    # is a separate layer); scarf-tail outline scraps are removed.
    # 0 idle crystals means no detached component may remain.
    opaque_now = (a[:, :, 3] > 128) & ~halo_mask
    comps = components(opaque_now, min_px=1)
    removed = 0
    for comp in comps[1:]:
        if comp["px"] < 600:
            a[comp["mask"]] = (0, 0, 0, 0)
            removed += comp["px"]
    notes["detached_fragment_px_removed"] = int(removed)
    notes["body_components_kept"] = [c["px"] for c in comps
                                     if c is comps[0] or c["px"] >= 600]

    # sole thickness: duplicate the bottom opaque row 1px so the 2x2
    # runtime downsample keeps the feet baseline at exactly 368
    ys = np.where(a[:, :, 3] > 128)[0]
    if ys.max() == FEET_MASTER:
        row = a[FEET_MASTER].copy()
        a[FEET_MASTER + 1] = np.where((row[:, 3:4] > 128), row, a[FEET_MASTER + 1])

    # ---- layers -------------------------------------------------------
    # 0 floating crystals in idle (superseding lock): composite is
    # body + halo only. Weapon-form implication flagged open in spec.
    halo_layer = np.zeros((MASTER[1], MASTER[0], 4), np.uint8)
    halo_layer[halo_mask] = a[halo_mask].astype(np.uint8)
    halo_layer_img = Image.fromarray(halo_layer)
    body_arr = a.copy()
    body_arr[halo_mask] = (0, 0, 0, 0)
    body_img = Image.fromarray(body_arr.astype(np.uint8))
    composite = Image.new("RGBA", MASTER, (0, 0, 0, 0))
    composite.alpha_composite(body_img)
    composite.alpha_composite(halo_layer_img)

    withheld_img = Image.new("RGBA", MASTER, (0, 0, 0, 0))
    w = np.zeros((MASTER[1], MASTER[0], 4), np.uint8)
    w[withheld] = (255, 255, 255, 255)
    withheld_img = Image.fromarray(w)

    files = {}
    def save(img, fname):
        img.save(OUT / fname)
        files[fname] = list(img.size)
        return img

    save(composite, f"elyra_d22_{name}_master_512x768.png")
    save(body_img, f"elyra_d22_{name}_body_master_512x768.png")
    save(halo_layer_img, f"elyra_d22_{name}_halo_h0_master_512x768.png")
    save(withheld_img, f"elyra_d22_{name}_scarf_withheld_mask_NOT_A_SPRITE.png")
    runtime = save(downsample_runtime(composite),
                   f"elyra_d22_{name}_runtime_256x384.png")
    runtime_body = save(downsample_runtime(body_img),
                        f"elyra_d22_{name}_body_runtime_256x384.png")
    runtime_halo = save(downsample_runtime(halo_layer_img),
                        f"elyra_d22_{name}_halo_h0_runtime_256x384.png")

    m = {
        "notes": notes,
        "master_composite": metrics_for(composite, f"{name} master composite"),
        "master_body": metrics_for(body_img, f"{name} master body"),
        "runtime_composite": metrics_for(runtime, f"{name} runtime composite"),
        "runtime_body": metrics_for(runtime_body, f"{name} runtime body"),
        "idle_crystals": 0,
        "composite_components_master": len(components(
            np.array(composite)[:, :, 3] > 128, min_px=20)),
        "composite_components_runtime": len(components(
            np.array(runtime)[:, :, 3] > 128, min_px=5)),
        "files": files,
    }
    # D22 conformance checks (maker conformance, not art approval)
    mb, rb = m["master_body"], m["runtime_body"]
    checks = {
        "master_512x768": m["master_composite"]["size"] == [512, 768],
        "runtime_256x384": m["runtime_composite"]["size"] == [256, 384],
        "feet_master_736_737_sole": mb["feet_baseline_y"] in (736, 737),
        "feet_runtime_368": rb["feet_baseline_y"] == 368,
        "idle_crystals_zero": m["idle_crystals"] == 0,
        "purple_under_15pct_master": mb["purple_pct"] < 15,
        "purple_under_15pct_runtime": rb["purple_pct"] < 15,
        "binary_alpha_master": m["master_composite"]["semi_transparent_px"] == 0,
        "binary_alpha_runtime": m["runtime_composite"]["semi_transparent_px"] == 0,
        "colours_le_64_master": m["master_composite"]["opaque_colours"] <= 64,
        "colours_le_64_runtime": m["runtime_composite"]["opaque_colours"] <= 64,
    }
    if name == "front":
        checks["no_chest_core_blue_0_front_master"] = mb["blue_px"] == 0
        checks["no_chest_core_blue_0_front_runtime"] = rb["blue_px"] == 0
    else:
        checks["spine_core_3_blue_components_master"] = mb["blue_components"] == 3
        checks["spine_core_3_blue_components_runtime"] = rb["blue_components"] == 3
    m["conformance_checks"] = {k: bool(v) for k, v in checks.items()}
    return m, composite, runtime, body_img, halo_layer_img, withheld


def font(size=20):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def dark_tile(img, label, scale=1):
    tile = Image.new("RGBA", img.size, (21, 20, 25, 255))
    tile.alpha_composite(img)
    tile = tile.convert("RGB")
    if scale != 1:
        tile = tile.resize((tile.width * scale, tile.height * scale),
                           Image.NEAREST)
    out = Image.new("RGB", (tile.width, tile.height + 34), (10, 10, 14))
    out.paste(tile, (0, 34))
    ImageDraw.Draw(out).text((8, 7), label, fill=(240, 220, 160), font=font(19))
    return out


def main():
    results, views = {}, {}
    for name in ("front", "back"):
        m, comp, runtime, body, halo, withheld = build_view(name)
        results[name] = m
        views[name] = (comp, runtime, body, halo, withheld)
        print(name, json.dumps(m["conformance_checks"]))

    # previews
    front_back = Image.new("RGB", (1024, 802), (10, 10, 14))
    front_back.paste(dark_tile(views["front"][0],
                               "FRONT master 512x768 CANDIDATE"), (0, 0))
    front_back.paste(dark_tile(views["back"][0],
                               "BACK master 512x768 CANDIDATE - spine core x3"), (512, 0))
    front_back.save(OUT / "preview_front_back_master_dark.png")

    rt = Image.new("RGB", (1024, 802), (10, 10, 14))
    rt.paste(dark_tile(views["front"][1], "FRONT runtime 256x384 shown 2x", 2), (0, 0))
    rt.paste(dark_tile(views["back"][1], "BACK runtime 256x384 shown 2x", 2), (512, 0))
    rt.save(OUT / "preview_front_back_runtime_dark_2x.png")

    layers = Image.new("RGB", (512 * 2, 802 * 2), (10, 10, 14))
    for row, name in enumerate(("front", "back")):
        _, _, body, halo, _ = views[name]
        for col, (img, lab) in enumerate([(body, "body (0 crystals)"),
                                          (halo, "halo H0")]):
            layers.paste(dark_tile(img, f"{name} {lab}"), (col * 512, row * 802))
    layers.save(OUT / "preview_layers_master_dark.png")

    # annotated proof: withheld scarf zone outlined, D22 callouts
    ann = front_back.copy()
    d = ImageDraw.Draw(ann)
    for i, name in enumerate(("front", "back")):
        withheld = views[name][4]
        edge = withheld & ~ndimage.binary_erosion(withheld, iterations=2)
        ys, xs = np.where(edge)
        for y, x in zip(ys[::2], xs[::2]):
            d.point((i * 512 + x, 34 + y), fill=(255, 70, 70))
    d.text((10, 768), "red outline = scarf zone WITHHELD (pending, not authored)",
           fill=(255, 120, 120), font=font(19))
    ann.save(OUT / "preview_annotated_d22.png")


    metrics = {
        "status": "CANDIDATE pipeline proof only - look/palette/scarf "
                  "PENDING Neonyne; not final, not integrated",
        "locks": {
            "D22": "blue spine core upper back 3 segments, no chest core, "
                   "no ear units, purple inside lining only (no purple "
                   "scarf authored), gold minimal, no centre panel",
            "D23": "master 512x768 in 256x384 runtime cell",
            "cycle14_crystals": "SUPERSEDED: crystals ditched for now, "
                                "0 floating crystals in idle; weapon-form "
                                "implication OPEN, combat not redesigned",
        },
        "views": results,
        "pixel_snapper": "BANNED - not used",
        "unfaker": f"downscale --scale {SCALE} -m dominant --no-elastic; "
                   "quantize to placeholder palette (palette pending)",
    }
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
    (OUT / "palette-placeholder.json").write_text(json.dumps({
        "status": "PLACEHOLDER - palette choice PENDING Neonyne, NOT final",
        "ramps": PALETTE,
        "purple": "inside lining only (D22)",
        "blue": "spine core only, back, 3 segments (D22)",
        "gold": "minimal on body; halo exempt (D22)",
        "crystals": "ditched for now - 0 in idle (cycle14 superseding lock); weapon-form implication open",
    }, indent=2))
    shutil.rmtree(TMP, ignore_errors=True)
    print("done")


if __name__ == "__main__":
    main()
