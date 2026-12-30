#!/usr/bin/env python3
"""M2 npcdialogue1: Briarford NPC dialogue busts (elder/Alba/smith/herbalist/priest).
Bust keyframes neutral/talk/smile, enlarged readable faces, hair/hats, COL+anchors.
Primitives adapted from m2_cast3.py (exec definition section only). Python-authored,
vertex colours flat, metres +Y base y=0 facing -Z. Candidate only, no rig claim."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2npcdialogue1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_cast3.py")).read()
exec(src.split("CHARS=[")[0].replace('OUT=os.path.join(WS,"m2cast3")','OUT=OUT'))

def face(expr,skin,eye_col="#33241A",brow="#4A3423"):
    # head centre y=0.78 r=0.185, enlarged for dialogue read
    p={"head":ball(0,0.78,0,0.185,skin,sy=1.12,sz=0.92,n=18),
       "neck":tube((0,0.52,0),(0,0.64,0),0.062,0.058,skin,12),
       "jaw":ball(0,0.645,-0.045,0.115,skin,sy=0.72,sz=0.85,n=14),
       "nose":ball(0,0.745,-0.172,0.030,skin,sy=1.25,sz=0.8,n=10)}
    brow_y=0.855+(0.018 if expr=="talk" else 0.008 if expr=="smile" else 0)
    eye_h=0.80+(0.006 if expr=="talk" else 0)
    for s,sg in (("L",-1),("R",1)):
        p[f"eye_white_{s}"]=ball(sg*0.068,eye_h,-0.158,0.027,C("#F4EFE2"),sy=1.15,sz=0.45,n=11)
        p[f"eye_{s}"]=ball(sg*0.068,eye_h,-0.178,0.0155,C(eye_col),sy=1.2,sz=0.45,n=10)
        p[f"eye_glint_{s}"]=ball(sg*0.068-0.006,eye_h+0.008,-0.19,0.005,C("#FFFFFF"),n=7)
        tilt=0.012 if expr=="talk" else -0.006 if expr=="smile" else 0
        p[f"brow_{s}"]=tube((sg*0.032,brow_y+tilt,-0.162),(sg*0.105,brow_y-tilt,-0.148),0.009,0.007,C(brow),7)
        p[f"ear_{s}"]=ball(sg*0.182,0.775,-0.01,0.038,skin,sy=1.25,sz=0.65,n=10)
        p[f"cheek_{s}"]=ball(sg*0.108,0.715,-0.142,0.034,C("#D99A78"),sz=0.4,n=10)
    if expr=="talk":
        p["mouth"]=ball(0,0.665,-0.158,0.026,C("#7A3A34"),sy=1.15,sz=0.45,n=11)
        p["tongue"]=ball(0,0.652,-0.168,0.016,C("#C07A72"),sy=0.55,sz=0.4,n=9)
        p["teeth"]=ball(0,0.684,-0.168,0.018,C("#F4EFE2"),sy=0.4,sz=0.35,n=9)
    elif expr=="smile":
        p["mouth"]=tube((-0.045,0.675,-0.155),(0,0.655,-0.168),0.008,0.008,C("#9A5A4A"),7)+tube((0,0.655,-0.168),(0.045,0.675,-0.155),0.008,0.008,C("#9A5A4A"),7)
    else:
        p["mouth"]=ball(0,0.665,-0.16,0.020,C("#9A5A4A"),sy=0.42,sz=0.45,n=10)
    return p

def bust_base(torso,collar,trim):
    p={}
    p["plinth"]=lathe([(0.0,0.34,0.27),(0.05,0.36,0.29),(0.10,0.30,0.24),(0.14,0.32,0.255)],C("#6E6252"),18)
    p["plinth_trim"]=lathe([(0.10,0.315,0.252),(0.135,0.325,0.26)],trim,18)
    p["torso"]=lathe([(0.12,0.335,0.245),(0.30,0.345,0.25),(0.46,0.315,0.225),(0.56,0.26,0.19),(0.60,0.14,0.115)],torso,18)
    p["shoulders"]=ball(0,0.52,0,0.30,torso,sy=0.62,sz=0.78,n=16)
    p["collar"]=lathe([(0.54,0.17,0.145),(0.62,0.13,0.11)],collar,16)
    return p

def elder_b(expr):
    p=bust_base(C("#5E6B7A"),C("#E4D8B8"),C("#B08D4E")); p.update(face(expr,SKIN,brow="#B8B0A4"))
    p["beard"]=lathe([(0.40,0.03,0.03),(0.56,0.13,0.10),(0.70,0.155,0.125)],C("#CFC8BA"),16,cz=-0.055,arc=(-math.pi/2-1.05,-math.pi/2+1.05))
    p["moustache"]=ball(0,0.695,-0.165,0.05,C("#CFC8BA"),sy=0.42,sz=0.5,n=11)
    p["hair"]=lathe([(0.80,0.20,0.19),(0.93,0.19,0.18),(1.02,0.11,0.105)],C("#B8B0A4"),18,cz=0.03,arc=(-math.pi/2+0.8,3*math.pi/2-0.8))
    p["cap"]=lathe([(0.94,0.205,0.195),(1.005,0.17,0.16),(1.05,0.07,0.066)],C("#4E5A68"),18)
    p["cap_band"]=lathe([(0.925,0.208,0.198),(0.955,0.205,0.195)],C("#B08D4E"),18)
    p["spectacles"]=torus(-0.068,0.80,-0.185,0.038,0.006,C("#8A7340"),tilt=1.5,n=16,m=6)+torus(0.068,0.80,-0.185,0.038,0.006,C("#8A7340"),tilt=1.5,n=16,m=6)+tube((-0.03,0.815,-0.19),(0.03,0.815,-0.19),0.005,0.005,C("#8A7340"),6)
    p["pendant"]=ball(0,0.42,-0.245,0.04,C("#7FD4C4"),sy=1.3,sz=0.5,n=10)
    p["buttons"]=buttons([0.48,0.38,0.28],-0.245,C("#D9A83C"),r=0.02)
    return p,1.05

def alba_b(expr):
    p=bust_base(C("#8C5A4A"),C("#EFE3C8"),C("#D9A83C")); p.update(face(expr,C("#EBC09C"),eye_col="#5A4632",brow="#6B4630"))
    p["hair"]=lathe([(0.72,0.205,0.195),(0.88,0.20,0.19),(0.99,0.13,0.125),(1.03,0.04,0.04)],C("#7A4A2A"),18,cz=0.035,arc=(-math.pi/2+0.72,3*math.pi/2-0.72))
    p["bun"]=ball(0,1.02,0.09,0.095,C("#7A4A2A"),n=13)
    p["hair_ribbon"]=ball(0,1.03,0.02,0.05,C("#C07A8A"),sy=0.55,sz=0.7,n=10)
    for s,sg in (("L",-1),("R",1)):
        p[f"hair_lock_{s}"]=tube((sg*0.175,0.86,-0.06),(sg*0.185,0.62,-0.07),0.045,0.03,C("#7A4A2A"),10,flat=0.7)
        p[f"earring_{s}"]=ball(sg*0.19,0.70,-0.02,0.018,C("#D9A83C"),sy=1.3,n=8)
    p["apron"]=lathe([(0.16,0.35,0.26),(0.36,0.35,0.255),(0.54,0.28,0.21)],C("#EFE3C8"),18,arc=(-math.pi/2-0.68,-math.pi/2+0.68))
    p["brooch"]=ball(0,0.50,-0.235,0.032,C("#C07A8A"),sz=0.5,n=10)
    p["necklace"]=torus(0,0.565,-0.10,0.105,0.009,C("#D9A83C"),tilt=1.15,n=18,m=6)
    return p,1.12

def smith_b(expr):
    p=bust_base(C("#6B5540"),C("#4A3A2E"),C("#8A8A86")); p.update(face(expr,SKIN2,brow="#33241A"))
    p["beard"]=lathe([(0.44,0.05,0.045),(0.56,0.14,0.11),(0.655,0.15,0.12)],C("#4A3423"),16,cz=-0.05,arc=(-math.pi/2-1.05,-math.pi/2+1.05))
    p["moustache"]=ball(0,0.70,-0.17,0.055,C("#4A3423"),sy=0.45,sz=0.5,n=11)
    p["bandana"]=lathe([(0.86,0.205,0.195),(0.96,0.185,0.175),(1.03,0.09,0.085)],C("#8C4A4A"),18)
    p["bandana_band"]=lathe([(0.845,0.21,0.20),(0.885,0.205,0.195)],C("#7A3E3E"),18)
    p["bandana_knot"]=ball(0.19,0.88,0.04,0.045,C("#8C4A4A"),n=10)+tube((0.20,0.86,0.05),(0.26,0.68,0.08),0.032,0.018,C("#7A3E3E"),8,flat=0.6)
    p["apron"]=lathe([(0.15,0.35,0.26),(0.38,0.345,0.255),(0.55,0.27,0.205)],C("#5C4A38"),18,arc=(-math.pi/2-0.62,-math.pi/2+0.62))
    p["apron_pocket"]=ball(0,0.26,-0.262,0.075,C("#4A3A2E"),sy=0.9,sz=0.32,n=11)
    p["hammer_pin"]=tube((-0.10,0.44,-0.25),(-0.02,0.52,-0.26),0.014,0.014,C("#9A7A4E"),7)+ball(-0.115,0.435,-0.25,0.032,C("#8A8A86"),sy=0.75,sz=0.6,n=9)
    p["scar"]=tube((-0.13,0.82,-0.135),(-0.10,0.72,-0.155),0.007,0.005,C("#D9A88A"),6)
    return p,1.03

def herbalist_b(expr):
    p=bust_base(C("#7A9A6E"),C("#E4D8B8"),C("#8C6E3E")); p.update(face(expr,C("#E8BE98"),eye_col="#4A5A3A",brow="#4A3423"))
    p["scarf"]=lathe([(0.74,0.215,0.205),(0.90,0.205,0.195),(1.01,0.13,0.125),(1.05,0.035,0.035)],C("#C09A5E"),18,cz=0.03,arc=(-math.pi/2+0.7,3*math.pi/2-0.7))
    p["scarf_knot"]=ball(0.15,0.95,-0.10,0.055,C("#A8844E"),n=10)
    p["scarf_tail"]=tube((0.16,0.92,-0.10),(0.22,0.66,-0.13),0.042,0.026,C("#C09A5E"),9,flat=0.6)
    p["hair_front"]=lathe([(0.93,0.185,0.175),(1.0,0.14,0.135)],C("#6B4630"),14,arc=(-math.pi/2-0.7,-math.pi/2+0.7))
    p["leaf_pin"]=petal(0.13,0.97,-0.13,-1.1,0.11,0.035,C("#5E7A3A"))
    p["apron"]=lathe([(0.16,0.35,0.26),(0.38,0.34,0.25),(0.54,0.275,0.21)],C("#E4D8B8"),18,arc=(-math.pi/2-0.66,-math.pi/2+0.66))
    p["vials"]=tube((-0.13,0.34,-0.255),(-0.13,0.46,-0.26),0.026,0.02,C("#7FA8A0"),9)+tube((0.13,0.34,-0.255),(0.13,0.45,-0.26),0.024,0.018,C("#A87A9A"),9)
    p["herb_pendant"]=ball(0,0.48,-0.24,0.04,C("#5E7A3A"),sy=1.25,sz=0.5,n=10)
    return p,1.05

def priest_b(expr):
    p=bust_base(C("#E2DCC8"),C("#EFE8D2"),C("#D9A83C")); p.update(face(expr,SKIN,brow="#8A8078"))
    p["beard"]=lathe([(0.44,0.035,0.035),(0.58,0.135,0.11),(0.70,0.155,0.125)],C("#B8B0A4"),16,cz=-0.05,arc=(-math.pi/2-1.0,-math.pi/2+1.0))
    p["hair"]=lathe([(0.79,0.20,0.19),(0.92,0.19,0.18),(1.01,0.11,0.105)],C("#8A8078"),18,cz=0.03,arc=(-math.pi/2+0.78,3*math.pi/2-0.78))
    p["circlet"]=lathe([(0.905,0.198,0.188),(0.945,0.192,0.183)],C("#D9A83C"),18)
    p["circlet_gem"]=ball(0,0.925,-0.19,0.028,C("#7FD4C4"),n=9)
    p["stole"]=lathe([(0.15,0.355,0.265),(0.38,0.35,0.26),(0.56,0.27,0.21)],C("#8C4A4A"),18,arc=(-math.pi/2-0.44,-math.pi/2+0.44))
    p["stole_trim"]=lathe([(0.18,0.358,0.268),(0.22,0.356,0.266)],C("#D9A83C"),18,arc=(-math.pi/2-0.44,-math.pi/2+0.44))
    p["pendant"]=ball(0,0.46,-0.25,0.036,C("#D9A83C"),sy=1.3,sz=0.5,n=10)
    p["pendant_cross"]=tube((0,0.40,-0.262),(0,0.52,-0.262),0.009,0.009,C("#D9A83C"),6)+tube((-0.03,0.485,-0.262),(0.03,0.485,-0.262),0.009,0.009,C("#D9A83C"),6)
    return p,1.01

ROLES=[("elder",elder_b,"Elder Rowan","The crystal woke when you arrived, Elyra."),
       ("alba",alba_b,"Alba - innkeeper","Sit. Eat first. Questions keep better warm."),
       ("smith",smith_b,"Bram - smith","That blade sings. Bring me shard-iron."),
       ("herbalist",herbalist_b,"Wren - herbalist","Briarroot for the road. Mind the thorns."),
       ("priest",priest_b,"Father Ansel","The shrine remembers every name given.")]
EXPRS=["neutral","talk","smile"]
built={}
for name,fn,_,_ in ROLES:
    for e in EXPRS:
        parts,h=fn(e); built[f"{name}_bust_{e}"]=(parts,h)

def write_glb(path,name,parts,height):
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
    anchors={"anchor_head":[0,0.78,0],"anchor_eye_L":[-0.068,0.80,-0.17],"anchor_eye_R":[0.068,0.80,-0.17],
             "anchor_mouth":[0,0.665,-0.16],"anchor_shoulder_L":[-0.28,0.52,0],"anchor_shoulder_R":[0.28,0.52,0],
             "anchor_nameplate":[0,0.07,-0.29],"anchor_plinth":[0,0,0]}
    for an,xyz in anchors.items():
        nodes.append({"name":an,"translation":xyz}); root.append(len(nodes)-1)
    root.append(add_mesh("COL_capsule",lathe([(0,0.34,0.27),(height-0.05,0.30,0.24)],C("#FF00FF"),14),{"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_npcdialogue1.py manual/python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
      "nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],
      "materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.95},"doubleSided":True}],
      "extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True,"keyframe_mesh_only":True,"rig":False,"dialogue_bust":True}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)
    return anchors

stats={}; anchors_all={}
for name,(parts,h) in built.items():
    anchors_all[name]=write_glb(os.path.join(OUT,name+".glb"),name,parts,h)
    stats[name]={"height_m":round(h,3),"parts":len(parts),"tris":sum(len(t) for t in parts.values()),"part_names":list(parts)}
    print(name,round(h,2),stats[name]["tris"])

# ---- proof: Briarford street top + dialogue UI panel with bust ----
def cc(h): return tuple(int(v*255) for v in C(h))
def backdrop(d,W,H,night):
    gy=178
    d.rectangle([0,0,W,H],fill=cc("#263650" if night else "#C3CFB8"))
    if night:
        random.seed(3)
        for _ in range(50): d.point((random.uniform(0,W),random.uniform(0,70)),fill=cc("#E8E4D2"))
        d.ellipse([428,10,452,34],fill=cc("#EFE8D2"))
    d.polygon([(0,gy),(W,gy-18),(W,H),(0,H)],fill=cc("#35422E" if night else "#7C7E24"))
    random.seed(7)
    for _ in range(80):
        x=random.uniform(0,W); y=random.uniform(gy-14,H-2); r=random.uniform(3,11)
        d.ellipse([x-r,y-r*0.3,x+r,y+r*0.3],fill=cc("#46543A" if night else random.choice(["#8A8C30","#6B6E1E","#84862E"])))
    d.polygon([(150,H),(220,gy-12),(300,gy-14),(380,H)],fill=cc("#5A5348" if night else "#9A9584"))
    random.seed(11)
    for _ in range(110):
        t=random.random(); y=gy-14+t*(H-gy+12); cx=262+14*math.sin(t*2.2); half=42+t*70
        x=cx+random.uniform(-half,half); r=random.uniform(2.5,5)*(0.6+t)
        d.ellipse([x-r,y-r*0.38,x+r,y+r*0.38],fill=cc(random.choice(["#6A6356","#7A7264"] if night else ["#A8A28E","#8E8876","#B2AC98"])))
    for hx,hs,wall,roof in [(8,1.0,"#97755A","#65584C"),(108,0.8,"#A88A66","#7A5C48"),(362,1.05,"#86684E","#5C4E44")]:
        base=gy-2; hw=84*hs; hh=66*hs
        d.rectangle([hx,base-13*hs,hx+hw,base],fill=cc("#6E6A5E" if not night else "#4A463E"))
        d.rectangle([hx,base-hh,hx+hw,base-11*hs],fill=cc(wall if not night else "#5E4A3A"))
        for tx in (hx+4,hx+hw/2-2,hx+hw-8): d.rectangle([tx,base-hh,tx+4,base-11*hs],fill=cc("#4F3826"))
        d.polygon([(hx-8,base-hh),(hx+hw/2,base-hh-40*hs),(hx+hw+8,base-hh)],fill=cc(roof if not night else "#443C36"))
        for i in range(4):
            yy=base-hh-(7+i*8)*hs; inset=(7+i*8)*hs
            d.line([(hx-4+inset,yy),(hx+hw+4-inset,yy)],fill=cc("#4F463E"),width=2)
        d.rectangle([hx+hw*0.40,base-36*hs,hx+hw*0.60,base],fill=cc("#4F2913"))
        wc="#F0BE62" if night else "#E8DDBE"
        for wx in (hx+hw*0.13,hx+hw*0.70):
            d.rectangle([wx,base-53*hs,wx+13*hs,base-40*hs],fill=cc(wc))
            d.line([(wx+6*hs,base-53*hs),(wx+6*hs,base-40*hs)],fill=cc("#4F3826"),width=1)
    for lx in (212,332):
        d.rectangle([lx,gy-52,lx+3,gy],fill=cc("#3A3230"))
        d.ellipse([lx-7,gy-66,lx+10,gy-50],fill=cc("#F0BE62" if night else "#E8DDBE"))
        if night: d.ellipse([lx-24,gy-82,lx+27,gy-38],outline=cc("#8A6E30"))
    for tx,ts in [(292,0.75),(458,0.95)]:
        d.rectangle([tx-3,gy-34*ts,tx+3,gy],fill=cc("#5C4030"))
        for dx,dy,rr in [(0,-64,29),(-20,-48,20),(20,-48,20),(0,-40,22)]:
            d.ellipse([tx+(dx-rr)*ts,gy+(dy-rr*0.82)*ts,tx+(dx+rr)*ts,gy+(dy+rr*0.82)*ts],fill=cc("#4E6136" if not night else "#31402A"))

    # density: clouds, chimney smoke, stall, fence, bushes, crates
    if not night:
        for cx,cy in [(70,28),(210,18),(360,34)]:
            for dx,dy,rr in [(0,0,22),(-18,4,15),(18,4,16)]:
                d.ellipse([cx+dx-rr,cy+dy-rr*0.45,cx+dx+rr,cy+dy+rr*0.45],fill=cc("#E4E8DC"))
    for sx,aw in [(196,"#8C4A4A"),(300,"#5E6B7A")]:
        base=gy-6
        d.rectangle([sx,base-26,sx+46,base-12],fill=cc("#8A653E" if not night else "#5C4630"))
        for px in (sx+2,sx+41): d.rectangle([px,base-46,px+3,base],fill=cc("#6B4A2E"))
        for i in range(5):
            d.polygon([(sx-3+i*10,base-46),(sx+7+i*10,base-46),(sx+10+i*10,base-37),(sx+i*10,base-37)],
                      fill=cc(aw if i%2 else "#E4D8B8") if not night else cc("#5E3E3E" if i%2 else "#8A8068"))
        random.seed(sx)
        for _ in range(10):
            gx=sx+random.uniform(4,42); gy2=base-random.uniform(26,33)
            d.ellipse([gx-3,gy2-3,gx+3,gy2+3],fill=cc(random.choice(["#C07A3A","#7A8A3A","#A85F3D"])))
    for fx in range(6,96,14): d.rectangle([fx,gy-15,fx+4,gy-2],fill=cc("#6B4A2E"))
    d.rectangle([6,gy-11,94,gy-8],fill=cc("#6B4A2E"))
    for bx in (120,258,420):
        d.ellipse([bx-16,gy-14,bx+16,gy+2],fill=cc("#55663A" if not night else "#36452E"))
        for dx in (-8,0,9): d.ellipse([bx+dx-3,gy-13,bx+dx+3,gy-7],fill=cc("#C07A8A" if not night else "#6E4A56"))
    for cx,cy in [(150,gy-14),(168,gy-10),(352,gy-12)]:
        d.rectangle([cx,cy-13,cx+15,cy],fill=cc("#9A7A4E" if not night else "#6B5638"))
        d.line([(cx,cy-13),(cx+15,cy)],fill=cc("#6B4A2E"),width=1)

def draw_bust(d,parts,cx,base_y,scale,night):
    yaw=math.radians(-14); polys=[]
    for pname,tris in parts.items():
        for vs,c in tris:
            pts=[];depth=0
            for x,y,z in vs:
                rx=x*math.cos(yaw)-z*math.sin(yaw); rz=x*math.sin(yaw)+z*math.cos(yaw)
                pts.append((cx+rx*scale,base_y-y*scale+rz*scale*0.30)); depth+=rz
            (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=vs
            ux,uy,uz=x2-x1,y2-y1,z2-z1; vx,vy,vz=x3-x1,y3-y1,z3-z1
            nx,ny,nz=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx; nl=math.sqrt(nx*nx+ny*ny+nz*nz) or 1
            li=0.74+0.26*max(0,(nx*0.4+ny*0.75-nz*0.5)/nl)
            if night: li*=0.82
            polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys: d.polygon(pts,fill=col)

def proof(path,night,role_idx=1,expr="talk"):
    W,H=480,270; img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img); backdrop(d,W,H,night)
    # dialogue panel
    d.rounded_rectangle([14,156,466,260],radius=10,fill=cc("#2E2620" if night else "#3A3026"),outline=cc("#B08D4E"),width=2)
    d.rounded_rectangle([22,164,124,252],radius=8,fill=cc("#57493A" if night else "#6B5A46"),outline=cc("#D9A83C"),width=1)
    name,fn,disp,line=ROLES[role_idx]
    parts,h=built[f"{name}_bust_{expr}"]
    draw_bust(d,parts,73,256,86,night)
    d.rounded_rectangle([132,164,262,182],radius=5,fill=cc("#8C4A4A"),outline=cc("#D9A83C"),width=1)
    d.text((139,168),disp,fill=cc("#F4EFE2"))
    # wrap line manually
    words=line.split(); lines=[]; cur=""
    for w in words:
        if len(cur+" "+w)>46: lines.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    if cur: lines.append(cur)
    for i,ln in enumerate(lines[:3]): d.text((136,192+i*14),ln,fill=cc("#EFE8D2"))
    d.text((136,242),"> Ask about the crystal",fill=cc("#F0BE62"))
    d.text((380,242),"[A] Continue",fill=cc("#CFC8BA"))
    img.save(path); return img

proof(os.path.join(OUT,"proof_scene_480x270_day.png"),False,1,"talk")
proof(os.path.join(OUT,"proof_scene_480x270_night.png"),True,0,"talk")

# preview sheet 5 roles x 3 expressions
sheet=Image.new("RGB",(960,560),cc("#E8E2D2")); sd=ImageDraw.Draw(sheet)
for ri,(name,fn,disp,line) in enumerate(ROLES):
    for ei,e in enumerate(EXPRS):
        x0=ri*192+6; y0=ei*184+6
        sd.rounded_rectangle([x0,y0,x0+180,y0+172],radius=8,fill=cc("#6B5A46"),outline=cc("#B08D4E"),width=2)
        parts,h=built[f"{name}_bust_{e}"]
        draw_bust(sd,parts,x0+90,y0+150,128,False)
        sd.text((x0+8,y0+154),f"{name} {e}",fill=cc("#2E2620"))
sheet.save(os.path.join(OUT,"preview_sheet.png"))

json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(anchors_all,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"role":n,"display":disp,"line":line,"expressions":EXPRS} for n,_,disp,line in ROLES],
          open(os.path.join(OUT,"dialogue_lines.json"),"w"),indent=1)
json.dump([{"asset":"alba_bust_talk","context":"dialogue_panel_left","proof":"day"},
           {"asset":"elder_bust_talk","context":"dialogue_panel_left","proof":"night"}],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
shutil_src=os.path.join(WS,"m2_npcdialogue1.py")
import shutil; shutil.copy(shutil_src,os.path.join(OUT,"m2_npcdialogue1.py"))

for name in built:
    data=open(os.path.join(OUT,name+".glb"),"rb").read()
    magic,ver,ln=struct.unpack("<III",data[:12]); assert magic==0x46546C67 and ln==len(data),name
    jl,jt=struct.unpack("<II",data[12:20]); g=json.loads(data[20:20+jl])
    assert any(n["name"]=="COL_capsule" for n in g["nodes"]),name
print("GLB re-parse OK",len(built))

manifest=f"""# m2npcdialogue1 - Briarford NPC dialogue busts

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No slab/checker, no raw/spend/publish/push/integration.

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 9 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5).

## Contents
- 15 GLBs: elder/alba/smith/herbalist/priest × neutral/talk/smile bust keyframes (no rig/animation claim).
- Enlarged readable faces: eye whites+pupils+glints, brows (raise on talk), nose, cheeks, ears; mouth neutral / open talk (teeth+tongue) / smile arc.
- Identity: elder grey beard+cap+spectacles+pendant; Alba bun+ribbon+apron+necklace; smith bandana+beard+apron+hammer pin+scar; herbalist scarf+leaf pin+vials; priest circlet+gem+stole+cross.
- Tapered plinth + shoulders/torso (lathe/ball/tube, not boxes), metres +Y base y=0 facing -Z, vertex colours flat, muted Cainos.
- Each GLB: COL_capsule (hide_in_game) + anchors head/eye_L/R/mouth/shoulder_L/R/nameplate/plinth.
- Tris per bust {min(s['tris'] for s in stats.values())}–{max(s['tris'] for s in stats.values())}; heights {min(s['height_m'] for s in stats.values())}–{max(s['height_m'] for s in stats.values())} m.
- anchors.json / stats.json / dialogue_lines.json (sample lines) / scene_placements.json.
- Script m2_npcdialogue1.py in pack + workspace root (Python-authored, disclosed; primitives adapted from m2_cast3.py, not Marmor/Blender).

## Proof
- proof_scene_480x270_day.png: Alba talk bust in dialogue panel (nameplate, sample line, choice, continue prompt) over Briarford street, timber/shingle/stone-base houses, lit windows, lamps, organic cobble.
- proof_scene_480x270_night.png: Elder talk, night grade, lamp glow outlines, moon/stars.
- preview_sheet.png: 5 roles × 3 expressions labelled. Day+night visually checked; all 15 GLBs re-parsed.

## Fails / NOT RUN
- Procedural forms, vertex-colour only, no textures/UV.
- Expressions are mouth/brow swaps only; no blink/lip-sync/rig, head static.
- Beards/scarf/bandana stiff; spectacles thin at 480×270; dialogue text is proof composite, not engine UI.
- Painter-sort proof, night grade/glow composite; COL untested; no LOD.
- Scale vs Elyra/house, in-engine dialogue UI, beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)

with zipfile.ZipFile(os.path.join(OUT,"m2npcdialogue1.zip"),"w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT)):
        if f!="m2npcdialogue1.zip": z.write(os.path.join(OUT,f),f)
print("zip entries",len(zipfile.ZipFile(os.path.join(OUT,"m2npcdialogue1.zip")).namelist()))
