#!/usr/bin/env python3
"""M2 forestch1: Briarford outskirts combat arena kit (Ch1), candidate only.
Faceted trees/bushes/rocks/grass/flowers/path/shrine, calm density,
Robert-K muted Cainos. Visual+LOD1+COL GLBs, anchors/placements,
480x270 day+night proof. Python GLBs vertex colours flat, metres +Y
base y=0 facing -Z. No slab/checker, no raw/spend/publish/push/integration."""
import json,math,os,random,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2ch1arena1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#6B4A33"),trunk_d=C("#54382A"),birch=C("#CFC6B2"),cut=C("#C8B088"),
 leaf1=C("#5F7031"),leaf2=C("#71803A"),leaf3=C("#4E612E"),leaf4=C("#7E8A45"),
 pine=C("#44582F"),pine2=C("#52663A"),moss=C("#6A7A3C"),moss_d=C("#57683A"),
 rock1=C("#8A8578"),rock2=C("#767165"),rock3=C("#98917F"),grass1=C("#77813C"),
 grass2=C("#667434"),dirt=C("#7A6248"),dry=C("#97904F"),ground=C("#7A803C"),
 ground_d=C("#687034"),ground_l=C("#8A9048"),path=C("#A79B7E"),cream=C("#E4D8B8"),
 cap=C("#A9705F"),berry=C("#8A5A6E"),rose=C("#B08A96"),lilac=C("#9A8AB0"),
 gold=C("#C8A85A"),crystal=C("#7FB3A8"),crystal_l=C("#A8D8CC"),
 lantern=C("#E8C98A"),roof=C("#7A5A44"),wood=C("#8A6F4D"),violet=C("#7A5A8C"),violet_d=C("#5E4470"),white=C("#E8E4DA"),skin=C("#D8B498"),black=C("#2E2A30"),amber=C("#C88A4A"),teal=C("#5E8A84"),rust=C("#9A5A48"))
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
  for a,b,c,d,f in [(0,1,2,3,.78),(4,7,6,5,1.08),(0,4,5,1,.92),(1,5,6,2,.85),(2,6,7,3,.98),(3,7,4,0,.88)]:
   s.quad(pts[a],pts[b],pts[c],pts[d],shade(col,f))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
def trunk(m,h,r=.22,lean=.15,col=None):
 m.frustum(0,0,0,h,r,r*.62,8,col or PAL['trunk'],leanx=lean)
 for a in (.4,2.3,4.2): m.blob(math.cos(a)*r*1.5,.07,math.sin(a)*r*1.5,.28,.09,.16,PAL['trunk_d'],n=6,rings=3,seed=int(a*10)+3)
# --- builders: lod flag drops detail ---
def oak(lod=0):
 m=Mesh("arena_oak_a"); trunk(m,2.6,.26,.2)
 blobs=[(0.2,3.6,0,1.55,1.0,PAL['leaf3'],11),(-.9,3.15,.25,1.0,.75,PAL['leaf1'],12),
  (1.25,3.2,-.2,1.05,.8,PAL['leaf2'],13),(.25,4.45,0,1.05,.75,PAL['leaf4'],14),(-.35,2.85,-.55,.8,.6,PAL['leaf1'],15)]
 if lod: blobs=blobs[::2]
 for cx,cy,cz,rx,ry,c,sd in blobs: m.blob(cx,cy,cz,rx,ry,rx*.85,c,n=6 if lod else 8,rings=3 if lod else 4,seed=sd)
 return m
def pine(lod=0):
 m=Mesh("arena_pine_b"); m.frustum(0,0,0,1.4,.18,.12,7,PAL['trunk'])
 for k in range(3 if lod else 4):
  y0=1.1+k*.85; rr=1.15-.27*k
  m.frustum(0,0,y0,y0+1.15,rr,rr*.3,6 if lod else 8,PAL['pine'] if k%2==0 else PAL['pine2'],phase=k*.7)
 return m
def birch(lod=0):
 m=Mesh("arena_birch_c"); trunk(m,3.0,.13,.1,PAL['birch'])
 for i,y in enumerate((.8,1.5,2.2)):
  if not lod: m.frustum(.02*i,0,y,y+.14,.145,.135,7,PAL['trunk_d'])
 blobs=[(.15,3.7,0,1.0,.95,PAL['leaf4'],31),(-.6,3.15,.2,.65,.6,PAL['leaf2'],32),(.75,3.25,-.15,.7,.62,PAL['leaf1'],33)]
 if lod: blobs=blobs[:2]
 for cx,cy,cz,rx,ry,c,sd in blobs: m.blob(cx,cy,cz,rx,ry,rx*.82,c,n=6 if lod else 8,rings=3 if lod else 4,seed=sd)
 return m
def round_tree(lod=0):
 m=Mesh("arena_round_d"); trunk(m,1.7,.2,-.12)
 m.blob(-.1,2.75,0,1.3,1.05,1.1,PAL['leaf2'],n=6 if lod else 8,rings=3 if lod else 4,seed=41)
 if not lod: m.blob(.75,2.25,.3,.7,.55,.6,PAL['leaf4'],seed=42)
 return m
def sapling(lod=0):
 m=Mesh("arena_sapling_e"); trunk(m,1.15,.09,.08)
 m.blob(.1,1.55,0,.52,.48,.45,PAL['leaf4'],n=6,rings=3,seed=51)
 if not lod: m.blob(-.3,1.28,.18,.34,.3,.3,PAL['leaf2'],n=6,rings=3,seed=52)
 return m
def bush(lod=0):
 m=Mesh("arena_bush_a")
 for x,z,c,sd in [(-.4,0,PAL['leaf3'],61),(0,.18,PAL['leaf1'],62),(.42,-.05,PAL['leaf2'],63)]:
  m.blob(x,.5,z,.55,.45,.48,c,n=6 if lod else 7,rings=3,seed=sd)
 if not lod: m.blob(.05,.92,0,.42,.32,.38,PAL['leaf4'],n=7,rings=3,seed=64)
 return m
def berry_bush(lod=0):
 m=bush(lod); m.name="arena_bush_berry_b"; r=random.Random(71)
 for i in range(5 if lod else 14):
  a=r.uniform(0,6.28); m.octa(math.cos(a)*r.uniform(.3,.7),r.uniform(.45,.95),math.sin(a)*r.uniform(.25,.5),.055,PAL['berry'])
 return m
def fern(lod=0):
 m=Mesh("arena_fern_clump"); r=random.Random(81)
 for i in range(7 if lod else 13):
  a=2*math.pi*i/(7 if lod else 13)+r.uniform(-.15,.15)
  m.blade(math.cos(a)*.08,math.sin(a)*.08,r.uniform(.6,.9),.09,[PAL['leaf1'],PAL['leaf2'],PAL['grass1']][i%3],lean=.7,ang=a)
 return m
def grass(lod=0):
 m=Mesh("arena_grass_tuft"); r=random.Random(91)
 for i in range(9 if lod else 20):
  a=r.uniform(0,6.28); d=r.uniform(0,.42)
  m.blade(math.cos(a)*d,math.sin(a)*d*.8,r.uniform(.4,.72),.05,[PAL['grass1'],PAL['grass2'],PAL['leaf4']][i%3],lean=r.uniform(.15,.45),ang=a)
 return m
def flowers(lod=0):
 m=Mesh("arena_flower_patch"); r=random.Random(101)
 cols=[PAL['cream'],PAL['rose'],PAL['lilac'],PAL['gold']]
 for i in range(8 if lod else 18):
  x,z=r.uniform(-.6,.6),r.uniform(-.45,.45); h=r.uniform(.3,.52)
  m.blade(x,z,h,.035,PAL['grass2'],lean=.18,ang=r.uniform(0,6.28))
  m.octa(x+.05,h+.05,z,.07,cols[i%4],ry=.045)
 m.blob(0,.08,0,.62,.1,.48,PAL['moss'],n=7,rings=2,seed=102)
 return m
def rock_a(lod=0):
 m=Mesh("arena_rock_a"); m.blob(0,.42,0,.72,.5,.58,PAL['rock1'],n=6 if lod else 8,rings=3 if lod else 4,jitter=.2,seed=111)
 if not lod:
  m.blob(-.55,.2,.3,.36,.26,.3,PAL['rock2'],n=7,rings=3,jitter=.2,seed=112)
  m.blob(-.15,.82,.1,.42,.16,.36,PAL['moss'],n=7,rings=2,seed=113)
 return m
def rock_tall(lod=0):
 m=Mesh("arena_rock_tall_b"); m.blob(0,.85,0,.55,.95,.48,PAL['rock2'],n=6 if lod else 8,rings=4,jitter=.22,seed=121)
 if not lod: m.blob(.3,1.55,-.1,.3,.2,.26,PAL['moss'],n=6,rings=2,seed=122)
 return m
def fallen_log(lod=0):
 m=Mesh("arena_fallen_log")
 # horizontal trunk: frustum along x via blob chain + cut end
 for i,x in enumerate((-0.9,-0.45,0,.45,.9)):
  m.blob(x,.26,0,.34,.27,.27,PAL['trunk'] if i%2==0 else PAL['trunk_d'],n=6 if lod else 7,rings=3,seed=131+i)
 m.blob(1.18,.26,0,.1,.24,.24,PAL['cut'],n=7,rings=3,seed=136)
 if not lod:
  m.blob(-.3,.5,.05,.45,.1,.3,PAL['moss'],n=6,rings=2,seed=137)
  for i,x in enumerate((-.7,.2,.75)): m.frustum(x,.1,.42,.72,.05,.02,5,PAL['trunk_d'])
 return m
def stump(lod=0):
 m=Mesh("arena_stump"); m.frustum(0,0,0,.55,.42,.36,7 if lod else 9,PAL['trunk'])
 m.blob(0,.57,0,.34,.05,.34,PAL['cut'],n=8,rings=2,seed=141)
 for a in (.5,2.6,4.8): m.blob(math.cos(a)*.45,.06,math.sin(a)*.45,.3,.08,.16,PAL['trunk_d'],n=6,rings=2,seed=int(a*10))
 if not lod:
  for x,z in ((.5,.25),(-.45,.3)):
   m.frustum(x,z,0,.2,.04,.03,6,PAL['cream']); m.blob(x,.26,z,.12,.07,.12,PAL['cap'],n=6,rings=2,seed=142)
 return m
def mushrooms(lod=0):
 m=Mesh("arena_mushroom_cluster"); r=random.Random(151)
 for i in range(4 if lod else 8):
  x,z=r.uniform(-.45,.45),r.uniform(-.35,.35); h=r.uniform(.18,.42)
  m.frustum(x,z,0,h,.05,.04,6,PAL['cream'])
  m.blob(x,h+.05,z,r.uniform(.11,.19),.08,r.uniform(.11,.19),PAL['cap'],n=6,rings=2,seed=152+i)
 return m
def shrine(lod=0):
 m=Mesh("arena_shrine")
 m.box(0,.14,0,1.7,.28,1.15,PAL['rock2']); m.box(0,.36,0,1.4,.18,.92,PAL['rock1'])
 for x in (-.58,.58): m.box(x,1.05,-.28,.22,1.25,.22,PAL['rock3'])
 m.box(0,1.78,-.28,1.55,.2,.34,PAL['rock2'])
 m.box(-.42,2.02,-.28,.95,.12,.62,PAL['roof']); m.box(.42,2.02,-.28,.95,.12,.62,PAL['roof'])
 m.box(0,2.16,-.28,1.75,.12,.18,PAL['trunk_d'])
 if not lod:
  for x in (-.6,-.3,0,.3,.6): m.box(x,1.94,.02,.24,.07,.08,PAL['roof'])
 m.box(0,.72,-.18,.72,.55,.5,PAL['rock2'])
 m.octa(0,1.32,-.18,.24,PAL['crystal'],ry=.42)
 if not lod: m.octa(0,1.32,-.18,.13,PAL['crystal_l'],ry=.28)
 for x in (-.78,.78):
  m.frustum(x,.42,0,.78,.06,.045,6,PAL['trunk_d'])
  m.box(x,.92,.42,.2,.26,.2,PAL['lantern']); m.box(x,1.1,.42,.28,.07,.28,PAL['roof'])
 m.blob(-.62,.5,.34,.3,.12,.24,PAL['moss'],n=6,rings=2,seed=161)
 return m
def lantern_post(lod=0):
 m=Mesh("arena_lantern_post"); m.frustum(0,0,0,1.5,.07,.05,7,PAL['trunk'])
 m.box(0,1.68,0,.26,.34,.26,PAL['lantern']); m.frustum(0,0,1.85,2.08,.24,.03,6,PAL['roof'])
 m.blob(0,.06,0,.26,.07,.22,PAL['moss'],n=6,rings=2,seed=171)
 return m
def fence(lod=0):
 m=Mesh("arena_fence_segment")
 for x in (-.9,-.3,.3,.9):
  m.box(x,.5,0,.13,1.0,.13,PAL['wood']); m.frustum(x,0,1.0,1.14,.1,.02,4,PAL['wood'])
 for y in (.38,.78): m.box(0,y,.02,2.0,.1,.06,PAL['trunk'])
 return m
def signpost(lod=0):
 m=Mesh("arena_signpost_briarford"); m.frustum(0,0,0,1.7,.07,.05,7,PAL['trunk'])
 m.box(.32,1.45,0,.85,.2,.06,PAL['wood'],rot=.06); m.box(-.3,1.18,0,.78,.2,.06,PAL['wood'],rot=-.05)
 m.frustum(0,0,1.7,1.9,.16,.03,6,PAL['roof'])
 m.blob(0,.06,0,.28,.07,.24,PAL['moss'],n=6,rings=2,seed=181)
 return m
def path_stones(lod=0):
 m=Mesh("arena_path_stones"); r=random.Random(191)
 for i in range(5 if lod else 9):
  x=r.uniform(-.5,.5); z=-.8+i*.2
  m.blob(x,.045,z,r.uniform(.2,.32),.05,r.uniform(.16,.24),PAL['rock3'] if i%2 else PAL['path'],n=6,rings=2,seed=192+i)
 return m

def ring_mesh(name,r0,r1,col,n=28,y=.03):
 m=Mesh(name)
 for i in range(n):
  a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
  # segmented ring with gaps every 7th segment (broken telegraph read)
  if i%7==6: continue
  m.quad((r0*math.cos(a0),y,r0*math.sin(a0)),(r1*math.cos(a0),y,r1*math.sin(a0)),
         (r1*math.cos(a1),y,r1*math.sin(a1)),(r0*math.cos(a1),y,r0*math.sin(a1)),shade(col,.92+.14*(i%3)/2))
  m.quad((r1*math.cos(a0),y,r1*math.sin(a0)),(r0*math.cos(a0),y,r0*math.sin(a0)),
         (r0*math.cos(a1),y,r0*math.sin(a1)),(r1*math.cos(a1),y,r1*math.sin(a1)),shade(col,.8))
 return m
def telegraph_ring(lod=0):
 m=ring_mesh("arena_telegraph_ring",1.45,1.7,PAL['amber'],20 if lod else 32)
 m.octa(0,.07,0,.16,PAL['amber'],ry=.05)
 return m
def telegraph_ring_violet(lod=0):
 m=ring_mesh("arena_telegraph_ring_violet",.95,1.15,PAL['violet'],18 if lod else 28)
 return m
def telegraph_cone(lod=0):
 m=Mesh("arena_telegraph_cone"); n=10 if lod else 16; R=2.6
 for i in range(n):
  a0=-.5+1.0*i/n; a1=-.5+1.0*(i+1)/n
  m.tri((0,.03,0),(R*math.sin(a0),.03,-R*math.cos(a0)),(R*math.sin(a1),.03,-R*math.cos(a1)),shade(PAL['rust'],.9+.15*(i%2)))
 return m
def telegraph_lane(lod=0):
 m=Mesh("arena_telegraph_lane")
 for i in range(4 if lod else 7):
  z=-.4-i*.55; w=.55-.03*i
  m.quad((-w,.03,z),(w,.03,z),(w-.03,.03,z-.42),(-w+.03,.03,z-.42),shade(PAL['amber'],.9+.12*(i%2)))
 return m
def crystal_cluster(lod=0):
 m=Mesh("arena_crystal_cluster")
 shards=[(0,0,1.5,.30,PAL['crystal']),(-.45,.2,.95,.20,PAL['teal']),(0.48,.15,1.1,.22,PAL['crystal_l']),(.2,-.4,.7,.16,PAL['violet']),(-.25,-.35,.6,.14,PAL['crystal'])]
 if lod: shards=shards[:3]
 for x,z,h,r,c in shards:
  m.frustum(x,z,0,h*.72,r,r*.55,6,c,leanx=x*.25)
  m.octa(x+x*.25,h*.88,z,r*.55,c,ry=h*.28)
 m.blob(0,.1,0,.75,.16,.6,PAL['rock2'],n=7,rings=2,seed=201)
 m.blob(-.5,.07,.35,.3,.1,.25,PAL['moss'],n=6,rings=2,seed=202)
 return m
def crystal_shard_single(lod=0):
 m=Mesh("arena_crystal_shard")
 m.frustum(0,0,0,.85,.20,.11,6,PAL['violet'],leanx=.18)
 m.octa(.18,1.05,0,.12,PAL['lilac'],ry=.32)
 m.blob(0,.07,0,.34,.1,.3,PAL['rock2'],n=6,rings=2,seed=203)
 return m
def cover_rock(lod=0):
 m=Mesh("arena_cover_rock")
 m.blob(0,.62,0,1.05,.72,.62,PAL['rock1'],n=6 if lod else 8,rings=3 if lod else 4,jitter=.2,seed=211)
 m.blob(-.85,.32,.25,.5,.36,.42,PAL['rock2'],n=7,rings=3,jitter=.2,seed=212)
 if not lod:
  m.blob(.25,1.22,-.05,.55,.16,.4,PAL['moss'],n=7,rings=2,seed=213)
  m.blob(.95,.2,-.2,.34,.22,.3,PAL['rock3'],n=6,rings=2,seed=214)
 return m
def broken_pillar(lod=0):
 m=Mesh("arena_broken_pillar")
 m.box(0,.16,0,1.0,.32,1.0,PAL['rock2']); m.box(0,.42,0,.82,.2,.82,PAL['rock1'])
 m.frustum(0,0,.5,1.85,.34,.30,8 if not lod else 6,PAL['rock3'])
 m.blob(.08,1.9,0,.3,.14,.3,PAL['rock2'],n=6,rings=2,jitter=.25,seed=221)
 m.blob(.75,.22,.45,.42,.24,.36,PAL['rock1'],n=6,rings=2,jitter=.2,seed=222)
 if not lod: m.blob(-.15,1.2,.3,.2,.4,.08,PAL['moss'],n=6,rings=2,seed=223)
 return m
def banner_post(lod=0):
 m=Mesh("arena_banner_post")
 m.frustum(0,0,0,2.5,.07,.05,7,PAL['trunk_d'])
 m.box(0,2.42,0,.95,.09,.09,PAL['wood'])
 for sx in (-.28,.28):
  m.box(sx,1.85,.02,.44,1.05,.05,PAL['violet_d'])
  m.tri((sx-.22,1.33,.02),(sx+.22,1.33,.02),(sx,1.05,.02),PAL['violet'])
  if not lod: m.octa(sx,1.95,.07,.11,PAL['gold'],ry=.16)
 m.blob(0,.07,0,.3,.08,.26,PAL['moss'],n=6,rings=2,seed=231)
 return m
def brazier(lod=0):
 m=Mesh("arena_brazier")
 m.frustum(0,0,0,.75,.13,.22,7,PAL['black'])
 m.frustum(0,0,.72,1.0,.42,.30,8,PAL['rust'])
 m.blob(0,1.02,0,.3,.1,.3,PAL['amber'],n=7,rings=2,seed=241)
 if not lod:
  m.octa(0,1.28,0,.14,PAL['lantern'],ry=.3); m.octa(.14,1.18,.08,.09,PAL['amber'],ry=.2)
 m.blob(0,.06,0,.34,.07,.3,PAL['rock2'],n=6,rings=2,seed=242)
 return m
def crate_stack(lod=0):
 m=Mesh("arena_crate_stack")
 m.box(-.35,.34,0,.68,.68,.68,PAL['wood'],rot=.08); m.box(.38,.3,.12,.6,.6,.6,PAL['trunk'],rot=-.14)
 if not lod: m.box(-.28,1.0,-.02,.56,.56,.56,PAL['wood'],rot=.3)
 for x,y in ((-.35,.34),(.38,.3)):
  m.box(x,y,.36,.7,.1,.04,PAL['trunk_d'])
 return m
def barrel(lod=0):
 m=Mesh("arena_barrel")
 m.frustum(0,0,0,.82,.30,.27,9 if not lod else 7,PAL['wood'])
 m.blob(0,.42,0,.33,.3,.33,PAL['wood'],n=8,rings=3,seed=251)
 for y in (.16,.66): m.frustum(0,0,y,y+.07,.325,.325,9,PAL['black'])
 m.blob(0,.84,0,.25,.04,.25,PAL['cut'],n=8,rings=2,seed=252)
 return m
def elyra_sil(lod=0):
 m=Mesh("arena_elyra_silhouette")
 # thigh boots + legs
 for sx in (-.13,.13):
  m.frustum(sx,0,0,.78,.085,.07,7,PAL['black'])
  m.frustum(sx,0,.72,.8,.095,.09,7,PAL['gold'])
 # petal skirt two layers
 for k,(y0,y1,r0,r1) in enumerate(((.78,1.08,.42,.20),(1.0,1.24,.30,.16))):
  n=8 if lod else 10
  for i in range(n):
   a=2*math.pi*i/n+k*.3; a1=2*math.pi*(i+1)/n+k*.3
   m.quad((r0*math.cos(a),y0,r0*math.sin(a)),(r0*math.cos(a1),y0,r0*math.sin(a1)),
          (r1*math.cos(a1),y1,r1*math.sin(a1)),(r1*math.cos(a),y1,r1*math.sin(a)),
          shade(PAL['violet'] if k==0 else PAL['violet_d'],.88+.2*(i%3)/2))
 # torso, arms black gloves gold trim
 m.frustum(0,0,1.18,1.52,.17,.13,8,PAL['violet_d'])
 for sx,ang in ((-.30,.5),(.34,-.9)):
  m.frustum(sx,0,1.08,1.46,.06,.05,6,PAL['skin'],leanx=sx*.3)
  m.blob(sx+sx*.3,1.04,0,.075,.09,.075,PAL['black'],n=6,rings=2,seed=261)
  m.frustum(sx+sx*.22,0,1.12,1.18,.07,.07,6,PAL['gold'])
 # purple scarf wrap + tails
 m.frustum(0,0,1.46,1.60,.19,.16,8,PAL['violet'])
 m.box(.12,1.24,.20,.16,.5,.05,PAL['violet'],rot=.12); m.box(-.14,1.3,-.20,.15,.42,.05,PAL['violet_d'],rot=-.1)
 # head + white bob
 m.blob(0,1.72,0,.155,.17,.15,PAL['skin'],n=8,rings=3,seed=262)
 m.blob(0,1.80,.03,.19,.19,.18,PAL['white'],n=8,rings=3,seed=263)
 m.box(0,1.86,-.10,.3,.22,.1,PAL['white'])
 for sx in (-.17,.17): m.box(sx,1.66,0,.07,.34,.16,PAL['white'])
 # broken segmented gold halo (gap at upper right)
 for i in range(10):
  if i in (2,3): continue
  a=2*math.pi*i/10; x=.27*math.cos(a); y=2.08+.27*math.sin(a)
  m.octa(x,y,0,.055,PAL['gold'],ry=.09)
 # crystal blade in right hand
 m.frustum(.48,0,.72,1.02,.035,.03,6,PAL['black'])
 m.octa(.52,1.35,0,.07,PAL['crystal_l'],ry=.42)
 return m
def mob_wolf(lod=0):
 m=Mesh("arena_mob_wolf")
 m.blob(0,.62,0,.34,.30,.62,PAL['rock2'],n=7,rings=3,seed=271)
 m.blob(0,.78,-.68,.24,.22,.28,PAL['rock1'],n=7,rings=3,seed=272)
 m.frustum(0,-.92,.66,.82,.13,.05,6,PAL['rock2'])
 for sx in (-.13,.13):
  m.tri((sx-.07,.92,-.62),(sx+.07,.92,-.62),(sx,1.14,-.58),PAL['rock2'])
  m.octa(sx,.82,-.90,.035,PAL['amber'],ry=.035)
 for sx,sz in ((-.18,-.38),(.18,-.38),(-.18,.42),(.18,.42)):
  m.frustum(sx,sz,0,.52,.07,.055,6,PAL['rock2'])
 m.frustum(0,.62,.62,.95,.07,.03,6,PAL['rock2'],leanx=.1)
 if not lod: m.blob(0,.92,-.1,.26,.14,.4,PAL['moss_d'],n=6,rings=2,seed=273)
 return m
def mob_slime(lod=0):
 m=Mesh("arena_mob_slime")
 m.blob(0,.38,0,.52,.42,.48,PAL['teal'],n=8 if not lod else 6,rings=3,seed=281)
 m.blob(-.15,.68,-.1,.24,.18,.22,PAL['crystal_l'],n=7,rings=2,seed=282)
 for sx in (-.16,.16): m.octa(sx,.46,-.44,.05,PAL['black'],ry=.07)
 if not lod: m.octa(0,.86,0,.09,PAL['crystal'],ry=.16)
 return m
def mob_cultist(lod=0):
 m=Mesh("arena_mob_cultist")
 m.frustum(0,0,0,1.25,.42,.20,8,PAL['violet_d'])
 m.frustum(0,0,1.15,1.52,.20,.14,8,PAL['violet'])
 m.blob(0,1.66,0,.16,.18,.16,PAL['black'],n=7,rings=3,seed=291)
 m.frustum(0,0,1.58,1.92,.20,.05,7,PAL['violet_d'])
 for sx in (-.07,.07): m.octa(sx,1.68,-.14,.03,PAL['amber'],ry=.03)
 m.frustum(.34,0,0,1.7,.04,.03,6,PAL['trunk_d'])
 m.octa(.34,1.86,0,.09,PAL['violet'],ry=.2)
 for sx in (-.28,.28): m.frustum(sx,0,.95,1.35,.06,.05,6,PAL['violet_d'],leanx=sx*.4)
 return m

BUILDERS=[oak,pine,round_tree,bush,fern,grass,flowers,rock_a,rock_tall,fallen_log,
 shrine,lantern_post,fence,telegraph_ring,telegraph_ring_violet,telegraph_cone,telegraph_lane,
 crystal_cluster,crystal_shard_single,cover_rock,broken_pillar,banner_post,brazier,crate_stack,barrel,
 elyra_sil,mob_wolf,mob_slime,mob_cultist]
VIS=[b(0) for b in BUILDERS]; LOD=[b(1) for b in BUILDERS]
for v,l in zip(VIS,LOD): l.name=v.name+"_LOD1"
def col_mesh(v):
 mn,mx=v.bounds(); m=Mesh("COL_"+v.name)
 # trunk/narrow collision for trees/shrine, walkthrough flats get thin slab proxy
 if any(k in v.name for k in ("oak","pine","birch","round","sapling")):
  m.frustum(0,0,0,float(mx[1]),.3,.3,8,PAL['rock2'])
 elif any(k in v.name for k in ("grass","flower","fern","mushroom","path_stones")):
  m.box(0,.05,0,float(mx[0]-mn[0]),.1,float(mx[2]-mn[2]),PAL['rock2'])
 else:
  m.box(float((mn[0]+mx[0])/2),float(mx[1]/2),float((mn[2]+mx[2])/2),
        float(mx[0]-mn[0])*.8,float(mx[1]),float(mx[2]-mn[2])*.8,PAL['rock2'])
 return m
COL=[col_mesh(v) for v in VIS]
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
 gltf={"asset":{"version":"2.0","generator":"m2_ch1arena1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
def read_tris(path):
 d=open(path,"rb").read(); magic,ver,total=struct.unpack("<III",d[:12])
 assert magic==0x46546C67 and total==len(d),path
 jl,jt=struct.unpack("<II",d[12:20]); g=json.loads(d[20:20+jl])
 return g["accessors"][3]["count"]//3
by={m.name:m for m in VIS}
def path_x(z): return .9*math.sin(z*.45)+.35
def build_ground():
 g=Mesh("arena_ground"); r=random.Random(7); cy,sy=math.cos(.7),math.sin(.7)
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
   dc=math.hypot(cx*.92,(cz+.4)*1.18)
   if dc<3.4: base=shade(PAL['dirt'],1.02+.14*vv)
   if dc<2.5: base=shade(PAL['dry'],1.02+.12*vv)
   if 3.4<=dc<3.85: base=shade(PAL['path'],.92+.08*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   d=abs(cx-path_x(cz))
   if d<.5 and cz>2.2: base=shade(PAL['path'],.95+.08*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
GROUND=build_ground()
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
# tree line backdrop + flanks (calm density, arena clearing centre)
for n,x,z,sc,rot in [("arena_pine_b",-7.2,-4.7,1.1,.4),("arena_oak_a",-5.0,-4.5,1.,.3),
 ("arena_oak_a",-3.0,-4.8,1.05,1.2),("arena_pine_b",-1.1,-4.7,1.1,2.),("arena_oak_a",1.2,-4.8,1.,1.),
 ("arena_pine_b",3.2,-4.6,1.1,2.2),("arena_oak_a",5.1,-4.7,.95,.8),("arena_pine_b",7.0,-4.5,1.05,1.8),
 ("arena_round_d",8.6,-3.6,.95,1.4),("arena_oak_a",-8.7,-3.2,.9,1.7),
 ("arena_pine_b",-8.2,-1.4,1.,.6),("arena_oak_a",8.5,-1.8,.9,2.6),("arena_round_d",8.8,-.2,.95,.9),
 ("arena_pine_b",-6.6,-5.5,.95,.3),("arena_oak_a",-3.9,-5.7,.9,1.1),("arena_round_d",-.8,-5.8,.9,2.),
 ("arena_pine_b",2.3,-5.7,.95,.7),("arena_oak_a",5.3,-5.6,.9,1.5),("arena_pine_b",7.7,-5.4,.95,2.3)]:
 add(n,x,z,sc,rot)
# shrine back-centre, banners/braziers flanking arena edge
add("arena_shrine",0,-3.05,1.45,0)
add("arena_banner_post",-3.9,-2.6,1.,.15); add("arena_banner_post",3.9,-2.6,1.,-.15)
add("arena_brazier",-3.3,-1.7,1.,0); add("arena_brazier",3.3,-1.7,1.,0)
add("arena_lantern_post",-4.6,.6,1.,0); add("arena_lantern_post",4.6,.6,1.,0)
# telegraphs on clearing (flat, readable)
add("arena_telegraph_ring",1.75,-.45,1.05,.3)
add("arena_telegraph_ring_violet",-1.9,.5,1.,1.1)
add("arena_telegraph_cone",-.2,-1.5,1.,.5)
add("arena_telegraph_lane",2.6,.9,1.,-.7)
# crystal shards + cover
for n,x,z,sc,rot in [("arena_crystal_cluster",-3.1,-2.2,1.1,.4),("arena_crystal_cluster",3.2,-2.4,.95,2.1),
 ("arena_crystal_shard",-2.7,1.3,1.,.7),("arena_crystal_shard",2.9,1.9,.85,2.4),
 ("arena_crystal_shard",-4.3,-.5,.8,1.5),("arena_crystal_shard",4.4,-.7,.9,.2),
 ("arena_cover_rock",-3.4,-.8,1.,.5),("arena_cover_rock",3.5,-.1,.9,2.3),
 ("arena_broken_pillar",-4.1,1.6,1.,.3),("arena_broken_pillar",4.2,2.0,.85,1.9),
 ("arena_rock_a",-5.3,.9,.95,1.2),("arena_rock_tall_b",5.5,.8,1.,2.),
 ("arena_fallen_log",-3.6,2.7,1.,.45),("arena_crate_stack",3.7,3.0,1.,.2),
 ("arena_barrel",4.45,2.75,1.,0),("arena_barrel",-4.5,2.5,.95,0)]:
 add(n,x,z,sc,rot)
# fences marking arena mouth toward Briarford (front, gap centre)
add("arena_fence_segment",-3.2,3.6,1.,.18); add("arena_fence_segment",-5.1,3.3,1.,.18)
add("arena_fence_segment",3.4,3.6,1.,-.18); add("arena_fence_segment",5.3,3.3,1.,-.18)
# Elyra + mobs silhouettes in clearing
add("arena_elyra_silhouette",-.55,.55,1.18,-.35)
add("arena_mob_wolf",1.75,-.75,1.,2.6)
add("arena_mob_slime",-1.95,.55,1.,.4)
add("arena_mob_cultist",.55,-1.85,1.,.25)
add("arena_mob_wolf",-1.3,-1.6,.9,1.8)
# calm undergrowth at edges only
for n,x,z,sc,rot in [("arena_bush_a",-5.8,-2.0,1.1,.3),("arena_bush_a",5.9,-1.9,1.1,1.9),
 ("arena_fern_clump",-5.6,.2,1.05,.6),("arena_fern_clump",5.8,.1,1.05,1.6),
 ("arena_grass_tuft",-4.7,2.9,1.4,.6),("arena_flower_patch",-5.9,2.6,1.3,.4),
 ("arena_grass_tuft",4.9,3.1,1.4,.2),("arena_flower_patch",6.0,2.5,1.3,1.1),
 ("arena_bush_a",-7.0,.9,1.1,1.4),("arena_bush_a",7.1,1.0,1.1,.4),
 ("arena_grass_tuft",-3.4,-3.0,1.3,.9),("arena_grass_tuft",3.5,-3.1,1.3,.3)]:
 add(n,x,z,sc,rot)
FLAT={"arena_telegraph_ring","arena_telegraph_ring_violet","arena_telegraph_cone","arena_telegraph_lane","arena_flower_patch","arena_grass_tuft"}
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
  pinec=(66,88,66) if not night else (22,36,42); r=random.Random(99)
  for x in range(-10,W+10,15):
   h=r.uniform(18,34); base=64+r.uniform(-3,4)
   dr.polygon([(x-8,base),(x,base-h),(x+8,base)],fill=pinec)
   dr.polygon([(x-6,base-h*.45),(x,base-h*1.18),(x+6,base-h*.45)],fill=pinec)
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
  tris=[]; draw(GROUND,0,0,1,0,tris)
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
  for x,z,rr0 in [(0,-3.0,46),(-3.3,-1.7,32),(3.3,-1.7,32),(-4.6,.6,26),(4.6,.6,26)]:
   px,py,_=proj((x,.9,z))
   for rr,a in [(rr0,16),(rr0*.6,26),(rr0*.28,46)]:
    dr.ellipse([px-rr,py-rr*.45,px+rr,py+rr*.45],fill=(255,176,92,a))
   dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,224,170,255))
  px,py,_=proj((0,1.9,-3.15)); dr.ellipse([px-7,py-7,px+7,py+7],fill=(168,216,204,90))
 return img
stats=[]
for v,l,c in zip(VIS,LOD,COL):
 for m,kind in [(v,"visual"),(l,"lod1"),(c,"col")]:
  p=os.path.join(OUT,m.name+".glb"); write_glb(m,p)
  assert read_tris(p)==len(m.tris),m.name
 mn,mx=v.bounds()
 stats.append(dict(name=v.name,tris=len(v.tris),lod1_tris=len(l.tris),col_tris=len(c.tris),
  size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],min_y=round(float(mn[1]),4),
  files=[v.name+".glb",l.name+".glb",c.name+".glb"]))
 print(v.name,len(v.tris),"lod",len(l.tris),"col",len(c.tris),stats[-1]["size_m"])
write_glb(GROUND,os.path.join(OUT,"arena_ground.glb"))
assert read_tris(os.path.join(OUT,"arena_ground.glb"))==len(GROUND.tris)
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,900),(190,198,184)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(VIS):
 mn,mx=m.bounds(); h=max(mx[1],.25); sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],.3),116/h)
 tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,.5)],ground=False,backdrop=False)
 x0,y0=(i%6)*192,(i//6)*180; sheet.paste(tile,(x0,y0))
 dr.text((x0+5,y0+160),f"{i+1} {m.name[:24]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={}
for s in stats:
 anchors[s["name"]]={"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
  "lod1":s["name"]+"_LOD1.glb","col":"COL_"+s["name"]+".glb",
  "anchors":{"shrine_crystal":[0,1.32,-.18],"shrine_lantern_l":[-.78,.92,.42],
   "shrine_lantern_r":[.78,.92,.42]} if s["name"]=="arena_shrine" else
   ({"lantern":[0,1.68,0]} if s["name"]=="arena_lantern_post" else ({"halo_centre":[0,2.08,0],"blade_tip":[.52,1.77,0],"scarf":[0,1.53,0]} if s["name"]=="arena_elyra_silhouette" else ({"ring_centre":[0,.03,0],"radius_m":1.7} if "telegraph_ring" in s["name"] and "violet" not in s["name"] else ({"ring_centre":[0,.03,0],"radius_m":1.15} if "telegraph_ring_violet" in s["name"] else ({"flame":[0,1.28,0]} if s["name"]=="arena_brazier" else {}))))),
  "y_sort":"base origin y=0"}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
manifest=f"""# m2ch1arena1 — Briarford outskirts combat arena kit (Ch1) candidate

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z. Scaffold adapted from own m2_forestch1.py.

## Contents
- {len(VIS)} visual meshes, each with `_LOD1` + `COL_` GLB ({len(VIS)*3} GLBs) + `arena_ground.glb` organic clearing ground (dirt/dry centre, stone rim, path mouth toward Briarford).
- Arena kit: segmented telegraph ring (amber, r1.7m), violet ring (r1.15m), telegraph cone, telegraph lane; crystal cluster + single violet shard; cover rock, broken pillar, crate stack, barrel, banner posts, braziers; shrine, lantern posts, fence segments; oak/pine/round trees, bush, fern, grass, flowers, rocks, fallen log.
- Silhouettes for scale/read proof: Elyra (white bob, broken segmented gold halo, purple scarf + petal skirt, black gloves gold trim, thigh boots, crystal blade), wolf, slime, cultist — keyframe silhouettes only, no rig/animation claim.
- `anchors.json` (footprint/height/LOD/COL, shrine crystal+lanterns, lantern, Elyra halo/blade/scarf, telegraph ring centres/radii, brazier flame), `stats.json`, `scene_placements.json` ({len(P)} placements), script `m2_ch1arena1.py`.
- Proof: Briarford outskirts clearing, shrine back-centre, banners/braziers, telegraphs under Elyra/mobs, fences at arena mouth, tree line, calm edge density, day+night 480x270; preview sheet of all {len(VIS)} visuals.

## Verified
- All {len(VIS)*3+1} GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements; visually checked.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; canopy/telegraph/crystal forms formulaic, telegraphs flat opaque (no shader pulse/transparency).
- Elyra/mob silhouettes are proof-scale keyframes, face minimal at 480x270, no rig/animation/interpolation claim.
- LOD1 is detail-omission/reduced segments, COL is cylinder/box proxy (telegraph COL is thin box, walk-through intent untested) — both untested in engine.
- Painter-sort proof, composite shadows/glow, night grade only; no engine lighting/animation.
- Scale vs house and beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
import shutil; shutil.copyfile(os.path.join(WS,"m2_ch1arena1.py"),os.path.join(OUT,"m2_ch1arena1.py"))
zpath=os.path.join(OUT,"m2ch1arena1.zip")
with zipfile.ZipFile(zpath,"w",zipfile.ZIP_DEFLATED) as z:
 for fn in sorted(os.listdir(OUT)):
  if fn!="m2ch1arena1.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zpath) as z: assert z.testzip() is None; n=len(z.namelist())
print("placements",len(P),"visuals",len(VIS),"zip entries",n,"zip bytes",os.path.getsize(zpath))
