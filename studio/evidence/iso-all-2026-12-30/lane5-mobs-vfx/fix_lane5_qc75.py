#!/usr/bin/env python3
"""QC75 conditional fixes. Cleanup/rescale/recolour of existing image-gen art ONLY.
No procedural pictorial art. Originals kept in variant_qc75_prefx/."""
import os, shutil, json, glob
import numpy as np
from PIL import Image, ImageEnhance
ROOT=os.path.dirname(os.path.abspath(__file__))
VAR=os.path.join(ROOT,'variant_qc75_prefx')
def backup(p):
    rel=os.path.relpath(p,ROOT); d=os.path.join(VAR,rel)
    if not os.path.exists(d):
        os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy2(p,d)
def load(p): backup(p); return Image.open(p).convert('RGBA')
def mute(im,sat=0.6,bright=0.85,cap=None):
    a=im.split()[3]; rgb=im.convert('RGB')
    rgb=ImageEnhance.Color(rgb).enhance(sat); rgb=ImageEnhance.Brightness(rgb).enhance(bright)
    if cap:
        arr=np.array(rgb).astype(int); m=arr.max(axis=2)>cap
        scale=np.where(m,cap/np.maximum(arr.max(axis=2),1),1.0)
        arr=(arr*scale[:,:,None]).astype(np.uint8); rgb=Image.fromarray(arr)
    rgb.putalpha(a); return rgb
def shrink_to(im,canvas,frac_w,frac_h,anchor='bottom'):
    bb=im.getbbox(); content=im.crop(bb)
    nw,nh=max(1,int(canvas[0]*frac_w)),max(1,int(canvas[1]*frac_h))
    # preserve aspect inside box
    s=min(nw/content.width,nh/content.height)
    content=content.resize((max(1,int(content.width*s)),max(1,int(content.height*s))),Image.LANCZOS)
    out=Image.new('RGBA',canvas,(0,0,0,0))
    x=(canvas[0]-content.width)//2
    y=canvas[1]-content.height-4 if anchor=='bottom' else (canvas[1]-content.height)//2
    out.alpha_composite(content,(x,y)); return out
def binary(im,thr=40):
    a=np.array(im).copy(); a[:,:,3]=np.where(a[:,:,3]>=thr,255,0); return Image.fromarray(a,'RGBA')
def palette_lock(im,colors=64):
    a=im.split()[3]; rgb=im.convert('RGB').quantize(colors=colors,method=Image.MEDIANCUT).convert('RGB')
    arr=np.array(rgb).astype(int)
    nearblack=(arr.max(axis=2)<28)
    arr[nearblack]=[46,28,18]  # warm brown shadow, never black; outline family #4F2913
    out=Image.fromarray(arr.astype(np.uint8)); out.putalpha(a); return out

# --- Dawnbrand: smaller + muted (beam was huge saturated gold-white column) ---
for name,frac in [('dawnbrand_1_glow.png',(0.72,0.72)),('dawnbrand_2_burst.png',(0.72,0.72)),
                  ('dawnbrand_3_beam.png',(0.55,0.82)),('dawnbrand_4_ring.png',(0.8,0.8))]:
    p=os.path.join(ROOT,'04-dawnbrand',name); im=load(p)
    im=mute(im,sat=0.78,bright=0.86,cap=222)
    arr=np.array(im).astype(float); arr[:,:,:3]*=[1.06,0.90,0.64]; im=Image.fromarray(np.clip(arr,0,255).astype(np.uint8),'RGBA')  # warm gold, not grey-white          # cap near-white -> muted gold
    im=shrink_to(im,im.size,frac[0],frac[1])
    palette_lock(binary(im)).save(p); print('dawnbrand',name,im.size,im.getbbox())

# --- Blade slash: resize 144->96 canvas, content ~64px (Elyra 48 native), muted ---
for f in sorted(glob.glob(os.path.join(ROOT,'05-blade-shards','*.png'))):
    im=load(f); im=mute(im,sat=0.72,bright=0.90,cap=216)
    im=shrink_to(im,(96,96),0.72,0.72,anchor='center')
    palette_lock(binary(im)).save(f); print('slash',os.path.basename(f),im.getbbox())

# --- Remnant phases: match QC78 keep scale/brightness, night-readable ---
# keep content 224x265 (incl ground plate); new was ~116x141 on 192x176.
# New canvas 256x240, content scaled x1.55 (~180x218), shadow-lift + desat purple.
for f in sorted(glob.glob(os.path.join(ROOT,'02-remnant','new','*.png'))):
    im=load(f); bb=im.getbbox(); content=im.crop(bb)
    content=content.resize((int(content.width*1.55),int(content.height*1.55)),Image.LANCZOS)
    arr=np.array(content).astype(float); rgb=arr[:,:,:3]
    rgb=255*(rgb/255)**0.84            # gamma lift: night silhouette -> readable
    arr[:,:,:3]=np.clip(rgb*1.02,0,255); content=Image.fromarray(arr.astype(np.uint8),'RGBA')
    content=mute(content,sat=0.76,bright=0.97)   # mute saturated P2 purple
    out=Image.new('RGBA',(256,240),(0,0,0,0))
    out.alpha_composite(content,((256-content.width)//2,240-content.height-6))
    palette_lock(binary(out),colors=80).save(f); print('remnant',os.path.basename(f),out.getbbox())

# --- Dash: distinct from husk. Existing dash art is Elyra white/purple; clean pink
# semi fringe, stepped alpha, shrink to Elyra-family canvas 128x80. ---
for f in sorted(glob.glob(os.path.join(ROOT,'06-dash-afterimage','*.png'))):
    im=load(f); arr=np.array(im).astype(int)
    pink=(arr[:,:,0]-arr[:,:,1]>30)&(arr[:,:,2]-arr[:,:,1]>15)&(arr[:,:,3]<200)
    arr[pink,3]=0
    # boost white-hair / violet identity, mute grey (husk-like) pixels toward violet
    grey=(np.abs(arr[:,:,0]-arr[:,:,1])<18)&(np.abs(arr[:,:,1]-arr[:,:,2])<18)&(arr[:,:,3]>0)&(arr[:,:,0]<190)
    arr[grey,0]=np.clip(arr[grey,0]*0.82+30,0,255); arr[grey,2]=np.clip(arr[grey,2]*1.15+35,0,255)
    im=Image.fromarray(arr.astype(np.uint8),'RGBA')
    im=shrink_to(im,(128,80),0.95,0.95,anchor='center')
    a=np.array(im).copy(); a[:,:,3]=np.where(a[:,:,3]>=140,200,np.where(a[:,:,3]>=50,110,0))
    Image.fromarray(a,'RGBA').save(f); print('dash',os.path.basename(f),im.getbbox())

# --- Smoke: pixel clusters (downscale->nearest up), muted warm grey, binary alpha ---
for name in ['smoke_1_puff.png','smoke_2_cloud.png']:
    p=os.path.join(ROOT,'08-smoke-forge-hearth',name); im=load(p)
    im=mute(im,sat=0.35,bright=0.88)
    small=im.resize((24,24),Image.LANCZOS).resize((96,96),Image.NEAREST)  # chunky pixel puffs
    small=shrink_to(small,(96,96),0.78,0.62,anchor='center')
    palette_lock(binary(small,thr=70),colors=24).save(p); print('smoke',name,small.getbbox())

# --- anchors.json: refresh changed entries ---
ap=os.path.join(ROOT,'anchors.json'); data=json.load(open(ap))
def refresh(obj):
    if isinstance(obj,dict):
        for k,v in obj.items():
            if isinstance(v,str) and v.endswith('.png'):
                p=os.path.join(ROOT,v)
                if os.path.exists(p):
                    im=Image.open(p); obj.setdefault('canvas',None)
            else: refresh(v)
# simpler: walk known structure generically, update canvas/bbox where path present
def walk(o):
    if isinstance(o,dict):
        path=o.get('path') or o.get('file') or o.get('sprite')
        if isinstance(path,str) and path.endswith('.png'):
            p=os.path.join(ROOT,path)
            if os.path.exists(p):
                im=Image.open(p).convert('RGBA')
                if 'canvas' in o: o['canvas']=list(im.size)
                if 'size' in o: o['size']=list(im.size)
                if 'bbox' in o: o['bbox']=list(im.getbbox() or (0,0,0,0))
                if 'anchor' in o: o['anchor']=[im.width//2,im.height-6]
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(data)
json.dump(data,open(ap,'w'),indent=2)
print('anchors refreshed; structure keys:',list(data)[:6] if isinstance(data,dict) else type(data))
