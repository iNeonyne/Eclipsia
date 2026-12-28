#!/usr/bin/env python3
"""Procedural code-only 2.5D iso pixel tree. PIL drawing, no AI, no 3D."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

random.seed(42)
W,H=512,640
img=Image.new('RGBA',(W,H),(0,0,0,0))
d=ImageDraw.Draw(img)

# palette dark fantasy
GREENS=[(10,24,16),(16,38,24),(22,54,32),(30,72,40),(42,94,50),(58,116,58),(78,140,70),(104,164,84)]
BARK=[(28,18,14),(44,30,20),(62,42,28),(84,58,38),(108,78,50),(134,102,66)]
GOLD=[(120,82,28),(176,126,44),(232,182,84),(255,224,140)]
CRYSTAL=[(150,170,190),(205,225,240),(245,252,255)]
PURPLE=[(62,32,86),(96,52,128),(138,84,176)]
OUTLINE=(8,14,10,255)

def C(c,a=255): return c+(a,)

# iso diamond shadow (2:1)
cx,base=256,600
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow)
sd.polygon([(cx-170,base-18),(cx,base-72),(cx+190,base-14),(cx+20,base+34)],fill=(6,12,10,150))
# dapple holes
for _ in range(260):
    x=random.randint(cx-150,cx+170); y=random.randint(base-60,base+24)
    if abs(x-cx)/170+abs(y-(base-18))/52<1:
        sd.ellipse([x,y,x+random.randint(4,14),y+random.randint(2,5)],fill=(0,0,0,0))
img.alpha_composite(shadow); d=ImageDraw.Draw(img)

# roots along iso axes
def root(points,widths):
    for i in range(len(points)-1):
        d.line([points[i],points[i+1]],fill=C(BARK[1]),width=widths[i])
        d.line([(points[i][0]-3,points[i][1]-3),(points[i+1][0]-2,points[i+1][1]-2)],fill=C(BARK[3]),width=max(2,widths[i]//3))
root([(cx-8,base-52),(cx-70,base-28),(cx-138,base-6)],[26,16,8])
root([(cx+10,base-50),(cx+78,base-26),(cx+150,base-2)],[26,15,7])
root([(cx,base-46),(cx-34,base-12),(cx-58,base+16)],[22,13,6])
root([(cx+16,base-44),(cx+52,base-10),(cx+86,base+14)],[20,12,6])
root([(cx-18,base-58),(cx-88,base-52),(cx-150,base-34)],[18,11,5])
root([(cx+24,base-58),(cx+96,base-50),(cx+158,base-30)],[18,10,5])

# trunk tapered, slight lean, cylindrical 3-plane shading
trunk=[(cx-42,base-38),(cx-30,430),(cx-20,330),(cx-8,250),(cx+18,238),(cx+30,330),(cx+38,440),(cx+46,base-34)]
d.polygon(trunk,fill=C(BARK[2]))
# left mid / centre light / right dark planes
d.polygon([(cx-42,base-38),(cx-30,430),(cx-20,330),(cx-8,250),(cx+2,244),(cx-2,340),(cx-8,450),(cx-14,base-36)],fill=C(BARK[3]))
d.polygon([(cx+18,238),(cx+30,330),(cx+38,440),(cx+46,base-34),(cx+22,base-36),(cx+18,430),(cx+14,320)],fill=C(BARK[1]))
d.polygon([(cx-14,base-36),(cx-8,450),(cx-2,340),(cx+2,244),(cx+10,242),(cx+12,340),(cx+16,450),(cx+22,base-36)],fill=C(BARK[4]))
# bark grooves / knots / moss
for _ in range(90):
    t=random.random(); y=560-t*300; half=40-t*22; x=cx+random.uniform(-half,half)
    ln=random.randint(10,42); col=random.choice(BARK[:3]+BARK[4:])
    d.line([(x,y),(x+random.randint(-4,4),y-ln)],fill=C(col),width=random.randint(2,4))
for _ in range(46):
    t=random.random(); y=560-t*280; x=cx-random.uniform(8,38)*(1-t*.4)
    d.ellipse([x,y,x+random.randint(5,13),y+random.randint(3,7)],fill=C(random.choice(GREENS[2:5])))
d.ellipse([cx+8,418,cx+30,448],fill=C(BARK[0])); d.ellipse([cx+13,424,cx+25,442],fill=C(BARK[1]))
d.arc([cx+6,414,cx+34,452],0,360,fill=C(BARK[5]),width=3)

# branches (foreshortened front + side), drawn before canopy, tips over later
def branch(x0,y0,x1,y1,w):
    d.line([(x0,y0),(x1,y1)],fill=C(BARK[1]),width=w)
    d.line([(x0-3,y0-3),(x1-2,y1-2)],fill=C(BARK[4]),width=max(2,w//3))
    # twigs
    for s in (.55,.75,.92):
        bx,by=x0+(x1-x0)*s,y0+(y1-y0)*s
        ang=math.atan2(y1-y0,x1-x0)+random.choice([-0.7,0.6])
        d.line([(bx,by),(bx+math.cos(ang)*38,by+math.sin(ang)*38)],fill=C(BARK[1]),width=max(3,w//3))
branch(cx,270,cx-128,178,22); branch(cx+8,258,cx+132,168,20)
branch(cx-4,300,cx-158,238,16); branch(cx+14,292,cx+164,226,15)
branch(cx+2,244,cx-44,128,16); branch(cx+12,240,cx+58,120,14)
branch(cx,320,cx-92,300,12); branch(cx+16,314,cx+104,292,11)  # front foreshortened

# canopy: layered lobes back->front, each 3-plane shaded + leaf clusters
lobes=[ # x,y,rx,ry,depth row
 (138,186,86,58,0),(252,122,104,70,0),(374,178,88,60,0),
 (108,248,78,52,1),(206,192,96,64,1),(326,184,98,66,1),(408,252,74,50,1),
 (156,296,82,50,2),(268,256,102,62,2),(380,300,76,46,2),
 (214,332,76,42,3),(336,336,72,40,3),(238,78,68,46,0),(330,96,58,40,0),
]
def leaf_dabs(cx_,cy_,rx,ry,base_idx,n):
    for _ in range(n):
        a=random.uniform(0,math.tau); r=math.sqrt(random.random())
        x=cx_+math.cos(a)*r*rx; y=cy_+math.sin(a)*r*ry
        # light from top-left: brighter upper-left
        light=(-(x-cx_)/rx-(y-cy_)/ry)/2  # -1..1
        idx=max(0,min(len(GREENS)-1,int(base_idx+light*2.6+random.choice([-1,0,0,1]))))
        s=random.randint(5,11)
        # leaf cluster: 3 small diamonds
        for dx,dy in [(0,0),(-s//2,s//3),(s//2,s//3)]:
            d.polygon([(x+dx,y+dy-s//2),(x+dx+s//2,y+dy),(x+dx,y+dy+s//2),(x+dx-s//2,y+dy)],fill=C(GREENS[idx]))
for (lx,ly,rx,ry,row) in lobes:
    # underside / right dark / left mid / top bright stacked offset ellipses
    d.ellipse([lx-rx,ly-ry+14,lx+rx,ly+ry+14],fill=C(GREENS[0]))
    d.ellipse([lx-rx+10,ly-ry+6,lx+rx,ly+ry+6],fill=C(GREENS[1+row//2]))
    d.ellipse([lx-rx,ly-ry,lx+rx-16,ly+ry-4],fill=C(GREENS[2+row//2]))
    d.ellipse([lx-rx+14,ly-ry-8,lx+rx-42,ly+ry-34],fill=C(GREENS[4]))
    leaf_dabs(lx,ly,rx-8,ry-6,3,150)
    # rim light upper-left arc dabs
    for _ in range(26):
        a=random.uniform(math.pi*0.9,math.pi*1.75)
        x=lx+math.cos(a)*(rx-8); y=ly+math.sin(a)*(ry-6)
        s=random.randint(4,8); d.polygon([(x,y-s),(x+s,y),(x,y+s),(x-s,y)],fill=C(GREENS[6 if random.random()<.7 else 7]))

# hanging vines + purple corruption tendrils (sparse)
for vx in [132,196,330,398]:
    vy=random.randint(300,340); length=random.randint(50,96)
    pts=[(vx+math.sin(i/9)*7,vy+i) for i in range(0,length,8)]
    d.line(pts,fill=C(GREENS[2]),width=4)
    for px,py in pts[::2]:
        d.polygon([(px,py-6),(px+7,py),(px,py+6),(px-7,py)],fill=C(random.choice(GREENS[3:6])))
for vx in [238,286]:
    pts=[(vx+math.sin(i/7)*5,330+i) for i in range(0,64,8)]
    d.line(pts,fill=C(PURPLE[1]),width=3)
    d.ellipse([pts[-1][0]-4,pts[-1][1]-4,pts[-1][0]+4,pts[-1][1]+4],fill=C(PURPLE[2]))

# front branch tips over canopy + lantern right
d.line([(cx+16,300),(cx+122,272)],fill=C(BARK[1]),width=10); d.line([(cx+13,297),(cx+120,269)],fill=C(BARK[4]),width=3)
lx,ly=cx+122,272
d.line([(lx,ly),(lx,ly+26)],fill=C(BARK[0]),width=3)
d.rectangle([lx-11,ly+26,lx+11,ly+58],fill=C(GOLD[0]))
d.rectangle([lx-7,ly+31,lx+7,ly+53],fill=C(GOLD[2]))
d.ellipse([lx-4,ly+36,lx+4,ly+48],fill=C(GOLD[3]))
d.polygon([(lx-14,ly+26),(lx+14,ly+26),(lx,ly+14)],fill=C(GOLD[1]))

# white crystal cluster at base left
for (bx,by,h,w) in [(cx-96,base-22,64,20),(cx-74,base-16,44,15),(cx-112,base-14,38,13)]:
    d.polygon([(bx-w,by),(bx,by-h),(bx+w,by)],fill=C(CRYSTAL[1]))
    d.polygon([(bx,by-h),(bx+w,by),(bx,by)],fill=C(CRYSTAL[0]))
    d.polygon([(bx-w,by),(bx,by-h),(bx-3,by)],fill=C(CRYSTAL[2]))
# grass tufts iso base
for _ in range(70):
    x=random.randint(cx-160,cx+170); y=base+random.randint(-34,20)
    if abs(x-cx)/175+abs(y-(base-16))/54<1.05:
        for k in range(3):
            d.line([(x,y),(x-5+k*5,y-random.randint(10,22))],fill=C(random.choice(GREENS[2:6])),width=3)

# dark outline from alpha mask (binary alpha kept)
alpha=img.split()[3].point(lambda a:255 if a>40 else 0)
img.putalpha(alpha)
dil=alpha.filter(ImageFilter.MaxFilter(5))
outline=Image.new('RGBA',(W,H),OUTLINE); outline.putalpha(dil)
outline.alpha_composite(img)
final=outline
# quantize palette (keep alpha) for pixel-art limited colours
rgb=final.convert('RGB').quantize(colors=40,method=Image.MEDIANCUT).convert('RGB')
out=Image.merge('RGBA',(*rgb.split(),final.split()[3]))
out.save('tree_code.png')
for name,bg in [('preview_dark.png',(18,22,30,255)),('preview_light.png',(238,240,242,255))]:
    p=Image.new('RGBA',(W,H),bg); p.alpha_composite(out); p.convert('RGB').save(name)
cols=len(set(out.convert('RGBA').getdata())-{ (0,0,0,0)})
print('size',out.size,'colours approx',cols)
