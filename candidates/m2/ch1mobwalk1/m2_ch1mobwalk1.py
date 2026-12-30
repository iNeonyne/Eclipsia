#!/usr/bin/env python3
"""M2 ch1mobwalk1: Chapter1 mobs walk/attack keyframes — slime/wolf/boar/sprite/golem/cultist,
walk1/walk2/attack_windup/attack_strike keyframe meshes (derived by limb/body transforms of mobch1 idle/attack forms, disclosed) as separate GLBs (no rig/animation claim).
Not blocky/grey: lathe/ball/tube/petal tapered forms, muted Cainos + corruption
teal/violet accents, readable faces/claws/tusks/wings at 480x270.
Mob forms adapted from m2_mobch1.py; scaffold primitives from m2_cast3.py (definition section exec only).
Manual/Python, vertex colours flat, metres +Y base y=0 facing -Z.
Candidate only."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2ch1mobwalk1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_cast3.py")).read()
exec(src.split("CHARS=[")[0].replace('OUT=os.path.join(WS,"m2cast3")','OUT=OUT'))

TEAL=C("#5FA88F"); TEAL_D=C("#3E7A66"); GLOW=C("#8FE0C8"); VIO=C("#6B4E9E"); VIO_D=C("#46335F")
STONE=C("#8A8474"); STONE_D=C("#6E6858"); MOSS=C("#6E7A3E")

def eyes(p,cy,z,dx,r,col=C("#2A1E16")):
    for s,sg in (("L",-1),("R",1)):
        p[f"eye_{s}"]=ball(sg*dx,cy,z,r,col,sz=0.55,n=9)
        p[f"eye_glint_{s}"]=ball(sg*dx-r*0.3,cy+r*0.35,z-r*0.5,r*0.32,C("#FFF6E0"),sz=0.5,n=7)
def xeyes(p,cy,z,dx,r):
    for s,sg in (("L",-1),("R",1)):
        cx=sg*dx
        p[f"eye_{s}"]=tube((cx-r,cy-r,z),(cx+r,cy+r,z),r*0.28,r*0.28,C("#2A1E16"),6)+tube((cx-r,cy+r,z),(cx+r,cy-r,z),r*0.28,r*0.28,C("#2A1E16"),6)
def shard(cx,cy,cz,length,r,col,tilt=0.0):
    tip=(cx+math.sin(tilt)*length,cy+math.cos(tilt)*length,cz)
    mid=(cx+math.sin(tilt)*length*0.55,cy+math.cos(tilt)*length*0.55,cz)
    return tube((cx,cy,cz),mid,r,r*0.72,col,7,flat=0.5)+tube(mid,tip,r*0.72,0.004,col,7,flat=0.5)

def slime(pose):
    p={}
    if pose=="attack": sy,rx,rz,cy=1.25,0.34,0.36,0.42
    elif pose=="hurt": sy,rx,rz,cy=0.62,0.46,0.44,0.26
    else: sy,rx,rz,cy=1.0,0.38,0.36,0.34
    prof=[(0.02,rx,rz),(0.16*sy+0.05,rx*1.02,rz*1.02),(0.38*sy+0.04,rx*0.88,rz*0.88),
          (0.58*sy+0.03,rx*0.62,rz*0.62),(0.72*sy+0.02,rx*0.30,rz*0.30),(0.78*sy+0.02,0.02,0.02)]
    p["body"]=lathe(prof,TEAL,18)
    p["belly"]=lathe([(0.04,rx*0.82,rz*0.82),(0.20*sy+0.04,rx*0.80,rz*0.80),(0.36*sy+0.03,rx*0.62,rz*0.62)],
                     C("#8FC4A8"),16,arc=(-math.pi/2-1.05,-math.pi/2+1.05))
    p["core"]=shard(0,0.30*sy+0.06,-0.05,0.30*sy,0.075,GLOW,tilt=0.12)
    p["core_base"]=ball(0,0.30*sy+0.05,-0.05,0.10,TEAL_D,sy=0.8,n=11)
    random.seed(5)
    bub=[]
    for i in range(9):
        a=random.uniform(-2.4,-0.7); rr=random.uniform(0.55,0.85)
        bub.append(ball(rx*rr*math.cos(a),random.uniform(0.15,0.55)*sy+0.05,rz*rr*math.sin(a),
                        random.uniform(0.025,0.05),C("#A8D8BC"),n=8))
    p["bubbles"]=sum(bub[1:],bub[0])
    ey=0.42*sy+0.06; ez=-rz*0.86
    if pose=="hurt": xeyes(p,ey,ez,0.13,0.045)
    else: eyes(p,ey,ez,0.13,0.042)
    if pose=="attack":
        p["mouth"]=ball(0,0.26,-rz*0.94,0.075,C("#2E4A3E"),sy=1.25,sz=0.4,n=11)
        p["tongue"]=ball(0,0.21,-rz*0.98,0.045,C("#C07A8A"),sy=0.6,sz=0.4,n=9)
        sp=[]
        for i,a in enumerate((-0.9,-0.45,0.0,0.45,0.9)):
            sp.append(shard(math.sin(a)*0.24,0.82,math.cos(a)*0.08-0.02,0.26,0.05,GLOW,tilt=a*0.8))
        p["spikes"]=sum(sp[1:],sp[0])
    elif pose=="hurt":
        p["mouth"]=tube((-0.07,0.20,-rz*0.95),(0.0,0.16,-rz*0.98),0.016,0.016,C("#2E4A3E"),6)+tube((0.0,0.16,-rz*0.98),(0.07,0.20,-rz*0.95),0.016,0.016,C("#2E4A3E"),6)
        p["splat"]=ball(0.42,0.03,-0.18,0.11,TEAL,sy=0.28,sz=0.8,n=10)+ball(-0.44,0.03,0.10,0.09,TEAL_D,sy=0.28,n=10)
    else:
        p["mouth"]=ball(0,0.30,-rz*0.93,0.045,C("#2E4A3E"),sy=0.75,sz=0.4,n=10)
        p["cheek_L"]=ball(-0.22,0.34,-rz*0.78,0.045,C("#C09A8A"),sz=0.4,n=9)
        p["cheek_R"]=ball(0.22,0.34,-rz*0.78,0.045,C("#C09A8A"),sz=0.4,n=9)
    top=0.78*sy+0.02
    p["sprout_stem"]=tube((0.03,top-0.03,0.02),(0.07,top+0.13,0.0),0.016,0.010,C("#5E7A3A"),7)
    p["sprout_leaf"]=petal(0.07,top+0.13,0.0,-0.5,0.16,0.055,C("#7A9A4A"))+petal(0.07,top+0.13,0.0,2.6,0.13,0.048,C("#8AA85E"))
    return p,top+0.16,{"anchor_core":[0,round(0.42*sy,3),-0.05],"anchor_mouth":[0,0.30,round(-rz,3)],
                       "anchor_top":[0,round(top,3),0]},0.44

def wolf(pose):
    p={}; FUR=C("#6E6258"); FUR_D=C("#544A40"); FUR_L=C("#9A8E7E")
    lunge = -0.22 if pose=="attack" else (0.06 if pose=="hurt" else 0.0)
    hy = 0.62 if pose=="attack" else (0.66 if pose=="hurt" else 0.84)
    p["body"]=ball(0,0.72,0.08,0.34,FUR,sy=0.92,sz=1.85,n=15)
    p["chest"]=ball(0,0.70,-0.42,0.30,FUR_L,sy=1.0,sz=1.05,n=13)
    p["belly"]=ball(0,0.55,0.10,0.28,FUR_L,sy=0.75,sz=1.7,n=13)
    p["mane"]=[]
    for i in range(9):
        a=-1.2+0.3*i
        p["mane"]+=petal(math.sin(a)*0.26,0.92,-0.48+abs(math.sin(a))*0.06,a+math.pi/2,0.34,0.085,FUR_D if i%2 else FUR)
    p["head"]=ball(0,hy,-0.78+lunge,0.21,FUR,sy=0.95,sz=1.1,n=14)
    p["cheeks"]=ball(-0.15,hy-0.08,-0.86+lunge,0.11,FUR_L,n=10)+ball(0.15,hy-0.08,-0.86+lunge,0.11,FUR_L,n=10)
    open_jaw = 0.10 if pose=="attack" else 0.02
    p["snout"]=tube((0,hy-0.03,-0.92+lunge),(0,hy-0.07,-1.18+lunge),0.115,0.075,FUR_L,11)
    p["jaw"]=tube((0,hy-0.13-open_jaw,-0.88+lunge),(0,hy-0.16-open_jaw*1.6,-1.12+lunge),0.085,0.055,FUR_D,10)
    p["nose"]=ball(0,hy-0.05,-1.20+lunge,0.055,C("#33241A"),sy=0.8,sz=0.7,n=10)
    teeth=[]
    for dx in (-0.055,-0.02,0.02,0.055):
        teeth.append(tube((dx,hy-0.12,-1.10+lunge),(dx,hy-0.20,-1.12+lunge),0.016,0.003,C("#EFE8D2"),6))
        teeth.append(tube((dx,hy-0.14-open_jaw*1.4,-1.06+lunge),(dx,hy-0.08-open_jaw*1.4,-1.08+lunge),0.013,0.003,C("#EFE8D2"),6))
    p["teeth"]=sum(teeth[1:],teeth[0])
    if pose=="hurt": xeyes(p,hy+0.06,-0.95+lunge,0.095,0.04)
    else: eyes(p,hy+0.06,-0.96+lunge,0.095,0.034,GLOW if pose=="attack" else C("#2A1E16"))
    ear_tilt = 0.85 if pose=="hurt" else 0.25
    for s,sg in (("L",-1),("R",1)):
        p[f"ear_{s}"]=tube((sg*0.12,hy+0.14,-0.72+lunge),(sg*(0.12+ear_tilt*0.16),hy+0.38-ear_tilt*0.12,-0.68+lunge),0.075,0.012,FUR_D,9,flat=0.55)
        p[f"ear_inner_{s}"]=tube((sg*0.12,hy+0.15,-0.76+lunge),(sg*(0.12+ear_tilt*0.13),hy+0.33-ear_tilt*0.10,-0.72+lunge),0.042,0.008,C("#C09A8A"),8,flat=0.4)
    legpose={ "idle":[(-0.52,-0.42),(-0.34,-0.42),(0.42,0.48),(0.62,0.48)],
              "attack":[(-0.80,-0.42),(-0.18,-0.42),(0.60,0.48),(0.88,0.48)],
              "hurt":[(-0.38,-0.42),(-0.58,-0.42),(0.34,0.48),(0.58,0.48)]}[pose]
    # (z_foot, z_hip) front pair then back pair; x by side
    for i,(zf,zh) in enumerate(legpose):
        sg=-1 if i%2==0 else 1; front=i<2
        hip=(sg*0.17,0.62,zh if not front else zh)
        knee=(sg*0.19,0.34,(zf+zh)/2+(0.06 if front else -0.08))
        foot=(sg*0.19,0.05,zf)
        p[f"leg_{i}"]=tube(hip,knee,0.085,0.06,FUR,10)+tube(knee,foot,0.058,0.045,FUR_D,10)
        p[f"paw_{i}"]=ball(sg*0.19,0.045,zf-0.05,0.07,FUR_D,sy=0.6,sz=1.35,n=10)
        cl=[]
        for dx in (-0.04,0,0.04):
            cl.append(tube((sg*0.19+dx,0.04,zf-0.13),(sg*0.19+dx,0.015,zf-0.20),0.013,0.003,C("#EFE8D2"),6))
        p[f"claws_{i}"]=sum(cl[1:],cl[0])
    tail_y = 0.45 if pose=="hurt" else 0.95
    p["tail"]=tube((0,0.82,0.62),(0.06,tail_y,0.92),0.085,0.06,FUR_D,10)+tube((0.06,tail_y,0.92),(0.10,tail_y-0.18,1.12),0.06,0.025,FUR_L,10)
    sh=[]
    for i,(dz,ln) in enumerate(((-0.30,0.34),(-0.05,0.44),(0.22,0.36),(0.45,0.26))):
        sh.append(shard(0.05*(1 if i%2 else -1),0.98,dz,ln,0.06,GLOW if i==1 else TEAL,tilt=0.35))
    p["back_shards"]=sum(sh[1:],sh[0])
    p["collar_crystal"]=shard(0,0.52,-0.62,0.20,0.05,VIO,tilt=2.9)
    return p,1.42,{"anchor_mouth":[0,round(hy-0.08,3),round(-1.20+lunge,3)],"anchor_head":[0,round(hy,3),round(-0.78+lunge,3)],
                   "anchor_back":[0,1.0,0.05],"anchor_tail":[0.08,round(tail_y,3),0.95]},0.42

def boar(pose):
    p={}; HIDE=C("#7A5C46"); HIDE_D=C("#5E4634"); HIDE_L=C("#9A7A5E")
    hy=0.52 if pose=="attack" else (0.58 if pose=="hurt" else 0.68)
    hz=-0.78 if pose=="attack" else -0.72
    p["body"]=ball(0,0.66,0.10,0.40,HIDE,sy=0.95,sz=1.55,n=15)
    p["shoulder_hump"]=ball(0,0.88,-0.28,0.32,HIDE_D,sy=0.9,sz=1.1,n=13)
    p["belly"]=ball(0,0.46,0.12,0.34,HIDE_L,sy=0.72,sz=1.45,n=13)
    p["head"]=ball(0,hy,hz,0.26,HIDE,sy=0.95,sz=1.15,n=14)
    p["snout"]=tube((0,hy-0.06,hz-0.22),(0,hy-0.09,hz-0.44),0.15,0.125,HIDE_L,12)
    p["nose_disc"]=ball(0,hy-0.09,hz-0.47,0.13,C("#A87A72"),sy=0.9,sz=0.42,n=12)
    for s,sg in (("L",-1),("R",1)):
        p[f"nostril_{s}"]=ball(sg*0.055,hy-0.08,hz-0.525,0.028,C("#4A2E28"),sz=0.5,n=8)
        p[f"tusk_{s}"]=tube((sg*0.13,hy-0.20,hz-0.34),(sg*0.20,hy-0.10,hz-0.46),0.032,0.024,C("#EFE8D2"),8)+tube((sg*0.20,hy-0.10,hz-0.46),(sg*0.21,hy+0.06,hz-0.44),0.024,0.004,C("#EFE8D2"),8)
        ear_y=hy+0.16 if pose!="hurt" else hy+0.08
        p[f"ear_{s}"]=tube((sg*0.17,ear_y,hz+0.12),(sg*0.30,ear_y+0.20,hz+0.16),0.075,0.014,HIDE_D,9,flat=0.55)
    if pose=="hurt": xeyes(p,hy+0.09,hz-0.24,0.13,0.045)
    else: eyes(p,hy+0.09,hz-0.25,0.13,0.036,C("#8C3A2E") if pose=="attack" else C("#2A1E16"))
    br=[]
    for i in range(11):
        z=-0.55+i*0.11; y=1.06-math.sin(i/10*math.pi)*0.10-(0.06 if i>7 else 0)
        br.append(tube((0,y-0.08,z),(0.02*(1 if i%2 else -1),y+0.16,z+0.05),0.045,0.008,HIDE_D,7,flat=0.5))
    p["bristles"]=sum(br[1:],br[0])
    for i,(sg,front) in enumerate(((-1,1),(1,1),(-1,0),(1,0))):
        zh=-0.38 if front else 0.48
        zf=zh+(-0.28 if pose=="attack" and front else (0.10 if pose=="attack" else 0.0))
        hip=(sg*0.22,0.52,zh); knee=(sg*0.24,0.28,(zh+zf)/2); foot=(sg*0.24,0.05,zf)
        p[f"leg_{i}"]=tube(hip,knee,0.095,0.065,HIDE,10)+tube(knee,foot,0.062,0.05,HIDE_D,10)
        p[f"hoof_{i}"]=ball(sg*0.24,0.04,zf-0.03,0.065,C("#3A2C20"),sy=0.62,sz=1.2,n=9)
    p["tail"]=tube((0,0.78,0.70),(0.10,0.92,0.86),0.03,0.022,HIDE_D,8)+tube((0.10,0.92,0.86),(0.02,1.02,0.80),0.022,0.012,HIDE_D,8)+ball(0.02,1.04,0.79,0.045,HIDE_D,sy=1.3,n=8)
    p["moss_patch"]=ball(0.24,0.92,0.28,0.14,MOSS,sy=0.35,sz=1.2,n=10)+ball(-0.20,0.98,-0.05,0.11,C("#7A8A4A"),sy=0.35,n=9)
    p["back_shard"]=shard(-0.08,1.02,0.30,0.26,0.05,TEAL,tilt=-0.3)
    if pose=="attack":
        p["dust"]=ball(-0.30,0.06,0.55,0.13,C("#C4B294"),sy=0.4,n=9)+ball(0.32,0.05,0.62,0.11,C("#B8A684"),sy=0.4,n=9)
    return p,1.24,{"anchor_snout":[0,round(hy-0.09,3),round(hz-0.47,3)],"anchor_head":[0,round(hy,3),hz],
                   "anchor_back":[0,1.05,0.1]},0.46

def sprite(pose):
    p={}; SK=C("#E8C4A8"); DRESS=C("#7FA88A"); WING=C("#9FC8B4")
    hover=0.62 if pose!="hurt" else 0.42
    lean=-0.10 if pose=="attack" else (0.06 if pose=="hurt" else 0.0)
    p["dress"]=lathe([(hover,0.20,0.17),(hover+0.20,0.135,0.115),(hover+0.42,0.115,0.10),(hover+0.58,0.145,0.12),(hover+0.64,0.07,0.06)],DRESS,15,cz=lean)
    petals=[]
    for i in range(9):
        a=2*math.pi*i/9
        petals.append(petal(0.15*math.cos(a),hover+0.10,lean+0.13*math.sin(a),a,0.26,0.062,C("#93BC9A") if i%2 else C("#6E9A78")))
    p["dress_petals"]=sum(petals[1:],petals[0])
    p["sash"]=lathe([(hover+0.40,0.122,0.107),(hover+0.47,0.12,0.105)],C("#D9A83C"),14,cz=lean)
    p["head"]=ball(0,hover+0.78,lean,0.135,SK,sy=1.12,sz=0.94,n=14)
    p["hair"]=lathe([(hover+0.72,0.15,0.14),(hover+0.86,0.145,0.135),(hover+0.97,0.09,0.085),(hover+1.00,0.02,0.02)],
                    C("#5E8A5A"),15,cz=lean+0.02,arc=(-math.pi/2+0.72,3*math.pi/2-0.72))
    p["hair_bun"]=ball(0,hover+0.98,lean+0.07,0.075,C("#6E9A66"),n=11)
    p["leaf_crown"]=petal(-0.07,hover+0.94,lean-0.03,-2.4,0.15,0.05,C("#7A9A4A"))+petal(0.07,hover+0.94,lean-0.03,-0.7,0.15,0.05,C("#8AA85E"))
    if pose=="hurt": xeyes(p,hover+0.80,lean-0.125,0.05,0.032)
    else: eyes(p,hover+0.80,lean-0.125,0.05,0.026,C("#2E5A44"))
    p["mouth"]=ball(0,hover+0.70,lean-0.12,0.02,C("#9A5A4A"),sy=0.6,sz=0.5,n=8)
    p["cheek_L"]=ball(-0.085,hover+0.73,lean-0.105,0.028,C("#D99A78"),sz=0.45,n=8)
    p["cheek_R"]=ball(0.085,hover+0.73,lean-0.105,0.028,C("#D99A78"),sz=0.45,n=8)
    wing_droop=0.30 if pose=="hurt" else (-0.12 if pose=="attack" else 0.0)
    for s,sg in (("L",-1),("R",1)):
        p[f"wing_upper_{s}"]=petal(sg*0.08,hover+0.56,lean+0.10,0 if sg>0 else math.pi,0.58+wing_droop,0.17,WING)
        p[f"wing_lower_{s}"]=petal(sg*0.07,hover+0.44,lean+0.11,0.5 if sg>0 else math.pi-0.5,0.38+wing_droop*0.8,0.10,C("#AED4BE"))
        arm_end=(sg*0.20,hover+0.30,lean-0.16) if pose!="attack" else (sg*0.13,hover+0.42,lean-0.34)
        p[f"arm_{s}"]=tube((sg*0.13,hover+0.56,lean),arm_end,0.038,0.026,SK,9)
        p[f"hand_{s}"]=ball(arm_end[0],arm_end[1],arm_end[2],0.036,SK,n=9)
        p[f"leg_{s}"]=tube((sg*0.06,hover+0.04,lean),(sg*0.09,hover-0.24,lean+0.05),0.04,0.03,SK,9)
        p[f"shoe_{s}"]=ball(sg*0.09,hover-0.27,lean+0.02,0.045,C("#6E9A66"),sy=0.7,sz=1.4,n=9)
    orb_r=0.13 if pose=="attack" else (0.055 if pose=="hurt" else 0.085)
    orb=(0,hover+0.44,lean-0.42) if pose=="attack" else (0.24,hover+0.36,lean-0.20)
    p["glow_orb"]=ball(orb[0],orb[1],orb[2],orb_r,GLOW,n=13)
    p["orb_core"]=ball(orb[0],orb[1],orb[2]-orb_r*0.55,orb_r*0.5,C("#E8FFF2"),n=10)
    sp=[]
    for i in range(7):
        a=i*2.4; rr=0.30 if pose=="attack" else 0.22
        sp.append(ball(orb[0]+rr*math.cos(a),orb[1]+rr*0.7*math.sin(a),orb[2]+0.06*math.sin(a*2),0.022,GLOW,n=7))
    p["sparkles"]=sum(sp[1:],sp[0])
    return p,hover+1.02,{"anchor_orb":[orb[0],round(orb[1],3),orb[2]],"anchor_head":[0,round(hover+0.78,3),lean],
                         "anchor_wing_L":[-0.45,round(hover+0.45,3),0.10],"anchor_wing_R":[0.45,round(hover+0.45,3),0.10]},0.30

def golem(pose):
    p={}
    lean=0.0
    p["torso"]=lathe([(0.55,0.46,0.36),(0.95,0.52,0.40),(1.35,0.50,0.39),(1.62,0.40,0.32),(1.72,0.22,0.18)],STONE,11)
    p["belly_plate"]=lathe([(0.62,0.48,0.38),(1.00,0.535,0.415),(1.30,0.515,0.40)],STONE_D,11,arc=(-math.pi/2-0.95,-math.pi/2+0.95))
    p["pelvis"]=lathe([(0.38,0.40,0.32),(0.62,0.45,0.35)],STONE_D,11)
    core_col=C("#5E7A72") if pose=="hurt" else GLOW
    p["core"]=shard(0,1.08,-0.36,0.34,0.11,core_col,tilt=0.0)
    p["core_ring"]=torus(0,1.22,-0.40,0.17,0.035,C("#B08D4E"),tilt=1.5,n=16,m=7)
    p["head"]=ball(0,1.86,-0.02,0.21,STONE_D,sy=0.92,sz=0.95,n=11)
    p["brow"]=ball(0,1.95,-0.18,0.16,STONE,sy=0.45,sz=0.55,n=10)
    p["jaw"]=ball(0,1.70,-0.12,0.14,STONE,sy=0.6,sz=0.8,n=10)
    if pose=="hurt": xeyes(p,1.88,-0.21,0.085,0.04)
    else: eyes(p,1.88,-0.215,0.085,0.034,GLOW)
    p["mouth_grille"]=sum([tube((dx,1.66,-0.24),(dx,1.74,-0.24),0.012,0.012,C("#3A362E"),6) for dx in (-0.06,-0.02,0.02,0.06)][1:],
                          tube((-0.06,1.66,-0.24),(-0.06,1.74,-0.24),0.012,0.012,C("#3A362E"),6))
    for s,sg in (("L",-1),("R",1)):
        p[f"shoulder_{s}"]=ball(sg*0.56,1.52,0,0.27,STONE,sy=0.95,n=11)
        p[f"shoulder_moss_{s}"]=ball(sg*0.56,1.74,0.02,0.19,MOSS,sy=0.38,n=10)
        if pose=="attack" and s=="R":
            elbow=(0.86,1.95,-0.18); fist=(0.78,2.42,-0.42)
        elif pose=="attack":
            elbow=(-0.80,1.05,0.18); fist=(-0.72,0.55,0.30)
        elif pose=="hurt":
            elbow=(sg*0.78,0.95,0.10); fist=(sg*0.70,0.42,0.16)
        else:
            elbow=(sg*0.82,1.08,0.02); fist=(sg*0.76,0.52,-0.06)
        p[f"arm_upper_{s}"]=tube((sg*0.56,1.48,0),elbow,0.17,0.14,STONE_D,10)
        p[f"arm_lower_{s}"]=tube(elbow,fist,0.145,0.17,STONE,10)
        p[f"fist_{s}"]=ball(fist[0],fist[1],fist[2],0.23,STONE_D,sy=0.92,sz=1.05,n=11)
        kn=[]
        for dx in (-0.11,-0.04,0.04,0.11):
            kn.append(ball(fist[0]+dx,fist[1]-0.10,fist[2]-0.17,0.062,STONE,n=8))
        p[f"knuckles_{s}"]=sum(kn[1:],kn[0])
        hip=(sg*0.24,0.55,0); knee=(sg*0.28,0.30,-0.04); foot=(sg*0.28,0.07,-0.02)
        p[f"leg_{s}"]=tube(hip,knee,0.19,0.15,STONE_D,10)+tube(knee,foot,0.15,0.13,STONE,10)
        p[f"foot_{s}"]=ball(sg*0.28,0.06,-0.10,0.17,STONE_D,sy=0.5,sz=1.35,n=10)
    sh=[]
    for i,(dx,dz,ln) in enumerate(((-0.22,0.30,0.42),(0.0,0.36,0.55),(0.24,0.28,0.38))):
        sh.append(shard(dx,1.62,dz,ln,0.085,TEAL if i!=1 else GLOW,tilt=dx*1.2))
    p["back_shards"]=sum(sh[1:],sh[0])
    p["moss_chest"]=ball(-0.34,1.42,-0.30,0.13,MOSS,sy=0.4,sz=0.6,n=9)+ball(0.36,0.86,-0.32,0.11,C("#7A8A4A"),sy=0.4,sz=0.6,n=9)
    p["vines"]=tube((-0.50,1.55,-0.18),(-0.44,1.05,-0.34),0.028,0.02,C("#5E7A3A"),7)+tube((0.48,1.50,-0.14),(0.42,1.12,-0.32),0.026,0.018,C("#6E8A44"),7)
    if pose=="hurt":
        p["rubble"]=ball(0.55,0.05,-0.35,0.12,STONE_D,sy=0.55,n=9)+ball(-0.48,0.04,0.30,0.09,STONE,sy=0.55,n=8)
        p["crack"]=tube((-0.10,1.55,-0.41),(0.02,1.30,-0.43),0.014,0.014,C("#3A362E"),6)+tube((0.02,1.30,-0.43),(-0.06,1.08,-0.42),0.014,0.010,C("#3A362E"),6)
    h=2.62 if pose=="attack" else 2.18
    return p,h,{"anchor_core":[0,1.22,-0.40],"anchor_head":[0,1.86,-0.02],
                "anchor_fist_R":[0.78,2.42,-0.42] if pose=="attack" else [0.76,0.52,-0.06],
                "anchor_fist_L":[-0.76,0.52,-0.06]},0.62

def cultist(pose):
    p={}
    hunch=0.10 if pose=="hurt" else 0.0
    p["robe"]=lathe([(0.04,0.36,0.30),(0.45,0.28,0.235),(0.90,0.215,0.18),(1.20,0.21,0.175),(1.42-hunch,0.24,0.19),(1.50-hunch,0.12,0.10)],VIO_D,16,cz=-hunch*0.6)
    petals=[]
    for i in range(10):
        a=2*math.pi*i/10
        petals.append(petal(0.28*math.cos(a),0.30,0.24*math.sin(a),a,0.30,0.075,VIO if i%2 else C("#55407A")))
    p["robe_petals"]=sum(petals[1:],petals[0])
    p["robe_front"]=lathe([(0.30,0.31,0.26),(0.85,0.235,0.20),(1.38-hunch,0.255,0.205)],VIO,16,arc=(-math.pi/2-0.55,-math.pi/2+0.55),cz=-hunch*0.6)
    p["sash"]=lathe([(1.02-hunch*0.5,0.228,0.192),(1.10-hunch*0.5,0.224,0.188)],C("#B08D4E"),15)
    p["folds"]=folds(0.14,1.32-hunch,0.345,0.235,C("#3A2A52"),8,span=2.2)
    hy=1.60-hunch; hz=-hunch*0.9
    p["hood"]=lathe([(hy-0.22,0.20,0.18),(hy-0.02,0.185,0.17),(hy+0.16,0.14,0.13),(hy+0.24,0.05,0.05)],VIO_D,16,cz=hz+0.02,arc=(-math.pi/2+0.62,3*math.pi/2-0.62))
    p["hood_peak"]=tube((0,hy+0.20,hz+0.06),(0,hy+0.34,hz+0.20),0.07,0.012,VIO_D,10,flat=0.7)
    p["mask"]=ball(0,hy,hz-0.045,0.125,C("#E4DCC8"),sy=1.22,sz=0.72,n=14)
    if pose=="hurt": xeyes(p,hy+0.035,hz-0.135,0.048,0.03)
    else: eyes(p,hy+0.035,hz-0.135,0.048,0.024,GLOW if pose=="attack" else VIO)
    p["mask_mouth"]=ball(0,hy-0.085,hz-0.125,0.026,C("#46335F"),sy=1.5,sz=0.45,n=9)
    p["mask_gem"]=ball(0,hy+0.13,hz-0.115,0.026,GLOW,n=9)
    p["mask_trim"]=torus(0,hy,hz-0.10,0.115,0.012,C("#D9A83C"),tilt=1.52,n=18,m=6)
    staff_x=0.34
    if pose=="attack":
        hand_r=(staff_x,1.55,-0.28); staff_bot=(staff_x+0.10,0.55,-0.05); staff_top=(staff_x-0.04,2.05,-0.38)
        hand_l=(-0.30,1.30,-0.30)
    elif pose=="hurt":
        hand_r=(staff_x,0.95,-0.18); staff_bot=(staff_x+0.16,0.02,0.05); staff_top=(staff_x-0.02,1.62,-0.30)
        hand_l=(-0.26,0.95,-0.12)
    else:
        hand_r=(staff_x,1.18,-0.20); staff_bot=(staff_x+0.06,0.02,-0.02); staff_top=(staff_x-0.02,1.92,-0.26)
        hand_l=(-0.28,1.02,-0.14)
    for s,sg,hand in (("L",-1,hand_l),("R",1,hand_r)):
        sh=(sg*0.22,1.40-hunch,hz)
        el=(sg*0.34,(sh[1]+hand[1])/2-0.06,(sh[2]+hand[2])/2)
        p[f"arm_{s}"]=tube(sh,el,0.075,0.06,VIO_D,10)+tube(el,hand,0.058,0.045,VIO,10)
        p[f"sleeve_cuff_{s}"]=ball(el[0]+(hand[0]-el[0])*0.55,el[1]+(hand[1]-el[1])*0.55,el[2]+(hand[2]-el[2])*0.55,0.075,C("#B08D4E"),n=10)
        p[f"hand_{s}"]=ball(hand[0],hand[1],hand[2],0.045,C("#3A2E2A"),sy=1.2,n=10)
    p["staff"]=tube(staff_bot,staff_top,0.028,0.022,C("#4A3423"),9)
    p["staff_crystal"]=shard(staff_top[0],staff_top[1]-0.04,staff_top[2],0.34 if pose=="attack" else 0.26,0.065,GLOW,tilt=-0.15)
    p["staff_claws"]=tube((staff_top[0]-0.07,staff_top[1]-0.10,staff_top[2]),(staff_top[0]-0.03,staff_top[1]+0.08,staff_top[2]),0.018,0.006,C("#B08D4E"),7)+tube((staff_top[0]+0.07,staff_top[1]-0.10,staff_top[2]),(staff_top[0]+0.03,staff_top[1]+0.08,staff_top[2]),0.018,0.006,C("#B08D4E"),7)
    if pose=="attack":
        sp=[ball(staff_top[0]+0.22*math.cos(i*2.2),staff_top[1]+0.18+0.16*math.sin(i*2.2),staff_top[2],0.026,GLOW,n=7) for i in range(6)]
        p["cast_sparkles"]=sum(sp[1:],sp[0])
    p["pendant"]=ball(0,1.28-hunch,-0.20-hunch*0.5,0.038,GLOW,sy=1.35,sz=0.55,n=10)
    p["boots"]=ball(-0.12,0.05,-0.24,0.07,C("#33241A"),sy=0.65,sz=1.5,n=9)+ball(0.12,0.05,-0.24,0.07,C("#33241A"),sy=0.65,sz=1.5,n=9)
    h=max(hy+0.36,staff_top[1]+0.30)
    return p,h,{"anchor_staff_top":[staff_top[0],round(staff_top[1]+0.15,3),staff_top[2]],
                "anchor_head":[0,round(hy,3),round(hz,3)],"anchor_hand_R":list(hand_r),"anchor_hand_L":list(hand_l)},0.34

MOBS=[("slime",slime),("wolf",wolf),("boar",boar),("sprite",sprite),("golem",golem),("cultist",cultist)]
POSES=("walk1","walk2","attack_windup","attack_strike")
def xform(parts,fn):
    return {k:[(tuple(fn(v) for v in vs),c) for vs,c in tris] for k,tris in parts.items()}
def derive(name,fn,pose):
    base="attack" if pose=="attack_strike" else "idle"
    parts,h,anchors,colr=fn(base)
    phase=1 if pose=="walk1" else -1
    def move(pname,v):
        x,y,z=v
        if pose in ("walk1","walk2"):
            bob=0.045 if pose=="walk1" else 0.0
            # alternating limbs: leg/arm/wing/paw/hoof/shoe by suffix parity
            limb=any(t in pname for t in ("leg","arm","paw","hoof","shoe","claw","wing","hand"))
            if limb:
                side=1
                if pname.endswith(("_0","_2","_L")): side=1
                elif pname.endswith(("_1","_3","_R")): side=-1
                amt=phase*side
                # swing proportional to distance below body (feet move most)
                w=max(0.0,min(1.0,(1.1-y)/1.1))
                z-=amt*0.22*w; y+=max(0,amt)*0.07*w
                if "wing" in pname: y+=phase*0.10; x*=1+phase*0.08
            else:
                y+=bob; z-=0.03
                if name=="slime": y*=1.08 if pose=="walk1" else 0.88; x*=0.94 if pose=="walk1" else 1.08
                if "tail" in pname: x+=phase*0.08
                if "head" in pname or "snout" in pname or "hood" in pname or "mask" in pname: z-=0.05; y-=0.02
            return (x,y,z)
        if pose=="attack_windup":
            # coil back/up, limbs drawn back
            y+=0.04; z+=0.10
            if any(t in pname for t in ("arm","hand","staff","wing","head","snout","jaw")): z+=0.12; y+=0.08
            if name=="slime": y*=0.82; x*=1.12
            if name=="golem" and pname in ("arm_R","arm_upper_R","arm_lower_R","fist_R","knuckles_R"): y+=0.55; z+=0.15
            return (x,y,z)
        # attack_strike: lunge forward/down from attack base
        z-=0.16; y-=0.03
        if any(t in pname for t in ("arm","hand","staff","head","snout","jaw","mouth","orb")): z-=0.14
        if name=="slime": y*=1.12
        return (x,max(y,0.005),z)
    parts={k:[(tuple(move(k,v) for v in vs),c) for vs,c in tris] for k,tris in parts.items()}
    # dust puffs at feet for walk/strike (organic, not slab)
    if pose!="attack_windup":
        dust=[]
        for dx,dz,r in [(-0.35,0.35,0.11),(0.38,0.42,0.09),(0.0,0.55,0.08)]:
            dust.append(ball(dx*colr*2.2,0.035,dz,r,C("#C4B294"),sy=0.35,n=9))
        parts["dust_puffs"]=sum(dust[1:],dust[0])
    anchors=dict(anchors); anchors["anchor_ground"]=[0,0,0]
    return parts,h+0.05,anchors,colr
built={}
for name,fn in MOBS:
    for pose in POSES:
        built[f"{name}_{pose}"]=derive(name,fn,pose)

def write_glb(path,name,parts,height,anchors,colr):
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
    col_h=max(0.3,height-0.15)
    root.append(add_mesh("COL_capsule",lathe([(0,colr,colr),(col_h,colr*0.92,colr*0.92)],C("#FF00FF"),14),
                         {"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_ch1mobwalk1.py manual/python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
      "nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],
      "materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.95},"doubleSided":True}],
      "extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True,"keyframe_mesh_only":True,"rig":False}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)

stats={}; anchors_all={}
for name,(parts,h,anchors,colr) in built.items():
    write_glb(os.path.join(OUT,name+".glb"),name,parts,h,anchors,colr)
    anchors_all[name]=anchors
    stats[name]={"height_m":round(h,3),"parts":len(parts),"tris":sum(len(t) for t in parts.values()),
                 "col_radius_m":colr,"part_names":list(parts)}
    print(name,round(h,2),stats[name]["tris"])

# LOD1 (every-2nd-tri decimation, untested) + COL proxy GLBs
for name,(parts,h,anchors,colr) in list(built.items()):
    lod={k:(tris[::2] if len(tris)>4 else tris) for k,tris in parts.items()}
    write_glb(os.path.join(OUT,name+"_LOD1.glb"),name+"_LOD1",lod,h,anchors,colr)
    col_h=max(0.3,h-0.15)
    write_glb(os.path.join(OUT,"COL_"+name+".glb"),"COL_"+name,{"COL_capsule":lathe([(0,colr,colr),(col_h,colr*0.92,colr*0.92)],C("#FF00FF"),10)},h,{"anchor_ground":[0,0,0]},colr)
    stats[name]["lod1_tris"]=sum(len(t) for t in lod.values())

# ---- Briarford outskirts backdrop + painter-sorted proof ----
def backdrop(d,W,H,gy,night):
    def cc(h): return tuple(int(v*255) for v in C(h))
    d.rectangle([0,0,W,H],fill=cc("#263650" if night else "#C3CFB8"))
    if night:
        random.seed(3)
        for _ in range(70): d.point((random.uniform(0,W),random.uniform(0,95)),fill=cc("#E8E4D2"))
        d.ellipse([424,12,452,40],fill=cc("#EFE8D2"))
    # distant tree line + hills (organic ellipses, no slab)
    for tx,rr in [(30,58),(105,72),(185,55),(300,66),(390,58),(462,70)]:
        d.ellipse([tx-rr,gy-78-rr*0.4,tx+rr,gy-30],fill=cc("#2E3E2A" if night else "#66713C"))
    d.polygon([(0,gy),(W,gy-26),(W,H),(0,H)],fill=cc("#35422E" if night else "#7C7E24"))
    random.seed(7)
    for _ in range(150):
        x=random.uniform(0,W); y=random.uniform(gy-20,H-2); r=random.uniform(3,13)
        d.ellipse([x-r,y-r*0.3,x+r,y+r*0.3],fill=cc("#46543A" if night else random.choice(["#8A8C30","#6B6E1E","#84862E","#757A28"])))
    # bent dirt path from Briarford gate side
    d.polygon([(150,H),(218,gy-18),(286,gy-22),(360,H)],fill=cc("#5A4E3E" if night else "#A08A66"))
    random.seed(11)
    for _ in range(130):
        t=random.random(); y=gy-20+t*(H-gy+18); cx=252+16*math.sin(t*2.4); half=34+t*72
        x=cx+random.uniform(-half,half); r=random.uniform(2.5,5.5)*(0.6+t)
        d.ellipse([x-r,y-r*0.38,x+r,y+r*0.38],fill=cc(random.choice(["#6A5C4A","#7A6A54"] if night else ["#B09A74","#8E7A58","#BAA67E"])))
    # Briarford houses behind fence, left + right (shingle/timber/stone/lit windows)
    for hx,hs,wall,roof in [(4,0.92,"#97755A","#65584C"),(386,1.0,"#86684E","#5C4E44")]:
        base=gy-6; hw=88*hs; hh=66*hs
        d.rectangle([hx,base-13*hs,hx+hw,base],fill=cc("#6E6A5E" if not night else "#4A463E"))
        d.rectangle([hx,base-hh,hx+hw,base-11*hs],fill=cc(wall if not night else "#5E4A3A"))
        for tx in (hx+4,hx+hw/2-2,hx+hw-8): d.rectangle([tx,base-hh,tx+4,base-11*hs],fill=cc("#4F3826"))
        d.polygon([(hx-8,base-hh),(hx+hw/2,base-hh-40*hs),(hx+hw+8,base-hh)],fill=cc(roof if not night else "#443C36"))
        for i in range(4):
            yy=base-hh-(7+i*9)*hs; inset=(7+i*9)*hs
            d.line([(hx-4+inset,yy),(hx+hw+4-inset,yy)],fill=cc("#4F463E"),width=2)
        d.rectangle([hx+hw*0.40,base-36*hs,hx+hw*0.60,base],fill=cc("#4F2913"))
        wc="#F0BE62" if night else "#E8DDBE"
        for wx in (hx+hw*0.13,hx+hw*0.70):
            d.rectangle([wx,base-53*hs,wx+13*hs,base-40*hs],fill=cc(wc))
            d.line([(wx+6*hs,base-53*hs),(wx+6*hs,base-40*hs)],fill=cc("#4F3826"),width=1)
    # fence runs + gate posts + signpost
    for x0,x1 in [(8,150),(338,472)]:
        for fx in range(x0,x1,16): d.rectangle([fx,gy-20,fx+4,gy-3],fill=cc("#6B4A2E" if not night else "#4A3423"))
        d.rectangle([x0,gy-16,x1,gy-13],fill=cc("#6B4A2E" if not night else "#4A3423"))
    d.rectangle([196,gy-58,200,gy-8],fill=cc("#5C4030"))
    d.polygon([(198,gy-58),(232,gy-52),(198,gy-44)],fill=cc("#8A653E" if not night else "#5C4630"))
    d.polygon([(198,gy-42),(170,gy-36),(198,gy-29)],fill=cc("#7A5C3E" if not night else "#54402C"))
    # lamps, trees, bushes, rocks, grass tufts, crates
    for lx in (158,326):
        d.rectangle([lx,gy-54,lx+3,gy],fill=cc("#3A3230"))
        d.ellipse([lx-7,gy-68,lx+10,gy-51],fill=cc("#F0BE62" if night else "#E8DDBE"))
        if night: d.ellipse([lx-27,gy-84,lx+30,gy-38],outline=cc("#8A6E30"))
    for tx,ts in [(122,0.85),(362,0.95)]:
        d.rectangle([tx-3,gy-40*ts,tx+3,gy],fill=cc("#5C4030"))
        for dx,dy,rr in [(0,-74,33),(-23,-55,22),(23,-55,22),(0,-45,26)]:
            d.ellipse([tx+(dx-rr)*ts,gy+(dy-rr*0.82)*ts,tx+(dx+rr)*ts,gy+(dy+rr*0.82)*ts],fill=cc("#4E6136" if not night else "#31402A"))
    for bx in (52,140,312,428):
        d.ellipse([bx-18,gy-16,bx+18,gy+2],fill=cc("#55663A" if not night else "#36452E"))
    random.seed(21)
    for _ in range(46):
        x=random.uniform(4,W-4); y=random.uniform(gy-6,H-4); s=random.uniform(3,7)
        d.line([(x,y),(x-s*0.5,y-s)],fill=cc("#8AA85E" if not night else "#46543A"),width=1)
        d.line([(x,y),(x+s*0.5,y-s*0.85)],fill=cc("#7A9A4A" if not night else "#3E4C34"),width=1)
    for rx,ry,rr in [(96,gy+16,13),(398,gy+22,16),(452,gy+8,10)]:
        d.ellipse([rx-rr,ry-rr*0.55,rx+rr,ry+rr*0.4],fill=cc("#8A8474" if not night else "#55524A"))
    for cx,cy in [(112,gy-14),(356,gy-12)]:
        d.rectangle([cx,cy-15,cx+17,cy],fill=cc("#9A7A4E" if not night else "#6B5638"))
        d.line([(cx,cy-15),(cx+17,cy)],fill=cc("#6B4A2E"),width=1)

def render(placements,path,night=False,backdrop_on=True):
    W,H,gy=480,270,240
    img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img)
    if backdrop_on: backdrop(d,W,H,gy,night)
    else: d.rectangle([0,0,W,H],fill=tuple(int(v*255) for v in C("#E8E2D2")))
    yaw=math.radians(-22); polys=[]
    for name,ox,oz,scale in placements:
        parts,h,anchors,colr=built[name]
        sx=240+(ox*math.cos(yaw)-oz*math.sin(yaw))*scale; sy=gy+(ox*math.sin(yaw)+oz*math.cos(yaw))*scale*0.32
        d.ellipse([sx-colr*scale,sy-4,sx+colr*scale,sy+5],fill=tuple(int(v*255) for v in C("#2A3624" if night else "#5E6018")))
        for pname,tris in parts.items():
            for vs,c in tris:
                pts=[];depth=0
                for x,y,z in vs:
                    X=x+ox; Z=z+oz
                    rx=X*math.cos(yaw)-Z*math.sin(yaw); rz=X*math.sin(yaw)+Z*math.cos(yaw)
                    pts.append((240+rx*scale,gy-y*scale+rz*scale*0.32)); depth+=rz
                (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=vs
                ux,uy,uz=x2-x1,y2-y1,z2-z1; vx,vy,vz=x3-x1,y3-y1,z3-z1
                nx,ny,nz=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx; nl=math.sqrt(nx*nx+ny*ny+nz*nz) or 1
                li=0.72+0.28*max(0,(nx*0.4+ny*0.75-nz*0.5)/nl)
                if night: li*=0.62
                polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys: d.polygon(pts,fill=col)
    img.save(path); return img

scene=[("golem_walk1",-3.15,-0.85,50),("wolf_attack_strike",-1.75,0.45,60),
       ("slime_walk2",-0.45,0.85,66),("boar_attack_windup",0.95,0.40,58),
       ("sprite_walk1",2.05,-0.35,56),("cultist_attack_strike",3.25,-0.75,52),
       ("slime_attack_strike",-0.15,-0.75,54),("wolf_walk2",1.85,0.85,54)]
render(scene,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,os.path.join(OUT,"proof_scene_480x270_night.png"),night=True)

# preview sheet: 6 mobs x 3 poses, labelled
sheet=Image.new("RGB",(960,1080),tuple(int(v*255) for v in C("#E8E2D2"))); sd=ImageDraw.Draw(sheet)
for row,pose in enumerate(POSES):
    for i,(name,_) in enumerate(MOBS):
        cell=render([(f"{name}_{pose}",0,0,70 if name=="golem" else 84)],os.path.join(OUT,"_cell.png"),backdrop_on=False)
        sheet.paste(cell.crop((140,8,340,270)).resize((152,248),Image.NEAREST),(i*160+4,row*270+2))
        sd.text((i*160+8,row*270+252),f"{name} {pose}",fill=(40,30,20))
sheet.save(os.path.join(OUT,"preview_sheet.png")); os.remove(os.path.join(OUT,"_cell.png"))

json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(anchors_all,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"asset":n,"x":x,"z":z,"scale_px_per_m":s} for n,x,z,s in scene],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)

for name in built:
    data=open(os.path.join(OUT,name+".glb"),"rb").read()
    magic,ver,ln=struct.unpack("<III",data[:12]); assert magic==0x46546C67 and ln==len(data),name
    jl,jt=struct.unpack("<II",data[12:20]); g=json.loads(data[20:20+jl])
    assert any(n["name"]=="COL_capsule" for n in g["nodes"]),name
    assert any(n["name"].startswith("anchor_") for n in g["nodes"]),name
print("GLB re-parse OK visual",len(built),"total glb",len([f for f in os.listdir(OUT) if f.endswith(".glb")]))
