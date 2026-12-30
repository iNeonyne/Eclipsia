#!/usr/bin/env python3
"""M2 env kit 2: fix envkit1 FAIL75 context (proof sparse, flat diamond, ground empty).
Reuses envkit1's 20 GLBs verbatim (parsed back for proof rendering), adds 10 new
ground-variation / density meshes. Denser clustered placement, varied ground,
S-curve path, contact shadows, distant treeline. Candidate only, QC75 bar.
Python GLBs, vertex colours, flat shading, metres +Y up base y=0 facing -Z.
No Blender/Marmor, no raw store art, no spend/publish/push/integration."""
import json, math, os, random, shutil, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC = os.path.join(WS, "m2envkit1")
OUT = os.path.join(WS, "m2envkit2")
os.makedirs(OUT, exist_ok=True)

def C(hexs): return tuple(int(hexs[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL = dict(trunk=C("#6B4A33"), trunk_d=C("#54382A"), cut=C("#C8B088"),
 leaf1=C("#5F7031"), leaf2=C("#71803A"), leaf3=C("#4E612E"), leaf4=C("#7E8A45"),
 pine1=C("#44582F"), moss=C("#6A7A3C"), moss_d=C("#57683A"),
 rock1=C("#8A8578"), rock2=C("#767165"), rock3=C("#98917F"),
 grass1=C("#77813C"), grass2=C("#667434"), grass3=C("#8A924C"),
 dirt=C("#7A6248"), dirt_d=C("#66503C"), dry=C("#97904F"), litter=C("#8A6F45"),
 litter_d=C("#71573A"), ground=C("#767C36"), ground_d=C("#666E31"),
 ground_l=C("#868A42"), path=C("#A79B7E"), path_d=C("#877E68"),
 cream=C("#E4D8B8"), cap=C("#A9705F"), stem_pale=C("#D8CBB2"))

class Mesh:
    def __init__(s,name): s.name=name; s.tris=[]
    def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
    def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
    def frustum(s,cx,cz,y0,y1,r0,r1,n,col,phase=0.0,squash=1.0,leanx=0.0,axis="y"):
        # axis y: vertical; axis x: lying log along X (cx,cz = centre, y0..y1 = x ends, r around)
        if axis=="y":
            bot=[(cx+r0*math.cos(phase+2*math.pi*i/n),y0,cz+r0*squash*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
            top=[(cx+leanx+r1*math.cos(phase+2*math.pi*i/n),y1,cz+r1*squash*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
            for i in range(n):
                j=(i+1)%n; s.quad(bot[i],bot[j],top[j],top[i],shade(col,0.92+0.13*((i*37)%5)/4))
            if r1>0.01:
                ctr=(cx+leanx,y1,cz)
                for i in range(n): s.tri(top[i],top[(i+1)%n],ctr,shade(col,1.06))
        else:
            cy=cz  # cz arg carries centre height for logs
            a=[(y0,cy+r0*math.sin(phase+2*math.pi*i/n),cx+r0*math.cos(phase+2*math.pi*i/n)) for i in range(n)]
            b=[(y1,cy+r1*math.sin(phase+2*math.pi*i/n),cx+r1*math.cos(phase+2*math.pi*i/n)) for i in range(n)]
            for i in range(n):
                j=(i+1)%n; s.quad(a[i],a[j],b[j],b[i],shade(col,0.9+0.15*((i*29)%5)/4))
            for ring,x in ((a,y0),(b,y1)):
                ctr=(x,cy,cx)
                for i in range(n): s.tri(ring[i],ring[(i+1)%n],ctr,PAL['cut'])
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
                j=(i+1)%n; f=0.82+0.30*(k/(rings-1)) if rings>1 else 1
                s.quad(pts[k][i],pts[k][j],pts[k+1][j],pts[k+1][i],shade(col,f*(0.95+0.1*((i+k)%3)/2)))
    def blade(s,x,z,h,w,col,lean=0.18,ang=0.0,y0=0.0):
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
    def disc(s,cx,cz,rx,rz,y,col,col2,seed,n=10):
        """Irregular flat ground patch: jittered ring fan + inner ring, slight dome."""
        r=random.Random(seed); outer=[]; inner=[]
        for i in range(n):
            th=2*math.pi*i/n; j=1+r.uniform(-0.22,0.22)
            outer.append((cx+rx*j*math.cos(th),y,cz+rz*j*math.sin(th)))
            j2=0.55+r.uniform(-0.1,0.1)
            inner.append((cx+rx*j2*math.cos(th+0.3),y+0.025,cz+rz*j2*math.sin(th+0.3)))
        ctr=(cx,y+0.04,cz)
        for i in range(n):
            j=(i+1)%n
            s.quad(outer[j],outer[i],inner[i],inner[j],shade(col,0.94+0.1*((i*31)%4)/3))
            s.tri(inner[j],inner[i],ctr,shade(col2,0.96+0.08*((i*17)%3)/2))
    def bounds(s):
        p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)

# ---- new ground-variation / density meshes ----
def ground_patch(name,col,col2,seed,rx=1.0,rz=0.75):
    m=Mesh(name); m.disc(0,0,rx,rz,0.012,col,col2,seed); return m
def leaf_litter():
    m=Mesh("env_leaf_litter"); m.disc(0,0,0.95,0.7,0.012,PAL['litter_d'],PAL['litter'],301)
    r=random.Random(302)
    for i in range(14):
        a=r.uniform(0,6.28); d=r.uniform(0.1,0.8)
        m.octa(math.cos(a)*d,0.05,math.sin(a)*d*0.7,0.09,[PAL['litter'],PAL['dry'],PAL['dirt']][i%3],ry=0.02)
    return m
def path_stones():
    m=Mesh("env_path_stones"); r=random.Random(311)
    for i,(x,z) in enumerate([(-0.15,-0.85),(0.18,-0.42),(-0.12,0.0),(0.16,0.42),(-0.14,0.85)]):
        m.blob(x,0.02,z,0.23,0.055,0.18,[PAL['rock1'],PAL['rock3'],PAL['rock2']][i%3],n=8,rings=3,jitter=0.18,seed=312+i)
    mn,_=m.bounds(); dy=max(0,-mn[1])
    m.tris=[(a+[0,dy,0],b+[0,dy,0],c+[0,dy,0],col) for a,b,c,col in m.tris]
    return m
def path_pebbles():
    m=Mesh("env_path_pebbles"); r=random.Random(321)
    for i in range(16):
        side=-1 if i%2 else 1; z=-0.95+1.9*(i//2)/7+r.uniform(-0.06,0.06)
        m.octa(side*r.uniform(0.42,0.58),0.045,z,r.uniform(0.06,0.11),
               [PAL['rock1'],PAL['rock2'],PAL['rock3']][i%3],ry=0.045)
    return m
def fern():
    m=Mesh("env_fern_clump"); r=random.Random(331)
    for i in range(9):
        a=2*math.pi*i/9+r.uniform(-0.2,0.2)
        m.blade(math.cos(a)*0.08,math.sin(a)*0.08,r.uniform(0.5,0.72),0.075,
                [PAL['leaf1'],PAL['leaf2'],PAL['grass2']][i%3],lean=0.75,ang=a)
    for i in range(5):
        a=r.uniform(0,6.28); m.blade(0,0,r.uniform(0.4,0.55),0.06,PAL['leaf4'],lean=0.35,ang=a)
    return m
def stump():
    m=Mesh("env_stump"); m.frustum(0,0,0,0.42,0.34,0.29,8,PAL['trunk'])
    m.frustum(0,0,0.42,0.46,0.29,0.27,8,PAL['cut'])
    for a in (0.4,2.4,4.4):  # roots
        m.blob(math.cos(a)*0.36,0.05,math.sin(a)*0.36,0.2,0.08,0.13,PAL['trunk_d'],n=6,rings=3,seed=int(a*10))
    m.blob(-0.18,0.44,0.1,0.16,0.05,0.12,PAL['moss'],n=6,rings=3,seed=345)
    return m
def fallen_log():
    m=Mesh("env_fallen_log")
    m.frustum(0,0.24,-0.95,0.95,0.24,0.19,8,PAL['trunk'],axis="x")
    m.blob(-0.3,0.47,0.05,0.42,0.07,0.16,PAL['moss'],n=7,rings=3,seed=351)
    m.blob(0.45,0.44,-0.06,0.3,0.06,0.13,PAL['moss_d'],n=7,rings=3,seed=352)
    for i,(x,z) in enumerate([(0.7,0.22),(-0.75,-0.2)]):
        m.octa(x,0.3,z,0.09,PAL['cap'],ry=0.04)
    return m
def mushrooms():
    m=Mesh("env_mushroom_cluster"); r=random.Random(361)
    for i in range(7):
        a=r.uniform(0,6.28); d=r.uniform(0,0.3); x,z=math.cos(a)*d,math.sin(a)*d
        h=r.uniform(0.14,0.3)
        m.frustum(x,z,0,h,0.035,0.028,6,PAL['stem_pale'])
        m.blob(x,h+0.02,z,r.uniform(0.09,0.15),0.06,r.uniform(0.09,0.15),
               PAL['cap'] if i%3 else PAL['cream'],n=6,rings=2,jitter=0.08,seed=362+i)
    return m

NEW=[ground_patch("env_ground_moss",shade(PAL['moss_d'],1.12),shade(PAL['moss'],1.05),271),
     ground_patch("env_ground_dirt",PAL['dirt_d'],PAL['dirt'],281,0.9,0.68),
     ground_patch("env_ground_drygrass",shade(PAL['dry'],0.92),PAL['dry'],291,1.05,0.8),
     leaf_litter(), path_stones(), path_pebbles(), fern(), stump(), fallen_log(), mushrooms()]

# ---- GLB write (new) + read (reused envkit1, verbatim copies) ----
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
    gltf={"asset":{"version":"2.0","generator":"m2_envkit2.py (Python, candidate)"},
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
    name=g["nodes"][0]["name"]; m=Mesh(name)
    for t in range(len(idx)//3):
        i0,i1,i2=idx[3*t:3*t+3]
        m.tris.append((pos[i0].astype(float),pos[i1].astype(float),pos[i2].astype(float),
                       tuple(float(x) for x in col[i0][:3])))
    return m

REUSED=[]
for fn in sorted(os.listdir(SRC)):
    if fn.endswith(".glb"):
        shutil.copyfile(os.path.join(SRC,fn), os.path.join(OUT,fn))
        REUSED.append(read_glb(os.path.join(SRC,fn)))
assert len(REUSED)==20, len(REUSED)
ALL=REUSED+NEW
by={m.name:m for m in ALL}

# ---- proof renderer: varied ground + shadows + clustered placements ----
def path_x(z): return 1.15*math.sin(z*0.42)  # S-curve path centre
def build_ground():
    # camera-aligned grid (u=xr, v=zr) so ground fills frame, no floating diamond
    g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(0.7),math.sin(0.7)
    def W(u,v): return (u*cy+v*sy, 0, -u*sy+v*cy)
    step=0.5; v=-12.5
    while v<4.0:
        u=-11.0
        while u<11.0:
            cx,_,cz=W(u+step/2,v+step/2)
            vv=0.5+0.5*math.sin(cx*0.5+cz*0.85)*math.sin(cz*0.65-cx*0.32)
            base=shade(PAL['ground'],0.94+0.10*vv)
            if vv>0.85: base=shade(PAL['ground_l'],0.98)
            if vv<0.12: base=shade(PAL['moss_d'],1.10)
            d=abs(cx-path_x(cz))
            if d<0.62 and cz>-4.6: base=shade(PAL['path'],0.98+0.08*((int(cx*2)*13+int(cz*2)*7)%4)/3)
            elif d<0.95 and cz>-5.4: base=shade(PAL['dirt'],1.04+0.06*((int(cx*2)+int(cz*2))%3)/2)
            col=shade(base,0.99+0.02*r.random())
            g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),col)
            u+=step
        v+=step
    return g

# placements: (name,x,z,scale,rot) — clustered, path kept clear, calm centre
P=[]
def add(name,x,z,sc=1.0,rot=0.0): P.append((name,x,z,sc,rot))
# back treeline (dense, layered)
for name,x,z,sc,rot in [("env_tree_pine_b",-6.6,-3.4,1.15,0.4),("env_tree_oak_a",-4.9,-3.0,1.05,0.3),
 ("env_tree_birch_c",-3.2,-3.5,1.0,2.0),("env_tree_round_d",-1.4,-3.1,1.0,0.8),
 ("env_tree_pine_b",0.6,-3.6,1.2,1.6),("env_tree_oak_a",2.6,-3.2,1.0,2.4),
 ("env_tree_birch_c",4.4,-3.5,1.05,0.9),("env_tree_pine_b",6.2,-3.1,1.1,2.9),
 ("env_tree_round_d",7.6,-2.6,0.95,1.4),("env_tree_oak_a",-7.8,-2.5,0.95,1.9)]:
    add(name,x,z,sc,rot)
# mid-left cluster
for name,x,z,sc,rot in [("env_bush_wide_c",-4.6,-1.2,1.1,0.2),("env_fern_clump",-3.7,-0.9,1.1,0.7),
 ("env_rock_a",-5.4,-0.5,1.0,0.7),("env_bush_a",-3.9,-1.9,1.0,1.2),("env_stump",-2.9,-1.4,1.0,0.5),
 ("env_mushroom_cluster",-2.55,-1.05,1.2,0.0),("env_grass_dense_c",-4.9,-1.8,1.4,0.3),
 ("env_flower_rose_b",-3.3,-0.45,1.4,0.0),("env_leaf_litter",-4.2,-1.1,1.3,0.6),
 ("env_ground_moss",-5.6,-1.7,1.2,0.2),("env_tree_pine_b",-6.3,-1.6,0.8,1.1)]:
    add(name,x,z,sc,rot)
# mid-right cluster
for name,x,z,sc,rot in [("env_bush_berry_b",4.3,-1.1,1.1,1.7),("env_rock_tall_b",5.5,-1.5,1.0,1.9),
 ("env_fern_clump",3.6,-0.7,1.15,2.1),("env_fallen_log",4.9,-0.35,1.0,0.5),
 ("env_bush_small_d",3.2,-1.8,1.1,2.4),("env_grass_tall_b",5.9,-0.6,1.3,1.0),
 ("env_flower_gold_c",3.9,-0.15,1.4,2.0),("env_ground_dirt",5.1,-1.2,1.15,0.9),
 ("env_leaf_litter",6.4,-1.9,1.2,1.8),("env_mushroom_cluster",5.35,0.05,1.1,0.0),
 ("env_tree_birch_c",6.9,-1.8,0.85,2.7)]:
    add(name,x,z,sc,rot)
# path: stepping stones + pebble edges along S-curve
for z in (-2.6,-0.75,1.1,2.95):
    add("env_path_stones",path_x(z),z,0.9,math.atan(1.15*0.42*math.cos(z*0.42)))
    add("env_path_pebbles",path_x(z),z,1.0,math.atan(1.15*0.42*math.cos(z*0.42)))
# path flanks: grass/flower clusters (grouped, not scattered singles)
for z,side in [(-2.2,-1),(-2.0,1),(-0.9,-1),(-0.6,1),(0.5,-1),(0.8,1),(1.9,-1),(2.2,1),(3.2,-1),(3.4,1)]:
    x=path_x(z)+side*1.35
    add("env_grass_a" if side<0 else "env_grass_dense_c",x,z,1.35,abs(z))
    add("env_grass_sparse_d",x+side*0.45,z+0.35,1.25,z)
for name,z,side in [("env_flower_cream_a",-1.5,-1),("env_flower_lilac_d",-1.2,1),
 ("env_flower_rose_b",0.15,1),("env_flower_gold_c",1.45,-1),("env_flower_cream_a",2.7,1),
 ("env_flower_lilac_d",3.0,-1)]:
    add(name,path_x(z)+side*1.5,z,1.45,abs(z)*2)
# foreground corners + ground variation patches
for name,x,z,sc,rot in [("env_bush_a",-5.2,1.6,1.15,0.9),("env_rock_flat_c",-4.2,2.2,1.1,0.1),
 ("env_fern_clump",-6.0,2.4,1.2,1.3),("env_grass_dense_c",-3.4,1.4,1.5,0.6),
 ("env_flower_rose_b",-4.7,2.9,1.5,0.4),("env_bush_wide_c",5.6,1.8,1.1,2.2),
 ("env_rock_bare_d",4.6,2.5,1.0,2.8),("env_grass_tall_b",6.5,2.7,1.4,0.2),
 ("env_flower_gold_c",5.0,3.3,1.5,1.1),("env_fern_clump",3.7,1.5,1.1,2.9),
 ("env_ground_drygrass",-2.6,0.6,1.2,0.4),("env_ground_moss",2.8,0.9,1.15,1.2),
 ("env_ground_dirt",-3.1,2.9,1.3,2.0),("env_ground_drygrass",3.3,3.1,1.1,0.8),
 ("env_leaf_litter",-6.2,0.4,1.3,2.5),("env_leaf_litter",6.6,0.5,1.25,0.3),
 ("env_ground_moss",-1.9,-2.3,1.4,0.7),("env_ground_drygrass",1.9,-2.4,1.35,1.9)]:
    add(name,x,z,sc,rot)

for name,x,z,sc,rot in [("env_tree_oak_a",-8.6,-2.8,0.95,0.6),("env_bush_wide_c",-7.6,0.6,1.1,1.4),
 ("env_fern_clump",-8.2,2.4,1.25,0.2),("env_grass_dense_c",-6.9,3.2,1.5,1.0),
 ("env_flower_lilac_d",-7.4,1.7,1.45,0.0),("env_tree_pine_b",8.8,-2.4,1.0,2.2),
 ("env_bush_berry_b",7.7,0.4,1.1,0.4),("env_fern_clump",8.3,2.2,1.2,1.6),
 ("env_grass_tall_b",7.0,3.3,1.45,0.8),("env_flower_cream_a",7.5,1.5,1.45,0.0),
 ("env_rock_a",-8.9,-0.6,1.0,1.8),("env_rock_flat_c",8.9,0.9,1.05,0.3)]:
    add(name,x,z,sc,rot)

for name,x,z,sc,rot in [("env_tree_pine_b",-6.8,-5.2,0.9,0.3),("env_bush_wide_c",-4.6,-4.8,1.0,1.1),
 ("env_tree_round_d",-2.2,-5.4,0.85,2.0),("env_bush_a",0.4,-4.9,1.0,0.5),
 ("env_tree_birch_c",2.8,-5.3,0.85,1.4),("env_bush_berry_b",5.0,-4.8,1.0,2.3),
 ("env_tree_pine_b",7.2,-5.2,0.9,1.0),("env_grass_dense_c",-5.8,-4.2,1.4,0.7),
 ("env_grass_a",3.9,-4.1,1.4,1.9),("env_ground_moss",-0.9,-4.4,1.3,0.4),
 ("env_ground_drygrass",6.1,-4.2,1.25,1.5)]:
    add(name,x,z,sc,rot)

FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter",
      "env_path_stones","env_path_pebbles"}
def render(W=480,H=270,night=False,scale=24.5,items=None,ground=True,backdrop=True):
    img=Image.new("RGB",(W,H),(34,44,62) if night else (166,186,176))
    dr=ImageDraw.Draw(img,"RGBA")
    cy,sy=math.cos(0.7),math.sin(0.7); pitch=0.62
    def proj(p):
        x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
        return (W/2+xr*scale, H*0.82-(y*math.cos(pitch)-zr*math.sin(pitch))*scale, zr)
    if backdrop:  # sky bands, distant hills + pine silhouettes (proof backdrop only)
        sky=[(150,176,172),(158,182,176),(166,188,180)] if not night else [(26,36,54),(30,42,60),(34,48,66)]
        for i,c in enumerate(sky): dr.rectangle([0,i*22,W,(i+1)*22],fill=c)
        hill=(96,116,92) if not night else (30,44,52)
        dr.polygon([(0,52),(70,30),(150,44),(235,24),(330,42),(420,28),(W,46),(W,72),(0,72)],fill=hill)
        pine=(74,96,72) if not night else (24,38,44)
        r=random.Random(99)
        for x in range(-10,W+10,17):
            h=r.uniform(16,30); base=66+r.uniform(-3,4)
            dr.polygon([(x-8,base),(x,base-h),(x+8,base)],fill=pine)
            dr.polygon([(x-6,base-h*0.45),(x,base-h*1.18),(x+6,base-h*0.45)],fill=pine)
    def shade_night(col,light):
        cc=shade(col,light*(0.42 if night else 1.0))
        if night: cc=tuple(min(1,cc[i]*[0.75,0.85,1.25][i]+[0.02,0.03,0.07][i]) for i in range(3))
        return tuple(int(x*255) for x in cc)
    def draw_mesh(mesh,ox,oz,sc,rot,collect):
        cr,sr=math.cos(rot),math.sin(rot)
        for a,b,c,col in mesh.tris:
            pts=[]
            for v in (a,b,c):
                x,z=v[0]*sc,v[2]*sc
                pts.append(np.array([ox+x*cr-z*sr, v[1]*sc, oz+x*sr+z*cr]))
            n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n)
            n=n/ln if ln>1e-9 else np.array([0,1,0.])
            light=max(0.38,0.55+0.55*max(0,n@np.array([-0.45,0.8,-0.4])))
            pr=[proj(p) for p in pts]
            collect.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],shade_night(col,light)))
    if ground:
        tris=[]; draw_mesh(build_ground(),0,0,1,0,tris)
        for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
        # contact shadows under non-flat placements
        for name,x,z,sc,rot in P:
            if name in FLAT: continue
            mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*0.5*sc
            px,py,_=proj((x+rad*0.35,0.02,z+rad*0.22))
            rx,ry=rad*scale*1.05,rad*scale*0.42
            dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(38,46,22,62 if not night else 44))
    tris=[]
    for name,x,z,sc,rot in (items if items is not None else P):
        draw_mesh(by[name],x,z,sc,rot,tris)
    for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
    if night:  # warm still-light pools (composite proof only)
        for x,z in [(-3.6,-0.6),(3.8,0.2)]:
            px,py,_=proj((x,0.5,z))
            for rr,a in [(38,18),(22,28),(10,48)]:
                dr.ellipse([px-rr,py-rr*0.45,px+rr,py+rr*0.45],fill=(255,176,92,a))
            dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,220,160,255))
    return img

# write new GLBs, verify all 30 parse
stats=[]
for m in ALL:
    p=os.path.join(OUT,m.name+".glb")
    if m in NEW: write_glb(m,p)
    chk=read_glb(p); assert len(chk.tris)==len(m.tris), m.name
    mn,mx=m.bounds()
    stats.append(dict(name=m.name,tris=len(m.tris),
        size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
        min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p),
        origin="reused envkit1 verbatim" if m in REUSED else "new envkit2"))
    print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])

day=render(); night=render(night=True)
day.save(os.path.join(OUT,"proof_scene_480x270_day.png"))
night.save(os.path.join(OUT,"proof_scene_480x270_night.png"))
# preview sheet: all 30, 6x5
sheet=Image.new("RGB",(1152,900),(196,204,190)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
    mn,mx=m.bounds(); h=max(mx[1],0.25)
    sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],0.3),118/h)
    tile=render(W=192,H=160,scale=sc,items=[(m.name,0,0,1,0.5)],ground=False,backdrop=False)
    x0,y0=(i%6)*192,(i//6)*180
    sheet.paste(tile,(x0,y0))
    tag="NEW " if m in NEW else ""
    dr.text((x0+6,y0+162),f"{i+1} {tag}{m.name[4:].replace(chr(95)+'cluster',chr(95)+'cl')} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
  "collision":{"type":"cylinder" if ("tree" in s["name"] or "rock" in s["name"]
      or s["name"] in ("env_stump","env_fallen_log")) else "none_walkthrough",
      "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(0.35 if "tree" in s["name"] else 0.8),3),
      "height_m":s["size_m"][1]},
  "lod1":"halve blob rings/segments; drop berries/petals/pebbles; grass/flower/fern -> crossed cards; ground patches -> decal",
  "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":x,"z":z,"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"total tris",sum(s['tris'] for s in stats))
