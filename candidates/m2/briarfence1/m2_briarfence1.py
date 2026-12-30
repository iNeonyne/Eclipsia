#!/usr/bin/env python3
"""M2 Briarford fences/hedges/gates kit — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors.
Candidate only. Robert-K pipeline / in-engine NOT RUN; proof is local software raster."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2briarfence1"); os.makedirs(OUT, exist_ok=True)
random.seed(137)
C = dict(wood=(0.42,0.30,0.19), wood_d=(0.30,0.20,0.12), wood_l=(0.55,0.41,0.27),
 stone=(0.53,0.52,0.47), stone_d=(0.40,0.39,0.35), stone_l=(0.62,0.60,0.55),
 roof=(0.45,0.26,0.18), canvas=(0.66,0.58,0.44), canvas_r=(0.55,0.32,0.25),
 grass=(0.45,0.46,0.11), moss=(0.35,0.42,0.18), iron=(0.25,0.24,0.23),
 rope=(0.58,0.48,0.32), glow=(1.0,0.72,0.36), water=(0.25,0.42,0.45),
 sack=(0.60,0.52,0.38), hay=(0.68,0.58,0.30), crystal=(0.45,0.72,0.66),
 dirt=(0.48,0.40,0.28), white=(0.82,0.78,0.68))

class Mesh:
    def __init__(s): s.v=[]; s.c=[]; s.i=[]
    def tri(s,a,b,c,col):
        n=len(s.v); s.v+= [a,b,c]; s.c+=[col]*3; s.i+=[n,n+1,n+2]
    def quad(s,a,b,c,d,col): s.tri(a,b,c,col); s.tri(a,c,d,col)
    def box(s,x,y,z,w,h,d,col,ry=0.0,rz=0.0):
        # centre x,z ; base y ; optional yaw/roll
        pts=[]
        for dx,dy,dz in [(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1),(-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1)]:
            px,py,pz=dx*w/2,dy*h,dz*d/2
            if rz: px,py=px*math.cos(rz)-py*math.sin(rz),px*math.sin(rz)+py*math.cos(rz)
            if ry: px,pz=px*math.cos(ry)-pz*math.sin(ry),px*math.sin(ry)+pz*math.cos(ry)
            pts.append((x+px,y+py,z+pz))
        sh=lambda f: tuple(min(1,v*f) for v in col)
        s.quad(pts[4],pts[5],pts[6],pts[7],sh(1.12))          # top
        s.quad(pts[0],pts[1],pts[5],pts[4],col)               # -Z front
        s.quad(pts[1],pts[2],pts[6],pts[5],sh(0.82))          # +X
        s.quad(pts[2],pts[3],pts[7],pts[6],sh(0.92))          # +Z
        s.quad(pts[3],pts[0],pts[4],pts[7],sh(0.72))          # -X
        s.quad(pts[3],pts[2],pts[1],pts[0],sh(0.6))           # bottom
    def cyl(s,x,y,z,r,h,col,seg=8,rz=0.0,rx=0.0,r2=None):
        r2=r if r2 is None else r2; bot=[];top=[]
        for k in range(seg):
            a=2*math.pi*k/seg; ca,sa=math.cos(a),math.sin(a)
            for rr,yy,lst in [(r,0,bot),(r2,h,top)]:
                px,py,pz=rr*ca,yy,rr*sa
                if rx:
                    q=py-h/2; py,pz=q*math.cos(rx)-pz*math.sin(rx)+h/2,q*math.sin(rx)+pz*math.cos(rx)
                if rz: px,py=px*math.cos(rz)-py*math.sin(rz),px*math.sin(rz)+py*math.cos(rz)
                lst.append((x+px,y+py,z+pz))
        for k in range(seg):
            k2=(k+1)%seg; f=0.78+0.3*abs(math.cos(2*math.pi*(k+.5)/seg))
            s.quad(bot[k],bot[k2],top[k2],top[k],tuple(min(1,v*f) for v in col))
            s.tri((x,y+h,z),top[k],top[k2],tuple(min(1,v*1.1) for v in col))
            s.tri((x,y,z),bot[k2],bot[k],tuple(v*0.6 for v in col))
    def prism(s,x,y,z,w,h,d,col):  # gable roof, ridge along X
        a=(x-w/2,y,z-d/2);b=(x+w/2,y,z-d/2);c=(x+w/2,y,z+d/2);dd=(x-w/2,y,z+d/2)
        e=(x-w/2,y+h,z);f=(x+w/2,y+h,z); sh=lambda q:tuple(min(1,v*q) for v in col)
        s.quad(a,b,f,e,col); s.quad(c,dd,e,f,sh(0.85))
        s.tri(dd,a,e,sh(0.75)); s.tri(b,c,f,sh(0.95)); s.quad(dd,c,b,a,sh(0.6))
    def cone(s,x,y,z,r,h,col,seg=7): s.cyl(x,y,z,r,h,col,seg,r2=0.02)
    def rock(s,x,y,z,r,col):
        # faceted jittered icosa-ish: two rings + apex
        ring=[]
        for k in range(7):
            a=2*math.pi*k/7; rr=r*(0.8+0.35*random.random())
            ring.append((x+rr*math.cos(a),y+r*0.35,z+rr*0.8*math.sin(a)))
        apex=(x+r*0.15,y+r*0.95,z); base=(x,y,z)
        for k in range(7):
            k2=(k+1)%7; f=0.75+0.4*random.random()
            cc=tuple(min(1,v*f) for v in col)
            s.tri(ring[k],ring[k2],apex,cc); s.tri(base,ring[k2],ring[k],tuple(v*0.65 for v in col))

    def ball(s,x,y,z,r,col,seg=9,rings=5,sy=1.0):
        pts=[]
        for j in range(rings+1):
            ph=math.pi*j/rings; rr=r*math.sin(ph); yy=y+r*sy*math.cos(ph)
            row=[]
            for k in range(seg):
                a=2*math.pi*k/seg; row.append((x+rr*math.cos(a),yy,z+rr*math.sin(a)))
            pts.append(row)
        for j in range(rings):
            for k in range(seg):
                k2=(k+1)%seg; f=0.72+0.38*abs(math.cos(2*math.pi*(k+.5)/seg))*(1-j/(rings*2))
                cc=tuple(min(1,v*f) for v in col)
                if j==0: s.tri(pts[j][k],pts[j+1][k2],pts[j+1][k],cc)
                elif j==rings-1: s.tri(pts[j][k],pts[j][k2],pts[j+1][k],cc)
                else: s.quad(pts[j][k],pts[j][k2],pts[j+1][k2],pts[j+1][k],cc)

C.update(dict(plaster=(0.78,0.70,0.57),plaster_d=(0.66,0.58,0.46),fabric=(0.48,0.30,0.28),
 fabric_b=(0.32,0.40,0.48),fabric_g=(0.40,0.48,0.32),cream=(0.84,0.79,0.66),
 rug_r=(0.52,0.28,0.24),rug_b=(0.30,0.36,0.44),gold=(0.72,0.56,0.28),
 book1=(0.50,0.28,0.24),book2=(0.30,0.42,0.36),book3=(0.36,0.32,0.50),book4=(0.62,0.50,0.30),
 ceramic=(0.70,0.72,0.66),copper=(0.58,0.36,0.24),ember=(0.95,0.45,0.16),leaf=(0.36,0.48,0.24)))
BOOKS=[C['book1'],C['book2'],C['book3'],C['book4'],C['fabric'],C['fabric_b']]
def barrel(m,x,z,s=1.0,y=0):
    m.cyl(x,y,z,0.30*s,0.85*s,C['wood'],9,r2=0.26*s)
    for yy in (0.12,0.45,0.74): m.cyl(x,y+yy*s,z,0.315*s,0.06*s,C['iron'],9)
    m.cyl(x,y+0.85*s,z,0.24*s,0.03*s,C['wood_l'],9)
def crate(m,x,y,z,s=0.62,ry=0.0):
    m.box(x,y,z,s,s,s,C['wood_l'],ry=ry)
    m.box(x,y+s*0.45,z-s/2-0.015,s*1.02,0.09,0.03,C['wood_d'],ry=ry)
    m.box(x,y+s*0.45,z+s/2+0.015,s*1.02,0.09,0.03,C['wood_d'],ry=ry)
def books_row(m,x,y,z,n=7,w=0.07):
    for i in range(n):
        h=0.24+0.07*((i*37)%3)/2
        m.box(x+i*(w+0.015),y,z,w,h,0.17,BOOKS[i%len(BOOKS)],rz=0.06 if i==n-1 else 0)
def jars(m,x,y,z,n=3):
    for i in range(n):
        m.cyl(x+i*0.22,y,z,0.075,0.20,C['ceramic'] if i%2 else C['copper'],7,r2=0.055)
        m.cyl(x+i*0.22,y+0.20,z,0.06,0.04,C['wood_d'],7)
def candle(m,x,y,z):
    m.cyl(x,y,z,0.045,0.16,C['cream'],6); m.cyl(x,y+0.16,z,0.025,0.07,C['glow'],6,r2=0.008)

def book_stack(m,x,y,z,n=3,ry=0.0):
    for i in range(n):
        m.box(x,y+i*0.07,z,0.34-i*0.03,0.065,0.25,BOOKS[(i+int(abs(x)*10))%len(BOOKS)],ry=ry+i*0.18)
        m.box(x,y+i*0.07+0.012,z,0.30-i*0.03,0.04,0.22,C['cream'],ry=ry+i*0.18)
def open_book(m,x,y,z,ry=0.0,s=1.0):
    m.box(x-0.14*s,y,z,0.28*s,0.03,0.36*s,C['cream'],ry=ry,rz=0.10)
    m.box(x+0.14*s,y,z,0.28*s,0.03,0.36*s,C['cream'],ry=ry,rz=-0.10)
    m.box(x,y-0.02,z,0.6*s,0.025,0.4*s,C['book1'],ry=ry)
C.update(dict(glass_teal=(0.30,0.55,0.55),glass_amber=(0.78,0.55,0.25),glass_violet=(0.45,0.36,0.58),
 glass_rose=(0.62,0.36,0.38),glass_blue=(0.32,0.44,0.62),cloth_w=(0.84,0.80,0.70),
 cloth_p=(0.42,0.32,0.52),marble=(0.76,0.74,0.68)))
GLASS=[C['glass_teal'],C['glass_amber'],C['glass_violet'],C['glass_blue'],C['glass_rose']]
C.update(dict(plaster=(0.78,0.70,0.57),plaster2=(0.72,0.62,0.50),plaster3=(0.80,0.74,0.64),
 roof_r=(0.48,0.28,0.20),roof_b=(0.36,0.30,0.28),roof_g=(0.38,0.42,0.34),roof_t=(0.55,0.38,0.24),
 door_g=(0.32,0.42,0.30),door_b=(0.30,0.38,0.48),door_r=(0.50,0.30,0.24),
 leaf=(0.36,0.48,0.24),leaf_d=(0.28,0.40,0.20),flower_r=(0.62,0.36,0.38),flower_y=(0.78,0.62,0.30),
 fabric=(0.48,0.30,0.28),fabric_b=(0.32,0.40,0.48),cream=(0.84,0.79,0.66),gold=(0.72,0.56,0.28)))
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco

def window(m,x,y,z,lit=True,shutter=None,s=1.0):
    m.box(x,y,z,0.62*s,0.85*s,0.08,C['wood_d'])
    m.box(x,y+0.06*s,z-0.03,0.48*s,0.72*s,0.05,C['glow'] if lit else C['water'])
    m.box(x,y+0.06*s,z-0.06,0.05,0.72*s,0.03,C['wood_d'])
    m.box(x,y+0.4*s,z-0.06,0.48*s,0.05,0.03,C['wood_d'])
    m.box(x,y-0.07*s,z-0.04,0.74*s,0.09*s,0.14,C['wood_l'])  # sill
    if shutter:
        m.box(x-0.48*s,y+0.02,z-0.02,0.3*s,0.8*s,0.05,shutter)
        m.box(x+0.48*s,y+0.02,z-0.02,0.3*s,0.8*s,0.05,shutter)
    # flower box
    m.box(x,y-0.22*s,z-0.12,0.66*s,0.16*s,0.2,C['wood'])
    for i in range(4):
        m.ball(x-0.24*s+i*0.16*s,y-0.02*s,z-0.14,0.09*s,[C['flower_r'],C['flower_y'],C['leaf']][i%3],6,4)

def house(m,w,d,wall_h,wall,roofc,doorc,lod=False,chimney=True,porch=False,dormer=False,lean=False):
    # stone base (offset blocks), plaster walls, timber framing, shingle roof
    m.box(0,0,0,w+0.25,0.55,d+0.25,C['stone_d'])
    if not lod:
        for i in range(int(w/0.55)):
            m.box(-w/2+0.3+i*0.55,0.08,-d/2-0.14,0.48,0.38,0.05,C['stone_l'] if i%2 else C['stone'])
    m.box(0,0.5,0,w,wall_h,d,wall)
    # timber frame front + sides
    for sx in (-w/2+0.09,w/2-0.09,0):
        m.box(sx,0.5,-d/2-0.03,0.17,wall_h,0.07,C['wood_d'])
    for yy in (0.55,0.5+wall_h*0.52,0.5+wall_h-0.16):
        m.box(0,yy,-d/2-0.03,w,0.17,0.07,C['wood_d'])
    if not lod:
        m.box(-w/4,0.5+wall_h*0.28,-d/2-0.04,0.14,wall_h*0.55,0.06,C['wood'],rz=0.5)
        m.box(w/4,0.5+wall_h*0.28,-d/2-0.04,0.14,wall_h*0.55,0.06,C['wood'],rz=-0.5)
        for sx in (-w/2-0.03,w/2+0.03):
            m.box(sx,0.5+wall_h*0.52,0,0.07,0.17,d,C['wood_d'])
    # gable ends + shingle roof rows (ridge along X)
    rh=w*0.42
    m.prism(0,0.5+wall_h,0,w+0.55,rh,d+0.7,roofc)
    if not lod:
        rows=5
        for r in range(rows):
            t=r/rows; y=0.5+wall_h+rh*t; zz=-(d+0.7)/2*(1-t)-0.06
            m.box(0,y,zz,w+0.6,0.09,0.34,tuple(min(1,v*(0.88+0.07*r)) for v in roofc))
        m.box(0,0.5+wall_h+rh-0.04,0,w+0.62,0.13,0.3,C['wood_d'])  # ridge beam
    if chimney:
        cx=w*0.3
        m.box(cx,0.5+wall_h+rh*0.45,0.3,0.55,1.5,0.55,C['stone'])
        m.box(cx,0.5+wall_h+rh*0.45+1.45,0.3,0.72,0.16,0.72,C['stone_d'])
        m.cyl(cx,0.5+wall_h+rh*0.45+1.6,0.3,0.17,0.34,C['roof_r'],7)
    if dormer and not lod:
        m.box(-w*0.22,0.5+wall_h+rh*0.28,-d/2-0.28,0.95,0.95,0.75,wall)
        m.prism(-w*0.22,0.5+wall_h+rh*0.28+0.95,-d/2-0.28,1.15,0.5,0.95,roofc)
        window(m,-w*0.22,0.5+wall_h+rh*0.28+0.18,-d/2-0.66,True,None,0.8)
    # door with arch step + lantern
    dx=-w*0.24
    m.box(dx,0.5,-d/2-0.05,0.95,1.95,0.1,C['wood_d'])
    m.box(dx,0.56,-d/2-0.09,0.78,1.82,0.07,doorc)
    for yy in (0.95,1.55,2.15): m.box(dx,yy,-d/2-0.13,0.8,0.11,0.04,C['iron'])
    m.ball(dx+0.28,1.5,-d/2-0.16,0.06,C['gold'],6,4)
    m.box(dx,2.48,-d/2-0.07,1.1,0.18,0.12,C['wood_d'])
    m.box(dx,0,-d/2-0.42,1.3,0.16,0.65,C['stone_l'])       # step
    m.box(dx,0.16,-d/2-0.3,1.05,0.14,0.42,C['stone'])
    m.box(dx+0.72,2.05,-d/2-0.22,0.2,0.28,0.2,C['glow'])    # door lantern
    m.cone(dx+0.72,2.33,-d/2-0.22,0.2,0.16,C['iron'],4)
    window(m,w*0.26,1.25,-d/2-0.04,True,C['door_g'] if doorc!=C['door_g'] else C['fabric'])
    if wall_h>2.6:
        window(m,-w*0.26,0.5+wall_h-1.25,-d/2-0.04,True,None,0.92)
        window(m,w*0.26,0.5+wall_h-1.25,-d/2-0.04,False,C['fabric_b'],0.92)
    if porch:
        pz=-d/2-0.85
        m.box(0,0.06,pz,w*0.8,0.14,1.5,C['wood_l'])         # deck
        for sx in (-w*0.36,w*0.36): m.box(sx,0.2,pz-0.6,0.14,2.1,0.14,C['wood_d'])
        m.box(0,2.32,pz,w*0.86,0.12,1.75,roofc,rz=0.0)     # porch roof slab w/ shingles
        if not lod:
            for r in range(3): m.box(0,2.4+r*0.02,pz-0.6+r*0.55,w*0.88,0.07,0.3,tuple(min(1,v*(0.9+0.05*r)) for v in roofc))
            m.box(-w*0.28,0.2,pz-0.25,1.15,0.5,0.45,C['wood'])   # bench
            barrel(m,w*0.3,pz-0.2,0.85,0.2); crate(m,w*0.3,0.2,pz+0.35,0.5,0.3)
    if lean and not lod:  # lean-to wood store on +X side
        lx=w/2+0.75
        m.box(lx,0,0.2,1.4,1.7,2.2,C['wood'])
        m.box(lx,1.72,0.2,1.65,0.12,2.45,roofc)
        for r in range(3):
            for i in range(4):
                m.cyl(lx-0.45+i*0.3,0.18+r*0.34,-0.95,0.14,0.7,C['wood_l'] if (i+r)%2 else C['wood'],7,rx=math.pi/2)
    return 0.5+wall_h+rh


PROPS.clear()
# ---- GLB writer ----
def glb(path,name,mesh,lod_mesh,dims,anchors):
    parts=[]  # (bytes, accessor info)
    buf=b""; views=[]; accessors=[]; meshes=[]; nodes=[]
    def add_mesh(m,label):
        nonlocal buf
        v=np.array(m.v,dtype=np.float32); c=np.array(m.c,dtype=np.float32)
        n=np.zeros_like(v)
        tri=v.reshape(-1,3,3); fn=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        ln=np.linalg.norm(fn,axis=1,keepdims=True); ln[ln==0]=1; fn=fn/ln
        n=fn.repeat(3,axis=0).astype(np.float32)
        idx=np.array(m.i,dtype=np.uint32)
        def acc(data,typ,comp,extra={}):
            nonlocal buf
            off=len(buf); b=data.tobytes(); buf+=b; buf+=b"\x00"*((-len(buf))%4)
            views.append({"buffer":0,"byteOffset":off,"byteLength":len(b)})
            a={"bufferView":len(views)-1,"componentType":comp,"count":len(data),"type":typ}; a.update(extra)
            accessors.append(a); return len(accessors)-1
        pa=acc(v,"VEC3",5126,{"min":v.min(0).tolist(),"max":v.max(0).tolist()})
        na=acc(n,"VEC3",5126); ca=acc(c,"VEC3",5126); ia=acc(idx,"SCALAR",5125)
        meshes.append({"name":label,"primitives":[{"attributes":{"POSITION":pa,"NORMAL":na,"COLOR_0":ca},"indices":ia,"material":0}]})
        return len(meshes)-1
    mi=add_mesh(mesh,name); li=add_mesh(lod_mesh,name+"_LOD1")
    col=Mesh(); col.box(0,0,0,dims[0],dims[1],dims[2],(0.2,0.8,0.4))
    # COL with own material
    ci=add_mesh(col,"COL_"+name); meshes[ci]["primitives"][0]["material"]=1
    nodes=[{"name":name,"mesh":mi},{"name":name+"_LOD1","mesh":li},{"name":"COL_"+name,"mesh":ci}]
    for an,pos in anchors.items(): nodes.append({"name":an,"translation":pos})
    gltf={"asset":{"version":"2.0","generator":"m2_briarfence1.py Python low-poly vertex-colour"},
      "scene":0,"scenes":[{"nodes":list(range(len(nodes)))}],"nodes":nodes,"meshes":meshes,
      "materials":[{"name":"vertex_colour_flat","pbrMetallicRoughness":{"metallicFactor":0,"roughnessFactor":0.92},"doubleSided":True},
                   {"name":"COL_proxy","pbrMetallicRoughness":{"baseColorFactor":[0.2,0.8,0.4,0.35],"metallicFactor":0,"roughnessFactor":1},"alphaMode":"BLEND","doubleSided":True}],
      "accessors":accessors,"bufferViews":views,"buffers":[{"byteLength":len(buf)}]}
    js=json.dumps(gltf).encode(); js+=b" "*((-len(js))%4)
    total=12+8+len(js)+8+len(buf)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,total))
        f.write(struct.pack("<II",len(js),0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942)); f.write(buf)
    return len(mesh.i)//3, len(lod_mesh.i)//3

# ---- software render (painter, flat, pixelated) ----
def render(items,W=480,H=270,night=False,path=None,campos=None,tgtpos=None,focal=1.55):
    # items: (mesh, x,z,ry,scale)
    tris=[]
    cam=np.array(campos or [6.6,6.6,-9.8]); tgt=np.array(tgtpos or [-0.1,0.35,0.9])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right)
    up=np.cross(fwd,right)
    for mesh,ox,oz,ry,sc in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c)
        ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox, v[:,1], v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; ctr=p.mean(0); rel=ctr-cam
            depth=rel@fwd
            if depth<1: continue
            sx=(rel@right)/depth; sy=(rel@up)/depth
            px=(0.5+sx*focal)*W; py=(0.5-sy*focal*W/H)*H
            # project verts
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*focal)*W,(0.5-(r@up)/d*focal*W/H)*H))
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.58,0.82+0.42*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.58,0.62,0.85])+np.array([0.03,0.03,0.06])
            tris.append((max((q-cam)@fwd for q in p),pts,tuple(int(min(1,x)*255) for x in col)))
    bg=(26,24,38) if night else (150,158,150)
    img=Image.new("RGB",(W,H),bg); dr=ImageDraw.Draw(img)
    # ground + path as big quads via items already; draw tris far->near
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]):
        dr.polygon(pts,fill=col)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)  # pixel look
    if path: img.save(path)
    return img




C.update(dict(soil=(0.34,0.26,0.17),herb=(0.38,0.52,0.28),herb_d=(0.30,0.44,0.22),
 terra=(0.62,0.38,0.26),straw=(0.72,0.60,0.34),lavender=(0.50,0.42,0.62)))

def tufts(m,n,spread=2.6,zoff=-0.4):
    for i in range(n):
        x=-spread+i*(2*spread/max(n-1,1))+random.uniform(-0.12,0.12)
        m.cone(x,0,zoff+random.uniform(-0.12,0.12),0.16,0.38,C['herb'] if i%2 else C['leaf_d'],5)
        if i%3==0: m.ball(x,0.4,zoff-0.05,0.09,[C['flower_r'],C['cream'],C['flower_y']][i%3],6,4)

@prop('fence_rail_timber')
def rail(m,lod=False):
    for i in range(5):
        x=-2.8+i*1.4
        m.box(x,0,0,0.17,1.28,0.17,C['wood_d'],rz=random.uniform(-0.02,0.02))
        m.cone(x,1.28,0,0.16,0.18,C['wood_d'],4)
    for yy in (0.42,0.88):
        for i in range(4):
            x=-2.1+i*1.4
            m.box(x,yy,0.1 if i%2 else -0.1,1.5,0.13,0.07,C['wood'] if yy>0.6 else C['wood_l'],rz=random.uniform(-0.015,0.015))
    if not lod: tufts(m,9)
    return dict(anchors={},dims=[6.1,1.55,0.9])

@prop('fence_picket_tall')
def picket(m,lod=False):
    for i in range(15):
        x=-3.15+i*0.45
        h=1.28+0.07*math.sin(i*0.9)
        m.box(x,0,0,0.17,h,0.055,C['cream'] if i%3 else C['wood_l'])
        m.cone(x,h,0,0.12,0.18,C['cream'] if i%3 else C['wood_l'],4)
    for yy in (0.36,0.95): m.box(0,yy,0.07,6.7,0.11,0.05,C['wood'])
    for sx in (-3.35,3.35):
        m.box(sx,0,0,0.2,1.5,0.2,C['wood_d']); m.ball(sx,1.6,0,0.13,C['wood_l'],7,4)
    if not lod:
        for i in range(7):
            m.ball(-2.9+i*0.95,0.34,-0.34,0.34,C['leaf'] if i%2 else C['leaf_d'],7,4,sy=0.7)
            if i%2==0: m.ball(-2.9+i*0.95,0.62,-0.46,0.11,C['flower_r'],6,4)
    return dict(anchors={},dims=[7.0,1.85,1.0])

@prop('fence_wattle')
def wattle(m,lod=False):
    for i in range(9):
        x=-2.8+i*0.7
        m.box(x,0,0,0.11,1.08,0.11,C['wood_d'],rz=random.uniform(-0.04,0.04))
    for r in range(6):
        y=0.13+r*0.17
        for i in range(8):
            x=-2.45+i*0.7
            m.box(x,y,0.07 if (i+r)%2 else -0.07,0.74,0.1,0.09,C['wood_l'] if (i+r)%2 else C['wood'])
    if not lod: tufts(m,7,2.7,-0.38)
    return dict(anchors={},dims=[6.0,1.25,0.9])

@prop('wall_stone_dry')
def drywall(m,lod=False):
    rows=4 if not lod else 3
    for r in range(rows):
        y=r*0.27; n=11
        for i in range(n):
            x=-2.75+i*0.55+(0.27 if r%2 else 0)
            if x>2.9: continue
            m.box(x,y,random.uniform(-0.04,0.04),0.5,0.26,0.52,
                  [C['stone'],C['stone_l'],C['stone_d']][(i+r)%3],ry=random.uniform(-0.05,0.05))
    for i in range(12):  # upright capstones
        x=-2.85+i*0.52
        m.box(x,rows*0.27,0,0.34,0.34,0.16,C['stone_l'] if i%2 else C['stone'],rz=random.uniform(-0.08,0.08))
    if not lod:
        for i in range(8):
            m.ball(-2.6+i*0.75,0.55+0.3*math.sin(i*1.8),-0.32,0.2,C['moss'] if i%2 else C['leaf_d'],7,4,sy=0.6)
        tufts(m,8,2.8,-0.55)
    return dict(anchors={},dims=[6.3,1.55,1.2])

@prop('wall_gate_pillars')
def pillars(m,lod=False):
    for sx in (-1.15,1.15):
        for r in range(5):
            m.box(sx,r*0.34,0,0.62,0.34,0.62,[C['stone'],C['stone_l']][r%2],ry=0.04 if r%2 else -0.03)
        m.box(sx,1.7,0,0.8,0.16,0.8,C['stone_d'])
        m.cone(sx,1.86,0,0.34,0.3,C['stone'],4)
        m.ball(sx,2.22,0,0.13,C['stone_l'],7,4)
        # lantern on inner face
        m.box(sx-(0.42 if sx>0 else -0.42),1.28,-0.18,0.24,0.34,0.24,C['glow'])
        m.cone(sx-(0.42 if sx>0 else -0.42),1.62,-0.18,0.24,0.18,C['iron'],4)
        if not lod:
            m.ball(sx+0.4,0.3,-0.4,0.36,C['leaf'],7,4,sy=0.7)
            m.ball(sx-0.42,0.9,-0.36,0.2,C['leaf_d'],7,4,sy=0.8)
            m.ball(sx-0.42,1.15,-0.44,0.1,C['flower_r'],6,4)
    m.box(0,0,-0.1,1.7,0.07,1.2,C['stone_l'])  # threshold
    for i in range(3): m.cyl(-0.5+i*0.5,0.05,-0.1,0.27,0.06,C['stone'],7)
    return dict(anchors={'anchor_lantern_l':[-0.73,1.45,-0.18],'anchor_lantern_r':[0.73,1.45,-0.18],
                         'anchor_gateway':[0,1.2,0]},dims=[3.4,2.45,1.4])

@prop('hedge_run_tall')
def hedge(m,lod=False):
    for i in range(6 if not lod else 4):
        x=-2.75+i*1.1
        m.ball(x,0.78,0,0.78,C['leaf_d'] if i%2 else C['leaf'],9,6,sy=0.92)
        m.ball(x+0.38,1.2,0.14,0.5,C['moss'] if i%2 else C['leaf'],8,5,sy=0.85)
    if not lod:
        for i in range(11):
            x=-3.0+i*0.6
            m.ball(x,1.0+0.35*math.sin(i*2.3),-0.62,0.11,[C['flower_r'],C['cream'],C['flower_y']][i%3],6,4)
        tufts(m,8,3.0,-0.8)
    return dict(anchors={},dims=[7.0,1.95,1.8])

@prop('hedge_topiary')
def topiary(m,lod=False):
    specs=[(-1.9,'cone',1.9),(-0.65,'ball',1.35),(0.65,'ball',1.6),(1.9,'cone',2.15)]
    for x,kind,h in (specs if not lod else specs[1:3]):
        m.cyl(x,0,0,0.34,0.42,C['terra'],8,r2=0.27)
        m.cyl(x,0.42,0,0.07,0.4,C['wood_d'],6)
        if kind=='cone':
            m.cone(x,0.72,0,0.52,h-0.72,C['leaf_d'],8)
            m.ball(x,h+0.05,0,0.16,C['leaf'],7,4)
        else:
            m.ball(x,0.72+(h-0.72)/2,0,(h-0.72)/2+0.18,C['leaf'],9,6,sy=0.95)
        if not lod:
            for k in range(3):
                m.ball(x+0.3*math.cos(k*2.1),0.95+k*0.3,-0.34,0.09,C['flower_r'],6,4)
    return dict(anchors={},dims=[4.9,2.45,1.3])

@prop('gate_garden_ajar')
def gate_garden(m,lod=False):
    for sx in (-0.85,0.85):
        m.box(sx,0,0,0.2,1.65,0.2,C['wood_d']); m.cone(sx,1.65,0,0.21,0.27,C['roof_r'],4)
        m.ball(sx,2.0,0,0.09,C['gold'],6,4)
    for i in range(5):
        x=-0.58+i*0.3
        m.box(x,0.14,-0.05-i*0.06,0.19,1.05,0.055,C['door_g'],ry=0.3)
        m.cone(x,1.19,-0.05-i*0.06,0.13,0.17,C['door_g'],4)
    for yy in (0.42,0.95): m.box(0,yy,-0.18,1.35,0.11,0.05,C['wood_d'],ry=0.3)
    m.ball(0.6,0.82,-0.36,0.07,C['iron'],6,4)  # ring handle
    if not lod:
        m.box(0,1.52,0,1.9,0.1,0.1,C['wood_d'])
        for i in range(6):
            m.ball(-0.75+i*0.3,1.42,-0.14,0.13,[C['leaf'],C['flower_r'],C['leaf_d']][i%3],6,4)
        m.rock(-1.25,0,0.3,0.32,C['stone']); m.ball(1.25,0.34,0.3,0.38,C['leaf'],7,4,sy=0.7)
        tufts(m,4,1.2,-0.45)
    return dict(anchors={'anchor_gate_swing':[-0.72,0.75,0]},dims=[3.0,2.2,1.2])

@prop('gate_field_fivebar')
def gate_field(m,lod=False):
    for sx in (-1.7,1.7):
        m.box(sx,0,0,0.24,1.55,0.24,C['wood_d']); m.cone(sx,1.55,0,0.22,0.24,C['wood_d'],4)
    # five horizontal bars, leaf swung slightly (baked offset)
    for i in range(5):
        y=0.28+i*0.27
        m.box(0,y,-0.04*i,3.2,0.1,0.06,C['wood_l'] if i%2 else C['wood'],ry=0.1)
    for x in (-1.5,-0.5,0.5,1.5):
        m.box(x,0.24,-0.08,0.11,1.18,0.06,C['wood'],ry=0.1)
    m.box(0,0.3,-0.14,3.1,0.1,0.05,C['wood_d'],ry=0.1,rz=0.36)  # diagonal brace
    m.box(1.62,1.05,-0.2,0.3,0.09,0.09,C['iron'])               # latch
    if not lod:
        barrel(m,-2.25,-0.35,0.9); crate(m,2.3,0,-0.3,0.55,0.3)
        tufts(m,7,2.4,-0.5)
    return dict(anchors={'anchor_gate_swing':[-1.55,0.8,0],'anchor_latch':[1.62,1.05,-0.2]},dims=[5.6,1.9,1.3])

@prop('fence_stile')
def stile(m,lod=False):
    # fence run with stepped stile crossing
    for sx in (-2.2,-1.1,1.1,2.2):
        m.box(sx,0,0,0.16,1.2,0.16,C['wood_d'])
    for yy in (0.45,0.92):
        m.box(-1.85,yy,0,2.3,0.12,0.07,C['wood']); m.box(1.85,yy,0,2.3,0.12,0.07,C['wood'])
    for i,yy in enumerate((0.32,0.66,1.0)):  # steps up front
        m.box(0,yy-0.3,-0.95+i*0.42,0.95,0.09,0.4,C['wood_l'])
        m.box(-0.42,0,-0.95+i*0.42,0.1,yy-0.25,0.1,C['wood_d'])
        m.box(0.42,0,-0.95+i*0.42,0.1,yy-0.25,0.1,C['wood_d'])
    m.box(0,0.72,0.55,0.95,0.09,0.4,C['wood_l'])  # step down back
    m.box(-0.55,0.35,0,0.09,1.55,0.09,C['wood_d'],rz=0.0)  # hand posts
    m.box(0.55,0.35,0,0.09,1.55,0.09,C['wood_d'])
    m.box(0,1.86,0,1.25,0.08,0.08,C['wood'])
    if not lod:
        m.box(0.85,0.95,-0.3,0.05,0.6,0.05,C['wood_l'])  # signpost
        m.box(0.85,1.42,-0.32,0.55,0.22,0.04,C['cream'])
        tufts(m,6,2.4,-0.45)
    return dict(anchors={'anchor_stile_top':[0,1.05,0]},dims=[5.6,2.05,2.2])

@prop('trellis_arch_rose')
def arch(m,lod=False):
    for sx in (-1.0,1.0):
        for sz in (-0.32,0.32): m.box(sx,0,sz,0.11,2.45,0.11,C['wood_d'])
        for yy in (0.55,1.2,1.85): m.box(sx,yy,0,0.07,0.08,0.76,C['wood'])
    for i in range(7):
        a=math.pi*i/6; x=1.0*math.cos(a); y=2.4+0.6*math.sin(a)
        m.box(x,y,0,0.45,0.1,0.82,C['wood'],rz=a-math.pi/2)
    if not lod:
        for i in range(15):
            t=i/14; a=math.pi*t; x=1.03*math.cos(a); y=2.38+0.63*math.sin(a)
            m.ball(x,y,-0.45,0.21,C['leaf'] if i%2 else C['leaf_d'],7,4,sy=0.8)
            if i%3==0: m.ball(x,y-0.13,-0.58,0.12,C['flower_r'],6,4)
        for sx in (-1.0,1.0):
            for yy in (0.75,1.5,2.1):
                m.ball(sx,yy,-0.45,0.25,C['leaf_d'],7,4,sy=0.85)
                m.ball(sx+0.16,yy+0.2,-0.55,0.11,C['flower_r'],6,4)
        m.box(0,0,-0.1,1.6,0.07,1.2,C['stone_l'])
        for i in range(3): m.cyl(-0.48+i*0.48,0.05,-0.1,0.26,0.06,C['stone'],7)
    return dict(anchors={'anchor_arch_centre':[0,1.7,0]},dims=[2.7,3.35,1.4])

@prop('trellis_panel_bean')
def panel(m,lod=False):
    for sx in (-1.3,0,1.3): m.box(sx,0,0,0.1,2.0,0.1,C['wood_d'])
    for yy in (0.5,1.05,1.6,1.95): m.box(0,yy,0.03,2.85,0.07,0.06,C['wood'])
    for i in range(6): m.box(-1.15+i*0.46,0.25,0.02,0.05,1.6,0.05,C['wood_l'],rz=0.35 if i%2 else -0.35)
    if not lod:
        for i in range(11):
            x=-1.25+i*0.25
            m.ball(x,0.8+0.5*math.sin(i*1.9),-0.18,0.27,C['herb'] if i%2 else C['leaf'],7,4,sy=0.9)
            m.cyl(x+0.1,0.6+0.32*math.cos(i*2.2),-0.33,0.045,0.32,C['cabbage'] if 'cabbage' in C else C['herb'],5,rz=0.25)
        for i in range(5): m.ball(-1.05+i*0.55,1.82,-0.2,0.12,C['flower_y'],6,4)
        tufts(m,5,1.3,-0.45)
    return dict(anchors={},dims=[3.1,2.15,0.9])

@prop('fence_corner')
def corner(m,lod=False):
    m.box(0,0,0,0.26,1.6,0.26,C['wood_d']); m.ball(0,1.72,0,0.16,C['wood_l'],7,4)
    m.box(0,1.28,-0.22,0.3,0.34,0.3,C['glow']); m.cone(0,1.62,-0.22,0.28,0.2,C['iron'],4)  # corner lantern
    for d,ry in ((1,0.0),(1,math.pi/2)):
        for i in range(3):
            t=0.85+i*1.15
            x,z=(t,0) if ry==0 else (0,t)
            m.box(x,0,z,0.16,1.22,0.16,C['wood_d'])
            m.cone(x,1.22,z,0.15,0.17,C['wood_d'],4)
        for yy in (0.45,0.92):
            if ry==0: m.box(1.85,yy,0,3.7,0.12,0.07,C['wood'])
            else: m.box(0,yy,1.85,0.07,0.12,3.7,C['wood'])
    if not lod:
        m.ball(0.55,0.36,-0.5,0.4,C['leaf'],7,4,sy=0.7)
        m.ball(-0.5,0.3,0.55,0.34,C['leaf_d'],7,4,sy=0.7)
        m.rock(-0.65,0,-0.5,0.3,C['stone'])
        tufts(m,4,1.6,-0.5)
    return dict(anchors={'anchor_lantern':[0,1.45,-0.22]},dims=[4.4,2.0,4.4])

@prop('fence_broken_gap')
def broken(m,lod=False):
    for x,rz in [(-2.7,0.03),(-1.4,-0.05),(1.5,0.09),(2.8,-0.02)]:
        m.box(x,0,0,0.16,1.18,0.16,C['wood_d'],rz=rz)
    for yy in (0.45,0.92):
        m.box(-2.05,yy,0,1.45,0.12,0.07,C['wood'],rz=0.04)
        m.box(2.15,yy,0,1.45,0.12,0.07,C['wood_l'],rz=-0.05)
    # fallen rails across the gap
    m.box(-0.25,0.1,-0.35,1.9,0.12,0.07,C['wood'],ry=0.45,rz=0.1)
    m.box(0.35,0.02,0.3,1.6,0.12,0.07,C['wood_l'],ry=-0.3)
    m.box(-0.85,0.28,0.05,0.14,0.62,0.14,C['wood_d'],rz=0.5)  # snapped post
    if not lod:
        for i in range(6):
            m.ball(-0.9+i*0.38,0.22,-0.55+0.18*math.sin(i*2.0),0.24,C['leaf_d'] if i%2 else C['herb'],7,4,sy=0.65)
        m.rock(1.0,0,-0.6,0.3,C['stone']); tufts(m,6,2.7,-0.5)
    return dict(anchors={'anchor_gap':[0,0.5,0]},dims=[6.2,1.4,1.6])

@prop('fence_house_backdrop')
def backdrop(m,lod=False):
    top=house(m,4.6,3.8,2.5,C['plaster2'],C['roof_b'],C['door_b'],lod,porch=False,dormer=True)
    if not lod:
        for i in range(4):
            m.ball(2.15,0.7+i*0.5,-1.98,0.3,C['leaf_d'] if i%2 else C['leaf'],7,4,sy=0.85)
            m.ball(2.2,0.95+i*0.5,-2.2,0.11,C['lavender'],6,4)
    return dict(anchors={'anchor_door':[-1.1,1.4,-2.35],'anchor_chimney_smoke':[1.38,top+1.3,0.3]},dims=[5.4,top+1.6,5.4])

@prop('fence_lane_ground')
def ground(m,lod=False):
    greens=[C['grass'],C['moss'],(0.5,0.5,0.16),(0.4,0.44,0.14)]
    for r in range(9):
        for ci in range(12):
            x=-11+ci*2.0+random.uniform(-0.25,0.25); z=-5.6+r*1.45+random.uniform(-0.2,0.2)
            m.box(x,-0.12,z,2.15,0.12,1.6,greens[(r+ci)%4],ry=random.uniform(-0.05,0.05))
    # organic curving dirt lane, front (z=-6.5) to back houses (z=5), jittered discs no checker
    for i in range(26):
        t=i/25; z=-6.5+t*11.5; x=1.5*math.sin(t*3.4)
        m.cyl(x+random.uniform(-0.15,0.15),0.0,z,random.uniform(0.95,1.2),0.07,
              [C['dirt'],(0.54,0.45,0.32),(0.43,0.35,0.24)][i%3],9)
        if i%3==0:
            m.cyl(x+random.uniform(-0.6,0.6),0.06,z+0.3,random.uniform(0.3,0.45),0.05,C['stone_l'],8)
    if not lod:
        for i in range(90):
            x=random.uniform(-11,11); z=random.uniform(-5.6,6.0)
            m.cone(x,0,z,0.15,0.32,C['leaf'] if i%3 else C['moss'],5)
            if i%7==0: m.ball(x,0.34,z,0.09,[C['flower_r'],C['flower_y'],C['cream']][i%3],6,4)
        for i in range(10):
            m.rock(random.uniform(-10,10),0,random.uniform(-5,5.5),random.uniform(0.22,0.4),C['stone'])
    return dict(anchors={'anchor_lane_front':[0,0.1,-6.5],'anchor_lane_back':[1.5*math.sin(3.4),0.1,5.0]},
                dims=[24,0.35,13.5])

results={}; built={}
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True)
    built[name]=m
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors'],source='new')
    print(name,tris,lod_tris,info['dims'])

# lane context: houses back, varied fences/hedges both sides of curving lane,
# gates/stile/arch offset so foreground stays open, calm density
scene=[
 (built['fence_lane_ground'],0,0,0,1),
 (built['fence_house_backdrop'],-5.2,5.2,0.06,1),
 (built['fence_house_backdrop'],4.6,5.6,-0.05,0.92),
 (built['hedge_run_tall'],-6.8,1.6,0.32,1),
 (built['fence_picket_tall'],-6.2,-3.2,0.18,1),
 (built['gate_garden_ajar'],-3.1,-4.9,0.35,1),
 (built['wall_stone_dry'],6.6,0.6,-0.3,1),
 (built['wall_gate_pillars'],3.4,-4.4,-0.22,1),
 (built['fence_rail_timber'],7.0,-3.6,-0.42,1),
 (built['fence_wattle'],-8.6,-1.2,1.25,0.95),
 (built['trellis_panel_bean'],8.4,2.8,-1.1,1),
 (built['hedge_topiary'],-1.8,3.4,0.08,0.95),
 (built['fence_stile'],6.9,3.9,-0.55,0.95),
 (built['trellis_arch_rose'],-4.4,-5.6,0.5,0.92),
 (built['gate_field_fivebar'],-8.9,3.6,0.75,0.95),
 (built['fence_corner'],9.3,-5.2,3.6,0.95),
 (built['fence_broken_gap'],1.2,1.4,1.35,0.9),
]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"),campos=[5.8,10.8,-21.5],tgtpos=[-0.4,0.5,0.4],focal=1.08)
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"),campos=[5.8,10.8,-21.5],tgtpos=[-0.4,0.5,0.4],focal=1.08)
sheet=Image.new("RGB",(1280,1265),(146,150,144))
names=list(PROPS)
for i,n in enumerate(names):
    if n=='fence_lane_ground':
        img=render([(built[n],0,0,0,0.32)],320,240,campos=[4.5,5.5,-7.5],tgtpos=[0,0,0],focal=1.5)
    else:
        fl=Mesh(); fl.box(0,-0.08,0,8.5,0.08,6.0,C['grass']); fl.box(0,-0.02,-2.1,8.5,0.05,1.7,C['dirt'])
        d=results[n]['dims']; sc=min(1.1,6.4/max(d[0],1),4.6/max(d[1],1))
        img=render([(fl,0,0,0,1),(built[n],0,0,0.42,sc)],320,240,campos=[4.6,4.2,-7.6],tgtpos=[0,d[1]*sc*0.4,0],focal=1.5)
    x,y=(i%4)*320,(i//4)*253
    sheet.paste(img.crop((0,10,320,243)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r["anchors"] for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
placements=[{"item":n,"x":round(s[1],2),"z":round(s[2],2),"ry":round(s[3],2),"scale":s[4]}
            for n,s in zip(['fence_lane_ground','fence_house_backdrop','fence_house_backdrop','hedge_run_tall',
            'fence_picket_tall','gate_garden_ajar','wall_stone_dry','wall_gate_pillars','fence_rail_timber',
            'fence_wattle','trellis_panel_bean','hedge_topiary','fence_stile','trellis_arch_rose',
            'gate_field_fivebar','fence_corner','fence_broken_gap'],scene)]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
total=sum(r["tris"] for r in results.values())
print("total tris",total,"new items",len(results),"placements",len(scene))
manifest=f"""# m2briarfence1 — Briarford fences/hedges/gates kit (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_briargarden1.py, not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each GLB: visual + `_LOD1` + `COL_` proxy + anchors.

## Contents
- {len(results)} new GLBs, {total:,} tris: split-rail timber fence, tall picket fence, wattle fence,
  dry-stone wall (offset courses, upright capstones, moss), stone gate pillars (lanterns, threshold),
  tall hedge run, topiary set (cones/balls in terracotta), garden gate ajar (rose beam), five-bar
  field gate (diagonal brace, latch), fence stile (steps, handrail, signpost), rose trellis arch,
  bean trellis panel, fence corner (lantern post, L-run), broken fence with gap + fallen rails,
  house backdrop (shingle/timber/stone base/lit windows/dormer), organic lane ground (jittered
  grass facets, curving dirt lane discs + stepping stones — no slab/checker).
- anchors.json / stats.json / scene_placements.json ({len(scene)} placements, calm lane context:
  houses back, varied fences/hedges both sides, gates/stile/arch offset, foreground open).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene lane), preview_sheet.png.
  Source m2_briarfence1.py.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; hedges/foliage are faceted balls/cones.
- Gate swing baked ajar (anchor reserved, no hinge/rig claim); stile climb untested.
- Painter-sort software proof, composite glow, night is a grade + lit windows/lanterns, not engine light.
- COL single box per prop, LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2briarfence1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for fn_ in sorted(os.listdir(OUT)):
        if fn_!="m2briarfence1.zip": z.write(os.path.join(OUT,fn_),fn_)
    z.write(os.path.join(WS,"m2_briarfence1.py"),"m2_briarfence1.py")
with zipfile.ZipFile(zp) as z:
    print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn_ in sorted(os.listdir(OUT)):
    if fn_.endswith(".glb"):
        d=open(os.path.join(OUT,fn_),'rb').read()
        assert d[:4]==b'glTF', fn_
        n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n])
        print("glb ok",fn_,[x.get('name') for x in j['nodes']][:3])
print("DONE")
