#!/usr/bin/env python3
"""M2 heightkit1: Briarford terrain-height integration kit (Ch1).
Organic terraces/retaining/stairs/ramps/cliff facets/raised foundations/
bridge abutments/switchback path. NO grey slab/checker/flat bands.
Python GLBs vertex colours flat, metres +Y base y=0 front -Z. Candidate."""
import json,math,os,random,struct,zipfile,hashlib,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2heightkit1");os.makedirs(OUT,exist_ok=True)
def C(h):return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def sh(c,f):return tuple(min(1,max(0,x*f)) for x in c)
def mix(a,b,t):return tuple(a[i]*(1-t)+b[i]*t for i in range(3))
P=dict(grass=C("#72751B"),grass2=C("#7E8138"),grass3=C("#5F6620"),moss=C("#6A7A3C"),
 dry=C("#8A8448"),path=C("#7C7B6E"),path2=C("#939189"),dirt=C("#6B4A33"),dirt2=C("#7A5A3E"),
 soil=C("#54382A"),rock=C("#8A8578"),rock2=C("#767165"),rock3=C("#5F554C"),rock4=C("#94928B"),
 warm=C("#7D6A55"),wood=C("#7A5A3E"),wood2=C("#5E4230"),leaf=C("#5E7028"),leaf2=C("#71803A"),
 cream=C("#C9BBA0"),roof=C("#6E4A3A"))
class Mesh:
 def __init__(s,n):s.name=n;s.tris=[]
 def tri(s,a,b,c,col):s.tris.append((np.array(a,float),np.array(b,float),np.array(c,float),col))
 def quad(s,a,b,c,d,col):s.tri(a,b,c,col);s.tri(a,c,d,col)
 def octa(s,cx,cy,cz,rx,ry,rz,col,rot=0):
  cr,sr=math.cos(rot),math.sin(rot);t=(cx,cy+ry,cz);b=(cx,cy-ry,cz)
  eq=[(cx+rx*cr,cy,cz+rx*sr),(cx-rz*sr,cy,cz+rz*cr),(cx-rx*cr,cy,cz-rx*sr),(cx+rz*sr,cy,cz-rz*cr)]
  for i in range(4):s.tri(eq[i],eq[(i+1)%4],t,sh(col,1.06));s.tri(eq[(i+1)%4],eq[i],b,sh(col,0.8))
 def box(s,cx,cy,cz,hx,hy,hz,col,rot=0,bev=0.0):
  # bevelled box: inset top face
  cr,sr=math.cos(rot),math.sin(rot)
  def pt(x,y,z):return (cx+x*cr-z*sr,cy+y,cz+x*sr+z*cr)
  b=[pt(-hx,-hy,-hz),pt(hx,-hy,-hz),pt(hx,-hy,hz),pt(-hx,-hy,hz)]
  k=1-bev
  t=[pt(-hx*k,hy,-hz*k),pt(hx*k,hy,-hz*k),pt(hx*k,hy,hz*k),pt(-hx*k,hy,hz*k)]
  for i in range(4):s.quad(b[i],b[(i+1)%4],t[(i+1)%4],t[i],sh(col,0.92+0.04*(i%2)))
  s.quad(t[3],t[2],t[1],t[0],sh(col,1.07))
 def bounds(s):
  p=np.array([v for t in s.tris for v in t[:3]]);return p.min(0),p.max(0)

def stone_course(m,rnd,x0,x1,y0,y1,zf,zb,cols):
 """irregular stone blocks along x between y0..y1, front zf back zb"""
 x=x0
 while x<x1-0.05:
  w=min(rnd.uniform(0.28,0.55),x1-x);j=rnd.uniform(-0.02,0.02)
  m.box(x+w/2,(y0+y1)/2,(zf+zb)/2+j,w/2-0.015,(y1-y0)/2-0.012,(zb-zf)/2,
        sh(rnd.choice(cols),rnd.uniform(0.9,1.07)),bev=0.08)
  x+=w

def terrace(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed);N=7 if lod else 13
 levels=[(2.3,0.4),(1.7,0.8),(1.1,1.2)]
 for lvl,(r,y) in enumerate(levels):
  front=[]
  for i in range(N+1):
   a=math.pi*(0.06+0.88*i/N);rr=r*rnd.uniform(0.97,1.03)
   front.append((math.cos(a)*rr,y,-math.sin(a)*rr*0.6+0.95))
  yb=[0,0.4,0.8][lvl]
  for i in range(N):
   a,b=front[i],front[i+1]
   # riser split into 2 stone bands with jitter (not flat band)
   for k in range(2):
    ya=yb+(y-yb)*k/2;yc=yb+(y-yb)*(k+1)/2;off=0.03*k
    m.quad((a[0],ya,a[2]+off),(b[0],ya,b[2]+off),(b[0],yc,b[2]+off+0.03),(a[0],yc,a[2]+off+0.03),
           sh([P['rock2'],P['warm'],P['rock']][(lvl+k)%3],rnd.uniform(0.9,1.07)))
   ai=(a[0]*0.68,y+0.05,a[2]*0.68+0.3);bi=(b[0]*0.68,y+0.05,b[2]*0.68+0.3)
   m.quad(a,b,bi,ai,sh(mix(P['grass'],P['dry'] if lvl==1 else P['grass2'],0.35),rnd.uniform(0.95,1.05)))
  if not lod:
   for _ in range(5):
    a=rnd.uniform(0.35,2.8);m.octa(math.cos(a)*r*0.88,y+0.09,-math.sin(a)*r*0.53+0.9,0.14,0.1,0.12,rnd.choice([P['leaf2'],P['moss']]),a)
   for _ in range(3): # cap stones on lip
    a=rnd.uniform(0.4,2.7);m.octa(math.cos(a)*r,y+0.03,-math.sin(a)*r*0.6+0.95,0.17,0.05,0.13,P['rock4'],a)
 return m

def retaining(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed);segs=4 if lod else 8
 # curved wall: segments along arc, stone courses, cap, soil+grass behind
 for i in range(segs):
  t0,t1=i/segs,(i+1)/segs
  x0,x1=-2.2+t0*4.4,-2.2+t1*4.4
  z0=math.sin(t0*math.pi)*0.55;z1=math.sin(t1*math.pi)*0.55
  h0=1.15-abs(t0-0.5)*0.5;h1=1.15-abs(t1-0.5)*0.5
  rows=2 if lod else 4
  for k in range(rows):
   ya0,ya1=h0*k/rows,h0*(k+1)/rows;yb0,yb1=h1*k/rows,h1*(k+1)/rows
   lean=0.10*k/rows
   m.quad((x0,ya0,z0+lean),(x1,yb0,z1+lean),(x1,yb1,z1+lean+0.025),(x0,ya1,z0+lean+0.025),
          sh([P['rock3'],P['warm'],P['rock2'],P['rock']][k%4],rnd.uniform(0.9,1.07)))
  # cap stones + grass bank behind
  m.quad((x0,h0,z0+0.1),(x1,h1,z1+0.1),(x1,h1+0.05,z1+0.42),(x0,h0+0.05,z0+0.42),sh(P['rock4'],rnd.uniform(0.95,1.05)))
  m.quad((x0,h0+0.05,z0+0.42),(x1,h1+0.05,z1+0.42),(x1,h1+0.22,1.5),(x0,h0+0.22,1.5),
         sh(mix(P['grass'],P['grass2'],rnd.random()),rnd.uniform(0.95,1.04)))
  if not lod and i%2==0:m.octa((x0+x1)/2,h0*0.55,z0-0.06,0.16,0.12,0.08,P['moss'],rnd.uniform(0,3))
 if not lod:
  for _ in range(7):m.octa(rnd.uniform(-2.1,2.1),0.1,-0.18+rnd.uniform(-0.1,0.15),rnd.uniform(0.13,0.26),0.1,0.15,sh(P['rock'],rnd.uniform(0.85,1.05)),rnd.uniform(0,3))
  for x in (-1.6,0.0,1.6): # weep holes dark inset
   m.box(x,0.22,math.sin((x+2.2)/4.4*math.pi)*0.55-0.02,0.07,0.09,0.04,P['soil'])
 return m

def stairs_stone(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed);steps=5 if lod else 8
 for i in range(steps):
  t=i/(steps-1);a=-0.55+t*1.15;x=math.sin(a)*1.05;z=-1.5+t*2.9;y=0.16+i*(1.2/steps)
  m.box(x,y,z,0.58,0.09,0.3,sh(mix(P['rock'],P['path2'],rnd.random()),rnd.uniform(0.94,1.06)),rot=a*0.55,bev=0.12)
  # cheek stones / moss
  m.octa(x-0.78,y-0.04,z,0.2,0.16,0.2,P['rock2'],a);m.octa(x+0.78,y-0.04,z+0.08,0.18,0.14,0.18,P['moss'],a)
  if not lod and i%2==0:m.octa(x+rnd.uniform(-0.4,0.4),y+0.1,z,0.1,0.035,0.08,P['leaf2'],a)
 # landing top
 m.box(math.sin(0.6)*1.05,1.42,1.62,0.72,0.09,0.42,P['rock4'],rot=0.33,bev=0.1)
 return m

def stairs_timber(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed);steps=5 if lod else 9
 for i in range(steps):
  t=i/(steps-1);x=math.sin(t*1.1)*0.45;z=-1.6+t*3.1;y=0.18+i*(1.25/steps)
  m.box(x,y,z,0.55,0.05,0.24,sh(P['wood'],rnd.uniform(0.9,1.08)),rot=math.cos(t*1.1)*0.18,bev=0.06)
  for sgn in (-1,1):
   m.box(x+sgn*0.5,y-0.14,z,0.06,y,0.06,P['wood2'])  # posts to ground
   if not lod and i%3==0:m.box(x+sgn*0.58,y+0.42,z,0.045,0.42,0.045,P['wood2'])  # rail posts
 if not lod: # handrail segments
  for i in range(steps-1):
   t0,t1=i/(steps-1),(i+1)/(steps-1)
   for sgn in (-1,1):
    x0=math.sin(t0*1.1)*0.45+sgn*0.58;x1=math.sin(t1*1.1)*0.45+sgn*0.58
    z0,z1=-1.6+t0*3.1,-1.6+t1*3.1;y0,y1=0.18+i*(1.25/steps)+0.82,0.18+(i+1)*(1.25/steps)+0.82
    m.quad((x0,y0-0.05,z0),(x1,y1-0.05,z1),(x1,y1+0.03,z1),(x0,y0+0.03,z0),P['wood'])
 return m

def ramp_switch(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed);segs=5 if lod else 9
 # two legs: leg A climbs +z on left, landing, leg B returns climbing
 def leg(xoff,zdir,ybase,flip):
  pts=[]
  for i in range(segs+1):
   t=i/segs;z=zdir*(-1.5+t*3.0);y=ybase+0.05+t*0.62;x=xoff+math.sin(t*1.4)*0.22*flip
   pts.append((x,y,z))
  for i in range(segs):
   (x0,y0,z0),(x1,y1,z1)=pts[i],pts[i+1]
   m.quad((x0-0.55,y0,z0),(x0+0.55,y0,z0),(x1+0.55,y1,z1),(x1-0.55,y1,z1),
          sh(mix(P['dirt2'],P['path'],i/segs*0.6),rnd.uniform(0.95,1.05)))
   for sgn in (-1,1):
    m.quad((x0+sgn*0.55,y0,z0),(x0+sgn*0.92,0,z0),(x1+sgn*0.92,0,z1),(x1+sgn*0.55,y1,z1),
           sh(P['grass3'] if sgn<0 else P['soil'],rnd.uniform(0.9,1.02)))
   if not lod and i%2==0:m.octa((x0+x1)/2+rnd.uniform(-0.3,0.3),(y0+y1)/2+0.03,(z0+z1)/2,0.2,0.035,0.16,P['path2'],rnd.uniform(0,3))
 leg(-0.95,1,0,1);leg(0.95,-1,0.62,-1)
 # landing joining legs at far end
 m.box(0,0.7,1.62,1.05,0.08,0.5,sh(P['dirt2'],1.02),bev=0.08)
 for x in (-0.9,-0.3,0.3,0.9):m.octa(x,0.8,1.95,0.16,0.12,0.14,P['rock2'],x)
 if not lod:
  for _ in range(8):m.octa(rnd.uniform(-1.7,1.7),0.12,rnd.uniform(-1.6,1.6),0.12,0.09,0.11,P['leaf2'],rnd.uniform(0,3))
 return m

def cliff(name,seed,h=2.0,lod=0):
 m=Mesh(name);rnd=random.Random(seed);N=6 if lod else 11;cols=[]
 for i in range(N+1):
  x=-2.1+i*(4.2/N);bulge=math.sin(i/N*math.pi)*0.6+rnd.uniform(-0.09,0.09)
  top=h+rnd.uniform(-0.24,0.2)-abs(i/N-0.5)*0.4;cols.append((x,-0.45-bulge,top))
 rows=[0,0.3,0.55,0.78,1.0];rc=[P['rock3'],P['warm'],P['rock2'],P['rock']]
 for k in range(4):
  for i in range(N):
   x0,z0,t0=cols[i];x1,z1,t1=cols[i+1]
   inset=lambda y,t:0.2*(y/t if t else 0)+0.05*math.sin(y*3+i)
   m.quad((x0,t0*rows[k],z0+inset(t0*rows[k],t0)),(x1,t1*rows[k],z1+inset(t1*rows[k],t1)),
          (x1,t1*rows[k+1],z1+inset(t1*rows[k+1],t1)),(x0,t0*rows[k+1],z0+inset(t0*rows[k+1],t0)),
          sh(rc[k],rnd.uniform(0.9,1.09)))
 for i in range(N):
  x0,z0,t0=cols[i];x1,z1,t1=cols[i+1]
  m.quad((x0,t0,z0+0.2),(x1,t1,z1+0.2),(x1,t1+0.07,1.35),(x0,t0+0.07,1.35),
         sh(mix(P['grass'],P['grass2'],rnd.random()),rnd.uniform(0.95,1.05)))
  if not lod and i%2==0:m.octa((x0+x1)/2,(t0+t1)/2+0.02,z0+0.14,0.26,0.1,0.19,P['moss'],rnd.uniform(0,3))
 m.quad((2.1,0,1.35),(-2.1,0,1.35),(-2.1,h,1.35),(2.1,h,1.35),sh(P['soil'],0.75))
 for sx in (-2.1,2.1):
  x,z,t=cols[0] if sx<0 else cols[-1]
  m.quad((sx,0,1.35),(sx,0,z),(sx,t,z+0.2),(sx,t+0.07,1.35),sh(P['rock2'],0.85))
 if not lod:
  for _ in range(10):
   x=rnd.uniform(-2,2);z=-0.7-math.sin((x+2.1)/4.2*math.pi)*0.6+rnd.uniform(-0.15,0.1)
   m.octa(x,0.13,z,rnd.uniform(0.16,0.32),rnd.uniform(0.1,0.22),0.19,sh(P['rock'],rnd.uniform(0.85,1.06)),rnd.uniform(0,3))
  for _ in range(5):m.octa(rnd.uniform(-1.8,1.8),h*rnd.uniform(0.45,0.72),-1.0,0.17,0.13,0.13,P['leaf'],rnd.uniform(0,3))
 return m

def foundation(name,seed,h=0.55,lod=0):
 m=Mesh(name);rnd=random.Random(seed);W,D=2.0,1.6
 rows=2 if lod else 3
 for k in range(rows): # stone courses front/back/sides, slight batter
  y0,y1=h*k/rows,h*(k+1)/rows;inset=0.06*k
  stone_course(m,rnd,-W+inset,W-inset,y0,y1,-D+inset,-D+0.34,[P['rock2'],P['warm'],P['rock']])
  stone_course(m,rnd,-W+inset,W-inset,y0,y1,D-0.34,D-inset,[P['rock'],P['rock2']])
  for sx in (-1,1):
   z=-D+0.3
   while z<D-0.35:
    w=min(rnd.uniform(0.3,0.5),D-0.3-z)
    m.box(sx*(W-0.17-inset),(y0+y1)/2,z+w/2,0.17-inset/2,(y1-y0)/2-0.012,w/2-0.015,
          sh(rnd.choice([P['rock2'],P['warm']]),rnd.uniform(0.9,1.06)),bev=0.08);z+=w
 # soil/grass top deck (house sits here), timber sill beams
 m.quad((-W+0.1,h,-D+0.1),(W-0.1,h,-D+0.1),(W-0.1,h+0.04,D-0.1),(-W+0.1,h+0.04,D-0.1),sh(P['dirt2'],1.0))
 for sx in (-1,1):m.box(sx*(W-0.28),h+0.07,0,0.09,0.07,D-0.2,P['wood2'])
 m.box(0,h+0.07,-D+0.28,W-0.2,0.07,0.09,P['wood2']);m.box(0,h+0.07,D-0.28,W-0.2,0.07,0.09,P['wood2'])
 # front steps to door anchor (centre front -Z)
 n=max(2,int(h/0.18))
 for i in range(n):
  m.box(0,h-(i+0.5)*(h/n),-D-0.22-i*0.3,0.5,(h/n)/2,0.17,sh(mix(P['rock'],P['path2'],rnd.random()),rnd.uniform(0.94,1.05)),bev=0.1)
 if not lod:
  for _ in range(6):m.octa(rnd.choice([-1,1])*rnd.uniform(1.2,1.95),0.09,-D-0.15,0.13,0.09,0.11,P['leaf2'],rnd.uniform(0,3))
  for x in (-1.5,1.5):m.octa(x,h+0.1,-D+0.12,0.14,0.07,0.1,P['moss'],x)
 return m

def abutments(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed)
 for sgn in (-1,1): # stone abutment towers at z=+-1.7
  zc=sgn*1.75
  for k in range(3 if not lod else 2):
   y0,y1=k*0.34,(k+1)*0.34;inset=0.07*k
   stone_course(m,rnd,-0.95+inset,0.95-inset,y0,y1,zc-0.32,zc+0.32,[P['rock2'],P['warm'],P['rock']])
  m.box(0,1.08,zc,1.0,0.09,0.42,P['rock4'],bev=0.08)  # cap
  m.quad((-1.0,1.02,zc+sgn*0.4),(1.0,1.02,zc+sgn*0.4),(1.15,0.55,zc+sgn*1.15),(-1.15,0.55,zc+sgn*1.15),
         sh(mix(P['grass'],P['grass3'],0.4),1.0))  # grass approach bank
  if not lod:
   for _ in range(4):m.octa(rnd.uniform(-0.9,0.9),0.12,zc-sgn*rnd.uniform(0.45,0.7),0.17,0.12,0.15,P['rock'],rnd.uniform(0,3))
 # arched plank deck between caps
 segs=5 if lod else 9
 for i in range(segs):
  t=(i+0.5)/segs;z=-1.75+t*3.5;y=1.2+0.3*(1-(z/1.75)**2)
  m.box(rnd.uniform(-0.03,0.03),y,z,0.78,0.05,0.22,sh(P['wood'],rnd.uniform(0.9,1.08)),bev=0.05)
 for sgn in (-1,1): # side beams + rail posts
  for i in range(segs):
   t0,t1=i/segs,(i+1)/segs;z0,z1=-1.75+t0*3.5,-1.75+t1*3.5
   y0,y1=1.12+0.3*(1-(z0/1.75)**2),1.12+0.3*(1-(z1/1.75)**2)
   m.quad((sgn*0.72,y0-0.12,z0),(sgn*0.72,y1-0.12,z1),(sgn*0.72,y1,z1),(sgn*0.72,y0,z0),P['wood2'])
   if not lod and i%2==0:m.box(sgn*0.74,y0+0.34,z0,0.045,0.34,0.045,P['wood2'])
 return m

def switch_path(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed);segs=6 if lod else 11;pts=[]
 for i in range(segs+1):
  t=i/segs;x=math.sin(t*math.pi*1.6)*1.25;z=-1.9+t*3.8;y=0.06+t*1.35;pts.append((x,y,z))
 for i in range(segs):
  (x0,y0,z0),(x1,y1,z1)=pts[i],pts[i+1];w=0.52
  m.quad((x0-w,y0,z0),(x0+w,y0,z0),(x1+w,y1,z1),(x1-w,y1,z1),
         sh(mix(P['path'],P['path2'],rnd.random()),rnd.uniform(0.95,1.05)))
  for sgn in (-1,1): # grass/soil skirts down to base
   m.quad((x0+sgn*w,y0,z0),(x0+sgn*(w+0.42),0,z0),(x1+sgn*(w+0.42),0,z1),(x1+sgn*w,y1,z1),
          sh(P['grass3'] if sgn<0 else P['soil'],rnd.uniform(0.9,1.02)))
  if not lod:
   m.octa((x0+x1)/2+rnd.uniform(-0.28,0.28),(y0+y1)/2+0.03,(z0+z1)/2,0.21,0.035,0.16,P['path2'],rnd.uniform(0,3))
   if i%3==0: # edge marker stones at bends
    m.octa(x0+0.72,y0+0.1,z0,0.13,0.16,0.12,P['rock2'],rnd.uniform(0,3))
 return m

def hillside(name,seed,lod=0):
 m=Mesh(name);rnd=random.Random(seed);N=13 if lod else 24;pts={}
 def hgt(x,z):return max(0.0,(-z+1.0))*0.34+0.14*math.sin(x*0.6+1.2)*math.cos(z*0.55)+0.07*math.sin(x*1.3-z*0.8)
 for ix in range(N+1):
  for iz in range(N+1):
   x=-7+ix*14/N+rnd.uniform(-0.12,0.12);z=-5+iz*10/N+rnd.uniform(-0.12,0.12)
   pts[(ix,iz)]=(x,hgt(x,z),z)
 for ix in range(N):
  for iz in range(N):
   a,b,c,d=pts[(ix,iz)],pts[(ix+1,iz)],pts[(ix+1,iz+1)],pts[(ix,iz+1)]
   cx,cz=(a[0]+c[0])/2,(a[2]+c[2])/2
   n=0.5+0.5*math.sin(cx*0.75+math.sin(cz*0.9)*1.6)*math.cos(cz*0.6-cx*0.3)
   col=mix(P['grass3'],P['grass2'],n)
   if n>0.78:col=mix(col,P['dry'],0.45)
   if n<0.2:col=mix(col,P['moss'],0.5)
   # bent dirt street climbing centre
   if abs(cx-math.sin(cz*0.55)*1.1)<0.85:col=mix(P['dirt2'],P['path'],n*0.6)
   m.quad(a,b,c,d,sh(col,rnd.uniform(0.985,1.015)))
 return m

BUILDERS=[
 ("height_terrace_a",lambda lod:terrace("height_terrace_a",11,lod),[0.4,0.8,1.2]),
 ("height_terrace_b",lambda lod:terrace("height_terrace_b",23,lod),[0.4,0.8,1.2]),
 ("height_retaining_curve",lambda lod:retaining("height_retaining_curve",31,lod),[1.15]),
 ("height_stairs_stone",lambda lod:stairs_stone("height_stairs_stone",41,lod),[1.42]),
 ("height_stairs_timber",lambda lod:stairs_timber("height_stairs_timber",51,lod),[1.43]),
 ("height_ramp_switchback",lambda lod:ramp_switch("height_ramp_switchback",61,lod),[0.67,1.29]),
 ("height_cliff_a",lambda lod:cliff("height_cliff_a",71,2.0,lod),[2.0]),
 ("height_cliff_b",lambda lod:cliff("height_cliff_b",83,1.5,lod),[1.5]),
 ("height_foundation_a",lambda lod:foundation("height_foundation_a",91,0.55,lod),[0.55]),
 ("height_foundation_b",lambda lod:foundation("height_foundation_b",101,0.95,lod),[0.95]),
 ("height_bridge_abutments",lambda lod:abutments("height_bridge_abutments",111,lod),[1.17,1.5]),
 ("height_path_switchback",lambda lod:switch_path("height_path_switchback",121,lod),[1.41]),
 ("height_hillside_ground",lambda lod:hillside("height_hillside_ground",131,lod),[0.0,1.4,2.0]),
]
# ---- GLB writer/reader ----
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
 gltf={"asset":{"version":"2.0","generator":"m2_heightkit1.py (Python, candidate)"},"scene":0,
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
 d=open(path,"rb").read();magic,ver,total=struct.unpack("<III",d[:12]);assert magic==0x46546C67 and total==len(d),path
 jl,jt=struct.unpack("<II",d[12:20]);g=json.loads(d[20:20+jl])
 return g["accessors"][3]["count"]//3
def read_glb_mesh(path,name):
 d=open(path,"rb").read();jl,jt=struct.unpack("<II",d[12:20]);g=json.loads(d[20:20+jl])
 off=20+jl;bl,bt=struct.unpack("<II",d[off:off+8]);binbuf=d[off+8:off+8+bl]
 def acc(i):
  a=g["accessors"][i];v=g["bufferViews"][a["bufferView"]]
  dt={5126:np.float32,5125:np.uint32}[a["componentType"]]
  ncomp={"VEC3":3,"VEC4":4,"SCALAR":1}[a["type"]]
  return np.frombuffer(binbuf,dtype=dt,count=a["count"]*ncomp,offset=v.get("byteOffset",0)).reshape(a["count"],ncomp)
 pos,col,idx=acc(0),acc(2),acc(3).ravel();m=Mesh(name)
 for i in range(0,len(idx),3):
  a,b,c=idx[i],idx[i+1],idx[i+2]
  m.tri(pos[a],pos[b],pos[c],tuple(col[a][:3]))
 return m
# ---- renderer ----
def render(items,W=480,H=270,night=False,scale=30):
 img=Image.new("RGB",(W,H),(34,44,62) if night else (166,186,176));dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(0.65),math.sin(0.65);pitch=0.60
 def proj(p):
  x,y,z=p;xr=x*cy-z*sy;zr=x*sy+z*cy
  return (W/2+xr*scale,H*0.88-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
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
  for x,z in [(-3.4,0.6),(3.2,-0.8),(0.2,2.6),(-1.2,-2.6)]:
   px,py,_=proj((x,1.2,z))
   for r,a in [(46,34),(30,50),(16,78)]:dr.ellipse([px-r,py-r*0.6,px+r,py+r*0.6],fill=(255,190,110,a))
 return img
# ---- build kit ----
stats=[];anchors={};meshes={}
for name,fn,levels in BUILDERS:
 m=fn(0);meshes[name]=m
 lod=fn(1);lod.name=name+"_LOD1"
 lo,hi=m.bounds()
 colm=Mesh("COL_"+name)
 colm.box((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,(lo[2]+hi[2])/2,
          max(0.05,(hi[0]-lo[0])/2),max(0.05,(hi[1]-lo[1])/2),max(0.05,(hi[2]-lo[2])/2),P['rock3'])
 for mm,suffix in [(m,""),(lod,"_LOD1"),(colm,"_COL")]:
  p=os.path.join(OUT,mm.name+".glb");write_glb(mm,p);tris=parse_glb(p);assert tris==len(mm.tris),mm.name
 stats.append(dict(name=name,tris=len(m.tris),lod1_tris=len(lod.tris),col_tris=len(colm.tris),
   size=[round(float(hi[i]-lo[i]),3) for i in range(3)],height_levels=levels))
 anchors[name]=dict(front="-Z",base_y=0,height_levels=levels,
   door_anchor=[0,levels[-1],round(float(lo[2]),2)] if "foundation" in name else None,
   stair_top=[0,levels[-1],round(float(hi[2]),2)] if "stairs" in name or "ramp" in name or "path" in name else None,
   path_entry=[0,0,round(float(lo[2]),2)],
   col="COL_"+name+".glb single-box proxy, not engine-tested",
   lod1=name+"_LOD1.glb")
# reuse house/env verbatim labelled
REUSE=[("m2housekit2/house_cottage.glb","reuse_house_cottage.glb"),
 ("m2housekit2/house_elder.glb","reuse_house_elder.glb"),
 ("m2housekit2/env_tree_oak_a.glb","reuse_env_tree_oak_a.glb"),
 ("m2housekit2/env_tree_pine_b.glb","reuse_env_tree_pine_b.glb"),
 ("m2housekit2/briar_lamp_post.glb","reuse_briar_lamp_post.glb"),
 ("m2housekit2/briar_fence_gate.glb","reuse_briar_fence_gate.glb"),
 ("m2housekit2/env_bush_a.glb","reuse_env_bush_a.glb")]
reuse_info=[]
for src,dst in REUSE:
 sp=os.path.join(WS,src);dp=os.path.join(OUT,dst);shutil.copyfile(sp,dp)
 h=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest()
 assert h(sp)==h(dp);parse_glb(dp)
 reuse_info.append(dict(file=dst,source=src,sha256=h(dp)[:16]))
 meshes[dst[:-4]]=read_glb_mesh(dp,dst[:-4])
# ---- proof scene: Briarford hillside street ----
placements=[
 ("height_hillside_ground",0,0,1,0,-0.05),
 ("height_cliff_a",-4.6,-4.4,1.25,3.05,1.15),
 ("height_cliff_b",4.4,-4.6,1.35,3.3,1.3),
 ("height_terrace_a",-4.9,-1.2,1.05,2.7,0.35),
 ("height_retaining_curve",3.9,-2.2,0.95,3.14,0.75),
 ("height_foundation_a",-2.9,-2.5,0.85,0.25,0.95),
 ("reuse_house_cottage",-2.9,-2.5,0.72,0.25,1.42),
 ("height_foundation_b",2.6,-3.1,0.8,-0.2,1.25),
 ("reuse_house_elder",2.6,-3.1,0.68,-0.2,2.01),
 ("height_stairs_stone",-0.9,-1.4,0.95,3.25,0.35),
 ("height_stairs_timber",4.9,0.6,0.9,2.9,0.1),
 ("height_ramp_switchback",-4.6,2.2,0.95,0.35,0.02),
 ("height_path_switchback",0.9,1.7,0.95,0.1,0.02),
 ("height_bridge_abutments",3.6,3.1,0.85,0.5,-0.55),
 ("height_terrace_b",6.0,-0.9,0.85,2.2,0.3),
 ("reuse_env_tree_oak_a",-6.2,-3.4,1.15,0.4,1.5),
 ("reuse_env_tree_pine_b",6.3,-3.6,1.2,1.1,1.6),
 ("reuse_env_tree_oak_a",-1.8,-4.3,0.95,2.0,1.7),
 ("reuse_env_tree_pine_b",-6.5,0.9,1.0,0.2,0.45),
 ("reuse_briar_lamp_post",-1.6,0.9,1.0,0.3,0.35),
 ("reuse_briar_lamp_post",2.2,-0.7,1.0,-0.4,0.75),
 ("reuse_briar_lamp_post",0.1,3.4,1.0,0.1,0.05),
 ("reuse_briar_fence_gate",-3.3,1.1,1.0,0.7,0.25),
 ("reuse_env_bush_a",-2.0,-0.9,1.1,0.5,0.5),
 ("reuse_env_bush_a",3.4,-1.3,1.1,1.8,0.8),
 ("reuse_env_bush_a",5.6,2.0,1.0,0.9,0.15),
]
scene=[(meshes[n],x,z,sc,rot,oy) for n,x,z,sc,rot,oy in placements]
render(scene,scale=22).save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,night=True,scale=22).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
cols,cell=4,240;rows=math.ceil(len(BUILDERS)/cols)
sheet=Image.new("RGB",(cols*cell,rows*cell),(166,186,176));dr=ImageDraw.Draw(sheet)
try:font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",16)
except:font=ImageFont.load_default()
for i,(name,fn,levels) in enumerate(BUILDERS):
 m=meshes[name];lo,hi=m.bounds();sc=min(1.0,3.6/max(hi[0]-lo[0],hi[2]-lo[2],0.1))
 if name=="height_hillside_ground":sc=0.24
 im=render([(m,0,0,sc,2.9,0)],W=cell,H=cell,scale=52)
 sheet.paste(im,((i%cols)*cell,(i//cols)*cell))
 dr.text(((i%cols)*cell+8,(i//cols)*cell+6),f"{i+1} {name[7:]} {len(m.tris)}t",fill=(30,30,20),font=font)
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump([dict(asset=n,x=x,z=z,scale=sc,rot_y=rot,y=oy) for n,x,z,sc,rot,oy in placements],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
total=sum(s["tris"] for s in stats)
man=f"""# m2heightkit1 — Briarford terrain-height kit (candidate only)
Chapter 1 integration kit: organic arc terraces, curved retaining wall,
winding stone + timber stairs, switchback ramp + path, faceted cliffs,
raised stone house foundations with door steps, bridge abutments + arched
plank deck, shipped hillside ground w/ bent dirt street. No grey slab,
no checker, no flat bands (risers/strata jittered, stone courses offset).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
pipeline NOT RUN. No raw/spend/publish/push/integration. Not sent shared.
Python-authored GLBs (not Marmor/Blender, disclosed), vertex colours flat,
muted Cainos (grass #72751B, path #7C7B6E/#939189, stone #5F554C-#94928B),
metres +Y base y=0 front -Z. Each kit mesh: visual + _LOD1 + COL_ proxy.
## Contents {len(BUILDERS)} kit GLBs (+LOD1+COL each), {total} visual tris
| name | tris | LOD1 | size m | height levels |
|---|---|---|---|---|
"""+"\n".join(f"| {s['name']} | {s['tris']} | {s['lod1_tris']} | {'x'.join(map(str,s['size']))} | {s['height_levels']} |" for s in stats)+f"""
Reuse verbatim (sha256-verified, labelled): """+", ".join(f"{r['file']} <- {r['source']}" for r in reuse_info)+"""
Proof: Briarford hillside street 480x270 day+night — houses on raised
foundations at two levels, terraces/retaining/cliffs back, stone+timber
stairs, switchback ramp/path, bridge abutments front, trees/lamps/fence.
anchors.json: height levels, door/stair/path anchors per mesh.
## Maker QC 45/60 = 75.0 AT75 (maker-QC only)
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5
Style-fit blocker; Lane A verdict governs.
Fails: procedural Python forms; vertex-colour only, no textures/UV; cliff
strata still banded at zoom; COL single-box proxies untested; LOD1 segment
reduction only; painter-sort proof, night grade + lamp glow composite, no
shadows/AO; house-to-foundation fit eyeballed in proof, scale vs Elyra and
beside-real Robert-K NOT RUN; walkability/step heights not engine-tested; cliffs largely occluded by houses/trees in proof (visible in preview sheet).
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(man)
with zipfile.ZipFile(os.path.join(OUT,"m2heightkit1.zip"),"w",zipfile.ZIP_DEFLATED) as z:
 for f in sorted(os.listdir(OUT)):
  if f!="m2heightkit1.zip":z.write(os.path.join(OUT,f),f)
 z.write(os.path.join(WS,"m2_heightkit1.py"),"m2_heightkit1.py")
z=zipfile.ZipFile(os.path.join(OUT,"m2heightkit1.zip"));assert z.testzip() is None
print("OK",len(BUILDERS),"kit GLBs",total,"tris zip",len(z.namelist()),"entries",
      os.path.getsize(os.path.join(OUT,"m2heightkit1.zip")))
