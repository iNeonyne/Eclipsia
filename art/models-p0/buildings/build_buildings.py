"""Eclipsia P0 buildings batch A: inn (B4), Alba cottage (B5), Briarford shrine (B2).
Script-driven Blender headless. Candidates, not final. 1 unit = 1 m, front = -Y,
origin ground centre. Playbooks 03/69/04/41 (sections): silhouette-first,
2m module, 3m storey, ~40deg roof, 64px/m pixel textures (Closest), COL + LOD1.
"""
import bpy, bmesh, math, os, random, json
from mathutils import Vector

OUT = os.path.expanduser("~/workspace/your_files/models-p0/buildings")
TEX = os.path.join(OUT, "textures")
os.makedirs(TEX, exist_ok=True)
R = random.Random(7)

# ---------- procedural pixel textures (128px, palette ramps, clustered noise) ----------
def hx(c):
    return tuple(((int(c[i:i+2], 16)/255 + 0.055)/1.055)**2.4
                 if int(c[i:i+2], 16)/255 > 0.04045 else int(c[i:i+2], 16)/255/12.92
                 for i in (0, 2, 4))
def shade(c, f): return tuple(max(0, min(1, v*f)) for v in c)
def noise(x, y, s=4, seed=0):
    return random.Random((x//s)*73856093 ^ (y//s)*19349663 ^ seed*83492791).random()

def pattern(kind, x, y):
    n = noise(x, y, 4, hash(kind) % 97)
    if kind == "plaster":
        base = hx("efe3c8"); f = 0.92 + n*0.14
        if (x*7+y*13) % 89 == 0: f *= 0.82
        return shade(base, f)
    if kind == "plaster_warm":
        return shade(hx("eed9b4"), 0.92 + n*0.14)
    if kind == "stone":
        row, off = y//21, (x + (32 if (y//21) % 2 else 0)) % 42
        if y % 21 < 3 or off < 3: return hx("8a7d68")
        return shade(hx("cbbfa5"), 0.85 + noise(x, y, 6, row)*0.3)
    if kind == "marble":
        v = abs(math.sin((x*0.7+y*1.9)/9.0 + noise(x, y, 16, 3)*2))
        base = hx("e9e6da") if v > 0.18 else hx("b9b4a4")
        return shade(base, 0.94 + n*0.1)
    if kind == "timber":
        if x % 32 < 3: return hx("3e2a1a")
        return shade(hx("6b4a2e"), 0.82 + noise(x, y, 3, x//32)*0.36)
    if kind == "planks":
        if y % 26 < 3: return hx("45301e")
        return shade(hx("7d5a38"), 0.84 + noise(x, y, 3, y//26)*0.32)
    if kind == "tile":  # terracotta, house anchor
        row = y//18
        if y % 18 < 3 or (x + (16 if row % 2 else 0)) % 32 < 3: return hx("7e3b28")
        return shade(hx("c46a42"), 0.82 + noise(x, y, 5, row)*0.4)
    if kind == "slate":
        row = y//18
        if y % 18 < 3 or (x + (16 if row % 2 else 0)) % 32 < 3: return hx("333c46")
        return shade(hx("6b7f92"), 0.82 + noise(x, y, 5, row)*0.36)
    if kind == "thatch":
        streak = noise(x, 0, 2, 11)
        f = 0.72 + streak*0.5 + (0.12 if y % 24 < 4 else 0)
        if noise(x, y, 8, 5) > 0.91: return shade(hx("6f7a44"), f)  # moss
        return shade(hx("bb9254"), f)
    if kind == "brick":
        row, off = y//16, (x + (24 if (y//16) % 2 else 0)) % 48
        if y % 16 < 3 or off < 3: return hx("cbb99e")
        return shade(hx("9c5a44"), 0.82 + noise(x, y, 5, row)*0.36)
    if kind == "banner":  # navy, small red cross, gold border (max 1/prop)
        if x < 6 or x > 121 or y < 6 or y > 121: return hx("c9a44c")
        if 56 <= x <= 71 and 34 <= y <= 93 or 44 <= x <= 83 and 56 <= y <= 71:
            return hx("b03030")
        return shade(hx("1d2c52"), 0.9 + n*0.2)
    if kind == "sign":  # blank hanging sign: planks + border, no text
        if x < 8 or x > 119 or y < 8 or y > 119: return hx("4a3320")
        if y % 32 < 3: return hx("5d4128")
        return shade(hx("8a683f"), 0.88 + n*0.24)
    if kind == "window":
        if x % 32 < 4 or y % 32 < 4: return hx("3a2a1c")
        return shade(hx("ffb84d"), 0.85 + noise(x, y, 8, 2)*0.3)
    if kind == "door":
        if x % 26 < 3: return hx("33241a")
        if y in (20, 21, 22, 104, 105, 106): return hx("2e2e33")
        return shade(hx("1f8a96"), 0.82 + noise(x, y, 3, x//26)*0.36)
    return hx("888888")

MATS = {}
def make_mat(name, kind=None, color=None, emissive=None, estr=0.0, rough=0.92):
    m = bpy.data.materials.new("mat_briar_" + name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = 0.0
    if kind:
        img = bpy.data.images.new("tex_briar_" + kind + "_128", 128, 128)
        px = []
        for y in range(128):
            for x in range(128):
                r, g, b = pattern(kind, x, y)
                px += [r**0.62, g**0.62, b**0.62, 1.0]
        img.pixels = px
        img.filepath_raw = os.path.join(TEX, "tex_briar_" + kind + "_128.png")
        img.file_format = 'PNG'; img.save(); img.pack()
        tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = img; tex.interpolation = 'Closest'
        m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    elif color:
        bsdf.inputs["Base Color"].default_value = (*hx(color), 1)
    if emissive:
        bsdf.inputs["Emission Color"].default_value = (*hx(emissive), 1)
        bsdf.inputs["Emission Strength"].default_value = estr
    MATS[name] = m; return m

def setup_mats():
    MATS.clear()
    for k in ("plaster", "plaster_warm", "stone", "marble", "timber", "planks",
              "slate", "tile", "thatch", "brick", "banner", "sign", "door"):
        make_mat(k, kind=k)
    make_mat("window", kind="window", emissive="ff9a2e", estr=1.6)
    make_mat("lantern", color="ffcf7a", emissive="ffa63e", estr=3.0)
    make_mat("crystal", color="f4f8ff", emissive="dfeaff", estr=2.2, rough=0.25)
    make_mat("gold", color="c9a44c", rough=0.45)
    make_mat("iron", color="34363c", rough=0.6)
    make_mat("leaf", color="4f9440")
    make_mat("leaf_dark", color="35703a")
    make_mat("teal", color="1f8a96")
    make_mat("rose", color="c2445e")
    make_mat("flower", color="e8e3f0")
    make_mat("log_end", color="c8a878")
    make_mat("clay", color="a05f43")

# ---------- geometry helpers ----------
PARTS = []      # (obj, matname, keep_separate_name or None)
def reg(ob, mat, keep=None):
    if mat: ob.data.materials.append(MATS[mat])
    PARTS.append((ob, mat, keep)); return ob

def box(name, loc, dims, mat, rot=(0, 0, 0), bevel=0.0, keep=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name; ob.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if keep in ("banner", "sign"):
        uv = ob.data.uv_layers.active
        for poly in ob.data.polygons:
            for i, li in enumerate(poly.loop_indices):
                uv.data[li].uv = ((i % 2), (i // 2) % 2)
    if bevel:
        mod = ob.modifiers.new("bev", 'BEVEL'); mod.width = bevel; mod.segments = 1
        bpy.context.view_layer.objects.active = ob
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return reg(ob, mat, keep)

def cyl(name, loc, radius, depth, mat, verts=12, rot=(0, 0, 0), keep=None, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=radius,
        radius2=radius if r2 is None else r2, depth=depth, location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name
    return reg(ob, mat, keep)

def blob(name, loc, scale, mat, subdiv=2, keep=None):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=subdiv, radius=1, location=loc)
    ob = bpy.context.object; ob.name = name; ob.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return reg(ob, mat, keep)

def prism(name, cx, cy, z0, w, d, h, mat, keep=None):
    """Gable prism, ridge along X at cy."""
    hw, hd = w/2, d/2
    v = [(cx-hw, cy-hd, z0), (cx+hw, cy-hd, z0), (cx+hw, cy+hd, z0), (cx-hw, cy+hd, z0),
         (cx-hw, cy, z0+h), (cx+hw, cy, z0+h)]
    f = [(0, 1, 5, 4), (2, 3, 4, 5), (3, 0, 4), (1, 2, 5), (3, 2, 1, 0)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    uv = me.uv_layers.new(name="UVMap")
    for loop in me.loops: uv.data[loop.index].uv = (0.5, 0.5)
    # simple per-face 0..1 UVs
    for poly in me.polygons:
        for li in poly.loop_indices:
            uv.data[li].uv = (0.5, 0.5)
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    return reg(ob, mat, keep)

def crystal(name, loc, r, h, keep):
    """Elongated octahedron, flat facets."""
    x, y, z = loc
    v = [(x, y, z+h/2), (x, y, z-h/2)] + \
        [(x+r*math.cos(a), y+r*math.sin(a), z) for a in (0, math.pi/2, math.pi, 3*math.pi/2)]
    f = [(0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 2), (1, 3, 2), (1, 4, 3), (1, 5, 4), (1, 2, 5)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    uv = me.uv_layers.new(name="UVMap")
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    return reg(ob, "crystal", keep)

def window(cx, cy, cz, w, h, facing="-y", shutters=True, flowers=False):
    """Frame + emissive pane + mullions + sill (+shutters). facing: -y/+y/-x/+x"""
    t = 0.09
    horiz = facing in ("-y", "+y")
    sgn = -1 if facing in ("-y", "-x") else 1
    def B(dx, dz, dw, dh, mat, depth=0.1, out=0.0):
        if horiz: box("win", (cx+dx, cy+sgn*out, cz+dz), (dw, depth, dh), mat)
        else: box("win", (cx+sgn*out, cy+dx, cz+dz), (depth, dw, dh), mat)
    B(0, 0, w+0.16, h+0.16, "timber", 0.12)            # frame block
    B(0, 0, w, h, "window", 0.06, out=0.045)           # pane
    B(0, 0, 0.06, h, "timber", 0.05, out=0.08)         # mullions
    B(0, 0, w, 0.06, "timber", 0.05, out=0.08)
    B(0, -h/2-0.12, w+0.3, 0.09, "stone", 0.2, out=0.05)  # sill
    if shutters:
        for s in (-1, 1):
            B(s*(w/2+0.24), 0, 0.34, h, "teal", 0.05, out=0.02)
    if flowers:
        B(0, -h/2-0.28, w+0.2, 0.18, "planks", 0.24, out=0.1)
        for i in range(4):
            dx = -w/2 + (i+0.5)*w/4
            loc = (cx+dx, cy+sgn*0.16, cz-h/2-0.12) if horiz else (cx+sgn*0.16, cy+dx, cz-h/2-0.12)
            blob("flw", loc, (0.13, 0.13, 0.11), "leaf", subdiv=1)
            blob("flw", (loc[0], loc[1], loc[2]+0.1), (0.06, 0.06, 0.06),
                 "rose" if i % 2 else "flower", subdiv=1)

def door(cx, cy, w=1.2, h=2.2, facing="-y"):
    horiz = facing in ("-y", "+y"); sgn = -1 if facing in ("-y", "-x") else 1
    def B(dx, dz, dw, dh, mat, depth=0.12, out=0.0):
        if horiz: box("door", (cx+dx, cy+sgn*out, dz), (dw, depth, dh), mat)
        else: box("door", (cx+sgn*out, cy+dx, dz), (depth, dw, dh), mat)
    B(0, (h+0.24)/2, w+0.3, h+0.24, "stone", 0.18)     # surround
    B(0, h/2, w, h, "door", 0.1, out=0.05)
    B(0, h+0.28, w+0.5, 0.16, "timber", 0.26, out=0.04)  # lintel
    B(w/2-0.16, 1.05, 0.09, 0.09, "iron", 0.08, out=0.12)  # knob plate
    B(0, 0.07, w+0.7, 0.14, "stone", 0.7, out=0.3)     # step

def lantern(x, y, z, hang=0.0):
    if hang: box("lant", (x, y, z+hang/2+0.18), (0.04, 0.04, hang), "iron")
    box("lant", (x, y, z+0.2), (0.3, 0.3, 0.07), "iron")          # cap
    box("lant", (x, y, z), (0.22, 0.22, 0.34), "lantern")         # glass
    box("lant", (x, y, z-0.2), (0.26, 0.26, 0.06), "iron")
    box("lant", (x, y, z+0.24), (0.08, 0.08, 0.1), "iron")

def roof_shingles(cx, cy, z0, w, d, h, mat, rows, cols, thick=0.07):
    """Tile rows laid on both slopes of a gable prism (ridge along X)."""
    slope = math.hypot(d/2, h); ang = math.atan2(h, d/2)
    for side in (-1, 1):
        for r in range(rows):
            t = (r+0.5)/rows
            y = cy + side*(d/2)*(1-t); z = z0 + h*t
            # offset outward along slope normal
            ny, nz = side*math.sin(ang), math.cos(ang)
            for c in range(cols):
                x = cx - w/2 + (c+0.5)*w/cols
                box("shingle", (x, y+ny*thick*0.35, z+nz*thick*0.35),
                    (w/cols-0.015, slope/rows+0.28, thick), mat,
                    rot=(side*ang, 0, 0))
    # ridge caps
    for c in range(cols):
        x = cx - w/2 + (c+0.5)*w/cols
        box("ridge", (x, cy, z0+h+0.05), (w/cols-0.05, 0.34, 0.12), mat)

def timber_frame_front(cx, y, z0, w, h, bays, sgn=-1, braces=True):
    for i in range(bays+1):
        x = cx - w/2 + i*w/bays
        box("timber", (x, y+sgn*0.03, z0+h/2), (0.18, 0.1, h), "timber")
    for z in (z0+0.12, z0+h-0.12):
        box("timber", (cx, y+sgn*0.03, z), (w, 0.1, 0.2), "timber")
    for i in range(bays if braces else 0):  # diagonal braces
        x = cx - w/2 + (i+0.5)*w/bays
        box("timber", (x, y+sgn*0.03, z0+h/2), (0.14, 0.08, h*0.72), "timber",
            rot=(0, math.radians(38 if i % 2 else -38), 0))

def barrel(x, y):
    cyl("barrel", (x, y, 0.42), 0.34, 0.84, "planks", verts=10, r2=0.3)
    for z in (0.18, 0.66):
        cyl("barrel", (x, y, z), 0.36, 0.07, "iron", verts=10)

# ---------- buildings ----------
def build_inn():
    # stone ground floor 8x6, plaster/timber upper (jettied front), slate roof
    box("plinth", (0, 0, 0.29), (8.4, 6.4, 0.5), "stone", bevel=0.03)
    box("walls_g", (0, 0, 1.75), (8, 6, 2.5), "stone", bevel=0.02)
    box("walls_u", (0, -0.1, 4.5), (8.2, 6.2, 3.0), "plaster", bevel=0.02)
    box("jetty_beam", (0, -3.28, 3.05), (8.4, 0.24, 0.26), "timber")
    for i in range(5):  # jetty corbels
        box("corbel", (-3.6+i*1.8, -3.22, 2.82), (0.16, 0.3, 0.24), "timber")
    timber_frame_front(0, -3.2, 3.0, 8.2, 3.0, 4)
    timber_frame_front(0, 3.0, 3.0, 8.2, 3.0, 4, sgn=1, braces=False)
    # corner quoins on stone floor
    for sx in (-1, 1):
        for sy in (-1, 1):
            for i in range(3):
                box("quoin", (sx*4.0, sy*3.0, 0.85+i*0.8), (0.42, 0.42, 0.34), "marble")
    prism("roof", 0, -0.1, 6.0, 9.0, 7.2, 2.9, "tile")
    roof_shingles(0, -0.1, 6.0, 9.0, 7.2, 2.9, "tile", rows=5, cols=7)
    for sx in (-1, 1):  # gable plaster triangles + bargeboards
        prism("gable", sx*4.12, -0.1, 6.0, 0.18, 6.2, 2.5, "plaster")
        window(sx*4.22, -0.1, 6.9, 0.55, 0.8, facing="+x" if sx > 0 else "-x", shutters=False)
    # chimney
    box("chimney", (2.6, 0.9, 8.3), (0.9, 0.9, 2.2), "stone", bevel=0.02)
    box("chimney_cap", (2.6, 0.9, 9.45), (1.15, 1.15, 0.18), "stone")
    cyl("pot", (2.6, 0.9, 9.75), 0.24, 0.45, "clay", verts=10, r2=0.3)
    # dormers front
    for dx in (-2.2, 2.2):
        box("dormer", (dx, -2.75, 6.85), (1.1, 1.0, 1.3), "plaster", bevel=0.02)
        prism("dormer_roof", dx, -2.75, 7.5, 1.4, 1.3, 0.55, "tile")
        window(dx, -3.26, 6.9, 0.6, 0.85, shutters=False)
    # porch: posts + lean-to roof over door
    for dx in (-1.7, 1.7):
        box("porch_post", (dx, -4.15, 1.35), (0.2, 0.2, 2.7), "timber", bevel=0.02)
        box("porch_brace", (dx, -3.95, 2.45), (0.12, 0.12, 0.8), "timber",
            rot=(math.radians(40), 0, 0))
    box("porch_roof", (0, -3.75, 2.95), (4.2, 1.7, 0.14), "tile",
        rot=(math.radians(-16), 0, 0))
    box("porch_beam", (0, -4.15, 2.72), (3.8, 0.18, 0.2), "timber")
    door(0, -3.0, w=1.5, h=2.3)
    window(-2.7, -3.0, 1.75, 1.0, 1.25, flowers=True)
    window(2.7, -3.0, 1.75, 1.0, 1.25, flowers=True)
    for dx in (-3.0, 0, 3.0):
        window(dx, -3.2, 4.65, 0.95, 1.3, flowers=(dx != 0))
    window(-4.1, -0.6, 4.65, 0.9, 1.25, facing="-x", shutters=False)
    window(4.1, -0.6, 4.65, 0.9, 1.25, facing="+x", shutters=False)
    window(-4.0, 1.2, 1.75, 0.9, 1.2, facing="-x", shutters=False)
    window(4.0, 1.2, 1.75, 0.9, 1.2, facing="+x", shutters=False)
    window(-2.0, 3.0, 4.65, 0.9, 1.25, facing="+y", shutters=False)
    window(2.0, 3.0, 4.65, 0.9, 1.25, facing="+y", shutters=False)
    door(1.8, 3.0, w=1.1, h=2.1, facing="+y")
    # hanging blank sign on bracket (separate mesh) + lanterns
    box("sign_bracket", (-4.55, -3.2, 3.6), (0.09, 0.09, 1.5), "iron")
    box("sign_arm", (-4.9, -3.2, 4.3), (0.85, 0.08, 0.08), "iron")
    box("sign_diag", (-4.75, -3.2, 4.0), (0.07, 0.07, 0.85), "iron",
        rot=(0, math.radians(45), 0))
    box("sign", (-5.15, -3.2, 3.55), (0.95, 0.07, 1.05), "sign", keep="sign")
    for dx in (-0.32, 0.32):
        box("sign_chain", (-5.15+dx, -3.2, 4.18), (0.04, 0.04, 0.24), "iron")
    lantern(-1.7, -4.15, 2.25, hang=0.3); lantern(1.7, -4.15, 2.25, hang=0.3)
    lantern(-4.35, -3.2, 2.6)
    # one navy banner, small red cross (separate mesh)
    box("banner_rod", (1.55, -3.42, 5.95), (0.95, 0.06, 0.06), "timber")
    box("banner", (1.55, -3.44, 5.2), (0.8, 0.05, 1.45), "banner", keep="banner")
    barrel(-3.5, -3.75); barrel(-2.75, -3.85)
    box("crate", (3.45, -3.7, 0.35), (0.7, 0.7, 0.7), "planks", bevel=0.02,
        rot=(0, 0, math.radians(12)))
    box("crate", (3.4, -3.65, 1.0), (0.55, 0.55, 0.55), "planks", bevel=0.02,
        rot=(0, 0, math.radians(-8)))
    return [((0, 0, 3.0), (8.4, 6.4, 6.0)), ((0, -3.8, 1.4), (4.0, 1.6, 2.8))]

def build_cottage():
    box("plinth", (0, 0, 0.26), (6.4, 5.4, 0.44), "stone", bevel=0.03)
    box("walls", (0, 0, 1.7), (6, 5, 2.6), "plaster_warm", bevel=0.03)
    timber_frame_front(0, -2.5, 0.4, 6.0, 2.6, 3)
    timber_frame_front(0, 2.5, 0.4, 6.0, 2.6, 3, sgn=1, braces=False)
    prism("roof", 0, 0, 3.0, 7.0, 6.2, 2.35, "thatch")
    roof_shingles(0, 0, 3.0, 7.0, 6.2, 2.35, "thatch", rows=4, cols=7, thick=0.16)
    cyl("ridge_roll", (0, 0, 5.42), 0.24, 7.1, "thatch", verts=10,
        rot=(0, math.radians(90), 0))
    for sx in (-1, 1):
        prism("gable", sx*3.02, 0, 3.0, 0.16, 5.0, 1.95, "plaster_warm")
        window(sx*3.12, 0, 3.75, 0.5, 0.7, facing="+x" if sx > 0 else "-x", shutters=False)
    # brick chimney
    box("chimney", (-1.9, 0.7, 5.0), (0.85, 0.85, 2.4), "brick", bevel=0.02)
    box("chimney_cap", (-1.9, 0.7, 6.28), (1.1, 1.1, 0.16), "stone")
    cyl("pot", (-1.9, 0.7, 6.55), 0.22, 0.42, "clay", verts=10, r2=0.28)
    # porch over door (offset left), herb bundles
    door(-1.4, -2.5, w=1.15, h=2.15)
    for dx in (-2.35, -0.45):
        box("porch_post", (dx, -3.45, 1.2), (0.17, 0.17, 2.4), "timber", bevel=0.02)
    box("porch_roof", (-1.4, -3.05, 2.62), (2.5, 1.5, 0.3), "thatch",
        rot=(math.radians(-15), 0, 0))
    for i in range(3):  # herb bundles by door
        x = -0.15 + i*0.32
        box("herb_string", (x, -2.62, 2.35), (0.03, 0.03, 0.4), "timber")
        cyl("herb", (x, -2.62, 1.95), 0.11, 0.42, "leaf", verts=8, r2=0.03)
    window(1.55, -2.5, 1.8, 1.05, 1.2, flowers=True)
    window(-3.0, 0.9, 1.8, 0.9, 1.15, facing="-x", flowers=True)
    window(3.0, -0.9, 1.8, 0.9, 1.15, facing="+x", shutters=False)
    window(1.2, 2.5, 1.8, 0.9, 1.15, facing="+y", shutters=False)
    door(2.0, 2.5, w=1.0, h=2.05, facing="+y")
    lantern(-2.35, -3.45, 2.0, hang=0.25)
    # climbing roses front-right corner + side
    for i in range(7):
        z = 0.6 + i*0.42; x = 2.75 - (i % 3)*0.34
        blob("rosebush", (x, -2.62, z), (0.34, 0.2, 0.3),
             "leaf" if i % 2 else "leaf_dark", subdiv=1)
        for j in range(2):
            blob("rose", (x+R.uniform(-0.25, 0.25), -2.82, z+R.uniform(-0.18, 0.18)),
                 (0.075, 0.075, 0.075), "rose", subdiv=1)
    for i in range(4):
        blob("rosebush", (3.12, -1.9+i*0.55, 0.75+i*0.5), (0.2, 0.34, 0.3), "leaf", subdiv=1)
        blob("rose", (3.3, -1.9+i*0.55, 0.9+i*0.5), (0.075,)*3, "rose", subdiv=1)
    # firewood stack against east wall
    for row in range(3):
        for i in range(5-row):
            cyl("log", (3.45, 0.6+i*0.34+row*0.08, 0.22+row*0.3), 0.15, 0.95,
                "planks", verts=6, rot=(0, math.radians(90), 0))
            cyl("log_end", (3.94, 0.6+i*0.34+row*0.08, 0.22+row*0.3), 0.13, 0.04,
                "log_end", verts=6, rot=(0, math.radians(90), 0))
    # herb pots + bench + stepping stones
    for i, x in enumerate((0.7, 1.25, 2.35)):
        cyl("pot", (x, -2.95, 0.2), 0.2, 0.4, "clay", verts=10, r2=0.15)
        blob("herb_top", (x, -2.95, 0.55), (0.24, 0.24, 0.2), "leaf", subdiv=1)
    box("bench", (-2.9, -3.1, 0.42), (1.3, 0.4, 0.1), "planks")
    for dx in (-3.4, -2.4): box("bench_leg", (dx, -3.1, 0.2), (0.12, 0.36, 0.4), "timber")
    for i in range(3):
        cyl("step_stone", (-1.4+R.uniform(-0.12, 0.12), -3.9-i*0.75, 0.06),
            0.42, 0.12, "stone", verts=9)
    barrel(-3.55, -1.6)
    return [((0, 0, 1.6), (6.4, 5.4, 3.2)), ((3.5, 1.1, 0.7), (1.1, 2.0, 1.4))]

def build_shrine():
    # 3 swept marble steps + paved platform
    box("step1", (0, 0, 0.14), (8.6, 7.4, 0.28), "marble", bevel=0.02)
    box("step2", (0, 0, 0.4), (7.8, 6.6, 0.26), "marble", bevel=0.02)
    box("step3", (0, 0, 0.66), (7.0, 5.8, 0.26), "marble", bevel=0.02)
    for ix in range(5):  # paving inlay tiles
        for iy in range(4):
            if (ix+iy) % 2: continue
            box("pave", (-2.8+ix*1.4, -2.1+iy*1.4, 0.805), (1.28, 1.28, 0.03), "stone")
    box("gold_inlay", (0, -2.75, 0.81), (6.6, 0.14, 0.035), "gold")
    # back wall with niche
    box("back_wall", (0, 2.45, 2.6), (6.4, 0.5, 3.7), "marble", bevel=0.02)
    box("niche", (0, 2.16, 2.75), (2.0, 0.14, 2.9), "stone")
    box("niche_arch", (0, 2.13, 4.28), (2.3, 0.16, 0.34), "gold")
    for sx in (-1, 1):
        box("niche_pilaster", (sx*1.12, 2.13, 2.75), (0.26, 0.16, 3.0), "gold")
        window(sx*2.35, 2.18, 3.1, 0.7, 1.5, shutters=False)  # lantern-lit slots
    # 6 columns (4 front, 2 mid sides) with base/capital
    cols = [(-3.0, -2.3), (-1.05, -2.3), (1.05, -2.3), (3.0, -2.3),
            (-3.0, 0.4), (3.0, 0.4)]
    for (x, y) in cols:
        box("col_base", (x, y, 0.95), (0.66, 0.66, 0.3), "marble")
        cyl("column", (x, y, 2.62), 0.26, 3.05, "marble", verts=14, r2=0.23)
        cyl("col_ring", (x, y, 1.32), 0.3, 0.12, "gold", verts=14)
        box("capital", (x, y, 4.28), (0.68, 0.68, 0.28), "marble")
        box("capital_gold", (x, y, 4.08), (0.56, 0.56, 0.12), "gold")
    # entablature + pediment + slate roof
    box("entab_front", (0, -2.3, 4.62), (7.2, 0.55, 0.42), "marble", bevel=0.02)
    box("entab_back", (0, 2.45, 4.62), (7.2, 0.55, 0.42), "marble")
    for sx in (-1, 1):
        box("entab_side", (sx*3.0, 0.05, 4.62), (0.55, 5.3, 0.42), "marble")
    box("frieze_gold", (0, -2.6, 4.62), (7.25, 0.08, 0.18), "gold")
    for i in range(9):  # dentils
        box("dentil", (-3.2+i*0.8, -2.58, 4.32), (0.34, 0.1, 0.2), "marble")
    prism("pediment", 0, -2.3, 4.83, 7.4, 0.6, 1.05, "marble")
    cyl("pediment_disc", (0, -2.66, 5.22), 0.34, 0.1, "gold", verts=16,
        rot=(math.radians(90), 0, 0))
    prism("roof", 0, 0.1, 4.83, 7.6, 6.0, 1.55, "slate")
    roof_shingles(0, 0.1, 4.83, 7.6, 6.0, 1.55, "slate", rows=4, cols=8)
    # altar + floating white crystal (separate) + small shards
    box("altar_base", (0, -0.7, 1.05), (2.2, 1.1, 0.5), "marble", bevel=0.02)
    box("altar_top", (0, -0.7, 1.42), (2.5, 1.35, 0.22), "marble", bevel=0.02)
    box("altar_gold", (0, -1.33, 1.28), (2.52, 0.06, 0.12), "gold")
    cyl("crystal_ring", (0, -0.7, 1.62), 0.55, 0.09, "gold", verts=18)
    crystal("crystal_main", (0, -0.7, 3.0), 0.52, 2.35, keep="crystal")
    crystal("crystal_shard_l", (-0.95, -0.7, 2.45), 0.16, 0.75, keep="crystal_shard_l")
    crystal("crystal_shard_r", (0.95, -0.7, 2.6), 0.13, 0.6, keep="crystal_shard_r")
    # one navy banner, small red cross, between front columns (separate)
    box("banner_rod", (-1.85, -2.48, 4.32), (1.15, 0.06, 0.06), "gold")
    box("banner", (-1.85, -2.5, 3.55), (0.95, 0.05, 1.5), "banner", keep="banner")
    lantern(2.02, -2.3, 3.55, hang=0.55)
    lantern(-3.0, -2.95, 2.2); lantern(3.0, -2.95, 2.2)
    for sx in (-1, 1):  # lantern hooks on front columns
        box("hook", (sx*3.0, -2.72, 2.62), (0.06, 0.5, 0.06), "iron")
    # braziers with amber emissive coals
    for sx in (-1, 1):
        cyl("brazier", (sx*2.1, -1.15, 1.15), 0.42, 0.3, "iron", verts=12, r2=0.2)
        cyl("brazier_stem", (sx*2.1, -1.15, 0.95), 0.09, 0.35, "iron", verts=8)
        blob("coals", (sx*2.1, -1.15, 1.32), (0.3, 0.3, 0.13), "lantern", subdiv=1)
    # flower offerings + tended vines on columns
    for i, x in enumerate((-1.5, -0.9, 0.9, 1.5)):
        cyl("offer_pot", (x, -1.65, 0.98), 0.17, 0.36, "clay", verts=10, r2=0.12)
        blob("offer_top", (x, -1.65, 1.28), (0.2, 0.2, 0.16), "leaf", subdiv=2)
        blob("offer_flw", (x, -1.8, 1.42), (0.07,)*3,
             "flower" if i % 2 else "rose", subdiv=1)
    for (x, y) in cols[:4]:
        for i in range(3):
            a = i*2.2 + x
            blob("vine", (x+0.3*math.cos(a), y+0.3*math.sin(a), 1.5+i*0.85),
                 (0.17, 0.17, 0.22), "leaf_dark" if i % 2 else "leaf", subdiv=1)
    return [((0, 0, 0.4), (8.6, 7.4, 0.8)), ((0, 2.45, 2.6), (6.4, 0.6, 3.7)),
            ((-3.0, -0.9, 2.6), (0.7, 3.4, 3.6)), ((3.0, -0.9, 2.6), (0.7, 3.4, 3.6)),
            ((0, -0.7, 1.1), (2.5, 1.35, 0.9))]

BUILDINGS = [
    ("prop_briar_inn", build_inn, (2500, 5000)),
    ("prop_briar_cottage_alba", build_cottage, (1500, 4000)),
    ("prop_briar_shrine", build_shrine, (2000, 4000)),
]

def tris(ob):
    me = ob.data; me.calc_loop_triangles(); return len(me.loop_triangles)

def finalize(name, col_boxes):
    """Join by material (keeps sign/banner/crystal separate), add COL + LOD1, export."""
    groups, separate = {}, []
    for ob, mat, keep in PARTS:
        if keep: ob.name = f"{name}_{keep}"; separate.append(ob)
        else: groups.setdefault(mat, []).append(ob)
    lod0 = list(separate)
    for mat, obs in groups.items():
        bpy.ops.object.select_all(action='DESELECT')
        for o in obs: o.select_set(True)
        bpy.context.view_layer.objects.active = obs[0]
        if len(obs) > 1: bpy.ops.object.join()
        joined = bpy.context.object; joined.name = f"{name}_{mat}"
        lod0.append(joined)
    # collision proxy: simple joined boxes, Godot -colonly suffix (playbook 41)
    col_obs = []
    for loc, dims in col_boxes:
        bpy.ops.mesh.primitive_cube_add(location=loc)
        o = bpy.context.object; o.dimensions = dims
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        col_obs.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in col_obs: o.select_set(True)
    bpy.context.view_layer.objects.active = col_obs[0]
    if len(col_obs) > 1: bpy.ops.object.join()
    col = bpy.context.object; col.name = "COL-colonly"
    col.hide_render = True
    # LOD1: decimated duplicates (~45%)
    lod1 = []
    for ob in lod0:
        dup = ob.copy(); dup.data = ob.data.copy()
        bpy.context.collection.objects.link(dup)
        dup.name = ob.name + "_LOD1"
        mod = dup.modifiers.new("dec", 'DECIMATE'); mod.ratio = 0.45
        bpy.context.view_layer.objects.active = dup
        bpy.ops.object.modifier_apply(modifier=mod.name)
        dup.hide_render = True
        lod1.append(dup)
    for ob in lod0 + lod1 + [col]:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = lod0[0]
    stats = {"lod0_tris": sum(tris(o) for o in lod0),
             "lod1_tris": sum(tris(o) for o in lod1),
             "col_tris": tris(col),
             "lod0_objects": len(lod0),
             "dims_m": [round(max((o.matrix_world @ Vector(c))[i] for o in lod0 for c in o.bound_box)
                              - min((o.matrix_world @ Vector(c))[i] for o in lod0 for c in o.bound_box), 2)
                        for i in range(3)],
             "bbox_min_z": round(min((o.matrix_world @ Vector(c)).z
                                     for o in lod0 for c in o.bound_box), 3)}
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + ".blend"))
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, name + ".glb"),
        export_format='GLB', use_selection=True, export_apply=True,
        export_yup=True)
    return stats

def clean():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.images,
                 bpy.data.cameras, bpy.data.lights):
        for item in list(coll): coll.remove(item)
    PARTS.clear()

def contact_sheet():
    clean()
    names = [b[0] for b in BUILDINGS]
    for i, name in enumerate(names):
        bpy.ops.import_scene.gltf(filepath=os.path.join(OUT, name + ".glb"))
        for ob in bpy.context.selected_objects:
            if "LOD1" in ob.name or ob.name.startswith("COL"):
                ob.hide_render = True
            ob.location.x += (i-1)*13.0
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -0.01))
    ground = bpy.context.object
    gm = bpy.data.materials.new("ground"); gm.use_nodes = True
    gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = \
        (0.32, 0.42, 0.26, 1)
    ground.data.materials.append(gm)
    bpy.ops.object.light_add(type='SUN', location=(18, -14, 26))
    sun = bpy.context.object; sun.data.energy = 4.5
    sun.rotation_euler = (math.radians(52), 0, math.radians(38))
    bpy.ops.object.light_add(type='SUN', location=(-20, 10, 18))
    fill = bpy.context.object; fill.data.energy = 0.7
    fill.rotation_euler = (math.radians(60), 0, math.radians(-120))
    bpy.ops.object.camera_add(location=(26, -26, 22))
    cam = bpy.context.object
    direction = Vector((0, 0, 2.2)) - cam.location
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = 42
    sc = bpy.context.scene; sc.camera = cam
    sc.render.engine = 'CYCLES'
    sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
    sc.render.resolution_x, sc.render.resolution_y = 1800, 1000
    sc.render.filepath = os.path.join(OUT, "preview.png")
    sc.world = bpy.data.worlds.new("W"); sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.74, 0.86, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.55
    bpy.ops.render.render(write_still=True)

def main():
    report = {}
    for name, fn, budget in BUILDINGS:
        clean(); setup_mats()
        bpy.context.scene.unit_settings.system = 'METRIC'
        bpy.context.scene.unit_settings.scale_length = 1.0
        col_boxes = fn()
        stats = finalize(name, col_boxes)
        stats["budget"] = budget
        stats["in_budget"] = budget[0] <= stats["lod0_tris"] <= budget[1]
        report[name] = stats
        print("RESULT", name, json.dumps(stats))
    contact_sheet()
    print("REPORT", json.dumps(report))

main()
