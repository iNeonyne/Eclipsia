#!/usr/bin/env python3
"""M2 cast3: townsfolk refine (cast2 Elyra candidate noted, townsfolk still blocky).
Elyra identity kept white bob/purple petal skirt/solid gold halo. Townsfolk:
smoother higher-segment lathe/ball/tube, role poses, faces, cloth folds, props in hands.
Manual/Python, vertex colours, flat shading, metres +Y facing -Z."""
import json, math, os, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2cast3"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def quad(a,b,c,d,col): return [([a,b,c],col),([a,c,d],col)]

def lathe(profile,col,n=16,cx=0.0,cz=0.0,arc=None,cap_top=True,cap_bot=True):
    """profile=[(y,rx,rz),...] bottom->top. arc=(a0,a1) partial (radians, 0=+x, front=-z is -pi/2)."""
    a0,a1=arc if arc else (0,2*math.pi); seg=n if arc else n
    rings=[]
    for (y,rx,rz) in profile:
        rings.append([(cx+rx*math.cos(a0+(a1-a0)*i/seg),y,cz+rz*math.sin(a0+(a1-a0)*i/seg)) for i in range(seg+1 if arc else seg)])
    tr=[]
    for k in range(len(rings)-1):
        m=len(rings[k])
        for i in range(m-1 if arc else m):
            j=(i+1)%m; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],col)
    if not arc:
        if cap_top:
            y,rx,rz=profile[-1]
            for i in range(1,n-1): tr.append(([rings[-1][0],rings[-1][i+1],rings[-1][i]],col))
        if cap_bot:
            for i in range(1,n-1): tr.append(([rings[0][0],rings[0][i],rings[0][i+1]],col))
    return tr

def ball(cx,cy,cz,r,col,sy=1.0,sz=1.0,n=14):
    prof=[]
    for k in range(8):
        ph=math.pi*k/7; prof.append((cy+r*sy*math.cos(ph),max(r*math.sin(ph),0.001),max(r*sz*math.sin(ph),0.001)))
    prof.reverse(); return lathe(prof,col,n,cx,cz)

def tube(p0,p1,r0,r1,col,n=10,flat=1.0):
    dx,dy,dz=p1[0]-p0[0],p1[1]-p0[1],p1[2]-p0[2]; L=math.sqrt(dx*dx+dy*dy+dz*dz) or 1
    d=(dx/L,dy/L,dz/L); ref=(0,0,1) if abs(d[2])<0.9 else (1,0,0)
    u=(d[1]*ref[2]-d[2]*ref[1],d[2]*ref[0]-d[0]*ref[2],d[0]*ref[1]-d[1]*ref[0])
    ul=math.sqrt(sum(v*v for v in u)) or 1; u=tuple(v/ul for v in u)
    v=(d[1]*u[2]-d[2]*u[1],d[2]*u[0]-d[0]*u[2],d[0]*u[1]-d[1]*u[0])
    rings=[]
    for p,r in ((p0,r0),(p1,r1)):
        rings.append([tuple(p[i]+r*(math.cos(2*math.pi*k/n)*u[i]+flat*math.sin(2*math.pi*k/n)*v[i]) for i in range(3)) for k in range(n)])
    tr=[]
    for i in range(n):
        j=(i+1)%n; tr+=quad(rings[0][i],rings[0][j],rings[1][j],rings[1][i],col)
    for i in range(1,n-1):
        tr.append(([rings[1][0],rings[1][i+1],rings[1][i]],col)); tr.append(([rings[0][0],rings[0][i],rings[0][i+1]],col))
    return tr

def torus(cx,cy,cz,R,r,col,tilt=0.45,n=20,m=8):
    tr=[]; rings=[]
    for i in range(n):
        a=2*math.pi*i/n; cen=(cx+R*math.cos(a),cy+R*math.sin(a)*math.sin(tilt),cz+R*math.sin(a)*math.cos(tilt))
        ring=[]
        for k in range(m):
            b=2*math.pi*k/m
            ring.append((cen[0]+r*math.cos(b)*math.cos(a),cen[1]+r*math.sin(b),cen[2]+r*math.cos(b)*math.sin(a)*math.cos(tilt)))
        rings.append(ring)
    for i in range(n):
        j=(i+1)%n
        for k in range(m):
            l=(k+1)%m; tr+=quad(rings[i][k],rings[i][l],rings[j][l],rings[j][k],col)
    return tr

def petal(cx,cy,cz,ang,length,width,col):
    """Flattened tapered petal pointing down-out at azimuth ang (0=+x,-pi/2=front)."""
    tip=(cx+math.cos(ang)*length*0.62,cy-length,cz+math.sin(ang)*length*0.55)
    mid=(cx+math.cos(ang)*length*0.30,cy-length*0.45,cz+math.sin(ang)*length*0.27)
    return tube((cx,cy,cz),mid,width,width*0.82,col,10,flat=0.45)+tube(mid,tip,width*0.82,0.004,col,10,flat=0.4)

SKIN=C("#E4B491"); SKIN2=C("#C08A5E"); DARK=C("#33241A")
def legs(pants,boot,hip=0.88,spread=0.11,r=0.062):
    p={}
    for s,sg in (("L",-1),("R",1)):
        knee=(sg*(spread+0.02),hip*0.52,-0.035)
        p[f"leg_{s}"]=tube((sg*spread,hip,0),knee,r*1.3,r*0.95,pants,10)+tube(knee,(sg*(spread+0.015),0.16,-0.01),r*0.95,r*0.75,pants,10)
        p[f"boot_{s}"]=ball(sg*(spread+0.015),0.07,-0.055,r*1.05,boot,sy=0.75,sz=1.9,n=10)+tube((sg*(spread+0.015),0.20,-0.01),(sg*(spread+0.015),0.06,-0.01),r*0.95,r*1.0,boot,10)
    return p
def arms(sleeve,skin=SKIN,sh_x=0.21,sh_y=1.40,r=0.05,drop=0.54,fwd=0.09,puff=0.0,poseL="down",poseR="down"):
    p={}
    for s,sg,pose in (("L",-1,poseL),("R",1,poseR)):
        sh=(sg*sh_x,sh_y,0)
        if pose=="hip":
            el=(sg*(sh_x+0.16),sh_y-0.20,-0.02); wr=(sg*(sh_x-0.03),sh_y-0.36,-0.17)
        elif pose=="raise":
            el=(sg*(sh_x+0.15),sh_y+0.04,-0.05); wr=(sg*(sh_x+0.10),sh_y+0.36,-0.09)
        elif pose=="hold":
            el=(sg*(sh_x+0.09),sh_y-0.24,-0.10); wr=(sg*0.14,sh_y-0.38,-0.27)
        elif pose=="carry":
            el=(sg*(sh_x+0.10),sh_y-0.22,-0.08); wr=(sg*(sh_x+0.02),sh_y-0.32,-0.25)
        elif pose=="wave":
            el=(sg*(sh_x+0.13),sh_y+0.10,-0.04); wr=(sg*(sh_x+0.06),sh_y+0.38,-0.10)
        else:
            el=(sg*(sh_x+0.075),sh_y-drop*0.52,-fwd*0.45); wr=(sg*(sh_x+0.085),sh_y-drop,-fwd)
        p[f"arm_upper_{s}"]=tube(sh,el,r*1.35,r*1.02,sleeve,10)
        p[f"shoulder_{s}"]=ball(sh[0],sh[1],0,r*1.45,sleeve,sy=0.95,n=12)
        if puff: p[f"puff_{s}"]=ball(sh[0],sh[1]-0.02,0,puff,sleeve,sy=1.05,n=12)
        p[f"arm_lower_{s}"]=tube(el,wr,r*0.92,r*0.66,skin,10)
        p[f"cuff_{s}"]=ball(el[0]+(wr[0]-el[0])*0.18,el[1]+(wr[1]-el[1])*0.18,el[2]+(wr[2]-el[2])*0.18,r*0.98,sleeve,n=10)
        p[f"hand_{s}"]=ball(wr[0],wr[1]-0.03,wr[2],0.043,skin,sy=1.25,n=10)
    return p
def folds(y0,y1,r0,r1,col,n=7,span=1.9):
    """Vertical cloth fold ridges on front arc."""
    tr=[]
    for i in range(n):
        a=-math.pi/2-span/2+span*(i/(n-1) if n>1 else 0.5)
        tr+=tube((r0*math.cos(a),y0,r0*0.88*math.sin(a)),(r1*math.cos(a),y1,r1*0.88*math.sin(a)),0.010,0.007,col,7)
    return tr
def buttons(ys,z,col,r=0.016):
    tr=[]
    for y in ys: tr+=ball(0,y,z,r,col,sz=0.55,n=9)
    return tr
def head(skin=SKIN,cy=1.58,r=0.115,eye=C("#33241A"),eye_r=0.011):
    p={"head":ball(0,cy,0,r,skin,sy=1.14,sz=0.94,n=14),
       "neck":tube((0,cy-r-0.05,0),(0,cy-r+0.03,0),0.04,0.038,skin,10)}
    for s,sg in (("L",-1),("R",1)):
        p[f"eye_{s}"]=ball(sg*r*0.38,cy+0.012,-r*0.90,eye_r,eye,n=9)
        p[f"brow_{s}"]=tube((sg*r*0.20,cy+r*0.32,-r*0.88),(sg*r*0.54,cy+r*0.35,-r*0.82),0.005,0.004,C("#4A3423"),6)
        p[f"ear_{s}"]=ball(sg*r*0.98,cy,-0.005,0.026,skin,sy=1.25,sz=0.7,n=9)
        p[f"cheek_{s}"]=ball(sg*r*0.58,cy-r*0.28,-r*0.80,0.022,C("#D99A78"),sz=0.45,n=9)
    p["nose"]=ball(0,cy-r*0.12,-r*0.98,0.020,skin,sy=1.2,sz=0.8,n=9)
    p["mouth"]=ball(0,cy-r*0.48,-r*0.86,0.013,C("#9A5A4A"),sy=0.45,sz=0.5,n=8)
    p["jaw"]=ball(0,cy-r*0.72,-r*0.30,r*0.62,skin,sy=0.75,sz=0.85,n=12)
    return p

def elyra():
    p=legs(C("#4A3E66"),C("#3A2E52"),hip=0.82,spread=0.095,r=0.052)
    p.update(arms(C("#F0E9DA"),sh_x=0.185,sh_y=1.42,r=0.042,drop=0.55,fwd=0.12,puff=0.075))
    # purple petal skirt: two overlapping petal layers + under-cone
    p["skirt_under"]=lathe([(0.52,0.30,0.26),(0.72,0.235,0.20),(0.94,0.155,0.135),(1.06,0.14,0.12)],C("#5B4390"),16)
    petals=[]; petals2=[]
    for i in range(10):
        a=2*math.pi*i/10-0.31
        petals+=petal(0.135*math.cos(a),1.04,0.12*math.sin(a),a,0.52,0.085,C("#7A5BA8") if i%2 else C("#8A6BC0"))
    for i in range(8):
        a=2*math.pi*i/8
        petals2+=petal(0.12*math.cos(a),1.10,0.105*math.sin(a),a,0.36,0.072,C("#9B7FD0") if i%2 else C("#6B4E9E"))
    p["skirt_petals"]=petals; p["skirt_petals_upper"]=petals2
    # tapered bodice (lathe, narrow waist)
    p["torso"]=lathe([(1.02,0.145,0.12),(1.16,0.125,0.105),(1.32,0.165,0.13),(1.44,0.185,0.135),(1.48,0.10,0.09)],C("#6B4E9E"),16)
    p["bodice_panel"]=lathe([(1.06,0.152,0.127),(1.20,0.132,0.112),(1.36,0.172,0.137)],C("#EFE7F4"),16,arc=(-math.pi/2-0.62,-math.pi/2+0.62))
    p["sash"]=lathe([(1.03,0.155,0.13),(1.10,0.148,0.124)],C("#D9A83C"),16)
    p["collar"]=lathe([(1.44,0.13,0.11),(1.50,0.085,0.075)],C("#F0E9DA"),12)
    p["crystal_chest"]=ball(0,1.34,-0.135,0.034,C("#7FD4C4"),sy=1.35,n=9)
    p["brooch_gold"]=torus(0,1.34,-0.145,0.042,0.010,C("#D9A83C"),tilt=1.45,n=14,m=6)
    p.update(head(cy=1.60,r=0.112,eye=C("#6B4E9E"),eye_r=0.014))
    # white bob: shell covering back+sides to chin, fringe arc on top front
    p["hair_bob"]=lathe([(1.46,0.145,0.135),(1.56,0.152,0.142),(1.68,0.138,0.13),(1.76,0.085,0.08),(1.79,0.02,0.02)],C("#FBF7EC"),16,cz=0.018,arc=(-math.pi/2+0.78,3*math.pi/2-0.78))
    p["hair_fringe"]=lathe([(1.665,0.128,0.12),(1.73,0.115,0.108),(1.785,0.05,0.048)],C("#FBF7EC"),12,cz=0.008,arc=(-math.pi/2-0.74,-math.pi/2+0.74))
    for s,sg in (("L",-1),("R",1)):
        p[f"hair_lock_{s}"]=tube((sg*0.128,1.62,-0.045),(sg*0.135,1.44,-0.05),0.040,0.026,C("#F6EFE0"),10,flat=0.7)
    # SOLID gold halo torus, thick tube, tilted so ring reads at 480
    p["halo"]=torus(0,1.88,0.01,0.165,0.027,C("#F0BE3E"),tilt=0.62,n=26,m=9)
    p["halo_gem"]=ball(0,1.88-0.165*math.sin(0.62),0.01-0.165*math.cos(0.62),0.030,C("#7FD4C4"),n=9)
    # crystal blade, larger shard
    hx,hy,hz=0.27,0.85,-0.12
    p["crystal_blade"]=tube((hx,hy,hz),(hx+0.05,hy-0.34,hz-0.10),0.045,0.030,C("#8FD8C8"),7,flat=0.45)+tube((hx+0.05,hy-0.34,hz-0.10),(hx+0.09,hy-0.62,hz-0.17),0.030,0.003,C("#A8E4D4"),7,flat=0.45)
    p["blade_grip"]=tube((hx-0.01,hy+0.10,hz+0.02),(hx,hy,hz),0.022,0.024,C("#D9A83C"),10)
    return p,1.99
def innkeeper():
    p=legs(C("#6B5138"),C("#4A3423"),spread=0.13,r=0.07)
    p.update(arms(C("#A85F3D"),sh_x=0.26,sh_y=1.38,r=0.058,drop=0.5,puff=0.08,poseL="hold",poseR="hip"))
    p["torso"]=lathe([(0.78,0.27,0.22),(0.98,0.30,0.25),(1.20,0.27,0.22),(1.42,0.25,0.20),(1.48,0.13,0.11)],C("#A85F3D"),16)
    p["apron"]=lathe([(0.66,0.26,0.225),(0.92,0.315,0.27),(1.18,0.285,0.24),(1.34,0.24,0.20)],C("#EADFC4"),16,arc=(-math.pi/2-0.74,-math.pi/2+0.74))
    p["belt"]=lathe([(1.00,0.315,0.265),(1.07,0.312,0.262)],C("#4F2913"),16)
    p.update(head(cy=1.57,r=0.12))
    p["hair"]=lathe([(1.56,0.135,0.128),(1.68,0.13,0.123),(1.76,0.07,0.066)],C("#5B3A26"),16,cz=0.02,arc=(-math.pi/2+0.7,3*math.pi/2-0.7))
    p["bun"]=ball(0,1.72,0.11,0.065,C("#5B3A26"),n=10)
    p["hair_cap"]=lathe([(1.665,0.122,0.116),(1.74,0.10,0.095),(1.775,0.04,0.038)],C("#5B3A26"),16,cz=0.012)
    p["apron_folds"]=folds(0.70,1.28,0.265,0.255,C("#CDBA90"),6,span=1.3)
    p["apron_pocket"]=ball(0.10,0.92,-0.255,0.055,C("#D8C8A4"),sy=1.1,sz=0.35,n=10)
    p["collar"]=lathe([(1.42,0.16,0.14),(1.50,0.10,0.09)],C("#EADFC4"),16)
    p["braid"]=tube((0.10,1.66,0.10),(0.17,1.28,0.13),0.035,0.022,C("#5B3A26"),9)
    p["tray"]=lathe([(1.015,0.17,0.17),(1.045,0.175,0.175)],C("#8A653E"),16,cx=-0.14,cz=-0.27)
    p["mug"]=lathe([(1.045,0.042,0.042),(1.145,0.048,0.048)],C("#9A9D88"),12,cx=-0.20,cz=-0.29)
    p["bread"]=ball(-0.07,1.075,-0.25,0.055,C("#D9A85E"),sy=0.65,sz=0.8,n=12)
    p["buttons"]=buttons([1.30,1.20],-0.225,C("#4F2913"))
    return p,1.78
def smith():
    p=legs(C("#4A4038"),C("#33261B"),spread=0.14,r=0.075)
    p.update(arms(SKIN2,skin=SKIN2,sh_x=0.30,sh_y=1.42,r=0.068,drop=0.54,poseL="hip",poseR="raise"))
    p["torso"]=lathe([(0.84,0.26,0.21),(1.06,0.28,0.22),(1.30,0.33,0.24),(1.46,0.31,0.22),(1.50,0.14,0.12)],C("#7A6A55"),16)
    p["apron"]=lathe([(0.62,0.25,0.21),(0.95,0.30,0.25),(1.30,0.345,0.265)],C("#6E4E38"),16,arc=(-math.pi/2-0.70,-math.pi/2+0.70))
    p.update(head(skin=SKIN2,cy=1.60,r=0.12))
    p["beard"]=lathe([(1.30,0.02,0.02),(1.42,0.085,0.07),(1.54,0.105,0.09)],C("#4A3626"),14,cz=-0.045,arc=(-math.pi/2-1.05,-math.pi/2+1.05))
    p["headband"]=lathe([(1.66,0.128,0.122),(1.71,0.12,0.115)],C("#8C4A32"),16)
    p["apron_folds"]=folds(0.66,1.24,0.255,0.335,C("#5E4230"),6,span=1.25)
    p["apron_strap"]=tube((-0.10,1.30,-0.24),(-0.16,1.48,-0.10),0.022,0.022,C("#4A3423"),8)+tube((0.10,1.30,-0.24),(0.16,1.48,-0.10),0.022,0.022,C("#4A3423"),8)
    p["hair_sides"]=lathe([(1.52,0.132,0.126),(1.66,0.13,0.124)],C("#4A3626"),16,cz=0.02,arc=(-math.pi/2+0.85,3*math.pi/2-0.85))
    p["hammer"]=tube((0.40,1.74,-0.09),(0.52,2.02,-0.13),0.022,0.02,C("#6B4A2E"),9)+tube((0.43,2.03,-0.13),(0.62,2.03,-0.13),0.058,0.058,C("#8A897C"),10)
    return p,2.09
def elder():
    p=legs(C("#5B4A3A"),C("#4A3423"),spread=0.10,r=0.055)
    p.update(arms(C("#5E6B5A"),sh_x=0.22,sh_y=1.36,r=0.05,drop=0.5,fwd=0.13,poseL="hold",poseR="carry"))
    p["robe"]=lathe([(0.05,0.35,0.30),(0.45,0.27,0.235),(0.85,0.215,0.185),(1.15,0.20,0.17),(1.40,0.225,0.185),(1.46,0.12,0.10)],C("#5E6B5A"),16)
    p["sash"]=lathe([(1.04,0.215,0.185),(1.11,0.21,0.18)],C("#B08D4E"),16)
    p.update(head(cy=1.56,r=0.11))
    p["beard"]=lathe([(1.08,0.015,0.015),(1.28,0.07,0.055),(1.48,0.10,0.085)],C("#E2DCCB"),14,cz=-0.04,arc=(-math.pi/2-1.0,-math.pi/2+1.0))
    p["hood"]=lathe([(1.50,0.15,0.14),(1.64,0.145,0.136),(1.74,0.09,0.085),(1.78,0.02,0.02)],C("#4E5C48"),16,cz=0.025,arc=(-math.pi/2+0.72,3*math.pi/2-0.72))
    p["robe_folds"]=folds(0.10,1.30,0.345,0.205,C("#55664F"),8,span=2.2)
    p["robe_trim"]=lathe([(0.05,0.355,0.305),(0.10,0.342,0.295)],C("#8A7340"),16)
    p["book"]=ball(-0.14,0.99,-0.29,0.085,C("#7A4A3A"),sy=1.25,sz=0.42,n=12)
    p["book_pages"]=ball(-0.14,0.99,-0.325,0.072,C("#EADFC4"),sy=1.15,sz=0.30,n=12)
    p["staff"]=tube((0.24,0.02,-0.25),(0.24,1.58,-0.25),0.02,0.016,C("#5C4030"),9)+ball(0.24,1.65,-0.25,0.052,C("#7FD4C4"),sy=1.35,n=12)+torus(0.24,1.65,-0.25,0.075,0.011,C("#B08D4E"),tilt=0.5,n=18,m=7)
    return p,1.78
def farmer():
    p=legs(C("#5F6B7A"),C("#4A3423"),spread=0.125,r=0.068)
    p.update(arms(C("#D8C491"),sh_x=0.25,sh_y=1.40,r=0.055,drop=0.52,poseR="carry"))
    p["torso"]=lathe([(0.84,0.225,0.185),(1.08,0.24,0.195),(1.32,0.255,0.20),(1.46,0.23,0.18),(1.50,0.12,0.10)],C("#7A8A5A"),16)
    p["overalls"]=lathe([(0.84,0.235,0.195),(1.10,0.25,0.205),(1.30,0.26,0.21)],C("#5F6B7A"),16,arc=(-math.pi/2-0.8,-math.pi/2+0.8))
    p.update(head(cy=1.58,r=0.115))
    p["hat_brim"]=lathe([(1.665,0.255,0.255),(1.69,0.25,0.25)],C("#D9B968"),16)
    p["hat_top"]=lathe([(1.68,0.135,0.135),(1.78,0.115,0.115),(1.80,0.06,0.06)],C("#C9A95C"),16)
    p["overall_folds"]=folds(0.88,1.26,0.24,0.26,C("#556475"),5,span=1.3)
    p["scarf"]=lathe([(1.42,0.15,0.13),(1.50,0.11,0.10)],C("#A85F3D"),16)
    p["hoe"]=tube((-0.34,0.02,-0.12),(-0.32,1.28,-0.08),0.019,0.016,C("#6B4A2E"),9)+tube((-0.41,0.06,-0.16),(-0.27,0.06,-0.16),0.045,0.04,C("#8A897C"),8,flat=0.4)
    p["veg_basket"]=lathe([(0.78,0.13,0.13),(0.99,0.17,0.17)],C("#9A7A4E"),14,cx=0.27,cz=-0.25)
    p["veg"]=ball(0.19,1.04,-0.27,0.06,C("#7A8A3A"),n=10)+ball(0.31,1.06,-0.22,0.055,C("#C07A3A"),n=10)+ball(0.27,1.03,-0.34,0.05,C("#8A9A4A"),n=10)
    return p,1.80
def fisher():
    p=legs(C("#4E5A5E"),C("#2E3436"),spread=0.125,r=0.068)
    p.update(arms(C("#C09A44"),sh_x=0.25,sh_y=1.40,r=0.056,drop=0.52,fwd=0.13,poseR="carry"))
    p["coat"]=lathe([(0.50,0.31,0.265),(0.85,0.26,0.22),(1.15,0.25,0.205),(1.42,0.24,0.19),(1.48,0.12,0.10)],C("#C09A44"),16)
    p["coat_trim"]=lathe([(0.50,0.318,0.272),(0.58,0.305,0.26)],C("#8A6E30"),16)
    p.update(head(cy=1.58,r=0.115))
    p["beard"]=lathe([(1.34,0.025,0.025),(1.46,0.095,0.08),(1.55,0.105,0.09)],C("#6B5A48"),14,cz=-0.04,arc=(-math.pi/2-1.0,-math.pi/2+1.0))
    p["hat"]=lathe([(1.64,0.21,0.23),(1.70,0.16,0.175),(1.80,0.10,0.11),(1.82,0.04,0.045)],C("#A07C34"),16,cz=0.02)
    p["coat_folds"]=folds(0.56,1.34,0.30,0.245,C("#AE8A3C"),7,span=2.0)
    p["buttons"]=buttons([1.32,1.20,1.08,0.96],-0.215,C("#4F2913"))
    p["rod"]=tube((0.27,1.06,-0.25),(0.72,1.92,-0.48),0.014,0.006,C("#5C4030"),8)+tube((0.72,1.92,-0.48),(0.74,1.55,-0.50),0.003,0.003,C("#EADFC4"),6)+ball(0.74,1.53,-0.50,0.018,C("#C07A3A"),n=8)
    p["basket"]=lathe([(0.54,0.13,0.13),(0.78,0.165,0.165)],C("#9A7A4E"),14,cx=-0.37,cz=-0.05)
    p["fish"]=ball(-0.37,0.80,-0.05,0.06,C("#9AB0B4"),sy=0.55,sz=1.5,n=10)
    return p,1.82
def guard():
    p=legs(C("#4A4E5A"),C("#33302C"),spread=0.13,r=0.07)
    p.update(arms(C("#7A7E8A"),sh_x=0.27,sh_y=1.42,r=0.06,drop=0.52))
    p["torso"]=lathe([(0.86,0.24,0.20),(1.08,0.26,0.21),(1.32,0.30,0.23),(1.46,0.28,0.21),(1.50,0.13,0.11)],C("#7A7E8A"),16)
    p["tabard"]=lathe([(0.68,0.23,0.20),(1.00,0.27,0.225),(1.34,0.31,0.245)],C("#8C4A4A"),16,arc=(-math.pi/2-0.72,-math.pi/2+0.72))
    p["belt"]=lathe([(1.02,0.272,0.222),(1.09,0.27,0.22)],C("#4F2913"),16)
    p.update(head(cy=1.59,r=0.115))
    p["helmet"]=lathe([(1.60,0.14,0.135),(1.70,0.135,0.13),(1.78,0.08,0.077),(1.80,0.02,0.02)],C("#9A9DA6"),16,arc=(-math.pi/2+0.55,3*math.pi/2-0.55))
    p["plume"]=lathe([(1.74,0.035,0.17),(1.86,0.03,0.15),(1.88,0.012,0.08)],C("#8C4A4A"),9,cz=0.02)
    p["spear"]=tube((0.355,0.02,-0.08),(0.355,1.95,-0.08),0.017,0.015,C("#6B4A2E"),10)+tube((0.355,1.95,-0.08),(0.355,2.17,-0.08),0.032,0.002,C("#B8BBC2"),7,flat=0.5)
    p["tabard_folds"]=folds(0.72,1.28,0.235,0.30,C("#7E4646"),5,span=1.2)
    p["crest"]=ball(0,1.22,-0.255,0.045,C("#D9A83C"),sy=1.3,sz=0.4,n=10)
    p["cape"]=lathe([(0.45,0.30,0.26),(0.95,0.27,0.23),(1.42,0.26,0.22)],C("#6B3E3E"),16,cz=0.04,arc=(math.pi/2-0.95,math.pi/2+0.95))
    p["chin_strap"]=tube((-0.11,1.62,-0.05),(0,1.44,-0.10),0.012,0.012,C("#4F2913"),7)+tube((0.11,1.62,-0.05),(0,1.44,-0.10),0.012,0.012,C("#4F2913"),7)
    p["shield"]=lathe([(0.58,0.21,0.21),(0.92,0.24,0.24),(1.26,0.20,0.20)],C("#8A653E"),16,cx=-0.36,cz=-0.02,arc=(-math.pi/2-0.9,-math.pi/2+0.9))
    p["shield_rim"]=lathe([(0.58,0.22,0.22),(0.66,0.235,0.235)],C("#9A9DA6"),16,cx=-0.36,cz=-0.02,arc=(-math.pi/2-0.9,-math.pi/2+0.9))
    p["shield_boss"]=ball(-0.36,0.93,-0.27,0.058,C("#9A9DA6"),sz=0.6,n=12)
    return p,2.17

CHARS=[("elyra",elyra),("innkeeper",innkeeper),("smith",smith),("elder",elder),("farmer",farmer),("fisher",fisher),("guard",guard)]
built={name:fn() for name,fn in CHARS}

def write_glb(path,name,parts):
    nodes=[]; meshes=[]; accessors=[]; bviews=[]; buf=bytearray()
    def add_view(data,target=34962):
        while len(buf)%4: buf.append(0)
        off=len(buf); buf.extend(data)
        bviews.append({"buffer":0,"byteOffset":off,"byteLength":len(data),"target":target}); return len(bviews)-1
    def add_mesh(pname,tris,extras=None):
        pos=[];col=[];idx=[]
        for vs,c in tris:
            bi=len(pos)//3
            for v in vs: pos+=list(v); col+=list(c)
            idx+=[bi,bi+1,bi+2]
        pv=add_view(struct.pack("<%df"%len(pos),*pos)); cv=add_view(struct.pack("<%df"%len(col),*col))
        iv=add_view(struct.pack("<%dI"%len(idx),*idx),34963)
        accessors.append({"bufferView":pv,"componentType":5126,"count":len(pos)//3,"type":"VEC3","min":[min(pos[0::3]),min(pos[1::3]),min(pos[2::3])],"max":[max(pos[0::3]),max(pos[1::3]),max(pos[2::3])]})
        accessors.append({"bufferView":cv,"componentType":5126,"count":len(col)//3,"type":"VEC3"})
        accessors.append({"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"})
        meshes.append({"name":pname,"primitives":[{"attributes":{"POSITION":len(accessors)-3,"COLOR_0":len(accessors)-2},"indices":len(accessors)-1,"material":0}]})
        node={"name":pname,"mesh":len(meshes)-1}
        if extras: node["extras"]=extras
        nodes.append(node); return len(nodes)-1
    root=[add_mesh(pn,tr) for pn,tr in parts.items()]
    for an,xyz in [("anchor_hand_R",[0.28,0.87,-0.10]),("anchor_hand_L",[-0.28,0.87,-0.10]),("anchor_head",[0,1.60,0]),("anchor_weapon",[0.28,0.87,-0.10])]:
        nodes.append({"name":an,"translation":xyz}); root.append(len(nodes)-1)
    root.append(add_mesh("COL_capsule",lathe([(0,0.26,0.26),(1.62,0.24,0.24)],C("#FF00FF"),14),{"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_cast3.py manual/python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
      "nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],
      "materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.95},"doubleSided":True}],
      "extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)

stats={}
for name,(parts,h) in built.items():
    write_glb(os.path.join(OUT,name+".glb"),name,parts)
    tris=sum(len(t) for t in parts.values())
    stats[name]={"height_m":h,"parts":len(parts),"tris":tris,"part_names":list(parts)}
    print(name,h,tris)

def render(placements,path,night=False,scene=False):
    W,H=480,270; gy=240
    img=Image.new("RGB",(W,H),tuple(int(v*255) for v in (C("#263650") if night else C("#C3CFB8"))))
    d=ImageDraw.Draw(img)
    d.polygon([(0,gy),(W,gy-24),(W,H),(0,H)],fill=tuple(int(v*255) for v in (C("#35422E") if night else C("#7C7E24"))))
    # ground variation patches
    import random; random.seed(7)
    for _ in range(90):
        x=random.uniform(0,W); y=random.uniform(gy-18,H-2); r=random.uniform(3,11)
        gc=C("#46543A") if night else (C("#8A8C30") if random.random()<0.5 else C("#6B6E1E"))
        d.ellipse([x-r,y-r*0.3,x+r,y+r*0.3],fill=tuple(int(v*255) for v in gc))
    if scene:
        for hx,hs,hc in [(16,1.0,"#97755A"),(372,1.12,"#86684E")]:
            base=gy-6
            d.rectangle([hx,base-72*hs,hx+84*hs,base],fill=tuple(int(v*255) for v in C(hc if not night else "#5E4A3A")))
            d.polygon([(hx-8,base-72*hs),(hx+42*hs,base-114*hs),(hx+92*hs,base-72*hs)],fill=tuple(int(v*255) for v in C("#65584C" if not night else "#443C36")))
            for i in range(4):
                yy=base-(80+i*9)*hs; d.line([(hx+6+i*8,yy),(hx+78*hs-i*8,yy)],fill=tuple(int(v*255) for v in C("#4F463E")),width=2)
            d.rectangle([hx+33*hs,base-40*hs,hx+53*hs,base],fill=tuple(int(v*255) for v in C("#4F2913")))
            wc="#F0BE62" if night else "#E8DDBE"
            d.rectangle([hx+11*hs,base-58*hs,hx+25*hs,base-44*hs],fill=tuple(int(v*255) for v in C(wc)))
            d.rectangle([hx+59*hs,base-58*hs,hx+73*hs,base-44*hs],fill=tuple(int(v*255) for v in C(wc)))
        d.polygon([(185,H),(225,gy-14),(285,gy-14),(345,H)],fill=tuple(int(v*255) for v in (C("#5A5348") if night else C("#9A9584"))))
        for tx,ts in [(132,1.0),(330,0.9),(462,1.05)]:
            d.rectangle([tx-3,gy-40*ts,tx+3,gy],fill=tuple(int(v*255) for v in C("#5C4030")))
            for (dx,dy,rr) in [(0,-78,34),(-24,-58,24),(24,-58,24),(0,-48,27)]:
                d.ellipse([tx+(dx-rr)*ts,gy+(dy-rr*0.82)*ts,tx+(dx+rr)*ts,gy+(dy+rr*0.82)*ts],fill=tuple(int(v*255) for v in C("#4E6136" if not night else "#31402A")))
        for bx in [52,108,300,404,448]:
            d.ellipse([bx-18,gy-16,bx+18,gy+2],fill=tuple(int(v*255) for v in C("#55663A" if not night else "#36452E")))
        for fx in range(8,120,16):
            d.rectangle([fx,gy-18,fx+4,gy-2],fill=tuple(int(v*255) for v in C("#6B4A2E")))
        d.rectangle([8,gy-14,116,gy-11],fill=tuple(int(v*255) for v in C("#6B4A2E")))
        d.rectangle([356,gy-58,360,gy],fill=tuple(int(v*255) for v in C("#3A3230")))
        d.ellipse([348,gy-72,368,gy-52],fill=tuple(int(v*255) for v in C("#F0BE62" if night else "#E8DDBE")))
    yaw=math.radians(-22); polys=[]
    for name,ox,oz,scale in placements:
        parts,h=built[name]
        # contact shadow
        sx=240+(ox*math.cos(yaw)-oz*math.sin(yaw))*scale; sy=gy+(ox*math.sin(yaw)+oz*math.cos(yaw))*scale*0.32
        d.ellipse([sx-0.30*scale,sy-4,sx+0.30*scale,sy+5],fill=tuple(int(v*255) for v in (C("#2A3624") if night else C("#5E6018"))))
        for pname,tris in parts.items():
            for vs,c in tris:
                pts=[];depth=0
                for (x,y,z) in vs:
                    X=x+ox; Z=z+oz
                    rx=X*math.cos(yaw)-Z*math.sin(yaw); rz=X*math.sin(yaw)+Z*math.cos(yaw)
                    pts.append((240+rx*scale,gy-y*scale+rz*scale*0.32)); depth+=rz
                (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=vs
                ux,uy,uz=x2-x1,y2-y1,z2-z1; vx,vy,vz=x3-x1,y3-y1,z3-z1
                nx,ny,nz=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx; nl=math.sqrt(nx*nx+ny*ny+nz*nz) or 1
                li=0.72+0.28*max(0,(nx*0.4+ny*0.75-nz*0.5)/nl)
                if night: li*=0.58
                polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys: d.polygon(pts,fill=col)
    img.save(path); return img

names=[n for n,_ in CHARS]
lineup=[(n,-2.64+i*0.88,0,80) for i,n in enumerate(names)]
render(lineup,os.path.join(OUT,"lineup_480x270.png"))
scene=[("elyra",-0.10,0.35,90),("innkeeper",0.95,-0.45,80),("elder",-1.75,-0.50,78),("guard",2.80,-0.30,80),("farmer",-2.70,0.10,80),("fisher",1.90,0.10,82),("smith",-1.00,-1.10,74)]
render(scene,os.path.join(OUT,"scene_day_480x270.png"),scene=True)
render(scene,os.path.join(OUT,"scene_night_480x270.png"),night=True,scene=True)
Image.open(os.path.join(OUT,"lineup_480x270.png")).resize((960,540),Image.NEAREST).save(os.path.join(OUT,"preview_2x.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
print("done")
