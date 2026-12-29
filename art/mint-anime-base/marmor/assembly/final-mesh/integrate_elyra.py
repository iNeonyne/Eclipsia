import bpy, os, json
from mathutils import Vector
import bmesh

D = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT = os.path.join(D, "assembly", "final-mesh")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

def import_glb(path):
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    return [o for o in bpy.context.scene.objects if o not in before and o.type == 'MESH']

def bake(objs):
    for o in objs:
        o.data = o.data.copy()
        m = o.matrix_world.copy()
        o.data.transform(m)
        o.matrix_world.identity()

# 1) Base assembly: dress v5 + scarf fix + halo + spine (old gloves/boots/daggers removed)
objs = import_glb(os.path.join(D, "assembly/scarf-fix/elyra_mc_assembly_scarf_fix.glb"))
bake(objs)
removed = []
for o in list(objs):
    if ("__boot_" in o.name or "__glove_" in o.name or "__dagger_" in o.name):
        removed.append(o.name)
        bpy.data.objects.remove(o, do_unlink=True)
print("REMOVED_OLD", removed)

# 2) Gloves + daggers fix (keep only glove/dagger parts)
objs2 = import_glb(os.path.join(D, "gloves-fix/elyra_mc_assembly_glovesfix.glb"))
bake(objs2)
kept2 = []
for o in list(objs2):
    if "__glove_" in o.name or "__dagger_" in o.name:
        o.name = o.name.split(".")[0]
        kept2.append(o.name)
    else:
        bpy.data.objects.remove(o, do_unlink=True)
print("KEPT_GLOVES_DAGGERS", kept2)

# 3) Boots fix v2 (all 22 parts)
objs3 = import_glb(os.path.join(D, "boots-gloves/fixed-v2/elyra_boots_fixed.glb"))
bake(objs3)
print("KEPT_BOOTS", [o.name for o in objs3])

# 4) Base trims: hidden forearm/hand inside gloves + flat foot inside heeled boots
base = bpy.data.objects["body__base"]
# Shrink hidden regions inside glove/boot instead of deleting: base is
# unwelded triangles, deletion leaves open stumps (WT=BAD B=105) and
# holes_fill makes garbage (NM=1861). Shrinking keeps topology closed.
n_fore = n_foot = 0
for v in base.data.vertices:
    x, y, z = v.co
    if abs(x) > 0.19 and 0.68 < z < 1.09:
        s = 1 if x > 0 else -1
        c = Vector((s*0.27, 0.028, 0.88))
        v.co = c + (v.co - c) * 0.22
        n_fore += 1
    elif z < 0.165:
        s = 1 if x > 0 else -1
        c = Vector((s*0.096, 0.01, 0.10))
        p = c + (v.co - c) * 0.32
        p.z = max(p.z, 0.055)
        v.co = p
        n_foot += 1
print("BASE_VERTS_SHRUNK forearm", n_fore, "foot", n_foot)
base.data.update()

meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']

# ---------- grey wire materials ----------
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
 "blade": mat("grey_blade", (0.60,0.60,0.63)),
 "spine": mat("grey_spine", (0.34,0.34,0.37)),
}
for o in meshes:
    n = o.name
    if n.startswith("scarf_"): m = M["scarf"]
    elif "spine_cores" in n: m = M["core"]
    elif "spine" in n: m = M["spine"]
    elif "dagger" in n and "blade" in n: m = M["blade"]
    elif "dagger" in n: m = M["spine"]
    elif "__halo" in n or "__details" in n: m = M["halo"]
    elif "__engraving" in n or "__glyphs" in n: m = M["halo_d"]
    elif n.startswith("dress__"): m = M["dress"]
    elif n.startswith("boot_"): m = M["boots"]
    elif "__glove_" in n: m = M["gloves"]
    else: m = M["base"]
    o.data.materials.clear(); o.data.materials.append(m)

# ---------- stats ----------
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
         "daggers" if "__dagger_" in o.name else
         "spine" if "spine" in o.name else
         "dress" if o.name.startswith("dress__") else
         "halo" if any(k in o.name for k in ("__halo","__details","__engraving","__glyphs")) else "base")
    groups.setdefault(g, {"parts":0,"tris":0})
    groups[g]["parts"] += 1; groups[g]["tris"] += tris(o)
stats = {"parts": len(meshes), "tris": sum(tris(o) for o in meshes),
         "bbox": bbox(meshes), "groups": groups,
         "objects": sorted(o.name for o in meshes)}
print("STATS", json.dumps(stats))
with open(os.path.join(OUT,"final_mesh_stats.json"),"w") as fh: json.dump(stats,fh,indent=1)

bpy.ops.object.select_all(action='DESELECT')
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_final_mesh.glb"),
    export_format='GLB', use_selection=True, export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_final_mesh.blend"))
print("EXPORTED")

# ---------- renders ----------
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
 "foot":  ((1.2,-1.2,0.25),0.55,(0.05,0,0.18),(700,700)),
 "hand":  ((0.32,-2,0.82),0.45,(0.32,0,0.82),(700,700)),
}
for name,(loc,scale,tgt,res) in views.items():
    cam.location = loc; cam.data.ortho_scale = scale
    cam.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x, s.render.resolution_y = res
    s.render.filepath = os.path.join(OUT, f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED", name)
