#!/usr/bin/env python3
"""M2 Briarford well plaza kit — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors.
Candidate only. Robert-K pipeline / in-engine NOT RUN; proof is local software raster."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2wellplaza1"); os.makedirs(OUT, exist_ok=True)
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

@prop('briar_house_cottage')
def h_cottage(m,lod=False):
    top=house(m,4.2,3.6,2.3,C['plaster'],C['roof_r'],C['door_g'],lod,porch=True)
    return dict(anchors={'anchor_door':[-1.0,1.4,-2.2],'anchor_chimney_smoke':[1.26,top+1.3,0.3]},dims=[5.0,top+1.6,5.6])
@prop('briar_house_tall')
def h_tall(m,lod=False):
    top=house(m,4.6,3.9,3.6,C['plaster2'],C['roof_b'],C['door_b'],lod,dormer=True)
    return dict(anchors={'anchor_door':[-1.1,1.4,-2.35],'anchor_chimney_smoke':[1.38,top+1.3,0.3]},dims=[5.4,top+1.6,4.8])
@prop('briar_house_wide')
def h_wide(m,lod=False):
    top=house(m,5.8,4.0,2.7,C['plaster3'],C['roof_t'],C['door_r'],lod,lean=True)
    return dict(anchors={'anchor_door':[-1.4,1.4,-2.4],'anchor_chimney_smoke':[1.74,top+1.3,0.3]},dims=[7.6,top+1.6,4.9])
@prop('briar_house_narrow')
def h_narrow(m,lod=False):
    top=house(m,3.3,3.8,3.1,C['plaster'],C['roof_g'],C['door_r'],lod,dormer=True)
    return dict(anchors={'anchor_door':[-0.8,1.4,-2.3],'anchor_chimney_smoke':[0.99,top+1.3,0.3]},dims=[4.1,top+1.6,4.7])
@prop('briar_shopfront')
def shop(m,lod=False):
    top=house(m,5.2,4.1,3.3,C['plaster3'],C['roof_r'],C['door_b'],lod)
    # shop window + striped awning + hanging sign
    m.box(1.15,0.85,-2.12,2.2,1.5,0.1,C['wood_d'])
    m.box(1.15,0.95,-2.18,2.0,1.3,0.06,C['glow'])
    for i in range(4): m.box(0.4+i*0.5,0.95,-2.22,0.06,1.3,0.04,C['wood_d'])
    if not lod:
        for i in range(6):
            m.box(0.05+i*0.44,2.42,-2.55,0.44,0.07,1.05,C['fabric'] if i%2 else C['cream'])
        m.box(-2.35,2.5,-2.5,0.08,0.7,0.08,C['iron'])
        m.box(-2.35,1.95,-2.5,0.75,0.6,0.07,C['wood_l'])
        m.ball(-2.35,2.28,-2.56,0.16,C['gold'],7,4)
        crate(m,2.25,0,-2.75,0.6,0.2); crate(m,2.25,0.6,-2.75,0.5,-0.15); barrel(m,-2.1,-2.8,0.95)
        for i in range(3): m.ball(0.55+i*0.55,0.78,-2.5,0.2,[C['flower_r'],C['hay'],C['leaf']][i],7,4)
    return dict(anchors={'anchor_door':[-1.25,1.4,-2.45],'anchor_sign':[-2.35,2.3,-2.5],
                         'anchor_chimney_smoke':[1.56,top+1.3,0.3]},dims=[6.0,top+1.6,5.9])

@prop('briar_street_ground')
def ground(m,lod=False):
    # organic street: jittered grass facets + curving cobble lane + dirt edges, no slab/checker
    greens=[C['grass'],C['moss'],(0.5,0.5,0.16),(0.4,0.44,0.14)]
    for r in range(10):
        for ci in range(14):
            x=-13+ci*2.0+random.uniform(-0.25,0.25); z=-6.5+r*1.45+random.uniform(-0.2,0.2)
            m.box(x,-0.12,z,2.15,0.12,1.6,greens[(r+ci)%4],ry=random.uniform(-0.05,0.05))
    # cobble lane curving through z~0
    stones=[C['stone'],C['stone_l'],C['stone_d'],(0.58,0.55,0.48)]
    for i in range(46):
        x=-13.5+i*0.6; cz=0.9*math.sin(x*0.16)
        for k in range(5):
            if lod and k%2: continue
            m.cyl(x+random.uniform(-0.12,0.12),0.0,cz-1.15+k*0.58+random.uniform(-0.1,0.1),
                  random.uniform(0.24,0.34),0.09,stones[(i+k)%4],7)
    for i in range(30):  # dirt verge patches
        x=-13+i*0.92; cz=0.9*math.sin(x*0.16)
        m.cyl(x,0.0,cz+(1.75 if i%2 else -1.75),random.uniform(0.35,0.55),0.05,C['dirt'],7)
    if not lod:
        for i in range(90):  # grass tufts + flowers off-lane
            x=random.uniform(-13,13); z=random.uniform(-6.2,6.2)
            if abs(z-0.9*math.sin(x*0.16))<1.7: continue
            m.cone(x,0,z,0.16,0.34,C['leaf'] if i%3 else C['moss'],5)
            if i%5==0: m.ball(x,0.36,z,0.09,[C['flower_r'],C['flower_y'],C['cream']][i%3],6,4)
    return dict(anchors={},dims=[28,0.35,14.5])

@prop('briar_fence_run')
def fence(m,lod=False):
    for i in range(7):
        x=-2.7+i*0.9
        m.box(x,0,0,0.13,1.05,0.13,C['wood_d'],rz=random.uniform(-0.03,0.03))
        m.cone(x,1.05,0,0.11,0.16,C['wood_d'],4)
    for yy in (0.42,0.82): m.box(0,yy,0.05,5.9,0.11,0.06,C['wood'])
    if not lod:
        for i in range(5):
            m.ball(-2.3+i*1.15,0.32,-0.22,0.3,C['leaf_d'] if i%2 else C['leaf'],7,4,sy=0.75)
            if i%2==0: m.ball(-2.3+i*1.15,0.55,-0.3,0.1,C['flower_r'],6,4)
    return dict(anchors={},dims=[6.0,1.3,0.8])

@prop('briar_lamp')
def lamp(m,lod=False):
    m.cyl(0,0,0,0.3,0.22,C['stone_d'],8); m.box(0,0.2,0,0.11,2.5,0.11,C['iron'])
    m.ball(0,1.5,0,0.13,C['iron'],7,4)
    m.box(0,2.7,0,0.42,0.52,0.42,C['glow'])
    for sx,sz in [(-0.21,-0.21),(0.21,-0.21),(-0.21,0.21),(0.21,0.21)]:
        m.box(sx,2.66,sz,0.06,0.6,0.06,C['iron'])
    m.cone(0,3.24,0,0.42,0.34,C['roof_r'],4); m.ball(0,3.66,0,0.08,C['gold'],6,4)
    if not lod:
        m.box(0.34,2.35,0,0.05,0.4,0.05,C['iron'])
        m.box(0.34,1.95,0,0.4,0.34,0.05,C['wood_l'])  # hanging plaque
    return dict(anchors={'anchor_lantern':[0,2.96,0]},dims=[0.95,3.8,0.7])

@prop('briar_market_stall')
def stall(m,lod=False):
    m.box(0,0.72,0,2.6,0.12,1.25,C['wood_l'])
    for sx,sz in [(-1.2,-0.5),(1.2,-0.5),(-1.2,0.5),(1.2,0.5)]:
        m.box(sx,0,sz,0.12,2.35,0.12,C['wood_d'])
    for i in range(7):  # striped pitched canopy
        col=C['fabric'] if i%2 else C['cream']
        m.box(-1.35+i*0.45,2.62,-0.42,0.45,0.07,1.05,col)
        m.box(-1.35+i*0.45,2.62,0.42,0.45,0.07,1.05,col)
    m.box(0,2.78,0,3.0,0.1,0.24,C['wood_d'])
    if not lod:
        for i in range(5):
            m.ball(-1.0+i*0.5,0.98,-0.25,0.24,[C['flower_r'],C['hay'],C['leaf'],C['gold'],C['fabric_b']][i],7,4,sy=0.7)
            crate(m,-1.0+i*0.5,0.84,0.32,0.42,0.1*i)
        barrel(m,1.65,-0.5,0.9); crate(m,-1.7,0,-0.4,0.62,0.25); crate(m,-1.7,0.62,-0.4,0.5,-0.2)
        m.box(0,0.12,0,2.4,0.6,1.05,C['wood'])  # under-counter body
    return dict(anchors={'anchor_counter':[0,0.9,0]},dims=[3.9,3.0,1.9])

@prop('briar_crates_barrels')
def crates(m,lod=False):
    crate(m,-0.55,0,0,0.72,0.12); crate(m,0.28,0,0.18,0.62,-0.2); crate(m,-0.35,0.72,0.05,0.55,0.4)
    barrel(m,0.95,-0.25,1.0); barrel(m,1.55,0.3,0.88)
    if not lod:
        m.ball(-0.35,1.42,0.05,0.3,C['sack'],8,5,sy=0.8)
        m.cyl(0.95,0.88,-0.25,0.2,0.06,C['wood_l'],8)
        for i in range(3): m.ball(0.8+i*0.16,0.98,-0.25,0.09,C['flower_r'],6,4)
    return dict(anchors={},dims=[3.0,1.85,1.5])

@prop('briar_signpost')
def sign(m,lod=False):
    m.cyl(0,0,0,0.34,0.2,C['stone_d'],8); m.box(0,0.15,0,0.14,2.5,0.14,C['wood_d'])
    m.cone(0,2.65,0,0.24,0.34,C['roof_r'],4); m.ball(0,3.05,0,0.08,C['gold'],6,4)
    boards=[(2.25,0.55,0.5,C['wood_l']), (1.85,-0.5,-0.45,C['wood']), (1.45,0.42,0.9,C['wood_l'])]
    for yy,dx,ry,col in boards:
        m.box(dx,yy,0,1.25,0.3,0.06,col,ry=ry)
        m.cone(dx+(0.72 if dx>0 else -0.72),yy+0.02,0,0.17,0.3,col,4)
    if not lod:
        m.box(0.32,2.06,0,0.05,0.32,0.05,C['iron']); m.box(0.32,1.72,0,0.3,0.3,0.3,C['glow'])
        m.ball(-0.5,0.3,0.35,0.34,C['leaf'],7,4,sy=0.7); m.rock(0.55,0,0.4,0.32,C['stone'])
    return dict(anchors={'anchor_lantern':[0.32,1.87,0]},dims=[2.3,3.2,1.1])

@prop('briar_tree')
def tree(m,lod=False):
    m.cyl(0,0,0,0.24,1.9,C['wood_d'],7,r2=0.15)
    m.box(-0.45,1.55,0,0.11,1.0,0.11,C['wood_d'],rz=0.6); m.box(0.45,1.7,0.1,0.11,1.05,0.11,C['wood_d'],rz=-0.55)
    blobs=[(0,3.1,0,1.25,C['leaf']),( -0.95,2.55,0.25,0.85,C['leaf_d']),(0.95,2.7,-0.2,0.9,C['leaf']),
           (0.25,3.85,-0.3,0.8,C['moss']),(-0.5,3.6,0.5,0.7,C['leaf'])]
    for x,y,z,r,col in (blobs if not lod else blobs[:3]):
        m.ball(x,y,z,r,col,8,5,sy=0.88)
    if not lod:
        for i in range(7):
            a=i*0.9; m.ball(1.05*math.cos(a),2.9+0.35*math.sin(i*2.1),1.05*math.sin(a),0.1,C['flower_r'],6,4)
        m.rock(0.75,0,0.55,0.3,C['stone']); m.cone(-0.7,0,0.5,0.18,0.4,C['leaf_d'],5)
    return dict(anchors={'anchor_canopy':[0,3.4,0]},dims=[3.6,4.8,3.2])

@prop('briar_well')
def well(m,lod=False):
    m.cyl(0,0,0,0.85,0.85,C['stone'],9,r2=0.78)
    m.cyl(0,0.72,0,0.66,0.08,C['water'],9)
    for sx in (-0.8,0.8): m.box(sx,0.7,0,0.13,1.65,0.13,C['wood_d'])
    m.box(0,2.05,0,1.85,0.11,0.11,C['wood'])
    m.prism(0,2.32,0,2.15,0.62,1.7,C['roof_r'])
    if not lod:
        for r in range(3): m.box(0,2.36+r*0.19,-0.78+r*0.27,2.2,0.07,0.34,tuple(min(1,v*(0.9+0.05*r)) for v in C['roof_r']))
        m.cyl(0,1.55,0,0.05,0.55,C['rope'],6)
        m.cyl(0,1.18,0,0.2,0.34,C['wood'],7,r2=0.16)
        barrel(m,1.25,0.45,0.8); m.ball(-1.2,0.3,0.5,0.36,C['leaf'],7,4,sy=0.7)
    return dict(anchors={'anchor_bucket':[0,1.35,0],'anchor_water':[0,0.8,0]},dims=[2.9,3.1,2.1])

@prop('briar_cart')
def cart(m,lod=False):
    m.box(0,0.78,0,2.3,0.14,1.25,C['wood_l'])
    for sz in (-0.6,0.6): m.box(0,0.85,sz,2.3,0.5,0.08,C['wood'])
    for sx in (-1.1,1.1): m.box(sx,0.85,0,0.08,0.5,1.25,C['wood'])
    for sz in (-0.72,0.72):
        m.cyl(0,0.12,sz,0.52,0.1,C['wood_d'],10,rx=math.pi/2)
        m.cyl(0,0.45,sz,0.14,0.14,C['iron'],8,rx=math.pi/2)
    m.box(1.65,0.45,-0.35,1.3,0.09,0.09,C['wood_d'],rz=-0.32)
    m.box(1.65,0.45,0.35,1.3,0.09,0.09,C['wood_d'],rz=-0.32)
    if not lod:
        m.ball(-0.55,1.35,0,0.55,C['hay'],8,5,sy=0.65); m.ball(0.45,1.3,0.1,0.45,C['sack'],8,5,sy=0.75)
        crate(m,0.75,0.85,-0.3,0.5,0.3); barrel(m,-1.55,0.55,0.85)
    return dict(anchors={'anchor_cart_bed':[0,1.0,0]},dims=[4.1,2.0,1.9])


@prop('plaza_ground')
def plaza_ground(m,lod=False):
    greens=[C['grass'],C['moss'],(0.5,0.5,0.16),(0.4,0.44,0.14)]
    for r in range(10):
        for ci in range(14):
            x=-13+ci*2.0+random.uniform(-0.25,0.25); z=-6.5+r*1.45+random.uniform(-0.2,0.2)
            m.box(x,-0.12,z,2.15,0.12,1.6,greens[(r+ci)%4],ry=random.uniform(-0.05,0.05))
    stones=[C['stone'],C['stone_l'],C['stone_d'],(0.58,0.55,0.48)]
    # organic oval cobble plaza around well, jittered rings, dirt rim - no slab/checker
    for ring in range(7):
        rr=1.55+ring*0.62; n=int(14+ring*7)
        for k in range(n):
            if lod and k%2: continue
            a=2*math.pi*k/n+ring*0.19
            x=rr*1.28*math.cos(a)+random.uniform(-0.09,0.09); z=rr*0.82*math.sin(a)+0.4+random.uniform(-0.09,0.09)
            m.cyl(x,0.0,z,random.uniform(0.26,0.38),0.09,stones[(ring+k)%4],7)
    for k in range(34):  # dirt rim + lane stubs N/S
        a=2*math.pi*k/34; m.cyl(6.15*math.cos(a),0,4.25*math.sin(a)+0.4,random.uniform(0.35,0.55),0.05,C['dirt'],7)
    for i in range(18):
        m.cyl(random.uniform(-0.7,0.7),0,-4.6-i*0.28,random.uniform(0.28,0.4),0.08,stones[i%4],7)
        m.cyl(-7.2-i*0.32,0,0.4+random.uniform(-0.7,0.7),random.uniform(0.28,0.4),0.08,stones[(i+1)%4],7)
        m.cyl(7.2+i*0.32,0,0.4+random.uniform(-0.7,0.7),random.uniform(0.28,0.4),0.08,stones[(i+2)%4],7)
    if not lod:
        for i in range(100):
            x=random.uniform(-13,13); z=random.uniform(-6.2,6.8)
            if ((x/6.4)**2+((z-0.4)/4.5)**2)<1.05: continue
            m.cone(x,0,z,0.16,0.34,C['leaf'] if i%3 else C['moss'],5)
            if i%5==0: m.ball(x,0.36,z,0.09,[C['flower_r'],C['flower_y'],C['cream']][i%3],6,4)
    return dict(anchors={'anchor_plaza_centre':[0,0,0.4]},dims=[28,0.35,15])

@prop('plaza_bench')
def plaza_bench(m,lod=False):
    for sz in (-0.24,0,0.24): m.box(0,0.46,sz,2.0,0.09,0.2,C['wood_l'])
    for yy in (0.78,1.02): m.box(0,yy,0.34,2.0,0.16,0.07,C['wood'])
    for sx in (-0.85,0.85):
        m.box(sx,0,-0.24,0.11,0.46,0.11,C['iron']); m.box(sx,0,0.3,0.11,1.12,0.11,C['iron'],rz=0)
        m.box(sx,0.62,0.02,0.09,0.07,0.62,C['wood_d'])
    if not lod:
        m.ball(-0.6,0.68,-0.05,0.2,C['fabric_b'],7,4,sy=0.55)  # cushion
        m.box(0.45,0.56,-0.05,0.4,0.07,0.3,C['book1'],ry=0.3)  # left book
        m.cyl(1.25,0,0.2,0.22,0.42,C['ceramic'],8,r2=0.17); m.ball(1.25,0.55,0.2,0.26,C['leaf'],7,4,sy=0.8)
    return dict(anchors={'anchor_seat':[0,0.55,0]},dims=[2.9,1.25,1.0])

@prop('plaza_notice_board')
def notice(m,lod=False):
    for sx in (-0.95,0.95): m.box(sx,0,0,0.15,2.5,0.15,C['wood_d'])
    m.box(0,1.05,0,2.35,1.55,0.1,C['wood'])
    m.box(0,1.18,-0.07,2.12,1.3,0.05,C['wood_l'])
    m.prism(0,2.62,0,2.85,0.55,1.05,C['roof_r'])
    if not lod:
        for r in range(3): m.box(0,2.66+r*0.16,-0.48+r*0.2,2.9,0.06,0.3,tuple(min(1,v*(0.9+0.05*r)) for v in C['roof_r']))
        cols=[C['cream'],C['cream'],C['hay'],C['cream'],C['fabric_b'],C['cream']]
        for i in range(6):
            x=-0.72+(i%3)*0.72; y=1.32+(i//3)*0.62
            m.box(x,y,-0.12,0.56,0.5,0.03,cols[i],rz=random.uniform(-0.05,0.05))
            for ln in range(3): m.box(x,y+0.32-ln*0.13,-0.145,0.4,0.035,0.02,C['wood_d'])
            m.ball(x, y+0.52,-0.15,0.035,C['gold'],6,4)
        m.box(-1.28,2.15,-0.25,0.3,0.36,0.3,C['glow']); m.cone(-1.28,2.51,-0.25,0.28,0.22,C['iron'],4)
        crate(m,1.45,0,-0.35,0.55,0.25); m.ball(-1.45,0.28,0.3,0.36,C['leaf'],7,4,sy=0.7)
    return dict(anchors={'anchor_board':[0,1.8,-0.15],'anchor_lantern':[-1.28,2.33,-0.25]},dims=[3.5,3.3,1.3])

@prop('plaza_planter')
def planter(m,lod=False):
    m.cyl(0,0,0,0.62,0.55,C['stone'],9,r2=0.5); m.cyl(0,0.5,0,0.55,0.1,C['dirt'],9)
    m.ball(0,0.88,0,0.52,C['leaf'],8,5,sy=0.75)
    if not lod:
        for i in range(9):
            a=i*0.7; m.ball(0.45*math.cos(a),0.95+0.18*math.sin(i*1.7),0.45*math.sin(a),0.1,[C['flower_r'],C['flower_y'],C['cream']][i%3],6,4)
        for i in range(5): m.rock(0.75*math.cos(i*1.26),0,0.75*math.sin(i*1.26),0.18,C['stone_l'])
    return dict(anchors={},dims=[1.8,1.5,1.8])

@prop('plaza_bunting')
def bunting(m,lod=False):
    for sx in (-2.6,2.6): m.box(sx,0,0,0.12,3.1,0.12,C['wood_d']); m.ball(sx,3.22,0,0.09,C['gold'],6,4)
    cols=[C['fabric'],C['cream'],C['fabric_b'],C['hay'],C['leaf']]
    n=11 if not lod else 6
    for i in range(n):
        t=i/(n-1); x=-2.6+5.2*t; y=3.0-0.55*math.sin(math.pi*t)
        m.box(x,y,0,0.34,0.42,0.04,cols[i%5],rz=0.25*(t-0.5))
    return dict(anchors={'anchor_bunting_mid':[0,2.45,0]},dims=[5.6,3.4,0.5])

@prop('plaza_buckets')
def buckets(m,lod=False):
    for i,(x,z) in enumerate([(-0.5,0),(0.15,0.25),(0.7,-0.1)]):
        m.cyl(x,0,z,0.24,0.42,C['wood'] if i%2 else C['copper'],8,r2=0.19)
        m.cyl(x,0.36,z,0.2,0.05,C['water'],8)
    if not lod:
        m.cyl(-0.5,0.45,0,0.03,0.4,C['iron'],6,rz=0.7); barrel(m,1.35,0.3,0.82)
        m.box(-1.05,0,0.3,0.7,0.12,0.45,C['wood_l'],ry=0.4)
    return dict(anchors={},dims=[2.6,1.0,1.2])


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
    gltf={"asset":{"version":"2.0","generator":"m2_wellplaza1.py Python low-poly vertex-colour"},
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




results={}; built={}
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True)
    built[name]=m
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors'],source='new')
    print(name,tris,lod_tris,info['dims'])
# reuse verbatim (sha256-verified copies) from earlier M2 packs, labelled
import shutil,hashlib
REUSE=[('m2housekit2','env_bush_a.glb'),('m2housekit2','env_flower_rose_b.glb'),
       ('m2housekit2','town_hedge.glb'),('m2housekit2','town_garden_plot.glb'),
       ('m2briarford1','briar_bench.glb'),('m2briarford1','briar_woodpile.glb')]
reuse_info=[]
for src,fn_ in REUSE:
    sp=os.path.join(WS,src,fn_); dp=os.path.join(OUT,fn_)
    if os.path.exists(sp):
        shutil.copyfile(sp,dp)
        h=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
        reuse_info.append(dict(file=fn_,from_pack=src,sha256_match=(h(sp)==h(dp))))
        print('reuse',fn_,'from',src,'sha_match',h(sp)==h(dp))
# dense calm Briarford well plaza: well centre, benches/lamps/notice/stalls, houses backdrop
scene=[(built['plaza_ground'],0,0,0,1),
 (built['briar_well'],0,0.4,0.15,1.45),
 (built['plaza_bench'],-2.9,-1.7,0.5,1),
 (built['plaza_bench'],2.9,-1.7,-0.5,1),
 (built['plaza_bench'],-3.3,2.6,2.7,1),
 (built['plaza_bench'],3.3,2.6,-2.7,1),
 (built['briar_lamp'],-4.6,-2.6,0,1),
 (built['briar_lamp'],4.6,-2.6,0,1),
 (built['briar_lamp'],-5.2,3.4,0,1),
 (built['briar_lamp'],5.2,3.4,0,1),
 (built['plaza_notice_board'],-5.9,0.6,0.9,1),
 (built['briar_signpost'],6.0,0.7,-0.7,1),
 (built['briar_market_stall'],-7.8,-4.0,0.45,0.95),
 (built['briar_market_stall'],7.8,-4.0,-0.45,0.95),
 (built['briar_shopfront'],-4.4,6.2,0.04,0.95),
 (built['briar_house_tall'],1.2,6.5,-0.03,0.95),
 (built['briar_house_cottage'],6.6,6.1,0.06,0.95),
 (built['briar_house_narrow'],-9.6,5.6,0.35,0.9),
 (built['briar_house_wide'],11.0,5.8,-0.3,0.85),
 (built['briar_house_cottage'],-10.8,-4.6,2.6,0.8),
 (built['briar_house_narrow'],10.8,-4.6,-2.6,0.8),
 (built['plaza_planter'],-1.9,-2.9,0.2,1),
 (built['plaza_planter'],1.9,-2.9,-0.2,1),
 (built['plaza_planter'],-4.9,1.9,0,0.9),
 (built['plaza_planter'],4.9,1.9,0,0.9),
 (built['plaza_bunting'],0,-4.8,0,0.9),
 (built['plaza_buckets'],1.75,1.15,0.4,1),
 (built['briar_crates_barrels'],-7.9,-1.9,0.5,1),
 (built['briar_crates_barrels'],7.9,-1.9,-0.5,1),
 (built['briar_cart'],-8.6,2.9,0.9,0.95),
 (built['briar_fence_run'],-8.2,4.3,0.15,0.9),
 (built['briar_fence_run'],8.2,4.3,-0.15,0.9),
 (built['briar_tree'],-12.4,1.2,0.3,1.1),
 (built['briar_tree'],12.4,1.2,-0.2,1.1),
 (built['briar_tree'],-2.2,7.4,0.8,0.85)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"),campos=[5.2,11.5,-18.0],tgtpos=[-0.3,0.1,1.3],focal=1.12)
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"),campos=[5.2,11.5,-18.0],tgtpos=[-0.3,0.1,1.3],focal=1.12)
sheet=Image.new("RGB",(1280,1265),(146,150,144))
names=list(PROPS)
for i,n in enumerate(names):
    if n in ('briar_street_ground','plaza_ground'):
        img=render([(built[n],0,0,0,0.32)],320,240,campos=[4.5,5.5,-7.5],tgtpos=[0,0,0],focal=1.5)
    else:
        fl=Mesh(); fl.box(0,-0.08,0,7.5,0.08,5.5,C['grass']); fl.box(0,-0.02,-1.9,7.5,0.05,1.6,C['stone_l'])
        d=results[n]['dims']; sc=min(1.15,5.6/max(d[0],1),4.6/max(d[1],1))
        img=render([(fl,0,0,0,1),(built[n],0,0,0.42,sc)],320,240,campos=[4.6,4.2,-7.6],tgtpos=[0,d[1]*sc*0.4,0],focal=1.5)
    x,y=(i%4)*320,(i//4)*253
    sheet.paste(img.crop((0,10,320,243)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r["anchors"] for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
placements=[{"item":i,"x":round(s[1],2),"z":round(s[2],2),"ry":round(s[3],2),"scale":s[4]} for i,s in enumerate(scene)]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
total=sum(r["tris"] for r in results.values())
print("total tris",total,"new items",len(results),"reuse",len(reuse_info),"placements",len(scene))
manifest=f"""# m2wellplaza1 — Briarford well plaza (Chapter 1 slice kit)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Metres, +Y up, base y=0, facing -Z. Each new GLB: visual + `_LOD1` + `COL_` proxy + anchors.

## Contents
- {len(results)} new GLBs, {total:,} tris. Plaza core: hero well (stone ring, water, shingle
  roof, rope+bucket), organic oval cobble plaza ground (jittered cobble rings, dirt rim, lane
  stubs, grass tufts/flowers — no slab/checker), benches, lamps, notice board (pinned notes,
  lantern), market stalls, planters, bunting, buckets, signpost, crates/barrels, cart, fences, trees.
- Houses backdrop: 4 house variants (cottage/tall/wide/narrow) + shopfront — shingle-row roofs,
  timber framing, stone bases, lit windows w/ shutters+flower boxes, chimneys, dormers, porch,
  lean-to, striped shop awning+sign. Street ground variant also included.
- {len(reuse_info)} reused GLBs verbatim (sha256 match verified): """ + ", ".join(f"{r['file']} (from {r['from_pack']})" for r in reuse_info) + f""".
- anchors.json / stats.json / scene_placements.json ({len(scene)} placements, dense calm plaza,
  well centre ringed by benches/planters/lamps, notice+signpost, stalls flanking, houses behind).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene), preview_sheet.png. Source m2_wellplaza1.py.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; shingles/timber/cobbles stepped forms.
- Cobble plaza reads grey/noisy at 480x270 and grass facets checker-leaning in foreground.
- Painter-sort software proof, composite shadows/glow, night is a grade + lit windows/lamps, not engine light.
- COL single box per prop, LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Notice text is drawn lines, bunting static stiff pennants, water flat disc; no animation.
- Reused GLB fails carry over; reused items not in proof scene.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
# zip pack
zp=os.path.join(OUT,"m2wellplaza1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for fn_ in sorted(os.listdir(OUT)):
        if fn_!="m2wellplaza1.zip": z.write(os.path.join(OUT,fn_),fn_)
with zipfile.ZipFile(zp) as z:
    print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
# re-parse GLBs
import struct as _s
for fn_ in sorted(os.listdir(OUT)):
    if fn_.endswith(".glb"):
        d=open(os.path.join(OUT,fn_),'rb').read()
        assert d[:4]==b'glTF', fn_
        n=_s.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n])
        print("glb ok",fn_,[x.get('name') for x in j['nodes']][:3])
print("DONE")
