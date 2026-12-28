import bpy,os,math
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v4.blend'))
# gameplay density: decimate heavy meshes, keep shards/face/gems intact
for o in bpy.data.objects:
    if o.type!='MESH': continue
    if o.name.startswith('Elyra_Shard') or o.name=='Face': continue
    ratio=.45 if o.name in ('Hair001','Body') else .55
    m=o.modifiers.new('GameplayDecimate','DECIMATE'); m.ratio=ratio
    try: m.use_collapse_triangulate=True
    except Exception: pass
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_gameplay.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'elyra_gameplay.glb'),export_format='GLB',
 export_animations=True,export_animation_mode='ACTIONS',export_skins=True,export_yup=True,export_apply=True)
# iso render
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=8
sc.render.resolution_x=640; sc.render.resolution_y=820
cd=bpy.data.cameras.new('iso'); cd.type='ORTHO'; cd.ortho_scale=2.3
co=bpy.data.objects.new('iso',cd); sc.collection.objects.link(co); co.location=(3.1,3.1,2.3)
co.rotation_euler=(Vector((0,0,.95))-Vector((3.1,3.1,2.3))).to_track_quat('-Z','Y').to_euler(); sc.camera=co
sc.render.filepath=os.path.join(BASE,'elyra_gameplay_preview_iso.png'); bpy.ops.render.render(write_still=True)
print('GAMEPLAY_DONE')
