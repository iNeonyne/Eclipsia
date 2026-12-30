#!/usr/bin/env python3
"""M2 village layout candidate - low-poly Robert-K / muted Cainos, QC75.
Reuses m2housekit1 + m2envkit1 + m2props1 GLBs (kit refs in placement.json,
copies in kit/). Organic bent lane + square + well, clustered houses, trees,
irregular ground variation (no grid/checker, no flat slab paths).
Candidate only. Python software ortho proof, NOT Robert-K pipeline/in-engine.
"""
import json, math, os, random, shutil, struct, zipfile
import numpy as np
from PIL import Image, ImageDraw

WS = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(WS, 'm2village1'); KIT = os.path.join(OUT, 'kit')
os.makedirs(KIT, exist_ok=True)
rng = random.Random(20261230)

def C(h): return tuple(int(h[i:i+2], 16)/255 for i in (1, 3, 5))
PAL = dict(grass=C('#666B18'), grass2=C('#70741F'), grass3=C('#5C6116'), grass4=C('#767A28'),
           dry=C('#8A8448'), dirt=C('#7C6A4E'), lane=C('#A09D92'), lane2=C('#8D8B80'),
           cobble=C('#8D8B80'), cobble2=C('#7C7B6E'), earth=C('#6E5B40'),
           water=C('#4E6E72'), leaf=C('#5C6B2E'), win=C('#FFC978'))

# ---------- GLB reading ----------
def read_glb(path):
    d = open(path, 'rb').read(); assert d[:4] == b'glTF', path
    ln, _ = struct.unpack('<II', d[12:20]); g = json.loads(d[20:20+ln])
    off = 20 + ln; bln, _ = struct.unpack('<II', d[off:off+8]); blob = d[off+8:off+8+bln]
    def acc(i):
        a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]
        dt = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[a['componentType']]
        n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
        arr = np.frombuffer(blob, dt, a['count']*n, v.get('byteOffset', 0)).reshape(a['count'], n)
        return arr
    tris = []  # (pts(3,3), normal, colour)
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
for pack in ('m2housekit1', 'm2envkit1', 'm2props1'):
    d = os.path.join(WS, pack)
    for f in sorted(os.listdir(d)):
        if f.endswith('.glb'): KIT_SRC[f[:-4]] = os.path.join(d, f)
CACHE = {}
def kit_tris(name):
    if name not in CACHE: CACHE[name] = read_glb(KIT_SRC[name])
    return CACHE[name]

# ---------- placement ----------
# lane centreline (bent, west -> square -> east/south-east), metres XZ
LANE = [(-24, 9), (-17, 6.5), (-10, 4.5), (-4, 3.2), (1.5, 2.6), (7, 1.2),
        (12, -0.8), (17, -3.2), (23, -6.5)]
SQUARE = (0.5, 1.0)  # centre, well here; lane passes its north edge
def lane_dist(x, z):
    best = 1e9
    for (ax, az), (bx, bz) in zip(LANE, LANE[1:]):
        vx, vz = bx-ax, bz-az; t = max(0, min(1, ((x-ax)*vx+(z-az)*vz)/(vx*vx+vz*vz)))
        best = min(best, math.hypot(x-(ax+t*vx), z-(az+t*vz)))
    return best

placements = []
def place(name, x, z, yaw_deg, scale=1.0, kind='kit', note=''):
    placements.append(dict(asset=name, kind=kind, pos=[round(x, 2), 0, round(z, 2)],
                           yaw_deg=yaw_deg, scale=scale, note=note,
                           kit_ref=('kit/%s.glb' % name) if kind == 'kit' else None,
                           source=(os.path.relpath(KIT_SRC[name], WS) if name in KIT_SRC else None)))

# houses clustered round square/lane, fronts (-Z local) turned to face lane/square.
# yaw such that local -Z faces target: yaw = atan2(-(tx-x), -(tz-z)) in deg approx via rotY below.
def face_yaw(x, z, tx, tz):
    # rotY(yaw) maps local (0,0,-1) to (-sin yaw, 0, -cos yaw); want dir (dx,dz) normalised
    dx, dz = tx-x, tz-z
    return round(math.degrees(math.atan2(-dx, -dz)), 1)

place('house_inn_alba', -2.5, -8.5, face_yaw(-2.5, -8.5, 0.5, 2), 1.0, note='Alba inn, north of square')
place('house_smithy', 11.5, -6.5, face_yaw(11.5, -6.5, 7, 1), 1.0, note='smithy east, forge to lane')
place('house_elder', -13.5, -4.5, face_yaw(-13.5, -4.5, -8, 3), 1.0, note='elder house west')
place('house_cottage', -11.5, 11.5, face_yaw(-11.5, 11.5, -5, 3), 1.0, note='cottage SW of square')
place('house_cottage', 11.0, 10.5, face_yaw(11.0, 10.5, 3, 2), 0.92, note='cottage SE, smaller')
place('house_cottage', -18.5, 1.5, face_yaw(-18.5, 1.5, -14, 5), 1.05, note='cottage west lane')
place('house_cottage', 17.5, 4.5, face_yaw(17.5, 4.5, 13, -1), 0.95, note='cottage east lane')
place('house_elder', 18.5, -9.5, face_yaw(18.5, -9.5, 16, -4), 0.85, note='tall house far east, backdrop')

# square / lane props
place('briar_well', SQUARE[0], SQUARE[1], 15, 1.55, note='well, square centre')
place('briar_market_stall', -8.5, -2.5, face_yaw(-8.5, -2.5, 0, 2), 0.9)
place('briar_crates_barrels', 5.6, -1.6, 40, 1.0)
place('briar_cart', -8.5, 6.8, 65, 1.0)
place('briar_crates_barrels', 3.8, -3.4, 20, 1.0)
place('briar_crates_barrels', -5.8, -3.8, -35, 0.9)
place('briar_signpost', -3.2, 4.6, 10, 1.0, note='lane fork sign')
place('briar_lamp_post', -2.8, 3.4, 0, 1.0); place('briar_lamp_post', 4.2, 3.0, 0, 1.0)
place('briar_lamp_post', -12.5, 5.8, 0, 1.0); place('briar_lamp_post', 12.8, 0.6, 0, 1.0)
place('briar_bench', 2.6, 4.4, 175, 1.0); place('briar_bench', -1.8, -1.6, 8, 1.0)
place('briar_woodpile', 12.2, -6.8, -20, 1.0, note='by smithy')
place('briar_bench', -13.5, 8.5, 78, 1.0)
place('briar_cart', 11.5, 6.8, -55, 0.9)
place('briar_shrine', -19.5, -2.5, face_yaw(-19.5, -2.5, -16, 2), 1.0, note='west shrine')
place('briar_bridge_segment', 21.5, -10.5, 38, 1.0, note='east ford approach')
place('briar_ford_stones', 19.0, -12.5, 20, 1.0)
place('briar_lamp_post', -1.6, 8.6, 0, 1.0); place('briar_signpost', 1.8, 6.4, -30, 0.95)
place('briar_cart', 3.4, 10.8, 120, 0.95); place('briar_crates_barrels', -4.6, 12.4, 15, 0.95)
place('briar_bench', -3.4, 6.8, 160, 1.0)

houses = [(p['pos'][0], p['pos'][2], 5.2*p['scale']) for p in placements if p['asset'].startswith('house_')]
def clear(x, z, r=0.8):
    if lane_dist(x, z) < 2.1 + r: return False
    if math.hypot(x-SQUARE[0], z-SQUARE[1]) < 4.6 + r: return False
    return all(math.hypot(x-hx, z-hz) > hr + r for hx, hz, hr in houses)

# trees: clustered backdrop north + groves, not rows
tree_spots = [(-21,-7),(-18,-9),(-14,-8),(-8,-10),(-4,-11),(2,-11),(6,-10.5),(13,-10),
              (20,-4),(22,1),(-22,3),(-20,12),(-12,13),(-2,13),(4,12.5),(11,10),(17,8),
              (-9,-6.5),(14.5,-7.5),(-19,-5),(-15,13),(-5,14.5),(3,13.5),(14,13),(-20,9),(20,9)]
trees = ['env_tree_oak_a','env_tree_pine_b','env_tree_birch_c','env_tree_round_d']
for i,(x,z) in enumerate(tree_spots):
    place(trees[i % 4], x+rng.uniform(-0.7,0.7), z+rng.uniform(-0.7,0.7),
          rng.randrange(360), round(rng.uniform(1.15,1.6),2), note='tree cluster')
# scatter bushes/rocks/grass/flowers, calm density, kept off lane/square/houses
scatter = [('env_bush_a',14),('env_bush_berry_b',8),('env_bush_wide_c',8),('env_bush_small_d',10),
           ('env_rock_a',6),('env_rock_flat_c',5),('env_rock_tall_b',4),('env_rock_bare_d',4),
           ('env_grass_a',16),('env_grass_tall_b',12),('env_grass_dense_c',12),('env_grass_sparse_d',10),
           ('env_flower_cream_a',6),('env_flower_rose_b',5),('env_flower_gold_c',5),('env_flower_lilac_d',5)]
for name, n in scatter:
    done = tries = 0
    while done < n and tries < 300:
        tries += 1
        x, z = rng.uniform(-23, 23), rng.uniform(-13, 14)
        if not clear(x, z, 0.3 if 'grass' in name or 'flower' in name else 0.9): continue
        place(name, x, z, rng.randrange(360), round(rng.uniform(0.8,1.25),2))
        done += 1

# ---------- organic ground (own GLB + render) ----------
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
# base meadow: overlapping irregular patches, varied muted greens (no checker)
patch(0, 0, 46, PAL['grass'], y=-0.05, irr=0.10, seg=16)
for _ in range(130):
    x, z = rng.uniform(-30, 30), rng.uniform(-19, 20)
    patch(x, z, rng.uniform(1.6, 4.2), rng.choice([PAL['grass2'], PAL['grass3'], PAL['grass4'], PAL['dry']]),
          y=-0.03+rng.uniform(0, 0.015))
# worn earth round houses / square fringe
for hx, hz, hr in houses: patch(hx, hz, hr*0.95, PAL['dirt'], y=-0.015, irr=0.3)
patch(SQUARE[0], SQUARE[1], 6.4, PAL['earth'], y=-0.012, irr=0.25, seg=12)
# square cobbles: irregular fan, alternating muted tones, not a slab
cx, cz = SQUARE
ring = []
for i in range(14):
    a = 2*math.pi*i/14; rr = 5.9*(1+rng.uniform(-0.14, 0.14))
    ring.append((cx+rr*math.cos(a), 0.0, cz+rr*math.sin(a)*0.8))
for i in range(14):
    gtri((cx, 0.0, cz), ring[i], ring[(i+1) % 14], PAL['cobble'] if i % 2 else PAL['cobble2'])
    mid = tuple((np.array(ring[i])+np.array(ring[(i+1) % 14]))/2)
    patch(mid[0]*0.55+cx*0.45, mid[2]*0.55+cz*0.45, rng.uniform(0.7, 1.1),
          PAL['lane2'] if i % 3 else PAL['cobble'], y=0.008, irr=0.4, seg=7)
# bent lane ribbon following centreline, wobbly width/edges + worn centre
def ribbon(points, width, col, y, wob=0.25):
    left, right = [], []
    for i, (x, z) in enumerate(points):
        (ax, az), (bx, bz) = points[max(0, i-1)], points[min(len(points)-1, i+1)]
        dx, dz = bx-ax, bz-az; l = math.hypot(dx, dz); nx, nz = -dz/l, dx/l
        w = width/2*(1+rng.uniform(-wob, wob))
        left.append((x+nx*w, y, z+nz*w)); right.append((x-nx*w, y, z-nz*w))
    for i in range(len(points)-1):
        gtri(left[i], right[i], right[i+1], col); gtri(left[i], right[i+1], left[i+1], col)
ribbon(LANE, 4.0, PAL['lane2'], -0.005)
ribbon(LANE, 3.1, PAL['lane'], 0.004)
BRANCH=[(0.5,2.8),(-0.4,6.5),(-1.8,10.5),(-2.4,15.5)]
ribbon(BRANCH, 3.0, PAL['lane2'], -0.004); ribbon(BRANCH, 2.3, PAL['lane'], 0.005)
# stepping / edge stones + lane wear patches (breaks slab read)
for i in range(46):
    t = rng.random()*(len(LANE)-1); k = int(t); f = t-k
    x = LANE[k][0]*(1-f)+LANE[min(k+1, len(LANE)-1)][0]*f + rng.uniform(-1.3, 1.3)
    z = LANE[k][1]*(1-f)+LANE[min(k+1, len(LANE)-1)][1]*f + rng.uniform(-1.3, 1.3)
    patch(x, z, rng.uniform(0.35, 0.8), rng.choice([PAL['cobble'], PAL['dirt'], PAL['lane2']]),
          y=0.01, irr=0.45, seg=7)
# pond SE + stream hint east (ford)
patch(20.5, -13.5, 3.6, PAL['water'], y=-0.02, irr=0.3, seg=11)
patch(16.5, -13.8, 2.2, PAL['water'], y=-0.02, irr=0.35, seg=9)

# ---------- assemble scene tris ----------
def xform(tris, yaw_deg, tx, tz, s):
    y = math.radians(yaw_deg); co, si = math.cos(y), math.sin(y)
    R = np.array([[co, 0, si], [0, 1, 0], [-si, 0, co]])
    return [(pts @ R.T * s + np.array([tx, 0, tz]), R @ n, col) for pts, n, col in tris]

scene = list(ground_tris); GROUND_N = len(ground_tris)
used = {}
for p in placements:
    t = kit_tris(p['asset']); used[p['asset']] = used.get(p['asset'], 0) + 1
    tt = [(pts, n, tuple(0.28*c+0.72*m for c, m in zip(col, (0.34, 0.40, 0.17)))
           if (col[1] > col[0]+0.08 or (col[2] > col[0]+0.15 and col[1] > col[0])) and col[0] < 0.75 else col) for pts, n, col in t]
    scene += xform(tt, p['yaw_deg'], p['pos'][0], p['pos'][2], p['scale'])
for name in used: shutil.copy(KIT_SRC[name], os.path.join(KIT, name + '.glb'))

# ground GLB
def write_glb(path, tris, gen):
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
    prim = dict(attributes=dict(POSITION=add(v, np.float32, 'VEC3'), NORMAL=add(nor, np.float32, 'VEC3'),
                                COLOR_0=add(col, np.float32, 'VEC4')),
                indices=add(idx, np.uint32, 'SCALAR'), material=0)
    blob = b''.join(parts)
    g = dict(asset=dict(version='2.0', generator=gen), scene=0, scenes=[dict(nodes=[0])],
             nodes=[dict(name='village_ground', mesh=0)],
             meshes=[dict(name='village_ground', primitives=[prim])],
             materials=[dict(name='vertex_colour', pbrMetallicRoughness=dict(
                 baseColorFactor=[1, 1, 1, 1], roughnessFactor=0.95, metallicFactor=0), doubleSided=True)],
             accessors=accs, bufferViews=views, buffers=[dict(byteLength=len(blob))])
    js = json.dumps(g).encode(); js += b' '*((4-len(js) % 4) % 4)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, 12+8+len(js)+8+len(blob)))
        f.write(struct.pack('<II', len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack('<II', len(blob), 0x004E4942)); f.write(blob)
write_glb(os.path.join(OUT, 'village_ground.glb'), ground_tris, 'm2_village1 python')

# ---------- render 480x270 day/night + preview ----------
def render(W, H, night=False):
    yaw, pitch = math.radians(27), math.radians(34)
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    def proj(p):
        x, y, z = p; x1 = cy*x+sy*z; z1 = -sy*x+cy*z
        return x1, cp*y-sp*z1, sp*y+cp*z1
    P = [([proj(p) for p in pts], n, col, 0 if i < GROUND_N else 1) for i, (pts, n, col) in enumerate(scene)]
    # frame village core (crop far meadow edge)
    core = [proj((x, y, z)) for x in (-17.5, 17.5) for z in (-10.5, 9.5) for y in (0, 8.5)]
    lo_x, hi_x = min(p[0] for p in core), max(p[0] for p in core)
    lo_y, hi_y = min(p[1] for p in core), max(p[1] for p in core)
    sc = min(W/(hi_x-lo_x), H/(hi_y-lo_y))*0.98
    ox, oy = W/2-(lo_x+hi_x)/2*sc, H/2+(lo_y+hi_y)/2*sc
    img = Image.new('RGB', (W, H), (26, 34, 56) if night else (166, 188, 202))
    dr = ImageDraw.Draw(img, 'RGBA')
    light = np.array([-0.45, 0.8, -0.4]); light /= np.linalg.norm(light)
    for pts, n, col, layer in sorted(P, key=lambda t: (t[3], sum(p[2] for p in t[0]))):
        nn = np.array([cy*n[0]+sy*n[2], cp*n[1]-sp*(-sy*n[0]+cy*n[2]), sp*n[1]+cp*(-sy*n[0]+cy*n[2])])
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
    if night:  # lamp/window glow pools (composite, disclosed)
        for p in placements:
            if p['asset'] == 'briar_lamp_post':
                gx, gy, _ = proj((p['pos'][0], 2.6, p['pos'][2]))
                X, Y, r = ox+gx*sc, oy-gy*sc, max(5, sc*0.85)
                dr.ellipse([X-r, Y-r*0.7, X+r, Y+r*0.7], fill=(255, 190, 110, 34))
                dr.ellipse([X-2, Y-2, X+2, Y+2], fill=(255, 220, 160, 230))
    return img

render(480, 270, False).save(os.path.join(OUT, 'scene_480x270_day.png'))
render(480, 270, True).save(os.path.join(OUT, 'scene_480x270_night.png'))
render(960, 540, False).save(os.path.join(OUT, 'preview_2x.png'))
sheet = Image.new('RGB', (960, 270))
sheet.paste(render(480, 270, False), (0, 0)); sheet.paste(render(480, 270, True), (480, 0))
sheet.save(os.path.join(OUT, 'preview_day_night.png'))

# ---------- placement + manifest ----------
doc = dict(pack='m2village1', candidate=True, scale='metres, +Y up, base y=0, kit front -Z',
           layout='bent lane west->square->east, well square centre, houses clustered facing lane/square, '
                  'tree backdrop/groves, organic ground patches (no grid/checker/slab)',
           lane_centreline_xz=LANE, square_centre_xz=list(SQUARE),
           ground='village_ground.glb (meadow patches, cobble square fan, bent lane ribbon, pond)',
           kit_assets_used=used, placement_count=len(placements), placements=placements)
json.dump(doc, open(os.path.join(OUT, 'placement.json'), 'w'), indent=1)

# verify: kit copies parse, ground parses, zip clean (below)
verify = {}
for name in sorted(used):
    t = read_glb(os.path.join(KIT, name + '.glb')); verify[name] = len(t)
verify['village_ground'] = len(read_glb(os.path.join(OUT, 'village_ground.glb')))

qc = dict(variety=8, style_fit=8, detail=7, palette=8, pack_proof=9, cainos_exact=6)
total = sum(qc.values())
manifest = dict(pack='m2village1', candidate=True,
    method='Python layout reusing m2housekit1/m2envkit1/m2props1 GLBs + generated organic ground GLB; '
           'software ortho proof, NOT Robert-K pipeline/in-engine (NOT RUN)',
    placements=len(placements), kit_assets=used, scene_tris=len(scene), ground_tris=len(ground_tris),
    verify_tris=verify, qc={**qc, 'total': '%d/60=%.1f' % (total, total/60*100)},
    fails=['reused kit geometry carries house/env/props fails (procedural, vertex-colour only)',
           'ground patches flat-shaded fans, no texture/AO/shadows in proof',
           'painter-sorted ortho render, no engine light; night glow composite',
           'placement collision/Y-sort not engine-tested; LOD/COL from kit untested in scene',
           'saturated green/teal kit tris tinted muted-olive in assembled scene only; kit GLB copies unchanged',
           'look Neonyne verdict, independent QC owed; candidate only'])
json.dump(manifest, open(os.path.join(OUT, 'MANIFEST.json'), 'w'), indent=1)
md = ['# m2village1 candidate',
      'QC %d/60 = %.1f maker-QC only (vs 75), style-fit blocker, look Neonyne.' % (total, total/60*100), '',
      '- Bent lane west→square→east, well at square centre, 8 houses clustered facing lane/square',
      '- %d placements, %d kit assets (kit/ copies + placement.json refs), ground village_ground.glb' %
      (len(placements), len(used)),
      '- Organic ground: irregular meadow patches, cobble-fan square, wobbly lane ribbon; no grid/checker/slab',
      '- 480x270 day+night + preview_2x; metres +Y, kit front -Z', '', 'Fails:'] + \
     ['- ' + f for f in manifest['fails']]
open(os.path.join(OUT, 'MANIFEST.md'), 'w').write('\n'.join(md) + '\n')
shutil.copy(os.path.abspath(__file__), os.path.join(OUT, 'm2_village1.py'))
with zipfile.ZipFile(os.path.join(OUT, 'm2village1.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(OUT):
        for f in sorted(files):
            p = os.path.join(root, f)
            if not p.endswith('m2village1.zip'): z.write(p, os.path.relpath(p, OUT))
z = zipfile.ZipFile(os.path.join(OUT, 'm2village1.zip'))
print(json.dumps(dict(qc=manifest['qc'], placements=len(placements), kit_assets=len(used),
                      scene_tris=len(scene), zip_entries=len(z.namelist()),
                      zip_test=z.testzip(), zip_kb=os.path.getsize(os.path.join(OUT, 'm2village1.zip'))//1024),
                 indent=1))
