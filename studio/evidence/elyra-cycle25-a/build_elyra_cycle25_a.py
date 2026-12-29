#!/usr/bin/env python3
"""Elyra cycle25 lane A candidate. Source: cycle24-a idle identity only;
every state rebuilt from the cleaned idle base (no cycle24 walk/hurt/death
pixels reused, so no black erasure blocks / segment ghosts carry over).

Cycle25 fixes vs cycle24 artist/QC:
- hurt: clutch glove on sternum (y~252, chest not waist), full connected
  shoulder-elbow-wrist-glove arm, NO rectangular erase-fill (arm-capsule
  erase to transparent + torso-shaped restore only), recoil warp through
  face/head/shoulders/chest + halo lag, staggered braced legs.
- death: buckle -> kneel (grounded knee, shin folded back, other foot
  planted) -> side-collapse -> prone side-lying; head never cut from torso
  (no guillotine), halo offset clear of neck, waist join covered by sash/
  skirt hem, arms painted full and bent, legs anatomical (no 138deg fold).
- walk: diagonal foot separation enforced every frame (feet pushed apart
  to >=88px, outlined boots cannot merge), FULL arm counter-swing
  (upper arm + forearm + glove repainted), back-dir forearms connected
  elbow-to-glove, boots repainted with heavier armour mass.
- idle: visible breathing (head/chest rise 7px, chest widen, halo bob,
  scarf-tail sway), spine core SHORT 3 segments upper back only,
  back scarf shortened to mid-back ribbon (not cloak), ne/nw feet repainted
  clean armoured boots.
- scarf layer: purple-dominant pixels only (body ghost removed).
8 dirs idle/walk/hurt/death, 6 layers, shared cycle21 palette byte-identical,
MC body>core>scarf>halo>weapon>effects, exact recomposite master+cell.
Candidate only; Neonyne verdict NOT RUN. Pixel Snapper NOT used."""
import json, math, os, sys
ONLY = set(sys.argv[1:]) or None
def want(st): return ONLY is None or st in ONLY
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-cycle24-a")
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
def emit(state,d,f,layers,ground_align=False):
    base = f"elyra_{state}_{d}_f{f}"
    layers = clean_small({k: v.copy() for k,v in layers.items()})
    if ground_align:
        op = np.zeros((H,W),bool)
        for k in MC: op |= layers[k][...,3] > 0
        ys,xs = np.where(op)
        bys = np.where(layers["body"][...,3] > 0)[0]
        dy = (GROUND-1) - bys.max(); dx = 0
        if xs.max()+dx > 503: dx = 503-xs.max()
        if xs.min()+dx < 8: dx = 8-xs.min()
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
SKIN=col((232,190,158)); SKIN_SH=col((196,150,118)); SKIN_DK=col((160,116,90))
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
def paint_leg(body,hip,knee,ankle,sole,toe_dir,state,dark=False,scale=1.0):
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    boot_fill = BOOT_DK if dark else BOOT
    plate = BOOT if dark else BOOT_SH
    skin = SKIN_SH if dark else SKIN
    s = scale
    boot_top = lerp(hip,knee,0.38)
    limb(dr,hip,lerp(hip,knee,0.50),70*s,56*s,skin,SKIN_SH if not dark else SKIN_DK)
    limb(dr,boot_top,knee,60*s,52*s,boot_fill,plate)
    limb(dr,knee,ankle,52*s,38*s,boot_fill,plate)
    # outer armour plate on shin + centre ridge
    off = (10*s if toe_dir>=0 else -10*s)
    seg_poly(dr,(knee[0]+off,knee[1]+14),(ankle[0]+off*0.7,ankle[1]-10),20*s,14*s,plate)
    seg_poly(dr,(boot_top[0]-off*0.6,boot_top[1]+10),(ankle[0]-off*0.4,ankle[1]-8),6*s,5*s,BOOT_HI if not dark else BOOT_SH)
    # gold boot-top band
    seg_poly(dr,lerp(hip,knee,0.36),lerp(hip,knee,0.44),62*s,60*s,GOLD_DK)
    seg_poly(dr,lerp(hip,knee,0.385),lerp(hip,knee,0.42),62*s,61*s,GOLD)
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

def paint_arm(body,shoulder,elbow,hand,dark=False,glove_r=19):
    """FULL arm: upper arm + forearm + glove, one connected chain."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    skin = SKIN_DK if dark else SKIN_SH
    hi = SKIN_SH if dark else SKIN
    dr.ellipse([shoulder[0]-25,shoulder[1]-15,shoulder[0]+25,shoulder[1]+17],fill=skin,outline=OUTLINE,width=2)
    limb(dr,shoulder,elbow,27,21,skin,hi)
    dr.ellipse([elbow[0]-11,elbow[1]-11,elbow[0]+11,elbow[1]+11],fill=skin)
    wrist = lerp(elbow,hand,0.74)
    limb(dr,elbow,wrist,21,17,skin,hi)
    seg_poly(dr,lerp(elbow,hand,0.68),lerp(elbow,hand,0.82),25,24,GOLD)
    seg_poly(dr,lerp(elbow,hand,0.71),lerp(elbow,hand,0.79),25,24,GOLD_DK)
    limb(dr,wrist,hand,21,24,GLOVE)
    r = glove_r
    dr.ellipse([hand[0]-r,hand[1]-r+2,hand[0]+r,hand[1]+r+3],fill=GLOVE,outline=GOLD,width=3)
    for i in range(3):
        fx = hand[0]-11+i*11
        dr.arc([fx-7,hand[1]-4,fx+7,hand[1]+15],300,150,fill=GOLD,width=2)
    return np.array(im)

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
        seg_poly(dr,sh,el,58,54,255); seg_poly(dr,el,ha,54,58,255)
        dr.ellipse([ha[0]-28,ha[1]-28,ha[0]+28,ha[1]+30],fill=255)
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

def skirt_hem(body,cx,top_y,sway,half=86):
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    for cxh,ln in ((cx-half*0.58,34),(cx,46),(cx+half*0.58,34)):
        dr.polygon([(cxh-26,top_y),(cxh+26,top_y),(cxh+sway,top_y+ln)],fill=DRESS,outline=OUTLINE,width=2)
        dr.line([(cxh-26,top_y),(cxh+sway,top_y+ln)],fill=PURPLE_DK,width=3)
    dr.line([(cx-half,top_y+2),(cx,top_y+16),(cx+half,top_y+2)],fill=GOLD_DK,width=4)
    return np.array(im)

def back_skirt_panel(body,cx,top_y,half):
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    dr.polygon([(cx-half,top_y),(cx+half,top_y),(cx+half*0.62,top_y+92),
                (cx,top_y+62),(cx-half*0.62,top_y+92)],fill=DRESS,outline=OUTLINE,width=2)
    dr.line([(cx-half,top_y+4),(cx,top_y+20),(cx+half,top_y+4)],fill=GOLD_DK,width=4)
    dr.line([(cx-half*0.62,top_y+92),(cx,top_y+62),(cx+half*0.62,top_y+92)],fill=PURPLE_DK,width=3)
    return np.array(im)

# ---------- cleaned identity base ----------
def clean_base(d):
    src = {k: load(os.path.join(SRC,"idle",d,"layers",
           f"elyra_idle_{d}_f0_{k}_512x768.png")) for k in MC}
    body, scarf, core, halo = src["body"].copy(), src["scarf"].copy(), \
        np.zeros((H,W,4),np.uint8), src["halo"].copy()
    # scarf layer ONLY scarf: purple-dominant pixels, ghost removed
    rgb = scarf[...,:3].astype(int)
    purple = (scarf[...,3]>0) & (rgb[...,2]>rgb[...,0]+18) & (rgb[...,2]>=rgb[...,1]+18)
    scarf[~purple] = 0
    # back scarf not cloak: shorten tail to mid-back with tapered tip
    if d in ("n","ne","nw"):
        rows = np.where((YY>=408)&(YY<452)&(scarf[...,3]>0))
        tail_cx = float(np.median(rows[1])) if len(rows[1]) else TORSO[d][0]-70
        cut = 446 - np.abs(XX-tail_cx)*0.30
        scarf[(YY>cut)] = 0
        im = Image.fromarray(scarf); dr = ImageDraw.Draw(im)
        dr.polygon([(tail_cx-15,424),(tail_cx+15,424),(tail_cx-4,468)],fill=PURPLE_DK)
        dr.polygon([(tail_cx-9,424),(tail_cx+9,424),(tail_cx-4,460)],fill=PURPLE)
        scarf = np.array(im)
    # spine core SHORT: exactly 3 segments, upper back only
    if d in ("n","ne","nw"):
        cx = {"n":266,"ne":264,"nw":246}[d]
        im = Image.fromarray(core); dr = ImageDraw.Draw(im)
        for i,cy in enumerate((186,210,234)):
            ccx = cx + (2 if i==1 else 0)
            dr.ellipse([ccx-12,cy-9,ccx+12,cy+9],fill=CORE_DK,outline=GOLD_DK,width=2)
            dr.ellipse([ccx-8,cy-6,ccx+8,cy+6],fill=CORE)
            dr.ellipse([ccx-3,cy-3,ccx+3,cy+3],fill=CORE_HI)
        core = np.array(im)
    # ne/nw feet clean: repaint shins+boots over messy fragments
    if d in ("ne","nw"):
        if d=="ne": knees,ankles,toe = [(250,588),(312,588)],[(246,704),(308,704)],0.55
        else:       knees,ankles,toe = [(216,588),(278,588)],[(210,704),(272,704)],-0.55
        body[600:GROUND,208:352] = 0
        for i in (0,1):
            body = paint_leg(body,(knees[i][0],500),knees[i],ankles[i],
                             GROUND-1,toe,"flat",dark=(i==0),scale=0.98)
        body = back_skirt_panel(body,TORSO[d][0],452,TORSO[d][3]+6)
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
def base(d): return {k: v.copy() for k,v in BASE[d].items()}

# ================= IDLE: visible breathing =================
for d in DIRS:
    if not want("idle"): continue
    cx = TORSO[d][0]
    for f,b in enumerate((0.0,0.55,1.0,0.45)):
        layers = base(d)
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
        emit("idle",d,f,layers,ground_align=True)
    POSE[f"idle_{d}"] = {"breath_rise_px":[0,3.85,7,3.15]}

# ================= WALK =================
GAIT = [( 1.00,0.00,"contact", 8,34),( 0.55,0.00,"flat",15,32),
        ( 0.00,0.00,"flat", 7,32),(-0.55,0.00,"heel",19,48),
        (-1.00,0.10,"toe",27,64),(-0.45,1.00,"swing",46,38),
        ( 0.15,0.85,"swing",36,38),( 0.75,0.35,"swing",15,36)]
WALKCFG = {  # hips(L,R), stride A, lift, toe, leg erase box, min foot sep
 "s": ((214,298),16,52,0.35,(166,462,346,768),78),
 "n": ((214,298),16,52,-0.35,(166,462,346,768),78),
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
        sway = int(round(7*math.sin(phase)))*(-1 if d in ("w","sw","nw") else 1)
        bob = (0,-2,-4,-2,0,-2,-4,-2)[f]
        for k in ("body","core","scarf"):
            layers[k] = warp(layers[k],
                lambda y,sway=sway: sway*(0.35+0.65*taper(y,470,680)),
                lambda y,bob=bob: bob*taper(y,430,560), cx=cx)
        layers["halo"] = shift(layers["halo"],sway,bob)
        body = erase_arms(layers["body"],d,arms=[((sh[0]+sway,sh[1]+bob),(el[0]+sway,el[1]+bob),(ha[0]+sway,ha[1]+bob),leg) for sh,el,ha,leg in ARMS_IDLE[d]])
        x0,y0,x1,y1 = box; body[y0:y1,x0:x1] = 0
        leg_dx = [GAIT[(f+4*leg)%8][0] for leg in range(2)]
        # feet first: enforce separation ALL frames
        feet = []
        for leg in range(2):
            hipx = (hipLx if leg==0 else hipRx)+sway
            if d in ("s","n"):
                footx = hipx + (12 if leg==0 else -12)*leg_dx[leg]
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
            sh,el,ha,leg = arms[ai]
            sh2 = (sh[0]+sway,sh[1]+bob)
            counter = -leg_dx[leg]      # arm opposite same-side leg
            if d in ("s","n"):
                out = -1 if ai==0 else 1
                hand = (sh2[0]+out*(30+15*leg_dx[leg]), sh2[1]+218-22*max(0,counter))
                elbow = (sh2[0]+out*30, sh2[1]+114)
            else:
                hand = (sh2[0]+fwd*66*counter, sh2[1]+220-30*abs(counter))
                elbow = (sh2[0]+fwd*(34*counter+16)+(6 if ai==0 else -6), sh2[1]+116)
            return sh2,elbow,hand
        # far arm behind legs, near arm after legs
        far_ai = order_arm[0]; near_ai = order_arm[-1]
        if len(arms)>1:
            sh2,el2,ha2 = arm_pose(far_ai)
            body = paint_arm(body,sh2,el2,ha2,dark=True)
            hand_xs.append(round(ha2[0],1))
        order_leg = [0,1] if d in ("e","se","ne","s") else [1,0]
        for leg in order_leg:
            kk = (f+4*leg)%8
            dxf,liftf,state,bend,ank_rise = GAIT[kk]
            hipx = (hipLx if leg==0 else hipRx)+sway
            hip = (hipx,472+bob)
            footx = feet[leg]
            if d in ("s","n"):
                scale = 1.07 if dxf>0.3 else (0.94 if dxf<-0.3 else 1.0)
                if d=="n": scale = 2.0-scale
                knee = ((hipx+footx)/2+(bend*0.45 if leg else -bend*0.45),
                        602+bob-liftf*24)
            else:
                scale = 0.94 if leg==order_leg[0] else 1.03
                knee = ((hipx+footx)/2+fwd*bend, 604+bob-liftf*28)
            sole = GROUND-1-int(round(L*liftf))
            ankle = (footx,sole-ank_rise)
            toe_d = toe if d not in ("s","n") else (0.4 if leg else -0.4)
            body = paint_leg(body,hip,knee,ankle,sole,toe_d,state,
                             dark=(leg==order_leg[0]),scale=scale)
        body = skirt_hem(body,cx+sway,458+bob,int(round(10*math.sin(phase-0.9))),
                         half=TORSO[d][3]+8)
        if d in ("n","ne","nw"):
            body = back_skirt_panel(body,cx+sway,452+bob,TORSO[d][3]+6)
        sh2,el2,ha2 = arm_pose(near_ai)
        body = paint_arm(body,sh2,el2,ha2,dark=False)
        hand_xs.append(round(ha2[0],1))
        layers["body"] = body
        emit("walk",d,f,layers,ground_align=True)
        POSE[f"walk_{d}_f{f}"] = {"foot_x":[round(v,1) for v in feet],
                                  "foot_sep":round(abs(feet[1]-feet[0]),1)}
    POSE[f"walk_{d}_hand_x_range"] = [min(hand_xs),max(hand_xs)]

# ================= HURT =================
FX = {"s":0,"se":0.7,"e":1,"ne":0.7,"n":0,"nw":-0.7,"w":-1,"sw":-0.7}
for d in DIRS:
    if not want("hurt"): continue
    cx,ht,hw,hh = TORSO[d]; fx = FX[d]
    clutch_ai = 1 if d in ("s","se","e","ne","n") and len(ARMS_IDLE[d])>1 else 0
    if d=="e": clutch_ai = 0
    side = 1 if clutch_ai==1 or d=="e" else -1
    for f in range(4):
        layers = base(d)
        S = (20,30,24,9)[f]                       # recoil strength
        recoil_dx = -fx*S if fx else (-0.35*S if d=="s" else 0.35*S)
        def dx_y(y,S=S,recoil_dx=recoil_dx):
            t = 1.15 if y<180 else (0.85 if y<320 else 0.85*taper(y,320,470))
            return recoil_dx*t
        def dy_y(y,f=f):
            head = (5,9,7,2)[f]
            return head*(1.0 if y<180 else taper(y,180,340))  # chin tuck down
        for k in ("body","core","scarf"):
            layers[k] = warp(layers[k],dx_y,dy_y,cx=cx)
        # halo lags behind recoil, tilts
        layers["halo"] = affine(layers["halo"],YY>=0,(256,45),
                                (6 if recoil_dx<0 else -6)*(S/30),
                                (256+recoil_dx*1.3,45-4))
        body = layers["body"]
        # erase BOTH original arms (capsule, transparent) + torso restore;
        # note warp moved arms: erase at warped positions
        warped_arms = []
        for sh,el,ha,leg in ARMS_IDLE[d]:
            warped_arms.append(((sh[0]+dx_y(sh[1]),sh[1]+dy_y(sh[1])),
                                (el[0]+dx_y(el[1]),el[1]+dy_y(el[1])),
                                (ha[0]+dx_y(ha[1]),ha[1]+dy_y(ha[1])),leg))
        body = erase_arms(body,d,arms=warped_arms)
        # braced staggered legs (recoil step back)
        x0,y0,x1,y1 = WALKCFG[d][4]; body[y0:y1,x0:x1] = 0
        hipL,hipR = WALKCFG[d][0]
        brace = (0.7,1.0,0.9,0.4)[f]
        if d in ("s","n"):
            feet = [cx-54,cx+54]; knees=[(cx-58,606),(cx+58,600)]
            toes=[-0.4,0.4]
        else:
            back = -fx*62*brace; front = fx*30*brace
            feet = [hipL+back,hipR+front] if fx>0 else [hipL+front,hipR+back]
            knees = [((hipL+feet[0])/2+fx*16,604),((hipR+feet[1])/2+fx*20,600)]
            toes = [toe if (toe:=WALKCFG[d][3]) else 0.4]*2
        order_leg = [0,1] if d in ("e","se","ne","s") else [1,0]
        for leg in order_leg:
            hipx = hipL if leg==0 else hipR
            body = paint_leg(body,(hipx,472),knees[leg],(feet[leg],704),
                             GROUND-1,toes[leg],"flat",
                             dark=(leg==order_leg[0]),scale=1.0)
        body = skirt_hem(body,cx,458,int(-fx*8*brace),half=hh+8)
        if d in ("n","ne","nw"):
            body = back_skirt_panel(body,cx,452,hh+6)
        # trailing arm first (full, bent, thrown back)
        for ai,(sh,el,ha,leg) in enumerate(warped_arms):
            if ai==clutch_ai: continue
            elbow = (sh[0]+( -26 if ai==0 else 26)-fx*18*brace, sh[1]+112)
            hand = (elbow[0]-fx*34*brace+( -4 if ai==0 else 4), sh[1]+222)
            body = paint_arm(body,sh,elbow,hand,dark=(ai==0))
        # CLUTCH: glove on STERNUM (chest), elbow tucked low-out
        sh = warped_arms[clutch_ai][0]
        grip = (0.85,1.0,0.95,0.6)[f]
        hand_y = 252 + (26 if f==3 else 0)          # chest, never waist (~340)
        hand = (cx+dx_y(252)+side*12, hand_y)
        elbow = (cx+dx_y(350)+side*(hh-2), 338-8*grip)
        body = paint_arm(body,sh,elbow,hand,dark=False,glove_r=23)
        # fingers gripping dress: gold arcs over glove top
        im = Image.fromarray(body); dr = ImageDraw.Draw(im)
        for i in range(3):
            fx_ = hand[0]-12+i*12
            dr.arc([fx_-8,hand[1]-16,fx_+8,hand[1]+6],200,340,fill=GOLD,width=3)
        body = np.array(im)
        layers["body"] = body
        layers["effects"] = np.zeros((H,W,4),np.uint8)
        emit("hurt",d,f,layers,ground_align=True)
        POSE[f"hurt_{d}_f{f}"] = {"clutch_hand":[round(hand[0],1),hand[1]],
                                  "clutch_elbow":[round(elbow[0],1),round(elbow[1],1)],
                                  "recoil_dx_head":round(dx_y(120),1)}

# ================= DEATH =================
FALL = {"s":-1,"se":-1,"e":-1,"ne":-1,"n":-1,"nw":1,"w":1,"sw":1}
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

for d in DIRS:
    if not want("death"): continue
    sx = FALL[d]; cx,ht,hw,hh = TORSO[d]; hip0 = (cx,400)
    toe = 1 if d in ("e","se","ne") else -1
    di = DIRS.index(d)
    # clean torso: arms erased upright, legs erased central; pose paints limbs
    clean = base(d)
    clean["body"] = erase_arms(clean["body"],d)
    x0,y0,x1,y1 = WALKCFG[d][4]; clean["body"][y0:y1,x0:x1] = 0
    clean["body"][488:,:] = 0   # long skirt panels -> pooled hem, not wedge
    def torso_layers(hip,ang,lower_ang=None,scale=1.0):
        layers = {}
        for k in ("body","core"):
            a = clean[k]; out = np.zeros((H,W,4),np.uint8)
            out = paste_over(out,affine(a,(YY>=345),hip0,
                                        lower_ang if lower_ang is not None else ang*0.35,hip,scale=scale))
            out = paste_over(out,affine(a,(YY<455),hip0,ang,hip,scale=scale))  # overlap, no seam cut
            layers[k] = out
        a = clean["scarf"]; out = np.zeros((H,W,4),np.uint8)
        out = paste_over(out,affine(a,(YY>=300),hip0,ang*0.5,(hip[0]-sx*16,hip[1]+22),scale=scale))
        out = paste_over(out,affine(a,(YY<380),hip0,ang,hip,scale=scale))
        layers["scarf"] = out
        layers["weapon"] = np.zeros((H,W,4),np.uint8)
        return layers
    def shoulder_pt(hip,ang,ai):
        sh = ARMS_IDLE[d][ai][0] if ai < len(ARMS_IDLE[d]) else ARMS_IDLE[d][0][0]
        return rot_pt(sh,hip0,ang,hip)
    def sash(body,hip,ang):
        # waist join cover: rotated skirt-hem band over segment overlap
        im = Image.fromarray(body); dr = ImageDraw.Draw(im)
        c = math.cos(math.radians(ang)); s = math.sin(math.radians(ang))
        def rp(lx,ly): return (hip[0]+c*lx-s*ly, hip[1]+s*lx+c*ly)
        pts = [rp(-hh+2,30),rp(hh-2,30),rp(hh-16,58),rp(0,74),rp(-hh+16,58)]
        dr.polygon(pts,fill=DRESS,outline=OUTLINE,width=2)
        dr.line([rp(-hh+2,36),rp(0,48),rp(hh-2,36)],fill=GOLD_DK,width=4)
        dr.line([rp(-hh+16,58),rp(0,74),rp(hh-16,58)],fill=PURPLE_DK,width=3)
        return np.array(im)
    def death_core_shift(layers,hip):
        if d not in ("n","ne","nw"): return layers
        op = layers["core"][...,3] > 0
        if not op.any(): return layers
        ys,xs = np.where(op); cxm,cym = xs.mean(),ys.mean()
        vx,vy = hip[0]-cxm,hip[1]-cym; L = max(1.0,math.hypot(vx,vy))
        layers["core"] = shift(layers["core"],int(round(vx/L*74)),
                               int(round(vy/L*74)))
        return layers
    def halo_at(layers,center,tilt):
        layers["halo"] = affine(clean["halo"],YY>=0,(256,45),tilt,center)
        return layers
    # ---- f0 buckle
    hip = (256+sx*14,468); ang = sx*19
    layers = torso_layers(hip,ang)
    body = layers["body"]
    body = paint_leg(body,(hip[0]-44,486),(hip[0]-66+sx*18,608),(hip[0]-52,704),
                     GROUND-1,-0.4,"flat",dark=True)
    body = paint_leg(body,(hip[0]+44,486),(hip[0]+70+sx*22,600),(hip[0]+56,704),
                     GROUND-1,0.4,"flat")
    body = sash(body,hip,ang)
    sh = shoulder_pt(hip,ang,-1)
    body = paint_arm(body,sh,(sh[0]+sx*42,sh[1]+98),(sh[0]+sx*52,sh[1]+192))
    if len(ARMS_IDLE[d])>1:
        sh2 = shoulder_pt(hip,ang,0)
        body = paint_arm(body,sh2,(sh2[0]-sx*8,sh2[1]+112),(sh2[0]+sx*20,sh2[1]+150),
                         dark=True)   # clutching as she buckles
    layers["body"] = body
    head = rot_pt((cx,92),hip0,ang,hip)
    layers = halo_at(layers,(head[0]+sx*10,head[1]-58),sx*14)
    layers["effects"] = shadow(di,118)
    emit("death",d,0,fit_layers(death_core_shift(layers,hip)),ground_align=True)
    POSE[f"death_{d}_f0"] = {"head":[round(head[0]),round(head[1])],"ang":ang}
    # ---- f1 kneel: grounded knee + folded shin, other foot planted
    hip = (256+sx*20,544); ang = sx*33
    layers = torso_layers(hip,ang)
    body = layers["body"]
    knee_g = (hip[0]+sx*58,700)                       # kneeling knee grounded
    ankle_fold = (hip[0]-sx*96,716)                   # shin folded back on ground
    body = paint_leg(body,(hip[0]+sx*36,560),knee_g,ankle_fold,GROUND-1,-sx,"toe")
    knee_p = (hip[0]-sx*102,618); ankle_p = (hip[0]-sx*94,704)  # planted leg
    body = paint_leg(body,(hip[0]-sx*34,560),knee_p,ankle_p,GROUND-1,toe,"flat",dark=True)
    body = sash(body,hip,ang)
    sh = shoulder_pt(hip,ang,-1)                      # reaching arm, bent
    elbow = (sh[0]+sx*62,sh[1]+96); hand = (elbow[0]-sx*6,706)
    body = paint_arm(body,sh,elbow,hand)
    if len(ARMS_IDLE[d])>1:
        sh2 = shoulder_pt(hip,ang,0)
        chest = rot_pt((cx,258),hip0,ang,hip)
        body = paint_arm(body,sh2,(sh2[0]-sx*26,sh2[1]+104),chest,dark=True,glove_r=20)
    layers["body"] = body
    head = rot_pt((cx,92),hip0,ang,hip)
    layers = halo_at(layers,(head[0]+sx*16,head[1]-54),sx*20)
    layers["effects"] = shadow(di,152)
    emit("death",d,1,fit_layers(death_core_shift(layers,hip)),ground_align=True)
    POSE[f"death_{d}_f1"] = {"head":[round(head[0]),round(head[1])],"ang":ang,
                             "knee_grounded":list(knee_g),"ankle_folded":list(ankle_fold),
                             "planted_ankle":list(ankle_p)}
    # ---- f2 side-collapse
    hip = (256-sx*18,606); ang = sx*60; PSC2 = 0.92
    layers = torso_layers(hip,ang,scale=PSC2)
    def scaled2(pt): return (hip[0]+(pt[0]-hip[0])*PSC2, hip[1]+(pt[1]-hip[1])*PSC2)
    body = layers["body"]
    # legs folding: near leg knee bent shin along ground, far leg trailing
    body = paint_leg(body,(hip[0]-sx*6,620),(hip[0]-sx*118,668),(hip[0]-sx*196,712),
                     GROUND-1,-sx,"toe",dark=True)
    body = paint_leg(body,(hip[0]+sx*30,626),(hip[0]-sx*64,694),(hip[0]-sx*158,720),
                     GROUND-1,-sx,"toe")
    body = sash(body,hip,ang)
    sh = scaled2(shoulder_pt(hip,ang,-1))             # supporting arm bent
    elbow = (sh[0]+sx*64,sh[1]+62); hand = (elbow[0]-sx*30,710)
    body = paint_arm(body,sh,elbow,hand)
    if len(ARMS_IDLE[d])>1:
        sh2 = scaled2(shoulder_pt(hip,ang,0))
        body = paint_arm(body,sh2,(sh2[0]+sx*20,sh2[1]+88),
                         (sh2[0]+sx*66,sh2[1]+128),dark=True)
    layers["body"] = body
    # scarf pooling on ground (purple only, scarf layer)
    im = Image.fromarray(layers["scarf"]); dr = ImageDraw.Draw(im)
    dr.polygon([(hip[0]+sx*40,700),(hip[0]+sx*118,716),(hip[0]+sx*128,730),
                (hip[0]+sx*34,728)],fill=col((40,26,66)))
    dr.line([(hip[0]+sx*44,704),(hip[0]+sx*114,718)],fill=PURPLE,width=3)
    layers["scarf"] = np.array(im)
    head = scaled2(rot_pt((cx,92),hip0,ang,hip))
    layers = halo_at(layers,(head[0]+sx*18,head[1]-40),sx*30)
    layers["effects"] = shadow(di,196)
    emit("death",d,2,fit_layers(death_core_shift(layers,hip)),ground_align=True)
    POSE[f"death_{d}_f2"] = {"head":[round(head[0]),round(head[1])],"ang":ang}
    # ---- f3 prone side-lying: torso near-horizontal, legs extended stacked
    hip = (256-sx*34,656); ang = sx*83; PSC = 0.85
    layers = torso_layers(hip,ang,lower_ang=sx*70,scale=PSC)
    def scaled(pt): return (hip[0]+(pt[0]-hip[0])*PSC, hip[1]+(pt[1]-hip[1])*PSC)
    body = layers["body"]
    # far leg extended, slight knee bend; near leg stacked over it
    body = paint_leg(body,(hip[0]-sx*18,664),(hip[0]-sx*118,684),(hip[0]-sx*202,702),
                     GROUND-1,-sx,"point",dark=True,scale=0.96)
    body = paint_leg(body,(hip[0]-sx*4,646),(hip[0]-sx*106,658),(hip[0]-sx*190,680),
                     GROUND-1,-sx,"point",scale=1.0)
    body = sash(body,hip,ang)
    head = scaled(rot_pt((cx,92),hip0,ang,hip))
    sh = scaled(shoulder_pt(hip,ang,-1))              # arm folded beside head
    elbow = (sh[0]+sx*52,sh[1]+52); hand = (head[0]+sx*38,head[1]+62)
    body = paint_arm(body,sh,elbow,hand)
    if len(ARMS_IDLE[d])>1:
        sh2 = scaled(shoulder_pt(hip,ang,0))          # other arm along body
        body = paint_arm(body,sh2,(sh2[0]-sx*44,sh2[1]+44),
                         (hip[0]-sx*36,hip[1]+34),dark=True)
    layers["body"] = body
    im = Image.fromarray(layers["scarf"]); dr = ImageDraw.Draw(im)
    neck = scaled(rot_pt((cx,168),hip0,ang,hip))
    dr.polygon([(neck[0]-sx*14,neck[1]+22),(neck[0]+sx*62,neck[1]+58),
                (neck[0]+sx*76,730),(neck[0]-sx*26,730)],fill=col((40,26,66)))
    dr.line([(neck[0]-sx*10,neck[1]+28),(neck[0]+sx*58,neck[1]+60)],fill=PURPLE,width=3)
    layers["scarf"] = np.array(im)
    halo_c = (head[0]+sx*34,710)                      # on ground, clear of neck
    layers = halo_at(layers,halo_c,sx*16)
    layers["effects"] = shadow(di,222)
    emit("death",d,3,fit_layers(death_core_shift(layers,hip)),ground_align=True)
    POSE[f"death_{d}_f3"] = {"head":[round(head[0]),round(head[1])],"ang":ang,
                             "halo_center":list(halo_c),
                             "neck":[round(neck[0]),round(neck[1])],
                             "halo_neck_dist":round(math.hypot(halo_c[0]-neck[0],
                                                               halo_c[1]-neck[1]),1)}

json.dump(POSE,open(os.path.join(ROOT,"pose_metrics.json"),"w"),indent=1)
print("built cycle25-a", ONLY or "all")
