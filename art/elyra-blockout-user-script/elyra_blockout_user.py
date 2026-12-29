import bpy
import math
from mathutils import Vector

# ============================================================
#  ELYRA - blockout base mesh generator (Blender 3.x / 4.x)
#  Run from the Scripting tab. Builds a stylized character
#  blockout (~1.6 m, origin at feet) organized into named
#  collections, ready to refine and export to glTF for Godot.
# ============================================================

# ---------------- cleanup ----------------
if bpy.context.object and bpy.context.object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
for block in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras):
    for item in list(block):
        if item.users == 0:
            block.remove(item)

# ---------------- materials (from the palette in the sheet) ----------------
def make_mat(name, color, metallic=0.0, roughness=0.6, emission=None, strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission is not None:
        try:
            bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)   # Blender 4.x
        except KeyError:
            bsdf.inputs["Emission"].default_value = (*emission, 1.0)         # Blender 3.x
        bsdf.inputs["Emission Strength"].default_value = strength
    return m

M = {
    "skin":    make_mat("Elyra_Skin",         (0.87, 0.71, 0.60), roughness=0.55),
    "hair":    make_mat("Elyra_Hair_Silver",  (0.80, 0.80, 0.86), roughness=0.40),
    "black":   make_mat("Elyra_Cloth_Black",  (0.045, 0.040, 0.055), roughness=0.70),
    "purple":  make_mat("Elyra_Cloth_Purple", (0.32, 0.12, 0.68), roughness=0.50),
    "gold":    make_mat("Elyra_Gold",         (0.85, 0.64, 0.20), metallic=1.0, roughness=0.30),
    "halo":    make_mat("Elyra_Halo_Gold",    (0.95, 0.75, 0.30), metallic=1.0, roughness=0.30,
                        emission=(1.0, 0.75, 0.35), strength=2.0),
    "leather": make_mat("Elyra_Boot_Leather", (0.075, 0.055, 0.085), roughness=0.45),
}

# ---------------- collections ----------------
def new_coll(name, parent):
    c = bpy.data.collections.new(name)
    parent.children.link(c)
    return c

root = new_coll("Elyra", bpy.context.scene.collection)
C = {k: new_coll("Elyra_" + k, root)
     for k in ("Body", "Hair", "Halo", "Scarf", "Dress", "Boots", "Gold")}

# ---------------- primitive helpers ----------------
def tube(p1, p2, r, mat):
    """Cylinder between two points (limbs, hair strands)."""
    p1, p2 = Vector(p1), Vector(p2)
    d = p2 - p1
    bpy.ops.mesh.primitive_cylinder_add(
        radius=r, depth=d.length, location=(p1 + p2) / 2,
        rotation=d.to_track_quat('Z', 'Y').to_euler())
    o = bpy.context.active_object
    o.data.materials.append(mat)
    return o

def ball(loc, scale, mat, r=1.0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=16)
    o = bpy.context.active_object
    o.scale = scale
    o.data.materials.append(mat)
    return o

def box(loc, scale, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.scale = scale
    o.data.materials.append(mat)
    return o

def torus(loc, major, minor, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(location=loc, rotation=rot,
                                     major_radius=major, minor_radius=minor)
    o = bpy.context.active_object
    o.data.materials.append(mat)
    return o

def finish(parts, name, coll):
    """Join parts into one named object, move it to a collection."""
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts:
        for poly in p.data.polygons:
            poly.use_smooth = True
        p.select_set(True)
    if len(parts) > 1:
        bpy.context.view_layer.objects.active = parts[0]
        bpy.ops.object.join()
    obj = bpy.context.view_layer.objects.active if len(parts) > 1 else parts[0]
    obj.name = "Elyra_" + name
    for c in obj.users_collection:
        c.objects.unlink(obj)
    coll.objects.link(obj)
    bpy.ops.object.select_all(action='DESELECT')
    return obj

# ============================================================
#  BODY (skin blockout, ~7.3 heads tall)
# ============================================================
parts = [
    ball((0, 0, 1.47), (0.105, 0.115, 0.120), M["skin"]),   # head
    ball((0, 0, 1.35), (0.035, 0.035, 0.045), M["skin"]),   # neck
    ball((0, 0, 1.20), (0.145, 0.095, 0.130), M["skin"]),   # chest
    ball((0, 0, 1.02), (0.100, 0.075, 0.100), M["skin"]),   # waist
    ball((0, 0, 0.90), (0.130, 0.090, 0.100), M["skin"]),   # hips
]
for s in (-1, 1):
    parts += [
        ball((0.160 * s, 0.000, 1.270), (0.050, 0.050, 0.050), M["skin"]),        # shoulder
        tube((0.155 * s, 0.000, 1.260), (0.175 * s, 0.010, 1.020), 0.042, M["skin"]),  # upper arm
        ball((0.175 * s, 0.010, 1.020), (0.040, 0.040, 0.040), M["skin"]),        # elbow
        tube((0.175 * s, 0.010, 1.020), (0.185 * s, 0.045, 0.790), 0.034, M["skin"]),  # forearm
        ball((0.185 * s, 0.055, 0.735), (0.032, 0.048, 0.058), M["skin"]),        # hand
        tube((0.075 * s, 0.000, 0.900), (0.078 * s, 0.010, 0.630), 0.055, M["skin"]),  # thigh (skin above boots)
    ]
finish(parts, "Body", C["Body"])

# ============================================================
#  HAIR (silver bob: cap, bangs, side and back strands)
# ============================================================
parts = [
    ball((0, -0.015, 1.495), (0.120, 0.125, 0.125), M["hair"]),   # skull cap
    box((0, 0.102, 1.440), (0.050, 0.035, 0.085), M["hair"],
        rot=(math.radians(-10), 0, 0)),                            # center bang
]
for s in (-1, 1):
    parts += [
        box((0.060 * s, 0.098, 1.435), (0.048, 0.035, 0.080), M["hair"],
            rot=(math.radians(-12), 0, math.radians(6 * s))),      # bangs
        tube((0.115 * s, 0.045, 1.420), (0.130 * s, 0.030, 1.120), 0.030, M["hair"]),  # side strands
        ball((0.130 * s, 0.030, 1.120), (0.030, 0.030, 0.045), M["hair"]),
        tube((0.060 * s, -0.105, 1.400), (0.075 * s, -0.075, 1.050), 0.028, M["hair"]),  # back strands
        ball((0.075 * s, -0.075, 1.050), (0.028, 0.028, 0.040), M["hair"]),
    ]
finish(parts, "Hair", C["Hair"])

# ============================================================
#  HALO (gold, emissive)
# ============================================================
parts = [
    torus((0, 0, 1.700), 0.115, 0.012, M["halo"]),
    box((0.135, 0, 1.665), (0.025, 0.025, 0.025), M["halo"], rot=(0, 0, math.radians(45))),
    box((-0.135, 0, 1.665), (0.025, 0.025, 0.025), M["halo"], rot=(0, 0, math.radians(45))),
]
finish(parts, "Halo", C["Halo"])

# ============================================================
#  SCARF (purple wrap + trailing tails)
# ============================================================
parts = [
    torus((0, 0, 1.335), 0.075, 0.038, M["purple"]),
    box((0.055, 0.095, 1.160), (0.050, 0.014, 0.260), M["purple"],
        rot=(math.radians(6), math.radians(-14), 0)),
    box((-0.075, -0.085, 1.140), (0.050, 0.014, 0.280), M["purple"],
        rot=(math.radians(-8), math.radians(12), 0)),
    box((0.000, -0.110, 1.200), (0.045, 0.014, 0.180), M["purple"],
        rot=(math.radians(-6), math.radians(4), 0)),
]
finish(parts, "Scarf", C["Scarf"])

# ============================================================
#  DRESS (black bodice + asymmetric skirt with purple lining)
# ============================================================
bpy.ops.mesh.primitive_cone_add(radius1=0.170, radius2=0.115, depth=0.560,
                                location=(0, 0, 0.730))
skirt = bpy.context.active_object
skirt.data.materials.append(M["black"])
parts = [
    skirt,
    box((0, 0.100, 1.140), (0.160, 0.030, 0.300), M["black"]),   # bodice front
    box((0, -0.020, 1.150), (0.200, 0.160, 0.320), M["black"]),  # bodice core
    box((0, -0.170, 0.620), (0.150, 0.020, 0.300), M["black"],
        rot=(math.radians(-8), 0, 0)),                            # long back panel
    box((0.075, 0.140, 0.600), (0.090, 0.020, 0.260), M["black"],
        rot=(0, math.radians(-14), 0)),                           # front slit panel
    box((0.045, 0.125, 0.580), (0.060, 0.012, 0.220), M["purple"],
        rot=(0, math.radians(-14), 0)),                           # purple lining at slit
]
finish(parts, "Dress", C["Dress"])

# ============================================================
#  GOLD TRIM (belt, chest clasp, skirt hem)
# ============================================================
parts = [
    torus((0, 0, 1.000), 0.115, 0.014, M["gold"]),               # belt
    box((0, 0.100, 1.220), (0.028, 0.018, 0.050), M["gold"],
        rot=(0, 0, math.radians(45))),                            # chest clasp
    torus((0, 0, 0.465), 0.165, 0.010, M["gold"]),               # skirt hem
]
finish(parts, "Gold_Trim", C["Gold"])

# ============================================================
#  BOOTS (armored thigh-highs with gold plates)
# ============================================================
parts = []
for s in (-1, 1):
    parts += [
        tube((0.078 * s, 0.010, 0.640), (0.078 * s, 0.015, 0.440), 0.062, M["leather"]),  # shaft
        ball((0.079 * s, 0.020, 0.450), (0.058, 0.062, 0.055), M["leather"]),            # knee
        tube((0.078 * s, 0.020, 0.440), (0.076 * s, 0.030, 0.130), 0.048, M["leather"]),  # shin
        ball((0.076 * s, 0.045, 0.060), (0.052, 0.100, 0.050), M["leather"]),            # foot
        tube((0.076 * s, -0.045, 0.050), (0.076 * s, -0.045, 0.000), 0.016, M["leather"]),  # heel
        torus((0.078 * s, 0.012, 0.625), 0.066, 0.011, M["gold"]),   # top trim
        box((0.078 * s, 0.075, 0.450), (0.045, 0.030, 0.070), M["gold"]),  # knee plate
        torus((0.077 * s, 0.026, 0.135), 0.052, 0.009, M["gold"]),   # ankle trim
    ]
finish(parts, "Boots", C["Boots"])

# ============================================================
#  PREVIEW CAMERA + LIGHTS (not needed for Godot export)
# ============================================================
bpy.ops.object.camera_add(location=(1.9, -2.4, 1.35))
cam = bpy.context.active_object
cam.name = "Elyra_Camera"
look = Vector((0, 0, 1.0)) - cam.location
cam.rotation_euler = look.to_track_quat('-Z', 'Y').to_euler()

bpy.ops.object.light_add(type='SUN', location=(2, -2, 3),
                         rotation=(math.radians(50), 0, math.radians(-30)))
bpy.context.active_object.name = "Elyra_Key_Light"
bpy.context.active_object.data.energy = 3.0

bpy.ops.object.light_add(type='AREA', location=(-1.5, -1.2, 1.8))
fill = bpy.context.active_object
fill.name = "Elyra_Fill_Light"
fill.data.energy = 150.0
fill.data.size = 1.5
look = Vector((0, 0, 1.1)) - fill.location
fill.rotation_euler = look.to_track_quat('-Z', 'Y').to_euler()

print("Elyra blockout created: %d objects in the 'Elyra' collection" %
      len([o for c in C.values() for o in c.objects]))
