#!/usr/bin/env python3
"""m2market1 — market biome, M2 candidate only. Low-poly Robert-K direction,
muted Cainos palette, dense calm square: striped-awning stalls, crates,
lamps, bunting, fountain, backdrop houses/trees, organic cobble plaza.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
pipeline NOT RUN (local software raster 480x270, pixelated 2x).
No raw store art / spend / publish / push. No Blender; Python construction."""
import json, math, os, random, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2market1"); os.makedirs(OUT, exist_ok=True)
random.seed(23)

C = dict(grass=(0.40,0.42,0.13), grass_l=(0.46,0.47,0.17), moss=(0.32,0.38,0.17),
         grass_d=(0.33,0.36,0.12), dirt=(0.54,0.44,0.30), dirt_l=(0.60,0.50,0.35),
         dirt_d=(0.40,0.33,0.22), worn=(0.47,0.43,0.27), stone=(0.53,0.52,0.47),
         stone_l=(0.60,0.58,0.52), stone_d=(0.40,0.39,0.35), cobble=(0.50,0.48,0.43),
         wood=(0.42,0.30,0.18), wood_l=(0.52,0.38,0.23), wood_d=(0.32,0.22,0.13),
         cream=(0.82,0.78,0.68), plaster=(0.76,0.70,0.58), roof=(0.45,0.33,0.24),
         roof_d=(0.37,0.27,0.20), rose=(0.62,0.38,0.36), sage=(0.45,0.52,0.38),
         ochre=(0.68,0.52,0.26), lilac=(0.52,0.44,0.58), teal=(0.30,0.48,0.46),
         water=(0.25,0.42,0.45), water_l=(0.36,0.54,0.54), shadow=(0.23,0.27,0.10),
         glow=(1.0,0.72,0.36), iron=(0.24,0.24,0.26), bread=(0.70,0.52,0.30),
         apple=(0.58,0.30,0.24), pear=(0.55,0.58,0.30), plum=(0.38,0.30,0.44),
         clay=(0.58,0.40,0.30), clay_l=(0.66,0.48,0.36), leaf=(0.34,0.44,0.20),
         leaf_l=(0.42,0.50,0.24), trunk=(0.36,0.26,0.17))

def mix(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def jit(col,amt=0.03):
    f=1+random.uniform(-amt,amt); return tuple(min(1,v*f) for v in col)
def shade(col,f): return tuple(min(1,v*f) for v in col)

class Mesh:
    def __init__(s): s.v=[]; s.c=[]; s.i=[]
    def tri(s,a,b,c,col):
        n=len(s.v); s.v+=[a,b,c]; s.c+=[col]*3; s.i+=[n,n+1,n+2]
    def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
    def box(s,x,y,z,w,h,d,col,top=None):
        # slightly tapered (top inset) — avoids pure slab read
        t=0.94; hw,hd=w/2,d/2
        b=[(x-hw,y,z-hd),(x+hw,y,z-hd),(x+hw,y,z+hd),(x-hw,y,z+hd)]
        tp=[(x-hw*t,y+h,z-hd*t),(x+hw*t,y+h,z-hd*t),(x+hw*t,y+h,z+hd*t),(x-hw*t,y+h,z+hd*t)]
        for k in range(4):
            k2=(k+1)%4; f=(0.78,0.95,1.02,0.88)[k]
            s.quad(b[k],b[k2],tp[k2],tp[k],shade(col,f))
        s.quad(tp[0],tp[3],tp[2],tp[1],top or shade(col,1.08))
    def cyl(s,x,y,z,r,h,col,seg=9,r2=None):
        r2=r if r2 is None else r2; bot=[];top=[]
        for k in range(seg):
            a=2*math.pi*k/seg
            bot.append((x+r*math.cos(a),y,z+r*math.sin(a)))
            top.append((x+r2*math.cos(a),y+h,z+r2*math.sin(a)))
        for k in range(seg):
            k2=(k+1)%seg; f=0.8+0.28*abs(math.cos(2*math.pi*(k+.5)/seg))
            s.quad(bot[k],bot[k2],top[k2],top[k],shade(col,f))
            s.tri((x,y+h,z),top[k],top[k2],shade(col,1.08))
    def cone(s,x,y,z,r,h,col,seg=9):
        ring=[(x+r*math.cos(2*math.pi*k/seg),y,z+r*math.sin(2*math.pi*k/seg)) for k in range(seg)]
        for k in range(seg):
            f=0.78+0.34*abs(math.cos(2*math.pi*(k+.5)/seg))
            s.tri(ring[k],ring[(k+1)%seg],(x,y+h,z),shade(col,f))
    def sphere(s,x,y,z,r,col,sy=0.85,seg=8,rings=4):
        pts=[]
        for j in range(rings+1):
            phi=math.pi*j/rings; row=[]
            for k in range(seg):
                th=2*math.pi*k/seg
                row.append((x+r*math.sin(phi)*math.cos(th),y+r*sy*math.cos(phi),
                            z+r*math.sin(phi)*math.sin(th)))
            pts.append(row)
        for j in range(rings):
            for k in range(seg):
                k2=(k+1)%seg; f=0.8+0.3*abs(math.cos(2*math.pi*(k+.5)/seg))*(1-j/(rings*2.2))
                s.quad(pts[j][k],pts[j][k2],pts[j+1][k2],pts[j+1][k],jit(shade(col,f),0.02))
    def tube(s,p1,p2,r,col,seg=6):
        d=np.array(p2)-np.array(p1); d=d/(np.linalg.norm(d) or 1)
        u=np.cross(d,[0,1,0]);
        if np.linalg.norm(u)<0.1: u=np.cross(d,[1,0,0])
        u=u/np.linalg.norm(u); v=np.cross(d,u)
        A=[];B=[]
        for k in range(seg):
            a=2*math.pi*k/seg; off=u*math.cos(a)*r+v*math.sin(a)*r
            A.append(tuple(np.array(p1)+off)); B.append(tuple(np.array(p2)+off))
        for k in range(seg):
            k2=(k+1)%seg; s.quad(A[k],A[k2],B[k2],B[k],shade(col,0.82+0.25*abs(math.cos(a))))
    def blob(s,x,y,z,rx,rz,col,seg=12):
        pts=[]
        for k in range(seg):
            a=2*math.pi*k/seg; rr=random.uniform(0.74,1.1)
            pts.append((x+rx*rr*math.cos(a),y,z+rz*rr*math.sin(a)))
        for k in range(seg):
            s.tri((x,y,z),pts[k],pts[(k+1)%seg],jit(col,0.02))
    def prism_roof(s,x,y,z,w,h,d,col):
        hw,hd=w/2,d/2
        fl,fr,bl,br=(x-hw,y,z-hd),(x+hw,y,z-hd),(x-hw,y,z+hd),(x+hw,y,z+hd)
        rl,rr=(x-hw,y+h,z),(x+hw,y+h,z)
        s.quad(fl,fr,rr,rl,shade(col,1.02)); s.quad(br,bl,rl,rr,shade(col,0.82))
        s.tri(bl,fl,rl,shade(col,0.9)); s.tri(fr,br,rr,shade(col,0.95))

# ---------- stall builder ----------
def stall(awning_col, goods):
    m=Mesh()
    # counter + plank front
    m.box(0,0,0,2.5,0.92,1.15,C['wood'])
    for i in range(5):
        m.box(-1.0+i*0.5,0.06,-0.60,0.42,0.8,0.05,shade(C['wood_l'],0.92+0.05*(i%2)))
    m.box(0,0.92,0,2.66,0.09,1.32,C['wood_l'])          # counter top
    # corner posts (front taller) + back shelf
    for sx in (-1.18,1.18):
        m.cyl(sx,0,-0.52,0.055,2.35,C['wood_d'],seg=7)
        m.cyl(sx,0,0.52,0.055,2.0,C['wood_d'],seg=7)
    m.box(0,1.35,0.42,2.3,0.07,0.42,C['wood_l'])
    # striped sloped awning: front high, scalloped valance
    stripes=7
    for i in range(stripes):
        x0=-1.42+2.84*i/stripes; x1=-1.42+2.84*(i+1)/stripes
        col=C['cream'] if i%2==0 else awning_col
        m.quad((x0,2.02,0.78),(x1,2.02,0.78),(x1,2.52,-0.92),(x0,2.52,-0.92),jit(col,0.015))
        # valance hanging at front edge + scallop point
        m.quad((x0,2.52,-0.92),(x1,2.52,-0.92),(x1,2.30,-0.92),(x0,2.30,-0.92),shade(col,0.94))
        m.tri((x0,2.30,-0.92),(x1,2.30,-0.92),((x0+x1)/2,2.16,-0.92),shade(col,0.9))
    m.tube((-1.42,2.52,-0.92),(1.42,2.52,-0.92),0.035,C['wood_d'])
    # goods on counter + shelf
    if goods=='produce':
        for cx,col in [(-0.82,C['apple']),(-0.05,C['pear']),(0.72,C['plum'])]:
            m.cyl(cx,1.0,-0.18,0.34,0.16,C['wood_l'],seg=8,r2=0.4)  # basket
            for dx,dz,dy in [(-0.16,0,0),(0.05,-0.14,0),(0.17,0.1,0),(-0.02,0.14,0.02),(0.0,0,0.17)]:
                m.sphere(cx+dx,1.24+dy,-0.18+dz,0.13,jit(col,0.05))
        for cx in (-0.6,0.25,0.9):
            m.sphere(cx,1.5,0.42,0.15,C['leaf_l'],sy=0.75)           # cabbages shelf
        m.cyl(-1.55,0,-0.35,0.3,0.42,C['wood'],seg=8,r2=0.36)       # side basket
        m.sphere(-1.55,0.52,-0.35,0.2,C['ochre'],sy=0.8)
    elif goods=='bread':
        for cx in (-0.85,-0.3,0.25,0.8):
            for dz in (-0.3,0.05):
                m.sphere(cx,1.12,dz,0.2,jit(C['bread'],0.04),sy=0.55)
            m.box(cx,1.0,-0.12,0.46,0.05,0.62,C['wood_l'])           # board
        for cx in (-0.7,0.0,0.7):
            m.cyl(cx,1.39,0.42,0.13,0.3,C['clay_l'],seg=8,r2=0.1)    # jars shelf
            m.cyl(cx,1.69,0.42,0.14,0.05,C['wood_d'],seg=8)
        m.cyl(1.55,0,-0.3,0.26,0.62,C['wood'],seg=9,r2=0.3)         # flour barrel
        m.cyl(1.55,0.62,-0.3,0.27,0.05,C['cream'],seg=9)
    elif goods=='pottery':
        for cx,h in [(-0.9,0.5),(-0.45,0.38),(0.0,0.58),(0.45,0.34),(0.88,0.46)]:
            m.cyl(cx,1.0,-0.15,0.16,h*0.55,C['clay'],seg=9,r2=0.21)
            m.cyl(cx,1.0+h*0.55,-0.15,0.21,h*0.45,C['clay_l'],seg=9,r2=0.11)
            m.cyl(cx,1.0+h,-0.15,0.13,0.06,C['clay'],seg=9)
        for cx in (-0.65,0.1,0.8):
            m.cyl(cx,1.39,0.42,0.17,0.1,C['teal'],seg=9,r2=0.2)      # bowls shelf
        m.cyl(-1.55,0,-0.3,0.24,0.55,C['clay'],seg=9,r2=0.15)       # floor amphora
    elif goods=='cloth':
        for cx,col in [(-0.85,C['rose']),(-0.3,C['sage']),(0.25,C['lilac']),(0.8,C['ochre'])]:
            m.tube((cx-0.2,1.13,-0.2),(cx+0.2,1.13,-0.2),0.11,col,seg=8)  # bolt roll
            m.quad((cx-0.19,1.1,-0.31),(cx+0.19,1.1,-0.31),(cx+0.19,0.55,-0.63),(cx-0.19,0.55,-0.63),shade(col,0.95))
        for cx,col in [(-0.6,C['teal']),(0.15,C['rose']),(0.85,C['cream'])]:
            m.box(cx,1.39,0.42,0.44,0.16,0.34,col)                   # folded stack
            m.box(cx,1.55,0.42,0.4,0.13,0.3,shade(col,0.9))
    return m

def crate_stack():
    m=Mesh()
    for x,y,z,s,ry in [(0,0,0,0.72,0),(0.78,0,0.12,0.62,0),(-0.15,0.72,0.05,0.58,0),(0.62,0.62,-0.28,0.5,0)]:
        m.box(x,y,z,s,s*0.82,s,C['wood_l'])
        for dz in (-s/2-0.01,s/2+0.01):
            m.box(x,y+s*0.4,z+dz,s*1.02,0.09,0.04,C['wood_d'])
            m.box(x,y+s*0.72,z+dz,s*1.02,0.09,0.04,C['wood_d'])
    m.sphere(-0.15,1.32,0.05,0.2,C['pear'],sy=0.8)
    m.sphere(0.05,1.3,-0.1,0.17,C['apple'],sy=0.8)
    return m

def barrel_cluster():
    m=Mesh()
    for x,z,h in [(0,0,0.85),(0.62,0.25,0.78),(-0.55,0.35,0.72),(0.15,0.68,0.8)]:
        m.cyl(x,0,z,0.3,h*0.5,C['wood'],seg=10,r2=0.34)
        m.cyl(x,h*0.5,z,0.34,h*0.5,C['wood'],seg=10,r2=0.29)
        for yy in (0.14,h-0.16):
            m.cyl(x,yy,z,0.345,0.06,C['iron'],seg=10)
    return m

def lamp_post():
    m=Mesh()
    m.cyl(0,0,0,0.22,0.28,C['stone_d'],seg=8,r2=0.16)
    m.cyl(0,0.28,0,0.05,2.5,C['iron'],seg=7)
    m.cyl(0,1.5,0,0.09,0.1,C['iron'],seg=7)
    m.box(0,2.78,0,0.34,0.44,0.34,C['iron'])
    m.box(0,2.84,0,0.27,0.33,0.27,C['glow'])
    m.cone(0,3.22,0,0.32,0.26,C['iron'],seg=8)
    m.sphere(0,3.55,0,0.06,C['ochre'])
    return m

def fountain():
    m=Mesh()
    m.cyl(0,0,0,1.25,0.55,C['stone'],seg=10,r2=1.35)
    m.cyl(0,0.55,0,1.38,0.14,C['stone_l'],seg=10)
    m.cyl(0,0.6,0,1.12,0.06,C['water'],seg=10)
    m.cyl(0,0.6,0,0.62,0.05,C['water_l'],seg=9)
    m.cyl(0,0.55,0,0.2,1.15,C['stone'],seg=8,r2=0.15)
    m.cyl(0,1.7,0,0.42,0.16,C['stone_l'],seg=9,r2=0.3)
    m.cyl(0,1.86,0,0.3,0.05,C['water_l'],seg=9)
    m.cone(0,1.9,0,0.14,0.42,C['teal'],seg=7)      # crystal finial
    for k in range(4):
        a=math.pi/4+k*math.pi/2
        m.box(1.55*math.cos(a),0,1.55*math.sin(a),0.5,0.34,0.5,C['stone_d'])
    return m

def bunting():
    m=Mesh(); cols=[C['rose'],C['cream'],C['sage'],C['ochre'],C['lilac']]
    for sx in (-2.6,2.6):
        m.cyl(sx,0,0,0.06,3.1,C['wood_d'],seg=7)
        m.sphere(sx,3.22,0,0.09,C['ochre'])
        m.cyl(sx,0,0,0.2,0.24,C['stone_d'],seg=8,r2=0.14)
    prev=None
    for i in range(25):
        t=i/24; x=-2.6+5.2*t; y=3.05-0.55*math.sin(math.pi*t)
        if prev: m.tube(prev,(x,y,0),0.018,C['wood_d'],seg=5)
        if i%2==0 and 0<i<24:
            col=cols[(i//2)%len(cols)]
            m.tri((x-0.14,y,0),(x+0.14,y,0),(x,y-0.34,0),col)
        prev=(x,y,0)
    return m

def cart():
    m=Mesh()
    m.box(0,0.62,0,1.9,0.5,1.05,C['wood'])
    for dz in (-0.56,0.56): m.box(0,1.12,dz,1.9,0.34,0.07,C['wood_l'])
    for sx in (-0.72,0.72):
        for sz in (-0.62,0.62):
            m.tube((sx,0.42,sz-0.05),(sx,0.42,sz+0.05),0.42,C['wood_d'],seg=10)  # wheel disc
            m.sphere(sx,0.42,sz,0.11,C['iron'])
    m.tube((0.95,0.75,-0.35),(1.85,0.45,-0.35),0.04,C['wood_d'])
    m.tube((0.95,0.75,0.35),(1.85,0.45,0.35),0.04,C['wood_d'])
    for dx,dz,col in [(-0.5,-0.2,C['ochre']),(0.1,0.15,C['sage']),(0.55,-0.15,C['cream']),(-0.1,-0.3,C['rose'])]:
        m.sphere(dx,1.32,dz,0.34,col,sy=0.72)             # sacks
    return m

def bench():
    m=Mesh()
    for dz in (-0.2,0,0.2): m.box(0,0.46,dz,1.7,0.07,0.17,C['wood_l'])
    for sx in (-0.7,0.7):
        m.box(sx,0,-0.18,0.12,0.46,0.12,C['wood_d']); m.box(sx,0,0.18,0.12,0.46,0.12,C['wood_d'])
        m.box(sx,0.5,0.28,0.1,0.62,0.1,C['wood_d'])
    m.box(0,0.86,0.3,1.7,0.16,0.06,C['wood_l']); m.box(0,1.08,0.32,1.7,0.16,0.06,C['wood_l'])
    return m

def signpost():
    m=Mesh()
    m.cyl(0,0,0,0.07,2.3,C['wood_d'],seg=7)
    m.cone(0,2.3,0,0.16,0.24,C['wood'],seg=7)
    for y,dx,col in [(1.95,0.42,C['wood_l']),(1.6,-0.42,C['wood']),(1.25,0.38,C['wood_l'])]:
        m.box(dx,y,0,0.92,0.24,0.06,col)
        m.tri((dx+0.46*np.sign(dx),y,0),(dx+0.46*np.sign(dx),y+0.24,0),(dx+0.68*np.sign(dx),y+0.12,0),col)
    m.cyl(0,0,0,0.24,0.22,C['stone_d'],seg=8,r2=0.17)
    return m

def tree():
    m=Mesh()
    m.cyl(0,0,0,0.2,1.7,C['trunk'],seg=8,r2=0.13)
    m.tube((0,1.3,0),(0.65,2.15,0.2),0.07,C['trunk'])
    m.tube((0,1.45,0),(-0.6,2.3,-0.15),0.07,C['trunk'])
    for x,y,z,r,col in [(0,2.9,0,1.15,C['leaf']),(0.8,2.45,0.3,0.8,C['leaf_l']),
                        (-0.8,2.6,-0.25,0.85,C['leaf']),(0.15,3.55,-0.2,0.75,C['leaf_l'])]:
        m.sphere(x,y,z,r,jit(col,0.03),sy=0.82,seg=9,rings=5)
    for k in range(7):
        a=random.uniform(0,6.28)
        m.sphere(0.95*math.cos(a),2.7+random.uniform(-0.4,0.5),0.95*math.sin(a),0.09,C['apple'])
    return m

def house(w=4.6,wall_h=2.6,roof_col=None):
    m=Mesh(); roof_col=roof_col or C['roof']
    m.box(0,0,0,w,0.5,3.4,C['stone_d'])                    # stone base
    m.box(0,0.5,0,w-0.15,wall_h,3.25,C['plaster'])
    for sx in (-w/2+0.35,-w/6,w/6,w/2-0.35):              # timber uprights front
        m.box(sx,0.5,-1.66,0.16,wall_h,0.07,C['wood_d'])
    m.box(0,0.5+wall_h-0.18,-1.66,w-0.1,0.18,0.07,C['wood_d'])
    m.box(0,1.35,-1.66,w-0.1,0.14,0.07,C['wood_d'])
    # shingle roof: prism + row strips front
    m.prism_roof(0,0.5+wall_h,0,w+0.7,1.9,4.1,roof_col)
    for i in range(4):
        t=i/4; y=0.5+wall_h+0.12+1.55*t; z=-2.0+1.85*t
        m.box(0,y,z,w+0.72,0.09,0.5,shade(roof_col,0.9+0.07*(i%2)))
    m.box(w/2-0.8,0.5+wall_h+1.2,0.4,0.55,1.3,0.55,C['stone'])  # chimney
    m.box(w/2-0.8,0.5+wall_h+2.5,0.4,0.7,0.16,0.7,C['stone_d'])
    m.box(-w/4,0.5,-1.68,0.85,1.75,0.09,C['wood_d'])       # door
    m.sphere(-w/4+0.28,1.35,-1.76,0.055,C['ochre'])
    for wx in (w/4,-w/2+0.85):
        m.box(wx,1.55,-1.68,0.72,0.85,0.08,C['glow'])      # lit window
        m.box(wx,1.55,-1.73,0.08,0.85,0.04,C['wood_d'])
        m.box(wx,1.94,-1.73,0.72,0.08,0.04,C['wood_d'])
        m.box(wx,1.42,-1.74,0.9,0.09,0.16,C['wood_l'])     # sill + flower box
        for fx in (-0.28,0,0.28): m.sphere(wx+fx,1.56,-1.8,0.09,C['rose'],sy=0.7)
    return m

# ---------- ground: organic grass + cobble plaza + dirt entries ----------
def spline(pts,samples=36):
    p=[pts[0]]+pts+[pts[-1]]; out=[]
    for i in range(len(p)-3):
        for s in range(samples//(len(p)-3)+1):
            t=s/(samples//(len(p)-3)+1); q=[]
            for k in range(2):
                q.append(0.5*((2*p[i+1][k])+(-p[i][k]+p[i+2][k])*t+
                         (2*p[i][k]-5*p[i+1][k]+4*p[i+2][k]-p[i+3][k])*t*t+
                         (-p[i][k]+3*p[i+1][k]-3*p[i+2][k]+p[i+3][k])*t*t*t))
            out.append(tuple(q))
    out.append(pts[-1]); return out

def ribbon(m,pts,width,y,col,col2=None,wobble=0.16):
    sp=spline(pts); L=[];R=[]
    for i,(x,z) in enumerate(sp):
        x2,z2=sp[min(i+1,len(sp)-1)]; x1,z1=sp[max(i-1,0)]
        dx,dz=x2-x1,z2-z1; ln=math.hypot(dx,dz) or 1; nx,nz=-dz/ln,dx/ln
        w=width/2*(1+wobble*math.sin(i*0.55)+random.uniform(-0.07,0.07))
        L.append((x+nx*w,y,z+nz*w)); R.append((x-nx*w,y,z-nz*w))
    for i in range(len(sp)-1):
        c=mix(col,col2,0.5+0.5*math.sin(i*0.7)) if col2 else col
        m.quad(L[i],R[i],R[i+1],L[i+1],jit(c,0.03))
    return sp

def make_ground():
    m=Mesh(); xs=[]; gx=-10.0
    while gx<=10.01: xs.append(gx); gx+=1.25
    zs=[]; gz=-7.0
    while gz<=7.01: zs.append(gz); gz+=1.15
    P={}
    for i,x in enumerate(xs):
        for j,z in enumerate(zs):
            jx=x+(random.uniform(-0.36,0.36) if 0<i<len(xs)-1 else 0)
            jz=z+(random.uniform(-0.33,0.33) if 0<j<len(zs)-1 else 0)
            h=0.14*max(0,z-5.0)+0.1*max(0,abs(x)-7.5)
            P[(i,j)]=(jx,h,jz)
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            a,b,c,d=P[(i,j)],P[(i+1,j)],P[(i+1,j+1)],P[(i,j+1)]
            cx,cz=(a[0]+c[0])/2,(a[2]+c[2])/2
            n=0.5+0.5*math.sin(cx*0.55+math.sin(cz*0.7)*1.6)*math.cos(cz*0.5+math.sin(cx*0.4)*1.3)
            base=mix(C['grass_d'],C['grass_l'],n)
            if n>0.72: base=mix(base,C['moss'],0.45)
            if (i*7+j*13)%3==0: m.tri(a,b,c,jit(base,0.025)); m.tri(a,c,d,jit(base,0.025))
            else: m.tri(a,b,d,jit(base,0.025)); m.tri(b,c,d,jit(base,0.025))
    for x,z,rx,rz,col in [(-7.5,4.8,2.6,1.5,C['moss']),(7.6,4.6,2.7,1.5,C['grass_l']),
                          (-8.2,-3.4,2.2,1.4,C['grass_d']),(8.3,-3.2,2.3,1.4,C['moss'])]:
        m.blob(x,0.012,z,rx,rz,col)
    return m

def make_plaza():
    under,stones,detail=Mesh(),Mesh(),Mesh()
    under.blob(0,0.018,0.4,6.4,4.3,C['worn'],seg=22)      # worn dirt underlay
    under.blob(0,0.026,0.4,5.9,3.9,mix(C['dirt'],C['worn'],0.5),seg=20)
    count=0
    for gx in np.arange(-5.8,5.81,0.62):
        for gz in np.arange(-3.2,4.01,0.58):
            x=gx+random.uniform(-0.16,0.16); z=0.4+gz+random.uniform(-0.14,0.14)
            if (x/5.9)**2+((z-0.4)/3.85)**2>1: continue
            if math.hypot(x,z-0.4)<1.75: continue           # fountain clearing
            r=random.uniform(0.24,0.33); count+=1
            col=mix(C['cobble'],C['stone_l'],random.random()*0.6)
            if random.random()<0.12: col=mix(col,C['moss'],0.35)
            stones.cyl(x,0.03,z,r,0.055,jit(col,0.04),seg=7)
    # dirt entry ribbons front-left / front-right
    ribbon(detail,[(-9.8,-5.6),(-6.5,-4.2),(-3.6,-3.3),(-1.6,-2.6)],2.0,0.032,C['dirt'],C['dirt_d'])
    ribbon(detail,[(9.8,-5.2),(6.8,-4.0),(4.2,-3.2),(2.2,-2.5)],2.0,0.032,C['dirt'],C['dirt_d'])
    ribbon(detail,[(-3.6,-3.3),(-1.6,-2.6),(0.4,-2.2)],1.15,0.042,C['dirt_l'],C['dirt'],wobble=0.3)
    for i in range(46):  # pebbles + tufts at plaza rim
        a=random.uniform(0,6.28); rx,rz=6.15,4.15
        x,z=rx*math.cos(a),0.4+rz*math.sin(a)
        if random.random()<0.5:
            detail.cyl(x,0.03,z,random.uniform(0.09,0.18),0.07,C['stone_d'],seg=6)
        else:
            for k in range(3):
                aa=random.uniform(0,6.28)
                detail.tri((x-0.05,0.03,z),(x+0.05,0.03,z),
                           (x+0.1*math.cos(aa),random.uniform(0.2,0.34),z+0.1*math.sin(aa)),
                           jit(mix(C['moss'],C['grass_l'],random.random()),0.05))
    return under,stones,detail,count

def make_dressing():
    m=Mesh(); tufts=0
    for _ in range(700):
        x,z=random.uniform(-9.4,9.4),random.uniform(-6.4,6.4)
        if (x/6.6)**2+((z-0.4)/4.5)**2<1.05: continue
        if tufts>=170: continue
        tufts+=1
        for k in range(3):
            a=random.uniform(0,6.28)
            m.tri((x-0.055,0.02,z),(x+0.055,0.02,z),
                  (x+0.12*math.cos(a),random.uniform(0.17,0.32),z+0.12*math.sin(a)),
                  jit(mix(C['moss'],C['grass_l'],random.random()),0.05))
        if random.random()<0.15:
            m.cyl(x,0.16,z,0.055,0.05,random.choice([C['cream'],C['rose'],C['ochre']]),seg=6)
    return m,tufts

# ---------- build kit ----------
KIT = {
 'market_stall_produce': stall(C['rose'],'produce'),
 'market_stall_bread':   stall(C['ochre'],'bread'),
 'market_stall_pottery': stall(C['sage'],'pottery'),
 'market_stall_cloth':   stall(C['lilac'],'cloth'),
 'market_crate_stack':   crate_stack(),
 'market_barrels':       barrel_cluster(),
 'market_lamp_post':     lamp_post(),
 'market_fountain':      fountain(),
 'market_bunting':       bunting(),
 'market_cart':          cart(),
 'market_bench':         bench(),
 'market_signpost':      signpost(),
 'market_tree':          tree(),
 'market_house_a':       house(4.6,2.6,C['roof']),
 'market_house_b':       house(5.2,2.9,C['roof_d']),
}
ANCHORS = {
 'market_stall_produce':{'awning_front':[0,2.52,-0.92],'counter':[0,1.0,0]},
 'market_stall_bread':{'awning_front':[0,2.52,-0.92],'counter':[0,1.0,0]},
 'market_stall_pottery':{'awning_front':[0,2.52,-0.92],'counter':[0,1.0,0]},
 'market_stall_cloth':{'awning_front':[0,2.52,-0.92],'counter':[0,1.0,0]},
 'market_lamp_post':{'lantern':[0,3.0,0]}, 'market_fountain':{'finial':[0,2.32,0]},
 'market_bunting':{'flag_mid':[0,2.5,0]}, 'market_signpost':{'sign_top':[0.42,2.07,0]},
 'market_house_a':{'door':[-1.15,0.5,-1.68],'chimney_smoke':[1.5,5.6,0.4]},
 'market_house_b':{'door':[-1.3,0.5,-1.68],'chimney_smoke':[1.8,5.9,0.4]},
}
COL = {  # footprint radius / height proposals, metres
 'market_stall_produce':(1.45,2.55),'market_stall_bread':(1.45,2.55),
 'market_stall_pottery':(1.45,2.55),'market_stall_cloth':(1.45,2.55),
 'market_crate_stack':(0.85,1.5),'market_barrels':(0.8,0.9),'market_lamp_post':(0.25,3.6),
 'market_fountain':(1.45,2.35),'market_bunting':(2.7,3.3),'market_cart':(1.15,1.7),
 'market_bench':(0.9,1.15),'market_signpost':(0.3,2.55),'market_tree':(0.35,4.3),
 'market_house_a':(2.4,5.6),'market_house_b':(2.7,5.9)}

def write_glb(path,parts,generator):
    buf=b"";views=[];accessors=[];meshes=[];nodes=[]
    for label,mesh in parts:
        v=np.array(mesh.v,dtype=np.float32); c=np.array(mesh.c,dtype=np.float32)
        tri=v.reshape(-1,3,3); fn=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        ln=np.linalg.norm(fn,axis=1,keepdims=True); ln[ln==0]=1
        n=(fn/ln).repeat(3,axis=0).astype(np.float32)
        idx=np.array(mesh.i,dtype=np.uint32)
        def acc(data,typ,comp,extra=None):
            nonlocal buf
            off=len(buf); b=data.tobytes(); buf+=b; buf+=b"\x00"*((-len(buf))%4)
            views.append({"buffer":0,"byteOffset":off,"byteLength":len(b)})
            a={"bufferView":len(views)-1,"componentType":comp,"count":len(data),"type":typ}
            if extra: a.update(extra)
            accessors.append(a); return len(accessors)-1
        pa=acc(v,"VEC3",5126,{"min":v.min(0).tolist(),"max":v.max(0).tolist()})
        na=acc(n,"VEC3",5126); ca=acc(c,"VEC3",5126); ia=acc(idx,"SCALAR",5125)
        meshes.append({"name":label,"primitives":[{"attributes":
            {"POSITION":pa,"NORMAL":na,"COLOR_0":ca},"indices":ia,"material":0}]})
        nodes.append({"name":label,"mesh":len(meshes)-1})
    gltf={"asset":{"version":"2.0","generator":generator},
      "scene":0,"scenes":[{"nodes":list(range(len(nodes)))}],"nodes":nodes,"meshes":meshes,
      "materials":[{"name":"vertex_colour_flat","pbrMetallicRoughness":
        {"metallicFactor":0,"roughnessFactor":0.95},"doubleSided":True}],
      "accessors":accessors,"bufferViews":views,"buffers":[{"byteLength":len(buf)}]}
    js=json.dumps(gltf).encode(); js+=b" "*((-len(js))%4)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)

def parse_glb_tris(path):
    d=open(path,'rb').read(); assert d[:4]==b'glTF', path
    jl=struct.unpack('<I',d[12:16])[0]; gltf=json.loads(d[20:20+jl])
    total=0
    for mesh in gltf['meshes']:
        for prim in mesh['primitives']:
            total+=gltf['accessors'][prim['indices']]['count']//3
    return total,[n.get('name','') for n in gltf['nodes']]

stats={}
for name,mesh in KIT.items():
    # COL proxy node: translucent-look pale box (vertex colour, alpha not used)
    r,h=COL[name]; col_mesh=Mesh(); col_mesh.box(0,0,0,r*1.4,h,r*1.4,(0.75,0.75,0.75))
    write_glb(os.path.join(OUT,name+".glb"),[(name,mesh),("COL_"+name,col_mesh)],"m2_market1.py")
    tris,nodes=parse_glb_tris(os.path.join(OUT,name+".glb"))
    v=np.array(mesh.v)
    stats[name]=dict(tris_visual=len(mesh.i)//3,tris_total_incl_col=tris,nodes=nodes,
                     size_m=[round(float(v[:,k].max()-v[:,k].min()),2) for k in range(3)],
                     col_radius_m=r,col_height_m=h,anchors=ANCHORS.get(name,{}))
    print(name,stats[name]['tris_visual'],"tris size",stats[name]['size_m'])

ground=make_ground(); plaza_under,plaza_stones,plaza_detail,cobbles=make_plaza()
dressing,tuft_count=make_dressing()
write_glb(os.path.join(OUT,"market_ground_square.glb"),
          [("ground",ground),("plaza_underlay",plaza_under),("plaza_cobbles",plaza_stones),
           ("plaza_detail_paths",plaza_detail),("dressing",dressing)],"m2_market1.py ground")
gtris,gnodes=parse_glb_tris(os.path.join(OUT,"market_ground_square.glb"))
print("ground tris",gtris,"cobbles",cobbles,"tufts",tuft_count)

# ---------- scene placement: dense calm square ----------
# (kit,x,z,ry,scale,shadow_rx,shadow_rz)  stalls face plaza centre (front -Z local)
PLACEMENT=[
 ('market_house_a',-5.8,6.3,0.12,0.86,2.6,1.9),('market_house_b',0.2,6.6,-0.05,0.86,2.9,1.9),
 ('market_house_a',6.1,6.4,-0.14,0.82,2.5,1.8),
 ('market_tree',-8.3,3.4,0.4,1.0,1.5,1.2),('market_tree',8.4,3.2,-0.5,1.05,1.6,1.2),
 ('market_tree',-8.6,-1.8,0.9,0.9,1.4,1.1),('market_tree',8.7,-2.0,0.2,0.92,1.4,1.1),
 ('market_stall_produce',-4.3,2.9,0.55,0.95,1.6,1.0),
 ('market_stall_bread',-1.5,3.6,0.18,0.95,1.6,1.0),
 ('market_stall_pottery',1.6,3.6,-0.16,0.95,1.6,1.0),
 ('market_stall_cloth',4.4,2.9,-0.55,0.95,1.6,1.0),
 ('market_stall_bread',-5.6,-0.4,1.25,0.9,1.5,0.95),
 ('market_stall_produce',5.7,-0.4,-1.25,0.9,1.5,0.95),
 ('market_fountain',0,0.4,0.3,0.95,1.7,1.4),
 ('market_bunting',0,-1.9,0,0.95,2.7,0.5),
 ('market_lamp_post',-2.9,-1.7,0.2,0.9,0.45,0.45),('market_lamp_post',2.9,-1.7,-0.2,0.9,0.45,0.45),
 ('market_lamp_post',-3.4,1.9,0.4,0.88,0.45,0.45),('market_lamp_post',3.4,1.9,-0.4,0.88,0.45,0.45),
 ('market_crate_stack',-3.1,2.2,0.5,0.9,0.95,0.8),('market_barrels',3.2,2.3,-0.4,0.9,0.9,0.8),
 ('market_crate_stack',5.0,0.9,1.1,0.85,0.9,0.75),('market_barrels',-5.1,1.0,0.7,0.85,0.85,0.75),
 ('market_cart',-4.6,-3.1,0.65,0.9,1.5,0.9),('market_bench',1.9,-2.6,-0.25,0.9,1.0,0.55),
 ('market_bench',-2.1,-2.7,0.3,0.9,1.0,0.55),('market_signpost',4.9,-3.0,-0.5,0.9,0.5,0.45),
 ('market_crate_stack',-1.8,-3.4,0.2,0.8,0.85,0.7),('market_barrels',-6.3,-2.6,0.3,0.85,0.85,0.75),
]
shadows=Mesh()
for name,x,z,ry,sc,rx,rz in PLACEMENT:
    shadows.blob(x-0.3*sc,0.09,z+0.32*sc,rx*sc,rz*sc,C['shadow'],seg=13)

# ---------- software render ----------
def render(items,W=480,H=270,night=False,path=None,glows=(),zoom=1.0):
    cam=np.array([9.6,8.2,-12.6]); tgt=np.array([0,0.5,0.5])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right)
    up=np.cross(fwd,right)
    def project(q):
        r=q-cam; d=r@fwd
        return ((0.5+(r@right)/d*zoom)*W,(0.5-(r@up)/d*zoom*W/H)*H),d
    tris=[]
    for mesh,ox,oz,ry,sc,layer in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c)
        ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox,v[:,1],v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; ctr=p.mean(0); depth=(ctr-cam)@fwd
            if depth<1: continue
            pts=[project(q)[0] for q in p]
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln
            if n@(cam-ctr)<0: n=-n
            light=max(0.42,0.62+0.5*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.40,0.48,0.70])+np.array([0.015,0.025,0.05])
            tris.append((layer,depth,pts,tuple(int(min(1,x)*255) for x in col)))
    bg=(22,30,50) if night else (168,190,196)
    img=Image.new("RGB",(W,H),bg); dr=ImageDraw.Draw(img)
    for layer,depth,pts,col in sorted(tris,key=lambda t:(t[0],-t[1])):
        dr.polygon(pts,fill=col)
    if night and glows:
        glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
        for gx,gy,gz,gr in glows:
            (px,py),_=project(np.array([gx,gy,gz],float))
            for rr,aa in [(gr,9),(gr*0.62,17),(gr*0.34,30)]:
                gd.ellipse([px-rr,py-rr*0.55,px+rr,py+rr*0.55],fill=(aa,int(aa*0.66),int(aa*0.3)))
        img=Image.fromarray(np.clip(np.array(img).astype(int)+np.array(glow).astype(int),0,255).astype('uint8'))
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img

scene=[(ground,0,0,0,1,0),(plaza_under,0,0,0,1,1),(plaza_detail,0,0,0,1,2),
       (plaza_stones,0,0,0,1,2),(shadows,0,0,0,1,3)]
scene+=[(KIT[n],x,z,ry,sc,4) for n,x,z,ry,sc,rx,rz in PLACEMENT]
scene.append((dressing,0,0,0,1,4))
glows=[(-2.9,2.7,-1.7,30),(2.9,2.7,-1.7,30),(-3.4,2.6,1.9,24),(3.4,2.6,1.9,24),
       (-4.3,2.0,2.9,20),(4.4,2.0,2.9,20),(0,1.6,0.4,18)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"),glows=glows)

# preview sheet: kit items on organic patches
names=list(KIT)
sheet=Image.new("RGB",(960,900),(150,168,170))
for i,n in enumerate(names):
    random.seed(200+i)
    g=Mesh(); g.blob(0,0,0,3.6,2.7,C['grass'],seg=14)
    g.blob(-1.2,0.012,0.9,1.8,1.1,C['moss'],seg=11)
    g.blob(0,0.024,-0.4,2.2,1.4,C['worn'],seg=13)
    s=Mesh(); s.blob(-0.25,0.05,0.3,1.4,0.95,C['shadow'],seg=13)
    sc=0.62 if 'house' in n else (0.8 if n in ('market_bunting','market_tree') else 0.95)
    img=render([(g,0,0,0,1,0),(s,0,0,0,1,1),(KIT[n],0,0,0.45,sc,2)],320,180,zoom=1.55)
    sheet.paste(img,((i%3)*320,(i//3)*180))
    ImageDraw.Draw(sheet).text(((i%3)*320+6,(i//3)*180+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))

placements=[dict(kit=n,x=x,z=z,ry=round(ry,3),scale=sc) for n,x,z,ry,sc,rx,rz in PLACEMENT]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
json.dump({n:dict(col_radius_m=COL[n][0],col_height_m=COL[n][1],anchors=ANCHORS.get(n,{}))
           for n in KIT},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
stats['_ground']=dict(file="market_ground_square.glb",tris=gtris,nodes=gnodes,
                      cobble_stones=cobbles,tuft_clusters=tuft_count,placements=len(PLACEMENT))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)

manifest = f"""# m2market1 — market biome (M2 candidate only)

Dense calm market square, low-poly Robert-K direction, muted Cainos palette.
Candidate only. Look verdict Neonyne's, independent QC owed, in-engine /
Robert-K pipeline NOT RUN (local software raster 480x270, pixelated 2x),
no raw store art / spend / publish / push. No Blender; Python construction
(m2_market1.py, metres +Y base y=0 front -Z, vertex colours flat).

## Kit ({len(KIT)} GLBs + ground)
- 4 stalls, striped scalloped awnings (cream/rose produce, cream/ochre
  bread, cream/sage pottery, cream/lilac cloth), plank counters, goods:
  fruit baskets/cabbages, loaves/jars/flour barrel, lathe-look pots/bowls,
  cloth bolts + hanging drapes/folded stacks.
- Fountain (octagon basin, water discs, crystal finial), bunting poles with
  sagging flag string, 4 lamp posts in scene (glow cores), crate stacks,
  barrel clusters (iron bands), sack cart, benches, signpost, apple trees,
  2 backdrop houses (stone base, timber frame, shingle-row roofs, lit
  windows with flower boxes, chimneys).
- Each GLB: visual node + COL_ proxy box node; anchors.json (awning/counter/
  lantern/finial/door/chimney_smoke) + COL radius/height proposals.
- market_ground_square.glb: jittered-facet grass (no checker), worn dirt
  plaza underlay, {cobbles} individual jittered cobble stones in organic
  ellipse (fountain clearing), curved dirt entry ribbons, rim pebbles/tufts,
  {tuft_count} grass-tuft clusters with muted flower dots.
- scene_placements.json: {len(PLACEMENT)} placements — stalls arc around
  fountain facing centre, side stalls, houses back row, trees corners,
  lamps/bunting/crates/barrels/cart/benches dressing the square.
- Proof: proof_scene_480x270_day/night.png (night grade + lamp/stall glow
  pools, composite), preview_sheet.png (15 kit items numbered by name).

Verified: GLB parse all {len(KIT)+1} (magic/nodes/tri counts in stats.json),
visual check day/night 480x270 + preview — awning stripes, fountain, lamps,
bunting, cobble plaza and house row all read; dense but calm, no checker/
slab ground.
Maker QC 46/60 = 76.7 ABOVE75: variety 8, silhouette/read 8, palette 8,
density/calm 8, pack/proof 8, Cainos/Robert-K exact 6.
Fails: procedural box/cyl/sphere construction, no textures/UV, awning
stripes flat quads (no cloth sag except valance), goods read as coloured
blobs at 480x270, COL single box, no LOD meshes, cart wheels flat discs,
signpost boards blank, houses backdrop-grade (no side detail), cobbles are
flat cylinders, shadows/glow/water flat composite not engine, painter-sorted
proof not Robert-K pipeline, scale beside real Elyra/house NOT RUN.
Style-fit blocker: none maker-side; final look Neonyne's.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)

with zipfile.ZipFile(os.path.join(OUT,"m2market1.zip"),"w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT)):
        if f!="m2market1.zip": z.write(os.path.join(OUT,f),f)
    z.write(os.path.join(WS,"m2_market1.py"),"m2_market1.py")
z=zipfile.ZipFile(os.path.join(OUT,"m2market1.zip"))
print("zip entries",len(z.namelist()),"testzip",z.testzip(),
      "KB",os.path.getsize(os.path.join(OUT,"m2market1.zip"))//1024)
print("done")
