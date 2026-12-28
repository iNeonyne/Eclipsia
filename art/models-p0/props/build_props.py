#!/usr/bin/env python3
"""Eclipsia P0 street prop kit (batch B). Run inside Blender headless.
One shared 256px pixel atlas, one visual material (+amber emissive),
COL_ collision proxy per prop, origin ground centre, metres, Z-up.
"""
import bpy, bmesh, json, math, os, sys
from mathutils import Vector

OUT = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.join(OUT, "prop_atlas_256.png")
# atlas cells
WOOD,DWOOD,STONE,DSTONE,CREAM,RUST,NAVY,IRON,AMBER,MOSS,CLAY,STRAW,WATER,FOOD,GOLD,SHINGLE = range(16)

def clear():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.images):
        for b in list(coll):
            if b.users == 0: coll.remove(b)

def make_materials():
    img = bpy.data.images.load(ATLAS)
    def mat(name, emissive=False):
        m = bpy.data.materials.new(name); m.use_nodes = True
        bsdf = m.node_tree.nodes["Principled BSDF"]
        tex = m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image = img
        tex.interpolation = 'Closest'
        m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value = 0.9
        if emissive:
            m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = 1.6
        return m
    col = bpy.data.materials.new("COL_proxy"); col.use_nodes = True
    b = col.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.2,0.8,0.3,0.35)
    b.inputs["Alpha"].default_value = 0.35
    try: col.surface_render_method = 'DITHERED'
    except Exception: pass
    return mat("prop_atlas"), mat("prop_atlas_emissive", True), col

MAT = EMAT = CMAT = None
PARTS = []

def finish(obj, cell, emissive=False, flat_uv=False, sub=None):
    # remap UV into atlas cell (inset 2px), V flipped for image rows.
    # flat_uv: normalize each face to 0..1 first (cube UV is a cross layout,
    # so without this the banner cross smears into stripes).
    # sub: (x0,y0,x1,y1) fractions within cell, y from top (plain-navy area).
    cx, cy = cell % 4, cell // 4
    if sub:
        u0 = (cx*64 + sub[0]*64)/256; u1 = (cx*64 + sub[2]*64)/256
        v1 = 1-(cy*64 + sub[1]*64)/256; v0 = 1-(cy*64 + sub[3]*64)/256
    else:
        u0, u1 = (cx*64+2)/256, (cx*64+62)/256
        v1, v0 = 1-(cy*64+2)/256, 1-(cy*64+62)/256
    uv = obj.data.uv_layers.active
    if uv:
        if flat_uv:
            for poly in obj.data.polygons:
                us=[uv.data[li].uv.x for li in poly.loop_indices]
                vs=[uv.data[li].uv.y for li in poly.loop_indices]
                minu,maxu,minv,maxv=min(us),max(us),min(vs),max(vs)
                for li in poly.loop_indices:
                    p=uv.data[li].uv
                    p.x = (p.x-minu)/max(maxu-minu,1e-6)
                    p.y = (p.y-minv)/max(maxv-minv,1e-6)
        for loop in uv.data:
            loop.uv.x = u0 + loop.uv.x*(u1-u0)
            loop.uv.y = v0 + loop.uv.y*(v1-v0)
    obj.data.materials.append(EMAT if emissive else MAT)
    PARTS.append(obj)
    return obj

def box(name, loc, dims, cell, rot=(0,0,0), emissive=False, sub=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o, cell, emissive, flat_uv=True, sub=sub)

def cyl(name, loc, r1, r2, depth, cell, verts=8, rot=(0,0,0), emissive=False):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2,
        depth=depth, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name
    return finish(o, cell, emissive)

def sphere(name, loc, scale, cell, seg=6, rings=4):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o, cell)

def torus(name, loc, major, minor, cell, rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_segments=10, minor_segments=4,
        major_radius=major, minor_radius=minor, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name
    return finish(o, cell)

def prism(name, loc, w, d, h, cell, rotz=0.0):
    """Triangular prism, ridge along Y."""
    x,y = w/2, d/2
    verts = [(-x,-y,0),(x,-y,0),(0,-y,h),(-x,y,0),(x,y,0),(0,y,h)]
    faces = [(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4),(0,1,4,3)]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler.z = rotz
    # simple UVs: per-face 0..1
    uv = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for i, li in enumerate(poly.loop_indices):
            uv.data[li].uv = ((i%2), (i//2)%2)
    bpy.context.view_layer.objects.active = o
    return finish(o, cell, flat_uv=True)

def frustum(name, loc, w1, w2, d1, d2, h, cell):
    a,b,c,e = w1/2,w2/2,d1/2,d2/2
    verts=[(-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(-b,-e,h),(b,-e,h),(b,e,h),(-b,e,h)]
    faces=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); o.location=loc
    uv=me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for i,li in enumerate(poly.loop_indices):
            uv.data[li].uv=((i%2),(i//2)%2)
    return finish(o,cell,flat_uv=True)

# ---------------- props ----------------
def well():
    cyl("well_ring",(0,0,0.4),0.78,0.72,0.8,STONE,10)
    torus("well_rim",(0,0,0.82),0.7,0.11,DSTONE)
    cyl("well_water",(0,0,0.815),0.58,0.58,0.03,WATER,10)
    for sx in (-1,1):
        box("well_post",(sx*0.72,0,1.35),(0.14,0.14,1.9),DWOOD)
        box("well_brace",(sx*0.6,0,1.95),(0.09,0.09,0.55),DWOOD,rot=(0,sx*0.6,0))
    cyl("well_axle",(0,0,1.78),0.07,0.07,1.5,DWOOD,8,rot=(0,math.pi/2,0))
    cyl("well_crank",(0.85,0.14,1.78),0.03,0.03,0.3,IRON,6,rot=(math.pi/2,0,0))
    prism("well_roof",(0,0,2.15),1.9,1.5,0.55,SHINGLE)
    box("well_ridge",(0,0,2.72),(0.12,1.55,0.08),DWOOD)
    cyl("well_rope",(0,0,1.45),0.02,0.02,0.68,STRAW,6)
    cyl("well_bucket",(0,0,0.98),0.13,0.17,0.26,WOOD,8)
    cyl("well_bucket_band",(0,0,1.06),0.175,0.175,0.04,IRON,8)
    for i,(x,y) in enumerate([(-0.7,0.55),(0.75,0.4),(0.5,-0.7),(-0.55,-0.65)]):
        sphere("well_moss",(x,y,0.08),(0.22,0.18,0.09),MOSS)
    for i,(x,y) in enumerate([(0.95,-0.3),(-0.95,0.15),(0.2,0.95)]):
        sphere("well_stone",(x,y,0.07),(0.16,0.13,0.08),DSTONE)

def stall():
    for sx in (-1,1):
        for sy in (-1,1):
            box("stall_post",(sx*1.05,sy*0.55,1.05),(0.11,0.11,2.1),DWOOD)
    box("stall_counter",(0,0,0.55),(2.3,1.15,0.75),WOOD)
    for i in range(3):
        box("stall_counter_top",(-0.75+i*0.75,0,0.96),(0.72,1.25,0.07),DWOOD)
    box("stall_shelf",(0,0.42,1.35),(2.1,0.3,0.06),WOOD)
    # striped sloped awning: alternating cream/rust strips
    for i in range(6):
        cell = CREAM if i%2==0 else RUST
        box("stall_awning",(-1.05+i*0.42,0,2.32),(0.43,1.75,0.05),cell,rot=(0.32,0,0))
    box("stall_awning_bar",(0,-0.82,2.06),(2.35,0.07,0.07),DWOOD)
    # goods
    for i,x in enumerate((-0.85,-0.55,-0.25)):
        sphere("stall_bread",(x,-0.3,1.06),(0.15,0.1,0.08),FOOD)
    for i,(x,y) in enumerate([(0.25,-0.35),(0.45,-0.2),(0.35,-0.45),(0.6,-0.38)]):
        sphere("stall_apple",(x,y,1.05),(0.07,0.07,0.07),RUST if i%2 else MOSS)
    cyl("stall_bowl",(0.4,-0.32,1.0),0.16,0.22,0.09,CLAY,8)
    for x in (0.85,1.0):
        cyl("stall_pot",(x,-0.25,1.12),0.09,0.07,0.24,CLAY,8)
    for x in (-0.7,0.0,0.7):
        cyl("stall_herbs",(x,0.42,1.5),0.11,0.03,0.26,MOSS,7)
    for x in (-0.8,0.75):
        sphere("stall_sack",(x,-0.85,0.28),(0.3,0.26,0.3),STRAW)
    box("stall_crate",(-1.35,0.3,0.26),(0.52,0.52,0.52),WOOD,rot=(0,0,0.2))
    box("stall_lantern",(1.05,-0.62,1.75),(0.16,0.16,0.22),AMBER,emissive=True)
    cyl("stall_lantern_cap",(1.05,-0.62,1.9),0.15,0.04,0.1,IRON,4)

def lamp():
    cyl("lamp_base",(0,0,0.22),0.34,0.26,0.44,STONE,8)
    cyl("lamp_plinth",(0,0,0.5),0.2,0.16,0.14,DSTONE,8)
    cyl("lamp_pole",(0,0,1.65),0.055,0.045,2.2,IRON,8)
    for z in (0.85,2.35):
        cyl("lamp_collar",(0,0,z),0.09,0.09,0.09,IRON,8)
    # curved arm from 3 angled segments reaching +X
    cyl("lamp_arm1",(0.14,0,2.82),0.04,0.04,0.42,IRON,6,rot=(0,1.05,0))
    cyl("lamp_arm2",(0.38,0,2.98),0.035,0.035,0.4,IRON,6,rot=(0,1.35,0))
    cyl("lamp_drop",(0.56,0,2.9),0.025,0.025,0.22,IRON,6)
    box("lamp_glass",(0.56,0,2.62),(0.26,0.26,0.34),AMBER,emissive=True)
    for sx in (-1,1):
        for sy in (-1,1):
            box("lamp_frame",(0.56+sx*0.14,sy*0.14,2.62),(0.04,0.04,0.4),IRON)
    cyl("lamp_cap",(0.56,0,2.9),0.26,0.05,0.18,IRON,4)
    sphere("lamp_finial",(0.56,0,3.04),(0.05,0.05,0.07),GOLD)
    for x,y in ((0.3,0.2),(-0.28,0.15),(0.05,-0.32)):
        sphere("lamp_ivy",(x,y,0.12),(0.18,0.15,0.14),MOSS)

def fence_run():
    heights=[1.02,1.12,0.98,1.08]
    for i,h in enumerate(heights):
        x=-1.05+i*0.7
        box("fence_post",(x,0,h/2),(0.13,0.13,h),DWOOD,rot=(0,0,(i%2-0.5)*0.03))
        cyl("fence_cap",(x,0,h+0.05),0.11,0.02,0.1,WOOD,4)
    for z in (0.42,0.82):
        box("fence_rail",(0,0.09,z),(2.45,0.05,0.14),WOOD,rot=(0,0.012,0))
    for x in (-0.8,0.15,0.9):
        sphere("fence_moss",(x,0.12,0.07),(0.2,0.13,0.08),MOSS)
    for x in (-0.45,0.55):
        cyl("fence_grass",(x,-0.14,0.14),0.09,0.01,0.28,MOSS,6)
    sphere("fence_stone",(1.2,-0.15,0.06),(0.14,0.11,0.07),DSTONE)

def fence_gate():
    for sx in (-1,1):
        box("gate_post",(sx*0.72,0,0.62),(0.15,0.15,1.24),DWOOD)
        cyl("gate_cap",(sx*0.72,0,1.3),0.13,0.02,0.12,WOOD,4)
        # short fence stubs
        box("gate_stub_rail",(sx*1.05,0.08,0.8),(0.55,0.05,0.13),WOOD)
        box("gate_stub_rail2",(sx*1.05,0.08,0.42),(0.55,0.05,0.13),WOOD)
        box("gate_stub_post",(sx*1.28,0,0.5),(0.12,0.12,1.0),DWOOD)
    # gate leaf, slightly ajar (rotated about hinge approx via group offset parts)
    ang=0.28; hx=-0.62
    def gp(x,z):
        dx=x-hx; return (hx+dx*math.cos(ang), dx*math.sin(ang), z)
    for x in (-0.5,-0.17,0.17,0.5):
        p=gp(x,0.55); box("gate_picket",p,(0.11,0.05,1.0),WOOD,rot=(0,0,ang))
    for z in (0.3,0.82):
        p=gp(0,z); box("gate_rail",p,(1.25,0.05,0.13),DWOOD,rot=(0,0,ang))
    p=gp(0,0.56); box("gate_brace",p,(1.3,0.045,0.12),DWOOD,rot=(0,0.42,ang))
    # arched top: 3 segments
    for i,(x,z,rz) in enumerate([(-0.42,1.0,0.3),(0,1.07,0),(0.42,1.0,-0.3)]):
        p=gp(x,z); box("gate_arch",p,(0.5,0.05,0.11),WOOD,rot=(0,rz,ang))
    p=gp(0.52,0.62); torus("gate_ring",p,0.09,0.02,IRON,rot=(0,0,ang))
    for z in (0.35,0.85):
        box("gate_hinge",(-0.66,0.02,z),(0.14,0.06,0.07),IRON)
    for x,y in ((-0.9,-0.2),(0.95,-0.18),(-0.75,0.22)):
        sphere("gate_flower",(x,y,0.16),(0.09,0.09,0.09),CREAM)
        cyl("gate_stem",(x,y,0.07),0.03,0.01,0.14,MOSS,5)

def banner():
    cyl("banner_base",(0,0,0.18),0.36,0.28,0.36,STONE,8)
    cyl("banner_pole",(0,0,1.95),0.055,0.045,3.3,DWOOD,8)
    cyl("banner_collar",(0,0,0.7),0.09,0.09,0.1,IRON,8)
    cyl("banner_crossbar",(0,0,3.42),0.04,0.04,1.0,DWOOD,6,rot=(0,math.pi/2,0))
    sphere("banner_finial",(0,0,3.72),(0.09,0.09,0.12),GOLD)
    cyl("banner_spike",(0,0,3.86),0.035,0.0,0.16,GOLD,6)
    for sx in (-1,1):
        sphere("banner_knob",(sx*0.52,0,3.42),(0.055,0.055,0.055),GOLD)
    # ONE navy banner, small red cross in atlas cell
    box("banner_cloth",(0,0,2.62),(0.78,0.04,1.5),NAVY)
    for i,x in enumerate((-0.26,0,0.26)):
        box("banner_fray",(x,0,1.8),(0.2,0.035,0.18),NAVY,rot=(0,(i-1)*0.18,0))
    for sx in (-1,1):
        cyl("banner_rope",(sx*0.36,0,3.36),0.015,0.015,0.14,STRAW,5)
    sphere("banner_moss",(0.3,0.22,0.07),(0.18,0.14,0.07),MOSS)

def route_marker():
    box("marker_base",(0,0,0.09),(0.72,0.58,0.18),DSTONE)
    frustum("marker_body",(0,0,0.16),0.56,0.44,0.46,0.38,0.78,STONE)
    box("marker_cap",(0,0,1.0),(0.58,0.48,0.12),DSTONE,rot=(0,0,0.04))
    box("marker_band",(0,0,0.78),(0.5,0.42,0.14),NAVY,sub=(0.06,0.62,0.94,0.9))  # navy paint band, no cross/emblem
    # carved arrow on front (-Y): pale inset shaft + head
    box("marker_arrow_shaft",(-0.05,-0.215,0.48),(0.28,0.02,0.08),CREAM)
    prism("marker_arrow_head",(0.15,-0.215,0.41),0.15,0.02,0.15,CREAM)
    box("marker_notch",(0,-0.225,0.28),(0.08,0.03,0.12),DSTONE)
    for x,y in ((-0.34,0.2),(0.36,-0.15),(0.1,0.34)):
        sphere("marker_moss",(x,y,0.07),(0.17,0.13,0.07),MOSS)
    for x,y in ((-0.45,-0.25),(0.48,0.28)):
        sphere("marker_stone",(x,y,0.06),(0.13,0.1,0.06),STONE)
    cyl("marker_grass",(-0.42,0.05,0.13),0.08,0.01,0.26,MOSS,6)

def crates_barrels():
    def barrel(x,y):
        cyl("barrel_low",(x,y,0.18),0.27,0.32,0.36,WOOD,10)
        cyl("barrel_mid",(x,y,0.5),0.32,0.32,0.3,WOOD,10)
        cyl("barrel_top",(x,y,0.8),0.32,0.27,0.32,WOOD,10)
        cyl("barrel_lid",(x,y,0.98),0.26,0.26,0.05,DWOOD,10)
        for z in (0.22,0.78):
            cyl("barrel_band",(x,y,z),0.335,0.335,0.05,IRON,10)
    barrel(-0.62,0.18); barrel(-0.05,-0.42)
    def crate(x,y,z,s,rz):
        box("crate",(x,y,z),(s,s,s),WOOD,rot=(0,0,rz))
        for dz in (-s/2+0.05,s/2-0.05):
            box("crate_band",(x,y,z+dz),(s+0.03,s+0.03,0.08),DWOOD,rot=(0,0,rz))
    crate(0.55,0.3,0.27,0.54,0.1); crate(0.5,0.28,0.8,0.46,-0.14); crate(0.72,-0.35,0.22,0.44,0.3)
    sphere("sack",( -0.15,0.5,0.26),(0.28,0.24,0.28),STRAW)
    cyl("sack_neck",(-0.15,0.5,0.55),0.09,0.13,0.14,STRAW,7)
    # amphora
    cyl("amphora_body",(0.05,0.62,0.3),0.2,0.1,0.55,CLAY,9)
    cyl("amphora_neck",(0.05,0.62,0.66),0.09,0.13,0.18,CLAY,9)
    for x,y in ((-0.85,-0.35),(0.3,-0.7)):
        sphere("straw_tuft",(x,y,0.05),(0.17,0.14,0.07),STRAW)

def shared_table():
    for i in range(4):
        box("table_plank",(0,-0.36+i*0.24,0.78),(2.4,0.22,0.07),WOOD)
    box("table_runner",(0,0,0.83),(2.0,0.34,0.02),NAVY,sub=(0.06,0.62,0.94,0.9))  # plain navy runner, no emblem
    for sx in (-1,1):
        for sy in (-1,1):
            box("table_leg",(sx*1.05,sy*0.36,0.38),(0.12,0.12,0.76),DWOOD)
        box("table_stretcher",(sx*1.05,0,0.2),(0.08,0.72,0.08),DWOOD)
    for sy in (-1,1):
        box("bench_top",(0,sy*0.78,0.46),(2.1,0.3,0.06),WOOD)
        for sx in (-1,1):
            box("bench_leg",(sx*0.9,sy*0.78,0.22),(0.1,0.26,0.44),DWOOD)
    # soup pot centre
    cyl("pot",(0,0,0.98),0.24,0.2,0.28,IRON,10)
    cyl("pot_lid",(0,0,1.15),0.21,0.1,0.09,DSTONE,10)
    sphere("pot_knob",(0,0,1.23),(0.05,0.05,0.04),DWOOD)
    for sx in (-1,1):
        torus("pot_handle",(sx*0.27,0,1.02),0.07,0.018,IRON,rot=(0,math.pi/2,0))
    for x,y in ((-0.75,0.22),(-0.75,-0.22),(0.75,0.22),(0.75,-0.22)):
        cyl("bowl",(x,y,0.87),0.07,0.11,0.07,CLAY,8)
        cyl("soup",(x,y,0.905),0.09,0.09,0.015,FOOD,8)
    for x in (-0.45,0.48):
        sphere("bread",(x,0.28 if x<0 else -0.28,0.88),(0.16,0.09,0.07),FOOD)
    for x,y in ((-1.0,-0.25),(1.0,0.25)):
        cyl("mug",(x,y,0.89),0.055,0.05,0.11,CLAY,7)
    cyl("herbs",(0.35,0.3,0.9),0.07,0.02,0.14,MOSS,6)

PROPS = [
    ("west_prop_well", well, (1.7,1.7,2.75)),
    ("west_prop_market_stall", stall, (2.4,1.3,2.5)),
    ("west_prop_lamp_post", lamp, (0.75,0.6,3.05)),
    ("west_prop_fence_straight", fence_run, (2.5,0.25,1.2)),
    ("west_prop_fence_gate", fence_gate, (2.7,0.35,1.4)),
    ("west_prop_banner", banner, (1.1,0.8,3.95)),
    ("west_prop_route_marker", route_marker, (0.75,0.6,1.1)),
    ("west_prop_crates_barrels", crates_barrels, (1.9,1.5,1.05)),
    ("west_prop_shared_table", shared_table, (2.45,1.9,1.25)),
]

def tri_count(objs):
    dg = bpy.context.evaluated_depsgraph_get(); total = 0
    for o in objs:
        me = o.evaluated_get(dg).to_mesh()
        me.calc_loop_triangles(); total += len(me.loop_triangles)
    return total

def main():
    global MAT, EMAT, CMAT, PARTS
    report = []
    for name, fn, col_dims in PROPS:
        clear(); PARTS = []
        MAT, EMAT, CMAT = make_materials()
        fn()
        tris = tri_count(PARTS)
        # join visual parts into one mesh, origin stays world origin (ground centre)
        bpy.ops.object.select_all(action='DESELECT')
        for o in PARTS: o.select_set(True)
        bpy.context.view_layer.objects.active = PARTS[0]
        bpy.ops.object.join()
        visual = bpy.context.object; visual.name = name
        # collision proxy
        bpy.ops.mesh.primitive_cube_add(location=(0,0,col_dims[2]/2))
        col = bpy.context.object; col.name = "COL_" + name; col.dimensions = col_dims
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        col.data.materials.append(CMAT)
        col["collision_proxy"] = True
        # bounds
        bb = [visual.matrix_world @ Vector(c) for c in visual.bound_box]
        dims = [round(max(v[i] for v in bb)-min(v[i] for v in bb),3) for i in range(3)]
        zmin = round(min(v.z for v in bb),3)
        bpy.ops.object.select_all(action='SELECT')
        blend = os.path.join(OUT, name + ".blend")
        bpy.ops.wm.save_as_mainfile(filepath=blend)
        glb = os.path.join(OUT, name + ".glb")
        bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB',
            export_apply=True, export_yup=True)
        report.append({"name":name,"visual_tris":tris,"dims_m":dims,"z_min":zmin,
            "blend_bytes":os.path.getsize(blend),"glb_bytes":os.path.getsize(glb)})
        print("PROP", json.dumps(report[-1]))
    with open(os.path.join(OUT,"build_report.json"),"w") as f:
        json.dump(report,f,indent=2)

main()
