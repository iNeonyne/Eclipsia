import bpy, os, json, math
from mathutils import Vector

D = os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT = os.path.join(D, "assembly", "scarf-fix")
os.makedirs(OUT, exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D, "assembly", "elyra_mc_assembly.glb"))
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
for o in list(meshes):
    if 'scarf' in o.name:
        print("REMOVING", o.name)
        bpy.data.objects.remove(o, do_unlink=True)
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
print("KEPT", len(meshes))

# ---------- helpers ----------
def make_obj(name, verts, faces):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    return o

def solidify(o, t=0.004):
    m = o.modifiers.new("sol", 'SOLIDIFY'); m.thickness = t; m.offset = 0.0
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier=m.name)

def catmull(pts, samples):
    P = [Vector(p) for p in pts]
    P = [P[0]*2-P[1]] + P + [P[-1]*2-P[-2]]
    out = []
    segs = len(P) - 3
    for i in range(samples + 1):
        u = i / samples * segs
        k = min(int(u), segs - 1); f = u - k
        p0,p1,p2,p3 = P[k],P[k+1],P[k+2],P[k+3]
        out.append(0.5*((2*p1) + (-p0+p2)*f + (2*p0-5*p1+4*p2-p3)*f*f + (-p0+3*p1-3*p2+p3)*f*f*f))
    return out

def ribbon(name, spine_pts, w0, w1, cols=10, rows=44, fold_amp=0.016,
           fold_freq=2.2, twist=0.5, curl=0.35, spikes=(0.10,0.02,0.14,0.05,0.16,0.03,0.11),
           sway=0.02, phase=0.0):
    """Cloth strip: spine curve, width across X-ish, fold waves in Y,
    edges curl, tattered spike ends (per-column extra length)."""
    spine = catmull(spine_pts, rows)
    verts, faces = [], []
    for i, c in enumerate(spine):
        t = i / rows
        # tangent
        a = spine[max(i-1,0)]; b = spine[min(i+1,rows)]
        tan = (b - a); tan.normalize()
        # width dir: start X, twist around tangent as it falls
        wd = Vector((1,0,0))
        ang = twist * t + phase
        # rotate wd around tan (Rodrigues, small helper via quaternion)
        from mathutils import Quaternion
        wd = Quaternion(tan, ang) @ wd
        nd = tan.cross(wd); nd.normalize()  # cloth normal-ish
        width = w0*(1-t) + w1*t
        width *= 1.0 - 0.25*max(0.0, t-0.8)/0.2  # taper near end
        for j in range(cols+1):
            s = j/cols*2 - 1  # -1..1 across
            # tattered end: columns extend by spike profile near t=1
            ext = 0.0
            if t > 0.86:
                sp = spikes[min(int((s+1)/2*len(spikes)), len(spikes)-1)]
                ext = sp * (t-0.86)/0.14
            fold = math.sin(s*math.pi*fold_freq + t*5.0 + phase) * fold_amp * (0.35+0.65*t)
            edge_curl = curl * 0.03 * s*s
            p = c + wd*(s*width/2) + nd*(fold + edge_curl)
            p.z -= ext
            p.x += math.sin(t*3.1+phase)*sway*t
            verts.append(tuple(p))
    for i in range(rows):
        for j in range(cols):
            a = i*(cols+1)+j; b = a+1; c2 = a+cols+1; d = c2+1
            faces.append((a,b,d,c2))
    o = make_obj(name, verts, faces)
    solidify(o, 0.0035)
    return o

# ---------- cowl: soft lofted wrap with fold ripples, slimmer than before ----------
def cowl(name="scarf_cowl"):
    # profile: (z, rx, ry, centre_y) top->bottom->inner up
    prof = [
        (1.462, 0.070, 0.062, 0.004),
        (1.452, 0.108, 0.094, 0.002),
        (1.430, 0.134, 0.116, 0.000),
        (1.402, 0.146, 0.126, -0.002),
        (1.372, 0.144, 0.124, -0.002),
        (1.344, 0.132, 0.113, 0.000),
        (1.324, 0.112, 0.096, 0.002),
        (1.330, 0.088, 0.076, 0.004),
        (1.362, 0.068, 0.060, 0.005),
        (1.410, 0.060, 0.054, 0.005),
        (1.448, 0.062, 0.056, 0.004),
    ]
    segs = 72
    verts, faces = [], []
    for (z, rx, ry, cy) in prof:
        for i in range(segs):
            th = i/segs*2*math.pi
            # soft vertical fold ripples + diagonal wrap ridge
            rip = 1 + 0.035*math.sin(th*7 + z*14) + 0.02*math.sin(th*13 - z*9)
            ridge = 1 + 0.045*math.exp(-((math.sin(th - (z-1.32)*9))**2)/0.08)
            # drape: front-left (her right, -x,-y) hangs lower where tail leaves
            drape = -0.018*max(0.0, math.cos(th+2.35))**3 if z < 1.40 else 0.0
            x = math.cos(th)*rx*0.94*rip*ridge
            y = cy + math.sin(th)*ry*0.94*rip*ridge
            verts.append((x, y, z + drape + 0.004*math.sin(th*5+1.0)))
    R = len(prof)
    for r in range(R):
        r2 = (r+1) % R  # close profile loop (watertight)
        for i in range(segs):
            a = r*segs+i; b = r*segs+(i+1)%segs; c2 = r2*segs+i; d = r2*segs+(i+1)%segs
            faces.append((a,b,d,c2))
    o = make_obj(name, verts, faces)
    return o

def wrap_band(name, zc, tilt, phase, R=0.140, tube=0.020):
    """Diagonal wrap fold: tube following a tilted ellipse around neck."""
    segs, ring = 64, 10
    verts, faces = [], []
    for i in range(segs):
        th = i/segs*2*math.pi
        cx = math.cos(th)*R*1.02
        cy = math.sin(th)*R*0.88
        cz = zc + tilt*math.cos(th+phase) + 0.006*math.sin(th*6)
        # frame approx: radial out + z
        out = Vector((math.cos(th), math.sin(th)*0.88, 0)); out.normalize()
        up = Vector((0,0,1))
        for j in range(ring):
            a = j/ring*2*math.pi
            p = Vector((cx,cy,cz)) + out*(math.cos(a)*tube) + up*(math.sin(a)*tube*0.72)
            verts.append(tuple(p))
    for i in range(segs):
        for j in range(ring):
            a = i*ring+j; b = i*ring+(j+1)%ring
            c2 = ((i+1)%segs)*ring+j; d = ((i+1)%segs)*ring+(j+1)%ring
            faces.append((a,b,d,c2))
    return make_obj(name, verts, faces)

scarf_parts = []
scarf_parts.append(cowl())
scarf_parts.append(wrap_band("scarf_wrap1", 1.408, 0.034, 0.6, R=0.136, tube=0.024))
scarf_parts.append(wrap_band("scarf_wrap2", 1.362, -0.028, 2.4, R=0.132, tube=0.021))

# ---------- tails (art: long, flowing, tattered; centre back clear) ----------
# Front tail: her right side (x<0), from cowl front down outside dress to ankle.
scarf_parts.append(ribbon("scarf_tail_front",
    [(-0.085,-0.085,1.400),(-0.135,-0.105,1.260),(-0.158,-0.098,1.080),
     (-0.168,-0.082,0.880),(-0.178,-0.066,0.680),(-0.190,-0.052,0.480),
     (-0.198,-0.040,0.300)],
    w0=0.118, w1=0.094, fold_amp=0.027, twist=0.95, phase=0.4,
    spikes=(0.16,0.04,0.20,0.07,0.13,0.02,0.09)))
# Back main tail: offset left of spine (x<0 inner edge ~-0.055), to calf.
scarf_parts.append(ribbon("scarf_tail_back_main",
    [(-0.095,0.095,1.405),(-0.112,0.128,1.250),(-0.118,0.142,1.060),
     (-0.124,0.152,0.860),(-0.132,0.160,0.660),(-0.140,0.166,0.480),
     (-0.146,0.170,0.340)],
    w0=0.124, w1=0.100, fold_amp=0.028, twist=-0.75, phase=1.7,
    spikes=(0.12,0.03,0.18,0.06,0.15,0.02,0.08)))
# Back second tail: her left (x>0), shorter, to below knee/calf.
scarf_parts.append(ribbon("scarf_tail_back_side",
    [(0.098,0.092,1.398),(0.120,0.122,1.260),(0.130,0.138,1.090),
     (0.138,0.150,0.900),(0.146,0.158,0.720),(0.152,0.164,0.560)],
    w0=0.110, w1=0.090, fold_amp=0.026, twist=0.85, phase=3.1,
    spikes=(0.09,0.02,0.14,0.05,0.11,0.03,0.07)))

for o in scarf_parts:
    o["elyra_group"] = "scarf_fix"
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']

# ---------- grey wire materials (same style as assembly) ----------
def mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.85
    wf = m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value = 0.0012
    mix = m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (*rgb,1); mix.inputs[2].default_value = (0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"], mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    return m

shade = {"body":(0.46,0.46,0.48),"dress":(0.13,0.13,0.15),
         "boots_gloves":(0.19,0.19,0.21),"daggers_spine":(0.34,0.34,0.37)}
mats = {k: mat("grey_"+k, v) for k,v in shade.items()}
m_scarf = mat("grey_scarf", (0.22,0.22,0.26))
m_halo = mat("grey_halo", (0.42,0.42,0.45)); m_halo_d = mat("grey_halo_d", (0.30,0.30,0.33))
m_core = mat("grey_core", (0.58,0.58,0.61)); m_blade = mat("grey_blade", (0.60,0.60,0.63))
for o in meshes:
    if o.name.startswith("scarf_"):
        m = m_scarf
    elif "spine_cores" in o.name: m = m_core
    elif "dagger" in o.name and "blade" in o.name: m = m_blade
    elif "__halo" in o.name or "__details" in o.name: m = m_halo
    elif "__engraving" in o.name or "__glyphs" in o.name: m = m_halo_d
    else:
        g = o.name.split("__")[0]
        m = mats.get(g, mats["body"])
    o.data.materials.clear(); o.data.materials.append(m)

# ---------- stats ----------
def bbox(objs):
    pts = []
    for o in objs: pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = [min(p[i] for p in pts) for i in range(3)]
    mx = [max(p[i] for p in pts) for i in range(3)]
    return {"min":[round(v,4) for v in mn],"max":[round(v,4) for v in mx],
            "size":[round(mx[i]-mn[i],4) for i in range(3)]}
bpy.context.view_layer.update()
stats = {"scarf_parts": {}, "total_parts": len(meshes)}
for o in scarf_parts:
    stats["scarf_parts"][o.name] = {
        "tris": sum(len(p.vertices)-2 for p in o.data.polygons), "bbox": bbox([o])}
stats["scarf_bbox"] = bbox(scarf_parts)
stats["total_tris"] = sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in meshes)
stats["assembly_bbox"] = bbox(meshes)
print("STATS", json.dumps(stats))
with open(os.path.join(OUT,"scarf_fix_stats.json"),"w") as fh: json.dump(stats,fh,indent=1)

bpy.ops.object.select_all(action='DESELECT')
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_assembly_scarf_fix.glb"),
    export_format='GLB', use_selection=True, export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_assembly_scarf_fix.blend"))
print("EXPORTED")

# ---------- render quad + back (same setup as assembly) ----------
center = Vector((0,0,0.92))
def area(name, loc, power):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = power; o.data.size = 2.5
    o.rotation_euler = (center-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),260); area("fill",(-2.4,-2.2,1.3),120)
area("rim",(0,2.8,2.7),240); area("back",(1.5,3,2),210)
w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.30
s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 8
s.cycles.use_denoising = True; s.view_settings.view_transform = 'AgX'
bpy.ops.object.camera_add(); cam = bpy.context.object; s.camera = cam; cam.data.type = 'ORTHO'
views = {
 "front": ((0,-6,0.92),2.0,(0,0,0.92),(560,840)),
 "right": ((6,0,0.92),2.0,(0,0,0.92),(560,840)),
 "back":  ((0,6,0.92),2.0,(0,0,0.92),(560,840)),
 "top":   ((0,0,6),1.1,(0,0,0),(700,700)),
 "iso":   ((3.2,-3.2,2.4),2.1,(0,0,0.88),(700,840)),
}
for name,(loc,scale,tgt,res) in views.items():
    cam.location = loc; cam.data.ortho_scale = scale
    cam.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x, s.render.resolution_y = res
    s.render.filepath = os.path.join(OUT, f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED", name)
print("DONE")
