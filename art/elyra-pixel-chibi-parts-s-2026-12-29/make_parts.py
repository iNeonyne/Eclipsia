#!/usr/bin/env python3
"""Elyra pixel-chibi canon S 13 rig parts candidate.
Canon ref: workspace/user/files/1000536793_35_sc5o.png (user override 2026-12-29):
cape panels black with purple flame lining (NOT chained ribbon), purple scarf,
thin gold halo purple diamond, arms visible, one waist gem.
Method: dark-bg flood key, polygon cuts 512x768 master, painted-under bands +
rounded joint discs nearest-colour fill, pivots+manifest. Candidate only."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
OUT=os.path.dirname(os.path.abspath(__file__))
SRC="/home/hatch/workspace/user/files/1000536793_35_sc5o.png"
W,H=512,768; GROUND=(256,744)
src=Image.open(SRC).convert("RGB")
crop=src.crop((8,138,268,992))  # S front figure, label excluded
scale=700/crop.height; nw=int(crop.width*scale)
fig=crop.resize((nw,700),Image.LANCZOS)
master=Image.new("RGB",(W,H),(24,21,34)); ox=(W-nw)//2
master.paste(fig,(ox,GROUND[1]-700))
rgb=np.asarray(master).astype(np.int16)
def _pm(points):
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).polygon(points,fill=255); return np.asarray(m)>0
yy,xx=np.mgrid[0:H,0:W]
head_sil=_pm([(256,102),(320,120),(345,190),(338,275),(310,298),(285,278),(256,292),(227,278),(202,298),(174,275),(167,190),(192,120)])
body_sil=_pm([(205,315),(310,315),(340,470),(355,652),(320,662),(305,560),(300,706),(262,706),(256,600),(250,706),(215,706),(208,560),(195,662),(160,652),(175,470)])
halo_sil=(((xx-256)/82)**2+((yy-104)/26)**2<=1)&~(((xx-256)/67)**2+((yy-106)/15)**2<=1)
alpha=head_sil|body_sil|halo_sil
alpha[706:,:]=False
rgba=np.dstack([np.asarray(master),(alpha*255).astype(np.uint8)])
Image.fromarray(rgba).save(os.path.join(OUT,"elyra_s_anchor_keyed.png"))
def poly_mask(points):
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).polygon(points,fill=255); return np.asarray(m)>0
def nearest_fill(img,mask):
    opaque=img[:,:,3]>0
    if not opaque.any(): return img
    _,inds=ndimage.distance_transform_edt(~opaque,return_indices=True)
    out=img.copy(); ys,xs=np.where(mask&~opaque)
    out[ys,xs,:3]=img[inds[0][ys,xs],inds[1][ys,xs],:3]; out[ys,xs,3]=255
    return out
# name, polygon, pivot, order, bone, under_bands, discs
PARTS=[
 ("cape_panel_left",[(208,335),(230,365),(220,520),(208,660),(160,650),(172,490),(186,390)],(212,348),1,"cape_l",[(185,318,235,385),(160,400,220,500)],[(212,348,20)]),
 ("cape_panel_right",[(306,335),(328,390),(342,490),(354,650),(306,660),(294,520),(286,365)],(300,348),2,"cape_r",[(280,318,330,385),(295,400,352,500)],[(300,348,20)]),
 ("leg_left",[(212,448),(257,448),(257,706),(214,706)],(231,468),3,"upleg_l",[(208,420,254,490)],[(231,468,24)]),
 ("leg_right",[(255,448),(302,448),(300,706),(255,706)],(281,468),4,"upleg_r",[(258,420,306,490)],[(281,468,24)]),
 ("torso",[(214,318),(300,318),(302,440),(286,472),(256,482),(226,472),(212,440)],(256,440),5,"spine",[(212,292,302,350)],[(256,440,28)]),
 ("centre_panel",[(224,400),(290,400),(282,498),(256,550),(230,498)],(256,415),6,"centre_panel",[(228,378,286,435)],[(256,415,22)]),
 ("upper_arm_left",[(192,322),(230,330),(218,412),(184,405)],(212,338),7,"arm_l",[(192,305,226,360)],[(212,338,17),(206,404,15)]),
 ("upper_arm_right",[(284,330),(322,322),(330,405),(296,412)],(302,338),8,"arm_r",[(288,305,322,360)],[(302,338,17),(308,404,15)]),
 ("glove_left",[(176,396),(220,400),(214,492),(180,488)],(206,408),9,"forearm_l",[(182,378,218,432)],[(206,408,17)]),
 ("glove_right",[(294,400),(338,396),(334,488),(300,492)],(308,408),10,"forearm_r",[(296,378,332,432)],[(308,408,17)]),
 ("scarf_wrap",[(198,278),(316,278),(312,332),(256,344),(202,332)],(256,292),11,"neck",[(210,262,304,308)],[(256,292,22)]),
 ("head",[(162,96),(352,96),(352,298),(162,298)],(256,286),12,"head",[(228,272,286,322)],[(256,286,20)]),
 ("halo",[(178,40),(336,40),(336,112),(178,112)],(256,96),13,"halo",[],[]),
]
manifest={"character":"Elyra pixel chibi canon S","status":"candidate only, not final/rig-ready",
 "master_canvas":[W,H],"ground_pivot":list(GROUND),"direction":"S front canon; SE/E/NE/N in ref sheet for other directions, mirror SW/W/NW",
 "canon":"cape panels purple flame lining, purple scarf wrap, thin gold halo purple diamond, arms visible bare upper+gloves, one waist gem, centre panel",
 "source":"workspace/user/files/1000536793_35_sc5o.png figure 1 S front","parts":[]}
part_imgs={}
for idx,(name,poly,pivot,order,bone,bands,discs) in enumerate(PARTS,1):
    pm=poly_mask(poly)
    if name=="halo":
        yy,xx=np.mgrid[0:H,0:W]
        pm=(((xx-259)/80)**2+((yy-104)/26)**2<=1)&~(((xx-259)/68)**2+((yy-106)/15)**2<=1)
        pm[64:102,246:272]=True
    if name=="head": pm[:118,:]=False
    mask=pm&alpha
    R,G,B=rgb[:,:,0],rgb[:,:,1],rgb[:,:,2]
    purple=(B>70)&(B>R+15)
    skin=(R>185)&(G>135)&(B>105)
    if name=="scarf_wrap": mask&=ndimage.binary_dilation(purple&pm,iterations=3); mask&=~((R>175)&(G>175)&(B>175))
    if name in ("cape_panel_left","cape_panel_right"): mask&=~skin
    if name in ("glove_left","glove_right","leg_left","leg_right"): mask&=~purple
    if name=="torso":
        gem=np.zeros((H,W),bool); gem[388:425,240:274]=True
        mask&=~(purple&~gem)
    if name=="head": mask&=~purple

    exact_bg=np.sqrt(((rgb-np.array([24,21,34]))**2).sum(2))<13
    if name in ("halo","head","scarf_wrap","upper_arm_left","upper_arm_right"): mask&=~exact_bg
    if name in ("torso","centre_panel","glove_left","glove_right"): mask&=~skin
    img=np.zeros((H,W,4),dtype=np.uint8); img[mask]=rgba[mask]
    for (x0,y0,x1,y1) in bands:
        band=np.zeros((H,W),bool); band[y0:y1,x0:x1]=True
        img=nearest_fill(img,band&ndimage.binary_dilation(mask,iterations=14))
    for (cx,cy,r) in discs:
        yy,xx=np.mgrid[0:H,0:W]
        img=nearest_fill(img,(xx-cx)**2+(yy-cy)**2<=r*r)
    ys,xs=np.where(img[:,:,3]>0)
    x0,x1,y0,y1=int(xs.min()),int(xs.max())+1,int(ys.min()),int(ys.max())+1
    part=Image.fromarray(img[y0:y1,x0:x1])
    fname=f"{idx:02d}_{name}.png"; part.save(os.path.join(OUT,"parts",fname))
    part_imgs[name]=(part,(x0,y0),pivot,order)
    manifest["parts"].append({"index":idx,"name":name,"file":f"parts/{fname}","bone":bone,"draw_order":order,
      "rect_master":[x0,y0,x1,y1],"pivot_master":list(pivot),"pivot_in_part":[pivot[0]-x0,pivot[1]-y0],"size":[x1-x0,y1-y0]})
json.dump(manifest,open(os.path.join(OUT,"manifest.json"),"w"),indent=2)
def composite(rots=None,bg=(24,26,34,255)):
    canvas=Image.new("RGBA",(W,H),bg)
    for name,(part,(x0,y0),pivot,order) in sorted(part_imgs.items(),key=lambda kv:kv[1][3]):
        if rots and name in rots:
            big=Image.new("RGBA",(W,H),(0,0,0,0)); big.alpha_composite(part,(x0,y0))
            canvas.alpha_composite(big.rotate(rots[name],center=pivot,resample=Image.BICUBIC),(0,0))
        else: canvas.alpha_composite(part,(x0,y0))
    return canvas
reassembled=composite(); reassembled.save(os.path.join(OUT,"elyra_s_reassembled.png"))
poses=[("arms_out_legs_stride",{"upper_arm_left":26,"glove_left":26,"upper_arm_right":-26,"glove_right":-26,"leg_left":14,"leg_right":-14,"cape_panel_left":9,"cape_panel_right":-9}),
 ("neutral",{}),
 ("arms_in_legs_cross",{"upper_arm_left":-16,"glove_left":-28,"upper_arm_right":16,"glove_right":28,"leg_left":-11,"leg_right":11,"cape_panel_left":-6,"cape_panel_right":6,"head":5,"halo":5})]
sheet=Image.new("RGBA",(W*3,H),(24,26,34,255)); d=ImageDraw.Draw(sheet)
for i,(label,rots) in enumerate(poses):
    sheet.alpha_composite(composite(rots),(i*W,0)); d.text((i*W+16,14),f"{i+1} {label}",fill=(255,255,255))
sheet.save(os.path.join(OUT,"rotation_extremes_numbered.png"))
cols,cellw,cellh=5,300,360
contact=Image.new("RGBA",(cols*cellw,3*cellh),(32,34,44,255)); d=ImageDraw.Draw(contact)
for i,(name,poly,pivot,order,bone,bands,discs) in enumerate(PARTS):
    part,(x0,y0),pv,_=part_imgs[name]; cx,cy=(i%cols)*cellw,(i//cols)*cellh
    thumb=part.copy(); thumb.thumbnail((cellw-30,cellh-60))
    contact.alpha_composite(thumb,(cx+(cellw-thumb.width)//2,cy+42))
    d.text((cx+12,cy+12),f"{i+1} {name}",fill=(255,220,120))
    px=cx+(cellw-thumb.width)//2+(pv[0]-x0)*thumb.width/part.width
    py=cy+42+(pv[1]-y0)*thumb.height/part.height
    d.ellipse([px-5,py-5,px+5,py+5],outline=(0,255,255),width=2)
contact.save(os.path.join(OUT,"contact_numbered_parts.png"))
field=Image.new("RGBA",(1280,720),(116,168,92,255)); d=ImageDraw.Draw(field)
for i,h in enumerate([140,150,170]):
    spr=reassembled.crop((150,36,362,748)); spr=spr.resize((int(spr.width*h/spr.height),h),Image.LANCZOS)
    x=220+i*360; field.alpha_composite(spr,(x-spr.width//2,560-h)); d.text((x-30,575),f"{h}px",fill=(255,255,255))
field.save(os.path.join(OUT,"game_size_140_150_170.png"))
print("done",len(PARTS))
