import bpy, json, math, os, sys
from mathutils import Vector
OUT=os.path.dirname(os.path.abspath(__file__))
manifest=json.load(open(os.path.join(OUT,"manifest.json")))
only=sys.argv[sys.argv.index("--")+1] if "--" in sys.argv else None
rows=[r for r in manifest if not only or only in r["id"]]
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
for coll in (bpy.data.meshes,bpy.data.materials,bpy.data.images,bpy.data.curves):
    for b in list(coll):
        if b.users==0: coll.remove(b)
cols=6; cell=7.2; nrows=math.ceil(len(rows)/cols)
for i,r in enumerate(rows):
    col,row=i%cols,i//cols
    x=(col-(cols-1)/2)*cell; y=((nrows-1)/2-row)*cell
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(OUT,r["path"]))
    new=[o for o in set(bpy.data.objects)-before]
    for o in new:
        if o.name.startswith("COL_"): o.hide_render=True
    roots=[o for o in new if o.parent is None]
    dims=r["dims_m"]; s=5.2/max(dims[0],dims[1],dims[2]*1.15)
    bpy.ops.object.empty_add(location=(x,y,0)); holder=bpy.context.object; holder.scale=(s,s,s)
    for o in roots: o.parent=holder
    label=r["id"].replace("center_","").replace("_"," ")+f"\n{dims[0]}x{dims[1]}x{dims[2]}m {r['tris']}t"
    bpy.ops.object.text_add(location=(x-2.9,y-3.55,0.02),rotation=(math.radians(55),0,math.radians(45)))
    t=bpy.context.object; t.data.body=label; t.data.size=0.24; t.data.align_x='LEFT'
    m=bpy.data.materials.new("label"); m.use_nodes=True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.95,0.93,0.88,1)
    t.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=90,location=(0,0,-0.02))
g=bpy.context.object; gm=bpy.data.materials.new("ground"); gm.use_nodes=True
gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.16,0.15,0.19,1)
g.data.materials.append(gm)
bpy.ops.object.light_add(type='SUN',location=(10,-6,14),rotation=(math.radians(50),0,math.radians(35)))
bpy.context.object.data.energy=3.6
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.32,0.30,0.40,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.85
bpy.ops.object.camera_add(location=(20,-20,16.35))  # pitch -35.264, yaw 45
cam=bpy.context.object; bpy.context.scene.camera=cam
direction=Vector((0,0,0.6))-cam.location
cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'; cam.data.ortho_scale=cols*cell*1.22
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'
sc.cycles.use_denoising=False; sc.cycles.max_bounces=2
sc.render.resolution_x=2000; sc.render.resolution_y=int(2000*(nrows*cell+1.5)/(cols*cell*1.15))
sc.render.filepath=os.path.join(OUT,"contact_sheet.png" if not only else f"sheet_{only}.png")
sc.view_settings.view_transform='Standard'
bpy.ops.render.render(write_still=True)
print("SHEET",sc.render.filepath)
