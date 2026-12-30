#!/usr/bin/env python3
"""M2 ch1shrine1: Briarford outskirts shrine/crystal quest kit (Ch1), candidate only.
Crystal shard shrine, stone circle, offering bowls, banners, lanterns, path,
faceted trees, calm density, Robert-K muted Cainos. Visual+LOD1+COL GLBs,
anchors/placements, 480x270 day+night proof. Python GLBs vertex colours flat,
metres +Y base y=0 facing -Z. Scaffold adapted from m2_forestch1.py (disclosed).
No slab/checker, no raw/spend/publish/push/integration."""
import json,math,os,random,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2ch1shrine1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#6B4A33"),trunk_d=C("#54382A"),birch=C("#CFC6B2"),cut=C("#C8B088"),
 leaf1=C("#5F7031"),leaf2=C("#71803A"),leaf3=C("#4E612E"),leaf4=C("#7E8A45"),
 pine=C("#44582F"),pine2=C("#52663A"),moss=C("#6A7A3C"),moss_d=C("#57683A"),
 rock1=C("#8A8578"),rock2=C("#767165"),rock3=C("#98917F"),grass1=C("#77813C"),
 grass2=C("#667434"),dirt=C("#7A6248"),dry=C("#97904F"),ground=C("#7A803C"),
 ground_d=C("#687034"),ground_l=C("#8A9048"),path=C("#A79B7E"),cream=C("#E4D8B8"),
 cap=C("#A9705F"),berry=C("#8A5A6E"),rose=C("#B08A96"),lilac=C("#9A8AB0"),
 gold=C("#C8A85A"),crystal=C("#8A7FB8"),crystal_l=C("#B8AED8"),crystal_d=C("#6A5E9E"),
 teal=C("#7FB3A8"),teal_l=C("#A8D8CC"),banner=C("#6E5A8E"),banner_d=C("#57466E"),
 lantern=C("#E8C98A"),roof=C("#7A5A44"),wood=C("#8A6F4D"),iron=C("#5A5650"),
 candle=C("#EDE2C8"),flame=C("#E8B96A"))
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
 def shard(s,cx,cy,cz,r,h,col,lean=0.,phase=0.):
  # elongated crystal: 6-sided tapered prism + pyramid tip, base at cy
  n=6; bot=[];mid=[]
  for i in range(n):
   a=phase+2*math.pi*i/n
   bot.append((cx+r*math.cos(a),cy,cz+r*math.sin(a)))
   mid.append((cx+lean*h*.5+r*.72*math.cos(a),cy+h*.68,cz+r*.72*math.sin(a)))
  tip=(cx+lean*h,cy+h,cz)
  for i in range(n):
   j=(i+1)%n; f=.82+.3*((i*29)%4)/3
   s.quad(bot[i],bot[j],mid[j],mid[i],shade(col,f)); s.tri(mid[i],mid[j],tip,shade(col,f*1.12))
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
def crystal_shrine(lod=0):
 m=Mesh("shrine_crystal_shrine")
 # stepped stone dais (organic blobs at edges, no slab look)
 m.box(0,.13,0,2.5,.26,2.0,PAL['rock2']); m.box(0,.34,0,2.0,.18,1.55,PAL['rock1'])
 m.box(0,.5,0,1.5,.16,1.15,PAL['rock3'])
 for x,z,sd in [(-1.25,.7,201),(1.3,.6,202),(-1.2,-.75,203),(1.25,-.7,204),(0,1.05,205)]:
  m.blob(x,.12,z,.42,.16,.34,PAL['moss'],n=6,rings=2,seed=sd)
 # rear stone arch posts + lintel framing crystal
 for x in (-.85,.85):
  m.blob(x,1.25,-.42,.3,1.05,.28,PAL['rock2'],n=6 if lod else 7,rings=3,jitter=.16,seed=int(x*10)+210)
 m.box(0,2.42,-.42,2.15,.3,.42,PAL['rock1'])
 if not lod:
  for x in (-.7,-.35,0,.35,.7): m.box(x,2.62,-.42,.3,.12,.5,PAL['moss'])
  m.octa(0,2.42,-.14,.13,PAL['gold'],ry=.17)
 # hero crystal shard cluster on dais
 m.shard(0,.56,-.1,.34,1.95,PAL['crystal'],lean=.06,phase=.3)
 m.shard(-.42,.56,.08,.2,1.15,PAL['crystal_d'],lean=-.22,phase=1.1)
 m.shard(.44,.56,.05,.18,.95,PAL['teal'],lean=.26,phase=2.0)
 if not lod:
  m.shard(-.2,.56,.34,.12,.62,PAL['crystal_l'],lean=-.1,phase=.7)
  m.shard(.24,.56,.36,.1,.5,PAL['crystal_l'],lean=.14,phase=1.6)
  m.octa(0,1.55,.18,.11,PAL['crystal_l'],ry=.2)
 # offering ledge front: bowls + candles
 m.box(0,.62,.62,1.5,.14,.42,PAL['rock2'])
 for x in (-.5,0,.5):
  m.frustum(x,.62,.55,.72,.2,.26,7 if lod else 9,PAL['iron'])
  m.blob(x,.74,.62,.2,.05,.2,PAL['gold'] if x==0 else PAL['berry'],n=7,rings=2,seed=220+int(x*10))
 if not lod:
  for x in (-.72,.72):
   m.frustum(x,.72,.68,.95,.045,.04,6,PAL['candle']); m.octa(x,1.02,.68,.045,PAL['flame'],ry=.08)
 # side lanterns on dais corners
 for x in (-1.05,1.05):
  m.frustum(x,.82,0,.72,.05,.04,6,PAL['trunk_d'])
  m.box(x,1.02,.82,.22,.28,.22,PAL['lantern']); m.frustum(x,.82,1.16,1.38,.26,.03,6,PAL['roof'])
 return m
def stone_circle(lod=0):
 m=Mesh("shrine_stone_circle"); r=random.Random(231)
 n=7 if lod else 9
 for i in range(n):
  a=2*math.pi*i/n+.25; x,z=math.cos(a)*1.9,math.sin(a)*1.9
  h=r.uniform(.85,1.45)
  m.blob(x,h/2,z,.34,h/2,.3,[PAL['rock1'],PAL['rock2'],PAL['rock3']][i%3],
         n=6 if lod else 7,rings=3,jitter=.2,seed=232+i)
  if not lod and i%3==0: m.blob(x,h+.02,z,.26,.09,.22,PAL['moss'],n=6,rings=2,seed=245+i)
  m.blob(x*1.12,.07,z*1.12,.4,.09,.34,PAL['moss_d'],n=6,rings=2,seed=255+i)
 return m
def standing_stone(lod=0):
 m=Mesh("shrine_standing_stone")
 m.blob(0,.95,0,.42,1.0,.34,PAL['rock2'],n=6 if lod else 8,rings=4,jitter=.18,seed=261)
 if not lod:
  m.blob(-.1,1.72,.12,.3,.14,.24,PAL['moss'],n=6,rings=2,seed=262)
  m.octa(0,1.25,.34,.09,PAL['crystal'],ry=.14)  # inlaid shard
  m.blob(.55,.22,.3,.34,.26,.3,PAL['rock1'],n=7,rings=3,jitter=.2,seed=263)
 m.blob(0,.08,.35,.55,.1,.3,PAL['moss'],n=6,rings=2,seed=264)
 return m
def offering_bowl(lod=0):
 m=Mesh("shrine_offering_bowl")
 m.frustum(0,0,0,.42,.3,.2,7 if lod else 9,PAL['rock2'])
 m.frustum(0,0,.42,.62,.34,.46,7 if lod else 9,PAL['iron'])
 m.blob(0,.64,0,.38,.07,.38,PAL['gold'],n=8,rings=2,seed=271)
 if not lod:
  r=random.Random(272)
  for i in range(6):
   a=r.uniform(0,6.28); m.octa(math.cos(a)*.22,.72,math.sin(a)*.22,.06,
     [PAL['berry'],PAL['cream'],PAL['rose']][i%3],ry=.05)
  for x,z in ((.55,.2),(-.5,.3)):
   m.frustum(x,z,0,.3,.04,.035,6,PAL['candle']); m.octa(x,.37,z,.04,PAL['flame'],ry=.07)
 return m
def banner_post(lod=0):
 m=Mesh("shrine_banner_post")
 m.frustum(0,0,0,2.6,.07,.05,7,PAL['trunk'])
 m.box(.34,2.48,0,.78,.07,.07,PAL['trunk_d'])
 m.frustum(0,0,2.6,2.82,.14,.02,6,PAL['gold'])
 # hanging banner: tapered cloth panels with crystal emblem
 m.box(.34,1.92,0,.62,1.05,.05,PAL['banner'])
 m.box(.34,1.32,0,.44,.2,.05,PAL['banner_d'])
 if not lod:
  m.box(.34,2.38,0,.62,.12,.06,PAL['gold'])
  m.octa(.34,1.95,.05,.14,PAL['crystal_l'],ry=.22)
  m.box(.1,1.55,.03,.08,.5,.04,PAL['banner_d']); m.box(.58,1.55,.03,.08,.5,.04,PAL['banner_d'])
 m.blob(0,.07,0,.3,.08,.26,PAL['moss'],n=6,rings=2,seed=281)
 return m
def lantern_post(lod=0):
 m=Mesh("shrine_lantern_post"); m.frustum(0,0,0,1.5,.07,.05,7,PAL['trunk'])
 m.box(0,1.68,0,.26,.34,.26,PAL['lantern']); m.frustum(0,0,1.85,2.08,.24,.03,6,PAL['roof'])
 if not lod: m.octa(0,1.68,.15,.06,PAL['flame'],ry=.09)
 m.blob(0,.06,0,.26,.07,.22,PAL['moss'],n=6,rings=2,seed=291)
 return m
def crystal_cluster(lod=0):
 m=Mesh("shrine_crystal_cluster")
 m.blob(0,.14,0,.55,.2,.48,PAL['rock2'],n=7,rings=2,jitter=.18,seed=301)
 m.shard(0,.2,0,.22,1.25,PAL['crystal'],lean=.08,phase=.4)
 m.shard(-.34,.16,.14,.14,.78,PAL['crystal_d'],lean=-.3,phase=1.2)
 m.shard(.36,.16,-.08,.12,.62,PAL['teal'],lean=.34,phase=2.1)
 if not lod:
  m.shard(.14,.16,.32,.09,.45,PAL['crystal_l'],lean=.12,phase=.9)
  m.blob(-.3,.24,-.3,.3,.1,.26,PAL['moss'],n=6,rings=2,seed=302)
 return m
def cairn(lod=0):
 m=Mesh("shrine_prayer_cairn"); r=random.Random(311)
 y=0
 for i,rr in enumerate((.52,.42,.33,.24,.16) if not lod else (.5,.36,.22)):
  m.blob(r.uniform(-.05,.05),y+rr*.55,r.uniform(-.05,.05),rr,rr*.62,rr*.85,
         [PAL['rock1'],PAL['rock3'],PAL['rock2']][i%3],n=6 if lod else 7,rings=3,jitter=.16,seed=312+i)
  y+=rr*1.02
 m.octa(0,y+.12,0,.09,PAL['crystal'],ry=.16)
 if not lod:
  for x,z in ((.62,.25),(-.58,.35)):
   m.frustum(x,z,0,.26,.04,.035,6,PAL['candle']); m.octa(x,.33,z,.04,PAL['flame'],ry=.07)
 return m
def rope_barrier(lod=0):
 m=Mesh("shrine_rope_barrier")
 for x in (-1.1,0,1.1):
  m.box(x,.42,0,.12,.84,.12,PAL['wood']); m.frustum(x,0,.84,.98,.1,.02,4,PAL['gold'])
 # sagging rope as segmented thin boxes
 for x0 in (-1.1,0):
  seg=3 if lod else 5
  for i in range(seg):
   t=(i+.5)/seg; x=x0+1.1*t; y=.8-.16*math.sin(math.pi*t)
   m.box(x,y,0,1.1/seg+.03,.045,.045,PAL['banner_d'],rot=0)
 if not lod:
  for x in (-.55,.55): m.octa(x,.52,0,.07,PAL['crystal_l'],ry=.11)
 return m
def altar_table(lod=0):
 m=Mesh("shrine_altar_table")
 m.box(0,.78,0,1.7,.14,.8,PAL['rock1'])
 for x in (-.68,.68): m.box(x,.36,0,.24,.72,.6,PAL['rock2'])
 m.box(0,.1,0,1.85,.2,.95,PAL['rock2'])
 m.blob(-.9,.1,.4,.36,.13,.3,PAL['moss'],n=6,rings=2,seed=321)
 # cloth runner + book/scroll + bowls
 m.box(0,.87,0,.7,.04,.84,PAL['banner'])
 m.box(-.18,.94,.05,.42,.09,.3,PAL['cream'],rot=.15); m.box(-.18,.99,.05,.36,.03,.24,PAL['rose'],rot=.15)
 for x in (.55,-.62):
  m.frustum(x,0,.85,.98,.16,.22,7 if lod else 9,PAL['iron'])
  m.blob(x,1.0,0,.18,.05,.18,PAL['gold'] if x>0 else PAL['berry'],n=7,rings=2,seed=322)
 if not lod:
  for x,z in ((.32,.28),(.32,-.28)):
   m.frustum(x,z,.85,1.12,.04,.035,6,PAL['candle']); m.octa(x,1.19,z,.04,PAL['flame'],ry=.07)
  m.octa(0,1.18,0,.1,PAL['crystal'],ry=.18)
 return m
def oak(lod=0):
 m=Mesh("shrine_oak_a"); trunk(m,2.6,.26,.2)
 blobs=[(0.2,3.6,0,1.55,1.0,PAL['leaf3'],11),(-.9,3.15,.25,1.0,.75,PAL['leaf1'],12),
  (1.25,3.2,-.2,1.05,.8,PAL['leaf2'],13),(.25,4.45,0,1.05,.75,PAL['leaf4'],14),(-.35,2.85,-.55,.8,.6,PAL['leaf1'],15)]
 if lod: blobs=blobs[::2]
 for cx,cy,cz,rx,ry,c,sd in blobs: m.blob(cx,cy,cz,rx,ry,rx*.85,c,n=6 if lod else 8,rings=3 if lod else 4,seed=sd)
 return m
def pine(lod=0):
 m=Mesh("shrine_pine_b"); m.frustum(0,0,0,1.4,.18,.12,7,PAL['trunk'])
 for k in range(3 if lod else 4):
  y0=1.1+k*.85; rr=1.15-.27*k
  m.frustum(0,0,y0,y0+1.15,rr,rr*.3,6 if lod else 8,PAL['pine'] if k%2==0 else PAL['pine2'],phase=k*.7)
 return m
def bush(lod=0):
 m=Mesh("shrine_bush_a")
 for x,z,c,sd in [(-.4,0,PAL['leaf3'],61),(0,.18,PAL['leaf1'],62),(.42,-.05,PAL['leaf2'],63)]:
  m.blob(x,.5,z,.55,.45,.48,c,n=6 if lod else 7,rings=3,seed=sd)
 if not lod: m.blob(.05,.92,0,.42,.32,.38,PAL['leaf4'],n=7,rings=3,seed=64)
 return m
def fern(lod=0):
 m=Mesh("shrine_fern_clump"); r=random.Random(81)
 for i in range(7 if lod else 13):
  a=2*math.pi*i/(7 if lod else 13)+r.uniform(-.15,.15)
  m.blade(math.cos(a)*.08,math.sin(a)*.08,r.uniform(.6,.9),.09,[PAL['leaf1'],PAL['leaf2'],PAL['grass1']][i%3],lean=.7,ang=a)
 return m
def grass(lod=0):
 m=Mesh("shrine_grass_tuft"); r=random.Random(91)
 for i in range(9 if lod else 20):
  a=r.uniform(0,6.28); d=r.uniform(0,.42)
  m.blade(math.cos(a)*d,math.sin(a)*d*.8,r.uniform(.4,.72),.05,[PAL['grass1'],PAL['grass2'],PAL['leaf4']][i%3],lean=r.uniform(.15,.45),ang=a)
 return m
def flowers(lod=0):
 m=Mesh("shrine_flower_patch"); r=random.Random(101)
 cols=[PAL['cream'],PAL['rose'],PAL['lilac'],PAL['gold']]
 for i in range(8 if lod else 18):
  x,z=r.uniform(-.6,.6),r.uniform(-.45,.45); h=r.uniform(.3,.52)
  m.blade(x,z,h,.035,PAL['grass2'],lean=.18,ang=r.uniform(0,6.28))
  m.octa(x+.05,h+.05,z,.07,cols[i%4],ry=.045)
 m.blob(0,.08,0,.62,.1,.48,PAL['moss'],n=7,rings=2,seed=102)
 return m
def rock_a(lod=0):
 m=Mesh("shrine_rock_a"); m.blob(0,.42,0,.72,.5,.58,PAL['rock1'],n=6 if lod else 8,rings=3 if lod else 4,jitter=.2,seed=111)
 if not lod:
  m.blob(-.55,.2,.3,.36,.26,.3,PAL['rock2'],n=7,rings=3,jitter=.2,seed=112)
  m.blob(-.15,.82,.1,.42,.16,.36,PAL['moss'],n=7,rings=2,seed=113)
 return m
def path_stones(lod=0):
 m=Mesh("shrine_path_stones"); r=random.Random(191)
 for i in range(5 if lod else 9):
  x=r.uniform(-.5,.5); z=-.8+i*.2
  m.blob(x,.045,z,r.uniform(.2,.32),.05,r.uniform(.16,.24),PAL['rock3'] if i%2 else PAL['path'],n=6,rings=2,seed=192+i)
 return m
def signpost(lod=0):
 m=Mesh("shrine_signpost_briarford"); m.frustum(0,0,0,1.7,.07,.05,7,PAL['trunk'])
 m.box(.32,1.45,0,.85,.2,.06,PAL['wood'],rot=.06); m.box(-.3,1.18,0,.78,.2,.06,PAL['wood'],rot=-.05)
 m.frustum(0,0,1.7,1.9,.16,.03,6,PAL['roof'])
 if not lod: m.octa(0,1.02,.06,.08,PAL['crystal'],ry=.12)
 m.blob(0,.06,0,.28,.07,.24,PAL['moss'],n=6,rings=2,seed=181)
 return m
BUILDERS=[crystal_shrine,stone_circle,standing_stone,offering_bowl,banner_post,
 lantern_post,crystal_cluster,cairn,rope_barrier,altar_table,oak,pine,bush,fern,
 grass,flowers,rock_a,path_stones,signpost]
VIS=[b(0) for b in BUILDERS]; LOD=[b(1) for b in BUILDERS]
for v,l in zip(VIS,LOD): l.name=v.name+"_LOD1"
def col_mesh(v):
 mn,mx=v.bounds(); m=Mesh("COL_"+v.name)
 if any(k in v.name for k in ("oak","pine")):
  m.frustum(0,0,0,float(mx[1]),.3,.3,8,PAL['rock2'])
 elif any(k in v.name for k in ("grass","flower","fern","path_stones")):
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
 gltf={"asset":{"version":"2.0","generator":"m2_ch1shrine1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
def path_x(z): return .8*math.sin(z*.45)+.2
def build_ground():
 g=Mesh("shrine_ground"); r=random.Random(7); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.5; v=-12.5
 while v<4:
  u=-11
  while u<11:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.55+cz*.8)*math.sin(cz*.6-cx*.35)
   base=shade(PAL['ground'],.96+.07*vv)
   if vv>.88: base=shade(PAL['ground_l'],.97)
   if vv<.1: base=shade(PAL['moss_d'],1.12)
   dc=math.hypot(cx-.2,(cz+1.9)*1.2)
   if dc<2.6: base=shade(PAL['dry'],.97+.05*vv)          # shrine clearing
   if 2.45<dc<2.85: base=shade(PAL['path'],.9)          # worn ring at stone circle
   d=abs(cx-path_x(cz))
   if d<.55 and cz>-.6: base=shade(PAL['path'],.95+.08*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   elif d<.85 and cz>-1.2: base=shade(PAL['dirt'],1.02)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
GROUND=build_ground()
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
for n,x,z,sc,rot in [("shrine_pine_b",-6.8,-3.6,1.1,.4),("shrine_oak_a",-4.7,-3.5,1.,.3),
 ("shrine_oak_a",-2.8,-3.9,1.05,1.2),("shrine_pine_b",2.9,-3.8,1.1,1.),
 ("shrine_oak_a",4.8,-3.5,.95,2.2),("shrine_pine_b",6.6,-3.4,1.05,1.8),
 ("shrine_oak_a",-8.2,-2.7,.9,1.7),("shrine_oak_a",7.9,-2.8,.9,2.6),
 ("shrine_pine_b",-7.5,-.4,1.,2.4),("shrine_oak_a",7.8,-.5,.92,.9),
 ("shrine_pine_b",-5.6,-5.5,.95,.3),("shrine_oak_a",-2.4,-5.7,.9,1.1),
 ("shrine_pine_b",1.2,-5.7,.95,.7),("shrine_oak_a",4.6,-5.6,.9,1.5),
 ("shrine_pine_b",7.4,-5.4,.95,2.3)]:
 add(n,x,z,sc,rot)
add("shrine_crystal_shrine",.2,-2.15,1.35,0)
add("shrine_stone_circle",.2,-1.9,1.15,0)
add("shrine_altar_table",.2,-.55,1.,0)
add("shrine_rope_barrier",.2,.25,1.15,0)
add("shrine_banner_post",-2.5,-1.5,1.,.15); add("shrine_banner_post",2.35,-1.7,1.,-.2)
add("shrine_lantern_post",path_x(.6)-1.15,.6,1.,0); add("shrine_lantern_post",path_x(2.4)+1.15,2.4,1.,0)
add("shrine_offering_bowl",-1.7,-.5,1.,.4); add("shrine_offering_bowl",2.0,-.35,1.,1.2)
add("shrine_crystal_cluster",-2.9,-2.6,1.,.6); add("shrine_crystal_cluster",3.2,-2.9,.85,2.1)
add("shrine_standing_stone",-3.6,-.9,1.,.5); add("shrine_standing_stone",3.9,-1.1,.9,-.4)
add("shrine_prayer_cairn",-2.2,.7,1.,0); add("shrine_prayer_cairn",2.7,.9,.85,1.)
add("shrine_signpost_briarford",path_x(3.1)+1.3,3.1,1.,-.3)
for n,x,z,sc,rot in [("shrine_fern_clump",-3.1,-1.9,1.1,.4),("shrine_rock_a",-4.4,-1.8,1.,.9),
 ("shrine_bush_a",-4.6,-.2,1.,1.6),("shrine_fern_clump",3.4,-2.0,1.1,2.2),
 ("shrine_bush_a",4.7,-.1,1.,.5),("shrine_rock_a",5.2,-2.0,.9,2.),
 ("shrine_bush_a",-6.2,-.7,1.1,.3),("shrine_bush_a",6.3,-.6,1.1,1.9),
 ("shrine_bush_a",-7.8,.9,1.1,1.4),("shrine_fern_clump",-8.3,2.6,1.1,.2),
 ("shrine_fern_clump",8.4,2.7,1.1,1.6),("shrine_rock_a",-6.4,1.9,.9,2.),
 ("shrine_rock_a",6.6,2.1,.9,.7)]:
 add(n,x,z,sc,rot)
for z in (.4,1.9,3.3):
 add("shrine_path_stones",path_x(z),z,.9,math.atan(.8*.45*math.cos(z*.45)))
for z,side in [(-.2,-1),(.2,1),(1.3,-1),(1.7,1),(2.8,-1),(3.2,1)]:
 x=path_x(z)+side*1.4
 add("shrine_grass_tuft",x,z,1.35,abs(z))
 add("shrine_fern_clump",x+side*.6,z+.3,.95,z)
for z,side in [(.7,-1),(2.1,1),(3.4,-1)]:
 add("shrine_flower_patch",path_x(z)+side*1.55,z,1.3,abs(z)*2)
for n,x,z,sc,rot in [("shrine_grass_tuft",-3.8,2.7,1.5,.6),("shrine_flower_patch",-4.8,3.4,1.4,.4),
 ("shrine_grass_tuft",4.2,3.3,1.4,.2),("shrine_flower_patch",-2.6,-3.1,1.2,1.),
 ("shrine_flower_patch",2.9,-3.3,1.2,2.)]:
 add(n,x,z,sc,rot)
FLAT={"shrine_path_stones","shrine_flower_patch","shrine_grass_tuft"}
def render(W=480,H=270,night=False,scale=31.0,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(30,42,58) if night else (158,180,168)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.88-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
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
  for x,z,rr0 in [(.2,-1.9,52),(path_x(.6)-1.15,.6,28),(path_x(2.4)+1.15,2.4,28),
                  (-2.5,-1.5,22),(2.35,-1.7,22)]:
   px,py,_=proj((x,.9,z))
   for rr,a in [(rr0,16),(rr0*.6,26),(rr0*.28,46)]:
    dr.ellipse([px-rr,py-rr*.45,px+rr,py+rr*.45],fill=(255,176,92,a))
   dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,224,170,255))
  px,py,_=proj((.2,2.6,-2.15)); dr.ellipse([px-5,py-5,px+5,py+5],fill=(184,174,216,80))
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
write_glb(GROUND,os.path.join(OUT,"shrine_ground.glb"))
assert read_tris(os.path.join(OUT,"shrine_ground.glb"))==len(GROUND.tris)
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,720),(190,198,184)); dr=ImageDraw.Draw(sheet)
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
 extra={}
 if s["name"]=="shrine_crystal_shrine":
  extra={"crystal_tip":[0,2.51,-.1],"crystal_core":[0,1.55,.18],
   "offering_ledge":[0,.72,.62],"lantern_l":[-1.05,1.02,.82],"lantern_r":[1.05,1.02,.82],
   "quest_interact":[0,.9,.95]}
 elif s["name"]=="shrine_lantern_post": extra={"lantern":[0,1.68,0]}
 elif s["name"]=="shrine_banner_post": extra={"banner":[.34,1.92,0]}
 elif s["name"]=="shrine_altar_table": extra={"altar_top":[0,.9,0],"crystal":[0,1.18,0]}
 elif s["name"]=="shrine_stone_circle": extra={"circle_centre":[0,0,0],"circle_radius_m":1.9}
 anchors[s["name"]]={"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
  "lod1":s["name"]+"_LOD1.glb","col":"COL_"+s["name"]+".glb","anchors":extra,
  "y_sort":"base origin y=0"}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
manifest=f"""# m2ch1shrine1 — Briarford outskirts shrine/crystal quest kit (Ch1) candidate

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; scaffold adapted from `m2_forestch1.py`, no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z.

## Contents
- {len(VIS)} visual meshes, each with `_LOD1` + `COL_` GLB ({len(VIS)*3} GLBs) + `shrine_ground.glb` organic ground/path/clearing.
- Hero crystal shard shrine (stepped dais, stone arch, violet/teal shard cluster, offering ledge bowls+candles, corner lanterns), stone circle, standing stones (crystal inlay), offering bowls, banner posts (crystal emblem), lantern posts, crystal clusters, prayer cairns, rope barrier, altar table (runner/book/bowls/candles), faceted oak/pine, bush/fern/grass/flowers/rock, path stones, Briarford signpost.
- `anchors.json` (footprint/height/LOD/COL, crystal tip/core, quest interact, lantern/banner/altar/circle anchors), `stats.json`, `scene_placements.json` ({len(P)} placements), script `m2_ch1shrine1.py`.
- Proof: calm shrine clearing in stone circle at path end, banners/lanterns/altar/rope barrier, trees framing, day+night 480x270; preview sheet of all {len(VIS)} visuals.

## Verified
- All {len(VIS)*3+1} GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; crystal/banner/cloth forms formulaic, no cloth sim.
- LOD1 is detail-omission/reduced segments, COL is cylinder/box proxy — both untested in engine; stone-circle COL is one box over the ring (walk-through centre not modelled).
- Painter-sort proof, composite shadows/glow, night grade only; no engine lighting/animation, crystal glow is composite.
- Signpost boards blank (no text); scale vs Elyra/house and beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
import shutil; shutil.copyfile(os.path.join(WS,"m2_ch1shrine1.py"),os.path.join(OUT,"m2_ch1shrine1.py"))
zpath=os.path.join(OUT,"m2ch1shrine1.zip")
with zipfile.ZipFile(zpath,"w",zipfile.ZIP_DEFLATED) as z:
 for fn in sorted(os.listdir(OUT)):
  if fn!="m2ch1shrine1.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zpath) as z: assert z.testzip() is None; n=len(z.namelist())
print("placements",len(P),"visuals",len(VIS),"zip entries",n,"zip bytes",os.path.getsize(zpath))
