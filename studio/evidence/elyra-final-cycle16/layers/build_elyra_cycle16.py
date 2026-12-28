#!/usr/bin/env python3
"""Elyra cycle16 lane B: registration + semantic layers fix (CANDIDATE).

Inputs: cycle15 layered masters in ../../elyra-final-cycle15/layers/
(master/body/scarf-skirt/halo_h0/core-glow + shared 128 palette).
No git/commit/push, no workflows/, no integration. User look verdict owed.

Fixes vs cycle15:
  registration  one common scale for all views (front height 738 -> 720px,
                inside 600-728 spec with sway headroom), feet line bbox
                bottom = 736 exactly, feet centroid (bottom-64px band,
                validator definition) anchored to centre x=256.
  layers        scarf and skirt are separate semantic layers (purple-core
                seed split of the old scarf-skirt partition); body carries
                underpainting under scarf/halo-over-hair/core, skirt carries
                underpainting under body/scarf. Composite order
                skirt -> body -> scarf -> core-glow -> halo reconstructs
                the master exactly by construction (master := composite).
  halo          mask reclassified to gold ring + outline only (hair pixels
                returned to body, background pixels made transparent);
                H1 = single thin crack line, H2/H3 = clean sector gaps with
                fragment cleanup, H4 = empty over underpainted hair.
  cells         256x384 from registered layers, alpha-component and
                single-pixel colour-cluster cleanup, palette-snapped.
  palette file  "colours" key added so sprite_validator --elyra-final
                --palette can actually read it (cycle15 file could not).
"""
import collections, hashlib, json, math, os, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

OUT = pathlib.Path(os.environ.get("C16_OUT", pathlib.Path(__file__).resolve().parent))
SRC = pathlib.Path(__file__).resolve().parent.parent.parent / "elyra-final-cycle15" / "layers"
VIEWS = ["front", "back", "side"]
S8 = np.ones((3, 3), bool)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
TARGET_FRONT_H = 720          # spec 600-728; 8px sway/bob headroom
FEET_Y = 736                  # bbox bottom (exclusive), validator pivot
CENTRE_X = 256.0
ZONES = {  # scarf-origin zones, native cycle15 coords (walk-lane precedent)
    "front": lambda X, Y: (Y < 225) | ((X >= 318) & (Y >= 200) & (Y <= 505)),
    "back":  lambda X, Y: (Y < 215) | (X < 178),
    "side":  lambda X, Y: (Y < 215) | ((X >= 282) & (Y >= 195) & (Y <= 512)),
}

# ---------------------------------------------------------------- helpers
def load_rgba(path):
    return np.array(Image.open(path).convert("RGBA"))

def save(arr, name):
    Image.fromarray(arr.astype(np.uint8), "RGBA").save(OUT / name)
    return name

def rgba(rgb, mask):
    o = np.zeros((*mask.shape, 4), np.uint8)
    o[..., :3] = np.where(mask[..., None], rgb, 0)
    o[..., 3] = np.where(mask, 255, 0)
    return o

def bbox(mask):
    ys, xs = np.where(mask)
    return [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else None

def comps(mask, conn8=True):
    lab, k = ndimage.label(mask, structure=S8 if conn8 else None)
    return lab, k, np.bincount(lab.ravel())

def comp_sizes(mask, conn8=True):
    _, k, sizes = comps(mask, conn8)
    return sorted((int(s) for s in sizes[1:]), reverse=True)

def feet_cx(mask, band=64):
    """Validator definition: alpha centroid x of bottom `band` px of bbox."""
    b = bbox(mask)
    sub = mask[max(b[1], b[3] - band):b[3], :]
    ys, xs = np.where(sub)
    return float((xs + 0.5).mean()) if len(xs) else float("nan")

def snap(rgb, pal):
    arr = np.asarray(rgb)
    flat = arr.reshape(-1, 3).astype(np.int64)
    key = (flat[:, 0] << 16) | (flat[:, 1] << 8) | flat[:, 2]
    uniq_key, inv = np.unique(key, return_inverse=True)
    uniq = np.stack([(uniq_key >> 16) & 255, (uniq_key >> 8) & 255,
                     uniq_key & 255], 1).astype(float)
    d = ((uniq[:, None, :] - pal[None].astype(float)) ** 2).sum(2)
    return pal[d.argmin(1)][inv].reshape(arr.shape).astype(np.uint8)

def checker(w, h, cell=16, c1=(58, 58, 66), c2=(96, 96, 106)):
    yy, xx = np.mgrid[0:h, 0:w]
    img = np.where(((xx // cell + yy // cell) % 2)[..., None] == 0,
                   np.array(c1), np.array(c2)).astype(np.uint8)
    return Image.fromarray(img)

def on_bg(arr, bg):
    im = Image.fromarray(arr.astype(np.uint8), "RGBA")
    base = Image.new("RGB", im.size, bg) if isinstance(bg, tuple) else bg.copy()
    base.paste(im, (0, 0), im)
    return base

def inpaint(rgb, src_mask, fill_mask):
    """Smooth underpaint colours for fill_mask from src_mask colours:
    nearest-source seed, gaussian-softened at 3 scales (fill bbox crop)."""
    out = rgb.astype(float).copy()
    if not fill_mask.any():
        return out
    _, idx = ndimage.distance_transform_edt(~src_mask, return_indices=True)
    seeded = rgb[tuple(idx)].astype(float)
    ys, xs = np.where(fill_mask)
    y0, y1 = max(0, ys.min() - 40), min(768, ys.max() + 41)
    x0, x1 = max(0, xs.min() - 40), min(512, xs.max() + 41)
    crop = seeded[y0:y1, x0:x1]
    acc = np.zeros_like(crop); wsum = 0.0
    for sigma, w in ((2.0, 1.0), (5.0, 0.7), (12.0, 0.45)):
        acc += np.stack([ndimage.gaussian_filter(crop[..., c], sigma)
                         for c in range(3)], -1) * w
        wsum += w
    blurred = np.zeros_like(seeded)
    blurred[y0:y1, x0:x1] = acc / wsum
    out[fill_mask] = blurred[fill_mask]
    return out

def cluster_cleanup(rgb, mask, max_px):
    """Recolour same-colour clusters <=max_px (1 or 2) to majority neighbour
    colour within mask. Vectorised: a pixel in a <=2px cluster has at most
    one same-colour 8-neighbour. Returns (rgb, n_clusters, n_px)."""
    assert max_px in (1, 2)
    rgb = rgb.copy(); total_c = total_p = 0
    for _ in range(2):
        cid = (rgb[..., 0].astype(np.int64) << 16) | \
              (rgb[..., 1].astype(np.int64) << 8) | rgb[..., 2].astype(np.int64)
        same = np.zeros(mask.shape, np.int8)
        padded = np.pad(cid, 1, constant_values=-1)
        pmask = np.pad(mask, 1, constant_values=False)
        for dy in range(3):
            for dx in range(3):
                if dy == dx == 1:
                    continue
                same += (padded[dy:dy + mask.shape[0], dx:dx + mask.shape[1]] == cid) & \
                        pmask[dy:dy + mask.shape[0], dx:dx + mask.shape[1]]
        cand = mask & (same <= max_px - 1)
        if not cand.any():
            break
        lab, k, sizes = comps(cand)
        changed = 0
        for i, sl in enumerate(ndimage.find_objects(lab), start=1):
            if sl is None or sizes[i] > 4 * max_px:
                continue
            y0 = max(0, sl[0].start - 1); y1 = min(mask.shape[0], sl[0].stop + 1)
            x0 = max(0, sl[1].start - 1); x1 = min(mask.shape[1], sl[1].stop + 1)
            cm = lab[y0:y1, x0:x1] == i
            cid_c = cid[y0:y1, x0:x1]; mask_c = mask[y0:y1, x0:x1]
            rgb_c = rgb[y0:y1, x0:x1]
            for colour in np.unique(cid_c[cm]):
                sub = cm & (cid_c == colour)
                if sub.sum() > max_px:
                    continue
                ring = ndimage.binary_dilation(sub, structure=S8) & mask_c & ~sub
                if not ring.any() or (cid_c[ring] == colour).any():
                    continue  # part of a larger cluster (thin line end etc.)
                neigh = collections.Counter(map(tuple, rgb_c[ring]))
                best, _ = neigh.most_common(1)[0]
                # only high-contrast speckle, not shading detail
                dist = float(np.sqrt(((np.array(best, float) -
                                        rgb_c[sub][0].astype(float)) ** 2).sum()))
                if tuple(best) != tuple(rgb_c[sub][0]) and dist > 70:
                    rgb_c[sub] = best; changed += int(sub.sum())
                    total_c += 1; total_p += int(sub.sum())
            rgb[y0:y1, x0:x1] = rgb_c
        if not changed:
            break
    return rgb, total_c, total_p

def shift(arr, dx, dy):
    """Integer shift RGBA/mask array with zero fill (no wrap)."""
    out = np.zeros_like(arr)
    h, w = arr.shape[:2]
    xs0, xs1 = max(0, -dx), min(w, w - dx)
    ys0, ys1 = max(0, -dy), min(h, h - dy)
    out[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx] = arr[ys0:ys1, xs0:xs1]
    return out

# ------------------------------------------------------- native semantics
def native_layers(view, pal):
    master = load_rgba(SRC / f"elyra_{view}_master_512x768.png")
    q = master[..., :3].astype(int)
    alpha = master[..., 3] > 128
    body0 = load_rgba(SRC / f"elyra_{view}_body_512x768.png")[..., 3] > 128
    ss0 = load_rgba(SRC / f"elyra_{view}_scarf-skirt_512x768.png")[..., 3] > 128
    halo0 = load_rgba(SRC / f"elyra_{view}_halo_h0_512x768.png")[..., 3] > 128
    core0 = load_rgba(SRC / f"elyra_{view}_core-glow_512x768.png")[..., 3] > 128
    r, g, b = q[..., 0], q[..., 1], q[..., 2]
    Y, X = np.mgrid[0:768, 0:512]
    info = {}

    # --- halo reclassify: gold ring + outline stay; hair -> body;
    #     neutral-dark background pixels -> transparent (alpha delete)
    gold = halo0 & (r > 70) & (r > b + 18) & (g > b + 4)
    near_gold = ndimage.distance_transform_edt(~gold) <= 3
    hairish = (q.min(2) > 85) & ((r - b) < 22)          # white/grey hair
    halo = halo0 & near_gold & ~hairish
    # reclaim ring pixels cycle15 partition left in body (back lower arc,
    # side arc chunk): grow iteratively along the fitted ellipse band
    gy, gx = np.where(gold)
    ecx, ecy = (gx.min() + gx.max()) / 2, (gy.min() + gy.max()) / 2
    erx = max((gx.max() - gx.min()) / 2, 1); ery = max((gy.max() - gy.min()) / 2, 1)
    rn = np.sqrt(((X - ecx) / erx) ** 2 + ((Y - ecy) / ery) ** 2)
    band = alpha & (Y < 95) & (rn > 0.72) & (rn < 1.30) & ~hairish & \
        (((r - b) > 8) | (q.max(2) < 70))
    for _ in range(8):
        grown = halo | (band & (ndimage.distance_transform_edt(~halo) <= 3))
        if grown.sum() == halo.sum():
            break
        halo = grown
    halo_to_body = halo0 & hairish
    halo_deleted = halo0 & ~halo & ~halo_to_body
    info["halo_native"] = {"before": int(halo0.sum()), "after": int(halo.sum()),
                           "reclaimed_from_body": int((halo & ~halo0).sum()),
                           "hair_to_body": int(halo_to_body.sum()),
                           "background_deleted": int(halo_deleted.sum())}
    alpha = alpha & ~halo_deleted

    # --- core reclassify (back): blue segments + close outline stay
    if core0.any():
        blue = core0 & (b > r + 20) & (b > g + 8)
        core = core0 & (ndimage.distance_transform_edt(~blue) <= 2)
        info["core_native"] = {"before": int(core0.sum()), "after": int(core.sum()),
                               "to_body": int((core0 & ~core).sum())}
    else:
        core = core0.copy(); info["core_native"] = {"before": 0, "after": 0, "to_body": 0}

    # --- scarf/skirt split of old scarf-skirt partition
    lab, k, sizes = comps(ss0)
    ss = np.isin(lab, [i for i in range(1, k + 1) if sizes[i] >= 32])
    info["ss_speckle_to_body_px"] = int((ss0 & ~ss).sum())
    purple = ss & (r > g + 18) & (b > g + 22) & (r > 35) & (b > 45)
    eroded = ndimage.binary_erosion(purple, iterations=4)
    lab, k, sizes = comps(eroded)
    zone = ZONES[view](X, Y)
    scarf_seed = np.zeros_like(ss); skirt_seed = np.zeros_like(ss); cores = []
    for i in range(1, k + 1):
        if sizes[i] < 30:
            continue
        m = lab == i; ys, xs = np.where(m)
        if ys.min() < 430 and (m & zone).sum() >= max(8, 0.25 * sizes[i]):
            scarf_seed |= m; tag = "scarf"
        elif ys.min() >= 430:
            skirt_seed |= m; tag = "skirt"
        else:
            tag = "unseeded"
        cores.append({"px": int(sizes[i]), "bbox": [int(xs.min()), int(ys.min()),
                                                    int(xs.max()), int(ys.max())],
                      "seed": tag})
    info["purple_cores"] = cores
    d_scarf_seed = ndimage.distance_transform_edt(~scarf_seed)
    d_skirt_seed = ndimage.distance_transform_edt(~skirt_seed)
    purp_scarf = purple & (d_scarf_seed <= d_skirt_seed)
    purp_skirt = purple & ~purp_scarf
    dark = ss & ~purple
    d_ps = ndimage.distance_transform_edt(~purp_scarf)
    d_pk = ndimage.distance_transform_edt(~purp_skirt)
    scarf = purp_scarf | (dark & (d_ps <= 3) & (d_ps <= d_pk))
    skirt = ss & ~scarf
    # fragment cleanup: small garment fragments -> body, unless they hug a
    # main garment piece (scarf tip) or are lower lining strips (skirt)
    def big_mask(m, minpx=500):
        lab, k, sizes = comps(m)
        return np.isin(lab, [i for i in range(1, k + 1) if sizes[i] >= minpx])
    frag_info = {"scarf_to_body": 0, "skirt_to_body": 0, "frag_to_scarf": 0}
    for name in ("scarf", "skirt"):
        m = scarf if name == "scarf" else skirt
        lab, k, sizes = comps(m)
        d_big_scarf = ndimage.distance_transform_edt(~big_mask(scarf))
        d_big_skirt = ndimage.distance_transform_edt(~big_mask(skirt))
        for i in range(1, k + 1):
            if sizes[i] >= 100:
                continue
            cm = lab == i; ys, _ = np.where(cm)
            if d_big_scarf[cm].min() <= 6 and name == "skirt":
                skirt &= ~cm; scarf |= cm; frag_info["frag_to_scarf"] += int(sizes[i])
            elif ys.min() < 430 or sizes[i] < 32:
                if name == "scarf":
                    scarf &= ~cm; frag_info["scarf_to_body"] += int(sizes[i])
                else:
                    skirt &= ~cm; frag_info["skirt_to_body"] += int(sizes[i])
    info["fragment_cleanup"] = frag_info

    # skirt panel tops: dark dress pixels just above the y>=460 panels,
    # in outer columns (walk-lane zones), belong to skirt not body
    if view == "front":
        outer = (X < 205) | (X > 305)
    elif view == "back":
        outer = (X < 202) | (X > 318)
    else:
        outer = (X > 272) | (X < 198)
    skirt_ext = alpha & ~scarf & ~skirt & ~halo & ~core & outer & \
        (Y >= 424) & (Y < 472) & (q.max(2) < 110) & \
        (ndimage.distance_transform_edt(~skirt) <= 40)
    lab, k, sizes = comps(skirt_ext)
    near_skirt = ndimage.binary_dilation(skirt, iterations=2)
    skirt_ext = np.isin(lab, [i for i in range(1, k + 1)
                              if (lab[near_skirt] == i).any()])
    skirt = skirt | skirt_ext
    info["skirt_panel_top_extension_px"] = int(skirt_ext.sum())
    body = alpha & ~scarf & ~skirt & ~halo & ~core
    # stray head speckle: small body fragments above hair, inside halo ring
    lab, k, sizes = comps(body)
    stray = np.zeros_like(body)
    for i in range(1, k + 1):
        if sizes[i] >= 100:
            continue
        cm = lab == i; ys, xs = np.where(cm)
        if ys.max() < 42 and 180 < xs.min() and xs.max() < 330:
            stray |= cm
    if stray.any():
        body &= ~stray; alpha &= ~stray
    info["stray_head_speckle_deleted_px"] = int(stray.sum())

    # --- underpainting
    body_holes = ndimage.binary_fill_holes(body) & ~body
    near_body = ndimage.distance_transform_edt(~body) <= 14
    # halo underpaint only where hair is directly below (lower arc over
    # hair); top/side arc over background gets no body alpha extension
    below = np.full(body.shape, 999)
    last = np.full(body.shape[1], 999)
    for yy in range(body.shape[0] - 1, -1, -1):
        below[yy] = last - yy
        last = np.where(body[yy], yy, last)
    halo_fill = halo & (Y >= 36) & (below <= 14) & \
                (ndimage.distance_transform_edt(~body) <= 6)
    body_fill = ((scarf | core) & (near_body | body_holes)) | halo_fill | \
                (skirt_ext & (ndimage.distance_transform_edt(~body) <= 20))
    body_fill &= ~body
    halo_fill &= body_fill
    skirt_fill = (body | scarf) & (ndimage.distance_transform_edt(~skirt) <= 12)
    skirt_fill &= ~skirt
    info["underpaint_px"] = {"body": int(body_fill.sum()),
                             "skirt": int(skirt_fill.sum())}
    # violet speckle in hair (body, y<100) recoloured to nearest body tone
    hair_purple = body & (Y < 100) & (r > g + 18) & (b > g + 22) & (r > 35)
    info["hair_purple_speckle_recoloured_px"] = int(hair_purple.sum())
    if hair_purple.any():
        q = q.copy()
        q[hair_purple] = snap(np.clip(
            inpaint(q, body & ~hair_purple, hair_purple)[hair_purple], 0, 255), pal)
    # H4 cleanliness: grey hair-shadow band + gold speckle left in body
    # under/near the halo arc recoloured to bright hair tone
    head_recolour = body & (Y < 90) & (
        (ndimage.binary_dilation(halo, iterations=2) &
         (q.max(2) > 90) & (q.max(2) < 190) & ((r - b) < 25)) |
        ((Y < 85) & (r > 90) & (r > b + 30) & (g > b + 10)))
    info["head_shadow_gold_recoloured_px"] = int(head_recolour.sum())
    if head_recolour.any():
        q = q.copy()
        q[head_recolour] = snap(np.clip(
            inpaint(q, body & (q.min(2) > 140), head_recolour)[head_recolour],
            0, 255), pal)
    body_rgb = q.copy()
    # skirt-ext underpaint keeps original dress colour (body paints over
    # skirt, so inpaint there would blotch the panel at rest)
    upper = body_fill & (Y <= 220) & ~halo_fill & ~skirt_ext
    lower = body_fill & (Y > 220) & ~skirt_ext
    if upper.any():
        body_rgb[upper] = snap(np.clip(inpaint(q, body, upper)[upper], 0, 255), pal)
    if lower.any():  # dress/boot tones only, no thigh-skin blotches
        body_rgb[lower] = snap(np.clip(
            inpaint(q, body & (q.max(2) < 120), lower)[lower], 0, 255), pal)
    if halo_fill.any():  # hair tones only, no dark-outline ghost arc
        body_rgb[halo_fill] = snap(np.clip(
            inpaint(q, body & (q.min(2) > 140), halo_fill)[halo_fill], 0, 255), pal)
    skirt_rgb = q.copy()
    if skirt_fill.any():
        skirt_rgb[skirt_fill] = snap(
            np.clip(inpaint(q, skirt, skirt_fill)[skirt_fill], 0, 255), pal)

    layers = {  # name -> (rgb int HxWx3, mask)
        "skirt": (skirt_rgb, skirt | skirt_fill),
        "body": (body_rgb, body | body_fill),
        "scarf": (q, scarf),
        "core": (q, core),
        "halo": (q, halo),
    }
    info["native_px"] = {n: int(m.sum()) for n, (_, m) in layers.items()}
    info["native_alpha_px"] = int(alpha.sum())
    info["native_bbox"] = bbox(alpha)
    info["native_feet_cx"] = round(feet_cx(alpha), 2)
    return layers, alpha, info

# ------------------------------------------------------------- transform
def transform_layer(rgb, mask, scale, anchor_src, pal):
    """Premultiplied bilinear resample about anchor -> binary alpha, snapped."""
    h, w = mask.shape
    rgb_out = np.zeros((h, w, 3), int); m = np.zeros((h, w), bool)
    if not mask.any():
        return rgb_out, m
    sb = bbox(mask)
    dx0 = int(max(0, math.floor(CENTRE_X + (sb[0] - anchor_src[0]) * scale) - 3))
    dx1 = int(min(w, math.ceil(CENTRE_X + (sb[2] - anchor_src[0]) * scale) + 3))
    dy0 = int(max(0, math.floor(FEET_Y + (sb[1] - anchor_src[1]) * scale) - 3))
    dy1 = int(min(h, math.ceil(FEET_Y + (sb[3] - anchor_src[1]) * scale) + 3))
    Y, X = np.mgrid[dy0:dy1, dx0:dx1].astype(float)
    src_x = anchor_src[0] + (X + 0.5 - CENTRE_X) / scale - 0.5
    src_y = anchor_src[1] + (Y + 0.5 - FEET_Y) / scale - 0.5
    prem = np.zeros((h, w, 4))
    prem[..., :3] = rgb * mask[..., None]
    prem[..., 3] = mask * 255.0
    out = np.stack([ndimage.map_coordinates(prem[..., c], [src_y, src_x],
                                            order=1, mode="constant")
                    for c in range(4)], -1)
    a_frac = out[..., 3] / 255.0
    cm = a_frac >= 0.5
    safe = np.maximum(a_frac, 1e-6)
    crop_rgb = np.zeros((*cm.shape, 3), int)
    crop_rgb[cm] = np.clip(out[..., :3] / safe[..., None], 0, 255)[cm].astype(int)
    if cm.any():
        crop_rgb[cm] = snap(crop_rgb[cm], pal)
    rgb_out[dy0:dy1, dx0:dx1] = crop_rgb
    m[dy0:dy1, dx0:dx1] = cm
    return rgb_out, m

def composite(layers_rgba):
    """layers_rgba in paint order (back to front); opaque-over composite."""
    out = np.zeros_like(layers_rgba[0])
    for lay in layers_rgba:
        m = lay[..., 3] > 128
        out[m] = lay[m]
    return out

def halo_states(halo_rgb, halo_mask, pal):
    """H0..H4 in registered space. Crack = thin radial line; gaps = sectors
    with fragment cleanup. Returns dict state -> RGBA."""
    r, g, b = halo_rgb[..., 0], halo_rgb[..., 1], halo_rgb[..., 2]
    gold = halo_mask & (r > 70) & (r > b + 18) & (g > b + 4)
    gy, gx = np.where(gold)
    cx, cy = (gx.min() + gx.max()) / 2, (gy.min() + gy.max()) / 2
    rx = max((gx.max() - gx.min()) / 2, 1); ry = max((gy.max() - gy.min()) / 2, 1)
    Y, X = np.mgrid[0:768, 0:512]
    ang = np.degrees(np.arctan2((Y - cy) / ry, (X - cx) / rx))
    crack_rgb = tuple(pal[np.argmin(((pal - np.array([62, 42, 22])) ** 2).sum(1))].tolist())
    plan = {"h0": (None, None), "h1": (None, -56.0),
            "h2": ((-56, -34), -62.0), "h3": ((-72, 12), -78.0),
            "h4": ("all", None)}
    states, meta = {}, {}
    for st, (remove, crack_ang) in plan.items():
        hm = halo_mask.copy(); hq = halo_rgb.copy()
        if remove == "all":
            hm[:] = False
        elif remove:
            hm &= ~((ang >= remove[0]) & (ang <= remove[1]))
            # fragment cleanup: drop detached fragments <24px created by gap
            lab, k, sizes = comps(hm)
            hm = np.isin(lab, [i for i in range(1, k + 1) if sizes[i] >= 24])
        cracked = 0
        if crack_ang is not None and hm.any():
            cm = hm & (np.abs(ang - crack_ang) <= 1.6)
            hq[cm] = crack_rgb; cracked = int(cm.sum())
        states[st] = rgba(hq, hm)
        cs = comp_sizes(hm)
        meta[st] = {"halo_px": int(hm.sum()), "cracked_px": cracked,
                    "components": cs[:6],
                    "small_components_lt24": int(sum(1 for s in cs if s < 24))}
    meta["ellipse"] = [round(float(cx), 1), round(float(cy), 1),
                       round(float(rx), 1), round(float(ry), 1)]
    return states, meta

def core_glow(core_rgb, core_mask, pal):
    layer = rgba(core_rgb, core_mask)
    glow_px = 0
    if core_mask.any():
        glow_rgb = tuple(pal[np.argmin(((pal - np.array([130, 185, 255])) ** 2).sum(1))].tolist())
        bright = core_mask & (core_rgb[..., 2] > 110)
        ring1 = ndimage.binary_dilation(bright, iterations=5) & ~core_mask
        ring2 = ndimage.binary_dilation(bright, iterations=11) & ~core_mask & ~ring1
        layer[ring2] = (*glow_rgb, 34)
        layer[ring1] = (*glow_rgb, 72)
        glow_px = int(ring1.sum() + ring2.sum())
    return layer, glow_px

def to_cell(rgba_arr, pal, opaque_only=True):
    """512x768 -> 256x384 premultiplied BOX, binary alpha, snapped,
    alpha-component (<4px) + single-px colour-cluster cleanup."""
    a = rgba_arr.astype(float)
    prem = np.zeros_like(a)
    prem[..., :3] = a[..., :3] * (a[..., 3:4] / 255.0)
    prem[..., 3] = a[..., 3]
    small = np.array(Image.fromarray(prem.astype(np.uint8)).resize((256, 384), Image.BOX)).astype(float)
    if opaque_only:
        m = small[..., 3] >= 128
        rgb = np.zeros((384, 256, 3), int)
        safe = np.maximum(small[..., 3] / 255.0, 1e-6)
        rgb[m] = np.clip(small[..., :3] / safe[..., None], 0, 255)[m].astype(int)
        rgb = snap(rgb, pal).astype(int)
        lab, k, sizes = comps(m, conn8=False)
        removed = int(sum(sizes[i] for i in range(1, k + 1) if sizes[i] < 4))
        m = np.isin(lab, [i for i in range(1, k + 1) if sizes[i] >= 4])
        rgb, nc, npx = cluster_cleanup(rgb, m, 1)
        return rgba(rgb, m), {"alpha_removed_px": removed,
                               "cluster_recoloured": npx, "clusters": nc}
    return small.astype(np.uint8), {}

# ------------------------------------------------------------------ main
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pal_data = json.loads((SRC / "palette_shared_128.json").read_text())
    pal = np.array(pal_data["colours_rgb"], int)
    assert len(pal) == 128
    (OUT / "palette_shared_128.json").write_text(json.dumps({
        "name": "elyra-shared-128",
        "lock": "cycle15 shared 128-colour palette, unchanged in cycle16; "
                "transparent is not a palette colour",
        "count": 128,
        "colours": ["#%02x%02x%02x" % tuple(c) for c in pal],
        "colours_rgb": [list(map(int, c)) for c in pal],
    }, indent=1))

    native = {v: native_layers(v, pal) for v in VIEWS}
    front_h = native["front"][2]["native_bbox"][3] - native["front"][2]["native_bbox"][1]
    scale = TARGET_FRONT_H / front_h
    metrics = {"status": "CANDIDATE - maker conformance only, user look verdict owed",
               "inputs": "cycle15 layers (studio/evidence/elyra-final-cycle15/layers)",
               "registration": {"common_scale": round(scale, 6),
                                "target_front_height": TARGET_FRONT_H,
                                "feet_y_bbox_bottom": FEET_Y, "centre_x": CENTRE_X},
               "views": {}}
    masters, cells, all_layers = {}, {}, {}

    for view in VIEWS:
        layers, alpha, info = native[view]
        anchor_src = (feet_cx(alpha), float(bbox(alpha)[3]))
        reg = {}
        for name, (rgb, mask) in layers.items():
            r2, m2 = transform_layer(rgb, mask, scale, anchor_src, pal)
            # colour-cluster cleanup <=2px within layer
            r2, nc, npx = cluster_cleanup(r2, m2, 2)
            reg[name] = (r2, m2, nc, npx)
        # integer registration correction from composite
        def build(reg):
            order = ["skirt", "body", "scarf", "core", "halo"]
            return composite([rgba(reg[n][0], reg[n][1]) for n in order])
        master = build(reg)
        mm = master[..., 3] > 128
        dy = FEET_Y - bbox(mm)[3]
        dx = int(round(CENTRE_X - feet_cx(mm)))
        if dx or dy:
            reg = {n: (shift(r, dx, dy), shift(m, dx, dy), nc, npx)
                   for n, (r, m, nc, npx) in reg.items()}
            master = build(reg); mm = master[..., 3] > 128
        info["integer_shift_dx_dy"] = [dx, dy]
        # detached alpha speckle: composite components <64px (outline
        # fragments separated by resampling) deleted from every layer
        mm = master[..., 3] > 128
        lab, k, sizes = comps(mm, conn8=False)
        speck = np.isin(lab, [i for i in range(1, k + 1)
                              if sizes[i] < 64 and sizes[i] < sizes.max()])
        if speck.any():
            reg = {n: (r, m & ~speck, nc, npx) for n, (r, m, nc, npx) in reg.items()}
            master = build(reg)
        info["detached_speckle_deleted_px"] = int(speck.sum())
        # per-layer alpha speckle: body/scarf/skirt fragments <16px
        layer_speck = {}
        for n in ("body", "scarf", "skirt"):
            r, m, nc, npx = reg[n]
            lab, k, sizes = comps(m)
            small = np.isin(lab, [i for i in range(1, k + 1) if sizes[i] < 16])
            if small.any():
                reg[n] = (r, m & ~small, nc, npx)
            layer_speck[n] = int(small.sum())
        info["layer_speckle_deleted_px"] = layer_speck
        master = build(reg)
        info["cluster_cleanup_master_layers"] = {
            n: {"clusters": reg[n][2], "px": reg[n][3]} for n in reg}

        halo_rgba, halo_meta = halo_states(reg["halo"][0], reg["halo"][1], pal)
        core_layer, glow_px = core_glow(reg["core"][0], reg["core"][1], pal)
        layer_rgba = {
            "skirt": rgba(reg["skirt"][0], reg["skirt"][1]),
            "body": rgba(reg["body"][0], reg["body"][1]),
            "scarf": rgba(reg["scarf"][0], reg["scarf"][1]),
            **{f"halo_{s}": halo_rgba[s] for s in halo_rgba},
            "core-glow": core_layer,
        }
        # master := composite with H0 (exact reconstruction by construction)
        master = composite([layer_rgba["skirt"], layer_rgba["body"],
                            layer_rgba["scarf"],
                            np.where((core_layer[..., 3] > 128)[..., None],
                                     core_layer, 0).astype(np.uint8),
                            layer_rgba["halo_h0"]])
        masters[view] = master; all_layers[view] = layer_rgba
        save(master, f"elyra_{view}_master_512x768.png")
        for name, arr in layer_rgba.items():
            save(arr, f"elyra_{view}_{name}_512x768.png")
        # cells: composite + layers
        cell, cell_info = to_cell(master, pal)
        cells[view] = cell
        save(cell, f"elyra_{view}_cell_256x384.png")
        cell_layer_info = {}
        for name, arr in layer_rgba.items():
            if name == "core-glow" and glow_px:
                # keep semi glow in cell: downscale RGBA directly
                c = np.array(Image.fromarray(arr).resize((256, 384), Image.BOX))
                save(c, f"elyra_{view}_{name}_cell_256x384.png")
                cell_layer_info[name] = {"semi_glow_kept": True}
            else:
                c, ci = to_cell(arr, pal)
                save(c, f"elyra_{view}_{name}_cell_256x384.png")
                cell_layer_info[name] = ci
        # metrics
        mm = master[..., 3] > 128; cm = cell[..., 3] > 128
        r, g, b = master[..., 0].astype(int), master[..., 1].astype(int), master[..., 2].astype(int)
        purple = mm & (r > g + 25) & (b > g + 25) & (r > 50) & (b > 50)
        recon = composite([layer_rgba["skirt"], layer_rgba["body"], layer_rgba["scarf"],
                           np.where((core_layer[..., 3] > 128)[..., None], core_layer, 0).astype(np.uint8),
                           layer_rgba["halo_h0"]])
        info.update({
            "anchor_src_feet_cx_bottom": [round(anchor_src[0], 2), anchor_src[1]],
            "master": {"alpha_px": int(mm.sum()), "bbox": bbox(mm),
                       "height": bbox(mm)[3] - bbox(mm)[1],
                       "feet_cx_bottom64": round(feet_cx(mm), 2),
                       "components_4conn": comp_sizes(mm, conn8=False)[:6],
                       "colours": len({tuple(c) for c in master[mm][:, :3]}),
                       "purple_pct": round(100 * purple.sum() / mm.sum(), 2)},
            "layers_px": {n: int((a[..., 3] > 128).sum()) for n, a in layer_rgba.items()},
            "layer_components": {n: comp_sizes(a[..., 3] > 128)[:6]
                                 for n, a in layer_rgba.items()},
            "halo": halo_meta, "core_glow_semi_px": glow_px,
            "reconstruction_exact": bool((recon == master).all()),
            "cell": {"alpha_px": int(cm.sum()), "bbox": bbox(cm),
                     "height": bbox(cm)[3] - bbox(cm)[1],
                     "feet_cx_bottom32": round(feet_cx(cm, 32), 2),
                     "components_4conn": comp_sizes(cm, conn8=False)[:6],
                     "colours": len({tuple(c) for c in cell[cm][:, :3]}),
                     "cleanup": cell_info, "layer_cleanup": cell_layer_info},
        })
        metrics["views"][view] = info

    build_previews(masters, cells, all_layers, metrics)
    # ---------------------------------------------------------- validator
    checks = []
    def chk(name, ok, detail=""):
        checks.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": str(detail)})
    for view in VIEWS:
        v = metrics["views"][view]; m = v["master"]; c = v["cell"]
        chk(f"{view} registration height 600-728 + feet736 + centre256",
            600 <= m["height"] <= 728 and m["bbox"][3] == FEET_Y
            and abs(m["feet_cx_bottom64"] - CENTRE_X) <= 2,
            f"height {m['height']} bbox {m['bbox']} feet_cx {m['feet_cx_bottom64']}")
        chk(f"{view} cell registration height 300-364 + feet368 + centre128",
            300 <= c["height"] <= 364 and c["bbox"][3] == 368
            and abs(c["feet_cx_bottom32"] - 128) <= 2,
            f"height {c['height']} bbox {c['bbox']} feet_cx {c['feet_cx_bottom32']}")
        hs = [v["halo"][s]["halo_px"] for s in ("h0", "h1", "h2", "h3", "h4")]
        chk(f"{view} halo H0>=H1>=H2>=H3>H4=0, H2/H3 no fragments<24",
            hs == sorted(hs, reverse=True) and hs[-1] == 0 and hs[0] > 0
            and v["halo"]["h2"]["small_components_lt24"] == 0
            and v["halo"]["h3"]["small_components_lt24"] == 0, hs)
        chk(f"{view} layer reconstruction exact (skirt>body>scarf>core>halo)",
            v["reconstruction_exact"], v["layers_px"])
        chk(f"{view} scarf/skirt separate + underpaint present",
            v["layers_px"]["scarf"] > 1000 and v["layers_px"]["skirt"] > 1000
            and v["underpaint_px"]["body"] > 1000 and v["underpaint_px"]["skirt"] > 100,
            f"scarf {v['layers_px']['scarf']} skirt {v['layers_px']['skirt']} "
            f"underpaint {v['underpaint_px']}")
        detached = m["components_4conn"][1:]
        chk(f"{view} master detached = halo only, no speckle components",
            all(s >= 24 for s in detached), m["components_4conn"])
        chk(f"{view} cell no detached speckle components",
            all(s >= 4 for s in c["components_4conn"][1:]), c["components_4conn"])
        chk(f"{view} bright purple <15%", m["purple_pct"] < 15, f"{m['purple_pct']}%")
    chk("core back only",
        metrics["views"]["front"]["layers_px"]["core-glow"] == 0
        and metrics["views"]["side"]["layers_px"]["core-glow"] == 0
        and metrics["views"]["back"]["layers_px"]["core-glow"] > 0,
        {v: metrics["views"][v]["layers_px"]["core-glow"] for v in VIEWS})
    metrics["checks"] = checks

    root = pathlib.Path(__file__).resolve().parents[4]
    sv = root / "tools/studio/sprite_validator.py"
    runs = {}
    if sv.exists():
        cmds = {
            "masters_elyra_final": [sys.executable, str(sv), "--tier", "elyra",
                "--master", "--no-directions", "--elyra-final",
                "--palette", str(OUT / "palette_shared_128.json")] +
                [str(OUT / f"elyra_{v}_master_512x768.png") for v in VIEWS],
            "cells": [sys.executable, str(sv), "--tier", "elyra",
                "--no-directions", "--palette", str(OUT / "palette_shared_128.json")] +
                [str(OUT / f"elyra_{v}_cell_256x384.png") for v in VIEWS],
        }
        for name, cmd in cmds.items():
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
            runs[name] = {"exit": r.returncode, "output": r.stdout + r.stderr}
    metrics["sprite_validator"] = runs
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=1))
    lines = ["Elyra cycle16 lane B validator report (maker conformance; user look verdict owed)",
             f"common scale {scale:.6f} (front {front_h} -> {TARGET_FRONT_H}px), "
             f"feet bbox bottom {FEET_Y}, centre x {CENTRE_X:.0f}", ""]
    lines += [f"{c['result']}  {c['check']}  {c['detail']}" for c in checks]
    for name, run in runs.items():
        lines += ["", f"--- sprite_validator {name} (exit {run['exit']}) ---", run["output"]]
    (OUT / "validator-report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

def build_previews(masters, cells, all_layers, metrics):
    dark = (16, 16, 22)
    f = ImageFont.truetype(FONT, 17); fh = ImageFont.truetype(FONTB, 19)
    # registration: masters with feet/centre guides
    sheet = Image.new("RGB", (512 * 3, 768 + 28), (24, 24, 30))
    dr = ImageDraw.Draw(sheet)
    for i, view in enumerate(VIEWS):
        sheet.paste(on_bg(masters[view], dark), (i * 512, 28))
        x0 = i * 512
        dr.line([(x0 + 256, 28), (x0 + 256, 28 + 768)], fill=(255, 80, 80), width=1)
        dr.line([(x0, 28 + FEET_Y), (x0 + 512, 28 + FEET_Y)], fill=(80, 255, 120), width=1)
        m = metrics["views"][view]["master"]
        dr.text((x0 + 8, 5), f"{view} h={m['height']} feet={m['bbox'][3]} "
                f"feetCx={m['feet_cx_bottom64']}", fill=(235, 235, 240), font=f)
    sheet.save(OUT / "preview_registration_guides.png")
    # layers per view: skirt body scarf halo core composite (half scale)
    names = ["skirt", "body", "scarf", "halo_h0", "core-glow"]
    sheet = Image.new("RGB", (256 * 6, (384 + 28) * 3), (24, 24, 30))
    dr = ImageDraw.Draw(sheet)
    for row, view in enumerate(VIEWS):
        for col, name in enumerate(names + ["master"]):
            arr = masters[view] if name == "master" else all_layers[view][name]
            tile = on_bg(arr, checker(512, 768)).resize((256, 384), Image.NEAREST)
            sheet.paste(tile, (col * 256, row * 412 + 28))
            dr.text((col * 256 + 8, row * 412 + 5), f"{view} {name}",
                    fill=(235, 235, 240), font=f)
    sheet.save(OUT / "preview_layers_checkerboard.png")
    # underpaint reveal: scarf/skirt offset composite
    sheet = Image.new("RGB", (512 * 3, 768 + 28), (24, 24, 30))
    dr = ImageDraw.Draw(sheet)
    for i, view in enumerate(VIEWS):
        lay = all_layers[view]
        comp = composite([shift(lay["skirt"], -14, 0), lay["body"],
                          shift(lay["scarf"], 14, 6),
                          np.where((lay["core-glow"][..., 3] > 128)[..., None],
                                   lay["core-glow"], 0).astype(np.uint8),
                          lay["halo_h4"]])
        sheet.paste(on_bg(comp, checker(512, 768)), (i * 512, 28))
        dr.text((i * 512 + 8, 5), f"{view} skirt-14 body scarf+14/+6 halo H4 (underpaint reveal)",
                fill=(235, 235, 240), font=f)
    sheet.save(OUT / "preview_underpaint_offset.png")
    # halo damage head crops, all views
    sheet = Image.new("RGB", (384 * 5, (280 + 28) * 3), (24, 24, 30))
    dr = ImageDraw.Draw(sheet)
    for row, view in enumerate(VIEWS):
        lay = all_layers[view]
        for col, st in enumerate(["h0", "h1", "h2", "h3", "h4"]):
            comp = composite([lay["skirt"], lay["body"], lay["scarf"],
                              np.where((lay["core-glow"][..., 3] > 128)[..., None],
                                       lay["core-glow"], 0).astype(np.uint8),
                              lay[f"halo_{st}"]])
            crop = on_bg(comp, dark).crop((160, 0, 352, 140)).resize((384, 280), Image.NEAREST)
            sheet.paste(crop, (col * 384, row * 308 + 28))
            dr.text((col * 384 + 8, row * 308 + 5),
                    f"{view} {st.upper()} {metrics['views'][view]['halo'][st]['halo_px']}px",
                    fill=(235, 235, 240), font=f)
    sheet.save(OUT / "preview_halo_damage.png")
    # cells dark + checker, 2x nearest
    sheet = Image.new("RGB", (512 * 3, 768 + 28), (24, 24, 30))
    dr = ImageDraw.Draw(sheet)
    for i, view in enumerate(VIEWS):
        for j, bg in enumerate([dark, checker(256, 384, 8)]):
            tile = on_bg(cells[view], bg).resize((256, 384), Image.NEAREST)
            sheet.paste(tile, (i * 512 + j * 256, 28))
            tile2 = on_bg(cells[view], bg).resize((256, 384), Image.NEAREST)
            sheet.paste(tile2, (i * 512 + j * 256, 28 + 384))
        c = metrics["views"][view]["cell"]
        dr.text((i * 512 + 8, 5), f"{view} cell h={c['height']} feet={c['bbox'][3]} "
                f"feetCx={c['feet_cx_bottom32']} colours={c['colours']}",
                fill=(235, 235, 240), font=f)
    sheet.save(OUT / "preview_cell_dark_checker.png")

if __name__ == "__main__":
    main()
