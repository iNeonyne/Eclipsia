#!/usr/bin/env python3
"""Contact sheet: all South LOD0 GLBs, iso ortho (yaw45 pitch-35.264)."""
import bpy, json, math, os
from mathutils import Vector
OUT=os.path.dirname(os.path.abspath(__file__))
report=json.load(open(os.path.join(OUT,"build_report.json")))
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
for coll in (bpy.data.meshes,bpy.data.materials,bpy.data.images,bpy.data.curves):
    for b in list(coll):
        if b.users==0: coll.remove(b)
cols=6; cell=7.9; nrows=math.ceil(len(report)/cols)
for i,r in enumerate(report):
    col,row=i%cols,i//cols
    x=(col-(cols-1)/2)*cell; y=((nrows-1)/2-row)*cell
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(OUT,r["subdir"],r["name"]+".glb"))
    new=[o for o in set(bpy.data.objects)-before]
    for o in new:
        if o.name.startswith("COL_"): o.hide_render=True
    roots=[o for o in new if o.parent is None]
    dims=r["dims_m"]; s=4.7/max(dims[0],dims[1],dims[2]*1.15)
    bpy.ops.object.empty_add(location=(x,y,0)); holder=bpy.context.object; holder.scale=(s,s,s)
    for o in roots: o.parent=holder
    label=r["name"].replace("south_","").replace("_"," ")+f"\n{dims[0]}x{dims[1]}x{dims[2]}m {r['tris_lod0']}t"
    bpy.ops.object.text_add(location=(x-2.7,y-3.55,0.02),rotation=(math.radians(55),0,math.radians(45)))
    t=bpy.context.object; t.data.body=label; t.data.size=0.2; t.data.align_x='LEFT'
    m=bpy.data.materials.new("label"); m.use_nodes=True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.07,0.08,0.11,1)
    t.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=90,location=(0,0,-0.02))
g=bpy.context.object; gm=bpy.data.materials.new("ground"); gm.use_nodes=True
gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.72,0.64,0.5,1)
g.data.materials.append(gm)
bpy.ops.object.light_add(type='SUN',location=(8,-5,12),rotation=(math.radians(50),0,math.radians(35)))
bpy.context.object.data.energy=3.4
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.82,0.85,0.88,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.75
# iso: yaw45, pitch -35.264 -> cam at equal x/-y, height = horiz*tan(35.264)
bpy.ops.object.camera_add(location=(30,-30,30.0))
cam=bpy.context.object; bpy.context.scene.camera=cam
cam.rotation_euler=(Vector((0,0,0.4))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'; cam.data.ortho_scale=cols*cell*1.3
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=4; sc.cycles.device='CPU'
sc.cycles.use_denoising=False; sc.cycles.max_bounces=2
sc.render.resolution_x=2300; sc.render.resolution_y=int(2300*(nrows*cell+2.5)/(cols*cell*1.08))
sc.render.filepath=os.path.join(OUT,"contact_sheet.png"); sc.view_settings.view_transform='Standard'
bpy.ops.render.render(write_still=True)
print("SHEET",sc.render.filepath)
