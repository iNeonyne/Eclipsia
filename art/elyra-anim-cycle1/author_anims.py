import bpy, math, os, json
from mathutils import Euler, Vector
OUT = os.path.expanduser("~/workspace/your_files/elyra-anim-cycle1")
arm = bpy.data.objects['Armature']
scene = bpy.context.scene
scene.render.fps = 24
def set_heavy_mods(on):
    for o in bpy.data.objects:
        if o.type=='MESH':
            for m in o.modifiers:
                if m.type in ('DECIMATE','SUBSURF','SOLIDIFY'): m.show_viewport = on
set_heavy_mods(False)  # decimate re-eval per frame is the bottleneck; GLB export_apply=False uses base mesh

# modifier audit (report only)
from collections import Counter
print("MODS", Counter(tuple(m.type for m in o.modifiers) for o in bpy.data.objects if o.type=='MESH'))
print("UNSKINNED", [o.name for o in bpy.data.objects if o.type=='MESH' and not any(m.type=='ARMATURE' for m in o.modifiers)][:90])

B = dict(hips='J_Bip_C_Hips', spine='J_Bip_C_Spine', chest='J_Bip_C_Chest', uchest='J_Bip_C_UpperChest',
 neck='J_Bip_C_Neck', head='J_Bip_C_Head',
 lsh='J_Bip_L_Shoulder', lua='J_Bip_L_UpperArm', lla='J_Bip_L_LowerArm', lh='J_Bip_L_Hand',
 rsh='J_Bip_R_Shoulder', rua='J_Bip_R_UpperArm', rla='J_Bip_R_LowerArm', rh='J_Bip_R_Hand',
 lul='J_Bip_L_UpperLeg', lll='J_Bip_L_LowerLeg', lf='J_Bip_L_Foot', ltoe='J_Bip_L_ToeBase',
 rul='J_Bip_R_UpperLeg', rll='J_Bip_R_LowerLeg', rf='J_Bip_R_Foot', rtoe='J_Bip_R_ToeBase')
# local axes all bones: X right, Y up, Z back. rx+ lean/swing back(torso) fwd(leg); ry yaw; rz: Larm down+, Rarm down-
# arm fwd swing: L ry-, R ry+ ; elbow fwd bend same signs; knee bend rx-; bow fwd rx-
BASE = dict(hips=(0,0,0), spine=(0,0,0), chest=(0,0,0), uchest=(0,0,0), neck=(0,0,0), head=(0,0,0),
 lsh=(0,0,4), lua=(0,-6,66), lla=(0,-14,4), lh=(0,-6,0),
 rsh=(0,0,-4), rua=(0,6,-66), rla=(0,14,-4), rh=(0,6,0),
 lul=(0,0,2), lll=(0,0,0), lf=(0,0,0), ltoe=(0,0,0),
 rul=(0,0,-2), rll=(0,0,0), rf=(0,0,0), rtoe=(0,0,0))
def P(hips_loc=(0,0,0), **kw):
    d = dict(BASE); d.update(kw); return (hips_loc, d)

def apply_pose(pose):
    loc, rots = pose
    for pb in arm.pose.bones:
        pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1,0,0,0); pb.location = (0,0,0)
    for k, e in rots.items():
        arm.pose.bones[B[k]].rotation_quaternion = Euler([math.radians(a) for a in e], 'XYZ').to_quaternion()
    arm.pose.bones[B['hips']].location = loc
    bpy.context.view_layer.update()

def make_clip(name, keys, loop, meta):
    old = bpy.data.actions.get(name)
    if old: bpy.data.actions.remove(old)
    act = bpy.data.actions.new(name)
    arm.animation_data.action = act
    if act.slots: arm.animation_data.action_slot = act.slots[0]
    for frame, pose in keys:
        scene.frame_set(frame); apply_pose(pose)
        for k in B:
            pb = arm.pose.bones[B[k]]
            pb.keyframe_insert('rotation_quaternion', frame=frame)
        arm.pose.bones[B['hips']].keyframe_insert('location', frame=frame)
    act.use_fake_user = True
    act['loop'] = loop; act['fps'] = 24
    for k, v in meta.items(): act[k] = v
    print("CLIP", name, "frames", keys[0][0], keys[-1][0], "loop", loop)
    return act

# ---------- locomotion ----------
idle_keys = [(1, P()), (30, P((0,0.012,0), chest=(-2,0,0), uchest=(-2,0,0), head=(2,4,0),
    lua=(0,-7,64), rua=(0,7,-64), lla=(0,-17,4), rla=(0,17,-4))),
 (60, P())]
def gait(amp, lean, armamp, lift, knee):
    # quarter keys: L fwd / passing / R fwd / passing
    k = []
    for i, ph in enumerate([1,0,-1,0]):
        lf_, rf_ = ph, -ph
        k.append((1+i*4, P((0, lift if ph==0 else -0.01, 0),
            hips=(0, 8*ph, 3*ph), spine=(-lean*0.4, -6*ph, 0), chest=(-lean*0.6, -8*ph, 0), head=(lean*0.5, 4*ph, 0),
            lul=(amp*lf_,0,2), lll=(-knee if lf_<0 else -8,0,0), lf=(-amp*lf_*0.5,0,0),
            rul=(amp*rf_,0,-2), rll=(-knee if rf_<0 else -8,0,0), rf=(-amp*rf_*0.5,0,0),
            lua=(0,-6-armamp*lf_,58), lla=(0,-30-10*lf_,4),
            rua=(0,6+armamp*rf_,-58), rla=(0,30+10*rf_,-4))))
    return k
walk_keys = [(f*30//16 if False else f, p) for f, p in gait(26, 4, 18, 0.015, 32)]
walk_keys = [(1, walk_keys[0][1]), (8, walk_keys[1][1]), (16, walk_keys[2][1]), (23, walk_keys[3][1]), (30, walk_keys[0][1])]
run_keys = gait(52, 14, 38, 0.055, 78) + [(17, gait(52,14,38,0.055,78)[0][1])]
dash_keys = [(1, P()), (4, P((0,-0.09,0.03), hips=(0,0,0), spine=(-16,0,0), chest=(-14,0,0), head=(16,0,0),
    lul=(38,0,2), lll=(-55,0,0), rul=(-30,0,-2), rll=(-70,0,0),
    lua=(0,26,44), lla=(0,-8,4), rua=(0,52,-44), rla=(0,20,-4))),
 (9, P((0,-0.04,-0.02), spine=(-24,-10,0), chest=(-20,-12,0), head=(24,8,0),
    lul=(55,0,2), lll=(-25,0,0), lf=(-20,0,0), rul=(-48,0,-2), rll=(-85,0,0), rf=(30,0,0),
    lua=(0,38,38), lla=(0,-4,4), rua=(0,66,-38), rla=(0,26,-4))),
 (15, P((0,-0.07,0), spine=(-12,6,0), chest=(-10,8,0), head=(12,-4,0),
    lul=(-34,0,2), lll=(-60,0,0), rul=(40,0,-2), rll=(-48,0,0), rf=(-14,0,0),
    lua=(0,-34,52), lla=(0,-24,4), rua=(0,-16,-52), rla=(0,30,-4))),
 (24, P())]

# ---------- dual blades combo (hands conduct, open, no grip; shards = code) ----------
ready = P((0,-0.03,0), hips=(0,10,0), spine=(-6,-8,0), chest=(-6,-10,0), head=(4,8,0),
    lul=(16,0,4), lll=(-20,0,0), lf=(-8,0,0), rul=(-14,0,-4), rll=(-16,0,0), rf=(10,0,0),
    lua=(0,-30,42), lla=(0,-34,10), rua=(0,34,-38), rla=(0,40,-10))
dl1 = [(1, ready),
 (3, P((0,-0.04,0.02), hips=(0,18,0), spine=(-4,-14,0), chest=(-4,-18,0), head=(2,14,0),
    lul=(16,0,4), lll=(-22,0,0), rul=(-14,0,-4), rll=(-18,0,0),
    lua=(0,-20,48), lla=(0,-40,8), rua=(0,-6,-18), rla=(0,58,-16))),          # windup R up-back
 (5, P((0,-0.05,-0.03), hips=(0,-14,0), spine=(-12,12,0), chest=(-12,16,-6), head=(6,-10,0),
    lul=(22,0,4), lll=(-26,0,0), lf=(-10,0,0), rul=(-18,0,-4), rll=(-14,0,0), rf=(14,0,0),
    lua=(0,18,52), lla=(0,-16,6), rua=(0,74,-58), rla=(0,10,-4))),            # CONTACT R diag slash
 (7, P((0,-0.05,-0.02), hips=(0,-18,0), spine=(-10,14,0), chest=(-10,18,-6), head=(6,-12,0),
    lul=(22,0,4), lll=(-26,0,0), rul=(-18,0,-4), rll=(-14,0,0),
    lua=(0,24,50), lla=(0,-12,6), rua=(0,82,-70), rla=(0,4,-2))),             # follow-through hold
 (12, ready)]
dl2 = [(1, dl1[3][1]),
 (3, P((0,-0.04,0), hips=(0,-20,0), spine=(-6,16,0), chest=(-6,20,6), head=(4,-14,0),
    lul=(20,0,4), lll=(-24,0,0), rul=(-16,0,-4), rll=(-16,0,0),
    lua=(0,4,16), lla=(0,-58,16), rua=(0,60,-64), rla=(0,14,-4))),            # windup L up
 (5, P((0,-0.05,-0.03), hips=(0,16,0), spine=(-12,-14,0), chest=(-12,-18,6), head=(6,12,0),
    lul=(14,0,4), lll=(-18,0,0), rul=(-20,0,-4), rll=(-20,0,0), rf=(12,0,0),
    lua=(0,-76,56), lla=(0,-8,4), rua=(0,-22,-50), rla=(0,24,-6))),           # CONTACT L reverse slash
 (7, P((0,-0.05,-0.02), hips=(0,20,0), spine=(-10,-16,0), chest=(-10,-20,6), head=(6,14,0),
    lul=(14,0,4), lll=(-18,0,0), rul=(-20,0,-4), rll=(-20,0,0),
    lua=(0,-84,68), lla=(0,-4,2), rua=(0,-28,-48), rla=(0,28,-6))),
 (12, ready)]
dl3 = [(1, ready),
 (4, P((0,-0.07,0.03), hips=(0,0,0), spine=(-10,0,0), chest=(-10,0,0), head=(8,0,0),
    lul=(24,0,6), lll=(-34,0,0), rul=(24,0,-6), rll=(-34,0,0),
    lua=(0,30,30), lla=(0,-52,20), rua=(0,-30,-30), rla=(0,52,-20))),         # coil, arms crossed-in
 (7, P((0,-0.02,-0.05), hips=(0,0,0), spine=(-16,0,0), chest=(-14,0,0), head=(10,0,0),
    lul=(30,0,4), lll=(-22,0,0), lf=(-12,0,0), rul=(-24,0,-4), rll=(-18,0,0), rf=(16,0,0),
    lua=(0,-108,12), lla=(0,-6,20), rua=(0,108,-48), rla=(0,6,-20))),           # CONTACT both cross X
 (10, P((0,-0.03,-0.04), spine=(-14,0,0), chest=(-12,0,0), head=(10,0,0),
    lul=(28,0,4), lll=(-24,0,0), rul=(-22,0,-4), rll=(-20,0,0),
    lua=(0,-114,20), lla=(0,-4,24), rua=(0,114,-56), rla=(0,4,-24))),           # X hold (ender read)
 (16, ready)]
switch = [(1, ready),
 (3, P((0,-0.02,0), spine=(-4,0,0), chest=(-4,0,0), head=(2,0,0),
    lul=(14,0,4), lll=(-18,0,0), rul=(-12,0,-4), rll=(-16,0,0),
    lua=(0,-16,6), lla=(0,-30,14), rua=(0,16,-6), rla=(0,30,-14))),           # arms sweep up/out, shards burst
 (5, P((0,-0.04,0), spine=(-8,0,0), chest=(-8,0,0), head=(6,0,0),
    lul=(16,0,4), lll=(-20,0,0), rul=(-14,0,-4), rll=(-18,0,0),
    lua=(0,-52,52), lla=(0,-46,30), rua=(0,52,-52), rla=(0,46,-30))),         # cross chest, reassemble
 (8, ready)]
hurt = [(1, ready),
 (2, P((0,-0.02,0.05), hips=(0,-8,4), spine=(14,-8,6), chest=(16,-10,8), head=(20,-6,6),
    lul=(6,0,4), lll=(-14,0,0), rul=(-20,0,-4), rll=(-24,0,0), rf=(16,0,0),
    lua=(0,22,36), lla=(0,-20,10), rua=(0,-30,-30), rla=(0,18,-10))),         # recoil peak (first frame strongest)
 (5, P((0,-0.05,0.03), hips=(0,-4,2), spine=(6,-4,3), chest=(7,-5,4), head=(10,-3,3),
    lul=(10,0,4), lll=(-20,0,0), rul=(-16,0,-4), rll=(-20,0,0),
    lua=(0,4,48), lla=(0,-28,8), rua=(0,-6,-44), rla=(0,30,-8))),
 (10, ready)]
death = [(1, ready),
 (4, P((0,-0.06,0.04), spine=(12,0,4), chest=(14,0,5), head=(18,0,4),
    lul=(8,0,4), lll=(-20,0,0), rul=(-16,0,-4), rll=(-26,0,0),
    lua=(0,18,40), lla=(0,-16,8), rua=(0,-24,-34), rla=(0,16,-8))),
 (12, P((0,-0.34,0.02), hips=(0,0,18), spine=(-14,0,10), chest=(-16,0,12), head=(-6,0,10),
    lul=(52,0,6), lll=(-88,0,0), lf=(30,0,0), rul=(40,0,-6), rll=(-96,0,0), rf=(34,0,0),
    lua=(0,-10,52), lla=(0,-24,6), rua=(0,6,-50), rla=(0,20,-6))),            # knees buckle
 (22, P((0.06,-0.44,0.0), hips=(-44,0,26), spine=(-18,0,8), chest=(-20,0,10), head=(-14,10,8),
    lul=(66,0,8), lll=(-104,0,0), lf=(40,0,0), rul=(52,0,-4), rll=(-112,0,0), rf=(44,0,0),
    lua=(0,-38,30), lla=(0,-30,10), rua=(0,30,-64), rla=(0,12,-4))),          # fallen side/kneel slump
 (36, P((0.06,-0.46,0.0), hips=(-48,0,28), spine=(-20,0,8), chest=(-22,0,10), head=(-16,10,8),
    lul=(68,0,8), lll=(-106,0,0), lf=(42,0,0), rul=(54,0,-4), rll=(-114,0,0), rf=(46,0,0),
    lua=(0,-40,28), lla=(0,-32,10), rua=(0,32,-66), rla=(0,10,-4)))]
talk = [(1, P()),
 (18, P((0,0.006,0), chest=(-2,5,0), head=(-4,10,5), lua=(0,-34,50), lla=(0,-52,8), rua=(0,8,-62), rla=(0,22,-4))),
 (36, P((0,0,0), chest=(-1,-4,0), head=(3,-8,-4), lua=(0,-10,60), lla=(0,-30,6), rua=(0,36,-48), rla=(0,58,-8))),
 (54, P((0,0.006,0), chest=(-3,2,0), head=(-6,4,3), lua=(0,-28,54), lla=(0,-64,10), rua=(0,28,-54), rla=(0,64,-10))),
 (72, P())]
kneel = [(1, P()),
 (14, P((0,-0.20,0.01), spine=(-8,0,0), chest=(-8,0,0), head=(2,0,0),
    lul=(34,0,3), lll=(-58,0,0), lf=(24,0,0), rul=(34,0,-3), rll=(-58,0,0), rf=(24,0,0),
    lua=(0,-18,56), lla=(0,-26,6), rua=(0,18,-56), rla=(0,26,-6))),
 (28, P((0,-0.42,-0.02), spine=(-12,0,0), chest=(-12,0,0), head=(-8,0,0),
    lul=(58,0,3), lll=(-118,0,0), lf=(52,0,0), ltoe=(30,0,0), rul=(58,0,-3), rll=(-118,0,0), rf=(52,0,0), rtoe=(30,0,0),
    lua=(0,-38,44), lla=(0,-58,22), rua=(0,38,-44), rla=(0,58,-22))),         # kneeling, hands together
 (40, P((0,-0.44,-0.02), spine=(-16,0,0), chest=(-16,0,0), head=(-20,0,0), neck=(-10,0,0),
    lul=(60,0,3), lll=(-120,0,0), lf=(54,0,0), ltoe=(32,0,0), rul=(60,0,-3), rll=(-120,0,0), rf=(54,0,0), rtoe=(32,0,0),
    lua=(0,-46,50), lla=(0,-78,26), rua=(0,46,-50), rla=(0,78,-26))),         # bow hold
 (48, P((0,-0.44,-0.02), spine=(-15,0,0), chest=(-15,0,0), head=(-18,0,0), neck=(-9,0,0),
    lul=(60,0,3), lll=(-120,0,0), lf=(54,0,0), ltoe=(32,0,0), rul=(60,0,-3), rll=(-120,0,0), rf=(54,0,0), rtoe=(32,0,0),
    lua=(0,-46,50), lla=(0,-78,26), rua=(0,46,-50), rla=(0,78,-26)))]

CLIPS = [
 ('idle', idle_keys, True, dict(control_return_ms=0)),
 ('walk', walk_keys, True, dict(control_return_ms=0)),
 ('run_loop', run_keys, True, dict(control_return_ms=0, note='in-place; stride~1.5m @0.67s => ~4.5m/s code speed')),
 ('dash', dash_keys, False, dict(control_return_ms=625)),
 ('dual_light_1', dl1, False, dict(startup_ms=167, contact_ms=167, control_return_ms=333)),
 ('dual_light_2', dl2, False, dict(startup_ms=167, contact_ms=167, control_return_ms=333)),
 ('dual_light_3', dl3, False, dict(startup_ms=250, contact_ms=250, control_return_ms=458)),
 ('form_switch', switch, False, dict(contact_ms=167, control_return_ms=250, note='readable f4/167ms, actionable 250ms, settle 333ms')),
 ('hurt', hurt, False, dict(control_return_ms=292)),
 ('death', death, False, dict(control_return_ms=-1)),
 ('talk_loop', talk, True, dict(control_return_ms=0)),
 ('sanctuary_kneel', kneel, False, dict(control_return_ms=-1, note='enter+bow+hold; rise clip separate ticket')),
]
for name, keys, loop, meta in CLIPS: make_clip(name, keys, loop, meta)

arm.animation_data.action = bpy.data.actions['idle']
if bpy.data.actions['idle'].slots: arm.animation_data.action_slot = bpy.data.actions['idle'].slots[0]
# ---------- GLB export ----------
kw = dict(filepath=os.path.join(OUT,'elyra_anim_cycle1.glb'), export_format='GLB',
          export_animations=True, export_skins=True, export_yup=True, export_apply=False)
try:
    bpy.ops.export_scene.gltf(export_animation_mode='ACTIONS', **kw)
except TypeError as e:
    print("EXPORT fallback", e); bpy.ops.export_scene.gltf(**kw)
print("DONE", os.path.getsize(os.path.join(OUT,'elyra_anim_cycle1.glb')), flush=True)
set_heavy_mods(True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'elyra_anim_cycle1.blend'))
set_heavy_mods(False)

# ---------- contact sheet ----------
scene.render.engine = 'BLENDER_WORKBENCH'
try:
    scene.display.shading.light = 'STUDIO'; scene.display.shading.color_type = 'TEXTURE'
    scene.display.shading.show_cavity = True
except Exception as e: print('WB', e)
scene.render.resolution_x, scene.render.resolution_y = 360, 480
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
w = bpy.data.worlds['World'] if bpy.data.worlds else bpy.data.worlds.new('World')
scene.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.16,0.17,0.20,1)
w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
cam = bpy.data.objects.get('AnimCam') or bpy.data.objects.new('AnimCam', bpy.data.cameras.new('AnimCam'))
if cam.name not in scene.collection.objects: scene.collection.objects.link(cam)
scene.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2.3
cam.location = (2.4, 3.4, 1.9)
cam.rotation_euler = (Vector((0,0,0.82)) - cam.location).to_track_quat('-Z','Y').to_euler()
sun = bpy.data.objects.get('AnimSun') or bpy.data.objects.new('AnimSun', bpy.data.lights.new('AnimSun','SUN'))
if sun.name not in scene.collection.objects: scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(50), 0, math.radians(35)); sun.data.energy = 3.0
shots = [('idle',15),('walk',1),('run_loop',1),('run_loop',5),('dash',9),
 ('dual_light_1',5),('dual_light_2',5),('dual_light_3',8),('form_switch',5),('hurt',2),
 ('death',30),('talk_loop',36),('sanctuary_kneel',40)]
os.makedirs(os.path.join(OUT,'shots'), exist_ok=True)
for i,(name,f) in enumerate(shots):
    act = bpy.data.actions[name]; arm.animation_data.action = act
    if act.slots: arm.animation_data.action_slot = act.slots[0]
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT,'shots',f'{i:02d}_{name}_{f}.png')
    bpy.ops.render.render(write_still=True)
    print("SHOT", name, f)
