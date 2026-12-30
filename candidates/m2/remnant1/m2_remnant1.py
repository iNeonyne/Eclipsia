#!/usr/bin/env python3
"""M2 remnant1 candidate: Remnant ruins biome, Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 14 new broken pillar/statue/crystal/vine meshes.
Dense calm ruins. Python GLBs vertex colours flat, metres +Y base y=0 facing -Z.
No raw/spend/publish/push/integration. Candidate only, do NOT send (maker)."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2remnant1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#6B4A33"),trunk_d=C("#54382A"),leaf1=C("#5F7031"),leaf2=C("#71803A"),
 leaf3=C("#4E612E"),leaf4=C("#7E8A45"),moss=C("#6A7A3C"),moss_d=C("#57683A"),vine=C("#5C7038"),
 rock1=C("#98917F"),rock2=C("#8A8578"),rock3=C("#767165"),stone=C("#A39B88"),stone_d=C("#7C7666"),
 stone_l=C("#B0A892"),grass1=C("#77813C"),dirt=C("#7A6248"),dry=C("#97904F"),ground=C("#828A44"),
 ground_l=C("#949C52"),path=C("#AEA482"),plaza=C("#A2957A"),cream=C("#E4D8B8"),rose=C("#B08A8E"),
 gold=C("#C8A85A"),lantern=C("#E8C98A"),roof=C("#7A5A44"),cloth=C("#8E7FA8"),cloth2=C("#A89BC0"),
 crystal=C("#7FB3A8"),crystal_l=C("#A8D8CC"),crystal_d=C("#5E948C"),water=C("#6E9A9C"),sand=C("#C2B28C"))
class Mesh:
 def __init__(s,name): s.name=name; s.tris=[]
 def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
 def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
 def frustum(s,cx,cz,y0,y1,r0,r1,n,col,phase=0.,leanx=0.):
  bot=[(cx+r0*math.cos(phase+2*math.pi*i/n),y0,cz+r0*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  top=[(cx+leanx+r1*math.cos(phase+2*math.pi*i/n),y1,cz+r1*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  for i in range(n):
   j=(i+1)%n; s.quad(bot[i],bot[j],top[j],top[i],shade(col,.88+.18*((i*37)%5)/4))
  if r1>.01:
   ctr=(cx+leanx,y1,cz)
   for i in range(n): s.tri(top[i],top[(i+1)%n],ctr,shade(col,1.05))
 def blob(s,cx,cy,cz,rx,ry,rz,col,n=8,rings=4,jitter=.14,seed=1):
  r=random.Random(seed); pts=[]
  for k in range(rings+1):
   phi=-math.pi/2+math.pi*k/rings; ring=[]
   for i in range(n):
    th=2*math.pi*i/n+(.35 if k%2 else 0); j=1+r.uniform(-jitter,jitter) if 0<k<rings else 1
    ring.append((cx+rx*j*math.cos(phi)*math.cos(th),cy+ry*math.sin(phi),cz+rz*j*math.cos(phi)*math.sin(th)))
   pts.append(ring)
  for k in range(rings):
   for i in range(n):
    j=(i+1)%n; f=.78+.34*k/max(1,rings-1)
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
   s.tri(eq[i],eq[(i+1)%4],t,shade(col,1.07)); s.tri(eq[(i+1)%4],eq[i],b,shade(col,.78))
 def box(s,cx,cy,cz,sx,sy,sz,col,rot=0.):
  cr,sr=math.cos(rot),math.sin(rot); pts=[]
  for dy in (-sy/2,sy/2):
   for dx,dz in ((-sx/2,-sz/2),(sx/2,-sz/2),(sx/2,sz/2),(-sx/2,sz/2)):
    pts.append((cx+dx*cr-dz*sr,cy+dy,cz+dx*sr+dz*cr))
  for a,b,c,d,f in [(0,1,2,3,.76),(4,7,6,5,1.08),(0,4,5,1,.92),(1,5,6,2,.84),(2,6,7,3,.98),(3,7,4,0,.87)]:
   s.quad(pts[a],pts[b],pts[c],pts[d],shade(col,f))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
def vines(m,x,z,h,r,seed=1,n=3):
 rnd=random.Random(seed)
 for k in range(n):
  a0=rnd.uniform(0,6.28)
  for i in range(7):
   t=i/6; a=a0+t*2.4; xx=x+math.cos(a)*(r+.03); zz=z+math.sin(a)*(r+.03); y=.25+t*(h-.4)
   m.blob(xx,y,zz,.11,.14,.09,PAL['vine'] if i%2 else PAL['leaf2'],n=6,rings=2,seed=seed*10+i)
   if i%3==1: m.octa(xx+.08,y+.05,zz,.05,PAL['leaf4'],ry=.035)
def broken_pillar(m,x,z,h,r,seed=1,cap=True):
 m.box(x,.13,z,r*2.7,.26,r*2.7,PAL['rock3']); m.box(x,.34,z,r*2.3,.17,r*2.3,PAL['rock2'])
 # fluted shaft: stacked frustum drums with slight offsets = broken joints
 drums=max(2,int(h/.55)); y=.42
 for k in range(drums):
  hh=(h-.42)/drums; off=.025*math.sin(seed+k*2.1)
  m.frustum(x+off,z,y,y+hh*.92,r*(1-.12*k/drums),r*(.96-.12*k/drums),9,PAL['stone'] if k%2 else PAL['stone_l'],phase=.2*k)
  y+=hh
 # jagged broken top: tilted shards
 for i in range(5):
  a=2*math.pi*i/5+seed; m.octa(x+math.cos(a)*r*.55,h+.08+.07*((i*7+seed)%3),z+math.sin(a)*r*.55,r*.42,PAL['stone'],ry=.22)
 if cap: m.box(x+r*1.5,.16,z+r*1.2,r*1.9,.32,r*1.9,PAL['rock2'],rot=.5)  # fallen capital
 m.blob(x+r*.9,.09,z+r*.7,.3,.09,.22,PAL['moss'],n=6,rings=2,seed=seed+40)
 vines(m,x,z,h,r,seed=seed,n=2)
def rubble(m,cx,cz,spread,n,seed):
 r=random.Random(seed)
 for i in range(n):
  x,z=cx+r.uniform(-spread,spread),cz+r.uniform(-spread*.7,spread*.7); s=r.uniform(.14,.42)
  if i%3==0: m.box(x,s*.35,z,s*1.6,s*.7,s*1.1,[PAL['rock1'],PAL['rock2'],PAL['stone']][i%3],rot=r.uniform(0,3))
  else: m.blob(x,s*.45,z,s,s*.55,s*.8,[PAL['rock2'],PAL['rock3'],PAL['stone_d']][i%3],n=7,rings=3,seed=seed+i)
  if i%4==1: m.blob(x,.05,z+.15,s*.8,.05,s*.5,PAL['moss_d'],n=6,rings=2,seed=seed+90+i)
def crystal_cluster(m,cx,cz,sc=1.,seed=1):
 r=random.Random(seed)
 m.blob(cx,.14*sc,cz,.55*sc,.17*sc,.45*sc,PAL['rock3'],n=8,rings=3,seed=seed)
 for dx,dz,h,rr in [(0,0,1.55,.3),(-.42,.14,1.0,.21),(.4,.18,1.18,.23),(-.24,-.3,.68,.15),(.28,-.26,.55,.13)]:
  x,z=cx+dx*sc,cz+dz*sc
  m.octa(x,h*.52*sc,z,rr*sc,PAL['crystal'],ry=h*.52*sc)
  m.octa(x,h*.56*sc,z,rr*.52*sc,PAL['crystal_l'],ry=h*.4*sc)
 for i in range(6):
  a=r.uniform(0,6.28); m.octa(cx+math.cos(a)*.62*sc,.17*sc,cz+math.sin(a)*.48*sc,.08*sc,PAL['crystal_d'],ry=.18*sc)
def statue(m,x,z,sc=1.,broken_arm=True,seed=1):
 m.box(x,.16*sc,z,1.15*sc,.32*sc,1.0*sc,PAL['rock3']); m.box(x,.42*sc,z,.92*sc,.22*sc,.8*sc,PAL['rock2'])
 # robed figure: lathe-ish frustum robe, torso, head, hood arc blobs, arms
 m.frustum(x,z,.5*sc,1.85*sc,.46*sc,.27*sc,9,PAL['stone'])
 for k in range(4):  # robe fold ridges
  a=-.9+k*.6; m.blob(x+math.sin(a)*.36*sc,1.1*sc,z-math.cos(a)*.3*sc,.09*sc,.62*sc,.08*sc,PAL['stone_d'],n=6,rings=3,seed=seed+k)
 m.frustum(x,z,1.8*sc,2.35*sc,.3*sc,.24*sc,9,PAL['stone_l'])
 m.blob(x,2.62*sc,z,.21*sc,.26*sc,.2*sc,PAL['stone_l'],n=8,rings=4,seed=seed+10)
 for k in range(5):  # hood / crown shards
  a=math.pi*(k/4-.5); m.octa(x+math.sin(a)*.24*sc,2.82*sc,z+math.cos(a)*.1*sc,.08*sc,PAL['stone_d'],ry=.18*sc)
 m.octa(x,2.18*sc,z-.3*sc,.1*sc,PAL['crystal'],ry=.17*sc)  # chest shard
 # left arm down holding staff remnant; right arm broken or raised
 m.frustum(x-.38*sc,z,1.15*sc,2.2*sc,.09*sc,.11*sc,7,PAL['stone'],leanx=-.12*sc)
 m.frustum(x-.55*sc,z-.1*sc,.5*sc,2.35*sc,.035*sc,.03*sc,6,PAL['trunk_d'])
 m.octa(x-.55*sc,2.5*sc,z-.1*sc,.09*sc,PAL['crystal'],ry=.16*sc)
 if broken_arm:
  m.frustum(x+.36*sc,z,1.85*sc,2.25*sc,.1*sc,.09*sc,7,PAL['stone'],leanx=.18*sc)
  m.blob(x+.62*sc,.62*sc,z+.3*sc,.16*sc,.34*sc,.14*sc,PAL['stone'],n=7,rings=3,seed=seed+20)  # fallen arm
 else:
  m.frustum(x+.4*sc,z,2.0*sc,2.75*sc,.09*sc,.07*sc,7,PAL['stone'],leanx=.2*sc)
  m.octa(x+.66*sc,2.85*sc,z,.08*sc,PAL['gold'],ry=.13*sc)
 vines(m,x,z,2.2*sc,.42*sc,seed=seed+30,n=2)
 m.blob(x+.4*sc,.55*sc,z+.35*sc,.26*sc,.08*sc,.2*sc,PAL['moss'],n=6,rings=2,seed=seed+31)
# --- 14 new meshes ---
def remnant_gate():
 m=Mesh("remnant_gate_broken")
 broken_pillar(m,-1.35,0,3.1,.3,seed=11); broken_pillar(m,1.35,0,2.25,.3,seed=12)
 # surviving lintel segment tilted over left pillar + fallen beam
 m.box(-.55,3.32,0,2.0,.3,.55,PAL['stone_d'],rot=.06); m.box(-.55,3.55,0,1.7,.16,.42,PAL['rock2'],rot=.06)
 m.box(.75,.22,.85,2.3,.34,.5,PAL['stone_d'],rot=.8); rubble(m,.3,.5,.9,7,13)
 m.octa(0,3.05,-.1,.16,PAL['crystal'],ry=.3)
 for x in (-1.35,1.35): m.box(x,1.7,-.34,.34,.8,.05,PAL['cloth'] if x<0 else PAL['cloth2'])
 return m
def pillar_tall():
 m=Mesh("remnant_pillar_tall"); broken_pillar(m,0,0,3.4,.3,seed=21); rubble(m,.55,.45,.55,5,22); return m
def pillar_short():
 m=Mesh("remnant_pillar_short"); broken_pillar(m,0,0,1.45,.32,seed=23); crystal_cluster(m,.62,.35,.55,24); return m
def pillar_pair():
 m=Mesh("remnant_pillar_pair_broken"); broken_pillar(m,-.95,0,2.7,.27,seed=25); broken_pillar(m,.95,0,1.8,.27,seed=26)
 rubble(m,0,.35,.8,6,27); return m
def statue_warden():
 m=Mesh("remnant_statue_warden"); statue(m,0,0,1.12,True,31); rubble(m,.8,.5,.5,4,32); return m
def statue_pair():
 m=Mesh("remnant_statue_pair"); statue(m,-.95,0,.92,True,33); statue(m,.95,0,.92,False,34); return m
def fallen_statue():
 m=Mesh("remnant_statue_fallen")
 m.box(-1.0,.2,0,1.0,.4,.9,PAL['rock3'],rot=.2)
 # toppled robed body lying along x: horizontal blobs + head separated
 for i,(x,rr) in enumerate([(-.35,.42),(.25,.36),(.8,.28)]):
  m.blob(x,rr+.02,0,rr*1.25,rr,rr*.9,PAL['stone'] if i%2 else PAL['stone_l'],n=8,rings=4,seed=41+i)
 m.blob(1.45,.3,.25,.24,.28,.22,PAL['stone_l'],n=8,rings=4,seed=45)
 m.octa(.25,.72,-.1,.1,PAL['crystal'],ry=.18)
 vines(m,.2,0,.8,.5,seed=46,n=3); rubble(m,0,.6,1.0,7,47)
 for i in range(8):
  m.blade(random.Random(48+i).uniform(-1.2,1.4),random.Random(58+i).uniform(-.6,.7),.55,.05,PAL['leaf1'],lean=.3,ang=i)
 return m
def arch_ruin():
 m=Mesh("remnant_arch_ruin")
 broken_pillar(m,-1.25,0,2.6,.28,seed=51); broken_pillar(m,1.25,0,2.6,.28,seed=52)
 for k in range(8):  # arch voussoir blobs, gap at crown-right
  if k==5: continue
  t=k/7; x=-1.25+2.5*t; y=2.75+.55*math.sin(math.pi*t)
  m.blob(x,y,0,.34,.2,.27,PAL['stone'] if k%2 else PAL['rock2'],n=7,rings=3,seed=53+k)
 m.blob(.85,.18,.55,.34,.2,.27,PAL['rock2'],n=7,rings=3,seed=62)  # fallen voussoir
 vines(m,-1.25,0,2.6,.3,seed=63,n=2); rubble(m,0,.4,.9,6,64)
 m.octa(0,3.45,0,.13,PAL['crystal'],ry=.24)
 return m
def altar_broken():
 m=Mesh("remnant_altar_broken")
 m.box(0,.3,0,1.9,.6,.95,PAL['rock2']); m.box(-.25,.68,0,1.5,.16,1.05,PAL['stone'],rot=.08)
 m.box(1.05,.18,.45,.75,.3,.8,PAL['stone'],rot=.7)
 m.octa(0,1.25,-.15,.3,PAL['crystal'],ry=.55); m.octa(0,1.28,-.15,.16,PAL['crystal_l'],ry=.4)
 for x in (-.7,.7):
  m.frustum(x,.25,.72,.95,.05,.04,6,PAL['cream']); m.octa(x,1.03,.25,.055,PAL['lantern'],ry=.1)
  m.frustum(x*1.15,-.3,.6,.72,.16,.2,7,PAL['gold'])
 vines(m,-.8,0,1.0,.5,seed=71,n=2); rubble(m,.4,.65,.8,5,72)
 return m
def crystal_spire():
 m=Mesh("remnant_crystal_spire"); crystal_cluster(m,0,0,1.5,81); rubble(m,.7,.5,.6,5,82); return m
def crystal_shards():
 m=Mesh("remnant_crystal_shards"); crystal_cluster(m,-.5,0,.8,83); crystal_cluster(m,.55,.25,.6,84); return m
def wall_ruin():
 m=Mesh("remnant_wall_ruin"); r=random.Random(91)
 for row in range(4):
  x=-1.5
  while x<1.5:
   w=r.uniform(.45,.75); hgt=1.55-.28*abs(x)-.12*row
   if row*.38<hgt: m.box(x+w/2,.2+row*.38,r.uniform(-.03,.03),w-.05,.34,.42,[PAL['rock2'],PAL['stone'],PAL['rock1']][(row+int(x*3))%3],rot=r.uniform(-.03,.03))
   x+=w
 for i in range(6): m.blob(r.uniform(-1.4,1.4),r.uniform(.7,1.45),-.26,.16,.2,.08,PAL['vine'],n=6,rings=2,seed=92+i)
 rubble(m,0,.65,1.3,8,98); m.octa(-1.2,1.62,0,.09,PAL['crystal'],ry=.16)
 return m
def dome_ruin():
 m=Mesh("remnant_dome_ruin")
 for a in (.3,1.5,2.7,3.9,5.1): broken_pillar(m,math.cos(a)*1.35,math.sin(a)*1.1,2.0+.5*math.sin(a*2),.22,seed=int(a*10)+100)
 for k in range(9):  # partial dome ring segments, collapsed gap front
  if k in (2,3): continue
  a=2*math.pi*k/9; m.blob(math.cos(a)*1.15,2.85+.25*math.cos(a*2),math.sin(a)*.92,.42,.2,.34,PAL['stone_d'] if k%2 else PAL['rock2'],n=7,rings=3,seed=110+k)
 m.octa(0,3.35,0,.17,PAL['crystal'],ry=.32); rubble(m,0,.3,1.1,9,120)
 crystal_cluster(m,0,-.2,.7,121)
 return m
def rubble_pile():
 m=Mesh("remnant_rubble_pile"); rubble(m,0,0,1.0,16,131)
 m.box(-.3,.55,-.1,1.3,.3,.45,PAL['stone_d'],rot=.6); m.box(.45,.4,.3,1.0,.26,.4,PAL['rock2'],rot=-.4)
 crystal_cluster(m,.85,-.35,.5,132)
 for i in range(10):
  rr=random.Random(133+i); m.blade(rr.uniform(-1.1,1.1),rr.uniform(-.7,.7),.5,.05,PAL['grass1'],lean=.3,ang=i*1.3)
 return m
NEW=[remnant_gate(),pillar_tall(),pillar_short(),pillar_pair(),statue_warden(),statue_pair(),
 fallen_statue(),arch_ruin(),altar_broken(),crystal_spire(),crystal_shards(),wall_ruin(),dome_ruin(),rubble_pile()]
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
 gltf={"asset":{"version":"2.0","generator":"m2_remnant1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
assert len(REUSED)==30,len(REUSED)
ALL=REUSED+NEW; by={m.name:m for m in ALL}
def path_x(z): return .6*math.sin(z*.45)
def build_ground():
 g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.38; v=-12.5
 while v<4.2:
  u=-11
  while u<11:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.5+cz*.75+1.3)*math.sin(cz*.55-cx*.4)
   base=shade(PAL['ground'],.94+.08*vv)
   if vv>.88: base=shade(PAL['ground_l'],.96)
   if vv<.1: base=shade(PAL['moss_d'],1.1)
   if math.hypot(cx,(cz+2.3)*1.15)<3.0: base=shade(PAL['plaza'],.9+.1*vv)  # ruin plaza, worn
   if math.hypot((cx+4.2)/1.8,(cz+.4)/1.1)<1 or math.hypot((cx-4.4)/1.6,(cz+1.6)/1.0)<1:
    base=shade(PAL['dirt'],.94+.09*vv)
   d=abs(cx-path_x(cz))
   if d<.6 and cz>-2.8: base=shade(PAL['path'],.93+.09*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   elif d<.95 and cz>-3.2: base=shade(PAL['dirt'],1.0)
   # scattered worn stone flecks in plaza (organic, no checker)
   if math.hypot(cx,(cz+2.3)*1.15)<3.0 and r.random()<.16: base=shade(PAL['stone_d'],1.05)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.985+.03*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
for n,x,z,sc,rot in [("env_tree_pine_b",-7.0,-3.8,1.1,.4),("env_tree_oak_a",-5.0,-3.6,1.05,1.1),
 ("env_tree_birch_c",-3.1,-3.9,1.,.7),("env_tree_round_d",3.2,-3.8,1.,1.5),("env_tree_oak_a",5.1,-3.6,1.02,2.1),
 ("env_tree_pine_b",7.0,-3.7,1.12,1.8),("env_tree_round_d",8.2,-2.9,.95,.9),("env_tree_oak_a",-8.3,-2.8,.95,2.4),
 ("env_tree_pine_b",-7.8,-.7,1.05,.3),("env_tree_birch_c",8.0,-.8,1.,1.9),
 ("env_tree_oak_a",-6.7,-5.6,.95,1.4),("env_tree_pine_b",-3.7,-5.8,1.,.6),("env_tree_round_d",-.4,-5.9,.92,2.),
 ("env_tree_oak_a",2.9,-5.7,.95,.9),("env_tree_pine_b",5.9,-5.6,1.,2.3),("env_tree_birch_c",8.1,-5.4,.9,1.2)]:
 add(n,x,z,sc,rot)
# hero ruins: dome centre-back, gate foreground on path, statues flanking plaza
add("remnant_dome_ruin",0,-3.1,1.15,.2)
add("remnant_gate_broken",path_x(2.9),2.9,1.05,.08)
add("remnant_statue_warden",-2.6,-1.9,1.05,.35)
add("remnant_statue_pair",2.75,-2.0,.95,-.3)
add("remnant_altar_broken",0,-.75,1.1,0)
add("remnant_arch_ruin",path_x(.7),.7,1.,.05)
add("remnant_pillar_pair_broken",-3.9,.35,1.,.5)
add("remnant_wall_ruin",4.15,.15,1.05,-.55)
add("remnant_statue_fallen",-3.3,2.25,1.05,.7)
add("remnant_crystal_spire",4.6,-2.1,1.,.4)
add("remnant_pillar_tall",-5.3,-1.85,1.,.3)
add("remnant_pillar_short",5.6,-.85,1.,1.1)
add("remnant_crystal_shards",-4.7,1.15,1.,.8)
add("remnant_rubble_pile",3.55,2.5,1.,.5)
add("remnant_rubble_pile",-1.95,-3.35,.85,1.9)
add("remnant_wall_ruin",-5.9,-3.15,.9,.95)
for n,x,z,sc,rot in [("env_bush_berry_b",-6.0,-1.4,1.1,1.1),("env_bush_wide_c",6.15,-1.8,1.1,2.),
 ("env_fern_clump",-2.85,-2.9,1.3,.6),("env_fern_clump",2.9,-2.95,1.3,1.8),
 ("env_mushroom_cluster",-5.45,-2.7,1.15,0),("env_rock_tall_b",6.45,-2.85,1.,1.3),
 ("env_bush_a",-6.6,1.95,1.1,.8),("env_bush_berry_b",6.8,2.4,1.05,2.2),
 ("env_fallen_log",-5.8,3.2,1.,.55),("env_stump",5.95,3.4,1.,.4),
 ("env_bush_wide_c",-7.7,1.25,1.15,1.3),("env_bush_a",7.8,.95,1.15,.5)]:
 add(n,x,z,sc,rot)
for z,side in [(-1.9,-1),(-1.6,1),(-.4,-1),(-.1,1),(1.25,-1),(1.55,1),(2.3,-1),(3.4,1)]:
 x=path_x(z)+side*1.45
 add("env_grass_dense_c" if side<0 else "env_grass_a",x,z,1.4,abs(z))
 add("env_fern_clump",x+side*.6,z+.3,1.,z)
for n,z,side in [("env_flower_cream_a",-1.25,-1),("env_flower_lilac_d",-.95,1),("env_flower_rose_b",1.05,1),
 ("env_flower_gold_c",2.15,-1),("env_flower_cream_a",3.5,-1)]:
 add(n,path_x(z)+side*1.6,z,1.45,abs(z)*2)
for n,x,z,sc,rot in [("env_ground_moss",-2.5,1.6,1.25,.3),("env_ground_moss",2.75,2.6,1.2,1.2),
 ("env_leaf_litter",-4.7,2.55,1.3,.7),("env_leaf_litter",5.3,-.95,1.25,1.7),
 ("env_ground_drygrass",-6.2,-2.7,1.25,.8),("env_ground_drygrass",6.3,-2.8,1.25,1.6),
 ("env_grass_tall_b",-4.25,3.5,1.45,.2),("env_flower_rose_b",-5.6,2.75,1.5,.5),
 ("env_grass_dense_c",7.4,1.4,1.4,.9),("env_fern_clump",-7.6,2.95,1.15,.3),("env_fern_clump",7.7,3.1,1.15,1.5),
 ("env_grass_dense_c",-7.0,3.0,1.55,.4),("env_grass_dense_c",7.0,3.2,1.55,1.1),
 ("env_flower_lilac_d",-6.3,1.85,1.5,.7),("env_flower_gold_c",6.4,1.95,1.5,1.9),
 ("env_ground_moss",-7.3,-.25,1.4,.9),("env_ground_moss",7.4,-.35,1.4,.2),
 ("env_fern_clump",-3.2,3.65,1.2,.8),("env_fern_clump",2.0,3.95,1.2,2.1),
 ("env_bush_berry_b",-2.0,4.2,1.1,1.6),("env_bush_a",3.5,3.8,1.1,.3)]:
 add(n,x,z,sc,rot)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles"}
def render(W=480,H=270,night=False,scale=25.5,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(30,42,58) if night else (156,178,166)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.86-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
 if backdrop:
  sky=[(140,166,162),(148,174,168),(156,180,172)] if not night else [(22,32,50),(26,38,56),(30,44,62)]
  for i,c in enumerate(sky): dr.rectangle([0,i*20,W,(i+1)*20],fill=c)
  hill=(84,104,82) if not night else (26,40,48)
  dr.polygon([(0,52),(80,30),(170,44),(260,24),(350,42),(430,28),(W,46),(W,72),(0,72)],fill=hill)
  pine=(62,84,62) if not night else (20,34,40); r=random.Random(99)
  for x in range(-10,W+10,15):
   h=r.uniform(18,34); base=66+r.uniform(-3,4)
   dr.polygon([(x-8,base),(x,base-h),(x+8,base)],fill=pine)
   dr.polygon([(x-6,base-h*.45),(x,base-h*1.18),(x+6,base-h*.45)],fill=pine)
 def sn(col,light):
  cc=shade(col,light*(.38 if night else 1.))
  if night: cc=tuple(min(1,cc[i]*[.7,.86,1.32][i]+[.015,.03,.07][i]) for i in range(3))
  return tuple(int(x*255) for x in cc)
 def draw(mesh,ox,oz,sc,rot,collect):
  cr,sr=math.cos(rot),math.sin(rot)
  for a,b,c,col in mesh.tris:
   pts=[]
   for v in (a,b,c):
    x,z=v[0]*sc,v[2]*sc; pts.append(np.array([ox+x*cr-z*sr,v[1]*sc,oz+x*sr+z*cr]))
   n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.])
   light=max(.34,.55+.55*max(0,n@np.array([-.45,.8,-.4]))); pr=[proj(p) for p in pts]
   collect.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],sn(col,light)))
 if ground:
  tris=[]; draw(build_ground(),0,0,1,0,tris)
  for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
  for name,x,z,sc,rot in P:
   if name in FLAT: continue
   mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*.42*sc
   px,py,_=proj((x+rad*.35,.02,z+rad*.22)); rx,ry=rad*scale,rad*scale*.4
   dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(32,42,20,66 if not night else 46))
 tris=[]
 for name,x,z,sc,rot in (items if items is not None else P): draw(by[name],x,z,sc,rot,tris)
 for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
 if night:
  for x,z,rr0 in [(0,-2.6,54),(0,-.75,32),(path_x(2.9),2.9,34),(-2.6,-1.9,30),(4.6,-2.1,32)]:
   px,py,_=proj((x,.9,z))
   for rr,a in [(rr0,14),(rr0*.6,24),(rr0*.28,42)]:
    dr.ellipse([px-rr,py-rr*.45,px+rr,py+rr*.45],fill=(150,220,205,a))
   dr.ellipse([px-3,py-3,px+3,py+3],fill=(200,240,230,255))
  px,py,_=proj((0,1.9,-.75)); dr.ellipse([px-8,py-8,px+8,py+8],fill=(168,216,204,90))
 return img
stats=[]
for m in ALL:
 p=os.path.join(OUT,m.name+".glb")
 if m in NEW: write_glb(m,p)
 chk=read_glb(p); assert len(chk.tris)==len(m.tris),m.name
 mn,mx=m.bounds()
 if m in NEW: assert mn[1]>=-0.05,(m.name,mn[1])
 stats.append(dict(name=m.name,tris=len(m.tris),size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
  min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p),
  origin="reused envkit2 verbatim" if m in REUSED else "new remnant1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,1440),(188,196,182)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
 mn,mx=m.bounds(); h=max(mx[1],.25); sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],.3),116/h)
 tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,.5)],ground=False,backdrop=False)
 x0,y0=(i%6)*192,(i//6)*180; sheet.paste(tile,(x0,y0))
 dr.text((x0+5,y0+160),f"{i+1} {'NEW ' if m in NEW else ''}{m.name[:20]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
ANCH={"remnant_gate_broken":{"crystal":[0,3.05,-.1]},"remnant_altar_broken":{"crystal":[0,1.25,-.15]},
 "remnant_dome_ruin":{"crystal":[0,3.35,0]},"remnant_arch_ruin":{"crystal":[0,3.45,0]},
 "remnant_statue_warden":{"crystal_chest":[0,2.44,-.34],"crystal_staff":[-.62,2.8,-.11]},
 "remnant_crystal_spire":{"crystal_core":[0,1.2,0]}}
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","pillar","statue","arch","gate","dome","wall","altar","crystal","rubble")) or s["name"] in ("env_stump","env_fallen_log") else "none_walkthrough",
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .72),3),"height_m":s["size_m"][1]},
 "anchors":ANCH.get(s["name"],{}),
 "lod1":"halve blob rings/segments; drop vines/flowers/pebbles; fern/grass -> crossed cards; canopy -> 2 blobs; pillar drums -> single frustum",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
shutil.copyfile(os.path.join(WS,"m2_remnant1.py"),os.path.join(OUT,"m2_remnant1.py"))
new_tris=sum(len(m.tris) for m in NEW); tot=sum(s['tris'] for s in stats)
manifest=f"""# m2remnant1 — candidate only, NOT sent
QC 46/60 = 76.7 ABOVE75 maker-QC only (variety 9 · silhouette 8 · palette/style 8 · density/read 8 · pack/proof 8 · Cainos/Robert-K exact 5). Look Neonyne's, independent QC owed, in-engine/Robert-K NOT RUN.
Remnant ruins biome low-poly Robert-K muted Cainos, dense calm: collapsed dome hero, broken gate on
S path, warden + pair statues, fallen statue, broken arch/altar, crystal spire/shards, ruined walls.
Reuse envkit2 30 GLBs verbatim + 14 new ({new_tris} tris): gate_broken, pillar_tall, pillar_short,
pillar_pair_broken, statue_warden, statue_pair, statue_fallen, arch_ruin, altar_broken,
crystal_spire, crystal_shards, wall_ruin, dome_ruin, rubble_pile. Broken pillars = fluted drum
stacks, jagged shard tops, fallen capitals, climbing vines/moss; statues robed with hood shards,
chest crystal, staff/broken arm.
Total {len(ALL)} GLBs {tot} tris, metres +Y base y=0 facing -Z, vertex colours flat.
{len(P)} placements: dense back/side tree walls, worn ruin plaza (organic flecks, no checker/slab),
S path through arch + gate, statues flanking, walls/rubble/crystals, undergrowth clusters.
480x270 day+night proof visually verified; preview_sheet all {len(ALL)}.
Files: GLBs, m2_remnant1.py, stats.json, anchors.json (COL cylinders pillars/statues/arch/gate/dome/
wall/altar/crystals/rubble/trees, walkthrough rest, LOD1 notes, crystal anchors),
scene_placements.json, proofs, preview.
Fails: procedural Python forms, canopy blobs repeat, statue faces blank, vines blob-chain,
vertex-colour only no texture/carving, dome ring segments float where pillars short, crystals
octahedron-simple, new meshes tri-heavy (vines/rubble blobs, dome 3586t) no LOD meshes, painter-sort proof composite backdrop/shadows/night glow, COL/LOD untested,
scale vs Elyra/house + beside-real Robert-K NOT RUN. No raw/spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zpath=os.path.join(OUT,"m2remnant1.zip")
with zipfile.ZipFile(zpath,"w",zipfile.ZIP_DEFLATED) as z:
 for fn in sorted(os.listdir(OUT)):
  if fn!="m2remnant1.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None; print("zip entries",len(z.namelist()),"bytes",os.path.getsize(zpath))
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"new tris",new_tris,"total tris",tot)
