"""Elyra VRoid base -> candidate game rig GLB + test actions. Candidate, not final.
Input read-only Base_Female.vrm. Output in this folder.
Bone reduction: 83 VRM joints -> 31 game bones (see RIG_PLAN.md).
Local pose axes (all VRM rest rotations identity, probed): X pitch
(+ = leg forward / torso lean back), Y swing/twist (L arm + = back,
R arm + = forward), Z side (L arm + = down, R arm - = down).
Blender front = +Y (VRM front -Z glTF). Wrapper rotates 180 if needed.
"""
import bpy, math, os
from mathutils import Vector

OUT = os.path.dirname(os.path.abspath(__file__))
SRC = "/home/hatch/workspace/your_files/vroid-elyra-base/downloads/Base_Female.vrm"

RENAME = {
 'Root':'Root','J_Bip_C_Hips':'Hips','J_Bip_C_Spine':'Spine','J_Bip_C_Chest':'Chest',
 'J_Bip_C_UpperChest':'UpperChest','J_Bip_C_Neck':'Neck','J_Bip_C_Head':'Head',
 'J_Adj_L_FaceEye':'LeftEye','J_Adj_R_FaceEye':'RightEye',
 'J_Bip_L_Shoulder':'LeftShoulder','J_Bip_L_UpperArm':'LeftUpperArm',
 'J_Bip_L_LowerArm':'LeftLowerArm','J_Bip_L_Hand':'LeftHand',
 'J_Bip_R_Shoulder':'RightShoulder','J_Bip_R_UpperArm':'RightUpperArm',
 'J_Bip_R_LowerArm':'RightLowerArm','J_Bip_R_Hand':'RightHand',
 'J_Bip_L_UpperLeg':'LeftUpperLeg','J_Bip_L_LowerLeg':'LeftLowerLeg',
 'J_Bip_L_Foot':'LeftFoot','J_Bip_L_ToeBase':'LeftToes',
 'J_Bip_R_UpperLeg':'RightUpperLeg','J_Bip_R_LowerLeg':'RightLowerLeg',
 'J_Bip_R_Foot':'RightFoot','J_Bip_R_ToeBase':'RightToes',
 'J_Bip_L_Thumb1':'LeftThumb','J_Bip_L_Index1':'LeftIndex','J_Bip_L_Middle1':'LeftFingerGroup',
 'J_Bip_R_Thumb1':'RightThumb','J_Bip_R_Index1':'RightIndex','J_Bip_R_Middle1':'RightFingerGroup',
}
# weights merged into target game bone, bone deleted (no body jiggle: bust;
# skirt follows thigh for base candidate; fingers simplified per playbook 05 s2.3)
MERGE = {}
for s,side in (('L','Left'),('R','Right')):
    MERGE[f'J_Sec_{s}_Bust1']='UpperChest'; MERGE[f'J_Sec_{s}_Bust2']='UpperChest'
    for part in ('SkirtBack','SkirtFront','SkirtSide'):
        MERGE[f'J_Sec_{s}_{part}']=f'{side}UpperLeg'
        MERGE[f'J_Sec_{s}_{part}_end']=f'{side}UpperLeg'
    for f in ('Thumb','Index'):
        MERGE[f'J_Bip_{s}_{f}2']=f'{side}{f}'; MERGE[f'J_Bip_{s}_{f}3']=f'{side}{f}'
        MERGE[f'J_Bip_{s}_{f}3_end']=f'{side}{f}'
    for f in ('Middle','Ring','Little'):
        for i in (1,2,3):
            if not (f=='Middle' and i==1):
                MERGE[f'J_Bip_{s}_{f}{i}']=f'{side}FingerGroup'
        MERGE[f'J_Bip_{s}_{f}3_end']=f'{side}FingerGroup'
    MERGE[f'J_Bip_{s}_ToeBase_end']=f'{side}Toes'

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
arm = [o for o in bpy.data.objects if o.type=='ARMATURE'][0]
for o in list(bpy.data.objects):
    if o.type=='EMPTY' or o.name=='Icosphere':
        bpy.data.objects.remove(o, do_unlink=True)
meshes = [o for o in bpy.data.objects if o.type=='MESH']
print("imported bones", len(arm.data.bones), "meshes", [(m.name,len(m.data.vertices)) for m in meshes])
face = bpy.data.objects['Face']
print("face shape keys", [k.name for k in face.data.shape_keys.key_blocks])

# --- remap vertex groups to game names, merging deleted bones ---
for m in meshes:
    old_names = [g.name for g in m.vertex_groups]
    accum = {}
    for v in m.data.vertices:
        for ge in v.groups:
            src = old_names[ge.group]
            dst = RENAME.get(src) or MERGE.get(src)
            if dst is None:
                print("UNMAPPED GROUP", src); continue
            accum.setdefault(dst, []).append((v.index, ge.weight))
    # combine duplicates per vertex
    for dst, lst in accum.items():
        comb = {}
        for vi,w in lst: comb[vi]=comb.get(vi,0.0)+w
        accum[dst]=list(comb.items())
    m.vertex_groups.clear()
    for dst, lst in accum.items():
        g = m.vertex_groups.new(name=dst)
        for vi,w in lst: g.add([vi], min(w,1.0), 'REPLACE')

# --- prune face shape keys to <=6 live (playbook 02/05 s9); target idx -> key idx+1
KEEP_KEYS = {1:'angry',3:'joy',4:'sorrow',5:'surprised',13:'blink',37:'mouth_a'}
if face.data.shape_keys:
    blocks = list(face.data.shape_keys.key_blocks)
    for i,kb in enumerate(blocks):
        if i==0: continue
        if (i-1) in KEEP_KEYS: kb.name = KEEP_KEYS[i-1]
    for i,kb in enumerate(blocks):
        if i>0 and (i-1) not in KEEP_KEYS:
            face.shape_key_remove(kb)
    print("kept shape keys", [k.name for k in face.data.shape_keys.key_blocks])

# --- rename/delete bones ---
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
for b in list(arm.data.edit_bones):
    if b.name in RENAME: b.name = RENAME[b.name]
for b in list(arm.data.edit_bones):
    if b.name not in RENAME.values():
        arm.data.edit_bones.remove(b)
bpy.ops.object.mode_set(mode='POSE')
print("game bones", len(arm.data.bones), [b.name for b in arm.data.bones])
for pb in arm.pose.bones: pb.rotation_mode='XYZ'

def set_action(a):
    arm.animation_data.action = a
    if hasattr(a, 'slots'):
        if not len(a.slots):
            a.slots.new(id_type='OBJECT', name=arm.name)
        arm.animation_data.action_slot = a.slots[0]

def clear_pose():
    for pb in arm.pose.bones:
        pb.rotation_euler=(0,0,0); pb.location=(0,0,0)

def key_pose(action, frame, pose, hips_loc=(0,0,0)):
    arm.animation_data.action = None  # else depsgraph update overwrites pose
    clear_pose()
    # arms-down base unless overridden
    base = {'LeftUpperArm':(0,0,68),'RightUpperArm':(0,0,-68),
            'LeftShoulder':(0,0,4),'RightShoulder':(0,0,-4),
            'LeftLowerArm':(0,-10,0),'RightLowerArm':(0,10,0)}
    base.update(pose)
    for bn,deg in base.items():
        arm.pose.bones[bn].rotation_euler = tuple(math.radians(d) for d in deg)
    arm.pose.bones['Hips'].location = hips_loc
    set_action(action)
    for pb in arm.pose.bones: pb.keyframe_insert('rotation_euler', frame=frame)
    arm.pose.bones['Hips'].keyframe_insert('location', frame=frame)
    arm.pose.bones['Hips'].keyframe_insert('rotation_euler', frame=frame)

scene = bpy.context.scene
scene.render.fps = 30
if not arm.animation_data: arm.animation_data_create()

def make_action(name):
    a = bpy.data.actions.new(name); a.use_fake_user=True; return a

# idle_loop 60f
a = make_action('idle_loop')
for f,br,sw in ((1,0,0),(30,1,1),(60,0,0)):
    key_pose(a,f,{'Chest':(-2-2*br,0,0),'UpperChest':(-1-br,0,0),'Head':(2+br,3*sw,0),
                  'LeftUpperArm':(0,0,68+2*sw),'RightUpperArm':(0,0,-68-2*sw),
                  'Spine':(0,0,1.5*sw)}, hips_loc=(0,0.008*br,0))
# walk_loop 28f: contact/passing x2, in-place, stride ~0.62m/cycle at 28f/30fps
a = make_action('walk_loop')
walk = [
 (1,  28,-8, -28,-30,  22,-22, 0.0, 3),
 (7,   4,-38, -6,-8,    4,-4,  -0.02, 0),
 (14, -28,-30, 28,-8, -22, 22, 0.0, -3),
 (21,  -6,-8,   4,-38, -4, 4,  -0.02, 0),
 (28,  28,-8, -28,-30,  22,-22, 0.0, 3),
]
for f,lx,lk,rx,rk,lay,ray,bob,roll in walk:
    key_pose(a,f,{'LeftUpperLeg':(lx,0,0),'LeftLowerLeg':(lk,0,0),'LeftFoot':(-lx*0.4,0,0),
                  'RightUpperLeg':(rx,0,0),'RightLowerLeg':(rk,0,0),'RightFoot':(-rx*0.4,0,0),
                  'LeftUpperArm':(0,lay,64),'RightUpperArm':(0,ray,-64),
                  'Spine':(-3,roll*1.2,roll),'Chest':(-2,-roll,0),'Head':(3,0,0),
                  'Hips':(0,roll*1.5,roll)}, hips_loc=(0,bob,0))
# dash 15f: crouch -> burst lean -> hold -> recover (code moves character)
a = make_action('dash')
key_pose(a,1,{'Spine':(-8,0,0),'Chest':(-6,0,0),'Head':(6,0,0),
              'LeftUpperLeg':(35,0,0),'LeftLowerLeg':(-55,0,0),
              'RightUpperLeg':(10,0,0),'RightLowerLeg':(-45,0,0),
              'LeftUpperArm':(0,-15,55),'RightUpperArm':(0,15,-55)}, hips_loc=(0,-0.13,0))
key_pose(a,4,{'Spine':(-16,0,0),'Chest':(-12,0,0),'UpperChest':(-6,0,0),'Head':(16,0,0),
              'LeftUpperLeg':(48,0,0),'LeftLowerLeg':(-50,0,0),'LeftFoot':(-15,0,0),
              'RightUpperLeg':(-38,0,0),'RightLowerLeg':(-14,0,0),'RightFoot':(25,0,0),
              'LeftUpperArm':(0,38,48),'RightUpperArm':(0,-38,-48),
              'LeftLowerArm':(0,-20,0),'RightLowerArm':(0,20,0)}, hips_loc=(0,-0.06,0))
key_pose(a,10,{'Spine':(-14,0,0),'Chest':(-10,0,0),'Head':(14,0,0),
               'LeftUpperLeg':(30,0,0),'LeftLowerLeg':(-35,0,0),
               'RightUpperLeg':(-30,0,0),'RightLowerLeg':(-25,0,0),
               'LeftUpperArm':(0,30,52),'RightUpperArm':(0,-30,-52)}, hips_loc=(0,-0.04,0))
key_pose(a,15,{'Chest':(-3,0,0),'Head':(3,0,0),
               'LeftUpperLeg':(8,0,0),'LeftLowerLeg':(-12,0,0),
               'RightUpperLeg':(-8,0,0),'RightLowerLeg':(-12,0,0)}, hips_loc=(0,-0.02,0))

print("actions", [(x.name, tuple(round(v) for v in x.frame_range)) for x in bpy.data.actions])

# --- preview renders (workbench, candidate proof only) ---
scene.render.engine='BLENDER_WORKBENCH'
scene.display.shading.light='STUDIO'; scene.display.shading.color_type='TEXTURE'
scene.render.resolution_x=640; scene.render.resolution_y=800
cam_data=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cam_data)
scene.collection.objects.link(cam); scene.camera=cam
cam.location=(1.35,2.45,1.3)
direction=Vector((0,0,0.82))-cam.location
cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
for act_name,frame,out in (('idle_loop',15,'preview_idle.png'),
                           ('walk_loop',1,'preview_walk.png'),
                           ('dash',4,'preview_dash.png')):
    act=bpy.data.actions[act_name]
    set_action(act)
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    print("preview pose",act_name,frame,"LUpperLeg rot",
          tuple(round(math.degrees(v)) for v in arm.pose.bones['LeftUpperLeg'].rotation_euler))
    scene.render.filepath=os.path.join(OUT,out)
    bpy.ops.render.render(write_still=True)
    print("rendered",out)

clear_pose(); scene.frame_set(1)
set_action(bpy.data.actions['idle_loop'])
bpy.ops.object.mode_set(mode='OBJECT')
bpy.data.objects.remove(cam, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'elyra_base_rig_candidate.blend'))

for o in bpy.data.objects: o.select_set(True)
bpy.context.view_layer.objects.active=arm
bpy.ops.export_scene.gltf(
    filepath=os.path.join(OUT,'elyra_base_rig_candidate.glb'),
    export_format='GLB', use_selection=True, export_yup=True,
    export_apply=False, export_animations=True, export_animation_mode='ACTIONS',
    export_reset_pose_bones=True, export_rest_position_armature=True,
    export_def_bones=True, export_leaf_bone=False, export_influence_nb=4,
    export_optimize_animation_size=True, export_force_sampling=True,
    export_draco_mesh_compression_enable=False, export_image_format='AUTO')
print("OK exported", os.path.getsize(os.path.join(OUT,'elyra_base_rig_candidate.glb')))
