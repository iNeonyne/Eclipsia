"""Elyra halo — textured version (gold metallic + emissive glow).
Blender CLI headless only. Same geometry/proportions as build_halo_blender.py
(thin full gold halo lock); only material/texture/lighting/views change.
Run: blender -b --factory-startup -noaudio --python build_halo_blender_textured.py
"""
import bpy, math, time, os, random
t0 = time.time()
out = os.path.expanduser("~/workspace/Eclipsia/art/elyra-halo-blender-cli")
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

# ---- procedural gold texture (embedded in GLB, not just a flat colour) ----
# 512x512 brushed-gold: warm base, subtle horizontal streaks + fine sparkle.
W = H = 512
img = bpy.data.images.new("ElyraHaloGold", width=W, height=H, alpha=False)
img.colorspace_settings.name = 'sRGB'
rng = random.Random(7)
px = [0.0] * (W * H * 4)
for y in range(H):
    streak = 0.05 * math.sin(y * 0.55) + 0.03 * math.sin(y * 0.13 + 1.7)
    for x in range(W):
        n = (rng.random() - 0.5) * 0.05
        sheen = 0.06 * math.sin((x / W) * math.tau * 3.0)
        v = streak + n + sheen
        i = (y * W + x) * 4
        px[i]     = max(0.0, min(1.0, 1.00 + v))          # R
        px[i + 1] = max(0.0, min(1.0, 0.72 + v * 0.8))    # G
        px[i + 2] = max(0.0, min(1.0, 0.28 + v * 0.5))    # B
        px[i + 3] = 1.0
img.pixels = px
img.pack()

# ---- gold metallic material with emissive glow ----
mat = bpy.data.materials.new("ElyraHaloGold")
mat.use_nodes = True
nt = mat.node_tree
bsdf = nt.nodes["Principled BSDF"]
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = img
tex.interpolation = 'Linear'
nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Metallic"].default_value = 0.92
bsdf.inputs["Roughness"].default_value = 0.26
# emissive glow (socket names differ across Blender versions)
if "Emission Color" in bsdf.inputs:
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = 0.45
elif "Emission" in bsdf.inputs:
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission"])
    if "Emission Strength" in bsdf.inputs:
        bsdf.inputs["Emission Strength"].default_value = 0.45

# ---- geometry: IDENTICAL to grey build ----
tilt = math.radians(35)  # front lower, as in ref
R = 0.130; tube = 0.0085
parts = []
bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=tube,
    major_segments=96, minor_segments=16, location=(0, 0, 0),
    rotation=(tilt, 0, 0))
halo = bpy.context.active_object; halo.name = "Elyra_Halo"; parts.append(halo)
from mathutils import Vector
normal = Vector((0, -math.sin(tilt), math.cos(tilt)))
radials = [Vector((0, math.cos(tilt), math.sin(tilt))),
           Vector((0, -math.cos(tilt), -math.sin(tilt))),
           Vector((1, 0, 0)), Vector((-1, 0, 0))]
for rad in radials:
    centre = rad * R
    tang = normal.cross(rad).normalized()
    for dirv, length, rad_r in [(rad, 0.042, 0.010), (-rad, 0.030, 0.010),
                                (tang, 0.024, 0.006), (-tang, 0.024, 0.006)]:
        loc = centre + dirv * (length / 2 - 0.004)
        bpy.ops.mesh.primitive_cone_add(radius1=rad_r, radius2=0.0,
            depth=length, vertices=4, location=tuple(loc))
        o = bpy.context.active_object
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(dirv)
        parts.append(o)
for o in parts:
    o.data.materials.append(mat)
    for p in o.data.polygons:
        p.use_smooth = True
bpy.ops.object.select_all(action='DESELECT')
for o in parts:
    o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.ops.object.join()
halo = bpy.context.active_object; halo.name = "Elyra_Halo"
print("verts", len(halo.data.vertices), "polys", len(halo.data.polygons),
      "dims", tuple(round(d, 4) for d in halo.dimensions))

# ---- scene / lighting (metal needs env + area lights to read as gold) ----
scene = bpy.context.scene
scene.render.engine = 'CYCLES'; scene.cycles.samples = 32
scene.cycles.device = 'CPU'
scene.render.resolution_x = 512; scene.render.resolution_y = 512
scene.render.film_transparent = False
scene.view_settings.view_transform = 'Standard'
world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.16, 0.15, 0.14, 1)
bg.inputs[1].default_value = 1.4
bpy.ops.object.light_add(type='SUN', location=(1, -1, 2),
                         rotation=(math.radians(50), 0, math.radians(-30)))
bpy.context.active_object.data.energy = 3.0
for loc, energy, size in [((0.6, -0.8, 0.7), 18, 0.6),    # key
                          ((-0.7, -0.4, 0.2), 8, 0.6),    # fill
                          ((0.0, 0.8, 0.6), 12, 0.6)]:    # rim/back
    bpy.ops.object.light_add(type='AREA', location=loc)
    li = bpy.context.active_object
    li.data.energy = energy; li.data.shape = 'DISK'; li.data.size = size
    d = Vector((0, 0, 0)) - Vector(loc)
    li.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

bpy.ops.object.camera_add()
cam = bpy.context.active_object; scene.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 0.34
views = {
    "front": ((0, -1, 0.0), (math.pi / 2, 0, 0)),
    "right": ((1, 0, 0.0), (math.pi / 2, 0, math.pi / 2)),
    "back":  ((0, 1, 0.0), (math.pi / 2, 0, math.pi)),
    "iso":   ((0.7, -0.7, 0.55), None),
}
for name, (loc, rot) in views.items():
    cam.location = loc
    if rot:
        cam.rotation_euler = rot
    else:
        d = Vector((0, 0, 0)) - Vector(loc)
        cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    scene.render.filepath = os.path.join(out, f"halo_textured_{name}.png")
    bpy.ops.render.render(write_still=True)

# ---- export textured GLB + blend ----
bpy.ops.object.select_all(action='DESELECT'); halo.select_set(True)
bpy.context.view_layer.objects.active = halo
bpy.ops.export_scene.gltf(
    filepath=os.path.join(out, "elyra_halo_blender_textured.glb"),
    export_format='GLB', use_selection=True)
bpy.ops.wm.save_as_mainfile(
    filepath=os.path.join(out, "elyra_halo_blender_textured.blend"))
print(f"BUILD_RENDER_EXPORT_SECONDS={time.time() - t0:.1f}")
