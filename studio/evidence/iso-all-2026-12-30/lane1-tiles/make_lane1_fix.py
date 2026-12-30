#!/usr/bin/env python3
"""Lane1 QC69 fix. Art=image-gen sheets in raw/ (3 new). Scripts cleanup/proof only:
magenta key+despill+erode, slice, 2:1 squash, mute/value-normalise, no-black,
Wang assembly, Watabou-natural proof compositing, soft night pools."""
import json, math, os, random, shutil, statistics
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageFilter

OUT=os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane1-tiles")
OUTLINE=(0x4F,0x29,0x13)
CRATER=f"{OUT}/raw/media-generation-pixel-art-game-asset-sheet-exa-0-4e1f98aa-a1e9-4b81-8f38-9d44c80837d1.webp"
STRUCT=f"{OUT}/raw/media-generation-pixel-art-game-asset-sheet-exa-0-74cdee27-4cc7-4b75-916e-ca577478fa12.webp"
PATCH =f"{OUT}/raw/media-generation-pixel-art-game-asset-sheet-exa-0-1e40f327-0795-473a-9587-3d56c6929aaa.webp"

# preserve QC69-fail variants (never delete)
os.makedirs(f"{OUT}/raw/old_qc69",exist_ok=True)
for n in ("palisade_ne","palisade_nw","palisade_corner","gate_threshold","millow_terrace","veywatch_platform"):
    src=f"{OUT}/height/{n}.png"; dst=f"{OUT}/raw/old_qc69/{n}.png"
    if os.path.exists(src) and not os.path.exists(dst): shutil.copy(src,dst)

def clean(im,sat=0.85,bri=1.0):
    a=im.getchannel("A"); rgb=im.convert("RGB")
    rgb=ImageEnhance.Color(rgb).enhance(sat); rgb=ImageEnhance.Brightness(rgb).enhance(bri)
    px=rgb.load()
    for y in range(rgb.height):
        for x in range(rgb.width):
            r,g,b=px[x,y]
            if r<28 and g<28 and b<28: px[x,y]=OUTLINE
            elif r>90 and r-g>28 and b-g>16: px[x,y]=((r+g)//2,g,(b+g)//2)   # magenta/pink fringe -> warm neutral
            elif r>110 and r-g>55 and r-b>35: px[x,y]=(int(r*0.82),int(g*1.08),b)  # red fringe -> muted brown
    out=rgb.convert("RGBA"); out.putalpha(a); return out

def key(im):
    im=im.convert("RGBA"); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if r>85 and b>65 and r-g>40 and b-g>30: px[x,y]=(0,0,0,0)
    return im

def cells(path,cols,rows):
    im=key(Image.open(path)); W,H=im.size; out=[]
    for r in range(rows):
        for c in range(cols):
            cell=im.crop((c*W//cols,r*H//rows,(c+1)*W//cols,(r+1)*H//rows))
            cell.putalpha(cell.getchannel("A").filter(ImageFilter.MinFilter(5)))  # erode fringe hard
            bb=cell.getchannel("A").getbbox(); out.append(cell.crop(bb) if bb else cell)
    return out

# ---- crater tiles: close values, curved transitions, no checker ----
tile_specs=[("scorch",0.85,0.98),("ash",0.82,1.02),("corruption",0.62,1.06),("crater_floor",0.72,1.0),
            ("grass_scorch",0.88,0.98),("scorch_ash",0.82,1.0),("ash_corruption",0.70,1.02),("grass_corruption",0.80,0.98)]
cc=cells(CRATER,4,3)
for (name,sat,bri),cell in zip(tile_specs,cc[:8]):
    t=clean(cell.resize((64,32),Image.LANCZOS),sat,bri)
    px=[p for p in t.convert("RGB").getdata()]; med=tuple(int(statistics.median(c[i] for c in px)) for i in range(3))
    t=Image.blend(t,Image.new("RGBA",(64,32),med+(255,)),0.22)  # flat ground, kill edge contrast
    tp=t.load()
    for yy in range(32):
        for xx in range(64):
            d=abs(xx-32)/32+abs(yy-16)/16
            if d>0.78:
                f=min(0.85,(d-0.78)*3.6); r,g,b,a=tp[xx,yy]
                tp[xx,yy]=(int(r*(1-f)+med[0]*f),int(g*(1-f)+med[1]*f),int(b*(1-f)+med[2]*f),a)
    mask=Image.new("L",(64,32),0); ImageDraw.Draw(mask).polygon([(32,0),(63,16),(32,31),(0,16)],fill=255)
    t.putalpha(mask); t.save(f"{OUT}/tiles/{name}.png")
    t.transpose(Image.FLIP_LEFT_RIGHT).save(f"{OUT}/tiles/{name}_flip.png")
# derived flips from new art (cleanup variants, same family)
for src,dst in [("scorch","scorch_ember"),("grass_scorch","crater_rim"),("ash_corruption","corruption_scorch"),("ash","dry_cracked")]:
    im=Image.open(f"{OUT}/tiles/{src}.png").transpose(Image.FLIP_LEFT_RIGHT); im.save(f"{OUT}/tiles/{dst}.png")
    im.transpose(Image.FLIP_LEFT_RIGHT).save(f"{OUT}/tiles/{dst}_flip.png")

# rim cliff height pieces + boundary decal
for name,cell,w,h in [("crater_rim_cliff_se",cc[8],192,128),("crater_rim_cliff_sw",cc[9],192,128),("crater_stairs",cc[10],128,128)]:
    clean(cell.resize((w,h),Image.LANCZOS),0.82,0.98).save(f"{OUT}/height/{name}.png")
d=clean(cc[11].resize((340,200),Image.LANCZOS),0.85,0.98); d.save(f"{OUT}/decals/scorch_boundary_patch.png")

# ---- muted wood structures, correct scale (palisade ~72px native tall vs 48px family) ----
struct_specs=[("palisade_ne",128,76),("palisade_nw",128,76),("palisade_corner",128,84),("gate_threshold",128,96),
              ("millow_terrace",144,84),("veywatch_platform",128,96),("lantern_post",48,96),("wood_deck_steps",128,80)]
for (name,w,h),cell in zip(struct_specs,cells(STRUCT,4,2)):
    clean(cell.resize((w,h),Image.LANCZOS),0.88,0.99).save(f"{OUT}/height/{name}.png")

# ---- curved shore/farm/wood/path patches (iso squash) ----
patch_names=["patch2_shore_curve","patch2_sand_water","patch2_farmland","patch2_wood_deck",
             "patch2_bent_path","patch2_cobble_lane","patch2_pond","patch2_clearing"]
for name,cell in zip(patch_names,cells(PATCH,4,2)):
    clean(cell.resize((320,198),Image.LANCZOS),0.86,0.98).save(f"{OUT}/decals/{name}.png")

# ---- tone water cyan toward muted (cleanup of kept tiles/sprites) ----
for n in [f"water_deep_f{i}" for i in range(1,5)]+[f"water_shallow_f{i}" for i in range(1,5)]+["shore_grass","shore_dirt","shore_stone","ford_shallow","ford_stones","water_night","trans_shore"]:
    p=f"{OUT}/tiles/{n}.png"; clean(Image.open(p),0.68,0.94).save(p)
for i in range(1,5):
    p=f"{OUT}/height/waterfall_f{i}.png"; clean(Image.open(p),0.72,0.96).save(p)
for n in ("bridge_over_water","bridge_deck","bridge_arch"):
    p=f"{OUT}/height/{n}.png"; clean(Image.open(p),0.74,0.95).save(p)
# mute sand slightly
for n in ("sand","sand_flip","sand_grass","sand_grass_flip"):
    p=f"{OUT}/tiles/{n}.png"
    if os.path.exists(p): clean(Image.open(p),0.80,0.96).save(p)

# ---- Wang rebuild from new crater tiles ----
def wang(a,b,out):
    A=Image.open(f"{OUT}/tiles/{a}.png"); B=Image.open(f"{OUT}/tiles/{b}.png")
    atlas=Image.new("RGBA",(256,128),(0,0,0,0)); rnd=random.Random(11)
    for idx in range(16):
        corners=[(idx>>k)&1 for k in range(4)]; cell=Image.new("RGBA",(64,32),(0,0,0,0))
        for y in range(32):
            for x in range(64):
                dd=[(x-32)**2/4+y**2,(x-63)**2/4+(y-16)**2,(x-32)**2/4+(y-31)**2,x**2/4+(y-16)**2]
                k=min(range(4),key=lambda i:dd[i]+rnd.uniform(-16,16))
                cell.putpixel((x,y),(B if corners[k] else A).getpixel((x,y)))
        atlas.alpha_composite(cell,((idx%4)*64,(idx//4)*32))
    atlas.save(f"{OUT}/autotile/{out}")
wang("grass_v1","scorch","wang16_grass-scorch.png"); wang("scorch","ash","wang16_scorch-ash.png")
wang("ash","corruption","wang16_ash-corruption.png"); wang("sand","water_shallow_f1","wang16_sand-water.png")

# ================= PROOF: Watabou-natural Briarford fragment =================
# bent lane from west ford -> Market Green deck -> gate NE; terrace N with stairs/plinth;
# farmland plot E, pond+Millow NW, palisade along NE boundary, Veywatch overlooking
# crater SE: rim cliff arc + stairs down into close-value scorch/ash/corruption floor.
T=lambda n: Image.open(f"{OUT}/tiles/{n}.png").resize((132,66),Image.NEAREST)
def H(n,w): im=Image.open(f"{OUT}/height/{n}.png"); return im.resize((w,round(im.height*w/im.width)),Image.NEAREST)
def D(n,w): im=Image.open(f"{OUT}/decals/{n}.png"); return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
grass=[T(f"grass_v{i}") for i in range(1,5)]
OX,OY=420,-30
def iso(gx,gy): return (OX+(gx-gy)*64, OY+(gx+gy)*32)
CX,CY=13.2,6.2  # crater centre grid

def build(night=False):
    img=Image.new("RGBA",(1280,720),(104,108,30,255)); rnd=random.Random(7)
    # ground: grass everywhere; crater floor close-value radial with jitter (no checker:
    # neighbouring kinds differ little; boundary patches + rim cliff carry the read)
    for gy in range(22):
        for gx in range(22):
            x,y=iso(gx,gy)
            if x<-150 or x>1330 or y<-90 or y>730: continue
            d=math.hypot(gx-CX,gy-CY)+rnd.uniform(-0.7,0.7)
            if d<2.0: k="corruption" if (gx+gy)%3 else "crater_floor"
            elif d<3.4: k="ash_corruption" if (gx*3+gy)%4==0 else "ash"
            elif d<4.8: k="scorch_ash" if (gx+gy*2)%4==0 else "scorch"
            elif d<5.9: k="grass_scorch" if (gx+gy)%2 else "grass_corruption"
            else: k=None
            if k is None: t=grass[(gx*3+gy*7)%4]
            else:
                fn=k+"_flip" if (gx*11+gy*7)%3==0 and os.path.exists(f"{OUT}/tiles/{k}_flip.png") else k
                t=T(fn)
            img.alpha_composite(t,(x-66,y-1))
    # curved boundary decals straddling crater edge (kill straight/diagonal boundary)
    for (gx,gy,w,flip) in [(8.6,3.4,430,0),(9.8,8.6,460,1),(12.4,1.2,400,1),(7.8,6.0,380,0),(15.8,3.2,420,0)]:
        x,y=iso(gx,gy); p=D("scorch_boundary_patch",w)
        if flip: p=p.transpose(Image.FLIP_LEFT_RIGHT)
        p.putalpha(p.getchannel("A").point(lambda a:int(a*0.92)))
        img.alpha_composite(p,(int(x-w/2),int(y-p.height/2)))
    # west ford + shore: curved patches, no slabs; pond NW; farmland E plot; wood deck green
    def patch(n,x,y,w,flip=0,alpha=255):
        p=D(n,w)
        if flip: p=p.transpose(Image.FLIP_LEFT_RIGHT)
        if alpha<255: p.putalpha(p.getchannel("A").point(lambda a:int(a*alpha/255)))
        img.alpha_composite(p,(int(x-w/2),int(y-p.height/2)))
    patch("patch2_shore_curve",120,300,520)          # ford shore west
    patch("patch2_sand_water",235,415,430,flip=1)    # sand->water ford crossing
    patch("patch2_pond",300,105,400)                 # pond NW by Millow
    patch("patch2_farmland",985,150,430)             # farmland plot NE, unoccluded
    patch("patch2_bent_path",430,470,520,flip=1)     # bent lane ford -> green
    patch("patch2_cobble_lane",760,300,460)          # cobble lane green -> gate (bent)
    patch("patch2_clearing",480,190,430,alpha=235)   # worn green NW of lane
    patch("patch2_bent_path",905,470,420)            # lane continuing toward crater rim stairs
    patch("patch2_wood_deck",600,385,350)            # Market Green wood deck, on top, unoccluded
    # dense off-grid decals crossing seams (grass busy, crater roots/rubble)
    gdec=["grass_tuft","clover","wildflowers","leaves","pebbles","dirt_blob","moss","grass_fringe","meadow_worn","cobble_patch","reeds","foam","stepping_stones","edge_stones","puddle","bush_tuft"]
    for i in range(170):
        gx,gy=rnd.uniform(-1,18),rnd.uniform(-1,16); x,y=iso(gx,gy)
        if not(0<x<1280 and 30<y<675): continue
        in_cr=math.hypot(gx-CX,gy-CY)<5.4
        d=D(rnd.choice(["roots","edge_stones","pebbles","dirt_blob","moss"] if in_cr else gdec),rnd.randint(60,120))
        if rnd.random()<0.5: d=d.transpose(Image.FLIP_LEFT_RIGHT)
        d.putalpha(d.getchannel("A").point(lambda a:int(a*0.78)))
        img.alpha_composite(d,(int(x-d.width/2),int(y-d.height/2)))
    def place(im,x,y):
        sh=Image.new("RGBA",im.size,(0,0,0,0)); a=im.getchannel("A").point(lambda v:70 if v>40 else 0)
        sh.paste((0x39,0x16,0x0A,255),(0,0),a); img.alpha_composite(sh,(x+9,y+7)); img.alpha_composite(im,(x,y))
    # terrace N: retaining + stairs + plinth (kept pass core)
    place(H("retaining_wall",250),430,58); place(H("stairs_ne",120),640,38)
    place(H("plinth_shrine",180),520,105); place(H("shrine_steps",140),665,150)
    place(H("cliff_block",130),150,8); place(H("waterfall_f1",115),158,26)
    place(H("bridge_over_water",190),60,300)         # bridge at ford
    place(H("millow_terrace",230),300,150)           # Millow sluice by pond, part scale
    # palisade run along NE boundary with corner + gate on lane (correct scale)
    place(H("palisade_ne",240),700,120); place(H("palisade_corner",210),905,105)
    place(H("palisade_nw",240),1015,165); place(H("gate_threshold",210),815,215)
    place(H("lantern_post",62),585,300)              # lit lantern at green
    place(H("wood_deck_steps",190),560,430)
    place(H("veywatch_platform",205),880,330)        # platform part overlooking crater
    place(H("ramp",95),392,62)
    # crater rim height: cliff arc on NW rim facing village + stairs down in
    place(H("crater_rim_cliff_se",330),690,420)
    place(H("crater_rim_cliff_sw",300),965,395)
    place(H("crater_stairs",175),855,455)
    # 48px-family scale figure at gate (read-only lane4 sprite, proof reference only)
    el=Image.open(os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane4-people/elyra/idle/elyra_idle_SE.png"))
    el=el.resize((96,96),Image.NEAREST); img.alpha_composite(el,(905,268))
    if night:
        img.alpha_composite(Image.new("RGBA",(1280,720),(16,22,56,112)))
        # soft pools: radial gradient sprites, gaussian falloff, no disc edges
        for (x,y,r,col,peak) in [(620,345,190,(255,176,92),120),(905,290,175,(255,176,92),115),
                                 (985,430,165,(255,186,100),100),(600,170,150,(255,176,92),80),
                                 (1010,590,230,(150,95,230),70)]:
            pool=Image.new("RGBA",(r*2,r), (0,0,0,0)); pp=pool.load()
            for yy in range(r):
                for xx in range(r*2):
                    dd=math.hypot((xx-r)/r,(yy-r/2)/(r/2))
                    if dd<1: pp[xx,yy]=col+(int(peak*math.exp(-3.2*dd*dd)),)
            img.alpha_composite(pool.filter(ImageFilter.GaussianBlur(6)),(x-r,y-r//2))
        # lit lanterns justify pools: warm glow cores at lantern heads (gate + post)
        for (x,y) in [(968,252),(622,318)]:
            glow=Image.new("RGBA",(90,90),(0,0,0,0)); gp=glow.load()
            for yy in range(90):
                for xx in range(90):
                    dd=math.hypot(xx-45,yy-45)/45
                    if dd<1: gp[xx,yy]=(255,205,120,int(200*math.exp(-4*dd*dd)))
            img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(3)),(x-45,y-45))
        img.alpha_composite(T("lantern_reflection"),(120,430))
    dr=ImageDraw.Draw(img); dr.rectangle([0,684,1280,720],fill=(24,16,10,255))
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",18)
    except: font=ImageFont.load_default()
    dr.text((12,693),("NIGHT" if night else "DAY")+" lane1 Briarford: ford>bent lane>deck>gate, terrace, farm, crater rim+stairs - candidate, final 0, Gate 0/18",font=font,fill=(245,235,210))
    return img.convert("RGB")

build(False).save(f"{OUT}/proof_insitu_day_1280x720.png")
build(True).save(f"{OUT}/proof_insitu_night_1280x720.png")

# anchors update (roles 8-10,18,20,21 + new parts)
a=json.load(open(f"{OUT}/anchors.json")); r=a["roles"]
r["sand"]["note"]="proof via curved shore/sand-water patches (patch2_shore_curve/sand_water), no slab rectangle"
r["corruption"]["files"]+=["tiles/grass_corruption.png"]
r["corruption"]["note"]="desaturated dusty mauve-brown, close value to ash/scorch, curved-boundary transition tiles"
r["crater-scorch/rim"]["files"]+=["tiles/scorch_ash.png","tiles/grass_corruption.png","height/crater_rim_cliff_se.png","height/crater_rim_cliff_sw.png","height/crater_stairs.png","decals/scorch_boundary_patch.png"]
r["crater-scorch/rim"]["collision"]="floor/ash walkable; rim cliff face blocked except crater_stairs"
r["crater-scorch/rim"]["note"]="close-value textured tiles + curved boundary decals + rim cliff arc height; no whole-diamond checker"
r["palisade"]["note"]="muted grey-brown, ~76px native tall vs 48px family, run+corner+gate proved; QC69 saturated variant in raw/old_qc69"
r["gate-threshold"]["note"]="muted posts, lit amber lantern, opening on bent lane"
r["Millow/Veywatch-height-parts"]["note"]="parts only (sluice/wheel, stilt platform+ladder), muted, no tower/building; QC69 variants in raw/old_qc69"
r["wood"]["files"]+=["decals/patch2_wood_deck.png","height/wood_deck_steps.png"]
r["farmland"]["files"]+=["decals/patch2_farmland.png"]
a["decals"]="decals/ 24 + 8 patches + 9 patch2/scorch curved-boundary patches, off-grid, no collision"
a["lantern"]="height/lantern_post.png lit amber; night soft gaussian pools at gate/green/veywatch/plinth"
json.dump(a,open(f"{OUT}/anchors.json","w"),indent=1)
print("done")
for d in ("tiles","height","autotile","decals"): print(d,len(os.listdir(f"{OUT}/{d}")))
