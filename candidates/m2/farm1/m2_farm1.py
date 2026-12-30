#!/usr/bin/env python3
"""M2 farm1: farm biome, low-poly Robert-K direction, muted Cainos palette.
Candidate only, QC75 bar. Python GLBs, vertex colours, flat shading,
metres +Y up, base y=0, facing -Z. Organic curved shoreline, no slab/checker.
No raw store art, no spend/publish/push/integration. Maker-QC only."""
import json, math, os, random, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2farm1"); os.makedirs(OUT, exist_ok=True)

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
  leaf=C("#5F7031"), trunk=C("#6B4A33"), barn=C("#96604C"), barn_d=C("#7E4F3E"),
  roof=C("#5F554C"), roof_l=C("#6E6358"), cream2=C("#E8DCC2"), wheat=C("#C2A55C"),
  wheat_l=C("#D3B96E"), straw=C("#CBB26A"), soil=C("#6E563E"), soil_d=C("#5C4834"),
  veg=C("#5E7A34"), veg_l=C("#74904A"), pumpkin=C("#B87A44"), apple=C("#A65A4C"),
  cow=C("#E0D8C8"), cow_patch=C("#6B5138"), pig=C("#C49A8C"), chicken=C("#E8E2D2"),
  comb=C("#A65A4C"), stone=C("#8A8578"), water2=C("#5E8680"), sack=C("#B09A72"))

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


# ---------- farm meshes ----------
def barn():
    m=Mesh("farm_barn")
    # stone base + timber walls (muted rust-red boards, vertical striping)
    m.box(0,0.25,0,5.2,0.5,4.2,PAL['stone'])
    for i in range(10):
        x=-2.34+i*0.52
        m.box(x,1.85,-2.02,0.5,2.7,0.12,PAL['barn'] if i%2 else PAL['barn_d'])
        m.box(x,1.85,2.02,0.5,2.7,0.12,PAL['barn_d'] if i%2 else PAL['barn'])
    for i in range(8):
        z=-1.82+i*0.52
        m.box(-2.52,1.85,z,0.12,2.7,0.5,PAL['barn'] if i%2 else PAL['barn_d'])
        m.box(2.52,1.85,z,0.12,2.7,0.5,PAL['barn_d'] if i%2 else PAL['barn'])
    # gable ends (front/back triangles of boards)
    for zz in (-2.02,2.02):
        for i in range(7):
            x=-1.56+i*0.52; h=1.9*(1-abs(x)/2.6)
            m.box(x,3.2+h/2,zz,0.5,h,0.12,PAL['barn'] if i%2 else PAL['barn_d'])
    # gambrel-ish roof: two slopes each side, segmented shingle rows
    for s in (-1,1):
        for row in range(4):  # lower steep slope
            t=row/4; x=s*(2.95-0.85*t); y=3.15+1.05*t
            m.box(x,y,0,0.62,0.14,4.7,PAL['roof'] if row%2 else PAL['roof_l'])
        for row in range(3):  # upper shallow slope
            t=row/3; x=s*(2.0-1.55*t); y=4.28+0.62*t
            m.box(x,y,0,0.78,0.14,4.7,PAL['roof_l'] if row%2 else PAL['roof'])
    m.box(0,4.98,0,0.5,0.16,4.75,PAL['wood_d'])  # ridge
    # big double doors front with X braces + cream trim
    for s in (-1,1):
        m.box(s*0.78,1.55,-2.12,1.5,2.5,0.1,PAL['wood_d'])
        for k in range(4): m.box(s*0.78,0.62+k*0.62,-2.18,1.44,0.1,0.05,PAL['cream2'])
        m.box(s*0.78,1.55,-2.18,0.12,2.5,0.05,PAL['cream2'])
        m.tube((s*0.12,0.45,-2.2),(s*1.44,2.65,-2.2),0.05,PAL['cream2'],n=5)
        m.tube((s*0.12,2.65,-2.2),(s*1.44,0.45,-2.2),0.05,PAL['cream2'],n=5)
    m.box(0,2.95,-2.14,3.3,0.18,0.08,PAL['cream2'])
    # hay loft door + pulley beam
    m.box(0,3.85,-2.14,1.0,1.1,0.1,PAL['wood'])
    m.box(0,3.85,-2.2,1.06,0.1,0.05,PAL['cream2']); m.box(0,3.85,-2.2,0.1,1.16,0.05,PAL['cream2'])
    m.box(0,4.55,-2.55,0.14,0.14,1.0,PAL['wood_d'])
    m.tube((0,4.5,-3.0),(0,3.9,-3.0),0.02,PAL['rope'],n=4); m.octa(0,3.85,-3.0,0.07,PAL['iron'])
    # lit windows sides/front, weathervane
    for (x,y,z) in [(-1.9,2.3,-2.1),(1.9,2.3,-2.1),(-2.6,2.2,-0.9),(-2.6,2.2,0.9),(2.6,2.2,0)]:
        m.box(x,y,z,0.55,0.7,0.1,PAL['lamp']); m.box(x,y,z,0.62,0.09,0.12,PAL['cream2'])
        m.box(x,y,z,0.09,0.76,0.12,PAL['cream2'])
    m.tube((0,5.05,0),(0,5.75,0),0.03,PAL['iron'],n=5)
    m.quad((0,5.75,0),(0.55,5.62,0),(0.55,5.5,0),(0,5.55,0),PAL['rust'])
    m.octa(0,5.82,0,0.06,PAL['iron'])
    # lean-to side shelter with hay
    for x in (3.9,): 
        for z in (-1.6,1.6): m.frustum(x,z,0,2.0,0.08,0.07,7,PAL['wood_d'])
    m.box(3.25,2.25,0,1.9,0.12,3.9,PAL['roof_l'])
    m.blob(3.3,0.45,0.6,0.8,0.45,0.9,PAL['straw'],n=8,rings=3,seed=301)
    m.blob(3.2,0.35,-0.9,0.65,0.35,0.7,PAL['wheat'],n=7,rings=3,seed=302)
    return m

def silo():
    m=Mesh("farm_silo")
    for i,(y0,y1) in enumerate([(0,1.6),(1.6,3.2),(3.2,4.8)]):
        m.frustum(0,0,y0,y1,0.95,0.92,12,PAL['rock3'] if i%2 else PAL['rock1'])
        m.frustum(0,0,y1-0.09,y1+0.03,0.97,0.97,12,PAL['iron'])
    m.frustum(0,0,4.8,5.9,0.95,0.08,12,PAL['rust'])
    m.octa(0,5.98,0,0.09,PAL['iron'])
    m.box(0,0.85,-0.94,0.55,1.7,0.12,PAL['wood_d'])
    for y in (2.3,3.9): m.box(0,y,-0.93,0.34,0.44,0.1,PAL['lamp'])
    m.tube((0.7,0.2,-0.65),(0.7,4.6,-0.65),0.09,PAL['iron'],n=6)  # auger pipe
    return m

def fence_run():
    m=Mesh("farm_fence_run"); r=random.Random(311)
    for i,x in enumerate((-1.8,-0.9,0,0.9,1.8)):
        h=1.05+r.uniform(-0.05,0.07)
        m.box(x,h/2,0,0.13,h,0.13,PAL['wood_d'],rot=r.uniform(-0.03,0.03))
        m.frustum(x,0,h,h+0.14,0.1,0.01,4,PAL['wood'],phase=math.pi/4)
    for y in (0.38,0.78):
        for i in range(4):
            x=-1.35+i*0.9
            m.box(x,y+0.02*((i%3)-1),0.09,0.98,0.11,0.05,PAL['plank'] if i%2 else PAL['wood_l'])
    return m

def fence_gate():
    m=Mesh("farm_fence_gate")
    for x in (-1.35,1.35):
        m.box(x,0.65,0,0.2,1.3,0.2,PAL['wood_d'])
        m.frustum(x,0,1.3,1.48,0.16,0.01,4,PAL['wood'],phase=math.pi/4)
        m.octa(x,1.52,0,0.05,PAL['iron'])
    # slightly ajar gate panel
    for i in range(5):
        x=-1.05+i*0.42
        m.box(x,0.62,0.12+0.1*i,0.34,1.05,0.06,PAL['wood_l'] if i%2 else PAL['plank'],rot=0.12)
    m.tube((-1.2,0.25,0.1),(0.85,1.05,0.55),0.045,PAL['wood_d'],n=5)
    m.octa(0.95,0.78,0.58,0.06,PAL['iron'])  # latch
    m.box(0,1.62,0,2.9,0.14,0.16,PAL['wood_d'])  # top beam
    m.box(0,1.42,-0.12,0.9,0.34,0.05,PAL['cream2'])  # sign board
    return m

def wheat_patch():
    m=Mesh("farm_wheat_patch"); m.disc(0,0,1.25,0.95,0.012,PAL['soil_d'],PAL['soil'],321,n=12)
    r=random.Random(322)
    for i in range(30):
        a=r.uniform(0,6.28); d=math.sqrt(r.random())*1.0
        x,z=math.cos(a)*d*0.85,math.sin(a)*d*0.64; h=r.uniform(0.62,0.88)
        m.blade(x,z,h,0.035,shade(PAL['wheat'],0.88) if i%3 else PAL['wheat'],lean=0.22,ang=a)
        m.blob(x+math.cos(a)*0.22*h,h*0.97,z+math.sin(a)*0.22*h,0.045,0.11,0.045,
               PAL['wheat_l'],n=5,rings=3,jitter=0.15,seed=330+i)  # grain head
    return m

def veg_rows():
    m=Mesh("farm_veg_rows")
    for row in range(3):
        z=-0.85+row*0.85
        m.blob(0,0.02,z,1.35,0.16,0.3,PAL['soil'],n=9,rings=3,jitter=0.08,seed=341+row)  # soil ridge
        for i in range(6):
            x=-1.1+i*0.44
            m.blob(x,0.3,z,0.21,0.17,0.21,PAL['veg'] if (i+row)%2 else PAL['veg_l'],
                   n=7,rings=3,jitter=0.14,seed=350+row*6+i)
            m.blob(x,0.44,z,0.12,0.09,0.12,PAL['veg_l'],n=6,rings=2,seed=370+row*6+i)
    return m

def pumpkin_patch():
    m=Mesh("farm_pumpkin_patch"); m.disc(0,0,1.2,0.9,0.012,PAL['soil'],PAL['soil_d'],381,n=12)
    r=random.Random(382)
    for i in range(14):  # sprawling leaves
        a=r.uniform(0,6.28); d=r.uniform(0.2,0.95)
        m.blob(math.cos(a)*d,0.1,math.sin(a)*d*0.72,0.3,0.09,0.26,
               PAL['veg'] if i%2 else PAL['veg_l'],n=7,rings=2,jitter=0.18,seed=383+i)
    for (x,z,s) in [(-0.55,0.25,0.34),(0.15,-0.35,0.42),(0.7,0.3,0.3),(-0.1,0.45,0.26),(0.55,-0.15,0.22)]:
        m.blob(x,s*0.72,z,s,s*0.78,s,PAL['pumpkin'],n=9,rings=4,jitter=0.04,seed=int(x*100)+400)
        m.frustum(x,z,s*1.42,s*1.62,0.045,0.03,6,PAL['veg'],leanx=0.05)
    return m

def scarecrow():
    m=Mesh("farm_scarecrow")
    m.frustum(0,0,0,2.0,0.055,0.045,7,PAL['wood_d'])
    m.tube((-0.85,1.55,0),(0.85,1.62,0),0.04,PAL['wood_d'],n=6)
    m.blob(0,1.28,0,0.34,0.48,0.24,PAL['awn_a'],n=8,rings=4,jitter=0.08,seed=411)  # shirt body
    for s in (-1,1):  # sleeves + straw hands
        m.tube((s*0.28,1.5,0),(s*0.82,1.58,0),0.11,PAL['awn_a'],n=7)
        for k in range(4):
            m.blade(s*0.85,0.03*(k-1.5),0.3,0.03,PAL['straw'],lean=0.7,ang=0 if s>0 else math.pi,y0=1.42)
    m.blob(0,1.86,0,0.21,0.22,0.2,PAL['sack'],n=8,rings=3,jitter=0.05,seed=412)  # head
    m.octa(-0.08,1.9,-0.19,0.025,PAL['iron']); m.octa(0.08,1.9,-0.19,0.025,PAL['iron'])
    m.frustum(0,0,2.02,2.1,0.42,0.4,10,PAL['straw'])  # hat brim
    m.frustum(0,0,2.08,2.42,0.24,0.15,9,PAL['wheat'])
    m.frustum(0,0,0.45,0.95,0.3,0.38,8,PAL['hull_teal'])  # trousers skirt
    for k in range(6): m.blade(-0.2+k*0.08,0,0.34,0.03,PAL['straw'],lean=0.5,ang=k,y0=0.3)
    m.blob(0.5,1.72,0,0.09,0.08,0.14,PAL['iron'],n=6,rings=2,seed=413)  # crow
    m.frustum(0.5,-0.16,1.68,1.73,0.025,0.004,5,PAL['beak'],squash=2.4)
    return m

def hay_bale():
    m=Mesh("farm_hay_bale")
    # round bale lying on side, spiral-ish banding
    for i in range(5):
        x=-0.48+i*0.24
        m.frustum(0,0,0,1.0,0.52,0.52,11,PAL['straw'] if i%2 else PAL['wheat'])
        break
    # rebuild properly: rotate frustum axis to X via tube segments
    m=Mesh("farm_hay_bale")
    for i in range(6):
        x0=-0.6+i*0.2
        m.tube((x0,0.55,0),(x0+0.2,0.55,0),0.55,PAL['straw'] if i%2 else PAL['wheat'],n=11)
    for x in (-0.35,0.05,0.45):
        prev=None
        for i in range(13):
            a=2*math.pi*i/12; p=(x,0.55+0.56*math.cos(a),0.56*math.sin(a))
            if prev: m.tube(prev,p,0.018,PAL['rope'],n=4)
            prev=p
    m.blob(0.75,0.12,0.4,0.35,0.14,0.3,PAL['straw'],n=7,rings=2,seed=421)  # loose hay
    return m

def hay_stack():
    m=Mesh("farm_hay_stack")
    m.frustum(0,0,0,0.7,1.05,0.85,10,PAL['wheat'])
    m.frustum(0,0,0.7,1.5,0.85,0.5,10,PAL['straw'])
    m.frustum(0,0,1.5,2.25,0.5,0.06,10,PAL['wheat_l'])
    m.tube((0,2.2,0),(0.15,2.6,0),0.035,PAL['wood_d'],n=5)
    for i in range(8):
        a=i*0.79; m.blade(math.cos(a)*0.9,math.sin(a)*0.9,0.5,0.04,PAL['straw'],lean=0.6,ang=a)
    return m

def well():
    m=Mesh("farm_well")
    for ring,(y0,y1) in enumerate([(0,0.42),(0.42,0.82)]):
        for i in range(9):
            a=2*math.pi*i/9+(0.35 if ring else 0)
            m.box(0.62*math.cos(a),y0+0.21,0.62*math.sin(a),0.46,0.42,0.24,
                  PAL['stone'] if (i+ring)%2 else PAL['rock2'],rot=-a)
    m.frustum(0,0,0.78,0.9,0.68,0.66,11,PAL['rock3'])  # rim
    m.frustum(0,0,0.55,0.8,0.5,0.5,11,PAL['water2'])   # water inside
    for s in (-1,1): m.frustum(s*0.78,0,0,2.05,0.075,0.065,7,PAL['wood_d'])
    m.tube((-0.78,1.78,0),(0.78,1.78,0),0.07,PAL['wood'],n=7)  # roller
    m.tube((0,1.78,0),(0,1.05,0),0.018,PAL['rope'],n=4)
    m.frustum(0,0,0.72,1.05,0.17,0.14,8,PAL['wood'])  # bucket
    m.frustum(0,0,0.98,1.04,0.15,0.15,8,PAL['water2'])
    for s in (-1,1):  # little shingle roof
        for row in range(3):
            m.box(s*(0.62-row*0.3),2.12+row*0.2,0,0.5,0.09,1.7,
                  PAL['roof'] if row%2 else PAL['roof_l'])
    m.box(0,2.62,0,0.3,0.12,1.75,PAL['wood_d'])
    m.box(0.95,0.28,0.5,0.6,0.56,0.6,PAL['wood_l'],rot=0.4)  # crate beside
    return m

def cart():
    m=Mesh("farm_cart")
    m.box(0,0.95,0,1.7,0.12,2.5,PAL['plank'])
    for s in (-1,1):
        for i in range(4): m.box(s*0.82,1.2,-1.05+i*0.7,0.08,0.5,0.12,PAL['wood'])
        m.box(s*0.82,1.42,0,0.08,0.1,2.4,PAL['wood_l'])
        m.box(s*0.82,1.12,0,0.06,0.09,2.4,PAL['wood'])
    for zz in (-1.22,1.22):
        m.box(0,1.2,zz,1.7,0.5,0.08,PAL['wood'])
    for s in (-1,1):  # big spoked wheels
        cx,cy,cz=s*0.95,0.72,0.15
        prev=None
        for i in range(13):
            a=2*math.pi*i/12; p=(cx,cy+0.72*math.cos(a),cz+0.72*math.sin(a))
            if prev: m.tube(prev,p,0.055,PAL['wood_d'],n=5)
            prev=p
        for i in range(6):
            a=math.pi*i/3
            m.tube((cx,cy,cz),(cx,cy+0.68*math.cos(a),cz+0.68*math.sin(a)),0.035,PAL['wood'],n=4)
        m.frustum(cx,cz,cy-0.1,cy+0.1,0.14,0.14,8,PAL['iron'])
    m.tube((-0.95,0.72,0.15),(0.95,0.72,0.15),0.06,PAL['wood_d'],n=6)
    for s in (-1,1):  # shafts forward + support legs
        m.tube((s*0.55,0.95,-1.2),(s*0.55,0.55,-2.5),0.045,PAL['wood'],n=6)
        m.tube((s*0.6,0.9,1.05),(s*0.6,0.02,1.25),0.045,PAL['wood_d'],n=5)
    # load: hay + pumpkins + sacks
    m.blob(0,1.45,0.45,0.72,0.42,0.85,PAL['straw'],n=8,rings=3,jitter=0.12,seed=431)
    for (x,z) in [(-0.4,-0.75),(0.25,-0.85),(0.55,-0.4)]:
        m.blob(x,1.25,z,0.26,0.21,0.26,PAL['pumpkin'],n=8,rings=3,seed=int(x*90)+440)
    m.blob(-0.45,1.2,-0.25,0.3,0.28,0.3,PAL['sack'],n=7,rings=3,seed=445)
    return m

def trough():
    m=Mesh("farm_trough")
    m.box(0,0.32,0,1.9,0.1,0.62,PAL['wood_d'])
    for s in (-1,1):
        m.box(0,0.5,s*0.3,1.9,0.42,0.08,PAL['wood'])
        m.box(s*0.92,0.5,0,0.08,0.42,0.62,PAL['wood'])
        m.box(s*0.75,0.16,0.22,0.12,0.34,0.12,PAL['wood_d'])
        m.box(s*0.75,0.16,-0.22,0.12,0.34,0.12,PAL['wood_d'])
    m.box(0,0.66,0,1.78,0.05,0.5,PAL['water2'])
    for i,x in enumerate((-0.6,0.1,0.65)):
        m.blob(x,0.7,0.05*((i%2)*2-1),0.28,0.03,0.12,PAL['water_l'],n=7,rings=2,seed=451+i)
    return m

def coop():
    m=Mesh("farm_chicken_coop")
    for sx,sz in ((-0.8,-0.55),(0.8,-0.55),(-0.8,0.55),(0.8,0.55)):
        m.frustum(sx,sz,0,0.55,0.06,0.05,6,PAL['wood_d'])
    for i in range(5): m.box(-0.8+i*0.4,1.05,-0.62,0.38,1.0,0.09,PAL['wood_l'] if i%2 else PAL['plank'])
    for i in range(5): m.box(-0.8+i*0.4,1.05,0.62,0.38,1.0,0.09,PAL['plank'] if i%2 else PAL['wood_l'])
    for s in (-1,1):
        for i in range(3): m.box(s*0.97,1.05,-0.4+i*0.4,0.09,1.0,0.38,PAL['wood'])
    for s in (-1,1):
        for row in range(3): m.box(s*(0.85-row*0.34),1.68+row*0.22,0,0.55,0.09,1.65,
                                    PAL['roof'] if row%2 else PAL['roof_l'])
    m.box(0,2.3,0,0.32,0.12,1.7,PAL['wood_d'])
    m.box(-0.45,1.0,-0.68,0.55,0.7,0.06,PAL['wood_d'])  # door
    m.box(0.5,1.25,-0.68,0.45,0.4,0.06,PAL['lamp'])     # window
    for i in range(5): m.box(0,0.12+i*0.11,-0.85-i*0.22,0.5,0.05,0.24,PAL['plank'])  # ramp
    m.blob(0.9,0.15,0.7,0.4,0.18,0.35,PAL['straw'],n=7,rings=2,seed=461)  # nesting straw
    return m

def chicken(name,seed,body):
    m=Mesh(name)
    m.blob(0,0.3,0.05,0.17,0.16,0.24,body,n=8,rings=3,jitter=0.05,seed=seed)
    m.blob(0,0.52,-0.2,0.1,0.1,0.1,body,n=7,rings=3,seed=seed+1)
    m.octa(0,0.64,-0.2,0.055,PAL['comb'],ry=0.07)
    m.frustum(0,-0.32,0.47,0.53,0.035,0.005,5,PAL['beak'],squash=2.2)
    m.box(0,0.44,0.34,0.2,0.3,0.05,shade(body,0.88),rot=0.0)  # tail up
    for s in (-1,1):
        m.blob(s*0.16,0.32,0.05,0.05,0.12,0.18,shade(body,0.9),n=6,rings=2,seed=seed+2)
        m.tube((s*0.06,0.16,0),(s*0.06,0.01,0),0.014,PAL['beak'],n=4)
        m.octa(s*0.085,0.55,-0.26,0.018,PAL['iron'])
    return m

def cow():
    m=Mesh("farm_cow")
    m.blob(0,1.05,0.1,0.52,0.5,0.95,PAL['cow'],n=9,rings=4,jitter=0.04,seed=471)
    for (x,y,z,s) in [(-0.42,1.25,-0.3,0.3),(0.45,0.95,0.45,0.34),(-0.4,0.9,0.6,0.26),(0.3,1.4,-0.55,0.24)]:
        m.blob(x,y,z,s*0.5,s,s,PAL['cow_patch'],n=7,rings=3,jitter=0.15,seed=int(x*100)+480)
    m.blob(0,1.32,-1.05,0.3,0.32,0.34,PAL['cow'],n=8,rings=3,seed=485)  # head
    m.blob(0,1.14,-1.38,0.24,0.18,0.16,PAL['pig'],n=7,rings=3,seed=486)  # muzzle
    for s in (-1,1):
        m.blob(s*0.38,1.45,-0.95,0.16,0.07,0.1,PAL['cow_patch'],n=6,rings=2,seed=487)  # ears
        m.tube((s*0.2,1.58,-1.0),(s*0.42,1.72,-1.05),0.035,PAL['cream2'],n=5)  # horns
        m.octa(s*0.2,1.38,-1.3,0.035,PAL['iron'])
        m.octa(s*0.1,1.12,-1.52,0.03,PAL['iron'])
        for zz in (-0.55,0.72):
            m.frustum(s*0.34,zz,0.08,0.85,0.11,0.14,7,PAL['cow'])
            m.frustum(s*0.34,zz,0,0.1,0.12,0.11,7,PAL['iron'])
    m.blob(0,0.62,0.78,0.26,0.22,0.3,PAL['pig'],n=7,rings=3,seed=488)  # udder
    m.tube((0,1.35,1.02),(0.08,0.55,1.18),0.04,PAL['cow'],n=5)  # tail
    m.blob(0.08,0.45,1.2,0.09,0.16,0.09,PAL['cow_patch'],n=6,rings=2,seed=489)
    m.frustum(0,-0.82,1.28,1.5,0.3,0.3,8,PAL['rust'])  # collar band-ish (neck)
    return m

def pig():
    m=Mesh("farm_pig")
    m.blob(0,0.55,0.05,0.42,0.4,0.68,PAL['pig'],n=9,rings=4,jitter=0.04,seed=491)
    m.blob(0,0.62,-0.72,0.3,0.28,0.28,PAL['pig'],n=8,rings=3,seed=492)
    m.frustum(0,-1.0,0.5,0.74,0.16,0.15,8,shade(PAL['pig'],1.06),squash=0.55)  # snout
    for s in (-1,1):
        m.tri((s*0.18,0.88,-0.62),(s*0.34,1.05,-0.5),(s*0.3,0.82,-0.42),shade(PAL['pig'],0.92))
        m.tri((s*0.3,0.82,-0.42),(s*0.34,1.05,-0.5),(s*0.18,0.88,-0.62),shade(PAL['pig'],0.85))
        m.octa(s*0.18,0.7,-0.95,0.03,PAL['iron'])
        for zz in (-0.42,0.5):
            m.frustum(s*0.26,zz,0.05,0.42,0.09,0.11,7,PAL['pig'])
            m.frustum(s*0.26,zz,0,0.07,0.1,0.09,7,shade(PAL['pig'],0.85))
    prev=None  # curly tail
    for i in range(9):
        a=i*0.9; p=(0.09*math.cos(a),0.78+0.05*i,0.72+0.09*math.sin(a))
        if prev: m.tube(prev,p,0.025,PAL['pig'],n=4)
        prev=p
    m.disc(0,0.1,0.95,0.8,0.012,PAL['soil_d'],PAL['soil'],495,n=10)  # mud patch
    return m

def orchard_tree():
    m=Mesh("farm_orchard_tree"); r=random.Random(501)
    m.frustum(0,0,0,1.5,0.2,0.13,8,PAL['trunk'],leanx=0.12)
    for (x,y,z) in [(-0.75,2.1,0.2),(0.8,2.25,-0.15),(0.1,2.5,0.45)]:
        m.tube((0.1,1.4,0),(x,y,z),0.07,PAL['trunk'],n=6)
    for (x,y,z,rx,seed) in [(0,2.75,0,1.25,502),(-0.85,2.4,0.25,0.85,503),(0.9,2.55,-0.2,0.9,504),(0.15,3.35,0.1,0.85,505)]:
        m.blob(x,y,z,rx,rx*0.72,rx*0.85,PAL['leaf'] if seed%2 else PAL['veg'],n=8,rings=3,jitter=0.15,seed=seed)
    for i in range(16):  # apples
        a=r.uniform(0,6.28); y=r.uniform(2.0,3.3); d=r.uniform(0.7,1.25)
        m.octa(math.cos(a)*d,y,math.sin(a)*d*0.8,0.075,PAL['apple'],ry=0.085)
    m.frustum(0.95,0.75,0,0.55,0.3,0.24,8,PAL['wood'])  # harvest basket
    for i in range(5): m.octa(0.8+0.14*(i%3),0.6,0.65+0.14*(i//3),0.08,PAL['apple'])
    return m

def crates_sacks():
    m=Mesh("farm_crates_sacks")
    for (x,y,z,s,rot) in [(-0.45,0.3,0,0.62,0.12),(0.38,0.27,0.18,0.55,-0.2),(-0.05,0.86,-0.02,0.54,0.4)]:
        m.box(x,y,z,s,s,s,PAL['wood_l'],rot=rot)
        m.box(x,y+s*0.51,z,s*1.02,0.05,s*0.22,PAL['wood_d'],rot=rot)
        m.box(x,y,z,s*1.02,s*0.2,s*1.02,PAL['wood'],rot=rot)
    for (x,z,seed) in [(0.85,-0.35,511),(0.7,0.45,512),(-0.95,0.5,513)]:
        m.blob(x,0.34,z,0.34,0.36,0.3,PAL['sack'],n=8,rings=3,jitter=0.08,seed=seed)
        m.frustum(x,z,0.66,0.8,0.13,0.08,7,PAL['rope'])
    m.blob(-0.05,1.32,-0.02,0.3,0.2,0.3,PAL['pumpkin'],n=8,rings=3,seed=514)
    return m

def beehive():
    m=Mesh("farm_beehive")
    m.box(0,0.12,0,0.85,0.24,0.85,PAL['wood_d'])
    for i in range(3):
        m.box(0,0.45+i*0.34,0,0.72,0.32,0.72,PAL['cream2'] if i%2 else PAL['wheat_l'])
        m.box(0,0.45+i*0.34,-0.38,0.3,0.07,0.05,PAL['iron'])
    m.frustum(0,0,1.42,1.85,0.62,0.05,4,PAL['roof'],phase=math.pi/4)
    for i in range(6):  # bees
        a=i*1.05; m.octa(math.cos(a)*0.65,1.15+0.18*math.sin(i*2.2),math.sin(a)*0.65,0.035,PAL['wheat_l'],ry=0.03)
    return m

def soil_patch():
    m=Mesh("farm_soil_patch"); m.disc(0,0,1.3,1.0,0.012,PAL['soil_d'],PAL['soil'],521,n=12)
    r=random.Random(522)
    for i in range(12):
        a=r.uniform(0,6.28); d=r.uniform(0.15,1.0)
        m.octa(math.cos(a)*d,0.05,math.sin(a)*d*0.72,r.uniform(0.06,0.13),
               [PAL['soil'],PAL['stone'],PAL['soil_d']][i%3],ry=0.05)
    for i in range(7): m.blade(r.uniform(-0.9,0.9),r.uniform(-0.6,0.6),0.32,0.04,PAL['veg_l'],lean=0.4,ang=i)
    return m

def grass_patch():
    m=Mesh("farm_grass_patch"); m.disc(0,0,1.15,0.85,0.012,PAL['ground_d'],PAL['ground'],531,n=11)
    r=random.Random(532)
    for i in range(22):
        a=r.uniform(0,6.28); d=math.sqrt(r.random())*0.9
        m.blade(math.cos(a)*d,math.sin(a)*d*0.72,r.uniform(0.3,0.55),0.045,
                [PAL['grass'],PAL['grass_d'],PAL['dry']][i%3],lean=0.45,ang=a)
    for i in range(6):
        a=r.uniform(0,6.28)
        m.octa(math.cos(a)*0.6,0.3,math.sin(a)*0.45,0.055,
               [PAL['cream'],PAL['awn_a'],PAL['wheat_l']][i%3],ry=0.04)
    return m

ALL=[barn(),silo(),fence_run(),fence_gate(),wheat_patch(),veg_rows(),pumpkin_patch(),
     scarecrow(),hay_bale(),hay_stack(),well(),cart(),trough(),coop(),
     chicken("farm_chicken_white",541,PAL['chicken']),chicken("farm_chicken_brown",551,PAL['awn_a']),
     cow(),pig(),orchard_tree(),crates_sacks(),beehive(),soil_patch(),grass_patch()]
for _m in ALL:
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
    gltf={"asset":{"version":"2.0","generator":"m2_farm1.py (Python, candidate)"},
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


# ---------- scene: barn back-left, wheat left, veg right, pasture front, curved lane ----------
def lane_x(z): return 0.9*math.sin(z*0.32+0.4)-0.4
def build_ground():
    g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(0.7),math.sin(0.7)
    def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
    step=0.34; v=-16.5
    while v<7.5:
        u=-14.5
        while u<14.5:
            cx,_,cz=W(u+step/2,v+step/2)
            vv=0.5+0.5*math.sin(cx*0.55+cz*0.8)*math.sin(cz*0.6-cx*0.3)
            # zones by smooth boundaries
            wheat_edge=-2.6+0.8*math.sin(cz*0.5)
            veg_edge=2.8+0.7*math.sin(cz*0.45+1.0)
            if cz<-0.5 and cx<wheat_edge:      # wheat field back-left
                row=0.5+0.5*math.sin((cx+cz*0.35)*4.2)
                base=shade(PAL['wheat'],0.94+0.09*row) if row>0.3 else shade(PAL['wheat'],0.8)
            elif cz<-0.5 and cx>veg_edge:      # veg field back-right
                row=0.5+0.5*math.sin((cz-cx*0.3)*3.6)
                base=shade(PAL['veg'],0.94+0.12*vv) if row>0.5 else shade(PAL['soil'],1.05+0.06*vv)
            elif cz<-3.4:                      # far meadow strip
                base=shade(PAL['ground'],0.94+0.1*vv)
            else:                              # pasture foreground
                base=shade(PAL['ground'],0.95+0.1*vv)
                if vv>0.86: base=shade(PAL['dry'],0.95)
                if vv<0.1: base=shade(PAL['ground_d'],1.1)
            if abs(cx-lane_x(cz))<0.85:        # curved dirt lane
                base=shade(PAL['dirt'],1.04+0.08*vv)
                if abs(cx-lane_x(cz))<0.18: base=shade(PAL['dirt'],1.14)
            col=shade(base,0.99+0.02*r.random())
            g.quad(W(u,v),W(u,v+step),W(u+step,v+step),W(u+step,v),col)
            u+=step
        v+=step
    return g

P=[]
def add(name,x,z,sc=1.0,rot=0.0,y=0.0): P.append((name,x,z,sc,rot,y))
# barn + silo back centre-left, orchard back-right
add("farm_barn",-3.4,-4.7,0.85,2.29)
add("farm_silo",0.75,-5.3,0.88,0.3)
add("farm_orchard_tree",4.6,-5.0,1.0,0.5)
add("farm_orchard_tree",7.3,-4.2,0.92,2.2)
add("farm_orchard_tree",-7.6,-4.6,0.95,1.3)
add("farm_beehive",6.1,-3.2,0.95,0.4)
# wheat field left: patches + scarecrow + hay
for x,z,sc,rot in [(-6.8,-2.2,1.05,0.3),(-4.9,-1.6,1.0,1.4),(-7.9,-0.6,1.1,2.2),
                   (-5.6,0.1,0.95,0.8),(-8.8,-3.0,1.0,1.9),(-3.9,-2.9,0.95,2.7)]:
    add("farm_wheat_patch",x,z,sc,rot)
add("farm_scarecrow",-6.1,-1.35,1.0,0.35)
add("farm_hay_bale",-4.3,0.75,1.0,0.7)
add("farm_hay_stack",-8.3,1.15,0.95,0.2)
# veg/pumpkin right
for x,z,sc,rot in [(5.2,-1.9,1.15,0.15),(7.4,-1.5,1.1,1.2),(6.3,-0.35,1.2,2.4),(8.6,-2.7,1.05,0.6)]:
    add("farm_veg_rows",x,z,sc,rot)
for x,z,sc,rot in [(4.4,-0.5,1.1,0.9),(7.9,0.35,1.15,2.0)]:
    add("farm_pumpkin_patch",x,z,sc,rot)
add("farm_soil_patch",5.6,0.85,1.15,0.4)
# fences: pasture front + field edges, gate on lane
for x in (-8.6,-5.0,-1.4,2.2,5.8,8.9):
    add("farm_fence_run",x,2.55+0.25*math.sin(x*0.6),1.0,0.06*math.sin(x))
add("farm_fence_gate",lane_x(2.7),2.75,1.0,0.05)
for z in (-2.6,-0.7,1.2):
    add("farm_fence_run",-2.75+0.3*math.sin(z),z,0.95,1.45)
    add("farm_fence_run",3.05+0.3*math.cos(z),z,0.95,1.6)
# yard centre: well, cart, crates, trough, coop
add("farm_well",1.55,0.55,0.95,0.3)
add("farm_cart",-1.75,1.15,0.95,0.55)
add("farm_crates_sacks",0.15,-1.15,1.0,0.4)
add("farm_crates_sacks",-5.9,-3.9,0.9,-0.3)
add("farm_trough",3.6,1.5,1.0,-0.25)
add("farm_chicken_coop",-3.3,2.9,0.95,0.35)
add("farm_hay_bale",2.7,-2.5,0.92,2.1)
# animals pasture/yard
add("farm_cow",5.1,2.15,0.95,-0.7)
add("farm_cow",-6.9,3.3,0.88,0.9)
add("farm_pig",3.15,2.95,0.95,0.6)
add("farm_pig",4.15,3.35,0.8,-1.2)
for name,x,z,rot in [("farm_chicken_white",-2.3,3.5,0.8),("farm_chicken_brown",-1.6,3.15,-0.6),
                     ("farm_chicken_white",-4.2,3.6,2.2),("farm_chicken_brown",0.7,1.7,1.4),
                     ("farm_chicken_white",1.25,2.15,-1.9)]:
    add(name,x,z,0.95,rot)
# grass tufts foreground/edges
for x,z,sc,rot in [(-8.9,3.9,1.35,0.4),(-5.2,4.3,1.3,1.5),(6.9,4.15,1.35,2.3),(9.0,3.6,1.3,0.9),
                   (-9.2,0.4,1.25,1.8),(9.3,-0.5,1.25,0.2),(0.4,4.5,1.25,2.8),(-1.9,-3.6,1.15,1.1)]:
    add("farm_grass_patch",x,z,sc,rot)

FLAT={"farm_wheat_patch","farm_veg_rows","farm_pumpkin_patch","farm_soil_patch","farm_grass_patch"}
def render(W=480,H=270,night=False,scale=17.2,items=None,ground=True,backdrop=True):
    img=Image.new("RGB",(W,H),(34,44,62) if night else (172,190,178))
    dr=ImageDraw.Draw(img,"RGBA")
    cy,sy=math.cos(0.7),math.sin(0.7); pitch=0.62
    def proj(p):
        x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
        return (W/2+xr*scale, H*0.80-(y*math.cos(pitch)-zr*math.sin(pitch))*scale, zr)
    if backdrop:
        sky=[(150,176,172),(160,184,180),(170,190,186)] if not night else [(24,34,54),(28,40,60),(32,46,66)]
        for i,c in enumerate(sky): dr.rectangle([0,i*20,W,(i+1)*20],fill=c)
        hill=(104,118,78) if not night else (30,44,48)
        dr.polygon([(0,62),(80,40),(170,54),(260,64),(0,82)],fill=hill)
        dr.polygon([(W,58),(W-90,38),(W-180,50),(W-260,62),(W,80)],fill=hill)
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
            if name in FLAT: continue
            mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*0.5*sc
            px,py,_=proj((x+rad*0.35,0.02,z+rad*0.22))
            rx,ry=rad*scale*1.05,rad*scale*0.42
            dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(38,46,22,58 if not night else 42))
    tris=[]
    for name,x,z,sc,rot,y in (items if items is not None else P):
        draw_mesh(by[name],x,z,sc,rot,y,tris)
    for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
    if night:
        for x,z,h in [(-3.6,-7.1,2.3),(0.4,-6.5,3.7),(1.55,0.55,1.6),(-3.3,2.25,1.25)]:
            px,py,_=proj((x,h,z))
            for rr,a in [(38,16),(22,26),(10,46)]:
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
sheet=Image.new("RGB",(1344,720),(198,204,188)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
    mn,mx=m.bounds(); h=max(mx[1],0.25)
    sc=min(160/max(mx[0]-mn[0],mx[2]-mn[2],0.3),118/h)
    tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,0.5,0)],ground=False,backdrop=False)
    x0,y0=(i%7)*192,(i//7)*180
    sheet.paste(tile,(x0,y0))
    dr.text((x0+6,y0+160),f"{i+1} {m.name[5:]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
COLL={"farm_barn":("box",None),"farm_silo":("cylinder",0.95),"farm_fence_run":("box_thin",None),
 "farm_fence_gate":("box_thin_gate_openable",None),"farm_scarecrow":("cylinder",0.18),
 "farm_hay_bale":("cylinder",0.6),"farm_hay_stack":("cylinder",1.0),"farm_well":("cylinder",0.72),
 "farm_cart":("box",None),"farm_trough":("box",None),"farm_chicken_coop":("box",None),
 "farm_cow":("capsule",0.55),"farm_pig":("capsule",0.45),"farm_orchard_tree":("cylinder",0.22),
 "farm_crates_sacks":("box",None),"farm_beehive":("box",None)}
anchors={}
for s in stats:
    ct,rad=COLL.get(s["name"],("none_walkthrough",None))
    anchors[s["name"]]={"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
      "collision":{"type":ct,"radius_m":rad,"height_m":s["size_m"][1]},
      "anchors":{"door":[0,1.55,-2.2],"hayloft":[0,3.85,-2.2],"window_light":[-1.9,2.3,-2.15]} if s["name"]=="farm_barn" else
                {"bucket":[0,0.9,0],"roller":[0,1.78,0]} if s["name"]=="farm_well" else
                {"gate_hinge":[-1.35,0.7,0],"sign":[0,1.42,-0.15]} if s["name"]=="farm_fence_gate" else
                {"head":[0,1.32,-1.05]} if s["name"]=="farm_cow" else {},
      "lod1":"halve blob rings/segments; drop wheat blades/bees/apples/chicken detail; fence rails merge",
      "y_sort":"base origin y=0"}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":x,"z":round(z,3),"y":y,"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot,y in P],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"total tris",sum(s['tris'] for s in stats))
