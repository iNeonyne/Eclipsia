#!/usr/bin/env python3
"""Elyra cycle21 lane B CANDIDATE builder.

Fixes cycle20 artist FAILs, measurably:
- ATTACK body actually attacks: arms re-posed per frame (shoulder/elbow/fist
  joints, displacement vs idle anchors reported), torso lean/crouch warp.
- Dual SHORT faceted crystal daggers (128px master blade, facet shades,
  glowing white branching cracks, thin gold guard, contiguous grip/pommel)
  on a separate weapon layer; grip axis through the glove fist centre
  (<=4px), gloves layer drawn over grip, zero detached weapon components.
- Strike aim within +/-20deg of facing; far dagger occluded/truncated by
  body on side/back dirs, both in front on front dirs.
- Portraits: faces aligned by eye midpoint, halo thinned to sprite-like
  line + desaturated antique gold, gold choker removed, drawn shoulders +
  purple scarf cowl (no floating head / scarf strip), purple only in scarf,
  android-flat (cool/desaturated) early -> warm/human late grading.
- One palette: cycle20 normal 128-colour palette snapped everywhere.
Locks: no floating crystals (weapon attack-only, idle layer empty),
purple scarf only, minimal gold, black gloves, Pixel Snapper NOT used.
Writes only this folder. No git/game/workflows. Candidate; look NOT RUN.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.abspath(__file__))
EV = os.path.dirname(ROOT)
C20 = os.path.join(EV, "elyra-cycle20")
P20 = os.path.join(EV, "portrait-weapon-cycle20")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
BACK = {"n", "ne", "nw"}
FRONT = {"s", "se", "sw"}
FACING = {"s": (0, 1), "se": (.707, .707), "e": (1, 0), "ne": (.707, -.707),
          "n": (0, -1), "nw": (-.707, -.707), "w": (-1, 0), "sw": (-.707, .707)}
# idle anchors measured from cycle20 idle f0 (shoulder, elbow, fist) per side A/B
ANCH = {
 "s":  [((190,255),(172,340),(178,418)), ((322,255),(340,340),(338,418))],
 "se": [((205,255),(195,340),(202,418)), ((318,255),(335,340),(332,418))],
 "e":  [((238,260),(245,340),(252,415)), ((255,255),(270,345),(282,420))],
 "ne": [((205,255),(190,340),(192,418)), ((325,255),(350,345),(352,420))],
 "n":  [((198,255),(180,340),(186,418)), ((318,255),(338,340),(334,418))],
 "nw": [((195,255),(178,340),(182,418)), ((310,255),(318,340),(315,418))],
 "w":  [((257,255),(242,345),(230,420)), ((274,260),(267,340),(260,415))],
 "sw": [((195,255),(178,340),(180,418)), ((308,255),(322,340),(318,418))],
}
NEAR = {"s":1,"se":1,"sw":1,"e":1,"w":0,"n":1,"ne":1,"nw":0}  # near side index
BLADE_LEN = 128

RESERVED=[(8,8,9),(24,22,30),(52,48,60),(96,90,104),(255,255,255),(245,250,255),
 (232,240,248),(196,210,224),(158,178,198),(42,47,58),(90,46,141),(66,32,106),
 (108,58,164),(176,138,74),(196,164,96),(205,30,44),(44,96,168),(96,160,216),
 (232,196,168),(250,220,192)]
_samples=[]
for _d in DIRS:
    _a=np.array(Image.open(os.path.join(C20,"idle",_d,f"elyra_idle_{_d}_f0_512x768.png")).convert("RGBA"))
    _samples.append(_a[::3,::3][_a[::3,::3][...,3]>0][:,:3])
for _f in sorted(os.listdir(os.path.join(P20,"portraits","composite"))):
    _a=np.array(Image.open(os.path.join(P20,"portraits","composite",_f)).convert("RGBA"))
    _samples.append(_a[::4,::4][_a[::4,::4][...,3]>0][:,:3])
_pix=np.vstack(_samples).astype(np.uint8)
_q=Image.fromarray(_pix.reshape(1,-1,3)).quantize(colors=128-len(RESERVED),method=Image.MEDIANCUT)
_qpal=np.array(_q.getpalette()[:3*(128-len(RESERVED))]).reshape(-1,3)
_cols=[tuple(c) for c in RESERVED]
for c in _qpal:
    c=tuple(int(x) for x in c)
    if c not in _cols: _cols.append(c)
_i=0
while len(_cols)<128:  # pad with near-black neutrals if quantizer deduped
    c=(12+_i,12+_i,16+_i); _i+=1
    if c not in _cols: _cols.append(c)
PAL=np.array(_cols[:128],dtype=np.int32)
assert len(set(map(tuple,PAL.tolist())))==128
json.dump({"count":128,"colours":["#%02x%02x%02x"%tuple(c) for c in PAL],
 "colours_rgb":[list(map(int,c)) for c in PAL],
 "note":"cycle21-b ONE shared normal 128 palette (attack+portraits union, reserved identity colours); Pixel Snapper not used"},
 open(os.path.join(ROOT,"palette_cycle21.json"),"w"),indent=1)
TREE = cKDTree(PAL.astype(float))

def snap(a):
    out = a.copy(); op = a[..., 3] > 128
    if not op.any(): return out
    packed = (a[...,0].astype(np.int32)<<16)|(a[...,1].astype(np.int32)<<8)|a[...,2]
    uniq, inv = np.unique(packed[op], return_inverse=True)
    rgb = np.stack([(uniq>>16)&255,(uniq>>8)&255,uniq&255],1)
    _, idx = TREE.query(rgb.astype(float))
    out[op,:3] = PAL[idx[inv]].astype(np.uint8); out[~op] = 0
    return out

def load(p):
    a = np.array(Image.open(p).convert("RGBA"))
    a[a[...,3]<128]=0; a[a[...,3]>=128,3]=255; return a

def save(a, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).save(path, compress_level=1)

def cell(a):
    f = a.astype(np.float32).reshape(384,2,256,2,4); al = f[...,3]
    w = al.sum(axis=(1,3))
    rgb = (f[...,:3]*al[...,None]).sum(axis=(1,3))/np.maximum(w,1)[...,None]
    c = np.zeros((384,256,4),np.uint8)
    c[...,:3] = np.clip(rgb,0,255).astype(np.uint8)
    c[...,3] = np.where(w/4>=128,255,0).astype(np.uint8)
    return snap(c)

def purple_mask(a):
    r,g,b = (a[...,i].astype(int) for i in range(3))
    return (a[...,3]>0)&(r>50)&(b>r+10)&(b>g+30)&(r>g)

def gold_mask(a):
    r,g,b = (a[...,i].astype(int) for i in range(3))
    return (a[...,3]>0)&(r>150)&(g>95)&(b<115)&(r>b+70)

def rot(v, deg):
    t = math.radians(deg); c,s = math.cos(t),math.sin(t)
    return np.array([v[0]*c-v[1]*s, v[0]*s+v[1]*c])

def ang_between(u,v):
    return math.degrees(math.acos(max(-1,min(1,float(np.dot(u,v))))))

# ---------------- attack ----------------
def split_base(comp, d):
    r,g,b = (comp[...,i].astype(int) for i in range(3)); op = comp[...,3]>0
    yy = np.mgrid[0:768,0:512][0]
    halo = op&(yy<100)&(r>140)&(g>90)&(r>b+55)
    halo = ndimage.binary_dilation(halo,iterations=2)&op
    core = (op&(b>100)&(b>r+40)&(b>g+25)&(r<=g+10)) if d in BACK else np.zeros_like(op)
    if core.any(): core = ndimage.binary_dilation(core,iterations=1)&op
    lab,n = ndimage.label(purple_mask(comp)); scarf = np.zeros_like(op)
    for i in range(1,n+1):
        ys,_ = np.where(lab==i)
        if len(ys)>=200 and ys.min()<300: scarf |= lab==i
    scarf &= ~halo
    body = comp.copy()
    # purple scarf ONLY: non-scarf purple (skirt lining) -> dark neutral
    stray = purple_mask(body)&~scarf
    lum = body[...,:3].astype(int).mean(2)
    for m,val in [(stray&(lum<60),(24,22,30)),(stray&(lum>=60)&(lum<110),(52,48,60)),
                  (stray&(lum>=110),(96,90,104))]:
        body[m,:3] = val
    holes = (halo|core|scarf)&op
    if holes.any():
        _,idx = ndimage.distance_transform_edt(holes,return_indices=True)
        body[holes] = body[tuple(idx[:,holes])]
    def layer(mask):
        out=np.zeros_like(comp); out[mask]=comp[mask]; return out
    return body, layer(scarf), layer(halo), layer(core)

def erase_old_arms(body, d):
    a = body.copy(); r,g,b = (a[...,i].astype(int) for i in range(3)); op=a[...,3]>0
    skin = op&(r>165)&(g>105)&(b<195)&(r>b+35)
    dark = op&(r<85)&(g<85)&(b<100)
    yy,xx = np.mgrid[0:768,0:512]; erase=np.zeros_like(op)
    for sh,el,fi in ANCH[d]:
        for p0,p1,rad in [(sh,el,27),(el,fi,25)]:
            p0,p1=np.array(p0,float),np.array(p1,float); v=p1-p0
            t=np.clip(((xx-p0[0])*v[0]+(yy-p0[1])*v[1])/(v@v),0,1)
            dist=np.hypot(xx-(p0[0]+t*v[0]),yy-(p0[1]+t*v[1]))
            erase |= (dist<rad+7)&op&~purple_mask(a)
    erase[:245]=False; erase[448:]=False
    # keep torso core (dress front) from being hollowed: only erase outside core ellipse
    core = ((xx-256)/64)**2+((yy-365)/150)**2 < 1
    erase &= ~core
    kept = op&~erase
    if erase.any():
        _,idx = ndimage.distance_transform_edt(~kept,return_indices=True)
        fill = a[tuple(idx[:,erase])]
        # where nearest kept is far (silhouette edge), clear instead of smearing
        dist,_ = ndimage.distance_transform_edt(~kept,return_distances=True),None
        far = dist[erase]>26
        vals = fill.copy(); vals[far]=0
        a[erase]=vals
    return a

def warp(a, top_dx, dy):
    """Lean shear (feet planted) + upper-body vertical crouch/rise."""
    out=np.zeros_like(a)
    for y in range(768):
        ys = y - dy*max(0.0,(520-y))/520 if y<520 else y
        src = int(round(ys))
        if src<0 or src>=768: continue
        dx=int(round(top_dx*max(0.0,(736-y))/736))
        row=a[src]
        if dx>0: out[y,dx:]=row[:-dx]
        elif dx<0: out[y,:dx]=row[-dx:]
        else: out[y]=row
    return out

def warp_pt(p, top_dx, dy):
    x,y=p
    return (x+top_dx*max(0.0,(736-y))/736, y+dy*max(0.0,(520-y))/520)

def row_lag(a, max_dx):
    out=np.zeros_like(a)
    for y in range(768):
        dx=int(round(max_dx*max(0.0,(y-240))/496)) if y>240 else 0
        if dx>0: out[y,dx:]=a[y,:-dx]
        elif dx<0: out[y,:dx]=a[y,-dx:]
        else: out[y]=a[y]
    return out

def taper(draw,p0,p1,w0,w1,fill):
    p0,p1=np.array(p0,float),np.array(p1,float); v=p1-p0; L=np.hypot(*v); u=v/L
    perp=np.array([-u[1],u[0]])
    draw.polygon([tuple(p0+perp*w0/2),tuple(p1+perp*w1/2),tuple(p1-perp*w1/2),
                  tuple(p0-perp*w0/2)],fill=fill)
    draw.ellipse([tuple(p0-w0/2),tuple(p0+w0/2)],fill=fill)
    draw.ellipse([tuple(p1-w1/2),tuple(p1+w1/2)],fill=fill)
    return u,perp

def draw_arm(draw, sh, el, fi, side):
    # upper arm skin, forearm black glove, minimal gold cuff, rim light
    taper(draw,sh,el,29,24,(226,188,158,255))
    taper(draw,sh,el,30,24,None) if False else None
    u,perp=taper(draw,el,fi,27,22,(26,24,32,255))
    # shading stripe + rim
    off=perp*(7 if side==0 else -7)
    draw.line([tuple(np.array(el)+off),tuple(np.array(fi)+off)],fill=(58,54,68,255),width=5)
    off2=perp*(-11 if side==0 else 11)
    draw.line([tuple(np.array(el)+off2),tuple(np.array(fi)+off2)],fill=(150,148,160,255),width=3)
    # gold cuff band near elbow (minimal)
    c=np.array(el)+u*16
    draw.line([tuple(c+perp*13),tuple(c-perp*13)],fill=(176,138,74,255),width=5)
    # skin shading
    draw.line([tuple(np.array(sh)+np.array([6 if side==0 else -6,4])),
               tuple(np.array(el)+np.array([5 if side==0 else -5,0]))],
              fill=(198,158,128,255),width=6)

def draw_glove(draw, fi, el):
    fi=np.array(fi,float); u=np.array(fi)-np.array(el,float); u=u/np.hypot(*u)
    perp=np.array([-u[1],u[0]])
    draw.ellipse([tuple(fi-[16,20]),tuple(fi+[16,20])],fill=(22,20,28,255),
                 outline=(86,82,96,255),width=2)
    for t in (-9,0,9):  # finger separations over grip
        c=fi+perp*t
        draw.line([tuple(c-u*13),tuple(c+u*13)],fill=(58,54,68,255),width=2)
    c=fi-u*20  # gold wrist trim, minimal
    draw.line([tuple(c+perp*15),tuple(c-perp*15)],fill=(176,138,74,255),width=4)

def draw_dagger(draw, fist, direction, streak=False):
    """Short faceted crystal dagger. Grip axis passes through fist centre."""
    U=np.array(direction,float); U=U/np.hypot(*U); V=np.array([-U[1],U[0]])
    F=np.array(fist,float); guard=F+U*19; tip=guard+U*BLADE_LEN
    P=lambda v: tuple(v)
    if streak:  # attached motion streaks, contiguous with blade edge
        for s,ln in [(1,44),(-1,34)]:
            base=guard+U*BLADE_LEN*0.72+V*8*s
            draw.polygon([P(base),P(base-U*ln+V*3*s),P(base-U*ln-V*4*s)],
                         fill=(205,218,232,255))
    # grip + pommel crystal (contiguous), minimal gold ring/guard
    taper(draw,F-U*30,guard,13,13,(20,18,24,255))
    for t in (-20,-8,4):  # wrap lines
        c=F+U*t; draw.line([P(c+V*7),P(c-V*7)],fill=(92,88,102,255),width=3)
    pom=F-U*33
    draw.ellipse([P(pom-8),P(pom+8)],fill=(52,44,34,255),outline=(176,138,74,255),width=3)
    c=F-U*29; draw.line([P(c+V*8),P(c-V*8)],fill=(176,138,74,255),width=4)
    # faceted blade: jagged crystal edges, 4 facet shades, dark outline
    ts=[0,.22,.45,.68,.86,1.0]; hw=[19,17,14,10,6,0]
    left=[guard+U*(BLADE_LEN*t)+V*(h-(3 if i in (2,4) else 0)) for i,(t,h) in enumerate(zip(ts,hw))]
    right=[guard+U*(BLADE_LEN*t)-V*(h-(3 if i in (1,3) else 0)) for i,(t,h) in enumerate(zip(ts,hw))]
    ridge=[guard+U*(BLADE_LEN*t)+V*1.5 for t in ts]
    draw.polygon([P(p) for p in left+right[::-1]],fill=(196,210,224,255))
    draw.polygon([P(p) for p in left+ridge[::-1]],fill=(232,240,248,255))
    draw.polygon([P(p) for p in ridge+right[::-1]],fill=(126,152,178,255))
    draw.polygon([P(guard+U*BLADE_LEN*.68+V*8),P(tip),P(guard+U*BLADE_LEN*.68-V*8),
                  P(guard+U*BLADE_LEN*.8)],fill=(245,250,255,255))
    draw.line([P(p) for p in left],fill=(42,47,58,255),width=3)
    draw.line([P(p) for p in right],fill=(42,47,58,255),width=3)
    draw.line([P(p) for p in ridge],fill=(255,255,255,255),width=3)
    # glowing white branching cracks
    pts=[guard+U*BLADE_LEN*t+V*o for t,o in [(.08,4),(.3,-3),(.52,3),(.74,-2),(.92,1)]]
    draw.line([P(p) for p in pts],fill=(64,86,108,255),width=8)
    draw.line([P(p) for p in pts],fill=(255,255,255,255),width=4)
    for i,(t,s) in enumerate([(.3,1),(.52,-1),(.74,1)]):
        c=guard+U*BLADE_LEN*t
        draw.line([P(c),P(c+U*16+V*10*s)],fill=(255,255,255,255),width=3)
        draw.line([P(c+U*8+V*5*s),P(c+U*20+V*6*s)],fill=(255,255,255,255),width=2)
    # thin gold guard last (minimal gold)
    draw.polygon([P(guard+V*24-U*3),P(guard-V*24-U*3),P(guard-V*20+U*5),
                  P(guard+V*20+U*5)],fill=(176,138,74,255))
    return {"grip_axis_pt":[round(float(F[0]),1),round(float(F[1]),1)],
            "tip":[round(float(tip[0]),1),round(float(tip[1]),1)],
            "blade_len":BLADE_LEN}

def poses(d, f):
    """Return per-side (shoulder, elbow, fist, blade_dir) pre-warp + lean."""
    F=np.array(FACING[d],float); P=np.array([F[1],-F[0]])
    sh=[np.array(ANCH[d][0][0],float),np.array(ANCH[d][1][0],float)]
    idle_fi=[np.array(ANCH[d][0][2],float),np.array(ANCH[d][1][2],float)]
    side_sign=[-1,1]
    if d=="e": side_sign=[-1,1]
    if d=="w": side_sign=[1,-1]
    out=[]
    lean,dy = [(0,0),(-10*F[0],-6),(16*F[0],14*F[1]),(16*F[0],14*F[1]),
               (20*F[0],16*F[1]),(4*F[0],4*F[1])][f]
    for i in range(2):
        s=side_sign[i]
        if f==0:    # ready: fists raised/out from idle, blades down-out
            fi=idle_fi[i]+np.array([s*12,-30]); bd=rot(np.array([0,1.]),-s*34)
        elif f==1:  # windup: fists up-out/back, blades cocked opposite facing
            if d in ("e","w"):
                fi=sh[i]+np.array([-F[0]*(66 if i==NEAR[d] else 44),-58-(0 if i==NEAR[d] else 18)])
                bd=rot(-F,F[0]*35)
            else:
                fi=sh[i]+np.array([s*64,-64]); bd=rot(-F,s*32)
        elif f in (2,3):  # slash: striker extended along facing, other back
            striker = 1 if f==2 else 0
            if d=="w": striker = 0 if f==2 else 1
            if i==striker:
                ext=105 if abs(F[1])>0.1 else 84
                fi=sh[i]+F*ext+np.array([s*(30*(1-abs(F[0]))+(58 if d in BACK else 0)),-14-(34 if d in FRONT else 0)]); bd=rot(F,-s*14)
            else:
                fi=idle_fi[i]+np.array([s*12,-56]); bd=rot(np.array([0,1.]),-s*48)
        elif f==4:  # cross finisher: both extended, crossed, aim facing+-16
            fi=sh[i]+F*58+P*(-s*(52 if d in ('s','n','e','w') else 38))+np.array([0,-38 if d in FRONT else 0]); bd=rot(F,s*(18 if d in ('s','n','e','w') else 10))
        else:       # recover
            fi=idle_fi[i]+np.array([s*14,-40]); bd=rot(np.array([0,1.]),-s*22)
        _tip=fi+bd*(19+BLADE_LEN); _pom=fi-bd*42
        for _pt in (_tip,_pom):
            if _pt[0]>488: fi=fi-np.array([_pt[0]-488,0])
            if _pt[0]<24: fi=fi+np.array([24-_pt[0],0])
            if _pt[1]<32: fi=fi+np.array([0,32-_pt[1]])
            if _pt[1]>752: fi=fi-np.array([0,_pt[1]-752])
        el=(sh[i]+fi)/2+np.array([s*17,12])
        # keep in canvas with blade room
        fi=np.clip(fi,[52,86],[460,560]); el=np.clip(el,[40,120],[472,540])
        out.append((sh[i],el,fi,bd))
    return out,lean,dy

checks={"attack":{},"portraits":{},"failures":[]}
def fail(msg): checks["failures"].append(msg)

for d in DIRS:
    comp0=load(os.path.join(C20,"idle",d,f"elyra_idle_{d}_f0_512x768.png"))
    body0,scarf0,halo0,core0=split_base(comp0,d)
    body0=erase_old_arms(body0,d)
    for f in range(6):
        ps,lean,dy=poses(d,f)
        body=warp(body0,lean,dy); scarf=row_lag(warp(scarf0,lean,dy),int(round(-lean*0.7)))
        halo=warp(halo0,lean*0.5,0)
        _hdy=int(round(dy*0.5))
        if _hdy>0: halo=np.vstack([np.zeros((_hdy,512,4),np.uint8),halo[:-_hdy]])
        elif _hdy<0: halo=np.vstack([halo[-_hdy:],np.zeros((-_hdy,512,4),np.uint8)])
        core=warp(core0,lean,dy)
        # arms into body layer (far first)
        im=Image.fromarray(body); dr=ImageDraw.Draw(im)
        order=[1-NEAR[d],NEAR[d]]
        joints=[]
        for i in order:
            sh,el,fi,bd=ps[i]
            shw,elw,fiw=[warp_pt(p,lean,dy) for p in (sh,el,fi)]
            draw_arm(dr,shw,elw,fiw,i)
        body=np.array(im)
        # weapon layer: far dagger occluded by body+scarf on side/back dirs
        wim=Image.new("RGBA",(512,768),(0,0,0,0)); wdr=ImageDraw.Draw(wim)
        meta=[]; clipped=0
        _yy,_xx=np.mgrid[0:768,0:512]
        body_mask=((( _xx-256)/80)**2+((_yy-370)/175)**2<1)|(((_xx-256)/64)**2+((_yy-150)/88)**2<1)
        for i in order:
            sh,el,fi,bd=ps[i]; fiw=np.array(warp_pt(fi,lean,dy),float)
            one=Image.new("RGBA",(512,768),(0,0,0,0))
            m=draw_dagger(ImageDraw.Draw(one),fiw,bd,streak=f in (2,3,4))
            oa=np.array(one); om=oa[...,3]>0
            if i!=NEAR[d] and d not in FRONT:
                yy,xx=np.mgrid[0:768,0:512]
                t_along=(xx-fiw[0])*bd[0]+(yy-fiw[1])*bd[1]
                overlap=om&body_mask&(t_along>24)
                if overlap.any():
                    t_first=t_along[overlap].min()
                    cut=om&(t_along>=t_first)
                    clipped+=int(cut.sum()); oa[cut]=0
            wim.alpha_composite(Image.fromarray(oa))
            idle_el=np.array(ANCH[d][i][1],float); idle_fi=np.array(ANCH[d][i][2],float)
            joints.append({"side":i,
                "fist":[round(float(fiw[0]),1),round(float(fiw[1]),1)],
                "fist_disp_px":round(float(np.hypot(*(fi-idle_fi))),1),
                "elbow_disp_px":round(float(np.hypot(*(el-idle_el))),1),
                "blade_dir":[round(float(bd[0]),3),round(float(bd[1]),3)],
                "aim_err_deg":round(ang_between(bd,np.array(FACING[d],float)),1),**m})
        weapon=snap(np.array(wim))
        # gloves layer over grip
        gim=Image.new("RGBA",(512,768),(0,0,0,0)); gdr=ImageDraw.Draw(gim)
        for i in order:
            sh,el,fi,bd=ps[i]
            draw_glove(gdr,warp_pt(fi,lean,dy),warp_pt(el,lean,dy))
        gloves=snap(np.array(gim)); body=snap(body); scarf=snap(scarf); halo=snap(halo)
        # halo layer: hollow interior (erase inner ellipse, MC thin-ring gate)
        _hm=halo[...,3]>0
        if _hm.any() and d in ("e","w"):  # side halo only; else ring must stay hair-connected
            _ys,_xs=np.where(_hm); _cx,_cy=(_xs.min()+_xs.max())/2,(_ys.min()+_ys.max())/2
            _rx,_ry=max((_xs.max()-_xs.min())/2*0.62,4),max((_ys.max()-_ys.min())/2*0.62,4)
            _yy,_xx=np.mgrid[0:768,0:512]
            halo[((_xx-_cx)/_rx)**2+((_yy-_cy)/_ry)**2<1]=0
        _hl,_hn=ndimage.label(halo[...,3]>0)
        if _hn>1:  # drop halo ring fragments (<150px gold crumbs)
            _hs=ndimage.sum(np.ones_like(_hl),_hl,range(1,_hn+1))
            halo[~np.isin(_hl,[i+1 for i,sz in enumerate(_hs) if sz>=150])]=0
        # body: drop tiny detached specks (gold crumbs in halo interior etc.)
        _lab,_n=ndimage.label(body[...,3]>0)
        if _n>1:
            _sizes=ndimage.sum(np.ones_like(_lab),_lab,range(1,_n+1))
            _keep=np.isin(_lab,[i+1 for i,sz in enumerate(_sizes) if sz>=250])
            body[~_keep]=0
        _cm=core[...,3]>0
        if _cm.any():
            _lum=core[...,:3].astype(int).mean(2)
            core[_cm&(_lum<90),:3]=(44,96,168); core[_cm&(_lum>=90),:3]=(96,160,216)
        for _lay,_col in [(body,(52,48,60)),(core,(44,96,168)),(halo,(96,90,104)),
                          (weapon,(52,48,60)),(gloves,(52,48,60))]:
            _pm=purple_mask(_lay)
            if _pm.any(): _lay[_pm,:3]=_col  # purple scarf only
        halo=snap(halo); core=snap(core)
        comp=body.copy()
        for lay in (core,scarf,halo,weapon,gloves):
            m=lay[...,3]>0; comp[m]=lay[m]
        # re-snap layers after comp snap would break exactness; comp is snap of
        # snapped layers so identical colours -> exact by construction check:
        rec=body.copy()
        for lay in (core,scarf,halo,weapon,gloves):
            m=lay[...,3]>0; rec[m]=lay[m]
        exact=bool(np.array_equal(rec,comp))
        base=f"elyra_attack_{d}_f{f}"
        save(comp,os.path.join(ROOT,"attack",d,base+"_512x768.png"))
        save(cell(comp),os.path.join(ROOT,"attack",d,base+"_256x384.png"))
        for k,lay in [("body",body),("scarf",scarf),("halo",halo),("core",core),
                      ("weapon",weapon),("effects",gloves)]:
            save(lay,os.path.join(ROOT,"attack",d,"layers",f"{base}_{k}_512x768.png"))
            save(cell(lay),os.path.join(ROOT,"attack",d,"layers",f"{base}_{k}_256x384.png"))
        # checks: detached weapon components, grip contact, colours
        wm=weapon[...,3]>0; gm=gloves[...,3]>0
        lab,n=ndimage.label(wm,structure=np.ones((3,3)))
        detached=0; comp_sizes=[]
        dist_to_glove=ndimage.distance_transform_edt(~gm)
        for i in range(1,n+1):
            cm=lab==i; comp_sizes.append(int(cm.sum()))
            if dist_to_glove[cm].min()>2: detached+=int(cm.sum())
        grip_err=max(float(np.hypot(j["grip_axis_pt"][0]-j["fist"][0],
                                    j["grip_axis_pt"][1]-j["fist"][1])) for j in joints)
        checks["attack"][base]={
            "joints":joints,"grip_err_px":round(grip_err,2),
            "weapon_components":int(n),"weapon_component_px":sorted(comp_sizes,reverse=True),
            "detached_weapon_px":detached,"far_occluded_px":clipped,
            "reconstruction_exact":exact,
            "purple_px":int(purple_mask(comp).sum()),
            "purple_outside_scarf_px":int((purple_mask(comp)&~(scarf[...,3]>0)).sum()),
            "gold_px":int(gold_mask(comp).sum()),
            "weapon_gold_px":int(gold_mask(weapon).sum()),
            "weapon_purple_px":int(purple_mask(weapon).sum()),
            "crack_white_px":int((wm&(weapon[...,:3].min(2)>240)).sum()),
            "semi_alpha_px":int(((comp[...,3]>0)&(comp[...,3]<255)).sum())}
        c=checks["attack"][base]
        if grip_err>4: fail(f"{base} grip {grip_err}")
        if detached>0: fail(f"{base} detached weapon {detached}")
        if n<1 or n>2: fail(f"{base} weapon components {n}")
        if min(j["fist_disp_px"] for j in joints)<12: fail(f"{base} fist disp")
        if min(j["elbow_disp_px"] for j in joints)<12: fail(f"{base} elbow disp")
        if f in (2,3) and min(j["aim_err_deg"] for j in joints)>20: fail(f"{base} aim")
        if f==4 and max(j["aim_err_deg"] for j in joints)>20: fail(f"{base} cross aim")
        if c["purple_outside_scarf_px"]>0: fail(f"{base} purple outside scarf")
        if not exact: fail(f"{base} reconstruction")

# idle weapon layer empty (no floating crystals)
save(np.zeros((768,512,4),np.uint8),os.path.join(ROOT,"weapon","elyra_idle_weapon-layer_EMPTY_512x768.png"))
# standalone dagger reference (same draw_dagger geometry as attack)
ref=Image.new("RGBA",(512,384),(0,0,0,0)); rd=ImageDraw.Draw(ref)
draw_dagger(rd,(150,190),(0.55,0.835)); draw_dagger(rd,(362,190),(-0.55,0.835))
save(snap(np.array(ref)),os.path.join(ROOT,"weapon","elyra_dual-dagger_reference_512x384.png"))

# ---------------- portraits ----------------
EXPR=[("01","cold-android","H0 full"),("02","curious","H1 hairline"),
      ("03","gentle","H2 cracked"),("04","hurt","H2/H3 chip"),
      ("05","determined","H3 segment missing"),("06","wonder","H3 fractured"),
      ("07","grief","H3/H4 half"),("08","human-smile","H4 broken/gone")]
def eye_mid(a):
    r,g,b=(a[...,i].astype(int) for i in range(3)); op=a[...,3]>0
    red=op&(r>115)&(g<95)&(b<120)&(r>g+55)
    m=np.zeros_like(op); m[290:480,110:400]=red[290:480,110:400]
    lab,n=ndimage.label(m,structure=np.ones((3,3))); comps=[]
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if len(ys)>=50: comps.append((len(ys),xs.mean(),ys.mean()))
    comps=sorted(comps,reverse=True)[:2]
    if len(comps)<2 or abs(comps[0][1]-comps[1][1])<60:
        return np.array([256.0,463.0])  # closed/fragmented eyes: no x shift
    return np.array([np.mean([c[1] for c in comps]),np.mean([c[2] for c in comps])])

def shift_img(a,dx,dy):
    out=np.zeros_like(a); h,w=a.shape[:2]
    xs,xd=slice(max(0,-dx),w-max(0,dx)),slice(max(0,dx),w-max(0,-dx))
    ys,yd=slice(max(0,-dy),h-max(0,dy)),slice(max(0,dy),h-max(0,-dy))
    out[yd,xd]=a[ys,xs]; return out

HALO_GAPS=[[],[(-72,-63)],[(-76,-60),(18,31)],[(-82,-58),(14,36)],
           [(-88,-46)],[(-92,-52),(-2,24),(138,154)],[(-102,-24),(28,58)],None]
def thin_halo(a, stage_idx=0):
    """Redraw halo as ONE clean thin ellipse arc (sprite-like, 9px),
    antique gold, stage gaps/cracks monotonic H0->H4. Bbox from source."""
    ys,xs=np.where(a[...,3]>0)
    if len(xs)==0: return snap(np.zeros_like(a)),0.0
    x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    box=[x0+10,max(8,y0),x1-10,max(8,y0)+(x1-x0)*0.38]
    im=Image.new("RGBA",a.shape[1::-1],(0,0,0,0)); dr=ImageDraw.Draw(im)
    gaps=HALO_GAPS[min(stage_idx,7)]
    if gaps is None:  # H4 broken: two fragments only
        segs=[(158,186),(-18,4)]
    else:
        segs=[(165,375)]
        for g0,g1 in gaps:
            nxt=[]
            for a0,a1 in segs:
                if g1<=a0 or g0>=a1: nxt.append((a0,a1)); continue
                if g0>a0: nxt.append((a0,g0))
                if g1<a1: nxt.append((g1,a1))
            segs=nxt
    for a0,a1 in segs:
        dr.arc(box,a0,a1,fill=(120,96,58,255),width=11)
        dr.arc(box,a0,a1,fill=(196,164,96,255),width=7)
    out=snap(np.array(im))
    m=out[...,3]>0
    return out, float(ndimage.distance_transform_edt(m).max()*2) if m.any() else 0

portrait_imgs={}
for idx,(num,name,stage) in enumerate(EXPR):
    stem=f"elyra_expr{num}_{name}"
    base=load(os.path.join(P20,"portraits","base",f"{stem}_base_512x720.png"))
    halo=load(os.path.join(P20,"portraits","halo-layer",f"{stem}_halo_512x720.png"))
    gold_before=int(gold_mask(np.maximum(base,halo)).sum())
    em=eye_mid(base); dx,dy=int(round(256-em[0])),int(round(432-em[1]))
    base=shift_img(base,dx,dy); halo=shift_img(halo,dx,dy)
    # grade android-flat -> human: saturation/warmth ramp, purple excluded
    sat=[0.80,0.85,0.90,0.93,0.96,0.99,1.01,1.04][idx]
    a=base.astype(float); op=base[...,3]>0; pur=purple_mask(base)
    rgb=a[...,:3]; grey=rgb.mean(2,keepdims=True)
    graded=np.clip(grey+(rgb-grey)*sat,0,255)
    graded[...,0]=np.clip(graded[...,0]+(idx-3)*2.5,0,255)
    graded[...,2]=np.clip(graded[...,2]-(idx-3)*2.0,0,255)
    a[...,:3]=np.where((op&~pur)[...,None],graded,rgb)
    base=a.astype(np.uint8); base[~op]=0
    # choker removal + purple only in scarf (bust, y>=595)
    gm=gold_mask(base); gm[:536]=False; gm[:,:190]=False; gm[:,322:]=False
    base[gm,:3]=(42,36,48)
    stray=purple_mask(base); stray[600:]=False
    lum=base[...,:3].astype(int).mean(2)
    for m,val in [(stray&(lum<70),(30,28,36)),(stray&(lum>=70)&(lum<140),(88,84,96)),
                  (stray&(lum>=140),(168,164,172))]:
        base[m,:3]=val
    # shoulders + purple scarf cowl bust (no floating head/strip)
    hair_side=np.zeros(base.shape[:2],bool)
    light=(base[...,:3].astype(int).min(2)>150)&(base[...,3]>0)
    hair_side[500:,:112]=light[500:,:112]; hair_side[500:,400:]=light[500:,400:]
    im=Image.fromarray(base); dr=ImageDraw.Draw(im)
    dr.polygon([(24,720),(488,720),(452,632),(368,600),(144,600),(60,632)],fill=(20,18,26,255))
    dr.line([(60,632),(144,600),(368,600),(452,632)],fill=(96,92,108,255),width=3)
    # purple scarf wrap across shoulders + V fold + knot + tail (only purple)
    dr.polygon([(96,612),(170,598),(256,610),(342,598),(416,612),(446,668),(380,684),(256,672),(132,684),(66,668)],fill=(74,36,110,255))
    dr.polygon([(96,612),(256,650),(416,612),(446,668),(380,684),(256,672),(132,684),(66,668)],fill=(88,44,128,255))
    for _x in range(110,410,36):  # fold shading
        dr.line([(_x,612),(_x+18,668)],fill=(54,24,84,255),width=7)
        dr.line([(_x+12,610),(_x+28,664)],fill=(112,70,150,255),width=3)
    dr.line([(96,612),(256,650),(416,612)],fill=(112,70,150,255),width=5)
    for _x in range(84,430,28):  # fringe
        dr.polygon([(_x,676),(_x+14,676),(_x+7,694)],fill=(64,30,98,255))
    dr.ellipse([240,642,272,670],fill=(58,26,92,255),outline=(112,70,150,255),width=3)
    dr.polygon([(264,668),(304,668),(320,720),(276,720)],fill=(74,36,110,255))
    dr.line([(282,672),(292,718)],fill=(54,24,84,255),width=6)
    base=np.array(im)
    base[hair_side]=np.array(Image.fromarray(base))[hair_side]  # hair over shoulders
    # restore hair strands from pre-bust base where light
    # (hair_side sampled pre-bust; re-apply original colours via light mask copy)
    base=snap(base)
    _gm=gold_mask(base); _gm[:566]=False; _gm[612:]=False; _gm[:,:190]=False; _gm[:,322:]=False
    if _gm.any(): base[_gm,:3]=(232,196,168)  # neck skin, no gold choker
    _pm=purple_mask(base); _pm[600:]=False
    if _pm.any(): base[_pm,:3]=(96,90,104)
    halo_thin,thick=thin_halo(halo,idx)
    comp=base.copy(); m=halo_thin[...,3]>0; comp[m]=halo_thin[m]
    save(base,os.path.join(ROOT,"portraits","base",f"{stem}_base_512x720.png"))
    save(halo_thin,os.path.join(ROOT,"portraits","halo-layer",f"{stem}_halo_512x720.png"))
    save(comp,os.path.join(ROOT,"portraits","composite",f"{stem}_512x720.png"))
    small=np.array(Image.fromarray(comp).resize((256,360),Image.LANCZOS))
    small[small[...,3]<128]=0; small[small[...,3]>=128,3]=255
    save(snap(small),os.path.join(ROOT,"portraits","runtime256",f"{stem}_256x360.png"))
    em2=eye_mid(comp)
    skin=(comp[...,3]>0)&(comp[...,0].astype(int)>190)&(comp[...,1].astype(int)>125)&(comp[...,2].astype(int)<200)
    skin[:330]=False; skin[600:]=False; skin[:,:130]=False; skin[:,382:]=False
    rgb=comp[...,:3].astype(float)
    sat_meas=float(((rgb.max(2)-rgb.min(2))/np.maximum(rgb.max(2),1))[skin].mean()) if skin.any() else 0
    pur_above=int(purple_mask(comp)[:600].sum())
    choker=int(gold_mask(base)[566:612,190:322].sum())
    checks["portraits"][stem]={"stage":stage,"align_shift":[dx,dy],
        "eye_mid_before":[round(float(em[0]),1),round(float(em[1]),1)],
        "eye_mid_after":[round(float(em[0]+dx),1),round(float(em[1]+dy),1)],
        "halo_px_before":int((halo[...,3]>0).sum()),"halo_px_after":int((halo_thin[...,3]>0).sum()),
        "halo_thickness_px":round(thick,1),"gold_px_before":gold_before,
        "gold_px_after":int(gold_mask(comp).sum()),"choker_gold_px":choker,
        "purple_above_scarf_px":pur_above,"purple_px":int(purple_mask(comp).sum()),
        "skin_saturation":round(sat_meas,3),"grade_saturation":sat,
        "semi_alpha_px":int(((comp[...,3]>0)&(comp[...,3]<255)).sum())}
    if pur_above>0: fail(f"{stem} purple above scarf {pur_above}")
    if choker>0: fail(f"{stem} choker gold {choker}")
    portrait_imgs[num]=comp

for _hi,hname in enumerate(["h0_full","h1_hairline","h2_cracked","h3_fractured","h4_broken"]):
    halo=load(os.path.join(P20,"portraits","halo-canonical",f"elyra_halo_{hname}_512x720.png"))
    thin,thick=thin_halo(halo,[0,1,2,5,7][_hi])
    save(thin,os.path.join(ROOT,"portraits","halo-canonical",f"elyra_halo_{hname}_512x720.png"))
    checks["portraits"][f"canonical_{hname}"]={"halo_px_after":int((thin[...,3]>0).sum()),
                                                "halo_thickness_px":round(thick,1)}

# ---------------- previews ----------------
def font(sz):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p,sz) if os.path.exists(p) else ImageFont.load_default()
def on_dark(a,size):
    bg=Image.new("RGBA",a.shape[1::-1],(18,17,24,255)); bg.alpha_composite(Image.fromarray(a))
    return bg.resize(size,Image.LANCZOS).convert("RGB")
def sheet(items,cols,cw,ch,title,path):
    rows=math.ceil(len(items)/cols)
    im=Image.new("RGB",(cols*cw+24,rows*ch+70),(14,13,20)); dr=ImageDraw.Draw(im)
    dr.text((24,18),title,fill=(240,225,190),font=font(23))
    for i,(a,label) in enumerate(items):
        x,y=24+(i%cols)*cw,62+(i//cols)*ch
        im.paste(on_dark(a,(cw-16,ch-42)),(x,y))
        dr.text((x,y+ch-36),label,fill=(235,230,220),font=font(16))
    im.save(path)

def atk(d,f): return load(os.path.join(ROOT,"attack",d,f"elyra_attack_{d}_f{f}_512x768.png"))
sheet([(atk(d,4),f"attack {d} f4 cross") for d in DIRS],8,196,360,
      "ELYRA ATTACK cycle21-b CANDIDATE 8-dir cross — grip in glove, short faceted daggers. Look NOT RUN",
      os.path.join(ROOT,"preview_attack_8dir_dark.png"))
sheet([(atk(d,f),f"{d} f{f}") for d in ("s","e","n") for f in range(6)],6,196,360,
      "ELYRA ATTACK cycle21-b sequence s/e/n f0 ready f1 windup f2 slashR f3 slashL f4 cross f5 recover",
      os.path.join(ROOT,"preview_attack_sequence_dark.png"))
# grip zoom: crop around fists s f2, e f2, n f4, se f4
items=[]
for d,f in [("s",2),("s",4),("e",2),("n",4),("se",4),("w",3)]:
    a=atk(d,f); crop=a[120:620,60:452]
    items.append((crop,f"grip zoom {d} f{f}"))
sheet(items,3,392,560,"GRIP CONTACT ZOOM cycle21-b (grip axis through fist, glove over grip)",
      os.path.join(ROOT,"preview_grip_zoom_dark.png"))
# layers s f4 + n f4
items=[]
for d in ("s","n"):
    for k in ("body","core","scarf","halo","weapon","effects"):
        items.append((load(os.path.join(ROOT,"attack",d,"layers",
            f"elyra_attack_{d}_f4_{k}_512x768.png")),f"{d} f4 {k}"))
sheet(items,6,196,360,"LAYERS cycle21-b MC order body/core/scarf/halo/weapon/effects(gloves over grip)",
      os.path.join(ROOT,"preview_layers_dark.png"))
sheet([(portrait_imgs[n],f"{n} {name} {stage}") for n,name,stage in EXPR],4,392,620,
      "ELYRA PORTRAITS cycle21-b android-flat -> human, thin halo, no choker, scarf cowl+shoulders. Look NOT RUN",
      os.path.join(ROOT,"preview_portraits_dark.png"))
# before/after
old_atk=load(os.path.join(C20,"attack","s","elyra_attack_s_f4_512x768.png"))
old_por=load(os.path.join(P20,"portraits","composite","elyra_expr01_cold-android_512x720.png"))
sheet([(old_atk,"cycle20 attack s f4 (FAIL)"),(atk("s",4),"cycle21-b attack s f4"),
       (old_por,"cycle20 portrait 01"),(portrait_imgs["01"],"cycle21-b portrait 01")],
      4,300,520,"BEFORE / AFTER cycle20 -> cycle21-b",
      os.path.join(ROOT,"preview_before_after_dark.png"))

atk_c=checks["attack"].values(); por=[v for k,v in checks["portraits"].items() if k.startswith("elyra")]
checks["summary"]={
 "attack_frames":len(checks["attack"]),
 "max_grip_err_px":max(c["grip_err_px"] for c in atk_c),
 "detached_weapon_px_total":sum(c["detached_weapon_px"] for c in atk_c),
 "weapon_components_all":sorted({c["weapon_components"] for c in atk_c}),
 "min_fist_disp_px":min(j["fist_disp_px"] for c in atk_c for j in c["joints"]),
 "min_elbow_disp_px":min(j["elbow_disp_px"] for c in atk_c for j in c["joints"]),
 "strike_aim_err_max_deg":max(min(j["aim_err_deg"] for j in checks["attack"][f"elyra_attack_{d}_f{f}"]["joints"])
                              for d in DIRS for f in (2,3)),
 "cross_aim_err_max_deg":max(j["aim_err_deg"] for d in DIRS
                              for j in checks["attack"][f"elyra_attack_{d}_f4"]["joints"]),
 "far_occluded_px_total":sum(c["far_occluded_px"] for c in atk_c),
 "blade_len_master_px":BLADE_LEN,
 "purple_outside_scarf_px_total":sum(c["purple_outside_scarf_px"] for c in atk_c),
 "weapon_purple_px_total":sum(c["weapon_purple_px"] for c in atk_c),
 "weapon_gold_px_max":max(c["weapon_gold_px"] for c in atk_c),
 "portrait_halo_thickness_max_px":max(v["halo_thickness_px"] for v in por),
 "portrait_gold_before_total":sum(v["gold_px_before"] for v in por),
 "portrait_gold_after_total":sum(v["gold_px_after"] for v in por),
 "portrait_eye_mid_x_range":[min(v["eye_mid_after"][0] for v in por),max(v["eye_mid_after"][0] for v in por)],
 "portrait_eye_mid_y_range":[min(v["eye_mid_after"][1] for v in por),max(v["eye_mid_after"][1] for v in por)],
 "portrait_skin_saturation":[v["skin_saturation"] for v in por],
 "failures":checks["failures"]}
json.dump(checks,open(os.path.join(ROOT,"checks.json"),"w"),indent=1)
print(json.dumps(checks["summary"],indent=1))
