#!/usr/bin/env python3
"""Integrate Elyra VRoid parallel lanes into one candidate GLB + previews.
Lanes read-only; output only integrated/. Blender headless."""
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
from mathutils.kdtree import KDTree

BASE = os.path.expanduser("~/workspace/your_files/elyra-vroid-parallel")
OUT = os.path.join(BASE, "integrated")
TEX = os.path.join(BASE, "textures")

bpy.ops.wm.read_factory_settings(use_empty=True)

def import_glb(rel):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(BASE, rel))
    return [o for o in bpy.data.objects if o not in before]

rig_objs = import_glb("rig/elyra_base_rig_candidate.glb")
arm = next(o for o in rig_objs if o.type == 'ARMATURE')
body = next(o for o in rig_objs if o.name.startswith("Body"))
face = next(o for o in rig_objs if o.name.startswith("Face"))
print("ARM", arm.name, "bones", len(arm.data.bones), [b.name for b in arm.data.bones])
print("ACTIONS", [a.name for a in bpy.data.actions])
for o in rig_objs:
    print("RIGOBJ", o.name, o.type, "parent", o.parent.name if o.parent else None,
          "loc", tuple(round(v,3) for v in o.location), "scale", tuple(o.scale))
    if o.type=='MESH':
        print("  mats", [m.name if m else None for m in o.data.materials], "verts", len(o.data.vertices))

# --- strip base outfit/hairback faces from Body (keep skin only) ---
kill_tokens = ("Tops", "Tie", "Bottoms", "Shoes", "HairBack")
bm = bmesh.new(); bm.from_mesh(body.data)
mats = [m.name if m else "" for m in body.data.materials]
faces = [f for f in bm.faces if any(t in mats[f.material_index] for t in kill_tokens)]
print("BODY strip faces", len(faces), "of", len(bm.faces))
bmesh.ops.delete(bm, geom=faces, context='FACES')
bm.to_mesh(body.data); bm.free()
body.data.materials.clear()
# remove skin feet (boots cover them; toes poked out in preview v1)
bm = bmesh.new(); bm.from_mesh(body.data)
feet = [f for f in bm.faces if f.calc_center_median().z < 0.13 and abs(f.calc_center_median().x) < 0.12]
print("BODY strip foot faces", len(feet))
bmesh.ops.delete(bm, geom=feet, context='FACES'); bm.to_mesh(body.data); bm.free()

BONE_RENAME = {}
for side, suf in (("Left",".L"),("Right",".R")):
    for old,new in [("Shoulder","Shoulder"),("UpperArm","UpperArm"),("LowerArm","Forearm"),
                    ("Hand","Hand"),("UpperLeg","Thigh"),("LowerLeg","Shin"),
                    ("Foot","Foot"),("Toes","Toes"),("Eye","Eye")]:
        BONE_RENAME[side+old] = new+suf
for b in arm.data.bones:
    if b.name in BONE_RENAME: b.name = BONE_RENAME[b.name]
for o in (body, face):
    for g in o.vertex_groups:
        if g.name in BONE_RENAME: g.name = BONE_RENAME[g.name]
print("BONES renamed", [b.name for b in arm.data.bones])

cloth_objs = [o for o in import_glb("clothing/elyra_clothing_all.glb") if o.type=='MESH']
hair_objs  = [o for o in import_glb("hair/elyra_hair.glb") if o.type=='MESH']
prop_objs  = [o for o in import_glb("props/elyra_props.glb") if o.type=='MESH']
print("cloth", len(cloth_objs), "hair", [o.name for o in hair_objs], "props", [o.name for o in prop_objs])

# props front +Z glTF -> rotate 180 about Blender Z (up) to match front +Y
rot = Matrix.Rotation(math.pi, 4, 'Z')
for o in prop_objs:
    o.matrix_world = rot @ o.matrix_world
bpy.context.view_layer.update()

# ---------------- materials ----------------
def make_mat(name, tex=None, bump=None, emissive_tex=None, base=(1,1,1,1),
             rough=0.6, metal=0.0, emis=(0,0,0,1), emis_str=0.0, double=False, repeat=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    m.use_backface_culling = not double
    nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = base
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    if emis_str:
        bsdf.inputs["Emission Color"].default_value = emis
        bsdf.inputs["Emission Strength"].default_value = emis_str
    def img_node(path, srgb=True):
        n = nt.nodes.new("ShaderNodeTexImage")
        n.image = bpy.data.images.load(path)
        if not srgb: n.image.colorspace_settings.name = 'Non-Color'
        return n
    if tex:
        n = img_node(os.path.join(TEX, tex))
        if repeat != 1.0:
            tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
            mp.inputs["Scale"].default_value = (repeat, repeat, 1)
            nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
            nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
        nt.links.new(n.outputs["Color"], bsdf.inputs["Base Color"])
    if bump:
        n = img_node(os.path.join(TEX, bump), srgb=False)
        b = nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.35
        b.inputs["Distance"].default_value = 0.02
        nt.links.new(n.outputs["Color"], b.inputs["Height"])
        nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])
    if emissive_tex:
        n = img_node(os.path.join(TEX, emissive_tex))
        nt.links.new(n.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emis_str or 1.0
    return m

M = {
 'skin':   make_mat("mat_elyra_skin", "tex_elyra_skin_1024.png", "tex_elyra_skin_1024_bump.png", rough=0.55),
 'cloak':  make_mat("mat_elyra_cloak", "tex_elyra_cloak_weave_stars_1024.png", "tex_elyra_cloak_weave_stars_1024_bump.png", rough=0.82, double=True),
 'scarf':  make_mat("mat_elyra_scarf_lining", "tex_elyra_scarf_lining_purple_1024.png", "tex_elyra_scarf_lining_purple_1024_bump.png", rough=0.82, double=True),
 'armour': make_mat("mat_elyra_armour", "tex_elyra_armour_gold_filigree_1024.png", "tex_elyra_armour_gold_filigree_1024_bump.png", rough=0.38, metal=0.25 ),
 'gold':   make_mat("mat_elyra_gold_trim", "tex_elyra_brushed_gold_runes_1024.png", "tex_elyra_brushed_gold_runes_1024_bump.png", rough=0.32, metal=0.9),
 'gem':    make_mat("mat_elyra_red_gem", "tex_elyra_gem_red_facets_1024.png", None,
                    "tex_elyra_gem_red_facets_1024_emissive.png", rough=0.15, emis_str=0.7),
 'hair':   make_mat("mat_elyra_hair", "tex_elyra_hair_silverwhite_strands_1024.png", "tex_elyra_hair_silverwhite_strands_1024_bump.png", rough=0.5, double=True, emis=(0.85,0.88,1.0,1), emis_str=0.16),
 'crystal':make_mat("mat_elyra_crystal_shard", "tex_elyra_crystal_white_facets_1024.png", None,
                    "tex_elyra_crystal_white_facets_1024_emissive.png", rough=0.15, emis_str=1.2),
}
body.data.materials.append(M['skin'])

CLOTH_MAP = {'HaloGold':'gold','GemRed':'gem','ArmourBlack':'armour','CloakBlack':'cloak',
             'BootBlack':'armour','LiningPurple':'scarf','ScarfPurple':'scarf'}
for o in cloth_objs:
    old = [m.name if m else "" for m in o.data.materials]
    o.data.materials.clear()
    for n in old:
        key = next((v for k,v in CLOTH_MAP.items() if n.startswith(k)), 'armour')
        o.data.materials.append(M[key])
for o in cloth_objs:  # armour filigree repeat baked into UVs (no KHR_texture_transform)
    if M['armour'] in list(o.data.materials) and o.data.uv_layers:
        for d in o.data.uv_layers.active.data: d.uv = (d.uv.x*2, d.uv.y*2)
for o in hair_objs:
    o.data.materials.clear(); o.data.materials.append(M['hair'])
for o in prop_objs:
    old = [m.name if m else "" for m in o.data.materials]
    o.data.materials.clear()
    for n in old:
        key = 'gold' if 'Gold' in n else 'gem' if 'Gem' in n else 'crystal'
        o.data.materials.append(M[key])

# face: keep original painted textures, rename zones, red iris swap
FACE_MAP = [('EyeIris','mat_elyra_red_iris'),('EyeWhite','mat_elyra_sclera'),
            ('EyeHighlight','mat_elyra_eye_highlight'),('Eyeline','mat_elyra_eyeline'),
            ('Eyelash','mat_elyra_eyelash'),('Brow','mat_elyra_brow'),
            ('Mouth','mat_elyra_mouth'),('Face_00_SKIN','mat_elyra_face_skin'),
            ('EyeExtra','mat_elyra_eye_extra')]
for m in list(face.data.materials):
    if not m: continue
    for tok, new in FACE_MAP:
        if tok in m.name:
            m.name = new; break
    if m.name == 'mat_elyra_red_iris' and m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE':
                n.image = bpy.data.images.load(os.path.join(BASE, "hair/elyra_eye_iris_red.png"))
        bsdf = next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'), None)
        if bsdf:
            bsdf.inputs["Emission Color"].default_value = (0.45,0.02,0.04,1)
            bsdf.inputs["Emission Strength"].default_value = 0.35
for m in face.data.materials:
    if m: m.use_backface_culling = True
print("FACE mats", [m.name if m else None for m in face.data.materials])

# ---------------- weight transfer (nearest body vertex) ----------------
# body vertex world positions + groups
bw = body.matrix_world
kd = KDTree(len(body.data.vertices))
for i, v in enumerate(body.data.vertices):
    kd.insert(bw @ v.co, i)
kd.balance()
gname = {g.index: g.name for g in body.vertex_groups}
body_weights = []
for v in body.data.vertices:
    body_weights.append([(gname[g.group], g.weight) for g in v.groups if gname[g.group] in arm.data.bones])

def allowed_for(name):
    n = name.lower()
    if 'cloak' in n:  return {'Hips','Spine','Chest','UpperChest','Neck'}
    if 'scarf' in n:  return {'Neck','UpperChest','Chest','Head'}
    if 'boot' in n:   return {'Thigh.L','Thigh.R','Shin.L','Shin.R','Foot.L','Foot.R','Toes.L','Toes.R'}
    if 'armguard' in n or 'upperarmband' in n:
        return {'UpperArm.L','UpperArm.R','Forearm.L','Forearm.R','Hand.L','Hand.R'}
    if 'pauldron' in n: return {'Shoulder.L','Shoulder.R','UpperArm.L','UpperArm.R','UpperChest','Chest'}
    return None  # dress etc: all

def skin_obj(o, rigid_bone=None):
    for g in list(o.vertex_groups): o.vertex_groups.remove(g)
    groups = {}
    def grp(name):
        if name not in groups: groups[name] = o.vertex_groups.new(name=name)
        return groups[name]
    mw = o.matrix_world
    allow = allowed_for(o.name)
    for v in o.data.vertices:
        if rigid_bone:
            grp(rigid_bone).add([v.index], 1.0, 'REPLACE'); continue
        co = mw @ v.co
        _, idx, _ = kd.find(co)
        ws = body_weights[idx]
        if allow is not None:
            ws = [(b,w) for b,w in ws if b in allow]
            if not ws:
                # fallback by height/side
                if 'cloak' in o.name.lower(): fb = 'UpperChest' if co.z>1.0 else 'Hips'
                elif 'scarf' in o.name.lower(): fb = 'Neck'
                elif 'boot' in o.name.lower(): fb = ('Shin' if co.z>0.25 else 'Foot') + ('.L' if co.x>=0 else '.R')
                elif 'pauldron' in o.name.lower(): fb = 'Shoulder' + ('.L' if co.x>=0 else '.R')
                else: fb = 'Forearm' + ('.L' if co.x>=0 else '.R')
                ws = [(fb, 1.0)]
        ws = sorted(ws, key=lambda t:-t[1])[:4]
        tot = sum(w for _,w in ws) or 1.0
        for b,w in ws:
            grp(b).add([v.index], w/tot, 'REPLACE')
    mod = o.modifiers.new("Armature", 'ARMATURE'); mod.object = arm

for o in cloth_objs: skin_obj(o)
for o in hair_objs: skin_obj(o, rigid_bone='Head')

# --- gross-error fix iteration (preview v1): dress torso was inside body skin,
# hair cap/clumps revealed bald dome at back ---
for o in cloth_objs:
    if o.name in ("ArmourDress", "ArmourDressInner"):
        for v in o.data.vertices:
            v.co.x *= 1.26; v.co.y = v.co.y * 1.48 + 0.014
for o in hair_objs:
    for v in o.data.vertices:
        v.co.x *= 1.07
        v.co.y = (v.co.y - 0.028) * 1.07 + 0.020
        v.co.z = (v.co.z - 1.475) * 1.04 + 1.478
for o in cloth_objs:
    n = o.name.lower()
    if 'cloak' in n:  # A-line flare toward hem, concept silhouette
        for v in o.data.vertices:
            t = max(0.0, min(1.0, (1.25 - v.co.z) / 1.1))
            v.co.x *= 1.0 + 0.22 * t
            if v.co.y < 0: v.co.y *= 1.0 + 0.15 * t
    if 'scarf' in n:  # bulkier wrap/tails
        for v in o.data.vertices:
            v.co.x *= 1.10; v.co.y *= 1.12
# hair back-mass ellipsoid (cap shell left bald dome at back in previews)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, location=(0, -0.012, 1.472))
back_mass = bpy.context.active_object; back_mass.name = "elyra_hair_back"
back_mass.scale = (0.128, 0.108, 0.138)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bm = bmesh.new(); bm.from_mesh(back_mass.data)
cut = [f for f in bm.faces if f.calc_center_median().y > 0.028 and f.calc_center_median().z < 1.525]
bmesh.ops.delete(bm, geom=cut, context='FACES'); bm.to_mesh(back_mass.data); bm.free()
back_mass.data.materials.append(M['hair'])
skin_obj(back_mass, rigid_bone='Head')
hair_objs.append(back_mass)
for o in hair_objs:
    if o.name == "elyra_hair_cap":
        bpy.context.view_layer.objects.active = o
        sol = o.modifiers.new("Solidify", 'SOLIDIFY'); sol.thickness = 0.005; sol.offset = 1.0
        bpy.ops.object.modifier_apply(modifier=sol.name)

HERO = ('cloak','scarf','dress','pauldron')
for o in cloth_objs + hair_objs:
    if o in hair_objs or any(k in o.name.lower() for k in HERO):
        bpy.context.view_layer.objects.active = o
        sub = o.modifiers.new("Subdiv", 'SUBSURF'); sub.subdivision_type = 'SIMPLE'; sub.levels = 1
        bpy.ops.object.modifier_apply(modifier=sub.name)
        for pol in o.data.polygons: pol.use_smooth = True
print("HERO subdivided/smoothed")

# props: halo/ears rigid Head; shards unskinned, renamed shard_00..11, add UVs
shards = sorted([o for o in prop_objs if o.name.startswith("Shard")], key=lambda o:o.name)
for o in prop_objs:
    if o in shards: continue
    o.name = {'Halo':'halo','EarUnit_L':'ear_unit_l','EarUnit_R':'ear_unit_r'}.get(o.name, o.name)
    skin_obj(o, rigid_bone='Head')
for i, o in enumerate(shards):
    o.name = f"shard_{i:02d}"
    if not o.data.uv_layers:
        uv = o.data.uv_layers.new(name="UVMap")
        for loop in o.data.loops:
            co = o.data.vertices[loop.vertex_index].co
            uv.data[loop.index].uv = (co.x*4+0.5, co.z*4+0.5)

# rest pose for export/preview: clear pose, no active action on armature
arm.animation_data_clear() if False else None
for pb in arm.pose.bones:
    pb.rotation_mode = 'QUATERNION'
    pb.rotation_quaternion = (1,0,0,0); pb.location = (0,0,0); pb.scale = (1,1,1)
if arm.animation_data:
    arm.animation_data.action = None
    for t in arm.animation_data.nla_tracks: t.mute = True
bpy.context.view_layer.update()

# bbox report
mins = Vector((1e9,)*3); maxs = Vector((-1e9,)*3); tris = 0
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    tris += sum(len(p.vertices)-2 for p in o.data.polygons)
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
print("BBOX min", tuple(round(v,3) for v in mins), "max", tuple(round(v,3) for v in maxs), "tris", tris)
print("OBJECTS", [(o.name,o.type) for o in bpy.data.objects])

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_vroid_integrated.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "elyra_vroid_integrated.glb"),
    export_format='GLB', export_animations=True, export_animation_mode='ACTIONS',
    export_skins=True, export_yup=True, export_apply=False)
print("EXPORTED")

# ---------------- previews (Cycles CPU ortho) ----------------
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 24; scene.cycles.device = 'CPU'; scene.cycles.use_denoising = True
scene.render.resolution_x = 640; scene.render.resolution_y = 820
scene.render.film_transparent = False
world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.32,0.33,0.36,1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.9
for name, loc, energy in [("Key",(2.5,3,3.5),900),("Fill",(-3,2,2),350),("Back",(0,-3,3),500)]:
    ld = bpy.data.lights.new(name,'AREA'); ld.energy = energy; ld.shape='DISK'; ld.size=2.5
    lo = bpy.data.objects.new(name, ld); scene.collection.objects.link(lo); lo.location = loc
    lo.rotation_euler = (Vector((0,0,0.85))-Vector(loc)).to_track_quat('-Z','Y').to_euler()

cam_data = bpy.data.cameras.new("Cam"); cam_data.type='ORTHO'; cam_data.ortho_scale = 2.05
cam = bpy.data.objects.new("Cam", cam_data); scene.collection.objects.link(cam); scene.camera = cam
target = Vector((0,0,0.86))
def shot(name, direction):
    cam.location = target + direction*6
    cam.rotation_euler = (target-cam.location).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)
shot("preview_front.png", Vector((0,1,0.06)).normalized())
shot("preview_back.png", Vector((0,-1,0.06)).normalized())
pitch = math.radians(35.264); yaw = math.radians(45)
shot("preview_iso.png", Vector((math.sin(yaw)*math.cos(pitch), math.cos(yaw)*math.cos(pitch), math.sin(pitch))))
print("DONE")
