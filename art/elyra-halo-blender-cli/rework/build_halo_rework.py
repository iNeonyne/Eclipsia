"""Elyra halo REWORK (app #3, Blender CLI headless only, no MCP).

Fixes vs previous build, per reviewer + ref turnaround
(~/workspace/user/files/1000536621_11_a16i.jpg):
  ring Ø 0.336 -> 0.24 m | tube Ø ~0.017 -> 0.008 m | tilt 35 -> 20 deg
  compass spikes -> ONE upright 4-point star on ring at back/top point
                    + 3 tiny thorns (front/left/right) pointing up/out
  bright yellow 512px texture + emissive 0.45
                 -> NO texture, muted warm gold material, emissive 0.20
  single joined mesh, metallic 0.9, roughness 0.28.

Run: blender -b --factory-startup -noaudio --python build_halo_rework.py
Then: python3 make_quad.py   (assembles labelled quads from panel renders)
"""
import bpy, math, time, os
from mathutils import Vector

t0 = time.time()
out = os.path.expanduser("~/workspace/Eclipsia/art/elyra-halo-blender-cli/rework")
os.makedirs(out, exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

# ---------- spec ----------
R = 0.120            # ring radius  -> Ø 0.240 m
TUBE = 0.004         # tube radius  -> Ø 0.008 m
TILT = math.radians(20)   # back edge (+Y) high, front edge low, shallow ellipse

def srgb(c):
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92
                 for v in c) + (1.0,)

# muted antique warm gold, sRGB ~ #B08A4A (ref palette), not bright yellow
mat = bpy.data.materials.new("ElyraHaloGoldMuted")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = srgb((0.69, 0.54, 0.29))
bsdf.inputs["Metallic"].default_value = 0.9
bsdf.inputs["Roughness"].default_value = 0.28
if "Emission Color" in bsdf.inputs:
    bsdf.inputs["Emission Color"].default_value = srgb((0.85, 0.58, 0.24))
    bsdf.inputs["Emission Strength"].default_value = 0.20

parts = []

# ---------- ring ----------
bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=TUBE,
    major_segments=96, minor_segments=12, location=(0, 0, 0),
    rotation=(TILT, 0, 0))
ring = bpy.context.active_object; ring.name = "Elyra_Halo"
for p in ring.data.polygons:
    p.use_smooth = True
parts.append(ring)

# ring cardinal points (after tilt about X: +Y back point rises)
back  = Vector((0,  R * math.cos(TILT),  R * math.sin(TILT)))
front = Vector((0, -R * math.cos(TILT), -R * math.sin(TILT)))
left  = Vector((-R, 0, 0))
right = Vector(( R, 0, 0))

# ---------- ONE upright 4-point star, attached ON ring at back/top ----------
# Faceted bipyramid star (outline + front/back apexes) so faces catch light;
# bottom point buried in the tube.
star_c = back + Vector((0, 0, 0.011))          # centre just above ring
H, Wd, waist, th = 0.019, 0.011, 0.0032, 0.0042  # half-height/width, apex depth
outline = [(0, H), (waist, waist), (Wd, 0), (waist, -waist),
           (0, -H), (-waist, -waist), (-Wd, 0), (-waist, waist)]
verts = [(star_c.x + x, star_c.y, star_c.z + z) for x, z in outline] + \
        [(star_c.x, star_c.y - th, star_c.z), (star_c.x, star_c.y + th, star_c.z)]
n = len(outline)
faces = [(n, (i + 1) % n, i) for i in range(n)] + \
        [(n + 1, i, (i + 1) % n) for i in range(n)]
smesh = bpy.data.meshes.new("StarMesh")
smesh.from_pydata(verts, [], faces); smesh.update()
uv = smesh.uv_layers.new(name="UVMap")
for loop in smesh.loops:
    v = verts[loop.vertex_index]
    uv.data[loop.index].uv = ((v[0] / 0.03) + 0.5, (v[2] / 0.03) + 0.5)
star = bpy.data.objects.new("HaloStar", smesh)
bpy.context.collection.objects.link(star)
parts.append(star)

# ---------- 3 tiny thorns: front / left / right, pointing up-and-out ----------
for centre in (front, left, right):
    radial = centre.normalized()
    dirv = (radial + Vector((0, 0, 0.85))).normalized()   # out, tipped up
    length = 0.013
    loc = centre + dirv * (length / 2 - 0.003)             # base buried in tube
    bpy.ops.mesh.primitive_cone_add(radius1=0.0032, radius2=0.0,
        depth=length, vertices=4, location=tuple(loc))
    o = bpy.context.active_object
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(dirv)
    parts.append(o)

# ---------- join into single mesh / single draw call ----------
for o in parts:
    o.data.materials.append(mat)
bpy.ops.object.select_all(action='DESELECT')
for o in parts:
    o.select_set(True)
bpy.context.view_layer.objects.active = ring
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.ops.object.join()
halo = bpy.context.active_object; halo.name = "Elyra_Halo"
print("verts", len(halo.data.vertices), "polys", len(halo.data.polygons),
      "dims_m", tuple(round(d, 4) for d in halo.dimensions))

# ---------- scene: transparent film, env only for metal reflections ----------
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 24
scene.cycles.device = 'CPU'
scene.cycles.use_denoising = True
scene.render.resolution_x = 512; scene.render.resolution_y = 512
scene.render.film_transparent = True
scene.view_settings.view_transform = 'Standard'
world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.20, 0.17, 0.13, 1)   # warm grey env
bg.inputs[1].default_value = 1.15

def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()

for loc, energy, size in [((0.6, -0.8, 0.7), 8, 0.6),    # key
                          ((-0.7, -0.4, 0.2), 4.5, 0.6),  # fill
                          ((0.0, 0.8, 0.6), 7, 0.6)]:     # rim/back
    bpy.ops.object.light_add(type='AREA', location=loc)
    li = bpy.context.active_object
    li.data.energy = energy; li.data.shape = 'DISK'; li.data.size = size
    aim(li, (0, 0, 0))

bpy.ops.object.camera_add()
cam = bpy.context.active_object; scene.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 0.30
TARGET = (0, 0, 0.012)
views = {"front": (0, -1, 0.012), "right": (1, 0, 0.012),
         "back": (0, 1, 0.012), "iso": (0.65, -0.65, 0.55)}
for name, loc in views.items():
    cam.location = loc; aim(cam, TARGET)
    scene.render.filepath = os.path.join(out, f"panel_{name}.png")
    bpy.ops.render.render(write_still=True)

# ---------- grey wire panels (cheap: wireframe-node material, 8 samples) ----------
wire = bpy.data.materials.new("GreyWire"); wire.use_nodes = True
nt = wire.node_tree
wbsdf = nt.nodes["Principled BSDF"]
wbsdf.inputs["Base Color"].default_value = (0.32, 0.32, 0.32, 1)
wbsdf.inputs["Roughness"].default_value = 0.85
wf = nt.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value = 0.0012
mix = nt.nodes.new("ShaderNodeMixShader")
dark = nt.nodes.new("ShaderNodeBsdfDiffuse")
dark.inputs["Color"].default_value = (0.02, 0.02, 0.02, 1)
nt.links.new(wf.outputs["Fac"], mix.inputs["Fac"])
nt.links.new(wbsdf.outputs["BSDF"], mix.inputs[1])
nt.links.new(dark.outputs["BSDF"], mix.inputs[2])
nt.links.new(mix.outputs["Shader"], nt.nodes["Material Output"].inputs["Surface"])
halo.data.materials[0] = wire
scene.cycles.samples = 8
for name, loc in views.items():
    cam.location = loc; aim(cam, TARGET)
    scene.render.filepath = os.path.join(out, f"wire_{name}.png")
    bpy.ops.render.render(write_still=True)
halo.data.materials[0] = mat
bpy.data.materials.remove(wire)

# ---------- export lean GLB (material only, no texture) + save blend ----------
bpy.ops.object.select_all(action='DESELECT'); halo.select_set(True)
bpy.context.view_layer.objects.active = halo
bpy.ops.export_scene.gltf(filepath=os.path.join(out, "halo_rework.glb"),
    export_format='GLB', use_selection=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "halo_rework.blend"))
print(f"BUILD_RENDER_EXPORT_SECONDS={time.time() - t0:.1f}")
