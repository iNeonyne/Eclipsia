#!/usr/bin/env python3
"""M2 ch1path1: Briarford path/terrain transition kit (Ch1), candidate only.
Organic dirt/cobble/grass/forest path pieces, bends, junctions, steps,
ford stones. Visual+LOD1+COL GLBs, anchors/placements, 480x270 day+night.
Python GLBs vertex colours flat, metres +Y base y=0 facing -Z.
No slab/checker, no raw/spend/publish/push/integration."""
import json,math,os,random,struct,zipfile,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2ch1path1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(grass=C("#77813C"),grass_d=C("#667434"),grass_l=C("#8A9048"),moss=C("#6A7A3C"),
 dirt=C("#8F7557"),dirt_d=C("#7A6248"),dirt_l=C("#A38A68"),sand=C("#A79B7E"),
 cobble=C("#8A8578"),cobble_d=C("#767165"),cobble_l=C("#98917F"),stone=C("#878579"),
 rock=C("#8A8578"),rock_d=C("#767165"),leaf=C("#7E6A45"),leaf2=C("#8F7A52"),
 wood=C("#8A6F4D"),wood_d=C("#6B4A33"),trunk=C("#6B4A33"),leafg=C("#5F7031"),
 leafg2=C("#71803A"),pine=C("#44582F"),water=C("#5E7E7A"),water_l=C("#7FA39B"),
 mud=C("#5E4C3A"),cream=C("#E4D8B8"),lantern=C("#E8C98A"),roof=C("#7A5A44"))
class Mesh:
 def __init__(s,name): s.name=name; s.tris=[]
 def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
 def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
 def frustum(s,cx,cz,y0,y1,r0,r1,n,col,phase=0.):
  bot=[(cx+r0*math.cos(phase+2*math.pi*i/n),y0,cz+r0*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  top=[(cx+r1*math.cos(phase+2*math.pi*i/n),y1,cz+r1*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  for i in range(n):
   j=(i+1)%n; s.quad(bot[i],bot[j],top[j],top[i],shade(col,.9+.16*((i*37)%5)/4))
  if r1>.01:
   ctr=(cx,y1,cz)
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
 def box(s,cx,cy,cz,sx,sy,sz,col,rot=0.):
  cr,sr=math.cos(rot),math.sin(rot); pts=[]
  for dy in (-sy/2,sy/2):
   for dx,dz in ((-sx/2,-sz/2),(sx/2,-sz/2),(sx/2,sz/2),(-sx/2,sz/2)):
    pts.append((cx+dx*cr-dz*sr,cy+dy,cz+dx*sr+dz*cr))
  for a,b,c,d,f in [(0,1,2,3,.78),(4,7,6,5,1.08),(0,4,5,1,.92),(1,5,6,2,.85),(2,6,7,3,.98),(3,7,4,0,.88)]:
   s.quad(pts[a],pts[b],pts[c],pts[d],shade(col,f))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
# --- organic path helpers ---
def strip(m,pts,width,cols,y=.03,seed=1,jit=.12):
 """Ribbon along pts [(x,z)...] with jittered width, faceted colour bands."""
 r=random.Random(seed); L=[];R=[]
 for i,(x,z) in enumerate(pts):
  if i==0: dx,dz=pts[1][0]-x,pts[1][1]-z
  elif i==len(pts)-1: dx,dz=x-pts[i-1][0],z-pts[i-1][1]
  else: dx,dz=pts[i+1][0]-pts[i-1][0],pts[i+1][1]-pts[i-1][1]
  ln=math.hypot(dx,dz) or 1; px,pz=-dz/ln,dx/ln
  wl=width/2*(1+r.uniform(-jit,jit)); wr=width/2*(1+r.uniform(-jit,jit))
  L.append((x+px*wl,y+r.uniform(0,.012),z+pz*wl)); R.append((x-px*wr,y+r.uniform(0,.012),z-pz*wr))
 for i in range(len(pts)-1):
  cx,cz=(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2
  mid=(cx,y+.018,cz)
  col=cols[i%len(cols)]
  m.tri(L[i],R[i],mid,shade(col,.96+.05*((i*7)%3)/2))
  m.tri(R[i],R[i+1],mid,shade(col,.9+.06*((i*5)%3)/2))
  m.tri(R[i+1],L[i+1],mid,shade(col,1.0))
  m.tri(L[i+1],L[i],mid,shade(col,.93))
def patch(m,cx,cz,rx,rz,col,y=.025,seed=1,n=9):
 r=random.Random(seed); ring=[]
 for i in range(n):
  a=2*math.pi*i/n; j=1+r.uniform(-.18,.18)
  ring.append((cx+rx*j*math.cos(a),y+r.uniform(0,.01),cz+rz*j*math.sin(a)))
 ctr=(cx,y+.02,cz)
 for i in range(n): m.tri(ring[i],ring[(i+1)%n],ctr,shade(col,.92+.12*((i*3)%4)/3))
def tufts(m,r,count,area,h=.45):
 for i in range(count):
  x=r.uniform(-area[0],area[0]); z=r.uniform(-area[1],area[1])
  m.blade(x,z,r.uniform(h*.7,h*1.15),.045,[PAL['grass'],PAL['grass_d'],PAL['grass_l']][i%3],
          lean=r.uniform(.15,.4),ang=r.uniform(0,6.28))
def cobbles(m,r,count,area,y=.05):
 for i in range(count):
  x=r.uniform(-area[0],area[0]); z=r.uniform(-area[1],area[1])
  m.blob(x,y,z,r.uniform(.14,.24),.05,r.uniform(.11,.18),
         [PAL['cobble'],PAL['cobble_d'],PAL['cobble_l']][i%3],n=6,rings=2,seed=r.randint(1,9999))
def edge_rocks(m,r,pts,side=1):
 for i,(x,z) in enumerate(pts):
  m.blob(x+side*r.uniform(.85,1.05),.09,z+r.uniform(-.2,.2),r.uniform(.14,.24),.11,r.uniform(.12,.2),
         PAL['rock'] if i%2 else PAL['rock_d'],n=6,rings=2,jitter=.2,seed=r.randint(1,9999))
# --- builders ---
def dirt_straight(lod=0):
 m=Mesh("path_dirt_straight"); r=random.Random(11)
 pts=[(.18*math.sin(z*1.1),z) for z in (-2,-1.2,-.4,.4,1.2,2)]
 strip(m,pts,1.7,[PAL['dirt'],PAL['dirt_l'],PAL['dirt_d']],seed=11)
 strip(m,[(x,z) for x,z in pts],.8,[PAL['sand'],PAL['dirt_l']],y=.045,seed=12)
 if not lod: edge_rocks(m,r,pts[::2],1); edge_rocks(m,r,pts[1::2],-1)
 tufts(m,r,6 if lod else 16,(1.5,2.1))
 return m
def dirt_bend(lod=0):
 m=Mesh("path_dirt_bend"); r=random.Random(21)
 pts=[(1.6*math.cos(a),1.6*math.sin(a)-.4) for a in [x*.32 for x in range(-4,5)]]
 strip(m,pts,1.65,[PAL['dirt'],PAL['dirt_d'],PAL['dirt_l']],seed=21)
 strip(m,pts,.75,[PAL['sand'],PAL['dirt_l']],y=.045,seed=22)
 if not lod:
  for x,z in pts[::2]: m.blob(x*1.55,.1,z*1.3-.2,.2,.12,.16,PAL['rock'],n=6,rings=2,seed=r.randint(1,999))
 tufts(m,r,6 if lod else 14,(2.2,2.0))
 return m
def cobble_straight(lod=0):
 m=Mesh("path_cobble_straight"); r=random.Random(31)
 pts=[(.14*math.sin(z*.9),z) for z in (-2,-1.2,-.4,.4,1.2,2)]
 strip(m,pts,1.9,[PAL['dirt_d'],PAL['cobble_d']],y=.025,seed=31)
 cobbles(m,r,26 if lod else 64,(.78,1.95))
 if not lod: edge_rocks(m,r,pts,1); edge_rocks(m,r,pts,-1)
 tufts(m,r,4 if lod else 10,(1.4,2.1),h=.35)
 return m
def cobble_bend(lod=0):
 m=Mesh("path_cobble_bend"); r=random.Random(41)
 pts=[(1.7*math.cos(a),1.7*math.sin(a)-.4) for a in [x*.3 for x in range(-4,5)]]
 strip(m,pts,1.85,[PAL['dirt_d'],PAL['cobble_d']],y=.025,seed=41)
 for i in range(24 if lod else 58):
  a=r.uniform(-1.15,1.15); rad=1.7+r.uniform(-.72,.72)
  m.blob(rad*math.cos(a),.05,rad*math.sin(a)-.4,r.uniform(.14,.23),.05,r.uniform(.11,.17),
         [PAL['cobble'],PAL['cobble_d'],PAL['cobble_l']][i%3],n=6,rings=2,seed=r.randint(1,9999))
 tufts(m,r,4 if lod else 9,(2.3,2.0),h=.35)
 return m
def cobble_junction(lod=0):
 m=Mesh("path_cobble_junction"); r=random.Random(51)
 patch(m,0,0,1.55,1.45,PAL['dirt_d'],seed=51,n=11)
 for ang in (math.pi/2,-math.pi/2,.5):
  pts=[(math.cos(ang)*d,math.sin(ang)*d) for d in (0,.9,1.8,2.6)]
  strip(m,pts,1.7,[PAL['dirt_d'],PAL['cobble_d']],y=.028,seed=int(ang*10)+60)
 cobbles(m,r,34 if lod else 80,(1.9,2.2))
 # signpost + lantern at junction corner (Ch1 wayfinding)
 m.frustum(1.35,1.15,0,1.65,.07,.05,7,PAL['trunk'])
 m.box(1.62,1.42,1.15,.8,.2,.06,PAL['wood'],rot=.08)
 m.box(1.1,1.16,1.15,.72,.2,.06,PAL['wood'],rot=-.06)
 m.box(1.35,1.86,1.15,.24,.3,.24,PAL['lantern']); m.frustum(1.35,1.15,2.0,2.22,.22,.03,6,PAL['roof'])
 tufts(m,r,5 if lod else 12,(2.4,2.4),h=.35)
 return m
def dirt_junction(lod=0):
 m=Mesh("path_dirt_junction"); r=random.Random(61)
 patch(m,0,0,1.5,1.4,PAL['dirt'],seed=61,n=11)
 for ang in (math.pi/2,-math.pi/2,-.6):
  pts=[(math.cos(ang)*d+.12*math.sin(d*2),math.sin(ang)*d) for d in (0,.9,1.8,2.6)]
  strip(m,pts,1.55,[PAL['dirt'],PAL['dirt_l'],PAL['dirt_d']],seed=int(ang*10)+70)
  strip(m,pts,.7,[PAL['sand'],PAL['dirt_l']],y=.045,seed=int(ang*10)+71)
 if not lod: edge_rocks(m,r,[(1.5,.8),(-1.4,-.9),(1.2,-1.5)],1)
 tufts(m,r,6 if lod else 15,(2.4,2.4))
 return m
def forest_straight(lod=0):
 m=Mesh("path_forest_straight"); r=random.Random(71)
 pts=[(.3*math.sin(z*.8),z) for z in (-2.2,-1.3,-.45,.45,1.3,2.2)]
 strip(m,pts,1.8,[PAL['leaf'],PAL['leaf2'],PAL['dirt_d']],seed=71)
 strip(m,pts,.85,[PAL['dirt'],PAL['leaf2']],y=.045,seed=72)
 # roots crossing + fallen branch + mushrooms
 for z in (-1.4,.2,1.5):
  for i,x in enumerate((-.8,-.35,.1,.55)):
   m.blob(x+.3*math.sin(z*.8),.07,z+.06*i,.26,.08,.13,PAL['trunk'],n=6,rings=2,seed=int(z*10)+i+80)
 if not lod:
  for i in range(7):
   x,z=r.uniform(-1.3,1.3),r.uniform(-2,2)
   m.frustum(x,z,0,.2,.04,.03,6,PAL['cream']); m.blob(x,.26,z,.12,.07,.12,PAL['roof'],n=6,rings=2,seed=90+i)
 tufts(m,r,8 if lod else 20,(1.6,2.2),h=.55)
 return m
def grass_trail(lod=0):
 m=Mesh("path_grass_trail"); r=random.Random(81)
 pts=[(.35*math.sin(z*.7),z) for z in (-2.2,-1.3,-.45,.45,1.3,2.2)]
 strip(m,pts,1.5,[PAL['grass_l'],PAL['grass'],PAL['moss']],y=.03,seed=81)
 strip(m,pts,.6,[PAL['sand'],PAL['dirt_l']],y=.04,seed=82)
 tufts(m,r,10 if lod else 26,(1.5,2.2),h=.5)
 if not lod:
  for i in range(8):
   m.blob(r.uniform(-1.2,1.2),.16,r.uniform(-2,2),.07,.05,.07,
          [PAL['cream'],PAL['lantern']][i%2],n=6,rings=2,seed=100+i)
 return m
def trans_dirt_cobble(lod=0):
 m=Mesh("transition_dirt_cobble"); r=random.Random(91)
 pts=[(.15*math.sin(z),z) for z in (-2.2,-1.3,-.45,.45,1.3,2.2)]
 strip(m,pts,1.8,[PAL['dirt'],PAL['dirt_l']],seed=91)
 # cobbles fade in toward +z (town side)
 for i in range(18 if lod else 46):
  z=r.uniform(-.4,2.1); dens=(z+.4)/2.5
  if r.random()>dens+.25: continue
  m.blob(r.uniform(-.75,.75)+.15*math.sin(z),.05,z,r.uniform(.14,.23),.05,r.uniform(.11,.17),
         [PAL['cobble'],PAL['cobble_l'],PAL['cobble_d']][i%3],n=6,rings=2,seed=r.randint(1,9999))
 if not lod: edge_rocks(m,r,pts[::2],1); edge_rocks(m,r,pts[1::2],-1)
 tufts(m,r,5 if lod else 12,(1.5,2.2),h=.38)
 return m
def trans_grass_dirt(lod=0):
 m=Mesh("transition_grass_dirt"); r=random.Random(101)
 patch(m,0,-1.5,1.5,1.1,PAL['grass'],seed=101,n=10)
 patch(m,.1,.2,1.35,1.0,PAL['moss'],seed=102,n=10)
 pts=[(.2*math.sin(z*.9),z) for z in (-2.2,-1.3,-.45,.45,1.3,2.2)]
 strip(m,pts,1.45,[PAL['dirt_l'],PAL['dirt'],PAL['sand']],seed=103)
 tufts(m,r,10 if lod else 24,(1.6,2.2),h=.5)
 return m
def trans_forest_grass(lod=0):
 m=Mesh("transition_forest_grass"); r=random.Random(111)
 patch(m,0,-1.5,1.6,1.15,PAL['leaf'],seed=111,n=10)
 patch(m,-.1,.3,1.45,1.05,PAL['moss'],seed=112,n=10)
 patch(m,.1,1.7,1.4,.9,PAL['grass'],seed=113,n=10)
 pts=[(.3*math.sin(z*.75),z) for z in (-2.2,-1.3,-.45,.45,1.3,2.2)]
 strip(m,pts,1.35,[PAL['dirt'],PAL['leaf2'],PAL['sand']],seed=114)
 tufts(m,r,10 if lod else 24,(1.6,2.2),h=.52)
 if not lod:
  m.blob(-1.35,.35,-1.6,.5,.42,.44,PAL['leafg'],n=7,rings=3,seed=115)
  m.blob(1.4,.3,1.6,.45,.36,.4,PAL['leafg2'],n=7,rings=3,seed=116)
 return m
def steps_stone(lod=0):
 m=Mesh("path_steps_stone"); r=random.Random(121)
 for i in range(5):
  z=-1.2+i*.6; y=.14+i*.24; w=1.9-i*.08
  for j in range(3 if lod else 5):
   x=-w/2+w*(j+.5)/(3 if lod else 5)
   m.blob(x+r.uniform(-.05,.05),y-.08,z,r.uniform(.2,.3),.13,r.uniform(.24,.32),
          [PAL['stone'],PAL['cobble'],PAL['cobble_d']][(i+j)%3],n=6,rings=3,jitter=.18,seed=r.randint(1,9999))
  m.blob(-w/2-.25,y-.1,z,.24,.2,.26,PAL['rock_d'],n=6,rings=3,jitter=.2,seed=r.randint(1,999))
  m.blob(w/2+.25,y-.1,z,.24,.2,.26,PAL['rock'],n=6,rings=3,jitter=.2,seed=r.randint(1,999))
 patch(m,0,-1.95,1.2,.55,PAL['dirt'],seed=122)
 patch(m,0,1.95,1.1,.5,PAL['grass'],y=1.18,seed=123)
 tufts(m,r,4 if lod else 10,(1.6,1.8),h=.4)
 return m
def steps_timber(lod=0):
 m=Mesh("path_steps_timber"); r=random.Random(131)
 for i in range(5):
  z=-1.2+i*.6; y=.16+i*.24
  for j in range(3):
   m.box(-.62+j*.62,y,z,.6,.13,.52,PAL['wood'] if (i+j)%2 else PAL['wood_d'],rot=r.uniform(-.03,.03))
  for x in (-.95,.95): m.box(x,y-.12,z,.14,y+.1,.14,PAL['trunk'])
 for x in (-1.05,1.05):  # handrail posts + sloped rail segments
  for i in range(3):
   z=-1.2+i*1.2; y=.16+(i*2)*.24
   m.box(x,y+.45,z,.11,1.0,.11,PAL['trunk'])
  for i in range(4):
   z=-.9+i*.6; y=.16+(i+.5)*.24+.92
   m.box(x,y,z,.09,.09,.72,PAL['wood'],rot=0)
 patch(m,0,-1.95,1.2,.55,PAL['dirt'],seed=132)
 tufts(m,r,4 if lod else 10,(1.6,1.8),h=.4)
 return m
def ford_stones(lod=0):
 m=Mesh("path_ford_stones"); r=random.Random(141)
 # stream band across x, stones stepping in z
 patch(m,0,0,2.6,1.05,PAL['water'],y=.02,seed=141,n=12)
 patch(m,-1.2,.15,1.3,.7,PAL['water_l'],y=.032,seed=142,n=9)
 patch(m,1.3,-.2,1.2,.65,PAL['water_l'],y=.032,seed=143,n=9)
 n=6 if lod else 9
 for i in range(n):
  z=-1.7+i*(3.4/(n-1)); x=.45*math.sin(i*1.15)
  m.blob(x,.13,z,r.uniform(.34,.46),.15,r.uniform(.28,.38),
         [PAL['stone'],PAL['cobble_l'],PAL['cobble']][i%3],n=7,rings=3,jitter=.16,seed=150+i)
  if not lod: m.blob(x+.15,.24,z-.08,.2,.05,.16,PAL['moss'],n=6,rings=2,seed=160+i)
 for x,z in ((-2.2,-1.1),(2.3,.9),(-2.4,1.0),(2.2,-1.2)):
  m.blob(x,.22,z,.5,.34,.42,PAL['rock'],n=7,rings=3,jitter=.2,seed=r.randint(1,999))
 patch(m,0,-2.35,1.15,.6,PAL['dirt'],seed=144); patch(m,0,2.35,1.15,.6,PAL['dirt'],seed=145)
 tufts(m,r,6 if lod else 14,(2.6,2.6),h=.55)
 return m
def ford_plank(lod=0):
 m=Mesh("path_ford_plank_crossing"); r=random.Random(161)
 patch(m,0,0,2.6,1.05,PAL['water'],y=.02,seed=161,n=12)
 patch(m,.9,.2,1.4,.7,PAL['water_l'],y=.032,seed=162,n=9)
 for i in range(7 if lod else 11):
  z=-1.8+i*(3.6/((7 if lod else 11)-1))
  m.box(r.uniform(-.04,.04),.3+ .05*math.cos(z*1.2),z,1.25,.09,.3,
        PAL['wood'] if i%2 else PAL['wood_d'],rot=r.uniform(-.04,.04))
 for x in (-.55,.55):
  for z in (-1.5,0,1.5): m.box(x,.14,z,.15,.32,.15,PAL['trunk'])
  for i in range(6):  # rope rail segments
   z=-1.65+i*.66; m.box(x,.78-.06*math.cos(z),z,.05,.05,.7,PAL['leaf2'])
  for z in (-1.8,1.8): m.box(x,.55,z,.12,.85,.12,PAL['trunk'])
 patch(m,0,-2.4,1.15,.6,PAL['dirt'],seed=163); patch(m,0,2.4,1.15,.6,PAL['dirt'],seed=164)
 tufts(m,r,6 if lod else 14,(2.6,2.6),h=.55)
 return m
def edge_stones(lod=0):
 m=Mesh("path_edge_stones_row"); r=random.Random(171)
 pts=[(.2*math.sin(z*.9),z) for z in (-2.2,-1.3,-.45,.45,1.3,2.2)]
 strip(m,pts,1.55,[PAL['dirt'],PAL['dirt_l']],seed=171)
 for i in range(8 if lod else 16):
  z=-2.1+i*(4.2/((8 if lod else 16)-1)); x=.2*math.sin(z*.9)
  for side in (-1,1):
   m.blob(x+side*.95,.13,z+r.uniform(-.08,.08),r.uniform(.16,.24),.14,r.uniform(.14,.2),
          PAL['stone'] if i%2 else PAL['cobble_d'],n=6,rings=3,jitter=.2,seed=r.randint(1,9999))
 tufts(m,r,5 if lod else 12,(1.6,2.2),h=.4)
 return m
def mud_puddle(lod=0):
 m=Mesh("path_mud_puddle_patch"); r=random.Random(181)
 pts=[(.18*math.sin(z),z) for z in (-2,-1.2,-.4,.4,1.2,2)]
 strip(m,pts,1.7,[PAL['mud'],PAL['dirt_d'],PAL['dirt']],seed=181)
 patch(m,-.25,-.5,.62,.45,PAL['water'],y=.05,seed=182,n=9)
 patch(m,.35,.85,.5,.38,PAL['water_l'],y=.05,seed=183,n=9)
 if not lod:
  for i in range(10):  # plank duckboards over mud
   m.box(r.uniform(-.3,.3),.09,-1.5+i*.33,.85,.06,.26,PAL['wood'] if i%2 else PAL['wood_d'],rot=r.uniform(-.06,.06))
 tufts(m,r,5 if lod else 12,(1.5,2.1),h=.45)
 return m
def ramp_bank(lod=0):
 m=Mesh("path_ramp_dirt_bank"); r=random.Random(191)
 # sloped dirt ramp rising to +z with retaining stones
 segs=5 if lod else 8
 for i in range(segs):
  z0=-2+i*(4/segs); z1=-2+(i+1)*(4/segs)
  y0=.04+i*(1.15/segs); y1=.04+(i+1)*(1.15/segs)
  w0=1.05-.04*i; w1=1.05-.04*(i+1)
  m.quad((-w0,y0,z0),(w0,y0,z0),(w1,y1,z1),(-w1,y1,z1),
         shade([PAL['dirt'],PAL['dirt_l'],PAL['sand']][i%3],.95+.05*(i%2)))
  for side in (-1,1):
   m.quad((side*w0,y0,z0),(side*(w0+.55),0,z0),(side*(w1+.55),0,z1),(side*w1,y1,z1),
          shade(PAL['grass'] if i%2 else PAL['moss'],.92))
   m.blob(side*(w0+.3),y0*.55,z0+.2,.2,.18,.2,PAL['rock'] if i%2 else PAL['rock_d'],
          n=6,rings=3,jitter=.2,seed=r.randint(1,9999))
 patch(m,0,2.45,1.15,.55,PAL['grass'],y=1.2,seed=192)
 tufts(m,r,5 if lod else 12,(1.7,2.0),h=.45)
 return m
BUILDERS=[dirt_straight,dirt_bend,cobble_straight,cobble_bend,cobble_junction,dirt_junction,
 forest_straight,grass_trail,trans_dirt_cobble,trans_grass_dirt,trans_forest_grass,
 steps_stone,steps_timber,ford_stones,ford_plank,edge_stones,mud_puddle,ramp_bank]
VIS=[b(0) for b in BUILDERS]; LOD=[b(1) for b in BUILDERS]
for v,l in zip(VIS,LOD): l.name=v.name+"_LOD1"
def col_mesh(v):
 mn,mx=v.bounds(); m=Mesh("COL_"+v.name)
 # walkable path pieces: thin footprint proxy; steps/ramp/ford keep height
 h=float(mx[1])
 if any(k in v.name for k in ("steps","ramp","ford","junction")):
  m.box(float((mn[0]+mx[0])/2),h/2,float((mn[2]+mx[2])/2),
        float(mx[0]-mn[0])*.85,h,float(mx[2]-mn[2])*.85,PAL['rock_d'])
 else:
  m.box(0,.06,0,float(mx[0]-mn[0])*.9,.12,float(mx[2]-mn[2])*.9,PAL['rock_d'])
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
 gltf={"asset":{"version":"2.0","generator":"m2_ch1path1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
# --- proof scene: cobble town edge -> dirt -> junction -> forest, ford + steps ---
def route_x(z): return 1.1*math.sin(z*.42)-.3
def build_ground():
 g=Mesh("ch1path_ground"); r=random.Random(7); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.5; v=-12.5
 while v<4.5:
  u=-11
  while u<11:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.55+cz*.8)*math.sin(cz*.6-cx*.35)
   base=shade(PAL['grass'],.9+.14*vv)
   if vv>.85: base=shade(PAL['grass_l'],.95)
   if vv<.14: base=shade(PAL['moss'],1.05)
   if cz<-2.2: base=shade(PAL['moss'],.88+.12*vv)  # forest floor back
   d=abs(cx-route_x(cz))
   if d<.8:
    if cz>1.6: base=shade(PAL['cobble_d'],.95+.08*((int(cx*2)*13+int(cz*2)*7)%4)/3)
    elif cz>-2.2: base=shade(PAL['dirt'],.95+.08*vv)
    else: base=shade(PAL['leaf2'],.95+.08*vv)
   elif d<1.1: base=shade(PAL['dirt_d'],1.0)
   if abs(cz+3.4)<.75 and cx>-8: base=shade(PAL['water'],.95+.08*vv)  # stream
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 # context trees/bushes baked into ground mesh (proof only, labelled in manifest)
 for x,z,s,sd in [(-6.5,-4.6,1.1,201),(-4.2,-5.0,1.,202),(3.8,-4.8,1.05,203),(6.2,-4.4,1.,204),
                  (-7.6,-1.8,.95,205),(7.8,-1.6,.95,206),(-6.8,1.6,.9,207),(7.0,2.0,.9,208)]:
  g.frustum(x,z,0,2.4*s,.24*s,.15*s,7,PAL['trunk'])
  g.blob(x+.15*s,3.3*s,z,1.45*s,.95*s,1.25*s,PAL['leafg'] if sd%2 else PAL['pine'],n=8,rings=4,seed=sd)
  g.blob(x-.8*s,2.8*s,z+.2,.9*s,.65*s,.8*s,PAL['leafg2'],n=7,rings=3,seed=sd+20)
 for x,z,sd in [(-3.4,-.6,231),(3.2,-1.2,232),(-4.6,2.6,233),(4.8,3.0,234),(-2.8,-4.4,235)]:
  g.blob(x,.45,z,.6,.42,.52,PAL['leafg'],n=7,rings=3,seed=sd)
 return g
GROUND=build_ground()
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
add("path_cobble_straight",route_x(3.2),3.2,.85,.12)
add("transition_dirt_cobble",route_x(1.3),1.3,.85,-.1)
add("path_dirt_bend",route_x(-.6)-.9,-.6,.8,1.15)
add("path_cobble_junction",3.6,.9,.8,.5)
add("path_dirt_junction",-3.9,.6,.8,-.4)
add("path_forest_straight",route_x(-2.2),-2.2,.85,.08)
add("path_ford_stones",route_x(-3.4),-3.4,.9,0)
add("path_ford_plank_crossing",5.2,-3.4,.8,.06)
add("path_steps_stone",-4.2,-2.7,.8,.35)
add("path_steps_timber",6.4,-.7,.8,-.5)
add("path_ramp_dirt_bank",-6.2,-.5,.8,.55)
add("path_edge_stones_row",4.6,2.9,.85,.3)
add("path_grass_trail",-4.9,3.2,.85,-.35)
add("transition_grass_dirt",6.3,1.5,.8,-.7)
add("transition_forest_grass",-2.9,-4.2,.8,.25)
add("path_mud_puddle_patch",2.3,-1.6,.8,.4)
add("path_cobble_bend",-6.5,2.4,.75,2.2)
add("path_dirt_straight",7.0,3.4,.8,-.45)
FLAT=set(by)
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
 tris=[]
 for name,x,z,sc,rot in (items if items is not None else P): draw(by[name],x,z,sc,rot,tris)
 for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
 if night:
  for x,z,rr0 in [(2.9+1.35*.95,.4+1.15*.95,30),(route_x(3.1),3.1,24)]:
   px,py,_=proj((x,1.7,z))
   for rr,a in [(rr0,16),(rr0*.6,26),(rr0*.28,46)]:
    dr.ellipse([px-rr,py-rr*.45,px+rr,py+rr*.45],fill=(255,176,92,a))
   dr.ellipse([px-3,py-3,px+3,py+3],fill=(255,224,170,255))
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
write_glb(GROUND,os.path.join(OUT,"ch1path_ground.glb"))
assert read_tris(os.path.join(OUT,"ch1path_ground.glb"))==len(GROUND.tris)
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,540),(190,198,184)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(VIS):
 mn,mx=m.bounds(); h=max(mx[1],.3); sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],.3),104/h)
 tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,.5)],ground=False,backdrop=False)
 x0,y0=(i%6)*192,(i//6)*180; sheet.paste(tile,(x0,y0))
 dr.text((x0+5,y0+160),f"{i+1} {m.name[:24]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={}
for s in stats:
 anchors[s["name"]]={"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
  "lod1":s["name"]+"_LOD1.glb","col":"COL_"+s["name"]+".glb",
  "anchors":{"entry":[0,0,-2.0],"exit":[0,round(s["size_m"][1],2),2.0],
   "junction_signpost_lantern":[1.35,1.86,1.15]} if s["name"]=="path_cobble_junction" else
   {"entry":[0,0,-2.0],"exit":[0,round(s["size_m"][1],2),2.0]},
  "y_sort":"base origin y=0","walkable":"path surface; COL proxy untested"}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
manifest=f"""# m2ch1path1 — Briarford path/terrain transition kit (Ch1) candidate

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5). Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

Python-authored GLBs (disclosed; no Marmor/Blender claimed), vertex colours flat, muted Cainos, metres +Y base y=0 facing -Z.

## Contents
- {len(VIS)} visual meshes, each with `_LOD1` + `COL_` GLB ({len(VIS)*3} GLBs) + `ch1path_ground.glb` organic proof ground (context trees/bushes baked in, proof only).
- Dirt straight/bend/junction, cobble straight/bend/junction (signpost+lantern), forest path (roots/mushrooms), grass trail, transitions dirt↔cobble / grass↔dirt / forest↔grass, stone steps, timber steps+rail, ford stepping stones, ford plank+rope crossing, edge-stone row, mud/puddle+duckboards, dirt ramp bank with retaining stones.
- `anchors.json` (footprint/height/LOD/COL, entry/exit + junction lantern anchors), `stats.json`, `scene_placements.json` ({len(P)} placements), script `m2_ch1path1.py`.
- Proof: cobble town edge → dirt → junctions → forest floor → stream ford, steps/ramp banks, day+night 480x270; preview sheet of all {len(VIS)} visuals.

## Verified
- All {len(VIS)*3+1} GLBs written and re-parsed (tri counts match).
- Day+night 480x270 proof + preview rendered from the same meshes/placements.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; path ribbons faceted, edges jittered but formulaic.
- LOD1 is detail-omission/reduced counts, COL is thin footprint/box proxy — both untested in engine; walkable height/step logic NOT RUN.
- Water is opaque flat patches, no flow/transparency; painter-sort proof, composite glow, night grade only.
- Signpost boards blank (no text); scale vs Elyra/house and beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
shutil.copyfile(os.path.join(WS,"m2_ch1path1.py"),os.path.join(OUT,"m2_ch1path1.py"))
zpath=os.path.join(OUT,"m2ch1path1.zip")
with zipfile.ZipFile(zpath,"w",zipfile.ZIP_DEFLATED) as z:
 for fn in sorted(os.listdir(OUT)):
  if fn!="m2ch1path1.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zpath) as z: assert z.testzip() is None; n=len(z.namelist())
print("placements",len(P),"visuals",len(VIS),"zip entries",n,"zip bytes",os.path.getsize(zpath))
