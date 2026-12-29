from PIL import Image, ImageDraw, ImageFont
import math, os
W,H=1800,1150
img=Image.new('RGB',(W,H),(24,28,26)); d=ImageDraw.Draw(img,'RGBA')
def font(s,b=False):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
 return ImageFont.truetype(p,s)
# main map bounds
mx,my,mw,mh=50,90,1240,700
def P(x,y): return (mx+x/3400*mw,my+y/1500*mh)
# terrain bands
d.rounded_rectangle([mx,my,mx+mw,my+mh],18,fill=(62,72,55),outline=(180,190,170),width=3)
for x,c in [(0,(86,78,62)),(900,(76,74,58)),(1700,(66,70,54)),(2480,(58,82,58))]:
 d.rectangle([P(x,150)[0],P(x,150)[1],mx+mw,P(3400,1350)[1]],fill=c)
# cliffs/corruption edges
d.rectangle([mx,my,mx+mw,P(0,150)[1]],fill=(48,48,52)); d.rectangle([mx,P(0,1350)[1],mx+mw,my+mh],fill=(54,38,62))
d.text(P(1500,55),'NORTH CLIFF',font=font(20,True),fill=(210,210,210),anchor='mm')
d.text(P(1500,1430),'SOUTH CORRUPTION',font=font(20,True),fill=(220,190,235),anchor='mm')
# plaza
cx,cy=P(2960,750); rx,ry=430/3400*mw,300/1500*mh
d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=(105,118,88),outline=(230,220,170),width=3)
d.ellipse([cx-rx*.62,cy-ry*.62,cx+rx*.62,cy+ry*.62],fill=(128,128,122))
# pools
pools=[(1050,980),(1650,1040),(1950,460),(2050,1160),(520,1180)]
for x,y in pools:
 px,py=P(x,y); d.ellipse([px-34,py-18,px+34,py+18],fill=(116,54,145),outline=(205,140,230),width=2)
# road catmull
pts=[(300,860),(700,780),(1150,700),(1550,760),(1850,720),(2100,760),(2450,700),(2750,720),(3050,760)]
road=[]
for i in range(len(pts)-1):
 p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,len(pts)-1)]
 for s in range(24):
  t=s/24; road.append(tuple(.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t**3) for k in range(2)))
road.append(pts[-1]); rp=[P(*p) for p in road]
d.line(rp,fill=(190,165,118),width=22,joint='curve'); d.line(rp,fill=(220,200,150),width=4,joint='curve')
# blockers/gates
for x,y,w,h in [(1220,150,60,300),(1220,980,60,370),(2420,150,60,470),(2420,780,60,570)]:
 d.rectangle([*P(x,y),*P(x+w,y+h)],fill=(45,45,50))
# houses
for x,y,w,h in [(2780,460,210,150),(3050,430,240,165),(2820,1040,220,155),(3100,1020,200,145)]:
 d.rectangle([*P(x-w/2,y-h/2),*P(x+w/2,y+h/2)],fill=(150,96,62),outline=(240,210,170),width=2)
# crater/boss arena
px,py=P(300,920); d.ellipse([px-48,py-34,px+48,py+34],fill=(42,36,34),outline=(255,150,80),width=4); d.ellipse([px-24,py-16,px+24,py+16],fill=(120,64,40))
px,py=P(2100,700); d.ellipse([px-70,py-62,px+70,py+62],outline=(255,210,120),width=4)
for a in [35,95,155,215,275,335]:
 q=P(2100+math.cos(math.radians(a))*190,700+math.sin(math.radians(a))*190); d.ellipse([q[0]-7,q[1]-7,q[0]+7,q[1]+7],fill=(235,230,210))
# markers
marks=[(1,300,920,'Crater / wake'),(2,620,560,'Sanctuary'),(3,1250,560,'Gate chokepoint'),(4,2100,700,'Remnant boss'),(5,2450,700,'Resonance gate'),(6,2960,750,'Briarford')]
for n,x,y,label in marks:
 px,py=P(x,y); d.ellipse([px-24,py-24,px+24,py+24],fill=(245,200,70),outline=(20,20,20),width=3); d.text((px,py),str(n),font=font(26,True),fill=(20,20,20),anchor='mm')
 d.text((px,py-42),label,font=font(21,True),fill='white',stroke_width=3,stroke_fill=(0,0,0),anchor='mm')
d.text((50,35),'CHAPTER 1 — TOP-DOWN LAYOUT (candidate)',font=font(34,True),fill='white')
d.text((mx,my+mh+18),'Main route west → east. Source: game/scripts/world/west_layout.gd coordinates.',font=font(20),fill=(220,220,210))
# inset Briarford local
ix,iy,iw,ih=1340,90,410,700
d.rounded_rectangle([ix,iy,ix+iw,iy+ih],16,fill=(38,46,42),outline=(190,200,180),width=3)
d.text((ix+iw/2,iy+32),'BRIARFORD LOCAL',font=font(25,True),fill='white',anchor='mm')
d.text((ix+iw/2,iy+62),'greybox metres, separate scale',font=font(17),fill=(210,215,205),anchor='mm')
def Q(x,z): return (ix+35+(x+24)/82*(iw-70),iy+105+(z+42)/72*(ih-150))
# local roads
for a,b in [((4,22),(0,0)),((0,0),(-15,-13)),((0,0),(29,5)),((0,0),(-14,10)),((0,0),(48,-36)),((0,0),(0,18))]:
 d.line([Q(*a),Q(*b)],fill=(205,180,130),width=7)
d.ellipse([Q(-6,-6)[0],Q(-6,-6)[1],Q(6,6)[0],Q(6,6)[1]],fill=(130,130,125),outline=(240,220,170),width=2)
local=[(6,0,0,'Plaza/well'),(7,-15,-13,'Shrine'),(8,-14,10,'Orchard'),(9,29,5,'Ford/combat'),(10,48,-36,'Veywatch'),(11,0,18,'Banner shrine'),(12,4,22,'Spawn street')]
for n,x,z,label in local:
 px,py=Q(x,z); d.ellipse([px-18,py-18,px+18,py+18],fill=(110,205,220),outline=(10,20,25),width=2); d.text((px,py),str(n),font=font(18,True),fill=(10,20,25),anchor='mm')
 d.text((px+22,py),label,font=font(17,True),fill='white',stroke_width=2,stroke_fill=(0,0,0),anchor='lm')
# legend
ly=875
d.text((50,ly),'1 Crater   2 Sanctuary/Dawnbrand   3 Gate chokepoint   4 Remnant   5 Resonance/sealed gate   6 Briarford meal/close',font=font(24,True),fill='white')
d.text((50,ly+45),'Branches: corruption pools (purple), battlefield road, orchard, ford, Veywatch, Banner shrine. Open soft gating, no borders.',font=font(22),fill=(225,225,215))
d.text((50,ly+92),'Honest source: schematic rendered from west_layout.gd + greybox/interactable positions. Not an in-engine capture; scales are not unified yet.',font=font(21),fill=(255,215,150))
d.text((50,ly+132),'Candidate only. Chapter 1 NOT READY, Gate 1A 0/18.',font=font(21,True),fill=(255,180,160))
out=os.path.expanduser('~/workspace/Eclipsia/studio/evidence/ch1-topdown-2026-12-29/ch1_topdown_layout.png'); img.save(out); print(out)
