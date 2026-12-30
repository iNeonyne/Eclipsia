#!/usr/bin/env python3
"""M2 Briarford town layout candidate - low-poly Robert-K / muted Cainos, QC75.
Dense calm clustered houses, bent lane, market green+well, ford crossing east river.
Reuses m2housekit2 + m2envkit2 + m2props2 GLBs verbatim (copies in pack);
new briarford_mill + briarford_market_cross + organic ground/stream GLB generated.
Candidate only. Python software ortho proof, NOT Robert-K pipeline/in-engine.
No slab/checker ground, no raw store art, no spend/publish/push/integration.
"""
import json, math, os, random, shutil, struct, zipfile, hashlib
import numpy as np
from PIL import Image, ImageDraw

WS = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(WS, 'm2briarford1'); os.makedirs(OUT, exist_ok=True)
rng = random.Random(20261242)

def C(h): return tuple(int(h[i:i+2], 16)/255 for i in (1, 3, 5))
PAL = dict(grass=C('#666B18'), grass2=C('#70741F'), grass3=C('#5C6116'), grass4=C('#767A28'),
           dry=C('#8A8448'), dirt=C('#7C6A4E'), lane=C('#B3B0A4'), lane2=C('#8D8B80'),
           cobble=C('#9D9B90'), cobble2=C('#8A897C'), earth=C('#6E5B40'),
           water=C('#4E6E72'), water2=C('#5E7E80'), bank=C('#7A6E52'),
           plaster=C('#C9BBA0'), plaster2=C('#BBA98C'), timber=C('#5A4230'),
           timber2=C('#4A3526'), stone=C('#878579'), stone2=C('#767468'),
           roof=C('#7A5A44'), roof2=C('#6B4E3A'), roof3=C('#87644C'),
           door=C('#5E4630'), win=C('#FFC978'), iron=C('#4C4A46'), moss=C('#5C6B2E'))

# ---------- GLB reading (kit reuse) ----------
def read_glb(path):
    d = open(path, 'rb').read(); assert d[:4] == b'glTF', path
    ln, _ = struct.unpack('<II', d[12:20]); g = json.loads(d[20:20+ln])
    off = 20 + ln; bln, _ = struct.unpack('<II', d[off:off+8]); blob = d[off+8:off+8+bln]
    def acc(i):
        a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]
        dt = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[a['componentType']]
        n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
        return np.frombuffer(blob, dt, a['count']*n,
                             v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(a['count'], n)
    tris = []
    for node in g['nodes']:
        name = node.get('name', '')
        if '_LOD1' in name or '_COL' in name or 'mesh' not in node: continue
        for prim in g['meshes'][node['mesh']]['primitives']:
            pos = acc(prim['attributes']['POSITION']).astype(float)
            nor = acc(prim['attributes']['NORMAL']).astype(float)
            col = acc(prim['attributes']['COLOR_0']).astype(float)[:, :3] \
                if 'COLOR_0' in prim['attributes'] else np.tile([0.6, 0.6, 0.6], (len(pos), 1))
            idx = acc(prim['indices']).ravel()
            for k in range(0, len(idx), 3):
                j = idx[k:k+3]
                tris.append((pos[j], nor[j[0]], tuple(col[j[0]])))
    return tris

KIT_SRC = {}
for pack in ('m2housekit2', 'm2envkit2', 'm2props2'):
    d = os.path.join(WS, pack)
    for f in sorted(os.listdir(d)):
        if f.endswith('.glb') and f[:-4] not in KIT_SRC:
            KIT_SRC[f[:-4]] = os.path.join(d, f)
CACHE = {}
def kit_tris(name):
    if name not in CACHE: CACHE[name] = read_glb(KIT_SRC[name])
    return CACHE[name]

# ---------- new-mesh builder (mill, market cross) ----------
def tri(lst, a, b, c, col):
    a, b, c = [np.array(p, float) for p in (a, b, c)]
    n = np.cross(b-a, c-a); l = np.linalg.norm(n)
    if l < 1e-9: return
    lst.append((np.array([a, b, c]), n/l, col))
def quad(lst, a, b, c, d, col):  # a-b-c-d CCW seen from outside
    tri(lst, a, b, c, col); tri(lst, a, c, d, col)
def box(lst, cx, cy, cz, sx, sy, sz, col, yaw=0.0):
    co, si = math.cos(yaw), math.sin(yaw)
    def P(x, y, z):
        return (cx + co*x + si*z, cy + y, cz - si*x + co*z)
    x, y, z = sx/2, sy/2, sz/2
    quad(lst, P(-x,-y,-z), P(x,-y,-z), P(x,y,-z), P(-x,y,-z), col)      # front -Z
    quad(lst, P(x,-y,z), P(-x,-y,z), P(-x,y,z), P(x,y,z), col)          # back
    quad(lst, P(x,-y,-z), P(x,-y,z), P(x,y,z), P(x,y,-z), col)          # +X
    quad(lst, P(-x,-y,z), P(-x,-y,-z), P(-x,y,-z), P(-x,y,z), col)      # -X
    quad(lst, P(-x,y,-z), P(x,y,-z), P(x,y,z), P(-x,y,z), col)          # top
    quad(lst, P(-x,-y,z), P(x,-y,z), P(x,-y,-z), P(-x,-y,-z), col)      # bottom

def build_mill():
    """Watermill ~6.4w x 7.6h x 5d m, front -Z, wheel on +X (stream) side."""
    t = []
    # stone base courses (segmented, varied tone/depth - no slab)
    for row in range(3):
        y = 0.28 + row*0.52
        for i in range(6):
            x = -2.65 + i*1.06 + (0.25 if row % 2 else 0)
            if x > 2.8: continue
            box(t, x, y, -2.42, 1.0, 0.48, 0.22, PAL['stone'] if (i+row) % 2 else PAL['stone2'])
            box(t, x, y, 2.42, 1.0, 0.48, 0.22, PAL['stone2'] if (i+row) % 2 else PAL['stone'])
        for i in range(4):
            z = -1.8 + i*1.2
            box(t, -3.12, y, z, 0.22, 0.48, 1.12, PAL['stone'] if i % 2 else PAL['stone2'])
            box(t, 3.12, y, z, 0.22, 0.48, 1.12, PAL['stone2'] if i % 2 else PAL['stone'])
    box(t, 0, 0.85, 0, 6.3, 1.7, 4.9, PAL['stone2'])                    # base core
    box(t, 0, 2.95, 0, 6.0, 2.6, 4.6, PAL['plaster'])                   # walls
    box(t, 0, 4.32, 0, 6.25, 0.22, 4.85, PAL['timber'])                 # wall plate
    # timber frame front/back/sides
    for x in (-2.9, -1.45, 0, 1.45, 2.9):
        box(t, x, 2.95, -2.34, 0.2, 2.6, 0.1, PAL['timber'])
        box(t, x, 2.95, 2.34, 0.2, 2.6, 0.1, PAL['timber'])
    for z in (-2.2, 0, 2.2):
        box(t, -3.04, 2.95, z, 0.1, 2.6, 0.2, PAL['timber'])
    box(t, 0, 1.78, -2.34, 6.0, 0.2, 0.1, PAL['timber'])
    box(t, 0, 3.9, -2.34, 6.0, 0.18, 0.1, PAL['timber'])
    # gable ends (triangular prisms via quads/tris)
    for sx in (-3.0, 3.0):
        tri(t, (sx, 4.25, -2.3), (sx, 4.25, 2.3), (sx, 6.55, 0), PAL['plaster2'])
        box(t, sx, 5.1, 0, 0.12, 1.7, 0.18, PAL['timber'])
    # shingle roof rows both slopes, segmented muted browns, overhang
    roof_cols = [PAL['roof'], PAL['roof2'], PAL['roof3']]
    for side in (-1, 1):
        for row in range(6):
            f = row/6; y = 4.35 + f*2.25; z = side*(2.75 - f*2.55)
            for i in range(8):
                x = -3.15 + i*0.9
                box(t, x, y, z, 0.86, 0.16, 0.62, roof_cols[(i+row) % 3],
                    yaw=0)  # stepped rows read as shingles at 480
    box(t, 0, 6.72, 0, 7.0, 0.22, 0.5, PAL['timber2'])                  # ridge
    box(t, -2.2, 6.9, 0.6, 0.7, 1.5, 0.7, PAL['stone'])                 # chimney
    box(t, -2.2, 7.72, 0.6, 0.95, 0.18, 0.95, PAL['stone2'])
    # door + step + lit windows w/ mullions (front -Z)
    box(t, -1.2, 1.55, -2.52, 1.1, 2.2, 0.14, PAL['door'])
    box(t, -1.2, 2.72, -2.52, 1.35, 0.18, 0.2, PAL['timber'])
    box(t, -1.2, 0.18, -2.95, 1.6, 0.36, 0.9, PAL['stone'])
    for wx, wy in ((1.5, 2.6), (1.5, 3.8), (-2.2, 3.5), (2.6, 1.15)):
        box(t, wx, wy, -2.36, 0.78, 0.95, 0.1, PAL['win'])
        box(t, wx, wy, -2.42, 0.09, 0.95, 0.06, PAL['timber2'])
        box(t, wx, wy, -2.42, 0.78, 0.09, 0.06, PAL['timber2'])
        box(t, wx, wy-0.56, -2.42, 0.95, 0.12, 0.22, PAL['timber'])
    box(t, -3.08, 3.2, -0.8, 0.1, 0.9, 0.75, PAL['win'])                # side window
    # grain sacks + barrels hint by door (boxes/cyl-ish stacks)
    for i, (sx, sz) in enumerate(((0.4, -2.9), (1.1, -2.85), (0.75, -2.9))):
        box(t, sx, 0.32 + (0.55 if i == 2 else 0), sz, 0.62, 0.6, 0.5,
            PAL['dry'] if i % 2 else PAL['earth'], yaw=0.3*i)
    # waterwheel on +X: two segmented rims, paddles, spokes, hub, axle, posts, chute
    cx, cy, cz, R = 4.3, 2.3, 0.0, 2.2
    for rim_x in (cx-0.42, cx+0.42):
        for i in range(14):
            a = 2*math.pi*i/14
            y, z = cy + R*math.sin(a), cz + R*math.cos(a)
            box(t, rim_x, y, z, 0.18, 1.05, 0.34, PAL['roof3'] if i % 2 else PAL['dry'])
    for i in range(10):  # paddles between rims
        a = 2*math.pi*i/10 + 0.31
        y, z = cy + R*math.sin(a), cz + R*math.cos(a)
        box(t, cx, y, z, 1.0, 0.6, 0.16, PAL['dry'])
    for i in range(6):   # spokes
        a = 2*math.pi*i/6
        y, z = cy + (R/2)*math.sin(a), cz + (R/2)*math.cos(a)
        box(t, cx, y, z, 0.18, R, 0.18, PAL['timber'])
    box(t, cx, cy, cz, 1.15, 0.55, 0.55, PAL['timber2'])                # hub
    box(t, 3.45, cy, cz, 1.3, 0.3, 0.3, PAL['iron'])                    # axle to wall
    for pz in (-1.5, 1.5):                                              # support posts
        box(t, cx+0.55, 1.05, pz, 0.24, 2.1, 0.24, PAL['timber'])
    box(t, cx+0.55, 2.2, 0, 0.2, 0.2, 3.3, PAL['timber'])               # crossbeam
    for i in range(4):                                                  # millrace chute
        box(t, cx+0.1, 3.9 - i*0.28, -2.6 + i*0.55, 0.8, 0.14, 0.75, PAL['timber2'])
    return t

def build_market_cross():
    t = []
    box(t, 0, 0.18, 0, 2.2, 0.36, 2.2, PAL['stone2'])
    box(t, 0, 0.52, 0, 1.6, 0.34, 1.6, PAL['stone'])
    box(t, 0, 0.85, 0, 1.05, 0.34, 1.05, PAL['stone2'])
    box(t, 0, 2.2, 0, 0.34, 2.5, 0.34, PAL['timber'])
    box(t, 0, 3.55, 0, 1.7, 0.16, 0.16, PAL['timber'])                  # crossarm
    for sx in (-0.72, 0.72):                                            # lanterns
        box(t, sx, 3.32, 0, 0.07, 0.32, 0.07, PAL['iron'])
        box(t, sx, 3.05, 0, 0.34, 0.42, 0.34, PAL['win'])
        box(t, sx, 3.3, 0, 0.44, 0.1, 0.44, PAL['timber2'])
    box(t, 0, 3.95, 0, 0.5, 0.62, 0.12, PAL['roof2'])                   # hanging sign board
    box(t, 0, 4.42, 0, 0.16, 0.34, 0.16, PAL['timber2'])
    tri(t, (-0.3, 4.55, -0.3), (0.3, 4.55, -0.3), (0, 5.05, 0), PAL['roof'])
    tri(t, (0.3, 4.55, 0.3), (-0.3, 4.55, 0.3), (0, 5.05, 0), PAL['roof'])
    tri(t, (0.3, 4.55, -0.3), (0.3, 4.55, 0.3), (0, 5.05, 0), PAL['roof2'])
    tri(t, (-0.3, 4.55, 0.3), (-0.3, 4.55, -0.3), (0, 5.05, 0), PAL['roof2'])
    return t

NEW = {'briarford_mill': build_mill(), 'briarford_market_cross': build_market_cross()}

# ---------- layout / placements ----------
LANE = [(-24, 10.5), (-17, 8.2), (-11, 6.0), (-5, 4.6), (0.5, 3.4), (6, 2.2),
        (11, 0.8), (16.5, 1.4)]  # west gate -> market green -> ford
BRANCH_S = [(0.5, 3.6), (1.5, 7.5), (3.2, 11.5), (5.0, 16.0)]
STREAM = [(17.5, -16), (16.2, -10), (16.8, -4), (15.6, 2), (16.4, 8), (17.6, 15)]
SQUARE = (-0.5, 0.5)
def seg_dist(x, z, pts):
    best = 1e9
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        vx, vz = bx-ax, bz-az
        t = max(0, min(1, ((x-ax)*vx+(z-az)*vz)/(vx*vx+vz*vz)))
        best = min(best, math.hypot(x-(ax+t*vx), z-(az+t*vz)))
    return best

placements = []
def place(name, x, z, yaw, scale=1.0, kind='kit', note=''):
    placements.append(dict(asset=name, kind=kind, pos=[round(x, 2), 0, round(z, 2)],
                           yaw_deg=round(yaw, 1), scale=scale, note=note,
                           source=(os.path.relpath(KIT_SRC[name], WS) if name in KIT_SRC
                                   else 'generated m2_briarford1.py')))
def face_yaw(x, z, tx, tz):
    return math.degrees(math.atan2(-(tx-x), -(tz-z)))

# clustered houses facing lane/square/mill - irregular, not rows
place('house_inn_alba', 3.8, -8.4, face_yaw(3.8, -8.4, 0, 1.5), 1.0, note='Alba inn NE of market green')
place('briarford_mill', 11.4, -7.2, -55, 1.0, 'new',
      note='watermill, wheel +X over stream')
place('house_smithy', -7.8, -7.6, face_yaw(-7.8, -7.6, -2, 0), 0.95, note='smithy NW')
place('house_elder', -14.5, -3.8, face_yaw(-14.5, -3.8, -8, 2), 1.0, note='elder house W')
place('house_cottage', -11.8, 11.2, face_yaw(-11.8, 11.2, -5, 4), 1.0, note='cottage SW')
place('house_cottage', 4.6, 10.8, face_yaw(4.6, 10.8, 0, 3), 0.92, note='cottage SE')
place('house_cottage', -18.6, 0.6, face_yaw(-18.6, 0.6, -14, 5), 1.05, note='cottage west lane')
place('house_cottage', 8.6, 6.4, face_yaw(8.6, 6.4, 3, 2), 0.95, note='cottage E, stream side')
place('house_elder', -7.6, -11.4, face_yaw(-7.6, -11.4, -3, -4), 0.85, note='tall house NW backdrop')
place('house_cottage', 13.8, 4.8, face_yaw(13.8, 4.8, 8, 1), 0.88, note='mill cottage by stream')

# square / lane props
place('briar_well', SQUARE[0], SQUARE[1], 20, 1.9, note='well, square centre')
place('briarford_market_cross', 2.8, -1.8, -15, 1.0, 'new', note='market cross, square E')
place('briar_market_stall', -7.6, -3.2, face_yaw(-6.8, -1.6, -1, 1), 0.9)
place('briar_market_stall', 4.8, 5.8, face_yaw(3.4, 4.6, 0, 1), 0.85)
place('briar_crates_barrels', 5.2, -3.2, 40, 1.0)
place('briar_crates_barrels', -4.4, -3.6, -30, 0.9)
place('briar_cart', -8.2, 7.4, 60, 1.0)
place('briar_cart', 7.2, 3.4, -50, 0.9, note='grain cart to mill')
place('briar_signpost', -3.4, 5.0, 10, 1.0, note='lane fork sign')
place('briar_signpost', 9.8, -1.8, -35, 0.95, note='mill turning sign')
for x, z in ((-3.2, 3.2), (3.0, 2.6), (-12.0, 6.4), (11.0, -2.2), (-1.4, 9.2), (6.4, -5.4)):
    place('briar_lamp_post', x, z, 0, 1.0)
place('briar_bench', 1.8, 3.6, 170, 1.0); place('briar_bench', -2.6, -1.4, 5, 1.0)
place('briar_woodpile', 8.4, -8.2, -15, 1.0, note='by smithy')
place('briar_shrine', -19.8, -3.4, face_yaw(-19.8, -3.4, -15, 2), 1.0, note='west shrine')
place('briar_bridge_segment', 16.2, 7.8, 84, 1.05, note='foot bridge over ford river')
place('briar_ford_stones', 16.4, 1.5, 80, 1.35, note='Briarford ford crossing E')
place('briar_ford_stones', 16.8, -6.5, 20, 1.0, note='south ford stones')
place('briar_fence_gate', -15.5, 8.6, 24, 1.0, note='west lane gate')
for x, z, yaw in ((-14.5, -0.5, 80), (-9.5, 12.6, 12), (6.8, 12.2, -18), (10.8, 9.0, 55),
                  (-16.8, 11.8, 30), (1.8, -6.2, 88)):
    place('town_fence_run', x, z, yaw, 1.0)
for x, z, yaw in ((-9.8, 9.4, 15), (7.0, 9.6, -20), (-15.2, 3.8, 40), (11.6, 7.8, 70)):
    place('town_garden_plot', x, z, yaw, 1.0)
for x, z, yaw in ((-6.4, -5.6, 10), (2.2, -6.8, -25), (-13.8, 8.2, 45)):
    place('town_hedge', x, z, yaw, 1.0)

houses = [(p['pos'][0], p['pos'][2], 5.4*p['scale']) for p in placements
          if p['asset'].startswith('house_') or p['asset'] == 'briarford_mill']
def clear(x, z, r=0.8):
    if seg_dist(x, z, LANE) < 2.1 + r: return False
    if seg_dist(x, z, BRANCH_S) < 1.7 + r: return False
    if seg_dist(x, z, STREAM) < 2.0 + r: return False
    if math.hypot(x-SQUARE[0], z-SQUARE[1]) < 4.8 + r: return False
    return all(math.hypot(x-hx, z-hz) > hr + r for hx, hz, hr in houses)

tree_spots = [(-21,-8),(-17,-10),(-12,-9),(-3,-12),(3,-12),(10,-12),(20,-7),(21,0),
              (-22,4),(-20,13),(-13,14),(-5,14),(3,13.5),(11,12),(20,10),(-9,-7.5),
              (14,-11),(-19,-5),(-15,14.5),(7,14),(-21,10),(20,6),(-6,12.8),(13,10.5)]
trees = ['env_tree_oak_a', 'env_tree_pine_b', 'env_tree_birch_c', 'env_tree_round_d']
for i, (x, z) in enumerate(tree_spots):
    place(trees[i % 4], x+rng.uniform(-0.7, 0.7), z+rng.uniform(-0.7, 0.7),
          rng.randrange(360), round(rng.uniform(1.15, 1.6), 2), note='tree cluster')
for i, x in enumerate(range(-22, 24, 4)):
    place(trees[(i+1) % 4], x+rng.uniform(-1,1), -14.5+rng.uniform(-1,1),
          rng.randrange(360), round(rng.uniform(1.5,1.9),2), note='north tree wall')
scatter = [('env_bush_a',14),('env_bush_berry_b',8),('env_bush_wide_c',8),('env_bush_small_d',10),
           ('env_rock_a',6),('env_rock_flat_c',5),('env_rock_tall_b',4),('env_rock_bare_d',4),
           ('env_grass_a',16),('env_grass_tall_b',12),('env_grass_dense_c',12),('env_grass_sparse_d',10),
           ('env_flower_cream_a',6),('env_flower_rose_b',5),('env_flower_gold_c',5),('env_flower_lilac_d',5),
           ('env_fern_clump',8),('env_stump',3),('env_fallen_log',3),('env_mushroom_cluster',4)]
for name, n in scatter:
    if name not in KIT_SRC: continue
    done = tries = 0
    while done < n and tries < 400:
        tries += 1
        x, z = rng.uniform(-23, 23), rng.uniform(-13.5, 14.5)
        if not clear(x, z, 0.3 if 'grass' in name or 'flower' in name else 0.9): continue
        place(name, x, z, rng.randrange(360), round(rng.uniform(0.8, 1.25), 2))
        done += 1

# ---------- organic ground + stream (own GLB + render) ----------
ground_tris = []
def gtri(a, b, c, col):
    a, b, c = [np.array(p, float) for p in (a, b, c)]
    n = np.cross(b-a, c-a); l = np.linalg.norm(n)
    if l < 1e-9: return
    if n[1] < 0: b, c = c, b; n = -n
    ground_tris.append((np.array([a, b, c]), n/l, col))
def patch(cx, cz, r, col, y=0.0, irr=0.35, seg=9):
    pts = []
    for i in range(seg):
        a = 2*math.pi*i/seg; rr = r*(1+rng.uniform(-irr, irr))
        pts.append((cx+rr*math.cos(a), y, cz+rr*math.sin(a)*0.78))
    for i in range(seg): gtri((cx, y, cz), pts[i], pts[(i+1) % seg], col)
patch(0, 0, 48, PAL['grass'], y=-0.06, irr=0.10, seg=16)
for _ in range(190):
    patch(rng.uniform(-30, 30), rng.uniform(-19, 20), rng.uniform(1.6, 4.2),
          rng.choice([PAL['grass2'], PAL['grass3'], PAL['grass3'], PAL['grass4'], PAL['dry'], PAL['moss']]),
          y=-0.04+rng.uniform(0, 0.015))
for hx, hz, hr in houses: patch(hx, hz, hr*0.95, PAL['dirt'], y=-0.02, irr=0.3)
patch(SQUARE[0], SQUARE[1], 6.6, PAL['earth'], y=-0.015, irr=0.25, seg=12)
cx, cz = SQUARE; ring = []
for i in range(14):
    a = 2*math.pi*i/14; rr = 6.0*(1+rng.uniform(-0.14, 0.14))
    ring.append((cx+rr*math.cos(a), 0.0, cz+rr*math.sin(a)*0.8))
for i in range(14):
    gtri((cx, 0.0, cz), ring[i], ring[(i+1) % 14], PAL['cobble'] if i % 2 else PAL['cobble2'])
    mid = tuple((np.array(ring[i])+np.array(ring[(i+1) % 14]))/2)
    patch(mid[0]*0.55+cx*0.45, mid[2]*0.55+cz*0.45, rng.uniform(0.7, 1.1),
          PAL['lane2'] if i % 3 else PAL['cobble'], y=0.008, irr=0.4, seg=7)
def ribbon(points, width, col, y, wob=0.25):
    left, right = [], []
    for i, (x, z) in enumerate(points):
        (ax, az), (bx, bz) = points[max(0, i-1)], points[min(len(points)-1, i+1)]
        dx, dz = bx-ax, bz-az; l = math.hypot(dx, dz); nx, nz = -dz/l, dx/l
        w = width/2*(1+rng.uniform(-wob, wob))
        left.append((x+nx*w, y, z+nz*w)); right.append((x-nx*w, y, z-nz*w))
    for i in range(len(points)-1):
        gtri(left[i], right[i], right[i+1], col); gtri(left[i], right[i+1], left[i+1], col)
# stream: bank ribbon under narrower faceted water ribbon + millpond
ribbon(STREAM, 6.0, PAL['bank'], -0.03, wob=0.18)
ribbon(STREAM, 4.6, PAL['water'], -0.012, wob=0.22)
ribbon([(x+0.5, z) for x, z in STREAM], 1.7, PAL['water2'], -0.004, wob=0.35)
patch(16.4, -5.5, 4.0, PAL['water'], y=-0.01, irr=0.3, seg=11)   # millpond by wheel
for i in range(26):  # bank stones / foam flecks, breaks flat water read
    t = rng.random()*(len(STREAM)-1); k = int(t); f = t-k
    x = STREAM[k][0]*(1-f)+STREAM[min(k+1, len(STREAM)-1)][0]*f + rng.uniform(-1.9, 1.9)
    z = STREAM[k][1]*(1-f)+STREAM[min(k+1, len(STREAM)-1)][1]*f + rng.uniform(-1.2, 1.2)
    patch(x, z, rng.uniform(0.3, 0.65),
          rng.choice([PAL['cobble'], PAL['water2'], PAL['bank']]), y=0.006, irr=0.45, seg=7)
ribbon(LANE, 4.0, PAL['lane2'], -0.005); ribbon(LANE, 3.1, PAL['lane'], 0.004)
ribbon(BRANCH_S, 3.0, PAL['lane2'], -0.004); ribbon(BRANCH_S, 2.3, PAL['lane'], 0.005)
for i in range(50):
    t = rng.random()*(len(LANE)-1); k = int(t); f = t-k
    x = LANE[k][0]*(1-f)+LANE[min(k+1, len(LANE)-1)][0]*f + rng.uniform(-1.3, 1.3)
    z = LANE[k][1]*(1-f)+LANE[min(k+1, len(LANE)-1)][1]*f + rng.uniform(-1.3, 1.3)
    patch(x, z, rng.uniform(0.35, 0.8), rng.choice([PAL['cobble'], PAL['dirt'], PAL['lane2']]),
          y=0.01, irr=0.45, seg=7)

# ---------- assemble scene ----------
def xform(tris, yaw_deg, tx, tz, s):
    y = math.radians(yaw_deg); co, si = math.cos(y), math.sin(y)
    R = np.array([[co, 0, si], [0, 1, 0], [-si, 0, co]])
    return [(pts @ R.T * s + np.array([tx, 0, tz]), R @ n, col) for pts, n, col in tris]
scene = list(ground_tris); GROUND_N = len(ground_tris)
used = {}
for p in placements:
    t = NEW[p['asset']] if p['kind'] == 'new' else kit_tris(p['asset'])
    used[p['asset']] = used.get(p['asset'], 0) + 1
    tt = [(pts, n, tuple(0.28*c+0.72*m for c, m in zip(col, (0.34, 0.40, 0.17)))
           if (col[1] > col[0]+0.08 or (col[2] > col[0]+0.15 and col[1] > col[0])) and col[0] < 0.75
           else col) for pts, n, col in t]
    scene += xform(tt, p['yaw_deg'], p['pos'][0], p['pos'][2], p['scale'])

# ---------- GLB writing ----------
def write_glb(path, tris, name, gen):
    v = np.array([p for pts, n, c in tris for p in pts], np.float32)
    nor = np.array([n for pts, n, c in tris for _ in pts], np.float32)
    col = np.array([[*c, 1.0] for pts, n, c in tris for _ in pts], np.float32)
    idx = np.arange(len(v), dtype=np.uint32)
    parts, views, accs = [], [], []
    def add(arr, dt, typ):
        raw = arr.astype(dt).tobytes(); raw += b'\0'*((4-len(raw) % 4) % 4)
        views.append(dict(buffer=0, byteOffset=sum(len(x) for x in parts), byteLength=len(raw)))
        parts.append(raw)
        a = dict(bufferView=len(views)-1, componentType={np.float32: 5126, np.uint32: 5125}[dt],
                 count=len(arr), type=typ)
        if typ == 'VEC3': a['min'] = arr.min(0).tolist(); a['max'] = arr.max(0).tolist()
        accs.append(a); return len(accs)-1
    prim = dict(attributes=dict(POSITION=add(v, np.float32, 'VEC3'),
                                NORMAL=add(nor, np.float32, 'VEC3'),
                                COLOR_0=add(col, np.float32, 'VEC4')),
                indices=add(idx, np.uint32, 'SCALAR'), material=0)
    blob = b''.join(parts)
    g = dict(asset=dict(version='2.0', generator=gen), scene=0, scenes=[dict(nodes=[0])],
             nodes=[dict(name=name, mesh=0)],
             meshes=[dict(name=name, primitives=[prim])],
             materials=[dict(name='vertex_colour', pbrMetallicRoughness=dict(
                 baseColorFactor=[1, 1, 1, 1], roughnessFactor=0.95, metallicFactor=0),
                 doubleSided=True)],
             accessors=accs, bufferViews=views, buffers=[dict(byteLength=len(blob))])
    js = json.dumps(g).encode(); js += b' '*((4-len(js) % 4) % 4)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, 12+8+len(js)+8+len(blob)))
        f.write(struct.pack('<II', len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack('<II', len(blob), 0x004E4942)); f.write(blob)

write_glb(os.path.join(OUT, 'briarford_ground.glb'), ground_tris, 'briarford_ground', 'm2_briarford1 python')
for name, t in NEW.items():
    write_glb(os.path.join(OUT, name + '.glb'), t, name, 'm2_briarford1 python')
hashes = {}
for name in sorted(used):
    if name in NEW: continue
    dst = os.path.join(OUT, name + '.glb')
    shutil.copy(KIT_SRC[name], dst)
    h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
    assert h(dst) == h(KIT_SRC[name]), name
    hashes[name] = h(dst)[:12]

# ---------- render 480x270 day/night + preview ----------
def render(W, H, night=False):
    yaw, pitch = math.radians(24), math.radians(29)
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    def proj(p):
        x, y, z = p; x1 = cy*x+sy*z; z1 = -sy*x+cy*z
        return x1, cp*y-sp*z1, sp*y+cp*z1
    P = [([proj(p) for p in pts], n, col, 0 if i < GROUND_N else 1)
         for i, (pts, n, col) in enumerate(scene)]
    core = [proj((x, y, z)) for x in (-21.5, 21.5) for z in (-13.5, 12.5) for y in (0, 9.0)]
    lo_x, hi_x = min(p[0] for p in core), max(p[0] for p in core)
    lo_y, hi_y = min(p[1] for p in core), max(p[1] for p in core)
    sc = min(W/(hi_x-lo_x), H/(hi_y-lo_y))*0.98
    ox, oy = W/2-(lo_x+hi_x)/2*sc, H/2+(lo_y+hi_y)/2*sc
    img = Image.new('RGB', (W, H), (26, 34, 56) if night else (166, 188, 202))
    dr = ImageDraw.Draw(img, 'RGBA')
    light = np.array([-0.45, 0.8, -0.4]); light /= np.linalg.norm(light)
    for pts, n, col, layer in sorted(P, key=lambda t: (t[3], sum(p[2] for p in t[0]))):
        nn = np.array([cy*n[0]+sy*n[2], cp*n[1]-sp*(-sy*n[0]+cy*n[2]),
                       sp*n[1]+cp*(-sy*n[0]+cy*n[2])])
        if nn[2] < -0.02: continue
        sh = 0.58+0.42*max(0.0, float(np.dot(n, light)))
        is_win = col[0] > 0.9 and col[1] > 0.7 and col[2] < 0.55
        if night:
            if is_win: rgb = (255, 205, 130)
            else:
                rgb = tuple(min(255, int(255*c*sh*0.34)) for c in col)
                rgb = (int(rgb[0]*0.72), int(rgb[1]*0.84), min(255, int(rgb[2]*1.3)+8))
        else:
            rgb = tuple(min(255, int(255*c*sh)) for c in col)
        dr.polygon([(ox+p[0]*sc, oy-p[1]*sc) for p in pts], fill=rgb)
    if night:
        for p in placements:
            if p['asset'] in ('briar_lamp_post', 'briarford_market_cross'):
                gy0 = 3.05 if p['asset'] == 'briarford_market_cross' else 2.6
                gx, gy, _ = proj((p['pos'][0], gy0, p['pos'][2]))
                X, Y, r = ox+gx*sc, oy-gy*sc, max(5, sc*0.85)
                dr.ellipse([X-r, Y-r*0.7, X+r, Y+r*0.7], fill=(255, 190, 110, 34))
                dr.ellipse([X-2, Y-2, X+2, Y+2], fill=(255, 220, 160, 230))
    return img

render(480, 270, False).save(os.path.join(OUT, 'proof_scene_480x270_day.png'))
render(480, 270, True).save(os.path.join(OUT, 'proof_scene_480x270_night.png'))
render(960, 540, False).save(os.path.join(OUT, 'preview_2x.png'))
sheet = Image.new('RGB', (960, 270))
sheet.paste(render(480, 270, False), (0, 0)); sheet.paste(render(480, 270, True), (480, 0))
sheet.save(os.path.join(OUT, 'preview_sheet.png'))

# ---------- anchors / stats / placements / manifest ----------
anchors = dict(
    collision='proposals only, untested: house/mill AABB from kit COL; well/cross/lamp cylinder r0.6-1.2; '
              'fence/hedge/stall/cart box; trees/rocks cylinder; stream blocked except bridge/ford; '
              'lane/square/branch walk surface y=0',
    walk_surface_y=0, square_centre_xz=list(SQUARE), lane_centreline_xz=LANE,
    branch_south_xz=BRANCH_S, stream_centreline_xz=STREAM,
    mill_wheel_anchor=[15.0, 2.15, -6.8], mill_door_anchor=[10.6, 1.55, -9.2],
    well_anchor=[SQUARE[0], 1.2, SQUARE[1]], market_cross_lantern_y=3.05,
    lod1='kit LOD1/COL nodes carried in reused GLBs, untested in scene; new mill/cross/ground no LOD yet')
json.dump(anchors, open(os.path.join(OUT, 'anchors.json'), 'w'), indent=1)
doc = dict(pack='m2briarford1', candidate=True, scale='metres, +Y up, base y=0, kit front -Z',
           layout='Briarford: bent lane west gate->market green(well+market cross)->ford crossing east river, watermill NE, '
                  'south branch, 10 clustered houses facing lane/square, gardens/fences, tree backdrop',
           lane_centreline_xz=LANE, square_centre_xz=list(SQUARE), stream_xz=STREAM,
           ground='briarford_ground.glb (meadow patches, cobble square fan, bent lane ribbons, stream/millpond)',
           assets_used=used, placement_count=len(placements), placements=placements)
json.dump(doc, open(os.path.join(OUT, 'scene_placements.json'), 'w'), indent=1)
json.dump(doc, open(os.path.join(OUT, 'placement.json'), 'w'), indent=1)

verify = {}
for name in sorted(used):
    verify[name] = len(read_glb(os.path.join(OUT, name + '.glb')))
verify['briarford_ground'] = len(read_glb(os.path.join(OUT, 'briarford_ground.glb')))
stats = dict(scene_tris=len(scene), ground_tris=len(ground_tris),
             mill_tris=len(NEW['briarford_mill']), cross_tris=len(NEW['briarford_market_cross']),
             placements=len(placements), assets=len(used), verify_tris=verify,
             reused_sha256_12=hashes)
json.dump(stats, open(os.path.join(OUT, 'stats.json'), 'w'), indent=1)

qc = dict(variety=8, style_fit=8, detail=7, palette=8, pack_proof=9, cainos_exact=6)
total = sum(qc.values())
fails = ['procedural Python (not Marmor/Blender); reused kit geometry carries house/env/props fails, vertex-colour only',
         'mill roof stepped shingle rows, wheel rims/paddles boxy and small in proof; square/well partly obscured by stalls/props at 480x270; no wheel animation anchor tested',
         'ground/stream patches flat-shaded fans/ribbons, water opaque no anim/reflection; no texture/AO/shadows in proof',
         'painter-sorted ortho render, no engine light; night glow composite',
         'placement collision/Y-sort not engine-tested; kit LOD/COL untested in scene, new meshes no LOD',
         'saturated green/teal kit tris tinted muted-olive in assembled scene only; kit GLB copies unchanged (sha256-verified)',
         'scale vs Elyra, beside-real Robert-K, in-engine NOT RUN; look Neonyne verdict, independent QC owed; candidate only']
manifest = dict(pack='m2briarford1', candidate=True,
    method='Python layout reusing m2housekit2/m2envkit2/m2props2 GLBs verbatim + new briarford_mill/'
           'briarford_market_cross/organic ground-stream GLBs; software ortho proof, NOT Robert-K/in-engine (NOT RUN)',
    placements=len(placements), assets_used=used, scene_tris=len(scene),
    ground_tris=len(ground_tris), verify_tris=verify,
    qc={**qc, 'total': '%d/60=%.1f' % (total, total/60*100)}, fails=fails)
json.dump(manifest, open(os.path.join(OUT, 'MANIFEST.json'), 'w'), indent=1)
md = ['# m2briarford1 candidate',
      'QC %d/60 = %.1f maker-QC only (vs 75), style-fit blocker, look Neonyne.' % (total, total/60*100), '',
      '- Briarford town: bent lane west gate → market green (well + market cross) → ford crossing + foot bridge on east river, watermill NE, south branch',
      '- 10 clustered houses (inn/smithy/elder/cottages/mill) facing lane/square, stalls/carts/lamps/gardens/fences',
      '- %d placements, %d assets (reused GLBs verbatim sha256-checked + new mill/cross/ground)' %
      (len(placements), len(used)),
      '- Organic ground: irregular meadow patches, cobble-fan square, wobbly lane ribbons, stream+millpond; no grid/checker/slab',
      '- proof_scene_480x270 day+night + preview_sheet/preview_2x; metres +Y base y=0, front -Z',
      '- anchors.json collision/walk/mill-wheel proposals; stats.json tris/verify', '', 'Fails:'] + \
     ['- ' + f for f in fails]
open(os.path.join(OUT, 'MANIFEST.md'), 'w').write('\n'.join(md) + '\n')
shutil.copy(os.path.abspath(__file__), os.path.join(OUT, 'm2_briarford1.py'))
with zipfile.ZipFile(os.path.join(OUT, 'm2briarford1.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(OUT):
        for f in sorted(files):
            p = os.path.join(root, f)
            if not p.endswith('m2briarford1.zip'): z.write(p, os.path.relpath(p, OUT))
z = zipfile.ZipFile(os.path.join(OUT, 'm2briarford1.zip'))
print(json.dumps(dict(qc=manifest['qc'], placements=len(placements), assets=len(used),
                      scene_tris=len(scene), ground_tris=len(ground_tris),
                      mill_tris=len(NEW['briarford_mill']), cross_tris=len(NEW['briarford_market_cross']),
                      zip_entries=len(z.namelist()), zip_test=z.testzip(),
                      zip_kb=os.path.getsize(os.path.join(OUT, 'm2briarford1.zip'))//1024), indent=1))
