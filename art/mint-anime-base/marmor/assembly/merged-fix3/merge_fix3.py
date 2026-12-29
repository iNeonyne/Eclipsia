import bpy, os, json
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor/assembly")
OUT=os.path.join(D,"merged-fix3"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

def imp(path):
    before=set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new=[o for o in bpy.context.scene.objects if o not in before and o.type=='MESH']
    for o in new:
        o.data=o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity()
    return new

# Base: face-fringe fix2 (body jaw, hair fringe, face parts)
base=imp(os.path.join(D,"face-fringe-fix2/elyra_mc_face_fringe_fix2.glb"))
base_names={o.name.split(".")[0] for o in base}
print("BASE",len(base))

# Replace bodice/scarf-affected objects with bodice-scarf fix3 versions
BOD=("dress__dress_bodice","dress__dress_trim","dress_detail","dress__dress_clasp","dress__dress_strap","scarf_")
removed_bod=[o.name for o in list(bpy.context.scene.objects) if o.type=='MESH' and o.name.split(".")[0].startswith(BOD)]
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and o.name.split(".")[0].startswith(BOD):
        bpy.data.objects.remove(o,do_unlink=True)
bod=imp(os.path.join(D,"bodice-scarf-fix3/elyra_mc_bodice_scarf_fix3.glb"))
kept_bod=[]
for o in bod:
    if o.name.split(".")[0].startswith(BOD):
        o.name=o.name.split(".")[0]; kept_bod.append(o.name)
    else:
        bpy.data.objects.remove(o,do_unlink=True)
print("BODICE removed",len(removed_bod),"kept",len(kept_bod),sorted(kept_bod))

# Boots: delete old flat plates/heels, add only new detail parts from boots-feet fix
removed_boot=[o.name for o in list(bpy.context.scene.objects) if o.type=='MESH' and any(k in o.name for k in ("_knee_armor","_shin_armor","_chevron_trim")) or o.name.split(".")[0] in ("boot_l_heel","boot_r_heel")]
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and (any(k in o.name for k in ("_knee_armor","_shin_armor","_chevron_trim")) or o.name.split(".")[0] in ("boot_l_heel","boot_r_heel")):
        bpy.data.objects.remove(o,do_unlink=True)
boots=imp(os.path.join(D,"boots-feet-fix/elyra_mc_boots_feet_fix.glb"))
kept_boot=[]
for o in boots:
    if o.name.split(".")[0] not in base_names:
        o.name=o.name.split(".")[0]; kept_boot.append(o.name)
    else:
        bpy.data.objects.remove(o,do_unlink=True)
print("BOOTS removed",removed_boot,"kept new",len(kept_boot))

# Grey+wire materials (same as merged-latest, boot detail lighter)
def mat(name,rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.85
    wf=m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value=.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value=(*rgb,1); mix.inputs[2].default_value=(.05,.05,.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"])
    return m
M={"base":mat("g_base",(.46,.46,.48)),"dress":mat("g_dress",(.13,.13,.15)),"scarf":mat("g_scarf",(.22,.22,.26)),
"boots":mat("g_boots",(.19,.19,.21)),"bootd":mat("g_boot_detail",(.27,.27,.30)),"gloves":mat("g_gloves",(.19,.19,.21)),
"halo":mat("g_halo",(.42,.42,.45)),"halo_d":mat("g_halo_d",(.30,.30,.33)),"core":mat("g_core",(.58,.58,.61)),
"spine":mat("g_spine",(.34,.34,.37)),"hair":mat("g_hair",(.62,.62,.65)),"eye":mat("g_eye",(.72,.72,.74)),
"dark":mat("g_dark",(.08,.08,.09)),"iris":mat("g_iris",(.22,.22,.24))}
boot_new=set(kept_boot)
for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
    n=o.name
    if n in boot_new: m=M["bootd"] if "heel_stiletto" not in n else M["boots"]
    elif n.startswith("hair_"): m=M["hair"]
    elif n.startswith("face_eye") or n=="face_nose": m=M["eye"]
    elif n.startswith("face_iris"): m=M["iris"]
    elif n.startswith("face_"): m=M["dark"]
    elif n.startswith("scarf_"): m=M["scarf"]
    elif "spine_cores" in n: m=M["core"]
    elif "spine" in n: m=M["spine"]
    elif "__halo" in n or "__details" in n: m=M["halo"]
    elif "__engraving" in n or "__glyphs" in n: m=M["halo_d"]
    elif n.startswith(("dress__","dress_detail","dress_hip")): m=M["dress"]
    elif n.startswith("boot_"): m=M["boots"]
    elif "__glove_" in n or n.startswith("glove_"): m=M["gloves"]
    else: m=M["base"]
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True

objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
xs=[v.co.x for o in objs for v in o.data.vertices]; ys=[v.co.y for o in objs for v in o.data.vertices]; zs=[v.co.z for o in objs for v in o.data.vertices]
names=[o.name for o in objs]
stats={"parts":len(objs),"polys":sum(len(o.data.polygons) for o in objs),
 "bbox_m":[round(max(xs)-min(xs),3),round(max(ys)-min(ys),3),round(max(zs)-min(zs),3)],
 "z_min":round(min(zs),4),"z_max":round(max(zs),3),"weapons":0,
 "bodice_scarf_parts":len(kept_bod),"boot_new_parts":len(kept_boot),"boot_removed":removed_boot,
 "hair_parts":sum(n.startswith("hair_") for n in names),"face_parts":sum(n.startswith("face_") for n in names),
 "scarf_parts":sum(n.startswith("scarf_") for n in names),
 "dup_names":len(names)-len(set(names))}
print("STATS",json.dumps(stats))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_merged_fix3.glb"),export_format='GLB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_merged_fix3.blend"))

def area(loc,power,target):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object
    o.data.energy=power; o.data.size=2.5
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area((2.2,-3,2.5),260,(0,0,.92)); area((-2.4,-2.2,1.3),120,(0,0,.92))
area((0,2.8,2.7),240,(0,0,.92)); area((1.5,3,2),210,(0,0,.92))
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(.16,.16,.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value=.30
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8
s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; s.camera=cam; cam.data.type='ORTHO'
def render(name,loc,target,ortho,res):
    cam.location=loc; cam.data.ortho_scale=ortho
    cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res
    s.render.filepath=os.path.join(OUT,name); bpy.ops.render.render(write_still=True); print("RENDERED",name)
for name,loc in {"1_front":(0,-6,.92),"2_back":(0,6,.92),"3_left":(6,0,.92),"4_right":(-6,0,.92)}.items():
    render(f"view_{name}.png",loc,(0,0,.92),2.0,(560,840))
render("view_head_front.png",(0,-6,1.56),(0,0,1.56),.44,(700,700))
print("DONE")
