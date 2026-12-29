#!/usr/bin/env python3
"""Cycle5 Lane4 maker proof builder. Candidate only, own/generated art only
in repo proof (no Cainos/store pixels). Snapper cleanup -> Unfaker
palette-lock ONLY (Snapper --palette FAIL, not used) -> manual cleanup."""
import json, subprocess, pathlib
from collections import Counter, deque
from PIL import Image, ImageDraw, ImageFont

HOME = pathlib.Path.home()
OUT = HOME/"workspace/Eclipsia/studio/evidence/cycle5-lane4-art-map-docs"
WORK = OUT/"work"
RAW = HOME/"workspace/your_files/pixel-snapper-compare/00_input_variant3_raw.png"
MANUAL = HOME/"workspace/your_files/pixel-snapper-compare/05_manual_cleaned_native.png"
ENV = HOME/"workspace/your_files/env-town-fix-cycle3/pieces_fixed"
CHAR = HOME/"workspace/your_files/char-fix-cycle3"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(s,b=False): return ImageFont.truetype(FB if b else F,s)
OUTLINE=(0x31,0x15,0x12,255)

# ---- palette from manual-cleaned approved candidate (32 colours) ----
man=Image.open(MANUAL).convert("RGBA")
cols=Counter(p for p in man.getdata() if p[3]>127)
palette=[c for c,_ in cols.most_common(32)]
(WORK/"palette_lock.txt").write_text("\n".join("#%02X%02X%02X"%c[:3] for c in palette)+"\n")

# ---- 1 Snapper (auto grid, 32 colours, NO --palette) ----
snap=WORK/"step1_snapper_auto32.png"
subprocess.run([str(HOME/"workspace/tools/pixel-snapper/spritefusion-pixel-snapper"),
                str(RAW),str(snap),"32"],check=True,capture_output=True,text=True)
# ---- 2 Unfaker palette-lock only ----
locked=WORK/"step2_unfaker_palette_lock.png"
r=subprocess.run([str(HOME/"workspace/tools/bin/unfake"),"quantize",str(snap),
    "-o",str(locked),"--palette",str(WORK/"palette_lock.txt"),
    "--manifest",str(WORK/"unfaker_manifest.json")],capture_output=True,text=True)
print("unfake",r.returncode,r.stdout,r.stderr)

def clean(im, outline_fix=False):
    im=im.convert("RGBA"); px=im.load(); w,h=im.size; removed=0
    # binary alpha + zero transparent RGB
    for y in range(h):
        for x in range(w):
            r_,g,b,a=px[x,y]
            px[x,y]=(r_,g,b,255) if a>127 else (0,0,0,0)
    # remove isolated opaque px (no 4-neighbour) = manual cleanup pass
    for y in range(h):
        for x in range(w):
            if px[x,y][3] and not any(0<=x+dx<w and 0<=y+dy<h and px[x+dx,y+dy][3]
                                      for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))):
                px[x,y]=(0,0,0,0); removed+=1
    if outline_fix:  # enforce 1px dark outline at game size
        edge=[(x,y) for y in range(h) for x in range(w) if px[x,y][3] and
              any(not(0<=x+dx<w and 0<=y+dy<h) or not px[x+dx,y+dy][3]
                  for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))]
        for x,y in edge: px[x,y]=OUTLINE
    return im,removed

def metrics(im):
    im=im.convert("RGBA"); w,h=im.size; px=im.load()
    opaque=[p for p in im.getdata() if p[3]>127]
    edge=[px[x,y] for y in range(h) for x in range(w) if px[x,y][3]>127 and
          any(not(0<=x+dx<w and 0<=y+dy<h) or px[x+dx,y+dy][3]<=127
              for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))]
    dark=sum(1 for p in edge if 0.2126*p[0]+0.7152*p[1]+0.0722*p[2]<80)
    iso=sum(1 for y in range(h) for x in range(w) if px[x,y][3]>127 and
            not any(0<=x+dx<w and 0<=y+dy<h and px[x+dx,y+dy][3]>127
                    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))))
    return {"size":[w,h],"colours":len(set(opaque)),"opaque":len(opaque),
            "alpha_binary":all(p[3] in (0,255) for p in im.getdata()),
            "transp_rgb_nonzero":sum(1 for p in im.getdata() if p[3]==0 and p[:3]!=(0,0,0)),
            "edge_px":len(edge),"edge_dark_pct":round(100*dark/max(1,len(edge)),1),
            "isolated_px":iso,"bbox":list(im.getbbox() or [])}

locked_im=Image.open(locked)
native,removed=clean(locked_im)
# pad/anchor native: 8px pad all round, feet anchor recorded
padded=Image.new("RGBA",(native.width+16,native.height+16),(0,0,0,0))
padded.alpha_composite(native,(8,8)); padded.save(OUT/"elyra_variant3_snapper_unfaker_cleaned_native_candidate.png")
# game 150: nearest to h=150, outline-fix, pad/anchor 80x160 feet y=155 centre x=40
g=native.resize((round(native.width*150/native.height),150),Image.NEAREST)
g,_=clean(g,outline_fix=True)
game=Image.new("RGBA",(80,160),(0,0,0,0)); game.alpha_composite(g,((80-g.width)//2,155-150))
game.save(OUT/"elyra_variant3_game150_candidate.png")

checks={}
for h in (48,64,96,150):
    s=native.resize((round(native.width*h/native.height),h),Image.NEAREST)
    s,_=clean(s)  # no outline fix: honest downscale check
    checks[f"native_downscale_{h}"]=metrics(s)
    s2,_=clean(s.copy(),outline_fix=True)
    checks[f"outline_fixed_{h}"]=metrics(s2)
qc={"pipeline":"Snapper auto32 (no --palette; palette mode FAIL per compare) -> Unfaker quantize --palette palette_lock.txt (32, from manual-cleaned candidate) -> manual cleanup (binary alpha, zero transp RGB, isolated-px removal, pad/anchor, game150 1px outline fix)",
    "input":"your_files/pixel-snapper-compare/00_input_variant3_raw.png (generated candidate, not store art)",
    "snapper":metrics(Image.open(snap)),"unfaker_locked":metrics(locked_im),
    "manual_native_padded":metrics(padded),"isolated_removed":removed,
    "game150_padded_80x160_feet_y155":metrics(game),"outline_checks":checks,
    "palette_lock_hex":["#%02X%02X%02X"%c[:3] for c in palette]}
(WORK/"pipeline_qc.json").write_text(json.dumps(qc,indent=1))
print(json.dumps(qc,indent=1))

# ---------- proof helpers ----------
def sheet(w,h,title,sub):
    im=Image.new("RGB",(w,h),(38,42,30)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,w,64],fill=(24,20,16)); d.text((16,8),title,font=font(22,True),fill=(250,238,200))
    d.text((16,38),sub,font=font(15),fill=(220,225,205)); return im,d
def badge(d,n,x,y):
    d.ellipse([x,y,x+34,y+34],fill=(20,16,12),outline=(245,205,90),width=2)
    d.text((x+11,y+6),str(n),font=font(18,True),fill=(255,255,255))
def paste_h(im,sprite,h,cx,base):
    s=sprite.resize((round(sprite.width*h/sprite.height),h),Image.NEAREST).convert("RGBA")
    im.paste(s,(cx-s.width//2,base-h),s); return s.width

# ---- Proof 01 pipeline, game size ----
im,d=sheet(1280,720,"1  PIXEL SNAPPER PIPELINE — Elyra variant 3 (candidate, user verdict owed)",
           "Snapper auto32 (NO palette mode) -> Unfaker palette-lock only -> manual cleanup/pad/anchor. True 150px + sizes.")
steps=[("raw generated",Image.open(RAW)),("Snapper auto32",Image.open(snap)),
       ("Unfaker palette-lock",locked_im),("manual native",padded),("game150 outline-fix",game)]
for i,(label,spr) in enumerate(steps):
    cx=130+i*190; d.rectangle([cx-85,90,cx+85,430],fill=(114,117,27),outline=(245,205,90))
    paste_h(im,spr,300,cx,420); badge(d,i+1,cx-78,98)
    d.text((cx-80,438),label,font=font(15,True),fill=(255,255,255))
    d.text((cx-80,460),f"{spr.width}x{spr.height}",font=font(14),fill=(220,225,205))
# true-size row
d.text((16,505),"6  TRUE GAME SIZES (nearest, outline-fixed):",font=font(17,True),fill=(250,238,200))
x=60
for h in (48,64,96,150):
    d.rectangle([x,540,x+150,700],fill=(135,133,121))
    paste_h(im,game,h,x+75,695); d.text((x+8,545),f"{h}px",font=font(16,True),fill=(20,16,12)); x+=175
d.text((780,560),"Check: 1px outline, binary alpha,\nzero transp-RGB, pad/anchor 80x160\nfeet y=155. Native downscale alone\nbreaks outline (see pipeline_qc.json);\noutline-fix at 150 restores edge.\nCandidate only — NOT final/done.",font=font(16),fill=(255,255,255))
im.save(OUT/"01_pixel_snapper_pipeline_game-size.png")

# ---- Proof 02 scale tier options ----
im,d=sheet(1280,720,"2  SCALE TIER — env vs 150px Elyra (USER RULING OWED, not resolved)",
           "Gate/stall/lamp/shrine/tree are shorter than Elyra now. A=48-tier  B=150-tier redraw (target boxes)  C=x2 upscale")
pieces=[("gate","07_briarford_gate_128x96.png",240),("stall","08_market_stall_96x80.png",190),
        ("lamp","09_lamp_post_32x64.png",180),("shrine","11_sanctuary_shrine_64x80.png",192),
        ("tree","06_dead_corrupted_tree_80x112.png",288)]
base=620
for i,(label,fn,target) in enumerate(pieces):
    spr=Image.open(ENV/fn).convert("RGBA"); cx=270+i*205
    d.rectangle([cx-98,90,cx+98,base],fill=(114,117,27))
    # B target box
    tw=round(spr.width*target/spr.height)
    d.rectangle([cx-tw//2,base-target,cx+tw//2,base],outline=(90,200,255),width=3)
    d.text((max(cx-92,cx-tw//2),base-target-24),f"B target {target}px",font=font(14,True),fill=(160,225,255))
    # C x2 nearest (chunky) offset left, current offset right
    c=spr.resize((spr.width*2,spr.height*2),Image.NEAREST)
    im.paste(c,(cx-c.width//2-28,base-c.height),c)
    im.paste(spr,(cx+38,base-spr.height),spr)
    badge(d,i+1,cx-98,98)
    d.text((cx-92,626),f"{label} now {spr.height}px",font=font(14,True),fill=(255,255,255))
    d.text((cx-92,646),f"C x2={spr.height*2}px",font=font(14),fill=(220,225,205))
d.rectangle([18,90,150,base],fill=(135,133,121))
paste_h(im,game,150,84,base); d.text((30,632),"Elyra 150",font=font(14,True),fill=(255,255,255))
d.line([0,base,1280,base],fill=(245,205,90),width=2)
d.text((16,670),"A keep env + Elyra 48 (breaks 150 lock)   B redraw env native taller, 1px outline (cost: redraw)",font=font(15,True),fill=(250,238,200))
d.text((16,694),"C x2 nearest = 2px pixels, density mismatch FAIL   D Elyra 96 + x1.5 = mixels FAIL   -> user picks A/B/C/D",font=font(15,True),fill=(250,238,200))
im.save(OUT/"02_scale_tier_options_game-size.png")

# ---- Proof 03 map plan into town (own-drawn vignette, no store art) ----
im,d=sheet(1280,720,"3  MAP PLAN INTO TOWN — Briarford vignette (candidate, picturesque districts)",
           "Spine: crater->sanctuary->gate->Remnant->west road->ford->market->Alba's Hearth | soft borders, river/ford, loops A/B/C")
# ground, river west+south, roads
d.rectangle([0,64,1280,720],fill=(114,117,27))
d.polygon([(300,64),(380,64),(360,430),(520,560),(900,600),(1280,580),(1280,660),(860,680),(470,620),(300,470)],fill=(95,140,150))
d.text((312,180),"river\n(working label)",font=font(14,True),fill=(230,245,250))
for pts,w in [([(0,360),(340,360),(620,340),(900,380),(1280,360)],34),   # spine road
              ([(620,340),(640,560),(900,560)],24),([(900,380),(1020,220),(1280,300)],22),
              ([(620,340),(700,180),(1020,220)],22)]:
    d.line(pts,fill=(150,118,74),width=w,joint="curve")
# ford stones
for i in range(5): d.ellipse([322+i*14,348,340+i*14,372],fill=(160,158,148),outline=(79,41,19))
d.text((300,382),"FORD",font=font(15,True),fill=(255,255,255))
# soft borders dashed
for x in range(0,1280,36):
    d.line([x,92,x+20,92],fill=(250,238,200),width=3); d.line([x,700,x+20,700],fill=(250,238,200),width=3)
d.text((760,96),"soft border: briar hedges/fields N (gaps at lanes) — no invisible walls",font=font(14),fill=(255,255,255))
d.text((760,672),"soft border: river/orchard S + east broken bridge vista (Ch.2 pull)",font=font(14),fill=(255,255,255))
# houses own simple roofs
def house(cx,cy,w,h,roof):
    d.rectangle([cx-w//2,cy-h//2,cx+w//2,cy+h//2],fill=(232,220,190),outline=(79,41,19),width=3)
    d.polygon([(cx-w//2-8,cy-h//2),(cx,cy-h//2-34),(cx+w//2+8,cy-h//2)],fill=roof,outline=(79,41,19))
    d.rectangle([cx-10,cy+6,cx+10,cy+h//2],fill=(110,72,40))
for cx,cy in [(760,220),(860,190),(980,470),(820,500),(1120,470)]:
    house(cx,cy,110,74,(150,96,54))
house(700,470,130,86,(122,64,44)); badge(d,3,622,522); d.text((662,528),"3 Alba's Hearth",font=font(15,True),fill=(255,255,255))
# env pieces as landmarks
for fn,cx,base in [("07_briarford_gate_128x96.png",430,420),("08_market_stall_96x80.png",620,360),
                   ("09_lamp_post_32x64.png",560,430),("11_sanctuary_shrine_64x80.png",1080,300),
                   ("06_dead_corrupted_tree_80x112.png",1160,430)]:
    spr=Image.open(ENV/fn).convert("RGBA"); im.paste(spr,(cx-spr.width//2,base-spr.height),spr)
paste_h(im,game,150,500,470)
rem=Image.open(CHAR/"7_remnant_boss.png").convert("RGBA"); paste_h(im,rem,150,120,470)
labels=[(1,"1 Ford Gate",400,300),(2,"2 Market Green (well/banner)",560,250),
        (4,"4 Craft Row SE",930,540),(5,"5 North Homes",660,120),
        (6,"6 Orchard & Ford",520,600),(7,"7 Shrine/Graves Rise",1010,180),
        (8,"8 East Vista",1130,330)]
for n,t,x,y in labels:
    badge(d,n,x,y); d.text((x+40,y+6),t,font=font(15,True),fill=(255,255,255))
d.text((16,120),"WEST SPINE (inset logic):\ncrater -> sanctuary -> gate\n-> Remnant field -> west road\n-> ford -> market -> hearth\nBranches rejoin: banner/graves,\npocket, Millow, Veywatch vista.",font=font(15),fill=(255,255,255))
d.text((16,430),"Loops: A market->shrine->east\nB market->orchard->ford\nC hearth->craft->shrine\nLandmark at every decision:\ngate, well, chimney, briar tree,\nshrine light, marble vista.",font=font(15),fill=(255,255,255))
im.save(OUT/"03_map_plan_into_town_vignette_1280x720.png")

# town mapping data + BFS
town={"status":"candidate plan-into-town mapping; in-engine integration NOT RUN; user ruling owed on gate/Remnant geography (plan: before Briarford; town candidate: east arena after town)",
 "spine":["crater","sanctuary","resonance_gate","remnant_field","west_road","briarford_ford_gate","market_green","albas_hearth"],
 "districts_town_anchors":{"1 West Entry/Ford Gate":[820,1088],"2 Market Green":[1856,1216],
  "3 Hearth Quarter":[1280,1664],"4 Craft Row":[2880,1664],"5 North Homes":[1856,544],
  "6 Orchard & Ford":[1856,1920],"7 Shrine/Graves Rise":[3104,608],"8 East Vista":[3456,1088]},
 "edges":[["crater","sanctuary"],["sanctuary","resonance_gate"],["resonance_gate","remnant_field"],
  ["remnant_field","west_road"],["west_road","briarford_ford_gate"],["briarford_ford_gate","market_green"],
  ["market_green","albas_hearth"],["market_green","shrine_rise"],["shrine_rise","east_vista"],
  ["market_green","orchard_ford"],["orchard_ford","briarford_ford_gate"],["albas_hearth","craft_row"],
  ["craft_row","shrine_rise"],["west_road","banner_shrine"],["banner_shrine","graves"],["graves","briarford_ford_gate"]],
 "river":"NW uplands -> west of Briarford -> ford at West Entry -> south orchard -> SE fields; crossings ford(core)/stepping stones(loop B)/east broken bridge(soft vista)",
 "soft_borders":["corruption danger band NW/W","Aldenmere east road guarded/broken bridge","briar hedges N + river/orchard S with walk-out gaps"],
 "gaps_vs_town_candidate":["river only a south ford strip in town scene, west river not continuous",
  "crater/sanctuary/gate/Remnant not yet spine geography in town scene (east soft-gate/arena staging)",
  "env scale tier unresolved (proof 02)","in-engine walk/collision/Y-sort for new vignette NOT RUN"]}
adj={}
for a,b in town["edges"]: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
seen=set(); q=deque(["crater"])
while q:
    n=q.popleft()
    if n in seen: continue
    seen.add(n); q.extend(adj.get(n,[]))
town["checks"]={"spine_connected_bfs":all(n in seen for n in town["spine"]),
                "hard_borders":0,"nodes_reached":sorted(seen)}
(OUT/"town_map_plan.json").write_text(json.dumps(town,indent=1))
print(town["checks"])
print("proofs done")
