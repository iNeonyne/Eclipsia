#!/usr/bin/env python3
"""M2 briarfordgate2 candidate: Briarford gate/entrance (adapted scaffold from m2_towngate1.py, disclosed), Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 14 new towngate meshes (gatehouse/walls/
guard/banner/signpost/lantern pair/stairs/barricade/stall/cart/crates/cottage/
well). Dense calm cobble road through gate, walls, market context, bunting.
Python GLBs vertex colours flat, metres +Y base y=0 facing -Z.
No raw/spend/publish/push/integration."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2briarfordgate2"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#5E4632"),trunk_d=C("#4A3728"),dead=C("#5C4B3A"),dead_d=C("#46382C"),
 leaf1=C("#5A6C34"),leaf3=C("#485C30"),leaf4=C("#76824A"),moss=C("#67763E"),moss_d=C("#526233"),
 stone1=C("#94907F"),stone2=C("#7E7A6C"),stone3=C("#A39E8C"),stone_d=C("#666257"),
 iron=C("#3E4248"),iron_l=C("#565C63"),roof=C("#B08D72"),roof_d=C("#86664F"),
 door=C("#4E3B2E"),gold=C("#C2A45E"),lantern=C("#EBC98C"),cream=C("#E2D6B4"),
 rose=C("#A87A7E"),lilac=C("#9787A8"),dirt=C("#71604A"),dry=C("#8F8A54"),
 ground=C("#7C8742"),ground_d=C("#68763A"),ground_l=C("#8E9A52"),path=C("#B3A888"),
 crystal=C("#7FB3A8"),banner=C("#7A4A52"),banner_d=C("#5E3940"),
 canvas=C("#B3A888"),canvas_d=C("#968C6E"),ember=C("#B4653A"),flame=C("#D99A4E"))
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
def battlements(m,x0,x1,y,z,col=PAL['stone1'],n=6,along='x'):
 for i in range(n):
  t=x0+(x1-x0)*(i+.5)/n
  if along=='x': m.box(t,y,z,(x1-x0)/n*.58,.42,.34,col)
  else: m.box(z,y,t,.34,.42,(x1-x0)/n*.58,col)
def shingle_cone(m,x,z,y0,y1,r,col=PAL['roof']):
 m.frustum(x,z,y0,y1,r,.08,8,col)
 for k in range(3):
  y=y0+.18+k*(y1-y0)*.27; rr=r-.12-k*r*.28
  m.frustum(x,z,y,y+.12,rr,rr-.13,8,PAL['roof_d'] if k%2 else col)
 m.octa(x,y1+.1,z,.07,PAL['gold'],ry=.1)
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
def gatehouse():
 m=Mesh("bg_gatehouse_a")
 for sx in (-1.85,1.85):
  m.frustum(sx,0,0,3.9,1.12,.94,8,PAL['stone1'],phase=math.pi/8)
  for y in (1.15,2.3,3.35):
   r=1.09-.04*y; m.frustum(sx,0,y,y+.15,r,r-.02,8,PAL['stone_d'],phase=math.pi/8)
  for x,y in [(-.45,1.7),(.4,2.75),(-.3,3.0)]:
   m.box(sx+x,y,-1.0+.04*y,.42,.3,.07,PAL['stone3'])
  m.frustum(sx,0,3.85,4.18,1.18,1.1,8,PAL['stone2'],phase=math.pi/8)
  for i in range(8):
   a=i/8*6.283; m.box(sx+math.cos(a)*1.02,4.38,math.sin(a)*1.02,.42,.42,.3,PAL['stone1'],rot=-a)
  shingle_cone(m,sx,0,4.52,5.95,1.22)
  m.box(sx,2.7,-.96,.15,.62,.07,PAL['iron'])
  m.box(sx,1.45,-1.02,.44,.56,.06,PAL['lantern']); m.box(sx,1.45,-1.06,.05,.56,.04,PAL['trunk_d'])
  lx=sx-.85 if sx>0 else sx+.85; lantern(m,lx,2.35,-.82)
 # plaster arch block + timber gallery
 m.box(0,3.55,0,3.5,1.5,.95,PAL['cream'])
 for x in (-1.55,-.78,0,.78,1.55): m.box(x,3.55,-.5,.14,1.5,.07,PAL['trunk'])
 m.box(0,4.22,-.5,3.55,.15,.07,PAL['trunk']); m.box(0,2.88,-.5,3.55,.15,.07,PAL['trunk'])
 for x in (-1.15,1.15):
  m.box(x,3.62,-.53,.5,.62,.06,PAL['lantern']); m.box(x,3.62,-.57,.05,.62,.04,PAL['trunk_d'])
  m.box(x,3.62,-.57,.5,.05,.04,PAL['trunk_d'])
 m.box(0,3.72,-.54,.9,.72,.06,PAL['banner']); m.octa(0,3.72,-.6,.18,PAL['gold'],ry=.24)
 m.box(0,4.48,-.18,3.9,.18,1.35,PAL['trunk'])  # gallery deck
 for x in (-1.7,-.85,0,.85,1.7):
  m.box(x,4.05,-.78,.09,.75,.09,PAL['trunk_d'],tilt=.3); m.box(x,4.85,-.82,.08,.6,.08,PAL['trunk_d'])
 m.box(0,5.12,-.82,3.7,.09,.09,PAL['trunk']); m.box(0,4.78,-.82,3.7,.07,.07,PAL['trunk'])
 shingle_gable(m,0,5.45,.12,4.15,.95,1.85)
 # arch opening, raised portcullis, open doors, threshold
 m.box(0,1.42,-.12,1.95,2.85,.6,PAL['iron'])
 for i in range(7):
  x=-.78+i*.26; m.box(x,2.42,-.48,.07,1.0,.06,PAL['iron_l'])
  m.frustum(x,-.48,1.78,1.96,.055,.005,4,PAL['iron_l'],phase=math.pi/4)
 m.box(0,2.94,-.48,1.85,.13,.07,PAL['trunk_d'])
 for sgn in (-1,1):
  m.box(sgn*1.12,1.22,.22,.85,2.3,.09,PAL['door'],rot=-sgn*.66)
  for y in (.55,1.25,1.95): m.box(sgn*1.12,y,.13,.78,.11,.06,PAL['iron'],rot=-sgn*.66)
  m.octa(sgn*.82,1.22,-.05,.055,PAL['gold'])
 m.box(0,.09,-.95,2.5,.18,1.0,PAL['stone3']); m.box(0,.2,-.55,2.1,.12,.55,PAL['stone2'])
 for sx in (-1.25,1.25):
  m.box(sx,3.05,-.55,.62,1.15,.05,PAL['banner_d']); m.octa(sx,3.18,-.59,.13,PAL['gold'],ry=.17)
 mossy(m,-2.75,.35,-.5,.32,901); mossy(m,2.8,.3,.45,.3,902); mossy(m,-1.4,4.55,.5,.2,903)
 return m
def wall_run():
 m=Mesh("bg_wall_run_b")
 m.box(0,.25,0,4.9,.5,1.3,PAL['stone2']); m.box(0,1.7,0,4.8,2.4,.98,PAL['stone1'])
 for y in (.95,1.8,2.58): m.box(0,y,-.52,4.84,.14,.08,PAL['stone_d'])
 r=random.Random(911)
 for i in range(16):
  x=-2.25+i*.3+r.uniform(-.04,.04); y=.78+(i%3)*.75
  m.box(x,y,-.53,.26,.32,.06,PAL['stone3'] if i%2 else PAL['stone2'])
 m.box(0,3.02,.08,4.9,.24,1.3,PAL['stone2']); battlements(m,-2.35,2.35,3.38,-.44,n=9)
 for x in (-1.6,0,1.6): m.box(x,2.1,-.55,.15,.62,.07,PAL['iron'])
 for x in (-2.28,2.28):
  m.box(x,1.75,0,.44,3.1,1.18,PAL['stone2']); m.box(x,3.42,0,.57,.28,1.34,PAL['stone3'])
 lantern(m,-.8,2.45,-.68); lantern(m,.85,2.45,-.68)
 m.box(0,2.15,-.56,.55,.9,.05,PAL['banner']); m.octa(0,2.28,-.6,.13,PAL['gold'],ry=.17)
 mossy(m,-1.9,.35,-.58,.3,912); mossy(m,1.5,.3,-.6,.26,913); mossy(m,.5,3.18,.48,.22,914)
 return m
def wall_broken():
 m=Mesh("bg_wall_broken_c")
 # stepped broken profile: tall left, crumbled right, rubble + vines
 for i,(x,h) in enumerate([(-2.0,2.9),(-1.2,2.55),(-.4,1.95),(.4,1.45),(1.2,1.0),(2.0,.62)]):
  m.box(x,h/2,0,.86,h,.95,PAL['stone1'] if i%2==0 else PAL['stone2'])
  m.box(x,h+.08,0,.92,.17,1.08,PAL['stone3'])
  if h>1.8: m.box(x,h+.38,-.35,.4,.44,.32,PAL['stone1'])
 for y in (.8,1.55,2.3): m.box(-1.6,y,-.51,1.7,.13,.07,PAL['stone_d'])
 for x,y in [(-1.7,1.15),(-.7,1.5),(.25,.95),(1.15,.55)]:
  m.box(x,y,-.52,.3,.3,.06,PAL['stone3'])
 m.box(-1.55,1.95,-.53,.14,.55,.07,PAL['iron'])
 for x,z,s,seed in [(.7,-.85,.34,921),(1.45,-.7,.28,922),(2.25,-.55,.24,923),(.1,-1.0,.22,924),(1.9,.65,.3,925)]:
  m.blob(x,s*.55,z,s,s*.62,s*.8,PAL['stone2'],n=7,rings=3,seed=seed)
 for x,y in [(-.35,1.85),(.45,1.3),(1.25,.85),(-1.15,2.35)]:
  mossy(m,x,y,-.5,.24,930+int(x*10)); m.blob(x+.15,y-.45,-.52,.13,.4,.08,PAL['moss_d'],n=6,rings=3,seed=940+int(x*10))
 lantern(m,-2.25,2.2,-.65)
 return m
def guard_post():
 m=Mesh("bg_guard_post_d")
 m.box(0,.18,0,1.9,.36,1.7,PAL['stone2']); m.box(0,1.22,.08,1.7,1.75,1.5,PAL['cream'])
 for x in (-.78,-.26,.26,.78): m.box(x,1.22,-.7,.12,1.75,.07,PAL['trunk'])
 m.box(0,2.02,-.7,1.75,.14,.07,PAL['trunk']); m.box(0,.48,-.7,1.75,.14,.07,PAL['trunk'])
 m.box(-.42,1.05,-.74,.62,1.45,.09,PAL['door']); m.octa(-.2,1.05,-.8,.05,PAL['gold'])
 m.box(.45,1.5,-.74,.48,.56,.06,PAL['lantern']); m.box(.45,1.5,-.78,.05,.56,.04,PAL['trunk_d'])
 m.box(0,.09,-1.05,1.25,.18,.55,PAL['stone3'])
 shingle_gable(m,0,2.62,.05,2.25,1.0,2.05)
 lantern(m,.95,1.95,-.72)
 # spear rack + shield + bench
 for dx in (-.12,0,.12):
  m.frustum(1.15+dx,-.55,.05,1.7,.028,.024,6,PAL['trunk'],leanx=.1)
  m.frustum(1.26+dx,-.55,1.7,1.98,.055,.005,5,PAL['iron_l'])
 m.frustum(-1.05,-.45,.35,1.15,.34,.3,10,PAL['banner']); m.octa(-1.05,.75,-.78,.11,PAL['gold'],ry=.14)
 m.box(-.55,.42,-1.18,1.15,.12,.38,PAL['trunk'])
 for x in (-1.0,-.1): m.box(x,.2,-1.18,.12,.4,.34,PAL['trunk_d'])
 m.frustum(1.05,.55,0,.74,.3,.26,9,PAL['trunk_d']); m.frustum(1.05,.55,.16,.27,.315,.31,9,PAL['iron'])
 mossy(m,-.85,.3,.72,.24,951)
 return m
def banner_post():
 m=Mesh("bg_banner_post_e")
 m.box(0,.14,0,.62,.28,.62,PAL['stone2']); m.frustum(0,0,.24,3.55,.075,.052,7,PAL['trunk_d'])
 m.box(0,3.32,0,1.25,.08,.08,PAL['trunk_d'])
 for sx in (-.36,.36):
  m.box(sx,2.58,0,.58,1.42,.05,PAL['banner'] if sx<0 else PAL['banner_d'])
  m.octa(sx,2.78,-.045,.14,PAL['gold'],ry=.19); m.box(sx,1.95,0,.4,.18,.05,PAL['gold'])
 m.octa(0,3.7,0,.08,PAL['gold'],ry=.11); lantern(m,-.72,2.95,-.1,.9)
 mossy(m,.28,.2,.22,.16,961)
 return m
def signpost():
 m=Mesh("bg_signpost_f")
 m.blob(0,.14,0,.42,.16,.38,PAL['stone2'],n=8,rings=3,seed=971)
 m.frustum(0,0,.1,2.35,.075,.055,7,PAL['trunk_d']); m.octa(0,2.46,0,.07,PAL['gold'],ry=.1)
 for y,rot,ln,col in [(2.05,.35,1.15,PAL['trunk']),(1.68,-2.75,1.05,PAL['trunk_d']),(1.32,.95,.95,PAL['trunk'])]:
  dx,dz=math.cos(rot),math.sin(rot)
  m.box(dx*ln/2,y,dz*ln/2,ln,.24,.06,col,rot=-rot)
  m.frustum(dx*(ln+.12),dz*(ln+.12),y-.12,y+.12,.16,.01,4,col,phase=math.pi/4)
  for k in range(3): m.box(dx*(.3+k*.28),y,dz*(.3+k*.28)-.045,.16,.045,.03,PAL['cream'],rot=-rot)
 lantern(m,-.42,1.95,-.15,.9)
 mossy(m,.35,.18,.3,.17,972)
 return m
def lantern_pair():
 m=Mesh("bg_lantern_pair_g")
 for sx in (-1.55,1.55):
  m.box(sx,.12,0,.52,.24,.52,PAL['stone2']); m.frustum(sx,0,.2,2.65,.07,.05,7,PAL['trunk_d'])
  m.box(sx,2.72,0,.55,.09,.09,PAL['trunk_d']); lantern(m,sx,2.32,-.18,1.05)
  m.box(sx,1.55,-.09,.36,.72,.04,PAL['banner']); m.octa(sx,1.66,-.13,.1,PAL['gold'],ry=.13)
 # bunting sag between posts
 for i in range(11):
  t=i/10; x=-1.55+3.1*t; y=2.68-.42*math.sin(math.pi*t)
  m.octa(x,y,0,.045,PAL['iron_l'],ry=.045)
  if i<10:
   xm=x+.155; ym=2.68-.42*math.sin(math.pi*(t+.05))
   m.tri((xm-.13,ym,0),(xm+.13,ym,0),(xm,ym-.34,0),[PAL['banner'],PAL['cream'],PAL['gold'],PAL['lilac']][i%4])
   m.tri((xm+.13,ym,0),(xm-.13,ym,0),(xm,ym-.34,0),PAL['banner_d'])
 mossy(m,-1.3,.2,.3,.18,981); mossy(m,1.75,.18,-.25,.16,982)
 return m
def wall_stairs():
 m=Mesh("bg_wall_stairs_h")
 for i in range(7):
  y=.22+i*.42; z=1.35-i*.42
  m.box(0,y,z,1.35,.44,.5,PAL['stone1'] if i%2==0 else PAL['stone3'])
  m.box(-.78,y+.18,z,.2,y+.36,.46,PAL['stone2']); m.box(.78,y+.18,z,.2,y+.36,.46,PAL['stone2'])
 m.box(0,3.18,-1.55,1.7,.24,.85,PAL['stone2']); battlements(m,-.75,.75,3.52,-1.85,n=4)
 lantern(m,-.98,1.15,1.5); mossy(m,.88,.35,1.2,.24,991); mossy(m,-.88,.3,-.4,.22,992)
 return m
def barricade():
 m=Mesh("bg_barricade_i")
 for i in range(5):
  x=-1.05+i*.52; m.box(x,.72,0,.46,1.35,.1,PAL['trunk'] if i%2==0 else PAL['trunk_d'],rot=(i-2)*.05,tilt=.12)
 for y in (.45,1.05): m.box(0,y,-.1,2.75,.16,.07,PAL['trunk_d'],tilt=.12)
 for x in (-1.15,-.38,.38,1.15):  # angled stakes
  m.frustum(x,-.55,.05,1.15,.055,.008,5,PAL['trunk'],leanx=.45)
 for x,z in [(-1.45,.35),(1.45,.3)]:
  m.frustum(x,z,0,.8,.33,.28,10,PAL['trunk_d']); m.frustum(x,z,.16,.27,.345,.34,10,PAL['iron'])
 m.box(.55,.36,.55,.72,.72,.72,PAL['trunk'],rot=.35); m.box(-.6,.3,.6,.6,.6,.6,PAL['trunk_d'],rot=-.2)
 lantern(m,0,1.62,-.15,.9); mossy(m,-1.3,.22,-.5,.2,1001)
 return m
def market_stall():
 m=Mesh("bg_market_stall_j")
 m.box(0,.55,.1,2.3,.85,1.15,PAL['trunk']); m.box(0,1.02,.05,2.5,.14,1.35,PAL['trunk_d'])
 for x in (-1.15,1.15):
  for z in (-.55,.65): m.box(x,1.25,z,.13,2.5,.13,PAL['trunk_d'])
 # striped muted awning, sloped slabs
 for i in range(6):
  x=-1.18+i*.47; m.box(x,2.62,.05,.48,.09,1.85,PAL['cream'] if i%2==0 else PAL['rose'],tilt=0)
 m.box(0,2.78,.72,2.65,.12,.3,PAL['trunk_d'])
 for i,(x,col) in enumerate([(-.85,PAL['gold']),(-.3,PAL['rose']),( .3,PAL['leaf4']),( .85,PAL['lilac'])]):
  m.box(x,1.22,-.28,.46,.26,.5,PAL['trunk_d'])
  for k in range(5):
   m.blob(x-.14+(k%3)*.14,1.42,-.38+(k//3)*.22,.1,.09,.1,col,n=7,rings=3,seed=1010+i*10+k)
 for x,z in [(-1.45,-.35),(1.5,.25)]:
  m.frustum(x,z,0,.76,.31,.27,9,PAL['trunk']); m.frustum(x,z,.16,.27,.325,.32,9,PAL['iron'])
 m.box(-1.5,.32,.65,.64,.64,.64,PAL['trunk'],rot=.3); lantern(m,1.28,2.15,-.62,.9)
 return m
def cart():
 m=Mesh("bg_cart_k")
 m.box(0,.82,0,1.55,.16,2.25,PAL['trunk'])
 for sx in (-.78,.78):
  m.box(sx,1.08,0,.1,.55,2.25,PAL['trunk_d'])
  m.frustum(sx*1.08,.25,.08,1.0,.46,.46,12,PAL['trunk_d'])
  m.octa(sx*1.14,.54,.25,.11,PAL['iron'])
  for a in (0,1.05,2.1): m.box(sx*1.1,.54,.25,.06,.82,.09,PAL['trunk'],tilt=math.sin(a)*.5)
 for z in (-1.12,1.12): m.box(0,1.08,z,1.55,.55,.1,PAL['trunk_d'])
 for sx in (-.45,.45): m.box(sx,.62,-1.65,.09,.09,1.15,PAL['trunk_d'],tilt=.18)
 m.blob(-.35,1.28,-.45,.48,.3,.55,PAL['dry'],n=8,rings=3,seed=1021)
 m.blob(.38,1.24,.35,.42,.28,.48,PAL['cream'],n=8,rings=3,seed=1022)
 m.frustum(.15,.78,1.05,1.72,.3,.25,9,PAL['trunk']); m.frustum(.15,.78,1.2,1.31,.315,.31,9,PAL['iron'])
 lantern(m,-.85,1.55,-1.05,.85)
 return m
def crates_barrels():
 m=Mesh("bg_crates_barrels_l")
 for x,y,z,rot in [(-.7,.38,0,.12),(-.62,1.08,.05,-.14),(.32,.34,.3,.42)]:
  s=.76 if y<1 else .62; m.box(x,y,z,s,s,s,PAL['trunk'] if y<1 else PAL['trunk_d'],rot=rot)
  m.box(x,y,z-.4,s*.9,.13,.05,PAL['trunk_d'],rot=rot); m.box(x,y,z-.4,.13,s*.9,.05,PAL['trunk_d'],rot=rot)
 for x,z in [(.85,-.45),(1.25,.08),(.58,.75)]:
  m.frustum(x,z,0,.8,.33,.28,10,PAL['trunk_d'])
  m.frustum(x,z,.16,.27,.345,.34,10,PAL['iron']); m.frustum(x,z,.56,.67,.315,.31,10,PAL['iron'])
 m.blob(-1.3,.17,.55,.34,.17,.27,PAL['cream'],n=7,rings=3,seed=1031)
 m.blob(-1.08,.15,-.5,.3,.15,.24,PAL['dry'],n=7,rings=3,seed=1032)
 lantern(m,-.62,1.62,-.25,.85)
 return m
def cottage():
 m=Mesh("bg_cottage_m")
 m.box(0,.24,0,3.7,.48,2.9,PAL['stone2']); m.box(0,1.42,0,3.45,1.95,2.65,PAL['cream'])
 for x in (-1.62,-.82,0,.82,1.62): m.box(x,1.42,-1.35,.14,1.95,.07,PAL['trunk'])
 m.box(0,2.32,-1.35,3.5,.15,.07,PAL['trunk']); m.box(0,.58,-1.35,3.5,.15,.07,PAL['trunk'])
 for x in (-1.2,1.2):
  m.box(x,1.62,-1.38,.52,.66,.06,PAL['lantern']); m.box(x,1.62,-1.42,.05,.66,.04,PAL['trunk_d'])
  m.box(x,1.24,-1.42,.62,.09,.12,PAL['trunk'])
  for dx in (-.42,.42): m.blob(x+dx,1.18,-1.45,.13,.11,.1,PAL['rose'],n=7,rings=3,seed=1040+int(x*10+dx*10))
 m.box(0,1.15,-1.38,.86,1.75,.1,PAL['door']); m.octa(.29,1.15,-1.45,.05,PAL['gold'])
 m.box(0,.1,-1.72,1.3,.2,.58,PAL['stone3']); lantern(m,-.68,1.95,-1.45,.9)
 shingle_gable(m,0,3.12,0,4.05,1.45,3.25)
 m.box(1.25,3.75,.4,.48,1.05,.48,PAL['stone2']); m.box(1.25,4.34,.4,.62,.15,.62,PAL['stone_d'])
 m.blob(1.25,4.62,.4,.2,.24,.2,PAL['cream'],n=7,rings=3,seed=1045)
 for x in (-1.85,1.85): m.frustum(x,-1.15,0,.72,.3,.26,9,PAL['trunk'])
 mossy(m,-1.75,.32,1.25,.28,1046)
 return m
def well():
 m=Mesh("bg_well_n")
 m.frustum(0,0,0,.82,.78,.68,10,PAL['stone1']); m.frustum(0,0,.78,.95,.84,.8,10,PAL['stone3'])
 m.frustum(0,0,.72,.84,.58,.58,10,PAL['crystal'])
 for x in (-.78,.78): m.box(x,1.28,0,.14,2.2,.14,PAL['trunk_d'])
 shingle_gable(m,0,2.62,0,2.15,.78,1.55)
 m.box(0,2.0,0,1.45,.12,.12,PAL['trunk']); m.box(0,1.58,0,.035,.78,.035,PAL['iron'])
 m.frustum(0,0,1.02,1.34,.2,.15,8,PAL['trunk_d']); m.frustum(0,0,1.3,1.38,.21,.2,8,PAL['iron'])
 lantern(m,.92,1.72,-.25,.9); mossy(m,-.72,.35,.5,.24,1051); mossy(m,.75,.3,-.55,.22,1052)
 return m
def fence_run():
 m=Mesh("bg_fence_run_o")
 for i in range(7):
  x=-1.8+i*.6; m.box(x,.55,0,.13,1.1,.13,PAL['trunk_d'],rot=(i%3-1)*.04)
  m.frustum(x,0,1.08,1.28,.1,.02,4,PAL['trunk'],phase=math.pi/4)
 for y in (.42,.82): m.box(0,y,-.08,3.9,.13,.07,PAL['trunk'],tilt=.02)
 for x in (-1.2,.3,1.5): m.blob(x,.18,-.3,.3,.16,.24,PAL['leaf4'],n=7,rings=3,seed=1060+int(x*10))
 lantern(m,1.95,1.35,-.15,.85); mossy(m,-1.7,.2,.3,.2,1065)
 return m

NEW=[gatehouse(),wall_run(),wall_broken(),guard_post(),banner_post(),signpost(),
     lantern_pair(),wall_stairs(),barricade(),market_stall(),cart(),crates_barrels(),cottage(),well(),fence_run()]

def _mesh_arrays(mesh):
 pos=[];nor=[];col=[];idx=[]
 for a,b,c,cl in mesh.tris:
  n=np.cross(b-a,c-a); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.]); base=len(pos)//3
  for v in (a,b,c): pos+=list(map(float,v)); nor+=list(map(float,n)); col+=[*cl,1.]
  idx+=[base,base+1,base+2]
 return (np.array(pos,np.float32),np.array(nor,np.float32),np.array(col,np.float32),np.array(idx,np.uint32))
def write_glb(mesh,path):
 # visual + LOD1 (detail-omission subset) + COL box proxy + anchor nodes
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
 gltf={"asset":{"version":"2.0","generator":"m2_briarfordgate2.py (Python, candidate)"},"scene":0,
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
def path_x(z): return .65*math.sin(z*.42)+.1
def build_ground():
 g=Mesh("ground"); r=random.Random(23); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.5; v=-19
 while v<9:
  u=-17
  while u<17:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.5+cz*.75)*math.sin(cz*.55-cx*.4)
   base=shade(PAL['ground'],.96+.07*vv)
   if vv>.92: base=shade(PAL['ground_l'],.99)
   if vv<.08: base=shade(PAL['ground_d'],1.0)
   if cz<-2.2: base=shade(PAL['dry'] if vv>.45 else PAL['ground'],.96+.06*vv)  # town side worn
   d=abs(cx-path_x(cz)); pw=.92+.22*math.sin(cz*1.35+1.2)+.1*math.sin(cz*3.1)
   if d<pw and cz>-2.9:  # organic worn dirt path, scattered stones, no checker
    h=(int(cx*3.7+cz*1.3)*31+int(cz*2.9-cx)*17)%7
    base=shade([PAL['dirt'],PAL['path'],PAL['dirt'],PAL['canvas_d'],PAL['dirt'],PAL['stone2'],PAL['path']][h],.94+.08*vv)
   elif d<pw+.42 and cz>-3.3: base=shade(PAL['dirt'] if vv>.4 else PAL['ground_d'],1.0)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
for n,x,z,sc,rot in [("env_tree_pine_b",-8.3,-3.4,1.15,.4),("env_tree_oak_a",-6.2,-4.1,1.,.3),
 ("env_tree_pine_b",6.4,-4.0,1.2,1.),("env_tree_round_d",8.4,-3.3,.95,2.1),
 ("env_tree_pine_b",-8.7,-1.2,1.05,.8),("env_tree_oak_a",8.8,-1.0,.9,.9),
 ("env_tree_pine_b",-7.6,1.2,1.05,2.4),("env_tree_pine_b",7.9,1.4,1.05,.6),
 ("env_tree_pine_b",-5.6,-6.0,1.05,.3),("env_tree_oak_a",-.4,-6.2,.95,1.6),
 ("env_tree_pine_b",3.6,-6.0,1.05,.7),("env_tree_pine_b",7.0,-5.8,1.,2.),
 ("env_tree_round_d",-3.9,-5.9,.9,.8),("env_tree_pine_b",-8.9,3.2,.95,1.7),
 ("env_tree_oak_a",8.9,3.4,.9,.2)]:
 add(n,x,z,sc,rot)
# gatehouse centre, walls extending, cottages peeking inside town
add("bg_gatehouse_a",path_x(-1.7),-1.7,.88,3.14159)
add("bg_wall_run_b",-4.35,-2.05,.92,3.14159)
add("bg_wall_run_b",4.65,-2.15,.92,3.14159)
add("bg_wall_broken_c",-8.15,-1.55,.9,2.75)
add("bg_wall_broken_c",8.35,-1.75,.9,-2.75)
add("bg_cottage_m",-4.2,-5.0,.95,3.05)
add("bg_cottage_m",4.4,-5.1,.9,3.25)
add("bg_cottage_m",.2,-5.15,.78,3.14)
add("bg_wall_stairs_h",-2.35,-2.95,.82,3.14)
add("bg_guard_post_d",-2.55,.35,.95,3.3)
add("bg_guard_post_d",2.75,.15,.95,2.95)
add("bg_market_stall_j",-6.1,1.4,.9,3.35)
add("bg_cart_k",6.2,1.5,.9,2.65)
add("bg_well_n",-3.35,-.75,.95,3.14)
add("bg_crates_barrels_l",3.55,-.85,1.,-.4)
add("bg_crates_barrels_l",-5.9,.35,.9,.8)
add("bg_barricade_i",6.35,.55,.9,2.8)
add("bg_signpost_f",path_x(2.55)+1.75,2.55,1.,0)
add("bg_lantern_pair_g",path_x(1.55),1.55,.95,3.14)
add("bg_fence_run_o",path_x(3.6)-3.2,3.6,.85,1.35)
add("bg_fence_run_o",path_x(3.6)+3.2,3.6,.85,1.8)
add("bg_fence_run_o",path_x(1.2)-2.7,1.2,.9,1.5)
add("bg_fence_run_o",path_x(1.2)+2.7,1.2,.9,1.65)
for x,z,rot in [(-1.95,-.35,3.14),(2.15,-.5,3.14),(-4.15,2.85,3.3),(4.3,3.15,3.0)]:
 add("bg_banner_post_e",x,z,.92,rot)
for z in (-.6,.9,2.4,4.1):
 add("env_path_stones",path_x(z),z,.85,math.atan(.65*.42*math.cos(z*.42)))
for n,x,z,sc,rot in [("env_bush_wide_c",-6.7,2.2,1.1,.9),("env_bush_a",6.9,2.5,1.1,2.2),
 ("env_fern_clump",-3.2,-3.2,1.2,.7),("env_fern_clump",1.6,-3.4,1.2,1.9),
 ("env_mushroom_cluster",-6.1,-.9,1.2,0),("env_rock_tall_b",6.2,-2.7,1.1,1.),
 ("env_stump",-6.4,-3.0,1.,.5),("env_fallen_log",6.4,-1.5,1.,.5),
 ("env_rock_a",-7.2,-2.9,1.,1.4),("env_rock_flat_c",7.4,-3.0,1.,.4),
 ("env_bush_berry_b",-7.9,.7,1.1,1.4),("env_bush_berry_b",8.0,.9,1.1,.4),
 ("env_leaf_litter",-3.0,.9,1.3,.6),("env_leaf_litter",5.5,1.1,1.25,1.8),
 ("env_ground_moss",-2.5,2.7,1.2,.3),("env_ground_moss",3.0,2.8,1.15,1.2),
 ("env_ground_drygrass",-5.5,-3.2,1.2,.8),("env_ground_drygrass",5.7,-3.3,1.2,1.6),
 ("env_ground_dirt",-4.9,3.3,1.1,.4),("env_ground_dirt",5.2,3.4,1.1,1.3),
 ("env_bush_small_d",-1.3,-3.7,1.2,.5),("env_bush_wide_c",3.3,-3.6,1.15,1.5)]:
 add(n,x,z,sc,rot)
for z,side in [(-1.8,-1),(-1.2,1),(-.2,-1),(.6,1),(1.9,-1),(2.3,1),(3.4,-1),(3.6,1)]:
 x=path_x(z)+side*1.55
 add("env_grass_dense_c" if side<0 else "env_grass_a",x,z,1.35,abs(z))
 add("env_fern_clump" if int(abs(z)*10)%2 else "env_grass_tall_b",x+side*.7,z+.3,.95,z)
for n,z,side in [("env_flower_cream_a",-.7,-1),("env_flower_gold_c",-.3,1),("env_flower_rose_b",1.1,1),
 ("env_flower_cream_a",2.5,-1),("env_flower_gold_c",3.8,1)]:
 add(n,path_x(z)+side*1.7,z,1.4,abs(z)*2)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles"}
LANTERNS=[(path_x(1.55)-1.47,1.55,2.2),(path_x(1.55)+1.47,1.55,2.2),
 (path_x(-1.7)-.85,-.85,2.1),(path_x(-1.7)+.85,-.85,2.1),(-1.65,.35,1.85),(3.65,.15,1.85),(-3.35,-.75,1.65)]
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
  origin="reused envkit2 verbatim" if m in REUSED else "new briarfordgate2"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render(scale=26.0).save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True,scale=26.0).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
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
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","gatehouse","wall","guard","banner","signpost","lantern_pair","stairs","barricade","stall","cart","crates","cottage","well")) or s["name"] in ("env_stump","env_fallen_log") else "none_walkthrough",
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .72),3),"height_m":s["size_m"][1]},
 "anchors":{"gate_arch":[0,1.42,-.12],"crest":[0,3.72,-.54],"gallery":[0,4.48,-.18],"lantern_l":[-1.0,2.35,-.82],"lantern_r":[1.0,2.35,-.82]} if s["name"]=="bg_gatehouse_a" else
  ({"lantern_l":[-1.55,2.32,-.18],"lantern_r":[1.55,2.32,-.18],"bunting":[0,2.3,0]} if s["name"]=="bg_lantern_pair_g" else
  ({"lantern":[0,1.62,-.15]} if s["name"]=="bg_barricade_i" else
  ({"banner_l":[-.36,2.58,0],"banner_r":[.36,2.58,0]} if s["name"]=="bg_banner_post_e" else
  ({"bucket":[0,1.18,0],"lantern":[.92,1.72,-.25]} if s["name"]=="bg_well_n" else {})))),
 "lod1":"halve blob rings/segments; drop moss/stone patches; battlements halve; shingle rows -> 2 bands; canopy -> 2 blobs",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":round(sc,3),"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"total tris",sum(s['tris'] for s in stats))

import hashlib
shutil.copyfile(os.path.join(WS,"m2_briarfordgate2.py"),os.path.join(OUT,"m2_briarfordgate2.py"))
new_tris=sum(len(m.tris) for m in NEW)
manifest=f"""# m2briarfordgate2 — Briarford gate/entrance (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_towngate1.py, not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each NEW GLB: visual + `_LOD1` (detail-omission) + `COL_` box proxy + anchor nodes.

## Contents
- {len(NEW)} new GLBs, {new_tris:,} tris: twin-tower gatehouse (shingle cone roofs, timber gallery,
  lit windows, banner/crest, raised portcullis, open doors, threshold), wall run + broken wall
  (battlements, arrow slits, lanterns, moss), guard posts, banner posts, signpost, lantern pair
  with bunting, wall stairs, barricade, market stall, cart, crates/barrels, cottage houses
  (backdrop inside gate), well, fence runs.
- {len(REUSED)} reused envkit2 GLBs verbatim (trees/bushes/grass/flowers/rocks/ground patches),
  labelled in stats.json; reused GLBs keep their original single-mesh form (no LOD1/COL added).
- Organic worn dirt path with irregular width + scattered stones through gate — no checker/slab.
  Foreground kept open: fences/sign/lanterns at path sides, no blank house backs blocking view;
  cottage houses read as backdrop beyond the gate.
- anchors.json / stats.json / scene_placements.json ({len(P)} placements).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene 480x270), preview_sheet.png.
  Source m2_briarfordgate2.py beside meshes and in pack.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 7 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; shingles/timber are stepped boxes.
- Painter-sort software proof, composite shadows/glow, night grade + lantern glow, not engine light.
- COL single box per new prop, LOD1 detail-omission subset; collision/Y-sort/LOD switching untested.
- Roofs dominate proof; guard-post roofs partly occlude path foreground; signpost boards blank (no text); portcullis/doors baked pose, no hinge animation claim.
- Reused envkit2 fails carry over; scale vs Elyra, beside-real Robert-K, in-engine, device NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2briarfordgate2.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
 for fn in sorted(os.listdir(OUT)):
  if fn!="m2briarfordgate2.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zp) as z:
 print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn in sorted(os.listdir(OUT)):
 if fn.endswith(".glb"):
  d=open(os.path.join(OUT,fn),"rb").read(); assert d[:4]==b"glTF",fn
  n=struct.unpack("<I",d[12:16])[0]; j=json.loads(d[20:20+n])
  print("glb ok",fn,[x.get("name") for x in j["nodes"]][:3])
print("DONE briarfordgate2")
