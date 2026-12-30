#!/usr/bin/env python3
"""Lane1 cleanup/proof only. Art = existing PASS candidates + 2 new image-gen sheets in raw/.
Scripts: magenta key, split, 2:1 squash, mute palette, no-black remap, Wang assembly from
generated textures, decal placement, proof compositing. No procedural/handmade art."""
import json, math, os, random, shutil
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageFilter

ROOT=os.path.expanduser("~/workspace/your_files"); OUT=f"{ROOT}/iso-all-2026-12-30/lane1-tiles"
for d in ("tiles","height","autotile","decals"): os.makedirs(f"{OUT}/{d}",exist_ok=True)
OUTLINE=(0x4F,0x29,0x13)

def mute(im,sat=0.80,bri=0.96):
    a=im.getchannel("A"); rgb=im.convert("RGB")
    rgb=ImageEnhance.Color(rgb).enhance(sat); rgb=ImageEnhance.Brightness(rgb).enhance(bri)
    px=rgb.load()
    for y in range(rgb.height):
        for x in range(rgb.width):
            r,g,b=px[x,y]
            if r<28 and g<28 and b<28: px[x,y]=OUTLINE  # never black
            elif r>95 and r-g>22 and b-g>12: px[x,y]=((r+g)//2,g,(b+g)//2)  # magenta spill -> warm neutral
    out=rgb.convert("RGBA"); out.putalpha(a); return out

def key_magenta(im):
    im=im.convert("RGBA"); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if r>90 and b>70 and r-g>45 and b-g>35: px[x,y]=(0,0,0,0)  # strict magenta+fringe key
    return im

def cells(path,cols,rows):
    im=key_magenta(Image.open(path)); W,H=im.size; out=[]
    for r in range(rows):
        for c in range(cols):
            cell=im.crop((c*W//cols,r*H//rows,(c+1)*W//cols,(r+1)*H//rows))
            cell.putalpha(cell.getchannel("A").filter(ImageFilter.MinFilter(3)))  # erode fringe
            bb=cell.getchannel("A").getbbox()
            out.append(cell.crop(bb) if bb else cell)
    return out

# --- copy verified PASS candidates (tiles QC76-77 family, water QC76, nogrid QC76) ---
copies=[
 ("iso-tiles-cainos-v2/tiles/grass_v1.png","tiles/grass_v1.png"),("iso-tiles-cainos-v2/tiles/grass_v2.png","tiles/grass_v2.png"),
 ("iso-tiles-cainos-v2/tiles/grass_v3.png","tiles/grass_v3.png"),("iso-tiles-cainos-v2/tiles/grass_v4.png","tiles/grass_v4.png"),
 ("iso-tiles-cainos-v2/tiles/dirt.png","tiles/dirt.png"),("iso-tiles-cainos-v2/tiles/path.png","tiles/path.png"),
 ("iso-tiles-cainos-v2/tiles/cobble.png","tiles/cobble.png"),("iso-tiles-cainos-v2/tiles/stone_slab.png","tiles/stone_slab.png"),
 ("iso-tiles-cainos-v2/tiles/farmland.png","tiles/farmland.png"),("iso-tiles-cainos-v2/tiles/wood_floor.png","tiles/wood_floor.png"),
 ("iso-tiles-cainos-v2/tiles/trans_grass_dirt.png","tiles/trans_grass_dirt.png"),
 ("iso-tiles-cainos-v2/tiles/trans_grass_stone.png","tiles/trans_grass_stone.png"),
 ("iso-tiles-cainos-v2/tiles/trans_shore.png","tiles/trans_shore.png"),
 ("iso-tiles-cainos-v2/height/cliff_block.png","height/cliff_block.png"),
 ("iso-tiles-cainos-v2/height/retaining_wall.png","height/retaining_wall.png"),
 ("iso-tiles-cainos-v2/height/stairs_ne.png","height/stairs_ne.png"),("iso-tiles-cainos-v2/height/stairs_nw.png","height/stairs_nw.png"),
 ("iso-tiles-cainos-v2/height/bridge_deck.png","height/bridge_deck.png"),("iso-tiles-cainos-v2/height/bridge_arch.png","height/bridge_arch.png"),
 ("iso-tiles-cainos-v2/height/ramp.png","height/ramp.png"),
]
for i in range(1,5):
    copies+=[(f"iso-water-moving/tiles/water_deep_f{i}.png",f"tiles/water_deep_f{i}.png"),
             (f"iso-water-moving/tiles/water_shallow_f{i}.png",f"tiles/water_shallow_f{i}.png"),
             (f"iso-water-moving/sprites/waterfall_f{i}.png",f"height/waterfall_f{i}.png"),
             (f"iso-water-moving/sprites/rain_ripple_f{i}.png",f"decals/rain_ripple_f{i}.png")]
for n in ("shore_grass","shore_dirt","shore_stone","ford_shallow","ford_stones","lantern_reflection","water_night"):
    copies.append((f"iso-water-moving/tiles/{n}.png",f"tiles/{n}.png"))
copies.append(("iso-water-moving/sprites/bridge_over_water.png","height/bridge_over_water.png"))
for f in os.listdir(f"{ROOT}/iso-tiles-cainos-v2/autotile"): copies.append((f"iso-tiles-cainos-v2/autotile/{f}",f"autotile/{f}"))
for f in os.listdir(f"{ROOT}/iso-tiles-nogrid/decals"): copies.append((f"iso-tiles-nogrid/decals/{f}",f"decals/{f}"))
for f in os.listdir(f"{ROOT}/iso-tiles-nogrid/patches"): copies.append((f"iso-tiles-nogrid/patches/{f}",f"decals/patch_{f}"))
for s,d in copies: shutil.copy(f"{ROOT}/{s}",f"{OUT}/{d}")

# --- new ground sheet: 4x3 diamonds -> native 64x32 (squash = 2:1 cleanup) ---
raw=sorted(os.listdir(f"{OUT}/raw"))
ground=[f for f in raw if "game-asset-sheet" in f][0]; struct=[f for f in raw if "isometric-game-asset" in f][0]
names=["sand","sand_grass","corruption","corruption_scorch","scorch","ash","crater_floor","crater_rim",
       "scorch_ember","ash_corruption","dry_cracked","grass_scorch"]
for name,cell in zip(names,cells(f"{OUT}/raw/{ground}",4,3)):
    t=cell.resize((64,32),Image.LANCZOS); t=mute(t,0.85,0.68 if name.startswith("ash") else 1.06 if name.startswith("corruption") else 0.97)
    import statistics
    px=list(t.convert("RGB").getdata()); med=tuple(int(statistics.median(c[i] for c in px)) for i in range(3))
    flat=Image.new("RGBA",(64,32),med+(255,)); t=Image.blend(t,flat,0.38)  # flat grounds lock
    tp=t.load()  # repaint diamond edge ring toward median: kills grid outline
    for yy in range(32):
        for xx in range(64):
            d=abs(xx-32)/32+abs(yy-16)/16
            if d>0.80:
                f=min(0.9,(d-0.80)*4); r,g,b,a=tp[xx,yy]
                tp[xx,yy]=(int(r*(1-f)+med[0]*f),int(g*(1-f)+med[1]*f),int(b*(1-f)+med[2]*f),a)
    # enforce exact diamond alpha (cleanup mask, not art)
    mask=Image.new("L",(64,32),0); ImageDraw.Draw(mask).polygon([(32,0),(63,16),(32,31),(0,16)],fill=255)
    t.putalpha(mask); t.save(f"{OUT}/tiles/{name}.png")
    t.transpose(Image.FLIP_LEFT_RIGHT).save(f"{OUT}/tiles/{name}_flip.png")

# --- new structure sheet: 4x2, scale to ~2-tile footprint, mute bright wood ---
snames=[("palisade_ne",128),("palisade_nw",128),("palisade_corner",160),("gate_threshold",160),
        ("plinth_shrine",144),("shrine_steps",128),("millow_terrace",160),("veywatch_platform",144)]
for (name,w),cell in zip(snames,cells(f"{OUT}/raw/{struct}",4,2)):
    h=round(cell.height*w/cell.width); s=mute(cell.resize((w,h),Image.LANCZOS),0.72,0.92)
    s.save(f"{OUT}/height/{name}.png")

# --- Wang-16 assembly from generated textures (corner mask, ragged edge via decal noise alpha) ---
def wang(a_name,b_name,out_name):
    A=Image.open(f"{OUT}/tiles/{a_name}.png"); B=Image.open(f"{OUT}/tiles/{b_name}.png")
    atlas=Image.new("RGBA",(256,128),(0,0,0,0)); rnd=random.Random(7)
    for idx in range(16):
        corners=[(idx>>k)&1 for k in range(4)]  # N,E,S,W corners = B
        cell=Image.new("RGBA",(64,32),(0,0,0,0))
        for y in range(32):
            for x in range(64):
                # barycentric-ish: nearest diamond vertex decides, with jitter band
                d=[(x-32)**2/4+(y-0)**2,(x-63)**2/4+(y-16)**2,(x-32)**2/4+(y-31)**2,(x-0)**2/4+(y-16)**2]
                k=min(range(4),key=lambda i:d[i]+rnd.uniform(-14,14))
                src=B if corners[k] else A
                cell.putpixel((x,y),src.getpixel((x,y)))
        atlas.alpha_composite(cell,((idx%4)*64,(idx//4)*32))
    atlas.save(f"{OUT}/autotile/{out_name}")
wang("grass_v1","sand","wang16_grass-sand.png"); wang("grass_v1","scorch","wang16_grass-scorch.png")
wang("scorch","ash","wang16_scorch-ash.png"); wang("ash","corruption","wang16_ash-corruption.png")
wang("sand","water_shallow_f1","wang16_sand-water.png")

# ================= PROOF (2x display, tiles 128x64) =================
T=lambda n: Image.open(f"{OUT}/tiles/{n}.png").resize((132,66),Image.NEAREST)  # 2px overlap kills seam dots in proof
H=lambda n,w=None: (lambda im: im.resize((w,round(im.height*w/im.width)),Image.NEAREST) if w else im.resize((im.width*2,im.height*2),Image.NEAREST))(Image.open(f"{OUT}/height/{n}.png"))
D=lambda n,w=90: (lambda im: im.resize((w,round(im.height*w/im.width)),Image.LANCZOS))(Image.open(f"{OUT}/decals/{n}.png"))
grass=[T(f"grass_v{i}") for i in range(1,5)]
def iso(gx,gy,ox,oy): return (ox+(gx-gy)*64, oy+(gx+gy)*32)

def build(night=False):
    img=Image.new("RGBA",(1280,720),(114,117,27,255)); rnd=random.Random(42)
    # village ground plane (left/top) 11x11, crater plane continues right/bottom via radial rings
    OX,OY=430,-40
    # crater centre in grid coords
    CX,CY=12.7,5.4
    tiles={}
    for gy in range(20):
        for gx in range(20):
            d=math.hypot(gx-CX,(gy-CY)*1.0)+rnd.uniform(-0.55,0.55)  # irregular radial boundary
            if gx<8 and gy<9: kind="grass"
            elif d<1.7: kind="corruption" if (gx*7+gy*3)%5 else "crater_floor"
            elif d<2.9: kind="ash" if (gx*5+gy)%6 else "ash_corruption"
            elif d<4.2: kind="scorch" if (gx*3+gy*7)%6 else "scorch_ember"
            elif d<5.4: kind="grass_scorch" if (gx*7+gy*5)%4 else "crater_rim"
            else: kind="grass"
            tiles[(gx,gy)]=kind
    # village features override
    def setr(gx0,gy0,gx1,gy1,k):
        for gy in range(gy0,gy1+1):
            for gx in range(gx0,gx1+1): tiles[(gx,gy)]=k
    setr(0,0,2,1,"water"); setr(0,2,1,2,"sand"); tiles[(2,2)]="sand_grass"; tiles[(3,1)]="shore_grass"
    setr(5,0,7,1,"farmland"); setr(6,3,7,4,"wood")
    for gx in range(0,8): tiles[(gx,5)]="path" if gx%2 else "dirt"
    for gy in range(2,6): tiles[(4,gy)]="cobble"
    tiles[(4,5)]="stone_slab"
    # draw ground in painter order, crater rim raised 1 step (32px display) outer ring, bench 16
    for gy in range(20):
        for gx in range(20):
            k=tiles[(gx,gy)]; x,y=iso(gx,gy,OX,OY)
            if x<-140 or x>1280 or y<-80 or y>720: continue
            d=math.hypot(gx-CX,gy-CY)
            lift=0  # flat radial rings; height read via rim rocks/stairs/retaining, no lift gaps
            if k=="grass": t=grass[(gx*3+gy*7)%4]
            elif k=="water": t=T(f"water_deep_f{(gx+gy)%4+1}")
            elif k=="farmland": t=T("farmland")
            elif k=="wood": t=T("wood_floor")
            else: t=T(k+"_flip" if (gx*11+gy*7)%4==0 and os.path.exists(f"{OUT}/tiles/{k}_flip.png") else k)
            img.alpha_composite(t,(x-66,y-1-lift))
    # no-grid decals crossing seams (placement layer)
    decal_names=["grass_tuft","clover","wildflowers","leaves","pebbles","dirt_blob","moss","grass_fringe","meadow_worn","cobble_patch","sand_patch","foam","reeds","stepping_stones","edge_stones","puddle"]
    for i in range(120):
        gx,gy=rnd.uniform(0,17),rnd.uniform(0,17); x,y=iso(gx,gy,OX,OY)
        if not(0<x<1280 and 40<y<680): continue
        in_crater=math.hypot(gx-CX,gy-CY)<5.6
        d=D(rnd.choice(["dirt_blob","pebbles","edge_stones","moss","roots"] if in_crater else decal_names),rnd.randint(70,130 if in_crater else 105))
        if rnd.random()<0.5: d=d.transpose(Image.FLIP_LEFT_RIGHT)
        d.putalpha(d.getchannel("A").point(lambda a:int(a*0.75)))
        img.alpha_composite(d,(int(x-d.width/2),int(y-d.height/2)))
    # structures with warm shadow #39160A 30%
    def place(im,x,y,shadow=True):
        if shadow:
            sh=Image.new("RGBA",im.size,(0,0,0,0)); a=im.getchannel("A").point(lambda v:76 if v>40 else 0)
            sh.paste((0x39,0x16,0x0A,255),(0,0),a); img.alpha_composite(sh,(x+10,y+8))
        img.alpha_composite(im,(x,y))
    # waterfall + cliff at terrace edge, bridge over water, stairs/ramp/retaining
    place(H("cliff_block",150),95,18); place(H("waterfall_f1",130),105,30)
    place(H("bridge_over_water",210),20,95)
    place(H("retaining_wall",190),430,95); place(H("stairs_ne",130),560,70); place(H("stairs_nw",130),650,120)
    place(H("ramp",120),740,60)
    place(H("palisade_ne",200),120,250); place(H("palisade_corner",230),300,215); place(H("gate_threshold",220),425,315)
    place(H("palisade_nw",185),690,270)
    place(H("plinth_shrine",200),150,430); place(H("shrine_steps",170),330,470)
    place(H("millow_terrace",195),640,135); place(H("veywatch_platform",175),1010,55)
    # crater rim rocks decal-ish: reuse edge_stones large on rim + corruption glow centre
    for ang in range(0,360,36):
        gx=CX+5.0*math.cos(math.radians(ang)); gy=CY+5.0*math.sin(math.radians(ang))
        x,y=iso(gx,gy,OX,OY); d=D("edge_stones",110); img.alpha_composite(d,(int(x-55),int(y-45)))
    if night:
        grade=Image.new("RGBA",(1280,720),(18,24,58,118)); img.alpha_composite(grade)
        # static light pools (fake, <=8) at gate/plinth/mill/veywatch + corruption glow
        pool=Image.new("RGBA",(1280,720),(0,0,0,0)); pd=ImageDraw.Draw(pool)
        for (x,y,r,col) in [(560,360,150,(255,180,90,70)),(250,500,130,(255,180,90,60)),(860,300,140,(255,180,90,55)),
                            (1040,220,120,(255,190,100,55)),(900,540,190,(150,80,255,60))]:
            for rr in range(r,0,-12): pd.ellipse([x-rr,y-rr//2,x+rr,y+rr//2],fill=col[:3]+(14,))
        img.alpha_composite(pool)
        img.alpha_composite(T("lantern_reflection"),(60,150))
    # caption bar
    dr=ImageDraw.Draw(img); dr.rectangle([0,684,1280,720],fill=(24,16,10,255))
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",19)
    except: font=ImageFont.load_default()
    dr.text((14,692),("NIGHT" if night else "DAY")+" lane1 tiles/height 21 roles - village terrace + radial crater - candidate only, final 0, Gate 0/18",font=font,fill=(245,235,210))
    return img.convert("RGB")

build(False).save(f"{OUT}/proof_insitu_day_1280x720.png")
build(True).save(f"{OUT}/proof_insitu_night_1280x720.png")

# anchors
roles={
 "grass":{"files":["tiles/grass_v1..v4.png"],"footprint":[1,1],"collision":"walkable","ysort":"ground"},
 "dirt":{"files":["tiles/dirt.png"],"footprint":[1,1],"collision":"walkable","ysort":"ground"},
 "path":{"files":["tiles/path.png"],"footprint":[1,1],"collision":"walkable","ysort":"ground"},
 "cobble":{"files":["tiles/cobble.png","tiles/stone_slab.png"],"footprint":[1,1],"collision":"walkable","ysort":"ground","note":"stone_slab preferred lanes (cobble speckle known defect)"},
 "water-moving":{"files":["tiles/water_deep_f1..f4.png","tiles/water_shallow_f1..f4.png","tiles/shore_*.png","tiles/ford_*.png"],"footprint":[1,1],"collision":"blocked; ford walkable","ysort":"ground","anim":"4f @6fps phase (gx+gy)%4"},
 "farmland":{"files":["tiles/farmland.png"],"footprint":[1,1],"collision":"walkable slow / plot-blocked per map","ysort":"ground"},
 "wood":{"files":["tiles/wood_floor.png"],"footprint":[1,1],"collision":"walkable","ysort":"ground"},
 "sand":{"files":["tiles/sand.png","tiles/sand_flip.png","tiles/sand_grass.png"],"footprint":[1,1],"collision":"walkable","ysort":"ground"},
 "corruption":{"files":["tiles/corruption.png","tiles/corruption_scorch.png","tiles/ash_corruption.png"],"footprint":[1,1],"collision":"walkable hazard (design)","ysort":"ground"},
 "crater-scorch/rim":{"files":["tiles/scorch.png","tiles/scorch_ember.png","tiles/ash.png","tiles/crater_floor.png","tiles/crater_rim.png","tiles/grass_scorch.png"],"footprint":[1,1],"collision":"floor/ash walkable; rim edge blocked except stairs","ysort":"ground+lift rim32/bench16 display px","note":"radial tile-built rings, irregular boundary, NOT baked sprite"},
 "cliff":{"files":["height/cliff_block.png"],"footprint":[2,1],"collision":"blocked","ysort":"south vertex"},
 "retaining-wall":{"files":["height/retaining_wall.png"],"footprint":[2,1],"collision":"blocked, terrace edge","ysort":"south vertex"},
 "stairs-NE":{"files":["height/stairs_ne.png","height/shrine_steps.png"],"footprint":[1,2],"collision":"walkable connector E step","ysort":"south vertex"},
 "stairs-NW":{"files":["height/stairs_nw.png"],"footprint":[1,2],"collision":"walkable connector E step","ysort":"south vertex"},
 "bridge":{"files":["height/bridge_deck.png","height/bridge_arch.png","height/bridge_over_water.png"],"footprint":[2,1],"collision":"deck walkable, arch blocked","ysort":"south vertex"},
 "ramp":{"files":["height/ramp.png"],"footprint":[1,1],"collision":"walkable connector","ysort":"south vertex"},
 "waterfall":{"files":["height/waterfall_f1..f4.png"],"footprint":[1,1],"collision":"blocked, pool blocked","ysort":"pool bottom-centre","anim":"4f @6fps"},
 "palisade":{"files":["height/palisade_ne.png","height/palisade_nw.png","height/palisade_corner.png"],"footprint":[2,1],"collision":"blocked","ysort":"south vertex / base line"},
 "plinth/shrine-steps":{"files":["height/plinth_shrine.png","height/shrine_steps.png"],"footprint":[2,2],"collision":"plinth blocked, steps walkable","ysort":"south vertex"},
 "gate-threshold":{"files":["height/gate_threshold.png"],"footprint":[2,2],"collision":"slab walkable, posts blocked","ysort":"south vertex"},
 "Millow/Veywatch-height-parts":{"files":["height/millow_terrace.png","height/veywatch_platform.png"],"footprint":[2,2],"collision":"terrace/platform blocked except ladder/sluice design","ysort":"south vertex"},
}
json.dump({"tile_native":"64x32 diamond 2:1, elevation step 32px native","anchor":"ground tiles centre; structures bottom-centre/south vertex",
 "shadow":"#39160A 30%","outline":"#4F2913 never black","sun":"SE, SW faces darker","candidate_only":True,"final_art":0,"gate_1a":"0/18",
 "decals":"decals/ 24 + 8 patches, off-grid placement crossing seams, no collision, alpha<=75% in proof, flip/jitter variants",
 "roles":roles},open(f"{OUT}/anchors.json","w"),indent=1)
print("done",len(copies),"copied")
for d in ("tiles","height","autotile","decals"): print(d,len(os.listdir(f"{OUT}/{d}")))
