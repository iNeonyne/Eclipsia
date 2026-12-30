#!/usr/bin/env python3
"""M2 bridge1 candidate: bridgeheight exterior, Robert-K muted Cainos, QC75.
Tall arched stone bridge over river gorge between low front bank and high
back terrace, gate tower + shrine on high bank, hut/lanterns/signposts low
bank, cliffs/pines/undergrowth dense calm. Reuse envkit2 30 GLBs verbatim +
14 new bridge meshes. Python GLBs vertex colours flat, metres +Y facing -Z.
No slab/checker, no raw/spend/publish/push/integration."""
import json,math,os,random,shutil,struct,zipfile,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2bridge1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
def mix(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
PAL=dict(trunk=C("#5E4632"),trunk_d=C("#4A3728"),pine=C("#4C6242"),pine_d=C("#3D5238"),
 pine_l=C("#5F744C"),leaf1=C("#5A6C34"),moss=C("#67763E"),moss_d=C("#526233"),
 stone1=C("#94907F"),stone2=C("#7E7A6C"),stone3=C("#A39E8C"),stone_d=C("#666257"),
 rock=C("#7A7668"),rock_d=C("#5F5B50"),rock_l=C("#8E8A7A"),snow=C("#D8DCD2"),
 roof=C("#77655A"),roof_d=C("#5A4638"),timber=C("#6B5138"),timber_d=C("#52402E"),
 gold=C("#C2A45E"),lantern=C("#EBC98C"),cream=C("#E2D6B4"),banner=C("#7A6A8A"),
 dirt=C("#71604A"),dry=C("#8F8A54"),ground=C("#87924C"),ground_d=C("#68763A"),
 ground_l=C("#8E9A52"),path=C("#A79B7E"),crystal=C("#7FB3A8"),water=C("#6E9A96"))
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
 def tube(s,a,b,r,col,n=6):
  a=np.array(a,float); b=np.array(b,float); ax=b-a; ln=np.linalg.norm(ax); ax=ax/ln
  ref=np.array([0,1,0.]) if abs(ax[1])<.9 else np.array([1,0,0.])
  u=np.cross(ax,ref); u/=np.linalg.norm(u); v=np.cross(ax,u)
  ring=lambda p,rr:[tuple(p+rr*(math.cos(2*math.pi*i/n)*u+math.sin(2*math.pi*i/n)*v)) for i in range(n)]
  ra,rb=ring(a,r),ring(b,r*.85)
  for i in range(n):
   j=(i+1)%n; s.quad(ra[i],ra[j],rb[j],rb[i],shade(col,.88+.2*((i*29)%4)/3))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
def mossy(m,x,y,z,r,seed): m.blob(x,y,z,r,r*.38,r*.8,PAL['moss'],n=6,rings=2,seed=seed)
# ---------- new pass meshes ----------
def cliff(name,seed,h,w):
 m=Mesh(name); r=random.Random(seed)
 # stacked jittered strata masses, tapering, leaning back (+z)
 levels=5
 for k in range(levels):
  t=k/(levels-1); y=.35+k*(h/levels); rw=w*(1-.38*t); rz=w*.62*(1-.3*t)
  col=[PAL['rock'],PAL['rock_l'],PAL['rock_d'],PAL['stone2'],PAL['rock']][k%5]
  m.blob(r.uniform(-.18,.18)+.25*t,y,.3*t,rw,h/levels*.72,rz,col,n=9,rings=3,jitter=.22,seed=seed+k*7)
  # strata ledge strip front
  m.box(r.uniform(-.2,.2),y-.28,-rz*.82,rw*1.35,.14,.3,PAL['stone_d'],rot=r.uniform(-.08,.08))
 mossy(m,-w*.45,h*.82,-.2,w*.32,seed+31); mossy(m,w*.4,h*.55,-.35,w*.26,seed+32)
 for i in range(6):  # talus
  x=r.uniform(-w,w); m.blob(x,.18,-w*.55-r.uniform(0,.5),r.uniform(.22,.42),.2,r.uniform(.2,.34),
   [PAL['rock'],PAL['stone2'],PAL['rock_l']][i%3],n=7,rings=3,jitter=.2,seed=seed+40+i)
 for i in range(5): m.blade(r.uniform(-w*.7,w*.7),-.5,.4,.05,PAL['moss'],lean=.35,ang=i*1.3,y0=h*.7)
 return m
def boulder():
 m=Mesh("bridge_boulder_c"); r=random.Random(511)
 m.blob(0,.55,0,.85,.62,.7,PAL['rock'],n=9,rings=4,jitter=.2,seed=511)
 m.blob(.75,.32,.25,.45,.36,.4,PAL['rock_l'],n=8,rings=3,jitter=.2,seed=512)
 m.blob(-.7,.25,-.2,.38,.28,.34,PAL['stone2'],n=8,rings=3,jitter=.2,seed=513)
 mossy(m,-.25,1.08,-.1,.42,514); mossy(m,.55,.62,-.35,.28,515)
 for i in range(6): m.blade(r.uniform(-.9,.9),r.uniform(-.6,.6),.38,.05,PAL['leaf1'],lean=.4,ang=i,y0=.05)
 return m
def pine_tall():
 m=Mesh("bridge_pine_tall_d")
 m.frustum(0,0,0,1.5,.2,.13,7,PAL['trunk'],leanx=.12)
 m.blob(0,.16,0,.42,.18,.42,PAL['trunk_d'],n=7,rings=2,seed=521)  # root flare
 tiers=[(1.15,1.25),(1.95,1.02),(2.7,.78),(3.4,.52)]
 for i,(y,r) in enumerate(tiers):
  x=.12*y/1.5
  m.frustum(x,0,y-.55,y+.45,r,r*.18,9,[PAL['pine'],PAL['pine_d'],PAL['pine_l'],PAL['pine']][i],phase=i*.35)
  for k in range(4):
   a=k*1.57+i*.5; m.blob(x+math.cos(a)*r*.72,y-.42,math.sin(a)*r*.72,r*.34,r*.2,r*.34,
    PAL['pine_d'] if k%2 else PAL['pine'],n=7,rings=3,seed=530+i*5+k)
 m.frustum(.32,0,3.8,4.35,.16,.02,7,PAL['pine_l'])
 m.blob(.32,4.32,0,.13,.09,.13,PAL['snow'],n=6,rings=2,seed=545)  # pale tip dusting
 return m
def pine_wind():
 m=Mesh("bridge_pine_wind_e")
 pts=[(0,0,0),(.18,.9,.05),(.45,1.7,.1),(.8,2.4,.12)]
 for i in range(3): m.tube(pts[i],pts[i+1],.16-.03*i,PAL['trunk'],n=7)
 m.blob(0,.14,0,.4,.16,.4,PAL['trunk_d'],n=7,rings=2,seed=551)
 for i,(x,y,z,r) in enumerate([(0.1,1.5,-.35,.62),(.55,2.0,.35,.72),(.95,2.6,-.1,.66),(1.35,3.0,.25,.5),(.45,2.75,-.45,.48)]):
  m.blob(x,y,z,r,r*.42,r*.8,[PAL['pine'],PAL['pine_d'],PAL['pine_l']][i%3],n=8,rings=3,jitter=.18,seed=560+i)
  m.tube(pts[min(i,3)],(x,y-.15,z),.05,PAL['trunk_d'],n=5)
 m.blob(1.35,3.22,.25,.3,.1,.26,PAL['snow'],n=6,rings=2,seed=570)
 return m
def shrine():
 m=Mesh("bridge_shrine_f")
 m.box(0,.14,0,3.0,.28,2.4,PAL['stone2']); m.box(0,.36,0,2.6,.18,2.0,PAL['stone3'])
 m.box(0,.16,-1.35,1.3,.32,.5,PAL['stone1']); m.box(0,.07,-1.65,1.6,.14,.4,PAL['stone2'])  # steps front -Z
 m.box(0,1.25,.78,2.3,1.7,.28,PAL['stone1'])              # back wall
 for y in (.75,1.25,1.75): m.box(0,y,.62,2.32,.08,.06,PAL['stone_d'])
 for x in (-1.05,1.05):
  for z in (-.75,.55):
   m.frustum(x,z,.45,2.25,.15,.12,8,PAL['timber']); m.box(x,.5,z,.36,.14,.36,PAL['stone2'])
   m.box(x,2.28,z,.34,.12,.34,PAL['timber_d'])
 m.box(0,2.42,-.75,2.7,.18,.24,PAL['timber']); m.box(0,2.42,.55,2.7,.18,.24,PAL['timber'])
 m.prism_x(0,2.95,-.1,3.3,1.05,2.5,PAL['roof'])
 for i in range(4):  # shingle strips front slope
  t=i/3; m.box(0,2.62+.62*t,-1.18+.95*t,3.32,.07,.34,PAL['roof_d'] if i%2 else PAL['roof'],tilt=0)
 m.box(0,3.52,-.1,3.36,.14,.3,PAL['roof_d'])
 m.box(0,.85,.1,1.15,.8,.7,PAL['stone2']); m.box(0,1.3,.1,1.3,.12,.85,PAL['stone3'])  # altar
 m.octa(0,1.85,.1,.3,PAL['crystal'],ry=.48); m.octa(-.42,1.55,.1,.13,PAL['crystal'],ry=.22); m.octa(.42,1.55,.1,.13,PAL['crystal'],ry=.22)
 for x in (-.85,.85):  # hanging lanterns + banners
  m.box(x,2.12,-.75,.04,.3,.04,PAL['timber_d']); m.box(x,1.86,-.75,.2,.26,.2,PAL['lantern'])
  m.frustum(x,-.75,1.99,2.14,.17,.03,6,PAL['roof_d'])
  m.box(x*1.18,1.72,-.8,.3,.95,.05,PAL['banner']); m.octa(x*1.18,1.95,-.85,.09,PAL['gold'],ry=.11)
 for x in (-.55,.55): m.frustum(x,-.55,.45,.72,.14,.1,7,PAL['stone3']); m.octa(x,.8,-.55,.09,PAL['cream'],ry=.07)
 mossy(m,-1.25,.32,.8,.3,581); mossy(m,1.3,.3,-.9,.26,582)
 return m
def bridge():
 m=Mesh("bridge_bridge_g")  # tall arched deck along z, low front (+z) to high back (-z)
 def deck_y(t): return .55+2.85*t+.55*math.sin(math.pi*t)
 for i in range(13):
  t=i/12; z=4.6-9.2*t; y=deck_y(t)
  m.box(0,y,z,2.3,.22,.86,PAL['stone1'] if i%2 else PAL['stone3'])
  m.box(0,y+.13,z,1.7,.06,.8,PAL['path'])  # worn tread
  for x in (-1.08,1.08):
   m.box(x,y+.38,z,.24,.55,.84,PAL['stone2'] if i%2 else PAL['stone1'])  # parapet
   m.box(x,y+.7,z,.3,.12,.86,PAL['stone3'])
   if i%3==0: m.frustum(x,z,y+.72,y+1.25,.06,.05,6,PAL['timber'])
 for x in (-1.08,1.08):  # timber handrail following arch
  prev=None
  for i in range(17):
   t=i/16; p=(x,deck_y(t)+1.28,4.6-9.2*t)
   if prev: m.tube(prev,p,.05,PAL['timber'],n=6)
   prev=p
 # arch ribs under deck (voussoir-ish segments both sides)
 for x in (-.92,.92):
  for i in range(11):
   t=i/10; z=3.4-6.8*t; y=.25+2.5*t+.95*math.sin(math.pi*t)
   m.box(x,y,z,.28,.5,.72,[PAL['stone2'],PAL['stone1'],PAL['rock_l']][i%3],rot=0,tilt=.18*math.cos(math.pi*t))
 # tall piers into gorge + cutwaters
 for z,top in [(2.2,1.55),(-.4,2.45),(-2.9,3.05)]:
  m.box(0,top/2-.55,z,1.9,top+1.1,.95,PAL['stone2'])
  for k in range(4): m.box(0,-.35+k*(top+.6)/4,z,1.96,.1,1.0,PAL['stone_d'])
  m.blob(-1.05,-.45,z,.42,.4,.55,PAL['rock'],n=7,rings=3,jitter=.2,seed=595+int(z*10))
  m.blob(1.05,-.45,z,.42,.4,.55,PAL['rock_l'],n=7,rings=3,jitter=.2,seed=597+int(z*10))
  mossy(m,-.8,top-.35,z-.45,.3,599+int(z*10))
 # end abutments, lanterns, banners
 for z,y in [(4.85,.35),(-4.85,3.15)]:
  m.box(0,y,z,2.9,.9,1.0,PAL['stone2']); m.box(0,y+.5,z,2.6,.18,.9,PAL['stone3'])
 for t in (0.,.5,1.):
  z=4.6-9.2*t; y=deck_y(t)
  for x in (-1.08,1.08):
   m.box(x,y+1.45,z,.2,.28,.2,PAL['lantern']); m.frustum(x,z,y+1.59,y+1.78,.18,.03,6,PAL['roof_d'])
 for x in (-1.22,1.22):
  m.box(x,deck_y(.5)+.15,0,.05,.95,.34,PAL['banner']); m.octa(x,deck_y(.5)+.35,-.2,.08,PAL['gold'],ry=.1)
 return m
def cairn():
 m=Mesh("bridge_cairn_h"); r=random.Random(601)
 y=.12
 for i,(rad,h) in enumerate([(.52,.26),(.44,.24),(.36,.22),(.28,.2),(.2,.18)]):
  m.blob(r.uniform(-.05,.05),y,r.uniform(-.05,.05),rad,h,rad*.85,
   [PAL['stone2'],PAL['stone1'],PAL['rock_l'],PAL['stone3'],PAL['stone1']][i],n=8,rings=3,jitter=.18,seed=601+i)
  y+=h*1.25
 m.frustum(0,0,y-.05,y+.55,.035,.03,6,PAL['timber'])
 m.box(.22,y+.38,0,.46,.26,.04,PAL['banner']); m.octa(.22,y+.38,-.04,.07,PAL['gold'],ry=.09)
 mossy(m,-.4,.16,.3,.24,610)
 for i in range(5): m.blade(math.cos(i*1.26)*.62,math.sin(i*1.26)*.5,.36,.05,PAL['leaf1'],lean=.4,ang=i*1.26)
 return m
def signpost():
 m=Mesh("bridge_signpost_i")
 m.blob(0,.1,0,.42,.16,.38,PAL['stone2'],n=7,rings=2,seed=621)
 m.frustum(0,0,0,1.95,.09,.07,7,PAL['timber'],leanx=.04)
 m.box(.42,1.68,0,.95,.24,.07,PAL['timber'],rot=.12); m.box(-.4,1.38,0,.88,.22,.07,PAL['timber_d'],rot=-.1)
 m.octa(.92,1.68,0,.11,PAL['timber'],ry=.12); m.octa(-.88,1.38,0,.1,PAL['timber_d'],ry=.11)
 for i,x in enumerate((.22,.48,.7)): m.box(x,1.68,-.05,.14,.05,.02,PAL['cream'],rot=.12)
 for i,x in enumerate((-.62,-.38,-.16)): m.box(x,1.38,-.05,.12,.05,.02,PAL['cream'],rot=-.1)
 m.box(.3,1.98,0,.5,.06,.06,PAL['timber_d']); m.box(.52,1.78,0,.16,.22,.16,PAL['lantern'])
 m.frustum(.52,0,1.89,2.03,.14,.03,6,PAL['roof_d'])
 mossy(m,-.3,.12,.25,.22,622)
 return m
def rope_fence():
 m=Mesh("bridge_rope_fence_j")  # 2.6m run along x
 tops=[]
 for x in (-1.3,0,1.3):
  m.frustum(x,0,0,.95,.07,.055,7,PAL['timber'],leanx=.03 if x==0 else 0)
  m.blob(x,.07,0,.2,.09,.18,PAL['stone2'],n=6,rings=2,seed=631+int(x*10))
  tops.append((x+(.03 if x==0 else 0),.92,0))
 for a,b in [(tops[0],tops[1]),(tops[1],tops[2])]:
  prev=None
  for i in range(7):
   t=i/6; p=(a[0]+(b[0]-a[0])*t,a[1]-.22*math.sin(math.pi*t),0)
   if prev: m.tube(prev,p,.032,PAL['dry'],n=5)
   prev=p
  prev=None
  for i in range(7):
   t=i/6; p=(a[0]+(b[0]-a[0])*t,.52-.14*math.sin(math.pi*t),0)
   if prev: m.tube(prev,p,.026,PAL['dirt'],n=5)
   prev=p
 return m
def retaining_wall():
 m=Mesh("bridge_retaining_wall_k"); r=random.Random(641)
 for row in range(3):
  y=.22+row*.34; x=-1.25+(.22 if row%2 else 0)
  while x<1.2:
   w=r.uniform(.42,.62)
   m.box(x+w/2,y,r.uniform(-.05,.05)-row*.07,w-.05,.32,.5,
    [PAL['stone1'],PAL['stone2'],PAL['rock_l'],PAL['stone3']][(row+int(x*3))%4],rot=r.uniform(-.04,.04))
   x+=w
 for i in range(7):
  x=-1.2+i*.4+r.uniform(-.08,.08); m.blob(x,1.12,-.18,r.uniform(.16,.26),.12,.2,PAL['stone3'],n=7,rings=2,seed=650+i)
 mossy(m,-.8,.95,-.3,.3,660); mossy(m,.7,.6,-.32,.26,661); mossy(m,.1,1.18,-.2,.24,662)
 return m
def lantern_post():
 m=Mesh("bridge_lantern_post_l")
 m.blob(0,.1,0,.34,.15,.3,PAL['stone2'],n=7,rings=2,seed=671)
 m.frustum(0,0,0,1.85,.08,.06,7,PAL['timber_d'])
 m.box(0,1.92,0,.44,.08,.44,PAL['timber'])
 m.box(0,1.66,0,.3,.42,.3,PAL['lantern'])
 for x in (-.17,.17):
  for z in (-.17,.17): m.box(x,1.66,z,.05,.46,.05,PAL['timber_d'])
 m.frustum(0,0,1.92,2.22,.34,.04,6,PAL['roof_d'])
 m.octa(0,2.3,0,.06,PAL['gold'],ry=.08)
 mossy(m,.24,.12,.18,.18,672)
 return m
def steps():
 m=Mesh("bridge_steps_m"); r=random.Random(681)
 for i in range(5):
  z=.85-i*.42; y=.12+i*.19
  m.box(r.uniform(-.06,.06),y,z,1.5-i*.06,.24,.5,[PAL['stone1'],PAL['stone3'],PAL['stone2']][i%3],rot=r.uniform(-.03,.03))
  mossy(m,-.72,y+.1,z,.2,685+i)
 for x in (-.95,.95):
  m.blob(x,.3,.5,.34,.42,.6,PAL['rock'],n=7,rings=3,jitter=.2,seed=690+int(x*10))
 return m
# ---------- switchback terrain ----------
WAY=[(0,6.2,0.0),(.2,4.9,.35),(0,2.0,1.25),(0,-1.0,2.35),(-.2,-4.9,3.35),(0,-6.4,3.7)]
def seg_dist(px,pz,a,b):
 ax,az,ah=a; bx,bz,bh=b; dx,dz=bx-ax,bz-az; L=dx*dx+dz*dz
 t=0 if L==0 else max(0,min(1,((px-ax)*dx+(pz-az)*dz)/L))
 return math.hypot(px-(ax+dx*t),pz-(az+dz*t)),ah+(bh-ah)*t
def path_info(x,z):
 best=(1e9,0)
 for i in range(len(WAY)-1):
  d,h=seg_dist(x,z,WAY[i],WAY[i+1])
  if d<best[0]: best=(d,h)
 return best
def smooth(a,b,x):
 t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def ground_h(x,z):
 # high back terrace -> gorge -> low front bank; organic, no slab/checker
 h=3.7*smooth(1.8,-3.2,z) if z<1.8 else 0.0
 h+=.55*smooth(4.5,7.5,z)                      # gentle front rise to camera edge
 h-=1.55*math.exp(-((z-.55)/1.05)**2)          # river gorge
 h+=min(1.3,max(0,abs(x)-6.5)**1.5*.22)        # side hills
 h+=min(1.4,max(0,-z-5.2)**1.4*.4)             # back rise
 h+=.12*math.sin(x*1.05+z*.75)*math.sin(z*1.25-x*.5)
 d,ph=path_info(x,z)
 # flatten only on banks (bridge itself spans gorge), keep gorge carved at centre
 bank=smooth(.2,1.6,abs(z-.55))
 return ph+(h-ph)*smooth(.9,2.4,d) if bank>.55 else h
def ground_mesh():
 m=Mesh("bridge_ground_switchback"); r=random.Random(701)
 xs=[-11.5+.5*i for i in range(47)]; zs=[-8+.5*i for i in range(31)]
 H={(x,z):ground_h(x,z) for x in xs for z in zs}
 for zi in range(len(zs)-1):
  for xi in range(len(xs)-1):
   x,z=xs[xi],zs[zi]; cx,cz=x+.25,z+.25; ch=ground_h(cx,cz); d,ph=path_info(cx,cz)
   vv=.5+.5*math.sin(cx*.55+cz*.8)*math.sin(cz*.6-cx*.42)
   base=shade(PAL['ground'],.93+.1*vv)
   if vv>.86: base=shade(PAL['ground_l'],.98)
   if vv<.14: base=shade(PAL['ground_d'],1.02)
   base=mix(base,PAL['dry'],smooth(2.8,4.4,ch)*.3)
   base=mix(base,PAL['rock'],smooth(4.6,6.2,ch)*.65)
   if ch<.35 and abs(cz-.55)<1.7: base=mix(PAL['rock'],PAL['moss_d'],.25+.35*vv)  # gorge walls
   if abs(cz-.55)<.95: base=mix(PAL['water'],PAL['ground_d'],.2+.3*vv)           # river
   if d<.95 and abs(cz-.55)>1.25: base=shade(PAL['path'],.93+.1*vv)
   elif d<1.35 and abs(cz-.55)>1.25: base=mix(base,PAL['dirt'],.65)
   m.quad((x,H[(x,z)],z),(xs[xi+1],H[(xs[xi+1],z)],z),
          (xs[xi+1],H[(xs[xi+1],zs[zi+1])],zs[zi+1]),(x,H[(x,zs[zi+1])],zs[zi+1]),
          shade(base,.99+.02*r.random()))
 return m
NEW=[cliff("bridge_cliff_a",501,3.4,1.5),cliff("bridge_cliff_b",541,2.6,1.15),boulder(),
     pine_tall(),pine_wind(),shrine(),bridge(),cairn(),signpost(),rope_fence(),
     retaining_wall(),lantern_post(),steps(),ground_mesh()]
# ---------- GLB io ----------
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
 gltf={"asset":{"version":"2.0","generator":"m2_bridge1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
REUSED=[]; hashes={}
for fn in sorted(os.listdir(SRC)):
 if fn.endswith(".glb"):
  shutil.copyfile(os.path.join(SRC,fn),os.path.join(OUT,fn)); REUSED.append(read_glb(os.path.join(SRC,fn)))
  hashes[fn]=hashlib.sha256(open(os.path.join(SRC,fn),"rb").read()).hexdigest()[:12]
assert len(REUSED)==30
ALL=REUSED+NEW; by={m.name:m for m in ALL}
# ---------- placements (y from terrain) ----------
P=[]
def add(n,x,z,sc=1.,rot=0.,y=None):
 P.append((n,x,ground_h(x,z) if y is None else y,z,sc,rot))
add("bridge_ground_switchback",0,0,1,0,y=0)
add("bridge_bridge_g",0,.55,1.,0,y=-.55)                 # hero tall bridge over gorge
add("bridge_shrine_f",-3.6,-4.7,1.0,math.pi)              # high-bank shrine
add("bridge_cliff_a",3.4,-5.3,.95,-.4)                   # high-bank cliff / gate rock
# cliffs gorge walls + sides + back
for n,x,z,sc,rot in [("bridge_cliff_a",-6.8,-3.6,1.0,.5),("bridge_cliff_a",6.9,-3.8,1.05,-.4),
 ("bridge_cliff_b",-5.4,-.7,.95,.9),("bridge_cliff_b",5.5,-.9,1.0,-.8),
 ("bridge_cliff_b",-6.4,2.2,.85,1.1),("bridge_cliff_b",6.5,2.0,.85,-1.0),
 ("bridge_cliff_b",-3.9,-1.5,.7,.3),("bridge_cliff_b",4.0,-1.7,.72,-.3),
 ("bridge_boulder_c",-4.6,3.4,1.1,.7),("bridge_boulder_c",4.7,3.2,1.,2.1),
 ("bridge_boulder_c",-5.8,-2.6,.95,1.6),("bridge_boulder_c",5.9,-2.8,1.05,.2),
 ("bridge_boulder_c",-2.7,.6,.9,1.0),("bridge_boulder_c",2.8,.4,.85,2.4)]:
 add(n,x,z,sc,rot,y=ground_h(x,z)-.25)
r=random.Random(801)
pine_spots=[(-8.2,-4.8),(-6.2,-5.4),(-1.8,-5.8),(1.9,-5.8),(6.4,-5.4),(8.3,-4.6),
 (-8.4,-2.4),(-7.8,.2),(-8.3,3.0),(8.4,-2.2),(7.9,.4),(8.4,3.2),
 (-5.9,-4.2),(6.0,-4.3),(-7.0,4.6),(7.1,4.8),(-4.9,-5.6),(5.0,-5.7)]
for i,(x,z) in enumerate(pine_spots):
 add("bridge_pine_tall_d" if i%3 else "env_tree_pine_b",x,z,r.uniform(.78,.98),r.uniform(0,6.28))
for x,z,rot in [(-4.4,-3.4,.4),(4.5,-3.6,2.6),(-4.2,2.6,1.2),(4.3,2.8,3.4),(-2.5,-4.4,.9),(2.6,-4.6,2.2)]:
 add("bridge_pine_wind_e",x,z,.9,rot)
for n,x,z,sc,rot in [("env_tree_oak_a",-5.6,4.9,.95,1.1),("env_tree_round_d",5.7,5.0,.95,2.0),
 ("env_tree_birch_c",-3.3,5.2,.85,.6),("env_tree_oak_a",3.5,5.3,.85,1.8),
 ("env_tree_round_d",-6.8,-5.0,.9,.4),("env_tree_oak_a",6.9,-5.1,.9,1.4)]:
 add(n,x,z,sc,rot)
# approach furniture both banks
for x,z,rot in [(-1.9,5.0,.4),(2.0,4.2,-.5),(-2.1,-4.6,.8),(2.2,-4.8,-.9)]:
 add("bridge_cairn_h",x,z,1.,rot)
for x,z,rot in [(1.7,5.6,3.0),(-1.8,4.0,2.7),(1.9,-4.3,3.4),(-2.4,-5.6,2.9)]:
 add("bridge_signpost_i",x,z,.95,rot)
for x,z in [(-1.6,5.9),(1.6,5.9),(-1.7,3.6),(1.7,-3.7),(-1.7,-3.7),(1.6,-5.9),(-1.6,-5.9)]:
 add("bridge_lantern_post_l",x,z,1.,0)
for x,z,rot in [(-2.6,4.4,.2),(2.7,-4.5,-.2),(-3.4,-3.9,.5),(3.5,4.3,-.4)]:
 add("bridge_steps_m",x,z,.9,rot)
for x,z,rot in [(-3.2,3.1,.25),(3.3,3.0,-.25),(-3.3,-2.9,.3),(3.4,-3.1,-.3),(-5.2,1.2,1.1),(5.3,1.0,-1.1)]:
 add("bridge_retaining_wall_k",x,z,1.,rot)
for x,z,rot in [(-2.2,2.7,.15),(2.3,2.6,-.15),(-2.3,-2.5,.12),(2.4,-2.7,-.12),(0,6.5,0)]:
 add("bridge_rope_fence_j",x,z,1.,rot)
scatter=[("env_bush_wide_c",-5.2,4.2),("env_bush_a",5.3,4.4),("env_bush_berry_b",-6.1,-1.4),
 ("env_bush_berry_b",6.2,-1.6),("env_fern_clump",-2.9,3.9),("env_fern_clump",3.0,3.8),
 ("env_fern_clump",-3.0,-3.6),("env_fern_clump",3.1,-3.8),("env_mushroom_cluster",-4.7,-4.6),
 ("env_mushroom_cluster",4.8,3.9),("env_stump",-4.0,5.4),("env_fallen_log",4.2,5.5),
 ("env_rock_tall_b",-6.6,4.0),("env_rock_a",6.7,3.9),("env_rock_flat_c",-4.1,-5.9),
 ("env_rock_a",4.2,-6.0),("env_leaf_litter",-2.6,5.8),("env_leaf_litter",2.7,-5.4),
 ("env_ground_moss",-2.2,3.3),("env_ground_moss",2.3,3.35),("env_ground_drygrass",-4.6,-5.2),
 ("env_ground_drygrass",4.7,-5.3),("env_ground_dirt",-5.4,5.7),("env_ground_dirt",5.5,5.8)]
for n,x,z in scatter: add(n,x,z,r.uniform(1.0,1.3),r.uniform(0,6.28))
# grass/flowers flanking approaches
for z in (6.0,5.0,4.0,3.2,-3.4,-4.4,-5.4,-6.2):
 for side in (-1,1):
  add("env_grass_dense_c" if side<0 else "env_grass_a",side*1.55,z,1.3,r.uniform(0,6.28))
  add(["env_flower_cream_a","env_flower_lilac_d","env_flower_rose_b","env_flower_gold_c"][(int(z*2)+ (side>0))%4],
      side*2.15,z+.3,1.35,r.uniform(0,6.28))
for z,side in [(5.5,-1),(4.5,1),(-4.0,-1),(-5.0,1)]:
 add("env_path_stones",side*.4,z,.85,side*.5)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles","bridge_ground_switchback"}
LANTERNS=[(x,ground_h(x,z)+1.78,z) for x,z in [(-1.6,5.9),(1.6,5.9),(-1.7,3.6),(1.7,-3.7),(-1.7,-3.7),(1.6,-5.9),(-1.6,-5.9)]]
LANTERNS+=[(-1.08,1.0,5.15),(1.08,1.0,5.15),(-1.08,2.45,.55),(1.08,2.45,.55),(-1.08,3.85,-4.05),(1.08,3.85,-4.05),(-3.1,ground_h(-3.1,-5.1)+2.0,-4.4)]
def render(W=480,H=270,night=False,scale=18.4,items=None,backdrop=True):
 img=Image.new("RGB",(W,H),(26,36,52) if night else (150,172,164)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.92-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
 if backdrop:
  sky=[(134,160,158),(144,170,166),(152,178,170)] if not night else [(20,30,48),(24,36,54),(28,42,60)]
  for i,c in enumerate(sky): dr.rectangle([0,i*18,W,(i+1)*18],fill=c)
  # distant snow-dusted peaks behind pass
  peaks=(96,112,104) if not night else (26,40,50)
  dr.polygon([(0,62),(55,16),(105,48),(165,8),(225,44),(290,14),(355,46),(420,20),(W,52),(W,78),(0,78)],fill=peaks)
  snow=(216,220,210) if not night else (70,84,96)
  for px,py in [(55,16),(165,8),(290,14),(420,20)]:
   dr.polygon([(px-13,py+13),(px,py),(px+13,py+13),(px+5,py+9),(px,py+13),(px-6,py+9)],fill=snow)
  pine=(58,80,60) if not night else (18,32,38); rr=random.Random(99)
  for x in range(-10,W+10,15):
   h=rr.uniform(16,30); base=72+rr.uniform(-3,4)
   dr.polygon([(x-8,base),(x,base-h),(x+8,base)],fill=pine)
   dr.polygon([(x-6,base-h*.45),(x,base-h*1.18),(x+6,base-h*.45)],fill=pine)
  if night:
   dr.ellipse([W-72,10,W-46,36],fill=(226,232,220,255)); dr.ellipse([W-79,6,W-53,32],fill=sky[0]+(255,))
 def sn(col,light):
  cc=shade(col,light*(.38 if night else 1.))
  if night: cc=tuple(min(1,cc[i]*[.7,.84,1.32][i]+[.012,.028,.07][i]) for i in range(3))
  return tuple(int(x*255) for x in cc)
 def draw(mesh,ox,oy,oz,sc,rot,collect):
  cr,sr=math.cos(rot),math.sin(rot)
  for a,b,c,col in mesh.tris:
   pts=[]
   for v in (a,b,c):
    x,z=v[0]*sc,v[2]*sc; pts.append(np.array([ox+x*cr-z*sr,oy+v[1]*sc,oz+x*sr+z*cr]))
   n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.])
   light=max(.36,.55+.55*max(0,n@np.array([-.45,.8,-.4]))); pr=[proj(p) for p in pts]
   collect.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],sn(col,light)))
 if items is None:
  for name,x,y,z,sc,rot in P:
   if name in FLAT: continue
   mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*.4*sc
   px,py,_=proj((x+rad*.35,y+.03,z+rad*.22)); rx,ry=rad*scale,rad*scale*.38
   dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(30,40,18,60 if not night else 42))
 tris=[]
 for name,x,y,z,sc,rot in (items if items is not None else P): draw(by[name],x,y,z,sc,rot,tris)
 for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
 if night and items is None:
  for x,y,z in LANTERNS:
   px,py,_=proj((x,y,z))
   for rad,a in [(26,9),(15,16),(7,38)]:
    dr.ellipse([px-rad,py-rad*.45,px+rad,py+rad*.45],fill=(255,176,92,a))
   dr.ellipse([px-2.5,py-2.5,px+2.5,py+2.5],fill=(255,226,172,255))
 return img
stats=[]
for m in ALL:
 p=os.path.join(OUT,m.name+".glb")
 if m in NEW: write_glb(m,p)
 chk=read_glb(p); assert len(chk.tris)==len(m.tris),m.name
 if m in REUSED:
  assert hashlib.sha256(open(p,"rb").read()).hexdigest()[:12]==hashes[m.name+".glb"],m.name
 mn,mx=m.bounds()
 stats.append(dict(name=m.name,tris=len(m.tris),size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
  min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p),
  origin="reused envkit2 verbatim" if m in REUSED else "new bridge1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,1440),(186,194,180)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
 mn,mx=m.bounds(); h=max(mx[1]-mn[1],.25); sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],.3),112/h)
 tile=render(W=192,H=158,scale=sc,items=[(m.name,0,-mn[1],0,1,.5)],backdrop=False)
 x0,y0=(i%6)*192,(i//6)*180; sheet.paste(tile,(x0,y0))
 dr.text((x0+5,y0+160),f"{i+1} {'NEW ' if m in NEW else ''}{m.name[:20]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","cliff","boulder","shrine","cairn","signpost","lantern_post","pine")) or s["name"] in ("env_stump","env_fallen_log") else ("walk_surface" if s["name"] in ("bridge_bridge_g","bridge_steps_m","bridge_ground_switchback") else "none_walkthrough"),
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] or "pine" in s["name"] else .75),3),"height_m":s["size_m"][1]},
 "anchors":{"crystal":[0,1.85,.1],"lantern_l":[-.85,1.86,-.75],"lantern_r":[.85,1.86,-.75]} if s["name"]=="bridge_shrine_f" else
  ({"lantern":[0,1.78,0]} if s["name"]=="bridge_lantern_post_l" else
  ({"deck_low":[0,.55,4.6],"deck_mid":[0,2.5,0],"deck_high":[0,3.4,-4.6],"lantern_mid_l":[-1.08,3.95,0]} if s["name"]=="bridge_bridge_g" else {})),
 "lod1":"halve blob rings/segments; drop moss/flowers/grass blades; pine tiers 4->2; cliff strata merge; terrain step .5->1.0",
 "y_sort":"base origin y=0 (terrain mesh world-baked, place at 0,0,0)"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"y":round(y,3),"z":round(z,3),"scale":round(sc,3),"rot":round(rot,3)} for n,x,y,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
shutil.copyfile(os.path.abspath(__file__),os.path.join(OUT,"m2_bridge1.py"))
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"total tris",sum(s['tris'] for s in stats))
