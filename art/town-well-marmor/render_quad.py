import bpy,os,sys
from mathutils import Vector
base=os.path.expanduser("~/workspace/Eclipsia/art/town-well-marmor")
mode=sys.argv[sys.argv.index("--")+1]  # grey|textured
bpy.ops.wm.read_factory_settings(use_empty=True)
src="well_grey.glb" if mode=="grey" else "well_game_ready.glb"
bpy.ops.import_scene.gltf(filepath=os.path.join(base,src))
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
if mode=="textured":
 for o in objs:
  if "LOD1" in o.name or "convcolonly" in o.name: o.hide_render=True
 objs=[o for o in objs if not o.hide_render]
pts=[]
for o in objs:
 for c in o.bound_box: pts.append(o.matrix_world@Vector(c))
mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
center=(mn+mx)/2; size=mx-mn; print(mode,"bounds",mn,mx,size)
if mode=="grey":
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
for name,loc,e,s in [("Key",(1.6,-2,2.4),300,1.6),("Fill",(-2,-1.2,0.8),150,2),("Rim",(0,2,2),220,1.6)]:
 ld=bpy.data.lights.new(name,'AREA');ld.energy=e;ld.shape='DISK';ld.size=s
 lo=bpy.data.objects.new(name,ld);bpy.context.collection.objects.link(lo);lo.location=center+Vector(loc)
 lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new("Cam");cd.type='ORTHO';cd.ortho_scale=max(size.x,size.z)*1.15;cd.clip_end=50
cam=bpy.data.objects.new("Cam",cd);bpy.context.collection.objects.link(cam);bpy.context.scene.camera=cam
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=32;sc.cycles.device='CPU';sc.cycles.use_denoising=True
sc.render.resolution_x=700;sc.render.resolution_y=700;sc.view_settings.view_transform='Standard';sc.view_settings.exposure=0
for name,d in {"front":Vector((0,-1,0.18)),"right":Vector((1,0,0.18)),"top":Vector((0,0.001,1)),"iso":Vector((0.7,-0.7,0.65))}.items():
 d=d.normalized();cam.location=center+d*8
 cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
 sc.render.filepath=os.path.join(base,f"{mode}_{name}.png");bpy.ops.render.render(write_still=True);print("rendered",mode,name)
