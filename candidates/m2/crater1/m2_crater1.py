#!/usr/bin/env python3
"""M2 crater1: crater/corruption biome, low-poly Robert-K direction, muted Cainos
+ teal crystal accent. Dense crystal clusters/shards, dark rocks, dead trees/
bushes, ash + cracked ground patches, teal pool, bone ribs. Candidate only,
QC75 bar. Python GLBs, vertex colours, flat shading, metres +Y base y=0 -Z.
No raw store art, no spend/publish/push/integration."""
import json, math, os, random, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2crater1"); os.makedirs(OUT, exist_ok=True)

def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL = dict(
 teal=C("#478A84"), teal_l=C("#639E96"), teal_d=C("#356B68"), tip=C("#A9CFC4"),
 glow=C("#7FCFC0"),
 rock=C("#6B6257"), rock_d=C("#57504A"), rock_l=C("#7E7568"),
 ash=C("#8B8578"), ash_d=C("#756E60"), dead=C("#6E6257"), dead_d=C("#5C5148"),
 crack=C("#40382F"), wood=C("#5A4636"), wood_d=C("#46362A"), bone=C("#D8CBB2"),
 pool=C("#356E6E"), pool_l=C("#4E8C88"), spore=C("#5E7A6E"), spore_cap=C("#7FA89A"))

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

def spire_big():
    return cluster("crater_spire_big",[
        (0,0,3.4,0.42,0.10,0.6,PAL['teal']),(-0.55,0.25,1.9,0.28,0.42,2.4,PAL['teal_d']),
        (0.6,0.3,1.5,0.24,0.5,5.2,PAL['teal_l']),(0.35,-0.5,1.1,0.19,0.55,4.0,PAL['teal']),
        (-0.4,-0.45,0.8,0.15,0.6,1.2,PAL['teal_l']),(0.05,0.65,0.65,0.13,0.7,0.2,PAL['teal'])],seed=11)
def cluster_a():
    return cluster("crater_crystal_cluster_a",[
        (0,0,1.7,0.3,0.16,1.0,PAL['teal']),(-0.42,0.2,1.05,0.2,0.48,2.8,PAL['teal_l']),
        (0.45,0.15,0.85,0.17,0.55,5.6,PAL['teal_d']),(0.1,-0.45,0.6,0.13,0.65,3.8,PAL['teal']),
        (-0.25,-0.3,0.45,0.11,0.7,1.8,PAL['teal_l'])],seed=21)
def cluster_b():
    return cluster("crater_crystal_cluster_b",[
        (-0.15,0,1.25,0.26,0.34,2.2,PAL['teal_d']),(0.4,0.25,0.95,0.2,0.3,5.9,PAL['teal']),
        (0.05,-0.42,0.7,0.15,0.6,4.4,PAL['teal_l']),(-0.55,-0.2,0.55,0.12,0.72,1.5,PAL['teal']),
        (0.55,-0.3,0.4,0.1,0.8,5.0,PAL['teal_l'])],seed=31)
def shards_small():
    return cluster("crater_shards_small",[
        (0,0,0.62,0.13,0.3,0.8,PAL['teal_l']),(-0.3,0.15,0.45,0.1,0.6,2.6,PAL['teal']),
        (0.32,0.1,0.38,0.09,0.7,5.4,PAL['teal_d']),(0.05,-0.3,0.3,0.08,0.8,3.9,PAL['teal']),
        (-0.2,-0.22,0.24,0.07,0.9,1.6,PAL['teal_l'])],base_rock=False,seed=41)
def shard_leaning():
    return cluster("crater_shard_leaning",[
        (0,0,2.1,0.3,0.52,0.9,PAL['teal']),(-0.5,0.3,0.7,0.14,0.65,2.9,PAL['teal_l']),
        (0.45,-0.3,0.5,0.11,0.75,5.1,PAL['teal_d'])],seed=51)
def sprout():
    m=Mesh("crater_shard_sprout"); r=random.Random(61)
    for i in range(7):
        a=2*math.pi*i/7+r.uniform(-0.3,0.3); d=r.uniform(0.05,0.34)
        m.add(crystal(r.uniform(0.22,0.5),0.07,PAL['glow'] if i%2 else PAL['teal_l']),
              dx=math.cos(a)*d,dz=math.sin(a)*d,rx=0.45*math.sin(a),rz=0.45*math.cos(a))
    m.disc(0,0,0.34,0.3,0.01,PAL['dead'],PAL['dead_d'],62,n=9)
    return m.lift()

def rock(name,rx,ry,rz,col,seed,teal_vein=True):
    m=Mesh(name); m.blob(0,ry*0.55,0,rx,ry,rz,col,n=8,rings=4,jitter=0.22,seed=seed)
    m.blob(rx*0.55,ry*0.3,rz*0.4,rx*0.45,ry*0.5,rz*0.45,shade(col,1.1),n=7,rings=3,seed=seed+1)
    if teal_vein:
        m.add(crystal(ry*1.1,0.09,PAL['teal_l']),dx=-rx*0.3,dy=ry*0.7,dz=rz*0.25,rz=0.4)
        m.octa(rx*0.35,ry*1.05,-rz*0.2,0.08,PAL['glow'],ry=0.13)
    return m.lift()
def rim_rock():
    m=Mesh("crater_rim_rock")
    m.blob(0,0.5,0,1.15,0.85,0.7,PAL['rock_d'],n=8,rings=4,jitter=0.24,seed=71)
    m.blob(-0.8,0.3,0.3,0.6,0.5,0.5,PAL['rock'],n=7,rings=3,seed=72)
    m.blob(0.85,0.25,-0.25,0.55,0.42,0.48,PAL['rock_l'],n=7,rings=3,seed=73)
    m.add(crystal(0.8,0.13,PAL['teal']),dx=0.25,dy=1.05,dz=0.1,rz=-0.35)
    return m.lift()
def rubble():
    m=Mesh("crater_rubble"); r=random.Random(81)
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
    m=Mesh("crater_dead_bush"); r=random.Random(91)
    for i in range(7):
        a=2*math.pi*i/7+r.uniform(-0.3,0.3)
        m.branch(0,0.05,0,math.cos(a)*r.uniform(0.3,0.5),r.uniform(0.35,0.6),
                 math.sin(a)*r.uniform(0.3,0.5),0.035,PAL['wood_d'],1,92+i)
    m.octa(0.15,0.3,0.1,0.06,PAL['glow'],ry=0.1)
    return m.lift()
def bone_ribs():
    m=Mesh("crater_bone_ribs"); r=random.Random(101)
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
def teal_pool():
    m=Mesh("crater_teal_pool")
    m.disc(0,0,1.15,0.85,0.03,PAL['pool'],PAL['pool_l'],121,n=12)
    m.disc(0.25,-0.15,0.5,0.36,0.045,PAL['pool_l'],PAL['glow'],122,n=9)
    r=random.Random(123)
    for i in range(9):  # rocky rim
        a=2*math.pi*i/9+r.uniform(-0.15,0.15)
        m.blob(math.cos(a)*1.18,0.05,math.sin(a)*0.88,0.22,0.13,0.18,
               [PAL['rock'],PAL['rock_d']][i%2],n=6,rings=3,seed=124+i)
    m.add(crystal(0.55,0.1,PAL['teal_l']),dx=-0.85,dz=0.55,rz=0.45)
    m.add(crystal(0.4,0.08,PAL['glow']),dx=0.95,dz=-0.5,rz=-0.5)
    return m.lift()
def spore_shrooms():
    m=Mesh("crater_spore_shrooms"); r=random.Random(131)
    for i in range(8):
        a=r.uniform(0,6.28); d=r.uniform(0,0.38); x,z=math.cos(a)*d,math.sin(a)*d
        h=r.uniform(0.16,0.38)
        m.frustum(x,z,0,h,0.04,0.03,6,PAL['spore'])
        m.blob(x,h+0.02,z,r.uniform(0.1,0.17),0.07,r.uniform(0.1,0.17),
               PAL['spore_cap'] if i%3 else PAL['glow'],n=6,rings=2,jitter=0.08,seed=132+i)
    return m.lift()
def corrupted_roots():
    m=Mesh("crater_corrupted_roots"); r=random.Random(141)
    for i in range(6):
        a=2*math.pi*i/6+r.uniform(-0.3,0.3)
        m.branch(0,0.22,0,math.cos(a)*r.uniform(0.7,1.0),-0.2,math.sin(a)*r.uniform(0.7,1.0),
                 0.07,PAL['wood_d'],1,142+i)
    m.blob(0,0.12,0,0.3,0.2,0.28,PAL['wood'],n=7,rings=3,seed=149)
    m.add(crystal(0.7,0.12,PAL['teal']),dx=0,dy=0.15,dz=0,rz=0.25)
    m.add(crystal(0.45,0.09,PAL['teal_l']),dx=0.3,dz=0.25,rz=0.6)
    return m.lift()

ALL=[spire_big(),cluster_a(),cluster_b(),shards_small(),shard_leaning(),sprout(),
 rock("crater_rock_a",0.55,0.5,0.48,PAL['rock'],201),
 rock("crater_rock_tall_b",0.42,0.85,0.4,PAL['rock_d'],211),
 rock("crater_rock_flat_c",0.7,0.3,0.55,PAL['rock_l'],221,teal_vein=False),
 rim_rock(),rubble(),
 dead_tree("crater_dead_tree_a",3.1,301,0.10),dead_tree("crater_dead_tree_b",2.5,311,-0.16),
 dead_bush(),bone_ribs(),
 ground_patch("crater_ground_ash",PAL['ash_d'],PAL['ash'],401),
 ground_patch("crater_ground_dead",PAL['dead_d'],PAL['dead'],411),
 ground_patch("crater_ground_cracked",PAL['dead'],PAL['ash_d'],421,cracks=True),
 ground_patch("crater_ground_glowcrack",PAL['dead_d'],PAL['crack'],431,cracks=True,glow_crack=True),
 teal_pool(),spore_shrooms(),corrupted_roots()]
by={m.name:m for m in ALL}

# ---- GLB write/read ----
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
    gltf={"asset":{"version":"2.0","generator":"m2_crater1.py (Python, candidate)"},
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
    d=math.hypot(x*0.82,z+0.6)
    rim=0.85*math.exp(-((d-5.6)**2)/1.6)
    bowl=-0.35*math.exp(-(d**2)/14)
    return rim+bowl+0.05*math.sin(x*1.3+z*0.9)
def build_ground():
    g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(0.7),math.sin(0.7)
    def W(u,v):
        x,z=u*cy+v*sy,-u*sy+v*cy
        return (x,ground_h(x,z),z)
    step=0.34; v=-12.5
    while v<4.5:
        u=-11.0
        while u<11.0:
            cx,_,cz=W(u+step/2,v+step/2)
            d=math.hypot(cx*0.82,cz+0.6)
            vv=0.5+0.5*math.sin(cx*0.55+cz*0.9)*math.sin(cz*0.7-cx*0.35)
            base=shade(PAL['dead'],0.95+0.09*vv)
            if vv>0.88: base=shade(PAL['ash'],0.9)
            if vv<0.12: base=shade(PAL['dead_d'],1.12)
            if d<2.6: base=shade(PAL['crack'],1.25+0.25*vv)       # scorched centre
            elif d<3.6: base=shade(PAL['dead_d'],1.12)
            if 4.7<d<6.6: base=shade(PAL['rock'],0.9+0.18*vv)      # rim band
            crack=abs(math.sin(cx*1.7+math.sin(cz*2.3)*1.4))
            if d<4.2 and crack<0.07: base=PAL['glow'] if d<2.2 else PAL['crack']
            col=shade(base,0.985+0.03*r.random())
            g.quad(W(u,v),W(u,v+step),W(u+step,v+step),W(u+step,v),col)
            u+=step
        v+=step
    return g

P=[]
def add(name,x,z,sc=1.0,rot=0.0): P.append((name,x,z,sc,rot))
# centre: hero spire + satellites
add("crater_spire_big",0.2,-1.3,1.15,0.4)
add("crater_crystal_cluster_a",-1.9,-0.7,1.1,1.2); add("crater_crystal_cluster_b",2.1,-0.9,1.15,2.6)
add("crater_shard_leaning",-1.2,-2.5,1.0,0.8); add("crater_shard_leaning",1.6,-2.7,0.9,3.4)
add("crater_teal_pool",-2.7,0.9,1.05,0.5); add("crater_bone_ribs",3.0,0.7,1.1,0.7)
add("crater_corrupted_roots",0.9,0.6,1.1,1.9); add("crater_ground_glowcrack",-0.4,0.4,1.5,0.3)
add("crater_ground_cracked",1.4,-1.9,1.4,1.1); add("crater_ground_cracked",-2.2,-2.0,1.3,2.2)
# mid ring clusters/rocks/shrooms
for name,x,z,sc,rot in [
 ("crater_crystal_cluster_b",-4.0,-1.6,1.0,0.4),("crater_crystal_cluster_a",4.2,-1.9,1.0,2.0),
 ("crater_rock_tall_b",-3.4,-2.9,1.15,1.1),("crater_rock_a",3.7,-3.1,1.2,2.8),
 ("crater_spore_shrooms",-3.1,0.2,1.3,0.0),("crater_spore_shrooms",2.4,1.8,1.25,0.0),
 ("crater_dead_bush",-4.4,0.3,1.2,0.7),("crater_dead_bush",4.6,0.1,1.15,2.1),
 ("crater_rubble",-1.6,1.9,1.3,0.9),("crater_rubble",1.9,-0.1,1.15,2.4),
 ("crater_shards_small",-0.9,-0.2,1.4,0.5),("crater_shards_small",1.2,-3.3,1.3,1.7),
 ("crater_shard_sprout",-2.5,-1.5,1.5,0.0),("crater_shard_sprout",2.9,-2.2,1.4,0.0),
 ("crater_shard_sprout",0.1,1.6,1.6,0.0),("crater_ground_ash",-3.9,1.7,1.35,0.6),
 ("crater_ground_dead",3.9,2.0,1.3,1.8),("crater_ground_glowcrack",2.6,-3.6,1.3,0.9)]:
    add(name,x,z,sc,rot)
# rim: rim rocks + dead trees + clusters on the ring
for name,x,z,sc,rot in [
 ("crater_rim_rock",-5.6,-2.6,1.25,0.5),("crater_rim_rock",5.7,-2.9,1.3,2.4),
 ("crater_rim_rock",-4.4,-4.4,1.15,1.3),("crater_rim_rock",4.6,-4.6,1.2,3.6),
 ("crater_rim_rock",0.2,-5.6,1.35,0.1),("crater_dead_tree_a",-6.3,-1.2,1.05,0.6),
 ("crater_dead_tree_b",6.5,-1.4,1.1,2.2),("crater_dead_tree_a",-5.2,-4.9,0.95,1.8),
 ("crater_dead_tree_b",5.4,-5.1,1.0,0.3),("crater_crystal_cluster_a",-6.0,-3.9,0.95,1.5),
 ("crater_crystal_cluster_b",6.2,-4.1,0.95,2.9),("crater_rock_flat_c",-6.8,0.6,1.2,0.9),
 ("crater_rock_a",6.9,0.4,1.15,2.0),("crater_shard_leaning",-3.0,-5.2,0.9,1.2),
 ("crater_shard_leaning",3.2,-5.3,0.85,4.2)]:
    add(name,x,z,sc,rot)
# foreground corners (dense, framing)
for name,x,z,sc,rot in [
 ("crater_crystal_cluster_b",-5.0,2.6,1.1,0.8),("crater_crystal_cluster_a",5.2,2.8,1.05,2.5),
 ("crater_dead_tree_b",-6.6,2.2,0.95,1.4),("crater_dead_tree_a",6.8,2.4,0.9,2.8),
 ("crater_rock_a",-3.9,3.4,1.1,0.2),("crater_rock_tall_b",4.1,3.5,1.0,1.6),
 ("crater_shards_small",-2.2,3.0,1.5,1.1),("crater_shards_small",2.5,3.2,1.45,2.3),
 ("crater_spore_shrooms",-4.7,1.4,1.3,0.0),("crater_dead_bush",4.8,1.5,1.25,0.4),
 ("crater_ground_ash",-1.2,3.6,1.4,1.2),("crater_ground_dead",1.5,3.8,1.35,0.5),
 ("crater_rubble",0.2,2.9,1.25,1.9),("crater_shard_sprout",-3.3,2.3,1.5,0.0),
 ("crater_shard_sprout",3.5,2.4,1.45,0.0),("crater_corrupted_roots",-5.9,3.6,1.0,0.7),
 ("crater_bone_ribs",-7.3,-0.4,0.95,1.9),("crater_teal_pool",7.4,-0.6,0.85,1.2)]:
    add(name,x,z,sc,rot)
for name,x,z,sc,rot in [
 ("crater_rim_rock",-7.2,-5.4,1.2,1.0),("crater_rim_rock",7.3,-5.6,1.25,2.8),
 ("crater_dead_tree_a",-2.6,-6.4,0.9,0.9),("crater_dead_tree_b",2.8,-6.5,0.95,2.0),
 ("crater_crystal_cluster_b",-5.4,-6.2,0.9,1.7),("crater_crystal_cluster_a",5.6,-6.3,0.9,0.6),
 ("crater_rock_tall_b",-0.4,-6.8,1.1,1.4),("crater_shard_leaning",-8.4,-3.4,0.95,2.6),
 ("crater_shard_leaning",8.5,-3.6,0.9,5.0),("crater_dead_bush",-8.6,-1.8,1.2,0.3),
 ("crater_dead_bush",8.7,-2.0,1.15,1.8),("crater_rubble",-7.8,1.2,1.2,0.5),
 ("crater_rubble",7.9,1.0,1.15,2.2)]:
    add(name,x,z,sc,rot)
# path-flank shard sprouts leading in
for z in (4.6,3.9):
    add("crater_shard_sprout",-0.9,z,1.3,0.0); add("crater_shards_small",1.0,z+0.3,1.25,abs(z))

FLAT={"crater_ground_ash","crater_ground_dead","crater_ground_cracked",
      "crater_ground_glowcrack","crater_teal_pool"}
def render(W=480,H=270,night=False,scale=24.5,items=None,ground=True,backdrop=True):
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
        for x,z in [(0.2,-1.3),(-2.7,0.9),(3.0,0.7),(-5.0,2.6),(5.2,2.8)]:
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
sheet=Image.new("RGB",(1152,720),(178,176,166)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
    mn,mx=m.bounds(); h=max(mx[1],0.25)
    sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],0.3),118/h)
    tile=render(W=192,H=160,scale=sc,items=[(m.name,0,0,1,0.5)],ground=False,backdrop=False)
    x0,y0=(i%6)*192,(i//6)*180
    sheet.paste(tile,(x0,y0))
    dr.text((x0+6,y0+162),f"{i+1} {m.name[7:]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
  "collision":{"type":"cylinder" if any(k in s["name"] for k in
      ("spire","cluster","leaning","rock","rim","tree","ribs","roots")) else "none_walkthrough",
      "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*0.7,3),"height_m":s["size_m"][1]},
  "lod1":"halve crystal sides 6->4, drop small shards/sprouts/pebbles; dead tree twigs depth-1; ground patches -> decal",
  "y_sort":"base origin y=0; proof lifts placements by crater ground_h, engine must snap to terrain"}
  for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":x,"z":z,"scale":sc,"rot":round(rot,3),
            "ground_y":round(ground_h(x,z),3)} for n,x,z,sc,rot in P],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"total tris",sum(s['tris'] for s in stats))
