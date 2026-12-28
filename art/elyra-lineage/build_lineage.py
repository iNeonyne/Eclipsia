"""Elyra single-lineage candidate: VRoid v9 shape/texture + parallel rig design
+ slick hair v8 + halo-team ribbon halo. Candidate, not final."""
import bpy, os, math
from mathutils import Vector

HOME = os.path.expanduser('~')
BASE = f'{HOME}/workspace/your_files/vroid-elyra-base'
OUT = f'{HOME}/workspace/your_files/elyra-lineage'
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=f'{BASE}/elyra_v9_textured.blend')
arm = bpy.data.objects['Armature']

# --- append slick hair + ribbon halo, delete superseded hair/halo ---
def append_objs(blend, names):
    with bpy.data.libraries.load(blend) as (src, dst):
        dst.objects = [n for n in names if n in src.objects]
    for o in dst.objects:
        bpy.context.scene.collection.objects.link(o)
        for m in o.modifiers:
            if m.type == 'ARMATURE':
                m.object = arm
    return dst.objects

hair = append_objs(f'{BASE}/hair/elyra_hair_v8_slick.blend',
                   ['Elyra_Hair_Slick', 'Elyra_Hair_SlickCap', 'Elyra_Hair_StarClip'])
halo = append_objs(f'{HOME}/workspace/your_files/elyra-halo-team/elyra_v5_halo.blend',
                   ['Elyra_Halo_Gold', 'Elyra_Halo_GoldDark', 'Elyra_Halo_Recess', 'Elyra_Halo_RuneGlow'])
print('APPENDED hair', [o.name for o in hair], 'halo', [o.name for o in halo])
for o in list(bpy.data.objects):
    if o.name == 'Hair001' or o.name.startswith('Elyra_HaloArc') or o.name.startswith('Elyra_HaloSegment'):
        bpy.data.objects.remove(o, do_unlink=True)
# dialogue density/smoothness for slick hair
for o in hair[:2]:
    mod = o.modifiers.new('slick_subdiv', 'SUBSURF'); mod.levels = 1; mod.render_levels = 1

# --- rig: keep/rename map (parallel rig design applied to v9) ---
KEEP = {'Root': 'Root'}
for old, new in [('Hips','Hips'),('Spine','Spine'),('Chest','Chest'),('UpperChest','UpperChest'),
                 ('Neck','Neck'),('Head','Head')]:
    KEEP[f'J_Bip_C_{old}'] = new
for s, S in [('L','Left'),('R','Right')]:
    KEEP[f'J_Adj_{s}_FaceEye'] = f'{S}Eye'
    for part in ['Shoulder','UpperArm','LowerArm','Hand','UpperLeg','LowerLeg','Foot']:
        KEEP[f'J_Bip_{s}_{part}'] = f'{S}{part}'
    KEEP[f'J_Bip_{s}_ToeBase'] = f'{S}Toes'
    KEEP[f'J_Bip_{s}_Thumb1'] = f'{S}Thumb'
    KEEP[f'J_Bip_{s}_Index1'] = f'{S}Index'
    KEEP[f'J_Bip_{s}_Middle1'] = f'{S}FingerGroup'
    for i in range(3):
        KEEP[f'J_Sec_{s}_SkirtBack{i}'] = f'cloak_{s.lower()}_{i}'
        KEEP[f'J_Sec_{s}_SkirtSide{i}'] = f'tasset_{s.lower()}_{i}'
        KEEP[f'J_Sec_{s}_SkirtFront{i}'] = f'skirtfront_{s.lower()}_{i}'
    KEEP[f'J_Sec_{s}_LowerSleeve'] = f'sleeve_{s.lower()}_0'
    KEEP[f'J_Sec_{s}_TipSleeve'] = f'sleeve_{s.lower()}_1'
print('KEEP_BONES', len(KEEP))

# weight remap target for every existing bone: kept ancestor, finger/bust/eye rules
parent = {b.name: (b.parent.name if b.parent else None) for b in arm.data.bones}
def map_bone(name):
    if name in KEEP:
        return KEEP[name]
    for s, S in [('L','Left'),('R','Right')]:
        if name.startswith(f'J_Bip_{s}_Thumb'):
            return f'{S}Thumb'
        if name.startswith(f'J_Bip_{s}_Index'):
            return f'{S}Index'
        if any(name.startswith(f'J_Bip_{s}_{f}') for f in ('Middle','Ring','Little')):
            return f'{S}FingerGroup'
        if name.startswith(f'J_Sec_{s}_Bust'):
            return 'UpperChest'
    if 'FaceEyeSet' in name or name.startswith('HairJoint'):
        return 'Head'
    n = name
    while n and n not in KEEP:
        n = parent.get(n)
    return KEEP[n] if n else 'Hips'

# hair tip weights -> new secondary hair bones (created below)
for o in hair[:2]:
    for gn in ('hair_lock_l_1','hair_lock_r_1','hair_back_1'):
        if o.vertex_groups.get(gn) is None:
            o.vertex_groups.new(name=gn)
    for v in o.data.vertices:
        if v.co.z < 1.58:
            gn = 'hair_back_1' if v.co.y < -0.05 else ('hair_lock_l_1' if v.co.x < 0 else 'hair_lock_r_1')
            o.vertex_groups[gn].add([v.index], 0.45, 'REPLACE')

for o in bpy.data.objects:
    if o.type != 'MESH' or not o.vertex_groups:
        continue
    gn = {g.index: g.name for g in o.vertex_groups}
    per_vert = []
    for v in o.data.vertices:
        acc = {}
        for g in v.groups:
            if g.weight <= 0.0001:
                continue
            gname = gn[g.group]
            tgt = gname if gname.startswith('hair_') else map_bone(gname)
            acc[tgt] = acc.get(tgt, 0.0) + g.weight
        top = sorted(acc.items(), key=lambda kv: -kv[1])[:4]
        tot = sum(w for _, w in top) or 1.0
        per_vert.append([(n, w / tot) for n, w in top] or [('Hips', 1.0)])
    for g in list(o.vertex_groups):
        o.vertex_groups.remove(g)
    groups = {}
    for i, lst in enumerate(per_vert):
        for n, w in lst:
            if n not in groups:
                groups[n] = o.vertex_groups.new(name=n)
            groups[n].add([i], w, 'REPLACE')

# rename/prune bones, add hair secondary + sockets (identical both densities)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
eb = arm.data.edit_bones
for old, new in KEEP.items():
    if old in eb:
        eb[old].name = new
for b in list(eb):
    if b.name not in KEEP.values():
        eb.remove(b)
def add_bone(name, head, tail, parent_name):
    b = eb.new(name); b.head = head; b.tail = tail; b.parent = eb[parent_name]; b.use_connect = False
    return b
head_b = eb['Head']
for nm, x, y in [('hair_lock_l', -0.13, 0.02), ('hair_lock_r', 0.13, 0.02), ('hair_back', 0.0, -0.13)]:
    add_bone(f'{nm}_0', (x, y, 1.62), (x, y, 1.50), 'Head')
    b1 = add_bone(f'{nm}_1', (x, y, 1.50), (x, y, 1.38), f'{nm}_0')
add_bone('socket_halo', (0, -0.03, 1.78), (0, -0.03, 1.86), 'Head')
add_bone('socket_shard_orbit', (0, -0.18, 1.35), (0, -0.26, 1.35), 'UpperChest')
add_bone('socket_back', (0, -0.16, 1.25), (0, -0.24, 1.25), 'UpperChest')
for s, S in [('l','Left'),('r','Right')]:
    hb = eb[f'{S}Hand']
    add_bone(f'socket_hand_{s}', tuple(hb.head), tuple(hb.tail), f'{S}Hand')
bpy.ops.object.mode_set(mode='OBJECT')
print('BONES_FINAL', len(arm.data.bones), [b.name for b in arm.data.bones])

# --- actions: prune/rename channels of idle/walk/dash, rename loops ---
for a in bpy.data.actions:
    for layer in a.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                for fc in list(cb.fcurves):
                    if 'pose.bones["' in fc.data_path:
                        old = fc.data_path.split('"')[1]
                        if old in KEEP:
                            fc.data_path = fc.data_path.replace(f'"{old}"', f'"{KEEP[old]}"')
                        else:
                            cb.fcurves.remove(fc)
for old, new in [('idle','idle_loop'), ('walk','walk_loop')]:
    if old in bpy.data.actions:
        bpy.data.actions[old].name = new
for pb in arm.pose.bones:
    pb.rotation_mode = 'ZXY'
    pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)
for a in list(bpy.data.actions):
    if a.name not in ('idle_loop','walk_loop','dash'):
        bpy.data.actions.remove(a)
print('ACTIONS_KEPT', [(a.name, tuple(a.frame_range)) for a in bpy.data.actions])

# --- new candidate clips (key poses, not final animation) ---
D = math.radians
BASE_POSE = {'LeftUpperArm': (0,0,D(66)), 'RightUpperArm': (0,0,D(-66)),
             'LeftLowerArm': (0,0,D(9)), 'RightLowerArm': (0,0,D(-9))}
def make_clip(name, frames):
    """frames: list of (frame, {bone:(x,y,z)deg}, hips_loc)"""
    act = bpy.data.actions.new(name); act.use_fake_user = True
    arm.animation_data.action = act
    for frame, pose, hips in frames:
        for pb in arm.pose.bones:
            pb.rotation_euler = (0,0,0); pb.location = (0,0,0)
        merged = dict(BASE_POSE); merged.update(pose)
        for bn, e in merged.items():
            arm.pose.bones[bn].rotation_euler = e
        arm.pose.bones['Hips'].location = hips
        for pb in arm.pose.bones:
            pb.keyframe_insert('rotation_euler', frame=frame)
        arm.pose.bones['Hips'].keyframe_insert('location', frame=frame)
    print('CLIP', name, frames[0][0], frames[-1][0])
    return act

run = []
for i, ph in enumerate([0, 1, 2, 3, 4]):
    s = [1, 0, -1, 0, 1][ph]
    run.append((1 + i*6, {
        'Spine': (D(14),0,0), 'Chest': (D(8), D(6*s), 0), 'Head': (D(-10),0,0),
        'LeftUpperLeg': (D(52*s),0,0), 'RightUpperLeg': (D(-52*s),0,0),
        'LeftLowerLeg': (D(-70) if s < 0 else D(-25),0,0),
        'RightLowerLeg': (D(-70) if s > 0 else D(-25),0,0),
        'LeftFoot': (D(-15*s),0,0), 'RightFoot': (D(15*s),0,0),
        'LeftUpperArm': (D(-38*s),0,D(58)), 'RightUpperArm': (D(38*s),0,D(-58)),
        'LeftLowerArm': (D(55),0,D(9)), 'RightLowerArm': (D(55),0,D(-9)),
        'cloak_l_0': (D(-18),0,0), 'cloak_r_0': (D(-18),0,0),
        'cloak_l_1': (D(-14),0,0), 'cloak_r_1': (D(-14),0,0),
    }, (0, 0, -0.04 if ph % 2 else -0.01)))
make_clip('run_loop', run)
make_clip('hurt', [
    (1, {}, (0,0,0)),
    (5, {'Spine': (D(-16),D(18),0), 'Chest': (D(-10),D(14),0), 'Head': (D(-18),D(20),0),
         'LeftUpperArm': (D(-30),0,D(95)), 'RightUpperArm': (D(-20),0,D(-95)),
         'LeftUpperLeg': (D(-12),0,0), 'RightUpperLeg': (D(10),0,0),
         'LeftLowerLeg': (D(-18),0,0)}, (0,-0.03,-0.05)),
    (11, {'Spine': (D(-6),D(7),0), 'Head': (D(-7),D(8),0)}, (0,-0.01,-0.02)),
    (18, {}, (0,0,0))])
make_clip('death', [
    (1, {}, (0,0,0)),
    (10, {'Spine': (D(22),0,0), 'Head': (D(20),0,0),
          'LeftUpperLeg': (D(35),0,0), 'RightUpperLeg': (D(20),0,0),
          'LeftLowerLeg': (D(-80),0,0), 'RightLowerLeg': (D(-65),0,0),
          'LeftUpperArm': (D(25),0,D(40)), 'RightUpperArm': (D(25),0,D(-40))}, (0,0,-0.34)),
    (22, {'Hips': (D(-72),0,0), 'Spine': (D(14),0,0), 'Head': (D(16),D(24),0),
          'LeftUpperLeg': (D(18),0,D(6)), 'RightUpperLeg': (D(8),0,D(-6)),
          'LeftLowerLeg': (D(-14),0,0), 'RightLowerLeg': (D(-22),0,0),
          'LeftUpperArm': (D(35),0,D(115)), 'RightUpperArm': (D(-15),0,D(-30)),
          'cloak_l_0': (D(20),0,0), 'cloak_r_0': (D(20),0,0)}, (0,0.10,-0.78)),
    (36, {'Hips': (D(-78),0,0), 'Spine': (D(10),0,0), 'Head': (D(14),D(30),0),
          'LeftUpperLeg': (D(14),0,D(8)), 'RightUpperLeg': (D(6),0,D(-8)),
          'LeftLowerLeg': (D(-10),0,0), 'RightLowerLeg': (D(-18),0,0),
          'LeftUpperArm': (D(38),0,D(122)), 'RightUpperArm': (D(-18),0,D(-26))}, (0,0.12,-0.82))])
make_clip('talk_loop', [
    (1, {'Head': (0,D(6),0)}, (0,0,0)),
    (12, {'Head': (D(6),D(-8),0), 'Chest': (0,D(-4),0),
          'RightUpperArm': (D(28),0,D(-42)), 'RightLowerArm': (D(48),0,D(-9))}, (0,0,0.005)),
    (24, {'Head': (D(-4),D(10),0), 'Chest': (0,D(4),0),
          'LeftUpperArm': (D(24),0,D(44)), 'LeftLowerArm': (D(52),0,D(9)),
          'RightUpperArm': (D(8),0,D(-58)), 'RightLowerArm': (D(20),0,D(-9))}, (0,0,0)),
    (36, {'Head': (D(7),0,0), 'RightUpperArm': (D(34),0,D(-38)),
          'RightLowerArm': (D(38),0,D(-9))}, (0,0,0.005)),
    (48, {'Head': (0,D(6),0)}, (0,0,0))])
make_clip('dualblades_contact', [
    (1, {'Spine': (0,D(-24),0), 'Chest': (D(6),D(-16),0), 'Head': (0,D(18),0),
         'LeftUpperArm': (D(-42),0,D(118)), 'RightUpperArm': (D(-55),0,D(-118)),
         'LeftLowerArm': (D(35),0,D(9)), 'RightLowerArm': (D(35),0,D(-9)),
         'LeftUpperLeg': (D(26),0,0), 'RightUpperLeg': (D(-30),0,0),
         'LeftLowerLeg': (D(-34),0,0), 'RightLowerLeg': (D(-12),0,0)}, (0,0,-0.07)),
    (8, {'Spine': (D(10),D(20),0), 'Chest': (D(8),D(14),0), 'Head': (0,D(-12),0),
         'LeftUpperArm': (D(72),0,D(52)), 'RightUpperArm': (D(78),0,D(-52)),
         'LeftLowerArm': (D(12),0,D(9)), 'RightLowerArm': (D(12),0,D(-9)),
         'LeftUpperLeg': (D(38),0,0), 'RightUpperLeg': (D(-38),0,0),
         'LeftLowerLeg': (D(-42),0,0), 'RightLowerLeg': (D(-8),0,0),
         'cloak_l_0': (D(-22),0,0), 'cloak_r_0': (D(-22),0,0)}, (0,0.05,-0.10)),
    (13, {'Spine': (D(8),D(16),0), 'LeftUpperArm': (D(66),0,D(58)),
          'RightUpperArm': (D(70),0,D(-58)),
          'LeftUpperLeg': (D(34),0,0), 'RightUpperLeg': (D(-34),0,0),
          'LeftLowerLeg': (D(-38),0,0)}, (0,0.05,-0.09)),
    (24, {}, (0,0,0))])
arm.animation_data.action = bpy.data.actions['idle_loop']
bpy.context.scene.frame_set(1)
for pb in arm.pose.bones:
    pb.rotation_euler = (0,0,0); pb.location = (0,0,0)

# alpha-textured face strips cannot merge into opaque zones: remove geometry,
# lash/brow repaint owed on face texture (candidate limit, documented)
import bmesh
face0 = bpy.data.objects.get('Face')
if face0:
    bad = {i for i, m in enumerate(face0.data.materials)
           if m and any(k in m.name for k in ('Eyeline','Eyelash','Brow','EyeExtra','EyeHighlight'))}
    bm = bmesh.new(); bm.from_mesh(face0.data)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in bad], context='FACES')
    bm.to_mesh(face0.data); bm.free()
    print('FACE_STRIPS_REMOVED', bad)
# --- material zones (8) ---
ZONES = {
 'mat_elyra_skin': ['F00_002_02_Body_00_SKIN'],
 'mat_elyra_face': ['F00_000_00_Face_00_SKIN'],
 'mat_elyra_hair': ['Elyra_Hair_Slick', 'ElyraClean_F00_000_HairBack_00_HAIR',
                    'ElyraClean_F00_000_Hair_00_HAIR_01', 'ElyraClean_F00_000_Hair_00_HAIR_02'],
 'mat_elyra_black': ['Elyra_CloakBlack', 'Elyra_BlackArmor', 'ElyraClean_F00_002_01_Tops_01_CLOTH',
                     'ElyraClean_F00_002_01_Shoes_01_CLOTH',
                     'ElyraFaceDark_F00_000_00_FaceEyeline_00_FACE',
                     'ElyraFaceDark_F00_000_00_FaceEyelash_00_FACE',
                     'ElyraFaceDark_F00_000_00_FaceBrow_00_FACE', 'F00_000_00_FaceMouth_00_FACE',
                     'F00_000_00_EyeExtra_01_EYE'],
 'mat_elyra_purple': ['Elyra_PurpleLiningScarf', 'Elyra_PurpleDeep'],
 'mat_elyra_gold': ['Elyra_Gold', 'Elyra_HaloGold', 'Elyra_HaloGoldDark', 'Elyra_HaloRecess',
                    'Elyra_HaloRuneGlow'],
 'mat_elyra_crystal': ['Elyra_WhiteCrystal', 'Elyra_BoneCeramic', 'F00_000_00_EyeWhite_00_EYE',
                       'F00_000_00_EyeHighlight_00_EYE'],
 'mat_elyra_red': ['ElyraClean_F00_000_00_EyeIris_00_EYE', 'Elyra_RedGem'],
}
zone_of = {}
for zone, mats in ZONES.items():
    rep = next((bpy.data.materials[m] for m in mats if m in bpy.data.materials), None)
    if rep is None:
        rep = bpy.data.materials.new(zone); rep.use_nodes = True
    rep.name = zone
    for m in mats:
        zone_of[m] = rep
    zone_of[zone] = rep
for o in bpy.data.objects:
    if o.type == 'MESH':
        for i, m in enumerate(o.data.materials):
            key = m.name.rsplit('.',1)[0] if m and m.name.rsplit('.',1)[-1].isdigit() else (m.name if m else '')
            if m and key in zone_of:
                o.data.materials[i] = zone_of[key]
            elif m:
                print('UNMAPPED_MAT', o.name, m.name)

# slick hair material was near-black: canon white bob
hm = bpy.data.materials['mat_elyra_hair']
for n in hm.node_tree.nodes:
    if n.type == 'BSDF_PRINCIPLED':
        for link in list(n.inputs['Base Color'].links):
            hm.node_tree.links.remove(link)
        n.inputs['Base Color'].default_value = (0.90, 0.91, 0.95, 1)
        n.inputs['Roughness'].default_value = 0.5
print('HAIR_RECOLOURED_WHITE')

# shards: separate, unskinned, shard_00..11
shards = sorted([o for o in bpy.data.objects if o.name.startswith('Elyra_Shard_')], key=lambda o: o.name)
for i, o in enumerate(shards):
    o.name = f'shard_{i:02d}'
    o.vertex_groups.clear()
    for m in list(o.modifiers):
        o.modifiers.remove(m)
print('SHARDS', len(shards))

# apply non-armature modifiers (except shape-keyed Face), separate by material, join by zone
dg = bpy.context.evaluated_depsgraph_get()
for o in list(bpy.data.objects):
    if o.type != 'MESH' or o.name == 'Face' or o.name.startswith('shard_'):
        continue
    if any(m.type != 'ARMATURE' for m in o.modifiers):
        eo = o.evaluated_get(dg)
        me = bpy.data.meshes.new_from_object(eo)
        old = o.data; o.data = me
        for m in list(o.modifiers):
            if m.type != 'ARMATURE':
                o.modifiers.remove(m)
        if old.users == 0:
            bpy.data.meshes.remove(old)
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o.name not in ('Face',) and not o.name.startswith('shard_') \
            and len(o.data.materials) > 1:
        bpy.ops.object.select_all(action='DESELECT')
        o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.separate(type='MATERIAL')
        bpy.ops.object.mode_set(mode='OBJECT')
for zone in ZONES:
    parts = [o for o in bpy.data.objects if o.type == 'MESH' and o.name != 'Face'
             and not o.name.startswith('shard_') and o.data.materials
             and o.data.materials[0] and o.data.materials[0].name == zone]
    if not parts:
        continue
    bpy.ops.object.select_all(action='DESELECT')
    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    if len(parts) > 1:
        bpy.ops.object.join()
    parts[0].name = 'elyra_' + zone.replace('mat_elyra_', '')
    # single material slot
    while len(parts[0].data.materials) > 1:
        parts[0].data.materials.pop(index=len(parts[0].data.materials) - 1)
face = bpy.data.objects.get('Face')
if face:
    face.name = 'elyra_face_detail'
for m in list(bpy.data.materials):
    if m.users == 0:
        bpy.data.materials.remove(m)
print('MESHES', [(o.name, len(o.data.polygons)) for o in bpy.data.objects if o.type == 'MESH'])
print('MATS_FINAL', [m.name for m in bpy.data.materials])

def export_glb(path):
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', export_apply=True,
                              export_animations=True, export_animation_mode='ACTIONS',
                              export_skins=True, export_morph=True, export_yup=True,
                              export_cameras=False, export_lights=False)
    print('EXPORTED', path, os.path.getsize(path))

bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/elyra_lineage_dialogue.blend')
export_glb(f'{OUT}/elyra_lineage_dialogue.glb')

# --- renders (dialogue, idle frame 1) ---
def bind_action(name, frame=1):
    act = bpy.data.actions[name]
    arm.animation_data.action = act
    if act.slots:
        try: arm.animation_data.action_slot = act.slots[0]
        except Exception as e: print('SLOT_ERR', e)
    bpy.context.scene.frame_set(frame+1)
    bpy.context.scene.frame_set(frame)
    bpy.context.view_layer.update()
    print('POSE', name, frame, 'handL', tuple(round(x,3) for x in (arm.matrix_world @ arm.pose.bones['LeftHand'].head)))
bind_action('walk_loop', 1)  # first bind after clip authoring does not evaluate; cycle once
bind_action('idle_loop', 1)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 4; sc.cycles.device = 'CPU'
sc.render.resolution_x = 512; sc.render.resolution_y = 640
world = bpy.data.worlds.new('RW'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (.72,.76,.84,1)
world.node_tree.nodes['Background'].inputs[1].default_value = 1.1
ld = bpy.data.lights.new('sunR','SUN'); ld.energy = 3.2
lo = bpy.data.objects.new('sunR', ld); sc.collection.objects.link(lo)
lo.rotation_euler = (math.radians(48), 0, math.radians(-35))
views = [('front',(0,4.6,.95),2.3,(0,0,.95)), ('iso',(3.1,3.1,2.3),2.4,(0,0,.95)),
         ('back',(0,-4.6,.95),2.3,(0,0,.95)), ('face',(.3,1.1,1.66),.6,(0,0,1.60))]
for view, loc, scale, tgt in views:
    cd = bpy.data.cameras.new(view); cd.type = 'ORTHO'; cd.ortho_scale = scale
    co = bpy.data.objects.new(view, cd); sc.collection.objects.link(co); co.location = loc
    co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.camera = co; sc.render.filepath = f'{OUT}/preview_{view}.png'
    bpy.ops.render.render(write_still=True)
for clip, fr in [('run_loop',7),('hurt',5),('death',36),('talk_loop',12),('dualblades_contact',8),('walk_loop',8),('dash',8)]:
    bind_action(clip, fr)
    co = bpy.data.objects['iso']; sc.camera = co
    sc.render.filepath = f'{OUT}/pose_{clip}.png'
    bpy.ops.render.render(write_still=True)
bind_action('idle_loop', 1)
print('RENDERS_DONE')
for o in list(bpy.data.objects):
    if o.type in ('CAMERA','LIGHT'):
        bpy.data.objects.remove(o, do_unlink=True)

# --- gameplay density: decimate body zones, face/shards near-intact ---
RATIO = {'elyra_hair': .35, 'elyra_black': .5, 'elyra_purple': .5, 'elyra_gold': .5,
         'elyra_red': .5, 'elyra_crystal': .6, 'elyra_skin': .6}
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name in RATIO:
        mod = o.modifiers.new('gameplay_decimate', 'DECIMATE'); mod.ratio = RATIO[o.name]
dg = bpy.context.evaluated_depsgraph_get()
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o.name in RATIO and o.name != 'elyra_face_detail':
        eo = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(eo)
        old = o.data; o.data = me
        o.modifiers.remove(o.modifiers['gameplay_decimate'])
        if old.users == 0:
            bpy.data.meshes.remove(old)
# face: keep shape keys, exporter applies decimate via export_apply
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/elyra_lineage_gameplay.blend')
export_glb(f'{OUT}/elyra_lineage_gameplay.glb')
print('BUILD_DONE')
