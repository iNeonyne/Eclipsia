import bpy, os, math
from mathutils import Vector
YF = os.path.expanduser('~/workspace/your_files')
OUT = os.path.join(YF, 'elyra-merged-cycle1')
bpy.ops.wm.open_mainfile(filepath=os.path.join(YF, 'vroid-elyra-base/elyra_v10_textured.blend'))
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
print('OBJECTS:', sorted(o.name for o in bpy.data.objects if o.type == 'MESH'))
print('ACTIONS:', [a.name for a in bpy.data.actions])

def bbox(o):
    cs = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return [round(min(c[i] for c in cs), 3) for i in range(3)], [round(max(c[i] for c in cs), 3) for i in range(3)]

# --- remove old VRoid hair + old thin halo ---
removed = []
for o in list(bpy.data.objects):
    if o.type == 'MESH' and (o.name == 'Hair001' or 'HairBack' in o.name or o.name.startswith('Elyra_Halo')):
        removed.append(o.name); bpy.data.objects.remove(o, do_unlink=True)
print('REMOVED:', removed)

def import_glb(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before and o.type == 'MESH']
    for o in new: print('IMPORTED', o.name, bbox(o))
    return new

def head_weight(objs):
    for o in objs:
        for vg in list(o.vertex_groups): o.vertex_groups.remove(vg)
        vg = o.vertex_groups.new(name='J_Bip_C_Head')
        vg.add(list(range(len(o.data.vertices))), 1.0, 'REPLACE')
        for m in list(o.modifiers):
            if m.type == 'ARMATURE': o.modifiers.remove(m)
        mod = o.modifiers.new('Armature', 'ARMATURE'); mod.object = arm
        o.parent = None

hair = import_glb(os.path.join(YF, 'vroid-elyra-base/hair/elyra_hair_slick_only.glb'))
head_weight(hair)
halo = import_glb(os.path.join(YF, 'elyra-halo-team/elyra_halo_dialogue.glb'))
for o in halo:  # standalone GLB is origin-centred; place above crown, 30mm behind
    for v in o.data.vertices: v.co.z += 1.88; v.co.y -= 0.03
    o.data.update(); print('HALO_PLACED', o.name, bbox(o))
head_weight(halo)

# --- cheap look fixes (vertex-space, logged) ---
def centroid(o):
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    return sum(vs, Vector()) / len(vs)

def xform(o, fn):
    inv = o.matrix_world.inverted()
    for v in o.data.vertices:
        w = o.matrix_world @ v.co; v.co = inv @ fn(w)
    o.data.update()

fixed = []
for o in list(bpy.data.objects):
    if o.type != 'MESH': continue
    n = o.name
    if 'Scarf' in n:  # chunky slab tails -> narrower
        c = centroid(o); xform(o, lambda w, c=c: Vector((c.x + (w.x-c.x)*(0.58 if 'BackRibbon' in n else 0.84) + (0.15*max(0.0,1.35-w.z) if 'Tail' in n and w.x>0 else -0.15*max(0.0,1.35-w.z) if 'Tail' in n else 0), w.y-0.008, (1.35+(w.z-1.35)*0.88 if 'Tail' in n and w.z<1.35 else w.z)))); fixed.append(n+':scarf-narrow')
    elif 'Pauldron' in n or 'ShoulderOrn' in n:  # coin discs -> smaller ornaments
        c = centroid(o); xform(o, lambda w, c=c: c + (w-c)*0.80); fixed.append(n+':pauldron-shrink')
    elif 'Bone' in n and 'Panel' in n:  # flat bone slab -> fitted
        c = centroid(o); xform(o, lambda w, c=c: Vector((c.x + (w.x-c.x)*0.72, w.y, w.z))); fixed.append(n+':bone-narrow')
    elif 'Cloak' in n and 'Lining' not in n:  # slab -> vertical fold ripple + hem flare
        def fold(w):
            t = max(0.0, (1.35-w.z)/1.35)
            return Vector((w.x*(1+0.05*t*t), w.y + math.sin(w.x*30.0)*0.014*t, w.z))
        xform(o, fold); fixed.append(n+':cloak-fold')
print('FIXED:', fixed)

# shards: bigger, separate unskinned nodes, parallel-lane naming
shards = sorted([o for o in bpy.data.objects if o.type == 'MESH' and 'Shard' in o.name], key=lambda o: o.name)
for i, o in enumerate(shards):
    c = centroid(o); xform(o, lambda w, c=c: c + (w-c)*1.18)
    for m in list(o.modifiers):
        if m.type == 'ARMATURE': o.modifiers.remove(m)
    o.parent = None; o.name = f'shard_{i:02d}'
print('SHARDS:', len(shards))

# --- material tweaks: pale shards/halo read vs concept gold C9A44D, white shards w/ lavender edge ---
def bsdf(name):
    m = bpy.data.materials.get(name)
    return m.node_tree.nodes['Principled BSDF'] if m and m.use_nodes else None
b = bsdf('Elyra_WhiteCrystal')
if b:
    b.inputs['Base Color'].default_value = (0.62, 0.52, 1.0, 1)
    b.inputs['Emission Color'].default_value = (0.45, 0.32, 0.85, 1)
    b.inputs['Emission Strength'].default_value = 0.38
    b.inputs['Roughness'].default_value = 0.12
for name, col, emis, es in [('Elyra_HaloGold', (0.52, 0.34, 0.07, 1), (0.80, 0.46, 0.10, 1), 0.32),
                            ('Elyra_Gold', None, (0.55, 0.34, 0.06, 1), 0.22)]:
    b = bsdf(name)
    if b:
        if col: b.inputs['Base Color'].default_value = col
        b.inputs['Metallic'].default_value = 0.85; b.inputs['Roughness'].default_value = 0.30
        b.inputs['Emission Color'].default_value = emis; b.inputs['Emission Strength'].default_value = es
b = bsdf('Elyra_Hair_Slick')
if b:
    b.inputs['Roughness'].default_value = 0.34
    b.inputs['Base Color'].default_value = (1.3, 1.3, 1.38, 1)  # lift grey vcol to concept white

for o in hair:
    for layer in o.data.color_attributes:
        for d in layer.data:
            d.color = tuple(min(1.0, c*1.45) for c in d.color[:3]) + (d.color[3],)
arm.animation_data.action = bpy.data.actions['idle']
bpy.context.scene.frame_set(1)

def counts(tag):
    dg = bpy.context.evaluated_depsgraph_get(); tris = meshes = 0
    for o in bpy.data.objects:
        if o.type == 'MESH':
            eo = o.evaluated_get(dg); me = eo.to_mesh(); me.calc_loop_triangles()
            tris += len(me.loop_triangles); meshes += 1; eo.to_mesh_clear()
    print(f'COUNTS {tag} tris={tris} meshes={meshes} mats={len(bpy.data.materials)} bones={len(arm.data.bones)}')

counts('dialogue')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'elyra_merged_cycle1.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'elyra_merged_dialogue.glb'), export_format='GLB',
    export_animations=True, export_animation_mode='ACTIONS'  # NLA tracks empty in v10 blend; ACTIONS preserves idle/walk/dash, export_skins=True,
    export_yup=True, export_apply=True, export_cameras=False, export_lights=False)

# --- renders: one pass, mid-grey so white hair/shards + black cloak both read ---
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 16
sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
world = bpy.data.worlds.new('W'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.42, 0.43, 0.46, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 0.9
for name, loc, rot, e in [('Sun', (2.5, 3, 4), (math.radians(48), 0, math.radians(-35)), 3.0),
                          ('Fill', (-3, 2, 2), (math.radians(60), 0, math.radians(40)), 1.2)]:
    ld = bpy.data.lights.new(name, 'SUN'); ld.energy = e
    lo = bpy.data.objects.new(name, ld); sc.collection.objects.link(lo); lo.location = loc; lo.rotation_euler = rot
views = [('front', (0, 4.6, .95), 2.3, (0, 0, .95), (640, 800)),
         ('iso', (3.1, 3.1, 2.3), 2.4, (0, 0, .95), (640, 800)),
         ('back', (0, -4.6, .95), 2.3, (0, 0, .95), (640, 800)),
         ('face', (.35, 1.2, 1.62), .62, (0, 0, 1.58), (640, 640))]
for view, loc, scale, tgt, res in views:
    cd = bpy.data.cameras.new(view); cd.type = 'ORTHO'; cd.ortho_scale = scale
    co = bpy.data.objects.new(view, cd); sc.collection.objects.link(co); co.location = loc
    co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.camera = co; sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.filepath = os.path.join(OUT, f'elyra_merged_preview_{view}.png')
    bpy.ops.render.render(write_still=True)
print('RENDERS_DONE')

# --- gameplay density: swap halo to 808-tri version, decimate like v10 ---
for o in list(bpy.data.objects):
    if o.name.startswith('Elyra_Halo'): bpy.data.objects.remove(o, do_unlink=True)
halo_g = import_glb(os.path.join(YF, 'elyra-halo-team/elyra_halo_gameplay.glb'))
for o in halo_g:
    for v in o.data.vertices: v.co.z += 1.88; v.co.y -= 0.03
    o.data.update()
head_weight(halo_g)
for o in bpy.data.objects:
    if o.type != 'MESH' or o.name.startswith('shard_') or o.name == 'Face' or o.name.startswith('Elyra_Hair') or o.name.startswith('Elyra_Halo'):
        continue
    m = o.modifiers.new('GameplayDecimate', 'DECIMATE')
    m.ratio = 0.45 if o.name == 'Body' else 0.55
counts('gameplay')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'elyra_merged_gameplay.glb'), export_format='GLB',
    export_animations=True, export_animation_mode='ACTIONS'  # NLA tracks empty in v10 blend; ACTIONS preserves idle/walk/dash, export_skins=True,
    export_yup=True, export_apply=True, export_cameras=False, export_lights=False)
print('MERGED_DONE')
