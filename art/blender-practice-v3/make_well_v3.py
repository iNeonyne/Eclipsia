"""Eclipsia well v3. Silhouette first: squat Ø2.0m stone ring (2x2m module),
chunky posts, steep slate roof, hanging bucket + lantern focal points.
Run: blender -b --python make_well_v3.py"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
rnd = random.Random(23)
scene = setup_scene()
STONE = mat('stone', 'stone.png'); STONE_D = mat('stone_dark', 'stone_dark.png')
STONE_L = mat('stone_light', 'stone_light.png')
SLATE = mat('slate', 'slate.png', rough=0.8); SLATE_M = mat('slate_moss', 'slate_moss.png', rough=0.85)
WOOD = mat('wood', 'wood.png'); WOOD_D = mat('wood_dark', 'wood_dark.png')
ROPE = mat('rope', 'rope.png', rough=1.0)
WATER = mat('water', 'water.png', rough=0.18, emit=(0.01, 0.07, 0.10, 1), emit_s=0.5)
MOSS = mat('moss', 'moss.png', rough=1.0)
IRON = mat('iron', None, (0.16, 0.17, 0.20, 1), rough=0.5, metal=0.8)
MORTAR = mat('mortar', None, (0.10, 0.11, 0.12, 1), rough=1.0)
LAMP = mat('lamp_glass', None, (1.0, 0.62, 0.25, 1), rough=0.4, emit=(1.0, 0.55, 0.18, 1), emit_s=1.5)

ground_disc(1.75)
# dark mortar core shows in brick joints; deep shaft + water below rim (depth reads)
cyl('mortar_core', (0, 0, 0.30), 0.80, 0.60, m=MORTAR, verts=28, bevel=0)
cyl('water', (0, 0, 0.64), 0.68, 0.03, m=WATER, verts=32, bevel=0)
# plinth flagstones (irregular ring, grounds it on the 2x2 module)
for i in range(11):
    a = i / 11 * math.tau + rnd.uniform(-0.04, 0.04); r = rnd.uniform(0.93, 1.0)
    box(f'flag_{i}', (math.cos(a)*r, math.sin(a)*r, 0.035),
        (rnd.uniform(0.28, 0.38), rnd.uniform(0.42, 0.52), 0.07), (0, 0, a + rnd.uniform(-0.05, 0.05)),
        rnd.choice([STONE_D, STONE]), bevel=0.025, jitter=0.008, rnd=rnd)
# 3 courses of chunky individual bricks, staggered, jittered
for course, (z, h, r, n) in enumerate([(0.20, 0.27, 0.82, 12), (0.46, 0.25, 0.81, 12), (0.70, 0.23, 0.80, 12)]):
    for i in range(n):
        a = (i + (course % 2) * 0.5) / n * math.tau + rnd.uniform(-0.012, 0.012)
        rr = r + rnd.uniform(-0.015, 0.015)
        box(f'brick_{course}_{i}', (math.cos(a)*rr, math.sin(a)*rr, z + rnd.uniform(-0.008, 0.008)),
            (0.30, rnd.uniform(0.40, 0.46), h), (rnd.uniform(-0.015, 0.015), rnd.uniform(-0.015, 0.015), a),
            rnd.choice([STONE, STONE, STONE_D, STONE_L]), bevel=0.032, jitter=0.007, rnd=rnd)
# cap stones: fewer, bigger, overhanging rim = strong silhouette line
for i in range(10):
    a = i / 10 * math.tau + 0.15
    box(f'cap_{i}', (math.cos(a)*0.79, math.sin(a)*0.79, 0.90),
        (0.44, rnd.uniform(0.52, 0.58), 0.17), (rnd.uniform(-0.02, 0.02), rnd.uniform(-0.02, 0.02), a),
        rnd.choice([STONE_L, STONE_L, STONE]), bevel=0.04, jitter=0.006, rnd=rnd)
# moss clumps IN joints (clustered, muted, bigger than v2 dots), heavier at base/back
for i in range(26):
    a = rnd.uniform(-2.6, 0.9); z = rnd.choice([0.08, 0.33, 0.58, 0.82]); r = rnd.uniform(0.92, 0.99)
    blob(f'moss_{i}', (math.cos(a)*r, math.sin(a)*r, z),
         (rnd.uniform(0.05, 0.11), rnd.uniform(0.05, 0.11), rnd.uniform(0.025, 0.05)), MOSS, rnd=rnd)
for i in range(8):  # rubble at foot
    a = rnd.uniform(-2.8, 0.6); r = rnd.uniform(1.12, 1.3)
    box(f'rubble_{i}', (math.cos(a)*r, math.sin(a)*r, 0.04),
        (rnd.uniform(0.1, 0.2), rnd.uniform(0.1, 0.18), rnd.uniform(0.06, 0.1)),
        (0, 0, rnd.uniform(0, 3)), rnd.choice([STONE, STONE_D]), bevel=0.025, jitter=0.01, rnd=rnd)
# posts on stone feet, iron straps, braces
for sx in (-1, 1):
    box(f'post_foot_{sx}', (sx*0.80, 0, 1.02), (0.34, 0.36, 0.16), m=STONE_D, bevel=0.03, jitter=0.005, rnd=rnd)
    box(f'post_{sx}', (sx*0.80, 0, 1.78), (0.23, 0.26, 1.55), (0, sx*0.012, 0), WOOD_D, bevel=0.028, jitter=0.004, rnd=rnd)
    for z in (1.25, 2.28):
        box(f'strap_{sx}_{z}', (sx*0.80, 0, z), (0.26, 0.29, 0.07), m=IRON, bevel=0.012)
    cyl_between(f'brace_f_{sx}', (sx*0.80, -0.04, 2.05), (sx*0.80, -0.72, 2.52), 0.055, WOOD_D)
    cyl_between(f'brace_b_{sx}', (sx*0.80, 0.04, 2.05), (sx*0.80, 0.72, 2.52), 0.055, WOOD_D)
for sy in (-1, 1):  # eave beams
    box(f'eave_{sy}', (0, sy*0.84, 2.44), (2.35, 0.16, 0.17), m=WOOD_D, bevel=0.022, jitter=0.003, rnd=rnd)
box('ridge_beam', (0, 0, 3.02), (2.35, 0.18, 0.18), m=WOOD_D, bevel=0.022)
for sx in (-1, 1):  # gable rafters
    cyl_between(f'rafter_f_{sx}', (sx*0.80, -0.92, 2.50), (sx*0.80, 0, 3.02), 0.06, WOOD_D)
    cyl_between(f'rafter_b_{sx}', (sx*0.80, 0.92, 2.50), (sx*0.80, 0, 3.02), 0.06, WOOD_D)
# steep slate roof: thick individual shingles, mostly slate, few mossy (no patchwork)
slope = math.atan2(0.62, 1.08)
for s in (-1, 1):
    box(f'roof_slab_{s}', (0, s*0.54, 2.76), (2.45, 1.30, 0.07), (-s*slope, 0, 0), SLATE, bevel=0.015)
    for row in range(5):
        y = s * (1.02 - row * 0.205); z = 2.52 + row * 0.118
        for col in range(7):
            x = -1.02 + col * 0.34 + ((row % 2) * 0.15)
            if x > 1.12: continue
            m = SLATE_M if rnd.random() < 0.16 else SLATE
            box(f'shingle_{s}_{row}_{col}', (x + rnd.uniform(-0.01, 0.01), y, z),
                (0.33, 0.30, 0.055), (-s*slope + rnd.uniform(-0.025, 0.025), 0, rnd.uniform(-0.02, 0.02)),
                m, bevel=0.016, jitter=0.004, rnd=rnd)
for i in range(6):  # ridge caps
    cyl(f'ridge_cap_{i}', (-1.02 + i*0.41, 0, 3.12), 0.105, 0.40, (0, math.radians(90), 0),
        SLATE_M if i in (1, 4) else SLATE, verts=14)
# windlass + rope coils + crank
cyl('windlass', (0, 0, 1.98), 0.125, 1.95, (0, math.radians(90), 0), WOOD, verts=20)
for sx in (-1, 1):
    cyl(f'windlass_disc_{sx}', (sx*0.66, 0, 1.98), 0.165, 0.07, (0, math.radians(90), 0), WOOD_D, verts=20)
for i in range(8):
    torus(f'coil_{i}', (-0.20 + i*0.058, 0, 1.98), 0.14, 0.032, (0, math.radians(90), 0), ROPE)
cyl('crank_axle', (1.02, 0, 1.98), 0.05, 0.34, (0, math.radians(90), 0), IRON, verts=14)
cyl_between('crank_arm', (1.18, 0, 1.98), (1.18, 0.16, 1.72), 0.035, IRON)
cyl('crank_handle', (1.30, 0.16, 1.72), 0.05, 0.30, (0, math.radians(90), 0), WOOD, verts=14)
blob('crank_knob', (1.46, 0.16, 1.72), (0.07, 0.07, 0.07), WOOD, rnd=rnd)
# rope + bucket (staves, iron bands, handle) hanging over dark water
cyl_between('rope_down', (0.0, 0, 1.88), (0.04, 0, 1.52), 0.028, ROPE)
blob('knot', (0.04, 0, 1.50), (0.07, 0.07, 0.09), ROPE, rnd=rnd)
bx, bz = 0.04, 1.18
cyl('bucket_inner', (bx, 0, bz + 0.13), 0.23, 0.05, m=MORTAR, verts=24, bevel=0)
for i in range(12):
    a = i / 12 * math.tau
    box(f'stave_{i}', (bx + math.cos(a)*0.245, math.sin(a)*0.245, bz), (0.055, 0.13, 0.42),
        (0, 0, a), rnd.choice([WOOD, WOOD, WOOD_D]), bevel=0.013, jitter=0.003, rnd=rnd)
cyl('bucket_bottom', (bx, 0, bz - 0.22), 0.23, 0.05, m=WOOD_D, verts=24)
for dz in (-0.13, 0.11):
    torus(f'bucket_band_{dz}', (bx, 0, bz + dz), 0.265, 0.02, (0, 0, 0), IRON)
pts = [(bx + math.cos(t/10*math.pi)*0.26, 0, bz + 0.20 + math.sin(t/10*math.pi)*0.27) for t in range(11)]
for i in range(10):
    cyl_between(f'handle_{i}', pts[i], pts[i+1], 0.017, IRON, verts=8)
# hanging lantern at front eave corner: warm focal point, dark-fantasy read
lx, ly = -0.80, -0.92
cyl_between('lamp_chain', (lx, ly, 2.50), (lx, ly, 2.24), 0.014, IRON, verts=8)
box('lamp_top', (lx, ly, 2.22), (0.20, 0.20, 0.05), m=IRON, bevel=0.015)
box('lamp_glass', (lx, ly, 2.08), (0.115, 0.115, 0.20), m=LAMP, bevel=0.02)
box('lamp_base', (lx, ly, 1.95), (0.18, 0.18, 0.04), m=IRON, bevel=0.012)
for dx in (-1, 1):
    for dy in (-1, 1):
        cyl_between(f'lamp_bar_{dx}_{dy}', (lx+dx*0.085, ly+dy*0.085, 1.97),
                    (lx+dx*0.085, ly+dy*0.085, 2.20), 0.012, IRON, verts=6)
ld = bpy.data.lights.new('lamp_light', 'POINT'); ld.energy = 6; ld.color = (1, 0.6, 0.28)
lo = bpy.data.objects.new('lamp_light', ld); scene.collection.objects.link(lo); lo.location = (lx, ly, 2.08)

cam, co, target = lights_and_camera(scene, (0, 0, 1.55), 4.3)
render_views(scene, cam, co, target, 'well_v3', 4.3)
save_and_export(scene, 'well_v3')
