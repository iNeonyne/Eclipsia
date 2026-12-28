#!/usr/bin/env python3
"""Elyra cycle18 merge: cycle16 colour fixes INTO cycle16 registered semantic layers.

Candidate only; user look/identity verdict owed (NOT RUN). No integration/git/workflows.
Sources (read-only):
  static layers  studio/evidence/elyra-final-cycle16/layers  (registered, semantic)
  colour lane    studio/evidence/elyra-final-cycle16/colour  (reference only; its
                 flat cyan spine bar is REJECTED here, detailed orb spine restored)
  idle cardinal  studio/evidence/elyra-idlefix-cycle16/master512
  idle/walk 8dir studio/evidence/elyra-8dir-cycle16/{idle/master512,walk/frames}
  walk cardinal  studio/evidence/elyra-final-cycle15/walk/frames
  portraits      studio/evidence/elyra-portraits-cycle16/{portraits,halo}
Writes only this folder. Rebuild: python3 build_merge_cycle18.py
"""
import colorsys, hashlib, json, pathlib, collections
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

ROOT = pathlib.Path.home() / "workspace/Eclipsia"
EV = ROOT / "studio/evidence"
OUT = pathlib.Path(__file__).resolve().parent
LAYERS = EV / "elyra-final-cycle16/layers"
VIEWS = ["front", "back", "side"]
LAYER_NAMES = ["skirt", "body", "scarf", "core-glow"]  # composite order (+halo)
CRIMSON = [(122, 10, 22), (168, 18, 32), (205, 30, 44), (232, 62, 70)]
RIM = (86, 98, 120)
# detailed spine ramp (deep housing -> faceted orb -> sparkle), no flat cyan
SPINE = {
    "housing": (24, 20, 44), "filament": (38, 34, 74), "glow_ring": (42, 58, 92),
    "orb_shadow": (26, 52, 104), "orb_mid": (44, 96, 168), "orb_light": (96, 160, 216),
    "orb_pale": (168, 214, 244), "sparkle": (245, 250, 255), "prong": (214, 164, 74),
}
RESERVED = CRIMSON + [RIM] + list(SPINE.values()) + [
    (58, 34, 96), (86, 52, 128), (118, 78, 158),          # cooled violet ramp anchors
    (146, 102, 44), (196, 144, 62), (238, 192, 96),      # warmed gold ramp anchors
    (234, 227, 225), (252, 230, 212), (33, 30, 36),       # hair / skin / lifted black
]
stats = collections.defaultdict(int)
COUNT_STATS = [True]

def load(p): return np.array(Image.open(p).convert("RGBA")).astype(int)
def save(a, p):
    p.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def hsv(a):
    h = np.array(Image.fromarray(a[..., :3].astype(np.uint8)).convert("HSV")).astype(float)
    return h[..., 0] * 360 / 255, h[..., 1], h[..., 2]

def colour_transform(a, *, leg_y=445, portrait=False, eye_box=None, tag=""):
    if not COUNT_STATS[0]: tag = "_fitpass"
    """Cycle16 colour fixes + cycle18 purple/gold separation. Per-pixel, alpha kept.
    Purple: desaturate/cool/darken. Gold above legs: warm/brighten (separation);
    leg gold: antique bronze (colour-lane fix). Dark: value lift. Eyes: crimson."""
    a = a.copy(); alpha = a[..., 3] > 0
    rgb = a[..., :3].astype(float)
    H, S, V = hsv(a)
    lum = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2])[..., None]
    # purple (scarf/lining): kill magenta saturation, cool + darken vs gold
    pm = alpha & (H >= 255) & (H <= 335) & (S > 70) & (V > 45)
    new = (rgb * 0.60 + lum * 0.40) * 0.95
    new[..., 0] *= 0.86; new[..., 2] *= 1.05
    rgb[pm] = new[pm]; stats[f"{tag}_purple_px"] += int(pm.sum())
    # gold: warm + lift above leg line; antique bronze on legs
    gm = alpha & (H >= 28) & (H <= 58) & (S > 75) & (V > 85)
    yy = np.mgrid[0:a.shape[0], 0:a.shape[1]][0]
    leg = gm & (yy >= leg_y) if not portrait else np.zeros_like(gm)
    upper = gm & ~leg
    warm = rgb * (np.array([1.03, 1.01, 0.92]) if portrait else np.array([1.06, 1.02, 0.84])) + (np.array([4, 2, 0]) if portrait else np.array([8, 4, 0]))
    rgb[upper] = warm[upper]; stats[f"{tag}_gold_lifted_px"] += int(upper.sum())
    if leg.any():
        antique = (rgb * 0.40 + lum * 0.60) * np.array([0.78, 0.72, 0.62])
        rgb[leg] = antique[leg]; stats[f"{tag}_leg_gold_bronze_px"] += int(leg.sum())
    # blue spine orbs already detailed in anim candidates: deepen shadow, keep facets
    bm = alpha & (a[..., 2] > a[..., 0] + 40) & (a[..., 2] > 90) & (H >= 190) & (H <= 245)
    rgb[bm] = rgb[bm] * np.array([0.88, 0.96, 1.05])
    # dark value lift + neutralise violet blacks (not portraits: baked bg)
    if not portrait:
        dark = alpha & (V < 78) & ~pm
        darkviolet = alpha & (V < 78) & (H >= 240) & (H <= 340) & (S > 64)
        m = dark | darkviolet
        v = V[m]; lifted = np.minimum(19 + 0.78 * v, 80)
        cool = np.stack([lifted * 0.92, lifted * 0.97, lifted * 1.10], axis=1)
        orig = rgb[m]; scale = (lifted / np.maximum(v, 1))[:, None]
        rgb[m] = cool * 0.45 + np.minimum(orig * scale, 255) * 0.55
        stats[f"{tag}_black_lifted_px"] += int(m.sum())
    a[..., :3] = np.clip(np.round(rgb), 0, 255)
    # crimson eyes: magenta iris px (R>=B, unlike purple scarf where B>R) in eye box
    if eye_box:
        x0, y0, x1, y1 = eye_box; n = 0
        sub = a[y0:y1, x0:x1]
        r, g, b, al = sub[..., 0], sub[..., 1], sub[..., 2], sub[..., 3]
        em = (al > 0) & (r > 60) & (r > g + 12) & (b > g + 8) & (r < 215)
        ys, xs = np.where(em)
        for y, x in zip(ys, xs):
            t = min(max((int(r[y, x]) - 60) / 100, 0), 1)
            sub[y, x, :3] = CRIMSON[min(2 + int(t * 2), 3)]; n += 1
        # 1px dilation onto adjacent dark iris/liner so crimson survives cell scale
        ring = ndimage.binary_dilation(em, np.ones((3, 3))) & ~em & (al > 0) & \
            (sub[..., :3].max(axis=2) < 175) & (r >= g - 6)
        sub[ring, :3] = CRIMSON[1]; n += int(ring.sum())
        a[y0:y1, x0:x1] = sub; stats[f"{tag}_eye_crimson_px"] += n
    return a

def thin_leg_gold(a, tag):
    """Static only: interior leg-gold -> dark armour, outline ring kept."""
    H, S, V = hsv(a)
    gm = (a[..., 3] > 0) & (H >= 20) & (H <= 60) & (S > 45) & (V > 60)
    gm[:445] = False
    interior = gm & np.roll(gm, 1, 0) & np.roll(gm, -1, 0) & np.roll(gm, 1, 1) & np.roll(gm, -1, 1)
    conv = interior.copy(); conv[::2] = False
    a[conv, :3] = (52, 50, 56); stats[f"{tag}_leg_gold_thinned_px"] += int(conv.sum())
    return a

def shorten_scarf(scarf, view):
    """Colour-lane scarf shortening in REGISTERED coords, scarf layer only.
    Underpainted body/skirt underneath is revealed (no hole-fill needed)."""
    a = scarf.copy(); yy, xx = np.mgrid[0:768, 0:512]
    if view == "front":   # tail comp x330-405 y228-462 -> V tip ~y398
        tail = (xx >= 322) & (yy >= 230); cut = yy > (400 - np.abs(xx - 364) * 0.85)
    elif view == "back":  # long left tail -> V tip ~y468 (was 598)
        tail = (xx <= 190) & (yy >= 300); cut = yy > (470 - np.abs(xx - 128) * 0.95)
    else:                 # streaming side tail -> tip ~(408,432) registered
        tail = (xx >= 288) & (yy >= 205)
        u = (xx - 305) * 0.75 + (yy - 245) * 0.66
        v = -(xx - 305) * 0.66 + (yy - 245) * 0.75
        cut = u > 168 - np.abs(v) * 0.7
    remove = tail & cut & (a[..., 3] > 0)
    a[remove] = 0; stats[f"static_{view}_scarf_removed_px"] = int(remove.sum())
    return a

def detailed_spine(body, core):
    """Restore detailed orb spine (back). Body panel deepened, gold studs warmed
    (already by transform); core-glow rebuilt as opaque faceted orbs + prongs +
    filament over the panel. NOT a bar: 9 discrete orbs, gaps, varying radius."""
    body = body.copy()
    orbs_xy = [(272,192),(271,210),(269,228),(267,244),(265,258),(262,271),(260,283),(257,296),(254,309)]
    yy, xx = np.mgrid[0:768, 0:512]
    cx_curve = np.interp(yy, [y for _, y in orbs_xy], [x for x, _ in orbs_xy])
    panel = (yy >= 175) & (yy <= 322) & (np.abs(xx - cx_curve) <= 24)
    H, S, V = hsv(body)
    pm = panel & (body[..., 3] > 0) & (H >= 240) & (H <= 340) & (V > 30)
    body[pm, :3] = (body[pm, :3] * np.array([0.70, 0.60, 0.82])).astype(int)
    stats["spine_panel_deepened_px"] = int(pm.sum())
    core = np.zeros_like(core)
    body_alpha = body[..., 3] > 0
    orbs = [(272, 192, 8.5), (271, 210, 8), (269, 228, 7.5), (267, 244, 7),
            (265, 258, 6.5), (262, 271, 6), (260, 283, 5.5), (257, 296, 5), (254, 309, 4.5)]
    # filament between orb centres (2px, dashed pale centre) - behind orbs
    for (x0, y0, _), (x1, y1, _) in zip(orbs, orbs[1:]):
        for t in np.linspace(0, 1, 24):
            x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            for dx in (-1, 0):
                if body_alpha[y, x + dx]:
                    core[y, x + dx, :3] = SPINE["filament"]; core[y, x + dx, 3] = 255
            if int(t * 24) % 3 == 0 and body_alpha[y, x]:
                core[y, x, :3] = SPINE["orb_light"]
    for cx, cy, r in orbs:
        for y in range(int(cy - r - 4), int(cy + r + 5)):
            for x in range(int(cx - r - 4), int(cx + r + 5)):
                if not (0 <= x < 512 and 0 <= y < 768 and body_alpha[y, x]):
                    continue
                d = (((x - cx) / r) ** 2 + ((y - cy) / (r * 1.15)) ** 2) ** 0.5 * r
                if d <= r + 1.2:  # muted glow ring (opaque, inside silhouette)
                    core[y, x, :3] = SPINE["glow_ring"]; core[y, x, 3] = 255
                if d <= r:  # faceted gem: light upper-left, shadow lower-right
                    fx, fy = (x - cx) / r, (y - cy) / r
                    if d > r - 1.6:
                        col = SPINE["housing"]
                    elif fx + fy < -0.85:
                        col = SPINE["orb_pale"]
                    elif fx + fy < 0.15:
                        col = SPINE["orb_light"]
                    elif fx + fy < 0.75:
                        col = SPINE["orb_mid"]
                    else:
                        col = SPINE["orb_shadow"]
                    core[y, x, :3] = col; core[y, x, 3] = 255
        # gold prongs at diagonals + white sparkle upper-left
        for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
            for k in (r - 1, r, r + 1):
                x, y = cx + int(round(dx * k * 0.72)), cy + int(round(dy * k * 0.72))
                if body_alpha[y, x]:
                    core[y, x, :3] = SPINE["prong"]; core[y, x, 3] = 255
        for dx, dy in [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]:
            x, y = cx - int(r // 3) + dx, cy - int(r // 3) + dy
            if body_alpha[y, x]:
                core[y, x, :3] = SPINE["sparkle"]; core[y, x, 3] = 255
    stats["spine_orbs"] = len(orbs)
    stats["spine_core_px"] = int((core[..., 3] > 0).sum())
    return body, core

def composite(layers):
    """skirt -> body -> scarf -> core-glow -> halo_h0; all binary alpha, exact."""
    out = np.zeros((768, 512, 4), int)
    for name in LAYER_NAMES + ["halo_h0"]:
        lay = layers[name]; m = lay[..., 3] > 0
        out[m] = lay[m]
    return out

def apply_rim(layers, view):
    """Cool rim on black-mass silhouette only; recolours topmost layer px."""
    comp = composite(layers); alpha = comp[..., 3] > 0
    dark = alpha & (comp[..., :3].max(axis=2) < 105)
    edge = dark & ~ndimage.binary_erosion(alpha, np.ones((3, 3)))
    frac = ndimage.uniform_filter(dark.astype(float), size=7)
    edge &= frac > 0.5; edge[:165] = False
    order = ["halo_h0", "core-glow", "scarf", "body", "skirt"]
    remaining = edge.copy()
    for name in order:
        m = remaining & (layers[name][..., 3] > 0)
        layers[name][m, :3] = RIM; remaining &= ~m
    stats[f"static_{view}_rim_px"] = int(edge.sum() - remaining.sum())
    return layers

def build_static():
    """Transformed (pre-palette-snap) registered layers per view."""
    result = {}
    eye = {"front": (215, 95, 300, 122), "side": (208, 95, 248, 122), "back": None}
    for view in VIEWS:
        layers = {}
        for name in LAYER_NAMES + [f"halo_h{i}" for i in range(5)]:
            src = load(LAYERS / f"elyra_{view}_{name}_512x768.png")
            # core-glow source is semi-transparent glow; back rebuilt, front/side empty
            if name == "core-glow":
                layers[name] = np.zeros_like(src); continue
            a = colour_transform(src, eye_box=eye[view] if name == "body" else None,
                                 tag=f"static_{view}")
            if name in ("body", "skirt"):
                a = thin_leg_gold(a, f"static_{view}")
            layers[name] = a
        layers["scarf"] = shorten_scarf(layers["scarf"], view)
        if view == "back":
            layers["body"], layers["core-glow"] = detailed_spine(layers["body"], layers["core-glow"])
        layers = apply_rim(layers, view)
        if view == "side":  # white scarf tip dropped (colour-lane fix)
            comp0 = composite(layers)
            tip = np.zeros(comp0.shape[:2], bool); tip[440:, 448:] = True
            tip &= comp0[..., :3].min(axis=2) > 170
            for name in layers: layers[name][tip] = 0
            stats["static_side_white_tip_px"] = int(tip.sum())
        # drop detached composite specks (e.g. side white scarf tip) from all layers
        comp = composite(layers); alpha = comp[..., 3] > 0
        lab, n = ndimage.label(alpha, np.ones((3, 3)))
        if n > 1:
            sizes = ndimage.sum(alpha, lab, range(1, n + 1))
            drop = alpha & (lab != int(np.argmax(sizes)) + 1)
            for name in layers: layers[name][drop] = 0
            stats[f"static_{view}_detached_dropped_px"] = int(drop.sum())
        result[view] = layers
    return result

def candidate_sources():
    """(kind, src_master_path, out_rel_master) for idle/walk sprite candidates."""
    items = []
    for p in sorted((EV / "elyra-idlefix-cycle16/master512").rglob("*_512x768.png")):
        if "layers" not in p.parts:
            items.append(("idle", p, pathlib.Path("candidates/idle/cardinal") / p.relative_to(EV / "elyra-idlefix-cycle16/master512")))
    for p in sorted((EV / "elyra-8dir-cycle16/idle/master512").rglob("*_512x768.png")):
        if "layers" not in p.parts:
            items.append(("idle8", p, pathlib.Path("candidates/idle/8dir") / p.relative_to(EV / "elyra-8dir-cycle16/idle/master512")))
    for p in sorted((EV / "elyra-final-cycle15/walk/frames").rglob("*_512x768.png")):
        items.append(("walk", p, pathlib.Path("candidates/walk/cardinal") / p.relative_to(EV / "elyra-final-cycle15/walk/frames")))
    for p in sorted((EV / "elyra-8dir-cycle16/walk/frames").rglob("*_512x768.png")):
        items.append(("walk8", p, pathlib.Path("candidates/walk/8dir") / p.relative_to(EV / "elyra-8dir-cycle16/walk/frames")))
    return items

def transform_candidate(p, kind):
    # eye box: head band, front/side-facing only (back dirs: no eyes, avoid hair specks)
    back_facing = any(t in p.name for t in ("_n_", "_ne_", "_nw_", "_N_", "_NE_", "_NW_"))
    return colour_transform(load(p), eye_box=None if back_facing else (175, 55, 345, 138), tag=kind)

# ---------- shared 128 palette: weighted k-means, reserved centres fixed ----------
def fit_palette(colour_counts):
    cols = np.array(list(colour_counts.keys()), float)
    w = np.sqrt(np.array(list(colour_counts.values()), float))
    reserved = np.array(sorted(set(RESERVED)), float)
    n_free = 128 - len(reserved)
    # init free centres: weighted farthest-point sampling (deterministic)
    centres = [reserved]
    d2 = ((cols[:, None, :] - reserved[None]) ** 2).sum(axis=2).min(axis=1)
    chosen = []
    for _ in range(n_free):
        i = int(np.argmax(d2 * np.minimum(w, 40)))
        chosen.append(cols[i])
        d2 = np.minimum(d2, ((cols - cols[i]) ** 2).sum(axis=1))
    centres = np.vstack([reserved, np.array(chosen)])
    for _ in range(60):
        dist = ((cols[:, None, :] - centres[None]) ** 2).sum(axis=2)
        assign = dist.argmin(axis=1)
        new = centres.copy()
        for k in range(len(reserved), 128):
            m = assign == k
            if m.any():
                new[k] = (cols[m] * w[m, None]).sum(axis=0) / w[m].sum()
        if np.abs(new - centres).max() < 0.5:
            centres = new; break
        centres = new
    pal = sorted({tuple(int(round(v)) for v in c) for c in centres})
    # top up if rounding merged centres (nearest unused source colours)
    if len(pal) < 128:
        for c in sorted(colour_counts, key=lambda c: -colour_counts[c]):
            if c not in pal: pal.append(c)
            if len(pal) == 128: break
    return [tuple(c) for c in pal[:128]]

def snap(a, palette):
    pal = np.array(palette, float)
    out = np.zeros_like(a); alpha = a[..., 3] > 0
    pts = a[alpha, :3].astype(float)
    uniq, inv = np.unique(pts, axis=0, return_inverse=True)
    snapped = np.empty_like(uniq)
    for i in range(0, len(uniq), 2048):
        d = ((uniq[i:i + 2048, None, :] - pal[None]) ** 2).sum(axis=2)
        snapped[i:i + 2048] = pal[d.argmin(axis=1)]
    out[alpha, :3] = snapped[inv].astype(int); out[alpha, 3] = 255
    return out

def cell_of(master, palette):
    a = master.astype(float); prem = a.copy(); prem[..., :3] *= a[..., 3:4] / 255
    small = np.array(Image.fromarray(prem.astype(np.uint8)).resize((256, 384), Image.BOX)).astype(float)
    alpha = small[..., 3] >= 128
    rgb = np.zeros((384, 256, 3)); nz = small[..., 3] > 0
    rgb[nz] = small[nz, :3] * 255 / small[nz, 3][:, None]
    out = np.zeros((384, 256, 4), int); out[..., 3] = alpha * 255
    out[alpha, :3] = np.round(rgb[alpha]).astype(int)
    return snap(out, palette)

def metrics(a):
    alpha = a[..., 3] > 0; H, S, V = hsv(a)
    pm = alpha & (H >= 255) & (H <= 335) & (S > 70) & (V > 45)
    gm = alpha & (H >= 28) & (H <= 58) & (S > 75) & (V > 85)
    def mean_hue_lum(m):
        if not m.any(): return None
        lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[m]
        return {"px": int(m.sum()), "mean_H": round(float(H[m].mean()), 1),
                "mean_S": round(float(S[m].mean()), 1), "mean_lum": round(float(lum.mean()), 1),
                "mean_rgb": [round(float(a[..., i][m].mean()), 1) for i in range(3)]}
    p, g = mean_hue_lum(pm), mean_hue_lum(gm)
    sep = None
    if p and g:
        sep = {"hue_gap_deg_circular": round(min(abs(p["mean_H"] - g["mean_H"]), 360 - abs(p["mean_H"] - g["mean_H"])), 1),
               "lum_gap": round(g["mean_lum"] - p["mean_lum"], 1),
               "rgb_centroid_dist": round(float(np.linalg.norm(
                   np.array(p["mean_rgb"]) - np.array(g["mean_rgb"]))), 1)}
    bbox = Image.fromarray(a.astype(np.uint8)).getchannel("A").getbbox()
    return {"alpha_px": int(alpha.sum()), "colours": len({tuple(c) for c in a[alpha, :3].tolist()}),
            "bbox": list(bbox) if bbox else None,
            "near_black_pct": round(100 * float((alpha & (a[..., :3].max(axis=2) < 45)).sum()) / max(alpha.sum(), 1), 2),
            "purple": p, "gold": g, "purple_gold_separation": sep}

def main():
    static = build_static()
    cands = candidate_sources()
    # palette fit: static layers (full weight) + candidate masters (capped weight)
    counts = collections.Counter()
    for view in VIEWS:
        for name, lay in static[view].items():
            if name.startswith("halo_h") and name != "halo_h0": continue
            m = lay[..., 3] > 0
            for c, n in zip(*np.unique(lay[m, :3], axis=0, return_counts=True)):
                counts[tuple(c.tolist())] += int(n)
    cand_counts = collections.Counter(); COUNT_STATS[0] = False
    for kind, src, _ in cands:
        a = transform_candidate(src, kind); m = a[..., 3] > 0
        for c, n in zip(*np.unique(a[m, :3], axis=0, return_counts=True)):
            cand_counts[tuple(c.tolist())] += int(n)
    for c, n in cand_counts.items():
        counts[c] += min(n, 4000)
    COUNT_STATS[0] = True
    palette = fit_palette(counts)
    assert len(palette) == 128, len(palette)
    (OUT / "palette_cycle18.json").write_text(json.dumps({
        "count": 128, "colours": ["#%02x%02x%02x" % c for c in palette],
        "colours_rgb": [list(c) for c in palette],
        "reserved": [list(c) for c in sorted(set(RESERVED))],
        "note": "cycle18 merged palette: weighted k-means over transformed static layers + idle/walk candidate masters, reserved crimson/rim/spine/purple/gold anchors fixed",
    }, indent=1))
    manifest = {"status": "CANDIDATE - user look/identity verdict owed (NOT RUN)",
                "static": {}, "candidates": [], "portraits": []}
    # static: snap layers, composite master exact, derive cells per layer + master
    for view in VIEWS:
        snapped = {name: snap(lay, palette) for name, lay in static[view].items()}
        master = composite(snapped)
        save(master, OUT / f"static/elyra_{view}_master_512x768.png")
        save(cell_of(master, palette), OUT / f"static/elyra_{view}_cell_256x384.png")
        for name, lay in snapped.items():
            save(lay, OUT / f"static/elyra_{view}_{name}_512x768.png")
            save(cell_of(lay, palette), OUT / f"static/elyra_{view}_{name}_cell_256x384.png")
        before = load(LAYERS / f"elyra_{view}_master_512x768.png")
        manifest["static"][view] = {"before_layers16": metrics(before),
                                    "after_merge18": metrics(master),
                                    "layers_px": {k: int((v[..., 3] > 0).sum()) for k, v in snapped.items()},
                                    "master_sha256": sha(OUT / f"static/elyra_{view}_master_512x768.png")}
    # candidates: transform master, snap palette, derive cell
    for kind, src, rel in cands:
        a = snap(transform_candidate(src, kind), palette)
        save(a, OUT / rel)
        cell_rel = pathlib.Path(str(rel).replace("_512x768", "_256x384"))
        save(cell_of(a, palette), OUT / cell_rel)
        manifest["candidates"].append({"kind": kind, "src": str(src.relative_to(ROOT)),
                                       "master": str(rel), "cell": str(cell_rel),
                                       "sha256": sha(OUT / rel)})
    # portraits: colour grade only (baked bg, not sprite palette / not validator tier)
    for sub in ("portraits", "halo"):
        for p in sorted((EV / f"elyra-portraits-cycle16/{sub}").glob("*.png")):
            a = load(p); h, w = a.shape[:2]
            out = colour_transform(a, portrait=True, tag="portrait",
                                   eye_box=(int(w * .18), int(h * .16), int(w * .82), int(h * .44)))
            rel = pathlib.Path(f"candidates/portraits/{sub}") / p.name
            save(out, OUT / rel)
            manifest["portraits"].append({"src": str(p.relative_to(ROOT)), "out": str(rel),
                                          "sha256": sha(OUT / rel), "before": metrics(a), "after": metrics(out)})
    manifest["stats"] = {k: v for k, v in sorted(stats.items()) if not k.startswith("_fitpass")}
    manifest["candidate_counts"] = dict(collections.Counter(k for k, _, _ in cands))
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(json.dumps({"palette": len(palette), "candidates": manifest["candidate_counts"],
                      "portraits": len(manifest["portraits"]), "stats": manifest["stats"]}, indent=1))
    for v in VIEWS:
        print(v, "before", manifest["static"][v]["before_layers16"]["purple_gold_separation"],
              "after", manifest["static"][v]["after_merge18"]["purple_gold_separation"],
              "colours", manifest["static"][v]["after_merge18"]["colours"],
              "bbox", manifest["static"][v]["after_merge18"]["bbox"])

if __name__ == "__main__":
    main()
