#!/usr/bin/env python3
"""M2 mobs2: fix mobs1 FAIL75 (blocky/grey, detail lost).
Bevelled octagonal tapered prisms + lathe/ball curved forms (no plain boxes),
strong per-mob colour separation, big readable eyes/sockets/teeth/claws/cores
at 480x270. Manual/Python vertex-colour flat GLBs. Metres +Y facing -Z.
Candidate only. No raw store art / spend / publish / push / integration."""
import json, math, os, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2mobs2"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def quad(a,b,c,d,col): return [([a,b,c],col),([a,c,d],col)]

def prism(cx,cy,cz,rxb,rzb,rxt,rzt,h,col,n=8,leanx=0.0,leanz=0.0,bev=0.16):
    """Bevelled tapered prism: inset bottom/top rings -> chamfered edges, not a box."""
    rings=[]
    for t,s in ((0.0,1-bev),(bev,1.0),(1-bev,1.0),(1.0,1-bev)):
        rx=(rxb+(rxt-rxb)*t)*s; rz=(rzb+(rzt-rzb)*t)*s
        rings.append([(cx+leanx*t+rx*math.cos(2*math.pi*i/n+math.pi/n),cy+h*t,
                       cz+leanz*t+rz*math.sin(2*math.pi*i/n+math.pi/n)) for i in range(n)])
    tr=[]
    for k in range(3):
        for i in range(n):
            j=(i+1)%n; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],col)
    for i in range(1,n-1):
        tr.append(([rings[3][0],rings[3][i+1],rings[3][i]],col))
        tr.append(([rings[0][0],rings[0][i],rings[0][i+1]],col))
    return tr

def lathe(cx,cy,cz,prof,col,n=10,rzs=0.85):
    """prof=[(radius,y_offset),...] curved profile of revolution."""
    rings=[[(cx+r*math.cos(2*math.pi*i/n),cy+y,cz+r*rzs*math.sin(2*math.pi*i/n)) for i in range(n)] for r,y in prof]
    tr=[]
    for k in range(len(prof)-1):
        for i in range(n):
            j=(i+1)%n; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],col)
    return tr

def ball(cx,cy,cz,r,col,sx=1.0,sy=1.0,sz=1.0,n=10):
    tr=[]; rings=[]
    for k in range(7):
        ph=math.pi*k/6; rr=r*math.sin(ph); y=cy+r*sy*math.cos(ph)
        rings.append([(cx+rr*sx*math.cos(2*math.pi*i/n),y,cz+rr*sz*math.sin(2*math.pi*i/n)) for i in range(n)])
    for k in range(6):
        for i in range(n):
            j=(i+1)%n; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],col)
    return tr

def tube(p0,p1,r0,r1,col,n=8):
    """Tapered octagonal tube along segment (curved-limb feel, bevelled ends)."""
    d=[p1[i]-p0[i] for i in range(3)]; L=math.sqrt(sum(v*v for v in d)) or 1; d=[v/L for v in d]
    ref=(0,1,0) if abs(d[1])<0.9 else (1,0,0)
    u=[d[1]*ref[2]-d[2]*ref[1],d[2]*ref[0]-d[0]*ref[2],d[0]*ref[1]-d[1]*ref[0]]
    ul=math.sqrt(sum(v*v for v in u)) or 1; u=[v/ul for v in u]
    v=[d[1]*u[2]-d[2]*u[1],d[2]*u[0]-d[0]*u[2],d[0]*u[1]-d[1]*u[0]]
    rings=[]
    for t,s in ((0.0,0.78),(0.14,1.0),(0.86,1.0),(1.0,0.72)):
        r=(r0+(r1-r0)*t)*s; c=[p0[i]+(p1[i]-p0[i])*t for i in range(3)]
        rings.append([tuple(c[i]+r*(u[i]*math.cos(2*math.pi*k/n)+v[i]*math.sin(2*math.pi*k/n)) for i in range(3)) for k in range(n)])
    tr=[]
    for k in range(3):
        for i in range(n):
            j=(i+1)%n; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],col)
    return tr

def spike(p0,p1,r,col,n=7):  # cone to a point, direction-aware
    return tube(p0,p1,r,0.004,col,n)
def disc(cx,cy,cz,r,col,n=10):  # flat fan facing -Z (eye socket / face plate)
    c=(cx,cy,cz); pts=[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n),cz) for i in range(n)]
    return [([c,pts[(i+1)%n],pts[i]],col) for i in range(n)]
def eye(x,y,z,r,col,sock=C("#241E1A")):
    return disc(x,y,z+0.012,r*1.55,sock)+ball(x,y,z,r,col,sy=1.15,sz=0.55,n=8)
def ring(cx,cy,cz,R,r,col,tilt=0.0,n=14):
    tr=[]; pts=[(cx+R*math.cos(2*math.pi*i/n),cy+R*math.sin(2*math.pi*i/n)*math.cos(tilt),
                cz+R*math.sin(2*math.pi*i/n)*math.sin(tilt)) for i in range(n)]
    for i in range(n): tr+=tube(pts[i],pts[(i+1)%n],r,r,col,6)
    return tr

# ---------- mobs: distinct hue family + pale face/belly + saturated accent ----------
def wolf():
    p={}; fur=C("#64769E"); dark=C("#3E4A6E"); cream=C("#E8DCC2"); teal=C("#3EC6B4")
    p["body"]=ball(0,0.74,0.08,0.34,fur,sx=0.72,sy=0.78,sz=1.55)
    p["belly"]=ball(0,0.60,0.02,0.30,cream,sx=0.62,sy=0.62,sz=1.35)
    p["chest_ruff"]=ball(0,0.78,-0.40,0.30,dark,sx=0.95,sy=1.0,sz=0.75)
    p["head"]=ball(0,0.96,-0.60,0.21,fur,sx=0.92,sy=0.95,sz=1.0)
    p["face_plate"]=ball(0,0.93,-0.74,0.155,cream,sx=0.95,sy=0.9,sz=0.7)
    p["snout"]=prism(0,0.80,-0.98,0.085,0.16,0.065,0.11,0.16,cream,leanz=0.05)
    p["nose"]=ball(0,0.93,-1.02,0.045,C("#2A2230"),sz=0.7)
    p["jaw"]=prism(0,0.72,-0.95,0.07,0.13,0.055,0.09,0.08,dark,leanz=0.04)
    for s,sg in (("L",-1),("R",1)):
        p[f"ear_{s}"]=spike((sg*0.12,1.10,-0.56),(sg*0.17,1.36,-0.50),0.065,dark)
        p[f"ear_inner_{s}"]=spike((sg*0.12,1.12,-0.62),(sg*0.16,1.30,-0.58),0.032,C("#C98A9A"))
        p[f"eye_{s}"]=eye(sg*0.095,1.00,-0.80,0.038,C("#FFB53E"))
        p[f"brow_{s}"]=tube((sg*0.045,1.08,-0.79),(sg*0.15,1.05,-0.75),0.020,0.014,dark,6)
        p[f"fang_{s}"]=spike((sg*0.055,0.82,-0.97),(sg*0.055,0.68,-0.99),0.020,C("#FFF6E0"))
        for nm,zz in (("front",-0.36),("back",0.42)):
            p[f"leg_{nm}_{s}"]=tube((sg*0.16,0.58,zz),(sg*0.17,0.14,zz-0.02),0.085,0.055,fur)
            p[f"paw_{nm}_{s}"]=ball(sg*0.17,0.07,zz-0.07,0.085,dark,sx=0.9,sy=0.62,sz=1.35)
            cl=[]
            for k in (-1,0,1): cl+=spike((sg*0.17+k*0.04,0.06,zz-0.17),(sg*0.17+k*0.045,0.02,zz-0.27),0.013,cream,6)
            p[f"claws_{nm}_{s}"]=cl
    p["tail"]=tube((0,0.86,0.55),(0.06,1.20,1.02),0.085,0.035,dark)+ball(0.06,1.22,1.04,0.07,cream)
    sp=[]
    for i,zz in enumerate((-0.30,0.0,0.28,0.50)):
        sp+=spike((0,0.98-0.03*i,zz),(0,1.34-0.07*i,zz+0.13),0.055,teal)
    p["shard_spines"]=sp
    p["collar_shard"]=spike((0,0.62,-0.62),(0,0.40,-0.70),0.045,teal)
    return p,1.36,{"anchor_head":[0,0.96,-0.6],"anchor_bite":[0,0.85,-1.05],"anchor_back":[0,1.05,0.1]},(0.36,1.05)

def sprite():
    p={}; core=C("#57D8C2"); deep=C("#2E7E8C"); pale=C("#F2F0D8"); gold=C("#E8B84B")
    p["core"]=ball(0,0.98,0,0.24,core,sy=1.22,sz=0.92)
    p["belly_glow"]=ball(0,0.92,-0.13,0.125,pale,sy=1.15,sz=0.6)
    p["face_plate"]=disc(0,1.06,-0.185,0.105,pale)
    p["crown_shard"]=spike((0,1.16,0),(0,1.62,0.04),0.07,deep)
    p["crown_gem"]=ball(0,1.24,-0.10,0.05,gold)
    shards=[]
    for i in range(7):
        a=2*math.pi*i/7; x=0.33*math.cos(a); z=0.30*math.sin(a)
        shards+=spike((x,0.86+0.09*math.sin(2*a),z),(x*1.25,1.20+0.09*math.sin(2*a),z*1.25),0.045,deep if i%2 else core)
    p["orbit_shards"]=shards
    for s,sg in (("L",-1),("R",1)):
        p[f"wing_{s}"]=ball(sg*0.36,1.14,0.10,0.20,pale,sx=1.5,sy=0.55,sz=0.28)
        p[f"wing_tip_{s}"]=spike((sg*0.52,1.16,0.12),(sg*0.78,1.30,0.20),0.045,gold)
        p[f"eye_{s}"]=eye(sg*0.07,1.08,-0.22,0.040,C("#22303A"),sock=C("#BFE8DC"))
        p[f"cheek_{s}"]=disc(sg*0.105,0.99,-0.185,0.028,C("#E89AA8"))
    p["mouth"]=disc(0,0.97,-0.20,0.022,C("#8C4A5A"))
    p["tail_shard"]=spike((0,0.72,0.03),(0,0.34,0.08),0.055,deep)
    p["halo_ring"]=ring(0,1.02,0.06,0.38,0.022,gold,tilt=0.35)
    p["glow_ring"]=ring(0,0.50,0,0.22,0.024,core,tilt=math.pi/2)
    return p,1.62,{"anchor_core":[0,0.98,0],"anchor_cast":[0,1.25,-0.2]},(0.32,1.55)

def husk():
    p={}; bone=C("#EDE3CC"); cloth=C("#A8542E"); dark=C("#4A2E22"); teal=C("#3EC6B4")
    for s,sg in (("L",-1),("R",1)):
        p[f"leg_{s}"]=tube((sg*0.13,0.86,0.02),(sg*0.15,0.16,0.0),0.075,0.05,dark)
        p[f"boot_{s}"]=ball(sg*0.15,0.07,-0.05,0.09,dark,sx=0.85,sy=0.6,sz=1.5)
        ex,ey,hx,hy=sg*0.36,1.04,sg*0.42,0.58
        p[f"arm_upper_{s}"]=tube((sg*0.25,1.40,0),(ex,ey,-0.06),0.075,0.055,cloth)
        p[f"arm_lower_{s}"]=tube((ex,ey,-0.06),(hx,hy,-0.14),0.055,0.038,bone)
        p[f"hand_{s}"]=ball(hx,hy,-0.15,0.06,bone,sy=1.2)
        cl=[]
        for k in (-1,0,1): cl+=spike((hx+k*0.045,hy-0.05,-0.17),(hx+k*0.06,hy-0.30,-0.22),0.016,C("#FFF6E0"),6)
        p[f"claws_{s}"]=cl
        p[f"eye_{s}"]=eye(sg*0.065,1.58,-0.15,0.042,C("#FF5A3C"))
    p["torso"]=lathe(0,0.80,0,[(0.17,0),(0.23,0.22),(0.20,0.46),(0.25,0.62),(0.16,0.74)],cloth)
    ribs=[]
    for i in range(3): ribs+=ring(0,1.08+0.13*i,-0.02,0.205-0.015*i,0.020,bone,tilt=math.pi/2,n=12)
    p["ribs"]=ribs
    p["shard_chest"]=spike((0,1.02,-0.20),(0,1.34,-0.26),0.05,teal)
    p["core_glow"]=ball(0,1.16,-0.22,0.055,teal,sz=0.6)
    p["head"]=ball(0,1.60,-0.03,0.145,bone,sy=1.18,sz=0.95)
    p["hood"]=ball(0,1.68,0.06,0.155,cloth,sy=1.12,sz=0.95)
    p["hood_trim"]=ring(0,1.62,-0.06,0.145,0.022,C("#E8B84B"),tilt=0.25,n=12)
    p["jaw"]=prism(0,1.40,-0.10,0.07,0.07,0.055,0.055,0.10,bone)
    teeth=[]
    for k in (-2,-1,0,1,2): teeth+=spike((k*0.028,1.50,-0.145),(k*0.028,1.42,-0.15),0.010,C("#FFF6E0"),5)
    p["teeth"]=teeth
    p["tatter_skirt"]=lathe(0,0.34,0,[(0.31,0),(0.26,0.24),(0.20,0.50)],dark,n=11)
    p["belt"]=ring(0,0.86,0,0.21,0.03,C("#E8B84B"),tilt=math.pi/2,n=12)
    return p,1.86,{"anchor_head":[0,1.6,0],"anchor_claw_R":[0.42,0.45,-0.2],"anchor_claw_L":[-0.42,0.45,-0.2]},(0.30,1.65)

def bramble():
    p={}; bark=C("#7A5230"); dark=C("#4E3420"); moss=C("#5E8C3E"); leaf=C("#86B04E"); cream=C("#F0E2C0")
    p["body"]=ball(0,0.66,0.06,0.46,bark,sx=0.95,sy=0.88,sz=1.12)
    p["belly"]=ball(0,0.50,-0.08,0.36,cream,sx=0.8,sy=0.7,sz=1.0)
    p["moss_back"]=ball(0,0.92,0.14,0.40,moss,sx=0.95,sy=0.66,sz=1.05)
    p["head"]=ball(0,0.62,-0.50,0.27,bark,sy=0.92)
    p["face_plate"]=ball(0,0.60,-0.68,0.19,cream,sx=0.95,sy=0.85,sz=0.65)
    p["snout"]=prism(0,0.44,-0.84,0.11,0.13,0.085,0.09,0.18,dark)
    p["nose"]=ball(0,0.58,-0.90,0.05,C("#33241A"),sz=0.7)
    for s,sg in (("L",-1),("R",1)):
        p[f"eye_{s}"]=eye(sg*0.11,0.72,-0.79,0.040,C("#FFB53E"))
        p[f"brow_leaf_{s}"]=ball(sg*0.12,0.82,-0.68,0.09,leaf,sx=1.3,sy=0.45,sz=0.7)
        p[f"tusk_{s}"]=spike((sg*0.14,0.44,-0.82),(sg*0.19,0.74,-0.92),0.032,cream)
        for nm,zz in (("front",-0.34),("back",0.42)):
            p[f"leg_{nm}_{s}"]=tube((sg*0.30,0.52,zz),(sg*0.32,0.14,zz),0.115,0.085,bark)
            p[f"rootfoot_{nm}_{s}"]=ball(sg*0.32,0.07,zz-0.06,0.13,dark,sx=1.0,sy=0.55,sz=1.4)
            cl=[]
            for k in (-1,0,1): cl+=spike((sg*0.32+k*0.06,0.06,zz-0.20),(sg*0.32+k*0.07,0.02,zz-0.32),0.016,cream,6)
            p[f"claws_{nm}_{s}"]=cl
        p[f"branch_arm_{s}"]=tube((sg*0.42,0.76,-0.10),(sg*0.74,0.38,-0.36),0.075,0.035,bark)
        tw=[]
        for k in (-1,0,1): tw+=spike((sg*0.74,0.38,-0.36),(sg*(0.82+0.05*abs(k)),0.22,-0.46+0.07*k),0.018,dark,6)
        p[f"twig_claws_{s}"]=tw
    th=[]
    for i in range(9):
        a=i/8*math.pi*1.25-0.35; x=0.36*math.cos(a); z=0.36*math.sin(a)
        th+=spike((x,1.02,z),(x*1.2,1.38,z*1.2+0.06),0.036,cream)
    p["thorns"]=th
    lv=[]
    for i in range(10):
        a=2*math.pi*i/10; lv+=ball(0.44*math.cos(a),1.08+0.07*math.sin(3*a),0.44*math.sin(a),0.115,leaf if i%2 else moss,sy=0.8)
    p["leaf_clumps"]=lv
    p["berries"]=sum((ball(0.30*math.cos(2*math.pi*i/6),1.16,0.30*math.sin(2*math.pi*i/6)-0.1,0.035,C("#C94E6A")) for i in range(6)),[])
    p["vine_tail"]=tube((0,0.68,0.52),(0.20,0.34,0.98),0.06,0.02,moss)+ball(0.20,0.32,1.0,0.07,leaf)
    return p,1.44,{"anchor_head":[0,0.62,-0.5],"anchor_bite":[0,0.52,-0.92]},(0.54,1.15)

def golem():
    p={}; stone=C("#C2A878"); dark=C("#8C744C"); trim=C("#6E5636"); crystal=C("#3EC6B4"); moss=C("#6E9A4A")
    for s,sg in (("L",-1),("R",1)):
        p[f"leg_{s}"]=prism(sg*0.23,0.14,0,0.15,0.16,0.17,0.18,0.54,dark)
        p[f"foot_{s}"]=ball(sg*0.23,0.08,-0.06,0.17,stone,sx=0.95,sy=0.55,sz=1.35)
        toes=[]
        for k in (-1,0,1): toes+=ball(sg*0.23+k*0.09,0.06,-0.27,0.05,trim,sy=0.7)
        p[f"toes_{s}"]=toes
        p[f"shoulder_{s}"]=ball(sg*0.54,1.36,0,0.25,stone,sy=0.92)
        p[f"shoulder_moss_{s}"]=ball(sg*0.54,1.52,-0.06,0.16,moss,sy=0.55)
        p[f"arm_upper_{s}"]=tube((sg*0.56,1.30,0),(sg*0.70,0.90,-0.05),0.145,0.115,stone)
        p[f"fist_{s}"]=ball(sg*0.72,0.66,-0.07,0.22,dark,sy=0.95)
        kn=[]
        for k in (-1,0,1): kn+=ball(sg*0.72+k*0.11,0.56,-0.24,0.06,trim)
        p[f"knuckles_{s}"]=kn
        p[f"shoulder_shard_{s}"]=spike((sg*0.54,1.54,0.04),(sg*0.60,1.92,0.12),0.06,crystal)
        p[f"eye_{s}"]=eye(sg*0.075,1.56,-0.20,0.038,crystal)
    p["torso"]=prism(0,0.64,0,0.36,0.27,0.46,0.25,0.76,stone)
    p["belly_plate"]=ball(0,0.94,-0.24,0.27,dark,sx=1.05,sy=1.1,sz=0.45)
    p["core_ring"]=ring(0,1.16,-0.34,0.17,0.028,C("#E8B84B"),tilt=0.12,n=14)
    p["core"]=ball(0,1.16,-0.34,0.125,crystal,sz=0.65)
    p["core_glow"]=ball(0,1.16,-0.42,0.07,C("#CFF7EC"),sz=0.5)
    p["head"]=prism(0,1.40,-0.02,0.19,0.17,0.17,0.15,0.32,dark)
    p["brow"]=tube((-0.19,1.64,-0.19),(0.19,1.64,-0.19),0.045,0.045,trim)
    p["jaw"]=prism(0,1.34,-0.10,0.14,0.10,0.11,0.08,0.12,stone)
    teeth=[]
    for k in (-1,0,1): teeth+=spike((k*0.07,1.44,-0.20),(k*0.07,1.34,-0.21),0.016,C("#FFF6E0"),5)
    p["teeth"]=teeth
    bk=[]
    for i,zz in enumerate((-0.12,0.08,0.24)): bk+=spike((0,1.38,zz),(0,1.86-0.10*i,zz+0.14),0.07,crystal)
    p["back_shards"]=bk
    p["belt"]=ring(0,0.70,0,0.38,0.035,trim,tilt=math.pi/2,n=12)
    return p,1.92,{"anchor_head":[0,1.56,0],"anchor_fist_R":[0.72,0.66,-0.07],"anchor_core":[0,1.16,-0.34]},(0.56,1.75)

def boss():
    # Keep mobs1 boss silhouette/scale; purple cape + bronze trim + cyan crown/core.
    p={}; dark=C("#3A3350"); stone=C("#7A6E8C"); bronze=C("#C9963C"); crystal=C("#57D8C2"); cape=C("#6E2E5E")
    for s,sg in (("L",-1),("R",1)):
        p[f"leg_{s}"]=prism(sg*0.25,0.16,0,0.16,0.17,0.18,0.19,1.04,dark)
        p[f"foot_{s}"]=ball(sg*0.25,0.09,-0.07,0.19,stone,sx=0.95,sy=0.55,sz=1.4)
        p[f"pauldron_{s}"]=ball(sg*0.70,2.06,0,0.35,stone,sy=0.9)
        p[f"pauldron_trim_{s}"]=ring(sg*0.70,2.06,-0.10,0.30,0.035,bronze,tilt=0.5,n=14)
        p[f"pauldron_gem_{s}"]=ball(sg*0.70,2.10,-0.34,0.07,crystal,sz=0.6)
        p[f"arm_upper_{s}"]=tube((sg*0.70,2.0,0),(sg*0.95,1.44,-0.06),0.165,0.13,dark)
        p[f"arm_lower_{s}"]=tube((sg*0.95,1.44,-0.06),(sg*1.03,0.96,-0.17),0.12,0.09,stone)
        p[f"hand_{s}"]=ball(sg*1.03,0.92,-0.18,0.11,dark,sy=1.15)
        cl=[]
        for k in (-1,0,1): cl+=spike((sg*1.03+k*0.07,0.86,-0.22),(sg*1.03+k*0.09,0.52,-0.30),0.026,crystal,6)
        p[f"claws_{s}"]=cl
        p[f"eye_{s}"]=eye(sg*0.095,2.34,-0.23,0.045,C("#FFB53E"))
        p[f"horn_{s}"]=tube((sg*0.17,2.48,0),(sg*0.47,2.86,0.10),0.05,0.012,bronze)
    p["torso"]=prism(0,1.14,0,0.42,0.30,0.56,0.28,0.98,dark)
    p["chest_plate"]=ball(0,1.72,-0.27,0.36,stone,sx=1.15,sy=1.05,sz=0.42)
    p["chest_trim"]=ring(0,1.82,-0.40,0.24,0.035,bronze,tilt=0.10,n=16)
    p["core"]=ball(0,1.82,-0.42,0.16,crystal,sz=0.62)
    p["core_glow"]=ball(0,1.82,-0.52,0.085,C("#CFF7EC"),sz=0.5)
    p["skirt"]=lathe(0,0.60,0.04,[(0.60,0),(0.50,0.34),(0.42,0.64)],cape,n=12)
    p["cape"]=lathe(0,0.36,0.38,[(0.62,0),(0.56,0.9),(0.44,1.78)],cape,n=12,rzs=0.30)
    p["cape_clasp"]=ball(0,2.08,-0.30,0.08,bronze,sz=0.6)
    p["head"]=ball(0,2.36,-0.02,0.21,stone,sy=1.15,sz=0.95)
    p["face_plate"]=ball(0,2.32,-0.16,0.155,C("#EDE3CC"),sx=0.95,sy=1.05,sz=0.6)
    p["jaw"]=prism(0,2.08,-0.12,0.13,0.11,0.10,0.09,0.16,dark)
    teeth=[]
    for k in (-2,-1,0,1,2): teeth+=spike((k*0.045,2.20,-0.26),(k*0.045,2.08,-0.27),0.014,C("#FFF6E0"),5)
    p["teeth"]=teeth
    p["brow"]=tube((-0.17,2.46,-0.22),(0.17,2.46,-0.22),0.04,0.04,bronze)
    cr=[]
    for i in range(5):
        a=(i-2)*0.45; cr+=spike((0.26*math.sin(a),2.50,0.10*math.cos(a)),(0.34*math.sin(a),3.04-0.11*abs(i-2),0.16*math.cos(a)),0.06,crystal)
    p["crown_shards"]=cr
    p["crown_band"]=ring(0,2.52,-0.02,0.23,0.032,bronze,tilt=0.18,n=14)
    bk=[]
    for i,zz in enumerate((-0.08,0.14,0.32)): bk+=spike((0,2.06,zz),(0,2.72-0.14*i,zz+0.18),0.09,crystal)
    p["back_shards"]=bk
    return p,3.04,{"anchor_head":[0,2.36,0],"anchor_core":[0,1.82,-0.42],"anchor_claw_R":[1.03,0.7,-0.26]},(0.72,2.65)

MOBS=[("corruption_wolf",wolf),("shard_sprite",sprite),("husk",husk),("bramble_beast",bramble),("crystal_golem",golem),("remnant_warden_boss",boss)]
built={n:fn() for n,fn in MOBS}

def write_glb(path,name,parts,anchors,col_r,col_h):
    nodes=[]; meshes=[]; accessors=[]; bviews=[]; buf=bytearray()
    def add_view(data,target=34962):
        while len(buf)%4: buf.append(0)
        off=len(buf); buf.extend(data)
        bviews.append({"buffer":0,"byteOffset":off,"byteLength":len(data),"target":target}); return len(bviews)-1
    def add_mesh(pname,tris):
        pos=[];col=[];idx=[]
        for vs,c in tris:
            bi=len(pos)//3
            for v in vs: pos+=list(v); col+=list(c)
            idx+=[bi,bi+1,bi+2]
        pv=add_view(struct.pack("<%df"%len(pos),*pos)); cv=add_view(struct.pack("<%df"%len(col),*col))
        iv=add_view(struct.pack("<%dI"%len(idx),*idx),34963)
        accessors.append({"bufferView":pv,"componentType":5126,"count":len(pos)//3,"type":"VEC3",
            "min":[min(pos[0::3]),min(pos[1::3]),min(pos[2::3])],"max":[max(pos[0::3]),max(pos[1::3]),max(pos[2::3])]})
        accessors.append({"bufferView":cv,"componentType":5126,"count":len(col)//3,"type":"VEC3"})
        accessors.append({"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"})
        meshes.append({"name":pname,"primitives":[{"attributes":{"POSITION":len(accessors)-3,"COLOR_0":len(accessors)-2},
            "indices":len(accessors)-1,"material":0}]})
        return len(meshes)-1
    root=[]
    for pname,tris in parts.items():
        nodes.append({"name":pname,"mesh":add_mesh(pname,tris)}); root.append(len(nodes)-1)
    for an,xyz in anchors.items():
        nodes.append({"name":an,"translation":xyz}); root.append(len(nodes)-1)
    nodes.append({"name":"COL_capsule","mesh":add_mesh("COL_capsule",prism(0,0,0,col_r,col_r,col_r*0.9,col_r*0.9,col_h,C("#FF00FF"),10)),
                  "extras":{"collision_proxy":True,"hide_in_game":True}}); root.append(len(nodes)-1)
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_mobs2.py manual/python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
      "nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],
      "materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.95},"doubleSided":True}],
      "extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True,"fixes":"mobs1 FAIL75 blocky/grey"}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)

stats={}
for name,(parts,h,anchors,(cr,ch)) in built.items():
    write_glb(os.path.join(OUT,name+".glb"),name,parts,anchors,cr,ch)
    tris=sum(len(t) for t in parts.values())
    stats[name]={"height_m":h,"parts":len(parts),"tris":tris,"part_names":list(parts),"anchors":list(anchors),"col_r":cr,"col_h":ch}
    print(name,h,tris,len(parts))

def render(placements,path,night=False,scene=False):
    W,H=480,270; gy=240
    img=Image.new("RGB",(W,H),tuple(int(v*255) for v in C("#1E2A44" if night else "#A8C4D8")))
    d=ImageDraw.Draw(img)
    # sky bands + distant hills (organic, no checker/slab ground)
    for i,col in enumerate(("#2A3A5C","#24344E","#1E2A44") if night else ("#B2CCDC","#AEC8D8","#A8C4D4")):
        d.rectangle([0,i*36,W,(i+1)*36],fill=tuple(int(v*255) for v in C(col)))
    hill=C("#2E4034" if night else "#6E8C58")
    d.polygon([(0,gy-34),(90,gy-72),(190,gy-40),(300,gy-80),(410,gy-44),(W,gy-64),(W,gy),(0,gy)],
              fill=tuple(int(v*255) for v in hill))
    d.polygon([(0,gy-6),(W,gy-30),(W,H),(0,H)],fill=tuple(int(v*255) for v in C("#33402E" if night else "#7A8C3E")))
    # organic path + ground variation patches
    d.polygon([(150,H),(225,gy-8),(285,gy-10),(370,H)],fill=tuple(int(v*255) for v in C("#5E5648" if night else "#C2B088")))
    for (px,py,pr,col) in [(60,252,34,"#66782E"),(420,250,40,"#66782E"),(120,262,26,"#8C9C4A"),(360,264,30,"#8C9C4A")]:
        if night: col="#2A3626"
        d.ellipse([px-pr,py-7,px+pr,py+7],fill=tuple(int(v*255) for v in C(col)))
    if scene:
        for tx,ts in ((34,1.0),(118,0.8),(408,0.9),(458,1.1)):
            d.rectangle([tx-3,gy-34*ts,tx+3,gy],fill=tuple(int(v*255) for v in C("#5C4030")))
            for k in range(3):
                wdt=(30-7*k)*ts; top=gy-(52+30*k)*ts
                d.polygon([(tx-wdt,gy-30*ts-22*k*ts),(tx,top),(tx+wdt,gy-30*ts-22*k*ts)],
                          fill=tuple(int(v*255) for v in C("#2E4630" if night else "#4E7A3E")))
        for rx in (196,306):
            d.polygon([(rx,gy),(rx+14,gy-24),(rx+36,gy-16),(rx+44,gy)],fill=tuple(int(v*255) for v in C("#5A5A52" if night else "#A89C84")))
        if night:
            for lx,ly in [(90,110),(240,70),(390,100)]:
                for rr,cc in [(30,"#2A3A52"),(18,"#3A4E6A")]:
                    d.ellipse([lx-rr,ly-rr,lx+rr,ly+rr],fill=tuple(int(v*255) for v in C(cc)))
                d.ellipse([lx-4,ly-4,lx+4,ly+4],fill=(240,230,200))
    # contact shadows
    yaw=math.radians(-22)
    for name,ox,oz,scale in placements:
        sx=240+ox*scale*math.cos(yaw); sy=gy+oz*scale*0.32
        r=stats[name]["col_r"]*scale*1.15
        d.ellipse([sx-r,sy-5,sx+r,sy+6],fill=tuple(int(v*255) for v in C("#24301E" if night else "#55662A")))
    polys=[]
    for name,ox,oz,scale in placements:
        for tris in built[name][0].values():
            for vs,c in tris:
                pts=[];depth=0
                for (x,y,z) in vs:
                    X=x+ox; Z=z+oz
                    rx=X*math.cos(yaw)-Z*math.sin(yaw); rz=X*math.sin(yaw)+Z*math.cos(yaw)
                    pts.append((240+rx*scale,gy-y*scale+rz*scale*0.30)); depth+=rz
                (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=vs
                ux,uy,uz=x2-x1,y2-y1,z2-z1; vx,vy,vz=x3-x1,y3-y1,z3-z1
                nx,ny,nz=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx; nl=math.sqrt(nx*nx+ny*ny+nz*nz) or 1
                li=0.58+0.48*max(0,(nx*0.35+ny*0.8-nz*0.55)/nl)
                if night: li*=0.62
                # keep saturated accents readable at night
                if night and max(c)-min(c)>0.25: li=min(1.05,li*1.45)
                polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys:
        d.polygon(pts,fill=col,outline=tuple(int(v*0.72) for v in col))
    img.save(path); return img

names=[n for n,_ in MOBS]
render([(n,x,0,48) for n,x in zip(names,(-3.25,-2.05,-1.0,0.15,1.45,2.95))],os.path.join(OUT,"lineup_480x270.png"))
scene=[("remnant_warden_boss",0.35,-1.2,50),("crystal_golem",-2.15,-0.6,54),("corruption_wolf",1.85,0.95,58),
       ("bramble_beast",-3.15,0.55,56),("husk",3.35,-0.7,53),("shard_sprite",-0.85,0.85,58)]
render(scene,os.path.join(OUT,"scene_day_480x270.png"),scene=True)
render(scene,os.path.join(OUT,"scene_night_480x270.png"),night=True,scene=True)
Image.open(os.path.join(OUT,"lineup_480x270.png")).resize((960,540),Image.NEAREST).save(os.path.join(OUT,"preview_2x.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
print("done")
