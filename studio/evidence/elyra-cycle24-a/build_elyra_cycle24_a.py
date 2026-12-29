#!/usr/bin/env python3
"""Elyra cycle24 lane A candidate. Source cycle23-a; idle/turnaround kept
byte-identical (32/32). Hand-painted (authored polygon) work:
- walk ALL 8 dirs: tapered armoured thigh boots (skin thigh, gold band,
  knee plate, shin ridge/chevrons), explicit gait table contact/loading/
  midstance/heel-lift/toe-off/swing-fold/swing-pass/reach, knee bend,
  hip sway+bob, arm counter-swing forearms, e/w clear stride separation,
  planted toe/sole anchor exactly y=736;
- death: f0 buckle (bent painted legs), f1 kneel (one knee grounded,
  shin folded, other foot planted, torso folded, arm reaching down),
  f2 side-fall (torso diagonal, limbs folding), f3 prone rebuilt for
  ALL dirs by rigid segment folding (fixes nw/n pillar prone);
- hurt: stronger recoil shear opposite facing + clutch rebuilt as one
  connected shoulder-elbow-wrist-glove chain onto chest, all dirs.
8 dirs idle/walk/hurt/death, 6 layers, shared cycle21 palette
byte-identical, MC body>core>scarf>halo>weapon>effects, exact
recomposite master+cell. Candidate only; Neonyne verdict NOT RUN."""
import json, math, os, shutil, sys
ONLY = set(sys.argv[1:]) or None
def want(st): return ONLY is None or st in ONLY
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "elyra-cycle23-a")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 4}
MC = ("body", "core", "scarf", "halo", "weapon", "effects")
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W]
GROUND = 736  # sole anchor (exclusive), idle bbox max y = 735

pal = json.load(open(os.path.join(ROOT, "palette_cycle21.json")))
PAL = np.array([tuple(c) for c in pal["colours_rgb"]], dtype=np.int32)
assert len(PAL) == 128
TREE = cKDTree(PAL.astype(float))
_snap_cache = {}
def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any():
        out[:] = 0; return out
    if set(np.unique(a[..., 3]).tolist()) <= {0, 255}:
        packed0 = (a[...,0].astype(np.int32)<<16)|(a[...,1].astype(np.int32)<<8)|a[...,2]
        pal_packed0 = set(((PAL[:,0]<<16)|(PAL[:,1]<<8)|PAL[:,2]).tolist())
        if set(np.unique(packed0[op]).tolist()) <= pal_packed0:
            out[~op] = 0; return out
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
def src_layers(state,d,f,src=SRC):
    return {k: load(os.path.join(src,state,d,"layers",
            f"elyra_{state}_{d}_f{f}_{k}_512x768.png")) for k in MC}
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
def emit(state,d,f,layers,exact_copy=False,ground_align=False):
    base = f"elyra_{state}_{d}_f{f}"
    if exact_copy:
        os.makedirs(os.path.join(ROOT,state,d,"layers"),exist_ok=True)
        for size in ("512x768","256x384"):
            shutil.copy(os.path.join(SRC,state,d,f"{base}_{size}.png"),
                        os.path.join(ROOT,state,d,f"{base}_{size}.png"))
            for k in MC:
                shutil.copy(os.path.join(SRC,state,d,"layers",f"{base}_{k}_{size}.png"),
                            os.path.join(ROOT,state,d,"layers",f"{base}_{k}_{size}.png"))
        return
    for k in ("body","scarf","core"):
        a = layers[k]; op0 = a[...,3] > 0
        if op0.any():
            lab,n = ndimage.label(op0)
            if n > 1:
                sizes = ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
                small = np.isin(lab,np.where(sizes<55)[0]+1)
                a = a.copy(); a[small] = 0; layers[k] = a
    if ground_align:
        op = np.zeros((H,W),bool)
        for k in MC: op |= layers[k][...,3] > 0
        ys,xs = np.where(op)
        if xs.max()-xs.min()+1 > 487:  # prone fit: uniform shrink, no stretch
            sc = 487/(xs.max()-xs.min()+1)
            for k in MC:
                im = Image.fromarray(layers[k]).resize(
                    (int(W*sc),int(H*sc)),Image.NEAREST)
                out = np.zeros((H,W,4),np.uint8)
                out[H-int(H*sc):,(W-int(W*sc))//2:(W-int(W*sc))//2+int(W*sc)] = np.array(im)
                layers[k] = out
        op = (layers["body"][...,3] > 0) | (layers["effects"][...,3] > 0)
        ys,xs = np.where(op)
        dy = (GROUND-1) - ys.max()
        allop = np.zeros((H,W),bool)
        for k in MC: allop |= layers[k][...,3] > 0
        ays,axs = np.where(allop)
        dx = 0
        if axs.max()+dx > 503: dx = 503-axs.max()
        if axs.min()+dx < 8: dx = 8-axs.min()
        if dx or dy: layers = {k: shift(v,dx,dy) for k,v in layers.items()}
        layers["scarf"][732:] = 0
    for k in ("body","scarf","core"):
        a = layers[k]; op = a[...,3] > 0
        if op.any():
            lab,n = ndimage.label(op)
            if n > 1:
                sizes = ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
                small = np.isin(lab,np.where(sizes<55)[0]+1)
                a = a.copy(); a[small] = 0; layers[k] = a
    for k in MC: layers[k][GROUND:] = 0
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
def shear_upper(a,vec,strength,y_pivot=445):
    """Recoil/lean: rows above pivot shift by vec*strength*(pivot-y)/400."""
    out = np.zeros_like(a)
    for y in range(H):
        if y < y_pivot:
            dx = int(round(vec[0]*strength*(y_pivot-y)/400))
            dy = 0
        else: dx = dy = 0
        yy = y+dy
        if 0 <= yy < H:
            if dx >= 0: out[yy,dx:] = np.where(a[y,:W-dx,3:4]>0,a[y,:W-dx],out[yy,dx:])
            else: out[yy,:W+dx] = np.where(a[y,-dx:,3:4]>0,a[y,-dx:],out[yy,:W+dx])
    return out
def shift_upper(a,dx,dy,y_cut=478):
    out = a.copy(); out[:y_cut] = 0
    seg = shift(np.where((YY<y_cut)[...,None],a,0).astype(np.uint8),dx,dy)
    m = seg[...,3] > 0; out[m] = seg[m]
    return out

def col(rgb):
    _,i = TREE.query(np.array(rgb,float))
    return tuple(int(v) for v in PAL[i])+(255,)
SKIN=col((238,198,168)); SKIN_SH=col((202,156,126)); SKIN_DK=col((170,124,98))
BOOT=col((30,27,36)); BOOT_SH=col((62,55,70)); BOOT_HI=col((92,82,102)); BOOT_DK=col((15,14,19))
GOLD=col((182,136,64)); GOLD_DK=col((128,94,44)); OUTLINE=col((8,8,9))
GLOVE=col((24,22,28)); DRESS=col((32,29,40)); DRESS_SH=col((22,20,28))
PURPLE=col((67,45,94))

# ---------- hand-painted tapered limb ----------
def seg_poly(dr,p1,p2,w1,w2,fill):
    dx,dy = p2[0]-p1[0],p2[1]-p1[1]; L = max(1.0,math.hypot(dx,dy))
    px,py = -dy/L,dx/L
    dr.polygon([(p1[0]+px*w1/2,p1[1]+py*w1/2),(p1[0]-px*w1/2,p1[1]-py*w1/2),
                (p2[0]-px*w2/2,p2[1]-py*w2/2),(p2[0]+px*w2/2,p2[1]+py*w2/2)],fill=fill)
def lerp(p1,p2,t): return (p1[0]+(p2[0]-p1[0])*t, p1[1]+(p2[1]-p1[1])*t)

def paint_leg(body,hip,knee,ankle,sole,toe_dir,state,dark=False,scale=1.0):
    """Tapered armoured thigh boot. state: contact/flat/heel/toe/swing.
    sole = lowest foot y (exclusive anchor); toe_dir -1..1."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    boot_fill = BOOT_DK if dark else BOOT
    skin = SKIN_SH if dark else SKIN
    w_thigh, w_knee, w_ank = 63*scale, 44*scale, 30*scale
    boot_top = lerp(hip,knee,0.40)          # skin thigh above, boot below
    # thigh: skin, tapered, shaded inner edge
    seg_poly(dr,hip,lerp(hip,knee,0.48),w_thigh,52*scale,skin)
    seg_poly(dr,lerp(hip,knee,0.08),lerp(hip,knee,0.44),w_thigh*0.45,20*scale,
             SKIN_DK if dark else SKIN_SH)
    # boot shaft thigh->knee->ankle, tapered armour
    seg_poly(dr,boot_top,knee,53*scale,w_knee,boot_fill)
    seg_poly(dr,knee,ankle,w_knee,w_ank,boot_fill)
    # side shade + centre ridge highlight (armour plate read)
    off = (7*scale if toe_dir>=0 else -7*scale)
    seg_poly(dr,(boot_top[0]+off,boot_top[1]),(knee[0]+off*0.8,knee[1]),
             13*scale,10*scale,BOOT if dark else BOOT_SH)
    seg_poly(dr,(knee[0]+off*0.8,knee[1]),(ankle[0]+off*0.6,ankle[1]),
             10*scale,7*scale,BOOT if dark else BOOT_SH)
    seg_poly(dr,(boot_top[0]-off*0.7,boot_top[1]+8),(ankle[0]-off*0.5,ankle[1]-6),
             5*scale,4*scale,BOOT_SH if dark else BOOT_HI)
    # gold boot-top band + diamond stud
    seg_poly(dr,lerp(hip,knee,0.38),lerp(hip,knee,0.45),54*scale,52*scale,GOLD_DK)
    seg_poly(dr,lerp(hip,knee,0.405),lerp(hip,knee,0.43),54*scale,53*scale,GOLD)
    # knee armour plate: diamond, gold rim
    kx,ky = knee; kw,kh = 16*scale,21*scale
    dr.polygon([(kx,ky-kh),(kx+kw,ky),(kx,ky+kh),(kx-kw,ky)],fill=BOOT_SH if not dark else BOOT)
    dr.polygon([(kx,ky-kh),(kx+kw,ky),(kx,ky+kh),(kx-kw,ky)],outline=GOLD,width=3)
    dr.polygon([(kx,ky-11*scale),(kx+8*scale,ky),(kx,ky+11*scale),(kx-8*scale,ky)],fill=GOLD_DK)
    # shin chevron plates
    for t in (0.34,0.62):
        c = lerp(knee,ankle,t); wdt = (w_knee+(w_ank-w_knee)*t)/2
        dr.line([(c[0]-wdt+3,c[1]-7),(c[0],c[1]+5),(c[0]+wdt-3,c[1]-7)],
                fill=GOLD_DK,width=3)
    # outlines
    for sgn in (-1,1):
        dr.line([(hip[0]+sgn*w_thigh/2,hip[1]),(boot_top[0]+sgn*24*scale,boot_top[1]),
                 (knee[0]+sgn*w_knee/2,knee[1]),(ankle[0]+sgn*w_ank/2,ankle[1])],
                fill=OUTLINE,width=2)
    # foot: heel/toe by gait state; sole anchor exact
    td = toe_dir if abs(toe_dir)>0.05 else 0.35
    flen = (46 if abs(td)>0.7 else 34)*scale
    heel_x = ankle[0]-td*15*scale; toe_x = ankle[0]+td*flen
    if state=="contact":   heel_y,toe_y = sole,sole-16   # heel strike, toe up
    elif state=="heel":    heel_y,toe_y = sole-26,sole     # heel lift, toe planted
    elif state=="toe":     heel_y,toe_y = sole-50,sole-7   # toe-off, tip leaving
    elif state=="swing":   heel_y,toe_y = sole-8,sole-18   # dorsiflexed swing
    else:                  heel_y,toe_y = sole,sole-3      # flat planted
    dr.polygon([(ankle[0]-13*scale,ankle[1]-8),(ankle[0]+13*scale,ankle[1]-8),
                (toe_x,toe_y-9*scale),(toe_x,toe_y),(heel_x,heel_y),
                (heel_x,heel_y-13*scale)],fill=boot_fill)
    dr.line([(heel_x,heel_y-2),(toe_x,toe_y-2)],fill=GOLD_DK,width=3)  # sole trim
    dr.polygon([(heel_x,heel_y-14*scale),(heel_x+td*11*scale,heel_y-14*scale),
                (heel_x+td*9*scale,heel_y),(heel_x,heel_y)],fill=BOOT_DK)  # heel block
    seg_poly(dr,(ankle[0],ankle[1]-13),(ankle[0],ankle[1]-4),29*scale,28*scale,GOLD_DK)
    return np.array(im)

def paint_arm(body,shoulder,elbow,hand,dark=False,forearm_only=False):
    """Connected skin arm, black glove, gold cuff/fingers."""
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    skin = SKIN_DK if dark else SKIN_SH
    if not forearm_only:
        seg_poly(dr,shoulder,elbow,27,23,skin)
        seg_poly(dr,lerp(shoulder,elbow,0.12),lerp(shoulder,elbow,0.92),10,8,SKIN if not dark else SKIN_SH)
        for sgn in (-1,1):
            dr.line([(shoulder[0]+sgn*13,shoulder[1]+6),(elbow[0]+sgn*11,elbow[1])],fill=OUTLINE,width=2)
    wrist = lerp(elbow,hand,0.76)
    seg_poly(dr,elbow,wrist,23,18,skin)
    seg_poly(dr,lerp(elbow,wrist,0.08),lerp(elbow,wrist,0.92),9,7,SKIN if not dark else SKIN_SH)
    seg_poly(dr,lerp(elbow,hand,0.70),lerp(elbow,hand,0.83),22,21,GOLD)
    seg_poly(dr,wrist,hand,20,23,GLOVE)
    dr.ellipse([hand[0]-17,hand[1]-16,hand[0]+17,hand[1]+18],fill=GLOVE,outline=GOLD_DK,width=2)
    for i in range(3):
        fx = hand[0]-10+i*10
        dr.arc([fx-6,hand[1]-3,fx+6,hand[1]+14],300,150,fill=GOLD,width=2)
    return np.array(im)

def erase_fill(body,box,fill=DRESS):
    x0,y0,x1,y1 = [int(v) for v in box]
    out = body.copy(); zone = out[y0:y1,x0:x1]
    m = zone[...,3] > 0
    zone[m] = fill; out[y0:y1,x0:x1] = zone
    return out

def skirt_hem(body,cx,top_y,sway,dark_panel=True):
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    for cxh,ln in ((cx-50,40),(cx,58),(cx+50,40)):
        dr.polygon([(cxh-22,top_y),(cxh+22,top_y),(cxh+sway,top_y+ln)],fill=DRESS)
        dr.line([(cxh-22,top_y),(cxh+sway,top_y+ln)],fill=PURPLE,width=3)
        dr.line([(cxh+22,top_y),(cxh+sway,top_y+ln)],fill=OUTLINE,width=2)
    return np.array(im)

# ================= IDLE kept byte-identical (turnaround kept) =================
for d in DIRS:
    if want("idle"):
        for f in range(4): emit("idle",d,f,None,exact_copy=True)
def idle_layers(d): return src_layers("idle",d,0)

# ================= WALK =================
# gait table k: (dx_fwd/A, lift/L, state, knee_bend_px, ankle_rise)
GAIT = [( 1.00,0.00,"contact", 8,32),( 0.55,0.00,"flat",14,30),
        ( 0.00,0.00,"flat", 6,30),(-0.55,0.00,"heel",18,46),
        (-1.00,0.10,"toe",26,62),(-0.45,1.00,"swing",44,36),
        ( 0.15,0.85,"swing",34,36),( 0.75,0.35,"swing",14,34)]
# dir: hips(L,R), stride A, lift L, toe_dir, leg erase box, arm swing amp
WALKCFG = {
 "s": ((214,298),16,50,0.35,(168,462,344,768),20),
 "n": ((214,298),16,50,-0.35,(168,462,344,768),20),
 "se":((220,300),54,42,1.0,(172,462,348,768),34),
 "sw":((212,292),54,42,-1.0,(164,462,340,768),34),
 "ne":((220,300),54,42,1.0,(172,462,348,768),34),
 "nw":((212,292),54,42,-1.0,(164,462,340,768),34),
 "e": ((238,252),86,44,1.0,(138,462,378,768),48),
 "w": ((260,274),86,44,-1.0,(134,462,374,768),48),
}
# arms: (shoulder, elbow, leg_index_counter) leg0=L leg1=R; arm swings
# opposite its own-side leg = with the other leg.
ARMS = {
 "s": [((198,218),(188,336),1),((314,218),(324,336),0)],
 "n": [((200,218),(190,336),1),((312,218),(322,336),0)],
 "se":[((238,218),(228,336),1),((348,222),(356,342),0)],
 "sw":[((164,222),(156,342),1),((274,218),(284,336),0)],
 "ne":[((242,218),(234,336),1),((352,222),(360,342),0)],
 "nw":[((160,222),(152,342),1),((270,218),(278,336),0)],
 "e": [((262,220),(258,344),0)],
 "w": [((250,220),(254,344),1)],
}
for d in DIRS:
    if not want("walk"): continue
    (hipLx,hipRx),A,L,toe,box,arm_amp = WALKCFG[d]
    fwd = 1 if toe>=0 else -1
    if d in ("s","n"): fwd = 1  # dx is lateral sway, not facing
    for f in range(8):
        layers = src_layers("walk",d,f)
        phase = f/8*2*math.pi
        sway = int(round(7*math.sin(phase)))*( -1 if d in ('w','sw','nw') else 1)          # hip sway
        bob = (0,-2,-3,-2,0,-2,-3,-2)[f]             # passing highest
        for k in ("body","core","scarf"):
            layers[k] = shift_upper(layers[k],sway,bob)
        layers["halo"] = shift(layers["halo"],int(round(sway*0.6)),bob)
        body = layers["body"].copy()
        x0,y0,x1,y1 = box; body[y0:y1,x0:x1] = 0      # erase old legs
        # arm counter-swing: erase hanging forearm, repaint swinging
        leg_dx = []
        for leg in range(2):
            kk = (f+4*leg) % 8; leg_dx.append(GAIT[kk][0])
        for sh,el,leg in ARMS[d]:
            el2 = (el[0]+sway,el[1]+bob); sh2 = (sh[0]+sway,sh[1]+bob)
            body = erase_fill(body,(el2[0]-26,el2[1]-2,el2[0]+26,el2[1]+150),fill=DRESS_SH)
            swing = fwd*arm_amp*leg_dx[leg] if d not in ("s","n") else \
                    (arm_amp*leg_dx[leg] if leg==0 else -arm_amp*leg_dx[leg])
            hand = (el2[0]+swing, el2[1]+120-abs(swing)*0.32)
            body = paint_arm(body,sh2,el2,hand,dark=(len(ARMS[d])>1 and leg==1 and d in("se","ne")),forearm_only=True)
        # legs far first: side/diag far = leg0 for e/se/ne, leg1 for w/sw/nw
        order = [0,1] if d in ("e","se","ne","s") else [1,0]
        for leg in order:
            kk = (f+4*leg) % 8
            dxf,liftf,state,bend,ank_rise = GAIT[kk]
            hipx = (hipLx if leg==0 else hipRx)+sway
            hip = (hipx,472+bob)
            if d in ("s","n"):
                footx = hipx + (10 if leg==0 else -10)*dxf + (6 if leg else -6)
                scale = 1.07 if dxf>0.3 else (0.94 if dxf<-0.3 else 1.0)
                if d=="n": scale = 2.0-scale
                knee = ((hipx+footx)/2 + (bend*0.45 if leg else -bend*0.45),
                        600+bob-liftf*22)
            else:
                footx = hipx + fwd*A*dxf
                scale = 0.92 if leg==order[0] else 1.0
                knee = ((hipx+footx)/2 + fwd*bend, 602+bob-liftf*26)
            sole = GROUND-1 - int(round(L*liftf))
            ankle = (footx, sole-ank_rise)
            toe_d = toe if d not in ("s","n") else (0.4 if leg else -0.4)
            body = paint_leg(body,hip,knee,ankle,sole,toe_d,state,
                             dark=(leg==order[0]),scale=scale)
        body = skirt_hem(body,256+sway,458+bob,int(round(9*math.sin(phase-0.9))))
        layers["body"] = body
        emit("walk",d,f,layers)

# ================= HURT =================
# shoulder, elbow, hand-on-chest; recoil vec (away from facing)
CLUTCH = {
 "s": ((314,218),(324,340),(260,276),(-0.38,-0.85)),
 "se":((348,222),(352,340),(284,280),(-0.78,-0.45)),
 "e": ((262,220),(246,342),(292,282),(-1.0,-0.18)),
 "ne":((352,222),(360,340),(322,282),(-0.78,0.30)),
 "n": ((312,218),(328,340),(298,280),(0.38,-0.35)),
 "nw":((160,222),(152,340),(190,282),(0.78,0.30)),
 "w": ((250,220),(266,342),(220,282),(1.0,-0.18)),
 "sw":((164,222),(160,340),(228,280),(0.78,-0.45)),
}
for d in DIRS:
    if not want("hurt"): continue
    sh,el,hand,vec = CLUTCH[d]
    for f in range(4):
        layers = src_layers("hurt",d,f)
        layers["effects"] = np.zeros((H,W,4),np.uint8)
        strength = (17,27,21,7)[f]                   # stronger recoil
        for k in ("body","core","scarf","halo"):
            layers[k] = shear_upper(layers[k],vec,strength)
        def rp(pt):  # recoil-shifted point
            t = max(0.0,(445-pt[1])/400)
            return (pt[0]+vec[0]*strength*t, pt[1]+vec[1]*strength*t)
        sh2,el2 = rp(sh),rp(el)
        relax = (0.82,1.0,0.94,0.55)[f]              # clutch grips then eases
        hand2 = rp((el[0]+(hand[0]-el[0])*relax, el[1]+(hand[1]-el[1])*relax
                    + (30 if f==3 else 0)))
        body = layers["body"].copy()
        # erase old clutch/forearm mass, fill silhouette with dress
        body = erase_fill(body,(el2[0]-24,332,el2[0]+24,494),fill=DRESS_SH)
        # clear scarf tail over the clutch corridor so forearm reads
        sc = layers["scarf"].copy()
        for t in np.linspace(0,1,40):
            cx,cy = lerp(el2,hand2,t)
            sc[max(0,int(cy)-20):int(cy)+20, max(0,int(cx)-20):int(cx)+20] = 0
        layers["scarf"] = sc
        # one connected chain shoulder->elbow->wrist->glove on chest
        body = paint_arm(body,sh2,el2,hand2,forearm_only=True)
        layers["body"] = body
        emit("hurt",d,f,layers)

def fix_core(layers,d,f,sx):
    if d not in ("n","ne","nw"): return layers
    amt = {0:36,1:80,2:0,3:44}[f] if d in ("ne","nw") else {0:0,1:30,2:0,3:20}[f]
    if amt: layers["core"] = shift(layers["core"],-sx*amt,0)
    core_op = layers["core"][...,3] > 0
    if core_op.any():
        dil = ndimage.binary_dilation(core_op,iterations=2)
        sc = layers["scarf"].copy(); sc[dil] = 0; layers["scarf"] = sc
    return layers

# ================= DEATH =================
FALL = {"s":-1,"se":-1,"e":-1,"ne":-1,"n":-1,"nw":1,"w":1,"sw":1}
for d in DIRS:
    if not want("death"): continue
    sx = FALL[d]; src = idle_layers(d); hip0 = (256,400)
    toe = 1 if d in ("e","se","ne") else -1
    # ---- f0 buckle: hips drop, torso folds, painted bent legs, feet flat
    layers = {}
    hip1 = (256+sx*12,452)
    for k in ("body","core"):
        a = src[k]; out = np.zeros((H,W,4),np.uint8)
        out = paste_over(out,affine(a,(YY>=340)&(YY<478),hip0,sx*7,hip1))
        out = paste_over(out,affine(a,YY<425,hip0,sx*15,hip1))
        layers[k] = out
    a = src["scarf"]; out = np.zeros((H,W,4),np.uint8)
    out = paste_over(out,affine(a,YY>=280,hip0,sx*9,(hip1[0]-sx*14,hip1[1]+16)))
    out = paste_over(out,affine(a,YY<340,hip0,sx*15,hip1))
    layers["scarf"] = out
    layers["halo"] = affine(src["halo"],YY>=0,(256,45),sx*16,(256+sx*72,128))
    body = layers["body"].copy(); body[478:,150:362] = 0
    body = paint_leg(body,(222+sx*8,478),(206+sx*26,606),(216,706),GROUND-1,
                     -0.4,"flat",dark=True)
    body = paint_leg(body,(292+sx*10,478),(312+sx*30,600),(300,706),GROUND-1,
                     0.4,"flat")
    body = skirt_hem(body,256+sx*10,466,sx*8)
    layers["body"] = body; layers["weapon"] = np.zeros((H,W,4),np.uint8)
    eff = np.zeros((H,W,4),np.uint8); im = Image.fromarray(eff)
    di=DIRS.index(d); ImageDraw.Draw(im).ellipse([150+di*3,714+di%3,362+di*3,736],fill=col((34,34,44)))
    layers["effects"] = np.array(im)
    emit("death",d,0,fix_core(layers,d,0,sx),ground_align=True)
    # ---- f1 kneel: one knee grounded + shin folded, other foot planted
    layers = {}; hipk = (256+sx*18,548)
    for k in ("body","core"):
        a = src[k]; out = np.zeros((H,W,4),np.uint8)
        out = paste_over(out,affine(a,(YY>=340)&(YY<478),hip0,sx*12,hipk))
        out = paste_over(out,affine(a,YY<425,hip0,sx*27,hipk))
        layers[k] = out
    a = src["scarf"]; out = np.zeros((H,W,4),np.uint8)
    out = paste_over(out,affine(a,YY>=280,hip0,sx*16,(hipk[0]-sx*20,hipk[1]+24)))
    out = paste_over(out,affine(a,YY<340,hip0,sx*27,hipk))
    layers["scarf"] = out
    headk = rot_pt((256,90),hip0,sx*27,hipk)
    layers["halo"] = affine(src["halo"],YY>=0,(256,45),sx*24,
                            (headk[0]+sx*16,headk[1]-6))
    body = layers["body"].copy(); body[560:,120:392] = 0
    # kneeling leg (fall side): thigh down to grounded knee, shin folded back
    knee_g = (256+sx*66,700)
    body = paint_leg(body,(256+sx*44,566),knee_g,(256-sx*58,712),GROUND-1,
                     -sx,"toe",dark=False)
    # planted leg: thigh forward, shin down, foot flat anchor
    body = paint_leg(body,(256-sx*36,566),(256-sx*96,622),(256-sx*88,706),
                     GROUND-1,toe,"flat",dark=True)
    body = skirt_hem(body,256+sx*16,552,sx*10)
    # arm reaching toward ground, connected from shoulder
    shk = rot_pt((314 if sx<0 else 198,222),hip0,sx*27,hipk)
    elk = (shk[0]+sx*22,shk[1]+96); handk = (shk[0]+sx*52,shk[1]+204)
    body = paint_arm(body,shk,elk,handk,forearm_only=True)
    layers["body"] = body; layers["weapon"] = np.zeros((H,W,4),np.uint8)
    eff = np.zeros((H,W,4),np.uint8); im = Image.fromarray(eff)
    di=DIRS.index(d); ImageDraw.Draw(im).ellipse([104+di*3,712+di%3,408+di*3,736],fill=col((34,34,44)))
    layers["effects"] = np.array(im)
    emit("death",d,1,fix_core(layers,d,1,sx),ground_align=True)
    # ---- f2 side-fall: torso diagonal, limbs folding under
    layers = {}; hipf = (256-sx*54,606); ang = sx*56
    for k in ("body","core"):
        a = src[k]; out = np.zeros((H,W,4),np.uint8)
        out = paste_over(out,affine(a,(YY>=340)&(YY<478),hip0,sx*26,hipf))
        out = paste_over(out,affine(a,YY<425,hip0,ang,hipf))
        layers[k] = out
    a = src["scarf"]; out = np.zeros((H,W,4),np.uint8)
    out = paste_over(out,affine(a,YY>=280,hip0,ang-sx*14,(hipf[0]-sx*26,hipf[1]+30)))
    out = paste_over(out,affine(a,YY<340,hip0,ang,hipf))
    layers["scarf"] = out
    headf = rot_pt((256,90),hip0,ang,hipf)
    layers["halo"] = affine(src["halo"],YY>=0,(256,45),sx*30,
                            (headf[0]+sx*10,min(688,headf[1]+44)))
    body = layers["body"].copy(); body[612:,96:416] = 0
    # folded legs: thighs angled, shins folded back along ground
    body = paint_leg(body,(hipf[0]-sx*8,612),(hipf[0]-sx*96,664),
                     (hipf[0]+sx*30,714),GROUND-1,sx,"toe",dark=True)
    body = paint_leg(body,(hipf[0]+sx*34,618),(hipf[0]-sx*52,690),
                     (hipf[0]+sx*86,716),GROUND-1,sx,"toe")
    # trailing arm bent, hand on ground
    shf = rot_pt((314 if sx<0 else 198,222),hip0,ang,hipf)
    elf = (shf[0]+sx*52,shf[1]+74); handf = (elf[0]-sx*16,712)
    body = paint_arm(body,shf,elf,handf,forearm_only=True)
    layers["body"] = body; layers["weapon"] = np.zeros((H,W,4),np.uint8)
    eff = np.zeros((H,W,4),np.uint8); im = Image.fromarray(eff)
    di=DIRS.index(d); ImageDraw.Draw(im).ellipse([52+di*3,712+di%3,460+di*3,736],fill=col((34,34,44)))
    layers["effects"] = np.array(im)
    emit("death",d,2,fix_core(layers,d,2,sx),ground_align=True)
    # ---- f3 prone: rigid segment folding, all dirs (nw/n fixed)
    layers = {}; hipp = (256-sx*20,664)
    for k in ("body","core"):
        a = src[k]; out = np.zeros((H,W,4),np.uint8)
        # shin folded back over thigh, thigh near-horizontal, torso prone
        shin_dest = rot_pt((256,545),hip0,sx*74,hipp)
        out = paste_over(out,affine(a,YY>=530,(256,545),sx*138,shin_dest,scale=0.72))
        out = paste_over(out,affine(a,(YY>=340)&(YY<560),hip0,sx*68,hipp,scale=0.72))
        out = paste_over(out,affine(a,YY<425,hip0,sx*82,hipp,scale=0.72))
        layers[k] = out
    a = src["scarf"]; out = np.zeros((H,W,4),np.uint8)
    out = paste_over(out,affine(a,YY>=280,hip0,sx*70,(hipp[0]-sx*18,hipp[1]+26),scale=0.72))
    out = paste_over(out,affine(a,YY<340,hip0,sx*82,hipp,scale=0.72))
    layers["scarf"] = out
    headp = (hipp[0]+(rot_pt((256,90),hip0,sx*82,hipp)[0]-hipp[0])*0.72, hipp[1]+(rot_pt((256,90),hip0,sx*82,hipp)[1]-hipp[1])*0.72)
    layers["halo"] = affine(src["halo"],YY>=0,(256,45),sx*38,
                            (headp[0]+sx*22,700))
    body = layers["body"].copy()
    # folded forearm beside head + bent boot accent (limbs folding read)
    shp0 = rot_pt((314 if sx<0 else 198,222),hip0,sx*82,hipp); shp = (hipp[0]+(shp0[0]-hipp[0])*0.72, hipp[1]+(shp0[1]-hipp[1])*0.72)
    elp = (shp[0]+sx*58,shp[1]+34); handp = (elp[0]-sx*44,elp[1]+30)
    body = paint_arm(body,shp,elp,handp,forearm_only=True)
    im = Image.fromarray(body); dr = ImageDraw.Draw(im)
    dr.ellipse([132,696,380,736],fill=DRESS_SH)  # pooled skirt on ground
    dr.arc([132,696,380,736],180,360,fill=PURPLE,width=4)
    body = np.array(im)
    layers["body"] = body; layers["weapon"] = np.zeros((H,W,4),np.uint8)
    eff = np.zeros((H,W,4),np.uint8); im = Image.fromarray(eff)
    di=DIRS.index(d); ImageDraw.Draw(im).ellipse([36+di*2,714+di%3,476+di*2,736],fill=col((34,34,44)))
    layers["effects"] = np.array(im)
    emit("death",d,3,fix_core(layers,d,3,sx),ground_align=True)

print("built cycle24-a")
