#!/usr/bin/env python3
"""M2 smithy interior kit — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors.
Candidate only. Robert-K pipeline / in-engine NOT RUN; proof is local software raster."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2smithy1"); os.makedirs(OUT, exist_ok=True)
random.seed(11)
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

C.update(dict(plaster=(0.78,0.70,0.57),plaster_d=(0.66,0.58,0.46),fabric=(0.48,0.30,0.28),
 fabric_b=(0.32,0.40,0.48),fabric_g=(0.40,0.48,0.32),cream=(0.84,0.79,0.66),
 rug_r=(0.52,0.28,0.24),rug_b=(0.30,0.36,0.44),gold=(0.72,0.56,0.28),
 book1=(0.50,0.28,0.24),book2=(0.30,0.42,0.36),book3=(0.36,0.32,0.50),book4=(0.62,0.50,0.30),
 ceramic=(0.70,0.72,0.66),copper=(0.58,0.36,0.24),ember=(0.95,0.45,0.16),leaf=(0.36,0.48,0.24),steel=(0.58,0.60,0.62),steel_d=(0.36,0.37,0.40),coal=(0.13,0.12,0.12),hot=(1.0,0.55,0.18)))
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

PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco
def hammer(m,x,y,z,ry=0.0,s=1.0):
    m.box(x,y,z,0.05*s,0.42*s,0.05*s,C['wood_d'],ry=ry,rz=0.5)
    m.box(x+0.10*s,y+0.36*s,z,0.24*s,0.11*s,0.11*s,C['steel_d'],ry=ry)
def sword(m,x,y,z,rz=0.0,s=1.0):
    m.box(x,y,z,0.07*s,0.78*s,0.025*s,C['steel'],rz=rz)
    m.box(x,y+0.78*s,z,0.24*s,0.05*s,0.06*s,C['gold'],rz=rz)
    m.box(x,y+0.83*s,z,0.06*s,0.18*s,0.06*s,C['wood_d'],rz=rz)
    m.cyl(x,y+1.01*s,z,0.05*s,0.06*s,C['gold'],6)

@prop('sm_forge')
def forge(m,lod=False):
    m.box(0,0,0.3,2.4,0.18,1.5,C['stone_d'])
    for sx in (-0.92,0.92): m.box(sx,0,0,0.55,1.7,1.05,C['stone'])
    m.box(0,1.45,0,2.4,0.5,1.1,C['stone']); m.box(0,1.95,0.15,1.25,1.15,0.85,C['stone_d'])
    m.box(0,0.18,-0.05,1.3,1.27,0.85,C['coal'])
    m.box(0,0.32,-0.52,1.15,0.85,0.07,(0.10,0.07,0.06))
    for i in range(9): m.rock(-0.45+(i%3)*0.45,0.38,-0.55,0.20,C['ember'] if i%2 else C['hot'])
    m.cone(-0.25,0.55,-0.58,0.24,0.65,C['ember'],6); m.cone(0.22,0.55,-0.58,0.19,0.82,C['glow'],6)
    m.box(0,1.88,-0.18,2.55,0.12,1.25,C['wood_d'])
    if not lod:
        for k in range(8): m.box(-1.02+k*0.29,0.55+(k%2)*0.62,-0.56,0.25,0.24,0.06,C['stone_l'] if k%2 else C['stone_d'])
        # bellows right
        m.box(1.55,0.75,-0.25,0.85,0.18,0.55,C['fabric'],ry=-0.35,rz=0.18)
        m.box(1.55,0.95,-0.25,0.85,0.10,0.55,C['wood_l'],ry=-0.35,rz=0.30)
        m.box(1.15,0.62,-0.35,0.45,0.10,0.12,C['iron'],ry=-0.35)
        for sx in (1.3,1.85): m.box(sx,0,-0.25,0.09,0.8,0.09,C['wood_d'])
        m.box(-1.55,0,0.25,0.6,0.55,0.6,C['wood_d']) # coal box
        for i in range(5): m.rock(-1.7+(i%3)*0.22,0.55,0.12+(i//3)*0.25,0.16,C['coal'])
        hammer(m,-1.35,0.05,-0.75); m.box(1.25,0,-0.85,0.06,1.05,0.06,C['iron'],rz=-0.18) # poker
    return dict(anchors={'anchor_fire':[0,0.7,-0.5],'anchor_bellows':[1.55,0.95,-0.25]},dims=[3.9,3.15,1.7])

@prop('sm_anvil')
def anvil(m,lod=False):
    m.cyl(0,0,0,0.42,0.55,C['wood_d'],9,r2=0.38)
    for yy in (0.12,0.42): m.cyl(0,yy,0,0.44,0.06,C['iron'],9)
    m.box(0,0.55,0,0.62,0.14,0.42,C['steel_d']); m.box(0,0.69,0,0.34,0.22,0.34,C['steel_d'])
    m.box(-0.08,0.91,0,1.05,0.20,0.36,C['steel'])
    m.cone(0.72,0.91,0,0.17,0.48,C['steel'],7) # horn approx rotated below via extra box
    m.box(0.62,0.98,0,0.55,0.13,0.22,C['steel'],rz=-0.12)
    if not lod:
        m.box(-0.05,1.11,0,0.62,0.045,0.09,C['hot'],ry=0.25) # hot workpiece
        hammer(m,0.45,0.62,-0.45); hammer(m,-0.55,0.02,-0.5)
        for i in range(4): m.box(-0.55+i*0.16,0.02,0.52,0.12,0.06,0.30,C['steel_d'],ry=i*0.2)
    return dict(anchors={'anchor_anvil_top':[0,1.13,0]},dims=[1.7,1.3,1.15])

@prop('sm_quench')
def quench(m,lod=False):
    barrel(m,0,0,1.15)
    m.cyl(0,0.98,0,0.30,0.05,C['water'],9)
    if not lod:
        m.box(0.12,0.95,0,0.05,0.75,0.05,C['iron'],rz=0.45) # tongs
        m.box(0.30,1.55,0,0.30,0.06,0.08,C['steel_d'],rz=0.2)
        m.cone(-0.12,1.08,0.08,0.13,0.38,C['cream'],6); m.cone(0.16,1.15,-0.1,0.10,0.30,C['white'],6) # steam
        barrel(m,0.82,0.35,0.8); crate(m,-0.82,0,0.3,0.52,0.3)
    return dict(anchors={'anchor_water':[0,1.03,0]},dims=[2.1,1.85,1.1])

@prop('sm_workbench')
def bench(m,lod=False):
    m.box(0,0.82,0,2.2,0.12,0.85,C['wood_l'])
    for sx,sz in [(-1.0,-0.34),(1.0,-0.34),(-1.0,0.34),(1.0,0.34)]: m.box(sx,0,sz,0.13,0.82,0.13,C['wood_d'])
    m.box(0,0.25,0,2.0,0.08,0.7,C['wood']); m.box(0,0.55,-0.38,2.05,0.35,0.06,C['wood'])
    if not lod:
        hammer(m,-0.75,0.94,-0.15); hammer(m,-0.35,0.94,0.18)
        sword(m,0.55,0.96,-0.1,rz=1.45,s=0.85)
        for i in range(5): m.box(-0.75+i*0.34,0.30,0.05,0.26,0.10,0.16,C['steel_d'] if i%2 else C['copper'],ry=i*0.15)
        jars(m,0.72,0.94,0.22,2); candle(m,-1.0,0.94,0.25)
        m.box(0.05,0.94,-0.28,0.55,0.10,0.28,C['fabric']) # leather
        m.cyl(0.95,0.94,-0.25,0.13,0.20,C['iron'],7) # vice-ish
    return dict(anchors={'anchor_bench_top':[0,0.96,0],'anchor_candle':[-1.0,1.18,0.25]},dims=[2.3,1.45,0.95])

@prop('sm_tool_rack')
def toolrack(m,lod=False):
    m.box(0,0,0.14,1.9,2.35,0.07,C['wood_d']); m.box(0,2.28,-0.02,2.0,0.12,0.22,C['wood'])
    for i in range(4): hammer(m,-0.72+i*0.42,1.25,-0.12,s=0.95)
    if not lod:
        for i in range(3):
            m.box(-0.62+i*0.55,0.55,-0.12,0.05,0.72,0.05,C['iron'],rz=0.14)
            m.box(-0.52+i*0.55,0.55,-0.12,0.05,0.72,0.05,C['iron'],rz=-0.14) # tongs
        sword(m,0.78,0.45,-0.12,s=0.9)
        m.box(0,0.32,-0.18,1.75,0.08,0.34,C['wood_l']); jars(m,-0.7,0.40,-0.18,3)
    return dict(anchors={'anchor_tools':[0,1.5,-0.12]},dims=[2.0,2.45,0.5])

@prop('sm_weapon_rack')
def weapons(m,lod=False):
    m.box(0,0,0.18,2.0,0.14,0.5,C['wood_d']); m.box(0,1.05,0.18,2.0,0.10,0.12,C['wood'])
    for sx in (-0.92,0.92): m.box(sx,0,0.18,0.11,1.35,0.11,C['wood_d'])
    for i in range(4): sword(m,-0.72+i*0.36,0.14,-0.05,rz=0.06*(i-1.5))
    if not lod:
        m.cyl(0.82,0.45,-0.18,0.34,0.07,C['fabric'],9,rx=math.pi/2) # shield
        m.cyl(0.82,0.72,-0.25,0.13,0.07,C['gold'],8,rx=math.pi/2)
        m.box(-0.95,0.14,-0.18,0.05,1.55,0.05,C['wood_d'],rz=0.1); m.cone(-1.03,1.68,-0.18,0.07,0.28,C['steel'],5)
    return dict(anchors={'anchor_weapons':[0,1.0,0]},dims=[2.25,2.0,0.7])

@prop('sm_grindstone')
def grind(m,lod=False):
    for sx in (-0.48,0.48): m.box(sx,0,0,0.12,0.95,0.65,C['wood_d'])
    m.box(0,0.12,0,1.1,0.12,0.7,C['wood']); m.cyl(0,0.42,0,0.46,0.16,C['stone_l'],12,rx=math.pi/2)
    m.cyl(0,0.80,-0.12,0.10,0.28,C['iron'],7,rx=math.pi/2)
    if not lod:
        m.box(0.72,0.78,0,0.45,0.07,0.07,C['wood_d'],rz=-0.5); m.cyl(0.92,0.58,0,0.06,0.30,C['wood_l'],6)
        m.box(0,0.02,-0.52,0.85,0.28,0.35,C['wood_d']); m.box(0,0.30,-0.52,0.75,0.04,0.27,C['water'])
        sword(m,-0.75,0.05,-0.45,rz=0.35,s=0.8)
    return dict(anchors={'anchor_wheel':[0,0.88,0]},dims=[1.85,1.45,1.15])

@prop('sm_coal_ingots')
def coal(m,lod=False):
    m.cone(0,0,0,0.75,0.75,C['coal'],9)
    for i in range(10): m.rock(-0.45+(i%4)*0.3,0.18+(i//4)*0.2,-0.35+(i%2)*0.55,0.18,C['coal'])
    if not lod:
        m.box(0.85,0.05,-0.35,0.07,0.95,0.07,C['wood_d'],rz=-0.45); m.box(1.22,0.02,-0.35,0.32,0.06,0.36,C['steel_d'])
        for r in range(3):
            for i in range(3-r): m.box(-1.05+i*0.34,0.02+r*0.13,0.48,0.30,0.11,0.16,C['steel'] if r%2 else C['copper'],ry=0.08*r)
        m.cyl(0.95,0,0.55,0.28,0.48,C['sack'],7); m.cyl(-0.95,0,-0.55,0.26,0.44,C['sack'],7)
    return dict(anchors={},dims=[2.7,0.95,1.5])

@prop('sm_armor_stand')
def armor(m,lod=False):
    m.box(0,0,0,0.75,0.10,0.55,C['wood_d']); m.box(0,0.1,0,0.10,1.55,0.10,C['wood_d'])
    m.box(0,0.92,0,0.62,0.72,0.36,C['steel']); m.box(0,1.08,-0.20,0.46,0.42,0.05,C['steel_d'])
    m.cyl(0,1.68,0,0.24,0.34,C['steel'],8,r2=0.18); m.box(0,1.78,-0.24,0.30,0.08,0.04,C['iron'])
    m.cone(0,2.02,0,0.10,0.28,C['fabric'],6)
    if not lod:
        for sx in (-0.42,0.42): m.cyl(sx,1.42,0,0.20,0.22,C['steel_d'],7) # pauldrons
        m.box(0,0.72,0,0.58,0.18,0.38,C['fabric']); sword(m,0.62,0.08,-0.25,s=0.9)
        m.cyl(-0.62,0.35,-0.2,0.30,0.06,C['wood_l'],9,rx=math.pi/2)
    return dict(anchors={'anchor_helmet':[0,1.9,0]},dims=[1.55,2.35,0.7])

@prop('sm_barrels_crates')
def storage(m,lod=False):
    barrel(m,-0.55,0.1,1.0); barrel(m,0.15,-0.25,0.9); crate(m,0.78,0,0.25,0.6,0.25)
    if not lod:
        crate(m,-0.45,0.88,0.05,0.5,-0.2)
        for i in range(4): m.box(0.55+i*0.14,0.62,0.25,0.11,0.07,0.34,C['steel_d'],ry=i*0.12)
        m.cyl(-0.05,0,0.65,0.27,0.46,C['sack'],7); jars(m,0.3,0.82,-0.25,2)
    return dict(anchors={},dims=[2.15,1.45,1.5])

@prop('sm_lamp_stand')
def lamp(m,lod=False):
    m.cyl(0,0,0,0.27,0.08,C['iron'],8); m.box(0,0.08,0,0.08,1.5,0.08,C['iron'])
    m.box(0,1.55,0,0.36,0.44,0.36,C['iron']); m.box(0,1.62,0,0.26,0.31,0.26,C['glow']); m.cone(0,1.99,0,0.34,0.25,C['roof'],4)
    if not lod: hammer(m,0.38,0.02,0.3); crate(m,-0.55,0,0.3,0.45,-0.3)
    return dict(anchors={'anchor_lantern':[0,1.77,0]},dims=[1.35,2.3,0.85])

@prop('sm_chest')
def chest(m,lod=False):
    m.box(0,0,0,1.1,0.56,0.6,C['wood']); m.box(0,0.56,0,1.15,0.18,0.64,C['wood_l'])
    for sx in (-0.4,0.4): m.box(sx,0,0,0.1,0.76,0.66,C['iron'])
    m.box(0,0.43,-0.34,0.2,0.27,0.05,C['gold'])
    if not lod:
        for i in range(3): m.box(-0.3+i*0.3,0.74,0,0.24,0.08,0.15,C['gold'] if i==1 else C['steel'],ry=i*0.18)
        candle(m,0.68,0,-0.38)
    return dict(anchors={'anchor_lid':[0,0.76,0]},dims=[1.5,0.9,0.8])

def room():
    m=Mesh()
    # irregular stone floor, no checker: varied slabs offset
    for i in range(14):
        z=-3.25+i*0.5
        m.box(0,-0.1,z,9.0,0.1,0.48,C['wood_l'] if i%2 else (0.60,0.46,0.30))
        for j in range(4): m.box(-3.4+j*2.2+(i%2)*0.7,0.002,z,0.04,0.012,0.46,C['wood_d'])
    m.box(-0.7,0.0,1.9,4.6,0.04,2.6,C['stone_d'])  # stone forge apron
    m.box(0,0,3.45,9.0,3.5,0.22,C['plaster_d'])
    m.box(0,0,3.3,9.0,1.0,0.08,C['stone_d'])
    for x in (-4.2,-2.1,0,2.1,4.2): m.box(x,0,3.3,0.22,3.5,0.1,C['wood_d'])
    m.box(0,3.25,3.3,9.0,0.22,0.1,C['wood_d'])
    for wx in (-3.15,3.15):
        m.box(wx,1.9,3.28,1.1,1.15,0.08,C['wood_d']); m.box(wx,1.97,3.24,0.9,0.98,0.05,C['glow'])
        m.box(wx,1.97,3.2,0.07,0.98,0.04,C['wood_d']); m.box(wx,2.42,3.2,0.9,0.07,0.04,C['wood_d'])
    m.box(-4.55,0,0,0.22,3.5,7.0,C['plaster_d'])
    for z in (-2.6,-0.6,1.4,3.2): m.box(-4.4,0,z,0.1,3.5,0.22,C['wood_d'])
    for x in (-2.6,2.6): m.box(x,3.42,1.4,0.2,0.18,4.0,C['wood_d'])
    for x,z in [(-2.6,-0.2),(2.6,0.8)]:
        m.box(x,2.78,z,0.04,0.6,0.04,C['iron']); m.box(x,2.42,z,0.32,0.38,0.32,C['glow']); m.cone(x,2.8,z,0.32,0.2,C['roof'],4)
    return m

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
    gltf={"asset":{"version":"2.0","generator":"m2_smithy1.py Python low-poly vertex-colour"},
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
def render(items,W=480,H=270,night=False,path=None):
    # items: (mesh, x,z,ry,scale)
    tris=[]
    cam=np.array([6.6,6.6,-9.8]); tgt=np.array([-0.1,0.35,0.9])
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
            px=(0.5+sx*1.55)*W; py=(0.5-sy*1.55*W/H)*H
            # project verts
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*1.55)*W,(0.5-(r@up)/d*1.55*W/H)*H))
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.58,0.82+0.42*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.58,0.62,0.85])+np.array([0.03,0.03,0.06])
            tris.append((depth,pts,tuple(int(min(1,x)*255) for x in col)))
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
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True); built[name]=m
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors']); print(name,tris,lod_tris)
placements=[('sm_forge',-0.85,2.65,0,1.0),('sm_anvil',-2.15,-0.35,0.25,1.05),('sm_quench',0.75,0.45,-0.2,0.95),('sm_workbench',2.95,2.8,0,0.92),('sm_tool_rack',1.35,3.05,0,0.88),('sm_weapon_rack',3.65,0.55,-0.5,0.95),('sm_grindstone',-3.6,-0.75,0.45,0.95),('sm_coal_ingots',-3.45,2.3,0.2,0.88),('sm_armor_stand',2.05,-0.85,-0.25,0.92),('sm_barrels_crates',-3.85,-2.55,0.4,0.92),('sm_lamp_stand',-0.35,-2.2,0,0.9),('sm_chest',3.45,-2.6,0.25,0.95),('sm_workbench',-2.75,-1.95,0.3,0.82)]
scene=[(room(),0,0,0,1)]+[(built[n],x,z,ry,sc) for n,x,z,ry,sc in placements]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1280,720),(146,152,146)); names=list(PROPS)
for i,n in enumerate(names):
    fl=Mesh(); fl.box(0,-0.08,0,3.6,0.08,2.8,C['stone']); fl.box(0,0,1.32,3.6,2.9,0.15,C['plaster_d'])
    img=render([(fl,0,0,0,1),(built[n],0,0,0.4,1.15)],320,240)
    x,y=(i%4)*320,(i//4)*180; sheet.paste(img.crop((0,30,320,210)),(x,y)); ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r["anchors"] for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([{"item":n,"x":x,"z":z,"ry":ry,"scale":sc} for n,x,z,ry,sc in placements],open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
print("total tris",sum(r["tris"] for r in results.values()),"items",len(results))
