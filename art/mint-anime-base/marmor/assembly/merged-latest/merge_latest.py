import bpy, os, json, sys
from mathutils import Vector
D = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT = os.path.join(D, "assembly/merged-latest"); os.makedirs(OUT, exist_ok=True)
HAIR_DZ = float(sys.argv[sys.argv.index("--")+1]) if "--" in sys.argv else 0.0

bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
# Face-fix assembly already = hips-midriff candidate + face parts + hair v2.
bpy.ops.import_scene.gltf(filepath=os.path.join(D, "assembly/face-fix/elyra_mc_face_fix.glb"))
for o in [o for o in bpy.context.scene.objects if o.type == 'MESH']:
    o.data = o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity()
old_hair = [o for o in bpy.context.scene.objects if o.type == 'MESH' and o.name.startswith("hair_")]
print("OLD_HAIR_PARTS", len(old_hair))
for o in old_hair:
    bpy.data.objects.remove(o, do_unlink=True)

# Hair v3 in, slenderized x0.94/y0.97 to match merged body proportions.
before = set(bpy.context.scene.objects)
bpy.ops.import_scene.gltf(filepath=os.path.join(D, "hair/fixed-v3/elyra_hair.glb"))
new_hair = [o for o in bpy.context.scene.objects if o not in before and o.type == 'MESH']
print("NEW_HAIR_PARTS", len(new_hair))
for o in new_hair:
    o.data = o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity()
    for v in o.data.vertices:
        v.co.x *= 0.94; v.co.y *= 0.97; v.co.z += HAIR_DZ
    o.data.update()

# Grey+wire materials (GLB import loses wireframe node setup)
def mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.85
    wf = m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value = 0.0012
    mix = m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (*rgb, 1); mix.inputs[2].default_value = (0.05, 0.05, 0.06, 1)
    m.node_tree.links.new(wf.outputs["Fac"], mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    return m
M = {"base": mat("grey_base", (0.46,0.46,0.48)), "dress": mat("grey_dress", (0.13,0.13,0.15)),
"scarf": mat("grey_scarf", (0.22,0.22,0.26)), "boots": mat("grey_boots", (0.19,0.19,0.21)),
"gloves": mat("grey_gloves", (0.19,0.19,0.21)), "halo": mat("grey_halo", (0.42,0.42,0.45)),
"halo_d": mat("grey_halo_d", (0.30,0.30,0.33)), "core": mat("grey_core", (0.58,0.58,0.61)),
"spine": mat("grey_spine", (0.34,0.34,0.37)), "hair": mat("grey_hair", (0.62,0.62,0.65)),
"eye": mat("grey_eye", (0.72,0.72,0.74)), "dark": mat("grey_face_dark", (0.08,0.08,0.09)),
"iris": mat("grey_iris", (0.22,0.22,0.24))}
for o in [o for o in bpy.context.scene.objects if o.type == 'MESH']:
    n = o.name
    if n.startswith("hair_"): m = M["hair"]
    elif n.startswith("face_eye") or n == "face_nose": m = M["eye"]
    elif n.startswith("face_iris"): m = M["iris"]
    elif n.startswith("face_"): m = M["dark"]
    elif n.startswith("scarf_"): m = M["scarf"]
    elif "spine_cores" in n: m = M["core"]
    elif "spine" in n: m = M["spine"]
    elif "__halo" in n or "__details" in n: m = M["halo"]
    elif "__engraving" in n or "__glyphs" in n: m = M["halo_d"]
    elif n.startswith("dress__") or n.startswith("dress_detail") or n.startswith("dress_hip"): m = M["dress"]
    elif n.startswith("boot_"): m = M["boots"]
    elif "__glove_" in n or n.startswith("glove_"): m = M["gloves"]
    else: m = M["base"]
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True

allobj = [o for o in bpy.context.scene.objects if o.type == 'MESH']
xs = [v.co.x for o in allobj for v in o.data.vertices]
ys = [v.co.y for o in allobj for v in o.data.vertices]
zs = [v.co.z for o in allobj for v in o.data.vertices]
hair = [o for o in allobj if o.name.startswith("hair_")]
stats = {"parts": len(allobj), "polys": sum(len(o.data.polygons) for o in allobj),
 "bbox_m": [round(max(xs)-min(xs),3), round(max(ys)-min(ys),3), round(max(zs)-min(zs),3)],
 "z_min": round(min(zs),4), "z_max": round(max(zs),3), "weapons": 0,
 "hair_parts": len(hair), "hair_polys": sum(len(o.data.polygons) for o in hair),
 "face_parts": [o.name for o in allobj if o.name.startswith("face_")],
 "hip_panels": [o.name for o in allobj if o.name.startswith("dress_hip")],
 "hair_dz": HAIR_DZ}
print("STATS", json.dumps(stats))
json.dump(stats, open(os.path.join(OUT, "stats.json"), "w"), indent=1)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "elyra_mc_merged_latest.glb"), export_format='GLB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_mc_merged_latest.blend"))

def area(name, loc, power, target):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = power; o.data.size = 2.5
    o.rotation_euler = (Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area("key", (2.2,-3,2.5), 260, (0,0,0.92)); area("fill", (-2.4,-2.2,1.3), 120, (0,0,0.92))
area("rim", (0,2.8,2.7), 240, (0,0,0.92)); area("back", (1.5,3,2), 210, (0,0,0.92))
w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.30
s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 8
s.cycles.use_denoising = True; s.view_settings.view_transform = 'AgX'
bpy.ops.object.camera_add(); cam = bpy.context.object; s.camera = cam; cam.data.type = 'ORTHO'
def render(name, loc, target, ortho, res):
    cam.location = loc; cam.data.ortho_scale = ortho
    cam.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x, s.render.resolution_y = res
    s.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True); print("RENDERED", name)
views = {"1_front": (0,-6,0.92), "2_back": (0,6,0.92), "3_left": (6,0,0.92), "4_right": (-6,0,0.92)}
for name, loc in views.items():
    render(f"view_{name}.png", loc, (0,0,0.92), 2.0, (560,840))
render("view_head_front.png", (0,-6,1.56), (0,0,1.56), 0.44, (700,700))
render("view_head_34.png", (2.8,-5.2,1.62), (0,0,1.55), 0.46, (700,700))
print("DONE")
