from PIL import Image, ImageDraw
import os, json
OUT=os.path.expanduser("~/workspace/your_files/elyra-uploaded-improved")
# palette
OUTLINE=(43,27,48,255); HAIR=(238,232,245,255); HAIR_S=(196,184,214,255); SKIN=(255,224,196,255)
BLACK=(28,24,38,255); BLACK_L=(52,46,68,255); GOLD=(232,164,52,255); GOLD_L=(255,205,92,255)
PURPLE=(122,52,190,255); PURPLE_D=(78,32,128,255); RED=(216,38,52,255); WHITE=(255,255,255,255)

def frame(direction, kind, idx):
    im=Image.new("RGBA",(96,128),(0,0,0,0)); d=ImageDraw.Draw(im)
    bob = [0,-1,0,-1][idx%4] if kind=="walk" else [0,-1][idx%2]
    sway = [-2,0,2,0][idx%4] if kind=="walk" else 0
    cx=48; foot=112+bob
    back = direction in ("n","ne","nw"); side = direction in ("e","w")
    flip = -1 if direction in ("w","sw","nw") else 1
    face_dx = {"s":0,"se":3,"sw":-3,"e":6,"w":-6,"n":0,"ne":3,"nw":-3}[direction]
    # dress back panels (purple lining)
    d.polygon([(cx-10,foot-42),(cx-22+sway,foot-8),(cx-8,foot-14)],fill=PURPLE_D,outline=OUTLINE)
    d.polygon([(cx+10,foot-42),(cx+22+sway,foot-8),(cx+8,foot-14)],fill=PURPLE,outline=OUTLINE)
    # legs
    lo = [-4,0,4,0][idx%4] if kind=="walk" else 0
    for s,off in [(-1,lo),(1,-lo)]:
        x=cx+s*7+off//2
        d.rectangle([x-4,foot-28,x+4,foot-4],fill=BLACK,outline=OUTLINE)
        d.rectangle([x-4,foot-18,x+4,foot-14],fill=GOLD)  # knee trim
        d.rectangle([x-5,foot-5,x+5,foot-1],fill=BLACK_L,outline=OUTLINE)
        d.line([x-5,foot-1,x+5,foot-1],fill=GOLD,width=2)
    # arms
    ao = [3,0,-3,0][idx%4] if kind=="walk" else 0
    for s,off in [(-1,ao),(1,-ao)]:
        x=cx+s*18
        d.line([cx+s*10,foot-52,x,foot-34+off],fill=BLACK,width=7)
        d.ellipse([x-4,foot-38+off,x+4,foot-30+off],fill=BLACK_L,outline=GOLD)
    # torso/dress
    d.polygon([(cx-13,foot-58),(cx+13,foot-58),(cx+17+sway,foot-24),(cx,foot-18),(cx-17+sway,foot-24)],fill=BLACK,outline=OUTLINE)
    d.line([cx-13,foot-58,cx-17+sway,foot-24],fill=GOLD,width=2)
    d.line([cx+13,foot-58,cx+17+sway,foot-24],fill=GOLD,width=2)
    d.line([cx-17+sway,foot-24,cx,foot-18,cx+17+sway,foot-24],fill=GOLD,width=2)
    if not back:
        # red diamond core/gem (gem, not crystal)
        d.polygon([(cx,foot-50),(cx+7,foot-42),(cx,foot-34),(cx-7,foot-42)],fill=RED,outline=GOLD_L)
        d.point((cx,foot-42),fill=WHITE)
        d.line([cx-12,foot-54,cx,foot-46,cx+12,foot-54],fill=GOLD,width=2)
        d.line([cx-14,foot-30,cx+14,foot-30],fill=GOLD,width=2)
    else:
        d.polygon([(cx,foot-44),(cx+7,foot-32),(cx,foot-24),(cx-7,foot-32)],fill=PURPLE,outline=GOLD)
        d.line([cx,foot-52,cx,foot-44],fill=RED,width=2)
    # head / bob hair
    hy=foot-72
    d.ellipse([cx-16,hy-6,cx+16,hy+26],fill=HAIR,outline=OUTLINE)  # bob mass
    d.rectangle([cx-16,hy+8,cx-10,hy+19],fill=HAIR); d.rectangle([cx+10,hy+8,cx+16,hy+19],fill=HAIR)
    d.line([cx-16,hy+19,cx-10,hy+19],fill=HAIR_S,width=3); d.line([cx+10,hy+19,cx+16,hy+19],fill=HAIR_S,width=3)
    if not back:
        d.ellipse([cx-10+face_dx//2,hy+2,cx+10+face_dx//2,hy+22],fill=SKIN)
        # fringe
        d.polygon([(cx-12,hy+4),(cx+12,hy+4),(cx+6,hy-4),(cx,hy+6),(cx-6,hy-4)],fill=HAIR)
        ex=face_dx
        if side:
            d.ellipse([cx+ex-2,hy+10,cx+ex+3,hy+16],fill=RED)
        else:
            d.ellipse([cx-7+ex,hy+10,cx-3+ex,hy+16],fill=RED)
            d.ellipse([cx+3+ex,hy+10,cx+7+ex,hy+16],fill=RED)
            d.point((cx-5+ex,hy+11),fill=WHITE); d.point((cx+5+ex,hy+11),fill=WHITE)
        d.arc([cx-3+ex,hy+15,cx+3+ex,hy+20],0,180,fill=(180,90,90,255))
    # circlet + red forehead gem + ear units
    d.arc([cx-15,hy-8,cx+15,hy+10],180,360,fill=GOLD,width=3)
    if not back:
        d.polygon([(cx+face_dx,hy-8),(cx+6+face_dx,hy-1),(cx+face_dx,hy+6),(cx-6+face_dx,hy-1)],fill=RED,outline=GOLD_L)
    for s in (-1,1):
        if side and s!=flip: continue
        x=cx+s*15
        d.ellipse([x-4,hy+8,x+4,hy+16],fill=GOLD,outline=OUTLINE)
        d.ellipse([x-2,hy+10,x+2,hy+14],fill=GOLD_L)
    # halo arc (signature, offset like upload)
    d.arc([cx-4,hy-22,cx+26,hy+2],200,340,fill=GOLD,width=3)
    d.arc([cx-4,hy-22,cx+26,hy+2],200,340,fill=GOLD_L,width=1)
    # hanging white crystal drop from halo
    hx,hy2=cx+24,hy-2+bob
    d.polygon([(hx,hy2),(hx+3,hy2+6),(hx,hy2+11),(hx-3,hy2+6)],fill=WHITE,outline=GOLD)
    return im

dirs=["s","se","e","ne","n","nw","w","sw"]
sheet=Image.new("RGBA",(96*6,128*8),(0,0,0,0))
frames=[]
for r,dirn in enumerate(dirs):
    for c,(kind,idx) in enumerate([("idle",0),("idle",1),("walk",0),("walk",1),("walk",2),("walk",3)]):
        f=frame(dirn,kind,idx); sheet.alpha_composite(f,(c*96,r*128))
        name=f"elyra_improved_{dirn}_{kind}_{idx}.png"; f.save(f"{OUT}/frames/{name}"); frames.append(name)
sheet.save(f"{OUT}/elyra-improved-sprite-sheet.png")
# preview: S idle enlarged on white/dark + shards (separate layer shown)
prev=Image.new("RGBA",(900,520),(24,20,36,255)); d=ImageDraw.Draw(prev)
d.rectangle([0,0,450,520],fill=(245,243,248,255))
base=frame("s","idle",0).resize((288,384),Image.NEAREST)
for x0 in (80,530):
    prev.alpha_composite(base,(x0,90))
    # white shards
    for (sx,sy,s) in [(x0-30,150,18),(x0+300,130,24),(x0+285,300,16)]:
        d.polygon([(sx,sy-s),(sx+s//2,sy),(sx,sy+s),(sx-s//2,sy)],fill=WHITE,outline=GOLD)
prev.save(f"{OUT}/elyra-improved-sprite-preview.png")
json.dump({"cell":[96,128],"body":[48,72],"ppu":48,"pivot":[0.5,0.125],"directions":dirs,"frames_per_direction":"idle x2 + walk x4","crystals":"white, separate layer (not baked, shown in preview only)","identity":"uploaded design: white bob, gold halo circlet, red forehead/chest gems, black/gold armour dress, purple lining, ear units","frames":frames},open(f"{OUT}/elyra-improved-sprite.json","w"),indent=2)
print("ok",sheet.size,len(frames))
