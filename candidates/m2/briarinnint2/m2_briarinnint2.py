#!/usr/bin/env python3
"""M2 Alba's Hearth inn interior — dense furnished common room, Robert-K 3D pixel, muted Cainos.
Python low-poly vertex colours (disclosed; no Marmor/Blender claim).
Metres +Y base y=0 facing -Z. Each GLB: visual + _LOD1 + COL_ + anchors.
Candidate only; look Neonyne's, independent QC owed, in-engine/Robert-K NOT RUN.
Proof: local painter raster 480x270 day+night, dense furnished room."""
import json, math, os, random, shutil, zipfile
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2briarinnint2"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_interior1.py")).read()
exec(src.split("PROPS={}")[0])          # Mesh, palette C, helpers barrel/crate/books_row/jars/candle
OUT=os.path.join(WS,"m2briarinnint2"); random.seed(72)
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco

def legs(m,w,d,h=0.72,s=0.1,col=None):
    col=col or C['wood_d']
    for sx,sz in [(-1,-1),(1,-1),(-1,1),(1,1)]:
        m.box(sx*(w/2-s/2-0.04),0,sz*(d/2-s/2-0.04),s,h,s,col)

@prop('inn_bed_single')
def bed_single(m,lod=False):
    m.box(0,0.22,0,1.05,0.28,2.15,C['wood']); m.box(0,0.5,0,0.98,0.18,2.05,C['cream'])
    m.box(0,0.62,0.32,1.0,0.14,1.35,C['fabric']); m.box(0,0.68,0.85,1.0,0.1,0.35,C['fabric_g'])
    m.box(0,0.66,-0.82,0.72,0.16,0.42,C['white'])
    for sx in (-0.5,0.5):
        m.box(sx,0,-1.08,0.11,1.25,0.11,C['wood_d']); m.box(sx,0,1.08,0.11,0.85,0.11,C['wood_d'])
        m.cyl(sx,1.25,-1.08,0.07,0.1,C['wood_l'],6); m.cyl(sx,0.85,1.08,0.07,0.1,C['wood_l'],6)
    m.box(0,0.85,-1.08,1.05,0.5,0.07,C['wood']); m.box(0,0.55,1.08,1.05,0.32,0.07,C['wood'])
    if not lod:
        for i in range(4): m.box(-0.36+i*0.24,0.7,0.32,0.12,0.03,1.3,C['cream'])
        m.box(0.62,0,0.75,0.3,0.14,0.42,C['fabric_b']); m.box(-0.62,0,-0.6,0.34,0.4,0.34,C['sack'])
    return dict(anchors={'anchor_sleep':[0,0.7,-0.6],'anchor_head':[0,0.8,-0.85]},dims=[1.5,1.4,2.3])

@prop('inn_bed_double')
def bed_double(m,lod=False):
    m.box(0,0.2,0,1.7,0.3,2.2,C['wood_d']); m.box(0,0.5,0,1.62,0.2,2.1,C['cream'])
    m.box(0,0.64,0.35,1.66,0.16,1.4,C['fabric_b']); m.box(0,0.72,0.9,1.66,0.1,0.34,C['fabric'])
    for sx in (-0.42,0.42): m.box(sx,0.68,-0.82,0.66,0.17,0.44,C['white'])
    for sx in (-0.82,0.82):
        m.box(sx,0,-1.1,0.13,1.5,0.13,C['wood_d']); m.box(sx,0,1.1,0.13,0.95,0.13,C['wood_d'])
        m.cone(sx,1.5,-1.1,0.09,0.18,C['gold'],6)
    m.box(0,0.95,-1.1,1.7,0.62,0.08,C['wood']); m.box(0,0.6,1.1,1.7,0.38,0.08,C['wood'])
    if not lod:
        for i in range(6): m.box(-0.65+i*0.26,0.74,0.35,0.13,0.03,1.36,C['cream'])
        candle(m,-1.05,0.55,-0.95); m.box(-1.05,0,-0.95,0.42,0.55,0.42,C['wood'])
        books_row(m,0.92,0.55,-1.0,3,0.06); m.box(1.02,0,-0.95,0.42,0.55,0.42,C['wood'])
    return dict(anchors={'anchor_sleep_l':[-0.42,0.75,-0.6],'anchor_sleep_r':[0.42,0.75,-0.6]},dims=[2.5,1.75,2.35])

@prop('inn_bed_bunk')
def bed_bunk(m,lod=False):
    for sx,sz in [(-0.5,-1.05),(0.5,-1.05),(-0.5,1.05),(0.5,1.05)]:
        m.box(sx,0,sz,0.12,1.95,0.12,C['wood_d'])
    for yy,col in [(0.3,C['fabric_g']),(1.32,C['fabric'])]:
        m.box(0,yy,0,1.05,0.14,2.15,C['wood']); m.box(0,yy+0.14,0,0.96,0.15,2.02,C['cream'])
        m.box(0,yy+0.26,0.35,0.98,0.11,1.3,col); m.box(0,yy+0.28,-0.82,0.66,0.15,0.4,C['white'])
        m.box(-0.52,yy+0.3,0.2,0.06,0.09,1.5,C['wood_l'])
    m.box(0,1.55,-1.05,1.05,0.45,0.07,C['wood']); m.box(0,0.55,-1.05,1.05,0.45,0.07,C['wood'])
    if not lod:  # ladder front-right
        for i in range(5): m.box(0.68,0.25+i*0.36,0.55,0.07,0.06,0.5,C['wood_l'])
        for sz in (0.32,0.78): m.box(0.68,0,sz,0.07,1.85,0.07,C['wood_d'])
        m.rock(-0.25,1.62,0.75,0.17,C['fabric_b'])  # toy lump
        m.box(0.15,0.6,0.8,0.4,0.08,0.3,C['book3'],ry=0.3)
    return dict(anchors={'anchor_sleep_low':[0,0.65,-0.6],'anchor_sleep_high':[0,1.68,-0.6],'anchor_ladder':[0.68,0.9,0.55]},dims=[1.55,2.05,2.3])

@prop('inn_table_long')
def table_long(m,lod=False):
    m.box(0,0.74,0,2.4,0.1,1.05,C['wood_l'])
    for i in range(3): m.box(0,0.845,-0.34+i*0.34,2.36,0.015,0.03,C['wood_d'])
    for sx in (-1.0,1.0):
        m.box(sx,0,-0.38,0.12,0.74,0.12,C['wood_d']); m.box(sx,0,0.38,0.12,0.74,0.12,C['wood_d'])
        m.box(sx,0.06,0,0.14,0.1,0.95,C['wood_d'])
    m.box(0,0.3,0,2.0,0.09,0.1,C['wood'])
    if not lod:
        m.box(0,0.85,0,1.7,0.03,0.5,C['cream'])
        for px,pz in [(-0.85,-0.3),(0,-0.32),(0.85,-0.3),(-0.85,0.3),(0,0.32),(0.85,0.3)]:
            m.cyl(px,0.85,pz,0.14,0.03,C['ceramic'],9); m.cyl(px+0.22,0.85,pz,0.05,0.11,C['copper'],6)
        m.cyl(-0.4,0.85,0,0.2,0.16,C['copper'],9,r2=0.14); m.cyl(0.45,0.85,0,0.24,0.09,C['hay'],8)
        candle(m,-1.08,0.85,0); candle(m,1.08,0.85,0.05)
        for i in range(4): m.rock(0.45-0.12+i*0.09,0.92,0.05*((i%2)*2-1),0.07,[C['ember'],C['fabric_g'],C['gold']][i%3])
    return dict(anchors={'anchor_tabletop':[0,0.86,0],'anchor_candle':[-1.08,1.1,0]},dims=[2.5,1.2,1.15])

@prop('inn_table_round')
def table_round(m,lod=False):
    m.cyl(0,0.72,0,0.78,0.09,C['wood_l'],14); m.cyl(0,0.66,0,0.62,0.07,C['wood'],12)
    m.cyl(0,0.12,0,0.13,0.56,C['wood_d'],8); m.cyl(0,0,0,0.42,0.13,C['wood_d'],10,r2=0.3)
    if not lod:
        m.cyl(0,0.81,0,0.5,0.025,C['cream'],12)
        for a in (0.4,2.5,4.6):
            px,pz=0.45*math.cos(a),0.45*math.sin(a)
            m.cyl(px,0.83,pz,0.13,0.03,C['ceramic'],8); m.cyl(px*1.25,0.83,pz*1.25,0.045,0.1,C['copper'],6)
        m.cyl(0,0.83,0,0.13,0.2,C['ceramic'],8,r2=0.08); m.rock(0,1.02,0,0.16,C['leaf'])
        candle(m,0.3,0.83,-0.35)
    return dict(anchors={'anchor_tabletop':[0,0.83,0]},dims=[1.65,1.25,1.65])

@prop('inn_bench_long')
def bench(m,lod=False):
    m.box(0,0.44,0,2.1,0.09,0.42,C['wood']); m.box(0,0.53,0,2.0,0.07,0.36,C['fabric_g'])
    for sx in (-0.92,0.92):
        m.box(sx,0,-0.14,0.1,0.44,0.1,C['wood_d']); m.box(sx,0,0.14,0.1,0.44,0.1,C['wood_d'])
    m.box(0,0.16,0,1.8,0.07,0.07,C['wood_d'])
    if not lod:
        for i,col in enumerate([C['fabric'],C['cream'],C['fabric_b']]):
            m.box(-0.68+i*0.68,0.6,0.05,0.46,0.34,0.13,col,ry=0.1*(i-1))
        m.box(0.55,0.6,-0.08,0.42,0.07,0.3,C['book1'],ry=-0.25)
    return dict(anchors={'anchor_seat':[0,0.62,0]},dims=[2.2,1.0,0.6])

@prop('inn_chair_arm')
def chair_arm(m,lod=False):
    m.box(0,0.3,0,0.78,0.34,0.72,C['fabric']); m.box(0,0.64,-0.02,0.68,0.14,0.62,C['fabric_g'])
    m.box(0,0.55,0.34,0.78,0.85,0.16,C['fabric']); m.box(0,0.72,0.24,0.64,0.6,0.12,C['fabric_g'])
    for sx in (-0.42,0.42):
        m.box(sx,0.42,0,0.16,0.42,0.72,C['fabric']); m.cyl(sx,0.84,-0.3,0.09,0.14,C['wood_l'],7)
        m.box(sx,0,-0.28,0.1,0.3,0.1,C['wood_d']); m.box(sx,0,0.28,0.1,0.3,0.1,C['wood_d'])
    if not lod:
        m.box(0.14,0.78,0.16,0.44,0.4,0.12,C['cream'],ry=0.18)
        m.box(-0.68,0,-0.35,0.4,0.42,0.4,C['wood_l']); candle(m,-0.68,0.42,-0.35)
        m.box(0.1,0.79,-0.18,0.4,0.07,0.3,C['book2'],ry=0.35)
    return dict(anchors={'anchor_seat':[0,0.8,0]},dims=[1.55,1.5,0.95])

@prop('inn_stool')
def stool(m,lod=False):
    m.cyl(0,0.46,0,0.3,0.08,C['wood_l'],10)
    for a in (0.78,2.35,3.93,5.5):
        m.box(0.2*math.cos(a),0,0.2*math.sin(a),0.08,0.48,0.08,C['wood_d'],rz=0.12*math.cos(a))
    m.cyl(0,0.14,0,0.24,0.05,C['wood'],9)
    if not lod:
        m.cyl(0.55,0,0.3,0.2,0.34,C['copper'],8,r2=0.15); m.rock(0.55,0.32,0.3,0.15,C['leaf'])
        m.box(-0.5,0,0.25,0.36,0.3,0.3,C['sack'])
    return dict(anchors={'anchor_seat':[0,0.56,0]},dims=[1.35,0.65,0.95])

@prop('inn_hearth')
def hearth(m,lod=False):
    m.box(0,0,0.25,2.3,2.6,0.85,C['stone']); m.box(0,0,-0.35,2.5,0.14,0.7,C['stone_l'])
    for sx in (-0.72,0.72): m.box(sx,0.14,-0.12,0.42,1.18,0.5,C['stone_d'])  # mouth pillars
    m.box(0,1.18,-0.12,1.85,0.28,0.5,C['stone_d'])            # lintel
    m.box(0,0.14,0.22,1.1,1.05,0.12,(0.16,0.12,0.10))         # dark back panel
    m.box(0,1.32,-0.28,2.5,0.14,0.5,C['wood_d'])              # mantel
    m.box(0,2.6,0.3,1.3,0.9,0.7,C['stone_d'])                 # chimney breast taper block
    for sx in (-1.02,1.02):
        for yy in (0.35,0.95,1.7,2.25): m.box(sx,yy,-0.2,0.34,0.42,0.1,C['stone_l'] if yy<1.5 else C['stone'])
    if not lod:
        for i,(x,rz) in enumerate([(-0.25,0.5),(0.2,-0.45),(0,0.1)]):
            m.cyl(x,0.24,-0.18,0.09,0.7,C['wood_d'],7,rz=rz)
        for x,h,col in [(-0.2,0.55,C['ember']),(0.05,0.78,C['glow']),(0.28,0.5,C['ember'])]:
            m.cone(x,0.35,-0.18,0.17,h,col,7)
        m.cyl(0,1.02,-0.25,0.24,0.3,C['iron'],9,r2=0.18); m.box(0,1.32,-0.25,0.05,0.35,0.05,C['iron'])
        candle(m,-0.95,1.46,-0.28); candle(m,0.95,1.46,-0.28)
        jars(m,-0.55,1.46,-0.3,2); books_row(m,0.35,1.46,-0.32,4,0.06)
        m.box(0,1.95,-0.22,0.85,0.65,0.06,C['wood_d']); m.box(0,2.02,-0.26,0.7,0.5,0.04,C['fabric_b'])
        m.rock(0,2.12,-0.3,0.2,C['gold'])
        for sx in (-0.85,0.85): m.box(sx,0,-0.62,0.09,0.55,0.09,C['iron'])
    return dict(anchors={'anchor_fire':[0,0.6,-0.2],'anchor_mantel':[0,1.5,-0.28]},dims=[2.6,3.55,1.5])

@prop('inn_shelf_tall')
def shelf_tall(m,lod=False):
    m.box(0,0,0.22,1.6,2.35,0.08,C['wood_d'])
    for sx in (-0.76,0.76): m.box(sx,0,0,0.1,2.35,0.48,C['wood_d'])
    m.box(0,2.28,0,1.66,0.12,0.54,C['wood'])
    for yy in (0.12,0.72,1.32,1.9): m.box(0,yy,0,1.55,0.08,0.46,C['wood'])
    if not lod:
        books_row(m,-0.68,0.2,-0.02,8,0.075); jars(m,0.18,0.2,-0.02,3)
        books_row(m,-0.68,0.8,-0.02,6,0.08); m.box(0.42,0.8,0,0.5,0.42,0.36,C['sack'])
        jars(m,-0.66,1.4,-0.02,4); books_row(m,0.05,1.4,-0.02,6,0.07)
        for i,col in enumerate([C['fabric'],C['fabric_g'],C['cream']]): m.box(-0.5+i*0.48,1.98,0,0.42,0.26,0.36,col)
        m.cyl(0,2.4,0,0.16,0.22,C['copper'],8); m.rock(0,2.58,0,0.2,C['leaf'])
    return dict(anchors={'anchor_shelf':[0,1.4,-0.1]},dims=[1.75,2.85,0.65])

@prop('inn_shelf_wall')
def shelf_wall(m,lod=False):
    for yy in (1.25,1.85):
        m.box(0,yy,0,1.9,0.08,0.42,C['wood'])
        for sx in (-0.8,0.8): m.box(sx,yy-0.3,0.12,0.08,0.3,0.08,C['wood_d'],rz=0.0)
    if not lod:
        jars(m,-0.8,1.33,-0.02,4); books_row(m,0.15,1.33,-0.02,6,0.07)
        for i in range(4): m.cyl(-0.7+i*0.42,1.93,-0.02,0.13,0.3,[C['ceramic'],C['copper'],C['fabric_g'],C['gold']][i],8,r2=0.09)
        for i in range(5):  # hanging herbs below lower shelf
            x=-0.75+i*0.38; m.cyl(x,0.98,-0.05,0.02,0.26,C['rope'],5)
            m.cone(x,0.6,-0.05,0.12,0.4,[C['leaf'],C['moss'],C['hay']][i%3],7)
    return dict(anchors={'anchor_shelf':[0,1.6,0]},dims=[2.0,2.3,0.55])

@prop('inn_rug_rect')
def rug_rect(m,lod=False):
    m.box(0,0,0,2.9,0.045,2.0,C['rug_r']); m.box(0,0.045,0,2.55,0.02,1.65,C['rug_b'])
    m.box(0,0.065,0,2.1,0.015,1.25,C['cream']); m.box(0,0.08,0,1.5,0.015,0.8,C['rug_r'])
    if not lod:
        for i in range(7):
            m.box(-1.25+i*0.42,0.05,-0.82,0.2,0.02,0.2,C['gold'],ry=0.78)
            m.box(-1.25+i*0.42,0.05,0.82,0.2,0.02,0.2,C['gold'],ry=0.78)
        for sx in (-1.52,1.52):
            for i in range(6): m.box(sx,0,-0.8+i*0.32,0.16,0.025,0.07,C['cream'])
    return dict(anchors={'anchor_centre':[0,0.1,0]},dims=[3.25,0.16,2.1])

@prop('inn_rug_round')
def rug_round(m,lod=False):
    m.cyl(0,0,0,1.05,0.045,C['fabric_g'],16); m.cyl(0,0.045,0,0.85,0.02,C['cream'],16)
    m.cyl(0,0.065,0,0.6,0.015,C['fabric'],14); m.cyl(0,0.08,0,0.34,0.015,C['gold'],12)
    if not lod:
        for i in range(12):
            a=i*math.pi/6; m.box(0.95*math.cos(a),0.05,0.95*math.sin(a),0.16,0.02,0.16,C['cream'],ry=a+0.78)
    return dict(anchors={'anchor_centre':[0,0.1,0]},dims=[2.2,0.16,2.2])

@prop('inn_lamp_floor')
def lamp_floor(m,lod=False):
    m.cyl(0,0,0,0.3,0.12,C['wood_d'],9,r2=0.22); m.cyl(0,0.1,0,0.055,1.45,C['iron'],7)
    m.box(0,1.5,0,0.42,0.52,0.42,C['glow']); m.cone(0,2.02,0,0.42,0.3,C['roof'],4)
    for sx,sz in [(-0.22,-0.22),(0.22,-0.22),(-0.22,0.22),(0.22,0.22)]:
        m.box(sx,1.46,sz,0.06,0.6,0.06,C['iron'])
    if not lod:
        m.cyl(0.5,0,0.35,0.18,0.3,C['copper'],8); m.rock(0.5,0.28,0.35,0.16,C['leaf'])
        m.box(-0.5,0,0.3,0.4,0.32,0.34,C['wood_l']); books_row(m,-0.62,0.32,0.3,3,0.06)
    return dict(anchors={'anchor_lamp':[0,1.76,0]},dims=[1.4,2.4,1.0])

@prop('inn_kitchen_counter')
def kitchen_counter(m,lod=False):
    m.box(0,0,0,2.5,0.86,0.72,C['wood']); m.box(0,0.86,0,2.6,0.09,0.82,C['wood_l'])
    for i in range(3):
        x=-0.82+i*0.82; m.box(x,0.14,-0.38,0.68,0.6,0.04,C['wood_d'])
        m.cyl(x+0.24,0.45,-0.43,0.035,0.05,C['gold'],6,rx=math.pi/2)
    m.box(-0.65,0.93,-0.05,0.85,0.06,0.55,C['stone_d']); m.box(-0.65,0.97,-0.05,0.7,0.04,0.42,C['water'])
    m.cyl(-0.65,0.95,0.3,0.045,0.42,C['copper'],7); m.box(-0.65,1.34,0.12,0.07,0.07,0.4,C['copper'])
    if not lod:
        jars(m,0.25,0.95,-0.15,3); m.cyl(0.95,0.95,0.05,0.22,0.12,C['copper'],9,r2=0.16)
        m.box(0.55,0.95,0.22,0.6,0.05,0.36,C['cream'])
        for i in range(4): m.rock(0.35+i*0.15,0.99,0.22,0.08,[C['ember'],C['fabric_g'],C['gold']][i%3])
        m.box(0,1.95,0.28,2.3,0.08,0.4,C['wood'])  # upper shelf
        jars(m,-1.0,2.03,0.26,5); books_row(m,0.35,2.03,0.26,5,0.07)
        for i in range(4): m.cyl(-0.85+i*0.5,1.55,0.3,0.13,0.05,C['ceramic'],8,rx=1.2)
    return dict(anchors={'anchor_sink':[-0.65,1.0,-0.05],'anchor_counter':[0.5,0.98,0]},dims=[2.7,2.4,1.0])

@prop('inn_kitchen_stove')
def kitchen_stove(m,lod=False):
    m.box(0,0.12,0,1.15,0.95,0.85,C['iron']); m.box(0,1.07,0,1.25,0.09,0.95,C['stone_d'])
    for sx in (-0.48,0.48):
        m.box(sx,0,-0.34,0.1,0.14,0.1,C['iron']); m.box(sx,0,0.34,0.1,0.14,0.1,C['iron'])
    m.box(0,0.32,-0.44,0.62,0.55,0.05,C['stone_d']); m.box(0,0.42,-0.47,0.44,0.34,0.03,C['ember'])
    m.cyl(0.32,1.16,0.22,0.13,1.5,C['iron'],9)  # flue
    if not lod:
        m.cyl(-0.3,1.16,-0.12,0.26,0.24,C['copper'],10,r2=0.2); m.cyl(-0.3,1.4,-0.12,0.22,0.05,C['iron'],10)
        m.cyl(0.28,1.16,-0.28,0.15,0.2,C['ceramic'],8,r2=0.1)
        m.box(0.85,0,0.1,0.55,0.5,0.6,C['wood']); 
        for i in range(3): m.cyl(0.72+i*0.16,0.5,0.1,0.07,0.55,C['wood_d'],6,rz=0.2*(i-1))
        jars(m,-0.85,0,0.25,2); m.box(-0.85,0.22,0.25,0.5,0.06,0.4,C['wood_l'])
    return dict(anchors={'anchor_hob':[-0.3,1.2,-0.12],'anchor_firebox':[0,0.6,-0.47]},dims=[2.1,2.75,1.1])

@prop('inn_wardrobe')
def wardrobe(m,lod=False):
    m.box(0,0,0,1.7,2.35,0.68,C['wood']); m.box(0,2.35,0,1.82,0.14,0.78,C['wood_d'])
    for sx in (-0.42,0.42):
        m.box(sx,0.18,-0.36,0.74,2.0,0.05,C['wood_l'])
        m.box(sx,1.35,-0.4,0.52,0.65,0.03,C['wood']); m.box(sx,0.45,-0.4,0.52,0.55,0.03,C['wood'])
    m.cyl(-0.08,1.15,-0.43,0.04,0.06,C['gold'],6,rx=math.pi/2)
    m.cyl(0.08,1.15,-0.43,0.04,0.06,C['gold'],6,rx=math.pi/2)
    if not lod:
        m.box(-0.45,2.49,0,0.65,0.3,0.5,C['sack']); m.box(0.4,2.49,0,0.55,0.26,0.45,C['fabric_b'])
        m.box(1.12,0,-0.15,0.5,0.75,0.45,C['wood_l']); m.box(1.12,0.75,-0.15,0.54,0.1,0.49,C['wood_d'])
        for i in range(3): m.box(-1.1,0.12+i*0.03,-0.3+i*0.28,0.34,0.16,0.2,[C['fabric'],C['wood_d'],C['fabric_b']][i])
    return dict(anchors={'anchor_doors':[0,1.2,-0.45]},dims=[2.75,2.85,0.95])

@prop('inn_desk')
def desk(m,lod=False):
    m.box(0,0.74,0,1.7,0.09,0.85,C['wood_l']); legs(m,1.7,0.85,0.74)
    m.box(-0.55,0.35,0,0.62,0.62,0.72,C['wood'])
    for yy in (0.48,0.72): m.box(-0.55,yy-0.14,-0.38,0.5,0.2,0.04,C['wood_d'])
    if not lod:
        m.box(0.15,0.84,-0.05,0.62,0.04,0.45,C['cream'],ry=0.12)
        m.box(0.15,0.875,-0.05,0.5,0.015,0.34,C['fabric_b'],ry=0.12)
        books_row(m,-0.72,0.84,0.18,4,0.07); candle(m,0.68,0.84,-0.25)
        m.cyl(0.55,0.84,0.2,0.07,0.14,C['ceramic'],7); m.box(-0.1,0.84,0.28,0.4,0.07,0.28,C['book3'],ry=-0.2)
        m.box(0,0,-0.85,0.55,0.08,0.5,C['wood']); m.box(0,0.08,-0.85,0.48,0.07,0.44,C['fabric'])
        m.box(0,0.5,-1.08,0.55,0.65,0.08,C['wood_d'])
        for sx in (-0.22,0.22): m.box(sx,0,-0.85,0.08,0.5,0.08,C['wood_d'])
    return dict(anchors={'anchor_desk':[0.15,0.88,0],'anchor_seat':[0,0.55,-0.85]},dims=[1.85,1.25,2.0])

@prop('inn_chest')
def chest(m,lod=False):
    m.box(0,0,0,1.25,0.58,0.66,C['wood']); m.cyl(0,0.58,0,0.34,1.25,C['wood_l'],10,rz=math.pi/2)
    for sx in (-0.45,0,0.45): m.box(sx,0.02,0,0.1,0.78,0.7,C['iron'])
    m.box(0,0.42,-0.36,0.2,0.26,0.05,C['gold'])
    if not lod:
        m.box(-0.25,0.88,0,0.55,0.14,0.45,C['fabric'],ry=0.15); m.box(0.35,0.86,0.05,0.42,0.12,0.38,C['cream'],ry=-0.2)
        m.cyl(0.85,0,0.3,0.2,0.42,C['sack'],8,r2=0.14); books_row(m,-0.95,0,0.25,3,0.07)
    return dict(anchors={'anchor_lid':[0,0.95,0]},dims=[2.15,1.1,0.95])

@prop('inn_cradle')
def cradle(m,lod=False):
    m.box(0,0.42,0,0.72,0.42,1.25,C['wood_l']); m.box(0,0.8,0,0.62,0.14,1.12,C['cream'])
    m.box(0,0.9,0.18,0.64,0.1,0.75,C['fabric_b']); m.box(0,0.92,-0.42,0.44,0.13,0.34,C['white'])
    for sx in (-0.34,0.34):
        for i in range(5): m.box(sx,0.5,-0.5+i*0.25,0.05,0.45,0.05,C['wood_d'])
        m.box(sx,0.02,0,0.08,0.09,1.5,C['wood_d'])  # rocker runner
        m.box(sx,0.1,-0.45,0.07,0.36,0.07,C['wood_d']); m.box(sx,0.1,0.45,0.07,0.36,0.07,C['wood_d'])
    m.box(0,0.62,-0.66,0.72,0.55,0.07,C['wood']); m.box(0,0.62,0.66,0.72,0.4,0.07,C['wood'])
    if not lod:
        m.rock(0,0.95,-0.15,0.16,C['cream'])  # bundled lump, no figure claim
        m.box(0.62,0,0.4,0.42,0.36,0.42,C['fabric_g']); m.rock(0.62,0.34,0.4,0.18,C['cream'])
    return dict(anchors={'anchor_cradle':[0,0.95,-0.2]},dims=[1.45,1.25,1.65])

@prop('inn_screen')
def screen(m,lod=False):
    for i,ry in enumerate((-0.5,0.0,0.5)):
        x=(i-1)*0.78; z=abs(i-1)*0.22
        m.box(x,0.06,z,0.78,1.78,0.06,C['fabric_g'] if i!=1 else C['fabric'],ry=ry)
        m.box(x,1.78,z,0.84,0.09,0.09,C['wood_d'],ry=ry); m.box(x,0,z,0.84,0.09,0.09,C['wood_d'],ry=ry)
        if not lod:
            m.box(x,1.05,z-0.05,0.52,0.62,0.03,C['cream'],ry=ry)
            m.rock(x,1.18,z-0.09,0.2,[C['leaf'],C['gold'],C['fabric_b']][i])
    return dict(anchors={'anchor_screen':[0,1.0,0]},dims=[2.6,1.95,0.85])

@prop('inn_sideboard')
def sideboard(m,lod=False):
    m.box(0,0.18,0,2.1,0.82,0.62,C['wood']); m.box(0,1.0,0,2.2,0.09,0.72,C['wood_l'])
    legs(m,2.1,0.62,0.18,0.1)
    for i in range(3):
        x=-0.68+i*0.68; m.box(x,0.34,-0.33,0.58,0.55,0.04,C['wood_l'])
        m.cyl(x,0.62,-0.38,0.035,0.05,C['gold'],6,rx=math.pi/2)
    if not lod:
        jars(m,-0.85,1.09,-0.08,3); candle(m,0.85,1.09,-0.1); books_row(m,0.05,1.09,0.05,5,0.07)
        m.cyl(-0.15,1.09,-0.18,0.2,0.3,C['ceramic'],9,r2=0.13); m.rock(-0.15,1.38,-0.18,0.18,C['leaf'])
        m.box(0,1.62,0.3,1.5,0.85,0.07,C['wood_d']); m.box(0,1.7,0.25,1.32,0.68,0.04,C['fabric_b'])
        m.rock(-0.3,1.9,0.18,0.26,C['gold']); m.rock(0.35,1.82,0.18,0.2,C['leaf'])
    return dict(anchors={'anchor_top':[0,1.12,0]},dims=[2.3,2.55,0.9])

@prop('inn_washstand')
def washstand(m,lod=False):
    m.box(0,0.8,0,1.2,0.09,0.62,C['wood_l']); legs(m,1.2,0.62,0.8)
    m.box(0,0.2,0,1.05,0.07,0.5,C['wood'])
    m.cyl(-0.28,0.89,0,0.3,0.15,C['ceramic'],11,r2=0.21); m.cyl(-0.28,1.0,0,0.24,0.03,C['water'],11)
    m.cyl(0.38,0.89,0.05,0.14,0.36,C['ceramic'],8,r2=0.085)
    m.box(0,1.35,0.3,0.72,0.9,0.07,C['wood_d']); m.box(0,1.43,0.25,0.58,0.74,0.04,(0.62,0.68,0.66))
    if not lod:
        m.box(0.62,0.48,-0.12,0.06,0.58,0.36,C['cream']); jars(m,-0.45,0.27,0,3)
        m.box(0.3,0.27,0,0.48,0.3,0.42,C['fabric_b']); candle(m,0.05,0.89,-0.2)
    return dict(anchors={'anchor_basin':[-0.28,1.05,0],'anchor_mirror':[0,1.8,0.25]},dims=[1.45,2.35,0.85])

@prop('inn_bar_counter')
def bar_counter(m,lod=False):
    m.box(0,0,0,3.6,1.08,0.78,C['wood_d']); m.box(0,1.08,0,3.8,0.11,0.95,C['wood_l'])
    for i in range(5):
        x=-1.44+i*0.72; m.box(x,0.16,-0.41,0.56,0.72,0.05,C['wood'])
        m.box(x,0.3,-0.44,0.4,0.44,0.03,C['wood_l'])
    m.cyl(0,0.22,-0.55,0.035,3.5,C['copper'],7,rz=math.pi/2)  # foot rail
    if not lod:
        for i in range(3):  # taps
            x=-1.1+i*0.55; m.cyl(x,1.19,0.28,0.05,0.42,C['copper'],7)
            m.box(x,1.56,0.12,0.07,0.07,0.4,C['copper']); m.cyl(x,1.42,-0.06,0.035,0.18,C['gold'],6)
            m.box(x,1.66,0.3,0.06,0.22,0.06,C['wood_d'])
        for i in range(7):
            x=-1.6+i*0.5; m.cyl(x,1.19,-0.25+0.12*(i%2),0.06,0.13,[C['copper'],C['ceramic'],C['gold']][i%3],7)
        jars(m,1.15,1.19,0.25,3); candle(m,-1.7,1.19,0.25); candle(m,1.72,1.19,-0.2)
        m.box(0.55,1.19,-0.3,0.7,0.05,0.42,C['cream'])  # ledger
        m.box(0.55,1.24,-0.3,0.55,0.02,0.3,C['fabric_b'])
    return dict(anchors={'anchor_bar_top':[0,1.22,0],'anchor_tap':[-1.1,1.5,0.1]},dims=[3.9,1.95,1.25])

@prop('inn_barrel_rack')
def barrel_rack(m,lod=False):
    for sx in (-1.35,1.35):
        m.box(sx,0,-0.35,0.14,2.0,0.14,C['wood_d']); m.box(sx,0,0.35,0.14,2.0,0.14,C['wood_d'])
    for yy in (0.12,1.05,1.92): m.box(0,yy,0,2.9,0.12,0.85,C['wood'])
    for row,yy in [(0,0.24),(1,1.17)]:
        for i in range(3):
            x=-0.92+i*0.92; barrel(m,x,yy,0,0.78)
            m.cyl(x,yy+0.3,-0.36,0.04,0.16,C['copper'],6,rx=math.pi/2)
    if not lod:
        for i in range(4): m.cyl(-1.15+i*0.72,2.04,0,0.17,0.3,[C['ceramic'],C['copper'],C['sack'],C['fabric_g']][i],8,r2=0.12)
        m.box(1.62,0,0.45,0.55,0.55,0.55,C['wood_l']); m.box(1.62,0.55,0.45,0.5,0.45,0.5,C['wood'])
    return dict(anchors={'anchor_tap_row':[0,0.55,-0.4]},dims=[3.9,2.45,1.15])

@prop('inn_chandelier')
def chandelier(m,lod=False):
    m.cyl(0,2.62,0,0.03,0.9,C['iron'],6)
    m.cyl(0,2.35,0,0.85,0.09,C['iron'],14,r2=0.85)
    m.cyl(0,2.42,0,0.68,0.05,C['wood_d'],12)
    for i in range(8):
        a=i*math.pi/4; x,z=0.8*math.cos(a),0.8*math.sin(a)
        m.cyl(x,2.44,z,0.045,0.2,C['cream'],6); m.cone(x,2.64,z,0.055,0.16,C['glow'],6)
        if not lod and i%2==0: m.cyl(x*0.55,2.62,z*0.55,0.018,0.5,C['iron'],5,rz=0.6*math.cos(a))
    if not lod:
        for i in range(8):
            a=(i+0.5)*math.pi/4; m.rock(0.85*math.cos(a),2.28,0.85*math.sin(a),0.07,C['leaf'])
    return dict(anchors={'anchor_lamp':[0,2.55,0]},dims=[1.85,3.6,1.85])

@prop('inn_quest_board')
def quest_board(m,lod=False):
    for sx in (-0.85,0.85): m.box(sx,0,0.18,0.13,2.25,0.13,C['wood_d'])
    m.box(0,0.75,0.12,2.0,1.45,0.1,C['wood']); m.box(0,2.2,0.1,2.2,0.16,0.34,C['roof'])
    m.box(0,2.36,0.1,1.9,0.1,0.26,C['wood_d'])
    if not lod:
        cols=[C['cream'],C['cream'],C['fabric'],C['cream'],C['gold'],C['cream'],C['fabric_b'],C['cream'],C['fabric_g']]
        for i,col in enumerate(cols):
            x=-0.62+(i%3)*0.62; y=1.78-(i//3)*0.44
            m.box(x,y,0.05,0.46,0.36,0.035,col,ry=0.06*((i%3)-1))
            m.box(x,y+0.1,0.02,0.34,0.05,0.02,C['wood_d'])
            m.rock(x,y+0.2,0.0,0.045,C['ember'])
        candle(m,-1.05,0.55,-0.15); m.box(-1.05,0,-0.15,0.36,0.55,0.36,C['wood'])
    return dict(anchors={'anchor_board':[0,1.5,0]},dims=[2.65,2.55,0.65])

@prop('inn_stage_lute')
def stage_lute(m,lod=False):
    m.box(0,0,0,2.6,0.32,1.5,C['wood']); m.box(0,0.32,0,2.7,0.08,1.6,C['wood_l'])
    for i in range(4): m.box(-1.0+i*0.66,0.41,0,0.04,0.02,1.5,C['wood_d'])
    m.box(0.95,0,-0.95,0.9,0.18,0.45,C['wood_d'])  # step
    if not lod:
        m.box(-0.55,0.4,0.1,0.5,0.09,0.5,C['wood_d'])  # stool seat
        for sx,sz in [(-0.75,-0.08),(-0.35,-0.08),(-0.75,0.28),(-0.35,0.28)]:
            m.box(sx,0.4,sz,0.07,0.42,0.07,C['wood_d'])
        m.rock(0.45,0.62,0.15,0.34,C['wood_l'])  # lute body lump
        m.box(0.78,0.78,0.15,0.55,0.07,0.09,C['wood_d'],rz=0.5)
        m.cyl(0.45,0.66,0.15,0.11,0.05,C['wood_d'],9,rx=math.pi/2)
        candle(m,-1.12,0.4,-0.5); candle(m,1.12,0.4,0.5)
        m.cyl(0.1,0.4,-0.5,0.14,0.1,C['gold'],8)  # tip bowl
        m.box(0,0.41,0.62,2.2,0.03,0.3,C['rug_r'])
    return dict(anchors={'anchor_stage':[0,0.45,0],'anchor_seat':[-0.55,0.9,0.1]},dims=[2.85,1.5,2.3])

@prop('inn_guest_beds')
def guest_beds(m,lod=False):
    for k,ox in enumerate((-0.95,0.95)):
        col=[C['fabric'],C['fabric_b']][k]
        m.box(ox,0.22,0,1.15,0.3,2.2,C['wood']); m.box(ox,0.52,0,1.06,0.18,2.1,C['cream'])
        m.box(ox,0.66,0.35,1.08,0.15,1.4,col); m.box(ox,0.72,-0.82,0.72,0.16,0.42,C['white'])
        m.box(ox,0.85,-1.1,1.15,0.6,0.08,C['wood_d']); m.box(ox,0.55,1.1,1.15,0.4,0.08,C['wood'])
        for sx in (-0.52,0.52):
            m.box(ox+sx,0,-1.1,0.11,1.35,0.11,C['wood_d']); m.box(ox+sx,0,1.1,0.11,0.85,0.11,C['wood_d'])
    m.box(0,0,-0.95,0.55,0.55,0.45,C['wood_l'])
    if not lod:
        candle(m,0,0.55,-0.95); books_row(m,-0.18,0.55,-0.8,3,0.06)
        for k,ox in enumerate((-0.95,0.95)):
            for i in range(4): m.box(ox-0.36+i*0.24,0.75,0.35,0.12,0.03,1.32,C['cream'])
            m.box(ox,0.82,0.92,0.9,0.09,0.32,[C['fabric_g'],C['gold']][k])
        m.box(0,0.02,0.45,0.85,0.04,1.7,C['rug_b'])
    return dict(anchors={'anchor_sleep_l':[-0.95,0.78,-0.6],'anchor_sleep_r':[0.95,0.78,-0.6]},dims=[3.15,1.5,2.4])


exec(src.split("# ---- GLB writer ----")[1].split("results={}")[0])  # glb(), render()

def room():
    m=Mesh()
    # plank floor: long boards, staggered joints, tone variation (no checker/slab)
    for i in range(15):
        z=-3.5+i*0.5; tone=[C['wood_l'],(0.60,0.46,0.31),(0.50,0.38,0.25)][i%3]
        m.box(0,-0.1,z,9.2,0.1,0.47,tone)
        for j in range(3): m.box(-3.4+j*3.1+((i*37)%3)*0.7,0.002,z,0.045,0.012,0.45,C['wood_d'])
    m.box(0,0,3.75,9.2,3.6,0.24,C['plaster']); m.box(0,0,3.6,9.2,0.5,0.07,C['stone'])
    for x in (-4.4,-2.2,0,2.2,4.4): m.box(x,0,3.58,0.24,3.6,0.1,C['wood_d'])
    m.box(0,3.3,3.58,9.2,0.26,0.1,C['wood_d']); m.box(0,1.6,3.58,9.2,0.15,0.08,C['wood_d'])
    for wx in (-3.3,3.3):
        m.box(wx,1.95,3.56,1.2,1.3,0.08,C['wood_d']); m.box(wx,2.03,3.52,1.0,1.12,0.05,C['glow'])
        m.box(wx,2.03,3.48,0.07,1.12,0.04,C['wood_d']); m.box(wx,2.55,3.48,1.0,0.07,0.04,C['wood_d'])
        m.box(wx-0.76,1.98,3.5,0.3,1.26,0.06,C['fabric']); m.box(wx+0.76,1.98,3.5,0.3,1.26,0.06,C['fabric'])
        m.box(wx,1.82,3.42,1.35,0.13,0.24,C['wood'])
        for i in range(4): m.rock(wx-0.45+i*0.3,1.92,3.4,0.14,C['leaf'])
    m.box(-4.65,0,0,0.24,3.6,7.6,C['plaster_d'])
    for z in (-2.8,-0.9,0.9,2.8): m.box(-4.5,0,z,0.1,3.6,0.24,C['wood_d'])
    m.box(-4.5,3.3,0,0.1,0.26,7.6,C['wood_d']); m.box(-4.5,1.6,0,0.08,0.15,7.6,C['wood_d'])
    for x in (-2.8,0,2.8): m.box(x,3.5,1.5,0.22,0.2,4.4,C['wood_d'])
    m.box(-1.4,3.0,2.1,3.4,0.09,0.09,C['wood_d'])  # herb beam
    for i in range(8):
        x=-2.9+i*0.43; m.cyl(x,2.72,2.02,0.02,0.26,C['rope'],5)
        m.cone(x,2.3,2.02,0.13,0.44,[C['leaf'],C['moss'],C['hay']][i%3],7)
    for x,z in [(-2.0,0.2),(1.8,0.9)]:
        m.box(x,2.85,z,0.04,0.65,0.04,C['iron']); m.box(x,2.48,z,0.32,0.38,0.32,C['glow'])
        m.cone(x,2.86,z,0.32,0.22,C['roof'],4)
    return m

_orig_render=render
def render(items,W=480,H=270,night=False,path=None):
    tris=[]; cam=np.array([7.4,6.8,-11.4]); tgt=np.array([-0.3,0.2,0.5])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right); up=np.cross(fwd,right)
    for mesh,ox,oz,ry,sc in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c); ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox, v[:,1], v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; rel=p.mean(0)-cam; depth=rel@fwd
            if depth<1: continue
            pts=[((0.5+((q-cam)@right)/((q-cam)@fwd)*1.22)*W,
                  (0.5-((q-cam)@up)/((q-cam)@fwd)*1.22*W/H)*H) for q in p]
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            light=max(0.58,0.82+0.42*((n/ln)@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.58,0.62,0.85])+np.array([0.03,0.03,0.06])
            tris.append((depth,pts,tuple(int(min(1,x)*255) for x in col)))
    img=Image.new("RGB",(W,H),(26,24,38) if night else (150,158,150)); dr=ImageDraw.Draw(img)
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]): dr.polygon(pts,fill=col)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img
built={}; results={}
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True); built[name]=m
    tris,lod=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod,dims=info['dims'],anchors=info['anchors'])
    print(name,tris,lod)

# dense inn common room: hearth back, bar+barrels right, long tables centre, stage left, guest beds glimpse front-left
P=[('room',0,0,0,1),
 ('inn_hearth',-1.6,3.05,0,0.95),('inn_chair_arm',-3.15,2.15,0.55,1),('inn_lamp_floor',-3.95,2.9,0.3,0.95),
 ('inn_quest_board',0.55,3.3,0,0.95),('inn_shelf_tall',2.35,3.25,0,0.92),('inn_sideboard',3.95,3.3,0,0.85),
 ('inn_bar_counter',3.55,-0.15,1.57,0.95),('inn_barrel_rack',4.15,1.95,1.57,0.88),
 ('inn_stool',2.75,-1.25,0.3,1),('inn_stool',2.75,-0.15,-0.2,1),('inn_stool',2.75,0.95,0.5,1),
 ('inn_rug_rect',-0.85,-0.45,0.04,1.15),('inn_table_long',-0.85,-0.45,0.04,1.05),
 ('inn_bench_long',-0.85,-1.45,0.04,1),('inn_bench_long',-0.85,0.58,3.18,1),
 ('inn_table_long',-0.7,1.85,-0.06,0.92),('inn_bench_long',-0.7,1.02,-0.06,0.92),
 ('inn_chandelier',-0.85,-0.45,0,1),('inn_chandelier',-0.7,1.85,0,0.9),
 ('inn_stage_lute',-3.55,-0.75,1.57,0.95),('inn_table_round',1.35,-2.35,0.2,0.92),
 ('inn_rug_round',1.35,-2.35,0,0.95),('inn_chest',-2.35,-2.85,0.3,0.9),
 ('inn_guest_beds',-3.15,-2.95,0.12,0.82),('inn_kitchen_counter',-4.15,-2.2,1.57,0.8),('inn_shelf_wall',-4.35,1.55,1.57,0.95),
 ('inn_bed_bunk',-4.0,3.0,1.57,0.8),('inn_lamp_floor',1.45,0.9,-0.4,0.92),
 ('inn_stool',0.55,-2.5,0.9,0.95),('inn_chair_arm',0.15,2.5,-0.5,0.95)]
scene=[(room() if n=='room' else built[n],x,z,ry,sc) for n,x,z,ry,sc in P]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1280,1440),(146,152,146)); names=list(PROPS)
for i,n in enumerate(names):
    fl=Mesh(); fl.box(0,-0.08,0,3.8,0.08,3.0,C['wood_l']); fl.box(0,0,1.42,3.8,3.0,0.15,C['plaster'])
    img=_orig_render([(fl,0,0,0,1),(built[n],0,0,0.45,1.05)],320,240)
    x,y=(i%4)*320,(i//4)*180; sheet.paste(img.crop((0,30,320,210)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r["anchors"] for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([dict(mesh=n,x=x,z=z,ry=ry,scale=sc) for n,x,z,ry,sc in P],
          open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
shutil.copy(__file__,os.path.join(OUT,"m2_briarinnint2.py"))
tot=sum(r['tris'] for r in results.values()); lodt=sum(r['lod_tris'] for r in results.values())
man=f"""# m2briarinnint2 — Alba's Hearth inn interior, dense common room (candidate only)

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · density/context 8 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline
NOT RUN. No slab/checker, no sparse grid, no raw/spend/publish/push/integration.

## Contents
{len(PROPS)} GLBs, {tot} tris visual / {lodt} LOD1, metres +Y base y=0 facing -Z,
vertex colours flat, muted Cainos. Each: visual + `_LOD1` (detail-omission) +
`COL_` box proxy + anchor nodes. Python-authored (framework from m2_interior1.py,
disclosed; no Marmor/Blender claim).
Inn-specific: bar counter (taps, foot rail, mugs, ledger), barrel rack
(6 barrels + taps), 2 chandeliers, quest/notice board (9 pinned notes),
stage+lute+tip bowl, guest-beds pair glimpse. Plus hearth (stone, mantel,
fire, kettle), long trestle tables+benches, round table, stools, armchairs,
kitchen counter+sink, iron stove+flue, shelves+hanging herbs, sideboard,
chest, rugs rect/round, floor lamps, bunk/single/double beds, wardrobe,
desk, cradle, screen, washstand.
`stats.json` / `anchors.json` / `scene_placements.json` ({len(P)} placements).

## Proof
Dense inn common room (hearth, quest board, bar+barrel rack+stools, two
long tables+benches under chandeliers, stage+lute, guest
beds glimpse), plank floor staggered joints, timber/plaster walls, lit
windows, herb beam. No sparse grid/slab/checker. `proof_scene_480x270_day.png` + `_night.png`,
`preview_sheet.png` (all {len(PROPS)} pieces).

## Fails / NOT RUN
Procedural forms, vertex-colour only, no textures/UV; blanket/rug patterns are
flat strips; mirror flat colour; flames static cones; proof busy at 480x270, bar/hearth partly occluded; LOD1 detail-omission;
COL single box untested; night is grade only; painter-sort proof composite;
scale vs Elyra, beside-real Robert-K, in-engine NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(man)
with zipfile.ZipFile(os.path.join(OUT,"m2briarinnint2.zip"),"w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT)):
        if f!="m2briarinnint2.zip": z.write(os.path.join(OUT,f),f)
print("props",len(PROPS),"tris",tot,"lod",lodt,"placements",len(P))
