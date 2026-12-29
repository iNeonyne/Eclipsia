import bpy, os, math, json
from mathutils import Vector

OUT = os.path.expanduser("~/workspace/Eclipsia/art/elyra-mc-textured-test-2026-12-29")
TEX = os.path.join(OUT, "textures")
FABRIC = os.path.join(TEX, "Fabric030/Fabric030_1K-JPG_Color.jpg")
FABRIC_N = os.path.join(TEX, "Fabric030/Fabric030_1K-JPG_NormalGL.jpg")
LEATHER = os.path.join(TEX, "Leather011/Leather011_1K-JPG_Color.jpg")
LEATHER_N = os.path.join(TEX, "Leather011/Leather011_1K-JPG_NormalGL.jpg")

def srgb(hexcol):
    h = hexcol.lstrip('#')
    vals = [int(h[i:i+2], 16)/255 for i in (0,2,4)]
    return tuple(v**2.2 for v in vals) + (1.0,)

def make_mat(name, color, rough=0.65, metallic=0.0, image=None, normal=None,
             tex_scale=4.0, emission=None, emission_strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metallic
    if emission:
        try:
            bsdf.inputs["Emission Color"].default_value = srgb(emission)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
        except KeyError:
            pass
    if image and os.path.exists(image):
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(image)
        tex.extension = 'REPEAT'
        mapping = nt.nodes.new("ShaderNodeMapping")
        mapping.inputs["Scale"].default_value = (tex_scale, tex_scale, tex_scale)
        coord = nt.nodes.new("ShaderNodeTexCoord")
        nt.links.new(coord.outputs["UV"], mapping.inputs["Vector"])
        nt.links.new(mapping.outputs["Vector"], tex.inputs["Vector"])
        mix = nt.nodes.new("ShaderNodeMixRGB")
        mix.blend_type = 'MULTIPLY'
        mix.inputs["Fac"].default_value = 1.0
        mix.inputs["Color1"].default_value = srgb(color)
        # lift texture so tint reads (fabric/leather photos are mid-dark)
        nt.links.new(tex.outputs["Color"], mix.inputs["Color2"])
        nt.links.new(mix.outputs["Color"], bsdf.inputs["Base Color"])
        if normal and os.path.exists(normal):
            ntex = nt.nodes.new("ShaderNodeTexImage")
            ntex.image = bpy.data.images.load(normal)
            ntex.image.colorspace_settings.name = 'Non-Color'
            ntex.extension = 'REPEAT'
            nt.links.new(mapping.outputs["Vector"], ntex.inputs["Vector"])
            nmap = nt.nodes.new("ShaderNodeNormalMap")
            nmap.inputs["Strength"].default_value = 0.35
            nt.links.new(ntex.outputs["Color"], nmap.inputs["Color"])
            nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    else:
        bsdf.inputs["Base Color"].default_value = srgb(color)
    return m

M = {
 # colour locks: white bob, crimson eyes, black gown, purple scarf+lining ONLY,
 # minimal gold, blue spine cores back only, black gloves gold trim
 "skin":    make_mat("TX_skin",    "#f3d9c8", 0.55),
 "hair":    make_mat("TX_hair_white", "#eef0f4", 0.45),
 "dress":   make_mat("TX_dress_black_fabric", "#3a3a42", 0.85, image=FABRIC, normal=FABRIC_N, tex_scale=5),
 "lining":  make_mat("TX_lining_purple_fabric", "#7a4fa3", 0.85, image=FABRIC, normal=FABRIC_N, tex_scale=5),
 "scarf":   make_mat("TX_scarf_purple_fabric", "#8a5cb5", 0.9, image=FABRIC, normal=FABRIC_N, tex_scale=4),
 "gold":    make_mat("TX_gold_minimal", "#c9a24d", 0.32, metallic=0.9),
 "darkmetal": make_mat("TX_dark_metal", "#2e3038", 0.4, metallic=0.8),
 "leather": make_mat("TX_boots_gloves_black_leather", "#33333a", 0.6, image=LEATHER, normal=LEATHER_N, tex_scale=3),
 "core":    make_mat("TX_spine_core_blue", "#2b6cff", 0.25, emission="#2b6cff", emission_strength=2.2),
 "iris":    make_mat("TX_iris_crimson", "#b3122e", 0.3, emission="#8f0f26", emission_strength=0.5),
 "eye":     make_mat("TX_eye_white", "#ffffff", 0.25),
 "dark":    make_mat("TX_dark_detail", "#17171c", 0.6),
 "mouth":   make_mat("TX_mouth", "#9c5a5e", 0.6),
}

def classify(n):
    n = n.lower()
    if "spine_cores" in n: return "core"
    if "spine" in n: return "darkmetal"
    if n.startswith("hair_"): return "hair"
    if n.startswith("scarf_"): return "scarf"
    if "lining" in n: return "lining"
    if "dress_detail_centre" in n or "dress_clasp" in n: return "gold"
    if "dress_detail" in n: return "darkmetal"
    if n.startswith("dress"): return "dress"
    if "iris" in n: return "iris"
    if "pupil" in n or "brow" in n or "lash" in n: return "dark"
    if "mouth" in n: return "mouth"
    if "face_eye" in n: return "eye"
    if "face_nose" in n: return "skin"
    if "halo" in n or "glyph" in n or "engraving" in n: return "gold"
    if n == "body__details": return "darkmetal"
    if "glove" in n and "trim" in n: return "gold"
    if "glove" in n: return "leather"
    if "knee_gem" in n: return "core"
    if n.startswith("boot") and ("cross" in n or "buckle" in n
        or "chain" in n or "toe_seam" in n or "heel_trim" in n):
        return "gold"
    if n.startswith("boot") and ("knee" in n or "shin" in n or "chevron" in n): return "darkmetal"
    if n.startswith("boot"): return "leather"
    if n == "body__base": return "skin"
    return "dark"

counts = {}
uv_added = 0
bpy.ops.object.select_all(action="DESELECT")
for o in list(bpy.data.objects):
    if o.type != 'MESH':
        continue
    key = classify(o.name)
    counts[key] = counts.get(key, 0) + 1
    o.data.materials.clear()
    o.data.materials.append(M[key])
    if not o.data.uv_layers:
        # fast test UV: cube projection (not production retopo/UV)
        bpy.context.view_layer.objects.active = o
        o.select_set(True)
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='SELECT')
        try:
            bpy.ops.uv.cube_project(cube_size=0.6)
            uv_added += 1
        except Exception as e:
            print("UV_FAIL", o.name, e)
        bpy.ops.object.mode_set(mode='OBJECT')
        o.select_set(False)

print("MATERIAL_COUNTS", json.dumps(counts), "UV_CUBE_PROJECTED", uv_added)

# lights / world (same-renderer warm key + cool fill)
for o in list(bpy.data.objects):
    if o.type in ('LIGHT', 'CAMERA'):
        bpy.data.objects.remove(o, do_unlink=True)
def area(loc, power, color, target=(0,0,0.9)):
    bpy.ops.object.light_add(type='AREA', location=loc)
    o = bpy.context.object
    o.data.energy = power; o.data.size = 3.0; o.data.color = color
    o.rotation_euler = (Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area((2.5,-3.5,4), 500, (1.0,0.92,0.82))
area((-3,-2,2), 180, (0.8,0.88,1.0))
area((0,3.5,3.5), 380, (1.0,0.95,0.9))
w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.12,0.12,0.15,1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.35

s = bpy.context.scene
s.render.engine = 'CYCLES'
s.cycles.samples = 32
s.cycles.use_denoising = True
s.view_settings.view_transform = 'AgX'
s.render.film_transparent = True
bpy.ops.object.camera_add(); cam = bpy.context.object; s.camera = cam
cam.data.type = 'ORTHO'

def render(name, loc, target, ortho, res):
    cam.location = loc; cam.data.ortho_scale = ortho
    cam.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x, s.render.resolution_y = res
    s.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)

# colour front/back close-ish for verdict
render("elyra_textured_front.png", (0,-6,0.95), (0,0,0.95), 2.05, (640,960))
render("elyra_textured_back.png", (0,6,0.95), (0,0,0.95), 2.05, (640,960))

# 8-direction isometric sprite cells: elevation 40deg, ortho, transparent
# character faces -Y (south). Dir labels = facing direction shown.
dirs = ["1_S","2_SW","3_W","4_NW","5_N","6_NE","7_E","8_SE"]
elev = math.radians(40)
for i, label in enumerate(dirs):
    az = math.radians(i*45)  # camera azimuth offset from front (-Y)
    # camera positioned in front of facing dir, rotating around character
    cx = -math.sin(az)*6*math.cos(elev)
    cy = -math.cos(az)*6*math.cos(elev)
    cz = 0.88 + 6*math.sin(elev)
    render(f"sprite_dir_{label}.png", (cx,cy,cz), (0,0,0.88), 2.25, (512,512))

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_mc_textured_test.blend"))
print("DONE")
