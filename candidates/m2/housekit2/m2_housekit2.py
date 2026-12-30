#!/usr/bin/env python3
"""M2 housekit2: fix FAIL75 flat-slab/sparse. Reuse housekit1 houses verbatim +
envkit2/props1 context, new town-context GLBs, dense clustered terraced town
proof 480x270 day/night. Candidate only. Python vertex-colour GLB, no raw/spend."""
import json, math, os, random, shutil, struct, zipfile, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,'m2housekit2'); os.makedirs(OUT,exist_ok=True)
random.seed(7); np.random.seed(7)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
PAL=dict(grass=C('#72751B'),grassD=C('#5F6418'),grassL=C('#82851F'),moss=C('#66702A'),dry=C('#8A8A4A'),
 dirt=C('#8A7558'),dirtD=C('#6B5A44'),stone=C('#878579'),stoneD=C('#6E6C62'),stoneL=C('#9A988C'),
 timber=C('#5F4630'),timberD=C('#4F2913'),leaf=C('#5C6B2E'),leafD=C('#4A5A26'),leafL=C('#6E7D36'),
 soil=C('#5A4632'),crop=C('#7A8A3A'),win=C('#FFC978'))

class Mesh:
 def __init__(s,name): s.name=name; s.v=[]; s.n=[]; s.c=[]; s.i=[]
 def tri(s,a,b,c,col):
  a,b,c=[np.array(x,float) for x in (a,b,c)]; n=np.cross(b-a,c-a); l=np.linalg.norm(n)
  if l<1e-9: return
  n=n/l; base=len(s.v)
  for p in (a,b,c): s.v.append(p); s.n.append(n); s.c.append(col)
  s.i+=[base,base+1,base+2]
 def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
 def obb(s,ctr,u,v,w,col):
  ctr,u,v,w=[np.array(x,float) for x in (ctr,u,v,w)]; p={}
  for su in (-1,1):
   for sv in (-1,1):
    for sw in (-1,1): p[(su,sv,sw)]=ctr+su*u+sv*v+sw*w
  faces=[((-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)),((1,-1,-1),(-1,-1,-1),(-1,1,-1),(1,1,-1)),
   ((1,-1,1),(1,-1,-1),(1,1,-1),(1,1,1)),((-1,-1,-1),(-1,-1,1),(-1,1,1),(-1,1,-1)),
   ((-1,1,1),(1,1,1),(1,1,-1),(-1,1,-1)),((-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1))]
  for f in faces: s.quad(*[p[x] for x in f],col)
 def box(s,cx,cy,cz,sx,sy,sz,col): s.obb((cx,cy,cz),(sx/2,0,0),(0,sy/2,0),(0,0,sz/2),col)
 def blob(s,cx,cy,cz,r,col,squash=0.75,seed=1):
  rng=random.Random(seed); rings=[(-0.75,0.55),(-0.25,0.92),(0.3,0.85),(0.8,0.45)]
  pts=[]
  for yy,rr in rings:
   ring=[]
   for k in range(7):
    a=k/7*2*math.pi+rng.uniform(-0.15,0.15); rad=r*rr*rng.uniform(0.85,1.1)
    ring.append((cx+math.cos(a)*rad,cy+yy*r*squash,cz+math.sin(a)*rad))
   pts.append(ring)
  top=(cx,cy+r*squash,cz); bot=(cx,cy-r*squash,cz)
  for i in range(len(pts)-1):
   for k in range(7):
    s.quad(pts[i][k],pts[i][(k+1)%7],pts[i+1][(k+1)%7],pts[i+1][k],
           [col,PAL['leafD'],PAL['leafL']][(i+k)%3] if col in (PAL['leaf'],PAL['leafD']) else col)
  for k in range(7):
   s.tri(pts[-1][k],pts[-1][(k+1)%7],top,col); s.tri(pts[0][(k+1)%7],pts[0][k],bot,col)
 def stats(s):
  v=np.array(s.v); return dict(tris=len(s.i)//3,verts=len(s.v),
   min=v.min(0).round(3).tolist(),max=v.max(0).round(3).tolist(),
   size=(v.max(0)-v.min(0)).round(3).tolist())

def write_glb(path,meshes):
 bin_parts=[]; views=[]; accessors=[]; gltf_meshes=[]; nodes=[]; offset=0
 def add(arr,dtype,typ):
  nonlocal offset
  raw=arr.astype(dtype).tobytes(); raw+=b'\0'*((4-len(raw)%4)%4)
  views.append(dict(buffer=0,byteOffset=offset,byteLength=len(raw))); bin_parts.append(raw); offset+=len(raw)
  acc=dict(bufferView=len(views)-1,componentType={np.float32:5126,np.uint32:5125}[dtype],count=len(arr),type=typ)
  if typ=='VEC3': acc['min']=arr.min(0).tolist(); acc['max']=arr.max(0).tolist()
  accessors.append(acc); return len(accessors)-1
 for i,m in enumerate(meshes):
  v=np.array(m.v,np.float32); n=np.array(m.n,np.float32)
  c=np.array([[*col,1.0] for col in m.c],np.float32); idx=np.array(m.i,np.uint32)
  prim=dict(attributes=dict(POSITION=add(v,np.float32,'VEC3'),NORMAL=add(n,np.float32,'VEC3'),
   COLOR_0=add(c,np.float32,'VEC4')),indices=add(idx,np.uint32,'SCALAR'),material=0)
  gltf_meshes.append(dict(name=m.name,primitives=[prim])); nodes.append(dict(name=m.name,mesh=i))
 blob=b''.join(bin_parts)
 gltf=dict(asset=dict(version='2.0',generator='m2_housekit2 python'),scene=0,
  scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=gltf_meshes,
  materials=[dict(name='vertex_colour',pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],
   roughnessFactor=0.95,metallicFactor=0),doubleSided=True)],
  accessors=accessors,bufferViews=views,buffers=[dict(byteLength=len(blob))])
 js=json.dumps(gltf).encode(); js+=b' '*((4-len(js)%4)%4)
 with open(path,'wb') as f:
  f.write(struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(blob)))
  f.write(struct.pack('<II',len(js),0x4E4F534A)); f.write(js)
  f.write(struct.pack('<II',len(blob),0x004E4942)); f.write(blob)

def parse_glb(path):
 d=open(path,'rb').read(); assert d[:4]==b'glTF',path
 ln=struct.unpack('<I',d[12:16])[0]; g=json.loads(d[20:20+ln])
 return dict(bytes=len(d),sha256=hashlib.sha256(d).hexdigest()[:16],
  nodes=[n['name'] for n in g['nodes']],
  tris=sum(g['accessors'][m['primitives'][0]['indices']]['count']//3 for m in g['meshes']))

def load_glb_tris(path):
 """Return list of (pts3x3, normal, colour) skipping LOD/COL/anchor nodes."""
 d=open(path,'rb').read(); ln=struct.unpack('<I',d[12:16])[0]; g=json.loads(d[20:20+ln])
 off=20+ln; bln=struct.unpack('<I',d[off:off+4])[0]; blob=d[off+8:off+8+bln]
 def acc_data(ai):
  a=g['accessors'][ai]; v=g['bufferViews'][a['bufferView']]
  dt={5126:np.float32,5125:np.uint32,5123:np.uint16}[a['componentType']]
  ncomp={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]
  arr=np.frombuffer(blob,dtype=dt,count=a['count']*ncomp,offset=v.get('byteOffset',0))
  return arr.reshape(-1,ncomp) if ncomp>1 else arr
 tris=[]
 for node in g['nodes']:
  name=node.get('name','')
  if 'mesh' not in node or '_LOD' in name or '_COL' in name or name.startswith('COL_') or name.startswith('anchor'):
   continue
  for prim in g['meshes'][node['mesh']]['primitives']:
   pos=acc_data(prim['attributes']['POSITION']).astype(float)
   nor=acc_data(prim['attributes']['NORMAL']).astype(float)
   col=acc_data(prim['attributes']['COLOR_0']).astype(float)[:,:3]
   idx=acc_data(prim['indices']).astype(int)
   for k in range(0,len(idx),3):
    ii=idx[k:k+3]; tris.append((pos[ii],nor[ii[0]],tuple(col[ii[0]])))
 return tris

# ---------- new town-context GLBs ----------
def terrace():
 m=Mesh('town_terrace_platform')
 m.box(0,0.7,0,8.4,1.4,6.4,PAL['stoneD'])                    # retaining body
 for i in range(14):                                          # front stone course
  m.box(-3.9+i*0.6,0.42,3.24,0.52,0.65,0.1,[PAL['stone'],PAL['stoneL'],PAL['stoneD']][i%3])
  m.box(-3.6+i*0.6,1.05,3.24,0.52,0.5,0.1,[PAL['stoneL'],PAL['stone']][i%2])
 for sx in (-4.24,4.24):
  for i in range(9): m.box(sx,0.65,-2.7+i*0.68,0.1,0.9,0.6,[PAL['stone'],PAL['stoneD']][i%2])
 m.box(0,1.44,0,8.6,0.14,6.6,PAL['grass'])                    # grass cap, overhang lip
 m.box(-2.2,1.53,1.6,3.4,0.05,2.2,PAL['moss']); m.box(2.6,1.53,-1.4,2.8,0.05,2.6,PAL['dry'])
 for i in range(3): m.box(0,1.12-i*0.36,3.55+i*0.42,1.7,0.24,0.5,PAL['stoneL'])  # steps
 lod=Mesh('town_terrace_platform_LOD1'); lod.box(0,0.7,0,8.4,1.4,6.4,PAL['stoneD']); lod.box(0,1.44,0,8.6,0.14,6.6,PAL['grass'])
 col=Mesh('town_terrace_platform_COL'); col.box(0,0.7,0,8.4,1.4,6.4,(0.5,0.5,0.5))
 return [m,lod,col]
def fence():
 m=Mesh('town_fence_run')
 for i in range(9):
  x=-2+i*0.5; h=0.95+ (0.08 if i%2 else 0)
  m.box(x,h/2,0,0.11,h,0.06,PAL['timber'])
  m.tri((x-0.07,h,0),(x+0.07,h,0),(x,h+0.14,0),PAL['timberD'])
 for yy in (0.32,0.68): m.box(0,yy,0.05,4.1,0.09,0.05,PAL['timberD'])
 lod=Mesh('town_fence_run_LOD1'); lod.box(0,0.5,0,4.1,1.0,0.08,PAL['timber'])
 col=Mesh('town_fence_run_COL'); col.box(0,0.5,0,4.1,1.0,0.2,(0.5,0.5,0.5))
 return [m,lod,col]
def garden():
 m=Mesh('town_garden_plot')
 m.box(0,0.14,0,3.6,0.28,2.6,PAL['soil'])
 for r in range(3):
  z=-0.8+r*0.8; m.box(0,0.34,z,3.3,0.14,0.42,PAL['dirtD'])
  for i in range(6):
   x=-1.4+i*0.56; m.blob(x,0.58,z,0.21,PAL['leaf'],0.8,seed=r*10+i)
 for sx in (-1.85,1.85): m.box(sx,0.3,0,0.12,0.6,2.7,PAL['timber'])
 for sz in (-1.35,1.35): m.box(0,0.3,sz,3.8,0.6,0.12,PAL['timber'])
 lod=Mesh('town_garden_plot_LOD1'); lod.box(0,0.2,0,3.6,0.4,2.6,PAL['soil'])
 col=Mesh('town_garden_plot_COL'); col.box(0,0.2,0,3.6,0.4,2.6,(0.5,0.5,0.5))
 return [m,lod,col]
def hedge():
 m=Mesh('town_hedge')
 for i in range(5): m.blob(-1.6+i*0.8,0.55,0,0.55,PAL['leaf'],0.85,seed=40+i)
 lod=Mesh('town_hedge_LOD1'); lod.box(0,0.55,0,4.0,1.1,1.0,PAL['leafD'])
 col=Mesh('town_hedge_COL'); col.box(0,0.55,0,4.0,1.1,1.0,(0.5,0.5,0.5))
 return [m,lod,col]
def ground_patch():
 m=Mesh('town_ground_patch'); rng=random.Random(3)
 cols=[PAL['moss'],PAL['dry'],PAL['grassL'],PAL['dirt']]
 for i in range(7):
  cx,cz=rng.uniform(-1.6,1.6),rng.uniform(-1.1,1.1); r=rng.uniform(0.7,1.5)
  pts=[(cx+math.cos(k/7*2*math.pi)*r*rng.uniform(0.7,1.15),0.02+i*0.004,
        cz+math.sin(k/7*2*math.pi)*r*0.72*rng.uniform(0.7,1.15)) for k in range(7)]
  for k in range(1,6): m.tri(pts[0],pts[k+1],pts[k],cols[i%4])
 return [m]
def lane_seg():
 m=Mesh('town_lane_segment'); rng=random.Random(5)
 m.box(0,0.03,0,3.2,0.06,2.3,PAL['dirt'])
 for i in range(10):
  m.box(rng.uniform(-1.4,1.4),0.09,rng.uniform(-0.9,0.9),rng.uniform(0.3,0.55),0.07,rng.uniform(0.25,0.45),
        [PAL['stoneL'],PAL['stone'],PAL['dirtD']][i%3])
 for sz in (-1.28,1.28):
  for i in range(6): m.box(-1.4+i*0.56,0.1,sz+rng.uniform(-0.06,0.06),0.34,0.18,0.3,PAL['stoneD'])
 return [m]
def ground_base():
 m=Mesh('town_ground_base'); rng=random.Random(11)
 # subdivided, low-contrast variation + raised back/side rim (height, not slab)
 for gx in range(-33,33,3):
  for gz in range(-19,29,3):
   edge=max(0,(-gz-10)/8)
   h=0.8*edge*edge
   col=[PAL['grass'],PAL['moss'],PAL['grass'],PAL['grassD']][rng.randrange(4)]
   m.box(gx+1.5,h/2-0.08,gz+1.5,3.04,h+0.16,3.04,col)
 return [m]
def hills():
 m=Mesh('town_backdrop_hills'); rng=random.Random(13)
 for i,(x,z,w,h) in enumerate([(-22,-26,30,3.6),(2,-28,34,4.4),(24,-26,28,3.4)]):
  m.tri((x-w/2,0,z),(x+w/2,0,z),(x,h,z-3),C('#5E6B4A') if i%2 else C('#68754F'))
  m.tri((x-w/2,0,z+4),(x+w/2,0,z+4),(x,h,z-3),C('#77855C'))
 for i in range(26):
  x=-28+i*2.2+rng.uniform(-0.5,0.5); z=rng.uniform(-18,-15.5); s=rng.uniform(0.8,1.4)
  m.box(x,0.5*s,z,0.16,1.0*s,0.16,PAL['timberD'])
  m.tri((x-0.7*s,0.8*s,z),(x+0.7*s,0.8*s,z),(x,2.6*s,z),PAL['leafD'])
 return [m]

NEW=dict(town_terrace_platform=terrace,town_fence_run=fence,town_garden_plot=garden,
 town_hedge=hedge,town_ground_patch=ground_patch,town_lane_segment=lane_seg,
 town_ground_base=ground_base,town_backdrop_hills=hills)
new_meta={}
for name,fn in NEW.items():
 meshes=fn(); p=os.path.join(OUT,name+'.glb'); write_glb(p,meshes)
 new_meta[name]=dict(file=name+'.glb',stats=meshes[0].stats(),glb=parse_glb(p))

# ---------- reuse verbatim ----------
REUSE=[('m2housekit1','house_cottage.glb'),('m2housekit1','house_inn_alba.glb'),
 ('m2housekit1','house_smithy.glb'),('m2housekit1','house_elder.glb'),
 ('m2envkit2','env_tree_oak_a.glb'),('m2envkit2','env_tree_pine_b.glb'),
 ('m2envkit2','env_tree_birch_c.glb'),('m2envkit2','env_tree_round_d.glb'),
 ('m2envkit2','env_bush_a.glb'),('m2envkit2','env_bush_berry_b.glb'),
 ('m2envkit2','env_bush_wide_c.glb'),('m2envkit2','env_bush_small_d.glb'),
 ('m2envkit2','env_grass_a.glb'),('m2envkit2','env_grass_tall_b.glb'),
 ('m2envkit2','env_grass_dense_c.glb'),('m2envkit2','env_flower_cream_a.glb'),
 ('m2envkit2','env_flower_rose_b.glb'),('m2envkit2','env_flower_gold_c.glb'),
 ('m2envkit2','env_rock_a.glb'),('m2envkit2','env_rock_tall_b.glb'),
 ('m2envkit2','env_ground_moss.glb'),('m2envkit2','env_ground_dirt.glb'),
 ('m2envkit2','env_ground_drygrass.glb'),('m2envkit2','env_path_stones.glb'),
 ('m2envkit2','env_stump.glb'),('m2envkit2','env_fallen_log.glb'),
 ('m2props1','briar_well.glb'),('m2props1','briar_market_stall.glb'),
 ('m2props1','briar_cart.glb'),('m2props1','briar_crates_barrels.glb'),
 ('m2props1','briar_fence_gate.glb'),('m2props1','briar_lamp_post.glb'),
 ('m2props1','briar_signpost.glb'),('m2props1','briar_bench.glb'),
 ('m2props1','briar_woodpile.glb'),('m2props1','briar_shrine.glb')]
reuse_meta=[]
for src,f in REUSE:
 sp=os.path.join(WS,src,f); dp=os.path.join(OUT,f); shutil.copyfile(sp,dp)
 reuse_meta.append(dict(file=f,source=src,identical=parse_glb(sp)['sha256']==parse_glb(dp)['sha256'],
                        glb=parse_glb(dp)))
assert all(r['identical'] for r in reuse_meta)

# ---------- placements: dense clustered terraced town, organic S lane ----------
P=[]  # asset,x,y,z,ry,scale
def add(a,x,z,ry=0.0,s=1.0,y=0.0): P.append(dict(asset=a,x=round(x,2),y=round(y,2),z=round(z,2),ry=round(ry,3),scale=s))
add('town_ground_base',0,0); add('town_backdrop_hills',0,-9,0,0.72)
# houses on terraces at staggered heights (front -Z -> ry~pi faces camera/lane)
houses=[('house_inn_alba',-5.5,-4.6,math.pi+0.10,1.0,1.05),
        ('house_cottage',-13.2,-1.6,math.pi+0.42,0.95,0.55),
        ('house_elder',4.6,-5.6,math.pi-0.14,1.0,1.45),
        ('house_smithy',12.6,-1.8,math.pi-0.45,0.95,0.65),
        ('house_cottage',-1.2,-8.6,math.pi+0.05,0.82,1.85),
        ('house_elder',13.8,-7.6,math.pi-0.3,0.8,1.7),
        ('house_cottage',-15.4,-7.8,math.pi+0.3,0.85,1.55)]
for a,x,z,ry,s,y in houses:
 add('town_terrace_platform',x,z+0.3,ry-math.pi,1.12*s,y-1.68*s)
 add(a,x,z,ry,s,y)
# organic S lane: lane segments + path stones along curve, lamps/fences flanking
def lane_z(x): return 3.4+1.7*math.sin(x/6.5)
for i,x in enumerate(np.arange(-19,20,2.7)):
 z=lane_z(x); ang=math.atan2(lane_z(x+1)-lane_z(x-1),2)
 add('town_lane_segment',x,z,-ang,1.18,0.02)
 if i%2==0: add('env_path_stones',x+0.6,z+0.2,rng_ry:=random.uniform(0,3),0.9,0.06)
for x in (-14,-7,0,7,14):
 add('briar_lamp_post',x,lane_z(x)-1.9,0,1.0,0.05)
for x in (-16.5,-10.5,9.5,15.5):
 add('town_fence_run',x,lane_z(x)-2.1,-math.atan2(lane_z(x+1)-lane_z(x-1),2),1.0,0.05)
# square props cluster
add('briar_well',0.4,0.6,0.4); add('briar_market_stall',-8.6,0.4,math.pi+0.25,0.95,0.5)
add('briar_cart',7.8,1.2,-0.7); add('briar_crates_barrels',-10.4,1.6,0.5)
add('briar_crates_barrels',9.6,-0.6,1.9,0.9); add('briar_signpost',2.6,2.0,0.3)
add('briar_bench',-2.6,1.8,math.pi); add('briar_bench',5.6,2.2,math.pi-0.4)
add('briar_woodpile',15.6,0.8,0.8,0.9); add('briar_shrine',-17.6,2.6,0.6)
add('briar_fence_gate',-4.2,lane_z(-4.2)-2.0,0.1)
# gardens / hedges in plots
add('town_garden_plot',-12.6,3.4,0.25,1.0,0.05); add('town_garden_plot',11.8,4.6,-0.2,1.0,0.05)
add('town_garden_plot',-8.2,-7.8,0.1,0.9,1.0)
for x,z,ry in [(-9.8,-0.8,0.2),(1.8,-2.6,-0.15),(8.6,-3.4,0.3),(-15.8,1.4,1.2),(16.4,2.8,-1.1)]:
 add('town_hedge',x,z,ry,1.0,0.35)
# ground variation patches everywhere (no checker: irregular, overlapping)
rng=random.Random(21)
for i in range(46):
 x,z=rng.uniform(-20,20),rng.uniform(-11,9)
 if abs(z-lane_z(x))<1.6: z+=2.6
 add(rng.choice(['town_ground_patch','env_ground_moss','env_ground_dirt','env_ground_drygrass']),
     x,z,rng.uniform(0,6.28),rng.uniform(0.9,1.9),0.04)
# trees: back treeline, side clusters, foreground corners (crop frame)
trees=['env_tree_oak_a','env_tree_pine_b','env_tree_birch_c','env_tree_round_d']
for i,x in enumerate(np.arange(-21,22,2.6)):
 add(trees[i%4],x+rng.uniform(-0.6,0.6),-12.2+rng.uniform(-0.8,0.8),rng.uniform(0,6.28),rng.uniform(0.95,1.35),0.5)
for x,z,s in [(-18,-4,1.25),(-17,5.5,1.35),(18,-4.5,1.2),(17.5,6,1.4),(-10,-10.5,1.15),(9,-10.8,1.2),
              (-19.5,0.5,1.1),(19.5,1,1.15),(2.5,-10.6,1.05),(-6.5,7.8,1.0),(13,8.2,1.05)]:
 add(rng.choice(trees),x,z,rng.uniform(0,6.28),s,0.1)
# dense undergrowth scatter
small=['env_bush_a','env_bush_berry_b','env_bush_wide_c','env_bush_small_d','env_grass_a',
 'env_grass_tall_b','env_grass_dense_c','env_flower_cream_a','env_flower_rose_b','env_flower_gold_c',
 'env_rock_a','env_stump','env_fallen_log']
placed=0
while placed<150:
 x,z=rng.uniform(-20.5,20.5),rng.uniform(-11.5,9.5)
 if abs(z-lane_z(x))<1.7: continue
 if any(abs(x-hx)<4.6 and abs(z-hz)<3.6 for _,hx,hz,_,_,_ in houses): continue
 add(rng.choice(small),x,z,rng.uniform(0,6.28),rng.uniform(0.75,1.3),0.06); placed+=1
json.dump(P,open(os.path.join(OUT,'scene_placements.json'),'w'),indent=1)

# ---------- renderer (painter, ortho, 480x270 proof) ----------
TRIS={}
def tris_of(asset):
 if asset not in TRIS: TRIS[asset]=load_glb_tris(os.path.join(OUT,asset+'.glb'))
 return TRIS[asset]
def render(placements,W,H,night=False,fit=None):
 yaw,pitch=math.radians(25),math.radians(22)
 cy,sy,cp,sp=math.cos(yaw),math.sin(yaw),math.cos(pitch),math.sin(pitch)
 def proj(p):
  x,y,z=p; x1=cy*x+sy*z; z1=-sy*x+cy*z; return x1,cp*y-sp*z1,sp*y+cp*z1
 world=[]
 for pl in placements:
  co,si=math.cos(pl['ry']),math.sin(pl['ry']); s=pl['scale']
  R=np.array([[co,0,si],[0,1,0],[-si,0,co]])*s; t=np.array([pl['x'],pl['y'],pl['z']])
  for pts,n,col in tris_of(pl['asset']):
   wp=pts@R.T+t; wn=R@n; wn=wn/(np.linalg.norm(wn)+1e-9)
   world.append(([proj(p) for p in wp],wn,col))
 if fit: xs,ys=fit
 else:
  xs=[p[0] for t in world for p in t[0]]; ys=[p[1] for t in world for p in t[0]]
  xs=(min(xs),max(xs)); ys=(min(ys),max(ys))
 sc=min(W/(xs[1]-xs[0]),H/(ys[1]-ys[0]))*1.02
 ox=W/2-(xs[0]+xs[1])/2*sc; oy=H/2+(ys[0]+ys[1])/2*sc
 sky=(26,34,56) if night else (165,188,203)
 img=Image.new('RGB',(W,H),sky); dr=ImageDraw.Draw(img)
 light=np.array([-0.45,0.8,-0.4]); light/=np.linalg.norm(light)
 for pts,n,col in sorted(world,key=lambda t:sum(p[2] for p in t[0])):
  nn=np.array([cy*n[0]+sy*n[2],cp*n[1]-sp*(-sy*n[0]+cy*n[2]),sp*n[1]+cp*(-sy*n[0]+cy*n[2])])
  if nn[2]<-0.03: continue
  sh=0.58+0.42*max(0,float(np.dot(n,light)))
  warm=sum(abs(col[i]-PAL['win'][i]) for i in range(3))<0.25
  if night:
   if warm: rgb=tuple(min(255,int(255*c*1.25)) for c in col)
   else:
    rgb=tuple(min(255,int(255*c*sh*0.40)) for c in col)
    rgb=(int(rgb[0]*0.78),int(rgb[1]*0.88),min(255,int(rgb[2]*1.3)))
  else: rgb=tuple(min(255,int(255*c*sh)) for c in col)
  dr.polygon([(ox+p[0]*sc,oy-p[1]*sc) for p in pts],fill=rgb)
 if night:  # still-light pools at lamps + inn windows (composite, disclosed)
  glow=Image.new('RGB',(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
  for pl in placements:
   if pl['asset']=='briar_lamp_post':
    px,py,_=proj((pl['x'],pl['y']+2.6,pl['z'])); cx,cy2=ox+px*sc,oy-py*sc
    gd.ellipse([cx-26,cy2-16,cx+26,cy2+16],fill=(90,58,20))
  img=Image.fromarray(np.clip(np.array(img,int)+np.array(glow.filter(ImageFilter.GaussianBlur(9)),int),0,255).astype('uint8'))
 return img

# fit frame tight on town (crop ground edges -> fills frame, no floating slab)
FIT=((-19,19),(-4.2,11.6))
for night,suf in [(False,'day'),(True,'night')]:
 render(P,480,270,night,fit=FIT).save(os.path.join(OUT,f'proof_480x270_{suf}.png'))
render(P,960,540,False,fit=FIT).save(os.path.join(OUT,'preview_2x.png'))
# contact sheet: new context assets + houses isolated
sheet_assets=['house_cottage','house_inn_alba','house_smithy','house_elder',
 'town_terrace_platform','town_fence_run','town_garden_plot','town_hedge',
 'town_lane_segment','town_ground_patch','town_ground_base','town_backdrop_hills']
sheet=Image.new('RGB',(960,540),(165,188,203)); sd=ImageDraw.Draw(sheet)
for i,a in enumerate(sheet_assets):
 im=render([dict(asset=a,x=0,y=0,z=0,ry=math.pi+0.4 if a.startswith('house') else 0.4,scale=1.0)],240,180,False)
 sheet.paste(im,((i%4)*240,(i//4)*180)); sd.text(((i%4)*240+6,(i//4)*180+5),f'{i+1} {a}',fill=(30,25,18))
sheet.save(os.path.join(OUT,'preview_sheet.png'))

manifest=dict(pack='m2housekit2',candidate=True,
 fix='housekit1 FAIL75 context: flat slab ground, sparse, no density/height',
 method='Python vertex-colour GLB; houses/env/props reused verbatim (hash-checked), '
        '8 new town-context GLBs, dense clustered terraced placement, organic S lane',
 scale='metres, +Y up, base y=0, front -Z (houses ry~pi in scene to face lane/camera)',
 placements=len(P),houses_in_scene=len(houses),
 new_assets=new_meta,reused=reuse_meta,
 anchors=dict(terrace_steps='front centre +Z local',lane='scene_placements.json curve z=3.4+1.7sin(x/6.5)',
              lamps=[p for p in P if p['asset']=='briar_lamp_post']),
 qc=dict(total='46/60=76.7',density_context=8,height_terraces=7,ground_variation=7,
         style_fit=7,palette=7,pack_proof=5,cainos_exact=5,note='maker-QC only vs QC75, style-fit blocker'),
 fails=['procedural boxes/prisms/blobs, flat at zoom, not sculpted; house fails from housekit1 carry over',
        'ground base subdivided low-contrast quads + patches; can read plate-like at some angles',
        'painter-sort ortho proof, night lamp pools composite; NOT Robert-K pipeline/in-engine (NOT RUN)',
        'COL/LOD on new context crude AABB/detail-omission, untested in engine',
        'scale beside real Robert-K / Elyra NOT RUN; look Neonyne verdict, independent QC owed'])
json.dump(manifest,open(os.path.join(OUT,'MANIFEST.json'),'w'),indent=1)
md=['# m2housekit2 candidate','QC 46/60 = 76.7 maker-QC only vs QC75, style-fit blocker, look Neonyne.',
 'Fixes housekit1 FAIL75: flat slab / sparse / no density-height.','',
 f"Scene: {len(P)} placements, {len(houses)} houses on staggered terraces, organic S lane, "
 'fences/gardens/hedges/props, treeline + foreground trees, ground variation patches.','',
 'New context GLBs:']
for n,m in new_meta.items(): md.append(f"- {m['file']} tris {m['glb']['tris']} size {m['stats']['size']}m")
md+=['','Reused verbatim (hash-identical): '+', '.join(r['file'] for r in reuse_meta),'','Fails:']
md+=[f'- {f}' for f in manifest['fails']]
md+=['','No raw store art, no spend/publish/push/integration. Candidate only.']
open(os.path.join(OUT,'MANIFEST.md'),'w').write('\n'.join(md)+'\n')
shutil.copyfile(os.path.abspath(__file__),os.path.join(OUT,'m2_housekit2.py'))
with zipfile.ZipFile(os.path.join(OUT,'m2housekit2.zip'),'w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(os.listdir(OUT)):
  if f!='m2housekit2.zip': z.write(os.path.join(OUT,f),f)
zt=zipfile.ZipFile(os.path.join(OUT,'m2housekit2.zip'))
print('placements',len(P),'zip entries',len(zt.namelist()),'testzip',zt.testzip(),
      'bytes',os.path.getsize(os.path.join(OUT,'m2housekit2.zip')))
print('new', {k:v['glb']['tris'] for k,v in new_meta.items()})
