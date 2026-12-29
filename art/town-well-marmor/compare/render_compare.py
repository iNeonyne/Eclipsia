import bpy, os, json
from mathutils import Vector
base=os.path.expanduser("~/workspace/Eclipsia/art/town-well-marmor/compare")
models=[
 ("1_marmor", os.path.expanduser("~/workspace/Eclipsia/art/town-well-marmor/well_grey.glb")),
 ("2_current", os.path.expanduser("~/workspace/Eclipsia/game/assets/models/props/west_prop_well.glb")),
]
stats={}
# first pass bounds to get common ortho scale
all_sizes=[]
for name,path in models:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    pts=[]
    tris=0
    for o in objs:
        for c in o.bound_box: pts.append(o.matrix_world@Vector(c))
        o.data.calc_loop_triangles(); tris+=len(o.data.loop_triangles)
    mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
    size=mx-mn; all_sizes.append(size)
    stats[name]={"meshes":len(objs),"tris":tris,"size":[round(float(x),3) for x in size],"min":[round(float(x),3) for x in mn],"max":[round(float(x),3) for x in mx],"file_bytes":os.path.getsize(path)}
    print(name, stats[name])
common=max(max(s.x,s.z) for s in all_sizes)*1.15
print("COMMON_ORTHO",common)

for name,path in models:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    pts=[]
    for o in objs:
        for c in o.bound_box: pts.append(o.matrix_world@Vector(c))
    mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
    center=(mn+mx)/2; size=mx-mn
    # grey + wire, same as render_quad.py
    def mat(n,c,r=0.5):
        m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value=(*c,1);b.inputs["Roughness"].default_value=r;return m
    grey=mat("Grey",(0.32,0.32,0.32)); dark=mat("Wire",(0.08,0.08,0.08),0.6)
    for o in list(objs):
        o.data.materials.clear();o.data.materials.append(grey)
        w=o.copy();w.data=o.data.copy();bpy.context.collection.objects.link(w)
        w.data.materials.clear();w.data.materials.append(dark)
        mod=w.modifiers.new("wire","WIREFRAME");mod.thickness=0.004;mod.use_replace=True;mod.use_even_offset=True
    world=bpy.data.worlds.new("W");bpy.context.scene.world=world;world.use_nodes=True
    world.node_tree.nodes["Background"].inputs[0].default_value=(0.18,0.18,0.20,1)
    for lname,loc,e,s in [("Key",(1.6,-2,2.4),300,1.6),("Fill",(-2,-1.2,0.8),150,2),("Rim",(0,2,2),220,1.6)]:
        ld=bpy.data.lights.new(lname,'AREA');ld.energy=e;ld.shape='DISK';ld.size=s
        lo=bpy.data.objects.new(lname,ld);bpy.context.collection.objects.link(lo);lo.location=center+Vector(loc)
        lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
    cd=bpy.data.cameras.new("Cam");cd.type='ORTHO';cd.ortho_scale=common;cd.clip_end=50
    cam=bpy.data.objects.new("Cam",cd);bpy.context.collection.objects.link(cam);bpy.context.scene.camera=cam
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=32;sc.cycles.device='CPU';sc.cycles.use_denoising=True
    sc.render.resolution_x=700;sc.render.resolution_y=700;sc.view_settings.view_transform='Standard';sc.view_settings.exposure=0
    for vname,d in {"front":Vector((0,-1,0.18)),"iso":Vector((0.7,-0.7,0.65))}.items():
        d=d.normalized();cam.location=center+d*8
        cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
        sc.render.filepath=os.path.join(base,f"{name}_{vname}.png");bpy.ops.render.render(write_still=True);print("rendered",name,vname)
with open(os.path.join(base,"stats.json"),"w") as f: json.dump(stats,f,indent=2)
