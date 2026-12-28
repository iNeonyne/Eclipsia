#!/usr/bin/env python3
"""Eclipsia South Ch4/5 batch (MODELS-WHOLE-GAME 6a). Blender headless.
43 groups (33 signature/state + 7 ground tiles + wagon/awning variants), no
characters/enemies/bosses/gods/humanoid statues. LOD0+LOD1 GLB each, COL_
proxies where blocking, origin ground centre, metres, shared south atlas.
Reuse (~65%): K-CORE/K-RUIN/K-CORR/K-SANCT kit language from models-ch2
(arch/wall/rubble/column/stall/cart helpers) re-skinned sandstone/clan cloth;
registry ids west_prop_market_stall, west_prop_trader_cart, west_veg_reeds,
prop_briar_shrine, west_prop_crates_barrels, west_prop_fence_straight are
NOT duplicated - dressing/variants only. White crystal sanctuary only,
purple = corruption drought/thorn, clan colours (rust/ochre/teal/plum), no navy.
"""
import bpy, json, math, os, random
from mathutils import Vector
OUT=os.path.dirname(os.path.abspath(__file__))
ATLAS=os.path.join(OUT,"textures","south_atlas_512.png")
(SAND,SAND_D,SAND_L,AMBER,WOOD,DWOOD,HIDE,HIDE_D)=range(8)
(RUST,OCHRE,TEAL,PLUM,BONE,CLAY,TERRA,STRAW)=range(8,16)
(LEAF,LEAF_D,DRY,THORN,WATER,MUD,CORR,EMBER)=range(16,24)
(ASH,IRON,BRONZE,ROPE,CRYSTAL,RED,SANDT,GRAVEL)=range(24,32)
CLAN=[RUST,OCHRE,TEAL,PLUM]
rng=random.Random(45); MAT=EMAT=CMAT=None; PARTS=[]

def clear():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    for coll in (bpy.data.meshes,bpy.data.materials,bpy.data.images):
        for b in list(coll):
            if b.users==0: coll.remove(b)
def make_materials():
    img=bpy.data.images.load(ATLAS)
    def mat(name,em=False):
        m=bpy.data.materials.new(name); m.use_nodes=True
        bsdf=m.node_tree.nodes["Principled BSDF"]
        tex=m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.interpolation='Closest'
        m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value=0.9
        if em:
            m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value=1.6
        return m
    col=bpy.data.materials.new("COL_proxy"); col.use_nodes=True
    b=col.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(0.2,0.8,0.3,0.35); b.inputs["Alpha"].default_value=0.35
    try: col.surface_render_method='DITHERED'
    except Exception: pass
    return mat("south_atlas"),mat("south_atlas_emissive",True),col
def finish(obj,cell,emissive=False,detail=0,special=None,mat_override=None):
    if mat_override is None:
        cx,cy=cell%8,cell//8
        u0,u1=(cx*64+2)/512,(cx*64+62)/512; v1,v0=1-(cy*64+2)/256,1-(cy*64+62)/256
        uv=obj.data.uv_layers.active
        if uv:
            for poly in obj.data.polygons:
                us=[uv.data[li].uv.x for li in poly.loop_indices]
                vs=[uv.data[li].uv.y for li in poly.loop_indices]
                minu,maxu,minv,maxv=min(us),max(us),min(vs),max(vs)
                for li in poly.loop_indices:
                    p=uv.data[li].uv
                    p.x=u0+((p.x-minu)/max(maxu-minu,1e-6))*(u1-u0)
                    p.y=v0+((p.y-minv)/max(maxv-minv,1e-6))*(v1-v0)
        obj.data.materials.append(EMAT if emissive else MAT)
    else: obj.data.materials.append(mat_override)
    PARTS.append((obj,detail,special)); return obj
def box(name,loc,dims,cell,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object
    o.name=name; o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,cell,**kw)
def cyl(name,loc,r1,r2,depth,cell,verts=10,rot=(0,0,0),cap=True,**kw):
    bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r1,radius2=r2,depth=depth,
        location=loc,rotation=rot,end_fill_type='NGON' if cap else 'NOTHING')
    o=bpy.context.object; o.name=name; return finish(o,cell,**kw)
def sph(name,loc,scale,cell,seg=6,rings=4,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,cell,**kw)
def ico(name,loc,scale,cell,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=0,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,cell,**kw)
def torus(name,loc,major,minor,cell,rot=(0,0,0),maj_seg=14,**kw):
    bpy.ops.mesh.primitive_torus_add(major_segments=maj_seg,minor_segments=5,
        major_radius=major,minor_radius=minor,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; return finish(o,cell,**kw)
def _mesh(name,loc,verts,faces,cell,rotz=0.0,**kw):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    o.location=loc; o.rotation_euler.z=rotz
    uv=me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for i,li in enumerate(poly.loop_indices): uv.data[li].uv=((i%2),(i//2)%2)
    return finish(o,cell,**kw)
def prism(name,loc,w,d,h,cell,rotz=0.0,**kw):  # ridge along Y
    x,y=w/2,d/2
    v=[(-x,-y,0),(x,-y,0),(0,-y,h),(-x,y,0),(x,y,0),(0,y,h)]
    f=[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4),(0,1,4,3)]
    return _mesh(name,loc,v,f,cell,rotz,**kw)
def frustum(name,loc,w1,w2,d1,d2,h,cell,rotz=0.0,**kw):
    a,b,c,e=w1/2,w2/2,d1/2,d2/2
    v=[(-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(-b,-e,h),(b,-e,h),(b,e,h),(-b,e,h)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    return _mesh(name,loc,v,f,cell,rotz,**kw)
def beam(p1,p2,r,cell,name="beam",detail=1,verts=6):
    a,b=Vector(p1),Vector(p2); d=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r,radius2=r*0.8,depth=d.length,
        location=(a+b)/2,end_fill_type='NGON')
    o=bpy.context.object; o.name=name
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,0,1)).rotation_difference(d.normalized())
    return finish(o,cell,detail=detail)

# ---- reused kit language (ch2 helpers, sandstone/clan skin) ----
def rubble(cx,cy,n,spread,cell=SAND,z=0.0):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.7,spread*0.7)
        s=rng.uniform(0.14,0.42)
        ico("rubble",(x,y,z+s*0.45),(s,s*rng.uniform(0.6,1),s*0.65),cell,
            rot=(rng.uniform(0,3),rng.uniform(0,3),rng.uniform(0,3)),detail=1 if s<0.24 else 0)
def arch(x,y,z,w,h,cell=SAND,thick=0.42,depth=0.6):
    for sx in (-1,1):
        box("arch_pier",(x+sx*(w/2+thick/2),y,z+h/2),(thick,depth,h),cell)
        box("arch_base",(x+sx*(w/2+thick/2),y,z+0.18),(thick+0.24,depth+0.2,0.36),SAND_D,detail=1)
        box("arch_impost",(x+sx*(w/2+thick/2),y,z+h+0.1),(thick+0.2,depth+0.14,0.2),AMBER,detail=1)
    R=w/2+thick/2; seg=14; verts=[]; faces=[]
    for i in range(seg+1):
        a=math.pi*i/seg; ca,sa=math.cos(a),math.sin(a)*0.82
        for yy in (-depth/2,depth/2):
            verts.append(((R-thick/2)*ca,yy,(R-thick/2)*sa)); verts.append(((R+thick/2)*ca,yy,(R+thick/2)*sa))
    for i in range(seg):
        b=i*4; faces+=[(b,b+4,b+5,b+1),(b+2,b+3,b+7,b+6),(b,b+2,b+6,b+4),(b+1,b+5,b+7,b+3)]
    faces+=[(0,1,3,2),(seg*4,seg*4+2,seg*4+3,seg*4+1)]
    _mesh("arch_arc",(x,y,z+h),verts,faces,cell)
    box("arch_key",(x,y,z+h+R*0.82+0.1),(0.34,depth+0.12,0.6),AMBER)
def wall(x,y,length,h,cell=SAND,thick=0.4,rotz=0.0,broken=False):
    box("wall",(x,y,h/2),(length,thick,h),cell,rot=(0,0,rotz))
    box("wall_cornice",(x,y,h+0.09),(length+0.15,thick+0.18,0.18),SAND_L,rot=(0,0,rotz),detail=1)
    box("wall_plinth",(x,y,0.22),(length+0.1,thick+0.14,0.44),SAND_D,rot=(0,0,rotz),detail=1)
    if broken:
        ca,sa=math.cos(rotz),math.sin(rotz)
        for i in range(5):
            t=-length/2+length*(i+0.5)/5
            ico("wall_break",(x+t*ca,y+t*sa,h+0.1),(0.42,thick*0.55,rng.uniform(0.15,0.38)),cell,detail=1)
def column(x,y,h,r=0.22,cell=SAND,broken=False):
    box("col_base",(x,y,0.14),(r*3.2,r*3.2,0.28),SAND_D)
    cyl("col_shaft",(x,y,0.28+h/2),r,r*0.85,h,cell,10)
    cyl("col_neck",(x,y,0.28+h+0.07),r*1.25,r*1.25,0.14,AMBER,10,detail=1)
    if broken: ico("col_break",(x,y,0.28+h+0.08),(r*1.1,r*1.1,r*0.7),SAND_L,detail=1)
    else: box("col_cap",(x,y,0.28+h+0.3),(r*3.4,r*3.4,0.32),SAND_L)
def crate(x,y,z,s,rz=0.0):
    box("crate",(x,y,z),(s,s,s),WOOD,rot=(0,0,rz),detail=1)
    box("crate_band",(x,y,z+s/2-0.05),(s+0.04,s+0.04,0.09),DWOOD,rot=(0,0,rz),detail=1)
def barrel(x,y):
    cyl("barrel",(x,y,0.42),0.3,0.27,0.84,WOOD,9,detail=1)
    cyl("barrel_band",(x,y,0.68),0.315,0.315,0.05,IRON,9,detail=1)
def pot(x,y,s=1.0,cell=CLAY,z=0.0):
    sph("pot",(x,y,z+0.3*s),(0.3*s,0.3*s,0.32*s),cell,detail=1)
    cyl("pot_neck",(x,y,z+0.62*s),0.16*s,0.2*s,0.18*s,cell,8,detail=1)
def banner(x,y,z,w,h,cell,rotz=0.0):
    box("banner",(x,y,z),(w,0.05,h),cell,rot=(0,0,rotz),detail=1)
    box("banner_trim",(x,y-0.01,z-h/2+0.09),(w,0.06,0.16),OCHRE if cell!=OCHRE else RUST,rot=(0,0,rotz),detail=1)
    prism("banner_tail",(x,y,z-h/2-0.22),w,0.05,0.24,cell,rotz=rotz+math.pi/2,detail=1)
def fire(x,y,s=1.0,pot_over=False):
    for i in range(9):
        a=i*2*math.pi/9; ico("fire_stone",(x+math.cos(a)*0.62*s,y+math.sin(a)*0.62*s,0.13*s),(0.2*s,0.17*s,0.15*s),GRAVEL,detail=1)
    cyl("ash_pit",(x,y,0.05*s),0.55*s,0.6*s,0.1*s,ASH,10,detail=1)
    for i in range(4):
        a=i*math.pi/2+0.4
        beam((x+math.cos(a)*0.45*s,y+math.sin(a)*0.45*s,0.1*s),(x,y,0.34*s),0.06*s,THORN,"log")
    sph("embers",(x,y,0.16*s),(0.3*s,0.3*s,0.13*s),EMBER,emissive=True,detail=1)
    cyl("flame",(x,y,0.52*s),0.24*s,0.02,0.72*s,EMBER,7,emissive=True,detail=1)
    cyl("flame_core",(x+0.1*s,y+0.06*s,0.42*s),0.13*s,0.01,0.5*s,OCHRE,6,emissive=True,detail=1)
    if pot_over:
        for i in range(3):
            a=i*2*math.pi/3+0.5
            beam((x+math.cos(a)*0.85*s,y+math.sin(a)*0.85*s,0),(x,y,1.5*s),0.045*s,DWOOD,"tripod",detail=0)
        sph("cook_pot",(x,y,0.95*s),(0.42*s,0.42*s,0.36*s),IRON,detail=0)
        cyl("cook_pot_rim",(x,y,1.28*s),0.34*s,0.38*s,0.1*s,BRONZE,10,detail=1)
def bone_post(x,y,h):
    z=0.0
    while z<h-0.3:
        cyl("bone_seg",(x,y,z+0.32),0.11,0.09,0.64,BONE,6)
        ico("bone_knob",(x+0.09,y,z+0.62),(0.13,0.13,0.11),BONE,detail=1)
        ico("bone_knob",(x-0.09,y,z+0.62),(0.13,0.13,0.11),BONE,detail=1); z+=0.62
def thorn_branch(p1,p2,r=0.05,spikes=4):
    beam(p1,p2,r,THORN,"thorn_branch",detail=0)
    a,b=Vector(p1),Vector(p2)
    for i in range(spikes):
        t=(i+1)/(spikes+1); p=a+(b-a)*t
        cyl("thorn_spike",(p.x+rng.uniform(-0.12,0.12),p.y+rng.uniform(-0.12,0.12),p.z+0.1),
            0.035,0.001,0.26,CORR,5,rot=(rng.uniform(-0.6,0.6),rng.uniform(-0.6,0.6),0),emissive=True,detail=1)
def reeds(cx,cy,n,spread,cell=LEAF,tip=THORN):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.6,spread*0.6); h=rng.uniform(0.7,1.3)
        cyl("reed",(x,y,h/2),0.07,0.01,h,cell,5,detail=1)
        if i%3==0: cyl("reed_tip",(x,y,h+0.08),0.05,0.04,0.22,tip,6,detail=1)
def canopy(x,y,z,s,cells=(LEAF,LEAF_D)):
    blobs=[(0,0,0.35,1.0),(0.75,0.3,0,0.68),(-0.72,0.32,0.05,0.64),(0.3,-0.68,0.02,0.6),(-0.4,-0.62,0.08,0.56),(0.1,0.72,0.1,0.6)]
    for i,(dx,dy,dz,bs) in enumerate(blobs):
        sph("canopy",(x+dx*s,y+dy*s,z+dz*s),(bs*s,bs*s*0.88,bs*s*0.68),cells[i%2],
            seg=8,rings=5,detail=1 if i>=3 else 0)

# ================= KHARUM (7 groups + empty state) =================
def tent_round(r,h_wall,h_roof,cell,annex=False):
    cyl("tent_wall",(0,0,h_wall/2),r,r*0.96,h_wall,HIDE,14)
    cyl("tent_band",(0,0,h_wall-0.12),r*1.01,r*1.01,0.24,cell,14,detail=1)
    cyl("tent_roof",(0,0,h_wall+h_roof/2),r*1.14,0.12,h_roof,cell,14)
    cyl("tent_finial",(0,0,h_wall+h_roof+0.22),0.05,0.02,0.5,DWOOD,6,detail=1)
    sph("tent_finial_ball",(0,0,h_wall+h_roof+0.5),(0.11,0.11,0.11),BRONZE,detail=1)
    box("tent_door",(0,-r*0.97,0.85),(0.95,0.12,1.7),HIDE_D)
    box("tent_door_frame",(0,-r*0.99,1.78),(1.15,0.12,0.18),DWOOD,detail=1)
    banner(0.75,-r*0.92,1.55,0.5,0.95,cell)
    for i in range(8):  # guy ropes + stakes
        a=i*math.pi/4+0.39
        beam((math.cos(a)*r*1.05,math.sin(a)*r*1.05,h_wall+h_roof*0.25),
             (math.cos(a)*(r+0.85),math.sin(a)*(r+0.85),0.04),0.022,ROPE,"guy_rope")
        cyl("stake",(math.cos(a)*(r+0.85),math.sin(a)*(r+0.85),0.14),0.05,0.02,0.3,DWOOD,5,detail=1)
    for i in range(6):  # wall poles
        a=i*math.pi/3
        cyl("tent_pole",(math.cos(a)*r*1.02,math.sin(a)*r*1.02,h_wall/2),0.05,0.05,h_wall,DWOOD,6,detail=1)
    pot(r+0.45,-0.7,1.0); crate(-r-0.4,-0.5,0.26,0.52,0.3)
    if annex:
        box("tent_annex",(r+1.15,0.7,0.85),(2.0,2.2,1.7),HIDE)
        prism("annex_roof",(r+1.15,0.7,1.7),2.4,2.6,0.85,OCHRE if cell!=OCHRE else TEAL)
        box("annex_door",(r+1.15,-0.45,0.7),(0.8,0.1,1.4),HIDE_D,detail=1)
def k_tent_small(): tent_round(1.7,1.5,1.5,RUST)
def k_tent_medium(): tent_round(2.4,1.9,1.9,TEAL)
def k_tent_large(): tent_round(3.1,2.3,2.3,OCHRE,annex=True)
def k_pot_circle():
    fire(0,0,1.35,pot_over=True)
    for i in range(5):
        a=i*2*math.pi/5+0.6; x,y=math.cos(a)*2.05,math.sin(a)*2.05
        cyl("seat_log",(x,y,0.24),0.24,0.24,1.5,WOOD,8,rot=(math.pi/2,0,-a),detail=1)
    pot(1.7,-1.5,1.2); pot(-1.85,-1.2,0.9,TERRA); crate(2.2,1.2,0.3,0.6,-0.2); barrel(-2.3,1.1)
    sph("grain_sack",(1.35,1.75,0.32),(0.42,0.36,0.36),STRAW,detail=1)
    sph("grain_sack",(1.95,1.65,0.28),(0.36,0.32,0.3),HIDE,detail=1)
def k_story_ring():
    fire(0,0,1.7)
    for i in range(8):
        a=i*math.pi/4+0.2; x,y=math.cos(a)*2.9,math.sin(a)*2.9
        box("story_seat",(x,y,0.3),(1.35,0.55,0.6),SAND,rot=(0,0,-a+math.pi/2))
        box("story_seat_top",(x,y,0.66),(1.45,0.65,0.12),SAND_L,rot=(0,0,-a+math.pi/2),detail=1)
    for i in range(4):
        a=i*math.pi/2+0.78; x,y=math.cos(a)*3.9,math.sin(a)*3.9
        cyl("story_pole",(x,y,1.6),0.06,0.045,3.2,DWOOD,6)
        banner(x,y-0.06,2.45,0.62,1.25,CLAN[i])
        sph("story_lamp",(x,y,3.3),(0.14,0.14,0.16),EMBER,emissive=True,detail=1)
def k_totem_arch():
    for sx in (-1,1):
        bone_post(sx*1.9,0,3.4)
        box("totem_base",(sx*1.9,0,0.22),(0.95,0.95,0.44),SAND_D)
        for j in range(3):  # antler-like bone branches
            beam((sx*1.9,0,2.9+j*0.28),(sx*(2.55+j*0.12),0,3.55+j*0.3),0.05,BONE,"bone_branch",detail=0)
            beam((sx*(2.3+j*0.12),0,3.35+j*0.3),(sx*(2.45+j*0.12),0,3.8+j*0.3),0.035,BONE,"bone_tine")
    beam((-1.9,0,3.55),(1.9,0,3.55),0.09,BONE,"bone_beam",detail=0,verts=8)
    beam((-1.9,0,3.15),(1.9,0,3.15),0.05,DWOOD,"totem_rail",detail=0)
    for i,x in enumerate((-1.15,0,1.15)): banner(x,-0.05,2.5,0.72,1.3,CLAN[i])
    for i,x in enumerate((-0.58,0.58)):
        torus("bone_ring",(x,0,2.95),0.2,0.045,BONE,rot=(math.pi/2,0,0),detail=1)
        cyl("bronze_disc",(x,-0.03,2.55),0.14,0.14,0.04,BRONZE,10,rot=(math.pi/2,0,0),detail=1)
    rubble(0,-0.9,5,1.2,GRAVEL)
def k_banner_rows():
    for row,y in enumerate((-1.1,1.1)):
        for i in range(4):
            x=-3.3+i*2.2
            cyl("banner_pole",(x,y,1.9),0.055,0.04,3.8,DWOOD,6)
            sph("pole_top",(x,y,3.88),(0.09,0.09,0.09),BRONZE,detail=1)
            banner(x,y-0.07,2.8,0.85,1.7,CLAN[(i+row)%4])
            ico("pole_stone",(x+0.28,y+0.2,0.14),(0.26,0.22,0.16),GRAVEL,detail=1)
        beam((-3.3,y,3.72),(3.3,y,3.72),0.02,ROPE,"banner_rope")
def k_empty_gathering():  # state: tents struck, bones/banners remain
    cyl("ash_ring",(0,0,0.05),1.15,1.3,0.1,ASH,14)
    sph("cold_embers",(0,0,0.1),(0.4,0.4,0.1),ASH,detail=1)
    for i in range(10):
        a=i*2*math.pi/10; ico("ring_stone",(math.cos(a)*1.5,math.sin(a)*1.5,0.13),(0.22,0.18,0.15),GRAVEL,detail=1)
    for sx in (-1,1): bone_post(sx*2.6,-1.6,2.2)
    beam((-2.6,-1.6,2.35),(2.6,-1.6,2.35),0.07,BONE,"bone_beam",detail=0,verts=8)
    banner(-1.2,-1.66,1.6,0.7,1.2,RUST); banner(1.2,-1.66,1.6,0.7,1.2,TEAL)
    for i in range(5):  # struck pole bundle
        beam((2.9,-0.4+i*0.14,0.08),(4.6,0.5+i*0.1,0.55),0.045,DWOOD,"struck_pole",detail=0)
    box("folded_hide",(-3.3,0.6,0.28),(1.5,1.1,0.55),HIDE,rot=(0,0,0.25))
    box("folded_cloth",(-3.3,0.6,0.62),(1.3,0.9,0.16),OCHRE,rot=(0,0,0.1),detail=1)
    for i in range(6):
        a=i*math.pi/3+0.3; cyl("tent_peg_ring",(math.cos(a)*3.6,math.sin(a)*3.6,0.12),0.045,0.02,0.26,DWOOD,5,detail=1)

# ================= THORNPAW (4) =================
def t_shelter():
    box("shelter_back",(0,0.85,0.95),(3.2,0.14,1.9),HIDE_D)
    box("shelter_roof",(0,0,2.05),(3.6,2.5,0.14),HIDE,rot=(0.38,0,0))
    box("shelter_roof_trim",(0,-1.18,1.62),(3.6,0.1,0.3),RUST,detail=1)
    for sx in (-1,1):
        cyl("shelter_pole",(sx*1.55,-1.0,0.8),0.06,0.05,1.6,DWOOD,6)
        cyl("shelter_pole",(sx*1.55,0.85,1.15),0.06,0.05,2.3,DWOOD,6,detail=1)
        beam((sx*1.55,-1.0,1.55),(sx*1.55,0.85,2.25),0.04,DWOOD,"shelter_rail")
    cyl("bedroll",(-0.8,0.35,0.24),0.24,0.24,1.7,TEAL,8,rot=(0,math.pi/2,0),detail=1)
    box("sleep_mat",(0.75,0.4,0.07),(1.5,1.0,0.12),STRAW,detail=1)
    fire(0.1,-1.9,0.8); crate(2.05,0.5,0.26,0.52,0.2); pot(-2.0,-0.4,0.9)
    banner(1.55,-1.06,1.05,0.45,0.85,RUST)
def t_hide_racks():  # variant of ch2 drying-rack kit, hide skin
    for rx in (-1.6,0,1.6):
        for sx in (-1,1):
            box("rack_post",(rx+sx*0.7,0,0.95),(0.1,0.1,1.9),DWOOD)
            box("rack_foot",(rx+sx*0.7,0,0.05),(0.16,0.8,0.1),DWOOD,detail=1)
        cyl("rack_rail",(rx,0,1.82),0.04,0.04,1.55,WOOD,6,rot=(0,math.pi/2,0),detail=1)
        box("hanging_hide",(rx-0.34,0,1.15),(0.62,0.05,1.25),HIDE,detail=1)
        box("hanging_hide",(rx+0.36,0,1.22),(0.56,0.05,1.1),HIDE_D,detail=1)
        box("hide_stripe",(rx-0.34,-0.04,0.72),(0.62,0.05,0.18),RUST,detail=1)
    barrel(2.75,0.5); sph("salt_pile",(-2.7,-0.4,0.16),(0.45,0.38,0.2),BONE,detail=1)
def t_tracking_markers():
    for i,x in enumerate((-2.4,-0.8,0.8,2.4)):
        cyl("marker_post",(x,0,0.75),0.07,0.05,1.5,THORN,6)
        for j in range(3):  # notch rings
            torus("marker_notch",(x,0,0.55+j*0.35),0.085,0.022,BONE,maj_seg=6,detail=1)
        banner(x+0.22,-0.02,1.12,0.34,0.62,CLAN[i])
        for j in range(3):
            ico("cairn",(x+0.45,0.35,0.12+j*0.2),(0.3-j*0.06,0.26-j*0.05,0.14),GRAVEL,detail=1)
        thorn_branch((x-0.3,0.45,0),(x-0.55,0.6,0.85),0.035,2)
def t_thorn_palisade():
    for i in range(13):
        x=-3.6+i*0.6
        if abs(x)<0.65: continue  # gate gap
        h=rng.uniform(1.7,2.3)
        cyl("palisade_stake",(x,rng.uniform(-0.08,0.08),h/2),0.11,0.015,h,THORN,6,
            rot=(rng.uniform(-0.07,0.07),rng.uniform(-0.1,0.1),0))
        if i%2==0: cyl("stake_thorn",(x+0.14,-0.18,0.7),0.03,0.001,0.34,CORR,5,rot=(0.9,0,0),emissive=True,detail=1)
    for z in (0.65,1.35):
        beam((-3.7,0.14,z),(-0.65,0.14,z),0.05,DWOOD,"palisade_rail",detail=0)
        beam((0.65,0.14,z),(3.7,0.14,z),0.05,DWOOD,"palisade_rail",detail=0)
    for sx in (-1,1):
        cyl("gate_post",(sx*0.72,0,1.25),0.1,0.07,2.5,DWOOD,7)
        sph("gate_skullfree_knob",(sx*0.72,0,2.58),(0.13,0.13,0.12),BONE,detail=1)
    banner(0.72,-0.12,1.85,0.5,0.95,PLUM)

# ================= SLOWRIVER (5 + flowing state) =================
def s_treehouse():
    cyl("hollow_trunk",(0,0,2.1),1.15,0.8,4.2,THORN,12)
    cyl("trunk_band",(0,0,3.4),0.92,0.88,0.3,LEAF_D,12,detail=1)
    box("hollow_door",(0,-1.02,1.05),(0.95,0.24,2.1),MUD)  # dark hollow mouth
    torus("hollow_rim",(0,-1.12,1.35),0.62,0.09,WOOD,rot=(math.pi/2,0,0),maj_seg=12,detail=1)
    for i in range(6):
        a=i*math.pi/3+0.3
        beam((math.cos(a)*0.7,math.sin(a)*0.7,0.75),(math.cos(a)*1.75,math.sin(a)*1.75,0.05),0.16,THORN,"root",detail=0)
    cyl("platform",(0,0,4.35),2.15,2.0,0.28,WOOD,14)
    for i in range(10):
        a=i*2*math.pi/10
        if abs(a-4.71)<0.4: continue
        cyl("rail_post",(math.cos(a)*2.0,math.sin(a)*2.0,4.95),0.045,0.045,0.95,DWOOD,5,detail=1)
    torus("rail_rope",(0,0,5.35),2.0,0.03,ROPE,maj_seg=20,detail=1)
    box("hut",(0,0.55,5.55),(2.5,2.1,2.1),HIDE)
    prism("hut_roof",(0,0.55,6.6),3.1,2.7,1.25,STRAW)
    box("hut_door",(0,-0.55,5.35),(0.85,0.1,1.7),HIDE_D)
    box("hut_window",(-0.85,-0.55,5.9),(0.5,0.08,0.55),EMBER,emissive=True,detail=1)
    banner(1.05,-0.55,5.7,0.5,0.95,TEAL)
    for i in range(7):  # rope ladder
        box("ladder_rung",(0.9,-2.0,0.55+i*0.55),(0.62,0.07,0.07),WOOD,detail=1)
    for sx in (-1,1): beam((0.9+sx*0.32,-2.0,0.3),(0.9+sx*0.32,-1.95,4.3),0.028,ROPE,"ladder_rope")
    beam((0,0,4.2),(1.9,0.9,6.1),0.13,THORN,"branch",detail=0)
    beam((0,0,4.2),(-1.9,0.7,6.0),0.13,THORN,"branch",detail=0)
    canopy(0,0.9,7.6,1.85); canopy(2.1,1.0,6.5,0.95); canopy(-2.1,0.8,6.4,0.9)
    sph("hanging_pod",(1.7,-0.9,5.6),(0.16,0.16,0.3),OCHRE,detail=1)
    pot(1.6,-1.7,0.9)
def s_riverbank():
    frustum("bank_slope",(0,0.7,0),6.4,5.6,2.6,1.4,1.05,SANDT)
    box("bank_mud",(0,-0.85,0.14),(6.4,1.15,0.28),MUD)
    box("bank_water_edge",(0,-1.75,0.09),(6.4,0.85,0.18),WATER)
    for i in range(7):
        x=-2.9+i*0.95
        ico("bank_stone",(x,-0.35+rng.uniform(-0.15,0.15),0.32),(0.4,0.32,0.26),GRAVEL,detail=1)
        box("bank_step",(x,0.75,0.55),(0.8,0.55,0.18),SAND,detail=1)
    reeds(-2.2,-1.15,7,0.8); reeds(2.3,-1.2,7,0.8)
    beam((-1.2,1.5,1.05),(-0.4,0.2,0.35),0.07,THORN,"driftwood",detail=0)
def s_storyteller():
    fire(0,0,1.05)
    for i in range(7):
        a=i*2*math.pi/7+0.25; x,y=math.cos(a)*2.15,math.sin(a)*2.15
        cyl("stump_seat",(x,y,0.3),0.42,0.48,0.6,WOOD,9)
        cyl("stump_top",(x,y,0.63),0.44,0.44,0.07,SANDT,9,detail=1)
    for i in range(4):
        a=i*math.pi/2+0.78; x,y=math.cos(a)*3.0,math.sin(a)*3.0
        cyl("shade_pole",(x,y,1.7),0.055,0.045,3.4,DWOOD,6)
    box("shade_cloth",(0,0,3.45),(4.6,4.6,0.09),TEAL,rot=(0.06,0.04,0.4))
    box("shade_trim",(0,-2.15,3.32),(4.6,0.12,0.28),OCHRE,rot=(0,0,0.4),detail=1)
    pot(1.5,-1.8,1.0); crate(-1.8,-1.5,0.26,0.52,0.4)
def s_reed_beds():  # grouping variant of west_veg_reeds
    for cx,cy in ((-1.9,0.3),(0,0.7),(1.9,0.25),(-0.9,-0.8),(1.0,-0.75)):
        sph("mud_mound",(cx,cy,0.12),(0.85,0.65,0.22),MUD,detail=1)
        reeds(cx,cy,7,0.62)
    box("reed_water",(0,-0.15,0.05),(5.6,2.9,0.1),WATER)
def channel(flowing):
    box("channel_bed",(0,0,0.1),(6.6,1.7,0.2),MUD if flowing else SANDT)
    for sy in (-1,1):
        frustum("channel_bank",(0,sy*1.35,0),6.6,6.2,1.15,0.75,0.85,SAND)
        for i in range(6):
            box("bank_cap",(-2.75+i*1.1,sy*1.3,0.92),(0.95,0.8,0.14),SAND_L,detail=1)
    if flowing:
        box("channel_water",(0,0,0.34),(6.6,1.55,0.14),WATER)
        for i in range(8):
            box("foam_streak",(-2.9+i*0.82,rng.uniform(-0.45,0.45),0.43),(0.55,0.13,0.04),TEAL,detail=1)
        reeds(-2.6,0.95,6,0.5); reeds(2.5,-0.95,6,0.5); reeds(0.4,1.0,5,0.45)
        for i in range(5): ico("wet_stone",(-2.4+i*1.2,rng.choice([-0.75,0.75]),0.4),(0.3,0.24,0.2),GRAVEL,detail=1)
    else:
        for i in range(7):  # cracked dry plates + purple drought cracks
            x=-3.0+i*1.0
            box("cracked_plate",(x,rng.uniform(-0.35,0.35),0.24),(0.88,1.15,0.1),SAND_D,rot=(0,0,rng.uniform(-0.12,0.12)),detail=1)
            box("drought_crack",(x+0.3,0,0.31),(0.09,1.5,0.05),CORR,rot=(0,0,rng.uniform(-0.5,0.5)),emissive=True,detail=1)
        reeds(-2.5,0.95,5,0.45,cell=DRY); reeds(2.4,-0.95,5,0.45,cell=DRY)
        thorn_branch((1.6,0.5,0.2),(2.0,0.75,1.15),0.04,4)
        ico("dry_bones_pile",(-1.7,-0.4,0.32),(0.42,0.3,0.2),BONE,detail=1)
def s_channel_dry(): channel(False)
def s_channel_flowing(): channel(True)

# ================= DUSTMARKET (4 groups, wagons x2) =================
def wheel(x,y,r):
    torus("wheel",(x,y,r),r,0.07,DWOOD,rot=(0,math.pi/2,0),maj_seg=14)
    cyl("wheel_hub",(x,y,r),0.13,0.13,0.16,BRONZE,8,rot=(0,math.pi/2,0),detail=1)
    for i in range(4):
        a=i*math.pi/4
        beam((x,y-math.cos(a)*r*0.92,r-math.sin(a)*r*0.92),(x,y+math.cos(a)*r*0.92,r+math.sin(a)*r*0.92),0.035,WOOD,"spoke")
def wagon(canopy_cell,covered=True):
    box("wagon_bed",(0,0,1.02),(3.5,1.8,0.18),WOOD)
    for sy in (-1,1):
        box("wagon_side",(0,sy*0.86,1.42),(3.5,0.1,0.65),WOOD)
        box("wagon_side_trim",(0,sy*0.9,1.78),(3.5,0.08,0.12),canopy_cell,detail=1)
    for sx in (-1,1): box("wagon_end",(sx*1.7,0,1.42),(0.1,1.8,0.65),DWOOD)
    for sx,sy,r in ((-1.25,-0.98,0.62),(-1.25,0.98,0.62),(1.3,-0.95,0.5),(1.3,0.95,0.5)):
        wheel(sx,sy,r)
    cyl("axle_rear",(-1.25,0,0.62),0.06,0.06,2.0,IRON,6,rot=(math.pi/2,0,0),detail=1)
    cyl("axle_front",(1.3,0,0.5),0.06,0.06,1.95,IRON,6,rot=(math.pi/2,0,0),detail=1)
    for sy in (-1,1): beam((1.75,sy*0.55,0.95),(3.15,sy*0.42,0.55),0.05,DWOOD,"shaft",detail=0)
    box("driver_bench",(1.95,0,1.45),(0.5,1.5,0.12),DWOOD,detail=1)
    if covered:
        for x in (-1.55,-0.55,0.45,1.45):  # canopy hoops
            torus("canopy_hoop",(x,0,1.78),0.92,0.04,DWOOD,rot=(0,math.pi/2,0),maj_seg=12,detail=1)
        prism("wagon_canopy",(0,0,1.78),2.05,3.6,1.05,canopy_cell,rotz=math.pi/2)
        box("canopy_back",(-1.78,0,2.15),(0.08,1.75,1.25),HIDE)
        banner(-1.84,0.45,2.2,0.55,1.0,canopy_cell,rotz=math.pi/2)
    else:
        for sx in (-1,1):
            for sy in (-1,1): cyl("awning_pole",(sx*1.6,sy*0.82,2.0),0.05,0.04,2.0,DWOOD,6,detail=1)
        box("wagon_awning",(0,0,3.05),(3.7,2.15,0.09),canopy_cell,rot=(0.1,0,0))
        crate(-1.0,0.35,1.45,0.68,0.15); crate(-0.15,-0.4,1.42,0.62,-0.2); barrel(0.95,0.4)
        sph("cargo_sack",(0.75,-0.45,1.42),(0.42,0.38,0.36),STRAW,detail=1)
        pot(1.45,-0.45,1.0,z=1.1)
    sph("lantern_globe",(2.05,-0.85,1.95),(0.13,0.13,0.15),EMBER,emissive=True,detail=1)
    crate(-2.25,-0.8,0.3,0.6,0.3)
def d_wagon_covered(): wagon(RUST,True)
def d_wagon_cargo(): wagon(TEAL,False)
def d_awning_set():  # stall-frame reuse (west_prop_market_stall), clan awnings
    for i,cx in enumerate((-1.9,1.9)):
        cell=CLAN[i*2]
        for sx in (-1,1):
            for sy in (-1,1): cyl("stall_post",(cx+sx*1.25,sy*0.8,1.15),0.06,0.05,2.3,DWOOD,6)
        box("stall_counter",(cx,-0.55,0.95),(2.7,0.85,0.14),WOOD)
        box("stall_front",(cx,-0.95,0.48),(2.7,0.1,0.95),cell,detail=1)
        for j in range(6):  # striped awning slats
            box("awning_slat",(cx-1.35+j*0.54,0,2.62),(0.5,2.15,0.08),cell if j%2 else HIDE,rot=(0.32,0,0),detail=1)
        for j in range(4):
            sph("goods",(cx-0.95+j*0.62,-0.55,1.2),(0.24,0.24,0.2),[OCHRE,TERRA,LEAF,CLAY][j],detail=1)
        pot(cx+1.05,0.45,0.9); crate(cx-1.05,0.5,0.26,0.52,0.2)
def d_toll_arch():
    arch(0,0,0,3.4,2.9,cell=SAND,thick=0.75,depth=0.95)
    box("toll_sign",(0,-0.55,4.35),(1.7,0.09,0.62),DWOOD)
    box("toll_sign_face",(0,-0.61,4.35),(1.45,0.04,0.42),OCHRE,detail=1)
    banner(-2.05,-0.52,2.9,0.65,1.5,RUST); banner(2.05,-0.52,2.9,0.65,1.5,TEAL)
    beam((2.45,-0.9,1.05),(0.4,-0.9,1.05),0.06,RED,"toll_barrier",detail=0,verts=8)
    box("toll_booth",(2.95,-0.9,0.75),(0.95,0.95,1.5),SAND)
    prism("toll_booth_roof",(2.95,-0.9,1.5),1.3,1.3,0.55,TERRA)
    pot(2.35,-1.75,1.15,BRONZE); crate(-2.8,-1.2,0.3,0.6,-0.25); barrel(-3.45,-0.7)
def d_notice_wall():
    for sx in (-1,1): box("notice_post",(sx*1.85,0,1.35),(0.16,0.16,2.7),DWOOD)
    box("notice_board",(0,0,1.55),(3.9,0.12,1.9),WOOD)
    box("notice_frame_top",(0,-0.04,2.56),(4.05,0.16,0.16),DWOOD,detail=1)
    prism("notice_roof",(0,0,2.72),0.95,4.3,0.5,TERRA,rotz=math.pi/2)
    for i in range(8):
        x=-1.6+(i%4)*1.05; z=1.95-(i//4)*0.85
        box("notice_paper",(x,-0.09,z),(0.78,0.04,0.66),BONE,rot=(0,0,rng.uniform(-0.06,0.06)),detail=1)
        sph("notice_pin",(x,-0.13,z+0.26),(0.05,0.04,0.05),RED,detail=1)
        box("notice_mark",(x,-0.12,z-0.05),(0.5,0.03,0.09),CLAN[i%4],detail=1)
    crate(2.45,-0.5,0.26,0.52,0.3); pot(-2.5,-0.45,0.9)

# ================= RUINS (4) =================
def r_ruin_shell():
    wall(0,2.1,7.2,3.3,SAND,0.5,broken=True)
    wall(-3.35,0,4.4,2.5,SAND,0.5,rotz=math.pi/2,broken=True)
    wall(3.35,1.1,2.4,1.7,SAND_D,0.5,rotz=math.pi/2,broken=True)
    arch(0,2.05,0,1.7,2.0,cell=SAND_L,thick=0.4,depth=0.62)
    for x in (-2.6,2.6): box("ruin_window",(x,2.08,2.0),(0.75,0.56,1.15),MUD,detail=1)
    column(-2.2,-0.6,2.5); column(2.2,-0.6,1.25,broken=True)
    cyl("fallen_column",(0.6,-1.55,0.3),0.3,0.27,2.4,SAND_L,10,rot=(0,math.pi/2,0.25))
    box("ruin_floor",(0,0.2,0.07),(7.0,4.6,0.14),SAND_D)
    rubble(-1.6,0.9,7,1.1); rubble(2.4,1.2,6,0.9)
    thorn_branch((-3.3,1.8,0),(-3.0,1.6,2.6),0.05,5); thorn_branch((3.2,2.0,0),(2.9,1.9,1.9),0.045,4)
def aqueduct(broken):
    for px in (-3.1,3.1):
        if broken and px>0:
            frustum("aqua_pier_stub",(px,0,0),1.5,1.15,1.3,1.0,1.7,SAND)
            ico("pier_break",(px,0,1.85),(0.62,0.5,0.35),SAND_L,detail=1); continue
        frustum("aqua_pier",(px,0,0),1.6,1.2,1.35,1.05,3.6,SAND)
        box("pier_band",(px,0,1.8),(1.42,1.22,0.24),AMBER,detail=1)
    if not broken:
        arch(0,0,0.35,4.7,2.55,cell=SAND,thick=0.55,depth=1.05)
        box("aqua_deck",(0,0,4.32),(8.3,1.35,0.42),SAND_L)
        for sy in (-1,1): box("aqua_trough_wall",(0,sy*0.58,4.72),(8.3,0.2,0.42),SAND,detail=1)
        box("aqua_trough_dry",(0,0,4.56),(8.3,0.95,0.08),SAND_D,detail=1)
        for i in range(6): box("aqua_joint",(-3.4+i*1.36,-0.7,4.32),(0.1,0.06,0.44),SAND_D,detail=1)
    else:
        arch(-1.55,0,0.35,3.1,2.55,cell=SAND,thick=0.55,depth=1.05)  # surviving half-span
        box("aqua_deck_stub",(-2.6,0,4.32),(3.6,1.35,0.42),SAND_L)
        box("fallen_span",(1.7,-0.5,0.9),(3.4,1.25,0.5),SAND,rot=(0.12,0.3,-0.35))
        cyl("fallen_arc_chunk",(3.3,-1.5,0.88),0.85,0.85,1.0,SAND_L,10,rot=(math.pi/2,0,0.4))
        rubble(1.2,0.6,9,1.4); rubble(3.4,0.9,6,0.9)
    thorn_branch((-3.9,0.6,0),(-3.5,0.55,2.2),0.045,4)
def r_aqueduct_span(): aqueduct(False)
def r_aqueduct_broken(): aqueduct(True)
def r_dry_fountain():
    cyl("plaza_disc",(0,0,0.09),3.3,3.45,0.18,SAND_D,18)
    torus("plaza_ring",(0,0,0.2),2.95,0.09,AMBER,maj_seg=24,detail=1)
    cyl("basin_wall",(0,0,0.55),1.85,1.65,0.85,SAND,16)
    cyl("basin_dry_floor",(0,0,0.82),1.55,1.55,0.1,SANDT,16,detail=1)
    torus("basin_rim",(0,0,1.0),1.72,0.13,SAND_L,maj_seg=20,detail=1)
    column(0,0,1.15,r=0.3,cell=SAND_L,broken=True)
    for i in range(5):
        a=i*2*math.pi/5
        box("basin_crack",(math.cos(a)*1.0,math.sin(a)*1.0,0.9),(0.85,0.09,0.05),CORR,rot=(0,0,a),emissive=True,detail=1)
    for i in range(4):
        a=i*math.pi/2+0.78; x,y=math.cos(a)*2.75,math.sin(a)*2.75
        box("plaza_bench",(x,y,0.38),(1.5,0.5,0.32),SAND,rot=(0,0,-a+math.pi/2),detail=1)
    rubble(2.2,-1.9,5,0.7); thorn_branch((-1.7,0.9,0.5),(-2.0,1.2,1.7),0.04,4)

# ================= WILDERNESS (8) + SANCTUARY =================
def mesa(x,y,w,h):
    rz=rng.uniform(-0.35,0.35)
    frustum("mesa_base",(x,y,0),w,w*0.82,w*0.8,w*0.66,h*0.45,SAND_D,rotz=rz)
    frustum("mesa_mid",(x,y,h*0.45),w*0.82,w*0.66,w*0.66,w*0.53,h*0.35,AMBER,rotz=rz+0.12)
    frustum("mesa_top",(x,y,h*0.8),w*0.66,w*0.58,w*0.53,w*0.47,h*0.2,SAND_L,rotz=rz-0.08)
    ico("mesa_shoulder",(x+w*0.42,y-w*0.3,h*0.22),(w*0.24,w*0.19,h*0.24),SAND_D,detail=1)
    ico("mesa_cap_rock",(x+w*0.16,y-w*0.1,h+0.14),(w*0.14,w*0.11,0.2),SAND,detail=1)
def w_mesa_set():
    mesa(-2.3,0.6,3.6,3.4); mesa(1.9,-0.5,2.7,2.4); mesa(3.6,1.4,1.7,1.5); rubble(0,-1.9,6,1.6,SAND_D)
def w_rock_set():
    for x,y,s,cell in ((-2.2,0.2,1.15,SAND_D),(-0.6,-0.5,0.8,AMBER),(0.9,0.45,1.0,SAND),
                       (2.4,-0.3,0.65,SAND_L),(1.8,1.1,0.45,GRAVEL),(-1.5,1.15,0.5,GRAVEL)):
        ico("badland_rock",(x,y,s*0.62),(s,s*0.82,s*0.72),cell,rot=(rng.uniform(0,1),rng.uniform(0,1),rng.uniform(0,3)))
        ico("rock_shard",(x+s*0.75,y-0.3,s*0.28),(s*0.42,s*0.34,s*0.3),cell,detail=1)
    reeds(0.2,-1.25,5,0.7,cell=DRY)
def w_thorn_thicket():
    sph("thicket_mound",(0,0,0.3),(1.7,1.3,0.34),MUD,detail=1)
    for i in range(9):
        a=i*2*math.pi/9+rng.uniform(-0.2,0.2)
        thorn_branch((math.cos(a)*0.35,math.sin(a)*0.3,0.15),
                     (math.cos(a)*rng.uniform(1.2,1.8),math.sin(a)*rng.uniform(0.95,1.4),rng.uniform(0.9,1.7)),0.055,3)
    thorn_branch((0,0,0.15),(0.25,0.15,2.15),0.07,4)
    for i in range(6):
        a=rng.uniform(0,6.28)
        sph("dry_leaf_clump",(math.cos(a)*1.05,math.sin(a)*0.85,rng.uniform(0.6,1.25)),(0.34,0.3,0.24),DRY,detail=1)
    sph("corr_heart",(0,0,0.55),(0.34,0.3,0.3),CORR,emissive=True,detail=1)
def w_drought_cracks():  # K-CORR south skin
    for i in range(6):
        x=-2.6+i*1.05
        box("crack_plate",(x,rng.uniform(-0.5,0.5),0.09),(0.98,1.5,0.16),SAND_D,rot=(0,0,rng.uniform(-0.15,0.15)))
        box("corr_crack",(x,0,0.19),(0.1,1.7,0.05),CORR,rot=(0,0,rng.uniform(-0.6,0.6)),emissive=True,detail=1)
        box("corr_crack_branch",(x+0.28,0.3,0.19),(0.07,0.8,0.05),CORR,rot=(0,0,rng.uniform(0.5,1.1)),emissive=True,detail=1)
    for x in (-1.8,0.4,2.2):
        cyl("corr_spike",(x,rng.uniform(-0.5,0.5),0.42),0.13,0.01,0.85,CORR,6,rot=(rng.uniform(-0.25,0.25),0,0),emissive=True,detail=1)
    thorn_branch((-0.6,-0.7,0.1),(-0.95,-0.95,1.0),0.04,4)
def w_spring_source():
    for i in range(9):
        a=i*2*math.pi/9
        ico("spring_rock",(math.cos(a)*1.55,math.sin(a)*1.25,0.34),(0.52,0.44,0.4),SAND if i%2 else GRAVEL,
            rot=(rng.uniform(0,2),0,rng.uniform(0,3)))
    cyl("spring_pool",(0,0,0.22),1.45,1.55,0.24,WATER,16)
    torus("spring_foam",(0,0,0.36),0.85,0.06,TEAL,maj_seg=18,detail=1)
    ico("spring_source_rock",(0,1.35,0.85),(0.95,0.7,0.9),SAND_D)
    box("spring_fall",(0,0.95,0.62),(0.5,0.14,0.85),WATER,rot=(0.35,0,0),detail=1)
    box("spring_stream",(0,-2.1,0.12),(0.85,2.3,0.14),WATER)
    reeds(-1.75,-0.7,7,0.55); reeds(1.8,-0.6,7,0.55)
    sph("wet_moss",(1.35,1.0,0.18),(0.55,0.42,0.2),LEAF,detail=1)
def w_shade_tree():  # signature: umbrella canopy
    cyl("shade_trunk",(0,0,1.55),0.42,0.27,3.1,THORN,10)
    for i in range(5):
        a=i*2*math.pi/5+0.4
        beam((0,0,2.7),(math.cos(a)*1.75,math.sin(a)*1.55,4.05),0.11,THORN,"shade_branch",detail=0)
        beam((math.cos(a)*0.6,math.sin(a)*0.55,0.65),(math.cos(a)*1.55,math.sin(a)*1.35,0.05),0.14,THORN,"root",detail=0)
    canopy(0,0,4.55,2.15)
    for i in range(6):
        a=i*math.pi/3+0.7
        sph("seed_pod",(math.cos(a)*1.9,math.sin(a)*1.65,3.95),(0.13,0.13,0.3),OCHRE,detail=1)
        beam((math.cos(a)*1.9,math.sin(a)*1.65,4.35),(math.cos(a)*1.9,math.sin(a)*1.65,4.2),0.02,ROPE,"pod_string")
    ico("shade_stone",(1.25,-1.1,0.26),(0.55,0.44,0.34),GRAVEL,detail=1)
    pot(-1.35,-0.9,0.9)
def w_warm_canopy_set():
    for x,y,s in ((-2.5,0.4,1.0),(0,0.9,1.2),(2.5,0.2,0.9)):
        cyl("warm_trunk",(x,y,1.25*s),0.3*s,0.2*s,2.5*s,THORN,9)
        beam((x,y,2.1*s),(x+0.85*s,y+0.4*s,3.1*s),0.08*s,THORN,"branch",detail=0)
        beam((x,y,2.1*s),(x-0.8*s,y-0.3*s,3.0*s),0.08*s,THORN,"branch",detail=0)
        canopy(x,y+0.2,3.45*s,1.35*s)
    reeds(0,-1.5,6,1.4,cell=DRY)
def w_ashkar_standard():  # Ch5 hunt-standard prop, no figure
    box("standard_base",(0,0,0.3),(1.5,1.5,0.6),SAND_D)
    frustum("standard_plinth",(0,0,0.6),1.15,0.85,1.15,0.85,0.55,AMBER)
    cyl("standard_pole",(0,0,2.9),0.075,0.055,3.6,THORN,8)
    beam((-1.05,0,4.35),(1.05,0,4.35),0.055,DWOOD,"standard_crossbar",detail=0)
    banner(0,-0.06,3.45,1.55,1.75,RED)
    box("standard_ember_mark",(0,-0.11,3.75),(0.42,0.04,0.42),EMBER,rot=(0,0,math.pi/4),emissive=True,detail=1)
    torus("standard_bone_ring",(0,0,4.72),0.34,0.06,BONE,maj_seg=14)
    cyl("standard_flame",(0,0,4.72),0.15,0.01,0.5,EMBER,7,emissive=True,detail=1)
    for sx in (-1,1):
        cyl("standard_disc",(sx*1.05,-0.03,4.0),0.17,0.17,0.05,BRONZE,10,rot=(math.pi/2,0,0),detail=1)
        bone_post(sx*1.15,0.55,1.5)
    for i in range(5):
        a=i*2*math.pi/5; ico("standard_stone",(math.cos(a)*1.25,math.sin(a)*1.25,0.15),(0.3,0.25,0.18),GRAVEL,detail=1)
def s_sanctuary_dressing():  # dressing for K-SANCT shrine (prop_briar_shrine reused)
    cyl("dress_ring",(0,0,0.14),2.25,2.4,0.28,AMBER,18)
    torus("dress_bone_ring",(0,0,0.32),2.0,0.07,BONE,maj_seg=24,detail=1)
    ico("sanctuary_crystal",(0,0,1.65),(0.42,0.42,0.95),CRYSTAL,emissive=True)  # white = sanctuary only
    cyl("crystal_plinth",(0,0,0.5),0.55,0.7,0.72,SAND_L,10)
    for i in range(6):
        a=i*math.pi/3+0.26; x,y=math.cos(a)*2.0,math.sin(a)*2.0
        cyl("bone_post",(x,y,0.78),0.1,0.08,1.55,BONE,6)
        ico("bone_knob",(x+0.1,y,1.5),(0.13,0.13,0.11),BONE,detail=1)
        ico("bone_knob",(x-0.1,y,1.5),(0.13,0.13,0.11),BONE,detail=1)
        sph("dress_lamp",(x,y,1.85),(0.14,0.14,0.16),EMBER,emissive=True,detail=1)
        if i%2==0: banner(x,y-0.08,1.05,0.5,0.9,CLAN[i//2])
    for i in range(4):
        a=i*math.pi/2+0.5; x,y=math.cos(a)*1.45,math.sin(a)*1.45
        cyl("offering_bowl",(x,y,0.42),0.16,0.3,0.28,BRONZE,9,detail=1)
        sph("offering",(x,y,0.58),(0.2,0.2,0.1),OCHRE if i%2 else TERRA,detail=1)
def ground_tile(texfile):
    def build():
        img=bpy.data.images.load(os.path.join(OUT,"ground",texfile))
        m=bpy.data.materials.new("ground_"+texfile); m.use_nodes=True
        bsdf=m.node_tree.nodes["Principled BSDF"]
        tex=m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.interpolation='Closest'
        m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value=0.95
        bpy.ops.mesh.primitive_cube_add(location=(0,0,0.09)); o=bpy.context.object
        o.name="ground_tile"; o.dimensions=(4,4,0.18)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        uv=o.data.uv_layers.active
        for poly in o.data.polygons:
            us=[uv.data[li].uv.x for li in poly.loop_indices]
            vs=[uv.data[li].uv.y for li in poly.loop_indices]
            minu,maxu,minv,maxv=min(us),max(us),min(vs),max(vs)
            for li in poly.loop_indices:
                p=uv.data[li].uv
                p.x=(p.x-minu)/max(maxu-minu,1e-6); p.y=(p.y-minv)/max(maxv-minv,1e-6)
        finish(o,0,mat_override=m)
        box("tile_edge",(0,-2.02,0.09),(4.04,0.06,0.2),SAND_D,detail=1)
    return build

# (id, subdir, builder, cap, col_boxes, note)
MODELS=[
 ("south_kharum_tent_small","kharum",k_tent_small,2500,[(0,0,1.5,3.6,3.6,3.0)],"clan tent S"),
 ("south_kharum_tent_medium","kharum",k_tent_medium,3200,[(0,0,1.9,5.0,5.0,3.8)],"clan tent M"),
 ("south_kharum_tent_large","kharum",k_tent_large,4000,[(0,0,2.3,6.4,6.4,4.6),(4.25,0.7,1.3,2.2,2.4,2.6)],"clan tent L + annex"),
 ("south_kharum_communal_pot_circle","kharum",k_pot_circle,1500,[(0,0,0.8,2.4,2.4,1.6)],"fire circle, walk-around"),
 ("south_kharum_story_fire_ring","kharum",k_story_ring,2000,[(0,0,0.7,3.2,3.2,1.4)],""),
 ("south_kharum_hunt_law_totem_arch","kharum",k_totem_arch,2000,[(-1.9,0,1.8,0.9,0.9,3.6),(1.9,0,1.8,0.9,0.9,3.6)],"bone arch, walk-through"),
 ("south_kharum_clan_banner_rows","kharum",k_banner_rows,1500,[(0,-1.1,1.9,7.4,0.4,3.8),(0,1.1,1.9,7.4,0.4,3.8)],"clan colours"),
 ("south_kharum_empty_gathering","kharum",k_empty_gathering,1500,[(0,0,0.4,3.4,3.4,0.8)],"STATE tents struck"),
 ("south_thornpaw_hunting_shelter","thornpaw",t_shelter,1800,[(0,0.3,1.1,3.4,2.2,2.2)],""),
 ("south_thornpaw_hide_racks","thornpaw",t_hide_racks,1200,[(0,0,0.95,4.8,0.8,1.9)],"ch2 rack kit variant"),
 ("south_thornpaw_tracking_markers","thornpaw",t_tracking_markers,1400,[(0,0,0.75,5.6,0.8,1.5)],"instance singly"),
 ("south_thornpaw_thorn_palisade","thornpaw",t_thorn_palisade,1500,[(-2.15,0,1.05,3.1,0.5,2.1),(2.15,0,1.05,3.1,0.5,2.1)],"gate gap walk-through"),
 ("south_slowriver_hollow_treehouse","slowriver",s_treehouse,4000,[(0,0,2.2,2.6,2.6,4.4),(0,0.55,5.6,2.7,2.3,2.4)],"hollow/tree-house shell"),
 ("south_slowriver_riverbank_pieces","slowriver",s_riverbank,1500,[(0,0.7,0.55,6.4,2.2,1.1)],"shrinking-river bank"),
 ("south_slowriver_storyteller_circle","slowriver",s_storyteller,1500,[(0,0,0.6,2.6,2.6,1.2)],""),
 ("south_slowriver_reed_beds","slowriver",s_reed_beds,1400,[],"west_veg_reeds grouping variant, no COL"),
 ("south_slowriver_channel_dry","slowriver",s_channel_dry,1500,[(0,1.35,0.45,6.6,1.1,0.9),(0,-1.35,0.45,6.6,1.1,0.9)],"STATE dry (Ch4)"),
 ("south_slowriver_channel_flowing","slowriver",s_channel_flowing,1500,[(0,1.35,0.45,6.6,1.1,0.9),(0,-1.35,0.45,6.6,1.1,0.9)],"STATE flowing (Ch5 springs)"),
 ("south_dustmarket_wagon_covered","dustmarket",d_wagon_covered,2500,[(0,0,1.5,3.7,2.1,3.0)],"caravan wagon A"),
 ("south_dustmarket_wagon_cargo","dustmarket",d_wagon_cargo,2500,[(0,0,1.5,3.7,2.1,3.0)],"caravan wagon B"),
 ("south_dustmarket_awning_set","dustmarket",d_awning_set,2000,[(-1.9,-0.4,1.0,2.8,1.6,2.0),(1.9,-0.4,1.0,2.8,1.6,2.0)],"stall kit reuse"),
 ("south_dustmarket_toll_arch","dustmarket",d_toll_arch,3000,[(-2.05,0,1.6,1.1,1.1,3.2),(2.05,0,1.6,1.1,1.1,3.2),(2.95,-0.9,0.9,1.1,1.1,1.8)],"walk-through"),
 ("south_dustmarket_rumour_notice_wall","dustmarket",d_notice_wall,1200,[(0,0,1.4,4.0,0.5,2.8)],""),
 ("south_ruin_sandstone_shell","ruins",r_ruin_shell,4000,[(0,2.1,1.65,7.2,0.7,3.3),(-3.35,0,1.25,0.7,4.4,2.5),(3.35,1.1,0.85,0.7,2.4,1.7)],"K-RUIN sandstone skin"),
 ("south_ruin_aqueduct_span","ruins",r_aqueduct_span,4000,[(-3.1,0,1.8,1.6,1.4,3.6),(3.1,0,1.8,1.6,1.4,3.6)],"walk-under arch"),
 ("south_ruin_aqueduct_broken","ruins",r_aqueduct_broken,3500,[(-3.1,0,1.8,1.6,1.4,3.6),(3.1,0,0.9,1.5,1.3,1.8),(1.7,-0.5,0.55,3.4,1.4,1.1)],"broken span state"),
 ("south_ruin_dry_fountain_plaza","ruins",r_dry_fountain,2500,[(0,0,0.6,3.8,3.8,1.2)],"dry fountain"),
 ("south_wild_badlands_mesa_set","wilderness",w_mesa_set,2500,[(-2.3,0.6,1.7,3.6,2.9,3.4),(1.9,-0.5,1.2,2.7,2.2,2.4)],"backdrop/POI"),
 ("south_wild_badlands_rock_set","wilderness",w_rock_set,1200,[(-2.2,0.2,0.7,2.2,1.9,1.4),(0.9,0.45,0.6,2.0,1.7,1.2)],"3-5 shapes, instance"),
 ("south_wild_thorn_thicket","wilderness",w_thorn_thicket,1200,[(0,0,0.8,3.2,2.6,1.6)],"corruption thorn"),
 ("south_wild_drought_crack_strips","wilderness",w_drought_cracks,900,[],"K-CORR south skin, floor decal geo, no COL"),
 ("south_wild_spring_source","wilderness",w_spring_source,1500,[(0,0,0.5,3.4,2.8,1.0)],"Ch5 springs return"),
 ("south_wild_shade_tree","wilderness",w_shade_tree,1500,[(0,0,1.6,0.9,0.9,3.2)],"signature tree, trunk COL"),
 ("south_wild_warm_canopy_set","wilderness",w_warm_canopy_set,3000,[(-2.5,0.4,1.4,0.7,0.7,2.8),(0,0.9,1.6,0.8,0.8,3.2),(2.5,0.2,1.3,0.65,0.65,2.6)],"3 trees, instance singly"),
 ("south_wild_ashkar_hunt_standard","wilderness",w_ashkar_standard,1200,[(0,0,1.2,1.6,1.6,2.4)],"Ch5 prop only, no figure"),
 ("south_sanctuary_dressing","sanctuary",s_sanctuary_dressing,1500,[(0,0,0.6,4.8,4.8,1.2)],"K-SANCT dressing, shrine reused"),
 ("south_ground_badland_earth_tile","ground",ground_tile("tex_south_ground_badland_earth_256.png"),300,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("south_ground_cracked_dry_tile","ground",ground_tile("tex_south_ground_cracked_dry_256.png"),300,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("south_ground_warm_forest_floor_tile","ground",ground_tile("tex_south_ground_warm_forest_floor_256.png"),300,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("south_ground_riverbank_sand_tile","ground",ground_tile("tex_south_ground_riverbank_sand_256.png"),300,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("south_ground_caravan_road_tile","ground",ground_tile("tex_south_ground_caravan_road_256.png"),300,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("south_ground_spring_wet_tile","ground",ground_tile("tex_south_ground_spring_wet_256.png"),300,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("south_ground_ash_ember_tile","ground",ground_tile("tex_south_ground_ash_ember_256.png"),300,[(0,0,0.09,4,4,0.18)],"ground set Ch5"),
]
REUSED=["west_prop_market_stall","west_prop_trader_cart","west_veg_reeds","prop_briar_shrine",
        "west_prop_crates_barrels","west_prop_fence_straight","ch2_millow_herb_drying_racks (kit)",
        "ch2_aldenmere_plaza_fountain_dry (kit)","west_battle_corruption_spike_p9 (K-CORR kit)"]

def tri_count(objs):
    dg=bpy.context.evaluated_depsgraph_get(); total=0
    for o in objs:
        me=o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); total+=len(me.loop_triangles)
    return total
def join_objs(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join()
    o=bpy.context.object; o.name=name; return o
def export_sel(objs,path):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',export_apply=True,
                              export_yup=True,use_selection=True)
def main():
    global MAT,EMAT,CMAT,PARTS
    report=[]; manifest=[]
    for name,subdir,fn,cap,cols,note in MODELS:
        rng.seed(45+len(name)); clear(); PARTS=[]
        MAT,EMAT,CMAT=make_materials(); fn()
        tris0=tri_count([p[0] for p in PARTS]); per=[tri_count([p[0]]) for p in PARTS]
        chosen=[i for i,p in enumerate(PARTS) if p[1]==0]; acc=sum(per[i] for i in chosen)
        detail_idx=sorted((i for i,p in enumerate(PARTS) if p[1]==1),
                           key=lambda i:-max(PARTS[i][0].dimensions))
        for i in detail_idx:
            if acc>=0.5*tris0: break
            chosen.append(i); acc+=per[i]
        lod1_copies=[]
        for i in chosen:
            c=PARTS[i][0].copy(); c.data=PARTS[i][0].data.copy()
            bpy.context.collection.objects.link(c); lod1_copies.append(c)
        tris1=tri_count(lod1_copies)
        visual=join_objs([p[0] for p in PARTS],name)
        lod1=join_objs(lod1_copies,name+"_LOD1") if lod1_copies else None
        col_objs=[]
        for i,(cx,cy,cz,dx,dy,dz) in enumerate(cols):
            bpy.ops.mesh.primitive_cube_add(location=(cx,cy,cz)); c=bpy.context.object
            c.name=f"COL_{name}" if i==0 else f"COL_{name}_{i}"; c.dimensions=(dx,dy,dz)
            bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
            c.data.materials.append(CMAT); c["collision_proxy"]=True; col_objs.append(c)
        bb=[visual.matrix_world@v.co for v in visual.data.vertices]
        dims=[round(max(v[i] for v in bb)-min(v[i] for v in bb),2) for i in range(3)]
        zmin=round(min(v.z for v in bb),3)
        d=os.path.join(OUT,subdir); os.makedirs(d,exist_ok=True)
        glb0=os.path.join(d,name+".glb"); export_sel([visual]+col_objs,glb0)
        glb1=os.path.join(d,name+"_LOD1.glb")
        if lod1: export_sel([lod1]+col_objs,glb1)
        row={"name":name,"subdir":subdir,"tris_lod0":tris0,"tris_lod1":tris1,
             "lod1_ratio":round(tris1/max(tris0,1),2),"cap":cap,"over_cap":tris0>cap,
             "dims_m":dims,"z_min":zmin,"col_boxes":len(col_objs),"note":note,
             "glb_bytes":os.path.getsize(glb0)}
        report.append(row); print("MODEL",json.dumps(row))
        manifest.append({"id":name,"path":f"{subdir}/{name}.glb","tris":tris0,"status":"candidate"})
        if lod1: manifest.append({"id":name+"_LOD1","path":f"{subdir}/{name}_LOD1.glb","tris":tris1,"status":"candidate"})
    with open(os.path.join(OUT,"build_report.json"),"w") as f: json.dump(report,f,indent=2)
    with open(os.path.join(OUT,"manifest.json"),"w") as f:
        json.dump({"batch":"south Ch4/Ch5 (MODELS-WHOLE-GAME 6a)","status":"candidate",
                   "reused_registry_ids":REUSED,"models":manifest},f,indent=2)
    print("TOTAL",len(report),"over_cap",[r["name"] for r in report if r["over_cap"]],
          "zmin_bad",[r["name"] for r in report if r["z_min"]<-0.05])
main()
