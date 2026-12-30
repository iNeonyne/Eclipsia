#!/usr/bin/env python3
"""M2 briarbridge2 candidate: Briarford bridge/ford integration (scaffold adapted
from m2_briarfordgate2.py, disclosed), Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 15 new bridge meshes (arched timber bridge,
stone abutments/pier, ford stones, lamps, sign, fences, cottage backdrop,
reeds, bank rocks, waterwheel glimpse, crates, cart, willow, lamp pair).
Organic riverbanks + dirt path both sides, no checker/slab, open foreground.
Python GLBs vertex colours flat, metres +Y base y=0 facing -Z.
No raw/spend/publish/push/integration."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2briarbridge2"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#5E4632"),trunk_d=C("#4A3728"),leaf1=C("#5A6C34"),leaf3=C("#485C30"),
 leaf4=C("#76824A"),moss=C("#67763E"),moss_d=C("#526233"),willow=C("#7A8A4E"),
 stone1=C("#94907F"),stone2=C("#7E7A6C"),stone3=C("#A39E8C"),stone_d=C("#666257"),
 iron=C("#3E4248"),iron_l=C("#565C63"),roof=C("#B08D72"),roof_d=C("#86664F"),
 door=C("#4E3B2E"),gold=C("#C2A45E"),lantern=C("#EBC98C"),cream=C("#E2D6B4"),
 rose=C("#A87A7E"),lilac=C("#9787A8"),dirt=C("#71604A"),dry=C("#8F8A54"),
 ground=C("#7C8742"),ground_d=C("#68763A"),ground_l=C("#8E9A52"),path=C("#B3A888"),
 water=C("#5E7E7A"),water_d=C("#4A6A68"),water_l=C("#87A8A0"),sand=C("#A99B7C"),
 reed=C("#6E7C44"),cattail=C("#6B4E34"),banner=C("#7A4A52"),canvas_d=C("#968C6E"))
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
  a=(cx-sx/2,cy-sy/2,cz-sz/2); b=(cx+sx/2,cy-sy/2,cz-sz/2)
  c=(cx+sx/2,cy-sy/2,cz+sz/2); d=(cx-sx/2,cy-sy/2,cz+sz/2)
  e=(cx-sx/2,cy+sy/2,cz); f=(cx+sx/2,cy+sy/2,cz)
  s.quad(a,b,f,e,shade(col,.95)); s.quad(c,d,e,f,shade(col,1.05))
  s.tri(d,a,e,shade(col,.88)); s.tri(b,c,f,shade(col,.9)); s.quad(b,a,d,c,shade(col,.7))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
def mossy(m,x,y,z,r,seed): m.blob(x,y,z,r,r*.38,r*.8,PAL['moss'],n=6,rings=2,seed=seed)
def shingle_gable(m,cx,cy,cz,sx,sy,sz):
 m.prism_x(cx,cy,cz,sx,sy,sz,PAL['roof'])
 for k in range(4):
  y=cy-sy/2+.16+k*sy*.24; zz=sz/2-.12-k*sz*.21
  for s in (-1,1): m.box(cx,y,cz+s*zz,sx+.06,.12,.32,PAL['roof_d'] if k%2 else PAL['roof'])
 m.box(cx,cy+sy/2+.03,cz,sx+.08,.15,.32,PAL['roof_d'])
def lantern(m,x,y,z,sc=1.):
 m.box(x,y,z,.21*sc,.29*sc,.21*sc,PAL['lantern'])
 m.frustum(x,z,y+.15*sc,y+.32*sc,.18*sc,.03,6,PAL['roof_d'])
 m.box(x,y+.36*sc,z,.04,.14*sc,.04,PAL['iron'])

def bridge_deck():
 # arched timber bridge along Z: deck y .55 ends -> 1.25 crown, width 2.2
 m=Mesh("bb_bridge_deck_a"); N=13
 def deck_y(z): return .55+.7*(1-(z/2.6)**2)
 for i in range(N):
  z=-2.6+5.2*(i+.5)/N; y=deck_y(z); slope=-1.4*z/6.76
  for px in (-.82,-.28,.28,.82):  # plank strips across width, gaps read
   m.box(px,y,z,.5,.13,5.2/N+.03,PAL['trunk'] if (i+int(px*10))%2 else PAL['trunk_d'],tilt=0)
  for sx in (-1.08,1.08):  # side beams following arc
   m.box(sx,y-.22,z,.2,.34,5.2/N+.06,PAL['trunk_d'])
 for z in (-2.2,-1.1,0,1.1,2.2):  # cross braces under deck
  m.box(0,deck_y(z)-.42,z,2.3,.16,.18,PAL['trunk_d'])
 for sx in (-1.02,1.02):  # rails: posts + two rails segmented along arc
  for i in range(8):
   z=-2.45+i*.7; y=deck_y(z)
   m.box(sx,y+.48,z,.11,.96,.11,PAL['trunk_d'])
   m.octa(sx,y+1.0,z,.06,PAL['gold'])
  for i in range(7):
   z0=-2.45+i*.7; z1=z0+.7; zm=(z0+z1)/2
   for h in (.92,.55):
    ym=(deck_y(z0)+deck_y(z1))/2+h
    m.box(sx,ym,zm,.09,.1,.78,PAL['trunk'],tilt=0)
 for z in (-2.75,2.75):  # approach ramps
  m.box(0,.34,z,2.3,.14,.9,PAL['trunk_d'])
  for px in (-.7,0,.7): m.box(px,.44,z,.55,.08,.85,PAL['trunk'])
 lantern(m,-1.25,deck_y(0)+.75,0,.95); lantern(m,1.25,deck_y(0)+.75,0,.95)
 m.box(0,deck_y(0)+.28,-1.16,.7,.42,.05,PAL['banner']); m.octa(0,deck_y(0)+.3,-1.2,.11,PAL['gold'],ry=.15)
 mossy(m,-1.15,.62,-2.3,.2,2001); mossy(m,1.12,.6,2.35,.18,2002)
 return m
def abutment():
 m=Mesh("bb_abutment_b")
 for i,(w,h,d) in enumerate([(3.1,.5,1.5),(2.8,1.0,1.25),(2.5,1.45,1.0)]):
  m.box(0,h/2,0,w,h,d,PAL['stone1'] if i%2==0 else PAL['stone2'])
 for x in (-1.1,-.4,.35,1.05):
  m.box(x,.78,-.56,.44,.34,.07,PAL['stone3']); m.box(x+.2,1.22,-.46,.4,.3,.07,PAL['stone2'])
 m.box(0,1.52,0,2.65,.16,1.1,PAL['stone3'])
 for sx in (-1.32,1.32): m.box(sx,.85,0,.34,1.7,1.2,PAL['stone2']); m.box(sx,1.78,0,.46,.18,1.32,PAL['stone3'])
 lantern(m,-1.32,2.15,-.35,.9); lantern(m,1.32,2.15,-.35,.9)
 mossy(m,-1.15,.3,-.62,.26,2011); mossy(m,1.0,.26,.55,.22,2012)
 return m
def ford_stones():
 m=Mesh("bb_ford_stones_c"); r=random.Random(2020)
 for i in range(9):
  z=-2.5+i*.62; x=.45*math.sin(i*1.15)+r.uniform(-.12,.12); s=r.uniform(.34,.52)
  m.blob(x,.16+ .05*math.sin(i*2.1),z,s,s*.42,s*.85,PAL['stone1'] if i%2 else PAL['stone2'],n=8,rings=3,seed=2020+i)
  m.blob(x+.08,.3,z,s*.55,s*.16,s*.45,PAL['stone3'],n=7,rings=2,seed=2040+i)
 for x,z,s in [(-.85,-1.5,.3),(.95,-.4,.26),(-.9,.9,.32),(.85,1.9,.28)]:
  m.blob(x,.1,z,s,s*.45,s*.8,PAL['stone2'],n=7,rings=3,seed=int(2060+x*10+z))
 mossy(m,-.5,.22,-2.2,.18,2071); mossy(m,.55,.2,2.3,.16,2072)
 return m
def pier():
 m=Mesh("bb_pier_d")
 m.frustum(0,0,-.1,.75,.95,.78,8,PAL['stone2'],phase=math.pi/8)
 m.frustum(0,0,.7,1.25,.8,.68,8,PAL['stone1'],phase=math.pi/8)
 m.box(0,1.32,0,1.7,.18,1.15,PAL['stone3'])
 for a in (0,1.57,3.14,4.71):
  m.box(math.cos(a)*.72,.95,math.sin(a)*.72,.34,.3,.08,PAL['stone3'],rot=-a)
 mossy(m,-.55,.55,-.5,.22,2081); mossy(m,.6,.45,.45,.2,2082)
 return m
def lamp_post():
 m=Mesh("bb_lamp_post_e")
 m.box(0,.14,0,.55,.28,.55,PAL['stone2']); m.frustum(0,0,.24,2.7,.07,.05,7,PAL['trunk_d'])
 m.box(0,2.78,0,.5,.09,.09,PAL['trunk_d']); lantern(m,0,2.38,-.16,1.05)
 m.box(0,1.55,-.09,.34,.66,.04,PAL['banner']); m.octa(0,1.66,-.13,.09,PAL['gold'],ry=.12)
 mossy(m,.26,.2,.22,.16,2091)
 return m
def signpost():
 m=Mesh("bb_signpost_f")
 m.blob(0,.14,0,.42,.16,.38,PAL['stone2'],n=8,rings=3,seed=2101)
 m.frustum(0,0,.1,2.35,.075,.055,7,PAL['trunk_d']); m.octa(0,2.46,0,.07,PAL['gold'],ry=.1)
 for y,rot,ln,col in [(2.05,.3,1.15,PAL['trunk']),(1.68,-2.8,1.05,PAL['trunk_d']),(1.32,1.0,.95,PAL['trunk'])]:
  dx,dz=math.cos(rot),math.sin(rot)
  m.box(dx*ln/2,y,dz*ln/2,ln,.24,.06,col,rot=-rot)
  for k in range(3): m.box(dx*(.3+k*.28),y,dz*(.3+k*.28)-.045,.16,.045,.03,PAL['cream'],rot=-rot)
 lantern(m,-.42,1.95,-.15,.9); mossy(m,.35,.18,.3,.17,2102)
 return m
def fence_run():
 m=Mesh("bb_fence_run_g")
 for i in range(7):
  x=-1.8+i*.6; m.box(x,.55,0,.13,1.1,.13,PAL['trunk_d'],rot=(i%3-1)*.04)
  m.frustum(x,0,1.08,1.28,.1,.02,4,PAL['trunk'],phase=math.pi/4)
 for y in (.42,.82): m.box(0,y,-.08,3.9,.13,.07,PAL['trunk'],tilt=.02)
 for x in (-1.2,.3,1.5): m.blob(x,.18,-.3,.3,.16,.24,PAL['leaf4'],n=7,rings=3,seed=2110+int(x*10))
 lantern(m,1.95,1.35,-.15,.85); mossy(m,-1.7,.2,.3,.2,2115)
 return m
def cottage():
 m=Mesh("bb_cottage_h")
 m.box(0,.24,0,3.7,.48,2.9,PAL['stone2']); m.box(0,1.42,0,3.45,1.95,2.65,PAL['cream'])
 for x in (-1.62,-.82,0,.82,1.62): m.box(x,1.42,-1.35,.14,1.95,.07,PAL['trunk'])
 m.box(0,2.32,-1.35,3.5,.15,.07,PAL['trunk']); m.box(0,.58,-1.35,3.5,.15,.07,PAL['trunk'])
 for x in (-1.2,1.2):
  m.box(x,1.62,-1.38,.52,.66,.06,PAL['lantern']); m.box(x,1.62,-1.42,.05,.66,.04,PAL['trunk_d'])
  m.box(x,1.24,-1.42,.62,.09,.12,PAL['trunk'])
  for dx in (-.42,.42): m.blob(x+dx,1.18,-1.45,.13,.11,.1,PAL['rose'],n=7,rings=3,seed=2120+int(x*10+dx*10))
 m.box(0,1.15,-1.38,.86,1.75,.1,PAL['door']); m.octa(.29,1.15,-1.45,.05,PAL['gold'])
 m.box(0,.1,-1.72,1.3,.2,.58,PAL['stone3']); lantern(m,-.68,1.95,-1.45,.9)
 shingle_gable(m,0,3.12,0,4.05,1.45,3.25)
 m.box(1.25,3.75,.4,.48,1.05,.48,PAL['stone2']); m.box(1.25,4.34,.4,.62,.15,.62,PAL['stone_d'])
 m.blob(1.25,4.62,.4,.2,.24,.2,PAL['cream'],n=7,rings=3,seed=2125)
 for x in (-1.85,1.85): m.frustum(x,-1.15,0,.72,.3,.26,9,PAL['trunk'])
 mossy(m,-1.75,.32,1.25,.28,2126)
 return m
def reed_clump():
 m=Mesh("bb_reed_clump_i"); r=random.Random(2130)
 for i in range(16):
  x=r.uniform(-.55,.55); z=r.uniform(-.4,.4); h=r.uniform(.9,1.55)
  m.blade(x,z,h,.035,PAL['reed'],lean=r.uniform(.05,.3),ang=r.uniform(0,6.28))
  if i%4==0:
   m.frustum(x+.08,z,h*.62,h*.88,.045,.04,6,PAL['cattail'])
 m.blob(0,.08,0,.62,.12,.45,PAL['moss_d'],n=7,rings=2,seed=2131)
 return m
def bank_rocks():
 m=Mesh("bb_bank_rocks_j")
 for x,z,s,seed in [(-1.0,0,.55,2141),(-.25,.35,.42,2142),(.55,-.2,.5,2143),(1.15,.3,.38,2144),(.1,-.55,.3,2145)]:
  m.blob(x,s*.5,z,s,s*.62,s*.82,PAL['stone1'] if seed%2 else PAL['stone2'],n=8,rings=3,seed=seed)
  mossy(m,x,s*.95,z,s*.45,seed+20)
 return m
def waterwheel():
 m=Mesh("bb_waterwheel_k")
 for sx in (-.32,.32):
  for i in range(12):
   a=i/12*6.283; m.box(sx,1.35+math.sin(a)*1.05,math.cos(a)*1.05,.1,.34,.22,PAL['trunk_d'],rot=0,tilt=math.cos(a)*.4)
 for i in range(8):
  a=i/8*6.283+.2
  m.box(0,1.35+math.sin(a)*1.02,math.cos(a)*1.02,.72,.3,.14,PAL['trunk'],tilt=math.cos(a)*.4)
 m.frustum(0,0,1.2,1.5,.2,.2,8,PAL['trunk_d'])
 for sx in (-.55,.55):
  m.box(sx,.75,.75,.14,1.7,.14,PAL['trunk_d'],tilt=.35); m.box(sx,.75,-.75,.14,1.7,.14,PAL['trunk_d'],tilt=-.35)
 m.box(0,2.62,0,1.15,.14,1.5,PAL['trunk_d'])
 lantern(m,-.7,2.2,-.6,.85); mossy(m,.5,.25,.8,.22,2151)
 return m
def crates():
 m=Mesh("bb_crates_l")
 for x,y,z,rot in [(-.7,.38,0,.12),(-.62,1.08,.05,-.14),(.32,.34,.3,.42)]:
  s=.76 if y<1 else .62; m.box(x,y,z,s,s,s,PAL['trunk'] if y<1 else PAL['trunk_d'],rot=rot)
  m.box(x,y,z-.4,s*.9,.13,.05,PAL['trunk_d'],rot=rot)
 for x,z in [(.85,-.45),(1.25,.08)]:
  m.frustum(x,z,0,.8,.33,.28,10,PAL['trunk_d']); m.frustum(x,z,.16,.27,.345,.34,10,PAL['iron'])
 lantern(m,-.62,1.62,-.25,.85)
 return m
def cart():
 m=Mesh("bb_cart_m")
 m.box(0,.82,0,1.55,.16,2.25,PAL['trunk'])
 for sx in (-.78,.78):
  m.box(sx,1.08,0,.1,.55,2.25,PAL['trunk_d'])
  m.frustum(sx*1.08,.25,.08,1.0,.46,.46,12,PAL['trunk_d']); m.octa(sx*1.14,.54,.25,.11,PAL['iron'])
 for z in (-1.12,1.12): m.box(0,1.08,z,1.55,.55,.1,PAL['trunk_d'])
 for sx in (-.45,.45): m.box(sx,.62,-1.65,.09,.09,1.15,PAL['trunk_d'],tilt=.18)
 m.blob(-.35,1.28,-.45,.48,.3,.55,PAL['dry'],n=8,rings=3,seed=2161)
 m.blob(.38,1.24,.35,.42,.28,.48,PAL['cream'],n=8,rings=3,seed=2162)
 lantern(m,-.85,1.55,-1.05,.85)
 return m
def willow():
 m=Mesh("bb_willow_n")
 m.frustum(0,0,0,2.0,.34,.2,8,PAL['trunk'],leanx=.35)
 m.frustum(.1,0,1.2,2.5,.16,.09,7,PAL['trunk_d'],leanx=.7)
 m.blob(.55,3.15,0,1.55,.95,1.35,PAL['willow'],n=9,rings=4,seed=2171)
 m.blob(-.35,2.85,.4,1.0,.75,.9,PAL['leaf4'],n=8,rings=3,seed=2172)
 r=random.Random(2173)
 for i in range(18):  # drooping strands
  a=r.uniform(0,6.28); rad=r.uniform(.8,1.45)
  x=.55+math.cos(a)*rad; z=math.sin(a)*rad*.85
  m.blade(x,z,r.uniform(1.2,1.9),.09,PAL['willow'] if i%2 else PAL['leaf4'],lean=.12,ang=a,y0=1.15)
 mossy(m,-.4,.25,.5,.3,2174)
 return m
def lamp_pair():
 m=Mesh("bb_lamp_pair_o")
 for sx in (-1.55,1.55):
  m.box(sx,.12,0,.52,.24,.52,PAL['stone2']); m.frustum(sx,0,.2,2.65,.07,.05,7,PAL['trunk_d'])
  m.box(sx,2.72,0,.55,.09,.09,PAL['trunk_d']); lantern(m,sx,2.32,-.18,1.05)
 for i in range(11):
  t=i/10; x=-1.55+3.1*t; y=2.68-.42*math.sin(math.pi*t)
  m.octa(x,y,0,.045,PAL['iron_l'],ry=.045)
  if i<10:
   xm=x+.155; ym=2.68-.42*math.sin(math.pi*(t+.05))
   m.tri((xm-.13,ym,0),(xm+.13,ym,0),(xm,ym-.34,0),[PAL['banner'],PAL['cream'],PAL['gold'],PAL['lilac']][i%4])
   m.tri((xm+.13,ym,0),(xm-.13,ym,0),(xm,ym-.34,0),PAL['trunk_d'])
 mossy(m,-1.3,.2,.3,.18,2181); mossy(m,1.75,.18,-.25,.16,2182)
 return m

NEW=[bridge_deck(),abutment(),ford_stones(),pier(),lamp_post(),signpost(),fence_run(),
     cottage(),reed_clump(),bank_rocks(),waterwheel(),crates(),cart(),willow(),lamp_pair()]

def _mesh_arrays(mesh):
 pos=[];nor=[];col=[];idx=[]
 for a,b,c,cl in mesh.tris:
  n=np.cross(b-a,c-a); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.]); base=len(pos)//3
  for v in (a,b,c): pos+=list(map(float,v)); nor+=list(map(float,n)); col+=[*cl,1.]
  idx+=[base,base+1,base+2]
 return (np.array(pos,np.float32),np.array(nor,np.float32),np.array(col,np.float32),np.array(idx,np.uint32))
def write_glb(mesh,path):
 lod=Mesh(mesh.name+"_LOD1"); lod.tris=[t for i,t in enumerate(mesh.tris) if i%2==0]
 mn,mx=mesh.bounds(); colm=Mesh("COL_"+mesh.name)
 colm.box(float((mn[0]+mx[0])/2),float((mn[1]+mx[1])/2),float((mn[2]+mx[2])/2),
          float(max(mx[0]-mn[0],.05)),float(max(mx[1]-mn[1],.05)),float(max(mx[2]-mn[2],.05)),(0.2,0.8,0.4))
 parts=[(mesh.name,mesh,0),(mesh.name+"_LOD1",lod,0),("COL_"+mesh.name,colm,1)]
 blobs=[];views=[];accessors=[];meshes=[];off=0
 for label,mm,mat in parts:
  arrs=_mesh_arrays(mm); base_acc=len(accessors)
  for arr,typ,comp in [(arrs[0],"VEC3",5126),(arrs[1],"VEC3",5126),(arrs[2],"VEC4",5126),(arrs[3],"SCALAR",5125)]:
   bl=arr.tobytes(); views.append({"buffer":0,"byteOffset":off,"byteLength":len(bl)}); blobs.append(bl)
   off+=len(bl); off+=(-off)%4
   a={"bufferView":len(views)-1,"componentType":comp,"count":len(arr)//(3 if typ=="VEC3" else 4 if typ=="VEC4" else 1),"type":typ}
   if typ=="VEC3" and comp==5126 and len(accessors)==base_acc:
    p3=arr.reshape(-1,3); a["min"]=p3.min(0).tolist(); a["max"]=p3.max(0).tolist()
   accessors.append(a)
  meshes.append({"name":label,"primitives":[{"attributes":{"POSITION":base_acc,"NORMAL":base_acc+1,"COLOR_0":base_acc+2},"indices":base_acc+3,"material":mat,"mode":4}]})
 binbuf=b""
 for bl in blobs: binbuf+=bl; binbuf+=b"\x00"*((-len(binbuf))%4)
 nodes=[{"mesh":i,"name":parts[i][0]} for i in range(3)]
 nodes.append({"name":"anchor_base","translation":[0,0,0]})
 nodes.append({"name":"anchor_top","translation":[0,float(mx[1]),0]})
 gltf={"asset":{"version":"2.0","generator":"m2_briarbridge2.py (Python, candidate)"},"scene":0,
  "scenes":[{"nodes":list(range(len(nodes)))}],"nodes":nodes,"meshes":meshes,
  "materials":[{"name":"vertex_colour_muted","pbrMetallicRoughness":{"baseColorFactor":[1,1,1,1],"metallicFactor":0,"roughnessFactor":.95},"doubleSided":True},
   {"name":"COL_proxy","pbrMetallicRoughness":{"baseColorFactor":[0.2,0.8,0.4,0.35],"metallicFactor":0,"roughnessFactor":1},"alphaMode":"BLEND","doubleSided":True}],
  "accessors":accessors,"bufferViews":views,"buffers":[{"byteLength":len(binbuf)}]}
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
def path_x(z): return .55*math.sin(z*.38)
def river_z(x): return .55*math.sin(x*.33+0.6)  # river centreline wanders in z
def build_ground():
 g=Mesh("ground"); r=random.Random(31); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.5; v=-19
 while v<10:
  u=-17
  while u<17:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.5+cz*.75)*math.sin(cz*.55-cx*.4)
   base=shade(PAL['ground'],.96+.07*vv)
   if vv>.92: base=shade(PAL['ground_l'],.99)
   if vv<.08: base=shade(PAL['ground_d'],1.0)
   rd=abs(cz-river_z(cx))  # distance to river centre
   if rd<1.55:  # water with flow streaks, no checker
    streak=.5+.5*math.sin(cx*1.7+cz*4.2+math.sin(cx*.8)*2.0)
    base=shade(PAL['water_l'] if streak>.86 else (PAL['water_d'] if streak<.25 else PAL['water']),.97+.05*vv)
   elif rd<2.05:  # sandy/muddy bank
    base=shade(PAL['sand'] if vv>.35 else PAL['dirt'],.95+.07*vv)
   d=abs(cx-path_x(cz)); pw=.9+.2*math.sin(cz*1.3+1.1)
   if d<pw and rd>=1.55:  # organic dirt path both banks, scattered stones
    h=(int(cx*3.7+cz*1.3)*31+int(cz*2.9-cx)*17)%7
    base=shade([PAL['dirt'],PAL['path'],PAL['dirt'],PAL['canvas_d'],PAL['dirt'],PAL['stone2'],PAL['path']][h],.94+.08*vv)
   elif d<pw+.4 and rd>=1.9: base=shade(PAL['dirt'] if vv>.4 else PAL['ground_d'],1.0)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
# bridge crossing river at origin, abutments both banks, pier centre
add("bb_bridge_deck_a",path_x(0),0,1.,0)
add("bb_abutment_b",path_x(-3.1),-3.15,.95,0)
add("bb_abutment_b",path_x(3.1),3.15,.95,3.14159)
add("bb_pier_d",path_x(0),0,.9,0)
add("bb_ford_stones_c",3.6,.1,1.,.12)          # ford crossing right of bridge
add("bb_waterwheel_k",-4.6,-1.9,.95,.5)        # mill glimpse left bank
add("bb_willow_n",-3.4,2.6,1.,.4); add("bb_willow_n",5.2,-2.9,.9,2.2)
add("bb_cottage_h",-4.6,-5.4,.95,3.05); add("bb_cottage_h",4.7,-5.5,.9,3.25)
add("bb_cottage_h",.3,-6.0,.75,3.14)
add("bb_lamp_pair_o",path_x(-4.6),-4.6,.95,3.14)
add("bb_lamp_post_e",path_x(4.4)-1.7,4.4,1.,0); add("bb_lamp_post_e",path_x(-4.4)+1.7,-4.4,1.,3.14)
add("bb_signpost_f",path_x(3.9)+1.8,3.9,1.,0)
add("bb_fence_run_g",path_x(4.8)-3.1,4.8,.85,1.35); add("bb_fence_run_g",path_x(4.8)+3.1,4.8,.85,1.8)
add("bb_fence_run_g",path_x(-4.9)-3.0,-4.9,.85,1.5); add("bb_fence_run_g",path_x(-4.9)+3.0,-4.9,.85,1.65)
add("bb_cart_m",5.9,3.6,.9,2.7); add("bb_crates_l",-3.9,4.2,1.,-.4); add("bb_crates_l",3.4,-4.3,.9,.8)
for x,z,sc in [(-2.6,1.9,1.2),(-1.8,-2.0,1.1),(2.2,2.1,1.15),(6.3,1.6,1.2),(-6.2,-1.4,1.15),(1.9,-2.2,1.0),(-3.1,-2.3,.95),(5.6,2.4,1.0)]:
 add("bb_reed_clump_i",x,z,sc,abs(x))
for x,z,rot in [(-2.2,2.5,.4),(2.7,-2.6,1.2),(-5.6,1.8,2.0),(6.6,-2.0,.8),(1.6,2.7,1.6)]:
 add("bb_bank_rocks_j",x,z,.95,rot)
for n,x,z,sc,rot in [("env_tree_pine_b",-8.3,-3.6,1.15,.4),("env_tree_oak_a",-6.4,-4.3,1.,.3),
 ("env_tree_pine_b",6.6,-4.2,1.2,1.),("env_tree_round_d",8.5,-3.4,.95,2.1),
 ("env_tree_pine_b",-8.8,2.8,1.05,.8),("env_tree_oak_a",8.9,3.0,.9,.9),
 ("env_tree_pine_b",-7.4,5.2,1.05,2.4),("env_tree_pine_b",7.8,5.4,1.05,.6),
 ("env_tree_pine_b",-5.8,-6.4,1.05,.3),("env_tree_pine_b",3.8,-6.4,1.05,.7),
 ("env_bush_wide_c",-6.6,3.4,1.1,.9),("env_bush_a",6.8,4.6,1.1,2.2),
 ("env_fern_clump",-2.9,3.3,1.2,.7),("env_fern_clump",2.6,-3.5,1.2,1.9),
 ("env_mushroom_cluster",-6.0,-3.2,1.2,0),("env_rock_tall_b",6.1,-3.4,1.1,1.),
 ("env_stump",-6.5,4.4,1.,.5),("env_fallen_log",6.3,-4.8,1.,.5),
 ("env_bush_berry_b",-7.9,-1.8,1.1,1.4),("env_bush_berry_b",8.1,1.2,1.1,.4),
 ("env_leaf_litter",-3.2,-4.2,1.3,.6),("env_ground_moss",3.1,4.9,1.15,1.2),
 ("env_ground_drygrass",-5.5,-4.6,1.2,.8),("env_ground_dirt",5.3,5.2,1.1,1.3)]:
 add(n,x,z,sc,rot)
for z,side in [(-5.6,-1),(-4.0,1),(4.1,-1),(5.7,1)]:
 x=path_x(z)+side*1.6
 add("env_grass_dense_c" if side<0 else "env_grass_a",x,z,1.35,abs(z))
 add("env_path_stones",path_x(z),z,.85,0)
for n,x,z in [("env_flower_cream_a",-2.0,4.3),("env_flower_gold_c",2.1,-4.1),
 ("env_flower_rose_b",-2.3,-4.5),("env_flower_cream_a",2.4,5.9)]:
 add(n,x,z,1.4,abs(x)*2)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles"}
LANTERNS=[(path_x(0)-1.25,0,2.0),(path_x(0)+1.25,0,2.0),
 (path_x(-4.6)-1.47,-4.6,2.2),(path_x(-4.6)+1.47,-4.6,2.2),
 (path_x(4.4)-1.7,4.4,2.38),(path_x(-4.4)+1.7,-4.4,2.38),
 (path_x(-3.1)-1.25,-3.5,2.05),(path_x(3.1)+1.25,3.5,2.05)]
def render(W=480,H=270,night=False,scale=19.0,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(26,36,52) if night else (150,172,164)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.80-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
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
  if night:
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
  origin="reused envkit2 verbatim" if m in REUSED else "new briarbridge2"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render(scale=25.0).save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True,scale=25.0).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,1440),(186,194,180)); dr=ImageDraw.Draw(sheet)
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
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","abutment","pier","lamp","signpost","fence","cottage","waterwheel","crates","cart","willow")) or s["name"] in ("env_stump","env_fallen_log") else ("deck_walkable" if "bridge_deck" in s["name"] else ("stepping" if "ford" in s["name"] else "none_walkthrough")),
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .72),3),"height_m":s["size_m"][1]},
 "anchors":{"deck_crown":[0,1.25,0],"deck_end_n":[0,.55,-2.6],"deck_end_s":[0,.55,2.6],"lantern_l":[-1.25,2.0,0],"lantern_r":[1.25,2.0,0]} if s["name"]=="bb_bridge_deck_a" else
  ({"lantern_l":[-1.55,2.32,-.18],"lantern_r":[1.55,2.32,-.18]} if s["name"]=="bb_lamp_pair_o" else
  ({"lantern":[0,2.38,-.16]} if s["name"]=="bb_lamp_post_e" else {})),
 "lod1":"halve blob rings/segments; drop moss/reeds half; plank strips merge; shingle rows -> 2 bands",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":round(sc,3),"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"total tris",sum(s['tris'] for s in stats))
shutil.copyfile(os.path.join(WS,"m2_briarbridge2.py"),os.path.join(OUT,"m2_briarbridge2.py"))
new_tris=sum(len(m.tris) for m in NEW)
manifest=f"""# m2briarbridge2 — Briarford bridge/ford integration (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_briarfordgate2.py, not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each NEW GLB: visual + `_LOD1` (detail-omission) + `COL_` box proxy + anchor nodes.

## Contents
- {len(NEW)} new GLBs, {new_tris:,} tris: arched timber bridge (plank deck, arc side beams,
  post+double rails, cross braces, approach ramps, crown lanterns/banner), stone abutments
  both banks, centre pier, ford stepping stones, lamp posts + bunting lamp pair, signpost,
  fence runs, cottage houses (backdrop beyond far bank), reed/cattail clumps, bank rocks,
  waterwheel glimpse, crates/barrels, cart, willows with drooping strands.
- {len(REUSED)} reused envkit2 GLBs verbatim (trees/bushes/grass/flowers/rocks/ground patches),
  labelled in stats.json; reused GLBs keep their original single-mesh form (no LOD1/COL added).
- Wandering river band with flow-streak water, sandy/muddy banks, organic dirt path both
  sides with irregular width + scattered stones — no checker/slab. Foreground open: fences/
  sign/lamps at path sides, no blank house backs blocking view; cottages backdrop only.
- anchors.json / stats.json / scene_placements.json ({len(P)} placements).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene 480x270), preview_sheet.png.
  Source m2_briarbridge2.py beside meshes and in pack.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 7 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; planks/shingles stepped boxes.
- Water is flat opaque ground colour with painted streaks — no flow/reflection/transparency.
- Painter-sort software proof, composite shadows/glow, night grade + lantern glow, not engine light.
- COL single box per new prop (deck COL blocks walkway as one box — needs walkable split),
  LOD1 detail-omission subset; collision/Y-sort/LOD switching/stepping logic untested.
- Bridge rails segmented straight runs, slight arc faceting; signpost boards blank (no text);
  waterwheel static baked pose, no rotation claim; willow strands are blades, not alpha cards.
- Reused envkit2 fails carry over; scale vs Elyra, beside-real Robert-K, in-engine, device NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2briarbridge2.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
 for fn in sorted(os.listdir(OUT)):
  if fn!="m2briarbridge2.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zp) as z:
 print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn in sorted(os.listdir(OUT)):
 if fn.endswith(".glb"):
  d=open(os.path.join(OUT,fn),"rb").read(); assert d[:4]==b"glTF",fn
  n=struct.unpack("<I",d[12:16])[0]; j=json.loads(d[20:20+n])
print("all GLBs re-parsed ok")
print("DONE briarbridge2")
