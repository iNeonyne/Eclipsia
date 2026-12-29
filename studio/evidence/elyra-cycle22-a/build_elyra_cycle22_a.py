#!/usr/bin/env python3
"""Elyra cycle22 lane A CANDIDATE builder.

Fixes cycle21-A artist/QC FAILs:
- Diagonals are true 3/4 turns, not frontal/back copies: asymmetric
  near/far foreshortening, shoulder tilt, staggered legs, near arm
  forward / far arm occluded+shadowed, scarf+skirt trailing opposite
  facing; front diagonals get hair sweep over the far eye, one dominant
  crimson eye, nose/cheek shading; back diagonals get a face-profile
  sliver + crimson eye on the facing side and the blue spine offset to
  the far side of the torso silhouette.
- Walk: visible stride (leg scissor + synthesised far leg on side
  views, foot lift/plant), opposite arm swing, double bob, hip sway +
  torso counter, skirt and scarf lag on delayed phase.
- Idle: breathing chest/shoulder rise, head+hair lag, arm sway, skirt
  hem and scarf secondary sway, halo float/tilt. 4 unique loop frames.
- Hurt: hard recoil, head snap->drop, character-left clutch to chest,
  other arm flail, knee buckle, step-back, scarf whip, impact effect
  (effects layer, attached), steel chassis reveal (no blue front:
  blue spine back only, core layer empty front/side).
- Death: stagger -> buckle/kneel -> segmented collapse -> grounded
  prone. Prone is a segmented non-rigid ground mapping (head low,
  torso thick, hips arched, knees bent/folded, arms sprawled above/
  below torso, skirt spread, scarf pooled, halo flat on ground beside
  head, contact shadow on effects), NOT a rigid rotation.
- 6 true layers body/core/scarf/halo/weapon/effects, MC order
  body>core>scarf>halo>weapon>effects. Body carries complete
  underpaint under core/scarf/halo overlap (toggle off = no hole in
  torso/head; scarf tail outside torso correctly disappears).
  Speckle components removed, small enclosed holes filled, scarf/body
  fragments bridged. Weapon empty in these states (daggers hidden,
  no floating crystals); effects empty except hurt impact + death
  contact shadow.
- Cell 256x384 layers are downscaled per layer; cell composite is the
  exact MC-order recomposite of cell layers (master likewise).
- Palette: cycle21-a palette_cycle21.json copied byte-identical
  (canonical shared 128). Pixel Snapper NOT used.
Source: cycle21-a idle f0 layers per direction (derived candidate,
not hand-authored). Candidate only; Neonyne look verdict NOT RUN;
nothing integrated, no git/game edits.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-cycle21-a")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}
DIAG = {"se", "ne", "nw", "sw"}
FEET = 736
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
FACE = {"s": (0, 1), "se": (.71, .71), "e": (1, 0), "ne": (.71, -.71),
        "n": (0, -1), "nw": (-.71, -.71), "w": (-1, 0), "sw": (-.71, .71)}
LEFT_SIGN = {"s": 1, "se": 1, "sw": 1, "n": -1, "ne": -1, "nw": -1, "e": 0, "w": 0}
MC_ORDER = ("body", "core", "scarf", "halo", "weapon", "effects")

pal_in = json.load(open(os.path.join(ROOT, "palette_cycle21.json")))
palette = [tuple(c) for c in pal_in["colours_rgb"]]
assert len(palette) == 128
PAL = np.array(palette, dtype=np.int32)
TREE = cKDTree(PAL.astype(float))

def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any():
        out[:] = 0; return out
    packed = (a[..., 0].astype(np.int32) << 16) | (a[..., 1].astype(np.int32) << 8) | a[..., 2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], 1)
    pal_packed = (PAL[:, 0] << 16) | (PAL[:, 1] << 8) | PAL[:, 2]
    pos = np.searchsorted(np.sort(pal_packed), uniq)
    # exact hits keep colour; only query KDTree for the rest
    order = np.argsort(pal_packed); sorted_pal = pal_packed[order]
    pos = np.clip(np.searchsorted(sorted_pal, uniq), 0, len(sorted_pal) - 1)
    exact = sorted_pal[pos] == uniq
    mapped = rgb.copy()
    if (~exact).any():
        _, idx = TREE.query(rgb[~exact].astype(float))
        mapped[~exact] = PAL[idx]
    out[op, :3] = mapped[inv].astype(np.uint8)
    out[op, 3] = 255; out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[..., 3] < 128] = 0; a[a[..., 3] >= 128, 3] = 255
    return a

def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)

def sstep(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def band(y, a, b, c, d):
    return sstep(y, a, b) * (1 - sstep(y, c, d))

def warp(a, dx, dy):
    f = a.astype(np.float32)
    alpha = f[..., 3] / 255.0
    prem = np.dstack([f[..., :3] * alpha[..., None], f[..., 3]])
    sx, sy = XX - dx, YY - dy
    out = np.zeros((H, W, 4), np.float32)
    for ch in range(4):
        out[..., ch] = ndimage.map_coordinates(prem[..., ch], [sy, sx],
                                               order=1, mode="constant", cval=0)
    al = out[..., 3]
    rgb = out[..., :3] * 255.0 / np.maximum(al, 1)[..., None]
    res = np.zeros((H, W, 4), np.uint8)
    res[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    res[..., 3] = np.where(al >= 128, 255, 0).astype(np.uint8)
    return snap(res)

def shift(a, dx, dy):
    if dx == 0 and dy == 0:
        return a.copy()
    return warp(a, np.full((H, W), dx, np.float32),
                np.full((H, W), dy, np.float32))

def composite(layers):
    rec = np.zeros((H, W, 4), np.uint8)
    for k in MC_ORDER:
        m = layers[k][..., 3] > 0
        rec[m] = layers[k][m]
    return rec

def cell_of(a):
    f = a.astype(np.float32).reshape(384, 2, 256, 2, 4)
    al = f[..., 3]
    wsum = al.sum(axis=(1, 3))
    rgb = (f[..., :3] * al[..., None]).sum(axis=(1, 3)) / np.maximum(wsum, 1)[..., None]
    c = np.zeros((384, 256, 4), np.uint8)
    c[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    c[..., 3] = np.where(wsum / 4 >= 64, 255, 0).astype(np.uint8)
    return snap(c)

def composite_cell(cell_layers):
    rec = np.zeros((384, 256, 4), np.uint8)
    for k in MC_ORDER:
        m = cell_layers[k][..., 3] > 0
        rec[m] = cell_layers[k][m]
    return rec

# ---------- cleanup: speckle, small holes, fragment bridges ----------
def clean_layer(a, min_comp=90, keep_largest_only=False):
    op = a[..., 3] > 0
    if not op.any():
        return a
    lab, n = ndimage.label(op)
    if n > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        main = int(np.argmax(sizes)) + 1
        for i in range(1, n + 1):
            if i != main and (sizes[i - 1] < min_comp or keep_largest_only):
                a[lab == i] = 0
    # fill small enclosed holes (<350px) with median neighbour colour
    op = a[..., 3] > 0
    holes = ndimage.binary_fill_holes(op) & ~op
    if holes.any():
        lab, n = ndimage.label(holes)
        for i in range(1, n + 1):
            m = lab == i
            if m.sum() <= 350:
                ring = ndimage.binary_dilation(m, iterations=2) & op
                if ring.any():
                    col = np.median(a[ring][:, :3], axis=0).astype(np.uint8)
                    a[m, :3] = col; a[m, 3] = 255
    return snap(a)

def bridge_fragments(a, colour, max_gap=46, min_size=200):
    """Connect detached fragments to main component with a thin ribbon."""
    for _ in range(8):
        op = a[..., 3] > 0
        lab, n = ndimage.label(op)
        if n <= 1:
            break
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        main = int(np.argmax(sizes)) + 1
        main_pts = np.argwhere(lab == main)
        tree = cKDTree(main_pts[:, ::-1].astype(float))
        drew = False
        im = Image.fromarray(a); dr = ImageDraw.Draw(im)
        for i in range(1, n + 1):
            if i == main or sizes[i - 1] < min_size:
                continue
            pts = np.argwhere(lab == i)
            dist, idx = tree.query(pts[:, ::-1].astype(float))
            j = int(np.argmin(dist))
            if dist[j] <= max_gap:
                y0, x0 = pts[j]; y1, x1 = main_pts[idx[j]]
                dr.line([(int(x0), int(y0)), (int(x1), int(y1))],
                        fill=tuple(colour) + (255,), width=4)
                drew = True
        a = snap(np.array(im))
        if not drew:
            break
    return a

# ---------- base layers + underpaint ----------
def base_layers(d):
    layers = {}
    for k in ("body", "scarf", "core", "halo"):
        layers[k] = load(os.path.join(
            SRC, "idle", d, "layers", f"elyra_idle_{d}_f0_{k}_512x768.png"))
    body, scarf, core = layers["body"], layers["scarf"], layers["core"]
    # expand scarf into its dark purple-black shading: region-grow from
    # bright purple through adjacent dark violet pixels (not dress:
    # require b>=r-6 and r>=g, lum<105, within 10px of purple)
    op = composite({**layers, "weapon": np.zeros_like(body),
                    "effects": np.zeros_like(body)})[..., 3] > 0
    comp = composite({**layers, "weapon": np.zeros_like(body),
                      "effects": np.zeros_like(body)})
    r, g, b = (comp[..., i].astype(int) for i in range(3))
    lum = comp[..., :3].astype(int).mean(2)
    purple = op & (YY > 105) & (b > r + 4) & (r > g + 6) & (b > g + 18) & (lum < 175)
    near = ndimage.binary_dilation(purple, iterations=4)
    dark_scarf = op & near & (YY > 150) & (lum < 82) & (b >= r - 8) & (r >= g - 2) \
        & (b > g + 4) & (body[..., 3] > 0)
    # only where it connects to existing scarf (avoid eating skirt lining gaps)
    grow = scarf[..., 3] > 0
    for _ in range(4):
        grow = grow | (dark_scarf & ndimage.binary_dilation(grow, iterations=1))
    new_scarf = scarf.copy()
    add = grow & (body[..., 3] > 0)
    new_scarf[add] = comp[add]
    layers["scarf"] = snap(new_scarf)
    # body underpaint: complete torso/head under scarf+core so toggling
    # those layers off leaves no hole. Central column only: scarf tail
    # outside the torso stays transparent in body (correctly vanishes).
    body = layers["body"].copy()
    cx = 256.0
    central = (np.abs(XX - cx) < 102) & (YY > 120) & (YY < 560)
    for k in ("scarf", "core"):
        m = (layers[k][..., 3] > 0) & central & (body[..., 3] == 0)
        if m.any():
            # dress underpaint: dark neutral with vertical shading,
            # skin at neck band
            shade = np.clip(52 - (YY - 200) * 0.03, 34, 56)
            body[m, 0] = shade[m].astype(np.uint8)
            body[m, 1] = (shade[m] * 0.94).astype(np.uint8)
            body[m, 2] = (shade[m] * 1.12).astype(np.uint8)
            neck = m & (YY < 215) & (np.abs(XX - cx) < 42)
            body[neck] = (232, 196, 168, 255)
            body[m, 3] = 255
    # halo overlap: hair underpaint where halo crosses hair top
    m = (layers["halo"][..., 3] > 0) & (YY > 55) & (YY < 130) \
        & (np.abs(XX - cx) < 78) & (body[..., 3] == 0)
    # only fill if surrounded by hair (dilated body covers it)
    near_body = ndimage.binary_dilation(body[..., 3] > 0, iterations=6)
    m &= near_body
    body[m] = (226, 224, 222, 255)
    layers["body"] = snap(body)
    layers["weapon"] = np.zeros_like(body)
    layers["effects"] = np.zeros_like(body)
    return layers

# ---------- diagonal 3/4 turn ----------
def diagonalize(layers, d):
    sx = 1 if d in ("se", "ne") else -1
    front = d in ("se", "sw")
    cx = 256.0
    rel = sx * (XX - cx)                    # + near/facing side, - far side
    bodyw = band(YY, 45, 110, 600, 700)
    upper = 1 - sstep(YY, 330, 570)
    headw = 1 - sstep(YY, 205, 330)
    legw = sstep(YY, 455, 610)
    armw = band(YY, 195, 260, 470, 540)
    skirtw = band(YY, 400, 480, 600, 680)
    dx = np.zeros((H, W), np.float32); dy = np.zeros((H, W), np.float32)
    # asymmetric foreshortening: far side compressed toward centre,
    # near side slightly expanded; whole upper body turned to facing
    dx += sx * np.where(rel > 0, 0.07 * rel, -0.24 * rel) * bodyw
    dx += sx * (16 * upper + 7 * (1 - upper) * bodyw)
    dx += sx * 13 * headw
    # shoulder tilt: near shoulder forward+down, far shoulder up/back
    dy += sx * (XX - cx) * 0.11 * band(YY, 175, 245, 350, 470)
    dy += 4 * headw
    # staggered legs: near leg forward/planted, far leg back/lifted
    side = np.tanh(rel / 16.0)
    dx += sx * 22 * np.maximum(side, 0) * legw
    dx += sx * 16 * np.minimum(side, 0) * legw
    dy += 7 * np.maximum(side, 0) * legw - 17 * np.maximum(-side, 0) * legw
    # arms: near arm forward/out, far arm pulled in behind torso
    near_arm = armw * sstep(rel, 48, 88)
    far_arm = armw * sstep(-rel, 48, 88)
    dx += sx * 15 * near_arm + sx * 26 * far_arm
    dy += 10 * near_arm - 6 * far_arm
    # skirt trails opposite facing
    dx += -sx * 13 * skirtw * sstep(np.abs(XX - cx), 40, 95)
    scarf_extra = -sx * 18 * (sstep(YY, 245, 430) ** 1.4)
    out = {}
    for k in ("body", "core"):
        out[k] = warp(layers[k], dx, dy)
    out["scarf"] = warp(layers["scarf"], dx + scarf_extra, dy + 3 * sstep(YY, 300, 500))
    out["halo"] = layers["halo"]
    out["weapon"] = layers["weapon"]; out["effects"] = layers["effects"]
    if not front:
        # spine offset to far side of torso silhouette (3/4 back)
        out["core"] = shift(out["core"], -sx * 24, 0)
    # depth shading: far side shadowed, near edge lit
    body = out["body"].astype(int)
    op = body[..., 3] > 0
    far = op & (rel < -38) & (YY > 130) & (YY < 640)
    body[far, :3] = (body[far, :3] * 0.70).astype(int)
    near_edge = op & (rel > 62) & (YY > 200) & (YY < 560) \
        & ~ndimage.binary_erosion(op)
    body[near_edge, :3] = np.clip(body[near_edge, :3] * 1.35 + 18, 0, 255)
    out["body"] = snap(np.clip(body, 0, 255).astype(np.uint8))
    out = repaint_diag_face(out, d, sx, front)
    return out

def repaint_diag_face(layers, d, sx, front):
    body = layers["body"].copy()
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    arr = np.array(im).astype(int)
    op = arr[..., 3] > 0
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    hair = op & (YY > 40) & (YY < 215) & (arr[..., :3].mean(2) > 105)
    ys, xs = np.where(hair)
    if len(xs) == 0:
        return layers
    hx0, hx1, hy0 = xs.min(), xs.max(), ys.min()
    hcx = (hx0 + hx1) / 2
    if front:
        # find eyes (crimson clusters y 85..130)
        red = op & (r > 110) & (r > g + 45) & (r > b + 45) & (YY > 82) & (YY < 132)
        lab, n = ndimage.label(red)
        eyes = []
        for i in range(1, n + 1):
            yy, xx = np.where(lab == i)
            if len(xx) >= 8:
                eyes.append((xx.mean(), yy.mean(), len(xx)))
        eyes.sort(key=lambda e: e[0])
        if len(eyes) >= 2:
            far_eye = eyes[0] if sx > 0 else eyes[-1]
            near_eye = eyes[-1] if sx > 0 else eyes[0]
        else:
            far_eye = (hcx - sx * 20, 108, 20); near_eye = (hcx + sx * 22, 106, 20)
        # erase original frontal red eyes (skin over), repaint 3/4 eye
        arr2 = np.array(im)
        redm = (arr2[...,0].astype(int) > 100) & (arr2[...,0].astype(int) > arr2[...,1].astype(int) + 40) & (YY > 80) & (YY < 140) & (np.abs(XX - hcx) < 70)
        arr2[redm] = (238, 205, 178, 255)
        im = Image.fromarray(arr2); dr = ImageDraw.Draw(im)
        # hair sweep covering far eye/forehead: white bob strands
        fx = far_eye[0]
        sweep = [(hcx - sx * 6, hy0 + 18), (fx - sx * 34, hy0 + 34),
                 (fx - sx * 40, 128), (fx - sx * 18, 142),
                 (fx + sx * 10, 118), (fx + sx * 16, 92),
                 (hcx + sx * 8, hy0 + 26)]
        dr.polygon(sweep, fill=(233, 231, 228, 255))
        for i in range(5):
            x0 = fx - sx * (30 - i * 11)
            dr.line([(x0, hy0 + 30 + i * 4), (x0 - sx * 8, 132 - i * 5)],
                    fill=(196, 193, 198, 255), width=3)
        # erase any remaining far-eye red under sweep edge -> hair shadow
        # dominant near eye: crimson almond + dark lash
        ex, ey = near_eye[0] + sx * 4, near_eye[1]
        dr.ellipse([ex - 5, ey - 3, ex + 5, ey + 4], fill=(146, 22, 36, 255))
        dr.ellipse([ex - 2, ey - 2, ex + 2, ey + 2], fill=(182, 34, 50, 255))
        dr.line([(ex - 6, ey - 4), (ex + 6, ey - 5)], fill=(40, 32, 38, 255), width=2)
        # nose shadow + mouth shifted toward facing, cheek shade far side
        dr.line([(hcx + sx * 26, 112), (hcx + sx * 31, 128), (hcx + sx * 24, 133)],
                fill=(198, 156, 132, 255), width=3)
        dr.line([(hcx + sx * 12, 146), (hcx + sx * 26, 145)],
                fill=(150, 74, 78, 255), width=3)
        # jaw/cheek shadow on far side
        dr.polygon([(hcx - sx * 34, 118), (hcx - sx * 16, 150),
                    (hcx - sx * 30, 168), (hcx - sx * 44, 140)],
                   fill=(214, 178, 152, 255))
    else:
        # back 3/4: face-profile sliver on facing edge of bob
        edge_x = hx1 if sx > 0 else hx0
        # skin crescent just inside hair edge
        cres = [(edge_x - sx * 4, 82), (edge_x - sx * 19, 90),
                (edge_x - sx * 21, 124), (edge_x - sx * 13, 148),
                (edge_x - sx * 2, 146), (edge_x + sx * 2, 108)]
        dr.polygon(cres, fill=(238, 205, 178, 255))
        # fringe strands over top of sliver
        for i in range(4):
            x0 = edge_x - sx * (4 + i * 7)
            dr.line([(x0, 66 + i * 3), (x0 - sx * 6, 104 + i * 6)],
                    fill=(233, 231, 228, 255), width=5)
        # crimson eye + lash + small mouth on profile
        ex, ey = edge_x - sx * 11, 108
        dr.ellipse([ex - 5, ey - 4, ex + 5, ey + 4], fill=(172, 28, 44, 255))
        dr.line([(ex - 8, ey - 6), (ex + 8, ey - 6)], fill=(40, 32, 38, 255), width=3)
        dr.line([(edge_x - sx * 16, 140), (edge_x - sx * 6, 139)],
                fill=(150, 74, 78, 255), width=3)
        # nose tip hint at silhouette edge
        dr.polygon([(edge_x - sx * 2, 118), (edge_x + sx * 2, 126),
                    (edge_x - sx * 2, 132)], fill=(238, 205, 178, 255))
    layers["body"] = snap(np.array(im))
    return layers

# ---------- halo ----------
def halo_layer(cx, cy, tilt_deg=0.0, dim=1.0, rx=56.0, ry=20.0):
    th = math.radians(tilt_deg)
    xr = (XX - cx) * math.cos(th) + (YY - cy) * math.sin(th)
    yr = -(XX - cx) * math.sin(th) + (YY - cy) * math.cos(th)
    q = (xr / rx) ** 2 + (yr / ry) ** 2
    ring = (q > 0.80) & (q < 1.22)
    out = np.zeros((H, W, 4), np.uint8)
    t = np.clip(yr / ry, -1, 1)
    cols = np.zeros((H, W, 3), np.float32)
    top = np.array([255, 204, 40], np.float32)
    mid = np.array([246, 171, 27], np.float32)
    bot = np.array([146, 102, 44], np.float32)
    for i in range(3):
        cols[..., i] = np.where(t < 0, mid[i] + (top[i] - mid[i]) * (-t),
                                mid[i] + (bot[i] - mid[i]) * t)
    out[ring, :3] = np.clip(cols[ring] * dim, 0, 255).astype(np.uint8)
    out[ring, 3] = 255
    return snap(out)

def head_anchor(comp):
    op = comp[..., 3] > 0
    lum = comp[..., :3].astype(int).mean(2)
    hair = op & (YY > 35) & (YY < 210) & (lum > 105)
    ys, xs = np.where(hair)
    return float(xs.mean()), int(ys.min())

# ---------- pose fields ----------
def pose_fields(d, state, f, cx=256.0):
    fx, fy = FACE[d]
    dx = np.zeros((H, W), np.float32); dy = np.zeros((H, W), np.float32)
    scarf_extra = np.zeros((H, W), np.float32)
    skirt_extra = np.zeros((H, W), np.float32)
    halo_dy, halo_tilt, halo_dim = 0.0, 0.0, 1.0
    upper = 1 - sstep(YY, 330, 570)
    headw = 1 - sstep(YY, 205, 330)
    hipw = band(YY, 330, 430, 540, 650)
    legw = sstep(YY, 455, 610)
    side = np.tanh((XX - cx) / 18.0)
    armw = band(YY, 195, 260, 470, 540)
    arm_side_w = armw * sstep(np.abs(XX - cx), 50, 90)
    arm_col_w = armw * np.exp(-((XX - cx) / 54.0) ** 2)
    scarf_w = sstep(YY, 245, 430) ** 1.4
    skirt_w = band(YY, 410, 490, 590, 675) * sstep(np.abs(XX - cx), 34, 90)

    if state == "idle":
        # breathing: inhale f0->f2, exhale f2->f0 (loop), secondary lag
        br = [0.0, 0.65, 1.0, 0.35][f]
        lag = [0.0, 0.25, 0.8, 1.0][f]          # scarf/skirt peak late
        dy += -9 * br * upper
        dy += -4 * br * headw
        dy += -3 * lag * band(YY, 60, 120, 200, 260)   # hair lag lift
        chestw = band(YY, 200, 255, 345, 430)
        dx += (XX - cx) * 0.052 * br * chestw          # chest widen
        dy += -6 * br * band(YY, 195, 235, 285, 340)   # shoulders rise
        dx += side * 5 * br * arm_side_w               # arms breathe out
        dy += -4 * br * armw
        dx += 2.5 * br * headw                         # gentle head drift
        scarf_extra += 10 * lag * scarf_w * (1 if fx >= 0 else -1) \
            if fx != 0 else 7 * lag * scarf_w
        skirt_extra += 6 * lag * skirt_w
        halo_dy = -5 * br; halo_tilt = 2.5 * br
    elif state == "walk":
        ph = 2 * math.pi * f / 8
        s = math.sin(ph); c = math.cos(ph)
        # double bob: lowest at double-support f0/f4, highest mid-stance
        dy += [5, -3, -8, -3, 5, -3, -8, -3][f] * upper
        dy += [2, -1, -3, -1, 2, -1, -3, -1][f] * headw
        dx += 9 * s * hipw                              # hip sway
        dx += -6 * s * upper                            # torso counter
        dy += (XX - cx) * 0.045 * s * band(YY, 180, 250, 350, 460)  # shoulder roll
        if d in ("s", "n"):
            # toward/away: forward leg planted low+wide, back leg lifted
            # tucked; alternate. Knee bend via dy gradient on lifted leg.
            fwd = np.where(side > 0, max(0.0, s), max(0.0, -s)) * np.abs(side)
            back = np.where(side > 0, max(0.0, -s), max(0.0, s)) * np.abs(side)
            dy += (-34 * back + 4 * fwd) * legw
            dx += (20 * fwd - 8 * back) * side * legw
            dx += 7 * s * side * legw
            # arms swing opposite: hands rise/fall + cross slightly
            dy += -36 * s * side * arm_side_w
            dx += -11 * s * side * arm_side_w
        else:
            # side/diag: full scissor along facing, planted foot at line
            amp = 27.0
            legw2 = sstep(YY, 515, 640)
            dx += amp * fx * s * side * legw2
            lift_a = 24 * max(0.0, -s); lift_b = 24 * max(0.0, s)
            lift = np.where(side > 0, lift_a, lift_b) * np.abs(side)
            dy += (8 * fy * s * side - lift) * legw2
            # arm swing opposite legs, big and readable
            dx += -29 * fx * s * arm_col_w
            dy += 9 * abs(s) * arm_col_w
            dx += -24 * fx * s * side * arm_side_w
            dy += -16 * s * side * arm_side_w
        # skirt + scarf lag: delayed phase, trail opposite travel
        lag_s = math.sin(ph - 1.15)
        skirt_extra += (-12 * fx * lag_s - 8 * lag_s * (1 if fx == 0 else 0)) * skirt_w
        scarf_extra += (-20 * fx * math.sin(ph - 0.95)
                        + (14 * math.sin(ph - 0.95) if fx == 0 else 0)) * scarf_w
        halo_dy = [2, -1, -3, -1, 2, -1, -3, -1][f]
        halo_tilt = 5 * s
    elif state == "hurt":
        # impact f0, max recoil/clutch f1, hold f2, partial recover f3
        lean_amt = [-20, -38, -30, -14][f]
        lean = lean_amt * (fx if fx != 0 else 0.62)
        if d in ("s", "n"):
            lean = lean_amt * 0.72
        dx += lean * (0.35 + 0.65 * upper)
        dy += [6, 26, 30, 14][f] * upper                # knees give
        dy += [-10, 26, 32, 14][f] * (1 - sstep(YY, 300, 520))  # head snap/drop, no stretch
        dx += lean * 0.6 * headw
        dy += (XX - cx) * 0.06 * [0.4, 1, 0.85, 0.4][f] * band(YY, 180, 250, 350, 460)
        ls = LEFT_SIGN[d]
        clutch = [14, 40, 42, 20][f]
        if ls != 0:
            clutch_w = armw * sstep((XX - cx) * ls, 42, 88)
            dx += -ls * clutch * clutch_w               # hand to chest
            dy += -clutch * 0.95 * clutch_w
            # other arm flails out/back
            flail_w = armw * sstep(-(XX - cx) * ls, 42, 88)
            dx += -ls * clutch * 0.55 * flail_w
            dy += clutch * 0.35 * flail_w
        else:
            dx += -fx * clutch * arm_col_w
            dy += -clutch * 0.8 * arm_col_w
        step = [12, 30, 26, 12][f]
        back_side = -ls if ls != 0 else 1
        step_w = legw * sstep((XX - cx) * back_side, 0, 55)
        dx += (-fx * step if fx != 0 else back_side * step * 0.8) * step_w
        dy += -12 * step_w
        # planted leg bends
        dy += [4, 12, 14, 6][f] * legw * sstep(-(XX - cx) * back_side, 0, 55)
        scarf_extra += [16, 34, 26, 12][f] * (fx if fx != 0 else 0.7) * scarf_w
        skirt_extra += [8, 18, 14, 6][f] * (fx if fx != 0 else 0.7) * skirt_w
        halo_dy = [4, 13, 15, 7][f]
        halo_tilt = [7, 15, 12, 6][f] * (1 if fx >= 0 else -1)
    elif state == "death":
        if f == 0:      # stagger back, arms windmill start
            dx += -20 * (fx if fx != 0 else 0.65) * (0.35 + 0.65 * upper)
            dy += 14 * (1 - sstep(YY, 520, 680))
            dy += 18 * armw; dx += side * 14 * arm_side_w
            scarf_extra += 20 * scarf_w
            halo_dy, halo_tilt = 3, 10
        elif f == 1:    # buckle to knees, arms reach for ground
            dy += 78 * (1 - sstep(YY, 520, 690))
            dx += -30 * (fx if fx != 0 else 0.65) * upper
            dy += 62 * armw
            dx += side * 20 * arm_side_w
            dx += (XX - cx) * 0.10 * legw               # knees splay
            dy += -26 * sstep(YY, 600, 700)             # shins fold under
            scarf_extra += 30 * scarf_w
            skirt_extra += 16 * skirt_w
            halo_dy, halo_tilt, halo_dim = 6, 18, 0.92
        # f2/f3 handled by prone mapping in build (blend / full)
    return dx, dy, scarf_extra, skirt_extra, halo_dy, halo_tilt, halo_dim

# ---------- prone ground mapping (segmented, non-rigid) ----------
def prone_fields(d, scarf_spread=False):
    """Inverse mapping dest->src for grounded prone pose.
    Head end opposite facing-x (s/n: head screen-left), legs other end.
    Along-body knots compress the folded shin; centreline arches at
    hips, head low; vertical thickness varies by segment."""
    fx, fy = FACE[d]
    head_left = fx >= 0
    along = 1 if head_left else -1
    head_x = 58 if head_left else 454
    # dest distance along body -> source y (segmented)
    knots_x = np.array([0, 78, 172, 270, 336, 400], float)
    knots_y = np.array([52, 205, 385, 535, 638, 738], float)
    dist = (XX - head_x) * along
    src_y = np.interp(dist, knots_x, knots_y)
    # centreline + thickness by source segment
    seg_y = np.array([52, 150, 260, 400, 520, 620, 700, 738], float)
    centre = np.array([662, 658, 650, 658, 670, 690, 706, 716], float)
    thick = np.array([0.72, 0.72, 0.62, 0.64, 0.68, 0.54, 0.48, 0.48], float)
    if scarf_spread:
        thick = thick * 1.18
        centre = centre + 8
    cy = np.interp(src_y, seg_y, centre)
    v = np.interp(src_y, seg_y, thick)
    # slight S-bend of the whole body on the ground
    cy = cy + 6 * np.sin(np.clip(dist,0,400) / 400.0 * math.pi)
    src_x = 256.0 + (YY - cy) / np.maximum(v, 0.05)
    dx = (XX - src_x).astype(np.float32)
    dy = (YY - src_y).astype(np.float32)
    return dx, dy, head_left

def prone_mask(d):
    fx, fy = FACE[d]
    head_left = fx >= 0
    along = 1 if head_left else -1
    head_x = 58 if head_left else 454
    dist = (XX - head_x) * along
    return (dist >= -4) & (dist <= 404)

def death_layers(layers0, d, f, head_cx, hair_top):
    if f in (0, 1):
        dx, dy, se, ske, halo_dy, halo_tilt, halo_dim = pose_fields(d, "death", f)
        layers = {}
        for k in ("body", "core"):
            layers[k] = warp(layers0[k], dx + ske * 0.4, dy)
        layers["scarf"] = warp(layers0["scarf"], dx + se, dy)
        head_dy = float(np.median(dy[90:150, 220:292]))
        head_dx = float(np.median(dx[90:150, 220:292]))
        layers["halo"] = halo_layer(head_cx + head_dx,
                                    max(40.0, hair_top + 7 + head_dy + halo_dy),
                                    tilt_deg=halo_tilt, dim=halo_dim)
        layers["weapon"] = np.zeros_like(layers["body"])
        layers["effects"] = contact_shadow(layers, scale=0.55 if f == 0 else 0.8)
        return layers
    # f2: authored side-collapse (seated fall, torso pitched, legs
    # folded sideways, arms on ground) -- no morph streaks
    if f == 2:
        fx, fy = FACE[d]
        fall = -1 if fx >= 0 else 1     # fall toward head end side
        upper2 = 1 - sstep(YY, 500, 700)
        headw2 = 1 - sstep(YY, 205, 340)
        legw2 = sstep(YY, 455, 610)
        armw2 = band(YY, 195, 260, 470, 560)
        skirtw2 = band(YY, 400, 490, 600, 690)
        side2 = np.tanh((XX - 256) / 18.0)
        dx = (fall * 58 * upper2
              + side2 * 34 * legw2 + fall * 18 * skirtw2).astype(np.float32)
        dy = (150 * upper2 + 96 * armw2
              - 40 * sstep(YY, 590, 710)).astype(np.float32)
        # torso pitch: head side drops more
        dy = dy + (fall * (XX - 256) * -0.10 * upper2).astype(np.float32)
        layers = {k: warp(layers0[k], dx, dy) for k in ("body", "core")}
        layers["scarf"] = warp(layers0["scarf"],
                               dx + fall * 26 * sstep(YY, 300, 520), dy)
        halo_cx = (150 if fall < 0 else 362) + DIRS.index(d) * 3 - 10
        layers["halo"] = halo_layer(halo_cx, 560, tilt_deg=26 * -fall,
                                    dim=0.86, rx=54, ry=16)
    else:
        pdx, pdy, head_left = prone_fields(d)
        sdx, sdy, _ = prone_fields(d, scarf_spread=True)
        pm = prone_mask(d)
        layers = {k: warp(layers0[k], pdx, pdy) for k in ("body", "core")}
        layers["scarf"] = warp(layers0["scarf"], sdx, sdy)
        for k in ("body", "core", "scarf"):
            layers[k][~pm] = 0
        # pooled scarf ribbons flat on ground around torso/head
        layers["scarf"] = pool_scarf(layers["scarf"], head_left)
        sc = layers["scarf"].astype(int); msc = sc[..., 3] > 0
        sc[msc, :3] = (sc[msc, :3] * 0.80).astype(int)
        layers["scarf"] = snap(np.clip(sc, 0, 255).astype(np.uint8))
        # halo flat on ground beside head, dim
        halo_cx = (76 if head_left else 436) + DIRS.index(d) * 3 - 10
        layers["halo"] = halo_layer(halo_cx, 706, tilt_deg=6 if head_left else -6,
                                    dim=0.76, rx=56, ry=13)
        # dim spine core
        core = layers["core"].astype(int); m = core[..., 3] > 0
        core[m, :3] = (core[m, :3] * 0.82).astype(int)
        layers["core"] = snap(np.clip(core, 0, 255).astype(np.uint8))
    layers["weapon"] = np.zeros_like(layers["body"])
    layers["effects"] = contact_shadow(layers, scale=1.0 if f == 3 else 0.9)
    return layers

def pool_scarf(scarf, head_left):
    im = Image.fromarray(scarf); dr = ImageDraw.Draw(im)
    sgn = 1 if head_left else -1
    base_x = 120 if head_left else 392
    for i, (off, yy, ln, col) in enumerate([
            (0, 726, 150, (46, 27, 70)), (26, 716, 118, (48, 29, 74)),
            (-14, 718, 88, (40, 24, 62)), (58, 730, 132, (44, 26, 68))]):
        x0 = base_x + sgn * off
        x1 = x0 + sgn * ln
        dr.polygon([(x0, yy), (x1, yy - 6), (x1 + sgn * 18, yy + 5),
                    (x0 + sgn * 24, yy + 9)], fill=col + (255,))
    return snap(np.array(im))

def contact_shadow(layers, scale=1.0):
    comp = composite({**layers, "effects": np.zeros_like(layers["body"])})
    op = comp[..., 3] > 0
    ys, xs = np.where(op)
    if len(xs) == 0:
        return np.zeros_like(layers["body"])
    cx = (xs.min() + xs.max()) / 2
    rx = min(195.0, (xs.max() - xs.min()) / 2 * 1.04 * scale + 14)
    out = np.zeros_like(layers["body"])
    ell = ((XX - cx) / rx) ** 2 + ((YY - 730) / 13.0) ** 2
    m = (ell < 1.0) & ~op & (YY > 700)
    out[m] = (30, 32, 44, 255)
    return snap(out)

# ---------- hurt chassis + impact ----------
def hurt_chassis(layers, d, f):
    body = layers["body"].copy()
    comp = composite(layers); op = comp[..., 3] > 0
    ls = LEFT_SIGN[d]; fx, fy = FACE[d]
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    seam_pts = []
    for y in range(272, 452, 12):
        xs = np.where(op[y])[0]
        central = xs[(xs > 256 - 105) & (xs < 256 + 105)]
        if len(central) < 30:
            continue
        if ls != 0:
            edge_x = central.max() if ls > 0 else central.min()
            seam_pts.append((int(edge_x - ls * 14), y))
        else:
            edge_x = central.max() if fx > 0 else central.min()
            seam_pts.append((int(edge_x - fx * 13), y))
    sgn = ls if ls != 0 else fx
    if len(seam_pts) > 3:
        panel = seam_pts + [(x + sgn * 17, y) for x, y in reversed(seam_pts)]
        dr.polygon(panel, fill=(122, 126, 153, 255))
        dr.line(seam_pts, fill=(28, 25, 31, 255), width=3)
        for i in range(1, len(seam_pts) - 1, 3):
            x, y = seam_pts[i]
            dr.line([(x, y), (x - sgn * 17, y + 15)], fill=(28, 25, 31, 255), width=2)
            dr.line([(x, y), (x - sgn * 10, y - 13)], fill=(171, 168, 180, 255), width=2)
    # forearm tear on character-left arm (clutched position approx)
    arm_cx = 256 + (ls * 62 if ls != 0 else fx * 10)
    arm_cy = 372
    tear = [(arm_cx - 17, arm_cy - 16), (arm_cx + 14, arm_cy - 32),
            (arm_cx + 19, arm_cy + 26), (arm_cx + 3, arm_cy + 56),
            (arm_cx - 18, arm_cy + 38)]
    dr.polygon(tear, fill=(122, 126, 153, 255))
    dr.polygon([(arm_cx - 6, arm_cy - 6), (arm_cx + 8, arm_cy - 14),
                (arm_cx + 10, arm_cy + 18), (arm_cx - 2, arm_cy + 38)],
               fill=(189, 184, 193, 255))
    dr.line([(arm_cx - 10, arm_cy - 12), (arm_cx + 2, arm_cy + 12),
             (arm_cx - 6, arm_cy + 40)], fill=(28, 25, 31, 255), width=3)
    dr.ellipse([arm_cx - 5, arm_cy + 46, arm_cx + 5, arm_cy + 56],
               fill=(196, 144, 62, 255))
    body = np.array(im)
    keep = layers["body"][..., 3] > 0
    body[~keep] = 0
    layers["body"] = snap(body)
    # impact effect: crimson/white ticks radiating from chassis seam,
    # attached to silhouette (not floating), fades f0->f2, gone f3
    eff = np.zeros_like(body)
    if f <= 2 and len(seam_pts) > 3:
        im2 = Image.fromarray(eff); dr2 = ImageDraw.Draw(im2)
        cxp, cyp = seam_pts[len(seam_pts) // 3]
        ln = [54, 40, 22][f]
        for ang, col, wd in [(-0.9, (226, 232, 238), 5), (-0.35, (196, 36, 52), 6),
                             (0.25, (226, 232, 238), 5), (0.85, (196, 36, 52), 5),
                             (-1.5, (196, 36, 52), 4), (1.45, (226, 232, 238), 4)]:
            x1 = cxp + sgn * math.cos(ang) * ln
            y1 = cyp + math.sin(ang) * ln
            dr2.line([(cxp, cyp), (x1, y1)], fill=col + (255,), width=wd)
        eff = np.array(im2)
    layers["effects"] = snap(eff)
    return layers

# ---------- far-leg synthesis for side/diag walk ----------
def add_far_leg(body, d, f):
    if d in ("s", "n"):
        return body
    fx, fy = FACE[d]
    ph = 2 * math.pi * f / 8
    s = math.sin(ph)
    if abs(s) < 0.25:
        return body
    # copy lower-leg/boot region, shift opposite stride, darken, paste
    # only where body is transparent (behind main leg)
    src = np.zeros_like(body)
    region = (YY > 585) & (np.abs(XX - 256) < 80) & ((XX - 256) * fx < 6) & (body[..., 3] > 0)
    src[region] = body[region]
    dx_off = int(round(-48 * fx * s))
    dy_off = int(round(-20 * abs(s)))
    far = shift(src, dx_off, dy_off).astype(int)
    m = far[..., 3] > 0
    far[m, :3] = (far[m, :3] * 0.62).astype(int)
    far = snap(np.clip(far, 0, 255).astype(np.uint8))
    out = body.copy()
    paste = (far[..., 3] > 0) & (out[..., 3] == 0) & (YY > 565)
    out[paste] = far[paste]
    return out

STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
stats = {}

def emit(state, d, f, layers):
    layers = {k: snap(v) for k, v in layers.items()}
    comp = composite(layers)
    base = f"elyra_{state}_{d}_f{f}"
    save(comp, os.path.join(ROOT, state, d, base + "_512x768.png"))
    cell_layers = {k: cell_of(v) for k, v in layers.items()}
    save(composite_cell(cell_layers),
         os.path.join(ROOT, state, d, base + "_256x384.png"))
    for k in MC_ORDER:
        save(layers[k], os.path.join(ROOT, state, d, "layers",
                                     f"{base}_{k}_512x768.png"))
        save(cell_layers[k], os.path.join(ROOT, state, d, "layers",
                                          f"{base}_{k}_256x384.png"))
    op = comp[..., 3] > 0
    ys, xs = np.where(op)
    return {"bbox": [int(xs.min()), int(ys.min()), int(xs.max() + 1), int(ys.max() + 1)],
            "layer_px": {k: int((layers[k][..., 3] > 0).sum()) for k in MC_ORDER}}

def build_dir(d):
    layers0 = base_layers(d)
    if d in DIAG:
        layers0 = diagonalize(layers0, d)
    comp0 = composite(layers0)
    head_cx, hair_top = head_anchor(comp0)
    out_stats = {}
    for state, nf in STATES.items():
        for f in range(nf):
            if state == "death":
                layers = death_layers(layers0, d, f, head_cx, hair_top)
            else:
                dx, dy, se, ske, halo_dy, halo_tilt, halo_dim = \
                    pose_fields(d, state, f)
                layers = {}
                for k in ("body", "core"):
                    layers[k] = warp(layers0[k], dx + ske, dy)
                layers["scarf"] = warp(layers0["scarf"], dx + se, dy)
                head_dy = float(np.median(dy[90:150, 220:292]))
                head_dx = float(np.median(dx[90:150, 220:292]))
                # per-dir/frame halo anchor (no identical halo files)
                layers["halo"] = halo_layer(
                    head_cx + head_dx,
                    max(38.0, hair_top + 7 + head_dy + halo_dy),
                    tilt_deg=halo_tilt, dim=halo_dim)
                layers["weapon"] = np.zeros_like(layers["body"])
                layers["effects"] = np.zeros_like(layers["body"])
                if state == "walk":
                    layers["body"] = add_far_leg(layers["body"], d, f)
                if state == "hurt":
                    layers = hurt_chassis(layers, d, f)
            # planted feet / grounded bottom = FEET
            comp = composite(layers); op = comp[..., 3] > 0
            bottom = int(np.where(op)[0].max() + 1)
            if bottom != FEET:
                layers = {k: shift(v, 0, FEET - bottom) for k, v in layers.items()}
            # idle/walk feet centre recentre (design anchor)
            if state in ("idle", "walk"):
                comp = composite(layers); op = comp[..., 3] > 0
                ys, xs = np.where(op & (YY > FEET - 64))
                if len(xs):
                    shiftx = int(round(256 - xs.mean()))
                    shiftx = int(np.clip(shiftx, -26, 26))
                    if shiftx:
                        layers = {k: shift(v, shiftx, 0) for k, v in layers.items()}
            # clean toggle: speckle out, small holes filled, fragments bridged
            layers["body"] = clean_layer(layers["body"], min_comp=330)
            layers["scarf"] = clean_layer(layers["scarf"], min_comp=330)
            layers["core"] = clean_layer(layers["core"], min_comp=45)
            layers["effects"] = clean_layer(layers["effects"], min_comp=60)
            layers["body"] = bridge_fragments(layers["body"], (42, 39, 50))
            layers["scarf"] = bridge_fragments(layers["scarf"], (66, 34, 102))
            # body carries no purple-class / blue-core-class pixels
            lay = layers["body"].astype(int)
            br, bg, bb = lay[..., 0], lay[..., 1], lay[..., 2]
            bad = (lay[..., 3] > 0) & (((bb > br + 10) & (br > bg) & (bb > bg + 30) & (br > 50))
                                       | ((bb > 100) & (bb > br + 40) & (bb > bg + 25) & (br <= bg + 10)))
            lay[bad] = (50, 46, 52, 255)
            layers["body"] = snap(np.clip(lay, 0, 255).astype(np.uint8))
            # core empty front/side (blue spine back only)
            if d not in BACK:
                layers["core"] = np.zeros_like(layers["core"])
            out_stats[f"elyra_{state}_{d}_f{f}"] = emit(state, d, f, layers)
    print(d, "done", flush=True)
    return d, out_stats

if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as pool:
        results = pool.map(build_dir, DIRS)
    merged = {"frames": {}}
    for d, st in results:
        merged["frames"].update(st)
    json.dump(merged, open(os.path.join(ROOT, "build_stats.json"), "w"), indent=1)
    print("frames", len(merged["frames"]))
