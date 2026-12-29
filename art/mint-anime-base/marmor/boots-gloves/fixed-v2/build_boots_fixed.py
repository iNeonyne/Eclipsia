import bpy, os, math, json
from mathutils import Vector

ROOT = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT = os.path.join(ROOT, "boots-gloves/fixed-v2")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    pass

# ---------- materials: grey + wire only ----------
def grey_mat(name, rgb, wire=0.0009):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.82
    wf = m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value = wire
    mix = m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (*rgb, 1); mix.inputs[2].default_value = (0.04,0.04,0.05,1)
    m.node_tree.links.new(wf.outputs["Fac"], mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"], bsdf.inputs["Base Color"])
    return m

MAT_BASE  = grey_mat("grey_base",  (0.50,0.50,0.52))
MAT_BOOT  = grey_mat("grey_boot",  (0.16,0.16,0.18))
MAT_ARMOR = grey_mat("grey_armor", (0.19,0.19,0.22))
MAT_TRIM  = grey_mat("grey_trim",  (0.62,0.62,0.65), wire=0.0005)
MAT_SOLE  = grey_mat("grey_sole",  (0.10,0.10,0.11))

# ---------- base reference ----------
before = set(bpy.context.scene.objects)
bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, "elyra_base_stomachfix.glb"))
base_objs = [o for o in bpy.context.scene.objects if o not in before and o.type=='MESH']
for o in base_objs:
    o.name = "base_ref"
    o.data.materials.clear(); o.data.materials.append(MAT_BASE)

boot_objs = []

def make_mesh(name, verts, faces, mat, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces); me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    boot_objs.append(ob)
    return ob

def loft(name, rings, mat, cap_start=True, cap_end=True):
    """rings: list of list of (x,y,z), equal length, closed around."""
    verts = [tuple(p) for ring in rings for p in ring]
    n = len(rings[0]); faces = []
    for i in range(len(rings)-1):
        for j in range(n):
            j2 = (j+1) % n
            faces.append((i*n+j, i*n+j2, (i+1)*n+j2, (i+1)*n+j))
    if cap_start:
        c = tuple(sum(p[k] for p in rings[0])/n for k in range(3))
        ci = len(verts); verts.append(c)
        for j in range(n): faces.append((ci, (j+1)%n, j))
    if cap_end:
        c = tuple(sum(p[k] for p in rings[-1])/n for k in range(3))
        ci = len(verts); verts.append(c); base = (len(rings)-1)*n
        for j in range(n): faces.append((ci, base+j, base+(j+1)%n))
    return make_mesh(name, verts, faces, mat)

def tube(name, points, radius, mat, closed=False):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = radius; cu.use_fill_caps = True; cu.bevel_resolution = 3; cu.resolution_u = 2
    sp = cu.splines.new('POLY'); sp.points.add(len(points)-1)
    for p, co in zip(sp.points, points): p.co = (*co, 1)
    sp.use_cyclic_u = closed
    ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    bpy.ops.object.convert(target='MESH')
    ob = bpy.context.object; ob.name = name
    ob.data.materials.clear(); ob.data.materials.append(mat)
    for p in ob.data.polygons: p.use_smooth = True
    ob.select_set(False)
    boot_objs.append(ob)
    return ob

def plate(name, outline_xz, y_of_z, thickness, mat, cx):
    """Extruded armour plate on the front (-Y) of the leg. outline in (dx,z)."""
    front = [(cx+dx, y_of_z(z)-thickness, z) for dx, z in outline_xz]
    back  = [(cx+dx, y_of_z(z)+0.004,     z) for dx, z in outline_xz]
    verts = front + back; n = len(outline_xz); faces = []
    faces.append(tuple(reversed(range(n))))
    faces.append(tuple(range(n, 2*n)))
    for j in range(n):
        j2 = (j+1) % n
        faces.append((j, j2, n+j2, n+j))
    return make_mesh(name, verts, faces, mat, smooth=False)

# ---------- measured leg profile (base stomachfix, +~4mm shell) ----------
# z, |cx|, cy, rx, ry   front = -Y
PROFILE = [
    (0.095, 0.096, 0.050, 0.033, 0.046),
    (0.130, 0.095, 0.055, 0.033, 0.045),
    (0.170, 0.095, 0.058, 0.035, 0.045),
    (0.230, 0.096, 0.060, 0.040, 0.049),
    (0.310, 0.097, 0.061, 0.049, 0.057),
    (0.380, 0.097, 0.059, 0.054, 0.063),
    (0.440, 0.098, 0.056, 0.053, 0.066),
    (0.500, 0.093, 0.042, 0.052, 0.070),
    (0.560, 0.088, 0.030, 0.056, 0.067),
    (0.640, 0.089, 0.020, 0.063, 0.075),
    (0.720, 0.091, 0.015, 0.075, 0.095),
    (0.805, 0.093, 0.012, 0.084, 0.106),
]
SEG = 28

def shaft_ring(s, z, cxm, cy, rx, ry, top=False):
    ring = []
    for j in range(SEG):
        a = 2*math.pi*j/SEG
        ca, sa = math.cos(a), math.sin(a)   # sa=-1 front, +1 back
        xo = rx * math.copysign(abs(ca)**0.82, ca)
        yo = ry * math.copysign(abs(sa)**0.90, sa)
        if sa < 0: yo *= 0.94                       # flatter front
        if sa > 0 and 0.24 < z < 0.48: yo *= 1.05   # calf bulge
        zz = z
        if top:
            # pointed top edge: high at front-outer diagonal, low back-inner (art)
            f = 0.72*(s*ca) + 0.72*(-sa)            # ~+1 front-outer, -1 back-inner
            zz = z + 0.052*max(0.0, f) - 0.038*max(0.0, -f)
        ring.append((s*cxm + xo, cy + yo, zz))
    return ring

def front_y(z):
    """Boot front surface y at height z (interpolated profile)."""
    P = PROFILE
    if z <= P[0][0]: zz,_,cy,_,ry = P[0]
    elif z >= P[-1][0]: zz,_,cy,_,ry = P[-1]
    else:
        for i in range(len(P)-1):
            if P[i][0] <= z <= P[i+1][0]:
                t = (z-P[i][0])/(P[i+1][0]-P[i][0])
                cy = P[i][2]+t*(P[i+1][2]-P[i][2]); ry = P[i][4]+t*(P[i+1][4]-P[i][4]); break
    return cy - ry*0.94

for s, tag in ((-1, "l"), (1, "r")):
    cx_ankle = s*0.096
    # --- shaft ---
    rings = [shaft_ring(s, z, cxm, cy, rx, ry, top=(i == len(PROFILE)-1))
             for i, (z, cxm, cy, rx, ry) in enumerate(PROFILE)]
    loft(f"boot_{tag}_shaft", rings, MAT_BOOT)

    # --- foot: high-heel shoe loft along Y, pointed toe ---
    # y, centre z, rx, rz
    FOOT = [  # y, |cx|, centre z, rx, rz  (centre shifts out to base foot)
        ( 0.105, 0.098, 0.072, 0.036, 0.052),
        ( 0.070, 0.102, 0.065, 0.040, 0.057),
        ( 0.035, 0.108, 0.057, 0.042, 0.055),
        ( 0.000, 0.114, 0.045, 0.042, 0.047),
        (-0.050, 0.117, 0.032, 0.040, 0.034),
        (-0.100, 0.117, 0.021, 0.034, 0.022),
        (-0.145, 0.112, 0.014, 0.022, 0.014),
        (-0.182, 0.108, 0.010, 0.004, 0.006),
    ]
    frings = []
    for y, cxm, cz, rx, rz in FOOT:
        ring = []
        for j in range(SEG):
            a = 2*math.pi*j/SEG; ca, sa = math.cos(a), math.sin(a)
            xo = rx * math.copysign(abs(ca)**0.85, ca)
            zo = rz * math.copysign(abs(sa)**0.9, sa)
            if sa < 0: zo *= 0.88          # flatter underside
            ring.append((s*cxm + xo, y, cz + zo))
        frings.append(ring)
    loft(f"boot_{tag}_foot", frings, MAT_BOOT)

    # --- sole + arch shank ---
    SOLE = [  # y, |cx|, rx, z_bottom, z_top
        (-0.184, 0.108, 0.005, 0.000, 0.010),
        (-0.145, 0.112, 0.027, 0.000, 0.014),
        (-0.100, 0.117, 0.039, 0.000, 0.016),
        (-0.050, 0.117, 0.044, 0.002, 0.019),
        ( 0.000, 0.114, 0.042, 0.012, 0.028),
        ( 0.040, 0.108, 0.037, 0.032, 0.046),
        ( 0.070, 0.102, 0.031, 0.050, 0.064),
    ]
    srings = []
    for y, cxm, rx, zb, zt in SOLE:
        srings.append([(s*cxm-rx, y, zb), (s*cxm-rx, y, zt),
                       (s*cxm+rx, y, zt), (s*cxm+rx, y, zb)])
    loft(f"boot_{tag}_sole", srings, MAT_SOLE)

    # --- stiletto heel: exposed, tapered, slight back curve, tip z=0 ---
    HEEL = [  # z, cy, rx, ry
        (0.095, 0.092, 0.019, 0.023),
        (0.060, 0.100, 0.014, 0.017),
        (0.030, 0.107, 0.010, 0.013),
        (0.000, 0.112, 0.007, 0.009),
    ]
    hrings = []
    for z, cy, rx, ry in HEEL:
        hrings.append([(s*0.100 + rx*math.cos(2*math.pi*j/16),
                        cy + ry*math.sin(2*math.pi*j/16), z) for j in range(16)])
    loft(f"boot_{tag}_heel", hrings, MAT_BOOT)

    # --- armour plates (art: knee shield, shin plate, thigh plate) ---
    cxk = s*0.095
    plate(f"boot_{tag}_knee_armor",
          [(0,0.565),(0.026,0.530),(0.034,0.475),(0.026,0.430),(0,0.385),
           (-0.026,0.430),(-0.034,0.475),(-0.026,0.530)],
          front_y, 0.008, MAT_ARMOR, cxk)
    plate(f"boot_{tag}_shin_armor",
          [(0,0.375),(0.018,0.340),(0.017,0.240),(0.012,0.160),(0,0.140),
           (-0.012,0.160),(-0.017,0.240),(-0.018,0.340)],
          front_y, 0.006, MAT_ARMOR, s*0.096)

    # --- trim: top rim, knee chevron, ankle criss-cross, outer bead line ---
    top_ring = rings[-1]
    tube(f"boot_{tag}_top_trim", [(x*1.005, y, z+0.002) for x,y,z in top_ring],
         0.0035, MAT_TRIM, closed=True)
    chev = []
    for dx, z in [(-0.044,0.450),(-0.024,0.410),(0,0.370),(0.024,0.410),(0.044,0.450)]:
        chev.append((cxk+dx, front_y(z)-0.011, z))
    tube(f"boot_{tag}_chevron_trim", chev, 0.004, MAT_TRIM)
    # ankle straps: two tilted ellipses crossing front
    for k, tilt in enumerate((0.028, -0.028)):
        pts = []
        for j in range(24):
            a = 2*math.pi*j/24; ca, sa = math.cos(a), math.sin(a)
            pts.append((cx_ankle + 0.034*ca, 0.055 + 0.044*sa, 0.138 + tilt*ca))
        tube(f"boot_{tag}_ankle_strap{k}", pts, 0.0035, MAT_TRIM, closed=True)
    # outer side bead/chain line knee -> ankle
    beads = []
    for i in range(9):
        t = i/8; z = 0.46 - t*0.28
        # outer surface x at z from profile interp
        P = PROFILE
        for ii in range(len(P)-1):
            if P[ii][0] <= z <= P[ii+1][0]:
                tt = (z-P[ii][0])/(P[ii+1][0]-P[ii][0])
                cxm = P[ii][1]+tt*(P[ii+1][1]-P[ii][1]); rx = P[ii][3]+tt*(P[ii+1][3]-P[ii][3])
                cy  = P[ii][2]+tt*(P[ii+1][2]-P[ii][2]); break
        beads.append((s*(cxm+rx+0.002), cy-0.010, z))
    tube(f"boot_{tag}_side_chain", beads, 0.0024, MAT_TRIM)

# ---------- stats ----------
bpy.context.view_layer.update()
def bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    mn = [min(p[i] for p in pts) for i in range(3)]; mx = [max(p[i] for p in pts) for i in range(3)]
    return {"min":[round(v,4) for v in mn], "max":[round(v,4) for v in mx],
            "size":[round(mx[i]-mn[i],4) for i in range(3)]}
tris = sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in boot_objs)
stats = {"parts": len(boot_objs), "tris": tris, "bbox": bbox(boot_objs),
         "objects": {o.name: bbox([o]) for o in boot_objs}}
print("BOOT_STATS", json.dumps(stats))
with open(os.path.join(OUT, "boots_stats.json"), "w") as fh: json.dump(stats, fh, indent=1)

# ---------- export boots only ----------
bpy.ops.object.select_all(action='DESELECT')
for o in boot_objs: o.select_set(True)
bpy.context.view_layer.objects.active = boot_objs[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "elyra_boots_fixed.glb"),
                          export_format='GLB', use_selection=True, export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_boots_fixed.blend"))
print("EXPORTED")

# ---------- renders: grey wire quad (legs) + side close (foot/heel) ----------
center = Vector((0, 0, 0.42))
def area(name, loc, power):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = power; o.data.size = 2.0
    o.rotation_euler = (center - o.location).to_track_quat('-Z','Y').to_euler()
area("key", (1.6,-2.4,1.6), 200); area("fill", (-1.8,-1.8,0.8), 90)
area("rim", (0,2.4,1.8), 180)
w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.30
sc = bpy.context.scene; sc.render.engine = 'CYCLES'
sc.cycles.samples = 4; sc.cycles.use_denoising = False
sc.view_settings.view_transform = 'AgX'
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.type = 'ORTHO'
views = {
 "front": ((0,-6,0.45), 1.05, (0,0,0.45), (448,608)),
 "right": ((6,0,0.45), 1.05, (0,0,0.45), (448,608)),
 "back":  ((0,6,0.45), 1.05, (0,0,0.45), (448,608)),
 "iso":   ((2.6,-2.6,1.6), 1.15, (0,0,0.40), (512,608)),
 "side_close": ((3,0,0.16), 0.42, (0.02,0,0.16), (640,448)),
}
for name, (loc, scale, tgt, res) in views.items():
    cam.location = loc; cam.data.ortho_scale = scale
    cam.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.filepath = os.path.join(OUT, f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED", name)
print("DONE")
