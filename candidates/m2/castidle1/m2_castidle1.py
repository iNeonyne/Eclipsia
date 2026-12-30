#!/usr/bin/env python3
"""M2 castidle1: Briarford townsfolk idle/activity poses, 8 roles x 4 keyframes
(idle1, idle2_breath, activity windup, activity). Builders/scaffold adapted
from m2_townsfolk1.py via m2_castwalk1.py structure (exec definitions only).
Arm/prop rotation about shoulder, lean, bob, sway, small stance shift.
Keyframe meshes only, no rig/animation claim. Python, vertex colours flat,
metres +Y base y=0 facing -Z, muted Cainos, tapered lathe/tube, not boxes."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2castidle1"); os.makedirs(OUT,exist_ok=True)
TF=open(os.path.join(WS,"m2_townsfolk1.py")).read()
exec(TF.split("ROLES=[")[0].replace('OUT=os.path.join(WS,"m2townsfolk1")','OUT=OUT'))
ROLES=[("elder",elder),("alba_innkeeper",innkeeper),("smith",smith),
       ("guard",guard),("farmer",farmer),("merchant",merchant),
       ("herbalist",herbalist),("priest",priest)]
ACT={"elder":"point","alba_innkeeper":"serve","smith":"hammer","guard":"salute",
     "farmer":"hoe","merchant":"offer","herbalist":"sort","priest":"bless"}
# pose params: (armL, armR, lean, bob, sway, legL, legR) rotations rad about shoulder/hip X
def poses_for(role):
    a=ACT[role]
    return [("idle1",0.03,-0.03,0.010,0.000,0.006,0.02,-0.02),
            ("idle2_breath",-0.06,0.06,0.022,0.012,-0.008,-0.02,0.02),
            (f"activity1_{a}_windup",0.18,-0.55,0.045,0.006,0.010,0.05,-0.04),
            (f"activity2_{a}",-0.10,-1.05,0.085,-0.010,-0.012,-0.04,0.06)]
def rot_x(tris,pivot_y,ang):
    ca,sa=math.cos(ang),math.sin(ang)
    return [([(x,pivot_y+(y-pivot_y)*ca-z*sa,(y-pivot_y)*sa+z*ca) for x,y,z in vs],c) for vs,c in tris]
def shift(tris,dx,dy):
    return [([(x+dx,y+dy,z) for x,y,z in vs],c) for vs,c in tris]
PROP_R={"staff","hammer","spear","mug","tray","hoe","herb_bundle","rod"}
PROP_L={"shield","shield_boss","shield_rim","ledger","ledger_pages","book","book_pages","book_cross","basket","basket_herbs","veg_basket","veg"}
def phase_variant(parts,ph):
    _,aL,aR,lean,bob,sway,lL,lR=ph; hip,sh=0.88,1.40; out={}
    for name,tris in parts.items():
        t=tris; base=name.split("_")[0]
        if name=="leg_L": t=rot_x(t,hip,lL)
        elif name=="leg_R": t=rot_x(t,hip,lR)
        elif name=="boot_L": t=rot_x(t,hip,lL)
        elif name=="boot_R": t=rot_x(t,hip,lR)
        elif name.endswith("_L") and base in ("arm","shoulder","puff","cuff","hand"): t=rot_x(t,sh,aL)
        elif name.endswith("_R") and base in ("arm","shoulder","puff","cuff","hand"): t=rot_x(t,sh,aR)
        elif name in PROP_R: t=rot_x(t,sh,aR*0.85)
        elif name in PROP_L: t=rot_x(t,sh,aL*0.85)
        else: t=rot_x(t,hip,lean)
        out[name]=shift(t,sway,bob)
    return out
built={}; phase_of={}
for name,fn in ROLES:
    parts,h=fn()
    for ph in poses_for(name):
        key=f"{name}_{ph[0]}"; built[key]=(phase_variant(parts,ph),h+ph[4]); phase_of[key]=ph
# GLB writer adapted from m2_townsfolk1.py write_glb, anchors phase-aware
def foot(x,ang,bob,sway):
    y,z=0.02,-0.05; ca,sa=math.cos(ang),math.sin(ang)
    return [round(x+sway,3),round(max(0.0,0.88+(y-0.88)*ca-z*sa+bob),3),round((y-0.88)*sa+z*ca,3)]
def write_glb(path,name,parts,height,ph):
    nodes=[];meshes=[];accessors=[];bviews=[];buf=bytearray()
    def add_view(data,target=34962):
        while len(buf)%4: buf.append(0)
        off=len(buf);buf.extend(data);bviews.append({"buffer":0,"byteOffset":off,"byteLength":len(data),"target":target});return len(bviews)-1
    def add_mesh(pname,tris,extras=None):
        pos=[];col=[];idx=[]
        for vs,c in tris:
            bi=len(pos)//3
            for v in vs: pos+=list(v);col+=list(c)
            idx+=[bi,bi+1,bi+2]
        pv=add_view(struct.pack("<%df"%len(pos),*pos));cv=add_view(struct.pack("<%df"%len(col),*col));iv=add_view(struct.pack("<%dI"%len(idx),*idx),34963)
        accessors.append({"bufferView":pv,"componentType":5126,"count":len(pos)//3,"type":"VEC3","min":[min(pos[0::3]),min(pos[1::3]),min(pos[2::3])],"max":[max(pos[0::3]),max(pos[1::3]),max(pos[2::3])]})
        accessors.append({"bufferView":cv,"componentType":5126,"count":len(col)//3,"type":"VEC3"})
        accessors.append({"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"})
        meshes.append({"name":pname,"primitives":[{"attributes":{"POSITION":len(accessors)-3,"COLOR_0":len(accessors)-2},"indices":len(accessors)-1,"material":0}]})
        node={"name":pname,"mesh":len(meshes)-1}
        if extras: node["extras"]=extras
        nodes.append(node);return len(nodes)-1
    root=[add_mesh(pn,tr) for pn,tr in parts.items()]
    _,aL,aR,lean,bob,sway,lL,lR=ph
    anchors={"anchor_hand_R":[round(0.28+sway,3),0.87,-0.10],"anchor_hand_L":[round(-0.28+sway,3),0.87,-0.10],
             "anchor_head":[round(sway,3),round(height-0.18,3),-0.08],"anchor_tool":[round(0.28+sway,3),0.87,-0.10],
             "anchor_foot_L":foot(-0.12,lL,bob,sway),"anchor_foot_R":foot(0.12,lR,bob,sway),
             "anchor_hip":[round(sway,3),round(0.88+bob,3),0]}
    for an,xyz in anchors.items():
        nodes.append({"name":an,"translation":xyz});root.append(len(nodes)-1)
    root.append(add_mesh("COL_capsule",lathe([(0,0.27,0.27),(height-0.12,0.25,0.25)],C("#FF00FF"),14),{"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_castidle1.py manual/python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
      "nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],
      "materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.95},"doubleSided":True}],
      "extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True,"keyframe_mesh_only":True,"rig":False,"phase":ph[0]}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A));f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942));f.write(buf)
    return anchors
stats={};anchors_all={}
for name,(parts,h) in built.items():
    anchors_all[name]=write_glb(os.path.join(OUT,name+".glb"),name,parts,h,phase_of[name])
    stats[name]={"height_m":round(h,3),"parts":len(parts),"tris":sum(len(t) for t in parts.values()),"phase":phase_of[name][0]}
    print(name,stats[name]["tris"])
# proof backdrop/render reused from m2_townsfolk1.py (Briarford street)
exec(TF.split("# ---- proof render")[1].split("scene=[")[0].split("\n",1)[1])
scene=[("elder_activity2_point",-3.30,-0.45,54),("alba_innkeeper_activity2_serve",-2.35,-0.10,56),
       ("smith_activity2_hammer",-1.40,0.25,58),("guard_idle1",-0.45,0.45,59),
       ("farmer_activity2_hoe",0.50,0.30,58),("merchant_activity2_offer",1.45,0.05,56),
       ("herbalist_activity1_sort_windup",2.40,-0.25,55),("priest_activity2_bless",3.35,-0.50,54)]
render(scene,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,os.path.join(OUT,"proof_scene_480x270_night.png"),night=True)
sheet=Image.new("RGB",(1280,760),tuple(int(v*255) for v in C("#E8E2D2")));sd=ImageDraw.Draw(sheet)
for col,(name,_) in enumerate(ROLES):
    for row,ph in enumerate(poses_for(name)):
        cell=render([(f"{name}_{ph[0]}",0,0,105)],os.path.join(OUT,"_cell.png"))
        sheet.paste(cell.crop((165,28,315,270)).resize((110,168),Image.NEAREST),(col*160+25,row*188+2))
        sd.text((col*160+8,row*188+174),f"{name.replace('_innkeeper','')[:10]} {ph[0][:14]}",fill=(40,30,20))
sheet.save(os.path.join(OUT,"preview_sheet.png"));os.remove(os.path.join(OUT,"_cell.png"))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(anchors_all,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"asset":n,"x":x,"z":z,"scale_px_per_m":s} for n,x,z,s in scene],open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
json.dump({"poses":{r:[p[0] for p in poses_for(r)] for r,_ in ROLES},"rig":False,
           "note":"idle/activity keyframe meshes only; interpolation NOT RUN"},open(os.path.join(OUT,"pose_cycle.json"),"w"),indent=1)
for name in built:
    data=open(os.path.join(OUT,name+".glb"),"rb").read()
    magic,ver,ln=struct.unpack("<III",data[:12]);assert magic==0x46546C67 and ln==len(data),name
    jl,jt=struct.unpack("<II",data[12:20]);g=json.loads(data[20:20+jl])
    assert any(n["name"]=="COL_capsule" for n in g["nodes"]),name
print("GLB re-parse OK",len(built))
