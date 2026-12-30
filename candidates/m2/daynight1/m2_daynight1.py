#!/usr/bin/env python3
"""M2 Briarford day/night kit — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Python low-poly (Marmor not CLI-drivable here; no Blender per owner rule).
Metres, +Y up, base y=0, facing -Z. GLB: visual mesh + LOD1 mesh + COL box + anchors.
Candidate only. Robert-K pipeline / in-engine NOT RUN; proof is local software raster."""
import json, math, struct, os, random, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2daynight1"); os.makedirs(OUT, exist_ok=True)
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
C.update(dict(glow_warm=(1.0,0.74,0.38),glow_soft=(1.0,0.84,0.55),glow_cool=(0.75,0.85,0.95),
 flame=(1.0,0.55,0.18),flame_core=(1.0,0.85,0.45),paper_r=(0.72,0.42,0.32),paper_y=(0.85,0.68,0.38),
 paper_t=(0.45,0.62,0.58),glass_dark=(0.22,0.30,0.38)))
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco

def lantern_body(m,x,y,z,s=1.0,col=None):
    col=col or C['glow_warm']
    m.box(x,y,z,0.34*s,0.44*s,0.34*s,col)
    for sx,sz in [(-0.17,-0.17),(0.17,-0.17),(-0.17,0.17),(0.17,0.17)]:
        m.box(x+sx*s,y-0.03*s,z+sz*s,0.055*s,0.5*s,0.055*s,C['iron'])
    m.box(x,y-0.06*s,z,0.42*s,0.06*s,0.42*s,C['iron'])
    m.cone(x,y+0.44*s,z,0.34*s,0.26*s,C['roof_r'],4)
    m.ball(x,y+0.76*s,z,0.06*s,C['gold'],6,4)
    if s>0.8:  # mullion cross on front
        m.box(x,y+0.02*s,z-0.18*s,0.04*s,0.4*s,0.03*s,C['iron'])
        m.box(x,y+0.2*s,z-0.18*s,0.32*s,0.04*s,0.03*s,C['iron'])

def flame(m,x,y,z,s=1.0):
    m.cone(x,y,z,0.20*s,0.55*s,C['flame'],7)
    m.cone(x+0.05*s,y+0.08*s,z,0.11*s,0.42*s,C['flame_core'],6)
    m.ball(x,y+0.02*s,z,0.17*s,C['ember'],7,4,sy=0.55)

@prop('dn_lamp_tall')
def lamp_tall(m,lod=False):
    m.cyl(0,0,0,0.34,0.26,C['stone_d'],8,r2=0.26); m.cyl(0,0.24,0,0.10,2.9,C['iron'],8,r2=0.07)
    m.ball(0,1.55,0,0.14,C['iron'],7,4); m.cyl(0,2.45,0,0.13,0.1,C['gold'],8)
    # twin arms
    for sx in (-1,1):
        m.box(sx*0.42,3.08,0,0.9,0.07,0.07,C['iron'],rz=sx*0.18)
        lantern_body(m,sx*0.82,2.42,0,1.0)
        m.box(sx*0.82,2.95,0,0.045,0.28,0.045,C['iron'])
    m.cone(0,3.18,0,0.2,0.34,C['roof_r'],6); m.ball(0,3.58,0,0.08,C['gold'],6,4)
    if not lod: m.rock(0.5,0,0.42,0.28,C['stone']); m.ball(-0.52,0.26,0.3,0.32,C['leaf'],7,4,sy=0.7)
    return dict(anchors={'anchor_glow_l':[-0.82,2.64,0],'anchor_glow_r':[0.82,2.64,0]},
      glow=[dict(anchor='anchor_glow_l',pos=[-0.82,2.64,0],kind='lamp'),dict(anchor='anchor_glow_r',pos=[0.82,2.64,0],kind='lamp')],
      dims=[2.3,3.75,0.9])

@prop('dn_lamp_short')
def lamp_short(m,lod=False):
    m.cyl(0,0,0,0.3,0.2,C['stone'],8,r2=0.24); m.box(0,0.18,0,0.13,0.95,0.13,C['wood_d'])
    lantern_body(m,0,1.18,0,1.15)
    if not lod:
        for i in range(5):
            a=i*1.26; m.cone(0.42*math.cos(a),0,0.42*math.sin(a),0.13,0.3,C['leaf_d'],5)
        m.ball(0.45,0.32,-0.3,0.09,C['flower_y'],6,4)
    return dict(anchors={'anchor_glow':[0,1.43,0]},glow=[dict(anchor='anchor_glow',pos=[0,1.43,0],kind='lamp')],dims=[1.1,2.15,1.1])

@prop('dn_lamp_wall')
def lamp_wall(m,lod=False):
    # wall plate + curved-look bracket + hanging lantern (mounts on house wall, faces -Z)
    m.box(0,0.9,0.28,0.5,1.9,0.14,C['plaster'])
    for sx in (-0.22,0.22): m.box(sx,0.9,0.2,0.09,1.9,0.08,C['wood_d'])
    m.box(0,2.62,0.2,0.62,0.12,0.12,C['wood_d'])
    m.box(0,2.42,-0.18,0.07,0.07,0.85,C['iron'])            # arm
    m.box(0,2.18,0.12,0.06,0.55,0.06,C['iron'])      # brace post
    m.box(0,2.02,-0.52,0.045,0.42,0.045,C['iron'])          # chain
    lantern_body(m,0,1.42,-0.55,1.05)
    if not lod: candle(m,-0.0,0.95,0.05)
    return dict(anchors={'anchor_glow':[0,1.66,-0.55],'anchor_mount':[0,1.9,0.3]},
      glow=[dict(anchor='anchor_glow',pos=[0,1.66,-0.55],kind='lantern')],dims=[0.85,2.85,1.35])

@prop('dn_lantern_post')
def lantern_post(m,lod=False):
    m.cyl(0,0,0,0.3,0.22,C['stone_d'],8); m.box(0,0.2,0,0.14,2.45,0.14,C['wood_d'],rz=0.02)
    m.box(0.48,2.58,0,1.15,0.11,0.11,C['wood_d'],rz=-0.06)
    m.box(0.28,2.2,0,0.08,0.8,0.08,C['wood'],rz=0.65)       # diagonal brace
    m.box(0.95,2.12,0,0.04,0.4,0.04,C['iron'])
    lantern_body(m,0.95,1.52,0,1.1,C['glow_soft'])
    m.cone(0,2.72,0,0.22,0.3,C['roof_r'],4)
    if not lod: barrel(m,-0.55,0.35,0.8); crate(m,0.35,0,0.62,0.5,0.3)
    return dict(anchors={'anchor_glow':[0.95,1.78,0]},glow=[dict(anchor='anchor_glow',pos=[0.95,1.78,0],kind='lantern')],dims=[2.0,3.1,1.2])

@prop('dn_lantern_string')
def lantern_string(m,lod=False):
    # two poles + sagging string of paper lanterns (market-green festoon)
    for sx in (-2.6,2.6):
        m.cyl(sx,0,0,0.26,0.2,C['stone_d'],7); m.box(sx,0.18,0,0.12,3.0,0.12,C['wood_d'])
        m.cone(sx,3.2,0,0.2,0.28,C['roof_r'],4)
    cols=[C['paper_r'],C['paper_y'],C['paper_t'],C['glow_soft']]
    glow=[]
    n=7
    for i in range(n):
        t=i/(n-1); x=-2.6+5.2*t; y=3.05-0.55*math.sin(math.pi*t)
        if i<n-1:
            t2=(i+1)/(n-1); x2=-2.6+5.2*t2; y2=3.05-0.55*math.sin(math.pi*t2)
            mx,my=(x+x2)/2,(y+y2)/2; ln=math.hypot(x2-x,y2-y)
            m.box(mx,my,0,ln,0.035,0.035,C['iron'],rz=math.atan2(y2-y,x2-x))
        m.box(x,y-0.16,0,0.04,0.16,0.04,C['iron'])
        m.ball(x,y-0.42,0,0.24,cols[i%4],8,5,sy=0.82)
        m.cyl(x,y-0.22,0,0.09,0.06,C['gold'],7); m.cyl(x,y-0.68,0,0.07,0.1,C['paper_r'],6)
        glow.append(dict(anchor=f'anchor_glow_{i}',pos=[round(x,2),round(y-0.42,2),0],kind='paper'))
    if not lod:
        crate(m,-2.0,0,0.55,0.55,0.2); barrel(m,2.05,0.5,0.85)
        m.ball(-2.6,0.3,-0.55,0.36,C['leaf'],7,4,sy=0.7); m.ball(2.6,0.3,-0.55,0.36,C['leaf_d'],7,4,sy=0.7)
    return dict(anchors={g['anchor']:g['pos'] for g in glow},glow=glow,dims=[5.9,3.55,1.4])

@prop('dn_brazier_tripod')
def brazier_tripod(m,lod=False):
    for i in range(3):
        a=i*2.09+0.5
        m.box(0.34*math.cos(a),0,0.34*math.sin(a),0.08,1.05,0.08,C['iron'],rz=0.32*math.cos(a))
    m.cyl(0,0.92,0,0.52,0.34,C['iron'],9,r2=0.62)           # bowl
    m.cyl(0,1.24,0,0.56,0.07,C['ember'],9)
    for i in range(4):
        a=i*1.7; m.ball(0.28*math.cos(a),1.3,0.28*math.sin(a),0.13,C['wood_d'],6,4,sy=0.6)
    flame(m,0,1.32,0,1.25)
    if not lod:
        for i in range(6):
            a=i*1.05; m.rock(0.85*math.cos(a),0,0.85*math.sin(a),0.2,C['stone_d'])
        crate(m,1.15,0,0.3,0.5,0.4)
    return dict(anchors={'anchor_glow':[0,1.65,0],'anchor_fire':[0,1.35,0]},
      glow=[dict(anchor='anchor_glow',pos=[0,1.65,0],kind='fire')],dims=[2.2,2.15,1.9])

@prop('dn_brazier_stone')
def brazier_stone(m,lod=False):
    m.cyl(0,0,0,0.62,0.55,C['stone_d'],9,r2=0.5)
    m.cyl(0,0.5,0,0.78,0.38,C['stone'],9,r2=0.88)           # wide bowl
    m.cyl(0,0.86,0,0.74,0.08,C['ember'],9)
    if not lod:
        for i in range(8):
            a=i*0.785; m.box(0.8*math.cos(a),0.55,0.8*math.sin(a),0.3,0.34,0.12,C['stone_l'] if i%2 else C['stone'],ry=-a)
    flame(m,0,0.94,0,1.5)
    if not lod:
        m.ball(-1.05,0.3,0.4,0.38,C['leaf'],7,4,sy=0.7); barrel(m,1.15,0.35,0.8)
    return dict(anchors={'anchor_glow':[0,1.35,0],'anchor_fire':[0,1.0,0]},
      glow=[dict(anchor='anchor_glow',pos=[0,1.35,0],kind='fire')],dims=[2.6,1.95,1.9])

@prop('dn_torch_post')
def torch_post(m,lod=False):
    m.cyl(0,0,0,0.3,0.2,C['stone_d'],7); m.box(0,0.18,0,0.13,1.9,0.13,C['wood_d'],rz=-0.03)
    m.cyl(0,2.02,0,0.17,0.34,C['iron'],8,r2=0.23)           # cup
    for i in range(3):
        a=i*2.1; m.box(0.14*math.cos(a),2.3,0.14*math.sin(a),0.05,0.34,0.05,C['iron'],rz=0.25*math.cos(a))
    flame(m,0,2.34,0,0.95)
    if not lod: m.rock(0.5,0,0.4,0.26,C['stone']); m.cone(-0.5,0,0.35,0.16,0.36,C['leaf_d'],5)
    return dict(anchors={'anchor_glow':[0,2.6,0]},glow=[dict(anchor='anchor_glow',pos=[0,2.6,0],kind='fire')],dims=[1.15,3.05,1.0])

def window_module(m,lit=True,double=False,shutter=None):
    w=1.7 if double else 0.95
    m.box(0,0.55,0.12,w+0.55,2.5,0.16,C['plaster'])          # wall panel
    for sx in (-(w/2+0.2),w/2+0.2): m.box(sx,0.55,0.03,0.14,2.5,0.1,C['wood_d'])
    m.box(0,2.98,0.03,w+0.62,0.16,0.12,C['wood_d'])
    m.box(0,0.48,0.03,w+0.62,0.14,0.12,C['wood_d'])
    pane=C['glow_warm'] if lit else C['glass_dark']
    m.box(0,1.05,-0.02,w,1.55,0.1,C['wood_d'])
    m.box(0,1.13,-0.07,w-0.16,1.4,0.06,pane)
    m.box(0,1.13,-0.11,0.06,1.4,0.04,C['wood_d'])
    m.box(0,1.78,-0.11,w-0.16,0.06,0.04,C['wood_d'])
    if double:
        for sx in (-w/4,w/4): m.box(sx,1.13,-0.11,0.05,1.4,0.04,C['wood_d'])
    if lit:  # curtain hint + candle silhouette
        m.box(-w/2+0.22,1.55,-0.12,0.3,0.95,0.03,C['fabric'])
        m.box(w/2-0.22,1.55,-0.12,0.3,0.95,0.03,C['fabric'])
        candle(m,w*0.18,1.16,-0.16)
    m.box(0,0.92,-0.1,w+0.24,0.1,0.22,C['wood_l'])           # sill
    if shutter:
        for sx in (-(w/2+0.32),w/2+0.32):
            m.box(sx,1.05,-0.02,0.42,1.55,0.06,shutter)
            for yy in (1.35,1.75,2.15): m.box(sx,yy,-0.06,0.36,0.07,0.03,C['wood_d'])
    m.box(0,0.62,-0.22,w*0.8,0.2,0.26,C['wood'])             # flower box
    for i in range(5 if double else 3):
        x=-w*0.32+i*(w*0.64/max(1,(4 if double else 2)))
        m.ball(x,0.88,-0.24,0.13,[C['flower_r'],C['flower_y'],C['leaf']][i%3],6,4)
    return w

@prop('dn_window_lit')
def win_lit(m,lod=False):
    window_module(m,True,False,C['door_g'])
    return dict(anchors={'anchor_glow':[0,1.85,-0.2],'anchor_mount':[0,1.8,0.15]},
      glow=[dict(anchor='anchor_glow',pos=[0,1.85,-0.2],kind='window')],dims=[2.35,3.2,0.75])

@prop('dn_window_lit_double')
def win_lit_d(m,lod=False):
    window_module(m,True,True,C['fabric_b'])
    return dict(anchors={'anchor_glow':[0,1.85,-0.2],'anchor_mount':[0,1.8,0.15]},
      glow=[dict(anchor='anchor_glow',pos=[0,1.85,-0.2],kind='window')],dims=[3.1,3.2,0.75])

@prop('dn_window_dark')
def win_dark(m,lod=False):
    window_module(m,False,False,C['door_b'])
    return dict(anchors={'anchor_mount':[0,1.8,0.15]},glow=[],dims=[2.35,3.2,0.75])

@prop('dn_shop_window_lit')
def shop_win(m,lod=False):
    m.box(0,0.4,0.14,3.1,3.0,0.18,C['plaster3'])
    for sx in (-1.45,1.45): m.box(sx,0.4,0.04,0.16,3.0,0.12,C['wood_d'])
    m.box(0,3.32,0.04,3.2,0.18,0.14,C['wood_d'])
    m.box(-0.25,0.75,-0.02,2.3,1.85,0.1,C['wood_d'])
    m.box(-0.25,0.85,-0.08,2.12,1.66,0.06,C['glow_soft'])
    for i in range(4): m.box(-1.15+i*0.6,0.85,-0.12,0.06,1.66,0.04,C['wood_d'])
    m.box(-0.25,1.62,-0.12,2.12,0.06,0.04,C['wood_d'])
    if not lod:  # goods silhouettes in window
        for i in range(4):
            m.ball(-1.05+i*0.55,1.05,-0.18,0.2,[C['fabric'],C['gold'],C['leaf'],C['ceramic']][i],7,4,sy=0.8)
        jars(m,-1.0,1.72,-0.18,3)
    for i in range(7):  # striped awning
        m.box(-1.55+i*0.5,2.78,-0.55,0.5,0.07,1.15,C['fabric'] if i%2 else C['cream'])
    m.box(1.28,0.55,-0.06,0.72,2.1,0.09,C['door_b'])        # door
    m.ball(1.02,1.55,-0.14,0.06,C['gold'],6,4)
    lantern_body(m,1.28,2.78,-0.35,0.85)
    crate(m,-1.35,0,-0.75,0.58,0.2); barrel(m,1.45,-0.8,0.9)
    return dict(anchors={'anchor_glow_window':[-0.25,1.7,-0.25],'anchor_glow_lantern':[1.28,2.98,-0.35]},
      glow=[dict(anchor='anchor_glow_window',pos=[-0.25,1.7,-0.25],kind='window'),
            dict(anchor='anchor_glow_lantern',pos=[1.28,2.98,-0.35],kind='lantern')],dims=[3.6,3.65,1.9])

@prop('dn_doorway_lit')
def doorway(m,lod=False):
    m.box(0,0.4,0.16,2.2,3.1,0.18,C['plaster2'])
    for sx in (-1.0,1.0): m.box(sx,0.4,0.05,0.16,3.1,0.12,C['wood_d'])
    m.box(0,0.5,-0.02,1.05,2.2,0.1,C['wood_d'])
    m.box(0,0.56,-0.08,0.88,2.08,0.07,C['door_g'])
    for yy in (1.0,1.7,2.35): m.box(0,yy,-0.13,0.9,0.11,0.04,C['iron'])
    m.ball(0.3,1.55,-0.16,0.06,C['gold'],6,4)
    m.box(0,2.78,-0.08,0.88,0.42,0.06,C['glow_warm'])       # lit transom
    m.box(0,2.78,-0.13,0.06,0.42,0.04,C['wood_d'])
    m.prism(0,3.28,-0.35,2.5,0.55,1.25,C['roof_r'])          # porch cap
    m.box(0,0,-0.55,1.5,0.16,0.85,C['stone_l']); m.box(0,0.16,-0.42,1.2,0.15,0.6,C['stone'])
    lantern_body(m,-0.82,2.15,-0.35,0.9); lantern_body(m,0.82,2.15,-0.35,0.9)
    if not lod:
        m.ball(-0.95,0.3,-0.7,0.34,C['leaf'],7,4,sy=0.7); m.ball(0.95,0.3,-0.7,0.34,C['leaf_d'],7,4,sy=0.7)
        m.ball(-0.95,0.55,-0.8,0.1,C['flower_r'],6,4)
    return dict(anchors={'anchor_door':[0,1.5,-0.3],'anchor_glow_l':[-0.82,2.36,-0.35],
      'anchor_glow_r':[0.82,2.36,-0.35],'anchor_glow_transom':[0,2.99,-0.2]},
      glow=[dict(anchor='anchor_glow_l',pos=[-0.82,2.36,-0.35],kind='lantern'),
            dict(anchor='anchor_glow_r',pos=[0.82,2.36,-0.35],kind='lantern'),
            dict(anchor='anchor_glow_transom',pos=[0,2.99,-0.2],kind='window')],dims=[2.7,3.95,1.7])

def house_dn(m,w,d,wall_h,wall,roofc,doorc,lod=False):
    m.box(0,0,0,w+0.25,0.55,d+0.25,C['stone_d'])
    if not lod:
        for i in range(int(w/0.55)):
            m.box(-w/2+0.3+i*0.55,0.08,-d/2-0.14,0.48,0.38,0.05,C['stone_l'] if i%2 else C['stone'])
    m.box(0,0.5,0,w,wall_h,d,wall)
    for sx in (-w/2+0.09,w/2-0.09,0): m.box(sx,0.5,-d/2-0.03,0.17,wall_h,0.07,C['wood_d'])
    for yy in (0.55,0.5+wall_h*0.52,0.5+wall_h-0.16): m.box(0,yy,-d/2-0.03,w,0.17,0.07,C['wood_d'])
    rh=w*0.42; m.prism(0,0.5+wall_h,0,w+0.55,rh,d+0.7,roofc)
    if not lod:
        for r in range(5):
            t=r/5; m.box(0,0.5+wall_h+rh*t,-(d+0.7)/2*(1-t)-0.06,w+0.6,0.09,0.34,
                          tuple(min(1,v*(0.88+0.07*r)) for v in roofc))
        m.box(0,0.5+wall_h+rh-0.04,0,w+0.62,0.13,0.3,C['wood_d'])
    cx=w*0.3
    m.box(cx,0.5+wall_h+rh*0.45,0.3,0.55,1.5,0.55,C['stone'])
    m.box(cx,0.5+wall_h+rh*0.45+1.45,0.3,0.72,0.16,0.72,C['stone_d'])
    dx=-w*0.24
    m.box(dx,0.5,-d/2-0.05,0.95,1.95,0.1,C['wood_d']); m.box(dx,0.56,-d/2-0.09,0.78,1.82,0.07,doorc)
    m.ball(dx+0.28,1.5,-d/2-0.16,0.06,C['gold'],6,4)
    m.box(dx,0,-d/2-0.42,1.3,0.16,0.65,C['stone_l'])
    lantern_body(m,dx+0.78,1.95,-d/2-0.3,0.85)
    # lit + dark windows (day/night read)
    for wx,wy,lit in [(w*0.27,1.2,True),(-w*0.27,0.5+wall_h-1.3,True),(w*0.27,0.5+wall_h-1.3,False)]:
        if wy<0.9: continue
        m.box(wx,wy,-d/2-0.04,0.62,0.85,0.08,C['wood_d'])
        m.box(wx,wy+0.06,-d/2-0.08,0.48,0.72,0.05,C['glow_warm'] if lit else C['glass_dark'])
        m.box(wx,wy+0.06,-d/2-0.11,0.05,0.72,0.03,C['wood_d'])
        m.box(wx,wy-0.07,-d/2-0.08,0.74,0.09,0.14,C['wood_l'])
    return 0.5+wall_h+rh

@prop('dn_cottage_lit')
def cottage(m,lod=False):
    top=house_dn(m,4.4,3.7,3.0,C['plaster'],C['roof_r'],C['door_g'],lod)
    return dict(anchors={'anchor_door':[-1.06,1.4,-2.2],'anchor_glow_lantern':[-0.28,2.16,-2.15],
      'anchor_glow_window':[1.19,1.65,-2.0],'anchor_chimney_smoke':[1.32,top+1.2,0.3]},
      glow=[dict(anchor='anchor_glow_lantern',pos=[-0.28,2.16,-2.15],kind='lantern'),
            dict(anchor='anchor_glow_window',pos=[1.19,1.65,-2.0],kind='window')],dims=[5.2,top+1.6,4.9])

@prop('dn_house_lit')
def house2(m,lod=False):
    top=house_dn(m,5.4,4.0,3.6,C['plaster3'],C['roof_b'],C['door_r'],lod)
    return dict(anchors={'anchor_door':[-1.3,1.4,-2.35],'anchor_glow_lantern':[-0.52,2.16,-2.3],
      'anchor_glow_window':[1.46,1.65,-2.15],'anchor_chimney_smoke':[1.62,top+1.2,0.3]},
      glow=[dict(anchor='anchor_glow_lantern',pos=[-0.52,2.16,-2.3],kind='lantern'),
            dict(anchor='anchor_glow_window',pos=[1.46,1.65,-2.15],kind='window')],dims=[6.2,top+1.6,5.2])

@prop('dn_street_ground')
def ground(m,lod=False):
    greens=[(0.43,0.45,0.13),(0.41,0.44,0.14),(0.45,0.46,0.15),(0.42,0.43,0.12),(0.44,0.45,0.14)]
    for r in range(10):
        for ci in range(14):
            x=-13+ci*2.0+random.uniform(-0.35,0.35); z=-6.5+r*1.45+random.uniform(-0.3,0.3)
            m.box(x,-0.12,z,2.3,0.12,1.75,random.choice(greens),ry=random.uniform(-0.09,0.09))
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
        for i in range(80):
            x=random.uniform(-13,13); z=random.uniform(-6.2,6.2)
            if abs(z-0.9*math.sin(x*0.16))<1.7: continue
            m.cone(x,0,z,0.16,0.34,C['leaf'] if i%3 else C['moss'],5)
            if i%5==0: m.ball(x,0.36,z,0.09,[C['flower_r'],C['flower_y'],C['cream']][i%3],6,4)
    return dict(anchors={},glow=[],dims=[28,0.35,14.5])

@prop('dn_tree')
def tree(m,lod=False):
    m.cyl(0,0,0,0.24,1.9,C['wood_d'],7,r2=0.15)
    m.box(-0.45,1.55,0,0.11,1.0,0.11,C['wood_d'],rz=0.6); m.box(0.45,1.7,0.1,0.11,1.05,0.11,C['wood_d'],rz=-0.55)
    blobs=[(0,3.1,0,1.25,C['leaf']),(-0.95,2.55,0.25,0.85,C['leaf_d']),(0.95,2.7,-0.2,0.9,C['leaf']),
           (0.25,3.85,-0.3,0.8,C['moss']),(-0.5,3.6,0.5,0.7,C['leaf'])]
    for x,y,z,r,col in (blobs if not lod else blobs[:3]): m.ball(x,y,z,r,col,8,5,sy=0.88)
    if not lod:
        # fireflies / hanging mini lanterns in canopy
        for i in range(5):
            a=i*1.3; x,z=0.95*math.cos(a),0.95*math.sin(a)
            m.box(x,2.45,z,0.03,0.3,0.03,C['iron']); m.ball(x,2.32,z,0.11,C['glow_soft'],6,4)
        m.rock(0.75,0,0.55,0.3,C['stone'])
    glow=[dict(anchor=f'anchor_glow_{i}',pos=[round(0.95*math.cos(i*1.3),2),2.32,round(0.95*math.sin(i*1.3),2)],kind='paper') for i in range(5)]
    return dict(anchors={g['anchor']:g['pos'] for g in glow},glow=glow,dims=[3.6,4.8,3.2])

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




results={}; built={}; glow_by={}
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True)
    built[name]=m; glow_by[name]=info.get('glow',[])
    tris,lod_tris=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod_tris,dims=info['dims'],anchors=info['anchors'],glow=info.get('glow',[]),source='new')
    print(name,tris,lod_tris,info['dims'],'glow',len(info.get('glow',[])))

# same Briarford street, day + night (identical camera/placements)
scene=[('dn_street_ground',0,0,0,1),
 ('dn_cottage_lit',-8.8,4.7,0.06,1),
 ('dn_house_lit',-3.2,5.0,-0.04,1),
 ('dn_shop_window_lit',2.6,4.55,0.02,1),
 ('dn_cottage_lit',7.8,4.8,-0.06,0.95),
 ('dn_house_lit',12.2,5.1,0.05,0.88),
 ('dn_tree',-11.8,-5.4,0.4,0.8),
 ('dn_lantern_post',-6.2,-5.6,0.2,1),
 ('dn_doorway_lit',5.4,-6.2,0.08,0.9),
 ('dn_torch_post',11.2,-5.8,-0.2,1),
 ('dn_lamp_tall',-6.4,-1.9,0.2,1),
 ('dn_lamp_tall',3.6,2.3,-0.15,1),
 ('dn_lamp_tall',9.2,-2.0,0.1,1),
 ('dn_lamp_short',-3.4,2.4,0,1),
 ('dn_lamp_short',6.6,-2.6,0.4,1),
 ('dn_lamp_short',-10.6,2.2,0,1),
 ('dn_lantern_post',-1.2,-3.0,0.5,1),
 ('dn_lantern_string',0.4,-0.2,0.08,1),
 ('dn_brazier_tripod',-4.9,-3.4,0.3,1),
 ('dn_brazier_stone',8.3,2.9,-0.2,1),
 ('dn_torch_post',-8.2,-3.2,0,1),
 ('dn_torch_post',11.8,2.4,0.3,1),
 ('dn_tree',-12.4,3.2,0.3,1.05),
 ('dn_tree',13.0,-3.4,-0.2,1.1),
 ('dn_tree',-0.8,6.6,0.8,0.9),
 ('dn_tree',9.6,6.4,0.1,0.85)]
items=[(built[n],x,z,ry,sc) for n,x,z,ry,sc in scene]
CAM=[7.0,12.5,-24.0]; TGT=[-0.6,0.2,1.2]; FOCAL=1.05

def world_glows():
    out=[]
    for n,x,z,ry,sc in scene:
        ca,sa=math.cos(ry),math.sin(ry)
        for g in glow_by[n]:
            lx,ly,lz=[v*sc for v in g['pos']]
            out.append((lx*ca-lz*sa+x,ly,lx*sa+lz*ca+z,g['kind']))
    return out

GLOW_KIND={
 'lamp':   dict(color=[1.0,0.74,0.38],radius_m=4.5,intensity_day=0.15,intensity_night=1.0,flicker=0.04,falloff='smoothstep'),
 'lantern':dict(color=[1.0,0.78,0.44],radius_m=3.2,intensity_day=0.12,intensity_night=0.85,flicker=0.10,falloff='smoothstep'),
 'window': dict(color=[1.0,0.72,0.36],radius_m=2.6,intensity_day=0.25,intensity_night=0.9,flicker=0.02,falloff='smoothstep'),
 'fire':   dict(color=[1.0,0.52,0.18],radius_m=5.0,intensity_day=0.35,intensity_night=1.15,flicker=0.28,falloff='smoothstep'),
 'paper':  dict(color=[1.0,0.80,0.50],radius_m=2.0,intensity_day=0.08,intensity_night=0.6,flicker=0.06,falloff='smoothstep')}

def glow_overlay(img,night):
    W,H=img.size
    cam=np.array(CAM,float); tgt=np.array(TGT,float)
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right)
    up=np.cross(fwd,right)
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(ov)
    for gx,gy,gz,kind in world_glows():
        rel=np.array([gx,gy,gz])-cam; depth=rel@fwd
        if depth<1: continue
        px=(0.5+(rel@right)/depth*FOCAL)*W; py=(0.5-(rel@up)/depth*FOCAL*W/H)*H
        spec=GLOW_KIND[kind]
        r=spec['radius_m']/depth*FOCAL*W*0.42
        base=spec['intensity_night'] if night else spec['intensity_day']
        col=tuple(int(c*255) for c in spec['color'])
        for i in range(14,0,-1):
            f=i/14; a=0.11*(1-f)**1.5+0.02
            rr=r*f; dr.ellipse([px-rr,py-rr*0.62,px+rr,py+rr*0.62],fill=col+(int(255*a*base),))
        dr.ellipse([px-2.2,py-2.2,px+2.2,py+2.2],fill=(255,240,200,int(200*base)))
    return Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")

day=render(items,480,270,False,None,campos=CAM,tgtpos=TGT,focal=FOCAL)
night=render(items,480,270,True,None,campos=CAM,tgtpos=TGT,focal=FOCAL)
glow_overlay(day,False).save(os.path.join(OUT,"proof_scene_480x270_day.png"))
glow_overlay(night,True).save(os.path.join(OUT,"proof_scene_480x270_night.png"))

sheet=Image.new("RGB",(1280,1265),(146,150,144))
names=list(PROPS)
for i,n in enumerate(names):
    if n=='dn_street_ground':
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
placements=[{"item":n,"x":x,"z":z,"ry":round(ry,3),"scale":sc} for n,x,z,ry,sc in scene]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
glow_spec={
 "kit":"m2daynight1","candidate_only":True,"engine_lighting":"NOT RUN — spec for Lane A integration",
 "units":"metres, +Y up, base y=0, facing -Z; glow pos = local anchor translation in GLB node",
 "day_night":{"day_ambient":[0.62,0.64,0.60],"night_ambient":[0.20,0.22,0.34],
   "note":"day: glow mostly off, windows read warm; night: ambient down/blue, glow pools on. Transition lerp intensity_day->intensity_night over dusk; no DirectionalLight2D sun assumed."},
 "kinds":GLOW_KIND,
 "props":{n:[dict(anchor=g['anchor'],pos=g['pos'],kind=g['kind'],
   **{k:GLOW_KIND[g['kind']][k] for k in ('color','radius_m','intensity_day','intensity_night','flicker','falloff')})
   for g in glow_by[n]] for n in PROPS if glow_by[n]},
 "scene_glow_count":len(world_glows())}
json.dump(glow_spec,open(os.path.join(OUT,"glow_spec.json"),"w"),indent=1)
total=sum(r["tris"] for r in results.values())
print("total tris",total,"items",len(results),"placements",len(scene),"scene glows",len(world_glows()))
manifest=f"""# m2daynight1 — Briarford day/night kit (Chapter 1 slice)

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Python-authored low-poly (disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Metres, +Y up, base y=0, facing -Z. Each GLB: visual + `_LOD1` + `COL_` proxy + anchors
(glow anchors are named nodes matching glow_spec.json).

## Contents
- {len(results)} GLBs, {total:,} tris: twin-arm tall lamp, short path lamp, wall sconce lamp,
  lantern post, paper-lantern festoon string (7), tripod brazier, stone brazier, torch post,
  lit window, lit double window, dark window, lit shop window + awning + door lantern,
  lit doorway (transom + twin lanterns), lit cottage, lit house, organic street ground
  (jittered grass, curving cobbles — no slab/checker), tree with canopy mini-lanterns.
- glow_spec.json: per-kind colour/radius/day+night intensity/flicker/falloff + per-prop
  glow anchors ({len(world_glows())} glow points in proof scene). Engine lighting NOT RUN.
- anchors.json / stats.json / scene_placements.json ({len(scene)} placements).
- Proof: SAME Briarford street/camera at 480x270 day + night
  (proof_scene_480x270_day.png / _night.png), preview_sheet.png. Source m2_daynight1.py.

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Procedural Python forms, vertex-colour only, no textures/UV; flames are static cones, no anim.
- Night proof is a grade + composite glow pools from glow_spec anchors, not engine lights;
  day/night transition, flicker, light radius in-engine NOT RUN.
- Painter-sort software proof, composite shadows; COL single box, LOD1 detail-omission,
  collision/Y-sort/LOD switching untested.
- Window modules are wall panels for mounting, not cut into house walls.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2daynight1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for fn_ in sorted(os.listdir(OUT)):
        if fn_!="m2daynight1.zip": z.write(os.path.join(OUT,fn_),fn_)
with zipfile.ZipFile(zp) as z:
    print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn_ in sorted(os.listdir(OUT)):
    if fn_.endswith(".glb"):
        d=open(os.path.join(OUT,fn_),'rb').read()
        assert d[:4]==b'glTF', fn_
        n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n])
        print("glb ok",fn_,[x.get('name') for x in j['nodes']])
print("DONE")
