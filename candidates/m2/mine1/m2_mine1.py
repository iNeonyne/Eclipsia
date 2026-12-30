#!/usr/bin/env python3
"""M2 mine/cave biome 1: low-poly Robert-K muted Cainos tunnels/crystals/carts/rails/torches.
Python GLBs vertex colours flat, metres +Y base y=0 facing -Z. Candidate only.
No raw store art, no spend. Proof = software painter render, NOT in-engine/Robert-K."""
import json, math, os, random, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2mine1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(stone=C("#878579"),stone2=C("#767165"),stone3=C("#5F554C"),stone4=C("#94928B"),
 dark=C("#4A443C"),cave=C("#3E3A34"),moss=C("#6A7A3C"),dirt=C("#54382A"),dirt2=C("#6E4E36"),
 wood=C("#6B4A33"),wood2=C("#7A5A3E"),wood3=C("#8A6A48"),iron=C("#3E4248"),iron2=C("#565C63"),
 teal=C("#4E9A94"),teal2=C("#7FC4B8"),purple=C("#7A5E9E"),purple2=C("#9E84C4"),
 amber=C("#C48A3E"),amber2=C("#E0B266"),flame=C("#E8A24A"),flame2=C("#F4C86E"),
 gold=C("#C4A24A"),water=C("#4E7A7E"),cloth=C("#6E4A5E"),bone=C("#D8D0B8"))
class Mesh:
    def __init__(s,name): s.name=name; s.tris=[]
    def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
    def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
    def top(s,x0,z0,x1,z1,y,col,y1=None):
        y1=y if y1 is None else y1; s.quad((x0,y,z0),(x0,y1,z1),(x1,y1,z1),(x1,y,z0),col)
    def box(s,x0,y0,z0,x1,y1,z1,col,topcol=None):
        s.top(x0,z0,x1,z1,y1,topcol or col)
        s.quad((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),shade(col,0.85))
        s.quad((x1,y0,z1),(x0,y0,z1),(x0,y1,z1),(x1,y1,z1),shade(col,0.7))
        s.quad((x0,y0,z1),(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),shade(col,0.92))
        s.quad((x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0),shade(col,0.78))
        s.quad((x0,y0,z1),(x1,y0,z1),(x1,y0,z0),(x0,y0,z0),shade(col,0.6))
    def octa(s,cx,cy,cz,rx,ry,rz,col,tilt=0.0):
        ct,st=math.cos(tilt),math.sin(tilt)
        def R(p):
            x,y,z=p[0]-cx,p[1]-cy,p[2]-cz
            return (cx+x*ct-y*st,cy+x*st+y*ct,cz+z)
        t=R((cx,cy+ry,cz)); b=R((cx,cy-ry,cz))
        eq=[R((cx+rx,cy,cz)),R((cx,cy,cz+rz)),R((cx-rx,cy,cz)),R((cx,cy,cz-rz))]
        for i in range(4):
            s.tri(eq[i],eq[(i+1)%4],t,shade(col,1.08)); s.tri(eq[(i+1)%4],eq[i],b,shade(col,0.8))
    def cyl(s,cx,cz,y0,y1,r0,r1,col,n=8,cap=True):
        for i in range(n):
            a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n
            p=lambda r,y,a:(cx+r*math.cos(a),y,cz+r*math.sin(a))
            s.quad(p(r0,y0,a0),p(r0,y0,a1),p(r1,y1,a1),p(r1,y1,a0),shade(col,0.9+0.15*((i%3)/2)))
            if cap: s.tri((cx,y1,cz),p(r1,y1,a0),p(r1,y1,a1),shade(col,1.05))
    def beam(s,a,b,w,col):
        # square beam between points (octa-chain approx avoided: 4-sided prism)
        a=np.array(a,float); b=np.array(b,float); d=b-a; d=d/np.linalg.norm(d)
        u=np.cross(d,[0,0,1.0])
        if np.linalg.norm(u)<0.1: u=np.cross(d,[0,1.0,0])
        u=u/np.linalg.norm(u)*w; v=np.cross(d,u); v=v/np.linalg.norm(v)*w
        ca=[a+u+v,a+u-v,a-u-v,a-u+v]; cb=[b+u+v,b+u-v,b-u-v,b-u+v]
        for i in range(4):
            s.quad(tuple(ca[i]),tuple(ca[(i+1)%4]),tuple(cb[(i+1)%4]),tuple(cb[i]),shade(col,0.82+0.09*i))
        s.quad(tuple(ca[0]),tuple(ca[1]),tuple(ca[2]),tuple(ca[3]),shade(col,0.7))
        s.quad(tuple(cb[0]),tuple(cb[3]),tuple(cb[2]),tuple(cb[1]),shade(col,1.05))
    def bounds(s):
        p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)

def rubble(m,cx,cz,n,seed,spread=0.55,scale=1.0,cols=None):
    r=random.Random(seed); cols=cols or [PAL['stone'],PAL['stone2'],PAL['stone3']]
    for i in range(n):
        x=cx+r.uniform(-spread,spread); z=cz+r.uniform(-spread*0.7,spread*0.7)
        s=r.uniform(0.09,0.24)*scale
        m.octa(x,s*0.55,z,s,s*0.7,s*0.85,cols[i%len(cols)],tilt=r.uniform(-0.4,0.4))
def torch(m,x,y,z,scale=1.0):
    m.cyl(x,z,y,y+0.34*scale,0.035*scale,0.05*scale,PAL['wood'],n=6)
    m.cyl(x,z,y+0.30*scale,y+0.42*scale,0.09*scale,0.11*scale,PAL['iron'],n=8)
    m.octa(x,y+0.58*scale,z,0.10*scale,0.20*scale,0.10*scale,PAL['flame'])
    m.octa(x,y+0.62*scale,z,0.055*scale,0.13*scale,0.055*scale,PAL['flame2'])
def crystals(m,cx,cz,seed,cols,scale=1.0,base_y=0.0):
    m.octa(cx,base_y+0.10*scale,cz,0.34*scale,0.14*scale,0.30*scale,PAL['stone3'])
    for i,(dx,dz,h,tilt) in enumerate([(0,0,0.95,0.08),(-0.24,0.08,0.6,-0.35),(0.24,-0.05,0.68,0.38),
                                        (-0.12,-0.18,0.42,-0.15),(0.14,0.16,0.48,0.2)]):
        m.octa(cx+dx*scale,base_y+(h/2+0.05)*scale,cz+dz*scale,0.11*scale,h/2*scale,0.11*scale,
               cols[i%len(cols)],tilt=tilt)
def rock_wall(m,x0,x1,y1,z,seed,depth=0.7):
    """Irregular coursed boulders: varied box depth/shade + occasional octa cap, no slab/spikes."""
    r=random.Random(seed); y=0.0
    while y<y1:
        rh=r.uniform(0.55,0.8); x=x0-(0.25 if int(y*2)%2 else 0)
        while x<x1-0.05:
            w=r.uniform(0.7,1.15); xa,xb=max(x,x0),min(x+w,x1)
            if xb-xa>0.18:
                d=depth*r.uniform(0.8,1.25); zz=z+r.uniform(-0.07,0.07)
                col=[PAL['stone2'],PAL['stone3'],PAL['stone2'],PAL['stone']][r.randrange(4)]
                if r.random()<0.03: col=shade(PAL['moss'],0.85)
                m.box(xa+0.02,y+0.02,zz-d/2,xb-0.02,y+rh-0.02,zz+d/2,col)
                if r.random()<0.35:
                    m.octa((xa+xb)/2,y+rh*0.55,zz-d/2-0.04,(xb-xa)*0.30,rh*0.32,0.10,shade(col,1.07),tilt=r.uniform(-0.12,0.12))
            x+=w
        y+=rh
def mine_mouth(name,seed):
    m=Mesh(name)
    # rock face with dark tunnel opening centre, timber frame, sign, lanterns
    rock_wall(m,-3.2,-1.15,3.6,0,seed); rock_wall(m,1.15,3.2,3.6,0,seed+1)
    rock_wall(m,-1.3,1.3,3.6,0,seed+2)  # will overlap top; carve visually by dark mouth in front below
    # dark tunnel throat (recessed box interior faces via dark boxes)
    m.box(-1.05,0,-0.15,1.05,2.55,0.55,PAL['cave'])
    m.box(-0.85,0,-0.35,0.85,2.3,0.1,shade(PAL['cave'],0.55))
    # timber frame
    for sx in (-1,1):
        m.box(sx*1.05-0.14,0,-0.55,sx*1.05+0.14,2.7,-0.25,PAL['wood'])
        m.beam((sx*1.05,2.0,-0.4),(sx*0.35,2.62,-0.4),0.09,PAL['wood2'])
        torch(m,sx*1.45,1.5,-0.75)
        m.cyl(sx*1.45,-0.75,0,1.55,0.05,0.04,PAL['iron'],n=6)
    m.box(-1.35,2.55,-0.58,1.35,2.9,-0.22,PAL['wood2'])
    m.box(-1.5,2.9,-0.6,1.5,3.08,-0.2,PAL['wood'])
    # hanging sign (blank boards, no text claim)
    m.box(-0.55,3.08,-0.62,0.55,3.48,-0.5,PAL['wood3'])
    m.octa(0,3.28,-0.66,0.14,0.14,0.03,PAL['teal'])
    rubble(m,-2.2,-0.8,7,seed+3,spread=0.6); rubble(m,2.3,-0.8,7,seed+4,spread=0.6)
    crystals(m,-2.7,-0.55,seed,[PAL['teal'],PAL['teal2']],scale=0.65)
    return m
def tunnel_support(name,seed):
    m=Mesh(name)
    for sx in (-1,1):
        m.box(sx*1.1-0.15,0,-0.15,sx*1.1+0.15,2.6,0.15,PAL['wood'])
        m.box(sx*1.1-0.24,0,-0.24,sx*1.1+0.24,0.22,0.24,PAL['stone3'])
        m.beam((sx*1.1,1.75,0),(sx*0.4,2.55,0),0.085,PAL['wood2'])
        m.box(sx*1.1-0.17,1.15,-0.17,sx*1.1+0.17,1.3,0.17,PAL['iron'])
    m.box(-1.45,2.6,-0.18,1.45,2.92,0.18,PAL['wood2'])
    for x in (-0.9,-0.3,0.3,0.9):  # lagging planks on top
        m.box(x-0.26,2.92,-0.55,x+0.26,3.04,0.55,PAL['wood3'])
    torch(m,-1.1,1.55,-0.42)
    rubble(m,1.35,0.35,5,seed,spread=0.35,scale=0.8)
    return m
def rock_wall_seg(name,seed,vein=True):
    m=Mesh(name); rock_wall(m,-1.6,1.6,3.2,0,seed)
    if vein:
        for i,(x,y) in enumerate([(-0.8,1.6),(-0.45,1.95),(-0.1,1.7),(0.3,2.1),(0.65,1.8)]):
            m.octa(x,y,-0.48,0.10,0.22,0.10,[PAL['teal'],PAL['teal2']][i%2],tilt=0.5-0.2*i)
    rubble(m,-0.9,-0.75,6,seed+1,spread=0.55); rubble(m,1.0,-0.7,5,seed+2,spread=0.45)
    torch(m,1.35,1.35,-0.7); m.cyl(1.35,-0.7,0,1.4,0.05,0.04,PAL['iron'],n=6)
    return m
def rails(name,seed,curve=0.0):
    m=Mesh(name); r=random.Random(seed)
    # gravel bed: jittered low octa strip, not slab
    for i in range(9):
        z=-1.6+i*0.4; x=curve*(z*z)*0.12
        m.octa(x+r.uniform(-0.08,0.08),0.05,z,0.72,0.09,0.30,[PAL['dirt'],PAL['dirt2'],PAL['stone3']][i%3])
    for i in range(7):  # sleepers
        z=-1.5+i*0.5; x=curve*(z*z)*0.12
        m.box(x-0.62,0.08,z-0.11,x+0.62,0.17,z+0.11,[PAL['wood'],PAL['wood2']][i%2])
    for sx in (-0.38,0.38):  # rail bars segmented following curve
        for i in range(8):
            z0=-1.6+i*0.4; z1=z0+0.42
            m.beam((sx+curve*z0*z0*0.12,0.23,z0),(sx+curve*z1*z1*0.12,0.23,z1),0.045,PAL['iron2'])
    rubble(m,0.85,0.9,4,seed+1,spread=0.3,scale=0.65)
    return m
def mine_cart(name,seed,loaded=True):
    m=Mesh(name)
    # tapered hopper: stacked boxes narrowing down, iron bands, wheels on rail gauge
    m.box(-0.55,0.55,-0.8,0.55,1.15,0.8,PAL['wood2'])
    m.box(-0.62,1.08,-0.87,0.62,1.24,0.87,PAL['wood'])
    m.box(-0.42,0.32,-0.62,0.42,0.58,0.62,PAL['wood'])
    for z in (-0.6,0,0.6): m.box(-0.58,0.55,z-0.06,0.58,1.15,z+0.06,PAL['iron'])
    for sx in (-0.38,0.38):
        for z in (-0.55,0.55):
            m.cyl(sx,z,0.02,0.34,0.17,0.17,PAL['iron'],n=10)  # wheel lump (axis approx)
            m.octa(sx,0.18,z,0.06,0.06,0.20,PAL['iron2'])
    m.beam((-0.38,0.18,-0.55),(0.38,0.18,-0.55),0.05,PAL['iron'])
    m.beam((-0.38,0.18,0.55),(0.38,0.18,0.55),0.05,PAL['iron'])
    if loaded:
        rubble(m,0,0,14,seed,spread=0.38,scale=1.1,cols=[PAL['stone2'],PAL['stone3'],PAL['teal']])
        for (x,z) in [(-0.25,-0.4),(0.2,0.1),(-0.05,0.45)]:
            m.octa(x,1.32,z,0.13,0.12,0.13,PAL['stone2'],tilt=0.3)
            m.octa(x+0.08,1.42,z,0.06,0.12,0.06,PAL['teal2'],tilt=0.4)
    else:
        m.box(-0.45,0.95,-0.7,0.45,1.05,0.7,PAL['dark'])  # empty interior shadow
    m.octa(0,0.85,-0.92,0.09,0.09,0.05,PAL['gold'])  # coupling
    return m
def crystal_cluster(name,seed,cols,scale=1.15):
    m=Mesh(name); crystals(m,0,0,seed,cols,scale)
    rubble(m,0.55,0.4,5,seed+1,spread=0.35,scale=0.8)
    m.octa(-0.55,0.16,-0.3,0.2,0.18,0.18,PAL['stone3'],tilt=0.3)
    return m
def ore_pile(name,seed):
    m=Mesh(name); m.octa(0,0.18,0,0.85,0.34,0.7,PAL['dirt'])
    rubble(m,0,0,18,seed,spread=0.62,scale=1.2,cols=[PAL['stone2'],PAL['stone3'],PAL['amber']])
    for (x,z) in [(-0.3,-0.2),(0.35,0.15),(0,0.4)]:
        m.octa(x,0.48,z,0.07,0.14,0.07,PAL['teal2'],tilt=0.35)
    m.beam((0.75,0.05,0.55),(1.15,0.75,0.75),0.035,PAL['wood'])  # shovel handle
    m.octa(0.72,0.06,0.52,0.13,0.04,0.16,PAL['iron2'])
    return m
def torch_stand(name,seed):
    m=Mesh(name)
    for a in (0.4,2.5,4.6):
        m.beam((0.34*math.cos(a),0,0.34*math.sin(a)),(0,0.85,0),0.04,PAL['iron'])
    m.cyl(0,0,0.7,1.35,0.045,0.04,PAL['iron'],n=6)
    torch(m,0,1.3,0,scale=1.25)
    rubble(m,0.45,0.35,4,seed,spread=0.3,scale=0.7)
    return m
def lantern_post(name,seed):
    m=Mesh(name)
    m.box(-0.16,0,-0.16,0.16,0.25,0.16,PAL['stone3'])
    m.cyl(0,0,0.2,2.1,0.06,0.05,PAL['wood'],n=7)
    m.beam((0,2.05,0),(0,2.2,-0.55),0.05,PAL['wood2'])
    m.box(-0.17,1.55,-0.72,0.17,1.98,-0.38,PAL['iron'])
    m.box(-0.12,1.62,-0.67,0.12,1.91,-0.43,PAL['flame2'])
    m.octa(0,2.08,-0.55,0.24,0.12,0.24,PAL['iron'])
    return m
def scaffold(name,seed):
    m=Mesh(name)
    for sx in (-1,1):
        for sz in (-1,1):
            m.box(sx*0.95-0.09,0,sz*0.55-0.09,sx*0.95+0.09,2.3,sz*0.55+0.09,PAL['wood'])
        m.beam((sx*0.95,0.2,-0.55),(sx*0.95,2.1,0.55),0.05,PAL['wood2'])
        m.beam((sx*0.95,0.2,0.55),(sx*0.95,2.1,-0.55),0.05,PAL['wood2'])
    for i in range(5):  # deck planks
        m.box(-1.1,2.3,-0.62+i*0.27,1.1,2.42,-0.38+i*0.27,[PAL['wood2'],PAL['wood3']][i%2])
    m.box(-1.1,1.15,-0.62,1.1,1.25,-0.5,PAL['wood'])  # mid rail front
    # ladder
    for sx in (-0.25,0.25): m.beam((sx,0,-0.95),(sx,2.35,-0.62),0.04,PAL['wood2'])
    for i in range(6):
        y=0.3+i*0.36; m.beam((-0.25,y,-0.95+ (y/2.35)*0.33),(0.25,y,-0.95+(y/2.35)*0.33),0.03,PAL['wood3'])
    # bucket + rope on deck
    m.cyl(0.65,0.2,2.42,2.78,0.20,0.24,PAL['iron'],n=9)
    rubble(m,0.65,0.2,4,seed,spread=0.12,scale=0.55)
    torch(m,-0.85,2.42,-0.4,scale=0.9)
    return m
def winch(name,seed):
    m=Mesh(name)
    for sx in (-1,1):
        m.box(sx*0.75-0.11,0,-0.3,sx*0.75+0.11,1.15,0.3,PAL['wood'])
        m.beam((sx*0.75,0,0.55),(sx*0.75,1.0,0),0.06,PAL['wood2'])
    m.beam((-0.85,1.05,0),(0.85,1.05,0),0.16,PAL['wood2'])  # drum
    for x in (-0.5,-0.25,0,0.25,0.5):
        m.octa(x,1.05,0,0.07,0.20,0.20,PAL['dirt2'])
    m.beam((0,1.0,0.1),(0,0.35,0.85),0.025,PAL['bone'])  # rope
    m.cyl(0,0.9,0,0.38,0.22,0.26,PAL['iron'],n=9)        # bucket
    m.beam((0.9,1.05,0),(1.25,1.45,0),0.04,PAL['iron'])   # crank
    m.octa(1.28,1.48,0,0.06,0.06,0.06,PAL['wood3'])
    rubble(m,-0.9,0.6,4,seed,spread=0.3,scale=0.7)
    return m
def barrels_crates(name,seed):
    m=Mesh(name)
    for (x,z,h) in [(-0.55,0,0.85),(0.05,0.25,0.85),(-0.25,-0.45,0.8)]:
        m.cyl(x,z,0,h,0.30,0.27,PAL['wood2'],n=10)
        for y in (0.18,h-0.18): m.cyl(x,z,y,y+0.09,0.315,0.315,PAL['iron'],n=10,cap=False)
    m.box(0.55,0,-0.35,1.25,0.7,0.35,PAL['wood3'])
    m.box(0.62,0.7,-0.28,1.18,1.25,0.28,PAL['wood2'])
    for sx in (0.55,1.25): m.box(sx-0.05,0,-0.37,sx+0.05,0.7,0.37,PAL['wood'])
    torch(m,0.9,1.25,0,scale=0.85)
    return m
def powder_kegs(name,seed):
    m=Mesh(name)
    for (x,z) in [(-0.4,0),(0.25,0.2),(-0.05,-0.45)]:
        m.cyl(x,z,0,0.72,0.27,0.24,PAL['wood'],n=10)
        for y in (0.15,0.5): m.cyl(x,z,y,y+0.08,0.285,0.285,PAL['iron'],n=10,cap=False)
        m.octa(x,0.38,z-0.28,0.10,0.10,0.03,PAL['amber'])  # warning mark lump
    m.beam((0.55,0.05,0.55),(0.95,0.55,0.75),0.03,PAL['wood2'])  # pick handle
    m.beam((0.82,0.68,0.68),(1.12,0.5,0.82),0.035,PAL['iron2'])  # pick head
    rubble(m,-0.75,0.5,4,seed,spread=0.3,scale=0.65)
    return m
def stalagmites(name,seed):
    m=Mesh(name); m.octa(0,0.10,0,0.85,0.22,0.7,PAL['stone3'])
    for (x,z,h,rad) in [(0,0,1.7,0.34),(-0.5,0.25,1.0,0.24),(0.5,-0.2,1.25,0.27),
                        (-0.35,-0.4,0.65,0.18),(0.4,0.4,0.8,0.2)]:
        m.cyl(x,z,0.05,h,rad,0.03,PAL['stone2'],n=8)
        m.cyl(x,z,h*0.45,h*0.55,rad*0.72,rad*0.62,PAL['stone4'],n=8,cap=False)
    crystals(m,0.78,0.48,seed,[PAL['purple'],PAL['purple2']],scale=0.55)
    return m
def cave_pool(name,seed):
    m=Mesh(name); r=random.Random(seed)
    for i in range(10):  # irregular rim rocks
        a=i/10*2*math.pi; x,z=1.05*math.cos(a),0.78*math.sin(a)
        s=r.uniform(0.22,0.38)
        m.octa(x,s*0.5,z,s,s*0.65,s*0.85,[PAL['stone2'],PAL['stone3'],PAL['moss']][i%3],tilt=r.uniform(-0.3,0.3))
    m.cyl(0,0,0.03,0.10,0.95,0.95,PAL['water'],n=14)
    m.cyl(-0.25,-0.15,0.10,0.13,0.42,0.42,shade(PAL['water'],1.25),n=10)
    crystals(m,0.95,-0.65,seed,[PAL['teal'],PAL['teal2']],scale=0.6)
    for (x,z) in [(-0.8,0.55),(-0.6,0.7),(0.7,0.6)]:  # glow mushrooms
        m.cyl(x,z,0.05,0.28,0.045,0.06,PAL['bone'],n=6)
        m.octa(x,0.36,z,0.14,0.09,0.14,PAL['teal2'])
    return m
def gravel_floor(name,seed):
    m=Mesh(name); r=random.Random(seed)
    for ix in range(2):
        for iz in range(2):
            m.top(-1+ix,-1+iz,ix,iz,0.0,shade(PAL['dirt2'],0.94+0.05*((ix+iz)%2)))
    for ix in range(3):
        for iz in range(3):
            x=-0.68+ix*0.68+r.uniform(-0.05,0.05); z=-0.68+iz*0.68+r.uniform(-0.05,0.05)
            col=[PAL['dirt2'],PAL['stone3'],shade(PAL['dirt2'],0.92),shade(PAL['stone3'],1.08)][(ix*2+iz)%4]
            m.octa(x,0.02,z,r.uniform(0.40,0.48),0.06,r.uniform(0.38,0.46),col,tilt=r.uniform(-0.06,0.06))
    rubble(m,0,0,5,seed+1,spread=0.8,scale=0.45)
    return m
def tool_rack(name,seed):
    m=Mesh(name)
    for sx in (-0.8,0.8): m.box(sx-0.07,0,-0.07,sx+0.07,1.5,0.07,PAL['wood'])
    m.box(-0.95,1.32,-0.08,0.95,1.48,0.08,PAL['wood2'])
    m.box(-0.95,0.35,-0.08,0.95,0.47,0.08,PAL['wood2'])
    for i,x in enumerate((-0.55,-0.18,0.2,0.58)):  # picks/shovels leaning
        m.beam((x,0.05,-0.3),(x+0.08,1.3,-0.05),0.032,PAL['wood3'])
        if i%2: m.beam((x-0.18,1.38,-0.05),(x+0.3,1.22,-0.05),0.032,PAL['iron2'])
        else: m.octa(x+0.08,1.42,-0.05,0.11,0.15,0.03,PAL['iron2'])
    m.cyl(0.95,0.35,0,0.55,0.24,0.27,PAL['iron'],n=9)  # bucket
    torch(m,-0.95,1.48,-0.2,scale=0.9)
    return m
def shaft_frame(name,seed):
    m=Mesh(name)
    # square shaft rim + A-frame + hanging bucket (vertical mine shaft)
    for sx in (-1,1):
        m.box(sx*0.95-0.12,0,-1.0,sx*0.95+0.12,0.35,1.0,PAL['wood'])
        m.box(-1.0,0,sx*0.95-0.12,1.0,0.35,sx*0.95+0.12,PAL['wood2'])
        m.beam((sx*0.95,0.3,-0.8),(0,2.6,0),0.08,PAL['wood'])
        m.beam((sx*0.95,0.3,0.8),(0,2.6,0),0.08,PAL['wood'])
    m.box(-0.8,0.05,-0.8,0.8,0.3,0.8,PAL['cave'])  # dark shaft mouth
    m.beam((0,2.6,0),(0,1.15,0),0.025,PAL['bone'])
    m.cyl(0,0,0.72,1.15,0.30,0.35,PAL['iron'],n=10)
    rubble(m,0,0,5,seed,spread=0.18,scale=0.6,cols=[PAL['stone2'],PAL['teal']])
    torch(m,-1.25,1.0,-0.9); m.cyl(-1.25,-0.9,0,1.05,0.05,0.04,PAL['iron'],n=6)
    return m

MESHES=[mine_mouth("mine_mouth_a",11),tunnel_support("mine_support_a",21),
 rock_wall_seg("mine_rockwall_vein_a",31),rock_wall_seg("mine_rockwall_b",41,vein=False),
 rails("mine_rails_straight_a",51),rails("mine_rails_curve_b",61,curve=1.0),
 mine_cart("mine_cart_loaded_a",71,True),mine_cart("mine_cart_empty_b",81,False),
 crystal_cluster("mine_crystal_teal_a",91,[PAL['teal'],PAL['teal2']]),
 crystal_cluster("mine_crystal_amber_b",101,[PAL['amber'],PAL['amber2']],1.0),
 ore_pile("mine_ore_pile_a",111),torch_stand("mine_torch_stand_a",121),
 lantern_post("mine_lantern_a",131),scaffold("mine_scaffold_a",141),
 winch("mine_winch_a",151),barrels_crates("mine_barrels_a",161),
 powder_kegs("mine_powder_a",171),stalagmites("mine_stalagmite_a",181),
 cave_pool("mine_pool_a",191),gravel_floor("mine_gravel_a",201),
 tool_rack("mine_toolrack_a",211),shaft_frame("mine_shaft_a",221)]

def write_glb(mesh,path):
    pos=[];nor=[];col=[];idx=[]
    for a,b,c,cl in mesh.tris:
        n=np.cross(b-a,c-a); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.])
        base=len(pos)//3
        for v in (a,b,c): pos+=list(map(float,v)); nor+=list(map(float,n)); col+=[*cl,1.0]
        idx+=[base,base+1,base+2]
    pos=np.array(pos,np.float32);nor=np.array(nor,np.float32);col=np.array(col,np.float32);idx=np.array(idx,np.uint32)
    blobs=[pos.tobytes(),nor.tobytes(),col.tobytes(),idx.tobytes()]; views=[];off=0
    for bl in blobs:
        views.append({"buffer":0,"byteOffset":off,"byteLength":len(bl)}); off+=len(bl); off+=(-off)%4
    binbuf=b""
    for bl in blobs: binbuf+=bl; binbuf+=b"\x00"*((-len(binbuf))%4)
    p3=pos.reshape(-1,3)
    gltf={"asset":{"version":"2.0","generator":"m2_mine1.py (Python, candidate)"},
     "scene":0,"scenes":[{"nodes":[0]}],"nodes":[{"mesh":0,"name":mesh.name}],
     "meshes":[{"name":mesh.name,"primitives":[{"attributes":{"POSITION":0,"NORMAL":1,"COLOR_0":2},"indices":3,"material":0,"mode":4}]}],
     "materials":[{"name":"vertex_colour_muted","pbrMetallicRoughness":{"baseColorFactor":[1,1,1,1],"metallicFactor":0,"roughnessFactor":0.95},"doubleSided":True}],
     "accessors":[{"bufferView":0,"componentType":5126,"count":len(p3),"type":"VEC3","min":p3.min(0).tolist(),"max":p3.max(0).tolist()},
       {"bufferView":1,"componentType":5126,"count":len(p3),"type":"VEC3"},
       {"bufferView":2,"componentType":5126,"count":len(p3),"type":"VEC4"},
       {"bufferView":3,"componentType":5125,"count":len(idx),"type":"SCALAR"}],
     "bufferViews":views,"buffers":[{"byteLength":len(binbuf)}]}
    js=json.dumps(gltf,separators=(",",":")).encode(); js+=b" "*((-len(js))%4)
    total=12+8+len(js)+8+len(binbuf)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,total))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(binbuf),0x004E4942)); f.write(binbuf)
def parse_glb(path):
    d=open(path,"rb").read(); magic,ver,total=struct.unpack("<III",d[:12])
    assert magic==0x46546C67 and total==len(d),path
    jl,jt=struct.unpack("<II",d[12:20]); g=json.loads(d[20:20+jl])
    return g,g["accessors"][0]["min"],g["accessors"][0]["max"],g["accessors"][3]["count"]//3

def render(items,W=480,H=270,night=False,scale=33,cam_yaw=0.7,lights=()):
    img=Image.new("RGB",(W,H),(22,24,36) if night else (108,112,104))
    dr=ImageDraw.Draw(img,"RGBA"); cy,sy=math.cos(cam_yaw),math.sin(cam_yaw); pitch=0.62
    def proj(p):
        x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
        return (W/2+xr*scale,H*0.86-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
    tris=[]
    for mesh,ox,oz,sc,rot,oy in items:
        cr,sr=math.cos(rot),math.sin(rot)
        for a,b,c,col in mesh.tris:
            pts=[]
            for v in (a,b,c):
                x,z=v[0]*sc,v[2]*sc
                pts.append(np.array([ox+x*cr-z*sr,oy+v[1]*sc,oz+x*sr+z*cr]))
            n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n)
            n=n/ln if ln>1e-9 else np.array([0,1,0.])
            if n[1]<0: n=-n
            light=max(0.5,0.72+0.42*max(0,n@np.array([-0.45,0.8,-0.4])))
            cc=shade(col,light*(0.5 if night else 1.0))
            if night: cc=tuple(min(1,cc[i]*[0.8,0.88,1.2][i]+[0.015,0.025,0.06][i]) for i in range(3))
            pr=[proj(p) for p in pts]
            tris.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],tuple(int(x*255) for x in cc)))
    for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
    for (x,y,z) in lights:
        px,py,_=proj((x,y,z))
        for r,a in [(34,22),(21,34),(10,64)]:
            dr.ellipse([px-r,py-r*0.5,px+r,py+r*0.5],fill=(255,176,92,a))
        dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,224,170,255))
    return img

by={m.name:m for m in MESHES}
def P(name,x,z,rot=0,sc=1,oy=0): return (by[name],x,z,sc,rot,oy)
scene=[]
for gx in range(-3,4):
    for gz in range(-2,3):
        scene.append(P("mine_gravel_a",gx*2.02,gz*2.02,rot=(gx*7+gz*13)%4*math.pi/2))
scene+=[
 P("mine_mouth_a",0,-4.4),
 P("mine_rockwall_vein_a",-4.9,-4.0,rot=0.25),P("mine_rockwall_b",4.9,-4.0,rot=-0.25),
 P("mine_rockwall_b",-6.3,-1.2,rot=math.pi/2),P("mine_rockwall_vein_a",6.3,-1.2,rot=-math.pi/2),
 # rails from mouth toward camera, cart on them
 P("mine_rails_straight_a",0,-2.2),P("mine_rails_straight_a",0,1.0),P("mine_rails_curve_b",0.35,4.1),
 P("mine_cart_loaded_a",0,0.6),P("mine_cart_empty_b",2.9,3.4,rot=0.5),
 P("mine_support_a",-2.6,-1.6),P("mine_support_a",2.6,-1.6),
 P("mine_scaffold_a",-4.3,0.6,rot=0.3),P("mine_shaft_a",4.4,0.9,rot=-0.2),
 P("mine_ore_pile_a",-2.3,1.7),P("mine_ore_pile_a",2.4,-3.1,rot=1.2,sc=0.85),
 P("mine_crystal_teal_a",-5.3,3.0),P("mine_crystal_amber_b",5.4,3.2),
 P("mine_stalagmite_a",-5.6,-2.9),P("mine_pool_a",4.9,-2.7),
 P("mine_barrels_a",-3.6,3.6,rot=0.4),P("mine_powder_a",3.7,4.3,rot=-0.3),
 P("mine_winch_a",-1.9,-3.3,rot=0.2),P("mine_toolrack_a",2.0,2.3,rot=-0.4),
 P("mine_torch_stand_a",-1.6,3.2),P("mine_torch_stand_a",1.7,-0.9),
 P("mine_lantern_a",-3.4,-3.4),P("mine_lantern_a",3.4,1.8,rot=0.6),
]
placements=[{"mesh":it[0].name,"x":it[1],"z":it[2],"rot_y":round(it[4],3),"scale":it[3]} for it in scene]
lights=[(-1.45,2.2,-5.1),(1.45,2.2,-5.1),(-1.6,2.0,3.2),(1.7,2.0,-0.9),(-3.4,1.9,-3.9),(0,1.6,-3.6)]
stats=[]
for m in MESHES:
    p=os.path.join(OUT,m.name+".glb"); write_glb(m,p)
    g,mn,mx,tris=parse_glb(p); assert tris==len(m.tris)
    stats.append(dict(name=m.name,tris=tris,size_m=[round(mx[i]-mn[i],3) for i in range(3)],
        min_y=round(mn[1],4),max_y=round(mx[1],3),file=m.name+".glb",bytes=os.path.getsize(p)))
    print(m.name,tris,[round(mx[i]-mn[i],2) for i in range(3)])
render(scene,scale=29,lights=lights).save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,scale=29,night=True,lights=lights).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(960,950),(186,190,180)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(MESHES):
    mn,mx=m.bounds(); sc=min(150/max(mx[0]-mn[0],0.3),108/max(mx[1],0.3))
    tile=render([(m,0,0,1,-0.25,0)],W=192,H=168,scale=min(sc,58))
    x0,y0=(i%5)*192,(i//5)*190
    sheet.paste(tile,(x0,y0)); dr.text((x0+6,y0+170),f"{i+1} {m.name[5:]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
COL={"mine_mouth_a":"blocked_rock_tunnel_mouth_interact","mine_support_a":"pass_through_frame_posts_blocked",
 "mine_rails_straight_a":"flat_walkable_rails","mine_rails_curve_b":"flat_walkable_rails",
 "mine_cart_loaded_a":"blocked_cart_on_rails","mine_cart_empty_b":"blocked_cart",
 "mine_gravel_a":"flat_walkable","mine_pool_a":"water_blocked_centre","mine_shaft_a":"pit_blocked_centre",
 "mine_scaffold_a":"blocked_legs_deck_walkable_proposal"}
anchors={}
for s in stats:
    anchors[s["name"]]={"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
      "collision":{"type":COL.get(s["name"],"blocked_cylinder_or_box_proposal"),
                   "note":"proposal only, not engine-tested; front -Z, base y=0, rail gauge 0.76m centres"},
      "anchors":{"torch_light":"where flame mesh sits (see MANIFEST)","interact":"front -Z centre"},
      "lod1":"merge rock rows; drop rubble/sleepers detail; crystals 5->3",
      "y_sort":"base origin y=0"}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
print("OK",len(MESHES),"meshes total tris",sum(s['tris'] for s in stats),"placements",len(scene))
