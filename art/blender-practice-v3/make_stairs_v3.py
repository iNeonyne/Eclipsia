"""Eclipsia stone stairs v3. Modular: 3.0 wide x 2.4 deep x 1.2 high
(6 rises x 0.20, treads 0.40). Individual beveled tread slabs / riser blocks /
cheek-wall courses / stepped cap stones, jitter, moss in joints only.
Front (bottom step) faces -Y. Run: blender -b --python make_stairs_v3.py"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
rnd = random.Random(31)
scene = setup_scene()
TREAD = mat('tread', 'tread.png'); RISER = mat('riser', 'riser.png')
CHEEK = mat('cheek', 'cheek.png'); CHEEK_D = mat('stone_dark', 'stone_dark.png')
CAP = mat('stone_light', 'stone_light.png'); STONE = mat('stone', 'stone.png')
MOSS = mat('moss', 'moss.png', rough=1.0)
MORTAR = mat('mortar', None, (0.09, 0.10, 0.11, 1), rough=1.0)

ground_disc(2.35)
STEPS, RISE, TREAD_D, W = 6, 0.20, 0.40, 2.2   # stair width; cheeks 0.4 each -> 3.0 total
# dark core so gaps between slabs read as shadow joints, not holes
for s in range(STEPS):  # stepped dark core under each tread (joints read as shadow)
    box(f'core_{s}', (0, -1.2 + s*TREAD_D + TREAD_D/2, ((s+1)*RISE - 0.06)/2),
        (W + 0.7, TREAD_D - 0.02, (s+1)*RISE - 0.06), m=MORTAR, bevel=0.008)
# plinth slabs at foot
for i, x in enumerate((-1.0, 0.0, 1.0)):
    box(f'plinth_{i}', (x, -1.32, 0.045), (0.98, 0.30, 0.09), (0, 0, rnd.uniform(-0.01, 0.01)),
        rnd.choice([STONE, CHEEK_D]), bevel=0.025, jitter=0.006, rnd=rnd)
for s in range(STEPS):
    top = (s + 1) * RISE
    y_front = -1.2 + s * TREAD_D            # front face of this step
    y_c = y_front + TREAD_D / 2
    # tread: 3 slabs, nosing overhang, slight tilt/height jitter (worn, not machined)
    for i, x in enumerate((-0.735, 0.0, 0.735)):
        box(f'tread_{s}_{i}', (x + rnd.uniform(-0.006, 0.006), y_c - 0.02, top - 0.045 + rnd.uniform(-0.006, 0.006)),
            (0.71, TREAD_D + 0.05, 0.09),
            (rnd.uniform(-0.012, 0.012), rnd.uniform(-0.01, 0.01), rnd.uniform(-0.008, 0.008)),
            TREAD, bevel=0.028, jitter=0.005, rnd=rnd)
    # riser: 4 darker blocks under the nosing
    for i in range(4):
        x = -0.825 + i * 0.55
        box(f'riser_{s}_{i}', (x, y_front + 0.055, top - RISE/2 - 0.02),
            (0.52, 0.11, RISE - 0.03), (0, 0, rnd.uniform(-0.01, 0.01)),
            RISER, bevel=0.022, jitter=0.005, rnd=rnd)
    # cheek walls: individual block courses, stepped profile following the stair
    for sx in (-1, 1):
        for course in range(s + 1):
            z = course * RISE + RISE / 2
            box(f'cheek_{sx}_{s}_{course}', (sx * (1.30 + rnd.uniform(-0.015, 0.015)), y_c + rnd.uniform(-0.008, 0.008), z),
                (0.40, TREAD_D - 0.025, RISE - 0.015), (0, 0, rnd.uniform(-0.008, 0.008)),
                rnd.choice([CHEEK, CHEEK, CHEEK_D, STONE]), bevel=0.026, jitter=0.005, rnd=rnd)
        # stepped cap stone per step (not one giant ramp slab), overhangs inward
        box(f'cap_{sx}_{s}', (sx * 1.28, y_c, top + 0.055),
            (0.48, TREAD_D + 0.06, 0.13),
            (rnd.uniform(-0.015, 0.015), sx * rnd.uniform(0.0, 0.02), rnd.uniform(-0.01, 0.01)),
            CAP, bevel=0.032, jitter=0.005, rnd=rnd)
# back edge: block course closing the top landing
for i in range(5):
    x = -1.2 + i * 0.6
    box(f'back_{i}', (x, 1.24, 1.10), (0.57, 0.14, 0.22), (0, 0, rnd.uniform(-0.01, 0.01)),
        rnd.choice([CHEEK, STONE]), bevel=0.026, jitter=0.005, rnd=rnd)
# moss ONLY in joints: tread seams/corners, cap seams, cheek joints, foot
for i in range(52):
    kind = rnd.random()
    if kind < 0.45:      # tread seam / corner
        s = rnd.randrange(STEPS); x = rnd.choice([-1.08, -0.37, 0.37, 1.08]) + rnd.uniform(-0.05, 0.05)
        loc = (x, -1.2 + s*TREAD_D + rnd.uniform(0.02, 0.36), (s+1)*RISE + 0.005)
        sc = (rnd.uniform(0.04, 0.09), rnd.uniform(0.04, 0.09), 0.022)
    elif kind < 0.7:     # cap seam
        s = rnd.randrange(STEPS); sx = rnd.choice([-1, 1])
        loc = (sx * rnd.uniform(1.08, 1.45), -1.2 + s*TREAD_D + rnd.uniform(0, 0.4), (s+1)*RISE + 0.115)
        sc = (rnd.uniform(0.04, 0.08), rnd.uniform(0.04, 0.08), 0.02)
    elif kind < 0.9:     # cheek side joint
        sx = rnd.choice([-1, 1]); s = rnd.randrange(STEPS)
        loc = (sx * 1.505, -1.2 + s*TREAD_D + rnd.uniform(0, 0.4), rnd.uniform(0.1, (s+1)*RISE))
        sc = (0.02, rnd.uniform(0.05, 0.1), rnd.uniform(0.03, 0.06))
    else:                # foot
        loc = (rnd.uniform(-1.45, 1.45), rnd.uniform(-1.45, -1.25), 0.05)
        sc = (rnd.uniform(0.05, 0.1), rnd.uniform(0.05, 0.1), 0.03)
    blob(f'moss_{i}', loc, sc, MOSS, rnd=rnd)
# fallen / broken block beside the foot (storytelling, breaks the rectangle)
box('fallen_block', (1.78, -1.05, 0.11), (0.44, 0.34, 0.22), (0.06, -0.04, 0.5),
    STONE, bevel=0.035, jitter=0.01, rnd=rnd)
box('fallen_chip', (1.55, -1.38, 0.05), (0.2, 0.16, 0.1), (0, 0, 1.1),
    CHEEK_D, bevel=0.025, jitter=0.01, rnd=rnd)

cam, co, target = lights_and_camera(scene, (0, 0, 0.55), 4.6)
render_views(scene, cam, co, target, 'stairs_v3', 4.6)
save_and_export(scene, 'stairs_v3')
