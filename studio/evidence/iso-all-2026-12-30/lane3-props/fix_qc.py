#!/usr/bin/env python3
"""QC fix pass lane3: cleanup/proof/anchors ONLY. Art = image-gen raw/fix1 sheet + kept sprites."""
import os, json, shutil, math, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
B=os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane3-props")
S=os.path.join(B,"sprites"); V=os.path.join(S,"variant-pre-fix"); os.makedirs(V,exist_ok=True)
SHEET=os.path.join(B,"raw/fix1/media-generation-pixel-art-sprite-sheet-exactly-0-baa6379d-756b-4359-a8f4-e04059183b6a.webp")
ELYRA=os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane4-people/elyra/idle/elyra_idle_SE.png")

def key(im, feather=False):
    im=im.convert("RGBA"); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            d=min(r,b)-g  # magenta-ness
            if feather:  # crater: alpha falls off with magenta blend, decontaminate
                al=max(0,min(255,int(255-(d-10)*4))) if d>10 else 255
                px[x,y]=(r,g,b,al)
            elif r>150 and b>120 and g<140 and d>60:
                px[x,y]=(0,0,0,0)
            elif d>35:  # despill fringe
                px[x,y]=(min(r,g+30),g,min(b,g+26),a)
    return im

def warm_black(im):
    px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a and max(r,g,b)<36:
                f=0.45+max(r,g,b)/72
                px[x,y]=(int(79*f),int(41*f),int(19*f),a)
    return im

def finish(im,target_h=None,target_w=None,mute=0.86,feather=False):
    bb=im.getchannel("A").point(lambda v:255 if v>24 else 0).getbbox()
    im=im.crop(bb)
    if target_h: im=im.resize((round(im.width*target_h/im.height),target_h),Image.LANCZOS)
    if target_w: im=im.resize((target_w,round(im.height*target_w/im.width)),Image.LANCZOS)
    rgb=ImageEnhance.Color(im.convert("RGB")).enhance(mute)
    a=im.getchannel("A") if feather else im.getchannel("A").point(lambda v:255 if v>110 else 0)
    return warm_black(Image.merge("RGBA",(*rgb.split(),a)))

# ---- split image-gen sheet 4x2 ----
sheet=Image.open(SHEET); cw,ch=sheet.width//4,sheet.height//2
cells=[key(sheet.crop(((i%4)*cw,(i//4)*ch,(i%4+1)*cw,(i//4+1)*ch)),feather=(i==5)) for i in range(8)]
new={
 "grave_round":finish(cells[0],target_h=46),
 "grave_broken":finish(cells[1],target_h=48),
 "grave_noslab":finish(cells[2],target_h=46),
 "corruption_dead_tree":finish(cells[3],target_h=96),
 "bench":finish(cells[4],target_w=64),
 "corruption_crater":finish(cells[5],target_w=112,mute=0.78,feather=True),
 "corruption_crystal":finish(cells[6],target_h=44),
 "crystal_blue_mushroom":finish(cells[7],target_h=45),
}
# broken grave: trim baked dirt diamond foot (bottom slab rows), keep stone foot
g=new["grave_broken"]; g=g.crop((0,0,g.width,round(g.height*0.86)))
bb=g.getchannel("A").getbbox(); new["grave_broken"]=g.crop(bb)
for n,im in new.items():
    old=os.path.join(S,n+".png")
    if os.path.exists(old) and not os.path.exists(os.path.join(V,n+".png")): shutil.copy(old,os.path.join(V,n+".png"))
    im.save(old); print(n,im.size)
for f in ["proof_day_1280x720.png","proof_night_1280x720.png"]:
    if os.path.exists(os.path.join(B,f)) and not os.path.exists(os.path.join(V,f)): shutil.copy(os.path.join(B,f),os.path.join(V,f))

# ---- anchors: ONE convention ----
# anchor = footprint SOUTH corner = bottom-centre of visual base. Y-sort there (+elev*32).
# Collision diamond: south vertex AT anchor (0,0), east (rx,-rx/2), north (0,-rx), west (-rx,-rx/2).
# rx = visual base half-width (shrunk from old whole-tile/2x2), never wider than sprite.
A=json.load(open(os.path.join(B,"anchors.json")))
RX={"barrels":15,"crates":12,"bush":17,"bush_noslab":17,"bush_flower":17,"bush_flower_noslab":16,
 "grave_round":15,"grave_broken":16,"grave_noslab":15,"market_pots":17,"sacks_basket":20,"sacks_basket_noslab":19,
 "woodpile":20,"rocks_mossy":22,"corruption_thorn_bush":20,"corruption_crystal":18,"crystal_blue_mushroom":17,
 "bench":26,"stall":30,"stall_noslab":29,"market_stall_small":27,"well":26,"well_noslab":23,
 "sanctuary_altar":24,"sanctuary_broken_pillar":20,"market_hay_cart":30,"signpost":7,"lantern":7,
 "tree_large":9,"tree_large_noslab":9,"tree_orchard":9,"tree_orchard_noslab":9,"corruption_dead_tree":10}
TALL={"stall","stall_noslab","market_stall_small","well","well_noslab","tree_large","tree_large_noslab",
 "tree_orchard","tree_orchard_noslab","corruption_dead_tree","lantern","signpost","sanctuary_broken_pillar","market_hay_cart"}
def dia(rx): return [[0,0],[rx,-rx//2],[0,-rx],[-rx,-rx//2]]
def strip(p,q,w=3):  # thin polygon along segment p->q (fence line), half-width w perpendicular-ish
    dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy); nx,ny=-dy/L*w,dx/L*w
    return [[round(p[0]+nx),round(p[1]+ny)],[round(q[0]+nx),round(q[1]+ny)],
            [round(q[0]-nx),round(q[1]-ny)],[round(p[0]-nx),round(p[1]-ny)]]
for n in list(A)+["bench"]:
    im=Image.open(os.path.join(S,n+".png"))
    e=A.get(n,{"file":f"sprites/{n}.png","role":"market-clutter","source":"NEW image-gen raw/fix1 (bench was missing)",
               "footprint_tiles":[2,1],"faces":"SE lit / SW darker, outline #4F2913 target, Cainos muted"})
    A[n]=e; e["size"]=list(im.size); e["anchor"]=[im.width//2,im.height-2]
    e["anchor_convention"]="anchor = footprint SOUTH corner (bottom-centre of visual base); collision rel anchor, south vertex at (0,0), nothing south of anchor"
    e["ysort"]="anchor_y+elev*32 (footprint south corner)"
    if n in ("market_rug_produce","corruption_crater"):
        e["collision_kind"]="flat_decal_walkable"; e["collision_polygon_rel_anchor_native_px"]=[]
        e["collision_note"]=("rug walkable; produce baskets block: two small diamonds rel anchor "
            "[[-18,0],[-8,-5],[-18,-10],[-28,-5]] and [[16,-2],[26,-7],[16,-12],[6,-7]]" if n.startswith("market_rug")
            else "walkable soft-edge decal, feathered alpha rim, no collision")
    elif n=="fence_ne":  # picket feet line as drawn, slope -1/2 (parallel NE/SW tile edges)
        e["collision_kind"]="fence_edge_strip"; e["collision_polygon_rel_anchor_native_px"]=strip([-16,-1],[16,-17])
        e["collision_note"]="strip lies ON picket feet line; place anchor at tile_south+(16,-15) to sit on NE tile edge; gate = omit segment"
    elif n=="fence_nw":  # feet slope +1/2 (parallel NW/SE tile edges)
        e["collision_kind"]="fence_edge_strip"; e["collision_polygon_rel_anchor_native_px"]=strip([-16,-17],[16,-1])
        e["collision_note"]="strip lies ON picket feet line; place anchor at tile_south+(-16,-15) to sit on NW tile edge; gate = omit segment"
    elif n=="fence_corner":
        e["collision_kind"]="fence_corner_strips"
        e["collision_polygon_rel_anchor_native_px"]=[strip([-24,-12],[0,0]),strip([0,0],[24,-12])]
        e["collision_note"]="two strips along both picket runs meeting at south corner post (anchor)"
    else:
        rx=RX[n]; e["collision_kind"]="trunk_diamond" if n.startswith("tree") or n=="corruption_dead_tree" else \
            ("post_diamond" if n in ("lantern","signpost") else "base_diamond")
        e["collision_polygon_rel_anchor_native_px"]=dia(rx)
        e["collision_note"]=f"visual-base diamond rx={rx} (old whole-tile/2x2 collision shrunk to seen base)"
        if n in ("stall","stall_noslab","market_stall_small","well","well_noslab","sanctuary_altar"):
            e["footprint_tiles"]=[2,2]
    e["occlusion"]=("fade to alpha 0.55 when Elyra anchor NW/behind and overlapping (proof_occlusion.png); collision unchanged"
                    if n in TALL else "none (low/flat prop, Elyra stays visible over it)")
    if n in new: e["source"]="REGEN image-gen raw/fix1 sheet, script cleanup only (key/despill/mute/resize); pre-fix kept sprites/variant-pre-fix/"
json.dump(A,open(os.path.join(B,"anchors.json"),"w"),indent=1)
print("anchors",len(A))

# ---- proofs (script assembly only; ground = proof backdrop, no checkerboard) ----
def ground(night=False):
    im=Image.new("RGBA",(1280,720),(58,74,44,255) if night else (104,128,72,255))
    ov=Image.new("RGBA",im.size,(0,0,0,0)); d=ImageDraw.Draw(ov); rnd=random.Random(7)
    for _ in range(900):
        x,y=rnd.randrange(1280),rnd.randrange(720); r=rnd.randrange(6,42)
        c=rnd.choice([(96,120,66),(112,136,78),(90,112,60),(118,140,84)])
        if night: c=tuple(int(v*0.55) for v in c)
        d.ellipse([x-r,y-r//3,x+r,y+r//3],fill=c+(34,))
    # bent dirt path
    path=[(-40,640),(260,560),(520,585),(760,500),(1040,520),(1320,430)]
    im.alpha_composite(ov); d=ImageDraw.Draw(im)
    d.line(path,fill=(96,78,54,255) if not night else (58,48,36,255),width=86,joint="curve")
    d.line(path,fill=(118,96,66,255) if not night else (70,58,42,255),width=64,joint="curve")
    for _ in range(260):
        t=rnd.random(); i=min(int(t*5),4); f=t*5-i
        x=path[i][0]+(path[i+1][0]-path[i][0])*f+rnd.randrange(-34,34)
        y=path[i][1]+(path[i+1][1]-path[i][1])*f+rnd.randrange(-16,16)
        d.ellipse([x-4,y-2,x+4,y+2],fill=(90,72,50,120))
    return im
def spr(n): return Image.open(os.path.join(S,n+".png")).convert("RGBA")
def night_grade(im):
    rgb=im.convert("RGB"); px=rgb.load()
    for y in range(rgb.height):
        for x in range(rgb.width):
            r,g,b=px[x,y]
            px[x,y]=(min(255,int(r*1.2)),int(g*1.05),int(b*0.75)) if r>140 and r>g+30 else (int(r*0.45),int(g*0.52),int(b*0.72+16))
    return Image.merge("RGBA",(*rgb.split(),im.getchannel("A")))
def place(canvas,n,x,y,scale=2,alpha=255,night=False,label=None):
    im=spr(n); im=im.resize((im.width*scale,im.height*scale),Image.NEAREST)
    if night: im=night_grade(im)
    if alpha<255: im.putalpha(im.getchannel("A").point(lambda v:int(v*alpha/255)))
    sh=Image.new("RGBA",canvas.size,(0,0,0,0))  # warm-brown contact shadow, not black
    w=im.width//2; ImageDraw.Draw(sh).ellipse([x-w//2,y-9,x+w//2,y+7],fill=(63,38,22,110)); canvas.alpha_composite(sh)
    d=ImageDraw.Draw(canvas)
    canvas.alpha_composite(im,(x-im.width//2,y-im.height+4))
    if label: d.text((x-im.width//2,y+8),label,fill=(255,246,220,255))
    return im
def elyra(canvas,x,y,scale=2,night=False):
    e=Image.open(ELYRA).convert("RGBA"); e=e.crop(e.getchannel("A").getbbox())
    e=e.resize((round(e.width*48/e.height)*scale,48*scale),Image.NEAREST)
    if night: e=night_grade(e)
    sh=Image.new("RGBA",canvas.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([x-16,y-5,x+16,y+5],fill=(63,38,22,120)); canvas.alpha_composite(sh)
    canvas.alpha_composite(e,(x-e.width//2,y-e.height)); return e

LAYOUT=[("tree_large_noslab",150,300),("tree_orchard_noslab",300,270),("stall_noslab",470,300),
 ("bush_noslab",610,320),("well_noslab",730,300),("lantern",850,320),("sanctuary_altar",960,300),
 ("fence_nw",150,430),("fence_ne",230,430),("fence_corner",320,440),("bench",470,450),
 ("market_rug_produce",620,470),("barrels",760,450),("crates",830,450),("sacks_basket_noslab",930,450),
 ("grave_round",150,600),("grave_broken",250,600),("grave_noslab",350,600),("signpost",470,600),
 ("corruption_crater",640,645),("corruption_dead_tree",905,665),("corruption_crystal",1030,640),
 ("crystal_blue_mushroom",1120,640),("rocks_mossy",1170,470),("woodpile",1170,320)]
for night in (False,True):
    c=ground(night)
    for n,x,y in sorted(LAYOUT,key=lambda t:t[2]): place(c,n,x,y,night=night)
    elyra(c,545,470,night=night)
    if night:
        ov=Image.new("RGBA",c.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
        for x,y,col in [(850,250,(255,190,90)),(960,240,(255,200,110)),(1030,580,(170,110,220))]:
            for r in range(90,0,-6): od.ellipse([x-r,y-r//2,x+r,y+r//2],fill=col+(7,))
        c.alpha_composite(ov)
    ImageDraw.Draw(c).text((18,14),f"LANE3 PROPS {'NIGHT' if night else 'DAY'} candidate - Elyra 48px scale, south-anchor Y-sort",
                           fill=(255,246,220,255))
    c.convert("RGB").save(os.path.join(B,f"proof_{'night' if night else 'day'}_1280x720.png"))

# occlusion proof: Elyra BEHIND stall + tree (faded 0.55), vs in front (opaque)
c=ground(False); d=ImageDraw.Draw(c)
for i,(n,x) in enumerate([("stall_noslab",300),("tree_large_noslab",640),("stall_noslab",980)]):
    behind=i<2
    if behind: elyra(c,x,430)                      # drawn first = behind
    place(c,n,x,470,alpha=140 if behind else 255)  # 0.55 fade when behind
    if behind:  # + outline ghost so Elyra never disappears
        e=Image.open(ELYRA).convert("RGBA"); e=e.crop(e.getchannel("A").getbbox())
        e=e.resize((round(e.width*48/e.height)*2,96),Image.NEAREST)
        e.putalpha(e.getchannel("A").point(lambda v:int(v*0.45)))
        c.alpha_composite(e,(x-e.width//2,430-e.height))
    if not behind: elyra(c,x,520)                  # in front, south of prop
    d.text((x-110,540),f"Elyra BEHIND {n}: prop alpha 0.55" if behind else "Elyra IN FRONT: prop opaque",
           fill=(255,246,220,255))
d.text((18,14),"LANE3 OCCLUSION PROOF candidate - Elyra never disappears (engine impl NOT RUN)",fill=(255,246,220,255))
c.convert("RGB").save(os.path.join(B,"proof_occlusion.png"))
print("proofs done")
