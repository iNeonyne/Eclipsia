"""Offline Blender proof: small high-top-down room from Quaternius Medieval
Village MegaKit (standard/free, CC0) glTF pieces. No Unity involved.

Run: ~/workspace/tools/bin/blender -b --factory-startup -P render_quaternius_room.py
Output: 02_quaternius_small_room_topdown.png (1280x720) next to this script.

Layout (Blender coords, metres; X east, Y north/back, Z up):
  Room interior 6 m (X) x 4 m (Y). Two walls only (back + left) as a
  top-down cutaway; front/right open so the interior reads from camera.
  Floor tiles and wall segments are the kit's native 2 m modules, unscaled.
"""
import bpy
import math
import os
from mathutils import Vector

KIT = os.path.expanduser(
    "~/workspace/Eclipsia/art/third-party-cc0-2026-12-29/quaternius")
GLTF_DIR = os.path.join(KIT, "glTF")
TEX_DIR = os.path.join(KIT, "Textures")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_PNG = os.path.join(OUT_DIR, "02_quaternius_small_room_topdown.png")

# --- clean scene -------------------------------------------------------------
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()

templates = {}


def place(model, loc, rot_z_deg=0.0, scale=1.0):
    """Import model once, then duplicate the object for each placement."""
    if model not in templates:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(GLTF_DIR, model + ".gltf"))
        new = [o for o in bpy.data.objects if o not in before]
        assert len(new) == 1, (model, [o.name for o in new])
        templates[model] = new[0]
        obj = new[0]
    else:
        obj = templates[model].copy()  # shares mesh data + materials
        bpy.context.collection.objects.link(obj)
    obj.name = f"{model}@{loc[0]:.2f},{loc[1]:.2f},{loc[2]:.2f}"
    obj.location = loc
    # glTF importer leaves rotation_mode=QUATERNION; setting rotation_euler
    # alone is then ignored by matrix_world (door stayed shut in proof v1).
    obj.rotation_mode = "XYZ"
    obj.rotation_euler = (0.0, 0.0, math.radians(rot_z_deg))
    obj.scale = (scale, scale, scale)
    return obj


# --- floor: 3 x 2 native 2 m tiles -------------------------------------------
for x in (-2.0, 0.0, 2.0):
    for y in (-1.0, 1.0):
        place("Floor_WoodLight", (x, y, 0.01))

# --- back wall (north, interior face at y=2.0): straight / window / door -----
place("Wall_Plaster_Straight_L", (-2.0, 2.0, 0.0))
place("Wall_Plaster_Window_Wide_Flat", (0.0, 2.0, 0.0))
place("Window_Wide_Flat1", (0.0, 2.0, 0.0))
place("Wall_Plaster_Door_Flat", (2.0, 2.0, 0.0))
place("DoorFrame_Flat_WoodDark", (2.0, 2.0, 0.0))
# Door origin is its hinge edge; offset so the leaf centres in the 1.296 m
# hole, then swing it ajar into the room.
place("Door_1_Flat", (2.0 - 0.513, 2.0, 0.0), rot_z_deg=-35.0)

# --- left wall (west, interior face at x=-3.0): two straight segments --------
place("Wall_Plaster_Straight_L", (-3.0, 1.0, 0.0), rot_z_deg=90.0)
place("Wall_Plaster_Straight_R", (-3.0, -1.0, 0.0), rot_z_deg=90.0)

# --- props (kit has no furniture; crates + vine are what exists) -------------
place("Prop_Crate", (-2.25, -1.25, 0.0), rot_z_deg=14.0)
place("Prop_Crate", (-2.30, -1.20, 1.06), rot_z_deg=-9.0)
place("Prop_Crate", (2.35, -1.30, 0.0), rot_z_deg=32.0)
# Vine origin is near its top; hang it on the back wall's left segment.
place("Prop_Vine1", (-2.0, 1.93, 2.55))

# --- fix texture paths: glTFs reference bare filenames, PNGs live in Textures
fixed, missing = [], []
for img in bpy.data.images:
    base = os.path.basename(img.filepath or img.name)
    candidate = os.path.join(TEX_DIR, base)
    if not os.path.exists(candidate):
        candidate = os.path.join(TEX_DIR, base.replace("_png.png", ".png"))
    if os.path.exists(candidate):
        img.filepath = candidate
        img.reload()
        fixed.append(base)
    else:
        missing.append(base)
print("TEXTURES FIXED:", sorted(set(fixed)))
print("TEXTURES MISSING:", sorted(set(missing)))

# --- neutral ground plane outside the room (not a kit model) -----------------
bpy.ops.mesh.primitive_plane_add(size=40.0, location=(0.0, 0.0, -0.02))
ground = bpy.context.active_object
ground.name = "GroundPlane_not_a_kit_model"
mat = bpy.data.materials.new("GroundMat")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.32, 0.36, 0.30, 1.0)
bsdf.inputs["Roughness"].default_value = 1.0
ground.data.materials.append(mat)

# --- world + lights ------------------------------------------------------------
world = bpy.data.worlds.new("World")
bpy.context.scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.75, 0.78, 0.82, 1.0)
bg.inputs[1].default_value = 0.55

sun_data = bpy.data.lights.new("Sun", type="SUN")
sun_data.energy = 3.2
sun_data.angle = math.radians(4.0)
sun = bpy.data.objects.new("Sun", sun_data)
bpy.context.collection.objects.link(sun)
sun.rotation_euler = (math.radians(52.0), math.radians(8.0), math.radians(-38.0))

fill_data = bpy.data.lights.new("Fill", type="AREA")
fill_data.energy = 350.0
fill_data.shape = "RECTANGLE"
fill_data.size = 8.0
fill_data.size_y = 5.0
fill = bpy.data.objects.new("Fill", fill_data)
bpy.context.collection.objects.link(fill)
fill.location = (4.0, -6.0, 9.0)
fill.rotation_euler = (math.radians(48.0), 0.0, math.radians(24.0))

# --- camera: angled high top-down, orthographic (game-proof framing) ----------
cam_data = bpy.data.cameras.new("Cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 10.7
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
target = Vector((-0.15, 0.30, 0.45))
cam.location = target + Vector((6.8, -8.2, 12.6))  # ~50 deg elevation
direction = target - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
bpy.context.scene.camera = cam

# --- render settings ------------------------------------------------------------
scene = bpy.context.scene
# Eevee cannot run in this headless VM (no libEGL; borrowed Mesa libs crash
# Blender 5.2.4), so the offline proof uses Cycles CPU. Lighting therefore
# reads softer than a Unity URP realtime frame would.
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 48
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 4
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = OUT_PNG
scene.view_settings.view_transform = "Standard"  # saturated, game-like proof
scene.view_settings.look = "None"

bpy.ops.render.render(write_still=True)
print("RENDERED:", OUT_PNG)
for model in sorted(templates):
    print("MODEL USED:", model)
