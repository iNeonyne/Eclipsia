"""Elyra hair+face lane: white bob clumps fitted to Base_Female.vrm head.
Head measured from VRM Face mesh (glTF Y-up, front -Z):
 x[-0.108,0.108] y[1.354,1.587] z[-0.107 nose,0.041 back]
Blender glTF import: (x,-z,y) so front=+Y, nose y=+0.107. Head centre ~(0,+0.028,1.475).
Canon: short white bob chin-length, sharp fringe ABOVE red eyes, 10-30 large
tapered clumps, painted highlight band, back mass clears scarf/cloak.
Outputs (this dir): elyra_hair.glb, preview_front/iso/back.png, textures.
Candidate only."""
import bpy, math, os
from mathutils import Vector

OUT = os.path.expanduser("~/workspace/your_files/elyra-vroid-parallel/hair")
VRM = os.path.expanduser("~/workspace/your_files/vroid-elyra-base/downloads/Base_Female.vrm")
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)

# ---------- textures (painted bands, exported in GLB) ----------
def make_tex(name, w, h, fn):
    img = bpy.data.images.new(name, w, h, alpha=False)
    px = []
    for y in range(h):
        for x in range(w):
            px.extend(fn(x/(w-1), y/(h-1)))
    img.pixels = px
    img.filepath_raw = os.path.join(OUT, name + ".png")
    img.file_format = 'PNG'; img.save(); img.pack()
    return img

def hair_px(u, v):
    # v: 0 root -> 1 tip. Cool shadow root, bright highlight band ~0.55-0.75, soft tip shadow.
    stops = [(0.0,(0.58,0.62,0.76)),(0.35,(0.84,0.86,0.93)),(0.58,(1.0,1.0,1.0)),
             (0.78,(0.96,0.96,0.99)),(1.0,(0.72,0.76,0.88))]
    for (v0,c0),(v1,c1) in zip(stops, stops[1:]):
        if v <= v1:
            t = (v-v0)/max(v1-v0,1e-6)
            c = tuple(c0[i]+(c1[i]-c0[i])*t for i in range(3)); break
    else: c = stops[-1][1]
    edge = 0.78 + 0.22*math.sin(u*math.pi)  # darker clump edges -> separation
    return (c[0]*edge, c[1]*edge, c[2]*edge, 1.0)

def iris_px(u, v):
    dx, dy = u-0.5, v-0.5; r = math.hypot(dx,dy)*2
    if r < 0.28: c = (0.05,0.01,0.02)                      # pupil
    elif r < 0.85:
        t = (r-0.28)/0.57
        c = (0.55+0.35*t, 0.03+0.05*t, 0.06+0.04*t)        # deep red -> Eye Red #CB1E2E-ish rim
        if abs(math.atan2(dy,dx)) < 0.5 and r > 0.4: c = (0.85,0.12,0.16)  # glow wedge
    elif r < 0.97: c = (0.25,0.02,0.04)                    # limbal ring
    else: c = (0.96,0.95,0.94)                             # sclera edge
    if math.hypot(u-0.38, v-0.66) < 0.07: c = (1,1,1)     # highlight
    return (*c, 1.0)

hair_img = make_tex("elyra_hair_band", 128, 256, hair_px)
iris_img = make_tex("elyra_eye_iris_red", 256, 256, iris_px)

def principled(name, img=None, color=(1,1,1,1), rough=0.55, emit=None, emit_s=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Base Color"].default_value = color
    if img:
        tex = m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image = img
        m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    if emit:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1)
        bsdf.inputs["Emission Strength"].default_value = emit_s
    return m

hair_mat = principled("elyra_hair_white", hair_img, rough=0.5)
hair_mat.use_backface_culling = False  # cap shell underside

# ---------- clump loft ----------
CENTER = Vector((0.0, 0.028, 1.475)); RX, RY = 0.119, 0.095
verts, faces, uvs = [], [], []
def clump(a_deg, tip_z, width, sweep=0.0, root_z=1.585, bulge=1.0, tip_in=0.90):
    """a: azimuth deg, 0=front(+Y), 90=side(+X), 180=back. Spine root->tip, 6-gon rings."""
    a = math.radians(a_deg)
    out = Vector((math.sin(a), math.cos(a), 0))
    wid = Vector((math.cos(a), -math.sin(a), 0))
    # (z, radial scale, width scale, thick)
    prof = [(root_z, 0.34, 0.50, 0.010),
            (root_z-(root_z-tip_z)*0.28, 0.78*bulge, 1.0, 0.021),
            (root_z-(root_z-tip_z)*0.60, 0.99*bulge, 0.94, 0.020),
            (root_z-(root_z-tip_z)*0.86, 0.96*bulge, 0.60, 0.014)]
    rings = []
    for i,(z, rs, ws, th) in enumerate(prof):
        c = Vector((CENTER.x + out.x*RX*rs, CENTER.y + out.y*RY*rs, z))
        c += wid * (sweep * (i/(len(prof)))**2)
        ring = []
        for k in range(6):
            t = k/6*2*math.pi
            p = c + wid*(math.cos(t)*width*0.5*ws) + out*(math.sin(t)*th)
            ring.append(len(verts)); verts.append(tuple(p))
            uvs.append((k/6, i/len(prof)))
        rings.append(ring)
    tip = Vector((CENTER.x + out.x*RX*tip_in*bulge, CENTER.y + out.y*RY*tip_in*bulge, tip_z)) + wid*sweep
    tip_i = len(verts); verts.append(tuple(tip)); uvs.append((0.5, 1.0))
    for r0, r1 in zip(rings, rings[1:]):
        for k in range(6):
            faces.append((r0[k], r0[(k+1)%6], r1[(k+1)%6], r1[k]))
    for k in range(6):
        faces.append((rings[-1][k], rings[-1][(k+1)%6], tip_i))
    faces.append(tuple(reversed(rings[0])))  # root cap (hidden in cap)

# fringe: 5 sharp bangs, tips 1.495-1.520 (eyes ~1.455 -> clear), centre longest, slight sweep
for a, tz, w, sw in [(-52,1.508,0.048,-0.006),(-26,1.492,0.055,-0.003),(0,1.483,0.057,0.004),
                     (26,1.495,0.055,0.006),(52,1.510,0.048,0.008)]:
    clump(a, tz, w, sweep=sw, root_z=1.590, bulge=0.96)
# side locks: 3/side framing face to chin/jaw, never covering face
for s in (-1,1):
    clump(s*72, 1.375, 0.044, sweep=s*0.004, root_z=1.585)
    clump(s*92, 1.355, 0.050, sweep=s*0.002, root_z=1.590)
    clump(s*112, 1.365, 0.048, root_z=1.585)
# back mass: 7 chopped clumps, tips 1.350-1.385 (above scarf wrap ~1.33, clears cloak)
for a, tz, w in [(132,1.375,0.048),(150,1.355,0.052),(166,1.380,0.050),(180,1.350,0.054),
                 (194,1.380,0.050),(210,1.355,0.052),(228,1.375,0.048)]:
    clump(a, tz, w, root_z=1.590)

me = bpy.data.meshes.new("elyra_hair_clumps")
me.from_pydata(verts, [], faces); me.update()
uv = me.uv_layers.new(name="UVMap")
for loop in me.loops: uv.data[loop.index].uv = uvs[loop.vertex_index]
for p in me.polygons: p.use_smooth = True
clumps = bpy.data.objects.new("elyra_hair_clumps", me)
bpy.context.collection.objects.link(clumps); me.materials.append(hair_mat)

# ---------- hair cap (scalp shell under clumps) ----------
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=1.0,
    location=(CENTER.x, CENTER.y+0.004, CENTER.z+0.006))
cap = bpy.context.object; cap.name = "elyra_hair_cap"; cap.scale = (0.117, 0.093, 0.122)
bpy.ops.object.transform_apply(scale=True)
import bmesh
bm = bmesh.new(); bm.from_mesh(cap.data)
kill = [v for v in bm.verts if v.co.z < 1.448 or (v.co.y > 0.075 and v.co.z < 1.525)]
bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(cap.data); bm.free()
cap.data.materials.append(hair_mat)
# cap UVs: v by height so band texture shades it too
uv = cap.data.uv_layers.active or cap.data.uv_layers.new(name="UVMap")
for loop in cap.data.loops:
    v = cap.data.vertices[loop.vertex_index].co
    uv.data[loop.index].uv = (0.5, max(0.0, min(1.0, (1.60-v.z)/0.20)))
for p in cap.data.polygons: p.use_smooth = True

# ---------- preview only: VRoid face + red iris discs (NOT exported) ----------
bpy.ops.import_scene.gltf(filepath=VRM)
keep = []
for o in list(bpy.data.objects):
    if o.name.startswith("Face"):
        keep.append(o)
    elif o not in (clumps, cap):
        bpy.data.objects.remove(o, do_unlink=True)
skin = principled("preview_skin", color=(0.93,0.74,0.64,1), rough=0.65)
for o in keep:
    if o.type == 'MESH':
        o.data.materials.clear(); o.data.materials.append(skin)
iris_mat = principled("elyra_eye_red", iris_img, rough=0.25, emit=(0.45,0.02,0.04), emit_s=0.18)
for s in (-1,1):
    bpy.ops.mesh.primitive_circle_add(vertices=24, radius=0.0095, fill_type='NGON',
        location=(s*0.036, 0.0905, 1.458), rotation=(math.radians(-90),0,0))
    d = bpy.context.object; d.name = f"preview_iris_{'L' if s<0 else 'R'}"
    d.data.materials.append(iris_mat)
    uv = d.data.uv_layers.new(name="UVMap")
    for loop in d.data.loops:
        v = d.data.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = (v.x/0.019+0.5, v.y/0.019+0.5)

# ---------- scene, cameras, renders ----------
world = bpy.data.worlds.new("W"); bpy.context.scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.16,0.16,0.20,1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.35
for loc, energy, size in [((0.6,0.8,2.2),14,0.6),((-0.7,0.4,1.7),6,0.8),((0,-0.8,2.0),9,0.6)]:
    ld = bpy.data.lights.new("L",'AREA'); ld.energy=energy; ld.shape='DISK'; ld.size=size
    lo = bpy.data.objects.new("L",ld); lo.location=loc
    lo.rotation_euler = (Vector((0,0.02,1.46))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    bpy.context.collection.objects.link(lo)
cam_data = bpy.data.cameras.new("C"); cam_data.lens = 55
cam = bpy.data.objects.new("C", cam_data); bpy.context.collection.objects.link(cam)
bpy.context.scene.camera = cam
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.device = 'CPU'; sc.cycles.use_denoising = True
sc.render.resolution_x = sc.render.resolution_y = 560
sc.view_settings.view_transform = 'Standard'
target = Vector((0,0.02,1.455))
for name, loc in [("preview_front",(0,0.78,1.47)), ("preview_iso",(0.52,0.58,1.86)),
                  ("preview_back",(0.35,-0.68,1.72))]:
    cam.location = loc
    cam.rotation_euler = (target-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)

# ---------- export hair only ----------
bpy.ops.object.select_all(action='DESELECT')
clumps.select_set(True); cap.select_set(True)
bpy.context.view_layer.objects.active = clumps
tris = sum(len(p.vertices)-2 for o in (clumps,cap) for p in o.data.polygons)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_hair.glb"),
    export_format='GLB', use_selection=True, export_apply=True, export_yup=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_hair.blend"))
print(f"HAIR_DONE clumps=18 tris={tris} cap_polys={len(cap.data.polygons)}")
