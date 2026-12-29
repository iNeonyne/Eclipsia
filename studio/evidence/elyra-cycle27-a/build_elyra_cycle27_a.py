#!/usr/bin/env python3
"""Elyra cycle27 lane A candidate. Fix pass on cycle26 artist faults,
identity base = cycle25-A idle f0 layers only.
- arms/hands: ONE shared painted system (paint_arm/paint_hand) in ALL
  states incl idle: deltoid/bicep/elbow knob+crease, glove cuff flare,
  narrow wrist, thenar palm, 4 separated two-segment fingers + opposed
  thumb, knuckle/wrist gold trim. Back/side arms visible (elbows out,
  far arm peeking in e/w).
- back rebuilt: NO centre slab; layered outer side + inner back panels
  (asymmetric tips, centre V over recessed under-skirt, plum lining,
  gold hems), scapula/corset detail, spine core consistent (rides chest
  segment in every state, never shifted, scarf tail clear of it).
- walk front/back: weight shift over stance leg (13px sway + shoulder
  counter-tilt + pelvic tilt), swing leg real lift (knee raised, foot
  up to 64px, pointed boot, crosses in), stance planted.
- hurt: impact -> settle -> recover -> return (recoil 38/26/14/4,
  clutch flies in/grips/releases, wince eases, eyes reopen on return).
- death 6 frames: stagger/kneel/hip-drop/elbow-collapse/prone/pooled,
  directional fall (head lands toward facing side), halo ends beside
  head on ground, pooled gown+scarf cloth, separated limbs/hands.
- full scarf in scarf layer: complete connected wrap+tail every dir/
  state (no truncation, no occluded fragments), pooled in death.
8 dirs idle4/walk8/hurt4/death6, 6 layers, shared cycle21 palette
byte-identical, MC body>core>scarf>halo>weapon>effects, exact
recomposite master+cell. Candidate only; Neonyne verdict NOT RUN.
Pixel Snapper NOT used."""
import json, math, os, sys
ONLY = set(sys.argv[1:]) or None
def want(st): return ONLY is None or st in ONLY
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-cycle25-a")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
MC = ("body", "core", "scarf", "halo", "weapon", "effects")
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W]
GROUND = 736
POSE = {}

pal = json.load(open(os.path.join(ROOT, "palette_cycle21.json")))
PAL = np.array([tuple(c) for c in pal["colours_rgb"]], dtype=np.int32)
assert len(PAL) == 128
TREE = cKDTree(PAL.astype(float))
_snap_cache = {}
def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any():
        out[:] = 0; return out
    packed = (a[...,0].astype(np.int32)<<16)|(a[...,1].astype(np.int32)<<8)|a[...,2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq>>16)&255,(uniq>>8)&255,uniq&255],1)
    pal_packed = (PAL[:,0]<<16)|(PAL[:,1]<<8)|PAL[:,2]
    order = np.argsort(pal_packed); sp = pal_packed[order]
    pos = np.clip(np.searchsorted(sp, uniq),0,len(sp)-1)
    exact = sp[pos] == uniq
    mapped = rgb.copy()
    if (~exact).any():
        need = uniq[~exact]
        miss = [u for u in need.tolist() if u not in _snap_cache]
        if miss:
            mrgb = np.stack([(np.array(miss)>>16)&255,(np.array(miss)>>8)&255,
                             np.array(miss)&255],1)
            _, idx = TREE.query(mrgb.astype(float))
            for u,i in zip(miss,idx): _snap_cache[u] = PAL[i]
        mapped[~exact] = np.array([_snap_cache[u] for u in need.tolist()])
    out[op,:3] = mapped[inv].astype(np.uint8)
    out[op,3] = 255; out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[...,3] < 128] = 0; a[a[...,3] >= 128,3] = 255
    return a
def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)
def composite(layers):
    rec = np.zeros((H,W,4),np.uint8)
    for k in MC:
        m = layers[k][...,3] > 0; rec[m] = layers[k][m]
    return rec
def cell_of(a):
    f = a.astype(np.float32).reshape(384,2,256,2,4)
    al = f[...,3]; wsum = al.sum(axis=(1,3))
    rgb = (f[...,:3]*al[...,None]).sum(axis=(1,3))/np.maximum(wsum,1)[...,None]
    c = np.zeros((384,256,4),np.uint8)
    c[...,:3] = np.clip(rgb,0,255).astype(np.uint8)
    c[...,3] = np.where(wsum/4 >= 64,255,0).astype(np.uint8)
    return snap(c)
def shift(a,dx,dy):
    out = np.zeros_like(a)
    x0,x1 = max(0,-dx),min(W,W-dx); y0,y1 = max(0,-dy),min(H,H-dy)
    out[y0+dy:y1+dy,x0+dx:x1+dx] = a[y0:y1,x0:x1]
    return out
def clean_small(layers):
    for k,min_sz in (("body",320),("scarf",200),("core",55)):
        a = layers[k]; op = a[...,3] > 0
        if op.any():
            lab,n = ndimage.label(op)
            if n > 1:
                sizes = ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
                small = np.isin(lab,np.where(sizes<min_sz)[0]+1)
                a = a.copy(); a[small] = 0; layers[k] = a
    return layers
def emit(state,d,f,layers,ground_align=False,center_x=0.0):
    base = f"elyra_{state}_{d}_f{f}"
    layers = clean_small({k: v.copy() for k,v in layers.items()})
    if ground_align:
        op = np.zeros((H,W),bool)
        for k in MC: op |= layers[k][...,3] > 0
        ys,xs = np.where(op)
        bys = np.where(layers["body"][...,3] > 0)[0]
        dy = (GROUND-1) - bys.max(); dx = 0
        lo, hi = 8-xs.min(), 503-xs.max()
        want_dx = int(round(center_x*(256-(xs.min()+xs.max())/2)))
        dx = min(max(want_dx, lo), hi) if lo <= hi else (lo+hi)//2
        if dx or dy: layers = {k: shift(v,dx,dy) for k,v in layers.items()}
    for k in MC: layers[k][GROUND:] = 0
    layers = clean_small(layers)
    layers = {k: snap(v) for k,v in layers.items()}
    save(composite(layers), os.path.join(ROOT,state,d,base+"_512x768.png"))
    cell = {k: cell_of(v) for k,v in layers.items()}
    rec = np.zeros((384,256,4),np.uint8)
    for k in MC:
        m = cell[k][...,3] > 0; rec[m] = cell[k][m]
    save(rec, os.path.join(ROOT,state,d,base+"_256x384.png"))
    for k in MC:
        save(layers[k], os.path.join(ROOT,state,d,"layers",f"{base}_{k}_512x768.png"))
        save(cell[k], os.path.join(ROOT,state,d,"layers",f"{base}_{k}_256x384.png"))

def affine(a,mask,pivot,angle_deg,dest,scale=1.0):
    seg = np.zeros_like(a); seg[mask] = a[mask]
    th = math.radians(angle_deg); c,s = math.cos(th),math.sin(th)
    dx = XX-dest[0]; dy = YY-dest[1]
    sx = pivot[0]+(c*dx+s*dy)/scale; sy = pivot[1]+(-s*dx+c*dy)/scale
    xi = np.round(sx).astype(int); yi = np.round(sy).astype(int)
    ok = (xi>=0)&(xi<W)&(yi>=0)&(yi<H)
    out = np.zeros((H,W,4),np.uint8); out[ok] = seg[yi[ok],xi[ok]]
    return out
def paste_over(dst,seg):
    out = dst.copy(); m = seg[...,3] > 0; out[m] = seg[m]; return out
def rot_pt(pt,pivot,angle_deg,dest):
    th = math.radians(angle_deg); c,s = math.cos(th),math.sin(th)
    dx,dy = pt[0]-pivot[0],pt[1]-pivot[1]
    return (dest[0]+c*dx-s*dy, dest[1]+s*dx+c*dy)
def warp(a,dx_of_y,dy_of_y,cx=256,expand_of_y=None):
    """Smooth row warp: dest(x,y) <- src(x-dx(y) scaled, y-dy(y))."""
    out = np.zeros_like(a)
    xs_base = np.arange(W)
    for y in range(H):
        sy = int(round(y-dy_of_y(y)))
        if not (0 <= sy < H): continue
        ex = expand_of_y(y) if expand_of_y else 0.0
        sx = np.round(cx + (xs_base-cx-dx_of_y(y))/(1.0+ex)).astype(int)
        ok = (sx>=0)&(sx<W)
        row = np.zeros((W,4),np.uint8); row[ok] = a[sy,sx[ok]]
        out[y] = row
    return out
def taper(y,y0,y1):
    if y<=y0: return 1.0
    if y>=y1: return 0.0
    return 1.0-(y-y0)/(y1-y0)

def col(rgb):
    _,i = TREE.query(np.array(rgb,float))
    return tuple(int(v) for v in PAL[i])+(255,)
SKIN=col((253,226,202)); SKIN_SH=col((250,219,192)); SKIN_DK=col((215,167,133))
SKIN_EDGE=col((180,138,104))
BOOT=col((34,30,42)); BOOT_SH=col((70,62,80)); BOOT_HI=col((104,94,116)); BOOT_DK=col((16,15,20))
GOLD=col((190,142,66)); GOLD_DK=col((128,94,44)); OUTLINE=col((8,8,9))
GLOVE=col((24,22,28)); DRESS=col((34,31,42)); DRESS_SH=col((23,21,29)); DRESS_HI=col((52,48,62))
PURPLE=col((84,50,118)); PURPLE_DK=col((52,32,80)); PURPLE_HI=col((118,76,152))
CORE_DK=col((24,52,110)); CORE=col((52,110,200)); CORE_HI=col((150,205,255))

def seg_poly(dr,p1,p2,w1,w2,fill):
    dx,dy = p2[0]-p1[0],p2[1]-p1[1]; L = max(1.0,math.hypot(dx,dy))
    px,py = -dy/L,dx/L
    dr.polygon([(p1[0]+px*w1/2,p1[1]+py*w1/2),(p1[0]-px*w1/2,p1[1]-py*w1/2),
                (p2[0]-px*w2/2,p2[1]-py*w2/2),(p2[0]+px*w2/2,p2[1]+py*w2/2)],fill=fill)
def lerp(p1,p2,t): return (p1[0]+(p2[0]-p1[0])*t, p1[1]+(p2[1]-p1[1])*t)
def limb(dr,p1,p2,w1,w2,fill,hi=None):
    seg_poly(dr,p1,p2,w1+5,w2+5,OUTLINE)
    seg_poly(dr,p1,p2,w1,w2,fill)
    if hi: seg_poly(dr,lerp(p1,p2,0.06),lerp(p1,p2,0.94),w1*0.38,w2*0.38,hi)

# ---------- painted armoured leg (heavier boot mass) ----------
def paint_leg(body,hip,knee,ankle,sole,toe_dir,state,dark=False,scale=1.0,boot_frac=0.38):
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    boot_fill = BOOT_DK if dark else BOOT
    plate = BOOT if dark else BOOT_SH
    skin = SKIN_SH if dark else SKIN
    s = scale
    boot_top = lerp(hip,knee,boot_frac)
    limb(dr,hip,lerp(hip,knee,boot_frac+0.14),62*s,52*s,skin,SKIN if not dark else SKIN_SH)
    limb(dr,boot_top,knee,58*s,52*s,boot_fill,plate)
    limb(dr,knee,ankle,52*s,38*s,boot_fill,plate)
    # outer armour plate on shin + centre ridge
    off = (10*s if toe_dir>=0 else -10*s)
    seg_poly(dr,(knee[0]+off,knee[1]+14),(ankle[0]+off*0.7,ankle[1]-10),20*s,14*s,plate)
    seg_poly(dr,(boot_top[0]-off*0.6,boot_top[1]+10),(ankle[0]-off*0.4,ankle[1]-8),6*s,5*s,BOOT_HI if not dark else BOOT_SH)
    # gold boot-top band
    seg_poly(dr,lerp(hip,knee,boot_frac-0.02),lerp(hip,knee,boot_frac+0.06),60*s,58*s,GOLD_DK)
    seg_poly(dr,lerp(hip,knee,boot_frac+0.005),lerp(hip,knee,boot_frac+0.04),60*s,59*s,GOLD)
    # knee plate diamond
    kx,ky = knee; kw,kh = 20*s,26*s
    dr.polygon([(kx,ky-kh),(kx+kw,ky),(kx,ky+kh),(kx-kw,ky)],fill=plate,outline=GOLD,width=3)
    dr.polygon([(kx,ky-13*s),(kx+10*s,ky),(kx,ky+13*s),(kx-10*s,ky)],fill=GOLD_DK)
    for t in (0.36,0.64):
        c = lerp(knee,ankle,t); wdt = (52+(38-52)*t)*s/2
        dr.line([(c[0]-wdt+3,c[1]-8),(c[0],c[1]+6),(c[0]+wdt-3,c[1]-8)],fill=GOLD_DK,width=4)
    # foot
    td = toe_dir if abs(toe_dir)>0.05 else 0.35
    flen = (54 if abs(td)>0.7 else 40)*s
    heel_x = ankle[0]-td*17*s; toe_x = ankle[0]+td*flen
    if state=="contact": heel_y,toe_y = sole,sole-17
    elif state=="heel":  heel_y,toe_y = sole-28,sole
    elif state=="toe":   heel_y,toe_y = sole-54,sole-8
    elif state=="swing": heel_y,toe_y = sole-9,sole-20
    elif state=="point": heel_y,toe_y = sole-16,sole-4   # prone pointed boot
    else:                heel_y,toe_y = sole,sole-3
    dr.polygon([(ankle[0]-16*s,ankle[1]-10),(ankle[0]+16*s,ankle[1]-10),
                (toe_x,toe_y-11*s),(toe_x,toe_y),(heel_x,heel_y),
                (heel_x,heel_y-15*s)],fill=boot_fill,outline=OUTLINE,width=2)
    dr.line([(heel_x,heel_y-3),(toe_x,toe_y-3)],fill=GOLD_DK,width=4)
    dr.polygon([(heel_x,heel_y-16*s),(heel_x+td*13*s,heel_y-16*s),
                (heel_x+td*11*s,heel_y),(heel_x,heel_y)],fill=BOOT_DK)
    seg_poly(dr,(ankle[0],ankle[1]-15),(ankle[0],ankle[1]-5),34*s,33*s,GOLD_DK)
    return np.array(im)


def _unit(v):
    L = max(1e-6, math.hypot(v[0], v[1])); return (v[0]/L, v[1]/L)
def _rot(v, deg):
    th = math.radians(deg); c, sn = math.cos(th), math.sin(th)
    return (v[0]*c - v[1]*sn, v[0]*sn + v[1]*c)
def _add(p, v, k=1.0): return (p[0]+v[0]*k, p[1]+v[1]*k)


def paint_hand(dr, wrist, direction, dark=False, curl=8.0, thumb_side=1):
    """Shared painted glove hand (ALL states/dirs): wrist narrowing,
    thenar/hypothenar palm masses, knuckle row, 4 separated tapered
    two-segment fingers with joint creases + gold knuckle trim, opposed
    thumb. Returns middle fingertip."""
    glove = BOOT_DK if dark else GLOVE
    hi = DRESS_SH if dark else DRESS_HI
    rim = GOLD_DK if dark else col((150,128,96))
    gold = GOLD_DK if dark else GOLD
    u = _unit(direction); perp = (-u[1], u[0])
    knuckle = _add(wrist, u, 31)
    # palm: wrist narrow -> knuckle wide, thumb-side thenar bulge
    pts = [_add(wrist, perp, -10), _add(_add(wrist, u, 14), perp, 15*thumb_side),
           _add(knuckle, perp, 14), _add(knuckle, perp, -14),
           _add(_add(wrist, u, 16), perp, -13)]
    dr.polygon(pts, fill=glove, outline=OUTLINE, width=2)
    # palm shading: light plane + core shadow + thenar highlight
    seg_poly(dr, _add(_add(wrist,u,4), perp, -6), _add(knuckle, perp, -6), 8, 10, hi)
    seg_poly(dr, _add(_add(wrist,u,6), perp, 8*thumb_side),
             _add(knuckle, perp, 9*thumb_side), 7, 6, BOOT_DK)
    dr.ellipse([_add(_add(wrist,u,15),perp,8*thumb_side)[0]-6,
                _add(_add(wrist,u,15),perp,8*thumb_side)[1]-7,
                _add(_add(wrist,u,15),perp,8*thumb_side)[0]+6,
                _add(_add(wrist,u,15),perp,8*thumb_side)[1]+7], fill=hi)
    # wrist crease
    dr.line([_add(_add(wrist,u,3),perp,-10), _add(_add(wrist,u,3),perp,10)],
            fill=BOOT_DK, width=2)
    tip_mid = knuckle
    for i, (off, ln, fan) in enumerate(((-12.5, 25, -14), (-4.2, 32, -5),
                                        (4.2, 30, 5), (12.5, 21, 15))):
        base = _add(knuckle, perp, off)
        # knuckle bump
        dr.ellipse([base[0]-4.6, base[1]-4.6, base[0]+4.6, base[1]+4.6],
                   fill=glove, outline=OUTLINE, width=1)
        d1 = _rot(u, fan)
        joint = _add(base, d1, ln*0.54)
        d2 = _rot(d1, curl if curl >= 0 else curl*0.6)
        tip = _add(joint, d2, ln*0.46)
        limb(dr, base, joint, 9.6, 8.2, glove, hi)
        limb(dr, joint, tip, 8.2, 5.2, glove, hi)
        # joint crease + rim light on outer edge + gold fingertip trim dot
        jp = (-d1[1], d1[0])
        dr.line([_add(joint, jp, -4), _add(joint, jp, 4)], fill=BOOT_DK, width=2)
        dr.line([_add(base, perp, -4), _add(tip, perp, -2)], fill=rim, width=1)
        dr.ellipse([tip[0]-1.8, tip[1]-1.8, tip[0]+1.8, tip[1]+1.8], fill=gold)
        if i == 1: tip_mid = tip
    # thumb: opposed, from thenar mass, two segments curling across palm
    tbase = _add(_add(wrist, u, 13), perp, 12*thumb_side)
    td1 = _rot(u, 54*thumb_side)
    tjoint = _add(tbase, td1, 16)
    td2 = _rot(td1, -44*thumb_side + curl*0.55*thumb_side)
    ttip = _add(tjoint, td2, 14)
    limb(dr, tbase, tjoint, 10, 8.4, glove, hi)
    limb(dr, tjoint, ttip, 8.4, 5.4, glove, hi)
    dr.ellipse([ttip[0]-2.2, ttip[1]-2.2, ttip[0]+2.2, ttip[1]+2.2], fill=gold)
    # gold knuckle trim across finger bases (band, not a circle emblem)
    dr.line([_add(knuckle, perp, -13), _add(knuckle, perp, 13)],
            fill=gold, width=3)
    dr.line([_add(_add(knuckle,u,-4), perp, -12),
             _add(_add(knuckle,u,-4), perp, 12)], fill=GOLD_DK, width=2)
    return tip_mid

def paint_arm(body, shoulder, elbow, hand, dark=False, glove_r=None,
              curl=8.0, thumb_side=1, connect_to=None):
    """SHARED painted arm system for every state/dir (idle included):
    deltoid cap -> bicep bulge -> elbow knob+crease -> glove cuff flare
    -> tapered forearm -> narrow wrist -> fingered hand. Curved tapered
    segments, highlight/core-shadow/rim strips, deterministic paint
    strokes. Segment lengths ~108 upper / ~112 forearm+palm."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    skin = SKIN_SH if dark else SKIN
    skin_hi = SKIN if dark else col((254, 253, 251))
    skin_sh = SKIN_DK if dark else SKIN_EDGE
    glove = BOOT_DK if dark else GLOVE
    glove_hi = DRESS_SH if dark else DRESS_HI
    gold = GOLD_DK if dark else GOLD
    if connect_to is not None:
        limb(dr, connect_to, shoulder, 36, 36, skin)
    u1 = _unit((elbow[0]-shoulder[0], elbow[1]-shoulder[1]))
    perp1 = (-u1[1], u1[0])
    # curved upper arm: shoulder -> bicep bulge (offset out) -> elbow
    bulge = _add(lerp(shoulder, elbow, 0.34), perp1, 5)
    mid = _add(lerp(shoulder, elbow, 0.66), perp1, 2)
    limb(dr, shoulder, bulge, 36, 33, skin)
    limb(dr, bulge, mid, 33, 26, skin)
    limb(dr, mid, elbow, 26, 20, skin)
    # deltoid cap with highlight + shadow crescent
    dr.ellipse([shoulder[0]-18, shoulder[1]-16, shoulder[0]+18,
                shoulder[1]+19], fill=skin, outline=OUTLINE, width=2)
    dr.ellipse([shoulder[0]-13, shoulder[1]-13, shoulder[0]+4,
                shoulder[1]+4], fill=skin_hi)
    dr.arc([shoulder[0]-17, shoulder[1]-15, shoulder[0]+17,
            shoulder[1]+18], start=20, end=150, fill=skin_sh, width=4)
    # painted roundness: highlight, mid-tone, core shadow, rim
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.12), perp1, -8),
             _add(lerp(shoulder, elbow, 0.88), perp1, -4), 9, 5, skin_hi)
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.10), perp1, 2),
             _add(lerp(shoulder, elbow, 0.90), perp1, 1), 7, 5, SKIN_SH if not dark else SKIN_DK)
    seg_poly(dr, _add(lerp(shoulder, elbow, 0.08), perp1, 11),
             _add(lerp(shoulder, elbow, 0.94), perp1, 6), 9, 6, skin_sh)
    dr.line([_add(lerp(shoulder, elbow, 0.15), perp1, -14),
             _add(lerp(shoulder, elbow, 0.85), perp1, -9)],
            fill=col((254,253,251)) if not dark else SKIN, width=2)
    # paint strokes (short, along form)
    for t, off, ln in ((0.22,-4,20),(0.42,6,24),(0.60,-6,18),(0.78,4,16)):
        a = _add(lerp(shoulder, elbow, t), perp1, off)
        dr.line([a, _add(a, u1, ln)], fill=skin_sh if off > 0 else skin_hi, width=2)
    # elbow: knob + crease + shadow under
    dr.ellipse([elbow[0]-9, elbow[1]-9, elbow[0]+9, elbow[1]+9],
               fill=skin, outline=OUTLINE, width=2)
    dr.ellipse([elbow[0]-5, elbow[1]-6, elbow[0]+3, elbow[1]+2], fill=skin_hi)
    dr.line([_add(elbow, perp1, -8), _add(elbow, perp1, 8)], fill=skin_sh, width=3)
    # forearm glove: cuff flare below elbow -> taper -> narrow wrist
    u2 = _unit((hand[0]-elbow[0], hand[1]-elbow[1]))
    perp2 = (-u2[1], u2[0])
    cuff = _add(elbow, u2, 14)
    wrist = _add(hand, u2, -19)
    fmid = _add(lerp(cuff, wrist, 0.45), perp2, 2)
    limb(dr, cuff, fmid, 31, 26, glove)
    limb(dr, fmid, wrist, 26, 19, glove)
    seg_poly(dr, _add(lerp(cuff,wrist,0.08),perp2,-7),
             _add(lerp(cuff,wrist,0.92),perp2,-4), 8, 5, glove_hi)
    seg_poly(dr, _add(lerp(cuff, wrist, 0.06), perp2, 10),
             _add(lerp(cuff, wrist, 0.94), perp2, 6), 8, 5, BOOT_DK)
    dr.line([_add(lerp(cuff,wrist,0.12),perp2,-13),
             _add(lerp(cuff,wrist,0.88),perp2,-8)],
            fill=col((150,128,96)) if not dark else GOLD_DK, width=2)
    for t, off, ln in ((0.25,4,22),(0.5,-5,20),(0.72,3,16)):
        a = _add(lerp(cuff, wrist, t), perp2, off)
        dr.line([a, _add(a, u2, ln)], fill=glove_hi if off < 0 else BOOT_DK, width=2)
    # gold trim: cuff band (diagonal) + wrist band, with dark edge
    seg_poly(dr, _add(elbow, u2, 8), _add(elbow, u2, 18), 35, 34, GOLD_DK)
    seg_poly(dr, _add(elbow, u2, 11), _add(elbow, u2, 15.5), 35, 34, gold)
    seg_poly(dr, _add(wrist, u2, -7), _add(wrist, u2, 0), 23, 22, GOLD_DK)
    seg_poly(dr, _add(wrist, u2, -5), _add(wrist, u2, -2), 23, 22, gold)
    paint_hand(dr, wrist, u2, dark=dark, curl=curl, thumb_side=thumb_side)
    return np.array(im)

def arm_lengths(sh, el, ha):
    return [round(math.hypot(el[0]-sh[0], el[1]-sh[1]), 1),
            round(math.hypot(ha[0]-el[0], ha[1]-el[1]), 1)]
def joint_angle(a, b, c):
    v1 = _unit((a[0]-b[0], a[1]-b[1])); v2 = _unit((c[0]-b[0], c[1]-b[1]))
    return round(math.degrees(math.acos(max(-1, min(1,
        v1[0]*v2[0]+v1[1]*v2[1])))), 1)

# torso geometry per dir: cx, halfwidths (top, waist, hip)
TORSO = {"s":(258,62,52,78),"se":(285,58,50,80),"e":(262,38,32,55),
         "ne":(295,55,48,82),"n":(258,60,50,80),"nw":(238,58,50,82),
         "w":(250,38,32,55),"sw":(228,58,50,80)}
# idle arms: [ (shoulder, elbow, hand, leg_index) ] leg0=left hip, leg1=right
ARMS_IDLE = {
 "s": [((198,198),(182,308),(178,412),0),((318,198),(334,308),(338,412),1)],
 "se":[((232,198),(212,312),(205,416),0),((340,202),(358,316),(365,420),1)],
 "e": [((262,202),(255,322),(252,432),1)],
 "ne":[((228,205),(218,322),(215,426),0),((348,202),(362,322),(368,430),1)],
 "n": [((205,202),(192,316),(188,420),0),((315,202),(328,316),(332,420),1)],
 "nw":[((180,206),(168,326),(165,430),0),((292,202),(305,322),(310,426),1)],
 "w": [((250,202),(257,322),(260,432),0)],
 "sw":[((172,202),(155,316),(150,420),0),((282,198),(298,312),(305,416),1)],
}
def erase_arms(body,d,arms=None):
    """Erase original arm capsules to TRANSPARENT (no fill blocks), then
    restore only the torso-shaped interior with dress shading."""
    arms = arms if arms is not None else ARMS_IDLE[d]
    mask_im = Image.new("L",(W,H),0); dr = ImageDraw.Draw(mask_im)
    for sh,el,ha,_ in arms:
        seg_poly(dr,sh,el,46,42,255); seg_poly(dr,el,ha,42,46,255)
        dr.ellipse([ha[0]-26,ha[1]-26,ha[0]+26,ha[1]+30],fill=255)
        dr.ellipse([sh[0]-24,sh[1]-24,sh[0]+24,sh[1]+26],fill=255)
    mask = np.array(mask_im) > 0
    out = body.copy(); erased = mask & (out[...,3] > 0); out[mask] = 0
    cx,ht,hw,hh = TORSO[d]
    torso_im = Image.new("L",(W,H),0); td = ImageDraw.Draw(torso_im)
    td.polygon([(cx-ht,186),(cx+ht,186),(cx+hw,318),(cx+hh,468),
                (cx-hh,468),(cx-hw,318)],fill=255)
    torso = np.array(torso_im) > 0
    fill = np.zeros((H,W,4),np.uint8)
    shade = np.clip(1.0-np.abs(XX-cx)/max(hh,1),0,1)
    base = np.array(DRESS[:3],float); hi = np.array(DRESS_HI[:3],float)
    fill[...,:3] = (base[None,None,:]*(1-shade[...,None]*0.5)
                    + hi[None,None,:]*(shade[...,None]*0.5)).astype(np.uint8)
    fill[...,3] = 255
    restore = erased & torso
    out[restore] = fill[restore]
    # gold waist trim across restored torso (front/back), shoulder caps skin
    im = Image.fromarray(out); dr = ImageDraw.Draw(im)
    for sh,el,ha,_ in arms:
        if torso[int(sh[1]),int(sh[0])]:
            dr.ellipse([sh[0]-15,sh[1]-14,sh[0]+15,sh[1]+16],fill=SKIN_SH)
    return np.array(im)


PANEL_CX = {"s":258,"se":285,"e":262,"ne":282,"n":258,"nw":244,"w":250,"sw":228}

LINING = col((46,34,58))   # plum lining, not scarf-purple dominant
def _panel(dr, pts, fill, hi_side=1):
    """One cloth panel: fill, fold shading, lining inner edge, gold hem."""
    dr.polygon(pts, fill=fill, outline=OUTLINE, width=2)
    cxm = sum(q[0] for q in pts)/len(pts)
    # vertical fold lines following panel taper
    top_y = min(q[1] for q in pts); bot_y = max(q[1] for q in pts)
    for fx, colr, wd in ((-0.45, DRESS_HI, 3), (0.0, DRESS_SH, 5), (0.45, DRESS_HI, 2)):
        x_top = cxm + fx*44; x_bot = cxm + fx*16
        dr.line([(x_top, top_y+16), ((x_top+x_bot)/2+hi_side*4, (top_y+bot_y)/2),
                 (x_bot, bot_y-26)], fill=colr, width=wd)
    # paint strokes
    for i in range(5):
        y = top_y + 40 + i*((bot_y-top_y-90)//5)
        dr.line([(cxm-18+ (i%3)*9, y), (cxm-6+(i%3)*9, y+26)],
                fill=DRESS_HI, width=2)

def long_back_panels(body, d):
    """REBUILT back (cycle27): NO centre slab. Layered overlapping
    side + back panels: outer side panels longest, inner back panels
    offset/asymmetric, centre V gap over dark under-skirt (never skin),
    plum lining on inner edges, gold hems. Core stays clear above."""
    cx = PANEL_CX[d]
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    # under-skirt closing the centre (dark, recessed) - no skin window
    dr.polygon([(cx-64,388),(cx+64,388),(cx+40,600),(cx,640),(cx-40,600)],
               fill=DRESS_SH, outline=OUTLINE, width=2)
    for i in range(6):  # under-skirt fold shading
        x = cx-44+i*18
        dr.line([(x,404),(cx+(x-cx)*0.45,612)], fill=BOOT_DK, width=4)
        dr.line([(x+6,404),(cx+(x-cx)*0.45+5,600)], fill=DRESS, width=2)
    # outer side panels (longest, wrap from hips)
    for sgn in (-1, 1):
        pts = [(cx+sgn*92,396),(cx+sgn*46,408),(cx+sgn*52,540),
               (cx+sgn*66,664),(cx+sgn*94,548)]
        _panel(dr, pts, col((46,42,56)), hi_side=sgn)
        dr.line([(cx+sgn*52,540),(cx+sgn*66,664)], fill=LINING, width=5)
        dr.line([(cx+sgn*94,548),(cx+sgn*66,664)], fill=GOLD_DK, width=3)
        dr.line([(cx+sgn*92,404),(cx+sgn*48,416)], fill=GOLD_DK, width=4)
    # inner back panels: overlap side panels, asymmetric tips, centre gap
    for sgn, tip_y, tip_x in ((-1, 618, 30), (1, 592, 38)):
        pts = [(cx+sgn*58,392),(cx+sgn*10,402),(cx+sgn*14,512),
               (cx+sgn*tip_x,tip_y),(cx+sgn*60,516)]
        _panel(dr, pts, col((34,30,44)), hi_side=-sgn)
        dr.line([(cx+sgn*14,512),(cx+sgn*tip_x,tip_y)], fill=LINING, width=5)
        dr.line([(cx+sgn*60,516),(cx+sgn*tip_x,tip_y)], fill=GOLD_DK, width=3)
        dr.line([(cx+sgn*58,400),(cx+sgn*12,410)], fill=GOLD, width=3)
    # waist sash band joining panels to torso (covers top joins)
    dr.polygon([(cx-88,386),(cx+88,386),(cx+72,420),(cx,434),(cx-72,420)],
               fill=DRESS, outline=OUTLINE, width=2)
    dr.line([(cx-88,394),(cx,408),(cx+88,394)], fill=GOLD_DK, width=4)
    dr.line([(cx-72,420),(cx,434),(cx+72,420)], fill=LINING, width=3)
    return np.array(im)

def back_torso_detail(body, d):
    """Upper-back anatomy around (not over) the spine core: trapezius,
    scapula shading, corset lacing either side of core, side wrap."""
    cx = PANEL_CX[d]
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    for sgn in (-1, 1):
        # scapula shadow + highlight crescent
        dr.polygon([(cx+sgn*16,196),(cx+sgn*58,210),(cx+sgn*52,286),
                    (cx+sgn*20,306)], fill=DRESS_SH)
        dr.line([(cx+sgn*52,214),(cx+sgn*46,282)], fill=DRESS_HI, width=4)
        dr.line([(cx+sgn*24,204),(cx+sgn*54,216)], fill=DRESS_HI, width=3)
        # corset lacing crosses beside core column
        for i in range(4):
            y = 258 + i*30
            dr.line([(cx+sgn*20,y),(cx+sgn*40,y+16)], fill=GOLD_DK, width=2)
            dr.line([(cx+sgn*40,y),(cx+sgn*20,y+16)], fill=GOLD_DK, width=2)
        # side wrap seam
        dr.line([(cx+sgn*62,220),(cx+sgn*54,340),(cx+sgn*66,392)],
                fill=OUTLINE, width=3)
        dr.line([(cx+sgn*58,224),(cx+sgn*50,338)], fill=DRESS_HI, width=2)
    # spine groove above/below core (core layer sits on top, consistent)
    dr.line([(cx,168),(cx,176)], fill=DRESS_SH, width=5)
    dr.line([(cx,246),(cx,386)], fill=BOOT_DK, width=5)
    dr.line([(cx-4,250),(cx-4,382)], fill=DRESS_HI, width=2)
    return np.array(im)

def paint_scarf_ribbon(dr, path, w0, w1):
    """Full scarf tail ribbon along path: tapered, fold stripes,
    fringe-point tip. Painted ONLY into scarf layer."""
    n = len(path)
    left, right = [], []
    for i, pt in enumerate(path):
        t = i/(n-1)
        wdt = (w0+(w1-w0)*t)/2
        q = path[min(i+1, n-1)]; r = path[max(i-1, 0)]
        u = _unit((q[0]-r[0], q[1]-r[1])); perp = (-u[1], u[0])
        left.append(_add(pt, perp, -wdt)); right.append(_add(pt, perp, wdt))
    dr.polygon(left+right[::-1], fill=col((50,34,76)), outline=col((36,22,58)), width=2)
    # fold stripes along length
    for frac, colr, wd in ((-0.55, col((42,28,66)), 4), (-0.15, col((50,34,76)), 4),
                           (0.3, col((42,28,66)), 3), (0.62, col((76,52,108)), 2)):
        pts = []
        for i, pt in enumerate(path):
            t = i/(n-1); wdt = (w0+(w1-w0)*t)/2
            q = path[min(i+1, n-1)]; r = path[max(i-1, 0)]
            u = _unit((q[0]-r[0], q[1]-r[1])); perp = (-u[1], u[0])
            pts.append(_add(pt, perp, frac*wdt))
        dr.line(pts, fill=colr, width=wd)
    # cross folds
    for i in range(1, n-1):
        dr.line([left[i], right[i]], fill=col((42,28,66)), width=2)
    # pointed fringe tip
    tip = path[-1]; u = _unit((tip[0]-path[-2][0], tip[1]-path[-2][1]))
    perp = (-u[1], u[0])
    for off in (-0.7, 0.0, 0.7):
        base = _add(tip, perp, off*w1/2)
        dr.polygon([_add(base, perp, -4), _add(base, perp, 4),
                    _add(base, u, 26-abs(off)*10)], fill=col((42,28,66)))

# full scarf tail paths per dir (neck -> tip), in scarf layer only.
# Back tails offset to viewer-left so spine core stays visible.
SCARF_TAIL = {
 "s":  [(332,190),(354,290),(358,410),(348,520),(338,600)],
 "se": [(352,196),(374,300),(378,420),(368,530),(358,604)],
 "e":  [(230,196),(196,290),(176,410),(178,530),(192,626)],
 "ne": [(252,196),(234,300),(226,430),(224,550),(232,632)],
 "n":  [(230,196),(216,300),(210,430),(212,550),(222,632)],
 "nw": [(218,196),(202,300),(196,430),(196,550),(204,632)],
 "w":  [(282,196),(316,290),(336,410),(334,530),(320,626)],
 "sw": [(196,196),(172,300),(162,420),(164,530),(176,606)],
}
def full_scarf(scarf, d):
    """Reconstruct COMPLETE scarf in scarf layer: existing wrap kept,
    full tail ribbon painted (connected to wrap), no truncation."""
    scarf = scarf.copy(); scarf[YY > 252] = 0  # drop occluded fragments
    im = Image.fromarray(scarf); dr = ImageDraw.Draw(im)
    path = SCARF_TAIL[d]
    paint_scarf_ribbon(dr, [path[0], path[1]], 36, 32)
    paint_scarf_ribbon(dr, path, 32, 16)
    return np.array(im)

def extract_panel(body, d):
    """Idle-length gown panels from clean base (dark dress, y462-672,
    lateral zones + back centre panel; boots/hands excluded)."""
    cx = PANEL_CX[d]
    rgb = body[...,:3].astype(int)
    dark = (body[...,3] > 0) & (rgb.max(2) < 95)
    zone = (YY >= 462) & (YY <= 674)
    if d == "e":
        zone &= (XX <= 214) | (XX >= 282)
    elif d == "w":
        zone &= (XX >= 298) | (XX <= 230)
    elif d in ("n", "ne", "nw"):
        zone &= (np.abs(XX-cx) >= 56) | ((np.abs(XX-cx) < 56) & (YY <= 556))
    else:
        zone &= np.abs(XX-cx) >= 56
    panel = np.zeros_like(body); m = dark & zone
    filled = ndimage.binary_closing(m, structure=np.ones((9,9),bool)) & zone
    filled = ndimage.binary_fill_holes(filled) & zone
    panel[filled] = DRESS + (0,) if len(DRESS)==3 else DRESS
    panel[m] = body[m]
    return panel

def paste_panel(body, panel, dx=0, dy=0, lag=0):
    """Paste idle gown panel over repainted legs; lag shears lower rows
    horizontally (fabric sway) while top stays joined to waist."""
    out = body.copy()
    for y in range(H):
        sy = y - dy
        if not (0 <= sy < H): continue
        row_dx = int(round(dx + lag*max(0, sy-462)/212.0))
        src = panel[sy]; m = src[...,3] > 0
        if not m.any(): continue
        xs = np.where(m)[0]; tx = xs + row_dx
        ok = (tx >= 0) & (tx < W)
        out[y, tx[ok]] = src[xs[ok]]
    return out

def erase_legs_central(body, d):
    """Erase only central leg/boot zone; gown panels + dress point stay."""
    cx = PANEL_CX[d]; out = body.copy()
    if d == "e":   out[462:GROUND, 206:282] = 0
    elif d == "w": out[462:GROUND, 230:306] = 0
    else:          out[486:GROUND, cx-84:cx+84] = 0
    return out

# ---------- cleaned identity base (cycle25-A idle) ----------
def clean_base(d):
    src = {k: load(os.path.join(SRC,"idle",d,"layers",
           f"elyra_idle_{d}_f0_{k}_512x768.png")) for k in MC}
    body, scarf, halo = src["body"].copy(), src["scarf"].copy(), src["halo"].copy()
    core = src["core"].copy() if d in ("n","ne","nw") else np.zeros((H,W,4),np.uint8)
    # scarf layer ONLY scarf: purple-dominant pixels, ghost removed
    rgb = scarf[...,:3].astype(int)
    purple = (scarf[...,3]>0) & (rgb[...,2]>rgb[...,0]+18) & (rgb[...,2]>=rgb[...,1]+18)
    scarf[~purple] = 0
    # FULL scarf in scarf layer (cycle27): complete tail, no truncation,
    # single connected wrap+tail; body carries no scarf ribbon.
    scarf = full_scarf(scarf, d)
    # back rebuilt: layered side/back panels, no centre slab, core clear
    if d in ("n","ne","nw"):
        body = back_torso_detail(long_back_panels(body, d), d)
    for arr,min_sz in ((scarf,350),(body,400)):
        op = arr[...,3] > 0
        lab,n = ndimage.label(op)
        if n > 1:
            sizes = ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
            keep = np.argmax(sizes)+1
            drop = np.isin(lab,[i+1 for i,sz in enumerate(sizes)
                                if sz < min_sz and i+1 != keep])
            arr[drop] = 0
    return {"body":body,"core":core,"scarf":scarf,"halo":halo,
            "weapon":np.zeros((H,W,4),np.uint8),
            "effects":np.zeros((H,W,4),np.uint8)}
BASE = {d: clean_base(d) for d in DIRS}
PANELS = {d: extract_panel(BASE[d]["body"], d) for d in DIRS}
def base(d): return {k: v.copy() for k,v in BASE[d].items()}

# ================= IDLE: visible breathing =================
for d in DIRS:
    if not want("idle"): continue
    cx = TORSO[d][0]
    for f,b in enumerate((0.0,0.55,1.0,0.45)):
        layers = base(d)
        # SHARED arm system in idle too (cycle27): erase identity-base
        # arms, repaint both with same paint_arm as walk/hurt/death.
        # Back dirs: elbows out, hands clear of panels (visible arms).
        _body = erase_arms(layers["body"], d); _orig = _body.copy()
        _arms = ARMS_IDLE[d]
        if d in ("e","w"):
            sgn = 1 if d=="e" else -1
            sh,el,ha,_ = _arms[0]
            # far arm behind torso: darker, offset back, hand visible
            _body = paint_arm(_body,(sh[0]-sgn*26,sh[1]+8),
                              (el[0]-sgn*34,el[1]+6),(ha[0]-sgn*38,ha[1]+2),
                              dark=True,curl=14,thumb_side=sgn)
            # original torso re-covers far-arm upper part; far forearm/
            # hand peeking outside silhouette stays visible
            _m = _orig[...,3] > 0; _body[_m] = _orig[_m]
            _body = paint_arm(_body,sh,el,ha,dark=False,curl=14,
                              thumb_side=-sgn)
        else:
            order = [0,1] if d in ("s","se","ne","n") else [1,0]
            for ai in order:
                sh,el,ha,_ = _arms[ai]
                if d in ("n","ne","nw"):  # elbows out, hands off panels
                    out = -1 if ai==0 else 1
                    el = (el[0]+out*14, el[1]); ha = (ha[0]+out*18, ha[1]+6)
                _body = paint_arm(_body,sh,el,ha,dark=(ai==order[0]),
                                  curl=14,thumb_side=(-1 if ai==0 else 1))
        # drop detached body fragments (segmentation tears, MC4)
        _op = _body[...,3] > 0; _lab,_n = ndimage.label(_op)
        if _n > 1:
            _sizes = ndimage.sum(np.ones_like(_lab),_lab,range(1,_n+1))
            _keep = np.argmax(_sizes)+1
            _drop = np.isin(_lab,[i+1 for i,sz in enumerate(_sizes)
                                   if sz < 2000 and i+1 != _keep])
            _body = _body.copy(); _body[_drop] = 0
        layers["body"] = _body
        rise = 7*b
        for k in ("body","core"):
            layers[k] = warp(layers[k],
                lambda y,b=b: 3*b*taper(y,300,560),          # skirt sway
                lambda y,b=b,rise=rise: -rise*taper(y,300,475),
                cx=cx,
                expand_of_y=lambda y,b=b: 0.038*b*math.exp(-((y-262)/95)**2))
        layers["scarf"] = warp(layers["scarf"],
            lambda y,b=b: (2*b*taper(y,260,470) + 6*b*(1-taper(y,280,520))),
            lambda y,b=b,rise=rise: -rise*taper(y,280,460), cx=cx)
        layers["halo"] = shift(layers["halo"],int(round(2*b)),-int(round(6*b)))
        if d in ("e","w"):
            # far leg offset behind near leg (darker, shifted back 36px,
            # composited UNDER body so gown panel occludes its top)
            sgn = 1 if d == "e" else -1
            far = np.zeros((H,W,4),np.uint8)
            hipx = 252 if d == "e" else 260
            far = paint_leg(far,(hipx-sgn*30,478),(hipx-sgn*38,602),
                            (hipx-sgn*40,704),GROUND-1,sgn*1.0,"flat",
                            dark=True,scale=0.94,boot_frac=0.16)
            under = far.copy(); m = layers["body"][...,3] > 0
            under[m] = layers["body"][m]; layers["body"] = under
        emit("idle",d,f,layers,ground_align=True)
    POSE[f"idle_{d}"] = {"breath_rise_px":[0,3.85,7,3.15]}

# ================= WALK =================
GAIT = [( 1.00,0.00,"contact", 8,34),( 0.55,0.00,"flat",15,32),
        ( 0.00,0.00,"flat", 7,32),(-0.55,0.00,"heel",19,48),
        (-1.00,0.10,"toe",27,64),(-0.45,1.00,"swing",46,38),
        ( 0.15,0.85,"swing",36,38),( 0.75,0.35,"swing",15,36)]
WALKCFG = {  # hips(L,R), stride A, lift, toe, leg erase box, min foot sep
 "s": ((214,298),16,64,0.35,(166,462,346,768),52),
 "n": ((214,298),16,64,-0.35,(166,462,346,768),52),
 "se":((220,300),44,44,1.0,(170,462,350,768),88),
 "sw":((212,292),44,44,-1.0,(162,462,342,768),88),
 "ne":((220,300),44,44,1.0,(170,462,350,768),88),
 "nw":((212,292),44,44,-1.0,(162,462,342,768),88),
 "e": ((238,254),88,46,1.0,(136,462,380,768),100),
 "w": ((258,274),88,46,-1.0,(132,462,376,768),100),
}
for d in DIRS:
    if not want("walk"): continue
    (hipLx,hipRx),A,L,toe,box,min_sep = WALKCFG[d]
    fwd = 1 if toe>=0 else -1
    cx = TORSO[d][0]
    hand_xs = []
    for f in range(8):
        layers = base(d)
        phase = f/8*2*math.pi
        # front/back: real WEIGHT SHIFT over stance leg (sway 13px,
        # shoulder counter-tilt via y-gradient), not a flat shuffle
        sway_amp = 13 if d in ("s","n") else 7
        sway = int(round(sway_amp*math.sin(phase)))*(-1 if d in ("w","sw","nw") else 1)
        bob = (0,-2,-4,-2,0,-2,-4,-2)[f]
        tilt = -0.55*sway if d in ("s","n") else 0.0
        for k in ("body","core","scarf"):
            layers[k] = warp(layers[k],
                lambda y,sway=sway,tilt=tilt: sway*(0.35+0.65*taper(y,470,680))
                    + tilt*max(0.0,(430-y))/430.0,
                lambda y,bob=bob: bob*taper(y,430,560), cx=cx)
        layers["halo"] = shift(layers["halo"],sway,bob)
        body = erase_arms(layers["body"],d,arms=[((sh[0]+sway,sh[1]+bob),(el[0]+sway,el[1]+bob),(ha[0]+sway,ha[1]+bob),leg) for sh,el,ha,leg in ARMS_IDLE[d]])
        body = erase_legs_central(body, d)
        leg_dx = [GAIT[(f+4*leg)%8][0] for leg in range(2)]
        # feet first: enforce separation ALL frames
        feet = []
        for leg in range(2):
            hipx = (hipLx if leg==0 else hipRx)+sway
            if d in ("s","n"):
                liftf0 = GAIT[(f+4*leg)%8][1]
                # swing foot lifts and crosses in toward centre line;
                # stance foot plants wide under shifted weight
                footx = hipx + (14 if leg==0 else -14)*leg_dx[leg] \
                        + (26 if leg==0 else -26)*liftf0
            else:
                footx = hipx + fwd*A*leg_dx[leg] + (-12 if leg==0 else 12)
            feet.append(footx)
        if abs(feet[1]-feet[0]) < min_sep:
            mid = (feet[0]+feet[1])/2; sgn = 1 if feet[1]>=feet[0] else -1
            feet[0] = mid-sgn*min_sep/2; feet[1] = mid+sgn*min_sep/2
        # arms: far first, FULL counter-swing
        arms = ARMS_IDLE[d]
        order_arm = list(range(len(arms)))
        if d in ("se","ne","n","s"): order_arm = [0,1][:len(arms)]
        if d in ("sw","nw"): order_arm = [1,0]
        def arm_pose(ai):
            # anatomical segments: upper 108, forearm+palm 112 (idle length)
            sh,el,ha,leg = arms[ai]
            sh2 = (sh[0]+sway,sh[1]+bob)
            counter = -leg_dx[leg]      # arm opposite same-side leg
            if d in ("s","n"):
                out = -1 if ai==0 else 1
                elbow = (sh2[0]+out*28, sh2[1]+104)
                # forward swing foreshortens forearm toward viewer
                hand = (elbow[0]+out*(12-6*counter),
                        elbow[1]+104-32*max(0,counter)+4*max(0,-counter))
            else:
                swing = math.radians(36*counter)
                elbow = (sh2[0]+fwd*108*math.sin(swing),
                         sh2[1]+108*math.cos(swing))
                fore = swing + math.radians(17)   # elbow bend forward
                hand = (elbow[0]+fwd*112*math.sin(fore),
                        elbow[1]+112*math.cos(fore))
            return sh2,elbow,hand
        def thumb_for(ai):
            return -1 if (ai == 0 or d == "e") else 1
        # far arm behind legs, near arm after legs
        far_ai = order_arm[0]; near_ai = order_arm[-1]
        if len(arms)>1:
            sh2,el2,ha2 = arm_pose(far_ai)
            body = paint_arm(body,sh2,el2,ha2,dark=True,curl=12,
                             thumb_side=thumb_for(far_ai))
            hand_xs.append(round(ha2[0],1))
        order_leg = [0,1] if d in ("e","se","ne","s") else [1,0]
        for leg in order_leg:
            kk = (f+4*leg)%8
            dxf,liftf,state,bend,ank_rise = GAIT[kk]
            hipx = (hipLx if leg==0 else hipRx)+sway
            # pelvic tilt: swing-side hip drops, stance hip hikes
            hip_y = 472+bob + (10*liftf if d in ("s","n") else 0)
            hip = (hipx,hip_y)
            footx = feet[leg]
            if d in ("s","n"):
                scale = 1.07 if dxf>0.3 else (0.94 if dxf<-0.3 else 1.0)
                if d=="n": scale = 2.0-scale
                scale *= 1.0+0.06*liftf  # lifted leg toward viewer (s)
                # knee RAISED + out on swing, straight column on stance
                knee = ((hipx+footx)/2+(bend*0.45 if leg else -bend*0.45)
                        + (20 if leg else -20)*liftf,
                        602+bob-liftf*58)
            else:
                scale = 0.94 if leg==order_leg[0] else 1.03
                knee = ((hipx+footx)/2+fwd*bend, 604+bob-liftf*28)
            sole = GROUND-1-int(round(L*liftf))
            if d in ("s","n") and liftf > 0.3:
                state = "toe"   # pointed boot, toe trailing down
                ank_rise = 58
            ankle = (footx,sole-ank_rise)
            toe_d = toe if d not in ("s","n") else (0.4 if leg else -0.4)
            body = paint_leg(body,hip,knee,ankle,sole,toe_d,state,
                             dark=(leg==order_leg[0]),scale=scale,
                             boot_frac=0.20)
        # gown panels restored to idle length over legs, fabric lag
        body = paste_panel(body, PANELS[d], dx=sway, dy=bob,
                           lag=int(round(11*math.sin(phase-0.9))))
        sh2,el2,ha2 = arm_pose(near_ai)
        body = paint_arm(body,sh2,el2,ha2,dark=False,curl=12,
                         thumb_side=thumb_for(near_ai))
        hand_xs.append(round(ha2[0],1))
        layers["body"] = body
        emit("walk",d,f,layers,ground_align=True)
        POSE[f"walk_{d}_f{f}"] = {"foot_x":[round(v,1) for v in feet],
                                  "foot_sep":round(abs(feet[1]-feet[0]),1),
                                  "foot_lift_px":[int(round(L*GAIT[(f+4*leg)%8][1])) for leg in range(2)],
                                  "weight_shift_px":sway,
                                  "arm_len_near":arm_lengths(sh2,el2,ha2)}
    POSE[f"walk_{d}_hand_x_range"] = [min(hand_xs),max(hand_xs)]

# ================= HURT =================
FX = {"s":0,"se":0.7,"e":1,"ne":0.7,"n":0,"nw":-0.7,"w":-1,"sw":-0.7}
MOUTH = {"s":(265,142),"se":(330,140),"e":(289,141),"w":(223,141),"sw":(205,140)}
def paint_wince(body, d, dx_y, dy_y, intensity=1.0):
    """Hurt face: squeezed-shut eyes, slanted brows, grimace mouth.
    Back dirs have no visible face."""
    if d in ("n","ne","nw"): return body
    a = body.astype(int); op = a[...,3] > 0
    red = op & (a[...,0]>110) & (a[...,0]>a[...,1]+45) & (a[...,0]>a[...,2]+45) \
          & (YY>=78) & (YY<=140)
    lab, n = ndimage.label(red)
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    for i in range(1, n+1):
        ys, xs = np.where(lab == i)
        if len(xs) < 18: continue
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        cxm = (x0+x1)/2
        if intensity < 0.35:
            continue  # return frame: eyes reopened (identity eyes kept)
        dr.ellipse([x0-2,y0-2,x1+2,y1+2], fill=SKIN_SH)
        inward = 1 if cxm < 256 else -1
        # brow slanted down toward nose (pain), easing as she recovers
        dr.line([(x0-2,y0-7),(x1+2,y0-7+6*intensity*inward if inward>0 else y0-1)],
                fill=col((70,52,44)), width=3)
        # squeezed shut eye: short angled slash (half-open at settle)
        ym = (y0+y1)/2
        dr.line([(x0,ym-2*intensity),(x1,ym+3*intensity)], fill=OUTLINE, width=3)
        if intensity < 0.8:
            dr.ellipse([cxm-3,ym-2,cxm+3,ym+4], fill=col((160,40,36)))
    if intensity < 0.35:
        return np.array(im)
    mx, my = MOUTH[d]; mx += dx_y(142); my += dy_y(142)
    dr.ellipse([mx-11,my-5,mx+11,my+6], fill=SKIN_SH)
    g = 3*intensity
    pts = [(mx-10,my+1),(mx-5,my-g),(mx,my+1),(mx+5,my-g),(mx+10,my+1)]
    dr.line(pts, fill=col((122,60,52)), width=3)
    return np.array(im)
for d in DIRS:
    if not want("hurt"): continue
    cx,ht,hw,hh = TORSO[d]; fx = FX[d]
    clutch_ai = 1 if d in ("s","se","e","ne","n") and len(ARMS_IDLE[d])>1 else 0
    if d=="e": clutch_ai = 0
    side = 1 if clutch_ai==1 or d=="e" else -1
    for f in range(4):
        layers = base(d)
        S = (38,26,14,4)[f]  # impact -> settle -> recover -> return
        recoil_dx = -fx*S if fx else (-0.35*S if d=="s" else 0.35*S)
        def dx_y(y,S=S,recoil_dx=recoil_dx):
            # head thrown + tilted (top moves most), shoulders follow,
            # chest less, waist anchored: recoil through whole upper body
            if y < 190:
                return recoil_dx*(1.28 + 0.38*(190-y)/190.0)
            t = 1.02 if y < 265 else (0.78 if y < 340
                                      else 0.78*taper(y,340,480))
            return recoil_dx*t
        def dy_y(y,f=f):
            head = (-6,10,6,1)[f]  # impact head snaps back, settle tucks
            return head*(1.0 if y<180 else taper(y,180,340))  # chin tuck down
        for k in ("body","core","scarf"):
            layers[k] = warp(layers[k],dx_y,dy_y,cx=cx)
        # halo lags behind recoil, tilts
        layers["halo"] = affine(layers["halo"],YY>=0,(256,45),
                                (6 if recoil_dx<0 else -6)*(S/30),
                                (256+recoil_dx*1.3,45-4))
        # halo interior stays transparent: clear hair/body thrown into
        # the ring interior by recoil tilt (validator MC1/121 9.7)
        _hop = layers["halo"][...,3] > 0
        if _hop.any():
            _ys,_xs = np.where(_hop)
            _cx,_cy = (_xs.min()+_xs.max())/2, (_ys.min()+_ys.max())/2
            _rx = max(10,(_xs.max()-_xs.min())/2-13)
            _ry = max(6,(_ys.max()-_ys.min())/2-5)
            _inside = ((XX-_cx)/_rx)**2 + ((YY-_cy)/_ry)**2 < 0.80
            for _k in ("body","core","scarf"):
                layers[_k][_inside] = 0
        body = layers["body"]
        # erase BOTH original arms (capsule, transparent) + torso restore;
        # note warp moved arms: erase at warped positions
        warped_arms = []
        for sh,el,ha,leg in ARMS_IDLE[d]:
            warped_arms.append(((sh[0]+dx_y(sh[1]),sh[1]+dy_y(sh[1])),
                                (el[0]+dx_y(el[1]),el[1]+dy_y(el[1])),
                                (ha[0]+dx_y(ha[1]),ha[1]+dy_y(ha[1])),leg))
        body = erase_arms(body,d,arms=warped_arms)
        body = paint_wince(body, d, dx_y, dy_y, intensity=(1.0,0.9,0.55,0.15)[f])
        # braced staggered legs (recoil step back); gown panels stay
        body = erase_legs_central(body, d)
        hipL,hipR = WALKCFG[d][0]
        brace = (1.0,0.85,0.5,0.15)[f]
        if d in ("s","n"):
            feet = [cx-54,cx+54]; knees=[(cx-58,(600,618,610,604)[f]),(cx+58,(596,614,606,602)[f])]
            toes=[-0.4,0.4]
        else:
            back = -fx*62*brace; front = fx*30*brace
            feet = [hipL+back,hipR+front] if fx>0 else [hipL+front,hipR+back]
            knees = [((hipL+feet[0])/2+fx*16,(598,616,608,602)[f]),((hipR+feet[1])/2+fx*20,(594,612,604,600)[f])]
            toes = [toe if (toe:=WALKCFG[d][3]) else 0.4]*2
        order_leg = [0,1] if d in ("e","se","ne","s") else [1,0]
        for leg in order_leg:
            hipx = hipL if leg==0 else hipR
            body = paint_leg(body,(hipx,472),knees[leg],(feet[leg],704),
                             GROUND-1,toes[leg],"flat",
                             dark=(leg==order_leg[0]),scale=1.0,
                             boot_frac=0.20)
        body = paste_panel(body, PANELS[d], dx=int(round(dx_y(500))),
                           dy=0, lag=int(round(-fx*12*brace)))
        grip = (0.45,1.0,0.8,0.3)[f]  # hand flies in, grips, releases
        # trailing arm: shoulder dropped, thrown back, fingers spread open
        trail_len = None
        for ai,(sh,el,ha,leg) in enumerate(warped_arms):
            if ai==clutch_ai: continue
            sh = (sh[0]-fx*8*brace, sh[1]+9*brace)     # dropped shoulder
            elbow = (sh[0]+(-24 if ai==0 else 24)-fx*22*brace, sh[1]+104)
            hand_t = (elbow[0]-fx*32*brace+(-6 if ai==0 else 6),
                      elbow[1]+100)
            body = paint_arm(body,sh,elbow,hand_t,dark=(ai==0),curl=-8,
                             thumb_side=(-1 if ai==0 else 1),
                             connect_to=(cx+dx_y(210),sh[1]+6))
            trail_len = arm_lengths(sh,elbow,hand_t)
        # CLUTCH: shoulder RAISED, glove hand on STERNUM, fingers curled
        # gripping the dress (real fingers, no gold emblem)
        sh = warped_arms[clutch_ai][0]
        sh = (sh[0], sh[1]-13*grip)                     # raised shoulder
        hand_y = (300,252,262,316)[f]  # flies to sternum, grips, lowers
        hand_x_off = (34,12,16,40)[f] + (26 if d in ("n","ne","nw") else 0)
        hand = (cx+dx_y(hand_y)+side*hand_x_off, hand_y)
        elbow = (cx+dx_y(320)+side*(hh+(2 if d in ('e','w') else 16)),
                 (300 if d in ('e','w') else 314)-8*grip)
        body = paint_arm(body,sh,elbow,hand,dark=False,curl=(18,62,48,20)[f],
                         thumb_side=side,
                         connect_to=(cx+dx_y(210),sh[1]+6))
        layers["body"] = body
        layers["effects"] = np.zeros((H,W,4),np.uint8)
        emit("hurt",d,f,layers,ground_align=True)
        POSE[f"hurt_{d}_f{f}"] = {"stage":("impact","settle","recover","return")[f],
                                  "clutch_hand":[round(hand[0],1),hand[1]],
                                  "clutch_elbow":[round(elbow[0],1),round(elbow[1],1)],
                                  "clutch_arm_len":arm_lengths(sh,elbow,hand),
                                  "trail_arm_len":trail_len,
                                  "recoil_dx_head":round(dx_y(120),1),
                                  "recoil_dx_shoulder":round(dx_y(210),1)}

# ================= DEATH: 6-frame directional fall =================
# Head lands toward facing side (e/se/ne/s -> viewer right, w/sw/nw/n ->
# viewer left): fall direction reads per-direction, not one canned side.
FALL = {"s":1,"se":1,"e":1,"ne":1,"n":-1,"nw":-1,"w":-1,"sw":-1}
def fit_layers(layers,max_w=484):
    op = np.zeros((H,W),bool)
    for k in MC: op |= layers[k][...,3] > 0
    ys,xs = np.where(op); wdt = xs.max()-xs.min()+1
    if wdt <= max_w: return layers
    sc = max_w/wdt; nw,nh = int(W*sc),int(H*sc)
    out = {}
    for k in MC:
        im = Image.fromarray(layers[k]).resize((nw,nh),Image.NEAREST)
        o = np.zeros((H,W,4),np.uint8)
        o[H-nh:,(W-nw)//2:(W-nw)//2+nw] = np.array(im); out[k] = o
    return out
def shadow(di,half_w):
    eff = np.zeros((H,W,4),np.uint8); im = Image.fromarray(eff)
    ImageDraw.Draw(im).ellipse([256-half_w-di*4+di*2,712+di%3,256+half_w+di*4+di*2,736],
                               fill=col((34,34,44)))
    return np.array(im)
def pooled_gown(body, cxp, rx, ry=19):
    """Pooled gown cloth on ground: layered folds spreading from hips."""
    if rx <= 0: return body
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    cy = GROUND-ry+4
    dr.ellipse([cxp-rx,cy-ry,cxp+rx,cy+ry], fill=DRESS_SH, outline=OUTLINE, width=2)
    dr.ellipse([cxp-rx*0.78,cy-ry*0.8,cxp+rx*0.78,cy+ry*0.75], fill=DRESS)
    dr.ellipse([cxp-rx*0.52,cy-ry*0.62,cxp+rx*0.55,cy+ry*0.5], fill=col((46,42,56)))
    for i in range(7):
        x = cxp-rx*0.85+i*rx*0.28
        dr.arc([x-rx*0.16,cy-ry*0.9,x+rx*0.16,cy+ry*0.9], start=15, end=165,
               fill=DRESS_HI if i%2 else BOOT_DK, width=3)
    dr.arc([cxp-rx,cy-ry,cxp+rx,cy+ry], start=10, end=170, fill=GOLD_DK, width=3)
    dr.arc([cxp-rx*0.7,cy-ry*0.75,cxp+rx*0.7,cy+ry*0.7], start=20, end=160,
           fill=LINING, width=4)
    return np.array(im)
def pooled_scarf(scarf, neck, cxp, rx, sx):
    """Full scarf ending pooled on ground beside torso (scarf layer):
    ribbon from neck down into layered fold pool, connected."""
    if rx <= 0: return scarf
    im = Image.fromarray(scarf); dr = ImageDraw.Draw(im)
    cy = GROUND-20
    path = [neck, ((neck[0]+cxp)/2+sx*18, (neck[1]+cy)/2), (cxp, cy-14)]
    paint_scarf_ribbon(dr, path, 34, 24)
    for i,(fx,fy,fr,colr) in enumerate(((-0.62,2,0.42,PURPLE_DK),(-0.2,-4,0.5,col((50,34,76))),
                                        (0.28,1,0.46,PURPLE_DK),(0.66,4,0.34,col((50,34,76))),
                                        (0.02,-9,0.34,col((58,38,84))))):
        ex,ey,er = cxp+fx*rx, cy+fy, fr*rx
        dr.ellipse([ex-er,ey-15,ex+er,ey+15], fill=colr,
                   outline=col((36,22,58)), width=2)
        dr.arc([ex-er*0.7,ey-11,ex+er*0.7,ey+11], start=15, end=165,
               fill=PURPLE_HI if i%2 else PURPLE_DK, width=3)
    return np.array(im)

for d in DIRS:
    if not want("death"): continue
    sx = FALL[d]; cx,ht,hw,hh = TORSO[d]; hip0 = (cx,400)
    toe = 1 if d in ("e","se","ne") else -1
    di = DIRS.index(d)
    clean = base(d)
    clean["body"] = erase_legs_central(erase_arms(clean["body"],d), d)
    waist_src, chest_src = (cx,362), (cx,262)
    def torso_layers(hip, ang_hip, ang_chest, ang_head, scale=1.0):
        waist_dest = _add(hip, _rot((waist_src[0]-hip0[0],
                                     waist_src[1]-hip0[1]), ang_hip), scale)
        chest_dest = _add(waist_dest, _rot((chest_src[0]-waist_src[0],
                                            chest_src[1]-waist_src[1]),
                                           ang_chest), scale)
        layers = {}
        a = clean["body"]; out = np.zeros((H,W,4),np.uint8)
        out = paste_over(out, affine(a,(YY>=322),hip0,ang_hip,hip,scale=scale))
        out = paste_over(out, affine(a,(YY>=235)&(YY<455),waist_src,
                                     ang_chest,waist_dest,scale=scale))
        out = paste_over(out, affine(a,(YY<305),chest_src,
                                     ang_head,chest_dest,scale=scale))
        layers["body"] = out
        # core CONSISTENT: same segments riding chest; as spine folds
        # prone, two further spine segments show toward waist (core
        # stays on the spine line, never floats off-body)
        core = affine(clean["core"], YY>=0, chest_src,
                      ang_head, chest_dest, scale=scale)
        if d in ("n","ne","nw"):
            core = shift(core, int(round((cx-258)*0.6)), 0)
            op = core[...,3] > 0
            if op.any() and abs(ang_head) > 48:
                ys,xs = np.where(op); cc = (xs.mean(), ys.mean())
                u = _unit((hip[0]-cc[0], hip[1]-cc[1]))
                im = Image.fromarray(core); dr = ImageDraw.Draw(im)
                for dist, r in ((42,11),(84,10),(126,9),(168,8)):
                    cpt = _add(cc, u, dist*scale)
                    dr.ellipse([cpt[0]-r,cpt[1]-r*0.8,cpt[0]+r,cpt[1]+r*0.8],
                               fill=CORE_DK, outline=GOLD_DK, width=2)
                    dr.ellipse([cpt[0]-r*0.62,cpt[1]-r*0.5,cpt[0]+r*0.62,cpt[1]+r*0.5],
                               fill=CORE)
                    dr.ellipse([cpt[0]-3,cpt[1]-3,cpt[0]+3,cpt[1]+3], fill=CORE_HI)
                core = np.array(im)
        layers["core"] = core
        # FULL scarf: wrap rides head; tail re-draped under gravity in
        # stage loop (rigid-rotated tail = stiff arch, cycle27 fix)
        a = clean["scarf"]
        layers["scarf"] = affine(a,(YY<300),chest_src,ang_head,
                                 chest_dest,scale=scale)
        layers["weapon"] = np.zeros((H,W,4),np.uint8)
        return layers, waist_dest, chest_dest
    def pt_upper(pt, chest_dest, ang_head, scale=1.0):
        return _add(chest_dest, _rot((pt[0]-chest_src[0],pt[1]-chest_src[1]),
                                     ang_head), scale)
    def shoulder_pt(chest_dest, ang_head, ai, scale=1.0):
        sh = ARMS_IDLE[d][ai][0] if ai < len(ARMS_IDLE[d]) else ARMS_IDLE[d][0][0]
        return pt_upper(sh, chest_dest, ang_head, scale)
    def sash(body,hip,ang):
        im = Image.fromarray(body); dr = ImageDraw.Draw(im)
        c = math.cos(math.radians(ang)); s = math.sin(math.radians(ang))
        def rp(lx,ly): return (hip[0]+c*lx-s*ly, hip[1]+s*lx+c*ly)
        pts = [rp(-hh-4,-8),rp(hh+4,-8),rp(hh-12,34),rp(0,52),rp(-hh+12,34)]
        dr.polygon(pts,fill=DRESS,outline=OUTLINE,width=2)
        dr.line([rp(-hh-4,-2),rp(0,12),rp(hh+4,-2)],fill=GOLD_DK,width=4)
        dr.line([rp(-hh+12,34),rp(0,52),rp(hh-12,34)],fill=LINING,width=3)
        return np.array(im)
    def halo_at(layers,center,tilt):
        center = (min(max(center[0],78),434), max(center[1],38))
        layers["halo"] = affine(clean["halo"],YY>=0,(256,45),tilt,center)
        return layers, center
    two = len(ARMS_IDLE[d]) > 1
    # stage table: hip, spine angs(hip,chest,head), scale, pool rx,
    # shadow half-w. 6 frames: stagger/kneel/hip-drop/elbow/prone/pooled
    STAGES = [
        ((256+sx*8,478),  (sx*8, sx*22, sx*38),  1.00, 0,   118),
        ((256+sx*14,545), (sx*14,sx*36, sx*56),  1.00, 46,  152),
        ((256+sx*10,600), (sx*26,sx*50, sx*72),  0.96, 92,  182),
        ((256-sx*6,628),  (sx*42,sx*66, sx*88),  0.92, 132, 204),
        ((256-sx*22,648), (sx*56,sx*78, sx*98),  0.88, 168, 222),
        ((256-sx*28,656), (sx*62,sx*84, sx*104), 0.86, 188, 232),
    ]
    for f,(hip,angs,PSC,pool_rx,shadow_w) in enumerate(STAGES):
        layers, waist_d, chest_d = torso_layers(hip, *angs, scale=PSC)
        body = pooled_gown(layers["body"], hip[0]-sx*30, pool_rx)
        head = pt_upper((cx,92),chest_d,angs[2],PSC)
        neck = pt_upper((cx,168),chest_d,angs[2],PSC)
        sh = shoulder_pt(chest_d,angs[2],-1,PSC)
        sh2 = shoulder_pt(chest_d,angs[2],0,PSC) if two else None
        if f == 0:      # stagger: knees buckle, reach + clutch
            legA = ((hip[0]-42,492),(hip[0]-62+sx*30,606),(hip[0]-50,704))
            legB = ((hip[0]+42,492),(hip[0]+68+sx*22,596),(hip[0]+60,704))
            elbow = (sh[0]+sx*40,sh[1]+100); hand = (elbow[0]+sx*34,elbow[1]+104)
            curl = 24
        elif f == 1:    # kneel: shin folded back, planted leg bent
            legA = ((hip[0]-sx*34,558),(hip[0]-sx*106,610),(hip[0]-sx*98,704))
            legB = ((hip[0]+sx*34,558),(hip[0]+sx*64,700),(hip[0]-sx*90,718))
            elbow = (sh[0]+sx*54,sh[1]+92)
            tgt = (elbow[0]+sx*14,712)
            hand = _add(elbow,_unit((tgt[0]-elbow[0],tgt[1]-elbow[1])),112)
            curl = 30
        elif f == 2:    # hip-drop side-sit: support arm straight
            legA = ((hip[0]-sx*20,622),(hip[0]-sx*122,664),(hip[0]-sx*190,714))
            legB = ((hip[0]+sx*30,614),(hip[0]+sx*86,586),(hip[0]+sx*52,706))
            elbow = (sh[0]+sx*58,sh[1]+84)
            tgt = (elbow[0]+sx*20,716)
            hand = _add(elbow,_unit((tgt[0]-elbow[0],tgt[1]-elbow[1])),112)
            curl = 36
        elif f == 3:    # elbow collapse: forearm on ground, crumple
            legA = ((hip[0]-sx*16,646),(hip[0]-sx*124,682),(hip[0]-sx*196,716))
            legB = ((hip[0]+sx*22,634),(hip[0]-sx*72,664),(hip[0]-sx*30,720))
            elbow = (sh[0]+sx*66,sh[1]+76); hand = (elbow[0]-sx*72,elbow[1]+66)
            curl = 52
        elif f == 4:    # prone settle: near arm reaching past head
            legA = ((hip[0]-sx*16,664),(hip[0]-sx*120,690),(hip[0]-sx*202,710))
            legB = ((hip[0]+sx*8,642),(hip[0]-sx*92,630),(hip[0]-sx*78,706))
            elbow = (sh[0]+sx*64,sh[1]+52); hand = (elbow[0]+sx*78,elbow[1]+62)
            curl = 16
        else:           # final pooled: limbs separated, fingers relaxed
            legA = ((hip[0]-sx*16,668),(hip[0]-sx*122,692),(hip[0]-sx*208,712))
            legB = ((hip[0]+sx*8,644),(hip[0]-sx*96,630),(hip[0]-sx*72,718))
            elbow = (sh[0]+sx*62,sh[1]+58); hand = (elbow[0]+sx*82,elbow[1]+58)
            curl = 10
        body = paint_leg(body,*legA,GROUND-1,-sx if f>=2 else -0.4,
                         "flat" if f<2 else "point",dark=True,boot_frac=0.20)
        body = paint_leg(body,*legB,GROUND-1,-sx if f>=3 else (0.4 if f==0 else -sx),
                         "flat" if f<1 else ("toe" if f<4 else "point"),
                         boot_frac=0.20)
        body = sash(body,waist_d,angs[1])
        body = paint_arm(body,sh,elbow,hand,curl=curl,thumb_side=-sx)
        elb_ang = joint_angle(sh,elbow,hand)
        elb2_ang = None; hand2 = None
        if two:
            if f <= 2:   # clutch chest, crumpling
                el2 = (sh2[0]-sx*34,sh2[1]+100)
                hand2 = pt_upper((cx,258),chest_d,angs[2],PSC)
                c2 = 58
            else:        # far arm bent at waist, hand clear of near arm
                el2 = (sh2[0]-sx*58,sh2[1]+70)
                hand2 = (hip[0]-sx*44,hip[1]+52)
                c2 = 44
            body = paint_arm(body,sh2,el2,hand2,dark=True,curl=c2,thumb_side=sx)
            elb2_ang = joint_angle(sh2,el2,hand2)
        layers["body"] = body
        # full-length scarf tail draping from neck under gravity,
        # ending pooled (scarf layer only, connected to wrap)
        _im = Image.fromarray(layers["scarf"]); _dr = ImageDraw.Draw(_im)
        _drop = min(440, max(70, 716-neck[1]))
        _path = [neck,
                 (neck[0]+sx*38, neck[1]+_drop*0.30),
                 (neck[0]+sx*30, neck[1]+_drop*0.62),
                 (neck[0]-sx*6,  neck[1]+_drop*0.88),
                 (neck[0]+sx*14, neck[1]+_drop)]
        paint_scarf_ribbon(_dr, _path, 30, 16)
        layers["scarf"] = np.array(_im)
        if pool_rx:
            layers["scarf"] = pooled_scarf(layers["scarf"],
                                           (neck[0]+sx*14, neck[1]+_drop),
                                           hip[0]-sx*6, int(pool_rx*0.5), sx)
        if f <= 2:
            halo_c = (head[0]+sx*(10+6*f), head[1]-(58-8*f))
            tilt = sx*(14+8*f)
        elif f == 3:
            halo_c = (head[0]+sx*58, head[1]+6); tilt = sx*38
        else:  # halo fallen BESIDE head on ground, clear of neck
            halo_c = (head[0]-sx*8, 720); tilt = sx*8
        layers, halo_c = halo_at(layers, halo_c, tilt)
        layers["effects"] = shadow(di, shadow_w)
        emit("death",d,f,fit_layers(layers),ground_align=True,center_x=1.0)
        POSE[f"death_{d}_f{f}"] = {
            "stage":("stagger","kneel","hip_drop","elbow_collapse",
                     "prone_settle","pooled_final")[f],
            "head":[round(head[0]),round(head[1])],
            "spine_angs":list(angs),
            "knee_ang_A":joint_angle(*legA),"knee_ang_B":joint_angle(*legB),
            "elbow_ang":elb_ang,"elbow2_ang":elb2_ang,
            "ankle_sep":round(math.hypot(legA[2][0]-legB[2][0],
                                         legA[2][1]-legB[2][1]),1),
            "hand_sep":round(math.hypot(hand[0]-hand2[0],hand[1]-hand2[1]),1) if hand2 else None,
            "pool_rx":pool_rx,
            "halo_center":[round(halo_c[0]),round(halo_c[1])],
            "halo_head_dist":round(math.hypot(halo_c[0]-head[0],
                                              halo_c[1]-head[1]),1),
            "fall_sx":sx}


_pp = os.path.join(ROOT,"pose_metrics.json")
if ONLY and os.path.exists(_pp):
    _old = json.load(open(_pp)); _old.update(POSE); POSE = _old
json.dump(POSE,open(_pp,"w"),indent=1)
print("built cycle27-a", ONLY or "all")
