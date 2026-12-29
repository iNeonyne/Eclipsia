from PIL import Image, ImageDraw, ImageFont
import math, os
W,H=1920,1080
img=Image.new('RGB',(W,H),(22,26,28)); d=ImageDraw.Draw(img,'RGBA')
def font(s,b=False):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
 return ImageFont.truetype(p,s)
# isometric-ish projection of west_layout coords 3400x1500
# screen x = east, screen y = south compressed + slight east tilt
OX,OY=90,150; SX=1740/3400; SY=620/1500
def P(x,y,z=0): return (OX+x*SX+(y-750)*0.06, OY+y*SY - z)
def poly(pts,fill,outline=None,w=1): d.polygon(pts,fill=fill,outline=outline,width=w)
# ground slab with side face
corners=[P(0,0),P(3400,0),P(3400,1500),P(0,1500)]
poly([corners[3],corners[2],(corners[2][0],corners[2][1]+46),(corners[3][0],corners[3][1]+46)],(52,46,40))
poly(corners,(74,84,58),(190,200,175),3)
# terrain bands west ash -> east grass
for x,c in [(0,(96,84,64)),(900,(84,80,60)),(1700,(72,78,56)),(2480,(62,88,60))]:
 poly([P(x,150),P(3400,150),P(3400,1350),P(x,1350)],c)
# north cliff / south corruption, extruded
poly([P(0,0),P(3400,0),P(3400,150),P(0,150)],(58,58,64))
for x in range(0,3400,170):
 poly([P(x,150),P(x+85,40),P(x+170,150)],(70,70,78))
poly([P(0,1350),P(3400,1350),P(3400,1500),P(0,1500)],(66,42,78))
d.text(P(1700,70),'NORTH CLIFF',font=font(20,True),fill=(215,215,215),anchor='mm')
d.text(P(1700,1430),'SOUTH CORRUPTION',font=font(20,True),fill=(230,200,245),anchor='mm')
# corruption pools
for x,y in [(1050,980),(1650,1040),(1950,460),(2050,1160),(520,1180)]:
 px,py=P(x,y); d.ellipse([px-46,py-20,px+46,py+20],fill=(122,56,152),outline=(215,150,240),width=2)
# plaza
cx,cy=P(2960,750); rx,ry=430*SX,300*SY
d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=(110,122,90),outline=(235,225,175),width=3)
d.ellipse([cx-rx*.62,cy-ry*.62,cx+rx*.62,cy+ry*.62],fill=(134,134,128))
# road
pts=[(300,860),(700,780),(1150,700),(1550,760),(1850,720),(2100,760),(2450,700),(2750,720),(3050,760)]
road=[]
for i in range(len(pts)-1):
 p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,len(pts)-1)]
 for s in range(24):
  t=s/24; road.append(tuple(.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t**3) for k in range(2)))
road.append(pts[-1]); rp=[P(*p) for p in road]
d.line(rp,fill=(196,170,122),width=26,joint='curve'); d.line(rp,fill=(226,206,156),width=5,joint='curve')
# blockers as walls with height
def box(x,y,w,h,z,top,side):
 a,b,c,e=P(x,y),P(x+w,y),P(x+w,y+h),P(x,y+h)
 poly([e,c,(c[0],c[1]-z),(e[0],e[1]-z)],side)
 poly([(a[0],a[1]-z),(b[0],b[1]-z),(c[0],c[1]-z),(e[0],e[1]-z)],top,(20,20,20),1)
for x,y,w,h in [(1220,150,60,300),(1220,980,60,370),(2420,150,60,470),(2420,780,60,570)]:
 box(x,y,w,h,34,(86,86,94),(56,56,64))
# houses with roofs
for x,y,w,h in [(2780,460,210,150),(3050,430,240,165),(2820,1040,220,155),(3100,1020,200,145)]:
 box(x-w/2,y-h/2,w,h,42,(168,118,78),(120,84,56))
 a,b=P(x-w/2,y),P(x+w/2,y); m=P(x,y,78)
 poly([ (a[0],a[1]-42),m,(b[0],b[1]-42)],(146,72,52),(40,24,18),2)
# trees / columns / banners (from PROPS, simplified)
props=[(470,700,'c'),(820,860,'c'),(700,700,'b'),(1080,820,'b'),(240,620,'t'),(1250,560,'g'),(1400,640,'b'),(1580,560,'t'),(1920,470,'b'),(2340,960,'b'),(2680,920,'t'),(3180,600,'t'),(3260,760,'g')]
for x,y,k in props:
 px,py=P(x,y)
 if k=='t':
  d.line([px,py,px,py-34],fill=(90,64,40),width=6); d.ellipse([px-24,py-72,px+24,py-28],fill=(62,104,58),outline=(30,60,30),width=2)
 elif k=='c':
  d.rectangle([px-7,py-58,px+7,py],fill=(215,210,195),outline=(90,90,85)); d.rectangle([px-12,py-66,px+12,py-56],fill=(230,225,205))
 elif k=='g':
  d.rectangle([px-34,py-64,px-24,py],fill=(200,195,180)); d.rectangle([px+24,py-64,px+34,py],fill=(200,195,180)); d.rectangle([px-38,py-74,px+38,py-60],fill=(170,160,140))
 else:
  d.line([px,py,px,py-56],fill=(80,60,40),width=5); poly([(px,py-56),(px+30,py-48),(px,py-38)],(168,52,48))
# crater + boss arena
px,py=P(300,920); d.ellipse([px-58,py-30,px+58,py+30],fill=(44,38,36),outline=(255,155,85),width=4); d.ellipse([px-30,py-16,px+30,py+16],fill=(128,68,42))
px,py=P(2100,700); d.ellipse([px-86,py-58,px+86,py+58],outline=(255,214,125),width=4)
for a in [35,95,155,215,275,335]:
 q=P(2100+math.cos(math.radians(a))*190,700+math.sin(math.radians(a))*190)
 d.rectangle([q[0]-6,q[1]-44,q[0]+6,q[1]],fill=(225,220,205),outline=(90,90,85))
# markers
marks=[(1,300,920,'Crater / wake'),(2,620,560,'Sanctuary'),(3,1250,560,'Gate'),(4,2100,700,'Remnant boss'),(5,2450,700,'Resonance gate'),(6,2960,750,'Briarford')]
for n,x,y,label in marks:
 px,py=P(x,y); py-=86
 d.line([px,py+24,px,P(x,y)[1]],fill=(245,200,70),width=3)
 d.ellipse([px-25,py-25,px+25,py+25],fill=(245,200,70),outline=(20,20,20),width=3)
 d.text((px,py),str(n),font=font(27,True),fill=(20,20,20),anchor='mm')
 lx=px-70 if n==4 else px+56 if n==5 else px
 d.text((lx,py-44),label,font=font(22,True),fill='white',stroke_width=3,stroke_fill=(0,0,0),anchor='mm')
d.text((60,42),'CHAPTER 1 — FAR VIEW (all areas)',font=font(38,True),fill='white')
d.text((60,92),'West route → Briarford. Linear start, then wide/open town + branches.',font=font(23),fill=(220,226,215))
ly=930
d.text((60,ly),'1 Crater   2 Sanctuary/Dawnbrand   3 Gate chokepoint   4 Remnant   5 Resonance gate   6 Briarford meal/close',font=font(25,True),fill='white')
d.text((60,ly+42),'Honest source: wide schematic render from game/scripts/world/west_layout.gd (3400×1500). NOT an in-engine screenshot —',font=font(21),fill=(255,218,155))
d.text((60,ly+72),'west route and Briarford 3D town use separate scales, so no single true far in-engine shot exists yet. Candidate only, Gate 1A 0/18.',font=font(21),fill=(255,218,155))
out=os.path.expanduser('~/workspace/Eclipsia/studio/evidence/ch1-far-2026-12-29/ch1_far_all.png'); img.save(out); print(out)
