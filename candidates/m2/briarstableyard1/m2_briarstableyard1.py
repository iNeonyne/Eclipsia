#!/usr/bin/env python3
"""M2 briarstableyard1: Briarford stable yard kit (Ch1). Stable shell cutaway, stalls, hay, trough, cart, fences/gate, barrels, tack, lanterns, horse, organic yard ground. Python-authored (not Marmor/Blender), vertex colours flat, metres +Y base y=0 facing -Z. Scaffold helpers adapted from m2_briarquest1.py (own studio pack), disclosed. Candidate only."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2briarstableyard1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def quad(a,b,c,d,col): return [([a,b,c],col),([a,c,d],col)]
def lathe(profile,col,n=16,cx=0.0,cz=0.0,arc=None):
    a0,a1=arc if arc else (0,2*math.pi); rings=[]
    for e in profile:
        y,rx,rz=e[0],e[1],e[2]; ox=e[3] if len(e)>3 else cx; oz=e[4] if len(e)>4 else cz
        rings.append([(ox+rx*math.cos(a0+(a1-a0)*i/n),y,oz+rz*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1 if arc else n)])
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
    v=(d[1]*u[2]-d[2]*u[1],d[2]*u[0]-d[0]*u[2],d[0]*u[1]-d[1]*u[0]); rings=[]
    for p,r in ((p0,r0),(p1,r1)):
        rings.append([tuple(p[i]+r*(math.cos(2*math.pi*k/n)*u[i]+flat*math.sin(2*math.pi*k/n)*v[i]) for i in range(3)) for k in range(n)])
    tr=[]
    for i in range(n):
        j=(i+1)%n; tr+=quad(rings[0][i],rings[0][j],rings[1][j],rings[1][i],col)
    for i in range(1,n-1):
        tr.append(([rings[1][0],rings[1][i+1],rings[1][i]],col)); tr.append(([rings[0][0],rings[0][i],rings[0][i+1]],col))
    return tr
def prism(x0,x1,y0,y1,z0,z1,col,inset=0.05):
    b=[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)]
    t=[(x0+inset,y1,z0+inset),(x1-inset,y1,z0+inset),(x1-inset,y1,z1-inset),(x0+inset,y1,z1-inset)]; tr=[]
    for i in range(4):
        j=(i+1)%4; tr+=quad(b[i],b[j],t[j],t[i],col)
    tr+=quad(t[0],t[1],t[2],t[3],col); tr+=quad(b[3],b[2],b[1],b[0],col); return tr
def roof(x0,x1,y,z0,z1,h,col):
    zm=(z0+z1)/2; tr=[]
    tr+=quad((x0,y,z0),(x1,y,z0),(x1,y+h,zm),(x0,y+h,zm),col)
    tr+=quad((x1,y,z1),(x0,y,z1),(x0,y+h,zm),(x1,y+h,zm),col)
    tr.append(([(x0,y,z0),(x0,y+h,zm),(x0,y,z1)],col)); tr.append(([(x1,y,z1),(x1,y+h,zm),(x1,y,z0)],col)); return tr
def write_glb(path,name,parts,anchors,col_h=1.8,col_r=0.34):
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
    for an,xyz in anchors.items(): nodes.append({"name":an,"translation":xyz});root.append(len(nodes)-1)
    root.append(add_mesh("COL_capsule",lathe([(0,col_r,col_r),(col_h,col_r*0.92,col_r*0.92)],C("#FF00FF"),14),{"collision_proxy":True,"hide_in_game":True}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_briarstableyard1.py python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],"nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],"materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.95},"doubleSided":True}],"extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)));f.write(struct.pack("<II",len(js),0x4E4F534A));f.write(js);f.write(struct.pack("<II",len(buf),0x004E4942));f.write(buf)
def render(items,path,W=480,H=270,night=False,gy=238,labels=None):
    img=Image.new("RGB",(W,H),tuple(int(v*255) for v in (C("#263650") if night else C("#C3CFB8"))))
    d=ImageDraw.Draw(img);yaw=math.radians(-20);polys=[]
    for tris,ox,oz,sc in items:
        for vs,c in tris:
            pts=[];depth=0
            for (x,y,z) in vs:
                X=x+ox;Z=z+oz;rx=X*math.cos(yaw)-Z*math.sin(yaw);rz=X*math.sin(yaw)+Z*math.cos(yaw)
                pts.append((W/2+rx*sc,gy-y*sc-rz*sc*0.30));depth+=rz
            (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=vs
            ux,uy,uz=x2-x1,y2-y1,z2-z1;vx,vy,vz=x3-x1,y3-y1,z3-z1
            nx,ny,nz=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx;nl=math.sqrt(nx*nx+ny*ny+nz*nz) or 1
            li=0.70+0.32*max(0,(nx*0.4+ny*0.75-nz*0.5)/nl)
            if night: li*=0.60
            polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys: d.polygon(pts,fill=col)
    if night:
        glow=Image.new("RGBA",(W,H),(0,0,0,0));gd=ImageDraw.Draw(glow)
        for gx in (W/2-130,W/2+150): gd.ellipse([gx-75,gy-160,gx+75,gy+15],fill=(240,190,98,42))
        img=Image.alpha_composite(img.convert("RGBA"),glow).convert("RGB");d=ImageDraw.Draw(img)
    if labels:
        for txt,x in labels: d.text((x,H-16),txt,fill=(240,235,220) if night else (50,40,30))
    img.save(path);return img
def flat(parts): return [t for tr in parts.values() for t in tr]
WOOD="#6B4A2E";DARK="#4F2913";PLANK="#8A653E";PLANK2="#9A7A4E";STONE="#878579";HAY="#C9A85E";HAY2="#B99A52"

def stable_shell():
    p={}
    # cutaway: back wall + side returns, open front (-Z), stone base, timber frame, roof set back
    p["stone_base_back"]=prism(-2.6,2.6,0,0.5,1.15,1.55,C(STONE),0.03)
    p["back_wall"]=prism(-2.6,2.6,0.5,2.55,1.22,1.52,C("#DCC7A4"),0.04)
    for s,sg in (("L",-1),("R",1)):
        p[f"side_wall_{s}"]=prism(sg*2.6-0.16,sg*2.6+0.16,0,2.35,-0.55,1.5,C("#E3D3B4"),0.04)
        p[f"side_stone_{s}"]=prism(sg*2.6-0.20,sg*2.6+0.20,0,0.5,-0.6,1.55,C("#8A8578"),0.03)
        p[f"front_post_{s}"]=tube((sg*2.45,0,-0.55),(sg*2.45,2.62,-0.55),0.11,0.09,C(WOOD),9)
        p[f"brace_{s}"]=tube((sg*2.45,1.75,-0.55),(sg*1.85,2.45,-0.55),0.055,0.045,C(WOOD),8)
    p["front_beam"]=tube((-2.55,2.58,-0.55),(2.55,2.58,-0.55),0.10,0.10,C(WOOD),9)
    p["mid_post"]=tube((0,0,-0.55),(0,2.58,-0.55),0.09,0.08,C(WOOD),9)
    # roof: full gable but front slope starts behind beam line so interior reads (cutaway convention)
    p["roof"]=roof(-2.95,2.95,2.62,-0.85,1.85,1.05,C("#7A6450"))
    for i in range(5):
        t=i/5;y=2.62+1.05*t;z=-0.85+1.35*t
        p[f"shingle_row_{i}"]=tube((-2.9,y+0.02,z-0.05),(2.9,y+0.02,z-0.05),0.045,0.045,C("#5E4C3E"),7)
    p["ridge"]=tube((-2.95,3.68,0.5),(2.95,3.68,0.5),0.07,0.07,C("#5C4030"),8)
    # timber uprights/diagonals on back wall, lit windows
    for i,tx in enumerate([-2.1,-1.05,0,1.05,2.1]):
        p[f"timber_{i}"]=tube((tx,0.5,1.18),(tx,2.5,1.18),0.055,0.05,C("#5C4030"),7)
    p["timber_rail"]=tube((-2.55,1.95,1.18),(2.55,1.95,1.18),0.05,0.05,C("#5C4030"),7)
    for i,wx in enumerate([-1.6,1.6]):
        p[f"window_{i}"]=ball(wx,1.95,1.16,0.30,C("#F0BE62"),sy=1.1,sz=0.18,n=11)
        p[f"window_cross_{i}"]=tube((wx,1.66,1.10),(wx,2.24,1.10),0.022,0.022,C("#5C4030"),6)+tube((wx-0.26,1.95,1.10),(wx+0.26,1.95,1.10),0.022,0.022,C("#5C4030"),6)
    # hay loft glimpse right-back + ladder
    p["loft"]=prism(0.9,2.5,2.05,2.20,0.55,1.45,C(PLANK),0.02)
    for i,(hx,hz) in enumerate([(1.25,1.0),(1.85,1.05),(1.55,0.75)]):
        p[f"loft_hay_{i}"]=ball(hx,2.38,hz,0.34,C(HAY if i%2 else HAY2),sy=0.72,n=11)
    p["ladder"]=tube((0.95,0,0.35),(1.05,2.12,0.62),0.04,0.035,C(WOOD),8)+tube((1.35,0,0.35),(1.45,2.12,0.62),0.04,0.035,C(WOOD),8)
    for i in range(5):
        t=0.15+i*0.18;p[f"rung_{i}"]=tube((0.95+0.1*t,2.12*t,0.35+0.27*t),(1.35+0.1*t,2.12*t,0.35+0.27*t),0.028,0.028,C(PLANK2),7)
    # half-door ajar left front, horseshoe sign, hanging lanterns on beam
    p["half_door"]=prism(-2.45,-1.55,0,1.15,-0.78,-0.62,C("#7A4A3E"),0.03)
    p["door_rail"]=tube((-2.42,0.92,-0.82),(-1.58,0.92,-0.82),0.035,0.035,C(DARK),7)
    p["horseshoe"]=tube((-0.16,2.30,-0.68),(-0.16,2.02,-0.68),0.035,0.035,C("#4A423E"),8)+tube((0.16,2.30,-0.68),(0.16,2.02,-0.68),0.035,0.035,C("#4A423E"),8)+tube((-0.16,2.02,-0.68),(0.16,2.02,-0.68),0.035,0.035,C("#4A423E"),8)
    for i,lx in enumerate([-1.7,1.7]):
        p[f"beam_lantern_{i}"]=ball(lx,2.22,-0.72,0.14,C("#F0BE62"),sy=1.2,n=11)
        p[f"beam_lantern_cap_{i}"]=tube((lx,2.36,-0.72),(lx,2.52,-0.72),0.15,0.02,C("#3A3230"),9)
    anchors={"anchor_door":[-2.0,0.9,-0.7],"anchor_lantern_L":[-1.7,2.22,-0.72],"anchor_lantern_R":[1.7,2.22,-0.72],"anchor_loft":[1.7,2.2,1.0],"anchor_interact":[0,1.0,-1.2]}
    return p,anchors
def stalls():
    p={}
    for i in range(3):
        cx=-1.7+i*1.7
        p[f"stall_back_{i}"]=prism(cx-0.78,cx+0.78,0,1.55,0.72,0.88,C(PLANK),0.03)
        for r in range(3):
            p[f"stall_plank_{i}_{r}"]=tube((cx-0.75,0.35+r*0.45,0.68),(cx+0.75,0.35+r*0.45,0.68),0.03,0.03,C(WOOD),7)
        p[f"stall_gate_{i}"]=prism(cx-0.62,cx+0.62,0,1.02,-0.72,-0.58,C("#7A5A3A"),0.03)
        p[f"gate_rail_{i}"]=tube((cx-0.62,0.82,-0.76),(cx+0.62,0.82,-0.76),0.035,0.035,C(DARK),7)+tube((cx-0.62,0.30,-0.76),(cx+0.62,0.30,-0.76),0.035,0.035,C(DARK),7)
        p[f"bedding_{i}"]=ball(cx,0.10,0.05,0.72,C(HAY2),sy=0.22,sz=0.85,n=11)
        p[f"hay_pile_{i}"]=ball(cx-0.35,0.30,0.45,0.34,C(HAY),sy=0.7,n=11)
        p[f"bucket_{i}"]=lathe([(0,0.15,0.15),(0.30,0.18,0.18)],C("#5A6E5E" if i%2 else "#6E5A7A"),11,cx=cx+0.48,cz=-0.35)
        p[f"name_board_{i}"]=prism(cx-0.30,cx+0.30,1.12,1.34,-0.76,-0.66,C("#EFE3CC"),0.015)
    for i,dx in enumerate([-2.55,-0.85,0.85,2.55]):
        p[f"divider_{i}"]=prism(dx-0.07,dx+0.07,0,1.5,-0.72,0.88,C(WOOD),0.02)
        p[f"divider_post_{i}"]=tube((dx,0,-0.72),(dx,1.72,-0.72),0.065,0.055,C(WOOD),8)
        p[f"post_ball_{i}"]=ball(dx,1.78,-0.72,0.085,C(PLANK2),n=10)
    anchors={"anchor_stall_0":[-1.7,0.8,-0.7],"anchor_stall_1":[0,0.8,-0.7],"anchor_stall_2":[1.7,0.8,-0.7],"anchor_interact":[0,0.9,-1.3]}
    return p,anchors
def hay_bales():
    p={}
    # round bales (tapered cylinders axis X) + rectangular bales stacked
    for i,(cx,cy,cz,r) in enumerate([(-0.75,0.55,0.1,0.55),(0.45,0.55,0.25,0.52),(-0.15,1.45,0.18,0.48)]):
        p[f"round_bale_{i}"]=tube((cx-0.45,cy,cz),(cx+0.45,cy,cz),r,r*0.96,C(HAY if i%2 else HAY2),13)
        for j in range(3):
            p[f"bale_band_{i}_{j}"]=tube((cx-0.30+j*0.30,cy-r*0.92,cz),(cx-0.30+j*0.30,cy+r*0.92,cz),0.022,0.022,C("#8A6A3E"),6)
    for i,(x0,y0,z0) in enumerate([(1.05,0,-0.25),(1.12,0.46,-0.18),(0.95,0,0.42)]):
        p[f"rect_bale_{i}"]=prism(x0,x0+0.95,y0,y0+0.44,z0,z0+0.55,C(HAY2 if i%2 else HAY),0.07)
        p[f"rect_band_{i}"]=tube((x0+0.48,y0,z0-0.02),(x0+0.48,y0+0.44,z0-0.02),0.02,0.02,C("#8A6A3E"),6)
    p["pitchfork"]=tube((-1.45,0,-0.35),(-1.15,1.35,-0.15),0.028,0.022,C(WOOD),8)
    for i,dx in enumerate([-0.09,0,0.09]):
        p[f"fork_tine_{i}"]=tube((-1.15+dx,1.35,-0.15),(-1.10+dx,1.62,-0.12),0.012,0.006,C("#4A423E"),6)
    random.seed(5);straw=[]
    for i in range(36):
        x=random.uniform(-1.5,2.0);z=random.uniform(-0.7,0.9)
        straw+=tube((x,0.03,z),(x+random.uniform(-0.22,0.22),0.05,z+random.uniform(-0.12,0.12)),0.016,0.008,C(HAY),6)
    p["straw_scatter"]=straw
    return p,{"anchor_hay_top":[-0.15,1.95,0.18],"anchor_interact":[0,0.8,-1.0]}
def trough():
    p={}
    p["trough_body"]=prism(-0.95,0.95,0.18,0.62,-0.34,0.34,C(PLANK),0.06)
    p["trough_rim"]=prism(-1.02,1.02,0.58,0.70,-0.40,0.40,C(WOOD),0.04)
    p["water"]=ball(0,0.62,0,0.82,C("#5E7A7E"),sy=0.10,sz=0.38,n=13)
    for i,(lx,lz) in enumerate([(-0.75,-0.22),(0.75,-0.22),(-0.75,0.22),(0.75,0.22)]):
        p[f"leg_{i}"]=tube((lx,0,lz),(lx,0.30,lz),0.055,0.045,C(WOOD),8)
    for i,bx in enumerate([-0.65,0,0.65]):
        p[f"band_{i}"]=tube((bx,0.16,-0.38),(bx,0.66,-0.38),0.025,0.025,C("#4A423E"),7)
    # hand pump at right end
    p["pump_post"]=tube((1.25,0,0.1),(1.25,1.15,0.1),0.075,0.06,C("#4A5A52"),10)
    p["pump_spout"]=tube((1.25,1.02,0.1),(0.82,0.92,0.02),0.045,0.035,C("#4A5A52"),9)
    p["pump_handle"]=tube((1.25,1.15,0.1),(1.72,1.42,0.1),0.028,0.022,C("#3A3230"),8)
    p["pump_knob"]=ball(1.74,1.44,0.1,0.055,C(WOOD),n=10)
    p["bucket"]=lathe([(0,0.17,0.17),(0.34,0.20,0.20)],C("#6E5A7A"),12,cx=1.45,cz=-0.45)
    p["bucket_water"]=ball(1.45,0.34,-0.45,0.17,C("#5E7A7E"),sy=0.25,n=11)
    p["puddle"]=ball(-0.4,0.015,-0.75,0.55,C("#6E8284"),sy=0.05,sz=0.6,n=12)
    return p,{"anchor_water":[0,0.66,0],"anchor_pump":[1.25,1.15,0.1],"anchor_interact":[0,0.7,-1.0]}
def cart():
    p={}
    p["bed"]=prism(-1.05,1.05,0.72,0.88,-0.58,0.58,C(PLANK),0.04)
    for i in range(4):
        p[f"bed_plank_{i}"]=tube((-1.02,0.90,-0.42+i*0.28),(1.02,0.90,-0.42+i*0.28),0.025,0.025,C(WOOD),7)
    for s,sg in (("L",-1),("R",1)):
        p[f"side_rail_{s}"]=tube((-1.05,1.28,sg*0.58),(1.05,1.28,sg*0.58),0.04,0.04,C(WOOD),8)
        for i,px in enumerate([-0.95,-0.32,0.32,0.95]):
            p[f"rail_post_{s}_{i}"]=tube((px,0.88,sg*0.58),(px,1.28,sg*0.58),0.032,0.028,C(WOOD),7)
        # big spoked wheel
        wz=sg*0.68
        p[f"wheel_rim_{s}"]=lathe([(0.06,0.62,0.05),(0.68,0.66,0.05),(1.30,0.62,0.05)],C(WOOD),16,cz=wz) if False else tube((-0.62,0.68,wz),(0.62,0.68,wz),0.045,0.045,C(WOOD),8)
        # rim as torus-ish segments in XY plane
        rim=[]
        for i in range(14):
            a0=2*math.pi*i/14;a1=2*math.pi*(i+1)/14
            rim+=tube((0.64*math.cos(a0),0.68+0.64*math.sin(a0),wz),(0.64*math.cos(a1),0.68+0.64*math.sin(a1),wz),0.045,0.045,C("#5C4030"),7)
        p[f"wheel_rim_{s}"]=rim
        spokes=[]
        for i in range(7):
            a=2*math.pi*i/7;spokes+=tube((0,0.68,wz),(0.60*math.cos(a),0.68+0.60*math.sin(a),wz),0.028,0.022,C(PLANK2),7)
        p[f"wheel_spokes_{s}"]=spokes
        p[f"wheel_hub_{s}"]=ball(0,0.68,wz,0.11,C(DARK),sz=0.7,n=11)
    p["axle"]=tube((0,0.68,-0.72),(0,0.68,0.72),0.05,0.05,C(DARK),9)
    for s,sg in (("L",-1),("R",1)):
        p[f"shaft_{s}"]=tube((1.0,0.80,sg*0.42),(2.05,0.38,sg*0.50),0.04,0.03,C(WOOD),8)
    p["shaft_bar"]=tube((2.02,0.40,-0.52),(2.02,0.40,0.52),0.035,0.035,C(WOOD),8)
    p["hay_load"]=ball(-0.25,1.18,0,0.72,C(HAY),sy=0.62,sz=0.78,n=13)
    p["hay_load2"]=ball(0.45,1.08,0.1,0.5,C(HAY2),sy=0.6,sz=0.8,n=12)
    p["sack"]=ball(0.82,1.05,-0.25,0.30,C("#B49A72"),sy=0.85,n=11)
    p["lantern"]=ball(-1.18,1.12,-0.62,0.11,C("#F0BE62"),sy=1.2,n=11)
    return p,{"anchor_bed":[0,0.95,0],"anchor_shaft":[2.02,0.4,0],"anchor_lantern":[-1.18,1.12,-0.62],"anchor_interact":[0,0.9,-1.1]}
def fence_gate():
    p={}
    # two fence runs with central gate ajar; posts tapered, two rails, slight height jitter
    random.seed(9)
    for side,(x0,x1) in enumerate([(-3.4,-0.85),(0.85,3.4)]):
        n=6
        for i in range(n):
            x=x0+(x1-x0)*i/(n-1);h=1.02+random.uniform(-0.05,0.05)
            p[f"post_{side}_{i}"]=tube((x,0,0),(x,h,0),0.06,0.048,C(WOOD),8)
            p[f"post_cap_{side}_{i}"]=ball(x,h+0.03,0,0.07,C(PLANK2),sy=0.75,n=10)
        for r,ry in enumerate([0.42,0.82]):
            p[f"rail_{side}_{r}"]=tube((x0,ry,0.05),(x1,ry+0.03,0.05),0.038,0.038,C(PLANK),8)
    # gate posts taller + gate frame swung toward -Z (ajar, baked pose)
    for s,sg in (("L",-1),("R",1)):
        p[f"gate_post_{s}"]=tube((sg*0.85,0,0),(sg*0.85,1.42,0),0.085,0.07,C("#5C4030"),9)
        p[f"gate_post_cap_{s}"]=tube((sg*0.85,1.42,0),(sg*0.85,1.62,0),0.13,0.02,C("#6E5A4A"),9)
        p[f"gate_lantern_{s}"]=ball(sg*0.85,1.28,-0.22,0.105,C("#F0BE62"),sy=1.2,n=11)
    # gate panel from left hinge, angled
    gx, gz = -0.85, 0.0; ang=math.radians(38); L=1.62
    ex,ez=gx+L*math.cos(ang),gz-L*math.sin(ang)
    for r,ry in enumerate([0.28,0.62,0.96]):
        p[f"gate_rail_{r}"]=tube((gx,ry,gz),(ex,ry,ez),0.04,0.04,C("#7A5A3A"),8)
    for i in range(5):
        t=i/4;x=gx+L*t*math.cos(ang);z=gz-L*t*math.sin(ang)
        p[f"gate_picket_{i}"]=tube((x,0.14,z),(x,1.12,z),0.038,0.03,C(PLANK2),7)
    p["gate_diag"]=tube((gx,0.24,gz),(ex,1.0,ez),0.032,0.032,C(WOOD),7)
    p["latch"]=ball(ex,0.78,ez,0.055,C("#4A423E"),n=10)
    # hedge blobs behind fence ends
    for i,(hx,hz) in enumerate([(-3.1,0.45),(-2.3,0.55),(2.4,0.55),(3.15,0.45)]):
        p[f"hedge_{i}"]=ball(hx,0.42,hz,0.52,C("#55663A"),sy=0.78,n=11)
    return p,{"anchor_gate":[0,0.8,-0.4],"anchor_lantern_L":[-0.85,1.28,-0.22],"anchor_lantern_R":[0.85,1.28,-0.22],"anchor_interact":[0,0.8,-1.0]}
def barrels_crates():
    p={}
    for i,(cx,cz,r,h) in enumerate([(-0.85,0.15,0.30,0.78),(-0.18,0.38,0.27,0.70),(0.42,0.10,0.32,0.84)]):
        p[f"barrel_{i}"]=lathe([(0,r*0.86,r*0.86),(h*0.5,r,r),(h,r*0.86,r*0.86)],C(PLANK if i%2 else "#7A5A3A"),13,cx=cx,cz=cz)
        p[f"barrel_band_{i}"]=lathe([(h*0.42,r*1.01,r*1.01),(h*0.56,r*1.01,r*1.01)],C("#4A423E"),13,cx=cx,cz=cz)
        p[f"barrel_top_{i}"]=ball(cx,h,cz,r*0.84,C(PLANK2),sy=0.18,n=12)
    p["crate_a"]=prism(0.95,1.55,0,0.58,-0.28,0.32,C(PLANK2),0.05)
    p["crate_b"]=prism(1.05,1.50,0.58,1.02,-0.18,0.27,C(PLANK),0.05)
    p["crate_c"]=prism(-1.55,-1.02,0,0.50,-0.45,0.08,C("#A8855A"),0.05)
    for i,(sx,sz) in enumerate([(0.95,-0.62),(1.42,-0.55),(-0.55,-0.55)]):
        p[f"sack_{i}"]=ball(sx,0.28,sz,0.32,C("#B49A72" if i%2 else "#A88C64"),sy=0.88,n=11)
        p[f"sack_tie_{i}"]=tube((sx,0.52,sz),(sx,0.64,sz),0.07,0.045,C("#8A6A3E"),9)
    p["feed_scoop"]=ball(0.42,0.92,0.10,0.13,C("#C9A85E"),sy=0.45,n=10)
    return p,{"anchor_top_crate":[1.27,1.02,0.05],"anchor_interact":[0,0.7,-1.0]}
def tack_rack():
    p={}
    p["back_board"]=prism(-1.05,1.05,0.55,1.85,0.30,0.44,C(PLANK),0.03)
    for s,sg in (("L",-1),("R",1)):
        p[f"leg_{s}"]=tube((sg*0.95,0,0.05),(sg*0.95,1.9,0.38),0.055,0.045,C(WOOD),8)
    p["top_rail"]=tube((-1.08,1.88,0.30),(1.08,1.88,0.30),0.045,0.045,C(WOOD),8)
    # three saddles on pegs: seat lathe arc + flaps + stirrup straps
    for i,cx in enumerate([-0.68,0,0.68]):
        col=["#7A4A3E","#5E4030","#8A5A44"][i]
        p[f"saddle_seat_{i}"]=ball(cx,1.42,0.02,0.30,C(col),sy=0.55,sz=0.85,n=12)
        p[f"saddle_pommel_{i}"]=ball(cx,1.58,-0.20,0.09,C(col),sy=0.9,n=10)
        p[f"saddle_blanket_{i}"]=prism(cx-0.34,cx+0.34,0.92,1.30,-0.16,0.22,C(["#7A5A6E","#5A6E5E","#6E5A7A"][i]),0.05)
        for s,sg in (("L",-1),("R",1)):
            p[f"stirrup_strap_{i}_{s}"]=tube((cx+sg*0.28,1.30,0.0),(cx+sg*0.32,0.78,0.0),0.025,0.02,C(DARK),7)
            p[f"stirrup_{i}_{s}"]=ball(cx+sg*0.32,0.72,0.0,0.075,C("#4A423E"),sy=1.15,sz=0.45,n=10)
        p[f"bridle_{i}"]=tube((cx-0.14,1.78,0.22),(cx-0.14,1.18,0.16),0.018,0.014,C(DARK),7)+tube((cx+0.14,1.78,0.22),(cx+0.14,1.18,0.16),0.018,0.014,C(DARK),7)+tube((cx-0.14,1.18,0.16),(cx+0.14,1.18,0.16),0.016,0.016,C(DARK),7)
    # grooming shelf: jars, brushes, folded blankets, boots
    p["shelf"]=prism(-1.0,1.0,0.42,0.52,-0.28,0.28,C(PLANK2),0.03)
    for i,(jx,jc) in enumerate([(-0.78,"#9A5A4A"),(-0.52,"#5A6E5E"),(0.55,"#6E5A7A")]):
        p[f"jar_{i}"]=lathe([(0.52,0.085,0.085),(0.74,0.095,0.095)],C(jc),11,cx=jx,cz=-0.05)
    p["brushes"]=tube((-0.15,0.56,-0.12),(0.12,0.60,-0.05),0.035,0.03,C(WOOD),8)+tube((-0.12,0.56,0.08),(0.15,0.60,0.12),0.035,0.03,C(PLANK2),8)
    p["blanket_stack"]=prism(0.68,1.0,0.52,0.82,-0.22,0.18,C("#7A5A6E"),0.05)
    for s,sg in (("L",-1),("R",1)):
        p[f"boot_{s}"]=tube((-0.72+sg*0.14,0, -0.42),(-0.72+sg*0.14,0.42,-0.42),0.075,0.065,C("#3A2E28"),10)+ball(-0.72+sg*0.14,0.06,-0.58,0.075,C("#3A2E28"),sy=0.6,sz=1.7,n=10)
    return p,{"anchor_saddle_mid":[0,1.42,0.02],"anchor_interact":[0,1.0,-1.0]}
def lantern_stand():
    p={}
    for i,(cx,cz,h) in enumerate([(-0.85,0,2.05),(0.85,0.25,1.75)]):
        p[f"post_{i}"]=tube((cx,0,cz),(cx,h,cz),0.055,0.042,C("#3A3230"),9)
        p[f"base_{i}"]=lathe([(0,0.22,0.22),(0.30,0.13,0.13)],C("#4A423E"),11,cx=cx,cz=cz)
        p[f"arm_{i}"]=tube((cx,h,cz),(cx+(0.42 if i==0 else -0.42),h+0.06,cz-0.18),0.032,0.026,C("#3A3230"),8)
        lx=cx+(0.42 if i==0 else -0.42)
        p[f"lantern_{i}"]=ball(lx,h-0.22,cz-0.18,0.15,C("#F0BE62"),sy=1.22,n=12)
        p[f"lantern_cap_{i}"]=tube((lx,h-0.04,cz-0.18),(lx,h+0.10,cz-0.18),0.17,0.02,C("#3A3230"),10)
        p[f"lantern_cage_{i}"]=tube((lx-0.14,h-0.38,cz-0.18),(lx-0.14,h-0.06,cz-0.18),0.016,0.016,C("#3A3230"),6)+tube((lx+0.14,h-0.38,cz-0.18),(lx+0.14,h-0.06,cz-0.18),0.016,0.016,C("#3A3230"),6)
    p["sign"]=prism(-0.42,0.42,1.18,1.44,-0.10,0.0,C("#7A5A3A"),0.02)
    p["sign_horseshoe"]=tube((-0.10,1.38,-0.13),(-0.10,1.22,-0.13),0.022,0.022,C("#EFE3CC"),7)+tube((0.10,1.38,-0.13),(0.10,1.22,-0.13),0.022,0.022,C("#EFE3CC"),7)+tube((-0.10,1.22,-0.13),(0.10,1.22,-0.13),0.022,0.022,C("#EFE3CC"),7)
    return p,{"anchor_lantern_0":[-0.43,1.83,-0.18],"anchor_lantern_1":[0.43,1.53,0.07],"anchor_sign":[0,1.31,-0.1]}
def horse():
    p={};body="#7A5A44";dark="#4A3428"
    # body along X, head toward -X/-Z slight, tapered lathe rotated via tube chain of balls
    p["body"]=tube((-0.72,1.28,0),(0.72,1.32,0),0.34,0.36,C(body),13,flat=0.82)
    p["chest"]=ball(-0.72,1.28,0,0.36,C(body),sy=1.05,sz=0.85,n=13)
    p["hind"]=ball(0.74,1.32,0,0.38,C("#84644C"),sy=1.05,sz=0.88,n=13)
    p["neck"]=tube((-0.82,1.42,0),(-1.28,1.86,-0.06),0.24,0.16,C(body),12,flat=0.8)
    p["head"]=tube((-1.28,1.88,-0.06),(-1.68,1.62,-0.10),0.155,0.095,C("#84644C"),12,flat=0.78)
    p["muzzle"]=ball(-1.72,1.58,-0.10,0.11,C("#6E5040"),sy=0.85,sz=0.8,n=11)
    for s,sg in (("L",-1),("R",1)):
        p[f"ear_{s}"]=tube((-1.22,2.02,sg*0.09),(-1.18,2.22,sg*0.11),0.045,0.008,C(dark),8)
        p[f"eye_{s}"]=ball(-1.42,1.86,sg*0.13,0.028,C("#241A14"),sz=0.6,n=9)
    # mane: flattened tube chain along neck top
    mane=[]
    for i in range(6):
        t=i/5;x=-0.78-0.52*t;y=1.66+0.38*t
        mane+=tube((x,y,0.10),(x+0.10,y-0.34,0.16),0.075,0.03,C(dark),8,flat=0.5)
    p["mane"]=mane
    p["tail"]=tube((1.08,1.48,0),(1.30,0.72,0.06),0.09,0.035,C(dark),10,flat=0.65)
    for i,(lx,lz,bend) in enumerate([(-0.62,-0.20,0.02),(-0.58,0.20,-0.04),(0.66,-0.20,-0.03),(0.70,0.20,0.05)]):
        p[f"leg_upper_{i}"]=tube((lx,1.18,lz),(lx+bend,0.62,lz),0.105,0.07,C(body),10)
        p[f"leg_lower_{i}"]=tube((lx+bend,0.62,lz),(lx+bend*0.5,0.14,lz),0.065,0.045,C("#6E5040"),10)
        p[f"hoof_{i}"]=ball(lx+bend*0.5-0.03,0.07,lz,0.075,C("#3A2E28"),sy=0.65,sz=0.9,n=10)
        if i in (0,3): p[f"sock_{i}"]=tube((lx+bend*0.7,0.30,lz),(lx+bend*0.5,0.14,lz),0.055,0.048,C("#EFE3CC"),10)
    p["blanket"]=prism(-0.42,0.42,1.52,1.66,-0.36,0.36,C("#7A5A6E"),0.08)
    p["saddle"]=ball(0,1.70,0,0.30,C("#5E4030"),sy=0.5,sz=0.9,n=12)
    p["girth"]=tube((0.05,1.58,-0.38),(0.05,0.98,-0.30),0.035,0.035,C(dark),8)
    p["bridle"]=tube((-1.62,1.72,-0.20),(-1.62,1.72,0.02),0.02,0.02,C(dark),7)+tube((-1.30,1.98,-0.18),(-1.58,1.76,-0.20),0.018,0.018,C(dark),7)
    p["hay_mouth"]=tube((-1.74,1.52,-0.10),(-1.92,1.34,-0.14),0.035,0.012,C(HAY),7)
    return p,{"anchor_head":[-1.5,1.8,-0.08],"anchor_saddle":[0,1.72,0],"anchor_bridle":[-1.6,1.7,-0.1],"anchor_interact":[-0.6,1.2,-0.9]}
def yard_ground():
    p={};random.seed(31)
    p["ground_base"]=ball(0,-0.20,0.5,7.2,C("#7A6E4E"),sy=0.028,sz=0.58,n=20)
    dirt=[]
    for i in range(95):
        x=random.uniform(-6.2,6.2);z=random.uniform(-2.8,3.6);r=random.uniform(0.32,0.62)
        dirt+=ball(x,-0.04,z,r,C(random.choice(["#8A7A56","#7C6E4E","#94845E","#847452"])),sy=0.10,sz=0.8,n=7)
    p["dirt_patches"]=dirt
    cob=[]
    for i in range(85):  # organic cobble apron in front of stable + curving path, jittered (no checker)
        t=random.uniform(0,1);z=-2.6+t*3.4;x=0.6*math.sin(t*2.8)+random.uniform(-1.7,1.7)*(0.45+0.55*t)
        cob+=ball(x,0.005,z,random.uniform(0.16,0.30),C(random.choice(["#939189","#878579","#9A968A","#8E8A7E"])),sy=0.22,sz=0.85,n=9)
    p["cobbles"]=cob
    grass=[]
    for i in range(70):
        x=random.uniform(-6,6);z=random.uniform(-2.6,3.4)
        if abs(x)<2.4 and z<1.2: continue
        grass+=ball(x,-0.03,z,random.uniform(0.28,0.5),C(random.choice(["#72751B","#7C7E24","#686C1C"])),sy=0.12,sz=0.8,n=7)
        if i%4==0: grass+=tube((x,0,z),(x+random.uniform(-0.05,0.05),random.uniform(0.15,0.28),z),0.035,0.004,C("#6B7A34"),7)
    p["grass_edges"]=grass
    straw=[]
    for i in range(55):
        x=random.uniform(-3.4,3.4);z=random.uniform(-1.6,2.2)
        straw+=tube((x,0.025,z),(x+random.uniform(-0.26,0.26),0.04,z+random.uniform(-0.14,0.14)),0.015,0.007,C(HAY),6)
    p["straw"]=straw
    p["puddle_a"]=ball(1.9,0.012,-1.7,0.62,C("#6E8284"),sy=0.05,sz=0.62,n=12)
    p["puddle_b"]=ball(-2.6,0.012,-1.2,0.45,C("#75898A"),sy=0.05,sz=0.6,n=12)
    return p,{"anchor_yard_centre":[0,0,0],"anchor_gate_path":[0,0,-2.2]}
def house(cx,cz,w=2.2,d=1.8,h=1.9,wall="#E3D3B4",roofc="#6E5A4A",night=False):
    tr=[];x0,x1,z0,z1=cx-w/2,cx+w/2,cz-d/2,cz+d/2
    tr+=prism(x0,x1,0,0.45,z0,z1,C(STONE),0.03);tr+=prism(x0+0.05,x1-0.05,0.45,h,z0+0.05,z1-0.05,C(wall),0.05)
    tr+=roof(x0-0.18,x1+0.18,h,z0-0.18,z1+0.18,0.85,C(roofc))
    for i in range(4):
        t=i/4;tr+=tube((x0-0.15,h+0.85*t,z0-0.18+(d/2+0.18)*t),(x1+0.15,h+0.85*t,z0-0.18+(d/2+0.18)*t),0.035,0.035,C("#5E4C3E"),7)
    for tx in (x0+0.12,cx,x1-0.12): tr+=tube((tx,0.45,z0+0.02),(tx,h-0.05,z0+0.06),0.045,0.045,C("#5C4030"),7)
    tr+=prism(cx-0.22,cx+0.22,0,1.25,z0-0.03,z0+0.06,C(DARK),0.02)
    wc=C("#F0BE62") if night else C("#E8DDBE")
    for wx in (cx-w*0.30,cx+w*0.30): tr+=ball(wx,1.25,z0+0.01,0.20,wc,sy=1.15,sz=0.22,n=10)
    return tr
def tree(cx,cz,s=1.0,night=False):
    tr=tube((cx,0,cz),(cx+0.08*s,1.15*s,cz),0.11*s,0.07*s,C("#5C4030"),9)
    cols=["#4E6136","#5A6E3E","#43562F"] if not night else ["#31402A","#36482E","#2A3824"]
    for i,(dx,dy,dz,r) in enumerate([(0,1.75,0,0.72),(-0.5,1.35,0.1,0.5),(0.5,1.4,-0.05,0.52),(0.05,1.25,0.3,0.46)]):
        tr+=ball(cx+dx*s,dy*s,cz+dz*s,r*s,C(cols[i%3]),sy=0.88,n=11)
    return tr
def backdrop(night=False):
    tr=[]
    tr+=house(-5.9,3.7,2.3,1.9,2.0,"#E3D3B4","#6E5A4A",night)
    tr+=house(6.0,3.9,2.5,2.0,2.15,"#DCC7A4","#63503F",night)
    tr+=house(0.4,5.6,2.0,1.7,1.8,"#E8DCC0","#75604C",night)
    tr+=tree(-5.2,1.6,1.15,night);tr+=tree(5.3,1.4,1.05,night);tr+=tree(3.4,3.2,0.85,night)
    for bx,bz in [(-4.2,0.2),(4.3,0.0),(-3.6,2.6),(3.9,2.7)]:
        tr+=ball(bx,0.30,bz,0.45,C("#55663A" if not night else "#36452E"),sy=0.75,n=11)
    return tr

ASSETS={"stable_shell":stable_shell(),"stalls":stalls(),"hay_bales":hay_bales(),"trough":trough(),
 "cart":cart(),"fence_gate":fence_gate(),"barrels_crates":barrels_crates(),"tack_rack":tack_rack(),
 "lantern_stand":lantern_stand(),"horse":horse(),"yard_ground":yard_ground()}
COL={"stable_shell":(3.7,1.6),"stalls":(1.8,1.5),"hay_bales":(2.0,0.9),"trough":(0.8,0.7),"cart":(1.5,0.9),
 "fence_gate":(1.6,1.4),"barrels_crates":(1.1,0.9),"tack_rack":(1.9,0.7),"lantern_stand":(2.2,0.7),"horse":(2.1,0.9),"yard_ground":(0.1,2.0)}
def lod1(parts): return {k:(v[::2] if len(v)>24 else v) for k,v in parts.items()}
stats={};all_anchors={}
for name,(parts,anchors) in ASSETS.items():
    ch,cr=COL[name]
    write_glb(os.path.join(OUT,name+".glb"),name,parts,anchors,col_h=ch,col_r=cr)
    write_glb(os.path.join(OUT,name+"_LOD1.glb"),name+"_LOD1",lod1(parts),anchors,col_h=ch,col_r=cr)
    write_glb(os.path.join(OUT,"COL_"+name+".glb"),"COL_"+name,{"COL_proxy":lathe([(0,cr,cr),(ch,cr*0.92,cr*0.92)],C("#FF00FF"),12)},anchors,col_h=ch,col_r=cr)
    ys=[v[1] for tr in parts.values() for vs,c in tr for v in vs]
    stats[name]={"parts":len(parts),"tris":sum(len(t) for t in parts.values()),"lod1_tris":sum(len(t) for t in lod1(parts).values()),"height_m":round(max(ys),3),"ymin":round(min(ys),3),"part_names":list(parts)}
    all_anchors[name]=anchors;print(name,stats[name]["tris"],stats[name]["height_m"],stats[name]["ymin"])
SCENE=[("yard_ground",0,0.7),("stable_shell",-1.15,2.3),("stalls",-1.15,1.7),("tack_rack",2.9,1.9),
 ("hay_bales",-3.9,0.6),("barrels_crates",3.7,0.5),("horse",1.05,-0.25),("trough",-1.35,-1.0),
 ("cart",2.95,-1.25),("lantern_stand",-3.35,-1.1),("fence_gate",0,-2.35)]
placements=[{"asset":n,"x":ox,"z":oz,"proof_scale":43} for n,ox,oz in SCENE]
for night,tag in ((False,"day"),(True,"night")):
    items=[(backdrop(night),0,0.9,43)]
    for n,ox,oz in SCENE: items.append((flat(ASSETS[n][0]),ox,oz,43))
    render(items,os.path.join(OUT,f"proof_scene_480x270_{tag}.png"),night=night,gy=228)
names=["stable_shell","stalls","hay_bales","trough","cart","fence_gate","barrels_crates","tack_rack","lantern_stand","horse"]
items=[];labels=[]
for i,n in enumerate(names):
    ox=-8.6+i*1.9;items.append((flat(ASSETS[n][0]),ox,0,42));labels.append((n.replace("_"," "),int(760+ox*42*0.94)-38))
render(items,os.path.join(OUT,"preview_sheet.png"),W=1520,H=300,gy=272,labels=labels)
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(all_anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump({"placements":placements,"context":"Briarford stable yard; backdrop houses/trees built in-script, yard assets are pack GLBs","units":"metres +Y base y=0 facing -Z","candidate_only":True},open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
total=sum(s["tris"] for s in stats.values())
manifest=f"""# m2briarstableyard1 — Briarford stable yard kit (Ch1 candidate)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No raw/spend/publish/push/integration. Not sent shared. Python-authored (not Marmor/Blender),
vertex colours flat shading, metres +Y base y=0 facing -Z, muted Cainos. Scaffold helpers
adapted from m2_briarquest1.py (own studio pack), disclosed in script.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 7 · palette/style 8 · density/context 8 · pack/proof 8 ·
Cainos/Robert-K exact 5. Style-fit blocker; independent verdict governs.

## Contents ({len(ASSETS)} assets, each visual + _LOD1 + COL_ proxy GLB = {len(ASSETS)*3} GLBs, {total} visual tris)
- stable_shell — cutaway shell: stone base, timber back/side walls, shingle roof, lit windows, hay loft + ladder, half-door ajar, horseshoe sign, beam lanterns
- stalls — 3 stalls, dividers/posts, half gates, bedding, hay piles, buckets, name boards
- hay_bales — round + rectangular bales with bands, pitchfork, straw scatter
- trough — banded water trough, hand pump, bucket, puddle
- cart — hay cart, spoked wheels, shafts, hay load, sack, lantern
- fence_gate — two fence runs, taller gate posts with lanterns, gate ajar (baked pose), hedges
- barrels_crates — banded barrels, crates, feed sacks, scoop
- tack_rack — 3 saddles/blankets/stirrups/bridles, grooming shelf, jars, brushes, boots
- lantern_stand — paired lantern posts, horseshoe sign
- horse — saddled horse, mane/tail, bridle, socks, hay in mouth (baked pose, no rig)
- yard_ground — organic dirt patches, jittered cobble apron/path, grass edges, straw, puddles (no checker/slab)
- anchors.json / stats.json / scene_placements.json; proof 480x270 day+night; preview_sheet
- script m2_briarstableyard1.py (pack + workspace root)

Proof visually checked day+night 480x270: stable shell + stalls back, horse centre,
trough/cart foreground low, fence/gate front sides, hay/barrels/tack/lanterns fill yard,
houses backdrop glimpse, organic dirt/cobble, no blank foreground blockers, calm density.

## Honest fails
- Procedural forms, vertex-colour only, no textures/UV; cutaway shell is a proof/integration
  convention, not a closed playable building; gate/horse poses baked, no rig/animation claim.
- LOD1 = every-2nd-tri decimation, COL = capsule proxy; both untested in engine.
- yard_ground heavy and flattened base below grade (see stats.json ymin); painter-sort proof
  with composite night glow/grade; backdrop houses/trees are in-script context, not pack assets.
- Horse crude at close range; name boards blank; water opaque flat. Scale vs Elyra/house kit
  and beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
# copy script into pack, zip, verify
import shutil;shutil.copy(os.path.abspath(__file__),os.path.join(OUT,"m2_briarstableyard1.py"))
zpath=os.path.join(OUT,"m2briarstableyard1.zip")
with zipfile.ZipFile(zpath,"w",zipfile.ZIP_DEFLATED) as z:
    for fn in sorted(os.listdir(OUT)):
        if fn!="m2briarstableyard1.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zpath) as z:
    bad=z.testzip();entries=z.namelist()
    glbs=[e for e in entries if e.endswith(".glb")]
    for e in glbs:
        data=z.read(e);assert data[:4]==b"glTF",e
        jlen=struct.unpack("<I",data[12:16])[0];json.loads(data[20:20+jlen])
print("zip",len(entries),"entries",os.path.getsize(zpath),"bytes testzip",bad,"glbs reparsed",len(glbs))
