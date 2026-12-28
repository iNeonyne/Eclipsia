#!/usr/bin/env python3
"""Eclipsia stone well 3D, Sculta. Ref west_prop_well.png. X width Y depth Z up, front=-Y."""
import random, math, os
random.seed(31)
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"west_well_3d.sculta")
L=["# Eclipsia stone well 3D - roof bucket rope, Z-up front=-Y"]; n=0
def mat(c,rough=.92,metal=0.0,emis=None):
    global n; n+=1
    e=f", emissive={emis}" if emis else ""
    return f'mat("m{n}", color={c}, metallic={metal}, roughness={rough}{e})'
def vary(c,a=.035): return tuple(round(max(0,min(1,v+random.uniform(-a,a))),3) for v in c)
def box(name,w,d,h,x,y,z,c,rot=None,rough=.92):
    r=f", rot={rot}" if rot else ""
    L.append(f"{name} = box({w:.3f},{d:.3f},{h:.3f}, at=({x:.3f},{y:.3f},{z:.3f}){r}) | {mat(vary(c),rough)}")
def cyl(name,r,h,x,y,z,c,rot=None,rough=.9,metal=0.0,segs=24):
    # cyl axis Z centred? stairs/elyra used at= centre-ish; use move after rot for safety via at
    rr=f", rot={rot}" if rot else ""
    L.append(f"{name} = cyl({r:.3f},{h:.3f}, segs={segs}, at=({x:.3f},{y:.3f},{z:.3f}){rr}) | {mat(vary(c,.025),rough,metal)}")
def torus(name,R,r,x,y,z,c,rot=None,rough=.85,metal=0.0):
    rr=f" | rot{rot}" if rot else ""
    L.append(f"{name} = torus({R:.3f},{r:.3f}, segs=36, rings=12){rr} | move({x:.3f},{y:.3f},{z:.3f}) | {mat(vary(c,.025),rough,metal)}")
def blob(name,r,sx,sy,sz,x,y,z,c):
    L.append(f"{name} = sphere({r:.3f}, segs=10) | scale({sx:.2f},{sy:.2f},{sz:.2f}) | move({x:.3f},{y:.3f},{z:.3f}) | {mat(vary(c,.04),1.0)}")

STONE=(.45,.51,.58); STONE_D=(.28,.34,.42); STONE_L=(.58,.63,.68); MOSS=[(.24,.42,.17),(.33,.52,.20),(.18,.34,.14)]
WOOD=(.36,.22,.12); WOOD_D=(.25,.15,.09); WOOD_L=(.48,.31,.17); ROPE=(.62,.47,.28); IRON=(.22,.23,.26)
WATER=(.01,.06,.20)

# stone ring: 4 courses blocks + cap
R=1.02
for course in range(4):
    z=.14+course*.19; cnt=14; off=(course%2)*math.pi/cnt
    for i in range(cnt):
        a=off+i*2*math.pi/cnt; x=R*math.cos(a); y=R*math.sin(a)
        c=random.choice([STONE,STONE_D,STONE_L,(.46,.52,.60)])
        box(f"stone_{course}_{i}",.44,.24,.175,x,y,z,c,rot=(0,0,math.degrees(a)+90))
for i in range(14):
    a=i*2*math.pi/14+.11; x=1.0*math.cos(a); y=1.0*math.sin(a)
    box(f"cap_{i}",.47,.34,.13,x,y,.86,random.choice([STONE_L,STONE]),rot=(0,0,math.degrees(a)+90))
# inner dark + water
cyl("inner_dark",.88,.08,0,0,.78,(.05,.07,.10),segs=36)
cyl("water",.86,.04,0,0,.815,WATER,rough=.25,segs=36)
for i in range(10):
    a=random.uniform(0,6.28); r=random.uniform(.25,.72)
    blob(f"spark_{i}",.025,1.8,.7,.25,r*math.cos(a),r*math.sin(a),.84,(.25,.55,.85))
# moss joints/feet
for i in range(46):
    a=random.uniform(0,6.28); z=random.choice([.06,.24,.43,.62,.82]); rr=1.15 if z<.8 else 1.08
    blob(f"moss_{i}",random.uniform(.025,.05),1.4,.7,.6,rr*math.cos(a),rr*math.sin(a),z,random.choice(MOSS))
# plinth ring stones ground
for i in range(16):
    a=i*2*math.pi/16; box(f"plinth_{i}",.42,.30,.07,1.08*math.cos(a),1.08*math.sin(a),.035,STONE_D,rot=(0,0,math.degrees(a)+90))

# posts + braces
for s,sx in (("l",-1),("r",1)):
    box(f"post_{s}",.20,.22,2.05,sx*.92,0,1.82,WOOD)
    box(f"postcap_{s}",.26,.28,.10,sx*.92,0,2.80,WOOD_D)
    # diagonal braces to roof eaves front/back
    for t,sy in (("f",-1),("b",1)):
        box(f"brace_{s}{t}",.11,.95,.11,sx*.92,sy*.34,2.56,WOOD_D,rot=(-sy*42,0,0))
    box(f"sidebeam_{s}",.14,1.55,.14,sx*.92,0,2.76,WOOD)
# axle / windlass
cyl("axle",.11,2.15,0,0,2.02,WOOD_L,rot=(0,90,0),segs=20)
for s,sx in (("l",-1),("r",1)):
    cyl(f"axle_ring_{s}",.145,.07,sx*.80,0,2.02,IRON,rot=(0,90,0),metal=.6,rough=.45,segs=20)
# crank right
cyl("crank_shaft",.045,.34,1.18,0,2.02,IRON,rot=(0,90,0),metal=.6,rough=.45)
box("crank_arm",.06,.06,.34,1.34,0,1.87,IRON,rough=.45)
cyl("crank_handle",.05,.34,1.50,0,1.72,WOOD_L,rot=(0,90,0))
blob("crank_knob",.065,1,1,1,1.67,0,1.72,WOOD_L)
# rope coils on axle + drop
for i in range(9):
    torus(f"coil_{i}",.125,.028,-.20+i*.05,0,2.02,ROPE,rot=(0,90,0))
cyl("rope_drop",.026,.62,0,0,1.66,ROPE,segs=12)
blob("rope_knot",.055,1,1,1.2,0,0,1.36,ROPE)

# bucket: staves ring, bands, bottom, water, handle
for i in range(12):
    a=i*2*math.pi/12; x=.24*math.cos(a); y=.24*math.sin(a)
    box(f"stave_{i}",.125,.045,.42,x,y,1.08,random.choice([WOOD,WOOD_L,WOOD_D]),rot=(0,0,math.degrees(a)+90))
cyl("bucket_bottom",.23,.05,0,0,.88,WOOD_D,segs=24)
cyl("bucket_water",.21,.03,0,0,1.26,(.05,.20,.42),rough=.25,segs=24)
for j,z in enumerate((.96,1.18)):
    torus(f"bucket_band_{j}",.255,.018,0,0,z,IRON,metal=.65,rough=.4)
torus("bucket_handle",.24,.016,0,0,1.30,IRON,rot=(90,0,0),metal=.65,rough=.4)

# roof: ridge along X, slopes front/back, shingles
box("ridge",2.55,.20,.14,0,0,3.24,WOOD_D)
for s,sy in (("f",-1),("b",1)):
    ang=-sy*38
    # slope panel centre
    box(f"roofpanel_{s}",2.50,1.28,.07,0,sy*.48,2.96,WOOD_D,rot=(ang,0,0))
    # shingle rows
    for row in range(5):
        t=row/4  # 0 ridge ->1 eave
        y=sy*(.12+t*.82); z=3.25-t*.58
        for col in range(9):
            x=-1.08+col*.27+(.07 if row%2 else 0)
            c=random.choice([(.32,.20,.12),(.26,.16,.10),(.38,.25,.15),(.28,.27,.29),(.22,.14,.09)])
            box(f"shingle_{s}_{row}_{col}",.255,.30,.05,x,y,z,c,rot=(ang,0,0))
    box(f"eave_{s}",2.52,.12,.10,0,sy*.94,2.60,WOOD_D)
# gable end beams
for s,sx in (("l",-1),("r",1)):
    for t,sy in (("f",-1),("b",1)):
        box(f"gable_{s}{t}",.10,1.15,.10,sx*1.18,sy*.42,2.94,WOOD_D,rot=(-sy*38,0,0))
    box(f"gable_post_{s}",.10,.10,.55,sx*1.18,0,2.96,WOOD_D)

open(OUT,"w").write("\n".join(L)+"\n")
print(OUT, len(L)-1, "parts")
