"""Elyra floating shard cluster + halo + ear units - practice prop set.
Separate unskinned objects, each own origin; parent empty OrbitPivot at world
origin so Godot can rotate the whole cluster around Elyra.
Run: blender -b --python make_elyra_prop.py
"""
import bpy, math, os, random
from mathutils import Vector, Euler

OUT = os.path.dirname(os.path.abspath(__file__))
random.seed(27)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------- pixel textures (64px, nearest-neighbour feel) ----------
def make_tex(name, palette, weights=None):
    img = bpy.data.images.new(name, 64, 64, alpha=False)
    px = []
    for y in range(64):
        for x in range(64):
            # blocky 4px cells + occasional sparkle pixel
            r = random.Random((x//4)*131 + (y//4)*17 + hash(name) % 997).random()
            c = random.choices(palette, weights=weights)[0] if r > 0.12 else palette[0]
            if random.random() < 0.012:
                c = palette[-1]
            px.extend([c[0], c[1], c[2], 1.0])
    img.pixels = px
    img.filepath_raw = os.path.join(OUT, "textures", name + ".png")
    img.file_format = 'PNG'
    img.save()
    img.pack()
    return img

tex_crystal = make_tex("crystal_white", [(0.92,0.96,1.0),(0.80,0.88,0.97),(0.68,0.79,0.92),(1,1,1)], [5,3,1.5,1])
tex_gold    = make_tex("gold_trim",     [(0.92,0.68,0.22),(1.0,0.80,0.35),(0.78,0.54,0.14),(1.0,0.92,0.55)], [5,3,1,1])
tex_red     = make_tex("red_gem",       [(0.62,0.03,0.06),(0.85,0.08,0.12),(0.42,0.01,0.03),(1.0,0.35,0.35)], [4,3,1.5,1])

def mat(name, tex=None, color=(1,1,1), metallic=0.0, rough=0.3, emission=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = rough
    if tex:
        t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = tex
        t.interpolation = 'Closest'
        m.node_tree.links.new(t.outputs["Color"], bsdf.inputs["Base Color"])
    if emission:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1)
        bsdf.inputs["Emission Strength"].default_value = estr
    return m

M_CRYSTAL = mat("CrystalWhite", tex_crystal, rough=0.16, emission=(0.75,0.88,1.0), estr=0.8)
M_CRYSTAL_SHADE = mat("CrystalShadeFacet", color=(0.62,0.74,0.90), rough=0.22, emission=(0.45,0.62,0.9), estr=0.35)
M_CORE    = mat("CrystalCoreEmissive", color=(0.9,0.97,1.0), rough=0.4, emission=(0.65,0.85,1.0), estr=2.4)
M_GOLD    = mat("GoldMetallic", tex_gold, metallic=1.0, rough=0.27)
M_RED     = mat("RedGem", tex_red, rough=0.14, emission=(0.9,0.05,0.08), estr=0.85)
M_DARK    = mat("DarkInset", color=(0.05,0.05,0.07), metallic=0.6, rough=0.45)

pivot = bpy.data.objects.new("OrbitPivot", None)
scene.collection.objects.link(pivot)

def finish(obj, material, bevel=0.0):
    if material: obj.data.materials.append(material)
    for p in obj.data.polygons: p.use_smooth = False
    if bevel > 0:
        mod = obj.modifiers.new("FacetBevel", 'BEVEL')
        mod.width = bevel; mod.segments = 1
        mod.limit_method = 'ANGLE'; mod.angle_limit = math.radians(28)
    obj.parent = pivot
    return obj

# ---------- shard: elongated faceted octahedron variant ----------
def shard_mesh(name, length, width, twist=0.35):
    # rings: top tip, upper, widest (offset), lower, bottom tip (longer)
    rings = [(0.50, 0.0), (0.30, 0.55), (0.02, 1.0), (-0.28, 0.52), (-0.62, 0.0)]
    verts, faces = [], []
    ring_idx = []
    for ri, (zf, rf) in enumerate(rings):
        if rf == 0.0:
            ring_idx.append([len(verts)]); verts.append((0, 0, zf*length))
        else:
            idx = []
            for i in range(6):
                a = i*math.pi/3 + ri*twist*0.4
                # squash Y so shard reads blade-like, not a fat gem
                verts.append((math.cos(a)*width*rf, math.sin(a)*width*rf*0.74, zf*length))
                idx.append(len(verts)-1)
            ring_idx.append(idx)
    for r in range(len(rings)-1):
        a, b = ring_idx[r], ring_idx[r+1]
        if len(a) == 1:
            for i in range(6): faces.append((a[0], b[(i+1)%6], b[i]))
        elif len(b) == 1:
            for i in range(6): faces.append((b[0], a[i], a[(i+1)%6]))
        else:
            for i in range(6):
                j = (i+1) % 6
                faces.append((a[i], a[j], b[j], b[i]))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces); me.update()
    uv = me.uv_layers.new(name="UVMap")
    for loop in me.loops:
        v = verts[loop.vertex_index]
        uv.data[loop.index].uv = ((v[0]/max(width,1e-4))*0.5+0.5, v[2]/length+0.62)
    return me

# 9 shards orbiting an invisible Elyra: varied size/angle/height, hero shards bigger
shard_specs = [
    # angle_deg, radius, z, length, width, tilt_deg
    (  25, 0.80,  0.45, 0.72, 0.150, 38),
    (  75, 0.86, -0.02, 0.58, 0.125, 30),
    ( 125, 0.76,  0.60, 0.52, 0.110, 45),
    ( 170, 0.84, -0.34, 0.65, 0.140, 34),
    ( 215, 0.78,  0.24, 0.46, 0.100, 50),
    ( 258, 0.88, -0.55, 0.54, 0.120, 28),
    ( 300, 0.74,  0.72, 0.42, 0.090, 55),
    ( 335, 0.82, -0.68, 0.60, 0.130, 32),
    ( 195, 0.68,  0.80, 0.36, 0.080, 60),
]
for i, (ang, rad, z, ln, wd, tilt) in enumerate(shard_specs, 1):
    a = math.radians(ang)
    pos = (math.cos(a)*rad, math.sin(a)*rad, z)
    o = bpy.data.objects.new(f"Shard_{i:02d}", shard_mesh(f"Shard_{i:02d}", ln, wd))
    scene.collection.objects.link(o); o.location = pos
    # point tip tangentially-ish / outward-down like orbiting blades
    o.rotation_euler = Euler((math.radians(tilt), math.radians(18*math.sin(a*2)), a + math.radians(112)), 'XYZ')
    finish(o, M_CRYSTAL, bevel=0.008)
    o.data.materials.append(M_CRYSTAL_SHADE)
    for pi, poly in enumerate(o.data.polygons):
        poly.material_index = 1 if (poly.normal.x + poly.normal.y) < -0.15 else 0
    # emissive inner core, same transform, scaled down (separate object, no transparency sorting)
    core = bpy.data.objects.new(f"Shard_{i:02d}_Core", shard_mesh(f"Shard_{i:02d}_Core", ln*0.78, wd*0.95))
    scene.collection.objects.link(core); core.location = pos
    from mathutils import Quaternion
    core.rotation_mode = 'QUATERNION'
    core.rotation_quaternion = o.rotation_euler.to_quaternion() @ Quaternion((0,0,1), math.radians(90))
    finish(core, M_CORE)

# ---------- halo: thin gold torus + red gems + finials ----------
bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.018,
    major_segments=48, minor_segments=8, location=(0, 0, 1.22))
halo = bpy.context.object; halo.name = "Halo"
halo.rotation_euler = (math.radians(14), math.radians(-6), 0)
finish(halo, M_GOLD)
for i in range(4):
    a = i*math.pi/2 + math.pi/4
    # small red gem on halo ring (parented to pivot, positioned on tilted ring approx)
    g = bpy.data.objects.new(f"HaloGem_{i+1}", shard_mesh(f"HaloGem_{i+1}", 0.16, 0.045))
    scene.collection.objects.link(g)
    g.location = (math.cos(a)*0.42, math.sin(a)*0.42*math.cos(math.radians(14)),
                  1.22 - math.sin(a)*0.42*math.sin(math.radians(14)))
    g.rotation_euler = (math.radians(14), 0, a*0.2)
    finish(g, M_RED, bevel=0.003)

# ---------- round gold ear units ----------
for side, sx in (("L", -1), ("R", 1)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.155, depth=0.085,
        location=(sx*0.50, 0, 0.78), rotation=(0, math.radians(90), 0))
    ear = bpy.context.object; ear.name = f"EarUnit_{side}"
    finish(ear, M_GOLD, bevel=0.012)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.095, minor_radius=0.016,
        major_segments=28, minor_segments=8,
        location=(sx*0.545, 0, 0.78), rotation=(0, math.radians(90), 0))
    ring = bpy.context.object; ring.name = f"EarUnit_{side}_Ring"
    finish(ring, M_GOLD)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.082, depth=0.02,
        location=(sx*0.542, 0, 0.78), rotation=(0, math.radians(90), 0))
    inset = bpy.context.object; inset.name = f"EarUnit_{side}_Inset"
    finish(inset, M_DARK)
    gem = bpy.data.objects.new(f"EarUnit_{side}_Gem", shard_mesh(f"EarUnit_{side}_Gem", 0.13, 0.045))
    scene.collection.objects.link(gem)
    gem.location = (sx*0.565, 0, 0.78)
    gem.rotation_euler = (0, math.radians(90*sx), 0)
    finish(gem, M_RED, bevel=0.004)

# ---------- lights / cameras / render ----------
def light(name, typ, loc, energy, rot=(0,0,0)):
    d = bpy.data.lights.new(name, typ); d.energy = energy
    o = bpy.data.objects.new(name, d); scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; return o
light("Sun", 'SUN', (3, -2, 5), 3.2, (math.radians(52), 0, math.radians(35)))
light("Fill", 'AREA', (-3, -3, 2), 260, (math.radians(70), 0, math.radians(-40)))
light("Rim", 'AREA', (0, 3.5, 2.5), 320, (math.radians(110), 0, math.radians(180)))

cam_data = bpy.data.cameras.new("Cam"); cam_data.type = 'ORTHO'; cam_data.ortho_scale = 2.75
cam = bpy.data.objects.new("Cam", cam_data); scene.collection.objects.link(cam)
scene.camera = cam
scene.render.engine = 'CYCLES'  # EEVEE needs libEGL, absent headless here
scene.cycles.samples = 24
scene.cycles.use_denoising = True
scene.cycles.device = 'CPU'
scene.render.resolution_x = scene.render.resolution_y = 760
scene.render.film_transparent = False
world = bpy.data.worlds.new("World"); scene.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]; bg.inputs[1].default_value = 0.55

def look_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()

views = {"iso": (4.2, -4.2, 3.1), "front": (0, -6, 0.35)}
for vname, loc in views.items():
    cam.location = loc; look_at(cam, (0, 0, 0.25))
    for bgname, col in (("dark", (0.035, 0.04, 0.06, 1)), ("light", (0.82, 0.83, 0.85, 1))):
        bg.inputs[0].default_value = col
        scene.render.filepath = os.path.join(OUT, f"preview_{vname}_{bgname}.png")
        bpy.ops.render.render(write_still=True)

# restore dark bg for saved file, drop camera/lights from export selection handling below
bg.inputs[0].default_value = (0.035, 0.04, 0.06, 1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_shards_halo.blend"))

# export only prop objects (no cam/lights)
bpy.ops.object.select_all(action='DESELECT')
for o in scene.objects:
    if o.type == 'MESH' or o.name == "OrbitPivot":
        o.select_set(True)
bpy.context.view_layer.objects.active = pivot
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "elyra_shards_halo.glb"),
    export_format='GLB', use_selection=True, export_apply=True, export_yup=True)

tris = 0
dg = bpy.context.evaluated_depsgraph_get()
for o in scene.objects:
    if o.type == 'MESH':
        me = o.evaluated_get(dg).to_mesh()
        me.calc_loop_triangles(); tris += len(me.loop_triangles)
print(f"PROP_DONE objects={len([o for o in scene.objects if o.type=='MESH'])} tris={tris}")
