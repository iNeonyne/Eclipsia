import bpy, math, os
from mathutils import Vector
base=os.path.expanduser("~/workspace/Eclipsia/art/elyra-halo-test/marmor/broken-segmented/detailed")
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(base,"halo_broken_detailed.glb"))
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
print("meshes",len(objs),[o.name for o in objs])
# bounds center
pts=[]
for o in objs:
 for c in o.bound_box: pts.append(o.matrix_world @ Vector(c))
mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
center=(mn+mx)/2; size=mx-mn; print("bounds",mn,mx,size,center)
def mat(name,color,rough=0.45,metal=0.0):
 m=bpy.data.materials.new(name); m.use_nodes=True
 b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*color,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
 return m
grey=mat("Grey",(0.32,0.32,0.32),0.5,0.05)
dark=mat("Wire",(0.08,0.08,0.08),0.6)
for o in objs:
 o.data.materials.clear(); o.data.materials.append(grey)
 # wire copy
 w=o.copy(); w.data=o.data.copy(); bpy.context.collection.objects.link(w)
 w.data.materials.clear(); w.data.materials.append(dark)
 mod=w.modifiers.new("wire","WIREFRAME"); mod.thickness=0.00028; mod.use_replace=True; mod.use_even_offset=False
# world grey like apple-to-apple
world=bpy.data.worlds.new("W"); bpy.context.scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.18,0.18,0.20,1)
world.node_tree.nodes["Background"].inputs[1].default_value=1.0
# 3 lights
for name,loc,energy,size_ in [("Key",(0.4,-0.5,0.6),8,0.4),("Fill",(-0.5,-0.3,0.2),4,0.5),("Rim",(0,0.5,0.5),6,0.4)]:
 ld=bpy.data.lights.new(name,'AREA'); ld.energy=energy; ld.shape='DISK'; ld.size=size_
 lo=bpy.data.objects.new(name,ld); bpy.context.collection.objects.link(lo); lo.location=center+Vector(loc)
 lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
cam_data=bpy.data.cameras.new("Cam"); cam_data.type='ORTHO'; cam_data.ortho_scale=max(size.x,size.y)*1.18; cam_data.clip_end=10
cam=bpy.data.objects.new("Cam",cam_data); bpy.context.collection.objects.link(cam); bpy.context.scene.camera=cam
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.samples=32; scene.cycles.device='CPU'; scene.cycles.use_denoising=True
scene.render.resolution_x=700; scene.render.resolution_y=700; scene.render.film_transparent=False
scene.view_settings.view_transform='Standard'; scene.view_settings.look='None'; scene.view_settings.exposure=0
views={"front":Vector((0,-1,0.18)),"right":Vector((1,0,0.18)),"top":Vector((0,0.001,1)),"iso":Vector((0.7,-0.7,0.65))}
for name,dirv in views.items():
 d=dirv.normalized(); cam.location=center+d*1.2
 cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
 scene.render.filepath=os.path.join(base,f"grey_wire_{name}.png")
 bpy.ops.render.render(write_still=True)
 print("rendered",name)
