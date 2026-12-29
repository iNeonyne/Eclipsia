import bpy, os, json
from mathutils import Vector
ROOT = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT = os.path.join(ROOT, "boots-gloves/fixed-v2")
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, "assembly/elyra_mc_assembly.glb"))
removed = []
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and ("boot_l" in o.name or "boot_r" in o.name):
        removed.append(o.name); bpy.data.objects.remove(o, do_unlink=True)
print("REMOVED_OLD_BOOTS", removed)
before = set(bpy.context.scene.objects)
bpy.ops.import_scene.gltf(filepath=os.path.join(OUT, "elyra_boots_fixed.glb"))
new = [o for o in bpy.context.scene.objects if o not in before and o.type=='MESH']
print("NEW_BOOTS", [o.name for o in new])
meshes = [o for o in bpy.context.scene.objects if o.type=='MESH']
pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
mn = [min(p[i] for p in pts) for i in range(3)]; mx = [max(p[i] for p in pts) for i in range(3)]
tris = sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in meshes)
print("ASSEMBLY_WITH_FIXED_BOOTS", json.dumps(
    {"parts": len(meshes), "tris": tris,
     "bbox_min": [round(v,4) for v in mn], "bbox_max": [round(v,4) for v in mx]}))
# grey wire materials like assembly script
def mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.85
    wf = m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value = 0.0012
    mix = m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (*rgb,1); mix.inputs[2].default_value = (0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"], mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    return m
for o in meshes:
    shade = (0.16,0.16,0.18) if o in new else (0.42,0.42,0.45)
    if "dress" in o.name or "scarf" in o.name: shade = (0.20,0.20,0.23)
    o.data.materials.clear(); o.data.materials.append(mat("g_"+o.name, shade))
center = Vector((0,0,0.9))
def area(loc, power):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = power; o.data.size = 2.5
    o.rotation_euler = (center-o.location).to_track_quat('-Z','Y').to_euler()
area((2.2,-3,2.5),260); area((-2.4,-2.2,1.3),120); area((0,2.8,2.7),240)
w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.30
sc = bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=4; sc.cycles.use_denoising=False; sc.cycles.use_denoising=True
sc.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; sc.camera=cam; cam.data.type='ORTHO'
for name,(loc,scale,tgt,res) in {
  "assembly_front": ((0,-6,0.92),2.0,(0,0,0.92),(560,840)),
  "assembly_right": ((6,0,0.92),2.0,(0,0,0.92),(560,840)),
}.items():
    cam.location=loc; cam.data.ortho_scale=scale
    cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.filepath = os.path.join(OUT, f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED", name)
print("DONE")
