import numpy as np
from PIL import Image
from scipy import ndimage
import colorsys, json, hashlib, os

def load(p): return np.array(Image.open(p).convert("RGBA")).copy()
def save(a,p): Image.fromarray(a.astype(np.uint8)).save(p)

def navy(a):
    r,g,b,al=[a[...,i].astype(int) for i in range(4)]
    return (al>0)&(b>r+25)&(b>=g-10)&(b>45)&(r<120)
def gold(a):
    r,g,b,al=[a[...,i].astype(int) for i in range(4)]
    return (al>0)&(r>85)&(g>55)&(r>b+32)&(g>b+12)
def box(shape,x0,x1,y0,y1):
    m=np.zeros(shape[:2],bool); m[y0:y1,x0:x1]=True; return m

def inpaint(a, mask, iters=160):
    ys,xs=np.where(mask)
    if len(ys)==0: return a
    y0,y1=max(ys.min()-8,0),min(ys.max()+9,a.shape[0]); x0,x1=max(xs.min()-8,0),min(xs.max()+9,a.shape[1])
    crop=a[y0:y1,x0:x1].astype(float).copy(); m=mask[y0:y1,x0:x1]
    known=(crop[...,3]>0)&(~m)
    _,inds=ndimage.distance_transform_edt(~known,return_indices=True)
    crop[m]=crop[inds[0][m],inds[1][m]]
    for _ in range(iters):
        avg=(np.roll(crop,1,0)+np.roll(crop,-1,0)+np.roll(crop,1,1)+np.roll(crop,-1,1))/4
        crop[m]=avg[m]
    res=a.copy(); sub=res[y0:y1,x0:x1]; sub[m]=np.clip(crop[m],0,255).astype(np.uint8); sub[m,3]=255
    res[y0:y1,x0:x1]=sub
    return res

def recolour(a,mask,hue,sat_fn,val_fn):
    cols,inv=np.unique(a[mask][:,:3],axis=0,return_inverse=True)
    new=np.zeros_like(cols)
    for i,c in enumerate(cols):
        h,s,v=colorsys.rgb_to_hsv(*(c.astype(float)/255))
        nr,ng,nb=colorsys.hsv_to_rgb(hue,sat_fn(s),val_fn(v))
        new[i]=[nr*255,ng*255,nb*255]
    a[mask]=np.hstack([new[inv],np.full((mask.sum(),1),255)]).astype(np.uint8)
    return a

def stamp_cross(a,cx,cy,h):
    h=int(h*0.72)
    """small heraldic red cross, flared ends, shaded. returns mask"""
    w=int(h*0.72); t=max(6,int(h*0.20))  # bar thickness
    mask=np.zeros(a.shape[:2],bool)
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
    vert=(np.abs(xx-cx)<=t//2)&(np.abs(yy-cy)<=h//2)
    horiz=(np.abs(yy-(cy-int(h*0.12)))<=t//2)&(np.abs(xx-cx)<=w//2)
    # flare: widen near ends
    flare_v=(np.abs(np.abs(yy-cy)-h//2)<t)&(np.abs(xx-cx)<=t//2+int(t*0.45))
    flare_h=(np.abs(np.abs(xx-cx)-w//2)<t)&(np.abs(yy-(cy-int(h*0.12)))<=t//2+int(t*0.45))
    mask=vert|horiz|flare_v|flare_h
    edge=mask&~ndimage.binary_erosion(mask,iterations=2)
    inner=mask&~edge
    hi=inner&(xx<cx)&(yy<cy)
    lum=(a[...,0].astype(float)*0.3+a[...,1]*0.5+a[...,2]*0.2)
    base=np.zeros(a.shape[:2]+(3,),float)
    for m,col in [(mask,(122,18,26)),(inner,(168,28,36)),(hi,(196,52,54)),(edge,(74,10,16))]:
        for c in range(3): base[...,c]=np.where(m,col[c],base[...,c])
    shade=np.clip(0.72+lum/260,0.72,1.12)
    rng=np.random.default_rng(7); noise=rng.uniform(0.92,1.06,a.shape[:2])
    for c in range(3):
        a[...,c]=np.where(mask,np.clip(base[...,c]*shade*noise,0,255),a[...,c])
    a[mask,3]=255
    return mask

def clean_fragments(a,mask,boxes,max_px=1500):
    lab,n=ndimage.label(a[...,3]>0)
    for i in range(1,n+1):
        comp=lab==i; sz=comp.sum()
        if sz>max_px: continue
        ys,xs=np.where(comp); cy,cx=ys.mean(),xs.mean()
        if any(x0<=cx<x1 and y0<=cy<y1 for x0,x1,y0,y1 in boxes):
            a[comp]=0; mask|=comp
    return a,mask
results={}
def finish(name,orig,new,mask):
    outside=np.any(orig!=new,axis=2)&(~mask)
    results[name]=dict(changed_px=int(np.any(orig!=new,axis=2).sum()),
        mask_px=int(mask.sum()), outside_mask_changed=int(outside.sum()),
        opaque_before=int((orig[...,3]>0).sum()), opaque_after=int((new[...,3]>0).sum()))
    print(name,results[name])

# ---------- SHRINE batch10 ----------
p="/tmp/bannerfix/west_sanctuary_shrine.png"; orig=load(p); a=orig.copy(); mask=np.zeros(a.shape[:2],bool)
# remove centre + right banners: navy/gold in their boxes, dilated
for (x0,x1,y0,y1) in [(650,770,450,770),(785,895,530,840)]:
    m=(navy(a)|gold(a))&box(a.shape,x0,x1,y0,y1)
    m=ndimage.binary_dilation(m,iterations=3)&box(a.shape,x0-6,x1+6,y0-6,y1+6)
    # keep crystal/marble/vines: only delete if navy/gold-ish or enclosed
    filled=ndimage.binary_fill_holes(m)
    delm=filled&(a[...,3]>0)
    # don't eat columns: x>=880 right column, centre column x<660 already excluded
    a[delm]=0; mask|=delm
# left banner emblem: gold interior -> cloth inpaint
m=gold(a)&box(a.shape,405,488,480,750)
m=ndimage.binary_dilation(m,iterations=2)
a=inpaint(a,m); mask|=m
# banner hem filigree -> plain cloth
r0,g0,b0,al0=[a[...,i].astype(int) for i in range(4)]
m=box(a.shape,405,490,600,760)&(al0>0)&~navy(a)
a=inpaint(a,m); mask|=m
# basin gold star -> marble inpaint (whole panel interior)
m=gold(a)&box(a.shape,360,530,940,1085)
m=ndimage.binary_dilation(m,iterations=3)&box(a.shape,355,535,935,1090)
ys,xs=np.where(m); a[ys,xs]=a[ys,np.clip(xs+215,0,a.shape[1]-1)]; mask|=m
# top star finial -> gold orb
m=box(a.shape,535,745,0,215)&(a[...,3]>0)
a[m]=0; mask|=m
yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
orb=((xx-638)**2+(yy-178)**2)<=34**2
shade=np.clip(1.15-(((xx-624)**2+(yy-162)**2)**0.5)/80,0.35,1.15); shade=np.round(shade*7)/7; shade=shade*np.random.default_rng(3).uniform(0.94,1.05,shade.shape)
for c,base in enumerate([232,176,74]):
    a[...,c]=np.where(orb,np.clip(base*shade,0,255),a[...,c])
a[orb,3]=255; mask|=orb
# red cross on left banner (banner x388-500,y470-758; centre ~444, upper third)
mask|=stamp_cross(a,444,575,86)
a,mask=clean_fragments(a,mask,[(640,910,440,860)],1500)
save(a,"/tmp/bannerfix/out_shrine.png"); finish("shrine10",orig,a,mask)

# ---------- GATE ----------
p="/tmp/bannerfix/west_village_gate.png"; orig=load(p); a=orig.copy(); mask=np.zeros(a.shape[:2],bool)
# remove right banner + rod
m=(navy(a)|gold(a))&box(a.shape,940,1085,585,1095)
m=ndimage.binary_dilation(m,iterations=3)
filled=ndimage.binary_fill_holes(m)
rod=box(a.shape,915,1105,548,600)&(a[...,3]>0)
# rod: only dark wood/metal horizontal bar, exclude lantern (x<925) and pillar stone x>1085
delm=(filled|rod)&(a[...,3]>0)
# preserve pillar stone at x>=1072: inpaint those instead of delete
stone=delm&box(a.shape,1072,1508,0,1300)
a[delm&~stone]=0; mask|=delm&~stone
if stone.any():
    a=inpaint(a,stone); mask|=stone
# left banner emblem gold interior -> cloth
m=gold(a)&box(a.shape,398,490,500,955)
m=ndimage.binary_dilation(m,iterations=2)
a=inpaint(a,m); mask|=m
mask|=stamp_cross(a,442,640,92)
a,mask=clean_fragments(a,mask,[(930,1090,530,1120)],2500)
save(a,"/tmp/bannerfix/out_gate.png"); finish("gate",orig,a,mask)

# ---------- POLE ----------
p="/tmp/bannerfix/west_banner_pole.png"; orig=load(p); a=orig.copy(); mask=np.zeros(a.shape[:2],bool)
# cloth = large navy/teal component in banner box
r,g,b,al=[a[...,i].astype(int) for i in range(4)]
cloth_cand=(al>0)&(b>r+20)&(b>40)&box(a.shape,350,776,220,1280)
lab,n=ndimage.label(cloth_cand)
sizes=ndimage.sum(cloth_cand,lab,range(1,n+1)); cloth=lab==(np.argmax(sizes)+1)
cloth=ndimage.binary_fill_holes(cloth)
# emblem gold inside cloth -> will inpaint after recolour; record
emb=gold(a)&ndimage.binary_dilation(cloth,iterations=6)&box(a.shape,380,640,300,900)
# recolour cloth to faded navy: hue .635, sat cap .40 (folds keep value)
a=recolour(a,cloth&~emb,0.635,lambda s:min(s*0.68,0.42),lambda v:min(v*1.05,0.68))
mask|=cloth
embd=ndimage.binary_dilation(emb,iterations=3); a=inpaint(a,embd); mask|=embd
mask|=stamp_cross(a,500,470,96)
save(a,"/tmp/bannerfix/out_pole.png"); finish("pole",orig,a,mask)

# ---------- PROJECT SHRINE (and test, scaled) ----------
def proj_shrine(inp,outp,s=1.0):
    orig=load(inp); a=orig.copy(); mask=np.zeros(a.shape[:2],bool)
    def B(x0,x1,y0,y1): return box(a.shape,int(x0*s),int(x1*s),int(y0*s),int(y1*s))
    # remove right banner + centre-back banner
    for bi,(x0,x1,y0,y1) in enumerate([(400,462,190,392),(330,395,185,270)]):
        m=(navy(a)|gold(a))&B(x0,x1,y0,y1)
        m=ndimage.binary_dilation(m,iterations=max(1,int(2*s)))&(a[...,3]>0)
        if bi==0:
            ys,xs=np.where(m); srcx=np.clip(int(700*s)-xs,0,a.shape[1]-1)
            a[ys,xs]=a[ys,srcx]
        else:
            a=inpaint(a,m)
        mask|=m
    # navy inlay panels -> pale warm stone (keep shading): panel boxes
    panel_boxes=[(240,400,350,420),(120,165,310,390),(48,118,452,522),(248,342,528,615),(520,588,282,342)]
    pm=np.zeros(a.shape[:2],bool)
    rr,gg,bb,aa=[a[...,i].astype(int) for i in range(4)]
    panelish=(aa>0)&(bb>=rr-8)&(rr<115)&(bb>35)
    for bx in panel_boxes: pm|=(panelish|gold(a))&B(*bx)
    # recolour: warm pale, value lifted
    a=recolour(a,pm,0.09,lambda s:0.18,lambda v:min(0.35+v*0.75,0.92))
    mask|=pm
    # left banner emblem gold interior -> cloth
    m=gold(a)&B(178,226,170,350); m=ndimage.binary_dilation(m,iterations=max(1,int(2*s)))
    a=inpaint(a,m); mask|=m
    mask|=stamp_cross(a,int(201*s),int(225*s),int(44*s))
    save(a,outp); finish(outp,orig,a,mask)
proj_shrine("/tmp/bannerfix/proj_shrine.png","/tmp/bannerfix/out_proj_shrine.png",1.0)
proj_shrine("/tmp/bannerfix/test_shrine.png","/tmp/bannerfix/out_test_shrine.png",805/678)
json.dump(results,open("/tmp/bannerfix/results.json","w"),indent=1)
