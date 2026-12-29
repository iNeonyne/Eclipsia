import bpy, os, json, bmesh
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT=os.path.join(D,"assembly/retopo-decimate-test"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"assembly/no-weapon/elyra_mc_no_weapon.glb"))
body=[o for o in bpy.context.scene.objects if o.type=='MESH']
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"hair/fixed-v2/elyra_hair.glb"))
hair=[o for o in bpy.context.scene.objects if o.type=='MESH' and o not in body]
for o in body+hair:
    o.data=o.data.copy(); m=o.matrix_world.copy(); o.data.transform(m); o.matrix_world.identity()
    o.name=o.name.split(".")[0]
for o in hair: o.name="hair__"+o.name

def tris(o):
    o.data.calc_loop_triangles(); return len(o.data.loop_triangles)
def cat(n):
    if n.startswith("hair__"): return "hair",0.65
    if n.startswith("dress__"): return "dress",0.18
    if n.startswith("scarf_"): return "scarf",0.35
    if n.startswith("boot_"): return "boots",0.60
    if "__glove_" in n: return "gloves",0.70
    if "__halo" in n or "__details" in n or "__engraving" in n or "__glyphs" in n: return "halo",0.50
    if "spine" in n: return "spine",0.40
    return "base",0.30

before={}; cats={}
for o in body+hair:
    t=tris(o); c,r=cat(o.name); before[o.name]=t
    cats.setdefault(c,{"before":0,"after":0,"ratio":r,"parts":0}); cats[c]["before"]+=t; cats[c]["parts"]+=1
print("BEFORE",sum(before.values()),cats)
# decimate copy only (this scene), originals untouched on disk
for o in body+hair:
    c,r=cat(o.name)
    if before[o.name]<80: r=max(r,0.85)  # preserve tiny trim/claws
    bpy.context.view_layer.objects.active=o
    mod=o.modifiers.new("dec","DECIMATE"); mod.decimate_type='COLLAPSE'; mod.ratio=r
    mod.use_collapse_triangulate=True
    bpy.ops.object.modifier_apply(modifier=mod.name)
after={}
for o in body+hair:
    t=tris(o); after[o.name]=t; cats[cat(o.name)[0]]["after"]+=t
# bbox + nonmanifold edge count
mins=[1e9]*3; maxs=[-1e9]*3; nm=0; boundary=0
for o in body+hair:
    for v in o.data.vertices:
        for i in range(3): mins[i]=min(mins[i],v.co[i]); maxs[i]=max(maxs[i],v.co[i])
    bm=bmesh.new(); bm.from_mesh(o.data)
    for e in bm.edges:
        if not e.is_manifold: nm+=1
        if e.is_boundary: boundary+=1
    bm.free()
stats={"before_tris":sum(before.values()),"after_tris":sum(after.values()),
 "parts":len(body+hair),"categories":cats,
 "bbox_m":[round(maxs[i]-mins[i],3) for i in range(3)],"min_z":round(mins[2],3),
 "nonmanifold_edges":nm,"boundary_edges":boundary,
 "target_lod0":"30-36k","note":"decimate proof only, not rig retopo"}
json.dump(stats,open(os.path.join(OUT,"decimate_stats.json"),"w"),indent=1)
print("STATS",json.dumps(stats))
# grey wire materials (same style as same-sides)
def mat(name,rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.85
    wf=m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value=0.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value=(*rgb,1); mix.inputs[2].default_value=(0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"]); return m
M={"base":mat("g_base",(0.46,0.46,0.48)),"dress":mat("g_dress",(0.13,0.13,0.15)),
"scarf":mat("g_scarf",(0.22,0.22,0.26)),"boots":mat("g_boots",(0.19,0.19,0.21)),
"gloves":mat("g_gloves",(0.19,0.19,0.21)),"halo":mat("g_halo",(0.42,0.42,0.45)),
"spine":mat("g_spine",(0.34,0.34,0.37)),"hair":mat("g_hair",(0.62,0.62,0.65))}
for o in body+hair:
    o.data.materials.clear(); o.data.materials.append(M[cat(o.name)[0]])
center=Vector((0,0,0.92))
def area(loc,power):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object
    o.data.energy=power; o.data.size=2.5
    o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
area((2.2,-3,2.5),260); area((-2.4,-2.2,1.3),120); area((0,2.8,2.7),240); area((1.5,3,2),210)
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8; s.cycles.use_denoising=True
s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; s.camera=cam; cam.data.type='ORTHO'
for name,loc in {"1_front":(0,-6,0.92),"2_back":(0,6,0.92),"3_left":(6,0,0.92),"4_right":(-6,0,0.92)}.items():
    cam.location=loc; cam.data.ortho_scale=2.0
    cam.rotation_euler=(Vector((0,0,0.92))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=560,840
    s.render.filepath=os.path.join(OUT,f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED",name)
# export decimated copy (strip lights/camera selection)
bpy.ops.object.select_all(action='DESELECT')
for o in body+hair: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_decimated_test.glb"),use_selection=True,export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_decimated_test.blend"))
print("DONE")
