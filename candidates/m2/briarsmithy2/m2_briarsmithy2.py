#!/usr/bin/env python3
"""M2 Briarford smithy exterior + cutaway interior — Robert-K 3D pixel, muted
Cainos, vertex colours, dense. Open forge bay front (low facade + posts + beam)
so forge/anvil/bellows/quench/racks read; stone base, timber, shingle roof,
big chimney, lit windows, hanging anvil sign, organic yard.
Scaffold adapted from m2_albadoor1.py / m2_interior1.py (disclosed).
Python low-poly, metres +Y base y=0 facing -Z. Candidate only; Robert-K/in-engine
NOT RUN, proof local software raster 480x270. No raw/spend/publish/push."""
import json, math, os, random, shutil, zipfile, hashlib, struct
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2briarsmithy2"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_interior1.py")).read()
exec(src.split("PROPS={}")[0])
OUT=os.path.join(WS,"m2briarsmithy2"); random.seed(41)
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco
exec(src.split("PROPS={}")[1].split("def room():")[0].split("def prop(name):")[1].split("return deco\n",1)[1])
INT=dict(PROPS); PROPS.clear()
STEEL=(0.55,0.57,0.58); COAL=(0.16,0.15,0.14)

@prop('bs_smithy_shell')
def shell(m,lod=False):
    W,D,H=7.6,5.2,3.3
    for i in range(10):  # plank + stone-slab floor mix
        z=-D/2+0.26+i*0.52
        m.box(0,-0.08,z,W,0.09,0.49,C['stone'] if i%3==0 else (C['wood_l'] if i%2 else (0.60,0.46,0.31)))
    m.box(0,0,D/2,W,0.65,0.26,C['stone']); m.box(0,0.6,D/2,W,H-0.6,0.22,C['plaster'])
    for sx in (-W/2,W/2):
        m.box(sx,0,0,0.26,0.65,D,C['stone_d']); m.box(sx,0.6,0,0.22,H-0.6,D,C['plaster_d'])
        for z in (-D/3,0,D/3): m.box(sx*0.99,0,z,0.3,H,0.26,C['wood_d'])
        m.box(sx*0.98,H*0.58,0.4,0.08,1.0,0.9,C['wood_d'])   # side lit window
        m.box(sx*0.96,H*0.63,0.4,0.05,0.85,0.74,C['glow'])
        m.box(sx*0.96,H*0.63,0.4,0.04,0.85,0.07,C['wood_d'])
    seg=(W/2-1.7)  # low front facade, wide open forge bay centre
    for sx in (-(1.7+seg/2),1.7+seg/2):
        m.box(sx,0,-D/2,seg,0.55,0.24,C['stone'])
        m.box(sx,0.55,-D/2,seg,0.6,0.22,C['plaster'])
        m.box(sx,1.12,-D/2-0.03,seg,0.09,0.32,C['wood_d'])
        m.box(sx,1.55,-D/2,0.85,0.95,0.1,C['wood_d'])        # front lit window
        m.box(sx,1.62,-D/2-0.04,0.68,0.8,0.05,C['glow'])
        m.box(sx,1.62,-D/2-0.07,0.06,0.8,0.04,C['wood_d'])
    for sx in (-W/2,-1.78,1.78,W/2): m.cyl(sx,0,-D/2,0.13,H,C['wood_d'],8)
    m.box(0,H-0.14,-D/2,W+0.4,0.3,0.3,C['wood_d']); m.box(0,H-0.14,D/2,W+0.4,0.3,0.3,C['wood_d'])
    for x in (-W/2,-W/4,0,W/4,W/2): m.box(x,0,D/2-0.13,0.24,H,0.1,C['wood_d'])
    m.box(0,H*0.55,D/2-0.13,W,0.18,0.09,C['wood_d'])
    for wx in (-W/4,W/4):  # back lit windows
        m.box(wx,H*0.58,D/2-0.15,0.95,1.05,0.08,C['wood_d'])
        m.box(wx,H*0.63,D/2-0.18,0.78,0.9,0.05,C['glow'])
        m.box(wx,H*0.63,D/2-0.21,0.06,0.9,0.04,C['wood_d'])
    roof=(0.50,0.34,0.24)
    m.prism(0,H,0.5,W+1.0,1.7,D-0.4,roof)
    if not lod:
        for i in range(6):  # shingle rows front slope
            t=i/6; z=0.5-(D-0.4)/2*(1-t); y=H+1.7*t
            m.box(0,y-0.06,z,W+1.05,0.1,0.36,C['wood_d'] if i%2 else roof)
        m.box(0,H+1.65,0.5,W+1.1,0.15,0.32,C['wood_d'])
        # big stone chimney left-of-centre (forge flue) + cap
        m.box(-2.2,H+0.5,1.5,0.95,2.3,0.95,C['stone'])
        m.box(-2.2,H+1.6,1.5,1.05,0.22,1.05,C['stone_d'])
        m.box(-2.2,H+2.75,1.5,1.15,0.16,1.15,C['stone_d'])
        m.box(-2.2,H+2.9,1.5,0.6,0.18,0.6,COAL)
        for sx in (-3.1,3.1):  # beam lanterns + tool hooks on facade
            m.box(sx,H-0.6,-D/2-0.28,0.04,0.5,0.04,C['iron'])
            m.box(sx,H-0.98,-D/2-0.28,0.28,0.36,0.28,C['glow'])
            m.cone(sx,H-0.62,-D/2-0.28,0.28,0.2,C['roof'],4)
        for i,x in enumerate((-3.3,-2.9,2.9,3.3)):  # hanging horseshoes/tools
            m.cyl(x,1.35,-D/2-0.18,0.11,0.05,STEEL,9,rx=math.pi/2)
            m.box(x,1.05,-D/2-0.18,0.05,0.35,0.05,C['wood_d'])
    return dict(anchors={'anchor_forge_bay':[0,0,-2.6],'anchor_chimney':[-2.2,6.2,1.5],
        'anchor_lantern_l':[-3.1,2.4,-2.88],'anchor_lantern_r':[3.1,2.4,-2.88],
        'anchor_sign':[2.6,2.5,-3.0]},dims=[8.7,6.3,6.2])

@prop('bs_forge')
def forge(m,lod=False):
    m.box(0,0,0.25,2.2,0.85,1.5,C['stone'])                  # stone forge body
    m.box(0,0.85,0.25,2.35,0.14,1.65,C['stone_l'])
    for sx in (-0.95,0.95): m.box(sx,0.95,0.55,0.3,1.5,0.9,C['stone_d'])  # cheeks
    m.box(0,2.35,0.55,2.2,0.25,1.0,C['stone'])               # hood lintel
    m.prism(0,2.55,0.55,1.9,0.8,1.1,C['stone_d'])            # hood taper
    m.box(0,3.3,0.55,0.75,0.9,0.75,C['stone'])               # flue stub to chimney
    m.box(0,0.92,-0.05,1.35,0.16,0.85,COAL)                  # coal bed
    rng=random.Random(7)
    for i in range(16 if not lod else 7):                     # glowing coals
        m.rock(rng.uniform(-0.55,0.55),0.98,rng.uniform(-0.35,0.25),rng.uniform(0.09,0.16),
               C['ember'] if i%3 else (1.0,0.62,0.2))
    m.cone(0,1.05,-0.05,0.34,0.62,C['ember'],7)              # flame mass (static)
    m.cone(0.12,1.1,-0.12,0.2,0.5,C['glow'],7)
    if not lod:
        for i in range(5):  # glowing workpiece bars + tongs on forge lip
            m.box(-0.7+i*0.16,1.02,-0.55,0.06,0.05,0.7,C['ember'] if i==2 else STEEL,ry=0.12*(i-2))
        m.box(0.85,1.0,-0.5,0.05,0.04,0.75,C['iron'],ry=0.3); m.box(0.95,1.0,-0.5,0.05,0.04,0.75,C['iron'],ry=0.42)
        barrel(m,-1.45,0.35,0.85); crate(m,1.5,0,0.45,0.55,0.3)
        for i in range(4): m.rock(-1.35+i*0.22,0,-0.45,0.14,COAL)  # coal spill
    return dict(anchors={'anchor_fire':[0,1.2,-0.05],'anchor_flue':[0,4.2,0.55],
        'anchor_workpiece':[0,1.05,-0.55]},dims=[3.4,4.2,2.2])

@prop('bs_anvil')
def anvil(m,lod=False):
    m.cyl(0,0,0,0.42,0.55,C['wood_d'],9,r2=0.38)             # stump
    m.cyl(0,0.55,0,0.4,0.06,C['wood_l'],9)
    m.box(0,0.61,0,0.62,0.16,0.4,C['iron'])                  # foot
    m.box(0,0.77,0,0.34,0.2,0.3,C['iron'])                   # waist
    m.box(-0.05,0.97,0,0.95,0.2,0.36,STEEL)                  # face plate
    m.cone(0.72,0.97,0,0.17,0.55,STEEL,8)                    # horn approx (up cone, rotated below via boxes)
    m.box(0.62,1.0,0,0.42,0.14,0.24,STEEL,rz=-0.18)          # horn taper
    m.box(-0.62,0.97,0,0.22,0.2,0.36,C['iron'])              # heel
    if not lod:
        m.box(0.05,1.18,0,0.55,0.05,0.09,C['ember'],ry=0.15) # hot workpiece
        m.box(0.42,0.62,0.38,0.07,0.5,0.07,C['wood'],rz=0.5) # hammer handle leaning
        m.box(0.58,1.05,0.38,0.24,0.14,0.14,C['iron'],rz=0.5)
        for i in range(3): m.cyl(-0.55+i*0.2,0.02,0.55,0.09,0.04,STEEL,8)  # horseshoes ground
    return dict(anchors={'anchor_anvil_face':[0,1.17,0],'anchor_hammer':[0.5,0.9,0.38]},dims=[1.9,1.35,1.3])

@prop('bs_bellows')
def bellows(m,lod=False):
    for sx in (-0.55,0.55): m.box(sx,0,0,0.12,0.95,0.12,C['wood_d'])  # stand legs
    m.box(0,0.9,0,1.35,0.1,0.55,C['wood'])
    m.box(0,1.0,0,1.5,0.14,0.78,C['wood_l'],rz=0.10)         # lower board
    m.box(0,1.28,0,1.42,0.3,0.68,C['fabric'],rz=0.10)        # leather bag
    m.box(0,1.58,0,1.5,0.14,0.78,C['wood_l'],rz=0.22)        # upper board raised
    m.box(-0.95,1.62,0,0.55,0.09,0.16,C['wood_d'],rz=0.22)   # handle
    m.cyl(0.92,1.08,0,0.09,0.55,C['iron'],8,rz=math.pi/2.25) # nozzle toward forge
    if not lod:
        for i in range(4): m.box(-0.5+i*0.34,1.3,0.37,0.06,0.34,0.04,C['rope'],rz=0.1)
        m.box(0.25,0.35,0.42,0.05,0.7,0.05,C['wood'],rz=-0.35)  # pump lever
        crate(m,-0.75,0,0.65,0.5,0.2)
    return dict(anchors={'anchor_nozzle':[1.15,1.25,0],'anchor_handle':[-1.2,1.75,0]},dims=[2.7,1.95,1.5])

@prop('bs_quench')
def quench(m,lod=False):
    m.box(0,0,0,1.7,0.62,0.72,C['wood'])                     # trough body
    for sx in (-0.8,0.8): m.box(sx,0,0,0.12,0.72,0.8,C['wood_d'])
    for y in (0.14,0.48): m.box(0,y,0.38,1.74,0.07,0.04,C['iron']); m.box(0,y,-0.38,1.74,0.07,0.04,C['iron'])
    m.box(0,0.56,0,1.52,0.07,0.56,C['water'])                # water surface
    if not lod:
        for i in range(3):  # steam wisps (static pale cones) + dipped blade
            m.cone(-0.4+i*0.4,0.66,0,0.13,0.42,C['cream'],6)
        m.box(0.55,0.62,0.1,0.07,0.5,0.03,STEEL,rz=0.45)
        m.box(0.78,1.02,0.1,0.2,0.07,0.07,C['wood_d'],rz=0.45)
        barrel(m,1.25,0.15,0.8)
        m.cyl(-1.15,0,0.3,0.24,0.42,C['copper'],8,r2=0.19)  # bucket
    return dict(anchors={'anchor_water':[0,0.63,0],'anchor_steam':[0,1.0,0]},dims=[3.1,1.25,1.3])

def blade(m,x,y,z,ry=0.0,lean=0.0):
    m.box(x,y,z,0.07,0.85,0.025,STEEL,ry=ry,rz=lean)
    m.box(x,y+0.85,z,0.2,0.06,0.06,C['gold'],ry=ry,rz=lean)  # guard
    m.box(x,y+0.91,z,0.06,0.2,0.06,C['wood_d'],ry=ry,rz=lean)
    m.cyl(x,y+1.11,z,0.05,0.07,C['gold'],7)

@prop('bs_weapon_rack')
def rack(m,lod=False):
    for sx in (-0.95,0.95): m.box(sx,0,0,0.12,1.85,0.12,C['wood_d'])
    m.box(0,1.72,0,2.05,0.12,0.14,C['wood']); m.box(0,0.55,0,2.05,0.1,0.3,C['wood'])
    m.box(0,0,0.12,2.05,0.12,0.5,C['wood_d'])
    for i,x in enumerate((-0.75,-0.38,0.0,0.38,0.75)):
        if i%2:  # spear / axe alternating with swords
            m.cyl(x,0.1,0.05,0.035,1.75,C['wood'],7)
            m.cone(x,1.85,0.05,0.09,0.32,STEEL,6)
        else: blade(m,x,0.55,-0.02,lean=0.06*(i-2))
    if not lod:
        for i,x in enumerate((-0.6,0.6)):  # round shields leaning
            m.cyl(x,0.06,0.42,0.34,0.07,C['fabric'] if i else C['fabric_b'],10,rx=math.pi/2.3)
            m.cyl(x,0.3,0.5,0.11,0.09,STEEL,8,rx=math.pi/2.3)
        crate(m,1.35,0,0.3,0.5,-0.25)
    return dict(anchors={'anchor_rack_centre':[0,1.0,0]},dims=[3.0,2.25,1.2])

@prop('bs_workbench')
def bench(m,lod=False):
    m.box(0,0.82,0,2.3,0.13,0.85,C['wood_l'])
    for sx in (-1.0,1.0):
        for sz in (-0.32,0.32): m.box(sx,0,sz,0.14,0.82,0.14,C['wood_d'])
    m.box(0,0.18,0,2.1,0.09,0.7,C['wood'])                   # lower shelf
    m.box(-0.85,0.95,-0.2,0.45,0.28,0.4,C['iron'])           # vice block
    m.box(-0.85,1.23,-0.2,0.08,0.3,0.05,STEEL)               # clamped blade
    if not lod:
        for i in range(4):  # hammers/files laid out
            x=-0.25+i*0.38
            m.box(x,0.97,0.18,0.05,0.04,0.5,C['wood'],ry=0.15*(i-1))
            m.box(x,0.97,-0.08,0.16,0.09,0.12,C['iron'],ry=0.15*(i-1))
        jars(m,0.72,0.95,-0.25,3); candle(m,1.0,0.95,0.25)
        crate(m,-0.6,0.23,0,0.45,0.15); barrel(m,1.45,0.1,0.75)
        for i in range(3): m.box(0.35+i*0.3,0.27,0,0.22,0.14,0.5,STEEL)  # ingots shelf
    return dict(anchors={'anchor_bench_top':[0,0.95,0],'anchor_vice':[-0.85,1.25,-0.2]},dims=[3.4,1.6,1.4])

@prop('bs_grindstone')
def grind(m,lod=False):
    for sx in (-0.42,0.42):
        m.box(sx,0,0,0.13,1.0,0.13,C['wood_d'],rz=0.16 if sx<0 else -0.16)
        m.box(sx,0,0.34,0.13,0.85,0.13,C['wood_d'],rz=0.3 if sx<0 else -0.3)
    m.box(0,0.32,0.1,1.05,0.09,0.6,C['wood'])                # trough/seat
    m.box(0,0.36,0.1,0.9,0.05,0.45,C['water'])
    m.cyl(0,0.62,0,0.46,0.16,C['stone_l'],12,rz=math.pi/2)   # wheel (axis X approx)
    m.cyl(0,0.62,0,0.1,0.3,C['wood_d'],8,rz=math.pi/2)
    if not lod:
        m.box(0.62,0.55,0,0.45,0.06,0.06,C['wood'],rz=-0.4)  # treadle arm
        blade(m,-0.72,0.05,0.42,lean=0.35)
        crate(m,0.85,0,0.45,0.45,0.3)
    return dict(anchors={'anchor_wheel':[0,1.08,0]},dims=[2.2,1.35,1.4])

@prop('bs_coal_pile')
def coal(m,lod=False):
    rng=random.Random(3)
    m.cone(0,0,0,0.95,0.85,COAL,9)
    for i in range(18 if not lod else 8):
        a=rng.uniform(0,6.28); r=rng.uniform(0.2,1.15)
        m.rock(r*math.cos(a),0.02,r*math.sin(a)*0.8,rng.uniform(0.1,0.2),COAL if i%4 else C['stone_d'])
    if not lod:
        m.box(0.95,0,0.55,0.06,0.95,0.06,C['wood'],rz=0.45)  # shovel
        m.box(1.32,0.02,0.55,0.3,0.05,0.34,C['iron'],rz=0.2)
        for i in range(3):  # sacks
            m.cyl(-1.15+i*0.42,0,0.65,0.24,0.5,C['sack'],8,r2=0.16)
            m.cyl(-1.15+i*0.42,0.5,0.65,0.1,0.1,C['rope'],7)
        barrel(m,-1.3,-0.4,0.85)
    return dict(anchors={'anchor_coal_top':[0,0.85,0]},dims=[3.2,0.95,2.2])

@prop('bs_sign_anvil')
def sign(m,lod=False):
    m.cyl(0,0,0,0.09,3.1,C['wood_d'],8)
    m.box(0.55,2.88,0,1.35,0.1,0.1,C['wood_d'])
    m.box(0.28,2.52,0,0.07,0.75,0.07,C['wood_d'],rz=0.7)
    for sx in (0.85,1.25): m.box(sx,2.52,0,0.035,0.36,0.035,C['iron'])
    m.box(1.05,1.62,0,0.82,0.88,0.07,C['wood'])
    m.box(1.05,1.62,-0.055,0.7,0.76,0.03,C['cream'])
    # anvil icon on board
    m.box(1.05,1.78,-0.12,0.5,0.13,0.05,C['iron'])
    m.box(1.32,1.8,-0.12,0.22,0.09,0.05,C['iron'],rz=-0.2)
    m.box(1.05,1.6,-0.12,0.18,0.16,0.05,C['iron'])
    m.box(1.05,1.46,-0.12,0.36,0.1,0.05,C['iron'])
    m.box(0.82,2.02,-0.12,0.3,0.07,0.05,C['wood_d'],rz=0.6)  # hammer icon
    m.box(0.68,2.14,-0.12,0.16,0.11,0.05,C['iron'],rz=0.6)
    if not lod:
        m.box(1.05,2.72,0,0.3,0.3,0.3,C['glow']); m.cone(1.05,3.02,0,0.28,0.2,C['roof'],4)
        m.rock(0.28,0,0.32,0.27,C['stone']); m.rock(-0.32,0,-0.26,0.21,C['stone_d'])
        for i in range(4): m.cone(-0.38+i*0.25,0,0.45,0.09,0.3,C['leaf'],6)
    return dict(anchors={'anchor_sign_board':[1.05,2.05,0],'anchor_lantern':[1.05,2.87,0]},dims=[1.9,3.25,0.9])

@prop('bs_yard')
def yard(m,lod=False):
    rng=random.Random(19)
    for i in range(42 if not lod else 20):  # organic dirt/grass yard, no slab/checker
        x=rng.uniform(-5.2,5.2); z=rng.uniform(-2.3,2.3)
        m.box(x,-0.09,z,rng.uniform(1.2,2.3),0.07,rng.uniform(0.9,1.6),
              [C['dirt'],C['grass'],C['moss']][i%3],ry=rng.uniform(-0.5,0.5))
    for i in range(34 if not lod else 16):  # worn cobble path centre to bay
        t=i/33; x=rng.uniform(-0.85,0.85)*(1-t*0.3); z=-2.3+t*4.4
        m.cyl(x,-0.01,z,rng.uniform(0.15,0.24),0.07,[C['stone'],C['stone_l'],C['stone_d']][i%3],7)
    for sx in (-5.0,5.0):  # side fences, centre open
        for i in range(6):
            z=-2.2+i*0.88; m.box(sx,0,z,0.1,0.9,0.1,C['wood_d'],rz=rng.uniform(-0.04,0.04))
        for y in (0.36,0.7): m.box(sx,y,0,0.06,0.08,4.6,C['wood'])
    if not lod:
        for i in range(7):  # woodpile left
            m.cyl(-4.3+(i%3)*0.3,0.16+(i//3)*0.3,1.55,0.14,1.15,C['wood'] if i%2 else C['wood_l'],7,rx=math.pi/2)
        barrel(m,4.35,1.5,0.9); crate(m,3.6,0,1.65,0.6,0.3); crate(m,3.65,0.6,1.6,0.5,-0.2)
        for i in range(12):
            x=-4.8+i*0.87; z=-2.05 if i%2 else 2.1
            if abs(x)<1.3 and z<0: continue
            m.cone(x,0,z,0.1,0.36,C['leaf'],6)
            if i%4==0: m.cyl(x+0.13,0.32,z,0.05,0.08,C['hay'],6)
    return dict(anchors={'anchor_yard_path':[0,0,0],'anchor_woodpile':[-4.0,0.6,1.55]},dims=[10.6,1.0,5.0])

exec(src.split("# ---- GLB writer ----")[1].split("results={}")[0])
_orig_render=render
def render(items,W=480,H=270,night=False,path=None):
    import numpy as np
    from PIL import Image, ImageDraw
    tris=[]; cam=np.array([9.5,8.5,-17.5]); tgt=np.array([0.0,0.6,0.4])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right); up=np.cross(fwd,right)
    for mesh,ox,oz,ry,sc in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c); ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox, v[:,1], v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; depth=max((q-cam)@fwd for q in p)
            if depth<1: continue
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*1.30)*W,(0.5-(r@up)/d*1.30*W/H)*H))
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.58,0.82+0.42*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.55,0.6,0.88])+np.array([0.05,0.04,0.07])
            tris.append((depth,pts,tuple(int(min(1,x)*255) for x in col)))
    img=Image.new("RGB",(W,H),(24,22,40) if night else (148,160,148)); dr=ImageDraw.Draw(img)
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]): dr.polygon(pts,fill=col)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img

def ground():
    m=Mesh(); rng=random.Random(23)
    for i in range(80):
        x=rng.uniform(-9.5,9.5); z=rng.uniform(-6,6)
        m.box(x,-0.1,z,rng.uniform(1.4,2.6),0.07,rng.uniform(1.0,1.9),
              [C['grass'],C['moss'],(0.42,0.44,0.14)][i%3],ry=rng.uniform(-0.5,0.5))
    for x,z,r in [(-8.4,-2.2,0.7),(8.6,-1.6,0.8),(-8.0,3.8,0.9),(8.2,4.0,0.7),(-5.5,5.8,0.8),(5.8,5.9,0.75)]:
        m.cyl(x,0,z,0.16,1.1,C['wood_d'],7)
        m.cone(x,0.9,z,r*1.5,2.6,C['moss'],8); m.cone(x,2.2,z,r*1.05,2.0,C['leaf'],8)
    return m

built={}; results={}
for name,fn in INT.items():
    m=Mesh(); fn(m); built[name]=m
REUSE=['int_barrels_crates','int_lamp_stand','int_chest','int_chair','int_counter']
reuse_hash={}
for name in REUSE:
    p=os.path.join(WS,"m2interior1",name+".glb")
    reuse_hash[name]=hashlib.sha256(open(p,'rb').read()).hexdigest()
    shutil.copy(p,os.path.join(OUT,name+".glb"))
    assert hashlib.sha256(open(os.path.join(OUT,name+".glb"),'rb').read()).hexdigest()==reuse_hash[name]
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True); built[name]=m
    tris,lod=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod,dims=info['dims'],anchors=info['anchors'],new=True)
    print(name,tris,lod)
for name in REUSE: results[name]=dict(reused_from="m2interior1 verbatim",sha256=reuse_hash[name])

scene=[(ground(),0,0,0,1),
 (built['bs_yard'],0,-3.4,0,1),
 (built['bs_smithy_shell'],0,1.6,0,1),
 (built['bs_forge'],-2.2,2.6,0,1),
 (built['bs_bellows'],-0.55,2.75,0.35,0.95),
 (built['bs_anvil'],0.15,0.35,0.2,1.15),
 (built['bs_quench'],1.85,0.75,-0.15,1),
 (built['bs_weapon_rack'],2.55,3.35,0,1),
 (built['bs_workbench'],0.55,3.55,0,0.95),
 (built['bs_grindstone'],3.6,-1.7,0.5,1),
 (built['bs_coal_pile'],-3.9,-1.85,0.3,1),
 (built['bs_sign_anvil'],2.75,-3.3,0.3,1),
 (built['int_counter'],-3.05,0.15,1.57,0.95),
 (built['int_barrels_crates'],3.35,0.1,0.6,0.9),
 (built['int_barrels_crates'],-4.6,-3.5,0.2,0.9),
 (built['int_chest'],-1.55,3.7,0.1,0.95),
 (built['int_chair'],-2.9,-0.95,2.8,1.0),
 (built['int_lamp_stand'],1.35,-1.15,0,1.0)]
scene_names=['ground','bs_yard','bs_smithy_shell','bs_forge','bs_bellows','bs_anvil',
 'bs_quench','bs_weapon_rack','bs_workbench','bs_grindstone','bs_coal_pile',
 'bs_sign_anvil','int_counter','int_barrels_crates','int_barrels_crates','int_chest',
 'int_chair','int_lamp_stand']
assert len(scene_names)==len(scene)
placements=[dict(mesh=n,x=s[1],z=s[2],ry=s[3],scale=s[4]) for n,s in zip(scene_names,scene)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"))
from PIL import Image, ImageDraw
sheet=Image.new("RGB",(1280,900),(146,152,146)); names=list(PROPS)+REUSE[:5]
for i,n in enumerate(names[:16]):
    fl=Mesh(); fl.box(0,-0.08,0,5.4,0.08,3.6,C['grass']); fl.box(0,0,1.72,5.4,3.6,0.15,C['plaster'])
    img=_orig_render([(fl,0,0,0,1),(built[n],0,0,0.45,0.42 if 'shell' in n else 0.66)],320,240)
    x,y=(i%4)*320,(i//4)*180; sheet.paste(img.crop((0,30,320,210)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet=sheet.crop((0,0,1280,720)); sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r.get("anchors",{}) for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
for f in sorted(os.listdir(OUT)):
    if f.endswith(".glb"):
        b=open(os.path.join(OUT,f),'rb').read()
        magic,ver,ln=struct.unpack("<III",b[:12]); assert magic==0x46546C67 and ln==len(b),f
print("GLB parse OK",sum(1 for f in os.listdir(OUT) if f.endswith('.glb')))
shutil.copy(__file__,os.path.join(OUT,"m2_briarsmithy2.py"))
manifest=f"""# m2briarsmithy2 — Briarford smithy exterior + cutaway interior

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline
NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

## Contents
- {len(PROPS)} new GLBs (visual + `_LOD1` + `COL_` + anchors): smithy shell
  (wide open forge bay, stone base, timber framing, lit front/side/back
  windows, shingle prism roof set back, big stone chimney + cap, beam
  lanterns, horseshoe/tool hooks); forge (stone body, hood + flue stub,
  glowing coal bed, static flame mass, workpiece bars, tongs); anvil on stump
  (face/horn/heel, hot workpiece, hammer, horseshoes); bellows (stand, leather
  bag, raised board, nozzle, pump lever); quench trough (water, steam wisps,
  dipped blade, bucket); weapon rack (swords/spears, shields); workbench
  (vice + clamped blade, hammers/files, ingots, jars, candle); grindstone
  (wheel, trough, treadle); coal pile (shovel, sacks, barrel); hanging anvil
  sign (bracket, chains, lantern); organic yard (dirt/grass patches, worn
  cobble path to bay, side fences, woodpile, crates/barrels — centre open,
  no blank foreground blocker).
- {len(REUSE)} reused verbatim from m2interior1 (sha256 in stats.json):
  {', '.join(REUSE)}.
- Metres +Y base y=0 facing -Z, vertex colours flat, muted Cainos.
  New tris: {sum(r['tris'] for r in results.values() if r.get('new'))}.
- anchors.json / stats.json / scene_placements.json ({len(scene)} placements).
- Proof: smithy scene 480x270 day+night (forge fire/anvil/quench/rack read
  through open bay, sign/grindstone/coal in yard), preview sheet.
  All GLBs re-parsed; day+night visually checked.

## Fails / NOT RUN
- Procedural Python forms (disclosed; scaffold adapted from m2_albadoor1.py /
  m2_interior1.py; not Marmor/Blender), vertex-colour only, no textures/UV.
- Cutaway shell is a proof/integration convention: front is low facade +
  posts + beam with roof set back — not a closed playable building; no door
  leaf/hinge claim, forge flame/steam are static geometry, no animation.
- Anvil horn and grindstone wheel are box/cylinder approximations; sign icon
  is simple geometry, no text; no figures.
- Roof/chimney dominate the 480x270 proof; bellows/workbench partly occluded
  behind anvil/quench, interior reads as dense glimpses.
- Painter-sort proof, night grade/glow composite, not engine lighting.
- COL single-box proxy, LOD1 omission-based; both untested in engine.
- Scale vs Elyra/house kit and beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2briarsmithy2.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT)):
        if f!="m2briarsmithy2.zip": z.write(os.path.join(OUT,f),f)
with zipfile.ZipFile(zp) as z:
    bad=z.testzip(); assert bad is None,bad; print("zip",len(z.namelist()),"entries",os.path.getsize(zp),"bytes testzip clean")
print("new",len(PROPS),"reuse",len(REUSE),"placements",len(scene))
