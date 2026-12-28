#!/usr/bin/env python3
"""Round-2 maker repaint: Briarford house + tree (candidate, not final).
True 2:1 dimetric house (both wall/roof axes slope +-0.5), no baked
ground discs, one locked shared palette ramp, authored at final
display resolution (display scale 1.0, 1px clusters)."""
import math, random
from PIL import Image, ImageDraw

OUT = "/home/hatch/workspace/Eclipsia-Godot/assets/world/west/"
rng = random.Random(20261227)

# ---- locked shared ramp (exact colours used in BOTH sprites) ----
OUTLINE = (36, 26, 32, 255)
OUT2    = (58, 37, 48, 255)
TIMBER  = [(74,47,34,255),(101,64,42,255),(125,84,51,255),(150,104,61,255)]
FOLIAGE = [(46,74,38,255),(63,97,48,255),(85,122,56,255),
           (115,150,71,255),(147,179,86,255),(194,196,106,255)]
STONE   = [(107,98,89,255),(138,127,112,255),(168,154,133,255),(201,187,163,255)]
WARM    = [(232,180,90,255),(246,217,138,255)]
# house-only
PLASTER = [(179,146,104,255),(200,171,125,255),(217,195,154,255),(232,213,174,255)]
ROOF    = [(94,45,36,255),(122,59,44,255),(150,72,47,255),(178,90,54,255),(201,116,68,255)]
NAVY    = (46,58,92,255); RED = (168,52,44,255); GLASS = (64,48,40,255)

def speckle(img, poly, cols, density=0.16, cell=3, seed=1):
    """Clustered speckle clipped to polygon."""
    r = random.Random(seed)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    px, mp = img.load(), mask.load()
    for cy in range(0, img.height, cell):
        for cx in range(0, img.width, cell):
            if r.random() > density: continue
            c = r.choice(cols); w = r.choice((2,3,3,4)); h = r.choice((2,2,3))
            for y in range(cy, min(cy+h, img.height)):
                for x in range(cx, min(cx+w, img.width)):
                    if mp[x,y]: px[x,y] = c

def line(d, pts, col, w=2):
    d.line(pts, fill=col, width=w, joint="curve")

# ================= HOUSE 384x356, pivot (footprint centre) (185,258) ==
H = Image.new("RGBA", (384,356), (0,0,0,0)); d = ImageDraw.Draw(H)
S,W,E,N = (205,338),(25,248),(345,268),(165,178)      # footprint corners
HW = 104                                               # wall height
St,Wt,Et,Nt = [(x,y-HW) for x,y in (S,W,E,N)]          # wall tops
# gable apex over SE wall midpoint; ridge along SW axis (-2,-1)
APEX = (275,128); RIDGE = (135,58)
We,Se,Ee = (8,150),(205,248),(362,170)                 # eave corners (overhang)

# --- walls: SW lit, SE shaded ---
d.polygon([W,S,St,Wt], fill=PLASTER[2])
d.polygon([S,E,Et,St], fill=PLASTER[1])
speckle(H,[W,S,St,Wt],PLASTER,0.20,3,11)
speckle(H,[S,E,Et,St],[PLASTER[0],PLASTER[1],PLASTER[2]],0.20,3,12)
d = ImageDraw.Draw(H)
# plaster cracks
for pts in [[(70,205),(76,222),(72,238)],[(300,205),(306,220)],[(120,180),(126,196)]]:
    line(d,pts,PLASTER[0],1)
# --- gable triangle (SE end) ---
d.polygon([St,Et,APEX], fill=PLASTER[1])
speckle(H,[St,Et,APEX],[PLASTER[0],PLASTER[2]],0.15,3,13)
d = ImageDraw.Draw(H)
# --- stone foundation bands (contact detail, no disc) ---
def band(a,b,hgt,cols,seed):
    poly=[a,b,(b[0],b[1]-hgt),(a[0],a[1]-hgt)]
    d.polygon(poly,fill=cols[1]); speckle(H,poly,cols,0.55,3,seed)
    dd=ImageDraw.Draw(H)
    r=random.Random(seed)
    for t in [i/9 for i in range(1,9)]:  # block joints following slope
        x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t
        line(dd,[(x,y),(x,y-hgt)],cols[0],2)
    line(dd,[(a[0],a[1]-hgt),(b[0],b[1]-hgt)],cols[3],2)
band(W,S,20,STONE,21); band(S,E,20,STONE,22); d=ImageDraw.Draw(H)
# foundation contact stones / grass tufts at base (shared palette)
r=random.Random(5)
for a,b in [(W,S),(S,E)]:
    for i in range(26):
        t=r.random(); x=a[0]+(b[0]-a[0])*t+r.uniform(-4,4); y=a[1]+(b[1]-a[1])*t+r.uniform(0,4)
        if r.random()<0.5: d.ellipse([x-4,y-3,x+4,y+2],fill=r.choice(STONE[:3]))
        else:
            for k in range(3): line(d,[(x+k*2-2,y),(x+k*3-3,y-r.randint(5,9))],r.choice(FOLIAGE[1:4]),1)
# --- timber framing: verticals + slope-following rails + braces ---
def wall_pt(a,b,t,hgt):  # point on wall a->b at t, height hgt above base
    return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-hgt)
for a,b,lit in [(W,S,1),(S,E,0)]:
    for t in (0.02,0.34,0.67,0.98):
        line(d,[wall_pt(a,b,t,18),wall_pt(a,b,t,HW-2)],TIMBER[lit],5)
    for hgt in (52,HW-4):
        line(d,[wall_pt(a,b,0.01,hgt),wall_pt(a,b,0.99,hgt)],TIMBER[lit],5)
    line(d,[wall_pt(a,b,0.04,20),wall_pt(a,b,0.32,50)],TIMBER[lit],4)
    line(d,[wall_pt(a,b,0.70,20),wall_pt(a,b,0.96,50)],TIMBER[lit],4)
# corner post (south corner, the dimetric arris)
line(d,[(S[0],S[1]-16),(S[0],St[1])],TIMBER[0],7)
line(d,[(S[0]-2,S[1]-16),(S[0]-2,St[1])],TIMBER[2],2)
# gable timber
line(d,[St,APEX],TIMBER[0],5); line(d,[Et,APEX],TIMBER[0],5)
line(d,[(275,196),(275,132)],TIMBER[0],5)
line(d,[wall_pt(S,E,0.25,88),wall_pt(S,E,0.75,88)],TIMBER[0],4)

# --- door on SE wall: 92px tall vs Elyra 75px visible ---
def door():
    t0,t1,hgt=0.30,0.545,92
    b0,b1=wall_pt(S,E,t0,14),wall_pt(S,E,t1,14)
    t_0,t_1=wall_pt(S,E,t0,14+hgt),wall_pt(S,E,t1,14+hgt)
    mid=((t_0[0]+t_1[0])/2,(t_0[1]+t_1[1])/2-9)  # shallow arch crown
    # stone arch surround
    d.polygon([(b0[0]-6,b0[1]+2),(b1[0]+6,b1[1]+2),(t_1[0]+6,t_1[1]-4),
               (mid[0],mid[1]-8),(t_0[0]-6,t_0[1]-4)],fill=STONE[2])
    speckle(H,[(b0[0]-6,b0[1]+2),(b1[0]+6,b1[1]+2),(t_1[0]+6,t_1[1]-4),
               (mid[0],mid[1]-8),(t_0[0]-6,t_0[1]-4)],STONE,0.4,3,31)
    dd=ImageDraw.Draw(H)
    dd.polygon([b0,b1,t_1,mid,t_0],fill=TIMBER[1])
    for t in (0.36,0.42,0.48):  # planks
        line(dd,[wall_pt(S,E,t,16),wall_pt(S,E,t,14+hgt-6)],TIMBER[0],2)
    for hgt2 in (34,74):        # iron-bound ledges following slope
        line(dd,[wall_pt(S,E,t0+0.01,hgt2),wall_pt(S,E,t1-0.01,hgt2)],OUT2,4)
    kx,ky=wall_pt(S,E,0.515,58); dd.ellipse([kx-4,ky-4,kx+4,ky+4],outline=WARM[0],width=3)
    # stone step (contact detail)
    s0,s1=wall_pt(S,E,t0-0.03,14),wall_pt(S,E,t1+0.03,14)
    dd.polygon([s0,s1,(s1[0]+8,s1[1]+10),(s0[0]+8,s0[1]+10)],fill=STONE[1])
    line(dd,[s0,s1],STONE[3],2)
door(); d=ImageDraw.Draw(H)

# --- windows (parallelograms on both walls) + flower boxes ---
def window(a,b,t,hgt,wdt=0.16,hh=38):
    p=[wall_pt(a,b,t,hgt),wall_pt(a,b,t+wdt,hgt),
       wall_pt(a,b,t+wdt,hgt+hh),wall_pt(a,b,t,hgt+hh)]
    d.polygon(p,fill=TIMBER[0])
    q=[wall_pt(a,b,t+0.02,hgt+4),wall_pt(a,b,t+wdt-0.02,hgt+4),
       wall_pt(a,b,t+wdt-0.02,hgt+hh-4),wall_pt(a,b,t+0.02,hgt+hh-4)]
    d.polygon(q,fill=GLASS)
    mx=(q[0][0]+q[1][0])/2; my=(q[0][1]+q[1][1])/2
    line(d,[(mx,my),(mx,my-hh+8)],TIMBER[2],3)
    line(d,[wall_pt(a,b,t+0.02,hgt+hh/2),wall_pt(a,b,t+wdt-0.02,hgt+hh/2)],TIMBER[2],3)
    # warm lamplight pane
    d.polygon([wall_pt(a,b,t+0.03,hgt+6),wall_pt(a,b,t+wdt/2-0.01,hgt+6),
               wall_pt(a,b,t+wdt/2-0.01,hgt+hh/2-2),wall_pt(a,b,t+0.03,hgt+hh/2-2)],fill=WARM[0])
    # flower box: shared foliage + warm blooms
    fb=[wall_pt(a,b,t-0.01,hgt-8),wall_pt(a,b,t+wdt+0.01,hgt-8),
        wall_pt(a,b,t+wdt+0.01,hgt),wall_pt(a,b,t-0.01,hgt)]
    d.polygon(fb,fill=TIMBER[1])
    rr=random.Random(int(t*100))
    for i in range(16):
        tt=t+rr.random()*wdt; x,y=wall_pt(a,b,tt,hgt+rr.uniform(0,5))
        d.ellipse([x-4,y-4,x+4,y+3],fill=rr.choice(FOLIAGE[1:5]))
        if i%4==0: d.ellipse([x-2,y-3,x+2,y+1],fill=WARM[1])
window(S,E,0.68,44); window(W,S,0.40,48); d=ImageDraw.Draw(H)
# small gable window
d.polygon([(266,168),(284,159),(284,140),(266,149)],fill=TIMBER[0])
d.polygon([(269,164),(281,158),(281,145),(269,151)],fill=WARM[0])

# --- banner on SW wall (navy, red cross; canon) ---
bp=[wall_pt(W,S,0.08,96),wall_pt(W,S,0.24,96),wall_pt(W,S,0.24,58),
    wall_pt(W,S,0.16,66),wall_pt(W,S,0.08,58)]
d.polygon(bp,fill=NAVY)
cx,cy=wall_pt(W,S,0.16,80)
line(d,[(cx,cy-11),(cx,cy+11)],RED,4); line(d,[(cx-7,cy-3),(cx+7,cy-3)],RED,4)

# --- roof: SW trapezoid plane on iso axis + SE gable barge ---
roof=[We,Se,APEX,RIDGE]
d.polygon(roof,fill=ROOF[2])
speckle(H,roof,ROOF,0.16,4,41); d=ImageDraw.Draw(H)
# tile courses parallel to eave (slope -0.5 in screen = SW axis)
mask=Image.new("L",H.size,0); ImageDraw.Draw(mask).polygon(roof,fill=255)
px,mp=H.load(),mask.load(); rr=random.Random(42)
for row in range(9):
    # course line from ridge->eave interpolation
    u=row/9
    a=(RIDGE[0]+(We[0]-RIDGE[0])*u, RIDGE[1]+(We[1]-RIDGE[1])*u)
    b=(APEX[0]+(Se[0]-APEX[0])*u, APEX[1]+(Se[1]-APEX[1])*u)
    line(d,[a,b],ROOF[0],2)
    for i in range(16):  # staggered shingle joints
        t=(i+(row%2)*0.5)/16
        x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t
        line(d,[(x,y),(x-3,y+9)],ROOF[1],2)
        if rr.random()<0.5 and mp[int(x),int(y+4)]:
            d.rectangle([x+2,y+2,x+7,y+6],fill=rr.choice(ROOF[3:]))
# moss on roof (shared foliage)
for i in range(10):
    x,y=rr.randint(40,240),rr.randint(70,210)
    if mp[x,y]: d.ellipse([x-5,y-3,x+5,y+3],fill=rr.choice(FOLIAGE[1:4]))
# ridge caps + eave shadow + bargeboards
line(d,[RIDGE,APEX],ROOF[4],5); line(d,[RIDGE,APEX],ROOF[0],2)
line(d,[We,Se],OUT2,5); line(d,[We,Se],TIMBER[1],2)
line(d,[Se,APEX],TIMBER[0],5); line(d,[Ee,APEX],TIMBER[0],5)
line(d,[Se,Ee],OUT2,4)
# --- chimney (shared stone) on ridge ---
ch=[(150,86),(178,72),(178,34),(150,48)]
d.polygon(ch,fill=STONE[1]); speckle(H,ch,STONE,0.5,3,51); d=ImageDraw.Draw(H)
d.polygon([(146,50),(182,32),(186,40),(150,58)],fill=STONE[2])
d.polygon([(148,88),(180,72),(184,82),(152,98)],fill=ROOF[0])
d.rectangle([156,28,172,42],fill=STONE[0]); d.rectangle([159,30,169,38],fill=OUTLINE)
for i in range(8):  # ivy on chimney
    x,y=rr.randint(150,178),rr.randint(46,82)
    d.ellipse([x-4,y-3,x+4,y+3],fill=rr.choice(FOLIAGE[1:5]))
# --- ivy climbing south corner (shared foliage) ---
for i in range(150):
    yy=rr.uniform(205,334); xx=205+rr.gauss(0,8)
    rad=rr.randint(2,5)
    d.ellipse([xx-rad,yy-rad*0.7,xx+rad,yy+rad*0.7],fill=rr.choice(FOLIAGE[0:5]))
for i in range(40):  # sparse vine up the bargeboard
    t=rr.random(); xx=205+(275-205)*t+rr.gauss(0,4); yy=248+(128-248)*t+rr.gauss(0,4)
    rad=rr.randint(2,4)
    d.ellipse([xx-rad,yy-rad,xx+rad,yy+rad],fill=rr.choice(FOLIAGE[0:5]))
# --- lantern by door (shared warm) + woodpile at east base ---
lx,ly=wall_pt(S,E,0.60,86)
line(d,[(lx,ly-16),(lx,ly-6)],OUTLINE,2)
d.rectangle([lx-6,ly-6,lx+6,ly+9],fill=OUTLINE); d.rectangle([lx-3,ly-3,lx+3,ly+6],fill=WARM[1])
for i,(ox,oy) in enumerate([(0,0),(15,-4),(30,-8),(7,-13),(22,-17)]):
    x,y=306+ox,286+oy
    d.ellipse([x-9,y-8,x+9,y+8],fill=TIMBER[2],outline=TIMBER[0],width=2)
    d.ellipse([x-4,y-4,x+4,y+4],outline=TIMBER[3],width=2)
# outlines: silhouette edges
for pts in [[W,S],[S,E],[W,Wt],[E,Et]]:
    line(d,pts,OUTLINE,2)
H.save(OUT+"briarford_house.png")

# ================= TREE 320x440, pivot (trunk foot) (160,428) ========
# Ancient landmark: taller than house (440 > 356), canopy 296 wide
# (narrower than house 354), trunk dead-zone only 46px at base.
T=Image.new("RGBA",(320,440),(0,0,0,0)); d=ImageDraw.Draw(T)
# branches first (behind canopy)
def branch(pts,w0):
    for i in range(len(pts)-1):
        w=int(w0*(1-i/len(pts)*0.6))
        line(d,[pts[i],pts[i+1]],TIMBER[1],w)
        line(d,[(pts[i][0]-w//4,pts[i][1]),(pts[i+1][0]-w//4,pts[i+1][1])],TIMBER[3],max(2,w//3))
branch([(160,300),(120,240),(82,196),(52,168)],26)
branch([(160,290),(196,232),(238,196),(268,172)],24)
branch([(158,270),(150,205),(142,150),(146,108)],22)
branch([(162,280),(202,244),(236,222)],15)
branch([(156,300),(114,268),(80,248)],14)
# trunk: 46px base tapering to 26
trunk=[(137,430),(183,430),(174,300),(168,238),(152,238),(146,300)]
d.polygon(trunk,fill=TIMBER[1])
speckle(T,trunk,TIMBER,0.4,3,61); d=ImageDraw.Draw(T)
rr=random.Random(62)
for i in range(26):  # bark furrows
    x=rr.uniform(142,178); y0=rr.uniform(250,400)
    pts=[(x+math.sin((y0+k*14)/22)*3,y0+k*14) for k in range(3)]
    line(d,pts,rr.choice([TIMBER[0],TIMBER[3]]),2)
line(d,[(140,428),(148,300),(154,242)],TIMBER[3],4)   # NW light edge
line(d,[(181,428),(173,300),(167,242)],TIMBER[0],4)   # SE shade edge
d.ellipse([152,330,170,356],fill=TIMBER[0])           # hollow knot
d.ellipse([156,335,166,350],fill=OUTLINE)
# roots (contact detail, no disc) + base rocks + grass
for sgn in (-1,1):
    for k,(dx,dy) in enumerate([(52,2),(38,-8),(66,6)]):
        d.polygon([(160+sgn*14,428),(160+sgn*dx,428+dy-4),(160+sgn*dx,432+dy),(160+sgn*16,434)],
                  fill=TIMBER[1] if k%2 else TIMBER[2])
        line(d,[(160+sgn*16,426),(160+sgn*dx,426+dy)],TIMBER[3],2)
for i in range(18):
    x=160+rr.gauss(0,52); y=430+rr.uniform(-2,6)
    if rr.random()<0.45: d.ellipse([x-5,y-3,x+5,y+3],fill=rr.choice(STONE[:3]))
    else:
        for k in range(3): line(d,[(x+k*2-2,y),(x+k*3-3,y-rr.randint(6,11))],rr.choice(FOLIAGE[1:4]),1)
d.ellipse([104,428,116,435],fill=STONE[0]); d.ellipse([206,429,218,436],fill=STONE[3])
d.ellipse([209,430,215,433],fill=STONE[2])
for i in range(16):  # moss on trunk/roots
    x,y=rr.uniform(140,182),rr.uniform(360,430)
    d.ellipse([x-5,y-3,x+5,y+3],fill=rr.choice(FOLIAGE[1:5]))
# canopy: clustered masses, centre notch split, 1px edges
blobs=[(78,150,62,46),(150,96,66,50),(232,140,60,46),(112,196,54,38),
       (208,196,54,38),(160,150,58,44),(52,208,40,30),(268,208,40,30)]
mask=Image.new("L",T.size,0); md=ImageDraw.Draw(mask)
for cx,cy,rx,ry in blobs: md.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=255)
# carve lower-centre notch (occlusion relief over trunk)
md.ellipse([134,200,186,246],fill=0)
mp=mask.load(); px=T.load(); rr=random.Random(71)
cell={}; edge_n={}
for y in range(T.height):
    for x in range(T.width):
        ek=(x//7,y//7)
        if ek not in edge_n: edge_n[ek]=rr.random()
        # ragged silhouette: erode/dilate by clustered noise near edge
        inside = mp[x,y] and not (edge_n[ek]<0.30 and
            (x<6 or not mp[x-6,y] or x>313 or not mp[x+6,y] or y<6 or not mp[x,y-6] or not mp[x,y+6]))
        if not inside: continue
        key=(x//4,y//4)
        if key not in cell: cell[key]=rr.random()
        n=cell[key]
        lit=0.50-(x-160)/330-(y-140)/260+(n-0.5)*0.5
        idx=max(0,min(5,int(lit*6)))
        px[x,y]=FOLIAGE[idx]
# canopy edge outline + fruit + hanging moss strands
edge=[]
for y in range(1,T.height-1):
    for x in range(1,T.width-1):
        if px[x,y][3] and not (px[x-1,y][3] and px[x+1,y][3] and px[x,y-1][3] and px[x,y+1][3]):
            if rr.random()<0.75: edge.append((x,y))
for x,y in edge: px[x,y]=FOLIAGE[0]
d=ImageDraw.Draw(T)
for i in range(26):
    x,y=rr.randint(30,290),rr.randint(60,230)
    if T.getpixel((x,y))[3]: d.ellipse([x-3,y-3,x+3,y+3],fill=WARM[0])
for i in range(14):
    x=rr.choice([rr.randint(24,90),rr.randint(230,296)]); y=rr.randint(180,225)
    line(d,[(x,y),(x+rr.randint(-4,4),y+rr.randint(18,38))],FOLIAGE[2],2)
# hanging lantern (shared warm/timber)
line(d,[(238,214),(238,232)],OUTLINE,2)
d.rectangle([231,232,245,250],fill=OUTLINE); d.rectangle([234,235,242,247],fill=WARM[1])
T.save(OUT+"briarford_tree.png")

# ================= separate soft contact shadow =====================
SH=Image.new("RGBA",(256,96),(0,0,0,0)); px=SH.load()
for y in range(96):
    for x in range(256):
        dd=((x-128)/124)**2+((y-48)/44)**2
        if dd<1:
            a=int(120*(1-dd)**1.4)//12*12   # stepped alpha, pixel feel
            if a>0: px[x,y]=(18,26,18,a)
SH.save(OUT+"contact_shadow.png")

# ---- report ----
def cols(p):
    im=Image.open(p).convert("RGBA")
    return im, {c for c in im.getdata() if c[3]>0}
hi,hc=cols(OUT+"briarford_house.png"); ti,tc=cols(OUT+"briarford_tree.png")
print("house",hi.size,"colours",len(hc),"bbox",hi.getchannel("A").getbbox())
print("tree ",ti.size,"colours",len(tc),"bbox",ti.getchannel("A").getbbox())
print("shared exact colours",len(hc&tc))
print(sorted('#%02x%02x%02x'%c[:3] for c in hc&tc))
