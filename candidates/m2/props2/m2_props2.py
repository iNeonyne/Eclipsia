#!/usr/bin/env python3
"""m2props2 — fix props1 FAIL75: checker-diamond ground + flat slab paths.

Reuses the 12 m2props1 prop GLBs unchanged (hash-verified copies).
New: organic jittered-facet ground (no checker boxes), curved ribbon paths
with worn centres/pebbles/edge tufts, grass/flower patches, contact shadows,
curved stream under bridge/ford. Ground+paths also exported as a GLB kit.
Candidate only. Look verdict Neonyne's, independent QC owed, in-engine /
Robert-K pipeline NOT RUN (local software raster 480x270, pixelated 2x).
No raw store art / spend / publish / push. No Blender (owner rule)."""
import hashlib, json, math, os, random, shutil, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
SRC = os.path.join(WS, "m2props1")
OUT = os.path.join(WS, "m2props2"); os.makedirs(OUT, exist_ok=True)
random.seed(11)

C = dict(grass=(0.40,0.42,0.13), grass_l=(0.46,0.47,0.17), moss=(0.32,0.38,0.17),
         grass_d=(0.33,0.36,0.12), dirt=(0.54,0.44,0.30), dirt_l=(0.60,0.50,0.35),
         dirt_d=(0.40,0.33,0.22), worn=(0.44,0.42,0.24), stone=(0.53,0.52,0.47),
         stone_d=(0.40,0.39,0.35), water=(0.25,0.42,0.45), water_l=(0.34,0.52,0.52),
         shadow=(0.23,0.27,0.10), cream=(0.82,0.78,0.68), rose=(0.62,0.38,0.36),
         gold=(0.68,0.56,0.28), glow=(1.0,0.72,0.36))

def mix(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def jit(col,amt=0.03):
    f=1+random.uniform(-amt,amt); return tuple(min(1,v*f) for v in col)

class Mesh:
    def __init__(s): s.v=[]; s.c=[]; s.i=[]
    def tri(s,a,b,c,col):
        n=len(s.v); s.v+=[a,b,c]; s.c+=[col]*3; s.i+=[n,n+1,n+2]
    def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
    def cyl(s,x,y,z,r,h,col,seg=8,r2=None):
        r2=r if r2 is None else r2; bot=[];top=[]
        for k in range(seg):
            a=2*math.pi*k/seg
            bot.append((x+r*math.cos(a),y,z+r*math.sin(a)))
            top.append((x+r2*math.cos(a),y+h,z+r2*math.sin(a)))
        for k in range(seg):
            k2=(k+1)%seg; f=0.8+0.28*abs(math.cos(2*math.pi*(k+.5)/seg))
            s.quad(bot[k],bot[k2],top[k2],top[k],tuple(min(1,v*f) for v in col))
            s.tri((x,y+h,z),top[k],top[k2],tuple(min(1,v*1.08) for v in col))
    def rock(s,x,y,z,r,col):
        ring=[]
        for k in range(7):
            a=2*math.pi*k/7; rr=r*(0.8+0.35*random.random())
            ring.append((x+rr*math.cos(a),y+r*0.32,z+rr*0.8*math.sin(a)))
        apex=(x+r*0.15,y+r*0.9,z)
        for k in range(7):
            k2=(k+1)%7; f=0.78+0.36*random.random()
            s.tri(ring[k],ring[k2],apex,tuple(min(1,v*f) for v in col))
    def blob(s,x,y,z,rx,rz,col,seg=11):
        """Irregular flat patch (fan), radius jittered — no diamond/checker read."""
        pts=[]
        for k in range(seg):
            a=2*math.pi*k/seg; rr=random.uniform(0.72,1.12)
            pts.append((x+rx*rr*math.cos(a),y,z+rz*rr*math.sin(a)))
        for k in range(seg):
            s.tri((x,y,z),pts[k],pts[(k+1)%seg],jit(col,0.02))

# ---------- reuse props1 GLBs unchanged + parse visual mesh ----------
PROPS = ["briar_well","briar_market_stall","briar_cart","briar_crates_barrels",
         "briar_fence_gate","briar_lamp_post","briar_signpost","briar_shrine",
         "briar_bridge_segment","briar_ford_stones","briar_bench","briar_woodpile"]

def parse_glb(path):
    d=open(path,'rb').read()
    assert d[:4]==b'glTF', path
    jl=struct.unpack('<I',d[12:16])[0]
    gltf=json.loads(d[20:20+jl])
    bo=20+jl; bl=struct.unpack('<I',d[bo:bo+4])[0]; buf=d[bo+8:bo+8+bl]
    def acc(i):
        a=gltf['accessors'][i]; v=gltf['bufferViews'][a['bufferView']]
        ncomp={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]
        dt={5126:'f4',5125:'u4',5123:'u2'}[a['componentType']]
        arr=np.frombuffer(buf,dtype=dt,count=a['count']*ncomp,
                          offset=v.get('byteOffset',0)+a.get('byteOffset',0))
        return arr.reshape(a['count'],ncomp)
    prim=gltf['meshes'][0]['primitives'][0]
    pos=acc(prim['attributes']['POSITION']).astype(float)
    col=acc(prim['attributes']['COLOR_0']).astype(float)
    idx=acc(prim['indices']).ravel().astype(int)
    m=Mesh()
    for t in range(0,len(idx),3):
        a,b,c=idx[t:t+3]
        m.tri(tuple(pos[a]),tuple(pos[b]),tuple(pos[c]),tuple(col[a]))
    nodes=[n.get('name','') for n in gltf['nodes']]
    return m, nodes, len(idx)//3

built={}; hashes={}
for name in PROPS:
    src=os.path.join(SRC,name+".glb"); dst=os.path.join(OUT,name+".glb")
    shutil.copyfile(src,dst)
    h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
    assert h(src)==h(dst), name
    hashes[name]=h(dst)[:16]
    m,nodes,tris=parse_glb(dst); built[name]=m
    print(name,tris,"nodes",len(nodes),"sha",hashes[name])

# ---------- organic ground ----------
def ground_height(x,z):
    # flat where props stand; gentle rise at back/side edges, dip at stream
    h=0.0
    if z>4.2: h+=0.16*(z-4.2)
    if abs(x)>6.5: h+=0.10*(abs(x)-6.5)
    if z<-5.2: h+=0.12*(-z-5.2)
    return h

def patch_noise(x,z):
    return 0.5+0.5*math.sin(x*0.55+math.sin(z*0.7)*1.6)*math.cos(z*0.5+math.sin(x*0.4)*1.3)

def make_ground():
    m=Mesh(); xs=[]; 
    gx=-9.0
    while gx<=9.01: xs.append(gx); gx+=1.15
    zs=[]; gz=-6.6
    while gz<=6.61: zs.append(gz); gz+=1.1
    P={}
    for i,x in enumerate(xs):
        for j,z in enumerate(zs):
            jx=x+(random.uniform(-0.34,0.34) if 0<i<len(xs)-1 else 0)
            jz=z+(random.uniform(-0.32,0.32) if 0<j<len(zs)-1 else 0)
            P[(i,j)]=(jx,ground_height(jx,jz),jz)
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            a,b,c,d=P[(i,j)],P[(i+1,j)],P[(i+1,j+1)],P[(i,j+1)]
            cx,cz=(a[0]+c[0])/2,(a[2]+c[2])/2
            n=patch_noise(cx,cz)
            base=mix(C['grass_d'],C['grass_l'],n)
            if n>0.72: base=mix(base,C['moss'],0.45)
            # alternate diagonal direction irregularly: facets, not checker
            if (i*7+j*13)%3==0:
                m.tri(a,b,c,jit(base,0.025)); m.tri(a,c,d,jit(base,0.025))
            else:
                m.tri(a,b,d,jit(base,0.025)); m.tri(b,c,d,jit(base,0.025))
    # large soft worn/moss patches breaking any grid read
    for x,z,rx,rz,col in [(-5.5,4.6,2.6,1.5,C['moss']),(4.8,4.8,2.9,1.6,C['grass_l']),
                          (-6.8,-2.8,2.2,1.4,C['grass_d']),(6.9,-2.6,2.3,1.5,C['moss']),
                          (0.2,5.4,3.2,1.3,C['grass_d']),(-1.8,-2.6,2.0,1.1,C['grass_l']),
                          (2.6,-2.2,1.8,1.0,C['moss']),(-7.6,1.8,1.7,1.2,C['grass_l'])]:
        m.blob(x,0.012,z,rx,rz,col)
    return m

# ---------- curved ribbon paths / stream ----------
def spline(pts,samples=42):
    # Catmull-Rom through pts
    p=[pts[0]]+pts+[pts[-1]]; out=[]
    for i in range(len(p)-3):
        for s in range(samples//(len(p)-3)+1):
            t=s/(samples//(len(p)-3)+1)
            q=[]
            for k in range(2):
                q.append(0.5*((2*p[i+1][k])+(-p[i][k]+p[i+2][k])*t+
                         (2*p[i][k]-5*p[i+1][k]+4*p[i+2][k]-p[i+3][k])*t*t+
                         (-p[i][k]+3*p[i+1][k]-3*p[i+2][k]+p[i+3][k])*t*t*t))
            out.append(tuple(q))
    out.append(pts[-1]); return out

MAIN_PATH=[(-9.2,-2.0),(-6.0,-0.7),(-3.4,-1.15),(-0.8,-0.15),(1.8,0.55),(4.4,0.05),(6.8,0.9),(9.2,0.4)]
BRANCH_WELL=[(-0.8,-0.15),(-1.9,0.9),(-2.9,1.9),(-3.4,2.75)]
BRANCH_STALL=[(1.8,0.55),(2.4,1.7),(2.9,2.6),(3.05,3.3)]
STREAM=[(-9.2,-4.15),(-6.0,-4.75),(-2.6,-4.35),(0.8,-4.95),(3.8,-4.55),(6.6,-5.1),(9.2,-4.6)]

def ribbon(m,pts,width,y,col,col2=None,wobble=0.16,seg_jit=0.035):
    sp=spline(pts); L=[];R=[]
    for i,(x,z) in enumerate(sp):
        x2,z2=sp[min(i+1,len(sp)-1)]; x1,z1=sp[max(i-1,0)]
        dx,dz=x2-x1,z2-z1; ln=math.hypot(dx,dz) or 1
        nx,nz=-dz/ln,dx/ln
        w=width/2*(1+wobble*math.sin(i*0.55)+random.uniform(-0.07,0.07))
        L.append((x+nx*w,y,z+nz*w)); R.append((x-nx*w,y,z-nz*w))
    for i in range(len(sp)-1):
        c=mix(col,col2,0.5+0.5*math.sin(i*0.7)) if col2 else col
        m.quad(L[i],R[i],R[i+1],L[i+1],jit(c,seg_jit))
    return sp

def make_paths():
    under,main,m=Mesh(),Mesh(),Mesh()
    # worn underlay (wider, grass-dirt) then dirt ribbon then intermittent centre wear
    # separate meshes/layers: painter sort must not interleave underlay over main
    for pts,w in [(MAIN_PATH,2.3),(BRANCH_WELL,1.4),(BRANCH_STALL,1.4)]:
        ribbon(under,pts,w+0.55,0.02,C['worn'],C['grass_d'],wobble=0.22)
    ribbon(main,MAIN_PATH,2.3,0.035,C['dirt'],C['dirt_d'])
    ribbon(main,BRANCH_WELL,1.4,0.035,C['dirt'],C['dirt_d'])
    ribbon(main,BRANCH_STALL,1.4,0.035,C['dirt'],C['dirt_d'])
    ribbon(m,MAIN_PATH,1.1,0.048,C['dirt_l'],C['dirt'],wobble=0.3)
    # stepping stones on branches (irregular, not slabs)
    for pts in (BRANCH_WELL,BRANCH_STALL):
        for x,z in spline(pts,18)[2:-2:3]:
            m.cyl(x+random.uniform(-.18,.18),0.045,z+random.uniform(-.15,.15),
                  random.uniform(0.26,0.4),0.055,jit(C['stone'],0.05),seg=7)
    # pebbles along main path edges
    sp=spline(MAIN_PATH)
    for i,(x,z) in enumerate(sp):
        if i%3: continue
        side=1 if i%6<3 else -1
        m.rock(x+random.uniform(-.3,.3),0.02,z+side*random.uniform(1.05,1.35),
               random.uniform(0.09,0.2),C['stone_d'])
    return under,main,m

def make_stream():
    banks,water,m=Mesh(),Mesh(),Mesh()
    ribbon(banks,STREAM,1.85,0.018,C['dirt_d'],C['worn'],wobble=0.18)   # muddy banks
    ribbon(water,STREAM,1.45,0.032,C['water'],C['water_l'],wobble=0.14)
    ribbon(m,STREAM,0.55,0.042,C['water_l'],C['water'],wobble=0.35) # light current
    for x,z in spline(STREAM)[::4]:
        m.rock(x+random.uniform(-.4,.4),0.02,z+random.choice([-1,1])*random.uniform(0.85,1.15),
               random.uniform(0.16,0.34),C['stone'])
    return banks,water,m

# ---------- dressing: tufts, flowers, bushes, rocks, shadows ----------
def dist_to_paths(x,z):
    d=99
    for pts in (MAIN_PATH,BRANCH_WELL,BRANCH_STALL,STREAM):
        for px,pz in spline(pts,30):
            d=min(d,math.hypot(x-px,z-pz))
    return d

def make_dressing():
    m=Mesh(); tufts=0
    for _ in range(900):
        x,z=random.uniform(-8.6,8.6),random.uniform(-6.2,6.2)
        d=dist_to_paths(x,z)
        if d<0.95 or tufts>=210: continue
        # denser near path edges, calmer far away
        if d>2.2 and random.random()<0.55: continue
        tufts+=1
        for k in range(3):
            a=random.uniform(0,6.28); lean=random.uniform(0.05,0.16)
            bx,bz=x+0.07*math.cos(a),z+0.07*math.sin(a)
            col=mix(C['moss'],C['grass_l'],random.random())
            m.tri((bx-0.055,0.02,bz),(bx+0.055,0.02,bz),
                  (bx+lean*math.cos(a),random.uniform(0.17,0.32),bz+lean*math.sin(a)),jit(col,0.05))
        if random.random()<0.16:  # muted flower dot
            m.cyl(x,0.16,z,0.055,0.05,random.choice([C['cream'],C['rose'],C['gold']]),seg=6)
    for x,z,r in [(-6.9,3.9,0.62),(6.7,4.1,0.7),(-7.4,-0.6,0.5),(7.5,-1.4,0.55),
                  (-4.9,5.3,0.58),(5.2,5.5,0.64),(1.2,5.8,0.5)]:
        m.rock(x,0,z,r,C['moss'])  # faceted bush blobs
        m.rock(x+0.45,0,z+0.2,r*0.62,C['grass_d'])
    for x,z,r in [(-6.2,-3.2,0.42),(6.4,-3.4,0.48),(-8.0,2.6,0.4),(8.1,2.8,0.44)]:
        m.rock(x,0,z,r,C['stone'])
    return m,tufts

# scene placement: (prop,x,z,ry,scale,shadow_rx,shadow_rz)
PLACEMENT=[
 ('briar_shrine',-6.5,1.7,0.6,0.9,1.15,0.8),('briar_well',-3.4,3.1,0.3,0.9,1.25,1.0),
 ('briar_crates_barrels',0.5,3.5,0.2,0.9,1.35,1.05),('briar_market_stall',3.1,3.5,-0.25,0.9,1.5,1.05),
 ('briar_woodpile',5.9,2.7,-0.5,0.85,1.6,0.85),('briar_fence_gate',-5.2,-1.9,0.32,0.85,1.9,0.55),
 ('briar_bench',-3.7,0.75,0.85,0.9,1.15,0.55),('briar_lamp_post',-1.15,0.95,0.2,0.9,0.5,0.5),
 ('briar_signpost',1.65,-0.85,-0.4,0.9,0.7,0.55),('briar_cart',4.7,-1.35,0.7,0.85,1.55,0.85),
 ('briar_ford_stones',-2.5,-4.45,0.1,0.85,2.1,0.95),('briar_bridge_segment',3.8,-4.55,0.12,0.85,2.25,1.05)]

def make_shadows():
    m=Mesh()
    for name,x,z,ry,sc,rx,rz in PLACEMENT:
        # contact shadow offset away from camera (-x,+z), irregular blob
        m.blob(x-0.28*sc,0.055,z+0.3*sc,rx*sc,rz*sc,C['shadow'],seg=13)
    return m

# ---------- export ground kit GLB ----------
def write_glb(path,parts):
    buf=b"";views=[];accessors=[];meshes=[];nodes=[]
    for label,mesh in parts:
        v=np.array(mesh.v,dtype=np.float32); c=np.array(mesh.c,dtype=np.float32)
        tri=v.reshape(-1,3,3); fn=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        ln=np.linalg.norm(fn,axis=1,keepdims=True); ln[ln==0]=1
        n=(fn/ln).repeat(3,axis=0).astype(np.float32)
        idx=np.array(mesh.i,dtype=np.uint32)
        def acc(data,typ,comp,extra=None):
            nonlocal buf
            off=len(buf); b=data.tobytes(); buf+=b; buf+=b"\x00"*((-len(buf))%4)
            views.append({"buffer":0,"byteOffset":off,"byteLength":len(b)})
            a={"bufferView":len(views)-1,"componentType":comp,"count":len(data),"type":typ}
            if extra: a.update(extra)
            accessors.append(a); return len(accessors)-1
        pa=acc(v,"VEC3",5126,{"min":v.min(0).tolist(),"max":v.max(0).tolist()})
        na=acc(n,"VEC3",5126); ca=acc(c,"VEC3",5126); ia=acc(idx,"SCALAR",5125)
        meshes.append({"name":label,"primitives":[{"attributes":
            {"POSITION":pa,"NORMAL":na,"COLOR_0":ca},"indices":ia,"material":0}]})
        nodes.append({"name":label,"mesh":len(meshes)-1})
    gltf={"asset":{"version":"2.0","generator":"m2_props2.py organic ground kit"},
      "scene":0,"scenes":[{"nodes":list(range(len(nodes)))}],"nodes":nodes,"meshes":meshes,
      "materials":[{"name":"vertex_colour_flat","pbrMetallicRoughness":
        {"metallicFactor":0,"roughnessFactor":0.95},"doubleSided":True}],
      "accessors":accessors,"bufferViews":views,"buffers":[{"byteLength":len(buf)}]}
    js=json.dumps(gltf).encode(); js+=b" "*((-len(js))%4)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)

ground=make_ground(); path_under,path_main,path_detail=make_paths(); stream_banks,stream_water,stream_detail=make_stream()
dressing,tuft_count=make_dressing(); shadows=make_shadows()
write_glb(os.path.join(OUT,"briar_ground_organic.glb"),
          [("ground",ground),("path_underlay",path_under),("paths",path_main),
           ("path_detail",path_detail),("stream_banks",stream_banks),
           ("stream",stream_water),("stream_detail",stream_detail),
           ("dressing",dressing),("contact_shadows",shadows)])
gm,gnodes,gtris=parse_glb(os.path.join(OUT,"briar_ground_organic.glb"))
print("ground kit tris(first node)",gtris,"nodes",gnodes,"tufts",tuft_count)

# ---------- software render ----------
def render(items,W=480,H=270,night=False,path=None,glows=(),zoom=1.32):
    cam=np.array([9.2,7.8,-12.0]); tgt=np.array([0,0.4,0.1])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right)
    up=np.cross(fwd,right)
    def project(q):
        r=q-cam; d=r@fwd
        return ((0.5+(r@right)/d*zoom)*W,(0.5-(r@up)/d*zoom*W/H)*H),d
    tris=[]
    for mesh,ox,oz,ry,sc,layer in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c)
        ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox,v[:,1],v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; ctr=p.mean(0); depth=(ctr-cam)@fwd
            if depth<1: continue
            pts=[project(q)[0] for q in p]
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln
            if n@(cam-ctr)<0: n=-n  # double-sided lighting
            light=max(0.42,0.62+0.5*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.40,0.48,0.70])+np.array([0.015,0.025,0.05])
            tris.append((layer,depth,pts,tuple(int(min(1,x)*255) for x in col)))
    bg=(22,30,50) if night else (168,190,196)
    img=Image.new("RGB",(W,H),bg); dr=ImageDraw.Draw(img)
    for layer,depth,pts,col in sorted(tris,key=lambda t:(t[0],-t[1])):
        dr.polygon(pts,fill=col)
    if night and glows:
        glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
        for gx,gy,gz,gr in glows:
            (px,py),_=project(np.array([gx,gy,gz],float))
            for rr,aa in [(gr,9),(gr*0.62,17),(gr*0.34,30)]:
                gd.ellipse([px-rr,py-rr*0.55,px+rr,py+rr*0.55],fill=(aa,int(aa*0.66),int(aa*0.3)))
        img=Image.fromarray(np.clip(np.array(img).astype(int)+np.array(glow).astype(int),0,255).astype('uint8'))
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img

scene=[(ground,0,0,0,1,0),(stream_banks,0,0,0,1,1),(path_under,0,0,0,1,1),
       (stream_water,0,0,0,1,2),(path_main,0,0,0,1,2),
       (stream_detail,0,0,0,1,3),(path_detail,0,0,0,1,3),(shadows,0,0,0,1,4)]
scene+=[(built[n],x,z,ry,sc,5) for n,x,z,ry,sc,rx,rz in PLACEMENT]
scene.append((dressing,0,0,0,1,5))
glows=[(-1.15,2.3,0.95,30),(-6.5,1.7,1.7,20),(3.1,2.0,3.5,22)]
render(scene,480,270,False,os.path.join(OUT,"insitu_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"insitu_480x270_night.png"),glows=glows)

# preview sheet: each prop on small organic patch + curved path stub
sheet=Image.new("RGB",(960,720),(150,168,170))
for i,n in enumerate(PROPS):
    random.seed(100+i)
    g=Mesh(); g.blob(0,0,0,3.4,2.6,C['grass'],seg=14)
    g.blob(-1.2,0.012,0.9,1.7,1.1,C['moss'],seg=11)
    g.blob(1.4,0.012,-0.8,1.5,1.0,C['grass_l'],seg=11)
    p=Mesh(); ribbon(p,[(-3.6,-1.9),(-1.4,-1.35),(0.8,-1.75),(3.6,-1.15)],1.25,0.03,C['dirt'],C['dirt_d'])
    s=Mesh(); s.blob(-0.25,0.05,0.3,1.35,0.95,C['shadow'],seg=13)
    img=render([(g,0,0,0,1,0),(p,0,0,0,1,1),(s,0,0,0,1,2),(built[n],0,0,0.5,0.92,3)],320,180,zoom=1.6)
    sheet.paste(img,((i%3)*320,(i//3)*180))
    ImageDraw.Draw(sheet).text(((i%3)*320+6,(i//3)*180+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))

stats=dict(props_reused=PROPS,prop_sha256_16=hashes,ground_kit="briar_ground_organic.glb",
           ground_nodes=gnodes,tuft_clusters=tuft_count,
           fix="checker-diamond ground and flat slab paths removed; organic jittered facets, curved ribbon paths, worn centres, pebbles, stepping stones, grass/flower patches, contact shadows, curved stream")
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
print("done")
