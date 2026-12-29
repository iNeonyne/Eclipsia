"""Elyra head only, sculpted from CC0 anime head base mesh (Mint).
Reference: ~/workspace/user/files/1000536375_7_lp0r.jpg
Run: blender -b --python build_head_basemesh.py -- v1
Front of face = -Y. Ortho renders front/right/left/back + 3/4.
"""
import bpy, math, os, sys
from mathutils import Vector

VERSION = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "v1"
ROOT = os.path.expanduser("~/workspace/Eclipsia/art/elyra-3d-replica")
GLB = os.path.join(ROOT, "base-mesh/anime-head-base-mesh.glb")
OUT = os.path.join(ROOT, "renders-basemesh", VERSION)
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------- materials ----------
def mat(name, rgb, rough=0.55, metallic=0.0, emission=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metallic
    if emission:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1)
        bsdf.inputs["Emission Strength"].default_value = estr
    return m

SKIN   = mat("skin",   (0.98, 0.68, 0.50), 0.6)
HAIR   = mat("hair",   (0.84, 0.85, 0.89), 0.45, 0, (0.55,0.56,0.60), 0.18)
HAIR_D = mat("hair_d", (0.55, 0.57, 0.64), 0.55)
HAIR_M = mat("hair_m", (0.74, 0.75, 0.80), 0.5, 0, (0.45,0.46,0.50), 0.15)
GOLD   = mat("gold",   (0.95, 0.72, 0.28), 0.3, 0.85, (1.0, 0.75, 0.3), 0.55)
PURPLE = mat("scarf",  (0.13, 0.045, 0.26), 0.75)
PURPLE_D = mat("scarf_d", (0.085, 0.03, 0.18), 0.8)
RED    = mat("iris",   (0.45, 0.03, 0.05), 0.25, 0, (0.35, 0.01, 0.02), 0.2)
BLACK  = mat("lash",   (0.05, 0.04, 0.05), 0.5)
WHITE  = mat("eyewhite", (0.98, 0.97, 0.96), 0.3)
MOUTH  = mat("mouth",  (0.55, 0.25, 0.28), 0.6)
BROW   = mat("brow",   (0.45, 0.40, 0.42), 0.6)
BLUSH  = mat("blush",  (0.88, 0.55, 0.47), 0.7)

def smooth(obj):
    for p in obj.data.polygons: p.use_smooth = True

def assign(obj, material):
    obj.data.materials.clear(); obj.data.materials.append(material)

# ---------- base mesh import + sculpt deform ----------
bpy.ops.import_scene.gltf(filepath=GLB)
head = [o for o in scene.objects if o.type == 'MESH'][0]
head.name = "ElyraHead_base_CC0"
# bake transform
bpy.context.view_layer.objects.active = head
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# delete bust below neck (keep neck stump, scarf covers it)
import bmesh
bm = bmesh.new(); bm.from_mesh(head.data)
kill = [v for v in bm.verts if v.co.z < -0.74]
bmesh.ops.delete(bm, geom=kill, context='VERTS')
bm.to_mesh(head.data); bm.free()

def sstep(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)

for v in head.data.vertices:
    x, y, z = v.co
    # vertical compression of cranium/face (base is long: chin -0.55, crown 0.95)
    if z > -0.60:
        z = -0.60 + (z + 0.60) * 0.80
    # jaw taper: narrow toward chin, keep cheeks
    jaw = 1.0 - 0.34 * (1.0 - sstep(-0.58, 0.05, z)) * sstep(-0.85, -0.55, z)
    x *= jaw
    # slight cheek widen
    x *= 1.0 + 0.05 * math.exp(-((z - 0.02) ** 2) / 0.02)
    # flatten face front plane (anime), keep nose zone centre
    if y < -0.30 and abs(x) > 0.10:
        y = -0.30 + (y + 0.30) * 0.82
    # chin point: pull lowest centre verts down/forward a touch
    if z < -0.42 and abs(x) < 0.16 and y < -0.15:
        z -= 0.045 * (1 - abs(x) / 0.16)
        y -= 0.02
    # cranium slightly narrower than cheeks at top sides
    if z > 0.35:
        x *= 1.0 - 0.07 * sstep(0.35, 0.75, z)
    # flatten nose/lips protrusion (anime profile)
    if abs(x) < 0.15 and -0.38 < z < 0.06 and y < -0.44:
        y = -0.44 + (y + 0.44) * 0.45
    v.co = (x, y, z)
head.data.update()
assign(head, SKIN); smooth(head)
# gentle subdivision for smooth sculpt surface
mod = head.modifiers.new("subd", 'SUBSURF'); mod.levels = 1; mod.render_levels = 1

# face landmarks after deform (approx, verified by renders)
EYE_Z, EYE_X, EYE_Y = 0.035, 0.215, -0.46
MOUTH_Z = -0.34

# ---------- helper primitives ----------
def ellipsoid(name, loc, scale, material, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale; o.rotation_euler = rot
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    assign(o, material); smooth(o); return o

def cone(name, loc, r1, depth, scale_y, material, rot=(0, 0, 0), scale_x=1.0):
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=r1, radius2=0.0, depth=depth, location=loc)
    o = bpy.context.object; o.name = name; o.scale = (scale_x, scale_y, 1); o.rotation_euler = rot
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    assign(o, material); smooth(o); return o

def tube(name, points, radius, material):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = radius; cu.bevel_resolution = 3
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(points) - 1)
    for bp, p in zip(sp.bezier_points, points):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(name, cu); scene.collection.objects.link(o)
    cu.materials.append(material); return o

def arc_points(cx, cy, cz, rx, rz, a0, a1, n=9, ycurve=0.0):
    pts = []
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        pts.append((cx + rx * math.cos(a), cy + ycurve * math.sin(a), cz + rz * math.sin(a)))
    return pts

# ---------- eyes / brows / mouth ----------
for side in (-1, 1):
    ex = side * EYE_X
    # eye white (flattened, slightly angled to face curvature)
    ellipsoid(f"eyewhite_{side}", (ex, EYE_Y + 0.035, EYE_Z), (0.068, 0.026, 0.070), WHITE,
              rot=(0, side * 0.18, 0))
    # iris + pupil + highlight
    ellipsoid(f"iris_{side}", (ex, EYE_Y - 0.012, EYE_Z - 0.005), (0.054, 0.024, 0.062), RED,
              rot=(0, side * 0.18, 0))
    ellipsoid(f"pupil_{side}", (ex, EYE_Y - 0.038, EYE_Z - 0.005), (0.024, 0.014, 0.040), BLACK)
    ellipsoid(f"hl_{side}", (ex - side * 0.022, EYE_Y - 0.052, EYE_Z + 0.035), (0.016, 0.010, 0.022), WHITE)
    # upper lash: thick arc over eye, wing at outer corner
    pts = arc_points(ex, EYE_Y - 0.030, EYE_Z + 0.010, 0.115, 0.135,
                     math.radians(195 if side < 0 else -15), math.radians(345 if side < 0 else 165))
    # arc_points param: rebuild manually for correct top arc
    pts = []
    for i in range(11):
        t = i / 10
        ang = math.pi * (1 - t)          # pi..0 over the top
        pts.append((ex + side * 0.118 * math.cos(ang) * -1 if False else ex - 0.098 * math.cos(ang),
                    EYE_Y - 0.035 - 0.02 * math.sin(ang),
                    EYE_Z + 0.002 + 0.086 * math.sin(ang) - 0.035 * (2 * t - 1) ** 2))
    tube(f"lash_{side}", pts, 0.017, BLACK)
    # brow
    pts = [(ex - 0.11, EYE_Y - 0.01, EYE_Z + 0.205),
           (ex - 0.03, EYE_Y - 0.035, EYE_Z + 0.235),
           (ex + side * 0.10, EYE_Y + 0.01, EYE_Z + 0.20)]
    tube(f"brow_{side}", pts, 0.011, BROW)

# mouth: small flat arc
pts = [(-0.045, -0.475, MOUTH_Z + 0.012), (0, -0.50, MOUTH_Z - 0.008), (0.045, -0.475, MOUTH_Z + 0.012)]
tube("mouth", pts, 0.009, MOUTH)

# ---------- hair: cap shell ----------
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, location=(0, 0.055, 0.06))
cap = bpy.context.object; cap.name = "hair_cap"
cap.scale = (0.65, 0.67, 0.65)
bpy.ops.object.transform_apply(scale=True)
# open the face: delete verts front-low (fringe line), keep fringe band
bm = bmesh.new(); bm.from_mesh(cap.data)
kill = []
for v in bm.verts:
    x, y, z = v.co
    # face opening: front sector below fringe curve (centre part higher)
    fringe_z = 0.16 + 0.17 * math.exp(-(x ** 2) / 0.02) - 0.10 * max(0, abs(x) - 0.35)
    if y < -0.30 and z < fringe_z:
        kill.append(v)
    # bob hem: cut below z=-0.52 at back/sides (jagged tips added as clumps)
    if z < -0.55 and y > -0.30:
        kill.append(v)
bmesh.ops.delete(bm, geom=list(set(kill)), context='VERTS')
bm.to_mesh(cap.data); bm.free()
assign(cap, HAIR_M); smooth(cap)
sol = cap.modifiers.new("solid", 'SOLIDIFY'); sol.thickness = 0.035; sol.offset = 1.0
sub = cap.modifiers.new("subd", 'SUBSURF'); sub.levels = 1; sub.render_levels = 1

# ---------- hair strand clumps ----------
# perimeter clumps (sides + back), two layers; angle 0 = back (+Y), front (-Y) excluded
import random
random.seed(7)
def clump(name, ang_deg, top_z, length, width, material, tilt=0.12, radius=0.66):
    a = math.radians(ang_deg)
    # direction out from head centre (x right, y back)
    dx, dy = math.sin(a), math.cos(a)
    cx, cy = dx * radius, 0.05 + dy * radius * 1.02
    cz = top_z - length / 2
    # cone points +Z by default with tip at top? radius2=0 at +depth/2; flip so tip down
    o = cone(name, (cx, cy, cz), width, length, 0.42, material,
             rot=(math.pi + dy * tilt, -dx * tilt, -a))
    return o

n = 0
for ang in range(-126, 127, 12):   # around back/sides, gap at front
    L = 0.62 + 0.10 * math.cos(math.radians(ang)) + random.uniform(-0.02, 0.02)
    clump(f"strand_{n}", ang, 0.36, L, 0.12, HAIR if n % 3 else HAIR_M); n += 1
for ang in range(-120, 121, 16):   # outer layer shorter, offset
    L = 0.50 + 0.07 * math.cos(math.radians(ang))
    clump(f"strand_out_{n}", ang + 6, 0.44, L, 0.105, HAIR, radius=0.685); n += 1

# side locks in front of ears (long, pointed, framing face)
for side in (-1, 1):
    cone(f"sidelock_{side}", (side * 0.53, -0.30, -0.02), 0.092, 0.92, 0.45, HAIR,
         rot=(math.pi - 0.10, side * 0.10, side * 0.06), scale_x=0.55)
    cone(f"sidelock2_{side}", (side * 0.49, -0.38, 0.06), 0.070, 0.70, 0.42, HAIR_M,
         rot=(math.pi - 0.14, side * 0.08, side * 0.10), scale_x=0.55)

# fringe: centre-part swept panels + centre spike (reference: forehead triangle exposed)
cone("fringe_centre", (0, -0.53, 0.34), 0.055, 0.26, 0.35, HAIR, rot=(math.pi - 0.35, 0, 0))

# ---------- halo ----------
bpy.ops.mesh.primitive_torus_add(major_radius=0.47, minor_radius=0.020,
                                 major_segments=64, minor_segments=12,
                                 location=(0, 0.02, 0.98), rotation=(math.radians(13), 0, 0))
halo = bpy.context.object; halo.name = "halo"; assign(halo, GOLD); smooth(halo)

# ---------- scarf cowl (framing only) ----------
for i, (z, r, tube_r, m) in enumerate([(-0.60, 0.35, 0.125, PURPLE), (-0.74, 0.40, 0.135, PURPLE_D)]):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=tube_r,
                                     major_segments=48, minor_segments=16,
                                     location=(0, -0.02, z), rotation=(math.radians(4), 0, math.radians(i * 14)))
    o = bpy.context.object; o.name = f"scarf_{i}"; o.scale = (1.12, 0.92, 0.72)
    bpy.ops.object.transform_apply(scale=True)
    assign(o, m); smooth(o)
# front drape fold

# ---------- scene / render ----------
world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.055, 0.065, 0.075, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.55

def area(name, loc, energy, size, color=(1, 1, 1)):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = energy; ld.shape = 'DISK'; ld.size = size
    ld.color = color
    o = bpy.data.objects.new(name, ld); o.location = loc
    o.rotation_euler = (Vector((0, 0, 0.1)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    scene.collection.objects.link(o); return o

area("key", (-2.2, -3.2, 2.4), 260, 2.2)
area("fill", (2.6, -2.4, 0.4), 90, 2.6, (0.9, 0.94, 1.0))
area("rim", (0.6, 3.0, 2.2), 240, 1.8, (1.0, 0.92, 0.8))
area("back_fill", (-1.5, 3.2, 0.2), 110, 2.4)

scene.render.engine = 'CYCLES'
scene.cycles.samples = 32
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.05
scene.cycles.max_bounces = 3
scene.cycles.diffuse_bounces = 1
scene.cycles.glossy_bounces = 1; scene.cycles.use_denoising = True
scene.cycles.device = 'CPU'
scene.render.resolution_x = 460; scene.render.resolution_y = 560
scene.view_settings.view_transform = 'AgX'

cam_data = bpy.data.cameras.new("cam"); cam_data.type = 'ORTHO'; cam_data.ortho_scale = 2.20
cam = bpy.data.objects.new("cam", cam_data); scene.collection.objects.link(cam); scene.camera = cam

VIEWS = {
    "front": ((0, -6, 0.12), (math.pi / 2, 0, 0)),
    "right": ((6, 0, 0.12), (math.pi / 2, 0, math.pi / 2)),
    "left":  ((-6, 0, 0.12), (math.pi / 2, 0, -math.pi / 2)),
    "back":  ((0, 6, 0.12), (math.pi / 2, 0, math.pi)),
    "threequarter": ((-3.4, -4.6, 0.9), None),
}
for name, (loc, rot) in VIEWS.items():
    cam.location = loc
    if rot: cam.rotation_euler = rot
    else:
        cam.rotation_euler = (Vector((0, 0, 0.05)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam_data.ortho_scale = 2.5
    scene.render.filepath = os.path.join(OUT, f"head_{name}.png")
    bpy.ops.render.render(write_still=True)
    cam_data.ortho_scale = 2.20
    print("RENDERED", name)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, f"elyra_head_basemesh_{VERSION}.blend"))
print("DONE", VERSION, "objects", len(scene.objects))
