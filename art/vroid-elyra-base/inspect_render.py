import bpy, os, math, sys
from mathutils import Vector
base=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
for name,file in [('base_female','downloads/Base_Female.vrm'),('darkness','downloads/Darkness_Shibu.vrm')]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(base,file))
    print('MODEL',name)
    for o in bpy.data.objects:
        print(' OBJ',o.name,o.type,'parent',o.parent.name if o.parent else '', 'verts',len(o.data.vertices) if o.type=='MESH' else '', 'mats',[m.name if m else None for m in o.data.materials] if o.type=='MESH' else '')
        if o.type=='ARMATURE': print('  BONES',len(o.data.bones),[b.name for b in o.data.bones])
    for o in list(bpy.data.objects):
        if o.name=='Icosphere': bpy.data.objects.remove(o,do_unlink=True)
    # bounds
    pts=[]
    for o in bpy.data.objects:
        if o.type=='MESH': pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
    print(' BOUNDS',tuple(mn),tuple(mx),'size',tuple(mx-mn))
    sc=bpy.context.scene; sc.render.engine='CYCLES'
    sc.cycles.samples=16; sc.cycles.device='CPU'; sc.render.resolution_x=700; sc.render.resolution_y=900; sc.render.film_transparent=False
    world=bpy.data.worlds.new('W'); sc.world=world; world.use_nodes=True; world.node_tree.nodes['Background'].inputs[0].default_value=(0.75,0.78,0.85,1); world.node_tree.nodes['Background'].inputs[1].default_value=1.0
    # sun
    ld=bpy.data.lights.new('sun','SUN'); ld.energy=3; lo=bpy.data.objects.new('sun',ld); sc.collection.objects.link(lo); lo.rotation_euler=(math.radians(50),0,math.radians(35))
    center=(mn+mx)/2
    for view,loc in [('front',(center.x,center.y-4.2,center.z)),('iso',(center.x+2.8,center.y-2.8,center.z+1.2)),('back',(center.x,center.y+4.2,center.z))]:
        cd=bpy.data.cameras.new(view); cd.type='ORTHO'; cd.ortho_scale=2.1
        co=bpy.data.objects.new(view,cd); sc.collection.objects.link(co); co.location=loc
        direction=center-Vector(loc); co.rotation_euler=direction.to_track_quat('-Z','Y').to_euler(); sc.camera=co
        sc.render.filepath=os.path.join(base,f'preview_{name}_{view}.png'); bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(base,f'{name}_imported.blend'))
print('DONE')
