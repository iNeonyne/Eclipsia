#!/usr/bin/env python3
"""Eclipsia Ch1 environment/VFX candidates at 256 PPU. Pure 2D, hard alpha,
4px pixel clusters, semantic palette. Candidate only - independent QC decides final."""
import json, math, os, hashlib, shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path.home()/"workspace/your_files/ch1-env-vfx-256"
PROD = Path.home()/"workspace/Eclipsia/Assets/Resources/Production"
PROD256 = Path.home()/"workspace/Eclipsia/Assets/Resources/Production256"
MANIFEST = []
def hx(s): return tuple(int(s[i:i+2],16) for i in (1,3,5))
def save(img, rel, cat, pivot=(0.5,0.5), frames=1, frame_size=None, fps=None, state_of=None, role=""):
    p = ROOT/rel; p.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGBA").save(p, optimize=True)
    e = {"name": p.stem, "path": rel, "category": cat, "status": "candidate",
         "ppu": 256, "width": img.width, "height": img.height,
         "world_w_units": round(img.width/256,3), "world_h_units": round(img.height/256,3),
         "pivot_xy": list(pivot), "frames": frames, "palette_role": role}
    if frame_size: e["frame_size"] = list(frame_size)
    if fps: e["suggested_fps"] = fps
    if state_of: e["state_of"] = state_of
    MANIFEST.append(e); return p

# ---------- periodic noise in diamond-lattice coords (u,v) ----------
# neighbour shifts (256,-128)->v+1, (256,128)->u+1, so period-1 noise in u,v tiles seamlessly
def vnoise(U,V,freq,seed):
    rng = np.random.default_rng(seed)
    g = rng.random((freq,freq))
    x = (U*freq) % freq; y = (V*freq) % freq
    x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int)
    fx = x-x0; fy = y-y0
    sx = fx*fx*(3-2*fx); sy = fy*fy*(3-2*fy)
    x1=(x0+1)%freq; y1=(y0+1)%freq
    return (g[y0,x0]*(1-sx)*(1-sy)+g[y0,x1]*sx*(1-sy)+g[y1,x0]*(1-sx)*sy+g[y1,x1]*sx*sy)
def fbm(U,V,seed,octs=(4,8,16)):
    out=np.zeros_like(U); amp=1; tot=0
    for i,f in enumerate(octs):
        out += amp*vnoise(U,V,f,seed+i*97); tot+=amp; amp*=0.55
    return out/tot

CW,CH = 128,64  # 4px clusters -> 512x256
cy,cx = np.mgrid[0:CH,0:CW]
PX = (cx+0.5)*4; PY=(cy+0.5)*4
U = PX/512 + PY/256; V = PX/512 - PY/256
DIAMOND = (np.abs(np.arange(512)[None,:]-255.5)/256 + np.abs(np.arange(256)[:,None]-127.5)/128) <= 1.0

def ramp(t, cols):
    cols=[np.array(hx(c),float) for c in cols]; t=np.clip(t,0,0.999)
    seg=t*(len(cols)-1); i=np.floor(seg).astype(int); f=(seg-i)[...,None]
    out=np.zeros(t.shape+(3,))
    for k in range(len(cols)-1):
        m=i==k; out[m]=cols[k]*(1-f[m])+cols[k+1]*f[m]
    return out
def speckle(n, lo, hi): return (n>lo)&(n<hi)

_MC={}
def material(name, seed, phase=0.0):
    k=(name,seed,phase)
    if k in _MC: return _MC[k].copy()
    out=_material(name,seed,phase); _MC[k]=out; return out.copy()
def _material(name, seed, phase=0.0):
    n = fbm(U,V,seed); n2 = fbm(U,V,seed+500,(8,16,32)); n3=vnoise(U,V,32,seed+900)
    if name=="grass":
        img=ramp(n*0.75+n2*0.35, ["#2c4522","#3f612e","#557a3a","#71954c"])
        img[speckle(n3,0.78,0.86)]=hx("#86a95c"); img[speckle(n3,0.10,0.16)]=hx("#243a1e")
        img[speckle(n2,0.82,0.845)]=hx("#9aa763")  # dry reclaiming flecks
    elif name=="cleansed":
        img=ramp(n*0.7+n2*0.4, ["#3a5c2c","#548040","#74a354","#93bd6d"])
        img[speckle(n3,0.80,0.83)]=hx("#f2ecd8"); img[speckle(n3,0.90,0.92)]=hx("#e8d98a")
        img[speckle(n3,0.08,0.14)]=hx("#2f4e26")
    elif name=="dirt":
        img=ramp(n*0.8+n2*0.3, ["#4a3826","#5f4830","#75593c","#8a6d4b"])
        img[speckle(n3,0.80,0.87)]=hx("#9c8a70"); img[speckle(n3,0.06,0.12)]=hx("#3a2b1d")
        img[speckle(n2,0.86,0.885)]=hx("#b3a284")  # pale stones
    elif name=="cobble":
        # periodic voronoi stones in u,v
        f=6; pu=(U*f)%1; pv=(V*f)%1; iu=np.floor(U*f); iv=np.floor(V*f)
        rng=np.random.default_rng(seed+77); jit=rng.random((f,f,2))*0.5+0.25
        best=np.full(U.shape,9.); second=np.full(U.shape,9.); tone=np.zeros(U.shape)
        for dv in(-1,0,1):
            for du in(-1,0,1):
                a=((iu+du)%f).astype(int); b=((iv+dv)%f).astype(int)
                dx=pu-(du+jit[b,a,0]); dy=pv-(dv+jit[b,a,1])
                d=np.sqrt(dx*dx+dy*dy)
                m=d<best; second=np.where(m,best,np.minimum(second,d)); tone=np.where(m,jit[b,a,0],tone); best=np.where(m,d,best)
        img=ramp(tone*0.7+n2*0.35, ["#565b5c","#6e7370","#878d86","#9ea39a"])
        img[(second-best)<0.055]=hx("#3d4242")            # mortar
        img[best<0.16]=np.array(hx("#aab0a2"))            # worn crown
        img[speckle(n2,0.84,0.88)&((second-best)>=0.055)]=hx("#5d7a45")  # moss in joints' shade
    elif name=="marble":
        img=ramp(n*0.55+n2*0.3+0.18, ["#b3aa97","#c9c1ad","#ddd5c2","#efe8d6"])
        slab=(np.abs((U*2)%1-0.5)>0.47)|(np.abs((V*2)%1-0.5)>0.47)
        img[slab]=hx("#8f8672")
        img[speckle(n3,0.84,0.87)]=hx("#f7f1de")
    elif name=="marble_cracked":
        img=material("marble",seed)
        ridge=np.abs(fbm(U,V,seed+31,(4,8))-0.5)
        img[ridge<0.012]=hx("#57503f"); img[(ridge>=0.012)&(ridge<0.03)]=hx("#7d7561")
        img[speckle(n3,0.12,0.17)]=hx("#6d7a4c")  # weeds in cracks
        img[speckle(n2,0.88,0.91)]=hx("#a39a83")  # rubble dust
        img=img*0.86
    elif name=="corrupted":
        img=ramp(n*0.8+n2*0.35, ["#140e1e","#211430","#301c44","#41255c"])
        ridge=np.abs(fbm(U,V,seed+41,(4,8,16))-0.5)
        img[ridge<0.02]=hx("#6d3396"); img[(ridge>=0.02)&(ridge<0.045)]=hx("#53267a")
        img[speckle(n3,0.86,0.90)]=hx("#8a4fb0")  # corruption glints, never white-crystal
        img[speckle(n3,0.05,0.10)]=hx("#0c0814")
    elif name=="water":
        flow=((U*3 - phase) % 1.0)
        img=ramp(n*0.6+n2*0.3+0.1, ["#1e3f4a","#2a5563","#386b76","#4a8288"])
        hl=speckle(flow,0.46,0.52)&(n3>0.52)
        img[hl]=hx("#c4e6df"); img[speckle(flow,0.52,0.57)&(n3>0.62)]=hx("#8fc4c2")
        img[speckle(n3,0.90,0.925)]=hx("#e6f4ec")
    else: raise ValueError(name)
    return img

def tile_image(rgb_cells):
    big=np.repeat(np.repeat(rgb_cells,4,axis=0),4,axis=1)
    out=np.zeros((256,512,4),dtype=np.uint8)
    out[...,:3]=np.clip(big,0,255).astype(np.uint8); out[...,3]=np.where(DIAMOND,255,0)
    return Image.fromarray(out,"RGBA")

DIRS={"ne":((PX-256)/256-(PY-128)/128)/2, "se":((PX-256)/256+(PY-128)/128)/2,
      "sw":-((PX-256)/256-(PY-128)/128)/2, "nw":-((PX-256)/256+(PY-128)/128)/2}
PAIRS=[("grass","dirt"),("dirt","cobble"),("grass","water"),("cleansed","corrupted"),("marble","marble_cracked")]
EDGE_TINT={("grass","dirt"):"#86a95c",("dirt","cobble"):"#9c8a70",("grass","water"):"#e6f4ec",
           ("cleansed","corrupted"):"#53267a",("marble","marble_cracked"):"#7d7561"}
BASES=["grass","dirt","cobble","water","cleansed","corrupted","marble","marble_cracked"]
base_imgs={}
for bi,b in enumerate(BASES):
    for vi,var in enumerate("ab"):
        im=tile_image(material(b,1000+bi*131+vi*17))
        save(im,f"terrain/base_{b}_{var}.png","terrain_base",role=f"{b} interior tile")
        if var=="a": base_imgs[b]=im
trans_imgs={}
for pi,(a,b) in enumerate(PAIRS):
    for d,s in DIRS.items():
        for vi,var in enumerate("ab"):
            seed=3000+pi*211+vi*37+list(DIRS).index(d)*7
            wob=(fbm(U,V,seed,(4,8))-0.5)*0.34 + (0.03 if var=="b" else -0.02)
            mask=s>wob
            img=np.where(mask[...,None], material(b,1000+BASES.index(b)*131+vi*17), material(a,1000+BASES.index(a)*131+vi*17))  # same seeds as base tiles: SE seams continue
            band=np.abs(s-wob)<0.045
            n3=vnoise(U,V,32,seed+99)
            fringe=band&(n3>0.42)
            img[fringe]=hx(EDGE_TINT[(a,b)])
            img[band&(n3<=0.30)]=np.array(hx(EDGE_TINT[(a,b)]))*0.55
            if (a,b)==("grass","water"):  # muddy bank line under foam
                img[(s>wob-0.10)&(s<=wob-0.045)]=hx("#5f4c33")
            if (a,b)==("cleansed","corrupted"):  # tendrils reaching into clean side
                img[(s<=wob)&(s>wob-0.13)&(n3>0.72)]=hx("#41255c")
            im=tile_image(img)
            save(im,f"terrain/trans_{a}_{b}_{d}_{var}.png","terrain_transition",
                 role=f"{a}->{b} toward {d}")
            if var=="a": trans_imgs[(a,b,d)]=im

# 3x3 proofs: diamond lattice, columns progress A -> transition(ne) -> B; plus base repeat
def lattice(tiles):  # tiles[r][c]; r steps NE (+256,-128), c steps SE (+256,+128)
    out=Image.new("RGBA",(1536,768),(24,26,24,255))
    for r in range(3):
        for c in range(3):
            out.alpha_composite(tiles[r][c],((r+c)*256,256+(c-r)*128))
    return out
for a,b in PAIRS:
    tiles=[[base_imgs[a]]*3,[trans_imgs[(a,b,"ne")]]*3,[base_imgs[b]]*3]  # r=NE progression
    save(lattice(tiles),f"proofs/proof_3x3_{a}_{b}.png","proof",role="3x3 directional transition proof (A|trans NE|B)")
for b in BASES:
    save(lattice([[base_imgs[b]]*3]*3),f"proofs/proof_3x3_base_{b}.png","proof",role="3x3 base repeat proof")

# ---------- water / stream animation ----------
for i in range(8):
    im=tile_image(material("water",5000,phase=i/8))
    save(im,f"water/water_clean_f{i+1:02d}.png","water_anim",frames=8,fps=8,role="clean water loop frame")
for i in range(6):  # stream channel running SW->NE with grass banks
    s=DIRS["se"]; wob=(fbm(U,V,6100,(4,8))-0.5)*0.18
    chan=np.abs(s-wob)<0.20
    img=np.where(chan[...,None], material("water",6100,phase=i/6), material("grass",6103))
    edge=(np.abs(np.abs(s-wob)-0.20)<0.035)
    img[edge&(vnoise(U,V,32,6200+i)>0.35)]=hx("#e6f4ec")
    img[(np.abs(s-wob)>=0.20)&(np.abs(s-wob)<0.27)]=hx("#5f4c33")
    save(tile_image(img),f"water/stream_segment_f{i+1:02d}.png","water_anim",frames=6,fps=8,role="stream segment loop frame")
for i in range(4):  # foam bank overlay (transparent), sits on water edge
    s=DIRS["ne"]; wob=(fbm(U,V,6300,(4,8))-0.5)*0.3
    band=np.abs(s-wob-0.02*i)<0.05
    cells=np.zeros((CH,CW,4),dtype=np.uint8)
    m=band&(vnoise(U,V,32,6400+i*13)>0.38)
    cells[m]=(*hx("#eef7ee"),255)
    big=np.repeat(np.repeat(cells,4,axis=0),4,axis=1); big[~DIAMOND]=0
    save(Image.fromarray(big,"RGBA"),f"water/bank_foam_overlay_f{i+1:02d}.png","water_overlay",frames=4,fps=6,role="bank foam overlay")
for i in range(4):  # ripple ring 256x128
    yy,xx=np.mgrid[0:128,0:256]
    r=np.sqrt(((xx-128)/118)**2+((yy-64)/54)**2)
    out=np.zeros((128,256,4),dtype=np.uint8)
    ring=np.abs(r-(0.25+0.22*i))<0.045
    dith=((xx//4+yy//4)%2==0)
    out[ring&dith]=(*hx("#c4e6df"),255)
    out[np.abs(r-(0.12+0.22*i))<0.03]=(*hx("#8fc4c2"),255)
    save(Image.fromarray(out,"RGBA"),f"water/ripple_f{i+1:02d}.png","water_overlay",frames=4,fps=8,role="ripple ring")

# ---------- VFX ----------
def canvas(w,h): return np.zeros((h,w,4),dtype=np.uint8)
def put(arr,mask,col): arr[mask]=(*hx(col),255)
def dither(arr,mask,col,keep=0.5,cell=8):
    yy,xx=np.mgrid[0:arr.shape[0],0:arr.shape[1]]
    pat=((xx//cell)+(yy//cell))%2==0 if keep<=0.5 else ((xx//cell)%2==0)|((yy//cell)%2==0)
    put(arr,mask&pat,col)
def sheet(frames,rel,cat,fps,role,pivot=(0.5,0.5)):
    frames=[f.resize((f.width//4,f.height//4),Image.NEAREST).resize(f.size,Image.NEAREST) for f in frames]
    w,h=frames[0].size; sh=Image.new("RGBA",(w*len(frames),h))
    for i,f in enumerate(frames): sh.alpha_composite(f,(i*w,0))
    save(sh,rel,cat,pivot=pivot,frames=len(frames),frame_size=(w,h),fps=fps,role=role)
    return sh
def arc_frame(w,h,cx,cy,r0,r1,a0,a1,cols,taper=True):
    yy,xx=np.mgrid[0:h,0:w]; dx=xx-cx; dy=(yy-cy)*1.0
    r=np.sqrt(dx*dx+dy*dy); ang=np.degrees(np.arctan2(-dy,dx))%360
    span=(a1-a0)%360; rel=(ang-a0)%360
    t=rel/max(span,1)
    width=(r1-r0)*(np.sin(np.pi*np.clip(t,0,1))**0.6 if taper else 1)
    mid=(r0+r1)/2
    arr=canvas(w,h)
    put(arr,(rel<=span)&(np.abs(r-mid)<width/2),cols[1])
    put(arr,(rel<=span)&(np.abs(r-mid)<width/4),cols[0])
    put(arr,(rel<=span)&(np.abs(r-mid-width/2)<3),cols[2])
    return Image.fromarray(arr,"RGBA")
def shards(img,pts,col="#ffffff",s=10):
    d=ImageDraw.Draw(img)
    for x,y in pts: d.polygon([(x,y-s),(x+s//2,y),(x,y+s),(x-s//2,y)],fill=(*hx(col),255))
    return img

# Dawnbrand arcs: white crystal + Radiance gold edge, 8f sweep
frames=[]
for i in range(8):
    a0=-30+i*22; f=arc_frame(384,384,192,210,118,186,a0,a0+115,["#ffffff","#f3e3b0","#c9a24d"])
    f=shards(f,[(192+int(150*math.cos(math.radians(a0+100))),210-int(150*math.sin(math.radians(a0+100))))],s=14-i)
    frames.append(f)
sheet(frames,"vfx/vfx_dawnbrand_arc_sheet.png","vfx",16,"Dawnbrand white/gold arc (Radiance)")
# Dual-blade ribbons: two offset white arcs
frames=[]
for i in range(8):
    a0=140-i*24
    f=arc_frame(384,384,192,192,92,148,a0,a0+100,["#ffffff","#e8e4da","#b9b4a6"])
    g=arc_frame(384,384,192,192,138,190,a0+150,a0+235,["#ffffff","#ddd6c8","#a89f8d"])
    f.alpha_composite(g); frames.append(f)
sheet(frames,"vfx/vfx_dual_blade_ribbon_sheet.png","vfx",18,"dual-blade white ribbons")
def ground_ring(w,h,rx,ry,frac,cols,dens=0.5,ticks=0,inner=None):
    yy,xx=np.mgrid[0:h,0:w]
    r=np.sqrt(((xx-w/2)/rx)**2+((yy-h/2)/ry)**2)
    arr=canvas(w,h)
    dither(arr,r<1.0,cols[1],keep=dens)
    put(arr,np.abs(r-1.0)<0.035,cols[0])
    if inner is not None: put(arr,np.abs(r-inner)<0.03,cols[0])
    if ticks:
        ang=np.degrees(np.arctan2(-(yy-h/2)*2,xx-w/2))%360
        put(arr,(r>0.86)&(r<1.0)&((ang%(360/ticks))<7),cols[0])
    return Image.fromarray(arr,"RGBA")
# Heal ring gold/white
frames=[]
for i in range(8):
    f=ground_ring(512,256,225,105,i/8,["#e8c96a","#8a6d2f"],dens=0.5,inner=0.35+0.07*i)
    pts=[(256+int(190*math.cos(i*0.8+k*1.57)),128-int(80*math.sin(i*0.8+k*1.57))-i*4) for k in range(4)]
    frames.append(shards(f,pts,"#fff6d8",9))
sheet(frames,"vfx/vfx_heal_ring_sheet.png","vfx",12,"heal ring gold/white",pivot=(0.5,0.5))
# Telegraphs light/standard/heavy: red danger, pattern encodes tier, inner shape shrinks
for tier,dens,ticks,rx in [("light",0.5,0,150),("standard",0.5,8,205),("heavy",0.75,12,240)]:
    frames=[]
    for i in range(6):
        cols=["#e04a3a","#7a1f1a"] if tier!="light" else ["#d96a4a","#6e2a1e"]
        f=ground_ring(512,256,rx,rx//2,i/6,cols,dens=dens,ticks=ticks,inner=0.92-0.13*i)
        if tier=="heavy":  # double boundary
            yy,xx=np.mgrid[0:256,0:512]; r=np.sqrt(((xx-256)/rx)**2+((yy-128)/(rx//2))**2)
            a=np.array(f); put(a,np.abs(r-0.90)<0.025,"#e04a3a"); f=Image.fromarray(a,"RGBA")
        frames.append(f)
    sheet(frames,f"vfx/vfx_telegraph_{tier}_sheet.png","vfx",12,f"enemy telegraph {tier} (red danger, dither fill)")
# Boss sweep cone + slam ring: red edge, purple-black corruption fill
frames=[]
for i in range(8):
    yy,xx=np.mgrid[0:384,0:768]; dx=xx-150; dy=(yy-192)*1.6
    r=np.sqrt(dx*dx+dy*dy); ang=np.degrees(np.arctan2(-dy,dx))
    sweep=-55+110*(i/7)
    arr=canvas(768,384)
    cone=(r<560)&(np.abs(ang-sweep)<26)
    dither(arr,cone,"#301c44",keep=0.75)
    put(arr,cone&(np.abs(np.abs(ang-sweep)-26)<1.6),"#e04a3a")
    put(arr,cone&(np.abs(ang-sweep)<2.2),"#7d3aa8")
    frames.append(Image.fromarray(arr,"RGBA"))
sheet(frames,"vfx/vfx_boss_sweep_sheet.png","vfx",14,"boss sweep cone red/purple-corruption",pivot=(0.2,0.5))
frames=[]
for i in range(8):
    rx=70+i*42
    f=ground_ring(768,384,min(rx,360),min(rx//2,175),i/8,["#e04a3a","#301c44"],dens=0.75,ticks=12,inner=max(0.15,0.85-0.1*i))
    d=ImageDraw.Draw(f); rng=np.random.default_rng(i)
    for k in range(10):  # debris + ground cracks
        a=k*0.63+i*0.2; x=384+int(rx*0.85*math.cos(a)); y=192-int(rx*0.42*math.sin(a))-i*3
        d.rectangle([x-5,y-5,x+5,y+5],fill=(*hx("#53267a"),255))
        d.line([384,192,x,y+14],fill=(*hx("#140e1e"),255),width=4)
    frames.append(f)
sheet(frames,"vfx/vfx_boss_slam_sheet.png","vfx",14,"boss slam shockwave red/purple-corruption")
# Sanctuary cleanse: white/gold expanding, purple fragments dull and fall
frames=[]
for i in range(8):
    f=ground_ring(512,256,60+i*26,30+i*13,i/8,["#ffffff","#c9a24d"],dens=0.5,inner=0.55)
    d=ImageDraw.Draw(f)
    for k in range(9):
        a=k*0.7; x=256+int((50+i*22)*math.cos(a)); y=110-int(40*math.sin(a))+i*i//2
        s=max(3,11-i); col="#7d3aa8" if i<4 else "#4a3a55"
        d.polygon([(x,y-s),(x+s//2,y),(x,y+s),(x-s//2,y)],fill=(*hx(col),255))
    frames.append(shards(f,[(256,70-i*5)],"#fff6d8",12))
sheet(frames,"vfx/vfx_sanctuary_cleanse_sheet.png","vfx",12,"sanctuary cleanse white/gold, corruption fragments fall")
# Hit spark directional burst
frames=[]
for i in range(6):
    arr=canvas(256,256); d=Image.new("RGBA",(256,256)); dr=ImageDraw.Draw(d)
    L=28+i*16
    for k in range(9):
        a=math.radians(-70+k*17+i*4); x=110+int(L*math.cos(a)); y=128-int(L*0.8*math.sin(a))
        dr.line([110,128,x,y],fill=(*hx("#ffffff" if k%2 else "#e8c96a"),255),width=max(3,9-i))
    frames.append(shards(d,[(110,128)],"#ffffff",max(6,20-i*2)))
sheet(frames,"vfx/vfx_hit_spark_sheet.png","vfx",20,"hit spark white/gold directional",pivot=(0.43,0.5))
# Dash trail low white streaks
frames=[]
for i in range(6):
    arr=canvas(384,192); yy,xx=np.mgrid[0:192,0:384]
    for k in range(5):
        yc=70+k*16; length=90+i*42-k*12
        m=(np.abs(yy-yc)<(7-k))&(xx>330-length)&(xx<330)&(((xx//8)%2)==0 if k>2 else True)
        put(arr,m,"#ffffff" if k in(1,2) else "#cfc9b8")
    frames.append(Image.fromarray(arr,"RGBA"))
sheet(frames,"vfx/vfx_dash_trail_sheet.png","vfx",18,"dash trail low white streaks",pivot=(0.86,0.5))

# ---------- banner cross recolour fix (gold cross -> muted red, finial/pole kept) ----------
banner=Image.open(PROD256/"ENV_NavyBanner_256.png").convert("RGBA")
a=np.array(banner).astype(int); r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
yy,xx=np.mgrid[0:banner.height,0:banner.width]
gold=(al>200)&(r>82)&(g>52)&(b<92)&(r>b+28)&(g>b+8)&(xx>120)&(xx<370)&(yy>270)&(yy<650)
lum=(0.5*r+0.4*g+0.1*b)
out=a.copy()
out[...,0]=np.where(gold,np.clip(lum*0.95,60,175),r)
out[...,1]=np.where(gold,np.clip(lum*0.30,18,62),g)
out[...,2]=np.where(gold,np.clip(lum*0.26,16,55),b)
save(Image.fromarray(out.astype(np.uint8),"RGBA"),"variants/banner_navy_red_cross.png","variant",
     pivot=(0.5,0.02),state_of="ENV_NavyBanner_256",role="navy church banner, muted red cross (canon fix)")
print("banner cross px recoloured:",int(gold.sum()))

# ---------- interior / night variants of existing 256 props ----------
def grade(img,mode):
    a=np.array(img).astype(float); rgb,al=a[...,:3],a[...,3:4]
    lum=rgb.mean(axis=2,keepdims=True)
    if mode=="night":
        rgb=rgb*np.array([0.42,0.48,0.72])+np.array([6,8,22])
        warm=(rgb[...,0]>90)&(rgb[...,0]>rgb[...,2]+25)
        rgb[warm]=rgb[warm]*np.array([1.5,1.25,0.8])  # lit windows/hearth stay warm
    elif mode=="interior_warm":
        rgb=rgb*np.array([1.12,1.0,0.82])+np.array([10,4,0])
        rgb=lum*0.25+rgb*0.75
    return Image.fromarray(np.clip(np.dstack([rgb,al]),0,255).astype(np.uint8),"RGBA")
PROPS=[("ENV_AlbaHouse_256",["night"]),("ENV_AlbaHearth_256",["night","interior_warm"]),
       ("ENV_AlbaTable_256",["night","interior_warm"]),("ENV_AlbaBed_256",["night","interior_warm"]),
       ("ENV_AlbaShelves_256",["night","interior_warm"]),("ENV_BriarfordHouse_256",["night"]),
       ("ENV_MarketStall_256",["night"]),("ENV_VillageWell_256",["night"]),
       ("ENV_VillageShrine_256",["night"]),("ENV_AncientTree_256",["night"])]
for name,modes in PROPS:
    src=Image.open(PROD256/f"{name}.png").convert("RGBA")
    for mode in modes:
        save(grade(src,mode),f"variants/{name}_{mode}.png","variant",pivot=(0.5,0.02),
             state_of=name,role=f"{mode} state of existing 256 prop")

# ---------- ambient animation ----------
def chunky_draw(w,h):
    img=Image.new("RGBA",(w,h)); return img,ImageDraw.Draw(img)
frames=[]  # smoke
for i in range(8):
    img,d=chunky_draw(256,384)
    for k in range(6):
        t=(k+i/8)/6; x=128+int(38*math.sin(t*5+i)); y=int(350-t*300); rad=int(18+t*52)
        col=["#8b8d8c","#a3a5a2","#bcbeb9"][k%3]
        d.ellipse([x-rad,y-rad//2,x+rad,y+rad//2],fill=(*hx(col),255))
    frames.append(img)
sheet(frames,"ambient/ambient_smoke_sheet.png","ambient",8,"chimney smoke loop",pivot=(0.5,0.0))
frames=[]  # lantern post flicker
for i in range(6):
    img,d=chunky_draw(256,512)
    d.rectangle([120,180,136,500],fill=(*hx("#4a3826"),255))
    d.rectangle([84,500,172,512],fill=(*hx("#3d4242"),255))
    d.polygon([(128,44),(76,96),(180,96)],fill=(*hx("#2c2f33"),255))
    d.rectangle([88,96,168,190],outline=(*hx("#2c2f33"),255),width=10)
    fl=26+((i*7)%13)
    d.ellipse([128-fl,150-fl,128+fl,150+fl],fill=(*hx("#f2c96a"),255))
    d.ellipse([114,128,142,172],fill=(*hx("#fff3cf"),255))
    a=np.array(img); yy,xx=np.mgrid[0:512,0:256]
    glow=(np.sqrt((xx-128)**2+(yy-150)**2)<105)&(((xx//6+yy//6)%2)==0)&(a[...,3]==0)
    a[glow]=(*hx("#8a6d2f"),255); frames.append(Image.fromarray(a,"RGBA"))
sheet(frames,"ambient/ambient_lantern_sheet.png","ambient",8,"lantern flicker + dither glow",pivot=(0.5,0.0))
frames=[]  # laundry line wave
for i in range(6):
    img,d=chunky_draw(512,256)
    d.line([8,40,504,28],fill=(*hx("#3a2b1d"),255),width=5)
    for k,(x0,w,col) in enumerate([(40,110,"#ddd5c2"),(180,90,"#8a9a7a"),(300,120,"#b3a284"),(440,60,"#7a6a55")]):
        wave=int(10*math.sin(i*1.05+k*1.4))
        d.polygon([(x0,38),(x0+w,34),(x0+w-6,150+wave),(x0+w//2,168-wave),(x0+6,150+wave)],fill=(*hx(col),255))
        d.polygon([(x0+w//3,36),(x0+w//3+14,36),(x0+w//3+8,158+wave),(x0+w//3-4,158+wave)],fill=(*hx("#000000"),255)) if False else None
        d.line([x0+w//3,40,x0+w//3-4,150+wave],fill=(*hx("#8f8672"),255),width=6)
        d.line([x0+2*w//3,38,x0+2*w//3-4,150-wave],fill=(*hx("#8f8672"),255),width=6)
    frames.append(img)
sheet(frames,"ambient/ambient_laundry_sheet.png","ambient",6,"laundry wave loop",pivot=(0.5,1.0))
frames=[]  # hanging sign swing
for i in range(6):
    img,d=chunky_draw(256,384); sw=int(16*math.sin(i*1.05))
    d.rectangle([36,30,52,380],fill=(*hx("#4a3826"),255))
    d.rectangle([36,44,220,60],fill=(*hx("#5f4830"),255))
    d.line([90,60,90+sw,110],fill=(*hx("#2c2f33"),255),width=5)
    d.line([190,60,190+sw,110],fill=(*hx("#2c2f33"),255),width=5)
    d.polygon([(70+sw,110),(212+sw,110),(212+sw,225),(141+sw,255),(70+sw,225)],fill=(*hx("#6e5236"),255),outline=(*hx("#3a2b1d"),255),width=6)
    d.ellipse([116+sw,140,166+sw,190],outline=(*hx("#e8d98a"),255),width=7)  # painted sun mark, no text
    frames.append(img)
sheet(frames,"ambient/ambient_sign_swing_sheet.png","ambient",6,"inn sign swing loop",pivot=(0.5,0.0))
frames=[]  # grass tuft sway
for i in range(6):
    img,d=chunky_draw(256,256); bend=int(18*math.sin(i*1.05))
    for k in range(26):
        x=34+k*7+(k%3)*4; hgt=90+(k*37)%95; col=["#3f612e","#557a3a","#71954c"][k%3]
        d.polygon([(x-4,250),(x+4,250),(x+bend*(hgt//60),250-hgt)],fill=(*hx(col),255))
    frames.append(img)
sheet(frames,"ambient/ambient_grass_sway_sheet.png","ambient",6,"grass tuft sway loop",pivot=(0.5,0.0))

# ---------- contact sheets ----------
def contact(items,rel,cols,cell=(340,220),bg=(26,28,30,255)):
    rows=math.ceil(len(items)/cols)
    sh=Image.new("RGBA",(cols*cell[0],rows*cell[1]),bg)
    for i,p in enumerate(items):
        im=Image.open(ROOT/p).convert("RGBA")
        if "sheet" in p:  # show a middle frame
            e=[m for m in MANIFEST if m["path"]==p][0]; fw=e["frame_size"][0]
            im=im.crop((fw*(e["frames"]//2),0,fw*(e["frames"]//2+1),im.height))
        im.thumbnail((cell[0]-16,cell[1]-16),Image.NEAREST)
        sh.alpha_composite(im,((i%cols)*cell[0]+(cell[0]-im.width)//2,(i//cols)*cell[1]+(cell[1]-im.height)//2))
    sh.save(ROOT/rel,optimize=True); return rel
contact([f"terrain/base_{b}_a.png" for b in BASES]+[f"terrain/trans_{a}_{b}_ne_a.png" for a,b in PAIRS],
        "proofs/contact_terrain_dark.png",5)
contact([f"terrain/base_{b}_a.png" for b in BASES]+[f"terrain/trans_{a}_{b}_ne_a.png" for a,b in PAIRS],
        "proofs/contact_terrain_white.png",5,bg=(245,243,238,255))
contact([m["path"] for m in MANIFEST if m["category"]=="vfx"],"proofs/contact_vfx_dark.png",4,cell=(420,300))
contact([m["path"] for m in MANIFEST if m["category"]=="vfx"],"proofs/contact_vfx_white.png",4,cell=(420,300),bg=(245,243,238,255))
contact([m["path"] for m in MANIFEST if m["category"] in("ambient","water_anim","water_overlay")],
        "proofs/contact_ambient_water.png",4,cell=(420,300))
contact([m["path"] for m in MANIFEST if m["category"]=="variant"],"proofs/contact_variants.png",4,cell=(380,380))

(ROOT/"manifest.json").write_text(json.dumps(
    {"status":"candidate only - independent QC decides final","ppu":256,
     "count":len(MANIFEST),"assets":MANIFEST},indent=1))
# copies into Unity Resources with env256_ prefix (no .meta - integrator imports)
PROD.mkdir(parents=True,exist_ok=True); copied=0
for m in MANIFEST:
    if m["category"]=="proof": continue
    dst=PROD/("env256_"+m["path"].replace("/","_"))
    shutil.copyfile(ROOT/m["path"],dst); copied+=1
print(f"assets={len(MANIFEST)} copied_to_production={copied}")
from collections import Counter; print(Counter(m["category"] for m in MANIFEST))
