import bpy, sys, json, math, os
from mathutils import Vector
argv = sys.argv[sys.argv.index('--')+1:]
glb, outdir, tag = argv[0], argv[1], argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
arms=[o for o in bpy.context.scene.objects if o.type=='ARMATURE']
tris=0
for o in meshes:
    o.data.calc_loop_triangles(); tris+=len(o.data.loop_triangles)
mins=Vector((1e9,)*3); maxs=Vector((-1e9,)*3)
for o in meshes:
    for c in o.bound_box:
        w=o.matrix_world @ Vector(c)
        for i in range(3):
            mins[i]=min(mins[i],w[i]); maxs[i]=max(maxs[i],w[i])
stats=dict(tag=tag, meshes=len(meshes), tris=tris, materials=len(bpy.data.materials),
 images=len(bpy.data.images), armatures=len(arms),
 bones=sum(len(a.data.bones) for a in arms),
 actions=[a.name for a in bpy.data.actions],
 dims=[round(maxs[i]-mins[i],3) for i in range(3)],
 min=[round(v,3) for v in mins], max=[round(v,3) for v in maxs])
with open(os.path.join(outdir, tag+'_stats.json'),'w') as f: json.dump(stats,f,indent=1)
print('STATS', json.dumps(stats))
# normalize view: center, height
center=(mins+maxs)/2; h=max(maxs[2]-mins[2],0.1); w=max(maxs[0]-mins[0],maxs[1]-mins[1])
scene=bpy.context.scene
scene.render.engine='CYCLES'; scene.cycles.samples=24; scene.cycles.device='CPU'
scene.render.resolution_x=700; scene.render.resolution_y=900
scene.render.film_transparent=False
world=bpy.data.worlds.new('W'); scene.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(0.85,0.87,0.9,1)
world.node_tree.nodes['Background'].inputs[1].default_value=0.7
def light(loc,energy):
    d=bpy.data.lights.new('L','SUN'); d.energy=energy
    o=bpy.data.objects.new('L',d); scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=((Vector((center.x,center.y,center.z))-Vector(loc)).to_track_quat('-Z','Y')).to_euler()
light((center.x+4,center.y-4,center.z+6),3.0)
light((center.x-4,center.y+3,center.z+4),1.2)
cam_data=bpy.data.cameras.new('C'); cam=bpy.data.objects.new('C',cam_data)
scene.collection.objects.link(cam); scene.camera=cam
cam_data.type='ORTHO'; cam_data.ortho_scale=max(h,w)*1.12
views={'iso':(1,-1,0.75),'front':(0,-1,0.12),'back':(0,1,0.12)}
for name,dirv in views.items():
    d=Vector(dirv).normalized()*10
    cam.location=(center.x+d.x,center.y+d.y,center.z+d.z)
    cam.rotation_euler=((Vector((center.x,center.y,center.z))-cam.location).to_track_quat('-Z','Y')).to_euler()
    scene.render.filepath=os.path.join(outdir,f'{tag}_{name}.png')
    bpy.ops.render.render(write_still=True)
print('DONE',tag)
