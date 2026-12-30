#!/usr/bin/env python3
"""M2 Alba interior — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
Great hearth hero, long communal tables, serving counter, guest bed alcove.
New Alba meshes + labelled verbatim reuse of m2interior1 GLBs.
Python low-poly, metres +Y base y=0 facing -Z. Candidate only; Robert-K/in-engine
NOT RUN, proof local software raster 480x270. No raw/spend."""
import json, math, os, random, shutil, zipfile, hashlib, struct
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2alba1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_interior1.py")).read()
exec(src.split("PROPS={}")[0])
OUT=os.path.join(WS,"m2alba1"); random.seed(41)
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco
exec(src.split("PROPS={}")[1].split("def room():")[0].split("def prop(name):")[1].split("return deco\n",1)[1])
INT=dict(PROPS); PROPS.clear()

@prop('alba_great_hearth')
def great_hearth(m,lod=False):
    # 3.4m wide stone great hearth, arched firebox, inglenook side benches
    m.box(0,0,0.35,3.6,0.16,1.5,C['stone_d'])            # hearth stone floor
    for sx in (-1.45,1.45): m.box(sx,0,0,0.55,2.0,0.95,C['stone'])
    m.box(0,1.72,0,3.45,0.55,0.95,C['stone'])            # lintel band
    m.box(0,2.27,0.05,1.7,1.15,0.75,C['stone_d'])        # chimney breast
    m.box(0,2.18,-0.08,3.7,0.13,1.15,C['wood_d'])        # great mantel beam
    m.box(0,0.16,0.18,2.35,1.56,0.6,C['iron'])           # firebox dark
    m.box(0,0.22,-0.05,2.1,1.4,0.08,(0.12,0.09,0.07))
    # arch voussoirs
    for i in range(7):
        a=math.pi*(i/6); x=1.18*math.cos(a); y=1.28+0.48*math.sin(a)
        m.box(x,y,-0.32,0.34,0.3,0.14,C['stone_l'] if i%2 else C['stone_d'],rz=a-math.pi/2)
    # logs + flames
    for i,rz in enumerate([-0.45,-0.1,0.25,0.55]):
        m.cyl(-0.45+i*0.3,0.3,-0.22,0.11,0.95,C['wood_d'],7,rz=math.pi/2+rz*0.3,rx=0.15)
    for x,h,col in [(-0.5,0.75,C['ember']),(-0.15,1.0,C['glow']),(0.22,0.85,C['ember']),(0.55,0.6,C['glow'])]:
        m.cone(x,0.38,-0.25,0.22,h,col,6)
    m.cyl(0,0.3,-0.25,0.55,0.1,C['ember'],9)             # ember bed
    # hanging cauldron on crane arm
    m.box(-0.85,1.55,-0.3,1.1,0.07,0.07,C['iron'],ry=0.25)
    m.box(-0.35,1.05,-0.42,0.045,0.55,0.045,C['iron'])
    m.cyl(-0.35,0.68,-0.42,0.3,0.38,C['copper'],9,r2=0.22)
    m.cyl(-0.35,1.06,-0.42,0.27,0.05,C['hay'],9)
    if not lod:
        # stone coursing on piers
        for sx in (-1.45,1.45):
            for k in range(6):
                m.box(sx+(0.12 if k%2 else -0.12),0.25+k*0.3,-0.5,0.42,0.22,0.06,
                      C['stone_l'] if (k+(sx>0))%2 else C['stone_d'])
        # inglenook benches flanking
        for sx in (-2.15,2.15):
            m.box(sx,0.42,-0.15,0.85,0.1,1.0,C['wood'])
            m.box(sx,0,-0.15,0.75,0.42,0.9,C['wood_d'])
            m.box(sx,0.52,-0.15,0.78,0.09,0.92,C['fabric'] if sx<0 else C['fabric_b'])
            m.box(sx+(0.35 if sx<0 else -0.35),0.6,0.32,0.14,1.1,0.9,C['wood_d'])
        # mantel dressing: candles, jugs, clock-ish box, garland
        candle(m,-1.5,2.31,-0.1); candle(m,1.5,2.31,-0.1); candle(m,-1.25,2.31,0.12)
        jars(m,0.75,2.31,-0.05,3)
        m.box(0,2.31,-0.1,0.55,0.7,0.22,C['wood_d']); m.cyl(0,2.62,-0.23,0.19,0.05,C['cream'],10,rx=math.pi/2)
        for i in range(9):
            m.cone(-1.6+i*0.4,2.02,-0.55,0.13,0.24,C['leaf'],6)
        # log basket + poker + kettle
        m.box(1.95,0,0.75,0.6,0.55,0.6,C['wood_d'])
        for i in range(4): m.cyl(1.82+(i%2)*0.27,0.55,0.62+(i//2)*0.27,0.1,0.6,C['wood'],7,rx=0.25)
        m.box(-1.95,0,0.7,0.06,1.1,0.06,C['iron'],rz=0.14)
        m.cyl(0.85,0.55,-0.45,0.17,0.26,C['copper'],8)
    return dict(anchors={'anchor_fire':[0,0.6,-0.2],'anchor_mantel':[0,2.35,-0.1],
                'anchor_cauldron':[-0.35,1.0,-0.42],'anchor_inglenook_l':[-2.15,0.62,-0.15],
                'anchor_inglenook_r':[2.15,0.62,-0.15]},dims=[5.2,3.45,1.6])

@prop('alba_long_table')
def long_table(m,lod=False):
    m.box(0,0.74,0,3.3,0.1,1.15,C['wood_l'])
    for i in range(3): m.box(0,0.845,-0.36+i*0.36,3.24,0.015,0.035,C['wood_d'])
    for sx in (-1.45,1.45):
        m.box(sx,0,0,0.16,0.74,0.95,C['wood_d'])         # trestle ends
        m.box(sx,0.08,0,0.3,0.12,1.1,C['wood'])
    m.box(0,0.3,0,2.9,0.1,0.14,C['wood'])                # stretcher
    # benches both sides
    for sz in (-0.95,0.95):
        m.box(0,0.46,sz,3.1,0.09,0.42,C['wood'])
        for sx in (-1.3,0,1.3): m.box(sx,0,sz,0.13,0.46,0.38,C['wood_d'])
    if not lod:
        m.box(0,0.85,0,2.7,0.025,0.6,C['cream'])         # runner
        for i in range(6):
            x=-1.35+i*0.54; pz=-0.32 if i%2==0 else 0.32
            m.cyl(x,0.865,pz,0.14,0.03,C['ceramic'],8)
            m.cyl(x+0.2,0.865,pz,0.055,0.12,C['copper'],6)
            m.cyl(x,0.865,-pz,0.1,0.05,C['hay'],7)       # bread roll
        m.cyl(-0.55,0.865,0,0.2,0.16,C['copper'],8,r2=0.14)  # stew pot
        m.cyl(0.75,0.865,0,0.17,0.1,C['ceramic'],8)      # bowl
        candle(m,-1.55,0.85,0); candle(m,0.05,0.85,-0.05); candle(m,1.55,0.85,0.08)
        for i in range(3):
            m.box(-1.0+i*1.0,0.555,-0.95,0.8,0.07,0.36,[C['fabric'],C['fabric_g'],C['fabric_b']][i])
    return dict(anchors={'anchor_tabletop':[0,0.86,0],'anchor_candle_mid':[0.05,1.1,-0.05],
                'anchor_bench_n':[0,0.56,-0.95],'anchor_bench_s':[0,0.56,0.95]},dims=[3.4,1.15,2.35])

@prop('alba_serving_counter')
def serving(m,lod=False):
    m.box(0,1.04,0,3.2,0.1,0.9,C['wood_l'])
    m.box(0,0,0.12,3.05,1.04,0.62,C['wood'])
    for i in range(7): m.box(-1.32+i*0.44,0.15,-0.21,0.36,0.74,0.05,C['wood_d'] if i%2 else C['wood_l'])
    m.box(0,0.05,-0.3,3.1,0.12,0.12,C['wood_d'])
    # back shelf unit with hatch
    for sx in (-1.5,1.5): m.box(sx,0,0.62,0.13,2.45,0.4,C['wood_d'])
    m.box(0,2.38,0.62,3.15,0.12,0.45,C['wood'])
    for yy in (1.55,1.98): m.box(0,yy,0.62,3.0,0.08,0.4,C['wood'])
    if not lod:
        jars(m,-1.35,1.63,0.6,6); jars(m,-0.1,2.06,0.6,5)
        books_row(m,0.75,1.63,0.62,6,0.07)
        for i in range(5):  # mugs hanging under shelf
            x=-1.1+i*0.5; m.box(x,1.42,0.45,0.04,0.14,0.04,C['iron'])
            m.cyl(x,1.22,0.45,0.07,0.15,C['copper'] if i%2 else C['ceramic'],7)
        for i in range(6):
            x=-1.3+i*0.52; m.cyl(x,1.14,-0.2,0.065,0.14,C['ceramic'] if i%2 else C['copper'],7)
        m.box(0.95,1.14,0.15,0.7,0.14,0.45,C['hay'])     # bread pile
        m.cyl(-0.45,1.14,0.18,0.22,0.3,C['copper'],8,r2=0.16)
        candle(m,1.45,1.14,-0.15)
        for sx in (-1.2,-0.4,0.4,1.2):                   # stools
            m.cyl(sx,0.62,-0.85,0.26,0.08,C['wood'],9); m.cyl(sx,0,-0.85,0.08,0.62,C['wood_d'],7)
            m.cyl(sx,0.16,-0.85,0.2,0.05,C['wood_d'],8)
    return dict(anchors={'anchor_counter_top':[0,1.15,0],'anchor_candle':[1.45,1.38,-0.15],
                'anchor_shelf':[0,1.63,0.6]},dims=[3.3,2.55,1.9])

@prop('alba_bed_alcove')
def alcove(m,lod=False):
    # partition posts + curtain + bed inside (bed reused geometry style, new build)
    for sx,sz in [(-1.05,-1.25),(1.05,-1.25),(-1.05,1.25),(1.05,1.25)]:
        m.box(sx,0,sz,0.14,2.5,0.14,C['wood_d'])
    m.box(0,2.42,-1.25,2.25,0.14,0.16,C['wood_d']); m.box(0,2.42,1.25,2.25,0.14,0.16,C['wood_d'])
    m.box(-1.05,2.42,0,0.16,0.14,2.65,C['wood_d']); m.box(1.05,2.42,0,0.16,0.14,2.65,C['wood_d'])
    # side curtain panels (front open)
    for sx in (-1.02,1.02):
        for i in range(5):
            m.box(sx,0.55,-1.0+i*0.5,0.07,1.85,0.44,C['fabric'] if i%2 else C['rug_r'])
    m.box(0,1.95,1.22,2.05,0.55,0.07,C['fabric'])        # back valance
    # bed
    m.box(0,0.3,0.1,1.3,0.24,2.2,C['wood_d']); m.box(0,0.54,0.12,1.18,0.2,2.05,C['cream'])
    m.box(0,0.67,0.5,1.22,0.15,1.35,C['fabric_g']); m.box(0,0.73,1.0,1.22,0.09,0.28,C['fabric'])
    m.box(0,0.74,-0.68,0.8,0.17,0.45,C['white'])
    m.box(0,0,-1.02,1.3,1.25,0.1,C['wood'])
    if not lod:
        for i in range(4): m.box(0,0.755,-0.05+i*0.32,1.23,0.015,0.05,C['cream'])
        crate(m,0.85,0,-0.95,0.45,0.3); candle(m,0.85,0.45,-0.95)
        m.box(-0.82,0.02,0.5,0.42,0.05,1.1,C['rug_b'])
        m.box(0.8,0,0.85,0.5,0.4,0.45,C['wood'])         # guest chest foot
        m.box(0.8,0.4,0.85,0.54,0.1,0.49,C['wood_l']); m.box(0.8,0.28,0.6,0.16,0.2,0.05,C['gold'])
    return dict(anchors={'anchor_sleep':[0,0.8,-0.5],'anchor_candle':[0.85,0.68,-0.95],
                'anchor_curtain':[0,2.4,-1.25]},dims=[2.3,2.55,2.7])

@prop('alba_armchair')
def armchair(m,lod=False):
    m.box(0,0.42,0,0.95,0.18,0.9,C['wood_d'])
    m.box(0,0.6,0.02,0.85,0.16,0.8,C['fabric'])
    m.box(0,0.55,0.42,0.95,1.05,0.18,C['wood'])          # high back
    m.box(0,0.85,0.32,0.75,0.75,0.12,C['fabric'])
    for sx in (-0.52,0.52):
        m.box(sx,0.62,0,0.16,0.34,0.9,C['wood']); m.box(sx,0,0.38,0.16,0.62,0.14,C['wood_d'])
        m.box(sx,0,-0.38,0.16,0.62,0.14,C['wood_d'])
    if not lod:
        m.box(-0.18,0.76,-0.12,0.45,0.1,0.45,C['fabric_b'],ry=0.25)  # cushion
        m.box(0.3,0.72,0.18,0.34,0.07,0.44,C['cream'],ry=-0.2)       # folded blanket/book
        m.box(0,0.06,-0.62,0.7,0.12,0.4,C['wood'])                    # footstool
        m.box(0,0.18,-0.62,0.62,0.08,0.34,C['fabric_g'])
    return dict(anchors={'anchor_seat':[0,0.72,0]},dims=[1.25,1.65,1.35])

@prop('alba_pot_rack')
def pot_rack(m,lod=False):
    for sx in (-1.0,1.0): m.box(sx,0,0,0.1,2.3,0.1,C['wood_d'])
    m.box(0,2.22,0,2.2,0.1,0.34,C['wood_d'])
    for sz in (-0.14,0.14): m.box(0,2.05,sz,2.1,0.06,0.06,C['iron'])
    cols=[C['copper'],C['iron'],C['ceramic']]
    for i in range(6):
        x=-0.88+i*0.36; sz=-0.14 if i%2==0 else 0.14; h=0.3+0.08*(i%3)
        m.box(x,1.82,sz,0.035,0.28,0.035,C['iron'])
        m.cyl(x,1.82-h,sz,0.14,h,cols[i%3],8,r2=0.1)
    if not lod:
        for i in range(4):  # herb bundles
            x=-0.7+i*0.46; m.box(x,1.9,0.3,0.04,0.2,0.04,C['rope'])
            m.cone(x,1.35,0.3,0.13,0.42,C['leaf'],6)
        m.box(0,0,0,1.9,0.08,0.7,C['wood'])              # low bench under
        for sx in (-0.8,0.8): m.box(sx,0,0,0.12,0.0+0.001,0.6,C['wood_d'])
        jars(m,-0.75,0.08,0,4); crate(m,0.65,0.08,0,0.5,0.2)
    return dict(anchors={'anchor_rack':[0,2.1,0]},dims=[2.25,2.35,0.85])

@prop('alba_guest_chests')
def chests(m,lod=False):
    for i in range(3):
        x=-1.05+i*1.05; col=[C['wood'],C['wood_l'],C['wood']][i]
        m.box(x,0,0,0.95,0.55,0.58,col); m.box(x,0.55,0,1.0,0.18,0.62,C['wood_l'] if i!=1 else C['wood'])
        for sx in (-0.34,0.34): m.box(x+sx,0,0,0.09,0.75,0.64,C['iron'])
        m.box(x,0.42,-0.33,0.18,0.24,0.05,C['gold'])
    if not lod:
        m.box(-1.05,0.73,0,0.5,0.14,0.42,C['fabric_b'],ry=0.15)
        books_row(m,-0.15,0.73,0.05,3,0.06); candle(m,1.35,0.73,-0.1)
        for i in range(3):  # boots in front
            x=-1.25+i*1.05
            for dx in (-0.12,0.12):
                m.box(x+dx,0,-0.62,0.16,0.34,0.2,C['wood_d'])
                m.box(x+dx,0,-0.78,0.16,0.12,0.34,C['wood_d'])
        m.box(0,0.01,-0.55,3.1,0.04,0.55,C['rug_r'])
    return dict(anchors={'anchor_candle':[1.35,0.97,-0.1]},dims=[3.25,1.0,1.25])

@prop('alba_loft_stair')
def stair(m,lod=False):
    for i in range(8):
        m.box(-1.4+i*0.4,i*0.27,0,0.42,0.12,1.05,C['wood_l'] if i%2 else C['wood'])
        m.box(-1.4+i*0.4,0,0.42,0.1,i*0.27+0.12,0.1,C['wood_d'])
    m.box(1.85,2.05,0,1.15,0.14,1.5,C['wood'])           # loft landing
    for i in range(6):  # railing balusters along stair
        x=-1.4+i*0.56; y=0.35+i*0.38
        m.box(x,y,-0.5,0.07,0.85,0.07,C['wood_d'])
    m.box(0,1.72,-0.5,3.6,0.09,0.09,C['wood_d'],rz=0.6)  # handrail (approx slope)
    for i in range(4): m.box(1.45+i*0.3,2.19,-0.68,0.07,0.8,0.07,C['wood_d'])
    m.box(1.85,2.95,-0.68,1.2,0.09,0.09,C['wood_d'])
    m.box(2.35,0,0.62,0.16,2.1,0.16,C['wood_d'])         # newel/support post
    if not lod:
        crate(m,-1.75,0,0.75,0.55,0.3); barrel(m,1.9,0.95,0.9)
        candle(m,2.35,2.19,-0.4)
        m.box(1.85,2.19,0.35,0.8,0.35,0.6,C['fabric'])   # bedding bundle on loft
        m.box(-0.6,0.0,0.75,0.9,0.45,0.5,C['wood_d'])    # under-stair store
        jars(m,-0.85,0.45,0.75,3)
    return dict(anchors={'anchor_loft':[1.85,2.2,0],'anchor_candle':[2.35,2.42,-0.4]},
                dims=[4.3,3.05,1.9])

@prop('alba_wood_store')
def wood_store(m,lod=False):
    m.box(0,0,0.42,2.4,2.0,0.12,C['wood_d'])             # back boards
    for sx in (-1.15,1.15): m.box(sx,0,0,0.12,2.05,0.85,C['wood_d'])
    m.box(0,2.0,0,2.5,0.12,0.95,C['wood'])
    rows=6 if not lod else 4
    for r in range(rows):
        n=7-(r%2)
        for i in range(n):
            x=-0.95+i*0.32+(0.16 if r%2 else 0)
            m.cyl(x,0.12+r*0.3,-0.05,0.14,0.7,C['wood'] if (i+r)%3 else C['wood_l'],7,rx=math.pi/2)
            m.cyl(x,0.12+r*0.3,-0.42,0.115,0.04,C['cream'],7,rx=math.pi/2)
    if not lod:
        m.cyl(1.65,0,-0.35,0.34,0.5,C['wood_l'],9)       # chopping stump
        m.box(1.65,0.5,-0.35,0.07,0.75,0.07,C['wood_d'],rz=0.4)  # axe handle
        m.box(1.85,1.05,-0.35,0.3,0.22,0.06,C['iron'],rz=0.4)
        for i in range(3): m.cyl(1.35+i*0.3,0,0.45,0.11,0.65,C['wood'],7,rx=1.2)
    return dict(anchors={'anchor_stump':[1.65,0.55,-0.35]},dims=[3.7,2.15,1.1])

exec(src.split("# ---- GLB writer ----")[1].split("results={}")[0])
def room():
    m=Mesh()
    for i in range(17):
        z=-4.0+i*0.5
        m.box(0,-0.1,z,11.2,0.1,0.48,C['wood_l'] if i%2 else (0.60,0.46,0.31))
        for j in range(5): m.box(-4.4+j*2.2+(i%2)*0.8,0.002,z,0.04,0.012,0.46,C['wood_d'])
    # stone flag hearth apron centre-back (irregular, not checker)
    for i in range(5):
        for j in range(2):
            m.box(-2.2+i*1.1+(0.18 if j else -0.1),0.005,2.55+j*0.75,1.02,0.03,0.68,
                  C['stone'] if (i+j)%3 else C['stone_l'],ry=0.03*((i+j)%3-1))
    m.box(0,0,4.3,11.2,3.9,0.22,C['plaster']); m.box(0,0,4.16,11.2,0.65,0.07,C['stone'])
    for x in (-5.4,-2.7,0,2.7,5.4): m.box(x,0,4.14,0.24,3.9,0.11,C['wood_d'])
    m.box(0,3.62,4.14,11.2,0.26,0.11,C['wood_d']); m.box(0,1.8,4.14,11.2,0.17,0.09,C['wood_d'])
    for wx in (-4.05,4.05):
        m.box(wx,2.05,4.12,1.25,1.35,0.09,C['wood_d']); m.box(wx,2.12,4.08,1.05,1.16,0.06,C['glow'])
        m.box(wx,2.12,4.04,0.07,1.16,0.05,C['wood_d']); m.box(wx,2.68,4.04,1.05,0.07,0.05,C['wood_d'])
        m.box(wx-0.8,2.08,4.06,0.3,1.3,0.07,C['fabric']); m.box(wx+0.8,2.08,4.06,0.3,1.3,0.07,C['fabric'])
    m.box(-5.65,0,0,0.22,3.9,8.7,C['plaster_d'])
    for z in (-3.2,-1.1,1.1,3.2): m.box(-5.5,0,z,0.11,3.9,0.24,C['wood_d'])
    m.box(-5.5,3.62,0,0.11,0.26,8.7,C['wood_d'])
    for x in (-3.4,0,3.4): m.box(x,3.8,1.9,0.22,0.2,4.7,C['wood_d'])
    for x,z in [(-3.4,0.1),(0,1.5),(3.4,0.3),(-1.7,-2.2),(1.7,-2.0)]:
        m.box(x,3.1,z,0.045,0.65,0.045,C['iron']); m.box(x,2.74,z,0.33,0.39,0.33,C['glow'])
        m.cone(x,3.13,z,0.33,0.23,C['roof'],4)
    return m

built={}; results={}
for name,fn in INT.items():
    m=Mesh(); fn(m); built[name]=m
REUSE=['int_chair','int_bed','int_barrels_crates','int_rug','int_lamp_stand',
       'int_bookshelf','int_chest','int_dining_table']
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

_orig_render=render
def render(items,W=480,H=270,night=False,path=None):
    import numpy as np
    from PIL import Image, ImageDraw
    tris=[]; cam=np.array([8.4,7.8,-12.6]); tgt=np.array([-0.4,0.1,0.8])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right); up=np.cross(fwd,right)
    for mesh,ox,oz,ry,sc in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c); ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox, v[:,1], v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; rel=p.mean(0)-cam; depth=max((q-cam)@fwd for q in p)
            if depth<1: continue
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*1.38)*W,(0.5-(r@up)/d*1.38*W/H)*H))
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.58,0.82+0.42*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.58,0.62,0.85])+np.array([0.03,0.03,0.06])
            tris.append((depth,pts,tuple(int(min(1,x)*255) for x in col)))
    img=Image.new("RGB",(W,H),(26,24,38) if night else (150,158,150)); dr=ImageDraw.Draw(img)
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]): dr.polygon(pts,fill=col)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img

# dense furnished Alba hall: great hearth back-centre hero, long tables centre/front,
# serving counter back-right, bed alcove + bed left, loft stair right, chests/wood store
scene=[(room(),0,0,0,1),
 (built['alba_great_hearth'],-1.25,2.95,0,1.12),
 (built['alba_serving_counter'],3.55,3.35,0,1.0),
 (built['alba_bed_alcove'],-4.35,1.55,1.57,1.0),
 (built['int_bed'],-4.55,-1.35,1.57,0.95),
 (built['alba_loft_stair'],3.9,-0.55,1.57,0.95),
 (built['int_rug'],-0.85,0.15,0.04,1.45),
 (built['alba_long_table'],-0.85,0.15,0.04,1.05),
 (built['alba_long_table'],0.55,-2.75,-0.06,1.0),
 (built['int_rug'],0.55,-2.75,0.1,1.3),
 (built['alba_armchair'],-3.55,1.85,2.75,1.05),
 (built['alba_armchair'],0.95,1.8,-2.85,1.05),
 (built['alba_pot_rack'],1.75,3.85,0,0.9),
 (built['alba_wood_store'],-4.35,3.7,0,0.9),
 (built['alba_guest_chests'],-2.9,-3.75,0.08,1.0),
 (built['int_barrels_crates'],4.85,2.15,0.5,1.0),
 (built['int_barrels_crates'],-4.9,-3.55,1.1,0.9),
 (built['int_bookshelf'],-5.15,3.35,1.57,0.95),
 (built['int_dining_table'],3.35,-3.35,-0.3,1.0),
 (built['int_chair'],2.65,-3.95,3.0,1.05),(built['int_chair'],4.05,-2.75,0.2,1.05),
 (built['int_chair'],-3.15,-1.75,2.7,1.05),(built['int_chair'],2.35,-1.35,-2.6,1.05),
 (built['int_lamp_stand'],1.85,0.95,0,0.95),(built['int_lamp_stand'],-3.55,-2.85,0,0.95),
 (built['int_chest'],1.15,-4.0,0.12,1.0),
 (built['int_rug'],-3.9,-2.5,0.35,0.85),
 (built['alba_armchair'],-4.55,-3.15,2.35,0.95),
 (built['int_barrels_crates'],5.0,-3.85,0.2,0.85)]
placements=[dict(mesh=n,x=s[1],z=s[2],ry=s[3],scale=s[4]) for n,s in
  zip(['room']+[None]*0,scene)]  # placeholder replaced below
scene_names=['room','alba_great_hearth','alba_serving_counter','alba_bed_alcove','int_bed',
 'alba_loft_stair','int_rug','alba_long_table','alba_long_table','int_rug','alba_armchair',
 'alba_armchair','alba_pot_rack','alba_wood_store','alba_guest_chests','int_barrels_crates',
 'int_barrels_crates','int_bookshelf','int_dining_table','int_chair','int_chair','int_chair',
 'int_chair','int_lamp_stand','int_lamp_stand','int_chest','int_rug','alba_armchair',
 'int_barrels_crates']
assert len(scene_names)==len(scene), (len(scene_names),len(scene))
placements=[dict(mesh=n,x=s[1],z=s[2],ry=s[3],scale=s[4]) for n,s in zip(scene_names,scene)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1280,900),(146,152,146)); names=list(PROPS)+REUSE[:6]
for i,n in enumerate(names):
    fl=Mesh(); fl.box(0,-0.08,0,4.2,0.08,3.0,C['wood_l']); fl.box(0,0,1.42,4.2,3.0,0.15,C['plaster'])
    img=_orig_render([(fl,0,0,0,1),(built[n],0,0,0.45,1.0)],320,240)
    x,y=(i%4)*320,(i//4)*180; sheet.paste(img.crop((0,30,320,210)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet=sheet.crop((0,0,1280,720)); sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r.get("anchors",{}) for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
# verify GLBs
for f in sorted(os.listdir(OUT)):
    if f.endswith(".glb"):
        b=open(os.path.join(OUT,f),'rb').read()
        magic,ver,ln=struct.unpack("<III",b[:12]); assert magic==0x46546C67 and ln==len(b), f
print("GLB parse OK",sum(1 for f in os.listdir(OUT) if f.endswith('.glb')))
shutil.copy(__file__,os.path.join(OUT,"m2_alba1.py"))
print("new",len(PROPS),"reuse",len(REUSE),"placements",len(scene))
