import bpy, sys, os, math
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:]
mode,inp,outdir,base = argv
os.makedirs(outdir,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=inp)
texdir=os.path.join(outdir,'textures')
def classify_stairs(n):
    n=n.lower()
    if 'moss' in n: return 'moss'
    if any(k in n for k in ('tread','landing','nosing','cap')): return 'warm_stone'
    if '_r' in n or 'cheekfoot_r' in n: return 'teal_block'
    if '_l' in n: return 'grey_block'
    if any(k in n for k in ('riser','backblock','core')): return 'riser_stone'
    return 'dark_stone'
def classify_elyra(o):
    n=o.name.lower()
    if 'eye' in n or 'gem' in n: return 'red_eye'
    if 'shard' in n: return 'crystal'
    if any(k in n for k in ('hair','fringe','sidelock','brow')): return 'white_hair'
    if any(k in n for k in ('scarf','lining','cape_side')): return 'purple'
    if any(k in n for k in ('halo','ear_','gold','trim','ring','belt','collar')): return 'gold'
    if any(k in n for k in ('hand','finger','thumb','upperarm','forearm','elbow','wrist')): return 'mech_dark'
    if any(k in n for k in ('face','skin','nose','chest')): return 'skin'
    mats=[m.name.lower().split('.')[0] for m in o.data.materials if m]
    mapping={'white_hair':'white_hair','hair_shadow':'hair_shadow','skin':'skin','cloak':'cloak','armour_black':'armour_black','armour_soft':'armour_black','mech_dark':'mech_dark','purple':'purple','purple_dark':'purple','gold':'gold','crystal':'crystal','red_eye':'red_eye'}
    for m in mats:
        if m in mapping and m!='cloak': return mapping[m]
    return 'cloak'
mats={}
def get_mat(cls):
    if cls in mats: return mats[cls]
    mat=bpy.data.materials.new(cls+'_textured'); mat.use_nodes=True
    nt=mat.node_tree; bsdf=nt.nodes['Principled BSDF']
    tex=nt.nodes.new('ShaderNodeTexImage')
    tex.image=bpy.data.images.load(os.path.join(texdir,cls+'.png'))
    tex.interpolation='Closest'; tex.extension='REPEAT'
    nt.links.new(tex.outputs['Color'],bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value=0.35 if cls in ('gold','crystal','red_eye') else 0.92
    if 'Metallic' in bsdf.inputs: bsdf.inputs['Metallic'].default_value=0.65 if cls=='gold' else (0.25 if cls in ('mech_dark','armour_black') else 0.0)
    if cls=='crystal' and 'Emission Color' in bsdf.inputs:
        bsdf.inputs['Emission Color'].default_value=(0.5,0.7,1,1); bsdf.inputs['Emission Strength'].default_value=0.35
    if cls=='red_eye' and 'Emission Color' in bsdf.inputs:
        bsdf.inputs['Emission Color'].default_value=(1,0.05,0.08,1); bsdf.inputs['Emission Strength'].default_value=0.6
    mats[cls]=mat; return mat
scale=0.55 if mode=='stairs' else 2.8  # repeats per metre (elyra smaller)
counts={}
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    cls=classify_stairs(o.name) if mode=='stairs' else classify_elyra(o)
    counts[cls]=counts.get(cls,0)+1
    o.data.materials.clear(); o.data.materials.append(get_mat(cls))
    # world-space box-projection UVs
    mesh=o.data
    uv=mesh.uv_layers.active or mesh.uv_layers.new(name='UVMap')
    mw=o.matrix_world
    for poly in mesh.polygons:
        n=(mw.to_3x3() @ poly.normal).normalized()
        ax=max(range(3),key=lambda i:abs(n[i]))
        others=[i for i in range(3) if i!=ax]
        for li in poly.loop_indices:
            v=mw @ mesh.vertices[mesh.loops[li].vertex_index].co
            uv.data[li].uv=(v[others[0]]*scale, v[others[1]]*scale)
print('CLASS_COUNTS',counts)
# scene bounds
pts=[]
for o in bpy.context.scene.objects:
    if o.type=='MESH':
        pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
center=(mn+mx)/2; size=(mx-mn); radius=max(size)*1.15
print('BOUNDS',mn,mx)
# lights/world
world=bpy.data.worlds.new('W'); bpy.context.scene.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(0.92,0.93,0.95,1)
world.node_tree.nodes['Background'].inputs[1].default_value=0.9
sun_data=bpy.data.lights.new('Sun','SUN'); sun_data.energy=3.5; sun_data.angle=0.4
sun=bpy.data.objects.new('Sun',sun_data); bpy.context.scene.collection.objects.link(sun)
sun.rotation_euler=(math.radians(50),math.radians(10),math.radians(-35))
cam_data=bpy.data.cameras.new('Cam'); cam=bpy.data.objects.new('Cam',cam_data); bpy.context.scene.collection.objects.link(cam)
bpy.context.scene.camera=cam; cam_data.type='ORTHO'; cam_data.ortho_scale=max(size.x,size.z)*1.25
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=8; scene.cycles.device='CPU'; scene.cycles.use_denoising=True
scene.render.resolution_x=1000; scene.render.resolution_y=850
scene.render.film_transparent=False
views={'iso':Vector((1,-1,0.75)),'front':Vector((0,-1,0.25)),'right':Vector((1,0,0.25))}
for name,dirv in views.items():
    cam.location=center+dirv.normalized()*radius*3
    direction=center-cam.location
    cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=os.path.join(outdir,f'preview_{name}_textured.png')
    bpy.ops.render.render(write_still=True)
    print('RENDERED',scene.render.filepath)
# remove cam/sun for export cleanliness? keep out via selection
for o in (cam,sun): bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(outdir,base+'_textured.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.join(outdir,base+'_textured.glb'),export_format='GLB',export_apply=True)
try:
    bpy.ops.wm.obj_export(filepath=os.path.join(outdir,base+'_textured.obj'),export_materials=True,export_uv=True,export_normals=True)
except Exception as e: print('OBJ_EXPORT_FAIL',e)
print('DONE')
