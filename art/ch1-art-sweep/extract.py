#!/usr/bin/env python3
"""Ch1 art sweep extractor: magenta sheets -> HD candidates (not final).
Hard alpha for props, soft alpha only glow/shadow/fade VFX. Palette fixes:
helmet plume desaturated, purple flowers -> pale, magenta despill."""
import colorsys, hashlib, json, math, os, random, re, shutil, uuid
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

ROOT=os.path.expanduser("~/workspace/Eclipsia"); SW=os.path.expanduser("~/workspace/your_files/ch1-art-sweep")
SRC=f"{SW}/src"; OUT=f"{SW}/out"; os.makedirs(OUT,exist_ok=True)
SHEETS={
 "interior":("media-generation-detailed-hd-pixel-art-game-ass-0-5f55ebde-889c-44fa-9405-35420f025b1e.webp",4,2,[
  ("alba_table_hd",300,1.55,"Environment/AlbaInterior"),("alba_bench_hd",220,1.05,"Environment/AlbaInterior"),
  ("alba_hearth_hd",420,2.45,"Environment/AlbaInterior"),("alba_bed_hd",340,1.75,"Environment/AlbaInterior"),
  ("alba_register_desk_hd",340,1.75,"Environment/AlbaInterior"),("alba_door_closed_hd",420,2.35,"Environment/AlbaInterior"),
  ("alba_door_open_hd",420,2.35,"Environment/AlbaInterior"),("alba_shelves_hd",420,2.35,"Environment/AlbaInterior")]),
 "variants":("media-generation-detailed-hd-pixel-art-isometri-0-9298ae81-b283-4887-9055-899de47cc13d.webp",4,3,[
  ("navy_banner_torn_hd",460,2.6,"Environment/RouteGuidance"),("marble_column_broken_hd",380,2.2,"Environment/MarbleRuins"),
  ("grave_variant_a_hd",300,1.7,"Environment/Graves"),("memorial_slab_hd",420,2.4,"Environment/Graves"),
  ("hero_helmet_hd",260,1.45,"Environment/WarRemains"),("war_shield_sword_hd",280,1.55,"Environment/WarRemains"),
  ("grass_tuft_hd",240,1.3,"Environment/Vegetation"),("herb_bundle_hd",280,1.55,"Environment/Vegetation"),
  ("orchard_tree_hd",460,2.9,"Environment/Vegetation"),("ford_stones_hd",240,1.35,"Environment/TilesRoad"),
  ("mile_shrine_hd",340,1.95,"Environment/RouteGuidance"),("navy_banner_hung_hd",400,2.3,"Environment/RouteGuidance")]),
 "village":("media-generation-detailed-hd-pixel-art-isometri-0-1ae09b46-0079-46a0-89a1-014f1f1930cf.webp",4,3,[
  ("briarford_house_b_hd",460,3.4,"Environment/Briarford"),("alba_house_hd",460,3.4,"Environment/Briarford"),
  ("crates_barrels_hd",320,1.85,"Environment/Briarford"),("village_shrine_hd",420,2.45,"Environment/Briarford"),
  ("millow_mill_hd",480,3.6,"Environment/Millow"),("millow_silo_hd",480,3.6,"Environment/Millow"),
  ("veywatch_palisade_hd",360,2.1,"Environment/VeywatchApproach"),("veywatch_tower_hd",500,3.9,"Environment/VeywatchApproach"),
  ("terrace_stairs_hd",420,2.45,"Environment/SanctuaryTerrace"),("terrace_balustrade_broken_hd",300,1.75,"Environment/SanctuaryTerrace"),
  ("terrace_wall_corner_hd",340,2.0,"Environment/SanctuaryTerrace"),("fence_gate_hd",340,2.0,"Environment/Briarford")]),
 "vfx":("media-generation-detailed-pixel-art-vfx-asset-s-0-73a93dce-fd37-4631-b670-562b0507a2f9.webp",4,3,[
  ("ambient_dust_hd",256,1.5,"VFX/AmbientStaging"),("ambient_leaves_hd",256,1.5,"VFX/AmbientStaging"),
  ("ambient_steam_hd",256,1.5,"VFX/AmbientStaging"),("ambient_hearth_flame_hd",256,1.5,"VFX/AmbientStaging"),
  ("ambient_splash_hd",220,1.3,"VFX/AmbientStaging"),("contact_shadow_small_hd",128,0.75,"VFX/AmbientStaging"),
  ("contact_shadow_large_hd",160,0.95,"VFX/AmbientStaging"),("occluder_fade_mask_hd",384,2.4,"VFX/AmbientStaging"),
  ("night_light_pool_hd",192,1.1,"Environment/StagingNight"),("night_window_pool_hd",220,1.3,"Environment/StagingNight"),
  ("night_shrine_point_hd",256,1.5,"Environment/StagingNight"),("wake_heart_crystal_hd",340,2.0,"Environment/StagingWake")]),
}
SOFT={"contact_shadow_small_hd","contact_shadow_large_hd","occluder_fade_mask_hd","night_light_pool_hd","night_window_pool_hd","night_shrine_point_hd","ambient_dust_hd"}

def key(im):
    im=im.convert("RGB"); w,h=im.size; px=im.load(); out=Image.new("RGBA",(w,h)); op=out.load()
    for y in range(h):
        for x in range(w):
            r,g,b=px[x,y]
            if r>140 and b>140 and g<125 and r-g>65 and b-g>65: op[x,y]=(0,0,0,0)
            else:
                if r>g+35 and b>g+35: r=int(r*.5+g*.5); b=int(b*.5+g*.5)
                op[x,y]=(r,g,b,255)
    return out

def palette_fix(name,im):
    px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a==0: continue
            hh,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255)
            if name=="hero_helmet_hd" and y<im.height*0.45 and s>0.25: # plume -> faded cloth grey-brown
                gr=int((r+g+b)/3); px[x,y]=(int(gr*.95+18),int(gr*.88+10),int(gr*.8+6),a)
            elif 0.70<hh<0.92 and s>0.35 and v>0.2: # vivid purple -> pale flower / desat (no corruption here)
                px[x,y]=(int(r*.45+120),int(g*.5+105),int(b*.45+110),a)
    return im

def finish(crop,content_h,soft=False):
    bbox=crop.getchannel("A").getbbox(); crop=crop.crop(bbox)
    scale=content_h/crop.height; nw=max(1,round(crop.width*scale))
    im=crop.resize((nw,content_h),Image.LANCZOS)
    if soft:
        # alpha from luminance-ish: keep keyed alpha, soften edges by blur on alpha only
        from PIL import ImageFilter
        a=im.getchannel("A").filter(ImageFilter.GaussianBlur(2))
        im.putalpha(a)
        pad=12; out=Image.new("RGBA",(nw+pad*2,content_h+pad*2),(0,0,0,0)); out.alpha_composite(im,(pad,pad)); return out
    alpha=im.getchannel("A").point(lambda v:255 if v>105 else 0)
    rgb=Image.new("RGB",im.size,(0,0,0)); rgb.paste(im,mask=alpha)
    rgb=rgb.quantize(colors=192,method=Image.MEDIANCUT).convert("RGB")
    rgb=ImageEnhance.Contrast(rgb).enhance(1.03)
    pad,foot=14,8; out=Image.new("RGBA",(nw+pad*2,content_h+pad+foot),(0,0,0,0))
    sil=Image.new("RGBA",im.size,(26,16,34,255)); sil.putalpha(alpha)
    out.alpha_composite(sil.resize((nw+4,content_h+4),Image.NEAREST),(pad-2,pad-2))
    body=rgb.convert("RGBA"); body.putalpha(alpha); out.alpha_composite(body,(pad,pad))
    return out

manifest={}
def save(im,name,world_h,cat,soft=False):
    fn=name+".png"
    dests=[f"{ROOT}/Assets/Presentation/Production/{cat}",f"{ROOT}/Assets/Resources/Production",OUT]
    for d in dests:
        os.makedirs(d,exist_ok=True); im.save(f"{d}/{fn}")
    meta_src=f"{ROOT}/Assets/Resources/Production/navy_banner_hd.png.meta"
    if os.path.exists(meta_src):
        txt=open(meta_src).read()
        for d in dests[:2]:
            if not os.path.exists(f"{d}/{fn}.meta"):
                open(f"{d}/{fn}.meta","w").write(re.sub(r"guid: [0-9a-f]+",f"guid: {uuid.uuid4().hex}",txt,count=1))
    a=list(im.getchannel("A").getdata()); opaque=sum(1 for v in a if v==255); semi=sum(1 for v in a if 0<v<255)
    above=(im.height-22+8-0.02*im.height) if not soft else im.height-24
    # palette metrics §3.1
    pur=red=navy=0
    for r,g,b,al in im.getdata():
        if al<200: continue
        hh,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255); deg=hh*360
        if 255<=deg<=330 and s>=0.45 and v>0.25: pur+=1
        if (deg>=345 or deg<=12) and s>0.55 and v>0.40: red+=1
        if 210<=deg<=255 and s>=0.45 and v<=0.55: navy+=1
    pct=lambda n: round(100*n/max(opaque,1),3)
    manifest[name]={"file":fn,"category":cat,"size":[im.width,im.height],"worldHeightUnits":world_h,
      "ppu":128,"pivot":[0.5,0.02],"pxAbovePivot":round(above,1),
      "effectiveDensityPxPerUnit":round(above/world_h,1),"semiAlphaPx":semi,
      "uniqueColours":len(set(p[:3] for p in im.getdata() if p[3]>0)),
      "palettePct":{"vividPurple":pct(pur),"brightRed":pct(red),"vividNavy":pct(navy)},
      "softAlphaGlowException":soft,"status":"HD candidate, pending Neonyne verdict/device; strict final 0"}
    print(name,im.size,"dens",manifest[name]["effectiveDensityPxPerUnit"],"semi",semi,manifest[name]["palettePct"])
    return im

made={}
for sheet,(fn,cols,rows,items) in SHEETS.items():
    im=key(Image.open(f"{SRC}/{fn}")); cw,ch=im.width//cols,im.height//rows
    for i,(name,content_h,world_h,cat) in enumerate(items):
        cell=im.crop(((i%cols)*cw,(i//cols)*ch,(i%cols+1)*cw,(i//cols+1)*ch))
        cell=palette_fix(name,cell)
        made[name]=save(finish(cell,content_h,soft=name in SOFT),name,world_h,cat,soft=name in SOFT)

# --- derived states ---
def variant(base,name,world_h,cat,fn,soft=False):
    im=fn(made[base].copy()); made[name]=save(im,name,world_h,cat,soft=soft)

def night(im):
    px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a: px[x,y]=(int(r*.38+8),int(g*.42+10),int(b*.62+26),a)
    return im
for base,wh in [("alba_table_hd",1.55),("alba_hearth_hd",2.45),("alba_bed_hd",1.75),("alba_door_closed_hd",2.35),("alba_house_hd",3.4)]:
    variant(base,base.replace("_hd","_night_hd"),wh,"Environment/StagingNight",night)
# register closed: cover open pages with dark cover block (derived candidate)
def reg_closed(im):
    d=ImageDraw.Draw(im); w,h=im.size
    d.polygon([(w*.16,h*.52),(w*.48,h*.40),(w*.72,h*.50),(w*.40,h*.64)],fill=(74,42,34,255),outline=(26,16,34,255))
    d.polygon([(w*.22,h*.53),(w*.48,h*.44),(w*.66,h*.51),(w*.40,h*.60)],fill=(96,58,42,255))
    return im
variant("alba_register_desk_hd","alba_register_closed_hd",1.75,"Environment/AlbaInterior",reg_closed)
# mirrored fence/palisade/wall/stairs NE variants
for base,wh,cat in [("fence_gate_hd",2.0,"Environment/Briarford"),("veywatch_palisade_hd",2.1,"Environment/VeywatchApproach"),
                    ("terrace_wall_corner_hd",2.0,"Environment/SanctuaryTerrace"),("terrace_stairs_hd",2.45,"Environment/SanctuaryTerrace"),
                    ("terrace_balustrade_broken_hd",1.75,"Environment/SanctuaryTerrace")]:
    variant(base,base.replace("_hd","_ne_hd"),wh,cat,lambda im:im.transpose(Image.FLIP_LEFT_RIGHT))
# ambient animation frames f2/f3 (shift+scale, hard alpha re-threshold except soft)
for base,wh in [("ambient_steam_hd",1.5),("ambient_hearth_flame_hd",1.5),("ambient_dust_hd",1.5),("ambient_leaves_hd",1.5),("ambient_splash_hd",1.3)]:
    for f,(dx,sc) in enumerate([(6,1.04),(-5,0.96)],start=2):
        def anim(im,dx=dx,sc=sc,base=base):
            nw,nh=round(im.width*sc),round(im.height*sc)
            r=im.resize((nw,nh),Image.LANCZOS); out=Image.new("RGBA",im.size,(0,0,0,0))
            out.alpha_composite(r,((im.width-nw)//2+dx,im.height-nh))
            if base!="ambient_dust_hd": out.putalpha(out.getchannel("A").point(lambda v:255 if v>105 else 0))
            return out
        variant(base,f"{base}_f{f}",wh,"VFX/AmbientStaging",anim,soft=(base=="ambient_dust_hd"))
# grass/banner sway frames
for base,wh,cat in [("grass_tuft_hd",1.3,"Environment/Vegetation"),("navy_banner_hung_hd",2.3,"Environment/RouteGuidance"),("orchard_tree_hd",2.9,"Environment/Vegetation")]:
    def sway(im):
        r=im.rotate(1.6,expand=False,center=(im.width//2,im.height-10),resample=Image.BICUBIC)
        r.putalpha(r.getchannel("A").point(lambda v:255 if v>105 else 0)); return r
    variant(base,base+"_sway",wh,cat,sway)
# interior tiles: floorboards + rug (HD diamond 256x128, centre pivot in catalogue)
random.seed(4)
def diamond_tile(name,base_cols,draw_extra,cat):
    im=Image.new("RGBA",(256,128),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.polygon([(128,2),(254,64),(128,126),(2,64)],fill=base_cols[0]+(255,))
    draw_extra(d)
    # clip to diamond
    mask=Image.new("L",(256,128),0); ImageDraw.Draw(mask).polygon([(128,2),(254,64),(128,126),(2,64)],fill=255)
    im.putalpha(mask); made[name]=save(im,name,1.0,cat)
def boards(d):
    for i in range(-4,9):
        y=i*18; d.line([(0,y+64),(256,y-64)],fill=(74,46,28,255),width=3)
        d.line([(0,y+67),(256,y-61)],fill=(150,104,62,255),width=2)
    for _ in range(700):
        x,y=random.randint(8,248),random.randint(8,120)
        if abs(x-128)/126+abs(y-64)/62<0.98: d.point((x,y),fill=random.choice([(132,90,54,255),(96,62,36,255),(164,118,74,255)]))
diamond_tile("tile_hd_floorboards",[(116,78,46)],boards,"Environment/AlbaInterior")
def rug(d):
    for inset,col in [(14,(122,52,44)),(26,(196,164,116)),(38,(84,64,54)),(52,(150,84,58))]:
        d.polygon([(128,inset//2+4),(256-inset,64),(128,124-inset//2),(inset,64)],outline=col+(255,),width=5)
    for _ in range(500):
        x,y=random.randint(30,226),random.randint(24,104)
        if abs(x-128)/126+abs(y-64)/62<0.9: d.point((x,y),fill=random.choice([(170,120,84,255),(104,70,52,255)]))
diamond_tile("tile_hd_rug",[(104,58,48)],rug,"Environment/AlbaInterior")
# night grade overlay 1024x576 soft
grade=Image.new("RGBA",(1024,576),(18,22,52,150)); d=ImageDraw.Draw(grade)
for i in range(576): d.line([(0,i),(1024,i)],fill=(14+ i//40,18+i//36,48+i//24,138+i//12))
made["night_grade_overlay_hd"]=save(grade,"night_grade_overlay_hd",4.5,"Environment/StagingNight",soft=True)
# F-08 illustrated West map fragment (candidate; parchment, navy route, gold sanctuary, violet front)
mp=Image.new("RGBA",(1024,1024),(226,206,168,255)); d=ImageDraw.Draw(mp); random.seed(9)
for _ in range(6000):
    x,y=random.randint(0,1023),random.randint(0,1023); d.point((x,y),fill=random.choice([(214,192,150,255),(238,220,184,255),(202,178,136,255)]))
d.rectangle([24,24,1000,1000],outline=(90,64,40,255),width=8); d.rectangle([44,44,980,980],outline=(150,116,72,255),width=3)
# corruption front west, fields, river/ford
d.polygon([(44,44),(300,44),(240,520),(330,980),(44,980)],fill=(52,34,78,255))
for _ in range(260):
    x,y=random.randint(55,300),random.randint(55,970); r=random.randint(3,12)
    d.ellipse([x-r,y-r//2,x+r,y+r//2],fill=random.choice([(74,44,110,255),(38,24,62,255),(96,58,132,255)]))
for gx in range(560,960,80):
    for gy in range(560,940,70): d.rectangle([gx,gy,gx+70,gy+58],fill=random.choice([(168,176,104,255),(142,160,92,255),(190,178,110,255)]),outline=(120,128,76,255))
pts=[(180,760),(360,700),(520,640),(660,560),(760,430),(860,300)]
d.line(pts,fill=(70,104,138,255),width=26); d.line(pts,fill=(110,150,180,255),width=12) # river
route=[(210,820),(360,760),(500,700),(620,620),(720,500),(820,380),(900,220)]
d.line(route,fill=(30,42,90,255),width=10)
for x,y in route[::2]: d.polygon([(x,y-16),(x+12,y),(x,y+16),(x-12,y)],fill=(30,42,90,255)); d.line([(x-7,y),(x+7,y)],fill=(193,39,45,255),width=4); d.line([(x,y-7),(x,y+7)],fill=(193,39,45,255),width=4)
places=[("CRATER",210,820),("SANCTUARY",500,700),("CLEARING",620,620),("BRIARFORD",720,500),("MILLOW",820,700),("VEYWATCH",860,300),("ALDENMERE GATE",900,180),("GRAVES",380,430)]
try: font=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",30)
except: font=ImageFont.load_default()
for label,x,y in places:
    gold=label=="SANCTUARY"
    d.ellipse([x-20,y-20,x+20,y+20],fill=(255,217,138,255) if gold else (240,232,210,255),outline=(60,44,30,255),width=5)
    d.polygon([(x,y-30),(x+12,y-6),(x-12,y-6)],fill=(90,64,40,255))
    d.text((x+28,y-16),label,font=font,fill=(52,38,26,255))
d.text((64,64),"WEST",font=font,fill=(240,230,210,255))
made["west_map_fragment_hd"]=save(mp,"west_map_fragment_hd",8.0,"UI/Screens")

json.dump(manifest,open(f"{SW}/manifest.json","w"),indent=1)
print("TOTAL",len(manifest))
