import bpy, os, json
from mathutils import Vector

D = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
SRC = os.path.join(D, "assembly/final-mesh/elyra_mc_final_mesh.glb")
OUT = os.path.join(D, "assembly/no-weapon")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=SRC)
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
for o in meshes:
    o.data = o.data.copy()
    m = o.matrix_world.copy()
    o.data.transform(m)
    o.matrix_world.identity()
    o.name = o.name.split(".")[0]

daggers = [o for o in meshes if "__dagger_" in o.name]
print("DAGGERS_FOUND", [o.name for o in daggers])
assert len(daggers) == 8, len(daggers)

# Keep daggers as separate file for later, same coordinates.
bpy.ops.object.select_all(action='DESELECT')
for o in daggers: o.select_set(True)
bpy.context.view_layer.objects.active = daggers[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "elyra_daggers_separate.glb"),
    export_format='GLB', use_selection=True, export_apply=True)

for o in daggers:
    bpy.data.objects.remove(o, do_unlink=True)
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
assert not any("__dagger_" in o.name for o in meshes)
assert any("__glove_" in o.name for o in meshes)
print("KEPT", len(meshes), sorted(o.name for o in meshes))

# grey wire materials, same as final-mesh integrator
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
}
for o in meshes:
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

def bbox(objs):
    pts = []
    for o in objs: pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = [min(p[i] for p in pts) for i in range(3)]
    mx = [max(p[i] for p in pts) for i in range(3)]
    return {"min":[round(v,4) for v in mn],"max":[round(v,4) for v in mx],
            "size":[round(mx[i]-mn[i],4) for i in range(3)]}
def tris(o): return sum(len(p.vertices)-2 for p in o.data.polygons)
bpy.context.view_layer.update()
groups = {}
for o in meshes:
    g = ("scarf" if o.name.startswith("scarf_") else
         "boots" if o.name.startswith("boot_") else
         "gloves" if "__glove_" in o.name else
         "spine" if "spine" in o.name else
         "dress" if o.name.startswith("dress__") else
         "halo" if any(k in o.name for k in ("__halo","__details","__engraving","__glyphs")) else "base")
    groups.setdefault(g, {"parts":0,"tris":0})
    groups[g]["parts"] += 1; groups[g]["tris"] += tris(o)
stats = {"parts": len(meshes), "tris": sum(tris(o) for o in meshes),
         "bbox": bbox(meshes), "groups": groups,
         "removed_daggers": 8, "removed_dagger_tris": 5396,
         "objects": sorted(o.name for o in meshes)}
print("STATS", json.dumps(stats))
with open(os.path.join(OUT,"no_weapon_stats.json"),"w") as fh: json.dump(stats,fh,indent=1)

bpy.ops.object.select_all(action='DESELECT')
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_no_weapon.glb"),
    export_format='GLB', use_selection=True, export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_no_weapon.blend"))
print("EXPORTED")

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
views = {
 "front": ((0,-6,0.92),2.0,(0,0,0.92),(560,840)),
 "right": ((6,0,0.92),2.0,(0,0,0.92),(560,840)),
 "back":  ((0,6,0.92),2.0,(0,0,0.92),(560,840)),
 "top":   ((0,0,6),1.1,(0,0,0),(700,700)),
 "iso":   ((3.2,-3.2,2.4),2.1,(0,0,0.88),(700,840)),
 "hand":  ((0.32,-2,0.82),0.45,(0.32,0,0.82),(700,700)),
 "hand_l": ((-0.32,-2,0.82),0.45,(-0.32,0,0.82),(700,700)),
}
for name,(loc,scale,tgt,res) in views.items():
    cam.location = loc; cam.data.ortho_scale = scale
    cam.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x, s.render.resolution_y = res
    s.render.filepath = os.path.join(OUT, f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED", name)
