import re, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path.home()/"workspace/Eclipsia"
gate=(ROOT/"Assets/Data/Gate1ALevel.cs").read_text(); west=(ROOT/"Assets/Data/WestMapLevel.cs").read_text()
def num(s): return float(s.rstrip('f'))
ZONE=re.compile(r'Zone\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*"([^"]+)",\s*(?:"([^"]*)"|ResonanceFlag)\)')
PROP=re.compile(r'Prop\(level,\s*(?:"([^"]+)"|ResonanceGateId),\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+),\s*(true|false),\s*(true|false),\s*([-\d.]+)f?,\s*"([^"]+)"\)')
POI=re.compile(r'Poi\(level,\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*"([^"]+)"\)')
zones=[dict(id=m[1],x=num(m[2]),y=num(m[3]),w=num(m[4]),h=num(m[5]),i=num(m[6]),beat=m[7]) for m in ZONE.finditer(gate+west)]
props=[dict(id=m[1] or 'gate_resonance',x=num(m[2]),y=num(m[3]),w=num(m[4]),h=num(m[5]),band=int(m[6]),blocking=m[7]=='true',kind=m[10]) for m in PROP.finditer(gate)]
removed=set(re.findall(r'RemoveProp\(level,\s*"([^"]+)"\)',west))
props=[p for p in props if p['id'] not in removed]+[dict(id=m[1] or 'gate_resonance',x=num(m[2]),y=num(m[3]),w=num(m[4]),h=num(m[5]),band=int(m[6]),blocking=m[7]=='true',kind=m[10]) for m in PROP.finditer(west)]
pois=[dict(id=m[1],name=m[2],kind=m[3],x=num(m[4]),y=num(m[5])) for m in POI.finditer(west)]
print(len(zones),len(props),len(pois),sorted(removed))
W,H=2600,1900; img=Image.new('RGB',(W,H),(24,26,34)); d=ImageDraw.Draw(img,'RGBA')
def font(sz,bold=False):
    for p in [f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf"]:
        try: return ImageFont.truetype(p,sz)
        except: pass
    return ImageFont.load_default()
# map rect
MX,MY,MS=70,150,1580  # square map
def X(x): return MX+(x+64)/128*MS
def Y(y): return MY+(64-y)/128*MS
def R(x,y,w,h): return [X(x),Y(y+h),X(x+w),Y(y)]
d.rounded_rectangle([30,30,W-30,H-30],28,fill=(31,34,45),outline=(190,160,90),width=3)
d.text((70,55),"ECLIPSIA — Chapter 1 Map Design",font=font(52,True),fill=(245,235,210))
d.text((70,118),"West region 128×128u  •  authored layout (planning diagram, not a Unity screenshot)",font=font(26),fill=(190,195,210))
# base
d.rectangle([MX,MY,MX+MS,MY+MS],fill=(74,96,62))
# noise patches deterministic
import random; random.seed(7)
for _ in range(900):
    x=random.uniform(-64,64);y=random.uniform(-64,64);r=random.uniform(4,18)
    d.ellipse([X(x)-r,Y(y)-r/2,X(x)+r,Y(y)+r/2],fill=random.choice([(82,108,66,90),(64,86,54,90),(96,112,70,70)]))
zone_colors={'crater':(150,118,82,150),'approach':(140,125,90,110),'sanctuary':(232,205,140,150),'causeway':(180,160,110,130),'clearing':(120,90,110,150),'banner_road':(110,140,90,80),'briarford':(210,170,110,130),'millow':(190,180,100,130),'veywatch':(130,150,170,130),'aldenmere_approach':(160,155,150,130),'graves':(105,115,105,140),'corruption_front':(120,70,160,150),'west_wilds':(0,0,0,0)}
for z in zones:
    if z['id']=='west_wilds': continue
    d.rectangle(R(z['x'],z['y'],z['w'],z['h']),fill=zone_colors.get(z['id'],(255,255,255,60)),outline=(255,255,255,90),width=2)
# cell grid 32u
for c in range(-64,65,32):
    d.line([X(c),MY,X(c),MY+MS],fill=(255,255,255,55),width=2); d.line([MX,Y(c),MX+MS,Y(c)],fill=(255,255,255,55),width=2)
# roads parsed
roads=[(42,-22,42,24),(22,13,42,13),(38.5,-6,27,12.8),(-30,-38,32,-38),(-42,-19,-42,33),(-32,44,2,44),(2,44,16,47.5),(0,34.5,0,44),(35,32.5,20.5,44),(-8.5,-8.5,-30,-24),(1,3.5,15,3.5),(15,3.5,15,8),(9.5,16,1.2,16),(1.2,16,1.2,24)]
for a,b,c,e in roads:
    d.line([X(a),Y(b),X(c),Y(e)],fill=(214,190,140),width=16); d.line([X(a),Y(b),X(c),Y(e)],fill=(235,220,175),width=9)
# props
kind_colors={'wall':(225,220,205),'house':(190,120,80),'tree':(45,90,50),'gate':(240,200,90),'shrine':(255,215,110),'banner':(60,80,160),'pool':(150,80,200),'crystal':(240,240,255),'boss':(220,60,70),'grave':(170,175,180),'column':(205,200,185),'rubble':(150,140,125),'marker':(255,180,90),'signpost':(160,120,70),'wagon':(150,110,70),'bush':(70,130,70),'well':(120,160,190),'stall':(200,150,90)}
for p in props:
    r=R(p['x'],p['y'],max(p['w'],.35),max(p['h'],.35))
    if r[2]-r[0]<3:r[2]=r[0]+3
    if r[3]-r[1]<3:r[3]=r[1]+3
    d.rectangle(r,fill=kind_colors.get(p['kind'],(200,200,200)))
d.rectangle([MX,MY,MX+MS,MY+MS],outline=(230,220,190),width=4)
# route ch1
route=[(-3,-3),(15,3.5),(15,8),(18,13),(9.7,16),(1.2,16),(1.2,24),(0,30.5)]
# meal after boss via drop/banner/briarford
route2=[(0,30.5),(0,44),(16,47.5)]
meal=[(18,13),(22,13),(42,13),(42,-16),(42,-30)]
def dashed(pts,color,width=7):
    for (a,b),(c,e) in zip(pts,pts[1:]):
        x1,y1,x2,y2=X(a),Y(b),X(c),Y(e); L=math.hypot(x2-x1,y2-y1); n=max(1,int(L//22))
        for i in range(n):
            if i%2==0:
                t1=i/n;t2=min(1,(i+.65)/n);d.line([x1+(x2-x1)*t1,y1+(y2-y1)*t1,x1+(x2-x1)*t2,y1+(y2-y1)*t2],fill=color,width=width)
dashed(route,(255,225,120),8); dashed(meal,(140,230,170),7); dashed(route2,(255,150,150),6)
# numbered beats
beats=[(1,-3,-3,"Wake"),(2,18,13,"Sanctuary\nDawnbrand"),(3,9.7,16,"Resonance\ngate"),(4,0,30.5,"Remnant\nboss"),(5,42,-30,"Briarford\nfirst meal")]
for n,x,y,label in beats:
    cx,cy=X(x),Y(y); d.ellipse([cx-26,cy-26,cx+26,cy+26],fill=(20,22,30),outline=(255,225,120),width=4)
    t=str(n); bb=d.textbbox((0,0),t,font=font(34,True)); d.text((cx-(bb[2]-bb[0])/2,cy-(bb[3]-bb[1])/2-2),t,font=font(34,True),fill=(255,235,170))
# POI labels selected
labels={'awakening_crater':(-19,-1),'sanctuary_awakening':(23,15),'remnant_clearing':(-24,31),'briarford':(45,-26),'millow':(-56,-25),'veywatch_post':(47,34),'aldenmere_gate_vista':(20,53),'corruption_front_secret':(-62,46),'graves_secret':(8,-46),'sanctuary_banner_road':(43,-9),'west_wilds_spire':(-52,10)}
for p in pois:
    cx,cy=X(p['x']),Y(p['y']); d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=(255,255,255),outline=(20,20,30),width=2)
    if p['id'] in labels:
        lx,ly=labels[p['id']]; tx,ty=X(lx),Y(ly)
        d.line([cx,cy,tx,ty],fill=(255,255,255,160),width=2)
        txt=p['name']; bb=d.textbbox((0,0),txt,font=font(25,True))
        d.rounded_rectangle([tx-8,ty-6,tx+(bb[2]-bb[0])+8,ty+34],8,fill=(18,20,28,215),outline=(220,200,150),width=2)
        d.text((tx,ty),txt,font=font(25,True),fill=(250,242,220))
# north
d.polygon([(MX+MS-45,MY+28),(MX+MS-65,MY+78),(MX+MS-25,MY+78)],fill=(245,235,210)); d.text((MX+MS-58,MY+82),"N",font=font(30,True),fill=(245,235,210))
# side panel
PX=1720
d.text((PX,170),"How Chapter 1 flows",font=font(40,True),fill=(245,235,210))
lines=["1  Wake in crater — teach fight","2  First Sanctuary — Dawnbrand / Dual Blades","3  Resonance gate — causeway","4  Remnant boss — clearing arena","5  Briarford — Alba first meal, chapter close","","Optional / later:","• Millow (SW) — Tomas, fields","• Veywatch Post (NE) — Captain Vey","• Graves (S) — secret","• Corruption Front (NW) — danger/secret","• Aldenmere vista (N) — locked, Ch.2","","Design rules shown:","• One landmark per area (shrine, spire, gate)","• Roads = banner pairs + ribbon, ~4u corridors","• Height bands: crater 0 → sanctuary 1 → clearing 2","• One-way drop north after boss; return loop south","• POI pull ~every 30s; dead-time p90 ~8s","• 32u streaming cells (grid), seamless crossing","","Legend"]
y=235
for ln in lines:
    d.text((PX,y),ln,font=font(27,ln.endswith(':')),fill=(225,228,238)); y+=42
legend=[("Ch.1 spine",(255,225,120)),("To Briarford meal",(140,230,170)),("Post-boss drop",(255,150,150)),("Sanctuary / gate",(255,215,110)),("Corruption",(150,80,200)),("Settlement",(210,170,110)),("Wall / ruin",(225,220,205))]
for name,col in legend:
    d.rectangle([PX,y+4,PX+42,y+30],fill=col); d.text((PX+58,y),name,font=font(27),fill=(225,228,238)); y+=46
d.text((PX,y+18),"Scale: grid = 32u cell\nRun speed 5.2u/s\nMap crossing ~25s",font=font(27),fill=(190,195,210))
out=Path.home()/"workspace/your_files/ch1-map-design/ch1-map-design.png"; img.save(out); print(out)
