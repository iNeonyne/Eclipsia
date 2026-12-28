"""
Elyra VRoid parallel lane: SHARDS / HALO / PROPS (candidate).
Canon: 12 white crystal shards as separate meshes (assemble Dual 6+6 / Sword 10+2 /
Scythe 9+3), thin tilted gold halo rigid to head, gold ear units, red gems.
Reference: ~/workspace/user/files/1000536271_2_pbko.png (concept sheet; sheet shards
are violet, canon here overrides to white). Scale matched to existing rigged GLB
(read-only): height ~1.59 m hair top, head bone ~1.38 m, front = glTF +Z
(= Blender -Y). Every prop origin sits at its own centre so the integrator can
parent halo/ears rigidly to the head bone and animate shards independently.
Outputs (this folder only): elyra_props.glb, preview_props.png
Run: BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config \
  ~/workspace/tools/blender/blender -b --python build_elyra_props.py
"""
import bpy, bmesh, math, os
from mathutils import Vector, Euler

OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------- materials ----------
def mat(name, color, metallic=0.0, rough=0.35, emission=None, estr=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Alpha"].default_value = alpha
    if emission:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1)
        bsdf.inputs["Emission Strength"].default_value = estr
    if alpha < 1:
        m.surface_render_method = 'DITHERED'
    return m

M_SHARD = mat("M_ShardWhite", (0.95, 0.96, 0.99), 0.0, 0.14, (0.8, 0.85, 1.0), 0.45)
M_GOLD  = mat("M_HaloGold",   (0.788, 0.643, 0.302), 0.9, 0.3, (0.45, 0.32, 0.1), 0.18)   # #C9A44D
M_GEM   = mat("M_GemRed",     (0.55, 0.02, 0.05), 0.1, 0.12, (0.8, 0.03, 0.06), 0.7)
M_GUIDE = mat("M_PreviewGuide", (0.16, 0.15, 0.2), 0.0, 0.9)

def link(obj, material=None):
    scene.collection.objects.link(obj)
    if material: obj.data.materials.append(material)
    return obj

def finish_mesh(obj):
    for p in obj.data.polygons: p.use_smooth = False
    obj.data.update()
    return obj

# ---------- shard: asymmetric faceted crystal, origin at centre ----------
def make_shard(name, loc, length, width, rot_deg, seed):
    # two irregular hex rings + offset tips => 24 tris, sharp facets
    verts, faces = [], []
    rings = []
    for ring_i, (z, r_scale, twist) in enumerate([(0.20, 0.62, 0.0), (-0.24, 1.0, 0.5)]):
        ring = []
        for i in range(6):
            a = twist + i * math.pi / 3
            wob = 1.0 + 0.28 * math.sin(seed * 3.1 + i * 2.3 + ring_i * 1.7)
            ring.append(len(verts))
            verts.append((math.cos(a) * width * r_scale * wob,
                          math.sin(a) * width * 0.72 * r_scale * wob,  # flattened depth
                          z * length + 0.03 * length * math.sin(seed + i)))
        rings.append(ring)
    top = len(verts); verts.append((0.10 * width, 0, 0.52 * length))
    bot = len(verts); verts.append((-0.14 * width, 0, -0.52 * length))
    for i in range(6):
        j = (i + 1) % 6
        faces.append((top, rings[0][j], rings[0][i]))
        faces.append((rings[0][i], rings[0][j], rings[1][j]))
        faces.append((rings[0][i], rings[1][j], rings[1][i]))
        faces.append((bot, rings[1][i], rings[1][j]))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces); me.validate()
    ob = link(bpy.data.objects.new(name, me), M_SHARD)
    ob.location = loc
    ob.rotation_euler = Euler([math.radians(a) for a in rot_deg], 'XYZ')
    # assembly metadata for the integrator (Dual 6+6 / Sword 10+2 / Scythe 9+3)
    n = int(name.split('_')[1])
    ob["dual_group"] = "L" if n <= 6 else "R"
    ob["sword_role"] = "blade" if n <= 10 else "guard"
    ob["scythe_role"] = "blade" if n <= 9 else "counterweight"
    return finish_mesh(ob)

# orbit pose: (angle_deg around body, radius, height, length, width, tilt_out, roll)
# angle 0 = front (-Y), positive toward character's left (+X). Large low, small high.
ORBIT = [
    (-52, 0.62, 0.86, 0.40, 0.055, 14, -10), ( 48, 0.60, 0.98, 0.36, 0.050, -12,  8),
    (-88, 0.70, 1.22, 0.30, 0.045, 20,   6), ( 92, 0.68, 1.34, 0.28, 0.042, -18, -6),
    (-128, 0.62, 0.66, 0.34, 0.048, 10,  14), (130, 0.64, 0.74, 0.38, 0.052, -10, -14),
    (-168, 0.55, 1.10, 0.26, 0.040, 16,  -8), (172, 0.56, 1.24, 0.24, 0.038, -16,  8),
    (-30, 0.52, 1.46, 0.18, 0.030, 24,  18), ( 26, 0.50, 1.52, 0.16, 0.028, -22, -18),
    (-105, 0.58, 0.44, 0.28, 0.042, 8,   20), (108, 0.57, 0.52, 0.26, 0.040, -8, -20),
]
shards = []
for i, (ang, r, z, ln, w, tilt, roll) in enumerate(ORBIT, 1):
    a = math.radians(ang)
    loc = (math.sin(a) * r, -math.cos(a) * r * 0.72, z)  # elliptical orbit, shallower in depth
    shards.append(make_shard(f"Shard_{i:02d}", loc, ln, w * 0.82, (tilt * 0.4, tilt, roll * 2.6), seed=i * 1.37))

# ---------- halo: incomplete thin gold ring, rectangular section, tick ornaments ----------
def make_halo():
    R, seg, gap = 0.175, 56, math.radians(58)   # broken/incomplete circle per sheet
    hw, ht = 0.013, 0.005                       # radial half-width, half-thickness (thin)
    start = -math.pi / 2 + gap / 2               # gap centred at front (-Y local)
    verts, faces = [], []
    for i in range(seg + 1):
        a = start + (2 * math.pi - gap) * i / seg
        ca, sa = math.cos(a), math.sin(a)
        for dr, dz in [(-hw, -ht), (hw, -ht), (hw, ht), (-hw, ht)]:
            verts.append(((R + dr) * ca, (R + dr) * sa, dz))
    for i in range(seg):
        b, c = i * 4, (i + 1) * 4
        for k in range(4):
            j = (k + 1) % 4
            faces.append((b + k, c + k, c + j, b + j))
    faces.append((3, 2, 1, 0))
    e = seg * 4; faces.append((e, e + 1, e + 2, e + 3))
    me = bpy.data.meshes.new("Halo")
    me.from_pydata(verts, [], faces); me.validate()
    halo = link(bpy.data.objects.new("Halo", me), M_GOLD)
    halo.location = (0, 0.012, 1.665)
    halo.rotation_euler = Euler((math.radians(17), math.radians(-6), math.radians(7)), 'XYZ')
    halo["attach"] = "head (rigid)"
    finish_mesh(halo)
    # engraved tick plates + 3 red gems, joined into the halo mesh (2 materials)
    extras = []
    for k, frac in enumerate([0.08, 0.26, 0.5, 0.74, 0.92]):
        a = start + (2 * math.pi - gap) * frac
        bpy.ops.mesh.primitive_cube_add(size=1)
        t = bpy.context.active_object; t.name = f"_halo_tick{k}"
        t.dimensions = (0.030, 0.010, 0.010)
        t.location = (math.cos(a) * R, math.sin(a) * R, 0.004)
        t.rotation_euler = (0, 0, a)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        t.data.materials.append(M_GOLD); extras.append(t)
    for k, frac in enumerate([0.26, 0.5, 0.74]):
        a = start + (2 * math.pi - gap) * frac
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.009, radius2=0.0, depth=0.016)
        g = bpy.context.active_object; g.name = f"_halo_gem{k}"
        g.location = (math.cos(a) * R, math.sin(a) * R, 0.010)
        g.data.materials.append(M_GEM); extras.append(g)
    bpy.context.view_layer.update()
    for t in extras:  # extras were placed in halo-local coords; bake to world, then join
        t.matrix_world = halo.matrix_world @ t.matrix_world
    bpy.ops.object.select_all(action='DESELECT')
    halo.select_set(True)
    for t in extras: t.select_set(True)
    bpy.context.view_layer.objects.active = halo
    bpy.ops.object.join()
    halo.name = "Halo"
    return finish_mesh(halo)

halo = make_halo()

# ---------- ear units: angular gold shell + wing plate + red gem ----------
def make_ear(side):  # side +1 = character left (+X), -1 = right
    parts = []
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.034, radius2=0.010, depth=0.055)
    cap = bpy.context.active_object; cap.name = "_ear_cap"
    cap.scale = (0.55, 1.0, 1.25); cap.rotation_euler = (0, math.radians(90 * side), 0)
    cap.data.materials.append(M_GOLD); parts.append(cap)
    bpy.ops.mesh.primitive_cube_add(size=1)
    wing = bpy.context.active_object; wing.name = "_ear_wing"
    wing.dimensions = (0.010, 0.055, 0.085)
    wing.location = (0.006 * side, 0.020, 0.028)          # swept up/back plate
    wing.rotation_euler = (math.radians(-24), math.radians(10 * side), math.radians(-14 * side))
    wing.data.materials.append(M_GOLD); parts.append(wing)
    bpy.ops.mesh.primitive_cube_add(size=1)
    fin = bpy.context.active_object; fin.name = "_ear_fin"
    fin.dimensions = (0.008, 0.040, 0.050)
    fin.location = (0.004 * side, -0.016, -0.034)         # lower fin
    fin.rotation_euler = (math.radians(20), 0, math.radians(10 * side))
    fin.data.materials.append(M_GOLD); parts.append(fin)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.013, radius2=0.0, depth=0.020)
    gem = bpy.context.active_object; gem.name = "_ear_gem"
    gem.location = (0.020 * side, -0.004, 0.002)
    gem.rotation_euler = (0, math.radians(90 * side), 0)   # point outward
    gem.data.materials.append(M_GEM); parts.append(gem)
    for p in parts:
        bpy.ops.object.select_all(action='DESELECT'); p.select_set(True)
        bpy.context.view_layer.objects.active = p
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts: p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    ear = parts[0]
    ear.name = "EarUnit_L" if side > 0 else "EarUnit_R"
    ear.location = (0.124 * side, 0.002, 1.468)
    ear.scale = (1.3, 1.3, 1.3)
    ear["attach"] = "head (rigid)"
    return finish_mesh(ear)

ears = [make_ear(1), make_ear(-1)]
props = shards + [halo] + ears

# ---------- preview-only guide body (never exported) ----------
def guide(name, loc, scale):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=1, location=loc)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    o.data.materials.append(M_GUIDE)
    for p in o.data.polygons: p.use_smooth = True
    return o
guide("PreviewGuide_Head", (0, 0, 1.475), (0.105, 0.10, 0.125))
guide("PreviewGuide_Body", (0, 0, 0.92), (0.17, 0.115, 0.48))
guide("PreviewGuide_Hair", (0, 0.018, 1.50), (0.135, 0.13, 0.15))

# ---------- export GLB (props only) ----------
bpy.ops.object.select_all(action='DESELECT')
for o in props: o.select_set(True)
bpy.context.view_layer.objects.active = halo
glb = os.path.join(OUT, "elyra_props.glb")
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True,
                          export_apply=True, export_yup=True, export_extras=True)

# ---------- preview render ----------
scene.render.engine = 'CYCLES'  # EEVEE needs libEGL, absent headless here
scene.cycles.samples = 8
scene.cycles.use_denoising = False
scene.cycles.max_bounces = 3
scene.cycles.transparent_max_bounces = 2
scene.cycles.device = 'CPU'
scene.render.resolution_x, scene.render.resolution_y = 540, 660
scene.render.filepath = os.path.join(OUT, "preview_props.png")
world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.045, 0.07, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.4
def light(name, loc, energy, color=(1, 1, 1)):
    ld = bpy.data.lights.new(name, 'POINT'); ld.energy = energy; ld.color = color
    lo = bpy.data.objects.new(name, ld); lo.location = loc
    scene.collection.objects.link(lo)
light("Key", (1.6, -2.2, 2.4), 120)
light("Fill", (-2.0, -1.2, 1.2), 60, (0.8, 0.85, 1.0))
light("Rim", (0.4, 2.0, 2.2), 90, (1.0, 0.9, 0.75))
cam_d = bpy.data.cameras.new("Cam"); cam_d.lens = 55
cam = bpy.data.objects.new("Cam", cam_d)
cam.location = (1.3, -2.45, 1.32)
cam.rotation_euler = (Vector((0, 0, 1.02)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
scene.collection.objects.link(cam); scene.camera = cam
bpy.ops.render.render(write_still=True)

total = 0
for o in props:
    tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
    total += tris
    print(f"PROP {o.name} tris={tris} loc={tuple(round(v,3) for v in o.location)}")
print(f"TOTAL_TRIS {total}  GLB {glb} {os.path.getsize(glb)} bytes")
