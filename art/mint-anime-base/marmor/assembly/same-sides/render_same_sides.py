import bpy, os
from mathutils import Vector

D = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT = os.path.join(D, "assembly/same-sides")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D, "assembly/no-weapon/elyra_mc_no_weapon.glb"))
body = [o for o in bpy.context.scene.objects if o.type == 'MESH']
bpy.ops.import_scene.gltf(filepath=os.path.join(D, "hair/elyra_hair.glb"))
hair = [o for o in bpy.context.scene.objects if o.type == 'MESH' and o not in body]
print("BODY", len(body), "HAIR", len(hair))
assert body and hair
for o in body + hair:
    o.data = o.data.copy()
    m = o.matrix_world.copy()
    o.data.transform(m)
    o.matrix_world.identity()
    o.name = o.name.split(".")[0]
assert not any("__dagger_" in o.name for o in body), "weapons present"

def mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.85
    wf = m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value = 0.0012
    mix = m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (*rgb, 1); mix.inputs[2].default_value = (0.05, 0.05, 0.06, 1)
    m.node_tree.links.new(wf.outputs["Fac"], mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    return m

M = {
 "base": mat("grey_base", (0.46,0.46,0.48)),
 "dress": mat("grey_dress", (0.13,0.13,0.15)),
 "scarf": mat("grey_scarf", (0.22,0.22,0.26)),
 "boots": mat("grey_boots", (0.19,0.19,0.21)),
 "gloves": mat("grey_gloves", (0.19,0.19,0.21)),
 "halo": mat("grey_halo", (0.42,0.42,0.45)),
 "halo_d": mat("grey_halo_d", (0.30,0.30,0.33)),
 "core": mat("grey_core", (0.58,0.58,0.61)),
 "spine": mat("grey_spine", (0.34,0.34,0.37)),
 "hair": mat("grey_hair", (0.62,0.62,0.65)),
}
for o in body:
    n = o.name
    if n.startswith("scarf_"): m = M["scarf"]
    elif "spine_cores" in n: m = M["core"]
    elif "spine" in n: m = M["spine"]
    elif "__halo" in n or "__details" in n: m = M["halo"]
    elif "__engraving" in n or "__glyphs" in n: m = M["halo_d"]
    elif n.startswith("dress__"): m = M["dress"]
    elif n.startswith("boot_"): m = M["boots"]
    elif "__glove_" in n: m = M["gloves"]
    else: m = M["base"]
    o.data.materials.clear(); o.data.materials.append(m)
for o in hair:
    o.data.materials.clear(); o.data.materials.append(M["hair"])

center = Vector((0,0,0.92))
def area(name, loc, power):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = power; o.data.size = 2.5
    o.rotation_euler = (center-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),260); area("fill",(-2.4,-2.2,1.3),120)
area("rim",(0,2.8,2.7),240); area("back",(1.5,3,2),210)
w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.30
s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 8
s.cycles.use_denoising = True; s.view_settings.view_transform = 'AgX'
bpy.ops.object.camera_add(); cam = bpy.context.object; s.camera = cam; cam.data.type = 'ORTHO'
# Character faces -Y. Her left side faces +X, her right side faces -X.
views = {
 "1_front": (0,-6,0.92),
 "2_back":  (0,6,0.92),
 "3_left":  (6,0,0.92),
 "4_right": (-6,0,0.92),
}
for name, loc in views.items():
    cam.location = loc; cam.data.ortho_scale = 2.0
    cam.rotation_euler = (Vector((0,0,0.92))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x, s.render.resolution_y = 560, 840
    s.render.filepath = os.path.join(OUT, f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED", name)
print("DONE")
