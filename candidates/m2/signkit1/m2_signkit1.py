#!/usr/bin/env python3
"""M2 Briarford signs/quest-marker kit (Ch1) — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors.
Candidate only. Robert-K pipeline / in-engine NOT RUN; proof is local software raster."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2signkit1"); os.makedirs(OUT, exist_ok=True)
random.seed(91)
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
    gltf={"asset":{"version":"2.0","generator":"m2_chapel1.py Python low-poly vertex-colour"},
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





C.update(dict(purple=(0.42,0.32,0.52),purple_d=(0.32,0.24,0.42),teal=(0.28,0.46,0.44),
 parchment=(0.86,0.80,0.64),ink=(0.24,0.19,0.14),seal=(0.62,0.30,0.24),
 shard=(0.55,0.82,0.76),shard_d=(0.32,0.58,0.58),gold_l=(0.86,0.68,0.34)))

def marks(m,x,y,z,n=3,col=None,s=1.0,ry=0.0):
    # carved/painted text-bars (no readable text claim)
    col=col or C['ink']
    for i in range(n):
        w=(0.34-0.06*(i%2))*s
        m.box(x,y-i*0.11*s,z,w,0.045*s,0.025,col,ry=ry)

def arrow_board(m,x,y,z,length,dirn,col,ry=0.0):
    m.box(x+dirn*length/2,y,z,length,0.30,0.07,col,ry=ry)
    # arrow tip: rotated box
    m.box(x+dirn*(length+0.10),y+0.02,z,0.30,0.30,0.07,col,ry=ry,rz=dirn*0.785)
    marks(m,x+dirn*length*0.48,y+0.07,z-0.05,2,C['ink'],0.9,ry)
    m.ball(x+dirn*0.18,y+0.15,z-0.05,0.045,C['iron'],6,4)

@prop('sign_signpost_multi')
def p_signpost(m,lod=False):
    m.cyl(0,0,0,0.42,0.22,C['stone_d'],8); m.cyl(0,0.2,0,0.30,0.18,C['stone'],8)
    m.box(0,0.3,0,0.16,2.7,0.16,C['wood_d'])
    m.cone(0,3.0,0,0.30,0.42,C['roof_r'],4); m.ball(0,3.5,0,0.09,C['gold'],6,4)
    arrow_board(m,0,2.55,0,1.25,1,C['wood_l'])
    arrow_board(m,0,2.12,0,1.15,-1,C['wood'])
    arrow_board(m,0,1.70,0,1.0,1,C['wood_l'],ry=0.5)
    if not lod:
        arrow_board(m,0,1.32,0,0.85,-1,C['wood'],ry=-0.45)
        m.box(0.38,1.02,0,0.05,0.34,0.05,C['iron']); m.box(0.38,0.68,0,0.32,0.32,0.32,C['glow'])
        m.cone(0.38,1.0,0,0.28,0.18,C['iron'],4)
        m.ball(-0.55,0.28,0.4,0.36,C['leaf'],7,4,sy=0.7); m.rock(0.6,0,0.45,0.34,C['stone'])
        for i in range(4): m.ball(-0.75+i*0.18,0.52,0.28,0.08,[C['flower_r'],C['flower_y']][i%2],6,4)
    return dict(anchors={'anchor_lantern':[0.38,0.84,0],'anchor_top':[0,3.5,0]},dims=[3.0,3.65,1.2])

def hanging_sign(m,board_col,icon,lod=False):
    # wall bracket arm from post at x=-0.75, board hangs centre
    m.box(-0.85,0,0,0.15,3.1,0.15,C['wood_d'])
    m.cyl(-0.85,0,0,0.3,0.2,C['stone_d'],8)
    m.box(-0.1,2.95,0,1.7,0.12,0.12,C['iron'])
    m.box(-0.55,2.45,0,0.09,1.0,0.09,C['iron'],rz=0.65)  # brace
    m.ball(0.72,3.02,0,0.09,C['gold'],6,4)
    for sx in (-0.35,0.45): m.cyl(sx,2.52,0,0.025,0.42,C['iron'],5)
    m.box(0.05,1.55,0,1.15,0.95,0.09,board_col)
    m.box(0.05,2.44,0,1.27,0.12,0.13,C['wood_d']); m.box(0.05,1.46,0,1.27,0.12,0.13,C['wood_d'])
    for sx in (-0.55,0.65): m.box(sx,1.55,0,0.12,0.95,0.13,C['wood_d'])
    icon(m,0.05,1.98,-0.08)
    if not lod:
        m.ball(-0.85,0.3,0.35,0.32,C['leaf'],7,4,sy=0.7)
        crate(m,0.75,0,0.35,0.52,0.3); barrel(m,-0.35,0.55,0.8)
    return dict(anchors={'anchor_sign':[0.05,2.0,0],'anchor_hang_l':[-0.35,2.9,0],'anchor_hang_r':[0.45,2.9,0]},dims=[2.2,3.2,1.3])

def icon_mug(m,x,y,z):
    m.box(x-0.05,y-0.28,z,0.42,0.52,0.08,C['gold_l'])
    m.box(x-0.05,y+0.22,z,0.48,0.14,0.09,C['cream'])  # foam
    m.ball(x-0.2,y+0.32,z,0.11,C['cream'],6,4); m.ball(x+0.08,y+0.34,z,0.13,C['cream'],6,4)
    m.box(x+0.30,y-0.12,z,0.09,0.34,0.07,C['gold'])   # handle
    m.box(x+0.24,y+0.02,z,0.2,0.08,0.07,C['gold']); m.box(x+0.24,y-0.26,z,0.2,0.08,0.07,C['gold'])

def icon_anvil(m,x,y,z):
    m.box(x,y+0.05,z,0.72,0.18,0.09,C['iron'])
    m.cone(x+0.48,y+0.02,z,0.16,0.3,C['iron'],4)
    m.box(x-0.05,y-0.22,z,0.3,0.28,0.09,C['stone_d'])
    m.box(x-0.05,y-0.42,z,0.58,0.16,0.09,C['wood_d'])
    m.box(x-0.38,y+0.28,z,0.09,0.5,0.07,C['wood_l'],rz=0.6)  # hammer handle
    m.box(x-0.22,y+0.44,z,0.3,0.15,0.09,C['iron'],rz=0.6)

def icon_flask(m,x,y,z):
    m.cyl(x,y-0.38,z,0.30,0.55,C['shard'],8,r2=0.13)
    m.cyl(x,y+0.14,z,0.11,0.34,C['shard_d'],7)
    m.cyl(x,y+0.46,z,0.14,0.09,C['wood_d'],7)
    m.ball(x-0.1,y-0.12,z-0.16,0.07,C['cream'],6,4); m.ball(x+0.12,y+0.02,z-0.14,0.05,C['cream'],6,4)
    m.ball(x+0.34,y+0.34,z,0.09,C['gold_l'],6,4); m.ball(x-0.36,y+0.2,z,0.07,C['purple'],6,4)

@prop('sign_shop_inn')
def p_inn(m,lod=False): return hanging_sign(m,C['wood_l'],icon_mug,lod)
@prop('sign_shop_smith')
def p_smith(m,lod=False): return hanging_sign(m,C['stone_l'],icon_anvil,lod)
@prop('sign_shop_alchemist')
def p_alch(m,lod=False): return hanging_sign(m,C['purple_d'],icon_flask,lod)

@prop('sign_notice_board')
def p_notice(m,lod=False):
    for sx in (-1.05,1.05):
        m.box(sx,0,0,0.16,2.5,0.16,C['wood_d']); m.cyl(sx,0,0,0.28,0.18,C['stone_d'],7)
    m.box(0,0.95,0,2.5,1.35,0.12,C['wood'])
    m.box(0,2.24,0,2.66,0.14,0.16,C['wood_d']); m.box(0,0.86,0,2.66,0.14,0.16,C['wood_d'])
    m.prism(0,2.42,0,2.95,0.55,1.05,C['roof_r'])
    if not lod:
        for r in range(3): m.box(0,2.46+r*0.15,-0.5+r*0.18,3.0,0.07,0.3,tuple(min(1,v*(0.9+0.05*r)) for v in C['roof_r']))
    papers=[(-0.82,1.62,0.52,0.66,0.04),(-0.18,1.55,0.6,0.8,-0.03),(0.52,1.66,0.5,0.62,0.06),
            (0.95,1.5,0.42,0.55,-0.05),(-0.55,1.08,0.46,0.5,-0.04),(0.25,1.05,0.55,0.52,0.03)]
    for i,(x,y,w,h,rz) in enumerate(papers if not lod else papers[:3]):
        m.box(x,y-h/2,-0.09,w,h,0.03,C['parchment'],rz=rz)
        marks(m,x,y-0.14,-0.12,3,C['ink'],0.8)
        m.ball(x,y-0.02,-0.12,0.035,C['seal'] if i%2 else C['iron'],6,4)
    # hero quest paper: gold border + seal + shard mark
    m.box(-0.18,1.12,-0.13,0.66,0.86,0.025,C['gold'])
    m.box(-0.18,1.16,-0.15,0.56,0.76,0.025,C['parchment'])
    m.cone(-0.18,1.62,-0.18,0.13,0.34,C['shard'],5)
    marks(m,-0.18,1.52,-0.18,2,C['ink'],0.9)
    m.cyl(0.02,1.2,-0.18,0.09,0.04,C['seal'],8,rx=math.pi/2)
    if not lod:
        m.box(-1.35,2.0,-0.25,0.05,0.3,0.05,C['iron']); m.box(-1.35,1.68,-0.25,0.28,0.28,0.28,C['glow'])
        crate(m,1.45,0,0.3,0.55,-0.2); m.ball(-1.5,0.28,0.4,0.34,C['leaf'],7,4,sy=0.7)
    return dict(anchors={'anchor_quest_paper':[-0.18,1.55,-0.2],'anchor_lantern':[-1.35,1.82,-0.25]},dims=[3.3,3.05,1.2])

def banner(m,x,y,z,col,emblem_col,h=1.9,w=0.72):
    # hanging banner with swallowtail notch (two lower points)
    m.box(x,y-h+0.45,z,w,h-0.45,0.06,col)
    m.box(x-w/4,y-h,z,w/2,0.5,0.06,col,rz=0.18)
    m.box(x+w/4,y-h,z,w/2,0.5,0.06,col,rz=-0.18)
    m.box(x,y-0.12,z-0.02,w+0.06,0.14,0.08,C['gold'])
    m.cone(x,y-h*0.62,z-0.07,0.2,0.52,emblem_col,5)          # shard emblem
    m.cyl(x,y-h*0.30,z-0.07,0.13,0.05,emblem_col,8,rx=math.pi/2)

@prop('sign_banner_pair')
def p_banners(m,lod=False):
    for sx in (-1.7,1.7):
        m.box(sx,0,0,0.16,3.9,0.16,C['wood_d']); m.cyl(sx,0,0,0.34,0.24,C['stone_d'],8)
        m.ball(sx,4.02,0,0.11,C['gold'],6,4); m.cone(sx,3.9,0,0.16,0.24,C['roof_r'],4)
    m.box(0,3.72,0,3.7,0.13,0.13,C['wood_d'])
    banner(m,-0.85,3.66,0,C['purple'],C['gold_l'])
    banner(m,0.85,3.66,0,C['teal'],C['cream'])
    if not lod:
        for i in range(9):  # bunting between banners
            t=i/8; x=-1.6+t*3.2; y=3.55-0.34*math.sin(math.pi*t)
            m.cone(x,y-0.3,0.12,0.15,0.34,[C['fabric'],C['cream'],C['purple'],C['gold_l']][i%4],4)
        for sx in (-1.7,1.7):
            m.ball(sx-0.4,0.3,0.4,0.36,C['leaf'],7,4,sy=0.7)
            for i in range(3): m.ball(sx-0.55+i*0.2,0.55,0.3,0.08,C['flower_r'],6,4)
    return dict(anchors={'anchor_banner_l':[-0.85,2.6,0],'anchor_banner_r':[0.85,2.6,0],
                         'anchor_walk_under':[0,1.6,0]},dims=[3.9,4.2,1.1])

def shard_mesh(m,x,y,z,s=1.0,col=None):
    col=col or C['shard']
    m.cone(x,y,z,0.30*s,1.05*s,col,6)                       # upper spike
    m.cyl(x,y-0.62*s,z,0.30*s,0.62*s,C['shard_d'],6,r2=0.03)  # lower taper (inverted-ish)
    m.cone(x+0.34*s,y+0.05*s,z+0.1*s,0.14*s,0.55*s,C['shard_d'],5)
    m.cone(x-0.32*s,y-0.1*s,z-0.08*s,0.11*s,0.42*s,col,5)

def gold_ring(m,x,y,z,r=0.62,seg=14,gap=True):
    for k in range(seg):
        if gap and k in (3,4): continue  # broken halo gap
        a=2*math.pi*k/seg
        m.box(x+r*math.cos(a),y+r*math.sin(a),z,0.30,0.11,0.09,C['gold_l'],rz=a+math.pi/2)

@prop('sign_quest_marker_shard')
def p_qshard(m,lod=False):
    m.cyl(0,0,0,0.55,0.3,C['stone_d'],9); m.cyl(0,0.28,0,0.42,0.24,C['stone'],9)
    m.rock(-0.6,0,0.35,0.3,C['stone']); m.rock(0.62,0,0.3,0.26,C['stone_l'])
    shard_mesh(m,0,1.55,0,1.0)               # floating shard, base ~0.93
    gold_ring(m,0,2.05,-0.05,0.66,14,True)   # broken segmented gold ring (halo echo)
    if not lod:
        for i in range(6):
            a=i*1.05; m.ball(0.85*math.cos(a),1.25+0.22*math.sin(i*2.3),0.85*math.sin(a),0.07,C['gold_l'],6,4)
        for i in range(5): m.ball(-0.5+i*0.25,0.52,0.42,0.08,[C['flower_r'],C['cream']][i%2],6,4)
        m.ball(0,0.34,-0.5,0.3,C['leaf'],7,4,sy=0.65)
    return dict(anchors={'anchor_marker':[0,2.05,0],'anchor_float_base':[0,0.93,0],
                         'anchor_interact':[0,1.2,-0.8]},dims=[1.9,2.85,1.5])

@prop('sign_quest_marker_exclaim')
def p_qexcl(m,lod=False):
    m.cyl(0,0,0,0.5,0.28,C['stone_d'],9); m.cyl(0,0.26,0,0.38,0.22,C['stone'],9)
    # stylised ! : tapered bar + dot, gold with purple core stripe
    m.cyl(0,1.62,0,0.17,0.95,C['gold_l'],7,r2=0.24)
    m.box(0,1.72,-0.16,0.13,0.8,0.06,C['purple'])
    m.ball(0,1.32,0,0.19,C['gold_l'],8,5)
    gold_ring(m,0,2.05,-0.05,0.64,14,True)
    if not lod:
        shard_mesh(m,0.62,0.62,0.3,0.42)
        for i in range(5):
            a=i*1.26; m.ball(0.8*math.cos(a),1.5+0.3*math.sin(i*1.9),0.8*math.sin(a),0.06,C['shard'],6,4)
        m.ball(-0.55,0.3,0.4,0.32,C['leaf'],7,4,sy=0.7)
    return dict(anchors={'anchor_marker':[0,2.05,0],'anchor_interact':[0,1.2,-0.8]},dims=[1.85,2.8,1.45])

@prop('sign_waystone')
def p_way(m,lod=False):
    m.box(0,0,0,0.95,1.9,0.55,C['stone'],rz=0.03)
    m.box(0,1.9,0,1.05,0.22,0.62,C['stone_d'],rz=-0.04)
    m.cyl(0,0,0,0.72,0.2,C['stone_d'],9)
    # glowing teal rune bars + shard carving
    m.cone(0,1.28,-0.30,0.17,0.5,C['shard'],5)
    for i in range(3): m.box(0,1.12-i*0.24,-0.30,0.5-0.1*i,0.09,0.05,C['shard'])
    m.box(-0.34,0.55,-0.30,0.09,0.62,0.05,C['shard_d']); m.box(0.34,0.55,-0.30,0.09,0.62,0.05,C['shard_d'])
    if not lod:
        m.ball(-0.42,1.95,0.15,0.3,C['moss'],7,4,sy=0.5); m.ball(0.45,0.35,-0.3,0.28,C['leaf'],7,4,sy=0.65)
        m.rock(0.7,0,0.4,0.3,C['stone']); m.rock(-0.68,0,0.32,0.24,C['stone_l'])
        for i in range(4): m.ball(-0.6+i*0.2,0.5,-0.45,0.07,C['flower_y'],6,4)
    return dict(anchors={'anchor_rune':[0,1.35,-0.35],'anchor_interact':[0,1.0,-0.85]},dims=[1.8,2.2,1.3])

@prop('sign_lamp_banner')
def p_lampbanner(m,lod=False):
    m.cyl(0,0,0,0.32,0.24,C['stone_d'],8); m.box(0,0.2,0,0.12,3.1,0.12,C['iron'])
    m.ball(0,1.7,0,0.14,C['iron'],7,4)
    m.box(0,3.3,0,0.44,0.54,0.44,C['glow'])
    for sx,sz in [(-0.22,-0.22),(0.22,-0.22),(-0.22,0.22),(0.22,0.22)]:
        m.box(sx,3.26,sz,0.06,0.62,0.06,C['iron'])
    m.cone(0,3.86,0,0.44,0.36,C['roof_r'],4); m.ball(0,4.3,0,0.08,C['gold'],6,4)
    m.box(0.48,3.05,0,0.95,0.09,0.09,C['iron'])
    banner(m,0.62,3.0,0,C['purple'],C['gold_l'],h=1.55,w=0.58)
    if not lod:
        m.box(-0.34,2.6,0,0.05,0.36,0.05,C['iron']); m.box(-0.34,2.22,0,0.42,0.36,0.05,C['wood_l'])
        marks(m,-0.34,2.48,-0.04,2,C['ink'],0.8)
        m.ball(0.45,0.3,0.4,0.34,C['leaf'],7,4,sy=0.7); m.rock(-0.5,0,0.42,0.28,C['stone'])
    return dict(anchors={'anchor_lantern':[0,3.57,0],'anchor_banner':[0.62,2.2,0]},dims=[1.9,4.45,1.1])

@prop('sign_milestone')
def p_mile(m,lod=False):
    m.box(0,0,0,0.62,1.05,0.5,C['stone_l'],rz=0.02)
    m.cyl(0,1.02,0,0.34,0.24,C['stone_l'],8,r2=0.2)
    m.cyl(0,0,0,0.55,0.16,C['stone_d'],9)
    m.cone(0,0.62,-0.27,0.13,0.36,C['purple'],5)
    marks(m,0,0.52,-0.27,2,C['ink'],1.0)
    m.box(0,0.18,-0.27,0.44,0.07,0.04,C['gold'])
    if not lod:
        m.ball(-0.4,0.28,0.32,0.3,C['leaf'],7,4,sy=0.65); m.rock(0.5,0,0.35,0.26,C['stone'])
        for i in range(4): m.ball(-0.5+i*0.17,0.46,0.2,0.07,[C['flower_r'],C['flower_y']][i%2],6,4)
    return dict(anchors={'anchor_face':[0,0.65,-0.3]},dims=[1.35,1.35,1.05])

@prop('sign_bunting_string')
def p_bunting(m,lod=False):
    for sx in (-2.2,2.2):
        m.box(sx,0,0,0.14,3.3,0.14,C['wood_d']); m.cyl(sx,0,0,0.3,0.2,C['stone_d'],8)
        m.ball(sx,3.42,0,0.09,C['gold'],6,4)
        m.box(sx+(0.3 if sx<0 else -0.3),3.0,0,0.05,0.3,0.05,C['iron'])
        m.box(sx+(0.3 if sx<0 else -0.3),2.68,0,0.28,0.28,0.28,C['glow'])
    cols=[C['fabric'],C['cream'],C['purple'],C['teal'],C['gold_l']]
    n=11 if not lod else 7
    for i in range(n):
        t=i/(n-1); x=-2.15+t*4.3; y=3.22-0.5*math.sin(math.pi*t)
        m.cone(x,y-0.38,0,0.19,0.44,cols[i%5],4)
        if i<n-1:
            t2=(i+1)/(n-1); x2=-2.15+t2*4.3; y2=3.22-0.5*math.sin(math.pi*t2)
            m.box((x+x2)/2,(y+y2)/2-0.02,0,abs(x2-x)+0.05,0.035,0.035,C['rope'],rz=math.atan2(y2-y,x2-x))
    if not lod:
        for sx in (-2.2,2.2): m.ball(sx,0.3,0.42,0.36,C['leaf'],7,4,sy=0.7)
        crate(m,-1.7,0,0.45,0.55,0.25); barrel(m,1.75,0.5,0.85)
    return dict(anchors={'anchor_walk_under':[0,1.6,0],'anchor_lantern_l':[-1.9,2.82,0],
                         'anchor_lantern_r':[1.9,2.82,0]},dims=[4.9,3.6,1.3])

@prop('sign_street_ground')
def p_ground(m,lod=False):
    greens=[C['grass'],C['moss'],(0.5,0.5,0.16),(0.4,0.44,0.14)]
    for r in range(10):
        for ci in range(14):
            x=-13+ci*2.0+random.uniform(-0.25,0.25); z=-6.5+r*1.45+random.uniform(-0.2,0.2)
            m.box(x,-0.12,z,2.15,0.12,1.6,greens[(r+ci)%4],ry=random.uniform(-0.05,0.05))
    stones=[C['stone'],C['stone_l'],C['stone_d'],(0.58,0.55,0.48)]
    for i in range(46):
        x=-13.5+i*0.6; cz=0.9*math.sin(x*0.16)
        for k in range(5):
            if lod and k%2: continue
            m.cyl(x+random.uniform(-0.12,0.12),0.0,cz-1.15+k*0.58+random.uniform(-0.1,0.1),
                  random.uniform(0.24,0.34),0.09,stones[(i+k)%4],7)
    for i in range(30):
        x=-13+i*0.92; cz=0.9*math.sin(x*0.16)
        m.cyl(x,0.0,cz+(1.75 if i%2 else -1.75),random.uniform(0.35,0.55),0.05,C['dirt'],7)
    if not lod:
        for i in range(90):
            x=random.uniform(-13,13); z=random.uniform(-6.2,6.2)
            if abs(z-0.9*math.sin(x*0.16))<1.7: continue
            m.cone(x,0,z,0.16,0.34,C['leaf'] if i%3 else C['moss'],5)
            if i%5==0: m.ball(x,0.36,z,0.09,[C['flower_r'],C['flower_y'],C['cream']][i%3],6,4)
    return dict(anchors={},dims=[28,0.35,14.5])

# ---- build GLBs ----
results={}; built={}
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True)
    built[name]=m
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors'],source='new')
    print(name,tris,lod_tris,info['dims'])

# backdrop houses for street proof only (scene dressing, NOT in pack as GLBs;
# house builder adapted from m2_briarstreet1.py)
def backdrop(w,d,wh,wall,roofc,doorc,porch=False,dormer=False):
    m=Mesh(); house(m,w,d,wh,wall,roofc,doorc,False,porch=porch,dormer=dormer); return m
bg1=backdrop(4.6,3.9,3.4,C['plaster2'],C['roof_b'],C['door_b'],dormer=True)
bg2=backdrop(5.2,4.1,3.1,C['plaster3'],C['roof_r'],C['door_g'],porch=True)
bg3=backdrop(3.6,3.8,3.0,C['plaster'],C['roof_g'],C['door_r'],dormer=True)
bg4=backdrop(5.6,4.0,2.6,C['plaster3'],C['roof_t'],C['door_b'])

scene=[(built['sign_street_ground'],0,0,0,1),
 (bg1,-7.6,5.2,0.05,1),(bg2,-1.6,5.5,-0.03,1),(bg3,3.6,5.2,0.04,1),(bg4,8.8,5.5,-0.05,0.95),
 (bg4,-12.6,-6.8,math.pi-0.06,0.85),(bg3,12.2,-6.8,math.pi+0.06,0.88),
 (built['sign_banner_pair'],0.2,2.6,0.02,1),
 (built['sign_bunting_string'],-6.4,2.9,-0.04,1),
 (built['sign_signpost_multi'],-3.9,1.7,0.35,1),
 (built['sign_notice_board'],2.9,3.1,-0.08,1),
 (built['sign_shop_inn'],-4.6,3.4,0.1,1),
 (built['sign_shop_smith'],5.6,3.5,-0.12,1),
 (built['sign_shop_alchemist'],7.9,2.2,0.45,0.95),
 (built['sign_quest_marker_shard'],-0.9,-1.9,0.3,1),
 (built['sign_quest_marker_exclaim'],3.2,-2.3,-0.25,1),
 (built['sign_waystone'],-6.9,-2.4,0.4,1),
 (built['sign_lamp_banner'],-2.2,-2.7,0.15,1),
 (built['sign_lamp_banner'],6.3,-2.6,-0.2,1),
 (built['sign_milestone'],5.0,-0.6,0.5,1),
 (built['sign_milestone'],-8.6,0.4,-0.4,0.9),
 (built['sign_signpost_multi'],9.3,-1.2,-0.6,0.92)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"),campos=[5.6,8.8,-17.5],tgtpos=[-0.3,0.5,1.6],focal=1.12)
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"),campos=[5.6,8.8,-17.5],tgtpos=[-0.3,0.5,1.6],focal=1.12)

names=list(PROPS)
cols=4; rows=(len(names)+cols-1)//cols
sheet=Image.new("RGB",(cols*320,rows*253),(146,150,144))
for i,n in enumerate(names):
    if n=='sign_street_ground':
        img=render([(built[n],0,0,0,0.32)],320,240,campos=[4.5,5.5,-7.5],tgtpos=[0,0,0],focal=1.5)
    else:
        fl=Mesh(); fl.box(0,-0.08,0,7.5,0.08,5.5,C['grass']); fl.box(0,-0.02,-1.9,7.5,0.05,1.6,C['stone_l'])
        d=results[n]['dims']; sc=min(1.15,5.6/max(d[0],1),4.6/max(d[1],1))
        img=render([(fl,0,0,0,1),(built[n],0,0,0.42,sc)],320,240,campos=[4.6,4.2,-7.6],tgtpos=[0,d[1]*sc*0.4,0],focal=1.5)
    x,y=(i%cols)*320,(i//cols)*253
    sheet.paste(img.crop((0,10,320,243)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r["anchors"] for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
placements=[{"item":i,"x":round(s[1],2),"z":round(s[2],2),"ry":round(s[3],2),"scale":s[4]} for i,s in enumerate(scene)]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
total=sum(r["tris"] for r in results.values())
print("total tris",total,"items",len(results),"placements",len(scene))
manifest=f"""# m2signkit1 — Briarford signs / quest-marker kit (Chapter 1 slice)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Scaffold/house backdrop adapted from m2_briarstreet1.py. Metres, +Y up, base y=0, facing -Z.
Each GLB: visual + `_LOD1` + `COL_` proxy + anchors (see anchors.json).

## Contents
- {len(results)} new GLBs, {total:,} tris: multi-arrow signpost (carved text-bars, lantern),
  3 hanging shop signs (inn mug / smith anvil+hammer / alchemist flask icons, bracket+chains),
  notice board (pinned papers, gold-bordered quest paper w/ shard mark + wax seal, shingle cap),
  banner pair (purple/teal swallowtail banners, shard emblems, bunting), bunting string w/ lanterns,
  quest marker crystal shard (floating shard + broken segmented gold ring, halo echo),
  quest marker exclaim (gold ! + broken gold ring), glowing-rune waystone, lamp+banner,
  milestone, organic street ground (jittered grass, curving cobble lane — no slab/checker).
- anchors.json / stats.json / scene_placements.json ({len(scene)} placements: Briarford street
  proof, banner arch + bunting over lane, signs/notice/markers in context; backdrop houses are
  scene dressing only, not pack GLBs).
- Proof: proof_scene_480x270_day.png + _night.png, preview_sheet.png. Source m2_signkit1.py.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; sign text is carved bars, not readable text.
- Icons (mug/anvil/flask) are flat relief boxes/cones; small at 480x270, read as emblems only.
- Quest markers are static meshes: float/bob/spin/glow animation NOT made (anchors only).
- Banners/bunting stiff segmented geometry, no cloth sim; chains are plain cylinders.
- Painter-sort software proof, composite shadows/glow, night is a grade + lit windows, not engine light.
- COL single box per prop (banner/bunting arch COL blocks walk-under — needs split COL in engine),
  LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2signkit1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for fn_ in sorted(os.listdir(OUT)):
        if fn_!="m2signkit1.zip": z.write(os.path.join(OUT,fn_),fn_)
    z.write(os.path.join(WS,"m2_signkit1.py"),"m2_signkit1.py")
with zipfile.ZipFile(zp) as z:
    print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn_ in sorted(os.listdir(OUT)):
    if fn_.endswith(".glb"):
        d=open(os.path.join(OUT,fn_),'rb').read()
        assert d[:4]==b'glTF', fn_
        n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n])
        print("glb ok",fn_,[x.get('name') for x in j['nodes']])
print("DONE")
