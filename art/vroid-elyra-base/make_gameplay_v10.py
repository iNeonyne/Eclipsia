import bpy,os
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v10_textured.blend'))
for o in bpy.data.objects:
 if o.type!='MESH' or o.name.startswith('Elyra_Shard') or o.name=='Face':continue
 m=o.modifiers.new('GameplayDecimate','DECIMATE');m.ratio=.45 if o.name in ('Hair001','Body') else .55
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];arm.animation_data.action=bpy.data.actions['idle'];bpy.context.scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_v10_gameplay.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'elyra_v10_gameplay.glb'),export_format='GLB',export_animations=True,export_animation_mode='ACTIONS',export_skins=True,export_yup=True,export_apply=True)
print('V10_GAMEPLAY_DONE')
