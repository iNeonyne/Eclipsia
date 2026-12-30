#!/usr/bin/env python3
"""Lane7 cleanup/palette/grade/proof only. Art: image-gen sheets in raw/ + KEEP candidates."""
import os, json, csv, shutil, math
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
import numpy as np

ROOT=os.path.expanduser("~/workspace/your_files/iso-all-2026-12-30/lane7-ui-daynight")
YF=os.path.expanduser("~/workspace/your_files")
def P(*a): return os.path.join(ROOT,*a)
def font(s=20,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,s)
    return ImageFont.load_default()

def key_magenta(im):
    im=im.convert("RGBA"); a=np.array(im).astype(np.int16)
    r,g,b=a[...,0],a[...,1],a[...,2]
    # magenta distance: high r,b low g
    d=np.minimum(r,b)-g
    alpha=np.where(d>90,0,np.where(d>35,255-(d-35)*255//55,255)).astype(np.uint8)
    out=np.array(im); out[...,3]=alpha
    # despill magenta fringe
    spill=(d>20)&(alpha>0)
    out[...,0]=np.where(spill,np.minimum(out[...,0],out[...,1]+40),out[...,0])
    out[...,2]=np.where(spill,np.minimum(out[...,2],out[...,1]+40),out[...,2])
    return Image.fromarray(out,"RGBA")

def mute(im,sat=0.86):
    rgb=im.convert("RGBA"); a=rgb.split()[3]
    rgb=ImageEnhance.Color(rgb.convert("RGB")).enhance(sat).convert("RGBA"); rgb.putalpha(a); return rgb

def split_grid(path,cols,rows,names,outdir,size=None,pad_frac=0.04):
    im=key_magenta(Image.open(path)); W,H=im.size; cw,ch=W//cols,H//rows; made=[]
    for i,name in enumerate(names):
        c,r=i%cols,i//cols
        cell=im.crop((c*cw,r*ch,(c+1)*cw,(r+1)*ch))
        bbox=cell.split()[3].getbbox()
        if bbox: cell=cell.crop(bbox)
        cell=mute(cell)
        try:
            from scipy import ndimage as _ndi
            _a=np.array(cell); _lab,_n=_ndi.label(_a[...,3]>10)
            if _n>1:
                _sizes=_ndi.sum(_a[...,3]>10,_lab,range(1,_n+1))
                _keep=np.zeros(_n+1,bool); _keep[1:]=_sizes>=25
                _a[~_keep[_lab],3]=0; cell=Image.fromarray(_a)
        except ImportError: pass
        if size:
            s=size[0] if isinstance(size,tuple) else size
            canvas=Image.new("RGBA",(s,s),(0,0,0,0))
            inner=int(s*(1-2*pad_frac)); cell.thumbnail((inner,inner),Image.LANCZOS)
            canvas.alpha_composite(cell,((s-cell.width)//2,(s-cell.height)//2)); cell=canvas
        cell.save(P(outdir,name)); made.append(name)
    return made

raw={f:P("raw",f) for f in os.listdir(P("raw")) if f.endswith(".webp")}
icon_sheet=[v for k,v in raw.items() if "icon-sprite" in k][0]
port_sheet=[v for k,v in raw.items() if "portrait" in k][0]
prop_sheet=[v for k,v in raw.items() if "prop" in k][0]

# 01 icons new custom 96 + 32
icon_names=["icon_bowl.png","icon_banner.png","icon_elyra.png","icon_blade_crystal.png",
 "icon_status_poison.png","icon_status_burn.png","icon_status_frost.png","icon_status_stun.png"]
split_grid(icon_sheet,4,2,icon_names,"01-icons",96)
split_grid(icon_sheet,4,2,[n.replace(".png","_32.png") for n in icon_names],"01-icons",32)
# KEEP prior custom icons
for f in os.listdir(f"{YF}/ch1-vfx-ui-audio/ui"):
    if f.startswith("icon_"): shutil.copy(f"{YF}/ch1-vfx-ui-audio/ui/{f}",P("01-icons","keep_"+f))
for f in os.listdir(f"{YF}/cycle2-ui/icons"):
    shutil.copy(f"{YF}/cycle2-ui/icons/{f}",P("01-icons","keep_cycle2_"+f))
# Cainos 107 manifest only (raw store PNGs NOT copied)
lib=os.path.expanduser("~/workspace/assets-library/cainos-pixel-art-icon-pack-rpg/extracted")
rows=[]
for dp,_,fs in os.walk(lib):
    for f in sorted(fs):
        if f.endswith(".png"):
            rel=os.path.relpath(os.path.join(dp,f),lib)
            rows.append([rel.split(os.sep)[0],os.path.splitext(f)[0],"32x32","KEEP","assets-library/cainos-pixel-art-icon-pack-rpg/extracted/"+rel.replace(os.sep,"/")])
rows.sort()
with open(P("01-icons","cainos_107_manifest.csv"),"w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["category","name","size","verdict","source_path_do_not_commit_raw"]); w.writerows(rows)
print("cainos icons",len(rows))

# 02 HUD KEEP, 03 menus KEEP, 04 touch KEEP
ui=f"{YF}/ch1-vfx-ui-audio/ui"
for f in ["hud_hp_bar.png","hud_hp_fill.png","hud_stamina_bar.png","hud_stamina_fill.png","hud_minimap_frame.png"]:
    shutil.copy(f"{ui}/{f}",P("02-hud","keep_"+f))
for f in ["hud_dialogue_box.png"]:
    shutil.copy(f"{ui}/{f}",P("03-menus","keep_"+f))
shutil.copy(f"{YF}/cycle2-ui/03_panels_dialogue_inventory_updater_1280x720.png",P("03-menus","keep_panels_proof_1280x720.png"))
shutil.copy(f"{YF}/cycle2-ui/01_hud_1280x720.png",P("02-hud","keep_hud_layout_1280x720_DO-NOT-COMMIT-cainos-icons.png"))
for f in ["hud_btn_atk.png","hud_btn_atk_pressed.png","hud_btn_atk_cooldown.png","hud_btn_dash.png",
          "hud_btn_dash_pressed.png","hud_btn_dash_cooldown.png","hud_joystick_base.png","hud_joystick_knob.png"]:
    shutil.copy(f"{ui}/{f}",P("04-touch","keep_"+f))

# 05 portraits refresh 256
port_names=["portrait_elyra.png","portrait_alba.png","portrait_smith.png","portrait_elder.png","portrait_maren.png","portrait_nia.png"]
split_grid(port_sheet,3,2,port_names,"05-portraits",256,pad_frac=0.01)
for n in ["elyra","alba","smith","elder"]:
    shutil.copy(f"{ui}/portrait_{n}.png",P("05-portraits",f"variant_prev_portrait_{n}.png"))

# props split (no fixed square; trim)
prop_names=["window_dark.png","window_lit.png","lantern_off.png","lantern_on.png",
            "forge_glow.png","hearth_glow.png","crystal_cluster.png","window_arched_lit.png"]
im=key_magenta(Image.open(prop_sheet)); W,H=im.size; cw,ch=W//4,H//2
props={}
for i,name in enumerate(prop_names):
    c,r=i%4,i//4; cell=im.crop((c*cw,r*ch,(c+1)*cw,(r+1)*ch))
    bbox=cell.split()[3].getbbox(); cell=mute(cell.crop(bbox))
    props[name]=cell
# normalize pairs to same height
def norm(cell,h):
    w=max(1,round(cell.width*h/cell.height)); return cell.resize((w,h),Image.LANCZOS)
props["window_dark.png"]=norm(props["window_dark.png"],192); props["window_lit.png"]=norm(props["window_lit.png"],192)
props["window_arched_lit.png"]=norm(props["window_arched_lit.png"],192)
props["lantern_off.png"]=norm(props["lantern_off.png"],160); props["lantern_on.png"]=norm(props["lantern_on.png"],160)
props["forge_glow.png"]=norm(props["forge_glow.png"],192); props["hearth_glow.png"]=norm(props["hearth_glow.png"],192)
props["crystal_cluster.png"]=norm(props["crystal_cluster.png"],160)
for n in ["window_dark.png","window_lit.png","window_arched_lit.png"]: props[n].save(P("07-lit-windows",n))
for n in ["lantern_off.png","lantern_on.png"]: props[n].save(P("08-lantern-pools",n))
for n in ["forge_glow.png","hearth_glow.png"]: props[n].save(P("09-forge-hearth",n))
props["crystal_cluster.png"].save(P("10-crystal-glow","crystal_cluster.png"))

# glow pools: script radial, #C6A740, iso ellipse 2:1
def pool(w=256,alpha=150,color=(198,167,64)):
    h=w//2; y,x=np.mgrid[0:h,0:w]
    d=np.sqrt(((x-w/2)/(w/2))**2+((y-h/2)/(h/2))**2)
    a=np.clip(1-d,0,1)**1.8*alpha
    out=np.zeros((h,w,4),np.uint8); out[...,0],out[...,1],out[...,2]=color; out[...,3]=a.astype(np.uint8)
    return Image.fromarray(out,"RGBA")
pool(256,150).save(P("08-lantern-pools","pool_warm_256x128.png"))
pool(384,140).save(P("09-forge-hearth","pool_forge_hearth_384x192.png"))
pool(256,120).save(P("10-crystal-glow","pool_crystal_256x128.png"))  # ground pool stays #C6A740 per lock
pool(192,130).save(P("07-lit-windows","pool_window_spill_192x96.png"))
# emissive-only overlays: bright pixels of lit sprites, for ungraded additive layer
def emissive(cell,thr=150):
    a=np.array(cell).astype(np.int16); lum=a[...,:3].max(axis=2)
    m=(lum>thr)&(a[...,3]>0); out=np.zeros_like(np.array(cell)); src=np.array(cell)
    out[m]=src[m]; return Image.fromarray(out,"RGBA")
emissive(props["window_lit.png"]).save(P("07-lit-windows","window_lit_emissive.png"))
emissive(props["window_arched_lit.png"]).save(P("07-lit-windows","window_arched_lit_emissive.png"))
emissive(props["lantern_on.png"],170).save(P("08-lantern-pools","lantern_on_emissive.png"))
emissive(props["forge_glow.png"],160).save(P("09-forge-hearth","forge_emissive.png"))
emissive(props["hearth_glow.png"],160).save(P("09-forge-hearth","hearth_emissive.png"))
emissive(props["crystal_cluster.png"],170).save(P("10-crystal-glow","crystal_emissive.png"))

# 06 grades: params + LUT 256x256 (16x16 tiles, Godot-style) + apply
GRADES={
 "dawn": dict(tint=(255,214,170),mul=0.92,sat=0.88,lift=(18,10,14),toward=None,amt=0.0),
 "day":  dict(tint=(255,255,255),mul=1.0,sat=1.0,lift=(0,0,0),toward=None,amt=0.0),
 "dusk": dict(tint=(255,178,120),mul=0.80,sat=0.85,lift=(16,8,20),toward=(58,36,72),amt=0.18),
 "night":dict(tint=(165,185,240),mul=0.64,sat=0.74,lift=(18,24,46),toward=(18,26,58),amt=0.32),
}
def grade_arr(a,g):
    x=a.astype(np.float32)
    lum=x.mean(axis=2,keepdims=True); x=lum+(x-lum)*g["sat"]
    x=x*np.array(g["tint"],np.float32)/255.0*g["mul"]
    if g["toward"] is not None:
        x=x*(1-g["amt"])+np.array(g["toward"],np.float32)*g["amt"]*(1-x/255.0)
    x=x+np.array(g["lift"],np.float32)*(1-x/255.0)
    return np.clip(x,0,255)
def grade_img(im,name):
    a=np.array(im.convert("RGB")); return Image.fromarray(grade_arr(a,GRADES[name]).astype(np.uint8))
for name,g in GRADES.items():
    lut=np.zeros((256,256,3),np.uint8)
    for by in range(16):
        for bx in range(16):
            b=by*16+bx
            tile=np.zeros((16,16,3),np.float32)
            tile[...,0]=np.arange(16)[None,:]*17; tile[...,1]=np.arange(16)[:,None]*17; tile[...,2]=b*17
            lut[by*16:(by+1)*16,bx*16:(bx+1)*16]=grade_arr(tile,g).astype(np.uint8)
    Image.fromarray(lut).save(P("06-grades",f"lut_{name}_256.png"))
    print(name,"lut min",int(lut.min()),"max",int(lut.max()))
json.dump({k:{kk:(list(vv) if isinstance(vv,tuple) else vv) for kk,vv in v.items()} for k,v in GRADES.items()},
          open(P("06-grades","grades.json"),"w"),indent=2)
with open(P("06-grades","daynight_grade.gdshader"),"w") as fh:
    fh.write("""// Candidate: apply to world CanvasLayer only. HUD/telegraph/portraits unshaded above.
// LUT 256x256, 16x16 tiles (blue = tile index). Lerp lut_a->lut_b by cycle t.
shader_type canvas_item;
uniform sampler2D lut_a : filter_linear, repeat_disable;
uniform sampler2D lut_b : filter_linear, repeat_disable;
uniform float blend : hint_range(0.0, 1.0) = 0.0;
vec3 apply_lut(sampler2D lut, vec3 c) {
    float b = clamp(c.b, 0.0, 0.999) * 15.0;
    float b0 = floor(b); float f = b - b0;
    vec2 tile0 = vec2(mod(b0, 16.0), floor(b0 / 16.0));
    vec2 tile1 = vec2(mod(b0 + 1.0, 16.0), floor((b0 + 1.0) / 16.0));
    vec2 rg = clamp(c.rg, 0.0, 0.999) * (15.0 / 256.0) + 0.5 / 256.0;
    vec3 c0 = texture(lut, (tile0 * 16.0) / 256.0 + rg).rgb;
    vec3 c1 = texture(lut, (tile1 * 16.0) / 256.0 + rg).rgb;
    return mix(c0, c1, f);
}
void fragment() {
    vec4 tex = texture(TEXTURE, UV);
    vec3 graded = mix(apply_lut(lut_a, tex.rgb), apply_lut(lut_b, tex.rgb), blend);
    COLOR = vec4(graded, tex.a);
}
""")

# 11 night shadow fade: copy masks KEEP + fade table
for f in os.listdir(f"{YF}/shadow-help/masks"):
    shutil.copy(f"{YF}/shadow-help/masks/{f}",P("11-night-shadow","keep_"+f))
fade={"dawn":{"cast_len_x_height":0.55,"cast_alpha":0.24,"contact_alpha":0.25},
      "day":{"cast_len_x_height":0.34,"cast_alpha":0.32,"contact_alpha":0.25},
      "dusk":{"cast_len_x_height":0.50,"cast_alpha":0.27,"contact_alpha":0.25},
      "night":{"cast_len_x_height":0.34,"cast_alpha":0.13,"contact_alpha":0.22,"lamp_wedge":True},
      "rain":{"cast_alpha":0.15},"snow":{"cast_alpha":0.20,"cast_color":"#4A4E63"}}
json.dump(fade,open(P("11-night-shadow","shadow_fade.json"),"w"),indent=2)

# ---- proofs ----
base=Image.open(f"{YF}/iso-slice-v3/proof_slice_day_1280x720.png").convert("RGB")
# crop centre band to reduce baked HUD of slice proof, then scale to 1280x720
scene=base.crop((0,90,1280,630)).resize((1280,720),Image.LANCZOS)
telegraph=Image.open(f"{YF}/ch1-vfx-ui-audio/vfx/frames/23_telegraph_diamond_4_peak.png").convert("RGBA")
elyra_icon=Image.open(P("01-icons","icon_elyra.png")).convert("RGBA")

def hud_overlay(canvas):
    hp=Image.open(P("02-hud","keep_hud_hp_bar.png")); fill=Image.open(P("02-hud","keep_hud_hp_fill.png"))
    st=Image.open(P("02-hud","keep_hud_stamina_bar.png")); sfill=Image.open(P("02-hud","keep_hud_stamina_fill.png"))
    canvas.alpha_composite(elyra_icon.resize((72,72)),(18,14))
    canvas.alpha_composite(hp.resize((320,60)),(96,16)); canvas.alpha_composite(fill.resize((280,25)),(116,33))
    canvas.alpha_composite(st.resize((280,40)),(96,80)); canvas.alpha_composite(sfill.resize((240,15)),(116,92))
    mm=Image.open(P("02-hud","keep_hud_minimap_frame.png")); canvas.alpha_composite(mm.resize((128,128)),(1136,14))
    joy=Image.open(P("04-touch","keep_hud_joystick_base.png")); knob=Image.open(P("04-touch","keep_hud_joystick_knob.png"))
    canvas.alpha_composite(joy.resize((150,150)),(26,544)); canvas.alpha_composite(knob.resize((74,74)),(64,582))
    atk=Image.open(P("04-touch","keep_hud_btn_atk.png")); dash=Image.open(P("04-touch","keep_hud_btn_dash.png"))
    canvas.alpha_composite(atk.resize((144,144)),(1108,548)); canvas.alpha_composite(dash.resize((104,104)),(1004,588))
    for i,n in enumerate(icon_names[:4]):
        ic=Image.open(P("01-icons",n)); canvas.alpha_composite(ic.resize((48,48)),(96+i*54,124))
    return canvas

def add_glows(canvas,night=True):
    if not night: return canvas
    spots=[(300,470,256),(640,430,320),(980,480,256),(640,300,192)]
    for x,y,w in spots:
        p=pool(w,150); canvas.alpha_composite(p,(x-w//2,y-w//4))
    for name,x,y,h in [("lantern_on.png",330,360,110),("lantern_on.png",950,370,110),
                       ("window_lit.png",705,235,86),("window_arched_lit.png",905,260,86),
                       ("forge_glow.png",150,430,130),("hearth_glow.png",1120,430,130),
                       ("crystal_cluster.png",905,520,96)]:
        sp=props[name]; sp2=norm(sp,h); canvas.alpha_composite(sp2,(x-sp2.width//2,y))
    return canvas

stats={}
for name in ["day","night"]:
    c=grade_img(scene,name).convert("RGBA")
    c=add_glows(c,night=(name=="night"))
    # RED telegraph + Elyra ungraded above grade (lock: read all grades)
    tg=telegraph.copy(); tg.thumbnail((220,220)); c.alpha_composite(tg,(530,500))
    c=hud_overlay(c)
    d=ImageDraw.Draw(c); d.rectangle([0,690,1280,720],fill=(24,16,12,255))
    d.text((16,696),f"LANE7 {name.upper()} candidate - HUD/RED/Elyra ungraded - pools #C6A740 - final0 Gate0/18",font=font(17),fill=(243,235,217))
    c.convert("RGB").save(P(f"proof_{name}_1280x720.png"))
    a=np.array(grade_img(scene,name)).astype(float)
    stats[name]={"scene_min":int(a.min()),"scene_mean":round(float(a.mean()),1),
                 "pure_black_px":int((a.max(axis=2)==0).sum())}
print(stats)

# 4-grade strip + shadow fade + icons/portraits/props sheet (1280 wide)
strip=Image.new("RGB",(1280,720),(24,16,12)); d=ImageDraw.Draw(strip)
for i,name in enumerate(["dawn","day","dusk","night"]):
    g=grade_img(scene.crop((180,60,1100,580)),name).resize((312,300))
    x=8+i*318; strip.paste(g,(x,40))
    tg=telegraph.copy(); tg.thumbnail((130,130)); strip.paste(tg,(x+90,210),tg)
    ei=elyra_icon.resize((56,56)); strip.paste(ei,(x+12,52),ei)
    d.text((x+8,10),name.upper(),font=font(24),fill=(243,235,217))
    d.text((x+8,346),f"cast a={fade[name]['cast_alpha']} len={fade[name]['cast_len_x_height']}xH",font=font(16),fill=(220,205,180))
# shadow fade row: ellipse cast alpha per grade on graded ground
for i,name in enumerate(["dawn","day","dusk","night"]):
    x=8+i*318; g=grade_img(Image.new("RGB",(312,120),(114,117,27)),name); strip.paste(g,(x,400))
    ov=Image.new("RGBA",(312,120),(0,0,0,0)); od=ImageDraw.Draw(ov)
    L=int(200*fade[name]["cast_len_x_height"]/0.55)
    od.polygon([(156,95),(156-L,95-L//2),(156-L+70,95-L//2),(226,95)],fill=(57,22,10,int(255*fade[name]["cast_alpha"]/0.32*0.9)))
    od.ellipse([116,82,196,108],fill=(56,23,13,int(255*fade[name]["contact_alpha"])))
    strip.paste(Image.alpha_composite(g.convert("RGBA"),ov).convert("RGB"),(x,400))
    d.text((x+8,526),f"{name} shadow",font=font(16),fill=(243,235,217))
d.text((16,560),"RED telegraph + Elyra icon ungraded in all 4 grades. Night: no pure black (lift in LUT), cast fades 0.32->0.13, contact stays.",font=font(18),fill=(243,235,217))
d.text((16,592),"Pools #C6A740 additive, max 8 real PointLight2D, rest fake. Laigter normals near lamps (QC83), SpriteFusion secondary (76).",font=font(18),fill=(220,205,180))
d.text((16,640),"Candidate only. Final 0, Gate 0/18. No self-QC. Listening/device/FPS/touch NOT RUN.",font=font(18),fill=(255,200,140))
strip.save(P("proof_grades_shadow_1280x720.png"))

# UI sheet: icons 96+32, portraits, props on/off
sheet=Image.new("RGB",(1280,720),(36,26,20)); d=ImageDraw.Draw(sheet)
d.text((16,10),"LANE7 UI candidate: new custom icons (96 + 32 read) | portraits refresh | lit props",font=font(22),fill=(243,235,217))
for i,n in enumerate(icon_names):
    x=16+i*156; ic=Image.open(P("01-icons",n)); sheet.paste(ic,(x+20,48),ic)
    ic32=Image.open(P("01-icons",n.replace(".png","_32.png"))); sheet.paste(ic32,(x+52,152),ic32)
    d.text((x,190),n.replace("icon_","").replace(".png","")[:16],font=font(14),fill=(220,205,180))
for i,n in enumerate(port_names):
    x=16+i*208; p=Image.open(P("05-portraits",n)).resize((192,192)); sheet.paste(p,(x,228),p)
    d.text((x+8,424),n.replace("portrait_","").replace(".png",""),font=font(17),fill=(243,235,217))
prop_show=["window_dark.png","window_lit.png","lantern_off.png","lantern_on.png","forge_glow.png","hearth_glow.png","crystal_cluster.png","window_arched_lit.png"]
for i,n in enumerate(prop_show):
    x=16+i*156; sp=norm(props[n],170); sheet.paste(sp,(x+(140-sp.width)//2,460),sp)
    d.text((x,636),n.replace(".png","")[:18],font=font(13),fill=(220,205,180))
sheet.save(P("proof_ui_sheet_1280x720.png"))
json.dump(stats,open(P("proof_stats.json"),"w"),indent=2)
print("done")
