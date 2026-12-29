from PIL import Image, ImageDraw, ImageFont
import math
W,H=1280,720
img=Image.new('RGB',(W,H),(18,20,34)); d=ImageDraw.Draw(img,'RGBA')
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
d.text((40,28),'Eclipsia combat candidate — RED telegraph (diagram, not screenshot)',font=F,fill=(240,240,245))
d.text((40,66),'Candidate only · combat canon A-114 owed · device NOT RUN',font=f,fill=(170,175,195))
for x in range(0,W,80): d.line([(x,120),(x,540)],fill=(35,38,58))
for y in range(120,541,55): d.line([(0,y),(W,y)],fill=(35,38,58))
cx,cy=430,350; L=340; half=math.radians(35); squash=0.45
def wedge(scale,alpha):
    pts=[(cx,cy)]+[(cx+math.cos(a)*L*scale, cy+math.sin(a)*squash*L*scale) for a in [-half+2*half*i/24 for i in range(25)]]
    d.polygon(pts,fill=(255,20,20,alpha)); d.line(pts+[pts[0]],fill=(255,30,30),width=4)
wedge(1.0,40); wedge(0.62,90)
d.line([(cx,cy),(cx+L,cy)],fill=(255,30,30),width=7)
rx=120; d.ellipse([cx-rx,cy-rx*squash,cx+rx,cy+rx*squash],outline=(255,30,30),width=6)
d.ellipse([cx-34,cy-118,cx+34,cy-50],fill=(115,115,128),outline=(50,50,60),width=3)
d.text((cx-52,cy+72),'ellipse ring',font=f,fill=(255,120,120))
d.text((cx+215,cy-150),'wedge = damage volume\n(fill grows to full on hit frame)',font=f,fill=(255,120,120))
d.text((cx+150,cy+24),'centre line',font=f,fill=(255,120,120))
d.text((cx-40,cy-150),'dummy',font=f,fill=(210,210,220))
px,py=980,500; d.ellipse([px-22,py-22,px+22,py+22],outline=(120,220,255),width=4)
d.text((px-110,py+30),'player (safe: outside wedge)',font=f,fill=(160,220,255))
y=618; x=60; total=2.73
for label,secs,col in [('WINDUP 0.65s (track half, then commit)',0.65,(255,60,60)),('ACTIVE 0.18s',0.18,(255,160,60)),('RECOVERY 0.70s',0.70,(120,140,200)),('COOLDOWN 1.20s',1.20,(90,95,120))]:
    w=int(1160*secs/total); d.rectangle([x,y,x+w-4,y+40],fill=col)
    d.text((x+2,y-30),label,font=f,fill=(225,225,235)); x+=w
d.text((60,676),'Token: 1 attacker + 0.30s gap · i-frames 0.60s · damage 12 · touch: joystick + Dodge/Interact',font=f,fill=(170,175,195))
img.save('/home/hatch/workspace/Eclipsia/studio/evidence/resume-cycle1-laneB/telegraph-diagram.png')
print('saved')
