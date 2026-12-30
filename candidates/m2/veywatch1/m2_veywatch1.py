#!/usr/bin/env python3
"""M2 veywatch1 candidate: Veywatch fort, Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 14 new fort meshes (keep/curtain wall/gatehouse/
turret/barracks/stable/well/ballista/supply/brazier/banner/stairs/drawbridge/
lantern). Dense calm stone fort yard, S path gatehouse->keep, pines, braziers.
Python GLBs vertex colours flat, metres +Y base y=0 facing -Z.
No raw/spend/publish/push/integration."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2veywatch1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#5E4632"),trunk_d=C("#4A3728"),dead=C("#5C4B3A"),dead_d=C("#46382C"),
 leaf1=C("#5A6C34"),leaf3=C("#485C30"),leaf4=C("#76824A"),moss=C("#67763E"),moss_d=C("#526233"),
 stone1=C("#94907F"),stone2=C("#7E7A6C"),stone3=C("#A39E8C"),stone_d=C("#666257"),
 iron=C("#3E4248"),iron_l=C("#565C63"),roof=C("#9A7F6A"),roof_d=C("#6E5747"),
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
def keep():
 m=Mesh("vey_keep_a")
 m.box(0,.22,0,4.4,.44,4.4,PAL['stone2'])
 m.frustum(0,0,.35,5.2,2.05,1.72,8,PAL['stone1'],phase=math.pi/8)
 for y in (1.35,2.55,3.75,4.85):
  r=2.02-.065*y; m.frustum(0,0,y,y+.16,r,r-.02,8,PAL['stone_d'],phase=math.pi/8)
 for x,y in [(-1.0,2.0),(.85,3.1),(-.55,4.25),(.95,1.55),(-1.25,3.55)]:
  m.box(x,y,-1.78+.05*y,.5,.34,.08,PAL['stone3'] if x<0 else PAL['stone2'])
 # battlement crown + timber gallery
 m.frustum(0,0,5.15,5.55,1.95,1.9,8,PAL['stone2'],phase=math.pi/8)
 for i in range(12):
  a=i/12*6.283; m.box(math.cos(a)*1.78,5.78,math.sin(a)*1.78,.48,.46,.36,PAL['stone1'],rot=-a)
 m.box(0,5.62,-1.55,2.6,.14,.55,PAL['trunk'])  # front hoarding deck
 for x in (-1.1,-.55,0,.55,1.1):
  m.box(x,5.25,-1.72,.09,.7,.09,PAL['trunk_d'],tilt=.25)
  m.box(x,5.92,-1.78,.08,.55,.08,PAL['trunk_d'])
 m.box(0,6.18,-1.78,2.5,.09,.09,PAL['trunk'])
 # roof cabin set back, steep shingle pyramid
 m.box(0,6.05,.35,2.2,1.0,2.0,PAL['cream'])
 for x in (-.8,-.27,.27,.8): m.box(x,6.05,-.68,.12,1.0,.06,PAL['trunk'])
 for x in (-.52,.52):
  m.box(x,6.1,-.7,.44,.52,.06,PAL['lantern']); m.box(x,6.1,-.74,.05,.52,.04,PAL['trunk_d'])
 m.frustum(0,.35,6.5,8.45,2.05,.1,4,PAL['roof'],phase=math.pi/4)
 for k in range(5):
  y=6.68+k*.34; r=1.9-k*.36
  m.frustum(0,.35,y,y+.13,r,r-.15,4,PAL['roof_d'] if k%2 else PAL['roof'],phase=math.pi/4)
 m.frustum(0,.35,8.4,9.05,.06,.03,6,PAL['iron']); m.octa(0,9.12,.35,.09,PAL['gold'],ry=.12)
 m.box(.42,8.82,.35,.76,.34,.04,PAL['banner']); m.box(.72,8.82,.35,.18,.2,.045,PAL['gold'])
 # door, steps, lanterns, slits, banner
 m.box(0,1.12,-1.92,.95,1.9,.14,PAL['door']); m.frustum(0,-1.92,2.02,2.34,.48,.48,9,PAL['door'])
 for x in (-.3,0,.3): m.box(x,1.12,-2.0,.06,1.75,.04,PAL['iron'])
 m.octa(.32,1.12,-2.03,.055,PAL['gold'])
 m.box(0,.1,-2.55,1.6,.2,.8,PAL['stone3']); m.box(0,.28,-2.28,1.3,.16,.55,PAL['stone2'])
 for sx in (-.95,.95):
  m.box(sx,2.25,-1.9,.05,.38,.05,PAL['iron']); m.box(sx,1.95,-1.94,.22,.3,.22,PAL['lantern'])
  m.frustum(sx,-1.94,2.1,2.28,.19,.03,6,PAL['roof_d'])
 for y in (3.0,3.9,4.65):
  m.box(.62,y,-1.72+.04*y,.14,.55,.08,PAL['iron']); m.box(-.62,y-.45,-1.74+.04*y,.14,.48,.08,PAL['iron'])
 m.box(-1.35,4.75,-1.72,1.05,.08,.06,PAL['trunk_d'])
 m.box(-1.35,4.05,-1.72,.82,1.3,.05,PAL['banner'])
 m.octa(-1.35,4.18,-1.77,.18,PAL['gold'],ry=.24); m.box(-1.35,3.48,-1.72,.55,.2,.05,PAL['banner_d'])
 for x,z in [(1.85,-1.15),(2.15,-.45)]:
  m.frustum(x,z,0,.74,.31,.27,9,PAL['trunk']); m.frustum(x,z,.18,.29,.325,.32,9,PAL['iron'])
 m.box(-2.0,.34,-1.0,.68,.68,.68,PAL['trunk'],rot=.3)
 mossy(m,-1.7,.45,1.3,.38,701); mossy(m,1.8,.4,-1.4,.3,702); mossy(m,-1.2,5.35,1.5,.24,703)
 return m
def curtain_wall():
 m=Mesh("vey_curtain_wall_b")  # 4.8m along x
 m.box(0,.25,0,4.9,.5,1.25,PAL['stone2'])
 m.box(0,1.65,0,4.8,2.3,.95,PAL['stone1'])
 for y in (.95,1.75,2.5): m.box(0,y,-.5,4.84,.14,.08,PAL['stone_d'])
 r=random.Random(711)
 for i in range(14):
  x=-2.2+i*.34+r.uniform(-.04,.04); y=.75+(i%3)*.72
  m.box(x,y,-.51,.28,.3,.06,PAL['stone3'] if i%2 else PAL['stone2'])
 m.box(0,2.92,.08,4.9,.24,1.25,PAL['stone2'])  # walkway
 battlements(m,-2.35,2.35,3.28,-.42,n=9)
 for x in (-1.6,0,1.6):
  m.box(x,2.05,-.53,.15,.62,.07,PAL['iron']); m.box(x,2.05,-.56,.05,.5,.04,PAL['stone_d'])
 for x in (-2.25,2.25):
  m.box(x,1.7,0,.42,3.0,1.15,PAL['stone2']); m.box(x,3.32,0,.55,.28,1.3,PAL['stone3'])
 mossy(m,-1.9,.35,-.55,.3,712); mossy(m,1.4,.3,-.58,.26,713); mossy(m,.4,3.08,.45,.22,714)
 return m
def gatehouse():
 m=Mesh("vey_gatehouse_c")
 for sx in (-1.55,1.55):
  m.frustum(sx,0,0,3.55,1.02,.86,8,PAL['stone1'],phase=math.pi/8)
  for y in (1.1,2.2,3.15):
   r=1.0-.045*y; m.frustum(sx,0,y,y+.14,r,r-.02,8,PAL['stone_d'],phase=math.pi/8)
  m.frustum(sx,0,3.5,3.82,1.08,1.02,8,PAL['stone2'],phase=math.pi/8)
  for i in range(8):
   a=i/8*6.283; m.box(sx+math.cos(a)*.94,4.02,math.sin(a)*.94,.4,.4,.3,PAL['stone1'],rot=-a)
  m.frustum(sx,0,4.18,5.45,1.12,.08,8,PAL['roof'])
  for k in range(3):
   y=4.38+k*.34; r=1.0-k*.3
   m.frustum(sx,0,y,y+.12,r,r-.13,8,PAL['roof_d'] if k%2 else PAL['roof'])
  m.octa(sx,5.56,0,.07,PAL['gold'],ry=.1)
  m.box(sx,2.45,-.9,.15,.6,.07,PAL['iron'])
  lx=sx-.72 if sx>0 else sx+.72
  m.box(lx,2.55,-.72,.05,.34,.05,PAL['iron']); m.box(lx,2.28,-.75,.21,.29,.21,PAL['lantern'])
  m.frustum(lx,-.75,2.43,2.6,.18,.03,6,PAL['roof_d'])
 m.box(0,3.35,0,3.3,1.25,.95,PAL['stone1'])  # arch block
 m.box(0,4.12,0,3.55,.28,1.2,PAL['stone2']); battlements(m,-1.65,1.65,4.48,-.42,n=7)
 m.box(0,3.45,-.52,.95,.62,.06,PAL['banner']); m.octa(0,3.45,-.57,.16,PAL['gold'],ry=.2)
 # dark arch opening + portcullis raised + open doors
 m.box(0,1.35,-.18,1.7,2.7,.55,PAL['iron'])
 for i in range(7):
  x=-.72+i*.24; m.box(x,2.25,-.5,.07,1.05,.06,PAL['iron_l'])
  m.frustum(x,-.5,1.58,1.76,.055,.005,4,PAL['iron_l'],phase=math.pi/4)
 m.box(0,2.78,-.5,1.7,.12,.07,PAL['trunk_d'])
 for sgn in (-1,1):
  m.box(sgn*1.02,1.15,.18,.78,2.15,.09,PAL['door'],rot=-sgn*.62)
  m.box(sgn*1.02,1.75,.1,.72,.11,.06,PAL['iron'],rot=-sgn*.62)
  m.box(sgn*1.02,.55,.1,.72,.11,.06,PAL['iron'],rot=-sgn*.62)
 m.box(0,.09,-.85,2.2,.18,.9,PAL['stone3'])
 mossy(m,-2.35,.35,-.5,.3,721); mossy(m,2.4,.3,.45,.28,722)
 return m
def corner_turret():
 m=Mesh("vey_corner_turret_d")
 m.frustum(0,0,0,4.15,1.08,.9,8,PAL['stone1'],phase=math.pi/8)
 for y in (1.25,2.45,3.55):
  r=1.05-.04*y; m.frustum(0,0,y,y+.15,r,r-.02,8,PAL['stone_d'],phase=math.pi/8)
 m.frustum(0,0,4.1,4.45,1.16,1.1,8,PAL['stone2'],phase=math.pi/8)
 for i in range(8):
  a=i/8*6.283; m.box(math.cos(a)*1.0,4.66,math.sin(a)*1.0,.42,.42,.3,PAL['stone1'],rot=-a)
 m.frustum(0,0,4.82,6.25,1.18,.08,8,PAL['roof'])
 for k in range(4):
  y=5.02+k*.32; r=1.06-k*.27
  m.frustum(0,0,y,y+.12,r,r-.12,8,PAL['roof_d'] if k%2 else PAL['roof'])
 m.frustum(0,0,6.2,6.72,.05,.03,6,PAL['iron'])
 m.box(.3,6.5,0,.55,.28,.04,PAL['banner']); m.octa(0,6.8,0,.07,PAL['gold'],ry=.1)
 m.box(0,1.0,-1.0,.72,1.65,.12,PAL['door']); m.box(0,.09,-1.35,1.15,.18,.55,PAL['stone3'])
 for y in (2.5,3.35): m.box(.35,y,-.92+.03*y,.14,.55,.07,PAL['iron'])
 m.box(-.72,2.0,-.78,.2,.27,.2,PAL['lantern']); m.frustum(-.72,-.78,2.14,2.3,.17,.03,6,PAL['roof_d'])
 m.box(.68,3.65,-.72,.55,.95,.05,PAL['banner']); m.octa(.68,3.75,-.76,.13,PAL['gold'],ry=.17)
 mossy(m,-.95,.4,.55,.3,731); mossy(m,.9,.35,-.7,.26,732)
 return m
def barracks():
 m=Mesh("vey_barracks_e")
 m.box(0,.24,0,5.4,.48,3.0,PAL['stone2'])
 m.box(0,1.45,0,5.15,2.0,2.75,PAL['cream'])
 for x in (-2.45,-1.65,-.85,0,.85,1.65,2.45): m.box(x,1.45,-1.4,.14,2.0,.07,PAL['trunk'])
 m.box(0,2.38,-1.4,5.2,.15,.07,PAL['trunk']); m.box(0,.58,-1.4,5.2,.15,.07,PAL['trunk'])
 for x in (-1.95,-1.15,1.15,1.95):
  m.box(x,1.62,-1.43,.52,.66,.06,PAL['lantern'])
  m.box(x,1.62,-1.47,.05,.66,.04,PAL['trunk_d']); m.box(x,1.62,-1.47,.52,.05,.04,PAL['trunk_d'])
  m.box(x,1.24,-1.47,.62,.09,.12,PAL['trunk'])
 m.box(0,1.18,-1.43,.88,1.78,.1,PAL['door']); m.box(0,2.16,-1.45,1.05,.16,.12,PAL['trunk'])
 m.octa(.3,1.18,-1.5,.05,PAL['gold']); m.box(0,.1,-1.78,1.35,.2,.6,PAL['stone3'])
 m.box(-.78,2.0,-1.48,.2,.28,.2,PAL['lantern']); m.frustum(-.78,-1.48,2.14,2.31,.18,.03,6,PAL['roof_d'])
 # shingle gable roof, ridge x
 m.prism_x(0,3.18,0,5.85,1.5,3.35,PAL['roof'])
 for k in range(4):
  y=2.62+k*.34; zz=1.52-k*.38
  for s in (-1,1): m.box(0,y,s*zz,5.9,.13,.34,PAL['roof_d'] if k%2 else PAL['roof'],tilt=0)
 m.box(0,3.98,0,5.95,.16,.34,PAL['roof_d'])
 m.box(1.95,3.95,.45,.5,1.15,.5,PAL['stone2']); m.box(1.95,4.58,.45,.64,.16,.64,PAL['stone_d'])
 m.box(1.95,4.72,.45,.34,.14,.34,PAL['iron'])
 for x in (-2.2,2.2):
  m.box(x,.42,-1.65,.55,.84,.55,PAL['trunk'],rot=.25)
 mossy(m,-2.55,.35,1.25,.3,741); mossy(m,2.6,.3,-1.35,.26,742)
 return m
def stable():
 m=Mesh("vey_stable_f")
 m.box(0,.18,.25,4.2,.36,2.7,PAL['stone2'])
 m.box(0,1.25,1.35,4.0,2.15,.18,PAL['trunk_d'])  # back wall
 for x in (-1.95,-.65,.65,1.95):
  m.box(x,1.25,-.95,.16,2.15,.16,PAL['trunk_d'])
  m.box(x,1.25,.25,.12,2.15,.12,PAL['trunk'])
 for x in (-1.3,0,1.3):  # stall dividers + gates
  m.box(x,.72,.55,.08,1.1,1.55,PAL['trunk'])
  m.box(x,.78,-.92,1.15,.95,.07,PAL['trunk_d'])
  m.box(x,1.18,-.97,1.15,.1,.05,PAL['iron']); m.box(x,.42,-.97,1.15,.1,.05,PAL['iron'])
 m.prism_x(0,2.78,.2,4.55,1.05,3.15,PAL['roof'])
 for k in range(3):
  y=2.42+k*.3; zz=1.48-k*.42
  for s in (-1,1): m.box(0,y,.2+s*zz,4.6,.12,.34,PAL['roof_d'] if k%2 else PAL['roof'])
 m.box(0,3.36,.2,4.65,.15,.32,PAL['roof_d'])
 for x in (-1.3,0,1.3):
  m.blob(x,.32,-.35,.48,.26,.4,PAL['dry'],n=8,rings=3,seed=751+int(x*10))  # hay
  m.box(x,1.55,-1.02,.22,.3,.22,PAL['lantern'])
 m.frustum(2.35,-.7,0,.72,.3,.26,9,PAL['trunk']); m.frustum(2.35,-.7,.18,.28,.315,.31,9,PAL['iron'])
 mossy(m,-2.05,.3,-1.05,.26,754)
 return m
def well():
 m=Mesh("vey_well_g")
 m.frustum(0,0,0,.82,.78,.68,10,PAL['stone1'])
 m.frustum(0,0,.78,.95,.84,.8,10,PAL['stone3'])
 m.frustum(0,0,.72,.84,.58,.58,10,PAL['crystal'])
 for x in (-.78,.78): m.box(x,1.28,0,.14,2.2,.14,PAL['trunk_d'])
 m.prism_x(0,2.62,0,2.15,.78,1.55,PAL['roof'])
 for k in range(3):
  y=2.36+k*.26; zz=.7-k*.3
  for s in (-1,1): m.box(0,y,s*zz,2.2,.11,.3,PAL['roof_d'] if k%2 else PAL['roof'])
 m.box(0,3.05,0,2.25,.13,.28,PAL['roof_d'])
 m.frustum(0,0,1.92,2.08,.09,.09,8,PAL['trunk'])  # windlass approx vertical cap
 m.box(0,2.0,0,1.45,.12,.12,PAL['trunk'])
 m.box(0,1.58,0,.035,.78,.035,PAL['iron'])
 m.frustum(0,0,1.02,1.34,.2,.15,8,PAL['trunk_d']); m.frustum(0,0,1.3,1.38,.21,.2,8,PAL['iron'])
 m.box(.92,1.72,-.25,.2,.28,.2,PAL['lantern']); m.frustum(.92,-.25,1.86,2.03,.18,.03,6,PAL['roof_d'])
 mossy(m,-.72,.35,.5,.24,761); mossy(m,.75,.3,-.55,.22,762)
 return m
def ballista():
 m=Mesh("vey_ballista_h")
 m.box(0,.32,0,1.55,.22,2.1,PAL['trunk_d'])
 for sx in (-1,1):
  for zz in (-.75,.75):
   m.frustum(sx*.82,zz,.02,.62,.32,.32,10,PAL['trunk'])
   m.octa(sx*.86,.32,zz,.09,PAL['iron'],ry=.09)
  m.box(sx*.62,.95,.35,.14,1.05,.14,PAL['trunk'],tilt=sx*.3)
 m.box(0,1.28,.1,1.45,.2,.35,PAL['trunk'])       # cross frame
 m.box(0,1.42,-.35,.22,.18,1.85,PAL['trunk_d'])  # trough
 for sgn in (-1,1):  # bow arms swept forward
  m.box(sgn*.95,1.48,-.55,1.25,.13,.16,PAL['trunk'],rot=sgn*.5)
  m.box(sgn*1.48,1.5,-.9,.1,.34,.1,PAL['iron_l'],rot=sgn*.5)
  m.box(sgn*.72,1.5,-.28,1.15,.035,.035,PAL['cream'],rot=-sgn*.22)  # string
 m.box(0,1.56,-.75,.07,.07,1.55,PAL['cream'])    # bolt
 m.frustum(0,-1.55,1.5,1.64,.09,.005,5,PAL['iron_l'])
 m.box(0,1.62,.28,.3,.16,.05,PAL['banner'])
 m.frustum(.62,.72,.45,1.05,.3,.3,9,PAL['trunk'])  # winch drum
 m.box(-.62,.72,.85,.5,.62,.5,PAL['trunk'],rot=.3)
 return m
def supply():
 m=Mesh("vey_supply_i")
 for x,y,z,rot in [(-.7,.38,0,.1),(-.62,1.08,.05,-.15),(.35,.34,.28,.4)]:
  s=.76 if y<1 else .62; m.box(x,y,z,s,s,s,PAL['trunk'] if y<1 else PAL['trunk_d'],rot=rot)
  m.box(x,y,z-.4,s*.9,.13,.05,PAL['trunk_d'],rot=rot)
 for x,z in [(.78,-.45),(1.2,.05),(.55,.72)]:
  m.frustum(x,z,0,.8,.33,.28,10,PAL['trunk_d'])
  m.frustum(x,z,.16,.27,.345,.34,10,PAL['iron']); m.frustum(x,z,.56,.67,.315,.31,10,PAL['iron'])
  m.blob(x,.81,z,.25,.05,.25,PAL['trunk'],n=8,rings=2,seed=771)
 m.blob(-1.25,.17,.5,.32,.16,.26,PAL['cream'],n=7,rings=3,seed=772)
 m.blob(-1.05,.15,-.45,.3,.15,.24,PAL['dry'],n=7,rings=3,seed=773)
 # spear bundle
 for dx in (-.08,0,.08):
  m.frustum(1.35+dx,-.72,.05,1.75,.03,.025,6,PAL['trunk'],leanx=.12)
  m.frustum(1.47+dx,-.72,1.75,2.05,.06,.005,5,PAL['iron_l'])
 return m
def brazier():
 m=Mesh("vey_brazier_j")
 m.box(0,.1,0,.85,.2,.85,PAL['stone2'])
 m.frustum(0,0,.18,1.0,.16,.3,8,PAL['iron'])
 m.frustum(0,0,.95,1.28,.52,.62,10,PAL['iron'])
 m.frustum(0,0,1.22,1.34,.58,.55,10,PAL['ember'])
 m.octa(0,1.62,0,.2,PAL['flame'],ry=.42); m.octa(.14,1.5,.1,.12,PAL['lantern'],ry=.3)
 m.octa(-.15,1.48,-.08,.11,PAL['flame'],ry=.26)
 for a in (.5,2.6,4.7):
  m.blob(math.cos(a)*.2,1.3,math.sin(a)*.2,.28,.08,.09,PAL['trunk_d'],n=7,rings=3,seed=int(a*10)+781)
 mossy(m,.38,.22,.3,.16,785)
 return m
def banner_pole():
 m=Mesh("vey_banner_pole_k")
 m.box(0,.12,0,.55,.24,.55,PAL['stone2'])
 m.frustum(0,0,.2,3.35,.07,.05,7,PAL['trunk_d'])
 m.box(.48,3.12,0,1.05,.08,.08,PAL['trunk_d'])
 m.box(.62,2.42,0,.78,1.32,.05,PAL['banner'])
 m.octa(.62,2.62,-.04,.17,PAL['gold'],ry=.23); m.box(.62,1.86,0,.52,.2,.05,PAL['banner_d'])
 m.octa(0,3.48,0,.08,PAL['gold'],ry=.11)
 m.box(-.28,2.78,0,.2,.28,.2,PAL['lantern']); m.frustum(-.28,0,2.92,3.09,.18,.03,6,PAL['roof_d'])
 mossy(m,.25,.18,.2,.16,791)
 return m
def wall_stairs():
 m=Mesh("vey_wall_stairs_l")
 for i in range(7):
  y=.22+i*.42; z=1.35-i*.42
  m.box(0,y,z,1.35,.44,.5,PAL['stone1'] if i%2==0 else PAL['stone3'])
  m.box(-.78,y+.18,z,.2,y+.36,.46,PAL['stone2'])
  m.box(.78,y+.18,z,.2,y+.36,.46,PAL['stone2'])
 m.box(0,3.18,-1.55,1.7,.24,.85,PAL['stone2'])
 battlements(m,-.75,.75,3.52,-1.85,n=4)
 m.box(-.95,1.15,1.55,.2,.28,.2,PAL['lantern']); m.frustum(-.95,1.55,1.29,1.46,.18,.03,6,PAL['roof_d'])
 mossy(m,.85,.35,1.2,.24,801); mossy(m,-.85,.3,-.4,.22,802)
 return m
def drawbridge():
 m=Mesh("vey_drawbridge_m")
 for i in range(6):
  z=-1.25+i*.5; m.box(0,.18,z,2.3,.16,.46,PAL['trunk'] if i%2==0 else PAL['trunk_d'])
 for x in (-.95,0,.95): m.box(x,.3,0,.14,.09,3.0,PAL['iron'])
 for sx in (-1.28,1.28):
  m.box(sx,.75,1.35,.18,1.5,.18,PAL['trunk_d']); m.frustum(sx,1.35,1.5,1.82,.2,.03,6,PAL['roof'])
  for k in range(5):  # chain links diagonal
   t=k/4; m.octa(sx,.32+t*1.05,-1.15+t*2.45,.055,PAL['iron_l'],ry=.07)
  m.box(sx,1.28,1.18,.2,.28,.2,PAL['lantern'])
 mossy(m,-1.05,.28,-1.35,.2,811); mossy(m,1.1,.26,1.3,.18,812)
 return m
def lantern_post():
 m=Mesh("vey_lantern_post_n")
 m.box(0,.1,0,.5,.2,.5,PAL['stone2'])
 m.frustum(0,0,.16,1.78,.075,.052,7,PAL['trunk_d'])
 m.box(.24,1.9,0,.6,.07,.07,PAL['trunk_d'])
 m.box(.48,1.68,0,.04,.3,.04,PAL['iron']); m.box(.48,1.42,0,.23,.32,.23,PAL['lantern'])
 for dx,dz in ((.36,-.12),(.6,-.12),(.6,.12),(.36,.12)): m.box(dx,1.42,dz,.045,.36,.045,PAL['iron'])
 m.frustum(.48,0,1.58,1.78,.21,.03,6,PAL['roof_d'])
 m.box(-.22,1.55,0,.34,.5,.04,PAL['banner']); m.octa(-.22,1.6,-.03,.08,PAL['gold'],ry=.11)
 mossy(m,.18,.22,.14,.14,821)
 return m
NEW=[keep(),curtain_wall(),gatehouse(),corner_turret(),barracks(),stable(),well(),
     ballista(),supply(),brazier(),banner_pole(),wall_stairs(),drawbridge(),lantern_post()]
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
 gltf={"asset":{"version":"2.0","generator":"m2_veywatch1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
REUSED=[]
for fn in sorted(os.listdir(SRC)):
 if fn.endswith(".glb"):
  shutil.copyfile(os.path.join(SRC,fn),os.path.join(OUT,fn)); REUSED.append(read_glb(os.path.join(SRC,fn)))
assert len(REUSED)==30
ALL=REUSED+NEW; by={m.name:m for m in ALL}
def path_x(z): return .7*math.sin(z*.45)+.15
def build_ground():
 g=Mesh("ground"); r=random.Random(17); cy,sy=math.cos(.7),math.sin(.7)
 def W(u,v): return (u*cy+v*sy,0,-u*sy+v*cy)
 step=.5; v=-12.5
 while v<4:
  u=-11
  while u<11:
   cx,_,cz=W(u+step/2,v+step/2)
   vv=.5+.5*math.sin(cx*.5+cz*.75)*math.sin(cz*.55-cx*.4)
   base=shade(PAL['ground'],.90+.16*vv)
   if vv>.88: base=shade(PAL['ground_l'],.98)
   if vv<.12: base=shade(PAL['ground_d'],1.02)
   dc=math.hypot((cx+.4)*.72,(cz+1.4)*1.05)          # fort yard worn dry
   if dc<3.4: base=shade(PAL['dry'],.92+.08*vv)
   d=abs(cx-path_x(cz))
   if d<.72 and cz>-3.4: base=shade(PAL['path'],.94+.09*((int(cx*2)*13+int(cz*2)*7)%4)/3)
   elif d<1.05 and cz>-4.0: base=shade(PAL['dirt'],1.03)
   g.quad(W(u,v),W(u+step,v),W(u+step,v+step),W(u,v+step),shade(base,.99+.02*r.random()))
   u+=step
  v+=step
 return g
P=[]
def add(n,x,z,sc=1.,rot=0.): P.append((n,x,z,sc,rot))
# pine backdrop + side walls (dense calm frame)
for n,x,z,sc,rot in [("env_tree_pine_b",-7.4,-3.9,1.2,.4),("env_tree_pine_b",-5.3,-3.7,1.1,1.2),
 ("env_tree_oak_a",-3.3,-4.0,1.,.3),("env_tree_pine_b",3.8,-4.0,1.25,1.),("env_tree_pine_b",5.9,-3.6,1.1,1.4),
 ("env_tree_round_d",7.7,-3.5,.95,2.1),("env_tree_pine_b",-8.5,-2.5,1.05,.8),("env_tree_oak_a",8.6,-2.4,.9,.9),
 ("env_tree_pine_b",-8.0,-.7,1.1,2.4),("env_tree_pine_b",8.2,-.5,1.1,.6),
 ("env_tree_pine_b",-5.9,-5.7,1.05,.3),("env_tree_pine_b",-2.7,-5.9,1.,1.1),("env_tree_oak_a",.7,-6.0,.95,1.6),
 ("env_tree_pine_b",3.5,-5.8,1.05,.7),("env_tree_pine_b",6.7,-5.6,1.,2.),
 ("env_tree_pine_b",-7.0,.9,1.,1.7),("env_tree_pine_b",7.3,1.0,1.,.2)]:
 add(n,x,z,sc,rot)
# heroes: keep back-left, gatehouse foreground, barracks right, stable left
add("vey_keep_a",-3.1,-3.55,.85,3.14159)
add("vey_gatehouse_c",path_x(3.35),3.35,.8,3.14159)
add("vey_drawbridge_m",path_x(4.65),4.65,.72,3.14159)
add("vey_barracks_e",4.9,-3.05,.85,3.05)
add("vey_stable_f",-5.9,-.15,.88,2.75)
add("vey_corner_turret_d",-6.7,-3.7,.82,3.14)
add("vey_corner_turret_d",7.0,-3.8,.78,3.14)
add("vey_well_g",1.55,-.85,1.0,3.14)
add("vey_ballista_h",-2.15,.85,.9,3.35)
add("vey_supply_i",3.35,.55,1.0,-.4)
add("vey_supply_i",-4.35,1.85,.95,.9)
add("vey_wall_stairs_l",.55,-3.45,.85,3.14)
# curtain walls: back + side runs framing fort yard
for x,z,rot in [(-.35,-4.15,3.14159),(3.35,-4.25,3.14159),
                (-7.15,-1.15,1.57),(7.35,-1.25,-1.57)]:
 add("vey_curtain_wall_b",x,z,.92,rot)
# braziers / banners / lanterns along path + yard
for x,z in [(path_x(-1.55)-1.45,-1.55),(path_x(-.15)+1.5,-.15),(path_x(1.35)-1.45,1.35)]:
 add("vey_brazier_j",x,z,1.,0)
add("vey_brazier_j",3.35,-1.15,1.,0); add("vey_brazier_j",-3.7,-1.25,1.,0)
for x,z,rot in [(-.55,-2.15,3.14),(2.25,-2.0,3.14),(-3.15,1.15,3.3),(3.85,1.75,3.0)]:
 add("vey_banner_pole_k",x,z,.95,rot)
for z,side in [(-2.35,-1),(.75,1),(2.15,-1)]:
 add("vey_lantern_post_n",path_x(z)+side*1.35,z,1.,0 if side<0 else 3.14)
for z in (-2.2,-.6,1.0,2.9):
 add("env_path_stones",path_x(z),z,.9,math.atan(.7*.45*math.cos(z*.45)))
 add("env_path_pebbles",path_x(z),z,1.,math.atan(.7*.45*math.cos(z*.45)))
# undergrowth / ground variation clusters
for n,x,z,sc,rot in [("env_bush_wide_c",-6.6,1.9,1.1,.9),("env_bush_a",6.8,2.0,1.1,2.2),
 ("env_fern_clump",-3.4,-3.3,1.2,.7),("env_fern_clump",1.2,-3.5,1.2,1.9),
 ("env_mushroom_cluster",-5.8,-1.2,1.2,0),("env_rock_tall_b",5.9,-2.9,1.1,1.),
 ("env_stump",-6.0,-3.2,1.,.5),("env_fallen_log",6.0,-1.7,1.,.5),
 ("env_rock_a",-6.9,-3.1,1.,1.4),("env_rock_flat_c",7.1,-3.2,1.,.4),
 ("env_bush_berry_b",-7.7,.6,1.1,1.4),("env_bush_berry_b",7.8,.8,1.1,.4),
 ("env_leaf_litter",-2.9,.6,1.3,.6),("env_leaf_litter",5.3,.9,1.25,1.8),
 ("env_ground_moss",-2.4,2.4,1.2,.3),("env_ground_moss",2.9,2.5,1.15,1.2),
 ("env_ground_drygrass",-5.3,-3.3,1.2,.8),("env_ground_drygrass",5.5,-3.4,1.2,1.6),
 ("env_ground_dirt",-4.7,3.0,1.1,.4),("env_ground_dirt",5.0,3.1,1.1,1.3),
 ("env_bush_small_d",-1.2,-3.8,1.2,.5),("env_bush_wide_c",3.1,-3.7,1.15,1.5)]:
 add(n,x,z,sc,rot)
for z,side in [(-2.0,-1),(-1.5,1),(-.6,-1),(.2,1),(1.5,-1),(2.0,1),(3.3,-1),(3.5,1)]:
 x=path_x(z)+side*1.4
 add("env_grass_dense_c" if side<0 else "env_grass_a",x,z,1.35,abs(z))
 add("env_fern_clump" if int(abs(z)*10)%2 else "env_grass_tall_b",x+side*.65,z+.3,.95,z)
for n,z,side in [("env_flower_cream_a",-1.1,-1),("env_flower_gold_c",-.8,1),("env_flower_rose_b",.7,1),
 ("env_flower_cream_a",2.1,-1),("env_flower_gold_c",3.4,1)]:
 add(n,path_x(z)+side*1.55,z,1.4,abs(z)*2)
FLAT={"env_ground_moss","env_ground_dirt","env_ground_drygrass","env_leaf_litter","env_path_stones","env_path_pebbles"}
LANTERNS=[(path_x(-1.55)-1.45,-1.55,1.62),(path_x(-.15)+1.5,-.15,1.62),(path_x(1.35)-1.45,1.35,1.62),(3.35,-1.15,1.62),(-3.7,-1.25,1.62),(-1.72,-1.32,1.8),(1.15,-.55,1.75),(path_x(3.05)-.75,3.05,2.0)]
def render(W=480,H=270,night=False,scale=21.5,items=None,ground=True,backdrop=True):
 img=Image.new("RGB",(W,H),(26,36,52) if night else (150,172,164)); dr=ImageDraw.Draw(img,"RGBA")
 cy,sy=math.cos(.7),math.sin(.7); pitch=.62
 def proj(p):
  x,y,z=p; xr=x*cy-z*sy; zr=x*sy+z*cy
  return (W/2+xr*scale,H*.88-(y*math.cos(pitch)-zr*math.sin(pitch))*scale,zr)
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
  origin="reused envkit2 verbatim" if m in REUSED else "new veywatch1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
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
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","keep","gatehouse","turret","wall","barracks","stable","well","ballista","supply","brazier","banner_pole","stairs","lantern_post")) or s["name"] in ("env_stump","env_fallen_log") else "none_walkthrough",
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .75),3),"height_m":s["size_m"][1]},
 "anchors":{"door":[0,1.12,-1.92],"door_lantern":[-.95,1.95,-1.94],"banner":[-1.35,4.05,-1.72],"gallery":[0,5.62,-1.55],"pennant":[.42,8.82,.35]} if s["name"]=="vey_keep_a" else
  ({"lantern_l":[-.83,2.28,-.75],"lantern_r":[.83,2.28,-.75],"crest":[0,3.45,-.52],"portcullis":[0,2.25,-.5]} if s["name"]=="vey_gatehouse_c" else
  ({"lantern":[.48,1.42,0]} if s["name"]=="vey_lantern_post_n" else
  ({"flame":[0,1.62,0]} if s["name"]=="vey_brazier_j" else
  ({"banner":[.62,2.42,0],"lantern":[-.28,2.78,0]} if s["name"]=="vey_banner_pole_k" else
  ({"bucket":[0,1.18,0],"lantern":[.92,1.72,-.25]} if s["name"]=="vey_well_g" else {}))))),
 "lod1":"halve blob rings/segments; drop moss/stone patches; battlements halve; shingle rows -> 2 bands; canopy -> 2 blobs",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":round(sc,3),"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"total tris",sum(s['tris'] for s in stats))
