#!/usr/bin/env python3
"""Elyra cycle26 lane B CANDIDATE: attack 8-dir + portraits, fixed vs cycle26-b.

Base = cycle22-A sprite layers (idle/walk) so halo/scarf/face/eye are the
SAME design as lane A by construction; shared palette = cycle21-A palette
canonical, everything re-snapped to it (palette_cycle26.json = exact copy of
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
A21 = os.path.join(EV, "elyra-cycle25-a")  # cycle25-A idle identity
B24 = os.path.join(EV, "elyra-cycle25-b")  # before/after only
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
BLADE_LEN = 76  # SHORT jagged crystal dagger  # larger crystal dagger (cycle26-b: 80 short; cycle22-b: 132 broad cleaver)

# ---- canonical palette = cycle21-A, exact copy, re-snap everything ----
_pal_src = json.load(open(os.path.join(A21, "palette_cycle21.json")))
PAL = np.array(_pal_src["colours_rgb"], dtype=np.int32)
assert len(PAL) == 128 and len(set(map(tuple, PAL.tolist()))) == 128
json.dump({"count": 128, "colours": _pal_src["colours"],
           "colours_rgb": _pal_src["colours_rgb"],
           "note": "cycle26-b shared palette = elyra-cycle25-a palette_cycle21 canonical "
                   "(exact copy of colours); attack+portraits re-snapped to it; "
                   "Pixel Snapper not used"},
          open(os.path.join(ROOT, "palette_cycle26.json"), "w"), indent=1)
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
FRAME_POSE = [(6,0.08,4,4), (-22,-0.38,16,-14), (54,0.34,20,22),
              (54,-0.34,20,22), (22,0.0,0,8), (4,-0.14,6,2)]  # visible lunge lean  # rigid lean, tiny twist
BASE_FRAME = [("idle",0)]*6  # walk base skirt-blobbed under lunge warp; legs posed by warp

def disp(x, y, d, f, layer="body"):
    """Rigid upper-body lean only: whole torso/head translate together
    (plateau weight above hips), NO bell shear, NO shoulder-drop shear,
    NO hip counter-rotation -> no hunchback/banding. Lunge weight comes
    from authored legs + whole-body shift over the front foot."""
    F = np.array(FACING[d], float)
    lunge, twist, crouch, lag = FRAME_POSE[f]
    x = np.asarray(x, float); y = np.asarray(y, float)
    w = np.clip((500-y)/240, 0, 1); w = w*w*(3-2*w)      # 1 above y260, 0 at hips
    trans = {0:0,1:-12,2:28,3:28,4:10,5:0}[f]            # weight over front foot
    foot_taper = np.clip((736-y)/180, 0, 1)              # feet stay planted
    dx = F[0]*(trans*foot_taper + lunge*w)
    dx = dx + twist*7*((x-256)/120)*w                    # whisper of twist only
    dy = F[1]*lunge*0.18*w
    dy = dy + twist*6*((x-256)/120)*w                    # shoulder dy <= ~7px
    knots_y = [0,260,470,620,736]; knots_v = [1.0,1.0,0.85,0.25,0.0]
    dy = dy + crouch*np.interp(y, knots_y, knots_v)      # crouch, feet planted
    if layer == "scarf":
        lagw = np.clip((y-280)/380,0,1)
        dx = dx - F[0]*lag*lagw - lag*0.25*lagw*twist
        dy = dy + abs(lag)*0.18*lagw
    # core: identical displacement to body (3-seg spine core stays seated)
    if layer == "halo":
        dx = F[0]*(trans*0.6 + lunge*0.92) + twist*3*((x-256)/120)
        dy = crouch*0.9 + F[1]*lunge*0.12 + twist*3*((x-256)/120)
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
        for p0, p1, rad in [(sh,el,38 if d in ('se','sw','ne','nw') else 30), (el,fi,34 if d in ('se','sw','ne','nw') else 28)]:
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
    tapered(draw, pts, [40,37,29,22,17], skin, C["skin_out"],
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
    tapered(draw, pts2, [25,31,27,21,17], glove, C["ink"],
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
    """Glove hand over grip: palm heel, 4 separated curled fingers
    (tapered, rounded tips, knuckle highlight, creases, grip showing in
    the gaps), thumb curled diagonally across the front toward guard."""
    glove = (33,30,38) if far else C["glove"]
    glove_sh = C["glove"] if far else C["glove_sh"]
    F = np.array(fist,float); U = np.array(blade_dir,float); U /= np.hypot(*U)
    V = np.array([-U[1], U[0]])
    if V[0]*side_sign < 0: V = -V
    heel = F - U*17
    palm = [heel-U*8-V*12, heel+U*10-V*13, F+U*13-V*10, F+U*12+V*7,
            heel+U*3+V*12, heel-U*10+V*9]
    draw.polygon([tuple(q) for q in palm], fill=glove+(255,), outline=C["ink"]+(255,))
    draw.line([tuple(heel-U*7-V*10), tuple(F+U*10-V*9)], fill=glove_sh+(255,), width=4)
    for i,(t,ln) in enumerate([(14,32),(5,36),(-4,33),(-13,26)]):
        c = F + U*t
        path = [c-V*ln*0.55-U*3, c-V*ln*0.22-U*1, c+V*ln*0.14+U*2, c+V*ln*0.42+U*5, c+V*ln*0.52+U*9]
        sm = []
        for a,b in zip(path[:-1],path[1:]):
            sm += [a+(b-a)*k/6 for k in range(6)]
        sm.append(path[-1])
        tapered(draw, sm, [11,11.5,10,7.5,4.5], glove, C["ink"],
                hi=C["glove_rim"], sh=glove_sh, side=1)
        for tt in (0.34, 0.62):
            q = c + V*(ln*(tt-0.55)) + U*(tt*7)
            draw.line([tuple(q-U*4.5), tuple(q+U*4.5)], fill=C["ink"]+(255,), width=2)
        kn = c + V*1
        draw.line([tuple(kn-U*3.5), tuple(kn+U*3.5)], fill=C["glove_rim"]+(255,), width=3)
    # thumb: rooted at palm heel, curls across front, tip near guard
    tpath = [F-U*19-V*13, F-U*10-V*15, F-U*1-V*13, F+U*8-V*9, F+U*14-V*4]
    sm = []
    for a,b in zip(tpath[:-1],tpath[1:]):
        sm += [a+(b-a)*k/6 for k in range(6)]
    sm.append(tpath[-1])
    tapered(draw, sm, [11,11,9.5,7.5,4.5], glove, C["ink"],
            hi=C["glove_rim"], sh=glove_sh, side=-1)
    for q in (F-U*6-V*14, F+U*4-V*11):
        draw.line([tuple(q-V*4.5), tuple(q+V*4.5)], fill=C["ink"]+(255,), width=2)

def draw_dagger(draw, fist, direction):
    """Pure-crystal shard dagger: asymmetric jagged crystal (straight
    notched spine edge, 3-tooth cutting edge, internal fracture planes,
    crystal-cluster guard, dark wrapped grip, shard pommel). No smooth
    symmetric leaf blade, no flat gold guard bar."""
    U = np.array(direction,float); U /= np.hypot(*U); V = np.array([-U[1], U[0]])
    F = np.array(fist,float); guard = F + U*20; tip = guard + U*BLADE_LEN
    P = lambda v: tuple(v)
    # grip + pommel shard
    draw.line([P(F-U*30), P(guard)], fill=C["ink"]+(255,), width=13)
    draw.line([P(F-U*30), P(guard)], fill=(33,30,38,255), width=9)
    for t in (-25,-18,-11):
        c = F + U*t
        draw.line([P(c+V*6-U*3), P(c-V*6+U*3)], fill=C["glove_rim"]+(255,), width=2)
    pom = F - U*34
    draw.polygon([P(F-U*27+V*6),P(pom+V*3),P(F-U*46),P(pom-V*4),P(F-U*27-V*6)],
                 fill=C["blade_sh"]+(255,), outline=C["ink"]+(255,))
    draw.line([P(F-U*30+V*2),P(F-U*44)], fill=C["blade_hi"]+(255,), width=2)
    # crystal body: spine edge (+V, stepped notches) vs toothed edge (-V)
    spine = [(0,8),(0.16,11),(0.20,6),(0.38,9),(0.43,5),(0.62,7),(0.67,3),(0.84,4),(1.0,0)]
    teeth = [(0,-8),(0.14,-13),(0.26,-6),(0.42,-12),(0.55,-5),(0.70,-9),(0.82,-3),(0.92,-5),(1.0,0)]
    sp = [guard+U*(BLADE_LEN*t)+V*h for t,h in spine]
    te = [guard+U*(BLADE_LEN*t)+V*h for t,h in teeth]
    draw.polygon([P(p) for p in sp+te[::-1]], fill=C["blade"]+(255,))
    # facet planes: spine facet pale, tooth facet blue-grey, centre ridge
    ridge = [guard+U*(BLADE_LEN*t)+V*(2-3*t) for t in (0,.25,.5,.75,1.0)]
    draw.polygon([P(p) for p in sp+ridge[::-1]], fill=C["blade_hi"]+(255,))
    draw.polygon([P(p) for p in ridge+te[::-1]], fill=C["blade_sh"]+(255,))
    draw.polygon([P(guard+U*6-V*3),P(guard+U*BLADE_LEN*0.55-V*7),P(guard+U*BLADE_LEN*0.82-V*2),P(guard+U*BLADE_LEN*0.32+V*1)],
                 fill=C["blade_dk"]+(255,))   # deep crystal plane
    draw.polygon([P(guard+U*3+V*7),P(guard+U*BLADE_LEN*0.45+V*7),P(guard+U*BLADE_LEN*0.72+V*2),P(guard+U*BLADE_LEN*0.25+V*1)],
                 fill=(254,253,251,255))       # bright facet
    # internal fracture cracks (white, branching)
    for t0,t1,off in [(0.08,0.45,4),(0.3,0.68,-3),(0.55,0.88,2)]:
        a=guard+U*(BLADE_LEN*t0)+V*off; b=guard+U*(BLADE_LEN*t1)+V*(off-4)
        mid=(a+b)/2+V*3
        draw.line([P(a),P(mid),P(b)], fill=(254,253,251,255), width=2, joint="curve")
        draw.line([P(mid),P(mid+U*12+V*6)], fill=(254,253,251,255), width=2)
    draw.line([P(p) for p in sp], fill=C["ink"]+(255,), width=2, joint="curve")
    draw.line([P(p) for p in te], fill=C["ink"]+(255,), width=2, joint="curve")
    draw.line([P(p) for p in ridge[:-1]], fill=(254,253,251,255), width=3, joint="curve")
    # crystal-cluster guard: 3 small shards fanning at blade base + gold collar
    for ang,ln,wd in [(-0.9,19,6),(-0.45,15,5),(0.55,16,5),(0.95,20,6)]:
        dirv = U*math.cos(ang)+V*math.sin(ang); pv=np.array([-dirv[1],dirv[0]])
        base = guard-U*2
        draw.polygon([P(base+pv*wd),P(base+dirv*ln),P(base-pv*wd)],
                     fill=C["blade_sh"]+(255,), outline=C["ink"]+(255,))
        draw.line([P(base),P(base+dirv*(ln-4))], fill=C["blade_hi"]+(255,), width=2)
    draw.line([P(guard-U*4+V*11),P(guard-U*4-V*11)], fill=C["gold"]+(255,), width=4)
    return tip

def draw_slash_arc(draw, fist, blade_dir, sweep_deg, facing=(0,1)):
    """Visible crescent: tapered band sweeping ~95deg around the fist at
    blade radius, starting beyond the guard (separate from fingers),
    white core + pale trailing edge + 2 speed lines."""
    F = np.array(fist,float); U = np.array(blade_dir,float); U /= np.hypot(*U)
    # sweep direction: rotate U toward up/facing so crescent crosses chest
    base_ang = math.atan2(U[1], U[0])
    turn = -1.25 if U[0] >= 0 else 1.25
    if abs(U[0]) < 0.35: turn = -1.25*np.sign(U[0] if U[0]!=0 else 1)
    pts, widths = [], []
    for i in range(25):
        t = i/24
        ang = base_ang + turn*t
        r = 94 - 20*t
        pts.append(F + np.array([math.cos(ang), math.sin(ang)])*r)
        widths.append(15*math.sin(math.pi*min(1,0.12+t*0.95))**0.8)
    for scale,col in [(1.0,C["arc_sh"]),(0.55,C["arc"])]:
        edge,outer=[],[]
        for i,q in enumerate(pts):
            a=pts[max(i-1,0)]; b=pts[min(i+1,len(pts)-1)]; v=b-a
            v=v/max(np.hypot(*v),1e-6); nv=np.array([-v[1],v[0]])
            edge.append(tuple(q-nv*widths[i]*scale/2)); outer.append(tuple(q+nv*widths[i]*scale/2))
        draw.polygon(edge+outer[::-1], fill=col+(255,))
    for rr,wd in [(114,3),(80,2)]:
        line=[]
        for i in range(18):
            t=i/17; ang=base_ang+turn*(0.08+0.84*t)
            line.append(tuple(F+np.array([math.cos(ang),math.sin(ang)])*(rr-20*t)))
        draw.line(line, fill=C["arc"]+(255,), width=wd, joint="curve")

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
                fi = project(d, s*30, 104, 52); bd = project_dir(d, -s*1.0, 0.55, 0.42); bend, edown, arc = 30, 62, 84
            else:
                fi = project(d, s*86, -66, -18); bd = project_dir(d, s*0.72, -0.85, -0.15); bend, edown, arc = 42, 34, 0
        elif f == 4:
            fi = project(d, s*44, 62, 54)                    # fist at chest height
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
        _fy = {0:352,1:232,2:274,3:274,4:298,5:356}[f]  # striker fist AT sternum
        if f in (2,3) and i != striker: _fy = 342
        if f == 4: _fy = 264 if i == 0 else 280  # fists AT sternum  # offset fists: X not scissor pivot
        if not (f == 4 and d in ("e","w")):
            fi[1] = _fy + FACING[d][1]*8
        if f == 4 and d not in ("e","w"):
            _tgt = np.array([256-np.sign(fi[0]-256 if fi[0]!=256 else s)*20, 238+FACING[d][1]*6.])
            bd = (_tgt-fi)/np.hypot(*(_tgt-fi))
        for _ in range(3):  # keep short blade+pommel in canvas
            tip = fi + bd*(19+BLADE_LEN); pom = fi - bd*40
            for pt in (tip, pom):
                _lim = 466-abs(FACING[d][0])*58
                if pt[0] > _lim: fi = fi - np.array([pt[0]-_lim,0])
                if pt[0] < 512-_lim:  fi = fi + np.array([512-_lim-pt[0],0])
                if pt[1] < 34:  fi = fi + np.array([0,34-pt[1]])
                if pt[1] > 746: fi = fi - np.array([0,pt[1]-746])
        if d in ("e","w"):
            _mx = 1 if d=="e" else -1
            if i == NEAR[d]: fi = fi + np.array([_mx*16, -6.])
            else: fi = fi + np.array([-_mx*30, 16.])
            if f in (0,5):  # far blade angled back, near blade down-forward
                bd = project_dir(d, s*0.5, 0.22 if i==NEAR[d] else -0.55, -0.9)
        if f == 4 and d in ("e","w"):
            _mx = 1 if d=="e" else -1
            if i == NEAR[d]:
                fi = np.array([256+_mx*26,322.]); _t = np.array([256+_mx*108,248.])
            else:
                fi = np.array([256+_mx*92,310.]); _t = np.array([256-_mx*2,242.])
            bd = (_t-fi)/np.hypot(*(_t-fi))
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


# ---------------- cycle25: authored step-through legs + chest line ----------------
def authored_legs_chest(body, d, f):
    """Lunge legs with ARMOURED THIGH BOOTS kept: boot top high on thigh
    (small skin gap under skirt), segmented armour plates, knee cop,
    gold trim/diamond, sole anchored exactly y=735 (planted foot).
    No centre skirt panel: side/back panels only. Chest line painted."""
    F = np.array(FACING[d], float)
    a = body.copy(); panel_src = body.copy()  # A skirt panels preserved/restored
    yy, xx = np.mgrid[0:768, 0:512]
    a[yy > 498] = 0  # transparent only; panels restored tapered below
    # NO black erasure rectangles anywhere (zero by construction)
    STEP = {0:(72,4,4), 1:(54,-22,-22), 2:(96,-92,132), 3:(96,132,-92),
            4:(152,30,-30), 5:(82,-12,20)}[f]  # visible lunge front+diag
    sep, steps = STEP[0], [STEP[1], STEP[2]]
    centre = warp_pt((256,472), d, f)
    if f in (2,3): centre = centre + np.array([F[0]*20 + (18 if f==2 else -18)*abs(F[1]), 6])  # hips over striker
    lat = max(abs(F[1]), 0.22)
    feet = []
    for i in range(2):
        sg = -1 if i == 0 else 1; st = steps[i]
        fx = 256 + sg*(sep/2)*lat + F[0]*st
        if abs(F[0]) < 0.3:
            fx += sg*(52 if st > 50 else (-16 if st < -30 else 0))
        # planted foot sole = 735 exactly; trailing heel raised (toe down)
        if f in (2,3) and st < -30: fy = 724
        else: fy = 736  # sole bottom exclusive = A pivot 736
        hip = centre + np.array([sg*33*lat + F[0]*sg*6, 0])
        feet.append((hip, np.array([fx,fy]), st))
    im = Image.fromarray(a); dr = ImageDraw.Draw(im)
    order = [1-NEAR[d], NEAR[d]]
    for i in order:
        sg = -1 if i == 0 else 1; hip, foot, st = feet[i]; far = (i != NEAR[d])
        skin = C["skin_sh"] if far else C["skin"]
        ankle = foot + np.array([0,-20])
        knee = (hip+ankle)/2 + np.array([F[0]*(34 if st>50 else 12) + sg*6, 6])
        boot_top = hip + (knee-hip)*0.03  # full thigh boot, tiny skin gap   # high thigh: only top third skin
        # skin thigh (short gap under skirt hem)
        tapered(dr, bez(hip, (hip+boot_top)/2+np.array([sg*4,0]), boot_top, 16),
                [34,33,32], skin, C["skin_out"], hi=C["skin_hi"], sh=C["skin_sh"], side=sg)
        # armoured thigh boot: wide thigh plate -> knee cop -> shin -> ankle
        boot = (33,30,38) if far else C["glove"]
        plate = (63,58,63) if far else (50,46,52)
        mid_shin = (knee+ankle)/2 + np.array([F[0]*5,0])
        pts = []
        for a0,b0 in [(boot_top,knee),(knee,mid_shin),(mid_shin,ankle)]:
            seg = bez(a0,(a0+b0)/2,b0,14); pts += list(seg[:-1])
        pts.append(ankle)
        tapered(dr, pts, [52,50,42,44,37,30,25], boot, C["ink"],
                hi=C["glove_rim"], sh=plate, side=sg)
        # armour segmentation: plate bands across thigh + shin, centre ridge
        u = ankle-boot_top; u = u/max(np.hypot(*u),1); pv = np.array([-u[1],u[0]])
        for t,wd,col in [(0.02,24,C["gold"]),(0.16,23,C["ink"]),(0.30,21,C["gold_dk"]),
                         (0.44,20,C["ink"]),(0.62,17,C["ink"]),(0.78,15,C["gold_dk"]),(0.92,13,C["ink"])]:
            cc = boot_top + (ankle-boot_top)*t
            dr.line([tuple(cc+pv*wd),tuple(cc-pv*wd)], fill=col+(255,), width=4 if col==C["gold"] else 3)
            dr.line([tuple(cc+pv*wd*0.55),tuple(cc-pv*wd*0.55)], fill=C["glove_rim"]+(255,), width=2)
        dr.line([tuple(boot_top+u*8),tuple(ankle-u*8)], fill=C["glove_rim"]+(255,), width=3)
        # knee cop + gold diamond on thigh plate
        dr.ellipse([knee[0]-17,knee[1]-14,knee[0]+17,knee[1]+15], fill=plate+(255,), outline=C["ink"]+(255,), width=2)
        dr.ellipse([knee[0]-5,knee[1]-5,knee[0]+5,knee[1]+5], fill=C["gold_dk"]+(255,))
        cc = boot_top + (knee-boot_top)*0.45
        dr.polygon([tuple(cc+u*16),tuple(cc+pv*10),tuple(cc-u*16),tuple(cc-pv*10)], fill=C["gold"]+(255,))
        # foot wedge + sole exactly at fy (735 planted)
        toe = foot + np.array([F[0]*46 + sg*14*abs(F[1]), -3])
        heel = foot + np.array([-F[0]*18 - sg*17*lat, -3])
        dr.polygon([tuple(ankle+pv*14), tuple(toe), tuple(heel), tuple(ankle-pv*14)],
                   fill=boot+(255,), outline=C["ink"]+(255,))
        dr.line([tuple(heel+np.array([0,1])), tuple(toe+np.array([0,1]))], fill=C["gold_dk"]+(255,), width=3)
        dr.line([(heel[0],foot[1]-1),(toe[0],foot[1]-1)], fill=C["ink"]+(255,), width=2)
    # Restore A skirt panels (long side panels, gold hems) over new legs,
    # with slight lag; centre stays open front, pointed panels at back.
    out = np.array(im)
    lag = int(-F[0]*(12 if f in (2,3) else 5))
    src = np.roll(panel_src, lag, axis=1)
    dark = (src[...,:3].astype(int).mean(2) < 95) | gold_mask(src)
    hem = 668 - np.maximum(0, np.abs(xx-256)-64)*1.15  # pointed panel hems
    pmask = dark & (src[...,3] > 0) & (yy >= 462) & (yy <= hem) & (np.abs(xx-256) > 58)
    if d in ("e","w"):
        hem = 672 - np.maximum(0, np.abs(xx-(256-F[0]*34))-26)*1.0
        pmask = dark & (src[...,3] > 0) & (yy >= 462) & (yy <= hem) & (np.abs(xx-(256-F[0]*34)) > 30)
    out[pmask] = src[pmask]
    im = Image.fromarray(out); dr = ImageDraw.Draw(im)
    for sg in (-1,1):  # painted cloth folds over restored panels
        for k in range(3):
            x0 = centre[0] + sg*(52+k*26)*max(lat,0.5)
            dr.line([(x0,486),(x0+sg*10,556),(x0+sg*2,624-k*18)],
                    fill=(63,58,63,255), width=5, joint="curve")
    if d in BACK:  # pointed layered back panels (never a black rectangle)
        cxp = centre[0]
        for sg,ln,wd in [(-1,132,44),(1,132,44),(0,152,48)]:
            x0 = cxp + sg*56
            dr.polygon([(x0-wd,486),(x0+wd,486),(x0+wd*0.55,486+ln*0.62),(x0,486+ln),(x0-wd*0.55,486+ln*0.62)],
                       fill=C["dress"]+(255,), outline=C["ink"]+(255,))
            dr.polygon([(x0,486),(x0+wd,486),(x0+wd*0.55,486+ln*0.62),(x0,486+ln)],
                       fill=C["dress_sh"]+(255,))
            dr.line([(x0-wd*0.55,486+ln*0.62),(x0,486+ln),(x0+wd*0.55,486+ln*0.62)],
                    fill=C["gold_dk"]+(255,), width=3, joint="curve")
            for fx in (-0.55,-0.25,0.05,0.35):  # cloth folds, no flat slab
                dr.line([(x0+fx*wd,492),(x0+fx*wd*0.7,486+ln*0.55),(x0+fx*wd*0.25,486+ln-14)],
                        fill=(63,58,63,255), width=5, joint="curve")
                dr.line([(x0+fx*wd+7,494),(x0+fx*wd*0.7+5,486+ln*0.5)],
                        fill=C["ink"]+(255,), width=3, joint="curve")
    if d not in BACK:  # gold sash line at skirt waist (A identity)
        cxp = centre[0]
        dr.line([(cxp-72,478),(cxp,494),(cxp+72,478)], fill=C["gold_dk"]+(255,), width=4, joint="curve")
    else:  # gold hem accents on restored side panels
        for sg in (-1,1):
            cx = centre[0] + sg*72*max(lat,0.45)
            dr.line([(cx-sg*20,470),(cx+sg*4,560),(cx-sg*6,640)], fill=C["gold_dk"]+(255,), width=3, joint="curve")
    info = [{"side":i,"foot":[round(float(feet[i][1][0]),1),round(float(feet[i][1][1]),1)],
             "step_px":steps[i]} for i in range(2)]
    return np.array(im), info

def draw_sternum_arc(draw, d, f, joints_w):
    """Slash crescent crossing the sternum: striker blade -> sternum ->
    opposite shoulder (front/back) or across chest profile (e/w)."""
    striker = 1 if f == 2 else 0; sg = 1 if striker else -1
    F = np.array(FACING[d], float)
    lean = warp_pt((256,300), d, f) - np.array([256,300.])
    fi = joints_w[striker][2]; bd = joints_w[striker][3]
    p0 = fi + bd*54
    if d in ("e","w"):
        p1 = np.array([256+F[0]*50+lean[0], 304+lean[1]])
        p2 = np.array([256-F[0]*62+lean[0], 270+lean[1]])
    else:
        p1 = np.array([256+lean[0]*0.45, 300+lean[1]])          # sternum
        p2 = np.array([256-sg*118*max(abs(F[1]),.62)+lean[0]*0.3, 256+lean[1]])
    pts = []
    for t in np.linspace(0,1,25):
        pts.append((1-t)**2*p0 + 2*(1-t)*t*p1 + t**2*p2)
    for wd,col in [(19,C["arc_sh"]),(10,C["arc"])]:  # crescent, not scythe
        edge,outer=[],[]
        for i,q in enumerate(pts):
            t=i/(len(pts)-1); w=wd*math.sin(math.pi*min(1,0.15+t*0.85))**0.7
            a=pts[max(i-1,0)]; b=pts[min(i+1,len(pts)-1)]; v=b-a
            v=v/max(np.hypot(*v),1e-6); nv=np.array([-v[1],v[0]])
            edge.append(tuple(q-nv*w/2)); outer.append(tuple(q+nv*w/2))
        draw.polygon(edge+outer[::-1], fill=col+(255,))
    for off in (-17,17):
        line=[tuple(q+np.array([0,off])*(0.4+0.6*math.sin(math.pi*i/24))) for i,q in enumerate(pts)]
        draw.line(line, fill=C["arc"]+(255,), width=3, joint="curve")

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
        # scarf tail stays in scarf layer (it IS scarf); no rectangular clears
        _lab,_n = ndimage.label(body[...,3]>0, structure=np.ones((3,3)))
        if _n > 1:
            _sz = ndimage.sum(np.ones_like(_lab),_lab,range(1,_n+1))
            body[~np.isin(_lab,[i+1 for i,z in enumerate(_sz) if z>=500])] = 0
        body, leg_info = authored_legs_chest(body, d, f)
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
        wim = Image.new("RGBA", (512,768), (0,0,0,0)); tips = []; dagger_px=[0,0]
        yy, xx = np.mgrid[0:768, 0:512]
        body_core_mask = (((xx-256)/68)**2+((yy-380)/162)**2<1) | (((xx-256)/62)**2+((yy-152)/88)**2<1)
        clipped = 0
        for i in order:
            shw, elw, fiw, bd, arc, s = joints_w[i]
            one = Image.new("RGBA", (512,768), (0,0,0,0))
            tip = draw_dagger(ImageDraw.Draw(one), fiw, bd); tips.append((i, tip))
            oa = np.array(one); om = oa[...,3] > 0
            if i != NEAR[d] and d in BACK:  # e/w/diag: BOTH daggers fully visible
                t_along = (xx-fiw[0])*bd[0] + (yy-fiw[1])*bd[1]
                overlap = om & body_core_mask & (t_along > 26)
                if overlap.any():
                    cut = om & (t_along >= t_along[overlap].min())
                    clipped += int(cut.sum()); oa[cut] = 0
            dagger_px[i]=int((oa[...,3]>0).sum())
            wim.alpha_composite(Image.fromarray(oa))
        # fingers OVER grips live in WEAPON layer; effects = arc ONLY
        _wdr = ImageDraw.Draw(wim)
        finger_mask = np.zeros((768,512), bool)
        for i in order:
            shw, elw, fiw, bd, arc, s = joints_w[i]
            draw_hand_fingers(_wdr, fiw, bd, s, far=(i != NEAR[d]))
            _fb = Image.new("RGBA",(512,768),(0,0,0,0))
            draw_hand_fingers(ImageDraw.Draw(_fb), fiw, bd, s, far=(i != NEAR[d]))
            finger_mask |= np.array(_fb)[...,3] > 0
        weapon = snap(np.array(wim))
        eim = Image.new("RGBA", (512,768), (0,0,0,0)); edr = ImageDraw.Draw(eim)
        for i in order:
            shw, elw, fiw, bd, arc, s = joints_w[i]
            if arc: draw_slash_arc(edr, fiw, bd, arc, FACING[d])
        if f in (2,3): draw_sternum_arc(edr, d, f, joints_w)
        _ea = np.array(eim)
        _fdil = ndimage.binary_dilation(finger_mask, iterations=2)
        _ea[_fdil] = 0   # arc separate from fingers, exactly
        arc_mask = _ea[...,3] > 0
        effects = snap(_ea)
        body, scarf, halo, core = snap(body), snap(scarf), snap(halo), snap(core)
        # clean layers: purple only in scarf
        for lay in (body, core, halo, weapon, effects):
            pm = purple_mask(lay)
            if pm.any(): lay[pm,:3] = C["dress"]
        _lab,_n = ndimage.label(body[...,3]>0, structure=np.array([[0,1,0],[1,1,1],[0,1,0]]))
        if _n > 1:  # drop detached gold-trim specks, 4-conn like validator
            _sz = ndimage.sum(np.ones_like(_lab),_lab,range(1,_n+1))
            body[~np.isin(_lab,[i+1 for i,z in enumerate(_sz) if z>=200])] = 0
        for _lay in (body,core,scarf,halo,weapon,effects):
            _lay[:6]=0; _lay[736:]=0; _lay[:,:6]=0; _lay[:,-6:]=0  # MC padding, sole bottom 736 = A pivot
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
        dist_eff = ndimage.distance_transform_edt(~((body[...,3]>0)|(scarf[...,3]>0)|finger_mask))
        detached = sum(int((lab==i).sum()) for i in range(1,n+1)
                       if dist_eff[lab==i].min() > 2)
        # finger coverage: effects px within 14px of grip axis segment
        finger_px = []
        for i in range(2):
            fiw, bd = joints_w[i][2], joints_w[i][3]
            t = (xx-fiw[0])*bd[0] + (yy-fiw[1])*bd[1]
            perp_d = np.abs((xx-fiw[0])*(-bd[1]) + (yy-fiw[1])*bd[0])
            finger_px.append(int((finger_mask & (t>-20) & (t<20) & (perp_d<16)).sum()))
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
             "semi_alpha_px":int(((comp[...,3]>0)&(comp[...,3]<255)).sum()),
             "legs":leg_info, "dagger_px":dagger_px,
             "sternum_arc_px":int((em[248:352,150:382]).sum()) if f in (2,3) else 0,
             "arc_over_fingers_px":int((em & finger_mask).sum()),
             "skirt_panel_dark_px":int(((body[470:672,:,3]>0)&(body[470:672,:,:3].astype(int).mean(2)<95)).sum()),
             "core_px":int((core[...,3]>0).sum())}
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
        if feet_bottom != 736: fail(f"{base} feet anchor {feet_bottom} != 736")
        if d in ("e","w") and min(dagger_px) < 900: fail(f"{base} both daggers e/w {dagger_px}")
        if f in (2,3) and d in FRONT and c["sternum_arc_px"] < 200: fail(f"{base} sternum arc {c['sternum_arc_px']}")
        if c["arc_over_fingers_px"] > 260: fail(f"{base} arc over fingers {c['arc_over_fingers_px']}")
        if abs(sh_dy) > 14: fail(f"{base} torso shear shoulder dy {sh_dy}")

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
    box = [118, 30, 394, 130]  # thin halo, sprite scale  # halo sized to sprite bob head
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
        dr.arc(box,a0,a1,fill=C["halo_dk"]+(255,),width=7)
        dr.arc(box,a0,a1,fill=C["halo"]+(255,),width=5)
        dr.arc([box[0]+3,box[1]+3,box[2]-3,box[3]-3],a0,a1,fill=C["halo_hi"]+(255,),width=2)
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
    w, h = 31, 7+13*prm["open"]
    # almond mask layer: white + SOLID iris + pupil + highlight, clipped
    lay = Image.new("RGBA",(512,720),(0,0,0,0)); ld = ImageDraw.Draw(lay)
    upper=[(cx-w,cy+2),(cx-w*.55,cy-h),(cx,cy-h-3),(cx+w*.6,cy-h+1),(cx+w,cy-1)]
    lower=[(cx+w,cy-1),(cx+w*.5,cy+h*.72),(cx,cy+h*.85),(cx-w*.55,cy+h*.6),(cx-w,cy+2)]
    ld.polygon(upper+lower, fill=(254,253,251,255))
    gx = cx+prm["gaze"]; ir = 13.5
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
    cx, cy = 256, 424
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
    """Cycle25 repaint matching the SPRITE: jaw-length wavy bob with
    outward-flipped tips, swept fringe, wider cheeks + tapered jaw +
    small chin, large low crimson almond eyes, bare shoulders/upper
    arms, sleeveless dress chest line, diagonal folded purple scarf."""
    prm = EXPR_FACE[idx]
    im = Image.new("RGBA",(512,720),(0,0,0,0)); dr = ImageDraw.Draw(im)
    # bare shoulders + upper arms (sprite is sleeveless)
    for sg in (-1,1):
        dr.polygon([(256+sg*96,566),(256+sg*178,596),(256+sg*206,720),(256+sg*118,720),(256+sg*104,624)],
                   fill=C["skin"]+(255,), outline=C["skin_out"]+(255,))
        dr.polygon([(256+sg*150,590),(256+sg*178,596),(256+sg*206,720),(256+sg*168,720)],
                   fill=C["skin_sh"]+(255,))
        _curve(dr,[(256+sg*128,606),(256+sg*146,664),(256+sg*150,716)],C["skin_sh"],3)  # arm seam
    # dress torso + chest line
    dr.polygon([(118,720),(394,720),(372,612),(322,566),(190,566),(140,612)],fill=C["dress"]+(255,))
    dr.polygon([(140,612),(190,566),(256,566),(256,720),(118,720)],fill=C["dress_sh"]+(255,))
    dr.polygon([(206,574),(306,574),(256,636)],fill=C["skin"]+(255,))  # decolletage
    dr.line([(204,572),(256,638),(308,572)],fill=C["gold"]+(255,),width=5,joint="curve")
    dr.arc([196,612,316,676],15,165,fill=C["dress_sh"]+(255,),width=5)  # bust line
    # neck, short like sprite, jaw shadow
    dr.polygon([(232,436),(280,436),(276,540),(236,540)],fill=C["skin"]+(255,))
    dr.polygon([(232,436),(280,436),(278,482),(234,482)],fill=C["skin_sh"]+(255,))
    # bob back mass: wide, jaw length, wavy outward tips
    dr.polygon([(256,128),(340,148),(386,222),(390,330),(378,404),(392,442),(356,430),(344,458),
                (320,414),(192,414),(168,458),(156,430),(120,442),(134,404),(122,330),(126,222),(172,148)],
               fill=HAIR[2]+(255,))
    dr.polygon([(256,128),(340,148),(386,222),(390,330),(378,404),(392,442),(356,430),(344,458),
                (332,392),(326,232),(296,156)],fill=HAIR[3]+(255,))
    dr.polygon([(172,148),(234,132),(214,296),(192,414),(168,458),(156,430),(120,442),(134,404),(122,330),(126,222)],
               fill=HAIR[1]+(255,))
    # face: wide cheeks, tapered jaw, small chin (forehead 240 -> chin 468)
    face=[(194,242),(318,242),(340,296),(342,358),(328,408),(298,440),(256,456),(214,440),(184,408),(170,358),(172,296)]
    dr.polygon(face,fill=C["skin_hi"]+(255,))
    dr.polygon([(306,256),(344,300),(346,366),(330,420),(298,454),(286,428),(294,356),(292,286)],fill=(252,230,212,255))
    dr.polygon([(192,246),(214,262),(204,396),(214,454),(182,420),(166,366),(168,300)],fill=C["skin"]+(255,))
    dr.polygon([(226,452),(286,452),(256,468)],fill=C["skin_hi"]+(255,))
    if prm["blush"]:
        for cx in (202,310): dr.ellipse([cx-18,392,cx+18,406],fill=BLUSH+(255,))
    _curve(dr,[(258,378),(255,400),(249,408)],C["skin_sh"],3)
    _curve(dr,[(243,414),(256,419),(269,414)],(138,120,110),3)
    for sgn,cx in ((-1,208),(1,304)):
        inner=(cx-sgn*26, 318-prm["brow"] if prm["brow"]>0 else 318+prm["brow"]*0.55)
        outer=(cx+sgn*28, 314+(5 if prm["brow"]<0 else 0))
        mid=((inner[0]+outer[0])/2,(inner[1]+outer[1])/2-5)
        dr.polygon([inner,mid,outer,(outer[0],outer[1]+6),(mid[0],mid[1]+7),(inner[0],inner[1]+6)],fill=BROW+(255,))
    _eye(dr,208,354,-1,prm); _eye(dr,304,354,1,prm)
    if prm.get("tear"):
        _curve(dr,[(198,374),(194,410),(196,434)],(168,214,244),4)
        dr.ellipse([190,432,202,448],fill=(168,214,244,255))
    _mouth(dr,prm["mouth"])
    # swept fringe locks (diagonal, sprite-like) over forehead
    locks=[(160,232,236,298),(210,216,288,282),(264,214,338,290),(310,226,356,306)]
    for i,(x0,y0,x1,y1) in enumerate(locks):
        mx=(x0+x1)//2; sweep=-16 if mx<256 else 10
        dr.polygon([(x0,y0),(x1,y0-12),(mx+sweep+18,(y0+y1)//2),(mx+sweep,y1),(mx+sweep-20,(y0+y1)//2)],
                   fill=HAIR[1+i%2]+(255,),outline=HAIR[2]+(255,))
        _curve(dr,[(mx,y0+6),(mx+sweep//2,(y0+y1)//2),(mx+sweep,y1-10)],HAIR[4],2)
        _curve(dr,[(mx-15,y0+10),(mx-9,(y0+y1)//2)],HAIR[0],2)
    for x0 in range(146,384,34):
        _curve(dr,[(x0,142+abs(x0-256)//5),(x0+10,206),(x0+4,264)],HAIR[3],2)
        _curve(dr,[(x0+12,138+abs(x0-256)//5),(x0+20,196)],HAIR[0],2)
    # bob side panels, wavy tips flipping outward at jaw
    for sgn in (-1,1):
        for k,(off,tip,col) in enumerate([(0,446,HAIR[2]),(26,430,HAIR[1]),(48,408,HAIR[2])]):
            xo=256+sgn*(132-off); xi=256+sgn*(94-off//2); xm=256+sgn*(114-off)
            dr.polygon([(xo,254),(xi,274),(xi+sgn*8,376),(xi+sgn*2,tip-54),(xm+sgn*14,tip),
                        (xo+sgn*10,tip-34),(xo-sgn*4,tip-78),(xo+sgn*2,378)],fill=col+(255,),outline=HAIR[3]+(255,))
            _curve(dr,[(xm,298),(xm-sgn*5,394),(xm+sgn*8,tip-28)],HAIR[3],2)
            _curve(dr,[(xm+sgn*11,292),(xm+sgn*7,382)],HAIR[0],2)
    # diagonal folded scarf like sprite: wrap bands slanting, soft folds, tail
    dr.polygon([(142,512),(208,490),(314,490),(376,514),(382,560),(328,582),(188,582),(134,560)],
               fill=C["scarf_sh"]+(255,),outline=C["scarf_dk"]+(255,))
    dr.polygon([(142,512),(256,538),(376,514),(382,560),(328,582),(188,582),(134,560)],fill=C["scarf"]+(255,))
    for i,(y0,y1) in enumerate([(498,526),(522,552),(546,576)]):
        _curve(dr,[(132,y0+18),(256,y1),(386,y0+14)],C["scarf_dk"],5)
        _curve(dr,[(140,y0+10),(256,y1-8),(378,y0+6)],(147,107,187),3)
    for x0 in (196,286):
        _curve(dr,[(x0,524),(x0+26,558),(x0+16,596)],C["scarf_dk"],3)
    dr.ellipse([152,534,208,582],fill=C["scarf_sh"]+(255,),outline=C["scarf_dk"]+(255,),width=3)
    dr.ellipse([163,543,197,573],fill=C["scarf"]+(255,))
    _curve(dr,[(164,548),(180,560),(194,570)],C["scarf_dk"],3)
    dr.polygon([(174,570),(226,564),(242,720),(188,720),(178,610)],fill=C["scarf"]+(255,),outline=C["scarf_dk"]+(255,))
    _curve(dr,[(194,598),(204,654),(210,716)],C["scarf_sh"],6)
    _curve(dr,[(220,592),(232,650),(240,714)],(105,54,141),4)
    out=np.array(im)
    pm=purple_mask(out); pm[492:]=False
    if pm.any(): out[pm,:3]=(119,107,116)
    return snap(out)

portrait_imgs = {}
for idx,(num,name,stage) in enumerate(EXPR):
    stem = f"elyra_expr{num}_{name}"
    src = load(os.path.join(B24,"portraits","base",f"{stem}_base_512x720.png"))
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
    interior = (((xx-256)/128)**2 + ((yy-85)/40)**2 < 1) & (yy < 108)
    eye_box = comp[322:392,164:348]
    iris_px = int((np.all(eye_box[...,:3]==C["eye"],axis=2)).sum())
    iris_dk_px = int((np.all(eye_box[...,:3]==C["eye_dk"],axis=2)).sum())
    hairline_dark = int(((comp[200:292,214:298,:3].astype(int).mean(2)<70)&
                         (comp[200:292,214:298,3]>0)).sum())
    mouth_dark = int(((comp[420:462,222:290,:3].astype(int).mean(2)<70)&
                      (comp[420:462,222:290,3]>0)).sum())
    c = {"stage":stage, "halo_px":int((halo[...,3]>0).sum()),
         "halo_colours":sorted('#%02x%02x%02x'%tuple(px) for px in
             np.unique(halo[halo[...,3]>0][:,:3].reshape(-1,3),axis=0).tolist()),
         "halo_interior_opaque_px":int((comp[...,3][interior]>0).sum()),
         "choker_gold_px":int(gold_mask(base)[452:500,200:312].sum()),
         "purple_above_scarf_px":int(purple_mask(comp)[:492].sum()),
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
      "ELYRA ATTACK cycle26-b CANDIDATE 8-dir slash — crystal shard daggers, rigid-lean lunge, sternum crescent, armoured thigh boots. Look NOT RUN",
      os.path.join(ROOT,"preview_attack_8dir_dark.png"))
sheet([(atk(d,4),f"attack {d} f4 cross-chest") for d in DIRS],8,196,360,
      "ELYRA ATTACK cycle26-b cross-at-chest 8-dir — fists at sternum, elbows out, no waist/crotch X",
      os.path.join(ROOT,"preview_attack_cross_8dir_dark.png"))
sheet([(atk(d,f),f"{d} f{f}") for d in DIRS for f in range(6)],6,196,360,
      "ELYRA ATTACK cycle26-b sequence ALL 8 DIRS f0 ready f1 coil f2 step-slashR f3 step-through-slashL f4 cross-sternum f5 recover",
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
sheet(items,3,420,620,"GRIP ZOOM cycle26-b — curled glove fingers + thumb OVER crystal-dagger grip, elbow/forearm anatomy",
      os.path.join(ROOT,"preview_grip_zoom_dark.png"))
items = []
for d in ("s","n"):
    for k in ("body","core","scarf","halo","weapon","effects"):
        items.append((load(os.path.join(ROOT,"attack",d,"layers",
            f"elyra_attack_{d}_f2_{k}_512x768.png")), f"{d} f2 {k}"))
sheet(items,6,196,360,"LAYERS cycle26-b clean 6: body/core/scarf/halo/weapon(+fingers)/effects(arc only)",
      os.path.join(ROOT,"preview_layers_dark.png"))
sheet([(portrait_imgs[n],f"{n} {name} {stage}") for n,name,stage in EXPR],4,392,620,
      "ELYRA PORTRAITS cycle26-b — sprite-proportion bob, adult face, solid iris, same scarf, halo stages. Look NOT RUN",
      os.path.join(ROOT,"preview_portraits_dark.png"))
# design sheet: sprite A idle + attack + portrait + swatches
sprite_a = load(os.path.join(A21,"idle","s","elyra_idle_s_f0_512x768.png"))
sheet([(sprite_a,"cycle25-A sprite idle s (identity)"),(atk("s",2),"cycle26-b attack s f2"),
       (atk("s",4),"cycle26-b attack s f4 cross"),(portrait_imgs["01"],"portrait 01 H0"),
       (portrait_imgs["08"],"portrait 08 H4")],5,300,520,
      "DESIGN SHEET cycle26-b = cycle25-a: halo #ffcc28/#f6ab1b scarf #5e3b7b skin #fde2ca eye #cd1e2c",
      os.path.join(ROOT,"preview_design_sheet_dark.png"))
old_atk = load(os.path.join(B24,"attack","s","elyra_attack_s_f4_512x768.png"))
old_grip = load(os.path.join(B24,"attack","s","elyra_attack_s_f2_512x768.png"))
old_por = load(os.path.join(B24,"portraits","composite","elyra_expr01_cold-android_512x720.png"))
sheet([(old_grip,"cycle25-b attack s f2"),(atk("s",2),"cycle26-b attack s f2"),
       (old_atk,"cycle25-b cross"),(atk("s",4),"cycle26-b cross-at-chest"),
       (old_por,"cycle25-b portrait 01"),(portrait_imgs["01"],"cycle26-b portrait 01")],
      6,260,500,"BEFORE / AFTER cycle25-b -> cycle26-b",
      os.path.join(ROOT,"preview_before_after_dark.png"))

for d in DIRS:  # attack GIF every direction, cell frames on dark
    frames=[]
    for f in range(6):
        a=load(os.path.join(ROOT,"attack",d,f"elyra_attack_{d}_f{f}_256x384.png"))
        bg=Image.new("RGBA",(256,384),(18,17,24,255)); bg.alpha_composite(Image.fromarray(a))
        frames.append(bg.convert("RGB"))
    frames[0].save(os.path.join(ROOT,f"preview_attack_{d}.gif"),save_all=True,
                   append_images=frames[1:],duration=[260,200,150,150,300,220],loop=0)
atk_c = list(checks["attack"].values())
por = [v for k,v in checks["portraits"].items() if k.startswith("elyra")]
checks["summary"] = {
 "attack_frames":len(atk_c), "portraits":len(por),
 "palette":"elyra-cycle25-a palette_cycle21 canonical (exact copy, re-snapped)",
 "blade_len_px":BLADE_LEN, "blade_len_cycle23_px":80,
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
 "step_through_f2_f3_front_foot_x_s":[checks["attack"]["elyra_attack_s_f2"]["legs"][1]["foot"][0],checks["attack"]["elyra_attack_s_f3"]["legs"][0]["foot"][0]],
 "sternum_arc_px_front_f2f3_min":min(checks["attack"][f"elyra_attack_{d}_f{f}"]["sternum_arc_px"] for d in FRONT for f in (2,3)),
 "both_daggers_ew_min_px":min(min(checks["attack"][f"elyra_attack_{d}_f{f}"]["dagger_px"]) for d in ("e","w") for f in range(6)),
 "attack_gifs_all_dirs":8, "sequence_sheet_dirs":8,
 "shoulder_dy_abs_max_px":max(abs(c["shoulder_dy_twist_px"]) for c in atk_c),
 "arc_over_fingers_px_total":sum(c["arc_over_fingers_px"] for c in atk_c),
 "skirt_panel_dark_px_min":min(c["skirt_panel_dark_px"] for c in atk_c),
 "feet_bottom_all_736":all(c["feet_bottom"]==736 for c in atk_c),
 "failures":checks["failures"]}
json.dump(checks, open(os.path.join(ROOT,"checks.json"),"w"), indent=1)
print(json.dumps(checks["summary"], indent=1))
