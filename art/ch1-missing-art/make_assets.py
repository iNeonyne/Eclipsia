#!/usr/bin/env python3
"""Eclipsia Ch1 missing-art candidates, 256 PPU pure 2D. Hard alpha only."""
import os, json, random, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT=os.path.dirname(os.path.abspath(__file__)); R=random.Random(20261226)
INK=(26,15,36,255)
def C(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
def sh(c,f): return tuple(max(0,min(255,int(v*f))) for v in c[:3])+(255,)
def new(w,h): return Image.new("RGBA",(w,h),(0,0,0,0))
def poly(d,pts,c,ol=INK,w=3):
    d.polygon(pts,fill=c); d.line(pts+[pts[0]],fill=ol,width=w,joint="curve")
def speckle(im,mask,cols,n=900,s=3):
    a=np.array(mask); ys,xs=np.where(a>0)
    if len(xs)==0: return
    d=ImageDraw.Draw(im)
    for _ in range(n):
        i=R.randrange(len(xs)); x,y=int(xs[i]),int(ys[i]); c=R.choice(cols)
        d.rectangle([x,y,x+R.randint(1,s),y+R.randint(1,2)],fill=c)
def mask_of(im): return im.split()[3]
def grad_poly(im,pts,top,bot):
    m=Image.new("L",im.size,0); ImageDraw.Draw(m).polygon(pts,fill=255)
    ys=[p[1] for p in pts]; y0,y1=min(ys),max(ys)
    arr=np.zeros((im.height,im.width,4),dtype=np.uint8)
    for y in range(im.height):
        t=0 if y1==y0 else max(0,min(1,(y-y0)/(y1-y0)))
        arr[y,:,0]=top[0]+(bot[0]-top[0])*t; arr[y,:,1]=top[1]+(bot[1]-top[1])*t
        arr[y,:,2]=top[2]+(bot[2]-top[2])*t; arr[y,:,3]=255
    im.paste(Image.fromarray(arr),(0,0),m)
    ImageDraw.Draw(im).line(pts+[pts[0]],fill=INK,width=3,joint="curve")
def iso_box(im,cx,base,w,dep,h,top,left,right):
    d=ImageDraw.Draw(im); hw,hd=w//2,dep//2; ty=base-h
    poly(d,[(cx-hw,ty+hd),(cx,ty+dep),(cx,base),(cx-hw,base-hd)],left)
    poly(d,[(cx,ty+dep),(cx+hw,ty+hd),(cx+hw,base-hd),(cx,base)],right)
    poly(d,[(cx,ty),(cx+hw,ty+hd),(cx,ty+dep),(cx-hw,ty+hd)],top)
    return (cx,ty)
def cyl(im,cx,base,rx,ry,h,body,topc):
    d=ImageDraw.Draw(im)
    d.rectangle([cx-rx,base-h,cx+rx,base],fill=body)
    d.ellipse([cx-rx,base-ry,cx+rx,base+ry],fill=sh(body,.82))
    d.ellipse([cx-rx,base-h-ry,cx+rx,base-h+ry],fill=topc,outline=INK,width=3)
    d.line([(cx-rx,base-h),(cx-rx,base)],fill=INK,width=3); d.line([(cx+rx,base-h),(cx+rx,base)],fill=INK,width=3)
    d.rectangle([cx-rx+6,base-h+8,cx-rx+16,base-8],fill=sh(body,1.25))
def wood_post(d,x,y0,y1,w=26):
    poly(d,[(x-w//2,y0),(x+w//2,y0),(x+w//2,y1),(x-w//2,y1)],C("7a5230"))
    d.rectangle([x-w//2+4,y0+4,x-w//2+9,y1-4],fill=C("9a6b3d"))
    for yy in range(y0+30,y1-10,46): d.line([(x-6,yy),(x+7,yy+14)],fill=C("5d3d22"),width=3)
def stone_block(im,cx,base,w,h,c="b8ab94"):
    d=ImageDraw.Draw(im); col=C(c)
    poly(d,[(cx-w//2,base-h+18),(cx-w//2+16,base-h),(cx+w//2-16,base-h),(cx+w//2,base-h+18),(cx+w//2,base),(cx-w//2,base)],col)
    d.line([(cx-w//2+10,base-h//2),(cx+w//2-10,base-h//2)],fill=sh(col,.78),width=3)
    speckle(im,mask_of(im),[sh(col,1.12),sh(col,.85),C("8a7c64")],260)
def grass_tufts(d,pts,n=26,cols=("5a7d3c","6f9448","49682f")):
    for (x,y) in pts[:n]:
        for k in range(5):
            dx=R.randint(-14,14); hh=R.randint(22,48)
            d.line([(x+dx,y),(x+dx+R.randint(-8,8),y-hh)],fill=C(R.choice(cols)),width=4)
def save(im,name): im.save(os.path.join(OUT,name)); return name

# ---------- tiles 512x256 (2x1 u diamond) ----------
def tile_base(c1,c2):
    im=new(512,256); pts=[(256,2),(510,128),(256,254),(2,128)]
    grad_poly(im,pts,C(c1),C(c2)); return im,pts
def tile_transition(name,a1,a2,b1,b2,edge_cols,frac=.52,water=False):
    im,pts=tile_base(a1,a2)
    m=Image.new("L",(512,256),0); ImageDraw.Draw(m).polygon(pts,fill=255); ma=np.array(m)>0
    arr=np.array(im).astype(int)
    ca,cb=np.array(C(b1)[:3]),np.array(C(b2)[:3])
    for y in range(256):
        for x in range(512):
            if not ma[y,x]: continue
            t=(x/512)*.65+(y/256)*.35+0.045*math.sin(y/17.0)+0.03*math.sin(x/23.0)
            if t>frac:
                k=(y/256); col=(ca+(cb-ca)*k).astype(int); arr[y,x,:3]=col
            if abs(t-frac)<0.018: arr[y,x,:3]=np.array(C(edge_cols[0])[:3])
    im=Image.fromarray(arr.astype(np.uint8))
    speckle(im,m,[C(c) for c in edge_cols[1:]],1500,4)
    if water:
        d=ImageDraw.Draw(im)
        for _ in range(46):
            x,y=R.randint(280,480),R.randint(50,215)
            if abs(x-256)/254+abs(y-128)/126<.92: d.line([(x,y),(x+R.randint(14,38),y)],fill=C("b9d2d4"),width=3)
    ImageDraw.Draw(im).line(pts+[pts[0]],fill=sh(C(a2),.7),width=2)
    return save(im,name)
assets=[]
def reg(name,kind,variant,pivot=(.5,.04),note=""):
    im=Image.open(os.path.join(OUT,name)); assets.append(dict(file=name,kind=kind,variant_state=variant,
      width_px=im.width,height_px=im.height,ppu=256,declared_world_height_units=round(im.height/256,3),
      declared_world_width_units=round(im.width/256,3),pivot=list(pivot),note=note))

reg(tile_transition("TIL_WaterGrassEdge_256.png","6f9448","49682f","7fa8ad","4d707c",["c9bd9a","86ad57","3e5c29","9fc3c7"],.5,True),"tile","transition: grass|clean water",(.5,.5),"E-02 ford/water edge")
reg(tile_transition("TIL_WaterDirtFordEdge_256.png","a98a5f","7d6242","86aeb2","527782",["d8c9a3","c2a878","6b5136","b9d2d4"],.55,True),"tile","transition: dirt|shallow ford water",(.5,.5),"E-02 ford")
reg(tile_transition("TIL_GrassDirtTransition_256.png","6f9448","49682f","a98a5f","7d6242",["8a9a58","86ad57","c2a878","6b5136"],.5),"tile","transition: grass|dirt road",(.5,.5),"E-01/E-02")
reg(tile_transition("TIL_MarbleGrassTransition_256.png","e8e2d4","bfb49c","6f9448","49682f",["d8cdb2","f4efe2","86ad57","3e5c29"],.52),"tile","transition: marble plaza|grass",(.5,.5),"E-03")
# cleansed scar
im,pts=tile_base("ddd3ba","a99a7e"); d=ImageDraw.Draw(im)
for i in range(7):
    x,y=90+i*52,70+((i*37)%110); poly(d,[(x,y),(x+34,y+10),(x+18,y+26),(x-8,y+14)],C("8f8268"),w=2)
pts2=[(120,190),(210,150),(285,168),(380,105)]
d.line(pts2,fill=C("4a2a6e"),width=7); d.line(pts2,fill=C("6d4a9e"),width=3)  # purple = corruption scar only
speckle(im,mask_of(im),[C("f0e9d8"),C("978a6e"),C("6f9448")],1200)
grass_tufts(d,[(R.randint(60,450),R.randint(60,210)) for _ in range(30)],18)
reg(save(im,"TIL_CleansedScar_256.png"),"tile","state: cleansed/scarred (post-boss)",(.5,.5),"E-05 cleansed variant")

# ---------- banner red-cross fix (+night state) ----------
def banner(night=False):
    im=new(384,768); d=ImageDraw.Draw(im); cx=192
    wood_post(d,cx,120,740,30)
    d.ellipse([cx-58,716,cx+58,756],fill=C("6e6252"),outline=INK,width=3)
    d.ellipse([cx-42,704,cx+42,738],fill=C("8a7c64"),outline=INK,width=3)
    # finial + crossbar
    poly(d,[(cx,18),(cx+20,74),(cx+7,74),(cx+7,104),(cx-7,104),(cx-7,74),(cx-20,74)],C("c9a24a"))
    d.rectangle([52,104,332,124],fill=C("5d3d22"),outline=INK,width=3)
    for x in (52,332): d.ellipse([x-13,98,x+13,130],fill=C("c9a24a"),outline=INK,width=3)
    navy=C("232f63") if not night else C("18224c")
    cloth=[(78,124),(306,124),(306,520),(258,462),(192,540),(126,462),(78,520)]
    grad_poly(im,cloth,sh(navy,1.25),sh(navy,.72)); d=ImageDraw.Draw(im)
    for x in (118,158,226,266): d.line([(x,132),(x-6,470)],fill=sh(navy,.62),width=7)
    d.line(cloth+[cloth[0]],fill=C("c9a24a"),width=6)
    # RED cross (canon fix; was gold on ENV_NavyBanner_256)
    red=C("b3232e") if not night else C("8e1f28")
    poly(d,[(172,196),(212,196),(212,262),(272,262),(272,302),(212,302),(212,412),(172,412),(172,302),(112,302),(112,262),(172,262)],red,w=4)
    d.rectangle([180,204,190,404],fill=sh(red,1.3))
    speckle(im,mask_of(im),[sh(navy,1.35),sh(navy,.6)],500,3)
    if night:  # lantern glow, hard-edged warm pool (state variant)
        d=ImageDraw.Draw(im); d.line([(306,124),(340,190)],fill=INK,width=5)
        poly(d,[(318,190),(362,190),(354,252),(326,252)],C("3a3230"))
        poly(d,[(328,202),(352,202),(348,240),(332,240)],C("ffc46b"),w=2)
        for r,c in [(86,C("6b5a34")),(58,C("8a713c"))]:
            m=Image.new("L",im.size,0); ImageDraw.Draw(m).ellipse([340-r,222-r//2,340+r,222+r//2],fill=70)
            glow=Image.new("RGBA",im.size,c); im.paste(glow,(0,0),Image.composite(m,Image.new("L",im.size,0),mask_of(im)))
    return im
reg(save(banner(),"ENV_NavyBannerRedCross_256.png"),"prop","variant: intact standing, RED cross fix",(.5,.03),"E-09; replaces gold-cross read")
reg(save(banner(True),"ENV_NavyBannerRedCrossNight_256.png"),"prop","state: night + lantern lit",(.5,.03),"E-09/L-04 night variant")

# signpost variant B + ford marker
def signpost():
    im=new(384,640); d=ImageDraw.Draw(im); cx=170
    wood_post(d,cx,90,606,34)
    d.ellipse([cx-90,572,cx+100,624],fill=C("6e6252"),outline=INK,width=3)
    for i in range(9): d.ellipse([cx-80+i*20,584+(i%3)*10,cx-48+i*20,610+(i%3)*10],fill=C("978a6e"),outline=INK,width=2)
    def board(y,dirn,mark):
        x0,x1=(cx-14,cx+168) if dirn>0 else (cx-168,cx+14)
        tip=(x1+34*dirn,y+26)
        poly(d,[(x0,y),(x1,y),(tip[0],tip[1]),(x1,y+52),(x0,y+52)],C("8a5f36"))
        d.line([(x0+8,y+16),(x1-6,y+16)],fill=C("6b4726"),width=4); d.line([(x0+8,y+36),(x1-6,y+36)],fill=C("6b4726"),width=4)
        mx=(x0+x1)//2
        if mark=="cross":  # navy plaque, red cross = route
            d.rectangle([mx-24,y+6,mx+24,y+46],fill=C("232f63"),outline=INK,width=3)
            d.rectangle([mx-5,y+12,mx+5,y+40],fill=C("b3232e")); d.rectangle([mx-15,y+21,mx+15,y+31],fill=C("b3232e"))
        elif mark=="wave":
            for k in range(2): d.arc([mx-34,y+8+k*18,mx+34,y+34+k*18],200,340,fill=C("4d707c"),width=6)
        else:
            d.ellipse([mx-16,y+8,mx+16,y+34],outline=C("49682f"),width=6); d.line([(mx,y+32),(mx,y+46)],fill=C("49682f"),width=6)
    board(110,1,"cross"); board(196,-1,"wave"); board(282,1,"tree")
    poly(d,[(cx,34),(cx+22,92),(cx-22,92)],C("5d3d22"))
    grass_tufts(d,[(R.randint(50,330),R.randint(590,622)) for _ in range(16)],14)
    speckle(im,mask_of(im),[C("a3764a"),C("5d3d22")],500)
    return im
reg(save(signpost(),"ENV_SignpostRouteB_256.png"),"prop","variant B: carved marks, no text",(.5,.04),"E-09 second signpost")
def ford_marker():
    im=new(320,448); d=ImageDraw.Draw(im)
    d.ellipse([30,356,290,428],fill=C("527782"),outline=INK,width=3)
    d.ellipse([52,368,268,416],fill=C("7fa8ad"))
    for x,y in [(70,392),(150,404),(228,390)]: d.line([(x,y),(x+42,y)],fill=C("cfe2e2"),width=4)
    for cx,cy,w in [(86,382,96),(196,396,116),(140,352,84)]:
        d.ellipse([cx-w//2,cy-26,cx+w//2,cy+26],fill=C("a99a7e"),outline=INK,width=3)
        d.ellipse([cx-w//2+12,cy-20,cx+w//2-20,cy+4],fill=C("c9bd9a"))
    wood_post(d,238,96,368,26)
    poly(d,[(238,96),(316,122),(238,158)],C("232f63"))  # navy pennant
    d.rectangle([252,116,262,140],fill=C("b3232e")); d.rectangle([244,123,270,133],fill=C("b3232e"))
    poly(d,[(238,44),(256,98),(220,98)],C("c9a24a"))
    grass_tufts(d,[(R.randint(20,120),R.randint(380,420)) for _ in range(10)],8,("7a9a52","5a7d3c","49682f"))
    return im
reg(save(ford_marker(),"ENV_FordMarker_256.png"),"prop","variant: ford crossing marker",(.5,.05),"E-02/E-09")

# ---------- Alba first meal: stove states, soup, bowls/bread, register open ----------
def stove(lit):
    im=new(512,512); d=ImageDraw.Draw(im)
    iso_box(im,256,452,320,190,300,C("8a7c64"),C("6e6252"),C("7d6f58"))
    d=ImageDraw.Draw(im)
    # top plate + chimney
    d.ellipse([150,86,362,168],fill=C("3a3230"),outline=INK,width=4)
    d.ellipse([196,100,316,154],fill=C("241f22") if not lit else C("7a3418"),outline=INK,width=3)
    if lit:
        for cx,hh in [(232,30),(256,42),(280,28)]:
            poly(d,[(cx-20,128),(cx,128-hh),(cx+20,128)],C("e07b2e"),w=2)
            poly(d,[(cx-10,128),(cx,128-hh*.62),(cx+10,128)],C("ffc46b"),w=2)
    cyl(im,392,300,34,16,190,C("5a5148"),C("3a3230"))
    # fire door front
    poly(d,[(196,268),(316,268),(316,404),(196,404)],C("2e2a2c"),w=4)
    if lit:
        poly(d,[(214,392),(232,318),(256,372),(282,306),(300,392)],C("e07b2e"),w=2)
        poly(d,[(234,392),(256,336),(278,392)],C("ffd98a"),w=2)
    else:
        for x in range(214,306,22): d.line([(x,286),(x,388)],fill=C("4a4446"),width=7)
    d.ellipse([300,326,322,348],fill=C("c9a24a"),outline=INK,width=3)
    for x in (140,360): d.rectangle([x,428,x+26,466],fill=C("3a3230"),outline=INK,width=3)
    # woodpile side
    for i,(x,y) in enumerate([(66,420),(66,388),(96,404)]):
        d.ellipse([x,y,x+58,y+40],fill=C("a3764a"),outline=INK,width=3); d.ellipse([x+16,y+9,x+42,y+31],fill=C("c9a878"),outline=C("7a5230"),width=2)
    speckle(im,mask_of(im),[C("978a6e"),C("55483a")],700)
    return im
reg(save(stove(True),"ENV_AlbaStoveLit_256.png"),"prop","state: lit (same asset as unlit)",(.5,.06),"E-11 stove")
reg(save(stove(False),"ENV_AlbaStoveUnlit_256.png"),"prop","state: unlit/off (same asset as lit)",(.5,.06),"E-11 stove")
def soup_pot():
    im=new(384,320); d=ImageDraw.Draw(im)
    d.ellipse([70,238,314,292],fill=C("3a3230"),outline=INK,width=3)
    cyl(im,192,262,118,42,132,C("4a4446"),C("c97e35"))
    d=ImageDraw.Draw(im); d.ellipse([92,104,292,158],fill=C("e0a04e"),outline=INK,width=3)
    for x,y in [(140,126),(196,140),(240,120),(170,116)]:
        d.ellipse([x,y,x+30,y+16],fill=C("7a9a52"),outline=C("49682f"),width=2)
    for x in (66,318): d.arc([x-28,150,x+28,214],90,270,fill=INK,width=9)
    d.line([(262,96),(330,34)],fill=C("8a5f36"),width=13); d.ellipse([312,18,352,52],fill=C("a3764a"),outline=INK,width=3)
    for x in (150,196,238):  # steam curls, hard alpha cream
        d.arc([x-20,18,x+24,86],300,140,fill=C("f4efe2"),width=7)
    speckle(im,mask_of(im),[C("6e6252"),C("2e2a2c")],400)
    return im
reg(save(soup_pot(),"ENV_SoupPot_256.png"),"prop","tabletop/stove prop",(.5,.08),"E-11 first meal")
def bowls_bread():
    im=new(448,288); d=ImageDraw.Draw(im)
    d.ellipse([36,196,412,262],fill=C("8a5f36"),outline=INK,width=3); d.ellipse([56,204,392,250],fill=C("a3764a"))
    for cx in (118,224,330):
        d.pieslice([cx-56,118,cx+56,214],0,180,fill=C("e8e2d4"),outline=INK,width=3)
        d.ellipse([cx-56,118,cx+56,158],fill=C("e0a04e"),outline=INK,width=3)
        d.ellipse([cx-30,130,cx+4,146],fill=C("c97e35"))
    # bread loaf + slices
    d.rounded_rectangle([150,196,300,248],26,fill=C("c98d4a"),outline=INK,width=3)
    for x in (188,224,260): d.line([(x,204),(x-12,232)],fill=C("9a6530"),width=6)
    d.rounded_rectangle([312,204,372,248],16,fill=C("e8c98f"),outline=INK,width=3)
    speckle(im,mask_of(im),[C("f4efe2"),C("9a6530")],350)
    return im
reg(save(bowls_bread(),"ENV_SoupBowlsBread_256.png"),"prop","tabletop set: 3 bowls + bread",(.5,.08),"E-11 first meal")
def register_open():
    im=new(384,320); d=ImageDraw.Draw(im)
    poly(d,[(52,120),(192,86),(192,262),(52,292)],C("5d3d22"))
    poly(d,[(192,86),(332,120),(332,292),(192,262)],C("5d3d22"))
    poly(d,[(68,128),(186,100),(186,250),(68,276)],C("f4efe2"),w=2)
    poly(d,[(198,100),(316,128),(316,276),(198,250)],C("efe6d2"),w=2)
    for i in range(6):
        y=132+i*20; d.line([(84,y+8),(172,y-6)],fill=C("8a7c64"),width=4)
        d.line([(214,y-6),(300,y+8)],fill=C("8a7c64"),width=4)
    d.rectangle([84,116,150,130],fill=C("232f63"))  # navy header band, no readable text
    d.rectangle([108,118,118,128],fill=C("b3232e")); d.rectangle([102,121,124,125],fill=C("b3232e"))
    d.line([(292,262),(348,196)],fill=C("3a3230"),width=8); poly(d,[(348,196),(360,178),(330,204)],C("c9a24a"),w=2)
    d.ellipse([316,252,356,282],fill=C("2e2a2c"),outline=INK,width=3)
    return im
reg(save(register_open(),"ENV_RegisterOpen_256.png"),"prop","state: open (closed exists)",(.5,.08),"E-11 register")

# ---------- war remains / graves ----------
def helmets():
    im=new(384,288); d=ImageDraw.Draw(im)
    d.ellipse([30,214,354,268],fill=C("7d6242"),outline=INK,width=3)
    for cx,base,s,tilt in [(112,232,1.0,0),(226,244,.82,10),(308,226,.66,-8)]:
        r=int(58*s)
        d.pieslice([cx-r,base-r*2,cx+r,base],180,360,fill=C("8a8d90"),outline=INK,width=3)
        d.rectangle([cx-r,base-16,cx+r,base],fill=C("6e7276"),outline=INK,width=3)
        d.rectangle([cx-r+10,base-r*2+16,cx-r+26,base-18],fill=C("c9ccce"))
        d.rectangle([cx-7,base-58*s,cx+7,base-18],fill=C("3a3d40"))
        for x in range(cx-r+14,cx+r-8,22): d.ellipse([x,base-13,x+8,base-5],fill=C("c9a24a"))
    grass_tufts(d,[(R.randint(40,340),R.randint(238,264)) for _ in range(14)],12,("8a9a58","6f7d3c","49682f"))
    speckle(im,mask_of(im),[C("9a6530"),C("5a5148")],500)  # rust, desaturated
    return im
reg(save(helmets(),"ENV_WarHelmetCluster_256.png"),"prop","variant cluster x3 (hero helmet exists)",(.5,.07),"E-07")
def shield_weapons():
    im=new(448,320); d=ImageDraw.Draw(im)
    d.ellipse([26,246,422,300],fill=C("7d6242"),outline=INK,width=3)
    # cracked shield, faded navy/red-cross torn paint
    poly(d,[(96,52),(236,52),(236,168),(166,258),(96,168)],C("6e7276"),w=4)
    poly(d,[(112,68),(220,68),(220,160),(166,232),(112,160)],C("2c3866"),w=2)
    d.rectangle([156,84,176,196],fill=C("8e3a3a")); d.rectangle([126,124,206,144],fill=C("8e3a3a"))
    d.line([(120,60),(176,140),(150,220)],fill=INK,width=5)
    # broken sword + spear
    d.line([(268,262),(392,96)],fill=C("b9bcbe"),width=16); d.line([(268,262),(392,96)],fill=INK,width=3)
    poly(d,[(392,96),(420,66),(404,116)],C("d8dbdc"))
    d.line([(244,286),(300,232)],fill=C("5d3d22"),width=14); d.line([(282,250),(318,286)],fill=C("c9a24a"),width=10)
    d.line([(330,286),(420,180)],fill=C("7a5230"),width=11); poly(d,[(420,180),(444,138),(398,158)],C("b9bcbe"))
    speckle(im,mask_of(im),[C("9a6530"),C("4a4446")],600)
    return im
reg(save(shield_weapons(),"ENV_BrokenShieldWeapons_256.png"),"prop","cluster: cracked shield + broken weapons",(.5,.06),"E-07")
def remains():
    im=new(448,384); d=ImageDraw.Draw(im)
    d.ellipse([30,300,418,362],fill=C("6b5136"),outline=INK,width=3)
    # armour-covered remains, non-graphic: breastplate, pauldron, stakes, cloth
    poly(d,[(120,300),(150,176),(300,176),(332,300)],C("7d8084"),w=4)
    poly(d,[(150,176),(300,176),(288,232),(162,232)],C("9a9da0"),w=2)
    d.line([(225,182),(225,296)],fill=C("4a4d50"),width=6)
    for y in (246,272): d.line([(140,y),(314,y)],fill=C("5a5d60"),width=5)
    d.ellipse([84,196,176,268],fill=C("8a8d90"),outline=INK,width=3)
    d.ellipse([282,196,368,264],fill=C("6e7276"),outline=INK,width=3)
    poly(d,[(170,300),(225,258),(286,300)],C("4a4a58"),w=2)  # faded cloth, not purple signal
    for x in (64,392):
        wood_post(d,x,120,318,20); poly(d,[(x,84),(x+16,124),(x-16,124)],C("8a5f36"))
    grass_tufts(d,[(R.randint(50,400),R.randint(318,356)) for _ in range(16)],14,("8a9a58","5a7d3c","49682f"))
    speckle(im,mask_of(im),[C("9a6530"),C("55483a")],700)
    return im
reg(save(remains(),"ENV_RemainsArmourCluster_256.png"),"prop","cluster, non-graphic armour-covered",(.5,.06),"E-07")
def grave(broken=False):
    im=new(256,384 if not broken else 320); d=ImageDraw.Draw(im); base=im.height-28
    d.ellipse([22,base-24,234,base+22],fill=C("4e5c3a"),outline=INK,width=3)
    if not broken:
        poly(d,[(70,base),(70,110),(128,52),(186,110),(186,base)],C("b8ab94"),w=4)
        poly(d,[(88,base-8),(88,118),(128,76),(168,118),(168,base-8)],C("c9bd9a"),w=2)
        for i in range(4): d.line([(102,150+i*34),(154,150+i*34)],fill=C("8a7c64"),width=6)  # carved marks only
        d.ellipse([112,104,144,136],outline=C("8a7c64"),width=5)
    else:
        poly(d,[(64,base),(70,150),(120,118),(150,168),(188,140),(192,base)],C("a99a7e"),w=4)
        d.line([(96,base-10),(140,190)],fill=C("6e6252"),width=6)
        poly(d,[(168,base),(206,base-64),(238,base)],C("978a6e"),w=3)
    for x,y in [(52,base-6),(196,base-2),(128,base+8)]:
        for k in range(6): d.line([(x,y),(x+R.randint(-16,16),y-R.randint(24,48))],fill=C("5a7d3c"),width=4)
    speckle(im,mask_of(im),[C("d8cdb2"),C("6f7d52"),C("8a7c64")],600)
    return im
reg(save(grave(),"ENV_GraveVariantB_256.png"),"prop","variant B upright",(.5,.06),"E-12 (only A existed)")
reg(save(grave(True),"ENV_GraveVariantC_Broken_256.png"),"prop","variant C broken marker",(.5,.07),"E-12")
def grave_flowers():
    im=new(320,256); d=ImageDraw.Draw(im)
    d.ellipse([26,190,294,240],fill=C("4e5c3a"),outline=INK,width=3)
    for _ in range(26):
        x,y=R.randint(50,270),R.randint(120,214)
        d.line([(x,224),(x+R.randint(-8,8),y)],fill=C("49682f"),width=4)
        c=R.choice(["e8e2d4","d9c9a8","c9a8b8"])  # restrained, no coral/gold signal
        for dx,dy in [(0,-12),(-11,0),(11,0),(0,10)]: d.ellipse([x+dx-9,y+dy-9,x+dx+9,y+dy+9],fill=C(c),outline=C("8a7c64"),width=2)
        d.ellipse([x-5,y-5,x+5,y+5],fill=C("b8a05a"))
    grass_tufts(d,[(R.randint(40,280),R.randint(206,236)) for _ in range(12)],10)
    return im
reg(save(grave_flowers(),"ENV_GraveFlowers_256.png"),"prop","variant: grave flowers",(.5,.08),"E-12")

# ---------- Millow tally, Veywatch notice, palisade gate, fences, hay cart, corruption front ----------
def tally():
    im=new(384,512); d=ImageDraw.Draw(im)
    wood_post(d,96,150,478,30); wood_post(d,288,150,478,30)
    poly(d,[(48,150),(192,84),(336,150),(336,182),(48,182)],C("7a4a2e"))  # roof
    poly(d,[(72,182),(312,182),(312,404),(72,404)],C("c9b083"),w=4)
    d.rectangle([72,182,312,222],fill=C("8a5f36"),outline=INK,width=3)
    for i in range(5):  # tally rows: carved marks, no text
        y=248+i*32; d.line([(92,y),(292,y)],fill=C("a98a5f"),width=3)
        for k in range(R.randint(3,7)):
            x=104+k*26; d.line([(x,y-12),(x,y+8)],fill=C("5d3d22"),width=5)
        d.line([(196,y-14),(236,y+10)],fill=C("5d3d22"),width=5)
    d.ellipse([52,452,332,500],fill=C("7d6242"),outline=INK,width=3)
    speckle(im,mask_of(im),[C("e0cda2"),C("8a6b42")],600)
    return im
reg(save(tally(),"ENV_TallyBoard_256.png"),"prop","Millow tally board",(.5,.05),"E-13 (was 0)")
def notice():
    im=new(384,576); d=ImageDraw.Draw(im)
    wood_post(d,192,120,540,36)
    poly(d,[(64,120),(192,52),(320,120),(320,150),(64,150)],C("3f4a5e"))  # slate cap
    poly(d,[(84,150),(300,150),(300,420),(84,420)],C("8a5f36"),w=4)
    d.rectangle([84,150,300,206],fill=C("232f63"),outline=INK,width=3)  # navy header = church/order
    d.rectangle([182,162,202,194],fill=C("b3232e")); d.rectangle([168,174,216,184],fill=C("b3232e"))
    for i,(x,y,w,h) in enumerate([(104,226,76,96),(196,226,84,72),(104,338,84,64),(204,314,76,88)]):
        d.rectangle([x,y,x+w,y+h],fill=C("efe6d2"),outline=INK,width=3)
        for k in range(3): d.line([(x+10,y+18+k*18),(x+w-10,y+18+k*18)],fill=C("8a7c64"),width=4)
        d.ellipse([x+w//2-6,y+2,x+w//2+6,y+14],fill=C("b3232e"),outline=INK,width=2)
    d.ellipse([92,508,292,556],fill=C("6e6252"),outline=INK,width=3)
    speckle(im,mask_of(im),[C("a3764a"),C("5d3d22")],500)
    return im
reg(save(notice(),"ENV_NoticePost_256.png"),"prop","Veywatch register/notice post",(.5,.05),"E-14 (was 0)")
def palisade_gate():
    im=new(768,640); d=ImageDraw.Draw(im)
    for side,x0 in [(0,40),(1,520)]:
        for i in range(4):
            x=x0+i*56; h=380+((i*37)%50)
            poly(d,[(x,560),(x,560-h+40),(x+26,560-h),(x+52,560-h+40),(x+52,560)],C("7a5230") if i%2 else C("8a5f36"))
            d.line([(x+14,560-h+70),(x+14,540)],fill=C("5d3d22"),width=4)
        d.rectangle([x0-6,300,x0+224,332],fill=C("5d3d22"),outline=INK,width=3)
        d.rectangle([x0-6,452,x0+224,484],fill=C("5d3d22"),outline=INK,width=3)
    # gate doors ajar-closed with navy banner strip
    for x0 in (282,392):
        poly(d,[(x0,560),(x0,250),(x0+104,220),(x0+104,560)],C("6b4726"),w=4)
        for i in range(3): d.line([(x0+26+i*28,246),(x0+26+i*28,548)],fill=C("4e3319"),width=5)
        d.rectangle([x0+8,330,x0+96,362],fill=C("3a3230"),outline=INK,width=3)
        d.rectangle([x0+8,470,x0+96,502],fill=C("3a3230"),outline=INK,width=3)
    d.rectangle([330,150,438,250],fill=C("232f63"),outline=INK,width=4)
    d.rectangle([374,166,394,234],fill=C("b3232e")); d.rectangle([350,192,418,212],fill=C("b3232e"))
    wood_post(d,384,96,180,24); poly(d,[(384,40),(406,98),(362,98)],C("c9a24a"))
    d.ellipse([250,540,518,596],fill=C("7d6242"),outline=INK,width=3)
    speckle(im,mask_of(im),[C("9a6b3d"),C("4e3319")],900)
    return im
reg(save(palisade_gate(),"ENV_PalisadeGate_256.png"),"prop","gate segment (straight existed)",(.5,.06),"E-14")
def fence(corner=False):
    im=new(512,320) if not corner else new(448,384); d=ImageDraw.Draw(im)
    def run(x0,y0,x1,y1,n):
        for i in range(n+1):
            x=x0+(x1-x0)*i//n; y=y0+(y1-y0)*i//n
            poly(d,[(x-13,y),(x-13,y-150),(x,y-172),(x+13,y-150),(x+13,y)],C("8a5f36"))
        for dy in (52,112): d.line([(x0,y0-dy),(x1,y1-dy)],fill=C("6b4726"),width=16); d.line([(x0,y0-dy-6),(x1,y1-dy-6)],fill=C("a3764a"),width=5)
    if not corner: run(56,272,456,272,4)
    else: run(48,300,224,212,2); run(224,212,400,300,2)
    grass_tufts(d,[(R.randint(30,im.width-30),R.randint(im.height-52,im.height-16)) for _ in range(14)],12)
    speckle(im,mask_of(im),[C("a3764a"),C("5d3d22")],500)
    return im
reg(save(fence(),"ENV_FenceStraight_256.png"),"prop","straight segment",(.5,.08),"E-10 (gate only existed)")
reg(save(fence(True),"ENV_FenceCorner_256.png"),"prop","corner segment",(.5,.07),"E-10")
def hay_cart():
    im=new(640,448); d=ImageDraw.Draw(im)
    iso_box(im,320,352,380,190,120,C("a3764a"),C("7a5230"),C("8a5f36")); d=ImageDraw.Draw(im)
    for i in range(6): d.line([(150+i*58,300),(190+i*58,352)],fill=C("5d3d22"),width=6)
    # hay mound
    d.ellipse([150,96,490,292],fill=C("c9a85a"),outline=INK,width=4)
    d.ellipse([196,116,444,250],fill=C("dcbf78"))
    for _ in range(90):
        x,y=R.randint(180,460),R.randint(130,260)
        d.line([(x,y),(x+R.randint(-34,34),y+R.randint(-16,16))],fill=C(R.choice(["b89344","e8d28f","a37f36"])),width=4)
    for cx in (196,444):
        d.ellipse([cx-62,300,cx+62,424],outline=C("5d3d22"),width=16)
        for a in range(0,360,45):
            d.line([(cx,362),(cx+52*math.cos(math.radians(a)),362+52*math.sin(math.radians(a)))],fill=C("7a5230"),width=8)
        d.ellipse([cx-16,346,cx+16,378],fill=C("3a3230"),outline=INK,width=3)
    d.line([(500,330),(606,392)],fill=C("5d3d22"),width=14); d.line([(486,356),(592,418)],fill=C("5d3d22"),width=14)
    speckle(im,mask_of(im),[C("8a6b42"),C("5d3d22")],500)
    return im
reg(save(hay_cart(),"ENV_HayBaleCart_256.png"),"prop","Millow hay cart",(.5,.06),"E-13")
def corruption_front():
    im=new(640,448); d=ImageDraw.Draw(im)
    d.ellipse([30,356,610,428],fill=C("241238"),outline=INK,width=3)  # purple = corruption
    for cx,h,w in [(110,250,90),(230,340,110),(360,280,96),(480,360,104),(566,220,76)]:
        poly(d,[(cx-w//2,392),(cx-14,392-h),(cx+10,392-h-46),(cx+w//2,392)],C("2c1850"),w=4)
        poly(d,[(cx-14,392-h),(cx+10,392-h-46),(cx+26,392-h+90),(cx+4,392)],C("4a2a7e"),w=2)
        d.line([(cx+2,392-h-30),(cx+8,380)],fill=C("8a5ac9"),width=5)  # magenta-violet edge
    for x,y in [(150,392),(330,406),(520,396)]:
        d.ellipse([x-52,y-18,x+52,y+18],fill=C("3a1e66"),outline=C("8a5ac9"),width=3)
    speckle(im,mask_of(im),[C("5e3a9e"),C("1a0c30")],700)
    return im
reg(save(corruption_front(),"ENV_CorruptionFrontEdge_256.png"),"prop","front-edge wall segment",(.5,.06),"E-05 boundary (diegetic wall)")

# ---------- QC + manifest + contact sheet ----------
qc={}
for a in assets:
    im=Image.open(os.path.join(OUT,a["file"])).convert("RGBA"); arr=np.array(im)
    alpha=arr[:,:,3]; semi=int(((alpha>0)&(alpha<255)).sum())
    rgb=arr[:,:,:3].astype(int); op=alpha==255
    magenta=int((op&(rgb[:,:,0]>200)&(rgb[:,:,1]<80)&(rgb[:,:,2]>200)).sum())
    purple=int((op&(rgb[:,:,2]>rgb[:,:,0]+25)&(rgb[:,:,2]>rgb[:,:,1]+40)&(rgb[:,:,2]>90)).sum())
    red=int((op&(rgb[:,:,0]>150)&(rgb[:,:,0]>rgb[:,:,1]+70)&(rgb[:,:,0]>rgb[:,:,2]+50)).sum())
    navy=int((op&(rgb[:,:,2]>70)&(rgb[:,:,2]>rgb[:,:,0]+35)&(rgb[:,:,0]<80)).sum())
    n=max(1,int(op.sum()))
    qc[a["file"]]=dict(semi_alpha_px=semi,magenta_px=magenta,opaque_px=int(op.sum()),
      vivid_purple_ratio=round(purple/n,4),bright_red_ratio=round(red/n,4),navy_ratio=round(navy/n,4))
    a["qc"]=qc[a["file"]]
json.dump(dict(status="CANDIDATE - maker does not self-promote; independent QC/playtest owed",
  ppu=256,gate="Gate 1A NOT passed",count=len(assets),assets=assets),open(os.path.join(OUT,"manifest.json"),"w"),indent=1)
# contact sheet
cols=5; cellw,cellh=330,330; rows=math.ceil(len(assets)/cols)
sheet=Image.new("RGBA",(cols*cellw,rows*cellh),(38,34,48,255)); d=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",17)
except: font=ImageFont.load_default()
for i,a in enumerate(assets):
    x,y=(i%cols)*cellw,(i//cols)*cellh
    d.rectangle([x+6,y+6,x+cellw-6,y+cellh-6],fill=(232,226,212,255) if i%2 else (52,48,66,255))
    im=Image.open(os.path.join(OUT,a["file"])); im.thumbnail((cellw-24,cellh-52))
    sheet.alpha_composite(im,(x+(cellw-im.width)//2,y+8+(cellh-52-im.height)//2))
    d.text((x+12,y+cellh-40),a["file"].replace("_256.png",""),fill=(240,235,220,255) if i%2==0 else (40,34,48,255),font=font)
sheet.save(os.path.join(OUT,"contact-sheet.png"))
print(len(assets),"assets; semi total",sum(v["semi_alpha_px"] for v in qc.values()),
      "magenta total",sum(v["magenta_px"] for v in qc.values()))
for a in assets: print(a["file"],a["width_px"],a["height_px"],a["qc"])
