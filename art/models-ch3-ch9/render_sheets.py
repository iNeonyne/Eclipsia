import bpy, json, math, os, sys
from mathutils import Vector
OUT=os.path.dirname(os.path.abspath(__file__))
report=json.load(open(os.path.join(OUT,"build_report.json")))
def sheet(rows,path,cols):
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    for coll in (bpy.data.meshes,bpy.data.materials,bpy.data.images,bpy.data.curves):
        for b in list(coll):
            if b.users==0: coll.remove(b)
    cell=6.6; nrows=math.ceil(len(rows)/cols)
    for i,r in enumerate(rows):
        col,row=i%cols,i//cols
        x=(col-(cols-1)/2)*cell; y=((nrows-1)/2-row)*cell
        before=set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(OUT,r["chapter"],r["name"]+".glb"))
        new=[o for o in set(bpy.data.objects)-before]
        for o in new:
            if o.name.startswith("COL_"): o.hide_render=True
        roots=[o for o in new if o.parent is None]
        dims=r["dims_m"]; s=4.3/max(dims[0],dims[1],dims[2]*1.12)
        bpy.ops.object.empty_add(location=(x,y,0)); holder=bpy.context.object
        holder.scale=(s,s,s)
        for o in roots: o.parent=holder
        label=r["name"].replace("ch3_","").replace("ch9_","").replace("_"," ")+f"\n{dims[0]}x{dims[1]}x{dims[2]}m {r['tris_lod0']}t"
        bpy.ops.object.text_add(location=(x-2.35,y-3.15,0.02),rotation=(math.radians(54.736),0,math.radians(45)))
        t=bpy.context.object; t.data.body=label; t.data.size=0.2; t.data.align_x='LEFT'
        m=bpy.data.materials.new("label"); m.use_nodes=True
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.07,0.08,0.11,1)
        t.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=90,location=(0,0,-0.02))
    g=bpy.context.object; gm=bpy.data.materials.new("ground"); gm.use_nodes=True
    gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.56,0.61,0.52,1)
    g.data.materials.append(gm)
    bpy.ops.object.light_add(type='SUN',location=(8,-5,12),rotation=(math.radians(50),0,math.radians(35)))
    bpy.context.object.data.energy=3.4
    w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
    w.node_tree.nodes["Background"].inputs[0].default_value=(0.76,0.83,0.9,1)
    w.node_tree.nodes["Background"].inputs[1].default_value=0.75
    # camera pitch -35.264 yaw 45 (iso contract)
    bpy.ops.object.camera_add(location=(18,-18,18))
    cam=bpy.context.object; bpy.context.scene.camera=cam
    direction=Vector((0,0,0.4))-cam.location
    cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
    cam.data.type='ORTHO'; cam.data.ortho_scale=cols*cell*1.14
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=4
    sc.cycles.device='CPU'; sc.cycles.use_denoising=False; sc.cycles.max_bounces=2
    sc.render.resolution_x=1800
    sc.render.resolution_y=int(1800*nrows/cols*0.92)
    sc.render.filepath=path; sc.view_settings.view_transform='Standard'
    bpy.ops.render.render(write_still=True); print("SHEET",path)
only=sys.argv[sys.argv.index("--")+1] if "--" in sys.argv else None
if only in (None,"ch3"): sheet([r for r in report if r["chapter"]=="ch3"],os.path.join(OUT,"contact_ch3.png"),4)
if only in (None,"ch9"): sheet([r for r in report if r["chapter"]=="ch9"],os.path.join(OUT,"contact_ch9.png"),5)
if only in (None,"all"): sheet(report,os.path.join(OUT,"contact_sheet.png"),6)
