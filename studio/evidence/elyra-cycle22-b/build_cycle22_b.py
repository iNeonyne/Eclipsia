#!/usr/bin/env python3
"""Elyra cycle22 lane B CANDIDATE: attack 8-dir + portraits, fixed vs cycle21-b.

Base = cycle21-A sprite layers (idle/walk) so halo/scarf/face/eye are the
SAME design as lane A by construction; shared palette = cycle21-A palette
canonical, everything re-snapped to it (palette_cycle22.json = exact copy of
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
A21 = os.path.join(EV, "elyra-cycle21-a")
B21 = os.path.join(EV, "elyra-cycle21-b")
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
BLADE_LEN = 132

# ---- canonical palette = cycle21-A, exact copy, re-snap everything ----
_pal_src = json.load(open(os.path.join(A21, "palette_cycle21.json")))
PAL = np.array(_pal_src["colours_rgb"], dtype=np.int32)
assert len(PAL) == 128 and len(set(map(tuple, PAL.tolist()))) == 128
json.dump({"count": 128, "colours": _pal_src["colours"],
           "colours_rgb": _pal_src["colours_rgb"],
           "note": "cycle22-b shared palette = elyra-cycle21-a palette canonical "
                   "(exact copy of colours); attack+portraits re-snapped to it; "
                   "Pixel Snapper not used"},
          open(os.path.join(ROOT, "palette_cycle22.json"), "w"), indent=1)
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
FRAME_POSE = [(8,0.15,8,4), (-12,-1.0,20,-10), (34,1.0,20,16),
              (34,-1.0,20,16), (16,0.0,-10,6), (6,-0.35,6,2)]
BASE_FRAME = [("idle",0), ("idle",0), ("walk",2), ("walk",6), ("idle",0), ("idle",0)]

def disp(x, y, d, f, layer="body"):
    """Screen displacement field (dx,dy) at source point(s) x,y."""
    F = np.array(FACING[d], float)
    lunge, twist, crouch, lag = FRAME_POSE[f]
    x = np.asarray(x, float); y = np.asarray(y, float)
    upper = np.clip((470-y)/280, 0, 1); upper = upper*upper*(3-2*upper)
    bell = np.exp(-((y-320)/150)**2)
    dx = F[0]*lunge*upper + F[0]*lunge*0.25*(1-upper)          # weight to front foot
    dx = dx + twist*22*((x-256)/120)*bell                       # torso twist shear
    dy = F[1]*lunge*0.32*upper                                  # lean toward facing (depth)
    dy = dy + twist*30*((x-256)/120)*np.clip((400-y)/220,0,1)   # shoulder drop/rise
    knots_y = [0,240,430,560,736]; knots_v = [0.7,1.0,0.45,0.15,0.0]
    dy = dy + crouch*np.interp(y, knots_y, knots_v)             # crouch, feet planted
    if f in (2,3) and layer in ("body","scarf"):
        leg_w = np.clip((y-470)/210,0,1); leg_w = leg_w*leg_w*(3-2*leg_w)
        side_t = np.tanh((x-256)/38)
        striker_sign = 1 if f == 2 else -1
        backness = np.clip(-striker_sign*side_t,0,1)
        dy = dy - 26*leg_w*backness*np.clip(1-abs(F[0]),0.25,1)   # back foot raised
        dx = dx + F[0]*20*leg_w*side_t + striker_sign*8*leg_w*np.clip(striker_sign*side_t,0,1)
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

# ---------------- connected arm + finger grip drawing ----------------
def bez(p0, p1, p2, n=26):
    t = np.linspace(0, 1, n)[:,None]
    return (1-t)**2*np.array(p0,float) + 2*(1-t)*t*np.array(p1,float) + t**2*np.array(p2,float)

def limb(draw, p0, pc, p1, w0, w1, fill, outline, hi=None, sh=None, side=1):
    pts = bez(p0, pc, p1)
    for i, p in enumerate(pts):  # outline pass
        w = (w0 + (w1-w0)*i/(len(pts)-1)) + 5
        draw.ellipse([p[0]-w/2, p[1]-w/2, p[0]+w/2, p[1]+w/2], fill=outline+(255,))
    for i, p in enumerate(pts):
        w = w0 + (w1-w0)*i/(len(pts)-1)
        draw.ellipse([p[0]-w/2, p[1]-w/2, p[0]+w/2, p[1]+w/2], fill=fill+(255,))
    if sh is not None:  # shadow side stripe following curve
        off = np.array([side*0.32, 0.18])
        for i, p in enumerate(pts[3:-3]):
            w = (w0 + (w1-w0)*(i+3)/(len(pts)-1))
            q = p + off*w
            draw.ellipse([q[0]-w*0.20, q[1]-w*0.20, q[0]+w*0.20, q[1]+w*0.20], fill=sh+(255,))
    if hi is not None:  # rim/highlight opposite side
        off = np.array([-side*0.34, -0.16])
        for i, p in enumerate(pts[2:-2]):
            w = (w0 + (w1-w0)*(i+2)/(len(pts)-1))
            q = p + off*w
            draw.ellipse([q[0]-3.2, q[1]-3.2, q[0]+3.2, q[1]+3.2], fill=hi+(255,))

def draw_arm(draw, sh, el, fi, side_sign):
    # upper arm: skin, rooted INSIDE torso (start pulled toward centre)
    root = np.array(sh,float) + np.array([-side_sign*16, 2])
    mid1 = (np.array(sh,float)+np.array(el,float))/2 + np.array([side_sign*7, 4])
    limb(draw, root, mid1, el, 26, 20, C["skin"], C["skin_out"],
         hi=C["skin_hi"], sh=C["skin_sh"], side=side_sign)
    # elbow joint
    draw.ellipse([el[0]-12, el[1]-12, el[0]+12, el[1]+12], fill=C["skin"]+(255,),
                 outline=C["skin_out"]+(255,), width=3)
    draw.ellipse([el[0]-6, el[1]-8, el[0]+7, el[1]+4], fill=C["skin_hi"]+(255,))
    # forearm: black glove, elbow -> wrist (stops short of fist, hand is effects)
    wrist = np.array(fi,float) + (np.array(el,float)-np.array(fi,float))*0.16
    mid2 = (np.array(el,float)+wrist)/2 + np.array([side_sign*5, 3])
    limb(draw, el, mid2, wrist, 23, 19, C["glove"], C["ink"],
         hi=C["glove_rim"], sh=C["glove_sh"], side=side_sign)
    # gold cuff at wrist (minimal) + pauldron cap over deltoid (connection)
    u = wrist - np.array(el,float); u = u/max(np.hypot(*u),1)
    perp = np.array([-u[1], u[0]]); cc = wrist - u*7
    draw.line([tuple(cc+perp*13), tuple(cc-perp*13)], fill=C["gold"]+(255,), width=5)
    draw.line([tuple(cc+perp*13), tuple(cc-perp*13)], fill=C["gold_dk"]+(255,), width=2)

def draw_hand_fingers(draw, fist, blade_dir, side_sign):
    """Glove hand wrapping grip: palm heel behind grip + 4 finger capsules
    OVER the grip axis + thumb. Returns finger mask stats via pixel count."""
    F = np.array(fist,float); U = np.array(blade_dir,float); U /= np.hypot(*U)
    V = np.array([-U[1], U[0]])
    # palm heel (behind/below fingers, toward wrist)
    heel = F - U*17
    draw.ellipse([heel[0]-17, heel[1]-16, heel[0]+17, heel[1]+16],
                 fill=C["glove"]+(255,), outline=C["ink"]+(255,), width=3)
    # four fingers: capsules across grip, spaced along axis, fingertips taper
    for i, t in enumerate([-13, -4.5, 4, 12.5]):
        c = F + U*t
        ln = 17 - abs(i-1.5)*1.6          # middle fingers longer
        a_pt = c - V*ln*0.72; b_pt = c + V*ln   # fingertip side longer (wrap)
        draw.line([tuple(a_pt), tuple(b_pt)], fill=C["ink"]+(255,), width=11)
        draw.line([tuple(a_pt), tuple(b_pt)], fill=C["glove"]+(255,), width=8)
        draw.line([tuple(a_pt+V*2), tuple(b_pt-V*3)], fill=C["glove_sh"]+(255,), width=3)
        tip = b_pt
        draw.ellipse([tip[0]-4.5, tip[1]-4.5, tip[0]+4.5, tip[1]+4.5],
                     fill=C["glove"]+(255,), outline=C["ink"]+(255,), width=2)
        kn = c + V*3
        draw.ellipse([kn[0]-3, kn[1]-3, kn[0]+3, kn[1]+3], fill=C["glove_rim"]+(255,))
    # thumb: diagonal capsule on opposite side, over grip near guard
    t0 = F - U*15 - V*13; t1 = F + U*7 - V*9
    draw.line([tuple(t0), tuple(t1)], fill=C["ink"]+(255,), width=12)
    draw.line([tuple(t0), tuple(t1)], fill=C["glove"]+(255,), width=9)
    draw.line([tuple(t0), tuple(t1)], fill=C["glove_sh"]+(255,), width=3)
    draw.ellipse([t1[0]-5, t1[1]-5, t1[0]+5, t1[1]+5], fill=C["glove"]+(255,),
                 outline=C["ink"]+(255,), width=2)

def draw_dagger(draw, fist, direction):
    U = np.array(direction,float); U /= np.hypot(*U); V = np.array([-U[1], U[0]])
    F = np.array(fist,float); guard = F + U*21; tip = guard + U*BLADE_LEN
    P = lambda v: tuple(v)
    # grip (visible between fingers / below pinky) + pommel
    draw.line([P(F-U*34), P(guard)], fill=C["ink"]+(255,), width=15)
    draw.line([P(F-U*34), P(guard)], fill=C["dress_sh"]+(255,), width=11)
    for t in (-27, -19):  # wrap rings below fingers
        c = F + U*t; draw.line([P(c+V*7), P(c-V*7)], fill=C["glove_rim"]+(255,), width=3)
    pom = F - U*34
    draw.polygon([P(pom+U*6), P(pom+V*6.5), P(pom-U*7), P(pom-V*6.5)],
                 fill=C["blade"]+(255,), outline=C["ink"]+(255,))
    c = F - U*31; draw.line([P(c+V*8), P(c-V*8)], fill=C["gold"]+(255,), width=4)
    # faceted crystal blade, A-palette whites
    ts = [0,.22,.45,.68,.86,1.0]; hw = [18,16,13,9.5,5.5,0]
    left  = [guard+U*(BLADE_LEN*t)+V*(h-(3 if i in (2,4) else 0)) for i,(t,h) in enumerate(zip(ts,hw))]
    right = [guard+U*(BLADE_LEN*t)-V*(h-(3 if i in (1,3) else 0)) for i,(t,h) in enumerate(zip(ts,hw))]
    ridge = [guard+U*(BLADE_LEN*t)+V*1.5 for t in ts]
    draw.polygon([P(p) for p in left+right[::-1]], fill=C["blade_sh"]+(255,))
    draw.polygon([P(p) for p in left+ridge[::-1]], fill=C["blade"]+(255,))
    draw.polygon([P(p) for p in ridge+right[::-1]], fill=C["blade_dk"]+(255,))
    draw.polygon([P(guard+U*BLADE_LEN*.66+V*7.5), P(tip), P(guard+U*BLADE_LEN*.66-V*7.5),
                  P(guard+U*BLADE_LEN*.8)], fill=C["blade_hi"]+(255,))
    draw.line([P(p) for p in left], fill=C["ink"]+(255,), width=3)
    draw.line([P(p) for p in right], fill=C["ink"]+(255,), width=3)
    draw.line([P(p) for p in ridge], fill=C["blade_hi"]+(255,), width=3)
    pts = [guard+U*BLADE_LEN*t+V*o for t,o in [(.08,4),(.3,-3),(.52,3),(.74,-2),(.92,1)]]
    draw.line([P(p) for p in pts], fill=C["blade_dk"]+(255,), width=7)
    draw.line([P(p) for p in pts], fill=C["blade_hi"]+(255,), width=4)
    for t,s in [(.3,1),(.52,-1),(.74,1)]:
        cc = guard+U*BLADE_LEN*t
        draw.line([P(cc), P(cc+U*15+V*9*s)], fill=C["blade_hi"]+(255,), width=3)
    draw.polygon([P(guard+V*23-U*3), P(guard-V*23-U*3), P(guard-V*19+U*5),
                  P(guard+V*19+U*5)], fill=C["gold"]+(255,), outline=C["gold_dk"]+(255,))
    return tip

def draw_slash_arc(draw, fist, blade_dir, sweep_deg, facing=(0,1)):
    """Swoosh wedge attached along the blade, bowing to the trail side
    (up/back), tapering at guard and tip. Always intersects the blade."""
    F = np.array(fist,float); U = np.array(blade_dir,float); U /= np.hypot(*U)
    trail = np.array([0,-1.0])*0.75 - np.array(facing,float)*0.65
    off = trail - U*(trail@U)
    if np.hypot(*off) < 0.2: off = np.array([-U[1],U[0]])
    off = off/np.hypot(*off)
    width = 23 if sweep_deg > 60 else 13
    edge, outer = [], []
    for i in range(21):
        t = i/20
        p = F + U*(14 + t*(BLADE_LEN+16)) + off*16
        edge.append(tuple(p))
        outer.append(tuple(p + off*width*(math.sin(math.pi*min(1,t*1.08))**0.8)))
    draw.polygon(edge + outer[::-1], fill=C["arc_sh"]+(255,))
    edge2, outer2 = [], []
    for i in range(21):
        t = i/20
        p = F + U*(20 + t*(BLADE_LEN+8)) + off*16
        edge2.append(tuple(p))
        outer2.append(tuple(p + off*width*0.55*(math.sin(math.pi*min(1,t*1.08))**0.8)))
    draw.polygon(edge2 + outer2[::-1], fill=C["arc_sh"]+(255,))
    for k in (0.75, 1.0):  # thin speed lines inside wedge
        pts = [tuple(F + U*(30+t*BLADE_LEN) + off*width*k*(math.sin(math.pi*min(1,t*1.08))**0.8))
               for t in np.linspace(0,1,12)]
        draw.line(pts, fill=C["arc"]+(255,), width=3)

# ---------------- poses in character space ----------------
def project(d, a, b, up, centre=(256,342)):
    F = np.array(FACING[d], float); R = np.array([F[1], -F[0]])
    return np.array(centre,float) + R*a + F*(b*0.55) + np.array([0,-up])

def project_dir(d, a, b, up):
    F = np.array(FACING[d], float); R = np.array([F[1], -F[0]])
    v = R*(a*(1-0.6*abs(F[0]))) + F*(b*0.8) + np.array([0,-up])
    return v/np.hypot(*v)

def poses(d, f):
    """per side (shoulder, elbow, fist, blade_dir, arc_sweep) pre-warp."""
    out = []
    striker = 1 if f == 2 else 0
    for i in range(2):
        s = -1 if i == 0 else 1
        sh = np.array(ANCH[d][i][0], float)
        if f == 0:    fi = project(d, s*86, 46, 24); bd = project_dir(d, s*0.55, 0.18, -0.85); bend, arc = 30, 0
        elif f == 1:  fi = project(d, s*92, -30, 82); bd = project_dir(d, s*0.42, -0.55, 0.82); bend, arc = 38, 0
        elif f in (2,3):
            if i == striker:
                fi = project(d, s*26, 84, 54); bd = project_dir(d, -s*0.95, 0.92, -0.16); bend, arc = 10, 78
            else:
                fi = project(d, s*66, -66, -18); bd = project_dir(d, s*0.72, -0.78, -0.28); bend, arc = 46, 0
        elif f == 4:
            fi = project(d, s*70, 46, 56)
            _tgt = project(d, -s*42, 64, 162)   # tip target opposite-up: blades cross above chest
            bd = (_tgt-fi)/np.hypot(*(_tgt-fi)); bend, arc = 24, 0
            if d in ("e","w"):
                _mx = 1 if d=="e" else -1
                _C = np.array([256+_mx*36,262.])          # crossing point, above chest
                fi = np.array([256+_mx*56,332.]) if i == NEAR[d] else np.array([256-_mx*4,232.])
                bd = (_C-fi)/np.hypot(*(_C-fi))
        else:         fi = project(d, s*74, 10, -4); bd = project_dir(d, s*0.5, 0.12, -0.9); bend, arc = 28, 0
        # keep blade+pommel in canvas by pulling fist in
        for _ in range(3):
            tip = fi + bd*(21+BLADE_LEN); pom = fi - bd*47
            for pt in (tip, pom):
                if pt[0] > 486: fi = fi - np.array([pt[0]-486,0])
                if pt[0] < 26:  fi = fi + np.array([26-pt[0],0])
                if pt[1] < 30:  fi = fi + np.array([0,30-pt[1]])
                if pt[1] > 748: fi = fi - np.array([0,pt[1]-748])
        Fv = np.array(FACING[d],float); Rv = np.array([Fv[1],-Fv[0]])
        el = (sh+fi)/2 + Rv*(s*bend*0.65) - Fv*(bend*0.55) + np.array([0, 26 if f != 1 else 42])
        if d in FRONT|BACK and abs(fi[0]-256) > 66:  # elbows clear of torso when fist out
            el[0] = 256 + np.sign(el[0]-256 if el[0] != 256 else s)*max(abs(el[0]-256), 72)
        el = np.clip(el, [36,120], [476,545]); fi = np.clip(fi, [52,86], [460,560])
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
            draw_arm(dr, shw, elw, fiw, s)
            _blank = Image.new("RGBA",(512,768),(0,0,0,0))
            draw_arm(ImageDraw.Draw(_blank), shw, elw, fiw, s)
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
            draw_hand_fingers(edr, fiw, bd, s)
        effects = snap(np.array(eim))
        body, scarf, halo, core = snap(body), snap(scarf), snap(halo), snap(core)
        # clean layers: purple only in scarf
        for lay in (body, core, halo, weapon, effects):
            pm = purple_mask(lay)
            if pm.any(): lay[pm,:3] = C["dress"]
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
        if min(finger_px) < 500: fail(f"{base} finger coverage {finger_px}")
        if max(arm_gap) > 3: fail(f"{base} arm not connected gap {arm_gap} overlap {arm_touch}")
        if detached > 0: fail(f"{base} detached weapon {detached}")
        if arc_mask.any() and arc_touch > 0: fail(f"{base} arc detached {arc_touch}")
        if f == 4 and (cross_pt is None or cross_pt[1] > 345):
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

def recolour_face(a, idx):
    """Map skin/hair/iris onto A-sprite ramps; eyes only in eye boxes,
    skin only in face ellipse, hair to white/grey ramp. Keep expression."""
    out = a.copy(); op = a[...,3] > 0
    rgb = a[...,:3].astype(int); r,g,b = rgb[...,0],rgb[...,1],rgb[...,2]
    lum = rgb.mean(2); yy, xx = np.mgrid[0:720,0:512]
    eye_box = (yy>372)&(yy<492)&(((xx>104)&(xx<236))|((xx>276)&(xx<408)))
    red = op & eye_box & (r>108) & (g<88) & (b<112) & (r>g+62) & (lum>58)
    out[red & (lum>92),:3] = C["eye"]; out[red & (lum<=92),:3] = C["eye_dk"]
    eye_pur = op & eye_box & (((b>r+8) & (lum<150)) |
              ((r>65) & (g<75) & (r>g+35) & (lum<78)))  # iris dark/purple -> eye ramp
    out[eye_pur,:3] = C["eye_dk"]
    face = ((xx-256)/118)**2 + ((yy-452)/152)**2 < 1
    skin = op & face & (r>150) & (g>95) & (b<222) & (r>b+22) & ~red
    for m, col in [(skin&(lum>228), C["skin_hi"]), (skin&(lum>198)&(lum<=228), C["skin"]),
                   (skin&(lum>165)&(lum<=198), C["skin"]),
                   (skin&(lum<=165), C["skin_sh"])]:
        out[m,:3] = col
    hair = op & ~face & (yy<620) & (lum>38) & ~red
    for m, col in [(hair&(lum>232),(254,253,251)), (hair&(lum>205)&(lum<=232),(249,242,239)),
                   (hair&(lum>172)&(lum<=205),(234,227,225)),
                   (hair&(lum>138)&(lum<=172),(199,192,199)),
                   (hair&(lum>108)&(lum<=138),(171,168,180)),
                   (hair&(lum<=108),(149,138,140))]:
        out[m,:3] = col
    return out

portrait_imgs = {}
for idx,(num,name,stage) in enumerate(EXPR):
    stem = f"elyra_expr{num}_{name}"
    base = load(os.path.join(B21,"portraits","base",f"{stem}_base_512x720.png"))
    # remove old halo/disc baked into base: everything above hairline + dark centre disc
    base[:98] = 0
    yy, xx = np.mgrid[0:720,0:512]
    disc = (((xx-256)/168)**2 + ((yy-88)/62)**2 < 1) & (base[...,:3].astype(int).mean(2) < 78)
    base[disc & (yy < 185)] = 0
    base[(yy<162) & (base[...,:3].astype(int).mean(2) < 150)] = 0  # old halo crumbs
    base = recolour_face(base, idx)
    # shoulders + dress + A scarf wrap/tail (sprite design, not flat cape)
    hair_side = np.zeros(base.shape[:2], bool)
    light = (base[...,:3].astype(int).min(2) > 145) & (base[...,3] > 0)
    hair_side[490:,:118] = light[490:,:118]; hair_side[490:,394:] = light[490:,394:]
    hair_px = base.copy()
    base[592:] = 0  # old flat bust/scarf remnants; redrawn below (hair restored after)
    im = Image.fromarray(base); dr = ImageDraw.Draw(im)
    dr.polygon([(18,720),(494,720),(458,636),(372,602),(140,602),(54,636)], fill=C["dress_sh"]+(255,))
    dr.polygon([(54,636),(140,602),(372,602),(458,636),(494,720),(430,720),(400,652),(112,652),(82,720),(18,720)],
               fill=C["dress"]+(255,))
    dr.line([(140,602),(256,648),(372,602)], fill=C["gold_dk"]+(255,), width=4)  # minimal gold trim
    # neck skin V above scarf
    dr.polygon([(234,552),(278,552),(272,610),(240,610)], fill=C["skin"]+(255,))
    pass  # jaw shadow removed (read as chin disc)
    # scarf cowl: two diagonal wraps crossing, knot at screen-left, long tail right
    dr.polygon([(92,600),(196,576),(330,594),(428,584),(452,640),(360,668),(180,664),(72,646)],
               fill=C["scarf_sh"]+(255,), outline=C["scarf_dk"]+(255,))
    dr.polygon([(92,600),(256,638),(428,584),(452,640),(360,668),(180,664),(72,646)],
               fill=C["scarf"]+(255,))
    dr.polygon([(120,596),(256,628),(400,590),(420,614),(256,656),(104,624)], fill=C["scarf_hi"]+(255,))
    for x0 in range(120, 400, 68):  # soft fold shading, not stripes
        dr.line([(x0,598),(x0+26,650)], fill=C["scarf_sh"]+(255,), width=5)
        dr.line([(x0+16,596),(x0+38,644)], fill=C["scarf_hi"]+(255,), width=2)
    dr.line([(92,600),(256,638),(428,584)], fill=C["scarf_dk"]+(255,), width=4)
    # knot + tail (sprite tail over shoulder)
    dr.ellipse([150,616,196,658], fill=C["scarf_sh"]+(255,), outline=C["scarf_dk"]+(255,), width=3)
    dr.ellipse([162,626,186,648], fill=C["scarf"]+(255,))
    dr.polygon([(170,648),(232,644),(264,720),(188,720),(178,680)], fill=C["scarf"]+(255,),
               outline=C["scarf_dk"]+(255,))
    dr.line([(198,656),(214,716)], fill=C["scarf_sh"]+(255,), width=7)
    dr.line([(220,652),(238,714)], fill=C["scarf_hi"]+(255,), width=4)
    base = np.array(im)
    base[hair_side] = hair_px[hair_side]          # hair strands over shoulders
    # no gold choker, purple only in scarf zone
    gm = gold_mask(base); gm[:560] = False; gm[606:] = False; gm[:,:196] = False; gm[:,316:] = False
    if gm.any(): base[gm,:3] = C["skin"]
    pm = purple_mask(base); pm[568:] = False
    if pm.any(): base[pm,:3] = (119,107,116)
    base = snap(base)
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
    interior = (((xx-256)/150)**2 + ((yy-88)/48)**2 < 1) & (yy < 102)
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
         "off_palette_px":int(sum(int(c) for u,c in zip(*[x.tolist() for x in np.unique(
             (comp[op][:,0].astype(np.int32)<<16)|(comp[op][:,1].astype(np.int32)<<8)|comp[op][:,2],
             return_counts=True)]) if u not in set(((PAL[:,0]<<16)|(PAL[:,1]<<8)|PAL[:,2]).tolist()))),
         "recon_exact_master":bool(np.array_equal(
             np.where((halo[...,3]>0)[...,None], halo, base), comp)),
         "recon_exact_runtime":bool(np.array_equal(
             np.where((halo_c[...,3]>0)[...,None], halo_c, base_c), comp_c))}
    checks["portraits"][stem] = c
    if c["purple_above_scarf_px"] or c["choker_gold_px"] or c["off_palette_px"]: fail(stem)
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
      "ELYRA ATTACK cycle22-b CANDIDATE 8-dir slash — twist/lunge, fingers over grip. Look NOT RUN",
      os.path.join(ROOT,"preview_attack_8dir_dark.png"))
sheet([(atk(d,4),f"attack {d} f4 cross-high") for d in DIRS],8,196,360,
      "ELYRA ATTACK cycle22-b cross-high 8-dir — crossing above chest, no crotch X",
      os.path.join(ROOT,"preview_attack_cross_8dir_dark.png"))
sheet([(atk(d,f),f"{d} f{f}") for d in ("s","e","n") for f in range(6)],6,196,360,
      "ELYRA ATTACK cycle22-b sequence s/e/n f0 ready f1 windup f2 slashR f3 slashL f4 cross-high f5 recover",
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
sheet(items,3,420,620,"GRIP ZOOM cycle22-b — 4 fingers + thumb OVER grip, arm rooted at pauldron",
      os.path.join(ROOT,"preview_grip_zoom_dark.png"))
items = []
for d in ("s","n"):
    for k in ("body","core","scarf","halo","weapon","effects"):
        items.append((load(os.path.join(ROOT,"attack",d,"layers",
            f"elyra_attack_{d}_f2_{k}_512x768.png")), f"{d} f2 {k}"))
sheet(items,6,196,360,"LAYERS cycle22-b clean 6: body/core/scarf/halo/weapon/effects(arc+fingers)",
      os.path.join(ROOT,"preview_layers_dark.png"))
sheet([(portrait_imgs[n],f"{n} {name} {stage}") for n,name,stage in EXPR],4,392,620,
      "ELYRA PORTRAITS cycle22-b — A-sprite design sheet: halo golds, muted scarf wrap+tail, skin/eye ramps. Look NOT RUN",
      os.path.join(ROOT,"preview_portraits_dark.png"))
# design sheet: sprite A idle + attack + portrait + swatches
sprite_a = load(os.path.join(A21,"idle","s","elyra_idle_s_f0_512x768.png"))
sheet([(sprite_a,"cycle21-a sprite idle s (canonical)"),(atk("s",2),"cycle22-b attack s f2"),
       (atk("s",4),"cycle22-b attack s f4 cross"),(portrait_imgs["01"],"portrait 01 H0"),
       (portrait_imgs["08"],"portrait 08 H4")],5,300,520,
      "DESIGN SHEET cycle22-b = cycle21-a: halo #ffcc28/#f6ab1b scarf #5e3b7b skin #fde2ca eye #cd1e2c",
      os.path.join(ROOT,"preview_design_sheet_dark.png"))
old_atk = load(os.path.join(B21,"attack","s","elyra_attack_s_f4_512x768.png"))
old_grip = load(os.path.join(B21,"attack","s","elyra_attack_s_f2_512x768.png"))
old_por = load(os.path.join(B21,"portraits","composite","elyra_expr01_cold-android_512x720.png"))
sheet([(old_grip,"cycle21-b attack s f2"),(atk("s",2),"cycle22-b attack s f2"),
       (old_atk,"cycle21-b cross (crotch X)"),(atk("s",4),"cycle22-b cross-high"),
       (old_por,"cycle21-b portrait 01"),(portrait_imgs["01"],"cycle22-b portrait 01")],
      6,260,500,"BEFORE / AFTER cycle21-b -> cycle22-b",
      os.path.join(ROOT,"preview_before_after_dark.png"))

atk_c = list(checks["attack"].values())
por = [v for k,v in checks["portraits"].items() if k.startswith("elyra")]
checks["summary"] = {
 "attack_frames":len(atk_c), "portraits":len(por),
 "palette":"elyra-cycle21-a canonical (exact copy, re-snapped)",
 "min_finger_over_grip_px":min(min(c["finger_over_grip_px"]) for c in atk_c),
 "max_arm_torso_gap_px":max(max(c["arm_torso_gap_px"]) for c in atk_c),
 "detached_weapon_px_total":sum(c["detached_weapon_px"] for c in atk_c),
 "arc_frames":sum(1 for c in atk_c if c["arc_px"]>0),
 "arc_to_blade_dist_max_px":max(c["arc_to_blade_dist_px"] for c in atk_c if c["arc_px"]>0),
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
