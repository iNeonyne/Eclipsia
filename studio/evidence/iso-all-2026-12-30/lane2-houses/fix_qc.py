#!/usr/bin/env python3
"""QC fix pass lane2: cleanup/proof/anchors ONLY. Art = image-gen raw/fix1 sheets + kept sprites."""
import os, json, shutil, random
from PIL import Image, ImageDraw, ImageEnhance
B=os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane2-houses")
S=os.path.join(B,"sprites"); V=os.path.join(S,"variant-pre-fix"); os.makedirs(V,exist_ok=True)
ELYRA=os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane4-people/elyra/idle/elyra_idle_SE.png")
RAW=os.path.join(B,"raw/fix1")
STONE=os.path.join(RAW,"media-generation-edit-task-producing-a-sprite-s-0-1be9aaff-aaab-40ab-98e7-012d34cd9c89.webp")
SLAB=os.path.join(RAW,"media-generation-edit-task-producing-a-sprite-s-0-ecef2d47-44d3-4452-83d0-8c9670725d36.webp")

def key(im):
    im=im.convert("RGBA"); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]; d=min(r,b)-g
            if r>150 and b>120 and g<140 and d>60: px[x,y]=(0,0,0,0)
            elif d>35: px[x,y]=(min(r,g+30),g,min(b,g+26),a)
    return im
def warm_black(im,thr=36):
    px=im.load(); n=0
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a and max(r,g,b)<thr:
                f=0.45+max(r,g,b)/(thr*2); px[x,y]=(int(79*f),int(41*f),int(19*f),a); n+=1
    return im,n
def finish(im,target_h=None,target_w=None,mute=0.88):
    im=im.crop(im.getchannel("A").point(lambda v:255 if v>24 else 0).getbbox())
    if target_h: im=im.resize((round(im.width*target_h/im.height),target_h),Image.LANCZOS)
    if target_w: im=im.resize((target_w,round(im.height*target_w/im.width)),Image.LANCZOS)
    rgb=ImageEnhance.Color(im.convert("RGB")).enhance(mute)
    rgb=ImageEnhance.Brightness(rgb).enhance(0.98)
    a=im.getchannel("A").point(lambda v:255 if v>110 else 0)
    return warm_black(Image.merge("RGBA",(*rgb.split(),a)))[0]
def night(im):
    rgb=im.convert("RGB"); px=rgb.load()
    for y in range(rgb.height):
        for x in range(rgb.width):
            r,g,b=px[x,y]
            px[x,y]=(min(255,int(r*1.3)),min(255,int(g*1.18)),int(b*0.8)) if r>135 and r>g+25 and g>b+10 \
                else (int(r*0.42),int(g*0.48),int(b*0.68+18))
    return warm_black(Image.merge("RGBA",(*rgb.split(),im.getchannel("A"))),thr=20)[0]
def save_variant(n):
    for suf in ("","_night"):
        p=os.path.join(S,n+suf+".png"); v=os.path.join(V,n+suf+".png")
        if os.path.exists(p) and not os.path.exists(v): shutil.copy(p,v)

# ---- new image-gen sprites ----
stone=Image.open(STONE); slab=Image.open(SLAB)
new={
 "two_storey_a":finish(key(stone.crop((0,0,stone.width//2,stone.height))),target_h=300),
 "two_storey_b":finish(key(stone.crop((stone.width//2,0,stone.width,stone.height))),target_h=300),
 "sanctuary":finish(key(slab.crop((0,0,slab.width//2,slab.height))),target_w=320),
 "resonance_gate":finish(key(slab.crop((slab.width//2,0,slab.width,slab.height))),target_w=320),
}
for n,im in new.items():
    save_variant(n); im.save(os.path.join(S,n+".png")); night(im).save(os.path.join(S,n+"_night.png"))
    print(n,im.size)
# near-black cleanup on ALL remaining day+night sprites (banner shrine 518px etc.)
for f in sorted(os.listdir(S)):
    if not f.endswith(".png"): continue
    n=f[:-4]
    if n.replace("_night","") in new: continue
    im=Image.open(os.path.join(S,f)).convert("RGBA")
    out,cnt=warm_black(im,thr=20 if f.endswith("_night.png") else 24)
    if cnt: save_variant(n.replace("_night","")); out.save(os.path.join(S,f)); print("warm-black",f,cnt)
for f in ["proof_day_1280x720.png","proof_night_1280x720.png"]:
    if os.path.exists(os.path.join(B,f)) and not os.path.exists(os.path.join(V,f)):
        shutil.copy(os.path.join(B,f),os.path.join(V,f))

# ---- anchors: per-sprite collision, gate through-paths ----
A=json.load(open(os.path.join(B,"anchors.json")))
def dia(rx,ry=None,cx=0,cy=0):
    ry=ry or rx//2
    return [[cx,cy],[cx+rx,cy-ry],[cx,cy-2*ry],[cx-rx,cy-ry]]  # south vertex first
for n,e in A.items():
    im=Image.open(os.path.join(S,n+".png")); e["size"]=list(im.size)
    e["anchor_bottom_vertex"]=[0.5,0.985]
    e["anchor_convention"]="anchor = footprint SOUTH corner (bottom vertex); collision_polygons_rel_anchor_px south vertex first, nothing south of anchor"
    rx=round(im.width*0.38)
    if n in ("ford_gate","resonance_gate"):
        # piers/pillars blocked, centre opening WALKABLE through-path
        e["collision_polygons_rel_anchor_px"]=[dia(round(rx*0.42),cx=-round(rx*0.62),cy=-round(rx*0.18)),
                                               dia(round(rx*0.42),cx=round(rx*0.62),cy=-round(rx*0.18))]
        e["collision"]="two pier/pillar diamonds blocked; centre opening + threshold WALKABLE through-path (S-N)"
        e["through_path"]="centre, width ~2 tiles, threshold tile walkable trigger"
    elif n=="sanctuary":
        e["collision_polygons_rel_anchor_px"]=[dia(round(rx*0.45),cy=-round(rx*0.30)),   # altar plinth
                                               dia(26,cx=-round(rx*0.78),cy=-round(rx*0.10)),  # W post footing
                                               dia(26,cx=round(rx*0.55),cy=-round(rx*0.42))]   # E post footing
        e["collision"]="altar plinth + post footings blocked; pavilion floor walkable around altar, threshold stones walkable"
        e["through_path"]="enter S between threshold stones, walk around altar"
    elif n=="banner_shrine":
        e["collision_polygons_rel_anchor_px"]=[dia(round(rx*0.55),cy=-round(rx*0.22)),dia(16,cx=round(rx*0.85),cy=-round(rx*0.05))]
        e["collision"]="shrine body + banner pole foot blocked; threshold stones walkable"
    else:
        e["collision_polygons_rel_anchor_px"]=[dia(rx)]
        e["collision"]="wall footprint diamond (roof overhang excluded); door threshold tile walkable trigger, walls blocked"
    e["occlusion_fade"]="fade roof/upper layer alpha 0.55 when Elyra behind footprint (roof-layer split owed at integration)"
    if n in ("two_storey_a","two_storey_b"):
        e["src"]="REGEN image-gen raw/fix1: stone ground floor + plaster upper; pre-fix sprites/variant-pre-fix/"
        e["role_note"]="stone ground floor distinct from cottage/inn at a glance"
    if n in ("sanctuary","resonance_gate"):
        e["src"]="REGEN image-gen raw/fix1 TRUE slab-cut: no ground diamond/platform/side walls; feet/threshold only; pre-fix variant kept"
        e["plot"]="E1 terrace flush, stands on terrain, no slab"
json.dump(A,open(os.path.join(B,"anchors.json"),"w"),indent=1)
print("anchors",len(A))

# ---- proof: Watabou-natural fragment, terraces, bent lane, Elyra AT DOOR ----
def spr(n,night_=False): return Image.open(os.path.join(S,n+("_night" if night_ else "")+".png")).convert("RGBA")
def elyra(c,x,y,night_=False,h=96):
    e=Image.open(ELYRA).convert("RGBA"); e=e.crop(e.getchannel("A").getbbox())
    e=e.resize((round(e.width*h/e.height),h),Image.NEAREST)
    if night_:
        rgb=e.convert("RGB"); px=rgb.load()
        for yy in range(rgb.height):
            for xx in range(rgb.width):
                r,g,b=px[xx,yy]; px[xx,yy]=(int(r*0.5),int(g*0.55),int(b*0.75+14))
        e=Image.merge("RGBA",(*rgb.split(),e.getchannel("A")))
    sh=Image.new("RGBA",c.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([x-18,y-6,x+18,y+6],fill=(63,38,22,120)); c.alpha_composite(sh)
    c.alpha_composite(e,(x-e.width//2,y-e.height))
def proof(night_=False):
    c=Image.new("RGBA",(1280,720),(52,68,42,255) if night_ else (102,126,70,255))
    ov=Image.new("RGBA",(1280,720),(0,0,0,0)); od=ImageDraw.Draw(ov)
    d=ImageDraw.Draw(c); rnd=random.Random(11)
    for _ in range(700):
        x,y,r=rnd.randrange(1280),rnd.randrange(720),rnd.randrange(8,44)
        col=rnd.choice([(94,118,64),(110,134,76),(88,110,58)])
        if night_: col=tuple(int(v*0.55) for v in col)
        od.ellipse([x-r,y-r//3,x+r,y+r//3],fill=col+(34,))
    c.alpha_composite(ov); d=ImageDraw.Draw(c)
    # ford water west
    d.polygon([(0,300),(150,380),(120,720),(0,720)],fill=(52,84,104,255) if night_ else (84,124,140,255))
    for _ in range(60):
        x,y=rnd.randrange(0,130),rnd.randrange(340,710); d.line([(x,y),(x+18,y)],fill=(190,215,225),width=2)
    # E1 terrace (raised, NE): top + retaining front walls + steps
    top=[(700,120),(1180,60),(1260,300),(820,380)]
    d.polygon([(x,y+34) for x,y in top[2:]]+[(820,414),(1260,334)],fill=(86,78,70,255) if not night_ else (52,50,48,255))
    d.polygon(top,fill=(112,132,76,255) if not night_ else (60,74,48,255))
    d.line([top[3],top[2]],fill=(70,60,50,255),width=5)
    for i in range(4):  # terrace steps down to lane
        d.rectangle([760+i*6,368+i*9,830+i*6,378+i*9],fill=(128,120,108,255) if not night_ else (76,74,70,255))
    # bent lane ford -> market green -> terrace steps
    lane=[(90,470),(330,520),(560,470),(790,420),(1010,450)]
    d.line(lane,fill=(94,76,52,255) if not night_ else (56,46,34,255),width=74,joint="curve")
    d.line(lane,fill=(116,94,64,255) if not night_ else (68,56,40,255),width=54,joint="curve")
    d.line([(560,470),(600,600),(520,700)],fill=(116,94,64,255) if not night_ else (68,56,40,255),width=44,joint="curve")
    # door paths
    for p in [[(300,470),(330,520)],[(520,430),(560,470)],[(430,620),(520,660)]]:
        d.line(p,fill=(126,104,72),width=20)
    items=[("ford_gate",185,520,0.62),("cottage_a",330,500,0.72),("two_storey_a",545,455,0.72),
           ("inn_a",700,600,0.72),("smithy_a",960,610,0.68),("banner_shrine",1150,600,0.62),
           ("sanctuary",905,330,0.66),("resonance_gate",1140,320,0.66),("two_storey_b",430,690,0.6)]
    for n,x,y,sc in sorted(items,key=lambda t:t[2]):
        im=spr(n,night_); im=im.resize((round(im.width*sc),round(im.height*sc)),Image.LANCZOS)
        sh=Image.new("RGBA",(1280,720),(0,0,0,0)); ImageDraw.Draw(sh).ellipse([x-im.width//3,y-10,x+im.width//3,y+8],fill=(63,38,22,100)); c.alpha_composite(sh); d=ImageDraw.Draw(c)
        c.alpha_composite(im,(x-im.width//2,y-im.height))
        d.text((x-40,y+6),n,fill=(255,246,220))
    elyra(c,392,512,night_)   # at cottage_a door (SE face)
    elyra(c,790,612,night_)   # at inn door
    elyra(c,1140,330,night_)  # in resonance gate through-path
    if night_:
        ov=Image.new("RGBA",(1280,720),(0,0,0,0)); od=ImageDraw.Draw(ov)
        for x,y in [(392,470),(790,560),(905,250),(1140,240),(185,430)]:
            for r in range(95,0,-6): od.ellipse([x-r,y-r//2,x+r,y+r//2],fill=(255,190,95,6))
        c.alpha_composite(ov); d=ImageDraw.Draw(c)
    d.text((18,14),f"LANE2 HOUSES {'NIGHT' if night_ else 'DAY'} candidate - Briarford fragment, E1 terrace, Elyra at doors/gate",
           fill=(255,246,220))
    c.convert("RGB").save(os.path.join(B,f"proof_{'night' if night_ else 'day'}_1280x720.png"))
proof(False); proof(True); print("proofs done")
