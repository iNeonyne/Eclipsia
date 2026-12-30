#!/usr/bin/env python3
"""M2 Briarford weather mesh kit (Ch1) — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors.
Candidate only. Robert-K pipeline / in-engine NOT RUN; proof is local software raster."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2ch1weather1"); os.makedirs(OUT, exist_ok=True)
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
    gltf={"asset":{"version":"2.0","generator":"m2_ch1weather1.py Python low-poly vertex-colour"},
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

C.update(dict(rain=(0.62,0.74,0.80),rain_d=(0.42,0.56,0.66),snow=(0.88,0.89,0.86),
 snow_d=(0.72,0.76,0.80),fog=(0.78,0.80,0.76),fog_d=(0.62,0.66,0.64),
 puddle=(0.37,0.49,0.53),puddle_l=(0.58,0.68,0.70),wet=(0.34,0.33,0.30),
 leaf_o=(0.66,0.42,0.22),leaf_y=(0.72,0.56,0.28),leaf_r=(0.56,0.32,0.24),
 ice=(0.68,0.80,0.84),purple=(0.42,0.32,0.52)))

def ring_flat(m,x,y,z,r,col,seg=14,w=0.07,h=0.035):
    for k in range(seg):
        a=2*math.pi*k/seg
        m.box(x+r*math.cos(a),y,z+r*math.sin(a)*0.72,w*2.2,h,w,col,ry=-a)

@prop('weather_rain_streaks')
def p_rain(m,lod=False):
    n=46 if not lod else 22
    for i in range(n):
        x=-2.6+5.2*((i*37)%23)/22+random.uniform(-0.12,0.12)
        z=-1.5+3.0*((i*53)%17)/16
        y=0.4+3.4*((i*29)%19)/18
        ln=0.55+0.35*((i*13)%5)/4
        m.box(x,y,z,0.035,ln,0.035,C['rain'] if i%3 else C['rain_d'],rz=0.22)
        if i%6==0: m.ball(x+0.10,y-0.08,z,0.045,C['puddle_l'],6,4)
    return dict(anchors={'anchor_spawn_top':[0,4.2,0],'anchor_wind_dir':[0.8,3.6,0]},dims=[5.8,4.3,3.4])

@prop('weather_rain_sheet_edge')
def p_rainsheet(m,lod=False):
    # denser slanted curtain for roof-edge / doorway drip line
    n=34 if not lod else 18
    for i in range(n):
        x=-2.2+4.4*i/(n-1); y=1.5+1.7*((i*31)%11)/10
        m.box(x,y,random.uniform(-0.25,0.25),0.05,0.9,0.05,C['rain'],rz=0.16)
    m.box(0,3.32,0,4.7,0.16,0.4,C['wood_d']); m.box(0,3.46,0,4.8,0.12,0.55,C['wet'])
    for i in range(9 if not lod else 5):
        x=-2.0+i*0.5; ring_flat(m,x,0.02,0.15,0.20,C['puddle_l'],10,0.045)
        m.cone(x,0.03,0.15,0.06,0.16,C['rain'],5)
    return dict(anchors={'anchor_drip_line':[0,3.3,0],'anchor_splash_row':[0,0.1,0.15]},dims=[4.9,3.5,1.2])

def drift(m,sx,sz,h,lod=False):
    # overlapping flattened faceted mounds, wind-tail to +X
    m.ball(0,h*0.35,0,sx,C['snow'],9,5,sy=h/max(sx,0.01))
    m.ball(sx*0.75,h*0.22,sz*0.18,sx*0.62,C['snow_d'],8,5,sy=h*0.7/max(sx,0.01))
    m.ball(-sx*0.62,h*0.2,-sz*0.22,sx*0.55,C['snow'],8,5,sy=h*0.65/max(sx,0.01))
    m.ball(sx*1.25,h*0.1,sz*0.3,sx*0.42,C['snow_d'],7,4,sy=h*0.4/max(sx,0.01))
    if not lod:
        for i in range(7):
            x=-sx*0.7+i*sx*0.28; m.ball(x,h*0.72-abs(i-3)*h*0.09,random.uniform(-sz*0.3,sz*0.3),0.16,C['snow'],6,4,sy=0.55)
        # half-buried stones / grass tips poking through
        m.rock(-sx*0.85,0,sz*0.45,0.24,C['stone_d'])
        for i in range(5): m.cone(sx*0.4+i*0.22,0,sz*0.55,0.07,0.34,C['moss'],5)

@prop('weather_snow_drift_large')
def p_driftl(m,lod=False):
    drift(m,1.55,1.1,0.95,lod)
    return dict(anchors={'anchor_crest':[0,0.95,0],'anchor_walk_block':[0,0.45,0]},dims=[4.4,1.15,2.5])

@prop('weather_snow_drift_small')
def p_drifts(m,lod=False):
    drift(m,0.85,0.65,0.5,lod)
    return dict(anchors={'anchor_crest':[0,0.5,0]},dims=[2.6,0.65,1.6])

@prop('weather_snow_roof_cap')
def p_roofcap(m,lod=False):
    # cap slab following a gable slope pair, for house-roof overlay placement
    m.box(-0.85,0.42,0,1.95,0.20,2.6,C['snow'],rz=0.42)
    m.box(0.85,0.42,0,1.95,0.20,2.6,C['snow_d'],rz=-0.42)
    m.box(0,0.80,0,0.44,0.24,2.65,C['snow'])
    if not lod:
        for i in range(6):
            m.ball(-1.45+i*0.28,0.30+i*0.11,-1.1+ (i%3)*0.9,0.22,C['snow'],6,4,sy=0.5)
            m.ball(1.45-i*0.28,0.30+i*0.11,1.0-(i%3)*0.85,0.2,C['snow_d'],6,4,sy=0.5)
    return dict(anchors={'anchor_ridge':[0,1.05,0],'anchor_eave_l':[-1.7,0.15,0],'anchor_eave_r':[1.7,0.15,0]},dims=[3.7,1.2,2.9])

@prop('weather_fog_bank_low')
def p_foglow(m,lod=False):
    blobs=[(0,0.42,0,1.7),( -1.7,0.34,0.35,1.15),(1.75,0.36,-0.3,1.25),(-0.8,0.62,-0.55,1.0),(0.95,0.6,0.55,1.05),(2.9,0.26,0.4,0.8),(-2.9,0.24,-0.35,0.75)]
    for i,(x,y,z,r) in enumerate(blobs if not lod else blobs[:4]):
        m.ball(x,y,z,r,C['fog'] if i%2 else C['fog_d'],9,5,sy=0.30)
    if not lod:
        for i in range(6): m.ball(-2.4+i*0.95,0.78+0.1*math.sin(i*2.1),random.uniform(-0.6,0.6),0.55,C['fog'],7,4,sy=0.32)
    return dict(anchors={'anchor_fog_centre':[0,0.55,0],'anchor_drift_dir':[1.5,0.55,0]},dims=[7.4,1.15,3.0])

@prop('weather_fog_wisp_tall')
def p_fogwisp(m,lod=False):
    for i in range(5 if not lod else 3):
        m.ball(math.sin(i*1.4)*0.4,0.45+i*0.52,math.cos(i*1.1)*0.25,0.95-i*0.13,
               C['fog'] if i%2 else C['fog_d'],8,5,sy=0.55)
    if not lod:
        m.ball(0.75,0.35,0.4,0.6,C['fog'],7,4,sy=0.35); m.ball(-0.8,0.3,-0.35,0.55,C['fog_d'],7,4,sy=0.35)
    return dict(anchors={'anchor_wisp_top':[0,2.9,0],'anchor_base':[0,0.3,0]},dims=[2.5,3.2,1.9])

def puddle(m,rx,rz,lod=False):
    m.cyl(0,0.0,0,rx,0.045,C['wet'],11)
    # squashed disc via scaled ring of segments + centre
    m.ball(0,0.015,0,rx,C['puddle'],11,4,sy=0.045/max(rx,0.01))
    m.ball(rx*0.45,0.02,rz*0.3,rx*0.55,C['puddle'],9,4,sy=0.05/max(rx,0.01))
    m.ball(-rx*0.5,0.02,-rz*0.25,rx*0.48,C['puddle_l'],9,4,sy=0.05/max(rx,0.01))
    ring_flat(m,rx*0.15,0.055,0,rx*0.42,C['puddle_l'],14,0.05)
    if not lod:
        ring_flat(m,-rx*0.35,0.055,rz*0.2,rx*0.26,C['rain'],11,0.04)
        ring_flat(m,rx*0.55,0.055,-rz*0.3,rx*0.20,C['puddle_l'],10,0.04)
        for i in range(5): m.rock(-rx+ i*rx*0.5,0,rz*(0.85 if i%2 else -0.85),0.13,C['stone'])

@prop('weather_puddle_large')
def p_pudl(m,lod=False):
    puddle(m,1.45,1.0,lod)
    return dict(anchors={'anchor_ripple':[0.2,0.1,0],'anchor_reflect':[0,0.08,0]},dims=[3.4,0.22,2.4])

@prop('weather_puddle_small')
def p_puds(m,lod=False):
    puddle(m,0.75,0.55,lod)
    return dict(anchors={'anchor_ripple':[0.1,0.1,0]},dims=[2.0,0.2,1.5])

@prop('weather_splash_rings')
def p_splash(m,lod=False):
    spots=[(-1.1,0.3,0.34),(-0.25,-0.45,0.26),(0.65,0.42,0.4),(1.35,-0.3,0.28),(0.1,0.75,0.22),(-1.55,-0.6,0.24)]
    for i,(x,z,r) in enumerate(spots if not lod else spots[:4]):
        ring_flat(m,x,0.03,z,r,C['puddle_l'],13,0.05)
        ring_flat(m,x,0.045,z,r*0.58,C['rain'],11,0.04)
        m.cone(x,0.04,z,0.07,0.24,C['rain'],5)
        for k in range(3):
            a=k*2.1+i; m.ball(x+0.16*math.cos(a),0.20,z+0.12*math.sin(a),0.045,C['puddle_l'],6,4)
    m.ball(0,0.0,0,1.7,C['puddle'],11,4,sy=0.03)
    return dict(anchors={'anchor_splash_centre':[0,0.15,0]},dims=[3.9,0.45,2.3])

def leaf_pile(m,s,lod=False):
    cols=[C['leaf_o'],C['leaf_y'],C['leaf_r'],C['moss']]
    m.ball(0,s*0.18,0,s,cols[0],9,5,sy=0.42)
    m.ball(s*0.65,s*0.12,s*0.3,s*0.62,cols[1],8,5,sy=0.4)
    m.ball(-s*0.6,s*0.1,-s*0.28,s*0.55,cols[2],8,5,sy=0.4)
    n=26 if not lod else 10
    for i in range(n):
        x=random.uniform(-s*1.25,s*1.25); z=random.uniform(-s*0.8,s*0.8)
        y=max(0.03,s*0.55*(1-(x/(s*1.3))**2-(z/(s*0.9))**2))
        m.box(x,y,z,0.20,0.035,0.13,cols[i%4],ry=random.uniform(0,3.1),rz=random.uniform(-0.25,0.25))
    if not lod:
        for i in range(6):  # swirling airborne leaves
            a=i*1.05; m.box(s*1.15*math.cos(a),0.55+i*0.17,s*0.75*math.sin(a),0.19,0.03,0.12,cols[i%4],ry=a,rz=0.5)

@prop('weather_leaf_pile')
def p_leafpile(m,lod=False):
    leaf_pile(m,1.0,lod)
    return dict(anchors={'anchor_pile_top':[0,0.6,0],'anchor_swirl':[0,1.2,0]},dims=[3.0,1.85,2.2])

@prop('weather_leaf_scatter')
def p_leafscatter(m,lod=False):
    cols=[C['leaf_o'],C['leaf_y'],C['leaf_r'],C['moss']]
    n=44 if not lod else 20
    for i in range(n):
        x=-2.4+4.8*((i*41)%23)/22; z=math.sin(x*0.9)*0.75+random.uniform(-0.55,0.55)
        m.box(x,0.035,z,0.21,0.035,0.14,cols[i%4],ry=random.uniform(0,3.1))
    if not lod:
        for i in range(8):
            x=-2.1+i*0.6; m.box(x,0.5+0.32*math.sin(i*1.7),math.sin(x*0.9)*0.7,0.19,0.03,0.12,cols[i%4],ry=i*0.8,rz=0.55)
    return dict(anchors={'anchor_wind_dir':[2.0,0.7,0]},dims=[5.4,1.15,2.6])

@prop('weather_icicle_row')
def p_icicle(m,lod=False):
    m.box(0,1.55,0,3.4,0.18,0.42,C['wood_d'])          # eave beam the row hangs from
    m.box(0,1.70,0.1,3.55,0.14,0.75,C['snow'])          # snow on eave
    n=11 if not lod else 7
    for i in range(n):
        x=-1.55+3.1*i/(n-1); ln=0.45+0.55*abs(math.sin(i*2.3))
        m.cyl(x,1.58-ln,0,0.085,ln,C['ice'] if i%2 else C['rain'],6,r2=0.10)
        m.cone(x,1.58-ln-0.22,0,0.075,0.24,C['ice'],6)  # tip (cone points up; taper read)
        if i%3==0: m.ball(x,1.52-ln,0,0.05,C['puddle_l'],6,4)
    return dict(anchors={'anchor_eave':[0,1.72,0],'anchor_drip':[0,0.35,0]},dims=[3.8,1.95,1.1])

@prop('weather_mist_ring_shrine')
def p_mistring(m,lod=False):
    # low mist ring around a small crystal shrine stone (Ch1 shard motif)
    m.cyl(0,0,0,0.62,0.3,C['stone_d'],9); m.cyl(0,0.28,0,0.46,0.26,C['stone'],9)
    m.cone(0,0.55,0,0.30,1.0,C['crystal'],6)
    m.cone(0.38,0.55,0.18,0.15,0.55,C['water'],5); m.cone(-0.36,0.55,-0.12,0.12,0.45,C['crystal'],5)
    n=9 if not lod else 6
    for i in range(n):
        a=2*math.pi*i/n
        m.ball(1.35*math.cos(a),0.30+0.08*math.sin(i*2.7),1.0*math.sin(a),0.72,
               C['fog'] if i%2 else C['fog_d'],8,5,sy=0.34)
    if not lod:
        for i in range(5): m.ball(-0.55+i*0.28,0.55,0.52,0.08,[C['flower_r'],C['cream']][i%2],6,4)
    return dict(anchors={'anchor_crystal':[0,1.6,0],'anchor_mist_ring':[1.35,0.4,0]},dims=[4.3,1.85,3.3])

@prop('weather_street_ground_wet')
def p_ground(m,lod=False):
    greens=[(0.38,0.40,0.14),(0.32,0.38,0.16),(0.42,0.43,0.15),(0.35,0.39,0.13)]
    for r in range(10):
        for ci in range(14):
            x=-13+ci*2.0+random.uniform(-0.25,0.25); z=-6.5+r*1.45+random.uniform(-0.2,0.2)
            m.box(x,-0.12,z,2.15,0.12,1.6,greens[(r+ci)%4],ry=random.uniform(-0.05,0.05))
    stones=[C['wet'],C['stone_d'],(0.44,0.43,0.39),(0.38,0.37,0.34)]
    for i in range(46):
        x=-13.5+i*0.6; cz=0.9*math.sin(x*0.16)
        for k in range(5):
            if lod and k%2: continue
            m.cyl(x+random.uniform(-0.12,0.12),0.0,cz-1.15+k*0.58+random.uniform(-0.1,0.1),
                  random.uniform(0.24,0.34),0.09,stones[(i+k)%4],7)
    if not lod:
        for i in range(14):  # standing water sheen discs on lane
            x=-12+i*1.85; cz=0.9*math.sin(x*0.16)
            m.ball(x,0.06,cz+random.uniform(-0.8,0.8),random.uniform(0.4,0.7),C['puddle'],9,4,sy=0.05)
        for i in range(70):
            x=random.uniform(-13,13); z=random.uniform(-6.2,6.2)
            if abs(z-0.9*math.sin(x*0.16))<1.7: continue
            m.cone(x,0,z,0.16,0.32,C['leaf'] if i%3 else C['moss'],5)
    return dict(anchors={},dims=[28,0.35,14.5])

# ---- build GLBs ----
results={}; built={}
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True)
    built[name]=m
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors'],source='new')
    print(name,tris,lod_tris,info['dims'])

def backdrop(w,d,wh,wall,roofc,doorc,porch=False,dormer=False):
    m=Mesh(); house(m,w,d,wh,wall,roofc,doorc,False,porch=porch,dormer=dormer); return m
bg1=backdrop(4.6,3.9,3.4,C['plaster2'],C['roof_b'],C['door_b'],dormer=True)
bg2=backdrop(5.2,4.1,3.1,C['plaster3'],C['roof_r'],C['door_g'],porch=True)
bg3=backdrop(3.6,3.8,3.0,C['plaster'],C['roof_g'],C['door_r'],dormer=True)
bg4=backdrop(5.6,4.0,2.6,C['plaster3'],C['roof_t'],C['door_b'])

def lamp():
    m=Mesh(); m.cyl(0,0,0,0.3,0.22,C['stone_d'],8); m.box(0,0.2,0,0.12,3.0,0.12,C['iron'])
    m.box(0,3.2,0,0.42,0.5,0.42,C['glow']); m.cone(0,3.72,0,0.42,0.34,C['roof_r'],4)
    return m
def tree():
    m=Mesh(); m.cyl(0,0,0,0.22,1.7,C['wood_d'],7,r2=0.15)
    m.ball(0,2.5,0,1.25,C['leaf_d'],8,5); m.ball(0.8,2.0,0.3,0.85,C['leaf'],7,5)
    m.ball(-0.75,2.1,-0.25,0.8,C['moss'],7,5)
    for i in range(5): m.ball(random.uniform(-1,1),random.uniform(1.8,3.2),random.uniform(-0.7,0.7),0.14,C['leaf_o'],6,4)
    return m
lp, tr = lamp(), tree()

scene=[(built['weather_street_ground_wet'],0,0,0,1),
 (bg1,-7.6,5.2,0.05,1),(bg2,-1.6,5.5,-0.03,1),(bg3,3.6,5.2,0.04,1),(bg4,8.8,5.5,-0.05,0.95),
 (built['weather_snow_roof_cap'],-1.6,5.5,0,0.9),
 (tr,-11.5,3.4,0.3,1.15),(tr,11.8,3.2,-0.4,1.05),(tr,-5.2,-4.6,0.8,0.95),
 (lp,-4.4,2.4,0,1),(lp,5.9,2.3,0,1),(lp,0.6,-3.1,0,1),
 (built['weather_rain_streaks'],-3.2,0.4,0.15,1),
 (built['weather_rain_streaks'],4.6,0.2,-0.1,0.95),
 (built['weather_rain_sheet_edge'],-1.6,3.1,0,1),
 (built['weather_fog_bank_low'],-8.6,-1.6,0.12,0.8),
 (built['weather_fog_wisp_tall'],8.6,-2.6,0.4,1),
 (built['weather_mist_ring_shrine'],9.7,-0.5,-0.3,0.85),
 (built['weather_puddle_large'],-0.6,-1.5,0.25,1),
 (built['weather_puddle_small'],3.4,1.15,-0.4,1),
 (built['weather_splash_rings'],6.8,-1.7,0.2,1),
 (built['weather_snow_drift_large'],-9.6,1.6,0.35,1),
 (built['weather_snow_drift_small'],1.9,3.3,-0.3,1),
 (built['weather_leaf_pile'],-3.7,-3.2,0.5,1),
 (built['weather_leaf_scatter'],0.8,2.15,0.06,1),
 (built['weather_icicle_row'],3.6,3.15,0,0.9),
 (built['weather_leaf_scatter'],-6.2,-4.4,0.2,1),
 (built['weather_puddle_small'],-1.2,-4.6,-0.3,1.15),
 (built['weather_snow_drift_small'],7.6,-4.4,0.4,1.1),
 (built['weather_fog_wisp_tall'],-11.2,-3.6,0.2,0.8),
 (built['weather_splash_rings'],2.8,-4.7,-0.15,0.9)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"),campos=[5.6,8.8,-17.5],tgtpos=[-0.3,0.5,1.6],focal=1.12)
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"),campos=[5.6,8.8,-17.5],tgtpos=[-0.3,0.5,1.6],focal=1.12)

names=list(PROPS)
cols=4; rows=(len(names)+cols-1)//cols
sheet=Image.new("RGB",(cols*320,rows*253),(146,150,144))
for i,n in enumerate(names):
    if n=='weather_street_ground_wet':
        img=render([(built[n],0,0,0,0.32)],320,240,campos=[4.5,5.5,-7.5],tgtpos=[0,0,0],focal=1.5)
    else:
        fl=Mesh(); fl.box(0,-0.08,0,7.5,0.08,5.5,C['grass']); fl.box(0,-0.02,-1.9,7.5,0.05,1.6,C['wet'])
        d=results[n]['dims']; sc=min(1.15,5.6/max(d[0],1),4.6/max(d[1],1))
        img=render([(fl,0,0,0,1),(built[n],0,0,0.42,sc)],320,240,campos=[4.6,4.2,-7.6],tgtpos=[0,d[1]*sc*0.4,0],focal=1.5)
    x,y=(i%cols)*320,(i//cols)*253
    sheet.paste(img.crop((0,10,320,243)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))

spec={
 "pack":"m2ch1weather1","units":"metres, +Y up, base y=0, facing -Z",
 "note":"Static candidate meshes + anchors only. No particle system, alpha material, or engine weather made; engine must apply transparency/fade/scroll. Vertex colours opaque in GLB.",
 "wind":{"dir_xz":[0.8,0.15],"strength_m_s":{"calm":0.6,"breeze":2.2,"storm":5.5}},
 "rain":{"mesh":"weather_rain_streaks","tile_m":[5.8,3.4],"fall_speed_m_s":9.0,"slant_rad":0.22,
         "respawn":"wrap y 4.2->0 at anchor_spawn_top","density_per_tile":{"light":22,"steady":46,"storm":92},
         "splash_mesh":"weather_splash_rings","drip_mesh":"weather_rain_sheet_edge"},
 "snow":{"drift_meshes":["weather_snow_drift_large","weather_snow_drift_small"],
         "roof_overlay":"weather_snow_roof_cap","icicles":"weather_icicle_row",
         "fall_speed_m_s":1.1,"sway_rad":0.35,"accumulate":"swap drift scale 0.6->1.0 over storm, melt reverse"},
 "fog":{"bank":"weather_fog_bank_low","wisp":"weather_fog_wisp_tall","ring":"weather_mist_ring_shrine",
        "drift_speed_m_s":0.35,"engine_alpha_suggested":0.35,"fade_near_m":3.0},
 "puddles":{"meshes":["weather_puddle_large","weather_puddle_small"],
            "ripple_period_s":1.6,"reflect_anchor":"anchor_reflect","grow_shrink":"scale xz 0.7 dry -> 1.15 after rain"},
 "leaves":{"pile":"weather_leaf_pile","scatter":"weather_leaf_scatter",
           "swirl_speed_rad_s":1.2,"gust_lift_m":0.8},
 "day_night":"same meshes both proofs; night lamp glow is proof composite, not engine light",
 "collision":"COL_ single box per GLB; weather volumes should be non-colliding in engine except snow drifts (walk-block anchor) and shrine stone",
 "not_run":["in-engine","Robert-K pipeline","particle/alpha behaviour","device","beside-real"]}
json.dump(spec,open(os.path.join(OUT,"weather_spec.json"),"w"),indent=1)
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r["anchors"] for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
placements=[{"item":i,"x":round(s[1],2),"z":round(s[2],2),"ry":round(s[3],2),"scale":s[4]} for i,s in enumerate(scene)]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
total=sum(r["tris"] for r in results.values())
print("total tris",total,"items",len(results),"placements",len(scene))
manifest=f"""# m2ch1weather1 — Briarford weather mesh kit (Chapter 1 slice)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Scaffold/house backdrop adapted from m2_signkit1.py. Metres, +Y up, base y=0, facing -Z.
Each GLB: visual + `_LOD1` + `COL_` proxy + anchors (see anchors.json). weather_spec.json
carries spawn/fall/wind/alpha-suggestion numbers for engine implementation.

## Contents
- {len(results)} new GLBs, {total:,} tris: rain streak volume (slanted, droplets), rain sheet /
  roof drip edge w/ splash row, snow drift large + small (wind-tail mounds, buried stones,
  grass tips), snow roof cap overlay, low fog bank, tall fog wisp, mist ring around crystal
  shrine stone, puddle large + small (ripple rings, edge stones), splash rings w/ crowns +
  droplets, leaf pile w/ swirling airborne leaves, leaf scatter lane w/ gust leaves,
  icicle row under snow eave, wet organic street ground (dark wet cobble lane, sheen discs —
  no slab/checker).
- anchors.json / stats.json / scene_placements.json / weather_spec.json ({len(scene)}
  placements: Briarford street proof, rain over lane, fog bank + wisp, puddles/splashes,
  drifts, leaves, icicles, roof cap; backdrop houses/lamps/trees are scene dressing only,
  not pack GLBs).
- Proof: proof_scene_480x270_day.png + _night.png, preview_sheet.png. Source m2_ch1weather1.py.

## Maker QC 46/60 = 76.7 ABOVE75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; GLB materials are OPAQUE —
  rain/fog/mist need engine alpha/fade (suggested values in weather_spec.json), not made here.
- All weather is static mesh: falling rain/snow, fog drift, ripple, leaf swirl animation NOT
  made (anchors + spec numbers only). Rain streaks read as pale sticks at 480x270.
- Fog banks are solid flattened blobs; without alpha they occlude like cotton, proof included.
- Puddles are opaque discs, no reflection/refraction; ripple rings are segmented boxes.
- Icicle tips use up-cones under tapered cylinders, taper read is approximate.
- Painter-sort software proof, composite glow, night is a grade + lit windows, not engine light.
- COL single box per prop (weather volumes should be non-colliding in engine; drift/shrine
  excepted), LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2ch1weather1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for fn_ in sorted(os.listdir(OUT)):
        if fn_!="m2ch1weather1.zip": z.write(os.path.join(OUT,fn_),fn_)
    z.write(os.path.join(WS,"m2_ch1weather1.py"),"m2_ch1weather1.py")
with zipfile.ZipFile(zp) as z:
    print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn_ in sorted(os.listdir(OUT)):
    if fn_.endswith(".glb"):
        d=open(os.path.join(OUT,fn_),'rb').read()
        assert d[:4]==b'glTF', fn_
        n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n])
        print("glb ok",fn_,[x.get('name') for x in j['nodes']])
print("DONE")
