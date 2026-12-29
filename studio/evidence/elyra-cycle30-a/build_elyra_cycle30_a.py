#!/usr/bin/env python3
"""Elyra cycle30 lane A candidate. Base = cycle29-A idle f0 layers ONLY
(short scarf / short dress identity kept). Cycle29 re-authoring:
death SEGMENTED spine anatomy (pelvis/waist/chest/head different angles,
no rigid whole-torso rotation) kneel->hip-drop->prone, death scarf tail
arc length matched to idle tail, walk hip weight/pelvic roll + knee
flexion + cloth lag (variable GIF timing in previews script), idle/hurt
silhouette acting + rim separation on black, walk back skin-window fix.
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
SRC = os.path.join(ROOT, "..", "elyra-cycle29-a")  # cycle30 base = cycle29-A ONLY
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
    for k,min_sz in (("body",1000),("scarf",200),("core",55)):  # drop detached slivers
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
    # halo interior transparent in every layer (MC1): clear ring interior
    _hop = layers["halo"][...,3] > 0
    if _hop.any():
        _ys,_xs = np.where(_hop)
        _cx,_cy = (_xs.min()+_xs.max())/2, (_ys.min()+_ys.max())/2
        _rx = max(10,(_xs.max()-_xs.min())/2-6)
        _ry = max(6,(_ys.max()-_ys.min())/2-2)
        _inside = ((XX-_cx)/_rx)**2 + ((YY-_cy)/_ry)**2 < 0.95
        for _k in MC:
            if _k != "halo": layers[_k][_inside] = 0
    # spine core must stay visible: scarf wrap/tail never covers core
    # nodes (clear scarf over dilated core below wrap line y182)
    _core_op = layers["core"][...,3] > 0
    if _core_op.any():
        _dil = ndimage.binary_dilation(_core_op, iterations=2)
        layers["scarf"][_dil & (YY >= 182)] = 0
    layers = clean_small(layers)
    # cycle30: rim on EVERY state + interior black separation (owner-
    # boundary + dark/light step edges recoloured in owning layer)
    layers = interior_separation(rim_light(layers, light_sx=-1, strength=0.9))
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
def paint_leg(body,hip,knee,ankle,sole,toe_dir,state,dark=False,scale=1.0,boot_frac=0.38,skin_end=None):
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    boot_fill = BOOT_DK if dark else BOOT
    plate = BOOT if dark else BOOT_SH
    skin = SKIN_SH if dark else SKIN
    s = scale
    boot_top = lerp(hip,knee,boot_frac)
    limb(dr,hip,lerp(hip,knee,skin_end if skin_end is not None else boot_frac+0.14),62*s,52*s,skin,SKIN if not dark else SKIN_SH)
    limb(dr,boot_top,knee,58*s,52*s,boot_fill,plate)
    limb(dr,knee,ankle,52*s,38*s,boot_fill,plate)
    # outer armour plate on shin + centre ridge
    off = (10*s if toe_dir>=0 else -10*s)
    seg_poly(dr,(knee[0]+off,knee[1]+14),(ankle[0]+off*0.7,ankle[1]-10),20*s,14*s,plate)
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
    # interior separation: pale edge down shin front (boot vs black dress)
    dr.line([(knee[0]+off*1.5,knee[1]+18),(ankle[0]+off,ankle[1]-18)],
            fill=BOOT_HI,width=max(2,int(3*s)))
    return np.array(im)


def _unit(v):
    L = max(1e-6, math.hypot(v[0], v[1])); return (v[0]/L, v[1]/L)
def _rot(v, deg):
    th = math.radians(deg); c, sn = math.cos(th), math.sin(th)
    return (v[0]*c - v[1]*sn, v[0]*sn + v[1]*c)
def _add(p, v, k=1.0): return (p[0]+v[0]*k, p[1]+v[1]*k)


def _ribbon(dr, pts, widths, fill):
    """Smooth tapered ribbon through joints (no ball joints / tube segments)."""
    samples=[]
    for i in range(len(pts)-1):
        for j in range(10):
            t=j/10; tt=t*t*(3-2*t)
            samples.append((lerp(pts[i],pts[i+1],t), widths[i]+(widths[i+1]-widths[i])*tt))
    samples.append((pts[-1],widths[-1]))
    left,right=[],[]
    for i,(pt,w) in enumerate(samples):
        q=samples[min(i+1,len(samples)-1)][0]; r=samples[max(i-1,0)][0]
        u=_unit((q[0]-r[0],q[1]-r[1])); perp=(-u[1],u[0])
        left.append(_add(pt,perp,-w/2)); right.append(_add(pt,perp,w/2))
    dr.polygon(left+right[::-1],fill=fill)
    return samples

def paint_hand(dr, wrist, direction, dark=False, curl=8.0, thumb_side=1):
    """Natural painted glove hand: rounded palm, fingers close together
    (tapered, gently curled, thin separation lines, no rake fan, no gold
    dots/band), thumb lying along palm side. Returns middle fingertip."""
    glove = BOOT_DK if dark else GLOVE
    hi = DRESS_SH if dark else DRESS_HI
    u=_unit(direction); perp=(-u[1],u[0])
    knuckle=_add(wrist,u,29)
    # fingers first (palm overlaps their bases)
    tip_mid=knuckle
    for i,(off,ln,fan) in enumerate(((-10.5,20,-6),(-3.5,25,-2),(3.5,24,3),(10.5,17,8))):
        base=_add(knuckle,perp,off)
        d1=_rot(u,fan); joint=_add(base,d1,ln*0.55)
        d2=_rot(d1,max(-14.0,min(46.0,curl))*0.75)
        tip=_add(joint,d2,ln*0.45)
        _ribbon(dr,[base,joint,tip],[9.0,7.6,5.0],glove)
        _ribbon(dr,[_add(base,perp,-2.4),_add(joint,perp,-2.0),_add(tip,perp,-1.2)],[2.6,2.2,1.4],hi)
        if i==1: tip_mid=tip
    # separation lines between fingers (thin, short)
    for off in (-7,0,7):
        a=_add(knuckle,perp,off); b=_add(a,u,15)
        dr.line([a,b],fill=BOOT_DK,width=2)
    # thumb along palm side, curling in
    tbase=_add(_add(wrist,u,9),perp,11*thumb_side)
    td1=_rot(u,40*thumb_side); tjoint=_add(tbase,td1,15)
    td2=_rot(td1,-38*thumb_side+max(-10.0,min(40.0,curl))*0.4*thumb_side)
    ttip=_add(tjoint,td2,12)
    _ribbon(dr,[tbase,tjoint,ttip],[9.6,8.0,5.4],glove)
    # rounded palm over finger/thumb bases
    palm_c=_add(wrist,u,15)
    pts=[_add(wrist,perp,-9),_add(_add(wrist,u,12),perp,-13),
         _add(knuckle,perp,-12),_add(_add(knuckle,u,3),perp,-5),
         _add(_add(knuckle,u,3),perp,6),_add(knuckle,perp,12),
         _add(_add(wrist,u,13),perp,13),_add(wrist,perp,9)]
    dr.polygon(pts,fill=glove)
    dr.ellipse([palm_c[0]-11,palm_c[1]-12,palm_c[0]+11,palm_c[1]+12],fill=glove)
    _ribbon(dr,[_add(wrist,perp,-5),_add(knuckle,perp,-5)],[6,7],hi)
    dr.arc([palm_c[0]-9,palm_c[1]-10,palm_c[0]+9,palm_c[1]+12],
           start=200,end=330,fill=BOOT_DK,width=2)
    return tip_mid

def paint_arm(body, shoulder, elbow, hand, dark=False, glove_r=None,
              curl=8.0, thumb_side=1, connect_to=None, halo=False):
    """Natural painted arm (all states): one smooth tapered silhouette
    shoulder->elbow->wrist, soft deltoid (no ball joint), skin elbow,
    glove forearm with thin gold cuff/wrist lines, relaxed hand."""
    im=Image.fromarray(body); dr=ImageDraw.Draw(im)
    skin=SKIN_SH if dark else SKIN
    skin_hi=col((252,238,220)) if not dark else SKIN
    skin_sh=SKIN_DK if dark else col((226,184,150))
    glove=BOOT_DK if dark else GLOVE
    glove_hi=DRESS_SH if dark else DRESS_HI
    gold=GOLD_DK if dark else GOLD
    if connect_to is not None:
        _ribbon(dr,[connect_to,shoulder],[34,34],skin)
    u1=_unit((elbow[0]-shoulder[0],elbow[1]-shoulder[1])); perp1=(-u1[1],u1[0])
    u2=_unit((hand[0]-elbow[0],hand[1]-elbow[1])); perp2=(-u2[1],u2[0])
    wrist=_add(hand,u2,-17)
    if halo:  # muted silver separation halo: black glove vs black dress
        _ribbon(dr,[shoulder,elbow,wrist],[42,30,26],col((120,112,98)))
        _ribbon(dr,[wrist,hand],[26,22],col((120,112,98)))
    # outline pass (slightly wider, whole arm one silhouette)
    _ribbon(dr,[shoulder,elbow,wrist],[37,23,20],OUTLINE)
    # upper arm skin: deltoid -> bicep -> narrow elbow
    _ribbon(dr,[shoulder,lerp(shoulder,elbow,0.4),elbow],[34,29,20],skin)
    dr.ellipse([shoulder[0]-16,shoulder[1]-15,shoulder[0]+16,shoulder[1]+17],fill=skin)
    dr.ellipse([shoulder[0]-11,shoulder[1]-12,shoulder[0]+3,shoulder[1]+2],fill=skin_hi)
    _ribbon(dr,[_add(lerp(shoulder,elbow,0.1),perp1,-7),_add(lerp(shoulder,elbow,0.9),perp1,-3)],[7,4],skin_hi)
    _ribbon(dr,[_add(lerp(shoulder,elbow,0.08),perp1,9),_add(lerp(shoulder,elbow,0.94),perp1,5)],[8,5],skin_sh)
    # soft elbow crease only (no knob)
    dr.arc([elbow[0]-8,elbow[1]-8,elbow[0]+8,elbow[1]+8],start=20,end=160,fill=skin_sh,width=3)
    # glove forearm: cuff flare -> taper -> narrow wrist
    cuff=_add(elbow,u2,13)
    _ribbon(dr,[cuff,lerp(cuff,wrist,0.5),wrist],[28,24,16],glove)
    _ribbon(dr,[_add(lerp(cuff,wrist,0.08),perp2,-6),_add(lerp(cuff,wrist,0.92),perp2,-3)],[6,4],glove_hi)
    _ribbon(dr,[_add(lerp(cuff,wrist,0.05),perp2,-11),_add(lerp(cuff,wrist,0.95),perp2,-7)],[3,3],BOOT_HI)
    _ribbon(dr,[_add(lerp(cuff,wrist,0.06),perp2,8),_add(lerp(cuff,wrist,0.94),perp2,4)],[7,4],BOOT_DK)
    # thin gold cuff + wrist lines
    seg_poly(dr,_add(elbow,u2,10),_add(elbow,u2,14),29,28,gold)
    seg_poly(dr,_add(wrist,u2,-4),_add(wrist,u2,-1),18,17,gold)
    paint_hand(dr,wrist,u2,dark=dark,curl=curl,thumb_side=thumb_side)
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

SCARF_BASE=col((54,36,84)); SCARF_DK=col((38,24,62)); SCARF_HI=col((92,60,128))
SCARF_EDGE=col((124,84,160)); SCARF_OUT=col((32,18,54))
def _spline(path, per=16):
    """Catmull-Rom through control pts: cloth bend, no straight slab edges."""
    if len(path)<3: return list(path)
    pts=[path[0]]+list(path)+[path[-1]]; out=[]
    for i in range(1,len(pts)-2):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[i+1],pts[i+2]
        for j in range(per):
            t=j/per; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*((2*p1[k])+(-p0[k]+p2[k])*t
                +(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t2
                +(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t3) for k in (0,1)))
    out.append(path[-1]); return out
def _ribbon_pts(pts,widths):
    left,right=[],[]
    for i,pt in enumerate(pts):
        q=pts[min(i+1,len(pts)-1)]; r=pts[max(i-1,0)]
        u=_unit((q[0]-r[0],q[1]-r[1])); perp=(-u[1],u[0])
        left.append(_add(pt,perp,-widths[i]/2)); right.append(_add(pt,perp,widths[i]/2))
    return left,right
def paint_scarf_ribbon(dr, path, w0, w1):
    """Cloth tail: spline BEND, accelerating TAPER (wide root -> narrow
    split tip), fold stripes + diagonal bend creases following the curve.
    Painted ONLY into scarf layer; every colour purple-dominant."""
    pts=_spline(path); n=len(pts)
    widths=[]
    for i in range(n):
        t=i/(n-1)
        widths.append(w1+(w0-w1)*((1-t)**1.45)+3.0*math.sin(math.pi*t)*(1-t))
    left,right=_ribbon_pts(pts,widths)
    dr.polygon(left+right[::-1], fill=SCARF_BASE, outline=SCARF_OUT, width=2)
    # longitudinal fold stripes (offset follows taper)
    for frac,colr,wd in ((-0.58,SCARF_DK,4),(-0.18,SCARF_HI,2),
                         (0.24,SCARF_DK,3),(0.60,SCARF_EDGE,2)):
        sp=[]
        for i,pt in enumerate(pts):
            q=pts[min(i+1,n-1)]; r=pts[max(i-1,0)]
            u=_unit((q[0]-r[0],q[1]-r[1])); perp=(-u[1],u[0])
            sp.append(_add(pt,perp,frac*widths[i]/2))
        dr.line(sp,fill=colr,width=wd,joint="curve")
    # diagonal creases at bend points (cloth folds where it turns)
    for t in (0.16,0.36,0.56,0.76):
        i=int(t*(n-1)); j=min(n-1,i+7)
        dr.line([left[i],right[j]],fill=SCARF_DK,width=3)
        dr.line([left[min(n-1,i+3)],right[min(n-1,j+3)]],fill=SCARF_HI,width=2)
    # split pointed fringe tip (two points, centre notch)
    tip=pts[-1]; u=_unit((tip[0]-pts[-4][0],tip[1]-pts[-4][1])); perp=(-u[1],u[0])
    for off,ln in ((-0.55,20),(0.55,16)):
        base=_add(tip,perp,off*w1/2)
        dr.polygon([_add(base,perp,-w1*0.30),_add(base,perp,w1*0.30),
                    _add(_add(base,u,ln),perp,off*4)],fill=SCARF_DK,
                   outline=SCARF_OUT,width=1)

# Tail control paths: strong S-bend (x swing ~30px), tip hip level.
# Back tails clear of spine core. Root starts INSIDE the wrap.
SCARF_TAIL = {
 "s":[(330,188),(350,248),(334,314),(351,382),(338,444),(348,478),(344,498)],
 "se":[(350,188),(370,248),(354,314),(371,382),(358,444),(368,478),(364,498)],
 "e":[(236,190),(215,252),(230,318),(214,384),(227,446),(218,478),(220,500)],
 "ne":[(240,190),(220,252),(234,318),(219,384),(231,446),(224,478),(224,500)],
 "n":[(232,190),(212,252),(228,318),(211,384),(224,446),(216,478),(218,500)],
 "nw":[(220,190),(200,252),(216,318),(199,384),(212,446),(204,478),(206,500)],
 "w":[(280,190),(301,252),(286,318),(302,384),(289,446),(298,478),(296,500)],
 "sw":[(198,188),(179,248),(195,314),(178,382),(191,444),(183,478),(185,498)],
}
# neck centre / wrap half-width per dir (true full wrap geometry)
NECK = {"s":(266,178,54),"se":(292,176,52),"e":(258,178,40),"ne":(282,178,50),
        "n":(266,180,52),"nw":(250,178,50),"w":(258,178,40),"sw":(234,176,52)}
def paint_wrap_full(dr, d):
    """TRUE full wrap: far band behind neck + side returns + main band
    across front/back + diagonal flap over tail root. One connected
    cloth ring around the neck, all in the scarf layer."""
    cx,cy,rx=NECK[d]; back=d in ("n","ne","nw")
    # far band (behind neck, higher, darker)
    far=[(cx-rx+4,cy+2),(cx-rx*0.55,cy-17),(cx,cy-21),(cx+rx*0.55,cy-17),(cx+rx-4,cy+2)]
    _ribbon(dr,far,[24,26,26,26,24],SCARF_DK)
    # side returns wrapping around both sides of the neck
    for sgn in (-1,1):
        _ribbon(dr,[(cx+sgn*(rx-3),cy-4),(cx+sgn*(rx+3),cy+14),
                    (cx+sgn*(rx-5),cy+30)],[25,27,24],SCARF_BASE)
        dr.line([(cx+sgn*(rx+1),cy-2),(cx+sgn*(rx+5),cy+14),(cx+sgn*(rx-2),cy+29)],
                fill=SCARF_EDGE,width=2)
    # main band: sampled top/bottom contours (front V dip / back arch
    # clearing the spine core at centre)
    top,bot=[],[]
    for i in range(25):
        u=-1+2*i/24; x=cx+u*rx
        top.append((x,cy-17+11*(1-u*u)))
        bot.append((x,(cy+29-17*(1-u*u)) if back else (cy+25+17*(1-u*u))))
    dr.polygon(top+bot[::-1],fill=SCARF_BASE,outline=SCARF_OUT,width=2)
    # fold contours following the wrap bend
    for off,colr,wd in ((9,SCARF_HI,3),(18,SCARF_DK,4),(27,SCARF_HI,2)):
        pts=[]
        for i in range(25):
            u=-1+2*i/24
            y=(cy-17+11*(1-u*u))+off+ (4*(1-u*u) if not back else -3*(1-u*u))
            pts.append((cx+u*(rx-4),y))
        dr.line(pts,fill=colr,width=wd,joint="curve")
    # diagonal wrap creases (cloth winding direction)
    for u in (-0.68,-0.34,0.0,0.34,0.68):
        x0=cx+u*rx; y0=cy-14+11*(1-u*u); y1=bot[int((u+1)*12)][1]-3
        dr.line([(x0,y0),(x0+13,y1)],fill=SCARF_DK,width=3)
        dr.line([(x0+5,y0),(x0+18,y1)],fill=SCARF_HI,width=2)
    dr.line(top,fill=SCARF_EDGE,width=3,joint="curve")       # top rim
    dr.line(bot,fill=SCARF_DK,width=4,joint="curve")         # under-shadow
    # diagonal flap over the tail root (over-under read, connects tail)
    tx=SCARF_TAIL[d][0][0]; sgn=1 if tx>=cx else -1
    flap=[(cx+sgn*rx*0.30,cy-4),(cx+sgn*rx*0.72,cy+10),(tx,cy+30)]
    _ribbon(dr,flap,[30,32,28],SCARF_HI)
    _ribbon(dr,[(x,y+9) for x,y in flap],[8,9,8],SCARF_DK)
    dr.line(_spline(flap,10),fill=SCARF_EDGE,width=2)
def full_scarf(scarf, d, sway=0.0):
    """Complete scarf authored fresh in scarf layer ONLY: bent tapered
    tail under a true full wrap (no inherited slab, no truncation)."""
    im=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(im)
    path=[(x+sway*(i/(len(SCARF_TAIL[d])-1))**2,y)
          for i,(x,y) in enumerate(SCARF_TAIL[d])]
    paint_scarf_ribbon(dr,path,33,10)   # root 36 -> tip 9 (taper)
    paint_wrap_full(dr,d)              # wrap over root, ring closed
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
    # interior black separation: dress side seams + centre seam (hi lines
    # inside the black torso so arms/scarf/dress read as separate masses)
    _im=Image.fromarray(body); _dr=ImageDraw.Draw(_im)
    _cx,_ht,_hw,_hh=TORSO[d]
    for _sgn in (-1,1):
        _dr.line([(_cx+_sgn*_ht*0.78,214),(_cx+_sgn*_hw*0.82,322),
                  (_cx+_sgn*_hh*0.80,452)],fill=DRESS_HI,width=3)
        _dr.line([(_cx+_sgn*_ht*0.62,220),(_cx+_sgn*_hw*0.64,326)],
                 fill=col((74,68,88)),width=2)
    if d not in ("n","ne","nw"):
        _dr.line([(_cx,232),(_cx,330),(_cx,438)],fill=col((74,68,88)),width=2)
    body=np.array(_im)
    # cycle28-A back already rebuilt (layered panels, no centre slab);
    # keep it as-is -- repainting would double the panel detail.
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


# ================= cycle30 helpers =================
# Non-uniform GIF timing (ms per frame); previews script uses + verifies.
TIMING = {"idle":[460,300,560,300], "walk":[180,105,85,135,180,105,85,135],
          "hurt":[85,340,210,280], "death":[240,420,360,270,460,1100]}  # idle slower living: 1620ms loop

def rim_light(layers, light_sx=-1, strength=1.0):
    """Rim separation on black: recolour DARK silhouette-edge pixels on
    the key-light side (and top edge) in their OWNING layer to a pale
    silver-gold rim. Hair/skin already light are untouched; scarf edge
    gets pale mauve. Alpha/silhouette unchanged, palette-snapped at emit."""
    op = np.zeros((H,W),bool)
    for k in MC: op |= layers[k][...,3] > 0
    # edge facing light: opaque here, transparent toward light dir / above
    toward = np.zeros_like(op); above = np.zeros_like(op)
    if light_sx < 0: toward[:,1:] = op[:,:-1]
    else: toward[:,:-1] = op[:,1:]
    above[1:,:] = op[:-1,:]
    edge = op & (~toward | ~above)
    # also a fainter counter-edge on the opposite side (separation both)
    counter = np.zeros_like(op)
    if light_sx < 0: counter[:,:-1] = op[:,1:]
    else: counter[:,1:] = op[:,:-1]
    edge2 = op & ~counter
    rim_main = col((226,214,196)); rim_top = col((238,228,208))
    rim_scarf = (149,108,187,255)  # palette-exact light purple
    rim_counter = col((150,140,128)); rim_counter = col((150,140,128))
    out = {k: v.copy() for k,v in layers.items()}
    # topmost owning layer per pixel (MC order, effects/weapon excluded)
    owner = np.full((H,W), -1, int)
    for i,k in enumerate(("body","core","scarf","halo")):
        owner[out[k][...,3] > 0] = i
    for mask, main_c, counter_c in ((edge, rim_main, None), (edge2, None, rim_counter)):
        ys,xs = np.where(mask)
        for y,x in zip(ys,xs):
            oi = owner[y,x]
            if oi < 0 or oi == 3: continue  # halo already gold
            k = ("body","core","scarf","halo")[oi]
            px = out[k][y,x].astype(int)
            lum = px[:3].mean()
            if lum > 105: continue  # already separates from black
            if k == "scarf":
                c = rim_scarf if main_c else (123,70,174,255)
            elif k == "core":
                continue
            else:
                c = (rim_top if y < 200 else rim_main) if main_c else counter_c
            if strength < 1.0:
                c = tuple(int(px[i]*(1-strength)+c[i]*strength) for i in range(3))+(255,)
            out[k][y,x] = c
    return out

def interior_separation(layers):
    """Interior black separation on black: (a) owner-boundary edges
    (scarf/body, core/body, halo/body) get a pale line in the owning
    layer; (b) dark body/scarf pixels touching skin/hair/gold get a
    mid-tone step edge. Alpha unchanged; palette-snapped at emit."""
    out={k:v.copy() for k,v in layers.items()}
    owner=np.full((H,W),-1,int); lum=np.zeros((H,W),float)
    for i,k in enumerate(MC):
        m=out[k][...,3]>0; owner[m]=i
        lum[m]=out[k][..., :3].astype(float).mean(2)[m]
    op=owner>=0
    diff=np.zeros_like(op); light_n=np.zeros_like(op)
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
        o2=np.roll(owner,(dy,dx),axis=(0,1)); op2=np.roll(op,(dy,dx),axis=(0,1))
        l2=np.roll(lum,(dy,dx),axis=(0,1))
        if dy==1: o2[0]=-1; op2[0]=False; l2[0]=0
        if dy==-1: o2[-1]=-1; op2[-1]=False; l2[-1]=0
        if dx==1: o2[:,0]=-1; op2[:,0]=False; l2[:,0]=0
        if dx==-1: o2[:,-1]=-1; op2[:,-1]=False; l2[:,-1]=0
        diff|=op&op2&(o2!=owner); light_n|=op2&(l2>118)
    step=op&(lum<62)&light_n
    out["body"][step&(owner==0)]=col((92,86,100))
    out["scarf"][step&(owner==2)]=(149,108,187,255)
    bnd=diff&(lum<100)
    out["body"][bnd&(owner==0)]=col((112,104,92))
    out["scarf"][bnd&(owner==2)]=(133,92,170,255)
    return out

def back_walk_cover(body, d, sway, bob, lag):
    """Walk back skin-window fix (cycle29): redraw under-skirt + inner
    back panels OVER the repainted thighs (centre zone), hem lagging
    behind stride. Outer shin/boot + swing foot stay readable below /
    beside the panel tips. Centre skin window -> 0."""
    cx = PANEL_CX[d] + sway; top = 386 + bob
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    # recessed under-skirt closing centre to y~606 (no skin window)
    dr.polygon([(cx-76,top),(cx+76,top),(cx+48+lag,540+bob),(cx+lag,578+bob),
                (cx-48+lag,540+bob)], fill=DRESS_SH, outline=OUTLINE, width=2)
    for i in range(6):
        x = cx-46+i*18
        dr.line([(x,top+16),(cx+lag+(x-cx)*0.45,564+bob)], fill=BOOT_DK, width=4)
        dr.line([(x+6,top+16),(cx+lag+(x-cx)*0.45+5,554+bob)], fill=DRESS, width=2)
    # inner back panels, asymmetric tips, hem lag
    for sgn, tip_y, tip_x in ((-1,584,30),(1,562,38)):  # raised hem: diagonal gait shins visible
        pts = [(cx+sgn*78,top+4),(cx+sgn*10,top+14),(cx+sgn*15+lag//2,512+bob),
               (cx+sgn*tip_x+lag,tip_y+bob),(cx+sgn*80,516+bob)]
        _panel(dr, pts, col((34,30,44)), hi_side=-sgn)
        dr.line([(cx+sgn*15+lag//2,512+bob),(cx+sgn*tip_x+lag,tip_y+bob)],
                fill=LINING, width=5)
        dr.line([(cx+sgn*80,516+bob),(cx+sgn*tip_x+lag,tip_y+bob)],
                fill=GOLD_DK, width=3)
    # waist sash joining cover to torso
    dr.polygon([(cx-96,top-2),(cx+96,top-2),(cx+80,top+32),(cx,top+46),
                (cx-80,top+32)], fill=DRESS, outline=OUTLINE, width=2)
    dr.line([(cx-96,top+6),(cx,top+20),(cx+96,top+6)], fill=GOLD_DK, width=4)
    return np.array(im)

# ================= IDLE: visible breathing + contrapposto acting =================
for d in DIRS:
    if not want("idle"): continue
    cx = TORSO[d][0]
    for f,b in enumerate((0.0,0.5,1.0,0.42)):  # slow breath, 1620ms loop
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
                # cycle29/30 acting asymmetry: ai0 long/relaxed, ai1 bent,
                # elbow out + hand lifted -> negative-space triangle
                if ai == 0:
                    el = (el[0]-6, el[1]+4); ha = (ha[0]-4, ha[1]+8)
                else:
                    el = (el[0]+14, el[1]+2); ha = (ha[0]+2, ha[1]-24)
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
        rise = 9*b
        living_sway = (-4.0,2.0,5.0,-1.0)[f]      # weight drift L->R->settle
        head_tilt = (-3.0,1.0,4.0,0.0)[f]         # head micro-tilt
        scarf_bend = (-12.0,5.0,17.0,2.0)[f]      # scarf tip bend sway
        # contrapposto + cycle30 living sway: weight hip +8, counter shoulder -6,
        # head -3 (silhouette S-curve, readable on black), breath-modulated
        ws = 1 if d in ("s","se","e","ne") else -1
        def act_dx(y,b=b,ws=ws):
            amp = ws*(0.75+0.35*b)
            if y < 200: v = -3.0 + head_tilt
            elif y < 260: v = -6.0 + head_tilt*0.5 + 3.0*(y-200)/60.0
            elif y < 340: v = -6.0 + 6.0*(y-200)/140.0
            elif y < 470: v = 8.0*(y-340)/130.0
            else: v = 8.0*taper(y,560,700)
            return amp*v + 3*b*taper(y,300,560) + living_sway*taper(y,470,700)
        for k in ("body","core"):
            layers[k] = warp(layers[k],
                act_dx,
                lambda y,b=b,rise=rise: -rise*taper(y,300,475),
                cx=cx,
                expand_of_y=lambda y,b=b: 0.038*b*math.exp(-((y-262)/95)**2))
        layers["scarf"] = warp(layers["scarf"],
            lambda y,b=b,sb=scarf_bend: (2*b*taper(y,260,470)
                + sb*((1-taper(y,240,500))**1.6)),  # bend grows to tip
            lambda y,b=b,rise=rise: -rise*taper(y,280,460), cx=cx)
        layers["halo"] = shift(layers["halo"],
            int(round(2*b+living_sway*0.7)),-int(round(7*b)))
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
        layers = rim_light(layers, light_sx=-1, strength=0.85)
        emit("idle",d,f,layers,ground_align=True)
    POSE[f"idle_{d}"] = {"breath_rise_px":[0,4.5,9,3.78],"living_sway_px":[-4,2,5,-1],"head_tilt_px":[-3,1,4,0],"scarf_bend_px":[-12,5,17,2],"timing_ms":TIMING["idle"],"loop_ms":sum(TIMING["idle"])}

# ================= WALK =================
GAIT = [( 1.00,0.00,"contact",10,34),( 0.55,0.00,"flat",24,32),
        ( 0.00,0.00,"flat", 8,32),(-0.55,0.00,"heel",22,48),
        (-1.00,0.10,"toe",30,64),(-0.45,1.00,"swing",60,38),
        ( 0.15,0.85,"swing",50,38),( 0.75,0.35,"swing",20,36)]
WALKCFG = {  # hips(L,R), stride A, lift, toe, leg erase box, min foot sep
 "s": ((214,298),16,74,0.35,(166,462,346,768),60),
 "n": ((214,298),16,74,-0.35,(166,462,346,768),60),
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
        sway_amp = 20 if d in ("s","n") else (11 if d in ("se","sw","ne","nw") else 7)
        sway = int(round(sway_amp*math.sin(phase)))*(-1 if d in ("w","sw","nw") else 1)
        bob = (3,-2,-8,-3,3,-2,-8,-3)[f]  # weight acceptance dip, passing rise
        tilt = -0.55*sway if d in ("s","n") else 0.0
        for k in ("body","core","scarf"):
            layers[k] = warp(layers[k],
                lambda y,sway=sway,tilt=tilt: sway*(0.35+0.65*taper(y,470,680))
                    + tilt*max(0.0,(430-y))/430.0,
                lambda y,bob=bob: bob*taper(y,430,560), cx=cx)
        layers["halo"] = shift(layers["halo"],sway,bob)
        scarf_lag = 24*math.sin(phase-1.55)
        layers["scarf"] = warp(layers["scarf"],
            lambda y,phase=phase: 24*math.sin(phase-1.55)*(1-taper(y,240,490)),
            lambda y,phase=phase: 7*math.sin(phase-1.95)*(1-taper(y,240,490)),
            cx=cx)  # scarf cloth lag: later + larger than hip (follow-through)
        body = erase_arms(layers["body"],d,arms=[((sh[0]+sway,sh[1]+bob),(el[0]+sway,el[1]+bob),(ha[0]+sway,ha[1]+bob),leg) for sh,el,ha,leg in ARMS_IDLE[d]])
        body = erase_legs_central(body, d)
        leg_dx = [GAIT[(f+4*leg)%8][0] for leg in range(2)]
        # feet first: enforce separation ALL frames
        feet = []
        for leg in range(2):
            hipx = (hipLx if leg==0 else hipRx)+sway
            if d in ("s","n"):
                liftf0 = GAIT[(f+4*leg)%8][1]
                if d=="n":  # back gait: feet step DIAGONALLY out/in,
                    # swing foot lifted + outward, stance planted wide
                    footx = hipx + (-30 if leg==0 else 30) \
                            + (18 if leg==0 else -18)*leg_dx[leg] \
                            - (26 if leg==0 else -26)*liftf0
                else:
                    footx = hipx + (14 if leg==0 else -14)*leg_dx[leg] \
                            + (34 if leg==0 else -34)*liftf0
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
            if d in ("n","ne","nw"):
                # DIAGONAL back gait: forearm sweeps from inward-across-
                # hip (counter -1) to outward-raised diagonal (+1),
                # opposite phase per arm; lengths exact 108/112.
                out = -1 if ai==0 else 1
                th_u = math.radians(out*(13+7*counter))
                elbow = (sh2[0]+108*math.sin(th_u), sh2[1]+108*math.cos(th_u))
                th_f = math.radians(out*(8+22*counter))  # diag span -14..30deg, core stays central
                hand = (elbow[0]+112*math.sin(th_f),
                        elbow[1]+112*math.cos(th_f))
            elif d in ("s",):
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
        # far arm behind legs (front/side), near arm after legs;
        # BACK dirs: BOTH diagonal arms painted after panels/cover
        far_ai = order_arm[0]; near_ai = order_arm[-1]
        arm_poses = {}
        if len(arms)>1 and d not in ("n","ne","nw"):
            sh2,el2,ha2 = arm_pose(far_ai); arm_poses[far_ai]=(sh2,el2,ha2)
            body = paint_arm(body,sh2,el2,ha2,dark=True,curl=12,
                             thumb_side=thumb_for(far_ai),
                             connect_to=(cx+sway,sh2[1]+6))
            hand_xs.append(round(ha2[0],1))
        order_leg = sorted(range(2), key=lambda lg: GAIT[(f+4*lg)%8][1])
        hip_ys = [None,None]; knee_angs = [None,None]; knee_ys = [None,None]
        for li, leg in enumerate(order_leg):
            if li == 1:  # cloth panels over stance leg, swing leg on top
                body = paste_panel(body, PANELS[d], dx=sway,
                                   dy=bob+int(round(4*math.sin(phase-2.0))),
                                   lag=int(round(28*math.sin(phase-1.45))))
            kk = (f+4*leg)%8
            dxf,liftf,state,bend,ank_rise = GAIT[kk]
            hipx = (hipLx if leg==0 else hipRx)+sway
            # pelvic roll: swing-side hip DROPS 16, stance hip hikes;
            # weight sits over stance leg (sway) -- hip weight read
            hip_y = 472+bob + 16*liftf - (6 if liftf < 0.1 else 0)
            hip = (hipx,hip_y)
            footx = feet[leg]
            if d in ("s","n"):
                scale = 1.07 if dxf>0.3 else (0.94 if dxf<-0.3 else 1.0)
                if d=="n": scale = 2.0-scale
                scale *= 1.0+0.06*liftf  # lifted leg toward viewer (s)
                # knee RAISED + out on swing, straight column on stance
                knee = ((hipx+footx)/2+(bend*0.55 if leg else -bend*0.55)
                        + ((34 if leg else -34) if d=="n" else (24 if leg else -24))*liftf,
                        604+bob-liftf*86)  # swing knee raised + flexed
            else:
                scale = 0.94 if leg==order_leg[0] else 1.03
                knee = ((hipx+footx)/2+fwd*bend, 606+bob-liftf*40)
            sole = GROUND-1-int(round(L*liftf))
            if d in ("s","n") and liftf > 0.3:
                state = "toe"   # pointed boot, toe trailing down
                ank_rise = 58
            ankle = (footx,sole-ank_rise)
            toe_d = toe if d not in ("s","n") else (0.4 if leg else -0.4)
            body = paint_leg(body,hip,knee,ankle,sole,toe_d,state,
                             dark=(leg==order_leg[0]),scale=scale,
                             boot_frac=0.20)
            hip_ys[leg] = round(hip_y,1); knee_ys[leg] = round(knee[1],1)
            knee_angs[leg] = joint_angle(hip,knee,ankle)
        if d in ("n","ne","nw"):  # back skin-window fix + diagonal arms after cover
            body = back_walk_cover(body, d, sway, bob,
                                   int(round(22*math.sin(phase-1.45))))
        if d in ("n","ne","nw") and len(arms)>1:
            sh2,el2,ha2 = arm_pose(far_ai); arm_poses[far_ai]=(sh2,el2,ha2)
            body = paint_arm(body,sh2,el2,ha2,dark=True,curl=12,
                             thumb_side=thumb_for(far_ai),halo=True,
                             connect_to=(cx+sway,sh2[1]+6))
            hand_xs.append(round(ha2[0],1))
        sh2,el2,ha2 = arm_pose(near_ai); arm_poses[near_ai]=(sh2,el2,ha2)
        body = paint_arm(body,sh2,el2,ha2,dark=False,curl=12,
                         thumb_side=thumb_for(near_ai),
                         halo=(d in ("n","ne","nw")))
        hand_xs.append(round(ha2[0],1))
        layers["body"] = body
        emit("walk",d,f,layers,ground_align=True)
        POSE[f"walk_{d}_f{f}"] = {"foot_x":[round(v,1) for v in feet],
                                  "foot_sep":round(abs(feet[1]-feet[0]),1),
                                  "foot_lift_px":[int(round(L*GAIT[(f+4*leg)%8][1])) for leg in range(2)],
                                  "weight_shift_px":sway,
                                  "hip_y":hip_ys,"knee_y":knee_ys,
                                  "knee_ang":knee_angs,
                                  "pelvis_roll_px":round(abs(hip_ys[0]-hip_ys[1]),1),
                                  "panel_lag_px":round(28*math.sin(phase-1.45),1),
                                  "scarf_lag_px":round(scarf_lag,1),
                                  "bob_px":bob,
                                  "arm_len_near":arm_lengths(sh2,el2,ha2),
                                  "arms":{str(ai):{"shoulder":[round(v[0][0],1),round(v[0][1],1)],
                                      "elbow":[round(v[1][0],1),round(v[1][1],1)],
                                      "hand":[round(v[2][0],1),round(v[2][1],1)],
                                      "forearm_diag_deg":round(math.degrees(math.atan2(
                                          v[2][0]-v[1][0],v[2][1]-v[1][1])),1)}
                                      for ai,v in arm_poses.items()}}
    POSE[f"walk_{d}_hand_x_range"] = [min(hand_xs),max(hand_xs)]

# ================= HURT =================
FX = {"s":0,"se":0.7,"e":1,"ne":0.7,"n":0,"nw":-0.7,"w":-1,"sw":-0.7}
MOUTH = {"s":(265,142),"se":(330,140),"e":(289,141),"w":(223,141),"sw":(205,140)}
def paint_wince(body, d, dx_y, dy_y, intensity=1.0):
    """Clean hurt face: soft closed lash curves + gentle brows + small
    mouth. No scribble/zigzag/patches. Back dirs: no face."""
    if d in ("n","ne","nw") or intensity < 0.35: return body
    a = body.astype(int); op = a[...,3] > 0
    red = op & (a[...,0]>110) & (a[...,0]>a[...,1]+45) & (a[...,0]>a[...,2]+45) \
          & (YY>=78) & (YY<=140)
    lab, n = ndimage.label(red)
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    brow = col((96,72,58)); lash = col((58,42,40))
    for i in range(1, n+1):
        ys, xs = np.where(lab == i)
        if len(xs) < 18: continue
        x0,x1,y0,y1 = xs.min(),xs.max(),ys.min(),ys.max()
        cxm=(x0+x1)/2; ym=(y0+y1)/2
        dr.ellipse([x0-1,y0-1,x1+1,y1+1], fill=SKIN)
        inward = 1 if cxm < 256 else -1
        # gentle brow, inner end lowered slightly
        dr.line([(x0-2,y0-8),(cxm,y0-10),(x1+2,y0-8+3*intensity*inward if inward>0 else y0-5)],
                fill=brow, width=3)
        # closed eye: one clean downward lash curve (+ tiny iris if easing)
        dr.arc([x0,ym-5,x1,ym+6], start=15, end=165, fill=lash, width=3)
        if intensity < 0.8:
            dr.ellipse([cxm-2.5,ym-1,cxm+2.5,ym+4], fill=col((150,44,40)))
    mx,my = MOUTH[d]; mx += dx_y(142); my += dy_y(142)
    dr.ellipse([mx-10,my-4,mx+10,my+9], fill=SKIN)  # clean chin/mouth area
    if intensity > 0.8:   # small parted mouth
        dr.ellipse([mx-5,my-2,mx+5,my+4], fill=col((140,76,66)))
    else:                 # soft flat line as she recovers
        dr.line([(mx-6,my+1),(mx+6,my+1)], fill=col((140,76,66)), width=3)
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
            if y < 190:  # head thrown furthest (acting silhouette)
                return recoil_dx*(1.28 + 0.22*(190-y)/190.0)
            t = 1.05 if y < 265 else (0.72 if y < 340
                                      else 0.72*taper(y,340,470))
            return recoil_dx*t
        def dy_y(y,f=f):
            head = (-6,10,6,1)[f]  # impact head snaps back, settle tucks
            return head*(1.0 if y<180 else taper(y,180,340))  # chin tuck down
        for k in ("body","core","scarf"):
            layers[k] = warp(layers[k],dx_y,dy_y,cx=cx)
        layers["scarf"] = warp(layers["scarf"],
            lambda y,recoil_dx=recoil_dx: -recoil_dx*0.4*(1-taper(y,240,490)),
            lambda y: 0, cx=cx)  # scarf lag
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
            _rx = max(10,(_xs.max()-_xs.min())/2-6)
            _ry = max(6,(_ys.max()-_ys.min())/2-2)
            _inside = ((XX-_cx)/_rx)**2 + ((YY-_cy)/_ry)**2 < 0.95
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
            elbow = (sh[0]+(-38 if ai==0 else 38)-fx*30*brace, sh[1]+100)
            hand_t = (elbow[0]-fx*40*brace+(-14 if ai==0 else 14),
                      elbow[1]+100)
            body = paint_arm(body,sh,elbow,hand_t,dark=(ai==0),curl=-8,
                             thumb_side=(-1 if ai==0 else 1),
                             connect_to=(cx+dx_y(210),sh[1]+6))
            trail_len = arm_lengths(sh,elbow,hand_t)
        # CLUTCH: shoulder RAISED, glove hand on STERNUM, fingers curled
        # gripping the dress (real fingers, no gold emblem)
        sh = warped_arms[clutch_ai][0]
        sh = (sh[0], sh[1]-13*grip)                     # raised shoulder
        if d in ("n","ne","nw"):
            # BACK CLUTCH readable: elbow thrown far out, forearm DIAGONAL
            # across lower back (below spine core), glove hand gripping
            # opposite ribs past centre, halo separation vs black dress.
            hand_y = (336,320,328,356)[f]
            hand = (cx+dx_y(hand_y)-side*(2,14,10,0)[f], hand_y)
            elbow = (cx+dx_y(292)+side*(hh+24), 292-8*grip)
        else:
            hand_y = (276,240,250,302)[f]  # sternum clutch
            hand_x_off = (28,7,11,32)[f]
            hand = (cx+dx_y(hand_y)+side*hand_x_off, hand_y)
            elbow = (cx+dx_y(320)+side*(hh+(14 if d in ('e','w') else 34)),
                     (300 if d in ('e','w') else 314)-8*grip)
        body = paint_arm(body,sh,elbow,hand,dark=False,curl=(18,62,48,20)[f],
                         thumb_side=side,halo=True,
                         connect_to=(cx+dx_y(210),sh[1]+6))
        layers["body"] = body
        layers["effects"] = np.zeros((H,W,4),np.uint8)
        layers = rim_light(layers, light_sx=(1 if recoil_dx < 0 else -1),
                           strength=0.85)
        emit("hurt",d,f,layers,ground_align=True)
        POSE[f"hurt_{d}_f{f}"] = {"stage":("impact","settle","recover","return")[f],
                                  "clutch_hand":[round(hand[0],1),hand[1]],
                                  "clutch_elbow":[round(elbow[0],1),round(elbow[1],1)],
                                  "clutch_arm_len":arm_lengths(sh,elbow,hand),
                                  "trail_arm_len":trail_len,
                                  "recoil_dx_head":round(dx_y(120),1),
                                  "recoil_dx_shoulder":round(dx_y(210),1),
                                  "clutch_forearm_diag_deg":round(math.degrees(
                                      math.atan2(hand[0]-elbow[0],hand[1]-elbow[1])),1),
                                  "clutch_crosses_centre":bool((hand[0]-cx)*side<0)}

# ================= DEATH: 6-frame segmented anatomy fall (cycle30 prone distinct) =================
# NO rigid whole-torso rotation: pelvis/waist/chest/head are separate
# segments with DIFFERENT angles (spine flexes/curls as she falls),
# segment lengths preserved, dress cloth re-drapes/pools under gravity,
# hair spills on the ground prone, scarf tail arc length = idle tail.
FALL = {"s":1,"se":1,"e":1,"ne":1,"n":-1,"nw":-1,"w":-1,"sw":-1}
def fit_layers(layers,max_w=496):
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
    ImageDraw.Draw(im).ellipse([256-half_w-di*4+di*2,722+di%3,256+half_w+di*4+di*2,736],
                               fill=col((34,34,44)))
    return np.array(im)
def pooled_gown(body, cxp, rx, ry=27):
    """Soft pooled cloth under limbs: scalloped fold mounds + gold hem."""
    if rx <= 0: return body
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    cy = GROUND-ry+6
    dr.ellipse([cxp-rx,cy-ry,cxp+rx,cy+ry], fill=DRESS_SH)
    for i in range(7):
        fx = -0.84 + i*0.28; ex = cxp+fx*rx; er = rx*0.30
        ey = cy - 4 + (6 if i%2 else -2)
        dr.ellipse([ex-er,ey-ry*0.72,ex+er,ey+ry*0.72],
                   fill=col((62,56,74)) if i%2 else col((48,44,60)))
        dr.arc([ex-er*0.72,ey-ry*0.55,ex+er*0.72,ey+ry*0.55],
               start=15,end=165,fill=DRESS_HI,width=3)
        dr.arc([ex-er*0.45,ey-ry*0.4,ex+er*0.45,ey+ry*0.4],
               start=20,end=160,fill=LINING,width=3)
    dr.arc([cxp-rx,cy-ry,cxp+rx,cy+ry],start=12,end=168,fill=GOLD_DK,width=3)
    return np.array(im)

def seg_band(a, y0, y1, src_pivot, dest_pivot, ang, scale):
    """One anatomical segment band rotated by ITS OWN angle."""
    return affine(a, (YY>=y0)&(YY<=y1), src_pivot, ang, dest_pivot, scale=scale)
def pt_seg(pt, src_pivot, dest_pivot, ang, scale):
    return _add(dest_pivot, _rot((pt[0]-src_pivot[0],pt[1]-src_pivot[1]),ang), scale)
def spine_chain(hip, angs, sx, scale):
    """Joint positions hip->waist->chest->neck->head; segment lengths
    60/80/75/70 preserved (x scale), each segment its own angle."""
    joints = [hip]; lens = (60,80,75,70)
    for ang, ln in zip(angs, lens):
        th = math.radians(ang)
        joints.append((joints[-1][0]+sx*math.sin(th)*ln*scale,
                       joints[-1][1]-math.cos(th)*ln*scale))
    return joints  # hip, waist, chest, neck, head
def paint_wrap(scarf, neck, angs, sx):
    """TRUE full wrap at flexed neck: far band + side returns + main
    band + creases, all scarf layer, connected to tail root."""
    th=math.radians(angs[2]); u=(sx*math.sin(th),-math.cos(th)); perp=(-u[1],u[0])
    im=Image.fromarray(scarf); dr=ImageDraw.Draw(im)
    for off,wd,base in ((-15,26,SCARF_DK),(7,40,SCARF_BASE)):
        c=_add(neck,u,off)
        pts=[_add(_add(c,perp,-50),u,-4),_add(c,u,7),_add(_add(c,perp,50),u,-4)]
        _ribbon(dr,pts,[wd-6,wd,wd-6],base)
        _ribbon(dr,[_add(q,u,wd*0.28) for q in pts],[5,6,5],SCARF_HI)
        _ribbon(dr,[_add(q,u,-wd*0.30) for q in pts],[5,6,5],SCARF_DK)
    for sgn in (-1,1):
        a=_add(_add(neck,perp,sgn*49),u,-16); b=_add(_add(neck,perp,sgn*53),u,4)
        c=_add(_add(neck,perp,sgn*47),u,20)
        _ribbon(dr,[a,b,c],[24,27,24],SCARF_BASE)
        dr.line([a,b,c],fill=SCARF_EDGE,width=2)
    for t in (-0.6,-0.2,0.2,0.6):
        a=_add(_add(neck,perp,t*88),u,22); b=_add(_add(neck,perp,t*88+14),u,-12)
        dr.line([a,b],fill=SCARF_DK,width=3)
    return np.array(im)
def tail_len_of(path):
    return sum(math.hypot(path[i+1][0]-path[i][0], path[i+1][1]-path[i][1])
               for i in range(len(path)-1))
def death_tail_path(start, f, sx, target):
    """Tail centreline arc length EXACTLY target (= idle tail length):
    hangs with gravity early, droops to ground then pools in an S-fold
    along the ground prone. Final segment length solved, not eyeballed."""
    gy = 718.0
    if f == 0:
        pts = [start,(start[0]+sx*30,start[1]+100),(start[0]-sx*8,start[1]+205)]
        last_dir = (sx*0.12,1.0)
    elif f == 1:
        pts = [start,(start[0]+sx*40,start[1]+104),(start[0]+sx*8,start[1]+212)]
        last_dir = (sx*0.18,1.0)
    elif f == 2:
        pts = [start,(start[0]+sx*6,start[1]+95),(start[0]+sx*16,start[1]+190),
               (start[0]+sx*34,gy-8)]
        last_dir = (sx*1.0,0.04)
    elif f == 3:  # droop with bend, then S-fold pool offset bands
        pts = [start,(start[0]+sx*22,start[1]+64),(start[0]-sx*26,gy-24),
               (start[0]+sx*52,gy-8),(start[0]-sx*36,gy+8)]
        last_dir = (sx*1.0,0.10)
    else:  # prone: bent droop then S-fold pool in offset ground bands
        pts = [start,(start[0]-sx*44,start[1]+44),(start[0]-sx*96,gy-26),
               (start[0]-sx*34,gy-10),(start[0]-sx*104,gy+6),
               (start[0]-sx*44,gy+12)]
        last_dir = (sx*1.0,0.06)
    pre = tail_len_of(pts)
    need = max(18.0, target-pre)
    u = _unit(last_dir)
    pts = pts + [_add(pts[-1], u, need)]
    return pts
def paint_drape(body, joints, sx, f, pool_rx, fan_only=False, back_only=False):
    """Dress cloth re-drape: skirt fan from waist to ground pool with
    gravity fold lines (under limbs) + back cloth strip along flexed
    spine (over torso, prone)."""
    if f == 0: return body
    hip, waist, chest, neck, head = joints
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    if back_only:
        pass
    else:
        # skirt fan waist -> ground (cloth pooled under limbs)
        _fw=0.58 if f>=4 else 0.92
        g1 = (hip[0]-sx*(pool_rx*_fw), 730); g2 = (hip[0]+sx*(pool_rx*0.42), 728)
        w1 = (waist[0]-sx*52, waist[1]+16); w2 = (waist[0]+sx*54, waist[1]+10)
        dr.polygon([w1,w2,g2,g1], fill=col((40,36,50)), outline=OUTLINE, width=2)
        for t in (0.14,0.32,0.5,0.68,0.86):  # gravity folds waist->hem
            top = lerp(w1,w2,t); bot = lerp(g1,g2,t)
            mid = ((top[0]+bot[0])/2 + sx*7, (top[1]+bot[1])/2)
            dr.line([top,mid,bot], fill=DRESS_SH if t<0.5 else DRESS_HI, width=4)
            dr.line([(top[0]+7,top[1]),(mid[0]+7,mid[1]),(bot[0]+7,bot[1]-8)],
                    fill=LINING, width=2)
        dr.line([g1,( (g1[0]+g2[0])/2, 736),g2], fill=GOLD_DK, width=3)
    if f >= 3 and not fan_only:  # cloth over prone back, folds across spine
        spine = [waist, chest, neck]
        upper = []
        for i,pt in enumerate(spine):
            q = spine[min(i+1,2)]; r = spine[max(i-1,0)]
            u = _unit((q[0]-r[0],q[1]-r[1])); perp = (-u[1],u[0])
            if perp[1] > 0: perp = (-perp[0],-perp[1])  # upper side
            upper.append(_add(pt,perp,21 if f>=4 else 30))
        dr.polygon(spine+upper[::-1], fill=col((46,42,58)))
        for i,pt in enumerate(spine):
            dr.line([pt,upper[i]], fill=DRESS_HI, width=3)
            dr.line([lerp(pt,upper[i],0.55),lerp(pt,upper[i],0.95)],
                    fill=LINING, width=2)
    return np.array(im)
def hair_spill(body, head, sx, f):
    if f < 4: return body
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    for dx,wd,c in ((74,13,col((206,208,218))), (38,10,col((178,182,196))),
                    (-34,11,col((190,194,206))), (-72,9,col((160,164,180)))):
        _ribbon(dr,[head,(head[0]+sx*dx*0.5,712),
                    (head[0]+sx*dx,726)], [wd,wd*0.85,wd*0.5], c)
    return np.array(im)
def halo_at(layers,center,tilt,d="s"):
    center=(min(max(center[0],78),434),max(center[1],38))
    src=BASE[d]["halo"]
    layers["halo"]=affine(src,YY>=0,(256,45),tilt,center)
    return layers,center

for d in DIRS:
    if not want("death"): continue
    sx = FALL[d]; cx,ht,hw,hh = TORSO[d]
    di = DIRS.index(d)
    clean = base(d)
    clean["body"] = erase_legs_central(erase_arms(clean["body"],d), d)
    idle_tail = tail_len_of(SCARF_TAIL[d])
    two = len(ARMS_IDLE[d]) > 1
    # hip, spine angs [pelvis,waist,chest,head] (deg toward sx, spread
    # grows as she curls), uniform segment scale, pool rx, shadow half-w
    STAGES = [
        ((256+sx*8,478),  [8,14,20,27],   0.99, 0,   110),
        ((256+sx*4,548),  [14,22,30,40],  0.99, 54,  140),
        ((256-sx*20,612), [38,48,58,68],  0.97, 92,  168),
        ((256-sx*48,632), [52,62,72,84], 0.94, 104, 178),
        ((256-sx*62,652), [68,76,84,96], 0.90, 92,  168),
        ((256-sx*66,658), [72,80,87,99], 0.90, 98,  172),
    ]
    src_piv = [(cx,400),(cx,340),(cx,260),(cx,185),(cx,115)]
    bands = [(352,478),(292,382),(208,322),(148,238),(24,178)]
    for f,(hip,angs,PSC,pool_rx,shadow_w) in enumerate(STAGES):
        joints = spine_chain(hip, angs, sx, PSC)
        hip_j, waist_j, chest_j, neck_j, head_j = joints
        # torso: 5 segment bands, each own angle (pelvis..head)
        band_ang = [angs[0], angs[1], angs[2], (angs[2]+angs[3])/2, angs[3]]
        torso = np.zeros((H,W,4),np.uint8)
        head_eff = (head_j[0]+sx*26,head_j[1]+10) if f>=4 else head_j
        for bi,((y0,y1),sp,dp,ba) in enumerate(zip(bands,src_piv,joints,band_ang)):
            if f>=4 and bi==4: dp=head_eff
            elif f>=4 and bi==3: dp=(dp[0]+sx*10,dp[1]+4)
            torso = paste_over(torso, seg_band(clean["body"],y0,y1,sp,dp,
                                               sx*ba,PSC))
        if f>=4:  # trim torso to spine tube: no rectangular dress mound
            _sp=[]
            _chain=[hip_j,waist_j,chest_j,neck_j,head_eff]
            for _a,_b in zip(_chain,_chain[1:]):
                for _t in range(21): _sp.append(lerp(_a,_b,_t/20))
            _tree=cKDTree(np.array(_sp))
            _ys,_xs=np.where(torso[...,3]>0)
            _dist,_=_tree.query(np.stack([_xs,_ys],1).astype(float))
            _hd=np.hypot(_xs-head_eff[0],_ys-head_eff[1])
            _keep=(_dist<63)|(_hd<82)
            torso[_ys[~_keep],_xs[~_keep]]=0
        body = pooled_gown(np.zeros((H,W,4),np.uint8), hip[0]-sx*20, pool_rx,
                           ry=16 if f>=4 else 27)
        body = paint_drape(body, joints, sx, f, pool_rx, fan_only=True)
        hx,hy = hip
        if f==0:    # stagger, knees buckle toward fall, feet planted wide
            legA=((hx-38,492),(hx-58+sx*30,606),(hx-56,704))
            legB=((hx+38,492),(hx+62+sx*24,596),(hx+60,704))
        elif f==1:  # KNEEL: front foot planted (shin vertical), back knee
                    # DOWN on ground, shin folded flat behind, toes pointed
            legA=((hx+sx*30,562),(hx+sx*90,620),(hx+sx*80,704))
            legB=((hx-sx*28,564),(hx-sx*16,700),(hx-sx*134,716))
        elif f==2:  # HIP DROP side-sit on fall-side hip, legs swept away
            legA=((hx-sx*14,624),(hx-sx*98,646),(hx-sx*152,710))
            legB=((hx+sx*24,618),(hx-sx*50,600),(hx-sx*106,716))
        elif f==3:  # TORSO FALL, elbow collapse
            legA=((hx-sx*16,642),(hx-sx*118,676),(hx-sx*188,710))
            legB=((hx+sx*20,630),(hx-sx*74,642),(hx-sx*90,720))
        elif f==4:  # PRONE distinct: A extended low, B knee raised bent
            legA=((hx-sx*14,662),(hx-sx*108,684),(hx-sx*190,706))
            legB=((hx+sx*14,638),(hx-sx*70,606),(hx-sx*52,718))
        else:       # POOLED final: head/arms/legs separated, no mound
            legA=((hx-sx*14,666),(hx-sx*112,688),(hx-sx*194,710))
            legB=((hx+sx*14,642),(hx-sx*76,612),(hx-sx*56,722))
        bf = 0.20 if f < 2 else 0.04
        se_ = None if f==0 else (0.16 if f==1 else 0.07)
        if f>=3:  # torso first, LIMBS ON TOP distinct (no mound merge)
            body = paste_over(body, torso)
            body = paint_drape(body, joints, sx, f, pool_rx, back_only=True)
            _im=Image.fromarray(body); _dr=ImageDraw.Draw(_im)
            _dr.line([hip,((legA[2][0]+legB[2][0])/2,(legA[2][1]+legB[2][1])/2)],
                     fill=OUTLINE,width=9)
            body=np.array(_im)
            body=paint_leg(body,*legA,GROUND-1,-sx,"point",dark=True,
                           boot_frac=bf,skin_end=0.20 if f>=4 else se_)
            body=paint_leg(body,*legB,GROUND-1,-sx,"point",
                           boot_frac=bf,skin_end=0.34 if f>=4 else se_)
        else:
            body=paint_leg(body,*legA,GROUND-1,-sx if f>=2 else -0.4,
                           "flat" if f<2 else "point",dark=True,boot_frac=bf,
                           skin_end=se_)
            body=paint_leg(body,*legB,GROUND-1,-sx if f>=1 else 0.4,
                           "flat" if f==0 else "toe",boot_frac=bf,skin_end=se_)
            body = paste_over(body, torso)
            body = paint_drape(body, joints, sx, f, pool_rx, back_only=True)
        if f>=4:  # skin neck ribbon bridging head gap
            _im=Image.fromarray(body); _dr=ImageDraw.Draw(_im)
            _ribbon(_dr,[neck_j,lerp(neck_j,head_eff,0.55),head_eff],
                    [26,22,26],SKIN_SH)
            body=np.array(_im)
        body = hair_spill(body, head_eff, sx, f)
        # shoulders from chest segment transform (anatomy follows spine)
        sh  = pt_seg(ARMS_IDLE[d][-1][0], src_piv[2], chest_j, sx*angs[2], PSC)
        sh2 = pt_seg(ARMS_IDLE[d][0][0], src_piv[2], chest_j, sx*angs[2], PSC) if two else None
        if f==0:
            elbow=(sh[0]+sx*48,sh[1]+92); hand=(elbow[0]+sx*60,elbow[1]+80); curl=20
        elif f==1:  # reach toward ground beside front knee
            elbow=(sh[0]+sx*58,sh[1]+84)
            tgt=(elbow[0]+sx*24,714)
            hand=_add(elbow,_unit((tgt[0]-elbow[0],tgt[1]-elbow[1])),108); curl=24
        elif f==2:  # support arm straight, hand planted (full extension)
            tgt=(hx+sx*134,720)
            hand=_add(sh,_unit((tgt[0]-sh[0],tgt[1]-sh[1])),
                      min(216.0,math.hypot(tgt[0]-sh[0],tgt[1]-sh[1])))
            elbow=_add(lerp(sh,hand,0.52),(sx*5,-3)); curl=26
        elif f==3:  # elbow collapse: elbow drops to ground, forearm flat
            elbow=_add(sh,_unit((sx*52,706-sh[1])),104)
            hand=_add(elbow,_unit((sx*98,716-elbow[1])),108); curl=38
        elif f==4:  # prone: near arm EXTENDED forward past head
            elbow=(sh[0]+sx*62,sh[1]+46)
            tgt=(head_eff[0]+sx*76,706)
            hand=_add(elbow,_unit((tgt[0]-elbow[0],tgt[1]-elbow[1])),112); curl=8
        else:       # pooled: arm extended past head, hand flat separated
            elbow=(sh[0]+sx*66,sh[1]+50)
            tgt=(head_eff[0]+sx*80,710)
            hand=_add(elbow,_unit((tgt[0]-elbow[0],tgt[1]-elbow[1])),112); curl=6
        elb2_ang=None; hand2=None
        if two:
            if f<=2:  # far hand clutches chest through the fall
                el2=(sh2[0]-sx*34,sh2[1]+96)
                hand2=lerp(chest_j,neck_j,0.45); c2=54
            else:     # far arm bent, elbow out, hand by hip (distinct)
                el2=(sh2[0]-sx*28,sh2[1]+86)
                hand2=(hx-sx*18,hy+62); c2=38
            body=paint_arm(body,sh2,el2,hand2,dark=True,curl=c2,thumb_side=sx,
                           halo=(f>=3))
            elb2_ang=joint_angle(sh2,el2,hand2)
        body=paint_arm(body,sh,elbow,hand,curl=curl,thumb_side=-sx,halo=(f>=3))
        elb_ang=joint_angle(sh,elbow,hand)
        layers = {"body":body, "weapon":np.zeros((H,W,4),np.uint8)}
        # spine core (back dirs): nodes ride the flexed spine chain
        core = np.zeros((H,W,4),np.uint8)
        if d in ("n","ne","nw"):
            im=Image.fromarray(core); dr=ImageDraw.Draw(im)
            for t,r in ((0.18,11),(0.45,10),(0.72,9)):
                cpt=lerp(neck_j,waist_j,t)
                dr.ellipse([cpt[0]-r,cpt[1]-r*0.85,cpt[0]+r,cpt[1]+r*0.85],
                           fill=CORE_DK,outline=GOLD_DK,width=2)
                dr.ellipse([cpt[0]-r*0.62,cpt[1]-r*0.52,cpt[0]+r*0.62,cpt[1]+r*0.52],fill=CORE)
                dr.ellipse([cpt[0]-3,cpt[1]-3,cpt[0]+3,cpt[1]+3],fill=CORE_HI)
            core=np.array(im)
        layers["core"]=shift(core,(di%3-1)*3,di%2*2)  # per-dir core offset
        # scarf: wrap at flexed neck + tail arc length == idle tail
        scarf = paint_wrap(np.zeros((H,W,4),np.uint8), neck_j, angs, sx)
        start = (neck_j[0]+sx*20, neck_j[1]+12)
        path = death_tail_path(start, f, sx, idle_tail)
        im=Image.fromarray(scarf); dr=ImageDraw.Draw(im)
        paint_scarf_ribbon(dr, path, 34, 8)  # bend + taper, split tip
        layers["scarf"]=shift(np.array(im),(di%3-1)*4,(di%2)*3)  # per-dir drape offset, arc length unchanged
        if f<=2:
            halo_c=(head_j[0]+sx*(10+6*f),head_j[1]-(58-8*f)); tilt=sx*(14+8*f)
        elif f==3:
            halo_c=(head_j[0]-sx*16,head_j[1]-34); tilt=sx*42
        else:  # halo past head on ground, clear of scarf pool toward hips
            halo_c=(head_eff[0]+sx*96,724); tilt=sx*7
        layers,halo_c=halo_at(layers,halo_c,tilt,d)
        layers["effects"]=shadow(di,shadow_w)
        emit("death",d,f,fit_layers(layers),ground_align=True,center_x=1.0)
        POSE[f"death_{d}_f{f}"]={
            "stage":("stagger","kneel","hip_drop","torso_fall",
                     "prone_settle","pooled_final")[f],
            "head":[round(head_j[0]),round(head_j[1])],
            "neck":[round(neck_j[0]),round(neck_j[1])],
            "hip":[round(hx),round(hy)],
            "spine_angs":angs,"spine_spread_deg":max(angs)-min(angs),
            "rigid_rotation":False,"uniform_scale":PSC,"shear":0,
            "scarf_tail_len_px":round(tail_len_of(path),1),
            "idle_scarf_tail_len_px":round(idle_tail,1),
            "scarf_tail_len_ratio":round(tail_len_of(path)/idle_tail,3),
            "knee_ang_A":joint_angle(*legA),"knee_ang_B":joint_angle(*legB),
            "elbow_ang":elb_ang,"elbow2_ang":elb2_ang,
            "arm_len_near":arm_lengths(sh,elbow,hand),
            "ankle_sep":round(math.hypot(legA[2][0]-legB[2][0],
                                         legA[2][1]-legB[2][1]),1),
            "hand_sep":round(math.hypot(hand[0]-hand2[0],hand[1]-hand2[1]),1) if hand2 else None,
            "pool_rx":pool_rx,
            "halo_center":[round(halo_c[0]),round(halo_c[1])],
            "halo_head_dist":round(math.hypot(halo_c[0]-head_j[0],
                                              halo_c[1]-head_j[1]),1),
            "fall_sx":sx,"head_eff":[round(head_eff[0]),round(head_eff[1])],
            "legA":[[round(q[0]),round(q[1])] for q in legA],
            "legB":[[round(q[0]),round(q[1])] for q in legB],
            "hand":[round(hand[0]),round(hand[1])],
            "elbow":[round(elbow[0]),round(elbow[1])],
            "hand2":[round(hand2[0]),round(hand2[1])] if hand2 else None,
            "knee_sep":round(math.hypot(legA[1][0]-legB[1][0],
                                        legA[1][1]-legB[1][1]),1)}


_pp = os.path.join(ROOT,"pose_metrics.json")
if ONLY and os.path.exists(_pp):
    _old = json.load(open(_pp)); _old.update(POSE); POSE = _old
json.dump(POSE,open(_pp,"w"),indent=1)
print("built cycle30-a", ONLY or "all")
