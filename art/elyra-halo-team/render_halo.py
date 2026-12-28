import bpy,os,math
from mathutils import Vector
OUT=os.path.expanduser('~/workspace/your_files/elyra-halo-team')
bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT,'elyra_v5_halo.blend'))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
arm.animation_data.action=bpy.data.actions['idle']; bpy.context.scene.frame_set(1)
for o in bpy.data.objects:
 for m in o.modifiers:
  if m.type=='SUBSURF': m.render_levels=0
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=True
sc.render.resolution_x=540; sc.render.resolution_y=675
w=bpy.data.worlds.new('RW'); sc.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(.72,.76,.84,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.1
ld=bpy.data.lights.new('sun','SUN'); ld.energy=3.2; lo=bpy.data.objects.new('sun',ld); sc.collection.objects.link(lo); lo.rotation_euler=(math.radians(48),0,math.radians(-35))
views=[('face',(.35,1.2,1.62),.62,(0,0,1.58)),('front',(0,4.6,.95),2.25,(0,0,.95)),('iso',(3.1,3.1,2.3),2.35,(0,0,.95)),('back',(0,-4.6,.95),2.25,(0,0,.95))]
for view,loc,scale,tgt in views:
    cd=bpy.data.cameras.new(view); cd.type='ORTHO'; cd.ortho_scale=scale
    co=bpy.data.objects.new(view,cd); sc.collection.objects.link(co); co.location=loc
    co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=co
    sc.render.filepath=os.path.join(OUT,f'elyra_halo_preview_{view}.png'); bpy.ops.render.render(write_still=True); print('SAVED',view,flush=True)
print('HALO_RENDER_DONE')
