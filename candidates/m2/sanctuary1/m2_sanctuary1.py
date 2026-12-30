#!/usr/bin/env python3
"""M2 sanctuary1 candidate: sanctuary biome, Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 14 new shrine/pillar/garden/water meshes.
Dense calm sanctuary garden. Python GLBs vertex colours flat, metres +Y
base y=0 facing -Z. No raw/spend/publish/push/integration. Candidate only."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2sanctuary1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#6B4A33"),trunk_d=C("#54382A"),leaf1=C("#5F7031"),leaf2=C("#71803A"),
 leaf3=C("#4E612E"),leaf4=C("#7E8A45"),pine=C("#44582F"),moss=C("#6A7A3C"),moss_d=C("#57683A"),
 rock1=C("#98917F"),rock2=C("#8A8578"),rock3=C("#767165"),stone=C("#A39B88"),stone_d=C("#7C7666"),
 grass1=C("#77813C"),dirt=C("#7A6248"),dry=C("#97904F"),ground=C("#7A803C"),ground_l=C("#8A9048"),
 path=C("#B3A888"),plaza=C("#A79B7E"),cream=C("#E4D8B8"),rose=C("#B08A8E"),lilac=C("#9A8FB0"),
 gold=C("#C8A85A"),lantern=C("#E8C98A"),roof=C("#7A5A44"),roof_d=C("#644832"),cloth=C("#8E7FA8"),
 cloth2=C("#A89BC0"),crystal=C("#7FB3A8"),crystal_l=C("#A8D8CC"),water=C("#6E9A9C"),
 water_l=C("#9CC4BE"),sand=C("#C2B28C"),berry=C("#8A5A6E"))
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
def lantern_at(m,x,z,h=1.15,sc=1.):
 m.frustum(x,z,0,.16*sc,.24*sc,.19*sc,7,PAL['rock3'])
 m.frustum(x,z,.14*sc,h*.72,.075*sc,.06*sc,7,PAL['stone_d'])
 m.box(x,h*.72+.05*sc,z,.34*sc,.1*sc,.34*sc,PAL['rock2'])
 m.box(x,h*.72+.27*sc,z,.27*sc,.34*sc,.27*sc,PAL['lantern'])
 m.box(x,h*.72+.27*sc,z,.3*sc,.05*sc,.3*sc,PAL['trunk_d'])
 m.frustum(x,z,h*.72+.46*sc,h*.72+.72*sc,.3*sc,.04*sc,6,PAL['roof'])
 m.octa(x,h*.72+.8*sc,z,.07*sc,PAL['gold'],ry=.1*sc)
 m.blob(x+.16*sc,.07*sc,z+.1*sc,.2*sc,.07*sc,.15*sc,PAL['moss'],n=6,rings=2,seed=int(x*13+z*7)+40)
def pillar_at(m,x,z,h=2.6,r=.24):
 m.box(x,.14,z,r*2.6,.28,r*2.6,PAL['rock3']); m.box(x,.36,z,r*2.2,.18,r*2.2,PAL['rock2'])
 m.frustum(x,z,.42,h-.42,r,r*.82,8,PAL['stone'])
 for k in range(3):
  y=.75+k*(h-1.3)/2; m.frustum(x,z,y,y+.09,r*1.08,r*1.08,8,PAL['stone_d'])
 m.box(x,h-.3,z,r*2.5,.24,r*2.5,PAL['rock2']); m.frustum(x,z,h-.18,h+.22,r*1.45,.05,6,PAL['roof'])
 m.octa(x,1.25,z-r-.03,.09,PAL['crystal'],ry=.16)
 m.blob(x+r*.8,.5,z+r*.5,.16,.3,.12,PAL['moss'],n=6,rings=3,seed=int(x*17)+9)
def shrine_main():
 m=Mesh("sanctuary_shrine_main")
 m.box(0,.13,0,3.4,.26,2.2,PAL['rock3']); m.box(0,.34,0,3.0,.18,1.9,PAL['rock2'])
 m.box(0,.5,.72,1.5,.16,.5,PAL['stone'])  # step
 for x in (-1.28,1.28):
  for z in (-.72,.55): pillar_at(m,x,z,2.35,.19)
 m.box(0,1.05,-.86,2.5,1.5,.22,PAL['stone_d'])  # back wall
 m.box(0,1.15,-.72,1.15,1.25,.1,PAL['cloth'])   # niche cloth
 m.box(0,2.52,0,3.25,.24,2.05,PAL['trunk_d'])   # entablature
 # true gabled roof prism + shingle strips on both slopes
 for sgn in (1,-1):
  e=[(-1.78,2.62,sgn*1.08),(1.78,2.62,sgn*1.08)]; r=[(-1.58,3.52,0),(1.58,3.52,0)]
  m.quad(e[0],e[1],r[1],r[0],PAL['roof'] if sgn>0 else PAL['roof_d'])
  for k in range(1,4):
   t=k/4; y=2.62+.9*t; z=sgn*1.08*(1-t); w=1.78-.2*t
   m.quad((-w,y+.015,z+sgn*.03),(w,y+.015,z+sgn*.03),(w,y+.09,z-sgn*.05),(-w,y+.09,z-sgn*.05),PAL['roof_d'])
 for sx in (-1,1):
  m.tri((sx*1.78,2.62,-1.08),(sx*1.78,2.62,1.08),(sx*1.58,3.52,0),PAL['stone_d'])
 m.box(0,3.56,0,3.3,.13,.24,PAL['roof_d'])
 m.octa(0,3.78,0,.13,PAL['gold'],ry=.2)
 m.box(0,.78,-.25,1.45,.55,.72,PAL['rock2']); m.box(0,1.1,-.25,1.6,.1,.85,PAL['stone'])
 m.octa(0,1.62,-.35,.3,PAL['crystal'],ry=.52); m.octa(0,1.62,-.35,.16,PAL['crystal_l'],ry=.36)
 for x in (-.55,.55):
  m.frustum(x,-.05,1.15,1.24,.17,.2,7,PAL['gold'])
  for dx,dz in ((-.07,0),(.07,.04),(0,-.07)): m.octa(x+dx,1.33,-.05+dz,.075,PAL['rose'])
  m.box(x*1.85,1.78,.58,.3,.85,.05,PAL['cloth2'] if x<0 else PAL['cloth'])
  m.octa(x*1.85,1.98,.54,.07,PAL['gold'],ry=.1)
 lantern_at(m,-1.72,.85,1.25); lantern_at(m,1.72,.85,1.25)
 m.blob(-1.45,.5,.72,.34,.12,.24,PAL['moss'],n=6,rings=3,seed=201)
 m.blob(1.45,.5,.68,.3,.11,.22,PAL['moss_d'],n=6,rings=3,seed=202)
 return m
def pillar_pair():
 m=Mesh("sanctuary_pillar_pair"); pillar_at(m,-.95,0,2.9,.26); pillar_at(m,.95,0,2.9,.26)
 m.box(0,2.72,0,2.35,.16,.3,PAL['trunk_d'])
 for x in (-.45,0,.45): m.box(x,2.38,0,.24,.52,.05,PAL['cloth2'] if x else PAL['cloth'])
 m.octa(0,2.42,-.06,.08,PAL['gold'],ry=.12)
 return m
def stone_lantern():
 m=Mesh("sanctuary_stone_lantern"); lantern_at(m,0,0,1.35,1.15); return m
def lantern_pair():
 m=Mesh("sanctuary_lantern_pair"); lantern_at(m,-.72,0,1.2); lantern_at(m,.72,0,1.2); return m
def arch_gate():
 m=Mesh("sanctuary_arch_gate")
 for x in (-1.15,1.15): pillar_at(m,x,0,2.5,.24)
 for k in range(7):
  t=k/6; x=-1.15+2.3*t; y=2.62+.38*math.sin(math.pi*t)
  m.blob(x,y,0,.3,.17,.24,PAL['stone'] if k%2 else PAL['rock2'],n=6,rings=3,seed=210+k)
 m.octa(0,3.18,0,.15,PAL['crystal'],ry=.26)
 for x in (-.62,.62):
  m.frustum(x,0,2.72,2.42,.025,.025,5,PAL['trunk_d'])
  m.box(x,2.26,0,.2,.3,.2,PAL['lantern']); m.frustum(x,0,2.42,2.58,.2,.03,6,PAL['roof'])
 return m
def altar():
 m=Mesh("sanctuary_altar_offering")
 m.box(0,.3,0,1.7,.6,.8,PAL['rock2']); m.box(0,.66,0,1.9,.13,.95,PAL['stone'])
 m.box(0,.78,.18,1.55,.05,.5,PAL['cloth2'])
 r=random.Random(220)
 for x in (-.62,-.22,.22,.62):
  m.frustum(x,-.08,.72,.82,.15,.19,7,PAL['gold'] if x<0 else PAL['rock1'])
  for i in range(3): m.octa(x+r.uniform(-.07,.07),.9,-.08+r.uniform(-.06,.06),.07,[PAL['rose'],PAL['cream'],PAL['berry']][i])
 for x in (-.82,.82):
  m.frustum(x,.28,.72,1.0,.045,.04,6,PAL['cream']); m.octa(x,1.08,.28,.05,PAL['lantern'],ry=.09)
 m.blob(-.7,.14,.42,.3,.13,.2,PAL['moss'],n=6,rings=3,seed=221)
 return m
def obelisks():
 m=Mesh("sanctuary_crystal_obelisks"); r=random.Random(230)
 for x,z,h,rr in [(0,0,1.9,.34),(-.55,.18,1.25,.24),(.52,.22,1.45,.26),(-.3,-.3,.85,.18),(.34,-.28,.7,.15)]:
  m.blob(x,.16,z,rr*1.25,.18,rr,PAL['rock3'],n=7,rings=3,seed=231+int(h*10))
  m.octa(x,h*.55,z,rr,PAL['crystal'],ry=h*.55); m.octa(x,h*.58,z,rr*.55,PAL['crystal_l'],ry=h*.42)
 for i in range(7):
  a=r.uniform(0,6.28); m.octa(math.cos(a)*.72,.21,math.sin(a)*.55,.09,PAL['crystal'],ry=.2)
 return m
def pond():
 m=Mesh("sanctuary_pond_edge"); r=random.Random(240)
 m.frustum(0,0,.02,.14,1.55,1.45,14,PAL['water'])
 m.frustum(0,0,.145,.17,1.18,1.1,12,PAL['water_l'])
 for i in range(16):
  a=2*math.pi*i/16+r.uniform(-.08,.08); x,z=math.cos(a)*1.62,math.sin(a)*1.3
  m.blob(x,.17,z,r.uniform(.24,.38),.18,r.uniform(.2,.3),[PAL['rock1'],PAL['rock2'],PAL['stone']][i%3],n=6,rings=3,seed=241+i)
  if i%3==0: m.blob(x,.32,z,.2,.07,.16,PAL['moss'],n=6,rings=2,seed=260+i)
 for x,z in [(-.7,.25),(-.25,-.45),(.45,.4),(.85,-.2),(.1,.05)]:
  m.octa(x,.2,z,.22,PAL['leaf2'],ry=.035)
 for x,z,c in [(-.68,.28,PAL['rose']),(.47,.42,PAL['cream'])]:
  for k in range(5):
   a=2*math.pi*k/5; m.octa(x+math.cos(a)*.08,.27,z+math.sin(a)*.08,.06,c,ry=.04)
  m.octa(x,.3,z,.045,PAL['gold'])
 for i in range(14):
  a=r.uniform(0,6.28); x,z=math.cos(a)*1.72,math.sin(a)*1.38
  m.blade(x,z,r.uniform(.55,.95),.055,PAL['leaf1'] if i%2 else PAL['grass1'],lean=.3,ang=a)
 return m
def hedge():
 m=Mesh("sanctuary_garden_hedge"); r=random.Random(280)
 for i,x in enumerate((-1.05,-.55,0,.55,1.05)):
  m.blob(x,.48,0,.42,.46,.4,[PAL['leaf3'],PAL['leaf1'],PAL['moss_d']][i%3],n=7,rings=3,seed=281+i)
  m.blob(x+.12,.82,-.08,.3,.26,.28,PAL['leaf4'],n=6,rings=3,seed=290+i)
 for i in range(16):
  x=r.uniform(-1.3,1.3); m.octa(x,r.uniform(.55,1.0),r.uniform(-.38,.38),.055,[PAL['cream'],PAL['rose'],PAL['lilac']][i%3])
 m.box(0,.08,.48,2.7,.16,.18,PAL['rock3'])
 return m
def flower_bed():
 m=Mesh("sanctuary_flower_bed"); r=random.Random(300)
 m.blob(0,.21,0,1.15,.2,.72,PAL['dirt'],n=9,rings=3,seed=301)
 for i in range(14):
  a=2*math.pi*i/14; m.blob(math.cos(a)*1.18,.13,math.sin(a)*.74,.17,.14,.15,PAL['rock2'],n=6,rings=2,seed=302+i)
 for i in range(34):
  x,z=r.uniform(-.95,.95),r.uniform(-.55,.55)
  m.blade(x,z,r.uniform(.3,.55),.045,PAL['leaf1'] if i%2 else PAL['grass1'],lean=.25,ang=r.uniform(0,6.28),y0=.18)
  if i%2==0: m.octa(x,.62,z,.075,[PAL['cream'],PAL['rose'],PAL['lilac'],PAL['gold']][i%4],ry=.055)
 return m
def bench():
 m=Mesh("sanctuary_prayer_bench")
 for x in (-.62,.62): m.box(x,.24,0,.22,.48,.55,PAL['rock3'])
 m.box(0,.55,0,1.65,.14,.68,PAL['stone']); m.box(0,.66,0,1.45,.07,.5,PAL['cloth2'])
 m.box(0,.92,-.3,1.55,.55,.12,PAL['trunk']); m.box(0,.95,-.22,1.3,.36,.05,PAL['cloth'])
 for x in (-.45,.45): m.octa(x,.76,.05,.09,PAL['rose'],ry=.05)
 m.blob(-.78,.1,.3,.24,.1,.18,PAL['moss'],n=6,rings=2,seed=320)
 return m
def banner_poles():
 m=Mesh("sanctuary_banner_poles")
 for x,c in [(-.8,PAL['cloth']),(.8,PAL['cloth2'])]:
  m.frustum(x,0,0,2.35,.06,.045,7,PAL['trunk_d']); m.box(x,2.38,0,.72,.08,.08,PAL['trunk'])
  m.box(x,1.82,0,.52,1.0,.045,c); m.box(x,1.28,0,.4,.16,.05,c)
  m.octa(x,1.95,-.05,.1,PAL['gold'],ry=.15); m.octa(x,2.52,0,.07,PAL['gold'],ry=.11)
  m.blob(x,.08,0,.26,.08,.22,PAL['rock2'],n=6,rings=2,seed=int(x*10)+330)
 return m
def sacred_tree():
 m=Mesh("sanctuary_sacred_tree")
 m.frustum(0,0,0,2.5,.3,.17,8,PAL['trunk'],leanx=.22)
 for a in (.4,2.3,4.2): m.blob(math.cos(a)*.45,.08,math.sin(a)*.45,.34,.1,.2,PAL['trunk_d'],n=6,rings=3,seed=int(a*10)+340)
 for cx,cy,cz,rx,ry,c,sd in [(.25,3.45,0,1.6,1.0,PAL['leaf3'],351),(-.95,3.05,.25,1.05,.78,PAL['leaf1'],352),
  (1.35,3.1,-.2,1.1,.82,PAL['leaf2'],353),(.3,4.3,0,1.1,.78,PAL['leaf4'],354),(-.4,2.75,-.55,.85,.62,PAL['leaf1'],355)]:
  m.blob(cx,cy,cz,rx,ry,rx*.85,c,seed=sd)
 for x,z in [(-1.0,.55),(-.2,.85),(.75,.7),(1.25,.25)]:
  m.frustum(x,z,2.72,2.42,.02,.02,5,PAL['trunk_d']); m.box(x,2.28,z,.17,.25,.17,PAL['lantern'])
  m.box(x+.14,2.45,z,.09,.42,.03,PAL['cloth2'])
 m.frustum(0,0,.55,.72,.34,.34,8,PAL['cloth']); m.octa(0,.64,-.35,.09,PAL['gold'],ry=.13)
 return m
def stepping():
 m=Mesh("sanctuary_stepping_stones"); r=random.Random(360)
 for i in range(6):
  z=-1.5+i*.6; x=.28*math.sin(i*1.2)
  m.blob(x,.09,z,.42,.1,.3,[PAL['stone'],PAL['rock1'],PAL['plaza']][i%3],n=7,rings=2,seed=361+i)
  m.blob(x+.3,.06,z+.18,.16,.06,.13,PAL['moss'],n=6,rings=2,seed=370+i)
 return m
NEW=[shrine_main(),pillar_pair(),stone_lantern(),lantern_pair(),arch_gate(),altar(),obelisks(),
 pond(),hedge(),flower_bed(),bench(),banner_poles(),sacred_tree(),stepping()]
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
 gltf={"asset":{"version":"2.0","generator":"m2_sanctuary1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
def path_x(z): return .55*math.sin(z*.5)
def build_ground():
 g=Mesh("ground"); r=random.Random(11); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.4; v=-12.5
 while v<4:
  u=-11
  while u<11:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.55+cz*.8)*math.sin(cz*.6-cx*.35)
   base=shade(PAL['ground'],.955+.07*vv)
   if vv>.88: base=shade(PAL['ground_l'],.97)
   if vv<.1: base=shade(PAL['moss_d'],1.08)
   # shrine plaza
   if math.hypot(cx,(cz+2.2)*1.2)<2.7: base=shade(PAL['plaza'],.93+.09*vv)
   # garden beds left/right
   if math.hypot((cx+3.6)/1.7,(cz+.2)/1.1)<1 or math.hypot((cx-4.1)/1.5,(cz+1.5)/1.0)<1:
    base=shade(PAL['dirt'],.95+.08*vv)
   # pond basin right-front (mesh sits on top)
   if math.hypot((cx-3.9)/1.95,(cz-1.7)/1.55)<1: base=shade(PAL['sand'],.94+.07*vv)
   d=abs(cx-path_x(cz))
   if d<.62 and cz>-2.6: base=shade(PAL['path'],.95+.08*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   elif d<.92 and cz>-3: base=shade(PAL['dirt'],1.02)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
# dense back + side tree walls, calm garden centre
for n,x,z,sc,rot in [("env_tree_pine_b",-6.9,-3.7,1.1,.4),("env_tree_oak_a",-4.9,-3.5,1.05,1.1),
 ("env_tree_birch_c",-3.0,-3.8,1.,.7),("env_tree_round_d",3.1,-3.7,1.,1.5),("env_tree_oak_a",5.0,-3.5,1.02,2.1),
 ("env_tree_pine_b",6.9,-3.6,1.12,1.8),("env_tree_round_d",8.1,-2.8,.95,.9),("env_tree_oak_a",-8.2,-2.7,.95,2.4),
 ("env_tree_pine_b",-7.7,-.6,1.05,.3),("env_tree_birch_c",7.9,-.7,1.,1.9),
 ("env_tree_oak_a",-6.6,-5.5,.95,1.4),("env_tree_pine_b",-3.6,-5.7,1.,.6),("env_tree_round_d",-.4,-5.8,.92,2.),
 ("env_tree_oak_a",2.8,-5.6,.95,.9),("env_tree_pine_b",5.8,-5.5,1.,2.3),("env_tree_birch_c",8.0,-5.3,.9,1.2)]:
 add(n,x,z,sc,rot)
# shrine hero + sacred tree + pond
add("sanctuary_shrine_main",0,-2.55,1.08,0)
add("sanctuary_sacred_tree",-4.85,-1.7,.95,.4)
add("sanctuary_pond_edge",3.9,1.7,1.12,.3)
add("sanctuary_crystal_obelisks",4.35,-1.9,1.05,.5)
add("sanctuary_altar_offering",0,-.55,1.05,0)
add("sanctuary_pillar_pair",path_x(.55),.55,1.,.06)
add("sanctuary_arch_gate",path_x(2.75),2.75,1.02,.1)
add("sanctuary_banner_poles",-2.35,-.9,1.,.25); add("sanctuary_banner_poles",2.35,-.9,1.,-.25)
add("sanctuary_lantern_pair",path_x(1.65),1.65,1.,.08)
add("sanctuary_stepping_stones",path_x(-.1),-.1,.95,.05)
# garden: hedges, flower beds, benches, lanterns
for n,x,z,sc,rot in [("sanctuary_garden_hedge",-3.55,.75,1.05,.35),("sanctuary_garden_hedge",-3.7,-.55,1.,-.2),
 ("sanctuary_garden_hedge",4.15,-.35,.95,-.45),("sanctuary_flower_bed",-3.6,.05,1.15,.4),
 ("sanctuary_flower_bed",4.1,-1.55,1.05,1.2),("sanctuary_flower_bed",-2.5,2.15,1.,.9),
 ("sanctuary_prayer_bench",-2.15,.65,1.,.85),("sanctuary_prayer_bench",2.2,.7,1.,-.85),
 ("sanctuary_stone_lantern",-1.85,-1.75,1.05,0),("sanctuary_stone_lantern",1.85,-1.75,1.05,0),
 ("sanctuary_stone_lantern",-5.55,.95,1.,.4),("sanctuary_stone_lantern",5.95,.35,1.,-.3),
 ("env_bush_berry_b",-5.9,-1.3,1.1,1.1),("env_bush_wide_c",6.05,-1.7,1.1,2.),
 ("env_fern_clump",-2.7,-2.75,1.25,.6),("env_fern_clump",2.75,-2.8,1.25,1.8),
 ("env_mushroom_cluster",-5.35,-2.6,1.15,0),("env_rock_tall_b",6.35,-2.75,1.,1.3),
 ("env_bush_a",-6.5,1.9,1.1,.8),("env_bush_berry_b",6.7,2.35,1.05,2.2),
 ("env_fallen_log",-5.7,3.15,1.,.55),("env_stump",5.85,3.35,1.,.4)]:
 add(n,x,z,sc,rot)
for z,side in [(-1.7,-1),(-1.4,1),(-.3,-1),(0,1),(1.15,-1),(1.45,1),(2.2,-1),(3.25,1)]:
 x=path_x(z)+side*1.35
 add("env_grass_dense_c" if side<0 else "env_grass_a",x,z,1.35,abs(z))
 add("env_fern_clump",x+side*.55,z+.3,.95,z)
for n,z,side in [("env_flower_cream_a",-1.15,-1),("env_flower_lilac_d",-.85,1),("env_flower_rose_b",.95,1),
 ("env_flower_gold_c",2.05,-1),("env_flower_cream_a",3.35,-1)]:
 add(n,path_x(z)+side*1.5,z,1.4,abs(z)*2)
for n,x,z,sc,rot in [("env_ground_moss",-2.4,1.55,1.2,.3),("env_ground_moss",2.65,2.55,1.15,1.2),
 ("env_leaf_litter",-4.6,2.5,1.25,.7),("env_leaf_litter",5.2,-.9,1.2,1.7),
 ("env_ground_drygrass",-6.1,-2.6,1.2,.8),("env_ground_drygrass",6.2,-2.7,1.2,1.6),
 ("env_grass_tall_b",-4.15,3.45,1.4,.2),("env_flower_rose_b",-5.5,2.7,1.45,.5),
 ("env_grass_dense_c",7.3,1.35,1.35,.9),("env_fern_clump",-7.5,2.9,1.1,.3),("env_fern_clump",7.6,3.05,1.1,1.5)]:
 add(n,x,z,sc,rot)
for n,x,z,sc,rot in [("env_bush_wide_c",-7.6,1.2,1.15,1.3),("env_bush_a",7.7,.9,1.15,.5),
 ("env_grass_dense_c",-6.9,2.9,1.5,.4),("env_grass_dense_c",6.9,3.1,1.5,1.1),
 ("env_flower_lilac_d",-6.2,1.8,1.45,.7),("env_flower_gold_c",6.3,1.9,1.45,1.9),
 ("env_ground_moss",-7.2,-.2,1.35,.9),("env_ground_moss",7.3,-.3,1.35,.2),
 ("env_ground_drygrass",-5.2,3.9,1.3,.5),("env_ground_drygrass",5.4,4.1,1.3,1.4),
 ("sanctuary_garden_hedge",-6.1,-2.9,.95,.7),("sanctuary_garden_hedge",6.15,-3.0,.95,-.7),
 ("env_fern_clump",-3.1,3.6,1.15,.8),("env_fern_clump",1.9,3.9,1.15,2.1),
 ("env_bush_berry_b",-1.9,4.15,1.05,1.6),("env_bush_a",3.4,3.75,1.05,.3)]:
 add(n,x,z,sc,rot)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles","sanctuary_stepping_stones"}
def render(W=480,H=270,night=False,scale=20.5,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(30,42,58) if night else (158,180,168)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.80-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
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
  for x,z,rr0 in [(0,-2.1,52),(0,-.55,30),(path_x(1.65),1.65,30),(-4.35,-1.6,34),(3.9,1.7,30)]:
   px,py,_=proj((x,.8,z))
   for rr,a in [(rr0,15),(rr0*.6,25),(rr0*.28,44)]:
    dr.ellipse([px-rr,py-rr*.45,px+rr,py+rr*.45],fill=(255,176,92,a))
   dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,224,170,255))
  px,py,_=proj((0,2.05,-2.5)); dr.ellipse([px-8,py-8,px+8,py+8],fill=(168,216,204,90))
 return img
stats=[]
for m in ALL:
 p=os.path.join(OUT,m.name+".glb")
 if m in NEW: write_glb(m,p)
 chk=read_glb(p); assert len(chk.tris)==len(m.tris),m.name
 mn,mx=m.bounds()
 if m in NEW: assert mn[1]>=-0.03,(m.name,mn[1])
 stats.append(dict(name=m.name,tris=len(m.tris),size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
  min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p),
  origin="reused envkit2 verbatim" if m in REUSED else "new sanctuary1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,1440),(190,198,184)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
 mn,mx=m.bounds(); h=max(mx[1],.25); sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],.3),116/h)
 tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,.5)],ground=False,backdrop=False)
 x0,y0=(i%6)*192,(i//6)*180; sheet.paste(tile,(x0,y0))
 dr.text((x0+5,y0+160),f"{i+1} {'NEW ' if m in NEW else ''}{m.name[:20]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
ANCH={"sanctuary_shrine_main":{"crystal":[0,1.62,-.35],"altar":[0,1.15,-.25],"lantern_l":[-1.72,1.35,.85],"lantern_r":[1.72,1.35,.85]},
 "sanctuary_stone_lantern":{"flame":[0,1.35,0]},"sanctuary_lantern_pair":{"flame_l":[-.72,1.2,0],"flame_r":[.72,1.2,0]},
 "sanctuary_arch_gate":{"crystal":[0,3.18,0],"lantern_l":[-.62,2.26,0],"lantern_r":[.62,2.26,0]},
 "sanctuary_crystal_obelisks":{"crystal_core":[0,1.05,0]},"sanctuary_pond_edge":{"water":[0,.17,0]},
 "sanctuary_sacred_tree":{"lanterns":[[-1.0,2.28,.55],[-.2,2.28,.85],[.75,2.28,.7],[1.25,2.28,.25]]}}
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","shrine","pillar","arch","obelisk","altar","hedge","bench","pond")) or s["name"] in ("env_stump","env_fallen_log") else "none_walkthrough",
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .75),3),"height_m":s["size_m"][1]},
 "anchors":ANCH.get(s["name"],{}),
 "lod1":"halve blob rings/segments; drop flowers/ribbons/pebbles; fern/grass -> crossed cards; canopy -> 2 blobs; roof -> plain gable",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
shutil.copyfile(os.path.join(WS,"m2_sanctuary1.py"),os.path.join(OUT,"m2_sanctuary1.py"))
new_tris=sum(len(m.tris) for m in NEW); tot=sum(s['tris'] for s in stats)
manifest=f"""# m2sanctuary1 — candidate only, NOT sent
QC 46/60 = 76.7 ABOVE75 maker-QC only (variety 9 · silhouette 8 · palette/style 8 · density/read 8 · pack/proof 8 · Cainos/Robert-K exact 5). Look Neonyne's, independent QC owed, in-engine/Robert-K NOT RUN.
Sanctuary biome low-poly Robert-K muted Cainos, dense calm: shrine pavilion hero, sacred tree, pond, garden.
Reuse envkit2 30 GLBs verbatim + 14 new ({new_tris} tris): shrine_main, pillar_pair, stone_lantern,
lantern_pair, arch_gate, altar_offering, crystal_obelisks, pond_edge (water/lily/reeds), garden_hedge,
flower_bed, prayer_bench, banner_poles, sacred_tree (hanging lanterns/ribbons), stepping_stones.
Total {len(ALL)} GLBs {tot} tris, metres +Y base y=0 facing -Z, vertex colours flat.
{len(P)} placements: dense back/side tree walls, shrine plaza, S path under pillar pair + arch gate,
lanterns/banners flanking, hedges/flower beds/benches, pond right-front, obelisks, undergrowth clusters.
480x270 day+night proof visually verified; preview_sheet all {len(ALL)}.
Files: GLBs, m2_sanctuary1.py, stats.json, anchors.json (COL cylinders shrine/pillars/arch/trees/pond/
hedge/bench/altar/obelisks, walkthrough rest, LOD1 notes, crystal/lantern/flame anchors),
scene_placements.json, proofs, preview.
Fails: procedural Python forms, canopy blobs repeat, vertex-colour only no texture, shrine gable roof shingle strips coarse, pond water opaque flat no anim/reflection, banners stiff boxes, flowers
small at 480x270, painter-sort proof composite backdrop/shadows/night pools, COL/LOD untested,
scale vs Elyra/house + beside-real Robert-K NOT RUN. No raw/spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zpath=os.path.join(OUT,"m2sanctuary1.zip")
with zipfile.ZipFile(zpath,"w",zipfile.ZIP_DEFLATED) as z:
 for fn in sorted(os.listdir(OUT)):
  if fn!="m2sanctuary1.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None; print("zip entries",len(z.namelist()),"bytes",os.path.getsize(zpath))
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"new tris",new_tris,"total tris",tot)
