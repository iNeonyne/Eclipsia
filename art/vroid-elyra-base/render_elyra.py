import bpy,os,math,sys
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
blend=sys.argv[sys.argv.index('--')+1]; prefix=sys.argv[sys.argv.index('--')+2]
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,blend))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
if 'idle' in bpy.data.actions: arm.animation_data.action=bpy.data.actions['idle']
bpy.context.scene.frame_set(1)
# evaluated tri count
dg=bpy.context.evaluated_depsgraph_get(); tris=0; meshes=0
for o in bpy.data.objects:
    if o.type=='MESH':
        eo=o.evaluated_get(dg); me=eo.to_mesh(); me.calc_loop_triangles(); tris+=len(me.loop_triangles); meshes+=1; eo.to_mesh_clear()
print('TRIS',tris,'MESHES',meshes)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.device='CPU'
sc.render.resolution_x=512;sc.render.resolution_y=656
world=bpy.data.worlds.new('RW');sc.world=world;world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.72,.76,.84,1);world.node_tree.nodes['Background'].inputs[1].default_value=1.1
ld=bpy.data.lights.new('sunR','SUN');ld.energy=3.2;lo=bpy.data.objects.new('sunR',ld);sc.collection.objects.link(lo);lo.rotation_euler=(math.radians(48),0,math.radians(-35))
views=[('front',(0,4.6,.95),2.25,(0,0,.95)),('iso',(3.1,3.1,2.3),2.35,(0,0,.95)),('back',(0,-4.6,.95),2.25,(0,0,.95)),('face',(.35,1.2,1.62),.62,(0,0,1.58)),('side',(4.6,0,.95),2.25,(0,0,.95)),('back34',(-3.1,-3.1,2.3),2.35,(0,0,.95))]
for view,loc,scale,tgt in views:
    cd=bpy.data.cameras.new(view);cd.type='ORTHO';cd.ortho_scale=scale;co=bpy.data.objects.new(view,cd);sc.collection.objects.link(co);co.location=loc
    co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.camera=co
    sc.render.filepath=os.path.join(BASE,f'{prefix}_preview_{view}.png');bpy.ops.render.render(write_still=True)
# clay override
clay=bpy.data.materials.new('Clay');clay.use_nodes=True;clay.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.55,.55,.58,1)
sc.view_layers[0].material_override=clay
world.node_tree.nodes['Background'].inputs[0].default_value=(.85,.85,.88,1)
for view,loc,scale,tgt in views[:2]:
    co=bpy.data.objects[view];sc.camera=co;sc.render.filepath=os.path.join(BASE,f'{prefix}_clay_{view}.png');bpy.ops.render.render(write_still=True)
print('RENDER_DONE',prefix)
