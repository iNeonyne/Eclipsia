"""Elyra HQ optimize: decimate HQ source -> LOD0/LOD1 game GLB.
Run: blender -b --factory-startup -noaudio --python build_elyra_hq.py -- <lod0|lod1>
Source: your_files/elyra-mc-full-health/elyra_mc_full_health_hq_rigged.blend
Contract (player_proto.gd): one skinned mesh, textures <=1024, feet at origin,
shards NOT baked in (separate shard rig), idle/walk/dash, bone sockets.
"""
import bpy, math, os, sys

LOD = sys.argv[sys.argv.index("--") + 1]
TARGET = 30000 if LOD == "lod0" else 11500  # LOD1 <= 40% of LOD0
TEX_MAX = 1024 if LOD == "lod0" else 512
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "elyra_hq.glb" if LOD == "lod0" else "elyra_hq_lod1.glb")
SRC = os.path.expanduser(
    "~/workspace/your_files/elyra-mc-full-health/elyra_mc_full_health_hq_rigged.blend")
bpy.ops.wm.open_mainfile(filepath=SRC)
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")

# --- drop baked shards (separate rig per canon/player_proto contract) ---
for o in [o for o in bpy.data.objects if o.name.startswith("elyra_shard_")]:
    bpy.data.objects.remove(o, do_unlink=True)

# --- dedupe duplicate texture images (tex_*.png.001) ---
for mat in bpy.data.materials:
    if not mat.node_tree:
        continue
    for n in mat.node_tree.nodes:
        if n.type == "TEX_IMAGE" and n.image and ".001" in n.image.name:
            base = bpy.data.images.get(n.image.name.replace(".001", ""))
            if base:
                n.image = base
for img in list(bpy.data.images):
    if max(img.size) > TEX_MAX:
        s = TEX_MAX / max(img.size)
        img.scale(int(img.size[0] * s), int(img.size[1] * s))

# --- recreate walk/dash (only idle survived in .blend; logic from rig_hq.py) ---
for a in list(bpy.data.actions):
    bpy.data.actions.remove(a)
def key(bone, frame, rot=None, loc=None):
    pb = arm.pose.bones[bone]
    if rot is not None:
        pb.rotation_mode = "XYZ"; pb.rotation_euler = rot
        pb.keyframe_insert("rotation_euler", frame=frame)
    if loc is not None:
        pb.location = loc; pb.keyframe_insert("location", frame=frame)
def make_action(name):
    act = bpy.data.actions.new(name); act.use_fake_user = True
    if not arm.animation_data:
        arm.animation_data_create()
    arm.animation_data.action = act
R = math.radians
make_action("idle")
for f in range(1, 49, 6):
    t = (f - 1) / 48 * 2 * math.pi
    key("chest", f, rot=(R(1.2 * math.sin(t)), 0, 0))
    key("hips", f, loc=(0, 0, 0.006 * math.sin(t)))
    key("head", f, rot=(R(1.5 * math.sin(t + 0.6)), 0, R(2 * math.sin(t * 0.5))))
    key("upper_arm_L", f, rot=(R(2.5 * math.sin(t)), 0, R(1.5 * math.sin(t))))
    key("upper_arm_R", f, rot=(R(2.5 * math.sin(t + math.pi)), 0, R(-1.5 * math.sin(t))))
    key("cloak", f, rot=(R(2 * math.sin(t + 1.0)), 0, R(1.5 * math.sin(t))))
    key("scarf_L", f, rot=(R(4 * math.sin(t + 0.8)), 0, R(3 * math.sin(t))))
    key("scarf_R", f, rot=(R(4 * math.sin(t + 2.0)), 0, R(-3 * math.sin(t + 1))))
make_action("walk")
for f in range(1, 33, 4):
    t = (f - 1) / 32 * 2 * math.pi
    key("hips", f, loc=(0, 0, 0.02 * abs(math.sin(t))), rot=(0, R(4 * math.sin(t)), 0))
    key("chest", f, rot=(R(4), R(-5 * math.sin(t)), 0))
    key("thigh_L", f, rot=(R(26 * math.sin(t)), 0, 0))
    key("thigh_R", f, rot=(R(26 * math.sin(t + math.pi)), 0, 0))
    key("shin_L", f, rot=(R(-18 * max(0, math.sin(t - 0.7))), 0, 0))
    key("shin_R", f, rot=(R(-18 * max(0, math.sin(t + math.pi - 0.7))), 0, 0))
    key("upper_arm_L", f, rot=(R(18 * math.sin(t + math.pi)), 0, R(3)))
    key("upper_arm_R", f, rot=(R(18 * math.sin(t)), 0, R(-3)))
    key("forearm_L", f, rot=(R(-12 - 6 * math.sin(t)), 0, 0))
    key("forearm_R", f, rot=(R(-12 + 6 * math.sin(t)), 0, 0))
    key("cloak", f, rot=(R(7 + 3 * math.sin(t * 2)), 0, R(2 * math.sin(t))))
    key("scarf_L", f, rot=(R(10 + 5 * math.sin(t * 2 + 1)), 0, R(4 * math.sin(t))))
make_action("dash")
for f, lean, flare in [(1, 0, 0), (5, 16, 14), (10, 20, 20), (18, 0, 0)]:
    key("chest", f, rot=(R(lean), 0, 0))
    key("hips", f, loc=(0, -0.03 * lean / 20, -0.02 * lean / 20))
    key("cloak", f, rot=(R(flare), 0, 0))
    key("scarf_L", f, rot=(R(flare * 1.4), 0, R(6 * flare / 20)))
    key("upper_arm_L", f, rot=(R(-lean * 1.6), 0, R(8 * lean / 20)))
    key("upper_arm_R", f, rot=(R(-lean * 1.6), 0, R(-8 * lean / 20)))
    key("thigh_L", f, rot=(R(lean * 1.8), 0, 0))
    key("thigh_R", f, rot=(R(-lean * 1.4), 0, 0))
arm.animation_data.action = bpy.data.actions["idle"]
for pb in arm.pose.bones:  # rest pose for decimate/join
    pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)
bpy.context.scene.frame_set(1)

# --- decimate: per-object ratio, silhouette/detail protected, iterate to target ---
PROTECT = ("hair", "cloak", "head", "torso", "dress", "scarf", "halo", "eye",
           "lash", "brow", "mouth", "nose", "ear", "filigree", "crystal", "pauldron")
meshes = [o for o in bpy.data.objects if o.type == "MESH"]
def tris_of(o, dg):
    me = o.evaluated_get(dg).to_mesh()
    return sum(len(p.vertices) - 2 for p in me.polygons)
dg = bpy.context.evaluated_depsgraph_get()
base = {o.name: tris_of(o, dg) for o in meshes}
mods = {}
for o in meshes:
    m = o.modifiers.new("dec", "DECIMATE")
    o.modifiers.move(len(o.modifiers) - 1, 0)  # before armature
    mods[o.name] = m
def ratio_for(name, scale):
    t = base[name]
    r = min(1.0, (220.0 / max(t, 1)) ** 0.55) * scale
    if any(k in name.lower() for k in PROTECT):
        r *= 1.7
    return max(0.012, min(1.0, r))
scale = 1.0
for _ in range(4):
    for o in meshes:
        mods[o.name].ratio = ratio_for(o.name, scale)
    dg = bpy.context.evaluated_depsgraph_get()
    total = sum(tris_of(o, dg) for o in meshes)
    print(f"DECIMATE {LOD} scale={scale:.3f} tris={total}")
    if abs(total - TARGET) / TARGET < 0.04:
        break
    scale *= TARGET / max(total, 1)
for o in meshes:  # apply decimate only (armature modifier stays)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier="dec")

# --- join into one skinned mesh (material surfaces + vertex groups union) ---
bpy.ops.object.select_all(action="DESELECT")
for o in meshes:
    o.select_set(True)
bpy.context.view_layer.objects.active = bpy.data.objects["elyra_torso_dress"]
bpy.ops.object.join()
body = bpy.context.view_layer.objects.active
body.name = "elyra_hq_body"
dg = bpy.context.evaluated_depsgraph_get()
print(f"FINAL {LOD} tris={tris_of(body, dg)} mats={len(body.data.materials)} "
      f"groups={[g.name for g in body.vertex_groups]}")

# --- bone sockets (empties bone-parented -> BoneAttachment3D in Godot) ---
SOCKETS = {  # name: (bone, world loc)  Blender: -Y front, +Z up
    "socket_hand_L": ("hand_L", (-0.266, -0.034, 0.82)),
    "socket_hand_R": ("hand_R", (0.266, -0.034, 0.82)),
    "socket_chest": ("chest", (0, -0.16, 1.32)),
    "socket_shard_orbit": ("chest", (0, 0.38, 1.38)),
    "socket_head": ("head", (0, 0, 1.78)),
}
for name, (bone, loc) in SOCKETS.items():
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    e.empty_display_size = 0.05
    e.parent = arm
    e.parent_type = "BONE"
    e.parent_bone = bone
    # bone-parent local space: set via matrix after depsgraph update
    bpy.context.view_layer.update()
    from mathutils import Matrix
    e.matrix_world = Matrix.Translation(loc)

# face -Z in Godot (Blender -Y front exports facing +Z): rotate rig 180 deg;
# body + sockets are armature children and follow.
from mathutils import Matrix as _M
arm.matrix_world = _M.Rotation(math.pi, 4, "Z") @ arm.matrix_world
bpy.context.view_layer.update()

bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB",
    export_apply=False, export_yup=True, export_animations=True,
    export_animation_mode="ACTIONS", export_image_format="JPEG",
    export_image_quality=88)
print("EXPORTED", OUT, os.path.getsize(OUT))
