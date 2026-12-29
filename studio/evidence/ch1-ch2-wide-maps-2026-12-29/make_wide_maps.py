from PIL import Image, ImageDraw, ImageFont
import math, os
W,H=1800,1150
OUT=os.path.expanduser("~/workspace/Eclipsia/studio/evidence/ch1-ch2-wide-maps-2026-12-29")
def font(sz,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz)
BG=(248,246,240); INK=(35,38,45); MUT=(95,100,110); MAIN=(45,90,160); OPT=(150,110,40); SHORT=(40,140,110); GATE=(190,45,55); ZONE=(232,238,248); ZONE2=(240,235,220)
def canvas(title,sub):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    d.text((50,32),title,font=font(42,True),fill=INK)
    d.text((52,86),sub,font=font(23),fill=MUT)
    # north
    d.line([(1700,130),(1700,70)],fill=INK,width=4); d.polygon([(1688,82),(1712,82),(1700,58)],fill=INK)
    d.text((1688,136),"N",font=font(24,True),fill=INK)
    return im,d
def dashed(d,a,b,color,width=4,dash=16,gap=11):
    x1,y1=a; x2,y2=b; L=math.hypot(x2-x1,y2-y1); n=max(1,int(L/(dash+gap)))
    for i in range(n+1):
        s=i*(dash+gap)/L; e=min(1,(i*(dash+gap)+dash)/L)
        if s>1: break
        d.line([(x1+(x2-x1)*s,y1+(y2-y1)*s),(x1+(x2-x1)*e,y1+(y2-y1)*e)],fill=color,width=width)
def edge(d,a,b,kind="main",label=None,loff=(0,-18),curve=0):
    col={"main":MAIN,"opt":OPT,"short":SHORT}[kind]
    if curve:
        # quadratic sampled
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
        cx,cy=mx-dy/L*curve,my+dx/L*curve
        pts=[]
        for i in range(41):
            t=i/40; pts.append(((1-t)**2*a[0]+2*(1-t)*t*cx+t*t*b[0],(1-t)**2*a[1]+2*(1-t)*t*cy+t*t*b[1]))
        if kind=="main": d.line(pts,fill=col,width=6)
        else:
            for i in range(0,40,3): d.line([pts[i],pts[min(i+2,40)]],fill=col,width=4)
        lx,ly=cx+loff[0],cy+loff[1]
    else:
        if kind=="main": d.line([a,b],fill=col,width=6)
        else: dashed(d,a,b,col,4)
        lx,ly=(a[0]+b[0])/2+loff[0],(a[1]+b[1])/2+loff[1]
    if label:
        f=font(19); tw=d.textlength(label,font=f)
        d.rounded_rectangle([lx-tw/2-7,ly-4,lx+tw/2+7,ly+25],radius=8,fill=BG)
        d.text((lx-tw/2,ly),label,font=f,fill=col)
def node(d,pos,num,name,sub="",main=True,align="c"):
    x,y=pos; r=34 if main else 27
    col=MAIN if main else OPT
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255),outline=col,width=5)
    f=font(30 if main else 25,True); tw=d.textlength(num,font=f)
    d.text((x-tw/2,y-19),num,font=f,fill=col)
    f2=font(25,True); tw2=d.textlength(name,font=f2)
    tx=x-tw2/2 if align=="c" else x+r+10
    if align=="l": tx=x-tw2-r-10
    d.rounded_rectangle([tx-6,y+r+4,tx+tw2+6,y+r+38],radius=8,fill=BG)
    d.text((tx,y+r+7),name,font=f2,fill=INK)
    if sub:
        f3=font(19); tw3=d.textlength(sub,font=f3)
        sx=x-tw3/2 if align=="c" else tx
        d.rounded_rectangle([sx-5,y+r+38,sx+tw3+5,y+r+64],radius=7,fill=BG)
        d.text((sx,y+r+40),sub,font=f3,fill=MUT)
def zone(d,box,label,fill=ZONE):
    d.rounded_rectangle(box,radius=28,fill=fill,outline=(170,180,200),width=3)
    d.text((box[0]+18,box[1]+12),label,font=font(21,True),fill=MUT)
def gate(d,pos,label):
    x,y=pos
    d.rounded_rectangle([x-13,y-22,x+13,y+22],radius=6,fill=(255,255,255),outline=GATE,width=4)
    d.line([(x-13,y),(x+13,y)],fill=GATE,width=4)
    f=font(18,True); tw=d.textlength(label,font=f)
    d.rounded_rectangle([x-tw/2-6,y+27,x+tw/2+6,y+54],radius=7,fill=(255,240,240))
    d.text((x-tw/2,y+30),label,font=f,fill=GATE)
def legend(d):
    y=1065
    d.line([(55,y+12),(125,y+12)],fill=MAIN,width=6); d.text((135,y),"main route",font=font(20),fill=INK)
    dashed(d,(300,y+12),(370,y+12),OPT,4); d.text((380,y),"optional / loop",font=font(20),fill=INK)
    dashed(d,(590,y+12),(660,y+12),SHORT,4); d.text((670,y),"shortcut (unlocked)",font=font(20),fill=INK)
    d.rounded_rectangle([945,y-2,971,y+26],radius=5,outline=GATE,width=3); d.text((982,y),"soft story gate",font=font(20),fill=INK)
    d.text((1230,y),"Candidate planning — not to scale, not in-engine",font=font(20),fill=MUT)

# ---------- CH1 ----------
im,d=canvas("Chapter 1 — wider, less linear","Open isometric areas · multiple routes · loops & shortcuts · free town exploration · soft gates, no borders")
# zones
zone(d,[1050,720,1745,1035],"6  BRIARFORD — FREE EXPLORATION",ZONE)
zone(d,[90,390,390,720],"CRATER BOWL",ZONE2)
# river south
pts=[(80,980),(420,940),(760,985),(1050,945),(1350,990),(1745,950)]
d.line(pts,fill=(90,150,210),width=10)
d.text((700,1015),"river",font=font(20),fill=(70,120,180))
P={"1":(240,555),"2":(560,330),"3":(920,300),"4":(1260,420),"5":(1520,610),
   "A":(560,790),"B":(845,620),"C":(900,945),"D":(700,165),"E":(1120,185),"F":(1085,600)}
# edges first
edge(d,P["1"],P["2"],"main","north road",curve=-40)
edge(d,P["1"],P["A"],"opt","south path",curve=50)
edge(d,P["A"],P["2"],"opt","loop back",curve=-70)
edge(d,P["2"],P["D"],"opt")
edge(d,P["D"],P["3"],"opt","ridge",curve=-30)
edge(d,P["2"],P["3"],"main")
edge(d,P["2"],P["B"],"opt","low route",curve=60)
edge(d,P["B"],P["3"],"opt","shrine steps",curve=-50)
edge(d,P["3"],P["E"],"opt","graves")
edge(d,P["E"],P["4"],"opt","back entrance",curve=-40,loff=(70,10))
edge(d,P["3"],P["4"],"main","arena road")
edge(d,P["B"],P["F"],"opt","corruption pocket")
edge(d,P["F"],P["4"],"opt","side entrance",curve=40)
edge(d,P["4"],P["5"],"main")
edge(d,P["5"],(1400,820),"main")
edge(d,P["A"],P["C"],"opt","mill path")
edge(d,P["C"],(1180,900),"opt","ford crossing")
edge(d,P["5"],P["2"],"short",curve=-190)
edge(d,P["B"],P["C"],"opt","",curve=40)
# town internal loops
town=[(1180,820,"plaza"),(1330,790,"market"),(1480,820,"inn"),(1620,790,"shrine"),(1620,930,"barn"),(1400,930,"shop"),(1220,940,"orchard")]
for i in range(len(town)):
    a=town[i][:2]; b=town[(i+1)%len(town)][:2]
    d.line([a,b],fill=(120,140,180),width=4)
d.line([town[0][:2],town[3][:2]],fill=(120,140,180),width=4)
d.line([town[1][:2],town[5][:2]],fill=(120,140,180),width=4)
for x,y,n in town:
    d.ellipse([x-13,y-13,x+13,y+13],fill=(255,255,255),outline=MAIN,width=3)
    f=font(19); tw=d.textlength(n,font=f); d.text((x-tw/2,y+17),n,font=f,fill=INK)
d.text((1180,985),"meal/close gated — town open early",font=font(19),fill=GATE)
# nodes
node(d,P["1"],"1","Crater","wake · tutorial")
node(d,P["2"],"2","Sanctuary","Dawnbrand · rest/save")
node(d,P["3"],"3","Gate","skill trial")
node(d,P["4"],"4","Remnant","boss arena")
node(d,P["5"],"5","Resonance Gate","activate")
node(d,P["A"],"A","Millow","optional",False)
node(d,P["B"],"B","Banner Shrine","optional",False)
node(d,P["C"],"C","Ford","optional",False)
node(d,P["D"],"D","Watchtower","landmark",False)
node(d,P["E"],"E","Graves","optional",False)
node(d,P["F"],"F","Corruption","danger pocket",False)
gate(d,(740,300),"Dawnbrand")
gate(d,(1390,515),"boss cleared")
d.text((1110,735),"6",font=font(1),fill=BG)  # zone label carries 6
d.text((1120,545),"resonance shortcut",font=font(19),fill=SHORT)
legend(d)
im.save(f"{OUT}/ch1_wide_line_map.png")

# ---------- CH2 ----------
im,d=canvas("Chapter 2 — wider, less linear","Protect Nia · Cinder Halo · multiple routes · loops & shortcuts · free town exploration · soft gates, no borders")
zone(d,[70,300,520,900],"1  BRIARFORD — FREE EXPLORATION",ZONE)
zone(d,[1280,620,1745,1035],"7  OUTER ALDENMERE — EXPLORE",ZONE)
pts=[(60,1010),(500,960),(900,1015),(1300,970),(1745,1010)]
d.line(pts,fill=(90,150,210),width=10); d.text((820,1035),"river / caravan road south",font=font(20),fill=(70,120,180))
P={"2":(700,600),"3":(780,320),"4":(1120,520),"5":(1400,300),"6":(1560,520),
   "A":(650,860),"B":(520,200),"C":(980,820),"D":(1085,285),"E":(1615,150)}
edge(d,(430,600),P["2"],"main","village road")
edge(d,(300,840),P["A"],"opt","errand loop")
edge(d,P["A"],P["2"],"opt","field path",curve=50)
edge(d,(300,360),P["B"],"opt","north fields")
edge(d,P["B"],P["3"],"opt","church road",curve=-40)
edge(d,P["2"],P["3"],"main","protect Nia")
edge(d,P["2"],P["C"],"opt","pool path",curve=60)
edge(d,P["C"],P["4"],"opt","south approach",curve=-40)
edge(d,P["3"],P["D"],"opt","roofs")
edge(d,P["D"],P["4"],"short",curve=-50)
edge(d,P["3"],P["4"],"main","marble road",curve=70)
edge(d,P["4"],P["5"],"main")
edge(d,P["4"],P["6"],"opt","side approach",curve=90)
edge(d,P["5"],P["6"],"main")
edge(d,P["6"],(1500,760),"main")
edge(d,P["C"],(1350,900),"opt","caravan loop")
edge(d,(1350,900),(430,820),"short","caravan shortcut back",curve=120,loff=(-80,45))
edge(d,P["5"],P["E"],"opt","inner city — later",curve=-40)
# Briarford internal
town=[(180,480,"plaza"),(330,450,"market"),(420,580,"inn"),(300,650,"Alba's table"),(160,700,"shrine"),(380,780,"barn")]
for i in range(len(town)):
    d.line([town[i][:2],town[(i+1)%len(town)][:2]],fill=(120,140,180),width=4)
d.line([town[0][:2],town[3][:2]],fill=(120,140,180),width=4)
for x,y,n in town:
    d.ellipse([x-13,y-13,x+13,y+13],fill=(255,255,255),outline=MAIN,width=3)
    f=font(19); tw=d.textlength(n,font=f); d.text((x-tw/2,y+17),n,font=f,fill=INK)
d.text((105,855),"morning · ordinary life · leave when ready",font=font(19),fill=MUT)
# Outer Aldenmere internal
town2=[(1400,760,"gate market"),(1560,730,"plaza"),(1660,840,"inn"),(1480,920,"register"),(1340,900,"stables")]
for i in range(len(town2)):
    d.line([town2[i][:2],town2[(i+1)%len(town2)][:2]],fill=(120,140,180),width=4)
for x,y,n in town2:
    d.ellipse([x-13,y-13,x+13,y+13],fill=(255,255,255),outline=MAIN,width=3)
    f=font(19); tw=d.textlength(n,font=f); d.text((x-tw/2,y+17),n,font=f,fill=INK)
d.text((1330,985),"decision close — inner Aldenmere later",font=font(19),fill=MUT)
node(d,P["2"],"2","Village Road","Nia errand")
node(d,P["3"],"3","Abandoned Village","scavengers")
node(d,P["4"],"4","Marble Road","black banners")
node(d,P["5"],"5","Gate Shrine","cracked bell")
node(d,P["6"],"6","Gate-Widow","boss · Cinder Halo")
node(d,P["A"],"A","Millow Errand","optional",False)
node(d,P["B"],"B","Church Village","optional",False)
node(d,P["C"],"C","Corruption Pool","danger pocket",False)
node(d,P["D"],"D","Scavenger Roofs","shortcut",False)
node(d,P["E"],"E","Inner Aldenmere","later chapter",False)
gate(d,(1260,410),"bell / story")
gate(d,(1505,235)," ")
legend(d)
im.save(f"{OUT}/ch2_wide_line_map.png")
print("done",os.listdir(OUT))
