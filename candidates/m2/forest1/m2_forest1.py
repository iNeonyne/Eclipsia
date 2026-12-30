#!/usr/bin/env python3
"""M2 forest1 candidate: forest biome, Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 12 new canopy/undergrowth/shrine meshes.
Dense calm forest, S path to clearing shrine. Python GLBs vertex colours flat,
metres +Y base y=0 facing -Z. No raw/spend/publish/push/integration."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2forest1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#6B4A33"),trunk_d=C("#54382A"),cut=C("#C8B088"),leaf1=C("#5F7031"),leaf2=C("#71803A"),
 leaf3=C("#4E612E"),leaf4=C("#7E8A45"),pine=C("#44582F"),pine2=C("#52663A"),moss=C("#6A7A3C"),moss_d=C("#57683A"),
 rock1=C("#8A8578"),rock2=C("#767165"),rock3=C("#98917F"),grass1=C("#77813C"),grass2=C("#667434"),
 dirt=C("#7A6248"),dry=C("#97904F"),litter=C("#8A6F45"),ground=C("#7A803C"),ground_d=C("#687034"),
 ground_l=C("#8A9048"),path=C("#A79B7E"),cream=C("#E4D8B8"),cap=C("#A9705F"),berry=C("#8A5A6E"),
 crystal=C("#7FB3A8"),crystal_l=C("#A8D8CC"),gold=C("#C8A85A"),lantern=C("#E8C98A"),roof=C("#7A5A44"))
class Mesh:
 def __init__(s,name): s.name=name; s.tris=[]
 def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
 def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
 def frustum(s,cx,cz,y0,y1,r0,r1,n,col,phase=0.,leanx=0.):
  bot=[(cx+r0*math.cos(phase+2*math.pi*i/n),y0,cz+r0*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  top=[(cx+leanx+r1*math.cos(phase+2*math.pi*i/n),y1,cz+r1*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  for i in range(n):
   j=(i+1)%n; s.quad(bot[i],bot[j],top[j],top[i],shade(col,.9+.16*((i*37)%5)/4))
  if r1>.01:
   ctr=(cx+leanx,y1,cz)
   for i in range(n): s.tri(top[i],top[(i+1)%n],ctr,shade(col,1.06))
 def blob(s,cx,cy,cz,rx,ry,rz,col,n=8,rings=4,jitter=.13,seed=1):
  r=random.Random(seed); pts=[]
  for k in range(rings+1):
   phi=-math.pi/2+math.pi*k/rings; ring=[]
   for i in range(n):
    th=2*math.pi*i/n+(.35 if k%2 else 0); j=1+r.uniform(-jitter,jitter) if 0<k<rings else 1
    ring.append((cx+rx*j*math.cos(phi)*math.cos(th),cy+ry*math.sin(phi),cz+rz*j*math.cos(phi)*math.sin(th)))
   pts.append(ring)
  for k in range(rings):
   for i in range(n):
    j=(i+1)%n; f=.8+.32*k/max(1,rings-1)
    s.quad(pts[k][i],pts[k][j],pts[k+1][j],pts[k+1][i],shade(col,f*(.94+.12*((i+k)%3)/2)))
 def blade(s,x,z,h,w,col,lean=.2,ang=0.,y0=0.):
  dx,dz=math.cos(ang),math.sin(ang); px,pz=-dz,dx
  b1=(x-px*w,y0,z-pz*w); b2=(x+px*w,y0,z+pz*w)
  m1=(x-px*w*.6+dx*lean*h*.4,y0+h*.55,z-pz*w*.6+dz*lean*h*.4)
  m2=(x+px*w*.6+dx*lean*h*.4,y0+h*.55,z+pz*w*.6+dz*lean*h*.4)
  tip=(x+dx*lean*h,y0+h,z+dz*lean*h)
  s.quad(b1,b2,m2,m1,shade(col,.9)); s.tri(m1,m2,tip,shade(col,1.08))
  s.quad(b2,b1,m1,m2,shade(col,.8)); s.tri(m2,m1,tip,shade(col,.95))
 def octa(s,cx,cy,cz,r,col,ry=None):
  ry=ry or r; t=(cx,cy+ry,cz); b=(cx,cy-ry,cz)
  eq=[(cx+r,cy,cz),(cx,cy,cz+r),(cx-r,cy,cz),(cx,cy,cz-r)]
  for i in range(4):
   s.tri(eq[i],eq[(i+1)%4],t,shade(col,1.06)); s.tri(eq[(i+1)%4],eq[i],b,shade(col,.8))
 def box(s,cx,cy,cz,sx,sy,sz,col,rot=0.):
  cr,sr=math.cos(rot),math.sin(rot); pts=[]
  for dy in (-sy/2,sy/2):
   for dx,dz in ((-sx/2,-sz/2),(sx/2,-sz/2),(sx/2,sz/2),(-sx/2,sz/2)):
    pts.append((cx+dx*cr-dz*sr,cy+dy,cz+dx*sr+dz*cr))
  faces=[(0,1,2,3,.78),(4,7,6,5,1.08),(0,4,5,1,.92),(1,5,6,2,.85),(2,6,7,3,.98),(3,7,4,0,.88)]
  for a,b,c,d,f in faces: s.quad(pts[a],pts[b],pts[c],pts[d],shade(col,f))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
def trunk(m,h,r=.22,lean=.15):
 m.frustum(0,0,0,h,r,r*.62,8,PAL['trunk'],leanx=lean)
 for a in (.4,2.3,4.2): m.blob(math.cos(a)*r*1.5,.07,math.sin(a)*r*1.5,.28,.09,.16,PAL['trunk_d'],n=6,rings=3,seed=int(a*10)+3)
def canopy_a():
 m=Mesh("forest_tree_canopy_a"); trunk(m,2.6,.26,.2)
 for cx,cy,cz,rx,ry,c,sd in [(0.2,3.6,0,1.55,1.0,PAL['leaf3'],11),(-.9,3.15,.25,1.0,.75,PAL['leaf1'],12),
  (1.25,3.2,-.2,1.05,.8,PAL['leaf2'],13),(.25,4.45,0,1.05,.75,PAL['leaf4'],14),(-.35,2.85,-.55,.8,.6,PAL['leaf1'],15)]:
  m.blob(cx,cy,cz,rx,ry,rx*.85,c,seed=sd)
 return m
def weeping():
 m=Mesh("forest_tree_weeping_b"); trunk(m,2.2,.2,-.15)
 m.blob(-.15,3.25,0,1.25,.72,1.05,PAL['leaf2'],seed=21)
 r=random.Random(22)
 for i in range(16):
  a=2*math.pi*i/16+r.uniform(-.12,.12); x=-.15+math.cos(a)*1.12; z=math.sin(a)*.92
  m.blade(x,z,-r.uniform(.9,1.45),.11,[PAL['leaf1'],PAL['leaf4'],PAL['leaf3']][i%3],lean=.28,ang=a,y0=3.15)
 # blade negative h hangs down; ok geometry
 return m
def pine_cluster():
 m=Mesh("forest_tree_pine_cluster_c")
 for x,z,h,sd in [(-.75,.15,3.5,31),(.15,-.3,4.3,32),(.85,.35,3.0,33)]:
  m.frustum(x,z,0,h*.32,.16,.11,7,PAL['trunk'])
  for k in range(3):
   y0=h*(.28+.22*k); rr=.95-.26*k
   m.frustum(x,z,y0,y0+h*.3,rr,rr*.28,8,PAL['pine'] if k%2==0 else PAL['pine2'],phase=sd+k)
 return m
def sapling():
 m=Mesh("forest_sapling_d"); trunk(m,1.15,.09,.08)
 m.blob(.1,1.55,0,.52,.48,.45,PAL['leaf4'],seed=41); m.blob(-.3,1.28,.18,.34,.3,.3,PAL['leaf2'],seed=42)
 return m
def bramble():
 m=Mesh("forest_bramble_e"); r=random.Random(51)
 for i in range(7):
  a=r.uniform(0,6.28); d=r.uniform(.1,.55)
  m.blob(math.cos(a)*d,r.uniform(.32,.55),math.sin(a)*d*.8,r.uniform(.38,.55),.34,.36,
   [PAL['leaf3'],PAL['leaf1'],PAL['moss_d']][i%3],n=7,rings=3,seed=52+i)
 for i in range(12):
  a=r.uniform(0,6.28); d=r.uniform(.25,.75); m.octa(math.cos(a)*d,r.uniform(.35,.75),math.sin(a)*d*.7,.055,PAL['berry'])
 return m
def thicket():
 m=Mesh("forest_thicket_f")
 for x,z,sd in [(-.55,0,61),(0,.22,62),(.55,-.05,63)]:
  m.blob(x,.62,z,.62,.58,.52,PAL['leaf1'] if sd%2 else PAL['leaf3'],seed=sd)
  m.blob(x+.18,1.08,z-.12,.42,.36,.36,PAL['leaf4'],seed=sd+9)
 return m
def fern_tall():
 m=Mesh("forest_fern_tall_g"); r=random.Random(71)
 for i in range(13):
  a=2*math.pi*i/13+r.uniform(-.15,.15)
  m.blade(math.cos(a)*.1,math.sin(a)*.1,r.uniform(.85,1.15),.1,[PAL['leaf1'],PAL['leaf2'],PAL['grass1']][i%3],lean=.72,ang=a)
 for i in range(6):
  m.blade(0,0,r.uniform(.65,.9),.08,PAL['leaf4'],lean=.32,ang=r.uniform(0,6.28))
 return m
def ivy_rock():
 m=Mesh("forest_ivy_rock_h"); m.blob(0,.48,0,.78,.55,.62,PAL['rock2'],n=8,rings=4,jitter=.2,seed=81)
 m.blob(-.25,.88,.18,.5,.22,.42,PAL['moss'],n=7,rings=3,seed=82)
 m.blob(.42,.62,-.3,.38,.28,.32,PAL['leaf3'],n=7,rings=3,seed=83)
 r=random.Random(84)
 for i in range(8): m.octa(r.uniform(-.6,.6),r.uniform(.55,1.0),r.uniform(-.45,.45),.09,PAL['leaf4'],ry=.04)
 return m
def shrine():
 m=Mesh("forest_shrine_i")
 m.box(0,.14,0,1.7,.28,1.15,PAL['rock2']); m.box(0,.36,0,1.4,.18,.92,PAL['rock1'])
 for x in (-.58,.58): m.box(x,1.05,-.28,.22,1.25,.22,PAL['rock3'])
 m.box(0,1.78,-.28,1.55,.2,.34,PAL['rock2'])
 # gable roof slabs
 m.box(-.42,2.02,-.28,.95,.12,.62,PAL['roof'],rot=0); m.box(.42,2.02,-.28,.95,.12,.62,PAL['roof'])
 # tilt illusion: ridge beam + shingle strips
 m.box(0,2.16,-.28,1.75,.12,.18,PAL['trunk_d'])
 for x in (-.6,-.3,0,.3,.6): m.box(x,1.94,.02,.24,.07,.08,PAL['roof'])
 m.box(0,.72,-.18,.72,.55,.5,PAL['rock2'])  # altar
 m.octa(0,1.32,-.18,.24,PAL['crystal'],ry=.42); m.octa(0,1.32,-.18,.13,PAL['crystal_l'],ry=.28)
 for x in (-.78,.78):
  m.frustum(x,.42,0,.78,.06,.045,6,PAL['trunk_d'])
  m.box(x,.92,.42,.2,.26,.2,PAL['lantern']); m.box(x,1.1,.42,.28,.07,.28,PAL['roof'])
 m.blob(-.62,.5,.34,.3,.12,.24,PAL['moss'],n=6,rings=3,seed=91)
 m.blob(.66,.48,.3,.26,.1,.2,PAL['moss_d'],n=6,rings=3,seed=92)
 return m
def lantern_pair():
 m=Mesh("forest_lantern_pair_j")
 for x in (-.55,.55):
  m.frustum(x,0,0,1.05,.07,.05,7,PAL['trunk'])
  m.box(x,1.2,0,.24,.32,.24,PAL['lantern']); m.frustum(x,0,1.36,1.56,.22,.03,6,PAL['roof'])
  m.blob(x,.06,0,.24,.07,.2,PAL['moss'],n=6,rings=2,seed=int(x*10)+99)
 return m
def clearing_ring():
 m=Mesh("forest_clearing_ring_k"); r=random.Random(101)
 for i in range(12):
  a=2*math.pi*i/12; x,z=math.cos(a)*1.15,math.sin(a)*.9
  if i%3==0: m.blob(x,.14,z,.2,.16,.17,PAL['rock1'],n=6,rings=3,seed=102+i)
  elif i%3==1:
   m.frustum(x,z,0,.22,.04,.03,6,PAL['cream']); m.blob(x,.28,z,.13,.07,.13,PAL['cap'],n=6,rings=2,seed=120+i)
  else: m.octa(x,.1,z,.11,PAL['crystal'],ry=.18)
 return m
def root_arch():
 m=Mesh("forest_root_arch_l")
 for side in (-1,1):
  for k in range(4):
   t=k/3; x=side*(1.05-.75*t); y=.15+1.45*t
   m.blob(x,y,0,.24-.05*t,.3,.2,PAL['trunk'] if k%2==0 else PAL['trunk_d'],n=6,rings=3,seed=131+int(side>0)*10+k)
 m.blob(0,1.78,0,.55,.24,.22,PAL['trunk'],n=7,rings=3,seed=145)
 for x,c in [(-.55,PAL['leaf1']),(0,PAL['leaf4']),(.55,PAL['leaf2'])]:
  m.blob(x,2.02,0,.48,.32,.4,c,n=7,rings=3,seed=int(x*10)+150)
 for i,x in enumerate((-.35,0,.35)): m.blade(x,.12,-.55,.06,PAL['leaf4'],lean=.15,ang=1.57,y0=1.72)
 return m
NEW=[canopy_a(),weeping(),pine_cluster(),sapling(),bramble(),thicket(),fern_tall(),ivy_rock(),shrine(),lantern_pair(),clearing_ring(),root_arch()]
def write_glb(mesh,path):
 pos=[];nor=[];col=[];idx=[]
 for a,b,c,cl in mesh.tris:
  n=np.cross(b-a,c-a); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.]); base=len(pos)//3
  for v in (a,b,c): pos+=list(map(float,v)); nor+=list(map(float,n)); col+=[*cl,1.]
  idx+=[base,base+1,base+2]
 pos=np.array(pos,np.float32);nor=np.array(nor,np.float32);col=np.array(col,np.float32);idx=np.array(idx,np.uint32)
 blobs=[pos.tobytes(),nor.tobytes(),col.tobytes(),idx.tobytes()]; views=[];off=0
 for bl in blobs:
  views.append({"buffer":0,"byteOffset":off,"byteLength":len(bl)}); off+=len(bl)
  if off%4: off+=4-off%4
 binbuf=b""
 for bl in blobs: binbuf+=bl; binbuf+=b"\x00"*((-len(binbuf))%4)
 p3=pos.reshape(-1,3)
 gltf={"asset":{"version":"2.0","generator":"m2_forest1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
  "nodes":[{"mesh":0,"name":mesh.name}],
  "meshes":[{"name":mesh.name,"primitives":[{"attributes":{"POSITION":0,"NORMAL":1,"COLOR_0":2},"indices":3,"material":0,"mode":4}]}],
  "materials":[{"name":"vertex_colour_muted","pbrMetallicRoughness":{"baseColorFactor":[1,1,1,1],"metallicFactor":0,"roughnessFactor":.95},"doubleSided":True}],
  "accessors":[{"bufferView":0,"componentType":5126,"count":len(p3),"type":"VEC3","min":p3.min(0).tolist(),"max":p3.max(0).tolist()},
   {"bufferView":1,"componentType":5126,"count":len(p3),"type":"VEC3"},
   {"bufferView":2,"componentType":5126,"count":len(p3),"type":"VEC4"},
   {"bufferView":3,"componentType":5125,"count":len(idx),"type":"SCALAR"}],
  "bufferViews":views,"buffers":[{"byteLength":len(binbuf)}]}
 js=json.dumps(gltf,separators=(",",":")).encode(); js+=b" "*((-len(js))%4)
 total=12+8+len(js)+8+len(binbuf)
 with open(path,"wb") as f:
  f.write(struct.pack("<III",0x46546C67,2,total)); f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
  f.write(struct.pack("<II",len(binbuf),0x004E4942)); f.write(binbuf)
def read_glb(path):
 d=open(path,"rb").read(); magic,ver,total=struct.unpack("<III",d[:12]); assert magic==0x46546C67 and total==len(d),path
 jl,jt=struct.unpack("<II",d[12:20]); g=json.loads(d[20:20+jl]); off=20+jl; bl,bt=struct.unpack("<II",d[off:off+8]); binbuf=d[off+8:off+8+bl]
 def acc(i,dt,n):
  a=g["accessors"][i]; v=g["bufferViews"][a["bufferView"]]
  arr=np.frombuffer(binbuf,dtype=dt,count=a["count"]*n,offset=v.get("byteOffset",0))
  return arr.reshape(a["count"],n) if n>1 else arr
 pos=acc(0,np.float32,3); col=acc(2,np.float32,4); idx=acc(3,np.uint32,1)
 m=Mesh(g["nodes"][0]["name"])
 for t in range(len(idx)//3):
  i0,i1,i2=idx[3*t:3*t+3]
  m.tris.append((pos[i0].astype(float),pos[i1].astype(float),pos[i2].astype(float),tuple(float(x) for x in col[i0][:3])))
 return m
REUSED=[]
for fn in sorted(os.listdir(SRC)):
 if fn.endswith(".glb"):
  shutil.copyfile(os.path.join(SRC,fn),os.path.join(OUT,fn)); REUSED.append(read_glb(os.path.join(SRC,fn)))
assert len(REUSED)==30
ALL=REUSED+NEW; by={m.name:m for m in ALL}
def path_x(z): return .9*math.sin(z*.45)+.35
def build_ground():
 g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.5; v=-12.5
 while v<4:
  u=-11
  while u<11:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.55+cz*.8)*math.sin(cz*.6-cx*.35)
   base=shade(PAL['ground'],.9+.14*vv)
   if vv>.85: base=shade(PAL['ground_l'],.95)
   if vv<.14: base=shade(PAL['moss_d'],1.05)
   # clearing around shrine (0.35,-1.7)
   dc=math.hypot(cx-.35,(cz+1.7)*1.25)
   if dc<1.9: base=shade(PAL['dry'],.92+.08*vv)
   d=abs(cx-path_x(cz))
   if d<.55 and cz>-3.4: base=shade(PAL['path'],.95+.08*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   elif d<.85 and cz>-4: base=shade(PAL['dirt'],1.02)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
# dense back + side forest walls (calm clearing centre)
for n,x,z,sc,rot in [("forest_tree_pine_cluster_c",-6.8,-3.6,1.1,.4),("forest_tree_canopy_a",-4.7,-3.3,1.,.3),
 ("env_tree_oak_a",-2.7,-3.7,1.05,1.2),("forest_tree_weeping_b",-1.,-3.5,.95,2.),("env_tree_pine_b",.9,-3.8,1.15,1.),
 ("forest_tree_canopy_a",2.8,-3.4,.95,2.2),("env_tree_birch_c",4.6,-3.6,1.,.8),("forest_tree_pine_cluster_c",6.4,-3.4,1.05,1.8),
 ("env_tree_round_d",7.9,-2.9,.95,1.4),("forest_tree_canopy_a",-8.2,-2.7,.9,1.7),
 ("forest_tree_weeping_b",-6.9,-1.6,.9,.6),("env_tree_pine_b",-7.6,-.4,1.,2.4),("forest_thicket_f",-6.2,-.7,1.1,.3),
 ("forest_tree_canopy_a",7.8,-1.8,.88,2.6),("env_tree_oak_a",8.1,-.3,.95,.9),("forest_thicket_f",6.3,-.6,1.1,1.9),
 ("forest_bramble_e",-5.6,.6,1.1,.8),("forest_bramble_e",5.7,.7,1.1,2.1),
 ("env_tree_pine_b",-6.5,-5.4,.95,.3),("forest_tree_canopy_a",-3.8,-5.6,.9,1.1),("env_tree_round_d",-.8,-5.7,.9,2.),
 ("forest_tree_pine_cluster_c",2.2,-5.6,.95,.7),("env_tree_birch_c",5.2,-5.5,.9,1.5),("env_tree_pine_b",7.6,-5.3,.95,2.3)]:
 add(n,x,z,sc,rot)
# clearing + shrine hero
add("forest_shrine_i",.35,-2.05,1.5,0); add("forest_clearing_ring_k",.35,-1.15,1.15,.2)
add("forest_lantern_pair_j",.35,-.55,1.,0); add("forest_root_arch_l",path_x(.9),.9,1.,.15)
# undergrowth clusters flanking path/clearing
for n,x,z,sc,rot in [("forest_fern_tall_g",-2.6,-1.6,1.1,.4),("forest_ivy_rock_h",-3.6,-.9,1.,.9),
 ("forest_bramble_e",-2.9,-.3,1.,1.6),("env_fern_clump",-1.9,-2.4,1.2,.7),("forest_sapling_d",-3.3,-2.3,1.,.2),
 ("env_mushroom_cluster",-2.2,-.9,1.2,0),("forest_fern_tall_g",3.1,-1.7,1.1,2.2),("forest_ivy_rock_h",4.1,-1.,1.,2.),
 ("forest_thicket_f",3.4,-.3,1.,.5),("forest_sapling_d",2.6,-2.5,1.05,1.1),("env_bush_berry_b",4.5,-2.2,1.1,1.7),
 ("env_fallen_log",4.8,.1,1.,.5),("env_stump",-4.5,.2,1.,.5),("env_rock_tall_b",-5.2,-1.7,1.,1.4),
 ("forest_sapling_d",-4.9,1.5,1.1,.8),("forest_sapling_d",5.1,1.7,1.1,2.4)]:
 add(n,x,z,sc,rot)
for z in (-2.2,-.5,1.2,2.9):
 add("env_path_stones",path_x(z),z,.9,math.atan(.9*.45*math.cos(z*.45)))
 add("env_path_pebbles",path_x(z),z,1.,math.atan(.9*.45*math.cos(z*.45)))
for z,side in [(-1.8,-1),(-1.5,1),(-.4,-1),(0,1),(1.4,-1),(1.8,1),(2.7,-1),(3.1,1)]:
 x=path_x(z)+side*1.3
 add("env_grass_dense_c" if side<0 else "env_grass_a",x,z,1.35,abs(z))
 add("forest_fern_tall_g" if int(abs(z)*10)%2 else "env_fern_clump",x+side*.55,z+.3,.95,z)
for n,z,side in [("env_flower_cream_a",-1.1,-1),("env_flower_lilac_d",-.8,1),("env_flower_rose_b",.5,1),
 ("env_flower_gold_c",1.9,-1),("env_flower_cream_a",3.,1)]:
 add(n,path_x(z)+side*1.45,z,1.4,abs(z)*2)
for n,x,z,sc,rot in [("env_bush_wide_c",-5.4,2.2,1.1,.9),("forest_fern_tall_g",-6.3,3.,1.1,1.3),
 ("env_grass_dense_c",-3.8,2.6,1.5,.6),("env_flower_rose_b",-4.8,3.4,1.5,.4),("env_bush_a",5.8,2.4,1.1,2.2),
 ("forest_bramble_e",6.6,3.1,1.05,.7),("env_grass_tall_b",4.2,3.2,1.4,.2),("env_leaf_litter",-3.,.9,1.3,.6),
 ("env_leaf_litter",3.6,.9,1.25,1.8),("env_ground_moss",-2.4,1.8,1.2,.3),("env_ground_moss",2.9,2.,1.15,1.2),
 ("env_ground_drygrass",-5.9,-2.5,1.2,.8),("env_ground_drygrass",6.,-2.6,1.2,1.6),
 ("env_bush_wide_c",-7.8,.9,1.1,1.4),("env_bush_berry_b",7.9,1.,1.1,.4),("forest_fern_tall_g",-8.3,2.6,1.1,.2),
 ("forest_fern_tall_g",8.4,2.7,1.1,1.6)]:
 add(n,x,z,sc,rot)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles","forest_clearing_ring_k"}
def render(W=480,H=270,night=False,scale=24.5,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(30,42,58) if night else (158,180,168)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.82-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
 if backdrop:
  sky=[(142,168,164),(150,176,170),(158,182,174)] if not night else [(24,34,52),(28,40,58),(32,46,64)]
  for i,c in enumerate(sky): dr.rectangle([0,i*20,W,(i+1)*20],fill=c)
  hill=(88,108,86) if not night else (28,42,50)
  dr.polygon([(0,50),(80,28),(170,42),(260,22),(350,40),(430,26),(W,44),(W,70),(0,70)],fill=hill)
  pine=(66,88,66) if not night else (22,36,42); r=random.Random(99)
  for x in range(-10,W+10,15):
   h=r.uniform(18,34); base=64+r.uniform(-3,4)
   dr.polygon([(x-8,base),(x,base-h),(x+8,base)],fill=pine)
   dr.polygon([(x-6,base-h*.45),(x,base-h*1.18),(x+6,base-h*.45)],fill=pine)
 def sn(col,light):
  cc=shade(col,light*(.4 if night else 1.))
  if night: cc=tuple(min(1,cc[i]*[.72,.85,1.3][i]+[.015,.03,.07][i]) for i in range(3))
  return tuple(int(x*255) for x in cc)
 def draw(mesh,ox,oz,sc,rot,collect):
  cr,sr=math.cos(rot),math.sin(rot)
  for a,b,c,col in mesh.tris:
   pts=[]
   for v in (a,b,c):
    x,z=v[0]*sc,v[2]*sc; pts.append(np.array([ox+x*cr-z*sr,v[1]*sc,oz+x*sr+z*cr]))
   n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.])
   light=max(.36,.55+.55*max(0,n@np.array([-.45,.8,-.4]))); pr=[proj(p) for p in pts]
   collect.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],sn(col,light)))
 if ground:
  tris=[]; draw(build_ground(),0,0,1,0,tris)
  for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
  for name,x,z,sc,rot in P:
   if name in FLAT: continue
   mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*.42*sc
   px,py,_=proj((x+rad*.35,.02,z+rad*.22)); rx,ry=rad*scale,rad*scale*.4
   dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(34,44,20,66 if not night else 46))
 tris=[]
 for name,x,z,sc,rot in (items if items is not None else P): draw(by[name],x,z,sc,rot,tris)
 for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
 if night:
  for x,z,rr0 in [(.35,-1.9,46),(.35,-.55,30)]:
   px,py,_=proj((x,.7,z))
   for rr,a in [(rr0,16),(rr0*.6,26),(rr0*.28,46)]:
    dr.ellipse([px-rr,py-rr*.45,px+rr,py+rr*.45],fill=(255,176,92,a))
   dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,224,170,255))
  px,py,_=proj((.35,1.5,-2.05)); dr.ellipse([px-7,py-7,px+7,py+7],fill=(168,216,204,90))
 return img
stats=[]
for m in ALL:
 p=os.path.join(OUT,m.name+".glb")
 if m in NEW: write_glb(m,p)
 chk=read_glb(p); assert len(chk.tris)==len(m.tris),m.name
 mn,mx=m.bounds()
 stats.append(dict(name=m.name,tris=len(m.tris),size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
  min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p),
  origin="reused envkit2 verbatim" if m in REUSED else "new forest1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,1260),(190,198,184)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
 mn,mx=m.bounds(); h=max(mx[1],.25); sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],.3),116/h)
 tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,.5)],ground=False,backdrop=False)
 x0,y0=(i%6)*192,(i//6)*180; sheet.paste(tile,(x0,y0))
 dr.text((x0+5,y0+160),f"{i+1} {'NEW ' if m in NEW else ''}{m.name[:24]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","shrine","thicket","bramble","ivy","arch")) or s["name"] in ("env_stump","env_fallen_log") else "none_walkthrough",
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .75),3),"height_m":s["size_m"][1]},
 "anchors":{"shrine_crystal":[0,1.32,-.18],"shrine_lantern_l":[-.78,.92,.42],"shrine_lantern_r":[.78,.92,.42]} if s["name"]=="forest_shrine_i" else {},
 "lod1":"halve blob rings/segments; drop berries/leaves/pebbles; fern/grass -> crossed cards; canopy -> 2 blobs",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":x,"z":z,"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"total tris",sum(s['tris'] for s in stats))
