import bpy, os, math
from mathutils import Vector
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
names = ["west_prop_well","west_prop_market_stall","west_prop_lamp_post",
 "west_prop_fence_straight","west_prop_fence_gate","west_prop_banner",
 "west_prop_route_marker","west_prop_crates_barrels","west_prop_shared_table"]
labels = ["well P13","market stall P17","lamp post P16","fence run P14","fence gate P15",
 "banner pole P5","route marker P10","crates/barrels P18","shared table P23"]
for i,name in enumerate(names):
    col,row = i%3, i//3
    x,y = (col-1)*3.7, (1-row)*3.7
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(OUT,name+".glb"))
    for o in set(bpy.data.objects)-before:
        if o.name.startswith("COL_"):
            o.hide_render = True
        if o.parent is None:
            o.location.x += x; o.location.y += y
    # label
    bpy.ops.object.text_add(location=(x-0.95,y-1.5,0.02), rotation=(math.radians(55),0,math.radians(45)))
    t=bpy.context.object; t.data.body=labels[i]; t.data.size=0.27; t.data.align_x='LEFT'
    m=bpy.data.materials.new("label"); m.use_nodes=True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.08,0.09,0.12,1); t.data.materials.append(m)
# ground
bpy.ops.mesh.primitive_plane_add(size=30, location=(0,0,-0.01))
g=bpy.context.object; gm=bpy.data.materials.new("ground"); gm.use_nodes=True
gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.62,0.66,0.58,1)
g.data.materials.append(gm)
# sun + world
bpy.ops.object.light_add(type='SUN', location=(6,-4,10), rotation=(math.radians(50),0,math.radians(35)))
bpy.context.object.data.energy=3.2
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.78,0.84,0.9,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.7
# iso ortho camera pitch -35.264 yaw 45, front = -Y/+X side
bpy.ops.object.camera_add(location=(14,-14,11.5))
cam=bpy.context.object; bpy.context.scene.camera=cam
direction = Vector((0,0,0.9))-cam.location
cam.rotation_euler = direction.to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'; cam.data.ortho_scale=15.4
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16
sc.cycles.device='CPU'; sc.render.resolution_x=1500; sc.render.resolution_y=1150
sc.render.filepath=os.path.join(OUT,"preview.png")
sc.view_settings.view_transform='Standard'
bpy.ops.render.render(write_still=True)
print("RENDERED", sc.render.filepath)
