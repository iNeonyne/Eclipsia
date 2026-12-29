import bpy, os, json, sys
from mathutils import Vector, Matrix
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT=os.path.join(D,"assembly")
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
# group, file, skip names
SOURCES=[
 ("body","elyra_clean_scarf_halo_stomachfix.glb",set()),
 ("dress","dress/elyra_dress.glb",set()),
 ("boots_gloves","boots-gloves/elyra_boots_gloves.glb",{"base"}),  # duplicate base excluded
 ("daggers_spine","daggers-spine/elyra_daggers_spine.glb",set()),
]
# Fix-loop offsets (metres, Blender Z-up, character faces -Y). Edit + rerun.
OFFSETS={}
# Pass-2 fit fixes (review pass 1): halo sat on crown; skirt side panels hidden
# behind thighs from front vs art flow at sides.
OBJECT_OFFSETS={
 "body__halo":(0,0,0.012),"body__details":(0,0,0.012),
 "body__engraving":(0,0,0.012),"body__glyphs":(0,0,0.012),
 "dress__dress_skirt_left":(-0.018,-0.020,0),
 "dress__dress_lining_left":(-0.018,-0.020,0),
 "dress__dress_skirt_right":(0.018,-0.020,0),
 "dress__dress_lining_right":(0.018,-0.020,0),
}
imported={}
for group,f,skip in SOURCES:
    before=set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(D,f))
    new=[o for o in bpy.context.scene.objects if o not in before and o.type=='MESH']
    keep=[]
    for o in new:
        if o.name.split('.')[0] in skip:
            bpy.data.objects.remove(o,do_unlink=True); continue
        o.name=f"{group}__{o.name}"
        o["elyra_group"]=group
        if group in OFFSETS:
            o.location=Vector(o.location)+Vector(OFFSETS[group])
        if o.name in OBJECT_OFFSETS:
            o.location=Vector(o.location)+Vector(OBJECT_OFFSETS[o.name])
        keep.append(o)
    imported[group]=keep
    print("GROUP",group,len(keep),[o.name for o in keep])

meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
# Pass-3 review fixes: scale-about-point (halo larger for hair clearance, spine
# cores smaller/inset for subtle robo, scarf cowl slimmer), dagger grip lower
# into palm, boots lifted to ground plane.
def scale_about(objs,center,scale):
    c=Vector(center); m=Matrix.Translation(c)@Matrix.Diagonal((*scale,1))@Matrix.Translation(-c)
    for o in objs: o.matrix_world=m@o.matrix_world
scale_about([o for o in meshes if o.name in ("body__halo","body__details","body__engraving","body__glyphs")],(0,0,1.757),(1.07,1.07,1.07))
scale_about([o for o in meshes if "spine_" in o.name],(0,0.10,1.225),(0.82,0.82,0.88))
for o in meshes:
    if "spine_" in o.name: o.location.y-=0.010
    if "dagger_l_" in o.name: o.location.x-=0.008; o.location.z-=0.030
    if "dagger_r_" in o.name: o.location.x+=0.008; o.location.z-=0.030
    if "boot_" in o.name: o.location.z+=0.0015
scale_about([o for o in meshes if o.name=="body__scarf"],(0,0,1.40),(0.90,0.90,1.0))
bpy.context.view_layer.update()
def bbox(objs):
    pts=[]
    for o in objs:
        pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn=[min(p[i] for p in pts) for i in range(3)]; mx=[max(p[i] for p in pts) for i in range(3)]
    return {"min":[round(v,4) for v in mn],"max":[round(v,4) for v in mx],
            "size":[round(mx[i]-mn[i],4) for i in range(3)]}
stats={}
total_tris=0
for g,objs in imported.items():
    tris=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs)
    total_tris+=tris
    stats[g]={"parts":len(objs),"tris":tris,"bbox":bbox(objs),
              "objects":{o.name:{"tris":sum(len(p.vertices)-2 for p in o.data.polygons),"bbox":bbox([o])} for o in objs}}
stats["total"]={"parts":len(meshes),"tris":total_tris,"bbox":bbox(meshes)}
print("STATS",json.dumps(stats))
with open(os.path.join(OUT,"assembly_stats.json"),"w") as fh: json.dump(stats,fh,indent=1)

# Grey shades per group (mesh only, no colour)
def mat(name,rgb):
    m=bpy.data.materials.new(name);m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value=0.85
    wf=m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value=0.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value=(*rgb,1); mix.inputs[2].default_value=(0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"])
    return m
shades={"body":(0.46,0.46,0.48),"dress":(0.13,0.13,0.15),"boots_gloves":(0.19,0.19,0.21),
        "daggers_spine":(0.34,0.34,0.37)}
mats={k:mat("grey_"+k,v) for k,v in shades.items()}
# finer shade split inside body group
sub={"scarf":mat("grey_scarf",(0.24,0.24,0.27)),"halo":mat("grey_halo",(0.42,0.42,0.45)),
     "details":mat("grey_halo",(0.42,0.42,0.45)),"engraving":mat("grey_halo_d",(0.30,0.30,0.33)),
     "glyphs":mat("grey_halo_d",(0.30,0.30,0.33)),"base":mats["body"]}
for o in meshes:
    g=o["elyra_group"]; m=mats[g]
    if g=="body":
        m=sub.get(o.name.split("__",1)[1].split('.')[0],mats[g])
    if "spine_cores" in o.name: m=mat("grey_core",(0.58,0.58,0.61))
    if "dagger" in o.name and "blade" in o.name: m=mat("grey_blade",(0.60,0.60,0.63))
    o.data.materials.clear();o.data.materials.append(m)

# Export clean assembly (no wire duplicates yet)
bpy.ops.object.select_all(action='DESELECT')
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active=meshes[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_assembly.glb"),
    export_format='GLB',use_selection=True,export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_assembly.blend"))
print("EXPORTED")

# Wire is in the grey shader (wireframe node); no duplicate geometry.

center=Vector((0,0,0.92))
def area(name,loc,power):
    bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object
    o.data.energy=power;o.data.size=2.5
    o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),260);area("fill",(-2.4,-2.2,1.3),120)
area("rim",(0,2.8,2.7),240);area("back",(1.5,3,2),210)
w=bpy.data.worlds.new("W");bpy.context.scene.world=w;w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=True
s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
# name, location, ortho_scale, target, res
views={
 "front":((0,-6,0.92),2.0,(0,0,0.92),(560,840)),
 "right":((6,0,0.92),2.0,(0,0,0.92),(560,840)),
 "back":((0,6,0.92),2.0,(0,0,0.92),(560,840)),
 "top":((0,0,6),1.1,(0,0,0),(700,700)),
 "iso":((3.2,-3.2,2.4),2.1,(0,0,0.88),(700,840)),
}
for name,(loc,scale,tgt,res) in views.items():
    cam.location=loc;cam.data.ortho_scale=scale
    cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res
    s.render.filepath=os.path.join(OUT,f"view_{name}.png")
    bpy.ops.render.render(write_still=True);print("RENDERED",name)
print("DONE")
