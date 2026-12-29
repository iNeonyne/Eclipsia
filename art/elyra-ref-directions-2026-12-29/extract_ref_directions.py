#!/usr/bin/env python3
"""Extract Elyra's 5 reference views exactly (no cape/halo redraw) -> 8 dirs 128x128.
Source: workspace/user/files/1000536793_35_sc5o.png (1536x1024 JPEG, dark bg, labels on top)
Method: bg-colour distance mask -> keep components, shadow threshold below boots, no hole fill ->
premultiplied Lanczos downscale -> binarize alpha. West dirs are exact mirrors.
Feet pivot: (64,124); figure bottom at y=124, top >=2.
"""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

SRC = Path.home()/"workspace/user/files/1000536793_35_sc5o.png"
OUT = Path(__file__).resolve().parent
BG = np.array([19,17,30], dtype=float)
# column boundaries in verified empty gaps between figures
BOUNDS = [0,336,637,910,1216,1536]
VIEWS = ["south","south-east","east","north-east","north"]
MIRROR = {"south-west":"south-east","west":"east","north-west":"north-east"}
ORDER = ["south","south-east","east","north-east","north","north-west","west","south-west"]
LABELS = ["1 S","2 SE","3 E","4 NE","5 N","6 NW","7 W","8 SW"]
PIVOT = (64,124); TARGET_H = 122  # top y=2 .. bottom y=124

im = np.array(Image.open(SRC).convert("RGB")).astype(float)
dist = np.sqrt(((im-BG)**2).sum(axis=2))

def extract(x0,x1):
    mask = dist[:,x0:x1] > 7  # dark cape interior is close to bg; 12 left pinholes
    mask[916:,:] = dist[916:,x0:x1] > 22  # floor shadow (dist~15) below boots; boots stay
    mask[:140,:] = False  # drop labels (end y~134); halo/body component starts y~168
    lab,n = ndimage.label(mask)
    sizes = ndimage.sum(mask,lab,range(1,n+1))
    keep = np.zeros_like(mask)
    for i,s in enumerate(sizes,1):
        if s >= 50:  # body+halo plus real detached glove/cape pieces; drop JPEG specks
            keep[lab==i] = True
    holes = ndimage.binary_fill_holes(keep) & ~keep
    hlab,hn = ndimage.label(holes)
    if hn:
        hsizes = ndimage.sum(holes,hlab,range(1,hn+1))
        for i,sz in enumerate(hsizes,1):
            if sz < 120: keep[hlab==i]=True  # interior pinholes only; halo/arm/cape gaps >=120 stay clear
    # re-keep only large comps after fill (filled label counters etc. already excluded by y crop)
    lab,n = ndimage.label(keep)
    sizes = ndimage.sum(keep,lab,range(1,n+1))
    keep2 = np.zeros_like(keep)
    for i,s in enumerate(sizes,1):
        if s >= 50: keep2[lab==i]=True
    ys,xs = np.where(keep2)
    y0,y1,xa,xb = ys.min(),ys.max(),xs.min(),xs.max()
    crop_rgb = im[y0:y1+1, x0+xa:x0+xb+1]
    crop_a = keep2[y0:y1+1, xa:xb+1].astype(float)
    # feet centroid: opaque pixels in bottom 25 source rows
    foot = keep2[y1-24:y1+1, xa:xb+1]
    fy,fx = np.where(foot)
    foot_cx = fx.mean()  # in crop coords
    # premultiplied downscale
    h,w = crop_a.shape
    scale = TARGET_H/h
    nw = max(1,round(w*scale))
    prem = np.dstack([crop_rgb*crop_a[...,None], crop_a*255]).astype(np.uint8)
    small = Image.fromarray(prem,"RGBA").resize((nw,TARGET_H),Image.LANCZOS)
    arr = np.array(small).astype(float)
    alpha = arr[...,3]
    rgb = np.zeros_like(arr[...,:3])
    nz = alpha>0
    rgb[nz] = np.clip(arr[...,:3][nz]*255.0/alpha[nz,None],0,255)
    bin_a = (alpha>=110).astype(np.uint8)*255
    rgba = np.dstack([rgb,bin_a]).astype(np.uint8)
    rgba[bin_a==0]=0
    lab,n = ndimage.label(bin_a>0)
    if n>1:
        sizes = ndimage.sum(bin_a>0,lab,range(1,n+1))
        for i,sz in enumerate(sizes,1):
            if sz < 5: rgba[lab==i]=0  # stray specks / detached 1px cape tip
    # place: bottom at pivot y, feet centroid x at pivot x
    canvas = Image.new("RGBA",(128,128),(0,0,0,0))
    px = round(PIVOT[0]-foot_cx*scale)
    py = PIVOT[1]-TARGET_H+1
    px = max(0,min(128-nw,px))
    canvas.alpha_composite(Image.fromarray(rgba,"RGBA"),(px,py))
    info = dict(source_bbox=[int(x0+xa),int(y0),int(x0+xb),int(y1)],
                source_size=[int(w),int(h)], scaled_size=[int(nw),TARGET_H],
                paste=[int(px),int(py)], foot_centroid_source_x=float(x0+xa+foot_cx))
    return canvas, info

sprites={}; manifest={"source":str(SRC),"canvas":[128,128],"pivot":list(PIVOT),
  "method":"bg-distance mask, components, floor-shadow removal, no hole fill, premultiplied downscale, binary alpha; no cape/halo redraw",
  "directions":{}}
for name,x0,x1 in zip(VIEWS,BOUNDS[:-1],BOUNDS[1:]):
    img,info = extract(x0,x1); sprites[name]=img
    manifest["directions"][name]={**info,"origin":"extracted reference view"}
for name,src in MIRROR.items():
    sprites[name]=sprites[src].transpose(Image.FLIP_LEFT_RIGHT)
    manifest["directions"][name]={"origin":f"exact mirror of {src}"}

for name in ORDER:
    p=OUT/f"{name}.png"; sprites[name].save(p)
    a=np.array(sprites[name])[...,3]
    ys,xs=np.where(a>0)
    manifest["directions"][name].update(
        file=f"{name}.png", sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
        bbox=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],
        opaque_px=int((a==255).sum()), semi_px=int(((a>0)&(a<255)).sum()))

# numbered proof: 4x2, sprites enlarged 3x nearest on dark + checker strip
cell_w,cell_h=128*3,128*3+34
proof=Image.new("RGBA",(cell_w*4,cell_h*2),(22,20,34,255))
chk=np.zeros((cell_h*2,cell_w*4,4),dtype=np.uint8)
yy,xx=np.mgrid[0:cell_h*2,0:cell_w*4]
chk[((xx//24)+(yy//24))%2==0]=[58,56,72,255]; chk[((xx//24)+(yy//24))%2==1]=[34,32,46,255]
proof=Image.fromarray(chk,"RGBA")
dr=ImageDraw.Draw(proof)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",26)
except Exception: font=ImageFont.load_default()
for i,(name,lab) in enumerate(zip(ORDER,LABELS)):
    cx,cy=(i%4)*cell_w,(i//4)*cell_h
    big=sprites[name].resize((384,384),Image.NEAREST)
    proof.alpha_composite(big,(cx,cy+34))
    dr.text((cx+12,cy+4),f"{lab}  {name}",fill=(255,255,255,255),font=font)
    # pivot marker
    px,py=cx+PIVOT[0]*3,cy+34+PIVOT[1]*3
    dr.line([px-10,py,px+10,py],fill=(255,80,80,255),width=2)
    dr.line([px,py-10,px,py+10],fill=(255,80,80,255),width=2)
proof.save(OUT/"numbered_proof_8dir.png")
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2))
print(json.dumps(manifest,indent=2))
