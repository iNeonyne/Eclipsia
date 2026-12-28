#!/usr/bin/env python3
"""SPEC-aligned extras F-01..F-08. Run after make_ui.py; appends manifest."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
OUT=os.path.expanduser('~/workspace/your_files/ch1-ui-production')
exec(open(os.path.join(OUT,'make_ui.py')).read().split('manifest=')[0])  # helpers+glyphs

def bar_shape(d,w,h,inset=0):
    c=18; return [(c+inset,inset),(w-inset,inset),(w-c-inset,h-inset),(inset,h-inset)]
man=json.load(open(os.path.join(OUT,"ui_manifest.json")))
have={a["id"] for a in man["assets"]}
def save2(img,name,kind,note="",border=None):
    img.save(os.path.join(OUT,name))
    if name[:-4] not in have:
        e={"id":name[:-4],"file":name,"kind":kind,"size":list(img.size),"note":note}
        if border: e["sprite_border_lrtb"]=border
        man["assets"].append(e)
    return img

# F-01 locked states (desat + lock glyph; reason text is UI-side)
def lock_overlay(img):
    img=ImageEnhance.Color(img).enhance(0.15); img=ImageEnhance.Brightness(img).enhance(0.6)
    d=ImageDraw.Draw(img)
    d.arc([92,86,164,158],start=180,end=360,fill=GOLD_L,width=13)
    d.rounded_rectangle([84,128,172,196],radius=12,fill=GOLD,outline=GOLD_D,width=5)
    d.ellipse([118,146,138,166],fill=INK); d.rectangle([124,158,132,182],fill=INK)
    return img
for name,g in BUTTONS:
    save2(lock_overlay(button(g)),name+"_locked.png","hud_button_locked",
          "SPEC F-01: Skill2/3=CRYSTAL UPGRADE, Ult=CH.8, Form hidden in Ch1; reason label required beside icon")
save2(button(g_interact),"btn_interact.png","hud_button","F-01 interact button")
for st,suf in (("pressed","_pressed"),("disabled","_disabled")):
    save2(button(g_interact,st),"btn_interact"+suf+".png","hud_button","")

# F-01 bar extras: shield overlay, low frame, repair cost tick, ult locked fill
img=canvas(640,72); d=ImageDraw.Draw(img)
d.polygon(pts([(27,9),(622,9),(611,63),(18,63)]),fill=(255,238,190,190))
d.line(pts([(27,9),(622,9),(611,63),(18,63),(27,9)]),fill=GOLD_L,width=S(4),joint="curve")
save2(fin(img,640,72),"bar_hp_shield_overlay.png","bar_overlay","shield segment over HP fill, clip by shield fraction",[40,12,40,12])
img=canvas(640,72); d=ImageDraw.Draw(img)
d.line(pts(bar_shape(d,640,72,2)+[bar_shape(d,640,72,2)[0]]),fill=(255,240,200,255),width=S(8),joint="curve")
save2(fin(img,640,72),"bar_hp_low_pulse_frame.png","bar_overlay","LOW <=30% pulse frame (warm white-gold, not telegraph coral); pair with LOW label",[40,12,40,12])
img=canvas(32,80); d=ImageDraw.Draw(img)
d.polygon(pts([(16,4),(28,26),(20,26),(20,76),(12,76),(12,26),(4,26)]),fill=GOLD_L,outline=GOLD_D)
save2(fin(img,32,80),"bar_repair_cost_tick.png","bar_marker","place at 25-energy cost point on repair bar; READY label when >=25")
img=canvas(640,64); d=ImageDraw.Draw(img)
d.polygon(pts(bar_shape(d,640,64,9)),fill=(96,92,110,255))
for x in range(60,620,56): d.line(pts([(x,56),(x+30,8)]),fill=(70,66,84,255),width=S(9))
save2(fin(img,640,64),"bar_ult_locked_fill.png","bar_fill","Ch1 locked gauge (hatched grey, greyscale-readable) + CH.8 label",[40,12,40,12])

# F-01 objective line plate + sanctuary-safe indicator; F-06 enemy bar
def plate2(w,h,name,note,border,fill=(13,17,30,225)):
    img=canvas(w,h); d=ImageDraw.Draw(img)
    d.rounded_rectangle([S(6),S(6),S(w-6),S(h-6)],radius=S(22),fill=fill)
    d.rounded_rectangle([S(6),S(6),S(w-6),S(h-6)],radius=S(22),outline=GOLD_D,width=S(8))
    d.rounded_rectangle([S(16),S(16),S(w-16),S(h-16)],radius=S(15),outline=GOLD,width=S(3))
    if h>=180: d.line(pts([(44,h-34),(w-44,h-34)]),fill=GOLD,width=S(7))
    cr=13 if h>=180 else 8
    for x,y in ((34,34),(w-34,34),(34,h-34),(w-34,h-34)): diamond(d,x,y,cr,cr+5,WHT,outline=GOLD_D,width=3)
    save2(fin(img,w,h),name+".png","plate",note,border)
plate2(900,110,"objective_line_plate","F-01 objective text backing, 9-slice",[48,36,48,36])
img=canvas(192,192); d=ImageDraw.Draw(img)
d.ellipse([S(16),S(16),S(176),S(176)],fill=(46,36,18,235),outline=GOLD,width=S(9))
gg=canvas(256,256); g_sanctuary(ImageDraw.Draw(gg))
img.alpha_composite(gg.resize((150*SS,150*SS),Image.LANCZOS),(21*SS,21*SS))
save2(fin(img,192,192),"icon_sanctuary_safe.png","icon","F-01 safe indicator: gold=safe + SANCTUARY label")
img=canvas(256,40); d=ImageDraw.Draw(img)
d.rounded_rectangle([S(3),S(3),S(253),S(37)],radius=S(10),fill=INK,outline=GOLD_D,width=S(5))
save2(fin(img,256,40),"bar_enemy_frame.png","bar_frame","F-06 enemy/analysis indicator frame",[24,12,24,12])
img=canvas(256,40); d=ImageDraw.Draw(img)
d.rounded_rectangle([S(8),S(8),S(248),S(32)],radius=S(8),fill=CRY)
save2(fin(img,256,40),"bar_enemy_fill.png","bar_fill","clip by HP fraction; analysis state = outline colour + label",[24,12,24,12])

# F-02 dialogue controls + backlog; F-03 menus; F-04 sanctuary; F-05 cards
plate2(1100,640,"dialogue_backlog_panel","F-02 backlog panel 9-slice",[64,48,64,48])
plate2(720,120,"menu_button_plate","F-03/F-04 menu+service button 9-slice (pressed = tint 0.85 + scale .98)",[48,36,48,36])
plate2(900,200,"save_slot_plate","F-03 save slot; empty/occupied/corrupt = label+icon state",[56,44,56,44])
plate2(1100,700,"sanctuary_menu_panel","F-04 sanctuary panel 9-slice",[64,52,64,52])
plate2(1400,520,"card_plate","F-05 chapter/unlock/complete card 9-slice, icon slot centre-top",[72,56,72,56])
plate2(1200,150,"boss_nameplate","F-05/F-06 boss intro nameplate; corruption-violet edge is in bar_boss, text white",[56,40,56,40])
# toggles + slider
for on,name in ((True,"toggle_on"),(False,"toggle_off")):
    img=canvas(160,88); d=ImageDraw.Draw(img)
    d.rounded_rectangle([S(6),S(6),S(154),S(82)],radius=S(38),fill=(74,54,20,255) if on else PLATE,outline=GOLD if on else GOLD_D,width=S(7))
    cx=112 if on else 48
    d.ellipse([S(cx-30),S(14),S(cx+30),S(74)],fill=GOLD_L if on else CRY_SH,outline=GOLD_D,width=S(5))
    crystal(d,cx,44,11,19)
    save2(fin(img,160,88),name+".png","control","label beside toggle always (never colour/state alone)")
img=canvas(640,64); d=ImageDraw.Draw(img)
d.rounded_rectangle([S(8),S(22),S(632),S(42)],radius=S(10),fill=INK,outline=GOLD_D,width=S(5))
save2(fin(img,640,64),"slider_track.png","control","9-slice",[32,16,32,16])
img=canvas(96,96); d=ImageDraw.Draw(img)
d.ellipse([S(10),S(10),S(86),S(86)],fill=PLATE2,outline=GOLD,width=S(8)); crystal(d,48,48,15,26)
save2(fin(img,96,96),"slider_knob.png","control","")

# small glyph icons 128 (F-02/F-04/F-06/F-07): draw in 256 box, downscale
def small(name,fn,note):
    img=canvas(256,256); fn(ImageDraw.Draw(img))
    save2(fin(img,128,128),name+".png","icon",note)
def disc(d): d.ellipse([S(28),S(28),S(228),S(228)],fill=PLATE2,outline=GOLD,width=S(9))
small("icon_skip",lambda d:(disc(d),d.polygon(pts([(84,76),(140,128),(84,180)]),fill=WHT),d.polygon(pts([(132,76),(188,128),(132,180)]),fill=GOLD_L)),"F-02 skip (labelled)")
small("icon_auto",lambda d:(disc(d),d.polygon(pts([(98,76),(172,128),(98,180)]),fill=WHT),d.arc([S(58),S(58),S(198),S(198)],start=300,end=200,fill=GOLD,width=S(11))),"F-02 auto-play (labelled)")
small("icon_backlog",lambda d:(disc(d),[d.line(pts([(78,y),(178,y)]),fill=WHT,width=S(13)) for y in (92,128,164)]),"F-02 backlog (labelled)")
small("icon_close",lambda d:(disc(d),d.line(pts([(88,88),(168,168)]),fill=WHT,width=S(18)),d.line(pts([(168,88),(88,168)]),fill=WHT,width=S(18))),"close/back")
small("icon_heal",lambda d:(disc(d),d.line(pts([(128,72),(128,184)]),fill=GOLD_L,width=S(30)),d.line(pts([(72,128),(184,128)]),fill=GOLD_L,width=S(30))),"F-04 heal service")
small("icon_save",lambda d:(disc(d),crystal(d,128,118,34,58),d.line(pts([(76,196),(180,196)]),fill=GOLD,width=S(14))),"F-04/F-07 save = crystal set down")
small("icon_skills_tree",lambda d:(disc(d),crystal(d,128,80,18,30),crystal(d,80,168,15,25),crystal(d,176,168,15,25),d.line(pts([(128,108),(86,146)]),fill=GOLD,width=S(9)),d.line(pts([(128,108),(170,146)]),fill=GOLD,width=S(9))),"F-04/F-08 crystal upgrade")
small("icon_reset",lambda d:(disc(d),d.arc([S(66),S(66),S(190),S(190)],start=320,end=230,fill=WHT,width=S(15)),d.polygon(pts([(66,86),(104,66),(98,110)]),fill=GOLD_L)),"F-04 respec/reset")
small("icon_fast_travel",lambda d:(disc(d),g_sanctuary(d) if False else None,crystal(d,128,128,26,46),d.arc([S(58),S(58),S(198),S(198)],start=300,end=240,fill=GOLD,width=S(11))),"F-04 fast travel (Ch1 single-node locked honestly)")
small("icon_radiance",lambda d:(disc(d),g_skill1(d)),"F-07 Radiance element (warm white-gold)")
small("icon_corruption",lambda d:(d.ellipse([S(28),S(28),S(228),S(228)],fill=(30,16,51,255),outline=PUR_L,width=S(9)),
    d.line(pts([(128,52),(104,112),(146,140),(118,204)]),fill=(214,120,255,255),width=S(13),joint="curve")),"F-07 corruption rift - NOT an element, never in element row")
small("icon_material_shards",lambda d:(disc(d),crystal(d,96,140,24,42),crystal(d,152,112,20,36),crystal(d,128,168,17,30)),"F-07 Shards material")
small("icon_material_core",lambda d:(disc(d),diamond(d,128,128,52,66,GOLD,outline=GOLD_L,width=6),crystal(d,128,128,24,40)),"F-07 Resonant Core")
small("icon_material_filament",lambda d:(disc(d),[d.arc([S(70+i*18),S(60),S(150+i*18),S(196)],start=90,end=270,fill=GOLD_L,width=S(8)) for i in range(3)]),"F-07 Divine Filament")
# status icons shape-first
small("status_shield",lambda d:(disc(d),d.polygon(pts([(128,58),(182,82),(182,140),(128,200),(74,140),(74,82)]),fill=CRY,outline=GOLD_D)),"F-06 shield status")
small("status_analysis",lambda d:(disc(d),d.ellipse([S(62),S(84),S(194),S(172)],outline=WHT,width=S(13)),d.ellipse([S(110),S(110),S(146),S(146)],fill=GOLD_L)),"F-06 analysis status")
small("status_burn",lambda d:(disc(d),d.polygon(pts([(128,52),(168,124),(150,196),(106,196),(88,124)]),fill=(255,150,70,255),outline=GOLD_D)),"F-06 burn (icon-only Ch1)")
small("status_mark",lambda d:(disc(d),diamond(d,128,128,44,58,GOLD,outline=GOLD_L,width=6),d.line(pts([(128,92),(128,140)]),fill=INK,width=S(16)),d.ellipse([S(120),S(150),S(136),S(166)],fill=INK)),"F-06 mark: gold diamond + ! (no red; icon-only Ch1)")
small("status_slow",lambda d:(disc(d),d.line(pts([(128,128),(128,76)]),fill=WHT,width=S(14)),d.line(pts([(128,128),(164,148)]),fill=GOLD_L,width=S(14)),d.ellipse([S(64),S(64),S(192),S(192)],outline=CRY,width=S(10))),"F-06 slow (icon-only Ch1)")
small("status_freeze",lambda d:(disc(d),[d.line(pts([(128+math.cos(math.radians(k*60))*58,128+math.sin(math.radians(k*60))*58),(128-math.cos(math.radians(k*60))*58,128-math.sin(math.radians(k*60))*58)]),fill=CRY,width=S(12)) for k in range(3)]),"F-06 freeze (icon-only Ch1)")
# F-08 tree nodes
for name,fill,ring in (("tree_node_locked",(70,66,84,255),GOLD_D),("tree_node_available",PLATE2,GOLD_L),("tree_node_owned",(74,54,20,255),GOLD)):
    img=canvas(160,160); d=ImageDraw.Draw(img)
    diamond(d,80,80,66,74,fill,outline=ring,width=8); crystal(d,80,80,22,38)
    save2(fin(img,160,160),name+".png","tree_node","F-08 Should; state also labelled in UI")
plate2(1200,900,"map_panel_plate","F-08 Should map frame; illustrated West fragment is separate art",[64,56,64,56])

# F-03 logo + app icon. Display face: Liberation Serif Bold (SIL OFL 1.1,
# licence in font/LICENSE.txt) -- NOT DejaVu (QC-UI-AUDIO #4/#6). Filled gold
# letters with navy-black outline: readable on dark title backdrop AND white.
SERIF_BOLD="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_BOLD="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
def draw_logo(w=1600,h=460):
    img=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(img)
    word="ECLIPSIA"; size=215
    font=ImageFont.truetype(SERIF_BOLD,size)
    tracking=26
    widths=[d.textlength(ch,font=font) for ch in word]
    total=sum(widths)+tracking*(len(word)-1)
    x=(w-total)/2; y=h//2+38
    for ch,cw in zip(word,widths):
        d.text((x,y),ch,font=font,anchor="lm",fill=GOLD,stroke_width=10,stroke_fill=INK)
        # pale-gold top sheen pass, offset up, clipped look via thin re-draw
        d.text((x,y-3),ch,font=font,anchor="lm",fill=GOLD_L,stroke_width=0)
        d.text((x,y),ch,font=font,anchor="lm",fill=GOLD,stroke_width=10,stroke_fill=INK)
        x+=cw+tracking
    # white crystal above wordmark centre + gold rule through it
    d.line([(w//2-430,86),(w//2-70,86)],fill=GOLD,width=7)
    d.line([(w//2+70,86),(w//2+430,86)],fill=GOLD,width=7)
    gg=canvas(256,256); crystal(ImageDraw.Draw(gg),128,128,40,70)
    img.alpha_composite(fin(gg,150,150),(w//2-75,11))
    d.line([(w//2-430,h-42),(w//2+430,h-42)],fill=GOLD,width=6)
    diamond(ImageDraw.Draw(img),w//2,h-42,14,20,WHT,outline=GOLD_D,width=3)
    return img
save2(draw_logo(),"logo_eclipsia.png","logo","F-03 wordmark: filled gold + navy outline + white crystal; proof on dark+light in preview_logo_proof.png; no character")
img=Image.new("RGBA",(1024,1024),(13,17,30,255)); d=ImageDraw.Draw(img)
gg=canvas(256,256); g_sanctuary(ImageDraw.Draw(gg))
img.alpha_composite(fin(gg,820,820),(102,90))
d.rounded_rectangle([24,24,1000,1000],radius=180,outline=GOLD,width=18)
save2(img,"app_icon_1024.png","app_icon","F-03 shrine/white-crystal motif, no character")

# F-07 damage-number atlas: digits + crit, white & gold rows, cell 96x128
atlas=Image.new("RGBA",(96*11,128*2),(0,0,0,0)); d=ImageDraw.Draw(atlas)
font=ImageFont.truetype(SANS_BOLD,104)
for row,(col) in enumerate([(255,255,255,255),(245,214,140,255)]):
    for i,ch in enumerate("0123456789!"):
        d.text((i*96+48,row*128+64),ch,font=font,anchor="mm",fill=col,stroke_width=8,stroke_fill=INK)
save2(atlas,"damage_numbers_atlas.png","font_atlas","F-07 cells 96x128, row0 normal white, row1 crit gold, '!' crit suffix; Liberation Sans Bold (OFL)")

man["spec_alignment"]="SPEC F-01..F-09 (F-08 Should partial: nodes+map frame; F-09 font = Liberation Sans/Serif SIL OFL 1.1, font/ + FONT-README.md)"
man["filtering_decision"]="AA UI tier: BILINEAR + mipmaps in Unity (filterMode=1 installed UI .meta); world pixel sprites point/PPU48. QC-UI-AUDIO #7."
man["purple_rule"]="Purple = corruption only: bar_boss, marker_boss, icon_corruption (+ pale white-violet ult fill per SPEC F-01, locked-grey in Ch1). No purple UI trim."
json.dump(man,open(os.path.join(OUT,"ui_manifest.json"),"w"),indent=1)
print("total UI assets:",len(man["assets"]))
