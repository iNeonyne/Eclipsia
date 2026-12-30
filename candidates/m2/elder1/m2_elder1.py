#!/usr/bin/env python3
"""M2 elder interior — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors.
Candidate only. Robert-K pipeline / in-engine NOT RUN; proof is local software raster."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2elder1"); os.makedirs(OUT, exist_ok=True)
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
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco

@prop('elder_tea_table')
def table(m,lod=False):
    m.box(0,0.72,0,1.9,0.09,1.05,C['wood_l'])
    for i in range(3): m.box(0,0.815,-0.34+i*0.34,1.86,0.015,0.03,C['wood_d'])
    for sx,sz in [(-0.82,-0.42),(0.82,-0.42),(-0.82,0.42),(0.82,0.42)]:
        m.box(sx,0,sz,0.11,0.72,0.11,C['wood_d'])
    m.box(0,0.58,0,1.7,0.09,0.85,C['wood'])
    if not lod:
        m.box(0,0.82,0,1.1,0.025,0.55,C['cream'])  # cloth runner
        for px,pz in [(-0.55,-0.25),(0.55,-0.25),(-0.55,0.25),(0.55,0.25)]:
            m.cyl(px,0.845,pz,0.13,0.03,C['ceramic'],8); m.cyl(px+0.2,0.845,pz,0.05,0.1,C['copper'],6)
        m.cyl(0,0.845,0,0.16,0.12,C['copper'],8,r2=0.11)  # pot
        m.box(0,0.97,0,0.3,0.04,0.3,C['iron'])
        candle(m,-0.82,0.82,0); candle(m,0.82,0.82,0.1)
        m.cyl(0.25,0.845,-0.32,0.14,0.07,C['hay'],7)  # bread
    return dict(anchors={'anchor_tabletop':[0,0.82,0],'anchor_candle_l':[-0.82,1.05,0]},dims=[1.95,1.1,1.1])

@prop('elder_chair')
def chair(m,lod=False):
    m.box(0,0.45,0,0.48,0.07,0.46,C['wood'])
    for sx,sz in [(-0.19,-0.18),(0.19,-0.18),(-0.19,0.18),(0.19,0.18)]:
        m.box(sx,0,sz,0.07,0.45,0.07,C['wood_d'])
    for sx in (-0.19,0.19): m.box(sx,0.52,0.2,0.07,0.55,0.07,C['wood_d'])
    for yy in (0.78,0.98): m.box(0,yy,0.2,0.46,0.13,0.05,C['wood_l'])
    if not lod:
        m.box(0,0.52,0,0.42,0.06,0.4,C['fabric'])  # cushion
        m.box(0,0.18,-0.18,0.42,0.05,0.05,C['wood_d'])
    return dict(anchors={'anchor_seat':[0,0.55,0]},dims=[0.55,1.1,0.55])

@prop('elder_bed')
def bed(m,lod=False):
    m.box(0,0.28,0,1.15,0.22,2.15,C['wood_d'])
    m.box(0,0.5,0.05,1.05,0.2,2.0,C['cream'])
    m.box(0,0.62,0.38,1.08,0.14,1.35,C['fabric_b'])  # blanket
    m.box(0,0.68,0.95,1.08,0.08,0.25,C['fabric'])  # folded throw
    m.box(0,0.7,-0.78,0.72,0.16,0.42,C['white'])  # pillow
    m.box(0,0,-1.08,1.15,1.15,0.09,C['wood'])  # headboard
    m.box(0,0,1.08,1.15,0.75,0.09,C['wood'])
    for sx in (-0.52,0.52):
        m.box(sx,0,-1.08,0.11,1.35,0.11,C['wood_d']); m.cone(sx,1.35,-1.08,0.09,0.14,C['wood_d'],4)
    if not lod:
        for i in range(4): m.box(0,0.765,-0.05+i*0.32,1.09,0.015,0.05,C['cream'])
        crate(m,0.85,0,-0.8,0.45,0.3); candle(m,0.85,0.45,-0.8)
        m.box(-0.8,0.02,0.6,0.5,0.05,0.9,C['rug_r'])  # bedside rug strip
    return dict(anchors={'anchor_sleep':[0,0.75,-0.5],'anchor_candle':[0.85,0.68,-0.8]},dims=[1.9,1.5,2.3])

@prop('elder_hearth')
def hearth(m,lod=False):
    m.box(0,0,0.25,2.0,0.14,1.15,C['stone_d'])  # hearth slab
    for sx in (-0.78,0.78): m.box(sx,0,0,0.42,1.55,0.75,C['stone'])
    m.box(0,1.32,0,2.0,0.42,0.8,C['stone'])
    m.box(0,1.74,0,1.1,0.85,0.62,C['stone_d'])  # chimney breast
    m.box(0,1.68,-0.05,2.15,0.1,0.95,C['wood_d'])  # mantel
    m.box(0,0.14,0.12,1.15,1.18,0.55,C['iron'])  # firebox dark (front inset read)
    m.box(0,0.2,-0.18,1.0,1.05,0.08,(0.12,0.09,0.07))
    for i,rz in enumerate([-0.5,0.1,0.55]):
        m.cyl(-0.15+i*0.15,0.28,-0.28,0.09,0.75,C['wood_d'],7,rz=math.pi/2+rz*0.3,rx=0.2)
    m.cone(-0.18,0.35,-0.3,0.2,0.55,C['ember'],6); m.cone(0.14,0.35,-0.28,0.16,0.72,C['glow'],6)
    m.cone(0,0.4,-0.32,0.12,0.5,C['ember'],6)
    if not lod:
        for k in range(7):
            m.box(-0.85+k*0.28,1.05+(k%2)*0.45,-0.42,0.24,0.2,0.06,C['stone_l'] if k%2 else C['stone_d'])
        candle(m,-0.85,1.78,-0.1); candle(m,0.85,1.78,-0.1)
        m.cyl(0,1.78,-0.1,0.14,0.3,C['copper'],7,r2=0.09)  # kettle on mantel
        m.box(1.25,0,0.35,0.55,0.5,0.55,C['wood_d'])  # log basket
        for i in range(4): m.cyl(1.12+(i%2)*0.26,0.5,0.22+(i//2)*0.26,0.09,0.55,C['wood'],7,rx=0.25)
        m.box(-1.25,0,0.3,0.06,0.95,0.06,C['iron'],rz=0.15)  # poker
        m.cyl(-0.45,0.95,-0.35,0.16,0.22,C['copper'],8)  # hanging pot
    return dict(anchors={'anchor_fire':[0,0.55,0],'anchor_mantel':[0,1.8,0]},dims=[2.9,2.6,1.3])

@prop('elder_archive_shelf')
def shelf(m,lod=False):
    for sx in (-0.72,0.72): m.box(sx,0,0,0.09,2.05,0.38,C['wood_d'])
    m.box(0,2.0,0,1.55,0.1,0.42,C['wood']); m.box(0,0,0.16,1.45,2.0,0.05,C['wood_d'])
    for yy in (0.08,0.62,1.16,1.66): m.box(0,yy,0,1.45,0.07,0.38,C['wood'])
    if not lod:
        books_row(m,-0.62,0.15,-0.02,8); jars(m,0.28,0.15,-0.02,2)
        books_row(m,-0.62,0.69,-0.02,6); m.box(0.35,0.69,-0.02,0.42,0.3,0.28,C['fabric_g'])
        jars(m,-0.6,1.23,-0.02,3); books_row(m,-0.05,1.23,-0.02,7)
        books_row(m,-0.62,1.73,-0.02,9); candle(m,0.58,1.73,-0.05)
        m.cyl(0.45,2.1,0,0.16,0.22,C['copper'],7); m.cone(0.45,2.3,0,0.24,0.35,C['leaf'],7)
    else:
        books_row(m,-0.6,0.15,-0.02,6); books_row(m,-0.6,1.23,-0.02,6)
    return dict(anchors={'anchor_candle':[0.58,1.95,-0.05]},dims=[1.6,2.7,0.5])

@prop('elder_writing_desk')
def desk(m,lod=False):
    m.box(0,0.74,0,1.55,0.08,0.75,C['wood_l'])
    m.box(-0.55,0,0,0.45,0.74,0.68,C['wood']); m.box(0.68,0,-0.28,0.09,0.74,0.09,C['wood_d'])
    m.box(0.68,0,0.28,0.09,0.74,0.09,C['wood_d'])
    for yy in (0.18,0.45):
        m.box(-0.55,yy,-0.36,0.38,0.2,0.04,C['wood_l']); m.cyl(-0.55,yy+0.08,-0.4,0.035,0.05,C['gold'],6,rx=math.pi/2)
    if not lod:
        m.box(-0.15,0.79,0,0.62,0.03,0.44,C['cream'],ry=0.12)  # open ledger
        m.box(-0.15,0.81,0,0.03,0.02,0.42,C['wood_d'],ry=0.12)
        books_row(m,0.32,0.78,0.18,4,0.06)
        m.cyl(0.55,0.78,-0.2,0.06,0.14,C['iron'],6)  # inkwell
        candle(m,-0.62,0.78,-0.22)
        m.box(0.15,0.8,-0.25,0.3,0.05,0.2,C['book1'],ry=-0.3)
        m.cyl(-0.35,0.78,0.25,0.09,0.16,C['ceramic'],7)
    return dict(anchors={'anchor_desk_top':[0,0.8,0],'anchor_candle':[-0.62,1.0,-0.22]},dims=[1.6,1.05,0.85])

@prop('elder_map_table')
def counter(m,lod=False):
    m.box(0,0.95,0,2.3,0.09,0.75,C['wood_l'])
    m.box(0,0,0.08,2.15,0.95,0.58,C['wood'])
    for i in range(5): m.box(-0.88+i*0.44,0.12,-0.23,0.36,0.72,0.04,C['wood_d'] if i%2 else C['wood_l'])
    m.box(0,0.02,-0.28,2.2,0.1,0.1,C['wood_d'])
    if not lod:
        jars(m,-0.9,1.0,0.05,3); m.cyl(0.05,1.0,0,0.2,0.26,C['copper'],8,r2=0.15)
        m.box(0.55,1.0,-0.05,0.5,0.3,0.4,C['fabric_g']); books_row(m,0.78,1.0,0.18,3,0.06)
        candle(m,-0.25,1.0,-0.22)
        for sx in (-0.7,0.0,0.7):  # stools in front
            m.cyl(sx,0.55,-0.75,0.24,0.07,C['wood'],8); m.cyl(sx,0,-0.75,0.07,0.55,C['wood_d'],7)
    return dict(anchors={'anchor_counter_top':[0,1.02,0],'anchor_candle':[-0.25,1.22,-0.22]},dims=[2.35,1.35,1.5])

@prop('elder_storage')
def storage(m,lod=False):
    barrel(m,-0.55,0.1,1.0); barrel(m,0.12,-0.25,0.9); crate(m,0.72,0,0.25,0.6,0.25)
    if not lod:
        crate(m,-0.45,0.88,0.05,0.5,-0.2); m.cyl(0.72,0.6,0.25,0.24,0.4,C['sack'],7)
        m.cyl(-0.1,0,0.62,0.26,0.45,C['sack'],7); jars(m,0.35,0.82,-0.25,2)
        m.box(-0.95,0,0.65,0.45,0.35,0.45,C['wood_d'],ry=0.4)
    return dict(anchors={},dims=[2.1,1.45,1.5])

@prop('elder_rug')
def rug(m,lod=False):
    m.box(0,0,0,2.6,0.035,1.8,C['rug_r'])
    m.box(0,0.035,0,2.35,0.015,1.55,C['rug_b'])
    m.box(0,0.05,0,1.7,0.015,1.0,C['cream'])
    if not lod:
        for i in range(5): m.box(-0.8+i*0.4,0.065,0,0.2,0.012,0.2,C['rug_r'],ry=math.pi/4)
        for sx in (-1.38,1.38):
            for i in range(7): m.box(sx,0.01,-0.75+i*0.25,0.16,0.02,0.05,C['cream'])
    return dict(anchors={},dims=[2.95,0.08,1.85])

@prop('elder_lamp_stand')
def lamp(m,lod=False):
    m.cyl(0,0,0,0.26,0.08,C['iron'],8); m.box(0,0.08,0,0.08,1.45,0.08,C['wood_d'])
    m.box(0,1.5,0,0.34,0.42,0.34,C['iron']); m.box(0,1.56,0,0.25,0.3,0.25,C['glow'])
    m.cone(0,1.92,0,0.32,0.24,C['roof'],4)
    if not lod:
        m.cyl(0.32,0,0.25,0.14,0.3,C['copper'],7); books_row(m,-0.45,0.02,0.3,3,0.06)
    return dict(anchors={'anchor_lantern':[0,1.71,0]},dims=[0.8,2.2,0.7])

@prop('elder_ingredient_cabinet')
def wardrobe(m,lod=False):
    m.box(0,0,0,1.35,2.15,0.6,C['wood'])
    m.box(0,2.15,0,1.48,0.12,0.68,C['wood_d']); m.box(0,0,0,1.42,0.14,0.66,C['wood_d'])
    for sx in (-0.34,0.34):
        m.box(sx,0.2,-0.32,0.58,1.82,0.05,C['wood_l'])
        m.box(sx,0.45,-0.36,0.42,1.3,0.03,C['wood'])
    m.cyl(-0.07,1.05,-0.4,0.04,0.06,C['gold'],6,rx=math.pi/2)
    m.cyl(0.07,1.05,-0.4,0.04,0.06,C['gold'],6,rx=math.pi/2)
    if not lod:
        crate(m,-0.95,0,-0.15,0.5,0.3); m.box(0.35,2.27,0,0.6,0.22,0.45,C['fabric'])
        m.cyl(-0.4,2.27,0,0.18,0.3,C['sack'],7)
    return dict(anchors={'anchor_door_l':[-0.34,1.1,-0.35],'anchor_door_r':[0.34,1.1,-0.35]},dims=[2.0,2.55,0.75])

@prop('elder_herb_rack')
def herb_rack(m,lod=False):
    for sx in (-0.65,0.65):
        m.box(sx,0,-0.25,0.09,2.0,0.09,C['wood_d']); m.box(sx,0,0.35,0.09,2.0,0.09,C['wood_d'])
    for yy in (0.45,1.05,1.65,1.98):
        m.box(0,yy,-0.25,1.4,0.07,0.07,C['wood']); m.box(0,yy,0.35,1.4,0.07,0.07,C['wood'])
    m.box(0,0,0.05,1.45,0.08,0.85,C['wood_l'])
    if not lod:
        for i in range(6):
            x=-0.55+i*0.22
            for zz,yy in [(-0.25,1.65),(0.35,1.05)]:
                m.box(x,yy-0.32,zz,0.035,0.32,0.035,C['rope'])
                m.cone(x,yy-0.72,zz,0.11,0.42,C['leaf'] if i%2 else C['moss'],6)
                m.cyl(x,yy-0.36,zz,0.05,0.07,C['fabric'],6)
        jars(m,-0.45,0.08,0.05,3); m.cyl(0.42,0.08,0.05,0.2,0.32,C['copper'],8,r2=0.14)
        m.box(0.05,0.08,-0.15,0.4,0.18,0.3,C['sack'])
    return dict(anchors={'anchor_herbs':[0,1.4,0]},dims=[1.5,2.05,0.95])

@prop('elder_map_case')
def chest(m,lod=False):
    m.box(0,0,0,1.05,0.55,0.58,C['wood']); m.box(0,0.55,0,1.1,0.18,0.62,C['wood_l'])
    for sx in (-0.38,0.38): m.box(sx,0,0,0.1,0.75,0.64,C['iron'])
    m.box(0,0.42,-0.33,0.2,0.26,0.05,C['gold'])
    if not lod:
        m.box(-0.25,0.73,0,0.45,0.14,0.4,C['fabric_b'],ry=0.2); books_row(m,0.28,0.73,0.05,3,0.06)
        candle(m,0.62,0,-0.35)
    return dict(anchors={'anchor_lid':[0,0.75,0]},dims=[1.35,0.9,0.75])

@prop('elder_star_chart_wall')
def decor(m,lod=False):
    # wall panel set: tapestry + framed map + shelf, base y=0 for floor-standing proof, hang anchors noted
    m.box(0,0,0.12,1.5,2.45,0.06,C['plaster_d'])
    m.box(-0.42,0.95,-0.02,0.62,1.25,0.05,C['fabric'])  # tapestry
    m.box(-0.42,1.55,-0.06,0.44,0.5,0.03,C['gold']); m.box(-0.42,1.05,-0.06,0.44,0.35,0.03,C['fabric_b'])
    m.box(-0.42,2.22,-0.02,0.78,0.06,0.06,C['wood_d'])
    m.box(0.45,1.45,-0.02,0.62,0.78,0.05,C['wood_d'])  # framed map
    m.box(0.45,1.52,-0.06,0.5,0.62,0.03,C['cream'])
    m.box(0.42,1.75,-0.09,0.34,0.06,0.02,C['leaf'],ry=0.3); m.box(0.5,1.62,-0.09,0.28,0.05,0.02,C['water'],ry=-0.4)
    m.box(0.42,0.82,-0.12,0.85,0.07,0.3,C['wood'])  # wall shelf
    if not lod:
        jars(m,0.12,0.89,-0.12,3); candle(m,0.72,0.89,-0.12)
        m.cyl(-0.42,2.32,-0.02,0.05,0.12,C['gold'],6)
    return dict(anchors={'anchor_tapestry':[-0.42,2.25,-0.02],'anchor_shelf_candle':[0.72,1.12,-0.12]},dims=[1.55,2.5,0.45])

# --- elder-specific detail wrappers + extra props ---
_orig=dict(PROPS)
def _wrap(name,extra_fn):
    base=_orig[name]
    def fn(m,lod=False):
        info=base(m,lod)
        if not lod: extra_fn(m)
        return info
    PROPS[name]=fn
def _desk_extra(m):
    for i in range(3): m.cyl(-0.45+i*0.16,0.86,0.28,0.045,0.5,C['cream'],7,rz=1.35)
    m.box(0.28,0.83,-0.12,0.55,0.02,0.4,C['canvas'],ry=-0.18)
    m.box(0.28,0.85,-0.12,0.4,0.015,0.06,C['water'],ry=0.25)
    m.box(0.2,0.85,0.02,0.3,0.015,0.05,C['leaf'],ry=-0.4)
def _map_extra(m):
    m.box(0,1.06,0,1.7,0.025,0.58,C['cream'],ry=0.08)
    m.box(-0.3,1.09,-0.05,0.9,0.015,0.07,C['water'],ry=0.3)
    m.box(0.25,1.09,0.1,0.7,0.015,0.06,C['rug_r'],ry=-0.35)
    for x,z in [(-0.65,-0.15),(0.1,0.12),(0.68,-0.08)]:
        m.cyl(x,1.09,z,0.05,0.07,C['gold'],6)
    for i in range(3): m.cyl(-0.95,1.08,-0.2+i*0.18,0.05,0.55,C['canvas'],7,rz=1.45)
def _cab_extra(m):
    jars(m,-0.45,2.5,0,3); books_row(m,0.25,2.5,0.05,4,0.06)
    m.box(0,1.9,-0.38,0.9,0.05,0.04,C['gold'])
def _case_extra(m):
    for i in range(4): m.cyl(-0.35+i*0.22,0.82,-0.05,0.055,0.62,C['cream'],7,rx=1.25)
    m.box(0,0.78,0.22,0.7,0.05,0.3,C['fabric_b'],ry=0.15)
def _chart_extra(m):
    for i in range(14):
        x=-0.68+(i%5)*0.16; y=1.62+(i//5)*0.18
        m.box(x,y,-0.1,0.045,0.045,0.02,C['gold'],ry=0.78)
    m.cyl(0.45,1.95,-0.1,0.11,0.03,C['gold'],8,rx=1.57)
def _shelf_extra(m):
    for i in range(4): m.cyl(0.55,0.22+i*0.13,-0.05,0.05,0.45,C['cream'],7,rz=1.4)
def _tea_extra(m):
    m.cyl(-0.15,0.9,0.18,0.13,0.18,C['ceramic'],8,r2=0.09)
    m.box(0.02,0.98,0.18,0.16,0.05,0.05,C['ceramic'],rz=0.5)
    for x,z in [(0.3,0.28),(-0.45,-0.28)]: m.cyl(x,0.86,z,0.07,0.09,C['fabric_b'],7)
_wrap('elder_writing_desk',_desk_extra); _wrap('elder_map_table',_map_extra)
_wrap('elder_ingredient_cabinet',_cab_extra); _wrap('elder_map_case',_case_extra)
_wrap('elder_star_chart_wall',_chart_extra); _wrap('elder_archive_shelf',_shelf_extra)
_wrap('elder_tea_table',_tea_extra)

@prop('elder_globe_armillary')
def globe(m,lod=False):
    m.cyl(0,0,0,0.34,0.1,C['wood_d'],8); m.box(0,0.1,0,0.12,0.75,0.12,C['wood'])
    m.cyl(0,0.82,0,0.2,0.1,C['wood_l'],8)
    # sphere approx: stacked cylinders
    for i,(r,y) in enumerate([(0.22,0.95),(0.34,1.08),(0.4,1.24),(0.34,1.42),(0.2,1.56)]):
        m.cyl(0,y,0,r,0.17,C['water'] if i%2 else C['fabric_b'],10)
    m.box(0,1.02,-0.38,0.5,0.28,0.04,C['leaf'],ry=0.4)
    m.box(-0.3,1.3,-0.26,0.34,0.24,0.04,C['hay'],ry=-0.5)
    if not lod:
        for rz in (0.5,-0.5,1.2):
            for k in range(10):
                a=2*math.pi*k/10
                m.box(0.48*math.cos(a),1.28+0.48*math.sin(a)*math.cos(rz),0.48*math.sin(a)*math.sin(rz),0.09,0.05,0.05,C['gold'],ry=a)
        candle(m,0.55,0,0.35); books_row(m,-0.75,0.02,0.3,3,0.06)
    return dict(anchors={'anchor_globe':[0,1.3,0]},dims=[1.5,1.85,1.0])

@prop('elder_staff_stand')
def staff_stand(m,lod=False):
    m.box(0,0,0,0.85,0.1,0.5,C['wood_d']); m.box(0,0.1,0.18,0.85,0.55,0.08,C['wood'])
    for i,rz in enumerate([-0.14,0.05,0.18]):
        x=-0.26+i*0.26
        m.cyl(x,0.08,0,0.035,1.65,C['wood_d'],6,rz=rz)
        m.cyl(x-math.sin(rz)*1.68,1.72,0,0.09,0.16,C['crystal'] if i==1 else C['gold'],6,r2=0.03)
    if not lod:
        m.box(0.55,0,0.25,0.4,0.45,0.4,C['fabric']); candle(m,-0.6,0,0.3)
    return dict(anchors={'anchor_staff_crystal':[0,1.8,0]},dims=[1.4,1.95,0.7])

@prop('elder_ledger_stand')
def ledger_stand(m,lod=False):
    m.cyl(0,0,0,0.3,0.09,C['wood_d'],8); m.box(0,0.09,0,0.11,0.95,0.11,C['wood'])
    m.box(0,1.02,0,0.78,0.07,0.55,C['wood_l'],rz=0.0)
    m.box(-0.19,1.1,-0.02,0.36,0.035,0.48,C['cream'],ry=0.06)
    m.box(0.19,1.1,-0.02,0.36,0.035,0.48,C['cream'],ry=-0.06)
    m.box(0,1.11,-0.02,0.04,0.04,0.48,C['wood_d'])
    if not lod:
        for i in range(3): m.box(-0.19,1.13,-0.16+i*0.14,0.28,0.012,0.035,C['iron'])
        candle(m,0.5,0.95,-0.25); books_row(m,-0.65,0.02,0.25,3,0.06)
    return dict(anchors={'anchor_ledger':[0,1.15,0],'anchor_candle':[0.5,1.18,-0.25]},dims=[1.3,1.3,0.8])


def room():
    m=Mesh()
    # plank floor
    for i in range(14):
        z=-3.25+i*0.5
        m.box(0,-0.1,z,9.0,0.1,0.48,C['wood_l'] if i%2 else (0.62,0.48,0.32))
        for j in range(4): m.box(-3.4+j*2.2+(i%2)*0.7,0.002,z,0.04,0.012,0.46,C['wood_d'])
    # back wall (z=+3.4) plaster + timber, window with glow panes
    for _i in range(6): m.box(-3.75+_i*1.5,0,3.45,1.52,3.4,0.22,C['plaster'])
    m.box(0,0,3.32,9.0,0.55,0.06,C['stone'])
    for x in (-4.2,-2.1,0,2.1,4.2): m.box(x,0,3.3,0.2,3.4,0.1,C['wood_d'])
    m.box(0,3.15,3.3,9.0,0.22,0.1,C['wood_d']); m.box(0,1.55,3.3,9.0,0.16,0.08,C['wood_d'])
    for wx in (-3.15,3.15):
        m.box(wx,1.75,3.28,1.15,1.25,0.08,C['wood_d'])
        m.box(wx,1.82,3.24,0.95,1.08,0.05,C['glow'])
        m.box(wx,1.82,3.2,0.07,1.08,0.04,C['wood_d']); m.box(wx,2.32,3.2,0.95,0.07,0.04,C['wood_d'])
        m.box(wx-0.72,1.78,3.22,0.28,1.2,0.06,C['fabric']); m.box(wx+0.72,1.78,3.22,0.28,1.2,0.06,C['fabric'])
    # left wall partial
    for _i in range(5): m.box(-4.55,0,-2.8+_i*1.4,0.22,3.4,1.42,C['plaster_d'])
    for z in (-2.6,-0.6,1.4,3.2): m.box(-4.4,0,z,0.1,3.4,0.2,C['wood_d'])
    m.box(-4.4,3.15,0,0.1,0.22,7.0,C['wood_d'])
    # ceiling beams (no ceiling slab, keeps light/read)
    for x in (-2.6,2.6): m.box(x,3.38,1.6,0.18,0.16,3.6,C['wood_d'])
    # hanging lanterns from beams
    for x,z in [(-2.6,0.4),(2.6,1.2)]:
        m.box(x,2.72,z,0.04,0.6,0.04,C['iron']); m.box(x,2.38,z,0.3,0.36,0.3,C['glow'])
        m.cone(x,2.74,z,0.3,0.2,C['roof'],4)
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
    gltf={"asset":{"version":"2.0","generator":"m2_elder1.py Python low-poly vertex-colour"},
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
ZOOM=[1.55]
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
            px=(0.5+sx*ZOOM[0])*W; py=(0.5-sy*ZOOM[0]*W/H)*H
            # project verts
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*ZOOM[0])*W,(0.5-(r@up)/d*ZOOM[0]*W/H)*H))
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
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True)
    built[name]=m
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors'])
    print(name,tris,lod_tris,info['dims'])
# dense furnished room: hearth centre-back, table centre, bed left, desk/shelf right, counter front-right
scene=[(room(),0,0,0,1),
 (built['elder_hearth'],-0.45,2.8,0,0.92),
 (built['elder_rug'],-0.3,-0.4,0.06,1),
 (built['elder_tea_table'],-0.3,-0.4,0.06,1),
 (built['elder_chair'],-1.05,-1.25,3.0,1),(built['elder_chair'],0.45,-1.3,3.25,1),
 (built['elder_chair'],-1.15,0.5,0.15,1),(built['elder_chair'],0.55,0.45,-0.1,1),
 (built['elder_bed'],-3.65,-0.55,1.57,0.95),
 (built['elder_ingredient_cabinet'],-3.85,2.55,0.35,0.9),
 (built['elder_archive_shelf'],3.75,2.95,0,0.95),
 (built['elder_writing_desk'],2.45,2.85,0,0.95),(built['elder_chair'],2.45,2.0,3.14,1),
 (built['elder_map_table'],3.15,-0.85,-0.35,0.95),
 (built['elder_herb_rack'],-2.55,2.9,0,0.9),
 (built['elder_storage'],-3.6,-3.0,0.4,0.95),
 (built['elder_lamp_stand'],1.7,1.2,0,0.9),
 (built['elder_map_case'],1.15,2.95,0.1,0.95),
 (built['elder_star_chart_wall'],1.15,3.12,0,0.85),
 (built['elder_rug'],2.6,-2.7,0.2,0.7),
 (built['elder_chair'],3.9,-2.9,2.6,1),
 (built['elder_storage'],4.05,0.6,1.2,0.8),
 (built['elder_globe_armillary'],-1.85,1.15,0.3,0.95),
 (built['elder_staff_stand'],4.15,1.55,-0.4,0.9),
 (built['elder_ledger_stand'],1.55,-1.65,0.25,0.95),
 (built['elder_archive_shelf'],-4.05,1.15,1.35,0.85)]
ZOOM[0]=1.92
render(scene,480,270,False,os.path.join(OUT,"insitu_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"insitu_480x270_night.png"))
# preview sheet items, 4 cols
ZOOM[0]=1.55
sheet=Image.new("RGB",(1280,900),(146,152,146))
names=list(PROPS)
for i,n in enumerate(names):
    fl=Mesh(); fl.box(0,-0.08,0,3.2,0.08,2.6,C['wood_l']); fl.box(0,0,1.22,3.2,2.6,0.15,C['plaster'])
    img=render([(fl,0,0,0,1),(built[n],0,0,0.45,1.25)],320,240)
    x,y=(i%4)*320,(i//4)*180
    sheet.paste(img.crop((0,30,320,210)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
anchors={n:r["anchors"] for n,r in results.items()}
json.dump(anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
print("total tris",sum(r["tris"] for r in results.values()),"items",len(results))
print("done")
