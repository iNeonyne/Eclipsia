#!/usr/bin/env python3
"""Elyra cycle27 lane B CANDIDATE: attack 8-dir + portraits.

Fixes vs cycle26-b, on cycle26-A idle f0 identity base (not cycle25):
- REAL front/diagonal lunge: hip drop+shift over striker, bent front leg
  (knee forward/out), extended trailing leg toe-planted, wide foot split,
  torso lean/expansion toward facing on slash frames.
- STRAIGHT short crystal daggers: straight spine+edge, straight ridge,
  grip/pommel/blade on ONE axis through the fist; no teeth, no cluster
  guard, no crescent scythe (effects = straight speed streaks).
- Legs/boots/skirt match cycle26-A: A paint_leg boot mass/gold diamond,
  A idle skirt panels restored (outer drapes, idle length), back centre
  panel closes butt window (skin 0 in centre box).
- Arms/hands = cycle26-A painted anatomy (pale upper arm, black glove
  forearm, gold bands, fingered glove hand curled on grip).
- Layers: forearms+hands BODY only (weapon grip erased under fingers so
  fingers read over grip), dagger WEAPON only, FULL scarf (wrap+tail+
  outline) in scarf layer, purple nowhere else.
- Portraits: repainted from the A sprite face itself (same eyes/bob/scarf
  by construction), expression edits + halo stages.
Shared palette = cycle26-A palette_cycle21 canonical exact copy.
6 layers body/core/scarf/halo/weapon/effects, recomposite exact master+cell.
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
A26 = os.path.join(EV, "elyra-cycle26-a")
B26 = os.path.join(EV, "elyra-cycle26-b")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}; FRONT = {"s", "se", "sw"}
FACING = {"s": (0, 1), "se": (.707, .707), "e": (1, 0), "ne": (.707, -.707),
          "n": (0, -1), "nw": (-.707, -.707), "w": (-1, 0), "sw": (-.707, .707)}
NEAR = {"s": 1, "se": 1, "sw": 1, "e": 1, "w": 0, "n": 1, "ne": 1, "nw": 0}
TORSO = {"s": (258, 62, 52, 78), "se": (285, 58, 50, 80), "e": (262, 38, 32, 55),
         "ne": (295, 55, 48, 82), "n": (258, 60, 50, 80), "nw": (238, 58, 50, 82),
         "w": (250, 38, 32, 55), "sw": (228, 58, 50, 80)}
PANEL_CX = {"s": 258, "se": 285, "e": 262, "ne": 282, "n": 258, "nw": 244, "w": 250, "sw": 228}
# cycle26-A idle arm anchors [side0, side1] (shoulder, elbow, hand)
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
BLADE_LEN = 68  # short, straight

_pal = json.load(open(os.path.join(A26, "palette_cycle21.json")))
PAL = np.array(_pal["colours_rgb"], dtype=np.int32)
assert len(PAL) == 128
json.dump({"count": 128, "colours": _pal["colours"], "colours_rgb": _pal["colours_rgb"],
           "note": "cycle27-b shared palette = cycle26-a palette_cycle21 canonical "
                   "(exact copy of colours); all output re-snapped; Pixel Snapper not used"},
          open(os.path.join(ROOT, "palette_cycle27.json"), "w"), indent=1)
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
# cycle26-A painted colours (shared with A by construction)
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

# ---------------- A painted leg / arm (shared with cycle26-A) ----------------
def paint_leg(body, hip, knee, ankle, sole, toe_dir, state, dark=False, scale=1.0, boot_frac=0.30):
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    boot_fill = BOOT_DK if dark else BOOT
    plate = BOOT if dark else BOOT_SH
    skin = SKIN_SH if dark else SKIN
    s = scale
    boot_top = lerp(hip, knee, boot_frac)
    limb(dr, hip, lerp(hip, knee, boot_frac+0.14), 62*s, 52*s, skin, SKIN if not dark else SKIN_SH)
    limb(dr, boot_top, knee, 58*s, 52*s, boot_fill, plate)
    limb(dr, knee, ankle, 52*s, 38*s, boot_fill, plate)
    off = (10*s if toe_dir >= 0 else -10*s)
    seg_poly(dr, (knee[0]+off, knee[1]+14), (ankle[0]+off*0.7, ankle[1]-10), 20*s, 14*s, plate)
    seg_poly(dr, (boot_top[0]-off*0.6, boot_top[1]+10), (ankle[0]-off*0.4, ankle[1]-8), 6*s, 5*s,
             BOOT_HI if not dark else BOOT_SH)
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
    return np.array(im)

def paint_grip_hand(dr, fist, blade_dir, side_sign, dark=False):
    """A glove hand curled on the grip: palm heel + 4 separated fingers
    wrapping across the grip axis + thumb. Painted in BODY layer only.
    Returns finger mask image array."""
    glove = BOOT_DK if dark else GLOVE
    hi = DRESS_SH if dark else DRESS_HI
    gold = GOLD_DK if dark else GOLD
    F = np.array(fist, float); U = _unit(blade_dir); V = np.array([-U[1], U[0]])
    if V[0]*side_sign < 0: V = -V
    heel = F - U*16
    palm = [heel-U*9-V*12, heel+U*9-V*13, F+U*13-V*10, F+U*12+V*7, heel+U*3+V*12, heel-U*11+V*9]
    dr.polygon([tuple(q) for q in palm], fill=glove, outline=OUTLINE, width=2)
    seg_poly(dr, tuple(heel-U*7-V*5), tuple(F+U*10-V*5), 9, 11, hi)
    for t, ln in [(13, 30), (4.5, 34), (-4, 31), (-12.5, 24)]:
        c = F + U*t
        p0 = c - V*ln*0.52 - U*3; p1 = c - V*ln*0.10 + U*1; p2 = c + V*ln*0.34 + U*6; p3 = c + V*ln*0.50 + U*11
        limb(dr, tuple(p0), tuple(p1), 10.5, 9.5, glove, hi)
        limb(dr, tuple(p1), tuple(p2), 9.5, 7.5, glove, hi)
        limb(dr, tuple(p2), tuple(p3), 7.5, 5.0, glove, hi)
        dr.ellipse([p3[0]-2, p3[1]-2, p3[0]+2, p3[1]+2], fill=gold)
        q = c + V*2
        dr.line([tuple(q-U*4), tuple(q+U*4)], fill=hi, width=3)  # knuckle highlight
    tpath = [F-U*18-V*12, F-U*9-V*15, F-U*0-V*13, F+U*8-V*9, F+U*14-V*4]
    for a, b, w1, w2 in zip(tpath[:-1], tpath[1:], [10.5, 10, 8.5, 7], [10, 8.5, 7, 5]):
        limb(dr, tuple(a), tuple(b), w1, w2, glove, hi)
    dr.line([tuple(F-U*14+V*11), tuple(F+U*12+V*9)], fill=gold, width=2)

def paint_arm(body, shoulder, elbow, fist, blade_dir, side_sign, dark=False):
    """cycle26-A paint_arm, hand = grip hand on dagger axis."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    skin = SKIN_SH if dark else SKIN
    skin_hi = SKIN if dark else col((254, 253, 251))
    skin_sh = SKIN_DK if dark else SKIN_EDGE
    glove = BOOT_DK if dark else GLOVE
    glove_hi = DRESS_SH if dark else DRESS_HI
    gold = GOLD_DK if dark else GOLD
    dr.ellipse([shoulder[0]-17, shoulder[1]-15, shoulder[0]+17, shoulder[1]+18],
               fill=skin, outline=OUTLINE, width=2)
    u1 = _unit((elbow[0]-shoulder[0], elbow[1]-shoulder[1])); perp1 = (-u1[1], u1[0])
    mid = _add(lerp(shoulder, elbow, 0.48), perp1, 3)
    limb(dr, shoulder, mid, 34, 28, skin)
    limb(dr, mid, elbow, 28, 20, skin)
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.10), perp1, -7),
             _add(lerp(shoulder, elbow, 0.90), perp1, -4), 8, 5, skin_hi)
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.08), perp1, 11),
             _add(lerp(shoulder, elbow, 0.92), perp1, 6), 10, 6, skin_sh)
    dr.ellipse([elbow[0]-8, elbow[1]-8, elbow[0]+8, elbow[1]+8], fill=skin)
    u2 = _unit((fist[0]-elbow[0], fist[1]-elbow[1])); perp2 = (-u2[1], u2[0])
    glove_top = _add(elbow, u2, 13); wrist = _add(fist, u2, -24)
    limb(dr, glove_top, wrist, 28, 20, glove)
    seg_poly(dr, _add(lerp(glove_top, wrist, 0.08), perp2, -6),
             _add(lerp(glove_top, wrist, 0.92), perp2, -4), 7, 5, glove_hi)
    seg_poly(dr, _add(lerp(glove_top, wrist, 0.06), perp2, 9),
             _add(lerp(glove_top, wrist, 0.94), perp2, 6), 8, 5, BOOT_DK)
    seg_poly(dr, _add(elbow, u2, 9), _add(elbow, u2, 17), 33, 32, GOLD_DK)
    seg_poly(dr, _add(elbow, u2, 11.5), _add(elbow, u2, 15), 33, 32, gold)
    seg_poly(dr, _add(wrist, u2, -6), _add(wrist, u2, 0), 24, 23, GOLD_DK)
    seg_poly(dr, _add(wrist, u2, -4.5), _add(wrist, u2, -1.5), 24, 23, gold)
    paint_grip_hand(dr, fist, blade_dir, side_sign, dark=dark)
    return np.array(im)

# ---------------- straight crystal dagger (weapon layer only) ----------------
def draw_dagger(dr, fist, direction):
    """STRAIGHT short crystal dagger. Grip, guard centre, ridge and tip all
    on one axis through the fist. Straight spine + straight edge tapering
    to the tip; two long facet planes; short straight guard bar; small
    collinear crystal pommel. No teeth/cluster/curve."""
    U = _unit(direction); V = np.array([-U[1], U[0]])
    F = np.array(fist, float)
    guard = F + U*19; tip = guard + U*BLADE_LEN; pom = F - U*36
    P = lambda v: tuple(v)
    # grip (collinear) + wrap bands
    dr.line([P(F-U*28), P(guard)], fill=OUTLINE, width=13)
    dr.line([P(F-U*28), P(guard)], fill=BOOT, width=9)
    for t in (-22, -15, -8):
        c = F + U*t
        dr.line([P(c+V*5), P(c-V*5)], fill=BOOT_HI, width=2)
    # pommel crystal on axis
    dr.polygon([P(F-U*26+V*6), P(pom+V*2), P(F-U*44), P(pom-V*3), P(F-U*26-V*6)],
               fill=BLADE_SH, outline=OUTLINE, width=2)
    dr.line([P(F-U*28), P(F-U*42)], fill=BLADE_HI, width=2)
    # straight blade: spine (+V) and edge (-V) straight lines to tip
    sp0, sp1 = guard+V*8, guard+U*(BLADE_LEN*0.78)+V*3.2
    ed0, ed1 = guard-V*8, guard+U*(BLADE_LEN*0.78)-V*3.2
    ridge0 = guard+V*0.5
    dr.polygon([P(sp0), P(sp1), P(tip), P(ed1), P(ed0)], fill=BLADE)
    dr.polygon([P(sp0), P(sp1), P(tip), P(ridge0)], fill=BLADE_HI)       # spine facet
    dr.polygon([P(ridge0), P(tip), P(ed1), P(ed0)], fill=BLADE_SH)      # edge facet
    dr.polygon([P(guard+U*8-V*5), P(guard+U*BLADE_LEN*0.55-V*2.6),
                P(guard+U*BLADE_LEN*0.30+V*0.2), P(guard+U*4-V*1)], fill=BLADE_DK)
    dr.line([P(sp0), P(sp1), P(tip)], fill=OUTLINE, width=2, joint="curve")
    dr.line([P(ed0), P(ed1), P(tip)], fill=OUTLINE, width=2, joint="curve")
    dr.line([P(ridge0), P(tip-U*3)], fill=col((254,253,251)), width=3)
    # one straight fracture line parallel to ridge (crystal, not teeth)
    dr.line([P(guard+U*10+V*4.5), P(guard+U*BLADE_LEN*0.62+V*1.8)], fill=col((254,253,251)), width=2)
    # short straight guard bar + gold collar
    dr.line([P(guard-U*3+V*15), P(guard-U*3-V*15)], fill=BLADE_SH, width=7)
    dr.line([P(guard-U*3+V*15), P(guard-U*3-V*15)], fill=OUTLINE, width=2)
    dr.line([P(guard-U*7+V*10), P(guard-U*7-V*10)], fill=GOLD, width=4)
    return tip, guard, pom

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

def back_centre_panel(body, cx, top_y=392):
    """Wide pointed centre back panel: closes butt window completely."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    for sgn in (-1, 1):
        pts = [(cx+sgn*92, top_y+10), (cx+sgn*36, top_y+22), (cx+sgn*44, 552),
               (cx+sgn*60, 652), (cx+sgn*94, 544)]
        dr.polygon(pts, fill=DRESS, outline=OUTLINE, width=2)
        dr.line([(cx+sgn*72, top_y+28), (cx+sgn*61, 630)], fill=DRESS_HI, width=3)
        dr.line([(cx+sgn*54, top_y+32), (cx+sgn*52, 600)], fill=DRESS_SH, width=5)
    dr.polygon([(cx-72, top_y), (cx+72, top_y), (cx+38, 520), (cx, 582), (cx-38, 520)],
               fill=DRESS, outline=OUTLINE, width=2)
    dr.polygon([(cx-40, top_y+14), (cx+40, top_y+14), (cx+20, 508), (cx, 552), (cx-20, 508)],
               fill=DRESS_SH)
    dr.line([(cx-36, 520), (cx, 578), (cx+36, 520)], fill=PURPLE_DK, width=3)
    dr.line([(cx-72, top_y+8), (cx, top_y+24), (cx+72, top_y+8)], fill=GOLD_DK, width=4)
    dr.line([(cx, top_y+24), (cx, 552)], fill=DRESS_HI, width=2)
    return np.array(im)

_base = {}
for d in DIRS:
    src = {k: load(os.path.join(A26, "idle", d, "layers",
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
            fist = np.array([256 + sgn*42 + (cx-256)*0.4 + FACING[d][0]*12, 320.0 + FRAME_POSE[f][0]*0.4 - FACING[d][1]*9])
            _tgt = np.array([256 - sgn*36 + (cx-256)*0.4 + FACING[d][0]*12, 236.0 - FACING[d][1]*9])
            bd = _tgt - fist
        if f == 4 and d in ("e", "w"):
            mx = 1 if d == "e" else -1
            if i == NEAR[d]:
                fist = np.array([256+mx*18, 330.0]); bd = np.array([mx*0.78, -0.72])
            else:
                fist = np.array([256+mx*86, 316.0]); bd = np.array([-mx*0.72, -0.80])
        bd = _unit(bd)
        # keep tip+pommel in canvas with padding
        for _ in range(4):
            tip = fist + bd*(19+BLADE_LEN); pom = fist - bd*44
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
        # erase old legs below waist (panels restored after new legs)
        cxp = PANEL_CX[d] + int(FRAME_POSE[f][2]*abs(FACING[d][1]))
        body[456:, :] = 0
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
        lag = int(-FRAME_POSE[f][2]*0.5)
        body = paste_panel_outer(body, panel, d, dx=int(FRAME_POSE[f][2]*abs(FACING[d][1])*0.6), lag=lag)
        if d in BACK:
            body = back_centre_panel(body, cxp)
        else:
            im = Image.fromarray(body); dr = ImageDraw.Draw(im)
            dr.polygon([(cxp-30, 432), (cxp+30, 432), (cxp+14, 500), (cxp, 528), (cxp-14, 500)],
                       fill=DRESS, outline=OUTLINE, width=2)
            dr.line([(cxp-66, 458), (cxp, 484), (cxp+66, 458)], fill=GOLD_DK, width=4, joint="curve")
            body = np.array(im)
        # arms+hands in BODY (far first)
        arms = arm_pose(d, f)
        hand_mask = np.zeros((H, W), bool)
        for i in order:
            sh, el, fi, bd, sgn = arms[i]
            body = paint_arm(body, sh, el, fi, bd, sgn, dark=(i != NEAR[d]))
            blank = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            paint_grip_hand(ImageDraw.Draw(blank), fi, bd, sgn, dark=(i != NEAR[d]))
            hand_mask |= np.array(blank)[..., 3] > 0
        # weapon: straight daggers only; grip erased under fingers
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
            return int(sum(int((np.abs(px - s).max(1) < 26).sum()) for s in skin_rgb[:2]))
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
             "dagger_axis_dev_deg": axes_info, "blade_len_px": BLADE_LEN,
             "feet_bottom": int(np.where(op)[0].max())+1,
             "foot_sep_x_px": round(abs(foot_xs[0]-foot_xs[1]), 1),
             "foot_sep_px": round(float(np.hypot(legs[0]["ankle"][0]-legs[1]["ankle"][0], legs[0]["ankle"][1]-legs[1]["ankle"][1])), 1),
             "foot_steps": [legs[i]["step"] for i in range(2)],
             "knee_angle_deg": knee_ang,
             "hip_y": round(float(legs[0]["hip"][1]), 1),
             "cross_point": cross_pt,
             "butt_window_skin_px": skin_px(body, butt_box) if butt_box else 0,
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
        if f in (2, 3):
            st = 1 if f == 2 else 0
            if knee_ang[st] > 150: fail(f"{base} striker knee not bent {knee_ang}")
            if knee_ang[1-st] < 150: fail(f"{base} trailing leg not extended {knee_ang}")
            if d in FRONT and c["foot_sep_px"] < 118: fail(f"{base} front/diag foot split {c['foot_sep_px']}")
        if f == 4 and (cross_pt is None or not (215 <= cross_pt[1] <= 340)):
            fail(f"{base} cross point {cross_pt}")

# weapon reference sheet (straight dagger + grip hand in body colours)
ref = Image.new("RGBA", (512, 384), (0, 0, 0, 0)); rd = ImageDraw.Draw(ref)
draw_dagger(rd, (150, 190), (0.55, 0.835)); draw_dagger(rd, (362, 190), (-0.55, 0.835))
paint_grip_hand(rd, (150, 190), (0.55, 0.835), -1); paint_grip_hand(rd, (362, 190), (-0.55, 0.835), 1)
save(snap(np.array(ref)), os.path.join(ROOT, "weapon", "elyra_dual-dagger_grip_reference_512x384.png"))
save(np.zeros((H, W, 4), np.uint8), os.path.join(ROOT, "weapon", "elyra_idle_weapon-layer_EMPTY_512x768.png"))

# ---------------- portraits: repainted from A sprite face ----------------
EXPR = [("01", "cold-android", "H0 full"), ("02", "curious", "H1 hairline"),
        ("03", "gentle", "H2 cracked"), ("04", "hurt", "H2/H3 chip"),
        ("05", "determined", "H3 segment missing"), ("06", "wonder", "H3 fractured"),
        ("07", "grief", "H3/H4 half"), ("08", "human-smile", "H4 broken/gone")]
HALO_GAPS = [[], [(-72,-63)], [(-76,-60),(18,31)], [(-82,-58),(14,36)],
             [(-88,-46)], [(-92,-52),(-2,24),(138,154)], [(-102,-24),(28,58)], None]
EYE = col((205,30,44)); EYE_DK = col((122,10,22)); MOUTH = col((146,102,44))

def portrait_base():
    """Sprite face itself: A idle s composite head/shoulders/scarf crop,
    scaled to portrait bust, dress extended. Same eyes/bob/scarf."""
    comp = load(os.path.join(A26, "idle", "s", "elyra_idle_s_f0_512x768.png"))
    crop = Image.fromarray(comp).crop((150, 8, 370, 330))          # 220x322 bust
    bust = crop.resize((512, 720), Image.LANCZOS)
    a = np.array(bust); a[a[..., 3] < 110] = 0; a[a[..., 3] >= 110, 3] = 255
    # remove sprite halo (redrawn as stage layer) + extend dress to bottom
    gold = (a[..., 0].astype(int) > 150) & (a[..., 1].astype(int) > 95) & (a[..., 2].astype(int) < 115)
    a[:120][gold[:120]] = 0
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    dr.polygon([(96, 560), (416, 560), (452, 720), (60, 720)], fill=DRESS)
    dr.polygon([(96, 560), (256, 560), (256, 720), (60, 720)], fill=DRESS_SH)
    dr.line([(150, 566), (256, 640), (362, 566)], fill=GOLD_DK, width=5, joint="curve")
    for x in (140, 190, 322, 372):
        dr.line([(x, 580), (x-14, 716)], fill=DRESS_HI, width=4)
    # re-paste scaled bust over extension so scarf/arms stay on top
    top = Image.fromarray(a)
    im.alpha_composite(top)
    return snap(np.array(im))

def portrait_halo(idx):
    a = np.zeros((720, 512, 4), np.uint8)
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    gaps = HALO_GAPS[idx]
    if gaps is None:
        dr.arc([200, 22, 238, 56], 150, 250, fill=col((246,171,27)), width=6)
        dr.arc([278, 18, 314, 50], 290, 20, fill=col((246,171,27)), width=6)
        return snap(np.array(im))
    for wdt, c in [(7, col((146,102,44))), (5, col((246,171,27))), (2, col((255,204,40)))]:
        dr.arc([142, 4, 370, 76], 0, 360, fill=c, width=wdt)
    a = np.array(im)
    yy, xx = np.mgrid[0:720, 0:512]
    ang = np.degrees(np.arctan2((yy-40)/36.0, (xx-256)/114.0))
    for g0, g1 in gaps:
        a[(ang >= g0) & (ang <= g1)] = 0
    return snap(a)

# eye/mouth anchors in portrait coords (from sprite crop mapping, tuned visually)
EYE_L, EYE_R, MOUTH_C = (198, 232), (314, 232), (256, 274)
def expr_edit(a, idx):
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    name = EXPR[idx][1]
    for ex, sgn in [(EYE_L, -1), (EYE_R, 1)]:
        if name in ("curious", "wonder"):      # widen: white + bigger iris
            dr.ellipse([ex[0]-17, ex[1]-13, ex[0]+17, ex[1]+12], fill=col((254,253,251)), outline=OUTLINE, width=3)
            dr.ellipse([ex[0]-10, ex[1]-11, ex[0]+10, ex[1]+11], fill=EYE, outline=EYE_DK, width=2)
            dr.ellipse([ex[0]-4, ex[1]-6, ex[0]+4, ex[1]+6], fill=OUTLINE)
            dr.ellipse([ex[0]+2, ex[1]-8, ex[0]+7, ex[1]-3], fill=col((254,253,251)))
        elif name in ("gentle", "human-smile"):  # softened lids
            dr.polygon([(ex[0]-19, ex[1]-8), (ex[0]+19, ex[1]-8), (ex[0]+14, ex[1]+2), (ex[0]-14, ex[1]+2)], fill=SKIN_SH)
            dr.line([(ex[0]-18, ex[1]+1), (ex[0], ex[1]+5), (ex[0]+18, ex[1]+1)], fill=OUTLINE, width=3, joint="curve")
        elif name == "hurt":                   # squeezed shut
            dr.polygon([(ex[0]-19, ex[1]-12), (ex[0]+19, ex[1]-12), (ex[0]+16, ex[1]+8), (ex[0]-16, ex[1]+8)], fill=SKIN_SH)
            dr.line([(ex[0]-17, ex[1]-4), (ex[0]+17, ex[1]+3)], fill=OUTLINE, width=4)
            dr.line([(ex[0]-17, ex[1]+3), (ex[0]+17, ex[1]-4)], fill=OUTLINE, width=3)
        elif name in ("determined", "grief"):  # lowered brows over same eyes
            dr.line([(ex[0]-20, ex[1]-26 - (4 if name == "grief" else 0)),
                     (ex[0]+sgn*4, ex[1]-19)], fill=OUTLINE, width=5)
            dr.line([(ex[0]+sgn*4, ex[1]-19), (ex[0]+20, ex[1]-24)], fill=OUTLINE, width=4)
    mx, my = MOUTH_C
    if name == "curious" or name == "wonder":
        dr.ellipse([mx-8, my-6, mx+8, my+9], fill=EYE_DK, outline=OUTLINE, width=2)
    elif name in ("gentle", "human-smile"):
        dr.arc([mx-20, my-12, mx+20, my+14], 15, 165, fill=MOUTH, width=4)
    elif name == "hurt":
        dr.rectangle([mx-17, my-5, mx+17, my+7], fill=col((254,253,251)), outline=OUTLINE, width=2)
        for dx in (-10, -3, 4, 11): dr.line([(mx+dx, my-5), (mx+dx, my+7)], fill=OUTLINE, width=2)
    elif name == "grief":
        dr.arc([mx-16, my-2, mx+16, my+20], 200, 340, fill=MOUTH, width=4)
        dr.line([(EYE_L[0]-6, EYE_L[1]+14), (EYE_L[0]-8, my+16)], fill=col((150,205,255)), width=4)
    elif name == "determined":
        dr.line([(mx-15, my+2), (mx+15, my+2)], fill=MOUTH, width=4)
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
    checks["portraits"][name] = {"recon_exact": bool(np.array_equal(rec, comp)),
                                 "halo_px": int(m.sum()),
                                 "purple_px": int(purple_mask(comp).sum())}
    if not np.array_equal(rec, comp): fail(f"portrait {name} recon")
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
      "ELYRA ATTACK cycle27-b sequence ALL 8 DIRS f0 ready f1 coil f2 lunge-slashR f3 lunge-slashL f4 cross f5 recover",
      os.path.join(ROOT, "preview_attack_sequence_dark.png"))
sheet([(f"{d} f2", atk(d, 2)) for d in DIRS] + [(f"{d} f3", atk(d, 3)) for d in DIRS], 8, 256, 384,
      "ELYRA cycle27-b LUNGE f2/f3 all dirs - bent striker leg, extended trailing leg, straight daggers",
      os.path.join(ROOT, "preview_attack_lunge_8dir_dark.png"))
sheet([(f"{d} f4 cross", atk(d, 4)) for d in DIRS], 8, 256, 384,
      "ELYRA cycle27-b cross at sternum f4 all dirs", os.path.join(ROOT, "preview_attack_cross_8dir_dark.png"))
# layers sheet s f2 + n f2
items = []
for d in ("s", "n"):
    for k in ["body", "core", "scarf", "halo", "weapon", "effects"]:
        items.append((f"{d} f2 {k}", load(os.path.join(ROOT, "attack", d, "layers",
                      f"elyra_attack_{d}_f2_{k}_512x768.png"))))
sheet(items, 6, 256, 384, "ELYRA cycle27-b layers s/n f2 - hands body only, dagger weapon only, full scarf in scarf",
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
sheet(crop_items, 4, 384, 576, "ELYRA cycle27-b grip zoom - straight dagger, grip axis through fist, fingers over grip (body layer)",
      os.path.join(ROOT, "preview_grip_zoom_dark.png"))
# before/after 26-b -> 27-b
ba = []
for d, f in [("s", 2), ("se", 2), ("n", 2), ("e", 3)]:
    ba.append((f"26-b {d} f{f}", load(os.path.join(B26, "attack", d, f"elyra_attack_{d}_f{f}_512x768.png"))))
    ba.append((f"27-b {d} f{f}", atk(d, f)))
sheet(ba, 4, 320, 480, "ELYRA before/after cycle26-b -> cycle27-b (lunge, straight dagger, A legs/arms, back closed)",
      os.path.join(ROOT, "preview_before_after_dark.png"))
# design sheet: A idle beside attack
ds = [(f"A idle {d}", load(os.path.join(A26, "idle", d, f"elyra_idle_{d}_f0_512x768.png"))) for d in ("s", "se", "e", "n")]
ds += [(f"27 atk {d} f2", atk(d, 2)) for d in ("s", "se", "e", "n")]
sheet(ds, 4, 320, 480, "ELYRA cycle27-b design sheet - cycle26-A idle identity beside attack f2",
      os.path.join(ROOT, "preview_design_sheet_dark.png"))
# portraits
pitems = [(f"{num} {name} {stage}", load(os.path.join(ROOT, "portraits", "composite",
           f"elyra_expr{num}_{name}_512x720.png"))) for num, name, stage in EXPR]
sheet(pitems, 4, 384, 540, "ELYRA PORTRAITS cycle27-b - repainted from A sprite face (same eyes/bob/scarf), halo stages. Look NOT RUN",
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
}
json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks["summary"], indent=1))
print("failures:", checks["failures"])
