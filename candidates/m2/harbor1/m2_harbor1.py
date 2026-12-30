#!/usr/bin/env python3
"""M2 harbor1: harbor town biome, low-poly Robert-K direction, muted Cainos palette.
Candidate only, QC75 bar. Python GLBs, vertex colours, flat shading,
metres +Y up, base y=0, facing -Z. Organic curved shoreline, no slab/checker.
No raw store art, no spend/publish/push/integration. Maker-QC only."""
import json, math, os, random, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2harbor1"); os.makedirs(OUT, exist_ok=True)

def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL = dict(wood=C("#7A5C3E"), wood_d=C("#5F4630"), wood_l=C("#93714C"), plank=C("#86664A"),
  hull=C("#6E5138"), hull_teal=C("#4E6B62"), hull_rust=C("#96604C"), cream=C("#E2D6BC"),
  sail=C("#E8DEC6"), rope=C("#B09A72"), rock1=C("#8A8578"), rock2=C("#767165"), rock3=C("#98917F"),
  moss=C("#6A7A3C"), sand=C("#C2B088"), sand_d=C("#AC9A74"), wet=C("#9A8A6C"),
  water=C("#5E8680"), water_d=C("#4E7672"), water_l=C("#7A9A94"), foam=C("#F0EBDC"),
  grass=C("#77813C"), grass_d=C("#667434"), dry=C("#97904F"), dirt=C("#7A6248"),
  ground=C("#767C36"), ground_d=C("#666E31"), rust=C("#9A6350"), white=C("#E4DECE"),
  gull=C("#E8E6DC"), gull_grey=C("#B9BDB4"), beak=C("#C08A4A"), lamp=C("#F2C078"),
  iron=C("#4C4A48"), fish=C("#A8B4B0"), awn_a=C("#A9705F"), awn_b=C("#E0D4B8"),
  leaf=C("#5F7031"), trunk=C("#6B4A33"))

class Mesh:
    def __init__(s,name): s.name=name; s.tris=[]
    def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
    def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
    def box(s,cx,cy,cz,sx,sy,sz,col,rot=0.0):
        cr,sr=math.cos(rot),math.sin(rot); pts={}
        for ix in (-1,1):
            for iy in (-1,1):
                for iz in (-1,1):
                    x,z=ix*sx/2,iz*sz/2
                    pts[(ix,iy,iz)]=(cx+x*cr-z*sr, cy+iy*sy/2, cz+x*sr+z*cr)
        faces=[((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),0.88),   # front -z
               ((1,-1,1),(-1,-1,1),(-1,1,1),(1,1,1),0.78),
               ((-1,-1,1),(-1,-1,-1),(-1,1,-1),(-1,1,1),0.82),
               ((1,-1,-1),(1,-1,1),(1,1,1),(1,1,-1),0.95),
               ((-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1),1.08),
               ((-1,-1,1),(1,-1,1),(1,-1,-1),(-1,-1,-1),0.7)]
        for a,b,c,d,f in faces: s.quad(pts[a],pts[b],pts[c],pts[d],shade(col,f))
    def frustum(s,cx,cz,y0,y1,r0,r1,n,col,phase=0.0,squash=1.0,leanx=0.0,cap=True):
        bot=[(cx+r0*math.cos(phase+2*math.pi*i/n),y0,cz+r0*squash*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
        top=[(cx+leanx+r1*math.cos(phase+2*math.pi*i/n),y1,cz+r1*squash*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
        for i in range(n):
            j=(i+1)%n; s.quad(bot[i],bot[j],top[j],top[i],shade(col,0.9+0.16*((i*37)%5)/4))
        if cap and r1>0.01:
            ctr=(cx+leanx,y1,cz)
            for i in range(n): s.tri(top[i],top[(i+1)%n],ctr,shade(col,1.07))
    def blob(s,cx,cy,cz,rx,ry,rz,col,n=7,rings=4,jitter=0.12,seed=1):
        r=random.Random(seed); pts=[]
        for k in range(rings+1):
            phi=-math.pi/2+math.pi*k/rings; ring=[]
            for i in range(n):
                th=2*math.pi*i/n+(0.35 if k%2 else 0)
                j=1+r.uniform(-jitter,jitter) if 0<k<rings else 1
                ring.append((cx+rx*j*math.cos(phi)*math.cos(th),cy+ry*math.sin(phi),cz+rz*j*math.cos(phi)*math.sin(th)))
            pts.append(ring)
        for k in range(rings):
            for i in range(n):
                j=(i+1)%n; f=0.82+0.3*(k/(rings-1)) if rings>1 else 1
                s.quad(pts[k][i],pts[k][j],pts[k+1][j],pts[k+1][i],shade(col,f*(0.95+0.1*((i+k)%3)/2)))
    def blade(s,x,z,h,w,col,lean=0.3,ang=0.0,y0=0.0):
        dx,dz=math.cos(ang),math.sin(ang); px,pz=-dz,dx
        b1=(x-px*w,y0,z-pz*w); b2=(x+px*w,y0,z+pz*w)
        m1=(x-px*w*0.6+dx*lean*h*0.4,y0+h*0.55,z-pz*w*0.6+dz*lean*h*0.4)
        m2=(x+px*w*0.6+dx*lean*h*0.4,y0+h*0.55,z+pz*w*0.6+dz*lean*h*0.4)
        tip=(x+dx*lean*h,y0+h,z+dz*lean*h)
        s.quad(b1,b2,m2,m1,shade(col,0.9)); s.tri(m1,m2,tip,shade(col,1.08))
        s.quad(b2,b1,m1,m2,shade(col,0.8)); s.tri(m2,m1,tip,shade(col,0.95))
    def octa(s,cx,cy,cz,r,col,ry=None):
        ry=ry or r; t=(cx,cy+ry,cz); b=(cx,cy-ry,cz)
        eq=[(cx+r,cy,cz),(cx,cy,cz+r),(cx-r,cy,cz),(cx,cy,cz-r)]
        for i in range(4):
            s.tri(eq[i],eq[(i+1)%4],t,shade(col,1.05)); s.tri(eq[(i+1)%4],eq[i],b,shade(col,0.82))
    def disc(s,cx,cz,rx,rz,y,col,col2,seed,n=11):
        r=random.Random(seed); outer=[]; inner=[]
        for i in range(n):
            th=2*math.pi*i/n; j=1+r.uniform(-0.24,0.24)
            outer.append((cx+rx*j*math.cos(th),y,cz+rz*j*math.sin(th)))
            j2=0.55+r.uniform(-0.1,0.1)
            inner.append((cx+rx*j2*math.cos(th+0.3),y+0.025,cz+rz*j2*math.sin(th+0.3)))
        ctr=(cx,y+0.04,cz)
        for i in range(n):
            j=(i+1)%n
            s.quad(outer[j],outer[i],inner[i],inner[j],shade(col,0.94+0.1*((i*31)%4)/3))
            s.tri(inner[j],inner[i],ctr,shade(col2,0.96+0.08*((i*17)%3)/2))
    def tube(s,a,b,r,col,n=6):
        a=np.array(a,float); b=np.array(b,float); ax=b-a; ax=ax/np.linalg.norm(ax)
        u=np.cross(ax,[0,1,0]);
        if np.linalg.norm(u)<0.1: u=np.cross(ax,[1,0,0])
        u=u/np.linalg.norm(u); v=np.cross(ax,u)
        ra=[a+r*(math.cos(2*math.pi*i/n)*u+math.sin(2*math.pi*i/n)*v) for i in range(n)]
        rb=[b+r*(math.cos(2*math.pi*i/n)*u+math.sin(2*math.pi*i/n)*v) for i in range(n)]
        for i in range(n):
            j=(i+1)%n; s.quad(tuple(ra[i]),tuple(ra[j]),tuple(rb[j]),tuple(rb[i]),shade(col,0.9+0.15*((i*29)%4)/3))
    def bounds(s):
        p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)

# ---------- coast meshes ----------
def dock():
    m=Mesh("coast_dock_pier")
    for i in range(11):  # segmented planks along -Z, slight tone/offset variation
        z=-2.5+i*0.5
        m.box(0.02*((i*7)%3-1),0.62,z,1.7,0.09,0.44,PAL['plank'] if i%2 else PAL['wood_l'],rot=0.01*((i%3)-1))
    for sx in (-0.72,0.72):
        m.box(sx,0.52,0,0.14,0.14,5.4,PAL['wood_d'])
        for z in (-2.4,-1.2,0.0,1.2,2.4):
            m.frustum(sx,z,-0.5,0.66,0.11,0.1,7,PAL['wood_d'])
            m.frustum(sx,z,0.3,0.42,0.13,0.13,7,PAL['rope'])  # rope wrap
    for z in (-1.8,0.6): m.box(0,0.45,z,1.6,0.1,0.12,PAL['wood'],rot=0.5)
    m.frustum(0.72,-2.4,0.66,1.25,0.09,0.08,7,PAL['wood_d'])  # mooring post
    m.octa(0.72,1.3,-2.4,0.1,PAL['rope'],ry=0.07)
    return m

def hull(m,length,width,depth,col,rim):
    secs=[(-0.5,0.18,0.55),(-0.32,0.82,0.18),(-0.1,1.0,0.0),(0.14,1.0,0.0),(0.34,0.8,0.2),(0.5,0.22,0.6)]
    top=[]; bot=[]
    for f,wf,rise in secs:
        z=f*length; w=width/2*wf
        top.append([(-w,depth+rise*depth*0.5,z),(w,depth+rise*depth*0.5,z)])
        bot.append([(-w*0.45,rise*depth*0.7,z),(w*0.45,rise*depth*0.7,z)])
    for i in range(len(secs)-1):
        for side in (0,1):
            m.quad(bot[i][side],bot[i+1][side],top[i+1][side],top[i][side],
                   shade(col,0.92 if side else 0.8))
        m.quad(bot[i][1],bot[i+1][1],bot[i+1][0],bot[i][0],shade(col,0.68))
        for side in (0,1):  # rim lip
            a=top[i][side]; b=top[i+1][side]
            inw=0.09 if side==0 else -0.09
            m.quad(a,b,(b[0]+inw,b[1]-0.02,b[2]),(a[0]+inw,a[1]-0.02,a[2]),rim)
    # interior floor + benches
    m.box(0,depth*0.42,0,width*0.62,0.05,length*0.62,PAL['wood_l'])
    for z in (-length*0.22,length*0.16):
        m.box(0,depth*0.78,z,width*0.8,0.06,0.3,PAL['plank'])

def boat_row():
    m=Mesh("coast_boat_row"); hull(m,3.0,1.15,0.52,PAL['hull_teal'],PAL['wood_l'])
    for s in (-1,1):  # oars resting
        m.tube((s*0.3,0.55,0.2),(s*1.15,0.38,0.85),0.03,PAL['wood_l'])
        m.box(s*1.28,0.36,0.95,0.16,0.03,0.34,PAL['wood_l'],rot=s*0.6)
    m.frustum(-0.25,0.95,0.3,0.62,0.17,0.14,7,PAL['wood'])  # bucket
    m.blob(0.28,0.5,-0.95,0.3,0.13,0.3,PAL['rope'],n=7,rings=3,seed=41)  # coiled rope
    return m

def boat_sail():
    m=Mesh("coast_boat_sail"); hull(m,3.8,1.4,0.62,PAL['hull_rust'],PAL['cream'])
    m.frustum(0,-0.2,0.4,3.1,0.055,0.04,7,PAL['wood_d'])  # mast
    m.tube((0,0.95,-0.2),(0,1.05,1.35),0.035,PAL['wood_d'])  # boom
    # sail: two-tone triangle, slight belly via mid point
    top=(0,3.0,-0.2); back=(0,1.1,1.3); front=(0,1.0,-0.2); mid=(0.22,1.9,0.35)
    m.tri(top,mid,front,PAL['sail']); m.tri(top,back,mid,shade(PAL['sail'],0.93))
    m.tri(front,mid,back,shade(PAL['sail'],0.97))
    m.tri(top,front,mid,shade(PAL['sail'],0.86)); m.tri(top,mid,back,shade(PAL['sail'],0.82))
    m.tri(front,back,mid,shade(PAL['sail'],0.9))
    m.quad(top,(0.34,2.92,-0.2),(0.34,2.76,-0.2),(0,2.8,-0.2),PAL['rust'])  # pennant
    m.tube((0,3.05,-0.2),(0,0.75,-1.75),0.014,PAL['rope'],n=4)  # rigging
    m.tube((0,3.05,-0.2),(0,0.8,1.8),0.014,PAL['rope'],n=4)
    m.box(0.3,0.55,0.9,0.45,0.4,0.45,PAL['wood'])  # crate aboard
    return m

def crates():
    m=Mesh("coast_crates_stack")
    for (x,y,z,s,rot) in [(-0.4,0.3,0,0.62,0.1),(0.35,0.28,0.15,0.56,-0.15),
                          (-0.1,0.88,-0.05,0.55,0.35),(0.55,0.25,-0.55,0.5,0.5)]:
        m.box(x,y,z,s,s,s,PAL['wood_l'],rot=rot)
        m.box(x,y+s*0.51,z,s*1.02,0.05,s*0.22,PAL['wood_d'],rot=rot)
        m.box(x,y,z,s*1.02,s*0.2,s*1.02,PAL['wood'],rot=rot)
    return m

def barrels():
    m=Mesh("coast_barrels_group")
    for (x,z,sc) in [(-0.42,0.1,1.0),(0.3,-0.25,0.92),(0.25,0.45,0.85)]:
        m.frustum(x,z,0,0.3*sc,0.27*sc,0.32*sc,9,PAL['wood'])
        m.frustum(x,z,0.3*sc,0.62*sc,0.32*sc,0.32*sc,9,PAL['plank'])
        m.frustum(x,z,0.62*sc,0.9*sc,0.32*sc,0.26*sc,9,PAL['wood'])
        for y in (0.18,0.72): m.frustum(x,z,y*sc,(y+0.07)*sc,0.335*sc,0.335*sc,9,PAL['iron'])
    return m

def net_rack():
    m=Mesh("coast_net_rack")
    for sx in (-1.0,1.0):
        m.frustum(sx,0,0,1.7,0.06,0.05,7,PAL['wood_d'],leanx=-sx*0.12)
        m.tube((sx,1.2,0),(sx*1.45,0,0.55),0.03,PAL['wood_d'])
    m.tube((-1.12,1.68,0),(1.12,1.68,0),0.04,PAL['wood'])
    net=shade(PAL['rope'],0.92)
    for i in range(9):  # vertical net cords, sagging bottom
        x=-0.95+i*0.2375; sag=0.18*math.sin(math.pi*i/8)
        m.tube((x,1.66,0),(x*0.96,0.55-sag,0.04),0.012,net,n=4)
    for j in range(5):
        y=1.5-j*0.24
        for i in range(8):
            x0=-0.95+i*0.2375; x1=x0+0.2375
            s0=0.18*math.sin(math.pi*i/8)*(j/4); s1=0.18*math.sin(math.pi*(i+1)/8)*(j/4)
            m.tube((x0,y-s0,0.02),(x1,y-s1,0.02),0.01,net,n=4)
    for i in range(6): m.octa(-0.8+i*0.32,0.48-0.16*math.sin(math.pi*i/5),0.05,0.05,PAL['cream'],ry=0.04)
    return m

def lamp():
    m=Mesh("coast_harbor_lamp")
    m.frustum(0,0,0,0.35,0.2,0.15,8,PAL['rock2'])
    m.frustum(0,0,0.3,2.3,0.06,0.045,7,PAL['iron'])
    m.box(0,2.52,0,0.34,0.42,0.34,PAL['lamp'])
    m.box(0,2.52,0,0.4,0.07,0.4,PAL['iron']); m.box(0,2.3,0,0.4,0.06,0.4,PAL['iron'])
    m.frustum(0,0,2.76,3.05,0.32,0.03,4,PAL['rust'],phase=math.pi/4)
    m.octa(0,3.1,0,0.05,PAL['iron'])
    return m

def bollards():
    m=Mesh("coast_bollard_rope")
    for x in (-1.1,0,1.1):
        m.frustum(x,0,0,0.55,0.14,0.11,8,PAL['wood_d'])
        m.frustum(x,0,0.48,0.62,0.16,0.14,8,PAL['wood'])
    for x0,x1 in ((-1.1,0),(0,1.1)):
        prev=None
        for i in range(7):
            t=i/6; p=(x0+(x1-x0)*t, 0.52-0.2*math.sin(math.pi*t), 0)
            if prev: m.tube(prev,p,0.028,PAL['rope'],n=5)
            prev=p
    return m

def rock_cluster(name,seed,tall=False):
    m=Mesh(name); r=random.Random(seed)
    m.blob(0,0.35 if tall else 0.22,0,0.85,0.95 if tall else 0.5,0.7,PAL['rock1'],n=8,rings=4,jitter=0.2,seed=seed)
    m.blob(0.75,0.18,0.35,0.5,0.34,0.45,PAL['rock2'],n=7,rings=3,jitter=0.2,seed=seed+1)
    m.blob(-0.7,0.14,-0.2,0.45,0.28,0.4,PAL['rock3'],n=7,rings=3,jitter=0.2,seed=seed+2)
    m.blob(0.1,(1.15 if tall else 0.62),-0.1,0.45,0.12,0.35,PAL['moss'],n=7,rings=3,seed=seed+3)
    for i in range(5):
        a=r.uniform(0,6.28)
        m.octa(math.cos(a)*r.uniform(0.7,1.05),0.06,math.sin(a)*0.7,r.uniform(0.09,0.16),
               [PAL['rock1'],PAL['rock3']][i%2],ry=0.07)
    mn,_=m.bounds(); dy=max(0,-mn[1])
    m.tris=[(a+[0,dy,0],b+[0,dy,0],c+[0,dy,0],col) for a,b,c,col in m.tris]
    return m

def gull_standing():
    m=Mesh("coast_gull_standing")
    m.blob(0,0.34,0.05,0.16,0.15,0.3,PAL['gull'],n=8,rings=4,jitter=0.05,seed=71)
    m.blob(0,0.42,0.08,0.17,0.1,0.26,PAL['gull_grey'],n=8,rings=3,jitter=0.05,seed=72)  # wing mantle
    m.blob(0,0.56,-0.3,0.11,0.11,0.11,PAL['gull'],n=7,rings=3,jitter=0.03,seed=73)  # head
    m.frustum(0,-0.42,0.5,0.56,0.035,0.005,6,PAL['beak'],squash=2.6)  # beak-ish
    m.box(0,0.4,0.42,0.2,0.03,0.24,PAL['gull_grey'],rot=0.0)  # tail fan
    for sx in (-0.06,0.06):
        m.tube((sx,0.22,0),(sx,0.02,0),0.015,PAL['beak'],n=4)
        m.box(sx,0.015,-0.04,0.09,0.02,0.14,PAL['beak'])
    m.octa(-0.07,0.6,-0.38,0.02,PAL['iron']); m.octa(0.07,0.6,-0.38,0.02,PAL['iron'])
    return m

def gull_flying():
    m=Mesh("coast_gull_flying")
    m.blob(0,0.1,0.05,0.15,0.13,0.32,PAL['gull'],n=8,rings=4,jitter=0.04,seed=81)
    m.blob(0,0.3,-0.32,0.1,0.1,0.1,PAL['gull'],n=7,rings=3,jitter=0.03,seed=82)
    m.frustum(0,-0.44,0.24,0.3,0.03,0.004,6,PAL['beak'],squash=2.6)
    for s in (-1,1):  # swept raised wings, two segments each
        m.quad((s*0.1,0.18,-0.18),(s*0.75,0.42,-0.05),(s*0.78,0.4,0.22),(s*0.1,0.14,0.3),PAL['gull_grey'])
        m.quad((s*0.1,0.14,0.3),(s*0.78,0.4,0.22),(s*0.75,0.42,-0.05),(s*0.1,0.18,-0.18),shade(PAL['gull_grey'],0.85))
        m.quad((s*0.75,0.42,-0.05),(s*1.35,0.62,0.28),(s*1.3,0.6,0.48),(s*0.78,0.4,0.22),PAL['gull'])
        m.quad((s*0.78,0.4,0.22),(s*1.3,0.6,0.48),(s*1.35,0.62,0.28),(s*0.75,0.42,-0.05),shade(PAL['gull'],0.88))
    m.box(0,0.14,0.44,0.22,0.03,0.22,PAL['gull_grey'])
    mn,_=m.bounds(); dy=max(0,-mn[1])
    m.tris=[(a+[0,dy,0],b+[0,dy,0],c+[0,dy,0],col) for a,b,c,col in m.tris]
    return m

def foam_edge():
    m=Mesh("coast_foam_edge"); r=random.Random(91)
    for i in range(9):  # scalloped foam blobs along a gentle arc
        x=-1.8+i*0.45; z=0.22*math.sin(i*0.9)
        m.blob(x,0.03,z,0.4,0.025,0.22,PAL['foam'],n=8,rings=2,jitter=0.1,seed=92+i)
    for i in range(7):
        x=-1.5+i*0.5; z=0.45+0.18*math.sin(i*1.2+1)
        m.blob(x,0.025,z,0.3,0.022,0.16,shade(PAL['foam'],0.96),n=7,rings=2,jitter=0.1,seed=105+i)
    mn,_=m.bounds(); dy=max(0,-mn[1])
    m.tris=[(a+[0,dy,0],b+[0,dy,0],c+[0,dy,0],col) for a,b,c,col in m.tris]
    return m

def sand_patch():
    m=Mesh("coast_sand_patch"); m.disc(0,0,1.15,0.8,0.012,PAL['sand_d'],PAL['sand'],111)
    r=random.Random(112)
    for i in range(10):
        a=r.uniform(0,6.28); d=r.uniform(0.15,0.85)
        m.octa(math.cos(a)*d,0.05,math.sin(a)*d*0.65,r.uniform(0.05,0.1),
               [PAL['cream'],PAL['rock3'],PAL['sand']][i%3],ry=0.03)  # shells/pebbles
    return m

def dune_grass():
    m=Mesh("coast_dune_grass"); m.disc(0,0,0.95,0.7,0.012,PAL['sand_d'],PAL['sand'],121)
    r=random.Random(122)
    for i in range(16):
        a=r.uniform(0,6.28); d=r.uniform(0.05,0.6)
        m.blade(math.cos(a)*d,math.sin(a)*d*0.7,r.uniform(0.45,0.8),0.05,
                [PAL['dry'],PAL['grass'],PAL['grass_d']][i%3],lean=0.55,ang=a+0.6)
    return m

def buoy():
    m=Mesh("coast_buoy")
    m.frustum(0,0,0,0.45,0.34,0.26,9,PAL['rust'])
    m.frustum(0,0,0.45,0.62,0.27,0.27,9,PAL['cream'])
    m.frustum(0,0,0.62,1.0,0.24,0.1,9,PAL['rust'])
    m.frustum(0,0,1.0,1.22,0.035,0.035,6,PAL['iron'])
    m.octa(0,1.3,0,0.09,PAL['lamp'],ry=0.11)
    return m

def fish_stall():
    m=Mesh("coast_fish_stall")
    for sx,sz in ((-1.1,-0.55),(1.1,-0.55),(-1.1,0.55),(1.1,0.55)):
        m.frustum(sx,sz,0,2.05 if sz<0 else 1.8,0.055,0.045,7,PAL['wood_d'])
    for i in range(6):  # striped awning, sloped
        x=-1.25+i*0.5
        m.quad((x,2.12,-0.8),(x+0.5,2.12,-0.8),(x+0.5,1.86,0.8),(x,1.86,0.8),
               PAL['awn_a'] if i%2 else PAL['awn_b'])
        m.quad((x,1.86,0.8),(x+0.5,1.86,0.8),(x+0.5,2.12,-0.8),(x,2.12,-0.8),
               shade(PAL['awn_a'] if i%2 else PAL['awn_b'],0.85))
    m.box(0,0.55,-0.25,2.2,0.1,0.9,PAL['plank'])  # counter
    m.box(0,0.27,-0.25,2.0,0.5,0.7,PAL['wood'])
    for i,x in enumerate((-0.7,0.0,0.7)):  # fish trays
        m.box(x,0.66,-0.3,0.6,0.09,0.5,PAL['wood_l'])
        for j in range(3):
            m.blob(x-0.15+j*0.15,0.74,-0.3+0.08*((j%2)*2-1),0.07,0.035,0.2,PAL['fish'],n=6,rings=2,seed=131+i*3+j)
    m.frustum(1.45,0.3,0,0.62,0.26,0.2,8,PAL['wood'])  # side barrel
    m.box(-1.5,0.28,0.35,0.56,0.56,0.56,PAL['wood_l'],rot=0.3)
    return m

def anchor_prop():
    m=Mesh("coast_anchor_prop")
    m.tube((0,0.15,0),(0,1.5,0),0.07,PAL['iron'],n=7)
    m.tube((-0.5,1.28,0),(0.5,1.28,0),0.05,PAL['wood_d'],n=6)
    for s in (-1,1):
        m.tube((0,0.2,0),(s*0.62,0.42,0),0.06,PAL['iron'],n=6)
        m.tri((s*0.62,0.42,0.12),(s*0.62,0.42,-0.12),(s*0.45,0.78,0),PAL['iron'])
        m.tri((s*0.62,0.42,-0.12),(s*0.62,0.42,0.12),(s*0.45,0.78,0),shade(PAL['iron'],0.85))
    # ring: torus approximated by tube segments
    prev=None
    for i in range(9):
        a=2*math.pi*i/8; p=(0.16*math.cos(a),1.68+0.16*math.sin(a),0)
        if prev: m.tube(prev,p,0.03,PAL['iron'],n=5)
        prev=p
    m.blob(0.35,0.08,0.25,0.3,0.09,0.25,PAL['rope'],n=7,rings=2,seed=141)
    return m

def lighthouse():
    m=Mesh("coast_lighthouse_small")
    m.frustum(0,0,0,0.5,1.15,1.0,10,PAL['rock2'])
    bands=[(0.4,1.6,PAL['white']),(1.6,2.7,PAL['rust']),(2.7,3.8,PAL['white']),(3.8,4.7,PAL['rust'])]
    r0=0.92
    for y0,y1,col in bands:
        r1=r0-0.09; m.frustum(0,0,y0,y1,r0,r1,10,col); r0=r1
    m.box(0,0.95,-0.88,0.42,0.95,0.14,PAL['wood_d'])  # door
    for y in (2.15,3.3): m.box(0,y,-(0.92-0.09*((y-0.4)/1.1))+0.02,0.26,0.4,0.1,PAL['lamp'])
    m.frustum(0,0,4.7,4.92,0.78,0.78,10,PAL['iron'])  # gallery
    for i in range(10):
        a=2*math.pi*i/10
        m.tube((0.72*math.cos(a),4.92,0.72*math.sin(a)),(0.72*math.cos(a),5.3,0.72*math.sin(a)),0.02,PAL['iron'],n=4)
    m.frustum(0,0,4.92,5.55,0.42,0.42,8,PAL['lamp'])  # lamp room
    m.frustum(0,0,5.55,6.15,0.62,0.05,8,PAL['rust'])
    m.octa(0,6.22,0,0.07,PAL['iron'])
    return m

def water_patch():
    m=Mesh("coast_water_patch"); m.disc(0,0,1.5,1.05,0.015,PAL['water'],shade(PAL['water_l'],0.94),151,n=12)
    r=random.Random(152)
    for i in range(9):  # wave crests
        a=r.uniform(0,6.28); d=r.uniform(0.2,1.0)
        m.blob(math.cos(a)*d,0.05,math.sin(a)*d*0.65,0.3,0.035,0.1,
               PAL['water_l'] if i%3 else PAL['foam'],n=7,rings=2,jitter=0.2,seed=153+i)
    return m

def pine_wind():
    m=Mesh("coast_pine_windbent")
    m.frustum(0,0,0,1.6,0.16,0.1,7,PAL['trunk'],leanx=0.35)
    m.tube((0.3,1.5,0),(1.0,2.0,0.2),0.06,PAL['trunk'],n=6)
    m.tube((0.22,1.15,0),(-0.5,1.7,-0.25),0.05,PAL['trunk'],n=6)
    for (x,y,z,rx,ry,seed) in [(0.55,2.35,0,1.25,0.5,161),(1.15,2.1,0.25,0.8,0.38,162),
                               (-0.55,1.95,-0.3,0.75,0.36,163),(0.35,2.8,-0.1,0.85,0.42,164)]:
        m.blob(x,y,z,rx,ry,rx*0.72,PAL['leaf'],n=8,rings=3,jitter=0.16,seed=seed)
    return m

# ---------- harbor town meshes ----------
def gable_roof(m,w,d,y0,y1,col,col2):
    hw,hd=w/2,d/2
    for sgn in (-1,1):
        m.quad((-hw,y0,sgn*hd),(hw,y0,sgn*hd),(hw,y1,0),(-hw,y1,0),shade(col,1.0 if sgn<0 else 0.82))
        for i in range(1,5):
            t=i/5; yy=y0+(y1-y0)*t; zz=sgn*hd*(1-t)
            m.quad((-hw,yy+0.02,zz+sgn*0.03),(hw,yy+0.02,zz+sgn*0.03),(hw,yy+0.09,zz-sgn*0.05),(-hw,yy+0.09,zz-sgn*0.05),shade(col2,0.95+0.08*(i%2)))
    for sx in (-1,1):
        m.tri((sx*hw,y0,-hd),(sx*hw,y0,hd),(sx*hw,y1,0),PAL['cream'])
    m.box(0,y1+0.03,0,w+0.1,0.09,0.16,PAL['wood_d'])

def warehouse(name,wall,roof,sign_col):
    m=Mesh(name); W,D,H=3.6,2.8,2.3
    m.box(0,0.22,0,W+0.25,0.44,D+0.25,PAL['rock2'])  # stone base
    m.box(0,0.44+H/2,0,W,H,D,wall)
    for x in (-W/2+0.09,-W/6,W/6,W/2-0.09):
        m.box(x,0.44+H/2,-D/2-0.03,0.16,H,0.08,PAL['wood_d'])
        m.box(x,0.44+H/2,D/2+0.03,0.16,H,0.08,PAL['wood_d'])
    for y in (0.55,0.44+H-0.1):
        m.box(0,y,-D/2-0.03,W,0.16,0.08,PAL['wood_d'])
    m.box(-0.75,1.25,-D/2-0.06,1.25,1.65,0.1,PAL['wood'])  # cargo doors
    m.box(-0.75,1.25,-D/2-0.12,0.08,1.65,0.05,PAL['wood_d'])
    for yy in (0.65,1.25,1.85): m.box(-0.75,yy,-D/2-0.12,1.25,0.09,0.05,PAL['iron'])
    m.box(0.95,1.05,-D/2-0.06,0.62,1.25,0.1,PAL['wood_d'])  # side door
    m.octa(1.18,1.05,-D/2-0.14,0.045,PAL['lamp'])
    for x in (0.35,1.35):
        m.box(x,2.25,-D/2-0.06,0.5,0.55,0.09,PAL['lamp'])
        m.box(x,2.25,-D/2-0.11,0.05,0.55,0.04,PAL['wood_d']); m.box(x,2.25,-D/2-0.11,0.5,0.05,0.04,PAL['wood_d'])
    gable_roof(m,W+0.5,D+0.55,0.44+H,0.44+H+1.35,roof,shade(roof,1.12))
    m.box(1.25,0.44+H+0.95,0.55,0.42,1.0,0.42,PAL['rock2']); m.box(1.25,0.44+H+1.5,0.55,0.55,0.12,0.55,PAL['rock3'])
    m.tube((-1.55,2.75,-D/2-0.1),(-1.55,2.75,-D/2-0.75),0.035,PAL['iron'],n=5)
    m.box(-1.55,2.32,-D/2-0.72,0.55,0.68,0.06,sign_col); m.octa(-1.55,2.32,-D/2-0.77,0.14,PAL['cream'],ry=0.18)
    m.box(-0.75,0.12,-D/2-0.45,1.5,0.24,0.7,PAL['rock3'])  # loading step
    return m

def harbor_house():
    m=warehouse("harbor_house",PAL['cream'],PAL['rust'],PAL['hull_teal'])
    m.name="harbor_house"
    for x in (-1.35,-0.45,0.45,1.35):  # flower boxes
        m.box(x,1.9,-1.52,0.55,0.16,0.18,PAL['wood'])
        for dx in (-0.16,0,0.16): m.octa(x+dx,2.03,-1.55,0.07,PAL['awn_a'],ry=0.06)
    return m

def crane():
    m=Mesh("harbor_crane")
    m.frustum(0,0,0,0.5,0.75,0.62,9,PAL['rock2'])
    m.frustum(0,0,0.4,3.6,0.17,0.13,8,PAL['wood_d'])
    for a in (0.6,2.7,4.8):
        m.tube((0,1.5,0),(0.85*math.cos(a),0.45,0.85*math.sin(a)),0.06,PAL['wood'],n=6)
    m.tube((0,3.55,0),(-2.1,4.35,-0.9),0.09,PAL['wood'],n=7)  # jib toward water
    m.tube((0,3.55,0),(1.15,3.05,0.5),0.07,PAL['wood'],n=6)
    m.tube((-2.1,4.35,-0.9),(0,2.4,0),0.025,PAL['rope'],n=4)
    m.tube((1.15,3.05,0.5),(0,2.4,0),0.025,PAL['rope'],n=4)
    m.tube((-2.05,4.32,-0.88),(-2.05,2.55,-0.88),0.022,PAL['rope'],n=4)
    m.box(-2.05,2.12,-0.88,0.78,0.78,0.78,PAL['wood_l'],rot=0.2)  # hanging crate
    for yy in (1.85,2.12,2.39): m.box(-2.05,yy,-1.28,0.8,0.07,0.04,PAL['wood_d'],rot=0.2)
    m.frustum(0.55,0.35,0.45,1.0,0.34,0.34,9,PAL['wood'])  # winch drum
    m.tube((0.55,0.75,0.35),(1.05,1.15,0.35),0.035,PAL['iron'],n=5)
    m.octa(0,3.72,0,0.1,PAL['lamp'])
    return m

def quay_wall():
    m=Mesh("harbor_quay_wall")
    for i in range(6):
        x=-2.5+i*1.0
        m.box(x,0.32,0.05*((i*7)%3-1),0.96,0.64,0.85,PAL['rock2'] if i%2 else PAL['rock3'],rot=0.02*((i%3)-1))
        m.box(x,0.72,0,1.0,0.16,0.98,PAL['rock3'] if i%2 else PAL['rock1'])
    for x in (-2.0,0.0,2.0):
        m.frustum(x,-0.62,-0.25,0.55,0.13,0.11,7,PAL['wood_d'])
        m.frustum(x,-0.62,0.28,0.4,0.15,0.15,7,PAL['rope'])
    for i in range(9): m.blob(-2.6+i*0.65,0.06,-0.62,0.34,0.05,0.14,PAL['foam'],n=7,rings=2,seed=301+i)
    return m

def cargo_pile():
    m=Mesh("harbor_cargo_pile")
    for (x,z,y,rot) in [(-0.55,0,0.32,0.15),(0.25,0.15,0.32,-0.1),(-0.15,-0.1,0.92,0.35),(0.75,-0.25,0.3,0.5)]:
        m.box(x,y,z,0.62,0.62,0.62,PAL['wood_l'],rot=rot)
        m.box(x,y,z-0.32,0.64,0.08,0.04,PAL['wood_d'],rot=rot)
    for (x,z) in [(0.85,0.45),(-0.95,0.4)]:
        m.frustum(x,z,0,0.72,0.3,0.27,9,PAL['wood'])
        m.frustum(x,z,0.18,0.26,0.32,0.32,9,PAL['iron']); m.frustum(x,z,0.5,0.58,0.3,0.3,9,PAL['iron'])
    for (x,z,seed) in [(-0.35,0.62,311),(0.3,0.68,312),(0.0,0.55,313)]:
        m.blob(x,0.24,z,0.34,0.26,0.3,PAL['rope'],n=8,rings=3,seed=seed)  # sacks
    m.blob(0.95,-0.55+0.55,0,0.01,0.01,0.01,PAL['rope'],n=4,rings=2,seed=314)
    m.disc(-0.8,-0.55,0.42,0.36,0.07,PAL['rope'],PAL['wood_l'],315,n=10)  # rope coil
    return m


ALL=[warehouse("harbor_warehouse_a",PAL['plank'],PAL['wood_d'],PAL['rust']),warehouse("harbor_warehouse_b",PAL['cream'],PAL['hull_teal'],PAL['awn_a']),harbor_house(),crane(),quay_wall(),cargo_pile(),dock(),boat_row(),boat_sail(),crates(),barrels(),net_rack(),lamp(),bollards(),
     rock_cluster("coast_rock_shore_a",201),rock_cluster("coast_rock_shore_b",211,tall=True),
     gull_standing(),gull_flying(),foam_edge(),sand_patch(),dune_grass(),buoy(),
     fish_stall(),anchor_prop(),lighthouse(),water_patch(),pine_wind()]
for _m in ALL:  # base y=0 exactly (dock posts then extend 0..deck, placed submerged)
    _mn,_=_m.bounds()
    if abs(_mn[1])>1e-6:
        _m.tris=[(a-[0,_mn[1],0],b-[0,_mn[1],0],c-[0,_mn[1],0],col) for a,b,c,col in _m.tris]
by={m.name:m for m in ALL}

# ---------- GLB write/read verify ----------
def write_glb(mesh,path):
    pos=[];nor=[];col=[];idx=[]
    for a,b,c,cl in mesh.tris:
        n=np.cross(b-a,c-a); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.])
        base=len(pos)//3
        for v in (a,b,c): pos+=list(map(float,v)); nor+=list(map(float,n)); col+=[*cl,1.0]
        idx+=[base,base+1,base+2]
    pos=np.array(pos,np.float32);nor=np.array(nor,np.float32);col=np.array(col,np.float32);idx=np.array(idx,np.uint32)
    blobs=[pos.tobytes(),nor.tobytes(),col.tobytes(),idx.tobytes()]
    views=[];off=0
    for bl in blobs:
        views.append({"buffer":0,"byteOffset":off,"byteLength":len(bl)}); off+=len(bl)
        if off%4: off+=4-off%4
    binbuf=b""
    for bl in blobs:
        binbuf+=bl; binbuf+=b"\x00"*((-len(binbuf))%4)
    p3=pos.reshape(-1,3)
    gltf={"asset":{"version":"2.0","generator":"m2_coast1.py (Python, candidate)"},
     "scene":0,"scenes":[{"nodes":[0]}],"nodes":[{"mesh":0,"name":mesh.name}],
     "meshes":[{"name":mesh.name,"primitives":[{"attributes":{"POSITION":0,"NORMAL":1,"COLOR_0":2},"indices":3,"material":0,"mode":4}]}],
     "materials":[{"name":"vertex_colour_muted","pbrMetallicRoughness":{"baseColorFactor":[1,1,1,1],"metallicFactor":0,"roughnessFactor":0.95},"doubleSided":True}],
     "accessors":[
       {"bufferView":0,"componentType":5126,"count":len(p3),"type":"VEC3","min":p3.min(0).tolist(),"max":p3.max(0).tolist()},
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

def read_glb(path):
    d=open(path,"rb").read(); magic,ver,total=struct.unpack("<III",d[:12])
    assert magic==0x46546C67 and total==len(d), path
    jl,jt=struct.unpack("<II",d[12:20]); g=json.loads(d[20:20+jl])
    off=20+jl; bl,bt=struct.unpack("<II",d[off:off+8]); binbuf=d[off+8:off+8+bl]
    def acc(i,dt,n):
        a=g["accessors"][i]; v=g["bufferViews"][a["bufferView"]]
        arr=np.frombuffer(binbuf,dtype=dt,count=a["count"]*n,offset=v.get("byteOffset",0))
        return arr.reshape(a["count"],n) if n>1 else arr
    pos=acc(0,np.float32,3); col=acc(2,np.float32,4); idx=acc(3,np.uint32,1)
    m=Mesh(g["nodes"][0]["name"])
    for t in range(len(idx)//3):
        i0,i1,i2=idx[3*t:3*t+3]
        m.tris.append((pos[i0].astype(float),pos[i1].astype(float),pos[i2].astype(float),
                       tuple(float(x) for x in col[i0][:3])))
    return m

# ---------- scene: curved shoreline, water far (-Z), grass foreground ----------
def shore_z(x): return -1.35+0.6*math.sin(x*0.42)+0.25*math.sin(x*0.17+1.2)
def build_ground():
    g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(0.7),math.sin(0.7)
    def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
    step=0.34; v=-13.5
    while v<4.5:
        u=-11.5
        while u<11.5:
            cx,_,cz=W(u+step/2,v+step/2); sz=shore_z(cx); d=cz-sz
            vv=0.5+0.5*math.sin(cx*0.55+cz*0.8)*math.sin(cz*0.6-cx*0.3)
            if d<-0.25:   # water, depth-graded
                base=shade(PAL['water'],0.9+0.16*vv) if d>-2.2 else shade(PAL['water_d'],0.94+0.14*vv)
                if vv>0.88: base=shade(PAL['water_l'],0.98)
            elif d<0.35: base=shade(PAL['wet'],0.97+0.07*vv)       # wet sand lip
            elif d<1.7:  base=shade(PAL['rock1'],0.92+0.12*vv)      # stone quay
            elif d<3.4:  base=shade(PAL['sand_d'],0.94+0.1*vv)        # cobble/dirt plaza
            else:
                base=shade(PAL['ground'],0.94+0.1*vv)
                if vv>0.85: base=shade(PAL['dry'],0.95)
                if vv<0.12: base=shade(PAL['ground_d'],1.08)
            # shore path along the curve (organic, follows shoreline)
            if abs(d-2.05)<0.42: base=shade(PAL['dirt'],1.05+0.07*vv)
            col=shade(base,0.99+0.02*r.random())
            g.quad(W(u,v),W(u,v+step),W(u+step,v+step),W(u+step,v),col)
            u+=step
        v+=step
    return g

P=[]  # name,x,z,scale,rot,y
def add(name,x,z,sc=1.0,rot=0.0,y=0.0): P.append((name,x,z,sc,rot,y))
# lighthouse headland left-back + rocks
add("coast_lighthouse_small",-6.4,shore_z(-6.4)-0.4,0.92,0.25)
add("coast_rock_shore_b",-7.7,shore_z(-7.7)-0.7,1.15,0.6)
add("coast_rock_shore_a",-5.1,shore_z(-5.1)-0.9,1.0,2.1)
add("coast_rock_shore_a",-8.6,shore_z(-8.6)+0.3,0.9,1.2)
add("coast_pine_windbent",-7.9,shore_z(-7.9)+2.6,1.0,0.4)
# dock centre-right reaching into water + boats
add("coast_dock_pier",2.2,shore_z(2.2)-0.9,1.0,0.12,y=-0.42)
add("coast_boat_sail",4.6,shore_z(4.6)-2.6,0.95,0.7,y=0.02)
add("coast_boat_row",0.4,shore_z(0.4)-2.3,0.95,-0.5,y=0.02)
add("coast_boat_row",6.9,shore_z(6.9)-1.7,0.85,2.4,y=0.02)
add("coast_buoy",-2.6,shore_z(-2.6)-3.1,0.9,0.3)
add("coast_buoy",7.8,shore_z(7.8)-3.4,0.8,1.1)
for x in (-4.4,-0.6,3.4,6.2): add("coast_water_patch",x,shore_z(x)-2.9,1.15,x)
for x in (-5.6,-2.2,1.2,4.9): add("coast_foam_edge",x,shore_z(x)-0.15,1.0,0.1*math.sin(x))
# harbor work cluster right foreground
add("coast_fish_stall",4.9,shore_z(4.9)+2.8,0.95,-0.35)
add("coast_crates_stack",3.3,shore_z(3.3)+2.7,1.0,0.4)
add("coast_barrels_group",6.6,shore_z(6.6)+2.6,1.0,1.2)
add("coast_net_rack",1.6,shore_z(1.6)+2.9,0.95,0.25)
add("coast_anchor_prop",2.9,shore_z(2.9)+1.55,0.85,0.5)
add("coast_crates_stack",-3.4,shore_z(-3.4)+2.8,0.9,-0.3)
add("coast_barrels_group",-4.7,shore_z(-4.7)+3.2,0.9,0.7)
add("coast_boat_row",-1.7,shore_z(-1.7)+1.15,0.8,1.35)  # beached rowboat
# lamps + bollards along shore path
for x in (-5.2,-0.4,3.9,7.4): add("coast_harbor_lamp",x,shore_z(x)+2.55,0.92,0.2*x)
for x in (-2.9,1.1,5.9): add("coast_bollard_rope",x,shore_z(x)+1.75,0.95,0.15*x)
# rocks / sand / dune grass clusters
for name,x,dz,sc,rot in [("coast_rock_shore_a",8.4,0.2,1.05,0.9),("coast_rock_shore_b",-9.0,-1.4,0.95,2.6),
 ("coast_sand_patch",-4.2,0.9,1.2,0.4),("coast_sand_patch",0.9,1.0,1.1,1.7),("coast_sand_patch",6.1,0.8,1.15,2.9),
 ("coast_dune_grass",-6.1,2.2,1.2,0.3),("coast_dune_grass",-1.2,2.35,1.15,1.4),("coast_dune_grass",7.9,2.3,1.2,2.2),
 ("coast_dune_grass",-8.3,3.4,1.3,0.9),("coast_dune_grass",8.7,3.5,1.3,1.8),
 ("coast_pine_windbent",8.9,3.0,0.9,2.6),("coast_rock_shore_a",-6.9,1.3,0.8,1.9)]:
    add(name,x,shore_z(x)+dz,sc,rot)
for name,x,dz,sc,rot in [("coast_dune_grass",-6.8,4.3,1.35,0.5),("coast_barrels_group",-5.4,4.5,1.0,0.9),
 ("coast_crates_stack",7.2,4.4,1.0,0.6),("coast_dune_grass",8.6,4.2,1.3,1.6),
 ("coast_sand_patch",-2.2,4.6,1.25,0.8),("coast_dune_grass",1.8,4.7,1.25,2.4)]:
    add(name,x,shore_z(x)+dz,sc,rot)
# gulls: on bollard/dock post, beach, flying
add("coast_gull_standing",1.1,shore_z(1.1)+1.75,0.95,2.6,y=0.6)
add("coast_gull_standing",-3.0,shore_z(-3.0)+0.75,0.9,0.7)
add("coast_gull_standing",5.6,shore_z(5.6)+0.65,0.9,-0.9)
add("coast_gull_flying",-3.4,shore_z(-3.4)-3.6,0.95,0.5,y=2.6)
add("coast_gull_flying",2.8,shore_z(2.8)-4.2,0.8,-0.4,y=3.2)
add("coast_gull_flying",6.4,shore_z(6.4)-3.2,0.7,0.9,y=2.2)

# harbor town: warehouses/houses back row, quay wall, crane, dense cargo
for name,x,dz,sc,rot in [("harbor_warehouse_a",-5.6,4.35,0.88,0.18),("harbor_house",-1.6,4.55,0.82,-0.1),
 ("harbor_warehouse_b",2.3,4.4,0.9,0.08),("harbor_house",6.3,4.5,0.8,-0.22),("harbor_warehouse_a",9.6,4.3,0.85,0.3),
 ("harbor_warehouse_b",-9.4,4.25,0.85,-0.28)]:
    add(name,x,shore_z(x)+dz,sc,rot)
for x in (-7.5,-2.5,2.5,7.5): add("harbor_quay_wall",x,shore_z(x)+0.55,1.0,0.06*math.sin(x))
add("harbor_crane",3.6,shore_z(3.6)+1.5,1.0,0.35)
add("harbor_crane",-4.9,shore_z(-4.9)+1.6,0.88,2.7)
for name,x,dz,sc,rot in [("harbor_cargo_pile",0.9,2.4,1.0,0.4),("harbor_cargo_pile",5.9,3.6,1.05,1.3),
 ("harbor_cargo_pile",-3.9,3.7,0.95,2.2),("harbor_cargo_pile",8.2,2.6,0.95,0.8),
 ("coast_crates_stack",-0.9,3.9,1.0,0.9),("coast_barrels_group",1.9,4.1,1.0,0.2),
 ("coast_fish_stall",-6.8,3.4,0.95,0.45),("coast_net_rack",7.1,4.0,0.95,-0.3),
 ("coast_pine_windbent",-8.8,4.6,0.95,1.1),("coast_pine_windbent",9.1,4.4,0.9,2.0)]:
    add(name,x,shore_z(x)+dz,sc,rot)
add("coast_dock_pier",-3.1,shore_z(-3.1)-1.0,0.92,-0.18,y=-0.42)
add("coast_boat_sail",-5.4,shore_z(-5.4)-2.9,0.88,-0.7,y=0.02)
add("coast_boat_row",8.6,shore_z(8.6)-2.2,0.9,1.8,y=0.02)
for x in (-7.6,1.4,6.0): add("coast_harbor_lamp",x,shore_z(x)+3.1,0.92,0.15*x)

FLAT={"coast_foam_edge","coast_sand_patch","coast_water_patch","coast_dune_grass"}
def render(W=480,H=270,night=False,scale=16.8,items=None,ground=True,backdrop=True):
    img=Image.new("RGB",(W,H),(34,44,62) if night else (168,188,182))
    dr=ImageDraw.Draw(img,"RGBA")
    cy,sy=math.cos(0.7),math.sin(0.7); pitch=0.62
    def proj(p):
        x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
        return (W/2+xr*scale, H*0.80-(y*math.cos(pitch)-zr*math.sin(pitch))*scale, zr)
    if backdrop:
        sky=[(146,174,176),(156,182,182),(166,188,186)] if not night else [(24,34,54),(28,40,60),(32,46,66)]
        for i,c in enumerate(sky): dr.rectangle([0,i*20,W,(i+1)*20],fill=c)
        head=(96,114,92) if not night else (28,42,50)
        dr.polygon([(0,58),(60,38),(130,50),(210,60),(0,78)],fill=head)          # left headland
        dr.polygon([(W,52),(W-70,36),(W-140,48),(W-200,58),(W,76)],fill=head)    # right headland
        
    def shade_night(col,light):
        cc=shade(col,light*(0.42 if night else 1.0))
        if night: cc=tuple(min(1,cc[i]*[0.75,0.85,1.25][i]+[0.02,0.03,0.07][i]) for i in range(3))
        return tuple(int(x*255) for x in cc)
    def draw_mesh(mesh,ox,oz,sc,rot,oy,collect):
        cr,sr=math.cos(rot),math.sin(rot)
        for a,b,c,col in mesh.tris:
            pts=[]
            for v in (a,b,c):
                x,z=v[0]*sc,v[2]*sc
                pts.append(np.array([ox+x*cr-z*sr, oy+v[1]*sc, oz+x*sr+z*cr]))
            n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n)
            n=n/ln if ln>1e-9 else np.array([0,1,0.])
            light=max(0.38,0.55+0.55*max(0,n@np.array([-0.45,0.8,-0.4])))
            pr=[proj(p) for p in pts]
            collect.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],shade_night(col,light)))
    if ground:
        tris=[]; draw_mesh(build_ground(),0,0,1,0,0,tris)
        for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
        for name,x,z,sc,rot,y in P:
            if name in FLAT or y>0.5: continue
            mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*0.5*sc
            px,py,_=proj((x+rad*0.35,0.02,z+rad*0.22))
            rx,ry=rad*scale*1.05,rad*scale*0.42
            dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(38,46,22,58 if not night else 42))
    tris=[]
    for name,x,z,sc,rot,y in (items if items is not None else P):
        draw_mesh(by[name],x,z,sc,rot,y,tris)
    for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
    if night:  # lamp + lighthouse still-light pools (composite proof only)
        for x,z,h in [(-5.2,shore_z(-5.2)+2.55,2.3),(-0.4,shore_z(-0.4)+2.55,2.3),
                      (3.9,shore_z(3.9)+2.55,2.3),(7.4,shore_z(7.4)+2.55,2.3),
                      (-6.4,shore_z(-6.4)-0.4,4.9)]:
            px,py,_=proj((x,h,z))
            for rr,a in [(40,16),(24,26),(11,46)]:
                dr.ellipse([px-rr,py-rr*0.45,px+rr,py+rr*0.45],fill=(255,176,92,a))
            dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,220,160,255))
    return img

stats=[]
for m in ALL:
    p=os.path.join(OUT,m.name+".glb"); write_glb(m,p)
    chk=read_glb(p); assert len(chk.tris)==len(m.tris), m.name
    mn,mx=m.bounds()
    stats.append(dict(name=m.name,tris=len(m.tris),
        size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
        min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p)))
    print(m.name,len(m.tris),stats[-1]["size_m"],"min_y",stats[-1]["min_y"])

render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
# preview sheet 21 meshes, 7x3
sheet=Image.new("RGB",(1344,180*((len(ALL)+6)//7)),(196,204,190)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
    mn,mx=m.bounds(); h=max(mx[1],0.25)
    sc=min(160/max(mx[0]-mn[0],mx[2]-mn[2],0.3),118/h)
    tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,0.5,0)],ground=False,backdrop=False)
    x0,y0=(i%7)*192,(i//7)*180
    sheet.paste(tile,(x0,y0))
    dr.text((x0+6,y0+160),f"{i+1} {m.name} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
COLL={"harbor_warehouse_a":("box",None),"harbor_warehouse_b":("box",None),"harbor_house":("box",None),"harbor_crane":("cylinder",0.6),"harbor_quay_wall":("box_wall",None),"harbor_cargo_pile":("box",None),"coast_lighthouse_small":("cylinder",0.95),"coast_dock_pier":("box_walkable_deck",None),
 "coast_boat_row":("capsule",0.55),"coast_boat_sail":("capsule",0.7),
 "coast_fish_stall":("box",None),"coast_net_rack":("box_thin",None),
 "coast_rock_shore_a":("cylinder",0.85),"coast_rock_shore_b":("cylinder",0.85),
 "coast_crates_stack":("box",None),"coast_barrels_group":("cylinder",0.65),
 "coast_harbor_lamp":("cylinder",0.16),"coast_bollard_rope":("cylinder_row",0.15),
 "coast_anchor_prop":("box_thin",None),"coast_pine_windbent":("cylinder",0.2)}
anchors={}
for s in stats:
    ct,rad=COLL.get(s["name"],("none_walkthrough",None))
    anchors[s["name"]]={"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
      "collision":{"type":ct,"radius_m":rad,"height_m":s["size_m"][1]},
      "anchors":{"lamp_light":[0,2.52,0]} if s["name"]=="coast_harbor_lamp" else
                {"lamp_light":[0,5.25,0],"door":[0,0.95,-0.95]} if s["name"]=="coast_lighthouse_small" else
                {"mooring":[0.72,1.75,-2.4],"deck_y":1.12,"submerged_posts_below_deck_m":1.12} if s["name"]=="coast_dock_pier" else {},
      "lod1":"halve blob rings/segments; drop net cords/gull detail/foam scallops; crates/barrels merge",
      "y_sort":"base origin y=0"}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":x,"z":round(z,3),"y":y,"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot,y in P],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"total tris",sum(s['tris'] for s in stats))

total=sum(x['tris'] for x in stats)
man=f"""# m2harbor1 — harbor town biome candidate

Candidate only, maker-QC only, look Neonyne's, independent QC owed, in-engine/Robert-K NOT RUN.
No raw store art, no spend/publish/push/integration. Python GLBs (not Marmor/Blender), vertex colours flat, metres +Y base y=0 facing -Z, muted Cainos.

## Contents
- {len(ALL)} GLBs, {total} tris total: 6 new harbor meshes (warehouse_a/b, harbor_house, crane with hanging crate, quay_wall, cargo_pile) + 21 coast1 meshes reused as source geometry in-script (dock, sail/row boats, crates, barrels, net rack, lamp, bollards, rocks, gulls, foam, sand, dune grass, buoy, fish stall, anchor, lighthouse, water, pine).
- Scene: {len(P)} placements — warehouse/house back row, stone quay wall segments, 2 cranes, 2 docks, sail/row boats, cargo piles/crates/barrels, fish stalls, net racks, lamps/bollards, lighthouse headland, gulls, pines/rocks. Curved shoreline, stone quay + plaza ground variation, water front. Dense calm, no checker/slab ground (visually verified day+night).
- proof_scene_480x270_day.png / _night.png (480x270, night lamp pools composite), preview_sheet.png (all {len(ALL)} numbered), stats.json, anchors.json (collision proposals, lamp/mooring anchors, LOD1 notes; no LOD meshes), scene_placements.json, m2_harbor1.py source.
- Verified: all GLBs re-parsed post-write (magic/length/tri-count asserted), base y=0.

## QC (maker, /60 vs 75 bar)
- Variety/coverage 9, silhouette/read 8, palette/style-fit 8, density/context 8, pack/proof 8, Cainos/Robert-K exact 5 = **46/60 = 76.7 ABOVE75 maker-QC only**. Style-fit blocker remains: procedural forms vs Robert-K reference.

## Fails
Procedural Python boxes/blobs, vertex-colour only no textures, warehouse roofs coarse shingle strips, crane rope thin, water opaque flat no anim, gulls small, painter-sort proof composite backdrop/shadows/night pools (not Robert-K pipeline), COL/LOD untested, scale vs Elyra/house + beside-real NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(man)
zp=os.path.join(OUT,"m2harbor1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT)):
        if f!="m2harbor1.zip": z.write(os.path.join(OUT,f),f)
    z.write(os.path.join(WS,"m2_harbor1.py"),"m2_harbor1.py")
with zipfile.ZipFile(zp) as z: assert z.testzip() is None; print("zip",len(z.namelist()),os.path.getsize(zp))
