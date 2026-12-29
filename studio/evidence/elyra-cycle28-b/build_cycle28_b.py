#!/usr/bin/env python3
"""Elyra cycle28 lane B CANDIDATE: attack 8-dir + portraits, REBASED on
cycle27-A idle f0 layers (same scarf/gloves/skirt/back/face by construction).
Fixes vs cycle28-b: centre trapezoid + blue rod + open slit REMOVED (closed
layered apron/back panels over thighs, leg highlight clipped inside leg);
arms/hands repainted (cycle27-A paint_arm anatomy + fist wrapped over grip);
daggers LARGER (118px crystal blade, multi-facet, branching cracks with glow
in effects, fist wrap, f4 cross at sternum); portraits PAINTED bust, face
features erased and repainted per expression at the sprite eye anchors
(no duplicate eyes, no teeth grid, no double lids, no forehead halo line);
full scarf stays in scarf layer. Shared palette = cycle27-A palette_cycle21
exact copy. 6 layers, recomposite exact master+cell, validator mc-ready.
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
A27 = os.path.join(EV, "elyra-cycle27-a")
B27 = os.path.join(EV, "elyra-cycle27-b")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}; FRONT = {"s", "se", "sw"}
FACING = {"s": (0, 1), "se": (.707, .707), "e": (1, 0), "ne": (.707, -.707),
          "n": (0, -1), "nw": (-.707, -.707), "w": (-1, 0), "sw": (-.707, .707)}
NEAR = {"s": 1, "se": 1, "sw": 1, "e": 1, "w": 0, "n": 1, "ne": 1, "nw": 0}
TORSO = {"s": (258, 62, 52, 78), "se": (285, 58, 50, 80), "e": (262, 38, 32, 55),
         "ne": (295, 55, 48, 82), "n": (258, 60, 50, 80), "nw": (238, 58, 50, 82),
         "w": (250, 38, 32, 55), "sw": (228, 58, 50, 80)}
PANEL_CX = {"s": 258, "se": 285, "e": 262, "ne": 282, "n": 258, "nw": 244, "w": 250, "sw": 228}
# cycle27-A idle arm anchors [side0, side1] (shoulder, elbow, hand)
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

_pal = json.load(open(os.path.join(A27, "palette_cycle21.json")))
PAL = np.array(_pal["colours_rgb"], dtype=np.int32)
assert len(PAL) == 128
json.dump({"count": 128, "colours": _pal["colours"], "colours_rgb": _pal["colours_rgb"],
           "note": "cycle28-b shared palette = cycle27-a palette_cycle21 canonical "
                   "(exact copy of colours); all output re-snapped; Pixel Snapper not used"},
          open(os.path.join(ROOT, "palette_cycle21.json"), "w"), indent=1)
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
# cycle27-A painted colours (shared with A by construction)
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

# ---------------- A painted leg / arm (shared with cycle27-A) ----------------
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
    elif state == "toe": heel_y, toe_y = sole-54, sole-8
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

def paint_grip_hand(dr, fist, blade_dir, side_sign, dark=False):
    """Fist WRAPPED over the grip (body layer): palm heel behind grip,
    4 finger bands curling ACROSS the grip axis (visible over the handle,
    separated by creases, knuckle bumps, gold fingertip trim), opposed
    thumb locking over the fingers. Weapon grip is erased under this mask
    so the wrap reads in composite."""
    glove = BOOT_DK if dark else GLOVE
    hi = DRESS_SH if dark else DRESS_HI
    gold = GOLD_DK if dark else GOLD
    F = np.array(fist, float); U = _unit(blade_dir); V = np.array([-U[1], U[0]])
    if V[0]*side_sign < 0: V = -V
    P = lambda v: tuple(v)
    # palm heel / back of hand behind grip
    heel = F - U*15
    palm = [heel-U*10-V*13, heel+U*10-V*14, F+U*15-V*11, F+U*14+V*6,
            heel+U*4+V*13, heel-U*12+V*10]
    dr.polygon([P(q) for q in palm], fill=glove, outline=OUTLINE, width=2)
    seg_poly(dr, P(heel-U*8-V*6), P(F+U*11-V*6), 9, 11, hi)
    seg_poly(dr, P(heel-U*6+V*8), P(F+U*10+V*5), 7, 6, BOOT_DK)
    # 4 fingers wrapping across grip: base knuckle -> across -> fingertip tuck
    for t, ln in [(14, 34), (5, 38), (-4, 35), (-13, 27)]:
        c = F + U*t
        p0 = c - V*ln*0.55 - U*4      # knuckle side
        p1 = c - V*ln*0.12 + U*0      # over the grip
        p2 = c + V*ln*0.30 + U*5      # curling down far side
        p3 = c + V*ln*0.46 + U*11     # fingertip tucked
        limb(dr, P(p0), P(p1), 11.5, 10.5, glove, hi)
        limb(dr, P(p1), P(p2), 10.5, 8.5, glove, hi)
        limb(dr, P(p2), P(p3), 8.5, 5.5, glove, hi)
        dr.ellipse([p0[0]-5, p0[1]-5, p0[0]+5, p0[1]+5], fill=glove, outline=OUTLINE, width=1)
        dr.ellipse([p0[0]-2.5, p0[1]-3, p0[0]+2, p0[1]+1], fill=hi)   # knuckle light
        for q in (p1, p2):            # joint creases across finger
            dr.line([P(q-U*4.5), P(q+U*4.5)], fill=BOOT_DK, width=2)
        dr.ellipse([p3[0]-2, p3[1]-2, p3[0]+2, p3[1]+2], fill=gold)   # fingertip trim
        dr.line([P(c-V*ln*0.4-U*4), P(c+V*ln*0.2+U*3)], fill=hi, width=2)  # wrap highlight
    # thumb opposed, locking diagonally over finger bases
    tpath = [F-U*19-V*13, F-U*10-V*16, F-U*0-V*14, F+U*9-V*10, F+U*16-V*5]
    for a, b, w1, w2 in zip(tpath[:-1], tpath[1:], [11, 10.5, 9, 7.5], [10.5, 9, 7.5, 5.5]):
        limb(dr, P(a), P(b), w1, w2, glove, hi)
    dr.ellipse([tpath[-1][0]-2.4, tpath[-1][1]-2.4, tpath[-1][0]+2.4, tpath[-1][1]+2.4], fill=gold)
    dr.line([P(F-U*15+V*12), P(F+U*13+V*10)], fill=gold, width=2)

def paint_arm(body, shoulder, elbow, fist, blade_dir, side_sign, dark=False):
    """Cycle27-A shared painted arm: deltoid cap -> bicep bulge -> elbow
    knob+crease -> glove cuff flare -> tapered forearm -> narrow wrist ->
    fist wrapped on grip. Highlight/core-shadow/rim + paint strokes."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    skin = SKIN_SH if dark else SKIN
    skin_hi = SKIN if dark else col((254, 253, 251))
    skin_sh = SKIN_DK if dark else SKIN_EDGE
    glove = BOOT_DK if dark else GLOVE
    glove_hi = DRESS_SH if dark else DRESS_HI
    gold = GOLD_DK if dark else GOLD
    u1 = _unit((elbow[0]-shoulder[0], elbow[1]-shoulder[1])); perp1 = (-u1[1], u1[0])
    bulge = _add(lerp(shoulder, elbow, 0.34), perp1, 5)
    mid = _add(lerp(shoulder, elbow, 0.66), perp1, 2)
    limb(dr, shoulder, bulge, 36, 33, skin)
    limb(dr, bulge, mid, 33, 26, skin)
    limb(dr, mid, elbow, 26, 20, skin)
    dr.ellipse([shoulder[0]-18, shoulder[1]-16, shoulder[0]+18, shoulder[1]+19],
               fill=skin, outline=OUTLINE, width=2)
    dr.ellipse([shoulder[0]-13, shoulder[1]-13, shoulder[0]+4, shoulder[1]+4], fill=skin_hi)
    dr.arc([shoulder[0]-17, shoulder[1]-15, shoulder[0]+17, shoulder[1]+18],
           start=20, end=150, fill=skin_sh, width=4)
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.12), perp1, -8),
             _add(lerp(shoulder, elbow, 0.88), perp1, -4), 9, 5, skin_hi)
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.10), perp1, 2),
             _add(lerp(shoulder, elbow, 0.90), perp1, 1), 7, 5, SKIN_SH if not dark else SKIN_DK)
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.08), perp1, 11),
             _add(lerp(shoulder, elbow, 0.94), perp1, 6), 9, 6, skin_sh)
    dr.line([_add(lerp(shoulder, elbow, 0.15), perp1, -14),
             _add(lerp(shoulder, elbow, 0.85), perp1, -9)],
            fill=col((254,253,251)) if not dark else SKIN, width=2)
    for t, off, ln in ((0.22,-4,20),(0.42,6,24),(0.60,-6,18),(0.78,4,16)):
        a = _add(lerp(shoulder, elbow, t), perp1, off)
        dr.line([a, _add(a, u1, ln)], fill=skin_sh if off > 0 else skin_hi, width=2)
    dr.ellipse([elbow[0]-9, elbow[1]-9, elbow[0]+9, elbow[1]+9], fill=skin, outline=OUTLINE, width=2)
    dr.ellipse([elbow[0]-5, elbow[1]-6, elbow[0]+3, elbow[1]+2], fill=skin_hi)
    dr.line([_add(elbow, perp1, -8), _add(elbow, perp1, 8)], fill=skin_sh, width=3)
    u2 = _unit((fist[0]-elbow[0], fist[1]-elbow[1])); perp2 = (-u2[1], u2[0])
    cuff = _add(elbow, u2, 14); wrist = _add(fist, u2, -26)
    fmid = _add(lerp(cuff, wrist, 0.45), perp2, 2)
    limb(dr, cuff, fmid, 31, 26, glove)
    limb(dr, fmid, wrist, 26, 19, glove)
    seg_poly(dr, _add(lerp(cuff, wrist, 0.08), perp2, -7),
             _add(lerp(cuff, wrist, 0.92), perp2, -4), 8, 5, glove_hi)
    seg_poly(dr, _add(lerp(cuff, wrist, 0.06), perp2, 10),
             _add(lerp(cuff, wrist, 0.94), perp2, 6), 8, 5, BOOT_DK)
    dr.line([_add(lerp(cuff, wrist, 0.12), perp2, -13),
             _add(lerp(cuff, wrist, 0.88), perp2, -8)],
            fill=col((150,128,96)) if not dark else GOLD_DK, width=2)
    for t, off, ln in ((0.25,4,22),(0.5,-5,20),(0.72,3,16)):
        a = _add(lerp(cuff, wrist, t), perp2, off)
        dr.line([a, _add(a, u2, ln)], fill=glove_hi if off < 0 else BOOT_DK, width=2)
    seg_poly(dr, _add(elbow, u2, 8), _add(elbow, u2, 18), 35, 34, GOLD_DK)
    seg_poly(dr, _add(elbow, u2, 11), _add(elbow, u2, 15.5), 35, 34, gold)
    seg_poly(dr, _add(wrist, u2, -7), _add(wrist, u2, 0), 23, 22, GOLD_DK)
    seg_poly(dr, _add(wrist, u2, -5), _add(wrist, u2, -2), 23, 22, gold)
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

def draw_speed_streaks(dr, fist, blade_dir, side_sign):
    """Straight speed streaks parallel to blade axis, trailing the slash.
    Clearly effects, never a curved blade/scythe."""
    U = _unit(blade_dir); V = np.array([-U[1], U[0]])
    if V[0]*side_sign < 0: V = -V
    F = np.array(fist, float)
    for off, back, ln, wd, c in [(20, -34, 62, 3.5, ARC), (32, -52, 46, 2.5, ARC_SH)]:
        a = F + U*(back) + V*off; b = a + U*ln
        seg_poly(dr, tuple(a), tuple(b), wd, 1.5, c)

# ---------------- pose warp (lean / crouch / striker shift) ----------------
# frame: crouch, lean_fwd, striker_shift(lateral, sign applied), expand
FRAME_POSE = [(4, 4, 0, 0.0), (20, -14, -8, 0.0), (38, 34, 22, 0.05),
              (38, 34, -22, 0.05), (12, 14, 0, 0.02), (6, 6, 4, 0.0)]
def disp(x, y, d, f, layer="body"):
    F = np.array(FACING[d], float)
    crouch, lean, shift, expand = FRAME_POSE[f]
    x = np.asarray(x, float); y = np.asarray(y, float)
    w = np.clip((520-y)/300, 0, 1); w = w*w*(3-2*w)          # upper body weight
    foot_taper = np.clip((736-y)/220, 0, 1)
    cx = TORSO[d][0]
    dx = F[0]*lean*w + shift*abs(F[1])*w + (x-cx)*expand*w*(1 if F[1] > 0 else 0.4)
    dy = F[1]*lean*0.16*w + crouch*np.interp(y, [0, 260, 470, 620, 736], [1, 1, 0.82, 0.22, 0])
    if layer == "scarf":
        lagw = np.clip((y-280)/380, 0, 1)
        lag = {0: 4, 1: -16, 2: 26, 3: 26, 4: 10, 5: 2}[f]
        dx = dx - F[0]*lag*lagw - shift*0.55*lagw
        dy = dy + abs(lag)*0.14*lagw
    if layer == "halo":
        dx = F[0]*lean*0.9 + shift*abs(F[1])*0.8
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

def closed_skirt(body, d, cx, f, lag=0):
    """CLOSED layered skirt over both thighs (cycle28): no centre
    trapezoid, no open slit, no skin window. Front/diag: wide curved
    apron panel (waist -> rounded-point hem over thighs) + overlapping
    side panels; back: cycle27-A layered side/inner panels over dark
    under-skirt; side: narrow wrap panel. Panel swings with lag."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    crouch = FRAME_POSE[f][0]
    top = 400 + int(crouch*0.55)
    sw = lag  # hem swing
    if d in BACK:
        dr.polygon([(cx-66, top-8), (cx+66, top-8), (cx+42+sw, 600), (cx+sw, 642), (cx-42+sw, 600)],
                   fill=DRESS_SH, outline=OUTLINE, width=2)
        for i in range(6):
            x = cx-46+i*18
            dr.line([(x, top+8), (cx+sw+(x-cx)*0.45, 612)], fill=BOOT_DK, width=4)
            dr.line([(x+6, top+8), (cx+sw+(x-cx)*0.45+5, 600)], fill=DRESS, width=2)
        for sgn in (-1, 1):
            pts = [(cx+sgn*94, top), (cx+sgn*46, top+12), (cx+sgn*52+sw, 542),
                   (cx+sgn*68+sw, 662), (cx+sgn*96, 550)]
            _cloth_panel(dr, pts, col((46, 42, 56)), hi_side=sgn)
            dr.line([(cx+sgn*52+sw, 542), (cx+sgn*68+sw, 662)], fill=LINING, width=5)
            dr.line([(cx+sgn*96, 550), (cx+sgn*68+sw, 662)], fill=GOLD_DK, width=3)
        for sgn, tip_y, tip_x in ((-1, 618, 30), (1, 592, 38)):
            pts = [(cx+sgn*58, top-4), (cx+sgn*10, top+6), (cx+sgn*14+sw, 514),
                   (cx+sgn*tip_x+sw, tip_y), (cx+sgn*60, 518)]
            _cloth_panel(dr, pts, col((34, 30, 44)), hi_side=-sgn)
            dr.line([(cx+sgn*14+sw, 514), (cx+sgn*tip_x+sw, tip_y)], fill=LINING, width=5)
            dr.line([(cx+sgn*60, 518), (cx+sgn*tip_x+sw, tip_y)], fill=GOLD_DK, width=3)
    elif d in ("e", "w"):
        mx = 1 if d == "e" else -1
        pts = [(cx-mx*58, top), (cx+mx*52, top+4), (cx+mx*44+sw, 520),
               (cx+mx*6+sw, 624), (cx-mx*46+sw, 548)]
        _cloth_panel(dr, pts, col((38, 34, 48)), hi_side=mx)
        dr.line([(cx+mx*44+sw, 520), (cx+mx*6+sw, 624)], fill=LINING, width=5)
        dr.line([(cx-mx*46+sw, 548), (cx+mx*6+sw, 624)], fill=GOLD_DK, width=3)
        pts2 = [(cx-mx*62, top+6), (cx-mx*24, top+14), (cx-mx*30+sw, 500),
                (cx-mx*58+sw, 640), (cx-mx*84, 520)]
        _cloth_panel(dr, pts2, col((30, 27, 40)), hi_side=-mx)
        dr.line([(cx-mx*84, 520), (cx-mx*58+sw, 640)], fill=GOLD_DK, width=3)
    else:
        # side panels first (under apron), idle length
        for sgn in (-1, 1):
            pts = [(cx+sgn*96, top+2), (cx+sgn*52, top+14), (cx+sgn*58+sw, 536),
                   (cx+sgn*74+sw, 656), (cx+sgn*100, 544)]
            _cloth_panel(dr, pts, col((42, 38, 52)), hi_side=sgn)
            dr.line([(cx+sgn*100, 544), (cx+sgn*74+sw, 656)], fill=GOLD_DK, width=3)
            dr.line([(cx+sgn*58+sw, 536), (cx+sgn*74+sw, 656)], fill=LINING, width=4)
        # centre apron: curved top joined at waist, overlaps BOTH thighs,
        # rounded point hem - closes the slit completely
        apron = [(cx-78, top-6), (cx-40, top+16), (cx, top+24), (cx+40, top+16),
                 (cx+78, top-6), (cx+66+sw, 500), (cx+38+sw, 572), (cx+sw, 602),
                 (cx-38+sw, 572), (cx-66+sw, 500)]
        _cloth_panel(dr, apron, col((36, 32, 46)), hi_side=1)
        dr.line([(cx-66+sw, 500), (cx-38+sw, 572), (cx+sw, 602), (cx+38+sw, 572), (cx+66+sw, 500)],
                fill=LINING, width=5, joint="curve")
        dr.line([(cx-60+sw, 492), (cx-34+sw, 560), (cx+sw, 588), (cx+34+sw, 560), (cx+60+sw, 492)],
                fill=GOLD_DK, width=3, joint="curve")
        # centre fold + gold waist trim (curved, follows dress point)
        dr.line([(cx, top+26), (cx+sw//2, 500), (cx+sw, 588)], fill=DRESS_SH, width=4)
        dr.line([(cx-70, top+2), (cx, top+30), (cx+70, top+2)], fill=GOLD_DK, width=4, joint="curve")
        dr.line([(cx-70, top-2), (cx, top+24), (cx+70, top-2)], fill=GOLD, width=2, joint="curve")
    # waist sash joining skirt to torso (covers all top joins, no flat cut)
    _sw = 52 if d in ("e", "w") else 82
    dr.polygon([(cx-_sw, top-14), (cx+_sw, top-14), (cx+_sw-14, top+14), (cx, top+28), (cx-_sw+14, top+14)],
               fill=DRESS, outline=OUTLINE, width=2)
    dr.line([(cx-_sw, top-6), (cx, top+8), (cx+_sw, top-6)], fill=GOLD_DK, width=4, joint="curve")
    return np.array(im)

_base = {}
for d in DIRS:
    src = {k: load(os.path.join(A27, "idle", d, "layers",
           f"elyra_idle_{d}_f0_{k}_512x768.png"))
           for k in ["body", "core", "scarf", "halo"]}
    panel = extract_panel(src["body"], d)
    body = erase_arms(src["body"], d)
    _base[d] = (body, src["scarf"], src["halo"], src["core"], panel,
                int((src["scarf"][..., 3] > 0).sum()))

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
    body0, scarf0, halo0, core0, panel0, scarf_idle_px = _base[d]
    for f in range(6):
        body = warp(body0, d, f, "body")
        scarf = warp(scarf0, d, f, "scarf")
        halo = warp(halo0, d, f, "halo")
        if d == "ne": halo = np.roll(halo, -12, axis=0); halo[-12:] = 0
        core = warp(core0, d, f, "core")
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
        for i in order:
            L = legs[i]
            body = paint_leg(body, L["hip"], L["knee"], L["ankle"], L["sole"],
                             L["toe_dir"], L["state"], dark=(i != order[-1]),
                             scale=L["scale"], boot_frac=0.18)
        lag = int(-FRAME_POSE[f][2]*0.9)
        body = paste_panel_outer(body, panel, d, dx=int(FRAME_POSE[f][2]*abs(FACING[d][1])*0.6), lag=lag)
        body = closed_skirt(body, d, cxp, f, lag=lag)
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
        for i in order:  # crack glow on both daggers, every frame
            draw_crack_glow(edr, arms[i][2], arms[i][3])
        if f in (2, 3):
            st = 1 if f == 2 else 0
            sh, el, fi, bd, sgn = arms[st]
            draw_speed_streaks(edr, fi, bd, sgn)
        effects = np.array(eim)
        effects[ndimage.binary_dilation(hand_mask, iterations=2)] = 0
        # full scarf in scarf layer; purple nowhere else (move, don't recolour)
        body, scarf, halo, core = snap(body), snap(scarf), snap(halo), snap(core)
        weapon, effects = snap(weapon), snap(effects)
        for lay in (body, core, halo, weapon, effects):
            pm = purple_mask(lay)
            if pm.any():
                if lay is body:
                    scarf[pm] = lay[pm]      # purple trim joins scarf layer, same coords
                lay[pm] = 0 if lay is not body else lay[pm]
                if lay is body: lay[pm] = 0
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
        if c["centre_slit_skin_px"] > 40: fail(f"{base} centre slit skin {c['centre_slit_skin_px']}")
        if d not in ("e", "w") and c["centre_gap_transparent_px"] > 60: fail(f"{base} centre gap {c['centre_gap_transparent_px']}")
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

# ---------------- portraits: PAINTED bust, face repainted per expression ----------------
EXPR = [("01", "cold-android", "H0 full"), ("02", "curious", "H1 hairline"),
        ("03", "gentle", "H2 cracked"), ("04", "hurt", "H2/H3 chip"),
        ("05", "determined", "H3 segment missing"), ("06", "wonder", "H3 fractured"),
        ("07", "grief", "H3/H4 half"), ("08", "human-smile", "H4 broken/gone")]
HALO_GAPS = [[], [(-160,-148)], [(-168,-152),(-38,-24)], [(-172,-150),(-30,-12)],
             [(-178,-128)], [(-180,-158),(-104,-78),(-16,0)], [(-180,-116),(-52,-8)], None]
EYE = col((205,30,44)); EYE_DK = col((122,10,22)); MOUTH = col((146,102,44))
BLUSH = col((238,170,150))

def portrait_base():
    """Painted bust from cycle27-A idle-s BODY+SCARF layers only (halo
    layer excluded, so no forehead line exists to remove). Upscale, then
    paint: hair strands, scarf folds, dress folds, repainted arms to the
    bust edge, tapered scarf tail (not the sprite slab)."""
    body = load(os.path.join(A27, "idle", "s", "layers", "elyra_idle_s_f0_body_512x768.png"))
    scarf = load(os.path.join(A27, "idle", "s", "layers", "elyra_idle_s_f0_scarf_512x768.png"))
    comp = body.copy(); m = scarf[..., 3] > 0; comp[m] = scarf[m]
    crop = Image.fromarray(comp).crop((158, 14, 362, 306))   # 204x292
    bust = crop.resize((512, 720), Image.LANCZOS)
    a = np.array(bust); a[a[..., 3] < 110] = 0; a[a[..., 3] >= 110, 3] = 255
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    # dress extension to bust bottom
    dr.polygon([(92, 540), (420, 540), (456, 720), (56, 720)], fill=DRESS)
    dr.polygon([(92, 540), (256, 540), (256, 720), (56, 720)], fill=DRESS_SH)
    im.alpha_composite(Image.fromarray(a))
    dr = ImageDraw.Draw(im)
    # erase sprite scarf-tail slab (right) + old arms below shoulder, repaint
    a = np.array(im)
    purp = purple_mask(a); yy = np.mgrid[0:720, 0:512][0]; xx = np.mgrid[0:720, 0:512][1]
    a[(xx > 392) & (yy > 360) & (a[...,3] > 0)] = 0  # old tail slab + skirt panel
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    # tapered scarf tail ribbon over right shoulder
    tail = [(398, 372), (424, 470), (430, 580), (418, 690), (398, 640), (392, 500), (386, 400)]
    dr.polygon(tail, fill=col((50,34,76)), outline=col((36,22,58)), width=2)
    for off, c, w in [(-12, col((42,28,66)), 5), (2, col((76,52,108)), 3), (13, col((42,28,66)), 4)]:
        dr.line([(404+off, 390), (416+off, 520), (410+off, 660)], fill=c, width=w)
    dr.polygon([(398, 640), (418, 690), (406, 716), (392, 668)], fill=col((42,28,66)))
    # repainted arms: deltoid -> upper arm -> glove forearm to bust edge
    for sgn, shx in [(-1, 104), (1, 408)]:
        elx = shx + sgn*10; wrx = shx + sgn*4
        limb(dr, (shx, 408), (elx, 556), 54, 40, SKIN)
        seg_poly(dr, (shx-sgn*12, 424), (elx-sgn*9, 544), 13, 9, col((254,253,251)))
        seg_poly(dr, (shx+sgn*15, 424), (elx+sgn*11, 544), 13, 9, SKIN_DK)
        dr.ellipse([shx-26, 392, shx+26, 446], fill=SKIN, outline=OUTLINE, width=2)
        dr.ellipse([shx-18, 398, shx+4, 424], fill=col((254,253,251)))
        dr.ellipse([elx-15, 542, elx+15, 572], fill=SKIN, outline=OUTLINE, width=2)
        limb(dr, (elx, 566), (wrx, 716), 46, 38, GLOVE)
        seg_poly(dr, (elx-sgn*10, 580), (wrx-sgn*8, 706), 11, 8, DRESS_HI)
        seg_poly(dr, (elx, 560), (elx, 578), 52, 50, GOLD_DK)
        seg_poly(dr, (elx, 565), (elx, 573), 52, 51, GOLD)
    a = np.array(im)
    rgb = a[..., :3].astype(int); op = a[..., 3] > 0
    hair = op & (rgb.min(2) > 145) & (yy < 400)
    purp = purple_mask(a)
    dress = op & (rgb.max(2) < 95) & (yy > 360) & (xx > 130) & (xx < 382)
    def strokes(mask, lines, colour, width):
        lay = Image.new("RGBA", (512, 720), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for pts in lines: ld.line(pts, fill=colour, width=width, joint="curve")
        la = np.array(lay); m2 = (la[..., 3] > 0) & mask; a[m2] = la[m2]
    rng = np.random.default_rng(28)
    hl = []
    for i in range(30):
        x = 104 + i*10.5 + rng.uniform(-4, 4); y0 = 78 + abs(x-256)*0.40 + rng.uniform(-10, 10)
        hl.append([(x, y0), (x+(x-256)*0.13, y0+96), (x+(x-256)*0.20, y0+196)])
    strokes(hair, hl[::3], col((202,202,211)), 2)
    strokes(hair, hl[1::6], col((234,227,225)), 2)
    sc = [[(124+i*17, 398+((i*37) % 54)), (214+i*10, 456+((i*29) % 36)), (332, 474+((i*23) % 40))]
          for i in range(13)]
    strokes(purp, sc[::2], col((52,32,80)), 5)
    strokes(purp, sc[1::2], col((118,76,152)), 3)
    df = [[(158+i*26, 486), (152+i*27, 604), (148+i*28, 716)] for i in range(8)]
    strokes(dress, df[::2], DRESS_HI, 3)
    strokes(dress, df[1::2], BOOT_DK, 4)
    return snap(a)

def portrait_halo(idx):
    """UPPER ARC ONLY - no lower arc, so no line across forehead/hair."""
    im = Image.new("RGBA", (512, 720), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    gaps = HALO_GAPS[idx]
    if gaps is None:
        dr.arc([196, 16, 244, 62], 180, 320, fill=col((246,171,27)), width=6)
        dr.arc([282, 12, 326, 54], 215, 355, fill=col((246,171,27)), width=6)
        return snap(np.array(im))
    for wdt, c in [(7, col((146,102,44))), (5, col((246,171,27))), (2, col((255,204,40)))]:
        dr.arc([142, 2, 370, 78], 178, 362, fill=c, width=wdt)
    a = np.array(im)
    yy, xx = np.mgrid[0:720, 0:512]
    ang = np.degrees(np.arctan2((yy-40)/38.0, (xx-256)/114.0))
    for g0, g1 in gaps:
        a[(ang >= g0) & (ang <= g1)] = 0
    a[44:] = 0   # hard guarantee: nothing at forehead height
    return snap(a)

# sprite eye anchors mapped through crop (measured red-iris centroids)
EYE_L, EYE_R, MOUTH_C = (213, 258), (296, 260), (256, 316)
# aperture, iris_r, iris_dx, iris_dy, brow_y, brow_angle, mouth, blush, tear, tilt
EXPR_P = {
 "cold-android": dict(ap=0.55, ir=10, idx=0, idy=1, brow=-30, bang=2, mouth="flat", blush=0, tear=0, tilt=0),
 "curious":      dict(ap=1.05, ir=12, idx=4, idy=-1, brow=-40, bang=-7, mouth="o_small", blush=1, tear=0, tilt=3),
 "gentle":       dict(ap=0.42, ir=10, idx=0, idy=2, brow=-33, bang=6, mouth="smile", blush=2, tear=0, tilt=0),
 "hurt":         dict(ap=0.16, ir=8, idx=0, idy=2, brow=-26, bang=-13, mouth="grit", blush=0, tear=1, tilt=0),
 "determined":   dict(ap=0.62, ir=10, idx=0, idy=0, brow=-27, bang=-14, mouth="set", blush=0, tear=0, tilt=0),
 "wonder":       dict(ap=1.12, ir=13, idx=0, idy=-4, brow=-44, bang=8, mouth="o", blush=2, tear=0, tilt=0),
 "grief":        dict(ap=0.5, ir=10, idx=0, idy=4, brow=-36, bang=15, mouth="frown", blush=0, tear=2, tilt=0),
 "human-smile":  dict(ap=0.45, ir=10, idx=2, idy=1, brow=-34, bang=7, mouth="smile_asym", blush=2, tear=0, tilt=2),
}
def expr_edit(a, idx):
    """Erase ALL original features, repaint ONE face per expression:
    single eye pair (single lid line each), brows, nose, mouth (no teeth
    grid), cheek planes - expression alters the whole face."""
    name = EXPR[idx][1]; P = EXPR_P[name]; tilt = P["tilt"]
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    # erase features: layered skin patch over brow/eye/nose/mouth zone
    for rx, ry, c in [(78, 86, col((229,199,165))), (72, 80, SKIN_SH), (62, 70, SKIN)]:
        dr.ellipse([256-rx, 272-ry, 256+rx, 272+ry], fill=c)
    # cheek planes + jaw shadow (paint, not lines)
    dr.polygon([(198, 282), (230, 272), (234, 322), (208, 338)], fill=SKIN_SH)
    dr.polygon([(314, 282), (282, 272), (278, 322), (304, 338)], fill=SKIN_SH)
    dr.arc([216, 304, 296, 360], 25, 155, fill=SKIN_DK, width=5)
    # hair fringe repainted as solid pointed shape over patch top (bob)
    fringe = [(182, 238), (190, 196), (222, 178), (256, 172), (292, 178),
              (324, 198), (332, 240), (312, 216), (296, 236), (278, 212),
              (258, 232), (240, 210), (222, 234), (204, 214)]
    dr.polygon(fringe, fill=col((234,227,225)))
    for fx in range(204, 316, 22):
        dr.line([(fx, 190), (fx+8, 220)], fill=col((202,202,211)), width=3)
    if P["blush"]:
        for cx in (208, 304):
            for r, c in [(11, col((242,190,168))), (7, BLUSH)]:
                dr.ellipse([cx-r, 298-r//2, cx+r, 298+r//2], fill=c)
    # nose: soft shadow + tip
    dr.line([(258+tilt, 274), (254+tilt, 298)], fill=SKIN_DK, width=3)
    dr.arc([246+tilt, 292, 266+tilt, 306], 20, 160, fill=SKIN_EDGE, width=3)
    for (ex0, ey), sgn in [(EYE_L, -1), (EYE_R, 1)]:
        ex = ex0 + tilt + (2 if name == "curious" and sgn > 0 else 0)
        ap = P["ap"]; ew, eh = 23, max(3.5, 13*ap)
        # almond eye white + iris (ONE pair, at sprite anchors)
        dr.polygon([(ex-ew, ey), (ex-ew*0.4, ey-eh), (ex+ew*0.4, ey-eh),
                    (ex+ew, ey), (ex+ew*0.4, ey+eh*0.72), (ex-ew*0.4, ey+eh*0.72)],
                   fill=col((254,253,251)))
        ir = P["ir"]; ix, iy = ex+P["idx"], ey+P["idy"]
        dr.ellipse([ix-ir, iy-ir, ix+ir, iy+ir], fill=EYE, outline=EYE_DK, width=2)
        dr.ellipse([ix-ir*0.42, iy-ir*0.55, ix+ir*0.42, iy+ir*0.55], fill=OUTLINE)
        dr.ellipse([ix+2, iy-ir*0.72, ix+7, iy-ir*0.72+5], fill=col((254,253,251)))
        # clip iris to aperture with skin lids top/bottom (single lid lines)
        dr.polygon([(ex-ew-2, ey-eh-14), (ex+ew+2, ey-eh-14), (ex+ew, ey-eh*0.25),
                    (ex, ey-eh-2), (ex-ew, ey-eh*0.25)], fill=SKIN)
        dr.polygon([(ex-ew-2, ey+eh*0.72+12), (ex+ew+2, ey+eh*0.72+12),
                    (ex+ew, ey+eh*0.72), (ex, ey+eh*0.95), (ex-ew, ey+eh*0.72)], fill=SKIN_SH)
        # ONE upper lash line + faint lower line
        dr.line([(ex-ew, ey+1), (ex-ew*0.4, ey-eh), (ex+ew*0.4, ey-eh), (ex+ew, ey+1)],
                fill=OUTLINE, width=4, joint="curve")
        dr.line([(ex-ew*0.7, ey+eh*0.78), (ex, ey+eh*0.95), (ex+ew*0.7, ey+eh*0.78)],
                fill=SKIN_EDGE, width=2, joint="curve")
        # brow: angle/height per expression (asym for curious/human)
        by = ey + P["brow"] + (-5 if name in ("curious", "human-smile") and sgn > 0 else 0)
        ba = P["bang"]*sgn
        dr.line([(ex-ew-2, by+ba*0.4), (ex, by-3), (ex+ew+2, by-ba*0.4)],
                fill=col((70,62,80)), width=4, joint="curve")
        dr.line([(ex-ew-2, by+ba*0.4), (ex, by-3), (ex+ew+2, by-ba*0.4)],
                fill=col((104,94,116)), width=2, joint="curve")
    if P["tear"]:
        tx = EYE_L[0]-8+tilt
        dr.line([(tx, EYE_L[1]+14), (tx-3, 308)], fill=col((150,205,255)), width=4)
        dr.ellipse([tx-6, 306, tx+1, 318], fill=col((150,205,255)))
        if P["tear"] > 1:
            tx2 = EYE_R[0]+8+tilt
            dr.line([(tx2, EYE_R[1]+14), (tx2+3, 302)], fill=col((150,205,255)), width=4)
    mx, my = MOUTH_C[0]+tilt, MOUTH_C[1]
    m = P["mouth"]
    if m == "flat": dr.line([(mx-15, my), (mx+15, my)], fill=MOUTH, width=4)
    elif m == "set":
        dr.line([(mx-16, my+1), (mx+16, my-1)], fill=MOUTH, width=5)
        dr.line([(mx-16, my+7), (mx+16, my+7)], fill=SKIN_DK, width=3)
    elif m == "o_small":
        dr.ellipse([mx-7, my-6, mx+7, my+9], fill=EYE_DK, outline=MOUTH, width=3)
    elif m == "o":
        dr.ellipse([mx-10, my-8, mx+10, my+13], fill=EYE_DK, outline=MOUTH, width=3)
        dr.ellipse([mx-5, my+3, mx+5, my+11], fill=col((205,30,44)))
    elif m == "smile":
        dr.arc([mx-22, my-14, mx+22, my+16], 18, 162, fill=MOUTH, width=5)
        dr.line([(mx-14, my+9), (mx+14, my+9)], fill=BLUSH, width=3)
    elif m == "smile_asym":
        dr.arc([mx-20, my-16, mx+24, my+14], 12, 150, fill=MOUTH, width=5)
        dr.line([(mx+20, my-2), (mx+27, my-7)], fill=SKIN_EDGE, width=3)  # cheek crease
    elif m == "grit":   # gritted: dark mouth + ONE teeth band, NO grid
        dr.polygon([(mx-19, my-5), (mx+19, my-5), (mx+15, my+9), (mx-15, my+9)],
                   fill=EYE_DK, outline=MOUTH, width=3)
        dr.rectangle([mx-16, my-4, mx+16, my+2], fill=col((254,253,251)))
        dr.line([(mx-16, my+2), (mx+16, my+2)], fill=OUTLINE, width=2)
    elif m == "frown":
        dr.arc([mx-18, my-4, mx+18, my+24], 205, 335, fill=MOUTH, width=5)
    # chin shadow under mouth
    dr.arc([mx-24, my+8, mx+24, my+34], 30, 150, fill=SKIN_SH, width=4)
    return snap(np.array(im))

pbase = portrait_base()
for idx, (num, name, stage) in enumerate(EXPR):
    base = expr_edit(pbase.copy(), idx)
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
    # face checks: single red-iris pair, no forehead gold line
    rgb = comp[..., :3].astype(int)
    red = (comp[..., 3] > 0) & (rgb[..., 0] > 110) & (rgb[..., 0] > rgb[..., 1]+70) & (rgb[..., 2] < 110)
    # ONE iris per eye box; no red anywhere else in face zone (no duplicates)
    eye_boxes = [(228, 292, 182, 244), (228, 292, 268, 330)]
    sizes = [int(red[y0:y1, x0:x1].sum()) for y0, y1, x0, x1 in eye_boxes]
    face_zone = red[205:292, 165:350].copy()  # above mouth
    for y0, y1, x0, x1 in eye_boxes: face_zone[y0-205:y1-205, x0-165:x1-165] = False
    stray_red = int(face_zone.sum())
    brgb = base[..., :3].astype(int)
    gold_fore = int(((base[50:230, 170:345, 3] > 0) & (brgb[50:230, 170:345, 0] > 150) &
                     (brgb[50:230, 170:345, 1] > 95) & (brgb[50:230, 170:345, 2] < 115)).sum())
    checks["portraits"][name] = {"recon_exact": bool(np.array_equal(rec, comp)),
                                 "halo_px": int(m.sum()),
                                 "purple_px": int(purple_mask(comp).sum()),
                                 "iris_px_per_eye": sizes, "stray_face_red_px": stray_red,
                                 "forehead_gold_px": gold_fore}
    if not np.array_equal(rec, comp): fail(f"portrait {name} recon")
    if min(sizes) < 15 or stray_red > 60: fail(f"portrait {name} duplicate/missing eyes {sizes} stray {stray_red}")
    if gold_fore > 400: fail(f"portrait {name} forehead line {gold_fore}")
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
sheet([(f"{d} f{f}", atk(d, f)) for d in DIRS for f in range(6)], 6, 256, 384,
      "ELYRA ATTACK cycle28-b sequence ALL 8 DIRS f0 ready f1 coil f2 lunge-slashR f3 lunge-slashL f4 cross f5 recover",
      os.path.join(ROOT, "preview_attack_sequence_dark.png"))
sheet([(f"{d} f2", atk(d, 2)) for d in DIRS] + [(f"{d} f3", atk(d, 3)) for d in DIRS], 8, 256, 384,
      "ELYRA cycle28-b LUNGE f2/f3 all dirs - bent striker leg, extended trailing leg, larger crystal daggers, closed skirt",
      os.path.join(ROOT, "preview_attack_lunge_8dir_dark.png"))
sheet([(f"{d} f4 cross", atk(d, 4)) for d in DIRS], 8, 256, 384,
      "ELYRA cycle28-b cross at sternum f4 all dirs", os.path.join(ROOT, "preview_attack_cross_8dir_dark.png"))
# layers sheet s f2 + n f2
items = []
for d in ("s", "n"):
    for k in ["body", "core", "scarf", "halo", "weapon", "effects"]:
        items.append((f"{d} f2 {k}", load(os.path.join(ROOT, "attack", d, "layers",
                      f"elyra_attack_{d}_f2_{k}_512x768.png"))))
sheet(items, 6, 256, 384, "ELYRA cycle28-b layers s/n f2 - hands body only, dagger weapon only, crack glow effects, full scarf in scarf",
      os.path.join(ROOT, "preview_layers_dark.png"))
# grip zoom: crop around s f2 striker fist + reference
crop_items = []
for d, f in [("s", 2), ("se", 2), ("e", 2), ("s", 4)]:
    a = atk(d, f); fi = checks["attack"][f"elyra_attack_{d}_f{f}"]["joints"][1 if f == 2 else 0]["fist"]
    x, y = int(fi[0]), int(fi[1])
    crop = np.zeros((384, 256, 4), np.uint8)
    src = a[max(0, y-192):y+192, max(0, x-128):x+128]
    crop[:src.shape[0], :src.shape[1]] = src
    crop_items.append((f"{d} f{f} grip", crop))
sheet(crop_items, 4, 384, 576, "ELYRA cycle28-b grip zoom - larger faceted dagger, crack glow, fist wrapped over grip (body layer)",
      os.path.join(ROOT, "preview_grip_zoom_dark.png"))
# before/after 27-b -> 27-b
ba = []
for d, f in [("s", 2), ("se", 2), ("n", 2), ("e", 3)]:
    ba.append((f"27-b {d} f{f}", load(os.path.join(B27, "attack", d, f"elyra_attack_{d}_f{f}_512x768.png"))))
    ba.append((f"28-b {d} f{f}", atk(d, f)))
sheet(ba, 4, 320, 480, "ELYRA before/after cycle27-b -> cycle28-b (rebase cycle27-A idle, closed skirt, larger daggers, repainted arms)",
      os.path.join(ROOT, "preview_before_after_dark.png"))
# design sheet: A idle beside attack
ds = [(f"A idle {d}", load(os.path.join(A27, "idle", d, f"elyra_idle_{d}_f0_512x768.png"))) for d in ("s", "se", "e", "n")]
ds += [(f"28 atk {d} f2", atk(d, 2)) for d in ("s", "se", "e", "n")]
sheet(ds, 4, 320, 480, "ELYRA cycle28-b design sheet - cycle27-A idle identity beside cycle28 attack f2",
      os.path.join(ROOT, "preview_design_sheet_dark.png"))
# portraits
pitems = [(f"{num} {name} {stage}", load(os.path.join(ROOT, "portraits", "composite",
           f"elyra_expr{num}_{name}_512x720.png"))) for num, name, stage in EXPR]
sheet(pitems, 4, 384, 540, "ELYRA PORTRAITS cycle28-b - painted bust, face repainted per expression, upper-arc halo stages. Look NOT RUN",
      os.path.join(ROOT, "preview_portraits_dark.png"))
# GIFs all dirs
for d in DIRS:
    frames = [on_bg(atk(d, f), (256, 384)) for f in range(6)]
    frames[0].save(os.path.join(ROOT, f"preview_attack_{d}.gif"), save_all=True,
                   append_images=frames[1:], duration=180, loop=0)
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
}
json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks["summary"], indent=1))
print("failures:", checks["failures"])
