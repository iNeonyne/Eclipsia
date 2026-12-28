"""Elyra clothing lane (candidate, not final).
Fitted 1:1 over VRoid Base_Female.vrm: height 1.598 m, T-pose,
hips z=0.91 chest z=1.20 neck z=1.316, shoulder x=+-0.108 z=1.273,
elbow x=+-0.327, wrist x=+-0.541, hip x=+-0.077, knee z=0.518, ankle z=0.103.
Blender Z-up, FRONT = +Y (exports to glTF front -Z, matching the VRM).
Scale note: uniform x1.03..x1.12 on whole character -> 1.65..1.79 m.
Canon: black armour dress, tattered black split-panel cloak, purple
scarf + cloak lining ONLY, gold trim, red gems, skin hands (not covered).
HISTORICAL candidate description: superseded 2026-12-28 (LEDGER D15) by
variant C combat gown/high-slit layered skirt/thigh boots/light armour/
less arm armour, white crystals never purple, black cloth gloves with
gold trim kept (replaces skin-hands lock). Not integrated/final.
Real volume: fold displacement in geometry, solidify thickness on all
cloth shells, layered strata dress < cloak < scarf, lining inset shell.
"""
import bpy, bmesh, math, os
from mathutils import Vector

OUT = os.path.expanduser("~/workspace/your_files/elyra-vroid-parallel/clothing")
BASE_VRM = os.path.expanduser("~/workspace/your_files/vroid-elyra-base/downloads/Base_Female.vrm")

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------- materials ----------
def mat(name, rgb, rough=0.7, metal=0.0, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    if emit:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1)
        bsdf.inputs["Emission Strength"].default_value = 0.6
    return m

# blacks lifted toward blue/violet per playbook (pure black kills folds)
M_DRESS  = mat("ArmourBlack", (0.030, 0.028, 0.045), 0.38, 0.55)
M_CLOAK  = mat("CloakBlack",  (0.022, 0.020, 0.038), 0.82, 0.0)
M_LINING = mat("LiningPurple",(0.16, 0.045, 0.34),   0.75, 0.0)   # #6B2FA6-ish linear
M_SCARF  = mat("ScarfPurple", (0.10, 0.028, 0.26),   0.85, 0.0)   # #4A1F6E-ish
M_GOLD   = mat("HaloGold",    (0.55, 0.36, 0.10),    0.32, 0.9)
M_GEM    = mat("GemRed",      (0.45, 0.015, 0.03),   0.25, 0.1, emit=(0.5, 0.02, 0.03))
M_BOOT   = mat("BootBlack",   (0.025, 0.024, 0.040), 0.30, 0.45)

def finish(obj, material, solidify=0.0, smooth=True):
    if material: obj.data.materials.append(material)
    if solidify:
        mod = obj.modifiers.new("thickness", 'SOLIDIFY')
        mod.thickness = solidify; mod.offset = 0.0
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
    if smooth:
        for p in obj.data.polygons: p.use_smooth = True
    return obj

def mesh_obj(name, verts, faces, uvs=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces); me.update()
    if uvs:
        layer = me.uv_layers.new(name="UVMap")
        for loop in me.loops:
            layer.data[loop.index].uv = uvs[loop.vertex_index]
    obj = bpy.data.objects.new(name, me)
    scene.collection.objects.link(obj)
    return obj

# ---------- loft: elliptical rings with fold displacement ----------
def loft(name, rings, material, n=28, fold_amp=0.0, fold_freq=7,
         fold_grow=0.0, cap_top=False, hem_wave=None, solidify=0.0):
    """rings: list of (z, rx, ry, cx, cy) top->bottom.
    hem_wave: fn(theta)->dz applied to last ring (tattered hem)."""
    verts, faces, uvs = [], [], []
    R = len(rings)
    for ri, (z, rx, ry, cx, cy) in enumerate(rings):
        t = ri / max(R - 1, 1)
        for i in range(n):
            th = 2 * math.pi * i / n
            fold = 1.0 + fold_amp * (0.35 + fold_grow * t) * math.sin(fold_freq * th + 1.3 * t)
            zz = z + (hem_wave(th) if (hem_wave and ri == R - 1) else 0.0)
            verts.append((cx + rx * fold * math.cos(th), cy + ry * fold * math.sin(th), zz))
            uvs.append((i / n, 1 - t))
    for ri in range(R - 1):
        for i in range(n):
            a = ri * n + i; b = ri * n + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    if cap_top:
        c = len(verts); z, rx, ry, cx, cy = rings[0]
        verts.append((cx, cy, z + 0.012)); uvs.append((0.5, 1))
        for i in range(n): faces.append((c, (i + 1) % n, i))
    return finish(mesh_obj(name, verts, faces, uvs), material, solidify)

# ---------- ribbon panel: centerline loft, width + fold ripple ----------
def panel(name, spine, widths, material, across=7, fold_amp=0.012,
          fold_freq=2.2, tatter=0.0, solidify=0.004, side_dir=None):
    """spine: [(x,y,z)...] top->bottom; widths per spine point.
    side_dir: width axis (default world X-ish perpendicular to spine)."""
    verts, faces, uvs = [], [], []
    S = len(spine)
    for si, p in enumerate(spine):
        p = Vector(p); t = si / max(S - 1, 1)
        nxt = Vector(spine[min(si + 1, S - 1)]); prv = Vector(spine[max(si - 1, 0)])
        tang = (nxt - prv).normalized()
        sd = Vector(side_dir) if side_dir else Vector((1, 0, 0))
        sd = (sd - tang * sd.dot(tang)).normalized()
        normal = tang.cross(sd).normalized()
        for j in range(across):
            u = j / (across - 1) - 0.5
            ripple = fold_amp * (0.3 + t) * math.sin(fold_freq * math.pi * (u + 0.5) + 2.0 * t)
            # tattered hem: pointed teeth on last row
            dz = -tatter * abs(math.sin(math.pi * (u + 0.5) * 2.5)) if si == S - 1 else 0.0
            v = p + sd * (u * widths[si]) + normal * ripple + Vector((0, 0, dz))
            verts.append(tuple(v)); uvs.append((u + 0.5, 1 - t))
    for si in range(S - 1):
        for j in range(across - 1):
            a = si * across + j
            faces.append((a, a + 1, a + 1 + across, a + across))
    return finish(mesh_obj(name, verts, faces, uvs), material, solidify)

def prim(kind, name, material, location, scale=(1, 1, 1), rotation=(0, 0, 0), **kw):
    getattr(bpy.ops.mesh, kind)(location=location, rotation=rotation, **kw)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(scale=True, rotation=False)
    return finish(o, material)

def band(name, z, rx, ry, cy, material, tube=0.008, cx=0.0):
    """Elliptical trim band (scaled torus)."""
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=tube,
        major_segments=36, minor_segments=8, location=(cx, cy, z))
    o = bpy.context.active_object; o.name = name; o.scale = (rx, ry, 1)
    bpy.ops.object.transform_apply(scale=True)
    return finish(o, material)

def gem(name, loc, r=0.016, flat=0.55):
    return prim('primitive_ico_sphere_add', name, M_GEM, loc,
                scale=(r, r * flat, r * 1.5), subdivisions=2)

parts = {}   # part name -> [objects]

# ================= ARMOUR DRESS (innermost stratum) =================
# torso fitted (clearance ~8-14mm over body), skirt flares, front hem higher
def dress_hem(th):
    front = max(0.0, math.sin(th))          # +Y front
    teeth = -0.018 * abs(math.sin(6 * th))  # tattered points
    return 0.06 * front + teeth
dress = loft("ArmourDress", [
    (1.315, 0.062, 0.052, 0, 0.004),   # neckline
    (1.275, 0.118, 0.082, 0, 0.002),   # shoulders/chest top
    (1.205, 0.128, 0.096, 0, 0.006),   # bust
    (1.120, 0.104, 0.078, 0, 0.002),   # underbust
    (1.030, 0.088, 0.068, 0, 0.000),   # waist
    (0.945, 0.112, 0.086, 0, -0.002),  # hips
    (0.850, 0.138, 0.108, 0, -0.004),  # skirt upper
    (0.730, 0.168, 0.134, 0, -0.006),  # skirt mid (folds grow)
    (0.580, 0.210, 0.168, 0, -0.008),  # hem base; front +0.10, teeth
], M_DRESS, n=36, fold_amp=0.008, fold_freq=9, fold_grow=2.6,
   hem_wave=dress_hem, solidify=0.0035)
# inner skirt shell (no see-through hole at stride, playbook)
inner = loft("ArmourDressInner", [
    (0.950, 0.104, 0.078, 0, -0.002),
    (0.800, 0.126, 0.098, 0, -0.004),
    (0.660, 0.150, 0.118, 0, -0.006),
], M_CLOAK, n=28, fold_amp=0.012, fold_freq=8, fold_grow=1.0, solidify=0.003)
dress_objs = [dress, inner,
    band("DressNeckTrim", 1.310, 0.064, 0.054, 0.004, M_GOLD, 0.006),
    band("DressWaistBelt", 1.035, 0.092, 0.072, 0.0, M_GOLD, 0.010),
    band("DressHipTrim", 0.905, 0.124, 0.096, -0.003, M_GOLD, 0.006),
    gem("DressChestGem", (0, 0.100, 1.215), 0.017),
    gem("DressWaistGem", (0, 0.082, 1.035), 0.015),
]
# front tassets (split skirt panels over thighs, stride opening between)
for s, sx in (("L", -1), ("R", 1)):
    dress_objs.append(panel(f"DressTasset{s}",
        [(sx*0.070, 0.082, 0.920), (sx*0.082, 0.096, 0.800),
         (sx*0.090, 0.100, 0.690), (sx*0.094, 0.098, 0.655)],
        [0.082, 0.088, 0.084, 0.066], M_DRESS, across=7,
        fold_amp=0.008, tatter=0.025, solidify=0.004))
parts["armour_dress"] = dress_objs

# ================= CLOAK (middle stratum, split panels) =================
# 5 panels: centre-back, 2 side-back, 2 front shoulder drapes.
# Outer black shell + purple lining shell inset 7mm toward body axis.
cloak_objs = []
def cloak_panel(name, spine, widths, side_dir):
    outer = panel(name, spine, widths, M_CLOAK, across=9,
                  fold_amp=0.028, fold_freq=2.6, tatter=0.10, solidify=0.0045,
                  side_dir=side_dir)
    inset = [(x * 0.94, y + (0.007 if y < 0 else -0.007), z + 0.004) for x, y, z in spine]
    lining = panel(name + "Lining", inset, [w * 0.96 for w in widths], M_LINING,
                   across=9, fold_amp=0.028, fold_freq=2.6, tatter=0.10,
                   solidify=0.0025, side_dir=side_dir)
    return [outer, lining]

cloak_objs += cloak_panel("CloakCentreBack",
    [(0, -0.085, 1.335), (0, -0.150, 1.150), (0, -0.185, 0.900),
     (0, -0.205, 0.620), (0, -0.215, 0.360), (0, -0.210, 0.190)],
    [0.20, 0.26, 0.30, 0.33, 0.34, 0.30], (1, 0, 0))
for s, sx in (("L", -1), ("R", 1)):
    cloak_objs += cloak_panel(f"CloakSideBack{s}",
        [(sx*0.105, -0.055, 1.325), (sx*0.170, -0.115, 1.120),
         (sx*0.205, -0.140, 0.860), (sx*0.230, -0.150, 0.580),
         (sx*0.245, -0.150, 0.330), (sx*0.250, -0.145, 0.230)],
        [0.15, 0.19, 0.22, 0.24, 0.24, 0.20], (0.85, sx*0.5, 0))
    # front drape: from shoulder clasp down the front-side, lining faces out
    cloak_objs += cloak_panel(f"CloakFrontDrape{s}",
        [(sx*0.115, 0.055, 1.315), (sx*0.165, 0.075, 1.100),
         (sx*0.195, 0.085, 0.850), (sx*0.215, 0.088, 0.600),
         (sx*0.228, 0.085, 0.400)],
        [0.09, 0.11, 0.125, 0.13, 0.11], (0.9, -sx*0.45, 0))
    # shoulder mantle cap + gold clasp
    cloak_objs.append(prim('primitive_uv_sphere_add', f"CloakMantle{s}", M_CLOAK,
        (sx*0.108, 0.0, 1.300), scale=(0.075, 0.080, 0.052),
        segments=20, ring_count=12))
    cloak_objs.append(prim('primitive_cylinder_add', f"CloakClasp{s}", M_GOLD,
        (sx*0.108, 0.072, 1.300), scale=(0.024, 0.024, 0.010),
        rotation=(math.radians(90), 0, 0), vertices=20))
    cloak_objs.append(gem(f"CloakClaspGem{s}", (sx*0.108, 0.086, 1.300), 0.011))
parts["cloak"] = cloak_objs

# ================= SCARF (outermost stratum, over cloak) =================
scarf_objs = []
for i, (z, rx, ry, tube) in enumerate([(1.345, 0.088, 0.078, 0.034),
                                       (1.300, 0.100, 0.090, 0.036),
                                       (1.258, 0.108, 0.096, 0.032)]):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=tube,
        major_segments=40, minor_segments=12, location=(0, 0.006, z))
    o = bpy.context.active_object; o.name = f"ScarfWrap{i}"
    o.scale = (rx, ry, 0.78); o.rotation_euler = (math.radians(4 - i * 3), math.radians(i * 5 - 4), 0)
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    # fold displacement on wrap geometry
    for v in o.data.vertices:
        th = math.atan2(v.co.y - 0.006, v.co.x)
        r = 1 + 0.05 * math.sin(9 * th + i * 2.1)
        v.co.x *= r; v.co.y = 0.006 + (v.co.y - 0.006) * r
        v.co.z += 0.006 * math.sin(7 * th + i)
    scarf_objs.append(finish(o, M_SCARF))
# front tail (left of centre, over chest) + back tail, both folded ribbons
scarf_objs.append(panel("ScarfFrontTail",
    [(-0.055, 0.108, 1.285), (-0.072, 0.128, 1.120), (-0.080, 0.124, 0.960),
     (-0.084, 0.114, 0.830), (-0.086, 0.106, 0.740)],
    [0.078, 0.084, 0.082, 0.076, 0.062], M_SCARF, across=8,
    fold_amp=0.016, fold_freq=2.4, tatter=0.07, solidify=0.005))
scarf_objs.append(panel("ScarfBackTail",
    [(0.040, -0.110, 1.300), (0.055, -0.175, 1.100), (0.062, -0.205, 0.900),
     (0.066, -0.220, 0.720), (0.068, -0.225, 0.580)],
    [0.092, 0.100, 0.096, 0.088, 0.070], M_SCARF, across=8,
    fold_amp=0.016, fold_freq=2.4, tatter=0.07, solidify=0.005))
parts["scarf"] = scarf_objs

# ================= BOOTS (thigh-high, heeled) =================
boot_objs = []
for s, sx in (("L", -1), ("R", 1)):
    # leg axis: ankle x .067 z .103, knee .057/.518, thigh top .072/.74
    boot_objs.append(loft(f"Boot{s}", [
        (0.745, 0.082, 0.088, sx*0.072, -0.002),  # thigh top
        (0.640, 0.074, 0.080, sx*0.066, -0.002),
        (0.525, 0.064, 0.070, sx*0.057, 0.000),   # knee
        (0.400, 0.058, 0.066, sx*0.060, -0.004),  # calf
        (0.260, 0.048, 0.054, sx*0.064, -0.002),
        (0.130, 0.042, 0.048, sx*0.067, 0.002),   # ankle
        (0.075, 0.044, 0.052, sx*0.067, 0.010),
    ], M_BOOT, n=24, fold_amp=0.006, fold_freq=6, solidify=0.0035))
    boot_objs.append(band(f"BootTopTrim{s}", 0.738, 0.084, 0.090, -0.002, M_GOLD, 0.007, cx=sx*0.072))
    boot_objs.append(band(f"BootAnkleTrim{s}", 0.150, 0.046, 0.052, 0.002, M_GOLD, 0.005, cx=sx*0.067))
    # foot wedge (toe forward +Y) + heel block
    boot_objs.append(prim('primitive_cube_add', f"BootFoot{s}", M_BOOT,
        (sx*0.067, 0.042, 0.040), scale=(0.036, 0.082, 0.030),
        rotation=(math.radians(-6), 0, 0)))
    boot_objs.append(prim('primitive_cone_add', f"BootToe{s}", M_BOOT,
        (sx*0.067, 0.122, 0.028), scale=(0.034, 0.042, 0.024),
        rotation=(math.radians(96), 0, 0), vertices=16))
    boot_objs.append(prim('primitive_cube_add', f"BootHeel{s}", M_BOOT,
        (sx*0.067, -0.028, 0.035), scale=(0.030, 0.024, 0.035)))
    boot_objs.append(gem(f"BootGem{s}", (sx*0.067, 0.052, 0.300), 0.013))
parts["boots"] = boot_objs

# ================= ARMGUARDS (T-pose arms, hands stay skin) =================
arm_objs = []
for s, sx in (("L", -1), ("R", 1)):
    zc = 1.265
    # forearm guard: tapered loft along X (rings rotated: build via loft then rotate)
    guard = loft(f"Armguard{s}", [
        (0.00, 0.052, 0.052, 0, 0), (0.09, 0.046, 0.046, 0, 0),
        (0.17, 0.040, 0.040, 0, 0), (0.225, 0.044, 0.044, 0, 0),  # flared cuff
    ], M_DRESS, n=20, fold_amp=0.010, fold_freq=6, solidify=0.0035)
    guard.rotation_euler = (0, math.radians(90 * sx), 0)
    guard.location = (sx * 0.305, 0.0, zc)
    arm_objs.append(guard)
    # upper-arm band + pauldron cap
    band_o = loft(f"UpperArmBand{s}", [(0, 0.056, 0.056, 0, 0), (0.075, 0.052, 0.052, 0, 0)],
                  M_DRESS, n=20, solidify=0.0035)
    band_o.rotation_euler = (0, math.radians(90 * sx), 0)
    band_o.location = (sx * 0.165, 0.0, zc + 0.004)
    arm_objs.append(band_o)
    arm_objs.append(prim('primitive_uv_sphere_add', f"Pauldron{s}", M_DRESS,
        (sx*0.125, 0.0, zc + 0.028), scale=(0.060, 0.064, 0.052),
        segments=20, ring_count=12))
    # gold cuff rings (torus axis along X)
    for nm, x, r in ((f"ArmguardCuffTrim{s}", sx*0.528, 0.046),
                     (f"ArmguardElbowTrim{s}", sx*0.308, 0.054)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.006,
            major_segments=24, minor_segments=8, location=(x, 0, zc),
            rotation=(0, math.radians(90), 0))
        o = bpy.context.active_object; o.name = nm
        arm_objs.append(finish(o, M_GOLD))
    arm_objs.append(gem(f"ArmguardGem{s}", (sx*0.430, 0.0, zc + 0.046), 0.013, flat=1.0))
parts["armguards"] = arm_objs

# apply transforms so GLB nodes sit at origin with baked geometry
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# ---------- export ----------
os.makedirs(OUT, exist_ok=True)
def export(objs, path):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB',
                              use_selection=True, export_apply=True)
    tris = sum(len(o.data.polygons) for o in objs)
    print(f"EXPORT {os.path.basename(path)} objects={len(objs)} faces={tris}")
    return tris

total = 0
for name, objs in parts.items():
    total += export(objs, os.path.join(OUT, f"elyra_{name}.glb"))
all_objs = [o for objs in parts.values() for o in objs]
export(all_objs, os.path.join(OUT, "elyra_clothing_all.glb"))
print("TOTAL faces (quads counted once):", total)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_clothing.blend"))

# ---------- preview only: import base body, render front/back/side/iso ----------
try:
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=BASE_VRM)
    body = [o for o in bpy.data.objects if o not in before]
    print("preview body objects:", [o.name for o in body])
except Exception as e:
    print("BASE IMPORT FAILED (preview clothing only):", e)

scene.render.engine = 'CYCLES'   # Workbench needs libEGL (absent headless)
scene.cycles.samples = 12; scene.cycles.device = 'CPU'
scene.cycles.use_denoising = True
scene.render.resolution_x = 640; scene.render.resolution_y = 820
scene.render.film_transparent = False
world = bpy.data.worlds.new("W"); scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.72, 0.72, 0.75, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.85
for loc, energy in (((2.5, 3, 3.5), 900), ((-3, -2, 2.5), 450), ((0, 0.5, 4.5), 500)):
    ld = bpy.data.lights.new("L", 'POINT'); ld.energy = energy
    lo = bpy.data.objects.new("L", ld); lo.location = loc
    scene.collection.objects.link(lo)

cam_data = bpy.data.cameras.new("Cam"); cam_data.type = 'ORTHO'
cam_data.ortho_scale = 1.95
cam = bpy.data.objects.new("Cam", cam_data); scene.collection.objects.link(cam)
scene.camera = cam
target = Vector((0, 0, 0.82))
def shoot(name, direction):
    d = Vector(direction).normalized()
    cam.location = target + d * 6
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.filepath = os.path.join(OUT, "preview", name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDER", name)

shoot("front", (0, 1, 0.12))
shoot("back", (0, -1, 0.12))
shoot("side", (1, 0, 0.12))
# gameplay iso: ortho 12m equiv framing, pitch -35.264 yaw 45 (front-right-top)
p = math.radians(35.264); y = math.radians(45)
shoot("iso", (math.sin(y) * math.cos(p), math.cos(y) * math.cos(p), math.sin(p)))
print("DONE")
