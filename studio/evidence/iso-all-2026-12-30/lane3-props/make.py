#!/usr/bin/env python3
"""Lane3 cleanup/proof only: key magenta, split, mute, resize, anchors, proofs. Art is image-gen raw/ + kept v4 sprites."""
import os, json, math
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
B=os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane3-props")
S=os.path.join(B,"sprites"); os.makedirs(S,exist_ok=True)
raw=sorted(f for f in os.listdir(os.path.join(B,"raw")) if f.endswith(".webp"))
# identify by size: 1536x1152 = missing(12), 1536x1024 = noslab(8)
sheets={}
for f in raw:
    im=Image.open(os.path.join(B,"raw",f)); sheets[im.size]=os.path.join(B,"raw",f)
print(sheets)

def key(im):
    im=im.convert("RGBA"); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if r>170 and b>140 and g<130 and r-g>80 and b-g>60:  # magenta + fringe
                px[x,y]=(0,0,0,0)
            elif r-g>45 and b-g>35:  # despill magenta fringe on edges
                m=(r+b)//2; px[x,y]=(min(r,g+35),g,min(b,g+30),a)
    return im

def cell(im,c,r,cols,rows):
    w,h=im.width//cols,im.height//rows
    cim=key(im.crop((c*w,r*h,(c+1)*w,(r+1)*h)))
    # cleanup: drop stray fragments from neighbouring cells, keep components >=2% of largest
    import numpy as np
    from scipy import ndimage
    a=np.array(cim.getchannel("A"))>10
    lab,n=ndimage.label(a)
    if n>1:
        sizes=ndimage.sum(a,lab,range(1,n+1)); big=int(sizes.argmax())+1
        ys,xs=np.where(lab==big); pad=round(0.08*max(xs.max()-xs.min(),ys.max()-ys.min()))
        keep=np.zeros_like(a)
        for i in range(1,n+1):
            yy,xx=np.where(lab==i)
            if xx.min()<=xs.max()+pad and xx.max()>=xs.min()-pad and yy.min()<=ys.max()+pad and yy.max()>=ys.min()-pad:
                keep[lab==i]=True
        arr=np.array(cim); arr[~keep]=0; cim=Image.fromarray(arr)
    bb=cim.getchannel("A").getbbox(); return cim.crop(bb)

def finish(im,target_h=None,target_w=None,mute=0.80):
    if target_w: im=im.resize((target_w,round(im.height*target_w/im.width)),Image.LANCZOS)
    elif target_h: im=im.resize((round(im.width*target_h/im.height),target_h),Image.LANCZOS)
    rgb=im.convert("RGB"); rgb=ImageEnhance.Color(rgb).enhance(mute)
    rgb=ImageEnhance.Brightness(rgb).enhance(0.96)
    out=rgb.convert("RGBA"); out.putalpha(im.getchannel("A").point(lambda a:255 if a>110 else 0))
    bb=out.getchannel("A").getbbox(); return out.crop(bb) if bb else out

NEW=[ # name,col,row,footprint,kw,role,collision_kind,light_frac(optional)
 ("market_pots",0,0,(1,1),{"target_w":46},"market-clutter","diamond",None),
 ("market_rug_produce",1,0,(2,1),{"target_w":72},"market-clutter","flat_decal_walkable",None),
 ("market_stall_small",2,0,(2,2),{"target_w":62},"stall","diamond",None),
 ("market_hay_cart",3,0,(2,1),{"target_w":66},"market-clutter","diamond",None),
 ("corruption_crystal",0,1,(1,1),{"target_w":50},"corruption","diamond",(0.5,0.35)),
 ("corruption_crater",1,1,(2,2),{"target_w":128},"corruption","flat_decal_walkable",(0.5,0.5)),
 ("corruption_dead_tree",2,1,(2,2),{"target_h":96},"trees/corruption","trunk_circle",(0.5,0.55)),
 ("corruption_thorn_bush",3,1,(1,1),{"target_w":52},"bushes/corruption","diamond",None),
 ("rocks_mossy",0,2,(1,1),{"target_w":56},"rocks","diamond",None),
 ("sanctuary_altar",1,2,(2,2),{"target_w":60},"sanctuary","diamond",(0.5,0.42)),
 ("sanctuary_broken_pillar",2,2,(2,1),{"target_w":60},"sanctuary","diamond",None),
 ("crystal_blue_mushroom",3,2,(1,1),{"target_w":46},"crystal","diamond",(0.5,0.4)),
]
NOSLAB=[ # name,col,row,footprint,target_h,role,collision
 ("tree_large_noslab",0,0,(2,2),110,"trees","trunk_circle"),
 ("tree_orchard_noslab",1,0,(2,2),92,"trees","trunk_circle"),
 ("bush_noslab",2,0,(1,1),34,"bushes","diamond"),
 ("bush_flower_noslab",3,0,(1,1),36,"bushes","diamond"),
 ("stall_noslab",0,1,(2,2),80,"stall","diamond"),
 ("well_noslab",1,1,(2,2),76,"well","diamond"),
 ("grave_noslab",2,1,(1,1),44,"graves","diamond"),
 ("sacks_basket_noslab",3,1,(1,1),40,"market-clutter","diamond"),
]
meta={}
im12=Image.open(sheets[(1536,1152)]); im8=Image.open(sheets[(1536,1024)])
for name,c,r,fp,kw,role,col,light in NEW:
    sp=finish(cell(im12,c,r,4,3),**kw); sp.save(os.path.join(S,name+".png"))
    meta[name]=(fp,role,col,light,"new image-gen 2026-12-30 sheet1")
# single-tree redo (sheet cell cropped canopy)
_t=finish(cell(Image.open(sheets[(1024,1024)]),0,0,1,1),target_w=86); _t.save(os.path.join(S,"tree_large_noslab.png"))
for name,c,r,fp,th,role,col in NOSLAB:
    if name=="tree_large_noslab":
        meta[name]=(fp,role,col,None,"new image-gen single-tree noslab redo"); continue
    sp=cell(im8,c,r,4,2)
    if name=="grave_noslab":  # slab-blend cleanup: trim baked grass diamond at foot
        sp=sp.crop((0,0,sp.width,round(sp.height*0.88)))
    sp=finish(sp,target_h=th); sp.save(os.path.join(S,name+".png"))
    meta[name]=(fp,role,col,None,"new image-gen noslab sheet2; replaces baked-slab v4 in-situ")

# kept v4 (copied before run): role/collision/light
V4={"stall":((2,2),"stall","diamond",None),"grave_round":((1,1),"graves","diamond",None),
"grave_broken":((1,1),"graves","diamond",None),"tree_large":((2,2),"trees","trunk_circle",None),
"tree_orchard":((2,2),"trees","trunk_circle",None),"bush":((1,1),"bushes","diamond",None),
"bush_flower":((1,1),"bushes","diamond",None),"fence_ne":((1,1),"fences","fence_edge_ne",None),
"fence_nw":((1,1),"fences","fence_edge_nw",None),"fence_corner":((2,1),"fences","fence_corner_edges",None),
"barrels":((1,1),"barrels/crates","diamond",None),"crates":((1,1),"barrels/crates","diamond",None),
"well":((2,2),"well","diamond",None),"signpost":((1,1),"signposts","post_circle",None),
"lantern":((1,1),"lantern-posts","post_circle",(0.5,0.27)),
"sacks_basket":((1,1),"market-clutter","diamond",None),"woodpile":((1,1),"market-clutter","diamond",None)}
for k,v in V4.items(): meta[k]=(v[0],v[1],v[2],v[3],"kept iso-props-v4-iso-audit (QC78 per lane brief)")

def collision(kind,fp):
    # polygon in native px relative to anchor (bottom-centre of footprint diamond centre at anchor)
    fx,fy=fp; hw,hh=32*fx,16*fy  # half diamond approx for square fp; elongated noted
    if kind=="diamond": return [[0,-hh],[hw,0],[0,hh],[-hw,0]]
    if kind=="flat_decal_walkable": return []  # walkable decal, no collision
    if kind=="trunk_circle": return [[0,-7],[9,0],[0,7],[-9,0]]
    if kind=="post_circle": return [[0,-5],[7,0],[0,5],[-7,0]]
    if kind=="fence_edge_ne": return [[-32,-16],[-26,-19],[32,13],[26,16]]  # thin strip along NE edge, gate gap = omit tile
    if kind=="fence_edge_nw": return [[32,-16],[26,-19],[-32,13],[-26,16]]
    if kind=="fence_corner_edges": return [[-32,0],[-26,-3],[0,-16],[26,-3],[32,0],[26,3],[0,10],[-26,3]]
    return [[0,-hh],[hw,0],[0,hh],[-hw,0]]

anchors={}
for name,(fp,role,col,light,src) in sorted(meta.items()):
    im=Image.open(os.path.join(S,name+".png"))
    e={"file":f"sprites/{name}.png","role":role,"source":src,"size":list(im.size),
       "anchor":[im.width//2,im.height-2],"footprint_tiles":list(fp),
       "footprint_diamond_native_px":[64*fp[0],32*fp[1]] if fp[0]==fp[1] else [32*(fp[0]+fp[1]),16*(fp[0]+fp[1])],
       "ysort":"anchor_y+elev*32 (sort by footprint south corner, not sprite top)",
       "collision_kind":col,"collision_polygon_rel_anchor_native_px":collision(col,fp),
       "faces":"SE lit / SW darker, outline #4F2913 target, Cainos muted",
       "occlusion":"Elyra-never-disappears: if Elyra anchor is NW/behind and overlaps sprite, fade this prop to alpha 0.55 (canopy/roof layer) or draw Elyra outline ghost; collision unchanged",
       "day_night":"day as-is; night grade + warm pool only at light_anchor if present"}
    if light: e["light_anchor"]=[round(im.width*light[0]),round(im.height*light[1])]
    anchors[name]=e
json.dump(anchors,open(os.path.join(B,"anchors.json"),"w"),indent=1)
print(len(anchors),"sprites")

# ---- proof 1280x720 day/night, display 2x, tile 128x64 ----
W,H=1280,720
def ground(night=False):
    im=Image.new("RGBA",(W,H),(38,52,66,255) if night else (106,124,62,255)); d=ImageDraw.Draw(im,"RGBA")
    for row in range(-2,14):
        for col in range(-2,14):
            cx=(col-row)*64+640; cy=(col+row)*32+40
            # varied terrain patches to prove slab blend: grass/dirt/stone/corrupt zones
            if cx>740 and cy>470: base=(52,46,58) if not night else (30,28,40)      # corruption zone
            elif cx<430 and cy<330: base=(128,108,74) if not night else (70,60,48) # dirt market
            elif cx>980 and cy<360: base=(118,118,110) if not night else (62,66,74) # stone sanctuary
            else: base=((112,130,66) if (col+row)%2 else (104,122,60)) if not night else ((52,66,52) if (col+row)%2 else (48,60,48))
            d.polygon([(cx,cy-32),(cx+64,cy),(cx,cy+32),(cx-64,cy)],fill=base+(255,),outline=(0,0,0,28))
    return im
# layout: (name,x,y) anchor at display px; noslab versions used to prove blend
LAY=[("tree_large_noslab",170,250),("tree_orchard_noslab",330,215),("bush_noslab",455,255),("bush_flower_noslab",535,235),
("stall_noslab",700,250),("well_noslab",880,270),("lantern",1010,300),("signpost",590,360),
("fence_ne",180,400),("fence_nw",300,400),("fence_corner",420,420),("crates",760,420),("barrels",850,430),
("sacks_basket_noslab",960,440),("market_pots",650,450),("market_rug_produce",540,500),("market_hay_cart",700,540),
("grave_noslab",250,560),("grave_broken",360,575),("woodpile",150,500),
("rocks_mossy",1050,180),("sanctuary_altar",1120,300),("sanctuary_broken_pillar",1030,430),("crystal_blue_mushroom",1140,500),
("corruption_crater",980,620),("corruption_crystal",860,600),("corruption_dead_tree",1080,640),("corruption_thorn_bush",760,640),
("market_stall_small",470,150)]
elyra_p=os.path.expanduser("~/workspace/your_files/iso-people-mobs-qcfix/elyra_v3/elyra_keyframe_SE.png")
def proof(night,path):
    im=ground(night); d=ImageDraw.Draw(im,"RGBA")
    items=sorted(LAY,key=lambda t:t[2])
    # Elyra in front of stall/tree line, and marker behind tree (occlusion note via faded tree copy handled in README)
    for name,x,y in items:
        sp=Image.open(os.path.join(S,name+".png")).convert("RGBA")
        sp2=sp.resize((sp.width*2,sp.height*2),Image.NEAREST)
        if night:
            rgb=ImageEnhance.Brightness(sp2.convert("RGB")).enhance(0.62)
            rgb=ImageEnhance.Color(rgb).enhance(0.8); sp2=rgb.convert("RGBA"); sp2.putalpha(sp.resize((sp.width*2,sp.height*2),Image.NEAREST).getchannel("A"))
        d.ellipse([x-sp.width*0.7,y-8,x+sp.width*0.7,y+8],fill=(40,30,20,38))
        im.alpha_composite(sp2,(x-sp2.width//2,y-sp2.height+4))
        if night and "light_anchor" in anchors[name]:
            lx,ly=anchors[name]["light_anchor"]; lx,ly=x-sp2.width//2+lx*2,y-sp2.height+4+ly*2
            glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
            col=(255,180,90,90) if name in("lantern","sanctuary_altar") else (170,110,255,80)
            gd.ellipse([lx-90,ly-45,lx+90,ly+45],fill=col); im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(28)))
    if os.path.exists(elyra_p):
        e=Image.open(elyra_p).convert("RGBA"); e=e.crop(e.getchannel("A").getbbox())
        e=e.resize((e.width*2,e.height*2),Image.NEAREST)
        if night:
            rgb=ImageEnhance.Brightness(e.convert("RGB")).enhance(0.8); a=e.getchannel("A"); e=rgb.convert("RGBA"); e.putalpha(a)
        im.alpha_composite(e,(620-e.width//2,470-e.height))  # centre, in front of signpost/stall line
    im.convert("RGB").save(path); print(path)
proof(False,os.path.join(B,"proof_day_1280x720.png"))
proof(True,os.path.join(B,"proof_night_1280x720.png"))
