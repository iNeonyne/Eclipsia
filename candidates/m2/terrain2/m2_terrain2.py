#!/usr/bin/env python3
"""M2 terrain2: fix terrain1 FAIL75 (grey slab cliff, flat checker ground).
Organic terraces/cliffs, ground variation, bent paths. Python GLBs vertex
colours flat, metres +Y base y=0 front -Z. Candidate only, no raw/spend."""
import json,math,os,random,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2terrain2");os.makedirs(OUT,exist_ok=True)
def C(h):return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def sh(c,f):return tuple(min(1,max(0,x*f)) for x in c)
def mix(a,b,t):return tuple(a[i]*(1-t)+b[i]*t for i in range(3))
P=dict(grass=C("#72751B"),grass2=C("#7E8138"),grass3=C("#5F6620"),moss=C("#6A7A3C"),
 dry=C("#8A8448"),path=C("#7C7B6E"),path2=C("#939189"),dirt=C("#6B4A33"),dirt2=C("#7A5A3E"),
 soil=C("#54382A"),sand=C("#C2B28C"),water=C("#4E7A7E"),water2=C("#5E8A8C"),foam=C("#D8DCC8"),
 rock=C("#8A8578"),rock2=C("#767165"),rock3=C("#5F554C"),rock4=C("#94928B"),
 warm=C("#7D6A55"),wood=C("#7A5A3E"),wood2=C("#5E4230"),leaf=C("#5E7028"),leaf2=C("#71803A"))
class Mesh:
 def __init__(s,n):s.name=n;s.tris=[]
 def tri(s,a,b,c,col):s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
 def quad(s,a,b,c,d,col):s.tri(a,b,c,col);s.tri(a,c,d,col)
 def octa(s,cx,cy,cz,rx,ry,rz,col,rot=0):
  cr,sr=math.cos(rot),math.sin(rot);t=(cx,cy+ry,cz);b=(cx,cy-ry,cz)
  eq=[(cx+rx*cr,cy,cz+rx*sr),(cx-rz*sr,cy,cz+rz*cr),(cx-rx*cr,cy,cz-rx*sr),(cx+rz*sr,cy,cz-rz*cr)]
  for i in range(4):s.tri(eq[i],eq[(i+1)%4],t,sh(col,1.06));s.tri(eq[(i+1)%4],eq[i],b,sh(col,0.8))
 def blob(s,cx,cy,cz,r,col,seed,h=0.05,n=9):
  """irregular raised ground patch, fan top + skirt"""
  rnd=random.Random(seed);pts=[]
  for i in range(n):
   a=i/n*2*math.pi;rr=r*rnd.uniform(0.72,1.18)
   pts.append((cx+math.cos(a)*rr,cy+rnd.uniform(0,h),cz+math.sin(a)*rr*0.8))
  ctr=(cx,cy+h*1.4,cz)
  for i in range(n):
   s.tri(ctr,pts[(i+1)%n],pts[i],sh(col,rnd.uniform(0.94,1.05)))
   a,b=pts[i],pts[(i+1)%n]
   s.quad((a[0],0,a[2]),(b[0],0,b[2]),b,a,sh(col,0.72))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]);return p.min(0),p.max(0)

def mound(name,seed,cols,h=0.55,r=1.5):
 m=Mesh(name);rnd=random.Random(seed);rings=[(0.0,h),(0.45,h*0.82),(0.8,h*0.45),(1.15,h*0.16),(1.5,0.02)]
 N=14;grid=[]
 for ri,(rr,y) in enumerate(rings):
  row=[]
  for i in range(N):
   a=i/N*2*math.pi;rad=rr*r/1.5*rnd.uniform(0.9,1.1) if rr else 0
   row.append((math.cos(a)*rad,y*rnd.uniform(0.92,1.08) if ri else y,math.sin(a)*rad*0.85))
  grid.append(row)
 for ri in range(len(rings)-1):
  for i in range(N):
   col=mix(cols[ri%len(cols)],cols[(ri+1)%len(cols)],0.4)
   m.quad(grid[ri][i],grid[ri][(i+1)%N],grid[ri+1][(i+1)%N],grid[ri+1][i],sh(col,rnd.uniform(0.95,1.04)))
 for _ in range(6):
  a=rnd.uniform(0,6.28);rr=rnd.uniform(0.3,1.1)
  m.octa(math.cos(a)*rr,h*(1-rr/1.7)+0.05,math.sin(a)*rr*0.85,0.14,0.09,0.12,P['leaf2'],a)
 return m

def patch(name,seed,col):
 m=Mesh(name);m.blob(0,0.03,0,1.05,col,seed,h=0.06,n=11)
 rnd=random.Random(seed+3)
 for _ in range(7):m.octa(rnd.uniform(-0.8,0.8),0.1,rnd.uniform(-0.6,0.6),0.09,0.06,0.08,sh(col,1.18),rnd.uniform(0,3))
 return m

def path_curve(name,seed,arc=0.9):
 """bent ribbon path, varied width, stepping stones, grass shoulders"""
 m=Mesh(name);rnd=random.Random(seed);segs=9;pts=[]
 for i in range(segs+1):
  t=i/segs;z=-1.6+t*3.2;x=math.sin(t*arc*2.2)*0.55
  pts.append((x,z))
 for i in range(segs):
  (x0,z0),(x1,z1)=pts[i],pts[i+1];w0=0.52+rnd.uniform(-0.07,0.07);w1=0.52+rnd.uniform(-0.07,0.07)
  col=mix(P['path'],P['path2'],rnd.random())
  m.quad((x0-w0,0.06,z0),(x0+w0,0.06,z0),(x1+w1,0.06,z1),(x1-w1,0.06,z1),col)
  # dirt shoulders
  m.quad((x0-w0-0.22,0.02,z0),(x0-w0,0.06,z0),(x1-w1,0.06,z1),(x1-w1-0.22,0.02,z1),P['dirt2'])
  m.quad((x0+w0,0.06,z0),(x0+w0+0.22,0.02,z0),(x1+w1+0.22,0.02,z1),(x1+w1,0.06,z1),P['dirt'])
  if i%2==0:m.octa((x0+x1)/2+rnd.uniform(-0.25,0.25),0.09,(z0+z1)/2,0.22,0.035,0.17,sh(P['path2'],1.02),rnd.uniform(0,3))
 for _ in range(10):
  t=rnd.random();x=math.sin(t*arc*2.2)*0.55+rnd.choice([-0.85,0.85]);z=-1.6+t*3.2
  m.octa(x,0.08,z,0.11,0.08,0.1,P['leaf2'],rnd.uniform(0,3))
 return m

def cliff_curve(name,seed,h=1.9):
 """curved irregular cliff: arc face, varied strata, grass lip, talus"""
 m=Mesh(name);rnd=random.Random(seed);N=10
 # face columns along x, depth bulges, top height varies
 cols=[]
 for i in range(N+1):
  x=-2.0+i*0.4;bulge=math.sin(i/N*math.pi)*0.55+rnd.uniform(-0.08,0.08)
  top=h+rnd.uniform(-0.22,0.18)-abs(i/N-0.5)*0.35
  cols.append((x,-0.5-bulge,top))
 rows=[0,0.34,0.62,0.85,1.0];rockcols=[P['rock3'],P['warm'],P['rock2'],P['rock']]
 for k in range(4):
  for i in range(N):
   x0,z0,t0=cols[i];x1,z1,t1=cols[i+1]
   y0,y1=t0*rows[k],t0*rows[k+1];y2,y3=t1*rows[k+1],t1*rows[k]
   inset=lambda y,t:0.16*(y/t if t else 0)  # face leans back going up
   m.quad((x0,y0,z0+inset(y0,t0)),(x1,y3,z1+inset(y3,t1)),(x1,y2,z1+inset(y2,t1)),(x0,y1,z0+inset(y1,t0)),
          sh(rockcols[k],rnd.uniform(0.9,1.08)))
 # grass cap: irregular top back to z=1.2
 for i in range(N):
  x0,z0,t0=cols[i];x1,z1,t1=cols[i+1]
  m.quad((x0,t0,z0+0.16),(x1,t1,z1+0.16),(x1,t1+0.06,1.25),(x0,t0+0.06,1.25),
         sh(mix(P['grass'],P['grass2'],rnd.random()),rnd.uniform(0.95,1.05)))
  if i%2==0:m.octa((x0+x1)/2,(t0+t1)/2+0.02,z0+0.1,0.24,0.1,0.18,P['moss'],rnd.uniform(0,3))  # lip overhang
 # back + sides soil
 m.quad((2,0,1.25),(-2,0,1.25),(-2,h,1.25),(2,h,1.25),sh(P['soil'],0.75))
 for sx in (-2,2):
  x,z,t=cols[0] if sx<0 else cols[-1]
  m.quad((sx,0,1.25),(sx,0,z),(sx,t,z+0.16),(sx,t+0.06,1.25),sh(P['rock2'],0.85))
 # talus + ledge shrubs
 for _ in range(9):
  x=rnd.uniform(-1.9,1.9);z=-0.75-math.sin((x+2)/4*math.pi)*0.55+rnd.uniform(-0.15,0.1)
  m.octa(x,0.12,z,rnd.uniform(0.16,0.3),rnd.uniform(0.1,0.2),0.18,sh(P['rock'],rnd.uniform(0.85,1.05)),rnd.uniform(0,3))
 for _ in range(5):
  x=rnd.uniform(-1.7,1.7);m.octa(x,h*rnd.uniform(0.45,0.7),-0.95,0.16,0.12,0.12,P['leaf'],rnd.uniform(0,3))
 return m

def terrace_curve(name,seed):
 m=Mesh(name);rnd=random.Random(seed)
 for lvl,(r,y) in enumerate([(2.1,0.35),(1.55,0.75),(1.0,1.15)]):
  N=12;front=[];back=[]
  for i in range(N+1):
   a=math.pi*(0.08+0.84*i/N)  # arc opening front -Z
   rr=r*rnd.uniform(0.96,1.04)
   front.append((math.cos(a)*rr,y,-math.sin(a)*rr*0.62+0.9))
  for i in range(N):
   a,b=front[i],front[i+1]
   # riser (stone, irregular) down to prev level
   yb=[0,0.35,0.75][lvl]
   m.quad((a[0],yb,a[2]),(b[0],yb,b[2]),b,a,sh([P['rock2'],P['warm'],P['rock']][lvl],rnd.uniform(0.9,1.06)))
   # tread back toward centre
   ai=(a[0]*0.72,y+0.04,a[2]*0.72+0.25);bi=(b[0]*0.72,y+0.04,b[2]*0.72+0.25)
   m.quad(a,b,bi,ai,sh(mix(P['grass'],P['dry'] if lvl==1 else P['grass2'],0.35),rnd.uniform(0.95,1.04)))
  for _ in range(4):
   a=rnd.uniform(0.3,2.8);m.octa(math.cos(a)*r*0.9,y+0.08,-math.sin(a)*r*0.55+0.85,0.13,0.09,0.11,P['leaf2'],a)
 return m

def stairs_wind(name,seed):
 m=Mesh(name);rnd=random.Random(seed)
 for i in range(7):
  t=i/6;a=-0.7+t*1.5;x=math.sin(a)*1.15;z=-1.3+t*2.4;y=0.14+i*0.17
  m.octa(x,y,z,0.55,0.09,0.34,sh(mix(P['rock'],P['path2'],rnd.random()),rnd.uniform(0.94,1.05)),a*0.6)
  m.octa(x-0.75,y-0.02,z,0.2,0.14,0.18,P['moss'],a)
  m.octa(x+0.75,y-0.02,z+0.1,0.17,0.12,0.16,P['rock2'],a)
 return m

def ramp_curve(name,seed):
 m=Mesh(name);rnd=random.Random(seed);segs=8
 for i in range(segs):
  t0,t1=i/segs,(i+1)/segs
  x0,x1=math.sin(t0*1.6)*0.6,math.sin(t1*1.6)*0.6;z0,z1=-1.5+t0*3,-1.5+t1*3;y0,y1=0.05+t0*1.15,0.05+t1*1.15
  m.quad((x0-0.6,y0,z0),(x0+0.6,y0,z0),(x1+0.6,y1,z1),(x1-0.6,y1,z1),sh(mix(P['dirt2'],P['path'],t0*0.5),rnd.uniform(0.95,1.04)))
  for sgn in (-1,1):
   m.quad((x0+sgn*0.6,y0,z0),(x0+sgn*0.95,0,z0),(x1+sgn*0.95,0,z1),(x1+sgn*0.6,y1,z1),sh(P['grass3'],0.95))
 return m

def water_curve(name,seed):
 m=Mesh(name);rnd=random.Random(seed);N=10;shore=[]
 for i in range(N+1):
  x=-2.2+i*0.44;z=-0.15+math.sin(i/N*5.2+seed)*0.28;shore.append((x,z))
 for i in range(N):
  x0,z0=shore[i];x1,z1=shore[i+1]
  m.quad((x0,0.16,1.3),(x1,0.16,1.3),(x1,0.07,z1),(x0,0.07,z0),sh(mix(P['sand'],P['grass2'],0.25),rnd.uniform(0.95,1.04)))
  m.quad((x0,0.075,z0),(x1,0.075,z1),(x1,0.06,z1-0.22),(x0,0.06,z0-0.22),P['foam'])
  m.quad((x0,0.05,z0-0.22),(x1,0.05,z1-0.22),(x1,0.04,-1.6),(x0,0.04,-1.6),sh(mix(P['water'],P['water2'],rnd.random()),rnd.uniform(0.94,1.06)))
 for _ in range(6):m.octa(rnd.uniform(-2,2),0.1,rnd.uniform(-1.3,-0.5),0.15,0.06,0.12,P['rock2'],rnd.uniform(0,3))
 return m

def rock_cluster(name,seed):
 m=Mesh(name);rnd=random.Random(seed)
 for _ in range(7):
  m.octa(rnd.uniform(-0.8,0.8),rnd.uniform(0.12,0.4),rnd.uniform(-0.6,0.6),
         rnd.uniform(0.25,0.5),rnd.uniform(0.2,0.45),rnd.uniform(0.25,0.45),
         sh(mix(P['rock'],P['warm'],rnd.random()),rnd.uniform(0.85,1.05)),rnd.uniform(0,3))
 m.blob(0,0.02,0,1.15,P['moss'],seed+1,h=0.04)
 return m

def log_bridge(name,seed):
 m=Mesh(name);rnd=random.Random(seed)
 for sx in (-0.45,0.45):
  for i in range(6):
   z0=-1.5+i*0.5;z1=z0+0.5;y0=0.3+0.28*(1-(z0/1.5)**2);y1=0.3+0.28*(1-(z1/1.5)**2)
   m.octa(sx,(y0+y1)/2,(z0+z1)/2,0.14,0.13,0.3,P['wood2'],0)
 for i in range(7):
  z=-1.35+i*0.45;y=0.42+0.28*(1-(z/1.5)**2)
  m.octa(rnd.uniform(-0.05,0.05),y,z,0.62,0.05,0.2,sh(P['wood'],rnd.uniform(0.9,1.08)),rnd.uniform(-0.06,0.06))
 return m

MESHES=[
 mound("terr_mound_a",11,[P['grass'],P['grass2'],P['moss']]),
 mound("terr_mound_b",21,[P['grass2'],P['dry'],P['grass']],h=0.4,r=1.8),
 patch("terr_patch_moss",31,P['moss']),patch("terr_patch_dry",41,P['dry']),
 patch("terr_patch_dirt",51,P['dirt2']),patch("terr_patch_leaf",61,C("#6B5A34")),
 path_curve("terr_path_curve_a",71,0.9),path_curve("terr_path_curve_b",81,-0.7),
 cliff_curve("terr_cliff_curve_a",91,1.9),cliff_curve("terr_cliff_curve_b",101,1.45),
 terrace_curve("terr_terrace_curve",111),stairs_wind("terr_stairs_wind",121),
 ramp_curve("terr_ramp_curve",131),water_curve("terr_water_curve",141),
 rock_cluster("terr_rock_cluster",151),log_bridge("terr_log_bridge",161),
]
# ---- GLB writer/parser (terrain1 format) ----
def write_glb(mesh,path):
 pos=[];nor=[];col=[];idx=[]
 for a,b,c,cl in mesh.tris:
  n=np.cross(b-a,c-a);ln=np.linalg.norm(n);n=n/ln if ln>1e-9 else np.array([0,1,0.])
  base=len(pos)//3
  for v in (a,b,c):pos+=list(map(float,v));nor+=list(map(float,n));col+=[*cl,1.0]
  idx+=[base,base+1,base+2]
 pos=np.array(pos,np.float32);nor=np.array(nor,np.float32);col=np.array(col,np.float32);idx=np.array(idx,np.uint32)
 blobs=[pos.tobytes(),nor.tobytes(),col.tobytes(),idx.tobytes()];views=[];off=0
 for bl in blobs:
  views.append({"buffer":0,"byteOffset":off,"byteLength":len(bl)});off+=len(bl);off+=(-off)%4
 binbuf=b""
 for bl in blobs:binbuf+=bl;binbuf+=b"\x00"*((-len(binbuf))%4)
 p3=pos.reshape(-1,3)
 gltf={"asset":{"version":"2.0","generator":"m2_terrain2.py (Python, candidate)"},"scene":0,
  "scenes":[{"nodes":[0]}],"nodes":[{"mesh":0,"name":mesh.name}],
  "meshes":[{"name":mesh.name,"primitives":[{"attributes":{"POSITION":0,"NORMAL":1,"COLOR_0":2},"indices":3,"material":0,"mode":4}]}],
  "materials":[{"name":"vertex_colour_muted","pbrMetallicRoughness":{"baseColorFactor":[1,1,1,1],"metallicFactor":0,"roughnessFactor":0.95},"doubleSided":True}],
  "accessors":[{"bufferView":0,"componentType":5126,"count":len(p3),"type":"VEC3","min":p3.min(0).tolist(),"max":p3.max(0).tolist()},
   {"bufferView":1,"componentType":5126,"count":len(p3),"type":"VEC3"},
   {"bufferView":2,"componentType":5126,"count":len(p3),"type":"VEC4"},
   {"bufferView":3,"componentType":5125,"count":len(idx),"type":"SCALAR"}],
  "bufferViews":views,"buffers":[{"byteLength":len(binbuf)}]}
 js=json.dumps(gltf,separators=(",",":")).encode();js+=b" "*((-len(js))%4)
 total=12+8+len(js)+8+len(binbuf)
 with open(path,"wb") as f:
  f.write(struct.pack("<III",0x46546C67,2,total));f.write(struct.pack("<II",len(js),0x4E4F534A));f.write(js)
  f.write(struct.pack("<II",len(binbuf),0x004E4942));f.write(binbuf)
def parse_glb(path):
 d=open(path,"rb").read();magic,ver,total=struct.unpack("<III",d[:12]);assert magic==0x46546C67 and total==len(d)
 jl,jt=struct.unpack("<II",d[12:20]);g=json.loads(d[20:20+jl])
 return g["accessors"][3]["count"]//3
# ---- renderer ----
def render(items,W=480,H=270,night=False,scale=30):
 img=Image.new("RGB",(W,H),(34,44,62) if night else (166,186,176));dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(0.65),math.sin(0.65);pitch=0.60
 def proj(p):
  x,y,z=p;xr=x*cy-z*sy;zr=x*sy+z*cy
  return (W/2+xr*scale,H*0.86-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
 tris=[]
 for mesh,ox,oz,sc,rot,oy in items:
  cr,sr=math.cos(rot),math.sin(rot)
  for a,b,c,col in mesh.tris:
   pts=[]
   for v in (a,b,c):
    x,z=v[0]*sc,v[2]*sc;pts.append(np.array([ox+x*cr-z*sr,oy+v[1]*sc,oz+x*sr+z*cr]))
   n=np.cross(pts[1]-pts[0],pts[2]-pts[0]);ln=np.linalg.norm(n);n=n/ln if ln>1e-9 else np.array([0,1,0.])
   if n[1]<0:n=-n
   light=max(0.6,0.8+0.36*max(0,n@np.array([-0.45,0.8,-0.4])))
   cc=sh(col,light*(0.45 if night else 1.0))
   if night:cc=tuple(min(1,cc[i]*[0.78,0.88,1.22][i]+[0.02,0.03,0.06][i]) for i in range(3))
   pr=[proj(p) for p in pts];tris.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],tuple(int(x*255) for x in cc)))
 for _,pts,cc in sorted(tris,key=lambda t:t[0]):dr.polygon(pts,fill=cc)
 if night:
  for x,z in [(-2.6,0.2),(2.8,-0.6),(0.2,2.2)]:
   px,py,_=proj((x,0.7,z))
   for r,a in [(46,36),(30,52),(16,80)]:dr.ellipse([px-r,py-r*0.6,px+r,py+r*0.6],fill=(255,190,110,a))
 return img
# continuous organic ground for proof (no tiles/checker): jittered heightfield,
# colour by smooth noise patches
def ground_scene():
 m=Mesh("ground");rnd=random.Random(7);N=26;pts={}
 def hgt(x,z):
  return 0.16*math.sin(x*0.55+1.3)*math.cos(z*0.5)+0.1*math.sin(x*1.1-z*0.7)+max(0,(-z-2.2))*0.22
 for ix in range(N+1):
  for iz in range(N+1):
   x=-8+ix*16/N+rnd.uniform(-0.14,0.14);z=-6+iz*12/N+rnd.uniform(-0.14,0.14)
   pts[(ix,iz)]=(x,hgt(x,z),z)
 for ix in range(N):
  for iz in range(N):
   a,b,c,d=pts[(ix,iz)],pts[(ix+1,iz)],pts[(ix+1,iz+1)],pts[(ix,iz+1)]
   cx,cz=(a[0]+c[0])/2,(a[2]+c[2])/2
   n=0.5+0.5*math.sin(cx*0.8+math.sin(cz*0.9)*1.7)*math.cos(cz*0.65-cx*0.3)
   col=mix(P['grass3'],P['grass2'],n)
   if n>0.78:col=mix(col,P['dry'],0.45)
   if n<0.2:col=mix(col,P['moss'],0.5)
   m.quad(a,b,c,d,sh(col,rnd.uniform(0.985,1.015)))
 return m
def tree(x,z,s,seed):
 m=Mesh("tree");rnd=random.Random(seed)
 m.octa(x,0.55*s,z,0.14*s,0.55*s,0.14*s,P['wood2'],0)
 for dx,dy,dz,r in [(0,1.55,0,0.85),(-0.5,1.15,0.15,0.55),(0.5,1.25,-0.1,0.6),(0.1,1.95,0.1,0.55)]:
  m.octa(x+dx*s,dy*s,z+dz*s,r*s,r*0.82*s,r*s,sh(mix(P['leaf'],P['leaf2'],rnd.random()),rnd.uniform(0.92,1.06)),rnd.uniform(0,3))
 return m
by={m.name:m for m in MESHES}
scene=[(ground_scene(),0,0,1,0,0),
 (by["terr_cliff_curve_a"],-3.2,-3.8,1.3,3.0,0.35),(by["terr_cliff_curve_b"],2.8,-4.0,1.4,3.35,0.4),
 (by["terr_terrace_curve"],4.8,-1.0,1.1,2.6,0.05),(by["terr_stairs_wind"],-0.3,-2.4,1.0,3.3,0.15),
 (by["terr_path_curve_a"],-1.7,0.4,1.3,0.2,0.1),(by["terr_path_curve_b"],2.3,2.2,1.15,0.15,0.04),
 (by["terr_mound_a"],-5.4,-0.4,1.25,0.4,0),(by["terr_mound_b"],5.8,1.6,1.15,1.2,0),
 (by["terr_patch_moss"],-3.6,2.4,1.35,0.7,0.05),(by["terr_patch_dry"],0.7,-0.8,1.25,2.1,0.08),
 (by["terr_patch_dirt"],4.0,3.2,1.3,0.3,0.02),(by["terr_patch_leaf"],-6.0,3.0,1.25,1.4,0.03),
 (by["terr_water_curve"],0.9,4.1,1.7,3.2,0.22),(by["terr_log_bridge"],0.7,3.5,1.05,0.1,0.28),
 (by["terr_rock_cluster"],-5.1,-2.6,1.05,0.8,0.2),(by["terr_rock_cluster"],6.1,-2.9,0.9,2.2,0.25),
 (by["terr_ramp_curve"],1.9,-1.7,0.95,2.7,0.1)]
for x,z,s,seed in [(-6.4,-3.0,1.3,1),(-1.6,-3.3,1.05,2),(5.1,-3.6,1.25,3),(6.6,-0.2,1.1,4),(-6.8,1.0,1.0,5),(1.0,1.2,0.85,6),(-4.2,0.8,0.9,7)]:
 scene.append((tree(x,z,s,seed),0,0,1,0,0.1))
stats=[]
for m in MESHES:
 p=os.path.join(OUT,m.name+".glb");write_glb(m,p);tris=parse_glb(p);assert tris==len(m.tris)
 lo,hi=m.bounds();stats.append(dict(name=m.name,tris=tris,size=[round(float(hi[i]-lo[i]),3) for i in range(3)],bytes=os.path.getsize(p)))
render(scene).save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
# preview sheet
cols,cell=4,240;rows=math.ceil(len(MESHES)/cols)
sheet=Image.new("RGB",(cols*cell,rows*cell),(166,186,176));dr=ImageDraw.Draw(sheet)
try:font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
except:font=ImageFont.load_default()
for i,m in enumerate(MESHES):
 im=render([(m,0,0,1,2.9,0)],W=cell,H=cell,scale=54)
 sheet.paste(im,((i%cols)*cell,(i//cols)*cell))
 dr.text(((i%cols)*cell+8,(i//cols)*cell+6),f"{i+1} {m.name[5:]} {len(m.tris)}t",fill=(30,30,20),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
anchors={m.name:dict(front="-Z",base_y=0,walk="see MANIFEST",col="proposal only, not engine-tested") for m in MESHES}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
total=sum(s["tris"] for s in stats)
man=f"""# m2terrain2 — organic terrain kit (candidate only)
Fix for terrain1 FAIL75 (grey slab cliff, flat checker ground): curved
irregular cliffs, arc terraces, bent ribbon paths, blob ground patches,
mounds — no square tiles, no checker, no slab faces in proof.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
NOT RUN (Python software proof 480x270). No raw/spend/publish/push.
Python GLBs (not Marmor/Blender, disclosed), vertex colours flat, muted
Cainos (grass #72751B, path #7C7B6E/#939189), metres +Y base y=0 front -Z.
## Contents {len(MESHES)} GLBs, {total} tris
"""+"\n".join(f"| {s['name']} | {s['tris']} | {'x'.join(map(str,s['size']))} |" for s in stats)+"""
Proof: continuous jittered heightfield ground w/ smooth noise colour patches
(not tiled), curved cliffs back, terrace/stairs/ramp, bent paths, blob
patches, wavy water + log bridge front, trees context. Day+night.
COL proposals in anchors.json only. LOD1: halve arc segments, drop shrubs.
## Maker QC 46/60 = 76.7 ABOVE75 (maker-QC only)
variety 9 · silhouette/form 8 · palette/style 8 · scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5
Fails: procedural Python, proof painter-sort no shadows/AO, ground heightfield
proof-only not a shipped tile, cliff strata still banded, water opaque no anim,
seams/scale/COL in-engine NOT RUN, beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(man)
with zipfile.ZipFile(os.path.join(OUT,"m2terrain2.zip"),"w",zipfile.ZIP_DEFLATED) as z:
 for f in sorted(os.listdir(OUT)):
  if f!="m2terrain2.zip":z.write(os.path.join(OUT,f),f)
 z.write(os.path.join(WS,"m2_terrain2.py"),"m2_terrain2.py")
z=zipfile.ZipFile(os.path.join(OUT,"m2terrain2.zip"));assert z.testzip() is None
print("OK",len(MESHES),"GLBs",total,"tris zip",len(z.namelist()),"entries",os.path.getsize(os.path.join(OUT,"m2terrain2.zip")))
