#!/usr/bin/env python3
"""M2 townsfolk1: Briarford Ch1 cast/townsfolk, idle+walk keyframes.
Scaffold/primitives + elder/Alba(innkeeper)/smith/guard/farmer/fisher builders
adapted from m2_cast3.py (exec of its definition section only, cast3 not rebuilt).
New: merchant, child, herbalist, priest. Walk = keyframe mesh variant: legs/arms
rotated about hip/shoulder X-axis, body bob; no rig/animation claim.
Manual/Python, vertex colours flat, metres +Y base y=0 facing -Z."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2townsfolk1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_cast3.py")).read()
exec(src.split("CHARS=[")[0].replace('OUT=os.path.join(WS,"m2cast3")','OUT=OUT'))

def merchant():
    p=legs(C("#5A4632"),C("#4A3423"),spread=0.125,r=0.066)
    p.update(arms(C("#6B5A7A"),sh_x=0.25,sh_y=1.40,r=0.055,drop=0.52,poseL="hold",poseR="hip"))
    p["coat"]=lathe([(0.55,0.30,0.255),(0.90,0.265,0.22),(1.18,0.26,0.21),(1.42,0.245,0.195),(1.48,0.12,0.10)],C("#6B5A7A"),16)
    p["vest"]=lathe([(0.95,0.275,0.23),(1.20,0.27,0.22),(1.40,0.255,0.205)],C("#8A7340"),16,arc=(-math.pi/2-0.66,-math.pi/2+0.66))
    p["belt"]=lathe([(1.00,0.28,0.235),(1.07,0.278,0.233)],C("#4F2913"),16)
    p.update(head(cy=1.58,r=0.115))
    p["cap"]=lathe([(1.655,0.135,0.13),(1.72,0.125,0.12),(1.775,0.06,0.058)],C("#54466A"),16)
    p["cap_peak"]=ball(0,1.66,-0.155,0.075,C("#54466A"),sy=0.28,sz=0.9,n=12)
    p["moustache"]=ball(0,1.505,-0.105,0.045,C("#3A2C20"),sy=0.4,sz=0.5,n=10)
    p["coat_folds"]=folds(0.60,1.36,0.29,0.25,C("#5E4E6E"),7,span=2.0)
    p["pack"]=ball(0,1.22,0.24,0.19,C("#7A5C3E"),sy=1.25,sz=0.62,n=12)
    p["pack_roll"]=tube((-0.17,1.47,0.24),(0.17,1.47,0.24),0.055,0.055,C("#8C4A4A"),10)
    p["ledger"]=ball(-0.14,1.00,-0.29,0.08,C("#5E4E6E"),sy=1.2,sz=0.4,n=12)
    p["ledger_pages"]=ball(-0.14,1.00,-0.322,0.068,C("#EADFC4"),sy=1.1,sz=0.3,n=12)
    p["purse"]=ball(0.20,0.94,-0.16,0.06,C("#B08D4E"),sy=1.15,n=10)
    p["coins"]=ball(0.20,1.015,-0.16,0.032,C("#D9A83C"),sy=0.5,n=10)
    p["buttons"]=buttons([1.32,1.22,1.12],-0.228,C("#D9A83C"))
    return p,1.78

def child():
    p=legs(C("#7A8A5A"),C("#6B4A2E"),hip=0.48,spread=0.075,r=0.045)
    p.update(arms(C("#C07A4A"),sh_x=0.155,sh_y=0.80,r=0.038,drop=0.34,fwd=0.10,poseR="raise"))
    p["torso"]=lathe([(0.44,0.165,0.135),(0.62,0.175,0.14),(0.80,0.17,0.135),(0.86,0.09,0.075)],C("#C07A4A"),14)
    p["belt"]=lathe([(0.56,0.18,0.148),(0.61,0.178,0.146)],C("#6B4A2E"),14)
    p.update(head(cy=0.99,r=0.125,eye_r=0.014))
    p["hair"]=lathe([(0.99,0.14,0.133),(1.09,0.135,0.128),(1.16,0.07,0.066)],C("#7A4A26"),14,cz=0.018,arc=(-math.pi/2+0.65,3*math.pi/2-0.65))
    p["hair_cap"]=lathe([(1.075,0.128,0.122),(1.14,0.10,0.095),(1.17,0.04,0.038)],C("#7A4A26"),14,cz=0.01)
    p["cowlick"]=tube((0.03,1.15,-0.03),(0.09,1.26,-0.06),0.022,0.006,C("#7A4A26"),8)
    p["scarf"]=lathe([(0.82,0.115,0.10),(0.885,0.09,0.08)],C("#7A9A8A"),14)
    p["wood_sword"]=tube((0.26,1.16,-0.10),(0.40,1.48,-0.14),0.020,0.006,C("#B08D5E"),8,flat=0.5)
    p["satchel"]=ball(-0.17,0.58,-0.06,0.085,C("#8A653E"),sy=1.1,sz=0.55,n=10)
    return p,1.27

def herbalist():
    p=legs(C("#5E6B4E"),C("#4A3423"),spread=0.11,r=0.058)
    p.update(arms(C("#7A9A6E"),sh_x=0.22,sh_y=1.38,r=0.05,drop=0.5,puff=0.065,poseL="carry",poseR="hold"))
    p["dress"]=lathe([(0.06,0.34,0.29),(0.50,0.26,0.22),(0.90,0.205,0.17),(1.18,0.195,0.16),(1.40,0.215,0.175),(1.46,0.11,0.095)],C("#7A9A6E"),16)
    p["apron"]=lathe([(0.42,0.27,0.235),(0.85,0.225,0.19),(1.22,0.21,0.175)],C("#E4D8B8"),16,arc=(-math.pi/2-0.72,-math.pi/2+0.72))
    p["sash"]=lathe([(1.02,0.212,0.178),(1.09,0.208,0.174)],C("#8C6E3E"),16)
    p.update(head(cy=1.57,r=0.112))
    p["scarf"]=lathe([(1.52,0.145,0.138),(1.66,0.14,0.133),(1.76,0.08,0.076),(1.79,0.02,0.02)],C("#C09A5E"),16,cz=0.02,arc=(-math.pi/2+0.72,3*math.pi/2-0.72))
    p["scarf_knot"]=ball(0.10,1.70,-0.06,0.04,C("#A8844E"),n=10)
    p["hair_front"]=lathe([(1.64,0.12,0.114),(1.72,0.10,0.095)],C("#4A3423"),12,cz=0.008,arc=(-math.pi/2-0.7,-math.pi/2+0.7))
    p["dress_folds"]=folds(0.12,1.32,0.33,0.20,C("#6E8C62"),8,span=2.2)
    p["apron_pockets"]=ball(-0.09,0.78,-0.215,0.05,C("#D8C8A4"),sy=1.1,sz=0.35,n=10)+ball(0.09,0.78,-0.215,0.05,C("#D8C8A4"),sy=1.1,sz=0.35,n=10)
    p["herb_bundle"]=tube((0.14,1.02,-0.27),(0.14,0.88,-0.29),0.018,0.03,C("#8A7340"),8)
    for dx,dz in [(-0.05,0),(0.05,-0.02),(0,-0.05),(0.03,0.04)]:
        p["herb_bundle"]+=ball(0.14+dx,1.10,-0.27+dz,0.045,C("#5E7A3A"),sy=1.3,n=9)
    p["basket"]=lathe([(0.72,0.12,0.12),(0.94,0.155,0.155)],C("#9A7A4E"),14,cx=-0.27,cz=-0.25)
    p["basket_herbs"]=ball(-0.32,0.99,-0.27,0.055,C("#6E8C4A"),n=10)+ball(-0.21,1.00,-0.22,0.05,C("#8AA85E"),n=10)+ball(-0.27,0.98,-0.33,0.045,C("#C07A8A"),n=10)
    p["vials"]=tube((-0.16,1.09,-0.20),(-0.16,1.19,-0.20),0.02,0.016,C("#7FA8A0"),9)+tube((0.16,1.09,-0.20),(0.16,1.18,-0.20),0.018,0.014,C("#A87A9A"),9)
    return p,1.79

def priest():
    p=legs(C("#D8D0BC"),C("#5C4A38"),spread=0.11,r=0.058)
    p.update(arms(C("#E2DCC8"),sh_x=0.23,sh_y=1.40,r=0.052,drop=0.5,poseL="hold",poseR="raise"))
    p["robe"]=lathe([(0.05,0.35,0.30),(0.50,0.27,0.23),(0.90,0.22,0.185),(1.20,0.21,0.175),(1.42,0.235,0.19),(1.48,0.12,0.10)],C("#E2DCC8"),16)
    p["stole"]=lathe([(0.55,0.285,0.245),(1.00,0.235,0.20),(1.42,0.245,0.20)],C("#8C4A4A"),16,arc=(-math.pi/2-0.42,-math.pi/2+0.42))
    p["stole_trim"]=folds(0.58,1.38,0.29,0.25,C("#D9A83C"),3,span=0.7)
    p["sash"]=lathe([(1.05,0.228,0.192),(1.12,0.224,0.188)],C("#B08D4E"),16)
    p.update(head(cy=1.59,r=0.112))
    p["hair"]=lathe([(1.58,0.128,0.122),(1.70,0.122,0.116),(1.775,0.06,0.057)],C("#8A8078"),16,cz=0.02,arc=(-math.pi/2+0.75,3*math.pi/2-0.75))
    p["circlet"]=lathe([(1.68,0.124,0.118),(1.715,0.12,0.114)],C("#D9A83C"),16)
    p["circlet_gem"]=ball(0,1.698,-0.12,0.02,C("#7FD4C4"),n=9)
    p["beard"]=lathe([(1.24,0.02,0.02),(1.40,0.08,0.065),(1.52,0.10,0.085)],C("#B8B0A4"),14,cz=-0.04,arc=(-math.pi/2-1.0,-math.pi/2+1.0))
    p["robe_folds"]=folds(0.10,1.36,0.345,0.225,C("#D2C9B2"),8,span=2.3)
    p["book"]=ball(-0.14,1.01,-0.29,0.085,C("#8C4A4A"),sy=1.25,sz=0.42,n=12)
    p["book_pages"]=ball(-0.14,1.01,-0.325,0.072,C("#EFE8D2"),sy=1.15,sz=0.3,n=12)
    p["book_cross"]=tube((-0.14,0.94,-0.345),(-0.14,1.08,-0.345),0.011,0.011,C("#D9A83C"),7)+tube((-0.185,1.03,-0.345),(-0.095,1.03,-0.345),0.011,0.011,C("#D9A83C"),7)
    p["pendant"]=ball(0,1.30,-0.20,0.032,C("#D9A83C"),sy=1.3,sz=0.5,n=10)
    return p,1.78

ROLES=[("elder",elder),("alba_innkeeper",innkeeper),("smith",smith),("merchant",merchant),
       ("guard",guard),("farmer",farmer),("child",child),("herbalist",herbalist),
       ("fisher",fisher),("priest",priest)]

def rot_x(tris,pivot_y,ang):
    ca,sa=math.cos(ang),math.sin(ang); out=[]
    for vs,c in tris:
        out.append(([ (x, pivot_y+(y-pivot_y)*ca-z*sa, (y-pivot_y)*sa+z*ca) for x,y,z in vs],c))
    return out
def shift_y(tris,dy):
    return [([(x,y+dy,z) for x,y,z in vs],c) for vs,c in tris]

def walk_variant(parts,height):
    """Keyframe walk: leg swing +-0.42rad about hip, arm counter-swing, bob +0.035.
    Hand props rotate with their arm approx; robe hems stay (legs hidden)."""
    hip=0.48 if height<1.4 else 0.88; sh=0.80 if height<1.4 else 1.40
    out={}
    for name,tris in parts.items():
        t=tris
        if name in ("leg_L","boot_L"): t=rot_x(t,hip,0.42)
        elif name in ("leg_R","boot_R"): t=rot_x(t,hip,-0.42)
        elif name.endswith("_L") and name.split("_")[0] in ("arm","shoulder","puff","cuff","hand"): t=rot_x(t,sh,-0.34)
        elif name.endswith("_R") and name.split("_")[0] in ("arm","shoulder","puff","cuff","hand"): t=rot_x(t,sh,0.34)
        out[name]=shift_y(t,0.035)
    return out

built={}
for name,fn in ROLES:
    parts,h=fn(); built[name+"_idle"]=(parts,h); built[name+"_walk"]=(walk_variant(parts,h),h+0.035)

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
    anchors={"anchor_hand_R":[0.28,0.87,-0.10],"anchor_hand_L":[-0.28,0.87,-0.10],
             "anchor_head":[0,round(height-0.18,3),0],"anchor_tool":[0.28,0.87,-0.10],
             "anchor_foot_L":[-0.12,0.02,-0.03],"anchor_foot_R":[0.12,0.02,-0.03]}
    for an,xyz in anchors.items():
        nodes.append({"name":an,"translation":xyz}); root.append(len(nodes)-1)
    cr=0.20 if height<1.4 else 0.27
    root.append(add_mesh("COL_capsule",lathe([(0,cr,cr),(height-0.12,cr*0.92,cr*0.92)],C("#FF00FF"),14),{"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_townsfolk1.py manual/python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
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
    return anchors

stats={}; anchors_all={}
for name,(parts,h) in built.items():
    anchors_all[name]=write_glb(os.path.join(OUT,name+".glb"),name,parts,h)
    stats[name]={"height_m":round(h,3),"parts":len(parts),"tris":sum(len(t) for t in parts.values()),"part_names":list(parts)}
    print(name,round(h,2),stats[name]["tris"])

# ---- proof render: Briarford street/market backdrop + painter-sorted chars ----
def backdrop(d,W,H,gy,night):
    def cc(h): return tuple(int(v*255) for v in C(h))
    d.rectangle([0,0,W,H],fill=cc("#263650" if night else "#C3CFB8"))
    if night:
        random.seed(3)
        for _ in range(60): d.point((random.uniform(0,W),random.uniform(0,90)),fill=cc("#E8E4D2"))
        d.ellipse([418,14,446,42],fill=cc("#EFE8D2"))
    d.polygon([(0,gy),(W,gy-24),(W,H),(0,H)],fill=cc("#35422E" if night else "#7C7E24"))
    random.seed(7)
    for _ in range(110):
        x=random.uniform(0,W); y=random.uniform(gy-18,H-2); r=random.uniform(3,12)
        d.ellipse([x-r,y-r*0.3,x+r,y+r*0.3],fill=cc("#46543A" if night else random.choice(["#8A8C30","#6B6E1E","#84862E"])))
    # organic cobble street, bent
    d.polygon([(120,H),(205,gy-16),(300,gy-20),(395,H)],fill=cc("#5A5348" if night else "#9A9584"))
    random.seed(11)
    for _ in range(150):
        t=random.random(); y=gy-18+t*(H-gy+16); cx=252+18*math.sin(t*2.2); half=48+t*85
        x=cx+random.uniform(-half,half); r=random.uniform(2.5,5.5)*(0.6+t)
        d.ellipse([x-r,y-r*0.38,x+r,y+r*0.38],fill=cc(random.choice(["#6A6356","#7A7264"] if night else ["#A8A28E","#8E8876","#B2AC98"])))
    # houses with shingle rows/timber/stone base/lit windows
    for hx,hs,wall,roof in [(6,1.0,"#97755A","#65584C"),(96,0.82,"#A88A66","#7A5C48"),(356,1.08,"#86684E","#5C4E44")]:
        base=gy-4; hw=86*hs; hh=70*hs
        d.rectangle([hx,base-14*hs,hx+hw,base],fill=cc("#6E6A5E" if not night else "#4A463E"))
        d.rectangle([hx,base-hh,hx+hw,base-12*hs],fill=cc(wall if not night else "#5E4A3A"))
        for tx in (hx+4,hx+hw/2-2,hx+hw-8): d.rectangle([tx,base-hh,tx+4,base-12*hs],fill=cc("#4F3826"))
        d.polygon([(hx-8,base-hh),(hx+hw/2,base-hh-42*hs),(hx+hw+8,base-hh)],fill=cc(roof if not night else "#443C36"))
        for i in range(4):
            yy=base-hh-(8+i*9)*hs; inset=(8+i*9)*hs
            d.line([(hx-4+inset,yy),(hx+hw+4-inset,yy)],fill=cc("#4F463E"),width=2)
        d.rectangle([hx+hw*0.40,base-38*hs,hx+hw*0.60,base],fill=cc("#4F2913"))
        wc="#F0BE62" if night else "#E8DDBE"
        for wx in (hx+hw*0.13,hx+hw*0.70):
            d.rectangle([wx,base-56*hs,wx+13*hs,base-42*hs],fill=cc(wc))
            d.line([(wx+6*hs,base-56*hs),(wx+6*hs,base-42*hs)],fill=cc("#4F3826"),width=1)
    # market stalls with striped awnings
    for sx,aw in [(168,"#8C4A4A"),(292,"#5E6B7A")]:
        base=gy-8
        d.rectangle([sx,base-30,sx+52,base-14],fill=cc("#8A653E" if not night else "#5C4630"))
        for px in (sx+2,sx+47): d.rectangle([px,base-52,px+3,base],fill=cc("#6B4A2E"))
        for i in range(6):
            d.polygon([(sx-3+i*10,base-52),(sx+7+i*10,base-52),(sx+10+i*10,base-42),(sx+i*10,base-42)],
                      fill=cc(aw if i%2 else "#E4D8B8") if not night else cc("#5E3E3E" if i%2 else "#8A8068"))
        random.seed(sx)
        for _ in range(12):
            gx=sx+random.uniform(4,46); gy2=base-random.uniform(30,38)
            d.ellipse([gx-3,gy2-3,gx+3,gy2+3],fill=cc(random.choice(["#C07A3A","#7A8A3A","#A85F3D"])))
    # well, lamps, trees, bushes, fences, crates/barrels
    d.ellipse([226,gy-26,258,gy-12],fill=cc("#7A7668" if not night else "#55524A"))
    d.rectangle([232,gy-52,236,gy-22],fill=cc("#6B4A2E")); d.rectangle([248,gy-52,252,gy-22],fill=cc("#6B4A2E"))
    d.polygon([(226,gy-52),(242,gy-66),(258,gy-52)],fill=cc("#65584C" if not night else "#443C36"))
    for lx in (150,332):
        d.rectangle([lx,gy-56,lx+3,gy],fill=cc("#3A3230"))
        d.ellipse([lx-7,gy-70,lx+10,gy-53],fill=cc("#F0BE62" if night else "#E8DDBE"))
        if night: d.ellipse([lx-26,gy-86,lx+29,gy-40],outline=cc("#8A6E30"))
    for tx,ts in [(196,0.8),(452,1.0)]:
        d.rectangle([tx-3,gy-38*ts,tx+3,gy],fill=cc("#5C4030"))
        for dx,dy,rr in [(0,-72,32),(-22,-54,22),(22,-54,22),(0,-44,25)]:
            d.ellipse([tx+(dx-rr)*ts,gy+(dy-rr*0.82)*ts,tx+(dx+rr)*ts,gy+(dy+rr*0.82)*ts],fill=cc("#4E6136" if not night else "#31402A"))
    for bx in (44,132,318,420):
        d.ellipse([bx-17,gy-15,bx+17,gy+2],fill=cc("#55663A" if not night else "#36452E"))
    for fx in range(8,92,15): d.rectangle([fx,gy-17,fx+4,gy-2],fill=cc("#6B4A2E"))
    d.rectangle([8,gy-13,90,gy-10],fill=cc("#6B4A2E"))
    for cx,cy in [(120,gy-16),(138,gy-12),(352,gy-14)]:
        d.rectangle([cx,cy-14,cx+16,cy],fill=cc("#9A7A4E" if not night else "#6B5638"))
        d.line([(cx,cy-14),(cx+16,cy)],fill=cc("#6B4A2E"),width=1)
    d.ellipse([404,gy-24,424,gy-2],fill=cc("#8A653E" if not night else "#5C4630"))

def render(placements,path,night=False):
    W,H,gy=480,270,238
    img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img); backdrop(d,W,H,gy,night)
    yaw=math.radians(-22); polys=[]
    for name,ox,oz,scale in placements:
        parts,h=built[name]
        sx=240+(ox*math.cos(yaw)-oz*math.sin(yaw))*scale; sy=gy+(ox*math.sin(yaw)+oz*math.cos(yaw))*scale*0.32
        d.ellipse([sx-0.30*scale,sy-4,sx+0.30*scale,sy+5],fill=tuple(int(v*255) for v in C("#2A3624" if night else "#5E6018")))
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
                if night: li*=0.60
                polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys: d.polygon(pts,fill=col)
    img.save(path); return img

scene=[("elder_idle",-2.90,-0.85,62),("alba_innkeeper_idle",-1.85,-0.95,63),
       ("merchant_walk",-0.55,0.15,70),("child_walk",0.30,0.45,72),
       ("herbalist_idle",1.75,-0.70,64),("guard_idle",2.55,-0.85,63),
       ("farmer_walk",-2.15,0.50,68),("fisher_idle",3.35,-0.10,66),
       ("smith_idle",-3.30,-0.25,64),("priest_walk",0.95,0.55,68)]
render(scene,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,os.path.join(OUT,"proof_scene_480x270_night.png"),night=True)

# preview sheet: idle row + walk row, labelled, 960x540
sheet=Image.new("RGB",(960,540),tuple(int(v*255) for v in C("#E8E2D2"))); sd=ImageDraw.Draw(sheet)
for row,pose in enumerate(("idle","walk")):
    for i,(name,_) in enumerate(ROLES):
        cell=render([(name+"_"+pose,0,0,105)],os.path.join(OUT,"_cell.png"))
        sheet.paste(cell.crop((165,55,315,270)).resize((92,230),Image.NEAREST),(i*96+2,row*268+4))
        sd.text((i*96+6,row*268+238),name.replace("_innkeeper","")[:11],fill=(40,30,20))
        sd.text((i*96+6,row*268+250),pose,fill=(90,70,50))
sheet.save(os.path.join(OUT,"preview_sheet.png")); os.remove(os.path.join(OUT,"_cell.png"))

json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(anchors_all,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"asset":n,"x":x,"z":z,"scale_px_per_m":s} for n,x,z,s in scene],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)

# verify GLBs re-parse
for name in built:
    data=open(os.path.join(OUT,name+".glb"),"rb").read()
    magic,ver,ln=struct.unpack("<III",data[:12]); assert magic==0x46546C67 and ln==len(data),name
    jl,jt=struct.unpack("<II",data[12:20]); g=json.loads(data[20:20+jl])
    assert any(n["name"]=="COL_capsule" for n in g["nodes"]),name
print("GLB re-parse OK",len(built))
