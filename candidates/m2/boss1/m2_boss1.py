#!/usr/bin/env python3
"""M2 boss1: boss arena biome, low-poly Robert-K direction, muted Cainos
+ teal crystal accent. Circular cracked arena floor, pillar ring, gates,
throne/altar/statues, braziers/banners, dense crystals/rubble. Candidate
only, QC75 bar. Python GLBs, vertex colours, flat, metres +Y base y=0 -Z.
No slab/checker, no raw store art, no spend/publish/push/integration."""
import json, math, os, random, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2boss1"); os.makedirs(OUT, exist_ok=True)

def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL = dict(
 teal=C("#478A84"), teal_l=C("#639E96"), teal_d=C("#356B68"), tip=C("#A9CFC4"),
 glow=C("#7FCFC0"),
 rock=C("#6B6257"), rock_d=C("#57504A"), rock_l=C("#7E7568"),
 ash=C("#8B8578"), ash_d=C("#756E60"), dead=C("#6E6257"), dead_d=C("#5C5148"),
 crack=C("#40382F"), wood=C("#5A4636"), wood_d=C("#46362A"), bone=C("#D8CBB2"),
 pool=C("#356E6E"), pool_l=C("#4E8C88"), spore=C("#5E7A6E"), spore_cap=C("#7FA89A"),
 stone=C("#7A7264"), stone_d=C("#5E574C"), stone_l=C("#8E8574"), moss=C("#5F6B45"),
 plum=C("#65505E"), iron=C("#45464C"), flame=C("#C98A4B"))

class Mesh:
    def __init__(s,name): s.name=name; s.tris=[]
    def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
    def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
    def add(s,other,dx=0,dy=0,dz=0,rx=0.0,rz=0.0,ry=0.0,sc=1.0):
        cx,sx,cz,sz,cy,sy = math.cos(rx),math.sin(rx),math.cos(rz),math.sin(rz),math.cos(ry),math.sin(ry)
        def T(v):
            x,y,z = v[0]*sc, v[1]*sc, v[2]*sc
            y,z = y*cx-z*sx, y*sx+z*cx
            x,y = x*cz-y*sz, x*sz+y*cz
            x,z = x*cy+z*sy, -x*sy+z*cy
            return (x+dx, y+dy, z+dz)
        for a,b,c,col in other.tris: s.tri(T(a),T(b),T(c),col)
    def frustum(s,cx,cz,y0,y1,r0,r1,n,col,phase=0.0,squash=1.0,leanx=0.0):
        bot=[(cx+r0*math.cos(phase+2*math.pi*i/n),y0,cz+r0*squash*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
        top=[(cx+leanx+r1*math.cos(phase+2*math.pi*i/n),y1,cz+r1*squash*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
        for i in range(n):
            j=(i+1)%n; s.quad(bot[i],bot[j],top[j],top[i],shade(col,0.88+0.2*((i*37)%5)/4))
        if r1>0.01:
            ctr=(cx+leanx,y1,cz)
            for i in range(n): s.tri(top[i],top[(i+1)%n],ctr,shade(col,1.08))
    def blob(s,cx,cy,cz,rx,ry,rz,col,n=7,rings=4,jitter=0.16,seed=1):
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
                j=(i+1)%n; f=0.78+0.34*(k/(rings-1)) if rings>1 else 1
                s.quad(pts[k][i],pts[k][j],pts[k+1][j],pts[k+1][i],shade(col,f*(0.94+0.12*((i+k)%3)/2)))
    def octa(s,cx,cy,cz,r,col,ry=None):
        ry=ry or r; t=(cx,cy+ry,cz); b=(cx,cy-ry,cz)
        eq=[(cx+r,cy,cz),(cx,cy,cz+r),(cx-r,cy,cz),(cx,cy,cz-r)]
        for i in range(4):
            s.tri(eq[i],eq[(i+1)%4],t,shade(col,1.06)); s.tri(eq[(i+1)%4],eq[i],b,shade(col,0.8))
    def disc(s,cx,cz,rx,rz,y,col,col2,seed,n=11):
        r=random.Random(seed); outer=[]; inner=[]
        for i in range(n):
            th=2*math.pi*i/n; j=1+r.uniform(-0.24,0.24)
            outer.append((cx+rx*j*math.cos(th),y,cz+rz*j*math.sin(th)))
            j2=0.55+r.uniform(-0.1,0.1)
            inner.append((cx+rx*j2*math.cos(th+0.3),y+0.025,cz+rz*j2*math.sin(th+0.3)))
        ctr=(cx,y+0.045,cz)
        for i in range(n):
            j=(i+1)%n
            s.quad(outer[j],outer[i],inner[i],inner[j],shade(col,0.92+0.13*((i*31)%4)/3))
            s.tri(inner[j],inner[i],ctr,shade(col2,0.95+0.1*((i*17)%3)/2))
    def branch(s,x,y,z,dx,dy,dz,r0,col,depth=0,seed=1):
        """Tapered 5-sided limb from (x,y,z) along direction, recursive twigs."""
        r=random.Random(seed); d=np.array([dx,dy,dz],float); ln=np.linalg.norm(d); d=d/ln
        up=np.array([0,1,0.]) if abs(d[1])<0.9 else np.array([1,0,0.])
        u=np.cross(d,up); u/=np.linalg.norm(u); v=np.cross(d,u)
        p0=np.array([x,y,z],float); p1=p0+d*ln; r1=r0*0.55
        ring0=[p0+r0*(math.cos(a)*u+math.sin(a)*v) for a in [2*math.pi*i/5 for i in range(5)]]
        ring1=[p1+r1*(math.cos(a+0.4)*u+math.sin(a+0.4)*v) for a in [2*math.pi*i/5 for i in range(5)]]
        for i in range(5):
            j=(i+1)%5; s.quad(ring0[i],ring0[j],ring1[j],ring1[i],shade(col,0.85+0.25*((i*29)%4)/3))
        if depth<2:
            for k in range(2):
                nd=d+np.array([r.uniform(-0.7,0.7),r.uniform(0.1,0.6),r.uniform(-0.7,0.7)])
                nd=nd/np.linalg.norm(nd)*ln*r.uniform(0.45,0.62)
                s.branch(p1[0],p1[1],p1[2],nd[0],nd[1],nd[2],r1*0.8,col,depth+1,seed*3+k+1)
        else:
            s.tri(ring1[0],ring1[2],p1+d*0.12,shade(col,1.05))
    def bounds(s):
        p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
    def lift(s):
        mn,_=s.bounds()
        if mn[1]<0: s.tris=[(a-[0,mn[1],0],b-[0,mn[1],0],c-[0,mn[1],0],col) for a,b,c,col in s.tris]
        return s

def crystal(h,r,col=PAL['teal'],n=6,phase=0.3):
    """Hex prism body + pyramid tip, faceted shade variation, pale tip."""
    m=Mesh("x"); yb=h*0.68
    bot=[(r*math.cos(phase+2*math.pi*i/n),-0.15,r*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
    mid=[(r*0.82*math.cos(phase+2*math.pi*i/n+0.12),yb,r*0.82*math.sin(phase+2*math.pi*i/n+0.12)) for i in range(n)]
    tip=(r*0.18,h,0)
    for i in range(n):
        j=(i+1)%n
        m.quad(bot[i],bot[j],mid[j],mid[i],shade(col,0.72+0.5*((i*41)%6)/5))
        m.tri(mid[i],mid[j],tip,shade(PAL['tip'] if i%2 else PAL['teal_l'],0.85+0.3*((i*31)%4)/3))
    return m

def cluster(name,specs,base_rock=True,seed=1):
    m=Mesh(name); r=random.Random(seed)
    if base_rock:
        m.blob(0,0.02,0,0.55,0.22,0.48,PAL['rock_d'],n=8,rings=3,seed=seed)
        m.blob(0.3,0.0,0.25,0.3,0.14,0.26,PAL['rock'],n=7,rings=3,seed=seed+1)
    for (x,z,h,rad,tilt,ang,col) in specs:
        m.add(crystal(h,rad,col,phase=r.uniform(0,3)),dx=x,dz=z,
              rx=tilt*math.sin(ang),rz=tilt*math.cos(ang))
    return m.lift()

def box(m,cx,cy,cz,sx,sy,sz,col,ry=0.0):
    cr,sr=math.cos(ry),math.sin(ry); pts=[]
    for dy in (-sy/2,sy/2):
        for dx,dz in ((-sx/2,-sz/2),(sx/2,-sz/2),(sx/2,sz/2),(-sx/2,sz/2)):
            pts.append((cx+dx*cr-dz*sr,cy+dy,cz+dx*sr+dz*cr))
    faces=[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    for i,f in enumerate(faces):
        m.quad(*[pts[k] for k in f],shade(col,0.78+0.09*i))

def arena_floor():
    m=Mesh("boss_arena_floor"); r=random.Random(501)
    rings=[0.0,1.15,2.3,3.45,4.5,5.35]; n=30
    pts=[]
    for ri,rad in enumerate(rings):
        ring=[]
        for i in range(n):
            a=2*math.pi*i/n+(0.11 if ri%2 else 0)+r.uniform(-0.025,0.025)
            rr=rad*(1+r.uniform(-0.035,0.035)) if rad else 0
            y=0.015+0.012*ri+r.uniform(0,0.018) if rad else 0.09
            ring.append((rr*math.cos(a),y,rr*math.sin(a)*0.92))
        pts.append(ring)
    cols=[PAL['stone_l'],PAL['ash'],PAL['stone'],PAL['ash_d'],PAL['stone_l']]
    for ri in range(len(rings)-1):
        for i in range(n):
            j=(i+1)%n
            if ri==0: m.tri(pts[0][i],pts[1][j],pts[1][i],shade(PAL['stone_d'],0.95+0.1*((i*13)%3)/2))
            else:
                c=cols[(i//3+ri)%len(cols)]
                if (i+ri*7)%11==0: c=PAL['moss']
                m.quad(pts[ri][i],pts[ri][j],pts[ri+1][j],pts[ri+1][i],shade(c,0.9+0.16*((i*29+ri)%4)/3))
    for i in range(9):  # radial teal glow cracks, irregular
        a=2*math.pi*i/9+r.uniform(-0.2,0.2)
        m.branch(math.cos(a)*0.7,0.1,math.sin(a)*0.65,math.cos(a)*r.uniform(2.6,4.1),0,
                 math.sin(a)*r.uniform(2.4,3.8),0.025,PAL['glow'] if i%2 else PAL['crack'],2,510+i)
    for i in range(16):  # worn ring stones
        a=2*math.pi*i/16+r.uniform(-0.08,0.08)
        m.blob(math.cos(a)*4.85,0.05,math.sin(a)*4.45,0.3,0.09,0.24,
               PAL['stone_l'] if i%3 else PAL['stone_d'],n=6,rings=2,seed=530+i)
    m.octa(0,0.12,0,0.55,PAL['teal_d'],ry=0.07)
    m.octa(0,0.16,0,0.3,PAL['glow'],ry=0.06)
    return m.lift()

def pillar(name,h,broken=False,seed=601):
    m=Mesh(name); r=random.Random(seed)
    m.frustum(0,0,0,0.32,0.62,0.5,8,PAL['stone_d'],phase=0.2)
    m.frustum(0,0,0.3,0.55,0.5,0.44,8,PAL['stone'],phase=0.2)
    m.frustum(0,0,0.5,h-0.35,0.4,0.33,8,PAL['stone_l'],phase=0.2)
    for i in range(8):  # fluting strips
        a=0.2+2*math.pi*i/8
        m.branch(math.cos(a)*0.39,0.65,math.sin(a)*0.39,0,h-1.15,0,0.028,PAL['stone_d'],2,seed+i)
    if broken:
        for i in range(6):
            a=r.uniform(0,6.28)
            m.add(crystal(r.uniform(0.25,0.55),0.08,PAL['teal_l']),
                  dx=math.cos(a)*0.2,dy=h-0.4,dz=math.sin(a)*0.2,rz=r.uniform(-0.5,0.5))
        m.blob(0.75,0.12,0.35,0.42,0.24,0.36,PAL['stone'],n=7,rings=3,seed=seed+9)
        m.blob(-0.65,0.08,-0.3,0.3,0.16,0.28,PAL['stone_d'],n=6,rings=3,seed=seed+10)
    else:
        m.frustum(0,0,h-0.38,h-0.08,0.36,0.52,8,PAL['stone'],phase=0.2)
        box(m,0,h+0.03,0,0.95,0.2,0.95,PAL['stone_d'],ry=0.2)
        m.octa(0,h+0.38,0,0.17,PAL['glow'],ry=0.28)
        m.add(crystal(0.5,0.09,PAL['teal']),dx=0.42,dy=h-0.1,dz=0.2,rz=-0.45)
    for i in range(4):
        a=r.uniform(0,6.28)
        m.blob(math.cos(a)*0.45,r.uniform(0.3,h*0.6),math.sin(a)*0.45,0.13,0.09,0.12,
               PAL['moss'],n=6,rings=2,seed=seed+20+i)
    return m.lift()

def gate(name,w=3.4,h=3.6,broken=False,seed=701):
    m=Mesh(name); r=random.Random(seed)
    for sx in (-1,1):
        x=sx*w/2
        m.frustum(x,0,0,0.4,0.58,0.48,8,PAL['stone_d'],phase=0.2)
        m.frustum(x,0,0.35,h-0.55,0.42,0.36,8,PAL['stone'],phase=0.2)
        box(m,x,h-0.42,0,0.9,0.28,0.9,PAL['stone_l'],ry=0.15*sx)
        m.octa(x,h-0.05,0,0.13,PAL['glow'],ry=0.22)
        m.add(crystal(0.65,0.11,PAL['teal']),dx=x+sx*0.45,dz=0.35,rz=sx*0.5)
    seg=9 if not broken else 6
    for i in range(seg):  # arched lintel of voussoir blocks
        t=i/(seg-1) if seg>1 else 0; a=math.pi*(1-t)
        x=math.cos(a)*w/2; y=h-0.35+math.sin(a)*0.85
        box(m,x,y,0,0.62,0.42,0.72,PAL['stone_l'] if i%2 else PAL['stone'],ry=0)
        if i%3==1: m.blob(x,y+0.24,0.3,0.16,0.08,0.12,PAL['moss'],n=6,rings=2,seed=seed+i)
    m.add(crystal(0.85,0.16,PAL['teal_l']),dx=0,dy=h+0.35,dz=0,rz=0.12)
    for i in range(7):  # portcullis bars, uneven lengths
        x=-w/2+0.45+i*(w-0.9)/6; ln=h-0.9-r.uniform(0,0.7 if broken else 0.25)
        m.branch(x,h-0.25,0.18,0,-ln,0,0.035,PAL['iron'],2,seed+30+i)
        m.octa(x,h-0.25-ln,0.18,0.055,PAL['iron'],ry=0.11)
    for sx in (-1,1):  # hanging banners
        x=sx*(w/2-0.02)
        m.quad((x-0.26,h-0.75,-0.48),(x+0.26,h-0.75,-0.48),(x+0.2,h-2.0,-0.5),(x-0.2,h-2.15,-0.5),PAL['plum'])
        m.octa(x,h-1.25,-0.53,0.11,PAL['teal_l'],ry=0.16)
    m.disc(0,0.55,w*0.62,0.75,0.02,PAL['stone_d'],PAL['stone'],seed+40,n=11)
    return m.lift()

def wall_arc(name,seed=801):
    m=Mesh(name); r=random.Random(seed)
    for i in range(7):
        a=-0.75+i*0.25; x=math.sin(a)*2.6; z=(math.cos(a)-1)*2.6
        h=1.5+0.35*math.sin(i*1.7)+r.uniform(-0.12,0.12)
        box(m,x,h/2,z,0.95,h,0.55,PAL['stone'] if i%2 else PAL['stone_d'],ry=-a)
        box(m,x,h+0.14,z,0.5,0.3,0.6,PAL['stone_l'],ry=-a)
        if i%2: m.blob(x,h*0.55,z-0.32,0.2,0.14,0.1,PAL['moss'],n=6,rings=2,seed=seed+i)
    m.add(crystal(0.8,0.13,PAL['teal']),dx=-1.7,dy=1.15,dz=-0.75,rz=0.4)
    m.add(crystal(0.55,0.1,PAL['teal_l']),dx=1.8,dz=0.25,rz=-0.55)
    return m.lift()

def altar():
    m=Mesh("boss_altar")
    box(m,0,0.35,0,1.7,0.7,0.95,PAL['stone_d'],ry=0.04)
    box(m,0,0.8,0,1.95,0.22,1.15,PAL['stone_l'],ry=-0.03)
    for sx in (-0.7,0.7):
        m.frustum(sx,0.32,0.85,1.25,0.09,0.07,6,PAL['iron'])
        m.octa(sx,1.42,0.32,0.09,PAL['flame'],ry=0.2)
    m.octa(0,1.55,0,0.3,PAL['glow'],ry=0.52)
    m.add(crystal(0.75,0.13,PAL['teal']),dx=-0.45,dy=0.85,dz=-0.25,rz=0.45)
    m.add(crystal(0.6,0.11,PAL['teal_l']),dx=0.5,dy=0.85,dz=0.28,rz=-0.5)
    m.disc(0,0,1.35,0.95,0.02,PAL['stone_d'],PAL['moss'],901,n=11)
    return m.lift()

def throne():
    m=Mesh("boss_throne_ruin"); r=random.Random(911)
    box(m,0,0.3,0,1.5,0.6,1.1,PAL['stone_d'])
    box(m,0,0.72,-0.05,1.25,0.25,0.95,PAL['plum'])
    for i,x in enumerate((-0.55,0,0.55)):
        h=2.3+0.55*(i==1)+r.uniform(-0.15,0.1)
        box(m,x,h/2+0.4,0.48,0.48,h,0.32,PAL['stone'] if i%2 else PAL['stone_l'],ry=r.uniform(-0.05,0.05))
        m.add(crystal(0.55,0.09,PAL['teal_l']),dx=x,dy=h+0.35,dz=0.48,rz=r.uniform(-0.3,0.3))
    for sx in (-1,1):
        box(m,sx*0.72,0.95,-0.05,0.28,0.75,0.95,PAL['stone'])
        m.octa(sx*0.72,1.48,-0.42,0.12,PAL['glow'],ry=0.2)
    m.octa(0,2.35,0.28,0.2,PAL['teal_l'],ry=0.34)
    return m.lift()

def statue():
    m=Mesh("boss_statue_warden")
    m.frustum(0,0,0,0.45,0.62,0.5,8,PAL['stone_d'],phase=0.2)
    m.frustum(0,0,0.4,2.05,0.48,0.3,8,PAL['stone'],phase=0.2,squash=0.82)
    m.blob(0,2.12,0,0.52,0.3,0.36,PAL['stone_l'],n=8,rings=3,seed=921)
    m.blob(0,2.62,0,0.27,0.34,0.27,PAL['stone_l'],n=8,rings=4,seed=922)
    for sx in (-1,1):
        m.add(crystal(0.62,0.09,PAL['teal']),dx=sx*0.3,dy=2.78,dz=0,rz=sx*0.75)
        m.branch(sx*0.45,2.05,0,sx*0.32,-0.85,-0.18,0.11,PAL['stone'],1,923+sx)
    m.octa(0,1.78,-0.34,0.15,PAL['glow'],ry=0.26)
    m.add(crystal(1.25,0.13,PAL['teal_l']),dx=0,dy=0.45,dz=-0.52,rx=0.15)
    m.branch(0,1.62,-0.48,0,-0.35,0,0.045,PAL['iron'],2,930)
    return m.lift()

def brazier(name,seed=941):
    m=Mesh(name)
    for i in range(3):
        a=2*math.pi*i/3+0.4
        m.branch(math.cos(a)*0.34,0,math.sin(a)*0.34,-math.cos(a)*0.16,0.85,-math.sin(a)*0.16,0.04,PAL['iron'],2,seed+i)
    m.frustum(0,0,0.82,1.08,0.24,0.46,8,PAL['iron'],phase=0.2)
    m.blob(0,1.1,0,0.34,0.12,0.34,PAL['crack'],n=7,rings=2,seed=seed+5)
    m.octa(0,1.42,0,0.2,PAL['flame'],ry=0.42)
    m.octa(0.14,1.28,0.08,0.11,PAL['glow'],ry=0.24)
    m.add(crystal(0.4,0.07,PAL['teal_l']),dx=0.42,dz=0.3,rz=-0.55)
    return m.lift()

def banner_pole(name,seed=951):
    m=Mesh(name)
    m.frustum(0,0,0,0.3,0.3,0.22,7,PAL['stone_d'])
    m.branch(0,0.2,0,0.06,2.9,0,0.045,PAL['wood_d'],2,seed)
    m.branch(-0.42,2.95,0,0.9,0.05,0,0.035,PAL['wood'],2,seed+1)
    m.quad((-0.38,2.92,-0.03),(0.42,2.97,-0.03),(0.34,1.65,-0.06),(-0.3,1.5,-0.06),PAL['plum'])
    m.quad((-0.3,1.5,-0.06),(0.34,1.65,-0.06),(0.02,1.18,-0.07),(-0.02,1.18,-0.07),shade(PAL['plum'],0.85))
    m.octa(0.02,2.3,-0.09,0.16,PAL['teal_l'],ry=0.24)
    m.octa(0.08,3.22,0,0.09,PAL['glow'],ry=0.18)
    return m.lift()

def stairs():
    m=Mesh("boss_stairs_broken"); r=random.Random(961)
    for i in range(5):
        box(m,r.uniform(-0.08,0.08),0.14+i*0.17,-i*0.42,2.3-i*0.16,0.28+i*0.05,0.55,
            PAL['stone'] if i%2 else PAL['stone_l'],ry=r.uniform(-0.03,0.03))
    for i in range(7):
        m.blob(r.uniform(-1.1,1.1),0.08,r.uniform(-1.7,0.4),r.uniform(0.14,0.3),
               r.uniform(0.08,0.18),r.uniform(0.14,0.26),PAL['stone_d'],n=6,rings=2,seed=962+i)
    m.add(crystal(0.5,0.09,PAL['teal']),dx=1.05,dz=-1.2,rz=-0.5)
    return m.lift()

def chain_post():
    m=Mesh("boss_chain_post")
    m.frustum(0,0,0,1.35,0.2,0.15,7,PAL['stone_d'],phase=0.2)
    m.octa(0,1.52,0,0.13,PAL['glow'],ry=0.22)
    for i in range(9):
        t=i/8; x=0.15+t*1.25; y=1.32-math.sin(t*math.pi)*0.42
        m.octa(x,y,0,0.065,PAL['iron'],ry=0.05)
    m.add(crystal(0.7,0.12,PAL['teal']),dx=1.55,dz=0,rz=-0.35)
    m.blob(0,0.06,0,0.38,0.14,0.34,PAL['moss'],n=7,rings=2,seed=971)
    return m.lift()


def rock(name,rx,ry,rz,col,seed,teal_vein=True):
    m=Mesh(name); m.blob(0,ry*0.55,0,rx,ry,rz,col,n=8,rings=4,jitter=0.22,seed=seed)
    m.blob(rx*0.55,ry*0.3,rz*0.4,rx*0.45,ry*0.5,rz*0.45,shade(col,1.1),n=7,rings=3,seed=seed+1)
    if teal_vein:
        m.add(crystal(ry*1.1,0.09,PAL['teal_l']),dx=-rx*0.3,dy=ry*0.7,dz=rz*0.25,rz=0.4)
        m.octa(rx*0.35,ry*1.05,-rz*0.2,0.08,PAL['glow'],ry=0.13)
    return m.lift()
def rim_rock():
    m=Mesh("boss_rim_rock")
    m.blob(0,0.5,0,1.15,0.85,0.7,PAL['rock_d'],n=8,rings=4,jitter=0.24,seed=71)
    m.blob(-0.8,0.3,0.3,0.6,0.5,0.5,PAL['rock'],n=7,rings=3,seed=72)
    m.blob(0.85,0.25,-0.25,0.55,0.42,0.48,PAL['rock_l'],n=7,rings=3,seed=73)
    m.add(crystal(0.8,0.13,PAL['teal']),dx=0.25,dy=1.05,dz=0.1,rz=-0.35)
    return m.lift()
def rubble():
    m=Mesh("boss_rubble"); r=random.Random(81)
    for i in range(11):
        a=r.uniform(0,6.28); d=r.uniform(0,0.75)
        m.blob(math.cos(a)*d,r.uniform(0.03,0.1),math.sin(a)*d*0.8,
               r.uniform(0.12,0.3),r.uniform(0.08,0.2),r.uniform(0.12,0.26),
               [PAL['rock'],PAL['rock_d'],PAL['rock_l'],PAL['ash_d']][i%4],
               n=6,rings=3,jitter=0.25,seed=82+i)
    m.add(crystal(0.42,0.08,PAL['teal_l']),dx=0.3,dz=-0.2,rz=0.55)
    return m.lift()

def dead_tree(name,h,seed,lean=0.12):
    m=Mesh(name); r=random.Random(seed)
    m.frustum(0,0,0,h*0.55,0.21,0.11,7,PAL['wood'],leanx=lean*h*0.4)
    m.frustum(0,0,0,0.3,0.34,0.24,7,PAL['wood_d'])
    tx=lean*h*0.4
    for i in range(5):
        a=2*math.pi*i/5+r.uniform(-0.4,0.4); y0=h*r.uniform(0.38,0.55)
        m.branch(tx*(y0/(h*0.55)),y0,0,math.cos(a)*h*0.3,h*r.uniform(0.22,0.34),
                 math.sin(a)*h*0.3,0.055,PAL['wood'],0,seed*10+i)
    for a in (0.5,2.3,4.2):  # roots
        m.branch(0,0.12,0,math.cos(a)*0.55,-0.1,math.sin(a)*0.55,0.07,PAL['wood_d'],2,seed+int(a*10))
    m.add(crystal(0.5,0.09,PAL['teal']),dx=0.28,dz=0.2,rz=0.6)  # corruption at base
    return m.lift()
def dead_bush():
    m=Mesh("boss_dead_bush"); r=random.Random(91)
    for i in range(7):
        a=2*math.pi*i/7+r.uniform(-0.3,0.3)
        m.branch(0,0.05,0,math.cos(a)*r.uniform(0.3,0.5),r.uniform(0.35,0.6),
                 math.sin(a)*r.uniform(0.3,0.5),0.035,PAL['wood_d'],1,92+i)
    m.octa(0.15,0.3,0.1,0.06,PAL['glow'],ry=0.1)
    return m.lift()
def bone_ribs():
    m=Mesh("boss_bone_ribs"); r=random.Random(101)
    for i in range(5):  # rib arcs: segmented branch chains over
        z=-0.7+0.35*i; sc=1-abs(i-2)*0.14
        pts=[(-0.75*sc,0,z),(-0.62*sc,0.62*sc,z),(-0.25*sc,0.95*sc,z),
             (0.25*sc,0.95*sc,z),(0.62*sc,0.62*sc,z),(0.75*sc,0,z)]
        for k in range(len(pts)-1):
            a,b=pts[k],pts[k+1]
            m.branch(a[0],a[1],a[2],b[0]-a[0],b[1]-a[1],b[2]-a[2],0.05,PAL['bone'],2,102+i*7+k)
    m.frustum(0,0,0,0.0,0,0,3,PAL['bone'])  # no-op guard removed below
    m.tris=m.tris[:-3]
    for i in range(6):  # spine segments
        m.octa(0,0.97,-0.7+0.28*i,0.09,PAL['bone'],ry=0.07)
    m.add(crystal(0.55,0.1,PAL['teal_l']),dx=0.5,dz=0.55,rz=0.5)
    return m.lift()

def ground_patch(name,col,col2,seed,rx=1.05,rz=0.8,cracks=False,glow_crack=False):
    m=Mesh(name); m.disc(0,0,rx,rz,0.012,col,col2,seed)
    r=random.Random(seed+1)
    if cracks:
        for i in range(6):
            a=r.uniform(0,6.28)
            m.branch(0,0.055,0,math.cos(a)*rx*0.85,0,math.sin(a)*rz*0.85,0.022,
                     PAL['glow'] if (glow_crack and i<3) else PAL['crack'],2,seed+10+i)
    for i in range(5):
        a=r.uniform(0,6.28); d=r.uniform(0.2,0.85)
        m.octa(math.cos(a)*d*rx,0.04,math.sin(a)*d*rz,r.uniform(0.05,0.1),
               [PAL['rock_l'],PAL['ash'],PAL['rock_d']][i%3],ry=0.03)
    return m.lift()

ALL=[arena_floor(),pillar("boss_pillar_tall",3.7,seed=601),pillar("boss_pillar_broken",1.85,True,621),
 gate("boss_gate_arch",3.6,3.7,False,701),gate("boss_gate_broken",2.7,2.9,True,731),
 wall_arc("boss_wall_arc_a",801),wall_arc("boss_wall_arc_b",821),altar(),throne(),statue(),
 brazier("boss_brazier_a",941),banner_pole("boss_banner_pole",951),stairs(),chain_post(),
 cluster("boss_crystal_spire",[(0,0,3.2,0.4,0.1,0.6,PAL['teal']),(-0.55,0.25,1.8,0.27,0.42,2.4,PAL['teal_d']),(0.6,0.3,1.4,0.23,0.5,5.2,PAL['teal_l']),(0.35,-0.5,1.0,0.18,0.55,4.0,PAL['teal']),(-0.4,-0.45,0.75,0.14,0.6,1.2,PAL['teal_l'])],seed=11),
 cluster("boss_crystal_cluster_a",[(0,0,1.65,0.29,0.16,1.0,PAL['teal']),(-0.42,0.2,1.0,0.2,0.48,2.8,PAL['teal_l']),(0.45,0.15,0.82,0.17,0.55,5.6,PAL['teal_d']),(0.1,-0.45,0.58,0.13,0.65,3.8,PAL['teal'])],seed=21),
 cluster("boss_crystal_cluster_b",[(-0.15,0,1.2,0.25,0.34,2.2,PAL['teal_d']),(0.4,0.25,0.92,0.2,0.3,5.9,PAL['teal']),(0.05,-0.42,0.68,0.15,0.6,4.4,PAL['teal_l']),(-0.55,-0.2,0.52,0.12,0.72,1.5,PAL['teal'])],seed=31),
 cluster("boss_shards_small",[(0,0,0.6,0.13,0.3,0.8,PAL['teal_l']),(-0.3,0.15,0.44,0.1,0.6,2.6,PAL['teal']),(0.32,0.1,0.37,0.09,0.7,5.4,PAL['teal_d']),(0.05,-0.3,0.3,0.08,0.8,3.9,PAL['teal'])],base_rock=False,seed=41),
 rock("boss_rock_a",0.55,0.5,0.48,PAL['rock'],201),rock("boss_rock_tall",0.42,0.85,0.4,PAL['rock_d'],211),
 rim_rock(),rubble(),dead_tree("boss_dead_tree_a",3.0,301,0.10),dead_tree("boss_dead_tree_b",2.45,311,-0.16),
 dead_bush(),ground_patch("boss_ground_moss",PAL['dead_d'],PAL['moss'],411),
 ground_patch("boss_ground_cracked",PAL['dead'],PAL['ash_d'],421,cracks=True,glow_crack=True)]
by={m.name:m for m in ALL}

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
    gltf={"asset":{"version":"2.0","generator":"m2_boss1.py (Python, candidate)"},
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

# ---- proof: crater bowl ground (rim ring raised, centre low), dense clusters ----

def ground_h(x,z):
    d=math.hypot(x*0.85,z+0.7)
    return 0.55*math.exp(-((d-7.4)**2)/2.2)-0.12*math.exp(-(d**2)/30)+0.04*math.sin(x*1.1+z*0.8)
def build_ground():
    g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(0.7),math.sin(0.7)
    def W(u,v):
        x,z=u*cy+v*sy,-u*sy+v*cy
        return (x,ground_h(x,z),z)
    step=0.36; v=-13.0
    while v<5.0:
        u=-11.5
        while u<11.5:
            cx,_,cz=W(u+step/2,v+step/2)
            vv=0.5+0.5*math.sin(cx*0.5+cz*0.85)*math.sin(cz*0.65-cx*0.4)
            base=shade(PAL['moss'] if vv>0.55 else PAL['dead_d'],0.68+0.24*vv)
            if vv>0.86: base=shade(PAL['moss'],0.9)
            if vv<0.14: base=shade(PAL['dead_d'],1.1)
            if abs(cx)<1.25 and cz>2.2: base=shade(PAL['ash_d'],1.02)  # worn entry path
            if math.hypot(cx*0.85,cz+0.7)>6.4: base=shade(PAL['rock'],0.88+0.16*vv)
            col=shade(base,0.985+0.03*r.random())
            g.quad(W(u,v),W(u,v+step),W(u+step,v+step),W(u+step,v),col)
            u+=step
        v+=step
    return g

P=[]
def add(name,x,z,sc=1.0,rot=0.0): P.append((name,x,z,sc,rot))
add("boss_arena_floor",0,-0.75,1.0,0.15)
add("boss_gate_arch",0,-5.9,1.12,0.0)
add("boss_stairs_broken",0,-3.55,1.05,0.0)
add("boss_throne_ruin",0,-4.55,1.05,0.0)
add("boss_altar",0,-2.55,1.0,0.0)
add("boss_statue_warden",-3.15,-4.35,1.0,0.35)
add("boss_statue_warden",3.15,-4.35,1.0,-0.35)
# pillar ring (broken pair front)
for name,x,z,rot in [
 ("boss_pillar_tall",-4.85,-3.35,0.4),("boss_pillar_tall",4.85,-3.35,2.2),
 ("boss_pillar_tall",-5.55,-0.55,1.1),("boss_pillar_tall",5.55,-0.55,2.9),
 ("boss_pillar_broken",-4.7,2.35,0.7),("boss_pillar_broken",4.7,2.35,2.4),
 ("boss_pillar_tall",-2.55,-5.35,1.7),("boss_pillar_tall",2.55,-5.35,0.2)]:
    add(name,x,z,1.0,rot)
add("boss_wall_arc_a",-6.35,-3.9,1.05,0.85); add("boss_wall_arc_b",6.35,-3.9,1.05,-0.85)
add("boss_gate_broken",-7.15,0.75,0.95,1.25); add("boss_gate_broken",7.15,0.75,0.95,-1.25)
for name,x,z,sc,rot in [
 ("boss_brazier_a",-1.85,-1.75,1.1,0.4),("boss_brazier_a",1.85,-1.75,1.1,2.2),
 ("boss_brazier_a",-2.25,2.75,1.05,1.2),("boss_brazier_a",2.25,2.75,1.05,2.8),
 ("boss_banner_pole",-3.55,-2.5,1.0,0.25),("boss_banner_pole",3.55,-2.5,1.0,-0.25),
 ("boss_banner_pole",-3.75,1.55,0.95,0.5),("boss_banner_pole",3.75,1.55,0.95,-0.5),
 ("boss_chain_post",-4.35,3.35,1.0,0.5),("boss_chain_post",4.35,3.35,1.0,2.65),
 ("boss_crystal_spire",-6.55,-5.35,1.05,0.5),("boss_crystal_spire",6.55,-5.35,1.0,2.6),
 ("boss_crystal_cluster_a",-4.15,-4.95,1.05,1.2),("boss_crystal_cluster_b",4.15,-4.95,1.05,2.7),
 ("boss_crystal_cluster_b",-6.25,2.65,1.05,0.8),("boss_crystal_cluster_a",6.25,2.65,1.05,2.4),
 ("boss_crystal_cluster_a",-2.9,0.55,0.72,1.9),("boss_crystal_cluster_b",2.9,0.55,0.72,0.6),
 ("boss_shards_small",-1.35,0.85,1.35,0.4),("boss_shards_small",1.45,0.7,1.3,1.8),
 ("boss_shards_small",-3.15,3.65,1.45,1.1),("boss_shards_small",3.25,3.7,1.4,2.3),
 ("boss_shards_small",0.15,3.95,1.25,0.9),
 ("boss_rubble",-2.05,-3.5,1.25,0.8),("boss_rubble",2.1,-3.45,1.2,2.3),
 ("boss_rubble",-5.15,1.15,1.2,1.6),("boss_rubble",5.15,1.15,1.15,0.3),
 ("boss_rubble",-1.15,2.25,1.15,2.0),("boss_rubble",1.2,2.35,1.1,0.6),
 ("boss_rock_a",-6.9,-1.85,1.15,0.7),("boss_rock_tall",6.9,-1.85,1.1,2.1),
 ("boss_rock_tall",-5.85,3.95,1.0,1.5),("boss_rock_a",5.85,3.95,1.05,2.8),
 ("boss_rim_rock",-3.6,-6.55,1.15,0.5),("boss_rim_rock",3.6,-6.55,1.2,2.5),
 ("boss_rim_rock",-8.15,-3.7,1.1,1.2),("boss_rim_rock",8.15,-3.7,1.15,2.9),
 ("boss_dead_tree_a",-7.75,-5.15,0.95,0.6),("boss_dead_tree_b",7.75,-5.15,1.0,2.2),
 ("boss_dead_tree_b",-8.35,2.35,0.9,1.4),("boss_dead_tree_a",8.35,2.35,0.88,2.8),
 ("boss_dead_bush",-5.95,-2.15,1.2,0.4),("boss_dead_bush",5.95,-2.15,1.15,1.9),
 ("boss_dead_bush",-4.45,4.25,1.2,0.9),("boss_dead_bush",4.45,4.25,1.15,2.4),
 ("boss_ground_moss",-6.15,0.95,1.35,0.6),("boss_ground_moss",6.15,0.95,1.3,1.8),
 ("boss_ground_cracked",-2.65,4.35,1.35,1.1),("boss_ground_cracked",2.7,4.4,1.3,0.4),
 ("boss_ground_moss",-1.65,-5.95,1.25,0.8),("boss_ground_moss",1.7,-5.95,1.2,2.1),
 ("boss_ground_moss",-7.6,3.9,1.5,0.3),("boss_ground_moss",7.6,3.9,1.45,1.9),
 ("boss_ground_cracked",-8.2,-0.9,1.4,0.7),("boss_ground_cracked",8.2,-0.9,1.35,2.2),
 ("boss_rubble",-7.4,4.6,1.25,0.5),("boss_rubble",7.4,4.6,1.2,2.0),
 ("boss_shards_small",-6.6,4.7,1.5,1.3),("boss_shards_small",6.6,4.7,1.45,2.6),
 ("boss_dead_bush",-8.6,0.9,1.25,0.2),("boss_dead_bush",8.6,0.9,1.2,1.7)]:
    add(name,x,z,sc,rot)

FLAT={"boss_arena_floor","boss_ground_moss","boss_ground_cracked"}
def render(W=480,H=270,night=False,scale=22.5,items=None,ground=True,backdrop=True):
    img=Image.new("RGB",(W,H),(26,34,50) if night else (152,158,150))
    dr=ImageDraw.Draw(img,"RGBA")
    cy,sy=math.cos(0.7),math.sin(0.7); pitch=0.62
    def proj(p):
        x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
        return (W/2+xr*scale, H*0.84-(y*math.cos(pitch)-zr*math.sin(pitch))*scale, zr)
    if backdrop:
        sky=[(140,150,144),(148,157,150),(156,164,156)] if not night else [(20,28,44),(24,34,52),(28,40,58)]
        for i,c in enumerate(sky): dr.rectangle([0,i*22,W,(i+1)*22],fill=c)
        hill=(104,100,90) if not night else (28,38,48)
        dr.polygon([(0,54),(80,32),(170,46),(260,26),(350,44),(430,30),(W,48),(W,74),(0,74)],fill=hill)
        sil=(84,78,70) if not night else (22,32,42)
        r=random.Random(99)
        for x in range(-8,W+8,23):  # dead-tree / shard silhouettes
            h=r.uniform(14,30); base=68+r.uniform(-3,4)
            if r.random()<0.5:
                dr.polygon([(x-4,base),(x,base-h),(x+4,base)],fill=sil)
            else:
                dr.line([x,base,x+2,base-h],fill=sil,width=2)
                dr.line([x+1,base-h*0.6,x-7,base-h*0.85],fill=sil,width=1)
                dr.line([x+2,base-h*0.75,x+9,base-h],fill=sil,width=1)
    def shade_night(col,light):
        cc=shade(col,light*(0.4 if night else 1.0))
        if night: cc=tuple(min(1,cc[i]*[0.72,0.88,1.3][i]+[0.015,0.035,0.08][i]) for i in range(3))
        return tuple(int(x*255) for x in cc)
    def draw_mesh(mesh,ox,oz,sc,rot,collect,lift_y=0.0):
        cr,sr=math.cos(rot),math.sin(rot)
        for a,b,c,col in mesh.tris:
            pts=[]
            for v in (a,b,c):
                x,z=v[0]*sc,v[2]*sc
                pts.append(np.array([ox+x*cr-z*sr, v[1]*sc+lift_y, oz+x*sr+z*cr]))
            n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n)
            n=n/ln if ln>1e-9 else np.array([0,1,0.])
            light=max(0.36,0.55+0.55*max(0,n@np.array([-0.45,0.8,-0.4])))
            pr=[proj(p) for p in pts]
            collect.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],shade_night(col,light)))
    if ground:
        tris=[]; draw_mesh(build_ground(),0,0,1,0,tris)
        for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
        for name,x,z,sc,rot in P:
            if name in FLAT: continue
            mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*0.5*sc
            px,py,_=proj((x+rad*0.35,ground_h(x,z)+0.02,z+rad*0.22))
            rx,ry=rad*scale*1.05,rad*scale*0.42
            dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(30,28,22,66 if not night else 46))
    tris=[]
    for name,x,z,sc,rot in (items if items is not None else P):
        draw_mesh(by[name],x,z,sc,rot,tris,lift_y=ground_h(x,z) if ground else 0.0)
    for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
    if night:  # teal crystal glow pools (composite proof only)
        for x,z in [(0,-2.55),(-1.85,-1.75),(1.85,-1.75),(-2.25,2.75),(2.25,2.75),(0,-4.55)]:
            px,py,_=proj((x,ground_h(x,z)+0.6,z))
            for rr,a in [(40,16),(24,26),(11,44)]:
                dr.ellipse([px-rr,py-rr*0.45,px+rr,py+rr*0.45],fill=(96,205,190,a))
            dr.ellipse([px-3,py-3,px+3,py+3],fill=(190,240,228,255))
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

day=render(); night=render(night=True)
day.save(os.path.join(OUT,"proof_scene_480x270_day.png"))
night.save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,900),(178,176,166)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
    mn,mx=m.bounds(); h=max(mx[1],0.25)
    sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],0.3),118/h)
    tile=render(W=192,H=160,scale=sc,items=[(m.name,0,0,1,0.5)],ground=False,backdrop=False)
    x0,y0=(i%6)*192,(i//6)*180
    sheet.paste(tile,(x0,y0))
    dr.text((x0+6,y0+162),f"{i+1} {m.name[5:]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
  "collision":{"type":"cylinder" if any(k in s["name"] for k in
      ("spire","cluster","pillar","gate","wall","altar","throne","statue","rock","rim","tree","chain")) else "none_walkthrough",
      "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*0.7,3),"height_m":s["size_m"][1]},
  "lod1":"halve crystal sides 6->4, drop small shards/sprouts/pebbles; dead tree twigs depth-1; floor/ground -> decal + ring stones",
  "y_sort":"base origin y=0; proof lifts placements by arena ground_h, engine must snap to terrain"}
  for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":x,"z":z,"scale":sc,"rot":round(rot,3),
            "ground_y":round(ground_h(x,z),3)} for n,x,z,sc,rot in P],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"total tris",sum(s['tris'] for s in stats))
