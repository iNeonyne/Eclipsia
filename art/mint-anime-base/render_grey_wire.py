import bpy, math, os
from mathutils import Vector

BASE = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base")
GLB = os.path.join(BASE, "anime-girl-base-mesh.glb")

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=GLB)

meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
print("MESHES", [(o.name, len(o.data.vertices), len(o.data.polygons)) for o in meshes])

# bounds
mins = Vector((1e9,)*3); maxs = Vector((-1e9,)*3)
for o in meshes:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        for i in range(3):
            mins[i] = min(mins[i], w[i]); maxs[i] = max(maxs[i], w[i])
center = (mins + maxs) / 2
size = maxs - mins
print("BOUNDS min", tuple(mins), "max", tuple(maxs), "size", tuple(size), "center", tuple(center))

def mat(name, rgb, rough=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*rgb, 1)
    bs.inputs["Roughness"].default_value = rough
    return m

grey = mat("grey", (0.62, 0.62, 0.64), 0.55)
wire_m = mat("wire", (0.10, 0.10, 0.11), 0.7)

for o in meshes:
    o.data.materials.clear(); o.data.materials.append(grey)
    # wire overlay copy
    dup = o.copy(); dup.data = o.data.copy(); dup.name = o.name + "_wire"
    bpy.context.collection.objects.link(dup)
    dup.data.materials.clear(); dup.data.materials.append(wire_m)
    mod = dup.modifiers.new("wire", 'WIREFRAME')
    mod.thickness = 0.0012
    mod.use_replace = True
    mod.use_boundary = True

# lights: key / fill / rim (same 3-light setup as prior compares)
def area(name, loc, power, sz):
    bpy.ops.object.light_add(type='AREA', location=loc)
    o = bpy.context.object; o.name = name
    o.data.energy = power; o.data.shape = 'DISK'; o.data.size = sz
    o.rotation_euler = (Vector((center.x, center.y, center.z)) - o.location).to_track_quat('-Z', 'Y').to_euler()

h = size.z
area("key", (center.x + 2.2, center.y - 3.0, center.z + 1.6), 900, 2.5)
area("fill", (center.x - 2.4, center.y - 2.2, center.z + 0.4), 420, 2.5)
area("rim", (center.x, center.y + 2.8, center.z + 1.8), 800, 2.0)

world = bpy.data.worlds.new("W") if not bpy.data.worlds else bpy.data.worlds[0]
bpy.context.scene.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.16, 0.16, 0.18, 1)
bg.inputs[1].default_value = 0.55

scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 32
scene.cycles.use_denoising = True
scene.cycles.device = 'CPU'
scene.render.resolution_x = 640
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.view_settings.view_transform = 'AgX'
scene.render.image_settings.file_format = 'PNG'

bpy.ops.object.camera_add()
cam = bpy.context.object; scene.camera = cam
cam.data.type = 'ORTHO'
# ortho scale = vertical extent covered; fit height with margin
cam.data.ortho_scale = h * 1.08

views = {
    "front": (center.x, center.y - 6, center.z),
    "back":  (center.x, center.y + 6, center.z),
    "left":  (center.x - 6, center.y, center.z),
    "right": (center.x + 6, center.y, center.z),
}
for name, loc in views.items():
    cam.location = loc
    cam.rotation_euler = (Vector((center.x, center.y, center.z)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    scene.render.filepath = os.path.join(BASE, f"base_{name}.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE, "anime_base_grey_wire.blend"))
print("DONE")
