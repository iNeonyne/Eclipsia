#!/usr/bin/env python3
"""M2 Briarford alley/backlane (Ch1) - Robert-K 3D pixel, muted Cainos, vertex colours.
Python low-poly, scaffold adapted from m2_briarstreet2.py (disclosed; not Marmor/Blender).
Metres +Y base y=0 facing -Z. GLB visual+LOD1+COL+anchors. Candidate only, in-engine NOT RUN."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2briaralley1"); os.makedirs(OUT, exist_ok=True)
random.seed(191)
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

    def disc(s,x,y,z,rx,rz,col,seg=9,ry=0.0):
        # irregular flat organic patch (top fan), jittered radii - no grid/checker
        pts=[]
        for k in range(seg):
            a=2*math.pi*k/seg; jr=0.78+0.38*random.random()
            px,pz=rx*jr*math.cos(a),rz*jr*math.sin(a)
            if ry: px,pz=px*math.cos(ry)-pz*math.sin(ry),px*math.sin(ry)+pz*math.cos(ry)
            pts.append((x+px,y,z+pz))
        for k in range(seg):
            f=0.94+0.1*random.random()
            s.tri((x,y,z),pts[k],pts[(k+1)%seg],tuple(min(1,v*f) for v in col))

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

def win_side(m,x,y,z,lit=True,s=1.0,shutter=None):
    m.box(x,y,z,0.62*s,0.85*s,0.08,C['wood_d'])
    m.box(x,y+0.06*s,z-0.03,0.48*s,0.72*s,0.05,C['glow'] if lit else C['water'])
    m.box(x,y+0.06*s,z-0.06,0.05,0.72*s,0.03,C['wood_d'])
    m.box(x,y+0.4*s,z-0.06,0.48*s,0.05,0.03,C['wood_d'])
    m.box(x,y-0.07*s,z-0.05,0.74*s,0.09*s,0.16,C['wood_l'])
    if shutter:
        m.box(x-0.48*s,y+0.02,z-0.02,0.3*s,0.8*s,0.05,shutter)
        m.box(x+0.48*s,y+0.02,z-0.02,0.3*s,0.8*s,0.05,shutter)
    m.box(x,y-0.24*s,z-0.13,0.66*s,0.16*s,0.2,C['wood'])
    for i in range(4):
        m.ball(x-0.24*s+i*0.16*s,y-0.04*s,z-0.15,0.09*s,[C['flower_r'],C['flower_y'],C['leaf']][i%3],6,4)

def vine(m,x,z,h=3.0,seed=0):
    # climbing vine on front face (z const), tapered stem segments + faceted leaf blobs
    px=x
    for i in range(7):
        y=i*h/7; px=x+0.16*math.sin(i*1.3+seed)
        m.cyl(px,y,z,0.035,h/7+0.05,C['wood_d'],5,rz=0.18*math.cos(i+seed))
        m.ball(px+0.14*((i%2)*2-1),y+0.22,z-0.1,0.2,C['leaf'] if i%2 else C['leaf_d'],7,4,sy=0.8)
        if i%3==1: m.ball(px-0.12,y+0.3,z-0.16,0.09,C['flower_r'],6,4)

def side_house(m,wall,roofc,doorc,lod=False,tall=False,lean=False):
    w,d,wh=6.4,3.4,(4.4 if tall else 3.4)
    m.box(0,0,0,w+0.25,0.6,d+0.25,C['stone_d'])
    if not lod:
        for i in range(11):
            m.box(-w/2+0.32+i*0.58,0.1,-d/2-0.14,0.5,0.4,0.05,C['stone_l'] if i%2 else C['stone'])
    m.box(0,0.55,0,w,wh,d,wall)
    # timber framing front (alley face) + back + ends: no blank angle
    for zz in (-d/2-0.03,d/2+0.03):
        for sx in (-w/2+0.1,-w/6,w/6,w/2-0.1):
            m.box(sx,0.55,zz,0.17,wh,0.07,C['wood_d'])
        for yy in (0.6,0.55+wh*0.5,0.55+wh-0.16):
            m.box(0,yy,zz,w,0.17,0.07,C['wood_d'])
    if not lod:
        m.box(-w*0.33,0.55+wh*0.25,-d/2-0.04,0.14,wh*0.5,0.06,C['wood'],rz=0.55)
        m.box(w*0.33,0.55+wh*0.25,-d/2-0.04,0.14,wh*0.5,0.06,C['wood'],rz=-0.55)
    # roof: prism ridge along X, overhang toward alley, shingle rows both slopes
    rh=1.55
    m.prism(0,0.55+wh,0,w+0.6,rh,d+0.9,roofc)
    if not lod:
        for r in range(5):
            t=r/5; y=0.55+wh+rh*t; zz=-(d+0.9)/2*(1-t)-0.05
            m.box(0,y,zz,w+0.65,0.09,0.36,tuple(min(1,v*(0.88+0.07*r)) for v in roofc))
            m.box(0,y,-zz,w+0.65,0.09,0.36,tuple(min(1,v*(0.82+0.07*r)) for v in roofc))
        m.box(0,0.55+wh+rh-0.03,0,w+0.68,0.13,0.3,C['wood_d'])
        # gutter + downpipe on alley face
        m.cyl(0,0.5+wh,-d/2-0.42,0.07,w+0.4,C['iron'],6,rz=math.pi/2)
        m.cyl(w/2-0.35,0.1,-d/2-0.42,0.055,0.45+wh,C['iron'],6)
    # chimney
    cx=-w*0.3
    m.box(cx,0.55+wh+rh*0.4,0.25,0.55,1.5,0.55,C['stone'])
    m.box(cx,0.55+wh+rh*0.4+1.45,0.25,0.72,0.16,0.72,C['stone_d'])
    # side door (backlane door) with step, lantern, boot scraper
    dx=w*0.28
    m.box(dx,0.55,-d/2-0.05,0.95,1.95,0.1,C['wood_d'])
    m.box(dx,0.61,-d/2-0.09,0.78,1.82,0.07,doorc)
    for yy in (1.0,1.6,2.2): m.box(dx,yy,-d/2-0.13,0.8,0.11,0.04,C['iron'])
    m.ball(dx+0.28,1.55,-d/2-0.16,0.06,C['gold'],6,4)
    m.box(dx,0,-d/2-0.45,1.35,0.16,0.7,C['stone_l'])
    m.box(dx,0.16,-d/2-0.32,1.1,0.14,0.45,C['stone'])
    m.box(dx-0.75,2.15,-d/2-0.28,0.2,0.28,0.2,C['glow'])
    m.cone(dx-0.75,2.43,-d/2-0.28,0.2,0.16,C['iron'],4)
    m.box(dx-0.75,2.52,-d/2-0.14,0.06,0.06,0.34,C['iron'])
    # windows: ground small + upper row, varied lit/shutters
    win_side(m,-w*0.3,1.35,-d/2-0.04,True,0.92,C['door_g'])
    win_side(m,-w*0.32,0.55+wh-1.3,-d/2-0.04,True,1.0,None)
    win_side(m,0.1,0.55+wh-1.3,-d/2-0.04,False,1.0,C['fabric_b'])
    win_side(m,w*0.34,0.55+wh-1.3,-d/2-0.04,True,0.92,None)
    # end walls (+-X): timber + lit window + flower box, never blank
    for sx in (-w/2-0.04,w/2+0.04):
        sgn=1 if sx>0 else -1
        for zz in (-d*0.28,d*0.28):
            m.box(sx,0.55,zz,0.07,wh,0.16,C['wood_d'])
        for yy in (0.6,0.55+wh*0.5,0.55+wh-0.16):
            m.box(sx,yy,0,0.07,0.17,d,C['wood_d'])
        m.box(sx,1.45,0,0.08,0.85,0.62,C['wood_d'])
        m.box(sx+sgn*0.04,1.52,0,0.05,0.72,0.48,C['glow'])
        m.box(sx+sgn*0.07,1.52,0,0.03,0.72,0.05,C['wood_d'])
        m.box(sx+sgn*0.1,1.3,0,0.18,0.16,0.66,C['wood'])
        for i in range(3):
            m.ball(sx+sgn*0.14,1.52,-0.2+i*0.2,0.09,[C['flower_r'],C['leaf'],C['flower_y']][i],6,4)
        if wh>3.8:
            m.box(sx,0.55+wh-1.35,0.2,0.08,0.8,0.58,C['wood_d'])
            m.box(sx+sgn*0.04,0.55+wh-1.28,0.2,0.05,0.66,0.44,C['water'])
    # back windows
    for bx in (-w*0.28,w*0.28):
        m.box(bx,1.5,d/2+0.05,0.62,0.85,0.08,C['wood_d'])
        m.box(bx,1.57,d/2+0.09,0.48,0.72,0.05,C['glow'])
    if not lod:
        vine(m,-w/2+0.45,-d/2-0.1,wh*0.85,1.0)
        vine(m,w*0.05,-d/2-0.1,wh*0.6,3.0)
        # hanging herb bundles + pots by door
        for i in range(3):
            m.cone(dx+0.85,1.9-i*0.02,-d/2-0.18,0.13,0.42,C['leaf_d'] if i%2 else C['leaf'],6)
        for i,px in enumerate((dx-1.15,dx+1.2)):
            m.cyl(px,0,-d/2-0.45,0.2,0.34,C['roof_r'],7,r2=0.15)
            m.ball(px,0.5,-d/2-0.45,0.26,C['leaf'],7,4,sy=0.8)
            m.ball(px+0.12,0.68,-d/2-0.5,0.09,C['flower_y'] if i else C['flower_r'],6,4)
    if lean and not lod:
        lx=-w/2-0.7
        m.box(lx,0,0.1,1.3,1.65,2.3,C['wood'])
        m.box(lx,1.68,0.1,1.55,0.12,2.55,roofc)
        for r in range(3):
            for i in range(4):
                m.cyl(lx-0.42+i*0.28,0.16+r*0.33,-1.0,0.13,0.65,C['wood_l'] if (i+r)%2 else C['wood'],7,rx=math.pi/2)
    return 0.55+wh+rh

@prop('alley_house_left')
def h_left(m,lod=False):
    top=side_house(m,C['plaster'],C['roof_r'],C['door_g'],lod,tall=False,lean=True)
    return dict(anchors={'anchor_door':[1.79,1.5,-2.2],'anchor_lantern':[1.04,2.3,-2.0],
                         'anchor_chimney_smoke':[-1.92,top+1.2,0.25]},dims=[8.4,top+1.4,5.2])
@prop('alley_house_right')
def h_right(m,lod=False):
    top=side_house(m,C['plaster2'],C['roof_b'],C['door_b'],lod,tall=True)
    return dict(anchors={'anchor_door':[1.79,1.5,-2.2],'anchor_lantern':[1.04,2.3,-2.0],
                         'anchor_chimney_smoke':[-1.92,top+1.2,0.25]},dims=[7.1,top+1.4,5.2])
@prop('alley_house_far')
def h_far(m,lod=False):
    top=side_house(m,C['plaster3'],C['roof_t'],C['door_r'],lod,tall=False)
    return dict(anchors={'anchor_door':[1.79,1.5,-2.2],'anchor_chimney_smoke':[-1.92,top+1.2,0.25]},
                dims=[7.1,top+1.4,5.2])

@prop('alley_ground')
def ground(m,lod=False):
    # organic narrow lane running along Z with gentle bend; cobble centre, dirt edges,
    # grass/moss margins, puddle discs, drain channel stones. No checker/slab.
    m.box(0,-0.14,0,15,0.14,27,(0.42,0.44,0.15))
    greens=[(0.45,0.46,0.13),(0.41,0.45,0.15),(0.48,0.48,0.16),(0.38,0.43,0.14)]
    dirt_c=[C['dirt'],(0.52,0.43,0.29),(0.45,0.38,0.26)]
    lane=lambda z: 0.85*math.sin(z*0.16)
    for i in range(80 if lod else 210):
        x=random.uniform(-7,7); z=random.uniform(-13,13)
        if abs(x-lane(z))<1.75: continue
        col=random.choice(greens) if random.random()<0.88 else random.choice(dirt_c)
        m.disc(x,0.012+0.004*(i%5),z,random.uniform(0.8,2.0),random.uniform(0.6,1.4),col,
               seg=random.choice([7,8,9,10]),ry=random.uniform(0,3.14))
    for i in range(72):  # dirt ribbon under lane
        z=-13+i*0.37; cx=lane(z)
        m.disc(cx+random.uniform(-0.1,0.1),0.03,z,random.uniform(1.55,1.85),random.uniform(0.65,0.9),
               random.choice(dirt_c),seg=9,ry=random.uniform(-0.2,0.2))
    stones=[C['stone'],C['stone_l'],C['stone_d'],(0.58,0.55,0.48),(0.5,0.48,0.42)]
    for i in range(64):
        z=-12.8+i*0.41+random.uniform(-0.07,0.07); cx=lane(z)
        for k in range(4):
            if lod and (i+k)%2: continue
            if random.random()<0.1: continue
            m.cyl(cx-0.95+k*0.63+random.uniform(-0.12,0.12),0.035,z+random.uniform(-0.1,0.1),
                  random.uniform(0.2,0.32),0.085,random.choice(stones),random.choice([6,7,8]))
    # edge stones + drain channel along one side
    for i in range(40):
        z=-12.5+i*0.65; cx=lane(z)
        for sgn in (-1,1):
            if random.random()<0.15: continue
            m.rock(cx+sgn*1.55,0.0,z+random.uniform(-0.15,0.15),random.uniform(0.16,0.28),C['stone_d'])
    # puddles (flat organic discs, lighter water) + ripple rings as thin discs
    for px,pz,pr in [(-0.5,-6.5,0.85),(0.7,-1.5,0.65),(-0.3,4.2,0.95),(0.4,9.0,0.7)]:
        m.disc(lane(pz)+px,0.095,pz,pr,pr*0.62,C['water'],seg=10,ry=random.uniform(0,3))
        m.disc(lane(pz)+px,0.105,pz,pr*0.55,pr*0.34,(0.42,0.58,0.60),seg=9,ry=random.uniform(0,3))
    if not lod:
        for i in range(150):
            x=random.uniform(-7,7); z=random.uniform(-13,13)
            if abs(x-lane(z))<1.85: continue
            m.cone(x,0.02,z,random.uniform(0.11,0.19),random.uniform(0.24,0.4),
                   C['leaf'] if i%3 else C['moss'],5)
            if i%7==0: m.ball(x,0.32,z,0.085,[C['flower_r'],C['flower_y'],C['cream']][i%3],6,4)
        for i in range(24):
            x=random.uniform(-6.5,6.5); z=random.uniform(-12.5,12.5)
            if abs(x-lane(z))<1.7: continue
            m.rock(x,0.0,z,random.uniform(0.1,0.22),C['stone'])
    return dict(anchors={'anchor_lane_centre':[0,0.1,0],'anchor_puddle':[-0.3,0.12,4.2]},dims=[15,0.4,27])

@prop('alley_laundry_line')
def laundry(m,lod=False):
    # line spanning alley (X), sagging segments, cloth pieces tapered/waved, pins
    pts=[]
    for i in range(9):
        t=i/8; x=-2.6+t*5.2; y=3.55-0.42*math.sin(math.pi*t)
        pts.append((x,y,0))
    for i in range(8):
        x0,y0,_=pts[i]; x1,y1,_=pts[i+1]
        m.box((x0+x1)/2,(y0+y1)/2,0,0.68,0.035,0.035,C['rope'],rz=math.atan2(y1-y0,x1-x0))
    cloths=[(-1.9,0.85,1.05,C['cream']),(-0.85,0.62,0.8,C['fabric_b']),(0.05,0.95,1.15,C['cloth_w']),
            (1.05,0.6,0.75,C['fabric']),(1.85,0.8,0.95,C['fabric_g'])]
    for cx,w,h,col in cloths:
        t=(cx+2.6)/5.2; top=3.55-0.42*math.sin(math.pi*t)
        # two tapered panels with slight wave (rz offsets), hem strip
        m.box(cx-w*0.24,top-h,0.02,w*0.52,h,0.04,col,rz=0.05)
        m.box(cx+w*0.24,top-h+0.05,-0.02,w*0.52,h-0.1,0.04,tuple(min(1,v*0.92) for v in col),rz=-0.06)
        m.box(cx,top-h,0,w,0.07,0.05,tuple(min(1,v*0.85) for v in col))
        for px in (cx-w*0.38,cx+w*0.38):
            m.box(px,top-0.02,0,0.05,0.14,0.06,C['wood_l'])
    if not lod:
        # second shorter line behind, small items
        for i in range(6):
            t=i/5; m.box(-2.2+t*4.4,3.95-0.3*math.sin(math.pi*t),1.15,0.92,0.03,0.03,C['rope'],
                        rz=0.12*math.cos(math.pi*t))
        for cx,col in [(-1.4,C['fabric']),(-0.3,C['cream']),(0.8,C['fabric_b']),(1.7,C['hay'])]:
            t=(cx+2.2)/4.4; top=3.95-0.3*math.sin(math.pi*t)
            m.box(cx,top-0.55,1.15,0.55,0.55,0.04,col,rz=0.04)
    return dict(anchors={'anchor_line_left':[-2.6,3.55,0],'anchor_line_right':[2.6,3.55,0],
                         'anchor_cloth_centre':[0.05,2.6,0]},dims=[5.4,4.1,1.6])

@prop('alley_lantern_string')
def lanterns(m,lod=False):
    pts=[]
    for i in range(9):
        t=i/8; pts.append((-2.6+t*5.2,3.3-0.5*math.sin(math.pi*t),0))
    for i in range(8):
        x0,y0,_=pts[i]; x1,y1,_=pts[i+1]
        m.box((x0+x1)/2,(y0+y1)/2,0,0.68,0.03,0.03,C['iron'],rz=math.atan2(y1-y0,x1-x0))
    for i in range(1,8):
        x,y,_=pts[i]
        m.box(x,y-0.16,0,0.04,0.16,0.04,C['iron'])
        m.box(x,y-0.48,0,0.3,0.36,0.3,C['glow'])
        m.cone(x,y-0.1,0,0.3,0.18,C['roof_r'],4)
        for sx,sz in [(-0.15,-0.15),(0.15,-0.15),(-0.15,0.15),(0.15,0.15)]:
            m.box(x+sx,y-0.5,sz,0.045,0.4,0.045,C['iron'])
    return dict(anchors={'anchor_lantern_mid':[0,2.55,0]},dims=[5.4,3.6,0.7])

@prop('alley_crates_barrels')
def crates(m,lod=False):
    crate(m,-0.6,0,0,0.72,0.14); crate(m,0.3,0,0.2,0.62,-0.22); crate(m,-0.4,0.72,0.05,0.55,0.42)
    barrel(m,1.0,-0.25,1.0); barrel(m,1.6,0.35,0.88); barrel(m,-1.35,0.4,0.92)
    if not lod:
        m.ball(-0.4,1.42,0.05,0.3,C['sack'],8,5,sy=0.8)
        m.cyl(1.0,0.88,-0.25,0.2,0.06,C['wood_l'],8)
        for i in range(3): m.ball(0.85+i*0.16,0.98,-0.25,0.09,C['flower_r'],6,4)
        # leaning planks + broom
        m.box(-1.15,0,-0.55,0.32,1.7,0.05,C['wood_l'],rz=0.28)
        m.box(-0.85,0,-0.6,0.28,1.5,0.05,C['wood'],rz=0.22)
        m.cyl(1.85,0,-0.5,0.035,1.35,C['wood_d'],6,rz=-0.2)
        m.cone(1.98,0,-0.5,0.16,0.4,C['hay'],7)
    return dict(anchors={},dims=[3.6,1.9,1.7])

@prop('alley_fence_gate')
def fence_gate(m,lod=False):
    for i in range(6):
        x=-2.4+i*0.72
        if i in (2,3): continue
        m.box(x,0,0,0.13,1.1,0.13,C['wood_d'],rz=random.uniform(-0.03,0.03))
        m.cone(x,1.1,0,0.11,0.16,C['wood_d'],4)
    for yy in (0.45,0.86):
        m.box(-1.75,yy,0.05,1.9,0.11,0.06,C['wood'])
        m.box(1.55,yy,0.05,1.7,0.11,0.06,C['wood'])
    # ajar gate in gap
    gx,gry=-0.55,0.55
    for i in range(4):
        lx=i*0.34
        px=gx+lx*math.cos(gry); pz=-lx*math.sin(gry)
        m.box(px,0.08,pz,0.26,0.95,0.05,C['wood_l'],ry=gry)
    m.box(gx+0.5*math.cos(gry),0.62,-0.5*math.sin(gry),1.35,0.1,0.06,C['wood_d'],ry=gry)
    m.ball(gx+1.15*math.cos(gry),0.62,-1.15*math.sin(gry),0.06,C['iron'],6,4)
    if not lod:
        for i in range(5):
            m.ball(-2.2+i*1.1,0.32,-0.3,0.3,C['leaf_d'] if i%2 else C['leaf'],7,4,sy=0.75)
            if i%2==0: m.ball(-2.2+i*1.1,0.56,-0.38,0.1,C['flower_r'],6,4)
        m.rock(2.5,0,0.3,0.3,C['stone'])
    return dict(anchors={'anchor_gate':[-0.2,0.6,-0.3]},dims=[5.4,1.4,1.2])

@prop('alley_vine_trellis')
def trellis(m,lod=False):
    for sx in (-1.1,1.1): m.box(sx,0,0,0.12,2.5,0.12,C['wood_d'])
    m.box(0,2.42,0,2.5,0.12,0.12,C['wood_d'])
    for i in range(5):
        x=-0.88+i*0.44
        m.box(x,0.15,0.03,0.06,2.2,0.05,C['wood'],rz=0.1 if i%2 else -0.1)
    for yy in (0.6,1.25,1.9): m.box(0,yy,-0.03,2.3,0.07,0.05,C['wood'])
    if not lod:
        for i in range(14):
            x=-1.05+ (i%5)*0.52+random.uniform(-0.12,0.12)
            y=0.45+(i//5)*0.75+random.uniform(-0.1,0.15)
            m.ball(x,y,-0.14,random.uniform(0.2,0.32),C['leaf'] if i%2 else C['leaf_d'],7,4,sy=0.85)
            if i%3==0: m.ball(x+0.15,y+0.18,-0.26,0.09,C['flower_r'],6,4)
        for px in (-1.35,1.35):
            m.cyl(px,0,-0.3,0.22,0.38,C['roof_r'],7,r2=0.16)
            m.ball(px,0.55,-0.3,0.28,C['leaf'],7,4,sy=0.8)
    return dict(anchors={'anchor_trellis_top':[0,2.55,0]},dims=[3.1,2.7,0.9])

@prop('alley_arch_steps')
def arch(m,lod=False):
    # stone arch glimpse at alley end: two pillars, voussoir arc blocks, steps up through,
    # lit opening beyond (glow panel set back), lanterns, vines
    for sx in (-1.55,1.55):
        m.box(sx,0,0,0.85,3.1,0.9,C['stone_d'])
        if not lod:
            for r in range(5):
                m.box(sx+(0.06 if r%2 else -0.06),0.25+r*0.58,-0.47,0.7,0.48,0.06,
                      C['stone_l'] if r%2 else C['stone'])
        m.box(sx,3.1,0,1.0,0.28,1.05,C['stone_l'])
        m.ball(sx,3.55,0,0.24,C['stone'],7,4)
    # arc: blocks along semicircle
    for i in range(9):
        a=math.pi*i/8; x=1.55*math.cos(a); y=3.25+1.25*math.sin(a)
        m.box(x,y,0,0.62,0.55,0.9,C['stone_l'] if i%2 else C['stone'],rz=a-math.pi/2)
    m.box(0,4.62,0,0.5,0.7,0.95,C['stone_d'])  # keystone
    # wall stubs above/beside arch (house wall glimpse, not blank: timber + window)
    m.box(0,4.95,0.15,4.6,0.9,0.7,C['plaster'])
    for sx in (-2.0,-0.7,0.7,2.0): m.box(sx,4.95,-0.22,0.15,0.9,0.06,C['wood_d'])
    m.prism(0,5.4,0.15,5.0,1.0,1.5,C['roof_r'])
    # steps up through arch + worn centre
    for i in range(4):
        m.box(0,i*0.17,0.9-i*0.55,2.3-i*0.12,0.17,0.6,C['stone_l'] if i%2 else C['stone'])
    m.disc(0,0.72,-1.3,1.0,0.8,C['dirt'],seg=9)
    # beyond: warm glow doorway glimpse + silhouette pots (set back, no blank)
    m.box(-0.35,0.7,-2.6,1.05,2.35,0.15,(0.85,0.58,0.30))
    m.box(-0.35,0.7,-2.5,0.07,2.35,0.06,C['wood_d'])
    m.box(-0.35,1.85,-2.5,1.05,0.07,0.06,C['wood_d'])
    m.box(0.55,0.7,-2.65,0.75,2.35,0.12,C['plaster_d'])
    m.box(0.55,1.7,-2.56,0.5,0.65,0.06,C['glow'])
    m.box(0.55,1.7,-2.52,0.05,0.65,0.04,C['wood_d'])
    m.box(-1.25,0.7,-2.2,0.55,1.4,0.5,C['wood_d'])
    barrel(m,1.3,-2.1,0.9,0.7)
    if not lod:
        for sx in (-1.55,1.55):
            m.box(sx,2.55,-0.62,0.22,0.3,0.22,C['glow'])
            m.cone(sx,2.85,-0.62,0.22,0.17,C['iron'],4)
        vine(m,-2.05,-0.5,3.0,2.0); vine(m,2.05,-0.5,2.4,5.0)
        m.rock(-2.3,0,-0.7,0.34,C['stone']); m.ball(2.35,0.3,-0.6,0.36,C['leaf'],7,4,sy=0.75)
    return dict(anchors={'anchor_arch_centre':[0,2.2,0],'anchor_lantern_l':[-1.55,2.7,-0.62],
                         'anchor_lantern_r':[1.55,2.7,-0.62]},dims=[5.2,6.6,4.2])

@prop('alley_woodpile_pots')
def woodpile(m,lod=False):
    m.box(0,0,0.35,2.2,1.5,0.12,C['wood_d'])
    for r in range(4):
        for i in range(6):
            m.cyl(-0.85+i*0.34,0.16+r*0.33,-0.05,0.15,0.75,
                  C['wood_l'] if (i+r)%2 else C['wood'],7,rx=math.pi/2)
    m.box(0,1.62,0,2.45,0.1,1.15,C['roof_b'],rz=0.04)
    if not lod:
        for i,px in enumerate((-1.55,1.5,1.95)):
            m.cyl(px,0,-0.35,0.21,0.38,C['roof_r'],7,r2=0.15)
            m.ball(px,0.56,-0.35,0.27,C['leaf'] if i%2 else C['leaf_d'],7,4,sy=0.8)
            m.ball(px+0.13,0.74,-0.42,0.09,[C['flower_r'],C['flower_y'],C['cream']][i],6,4)
        crate(m,-1.7,0,0.35,0.55,0.3); m.ball(-1.7,0.72,0.35,0.26,C['sack'],7,4,sy=0.8)
        # cat-sized basket + cushion (backlane life, no figure claim)
        m.cyl(0.9,0,-0.75,0.34,0.22,C['rope'],8,r2=0.28)
        m.cyl(0.9,0.2,-0.75,0.28,0.1,C['fabric'],8)
    return dict(anchors={},dims=[4.4,1.9,1.8])

@prop('alley_wall_lamp')
def wall_lamp(m,lod=False):
    m.box(0,2.6,0.28,0.14,1.1,0.1,C['iron'])          # wall plate (against +Z wall)
    m.box(0,3.12,-0.05,0.07,0.07,0.75,C['iron'])      # bracket arm toward -Z
    m.box(0,2.82,-0.38,0.05,0.3,0.05,C['iron'],rz=0.0)
    m.box(0,2.28,-0.42,0.42,0.52,0.42,C['glow'])
    for sx,sz in [(-0.21,-0.63),(0.21,-0.63),(-0.21,-0.21),(0.21,-0.21)]:
        m.box(sx,2.24,sz,0.06,0.6,0.06,C['iron'])
    m.cone(0,2.82,-0.42,0.44,0.34,C['roof_r'],4)
    m.ball(0,3.24,-0.42,0.08,C['gold'],6,4)
    if not lod:
        m.box(0.42,1.95,0.1,0.05,0.45,0.05,C['iron'])
        m.box(0.42,1.55,0.1,0.52,0.42,0.06,C['wood_l'])  # hanging sign plaque
        m.ball(0.42,1.78,0.05,0.13,C['gold'],7,4)
    return dict(anchors={'anchor_lantern':[0,2.55,-0.42]},dims=[1.3,3.4,1.1])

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
    gltf={"asset":{"version":"2.0","generator":"m2_briaralley1.py Python low-poly vertex-colour"},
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
# Composition: narrow alley receding to arch; house side walls L/R (fronts to lane),
# overhead laundry + lanterns, low foreground props only, no blank foreground blocker.
H=math.pi/2
scene=[(built['alley_ground'],0,0,0,1),
 (built['alley_house_left'],-5.4,-6.2,H,1),
 (built['alley_house_right'],5.4,-3.4,-H,1),
 (built['alley_house_far'],-5.4,1.2,H,1),
 (built['alley_house_left'],5.4,3.8,-H,0.96),
 (built['alley_house_right'],-5.5,8.2,H,0.94),
 (built['alley_arch_steps'],0.4,11.6,0.06,1),
 (built['alley_laundry_line'],0,-2.4,0,0.9),
 (built['alley_lantern_string'],0,0.6,0,1),
 (built['alley_laundry_line'],0,6.2,0,0.92),
 (built['alley_crates_barrels'],-2.7,-8.6,0.5,1),
 (built['alley_crates_barrels'],2.8,1.9,-0.7,0.95),
 (built['alley_fence_gate'],3.1,-7.8,-H+0.08,0.95),
 (built['alley_vine_trellis'],-3.15,-1.6,H,1),
 (built['alley_vine_trellis'],3.15,6.8,-H,0.95),
 (built['alley_woodpile_pots'],-3.0,4.6,H,0.95),
 (built['alley_wall_lamp'],-3.35,-8.9,H,1),
 (built['alley_wall_lamp'],3.35,-5.9,-H,1),
 (built['alley_wall_lamp'],-3.35,2.9,H,0.95),
 (built['alley_crates_barrels'],-2.8,9.3,0.9,0.9),
 (built['alley_fence_gate'],-3.2,-10.6,H-0.06,0.9)]
_names=['alley_ground','alley_house_left','alley_house_right','alley_house_far','alley_house_left',
 'alley_house_right','alley_arch_steps','alley_laundry_line','alley_lantern_string','alley_laundry_line',
 'alley_crates_barrels','alley_crates_barrels','alley_fence_gate','alley_vine_trellis','alley_vine_trellis',
 'alley_woodpile_pots','alley_wall_lamp','alley_wall_lamp','alley_wall_lamp','alley_crates_barrels',
 'alley_fence_gate']
assert len(_names)==len(scene)
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"),campos=[2.4,5.6,-16.5],tgtpos=[-0.2,1.7,2.5],focal=1.28)
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"),campos=[2.4,5.6,-16.5],tgtpos=[-0.2,1.7,2.5],focal=1.28)
sheet=Image.new("RGB",(1280,760),(146,150,144))
names=list(PROPS)
for i,n in enumerate(names):
    if n=='alley_ground':
        img=render([(built[n],0,0,0,0.34)],320,240,campos=[4.5,6.5,-8.5],tgtpos=[0,0,0],focal=1.5)
    else:
        fl=Mesh(); fl.box(0,-0.08,0,8.5,0.08,6.0,C['grass'])
        fl.disc(0,-0.01,-1.6,3.6,1.1,C['dirt'],seg=9)
        d=results[n]['dims']; sc=min(1.1,6.2/max(d[0],1),4.8/max(d[1],1))
        img=render([(fl,0,0,0,1),(built[n],0,0,0.42,sc)],320,240,campos=[4.8,4.4,-8.2],tgtpos=[0,d[1]*sc*0.42,0],focal=1.5)
    x,y=(i%4)*320,(i//4)*253
    sheet.paste(img.crop((0,10,320,243)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r["anchors"] for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
placements=[{"item":_names[i],"x":round(s[1],2),"z":round(s[2],2),"ry":round(s[3],3),"scale":s[4]} for i,s in enumerate(scene)]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
total=sum(r["tris"] for r in results.values())
print("total tris",total,"new items",len(results),"placements",len(scene))
manifest=f"""# m2briaralley1 — Briarford alley / backlane (Chapter 1)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; scaffold adapted from m2_briarstreet2.py; not Marmor/Blender),
vertex colours flat, muted Cainos. Metres, +Y up, base y=0, facing -Z.
Each GLB: visual + `_LOD1` + `COL_` proxy + anchors.

## Contents
- {len(results)} new GLBs, {total:,} tris: 3 house side-wall variants (timber/stone base, shingle
  roof overhang + gutter/downpipe, lit windows w/ shutters+flower boxes, backlane door+step+lantern,
  climbing vines, herb bundles, pots; one lean-to wood store, one tall), organic alley ground
  (bending cobble lane on dirt ribbon, edge stones, puddle discs, moss/grass margins — no checker/slab),
  laundry line (sagging rope, waved cloth panels, pins, second line), lantern string (7 lit lanterns),
  crates/barrels cluster (+planks/broom), fence with ajar gate, vine trellis, stone arch + steps with
  lit doorway glimpse beyond, woodpile+pots+basket, wall lamp with hanging sign.
- anchors.json / stats.json / scene_placements.json ({len(scene)} named placements: side houses L/R
  fronts to lane, arch at far end, laundry/lanterns overhead, low foreground props only,
  no blank foreground blockers).
- Proof: proof_scene_480x270_day.png + _night.png (in-scene down the alley), preview_sheet.png.
  Source m2_briaralley1.py beside meshes.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 8 · silhouette/read 8 · palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; cloth/vines/shingles are stepped
  boxes/blobs, laundry is baked pose (no cloth sim claim, anchors only for sway).
- Painter-sort software proof, composite glow, night is a grade + lit windows/lanterns, not engine light.
- COL single box per prop (arch COL blocks its opening — needs split COL in integration),
  LOD1 detail-omission; collision/Y-sort/LOD switching untested.
- Puddles opaque flat discs, no reflection/flow; arch glow doorway is a flat panel glimpse.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
import shutil
shutil.copyfile(os.path.join(WS,"m2_briaralley1.py"),os.path.join(OUT,"m2_briaralley1.py"))
zp=os.path.join(OUT,"m2briaralley1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for fn_ in sorted(os.listdir(OUT)):
        if fn_!="m2briaralley1.zip": z.write(os.path.join(OUT,fn_),fn_)
with zipfile.ZipFile(zp) as z:
    print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn_ in sorted(os.listdir(OUT)):
    if fn_.endswith(".glb"):
        d=open(os.path.join(OUT,fn_),'rb').read()
        assert d[:4]==b'glTF', fn_
        n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n])
        print("glb ok",fn_,[x.get('name') for x in j['nodes']][:3])
print("DONE")
