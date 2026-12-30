#!/usr/bin/env python3
"""M2 elyraattack1: Elyra walk-cycle refine (Chapter1-serving).
6 walk keyframes: contact/down/pass x L/R, readable 480x270 Briarford street.
Locks: white bob, broken segmented gold halo, clear purple scarf wrap+tails,
purple petal skirt, black gloves gold trim, thigh boots, elegant adult,
light tapered face readable eyes. No rig/animation claim: separate pose GLBs.
Python-authored, vertex colours, flat shading, metres +Y base y=0 facing -Z.
Scaffold reused from m2_elyrakey2.py (own studio pack), disclosed. Candidate only."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2elyraattack1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def quad(a,b,c,d,col): return [([a,b,c],col),([a,c,d],col)]

def lathe(profile,col,n=16,cx=0.0,cz=0.0,arc=None):
    a0,a1=arc if arc else (0,2*math.pi); seg=n
    rings=[]
    for e in profile:
        y,rx,rz=e[0],e[1],e[2]; ox=e[3] if len(e)>3 else cx; oz=e[4] if len(e)>4 else cz
        rings.append([(ox+rx*math.cos(a0+(a1-a0)*i/seg),y,oz+rz*math.sin(a0+(a1-a0)*i/seg)) for i in range(seg+1 if arc else seg)])
    tr=[]
    for k in range(len(rings)-1):
        m=len(rings[k])
        for i in range(m-1 if arc else m):
            j=(i+1)%m; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],col)
    if not arc:
        for i in range(1,n-1):
            tr.append(([rings[-1][0],rings[-1][i+1],rings[-1][i]],col))
            tr.append(([rings[0][0],rings[0][i],rings[0][i+1]],col))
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

def petal(cx,cy,cz,ang,length,width,col,sway=0.0):
    tip=(cx+math.cos(ang)*length*0.62+sway,cy-length,cz+math.sin(ang)*length*0.55)
    mid=(cx+math.cos(ang)*length*0.30+sway*0.4,cy-length*0.45,cz+math.sin(ang)*length*0.27)
    return tube((cx,cy,cz),mid,width,width*0.82,col,10,flat=0.45)+tube(mid,tip,width*0.82,0.004,col,10,flat=0.4)

def halo_seg(cx,cy,cz,R=0.165,r=0.026,tilt=0.62,segs=9):
    """Segmented gold halo: arc segments with gaps, parked separate part."""
    tr=[]
    for s in range(segs):
        if s==0: continue  # BROKEN ring: missing segment gap
        a0=2*math.pi*s/segs+0.13; a1=2*math.pi*(s+1)/segs-0.13
        steps=4; prev=None
        for i in range(steps+1):
            a=a0+(a1-a0)*i/steps
            pt=(cx+R*math.cos(a),cy+R*math.sin(a)*math.sin(tilt),cz+R*math.sin(a)*math.cos(tilt))
            if prev: tr+=tube(prev,pt,r,r,C("#F0BE3E") if s%2==0 else C("#D9A83C"),8)
            prev=pt
    tr+=ball(cx,cy-R*math.sin(tilt),cz-R*math.cos(tilt),0.030,C("#7FD4C4"),n=9)
    return tr

SKIN=C("#F4CCA8")
# pose spec: dy crouch, leanx/leaxz top shift, head(dx,dy,dz), legs L/R (knee,ankle),
# arms L/R (elbow,wrist), skirt sway/flare, halo tilt, blade mode
POSES={
 "attack1_windup": dict(dy=-0.04, lx=0.03, lz=0.06, head=(0.01,0.0,0.02),
   legL=((-0.15,0.46,-0.24),(-0.15,0.15,-0.40)), legR=((0.15,0.42,0.20),(0.16,0.16,0.38)),
   armL=((-0.30,1.18,-0.24),(-0.30,0.98,-0.42)), armR=((0.34,1.52,0.22),(0.40,1.78,0.34)),
   sway=0.10, flare=1.10, tilt=0.72, blade="back"),
 "attack2_strike": dict(dy=-0.07, lx=-0.02, lz=-0.12, head=(0,-0.02,-0.04),
   legL=((-0.16,0.44,-0.30),(-0.16,0.15,-0.48)), legR=((0.15,0.40,0.24),(0.17,0.18,0.44)),
   armL=((-0.32,1.10,0.16),(-0.36,0.92,0.30)), armR=((0.26,1.30,-0.34),(0.20,1.22,-0.58)),
   sway=-0.12, flare=1.16, tilt=0.52, blade="strike"),
 "attack3_recover": dict(dy=-0.05, lx=0.0, lz=-0.06, head=(0,-0.01,-0.02),
   legL=((-0.14,0.45,-0.20),(-0.14,0.15,-0.34)), legR=((0.14,0.43,0.14),(0.15,0.15,0.30)),
   armL=((-0.28,1.14,-0.08),(-0.27,0.94,-0.16)), armR=((0.30,1.08,-0.20),(0.34,0.86,-0.34)),
   sway=-0.06, flare=1.06, tilt=0.60, blade="down"),
 "cast1_charge": dict(dy=-0.02, lx=0.0, lz=0.02, head=(0,0.03,0.0),
   legL=((-0.13,0.46,-0.10),(-0.14,0.15,-0.18)), legR=((0.14,0.45,0.10),(0.15,0.15,0.20)),
   armL=((-0.30,1.52,-0.12),(-0.22,1.80,-0.20)), armR=((0.30,1.52,-0.12),(0.22,1.80,-0.20)),
   sway=0.04, flare=1.12, tilt=0.66, blade="cast"),
 "cast2_release": dict(dy=-0.04, lx=0.0, lz=-0.08, head=(0,0.0,-0.03),
   legL=((-0.15,0.45,-0.22),(-0.15,0.15,-0.38)), legR=((0.15,0.43,0.16),(0.16,0.15,0.34)),
   armL=((-0.24,1.34,-0.32),(-0.16,1.38,-0.56)), armR=((0.24,1.34,-0.32),(0.16,1.38,-0.56)),
   sway=-0.08, flare=1.14, tilt=0.56, blade="cast_release"),
 "hurt1_recoil": dict(dy=-0.03, lx=0.04, lz=0.10, head=(0.02,0.02,0.05),
   legL=((-0.14,0.44,0.10),(-0.15,0.15,0.24)), legR=((0.15,0.46,-0.12),(0.15,0.16,-0.22)),
   armL=((-0.34,1.30,-0.10),(-0.42,1.48,-0.22)), armR=((0.32,1.16,0.14),(0.40,0.96,0.28)),
   sway=0.12, flare=1.08, tilt=0.78, blade="down"),
 "hurt2_stagger": dict(dy=-0.11, lx=-0.03, lz=0.05, head=(-0.02,-0.05,0.02),
   legL=((-0.16,0.38,-0.06),(-0.17,0.14,-0.10)), legR=((0.15,0.40,0.18),(0.17,0.15,0.36)),
   armL=((-0.30,1.02,-0.18),(-0.28,0.80,-0.30)), armR=((0.30,1.00,0.10),(0.36,0.78,0.20)),
   sway=0.08, flare=1.02, tilt=0.82, blade="drop"),
}
def elyra_pose(spec):
    dy,lx,lz=spec["dy"],spec["lx"],spec["lz"]; p={}
    # legs: tapered thigh/shin + boot (ankle y is boot top area; sole ~0.02, toe -Z)
    for s,sg in (("L",-1),("R",1)):
        knee,ank=spec[f"leg{s}"]; hip=(sg*0.095,0.84+dy,0.0)
        mid=tuple(hip[i]+(knee[i]-hip[i])*0.45 for i in range(3))
        p[f"leg_{s}"]=tube(hip,mid,0.068,0.060,C("#4A3E66"),10)
        p[f"thigh_boot_{s}"]=tube(mid,knee,0.062,0.052,C("#2E2738"),10)+tube(knee,ank,0.052,0.042,C("#2E2738"),10)
        p[f"thigh_boot_trim_{s}"]=tube(tuple(hip[i]+(knee[i]-hip[i])*0.42 for i in range(3)),tuple(hip[i]+(knee[i]-hip[i])*0.50 for i in range(3)),0.064,0.062,C("#D9A83C"),10)
        p[f"boot_{s}"]=ball(ank[0],max(ank[1]-0.10,0.041),ank[2]-0.045,0.055,C("#3A2E52"),sy=0.75,sz=1.9,n=10)+tube((ank[0],ank[1]+0.06,ank[2]),(ank[0],max(ank[1]-0.06,0.05),ank[2]),0.048,0.052,C("#3A2E52"),10)
        p[f"boot_trim_{s}"]=tube((ank[0],ank[1]+0.055,ank[2]),(ank[0],ank[1]+0.085,ank[2]),0.052,0.050,C("#D9A83C"),10)
    # arms: puff sleeve, tapered upper/lower, hand
    wrists={}
    for s,sg in (("L",-1),("R",1)):
        el,wr=spec[f"arm{s}"]; sh=(sg*0.185+lx,1.42+dy,lz); wrists[s]=wr
        p[f"arm_upper_{s}"]=tube(sh,el,0.057,0.043,C("#F0E9DA"),10)
        p[f"puff_{s}"]=ball(sh[0],sh[1]-0.02,sh[2],0.075,C("#F0E9DA"),sy=1.05,n=12)
        p[f"arm_lower_{s}"]=tube(el,wr,0.039,0.028,C("#2A2430"),10)  # black glove
        p[f"cuff_{s}"]=ball(el[0]+(wr[0]-el[0])*0.18,el[1]+(wr[1]-el[1])*0.18,el[2]+(wr[2]-el[2])*0.18,0.043,C("#D9A83C"),n=10)  # gold glove trim
        p[f"hand_{s}"]=ball(wr[0],wr[1]-0.03,wr[2],0.043,C("#2A2430"),sy=1.25,n=10)
    # petal skirt, two layers, sway/flare per pose
    fl=spec["flare"]; sw=spec["sway"]
    p["skirt_under"]=lathe([(0.60+dy,0.30*fl,0.26*fl,sw*0.5,0),(0.72+dy,0.235,0.20,sw*0.25,0),(0.94+dy,0.155,0.135,0,0),(1.06+dy,0.14,0.12,0,0)],C("#5B4390"),16)
    petals=[]; petals2=[]
    for i in range(10):
        a=2*math.pi*i/10-0.31
        petals+=petal(0.135*math.cos(a),1.04+dy,0.12*math.sin(a),a,0.44*fl,0.085,C("#7A5BA8") if i%2 else C("#8A6BC0"),sway=sw)
    for i in range(8):
        a=2*math.pi*i/8
        petals2+=petal(0.12*math.cos(a),1.10+dy,0.105*math.sin(a),a,0.36*fl,0.072,C("#9B7FD0") if i%2 else C("#6B4E9E"),sway=sw*0.6)
    p["skirt_petals"]=petals; p["skirt_petals_upper"]=petals2
    # torso with lean (profile centres shift up the body)
    def prof(rows): return [(y+dy,rx,rz,lx*(y-1.0)/0.48,lz*(y-1.0)/0.48) for (y,rx,rz) in rows]
    p["torso"]=lathe(prof([(1.02,0.145,0.12),(1.16,0.125,0.105),(1.32,0.165,0.13),(1.44,0.185,0.135),(1.48,0.10,0.09)]),C("#6B4E9E"),16)
    p["bodice_panel"]=lathe(prof([(1.06,0.152,0.127),(1.20,0.132,0.112),(1.36,0.172,0.137)]),C("#EFE7F4"),16,arc=(-math.pi/2-0.62,-math.pi/2+0.62))
    p["sash"]=lathe(prof([(1.03,0.155,0.13),(1.10,0.148,0.124)]),C("#D9A83C"),16)
    p["collar"]=lathe(prof([(1.44,0.13,0.11),(1.50,0.085,0.075)]),C("#F0E9DA"),12)
    p["crystal_chest"]=ball(lx*0.7,1.34+dy,-0.135+lz*0.7,0.034,C("#7FD4C4"),sy=1.35,n=9)
    # head + white bob
    hx,hy,hz=spec["head"]; cx,cy,cz=lx+hx,1.61+dy+hy,lz+hz; r=0.124
    p["head"]=ball(cx,cy,cz,r,SKIN,sy=1.14,sz=0.94,n=14)
    p["neck"]=tube((lx,1.47+dy,lz),(cx,cy-r+0.03,cz),0.04,0.038,SKIN,10)
    p["jaw"]=ball(cx,cy-r*0.72,cz-0.30*r,r*0.62,SKIN,sy=0.75,sz=0.85,n=12)
    for s,sg in (("L",-1),("R",1)):
        p[f"eye_white_{s}"]=ball(cx+sg*r*0.37,cy+0.015,cz-r*0.92,0.023,C("#FFF8EE"),sy=1.35,sz=0.45,n=10)
        p[f"eye_{s}"]=ball(cx+sg*r*0.37,cy+0.012,cz-r*0.99,0.015,C("#2E1A4E"),sy=1.45,sz=0.4,n=10)
        p[f"eye_glint_{s}"]=ball(cx+sg*r*0.37-0.006,cy+0.032,cz-r*1.02,0.006,C("#FFFFFF"),sz=0.4,n=8)
        p[f"brow_{s}"]=tube((cx+sg*r*0.16,cy+r*0.34,cz-r*0.94),(cx+sg*r*0.56,cy+r*0.40,cz-r*0.82),0.008,0.006,C("#4A3428"),8)
        p[f"cheek_{s}"]=ball(cx+sg*r*0.60,cy-r*0.30,cz-r*0.78,0.026,C("#E8A88A"),sz=0.4,n=9)
        p[f"hair_lock_{s}"]=tube((cx+sg*0.140,cy+0.03,cz+0.01),(cx+sg*0.145,cy-0.18,cz-0.01),0.038,0.024,C("#F6EFE0"),10,flat=0.7)
    p["nose"]=ball(cx,cy-r*0.18,cz-r*1.0,0.011,C("#E8B48C"),sy=1.3,sz=0.6,n=8)
    p["mouth"]=ball(cx,cy-r*0.52,cz-r*0.90,0.017,C("#A8544E"),sy=0.5,sz=0.45,n=9)
    p["hair_bob"]=lathe([(cy-0.14,0.145,0.135),(cy-0.04,0.152,0.142),(cy+0.08,0.138,0.13),(cy+0.16,0.085,0.08),(cy+0.19,0.02,0.02)],C("#FBF7EC"),16,cx=cx,cz=cz+0.018,arc=(-math.pi/2+0.78,3*math.pi/2-0.78))
    p["hair_fringe"]=lathe([(cy+0.095,0.132,0.124),(cy+0.15,0.118,0.112),(cy+0.20,0.05,0.048)],C("#FBF7EC"),12,cx=cx,cz=cz+0.008,arc=(-math.pi/2-0.62,-math.pi/2+0.62))
    # purple scarf: wrap + flowing tails (parked separate parts)
    p["scarf_wrap"]=lathe(prof([(1.36,0.20,0.175),(1.45,0.185,0.16),(1.52,0.14,0.12)]),C("#7C4DCC"),14)
    p["scarf_wrap_band"]=lathe(prof([(1.40,0.205,0.18),(1.46,0.195,0.17)]),C("#9B6FE0"),14)
    p["scarf_tail_front"]=tube((lx-0.08,1.44+dy,-0.15+lz),(lx-0.14+sw*0.7,1.04+dy,-0.23+lz),0.085,0.062,C("#8B5CE6"),9,flat=0.42)+tube((lx-0.14+sw*0.7,1.04+dy,-0.23+lz),(lx-0.17+sw,0.80+dy,-0.20+lz),0.062,0.008,C("#7C4DCC"),9,flat=0.4)
    p["scarf_tail_front2"]=tube((lx+0.09,1.43+dy,-0.14+lz),(lx+0.13+sw*0.5,1.10+dy,-0.21+lz),0.068,0.048,C("#6B3FB8"),9,flat=0.42)+tube((lx+0.13+sw*0.5,1.10+dy,-0.21+lz),(lx+0.15+sw,0.90+dy,-0.18+lz),0.048,0.008,C("#8B5CE6"),9,flat=0.4)
    p["scarf_trim"]=tube((lx-0.20+sw*0.7,1.06+dy,-0.24+lz),(lx-0.17+sw,0.82+dy,-0.21+lz),0.014,0.008,C("#F0BE3E"),8)+tube((lx+0.17+sw*0.5,1.12+dy,-0.22+lz),(lx+0.15+sw,0.92+dy,-0.19+lz),0.012,0.007,C("#F0BE3E"),8)
    p["scarf_tail_back"]=tube((lx+0.08,1.45+dy,0.13+lz),(lx+0.18+sw,0.98+dy,0.24+lz),0.078,0.052,C("#6B3FB8"),9,flat=0.42)+tube((lx+0.18+sw,0.98+dy,0.24+lz),(lx+0.22+sw*1.3,0.76+dy,0.26+lz),0.052,0.008,C("#7C4DCC"),9,flat=0.4)
    p["scarf_gem"]=ball(lx,1.43+dy,-0.185+lz,0.036,C("#7FD4C4"),sy=1.3,n=9)
    # segmented halo, parked separate
    p["halo_segmented"]=halo_seg(cx,cy+0.28,cz+0.01,tilt=spec["tilt"])
    # crystal blade / shard per mode (parked separate part)
    wr=wrists["R"]; mode=spec["blade"]
    if mode=="down":
        p["crystal_blade"]=tube(wr,(wr[0]+0.05,wr[1]-0.34,wr[2]-0.10),0.045,0.030,C("#8FD8C8"),7,flat=0.45)+tube((wr[0]+0.05,wr[1]-0.34,wr[2]-0.10),(wr[0]+0.09,wr[1]-0.62,wr[2]-0.17),0.030,0.003,C("#A8E4D4"),7,flat=0.45)
        p["blade_grip"]=tube((wr[0]-0.01,wr[1]+0.10,wr[2]+0.02),wr,0.022,0.024,C("#D9A83C"),10)
    elif mode=="back":
        p["crystal_blade"]=tube(wr,(wr[0]+0.10,wr[1]+0.38,wr[2]+0.16),0.045,0.028,C("#8FD8C8"),7,flat=0.45)+tube((wr[0]+0.10,wr[1]+0.38,wr[2]+0.16),(wr[0]+0.16,wr[1]+0.66,wr[2]+0.26),0.028,0.003,C("#A8E4D4"),7,flat=0.45)
        p["blade_grip"]=tube((wr[0]-0.02,wr[1]-0.08,wr[2]-0.03),wr,0.022,0.024,C("#D9A83C"),10)
        p["shard_charge"]=ball(wr[0]+0.05,wr[1]+0.20,wr[2]+0.08,0.05,C("#7FD4C4"),sy=1.4,n=9)
    elif mode=="strike":
        tip=(wr[0]-0.02,wr[1]-0.04,wr[2]-0.78)
        p["crystal_blade"]=tube(wr,(wr[0]-0.01,wr[1]-0.02,wr[2]-0.42),0.048,0.032,C("#8FD8C8"),7,flat=0.45)+tube((wr[0]-0.01,wr[1]-0.02,wr[2]-0.42),tip,0.032,0.003,C("#A8E4D4"),7,flat=0.45)
        p["blade_grip"]=tube((wr[0]+0.01,wr[1]+0.03,wr[2]+0.12),wr,0.022,0.024,C("#D9A83C"),10)
        trail=[]
        for i in range(5):
            t=i/4; trail+=ball(wr[0]+0.16-0.30*t,wr[1]+0.34-0.30*t,wr[2]+0.10-0.55*t,0.035-0.016*t,C("#7FD4C4"),sy=1.5,n=8)
        p["shard_trail"]=trail
    elif mode=="drop":
        p["crystal_blade"]=tube((0.42,0.30,-0.34),(0.50,0.06,-0.52),0.042,0.004,C("#8FD8C8"),7,flat=0.45)
        p["blade_grip"]=tube((0.40,0.40,-0.30),(0.42,0.30,-0.34),0.022,0.024,C("#D9A83C"),10)
    elif mode=="cast":
        orb=[]; 
        for i in range(6):
            a=2*math.pi*i/6; orb+=ball(0.20*math.cos(a),2.02+dy+0.05*math.sin(a*2),-0.16+0.14*math.sin(a),0.038,C("#7FD4C4") if i%2 else C("#9B7FD0"),sy=1.5,n=8)
        orb+=ball(0,2.04+dy,-0.16,0.075,C("#A8E4D4"),sy=1.3,n=11)
        p["cast_orb_shards"]=orb
        p["crystal_blade"]=tube((0.30,0.72,0.10),(0.36,0.20,0.16),0.040,0.004,C("#8FD8C8"),7,flat=0.45)
    elif mode=="cast_release":
        orb=[]
        for i in range(8):
            a=2*math.pi*i/8; orb+=ball(0.30*math.cos(a),1.42+dy+0.22*math.sin(a),-0.78+0.08*math.sin(a*2),0.045,C("#7FD4C4") if i%2 else C("#9B7FD0"),sy=1.6,n=8)
        orb+=ball(0,1.42+dy,-0.82,0.09,C("#A8E4D4"),sy=1.3,n=11)
        for i in range(5):
            orb+=ball(-0.12+0.06*i,1.30+dy+0.05*(i%2),-0.60-0.10*i,0.030,C("#7FD4C4"),sy=1.5,n=8)
        p["cast_orb_shards"]=orb
        p["crystal_blade"]=tube((0.34,0.66,0.14),(0.40,0.16,0.20),0.040,0.004,C("#8FD8C8"),7,flat=0.45)
    anchors={"anchor_head":[cx,cy,cz],"anchor_halo":[cx,cy+0.28,cz+0.01],
      "anchor_hand_L":list(wrists["L"]),"anchor_hand_R":list(wrists["R"]),
      "anchor_foot_L":list(spec["legL"][1]),"anchor_foot_R":list(spec["legR"][1]),
      "anchor_weapon":list(wrists["R"]),"anchor_chest":[lx*0.7,1.34+dy,-0.135+lz*0.7]}
    return p,anchors

built={name:elyra_pose(spec) for name,spec in POSES.items()}

def write_glb(path,name,parts,anchors):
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
    for an,xyz in anchors.items():
        nodes.append({"name":an,"translation":xyz}); root.append(len(nodes)-1)
    root.append(add_mesh("COL_capsule",lathe([(0,0.27,0.27),(1.62,0.25,0.25)],C("#FF00FF"),14),{"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_elyraattack1.py python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
      "nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],
      "materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.95},"doubleSided":True}],
      "extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True,"keyframe_mesh_only_no_rig":True}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)

stats={}; all_anchors={}
for name,(parts,anchors) in built.items():
    write_glb(os.path.join(OUT,f"elyra_{name}.glb"),f"elyra_{name}",parts,anchors)
    lod={k:v[::2] for k,v in parts.items() if not k.startswith(("eye_glint","brow","nose","mouth","cheek"))}
    write_glb(os.path.join(OUT,f"elyra_{name}_LOD1.glb"),f"elyra_{name}_LOD1",lod,anchors)
    col={"COL_capsule":lathe([(0,0.27,0.27),(1.62,0.25,0.25)],C("#FF00FF"),14)}
    write_glb(os.path.join(OUT,f"COL_elyra_{name}.glb"),f"COL_elyra_{name}",col,anchors)
    ys=[v[1] for tr in parts.values() for vs,c in tr for v in vs]
    stats[name]={"parts":len(parts),"tris":sum(len(t) for t in parts.values()),
      "height_m":round(max(ys),3),"ymin":round(min(ys),3),"lod1_tris":sum(len(v[::2]) for k,v in parts.items() if not k.startswith(("eye_glint","brow","nose","mouth","cheek"))),"part_names":list(parts)}
    all_anchors[name]=anchors
    print(name,stats[name]["tris"],stats[name]["height_m"],stats[name]["ymin"])

# ---- Briarford street context (3D backdrop, own simple tapered forms) ----
def prism(x0,x1,y0,y1,z0,z1,col,inset=0.06):
    # tapered box: top inset
    b=[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)]
    t=[(x0+inset,y1,z0+inset),(x1-inset,y1,z0+inset),(x1-inset,y1,z1-inset),(x0+inset,y1,z1-inset)]
    tr=[]
    for i in range(4):
        j=(i+1)%4; tr+=quad(b[i],b[j],t[j],t[i],col)
    tr+=quad(t[0],t[1],t[2],t[3],col); tr+=quad(b[3],b[2],b[1],b[0],col)
    return tr
def roof(x0,x1,y,z0,z1,h,col):
    zm=(z0+z1)/2; tr=[]
    tr+=quad((x0,y,z0),(x1,y,z0),(x1,y+h,zm),(x0,y+h,zm),col)
    tr+=quad((x1,y,z1),(x0,y,z1),(x0,y+h,zm),(x1,y+h,zm),col)
    tr.append(([(x0,y,z0),(x0,y+h,zm),(x0,y,z1)],col)); tr.append(([(x1,y,z1),(x1,y+h,zm),(x1,y,z0)],col))
    return tr
def house(cx,cz,w=2.2,d=1.8,h=1.9,wall="#E3D3B4",roofc="#6E5A4A",night=False):
    tr=[]; x0,x1,z0,z1=cx-w/2,cx+w/2,cz-d/2,cz+d/2
    tr+=prism(x0,x1,0,0.45,z0,z1,C("#8A8578"),0.03)               # stone base
    tr+=prism(x0+0.05,x1-0.05,0.45,h,z0+0.05,z1-0.05,C(wall),0.05)
    tr+=roof(x0-0.18,x1+0.18,h,z0-0.18,z1+0.18,0.85,C(roofc))
    for i in range(4):  # shingle rows front slope
        t=i/4; y=h+0.85*t; z=z0-0.18+(d/2+0.18)*t
        tr+=tube((x0-0.15,y,z),(x1+0.15,y,z),0.035,0.035,C("#5E4C3E"),7)
    for tx in (x0+0.12,cx,x1-0.12):  # timber uprights front
        tr+=tube((tx,0.45,z0+0.02),(tx,h-0.05,z0+0.06),0.045,0.045,C("#5C4030"),7)
    tr+=tube((x0+0.08,h-0.12,z0+0.04),(x1-0.08,h-0.12,z0+0.04),0.04,0.04,C("#5C4030"),7)
    tr+=prism(cx-0.22,cx+0.22,0,1.25,z0-0.03,z0+0.06,C("#4F2913"),0.02)  # door
    wc=C("#F0BE62") if night else C("#E8DDBE")
    for wx in (cx-w*0.30,cx+w*0.30):
        tr+=ball(wx,1.25,z0+0.01,0.20,wc,sy=1.15,sz=0.22,n=10)
        tr+=tube((wx,1.02,z0-0.02),(wx,1.48,z0-0.02),0.018,0.018,C("#5C4030"),6)
        tr+=tube((wx-0.18,1.25,z0-0.02),(wx+0.18,1.25,z0-0.02),0.018,0.018,C("#5C4030"),6)
    return tr
def tree(cx,cz,s=1.0,night=False):
    tr=tube((cx,0,cz),(cx+0.08*s,1.15*s,cz),0.11*s,0.07*s,C("#5C4030"),9)
    cols=["#4E6136","#5A6E3E","#43562F"] if not night else ["#31402A","#36482E","#2A3824"]
    for i,(dx,dy,dz,r) in enumerate([(0,1.75,0,0.72),(-0.5,1.35,0.1,0.5),(0.5,1.4,-0.05,0.52),(0.05,1.25,0.3,0.46)]):
        tr+=ball(cx+dx*s,dy*s,cz+dz*s,r*s,C(cols[i%3]),sy=0.88,n=11)
    return tr
def street(night=False):
    tr=ball(0,-0.16,1.3,7.5,C("#6E7020" if not night else "#2E3A28"),sy=0.02,sz=0.55,n=18); random.seed(11)
    # organic ground: flattened jittered patches, no slab/checker
    for i in range(130):
        x=random.uniform(-7,7); z=random.uniform(-1.8,4.4); r=random.uniform(0.28,0.55)
        gc=random.choice(["#72751B","#7C7E24","#686C1C","#7A7A30"]) if not night else random.choice(["#35422E","#3C4A34","#2E3A28"])
        tr+=ball(x,-0.035,z,r,C(gc),sy=0.10,sz=0.8,n=9)
    # cobble street curving: irregular flattened stones
    for i in range(90):
        t=i/89; z=-2.2+t*5.6; x=0.55*math.sin(t*2.6)+random.uniform(-0.75,0.75)
        tr+=ball(x,0.005,z,random.uniform(0.16,0.30),C(random.choice(["#939189","#878579","#9A968A"]) if not night else "#4A4C44"),sy=0.22,sz=0.85,n=9)
    tr+=house(-3.2,3.5,2.3,1.9,2.0,"#E3D3B4","#6E5A4A",night)
    tr+=house(3.3,3.7,2.5,2.0,2.15,"#DCC7A4","#63503F",night)
    tr+=house(-0.2,5.0,2.0,1.7,1.8,"#E8DCC0","#75604C",night)
    tr+=tree(-4.3,0.8,1.15,night); tr+=tree(4.4,0.6,1.0,night); tr+=tree(1.9,2.9,0.85,night)
    for bx,bz in [(-1.7,1.1),(2.0,0.9),(-3.6,-0.4),(3.8,-0.3),(1.2,1.8)]:
        tr+=ball(bx,0.28,bz,0.42,C("#55663A" if not night else "#36452E"),sy=0.75,n=11)
        tr+=ball(bx+0.3,0.20,bz+0.15,0.28,C("#5F7040" if not night else "#3C4C32"),sy=0.75,n=10)
    for i in range(70):  # grass tufts + flowers
        x=random.uniform(-5,5); z=random.uniform(-1.6,2.6)
        if abs(x-0.55*math.sin((z+2.2)/5.6*2.6))<0.85: continue
        tr+=tube((x,0,z),(x+random.uniform(-0.05,0.05),random.uniform(0.14,0.26),z),0.035,0.004,C("#6B7A34" if not night else "#3E4E30"),7)
        if i%5==0: tr+=ball(x+0.08,0.16,z,0.045,C(random.choice(["#C9A0B4","#E3D3A0","#B49AC9"])),n=8)
    for fx in [x*0.55 for x in range(-8,-3)]+[x*0.55 for x in range(4,9)]:  # fence runs
        tr+=tube((fx,0,1.25),(fx,0.62,1.25),0.045,0.04,C("#6B4A2E"),7)
    tr+=tube((-4.4,0.5,1.25),(-1.7,0.5,1.25),0.035,0.035,C("#6B4A2E"),7)
    tr+=tube((2.2,0.5,1.25),(4.4,0.5,1.25),0.035,0.035,C("#6B4A2E"),7)
    # lamp posts
    for lx_ in (-1.55,1.75):
        tr+=tube((lx_,0,0.75),(lx_,1.85,0.75),0.045,0.035,C("#3A3230"),8)
        tr+=ball(lx_,1.98,0.75,0.14,C("#F0BE62" if night else "#E8DDBE"),sy=1.15,n=10)
        tr+=tube((lx_,2.10,0.75),(lx_,2.24,0.75),0.16,0.02,C("#3A3230"),9)
    # crates/barrel
    tr+=prism(-2.85,-2.4,0,0.45,0.7,1.15,C("#9A7A4E"),0.04)
    tr+=lathe([(0,0.24,0.24),(0.32,0.28,0.28),(0.64,0.24,0.24)],C("#8A653E"),12,cx=2.75,cz=0.85)
    # outskirts: crystal shards, rocks, broken fence, shrine stones
    for (cx_,cz_,h_) in [(-2.4,-0.7,0.75),(2.6,-0.9,0.95),(-3.4,0.4,0.55),(3.6,0.2,0.65),(1.4,2.2,0.5)]:
        tr+=tube((cx_,0,cz_),(cx_+0.12,h_,cz_-0.06),0.13,0.01,C("#7FD4C4" if not night else "#4E8A80"),7,flat=0.55)
        tr+=tube((cx_+0.22,0,cz_+0.1),(cx_+0.34,h_*0.6,cz_+0.04),0.09,0.01,C("#9B7FD0" if not night else "#5A4A80"),7,flat=0.55)
        tr+=ball(cx_,0.08,cz_,0.30,C("#878579" if not night else "#4A4C44"),sy=0.55,n=10)
    for (rx,rz,rr) in [(-1.9,-1.2,0.4),(2.1,-1.4,0.5),(-4.0,-0.8,0.55),(4.2,-1.0,0.45)]:
        tr+=ball(rx,rr*0.35,rz,rr,C("#8A8578" if not night else "#4A4C44"),sy=0.7,n=10)
    tr+=tree(-2.8,2.4,0.95,night); tr+=tree(2.9,2.6,1.05,night)
    return tr

def render(items,path,W=480,H=270,night=False,scale=92,gy=238,labels=None):
    img=Image.new("RGB",(W,H),tuple(int(v*255) for v in (C("#263650") if night else C("#C3CFB8"))))
    d=ImageDraw.Draw(img); yaw=math.radians(-20); polys=[]
    for tris,ox,oz,sc in items:
        for vs,c in tris:
            pts=[];depth=0
            for (x,y,z) in vs:
                X=x+ox; Z=z+oz
                rx=X*math.cos(yaw)-Z*math.sin(yaw); rz=X*math.sin(yaw)+Z*math.cos(yaw)
                pts.append((W/2+rx*sc,gy-y*sc-rz*sc*0.30)); depth+=rz
            (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=vs
            ux,uy,uz=x2-x1,y2-y1,z2-z1; vx,vy,vz=x3-x1,y3-y1,z3-z1
            nx,ny,nz=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx; nl=math.sqrt(nx*nx+ny*ny+nz*nz) or 1
            li=0.70+0.32*max(0,(nx*0.4+ny*0.75-nz*0.5)/nl)
            if night: li*=0.60
            polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys: d.polygon(pts,fill=col)
    if night:  # lamp glow pools (composite, disclosed)
        glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
        for gx in (W/2-150,W/2+165):
            gd.ellipse([gx-70,gy-150,gx+70,gy+10],fill=(240,190,98,42))
        img=Image.alpha_composite(img.convert("RGBA"),glow).convert("RGB"); d=ImageDraw.Draw(img)
    if labels:
        for txt,x in labels: d.text((x,H-16),txt,fill=(240,235,220) if night else (50,40,30))
    img.save(path); return img

def flat(parts): return [t for tr in parts.values() for t in tr]
for night,tag in ((False,"day"),(True,"night")):
    items=[(street(night),0,0,80),
           (flat(built["attack2_strike"][0]),-0.15,-0.35,80),
           (flat(built["cast2_release"][0]),1.55,0.45,80),
           (flat(built["attack1_windup"][0]),-1.8,0.65,80)]
    render(items,os.path.join(OUT,f"proof_scene_480x270_{tag}.png"),night=night)
# preview sheet: all 7 poses labelled
names=list(POSES); items=[]; labels=[]
for i,n in enumerate(names):
    ox=-3.9+i*1.3; items.append((flat(built[n][0]),ox,0,86)); labels.append((n.replace("_"," "),int(640+ox*86*0.94)-42))
render(items,os.path.join(OUT,"preview_sheet.png"),W=1280,H=300,scale=86,gy=272,labels=labels)

json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(all_anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump({"placements":[{"pose":"attack2_strike","x":-0.15,"z":-0.35,"scale":80},
 {"pose":"cast2_release","x":1.55,"z":0.45,"scale":80},{"pose":"attack1_windup","x":-1.8,"z":0.65,"scale":80}],
 "keyframe_order":list(POSES),"loop_note":"7 separate keyframe GLBs + LOD1 + COL each, no rig/animation; interpolate in engine NOT RUN",
 "context":"Briarford outskirts backdrop built in-script (houses glimpse/trees/lamps/fence/organic cobbles/crystal shards/rocks), not reused GLBs"},
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("proofs done")
