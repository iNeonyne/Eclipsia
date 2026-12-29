#!/usr/bin/env python3
"""Elyra chibi chained-ribbon S-direction 13 rig parts candidate.
Source: chained-ribbon directions concept sheet front figure (pack34/concept lineage).
Method: cream-background flood key, polygon part cuts on 512x768 master,
painted-under bands + rounded joint discs filled by nearest-colour, pivots+manifest.
Candidate only - not final, not hand-painted cleanup."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

OUT=os.path.dirname(os.path.abspath(__file__))
SRC="/home/hatch/workspace/imagine_media/media-generation-make-it-chained-ribbon-cape-th-0-ba9874ec-7230-4d81-b8e0-20bc90b21a96.webp"
W,H=512,768; GROUND=(256,744)

src=Image.open(SRC).convert("RGB")
crop=src.crop((18,315,405,1160))
scale=700/crop.height; nw=int(crop.width*scale)
fig=crop.resize((nw,700),Image.LANCZOS)
master=Image.new("RGB",(W,H),(242,235,220))
master.paste(fig,((W-nw)//2,GROUND[1]-700))
rgb=np.asarray(master).astype(np.int16)
# Silhouette-traced alpha: cream bg is too close to white hair for colour keying.
yy,xx=np.mgrid[0:H,0:W]
def _pm0(points):
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).polygon(points,fill=255); return np.asarray(m)>0
head_ellipse=_pm0([(190,118),(256,108),(325,120),(380,165),(406,235),(400,315),(372,350),(345,322),(330,348),(300,330),(256,346),(212,330),(182,348),(168,320),(140,350),(112,312),(106,235),(132,165)])
def _pm(points):
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).polygon(points,fill=255); return np.asarray(m)>0
body=_pm([(158,372),(358,372),(392,505),(406,706),(364,716),(340,632),(336,730),(268,730),(260,652),(252,652),(244,730),(174,730),(168,632),(142,716),(114,706),(124,505)])
halo_ring=(((xx-256)/110)**2+((yy-90)/40)**2<=1)&~(((xx-256)/84)**2+((yy-94)/23)**2<=1)
alpha=head_ellipse|body|halo_ring
alpha[730:,:]=False  # ground shadow
# cut cream gaps: between legs low, sides below cape
cream=np.sqrt(((rgb-np.array([242,235,220]))**2).sum(2))<34
gap=np.zeros((H,W),bool); gap[648:730,246:267]=True; gap[560:730,:112]=True; gap[560:730,408:]=True
alpha&=~(cream&gap)
rgba=np.dstack([np.asarray(master),(alpha*255).astype(np.uint8)])
Image.fromarray(rgba).save(os.path.join(OUT,"elyra_s_anchor_keyed.png"))

def poly_mask(points):
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).polygon(points,fill=255)
    return np.asarray(m)>0

def nearest_fill(img_rgba, mask):
    """Fill mask pixels with colour of nearest opaque pixel in img."""
    opaque=img_rgba[:,:,3]>0
    if not opaque.any(): return img_rgba
    _,inds=ndimage.distance_transform_edt(~opaque,return_indices=True)
    out=img_rgba.copy()
    ys,xs=np.where(mask&~opaque)
    src_y,src_x=inds[0][ys,xs],inds[1][ys,xs]
    out[ys,xs,:3]=img_rgba[src_y,src_x,:3]; out[ys,xs,3]=255
    return out

# name, polygon, pivot_master, draw_order, bone, under_bands[(x0,y0,x1,y1)], joint_discs[(cx,cy,r)]
PARTS=[
 ("cape_ribbon_left",[(150,388),(190,412),(184,560),(178,718),(116,712),(126,520),(136,432)],(182,402),1,"cape_l",[(150,370,215,430),(120,462,200,585)],[(182,402,26)]),
 ("cape_ribbon_right",[(326,402),(372,430),(408,560),(402,718),(336,704),(330,535)],(338,412),2,"cape_r",[(310,385,380,450),(320,462,405,585)],[(338,412,26)]),
 ("leg_left",[(168,508),(259,508),(259,732),(172,732)],(214,532),3,"upleg_l",[(172,478,256,545)],[(214,532,34)]),
 ("leg_right",[(257,508),(348,508),(343,732),(257,732)],(301,532),4,"upleg_r",[(260,478,344,545)],[(301,532,34)]),
 ("torso",[(188,394),(332,394),(338,520),(300,646),(256,662),(214,646),(180,520)],(256,502),5,"spine",[(190,362,330,425)],[(256,502,40)]),
 ("upper_arm_left",[(146,412),(208,408),(208,492),(146,494)],(186,428),6,"arm_l",[(150,392,208,450)],[(186,428,24),(176,480,22)]),
 ("upper_arm_right",[(312,436),(372,436),(372,494),(312,494)],(342,452),7,"arm_r",[(315,415,370,470)],[(342,452,24),(350,480,22)]),
 ("glove_left",[(122,462),(208,462),(208,584),(126,584)],(176,480),8,"forearm_l",[(135,442,205,500)],[(176,480,26)]),
 ("glove_right",[(318,462),(398,462),(398,584),(318,584)],(350,480),9,"forearm_r",[(325,442,392,500)],[(350,480,26)]),
 ("scarf_tail",[(292,392),(358,408),(378,498),(334,510),(302,452)],(322,406),10,"scarf_tail",[(295,378,360,435)],[(322,406,24)]),
 ("scarf_wrap",[(152,338),(364,338),(356,414),(298,438),(186,422),(158,392)],(256,362),11,"neck",[(165,315,350,380)],[(256,368,20)]),
 ("head",[(98,106),(414,106),(414,352),(98,352)],(256,338),12,"head",[(215,325,300,385)],[(256,338,30)]),
 ("halo",[(138,38),(376,38),(376,140),(138,140)],(256,112),13,"halo",[],[]),
]

manifest={"character":"Elyra chibi chained-ribbon cape, S direction","status":"candidate only, not final/rig-ready",
 "master_canvas":[W,H],"ground_pivot":list(GROUND),"direction":"S (front); mirror for SW/W/NW from SE/E/NE when authored",
 "source":"chained-ribbon directions concept front figure; pack34 atlas was bell-cape source only",
 "parts":[]}
part_imgs={}
for idx,(name,poly,pivot,order,bone,bands,discs) in enumerate(PARTS,1):
    pm=poly_mask(poly)
    if name=="halo":  # annulus only, exclude hair top inside ring
        yy,xx=np.mgrid[0:H,0:W]
        outer=((xx-256)/116)**2+((yy-90)/50)**2<=1
        inner=((xx-256)/80)**2+((yy-95)/20)**2<=1
        pm=outer&~inner
        pm[38:78,238:276]=True  # diamond top
    if name=="head":
        pm=pm.copy(); pm[:112,:]=False
    mask=pm&alpha

    # colour gates remove neighbour slices
    R,G,B=rgb[:,:,0],rgb[:,:,1],rgb[:,:,2]
    purple=(B>80)&(B>R+18)
    cream=np.sqrt(((rgb-np.array([242,235,220]))**2).sum(2))<36
    if name in ("scarf_wrap","scarf_tail"):
        mask&=ndimage.binary_dilation(purple&pm,iterations=3)
    if name in ("cape_ribbon_left","cape_ribbon_right"):
        mask&=~cream; mask&=~((R>185)&(G>140)&(B>110))  # skin
    if name in ("leg_left","leg_right","glove_left","glove_right"):
        mask&=~cream; mask&=~purple
    if name=="halo":
        mask&=((mx:=rgb.max(2))<215)|((R>110)&(G>70)&(B<110))
    if name=="torso":
        gem=np.zeros((H,W),bool); gem[425:475,238:278]=True
        mask&=~(purple&~gem); mask&=~cream

    if name in ("scarf_wrap","scarf_tail","upper_arm_left","upper_arm_right"):
        mask&=~cream
    if name=="head":
        mask&=~purple
    if name in ("glove_left","glove_right"):
        mask&=~((R>185)&(G>140)&(B>110))
    if name in ("leg_left","leg_right"):
        mask&=~((R>198)&(G>175)&(B>145))
        mask[727:,:]=False
    if name=="cape_ribbon_left":
        mask[462:585,148:]=False
    if name=="cape_ribbon_right":
        mask[462:585,:368]=False
    if name=="halo":
        mask&=((mx:=rgb.max(2))<215)|((R>110)&(G>70)&(B<110))
    if name=="torso":
        mask=ndimage.binary_fill_holes(mask)
    img=np.zeros((H,W,4),dtype=np.uint8); img[mask]=rgba[mask]
    # painted-under bands: fill band area near existing part (dilated) with nearest colour
    for (x0,y0,x1,y1) in bands:
        band=np.zeros((H,W),bool); band[y0:y1,x0:x1]=True
        near=ndimage.binary_dilation(mask,iterations=16)
        img=nearest_fill(img,band&near)
    # rounded joint discs (painted-under pivot cover)
    for (cx,cy,r) in discs:
        yy,xx=np.mgrid[0:H,0:W]; disc=(xx-cx)**2+(yy-cy)**2<=r*r
        img=nearest_fill(img,disc)
    # remove neighbour slices: cape parts keep only dark/purple pixels outside torso zone is inherent in polygon
    ys,xs=np.where(img[:,:,3]>0)
    x0,x1,y0,y1=int(xs.min()),int(xs.max())+1,int(ys.min()),int(ys.max())+1
    part=Image.fromarray(img[y0:y1,x0:x1])
    fname=f"{idx:02d}_{name}.png"; part.save(os.path.join(OUT,"parts",fname))
    part_imgs[name]=(part,(x0,y0),pivot,order)
    manifest["parts"].append({"index":idx,"name":name,"file":f"parts/{fname}","bone":bone,
      "draw_order":order,"rect_master":[x0,y0,x1,y1],"pivot_master":list(pivot),
      "pivot_in_part":[pivot[0]-x0,pivot[1]-y0],"size":[x1-x0,y1-y0]})
json.dump(manifest,open(os.path.join(OUT,"manifest.json"),"w"),indent=2)

def composite(rots=None,bg=(24,26,34,255)):
    canvas=Image.new("RGBA",(W,H),bg)
    for name,(part,(x0,y0),pivot,order) in sorted(part_imgs.items(),key=lambda kv:kv[1][3]):
        p=part; px,py=x0,y0
        if rots and name in rots:
            ang=rots[name]
            # rotate around pivot: expand canvas trick
            big=Image.new("RGBA",(W,H),(0,0,0,0)); big.alpha_composite(p,(x0,y0))
            p=big.rotate(ang,center=pivot,resample=Image.BICUBIC); px,py=0,0
        canvas.alpha_composite(p,(px,py))
    return canvas

reassembled=composite(); reassembled.save(os.path.join(OUT,"elyra_s_reassembled.png"))
# rotation extremes: arms out/in, legs stride, cape flare
poses=[("arms_out_legs_stride",{"upper_arm_left":28,"glove_left":28,"upper_arm_right":-28,"glove_right":-28,"leg_left":16,"leg_right":-16,"cape_ribbon_left":10,"cape_ribbon_right":-10}),
       ("neutral",{}),
       ("arms_in_legs_cross",{"upper_arm_left":-18,"glove_left":-30,"upper_arm_right":18,"glove_right":30,"leg_left":-12,"leg_right":12,"cape_ribbon_left":-6,"cape_ribbon_right":6,"head":5,"halo":5})]
sheet=Image.new("RGBA",(W*3,H),(24,26,34,255)); d=ImageDraw.Draw(sheet)
for i,(label,rots) in enumerate(poses):
    sheet.alpha_composite(composite(rots),(i*W,0)); d.text((i*W+16,14),f"{i+1} {label}",fill=(255,255,255))
sheet.save(os.path.join(OUT,"rotation_extremes_numbered.png"))
# numbered parts contact
cols,cellw,cellh=5,300,360; rows=3
contact=Image.new("RGBA",(cols*cellw,rows*cellh),(32,34,44,255)); d=ImageDraw.Draw(contact)
for i,(name,poly,pivot,order,bone,bands,discs) in enumerate(PARTS):
    part,(x0,y0),pv,_=part_imgs[name]
    cx,cy=(i%cols)*cellw,(i//cols)*cellh
    thumb=part.copy(); thumb.thumbnail((cellw-30,cellh-60))
    contact.alpha_composite(thumb,(cx+(cellw-thumb.width)//2,cy+42))
    d.text((cx+12,cy+12),f"{i+1} {name}",fill=(255,220,120))
    # pivot dot approx in thumb
    sx=thumb.width/part.width; sy=thumb.height/part.height
    px=cx+(cellw-thumb.width)//2+(pv[0]-x0)*sx; py=cy+42+(pv[1]-y0)*sy
    d.ellipse([px-5,py-5,px+5,py+5],outline=(0,255,255),width=2)
contact.save(os.path.join(OUT,"contact_numbered_parts.png"))
# game size on field
field=Image.new("RGBA",(1280,720),(116,168,92,255)); d=ImageDraw.Draw(field)
for i,h in enumerate([140,150,170]):
    spr=reassembled.crop((90,36,422,748)); spr=spr.resize((int(spr.width*h/spr.height),h),Image.LANCZOS)
    x=220+i*360; field.alpha_composite(spr,(x-spr.width//2,560-h)); d.text((x-30,575),f"{h}px",fill=(255,255,255))
field.save(os.path.join(OUT,"game_size_140_150_170.png"))
print("done",len(PARTS),"parts")
