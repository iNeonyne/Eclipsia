"""Shared helpers: materials (256px Closest), beveled boxes/cylinders with
weighted normals, box-projection UVs, ortho iso/front render, GLB export."""
import bpy, math, os, random
from mathutils import Vector
BASE = os.path.dirname(os.path.abspath(__file__)); TEX = os.path.join(BASE, 'textures')
EXPORT = []  # objects that go into the GLB (preview ground/lights/camera excluded)

def setup_scene(res=900, samples=32):
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.cameras, bpy.data.lights):
        for x in list(coll):
            if x.users == 0: coll.remove(x)
    EXPORT.clear()
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.samples = samples
    s.cycles.use_denoising = True; s.cycles.device = 'CPU'
    s.render.resolution_x = res; s.render.resolution_y = res
    s.world = bpy.data.worlds.new('W'); s.world.use_nodes = True
    s.world.node_tree.nodes['Background'].inputs[0].default_value = (0.62, 0.64, 0.66, 1)
    s.world.node_tree.nodes['Background'].inputs[1].default_value = 0.5
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'Medium High Contrast'
    return s

def mat(name, tex=None, color=(1, 1, 1, 1), rough=0.9, metal=0.0, emit=None, emit_s=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Roughness'].default_value = rough; bs.inputs['Metallic'].default_value = metal
    bs.inputs['Base Color'].default_value = color
    if tex:
        t = m.node_tree.nodes.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(os.path.join(TEX, tex)); t.interpolation = 'Closest'
        t.extension = 'REPEAT'
        m.node_tree.links.new(t.outputs['Color'], bs.inputs['Base Color'])
        bump = m.node_tree.nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = 0.22; bump.inputs['Distance'].default_value = 0.015
        m.node_tree.links.new(t.outputs['Color'], bump.inputs['Height'])
        m.node_tree.links.new(bump.outputs['Normal'], bs.inputs['Normal'])
    if emit:
        bs.inputs['Emission Color'].default_value = emit; bs.inputs['Emission Strength'].default_value = emit_s
    return m

def box_uv(o, density=0.75):
    """Box-projection UVs from local coords: consistent texel density on every
    face regardless of part size (primitive 0-1 UVs stretch per part)."""
    me = o.data; uv = me.uv_layers.active or me.uv_layers.new(name='UVMap')
    for poly in me.polygons:
        n = poly.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        u_ax, v_ax = [i for i in range(3) if i != ax]
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            uv.data[li].uv = (co[u_ax] * density, co[v_ax] * density)

def finish(o, m, bevel=0.0, jitter=0.0, rnd=None, uv_density=0.75, smooth_angle=None):
    if m: o.data.materials.append(m)
    if jitter and o.type == 'MESH':
        r = rnd or random
        for v in o.data.vertices:
            v.co.x += r.uniform(-jitter, jitter); v.co.y += r.uniform(-jitter, jitter)
            v.co.z += r.uniform(-jitter, jitter)
    if o.type == 'MESH' and uv_density: box_uv(o, uv_density)
    if bevel:
        mod = o.modifiers.new('Bevel', 'BEVEL'); mod.width = bevel; mod.segments = 2
        mod.limit_method = 'ANGLE'; mod.angle_limit = math.radians(30)
        mod.harden_normals = True; mod.use_clamp_overlap = True
        wn = o.modifiers.new('WeightedNormal', 'WEIGHTED_NORMAL')
        wn.mode = 'FACE_AREA'; wn.keep_sharp = True; wn.weight = 50; wn.thresh = 0.0
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.context.view_layer.objects.active = o
    if smooth_angle is not None:
        try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(smooth_angle))
        except Exception: bpy.ops.object.shade_smooth()
    else:
        bpy.ops.object.shade_smooth()  # smooth + weighted normals keep flats flat
    EXPORT.append(o)
    return o

def box(name, loc, dims, rot=(0, 0, 0), m=None, bevel=0.02, jitter=0.0, rnd=None, uv=0.75):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.name = name; o.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)  # before bevel
    return finish(o, m, bevel, jitter, rnd, uv)

def cyl(name, loc, radius, depth, rot=(0, 0, 0), m=None, verts=20, bevel=0.006, uv=0.75):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth,
                                        location=loc, rotation=rot)
    o = bpy.context.object; o.name = name
    return finish(o, m, bevel, 0.0, None, uv, smooth_angle=40)

def cyl_between(name, a, b, radius, m=None, verts=12):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=d.length,
                                        location=(a + b) / 2)
    o = bpy.context.object; o.name = name; o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    return finish(o, m, 0.005, 0.0, None, 0.75, smooth_angle=40)

def torus(name, loc, major, minor, rot=(0, 0, 0), m=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                     major_segments=24, minor_segments=8, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name
    return finish(o, m, 0.0, 0.0, None, 1.6, smooth_angle=50)

def blob(name, loc, scale, m=None, jitter=0.012, rnd=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o, m, 0.0, jitter, rnd, 1.4, smooth_angle=60)

def ground_disc(radius):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=0.05, location=(0, 0, -0.028))
    o = bpy.context.object; o.name = '_preview_ground'
    o.data.materials.append(mat('ground', None, (0.52, 0.53, 0.54, 1), 1.0))
    return o  # NOT in EXPORT

def lights_and_camera(scene, target, ortho):
    def light(name, typ, loc, energy, color, rot):
        ld = bpy.data.lights.new(name, typ); ld.energy = energy; ld.color = color
        if typ == 'SUN': ld.angle = 0.3
        o = bpy.data.objects.new(name, ld); scene.collection.objects.link(o)
        o.location = loc; o.rotation_euler = rot
    light('sun', 'SUN', (4, -3, 7), 3.4, (1, 0.90, 0.78),
          (math.radians(50), math.radians(15), math.radians(38)))
    light('fill', 'AREA', (-4, -5, 4), 380, (0.82, 0.88, 1.0),
          (math.radians(65), 0, math.radians(-35)))
    cam = bpy.data.cameras.new('cam'); cam.type = 'ORTHO'; cam.ortho_scale = ortho
    co = bpy.data.objects.new('cam', cam); scene.collection.objects.link(co); scene.camera = co
    return cam, co, Vector(target)

def render_views(scene, cam, co, target, prefix, ortho):
    def look():
        co.rotation_euler = (target - co.location).to_track_quat('-Z', 'Y').to_euler()
    for view, loc, scale in [('iso', (6.5, -6.5, target.z + 4.6), ortho),
                             ('front', (0, -9, target.z + 0.9), ortho * 1.02)]:
        co.location = loc; cam.ortho_scale = scale; look()
        scene.render.filepath = os.path.join(BASE, f'{prefix}_preview_{view}.png')
        bpy.ops.render.render(write_still=True)
        print('RENDERED', scene.render.filepath)

def save_and_export(scene, name):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE, name + '.blend'))
    bpy.ops.object.select_all(action='DESELECT')
    for o in EXPORT: o.select_set(True)
    bpy.context.view_layer.objects.active = EXPORT[0]
    bpy.ops.export_scene.gltf(filepath=os.path.join(BASE, name + '.glb'),
                              export_format='GLB', export_apply=True, export_yup=True,
                              use_selection=True)
    polys = sum(len(o.data.polygons) for o in EXPORT if o.type == 'MESH')
    print(f'DONE {name} export_objects={len(EXPORT)} base_polys={polys}')
