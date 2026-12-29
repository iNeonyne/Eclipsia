#!/usr/bin/env python3
"""Ch1 areas gameplay schematics — candidate planning evidence, NOT in-engine.
Grey simple layout support only (Playbooks 147/148). No map build."""
from PIL import Image, ImageDraw, ImageFont
import math, os
OUT = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(s, b=False): return ImageFont.truetype(FB if b else F, s)
BG=(238,238,236); INK=(35,35,38); GREY=(150,150,152); LG=(205,205,203); MG=(175,175,173)
DG=(105,105,108); ROAD=(222,218,205); GOLD=(180,145,60); RED=(200,40,40); PUR=(120,80,160); BLUE=(70,120,190); WARM=(235,200,130)

def wrap(d, text, f, w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur+" "+wd).strip()
        if d.textlength(t, font=f) <= w: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def text(d, xy, s, f, fill=INK, w=None, lh=None, align="left"):
    x,y = xy; lh = lh or int(f.size*1.25)
    lines = wrap(d,s,f,w) if w else s.split("\n")
    for ln in lines:
        xx = x if align=="left" else x - d.textlength(ln,font=f)/2
        d.text((xx,y), ln, font=f, fill=fill); y += lh
    return y

def badge(d, cx, cy, n, r=26, fill=INK):
    d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=fill, outline=(255,255,255), width=3)
    d.text((cx,cy), str(n), font=font(r+6,True), fill=(255,255,255), anchor="mm")

def arrow(d, p1, p2, fill=DG, w=4, dash=False):
    if dash:
        L=math.hypot(p2[0]-p1[0],p2[1]-p1[1]); steps=int(L//18)
        for i in range(steps):
            if i%2: continue
            a=(p1[0]+(p2[0]-p1[0])*i/steps, p1[1]+(p2[1]-p1[1])*i/steps)
            b=(p1[0]+(p2[0]-p1[0])*(i+1)/steps, p1[1]+(p2[1]-p1[1])*(i+1)/steps)
            d.line([a,b], fill=fill, width=w)
    else:
        d.line([p1,p2], fill=fill, width=w)
    ang=math.atan2(p2[1]-p1[1],p2[0]-p1[0])
    for da in (2.7,-2.7):
        d.line([p2,(p2[0]+18*math.cos(ang+da),p2[1]+18*math.sin(ang+da))], fill=fill, width=w)

# ---------- 1. Bubble graph ----------
def bubble():
    W,H=1900,1150; im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    text(d,(50,35),"CHAPTER 1 — BUBBLE GRAPH  (gameplay flow, candidate)",font(40,True))
    text(d,(50,90),"Spine 1→6 wide-linear · branches A–E optional, loop/rejoin, never required · soft gating, no borders · pure travel at 4.5 m/s",font(25),DG)
    nodes=[
        (1,"CRATER","wake · move\nattack · dash",250,470,150),
        (2,"SANCTUARY","rest/save\nDawnbrand resonance",560,380,140),
        (3,"GATE","causeway · interact\nambush · analysis",850,500,130),
        (4,"REMNANT","boss arena\nphases 66/33%",1130,380,150),
        (5,"RESONANCE","road opens\nshortcut back",1400,500,130),
        (6,"BRIARFORD","town · meal/register\nclose",1680,400,165),
    ]
    branches=[
        ("A","Millow","Second Bowl\ncarry/deliver",640,820),
        ("B","Veywatch","scouts/register\ndefer dialogue",1620,185),
        ("C","Banner Shrine","optional fight/\ninspect",1010,830),
        ("D","Graves","inspect/lore\nNames Tomas Sold",300,820),
        ("E","Corruption pocket","danger band\nreward, no flag",1380,820),
    ]
    # edges spine
    for i in range(len(nodes)-1):
        a,b=nodes[i],nodes[i+1]
        arrow(d,(a[3]+a[5]-10,a[4]),(b[3]-b[5]+10,b[4]),DG,6)
    edge_labels=[("41 m · ~9 s\nmeet Nia/Maren",405,625),("29 m · ~7 s\nnaming beat",705,625),
                 ("31 m · ~7 s\ncompanions at edge",990,625),("31 m · ~7 s\nautosave after boss",1265,625),
                 ("46 m · ~10 s\nrooftops sightline",1540,625)]
    for s,x,y in edge_labels: text(d,(x,y),s,font(21),DG,align="center")
    # branch edges dashed
    pairs=[(1,0),(5,1),(3,2),(0,3),(4,4)]  # node idx -> branch idx (approx rejoin)
    # draw from nearest spine node to branch and back arrow offset
    src=[5,5,2,0,4]
    for bi,(letter,name,desc,bx,by) in enumerate(branches):
        n=nodes[src[bi]]
        arrow(d,(n[3],n[4]+n[5]-8),(bx,by-78),GREY,4,dash=True)
        arrow(d,(bx+55,by-78),(n[3]+55,n[4]+n[5]-8),GREY,3,dash=True)
    for n,name,desc,cx,cy,r in nodes:
        d.ellipse([cx-r,cy-r*0.72,cx+r,cy+r*0.72], fill=LG, outline=DG, width=4)
        badge(d,cx-r+38,cy-r*0.72+38,n,30)
        text(d,(cx+14,cy-52),name,font(30,True),INK,align="center")
        text(d,(cx,cy-8),desc,font(23),INK,align="center")
    for letter,name,desc,bx,by in branches:
        d.rounded_rectangle([bx-150,by-78,bx+150,by+78],26,fill=(248,248,246),outline=GREY,width=3)
        badge(d,bx-112,by-40,letter,24,GREY)
        text(d,(bx+22,by-58),name,font(26,True),INK,align="center")
        text(d,(bx,by-14),desc,font(22),DG,align="center")
    text(d,(50,1035),"Gate types:  2→3 naming/companions · 3 sealed interactable walk-around · 5 resonance opens road (visible change) · 6 meal gated naming+remnant, early visit = defer dialogue only.   Schematic, not in-engine. Gate 1A 0/18.",font(22),DG,w=1800)
    im.save(f"{OUT}/1_bubble_graph_numbered.png")

# ---------- 2. Top-down schematic ----------
def topdown():
    W,H=1900,1200; im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    text(d,(50,32),"CHAPTER 1 — TOP-DOWN SCHEMATIC  (grey, simple — layout support only)",font(38,True))
    text(d,(50,82),"Candidate planning evidence, NOT in-engine, NOT old map.  North up · iso camera yaw ~45° · scale bar below · Elyra 1.7 m",font(24),DG)
    # world x -15..235 (250m), z -62..62 (124m) -> px
    def X(wx): return 60 + (wx+15)/275*1780
    def Y(wz): return 150 + (62-wz)/124*880   # north (+z) up
    def rect(cx,cz,w,h,fill,outline=DG,lw=3):
        d.rounded_rectangle([X(cx-w/2),Y(cz+h/2),X(cx+w/2),Y(cz-h/2)],18,fill=fill,outline=outline,width=lw)
    # ground wash + branch zones
    rect(122,0,275,124,(228,228,224),GREY,2)
    for cx,cz,w,h,lab in [(68,-44,30,18,"A Millow"),(210,44,34,20,"B Veywatch"),(102,-44,30,18,"C Banner Shrine"),
                          (28,-44,30,18,"D Graves"),(136,-42,30,18,"E Corruption")]:
        rect(cx,cz,w,h,(240,238,232),GREY,2)
        text(d,(X(cx),Y(cz)-14),lab,font(22,True),DG,align="center")
    # road
    road=[(0,0),(15,0),(42,-4),(55,-8),(72,0),(84,4),(98,0),(116,-4),(132,2),(148,6),(168,2),(182,0),(200,0)]
    d.line([(X(x),Y(z)) for x,z in road], fill=ROAD, width=26, joint="curve")
    d.line([(X(x),Y(z)) for x,z in road], fill=GREY, width=2)
    # branch paths dashed
    for pts in [[(190,-24),(130,-38),(84,-44),(68,-44)],[(202,26),(210,40)],[(102,-18),(102,-36)],
                [(24,-14),(28,-36)],[(140,-4),(136,-34)],[(148,10),(96,30),(58,4)]]:
        for i in range(len(pts)-1):
            arrow(d,(X(pts[i][0]),Y(pts[i][1])),(X(pts[i+1][0]),Y(pts[i+1][1])),GREY,3,dash=True)
    text(d,(X(102),Y(34)),"shortcut 5→2 (opens after resonance)",font(21),DG,align="center")
    # areas
    areas=[(1,"CRATER",15,0,38,30),(2,"SANCTUARY",55,-8,26,22),(3,"GATE",84,4,20,16),
           (5,"RESONANCE",148,6,22,18),(6,"BRIARFORD",202,0,72,58)]
    for n,name,cx,cz,w,h in areas:
        rect(cx,cz,w,h,LG if n!=6 else (198,198,195))
        badge(d,X(cx-w/2)+30,Y(cz+h/2)+32,n,26)
        text(d,(X(cx)+48,Y(cz+h/2)+14),name,font(23,True),INK,align="center")
    # arena circle
    cx,cz,r=116,-4,16
    d.ellipse([X(cx-r),Y(cz+r),X(cx+r),Y(cz-r)],fill=(210,205,205),outline=DG,width=4)
    d.ellipse([X(cx-11),Y(cz+11),X(cx+11),Y(cz-11)],outline=PUR,width=3)
    badge(d,X(cx-r)+30,Y(cz+r)+30,4,26)
    text(d,(X(cx)+20,Y(cz+r)+12),"REMNANT",font(23,True),INK,align="center")
    text(d,(X(cx),Y(cz)-12),"flat floor\nRED telegraphs",font(21),RED,align="center")
    # landmarks / markers
    def mark(wx,wz,s,col=INK,dy=-34):
        d.ellipse([X(wx)-7,Y(wz)-7,X(wx)+7,Y(wz)+7],fill=col,outline=(255,255,255),width=2)
        text(d,(X(wx),Y(wz)+dy),s,font(20,True),col,align="center")
    mark(2,0,"spawn ▶",BLUE,-40); mark(15,11,"broken rim",DG,16); mark(28,-8,"solo fight",RED,18)
    mark(36,-2,"Nia+Maren",BLUE,18); mark(55,-8,"shrine light",GOLD,20); mark(84,4,"arch",DG,20)
    mark(90,-4,"ambush",RED,18); mark(148,6,"crystal gate",BLUE,20)
    # Briarford districts
    for lab,dx,dz in [("shrine terrace",-2,15),("plaza/well",-16,4),("market",8,10),("inn/Alba meal",16,-6),
                      ("shop",-4,-14),("barn/orchard",24,14),("ford",-26,-18),("well-house",24,-20)]:
        mark(202+dx,dz,lab,DG,-36 if dz>=0 else 16)
    # simple building blocks grey
    for dx,dz,w,h in [(-24,16,10,6),(14,20,10,6),(26,4,10,8),(-24,-6,10,6),(24,-14,10,6)]:
        rect(202+dx,dz,w,h,(185,185,182),GREY,1)
    # compass + scale
    d.ellipse([1760,150,1850,240],outline=DG,width=3)
    arrow(d,(1805,228),(1805,162),INK,4); text(d,(1805,132),"N",font(28,True),INK,align="center")
    sx=X(0); ex=X(50)
    d.line([(sx,1085),(ex,1085)],fill=INK,width=6)
    for wx in (0,10,20,30,40,50):
        d.line([(X(wx),1072),(X(wx),1098)],fill=INK,width=3)
        text(d,(X(wx),1105),f"{wx} m",font(20),INK,align="center")
    text(d,(50,1148),"Route ~178 m spine centre-to-centre · pure travel ~40 s + beats · streaming seams at 3 / 5 / town edge · placeholder cast only · candidate ≠ final",font(22),DG)
    im.save(f"{OUT}/2_topdown_schematic_numbered.png")

# ---------- 3. Gameplay flow strip ----------
def flow():
    W,H=1900,1250; im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    text(d,(50,32),"CHAPTER 1 — GAMEPLAY FLOW BY AREA  (player verbs, candidate)",font(38,True))
    text(d,(50,82),"One new verb per beat · companions non-combat, never a fail state · autosave never mid-aggro · death → sanctuary",font(24),DG)
    rows=[
        (1,"CRATER","MOVE → ATTACK → DASH","wake · solo Remnant Soldier · RED telegraph dodge · inspect optional\nquest: survive/reach rim → meet Nia+Maren (found dialogue)"),
        (2,"SANCTUARY","INTERACT / REST","heal·repair·save·skills · Dawnbrand resonance unlock · naming choice\nno enemies inside · respawn anchor · optional companion talk"),
        (3,"GATE","INTERACT + SKILL","sealed arch walk-around/refusal · causeway ambush (rusher+caster)\nDawnbrand trial · hit-to-reveal analysis, bestiary outside combat"),
        (4,"REMNANT","BOSS COMBAT","phases 66%/33% · spear-rib circles + Banner Lash sector · core window\ncompanions at edge call warnings · death resets boss, keeps progress"),
        (5,"RESONANCE","ACTIVATE / OPEN","resonance interact opens road (visible change) · shortcut to sanctuary\ncalm beat, no new verb · rooftops sightline to Briarford"),
        (6,"BRIARFORD","EXPLORE → MEAL → CLOSE","plaza/market/inn/shop/ford · NPC routes · Alba first meal + register\nnight close autosave · then optional Second Bowl carry/deliver/push/sit"),
    ]
    y=140
    for n,name,verb,desc in rows:
        d.rounded_rectangle([50,y,1850,y+158],20,fill=(248,248,246),outline=GREY,width=3)
        badge(d,115,y+79,n,38)
        text(d,(180,y+22),name,font(34,True))
        text(d,(180,y+70),verb,font(27,True),BLUE)
        text(d,(760,y+28),desc,font(25),INK,w=1050)
        if n<6: arrow(d,(115,y+160),(115,y+178),DG,5)
        y+=178
    im.save(f"{OUT}/3_gameplay_flow_numbered.png")

if __name__=="__main__":
    bubble(); topdown(); flow(); print("done")
