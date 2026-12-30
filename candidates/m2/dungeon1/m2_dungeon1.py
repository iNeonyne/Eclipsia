#!/usr/bin/env python3
"""M2 dungeon/cave kit 1: low-poly stone arches/pillars/torches/crystals/rubble/gates.
Python GLBs vertex colours flat, metres +Y base y=0 facing -Z. Candidate only.
No raw store art, no spend. Proof = software painter render, NOT in-engine."""
import json, math, os, random, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2dungeon1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(stone=C("#878579"),stone2=C("#767165"),stone3=C("#5F554C"),stone4=C("#94928B"),
 dark=C("#4A443C"),moss=C("#6A7A3C"),moss2=C("#72751B"),dirt=C("#54382A"),
 wood=C("#6B4A33"),wood2=C("#7A5A3E"),iron=C("#3E4248"),iron2=C("#565C63"),
 teal=C("#4E9A94"),teal2=C("#7FC4B8"),purple=C("#7A5E9E"),purple2=C("#9E84C4"),
 flame=C("#E8A24A"),flame2=C("#F4C86E"),ember=C("#C46A3A"),bone=C("#D8D0B8"),
 gold=C("#C4A24A"),cloth=C("#6E4A5E"),water=C("#4E7A7E"))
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
        # tilted crystal/rock: rotate around Z by tilt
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
    def bounds(s):
        p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)

def stone_wall(m,x0,x1,y0,y1,z,depth,seed,skip=None):
    """Segmented coursed stones, varied depth/shade - no flat slab."""
    r=random.Random(seed); rows=max(2,int((y1-y0)/0.42)); rh=(y1-y0)/rows
    for j in range(rows):
        yy=y0+j*rh; x=x0-(0.3 if j%2 else 0)
        while x<x1-0.05:
            w=r.uniform(0.45,0.75); xa,xb=max(x,x0),min(x+w,x1)
            if xb-xa>0.12 and not (skip and skip((xa+xb)/2,yy+rh/2)):
                d=depth*r.uniform(0.85,1.15)
                col=[PAL['stone'],PAL['stone2'],PAL['stone4'],PAL['stone3']][r.randrange(4)]
                if r.random()<0.12: col=PAL['moss']
                m.box(xa+0.015,yy+0.015,z-d/2,xb-0.015,yy+rh-0.015,z+d/2,col)
            x+=w
def rubble(m,cx,cz,n,seed,spread=0.55,scale=1.0):
    r=random.Random(seed)
    for i in range(n):
        x=cx+r.uniform(-spread,spread); z=cz+r.uniform(-spread*0.7,spread*0.7)
        s=r.uniform(0.09,0.24)*scale
        m.octa(x,s*0.55,z,s,s*0.7,s*0.85,[PAL['stone'],PAL['stone2'],PAL['stone3']][i%3],tilt=r.uniform(-0.4,0.4))
def torch(m,x,y,z,scale=1.0):
    m.cyl(x,z,y,y+0.34*scale,0.035*scale,0.05*scale,PAL['wood'],n=6)
    m.cyl(x,z,y+0.30*scale,y+0.42*scale,0.09*scale,0.11*scale,PAL['iron'],n=8)
    m.octa(x,y+0.58*scale,z,0.10*scale,0.20*scale,0.10*scale,PAL['flame'])
    m.octa(x,y+0.62*scale,z,0.055*scale,0.13*scale,0.055*scale,PAL['flame2'])
def crystals(m,cx,cz,seed,cols,scale=1.0):
    r=random.Random(seed)
    m.octa(cx,0.10*scale,cz,0.34*scale,0.14*scale,0.30*scale,PAL['stone3'])
    for i,(dx,dz,h,tilt) in enumerate([(0,0,0.95,0.08),(-0.24,0.08,0.6,-0.35),(0.24,-0.05,0.68,0.38),
                                        (-0.12,-0.18,0.42,-0.15),(0.14,0.16,0.48,0.2)]):
        m.octa(cx+dx*scale,(h/2+0.05)*scale,cz+dz*scale,0.11*scale,h/2*scale,0.11*scale,
               cols[i%len(cols)],tilt=tilt)

def archway(name,seed,broken=False):
    m=Mesh(name)
    # two jambs + segmented arch ring, opening 1.6w x 2.3h, total ~3.0w 3.4h
    for sx in (-1,1):
        stone_wall(m,sx*0.8 if sx>0 else -1.5,sx*1.5 if sx>0 else -0.8,0,2.3,0,0.55,seed+sx)
        m.box(sx*1.15-0.42,0,-0.36,sx*1.15+0.42,0.28,0.36,PAL['stone3'])  # plinth
        m.box(sx*1.15-0.42,2.14,-0.36,sx*1.15+0.42,2.38,0.36,PAL['stone4']) # capital
    # arch voussoirs
    n=11 if not broken else 7
    for i in range(n):
        a=math.pi*(i+0.5)/11; cx,cy=1.15*math.cos(a),2.3+0.95*math.sin(a)
        m.octa(cx,cy,0,0.34,0.38,0.30,[PAL['stone'],PAL['stone4'],PAL['stone2']][i%3],tilt=a-math.pi/2)
    m.octa(0,3.38,0,0.20,0.30,0.32,PAL['stone4'])  # keystone-ish
    if broken: rubble(m,0.7,0.45,9,seed+3)
    torch(m,-1.15,1.55,-0.42); torch(m,1.15,1.55,-0.42)
    return m
def pillar(name,seed,broken=False):
    m=Mesh(name); h=1.5 if broken else 3.2
    m.box(-0.42,0,-0.42,0.42,0.30,0.42,PAL['stone3'])
    m.cyl(0,0,0.30,h,0.34,0.30,PAL['stone'],n=10)
    for y in (0.85,1.6,2.35):
        if y<h-0.2: m.cyl(0,0,y,y+0.14,0.38,0.38,PAL['stone2'],n=10)
    if broken:
        m.octa(0.05,h+0.08,0,0.32,0.18,0.30,PAL['stone4'],tilt=0.25)
        rubble(m,0.55,0.4,8,seed)
        # fallen drum segment
        m.octa(0.85,0.24,0.55,0.34,0.24,0.30,PAL['stone'],tilt=0.5)
    else:
        m.box(-0.44,h,-0.44,0.44,h+0.26,0.44,PAL['stone4'])
        m.box(-0.36,h+0.26,-0.36,0.36,h+0.42,0.36,PAL['stone2'])
    # moss patches
    r=random.Random(seed)
    for _ in range(5):
        a=r.uniform(0,6.28); m.octa(0.33*math.cos(a),r.uniform(0.4,h-0.3),0.33*math.sin(a),0.09,0.13,0.09,PAL['moss'])
    return m
def wall_seg(name,seed,torch_=True):
    m=Mesh(name); stone_wall(m,-1.5,1.5,0,3.0,0,0.5,seed)
    m.box(-1.55,3.0,-0.32,1.55,3.22,0.32,PAL['stone3'])  # cap course
    m.box(-1.55,0,-0.34,1.55,0.26,0.34,PAL['dark'])      # base course
    if torch_:
        m.box(-0.06,1.5,-0.55,0.06,1.62,-0.25,PAL['iron'])  # sconce arm
        torch(m,0,1.58,-0.58)
    rubble(m,-1.1,-0.55,5,seed+1,spread=0.35,scale=0.8)
    return m
def wall_corner(name,seed):
    m=Mesh(name); stone_wall(m,-1.5,0.25,0,3.0,0,0.5,seed)
    # return wall along Z at x=0: coursed boxes rotated manually
    r=random.Random(seed+9)
    for j in range(7):
        y=j*0.43; z=-0.25
        while z<1.45:
            w=r.uniform(0.45,0.7); zb=min(z+w,1.5)
            col=[PAL['stone'],PAL['stone2'],PAL['stone4']][r.randrange(3)]
            m.box(-0.25,y+0.015,z+0.015,0.25,y+0.415,zb-0.015,col); z+=w
    m.box(-1.55,3.0,-0.32,0.32,3.22,0.32,PAL['stone3'])
    crystals(m,-1.0,-0.65,seed,[PAL['teal'],PAL['teal2']],scale=0.7)
    return m
def floor_tile(name,seed,cracked=False):
    m=Mesh(name); r=random.Random(seed)
    # irregular flagstones 3x3 jittered, gaps show dark dirt - not a slab
    for ix in range(4):  # segmented dark grout base (painter-sort safe, no slab)
        for iz in range(4):
            m.top(-1+ix*0.5,-1+iz*0.5,-0.5+ix*0.5,-0.5+iz*0.5,0.0,shade(PAL['dark'],0.9+0.1*((ix+iz)%2)))
    m.quad((-1,-0.06,-1),(1,-0.06,-1),(1,0,-1),(-1,0,-1),PAL['dark'])
    m.quad((1,-0.06,1),(-1,-0.06,1),(-1,0,1),(1,0,1),PAL['dark'])
    for ix in range(4):
        for iz in range(4):
            if cracked and ix in (1,2) and iz in (1,2): continue  # hole
            x=-0.75+ix*0.5+r.uniform(-0.025,0.025); z=-0.75+iz*0.5+r.uniform(-0.025,0.025)
            w=r.uniform(0.225,0.245); y=r.uniform(0.045,0.085)
            col=[PAL['stone4'],PAL['stone'],PAL['stone2'],PAL['stone']][(ix+iz*2)%4]
            if r.random()<0.15: col=PAL['moss']
            m.box(x-w,0,z-w*0.9,x+w,y,z+w*0.9,col)
    if cracked:
        m.box(-0.3,-0.5,-0.3,0.3,0.0,0.3,PAL['dark'])  # pit throat
        rubble(m,0.55,0.5,7,seed+2,spread=0.4)
        m.octa(-0.55,0.10,-0.5,0.16,0.08,0.14,PAL['bone'])  # bone-ish lump
    else:
        for _ in range(4): m.octa(r.uniform(-0.8,0.8),0.06,r.uniform(-0.8,0.8),0.07,0.035,0.06,PAL['stone3'])
    return m
def portcullis(name,seed,raised=False):
    m=Mesh(name)
    for sx in (-1,1):
        stone_wall(m,sx*1.0 if sx>0 else -1.5,sx*1.5 if sx>0 else -1.0,0,3.2,0,0.6,seed+sx)
    stone_wall(m,-1.5,1.5,2.85,3.45,0,0.6,seed+5)
    m.box(-1.55,3.45,-0.36,1.55,3.62,0.36,PAL['stone3'])
    yb=1.15 if raised else 0.12
    for i in range(7):  # vertical bars + spikes
        x=-0.9+i*0.3
        m.cyl(x,0,yb,2.9,0.045,0.045,PAL['iron'],n=6,cap=False)
        m.octa(x,yb-0.08,0,0.06,0.12,0.06,PAL['iron2'])
    for y in (yb+0.35,yb+1.05,yb+1.75):
        if y<2.85: m.box(-1.0,y,-0.05,1.0,y+0.09,0.05,PAL['iron2'])
    # winch chain + wheel side
    m.cyl(1.25,-0.45,1.7,1.85,0.26,0.26,PAL['wood'],n=10)
    for i in range(6): m.octa(1.25,2.0+i*0.16,-0.45,0.045,0.07,0.045,PAL['iron'])
    torch(m,-1.25,1.9,-0.45)
    return m
def iron_door(name,seed):
    m=Mesh(name)
    stone_wall(m,-1.5,-0.75,0,3.0,0,0.55,seed); stone_wall(m,0.75,1.5,0,3.0,0,0.55,seed+1)
    stone_wall(m,-1.5,1.5,2.55,3.25,0,0.55,seed+2)
    # plank door with iron bands, slightly ajar colour split
    for i in range(5):
        x=-0.72+i*0.30
        m.box(x,0.04,-0.09,x+0.27,2.5,0.09,[PAL['wood'],PAL['wood2']][i%2])
    for y in (0.45,1.35,2.2):
        m.box(-0.75,y,-0.14,0.75,y+0.16,-0.09,PAL['iron'])
        for i in range(6): m.octa(-0.6+i*0.24,y+0.08,-0.16,0.035,0.035,0.03,PAL['iron2'])
    m.octa(0.55,1.25,-0.20,0.10,0.12,0.04,PAL['iron2'])  # ring handle lump
    m.box(-0.85,2.5,-0.16,0.85,2.66,0.16,PAL['stone3'])  # lintel
    rubble(m,-1.15,-0.55,4,seed+3,spread=0.3,scale=0.75)
    return m
def crystal_cluster(name,seed,cols,scale=1.0):
    m=Mesh(name); crystals(m,0,0,seed,cols,scale)
    rubble(m,0.5,0.35,5,seed+1,spread=0.35,scale=0.8)
    return m
def rubble_pile(name,seed):
    m=Mesh(name); r=random.Random(seed)
    m.octa(0,0.16,0,0.75,0.30,0.6,PAL['dirt'])
    rubble(m,0,0,16,seed,spread=0.6,scale=1.25)
    m.box(-0.55,0.25,-0.14,0.15,0.48,0.14,PAL['stone2'])  # broken block
    m.cyl(0.55,0.3,0,0.42,0.20,0.20,PAL['stone'],n=9)     # drum chunk
    for i in range(3): m.octa(-0.3+i*0.22,0.34,-0.42,0.13,0.05,0.05,PAL['bone'],tilt=0.3*i)
    return m
def stalagmites(name,seed):
    m=Mesh(name); r=random.Random(seed)
    m.octa(0,0.10,0,0.85,0.22,0.7,PAL['stone3'])
    for (x,z,h,rad) in [(0,0,1.7,0.34),(-0.5,0.25,1.0,0.24),(0.5,-0.2,1.25,0.27),
                        (-0.35,-0.4,0.65,0.18),(0.4,0.4,0.8,0.2)]:
        m.cyl(x,z,0.05,h,rad,0.03,PAL['stone2'],n=8)
        m.cyl(x,z,h*0.45,h*0.55,rad*0.72,rad*0.62,PAL['stone4'],n=8,cap=False)
    crystals(m,0.75,0.45,seed,[PAL['purple'],PAL['purple2']],scale=0.55)
    # shallow pool
    m.cyl(-0.7,-0.55,0.02,0.07,0.34,0.34,PAL['water'],n=10)
    return m
def brazier(name,seed):
    m=Mesh(name)
    for a in (0.5,2.6,4.7):
        m.cyl(0.26*math.cos(a),0.26*math.sin(a),0,0.75,0.045,0.035,PAL['iron'],n=6)
    m.cyl(0,0,0.70,0.95,0.22,0.42,PAL['iron'],n=10)
    m.cyl(0,0,0.90,1.0,0.36,0.38,PAL['ember'],n=10)
    m.octa(0,1.28,0,0.24,0.36,0.24,PAL['flame']); m.octa(0.05,1.36,0,0.13,0.26,0.13,PAL['flame2'])
    rubble(m,0.55,0.4,4,seed,spread=0.3,scale=0.7)
    return m
def sarcophagus(name,seed):
    m=Mesh(name)
    m.box(-0.55,0,-1.05,0.55,0.22,1.05,PAL['stone3'])
    m.box(-0.48,0.22,-0.95,0.48,0.78,0.95,PAL['stone2'])
    m.box(-0.52,0.78,-0.98,0.52,0.94,0.98,PAL['stone4'])  # lid slab (carved, offset below)
    m.box(-0.30,0.94,-0.70,0.30,1.08,0.55,PAL['stone'])   # raised effigy body
    m.octa(0,1.10,-0.78,0.17,0.13,0.17,PAL['stone4'])    # head
    m.octa(0,1.16,0.05,0.10,0.10,0.10,PAL['teal'])       # chest gem
    for sx in (-0.52,0.52):
        for z in (-0.7,0,0.7): m.octa(sx,0.5,z,0.05,0.09,0.09,PAL['gold'])
    # lid slid ajar chunk beside
    m.box(0.75,0,0.35,1.15,0.16,1.05,PAL['stone'])
    torch(m,-0.95,0.55,-0.9,scale=1.3); m.cyl(-0.95,-0.9,0,0.6,0.05,0.04,PAL['iron'],n=6)
    return m
def altar(name,seed):
    m=Mesh(name)
    for i,(w,y) in enumerate([(1.5,0.22),(1.25,0.44),(1.0,0.66)]):
        m.box(-w, i*0.22,-w*0.62,w,y,w*0.62,[PAL['stone3'],PAL['stone2'],PAL['stone']][i])
    m.box(-0.55,0.66,-0.34,0.55,1.02,0.34,PAL['stone4'])
    crystals(m,0,0,seed,[PAL['teal'],PAL['teal2']],scale=0.6)
    for sx in (-0.85,0.85):
        m.cyl(sx,0.35,0.44,0.62,0.16,0.20,PAL['iron'],n=8)
        m.octa(sx,0.80,0.35,0.11,0.18,0.11,PAL['flame'])
    # banner poles behind
    for sx in (-1.25,1.25):
        m.cyl(sx,-0.75,0,2.6,0.045,0.04,PAL['wood'],n=6)
        m.box(sx-0.26,1.55,-0.78,sx+0.26,2.45,-0.72,PAL['cloth'])
        m.octa(sx,2.0,-0.80,0.10,0.14,0.03,PAL['gold'])
    return m
def bone_pile(name,seed):
    m=Mesh(name); r=random.Random(seed)
    m.octa(0,0.08,0,0.6,0.16,0.5,PAL['dirt'])
    for i in range(9):
        x,z=r.uniform(-0.45,0.45),r.uniform(-0.35,0.35)
        m.octa(x,0.16,z,0.20,0.045,0.05,PAL['bone'],tilt=r.uniform(-0.5,0.5))
    m.octa(-0.25,0.22,-0.15,0.16,0.15,0.16,PAL['bone'])  # skull lump
    m.octa(-0.30,0.24,-0.30,0.045,0.05,0.03,PAL['dark']); m.octa(-0.19,0.24,-0.30,0.045,0.05,0.03,PAL['dark'])
    m.box(0.42,0.05,0.25,0.72,0.30,0.52,PAL['wood'])     # broken crate
    m.octa(0.57,0.36,0.38,0.07,0.07,0.07,PAL['gold'])
    return m

MESHES=[archway("dun_arch_a",11),archway("dun_arch_broken_b",21,broken=True),
 pillar("dun_pillar_a",31),pillar("dun_pillar_broken_b",41,broken=True),
 wall_seg("dun_wall_torch_a",51),wall_corner("dun_wall_corner_b",61),
 floor_tile("dun_floor_flag_a",71),floor_tile("dun_floor_cracked_b",81,cracked=True),
 portcullis("dun_portcullis_a",91),portcullis("dun_portcullis_raised_b",101,raised=True),
 iron_door("dun_iron_door_a",111),
 crystal_cluster("dun_crystal_teal_a",121,[PAL['teal'],PAL['teal2']],1.15),
 crystal_cluster("dun_crystal_purple_b",131,[PAL['purple'],PAL['purple2']],1.0),
 rubble_pile("dun_rubble_a",141),stalagmites("dun_stalagmite_a",151),
 brazier("dun_brazier_a",161),sarcophagus("dun_sarcophagus_a",171),
 altar("dun_altar_a",181),bone_pile("dun_bones_a",191)]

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
    gltf={"asset":{"version":"2.0","generator":"m2_dungeon1.py (Python, candidate)"},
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
    img=Image.new("RGB",(W,H),(24,26,38) if night else (116,122,116))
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
    for (x,y,z) in lights:  # warm still-light pools (proof composite)
        px,py,_=proj((x,y,z))
        for r,a in [(34,22),(21,34),(10,64)]:
            dr.ellipse([px-r,py-r*0.5,px+r,py+r*0.5],fill=(255,176,92,a))
        dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,224,170,255))
    return img

by={m.name:m for m in MESHES}
def P(name,x,z,rot=0,sc=1,oy=0): return (by[name],x,z,sc,rot,oy)
# dense chamber: back wall arch+portcullis+door, pillars, altar centre-back,
# sarcophagus, braziers, crystals, rubble, bones, flag floor grid (jittered tiles)
scene=[]
for gx in range(-3,4):
    for gz in range(-2,3):
        nm="dun_floor_cracked_b" if (gx,gz)==(2,1) else "dun_floor_flag_a"
        scene.append(P(nm,gx*2.02,gz*2.02,rot=(gx*7+gz*13)%4*math.pi/2))
scene+=[
 P("dun_wall_torch_a",-4.6,-4.2),P("dun_arch_a",-1.55,-4.2),P("dun_portcullis_raised_b",1.55,-4.2),
 P("dun_iron_door_a",4.6,-4.2),
 P("dun_wall_corner_b",-6.1,-2.6,rot=math.pi/2),P("dun_wall_torch_a",6.1,-2.6,rot=-math.pi/2),
 P("dun_pillar_a",-3.7,-0.5),P("dun_pillar_a",3.7,-0.5),
 P("dun_pillar_broken_b",-3.7,2.2),P("dun_pillar_a",3.7,2.2),
 P("dun_altar_a",0,-2.7),P("dun_sarcophagus_a",-1.7,0.6,rot=0.35),
 P("dun_brazier_a",-1.5,-0.9),P("dun_brazier_a",1.5,-0.9),
 P("dun_crystal_teal_a",-5.2,0.9),P("dun_crystal_purple_b",5.3,0.7),
 P("dun_stalagmite_a",-5.4,3.1),P("dun_rubble_a",4.9,3.2),
 P("dun_bones_a",1.9,2.6),P("dun_arch_broken_b",0,4.6,rot=math.pi),
]
placements=[{"mesh":it[0].name,"x":it[1],"z":it[2],"rot_y":round(it[4],3),"scale":it[3]} for it in scene]
lights=[(-2.7,2.1,-4.6),(2.7,2.1,-4.6),(-1.5,1.4,-0.9),(1.5,1.4,-0.9),(0,1.8,-2.7)]
stats=[]
for m in MESHES:
    p=os.path.join(OUT,m.name+".glb"); write_glb(m,p)
    g,mn,mx,tris=parse_glb(p); assert tris==len(m.tris)
    stats.append(dict(name=m.name,tris=tris,size_m=[round(mx[i]-mn[i],3) for i in range(3)],
        min_y=round(mn[1],4),max_y=round(mx[1],3),file=m.name+".glb",bytes=os.path.getsize(p)))
    print(m.name,tris,[round(mx[i]-mn[i],2) for i in range(3)])
render(scene,scale=30,lights=lights).save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,scale=30,night=True,lights=lights).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(960,760),(188,192,182)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(MESHES):
    mn,mx=m.bounds(); sc=min(150/max(mx[0]-mn[0],0.3),108/max(mx[1],0.3))
    tile=render([(m,0,0,1,-0.25,0)],W=192,H=168,scale=min(sc,58))
    x0,y0=(i%5)*192,(i//5)*190
    sheet.paste(tile,(x0,y0)); dr.text((x0+6,y0+170),f"{i+1} {m.name[4:]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
COL={"dun_arch_a":"pass_through_opening_1.6x2.3","dun_arch_broken_b":"pass_through_rubble_block_edge",
 "dun_portcullis_a":"blocked_gate","dun_portcullis_raised_b":"pass_under_raised_1.15_clearance_proposal",
 "dun_iron_door_a":"blocked_door_interact","dun_floor_flag_a":"flat_walkable","dun_floor_cracked_b":"pit_blocked_centre",
 "dun_altar_a":"blocked_steps_interact","dun_sarcophagus_a":"blocked_interact"}
anchors={}
for s in stats:
    anchors[s["name"]]={"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
      "collision":{"type":COL.get(s["name"],"blocked_cylinder_or_box_proposal"),
                   "note":"proposal only, not engine-tested; front -Z, base y=0"},
      "anchors":{"torch_light":"where flame mesh sits (see MANIFEST)","interact":"front -Z centre"},
      "lod1":"merge stone courses; drop rubble/moss/studs; crystals 5->3",
      "y_sort":"base origin y=0"}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
# zip pack
with zipfile.ZipFile(os.path.join(OUT,"m2dungeon1.zip"),"w",zipfile.ZIP_DEFLATED) as z:
    for s in stats: z.write(os.path.join(OUT,s["file"]),s["file"])
    for f in ["stats.json","anchors.json","scene_placements.json","MANIFEST.md",
              "proof_scene_480x270_day.png","proof_scene_480x270_night.png","preview_sheet.png"]:
        p=os.path.join(OUT,f)
        if os.path.exists(p): z.write(p,f)
    z.write(os.path.join(WS,"m2_dungeon1.py"),"m2_dungeon1.py")
print("OK",len(MESHES),"meshes total tris",sum(s['tris'] for s in stats),"placements",len(scene))
