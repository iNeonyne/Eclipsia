#!/usr/bin/env python3
"""M2 watch1 candidate: watchtower biome, Robert-K muted Cainos, QC75.
Reuse envkit2 30 GLBs verbatim + 12 new watch meshes (tower/fence/gate/crates/
rack/dummy/woodpile/lantern/signpost/campfire/tent/cart). Dense calm palisade
yard, S path gate->tower, pines, lanterns. Python GLBs vertex colours flat, metres +Y
base y=0 facing -Z. No raw/spend/publish/push/integration."""
import json,math,os,random,shutil,struct,zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC=os.path.join(WS,"m2envkit2"); OUT=os.path.join(WS,"m2watch1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def shade(c,f): return tuple(min(1,max(0,x*f)) for x in c)
PAL=dict(trunk=C("#5E4632"),trunk_d=C("#4A3728"),dead=C("#5C4B3A"),dead_d=C("#46382C"),
 leaf1=C("#5A6C34"),leaf3=C("#485C30"),leaf4=C("#76824A"),moss=C("#67763E"),moss_d=C("#526233"),
 stone1=C("#94907F"),stone2=C("#7E7A6C"),stone3=C("#A39E8C"),stone_d=C("#666257"),
 iron=C("#3E4248"),iron_l=C("#565C63"),roof=C("#8A7160"),roof_d=C("#5A4638"),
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
def watchtower():
 m=Mesh("watch_tower_main_a")
 m.box(0,.18,0,3.4,.36,3.4,PAL['stone2'])                    # plinth
 m.frustum(0,0,.3,3.1,1.55,1.28,8,PAL['stone1'],phase=math.pi/8)  # tapered stone shaft
 for y in (1.0,1.85,2.7): m.frustum(0,0,y,y+.14,1.52-.09*y,1.5-.09*y,8,PAL['stone_d'],phase=math.pi/8)
 # stone patches front
 for x,y in [(-.7,1.4),(.55,2.2),(-.35,2.95),(.8,1.15)]:
  m.box(x,y,-1.32+.06*y,.42,.3,.07,PAL['stone3'] if x<0 else PAL['stone2'])
 # timber gallery deck + posts + rails
 m.box(0,3.28,0,3.3,.22,3.3,PAL['trunk'])
 for dx in (-1.45,1.45):
  for dz in (-1.45,1.45):
   m.box(dx,3.95,dz,.17,1.15,.17,PAL['trunk_d'])
   m.box(dx*.82,2.95,dz*.82,.13,.85,.13,PAL['trunk_d'],rot=.6)  # braces approx
 for s in (-1,1):
  m.box(0,4.02,s*1.5,3.15,.1,.1,PAL['trunk']); m.box(0,3.62,s*1.5,3.15,.08,.08,PAL['trunk_d'])
  m.box(s*1.5,4.02,0,.1,.1,3.15,PAL['trunk']); m.box(s*1.5,3.62,0,.08,.08,3.15,PAL['trunk_d'])
  for i in range(5):
   t=-1.2+i*.6
   m.box(t,3.82,s*1.5,.07,.5,.07,PAL['trunk_d']); m.box(s*1.5,3.82,t,.07,.5,.07,PAL['trunk_d'])
 # cabin under roof, lit windows front/side
 m.box(0,4.15,.25,2.1,1.55,1.9,PAL['cream'])
 for x in (-.75,-.25,.25,.75): m.box(x,4.15,-.72,.12,1.5,.06,PAL['trunk'])
 m.box(0,4.85,-.72,2.14,.13,.06,PAL['trunk']); m.box(0,3.5,-.72,2.14,.13,.06,PAL['trunk'])
 for x in (-.5,.5):
  m.box(x,4.25,-.74,.42,.55,.06,PAL['lantern']); m.box(x,4.25,-.78,.05,.55,.04,PAL['trunk_d'])
  m.box(x,4.25,-.78,.42,.05,.04,PAL['trunk_d'])
 for s in (-1,1): m.box(s*1.06,4.25,.25,.06,.5,.44,PAL['lantern'])
 # steep shingle pyramid roof (4-sided frustum) + rows + finial + banner pole
 m.frustum(0,.2,4.9,6.55,2.05,.12,4,PAL['roof'],phase=math.pi/4)
 for k in range(4):
  y=5.12+k*.36; r=1.82-k*.44
  m.frustum(0,.2,y,y+.13,r,r-.16,4,PAL['roof_d'] if k%2 else PAL['roof'],phase=math.pi/4)
 m.frustum(0,.2,6.5,7.15,.06,.03,6,PAL['iron'])
 m.octa(0,7.22,.2,.09,PAL['gold'],ry=.12)
 m.box(.34,6.95,.2,.62,.3,.04,PAL['banner'])                 # pennant
 m.box(.62,6.95,.2,.16,.18,.045,PAL['gold'])
 # door front -Z with arch, steps, lantern beside
 m.box(0,1.05,-1.42,.82,1.75,.12,PAL['door'])
 m.frustum(0,-1.42,1.9,2.18,.41,.41,9,PAL['door'])
 for x in (-.26,0,.26): m.box(x,1.05,-1.5,.06,1.6,.04,PAL['iron'])
 m.octa(.28,1.05,-1.53,.055,PAL['gold'])
 m.box(0,.1,-1.95,1.35,.2,.7,PAL['stone3']); m.box(0,.26,-1.72,1.1,.14,.45,PAL['stone2'])
 m.box(-.78,2.05,-1.5,.05,.35,.05,PAL['iron']); m.box(-.78,1.78,-1.52,.2,.27,.2,PAL['lantern'])
 m.frustum(-.78,-1.52,1.92,2.08,.17,.03,6,PAL['roof_d'])
 # arrow slits up shaft
 for y in (2.45,2.95):
  m.box(.55,y,-1.3+.05*y,.13,.5,.07,PAL['iron']); m.box(-.55,y-.35,-1.32+.05*y,.13,.44,.07,PAL['iron'])
 # banner hanging from gallery front
 m.box(1.05,3.1,-1.62,1.0,.08,.06,PAL['trunk_d'])
 m.box(1.05,2.55,-1.62,.78,1.0,.05,PAL['banner'])
 m.octa(1.05,2.62,-1.66,.17,PAL['gold'],ry=.22); m.box(1.05,2.12,-1.62,.5,.16,.05,PAL['banner_d'])
 # barrels/crate at base, moss
 for x,z in [(-1.55,-.9),(-1.85,-.25)]:
  m.frustum(x,z,0,.72,.3,.26,9,PAL['trunk']); m.frustum(x,z,.18,.28,.315,.31,9,PAL['iron'])
  m.frustum(x,z,.52,.62,.29,.285,9,PAL['iron'])
 m.box(1.6,.32,-.8,.64,.64,.64,PAL['trunk'],rot=.3); m.box(1.6,.32,-1.13,.6,.12,.05,PAL['trunk_d'],rot=.3)
 mossy(m,-1.3,.4,1.1,.34,501); mossy(m,1.35,.35,-1.2,.26,502); mossy(m,-.9,3.35,1.4,.22,503)
 return m
def fence_wood():
 m=Mesh("watch_fence_wood_b")  # 2.4m palisade-ish fence along x
 for x in (-1.15,1.15):
  m.box(x,.6,0,.17,1.2,.17,PAL['trunk_d']); m.frustum(x,0,1.2,1.42,.14,.02,6,PAL['trunk'])
 for y in (.42,.92): m.box(0,y,.07,2.35,.09,.06,PAL['trunk'])
 r=random.Random(511)
 for i in range(8):
  x=-.98+i*.28; h=1.08+r.uniform(-.07,.09)
  m.box(x,h/2,-.02,.2,h,.09,[PAL['trunk'],PAL['trunk_d']][i%2],tilt=r.uniform(-.03,.03))
  m.frustum(x,-.02,h,h+.17,.13,.01,4,PAL['trunk_d'],phase=math.pi/4)
 mossy(m,-1.1,.1,.16,.16,512); mossy(m,.9,.08,-.14,.14,513)
 return m
def gate_wood():
 m=Mesh("watch_gate_wood_c")
 for x in (-1.3,1.3):
  m.box(x,.14,0,.6,.28,.6,PAL['stone2']); m.box(x,1.25,0,.34,2.3,.34,PAL['trunk_d'])
  m.frustum(x,0,2.4,2.78,.3,.04,6,PAL['roof'])
  sx=x-.45 if x>0 else x+.45
  m.box(sx,2.15,0,.05,.3,.05,PAL['iron']); m.box(sx,1.9,0,.2,.28,.2,PAL['lantern'])
  m.frustum(sx,0,2.04,2.2,.17,.03,6,PAL['roof_d'])
 m.box(0,2.52,0,3.15,.2,.26,PAL['trunk'])                     # lintel
 m.box(0,2.52,-.16,.9,.34,.05,PAL['banner']); m.octa(0,2.52,-.2,.1,PAL['gold'],ry=.13)
 for sgn in (-1,1):  # open plank leaves angled back
  for k in range(3):
   x=sgn*(1.02-.24*k); z=.14*k
   m.box(x,.78,z,.42,1.45,.08,PAL['trunk'] if k%2==0 else PAL['trunk_d'],rot=-sgn*.55)
  m.box(sgn*.8,1.3,.14,1.0,.1,.06,PAL['iron'],rot=-sgn*.55)
  m.box(sgn*.8,.35,.14,1.0,.1,.06,PAL['iron'],rot=-sgn*.55)
 mossy(m,-1.35,.12,.28,.2,521); mossy(m,1.4,.1,-.22,.18,522)
 return m
def crates_barrels():
 m=Mesh("watch_crates_barrels_d")
 m.box(-.45,.36,0,.72,.72,.72,PAL['trunk'],rot=.12)
 m.box(-.45,.36,-.38,.66,.13,.05,PAL['trunk_d'],rot=.12); m.box(-.45,.36,-.38,.13,.66,.05,PAL['trunk_d'],rot=.12)
 m.box(-.38,1.02,.05,.56,.56,.56,PAL['trunk_d'],rot=-.18)
 m.box(.55,.3,.18,.6,.6,.6,PAL['trunk'],rot=.4)
 for x,z in [(.62,-.5),(1.05,-.05)]:
  m.frustum(x,z,0,.78,.32,.27,10,PAL['trunk_d'])
  m.frustum(x,z,.16,.27,.335,.33,10,PAL['iron']); m.frustum(x,z,.55,.66,.305,.3,10,PAL['iron'])
  m.blob(x,.79,z,.24,.05,.24,PAL['trunk'],n=8,rings=2,seed=531)
 m.blob(-.95,.16,.45,.3,.15,.24,PAL['cream'],n=7,rings=3,seed=532)  # sack
 m.frustum(-.95,.45,.28,.44,.09,.13,7,PAL['dry'])
 return m
def weapon_rack():
 m=Mesh("watch_weapon_rack_e")
 for x in (-.85,.85): m.box(x,.65,0,.12,1.3,.12,PAL['trunk_d'])
 m.box(0,1.22,0,1.85,.1,.1,PAL['trunk']); m.box(0,.28,0,1.85,.09,.09,PAL['trunk'])
 m.box(0,.07,.12,1.9,.14,.4,PAL['trunk_d'])
 for i,x in enumerate((-.62,-.22,.18,.58)):  # spears leaning
  m.frustum(x,0,.1,1.95,.035,.028,6,PAL['trunk'],leanx=.14)
  m.frustum(x+.15,0,1.95,2.32,.07,.005,5,PAL['iron_l'])
 # round shield hanging
 m.frustum(-.45,-.16,.62,1.32,.36,.36,12,PAL['banner'])
 m.octa(-.45,.97,-.2,.11,PAL['gold'],ry=.11)
 m.box(.55,.82,-.14,.5,.85,.06,PAL['iron_l'],rot=.15)         # kite shield
 m.box(.55,.82,-.18,.12,.7,.04,PAL['banner'],rot=.15)
 return m
def training_dummy():
 m=Mesh("watch_training_dummy_f")
 m.box(0,.08,0,.9,.16,.7,PAL['stone2'])
 m.frustum(0,0,.1,1.75,.09,.07,7,PAL['trunk_d'])
 m.box(0,1.42,0,1.15,.11,.11,PAL['trunk'])
 m.frustum(0,0,.72,1.52,.3,.24,9,PAL['dry'])                  # straw body
 for y in (.9,1.18,1.44): m.frustum(0,0,y,y+.09,.315-.05*(y-.9),.3-.05*(y-.9),9,PAL['dirt'])
 m.blob(0,1.78,0,.2,.23,.19,PAL['dry'],n=8,rings=3,seed=541)  # head
 m.frustum(0,0,1.92,2.12,.3,.05,8,PAL['trunk'])               # straw hat
 for sgn in (-1,1):
  m.frustum(sgn*.42,0,1.28,1.5,.11,.09,7,PAL['dry'],leanx=sgn*.1)
 m.box(0,1.12,-.3,.34,.44,.05,PAL['banner']); m.octa(0,1.12,-.34,.08,PAL['cream'],ry=.1)
 return m
def woodpile():
 m=Mesh("watch_woodpile_g")
 r=random.Random(551)
 for row,(y,n) in enumerate(((.17,4),(.46,3),(.73,2))):
  for i in range(n):
   x=(i-(n-1)/2)*.36+r.uniform(-.02,.02)
   # log along z: stacked frustum rings approx via blobs row
   for z in (-.42,-.14,.14,.42):
    m.blob(x,y,z,.17,.17,.16,PAL['trunk'] if (i+row)%2==0 else PAL['trunk_d'],n=6,rings=2,seed=552+i+row)
   m.blob(x,y,-.6,.14,.14,.05,PAL['cream'],n=8,rings=2,seed=560+i)
 for x in (-.85,.85): m.box(x,.45,0,.1,.9,.1,PAL['trunk_d'],tilt=.1 if x<0 else -.1)
 m.box(.55,.16,-.75,.3,.32,.3,PAL['trunk'],rot=.5)            # chopping block
 m.box(.55,.42,-.75,.05,.3,.05,PAL['trunk_d'],tilt=.4)        # axe handle
 m.box(.66,.55,-.75,.2,.14,.04,PAL['iron_l'],tilt=.4)
 return m
def lantern_post():
 m=Mesh("watch_lantern_post_h")
 m.box(0,.09,0,.44,.18,.44,PAL['stone2'])
 m.frustum(0,0,.15,1.6,.07,.05,7,PAL['trunk_d'])
 m.box(.22,1.72,0,.55,.07,.07,PAL['trunk_d'])                 # arm
 m.box(.44,1.52,0,.04,.28,.04,PAL['iron']); m.box(.44,1.28,0,.22,.3,.22,PAL['lantern'])
 for dx,dz in ((.33,-.11),(.55,-.11),(.55,.11),(.33,.11)): m.box(dx,1.28,dz,.045,.34,.045,PAL['iron'])
 m.frustum(.44,0,1.43,1.62,.2,.03,6,PAL['roof_d'])
 mossy(m,.16,.2,.12,.13,571)
 return m
def signpost():
 m=Mesh("watch_signpost_i")
 m.frustum(0,0,0,1.85,.08,.06,7,PAL['trunk_d'])
 m.frustum(0,0,1.85,2.05,.16,.02,6,PAL['roof_d'])
 for y,rot,ln in [(1.58,-.35,.95),(1.24,.3,.8)]:
  m.box(math.cos(rot)*ln/2,y,math.sin(rot)*ln/2,ln,.2,.05,PAL['trunk'],rot=-rot)
  m.box(math.cos(rot)*(ln-.18),y,math.sin(rot)*(ln-.18)-.04,.3,.07,.03,PAL['cream'],rot=-rot)
 m.blob(-.25,.14,.2,.26,.13,.2,PAL['stone2'],n=7,rings=3,seed=581)
 mossy(m,.22,.1,-.15,.15,582)
 return m
def campfire():
 m=Mesh("watch_campfire_j")
 r=random.Random(591)
 for i in range(9):
  a=i/9*6.283; m.blob(math.cos(a)*.52,.1,math.sin(a)*.52,.17,.12,.15,
                      PAL['stone2'] if i%2 else PAL['stone1'],n=6,rings=3,seed=592+i)
 for a in (.4,2.5,4.6):
  m.blob(math.cos(a)*.18,.13,math.sin(a)*.18,.3,.09,.1,PAL['trunk_d'],n=7,rings=3,seed=int(a*10)+595)
 m.blob(0,.2,0,.26,.13,.24,PAL['ember'],n=8,rings=3,seed=598)
 m.octa(0,.48,0,.16,PAL['flame'],ry=.34); m.octa(.1,.4,.08,.1,PAL['lantern'],ry=.24)
 m.octa(-.12,.38,-.06,.09,PAL['flame'],ry=.2)
 for x,z,rot in [(-.95,.3,.9),(.95,.35,-.9),(0,1.0,0)]:        # log benches
  m.box(x,.2,z,1.15,.24,.3,PAL['trunk'],rot=rot)
 m.frustum(.75,-.55,0,.5,.16,.13,8,PAL['iron'])               # pot
 return m
def tent():
 m=Mesh("watch_tent_k")
 m.prism_x(0,.78,0,2.0,1.56,1.9,PAL['canvas'])
 m.box(0,1.6,0,2.1,.09,.14,PAL['trunk_d'])
 for x in (-1.02,1.02): m.frustum(x,0,0,1.72,.045,.035,6,PAL['trunk_d'])
 m.box(-1.0,.62,0,.06,1.05,.72,PAL['door'])                   # door flap end
 m.box(-1.04,1.05,0,.05,.3,.4,PAL['canvas_d'])
 for s in (-1,1):
  for x in (-.7,.7):
   m.box(x,.5,s*1.05,.04,1.0,.04,PAL['iron'],tilt=s*.25)     # guy stakes approx
 m.box(.45,.28,-1.05,.55,.56,.55,PAL['trunk'],rot=.25)
 m.blob(-.4,.15,-1.0,.28,.14,.22,PAL['cream'],n=7,rings=3,seed=601)
 return m
def cart():
 m=Mesh("watch_cart_l")
 m.box(0,.78,0,1.9,.16,1.15,PAL['trunk'])
 for s in (-1,1):
  m.box(0,1.05,s*.55,1.9,.42,.08,PAL['trunk_d'])
  for x in (-.8,-.27,.27,.8): m.box(x,1.05,s*.6,.09,.46,.06,PAL['trunk'])
 for x in (-.92,.92): m.box(x,1.02,0,.08,.4,1.1,PAL['trunk_d'])
 for s in (-1,1):  # wheels
  m.frustum(-.15,s*.66,.08,.92,.44,.44,12,PAL['trunk_d'])
  m.octa(-.15,.5,s*.7,.12,PAL['iron'],ry=.12)
  for a in (0,1.57,3.14,4.71):
   m.box(-.15+math.cos(a)*.22,.5+math.sin(a)*.22,s*.68,.07,.4,.05,PAL['trunk'],tilt=math.cos(a)*.9)
 m.box(1.35,.62,.32,1.05,.08,.08,PAL['trunk_d'],tilt=-.18)    # shafts
 m.box(1.35,.62,-.32,1.05,.08,.08,PAL['trunk_d'],tilt=-.18)
 m.blob(-.45,1.05,0,.5,.3,.42,PAL['dry'],n=8,rings=3,seed=611)  # hay
 m.blob(.35,1.02,.15,.42,.26,.36,PAL['cream'],n=7,rings=3,seed=612)  # sacks
 m.frustum(.62,-.3,.86,1.5,.24,.2,9,PAL['trunk'])
 return m
NEW=[watchtower(),fence_wood(),gate_wood(),crates_barrels(),weapon_rack(),training_dummy(),
     woodpile(),lantern_post(),signpost(),campfire(),tent(),cart()]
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
 gltf={"asset":{"version":"2.0","generator":"m2_watch1.py (Python, candidate)"},"scene":0,"scenes":[{"nodes":[0]}],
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
   dc=math.hypot((cx+.6)*.85,(cz+2.2)*1.15)          # tower yard worn dry
   if dc<2.6: base=shade(PAL['dry'],.92+.08*vv)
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
# heroes: tower back-left of path, gate foreground, camp right
add("watch_tower_main_a",-1.9,-2.6,1.05,3.14159)
add("watch_gate_wood_c",path_x(2.75),2.75,.95,3.14159)
add("watch_tent_k",5.0,-1.2,1.1,-.5)
add("watch_campfire_j",3.6,.35,1.15,.4)
add("watch_cart_l",-4.9,.55,1.05,.55)
add("watch_training_dummy_f",-3.6,-.7,1.25,3.3)
add("watch_weapon_rack_e",.9,-2.5,1.15,3.0)
add("watch_woodpile_g",-4.3,-2.3,1.15,.35)
add("watch_crates_barrels_d",1.9,-1.2,1.15,-.4)
add("watch_crates_barrels_d",-5.6,2.1,1.0,.9)
add("watch_signpost_i",path_x(1.9)-1.35,1.9,1.15,.3)
# fence runs flanking foreground + side runs (palisade yard)
for x,z,rot in [(-3.2,2.85,.05),(-5.5,2.7,.11),(3.9,2.9,-.05),(6.2,2.75,-.1),
                (-6.3,.2,1.42),(6.5,-.1,-1.45),(-6.5,-2.2,1.52),(6.6,-2.5,-1.52)]:
 add("watch_fence_wood_b",x,z,1.,rot)
# lanterns along path + yard
for z,side in [(-1.6,-1),(-.3,1),(1.1,-1)]:
 add("watch_lantern_post_h",path_x(z)+side*1.3,z,1.,0 if side<0 else 3.14)
add("watch_lantern_post_h",2.9,-2.2,1.,3.14)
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
LANTERNS=[(path_x(-1.6)-.86,-1.6,1.28),(path_x(-.3)+.86,-.3,1.28),(path_x(1.1)-.86,1.1,1.28),
 (2.46,-2.2,1.28),(-1.12,-1.08,1.87),(1.72,2.75,1.8),(3.6,.35,.55)]
def render(W=480,H=270,night=False,scale=25.0,items=None,ground=True,backdrop=True):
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
  origin="reused envkit2 verbatim" if m in REUSED else "new watch1"))
 print(m.name,len(m.tris),stats[-1]["size_m"],stats[-1]["origin"])
render().save(os.path.join(OUT,"proof_scene_480x270_day.png"))
render(night=True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1152,1260),(186,194,180)); dr=ImageDraw.Draw(sheet)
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
 "collision":{"type":"cylinder" if any(k in s["name"] for k in ("tree","rock","tower","gate","fence","lantern_post","crates","rack","dummy","woodpile","tent","cart","campfire")) or s["name"] in ("env_stump","env_fallen_log") else "none_walkthrough",
  "radius_m":round(min(s["size_m"][0],s["size_m"][2])/2*(.32 if "tree" in s["name"] else .75),3),"height_m":s["size_m"][1]},
 "anchors":{"door":[0,1.05,-1.42],"door_lantern":[-.78,1.78,-1.52],"banner":[1.05,2.55,-1.62],"gallery":[0,3.39,0],"pennant":[.34,6.95,.2]} if s["name"]=="watch_tower_main_a" else
  ({"lantern_l":[-.85,1.9,0],"lantern_r":[.85,1.9,0],"crest":[0,2.52,-.16]} if s["name"]=="watch_gate_wood_c" else
  ({"lantern":[.44,1.28,0]} if s["name"]=="watch_lantern_post_h" else
  ({"flame":[0,.48,0]} if s["name"]=="watch_campfire_j" else {}))),
 "lod1":"halve blob rings/segments; drop moss/flowers/stone patches; fence pickets halve; tower rails -> solid band; canopy -> 2 blobs",
 "y_sort":"base origin y=0"} for s in stats}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"mesh":n,"x":round(x,3),"z":round(z,3),"scale":round(sc,3),"rot":round(rot,3)} for n,x,z,sc,rot in P],
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("placements",len(P),"meshes",len(ALL),"new",len(NEW),"total tris",sum(s['tris'] for s in stats))
