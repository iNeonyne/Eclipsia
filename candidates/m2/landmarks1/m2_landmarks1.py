#!/usr/bin/env python3
"""M2 landmarks — Robert-K 3D pixel, muted Cainos, vertex colours.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw

WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2landmarks1"); os.makedirs(OUT, exist_ok=True)
random.seed(7)

# muted Cainos palette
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

def barrel(m,x,z,s=1.0):
    m.cyl(x,0,z,0.30*s,0.85*s,C['wood'],9,r2=0.26*s)
    for yy in (0.12,0.45,0.74): m.cyl(x,yy*s,z,0.315*s,0.06*s,C['iron'],9)
    m.cyl(x,0.85*s,z,0.24*s,0.03*s,C['wood_l'],9)
def crate(m,x,y,z,s=0.62,ry=0.0):
    m.box(x,y,z,s,s,s,C['wood_l'],ry=ry)
    for dz in (-s/2-0.01,s/2+0.01):
        m.box(x,y+s*0.45,z+dz*math.cos(ry),s*1.02,0.09,0.03,C['wood_d'],ry=ry)

PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco

def shingles(m,x,y,z,w,h,d,col,rows=4):
    # gable prism + shingle row strips front/back
    m.prism(x,y,z,w,h,d,col)
    for i in range(rows):
        t=(i+0.5)/rows; yy=y+h*t; zz=d/2*(1-t)
        m.box(x,yy,z-zz,w*0.99,0.05,0.16,tuple(v*0.82 for v in col))
        m.box(x,yy,z+zz,w*0.99,0.05,0.16,tuple(v*0.9 for v in col))

def tree(m,x,z,s=1.0):
    m.cyl(x,0,z,0.14*s,1.1*s,C['wood_d'],7,r2=0.09*s)
    m.rock(x,0.9*s,z,0.85*s,C['moss']); m.rock(x+0.35*s,1.35*s,z+0.1,0.6*s,C['grass'])
    m.rock(x-0.35*s,1.3*s,z-0.1,0.55*s,C['moss'])

@prop('land_shrine')
def shrine(m,lod=False):
    m.box(0,0,0,3.4,0.3,2.6,C['stone_d']); m.box(0,0.3,0.2,2.9,0.25,2.2,C['stone'])
    m.box(0,0.55,1.35,1.4,0.18,0.7,C['stone_l'])  # steps front +Z? facing -Z so steps -Z below
    m.box(0,0.35,-1.45,1.6,0.18,0.6,C['stone_l']); m.box(0,0.12,-1.75,1.9,0.14,0.5,C['stone'])
    for sx in (-1.25,1.25):
        for sz in (-0.85,0.85):
            m.cyl(sx,0.55,sz,0.17,2.0,C['stone_l'],8); m.box(sx,2.5,sz,0.45,0.16,0.45,C['stone_d'])
    m.box(0,2.62,0,3.2,0.22,2.3,C['wood_d'])
    shingles(m,0,2.84,0,3.6,1.15,2.7,C['roof'],4 if not lod else 2)
    m.rock(0,0.55,0.35,0.55,C['stone_l'])
    m.cyl(0,1.35,0.35,0.16,0.85,C['crystal'],6,r2=0.04)
    m.cyl(-0.35,1.1,0.5,0.09,0.5,C['crystal'],6,r2=0.03); m.cyl(0.38,1.05,0.2,0.08,0.42,C['crystal'],6,r2=0.03)
    m.box(0,0.55,-0.55,1.5,0.45,0.6,C['stone']); m.cyl(0,1.0,-0.55,0.3,0.12,C['iron'],9)
    if not lod:
        for sx in (-1.45,1.45):
            m.box(sx,1.15,-0.9,0.34,1.1,0.05,C['canvas_r'] if sx<0 else C['canvas'])
            m.cyl(sx*0.75,0.55,-1.05,0.1,0.38,C['white'],6); m.cyl(sx*0.75,0.93,-1.05,0.04,0.12,C['glow'],6)
        tree(m,-2.1,0.7,0.9); tree(m,2.15,0.9,0.75)
        for x,z in [(-1.8,-1.2),(1.9,-1.1),(-0.9,1.5)]: m.cyl(x,0,z,0.28,0.3,C['moss'],7)
    return dict(anchors={'anchor_crystal':[0,1.9,0.35],'anchor_banner_l':[-1.45,2.25,-0.9],'anchor_banner_r':[1.45,2.25,-0.9],'anchor_altar':[0,1.15,-0.55]},dims=[3.7,4.05,3.1])

@prop('land_tower')
def tower(m,lod=False):
    m.cyl(0,0,0,1.45,0.5,C['stone_d'],10,r2=1.35)
    m.cyl(0,0.5,0,1.25,3.4,C['stone'],10,r2=1.05)
    for yy in (1.3,2.3,3.3): m.cyl(0,yy,0,1.22-(yy-1.3)*0.06,0.14,C['stone_d'],10)
    m.cyl(0,3.9,0,1.35,0.35,C['wood_d'],10)  # gallery floor
    for k in range(8):
        a=k*math.pi/4; m.box(1.28*math.cos(a),4.25,1.28*math.sin(a),0.11,0.75,0.11,C['wood_d'])
    m.cyl(0,4.9,0,1.38,0.1,C['wood'],10)
    m.cone(0,5.0,0,1.65,1.5,C['roof'],9)
    m.cyl(0,6.45,0,0.05,0.55,C['iron'],6); m.box(0.28,6.62,0,0.55,0.3,0.04,C['canvas_r'])
    m.box(0,0.5,-1.22,0.75,1.45,0.14,C['wood_d']); m.box(0,1.95,-1.25,0.9,0.18,0.18,C['stone_l'])
    for yy,ang in [(2.0,0.6),(2.9,-0.7),(3.5,0.2)]:
        m.box(1.12*math.sin(ang),yy,-1.12*math.cos(ang),0.34,0.55,0.1,C['glow'],ry=ang)
    if not lod:
        for k in range(10):
            a=k*0.63; m.box(1.3*math.cos(a),0.85+(k%3)*0.9,1.3*math.sin(a),0.42,0.3,0.12,C['stone_d'],ry=-a)
        m.cyl(1.05,4.35,-0.75,0.09,0.3,C['glow'],6); m.cone(1.05,4.65,-0.75,0.2,0.18,C['roof'],4)
        tree(m,-2.0,0.8,1.0); m.rock(1.9,0,0.9,0.45,C['stone']); barrel(m,1.7,-0.9,0.9)
    return dict(anchors={'anchor_door':[0,1.2,-1.3],'anchor_lantern':[1.05,4.5,-0.75],'anchor_flag':[0.28,6.77,0],'anchor_beacon':[0,5.2,0]},dims=[3.4,7.0,3.4])

@prop('land_windmill')
def windmill(m,lod=False):
    m.cyl(0,0,0,1.5,0.45,C['stone_d'],10,r2=1.4)
    m.cyl(0,0.45,0,1.3,3.2,C['white'],10,r2=0.95)
    m.cyl(0,1.7,0,1.18,0.16,C['wood_d'],10)
    m.cone(0,3.65,0,1.45,1.35,C['roof'],9)
    m.box(0,0.45,-1.28,0.8,1.5,0.14,C['wood_d'])
    m.box(0.75,2.3,-0.95,0.4,0.55,0.1,C['glow'],ry=0.65); m.box(-0.8,1.25,-0.9,0.38,0.5,0.1,C['glow'],ry=-0.7)
    # sails facing -Z
    m.cyl(0,3.55,-1.25,0.18,0.5,C['wood_d'],8,rx=math.pi/2)
    for k in range(4):
        a=k*math.pi/2+0.4; dx,dy=math.cos(a),math.sin(a)
        m.box(dx*1.25,3.55+dy*1.25-0.05,-1.45,2.5,0.11,0.08,C['wood_d'],rz=a)
        # sail cloth offset perpendicular
        px,py=-dy*0.42,dx*0.42
        m.box(dx*1.55+px,3.55+dy*1.55+py-0.05,-1.48,1.7,0.75,0.04,C['canvas'],rz=a)
    if not lod:
        for k in range(8):
            a=k*0.78; m.box(1.35*math.cos(a),0.7+(k%2)*0.8,1.35*math.sin(a),0.4,0.28,0.12,C['stone'],ry=-a)
        crate(m,1.75,0,-0.7,0.6,0.3); barrel(m,-1.7,-0.6,0.95); tree(m,-2.2,1.0,0.85)
        m.box(1.55,0.55,0.65,0.9,0.1,0.6,C['wood_l'])  # loading platform
    return dict(anchors={'anchor_sail_hub':[0,3.55,-1.5],'anchor_door':[0,1.2,-1.35]},dims=[4.6,6.1,3.4])

@prop('land_bridge')
def bridge(m,lod=False):
    # arched stone bridge along X, deck arc, parapets, piers, water hint in proof only
    for i in range(9):
        x=-3.2+i*0.8; y=0.95+0.65*(1-(x/3.8)**2)
        m.box(x,y,0,0.82,0.28,2.3,C['stone'] if i%2 else C['stone_l'],rz=math.atan(-0.65*2*x/14.4))
        m.box(x,y-0.55,0,0.8,0.85,2.05,C['stone_d'],rz=math.atan(-0.65*2*x/14.4))
    for sz in (-1.08,1.08):
        for i in range(9):
            x=-3.2+i*0.8; y=1.25+0.65*(1-(x/3.8)**2)
            m.box(x,y,sz,0.8,0.55,0.22,C['stone_l'],rz=math.atan(-0.65*2*x/14.4))
    for sx in (-3.7,3.7):
        m.box(sx,0,0,0.9,1.05,2.6,C['stone_d']); m.box(sx,1.05,0,1.1,0.2,2.8,C['stone_l'])
    m.box(0,0,0,0.8,1.0,2.0,C['stone_d'])  # centre pier
    if not lod:
        for sx in (-3.7,3.7):
            m.box(sx,1.25,-1.15,0.13,0.85,0.13,C['wood_d']); m.box(sx,2.05,-1.15,0.3,0.36,0.3,C['glow'])
            m.cone(sx,2.42,-1.15,0.3,0.24,C['roof'],4)
        for x,z in [(-2.6,1.7),(2.7,1.8),(-1.2,-1.8),(1.5,-1.7)]: m.rock(x,0,z,0.4,C['stone'])
        for x in (-2.4,0,2.4): m.cyl(x,1.55+0.65*(1-(x/3.8)**2),1.08,0.2,0.22,C['moss'],6)
    return dict(anchors={'anchor_lantern_l':[-3.7,2.23,-1.15],'anchor_lantern_r':[3.7,2.23,-1.15],'anchor_deck':[0,1.9,0]},dims=[8.4,2.7,3.2])

@prop('land_gate')
def gate(m,lod=False):
    for sx in (-1.9,1.9):
        m.cyl(sx,0,0,0.85,3.3,C['stone'],9,r2=0.72)
        m.cyl(sx,3.3,0,0.95,0.28,C['stone_d'],9); m.cone(sx,3.58,0,1.05,0.95,C['roof'],8)
        m.box(sx,2.15,-0.78,0.3,0.5,0.1,C['glow'])
        m.box(sx*1.55,0,0,1.4,1.7,0.55,C['stone_d'])  # wall stubs
        m.box(sx*1.55,1.7,0,1.45,0.22,0.65,C['stone_l'])
        for i in range(3): m.box(sx*1.55-0.45+i*0.45,1.92,0,0.3,0.35,0.6,C['stone'])
    m.box(0,3.05,0,4.7,0.55,1.15,C['stone_l'])  # lintel over arch (passable centre below)
    m.box(0,3.6,0,3.4,0.5,1.0,C['stone']); shingles(m,0,4.1,0,3.8,0.8,1.35,C['roof'],3 if not lod else 1)
    m.box(0,3.62,-0.56,0.7,0.42,0.06,C['wood_l'])  # crest board
    m.cyl(0,3.72,-0.62,0.14,0.22,C['crystal'],6,r2=0.05)
    # open timber doors
    for sx,ry in [(-1.05,0.75),(1.05,-0.75)]:
        for i in range(3): m.box(sx+(i-1)*0.34*math.cos(ry),0.15,(i-1)*0.34*math.sin(ry)*-1,0.32,2.35,0.08,C['wood'],ry=ry)
        m.box(sx,1.75,0,1.05,0.14,0.1,C['iron'],ry=ry); m.box(sx,0.55,0,1.05,0.14,0.1,C['iron'],ry=ry)
    if not lod:
        for sx in (-1.9,1.9):
            m.box(sx,1.15,-0.95,0.36,0.95,0.05,C['canvas_r']); m.box(sx,2.35,-0.92,0.24,0.3,0.24,C['glow'])
            for k in range(4): m.box(sx+0.8*math.cos(k*1.6),0.6+k*0.65,0.8*math.sin(k*1.6),0.36,0.26,0.12,C['stone_d'],ry=-k*1.6)
        m.rock(-3.6,0,0.9,0.4,C['stone']); tree(m,3.7,1.0,0.8)
    return dict(anchors={'anchor_gate_l':[-1.05,1.2,0],'anchor_gate_r':[1.05,1.2,0],'anchor_crest':[0,3.83,-0.62],'anchor_banner_l':[-1.9,2.1,-0.95],'anchor_banner_r':[1.9,2.1,-0.95]},dims=[7.6,4.95,2.2])

@prop('land_crystal_spire')
def spire(m,lod=False):
    m.cyl(0,0,0,1.7,0.45,C['stone_d'],9,r2=1.5); m.cyl(0,0.45,0,1.3,0.4,C['stone'],9,r2=1.15)
    for k in range(7):
        a=k*0.9; m.rock(1.25*math.cos(a),0.35,1.25*math.sin(a),0.5,C['stone'])
    m.cyl(0,0.7,0,0.55,3.6,C['crystal'],6,r2=0.06)
    m.cyl(0.65,0.7,0.3,0.34,2.2,C['crystal'],6,r2=0.04)
    m.cyl(-0.7,0.7,-0.2,0.3,1.7,C['crystal'],6,r2=0.04)
    m.cyl(0.25,0.7,-0.75,0.24,1.25,tuple(v*0.8 for v in C['crystal']),6,r2=0.03)
    m.cyl(-0.35,0.7,0.7,0.22,1.0,tuple(v*1.15 for v in C['crystal']),6,r2=0.03)
    if not lod:
        for k in range(9):
            a=k*0.7; r=1.55+0.25*(k%3)
            m.cyl(r*math.cos(a),0,r*math.sin(a),0.11,0.45+0.18*(k%3),C['crystal'],5,r2=0.02)
            m.cyl(r*0.8*math.cos(a+0.3),0,r*0.8*math.sin(a+0.3),0.2,0.24,C['moss'],6)
        for sx in (-1.5,1.5):
            m.box(sx,0,-1.15,0.13,1.25,0.13,C['wood_d']); m.box(sx,1.2,-1.15,0.26,0.32,0.26,C['glow']); m.cone(sx,1.52,-1.15,0.26,0.2,C['roof'],4)
    return dict(anchors={'anchor_crystal_tip':[0,4.35,0],'anchor_lantern_l':[-1.5,1.36,-1.15],'anchor_lantern_r':[1.5,1.36,-1.15]},dims=[4.4,4.4,4.0])

@prop('land_well')
def well(m,lod=False):
    # grand village well landmark (larger than briar prop)
    m.cyl(0,0,0,1.35,0.28,C['stone_d'],11); m.cyl(0,0.28,0,1.12,0.85,C['stone'],11,r2=1.05)
    m.cyl(0,1.1,0,1.2,0.14,C['stone_l'],11); m.cyl(0,0.92,0,0.85,0.08,C['water'],11)
    for sx in (-1.05,1.05):
        m.box(sx,1.0,0,0.18,1.9,0.18,C['wood_d']); m.box(sx,2.75,0,0.3,0.14,0.3,C['wood'])
    m.box(0,2.62,0,2.45,0.14,0.14,C['wood'])
    shingles(m,0,2.9,0,2.8,0.8,2.0,C['roof'],4 if not lod else 2)
    m.cyl(0,2.32,0,0.13,0.5,C['wood_d'],8,rz=math.pi/2)
    m.box(0,1.35,0,0.04,1.0,0.04,C['rope']); m.cyl(0,1.08,0,0.22,0.34,C['wood'],8,r2=0.18)
    m.cyl(0.62,2.32,0,0.3,0.07,C['iron'],9,rz=math.pi/2)  # crank wheel hint
    if not lod:
        for k in range(10):
            a=k*0.63; m.box(1.14*math.cos(a),0.45+(k%2)*0.35,1.14*math.sin(a),0.4,0.28,0.13,C['stone_d'],ry=-a)
        barrel(m,-1.65,0.75,0.95); crate(m,1.7,0,0.65,0.58,0.35); tree(m,-2.0,-0.9,0.8)
        m.box(1.35,1.55,-0.85,0.5,0.34,0.05,C['wood_l'],ry=0.4)
        for x,z in [(1.5,-1.0),(-1.4,1.25)]: m.cyl(x,0,z,0.26,0.3,C['moss'],7)
    return dict(anchors={'anchor_bucket':[0,2.3,0],'anchor_sign':[1.35,1.72,-0.85]},dims=[3.2,3.75,2.6])

@prop('land_monument')
def monument(m,lod=False):
    m.box(0,0,0,3.0,0.32,3.0,C['stone_d']); m.box(0,0.32,0,2.4,0.3,2.4,C['stone']); m.box(0,0.62,0,1.7,0.35,1.7,C['stone_l'])
    m.box(0,0.97,0,0.95,2.5,0.95,C['stone'])  # obelisk shaft
    m.box(0,1.15,-0.5,0.65,1.7,0.07,C['stone_l'])  # inscription plaque -Z
    for i in range(4): m.box(0,1.45+i*0.36,-0.55,0.45-0.05*(i%2),0.07,0.03,C['stone_d'])
    m.cone(0,3.47,0,0.72,0.85,C['stone_d'],4)
    m.cyl(0,4.28,0,0.13,0.4,C['crystal'],6,r2=0.04)
    for sx,sz in [(-1.25,-1.25),(1.25,-1.25),(-1.25,1.25),(1.25,1.25)]:
        m.cyl(sx,0.32,sz,0.16,0.95,C['stone_d'],7); m.cyl(sx,1.27,sz,0.2,0.14,C['stone_l'],7)
    if not lod:
        for sx in (-0.85,0.85):
            m.cyl(sx,0.62,-1.0,0.1,0.42,C['white'],6); m.cyl(sx,1.04,-1.0,0.045,0.13,C['glow'],6)
            m.cyl(sx*1.5,0,-0.4,0.3,0.34,C['moss'],7)
        m.box(0,0.62,-1.28,1.1,0.22,0.45,C['stone']); m.cyl(-0.3,0.84,-1.28,0.14,0.16,C['canvas_r'],7); m.cyl(0.3,0.84,-1.28,0.14,0.16,C['hay'],7)
        tree(m,-2.15,1.1,0.9); tree(m,2.2,0.9,0.75); m.rock(1.95,0,-1.15,0.38,C['stone'])
    return dict(anchors={'anchor_crystal':[0,4.5,0],'anchor_plaque':[0,2.0,-0.56]},dims=[3.4,4.75,3.4])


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
    gltf={"asset":{"version":"2.0","generator":"m2_landmarks1.py Python low-poly vertex-colour"},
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
def render(items,W=480,H=270,night=False,path=None,f=1.55):
    # items: (mesh, x,z,ry,scale)
    tris=[]
    cam=np.array([8.6,7.0,-11.0]); tgt=np.array([0,0.6,0.3])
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
            px=(0.5+sx*f)*W; py=(0.5-sy*f*W/H)*H
            # project verts
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*f)*W,(0.5-(r@up)/d*f*W/H)*H))
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.35,0.55+0.55*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.42,0.5,0.72])+np.array([0.02,0.03,0.06])
            tris.append((depth,pts,tuple(int(min(1,x)*255) for x in col)))
    bg=(24,32,52) if night else (168,190,196)
    img=Image.new("RGB",(W,H),bg); dr=ImageDraw.Draw(img)
    # ground + path as big quads via items already; draw tris far->near
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]):
        dr.polygon(pts,fill=col)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)  # pixel look
    if path: img.save(path)
    return img

# ground scene mesh
def ground():
    m=Mesh()
    for gx in range(-8,9):
        for gz in range(-6,7): m.box(gx,-0.12,gz,1.02,0.12,1.02,C['grass'] if (gx+gz)%2 else tuple(v*0.995 for v in C['grass']))
    m.box(0,0.001,0.6,17,0.02,2.2,C['dirt'],ry=0.12)
    m.box(-2.5,0.001,3.2,2.0,0.02,9,C['dirt'],ry=-0.06)
    for x,z,r in [(-6,-3,0.5),(6.5,3.5,0.6),(-7,4,0.45),(7,-2.5,0.4),(3,5.5,0.5)]:
        m.rock(x,0,z,r,C['stone'])
    for x,z in [(-6.5,1.5),(6.8,-0.5),(-4.5,5.8),(5.5,5.2),(-3,-5.5),(4,-5.8),(0,6.2),(-7.5,-2),(7.5,1)]:
        m.cyl(x,0,z,0.5,0.5,C['moss'],7,r2=0.35)
    for x,z,s in [(-7,-4.5,1.1),(7.2,4.8,1.0),(-5.5,6,0.9),(6,-4.8,0.95),(0.5,-6.3,0.85)]:
        m.cyl(x,0,z,0.16*s,1.2*s,C['wood_d'],7,r2=0.1*s); m.rock(x,1.0*s,z,0.95*s,C['moss']); m.rock(x+0.4*s,1.5*s,z,0.65*s,C['grass'])
    import random as _r; _r.seed(11)
    for i in range(70):
        x=_r.uniform(-8,8); z=_r.uniform(-6,6)
        if abs(z-0.6)<1.3: continue
        col=[C['hay'],C['canvas_r'],C['white'],C['moss']][i%4]
        m.cyl(x,0,z,0.09,0.16,col,5)
    for i in range(16):
        m.cyl(-7.5+i*1.0,0.02,0.6+0.35*((i%3)-1),0.32,0.05,C['stone_l'],7)
    m.box(3.6,0.005,-4.2,9,0.03,2.6,C['water'],ry=0.08)
    return m

results={}
built={}
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True)
    built[name]=m
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors'])
    print(name,tris,lod_tris,info['dims'])

scene=[(ground(),0,0,0,1),
 (built['land_tower'],-6.4,5.0,0.35,0.46),(built['land_windmill'],5.1,5.2,-0.3,0.44),
 (built['land_shrine'],-2.4,5.2,0.25,0.55),(built['land_gate'],3.0,3.4,-0.2,0.44),
 (built['land_bridge'],3.8,-2.6,0.12,0.5),(built['land_crystal_spire'],-6.0,-1.6,0.4,0.55),
 (built['land_well'],-3.9,0.9,0.5,0.58),(built['land_monument'],0.2,-1.8,-0.35,0.55)]
render(scene,480,270,False,os.path.join(OUT,"insitu_480x270_day.png"),f=1.02)
render(scene,480,270,True,os.path.join(OUT,"insitu_480x270_night.png"),f=1.02)
# preview sheet: each prop alone
sheet=Image.new("RGB",(960,540),(150,168,170)); 
names=list(PROPS)
for i,n in enumerate(names):
    sc={'land_tower':0.62,'land_windmill':0.6,'land_gate':0.72,'land_bridge':0.78}.get(n,0.9)
    img=render([(ground(),0,0,0,0.32),(built[n],0,0,0.5,sc)],320,240)
    sheet.paste(img,((i%3)*320,(i//3)*180))
    ImageDraw.Draw(sheet).text(((i%3)*320+6,(i//3)*180+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
print("done")
