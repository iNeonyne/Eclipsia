#!/usr/bin/env python3
"""Elyra cycle30 lane B CANDIDATE: attack 8-dir + portraits, base =
cycle29-A idle f0 layers + cycle29-B attack identity ONLY. Cycle30 fixes:
(1) grip fingers/thumb readable contrast (light glove fingers, dark
separation creases, pale rims, opposed thumb over finger bases, grip
visible in finger gaps); (2) slash arcs ATTACHED to blade tip path
(crescent hugging cutting edge, extending past tip in sweep direction,
no detached head/halo horn fragments); (3) attack back panel LONG
matching idle (back/side hem ~660, centre split, folds, gold hem);
(4) scarf cloth true layer (wrap kept, tail re-authored as tapered
folded cloth with S-curve lag, ONE connected component in scarf layer,
purple nowhere else, no body ghost); (5) portraits distinct expressions
+ arms/torso repaint (hair/face identity from cycle29-A sprite);
(6) attack timing no strobe (min 150ms). Shared palette byte-identical,
6 layers, recomposite exact master+cell, validator mc-ready, GIFs.
Pixel Snapper NOT used. Candidate only; Neonyne look verdict NOT RUN.
Writes only this folder.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
EV = os.path.dirname(ROOT)
A28 = os.path.join(EV, "elyra-cycle29-a")  # cycle29-A idle = identity base
B28 = os.path.join(EV, "elyra-cycle29-b")  # cycle29-B = before/after only
A27 = A28
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}; FRONT = {"s", "se", "sw"}
FACING = {"s": (0, 1), "se": (.707, .707), "e": (1, 0), "ne": (.707, -.707),
          "n": (0, -1), "nw": (-.707, -.707), "w": (-1, 0), "sw": (-.707, .707)}
NEAR = {"s": 1, "se": 1, "sw": 1, "e": 1, "w": 0, "n": 1, "ne": 1, "nw": 0}
TORSO = {"s": (258, 62, 52, 78), "se": (285, 58, 50, 80), "e": (262, 38, 32, 55),
         "ne": (295, 55, 48, 82), "n": (258, 60, 50, 80), "nw": (238, 58, 50, 82),
         "w": (250, 38, 32, 55), "sw": (228, 58, 50, 80)}
PANEL_CX = {"s": 258, "se": 285, "e": 262, "ne": 282, "n": 258, "nw": 244, "w": 250, "sw": 228}
# cycle28-A idle arm anchors (same anchors, smooth arms) [side0, side1] (shoulder, elbow, hand)
ARMS_IDLE = {
 "s":  [((198,198),(182,308),(178,412)), ((318,198),(334,308),(338,412))],
 "se": [((232,198),(212,312),(205,416)), ((340,202),(358,316),(365,420))],
 "e":  [((244,196),(238,314),(236,424)), ((262,202),(255,322),(252,432))],
 "ne": [((228,205),(218,322),(215,426)), ((348,202),(362,322),(368,430))],
 "n":  [((205,202),(192,316),(188,420)), ((315,202),(328,316),(332,420))],
 "nw": [((180,206),(168,326),(165,430)), ((292,202),(305,322),(310,426))],
 "w":  [((250,202),(257,322),(260,432)), ((268,196),(274,314),(276,424))],
 "sw": [((172,202),(155,316),(150,420)), ((282,198),(298,312),(305,416))],
}
W, H = 512, 768
YY, XX = np.mgrid[0:H, 0:W]
BLADE_LEN = 118  # larger crystal dagger (cycle28)

_pal = json.load(open(os.path.join(A28, "palette_cycle21.json")))
PAL = np.array(_pal["colours_rgb"], dtype=np.int32)
assert len(PAL) == 128
import shutil as _sh
_sh.copyfile(os.path.join(A28, "palette_cycle21.json"),  # shared palette
             os.path.join(ROOT, "palette_cycle21.json"))  # byte-identical shared palette
TREE = cKDTree(PAL.astype(float)); PALSET = set(map(tuple, PAL.tolist()))

def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any():
        out[:] = 0; return out
    packed = (a[..., 0].astype(np.int32) << 16) | (a[..., 1].astype(np.int32) << 8) | a[..., 2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], 1)
    _, idx = TREE.query(rgb.astype(float))
    out[op, :3] = PAL[idx[inv]].astype(np.uint8); out[op, 3] = 255; out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[..., 3] < 128] = 0; a[a[..., 3] >= 128, 3] = 255; return a

def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)

def cell(a):
    f = a.astype(np.float32).reshape(384, 2, 256, 2, 4); al = f[..., 3]
    w = al.sum(axis=(1, 3))
    rgb = (f[..., :3] * al[..., None]).sum(axis=(1, 3)) / np.maximum(w, 1)[..., None]
    c = np.zeros((384, 256, 4), np.uint8)
    c[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    c[..., 3] = np.where(w / 4 >= 128, 255, 0).astype(np.uint8)
    return snap(c)

def purple_mask(a):
    r, g, b = (a[..., i].astype(int) for i in range(3))
    return (a[..., 3] > 0) & (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)

def col(rgb):
    _, i = TREE.query(np.array(rgb, float))
    return tuple(int(v) for v in PAL[i]) + (255,)
# cycle28-A painted colours (shared with A by construction)
SKIN = col((253,226,202)); SKIN_SH = col((250,219,192)); SKIN_DK = col((215,167,133))
SKIN_EDGE = col((180,138,104))
BOOT = col((34,30,42)); BOOT_SH = col((70,62,80)); BOOT_HI = col((104,94,116)); BOOT_DK = col((16,15,20))
GOLD = col((190,142,66)); GOLD_DK = col((128,94,44)); OUTLINE = col((8,8,9))
GLOVE = col((24,22,28)); DRESS = col((34,31,42)); DRESS_SH = col((23,21,29)); DRESS_HI = col((52,48,62))
PURPLE = col((84,50,118)); PURPLE_DK = col((52,32,80))
BLADE_HI = col((245,250,255)); BLADE = col((234,227,225)); BLADE_SH = col((171,168,180)); BLADE_DK = col((122,126,153))
ARC = col((245,250,255)); ARC_SH = col((202,202,211))

checks = {"attack": {}, "portraits": {}, "failures": []}
def fail(m): checks["failures"].append(m)

# ---------------- small geometry helpers (A style) ----------------
def seg_poly(dr, p1, p2, w1, w2, fill):
    dx, dy = p2[0]-p1[0], p2[1]-p1[1]; L = max(1.0, math.hypot(dx, dy))
    px, py = -dy/L, dx/L
    dr.polygon([(p1[0]+px*w1/2, p1[1]+py*w1/2), (p1[0]-px*w1/2, p1[1]-py*w1/2),
                (p2[0]-px*w2/2, p2[1]-py*w2/2), (p2[0]+px*w2/2, p2[1]+py*w2/2)], fill=fill)
def lerp(p1, p2, t): return (p1[0]+(p2[0]-p1[0])*t, p1[1]+(p2[1]-p1[1])*t)
def limb(dr, p1, p2, w1, w2, fill, hi=None):
    seg_poly(dr, p1, p2, w1+5, w2+5, OUTLINE)
    seg_poly(dr, p1, p2, w1, w2, fill)
    if hi: seg_poly(dr, lerp(p1, p2, 0.06), lerp(p1, p2, 0.94), w1*0.38, w2*0.38, hi)
def _unit(v):
    L = max(1e-6, math.hypot(v[0], v[1])); return np.array([v[0]/L, v[1]/L])
def _add(p, v, k=1.0): return (p[0]+v[0]*k, p[1]+v[1]*k)
def joint_angle(a, b, c):
    v1 = _unit((a[0]-b[0], a[1]-b[1])); v2 = _unit((c[0]-b[0], c[1]-b[1]))
    return round(math.degrees(math.acos(max(-1, min(1, float(v1 @ v2))))), 1)

# ---------------- A painted leg / smooth ribbon arm (cycle28-A) ----------------
def paint_leg(body, hip, knee, ankle, sole, toe_dir, state, dark=False, scale=1.0, boot_frac=0.30):
    """Cycle27-A boot mass; shin plate/highlight offset along the LEG
    perpendicular and clipped to the leg silhouette (cycle28: no detached
    blue highlight rod outside the leg)."""
    leg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(leg)
    boot_fill = BOOT_DK if dark else BOOT
    plate = BOOT if dark else BOOT_SH
    skin = SKIN_SH if dark else SKIN
    s = scale
    boot_top = lerp(hip, knee, boot_frac)
    limb(dr, hip, lerp(hip, knee, boot_frac+0.14), 62*s, 52*s, skin, SKIN if not dark else SKIN_SH)
    # thigh shading strokes
    u_th = _unit((knee[0]-hip[0], knee[1]-hip[1])); p_th = (-u_th[1], u_th[0])
    seg_poly(dr, _add(lerp(hip, knee, 0.05), p_th, 14*s), _add(lerp(hip, knee, boot_frac+0.08), p_th, 11*s), 9*s, 7*s, SKIN_DK if not dark else SKIN_EDGE)
    limb(dr, boot_top, knee, 58*s, 52*s, boot_fill, plate)
    limb(dr, knee, ankle, 52*s, 38*s, boot_fill, plate)
    u_sh = _unit((ankle[0]-knee[0], ankle[1]-knee[1])); p_sh = (-u_sh[1], u_sh[0])
    if p_sh[0]*(1 if toe_dir >= 0 else -1) < 0: p_sh = (-p_sh[0], -p_sh[1])
    seg_poly(dr, _add(_add(knee, u_sh, 16), p_sh, 9*s), _add(_add(ankle, u_sh, -14), p_sh, 6*s), 18*s, 12*s, plate)
    seg_poly(dr, _add(_add(boot_top, u_sh, 8), p_sh, -7*s), _add(_add(ankle, u_sh, -12), p_sh, -5*s), 5*s, 4*s,
             BOOT_HI if not dark else BOOT_SH)
    for t, off in ((0.3, -12), (0.55, 10), (0.8, -9)):
        a = _add(lerp(knee, ankle, t), p_sh, off*s)
        dr.line([a, _add(a, u_sh, 22*s)], fill=plate, width=2)
    seg_poly(dr, lerp(hip, knee, boot_frac-0.02), lerp(hip, knee, boot_frac+0.06), 60*s, 58*s, GOLD_DK)
    seg_poly(dr, lerp(hip, knee, boot_frac+0.005), lerp(hip, knee, boot_frac+0.04), 60*s, 59*s, GOLD)
    kx, ky = knee; kw, kh = 20*s, 26*s
    dr.polygon([(kx, ky-kh), (kx+kw, ky), (kx, ky+kh), (kx-kw, ky)], fill=plate, outline=GOLD, width=3)
    dr.polygon([(kx, ky-13*s), (kx+10*s, ky), (kx, ky+13*s), (kx-10*s, ky)], fill=GOLD_DK)
    for t in (0.36, 0.64):
        c = lerp(knee, ankle, t); wdt = (52+(38-52)*t)*s/2
        dr.line([(c[0]-wdt+3, c[1]-8), (c[0], c[1]+6), (c[0]+wdt-3, c[1]-8)], fill=GOLD_DK, width=4)
    td = toe_dir if abs(toe_dir) > 0.05 else 0.35
    flen = (54 if abs(td) > 0.7 else 40)*s
    heel_x = ankle[0]-td*17*s; toe_x = ankle[0]+td*flen
    if state == "contact": heel_y, toe_y = sole, sole-17
    elif state == "heel": heel_y, toe_y = sole-28, sole
    elif state == "toe": heel_y, toe_y = sole-54, sole  # trailing toe GROUNDED at sole
    else: heel_y, toe_y = sole, sole-3
    dr.polygon([(ankle[0]-16*s, ankle[1]-10), (ankle[0]+16*s, ankle[1]-10),
                (toe_x, toe_y-11*s), (toe_x, toe_y), (heel_x, heel_y),
                (heel_x, heel_y-15*s)], fill=boot_fill, outline=OUTLINE, width=2)
    dr.line([(heel_x, heel_y-3), (toe_x, toe_y-3)], fill=GOLD_DK, width=4)
    seg_poly(dr, (ankle[0], ankle[1]-15), (ankle[0], ankle[1]-5), 34*s, 33*s, GOLD_DK)
    # clip EVERYTHING to the leg silhouette eroded by 1px at the highlight:
    # repaint silhouette mask from limb capsules, drop pixels outside it
    mask_im = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask_im)
    seg_poly(md, hip, knee, 66*s, 56*s, 255); seg_poly(md, knee, ankle, 56*s, 42*s, 255)
    md.polygon([(ankle[0]-18*s, ankle[1]-12), (ankle[0]+18*s, ankle[1]-12),
                (toe_x, toe_y-13*s), (toe_x, toe_y+2), (heel_x, heel_y+2),
                (heel_x, heel_y-17*s)], fill=255)
    md.ellipse([kx-kw-3, ky-kh-3, kx+kw+3, ky+kh+3], fill=255)
    la = np.array(leg); la[np.array(mask_im) == 0] = 0
    out = body.copy(); m = la[..., 3] > 0; out[m] = la[m]
    return out

def _ribbon(dr, pts, widths, fill):
    """Smooth tapered ribbon through joints (cycle28-A: no ball joints)."""
    samples = []
    for i in range(len(pts)-1):
        for j in range(10):
            t = j/10; tt = t*t*(3-2*t)
            samples.append((lerp(pts[i], pts[i+1], t),
                            widths[i]+(widths[i+1]-widths[i])*tt))
    samples.append((pts[-1], widths[-1]))
    left, right = [], []
    for i, (pt, w) in enumerate(samples):
        q = samples[min(i+1, len(samples)-1)][0]; r = samples[max(i-1, 0)][0]
        u = _unit((q[0]-r[0], q[1]-r[1])); perp = (-u[1], u[0])
        left.append(_add(pt, perp, -w/2)); right.append(_add(pt, perp, w/2))
    dr.polygon(left+right[::-1], fill=fill)

def paint_grip_hand(dr, fist, blade_dir, side_sign, dark=False):
    """WRAPPED grip, READABLE contrast (cycle30): light grey-violet glove
    fingers (far lighter than dark grip/dress) each with dark outline +
    separation crease + pale top rim, gaps between fingers show the grip,
    opposed thumb lighter still locking diagonally over finger bases with
    pale edge. Body layer; weapon erased only under painted hand pixels."""
    base = col((96, 86, 110)) if not dark else col((74, 66, 88))
    hi = col((168, 156, 180)) if not dark else col((128, 118, 142))
    rim = col((226, 218, 232)) if not dark else col((186, 176, 198))
    thumb_c = col((122, 110, 138)) if not dark else col((96, 86, 112))
    F = np.array(fist, float); U = _unit(blade_dir); V = np.array([-U[1], U[0]])
    if V[0]*side_sign < 0: V = -V
    P = lambda v: tuple(v)
    heel = F - U*14
    # palm heel only on knuckle side, so finger gaps reveal the grip
    palm = [heel-U*12-V*14, heel+U*10-V*15, F+U*16-V*11, F+U*14-V*2,
            heel+U*2-V*1, heel-U*14-V*4]
    dr.polygon([P(q) for q in palm], fill=col((52, 46, 64)) if not dark else BOOT_DK,
               outline=OUTLINE, width=2)
    # 4 fingers wrapping across grip, spaced with dark separation gaps
    for t, ln in [(14.5, 38), (5.0, 42), (-4.5, 39), (-14.0, 31)]:
        c = F + U*t
        p0 = c - V*ln*0.52 - U*3
        p1 = c - V*ln*0.10
        p2 = c + V*ln*0.28 + U*5
        p3 = c + V*ln*0.46 + U*11
        _ribbon(dr, [P(p0), P(p1), P(p2), P(p3)], [12.5, 11.5, 10, 6], OUTLINE)
        _ribbon(dr, [P(p0), P(p1), P(p2), P(p3)], [10, 9, 7.5, 4], base)
        _ribbon(dr, [P(p0-U*2.6), P(p1-U*2.6), P(p2-U*2.2)], [4.2, 4.2, 3], hi)
        _ribbon(dr, [P(p0-U*4.2), P(p1-U*4.2)], [1.8, 1.8], rim)
        for q in (p1, p2):
            dr.line([P(q-U*4.2), P(q+U*4.2)], fill=OUTLINE, width=2)
    for t in (9.75, 0.25, -9.25):    # dark separation creases in the gaps
        c = F + U*t
        dr.line([P(c-V*16), P(c+V*10+U*4)], fill=OUTLINE, width=3)
    # thumb opposed, lighter, locks over finger bases, pale leading edge
    tpath = [F-U*21-V*12, F-U*12-V*16, F-U*1-V*15, F+U*9-V*11, F+U*16-V*4]
    _ribbon(dr, [P(q) for q in tpath], [12.5, 12, 10.5, 8.5, 5.5], OUTLINE)
    _ribbon(dr, [P(q) for q in tpath], [10, 9.5, 8, 6.5, 3.5], thumb_c)
    _ribbon(dr, [P(q-U*2.8) for q in tpath[1:4]], [4.2, 4.2, 3], hi)
    _ribbon(dr, [P(q-U*4.6) for q in tpath[1:3]], [1.8, 1.8], rim)
    dr.line([P(F-U*7-V*18), P(F+U*2-V*13)], fill=OUTLINE, width=2)

def paint_arm(body, shoulder, elbow, fist, blade_dir, side_sign, dark=False):
    """Cycle28-A smooth arm: ONE tapered ribbon silhouette shoulder->
    elbow->wrist (soft deltoid, no ball joint, skin elbow crease only),
    glove forearm, thin gold cuff/wrist lines, wrapped grip hand."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    skin = SKIN_SH if dark else SKIN
    skin_hi = col((252, 238, 220)) if not dark else SKIN
    skin_sh = SKIN_DK if dark else col((226, 184, 150))
    glove = BOOT_DK if dark else GLOVE
    glove_hi = DRESS_SH if dark else DRESS_HI
    gold = GOLD_DK if dark else GOLD
    u1 = _unit((elbow[0]-shoulder[0], elbow[1]-shoulder[1])); perp1 = (-u1[1], u1[0])
    u2 = _unit((fist[0]-elbow[0], fist[1]-elbow[1])); perp2 = (-u2[1], u2[0])
    wrist = _add(fist, u2, -24)
    _ribbon(dr, [shoulder, elbow, wrist], [37, 23, 20], OUTLINE)
    _ribbon(dr, [shoulder, lerp(shoulder, elbow, 0.4), elbow], [34, 29, 20], skin)
    dr.ellipse([shoulder[0]-16, shoulder[1]-15, shoulder[0]+16, shoulder[1]+17], fill=skin)
    dr.ellipse([shoulder[0]-11, shoulder[1]-12, shoulder[0]+3, shoulder[1]+2], fill=skin_hi)
    _ribbon(dr, [_add(lerp(shoulder, elbow, 0.1), perp1, -7),
                 _add(lerp(shoulder, elbow, 0.9), perp1, -3)], [7, 4], skin_hi)
    _ribbon(dr, [_add(lerp(shoulder, elbow, 0.08), perp1, 9),
                 _add(lerp(shoulder, elbow, 0.94), perp1, 5)], [8, 5], skin_sh)
    dr.arc([elbow[0]-8, elbow[1]-8, elbow[0]+8, elbow[1]+8],
           start=20, end=160, fill=skin_sh, width=3)   # crease only, no knob
    cuff = _add(elbow, u2, 13)
    _ribbon(dr, [cuff, lerp(cuff, wrist, 0.5), wrist], [28, 24, 17], glove)
    _ribbon(dr, [_add(lerp(cuff, wrist, 0.08), perp2, -6),
                 _add(lerp(cuff, wrist, 0.92), perp2, -3)], [6, 4], glove_hi)
    _ribbon(dr, [_add(lerp(cuff, wrist, 0.06), perp2, 8),
                 _add(lerp(cuff, wrist, 0.94), perp2, 4)], [7, 4], BOOT_DK)
    seg_poly(dr, _add(elbow, u2, 10), _add(elbow, u2, 14), 29, 28, gold)
    seg_poly(dr, _add(wrist, u2, -4), _add(wrist, u2, -1), 18, 17, gold)
    paint_grip_hand(dr, fist, blade_dir, side_sign, dark=dark)
    return np.array(im)

# ---------------- straight crystal dagger (weapon layer only) ----------------
CRACK = col((202, 226, 238)); CRACK_HI = col((245, 250, 255))  # pale white crystal glow (not blue-core cyan)
def dagger_cracks(fist, direction):
    """Branching crack polylines in blade-local coords -> screen pts."""
    U = _unit(direction); V = np.array([-U[1], U[0]]); F = np.array(fist, float)
    guard = F + U*22
    local = [[(14, 3), (34, 1), (52, 4), (74, 0), (96, 2)],
             [(34, 1), (46, -6), (60, -8)],
             [(52, 4), (63, 9), (78, 9)],
             [(74, 0), (86, -5), (98, -4)],
             [(22, -4), (40, -3), (58, -6)]]
    return [[tuple(guard + U*a + V*b) for a, b in line] for line in local]

def draw_dagger(dr, fist, direction):
    """LARGER straight crystal dagger (118px blade, 27px base width):
    multi-facet blade (spine/centre/edge/inner shard planes), branching
    cracks, crystal guard bar, faceted pommel, all on one axis thru fist."""
    U = _unit(direction); V = np.array([-U[1], U[0]])
    F = np.array(fist, float)
    guard = F + U*22; tip = guard + U*BLADE_LEN; pom = F - U*40
    P = lambda v: tuple(v)
    dr.line([P(F-U*30), P(guard)], fill=OUTLINE, width=15)
    dr.line([P(F-U*30), P(guard)], fill=BOOT, width=11)
    for t in (-24, -16, -8, 0):
        c = F + U*t
        dr.line([P(c+V*6), P(c-V*6)], fill=BOOT_HI, width=2)
        dr.line([P(c+V*6-U*3), P(c-V*6+U*3)], fill=GOLD_DK, width=2)
    # faceted pommel crystal on axis
    dr.polygon([P(F-U*28+V*8), P(pom+V*3), P(F-U*50), P(pom-V*4), P(F-U*28-V*8)],
               fill=BLADE_SH, outline=OUTLINE, width=2)
    dr.polygon([P(F-U*28+V*8), P(pom+V*3), P(F-U*50), P(F-U*34)], fill=BLADE_HI)
    dr.line([P(F-U*30), P(F-U*48)], fill=CRACK_HI, width=2)
    # blade facets
    sp0, sp1 = guard+V*13.5, guard+U*(BLADE_LEN*0.80)+V*4.5
    ed0, ed1 = guard-V*13.5, guard+U*(BLADE_LEN*0.80)-V*4.5
    r0 = guard+V*1.5; r1 = guard+U*(BLADE_LEN*0.80)+V*0.5
    dr.polygon([P(sp0), P(sp1), P(tip), P(ed1), P(ed0)], fill=BLADE)
    dr.polygon([P(sp0), P(sp1), P(tip), P(r1), P(r0)], fill=BLADE_HI)          # spine facet
    dr.polygon([P(r0), P(r1), P(tip), P(ed1), P(ed0)], fill=BLADE_SH)          # edge facet
    dr.polygon([P(guard+U*10-V*9), P(guard+U*BLADE_LEN*0.58-V*3.5),
                P(guard+U*BLADE_LEN*0.34+V*0.5), P(guard+U*5-V*2)], fill=BLADE_DK)  # inner shard
    dr.polygon([P(guard+U*16+V*10), P(guard+U*BLADE_LEN*0.52+V*4),
                P(guard+U*BLADE_LEN*0.30+V*2), P(guard+U*8+V*4)], fill=CRACK_HI)     # bright facet
    dr.polygon([P(guard+U*BLADE_LEN*0.62-V*3), P(tip-U*14), P(guard+U*BLADE_LEN*0.80-V*4.5)],
               fill=BLADE_DK)                                                        # tip facet
    # facet seams
    for a, b in [(sp0, sp1), (ed0, ed1)]:
        dr.line([P(a), P(b), P(tip)], fill=OUTLINE, width=2, joint="curve")
    dr.line([P(r0), P(r1), P(tip-U*3)], fill=CRACK_HI, width=3, joint="curve")
    dr.line([P(guard+U*6+V*8), P(guard+U*BLADE_LEN*0.66+V*2.5)], fill=BLADE_SH, width=2)
    dr.line([P(guard+U*6-V*8), P(guard+U*BLADE_LEN*0.66-V*2.5)], fill=BLADE_DK, width=2)
    # branching cracks (dark core + pale line; glow added in effects)
    for line in dagger_cracks(fist, direction):
        dr.line(line, fill=BLADE_DK, width=3, joint="curve")
        dr.line(line, fill=CRACK, width=2, joint="curve")
    # crystal guard bar + gold collar
    dr.line([P(guard-U*4+V*21), P(guard-U*4-V*21)], fill=BLADE_SH, width=9)
    dr.line([P(guard-U*4+V*21), P(guard-U*4-V*21)], fill=OUTLINE, width=2)
    dr.line([P(guard-U*4+V*21), P(guard-U*7+V*16)], fill=BLADE_HI, width=4)
    dr.line([P(guard-U*4-V*21), P(guard-U*7-V*16)], fill=BLADE_HI, width=4)
    dr.line([P(guard-U*9+V*13), P(guard-U*9-V*13)], fill=GOLD, width=5)
    dr.line([P(guard-U*9+V*13), P(guard-U*9-V*13)], fill=GOLD_DK, width=2)
    return tip, guard, pom

def draw_crack_glow(dr, fist, direction):
    """Effects layer: soft glow halo along cracks + blade edge (pale cyan,
    snapped to palette; never over the fist - caller masks hand)."""
    U = _unit(direction); V = np.array([-U[1], U[0]]); F = np.array(fist, float)
    guard = F + U*22; tip = guard + U*BLADE_LEN
    for line in dagger_cracks(fist, direction):
        dr.line(line, fill=CRACK, width=6, joint="curve")
        dr.line(line, fill=CRACK_HI, width=2, joint="curve")
    dr.line([tuple(guard+V*14), tuple(guard+U*BLADE_LEN*0.8+V*5), tuple(tip)],
            fill=CRACK, width=3, joint="curve")
    dr.line([tuple(guard-V*14), tuple(guard+U*BLADE_LEN*0.8-V*5), tuple(tip)],
            fill=CRACK, width=3, joint="curve")
    for t in (0.25, 0.5, 0.75):   # glow motes along blade
        c = guard + U*(BLADE_LEN*t)
        dr.ellipse([c[0]-3, c[1]-3, c[0]+3, c[1]+3], fill=CRACK_HI)

def draw_slash_arc(dr, fist, blade_dir, side_sign):
    """ATTACHED slash arc (cycle30, effects): tapered crescent hugging the
    blade cutting edge from guard, through the tip, extending past the tip
    curving in the sweep (downward) direction -- the blade-tip path itself.
    Endpoint touches the tip (no detached crescent, no head/halo horns:
    caller also masks head+halo zone and verifies attachment distance)."""
    F = np.array(fist, float); U = _unit(blade_dir)
    V = np.array([-U[1], U[0]])
    if V[1] < 0: V = -V            # sweep side = downward follow-through
    guard = F + U*22; tip = guard + U*BLADE_LEN
    for off, ext, w0, colour in [(22, 42, 15, ARC_SH)]:  # single crescent, no fork
        p0 = guard + V*off*0.7
        p1 = lerp(tuple(guard), tuple(tip), 0.55); p1 = np.array(p1) + V*off
        p2 = tip + V*(off*0.85)
        p3 = tip + U*ext*0.55 + V*(off+ext*0.62)
        p3 = np.clip(p3, [14, 14], [W-14, H-14])
        pts = []
        for i in range(29):        # quadratic-ish bezier p0-p1/p2-p3
            t = i/28
            a = (1-t)**2*p0 + 2*(1-t)*t*p1 + t*t*p2 if t < 0.62 else None
            if a is None:
                u = (t-0.62)/0.38
                a = (1-u)**2*p2 + 2*(1-u)*u*(tip+V*(off+16)) + u*u*p3
            pts.append(tuple(a))
        for i in range(len(pts)-1):
            t = i/(len(pts)-2)
            seg_poly(dr, pts[i], pts[i+1], w0*(1-t*0.82)+1.5,
                     w0*(1-(i+1)/(len(pts)-2)*0.82)+1.5, colour)
    # tip contact point: arc meets blade tip exactly (attachment proof)
    dr.ellipse([tip[0]-5, tip[1]-5, tip[0]+5, tip[1]+5], fill=ARC)

# ---------------- pose warp (lean / crouch / striker shift) ----------------
# frame: crouch, lean_fwd, striker_shift(lateral, sign applied), expand
FRAME_POSE = [(4, 4, 0, 0.0), (20, -14, -8, -0.055), (38, 34, 22, 0.035),
              (38, 34, -22, 0.035), (12, 14, 0, 0.02), (6, 6, 4, 0.0)]
# TORSO ROTATION per frame (deg, shoulder-line tilt / head swing):
# ready 0 -> coil wound -10 (yaw foreshorten -5.5%) -> slash R +14 ->
# slash L -14 (rotation reverses through) -> cross +6 -> recover 0.
TORSO_ROT = [0.0, -10.0, 14.0, -14.0, 6.0, 0.0]
def disp(x, y, d, f, layer="body"):
    F = np.array(FACING[d], float)
    crouch, lean, shift, expand = FRAME_POSE[f]
    x = np.asarray(x, float); y = np.asarray(y, float)
    w = np.clip((520-y)/300, 0, 1); w = w*w*(3-2*w)          # upper body weight
    foot_taper = np.clip((736-y)/220, 0, 1)
    cx = TORSO[d][0]
    dx = F[0]*lean*w + shift*abs(F[1])*w + (x-cx)*expand*w*(1 if F[1] > 0 else 0.4)
    dy = F[1]*lean*0.16*w + crouch*np.interp(y, [0, 260, 470, 620, 736], [1, 1, 0.82, 0.22, 0])
    # rigid-ish rotation of upper body about hip pivot (cx,470), falloff w:
    _th = math.radians(TORSO_ROT[f]) * (0.35+0.65*abs(F[1]))
    dx = dx - (y-470)*math.sin(_th)*0.48*w
    dy = dy + (x-cx)*math.sin(_th)*0.48*w
    if layer == "scarf":
        lagw = np.clip((y-280)/380, 0, 1)
        lag = {0: 4, 1: -20, 2: 34, 3: 34, 4: 12, 5: 2}[f]  # short scarf trails rotation
        dx = dx - F[0]*lag*lagw - shift*0.55*lagw
        dy = dy + abs(lag)*0.14*lagw
    if layer == "halo":
        _th = math.radians(TORSO_ROT[f]) * (0.35+0.65*abs(F[1]))
        dx = F[0]*lean*0.9 + shift*abs(F[1])*0.8 - (110-470)*math.sin(_th)*0.48
        dy = crouch*0.92 + F[1]*lean*0.12
    return dx, dy

def warp(a, d, f, layer="body"):
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    dx, dy = disp(xx, yy, d, f, layer)
    packed = a.view(np.int32)[..., 0]
    out = ndimage.map_coordinates(packed, [yy-dy, xx-dx], order=0, mode="constant", cval=0)
    return out.view(np.uint8).reshape(H, W, 4).copy()

def warp_pt(p, d, f):
    dx, dy = disp(np.array([p[0]], float), np.array([p[1]], float), d, f)
    return np.array([p[0]+dx[0], p[1]+dy[0]])

# ---------------- A base cleanup ----------------
def erase_arms(body, d):
    mask_im = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(mask_im)
    for sh, el, ha in ARMS_IDLE[d]:
        seg_poly(dr, sh, el, 58, 54, 255); seg_poly(dr, el, ha, 54, 58, 255)
        dr.ellipse([ha[0]-28, ha[1]-28, ha[0]+28, ha[1]+30], fill=255)
        dr.ellipse([sh[0]-24, sh[1]-24, sh[0]+24, sh[1]+26], fill=255)
    mask = np.array(mask_im) > 0
    out = body.copy(); erased = mask & (out[..., 3] > 0); out[mask] = 0
    cx, ht, hw, hh = TORSO[d]
    torso_im = Image.new("L", (W, H), 0); td = ImageDraw.Draw(torso_im)
    td.polygon([(cx-ht, 186), (cx+ht, 186), (cx+hw, 318), (cx+hh, 468),
                (cx-hh, 468), (cx-hw, 318)], fill=255)
    torso = np.array(torso_im) > 0
    fill = np.zeros((H, W, 4), np.uint8)
    shade = np.clip(1.0-np.abs(XX-cx)/max(hh, 1), 0, 1)
    base = np.array(DRESS[:3], float); hi = np.array(DRESS_HI[:3], float)
    fill[..., :3] = (base[None, None, :]*(1-shade[..., None]*0.5)
                     + hi[None, None, :]*(shade[..., None]*0.5)).astype(np.uint8)
    fill[..., 3] = 255
    restore = erased & torso
    out[restore] = fill[restore]
    im = Image.fromarray(out); dr = ImageDraw.Draw(im)
    for sh, el, ha in ARMS_IDLE[d]:
        if torso[int(sh[1]), int(sh[0])]:
            dr.ellipse([sh[0]-15, sh[1]-14, sh[0]+15, sh[1]+16], fill=SKIN_SH)
    return np.array(im)

def extract_panel(body, d):
    cx = PANEL_CX[d]
    rgb = body[..., :3].astype(int)
    dark = (body[..., 3] > 0) & (rgb.max(2) < 95)
    zone = (YY >= 458) & (YY <= 676)
    if d == "e": zone &= (XX <= 214) | (XX >= 282)
    elif d == "w": zone &= (XX >= 298) | (XX <= 230)
    elif d in BACK: zone &= (np.abs(XX-cx) >= 54) | ((np.abs(XX-cx) < 54) & (YY <= 560))
    else: zone &= np.abs(XX-cx) >= 54
    panel = np.zeros_like(body); m = dark & zone; panel[m] = body[m]
    return panel

def paste_panel_outer(body, panel, d, dx=0, lag=0):
    """Restore A skirt outer drapes over legs (idle length); centre stays
    open so the lunge legs read. Back centre panel handled separately."""
    cx = PANEL_CX[d]; out = body.copy()
    for y in range(H):
        if y < 492: continue
        row_dx = int(round(dx + lag*max(0, y-462)/212.0))
        src = panel[y]; m = src[..., 3] > 0
        if not m.any(): continue
        xs = np.where(m)[0]
        keep = (np.abs(xs-cx) > 78) & (y > 492 + (np.abs(xs-cx)-78)*0.55)
        if d in ("e", "w"): keep = np.abs(xs-cx) > 46
        xs = xs[keep]; tx = xs + row_dx
        ok = (tx >= 0) & (tx < W)
        out[y, tx[ok]] = src[xs[ok]]
    return out

LINING = col((46, 34, 58))
def _cloth_panel(dr, pts, fill, hi_side=1):
    dr.polygon(pts, fill=fill, outline=OUTLINE, width=2)
    cxm = sum(q[0] for q in pts)/len(pts)
    top_y = min(q[1] for q in pts); bot_y = max(q[1] for q in pts)
    for fx, colr, wd in ((-0.45, DRESS_HI, 3), (0.0, DRESS_SH, 5), (0.45, DRESS_HI, 2)):
        x_top = cxm + fx*52; x_bot = cxm + fx*20
        dr.line([(x_top, top_y+18), ((x_top+x_bot)/2+hi_side*5, (top_y+bot_y)/2),
                 (x_bot, bot_y-30)], fill=colr, width=wd)
    for i in range(5):
        y = top_y + 44 + i*max(8, (bot_y-top_y-100)//5)
        dr.line([(cxm-20+(i % 3)*10, y), (cxm-7+(i % 3)*10, y+28)], fill=DRESS_HI, width=2)

IDLE_BACK_HEM = {"n": 661, "ne": 688, "nw": 700, "e": 655, "w": 655}  # idle panel hem y (measured cycle29-A)
def short_dress(body, d, cx, f, lag=0):
    """Cycle30 dress: front/diag hem point between exposed thighs (idle
    front), BACK panel LONG matching idle (hem ~660-700 by dir, centre
    split slit, fold shading, gold hem, lag sway), side back panel long.
    Outer long side panels pasted separately (paste_panel_outer)."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    crouch = FRAME_POSE[f][0]
    top = 400 + int(crouch*0.55)
    sw = lag
    if d in BACK:
        hem = IDLE_BACK_HEM[d] + int(crouch*0.18)
        # two long panels with centre split widening downward
        for sgn in (-1, 1):
            pts = [(cx+sgn*6, top-12), (cx+sgn*74, top-10),
                   (cx+sgn*66+sw, 520), (cx+sgn*52+sw, hem-38),
                   (cx+sgn*30+sw, hem), (cx+sgn*10+sw, hem-64),
                   (cx+sgn*7+sw, 520)]
            _cloth_panel(dr, pts, col((36, 32, 46)), hi_side=sgn)
            dr.line([(cx+sgn*66+sw, 520), (cx+sgn*52+sw, hem-38),
                     (cx+sgn*30+sw, hem), (cx+sgn*10+sw, hem-64)],
                    fill=GOLD_DK, width=3, joint="curve")
            dr.line([(cx+sgn*60+sw, 512), (cx+sgn*47+sw, hem-44),
                     (cx+sgn*29+sw, hem-12)], fill=LINING, width=4, joint="curve")
            # long fold lines to hem
            for fx in (22, 42):
                dr.line([(cx+sgn*fx, top+26), (cx+sgn*(fx-4)+sw, 540),
                         (cx+sgn*(fx-10)+sw, hem-52)], fill=DRESS_HI, width=3)
        # upper back panel bridge over butt (no skin window)
        pts = [(cx-72, top-10), (cx+72, top-10), (cx+60+sw, 500),
               (cx+sw, 540+int(crouch*0.3)), (cx-60+sw, 500)]
        _cloth_panel(dr, pts, col((36, 32, 46)), hi_side=1)
        dr.line([(cx-60+sw, 500), (cx+sw, 540+int(crouch*0.3)), (cx+60+sw, 500)],
                fill=LINING, width=5, joint="curve")
    elif d in ("e", "w"):
        mx = 1 if d == "e" else -1
        hem = IDLE_BACK_HEM[d] + int(crouch*0.18)
        pts = [(cx-mx*62, top-6), (cx+mx*30, top+4), (cx+mx*22+sw, 486),
               (cx-mx*8+sw, hem-46), (cx-mx*34+sw, hem),
               (cx-mx*58+sw, hem-92), (cx-mx*62+sw, 492)]
        _cloth_panel(dr, pts, col((36, 32, 46)), hi_side=-mx)
        dr.line([(cx+mx*22+sw, 486), (cx-mx*8+sw, hem-46),
                 (cx-mx*34+sw, hem), (cx-mx*58+sw, hem-92)],
                fill=GOLD_DK, width=3, joint="curve")
        dr.line([(cx-mx*30, top+30), (cx-mx*34+sw, 540),
                 (cx-mx*36+sw, hem-60)], fill=DRESS_HI, width=3)
        dr.line([(cx+mx*44, top+30), (cx+mx*30+sw, top+76)], fill=GOLD_DK, width=4)
    else:
        dr.polygon([(cx-26, top+44), (cx+26, top+44), (cx+sw, top+84)],
                   fill=col((36, 32, 46)), outline=OUTLINE, width=2)
        dr.line([(cx-78, top+30), (cx-40, top+54), (cx+sw, top+82),
                 (cx+40, top+54), (cx+78, top+30)], fill=GOLD_DK, width=4, joint="curve")
        dr.line([(cx-78, top+24), (cx-40, top+47), (cx+sw, top+73),
                 (cx+40, top+50), (cx+78, top+24)], fill=LINING, width=3, joint="curve")
    return np.array(im)

# ---- 4. scarf cloth true layer ----
PURPLE_HI = col((122, 82, 160)); PURPLE_MID = col((92, 58, 130))
def scarf_cloth(scarf_warped, d, f, tail_anchor_x, idle_tail_len):
    """Keep idle wrap (y<228); re-author tail as tapered folded CLOTH:
    S-curve centreline with frame lag, width 32->13, longitudinal fold
    bands (dark/mid/hi), diagonal fold creases, pointed wavy hem.
    All in scarf layer, overlaps wrap = one connected component."""
    out = scarf_warped.copy(); out[252:] = 0
    _ax = int(warp_pt((tail_anchor_x, 196), d, f)[0])
    out[212:252, max(0, _ax-44):_ax+44] = 0  # erase old tail stub, keep wrap
    crouch, lean, shift, expand = FRAME_POSE[f]
    lag_x = -shift*1.5 - TORSO_ROT[f]*2.1 - FACING[d][0]*lean*0.4
    lag_y = {0: 0, 1: -14, 2: 16, 3: 16, 4: 6, 5: 2}[f]  # lifts in coil, trails in slash
    top_pt = warp_pt((tail_anchor_x, 172), d, f)
    hem_y = 172 + idle_tail_len + 24 + lag_y + crouch*0.35
    hem_x = top_pt[0] + lag_x
    im = Image.fromarray(out); dr = ImageDraw.Draw(im)
    N = 26; centre = []
    for i in range(N+1):
        t = i/N
        x = top_pt[0] + (hem_x-top_pt[0])*(t*t*(3-2*t)) + math.sin(t*math.pi*1.3)*27*(1 if lag_x >= 0 else -1)*t - math.sin(t*math.pi)*10
        if d in BACK:  # keep cloth off the blue spine core (validator D22)
            x += (1 if tail_anchor_x >= 256 else -1) * 34 * math.sin(min(t*1.6, 1)*math.pi/2)
        y = top_pt[1] + (hem_y-top_pt[1])*t
        centre.append((x, y))
    widths = [34-23*(i/N)**0.75 for i in range(N+1)]
    # cloth silhouette with fold bands: draw dark, then mid offset, then hi
    for wscale, colour, off in [(1.0, PURPLE_DK, 0), (0.78, PURPLE_MID, -2.5),
                                (0.46, PURPLE, -4.5), (0.20, PURPLE_HI, -6.5)]:
        pts = [(x+off, y) for x, y in centre]
        _ribbon(dr, pts, [w*wscale for w in widths], colour)
    # outline edges
    for sgn in (-1, 1):
        edge = []
        for i, (x, y) in enumerate(centre):
            q = centre[min(i+1, N)]; r = centre[max(i-1, 0)]
            u = _unit((q[0]-r[0], q[1]-r[1])); perp = (-u[1], u[0])
            edge.append(_add((x, y), perp, sgn*widths[i]/2))
        dr.line(edge, fill=OUTLINE, width=2, joint="curve")
    # diagonal fold creases across cloth
    for t in (0.22, 0.42, 0.62, 0.82):
        i = int(t*N); x, y = centre[i]; w = widths[i]/2
        dr.line([(x-w+2, y-7), (x, y+3), (x+w-2, y-5)], fill=PURPLE_DK, width=3, joint="curve")
        dr.line([(x-w+3, y-10), (x, y), (x+w-3, y-8)], fill=PURPLE_HI, width=2, joint="curve")
    # pointed wavy hem
    hx, hy = centre[-1]
    dr.polygon([(hx-8, hy-4), (hx+8, hy-4), (hx+3, hy+13), (hx-2, hy+5), (hx-6, hy+11)],
               fill=PURPLE_MID, outline=OUTLINE, width=2)
    out = np.array(im)
    # close 1px warp tears in wrap so cloth is ONE component
    _m = out[..., 3] > 0
    _closed = ndimage.binary_closing(_m, structure=np.ones((3, 3)), iterations=1)
    _fill = _closed & ~_m; _fill[300:] = False
    out[_fill] = PURPLE_MID
    return out

_base = {}
for d in DIRS:
    src = {k: load(os.path.join(A27, "idle", d, "layers",
           f"elyra_idle_{d}_f0_{k}_512x768.png"))
           for k in ["body", "core", "scarf", "halo"]}
    panel = extract_panel(src["body"], d)
    body = erase_arms(src["body"], d)
    _sm = src["scarf"][..., 3] > 0
    _tail = _sm.copy(); _tail[:260] = False
    _tys, _txs = np.where(_tail)
    _anchor = float(np.median(_txs)) if len(_txs) else 300.0
    _tail_len = float(_tys.max()-196) if len(_tys) else 308.0
    _base[d] = (body, src["scarf"], src["halo"], src["core"], panel,
                int(_sm.sum()), _anchor, _tail_len)

# ---------------- poses ----------------
def axes(d):
    F = np.array(FACING[d], float)
    fwd = np.array([F[0], 0.38*F[1]])       # screen forward (depth compressed)
    lat = np.array([F[1], -0.38*F[0]])      # screen lateral
    return F, fwd, lat

def leg_pose(d, f):
    """Returns per side dict hip/knee/ankle/sole/toe_dir/state/scale.
    Slash frames = real lunge in every direction incl. front/diag."""
    F, fwd, lat = axes(d)
    cx = TORSO[d][0]
    crouch = FRAME_POSE[f][0]
    hip_c = warp_pt((cx, 462), d, f)
    # (sep, step0, step1) step = along facing; striker steps through
    SEP_STEP = {0: (46, 6, 6), 1: (40, -26, -26), 2: (70, -154, 154),
                3: (70, 154, -154), 4: (78, 26, 26), 5: (48, -14, 30)}[f]
    sep, steps = SEP_STEP[0], [SEP_STEP[1], SEP_STEP[2]]
    striker = 1 if f == 2 else (0 if f == 3 else None)
    legs = []
    diag_shift = 0.0
    if f in (2, 3) and abs(F[0]) > 0.5 and abs(F[1]) > 0.5:
        st_sgn = 1 if striker == 1 else -1
        diag_shift = -56.0 * (1 if (st_sgn*abs(F[1]) + F[0]*1.54) > 0 else -1)
    for i in range(2):
        sgn = -1 if i == 0 else 1
        st = steps[i]
        lat_eff = np.array([sgn*abs(F[1]), -0.38*F[0]*sgn]) if abs(F[1]) > 0.1 else lat*sgn
        foot = np.array([256.0 + diag_shift, 706.0]) + lat_eff*sep + fwd*st*(1-0.14*abs(F[0]) if abs(F[1])<0.1 else 1.0)
        # front/back: lunge reads as wide split + bent knee + hip drop
        if abs(F[1]) > 0.9 and f in (2, 3):
            foot[0] = 256 + sgn*(100 if i == striker else 96)
        if f in (2, 3) and i == striker:
            sole = 736.0; state = "contact"; scale = 1.10 if F[1] > 0 else 1.0
        elif f in (2, 3):
            sole = 736.0; state = "toe"; scale = 0.96
        else:
            sole = 736.0; state = "contact" if f != 1 else "heel"; scale = 1.0
        foot[1] = sole
        ankle = foot + np.array([0, -(58 if (f in (2,3) and i != striker) else 22*scale)])
        hip = hip_c + np.array([diag_shift, 0.0]) + lat_eff*34 + fwd*sgn*4
        hip[1] = 462 + crouch*0.82
        if i == striker:
            # bent front leg: knee forward of ankle, thigh down-forward,
            # shin angled back down to planted foot
            knee = ankle + (lat_eff*46 + fwd*54)*(1.0 if i == NEAR[d] else 1.75)
            knee[1] = hip[1] + 98
        elif f in (2, 3):
            knee = (hip+ankle)/2 + fwd*10 + lat_eff*4   # extended trailing leg
        else:
            knee = (hip+ankle)/2 + fwd*18 + lat_eff*8
        toe_dir = F[0] + sgn*0.45*abs(F[1])
        if abs(toe_dir) < 0.2: toe_dir = sgn*0.45
        legs.append(dict(side=i, hip=tuple(hip), knee=tuple(knee), ankle=tuple(ankle),
                         sole=float(sole), toe_dir=float(toe_dir), state=state,
                         scale=scale, step=st, striker=(i == striker)))
    return legs

def arm_pose(d, f):
    """Per side shoulder/elbow/fist/blade_dir in warped screen coords."""
    F, fwd, lat = axes(d)
    cx = TORSO[d][0]
    striker = 1 if f == 2 else 0
    out = []
    for i in range(2):
        sgn = -1 if i == 0 else 1
        sh = warp_pt(ARMS_IDLE[d][i][0], d, f)
        lat = np.array([sgn*abs(F[1]), -0.38*F[0]*sgn]) if abs(F[1]) > 0.1 else lat*sgn
        if f == 0:    fist_l, fist_f, fist_y = 86, 40, 386; bd = lat*0.34 + fwd*0.30 + np.array([0, 0.92])
        elif f == 1:  fist_l, fist_f, fist_y = 92, -34, 252; bd = lat*0.30 - fwd*0.55 + np.array([0, -0.85])
        elif f in (2, 3):
            if i == striker:
                fist_l, fist_f, fist_y = 72, 54, 268
                bd = -lat*0.92 + fwd*0.42 + np.array([0, -0.55])   # slash across sternum
            else:
                fist_l, fist_f, fist_y = 98, -54, 358
                bd = lat*0.42 - fwd*0.72 + np.array([0, 0.42])    # trailing dagger back-down
        elif f == 4:
            fist_l, fist_f, fist_y = 40, 58, 330
            bd = -lat*0.52 + fwd*0.30 + np.array([0, -0.92])      # cross up at sternum
        else:         fist_l, fist_f, fist_y = 80, 24, 398; bd = lat*0.36 + fwd*0.24 + np.array([0, 0.90])
        fist = np.array([256.0, float(fist_y)]) + lat*fist_l + fwd*fist_f
        fist[0] += (cx-256)*0.55 + FRAME_POSE[f][2]*abs(F[1])*0.7
        fist[1] += FRAME_POSE[f][0]*0.55
        if d in ("e", "w"):
            mx = 1 if d == "e" else -1
            if i == NEAR[d]: fist += np.array([mx*10, -4.0])
            else: fist += np.array([-mx*26, 14.0])
        if f == 4 and d not in ("e", "w"):
            # cross AT STERNUM: fists wide/low, blades cross y~258 centre chest
            fist = np.array([256 + sgn*58 + (cx-256)*0.4 + FACING[d][0]*12, 338.0 + FRAME_POSE[f][0]*0.4 - FACING[d][1]*9])
            _tgt = np.array([256 - sgn*52 + (cx-256)*0.4 + FACING[d][0]*12, 196.0 - FACING[d][1]*9])
            bd = _tgt - fist
        if f == 4 and d in ("e", "w"):
            mx = 1 if d == "e" else -1
            if i == NEAR[d]:
                fist = np.array([256+mx*6, 342.0]); bd = np.array([mx*0.62, -0.78])
            else:
                fist = np.array([256+mx*74, 330.0]); bd = np.array([-mx*0.58, -0.81])
        bd = _unit(bd)
        # keep tip+pommel in canvas with padding
        for _ in range(4):
            tip = fist + bd*(22+BLADE_LEN); pom = fist - bd*50
            for pt in (tip, pom):
                if pt[0] > 492: fist[0] -= pt[0]-492
                if pt[0] < 20: fist[0] += 20-pt[0]
                if pt[1] < 24: fist[1] += 24-pt[1]
                if pt[1] > 724: fist[1] -= pt[1]-724
        elbow = (sh+fist)/2 + lat*30 + np.array([0, 44 if f != 4 else 58]) - fwd*12
        if abs(F[1]) > 0.55:
            elbow[0] = 256 + sgn*max(abs(elbow[0]-256), 92 if f == 4 else 84)
        elbow = np.clip(elbow, [36, 150], [476, 520])
        out.append((tuple(sh), tuple(elbow), tuple(fist), bd, sgn))
    return out

def seg_intersect(p1, p2, p3, p4):
    d1, d2 = np.array(p2)-np.array(p1), np.array(p4)-np.array(p3)
    den = d1[0]*d2[1]-d1[1]*d2[0]
    if abs(den) < 1e-9: return None
    t = ((p3[0]-p1[0])*d2[1]-(p3[1]-p1[1])*d2[0])/den
    u = ((p3[0]-p1[0])*d1[1]-(p3[1]-p1[1])*d1[0])/den
    if 0 <= t <= 1 and 0 <= u <= 1: return np.array(p1) + t*d1
    return None

# ---------------- attack build ----------------
for d in DIRS:
    print("attack", d, flush=True)
    body0, scarf0, halo0, core0, panel0, scarf_idle_px, tail_anchor, tail_len = _base[d]
    for f in range(6):
        body = warp(body0, d, f, "body")
        scarf = scarf_cloth(warp(scarf0, d, f, "body"), d, f, tail_anchor, tail_len)
        halo = warp(halo0, d, f, "halo")
        if d == "ne": halo = np.roll(halo, -12, axis=0); halo[-12:] = 0
        core = warp(core0, d, f, "core")
        if d in BACK and (core[..., 3] > 0).any():
            # spine core rides torso centre (torso rotation warp overshoots)
            _cy, _cx2 = np.where(core[..., 3] > 0)
            _dx = int(round((TORSO[d][0] - _cx2.mean()) * 0.7))
            core = np.roll(core, _dx, axis=1)
            if _dx > 0: core[:, :_dx] = 0
            elif _dx < 0: core[:, _dx:] = 0
        panel = warp(panel0, d, f, "body")
        # erase old legs below a CURVED waist line (no flat trapezoid cut)
        cxp = PANEL_CX[d] + int(FRAME_POSE[f][2]*abs(FACING[d][1]))
        for _x in range(W):
            _hem = int(448 + 26*max(0.0, 1-abs(_x-cxp)/110.0))
            body[_hem:, _x] = 0
        # dress point / waist join
        legs = leg_pose(d, f)
        order = [1-NEAR[d], NEAR[d]]
        if f in (2, 3):  # striker leg in front
            st = 1 if f == 2 else 0
            order = [1-st, st]
        _sh_im = Image.fromarray(body); _sh_dr = ImageDraw.Draw(_sh_im)
        for i in order:  # contact shadow under grounded soles (body, under legs)
            _fx = legs[i]["ankle"][0]
            _sh_dr.ellipse([_fx-54, 721, _fx+54, 736], fill=DRESS_SH)
        body = np.array(_sh_im)
        for i in order:
            L = legs[i]
            body = paint_leg(body, L["hip"], L["knee"], L["ankle"], L["sole"],
                             L["toe_dir"], L["state"], dark=(i != order[-1]),
                             scale=L["scale"], boot_frac=0.34)
        lag = int(-FRAME_POSE[f][2]*0.9)
        body = paste_panel_outer(body, panel, d, dx=int(FRAME_POSE[f][2]*abs(FACING[d][1])*0.6), lag=lag)
        body = short_dress(body, d, cxp, f, lag=lag)
        # arms+hands in BODY (far first)
        arms = arm_pose(d, f)
        hand_mask = np.zeros((H, W), bool)
        for i in order:
            sh, el, fi, bd, sgn = arms[i]
            body = paint_arm(body, sh, el, fi, bd, sgn, dark=(i != NEAR[d]))
            blank = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            paint_grip_hand(ImageDraw.Draw(blank), fi, bd, sgn, dark=(i != NEAR[d]))
            hand_mask |= np.array(blank)[..., 3] > 0
        # weapon: larger crystal daggers, closed skirt only; grip erased under fingers
        wim = Image.new("RGBA", (W, H), (0, 0, 0, 0)); wdr = ImageDraw.Draw(wim)
        tips, axes_info = {}, []
        for i in order:
            sh, el, fi, bd, sgn = arms[i]
            tip, guard, pom = draw_dagger(wdr, fi, bd)
            tips[i] = tip
            # axis collinearity: pommel->fist vs fist->tip angle
            a1 = _unit(np.array(fi)-pom); a2 = _unit(tip-np.array(fi))
            axes_info.append(round(float(math.degrees(math.acos(max(-1, min(1, float(a1 @ a2)))))), 2))
        weapon = np.array(wim)
        weapon[ndimage.binary_dilation(hand_mask, iterations=1)] = 0
        # effects: straight streaks on slash frames only
        eim = Image.new("RGBA", (W, H), (0, 0, 0, 0)); edr = ImageDraw.Draw(eim)
        arc_px = 0
        if f in (2, 3):  # CLEAR slash arc, gap from blade + clear of head
            st = 1 if f == 2 else 0
            sh, el, fi, bd, sgn = arms[st]
            draw_slash_arc(edr, fi, bd, sgn)
            _arc = np.array(eim)  # attached: do NOT mask weapon (arc touches blade)
            _head = np.zeros((H, W), bool); _head[:198] = body[:198, :, 3] > 0
            _arc[ndimage.binary_dilation(_head, iterations=2)] = 0
            _hy, _hx = np.where(halo[..., 3] > 0)   # keep halo interior transparent
            if len(_hx):
                _cxh, _cyh = (_hx.min()+_hx.max())/2, (_hy.min()+_hy.max())/2
                _rxh, _ryh = max(8, (_hx.max()-_hx.min())/2), max(6, (_hy.max()-_hy.min())/2)
                _arc[((XX-_cxh)/_rxh)**2 + ((YY-_cyh)/_ryh)**2 < 0.92] = 0
                _arc[:_hy.max()+18, max(0,_hx.min()-34):_hx.max()+34] = 0
            arc_px = int((_arc[..., 3] > 0).sum())
            eim = Image.fromarray(_arc); edr = ImageDraw.Draw(eim)
        for i in order:  # crack glow on both daggers, every frame
            draw_crack_glow(edr, arms[i][2], arms[i][3])
        effects = np.array(eim)
        effects[ndimage.binary_dilation(hand_mask, iterations=2)] = 0
        # full scarf in scarf layer; purple nowhere else (move, don't recolour)
        body, scarf, halo, core = snap(body), snap(scarf), snap(halo), snap(core)
        weapon, effects = snap(weapon), snap(effects)
        for lay in (body, core, halo, weapon, effects):
            pm = purple_mask(lay)
            if pm.any():
                if lay is body:
                    lay[pm] = DRESS_SH       # no purple ghost outside scarf layer
                else:
                    lay[pm] = 0
        # scarf stays whole in its layer; body hand covers it in MC order (no erase/ghost)
        # bridge warp tears so scarf cloth is ONE connected component
        for _try in range(4):
            _lab2, _n2 = ndimage.label(scarf[..., 3] > 0,
                                       structure=np.array([[0,1,0],[1,1,1],[0,1,0]]))
            _sz2 = [(int((_lab2 == i).sum()), i) for i in range(1, _n2+1)]
            _big = [i for v, i in _sz2 if v >= 150]
            if len(_big) <= 1: break
            _main = max(_sz2)[1]
            _my, _mx = np.where(_lab2 == _main)
            _tree = cKDTree(np.stack([_mx, _my], 1).astype(float))
            _sim = Image.fromarray(scarf); _sdr = ImageDraw.Draw(_sim)
            for _v, _i in _sz2:
                if _i == _main or _v < 150: continue
                _oy, _ox = np.where(_lab2 == _i)
                _dd, _ii = _tree.query(np.stack([_ox, _oy], 1).astype(float))
                _k = int(np.argmin(_dd))
                _sdr.line([(_ox[_k], _oy[_k]), (_mx[_ii[_k]], _my[_ii[_k]])],
                          fill=PURPLE_MID, width=9)
            scarf = snap(np.array(_sim))
        # drop detached specks in body (4-conn, validator-like)
        lab, n = ndimage.label(body[..., 3] > 0, structure=np.array([[0,1,0],[1,1,1],[0,1,0]]))
        if n > 1:
            sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n+1))
            body[~np.isin(lab, [i+1 for i, s in enumerate(sizes) if s >= 450])] = 0
        for lay in (body, core, scarf, halo, weapon, effects):
            lay[:6] = 0; lay[736:] = 0; lay[:,:6] = 0; lay[:,-6:] = 0
        layers = [("body", body), ("core", core), ("scarf", scarf), ("halo", halo),
                  ("weapon", weapon), ("effects", effects)]
        comp = np.zeros((H, W, 4), np.uint8)
        for _, lay in layers:
            m = lay[..., 3] > 0; comp[m] = lay[m]
        base = f"elyra_attack_{d}_f{f}"
        save(comp, os.path.join(ROOT, "attack", d, base+"_512x768.png"))
        cell_layers = [(k, cell(lay)) for k, lay in layers]
        comp_c = np.zeros((384, 256, 4), np.uint8)
        for _, lay in cell_layers:
            m = lay[..., 3] > 0; comp_c[m] = lay[m]
        save(comp_c, os.path.join(ROOT, "attack", d, base+"_256x384.png"))
        for (k, lay), (_, lay_c) in zip(layers, cell_layers):
            save(lay, os.path.join(ROOT, "attack", d, "layers", f"{base}_{k}_512x768.png"))
            save(lay_c, os.path.join(ROOT, "attack", d, "layers", f"{base}_{k}_256x384.png"))
        # ---- checks ----
        op = comp[..., 3] > 0
        rec = np.zeros_like(comp)
        for _, lay in layers:
            m = lay[..., 3] > 0; rec[m] = lay[m]
        rec_c = np.zeros_like(comp_c)
        for _, lay in cell_layers:
            m = lay[..., 3] > 0; rec_c[m] = lay[m]
        pk = (comp[op][:,0].astype(np.int32)<<16)|(comp[op][:,1].astype(np.int32)<<8)|comp[op][:,2]
        pal_pk = set(((PAL[:,0]<<16)|(PAL[:,1]<<8)|PAL[:,2]).tolist())
        uq, cnt = np.unique(pk, return_counts=True)
        off_pal = int(sum(int(c) for u, c in zip(uq.tolist(), cnt.tolist()) if u not in pal_pk))
        skin_rgb = np.array([SKIN[:3], SKIN_SH[:3], SKIN_DK[:3], SKIN_EDGE[:3]])
        def skin_px(a, box=None):
            sub = a[box] if box else a
            m = sub[..., 3] > 0
            if not m.any(): return 0
            px = sub[m][:, :3].astype(int)
            return int(sum(int((np.abs(px - s).max(1) < 18).sum()) for s in skin_rgb[:2]))
        butt_box = (slice(424, 505), slice(cxp-34, cxp+34)) if d in BACK else None
        cross_pt = None
        if f == 4:
            p = seg_intersect(arms[0][2], tips[0], arms[1][2], tips[1])
            cross_pt = [round(float(p[0]), 1), round(float(p[1]), 1)] if p is not None else None
        feet = [legs[i]["sole"] for i in range(2)]
        foot_xs = [legs[i]["ankle"][0] for i in range(2)]
        knee_ang = [joint_angle(legs[i]["hip"], legs[i]["knee"], legs[i]["ankle"]) for i in range(2)]
        # cycle30 metrics: scarf one component, arc attachment/horns, grip contrast, back hem
        _lab, _n = ndimage.label(scarf[..., 3] > 0,
                                 structure=np.array([[0,1,0],[1,1,1],[0,1,0]]))
        _sizes = ndimage.sum(np.ones_like(_lab), _lab, range(1, _n+1)) if _n else []
        scarf_components = int(sum(1 for v in _sizes if v >= 200))
        arc_attach_px = None; arc_horn_px = 0; arc_components = 0
        if f in (2, 3):
            _am = (effects[..., 3] > 0)
            # arc = effects minus crack-glow near blades: use bright arc colour far from fist
            _bright = _am & (effects[..., :3].astype(int).mean(2) > 185)
            _st = 1 if f == 2 else 0
            _fi = np.array(arms[_st][2], float)
            _dist_fist = np.hypot(XX-_fi[0], YY-_fi[1])
            _arc_m = _bright & (_dist_fist > 60)
            if _arc_m.any() and (weapon[..., 3] > 0).any():
                _dt = ndimage.distance_transform_edt(~(weapon[..., 3] > 0))
                arc_attach_px = round(float(_dt[_arc_m].min()), 1)
                _hy2, _hx2 = np.where(halo[..., 3] > 0)
                if len(_hx2):
                    _horn = np.zeros((H, W), bool)
                    _horn[:_hy2.max()+14, max(0,_hx2.min()-26):_hx2.max()+26] = True
                    arc_horn_px = int((_arc_m & _horn).sum())
                _al, _an = ndimage.label(_arc_m, structure=np.ones((3,3)))
                _asz = ndimage.sum(np.ones_like(_al), _al, range(1, _an+1)) if _an else []
                arc_components = int(sum(1 for v in _asz if v >= 120))
        _hand_px = body[hand_mask] if hand_mask.any() else np.zeros((1,4), np.uint8)
        grip_lum = round(float(_hand_px[:, :3].astype(float).mean()), 1)
        grip_hi_px = int((_hand_px[:, :3].astype(int).mean(1) > 95).sum())
        _rgb = comp[..., :3].astype(int)
        _blue = (comp[..., 3] > 0) & (_rgb[..., 2] > 100) & \
                (_rgb[..., 2] > _rgb[..., 0]+40) & (_rgb[..., 2] > _rgb[..., 1]+25) & \
                (_rgb[..., 0] <= _rgb[..., 1]+10)
        _ys, _xs = np.where(comp[..., 3] > 0)
        _zx0 = _xs.min()+0.35*(_xs.max()-_xs.min()); _zx1 = _xs.min()+0.65*(_xs.max()-_xs.min())
        _zy0 = _ys.min()+0.10*(_ys.max()-_ys.min()); _zy1 = _ys.min()+0.55*(_ys.max()-_ys.min())
        blue_uc = int((_blue & (XX >= _zx0) & (XX < _zx1) & (YY >= _zy0) & (YY < _zy1)).sum())
        back_hem_y = None; back_hem_band_px = 0
        if d in BACK or d in ("e", "w"):
            back_hem_y = IDLE_BACK_HEM[d] + int(FRAME_POSE[f][0]*0.18)
            _panel = (body[..., 3] > 0) & (np.abs(body[..., :3].astype(int)
                      - np.array(col((36, 32, 46))[:3])).max(2) < 26)
            back_hem_band_px = int(_panel[back_hem_y-26:back_hem_y+3,
                                          max(0, cxp-92):cxp+92].sum())
        c = {"recon_exact_master": bool(np.array_equal(rec, comp)),
             "recon_exact_cell": bool(np.array_equal(rec_c, comp_c)),
             "off_palette_px": off_pal,
             "purple_px": int(purple_mask(comp).sum()),
             "purple_outside_scarf_px": int((purple_mask(comp) & ~(scarf[..., 3] > 0)).sum()),
             "purple_pct": round(100*purple_mask(comp).sum()/max(op.sum(), 1), 2),
             "scarf_px": int((scarf[..., 3] > 0).sum()), "scarf_idle_px": scarf_idle_px,
             "weapon_px": int((weapon[..., 3] > 0).sum()),
             "weapon_skin_px": skin_px(weapon),
             "weapon_over_hand_px": int(((weapon[..., 3] > 0) & hand_mask).sum()),
             "hand_in_body_px": int((hand_mask & (body[..., 3] > 0)).sum()),
             "effects_px": int((effects[..., 3] > 0).sum()),
             "dagger_axis_dev_deg": axes_info,
             "feet_bottom": int(np.where(op)[0].max())+1,
             "foot_sep_x_px": round(abs(foot_xs[0]-foot_xs[1]), 1),
             "foot_sep_px": round(float(np.hypot(legs[0]["ankle"][0]-legs[1]["ankle"][0], legs[0]["ankle"][1]-legs[1]["ankle"][1])), 1),
             "foot_steps": [legs[i]["step"] for i in range(2)],
             "knee_angle_deg": knee_ang,
             "hip_y": round(float(legs[0]["hip"][1]), 1),
             "cross_point": cross_pt,
             "butt_window_skin_px": skin_px(body, butt_box) if butt_box else 0,
             "centre_slit_skin_px": skin_px(comp, (slice(470, 565), slice(cxp-26, cxp+26))),
             "centre_gap_transparent_px": int((comp[470:565, cxp-20:cxp+20, 3] == 0).sum()),
             "blade_len_px": BLADE_LEN,
             "torso_rot_deg": TORSO_ROT[f],
             "shoulder_dy_px": round(float(arms[1][0][1]-arms[0][0][1]), 1),
             "arc_px": arc_px,
             "scarf_components": scarf_components,
             "arc_attach_dist_px": arc_attach_px, "arc_horn_px": arc_horn_px,
             "arc_components": arc_components,
             "grip_mean_lum": grip_lum, "grip_highlight_px": grip_hi_px,
             "back_hem_y": back_hem_y, "back_hem_band_px": back_hem_band_px,
             "blue_upper_central_px": blue_uc,
             "scarf_max_y": int(np.where(scarf[..., 3] > 0)[0].max()) if (scarf[..., 3] > 0).any() else 0,
             "thigh_skin_px": skin_px(comp, (slice(485, 585), slice(cxp-72, cxp+72))),
             "sole_y": [legs[i]["sole"] for i in range(2)],
             "foot_state": [legs[i]["state"] for i in range(2)],
             "skirt_panel_dark_px": int(((body[470:676, :, 3] > 0) &
                                         (body[470:676, :, :3].astype(int).mean(2) < 95)).sum()),
             "core_px": int((core[..., 3] > 0).sum()),
             "joints": [{"side": i, "shoulder": [round(arms[i][0][0],1), round(arms[i][0][1],1)],
                         "elbow": [round(arms[i][1][0],1), round(arms[i][1][1],1)],
                         "fist": [round(arms[i][2][0],1), round(arms[i][2][1],1)],
                         "blade_dir": [round(float(arms[i][3][0]),3), round(float(arms[i][3][1]),3)],
                         "tip": [round(float(tips[i][0]),1), round(float(tips[i][1]),1)],
                         "foot_ankle": [round(legs[i]["ankle"][0],1), round(legs[i]["ankle"][1],1)],
                         "knee": [round(legs[i]["knee"][0],1), round(legs[i]["knee"][1],1)]}
                        for i in range(2)]}
        checks["attack"][base] = c
        if not c["recon_exact_master"] or not c["recon_exact_cell"]: fail(f"{base} recon")
        if off_pal: fail(f"{base} off palette {off_pal}")
        if c["purple_outside_scarf_px"]: fail(f"{base} purple outside scarf {c['purple_outside_scarf_px']}")
        if c["weapon_skin_px"]: fail(f"{base} skin in weapon {c['weapon_skin_px']}")
        if c["weapon_over_hand_px"]: fail(f"{base} weapon over hand {c['weapon_over_hand_px']}")
        if c["hand_in_body_px"] < 600: fail(f"{base} hand not in body {c['hand_in_body_px']}")
        if max(axes_info) > 1.0: fail(f"{base} dagger axis dev {axes_info}")
        if c["feet_bottom"] != 736: fail(f"{base} feet bottom {c['feet_bottom']}")
        if d in BACK and c["butt_window_skin_px"]: fail(f"{base} butt window {c['butt_window_skin_px']}")
        if c["scarf_max_y"] > 575: fail(f"{base} scarf tail too long max_y {c['scarf_max_y']}")
        if c["scarf_components"] != 1: fail(f"{base} scarf not one cloth component {c['scarf_components']}")
        if c["purple_outside_scarf_px"]: fail(f"{base} purple ghost {c['purple_outside_scarf_px']}")
        if d in FRONT and c["thigh_skin_px"] < 700: fail(f"{base} short dress thigh not exposed {c['thigh_skin_px']}")
        if f in (2, 3) and c["arc_px"] < 450: fail(f"{base} slash arc unclear {c['arc_px']}")
        if f in (2, 3) and (c["arc_attach_dist_px"] is None or c["arc_attach_dist_px"] > 6):
            fail(f"{base} arc not attached {c['arc_attach_dist_px']}")
        if f in (2, 3) and c["arc_horn_px"] > 40: fail(f"{base} arc horns {c['arc_horn_px']}")
        if c["grip_highlight_px"] < 500: fail(f"{base} grip contrast low hi {c['grip_highlight_px']}")
        if d in BACK and c["blue_upper_central_px"] < 80:
            fail(f"{base} spine core off-centre blue_uc {c['blue_upper_central_px']}")
        if (d in BACK or d in ("e","w")) and ((c["back_hem_y"] or 0) < 640 or c["back_hem_band_px"] < 250):
            fail(f"{base} back panel not long hem {c['back_hem_y']} band {c['back_hem_band_px']}")
        if f in (2, 3) and abs(c["shoulder_dy_px"]) < 6 and d not in ("e", "w"):
            fail(f"{base} torso rotation shoulder dy {c['shoulder_dy_px']}")
        if f in (2, 3):
            st = 1 if f == 2 else 0
            if knee_ang[st] > 150: fail(f"{base} striker knee not bent {knee_ang}")
            if knee_ang[1-st] < 150: fail(f"{base} trailing leg not extended {knee_ang}")
            if d in FRONT and c["foot_sep_px"] < 118: fail(f"{base} front/diag foot split {c['foot_sep_px']}")
        if f == 4 and (cross_pt is None or not (225 <= cross_pt[1] <= 310)):
            fail(f"{base} cross point {cross_pt}")

# weapon reference sheet (straight dagger + grip hand in body colours)
ref = Image.new("RGBA", (512, 384), (0, 0, 0, 0)); rd = ImageDraw.Draw(ref)
draw_dagger(rd, (150, 190), (0.55, 0.835)); draw_dagger(rd, (362, 190), (-0.55, 0.835))
paint_grip_hand(rd, (150, 190), (0.55, 0.835), -1); paint_grip_hand(rd, (362, 190), (-0.55, 0.835), 1)
save(snap(np.array(ref)), os.path.join(ROOT, "weapon", "elyra_dual-dagger_grip_reference_512x384.png"))
save(np.zeros((H, W, 4), np.uint8), os.path.join(ROOT, "weapon", "elyra_idle_weapon-layer_EMPTY_512x768.png"))

# ---------------- portraits: SPRITE face/hair/arms exact ----------------
EXPR = [("01", "cold-android", "H0 full"), ("02", "curious", "H1 hairline"),
        ("03", "gentle", "H2 cracked"), ("04", "hurt", "H2/H3 chip"),
        ("05", "determined", "H3 segment missing"), ("06", "wonder", "H3 fractured"),
        ("07", "grief", "H3/H4 half"), ("08", "human-smile", "H4 broken/gone")]
HALO_GAPS = [[], [(-160,-148)], [(-168,-152),(-38,-24)], [(-172,-150),(-30,-12)],
             [(-178,-128)], [(-180,-158),(-104,-78),(-16,0)], [(-180,-116),(-52,-8)], None]
EYE = col((205,30,44)); EYE_DK = col((122,10,22)); MOUTH = col((146,102,44))
BLUSH = col((238,170,150))
# Exact sprite crop: cycle29-A idle-s body+scarf (base) / halo layer, scaled
# only. Face, hair, smooth arms, short scarf wrap/tail are the sprite's own
# pixels -- no repainted doll face, no ball shoulders, no helmet fringe.
PCROP = (148, 4, 364, 308)   # 216x304 -> 512x720
def _pcrop(a):
    im = Image.fromarray(a).crop(PCROP).resize((512, 720), Image.LANCZOS)
    a = np.array(im); a[a[..., 3] < 110] = 0; a[a[..., 3] >= 110, 3] = 255
    return snap(a)
def portrait_base():
    body = load(os.path.join(A28, "idle", "s", "layers", "elyra_idle_s_f0_body_512x768.png"))
    scarf = load(os.path.join(A28, "idle", "s", "layers", "elyra_idle_s_f0_scarf_512x768.png"))
    comp = body.copy(); m = scarf[..., 3] > 0; comp[m] = scarf[m]
    return _pcrop(comp)
def portrait_halo(idx):
    """Sprite halo layer, same crop/scale; damage = erased arc sectors."""
    halo = load(os.path.join(A28, "idle", "s", "layers", "elyra_idle_s_f0_halo_512x768.png"))
    a = _pcrop(halo)
    gaps = HALO_GAPS[idx]
    yy, xx = np.mgrid[0:720, 0:512]
    ang = np.degrees(np.arctan2((yy-92)/52.0, (xx-277)/145.0))
    if gaps is None:   # H4 broken: keep two fragments only
        keep = ((ang >= -168) & (ang <= -118)) | ((ang >= -62) & (ang <= -14))
        a[~keep] = 0
    else:
        for g0, g1 in gaps:
            a[(ang >= g0) & (ang <= g1)] = 0
    return snap(a)

# sprite anchors through crop: eyes (232,112)/(282,112), mouth (258,140)
EYE_L, EYE_R, MOUTH_C = (237, 242), (314, 236), (275, 294)  # measured iris centroids
FACE_BOX = (175, 182, 378, 348)   # x0,y0,x1,y1: edits ONLY inside here
# Cycle30 portraits: DISTINCT expressions (eye shape/brow/mouth/blush/tear
# all differ per expression) + arms/torso REPAINT (contoured shaded arms
# with glove cuffs, dress shading/trim/folds). Hair + face identity from
# cycle29-A sprite crop; hair pixels outside face/arm/torso zones exact.
def _eye(dr, ex, ey, kind, sgn):
    """Redraw one eye distinctly. kind: half/wide/closed/happy/squeeze/
    narrow/grief/soft. Iris only where open (one pair, no duplicates)."""
    dr.ellipse([ex-19, ey-15, ex+19, ey+15], fill=SKIN)      # clear sprite eye
    if kind in ("closed", "happy"):
        dr.arc([ex-16, ey-12, ex+16, ey+14], 15, 165, fill=OUTLINE, width=5)
        dr.line([(ex-16, ey+2), (ex-20, ey-3)], fill=OUTLINE, width=3)
        dr.line([(ex+16, ey+2), (ex+20, ey-3)], fill=OUTLINE, width=3)
        return
    if kind == "squeeze":   # hurt >< squeezed shut
        dr.line([(ex-15, ey-8), (ex+13, ey+3)], fill=OUTLINE, width=5)
        dr.line([(ex-15, ey+9), (ex+13, ey+3)], fill=OUTLINE, width=5)
        return
    h = {"half": 7, "wide": 14, "narrow": 5, "grief": 10, "soft": 11}[kind]
    dr.ellipse([ex-15, ey-h, ex+15, ey+h], fill=col((254, 253, 251)), outline=OUTLINE, width=3)
    dr.ellipse([ex-6.5, ey-h+1, ex+6.5, ey+h-1], fill=EYE)
    dr.ellipse([ex-3.5, ey-5, ex+3.5, ey+5], fill=EYE_DK)
    dr.ellipse([ex-5, ey-h+2, ex-1, ey-h+7], fill=col((254, 253, 251)))
    if kind in ("half", "narrow"):   # heavy lid line
        dr.line([(ex-16, ey-h+2), (ex, ey-h-2), (ex+16, ey-h+2)], fill=OUTLINE, width=6, joint="curve")
    else:
        dr.arc([ex-16, ey-h-4, ex+16, ey+h], 180, 360, fill=OUTLINE, width=4)
    dr.line([(ex+sgn*14, ey-h+3), (ex+sgn*20, ey-h-3)], fill=OUTLINE, width=3)  # lash flick

EXPR_P = {
 # eye kind, brow dy, brow inner dy (angle), mouth, blush, tear
 "cold-android": dict(eye="half",    brow=2,   inner=2,   mouth="flat",       blush=0, tear=0),
 "curious":      dict(eye="wide",    brow=-11, inner=-4,  mouth="o_small",    blush=1, tear=0),
 "gentle":       dict(eye="happy",   brow=-4,  inner=3,   mouth="smile",      blush=2, tear=0),
 "hurt":         dict(eye="squeeze", brow=4,   inner=-9,  mouth="grit",       blush=0, tear=1),
 "determined":   dict(eye="narrow",  brow=7,   inner=11,  mouth="set",        blush=0, tear=0),
 "wonder":       dict(eye="wide",    brow=-15, inner=-8,  mouth="o",          blush=2, tear=0),
 "grief":        dict(eye="grief",   brow=-6,  inner=-13, mouth="frown",      blush=0, tear=2),
 "human-smile":  dict(eye="soft",    brow=-6,  inner=0,   mouth="smile_asym", blush=2, tear=0),
}
def expr_edit(a, idx):
    name = EXPR[idx][1]; P = EXPR_P[name]
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    if P["blush"]:
        for cx, cy in [(228, 284), (326, 280)]:
            for r, c in [(13, col((242,190,168))), (9, BLUSH), (5, col((232,150,140)))]:
                dr.ellipse([cx-r, cy-r//2, cx+r, cy+r//2], fill=c)
    for (ex, ey), sgn in [(EYE_L, -1), (EYE_R, 1)]:
        _eye(dr, ex, ey, P["eye"], sgn)
        by = ey - 26 + P["brow"] + (-6 if name == "human-smile" and sgn > 0 else 0) \
             + (-5 if name == "curious" and sgn > 0 else 0)
        inner_y = by + P["inner"]; outer_y = by - P["inner"]*0.4
        dr.line([(ex+sgn*17, outer_y), (ex, by-3), (ex-sgn*16, inner_y)],
                fill=col((52, 46, 64)), width=6, joint="curve")
    if name == "wonder":   # sparkle highlights beside eyes
        for sx, sy in [(196, 218), (356, 210)]:
            dr.line([(sx-7, sy), (sx+7, sy)], fill=GOLD, width=3)
            dr.line([(sx, sy-7), (sx, sy+7)], fill=GOLD, width=3)
    if P["tear"]:
        tx = EYE_L[0]-12
        dr.line([(tx, EYE_L[1]+13), (tx-4, 296)], fill=col((150,205,255)), width=5)
        dr.ellipse([tx-7, 294, tx+2, 308], fill=col((150,205,255)))
        if P["tear"] > 1:
            tx2 = EYE_R[0]+12
            dr.line([(tx2, EYE_R[1]+13), (tx2+4, 290)], fill=col((150,205,255)), width=5)
            dr.ellipse([tx2-2, 288, tx2+7, 302], fill=col((150,205,255)))
    mx, my = MOUTH_C; m = P["mouth"]
    dr.ellipse([mx-24, my-12, mx+24, my+14], fill=SKIN)
    if m == "flat": dr.line([(mx-14, my), (mx+14, my)], fill=MOUTH, width=4)
    elif m == "set":
        dr.line([(mx-17, my-2), (mx+17, my-2)], fill=MOUTH, width=6)
        dr.line([(mx-13, my+7), (mx+13, my+7)], fill=SKIN_DK, width=3)
        dr.line([(mx-19, my-8), (mx-15, my+4)], fill=SKIN_DK, width=3)
        dr.line([(mx+19, my-8), (mx+15, my+4)], fill=SKIN_DK, width=3)
    elif m == "o_small":
        dr.ellipse([mx-7, my-6, mx+7, my+10], fill=EYE_DK, outline=MOUTH, width=3)
    elif m == "o":
        dr.ellipse([mx-11, my-9, mx+11, my+14], fill=EYE_DK, outline=MOUTH, width=4)
        dr.ellipse([mx-5, my+3, mx+5, my+11], fill=col((190, 90, 100)))
    elif m == "smile":
        dr.arc([mx-23, my-14, mx+23, my+16], 15, 165, fill=MOUTH, width=6)
        dr.ellipse([mx-26, my-6, mx-19, my+1], fill=BLUSH)
        dr.ellipse([mx+19, my-6, mx+26, my+1], fill=BLUSH)
    elif m == "smile_asym":
        dr.arc([mx-20, my-16, mx+26, my+14], 8, 148, fill=MOUTH, width=6)
        dr.line([(mx+21, my-4), (mx+29, my-11)], fill=SKIN_EDGE, width=4)
        dr.line([(mx-16, my+9), (mx+8, my+13)], fill=col((238, 190, 168)), width=3)
    elif m == "grit":
        dr.polygon([(mx-19, my-6), (mx+19, my-6), (mx+15, my+10), (mx-15, my+10)],
                   fill=EYE_DK, outline=MOUTH, width=3)
        dr.rectangle([mx-16, my-5, mx+16, my+1], fill=col((254,253,251)))
        for gx in (-8, 0, 8):
            dr.line([(mx+gx, my-5), (mx+gx, my+1)], fill=SKIN_DK, width=2)
    elif m == "frown":
        dr.arc([mx-18, my-4, mx+18, my+24], 200, 340, fill=MOUTH, width=6)
        dr.line([(mx-20, my+8), (mx-15, my+14)], fill=SKIN_DK, width=3)
        dr.line([(mx+20, my+8), (mx+15, my+14)], fill=SKIN_DK, width=3)
    return snap(np.array(im))

def portrait_arms_torso(a):
    """REPAINT arms + torso (cycle30): contoured shaded arms (deltoid,
    elbow crease, glove forearm + gold cuff to bottom edge, no cut tubes),
    dress torso with bust/waist shading, gold trim under scarf, folds.
    Scarf wrap + hair untouched (drawn below wrap, arms outside dress)."""
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    # torso dress repaint (below scarf wrap ~y400)
    torso = [(168, 420), (212, 396), (343, 396), (387, 420), (374, 540),
             (362, 720), (193, 720), (181, 540)]
    dr.polygon(torso, fill=DRESS, outline=OUTLINE, width=3)
    for fx, colour, wd in [(0.30, DRESS_HI, 16), (0.5, col((44,40,56)), 22),
                           (0.72, DRESS_SH, 18)]:
        x = 168 + fx*220
        dr.line([(x, 410), (x-8, 560), (x-14, 716)], fill=colour, width=wd)
    dr.arc([196, 420, 272, 500], 20, 160, fill=DRESS_SH, width=6)   # bust shade L
    dr.arc([282, 420, 358, 500], 20, 160, fill=DRESS_SH, width=6)   # bust shade R
    dr.line([(212, 416), (277, 468), (343, 416)], fill=GOLD, width=5, joint="curve")
    dr.line([(212, 428), (277, 480), (343, 428)], fill=GOLD_DK, width=3, joint="curve")
    dr.polygon([(277, 468), (289, 486), (277, 504), (265, 486)], fill=GOLD_DK, outline=GOLD, width=2)
    for fx in (205, 240, 315, 350):   # cloth folds to waist
        dr.line([(fx, 500), (fx-6, 610), (fx-10, 716)], fill=DRESS_SH, width=4)
        dr.line([(fx+7, 500), (fx+1, 610), (fx-3, 716)], fill=DRESS_HI, width=2)
    dr.line([(196, 648), (359, 648)], fill=GOLD_DK, width=4)        # waist trim
    dr.line([(196, 658), (359, 658)], fill=LINING, width=5)
    # arms repaint: tapered ribbons shoulder->elbow->glove cuff->bottom
    for sgn, shx in [(-1, 152), (1, 403)]:
        sh = (shx, 424); el = (shx+sgn*7, 566); wr = (shx-sgn*4, 672)
        _ribbon(dr, [sh, el, wr], [56, 42, 34], OUTLINE)
        _ribbon(dr, [sh, lerp(sh, el, 0.45), el], [50, 42, 36], SKIN)
        dr.ellipse([sh[0]-23, sh[1]-22, sh[0]+23, sh[1]+26], fill=SKIN)  # deltoid
        dr.ellipse([sh[0]-19, sh[1]-21, sh[0]+6, sh[1]+4], fill=col((252,238,220)))
        _ribbon(dr, [(sh[0]-sgn*13, sh[1]+34), (el[0]-sgn*9, el[1]-16)], [13, 8], col((252,238,220)))
        _ribbon(dr, [(sh[0]+sgn*16, sh[1]+30), (el[0]+sgn*11, el[1]-10)], [15, 9], SKIN_DK)
        dr.arc([el[0]-15, el[1]-13, el[0]+15, el[1]+13], 15, 165, fill=SKIN_DK, width=4)
        cuff = lerp(el, wr, 0.22)
        _ribbon(dr, [cuff, wr, (wr[0], 722)], [44, 38, 36], GLOVE)       # glove forearm
        _ribbon(dr, [(cuff[0]-sgn*10, cuff[1]+8), (wr[0]-sgn*8, 716)], [11, 8], DRESS_HI)
        _ribbon(dr, [(cuff[0]+sgn*13, cuff[1]+6), (wr[0]+sgn*10, 716)], [12, 8], BOOT_DK)
        seg_poly(dr, lerp(el, wr, 0.14), lerp(el, wr, 0.24), 52, 50, GOLD)
        seg_poly(dr, lerp(el, wr, 0.24), lerp(el, wr, 0.30), 50, 48, GOLD_DK)
    return snap(np.array(im))

pbase = portrait_base()
for idx, (num, name, stage) in enumerate(EXPR):
    base = portrait_arms_torso(expr_edit(pbase.copy(), idx))
    halo = portrait_halo(idx)
    comp = base.copy(); m = halo[..., 3] > 0; comp[m] = halo[m]
    save(base, os.path.join(ROOT, "portraits", "base", f"elyra_expr{num}_{name}_base_512x720.png"))
    save(halo, os.path.join(ROOT, "portraits", "halo-layer", f"elyra_expr{num}_{name}_halo_512x720.png"))
    save(comp, os.path.join(ROOT, "portraits", "composite", f"elyra_expr{num}_{name}_512x720.png"))
    for suf, arr in [("", comp), ("_base", base), ("_halo", halo)]:
        small = np.array(Image.fromarray(arr).resize((256, 360), Image.LANCZOS))
        small[small[..., 3] < 128] = 0; small[small[..., 3] >= 128, 3] = 255
        save(snap(small), os.path.join(ROOT, "portraits", "runtime256",
                                       f"elyra_expr{num}_{name}{suf}_256x360.png"))
    rec = base.copy(); rec[m] = halo[m]
    rgb = comp[..., :3].astype(int)
    red = (comp[..., 3] > 0) & (rgb[..., 0] > 130) & (rgb[..., 1] < 95) & (rgb[..., 2] < 95)
    eye_boxes = [(228, 256, 218, 258), (224, 252, 292, 336)]
    sizes = [int(red[y0:y1, x0:x1].sum()) for y0, y1, x0, x1 in eye_boxes]
    face_zone = red[220:285, 200:355].copy()
    for y0, y1, x0, x1 in eye_boxes: face_zone[y0-220:y1-220, x0-200:x1-200] = False
    stray_red = int(face_zone.sum())
    # hair identical outside face + arms/torso repaint zones (y>=360 or face box)
    x0, y0, x1, y1 = FACE_BOX
    outside = np.ones((720, 512), bool); outside[y0:y1, x0:x1] = False
    outside[360:] = False
    outside_diff = int((np.abs(base.astype(int)-pbase.astype(int)).max(2)[outside] > 0).sum())
    repaint_px = int((np.abs(base[360:].astype(int)-pbase[360:].astype(int)).max(2) > 0).sum())
    checks.setdefault("_portrait_bases", {})[name] = base
    checks["portrait_repaint_px"] = repaint_px
    checks["portraits"][name] = {"recon_exact": bool(np.array_equal(rec, comp)),
                                 "halo_px": int(m.sum()),
                                 "purple_px": int(purple_mask(comp).sum()),
                                 "iris_px_per_eye": sizes, "stray_face_red_px": stray_red,
                                 "outside_face_diff_px": outside_diff, "arms_torso_repaint_px": repaint_px,
                                 "source": "cycle29-A idle-s sprite crop, distinct face + arms/torso repaint"}
    if not np.array_equal(rec, comp): fail(f"portrait {name} recon")
    _open_eyes = EXPR_P[name]["eye"] not in ("closed", "happy", "squeeze")
    if _open_eyes and min(sizes) < 8: fail(f"portrait {name} missing iris {sizes}")
    if not _open_eyes and max(sizes) > 12: fail(f"portrait {name} closed eye shows iris {sizes}")
    if stray_red > 80: fail(f"portrait {name} stray red {stray_red}")
    if outside_diff: fail(f"portrait {name} hair changed outside zones {outside_diff}px")
    if repaint_px < 8000: fail(f"portrait {name} arms/torso repaint too small {repaint_px}")
_pb = checks.pop("_portrait_bases", {})
_pair = []
_names = [n for _, n, _ in EXPR]
for _i in range(len(_names)):
    for _j in range(_i+1, len(_names)):
        _a = _pb[_names[_i]][185:345, 175:375].astype(int)
        _b = _pb[_names[_j]][185:345, 175:375].astype(int)
        _pair.append(int((np.abs(_a-_b).max(2) > 0).sum()))
checks["portrait_pairwise_min"] = min(_pair) if _pair else 0
checks["portrait_pairwise_all"] = _pair
if checks["portrait_pairwise_min"] < 350:
    fail(f"portrait expressions not distinct pairwise min {checks['portrait_pairwise_min']}")
for i, nm in enumerate(["h0_full", "h1_hairline", "h2_cracked", "h3_fractured", "h4_broken"]):
    save(portrait_halo([0, 1, 2, 5, 7][i]),
         os.path.join(ROOT, "portraits", "halo-canonical", f"elyra_halo_{nm}_512x720.png"))

# ---------------- previews + GIFs ----------------
def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
def on_bg(a, size, bg=(18, 17, 24)):
    im = Image.new("RGB", size, bg)
    s = Image.fromarray(a).resize(size, Image.LANCZOS)
    im.paste(s, (0, 0), s); return im
def sheet(items, cols, cw, ch, title, path, bg=(18, 17, 24)):
    rows = math.ceil(len(items)/cols)
    im = Image.new("RGB", (cols*cw, rows*(ch+22)+34), bg); dr = ImageDraw.Draw(im)
    dr.text((10, 8), title, fill=(255, 240, 200), font=font(19))
    for i, (label, a) in enumerate(items):
        x, y = (i % cols)*cw, 34+(i//cols)*(ch+22)
        im.paste(on_bg(a, (cw, ch), bg), (x, y))
        dr.text((x+6, y+ch+4), label, fill=(240, 235, 220), font=font(15))
    im.save(path)

def atk(d, f): return load(os.path.join(ROOT, "attack", d, f"elyra_attack_{d}_f{f}_512x768.png"))
DURATIONS_MS = [260, 340, 150, 150, 300, 220]  # no strobe: min 150ms, slash still fastest
sheet([(f"{d} f{f} {DURATIONS_MS[f]}ms", atk(d, f)) for d in DIRS for f in range(6)], 6, 256, 384,
      "ELYRA ATTACK cycle30-b sequence 8 DIRS f0 ready f1 coil f2 slashR f3 slashL f4 cross f5 recover - timing 260/340/150/150/300/220ms",
      os.path.join(ROOT, "preview_attack_sequence_dark.png"))
sheet([(f"{d} f2", atk(d, 2)) for d in DIRS] + [(f"{d} f3", atk(d, 3)) for d in DIRS], 8, 256, 384,
      "ELYRA cycle30-b LUNGE f2/f3 - attached slash arcs no horns, long back panel, scarf cloth, grip contrast",
      os.path.join(ROOT, "preview_attack_lunge_8dir_dark.png"))
sheet([(f"{d} f4 cross", atk(d, 4)) for d in DIRS], 8, 256, 384,
      "ELYRA cycle30-b cross at sternum f4 all dirs", os.path.join(ROOT, "preview_attack_cross_8dir_dark.png"))
# layers sheet s f2 + n f2
items = []
for d in ("s", "n"):
    for k in ["body", "core", "scarf", "halo", "weapon", "effects"]:
        items.append((f"{d} f2 {k}", load(os.path.join(ROOT, "attack", d, "layers",
                      f"elyra_attack_{d}_f2_{k}_512x768.png"))))
sheet(items, 6, 256, 384, "ELYRA cycle30-b layers s/n f2 - hands body, dagger weapon, attached arc effects, scarf cloth ONE component in scarf layer",
      os.path.join(ROOT, "preview_layers_dark.png"))
# grip zoom: crop around s f2 striker fist + reference
crop_items = []
for d, f in [("s", 2), ("se", 2), ("e", 2), ("s", 4)]:
    a = atk(d, f); fi = checks["attack"][f"elyra_attack_{d}_f{f}"]["joints"][1 if f == 2 else 0]["fist"]
    x, y = int(fi[0]), int(fi[1])
    _pad = np.pad(a, ((192,192),(128,128),(0,0)))
    crop = _pad[y:y+384, x:x+256].copy()
    crop_items.append((f"{d} f{f} grip", crop))
sheet(crop_items, 4, 384, 576, "ELYRA cycle30-b grip zoom - READABLE grip: light fingers, dark creases, pale rims, opposed thumb, grip in gaps",
      os.path.join(ROOT, "preview_grip_zoom_dark.png"))
# before/after 27-b -> 27-b
ba = []
for d, f in [("s", 2), ("se", 2), ("n", 2), ("e", 3)]:
    ba.append((f"29-b {d} f{f}", load(os.path.join(B28, "attack", d, f"elyra_attack_{d}_f{f}_512x768.png"))))
    ba.append((f"30-b {d} f{f}", atk(d, f)))
sheet(ba, 4, 320, 480, "ELYRA before/after cycle29-b -> cycle30-b (grip contrast, attached arcs no horns, long back panel, scarf cloth)",
      os.path.join(ROOT, "preview_before_after_dark.png"))
# design sheet: A idle beside attack
ds = [(f"29-A idle {d}", load(os.path.join(A28, "idle", d, f"elyra_idle_{d}_f0_512x768.png"))) for d in ("s", "se", "e", "n")]
ds += [(f"30 atk {d} f2", atk(d, 2)) for d in ("s", "se", "e", "n")]
sheet(ds, 4, 320, 480, "ELYRA cycle30-b design sheet - cycle29-A idle identity beside cycle30 attack f2 (long back panel/scarf cloth match)",
      os.path.join(ROOT, "preview_design_sheet_dark.png"))
# portraits
pitems = [(f"{num} {name} {stage}", load(os.path.join(ROOT, "portraits", "composite",
           f"elyra_expr{num}_{name}_512x720.png"))) for num, name, stage in EXPR]
sheet(pitems, 4, 384, 540, "ELYRA PORTRAITS cycle30-b - DISTINCT expressions + arms/torso repaint, hair/identity cycle29-A. Look NOT RUN",
      os.path.join(ROOT, "preview_portraits_dark.png"))
sheet([("29-b portrait cold", load(os.path.join(B28, "portraits", "composite",
        "elyra_expr01_cold-android_512x720.png"))),
       ("30-b portrait cold", load(os.path.join(ROOT, "portraits", "composite",
        "elyra_expr01_cold-android_512x720.png"))),
       ("29-b portrait gentle", load(os.path.join(B28, "portraits", "composite",
        "elyra_expr03_gentle_512x720.png"))),
       ("30-b portrait gentle", load(os.path.join(ROOT, "portraits", "composite",
        "elyra_expr03_gentle_512x720.png")))], 4, 384, 540,
      "ELYRA portraits before/after 28-b doll/helmet -> 29-b sprite face/hair/arms exact",
      os.path.join(ROOT, "preview_portraits_before_after_dark.png"))
sheet([(f"s f{f} {DURATIONS_MS[f]}ms", atk("s", f)) for f in range(6)], 6, 256, 384,
      "ELYRA cycle30-b NON-UNIFORM TIMING ready260 coil340 slash150 slash150 cross300 recover220 (ms)",
      os.path.join(ROOT, "preview_attack_timing_dark.png"))
# cycle30 proof sheets: long back panel + scarf cloth, black sequence
sheet([(f"{d} f{f}", atk(d, f)) for d in ("n","ne","nw","e","w","s") for f in (0,2,4)], 6, 256, 384,
      "ELYRA cycle30-b LONG back panel (idle hem) + scarf cloth tail, back/side/front",
      os.path.join(ROOT, "preview_backpanel_scarf_dark.png"))
sheet([(f"{d} f{f}", atk(d, f)) for d in DIRS for f in (2,3)], 8, 256, 384,
      "ELYRA cycle30-b slash f2/f3 on PURE BLACK - attached arcs, no horns, grip contrast",
      os.path.join(ROOT, "preview_slash_black.png"), bg=(0,0,0))
# GIFs all dirs, NON-UNIFORM durations, verified by readback
gif_durations = {}
for d in DIRS:
    frames = [on_bg(atk(d, f), (256, 384)) for f in range(6)]
    gp = os.path.join(ROOT, f"preview_attack_{d}.gif")
    frames[0].save(gp, save_all=True, append_images=frames[1:],
                   duration=DURATIONS_MS, loop=0)
    gim = Image.open(gp); durs = []
    for i in range(gim.n_frames):
        gim.seek(i); durs.append(gim.info.get("duration"))
    gif_durations[d] = durs
    if durs != DURATIONS_MS: fail(f"gif {d} durations {durs} != {DURATIONS_MS}")
checks["timing_ms"] = {"durations": DURATIONS_MS, "gif_readback": gif_durations,
                       "uniform": len(set(DURATIONS_MS)) == 1}
checks["summary"] = {
    "attack_frames": len(checks["attack"]),
    "recon_master": sum(c["recon_exact_master"] for c in checks["attack"].values()),
    "recon_cell": sum(c["recon_exact_cell"] for c in checks["attack"].values()),
    "max_purple_pct": max(c["purple_pct"] for c in checks["attack"].values()),
    "max_axis_dev_deg": max(max(c["dagger_axis_dev_deg"]) for c in checks["attack"].values()),
    "butt_window_max_px": max(c["butt_window_skin_px"] for c in checks["attack"].values()),
    "weapon_skin_total": sum(c["weapon_skin_px"] for c in checks["attack"].values()),
    "weapon_over_hand_total": sum(c["weapon_over_hand_px"] for c in checks["attack"].values()),
    "centre_slit_skin_max": max(c["centre_slit_skin_px"] for c in checks["attack"].values()),
    "blade_len_px": BLADE_LEN,
    "cross_y_f4": {d: checks["attack"][f"elyra_attack_{d}_f4"]["cross_point"] for d in DIRS},
    "torso_rot_deg": TORSO_ROT,
    "shoulder_dy_s": [checks["attack"][f"elyra_attack_s_f{f}"]["shoulder_dy_px"] for f in range(6)],
    "arc_px_min_slash": min(checks["attack"][f"elyra_attack_{d}_f{f}"]["arc_px"] for d in DIRS for f in (2, 3)),
    "scarf_max_y_max": max(c["scarf_max_y"] for c in checks["attack"].values()),
    "thigh_skin_min_front": min(checks["attack"][f"elyra_attack_{d}_f{f}"]["thigh_skin_px"] for d in FRONT for f in range(6)),
    "portrait_outside_face_diff_max": max(c["outside_face_diff_px"] for c in checks["portraits"].values()),
    "timing_ms": DURATIONS_MS,
    "scarf_components_max": max(c["scarf_components"] for c in checks["attack"].values()),
    "arc_attach_max_px": max(c["arc_attach_dist_px"] for c in checks["attack"].values() if c["arc_attach_dist_px"] is not None),
    "arc_horn_max_px": max(c["arc_horn_px"] for c in checks["attack"].values()),
    "grip_highlight_min_px": min(c["grip_highlight_px"] for c in checks["attack"].values()),
    "grip_mean_lum_min": min(c["grip_mean_lum"] for c in checks["attack"].values()),
    "back_hem_min_y": min(c["back_hem_y"] for c in checks["attack"].values() if c["back_hem_y"]),
    "portrait_pairwise_face_diff_min": checks.get("portrait_pairwise_min"),
    "portrait_arms_torso_repaint_px": checks.get("portrait_repaint_px"),
}
json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks["summary"], indent=1))
print("failures:", checks["failures"])
