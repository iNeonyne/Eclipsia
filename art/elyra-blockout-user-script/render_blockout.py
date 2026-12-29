import bpy, os, math
from mathutils import Vector

BASE = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(BASE, "elyra_blockout_user.py")).read(),
             "elyra_blockout_user.py", "exec"))

scene = bpy.context.scene
# Cycles CPU (Eevee needs libEGL, unavailable headless on this VM)
scene.render.engine = 'CYCLES'
scene.cycles.samples = 48
scene.cycles.device = 'CPU'
scene.cycles.use_denoising = True
scene.render.resolution_x = 720
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.view_settings.view_transform = 'Standard'

# neutral world
world = bpy.data.worlds['World'] if 'World' in bpy.data.worlds else bpy.data.worlds.new('World')
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get('Background')
if bg:
    bg.inputs[0].default_value = (0.16, 0.16, 0.19, 1.0)
    bg.inputs[1].default_value = 1.0

# ground disc for grounding/shadow readability (render aid only, removed before save? keep separate collection)
bpy.ops.mesh.primitive_circle_add(radius=0.55, fill_type='NGON', location=(0, 0, 0.001))
ground = bpy.context.active_object
ground.name = "RenderGround"
gm = bpy.data.materials.new("GroundGrey"); gm.use_nodes = True
gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.32, 0.32, 0.36, 1)
gm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
ground.data.materials.append(gm)

# front is +Y (bangs/clasp/toes). Move lights to front side for readable preview.
key = bpy.data.objects.get("Elyra_Key_Light")
if key:
    key.location = (2, 2, 3)
    key.rotation_euler = (math.radians(50), 0, math.radians(30))
fill = bpy.data.objects.get("Elyra_Fill_Light")
if fill:
    fill.location = (-1.5, 1.6, 1.8)
    look = Vector((0, 0, 1.1)) - fill.location
    fill.rotation_euler = look.to_track_quat('-Z', 'Y').to_euler()

cam = bpy.data.objects.get("Elyra_Camera")
scene.camera = cam
cam.data.lens = 55

def shoot(name, loc, target=(0, 0, 0.88)):
    cam.location = loc
    look = Vector(target) - cam.location
    cam.rotation_euler = look.to_track_quat('-Z', 'Y').to_euler()
    scene.render.filepath = os.path.join(BASE, name)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", scene.render.filepath)

shoot("blockout_front.png", (0, 3.1, 1.05))
shoot("blockout_3q.png", (1.7, 2.6, 1.25))
shoot("blockout_back.png", (0, -3.1, 1.05))

# stats
meshes = [o for o in bpy.data.objects if o.type == 'MESH' and o.name != 'RenderGround']
verts = sum(len(o.data.vertices) for o in meshes)
polys = sum(len(o.data.polygons) for o in meshes)
print(f"STATS objects={len(meshes)} verts={verts} polys={polys}")
for o in sorted(meshes, key=lambda x: x.name):
    print("OBJ", o.name, "verts", len(o.data.vertices), "polys", len(o.data.polygons),
          "mats", [m.name if m else None for m in o.data.materials])

# save blend without render ground
bpy.data.objects.remove(ground, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE, "elyra_blockout_user.blend"))
print("SAVED blend")
