#!/usr/bin/env python3
"""M2 swamp1 candidate: swamp biome, Robert-K muted Cainos, QC75.
Dense calm water/reeds/dead trees/boardwalk/fog props. Python GLBs vertex
colours flat, metres +Y base y=0 facing -Z. No raw/spend/publish/push."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2swamp1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(bark=C("#5E4A38"),bark_d=C("#47362A"),bark_pale=C("#8A7A64"),cut=C("#C8B088"),
 leaf1=C("#5F7031"),leaf2=C("#71803A"),leaf3=C("#4E612E"),leaf4=C("#7E8A45"),moss=C("#6A7A3C"),
 moss_d=C("#57683A"),hang=C("#7A8A52"),reed=C("#7C8A48"),reed_d=C("#66743C"),cattail=C("#6B4A33"),
 rock=C("#8A8578"),rock_d=C("#767165"),mud=C("#7A6650"),mud_d=C("#66543F"),water=C("#557A6B"),
 water_l=C("#6E8F7A"),lily=C("#5E7A40"),lily_l=C("#718A4C"),flower=C("#D8C8C0"),flower_c=C("#C8A85A"),
 plank=C("#8A6F4E"),plank_d=C("#75593E"),plank_l=C("#9A7F5C"),rope=C("#B09A74"),lantern=C("#E8C98A"),
 roof=C("#7A5A44"),wall=C("#B8A888"),crystal=C("#7FB3A8"),crystal_l=C("#A8D8CC"),fog=C("#C4CCC0"),
 cream=C("#E4D8B8"),cap=C("#A9705F"),heron=C("#9AA4A8"),heron_d=C("#78848C"),beak=C("#C8A85A"))
class Mesh:
 def __init__(s,name): s.name=name; s.tris=[]
 def tri(s,a,b,c,col): s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
 def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
 def frustum(s,cx,cz,y0,y1,r0,r1,n,col,phase=0.,leanx=0.,leanz=0.):
  bot=[(cx+r0*math.cos(phase+2*math.pi*i/n),y0,cz+r0*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  top=[(cx+leanx+r1*math.cos(phase+2*math.pi*i/n),y1,cz+leanz+r1*math.sin(phase+2*math.pi*i/n)) for i in range(n)]
  for i in range(n):
   j=(i+1)%n; s.quad(bot[i],bot[j],top[j],top[i],shade(col,.88+.2*((i*37)%5)/4))
  if r1>.01:
   ctr=(cx+leanx,y1,cz+leanz)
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
 def limb(s,p0,p1,r0,r1,col,n=6):
  # tapered tube between points (branch/root/neck)
  p0=np.array(p0,float); p1=np.array(p1,float); ax=p1-p0; ax=ax/np.linalg.norm(ax)
  u=np.cross(ax,[0,1,0]);
  if np.linalg.norm(u)<.1: u=np.cross(ax,[1,0,0])
  u=u/np.linalg.norm(u); v=np.cross(ax,u)
  A=[tuple(p0+r0*(math.cos(2*math.pi*i/n)*u+math.sin(2*math.pi*i/n)*v)) for i in range(n)]
  B=[tuple(p1+r1*(math.cos(2*math.pi*i/n)*u+math.sin(2*math.pi*i/n)*v)) for i in range(n)]
  for i in range(n):
   j=(i+1)%n; s.quad(A[i],A[j],B[j],B[i],shade(col,.88+.2*((i*29)%4)/3))
  if r1>.015:
   for i in range(n): s.tri(B[i],B[(i+1)%n],tuple(p1+ax*r1*.8),shade(col,1.05))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]); return p.min(0),p.max(0)
def hang_moss(m,rng,cx,cy,cz,spread,count=9):
 for i in range(count):
  a=rng.uniform(0,6.28); d=rng.uniform(.2,spread)
  m.blade(cx+math.cos(a)*d,cz+math.sin(a)*d*.8,-rng.uniform(.55,1.05),.075,
   [PAL['hang'],PAL['moss'],PAL['leaf4']][i%3],lean=.22,ang=a,y0=cy+rng.uniform(-.1,.15))
def dead_tree_a():
 m=Mesh("swamp_dead_tree_a"); r=random.Random(11)
 m.frustum(0,0,-.15,2.5,.34,.17,8,PAL['bark'],leanx=.28)
 for a in (.3,2.2,4.1,5.4): m.blob(math.cos(a)*.42,.02,math.sin(a)*.42,.34,.12,.2,PAL['bark_d'],n=6,rings=3,seed=int(a*10)+3)
 for (y,dx,dz,ln) in [(1.7,-1.15,.25,1.3),(2.0,1.05,-.3,1.25),(2.35,-.75,-.45,1.0),(2.5,.85,.4,.95)]:
  base=(.28*y/2.5,y,0); tip=(base[0]+dx,y+ln*.62,dz)
  m.limb(base,tip,.11,.035,PAL['bark_pale'])
  m.limb(tip,(tip[0]+dx*.45,tip[1]+.42,tip[2]+.3),.035,.012,PAL['bark_pale'],n=5)
  m.limb(tip,(tip[0]+dx*.3,tip[1]+.3,tip[2]-.38),.03,.01,PAL['bark'],n=5)
 hang_moss(m,r,.1,2.35,0,1.15,11)
 m.blob(-.3,.55,.28,.3,.16,.22,PAL['moss'],n=6,rings=3,seed=15)
 return m
def dead_tree_b():
 m=Mesh("swamp_dead_tree_b"); r=random.Random(21)
 m.frustum(0,0,-.15,1.9,.27,.13,8,PAL['bark_d'],leanx=-.34,leanz=.1)
 for (y,dx,dz) in [(1.25,.95,.35),(1.55,-.85,-.3),(1.85,.55,-.5)]:
  base=(-.34*y/1.9,y,.1*y/1.9); tip=(base[0]+dx,y+.75,base[2]+dz)
  m.limb(base,tip,.09,.028,PAL['bark'])
  m.limb(tip,(tip[0]+dx*.5,tip[1]+.35,tip[2]-.25),.028,.01,PAL['bark_pale'],n=5)
 hang_moss(m,r,-.2,1.85,.05,.95,9)
 for i in range(5):
  a=r.uniform(0,6.28); m.octa(math.cos(a)*.3,r.uniform(.25,.8),math.sin(a)*.3,.07,PAL['cap'],ry=.04)
 return m
def mangrove():
 m=Mesh("swamp_mangrove_c"); r=random.Random(31)
 for i in range(7):
  a=2*math.pi*i/7+.3
  m.limb((math.cos(a)*.95,-.12,math.sin(a)*.8),(math.cos(a)*.22,1.05,math.sin(a)*.18),.07,.09,PAL['bark_d'])
 m.frustum(0,0,.85,2.15,.24,.15,8,PAL['bark'],leanx=.18)
 m.blob(.2,2.85,0,1.35,.8,1.1,PAL['leaf3'],seed=32)
 m.blob(-.75,2.5,.3,.85,.6,.72,PAL['leaf1'],seed=33)
 m.blob(1.05,2.55,-.25,.9,.62,.75,PAL['leaf2'],seed=34)
 hang_moss(m,r,.2,2.55,0,1.25,10)
 return m
def willow():
 m=Mesh("swamp_willow_d"); r=random.Random(41)
 m.frustum(0,0,-.15,2.0,.3,.18,8,PAL['bark'],leanx=-.2)
 m.blob(-.2,2.8,0,1.45,.72,1.18,PAL['leaf2'],seed=42)
 m.blob(-1.0,2.45,.35,.8,.55,.68,PAL['leaf4'],seed=43)
 for i in range(20):
  a=2*math.pi*i/20+r.uniform(-.1,.1); x=-.2+math.cos(a)*1.32; z=math.sin(a)*1.05
  m.blade(x,z,-r.uniform(1.15,1.75),.1,[PAL['leaf1'],PAL['leaf4'],PAL['hang']][i%3],lean=.3,ang=a,y0=2.72)
 return m
def reeds(name,seed,tall=1.35,count=17,cattails=5):
 m=Mesh(name); r=random.Random(seed)
 for i in range(count):
  a=r.uniform(0,6.28); d=r.uniform(.05,.52); x,z=math.cos(a)*d,math.sin(a)*d*.8
  h=tall*r.uniform(.72,1.12)
  m.blade(x,z,h,.045,[PAL['reed'],PAL['reed_d'],PAL['leaf4']][i%3],lean=r.uniform(.08,.3),ang=r.uniform(0,6.28),y0=-.08)
  if i<cattails:
   m.frustum(x,z,h*.62,h*.62+.34,.05,.042,6,PAL['cattail'])
 m.blob(0,-.02,0,.55,.09,.45,PAL['mud_d'],n=7,rings=2,seed=seed+2)
 return m
def lily_patch():
 m=Mesh("swamp_lily_patch"); r=random.Random(55)
 for i in range(9):
  a=r.uniform(0,6.28); d=r.uniform(.1,.95); x,z=math.cos(a)*d,math.sin(a)*d*.72; rr=r.uniform(.22,.4)
  m.blob(x,.015,z,rr,.028,rr*.85,PAL['lily'] if i%2 else PAL['lily_l'],n=8,rings=2,jitter=.18,seed=56+i)
 for x,z in [(-.45,.2),(.55,-.3)]:
  for k in range(5):
   a=2*math.pi*k/5; m.octa(x+math.cos(a)*.09,.1,z+math.sin(a)*.09,.075,PAL['flower'],ry=.05)
  m.octa(x,.13,z,.055,PAL['flower_c'],ry=.06)
 return m
def water_patch():
 m=Mesh("swamp_water_patch"); r=random.Random(61)
 # jittered faceted disc, organic edge
 rings=[(0.,1),(0.55,8),(1.1,12),(1.65,16)]
 pts=[]
 for rad,n in rings:
  ring=[]
  for i in range(n):
   a=2*math.pi*i/n; jr=rad*r.uniform(.86,1.12) if rad else 0
   ring.append((math.cos(a)*jr,.01+r.uniform(0,.018),math.sin(a)*jr*.72))
  pts.append(ring)
 for i in range(8): m.tri(pts[0][0],pts[1][i],pts[1][(i+1)%8],shade(PAL['water_l'],.95+.08*(i%3)/2))
 for k in (1,2):
  n0,n1=len(pts[k]),len(pts[k+1])
  for i in range(n1):
   j=int(i*n0/n1); j2=(j+1)%n0; i2=(i+1)%n1
   m.quad(pts[k][j],pts[k+1][i],pts[k+1][i2],pts[k][j2],shade(PAL['water'] if k==2 else PAL['water_l'],.9+.14*((i+k)%4)/3))
 for i in range(7):  # sparkle facets
  a=r.uniform(0,6.28); d=r.uniform(.3,1.3)
  m.octa(math.cos(a)*d,.035,math.sin(a)*d*.7,.14,PAL['water_l'],ry=.012)
 return m
def boardwalk_straight():
 m=Mesh("swamp_boardwalk_straight"); r=random.Random(71)
 for i in range(7):
  z=-1.35+i*.45
  m.box(r.uniform(-.02,.02),.62,z,1.5,.09,.4,[PAL['plank'],PAL['plank_l'],PAL['plank_d']][i%3],rot=r.uniform(-.02,.02))
 for x in (-.62,.62):
  m.box(x,.52,0,.14,.1,2.95,PAL['plank_d'])
  for z in (-1.3,0,1.3): m.frustum(x,z,-.25,.62,.085,.075,7,PAL['bark_d'])
 for x in (-.72,.72):
  for z in (-1.3,1.3): m.frustum(x,z,.62,1.32,.055,.045,6,PAL['bark'])
  m.limb((x,1.3,-1.3),(x,1.3,1.3),.04,.04,PAL['rope'],n=5)
  m.limb((x,1.02,-1.3),(x,.82,0),.028,.028,PAL['rope'],n=5)
  m.limb((x,.82,0),(x,1.02,1.3),.028,.028,PAL['rope'],n=5)
 return m
def boardwalk_corner():
 m=Mesh("swamp_boardwalk_corner"); r=random.Random(73)
 for i in range(4):
  m.box(-.68+i*.45,.62,-.68,0.4,.09,1.5,[PAL['plank'],PAL['plank_l']][i%2])
  m.box(.68,.62,-.23+i*.45,1.5,.09,.4,[PAL['plank_d'],PAL['plank']][i%2])
 for x,z in [(-1.25,-1.25),(-1.25,-.1),(.1,-1.25),(.1,.1),(1.25,-.1),(1.25,1.25),(.1,1.25)]:
  m.frustum(x,z,-.25,.62,.085,.075,7,PAL['bark_d'])
 for x,z in [(-1.35,-1.35),(1.35,-1.35),(1.35,1.35)]:
  m.frustum(x,z,.62,1.34,.055,.045,6,PAL['bark'])
 m.limb((-1.35,1.32,-1.35),(1.35,1.32,-1.35),.04,.04,PAL['rope'],n=5)
 m.limb((1.35,1.32,-1.35),(1.35,1.32,1.35),.04,.04,PAL['rope'],n=5)
 # lantern on corner post
 m.box(1.35,1.52,-1.35,.24,.3,.24,PAL['lantern']); m.frustum(1.35,-1.35,1.67,1.86,.22,.03,6,PAL['roof'])
 return m
def boardwalk_ramp():
 m=Mesh("swamp_boardwalk_ramp")
 for i in range(6):
  t=i/5; m.box(0,.18+t*.5,-1.15+i*.46,1.5,.09,.42,[PAL['plank'],PAL['plank_l'],PAL['plank_d']][i%3])
 for x in (-.62,.62):
  m.limb((x,.08,-1.35),(x,.6,1.35),.06,.06,PAL['plank_d'],n=6)
  for z,y in [(-1.2,.18),(0,.42),(1.2,.66)]: m.frustum(x,z,-.25,y,.08,.07,7,PAL['bark_d'])
 return m
def lantern_post():
 m=Mesh("swamp_lantern_post")
 m.frustum(0,0,-.2,1.75,.08,.06,7,PAL['bark_d'])
 m.limb((0,1.72,0),(.42,1.86,0),.04,.03,PAL['bark'])
 m.limb((.42,1.86,0),(.42,1.66,0),.018,.018,PAL['rope'],n=5)
 m.box(.42,1.48,0,.26,.34,.26,PAL['lantern']); m.frustum(.42,0,1.65,1.84,.24,.03,6,PAL['roof'])
 m.blob(0,.02,0,.3,.09,.26,PAL['moss_d'],n=6,rings=2,seed=79)
 return m
def stilt_hut():
 m=Mesh("swamp_stilt_hut")
 for x in (-1.15,1.15):
  for z in (-.85,.85): m.frustum(x,z,-.3,1.0,.11,.095,7,PAL['bark_d'])
 m.box(0,1.05,0,2.9,.14,2.2,PAL['plank'])
 m.box(0,1.95,.12,2.45,1.65,1.75,PAL['wall'])
 for x in (-1.22,1.22): m.box(x,1.95,-.72,.14,1.65,.14,PAL['bark_d'])
 m.box(0,2.82,-.72,2.6,.15,.15,PAL['bark_d'])
 # steep thatch roof: two slabs as boxes rotated in plan only -> stepped slabs
 # gable roof prism, ridge along X, shingle strips down both slopes
 for sgn in (-1,1):
  m.quad((-1.58,2.74,sgn*1.08),(1.58,2.74,sgn*1.08),(1.58,3.72,0),(-1.58,3.72,0),PAL['roof'] if sgn<0 else PAL['plank_d'])
  for k in range(3):
   t=.22+.26*k; y=3.72-t*.98+.035; z=sgn*(t*1.08)
   m.quad((-1.6,y,z),(1.6,y,z),(1.6,y-.09,z+sgn*.1),(-1.6,y-.09,z+sgn*.1),shade(PAL['roof'],.82+.12*k))
 for sx in (-1.24,1.24):
  m.tri((sx,2.76,-.88),(sx,2.76,.88),(sx,3.68,0),PAL['wall'])
 m.box(0,3.76,0,3.25,.14,.26,PAL['bark_d'])
 m.box(-.55,1.82,-.78,.62,1.35,.08,PAL['bark_d'])  # door front -Z
 m.box(.62,2.15,-.78,.55,.55,.08,PAL['lantern'])   # lit window
 m.box(.62,2.15,-.83,.07,.55,.04,PAL['bark_d']); m.box(.62,2.15,-.83,.55,.07,.04,PAL['bark_d'])
 for i in range(4): m.box(-.55,.88-i*.26,-1.25-i*.34,.8,.08,.34,PAL['plank'])
 m.box(1.45,1.35,-.6,.42,.5,.42,PAL['plank_d'])  # crate on deck
 m.frustum(-1.35,-.85,1.12,1.62,.2,.16,8,PAL['plank_d'])  # barrel
 hang_moss(m,random.Random(83),0,3.35,-.6,1.3,7)
 return m
def moss_rock():
 m=Mesh("swamp_moss_rock")
 m.blob(0,.34,0,.82,.48,.62,PAL['rock_d'],n=8,rings=4,jitter=.2,seed=87)
 m.blob(-.28,.68,.15,.52,.2,.42,PAL['moss'],n=7,rings=3,seed=88)
 m.blob(.45,.5,-.28,.36,.24,.3,PAL['leaf3'],n=7,rings=3,seed=89)
 for i,x in enumerate((-.5,-.15,.25)): m.octa(x,.82,.25-i*.2,.09,PAL['cap'],ry=.045)
 return m
def stump_shrooms():
 m=Mesh("swamp_stump_shrooms"); r=random.Random(91)
 m.frustum(0,0,-.1,.72,.42,.36,9,PAL['bark'])
 m.frustum(0,0,.72,.78,.36,.34,9,PAL['cut'])
 for a in (.5,2.6,4.4): m.blob(math.cos(a)*.48,.0,math.sin(a)*.48,.3,.1,.18,PAL['bark_d'],n=6,rings=2,seed=int(a*10))
 for i in range(8):
  a=r.uniform(0,6.28); x,z=math.cos(a)*r.uniform(.3,.48),math.sin(a)*r.uniform(.3,.48); y=r.uniform(.18,.68)
  m.frustum(x,z,y,y+.14,.035,.028,6,PAL['cream']); m.blob(x,y+.17,z,.11,.055,.11,PAL['cap'],n=6,rings=2,seed=92+i)
 m.blob(.25,.8,-.15,.24,.07,.2,PAL['moss'],n=6,rings=2,seed=99)
 return m
def fallen_log():
 m=Mesh("swamp_fallen_log")
 m.limb((-1.25,.28,0),(1.25,.22,.18),.27,.2,PAL['bark'],n=9)
 m.blob(-1.28,.28,0,.06,.24,.24,PAL['cut'],n=7,rings=3,seed=101)
 m.limb((.3,.42,.05),(.85,.95,-.3),.07,.025,PAL['bark_pale'])
 m.blob(-.5,.52,.05,.55,.13,.3,PAL['moss'],n=7,rings=3,seed=102)
 m.blob(.55,.46,.12,.42,.11,.26,PAL['moss_d'],n=7,rings=3,seed=103)
 for i,x in enumerate((-.85,-.2,.7)): m.octa(x,.6,.2,.09,PAL['cap'],ry=.04)
 return m
def heron():
 m=Mesh("swamp_heron")
 for x in (-.09,.09): m.limb((x,0,0),(x,.78,.02),.028,.035,PAL['heron_d'],n=5)
 m.blob(0,.95,.05,.24,.26,.52,PAL['heron'],n=8,rings=4,seed=107)
 m.blob(0,1.08,-.02,.2,.18,.42,PAL['heron_d'],n=7,rings=3,seed=108)  # wing
 m.limb((0,1.05,-.42),(0,1.5,-.62),.075,.055,PAL['heron'],n=7)  # S neck up
 m.limb((0,1.5,-.62),(0,1.62,-.8),.055,.045,PAL['heron'],n=7)
 m.blob(0,1.66,-.86,.09,.09,.15,PAL['heron'],n=6,rings=3,seed=109)
 m.limb((0,1.64,-.98),(0,1.58,-1.38),.035,.006,PAL['beak'],n=5)
 m.limb((0,1.02,.5),(0,.88,.92),.09,.02,PAL['heron_d'],n=6)  # tail
 return m
def fog_wisp():
 m=Mesh("swamp_fog_wisp")
 for cx,cy,cz,rx,sd in [(-.7,.32,0,.85,111),(0,.42,.15,1.05,112),(.75,.3,-.1,.8,113),(0,.6,-.2,.6,114)]:
  m.blob(cx,cy,cz,rx,.17,rx*.55,PAL['fog'],n=8,rings=3,jitter=.2,seed=sd)
 return m
def shrine_stone():
 m=Mesh("swamp_shrine_stone")
 m.box(0,.16,0,1.35,.32,.95,PAL['rock_d']); m.box(0,.4,0,1.05,.18,.72,PAL['rock'])
 m.frustum(0,-.1,.48,1.45,.3,.2,7,PAL['rock_d'],leanx=.06)
 m.blob(0,.62,.22,.42,.12,.3,PAL['moss'],n=6,rings=2,seed=117)
 m.octa(0,1.72,-.1,.2,PAL['crystal'],ry=.36); m.octa(0,1.72,-.1,.11,PAL['crystal_l'],ry=.24)
 for x in (-.62,.62):
  m.frustum(x,.38,0,.62,.05,.04,6,PAL['bark_d']); m.box(x,.74,.38,.18,.24,.18,PAL['lantern'])
 return m
def rowboat():
 m=Mesh("swamp_rowboat")
 # hull: tapered boxes stepped
 m.box(0,.3,0,.95,.42,2.5,PAL['plank_d'])
 m.box(0,.34,-1.45,.62,.38,.55,PAL['plank_d']); m.box(0,.38,-1.78,.3,.32,.4,PAL['plank'])
 m.box(0,.34,1.42,.72,.38,.5,PAL['plank_d'])
 m.box(0,.53,0,1.02,.08,2.6,PAL['plank'])
 m.box(0,.55,-.5,.8,.07,.34,PAL['plank_l']); m.box(0,.55,.55,.8,.07,.34,PAL['plank_l'])
 m.limb((.45,.6,.2),(1.35,.18,.75),.035,.025,PAL['plank_l'],n=5)  # oar
 m.box(1.42,.15,.8,.3,.04,.16,PAL['plank_l'],rot=.6)
 m.frustum(0,1.0,.55,.78,.17,.14,8,PAL['bark_d'])
 m.blob(-.2,.6,-1.0,.28,.09,.3,PAL['moss'],n=6,rings=2,seed=121)
 return m
NEW=[dead_tree_a(),dead_tree_b(),mangrove(),willow(),reeds("swamp_reeds_a",51,1.4,18,6),
 reeds("swamp_reeds_b",53,1.05,15,3),lily_patch(),water_patch(),boardwalk_straight(),
 boardwalk_corner(),boardwalk_ramp(),lantern_post(),stilt_hut(),moss_rock(),stump_shrooms(),
 fallen_log(),heron(),fog_wisp(),shrine_stone(),rowboat()]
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
 gltf={"asset":{"version":"2.0","generator":"m2_swamp1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
REUSE_NAMES=["env_bush_a","env_bush_berry_b","env_grass_dense_c","env_grass_tall_b","env_fern_clump","env_mushroom_cluster","env_flower_cream_a","env_flower_lilac_d"]
REUSED=[]
for n in REUSE_NAMES:
 src=os.path.join(SRC,n+".glb")
 if os.path.exists(src):
  shutil.copyfile(src,os.path.join(OUT,n+".glb")); REUSED.append(read_glb(src))
ALL=REUSED+NEW; by={m.name:m for m in ALL}
def bw_x(z): return 1.15*math.sin(z*.42)-.3   # boardwalk S-curve centre
def build_ground():
 g=Mesh("ground"); r=random.Random(7); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.42; v=-13.
 while v<4.2:
  u=-11.5
  while u<11.5:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.5+cz*.75+1.7)*math.sin(cz*.55-cx*.32)
   vv2=.5+.5*math.sin(cx*1.15-cz*.6)*math.sin(cz*1.3+cx*.45)
   # mostly water, mud/moss islands where noise high, banks at edges/back
   base=tuple(PAL['water'][i]+(PAL['water_l'][i]-PAL['water'][i])*vv for i in range(3))
   base=shade(base,.94+.1*vv2)
   if vv>.78: base=shade(PAL['moss_d'],.98+.1*vv2)
   elif vv>.7: base=shade(PAL['mud'],.96+.08*vv2)
   if cz<-6.4 or abs(cx)>9.4: base=shade(PAL['moss_d'] if vv>.4 else PAL['mud'],1.0+.08*vv2)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.):
 if n in by: P.append((n,x,z,sc,rot))
# boardwalk S-curve foreground -> hut/shrine back-left
for z in (3.6,1.15,-1.3):
 add("swamp_boardwalk_straight",bw_x(z),z,1.,math.atan(1.15*.42*math.cos(z*.42)))
add("swamp_boardwalk_corner",bw_x(-3.1),-3.1,1.,.35)
add("swamp_boardwalk_ramp",bw_x(5.3),5.3,1.,math.atan(1.15*.42*math.cos(5.3*.42))+3.14)
add("swamp_stilt_hut",-5.0,-3.1,1.08,-.55)
add("swamp_shrine_stone",2.9,-3.3,1.35,-.2)
add("swamp_rowboat",3.6,-.6,1.,.7); add("swamp_heron",2.55,.75,1.,-.5)
for z,side in [(2.6,-1),(1.9,1),(.4,-1),(-.3,1),(-1.9,-1),(-2.5,1)]:
 add("swamp_lantern_post",bw_x(z)+side*1.05,z,1.,0 if side>0 else 3.14)
# back + side dead-tree / mangrove / willow wall (dense, calm centre water)
for n,x,z,sc,rot in [("swamp_dead_tree_a",-7.6,-3.4,1.15,.4),("swamp_mangrove_c",-5.9,-3.9,1.05,1.2),
 ("swamp_willow_d",-2.6,-4.0,1.05,2.),("swamp_dead_tree_b",-.6,-3.8,1.1,.8),("swamp_mangrove_c",1.4,-4.1,1.,2.4),
 ("swamp_dead_tree_a",4.9,-3.7,1.1,2.1),("swamp_willow_d",7.0,-3.5,1.,.6),("swamp_dead_tree_b",8.6,-2.8,1.05,1.6),
 ("swamp_mangrove_c",-8.5,-1.5,1.,.9),("swamp_dead_tree_b",-7.4,.2,1.,2.5),("swamp_willow_d",8.4,-.9,.95,1.9),
 ("swamp_dead_tree_a",8.0,1.1,.95,.3),("swamp_dead_tree_b",-6.4,-5.6,1.,.5),("swamp_mangrove_c",-3.4,-5.8,.95,1.7),
 ("swamp_dead_tree_a",.2,-5.9,1.,2.8),("swamp_willow_d",3.8,-5.7,.95,1.1),("swamp_dead_tree_b",6.8,-5.5,1.,2.2)]:
 add(n,x,z,sc,rot)
# reeds / lily / water clusters flanking boardwalk + open water
for z,side in [(3.9,-1),(3.2,1),(2.2,-1),(1.5,1),(.7,-1),(0,1),(-.9,-1),(-1.6,1),(-2.6,-1),(-3.3,1)]:
 x=bw_x(z)+side*1.55
 add("swamp_reeds_a" if side<0 else "swamp_reeds_b",x,z,1.0,abs(z)*1.3)
 add("swamp_lily_patch",x+side*1.15,z+.45,1.1,z)
for n,x,z,sc,rot in [("swamp_reeds_a",-4.4,.9,1.2,.7),("swamp_reeds_b",-5.6,-.6,1.15,1.9),
 ("swamp_lily_patch",-3.6,2.1,1.25,.4),("swamp_water_patch",-4.9,1.7,1.2,.3),
 ("swamp_reeds_a",5.3,1.9,1.2,2.3),("swamp_lily_patch",4.7,3.1,1.2,1.2),("swamp_water_patch",5.9,.4,1.15,.9),
 ("swamp_moss_rock",-3.3,-1.2,1.1,.8),("swamp_moss_rock",4.6,-2.1,1.,2.),("swamp_stump_shrooms",-2.5,.4,1.1,.5),
 ("swamp_fallen_log",-4.2,3.3,1.,.45),("swamp_fallen_log",6.1,2.9,.95,-.5),
 ("swamp_stump_shrooms",5.6,-1.3,1.,1.8),("swamp_heron",-5.9,2.3,.9,.9),
 ("env_bush_berry_b",-6.6,-2.2,1.15,1.1),("env_bush_a",6.7,-2.4,1.15,.4),
 ("env_fern_clump",-2.1,-2.8,1.25,.7),("env_fern_clump",1.9,-2.6,1.25,2.),
 ("env_mushroom_cluster",-3.9,-1.9,1.2,0),("env_grass_dense_c",-6.1,.9,1.4,.6),
 ("env_grass_tall_b",6.4,.8,1.4,.2),("env_flower_cream_a",-2.9,1.6,1.35,.9),
 ("env_flower_lilac_d",3.2,2.2,1.35,1.7),("swamp_reeds_b",-7.2,2.6,1.15,.3),
 ("swamp_reeds_a",7.4,3.4,1.15,1.4),("swamp_lily_patch",-6.8,3.8,1.15,.8),
 ("swamp_lily_patch",.9,4.3,1.1,.2),("swamp_reeds_b",-1.9,4.5,1.1,2.1)]:
 add(n,x,z,sc,rot)
# fog wisps low over water (proof also adds translucent fog bands)
for x,z,sc,rot in [(-4.5,-.2,1.6,.3),(3.9,-1.6,1.8,.9),(-1.5,-3.0,1.7,.1),(5.8,1.2,1.5,1.6),(-6.2,1.6,1.5,.6),(1.2,2.9,1.4,.4)]:
 add("swamp_fog_wisp",x,z,sc,rot)
FLAT={"swamp_lily_patch","swamp_water_patch","swamp_fog_wisp"}
def render(W=480,H=270,night=False,scale=24.5,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(26,38,50) if night else (150,172,162)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.82-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
 if backdrop:
  sky=[(134,160,156),(144,170,164),(152,178,170)] if not night else [(20,30,48),(24,36,54),(28,42,60)]
  for i,c in enumerate(sky): dr.rectangle([0,i*20,W,(i+1)*20],fill=c)
  hill=(76,98,80) if not night else (24,38,46)
  dr.polygon([(0,52),(80,30),(170,44),(260,24),(350,42),(430,28),(W,46),(W,72),(0,72)],fill=hill)
  pine=(58,80,60) if not night else (18,32,38); r=random.Random(99)
  for x in range(-10,W+10,14):
   h=r.uniform(16,32); base=66+r.uniform(-3,4)
   dr.polygon([(x-8,base),(x,base-h),(x+8,base)],fill=pine)
   dr.polygon([(x-6,base-h*.45),(x,base-h*1.18),(x+6,base-h*.45)],fill=pine)
 def sn(col,light):
  cc=shade(col,light*(.38 if night else 1.))
  if night: cc=tuple(min(1,cc[i]*[.7,.86,1.32][i]+[.012,.028,.07][i]) for i in range(3))
  return tuple(int(x*255) for x in cc)
 def draw(mesh,ox,oz,sc,rot,collect,alpha=255):
  cr,sr=math.cos(rot),math.sin(rot)
  for a,b,c,col in mesh.tris:
   pts=[]
   for v in (a,b,c):
    x,z=v[0]*sc,v[2]*sc; pts.append(np.array([ox+x*cr-z*sr,v[1]*sc,oz+x*sr+z*cr]))
   n=np.cross(pts[1]-pts[0],pts[2]-pts[0]); ln=np.linalg.norm(n); n=n/ln if ln>1e-9 else np.array([0,1,0.])
   light=max(.36,.55+.55*max(0,n@np.array([-.45,.8,-.4]))); pr=[proj(p) for p in pts]
   collect.append((sum(p[2] for p in pr)/3,[p[:2] for p in pr],sn(col,light)+(alpha,)))
 if ground:
  tris=[]; draw(build_ground(),0,0,1,0,tris)
  for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
  for name,x,z,sc,rot in P:
   if name in FLAT: continue
   mn,mx=by[name].bounds(); rad=max(mx[0]-mn[0],mx[2]-mn[2])*.42*sc
   px,py,_=proj((x+rad*.35,.02,z+rad*.22)); rx,ry=rad*scale,rad*scale*.4
   dr.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(26,38,30,60 if not night else 42))
 tris=[]
 for name,x,z,sc,rot in (items if items is not None else P):
  draw(by[name],x,z,sc,rot,tris,alpha=13 if name=="swamp_fog_wisp" else 255)
 for _,pts,cc in sorted(tris,key=lambda t:t[0]): dr.polygon(pts,fill=cc)
 if ground:
  # translucent fog bands drifting over water
  r=random.Random(5)
  for fy,fw,a in [(96,150,16),(128,210,12),(168,260,9),(214,320,7)]:
   for k in range(3):
    fx=r.uniform(30,W-30)
    dr.ellipse([fx-fw/2,fy-9,fx+fw/2,fy+9],fill=(196,206,198,a if not night else a//2))
 if night:
  for z,side in [(2.6,-1),(1.9,1),(.4,-1),(-.3,1),(-1.9,-1),(-2.5,1)]:
   px,py,_=proj((bw_x(z)+side*1.05+(.42 if side>0 else -.42),1.48,z))
   for rr,a in [(34,15),(20,25),(9,45)]:
    dr.ellipse([px-rr,py-rr*.45,px+rr,py+rr*.45],fill=(255,176,92,a))
   dr.ellipse([px-2.5,py-2.5,px+2.5,py+2.5],fill=(255,224,170,255))
  px,py,_=proj((-4.6+ .8,2.7,-2.9)); dr.ellipse([px-16,py-8,px+16,py+8],fill=(255,190,110,36))
  px,py,_=proj((2.9,2.3,-3.3)); dr.ellipse([px-8,py-8,px+8,py+8],fill=(168,216,204,90))
  r=random.Random(17)  # fireflies
  for i in range(26):
   fx,fy=r.uniform(20,W-20),r.uniform(90,H-30)
   dr.ellipse([fx-1.3,fy-1.3,fx+1.3,fy+1.3],fill=(216,232,150,190))
 return img
stats=[]
for m in ALL:
 p=os.path.join(OUT,m.name+".glb")
 if m in NEW: write_glb(m,p)
 chk=read_glb(p); assert len(chk.tris)==len(m.tris),m.name
 mn,mx=m.bounds()
 stats.append(dict(name=m.name,tris=len(m.tris),size_m=[round(float(mx[i]-mn[i]),3) for i in range(3)],
  min_y=round(float(mn[1]),4),file=m.name+".glb",bytes=os.path.getsize(p),
  origin="reused envkit2 verbatim" if m in REUSED else "new swamp1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,900),(186,196,182)); dr=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: font=ImageFont.load_default()
for i,m in enumerate(ALL):
 mn,mx=m.bounds(); h=max(mx[1],.25); sc=min(150/max(mx[0]-mn[0],mx[2]-mn[2],.3),116/h)
 tile=render(W=192,H=158,scale=sc,items=[(m.name,0,0,1,.5)],ground=False,backdrop=False)
 x0,y0=(i%6)*192,(i//6)*180; sheet.paste(tile,(x0,y0))
 dr.text((x0+5,y0+160),f"{i+1} {'NEW ' if m in NEW else ''}{m.name[:20]} {len(m.tris)}t",fill=(40,36,28),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={s["name"]:{"footprint_m":[s["size_m"][0],s["size_m"][2]],"height_m":s["size_m"][1],
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","mangrove","willow","rock","hut","shrine","stump","log","lantern")) else ("walk_surface_deck_y0.66" if "boardwalk" in s["name"] else "none_walkthrough"),
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.3 if any(k in s["name"] for k in ("tree","willow")) else .7),3),"height_m":s["size_m"][1]},
 "anchors":({"lantern":[.42,1.48,0]} if s["name"]=="swamp_lantern_post" else
  {"door":[-.55,1.82,-.78],"window_light":[.62,2.15,-.78],"deck_y":1.12} if s["name"]=="swamp_stilt_hut" else
  {"crystal":[0,1.72,-.1]} if s["name"]=="swamp_shrine_stone" else
  {"lantern":[1.35,1.52,-1.35]} if s["name"]=="swamp_boardwalk_corner" else {}),
 "lod1":"halve blob rings/segments; drop moss blades/cattails/lily sparkle; reeds -> crossed cards; fog -> billboard",
 "y_sort":"base origin y=0 (posts/roots extend below for submerged placement)"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":sc,"rot":round(rot,3)} for n,x,z,sc,rot in P],open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"reused",len(REUSED),"total tris",sum(s['tris'] for s in stats))
