"""Swap MC textured-test materials to pixelated tiles, re-render.
Run: blender -b elyra_mc_textured_test.blend --python build_pixel_test.py
Candidate test only, NOT final. Locks unchanged from textured test.
"""
import bpy, os, math
from mathutils import Vector

OUT = os.path.expanduser("~/workspace/Eclipsia/art/elyra-mc-pixel-textured-test-2026-12-29")
TEX = os.path.join(OUT, "pixel_textures")

# material name in source blend -> (pixel tile, uv repeat scale, rough, metallic, emission)
MAP = {
 "TX_skin": ("px_skin", 3.0, 0.8, 0.0, None),
 "TX_hair_white": ("px_hair_white", 3.0, 0.75, 0.0, None),
 "TX_dress_black_fabric": ("px_dress_black", 4.0, 0.9, 0.0, None),
 "TX_lining_purple_fabric": ("px_lining_purple", 4.0, 0.9, 0.0, None),
 "TX_scarf_purple_fabric": ("px_scarf_purple", 4.0, 0.9, 0.0, None),
 "TX_boots_gloves_black_leather": ("px_leather_black", 4.0, 0.8, 0.0, None),
 "TX_gold_minimal": ("px_gold", 2.0, 0.45, 0.35, None),
 "TX_dark_metal": ("px_dark_metal", 2.0, 0.6, 0.3, None),
 "TX_spine_core_blue": ("px_spine_core_blue", 1.0, 0.4, 0.0, ("#3d82ff", 3.0)),
 "TX_iris_crimson": ("px_iris_crimson", 1.0, 0.4, 0.0, ("#8f0f26", 0.5)),
 "TX_eye_white": ("px_eye_white", 1.0, 0.5, 0.0, None),
 "TX_dark_detail": ("px_dark_detail", 2.0, 0.85, 0.0, None),
 "TX_mouth": ("px_mouth", 1.0, 0.8, 0.0, None),
}

def srgb(hexcol):
    h = hexcol.lstrip('#')
    return tuple((int(h[i:i+2], 16)/255) ** 2.2 for i in (0, 2, 4)) + (1.0,)

swapped = []
for name, (tile, scale, rough, metallic, emission) in MAP.items():
    m = bpy.data.materials.get(name)
    if not m:
        print("MISSING_MATERIAL", name)
        continue
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metallic
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(TEX, tile + ".png"))
    tex.extension = 'REPEAT'
    tex.interpolation = 'Closest'  # hard pixel texels, no smoothing
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (scale, scale, scale)
    coord = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(coord.outputs["UV"], mapping.inputs["Vector"])
    nt.links.new(mapping.outputs["Vector"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    if emission:
        bsdf.inputs["Emission Color"].default_value = srgb(emission[0])
        bsdf.inputs["Emission Strength"].default_value = emission[1]
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    swapped.append(name)
print("PIXEL_SWAPPED", len(swapped), swapped)

s = bpy.context.scene
s.render.engine = 'CYCLES'
s.cycles.samples = 32
s.cycles.use_denoising = True
s.view_settings.view_transform = 'AgX'
s.render.film_transparent = True
cam = s.camera

def render(name, loc, target, ortho, res):
    cam.location = loc
    cam.data.ortho_scale = ortho
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    s.render.resolution_x, s.render.resolution_y = res
    s.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)

render("elyra_pixel_front_raw.png", (0, -6, 0.95), (0, 0, 0.95), 2.05, (640, 960))
render("elyra_pixel_back_raw.png", (0, 6, 0.95), (0, 0, 0.95), 2.05, (640, 960))

dirs = ["1_S", "2_SW", "3_W", "4_NW", "5_N", "6_NE", "7_E", "8_SE"]
elev = math.radians(40)
for i, label in enumerate(dirs):
    az = math.radians(i * 45)
    cx = -math.sin(az) * 6 * math.cos(elev)
    cy = -math.cos(az) * 6 * math.cos(elev)
    cz = 0.88 + 6 * math.sin(elev)
    render(f"sprite_pixel_dir_{label}_raw.png", (cx, cy, cz), (0, 0, 0.88), 2.25, (512, 512))

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_mc_pixel_textured_test.blend"))
# export GLB with pixel textures embedded
bpy.ops.object.select_all(action='SELECT')
try:
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "elyra_mc_pixel_textured_test.glb"),
                              export_format='GLB', use_selection=False)
    print("GLB_EXPORTED")
except Exception as e:
    print("GLB_FAIL", e)
print("DONE")
