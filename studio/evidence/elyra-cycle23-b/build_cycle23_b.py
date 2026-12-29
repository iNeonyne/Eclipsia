#!/usr/bin/env python3
"""Elyra cycle23 lane B CANDIDATE: attack 8-dir + portraits, fixed vs cycle23-b.

Base = cycle22-A sprite layers (idle/walk) so halo/scarf/face/eye are the
SAME design as lane A by construction; shared palette = cycle21-A palette
canonical, everything re-snapped to it (palette_cycle23.json = exact copy of
A colours). Fixes: connected arms (pauldron cap rooted in torso, curved
tapered upper arm/elbow/glove forearm), fingers wrapping OVER the grip
(4 finger capsules + thumb in effects layer), torso twist + lunge/weight
warp (walk-stride legs on slash frames), readable slash crescent attached
to blade, cross finisher raised (crossing above chest, no crotch X),
portraits on the same design sheet (A halo golds, A muted scarf wrap+tail,
A skin/eye ramps, transparent halo interior).
6 clean layers body/core/scarf/halo/weapon/effects; master + cell
recomposite exact (cell built from cell layers). Pixel Snapper NOT used.
Writes only this folder. Candidate only; Neonyne look verdict NOT RUN.
"""
import json, math, os, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
EV = os.path.dirname(ROOT)
A21 = os.path.join(EV, "elyra-cycle22-a")
B22 = os.path.join(EV, "elyra-cycle22-b")
B21 = os.path.join(EV, "elyra-cycle22-b")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}; FRONT = {"s", "se", "sw"}
FACING = {"s": (0, 1), "se": (.707, .707), "e": (1, 0), "ne": (.707, -.707),
          "n": (0, -1), "nw": (-.707, -.707), "w": (-1, 0), "sw": (-.707, .707)}
ANCH = {  # idle shoulder/elbow/fist anchors (A sprite = cycle20-derived geometry)
 "s":  [((196,258),(174,342),(180,418)), ((316,258),(338,342),(336,418))],
 "se": [((208,258),(196,342),(204,418)), ((318,258),(336,342),(334,418))],
 "e":  [((240,262),(246,342),(254,415)), ((258,256),(272,346),(284,420))],
 "ne": [((208,258),(192,342),(194,418)), ((324,258),(350,346),(352,420))],
 "n":  [((200,258),(182,342),(188,418)), ((316,258),(338,342),(336,418))],
 "nw": [((198,258),(180,342),(184,418)), ((310,258),(318,342),(316,418))],
 "w":  [((256,256),(240,346),(228,420)), ((272,262),(266,342),(258,415))],
 "sw": [((198,258),(180,342),(182,418)), ((308,258),(322,342),(320,418))],
}
NEAR = {"s":1,"se":1,"sw":1,"e":1,"w":0,"n":1,"ne":1,"nw":0}
BLADE_LEN = 80  # short dagger (was 132 broad blade in cycle22-b)

# ---- canonical palette = cycle21-A, exact copy, re-snap everything ----
_pal_src = json.load(open(os.path.join(A21, "palette_cycle21.json")))
PAL = np.array(_pal_src["colours_rgb"], dtype=np.int32)
assert len(PAL) == 128 and len(set(map(tuple, PAL.tolist()))) == 128
json.dump({"count": 128, "colours": _pal_src["colours"],
           "colours_rgb": _pal_src["colours_rgb"],
           "note": "cycle23-b shared palette = elyra-cycle22-a palette canonical "
                   "(exact copy of colours); attack+portraits re-snapped to it; "
                   "Pixel Snapper not used"},
          open(os.path.join(ROOT, "palette_cycle23.json"), "w"), indent=1)
TREE = cKDTree(PAL.astype(float))
PALSET = set(map(tuple, PAL.tolist()))

def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any():
        out[:] = 0; return out
    packed = (a[...,0].astype(np.int32)<<16)|(a[...,1].astype(np.int32)<<8)|a[...,2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq>>16)&255, (uniq>>8)&255, uniq&255], 1)
    _, idx = TREE.query(rgb.astype(float))
    out[op,:3] = PAL[idx[inv]].astype(np.uint8); out[op,3] = 255; out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[...,3] < 128] = 0; a[a[...,3] >= 128, 3] = 255; return a

def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)

def cell(a):
    """256x384 cell from a master layer (2x2 alpha-weighted), re-snapped."""
    f = a.astype(np.float32).reshape(384,2,256,2,4); al = f[...,3]
    w = al.sum(axis=(1,3))
    rgb = (f[...,:3]*al[...,None]).sum(axis=(1,3))/np.maximum(w,1)[...,None]
    c = np.zeros((384,256,4), np.uint8)
    c[...,:3] = np.clip(rgb,0,255).astype(np.uint8)
    c[...,3] = np.where(w/4 >= 128, 255, 0).astype(np.uint8)
    return snap(c)

def down(a, size):  # portrait runtime, from a layer
    im = Image.fromarray(a).resize(size, Image.LANCZOS)
    a2 = np.array(im); a2[a2[...,3] < 128] = 0; a2[a2[...,3] >= 128,3] = 255
    return snap(a2)

def purple_mask(a):
    r,g,b = (a[...,i].astype(int) for i in range(3))
    return (a[...,3]>0)&(r>50)&(b>r+10)&(b>g+30)&(r>g)

def gold_mask(a):
    r,g,b = (a[...,i].astype(int) for i in range(3))
    return (a[...,3]>0)&(r>150)&(g>95)&(b<115)&(r>b+70)

# canonical A colours (all verified palette members)
C = dict(skin=(250,219,192), skin_hi=(253,226,202), skin_sh=(215,166,133),
         skin_out=(73,59,59), glove=(38,35,46), glove_sh=(63,58,63),
         glove_rim=(119,107,116), ink=(8,8,9), dress=(50,46,52),
         dress_sh=(38,35,46), gold=(196,144,62), gold_dk=(146,102,44),
         halo_hi=(255,204,40), halo=(246,171,27), halo_dk=(146,102,44),
         scarf=(94,59,123), scarf_hi=(105,54,141), scarf_sh=(58,34,82),
         scarf_dk=(43,24,67), blade_hi=(245,250,255), blade=(234,227,225),
         blade_sh=(171,168,180), blade_dk=(122,126,153), arc=(245,250,255),
         arc_sh=(202,202,211), eye=(205,30,44), eye_dk=(122,10,22))
for k, v in C.items():
    assert v in PALSET, (k, v)

checks = {"attack": {}, "portraits": {}, "failures": []}
def fail(m): checks["failures"].append(m)

# ---------------- pose warp: twist / lunge / weight / crouch ----------------
# frame: (lunge, twist, crouch, scarf_lag)
FRAME_POSE = [(10,0.2,10,5), (-16,-1.15,24,-12), (42,1.15,24,20),
              (42,-1.15,24,20), (20,0.0,-6,8), (8,-0.4,8,3)]
BASE_FRAME = [("idle",0)]*6  # walk base skirt-blobbed under lunge warp; legs posed by warp

def disp(x, y, d, f, layer="body"):
    """Screen displacement field (dx,dy) at source point(s) x,y."""
    F = np.array(FACING[d], float)
    lunge, twist, crouch, lag = FRAME_POSE[f]
    x = np.asarray(x, float); y = np.asarray(y, float)
    upper = np.clip((470-y)/280, 0, 1); upper = upper*upper*(3-2*upper)
    bell = np.exp(-((y-320)/150)**2)
    dx = F[0]*lunge*upper + F[0]*lunge*0.25*(1-upper)          # weight to front foot
    dx = dx + twist*30*((x-256)/120)*bell                       # torso twist shear
    dx = dx - twist*11*np.exp(-((y-462)/72)**2)                 # hips counter-rotate
    dy = F[1]*lunge*0.32*upper                                  # lean toward facing (depth)
    dy = dy + twist*38*((x-256)/120)*np.clip((400-y)/220,0,1)   # shoulder drop/rise
    knots_y = [0,240,430,560,736]; knots_v = [0.7,1.0,0.45,0.15,0.0]
    dy = dy + crouch*np.interp(y, knots_y, knots_v)             # crouch, feet planted
    if f in (2,3) and layer in ("body","scarf"):
        leg_w = np.clip((y-470)/210,0,1); leg_w = leg_w*leg_w*(3-2*leg_w)
        side_t = np.tanh((x-256)/38)
        striker_sign = 1 if f == 2 else -1
        backness = np.clip(-striker_sign*side_t,0,1)
        dy = dy - 12*leg_w*backness                               # back heel raised, toe planted
        dy = dy + 7*leg_w*np.clip(striker_sign*side_t,0,1)*np.clip((y-600)/80,0,1)*np.clip((736-y)/70,0,1)  # front knee bend, foot planted
        dx = dx + F[0]*23*leg_w*side_t + (1-abs(F[0]))*13*leg_w*side_t  # leg scissor / stance spread
        dx = dx + striker_sign*10*leg_w*np.clip(striker_sign*side_t,0,1)
    if f == 4 and layer in ("body","scarf"):  # planted wide stance under chest cross
        leg_w = np.clip((y-470)/210,0,1); leg_w = leg_w*leg_w*(3-2*leg_w)
        dx = dx + (F[0]*14 + (1-abs(F[0]))*12)*leg_w*np.tanh((x-256)/34)
    if layer == "scarf":
        dx = dx - F[0]*lag*np.clip((y-260)/420,0,1) - lag*0.4*np.clip((y-260)/420,0,1)*twist
        dy = dy + abs(lag)*0.25*np.clip((y-300)/400,0,1)
    if layer == "core":
        dx = dx*0.4   # spine core stays upper-central under torso twist
    if layer == "halo":
        dx = F[0]*lunge*0.45 + twist*4*((x-256)/120)
        dy = crouch*0.55 + F[1]*lunge*0.15 + twist*5*((x-256)/120) + (DIRS.index(d)%3-1)*2
    return dx, dy

def warp(a, d, f, layer="body"):
    yy, xx = np.mgrid[0:768, 0:512].astype(float)
    # inverse map (approx: displacement at destination ~ source for our amplitudes)
    dx, dy = disp(xx, yy, d, f, layer)
    packed = a.view(np.int32)[...,0]
    out = ndimage.map_coordinates(packed, [yy-dy, xx-dx], order=0,
                                  mode="constant", cval=0)
    return out.view(np.uint8).reshape(768,512,4).copy()

def warp_pt(p, d, f):
    dx, dy = disp(np.array([p[0]],float), np.array([p[1]],float), d, f)
    return np.array([p[0]+dx[0], p[1]+dy[0]])

# ---------------- arm erasure on A body layer ----------------
def erase_old_arms(body, d):
    a = body.copy(); op = a[...,3] > 0
    yy, xx = np.mgrid[0:768, 0:512]; erase = np.zeros_like(op)
    for sh, el, fi in ANCH[d]:
        for p0, p1, rad in [(sh,el,30), (el,fi,28)]:
            p0, p1 = np.array(p0,float), np.array(p1,float); v = p1-p0
            t = np.clip(((xx-p0[0])*v[0]+(yy-p0[1])*v[1])/(v@v), 0, 1)
            dist = np.hypot(xx-(p0[0]+t*v[0]), yy-(p0[1]+t*v[1]))
            erase |= (dist < rad+6) & op
    erase[:238] = False; erase[452:] = False
    core = ((xx-256)/58)**2 + ((yy-368)/150)**2 < 1   # keep dress front/back
    erase &= ~core
    kept = op & ~erase
    if erase.any():
        dist, idx = ndimage.distance_transform_edt(~kept, return_indices=True)
        vals = a[tuple(idx[:,erase])].copy(); vals[dist[erase] > 24] = 0
        a[erase] = vals
    # drop detached arm remnants / specks (keep skirt/dress masses)
    lab, n = ndimage.label(a[...,3] > 0, structure=np.ones((3,3)))
    if n > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n+1))
        keep = np.isin(lab, [i+1 for i, s in enumerate(sizes) if s >= 600])
        a[~keep] = 0
    return a

# ---------------- hand-authored arm / glove hand / short dagger ----------------
# Anatomy is explicit tapered polygons (deltoid -> biceps -> pointed elbow ->
# glove forearm bulge -> narrow wrist), NOT ellipse-capsule sausages.
def bez(p0, p1, p2, n=30):
    t = np.linspace(0, 1, n)[:,None]
    return (1-t)**2*np.array(p0,float) + 2*(1-t)*t*np.array(p1,float) + t**2*np.array(p2,float)

def _widths(profile, n):
    xs = np.linspace(0,1,len(profile)); return np.interp(np.linspace(0,1,n), xs, profile)

def tapered(draw, pts, profile, fill, outline, hi=None, sh=None, side=1):
    """Polygon limb along centreline pts with width profile; 3-tone planes."""
    pts = [np.array(q,float) for q in pts]; n = len(pts); w = _widths(profile,n)
    left, right = [], []
    for i,q in enumerate(pts):
        a = pts[max(i-1,0)]; b = pts[min(i+1,n-1)]; v = b-a
        v = v/max(np.hypot(*v),1e-6); nv = np.array([-v[1],v[0]])
        left.append(q+nv*w[i]/2); right.append(q-nv*w[i]/2)
    poly = [tuple(q) for q in left+right[::-1]]
    draw.polygon(poly, fill=fill+(255,))
    if sh is not None:  # shadow plane on side* side, following taper
        sp = []
        for i,q in enumerate(pts):
            a = pts[max(i-1,0)]; b = pts[min(i+1,n-1)]; v = b-a
            v = v/max(np.hypot(*v),1e-6); nv = np.array([-v[1],v[0]])*side
            sp.append(q+nv*w[i]*0.30)
        spoly = [tuple(q) for q in sp] + [tuple((left[i] if side>0 else right[i]))
                                          for i in range(n-1,-1,-1)]
        draw.polygon(spoly, fill=sh+(255,))
    if hi is not None:  # highlight plane opposite side
        hp = []
        for i,q in enumerate(pts):
            a = pts[max(i-1,0)]; b = pts[min(i+1,n-1)]; v = b-a
            v = v/max(np.hypot(*v),1e-6); nv = np.array([-v[1],v[0]])*(-side)
            hp.append(q+nv*w[i]*0.30)
        draw.line([tuple(q) for q in hp[1:-1]], fill=hi+(255,), width=4)
    draw.line([tuple(q) for q in left], fill=outline+(255,), width=3, joint="curve")
    draw.line([tuple(q) for q in right], fill=outline+(255,), width=3, joint="curve")
    return left, right

def draw_arm(draw, sh, el, fi, side_sign, far=False):
    skin = C["skin_sh"] if far else C["skin"]
    skin_hi = C["skin"] if far else C["skin_hi"]
    glove = (33,30,38) if far else C["glove"]
    glove_sh = C["glove"] if far else C["glove_sh"]
    sh, el, fi = np.array(sh,float), np.array(el,float), np.array(fi,float)
    root = sh + np.array([-side_sign*20, 4])          # rooted inside torso/scarf
    # upper arm: deltoid cap -> biceps bulge -> narrow above elbow
    mid1 = (sh+el)/2 + np.array([side_sign*9, 2])
    pts = bez(root, mid1, el, 30)
    tapered(draw, pts, [29,27,22,18,15], skin, C["skin_out"],
            hi=skin_hi, sh=(217,187,167) if not far else C["skin_sh"], side=side_sign)
    # deltoid separation + biceps crease (anatomy lines, not decoration)
    draw.line([tuple(sh+np.array([side_sign*12,-6])), tuple(sh+np.array([side_sign*7,14]))],
              fill=C["skin_sh"]+(255,), width=3)
    # pointed elbow: small skin polygon poking out/down, inner crease
    out = np.array([side_sign*1.0, 0.55]); out = out/np.hypot(*out)
    perp = np.array([-out[1], out[0]])
    draw.polygon([tuple(el+perp*8), tuple(el+out*10), tuple(el-perp*8),
                  tuple(el-out*7)], fill=skin+(255,), outline=C["skin_out"]+(255,))
    draw.line([tuple(el-perp*7-out*3), tuple(el+perp*6-out*5)],
              fill=C["skin_sh"]+(255,), width=3)
    # glove forearm: flare at top, muscle bulge, taper to narrow wrist
    wrist = fi + (el-fi)*0.20
    mid2 = (el+wrist)/2 + np.array([side_sign*6, 3])
    pts2 = bez(el, mid2, wrist, 30)
    tapered(draw, pts2, [19,23,21,17,14], glove, C["ink"],
            hi=C["glove_rim"], sh=glove_sh, side=side_sign)
    # glove seam + gold trim: cuff band at wrist, small diamond on forearm back
    u = wrist-el; u = u/max(np.hypot(*u),1); pv = np.array([-u[1],u[0]])
    for off, col, wd in [(2,C["gold"],5),(-3,C["gold_dk"],2)]:
        cc = wrist-u*off
        draw.line([tuple(cc+pv*10), tuple(cc-pv*10)], fill=col+(255,), width=wd)
    cc = el + (wrist-el)*0.38 + pv*side_sign*5
    draw.polygon([tuple(cc+u*8), tuple(cc+pv*5), tuple(cc-u*8), tuple(cc-pv*5)],
                 fill=C["gold_dk"]+(255,))
    draw.line([tuple(el+u*10+pv*side_sign*8), tuple(wrist-u*12+pv*side_sign*6)],
              fill=C["ink"]+(255,), width=2)

def draw_hand_fingers(draw, fist, blade_dir, side_sign, far=False):
    """Glove hand: palm behind grip, 4 curled tapered fingers OVER grip
    (index->pinky lengths differ, segment creases, grip gaps between),
    thumb diagonal across the front. Fingers live in effects layer."""
    glove = (33,30,38) if far else C["glove"]
    glove_sh = C["glove"] if far else C["glove_sh"]
    F = np.array(fist,float); U = np.array(blade_dir,float); U /= np.hypot(*U)
    V = np.array([-U[1], U[0]])
    if V[0]*side_sign < 0: V = -V   # fingertips point outward-ish consistently
    # palm heel / thenar pad behind grip (toward wrist, -U)
    heel = F - U*16
    palm = [heel-U*7-V*11, heel+U*9-V*12, F+U*12-V*9, F+U*11+V*6,
            heel+U*3+V*11, heel-U*9+V*8]
    draw.polygon([tuple(q) for q in palm], fill=glove+(255,), outline=C["ink"]+(255,))
    draw.line([tuple(heel-U*6-V*9), tuple(F+U*9-V*8)], fill=glove_sh+(255,), width=4)
    # four fingers curled over the grip axis
    for i,(t,ln) in enumerate([(11,24),(3.5,27),(-4,25),(-11.5,20)]):
        c = F + U*t
        path = [c-V*ln*0.52-U*2, c-V*ln*0.20, c+V*ln*0.16+U*1.5, c+V*ln*0.48+U*3]
        # smooth path
        sm = []
        for a,b in zip(path[:-1],path[1:]):
            sm += [a+(b-a)*k/6 for k in range(6)]
        sm.append(path[-1])
        tapered(draw, sm, [8.5,9,7.5,5], glove, C["ink"],
                hi=C["glove_rim"], sh=glove_sh, side=1)
        # two segment creases + knuckle highlight
        for tt in (0.38, 0.68):
            q = c + V*(ln*(tt-0.52)) + U*tt*3
            draw.line([tuple(q-U*4), tuple(q+U*4)], fill=C["ink"]+(255,), width=2)
        kn = c + V*2
        draw.line([tuple(kn-U*3), tuple(kn+U*3)], fill=C["glove_rim"]+(255,), width=2)
    # thumb: diagonal across front of grip, tip toward guard
    tpath = [F-U*17-V*12, F-U*8-V*13, F+U*1-V*10, F+U*8-V*6]
    sm = []
    for a,b in zip(tpath[:-1],tpath[1:]):
        sm += [a+(b-a)*k/6 for k in range(6)]
    sm.append(tpath[-1])
    tapered(draw, sm, [10,10,8.5,6], glove, C["ink"],
            hi=C["glove_rim"], sh=glove_sh, side=-1)
    q = F-U*4-V*12
    draw.line([tuple(q-V*4), tuple(q+V*4)], fill=C["ink"]+(255,), width=2)

def draw_dagger(draw, fist, direction):
    """SHORT dagger: 80px narrow leaf blade (cycle22 was 132 broad),
    slim guard, wrapped grip, small pommel."""
    U = np.array(direction,float); U /= np.hypot(*U); V = np.array([-U[1], U[0]])
    F = np.array(fist,float); guard = F + U*19; tip = guard + U*BLADE_LEN
    P = lambda v: tuple(v)
    draw.line([P(F-U*30), P(guard)], fill=C["ink"]+(255,), width=13)
    draw.line([P(F-U*30), P(guard)], fill=C["dress_sh"]+(255,), width=9)
    for t in (-24,-17,-10):  # diagonal wrap below fingers
        c = F + U*t
        draw.line([P(c+V*6-U*3), P(c-V*6+U*3)], fill=C["glove_rim"]+(255,), width=2)
    pom = F - U*32
    draw.polygon([P(pom+U*5), P(pom+V*5.5), P(pom-U*6), P(pom-V*5.5)],
                 fill=C["blade"]+(255,), outline=C["ink"]+(255,))
    c = F - U*28; draw.line([P(c+V*7), P(c-V*7)], fill=C["gold"]+(255,), width=3)
    ts = [0,.25,.5,.75,.9,1.0]; hw = [10.5,9.5,7.5,5,2.5,0]
    left  = [guard+U*(BLADE_LEN*t)+V*h for t,h in zip(ts,hw)]
    right = [guard+U*(BLADE_LEN*t)-V*h for t,h in zip(ts,hw)]
    ridge = [guard+U*(BLADE_LEN*t)+V*1.2 for t in ts]
    draw.polygon([P(p) for p in left+right[::-1]], fill=C["blade_sh"]+(255,))
    draw.polygon([P(p) for p in left+ridge[::-1]], fill=C["blade"]+(255,))
    draw.polygon([P(p) for p in ridge+right[::-1]], fill=C["blade_dk"]+(255,))
    draw.line([P(p) for p in left], fill=C["ink"]+(255,), width=2)
    draw.line([P(p) for p in right], fill=C["ink"]+(255,), width=2)
    draw.line([P(p) for p in ridge[:-1]], fill=C["blade_hi"]+(255,), width=2)
    # slim guard, slight forward sweep
    draw.polygon([P(guard+V*16-U*2), P(guard+V*13+U*4), P(guard-V*13+U*4),
                  P(guard-V*16-U*2), P(guard-U*5)], fill=C["gold"]+(255,),
                 outline=C["gold_dk"]+(255,))
    return tip

def draw_slash_arc(draw, fist, blade_dir, sweep_deg, facing=(0,1)):
    """Thin tapered crescent + 2 speed lines attached along the short
    blade (not cycle22's solid feather wedge)."""
    F = np.array(fist,float); U = np.array(blade_dir,float); U /= np.hypot(*U)
    trail = np.array([0,-1.0])*0.8 - np.array(facing,float)*0.6
    off = trail - U*(trail@U)
    if np.hypot(*off) < 0.2: off = np.array([-U[1],U[0]])
    off = off/np.hypot(*off)
    width = 8 if sweep_deg > 60 else 6
    edge, outer = [], []
    for i in range(21):
        t = i/20
        p = F + U*(16 + t*(BLADE_LEN+10)) + off*11
        edge.append(tuple(p))
        outer.append(tuple(p + off*width*(math.sin(math.pi*min(1,t*1.05))**0.9)))
    draw.polygon(edge + outer[::-1], fill=C["arc_sh"]+(255,))
    for k,wd in [(0.55,3),(0.92,2)]:
        pts = [tuple(F + U*(24+t*(BLADE_LEN-2)) + off*(11+width*k*(math.sin(math.pi*min(1,t*1.05))**0.9)))
               for t in np.linspace(0,1,14)]
        draw.line(pts, fill=C["arc"]+(255,), width=wd)

# ---------------- poses in character space ----------------
def project(d, a, b, up, centre=(256,342)):
    F = np.array(FACING[d], float); R = np.array([F[1], -F[0]])
    return np.array(centre,float) + R*a + F*(b*0.55) + np.array([0,-up])

def project_dir(d, a, b, up):
    F = np.array(FACING[d], float); R = np.array([F[1], -F[0]])
    v = R*(a*(1-0.6*abs(F[0]))) + F*(b*0.8) + np.array([0,-up])
    return v/np.hypot(*v)

def poses(d, f):
    """per side (shoulder, elbow, fist, blade_dir, arc_sweep, side) pre-warp.
    f4 = cross AT CHEST: fists beside sternum, elbows out/down, short
    blades crossing y~260-300 (not cycle22 waist/belly X)."""
    out = []
    striker = 1 if f == 2 else 0
    for i in range(2):
        s = -1 if i == 0 else 1
        sh = np.array(ANCH[d][i][0], float)
        if f == 0:    fi = project(d, s*80, 54, 2);   bd = project_dir(d, s*0.5, 0.22, -0.9);  bend, edown, arc = 34, 34, 0
        elif f == 1:  fi = project(d, s*88, -22, 100); bd = project_dir(d, s*0.38, -0.5, 0.88); bend, edown, arc = 44, 58, 0
        elif f in (2,3):
            if i == striker:
                fi = project(d, s*16, 100, 46); bd = project_dir(d, -s*1.0, 0.55, 0.52); bend, edown, arc = 34, 68, 78
            else:
                fi = project(d, s*74, -62, -30); bd = project_dir(d, s*0.66, -0.82, -0.34); bend, edown, arc = 40, 30, 0
        elif f == 4:
            fi = project(d, s*54, 62, 54)                    # fist at chest height
            _tgt = project(d, -s*34, 74, 122)                # tip up-across sternum
            bd = (_tgt-fi)/np.hypot(*(_tgt-fi)); bend, edown, arc = 52, 46, 0
            if d in ("e","w"):
                _mx = 1 if d=="e" else -1
                if i == NEAR[d]:   # near fist back-low, blade forward-up
                    fi = np.array([256+_mx*36,344.]); _t = np.array([256+_mx*112,274.])
                else:              # far fist forward-low, blade back-up: sagittal X
                    fi = np.array([256+_mx*84,336.]); _t = np.array([256+_mx*30,270.])
                bd = (_t-fi)/np.hypot(*(_t-fi))
        else:         fi = project(d, s*72, 30, -16); bd = project_dir(d, s*0.52, 0.16, -0.92); bend, edown, arc = 36, 36, 0
        _fy = {0:352,1:232,2:330,3:330,4:284,5:356}[f]
        if f in (2,3) and i != striker: _fy = 346
        if not (f == 4 and d in ("e","w")):
            fi[1] = _fy + FACING[d][1]*8
        if f == 4 and d not in ("e","w"):
            _tgt = np.array([256-np.sign(fi[0]-256 if fi[0]!=256 else s)*18, 262+FACING[d][1]*6.])
            bd = (_tgt-fi)/np.hypot(*(_tgt-fi))
        for _ in range(3):  # keep short blade+pommel in canvas
            tip = fi + bd*(19+BLADE_LEN); pom = fi - bd*40
            for pt in (tip, pom):
                if pt[0] > 488: fi = fi - np.array([pt[0]-488,0])
                if pt[0] < 24:  fi = fi + np.array([24-pt[0],0])
                if pt[1] < 34:  fi = fi + np.array([0,34-pt[1]])
                if pt[1] > 746: fi = fi - np.array([0,pt[1]-746])
        Fv = np.array(FACING[d],float); Rv = np.array([Fv[1],-Fv[0]])
        _out = Rv*(s*bend*0.72)
        if abs(Fv[0]) > 0.9: _out = np.array([-Fv[0]*24, 0.])
        el = (sh+fi)/2 + _out - Fv*(bend*0.35) + np.array([0, edown])
        if d in FRONT|BACK and abs(fi[0]-256) > 60:
            el[0] = 256 + np.sign(el[0]-256 if el[0] != 256 else s)*max(abs(el[0]-256), 78)
        if f == 4 and d in FRONT|BACK:  # elbows clearly out, forearms up-in to chest
            el[0] = 256 + s*max(abs(el[0]-256), 100); el[1] = max(el[1], 362)
        el = np.clip(el, [34,120], [478,545]); fi = np.clip(fi, [50,86], [462,560])
        out.append((sh, el, fi, bd, arc, s))
    return out

def seg_intersect(p1,p2,p3,p4):
    d1, d2 = p2-p1, p4-p3
    den = d1[0]*d2[1]-d1[1]*d2[0]
    if abs(den) < 1e-9: return None
    t = ((p3[0]-p1[0])*d2[1]-(p3[1]-p1[1])*d2[0])/den
    u = ((p3[0]-p1[0])*d1[1]-(p3[1]-p1[1])*d1[0])/den
    if 0 <= t <= 1 and 0 <= u <= 1: return p1 + t*d1
    return None

# ---------------- attack build ----------------
_base_cache = {}
for d in [x for x in DIRS if x in os.environ.get("ONLY_DIRS","s,se,e,ne,n,nw,w,sw").split(",")]:
    print("attack", d, flush=True)
    for f in range(6):
        state, bf = BASE_FRAME[f]
        def alayer(k):
            return load(os.path.join(A21, state, d, "layers",
                        f"elyra_{state}_{d}_f{bf}_{k}_512x768.png"))
        _key = (d,state,bf)
        if _key not in _base_cache:
            _base_cache[_key] = (erase_old_arms(alayer("body"), d),
                                 alayer("scarf"), alayer("halo"), alayer("core"))
        body0, scarf0, halo0, core0 = _base_cache[_key]
        body = warp(body0, d, f, "body"); scarf = warp(scarf0, d, f, "scarf")
        scarf[545:, 212:300] = 0  # tail scrap between boots (walk base artefact)
        body[575:728, 246:270] = 0 if d in FRONT|BACK else body[575:728, 246:270]
        _lab,_n = ndimage.label(body[...,3]>0, structure=np.ones((3,3)))
        if _n > 1:
            _sz = ndimage.sum(np.ones_like(_lab),_lab,range(1,_n+1))
            body[~np.isin(_lab,[i+1 for i,z in enumerate(_sz) if z>=500])] = 0
        halo = warp(halo0, d, f, "halo"); core = warp(core0, d, f, "core")
        ps = poses(d, f); order = [1-NEAR[d], NEAR[d]]
        joints_w = []
        for i in range(2):
            sh, el, fi, bd, arc, s = ps[i]
            joints_w.append((warp_pt(sh,d,f), warp_pt(el,d,f), warp_pt(fi,d,f), bd, arc, s))
        # arms into body (far first); record shoulder-root overlap with torso
        torso_mask = body[...,3] > 0
        im = Image.fromarray(body); dr = ImageDraw.Draw(im)
        arm_masks = []
        for i in order:
            shw, elw, fiw, bd, arc, s = joints_w[i]
            draw_arm(dr, shw, elw, fiw, s, far=(i != NEAR[d]))
            _blank = Image.new("RGBA",(512,768),(0,0,0,0))
            draw_arm(ImageDraw.Draw(_blank), shw, elw, fiw, s, far=(i != NEAR[d]))
            arm_masks.append(np.array(_blank)[...,3] > 0)
        body = np.array(im)
        # weapon layer (far dagger occluded by torso/head on side/back)
        wim = Image.new("RGBA", (512,768), (0,0,0,0)); tips = []
        yy, xx = np.mgrid[0:768, 0:512]
        body_core_mask = (((xx-256)/68)**2+((yy-380)/162)**2<1) | (((xx-256)/62)**2+((yy-152)/88)**2<1)
        clipped = 0
        for i in order:
            shw, elw, fiw, bd, arc, s = joints_w[i]
            one = Image.new("RGBA", (512,768), (0,0,0,0))
            tip = draw_dagger(ImageDraw.Draw(one), fiw, bd); tips.append((i, tip))
            oa = np.array(one); om = oa[...,3] > 0
            if i != NEAR[d] and d not in FRONT:
                t_along = (xx-fiw[0])*bd[0] + (yy-fiw[1])*bd[1]
                overlap = om & body_core_mask & (t_along > 26)
                if overlap.any():
                    cut = om & (t_along >= t_along[overlap].min())
                    clipped += int(cut.sum()); oa[cut] = 0
            wim.alpha_composite(Image.fromarray(oa))
        weapon = snap(np.array(wim))
        # effects: slash arc(s) first, then finger hands OVER grips
        eim = Image.new("RGBA", (512,768), (0,0,0,0)); edr = ImageDraw.Draw(eim)
        for i in order:
            shw, elw, fiw, bd, arc, s = joints_w[i]
            if arc: draw_slash_arc(edr, fiw, bd, arc, FACING[d])
        arc_mask = np.array(eim)[...,3] > 0
        for i in order:
            shw, elw, fiw, bd, arc, s = joints_w[i]
            draw_hand_fingers(edr, fiw, bd, s, far=(i != NEAR[d]))
        effects = snap(np.array(eim))
        body, scarf, halo, core = snap(body), snap(scarf), snap(halo), snap(core)
        # clean layers: purple only in scarf
        for lay in (body, core, halo, weapon, effects):
            pm = purple_mask(lay)
            if pm.any(): lay[pm,:3] = C["dress"]
        _lab,_n = ndimage.label(body[...,3]>0, structure=np.array([[0,1,0],[1,1,1],[0,1,0]]))
        if _n > 1:  # drop detached gold-trim specks, 4-conn like validator
            _sz = ndimage.sum(np.ones_like(_lab),_lab,range(1,_n+1))
            body[~np.isin(_lab,[i+1 for i,z in enumerate(_sz) if z>=200])] = 0
        layers = [("body",body),("core",core),("scarf",scarf),("halo",halo),
                  ("weapon",weapon),("effects",effects)]
        comp = np.zeros((768,512,4), np.uint8)
        for _, lay in layers:
            m = lay[...,3] > 0; comp[m] = lay[m]
        base = f"elyra_attack_{d}_f{f}"
        save(comp, os.path.join(ROOT,"attack",d,base+"_512x768.png"))
        cell_layers = [(k, cell(lay)) for k, lay in layers]
        comp_c = np.zeros((384,256,4), np.uint8)
        for _, lay in cell_layers:
            m = lay[...,3] > 0; comp_c[m] = lay[m]
        save(comp_c, os.path.join(ROOT,"attack",d,base+"_256x384.png"))
        for (k, lay), (_, lay_c) in zip(layers, cell_layers):
            save(lay, os.path.join(ROOT,"attack",d,"layers",f"{base}_{k}_512x768.png"))
            save(lay_c, os.path.join(ROOT,"attack",d,"layers",f"{base}_{k}_256x384.png"))
        # ---- measured checks ----
        wm, em = weapon[...,3] > 0, effects[...,3] > 0
        lab, n = ndimage.label(wm, structure=np.ones((3,3)))
        dist_eff = ndimage.distance_transform_edt(~em)
        detached = sum(int((lab==i).sum()) for i in range(1,n+1)
                       if dist_eff[lab==i].min() > 2)
        # finger coverage: effects px within 14px of grip axis segment
        finger_px = []
        for i in range(2):
            fiw, bd = joints_w[i][2], joints_w[i][3]
            t = (xx-fiw[0])*bd[0] + (yy-fiw[1])*bd[1]
            perp_d = np.abs((xx-fiw[0])*(-bd[1]) + (yy-fiw[1])*bd[0])
            finger_px.append(int((em & (t>-20) & (t<20) & (perp_d<15)).sum()))
        # arm connectivity: arm pixels overlapping/adjacent to pre-arm torso
        arm_touch = []
        _dist_torso = ndimage.distance_transform_edt(~(torso_mask | (scarf[...,3]>0)))
        arm_gap = [round(float(_dist_torso[m].min()),1) if m.any() else 999 for m in arm_masks]
        for m in arm_masks: arm_touch.append(int((m & torso_mask).sum()))
        # arc touches blade?
        arc_touch = None
        if arc_mask.any():
            arc_touch = float(ndimage.distance_transform_edt(~wm)[arc_mask].min())
        # cross point / crotch box
        cross_pt = None
        if f == 4:
            p = seg_intersect(joints_w[0][2], dict(tips)[0], joints_w[1][2], dict(tips)[1])
            cross_pt = [round(float(p[0]),1), round(float(p[1]),1)] if p is not None else None
        crotch = int((wm[450:545, 212:300]).sum()) if d in FRONT else 0
        # feet / weight: bottom-band foot centroids
        op = comp[...,3] > 0; ys, xs = np.where(op)
        feet_bottom = int(ys.max())+1
        band = op.copy(); band[:feet_bottom-46] = False
        lab2, n2 = ndimage.label(band, structure=np.ones((3,3)))
        cents = []
        for i in range(1, n2+1):
            yy2, xx2 = np.where(lab2 == i)
            if len(yy2) >= 120: cents.append((float(xx2.mean()), float(yy2.max())))
        foot_sep = round(max([abs(cents[a][0]-cents[b][0]) for a in range(len(cents))
                              for b in range(len(cents))] or [0]),1)
        # twist measure: shoulder dy difference after warp
        sh_dy = round(float(joints_w[1][0][1]-joints_w[0][0][1]),1)
        head_dx = round(float(warp_pt((256,150),d,f)[0]-256),1)
        hip_dx = round(float(warp_pt((256,450),d,f)[0]-256),1)
        joints = []
        for i in range(2):
            shw, elw, fiw, bd, arc, s = joints_w[i]
            idle_fi = np.array(ANCH[d][i][2],float); idle_el = np.array(ANCH[d][i][1],float)
            joints.append({"side":i, "shoulder":[round(float(shw[0]),1),round(float(shw[1]),1)],
                "elbow":[round(float(elw[0]),1),round(float(elw[1]),1)],
                "fist":[round(float(fiw[0]),1),round(float(fiw[1]),1)],
                "fist_disp_px":round(float(np.hypot(*(fiw-idle_fi))),1),
                "elbow_disp_px":round(float(np.hypot(*(elw-idle_el))),1),
                "blade_dir":[round(float(bd[0]),3),round(float(bd[1]),3)],
                "tip":[round(float(dict(tips)[i][0]),1),round(float(dict(tips)[i][1]),1)]})
        rec = np.zeros_like(comp)
        for _, lay in layers:
            m = lay[...,3] > 0; rec[m] = lay[m]
        rec_c = np.zeros_like(comp_c)
        for _, lay in cell_layers:
            m = lay[...,3] > 0; rec_c[m] = lay[m]
        _pk=(comp[op][:,0].astype(np.int32)<<16)|(comp[op][:,1].astype(np.int32)<<8)|comp[op][:,2]
        _pal_pk=set(((PAL[:,0]<<16)|(PAL[:,1]<<8)|PAL[:,2]).tolist())
        _u,_cnt=np.unique(_pk,return_counts=True)
        off_pal=int(sum(int(c) for u,c in zip(_u.tolist(),_cnt.tolist()) if u not in _pal_pk))
        c = {"joints":joints, "base":f"{state} f{bf}",
             "finger_over_grip_px":finger_px, "arm_torso_overlap_px":arm_touch, "arm_torso_gap_px":arm_gap,
             "weapon_components":int(n), "detached_weapon_px":int(detached),
             "far_occluded_px":int(clipped), "arc_px":int(arc_mask.sum()),
             "arc_to_blade_dist_px":arc_touch, "cross_point":cross_pt,
             "crotch_box_weapon_px_front":crotch, "feet_bottom":feet_bottom,
             "foot_sep_px":foot_sep, "shoulder_dy_twist_px":sh_dy,
             "head_dx":head_dx, "hip_dx":hip_dx,
             "recon_exact_master":bool(np.array_equal(rec,comp)),
             "recon_exact_cell":bool(np.array_equal(rec_c,comp_c)),
             "off_palette_px":off_pal,
             "purple_px":int(purple_mask(comp).sum()),
             "purple_outside_scarf_px":int((purple_mask(comp)&~(scarf[...,3]>0)).sum()),
             "purple_pct":round(100*purple_mask(comp).sum()/max(op.sum(),1),2),
             "halo_px":int((halo[...,3]>0).sum()),
             "halo_colours":sorted('#%02x%02x%02x'%tuple(px) for px in
                 np.unique(halo[halo[...,3]>0][:,:3].reshape(-1,3),axis=0).tolist()),
             "semi_alpha_px":int(((comp[...,3]>0)&(comp[...,3]<255)).sum())}
        checks["attack"][base] = c
        if min(finger_px) < 320: fail(f"{base} finger coverage {finger_px}")
        if max(arm_gap) > 3: fail(f"{base} arm not connected gap {arm_gap} overlap {arm_touch}")
        if detached > 0: fail(f"{base} detached weapon {detached}")
        if arc_mask.any() and arc_touch > 0: fail(f"{base} arc detached {arc_touch}")
        if f == 4 and (cross_pt is None or not (235 <= cross_pt[1] <= 335)):
            fail(f"{base} cross point {cross_pt}")
        if crotch > 0 and f == 4: fail(f"{base} crotch weapon {crotch}")
        if not c["recon_exact_master"] or not c["recon_exact_cell"]: fail(f"{base} recon")
        if off_pal: fail(f"{base} off palette {off_pal}")
        if c["purple_outside_scarf_px"]: fail(f"{base} purple outside scarf")
        if min(j["fist_disp_px"] for j in joints) < 12: fail(f"{base} fist disp")

if os.environ.get("ATTACK_ONLY"):
    json.dump(checks, open(os.path.join(ROOT,
        "checks_partial_"+os.environ.get("ONLY_DIRS","all").replace(",","-")+".json"),"w"), indent=1)
    raise SystemExit(0)
import glob as _glob
for _pf in sorted(_glob.glob(os.path.join(ROOT,"checks_partial_*.json"))):
    _pc = json.load(open(_pf))
    for _k,_v in _pc["attack"].items(): checks["attack"].setdefault(_k,_v)
    checks["failures"] += [x for x in _pc["failures"] if x not in checks["failures"]]
save(np.zeros((768,512,4),np.uint8),
     os.path.join(ROOT,"weapon","elyra_idle_weapon-layer_EMPTY_512x768.png"))
ref = Image.new("RGBA",(512,384),(0,0,0,0)); rd = ImageDraw.Draw(ref)
draw_dagger(rd,(150,190),(0.55,0.835)); draw_dagger(rd,(362,190),(-0.55,0.835))
draw_hand_fingers(rd,(150,190),(0.55,0.835),-1); draw_hand_fingers(rd,(362,190),(-0.55,0.835),1)
save(snap(np.array(ref)), os.path.join(ROOT,"weapon","elyra_dual-dagger_grip_reference_512x384.png"))

# ---------------- portraits: same design sheet as A sprite ----------------
EXPR = [("01","cold-android","H0 full"),("02","curious","H1 hairline"),
        ("03","gentle","H2 cracked"),("04","hurt","H2/H3 chip"),
        ("05","determined","H3 segment missing"),("06","wonder","H3 fractured"),
        ("07","grief","H3/H4 half"),("08","human-smile","H4 broken/gone")]
HALO_GAPS = [[],[(-72,-63)],[(-76,-60),(18,31)],[(-82,-58),(14,36)],
             [(-88,-46)],[(-92,-52),(-2,24),(138,154)],[(-102,-24),(28,58)],None]

def portrait_halo(stage_idx):
    """A-sprite halo golds, thin ellipse, transparent interior, stage gaps."""
    im = Image.new("RGBA",(512,720),(0,0,0,0)); dr = ImageDraw.Draw(im)
    box = [72, 18, 440, 158]
    gaps = HALO_GAPS[min(stage_idx,7)]
    if gaps is None: segs = [(158,186),(-18,4)]
    else:
        segs = [(165,360),(0,15)]
        for g0,g1 in [(a%360,b%360) for a,b in gaps]:
            nxt = []
            for a0,a1 in segs:
                if g1 <= a0 or g0 >= a1: nxt.append((a0,a1)); continue
                if g0 > a0: nxt.append((a0,g0))
                if g1 < a1: nxt.append((g1,a1))
            segs = nxt
    for a0,a1 in segs:
        dr.arc(box,a0,a1,fill=C["halo_dk"]+(255,),width=13)
        dr.arc(box,a0,a1,fill=C["halo"]+(255,),width=9)
        dr.arc([box[0]+3,box[1]+3,box[2]-3,box[3]-3],a0,a1,fill=C["halo_hi"]+(255,),width=3)
    return snap(np.array(im))

# ---- adult portrait repaint: longer narrower face, small almond eyes with
# SOLID crimson iris (no ring), strand hairline (no black part blob),
# painted folded scarf. Hair mass + halo stages kept from source design.
HAIR = [(254,253,251),(249,242,239),(234,227,225),(216,210,213),(199,192,199),(171,168,180)]
LIP=(145,91,107); LIP_DK=(91,57,62); BROW=(119,107,116); BLUSH=(217,187,167)
EXPR_FACE = [
 dict(open=.55,brow=0,  mouth="flat",   gaze=0,  blush=0),   # 01 cold
 dict(open=1.0,brow=-12,mouth="o",      gaze=-4, blush=1),   # 02 curious
 dict(open=.30,brow=-4, mouth="smile",  gaze=0,  blush=1),   # 03 gentle
 dict(open=.38,brow=14, mouth="grimace",gaze=3,  blush=0),   # 04 hurt (brow inner up)
 dict(open=.62,brow=-16,mouth="firm",   gaze=0,  blush=0),   # 05 determined (inner down)
 dict(open=1.0,brow=-14,mouth="parted", gaze=0,  blush=1),   # 06 wonder
 dict(open=.42,brow=16, mouth="down",   gaze=-3, blush=0, tear=1),  # 07 grief
 dict(open=.85,brow=-6, mouth="grin",   gaze=0,  blush=1),   # 08 human smile
]
def _curve(draw, pts, fill, width=3):
    sm=[]
    for a,b in zip(pts[:-1],pts[1:]):
        a,b=np.array(a,float),np.array(b,float)
        sm += [tuple(a+(b-a)*k/8) for k in range(8)]
    sm.append(tuple(pts[-1])); draw.line(sm, fill=fill+(255,), width=width, joint="curve")

def _eye(draw, cx, cy, side, prm):
    w, h = 30, 7+13*prm["open"]
    # almond mask layer: white + SOLID iris + pupil + highlight, clipped
    lay = Image.new("RGBA",(512,720),(0,0,0,0)); ld = ImageDraw.Draw(lay)
    upper=[(cx-w,cy+2),(cx-w*.55,cy-h),(cx,cy-h-3),(cx+w*.6,cy-h+1),(cx+w,cy-1)]
    lower=[(cx+w,cy-1),(cx+w*.5,cy+h*.72),(cx,cy+h*.85),(cx-w*.55,cy+h*.6),(cx-w,cy+2)]
    ld.polygon(upper+lower, fill=(254,253,251,255))
    gx = cx+prm["gaze"]; ir = 12.5
    ld.ellipse([gx-ir,cy-ir+2,gx+ir,cy+ir+2], fill=C["eye"]+(255,))          # solid iris, NO ring
    ld.pieslice([gx-ir,cy-ir+2,gx+ir,cy+ir+2], 25, 155, fill=C["eye_dk"]+(255,))  # bottom shade crescent
    ld.ellipse([gx-4.5,cy-2.5,gx+4.5,cy+6.5], fill=C["ink"]+(255,))          # pupil
    ld.ellipse([gx-7,cy-8,gx-2,cy-3], fill=(254,253,251,255))                # highlight
    mask = Image.new("L",(512,720),0); ImageDraw.Draw(mask).polygon(upper+lower, fill=255)
    lay.putalpha(mask); draw._image.alpha_composite(lay)
    # upper lash (thick, winged), lower lid, crease, under-eye shadow
    _curve(draw, [(cx-w-3,cy+3)]+upper+[(cx+w+7,cy-6)], C["ink"], 6)
    _curve(draw, lower, (138,120,110), 2)
    _curve(draw, [(cx-w*.8,cy-h-11),(cx,cy-h-16),(cx+w*.8,cy-h-10)], BLUSH, 3)
    _curve(draw, [(cx-w*.6,cy+h+7),(cx,cy+h+11),(cx+w*.6,cy+h+6)], BLUSH, 2)

def _mouth(draw, kind):
    cx, cy = 256, 540
    if kind=="flat":
        _curve(draw,[(cx-17,cy),(cx,cy+2),(cx+17,cy)],LIP_DK,4)
        _curve(draw,[(cx-11,cy+6),(cx,cy+9),(cx+11,cy+6)],LIP,3)
    elif kind=="o":
        draw.ellipse([cx-8,cy-6,cx+8,cy+11],fill=LIP_DK+(255,),outline=LIP+(255,),width=3)
    elif kind=="smile":
        _curve(draw,[(cx-20,cy-3),(cx-7,cy+6),(cx+8,cy+6),(cx+21,cy-4)],LIP_DK,4)
        _curve(draw,[(cx-12,cy+10),(cx,cy+14),(cx+12,cy+10)],LIP,3)
    elif kind=="grimace":
        draw.rounded_rectangle([cx-19,cy-5,cx+19,cy+10],5,fill=(254,253,251,255),outline=LIP_DK+(255,),width=3)
        draw.line([(cx-19,cy+2),(cx+19,cy+2)],fill=LIP_DK+(255,),width=2)
        for x in (-10,0,10): draw.line([(cx+x,cy-4),(cx+x,cy+9)],fill=BLUSH+(255,),width=2)
    elif kind=="firm":
        _curve(draw,[(cx-18,cy+2),(cx,cy-1),(cx+18,cy+2)],LIP_DK,5)
    elif kind=="parted":
        draw.pieslice([cx-16,cy-9,cx+16,cy+15],0,180,fill=LIP_DK+(255,))
        _curve(draw,[(cx-16,cy+2),(cx,cy-3),(cx+16,cy+2)],LIP,4)
        _curve(draw,[(cx-10,cy+11),(cx,cy+15),(cx+10,cy+11)],LIP,3)
    elif kind=="down":
        _curve(draw,[(cx-18,cy+7),(cx,cy-2),(cx+18,cy+7)],LIP_DK,4)
        _curve(draw,[(cx-10,cy+12),(cx,cy+9),(cx+10,cy+12)],LIP,2)
    elif kind=="grin":  # lips + teeth, not a black blob
        draw.pieslice([cx-24,cy-12,cx+24,cy+20],0,180,fill=(254,253,251,255))
        draw.arc([cx-24,cy-12,cx+24,cy+20],0,180,fill=LIP_DK+(255,),width=4)
        _curve(draw,[(cx-24,cy+3),(cx,cy-3),(cx+24,cy+3)],LIP,5)
        draw.line([(cx-17,cy+9),(cx+17,cy+9)],fill=BLUSH+(255,),width=2)

def paint_portrait(base, idx):
    prm = EXPR_FACE[idx]
    base = base.copy(); base[:98]=0
    yy,xx = np.mgrid[0:720,0:512]
    disc = (((xx-256)/168)**2+((yy-88)/62)**2<1)&(base[...,:3].astype(int).mean(2)<78)
    base[disc&(yy<185)]=0; base[(yy<162)&(base[...,:3].astype(int).mean(2)<150)]=0
    im = Image.fromarray(base); dr = ImageDraw.Draw(im)
    # dress shoulders + neck (under scarf)
    dr.polygon([(8,720),(504,720),(462,648),(376,612),(136,612),(50,648)],fill=C["dress_sh"]+(255,))
    dr.polygon([(50,648),(136,612),(376,612),(462,648),(504,720),(420,720),(388,664),(124,664),(92,720),(8,720)],fill=C["dress"]+(255,))
    dr.polygon([(232,548),(280,548),(276,626),(236,626)],fill=C["skin"]+(255,))
    dr.polygon([(232,548),(280,548),(278,584),(234,584)],fill=C["skin_sh"]+(255,))  # jaw shadow on neck
    # cover old chibi eyes outer parts with side hair masses
    for sgn in (-1,1):
        cx0 = 256+sgn*118
        dr.polygon([(cx0,330),(256+sgn*196,360),(256+sgn*188,560),(256+sgn*120,610),(256+sgn*96,470)],
                   fill=HAIR[2]+(255,))
    # adult face: long, narrow jaw, defined chin
    face=[(190,312),(322,312),(342,366),(348,428),(338,486),(314,540),(284,580),(256,598),(228,580),(198,540),(174,486),(164,428),(170,366)]
    dr.polygon(face,fill=C["skin_hi"]+(255,))
    dr.polygon([(308,330),(342,366),(348,428),(338,486),(314,540),(284,580),(274,556),(294,470),(298,390)],fill=(252,230,212,255))  # light plane
    dr.polygon([(190,312),(210,326),(202,470),(198,540),(174,486),(164,428),(170,366)],fill=C["skin"]+(255,))  # shadow plane
    dr.polygon([(224,578),(288,578),(256,596)],fill=C["skin_hi"]+(255,))
    if prm["blush"]:
        for cx in (200,312): dr.ellipse([cx-19,484,cx+19,500],fill=BLUSH+(255,))
    # nose
    _curve(dr,[(258,466),(255,488),(250,497)],C["skin_sh"],3)
    _curve(dr,[(243,503),(256,508),(269,503)],(138,120,110),3)
    # brows (tapered, expression angle: brow>0 inner up, <0 inner down/raised)
    for sgn,cx in ((-1,206),(1,306)):
        inner=(cx-sgn*27, 402-prm["brow"] if prm["brow"]>0 else 402+prm["brow"]*0.55)
        outer=(cx+sgn*29, 398+(6 if prm["brow"]<0 else 0))
        mid=((inner[0]+outer[0])/2,(inner[1]+outer[1])/2-5)
        dr.polygon([inner,mid,outer,(outer[0],outer[1]+6),(mid[0],mid[1]+7),(inner[0],inner[1]+6)],fill=BROW+(255,))
    _eye(dr,206,440,-1,prm); _eye(dr,306,440,1,prm)
    if prm.get("tear"):
        _curve(dr,[(196,462),(192,500),(194,532)],(168,214,244),4)
        dr.ellipse([188,530,200,546],fill=(168,214,244,255))
    _mouth(dr,prm["mouth"])
    # hairline: kill black part blob, sweep strand locks over forehead
    dr.polygon([(196,262),(220,168),(256,140),(296,168),(322,262),(344,352),(164,352)],fill=HAIR[1]+(255,))
    dr.ellipse([202,118,314,198],fill=HAIR[1]+(255,))  # crown part blob covered
    for x0 in range(208,312,20):
        _curve(dr,[(x0,168),(x0+6,224),(x0+2,286)],HAIR[3],2)
    locks=[(162,312,220,386),(208,290,262,364),(250,286,306,380),(296,296,352,392)]
    for i,(x0,y0,x1,y1) in enumerate(locks):
        mx=(x0+x1)//2; sweep=-10 if mx<256 else 10
        dr.polygon([(x0,y0),(x1,y0-8),(mx+sweep+14,(y0+y1)//2),(mx+sweep,y1),(mx+sweep-16,(y0+y1)//2)],fill=HAIR[1+i%2]+(255,),outline=HAIR[2]+(255,))
        _curve(dr,[(mx,y0+8),(mx+sweep//2,(y0+y1)//2),(mx+sweep,y1-8)],HAIR[4],2)
    for x0 in range(150,380,38):  # painted strand lines on crown
        _curve(dr,[(x0,150+abs(x0-256)//6),(x0+8,220),(x0+2,292)],HAIR[3],2)
    # side locks framing face, layered strands to shoulders
    for sgn in (-1,1):
        for k,(off,ln,col) in enumerate([(0,648,HAIR[2]),(30,616,HAIR[1]),(56,578,HAIR[2])]):
            xo=256+sgn*(154-off); xi=256+sgn*(124-off//2); xm=256+sgn*(138-off)
            dr.polygon([(xo,326),(xi,348),(xi+sgn*10,448),(xi+sgn*4,ln-64),(xm,ln),
                        (xo-sgn*8,ln-88),(xo+sgn*2,452)],fill=col+(255,),outline=HAIR[3]+(255,))
            _curve(dr,[(xm,372),(xm-sgn*6,480),(xm,ln-34)],HAIR[3],2)
    # painted scarf: two folded wraps + knot + tail (multi-tone, curved folds)
    dr.polygon([(84,612),(170,588),(342,588),(428,612),(446,664),(356,690),(156,690),(66,664)],
               fill=C["scarf_sh"]+(255,),outline=C["scarf_dk"]+(255,))
    dr.polygon([(84,612),(256,644),(428,612),(446,664),(356,690),(156,690),(66,664)],fill=C["scarf"]+(255,))
    dr.polygon([(104,606),(256,632),(408,606),(420,628),(256,658),(92,630)],fill=(105,54,141,255))
    for x0 in range(124,404,72):  # curved fold shading + highlight
        _curve(dr,[(x0,610),(x0+22,640),(x0+14,676)],C["scarf_dk"],5)
        _curve(dr,[(x0+20,608),(x0+32,634),(x0+26,666)],(147,107,187),3)
    _curve(dr,[(84,612),(256,644),(428,612)],C["scarf_dk"],4)
    dr.polygon([(120,652),(256,682),(392,652),(404,690),(330,712),(182,712),(108,690)],fill=C["scarf_sh"]+(255,))
    for x0 in range(150,380,56):
        _curve(dr,[(x0,668),(x0+16,690),(x0+10,710)],C["scarf_dk"],4)
    # knot left + long tail over dress
    dr.ellipse([138,626,196,678],fill=C["scarf_sh"]+(255,),outline=C["scarf_dk"]+(255,),width=3)
    dr.ellipse([150,636,184,668],fill=C["scarf"]+(255,))
    _curve(dr,[(152,640),(168,652),(182,664)],C["scarf_dk"],3)
    dr.polygon([(156,668),(222,660),(252,720),(168,720),(160,694)],fill=C["scarf"]+(255,),outline=C["scarf_dk"]+(255,))
    _curve(dr,[(186,672),(198,696),(204,718)],C["scarf_sh"],6)
    _curve(dr,[(212,668),(226,694),(234,716)],(105,54,141),4)
    # hair tips over scarf shoulders
    for sgn in (-1,1):
        dr.polygon([(256+sgn*148,566),(256+sgn*118,584),(256+sgn*128,648),(256+sgn*144,628)],
                   fill=HAIR[2]+(255,),outline=HAIR[3]+(255,))
    out=np.array(im)
    pm=purple_mask(out); pm[575:]=False
    if pm.any(): out[pm,:3]=(119,107,116)
    return snap(out)

portrait_imgs = {}
for idx,(num,name,stage) in enumerate(EXPR):
    stem = f"elyra_expr{num}_{name}"
    src = load(os.path.join(B21,"portraits","base",f"{stem}_base_512x720.png"))
    base = paint_portrait(src, idx)
    halo = portrait_halo(idx)
    comp = base.copy(); m = halo[...,3] > 0; comp[m] = halo[m]
    save(base, os.path.join(ROOT,"portraits","base",f"{stem}_base_512x720.png"))
    save(halo, os.path.join(ROOT,"portraits","halo-layer",f"{stem}_halo_512x720.png"))
    save(comp, os.path.join(ROOT,"portraits","composite",f"{stem}_512x720.png"))
    base_c, halo_c = down(base,(256,360)), down(halo,(256,360))
    comp_c = base_c.copy(); m = halo_c[...,3] > 0; comp_c[m] = halo_c[m]
    save(base_c, os.path.join(ROOT,"portraits","runtime256",f"{stem}_base_256x360.png"))
    save(halo_c, os.path.join(ROOT,"portraits","runtime256",f"{stem}_halo_256x360.png"))
    save(comp_c, os.path.join(ROOT,"portraits","runtime256",f"{stem}_256x360.png"))
    op = comp[...,3] > 0
    cols = set(map(tuple, np.unique(comp[op][:,:3].reshape(-1,3),axis=0).tolist()))
    yy, xx = np.mgrid[0:720,0:512]
    interior = (((xx-256)/150)**2 + ((yy-88)/48)**2 < 1) & (yy < 102)
    eye_box = comp[408:472,168:344]
    iris_px = int((np.all(eye_box[...,:3]==C["eye"],axis=2)).sum())
    iris_dk_px = int((np.all(eye_box[...,:3]==C["eye_dk"],axis=2)).sum())
    hairline_dark = int(((comp[238:330,214:298,:3].astype(int).mean(2)<70)&
                         (comp[238:330,214:298,3]>0)).sum())
    mouth_dark = int(((comp[522:562,222:290,:3].astype(int).mean(2)<70)&
                      (comp[522:562,222:290,3]>0)).sum())
    c = {"stage":stage, "halo_px":int((halo[...,3]>0).sum()),
         "halo_colours":sorted('#%02x%02x%02x'%tuple(px) for px in
             np.unique(halo[halo[...,3]>0][:,:3].reshape(-1,3),axis=0).tolist()),
         "halo_interior_opaque_px":int((comp[...,3][interior]>0).sum()),
         "choker_gold_px":int(gold_mask(base)[560:606,196:316].sum()),
         "purple_above_scarf_px":int(purple_mask(comp)[:568].sum()),
         "scarf_colours_present":[('#%02x%02x%02x'%C[k]) for k in ("scarf","scarf_sh","scarf_dk")
             if C[k] in cols],
         "skin_colours_present":[('#%02x%02x%02x'%C[k]) for k in ("skin","skin_hi","skin_sh")
             if C[k] in cols],
         "eye_colours_present":[('#%02x%02x%02x'%C[k]) for k in ("eye","eye_dk") if C[k] in cols],
         "iris_solid_px":iris_px, "iris_dark_crescent_px":iris_dk_px,
         "hairline_dark_blob_px":hairline_dark, "mouth_dark_px":mouth_dark,
         "off_palette_px":int(sum(int(c) for u,c in zip(*[x.tolist() for x in np.unique(
             (comp[op][:,0].astype(np.int32)<<16)|(comp[op][:,1].astype(np.int32)<<8)|comp[op][:,2],
             return_counts=True)]) if u not in set(((PAL[:,0]<<16)|(PAL[:,1]<<8)|PAL[:,2]).tolist()))),
         "recon_exact_master":bool(np.array_equal(
             np.where((halo[...,3]>0)[...,None], halo, base), comp)),
         "recon_exact_runtime":bool(np.array_equal(
             np.where((halo_c[...,3]>0)[...,None], halo_c, base_c), comp_c))}
    checks["portraits"][stem] = c
    if c["purple_above_scarf_px"] or c["choker_gold_px"] or c["off_palette_px"]: fail(stem)
    if hairline_dark > 40: fail(stem+f" hairline dark blob {hairline_dark}")
    if mouth_dark > 260: fail(stem+f" mouth dark blob {mouth_dark}")
    if iris_px < 120: fail(stem+f" iris solid px {iris_px}")
    if not c["recon_exact_master"] or not c["recon_exact_runtime"]: fail(stem+" recon")
    portrait_imgs[num] = comp

for hi, hname in enumerate(["h0_full","h1_hairline","h2_cracked","h3_fractured","h4_broken"]):
    halo = portrait_halo([0,1,2,5,7][hi])
    save(halo, os.path.join(ROOT,"portraits","halo-canonical",f"elyra_halo_{hname}_512x720.png"))
    checks["portraits"][f"canonical_{hname}"] = {"halo_px":int((halo[...,3]>0).sum())}

# ---------------- previews ----------------
def font(sz):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p,sz) if os.path.exists(p) else ImageFont.load_default()
def on_bg(a, size, bg=(18,17,24)):
    im = Image.new("RGBA", a.shape[1::-1], bg+(255,)); im.alpha_composite(Image.fromarray(a))
    return im.resize(size, Image.LANCZOS).convert("RGB")
def sheet(items, cols, cw, ch, title, path, bg=(18,17,24)):
    rows = math.ceil(len(items)/cols)
    im = Image.new("RGB",(cols*cw+24, rows*ch+70),(14,13,20)); dr = ImageDraw.Draw(im)
    dr.text((24,18),title,fill=(240,225,190),font=font(22))
    for i,(a,label) in enumerate(items):
        x,y = 24+(i%cols)*cw, 62+(i//cols)*ch
        im.paste(on_bg(a,(cw-16,ch-42),bg),(x,y))
        dr.text((x,y+ch-36),label,fill=(235,230,220),font=font(15))
    im.save(path)

def atk(d,f): return load(os.path.join(ROOT,"attack",d,f"elyra_attack_{d}_f{f}_512x768.png"))
sheet([(atk(d,2),f"attack {d} f2 slash") for d in DIRS],8,196,360,
      "ELYRA ATTACK cycle23-b CANDIDATE 8-dir slash — short daggers, twist/lunge, glove fingers over grip. Look NOT RUN",
      os.path.join(ROOT,"preview_attack_8dir_dark.png"))
sheet([(atk(d,4),f"attack {d} f4 cross-chest") for d in DIRS],8,196,360,
      "ELYRA ATTACK cycle23-b cross-at-chest 8-dir — fists at sternum, elbows out, no waist/crotch X",
      os.path.join(ROOT,"preview_attack_cross_8dir_dark.png"))
sheet([(atk(d,f),f"{d} f{f}") for d in ("s","e","n") for f in range(6)],6,196,360,
      "ELYRA ATTACK cycle23-b sequence s/e/n f0 ready f1 windup f2 slashR f3 slashL f4 cross-chest f5 recover",
      os.path.join(ROOT,"preview_attack_sequence_dark.png"))
# grip zoom: tight crop around striker fist, NEAREST upscale (fingers readable)
items = []
for d,f in [("s",2),("s",4),("e",2),("n",4),("se",2),("w",3)]:
    a = atk(d,f); j = checks["attack"][f"elyra_attack_{d}_f{f}"]["joints"]
    fi = j[1 if f==2 else 0]["fist"] if f in (2,3) else j[1]["fist"]
    x0 = int(np.clip(fi[0]-150,0,512-300)); y0 = int(np.clip(fi[1]-190,0,768-380))
    crop = a[y0:y0+380, x0:x0+300]
    big = np.array(Image.fromarray(crop).resize((600,760), Image.NEAREST))
    items.append((big, f"grip zoom {d} f{f} fist@{fi}"))
sheet(items,3,420,620,"GRIP ZOOM cycle23-b — curled glove fingers + thumb OVER short-dagger grip, elbow/forearm anatomy",
      os.path.join(ROOT,"preview_grip_zoom_dark.png"))
items = []
for d in ("s","n"):
    for k in ("body","core","scarf","halo","weapon","effects"):
        items.append((load(os.path.join(ROOT,"attack",d,"layers",
            f"elyra_attack_{d}_f2_{k}_512x768.png")), f"{d} f2 {k}"))
sheet(items,6,196,360,"LAYERS cycle23-b clean 6: body/core/scarf/halo/weapon/effects(arc+fingers)",
      os.path.join(ROOT,"preview_layers_dark.png"))
sheet([(portrait_imgs[n],f"{n} {name} {stage}") for n,name,stage in EXPR],4,392,620,
      "ELYRA PORTRAITS cycle23-b — adult face, solid iris no ring, strand hairline, painted folded scarf. Look NOT RUN",
      os.path.join(ROOT,"preview_portraits_dark.png"))
# design sheet: sprite A idle + attack + portrait + swatches
sprite_a = load(os.path.join(A21,"idle","s","elyra_idle_s_f0_512x768.png"))
sheet([(sprite_a,"cycle22-a sprite idle s (canonical)"),(atk("s",2),"cycle23-b attack s f2"),
       (atk("s",4),"cycle23-b attack s f4 cross"),(portrait_imgs["01"],"portrait 01 H0"),
       (portrait_imgs["08"],"portrait 08 H4")],5,300,520,
      "DESIGN SHEET cycle23-b = cycle22-a: halo #ffcc28/#f6ab1b scarf #5e3b7b skin #fde2ca eye #cd1e2c",
      os.path.join(ROOT,"preview_design_sheet_dark.png"))
old_atk = load(os.path.join(B21,"attack","s","elyra_attack_s_f4_512x768.png"))
old_grip = load(os.path.join(B21,"attack","s","elyra_attack_s_f2_512x768.png"))
old_por = load(os.path.join(B21,"portraits","composite","elyra_expr01_cold-android_512x720.png"))
sheet([(old_grip,"cycle22-b attack s f2"),(atk("s",2),"cycle23-b attack s f2"),
       (old_atk,"cycle22-b cross (waist X)"),(atk("s",4),"cycle23-b cross-at-chest"),
       (old_por,"cycle22-b portrait 01"),(portrait_imgs["01"],"cycle23-b portrait 01")],
      6,260,500,"BEFORE / AFTER cycle22-b -> cycle23-b",
      os.path.join(ROOT,"preview_before_after_dark.png"))

atk_c = list(checks["attack"].values())
por = [v for k,v in checks["portraits"].items() if k.startswith("elyra")]
checks["summary"] = {
 "attack_frames":len(atk_c), "portraits":len(por),
 "palette":"elyra-cycle22-a canonical (exact copy, re-snapped)",
 "blade_len_px":BLADE_LEN, "blade_len_cycle22_px":132,
 "min_finger_over_grip_px":min(min(c["finger_over_grip_px"]) for c in atk_c),
 "max_arm_torso_gap_px":max(max(c["arm_torso_gap_px"]) for c in atk_c),
 "detached_weapon_px_total":sum(c["detached_weapon_px"] for c in atk_c),
 "arc_frames":sum(1 for c in atk_c if c["arc_px"]>0),
 "arc_to_blade_dist_max_px":max(c["arc_to_blade_dist_px"] for c in atk_c if c["arc_px"]>0),
 "cross_point_y_range_all_dirs":[min(checks["attack"][f"elyra_attack_{d}_f4"]["cross_point"][1] for d in DIRS),max(checks["attack"][f"elyra_attack_{d}_f4"]["cross_point"][1] for d in DIRS)],
 "cross_point_y_max_all_dirs":max(checks["attack"][f"elyra_attack_{d}_f4"]["cross_point"][1]
                               for d in DIRS),
 "crotch_box_weapon_px_f4_front_total":sum(
     checks["attack"][f"elyra_attack_{d}_f4"]["crotch_box_weapon_px_front"] for d in FRONT),
 "twist_shoulder_dy_abs_max_px":max(abs(c["shoulder_dy_twist_px"]) for c in atk_c),
 "lunge_head_minus_hip_dx_e_f2":round(checks["attack"]["elyra_attack_e_f2"]["head_dx"]
     -checks["attack"]["elyra_attack_e_f2"]["hip_dx"],1),
 "feet_bottom_range":[min(c["feet_bottom"] for c in atk_c),max(c["feet_bottom"] for c in atk_c)],
 "recon_exact_master":sum(c["recon_exact_master"] for c in atk_c),
 "recon_exact_cell":sum(c["recon_exact_cell"] for c in atk_c),
 "off_palette_px_total":sum(c["off_palette_px"] for c in atk_c)+sum(c["off_palette_px"] for c in por),
 "purple_outside_scarf_px_total":sum(c["purple_outside_scarf_px"] for c in atk_c),
 "purple_pct_max":max(c["purple_pct"] for c in atk_c),
 "halo_colours_attack":sorted({h for c in atk_c for h in c["halo_colours"]}),
 "portrait_halo_interior_opaque_max":max(c["halo_interior_opaque_px"] for c in por),
 "failures":checks["failures"]}
json.dump(checks, open(os.path.join(ROOT,"checks.json"),"w"), indent=1)
print(json.dumps(checks["summary"], indent=1))
