"""Elyra hair v3 cut/fix candidate: <=6000 tris, hairline/dome/fringe fixes.
Elyra hair mesh candidate: anime solid sculpted clumps, separate parts.
Mesh only grey+wire renders, no colour/texture. Blender CLI, no MCP.
Head measured from final-mesh assembly: crown z=1.699, head width ~0.184
(z 1.58-1.62), face front y~-0.107, back y~0.132, faces -Y.
Halo lowest z=1.704 (ring r~0.15); scarf cowl top z=1.466, x+-0.14.
Hair top kept <=1.712 at centre (halo ring is out at r~0.15, clear),
bob tips z>=1.435 at sides (above/overlapping cowl edge visually,
x within +-0.115 so no deep cowl clip).
"""
import bpy, math, os, json
from mathutils import Vector

OUT = os.path.dirname(os.path.abspath(__file__))
ASSEMBLY = "/home/hatch/workspace/Eclipsia/art/mint-anime-base/marmor/assembly/final-mesh/elyra_mc_final_mesh.glb"

bpy.ops.wm.read_factory_settings(use_empty=True)

# ---------- materials (grey + shader wireframe) ----------
def grey_wire(name, base, wire=(0.08, 0.08, 0.09)):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    princ = nt.nodes.new("ShaderNodeBsdfPrincipled")
    princ.inputs["Base Color"].default_value = (*base, 1)
    princ.inputs["Roughness"].default_value = 0.85
    wf = nt.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value = 0.0012
    dark = nt.nodes.new("ShaderNodeBsdfPrincipled")
    dark.inputs["Base Color"].default_value = (*wire, 1)
    dark.inputs["Roughness"].default_value = 0.9
    nt.links.new(wf.outputs[0], mix.inputs[0])
    nt.links.new(princ.outputs[0], mix.inputs[1])
    nt.links.new(dark.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    return m

HAIR_MAT = grey_wire("hair_grey_wire", (0.72, 0.72, 0.74))
BODY_MAT = grey_wire("body_grey_wire", (0.42, 0.42, 0.45))

# ---------- clump builder: tapered loft along quadratic bezier ----------
PROFILE = [0.45, 0.92, 1.0, 0.97, 0.86, 0.58, 0.30]  # v3 7 rings, soft blunt tips
FRINGE_PROFILE = [0.40, 0.90, 1.0, 0.94, 0.78, 0.50, 0.22]  # softer point, less blocky

def bez(p0, p1, p2, t):
    return (1-t)**2 * p0 + 2*(1-t)*t * p1 + t*t * p2

def make_clump(name, p0, p1, p2, width, thick, radial, seg=6, profile=None):
    p0, p1, p2, radial = Vector(p0), Vector(p1), Vector(p2), Vector(radial)
    profile = profile or PROFILE
    rings = len(profile)
    verts, faces = [], []
    for i in range(rings):
        t = i / (rings - 1)
        c = bez(p0, p1, p2, t)
        tan = (bez(p0, p1, p2, min(t + 0.01, 1.0)) - c)
        if tan.length < 1e-6: tan = Vector((0, 0, -1))
        tan.normalize()
        w_axis = tan.cross(radial)
        if w_axis.length < 1e-4: w_axis = Vector((1, 0, 0))
        w_axis.normalize()
        n_axis = w_axis.cross(tan).normalized()
        r = profile[i]
        for j in range(seg):
            a = 2 * math.pi * j / seg
            # slightly flattened diamond-ish section: fuller top, flatter underside
            off = w_axis * (math.cos(a) * width * 0.5 * r) + n_axis * (math.sin(a) * thick * 0.5 * r)
            verts.append(tuple(c + off))
    for i in range(rings - 1):
        for j in range(seg):
            a, b = i*seg + j, i*seg + (j+1) % seg
            faces.append((a, b, b+seg, a+seg))
    faces.append(tuple(range(seg-1, -1, -1)))  # root cap
    faces.append(tuple(range((rings-1)*seg, rings*seg)))  # tip cap
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(HAIR_MAT)
    for p in me.polygons: p.use_smooth = True
    return ob

def dirv(theta_deg):
    t = math.radians(theta_deg)  # 0=front(-Y), 90=+X side, 180=back
    return Vector((math.sin(t), -math.cos(t), 0))

hair_parts = []

# ---------- inner cap shell (shaped bottom edge) ----------
C = Vector((0, 0.012, 1.586)); R = (0.095, 0.122, 0.117)
def cap_edge_z(theta_deg):
    # front high (forehead), sides mid, back lower
    c = math.cos(math.radians(theta_deg))  # 1 front, -1 back
    return 1.578 + 0.072 * c - 0.020 * abs(math.sin(math.radians(theta_deg)))
# front 1.605, side 1.525, back 1.485
verts, faces = [], []
NT, NP = 24, 6
for i in range(NT + 1):
    th = 360.0 * i / NT - 180.0
    d = dirv(th)
    ez = cap_edge_z(th)
    phi_max = math.acos(max(-1, min(1, (ez - C.z) / R[2])))
    for k in range(NP + 1):
        phi = phi_max * k / NP
        horiz = math.sin(phi) ** 0.55
        v = Vector((C.x + d.x * R[0] * horiz * 0.99,
                    C.y + d.y * R[1] * horiz,
                    C.z + R[2] * math.cos(phi)))
        verts.append(tuple(v))
for i in range(NT):
    for k in range(NP):
        a = i*(NP+1)+k; b = a+NP+1
        faces.append((a, b, b+1, a+1))
me = bpy.data.meshes.new("hair_cap"); me.from_pydata(verts, [], faces); me.update()
cap = bpy.data.objects.new("hair_cap", me); bpy.context.collection.objects.link(cap)
cap.data.materials.append(HAIR_MAT)
for p in me.polygons: p.use_smooth = True
mod = cap.modifiers.new("solid", "SOLIDIFY"); mod.thickness = 0.004; mod.offset = 0.0
bpy.context.view_layer.objects.active = cap
bpy.ops.object.modifier_apply(modifier=mod.name)
hair_parts.append(cap)

# ---------- bob shell clumps (back + sides), two layers ----------
def bob_clump(name, theta, layer):
    d = dirv(theta)
    backness = abs(theta) / 180.0
    tip_r = 0.116 + 0.006 * layer
    tip_z = (1.496 - 0.020 * backness) + 0.042 * layer + (0.010 if int(abs(theta)) % 40 == 15 else 0)
    root = Vector((d.x*0.048, 0.010 + d.y*0.054, 1.686 - 0.018*layer))
    mid = Vector((d.x*(0.120+0.006*layer), 0.010 + d.y*(0.130+0.006*layer), 1.585 - 0.010*layer))
    tip = Vector((d.x*tip_r, 0.006 + d.y*(tip_r+0.008), tip_z))
    return make_clump(name, root, mid, tip, 0.056 - 0.006*layer, 0.038, d)

for idx, th in enumerate([-155,-135,-115,-95,-75,-58,58,75,95,115,135,155,180]):
    hair_parts.append(bob_clump(f"hair_bob_{idx:02d}", th, 0))
for idx, th in enumerate([-145,-125,-105,-85,-66,66,85,105,125,145]):
    hair_parts.append(bob_clump(f"hair_bob2_{idx:02d}", th, 1))

# ---------- side locks (longer, framing face) ----------
for s, sgn in (("l", -1), ("r", 1)):
    d = dirv(42*sgn)
    hair_parts.append(make_clump(f"hair_sidelock_{s}",
        (sgn*0.056, -0.050, 1.668), (sgn*0.098, -0.064, 1.552),
        (sgn*0.095, -0.060, 1.445), 0.046, 0.030, d, seg=7, profile=FRINGE_PROFILE))
    hair_parts.append(make_clump(f"hair_wisp_{s}",
        (sgn*0.082, -0.030, 1.600), (sgn*0.108, -0.042, 1.510),
        (sgn*0.100, -0.036, 1.425), 0.020, 0.014, dirv(65*sgn)))

# ---------- fringe (v3: 9 narrower swept clumps + wisps, soft points) ----------
fringe_tips = [1.604, 1.592, 1.578, 1.566, 1.558, 1.562, 1.574, 1.590, 1.602]
for i in range(9):
    x = -0.070 + 0.0175 * i
    sweep = 0.014 + i * 0.0022
    hair_parts.append(make_clump(f"hair_fringe_{i}",
        (x*0.55 - 0.006, -0.070, 1.692), (x + sweep*0.6, -0.106, 1.630),
        (x + sweep, -0.103, fringe_tips[i]), 0.040, 0.026, Vector((0,-1,0)),
        seg=7, profile=FRINGE_PROFILE))
for i, x in enumerate([-0.048, -0.016, 0.016, 0.048]):  # wisps sealing gaps between fringe
    hair_parts.append(make_clump(f"hair_fringe_wisp_{i}",
        (x*0.6, -0.076, 1.678), (x + 0.010, -0.108, 1.612),
        (x + 0.018, -0.105, 1.552 + 0.008*abs(i-1.5)), 0.020, 0.016, Vector((0,-1,0)),
        profile=FRINGE_PROFILE))

# ---------- top sweep clumps (strand separation over crown) ----------
for idx, th in enumerate([-100, -55, -18, 18, 55, 100]):
    d = dirv(th)
    hair_parts.append(make_clump(f"hair_top_{idx}",
        (d.x*0.012, 0.010 + d.y*0.014, 1.704),
        (d.x*0.070, 0.010 + d.y*0.082, 1.694),
        (d.x*0.112, 0.008 + d.y*0.122, 1.602), 0.046, 0.028, d))

for idx, th in enumerate([-165, -143, -121, -99, 180, 99, 121, 143, 165]):  # v3 grooved back dome
    d = dirv(th)
    alt = idx % 2  # alternate protrusion/length -> strand grooves in silhouette+shading
    rr = 0.124 + 0.012 * alt
    hair_parts.append(make_clump(f"hair_backtop_{idx}",
        (d.x*0.018, 0.010 + d.y*0.022, 1.702),
        (d.x*(0.088+0.010*alt), 0.010 + d.y*(0.108+0.010*alt), 1.668 - 0.008*alt),
        (d.x*rr, 0.006 + d.y*(rr+0.010), 1.500 + 0.026*alt), 0.044, 0.034, d))

hair_parts.append(make_clump("hair_crownback", (0, 0.030, 1.708), (0, 0.114, 1.674),
    (0, 0.140, 1.548), 0.072, 0.036, Vector((0, 1, 0))))
for idx, th in enumerate([-30, -15, 0, 15, 30]):  # v3 seal hairline, no wide slabs
    d = dirv(th)
    hair_parts.append(make_clump(f"hair_fronttop_{idx}",
        (d.x*0.014 - 0.004, -0.010 + d.y*0.018, 1.704),
        (d.x*0.060 + 0.006, -0.004 + d.y*0.098, 1.674),
        (d.x*0.084 + 0.012, 0.000 + d.y*0.112, 1.600), 0.052, 0.030, d))
# groove fillers: fill shadow channel between crown clumps and cap (dark slit)
for idx, th in enumerate([-20, 0, 20]):
    d = dirv(th)
    hair_parts.append(make_clump(f"hair_groovefill_{idx}",
        (d.x*0.030 - 0.004, 0.004 + d.y*0.052, 1.702),
        (d.x*0.068 + 0.004, 0.002 + d.y*0.098, 1.684),
        (d.x*0.090 + 0.010, 0.004 + d.y*0.112, 1.632), 0.074, 0.042, d))

# ---------- stats / export hair only ----------
def stats(objs):
    tris, mn, mx = 0, [1e9]*3, [-1e9]*3
    for o in objs:
        o.data.calc_loop_triangles(); tris += len(o.data.loop_triangles)
        for v in o.data.vertices:
            w = o.matrix_world @ v.co
            for a in range(3):
                mn[a] = min(mn[a], w[a]); mx[a] = max(mx[a], w[a])
    return tris, mn, mx

tris, mn, mx = stats(hair_parts)
info = {"parts": len(hair_parts), "tris": tris,
        "bbox_min": [round(v,4) for v in mn], "bbox_max": [round(v,4) for v in mx],
        "size": [round(mx[a]-mn[a],4) for a in range(3)],
        "objects": [o.name for o in hair_parts]}
print("HAIR_STATS", json.dumps(info))
with open(os.path.join(OUT, "hair_stats.json"), "w") as f: json.dump(info, f, indent=1)

bpy.ops.object.select_all(action="DESELECT")
for o in hair_parts: o.select_set(True)
bpy.context.view_layer.objects.active = hair_parts[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "elyra_hair.glb"),
                          export_format="GLB", use_selection=True, export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "elyra_hair.blend"))

if os.environ.get("SKIP_RENDER"):
    print("SKIP_RENDER done"); raise SystemExit
# ---------- renders ----------
scene = bpy.context.scene
scene.render.engine = "CYCLES"; scene.cycles.samples = 10
scene.cycles.device = "CPU"; scene.render.resolution_x = 560; scene.render.resolution_y = 700
world = bpy.data.worlds.new("w"); scene.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.16,0.16,0.18,1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.55

def add_light(loc, energy):
    ld = bpy.data.lights.new("l", "SUN"); ld.energy = energy
    lo = bpy.data.objects.new("l", ld); lo.location = loc
    lo.rotation_euler = (Vector((0,0,1.0)) - Vector(loc)).to_track_quat("-Z","Y").to_euler()
    bpy.context.collection.objects.link(lo)
add_light((1.5,-2,3), 2.2); add_light((-2,1.5,2), 1.0); add_light((0,2.5,2.5), 0.8)

cam_data = bpy.data.cameras.new("cam"); cam_data.type = "ORTHO"
cam = bpy.data.objects.new("cam", cam_data); bpy.context.collection.objects.link(cam)
scene.camera = cam

def render(name, loc, target, ortho):
    cam.location = loc; cam_data.ortho_scale = ortho
    cam.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
    scene.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)

H = (0, 0, 1.565)
render("hair_head_front.png", (0,-1.2,1.565), H, 0.46)
render("hair_head_right.png", (1.2,0,1.565), H, 0.46)
render("hair_head_back.png", (0,1.2,1.565), H, 0.46)
render("hair_head_iso.png", (0.85,-0.85,1.95), H, 0.50)

# scratch fit on assembly (does not modify assembly files)
before = set(bpy.context.scene.objects)
bpy.ops.import_scene.gltf(filepath=ASSEMBLY)
for o in bpy.context.scene.objects:
    if o not in before and o.type == "MESH":
        o.data.materials.clear(); o.data.materials.append(BODY_MAT)
render("fit_head_front.png", (0,-1.2,1.565), H, 0.46)
render("fit_head_right.png", (1.2,0,1.565), H, 0.46)
render("fit_head_back.png", (0,1.2,1.565), H, 0.46)
render("fit_full_front.png", (0,-3,0.95), (0,0,0.92), 2.05)
print("DONE")
