#!/usr/bin/env python3
"""Eclipsia west_stone_steps 3D match, Sculta source generator.
Reference: buildings/west_stone_steps.png
5 treads + top landing, sloped cheek walls both sides, warm beige
slab treads, dark teal block-course side wall (shadow side), moss in joints.
Axes: X width, Y depth (front=-Y bottom, back=+Y landing), Z up. Metres.
"""
import random, math, os
random.seed(27)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "west_stone_steps_3d.sculta")
lines = ["# Eclipsia west stone steps 3D - match to west_stone_steps.png, Z-up front=-Y"]
n = 0
def mat(color, rough=0.92, metal=0.0, emissive=None):
    global n; n += 1
    e = f", emissive={emissive}" if emissive else ""
    return f'mat("m{n}", color={color}, metallic={metal}, roughness={rough}{e})'
def box(name, w, d, h, x, y, z, color, rot=None, rough=0.92):
    r = f", rot={rot}" if rot else ""
    lines.append(f"{name} = box({w:.3f},{d:.3f},{h:.3f}, at=({x:.3f},{y:.3f},{z:.3f}){r}) | {mat(color,rough)}")
def blob(name, r, sx, sy, sz, x, y, z, color):
    lines.append(f"{name} = sphere({r:.3f}, segs=10) | scale({sx:.2f},{sy:.2f},{sz:.2f}) | move({x:.3f},{y:.3f},{z:.3f}) | {mat(color,1.0)}")
def vary(c, a=0.035):
    return tuple(round(max(0,min(1,v+random.uniform(-a,a))),3) for v in c)

WARM   = (0.72,0.57,0.41)   # tread slabs sunlit beige
WARM_L = (0.82,0.69,0.52)   # nosing / cap highlights
RISER  = (0.54,0.43,0.34)   # riser faces
CORE   = (0.55,0.48,0.40)
TEAL   = (0.12,0.30,0.37)   # shadow side block wall blue-teal
TEAL_D = (0.08,0.22,0.30)
TEAL_L = (0.20,0.42,0.48)
CHEEK  = (0.70,0.57,0.42)   # cheek cap warm
SIDE_L = (0.45,0.50,0.48)   # left side wall grey-green
MOSS   = [(0.26,0.44,0.18),(0.34,0.52,0.20),(0.20,0.36,0.15),(0.42,0.56,0.24)]
DARK   = (0.30,0.26,0.22)

INNER = 1.25          # half inner width
OUTER = 1.56          # half outer width
FRONT = -1.32
BACK  = 1.06
RISE  = 0.22
TREAD = 0.36
STEPS = 5
LAND_Z = RISE*(STEPS+1)          # 1.32
LAND_FRONT = FRONT + STEPS*TREAD # 0.48

# ---- solid stair core (each step full-height block to back) ----
for i in range(STEPS):
    top = RISE*(i+1); front = FRONT + i*TREAD
    box(f"core_step{i}", INNER*2, BACK-front, top, 0, (front+BACK)/2, top/2, vary(CORE,0.02))
box("core_landing", INNER*2, BACK-LAND_FRONT, LAND_Z, 0, (LAND_FRONT+BACK)/2, LAND_Z/2, vary(CORE,0.02))
# plinth under whole
box("plinth", OUTER*2+0.04, BACK-FRONT+0.06, 0.07, 0, (FRONT+BACK)/2, 0.035, vary((0.35,0.38,0.36),0.02))

# ---- tread slabs: 3 across, seams, nosing strip, riser panels ----
for i in range(STEPS):
    top = RISE*(i+1); front = FRONT + i*TREAD
    for s in range(3):
        w = INNER*2/3 - 0.025
        x = -INNER + INNER*2/3*(s+0.5)
        box(f"tread{i}_{s}", w, TREAD-0.02, 0.045, x, front+TREAD/2, top+0.012, vary(WARM,0.045))
    # light nosing edge
    box(f"nosing{i}", INNER*2-0.02, 0.055, 0.05, 0, front+0.028, top+0.008, vary(WARM_L,0.03))
    # riser panels segmented
    for s in range(4):
        w = INNER*2/4 - 0.03
        x = -INNER + INNER*2/4*(s+0.5)
        box(f"riser{i}_{s}", w, 0.035, RISE-0.03, x, front-0.004, top-RISE/2, vary(RISER,0.04))
# landing paving: 3 across x 2 rows
for r in range(2):
    for s in range(3):
        w = INNER*2/3 - 0.03; d = (BACK-LAND_FRONT)/2 - 0.03
        x = -INNER + INNER*2/3*(s+0.5)
        y = LAND_FRONT + (BACK-LAND_FRONT)/2*(r+0.5)
        box(f"landing{r}_{s}", w, d, 0.05, x, y, LAND_Z+0.015, vary(WARM,0.04))
box("landing_nosing", INNER*2-0.02, 0.06, 0.055, 0, LAND_FRONT+0.03, LAND_Z+0.01, vary(WARM_L,0.03))

# ---- cheek / side walls: stepped columns following slope + sloped cap ----
# profile height at y: rises from 0.28 at front to LAND_Z+0.16 at landing front, flat to back
def profile(y):
    if y <= LAND_FRONT:
        t = (y-FRONT)/(LAND_FRONT-FRONT)
        return 0.30 + t*(LAND_Z+0.14-0.30)
    return LAND_Z+0.14
SEG = 9
for side, sx in (("r",1),("l",-1)):
    cx = sx*(INNER+OUTER)/2; cw = OUTER-INNER
    for j in range(SEG):
        d = (BACK-FRONT)/SEG
        y = FRONT + d*(j+0.5)
        h = profile(y+d/2)-0.07
        base = TEAL if side=="r" else SIDE_L
        box(f"cheek_{side}_{j}", cw, d+0.01, h, cx, y, h/2, vary(base,0.03))
    # sloped cap stones (4 segments along slope)
    y0,z0 = FRONT+0.02, profile(FRONT)+0.03
    y1,z1 = LAND_FRONT+0.05, LAND_Z+0.17
    ang = math.degrees(math.atan2(z1-z0, y1-y0))
    seglen = math.hypot(y1-y0, z1-z0)/4
    box(f"capunder_{side}", cw+0.02, math.hypot(y1-y0,z1-z0), 0.07, cx, (y0+y1)/2, (z0+z1)/2-0.045, vary((0.52,0.44,0.34),0.02), rot=(ang,0,0))
    for k in range(4):
        t = (k+0.5)/4
        y = y0+(y1-y0)*t; z = z0+(z1-z0)*t
        box(f"cap_{side}_{k}", cw+0.05, seglen-0.006, 0.13, cx, y, z, vary(CHEEK,0.04), rot=(ang,0,0))
    # flat cap over landing part, segmented
    for k in range(2):
        d = (BACK-LAND_FRONT)/2
        y = LAND_FRONT + d*(k+0.5)
        box(f"capflat_{side}_{k}", cw+0.05, d-0.02, 0.11, cx, y, LAND_Z+0.19, vary(CHEEK,0.04))
    # outer block courses: rows of thin panels, staggered, only below profile
    rows = 7
    for r in range(rows):
        z = 0.12 + r*0.185
        cols = 6
        for c in range(cols):
            d = (BACK-FRONT)/cols
            y = FRONT + d*(c+0.5) + (0.13 if r%2 else -0.02)
            if z > profile(y)-0.10 or y+d/2 > BACK+0.02 or y-d/2 < FRONT-0.02:
                continue
            base = random.choice([TEAL,TEAL_D,TEAL_L]) if side=="r" else random.choice([SIDE_L,(0.38,0.44,0.42),(0.52,0.56,0.50)])
            box(f"block_{side}_{r}_{c}", 0.03, d-0.03, 0.155, sx*(OUTER+0.006), y, z, vary(base,0.035))
    # front end cap stone of cheek (bottom, reference shows squared foot)
    box(f"cheekfoot_{side}", cw+0.06, 0.34, 0.34, cx, FRONT+0.10, 0.17, vary(CHEEK if side=="l" else TEAL_L,0.03))

# back face block courses
for r in range(6):
    z = 0.14 + r*0.22
    for c in range(5):
        w = OUTER*2/5 - 0.04
        x = -OUTER + OUTER*2/5*(c+0.5) + (0.12 if r%2 else 0)
        if abs(x)+w/2 > OUTER+0.01: continue
        box(f"backblock_{r}_{c}", w, 0.045, 0.185, x, BACK+0.012, z, vary(random.choice([TEAL,TEAL_D,SIDE_L]),0.03))

# ---- seams / cracks on treads & landing (thin dark lines) ----
for i in range(STEPS+1):
    top = RISE*(i+1) if i<STEPS else LAND_Z
    front = FRONT+i*TREAD if i<STEPS else LAND_FRONT
    depth = TREAD if i<STEPS else BACK-LAND_FRONT
    for k in range(3):
        x = random.uniform(-INNER+0.2, INNER-0.2)
        box(f"crack{i}_{k}", random.uniform(0.06,0.16), 0.012, 0.008, x,
            front+random.uniform(0.08,depth-0.05), top+0.038, DARK,
            rot=(0,0,random.uniform(-25,25)))

# ---- moss: tread back joints, cap seams, side joints, feet ----
mi = 0
def moss(x,y,z,s=1.0):
    global mi
    for _ in range(3):
        mi += 1
        blob(f"moss{mi}", 0.026*s, random.uniform(1.0,1.9), random.uniform(0.6,1.1), 0.20,
             x+random.uniform(-0.05,0.05), y+random.uniform(-0.03,0.03), z, random.choice(MOSS))
for i in range(STEPS):
    top = RISE*(i+1); front = FRONT+i*TREAD
    for k in range(9):  # along back joint of tread + ends
        x = random.uniform(-INNER+0.05, INNER-0.05)
        moss(x, front+TREAD-random.uniform(0.0,0.07), top+0.035, random.uniform(0.7,1.3))
    for k in range(3):
        moss(random.choice([-1,1])*(INNER-0.04), front+random.uniform(0.05,TREAD), top+0.035)
for k in range(14):  # landing seams/edges
    moss(random.uniform(-INNER,INNER), random.uniform(LAND_FRONT+0.05,BACK-0.05), LAND_Z+0.045, random.uniform(0.6,1.1))
for side,sx in (("r",1),("l",-1)):
    cx = sx*(INNER+OUTER)/2
    for k in range(16):  # cap slope seams
        t = random.random()
        y = FRONT+(LAND_FRONT-FRONT)*t
        moss(cx+random.uniform(-0.14,0.14), y, profile(y)+0.10, random.uniform(0.6,1.2))
    for k in range(12):  # outer wall joints / base
        y = random.uniform(FRONT+0.1,BACK-0.1); z = random.uniform(0.06, max(0.1,profile(y)-0.25))
        blob(f"moss_side{side}{k}", 0.05, 0.30, random.uniform(1.0,2.0), random.uniform(0.5,1.0),
             sx*(OUTER+0.045), y, z, random.choice(MOSS))
    for k in range(5):  # foot
        moss(cx+random.uniform(-0.15,0.15), FRONT+random.uniform(-0.02,0.25), 0.06, 1.1)

with open(OUT,"w") as f: f.write("\n".join(lines)+"\n")
print(OUT, len(lines)-1, "parts")
