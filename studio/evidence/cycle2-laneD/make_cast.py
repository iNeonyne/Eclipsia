#!/usr/bin/env python3
"""Lane D cycle2: whole-sprite Cainos-fit cast candidates. Procedural, no parts/layers in output."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, os, math
OUT=os.path.expanduser("~/workspace/your_files/cycle2-characters"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,)
# Cainos exact hexes (style sheet) + muted cloth/skin extensions in same value band
OL=C("#311512"); OL2=C("#4F2913"); WOOD=C("#5A3B27"); WOODL=C("#836A4D"); WOODD=C("#4F2913")
STONE=C("#868579"); STONED=C("#665F58"); STONEL=C("#AAA79D"); GRASS=C("#72751B"); LEAF=C("#606215"); LEAFL=C("#888431")
SKIN=C("#D9A583"); SKIND=C("#B57E5E"); SKINL=C("#EFC39F")
CREAM=C("#C6C4BB"); APRON=C("#AAA79D"); OLIVE=C("#6B6D17"); OLIVED=C("#575112")
RUST=C("#8A4B32"); RUSTD=C("#65331F"); TEAL=C("#4E6B62"); TEALD=C("#374F47")
NAVY=C("#3A4058"); NAVYD=C("#2A2F42"); GOLD=C("#C6A740"); GOLDD=C("#957D3A")
PURP=C("#5B3A7A"); PURPD=C("#3E2757"); PURPL=C("#9B6FC4"); CRYS=C("#E8E4F2"); CRYSD=C("#B9AED6")
HAIRB=C("#5B3923"); HAIRBD=C("#3E2716"); GREYH=C("#98968E"); GREYHD=C("#767469"); BLACKC=C("#38323E")
STEEL=C("#8E8C81"); STEELD=C("#5F554C"); STEELL=C("#C6C4BB")

def canvas(w,h): 
    im=Image.new("RGBA",(w,h),(0,0,0,0)); return im,ImageDraw.Draw(im)
def poly(d,pts,col): d.polygon(pts,fill=col)
def ell(d,box,col): d.ellipse(box,fill=col)
def rect(d,box,col): d.rectangle(box,fill=col)
def line(d,pts,col,w=2): d.line(pts,fill=col,width=w)
def shade_poly(d,pts,col,dark,light):
    poly(d,pts,col)
    cx=sum(p[0] for p in pts)/len(pts)
    # right-side shade + left light sliver (clipped approx by inset polys)
    poly(d,[(x,y) for x,y in pts if x>=cx]+[(cx,pts[0][1]),(cx,pts[-1][1])],dark) if False else None

def finish(im,seed=1,speckle=0.10):
    """micro-variation inside silhouette + 1px warm-brown outline"""
    rnd=random.Random(seed); px=im.load(); w,h=im.size
    src=im.copy(); sp=src.load()
    for y in range(h):
        for x in range(w):
            r,g,b,a=sp[x,y]
            if a and rnd.random()<speckle:
                f=rnd.choice([0.88,0.94,1.06,1.12])
                px[x,y]=(min(255,int(r*f)),min(255,int(g*f)),min(255,int(b*f)),255)
    # outline: transparent px adjacent to opaque
    out=im.copy(); op=out.load(); ip=im.load()
    for y in range(h):
        for x in range(w):
            if ip[x,y][3]==0:
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    nx,ny=x+dx,y+dy
                    if 0<=nx<w and 0<=ny<h and ip[nx,ny][3]:
                        op[x,y]=OL; break
    return out

def head(d,cx,cy,r=11,skin=SKIN):
    ell(d,[cx-r,cy-r,cx+r,cy+r+2],skin)
    ell(d,[cx+r-5,cy-r+3,cx+r,cy+r],SKIND)  # right shade
    # eyes / mouth
    rect(d,[cx-6,cy+1,cx-4,cy+3],OL); rect(d,[cx+4,cy+1,cx+6,cy+3],OL)
    rect(d,[cx-5,cy+1,cx-5,cy+1],CREAM); rect(d,[cx+5,cy+1,cx+5,cy+1],CREAM)
    line(d,[(cx-2,cy+7),(cx+2,cy+7)],SKIND,1)
    ell(d,[cx-9,cy+4,cx-5,cy+7],C("#C98A6B")); ell(d,[cx+5,cy+4,cx+9,cy+7],C("#C98A6B"))

def legs_boots(d,cx,y0,y1,cloth,boot=WOODD,spread=7):
    poly(d,[(cx-spread-3,y0),(cx-1,y0),(cx-2,y1-6),(cx-spread-4,y1-6)],cloth)
    poly(d,[(cx+1,y0),(cx+spread+3,y0),(cx+spread+4,y1-6),(cx+2,y1-6)],cloth)
    poly(d,[(cx-spread-4,y1-7),(cx-1,y1-7),(cx-1,y1),(cx-spread-6,y1)],boot)
    poly(d,[(cx+2,y1-7),(cx+spread+4,y1-7),(cx+spread+6,y1),(cx+2,y1)],boot)

def arms(d,cx,y,sleeve,skin=SKIN,down=26,spread=15):
    poly(d,[(cx-spread,y),(cx-spread+6,y-2),(cx-spread+3,y+down),(cx-spread-2,y+down)],sleeve)
    poly(d,[(cx+spread,y),(cx+spread-6,y-2),(cx+spread-3,y+down),(cx+spread+2,y+down)],sleeve)
    ell(d,[cx-spread-2,y+down-2,cx-spread+3,y+down+4],skin)
    ell(d,[cx+spread-3,y+down-2,cx+spread+2,y+down+4],skin)

# ---------- NPCs (adult body ~96px tall in 72x104) ----------
def innkeeper():
    im,d=canvas(72,104); cx=36
    poly(d,[(cx-16,38),(cx+16,38),(cx+20,92),(cx-20,92)],RUST)          # dress
    poly(d,[(cx+4,38),(cx+16,38),(cx+20,92),(cx+6,92)],RUSTD)
    poly(d,[(cx-11,48),(cx+11,48),(cx+14,88),(cx-14,88)],APRON)        # apron
    poly(d,[(cx+3,48),(cx+11,48),(cx+14,88),(cx+4,88)],STONE)
    line(d,[(cx-11,58),(cx+11,58)],WOOD,2); rect(d,[cx-4,66,cx+4,74],CREAM)  # pocket
    arms(d,cx,42,RUST,down=24)
    # tray + mug in left hand
    ell(d,[cx-30,62,cx-8,68],WOODL); rect(d,[cx-24,52,cx-16,63],GOLDD); rect(d,[cx-23,53,cx-17,56],CREAM)
    line(d,[(cx-16,55),(cx-12,57),(cx-16,60)],GOLDD,2)
    legs_boots(d,cx,88,102,NAVYD)
    head(d,cx,24,11)
    ell(d,[cx-12,11,cx+12,25],HAIRB); ell(d,[cx-6,4,cx+6,15],HAIRB)    # hair + bun
    ell(d,[cx-3,5,cx+3,10],C("#765B3C")); poly(d,[(cx-12,20),(cx-8,20),(cx-9,34),(cx-13,32)],HAIRB)
    poly(d,[(cx+12,20),(cx+8,20),(cx+9,34),(cx+13,32)],HAIRBD)
    rect(d,[cx-8,37,cx+8,41],CREAM)                                     # collar
    return finish(im,11)

def merchant():
    im,d=canvas(72,104); cx=36
    poly(d,[(cx-22,30),(cx-12,26),(cx-12,58),(cx-23,60)],WOOD)          # backpack
    poly(d,[(cx+22,30),(cx+12,26),(cx+12,58),(cx+23,60)],WOODD)
    ell(d,[cx-23,24,cx-11,34],OLIVE); ell(d,[cx+11,24,cx+23,34],OLIVED) # rolled goods
    poly(d,[(cx-15,38),(cx+15,38),(cx+17,74),(cx-17,74)],TEAL)
    poly(d,[(cx+4,38),(cx+15,38),(cx+17,74),(cx+5,74)],TEALD)
    poly(d,[(cx-15,38),(cx,52),(cx+15,38),(cx+10,36),(cx,46),(cx-10,36)],GOLDD)  # vest V
    line(d,[(cx-16,62),(cx+16,62)],WOODD,4)
    ell(d,[cx+8,63,cx+18,76],GOLD); line(d,[(cx+10,63),(cx+16,63)],GOLDD,2)     # coin pouch
    rect(d,[cx-15,64,cx-7,74],WOODL)                                    # satchel
    arms(d,cx,42,TEAL,down=24)
    legs_boots(d,cx,72,102,C("#5D4E42"))
    head(d,cx,24,11)
    poly(d,[(cx-13,18),(cx+13,18),(cx+9,9),(cx-9,9)],OLIVE)            # cap
    rect(d,[cx-14,17,cx+14,20],OLIVED); ell(d,[cx-3,6,cx+3,11],GOLD)
    poly(d,[(cx-11,26),(cx-8,26),(cx-8,36),(cx-12,34)],HAIRBD)
    poly(d,[(cx+11,26),(cx+8,26),(cx+8,36),(cx+12,34)],HAIRBD)
    return finish(im,22)

def guard():
    im,d=canvas(76,108); cx=34
    line(d,[(cx+26,6),(cx+26,100)],WOOD,3)                              # spear shaft
    poly(d,[(cx+26,0),(cx+31,14),(cx+26,20),(cx+21,14)],STEELL)
    poly(d,[(cx+26,0),(cx+31,14),(cx+26,20)],STEEL)
    poly(d,[(cx-16,38),(cx+16,38),(cx+18,76),(cx-18,76)],NAVY)         # tabard
    poly(d,[(cx-13,38),(cx+13,38),(cx+14,58),(cx-14,58)],STEEL)        # cuirass
    poly(d,[(cx+3,38),(cx+13,38),(cx+14,58),(cx+4,58)],STEELD)
    line(d,[(cx-13,47),(cx+13,47)],STEELD,2)
    rect(d,[cx-2,40,cx+2,56],RUST)                                      # Briarford stripe
    line(d,[(cx-17,64),(cx+17,64)],WOODD,4); rect(d,[cx-3,62,cx+3,67],GOLD)
    ell(d,[cx-21,36,cx-9,48],STEEL); ell(d,[cx+9,36,cx+21,48],STEELD)  # pauldrons
    arms(d,cx,44,NAVYD,down=22,spread=16)
    # shield left
    poly(d,[(cx-30,50),(cx-14,50),(cx-14,72),(cx-22,82),(cx-30,72)],WOOD)
    poly(d,[(cx-27,53),(cx-17,53),(cx-17,70),(cx-22,77),(cx-27,70)],NAVY)
    rect(d,[cx-23,53,cx-21,74],RUST); ell(d,[cx-25,60,cx-19,66],STEELL)
    legs_boots(d,cx,74,104,STEELD)
    head(d,cx,24,11)
    ell(d,[cx-13,10,cx+13,24],STEEL); rect(d,[cx-13,20,cx+13,24],STEELD)  # helm
    poly(d,[(cx-3,4),(cx+3,4),(cx+2,12),(cx-2,12)],RUST)               # crest
    rect(d,[cx-1,22,cx+1,30],STEELD)                                    # nasal
    return finish(im,33)

def elder():
    im,d=canvas(72,104); cx=36
    line(d,[(cx+24,16),(cx+27,100)],WOOD,3)                             # staff
    ell(d,[cx+18,6,cx+30,18],WOODL); ell(d,[cx+21,9,cx+27,15],GOLD)
    poly(d,[(cx-15,40),(cx+15,40),(cx+19,94),(cx-19,94)],C("#6E6A5E")) # robe warm grey
    poly(d,[(cx+4,40),(cx+15,40),(cx+19,94),(cx+6,94)],STONED)
    poly(d,[(cx-15,40),(cx,58),(cx+15,40),(cx+9,38),(cx,50),(cx-9,38)],OLIVE)
    line(d,[(cx-14,66),(cx+14,66)],WOOD,3)
    for i in range(5): line(d,[(cx-12+i*6,70),(cx-13+i*6,90)],STONED,1)
    arms(d,cx,44,C("#6E6A5E"),down=26)
    legs_boots(d,cx,90,102,WOODD)
    head(d,cx,24,11,skin=C("#D9B08F"))
    ell(d,[cx-12,11,cx+12,22],GREYH)                                   # hair sides
    poly(d,[(cx-9,30),(cx+9,30),(cx+5,52),(cx,56),(cx-5,52)],GREYH)    # beard
    poly(d,[(cx+2,30),(cx+9,30),(cx+5,52),(cx,56)],GREYHD)
    for i in range(4): line(d,[(cx-6+i*4,34),(cx-4+i*3,50)],GREYHD,1)
    rect(d,[cx-8,20,cx+8,23],GREYH)                                     # brows band
    return finish(im,44)

def child():
    im,d=canvas(56,76); cx=28
    poly(d,[(cx-13,34),(cx+13,34),(cx+15,58),(cx-15,58)],OLIVE)
    poly(d,[(cx+3,34),(cx+13,34),(cx+15,58),(cx+4,58)],OLIVED)
    rect(d,[cx-13,48,cx+13,52],WOOD)
    arms(d,cx,37,OLIVE,down=16,spread=13)
    ell(d,[cx+12,48,cx+22,58],RUST)                                     # ball / apple sack
    line(d,[(cx+17,48),(cx+17,44)],LEAF,2)
    legs_boots(d,cx,56,74,C("#5D4E42"),spread=6)
    head(d,cx,20,12)                                                    # bigger head ratio
    ell(d,[cx-13,7,cx+13,19],C("#8A5A33"))
    poly(d,[(cx-13,14),(cx-4,8),(cx-2,16),(cx-10,19)],C("#765B3C"))
    poly(d,[(cx+13,14),(cx+5,8),(cx+4,16),(cx+10,19)],HAIRB)
    rect(d,[cx-10,30,cx+10,35],RUST); poly(d,[(cx+6,34),(cx+12,34),(cx+10,46),(cx+5,44)],RUSTD)  # scarf
    return finish(im,55)

def smith():
    im,d=canvas(76,104); cx=36
    poly(d,[(cx-19,38),(cx+19,38),(cx+20,72),(cx-20,72)],C("#7A5A44")) # broad torso
    poly(d,[(cx-13,42),(cx+13,42),(cx+15,80),(cx-15,80)],C("#4A3A30")) # leather apron
    poly(d,[(cx+3,42),(cx+13,42),(cx+15,80),(cx+4,80)],C("#382B23"))
    line(d,[(cx-13,42),(cx+13,42)],WOOD,3); rect(d,[cx-5,60,cx+5,70],C("#5D4E42"))
    arms(d,cx,42,C("#7A5A44"),down=24,spread=19)                        # bare-ish arms
    ell(d,[cx-24,36,cx-12,48],SKIN); ell(d,[cx+12,36,cx+24,48],SKIND)  # shoulders
    # hammer right hand
    line(d,[(cx+21,64),(cx+30,44)],WOOD,4); rect(d,[cx+22,34,cx+38,45],STEELD); rect(d,[cx+22,34,cx+30,45],STEEL)
    legs_boots(d,cx,78,102,NAVYD,spread=9)
    head(d,cx,24,11,skin=C("#C98F66"))
    rect(d,[cx-12,13,cx+12,19],RUSTD)                                   # headband
    poly(d,[(cx-10,29),(cx+10,29),(cx+7,44),(cx,47),(cx-7,44)],HAIRBD) # beard
    poly(d,[(cx+2,29),(cx+10,29),(cx+7,44),(cx,47)],C("#2E1D12"))
    return finish(im,66)

# ---------- Mobs ----------
def remnant():
    im,d=canvas(88,132); cx=40
    poly(d,[(cx-24,44),(cx+24,44),(cx+30,108),(cx-30,108)],C("#33313D"))  # tattered cloak
    for i,x in enumerate(range(cx-28,cx+28,9)):
        poly(d,[(x,104),(x+8,104),(x+4,118+(i%3)*4)],C("#26242F"))
    poly(d,[(cx-18,46),(cx+18,46),(cx+19,84),(cx-19,84)],STEELD)       # broken armour
    poly(d,[(cx+4,46),(cx+18,46),(cx+19,84),(cx+5,84)],C("#4A423C"))
    line(d,[(cx-14,58),(cx+10,72)],OL,2); line(d,[(cx+12,52),(cx-4,80)],OL,1)  # cracks
    poly(d,[(cx-4,60),(cx+6,64),(cx+2,78),(cx-6,72)],PURP)             # corruption core
    ell(d,[cx-2,65,cx+4,72],PURPL)
    rect(d,[cx-18,82,cx+18,88],WOODD)
    ell(d,[cx-27,42,cx-11,58],STEELD); ell(d,[cx+11,42,cx+27,58],C("#4A423C"))
    arms(d,cx,52,C("#33313D"),down=34,spread=22,skin=C("#9A8F86"))
    # broken sword right
    line(d,[(cx+24,84),(cx+36,58)],STEELL,4); line(d,[(cx+24,84),(cx+36,58)],STEEL,2)
    poly(d,[(cx+36,58),(cx+40,50),(cx+33,54)],STEELL)
    line(d,[(cx+19,80),(cx+29,88)],GOLDD,3)
    # white crystal shards on shoulder (attack-family, static crown shards)
    for dx,hh in ((-20,18),(-13,24),(16,15)):
        poly(d,[(cx+dx,46),(cx+dx+5,46-hh),(cx+dx+9,46)],CRYS)
        poly(d,[(cx+dx+5,46-hh),(cx+dx+9,46),(cx+dx+5,46)],CRYSD)
    legs_boots(d,cx,102,128,C("#26242F"),spread=10)
    head(d,cx,28,12,skin=C("#B9A99B"))
    ell(d,[cx-15,12,cx+15,28],STEELD); rect(d,[cx-15,24,cx+15,29],C("#4A423C"))  # broken helm
    poly(d,[(cx+6,12),(cx+15,16),(cx+12,26),(cx+6,22)],C("#26242F"))   # helm breach
    rect(d,[cx-7,29,cx-3,32],PURPL); rect(d,[cx+4,29,cx+8,32],PURPL)   # glowing eyes
    poly(d,[(cx-3,10),(cx+2,1),(cx+6,11)],CRYS)
    return finish(im,77,speckle=0.14)

def husk():
    im,d=canvas(72,92); cx=36
    poly(d,[(cx-17,36),(cx+15,32),(cx+20,76),(cx-14,80)],C("#4A423C")) # hunched torso
    poly(d,[(cx+2,34),(cx+15,32),(cx+20,76),(cx+5,78)],C("#382F2A"))
    for dx,hh in ((-14,20),(-6,28),(4,16),(12,22)):                    # crystal growths back
        poly(d,[(cx+dx,38),(cx+dx+5,38-hh),(cx+dx+10,38)],PURP)
        poly(d,[(cx+dx+5,38-hh),(cx+dx+10,38),(cx+dx+5,38)],PURPD)
    ell(d,[cx-8,52,cx+8,66],PURPD); ell(d,[cx-4,55,cx+4,62],PURPL)     # core
    # long arms to ground
    poly(d,[(cx-18,40),(cx-11,38),(cx-16,78),(cx-23,78)],C("#5D4E42"))
    poly(d,[(cx+16,38),(cx+22,40),(cx+26,74),(cx+19,76)],C("#4A3A30"))
    for s in (-1,1):
        for i in range(3): line(d,[(cx+s*20,78),(cx+s*(24+i*3),86)],C("#9A8F86"),2)  # claws
    legs_boots(d,cx,74,90,C("#382F2A"),spread=8)
    head(d,cx-2,30,10,skin=C("#A99B8C"))
    poly(d,[(cx-13,24),(cx+8,20),(cx+6,30),(cx-10,32)],C("#382F2A"))   # hair mat
    rect(d,[cx-8,31,cx-4,34],PURPL); rect(d,[cx+2,31,cx+6,34],PURPL)
    line(d,[(cx-4,40),(cx+3,41)],OL,2)
    return finish(im,88,speckle=0.16)

def crawler():
    im,d=canvas(92,60); cx=46
    ell(d,[cx-34,18,cx+30,46],C("#4A423C"))                             # low body
    ell(d,[cx-30,20,cx+10,34],C("#5D554C"))
    for dx,hh in ((-26,16),(-14,24),(-2,19),(10,26),(20,14)):          # crystal spines
        poly(d,[(cx+dx,24),(cx+dx+6,24-hh),(cx+dx+12,24)],PURP)
        poly(d,[(cx+dx+6,24-hh),(cx+dx+12,24),(cx+dx+6,24)],PURPD)
    ell(d,[cx+18,24,cx+40,46],C("#382F2A"))                             # head
    rect(d,[cx+30,32,cx+35,36],PURPL); rect(d,[cx+22,33,cx+26,36],PURPL)
    for i in range(4): poly(d,[(cx+24+i*4,42),(cx+27+i*4,42),(cx+25+i*4,47)],CRYS)  # teeth
    for dx in (-28,-12,6,22):                                           # legs
        poly(d,[(cx+dx,40),(cx+dx+7,40),(cx+dx+9,54),(cx+dx+2,54)],C("#382F2A"))
        line(d,[(cx+dx+2,54),(cx+dx-2,57)],C("#9A8F86"),2); line(d,[(cx+dx+8,54),(cx+dx+12,57)],C("#9A8F86"),2)
    poly(d,[(cx-34,30),(cx-44,22),(cx-42,38)],PURPD)                    # tail shard
    return finish(im,99,speckle=0.16)

CAST=[("1_innkeeper",innkeeper(),"Innkeeper"),("2_merchant",merchant(),"Merchant"),
("3_guard",guard(),"Guard"),("4_elder",elder(),"Elder"),("5_child",child(),"Child"),
("6_smith",smith(),"Smith"),("7_remnant_boss",remnant(),"Remnant (boss)"),
("8_corruption_husk",husk(),"Corruption husk"),("9_shard_crawler",crawler(),"Shard crawler")]
for name,im,_ in CAST: im.save(f"{OUT}/{name}.png")

# ---- numbered sheet: large + actual 96/64/48 heights, Elyra ref scale ----
def font(s,b=False): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",s)
elyra=Image.open(os.path.expanduser("~/workspace/your_files/elyra-cainos-style/elyra_cainos_variant3_cleaned_96px.png")).convert("RGBA")
W=1560; rowh=330; H=170+rowh*5+40
sheet=Image.new("RGB",(W,H),(24,26,32)); d=ImageDraw.Draw(sheet)
d.text((28,20),"Cycle 2 Lane D - Briarford cast + Ch1 mobs (CANDIDATES, user verdict owed)",font=font(30,True),fill=(245,240,225))
d.text((28,60),"Cainos hexes / 1px warm-brown outline / whole sprites. Elyra variant3 = scale ref only. Large | Elyra-scale 96/64/48 on grass+stone.",font=font(17),fill=(200,198,190))
# elyra ref box
d.rectangle([28,88,430,158],fill=(114,117,27)); e64=elyra.resize((29,64),Image.NEAREST); sheet.paste(e64,(44,92),e64)
d.text((86,112),"Elyra variant3 ref (64px shown, awaiting verdict, unchanged)",font=font(16,True),fill=(255,255,255))
def scaled(im,h): return im.resize((max(1,round(im.width*h/im.height)),h),Image.NEAREST)
for i,(name,im,label) in enumerate(CAST):
    col=i%2; row=i//2; x0=28+col*770; y0=170+row*rowh
    d.rectangle([x0,y0,x0+740,y0+rowh-18],fill=(34,37,46),outline=(90,92,100))
    # ground strip
    d.rectangle([x0+14,y0+44,x0+726,y0+252],fill=(114,117,27))
    d.rectangle([x0+14,y0+228,x0+726,y0+252],fill=(135,133,121))
    for gx in range(x0+14,x0+726,32): d.line([(gx,y0+228),(gx,y0+252)],fill=(102,95,88))
    f=min(2,208/im.height); big=im.resize((round(im.width*f),round(im.height*f)),Image.NEAREST); sheet.paste(big,(x0+24,y0+252-big.height),big)
    xx=x0+310
    for h in (96,64,48):
        f=h/96; s=im.resize((max(1,round(im.width*f)),max(1,round(im.height*f))),Image.NEAREST); sheet.paste(s,(xx,y0+252-s.height),s)
        d.text((xx,y0+258),f"{h}px",font=font(15,True),fill=(240,220,150)); xx+=150
    d.text((x0+16,y0+10),f"{i+1}  {label}   native {im.width}x{im.height}",font=font(21,True),fill=(255,235,170))
sheet.save(f"{OUT}/numbered_cycle2_cast.png")

# ---- search sheet (text only, no third-party art reproduced) ----
rows=[
 ("STRONG licence / CLASH style","Ninja Adventure (Pixel-boy) - CC0, 16x16, 50+ chars/30+ mobs","Too small/chibi, bright; 4x upscale != Cainos painterly"),
 ("STRONG licence / CLASH style","DENZI public domain (OpenGameArt) - CC0, 32x32/32x48 monsters","JRPG flat, saturated; angle ok, scale/detail clash"),
 ("STRONG licence / CLASH style","Fantasy RPG Pixel Kit Free Starter - CC0, 32px grid, 3 villagers+3 mobs","Procedural flat; not 3.5-head Cainos"),
 ("OK angle+roles / PAID full","Tiny Tileset Town NPCs - exact roles, 32x32; free=1 villager, full $5.39","Do not download paid; chibi scale clash anyway"),
 ("OK angle+roles / PAID full","Willosuna NPCs & Villagers - 140+; free demo 17, full in $19.99 bundle","Demo licence ok but style/scale clash"),
 ("OK roles / PAID","Hi-Bit Villagers 12 NPCs 32x32 - EUR4.99, incl child/elder/guard","Paid, not downloaded; chibi"),
 ("OK free demo / CLASH","Tiny Tileset Monsters LITE - free slime+skeleton 32x32 commercial ok","Generic mobs, not Remnant/husk; chibi"),
 ("CLASH","LPC / Universal LPC generator - mixed CC-BY-SA/GPL parts","Licence mix + parts/layers banned by brief; 64px style clash"),
 ("CLASH / none","Cainos own packs - Basic free env+1 player; Village $29.99 env; no NPC/mob pack","Creator: character timing unsure - nothing to buy for cast"),
]
S=Image.new("RGB",(1560,170+len(rows)*86),(24,26,32)); d=ImageDraw.Draw(S)
d.text((28,20),"Lane D asset search - free licence-clean style-fit cast (numbered verdicts)",font=font(29,True),fill=(245,240,225))
d.text((28,60),"Fit bar: Cainos 32px tile, olive/warm-grey painterly, ~3.5 heads, char ~96px tall, 1px warm-brown outline. No paid downloads; no third-party art shown.",font=font(17),fill=(200,198,190))
cols={"STRONG":(140,220,150),"OK":(240,220,150),"CLASH":(240,150,140)}
for i,(verdict,what,why) in enumerate(rows):
    y=110+i*86; d.rectangle([28,y,1532,y+74],fill=(34,37,46),outline=(90,92,100))
    d.text((44,y+10),f"{i+1}",font=font(24,True),fill=(255,235,170))
    d.text((90,y+8),verdict,font=font(18,True),fill=cols[verdict.split()[0]])
    d.text((90,y+34),what,font=font(17),fill=(235,232,222))
    d.text((920,y+34),why,font=font(15),fill=(190,188,180))
S.save(f"{OUT}/numbered_search_verdicts.png")
print("done",[ (n,im.size) for n,im,_ in CAST])
