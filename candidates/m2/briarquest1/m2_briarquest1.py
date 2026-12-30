#!/usr/bin/env python3
"""M2 briarquest1: Briarford quest scene kit (Ch1). Elder/Alba/Elyra dialogue pose keyframes, quest board, shrine crystal, plaza props. Python-authored, vertex colours, flat shading, metres +Y base y=0 facing -Z. Scaffold helpers + Elyra builder adapted from m2_elyrakey2.py (own studio pack), disclosed. Candidate only, no rig/animation claim."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2elyrakey2"); os.makedirs(OUT,exist_ok=True)
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2briarquest1"); os.makedirs(OUT,exist_ok=True)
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
POSES={
 "idle":   dict(dy=0.0, lx=0.0, lz=0.0, head=(0,0,0),
   legL=((-0.12,0.44,-0.03),(-0.11,0.14,0.0)), legR=((0.12,0.44,-0.03),(0.11,0.14,0.0)),
   armL=((-0.27,1.16,-0.05),(-0.28,0.90,-0.11)), armR=((0.27,1.16,-0.05),(0.28,0.90,-0.11)),
   sway=0.0, flare=1.0, tilt=0.62, blade="down"),
 "walk_contact": dict(dy=-0.02, lx=0.0, lz=-0.04, head=(0,0.01,-0.02),
   legL=((-0.11,0.46,-0.20),(-0.11,0.14,-0.34)), legR=((0.12,0.42,0.10),(0.12,0.20,0.26)),
   armL=((-0.27,1.14,0.06),(-0.26,0.92,0.14)), armR=((0.27,1.14,-0.14),(0.27,0.92,-0.24)),
   sway=0.03, flare=1.05, tilt=0.66, blade="down"),
 "walk_pass": dict(dy=0.0, lx=0.01, lz=-0.02, head=(0,0.02,-0.01),
   legL=((-0.11,0.48,-0.06),(-0.11,0.14,0.10)), legR=((0.11,0.50,-0.14),(0.11,0.30,-0.08)),
   armL=((-0.27,1.16,-0.04),(-0.27,0.94,-0.08)), armR=((0.27,1.16,-0.02),(0.28,0.94,-0.04)),
   sway=-0.02, flare=0.98, tilt=0.60, blade="down"),
 "attack_windup": dict(dy=-0.06, lx=0.06, lz=0.05, head=(0.03,-0.01,0.02),
   legL=((-0.16,0.42,-0.14),(-0.18,0.14,-0.22)), legR=((0.16,0.40,0.08),(0.20,0.14,0.20)),
   armL=((-0.30,1.12,-0.16),(-0.34,0.94,-0.30)), armR=((0.34,1.52,0.10),(0.30,1.82,0.22)),
   sway=0.06, flare=1.12, tilt=0.78, blade="back"),
 "attack_strike": dict(dy=-0.08, lx=-0.02, lz=-0.12, head=(-0.01,0.0,-0.06),
   legL=((-0.14,0.40,-0.24),(-0.16,0.14,-0.38)), legR=((0.15,0.42,0.12),(0.19,0.16,0.30)),
   armL=((-0.32,1.10,0.08),(-0.38,0.96,0.22)), armR=((0.26,1.30,-0.34),(0.22,1.22,-0.62)),
   sway=-0.07, flare=1.18, tilt=0.48, blade="strike"),
 "hurt": dict(dy=-0.05, lx=-0.05, lz=0.09, head=(-0.03,-0.04,0.05),
   legL=((-0.15,0.40,-0.08),(-0.19,0.14,-0.04)), legR=((0.14,0.44,0.14),(0.17,0.20,0.30)),
   armL=((-0.36,1.30,0.06),(-0.46,1.52,0.14)), armR=((0.34,1.24,-0.10),(0.44,1.10,-0.26)),
   sway=0.05, flare=1.08, tilt=0.92, blade="drop"),
 "cast": dict(dy=0.01, lx=0.0, lz=-0.02, head=(0,0.03,-0.01),
   legL=((-0.13,0.44,-0.04),(-0.14,0.14,-0.02)), legR=((0.13,0.44,0.04),(0.15,0.14,0.08)),
   armL=((-0.34,1.52,-0.10),(-0.22,1.86,-0.18)), armR=((0.34,1.52,-0.10),(0.22,1.86,-0.18)),
   sway=0.0, flare=1.22, tilt=0.42, blade="cast"),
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
    anchors={"anchor_head":[cx,cy,cz],"anchor_halo":[cx,cy+0.28,cz+0.01],
      "anchor_hand_L":list(wrists["L"]),"anchor_hand_R":list(wrists["R"]),
      "anchor_foot_L":list(spec["legL"][1]),"anchor_foot_R":list(spec["legR"][1]),
      "anchor_weapon":list(wrists["R"]),"anchor_chest":[lx*0.7,1.34+dy,-0.135+lz*0.7]}
    return p,anchors

def write_glb(path,name,parts,anchors,col_h=1.62):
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
    root.append(add_mesh("COL_capsule",lathe([(0,0.30,0.30),(col_h,0.28,0.28)],C("#FF00FF"),14),{"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_briarquest1.py python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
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
        tr+=ball(x,-0.035,z,r,C(gc),sy=0.10,sz=0.8,n=7)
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
# ---- dialogue pose specs (Elyra: idle base, arm/head variants) ----
import copy
def espec(armL,armR,head=(0,0,0),dy=0.0,blade="down"):
    s=copy.deepcopy(POSES["idle"]); s["armL"]=armL; s["armR"]=armR; s["head"]=head; s["dy"]=dy; s["blade"]=blade; return s
ELYRA={
 "elyra_dialogue_listen": espec(((-0.27,1.16,-0.05),(-0.20,0.98,-0.20)),((0.27,1.16,-0.05),(0.20,0.98,-0.20)),head=(0.02,0.01,-0.01)),
 "elyra_dialogue_point": espec(((-0.27,1.16,-0.02),(-0.30,0.92,0.02)),((0.30,1.34,-0.22),(0.34,1.38,-0.52)),head=(0.03,0.02,-0.03)),
 "elyra_dialogue_bow": espec(((-0.30,1.10,-0.14),(-0.16,1.02,-0.30)),((0.30,1.10,-0.14),(0.16,1.02,-0.30)),head=(0,-0.06,-0.05),dy=-0.05),
}

def face(cx,cy,cz,r,skin,eye="#2E1A4E"):
    p={}
    p["head"]=ball(cx,cy,cz,r,skin,sy=1.12,sz=0.94,n=14)
    p["jaw"]=ball(cx,cy-r*0.72,cz-0.30*r,r*0.62,skin,sy=0.75,sz=0.85,n=12)
    for s,sg in (("L",-1),("R",1)):
        p[f"eye_{s}"]=ball(cx+sg*r*0.37,cy+0.012,cz-r*0.97,0.015,C(eye),sy=1.45,sz=0.4,n=10)
        p[f"brow_{s}"]=tube((cx+sg*r*0.16,cy+r*0.34,cz-r*0.94),(cx+sg*r*0.56,cy+r*0.40,cz-r*0.82),0.008,0.006,C("#4A3428"),8)
        p[f"cheek_{s}"]=ball(cx+sg*r*0.60,cy-r*0.30,cz-r*0.78,0.024,C("#E8A88A"),sz=0.4,n=9)
    p["nose"]=ball(cx,cy-r*0.18,cz-r*1.0,0.011,C("#E8B48C"),sy=1.3,sz=0.6,n=8)
    p["mouth"]=ball(cx,cy-r*0.52,cz-r*0.90,0.016,C("#A8544E"),sy=0.5,sz=0.45,n=9)
    return p

def elder(pose):
    p={}; talk = pose=="talk"
    p["robe"]=lathe([(0.02,0.34,0.30),(0.45,0.27,0.24),(0.95,0.20,0.17),(1.30,0.21,0.18),(1.44,0.13,0.11)],C("#5A5E6E"),16)
    p["robe_panel"]=lathe([(0.10,0.345,0.305),(0.60,0.26,0.23),(1.15,0.215,0.185)],C("#6E7284"),14,arc=(-math.pi/2-0.55,-math.pi/2+0.55))
    p["sash"]=lathe([(0.92,0.215,0.185),(1.02,0.205,0.175)],C("#8A6A3E"),14)
    p["collar"]=lathe([(1.36,0.17,0.15),(1.48,0.11,0.10)],C("#E3D3B4"),12)
    p["pendant"]=ball(0,1.28,-0.19,0.035,C("#7FD4C4"),sy=1.3,n=9)
    # arms: wide sleeves
    if talk:
        arms={"L":((-0.34,1.18,-0.10),(-0.30,1.02,-0.34)),"R":((0.34,1.22,-0.08),(0.38,1.30,-0.30))}
    else:
        arms={"L":((-0.33,1.14,-0.04),(-0.24,0.94,-0.22)),"R":((0.36,1.30,-0.20),(0.44,1.42,-0.48))}
    wr={}
    for s,sg in (("L",-1),("R",1)):
        el,w=arms[s]; wr[s]=w; sh=(sg*0.19,1.38,0)
        p[f"sleeve_{s}"]=tube(sh,el,0.085,0.105,C("#5A5E6E"),10)
        p[f"arm_{s}"]=tube(el,w,0.045,0.034,C("#6E7284"),10)
        p[f"hand_{s}"]=ball(w[0],w[1]-0.02,w[2],0.042,C("#E8B48C"),sy=1.2,n=10)
    # staff in left hand, crystal top
    sx,sz=wr["L"][0]-0.03,wr["L"][2]+0.02
    p["staff"]=tube((sx,0.02,sz),(sx+0.05,1.72,sz-0.04),0.028,0.020,C("#5C4030"),9)
    p["staff_crystal"]=tube((sx+0.05,1.66,sz-0.04),(sx+0.08,1.94,sz-0.06),0.055,0.004,C("#7FD4C4"),7,flat=0.55)
    p["staff_wrap"]=tube((sx+0.035,1.52,sz-0.03),(sx+0.045,1.64,sz-0.04),0.032,0.028,C("#D9A83C"),9)
    # head, white beard + hair, circlet
    p.update(face(0,1.60,-0.01,0.122,C("#E8B48C")))
    p["beard"]=lathe([(1.02,0.045,0.04,0,-0.10),(1.24,0.105,0.09,0,-0.09),(1.44,0.125,0.105,0,-0.05),(1.54,0.11,0.09,0,-0.02)],C("#EDE6D8"),13)
    p["hair"]=lathe([(1.50,0.135,0.125),(1.66,0.128,0.12),(1.78,0.075,0.07),(1.82,0.02,0.02)],C("#EDE6D8"),14,cz=0.015,arc=(-math.pi/2+0.75,3*math.pi/2-0.75))
    p["circlet"]=lathe([(1.70,0.128,0.12),(1.74,0.122,0.115)],C("#D9A83C"),14)
    p["circlet_gem"]=ball(0,1.71,-0.125,0.024,C("#7FD4C4"),n=9)
    p["boots"]=ball(-0.13,0.05,-0.26,0.07,C("#3A2E28"),sy=0.6,sz=1.8,n=10)+ball(0.13,0.05,-0.26,0.07,C("#3A2E28"),sy=0.6,sz=1.8,n=10)
    anchors={"anchor_head":[0,1.60,-0.01],"anchor_hand_L":list(wr["L"]),"anchor_hand_R":list(wr["R"]),
      "anchor_staff_top":[sx+0.08,1.94,sz-0.06],"anchor_chest":[0,1.28,-0.19]}
    return p,anchors

def alba(pose):
    p={}; offer = pose=="offer"
    p["dress"]=lathe([(0.03,0.36,0.31),(0.40,0.27,0.23),(0.85,0.19,0.16),(1.12,0.155,0.13),(1.34,0.185,0.15),(1.46,0.11,0.09)],C("#7A4A3E"),16)
    p["apron"]=lathe([(0.18,0.345,0.30),(0.70,0.225,0.19),(1.18,0.175,0.145)],C("#EFE3CC"),14,arc=(-math.pi/2-0.62,-math.pi/2+0.62))
    p["apron_strap"]=lathe([(1.10,0.175,0.145),(1.17,0.168,0.14)],C("#D9C9A8"),14)
    p["collar"]=lathe([(1.40,0.14,0.12),(1.50,0.09,0.08)],C("#EFE3CC"),12)
    p["brooch"]=ball(0,1.36,-0.155,0.028,C("#D9A83C"),n=9)
    if offer:
        arms={"L":((-0.32,1.16,-0.16),(-0.18,1.08,-0.42)),"R":((0.32,1.16,-0.16),(0.18,1.08,-0.42))}
    else:
        arms={"L":((-0.33,1.16,-0.04),(-0.30,0.92,-0.14)),"R":((0.34,1.24,-0.10),(0.40,1.34,-0.28))}
    wr={}
    for s,sg in (("L",-1),("R",1)):
        el,w=arms[s]; wr[s]=w; sh=(sg*0.185,1.40,0)
        p[f"puff_{s}"]=ball(sh[0],sh[1]-0.03,sh[2],0.078,C("#EFE3CC"),sy=1.05,n=12)
        p[f"arm_upper_{s}"]=tube(sh,el,0.052,0.042,C("#7A4A3E"),10)
        p[f"arm_lower_{s}"]=tube(el,w,0.038,0.030,C("#F4CCA8"),10)
        p[f"hand_{s}"]=ball(w[0],w[1]-0.01,w[2],0.040,C("#F4CCA8"),sy=1.2,n=10)
    if offer:  # tray with mugs + bread, held front
        p["tray"]=lathe([(1.10,0.30,0.24),(1.14,0.32,0.26)],C("#8A653E"),14,cz=-0.46)
        for i,(mx,mz) in enumerate([(-0.16,-0.50),(0.02,-0.40),(0.17,-0.52)]):
            p[f"mug_{i}"]=lathe([(1.14,0.045,0.045),(1.26,0.05,0.05)],C(["#9A5A4A","#5A6E5E","#6E5A7A"][i]),10,cx=mx,cz=mz)
            p[f"mug_top_{i}"]=ball(mx,1.26,mz,0.042,C("#EFE3CC"),sy=0.35,n=10)
        p["bread"]=ball(-0.02,1.19,-0.58,0.09,C("#C99A5E"),sy=0.6,sz=0.75,n=11)
    else:  # mug in right hand
        w=wr["R"]
        p["mug"]=lathe([(w[1]-0.02,0.05,0.05),(w[1]+0.11,0.055,0.055)],C("#9A5A4A"),10,cx=w[0],cz=w[2]-0.03)
        p["mug_top"]=ball(w[0],w[1]+0.11,w[2]-0.03,0.047,C("#EFE3CC"),sy=0.35,n=10)
    # head, auburn hair + bun + headscarf band
    p.update(face(0,1.62,-0.01,0.122,SKIN))
    p["hair"]=lathe([(1.46,0.145,0.135),(1.62,0.15,0.142),(1.76,0.11,0.105),(1.84,0.04,0.04)],C("#8A4A2E"),15,cz=0.02,arc=(-math.pi/2+0.72,3*math.pi/2-0.72))
    p["hair_bun"]=ball(0,1.80,0.10,0.085,C("#7A3E26"),n=12)
    p["hair_lock_L"]=tube((-0.135,1.66,0.0),(-0.14,1.44,-0.02),0.036,0.022,C("#8A4A2E"),10,flat=0.7)
    p["hair_lock_R"]=tube((0.135,1.66,0.0),(0.14,1.44,-0.02),0.036,0.022,C("#8A4A2E"),10,flat=0.7)
    p["headband"]=lathe([(1.72,0.138,0.13),(1.78,0.128,0.122)],C("#C9A0B4"),14,cz=0.01)
    p["shoes"]=ball(-0.13,0.045,-0.28,0.065,C("#4A3428"),sy=0.6,sz=1.8,n=10)+ball(0.13,0.045,-0.28,0.065,C("#4A3428"),sy=0.6,sz=1.8,n=10)
    anchors={"anchor_head":[0,1.62,-0.01],"anchor_hand_L":list(wr["L"]),"anchor_hand_R":list(wr["R"]),
      "anchor_tray":[0,1.14,-0.46] if offer else list(wr["R"]),"anchor_chest":[0,1.36,-0.155]}
    return p,anchors

def quest_board():
    p={}
    for s,sg in (("L",-1),("R",1)):
        p[f"post_{s}"]=tube((sg*0.62,0,0),(sg*0.62,1.95,0),0.065,0.055,C("#5C4030"),9)
        p[f"post_cap_{s}"]=ball(sg*0.62,1.98,0,0.075,C("#6B4A2E"),sy=0.8,n=10)
        p[f"foot_{s}"]=ball(sg*0.62,0.05,0,0.17,C("#878579"),sy=0.45,n=10)
    p["board"]=prism(-0.78,0.78,0.85,1.88,-0.07,0.07,C("#7A5A3A"),0.03)
    p["board_frame_top"]=tube((-0.80,1.90,-0.09),(0.80,1.90,-0.09),0.045,0.045,C("#5C4030"),8)
    p["board_frame_bot"]=tube((-0.80,0.83,-0.09),(0.80,0.83,-0.09),0.045,0.045,C("#5C4030"),8)
    p["roof_cap"]=roof(-0.95,0.95,1.98,-0.34,0.34,0.30,C("#6E5A4A"))
    for i in range(3):
        t=i/3; p[f"shingle_{i}"]=tube((-0.92,1.98+0.30*t,-0.34+0.34*t),(0.92,1.98+0.30*t,-0.34+0.34*t),0.028,0.028,C("#5E4C3E"),7)
    # parchment notices, pinned, varied tilt via offset rows
    notes=[(-0.52,1.52,0.34,0.42,"#EFE3CC"),(-0.10,1.58,0.30,0.36,"#E8D8B8"),(0.34,1.50,0.36,0.44,"#F2E8D2"),
           (-0.46,1.08,0.30,0.34,"#E8D8B8"),(0.02,1.12,0.38,0.30,"#EFE3CC"),(0.48,1.06,0.28,0.32,"#E3D0AC")]
    for i,(nx,ny,nw,nh,nc) in enumerate(notes):
        p[f"notice_{i}"]=prism(nx-nw/2,nx+nw/2,ny-nh/2,ny+nh/2,-0.115,-0.085,C(nc),0.012)
        p[f"pin_{i}"]=ball(nx,ny+nh/2-0.04,-0.13,0.026,C("#B44A3E" if i%2 else "#D9A83C"),sz=0.6,n=9)
        for r in range(3):  # ink lines
            p[f"ink_{i}_{r}"]=tube((nx-nw*0.32,ny+nh*0.22-r*0.09,-0.125),(nx+nw*0.30,ny+nh*0.22-r*0.09,-0.125),0.010,0.010,C("#5A4A3A"),6)
    p["quest_crystal"]=tube((0,1.92,-0.16),(0,2.16,-0.16),0.055,0.004,C("#7FD4C4"),7,flat=0.55)
    p["lantern_arm"]=tube((0.62,1.86,-0.05),(0.92,1.86,-0.30),0.028,0.024,C("#3A3230"),8)
    p["lantern"]=ball(0.92,1.66,-0.30,0.115,C("#F0BE62"),sy=1.2,n=11)
    p["lantern_cap"]=tube((0.92,1.78,-0.30),(0.92,1.88,-0.30),0.13,0.02,C("#3A3230"),9)
    p["crate"]=prism(-1.15,-0.72,0,0.42,-0.28,0.14,C("#9A7A4E"),0.04)
    anchors={"anchor_board_centre":[0,1.36,-0.12],"anchor_lantern":[0.92,1.66,-0.30],
      "anchor_quest_marker":[0,2.16,-0.16],"anchor_interact":[0,1.0,-0.8]}
    return p,anchors

def shrine_crystal():
    p={}
    p["base_ring"]=lathe([(0.0,0.95,0.88),(0.16,0.88,0.82),(0.30,0.72,0.67)],C("#878579"),15)
    p["plinth"]=lathe([(0.28,0.55,0.50),(0.62,0.46,0.42),(0.80,0.52,0.48)],C("#94928B"),13)
    for i in range(8):  # ring stones
        a=2*math.pi*i/8+0.2
        p[f"ring_stone_{i}"]=ball(1.12*math.cos(a),0.12,1.02*math.sin(a),0.20,C("#8A8578" if i%2 else "#7C786E"),sy=0.7,n=10)
    # main crystal cluster
    p["crystal_main"]=tube((0,0.72,0),(0.06,1.95,-0.04),0.30,0.02,C("#6FC4B4"),8,flat=0.62)
    p["crystal_main_core"]=tube((0,0.80,-0.10),(0.05,1.78,-0.13),0.17,0.015,C("#A8E4D4"),8,flat=0.5)
    shards=[(-0.34,0.70,0.10,-0.62,1.35,0.05,0.16),(0.36,0.70,0.06,0.66,1.28,0.02,0.15),
            (-0.22,0.68,-0.24,-0.40,1.12,-0.42,0.12),(0.24,0.68,-0.22,0.44,1.05,-0.40,0.11),
            (0.0,0.66,0.34,0.02,1.18,0.52,0.12)]
    for i,(x0,y0,z0,x1,y1,z1,r) in enumerate(shards):
        p[f"shard_{i}"]=tube((x0,y0,z0),(x1,y1,z1),r,0.012,C("#7FD4C4" if i%2 else "#5FB4A4"),7,flat=0.6)
    # gold inlay band + floating motes (parked separate)
    p["inlay"]=lathe([(0.60,0.475,0.435),(0.68,0.465,0.425)],C("#D9A83C"),13)
    motes=[]
    for i in range(7):
        a=2*math.pi*i/7; motes+=ball(0.55*math.cos(a),1.35+0.16*math.sin(a*2),0.5*math.sin(a),0.045,C("#A8E4D4"),sy=1.4,n=8)
    p["motes_parked"]=motes
    # candles + flower offerings
    for i,(cx,cz) in enumerate([(-0.72,-0.55),(0.74,-0.50),(-0.55,0.62),(0.58,0.60)]):
        p[f"candle_{i}"]=lathe([(0.02,0.055,0.055),(0.30,0.048,0.048)],C("#EFE3CC"),10,cx=cx,cz=cz)
        p[f"flame_{i}"]=ball(cx,0.38,cz,0.040,C("#F0BE62"),sy=1.5,n=9)
    random.seed(7)
    for i in range(14):
        a=random.uniform(0,2*math.pi); rr=random.uniform(0.85,1.25)
        x,z=rr*math.cos(a),rr*0.92*math.sin(a)
        p[f"flower_{i}"]=tube((x,0,z),(x,0.20,z),0.018,0.012,C("#55663A"),7)+ball(x,0.24,z,0.05,C(random.choice(["#C9A0B4","#E3D3A0","#B49AC9"])),n=9)
    anchors={"anchor_crystal_tip":[0.06,1.95,-0.04],"anchor_glow":[0,1.35,0],
      "anchor_interact":[0,0.9,-1.4],"anchor_offering":[0,0.35,-0.85]}
    return p,anchors

def plaza_props():
    p={}
    # bench
    p["bench_seat"]=prism(-0.75,0.75,0.42,0.52,-0.24,0.24,C("#8A653E"),0.03)
    p["bench_back"]=prism(-0.75,0.75,0.78,1.02,0.20,0.30,C("#7A5A3A"),0.03)
    for s,sg in (("L",-1),("R",1)):
        p[f"bench_leg_{s}"]=tube((sg*0.62,0,-0.14),(sg*0.62,0.44,-0.14),0.05,0.045,C("#5C4030"),8)+tube((sg*0.62,0,0.20),(sg*0.62,0.98,0.24),0.05,0.04,C("#5C4030"),8)
    # lamp (offset right)
    p["lamp_post"]=tube((1.35,0,0.15),(1.35,2.05,0.15),0.05,0.038,C("#3A3230"),9)
    p["lamp_globe"]=ball(1.35,2.20,0.15,0.16,C("#F0BE62"),sy=1.18,n=12)
    p["lamp_cap"]=tube((1.35,2.34,0.15),(1.35,2.50,0.15),0.20,0.02,C("#3A3230"),10)
    p["lamp_base"]=lathe([(0,0.20,0.20),(0.28,0.12,0.12)],C("#4A423E"),11,cx=1.35,cz=0.15)
    # crates + barrel + sacks (left)
    p["crate_a"]=prism(-1.75,-1.28,0,0.47,-0.30,0.17,C("#9A7A4E"),0.04)
    p["crate_b"]=prism(-1.68,-1.33,0.47,0.84,-0.24,0.11,C("#A8855A"),0.04)
    p["barrel"]=lathe([(0,0.25,0.25),(0.34,0.30,0.30),(0.68,0.25,0.25)],C("#8A653E"),13,cx=-2.15,cz=0.25)
    p["barrel_band"]=lathe([(0.30,0.305,0.305),(0.38,0.305,0.305)],C("#4A423E"),13,cx=-2.15,cz=0.25)
    p["sack_a"]=ball(-1.05,0.26,0.38,0.30,C("#B49A72"),sy=0.9,n=11)
    p["sack_b"]=ball(-0.78,0.20,0.48,0.24,C("#A88C64"),sy=0.9,n=11)
    # signpost (right-back) with two direction boards
    p["sign_post"]=tube((2.05,0,-0.55),(2.05,1.85,-0.55),0.05,0.042,C("#5C4030"),9)
    p["sign_board_a"]=prism(1.72,2.42,1.48,1.68,-0.60,-0.50,C("#7A5A3A"),0.02)
    p["sign_board_b"]=prism(1.78,2.36,1.18,1.36,-0.60,-0.50,C("#8A653E"),0.02)
    p["sign_crystal"]=ball(2.05,1.96,-0.55,0.06,C("#7FD4C4"),sy=1.4,n=9)
    # flower pots front
    for i,px in enumerate([-0.55,0.55]):
        p[f"pot_{i}"]=lathe([(0,0.16,0.16),(0.30,0.21,0.21)],C("#9A5A4A"),11,cx=px,cz=-0.62)
        p[f"pot_plant_{i}"]=ball(px,0.46,-0.62,0.24,C("#55663A"),sy=0.8,n=11)
        p[f"pot_flower_{i}"]=ball(px+0.12,0.58,-0.72,0.055,C("#C9A0B4"),n=9)+ball(px-0.14,0.54,-0.70,0.05,C("#E3D3A0"),n=9)
    anchors={"anchor_lamp":[1.35,2.20,0.15],"anchor_bench_sit":[0,0.52,0],
      "anchor_sign":[2.05,1.55,-0.55],"anchor_interact":[0,0.8,-0.9]}
    return p,anchors

def plaza_ground():
    p={}; random.seed(23)
    p["ground_base"]=ball(0,-0.18,0.6,6.5,C("#6E7020"),sy=0.025,sz=0.62,n=20)
    patches=[]
    for i in range(70):
        x=random.uniform(-6,6); z=random.uniform(-2.6,3.8); r=random.uniform(0.30,0.58)
        patches+=ball(x,-0.04,z,r,C(random.choice(["#72751B","#7C7E24","#686C1C","#7A7A30"])),sy=0.10,sz=0.8,n=7)
    p["grass_patches"]=patches
    cob=[]
    for i in range(80):  # organic plaza cobble disc, jittered rings (no checker)
        a=random.uniform(0,2*math.pi); rr=2.5*math.sqrt(random.uniform(0,1))
        x,z=rr*math.cos(a),rr*0.78*math.sin(a)-0.2
        cob+=ball(x,0.005,z,random.uniform(0.17,0.30),C(random.choice(["#939189","#878579","#9A968A","#8E8A7E"])),sy=0.22,sz=0.85,n=9)
    for i in range(32):  # curving path tail
        t=i/31; z=-2.0-t*2.2; x=0.5*math.sin(t*2.4)+random.uniform(-0.55,0.55)
        cob+=ball(x,0.005,z,random.uniform(0.16,0.28),C(random.choice(["#939189","#878579"])),sy=0.22,sz=0.85,n=9)
    p["cobbles"]=cob
    tufts=[]
    for i in range(50):
        x=random.uniform(-5.5,5.5); z=random.uniform(-2.4,3.4)
        if (x/2.6)**2+((z+0.2)/2.0)**2<1: continue
        tufts+=tube((x,0,z),(x+random.uniform(-0.05,0.05),random.uniform(0.14,0.26),z),0.035,0.004,C("#6B7A34"),7)
        if i%6==0: tufts+=ball(x+0.08,0.16,z,0.045,C(random.choice(["#C9A0B4","#E3D3A0","#B49AC9"])),n=8)
    p["tufts_flowers"]=tufts
    anchors={"anchor_plaza_centre":[0,0,-0.2],"anchor_quest_spot":[0,0,0.4]}
    return p,anchors

ASSETS={}
for n,spec in ELYRA.items(): ASSETS[n]=elyra_pose(spec)
ASSETS["elder_dialogue_talk"]=elder("talk")
ASSETS["elder_dialogue_point"]=elder("point")
ASSETS["alba_dialogue_talk"]=alba("talk")
ASSETS["alba_dialogue_offer"]=alba("offer")
ASSETS["quest_board"]=quest_board()
ASSETS["shrine_crystal"]=shrine_crystal()
ASSETS["plaza_props"]=plaza_props()
ASSETS["plaza_ground"]=plaza_ground()
COL_H={"quest_board":2.3,"shrine_crystal":2.0,"plaza_props":2.5,"plaza_ground":0.1}

def lod1(parts):
    # decimated LOD1: keep every 2nd tri per part (disclosed, untested in engine)
    return {k:(v[::2] if len(v)>24 else v) for k,v in parts.items()}

stats={}; all_anchors={}; placements=[]
for name,(parts,anchors) in ASSETS.items():
    write_glb(os.path.join(OUT,name+".glb"),name,parts,anchors,col_h=COL_H.get(name,1.75))
    write_glb(os.path.join(OUT,name+"_LOD1.glb"),name+"_LOD1",lod1(parts),anchors,col_h=COL_H.get(name,1.75))
    col_parts={"COL_proxy":lathe([(0,0.34,0.34),(COL_H.get(name,1.75),0.30,0.30)],C("#FF00FF"),12)}
    write_glb(os.path.join(OUT,"COL_"+name+".glb"),"COL_"+name,col_parts,anchors,col_h=COL_H.get(name,1.75))
    ys=[v[1] for tr in parts.values() for vs,c in tr for v in vs]
    stats[name]={"parts":len(parts),"tris":sum(len(t) for t in parts.values()),
      "lod1_tris":sum(len(t) for t in lod1(parts).values()),
      "height_m":round(max(ys),3),"ymin":round(min(ys),3),"part_names":list(parts)}
    all_anchors[name]=anchors
    print(name,stats[name]["tris"],stats[name]["height_m"],stats[name]["ymin"])

# ---- proof: Briarford plaza quest scene, day + night ----
SCENE=[("plaza_ground",0,0.6),("quest_board",-2.10,1.15),("shrine_crystal",2.10,1.35),
       ("elder_dialogue_point",-0.95,0.15),("elyra_dialogue_listen",0.05,-0.55),
       ("alba_dialogue_offer",1.05,0.10),("plaza_props",0.1,1.9)]
for night,tag in ((False,"day"),(True,"night")):
    items=[(street(night),0,1.2,68)]
    for n,ox,oz in SCENE:
        items.append((flat(ASSETS[n][0]),ox,oz,68))
    render(items,os.path.join(OUT,f"proof_scene_480x270_{tag}.png"),night=night,gy=232)
    placements=[{"asset":n,"x":ox,"z":oz,"proof_scale":68} for n,ox,oz in SCENE]
# preview sheet: figures + board + shrine labelled
names=["elyra_dialogue_listen","elyra_dialogue_point","elyra_dialogue_bow",
       "elder_dialogue_talk","elder_dialogue_point","alba_dialogue_talk","alba_dialogue_offer",
       "quest_board","shrine_crystal","plaza_props"]
items=[]; labels=[]
for i,n in enumerate(names):
    ox=[-6.4,-5.15,-3.9,-2.65,-1.4,-0.15,1.1,2.75,4.55,6.35][i]; items.append((flat(ASSETS[n][0]),ox,0,76))
    labels.append((n.replace("_dialogue","").replace("_"," "),int(720+ox*76*0.94)-44))
render(items,os.path.join(OUT,"preview_sheet.png"),W=1440,H=300,scale=76,gy=270,labels=labels)

json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(all_anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump({"placements":placements,
 "context":"Briarford plaza quest scene; backdrop houses/trees/lamps built in-script (street()), plaza_ground/props/board/shrine are pack assets",
 "units":"metres +Y base y=0 facing -Z","candidate_only":True},
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("proofs done")
