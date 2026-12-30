#!/usr/bin/env python3
"""M2 ch1boss1: Chapter1 boss/elite refine — crystal golem + cultist leader,
idle/attack/hurt/telegraph keyframe meshes as separate GLBs (no rig/animation
claim). Not blocky/grey: lathe/ball/tube/petal tapered forms, muted Cainos
stone/violet + corruption teal crystal, crown/mitre silhouettes, telegraph
ground rings. Scaffold primitives adapted from m2_cast3.py; eyes/shard,
backdrop/render/write_glb adapted from m2_mobch1.py (definition exec only).
Manual/Python (not Marmor/Blender), vertex colours flat, metres +Y base y=0
facing -Z. Candidate only."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2ch1boss1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_cast3.py")).read()
exec(src.split("CHARS=[")[0].replace('OUT=os.path.join(WS,"m2cast3")','OUT=OUT'))
mob=open(os.path.join(WS,"m2_mobch1.py")).read()
exec(mob.split("def eyes")[1].join(["def eyes",""]).split("\ndef slime")[0])
exec("def backdrop"+mob.split("def backdrop")[1].split("\nscene=[")[0])
exec("def write_glb"+mob.split("def write_glb")[1].split("\nstats={}")[0].replace("m2_mobch1.py","m2_ch1boss1.py"))

TEAL=C("#5FA88F"); TEAL_D=C("#3E7A66"); GLOW=C("#8FE0C8"); VIO=C("#6B4E9E"); VIO_D=C("#46335F")
STONE=C("#8A8474"); STONE_D=C("#6E6858"); MOSS=C("#6E7A3E"); GOLD=C("#B08D4E")

def ring(p,R,col,col2,nsh=8):
    p["telegraph_ring"]=torus(0,0.045,0,R,0.05,col,tilt=0.0,n=36,m=7)
    p["telegraph_ring_inner"]=torus(0,0.035,0,R*0.72,0.032,col2,tilt=0.0,n=32,m=6)
    sh=[]
    for i in range(nsh):
        a=2*math.pi*i/nsh+0.2
        sh.append(shard(R*math.cos(a),0.02,R*math.sin(a),0.30,0.055,col if i%2 else col2,tilt=math.cos(a)*0.35))
    p["telegraph_shards"]=sum(sh[1:],sh[0])

def golem_boss(pose):
    p={}
    drop=0.16 if pose=="hurt" else 0.0
    p["torso"]=lathe([(0.70,0.58,0.45),(1.20,0.66,0.50),(1.72,0.63,0.48),(2.02-drop,0.50,0.39),(2.14-drop,0.27,0.21)],STONE,12)
    p["belly_plate"]=lathe([(0.78,0.60,0.47),(1.28,0.675,0.515),(1.66,0.645,0.495)],STONE_D,12,arc=(-math.pi/2-0.95,-math.pi/2+0.95))
    p["pelvis"]=lathe([(0.46,0.50,0.40),(0.78,0.56,0.44)],STONE_D,12)
    p["belt_crystals"]=sum([shard(dx,0.82,-0.44,0.22,0.05,TEAL,tilt=dx*0.8) for dx in (-0.30,-0.10,0.10,0.30)][1:],
                           shard(-0.30,0.82,-0.44,0.22,0.05,TEAL,tilt=-0.24))
    core_col=C("#5E7A72") if pose=="hurt" else GLOW
    p["core"]=shard(0,1.30,-0.46,0.48,0.15,core_col,tilt=0.0)
    p["core_side_L"]=shard(-0.20,1.34,-0.44,0.30,0.085,TEAL,tilt=-0.5)
    p["core_side_R"]=shard(0.20,1.34,-0.44,0.30,0.085,TEAL,tilt=0.5)
    p["core_ring"]=torus(0,1.52,-0.50,0.24,0.045,GOLD,tilt=1.5,n=20,m=7)
    hy=2.32-drop
    p["head"]=ball(0,hy,-0.04,0.26,STONE_D,sy=0.92,sz=0.95,n=12)
    p["brow"]=ball(0,hy+0.11,-0.22,0.20,STONE,sy=0.45,sz=0.55,n=11)
    p["jaw"]=ball(0,hy-0.20,-0.15,0.175,STONE,sy=0.6,sz=0.8,n=11)
    if pose=="hurt": xeyes(p,hy+0.02,-0.26,0.105,0.05)
    else: eyes(p,hy+0.02,-0.265,0.105,0.042,GLOW)
    p["mouth_grille"]=sum([tube((dx,hy-0.26,-0.30),(dx,hy-0.16,-0.30),0.015,0.015,C("#3A362E"),6) for dx in (-0.075,-0.025,0.025,0.075)][1:],
                          tube((-0.075,hy-0.26,-0.30),(-0.075,hy-0.16,-0.30),0.015,0.015,C("#3A362E"),6))
    crown=[]
    for i,(dx,ln) in enumerate(((-0.26,0.42),(-0.13,0.58),(0.0,0.70),(0.13,0.58),(0.26,0.42))):
        crown.append(shard(dx,hy+0.16,0.06,ln,0.085,GLOW if i==2 else TEAL,tilt=dx*1.6))
    p["crown_shards"]=sum(crown[1:],crown[0])
    for s,sg in (("L",-1),("R",1)):
        p[f"shoulder_{s}"]=ball(sg*0.72,1.92-drop,0,0.34,STONE,sy=0.95,n=12)
        p[f"shoulder_moss_{s}"]=ball(sg*0.72,2.20-drop,0.03,0.24,MOSS,sy=0.38,n=11)
        sc=[shard(sg*0.72+dx,2.14-drop,0.10,ln,0.07,TEAL if i else GLOW,tilt=sg*0.45+dx)
            for i,(dx,ln) in enumerate(((-0.14,0.34),(0.02,0.48),(0.16,0.30)))]
        p[f"shoulder_crystals_{s}"]=sum(sc[1:],sc[0])
        if pose=="telegraph":
            elbow=(sg*1.05,2.45,-0.15); fist=(sg*0.92,3.05,-0.35)
        elif pose=="attack" and s=="R":
            elbow=(1.02,1.55,-0.55); fist=(0.88,0.42,-1.05)
        elif pose=="attack":
            elbow=(-1.00,1.30,0.22); fist=(-0.90,0.68,0.36)
        elif pose=="hurt":
            elbow=(sg*0.98,1.15,0.12); fist=(sg*0.88,0.50,0.20)
        else:
            elbow=(sg*1.03,1.35,0.02); fist=(sg*0.95,0.64,-0.08)
        p[f"arm_upper_{s}"]=tube((sg*0.72,1.86-drop,0),elbow,0.21,0.175,STONE_D,11)
        p[f"arm_lower_{s}"]=tube(elbow,fist,0.18,0.21,STONE,11)
        p[f"fist_{s}"]=ball(fist[0],fist[1],fist[2],0.29,STONE_D,sy=0.92,sz=1.05,n=12)
        kn=[ball(fist[0]+dx,fist[1]-0.13,fist[2]-0.21,0.078,STONE,n=9) for dx in (-0.14,-0.05,0.05,0.14)]
        p[f"knuckles_{s}"]=sum(kn[1:],kn[0])
        p[f"forearm_blade_{s}"]=shard(elbow[0]+sg*0.10,elbow[1]+0.05,elbow[2]+0.10,0.44,0.07,TEAL,tilt=sg*0.9)
        hip=(sg*0.30,0.68,0); knee=(sg*0.35,0.37,-0.05); foot=(sg*0.35,0.09,-0.03)
        p[f"leg_{s}"]=tube(hip,knee,0.24,0.19,STONE_D,11)+tube(knee,foot,0.19,0.16,STONE,11)
        p[f"foot_{s}"]=ball(sg*0.35,0.07,-0.13,0.21,STONE_D,sy=0.5,sz=1.35,n=11)
        toes=[ball(sg*0.35+dx,0.05,-0.36,0.065,STONE,n=8) for dx in (-0.11,0,0.11)]
        p[f"toes_{s}"]=sum(toes[1:],toes[0])
    sh=[shard(dx,2.02-drop,dz,ln,0.105,TEAL if i!=1 else GLOW,tilt=dx*1.2)
        for i,(dx,dz,ln) in enumerate(((-0.28,0.38,0.55),(0.0,0.45,0.72),(0.30,0.35,0.48)))]
    p["back_shards"]=sum(sh[1:],sh[0])
    p["moss_chest"]=ball(-0.42,1.78-drop,-0.38,0.16,MOSS,sy=0.4,sz=0.6,n=10)+ball(0.45,1.05,-0.40,0.14,C("#7A8A4A"),sy=0.4,sz=0.6,n=10)
    p["vines"]=tube((-0.62,1.95-drop,-0.22),(-0.55,1.30,-0.42),0.034,0.024,C("#5E7A3A"),7)+tube((0.60,1.88-drop,-0.18),(0.52,1.40,-0.40),0.032,0.022,C("#6E8A44"),7)
    if pose=="telegraph":
        ring(p,1.30,GLOW,VIO,10)
    if pose=="attack":
        cr=[]
        for a in (-0.9,-0.45,0.0,0.45,0.9):
            cr.append(tube((0.88,0.03,-1.05),(0.88+math.sin(a)*0.85,0.03,-1.05-math.cos(a)*0.85),0.035,0.012,TEAL_D,6))
            cr.append(shard(0.88+math.sin(a)*0.55,0.02,-1.05-math.cos(a)*0.55,0.34,0.06,GLOW,tilt=a*0.9))
        p["slam_cracks_shards"]=sum(cr[1:],cr[0])
        p["dust"]=ball(0.45,0.08,-0.85,0.17,C("#C4B294"),sy=0.4,n=10)+ball(1.28,0.07,-0.95,0.14,C("#B8A684"),sy=0.4,n=10)
    if pose=="hurt":
        p["rubble"]=ball(0.70,0.06,-0.45,0.15,STONE_D,sy=0.55,n=10)+ball(-0.62,0.05,0.38,0.11,STONE,sy=0.55,n=9)+ball(0.30,0.04,-0.70,0.09,TEAL_D,sy=0.55,n=8)
        p["crack"]=tube((-0.12,1.95-drop,-0.50),(0.03,1.65,-0.53),0.017,0.017,C("#3A362E"),6)+tube((0.03,1.65,-0.53),(-0.07,1.35,-0.52),0.017,0.012,C("#3A362E"),6)
    h={"idle":3.05,"attack":3.05,"hurt":2.85,"telegraph":3.35}[pose]
    fist_r={"idle":[0.95,0.64,-0.08],"attack":[0.88,0.42,-1.05],"hurt":[0.88,0.50,0.20],"telegraph":[0.92,3.05,-0.35]}[pose]
    return p,h,{"anchor_core":[0,1.52,-0.50],"anchor_head":[0,round(hy,3),-0.04],
                "anchor_fist_R":fist_r,"anchor_crown":[0,round(hy+0.70,3),0.06],
                "anchor_telegraph_centre":[0,0.05,0]},0.78

def cultist_leader(pose):
    p={}
    hunch=0.14 if pose=="hurt" else 0.0
    p["robe"]=lathe([(0.04,0.44,0.37),(0.55,0.34,0.29),(1.10,0.26,0.22),(1.48,0.255,0.215),(1.74-hunch,0.30,0.24),(1.84-hunch,0.15,0.12)],VIO_D,17,cz=-hunch*0.6)
    petals=[petal(0.34*math.cos(2*math.pi*i/12),0.38,0.29*math.sin(2*math.pi*i/12),2*math.pi*i/12,0.38,0.09,VIO if i%2 else C("#55407A")) for i in range(12)]
    p["robe_petals"]=sum(petals[1:],petals[0])
    cape=[petal(0.26*math.cos(a),1.72-hunch,0.16+0.10*math.sin(a),a,0.95,0.13,VIO_D if i%2 else C("#3A2A52"))
          for i,a in enumerate((0.35,0.85,1.35,1.85,2.35,2.80))]
    p["cape_petals"]=sum(cape[1:],cape[0])
    p["robe_front"]=lathe([(0.36,0.38,0.32),(1.05,0.285,0.24),(1.70-hunch,0.315,0.255)],VIO,17,arc=(-math.pi/2-0.55,-math.pi/2+0.55),cz=-hunch*0.6)
    p["sash"]=lathe([(1.26-hunch*0.5,0.278,0.235),(1.36-hunch*0.5,0.273,0.23)],GOLD,16)
    p["folds"]=folds(0.16,1.62-hunch,0.425,0.29,C("#3A2A52"),9,span=2.2)
    hy=1.96-hunch; hz=-hunch*0.9
    p["mitre"]=lathe([(hy-0.24,0.24,0.215),(hy+0.02,0.215,0.195),(hy+0.30,0.155,0.14),(hy+0.52,0.045,0.04)],VIO_D,17,cz=hz+0.03,arc=(-math.pi/2+0.60,3*math.pi/2-0.60))
    p["mitre_band"]=torus(0,hy+0.16,hz-0.02,0.175,0.028,GOLD,tilt=0.25,n=20,m=7)
    p["mitre_gem"]=ball(0,hy+0.30,hz-0.16,0.045,GLOW,sy=1.4,sz=0.6,n=10)
    p["hood_peak"]=tube((0,hy+0.46,hz+0.08),(0,hy+0.62,hz+0.26),0.06,0.010,VIO_D,10,flat=0.7)
    p["mask"]=ball(0,hy,hz-0.055,0.15,C("#E4DCC8"),sy=1.25,sz=0.72,n=15)
    if pose=="hurt": xeyes(p,hy+0.04,hz-0.165,0.058,0.036)
    else: eyes(p,hy+0.04,hz-0.165,0.058,0.029,GLOW if pose in("attack","telegraph") else VIO)
    p["mask_mouth"]=ball(0,hy-0.105,hz-0.15,0.031,C("#46335F"),sy=1.5,sz=0.45,n=9)
    p["mask_trim"]=torus(0,hy,hz-0.12,0.14,0.015,C("#D9A83C"),tilt=1.52,n=20,m=6)
    for s,sg in (("L",-1),("R",1)):
        p[f"pauldron_{s}"]=ball(sg*0.30,1.72-hunch,hz,0.135,GOLD,sy=0.8,n=12)
        p[f"pauldron_gem_{s}"]=ball(sg*0.30,1.76-hunch,hz-0.10,0.04,GLOW,n=9)
    staff_x=0.42
    if pose=="attack":
        hand_r=(staff_x,1.92,-0.34); staff_bot=(staff_x+0.12,0.70,-0.06); staff_top=(staff_x-0.05,2.52,-0.46)
        hand_l=(-0.37,1.60,-0.37)
    elif pose=="telegraph":
        hand_r=(0.16,1.45,-0.52); staff_bot=(0.0,0.02,-0.62); staff_top=(0.0,2.30,-0.62)
        hand_l=(-0.16,1.28,-0.52); staff_x=0.0
    elif pose=="hurt":
        hand_r=(staff_x,1.12,-0.22); staff_bot=(staff_x+0.22,0.02,0.08); staff_top=(staff_x-0.04,1.98,-0.36)
        hand_l=(-0.32,1.14,-0.15)
    else:
        hand_r=(staff_x,1.45,-0.25); staff_bot=(staff_x+0.07,0.02,-0.03); staff_top=(staff_x-0.03,2.38,-0.32)
        hand_l=(-0.35,1.26,-0.18)
    for s,sg,hand in (("L",-1,hand_l),("R",1,hand_r)):
        sh=(sg*0.27,1.70-hunch,hz)
        el=(sg*0.42,(sh[1]+hand[1])/2-0.07,(sh[2]+hand[2])/2)
        p[f"arm_{s}"]=tube(sh,el,0.09,0.072,VIO_D,11)+tube(el,hand,0.07,0.054,VIO,11)
        p[f"sleeve_cuff_{s}"]=ball(el[0]+(hand[0]-el[0])*0.55,el[1]+(hand[1]-el[1])*0.55,el[2]+(hand[2]-el[2])*0.55,0.09,GOLD,n=11)
        p[f"hand_{s}"]=ball(hand[0],hand[1],hand[2],0.054,C("#3A2E2A"),sy=1.2,n=10)
    p["staff"]=tube(staff_bot,staff_top,0.034,0.027,C("#4A3423"),10)
    big=0.44 if pose in("attack","telegraph") else 0.34
    p["staff_crystal"]=shard(staff_top[0],staff_top[1]-0.05,staff_top[2],big,0.085,GLOW,tilt=-0.12)
    p["staff_crystal_L"]=shard(staff_top[0]-0.10,staff_top[1]-0.08,staff_top[2],big*0.62,0.055,TEAL,tilt=-0.55)
    p["staff_crystal_R"]=shard(staff_top[0]+0.10,staff_top[1]-0.08,staff_top[2],big*0.62,0.055,TEAL,tilt=0.40)
    p["staff_claws"]=tube((staff_top[0]-0.09,staff_top[1]-0.12,staff_top[2]),(staff_top[0]-0.04,staff_top[1]+0.10,staff_top[2]),0.022,0.007,GOLD,7)+tube((staff_top[0]+0.09,staff_top[1]-0.12,staff_top[2]),(staff_top[0]+0.04,staff_top[1]+0.10,staff_top[2]),0.022,0.007,GOLD,7)
    if pose=="attack":
        orb=(-0.37,1.78,-0.55)
        p["cast_orb"]=ball(orb[0],orb[1],orb[2],0.14,VIO,n=13)
        p["cast_orb_core"]=ball(orb[0],orb[1],orb[2]-0.08,0.07,GLOW,n=10)
        sp=[ball(staff_top[0]+0.28*math.cos(i*2.2),staff_top[1]+0.22+0.20*math.sin(i*2.2),staff_top[2],0.032,GLOW,n=7) for i in range(7)]
        p["cast_sparkles"]=sum(sp[1:],sp[0])
    if pose=="telegraph":
        ring(p,1.05,VIO,GLOW,9)
        fl=[shard(0.62*math.cos(i*2.4),1.15+0.35*math.sin(i*1.7),-0.30+0.45*math.sin(i*2.4),0.30,0.055,GLOW if i%2 else TEAL,tilt=math.cos(i*2.4)*0.6) for i in range(6)]
        p["floating_shards"]=sum(fl[1:],fl[0])
    p["pendant"]=ball(0,1.56-hunch,-0.25-hunch*0.5,0.048,GLOW,sy=1.35,sz=0.55,n=10)
    p["boots"]=ball(-0.15,0.06,-0.30,0.085,C("#33241A"),sy=0.65,sz=1.5,n=10)+ball(0.15,0.06,-0.30,0.085,C("#33241A"),sy=0.65,sz=1.5,n=10)
    h=max(hy+0.62,staff_top[1]+big)
    return p,h,{"anchor_staff_top":[staff_top[0],round(staff_top[1]+0.20,3),staff_top[2]],
                "anchor_head":[0,round(hy,3),round(hz,3)],"anchor_hand_R":list(hand_r),
                "anchor_hand_L":list(hand_l),"anchor_telegraph_centre":[0,0.05,-0.3 if pose=="telegraph" else 0]},0.42

BOSSES=[("crystal_golem",golem_boss),("cultist_leader",cultist_leader)]
POSES=("idle","attack","hurt","telegraph")
built={}
for name,fn in BOSSES:
    for pose in POSES:
        built[f"{name}_{pose}"]=fn(pose)

stats={}; anchors_all={}
for name,(parts,h,anchors,colr) in built.items():
    write_glb(os.path.join(OUT,name+".glb"),name,parts,h,anchors,colr)
    anchors_all[name]=anchors
    stats[name]={"height_m":round(h,3),"parts":len(parts),"tris":sum(len(t) for t in parts.values()),
                 "col_radius_m":colr,"part_names":list(parts)}
    print(name,round(h,2),stats[name]["tris"])

scene=[("crystal_golem_telegraph",-1.85,-0.55,46),("cultist_leader_attack",1.95,-0.35,52),
       ("cultist_leader_telegraph",3.55,0.75,44)]
render(scene,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,os.path.join(OUT,"proof_scene_480x270_night.png"),night=True)

sheet=Image.new("RGB",(800,540),tuple(int(v*255) for v in C("#E8E2D2"))); sd=ImageDraw.Draw(sheet)
for row,(name,_) in enumerate(BOSSES):
    for i,pose in enumerate(POSES):
        cell=render([(f"{name}_{pose}",0,0,58 if name=="crystal_golem" else 72)],
                    os.path.join(OUT,"_cell.png"),backdrop_on=False)
        sheet.paste(cell.crop((135,4,345,270)).resize((190,240),Image.NEAREST),(i*200+5,row*270+2))
        sd.text((i*200+8,row*270+246),f"{name} {pose}",fill=(40,30,20))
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
print("GLB re-parse OK",len(built))
