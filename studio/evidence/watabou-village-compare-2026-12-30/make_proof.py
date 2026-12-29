from PIL import Image, ImageDraw, ImageFont
import random, math
random.seed(30)
W,H=1280,720
img=Image.new('RGB',(W,H),(38,36,30)); d=ImageDraw.Draw(img)
try:
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
    S=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    T=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
except: F=S=T=ImageFont.load_default()
# panels
for x0,title,sub in [(20,'1  WATABOU GRAIN (reference only)','roads first - sparse houses - fields/orchards/squares'),
                     (660,'2  BRIARFORD PLAN (ours)','burgage - districts - rear-lane loop - 2 nodes')]:
    d.rounded_rectangle([x0,20,x0+600,700],12,fill=(114,117,27),outline=(240,230,200),width=3)
    d.rectangle([x0,20,x0+600,86],fill=(38,36,30))
    d.text((x0+16,28),title,font=T,fill=(255,240,200)); d.text((x0+16,56),sub,font=S,fill=(220,210,180))
# LEFT watabou schematic: river west, winding road, sparse houses, fields
x0=20
d.rectangle([x0+10,96,x0+70,690],fill=(70,110,115))  # river
d.text((x0+16,380),'riv.',font=S,fill=(255,255,255))
# fields patches
for i in range(14):
    fx=x0+random.randint(300,520); fy=random.randint(110,620)
    d.rectangle([fx,fy,fx+random.randint(50,90),fy+random.randint(30,60)],fill=random.choice([(150,140,70),(130,125,55),(95,110,45)]),outline=(80,75,40))
# winding road
pts=[(x0+40,400),(x0+150,370),(x0+230,430),(x0+320,350),(x0+420,400),(x0+590,330)]
d.line(pts,fill=(180,170,145),width=22,joint='curve')
pts2=[(x0+230,430),(x0+260,540),(x0+380,600),(x0+520,640)]
d.line(pts2,fill=(180,170,145),width=16,joint='curve')
d.ellipse([x0+285,315,x0+365,385],fill=(170,160,135),outline=(90,80,60),width=2) # square
d.text((x0+292,342),'square',font=S,fill=(40,35,25))
# sparse houses random orientation along road
for i in range(16):
    t=i/15; px=int(x0+90+t*460+random.randint(-25,25)); py=int(390+math.sin(t*9)*45+random.choice([-55,55])+random.randint(-15,15))
    d.rectangle([px,py,px+34,py+24],fill=(150,120,90),outline=(72,36,19),width=2)
    d.polygon([(px-3,py),(px+17,py-14),(px+37,py)],fill=(95,85,76),outline=(72,36,19))
for i in range(40):
    tx=x0+random.randint(90,570); ty=random.randint(105,675)
    d.ellipse([tx,ty,tx+22,ty+22],fill=(87,81,18),outline=(60,55,15))
d.text((x0+90,655),'sparse = empty risk  |  no districts / golden path',font=S,fill=(255,255,230))
# RIGHT briarford: districts, burgage, loop, nodes, landmarks
x0=660
# district grounds
d.rectangle([x0+10,96,x0+590,250],fill=(105,115,35))   # north homes
d.rectangle([x0+10,250,x0+590,500],fill=(114,117,27))
d.rectangle([x0+380,500,x0+590,690],fill=(125,110,80)) # craft SE dirt
d.rectangle([x0+10,500,x0+380,690],fill=(100,105,40))  # orchard south
d.rectangle([x0+470,96,x0+590,250],fill=(145,143,130)) # shrine rise
for txt,tx,ty in [('NORTH HOMES',x0+70,105),('SHRINE RISE',x0+478,105),('ORCHARD + FORD',x0+70,655),('CRAFT ROW SE',x0+420,655)]:
    d.text((tx,ty),txt,font=S,fill=(255,255,235))
# river + ford west
d.rectangle([x0+10,96,x0+55,690],fill=(70,110,115)); d.text((x0+14,420),'ford',font=S,fill=(255,255,255))
# golden path west->market->hearth, bends
gp=[(x0+30,400),(x0+150,385),(x0+250,410),(x0+360,370),(x0+500,390)]
d.line(gp,fill=(147,145,137),width=26,joint='curve')
# rear lane loop
d.line([(x0+120,300),(x0+480,300),(x0+480,480),(x0+120,480),(x0+120,300)],fill=(160,150,125),width=12,joint='curve')
d.text((x0+250,278),'rear-lane loop',font=S,fill=(255,255,230))
# nodes
d.ellipse([x0+210,345,x0+330,445],fill=(150,148,140),outline=(72,36,19),width=3)
d.text((x0+228,385),'MARKET\nGREEN',font=S,fill=(40,35,25))
d.ellipse([x0+455,340,x0+560,445],fill=(165,145,110),outline=(72,36,19),width=3)
d.text((x0+472,385),'HEARTH',font=S,fill=(40,35,25))
# burgage plots: equal frontages along path north/south, yards behind
for i in range(7):
    px=x0+95+i*52
    if 210 < px-x0 < 340: continue
    d.rectangle([px,305,px+44,345],fill=(150,120,90),outline=(72,36,19),width=2) # house north row, door south
    d.polygon([(px-2,305),(px+22,285),(px+46,305)],fill=(95,85,76),outline=(72,36,19))
    d.rectangle([px,255,px+44,300],outline=(220,220,180),width=1) # yard behind
for i in range(7):
    px=x0+95+i*52
    if 200 < px-x0 < 350: continue
    d.rectangle([px,440,px+44,480],fill=(150,120,90),outline=(72,36,19),width=2)
    d.polygon([(px-2,440),(px+22,420),(px+46,440)],fill=(95,85,76),outline=(72,36,19))
    d.rectangle([px,485,px+44,530],outline=(220,220,180),width=1)
# landmarks
for lx,ly,lab in [(x0+70,365,'gate'),(x0+525,150,'shrine'),(x0+505,320,'smoke')]:
    d.ellipse([lx,ly,lx+18,ly+18],fill=(200,60,50),outline=(255,255,255),width=2)
    d.text((lx+20,ly),lab,font=S,fill=(255,255,255))
# orchard trees rows, craft vignettes
for r in range(3):
    for c in range(6):
        tx=x0+80+c*45; ty=545+r*42; d.ellipse([tx,ty,tx+26,ty+26],fill=(87,81,18),outline=(60,55,15))
for i in range(8):
    px=x0+400+(i%4)*45; py=530+(i//4)*60; d.rectangle([px,py,px+28,py+20],fill=(90,70,50),outline=(72,36,19))
img.save('/home/hatch/workspace/Eclipsia/studio/evidence/watabou-village-compare-2026-12-30/proof_watabou_vs_briarford_1280x720.png')
print('saved')
