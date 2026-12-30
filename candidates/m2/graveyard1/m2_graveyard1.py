#!/usr/bin/env python3
"""M2 graveyard1 candidate: graveyard biome, Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 12 new graveyard meshes (stones/crypt/fence/
gate/wall/lantern/dead tree/statue/mound). Dense calm, jittered stone clusters,
S path gate->crypt, lanterns. Python GLBs vertex colours flat, metres +Y
base y=0 facing -Z. No raw/spend/publish/push/integration."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2graveyard1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#5E4632"),trunk_d=C("#4A3728"),dead=C("#5C4B3A"),dead_d=C("#46382C"),
 leaf1=C("#5A6C34"),leaf3=C("#485C30"),leaf4=C("#76824A"),moss=C("#67763E"),moss_d=C("#526233"),
 stone1=C("#94907F"),stone2=C("#7E7A6C"),stone3=C("#A39E8C"),stone_d=C("#666257"),
 iron=C("#3E4248"),iron_l=C("#565C63"),roof=C("#77655A"),roof_d=C("#5A4638"),
 door=C("#4E3B2E"),gold=C("#C2A45E"),lantern=C("#EBC98C"),cream=C("#E2D6B4"),
 rose=C("#A87A7E"),lilac=C("#9787A8"),dirt=C("#71604A"),dry=C("#8F8A54"),
 ground=C("#7C8742"),ground_d=C("#68763A"),ground_l=C("#8E9A52"),path=C("#B3A888"),
 crystal=C("#7FB3A8"))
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
 def box(s,cx,cy,cz,sx,sy,sz,col,rot=0.,tilt=0.):
  cr,sr=math.cos(rot),math.sin(rot); pts=[]
  for dy in (-sy/2,sy/2):
   for dx,dz in ((-sx/2,-sz/2),(sx/2,-sz/2),(sx/2,sz/2),(-sx/2,sz/2)):
    pts.append((cx+dx*cr-dz*sr+tilt*(dy+sy/2),cy+dy,cz+dx*sr+dz*cr))
  faces=[(0,1,2,3,.78),(4,7,6,5,1.08),(0,4,5,1,.92),(1,5,6,2,.85),(2,6,7,3,.98),(3,7,4,0,.88)]
  for a,b,c,d,f in faces: s.quad(pts[a],pts[b],pts[c],pts[d],shade(col,f))
 def prism_x(s,cx,cy,cz,sx,sy,sz,col):
  # gable prism: ridge along x at cy+sy/2, eaves cy-sy/2 z=+-sz/2
  a=(cx-sx/2,cy-sy/2,cz-sz/2); b=(cx+sx/2,cy-sy/2,cz-sz/2)
  c=(cx+sx/2,cy-sy/2,cz+sz/2); d=(cx-sx/2,cy-sy/2,cz+sz/2)
  e=(cx-sx/2,cy+sy/2,cz); f=(cx+sx/2,cy+sy/2,cz)
  s.quad(a,b,f,e,shade(col,.95)); s.quad(c,d,e,f,shade(col,1.05))
  s.tri(d,a,e,shade(col,.88)); s.tri(b,c,f,shade(col,.9)); s.quad(b,a,d,c,shade(col,.7))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
def mossy(m,x,y,z,r,seed):
 m.blob(x,y,z,r,r*.38,r*.8,PAL['moss'],n=6,rings=2,seed=seed)
def grave_round():
 m=Mesh("grave_stone_round_a")
 m.box(0,.07,0,.78,.14,.5,PAL['stone2'])
 m.box(0,.5,0,.58,.8,.16,PAL['stone1'],tilt=.03)
 m.blob(.02,.92,0,.29,.17,.09,PAL['stone1'],n=9,rings=3,seed=204)  # rounded cap
 m.box(0,.62,-.095,.34,.4,.03,PAL['stone3'])      # inscription plate front -Z
 for i,y in enumerate((.74,.63,.52)): m.box(0,y,-.115,.24-.05*i,.035,.02,PAL['stone_d'])
 mossy(m,-.22,.16,.12,.2,201); mossy(m,.24,.93,.02,.13,202)
 m.blob(.3,.08,-.2,.16,.07,.13,PAL['stone2'],n=6,rings=2,seed=203)
 return m
def grave_cross():
 m=Mesh("grave_stone_cross_b")
 m.box(0,.08,0,.72,.16,.52,PAL['stone2']); m.box(0,.24,0,.5,.18,.4,PAL['stone3'])
 m.box(0,.85,0,.2,1.1,.18,PAL['stone1'],tilt=-.04)
 m.box(0,1.08,0,.62,.2,.18,PAL['stone1'],tilt=-.04)
 m.octa(0,1.08,-.12,.07,PAL['gold'],ry=.07)
 mossy(m,.2,.2,.1,.17,211); mossy(m,-.12,1.3,0,.1,212)
 for x,c in [(-.3,PAL['rose']),(-.18,PAL['cream'])]:
  m.frustum(x,-.28,0,.22,.025,.018,5,PAL['leaf1']); m.octa(x,.27,-.28,.06,c,ry=.05)
 return m
def grave_slab():
 m=Mesh("grave_stone_slab_c")
 m.box(0,.06,0,.95,.12,.6,PAL['stone_d'])
 m.box(0,.55,0,.72,.95,.14,PAL['stone2'],tilt=.14)   # leaning slab
 m.box(.07,.68,-.09,.44,.55,.03,PAL['stone1'],tilt=.14)
 for i,y in enumerate((.86,.73,.6)): m.box(.07+(y-.55)*.14,y,-.11,.3-.06*i,.04,.02,PAL['stone_d'],tilt=.14)
 m.box(-.42,.22,.1,.2,.4,.14,PAL['stone3'],tilt=-.3)  # broken fragment
 mossy(m,-.3,.14,-.15,.22,221); mossy(m,.34,1.0,0,.12,222)
 return m
def grave_obelisk():
 m=Mesh("grave_obelisk_d")
 m.box(0,.1,0,.85,.2,.85,PAL['stone2']); m.box(0,.3,0,.62,.22,.62,PAL['stone3'])
 m.frustum(0,0,.4,1.75,.26,.17,4,PAL['stone1'],phase=math.pi/4)
 m.frustum(0,0,1.75,2.15,.17,.02,4,PAL['stone_d'],phase=math.pi/4)
 m.box(0,.95,-.2,.3,.5,.04,PAL['stone3'])
 mossy(m,.3,.22,.25,.18,231); mossy(m,-.28,.45,-.1,.12,232)
 return m
def crypt():
 m=Mesh("grave_crypt_e")
 m.box(0,.16,0,3.1,.32,2.5,PAL['stone2'])                 # plinth
 m.box(0,1.25,-.1,2.7,1.9,2.1,PAL['stone1'])              # body
 # stone course bands
 for y in (.62,1.15,1.68): m.box(0,y,-1.16,2.72,.09,.06,PAL['stone_d'])
 for x in (-.9,0,.9): m.box(x,.9,-1.16,.07,1.5,.05,PAL['stone2'])
 m.prism_x(0,2.5,-.1,3.2,.62,2.6,PAL['roof'])            # gable roof
 m.box(0,2.84,-.1,3.3,.12,.24,PAL['roof_d'])              # ridge
 for i,x in enumerate((-1.2,-.6,0,.6,1.2)):               # shingle strips front slope
  m.box(x,2.55,-1.18,.44,.3,.07,PAL['roof_d'] if i%2 else PAL['roof'])
 # arched door front -Z
 m.box(0,.95,-1.18,.86,1.5,.1,PAL['door'])
 m.frustum(0,-1.18,1.68,1.95,.43,.43,10,PAL['door'])
 m.box(0,1.02,-1.26,.07,1.35,.05,PAL['iron']); m.octa(.24,1.0,-1.28,.06,PAL['gold'])
 for x in (-.32,.32): m.box(x,.55,-1.25,.09,.5,.04,PAL['iron_l'])
 # round window above door + side windows
 m.octa(0,2.25,-1.02,.17,PAL['lantern'],ry=.17)
 for x in (-1.37,1.37): m.box(x,1.45,-.1,.06,.55,.5,PAL['lantern'])
 # steps + flanking urns
 m.box(0,.1,-1.55,1.3,.2,.55,PAL['stone3']); m.box(0,.24,-1.38,1.05,.14,.4,PAL['stone2'])
 for x in (-1.05,1.05):
  m.frustum(x,-1.35,.3,.78,.2,.3,8,PAL['stone2']); m.blob(x,.88,-1.35,.3,.2,.28,PAL['leaf3'],n=7,rings=3,seed=int(x*10)+240)
 mossy(m,-1.25,.36,1.0,.34,241); mossy(m,1.3,2.25,.7,.26,242); mossy(m,-.8,2.3,-.9,.2,243)
 return m
def fence_iron():
 m=Mesh("grave_fence_iron_f")  # 2.4m run along x
 for x in (-1.15,1.15):
  m.box(x,.55,0,.14,1.1,.14,PAL['stone2']); m.frustum(x,0,1.1,1.32,.13,.02,6,PAL['stone3'])
 for y in (.38,.82): m.box(0,y,0,2.3,.06,.05,PAL['iron'])
 for i in range(9):
  x=-1.0+i*.25; m.box(x,.55,0,.045,1.0,.045,PAL['iron'])
  m.frustum(x,0,1.05,1.24,.05,.005,5,PAL['iron_l'])
 mossy(m,-1.15,.1,.12,.16,251); mossy(m,1.1,.08,-.1,.14,252)
 return m
def gate_arch():
 m=Mesh("grave_gate_arch_g")
 for x in (-1.25,1.25):
  m.box(x,.15,0,.62,.3,.62,PAL['stone2']); m.box(x,1.35,0,.5,2.15,.5,PAL['stone1'])
  m.box(x,2.52,0,.66,.2,.66,PAL['stone3']); m.frustum(x,0,2.62,3.0,.3,.04,6,PAL['roof'])
  m.box(x,1.7,-.28,.3,.6,.05,PAL['stone_d'])   # plaque
  m.octa(x,1.7,-.33,.08,PAL['gold'])
  # lantern hanging inner side
  sx=x-.42 if x>0 else x+.42
  m.box(sx,2.28,0,.05,.3,.05,PAL['iron']); m.box(sx,2.02,0,.2,.28,.2,PAL['lantern'])
  m.frustum(sx,0,2.16,2.32,.17,.03,6,PAL['roof_d'])
 m.box(0,2.78,0,3.1,.18,.34,PAL['iron'])       # arch beam
 for i in range(7):
  x=-.9+i*.3; m.frustum(x,0,2.87,3.08,.045,.005,5,PAL['iron_l'])
 m.octa(0,2.78,-.2,.13,PAL['gold'],ry=.16)    # crest
 # open gate leaves angled
 for sgn in (-1,1):
  for k in range(4):
   x=sgn*(1.0-.18*k); z=-.12*k
   m.box(x,.75,z,.04,1.35,.04,PAL['iron'],rot=sgn*.5)
  m.box(sgn*.78,1.32,-.18,.85,.06,.05,PAL['iron'],rot=sgn*.5)
  m.box(sgn*.78,.35,-.18,.85,.06,.05,PAL['iron'],rot=sgn*.5)
 mossy(m,-1.3,.12,.3,.22,261); mossy(m,1.35,.1,-.25,.2,262)
 return m
def wall_stone():
 m=Mesh("grave_wall_stone_h")  # 2.4m low wall, irregular top
 r=random.Random(271)
 m.box(0,.3,0,2.4,.6,.42,PAL['stone2'])
 for i in range(6):
  x=-1.0+i*.4; h=.62+r.uniform(0,.16)
  m.box(x,h/2+.28,r.uniform(-.03,.03),.36,h-.28,.46,[PAL['stone1'],PAL['stone3'],PAL['stone2']][i%3],tilt=r.uniform(-.04,.04))
 for i in range(5): m.box(-.8+i*.4,.32,-.23,.3,.2,.04,PAL['stone_d'] if i%2 else PAL['stone1'])
 mossy(m,-.7,.72,.1,.24,272); mossy(m,.55,.78,-.05,.2,273); mossy(m,.95,.15,.25,.16,274)
 return m
def lantern_post():
 m=Mesh("grave_lantern_post_i")
 m.box(0,.09,0,.44,.18,.44,PAL['stone2'])
 m.frustum(0,0,.15,1.55,.07,.05,7,PAL['iron'])
 m.box(0,1.78,0,.3,.42,.3,PAL['lantern'])
 for dx,dz in ((-0.16,-0.16),(0.16,-0.16),(0.16,0.16),(-0.16,0.16)):
  m.box(dx,1.78,dz,.05,.46,.05,PAL['iron'])
 m.frustum(0,0,2.0,2.32,.3,.04,6,PAL['roof_d']); m.octa(0,2.38,0,.05,PAL['gold'])
 mossy(m,.16,.2,.12,.13,281)
 return m
def dead_tree():
 m=Mesh("grave_dead_tree_j")
 m.frustum(0,0,0,2.3,.3,.14,8,PAL['dead'],leanx=.25)
 for a in (.5,2.4,4.4): m.blob(math.cos(a)*.42,.08,math.sin(a)*.42,.34,.1,.2,PAL['dead_d'],n=6,rings=3,seed=int(a*10)+290)
 # bare branches: tapered leaning frustums via blobs chain
 r=random.Random(291)
 for bx,by,bz,dx,dy,dz in [(.2,1.7,0,-.9,.8,.2),(.28,2.05,0,.85,.75,-.25),(.25,2.3,0,.15,1.0,.35),
                            (.15,1.35,.1,-.7,.55,-.4),(.3,1.9,-.1,.55,.9,.45)]:
  for k in range(4):
   t=k/3; m.blob(bx+dx*t,by+dy*t,bz+dz*t,.13-.07*t,.16-.08*t,.11-.06*t,
                 PAL['dead'] if k%2==0 else PAL['dead_d'],n=6,rings=3,seed=292+k+int(bx*10))
  m.blob(bx+dx,by+dy+.18,bz+dz,.05,.22,.05,PAL['dead_d'],n=5,rings=2,seed=299)
 mossy(m,-.2,.5,.22,.18,295)
 # hanging lantern on branch
 m.box(-.62,2.18,.18,.04,.34,.04,PAL['iron']); m.box(-.62,1.92,.18,.18,.24,.18,PAL['lantern'])
 m.frustum(-.62,.18,2.04,2.2,.15,.03,6,PAL['roof_d'])
 return m
def statue_angel():
 m=Mesh("grave_statue_angel_k")
 m.box(0,.14,0,.95,.28,.8,PAL['stone2']); m.box(0,.42,0,.7,.3,.6,PAL['stone3'])
 m.frustum(0,0,.55,1.5,.34,.2,9,PAL['stone1'])            # robe
 m.frustum(0,0,1.42,1.95,.2,.24,9,PAL['stone3'])          # torso
 m.blob(0,2.18,0,.21,.24,.2,PAL['stone3'],n=8,rings=4,seed=301)  # head bowed
 m.blob(0,2.3,.06,.23,.16,.21,PAL['stone2'],n=8,rings=3,seed=302) # hair cap
 for sgn in (-1,1):  # wings swept up/back
  for k in range(3):
   t=k/2; m.blob(sgn*(.3+.34*t),1.95+.42*t,.16+.1*t,.3-.06*t,.42-.08*t,.1,
                 PAL['stone1'] if k%2==0 else PAL['stone3'],n=7,rings=3,seed=303+k+int(sgn>0)*5)
  m.frustum(sgn*.3,-.05,1.15,1.72,.09,.07,6,PAL['stone1'],leanx=-sgn*.12)  # arms down front
 m.octa(0,1.55,-.3,.09,PAL['cream'],ry=.12)               # held flower
 mossy(m,-.3,.6,.2,.16,311); mossy(m,.34,1.9,.18,.11,312)
 return m
def grave_mound():
 m=Mesh("grave_mound_l")
 m.blob(0,.16,0,.85,.3,.55,PAL['dirt'],n=9,rings=4,jitter=.18,seed=321)
 m.blob(-.25,.3,.08,.5,.18,.36,PAL['moss_d'],n=8,rings=3,seed=322)
 m.box(-.72,.42,0,.42,.62,.12,PAL['stone1'],tilt=-.1)
 m.blob(-.76,.74,0,.21,.13,.07,PAL['stone1'],n=8,rings=3,seed=324)
 r=random.Random(323)
 for i in range(9):
  x=r.uniform(-.45,.65); z=r.uniform(-.32,.32)
  m.frustum(x,z,.3,.52,.02,.015,5,PAL['leaf1'])
  m.octa(x,.56,z,.055,[PAL['rose'],PAL['cream'],PAL['lilac']][i%3],ry=.045)
 for i in range(7):
  a=r.uniform(0,6.28); m.blade(math.cos(a)*.7,math.sin(a)*.45,.34,.05,PAL['leaf4'],lean=.4,ang=a,y0=.1)
 return m
NEW=[grave_round(),grave_cross(),grave_slab(),grave_obelisk(),crypt(),fence_iron(),gate_arch(),
     wall_stone(),lantern_post(),dead_tree(),statue_angel(),grave_mound()]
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
 gltf={"asset":{"version":"2.0","generator":"m2_graveyard1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
def path_x(z): return .8*math.sin(z*.42)+.2
def build_ground():
 g=Mesh("ground"); r=random.Random(11); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.5; v=-12.5
 while v<4:
  u=-11
  while u<11:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.5+cz*.75)*math.sin(cz*.55-cx*.4)
   base=shade(PAL['ground'],.94+.09*vv)
   if vv>.88: base=shade(PAL['ground_l'],.98)
   if vv<.12: base=shade(PAL['ground_d'],1.02)
   dc=math.hypot(cx-.2,(cz+2.1)*1.2)          # crypt forecourt worn dry
   if dc<2.1: base=shade(PAL['dry'],.9+.09*vv)
   d=abs(cx-path_x(cz))
   if d<.72 and cz>-3.2: base=shade(PAL['path'],.94+.09*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   elif d<1.05 and cz>-3.8: base=shade(PAL['dirt'],1.03)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
# backdrop + side tree walls (dark calm frame)
for n,x,z,sc,rot in [("env_tree_pine_b",-7.2,-3.8,1.15,.4),("env_tree_oak_a",-5.2,-3.6,1.,1.2),
 ("grave_dead_tree_j",-3.4,-3.9,1.1,.3),("env_tree_pine_b",3.9,-3.9,1.2,1.),("env_tree_round_d",5.9,-3.5,.95,1.4),
 ("grave_dead_tree_j",7.6,-3.4,1.,2.1),("env_tree_birch_c",-8.4,-2.6,.95,.8),("env_tree_oak_a",8.5,-2.4,.9,.9),
 ("env_tree_pine_b",-7.9,-.8,1.05,2.4),("env_tree_pine_b",8.1,-.6,1.05,.6),
 ("env_tree_pine_b",-5.8,-5.6,1.,.3),("env_tree_oak_a",-2.6,-5.8,.95,1.1),("grave_dead_tree_j",.6,-5.9,1.05,1.6),
 ("env_tree_pine_b",3.4,-5.7,1.,.7),("env_tree_round_d",6.6,-5.5,.9,2.)]:
 add(n,x,z,sc,rot)
# heroes: crypt back centre, gate foreground on path, angel left-mid
add("grave_crypt_e",-.4,-2.9,1.12,3.14159)
add("grave_gate_arch_g",path_x(3.1),3.1,.95,3.14159)
add("grave_statue_angel_k",-2.7,-.55,1.3,3.39)
add("grave_obelisk_d",3.5,-1.3,1.25,-.15)
add("grave_dead_tree_j",-4.6,.7,1.05,1.2)
add("grave_dead_tree_j",4.9,.4,.95,2.6)
# fence runs flanking foreground + wall runs mid sides
for x,z,rot in [(-3.4,2.75,.06),(-5.7,2.6,.12),(4.0,2.8,-.05),(6.3,2.65,-.1)]:
 add("grave_fence_iron_f",x,z,1.,rot)
for x,z,rot in [(-5.9,-.5,1.35),(6.1,-.7,-1.4),(-6.2,-2.6,1.5),(6.4,-2.8,-1.5)]:
 add("grave_wall_stone_h",x,z,1.,rot)
# jittered headstone clusters (irregular, not grid)
r=random.Random(401)
stones=["grave_stone_round_a","grave_stone_cross_b","grave_stone_slab_c","grave_mound_l"]
for cx,cz,nn in [(-2.2,-.4,6),(-4.3,-1.9,5),(2.5,-.2,6),(4.6,-2.2,5),(-2.6,1.5,5),(3.1,1.6,5),(-5.5,.9,4),(5.8,1.2,4)]:
 for i in range(nn):
  x=cx+r.uniform(-1.0,1.0); z=cz+r.uniform(-.55,.55)
  if abs(x-path_x(z))<1.15: x+=1.5 if x>path_x(z) else -1.5
  add(stones[(i+int(cx*10))%4],x,z,r.uniform(1.1,1.45),3.14159+r.uniform(-.35,.35))
# lanterns along path + crypt/gate
for z,side in [(-1.5,-1),(-.2,1),(1.1,-1)]:
 add("grave_lantern_post_i",path_x(z)+side*1.25,z,1.,0)
add("grave_lantern_post_i",-1.9,-1.9,1.,0); add("grave_lantern_post_i",2.3,-1.9,1.,0)
for z in (-2.0,-.4,1.2,2.9):
 add("env_path_stones",path_x(z),z,.9,math.atan(.8*.42*math.cos(z*.42)))
 add("env_path_pebbles",path_x(z),z,1.,math.atan(.8*.42*math.cos(z*.42)))
# undergrowth / ground variation clusters
for n,x,z,sc,rot in [("env_bush_wide_c",-6.4,1.9,1.1,.9),("env_bush_a",6.7,2.0,1.1,2.2),
 ("env_fern_clump",-1.8,-2.3,1.2,.7),("env_fern_clump",2.0,-2.4,1.2,1.9),
 ("env_mushroom_cluster",-3.9,-.2,1.2,0),("env_mushroom_cluster",4.2,-.9,1.15,1.),
 ("env_stump",-5.9,-1.4,1.,.5),("env_fallen_log",5.9,-1.6,1.,.5),
 ("env_rock_tall_b",-6.8,-3.0,1.,1.4),("env_rock_a",7.0,-3.1,1.,.4),
 ("env_bush_berry_b",-7.6,.8,1.1,1.4),("env_bush_berry_b",7.7,.9,1.1,.4),
 ("env_leaf_litter",-3.2,.5,1.3,.6),("env_leaf_litter",3.8,.6,1.25,1.8),
 ("env_ground_moss",-2.2,2.3,1.2,.3),("env_ground_moss",2.8,2.4,1.15,1.2),
 ("env_ground_drygrass",-5.2,-3.1,1.2,.8),("env_ground_drygrass",5.4,-3.2,1.2,1.6),
 ("env_ground_dirt",-4.6,2.9,1.1,.4),("env_ground_dirt",4.9,3.0,1.1,1.3)]:
 add(n,x,z,sc,rot)
for z,side in [(-1.8,-1),(-1.4,1),(-.5,-1),(.1,1),(1.5,-1),(1.9,1),(3.2,-1),(3.4,1)]:
 x=path_x(z)+side*1.35
 add("env_grass_dense_c" if side<0 else "env_grass_a",x,z,1.35,abs(z))
 add("env_fern_clump" if int(abs(z)*10)%2 else "env_grass_tall_b",x+side*.6,z+.3,.95,z)
for n,z,side in [("env_flower_cream_a",-1.0,-1),("env_flower_lilac_d",-.7,1),("env_flower_rose_b",.6,1),
 ("env_flower_cream_a",2.0,-1),("env_flower_lilac_d",3.3,1)]:
 add(n,path_x(z)+side*1.5,z,1.4,abs(z)*2)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles"}
LANTERNS=[(path_x(-1.5)-1.25,-1.5,1.78),(path_x(-.2)+1.25,-.2,1.78),(path_x(1.1)-1.25,1.1,1.78),
 (-1.9,-1.9,1.78),(2.3,-1.9,1.78),(-.4,-4.2,1.9)]
def render(W=480,H=270,night=False,scale=28.5,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(26,36,52) if night else (150,172,164)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.88-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
 if backdrop:
  sky=[(134,160,158),(144,170,166),(152,178,170)] if not night else [(20,30,48),(24,36,54),(28,42,60)]
  for i,c in enumerate(sky): dr.rectangle([0,i*20,W,(i+1)*20],fill=c)
  hill=(80,100,80) if not night else (24,38,46)
  dr.polygon([(0,44),(80,20),(170,34),(260,14),(350,32),(430,18),(W,36),(W,66),(0,66)],fill=hill)
  pine=(58,80,60) if not night else (18,32,38); rr=random.Random(99)
  for x in range(-10,W+10,15):
   h=rr.uniform(18,34); base=64+rr.uniform(-3,4)
   dr.polygon([(x-8,base),(x,base-h),(x+8,base)],fill=pine)
   dr.polygon([(x-6,base-h*.45),(x,base-h*1.18),(x+6,base-h*.45)],fill=pine)
  if night:  # moon
   dr.ellipse([W-72,12,W-44,40],fill=(226,232,220,255)); dr.ellipse([W-80,8,W-52,36],fill=sky[0]+(255,))
 def sn(col,light):
  cc=shade(col,light*(.38 if night else 1.))
  if night: cc=tuple(min(1,cc[i]*[.7,.84,1.32][i]+[.012,.028,.07][i]) for i in range(3))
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
   dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(30,40,18,66 if not night else 46))
 tris=[]
 for name,x,z,sc,rot in (items if items is not None else P): draw(by[name],x,z,sc,rot,tris)
 for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
 if night and items is None:
  for x,z,y in LANTERNS:
   px,py,_=proj((x,y,z))
   for rad,a in [(30,10),(18,18),(8,40)]:
    dr.ellipse([px-rad,py-rad*.45,px+rad,py+rad*.45],fill=(255,176,92,a))
   dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,226,172,255))
 return img
stats=[]
for m in ALL:
 p=os.path.join(OUT,m.name+".glb")
 if m in NEW: write_glb(m,p)
 chk=read_glb(p); assert len(chk.tris)==len(m.tris),m.name
 mn,mx=m.bounds()
 stats.append(dict(name=m.name,tris=len(m.tris),size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
  min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p),
  origin="reused envkit2 verbatim" if m in REUSED else "new graveyard1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,1260),(186,194,180)); dr=ImageDraw.Draw(sheet)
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
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","crypt","statue","obelisk","gate","wall","fence","lantern_post")) or s["name"] in ("env_stump","env_fallen_log") else "none_walkthrough",
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .75),3),"height_m":s["size_m"][1]},
 "anchors":{"crypt_door":[0,.95,-1.18],"crypt_window":[0,2.25,-1.02]} if s["name"]=="grave_crypt_e" else
  ({"lantern_l":[-.83,2.02,0],"lantern_r":[.83,2.02,0],"crest":[0,2.78,-.2]} if s["name"]=="grave_gate_arch_g" else
  ({"lantern":[0,1.78,0]} if s["name"]=="grave_lantern_post_i" else {})),
 "lod1":"halve blob rings/segments; drop moss/flowers/inscription lines; fence pickets halve; canopy -> 2 blobs",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":round(sc,3),"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"total tris",sum(s['tris'] for s in stats))
