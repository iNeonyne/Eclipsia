#!/usr/bin/env python3
"""Elyra C hood-off 16-dir candidate sheets. Identity locked to reference bases;
animation = integer band transforms of the approved directional bases (no redraw,
no arbitrary rotation). Shards are a SEPARATE layer, never baked into body."""
import json, math, os, subprocess, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

WS = os.path.expanduser("~/workspace")
OUT = f"{WS}/your_files/ch1-assets/elyra"
PROJ = f"{WS}/Eclipsia-Godot/assets/characters/elyra"
TMP = "/tmp/elyra_build"; os.makedirs(TMP, exist_ok=True)
REF16 = f"{WS}/imagine_media/media-generation-same-elyra-character-from-firs-0-33710e3c-3b47-4945-92e2-3db2252da3c0.webp"
HERO = f"{WS}/imagine_media/media-generation-high-quality-production-game-a-0-23deecea-08dd-4b9d-8137-209390039f9c.webp"
NEW = f"{WS}/imagine_media/media-generation-create-a-sprite-sheet-of-exact-0-201da73b-7dd5-4529-b720-b40c8bd62597.webp"
DIRS = ["E","ESE","SE","SSE","S","SSW","SW","WSW","W","WNW","NW","NNW","N","NNE","NE","ENE"]
CELL_W, CELL_H, FOOT_Y, CX, BODY_H = 160, 168, 160, 80, 148

def components(mask, min_area=4000):
    lab,n=ndimage.label(mask)
    boxes=[]
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        area=int((lab[sl]==i).sum())
        if area>=min_area: boxes.append((sl[1].start,sl[0].start,sl[1].stop,sl[0].stop,area))
    return boxes


def flood_bg(near_bg):
    lab,n=ndimage.label(near_bg)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    return np.isin(lab,list(border))


def cut_sheet(path, key):
    im = Image.open(path).convert("RGB"); a = np.asarray(im).astype(int)
    if key=="white": near = (a.min(2)>232) & ((a.max(2)-a.min(2))<28)
    else: near = (a[:,:,1]>150) & (a[:,:,1]-a[:,:,0]>60) & (a[:,:,1]-a[:,:,2]>60)
    bg = flood_bg(near)
    alpha = np.where(bg,0,255).astype(np.uint8)
    rgba = np.dstack([np.asarray(im), alpha])
    boxes = components(alpha>0)
    return Image.fromarray(rgba), boxes

def despill_choke(img):
    """Remove green-key fringe: choke 1px green-tinted edge, despill band, binary alpha."""
    a = np.asarray(img).astype(int).copy()
    for _ in range(2):
        al = a[:,:,3]>0
        green = (a[:,:,1]-a[:,:,0]>28) & (a[:,:,1]-a[:,:,2]>28)
        edge = al & ~np.roll(al,1,0) | al & ~np.roll(al,-1,0) | al & ~np.roll(al,1,1) | al & ~np.roll(al,-1,1)
        kill = edge & green
        if not kill.any(): break
        a[kill,3]=0
    # despill remaining green cast (Elyra has no green): cap G at max(R,B)+12
    cap = np.maximum(a[:,:,0],a[:,:,2])+12
    a[:,:,1] = np.minimum(a[:,:,1], cap)
    a[:,:,3] = np.where(a[:,:,3]>127,255,0)
    a[a[:,:,3]==0]=0
    return Image.fromarray(a.astype(np.uint8))

def pixfix_green(cut, name):
    """Composite cutout on per-asset green key (absent from Elyra; magenta would
    endanger purple scarf), pixfix chroma cut, then despill/choke."""
    bg = Image.new("RGB", cut.size, (0,255,0)); bg.paste(cut, mask=cut.split()[3])
    inp, outp = f"{TMP}/{name}_key.png", f"{TMP}/{name}_pixfix.png"
    bg.save(inp)
    r = subprocess.run([f"{WS}/tools/bin/pixfix","--no-config","process",inp,outp,
        "--chroma-key","00FF00","--chroma-tolerance","0.25","--no-quantize",
        "--grid-size","2","--overwrite"], capture_output=True, text=True)
    if r.returncode!=0 or not os.path.exists(outp):
        print("pixfix fallback", name, r.stderr[-300:]); return despill_choke(cut)
    return despill_choke(Image.open(outp).convert("RGBA"))

def normalize(cut):
    """Scale to BODY_H, place foot-centre: bbox bottom at FOOT_Y, bbox centre x=CX."""
    bbox = cut.split()[3].getbbox(); cut = cut.crop(bbox)
    s = BODY_H/cut.height; w = max(1,round(cut.width*s))
    cut = cut.resize((w,BODY_H), Image.LANCZOS)
    a = np.asarray(cut).copy(); a[:,:,3]=np.where(a[:,:,3]>127,255,0); a[a[:,:,3]==0]=0
    cut = despill_choke(Image.fromarray(a.astype(np.uint8)))
    cell = Image.new("RGBA",(CELL_W,CELL_H),(0,0,0,0))
    cell.alpha_composite(cut,(CX-w//2, FOOT_Y-BODY_H))
    return cell

# ---- extract bases ----
sheet16, boxes16 = cut_sheet(REF16,"white")
boxes16.sort(key=lambda b:(b[1]//300, b[0]))
print("16dir components", len(boxes16), [(b[0],b[1]) for b in boxes16])
new, boxes_new = cut_sheet(NEW,"green")
boxes_new.sort(key=lambda b:b[0]); print("new components", len(boxes_new))
def cell_from(sheet, box, name):
    _c=f"{TMP}/{name}_cell.png"
    if os.path.exists(_c): return Image.open(_c).convert("RGBA")
    pad=6; b=(max(0,box[0]-pad),max(0,box[1]-pad),box[2]+pad,box[3]+pad)
    r=normalize(pixfix_green(sheet.crop(b), name)); r.save(_c); return r
cells16 = [cell_from(sheet16,b,f"c{i}") for i,b in enumerate(boxes16)]
cells_new = [cell_from(new,b,f"n{i}") for i,b in enumerate(boxes_new)]
# mapping (audited visually): see README. Mirrors: SSW<-SSE, SW<-SE, ENE<-WNW.
base = {}
src = {"E":cells16[3],"ESE":cells16[2],"SE":cells16[12],"SSE":cells16[13],"S":cells16[0],
       "WSW":cells_new[2],"W":cells16[11],"WNW":cells_new[3],"NW":cells16[8],
       "NNW":cells16[9],"N":cells16[7],"NNE":cells16[6],"NE":cells16[10]}
base.update(src)
def mirrored(img):
    m = img.transpose(Image.FLIP_LEFT_RIGHT)
    # repaint thigh strap (dark band on skin, lower body) to skin tone: asymmetry repair
    a=np.asarray(m).copy(); h=a.shape[0]
    skin=(a[:,:,0]>150)&(a[:,:,1]>90)&(a[:,:,1]<190)&(a[:,:,2]<170)&(a[:,:,3]>0)
    dark=(a.max(2)<90)&(a[:,:,3]>0)
    band=np.zeros_like(dark); band[int(h*0.60):int(h*0.72),:]=True
    near_skin=np.roll(skin,2,0)|np.roll(skin,-2,0)
    fix=dark&band&near_skin
    # only thin horizontal runs: keep if skin above and below within 4px
    fix &= np.roll(skin,4,0)&np.roll(skin,-4,0)
    a[fix]=[232,178,152,255]
    return Image.fromarray(a)
base["SSW"]=mirrored(base["SSE"]); base["SW"]=mirrored(base["SE"]); base["ENE"]=mirrored(base["WNW"])
for d in DIRS: base[d].save(f"{TMP}/base_{d}.png")

# ---- animation transforms ----
def facing(d):
    ang = math.radians(DIRS.index(d)*22.5)  # E=0, clockwise (screen y down): S=90
    return math.cos(ang), math.sin(ang)*0.5  # iso squash

def transform(img, d, bob=0, lean=0.0, sway=0, leg_swing=0.0, leg_lift=0, lunge=0.0, tint=None):
    fx,fy = facing(d); a=np.asarray(img); out=np.zeros_like(a)
    H,W = a.shape[:2]; leg_y=int(H*0.70)
    for y in range(H):
        t = 1.0-(y-(FOOT_Y-BODY_H))/BODY_H
        dx = int(round(lean*fx*max(0,t) + lunge*fx + (sway if y>leg_y else 0)))
        dy = bob if y<FOOT_Y-6 else 0
        ny=y+dy
        if not (0<=ny<H): continue
        if leg_swing and y>=leg_y:
            for (x0,x1),sgn in (((0,CX),1),((CX,W),-1)):
                sh=int(round(leg_swing*sgn*(0.4+0.6*abs(fx)) + leg_swing*0.3*fy*sgn))
                yy=ny+(-leg_lift if sgn>0 else 0)
                if not (0<=yy<H): continue
                seg=a[y,x0:x1]; m=seg[:,3]>0
                xs=np.nonzero(m)[0]+x0+dx+sh; ok=(xs>=0)&(xs<W)
                out[yy,xs[ok]]=seg[m][ok]
        else:
            row=a[y]; m=row[:,3]>0; xs=np.nonzero(m)[0]+dx; ok=(xs>=0)&(xs<W)
            out[ny,xs[ok]]=row[m][ok]
    out[FOOT_Y+1:]=0
    im=Image.fromarray(out)
    if tint:
        t=np.asarray(im).astype(float); m=t[:,:,3]>0
        t[m,:3]=t[m,:3]*(1-tint[3])+np.array(tint[:3])*tint[3]
        im=Image.fromarray(t.astype(np.uint8))
    return im


ACTIONS = {
 "idle":  [dict(bob=b,sway=s) for b,s in [(0,0),(-1,1),(-2,0),(-1,-1)]],
 "walk":  [dict(bob=b,sway=s,leg_swing=l,leg_lift=lf) for b,s,l,lf in
           [(0,0,5,2),(-2,1,2,0),(0,0,-5,0),(-2,-1,-2,2),(0,0,5,2),(-2,1,0,0)]],
 "run":   [dict(bob=b,lean=6,sway=s,leg_swing=l,leg_lift=lf) for b,s,l,lf in
           [(-1,0,8,3),(-3,2,3,0),(-1,0,-8,0),(-3,-2,-3,3),(-1,0,8,3),(-3,2,0,0)]],
 "dash":  [dict(bob=b,lean=ln,lunge=lu,sway=s) for b,ln,lu,s in
           [(0,-3,-3,0),(-2,10,5,-3),(-2,13,9,-4),(0,4,3,-1)]],
 "attack":[dict(lean=ln,lunge=lu,bob=b,sway=s) for ln,lu,b,s in
           [(-4,-3,0,0),(-6,-4,-1,1),(8,7,-2,-2),(11,10,-2,-3),(5,5,-1,-1),(0,0,0,0)]],
 "hurt":  [dict(lean=-7,lunge=-5,bob=1,tint=(255,60,60,0.45)),
           dict(lean=-9,lunge=-7,bob=2), dict(lean=-3,lunge=-2,bob=1)],
}
FPS = {"idle":6,"walk":10,"run":12,"dash":16,"attack":14,"hurt":12}

# ---- shards (separate layer) from hero reference ----
hero, hboxes = cut_sheet(HERO,"white")
hboxes.sort(key=lambda b:-b[4]); print("hero components", [(b[2]-b[0],b[3]-b[1]) for b in hboxes])
shard_imgs=[]
for i,b in enumerate(hboxes[1:7]):  # largest = body, rest = shards
    s = pixfix_green(hero.crop((b[0]-4,b[1]-4,b[2]+4,b[3]+4)), f"shard{i}")
    bb=s.split()[3].getbbox(); s=s.crop(bb)
    s=s.resize((max(8,round(s.width*20/s.height)),20), Image.LANCZOS)
    a=np.asarray(s).copy(); a[:,:,3]=np.where(a[:,:,3]>127,255,0); a[a[:,:,3]==0]=0
    shard_imgs.append(Image.fromarray(a.astype(np.uint8)))
# expand 2 extracted shards to 5 countable variants (flip/scale only)
_base=list(shard_imgs)
for _f,_sc in [(True,0.75),(False,0.6),(True,0.55)]:
    _s=_base[len(shard_imgs)%len(_base)]
    if _f: _s=_s.transpose(Image.FLIP_LEFT_RIGHT)
    shard_imgs.append(_s.resize((max(6,round(_s.width*_sc)),max(6,round(_s.height*_sc))),Image.NEAREST))
print("shards", [s.size for s in shard_imgs])

def shard_layer(d, action, fi, nframes):
    fx,fy=facing(d); layer=Image.new("RGBA",(CELL_W,CELL_H),(0,0,0,0))
    cx,cy=CX,FOOT_Y-84
    if action=="attack":
        prog=[0.15,0.1,0.55,0.85,1.0,0.4][fi]
        for i,s in enumerate(shard_imgs[:5]):
            ang=math.atan2(fy,fx)+(i-2)*0.38
            r=22+34*prog
            x=int(cx+math.cos(ang)*r)-s.width//2; y=int(cy+math.sin(ang)*r*0.7)-s.height//2
            layer.alpha_composite(s,(x,y))
    elif action=="dash":
        for i,s in enumerate(shard_imgs[:5]):
            x=int(cx-fx*(34+i*7)+(i-2)*6)-s.width//2; y=int(cy-fy*(34+i*7)+(i-2)*9)-s.height//2
            layer.alpha_composite(s,(x,y))
    else:
        spin = fi/max(1,nframes)*math.tau*(0.5 if action in("walk","run") else 0.25)
        for i,s in enumerate(shard_imgs[:5]):
            ang=spin+i*math.tau/5
            x=int(cx+math.cos(ang)*44)-s.width//2
            y=int(cy+math.sin(ang)*16-4+((fi+i)%2)*-2)-s.height//2
            layer.alpha_composite(s,(x,y))
    return layer

def normal_map(img):
    a=np.asarray(img).astype(float); al=a[:,:,3]/255
    lum=(a[:,:,:3].mean(2)/255)*al
    blur=np.asarray(Image.fromarray((lum*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(float)/255
    gy,gx=np.gradient(blur)
    n=np.zeros((*al.shape,4),np.uint8)
    n[:,:,0]=np.clip(128-gx*900,0,255); n[:,:,1]=np.clip(128+gy*900,0,255); n[:,:,2]=235
    n[:,:,3]=a[:,:,3]; n[a[:,:,3]==0]=0
    return Image.fromarray(n)

def emissive_map(img):
    a=np.asarray(img).astype(int); out=np.zeros_like(a,dtype=np.uint8)
    red=(a[:,:,0]>110)&(a[:,:,0]-a[:,:,1]>70)&(a[:,:,0]-a[:,:,2]>50)&(a[:,:,3]>0)
    gold=(a[:,:,0]>120)&(a[:,:,1]>80)&(a[:,:,1]-a[:,:,2]>45)&(a[:,:,3]>0)
    gold[int(CELL_H*0.32):,:]=False  # halo + ear units only, not trim
    out[red]=[255,30,30,255]; out[gold]=[255,190,70,255]
    return Image.fromarray(out)

def shard_emissive(img):
    a=np.asarray(img).copy(); m=a[:,:,3]>0
    a[m]=[235,245,255,255]; a[~m]=0; return Image.fromarray(a)

os.makedirs(OUT,exist_ok=True); os.makedirs(PROJ,exist_ok=True)
frames_dir=f"{OUT}/frames"; os.makedirs(frames_dir,exist_ok=True)
manifest={"character":"Elyra","identity":"C hood-off","status":"usable",
 "cell":[CELL_W,CELL_H],"foot_row_y":FOOT_Y,"pivot":[CX,FOOT_Y],"body_height_px":BODY_H,
 "display_height_px":112,"display_scale":round(112/BODY_H,4),"directions":DIRS,
 "key_colour":"#00FF00 green (absent from Elyra; magenta rejected - purple scarf)",
 "mirrored":["SSW<-SSE","SW<-SE","ENE<-WNW"],"actions":{}}
for action, specs in ACTIONS.items():
    n=len(specs)
    sheets={k:Image.new("RGBA",(CELL_W*n,CELL_H*16),(0,0,0,0)) for k in
            ("body","normal","emissive","shards","shards_normal","shards_emissive")}
    for di,d in enumerate(DIRS):
        for fi,spec in enumerate(specs):
            fr=transform(base[d],d,**spec); sh=shard_layer(d,action,fi,n)
            sheets["body"].alpha_composite(fr,(fi*CELL_W,di*CELL_H))
            sheets["normal"].alpha_composite(normal_map(fr),(fi*CELL_W,di*CELL_H))
            sheets["emissive"].alpha_composite(emissive_map(fr),(fi*CELL_W,di*CELL_H))
            sheets["shards"].alpha_composite(sh,(fi*CELL_W,di*CELL_H))
            sheets["shards_normal"].alpha_composite(normal_map(sh),(fi*CELL_W,di*CELL_H))
            sheets["shards_emissive"].alpha_composite(shard_emissive(sh),(fi*CELL_W,di*CELL_H))
            fr.save(f"{frames_dir}/elyra_{action}_{d.lower()}_{fi:02d}.png")
    names={"body":f"elyra_{action}.png","normal":f"elyra_{action}_normal.png",
           "emissive":f"elyra_{action}_emissive.png","shards":f"elyra_shards_{action}.png",
           "shards_normal":f"elyra_shards_{action}_normal.png",
           "shards_emissive":f"elyra_shards_{action}_emissive.png"}
    for k,fn in names.items():
        sheets[k].save(f"{OUT}/{fn}"); sheets[k].save(f"{PROJ}/{fn}")
    # labelled grid (internal QC)
    lab=Image.new("RGB",(CELL_W*n+44,CELL_H*16),(38,38,48)); dr=ImageDraw.Draw(lab)
    for di,d in enumerate(DIRS):
        dr.text((4,di*CELL_H+CELL_H//2),d,fill=(255,220,120))
        for fi in range(n):
            cell=sheets["body"].crop((fi*CELL_W,di*CELL_H,(fi+1)*CELL_W,(di+1)*CELL_H))
            sh=sheets["shards"].crop((fi*CELL_W,di*CELL_H,(fi+1)*CELL_W,(di+1)*CELL_H))
            lab.paste(cell,(44+fi*CELL_W,di*CELL_H),cell); lab.paste(sh,(44+fi*CELL_W,di*CELL_H),sh)
            dr.rectangle([44+fi*CELL_W,di*CELL_H,44+(fi+1)*CELL_W-1,(di+1)*CELL_H-1],outline=(90,90,110))
            dr.line([44+fi*CELL_W,di*CELL_H+FOOT_Y,44+(fi+1)*CELL_W,di*CELL_H+FOOT_Y],fill=(255,80,80))
        dr.text((46,di*CELL_H+3),f"{action} {d}",fill=(200,220,255))
    lab.save(f"{OUT}/elyra_{action}_labelled.png")
    manifest["actions"][action]={"frames":n,"fps":FPS[action],"sheets":names}
    print(action,"done")

for i,s in enumerate(shard_imgs):
    s.save(f"{OUT}/elyra_shard_{i}.png"); s.save(f"{PROJ}/elyra_shard_{i}.png")
    shard_emissive(s).save(f"{PROJ}/elyra_shard_{i}_emissive.png")
    normal_map(s).save(f"{PROJ}/elyra_shard_{i}_normal.png")
base_sheet=Image.new("RGBA",(CELL_W*16,CELL_H),(0,0,0,0))
for i,d in enumerate(DIRS): base_sheet.alpha_composite(base[d],(i*CELL_W,0))
base_sheet.save(f"{OUT}/elyra_16dir_base.png"); base_sheet.save(f"{PROJ}/elyra_16dir_base.png")

# validation: fringe / alpha / foot row
val={}
for action in ACTIONS:
    im=np.asarray(Image.open(f"{OUT}/elyra_{action}.png")).astype(int)
    al=im[:,:,3]>0
    green=al&(im[:,:,1]-im[:,:,0]>40)&(im[:,:,1]-im[:,:,2]>40)
    semi=int(((im[:,:,3]>0)&(im[:,:,3]<255)).sum())
    below=0
    for di in range(16):
        below+=int((im[di*CELL_H+FOOT_Y+1:(di+1)*CELL_H,:,3]>0).sum())
    val[action]={"green_fringe_px":int(green.sum()),"semi_alpha_px":semi,"px_below_foot_row":below}
manifest["validation"]=val
json.dump(manifest,open(f"{OUT}/elyra_manifest.json","w"),indent=1)
json.dump(manifest,open(f"{PROJ}/elyra_manifest.json","w"),indent=1)
print(json.dumps(val,indent=1))
