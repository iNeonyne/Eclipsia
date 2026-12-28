#!/usr/bin/env python3
"""Eclipsia Ch3 West delta + Ch9 church lands. Blender headless.
Plan MODELS-WHOLE-GAME §5 (~12 groups) + §6d (~14 groups + 3 ground).
No characters/enemies/bosses/gods/humanoid statues (8 god shrines = empty
architecture niches). Candidates, not final. Origin ground centre, front -Y,
metres, shared pixel atlas (Closest). LOD1 for buildings/landmarks/arena;
COL_ proxy in every GLB. State variants = separate GLBs.
Reuse (registry, not remade): briar_grave_stone_p22 language, west fence/
banner, ch2 bell/niche language, K-SANCT shrine (pool rings it, crystal
only in cleansed pool), ch2 toll waystation (exodus shelter is distinct)."""
import bpy, json, math, os, random
OUT = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.join(OUT, "textures", "ch3_ch9_atlas_512.png")
(STONE_L,STONE_M,STONE_D,MARBLE,SLATE,TERRA,WOOD,DWOOD,PLASTER,PLASTER_W,
 NAVY,RED,GOLD,IRON,BRONZE,AMBER,NAVY_GLASS,MOSS,LEAF,LEAF_D,HERB,STRAW,
 CANVAS,CANVAS_G,DIRT,GRAVEL,SCORCH,CORR,WATER,WATER_C,PARCH,CRYSTAL) = range(32)
rng = random.Random(39)
MAT=EMAT=CMAT=None; PARTS=[]

def clear():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    for coll in (bpy.data.meshes,bpy.data.materials,bpy.data.images):
        for b in list(coll):
            if b.users==0: coll.remove(b)
def make_materials():
    img=bpy.data.images.load(ATLAS)
    def mat(name,emissive=False):
        m=bpy.data.materials.new(name); m.use_nodes=True
        bsdf=m.node_tree.nodes["Principled BSDF"]
        tex=m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.interpolation='Closest'
        m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value=0.88
        if emissive:
            m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value=1.6
        return m
    col=bpy.data.materials.new("COL_proxy"); col.use_nodes=True
    b=col.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(0.2,0.8,0.3,0.35); b.inputs["Alpha"].default_value=0.35
    try: col.surface_render_method='DITHERED'
    except Exception: pass
    return mat("ch3_ch9_atlas"),mat("ch3_ch9_atlas_emissive",True),col
def finish(obj,cell,emissive=False,detail=0,special=None,mat_override=None):
    if mat_override is None:
        cx,cy=cell%8,cell//8
        u0,u1=(cx*64+2)/512,(cx*64+62)/512
        v1,v0=1-(cy*64+2)/256,1-(cy*64+62)/256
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
    else:
        uv=obj.data.uv_layers.active
        if uv:
            for poly in obj.data.polygons:
                us=[uv.data[li].uv.x for li in poly.loop_indices]
                vs=[uv.data[li].uv.y for li in poly.loop_indices]
                minu,maxu,minv,maxv=min(us),max(us),min(vs),max(vs)
                for li in poly.loop_indices:
                    p=uv.data[li].uv
                    p.x=(p.x-minu)/max(maxu-minu,1e-6); p.y=(p.y-minv)/max(maxv-minv,1e-6)
        obj.data.materials.append(mat_override)
    PARTS.append((obj,detail,special)); return obj
def box(name,loc,dims,cell,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,cell,**kw)
def cyl(name,loc,r1,r2,depth,cell,verts=10,rot=(0,0,0),cap=True,**kw):
    bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r1,radius2=r2,depth=depth,
        location=loc,rotation=rot,end_fill_type='NGON' if cap else 'NOTHING')
    o=bpy.context.object; o.name=name; return finish(o,cell,**kw)
def sph(name,loc,scale,cell,seg=7,rings=5,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,cell,**kw)
def ico(name,loc,scale,cell,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=0,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,cell,**kw)
def torus(name,loc,major,minor,cell,rot=(0,0,0),maj_seg=16,**kw):
    bpy.ops.mesh.primitive_torus_add(major_segments=maj_seg,minor_segments=5,
        major_radius=major,minor_radius=minor,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; return finish(o,cell,**kw)
def _mesh_obj(name,loc,verts,faces,cell,rotz=0.0,**kw):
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
    return _mesh_obj(name,loc,v,f,cell,rotz,**kw)
def frustum(name,loc,w1,w2,d1,d2,h,cell,**kw):
    a,b,c,e=w1/2,w2/2,d1/2,d2/2
    v=[(-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(-b,-e,h),(b,-e,h),(b,e,h),(-b,e,h)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    return _mesh_obj(name,loc,v,f,cell,0.0,**kw)

# ---------- shared kit ----------
def roof(x,y,z,w,d,h,cell=SLATE,rotz=0.0,ridge=DWOOD):
    prism("roof",(x,y,z),w,d,h,cell,rotz=rotz)
    box("ridge",(x,y,z+h+0.05),(0.18,d+0.12,0.12),ridge,rot=(0,0,rotz),detail=1)
    ca,sa=math.cos(rotz),math.sin(rotz)
    for s in (-1,1):  # eave boards
        ex,ey=x+s*(w/2-0.04)*ca,y+s*(w/2-0.04)*sa
        box("eave",(ex,ey,z+0.03),(0.14,d+0.06,0.1),DWOOD,rot=(0,0,rotz),detail=1)
def steps(x,y,w,n,rise=0.2,run=0.4,cell=STONE_M,diry=-1,z0=0.0):
    for i in range(n):
        box("step",(x,y+diry*i*run,z0+rise*(n-i)/2),(w,run+0.08,rise*(n-i)),cell)
def column(x,y,h,r=0.2,cell=STONE_L,z0=0.0):
    box("col_base",(x,y,z0+0.13),(r*3.1,r*3.1,0.26),STONE_M)
    cyl("col_shaft",(x,y,z0+0.26+h/2),r,r*0.86,h,cell,10)
    cyl("col_neck",(x,y,z0+0.26+h+0.06),r*1.28,r*1.28,0.12,GOLD,10,detail=1)
    box("col_cap",(x,y,z0+0.26+h+0.27),(r*3.3,r*3.3,0.3),STONE_M)
def arch(x,y,z,w,h,cell=STONE_L,thick=0.4,depth=0.55):
    for sx in (-1,1):
        box("arch_pier",(x+sx*(w/2+thick/2),y,z+h/2),(thick,depth,h),cell)
        box("arch_base",(x+sx*(w/2+thick/2),y,z+0.17),(thick+0.22,depth+0.18,0.34),STONE_M,detail=1)
        box("arch_impost",(x+sx*(w/2+thick/2),y,z+h+0.09),(thick+0.18,depth+0.12,0.18),GOLD,detail=1)
    R=w/2+thick/2; seg=14; verts=[]; faces=[]
    for i in range(seg+1):
        a=math.pi*i/seg; ca,sa=math.cos(a),math.sin(a)*0.85
        for yy in (-depth/2,depth/2):
            verts.append(((R-thick/2)*ca,yy,(R-thick/2)*sa))
            verts.append(((R+thick/2)*ca,yy,(R+thick/2)*sa))
    for i in range(seg):
        b=i*4
        faces += [(b,b+4,b+5,b+1),(b+2,b+3,b+7,b+6),(b,b+2,b+6,b+4),(b+1,b+5,b+7,b+3)]
    faces += [(0,1,3,2),(seg*4,seg*4+2,seg*4+3,seg*4+1)]
    _mesh_obj("arch_arc",(x,y,z+h),verts,faces,cell)
    box("arch_key",(x,y,z+h+R*0.85+0.1),(0.32,depth+0.1,0.58),GOLD)
def window(x,y,z,w=0.6,h=1.1,cell=AMBER,rotz=0.0,frame=STONE_M,arched=True):
    ca,sa=math.cos(rotz),math.sin(rotz)
    box("win_frame",(x,y,z),(w+0.18,0.14,h+0.18),frame,rot=(0,0,rotz),detail=1)
    box("win_glass",(x+0.03*sa,y-0.03*ca,z),(w,0.16,h),cell,emissive=(cell==AMBER),
        rot=(0,0,rotz),detail=1)
    box("win_mull_v",(x+0.06*sa,y-0.06*ca,z),(0.06,0.18,h),frame,rot=(0,0,rotz),detail=1)
    box("win_mull_h",(x+0.06*sa,y-0.06*ca,z),(w,0.18,0.06),frame,rot=(0,0,rotz),detail=1)
    if arched:
        cyl("win_arch",(x,y,z+h/2),w/2+0.09,w/2+0.09,0.14,frame,9,
            rot=(math.pi/2,0,rotz),detail=1)
    box("win_sill",(x,y,z-h/2-0.13),(w+0.3,0.24,0.12),frame,rot=(0,0,rotz),detail=1)
def door(x,y,z,w=1.0,h=2.0,cell=DWOOD,rotz=0.0):
    box("door_frame",(x,y,z+h/2),(w+0.3,0.18,h+0.24),STONE_M,rot=(0,0,rotz))
    box("door",(x,y-0.04,z+h/2),(w,0.14,h),cell,rot=(0,0,rotz))
    for dz in (0.35,h-0.35):
        box("door_band",(x,y-0.13,z+dz),(w-0.08,0.05,0.12),IRON,rot=(0,0,rotz),detail=1)
    sph("door_knob",(x+w/2-0.18,y-0.16,z+h/2),(0.06,0.06,0.06),GOLD,detail=1)
    cyl("door_arch",(x,y,z+h+0.1),w/2+0.15,w/2+0.15,0.18,STONE_M,10,
        rot=(math.pi/2,0,rotz),detail=1)
def banner(x,y,z,w=0.85,h=1.5):  # THE one navy banner + small red cross
    box("banner",(x,y,z),(w,0.06,h),NAVY)
    box("banner_rod",(x,y,z+h/2+0.07),(w+0.3,0.07,0.07),DWOOD,detail=1)
    box("cross_v",(x,y-0.055,z+0.12),(0.16,0.04,0.62),RED,detail=1)
    box("cross_h",(x,y-0.055,z+0.26),(0.44,0.04,0.16),RED,detail=1)
    box("banner_trim",(x,y-0.04,z-h/2+0.05),(w,0.04,0.09),GOLD,detail=1)
def crate(x,y,z,s,rz=0.0,cell=WOOD):
    box("crate",(x,y,z),(s,s,s),cell,rot=(0,0,rz),detail=1)
    box("crate_band",(x,y,z+s/2-0.05),(s+0.04,s+0.04,0.09),DWOOD,rot=(0,0,rz),detail=1)
def barrel(x,y,cell=WOOD,z0=0.0):
    cyl("barrel",(x,y,z0+0.42),0.3,0.27,0.84,cell,9,detail=1)
    cyl("barrel_band",(x,y,z0+0.68),0.315,0.315,0.05,IRON,9,detail=1)
    cyl("barrel_band2",(x,y,z0+0.18),0.315,0.315,0.05,IRON,9,detail=1)
def lantern(x,y,z,post=False):
    if post:
        box("lamp_post",(x,y,z/2),(0.11,0.11,z),DWOOD)
        box("lamp_arm",(x,y-0.18,z+0.05),(0.08,0.45,0.08),DWOOD,detail=1)
        y-=0.36
    box("lantern",(x,y,z),(0.2,0.2,0.28),AMBER,emissive=True,detail=1)
    cyl("lantern_cap",(x,y,z+0.2),0.19,0.04,0.12,IRON,4,detail=1)
    box("lantern_base",(x,y,z-0.17),(0.22,0.22,0.06),IRON,detail=1)
def bench(x,y,rotz=0.0,cell=WOOD):
    ca,sa=math.cos(rotz),math.sin(rotz)
    box("bench_seat",(x,y,0.46),(1.7,0.42,0.09),cell,rot=(0,0,rotz))
    box("bench_back",(x+0.2*sa,y-0.2*ca,0.82),(1.7,0.08,0.5),cell,rot=(0,0,rotz),detail=1)
    for s in (-0.7,0.7):
        box("bench_leg",(x+s*ca,y+s*sa,0.22),(0.1,0.38,0.44),DWOOD,rot=(0,0,rotz),detail=1)
def flowers(cx,cy,n=8,spread=0.6,z=0.0,cols=(RED,PARCH,AMBER)):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.6,spread*0.6)
        ico("flower",(x,y,z+0.17),(0.12,0.12,0.1),cols[i%len(cols)],detail=1)
        cyl("stem",(x,y,z+0.07),0.03,0.015,0.16,MOSS,4,cap=False,detail=1)
def rubble(cx,cy,n,spread,cell=STONE_M,z=0.0):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.7,spread*0.7)
        s=rng.uniform(0.13,0.4)
        ico("rubble",(x,y,z+s*0.45),(s,s*rng.uniform(0.6,1),s*0.65),cell,
            rot=(rng.uniform(0,3),rng.uniform(0,3),rng.uniform(0,3)),detail=1 if s<0.24 else 0)
def scrolls(x,y,z,n=4,rotz=0.0):
    for i in range(n):
        cyl("scroll",(x+(i%2)*0.16-0.08,y+(i//2)*0.16,z),0.055,0.055,0.55,PARCH,7,
            rot=(math.pi/2,0,rotz),detail=1)
        cyl("scroll_tie",(x+(i%2)*0.16-0.08,y+(i//2)*0.16,z),0.062,0.062,0.06,RED,7,
            rot=(math.pi/2,0,rotz),detail=1)
def books(x,y,z,n=6,w=1.2):
    cols=(RED,NAVY,DWOOD,TERRA,LEAF_D,BRONZE)
    for i in range(n):
        bx=x-w/2+w*(i+0.5)/n
        box("ledger",(bx,y,z),(w/n-0.035,0.3,rng.uniform(0.36,0.48)),cols[i%6],
            rot=(0,rng.uniform(-0.05,0.05),0),detail=1)
def fence_run(x,y,length,rotz=0.0,broken=False):
    ca,sa=math.cos(rotz),math.sin(rotz)
    n=max(2,int(length/1.1))
    for i in range(n+1):
        t=-length/2+length*i/n
        tilt=rng.uniform(-0.09,0.09) if broken else 0.0
        box("fence_post",(x+t*ca,y+t*sa,0.55),(0.11,0.11,1.1),DWOOD,
            rot=(tilt,tilt,rotz),detail=1 if i%2 else 0)
        box("fence_cap",(x+t*ca,y+t*sa,1.13),(0.16,0.16,0.07),WOOD,rot=(0,0,rotz),detail=1)
    for z in (0.42,0.85):
        sag=-0.07 if broken else 0.0
        box("fence_rail",(x,y,z+sag),(length,0.06,0.13),WOOD,
            rot=(0,sag*0.6,rotz),detail=1)
def bell(x,y,z,s=1.0,special=None):
    cyl("bell_top",(x,y,z+0.42*s),0.1*s,0.16*s,0.22*s,BRONZE,9,special=special)
    cyl("bell_body",(x,y,z+0.05*s),0.34*s,0.17*s,0.55*s,BRONZE,11,special=special)
    torus("bell_lip",(x,y,z-0.23*s),0.33*s,0.05*s,GOLD,maj_seg=13,special=special,detail=1)
    sph("bell_clapper",(x,y,z-0.3*s),(0.09*s,)*3,IRON,detail=1,special=special)
def niche(x,y,z,rotz=0.0):  # empty god-shrine niche: architecture only, no figure
    ca,sa=math.cos(rotz),math.sin(rotz)
    box("niche_recess",(x,y,z),(0.78,0.16,1.7),STONE_D,rot=(0,0,rotz))
    for s in (-1,1):
        box("niche_pilaster",(x+s*0.5*ca,y+s*0.5*sa,z),(0.18,0.24,1.9),STONE_L,rot=(0,0,rotz),detail=1)
    cyl("niche_arch",(x,y,z+0.85),0.48,0.48,0.2,STONE_L,10,rot=(math.pi/2,0,rotz),detail=1)
    box("niche_lintel",(x,y,z+1.28),(1.2,0.26,0.16),GOLD,rot=(0,0,rotz),detail=1)
    box("niche_plinth",(x-0.1*sa,y-0.1*ca,z-0.72),(0.62,0.34,0.3),MARBLE,rot=(0,0,rotz),detail=1)
    box("niche_sill",(x,y,z-0.95),(1.15,0.3,0.14),STONE_M,rot=(0,0,rotz),detail=1)
def timber_wall(x,y,z,w,h,rotz=0.0,cell=PLASTER):
    box("wall",(x,y,z+h/2),(w,0.34,h),cell,rot=(0,0,rotz))
    ca,sa=math.cos(rotz),math.sin(rotz)
    for t in (-w/2+0.12,0,w/2-0.12):
        box("timber_post",(x+t*ca+0.19*sa,y+t*sa-0.19*ca,z+h/2),(0.16,0.08,h),DWOOD,
            rot=(0,0,rotz),detail=1)
    box("timber_beam",(x+0.19*sa,y-0.19*ca,z+h-0.12),(w,0.08,0.18),DWOOD,rot=(0,0,rotz),detail=1)
    box("timber_beam2",(x+0.19*sa,y-0.19*ca,z+0.35),(w,0.08,0.16),DWOOD,rot=(0,0,rotz),detail=1)
def ground_tile(texfile):
    def build():
        img=bpy.data.images.load(os.path.join(OUT,"textures",texfile))
        m=bpy.data.materials.new("ground_"+texfile); m.use_nodes=True
        bsdf=m.node_tree.nodes["Principled BSDF"]
        tex=m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.interpolation='Closest'
        m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value=0.95
        box("tile_slab",(0,0,0.09),(4.0,4.0,0.18),STONE_M,mat_override=m)
        box("tile_edge",(0,0,0.045),(4.14,4.14,0.09),STONE_D,detail=1)
    return build

# ================= CH3 — West delta =================
def pool_base(cleansed):
    cyl("pool_plinth",(0,0,0.14),2.35,2.5,0.28,STONE_M,18)
    cyl("pool_ring",(0,0,0.55),1.95,2.1,0.62,STONE_L if cleansed else STONE_M,18)
    torus("pool_rim",(0,0,0.88),1.82,0.17,STONE_M if cleansed else STONE_L,maj_seg=20)
    cyl("pool_water",(0,0,0.9),1.72,1.72,0.08,WATER if cleansed else CORR,18,
        emissive=not cleansed)
    for i in range(8):  # rim blocks / offering bowls
        a=i*math.pi/4+0.2; x,y=math.cos(a)*2.05,math.sin(a)*2.05
        box("rim_block",(x,y,0.98),(0.42,0.34,0.24),STONE_L,rot=(0,0,-a),detail=1)
        if i%2==0:
            cyl("offering_bowl",(x*0.92,y*0.92,1.16),0.09,0.16,0.12,BRONZE,8,detail=1)
    for sx in (-1,1):  # broken shrine pillars behind pool (K-SANCT language)
        column(sx*1.7,1.85,1.5 if sx<0 else 0.9,0.19,MARBLE if cleansed else STONE_M)
    box("pool_steps",(0,-2.45,0.14),(1.5,0.7,0.28),STONE_M)
    box("pool_step2",(0,-2.2,0.34),(1.2,0.45,0.24),STONE_L,detail=1)
def pool_corrupted():
    pool_base(False)
    for i in range(9):  # anchored corruption growths on ring + in water
        a=i*2*math.pi/9+rng.uniform(-0.15,0.15); r=rng.uniform(1.15,1.95)
        x,y=math.cos(a)*r,math.sin(a)*r; h=rng.uniform(0.5,1.25)
        cyl("corr_spike",(x,y,0.75+h/2),0.17,0.015,h,CORR,6,emissive=True,
            rot=(rng.uniform(-0.28,0.28),rng.uniform(-0.28,0.28),0),detail=1 if h<0.75 else 0)
        ico("corr_growth",(x*1.12,y*1.12,0.55),(0.26,0.24,0.3),CORR,emissive=True,detail=1)
    for i in range(6):  # vein strips crawling over plinth
        a=i*math.pi/3+0.4
        box("corr_vein",(math.cos(a)*2.15,math.sin(a)*2.15,0.3),(0.16,0.85,0.1),CORR,
            emissive=True,rot=(0,0,-a+math.pi/2),detail=1)
    torus("corr_surface_ring",(0,0,0.86),1.25,0.13,CORR,emissive=True,maj_seg=18,detail=1)
    cyl("corr_centre",(0,0,0.87),0.72,0.72,0.07,CORR,14,emissive=True,detail=1)
    rubble(2.5,-1.6,4,0.45,STONE_D); rubble(-2.5,1.2,3,0.4,STONE_D)
def pool_cleansed():
    pool_base(True)
    # white crystal: sanctuary only, floating over cleansed pool
    ico("sanctuary_crystal",(0,0,1.95),(0.42,0.42,0.78),CRYSTAL,emissive=True,special="CRYSTAL")
    ico("crystal_shard",(0.55,0.3,1.45),(0.14,0.14,0.26),CRYSTAL,emissive=True,
        rot=(0.4,0.2,0),detail=1,special="CRYSTAL")
    ico("crystal_shard2",(-0.5,-0.35,1.55),(0.12,0.12,0.22),CRYSTAL,emissive=True,
        rot=(-0.3,0.4,0),detail=1,special="CRYSTAL")
    for i in range(7):  # lily pads + flowers, severed growth stubs (pale, inert)
        a=i*2*math.pi/7+0.5; x,y=math.cos(a)*1.25,math.sin(a)*1.25
        cyl("lily",(x,y,0.96),0.24,0.24,0.035,LEAF,8,detail=1)
        if i%2==0: sph("lily_flower",(x,y,1.05),(0.1,0.1,0.08),PARCH,seg=5,rings=3,detail=1)
    for i in range(4):
        a=i*math.pi/2+0.7
        cyl("severed_stub",(math.cos(a)*1.9,math.sin(a)*1.9,0.95),0.13,0.09,0.22,STONE_D,6,detail=1)
    flowers(2.3,-1.9,7,0.5); flowers(-2.3,-1.7,6,0.45)
def tent(x,y,rotz,cell=CANVAS):
    prism("tent",(x,y,0.02),2.2,2.6,1.55,cell,rotz=rotz)
    ca,sa=math.cos(rotz),math.sin(rotz)
    box("tent_flap",(x-1.28*sa,y-1.28*ca,0.62),(0.95,0.07,1.25),CANVAS_G,rot=(0.12,0,rotz))
    box("tent_dark",(x-1.24*sa,y-1.24*ca,0.55),(0.6,0.06,1.05),STONE_D,rot=(0,0,rotz),detail=1)
    cyl("tent_ridge_pole",(x,y,1.66),0.04,0.04,2.9,DWOOD,6,rot=(math.pi/2,0,rotz),detail=1)
    for sx in (-1,1):
        for sy in (-1,1):
            gx,gy=x+sx*1.45*ca-sy*1.5*sa,y+sx*1.45*sa+sy*1.5*ca
            cyl("guy_rope",((x+sx*1.0*ca-sy*1.2*sa+gx)/2,(y+sx*1.0*sa+sy*1.2*ca+gy)/2,0.4),
                0.018,0.018,1.05,STRAW,4,rot=(sy*0.7,sx*0.55,rotz),cap=False,detail=1)
            box("tent_peg",(gx,gy,0.09),(0.07,0.07,0.2),DWOOD,detail=1)
def scout_tents():
    tent(-1.7,0.3,0.25); tent(1.8,0.55,-0.35,CANVAS_G)
    box("camp_groundsheet",(0,-1.15,0.04),(3.4,1.1,0.07),CANVAS_G,detail=1)
    crate(-0.4,-1.2,0.28,0.56,0.2); crate(0.35,-1.25,0.24,0.48,-0.15)
    barrel(1.15,-1.2)
    box("banner_pole",(0.05,1.55,1.5),(0.09,0.09,3.0),DWOOD)
    banner(0.05,1.48,2.25,0.8,1.35)
    sph("bedroll",(-2.9,-0.9,0.18),(0.55,0.24,0.2),RED,detail=1)
    lantern(2.95,-0.75,1.55,post=True)
def register_desk():
    box("desk_top",(0,0,0.82),(1.9,0.85,0.09),WOOD)
    for sx in (-1,1):
        box("desk_side",(sx*0.85,0,0.4),(0.1,0.75,0.8),DWOOD)
    box("desk_drawer",(0.45,-0.36,0.62),(0.75,0.08,0.3),DWOOD,detail=1)
    sph("drawer_knob",(0.45,-0.43,0.62),(0.045,)*3,GOLD,detail=1)
    # open ledger: two angled parchment leaves on cover
    box("ledger_cover",(-0.25,0,0.9),(0.95,0.66,0.05),RED,detail=1)
    box("ledger_leaf_l",(-0.48,0,0.95),(0.44,0.6,0.03),PARCH,rot=(0,0.1,0),detail=1)
    box("ledger_leaf_r",(-0.02,0,0.95),(0.44,0.6,0.03),PARCH,rot=(0,-0.1,0),detail=1)
    for i in range(4):
        box("ledger_line",(-0.48,-0.2+i*0.13,0.975),(0.34,0.035,0.012),STONE_D,rot=(0,0.1,0),detail=1)
    cyl("ink_pot",(0.55,0.22,0.93),0.07,0.055,0.11,IRON,7,detail=1)
    cyl("quill",(0.62,0.1,1.0),0.012,0.05,0.3,PARCH,5,rot=(0.9,0,0.5),cap=False,detail=1)
    scrolls(0.62,-0.18,0.92,3)
    box("stool",(0,0.85,0.28),(0.55,0.45,0.09),WOOD,detail=1)
    for sx in (-1,1): box("stool_leg",(sx*0.2,0.85,0.13),(0.08,0.36,0.26),DWOOD,detail=1)
    crate(-1.45,0.25,0.26,0.52,0.3); scrolls(-1.45,0.25,0.56,4)
    # small field canopy over desk
    for sx in (-1,1):
        box("canopy_post",(sx*1.15,0.45,1.15),(0.08,0.08,2.3),DWOOD,detail=1)
    box("canopy",(0,0.1,2.38),(2.7,1.5,0.07),CANVAS,rot=(0.16,0,0))
    box("canopy_trim",(0,-0.62,2.26),(2.7,0.06,0.2),NAVY,rot=(0.16,0,0),detail=1)
def cordon():
    pts=[(-2.4,0),(-0.8,0.25),(0.8,0.25),(2.4,0)]
    for x,y in pts:
        box("cordon_post",(x,y,0.55),(0.12,0.12,1.1),DWOOD)
        sph("post_cap",(x,y,1.16),(0.1,0.1,0.09),GOLD,detail=1)
        cyl("post_base",(x,y,0.09),0.24,0.3,0.18,STONE_M,8,detail=1)
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):  # sagging navy rope, 3 segments
        for i in range(3):
            t0,t1=i/3,(i+1)/3
            ax,ay=x1+(x2-x1)*t0,y1+(y2-y1)*t0; bx,by=x1+(x2-x1)*t1,y1+(y2-y1)*t1
            az=1.02-math.sin(t0*math.pi)*0.16; bz=1.02-math.sin(t1*math.pi)*0.16
            mx,my,mz=(ax+bx)/2,(ay+by)/2,(az+bz)/2
            ln=math.sqrt((bx-ax)**2+(by-ay)**2+(bz-az)**2)
            cyl("cordon_rope",(mx,my,mz),0.032,0.032,ln,NAVY,5,
                rot=(0,math.pi/2-math.atan2(bz-az,math.hypot(bx-ax,by-ay)),
                     math.atan2(by-ay,bx-ax)),cap=False,detail=1)
    box("cordon_sign",(0,-0.32,0.62),(0.95,0.06,0.55),WOOD,rot=(-0.08,0,0))
    box("sign_parchment",(0,-0.37,0.62),(0.78,0.03,0.4),PARCH,rot=(-0.08,0,0),detail=1)
    for sx in (-1,1): box("sign_leg",(sx*0.35,-0.28,0.25),(0.07,0.07,0.55),DWOOD,detail=1)
    crate(2.95,-0.5,0.24,0.48,0.4)
def signal_brazier():
    cyl("brazier_base",(0,0,0.16),0.75,0.9,0.32,STONE_M,10)
    for i in range(3):
        a=i*2*math.pi/3+0.5
        cyl("brazier_leg",(math.cos(a)*0.42,math.sin(a)*0.42,0.72),0.05,0.04,0.95,IRON,6,
            rot=(math.sin(a)*0.42,-math.cos(a)*0.42,0))
    cyl("brazier_bowl",(0,0,1.28),0.34,0.68,0.42,IRON,12)
    torus("brazier_rim",(0,0,1.5),0.66,0.055,BRONZE,maj_seg=14,detail=1)
    sph("coals",(0,0,1.52),(0.52,0.52,0.2),SCORCH,detail=1)
    for i in range(6):
        a=rng.uniform(0,6.28)
        sph("ember",(math.cos(a)*0.3,math.sin(a)*0.3,1.62),(0.09,0.09,0.07),AMBER,
            emissive=True,seg=5,rings=3,detail=1)
    cyl("flame",(0,0,1.95),0.3,0.03,0.75,AMBER,7,emissive=True,cap=False)
    cyl("flame_inner",(0.08,0.05,1.88),0.17,0.02,0.55,RED,6,emissive=True,cap=False,detail=1)
    for i in range(5):  # firewood stack
        cyl("log",(1.25,-0.5+i*0.001,0.16+(i//3)*0.26),0.12,0.12,0.95,DWOOD,7,
            rot=(math.pi/2,0,0.15),detail=1)
        if i<3: cyl("log",(1.25,-0.75+i*0.27,0.16),0.12,0.12,0.95,WOOD,7,rot=(math.pi/2,0,0),detail=1)
    barrel(-1.3,-0.45); cyl("bucket_water",(-1.3,-0.45,0.86),0.24,0.24,0.04,WATER,9,detail=1)
def edge_field():
    fence_run(-1.6,0.85,3.6,rotz=0.06,broken=True)
    fence_run(2.05,0.7,2.4,rotz=-0.5,broken=True)
    # gate ajar, hanging tilted
    box("gate_frame",(0.55,-0.15,0.55),(1.15,0.07,0.95),WOOD,rot=(0.06,0.1,0.85))
    for dz in (-0.3,0.05,0.38):
        box("gate_rail",(0.55,-0.19,0.55+dz),(1.15,0.05,0.13),DWOOD,rot=(0.06,0.1,0.85),detail=1)
    box("field_soil",(0,-1.35,0.09),(5.6,1.7,0.18),DIRT)
    for i in range(4):  # crop ridges + wheat tufts
        y=-1.95+i*0.42
        box("crop_ridge",(0,y,0.24),(5.5,0.26,0.14),DIRT,detail=1)
        for j in range(9):
            x=-2.5+j*0.62+rng.uniform(-0.1,0.1)
            cyl("wheat",(x,y,0.58),0.13,0.02,0.55,STRAW if j%2 else HERB,6,cap=False,detail=1)
    sph("hay_bale",(2.85,-1.5,0.42),(0.48,0.48,0.42),STRAW,detail=1)
    cyl("hay_band",(2.85,-1.5,0.42),0.5,0.5,0.08,DWOOD,10,rot=(math.pi/2,0,0),detail=1)
    rubble(-2.9,-0.4,3,0.35,STONE_M)
def bell_post():
    for sx in (-1,1):
        box("bell_post",(sx*0.85,0,1.45),(0.2,0.2,2.9),DWOOD)
        box("post_brace",(sx*1.25,0,0.65),(0.12,0.12,1.5),WOOD,rot=(0,sx*0.62,0),detail=1)
        cyl("post_foot",(sx*0.85,0,0.14),0.34,0.42,0.28,STONE_M,8,detail=1)
    box("bell_beam",(0,0,2.95),(2.3,0.2,0.22),DWOOD)
    roof(0,0,3.08,2.5,1.15,0.55,TERRA,rotz=math.pi/2)
    bell(0,0,2.35,1.15,special="BELL")
    cyl("bell_rope",(0.28,0,1.55),0.025,0.025,1.5,STRAW,4,cap=False,detail=1)
    # fire-brand rack: torches ready for the dusk climax
    box("brand_rack",(1.85,-0.55,0.5),(1.15,0.14,0.12),DWOOD,detail=1)
    for sx in (-1,1): box("rack_leg",(1.85+sx*0.48,-0.55,0.25),(0.09,0.3,0.5),DWOOD,detail=1)
    for i in range(4):
        x=1.45+i*0.27
        cyl("brand",(x,-0.55,0.82),0.035,0.045,0.75,DWOOD,6,rot=(0.18,0,0),detail=1)
        sph("brand_head",(x,-0.62,1.22),(0.09,0.09,0.13),SCORCH,seg=5,rings=3,detail=1)
        if i==1: cyl("brand_flame",(x,-0.64,1.42),0.09,0.015,0.3,AMBER,6,emissive=True,cap=False,detail=1)
    barrel(-1.85,-0.55); cyl("bucket_water2",(-1.85,-0.55,0.86),0.24,0.24,0.04,WATER,9,detail=1)
    crate(-1.8,0.55,0.24,0.48,-0.2)
def scorched_set():
    for (x,y,s,rz) in [(-1.5,0.3,1.5,0.4),(0.4,-0.5,1.9,1.2),(1.9,0.55,1.15,2.1)]:
        ico("scorch_patch",(x,y,0.045),(s,s*0.72,0.055),SCORCH,rot=(0,0,rz))
        ico("ash_centre",(x,y,0.085),(s*0.55,s*0.4,0.05),STONE_D,rot=(0,0,rz+0.5),detail=1)
    for i in range(5):  # charred stakes / fence remnants
        x=-2.2+i*1.05; h=rng.uniform(0.35,0.85)
        box("charred_post",(x,1.05,0.1+h/2),(0.11,0.11,h),SCORCH,
            rot=(rng.uniform(-0.16,0.16),rng.uniform(-0.16,0.16),0),detail=1)
    box("charred_rail",(-0.15,1.02,0.32),(3.6,0.07,0.12),SCORCH,rot=(0,0.05,0.03),detail=1)
    for i in range(7):
        sph("ember_bit",(rng.uniform(-2.2,2.4),rng.uniform(-1.0,0.9),0.16),(0.06,)*3,AMBER,
            emissive=True,seg=5,rings=3,detail=1)
    rubble(2.6,-0.9,4,0.4,SCORCH)
def grave_set(revisited):
    box("grave_path",(0,-1.7,0.035),(0.95,2.3,0.07),GRAVEL)
    for i in range(5):
        box("path_stone",(rng.uniform(-0.22,0.22),-2.6+i*0.48,0.085),(0.42,0.34,0.05),
            STONE_M,rot=(0,0,rng.uniform(-0.2,0.2)),detail=1)
    sph("grave_mound",(0,0.25,0.1),(0.85,1.35,0.34),MOSS if revisited else DIRT)
    if not revisited:
        sph("fresh_earth",(0,0.25,0.2),(0.68,1.12,0.3),DIRT,detail=1)
    # headstone: rounded-top variant of briar_grave_stone_p22 language
    box("headstone",(0,1.35,0.62),(0.85,0.18,1.05),STONE_M if revisited else STONE_L)
    cyl("headstone_top",(0,1.35,1.15),0.425,0.425,0.18,STONE_M if revisited else STONE_L,11,
        rot=(math.pi/2,0,0))
    box("headstone_tablet",(0,1.24,0.72),(0.58,0.05,0.62),MARBLE,detail=1)  # blank, no text
    box("headstone_base",(0,1.35,0.12),(1.1,0.42,0.24),STONE_M,detail=1)
    if revisited:
        for i in range(3):  # moss creeping on stone
            ico("stone_moss",(rng.uniform(-0.35,0.35),1.22,rng.uniform(0.3,1.15)),(0.15,0.06,0.13),MOSS,detail=1)
        lantern(0.95,0.95,0.62,post=True)
        cyl("offering_bowl",(-0.8,0.85,0.14),0.11,0.2,0.16,BRONZE,8,detail=1)
        flowers(0,0.1,6,0.55,z=0.3); flowers(-1.15,-0.4,3,0.4)
    else:
        flowers(0,0.15,7,0.5,z=0.32)
        for i in range(4):  # herb sprigs laid on fresh grave
            cyl("herb_sprig",(-0.35+i*0.23,-0.35,0.42),0.09,0.02,0.34,HERB,6,
                rot=(1.25,0,rng.uniform(-0.4,0.4)),cap=False,detail=1)
    bench(1.75,-0.55,rotz=-0.5,cell=WOOD if not revisited else CANVAS_G)
    fence_run(-1.85,0.6,2.6,rotz=math.pi/2,broken=False)
    sph("grave_shrub",(-1.55,1.5,0.42),(0.52,0.46,0.44),LEAF_D,detail=1)
    flowers(-1.55,1.15,3,0.35,z=0.35)
def poi_plough():
    box("plough_beam",(0,0,0.55),(2.5,0.13,0.16),DWOOD,rot=(0,0.1,0.12))
    for sx in (-1,1):
        box("plough_handle",(-1.25,sx*0.26,0.72),(0.75,0.08,0.1),WOOD,rot=(0,-0.55,sx*0.25),detail=1)
        box("plough_stilt",(-0.95,sx*0.2,0.38),(0.09,0.09,0.75),DWOOD,rot=(0,0.25,0),detail=1)
    prism("plough_share",(1.15,0,0.06),0.55,0.7,0.42,IRON,rotz=math.pi/2)
    box("mouldboard",(0.72,0.24,0.34),(0.65,0.06,0.5),IRON,rot=(0.3,0.2,0.35),detail=1)
    torus("plough_wheel",(-0.15,0.52,0.42),0.4,0.055,DWOOD,rot=(0,math.pi/2,0),maj_seg=13)
    for i in range(4):
        a=i*math.pi/4
        cyl("wheel_spoke",(-0.15,0.52,0.42),0.03,0.03,0.78,WOOD,5,rot=(a,0,0),cap=False,detail=1)
    box("broken_shaft",(1.75,-0.75,0.14),(1.15,0.1,0.12),WOOD,rot=(0,0.06,-0.7),detail=1)
    sph("soil_heap",(0.9,-0.6,0.16),(0.62,0.5,0.3),DIRT,detail=1)
    flowers(-1.6,-0.8,6,0.45)
def poi_beehives():
    for i,(x,y) in enumerate([(-1.15,0.25),(0.05,-0.35),(1.2,0.3)]):
        box("hive_stand",(x,y,0.24),(0.72,0.72,0.1),DWOOD,detail=1)
        for sx in (-1,1):
            for sy in (-1,1):
                box("hive_leg",(x+sx*0.28,y+sy*0.28,0.1),(0.08,0.08,0.2),DWOOD,detail=1)
        for j in range(3):
            cyl("hive_ring",(x,y,0.48+j*0.3),0.42-j*0.05,0.38-j*0.05,0.3,STRAW,8,
                detail=1 if j==2 else 0)
        cyl("hive_cap",(x,y,1.5),0.46,0.1,0.34,TERRA if i==1 else DWOOD,9,detail=1)
        box("hive_door",(x,y-0.4,0.42),(0.3,0.06,0.12),STONE_D,detail=1)
    flowers(0,0.95,6,1.3); flowers(0.6,-1.05,4,0.9)
    crate(-2.0,-0.75,0.24,0.48,0.25)
def poi_cairn():
    layers=[(0.95,0.3,5),(0.72,0.72,4),(0.5,1.08,3),(0.3,1.4,2)]
    for r,z,n in layers:
        for i in range(n):
            a=i*2*math.pi/n+z
            ico("cairn_stone",(math.cos(a)*r*0.62,math.sin(a)*r*0.62,z),
                (r*0.52,r*0.44,r*0.34),STONE_M if i%2 else STONE_L,
                rot=(rng.uniform(0,3),rng.uniform(0,3),rng.uniform(0,3)),
                detail=1 if r<0.55 else 0)
    box("cairn_marker",(0,0,1.78),(0.34,0.12,0.62),MARBLE)
    box("marker_band",(0,-0.08,1.92),(0.36,0.04,0.1),GOLD,detail=1)
    sph("cairn_moss",(0.45,0.3,0.85),(0.3,0.22,0.18),MOSS,detail=1)
    flowers(1.05,-0.65,4,0.45); rubble(-1.1,-0.5,3,0.35,STONE_M)
    box("cairn_path",(0,-1.55,0.035),(0.85,1.7,0.07),GRAVEL,detail=1)

# ================= CH9 — church lands =================
def village_return():
    fence_run(-1.7,0.75,3.2,rotz=0.04)
    fence_run(2.15,0.75,2.3,rotz=0.04)
    # repaired gate with wreath (village changed, tended again)
    box("return_gate",(0.42,0.72,0.58),(1.25,0.07,1.02),WOOD,rot=(0,0,0.03))
    for dz in (-0.34,0.0,0.34):
        box("gate_rail2",(0.42,0.67,0.58+dz),(1.25,0.05,0.14),DWOOD,detail=1)
    torus("wreath",(0.42,0.6,0.78),0.3,0.09,LEAF,rot=(math.pi/2,0,0),maj_seg=13,detail=1)
    flowers(0.42,0.52,6,0.26,z=0.62)
    # laundry line: cream/rust cloth, no heraldry
    for sx in (-1,1): box("laundry_post",(-2.6+sx*0.0,-1.0,0.95) if sx<0 else (0.4,-1.15,0.95),
                          (0.1,0.1,1.9),DWOOD,detail=1)
    cyl("laundry_line",(-1.1,-1.08,1.82),0.018,0.018,3.05,STRAW,4,rot=(0,math.pi/2,0.05),cap=False,detail=1)
    for i,(x,cell) in enumerate([(-2.15,PLASTER),(-1.45,TERRA),(-0.75,CANVAS),(-0.1,PLASTER_W)]):
        box("laundry",(x,-1.08,1.38),(0.58,0.05,0.82),cell,rot=(0.05,0,rng.uniform(-0.04,0.04)),detail=1)
    for i in range(6):  # firewood stack
        cyl("firewood",(2.35,-0.95+(i%3)*0.27,0.17+(i//3)*0.27),0.125,0.125,1.0,
            WOOD if i%2 else DWOOD,7,rot=(0,math.pi/2,0),detail=1)
    bench(1.9,-1.75,rotz=0.15)
    lantern(-3.05,0.35,1.7,post=True)
    flowers(2.9,0.1,7,0.45); crate(-2.95,-1.8,0.26,0.52,0.2)
def pantheon_church():
    box("church_plinth",(0,0,0.22),(7.6,10.6,0.44),STONE_M)
    steps(0,-5.85,2.6,3,rise=0.16,run=0.42,cell=STONE_L)
    # nave + side aisles
    box("nave",(0,0.7,3.1),(4.6,8.6,5.4),STONE_L)
    for sx in (-1,1):
        box("aisle",(sx*2.95,0.7,1.95),(1.5,8.2,3.1),STONE_M)
        prism("aisle_roof",(sx*2.9,0.7,3.5),1.65,8.5,0.85,SLATE)
        for i in range(4):  # 8 god niches total, 4 per side, empty architecture
            y=-2.45+i*2.1
            niche(sx*3.8,y,1.92,rotz=math.pi/2 if sx>0 else -math.pi/2)
        for i in range(3):  # buttresses between niches
            y=-1.4+i*2.1
            frustum("buttress",(sx*3.85,y,0.4),0.75,0.45,0.7,0.55,2.9,STONE_M)
            box("buttress_cap",(sx*3.85,y,3.42),(0.62,0.68,0.24),STONE_L,detail=1)
        for i in range(4):  # clerestory windows above aisle roof
            window(sx*2.32,-2.45+i*2.1,4.55,0.55,1.25,AMBER,rotz=math.pi/2 if sx>0 else -math.pi/2)
    roof(0,0.7,5.8,5.3,9.3,2.5,SLATE)
    for sx in (-1,1):  # gold finials along ridge ends
        ico("ridge_finial",(0,0.7+sx*4.55,8.5),(0.16,0.16,0.3),GOLD,detail=1)
    # apse (back, +Y): half-round end with tall windows
    cyl("apse",(0,5.0,2.9),2.3,2.3,5.0,STONE_L,14)
    cyl("apse_roof",(0,5.0,5.9),2.55,0.25,1.15,SLATE,14)
    for a in (-0.7,0,0.7):
        window(math.sin(a)*2.32,5.0+math.cos(a)*2.32,3.4,0.55,1.7,NAVY_GLASS,rotz=-a)
    # front tower (-Y) with spire, rose window, door, the one banner
    box("tower",(0,-4.15,4.0),(3.1,2.2,7.6),STONE_L)
    box("tower_plinth",(0,-4.15,0.55),(3.45,2.5,1.1),STONE_M,detail=1)
    box("tower_cornice",(0,-4.15,7.55),(3.5,2.6,0.35),STONE_M,detail=1)
    for sx in (-1,1):
        for sy in (-1,1):
            cyl("tower_pinnacle",(sx*1.55,-4.15+sy*1.1,8.25),0.3,0.05,1.15,SLATE,7,detail=1)
            sph("pinnacle_ball",(sx*1.55,-4.15+sy*1.1,7.82),(0.17,)*3,GOLD,detail=1)
        window(sx*1.57,-4.15,5.6,0.6,1.6,AMBER,rotz=math.pi/2 if sx>0 else -math.pi/2)
        box("tower_buttress",(sx*1.7,-5.05,1.7),(0.55,0.7,3.0),STONE_M,detail=1)
    cyl("spire",(0,-4.15,9.15),1.95,0.06,2.9,SLATE,8)
    ico("spire_finial",(0,-4.15,10.85),(0.17,0.17,0.42),GOLD,detail=1)
    box("finial_cross_v",(0,-4.15,11.35),(0.09,0.09,0.62),GOLD,detail=1)
    box("finial_cross_h",(0,-4.15,11.45),(0.42,0.09,0.09),GOLD,detail=1)
    # belfry openings under cornice
    for sx in (-0.75,0.75):
        box("belfry",(sx,-5.28,6.55),(0.85,0.14,1.35),STONE_D,detail=1)
        cyl("belfry_arch",(sx,-5.28,7.22),0.42,0.42,0.14,STONE_M,9,rot=(math.pi/2,0,0),detail=1)
    bell(0,-5.05,6.35,0.85,special="BELL")
    # rose window: navy glass, gold ring + spokes, amber centre
    cyl("rose_glass",(0,-5.3,4.85),0.95,0.95,0.14,NAVY_GLASS,16,rot=(math.pi/2,0,0))
    torus("rose_ring",(0,-5.38,4.85),0.95,0.1,GOLD,rot=(math.pi/2,0,0),maj_seg=18,detail=1)
    for i in range(6):
        a=i*math.pi/3
        box("rose_spoke",(math.cos(a)*0.48,-5.4,4.85+math.sin(a)*0.48),(0.95,0.06,0.1),
            STONE_L,rot=(0,-a,0),detail=1)
    cyl("rose_centre",(0,-5.42,4.85),0.3,0.3,0.1,AMBER,10,rot=(math.pi/2,0,0),emissive=True,detail=1)
    door(0,-5.3,0.44,1.35,2.5,DWOOD)
    arch(0,-5.45,0.44,1.7,2.55,STONE_L,thick=0.34,depth=0.4)
    banner(1.95,-5.05,3.1,0.9,1.7)
    lantern(-2.15,-5.6,2.0,post=True); lantern(2.15,-5.6,2.0,post=True)
def chapter_house():
    box("ch_plinth",(0,0,0.2),(6.4,4.9,0.4),STONE_M)
    box("ch_body",(0,0.25,2.0),(5.8,4.2,3.6),STONE_L)
    roof(0,0.25,3.8,6.5,4.9,1.9,SLATE,rotz=math.pi/2)
    for sx in (-1,1):  # corner turrets
        cyl("turret",(sx*2.95,-1.75,2.5),0.62,0.68,4.6,STONE_M,10)
        cyl("turret_roof",(sx*2.95,-1.75,5.35),0.85,0.04,1.15,SLATE,10,detail=1)
        window(sx*2.95,-2.42,3.3,0.42,0.95,AMBER)
    door(0,-1.9,0.4,1.1,2.2,DWOOD)
    steps(0,-2.55,1.9,2,rise=0.2,run=0.4,cell=STONE_M)
    for sx in (-1.85,1.85):
        window(sx,-1.9,2.75,0.65,1.3,AMBER)
        window(sx,-1.9,1.35,0.6,0.95,NAVY_GLASS)
    for sx in (-1,1):
        for y in (-0.9,1.1):
            window(sx*2.92,y,2.6,0.6,1.2,AMBER,rotz=math.pi/2 if sx>0 else -math.pi/2)
    box("ch_chimney",(1.8,1.2,5.35),(0.6,0.6,1.25),STONE_M,detail=1)
    box("ch_chimney_cap",(1.8,1.2,6.02),(0.78,0.78,0.16),STONE_D,detail=1)
    # cloister walk along front: small columns + lean-to roof
    for i in range(5):
        column(-2.4+i*1.2,-2.85,1.85,0.13,STONE_L,z0=0.4)
    box("cloister_roof",(0,-2.45,2.72),(5.6,1.35,0.1),TERRA,rot=(0.32,0,0))
    bench(-1.8,-2.5); crate(2.45,-2.55,0.66,0.52,0.2); barrel(3.05,-2.5,z0=0.4)
def records_annex(opened):
    box("an_plinth",(0,0,0.2),(5.2,4.2,0.4),STONE_M)
    box("an_body",(0,0.3,1.95),(4.7,3.6,3.5),STONE_M)
    roof(0,0.3,3.7,5.4,4.3,1.35,SLATE,rotz=math.pi/2)
    for sx in (-1.65,1.65):
        window(sx,-1.52,2.7,0.55,1.05,NAVY_GLASS)
        for bx in (-0.2,0,0.2):  # window bars: records vault
            box("win_bar",(sx+bx,-1.66,2.7),(0.045,0.05,1.05),IRON,detail=1)
    steps(0,-2.2,2.0,2,rise=0.2,run=0.4,cell=STONE_L)
    if not opened:
        door(0,-1.55,0.4,1.25,2.35,IRON)
        box("vault_lock",(0,-1.72,1.55),(0.42,0.12,0.52),GOLD,detail=1)
        cyl("lock_ring",(0,-1.8,1.32),0.14,0.14,0.05,IRON,9,rot=(math.pi/2,0,0),detail=1)
        box("seal_ribbon",(0.3,-1.7,1.95),(0.14,0.04,0.7),RED,rot=(0,0,0.25),detail=1)
        lantern(1.15,-1.95,2.1,post=True)
        crate(-1.9,-1.9,0.66,0.52,0.15)
    else:
        box("annex_dark",(0,-1.5,1.55),(1.5,0.14,2.5),STONE_D)
        # interior shelves with ledgers visible through opened doorway
        for sh in range(3):
            z=0.95+sh*0.62
            box("shelf",(0,-1.38,z-0.28),(1.35,0.3,0.07),DWOOD,detail=1)
            books(0,-1.4,z,n=6,w=1.25)
        for sx in (-1,1):  # heavy doors swung open
            box("vault_door",(sx*1.05,-1.95,1.55),(0.95,0.1,2.35),IRON,rot=(0,0,sx*0.95),
                special="DOOR_L" if sx<0 else "DOOR_R")
            box("vault_door_band",(sx*1.05,-2.02,2.25),(0.9,0.05,0.16),GOLD,rot=(0,0,sx*0.95),
                detail=1,special="DOOR_L" if sx<0 else "DOOR_R")
        # records brought out: crates of scrolls, reading table, fallen seal
        crate(-1.95,-2.0,0.66,0.56,0.2); scrolls(-1.95,-2.0,0.98,4)
        crate(1.95,-2.05,0.62,0.5,-0.25); books(1.95,-2.05,0.98,n=4,w=0.42)
        box("reading_table",(0.1,-2.85,0.78),(1.6,0.75,0.08),WOOD)
        for sx in (-1,1): box("table_leg",(0.1+sx*0.68,-2.85,0.38),(0.09,0.6,0.76),DWOOD,detail=1)
        box("open_record",(0.1,-2.85,0.86),(0.85,0.58,0.05),PARCH,detail=1)
        box("seal_fallen",(0.85,-1.75,0.46),(0.3,0.3,0.07),GOLD,rot=(0.3,0.2,0.6),detail=1)
        lantern(-1.25,-2.6,1.9,post=True)
def hostel(variant):
    body=PLASTER if variant==0 else PLASTER_W
    roofcell=TERRA if variant==0 else SLATE
    box("ho_plinth",(0,0,0.18),(5.6,4.3,0.36),STONE_M)
    timber_wall(0,-1.85,0.36,5.2,2.5,cell=body)
    box("ho_body",(0,0.15,1.62),(5.2,3.7,2.55),body)
    box("ho_upper",(0,0.15,3.55),(5.5,3.95,1.35),body)
    for sx in (-1,1):
        box("ho_corner",(sx*2.68,-1.85,3.55),(0.2,0.2,1.4),DWOOD,detail=1)
    box("ho_beam",(0,-1.92,2.95),(5.55,0.12,0.2),DWOOD,detail=1)
    roof(0,0.15,4.22,6.2,4.7,1.75,roofcell,rotz=math.pi/2)
    door(-1.5 if variant==0 else 1.5,-1.98,0.36,1.0,2.05,DWOOD)
    steps(-1.5 if variant==0 else 1.5,-2.5,1.5,2,rise=0.18,run=0.38,cell=STONE_M)
    for x in (-2.1,-0.5,0.7,2.1):
        if abs(x-(-1.5 if variant==0 else 1.5))>0.8:
            window(x,-1.98,1.75,0.58,0.95,AMBER)
    for x in (-2.0,-0.7,0.7,2.0):
        window(x,-1.88,3.6,0.55,0.85,AMBER if (x>0)==(variant==0) else NAVY_GLASS)
        box("flower_box",(x,-2.05,3.08),(0.7,0.24,0.2),DWOOD,detail=1)
        flowers(x,-2.08,3,0.24,z=3.18)
    # hanging blank sign + porch bench, barrels, firewood
    sx=1.9 if variant==0 else -1.9
    box("sign_post",(sx,-2.55,1.15),(0.11,0.11,2.3),DWOOD,detail=1)
    box("sign_arm",(sx,-2.8,2.22),(0.08,0.65,0.08),DWOOD,detail=1)
    box("sign_board",(sx,-2.95,1.78),(0.72,0.06,0.6),WOOD,detail=1)
    cyl("sign_disc",(sx,-3.0,1.78),0.19,0.19,0.05,GOLD,10,rot=(math.pi/2,0,0),detail=1)
    bench(0.3,-2.6); barrel(2.55,-2.35); barrel(-2.55,-2.3)
    box("ho_chimney",(-1.7 if variant==0 else 1.7,0.9,5.5),(0.55,0.55,1.2),STONE_M,detail=1)
def church_gate():
    for sx in (-1,1):
        box("gate_pier",(sx*2.15,0,1.65),(0.95,0.95,3.3),STONE_L)
        box("pier_plinth",(sx*2.15,0,0.3),(1.2,1.2,0.6),STONE_M,detail=1)
        box("pier_cap",(sx*2.15,0,3.42),(1.22,1.22,0.26),STONE_M,detail=1)
        cyl("pier_finial",(sx*2.15,0,3.95),0.34,0.05,0.85,SLATE,7,detail=1)
        sph("pier_ball",(sx*2.15,0,3.6),(0.16,)*3,GOLD,detail=1)
        lantern(sx*2.15,-0.62,2.55)
        # low flanking walls with coping
        box("gate_wall",(sx*4.05,0,0.85),(2.9,0.45,1.7),STONE_M)
        box("wall_coping",(sx*4.05,0,1.8),(3.05,0.62,0.2),STONE_L,detail=1)
        for i in range(3):
            cyl("wall_spike",(sx*(3.15+i*0.9),0,2.05),0.06,0.02,0.34,IRON,5,detail=1)
    arch(0,0,3.05,3.35,0.55,STONE_L,thick=0.42,depth=0.7)
    # iron gate leaves, closed
    for sx in (-1,1):
        for i in range(5):
            x=sx*(0.18+i*0.36)
            cyl("gate_bar",(x,0,1.35),0.035,0.035,2.5,IRON,5,detail=1)
            cyl("gate_spike",(x,0,2.72),0.05,0.005,0.26,IRON,5,detail=1)
        for z in (0.45,1.45,2.42):
            box("gate_rail_iron",(sx*0.88,0,z),(1.72,0.07,0.11),IRON,detail=1)
    cyl("gate_medallion",(0,-0.09,1.85),0.34,0.34,0.07,GOLD,12,rot=(math.pi/2,0,0),detail=1)
    banner(-2.15,-0.56,2.0,0.78,1.35)  # the one banner on this prop
    box("gate_path",(0,-1.15,0.05),(3.4,1.7,0.1),GRAVEL,detail=1)
def register_office():
    # interior dressing set: counter, ledger shelves, strongbox, notice board
    box("office_floor",(0,0,0.06),(4.4,2.6,0.12),WOOD)
    box("counter",(0,-0.75,0.62),(3.4,0.7,1.0),DWOOD)
    box("counter_top",(0,-0.75,1.16),(3.6,0.85,0.09),WOOD)
    box("counter_panel",(0,-1.12,0.62),(3.0,0.05,0.7),WOOD,detail=1)
    box("ledger_open",(-0.9,-0.75,1.24),(0.85,0.58,0.05),PARCH,detail=1)
    box("ledger_cover2",(-0.9,-0.75,1.2),(0.92,0.64,0.04),NAVY,detail=1)
    scrolls(0.55,-0.8,1.26,4); cyl("ink_pot2",(1.25,-0.6,1.26),0.07,0.055,0.11,IRON,7,detail=1)
    lantern(1.55,-0.95,1.42)
    for sx in (-1.45,0,1.45):  # shelf units behind counter
        box("shelf_frame",(sx,0.85,1.35),(1.3,0.42,2.5),DWOOD)
        for sh in range(4):
            z=0.55+sh*0.58
            box("shelf_board",(sx,0.62,z-0.26),(1.18,0.34,0.06),WOOD,detail=1)
            if sh%2: scrolls(sx-0.25,0.6,z,4)
            else: books(sx,0.62,z,n=6,w=1.1)
    box("strongbox",(1.85,-0.15,0.36),(0.75,0.55,0.6),IRON,detail=1)
    box("strongbox_lid",(1.85,-0.15,0.7),(0.8,0.6,0.12),DWOOD,detail=1)
    sph("strongbox_lock",(1.85,-0.46,0.55),(0.09,)*3,GOLD,detail=1)
    box("notice_board",(-1.95,-0.35,1.35),(0.95,0.07,1.25),DWOOD,rot=(0,0,0.5),detail=1)
    for i in range(4):
        box("notice",(-1.95+ (i%2-0.5)*0.42*0.88,-0.42-(i%2-0.5)*0.2,1.12+(i//2)*0.48),
            (0.36,0.03,0.42),PARCH,rot=(0,0,0.5),detail=1)
    box("office_stool",(0.4,0.05,0.3),(0.55,0.45,0.09),WOOD,detail=1)
def waystation():
    box("ws_floor",(0,0,0.14),(7.4,3.9,0.28),STONE_M)
    box("ws_back",(0,1.75,1.85),(7.0,0.4,3.4),STONE_L)
    for sx in (-1,1):
        box("ws_side",(sx*3.45,0.4,1.85),(0.4,3.1,3.4),STONE_M)
        window(sx*3.68,0.2,2.4,0.55,1.0,AMBER,rotz=math.pi/2 if sx>0 else -math.pi/2)
    for i in range(5):  # open arcade front
        column(-3.0+i*1.5,-1.55,2.35,0.16,STONE_L,z0=0.28)
    box("ws_beam",(0,-1.55,3.28),(7.2,0.35,0.32),DWOOD)
    roof(0,0.1,3.55,7.9,4.9,1.55,TERRA,rotz=math.pi/2)
    for x in (-2.2,0,2.2):  # hearth niches in back wall, benches, tables
        box("hearth",(x,1.5,0.85),(1.05,0.35,1.3),STONE_D,detail=1)
        sph("hearth_embers",(x,1.32,0.42),(0.32,0.2,0.16),AMBER,emissive=True,detail=1)
    bench(-2.2,-0.55); bench(2.2,-0.55)
    box("ws_table",(0,-0.6,0.78),(1.7,0.8,0.09),WOOD)
    for sx in (-1,1): box("ws_table_leg",(sx*0.7,-0.6,0.4),(0.1,0.65,0.76),DWOOD,detail=1)
    crate(-3.15,-1.15,0.56,0.56,0.2); barrel(3.2,-1.2,z0=0.28)
    box("trough",(2.9,1.15,0.5),(1.5,0.55,0.45),DWOOD,detail=1)
    box("trough_water",(2.9,1.15,0.74),(1.34,0.4,0.05),WATER,detail=1)
    lantern(-3.55,-1.9,2.0,post=True)
    box("ws_sign",(-3.55,-2.05,1.35),(0.66,0.06,0.52),WOOD,detail=1)
def shrine_kitchen():
    box("kitchen_floor",(0,0,0.09),(5.2,3.8,0.18),GRAVEL)
    for sx in (-1,1):
        for sy in (-1,1):
            box("kitchen_post",(sx*2.35,sy*1.55,1.35),(0.16,0.16,2.7),DWOOD)
    roof(0,0,2.72,5.9,4.5,1.25,STRAW,rotz=math.pi/2)
    # stone hearth + hanging pot
    box("hearth_base",(0,1.15,0.5),(1.9,0.95,1.0),STONE_M)
    box("hearth_mouth",(0,0.72,0.52),(1.05,0.3,0.75),SCORCH,detail=1)
    sph("kitchen_fire",(0,0.78,0.5),(0.4,0.22,0.26),AMBER,emissive=True,detail=1)
    cyl("chimney",(0,1.35,2.6),0.34,0.42,2.4,STONE_M,9,detail=1)
    for sx in (-1,1):
        cyl("pot_chain",(sx*0.45,0.55,1.35),0.025,0.025,1.1,IRON,4,rot=(0,sx*0.35,0),cap=False,detail=1)
    sph("cooking_pot",(0,0.5,0.78),(0.42,0.42,0.36),IRON,detail=1)
    cyl("pot_rim",(0,0.5,1.1),0.36,0.36,0.08,BRONZE,11,detail=1)
    for x in (-1.7,1.7):  # long tables + benches
        box("kitchen_table",(x,-0.85,0.76),(1.9,0.8,0.09),WOOD)
        for sx in (-1,1): box("kt_leg",(x+sx*0.8,-0.85,0.38),(0.1,0.65,0.74),DWOOD,detail=1)
        bench(x,-1.75)
        for i in range(3):
            cyl("bowl",(x-0.55+i*0.55,-0.85,0.86),0.08,0.15,0.1,TERRA,8,detail=1)
    for i in range(5):  # herb bundles under eave
        cyl("herb_bundle",(-1.9+i*0.95,-1.72,2.25),0.14,0.03,0.42,HERB if i%2 else MOSS,6,
            cap=False,detail=1)
    barrel(-2.75,0.9); crate(2.8,0.85,0.26,0.52,-0.2); sph("grain_sack",(2.75,-0.1,0.3),(0.36,0.32,0.34),STRAW,detail=1)
    niche(0,1.62,2.15)  # small shrine niche over hearth, empty
def bridge_camp():
    for (x,y,rz) in [(-1.9,0.65,0.5),(1.95,0.8,-0.45)]:  # lean-tos
        box("lean_roof",(x,y,1.05),(2.5,2.1,0.09),CANVAS if x<0 else CANVAS_G,rot=(0.62,0,rz))
        box("lean_back",(x,y+0.85,0.55),(2.4,0.12,1.1),DWOOD,rot=(0,0,rz),detail=1)
        for sx in (-1,1):
            box("lean_post",(x+sx*1.1*math.cos(rz),y-sx*1.1*math.sin(rz)-0.75,0.72),
                (0.09,0.09,1.45),DWOOD,detail=1)
        sph("bedroll2",(x,y+0.35,0.18),(0.62,0.26,0.2),RED if x<0 else NAVY,detail=1)
    cyl("fire_ring",(0,-0.55,0.14),0.62,0.72,0.28,STONE_M,11)
    sph("camp_coals",(0,-0.55,0.32),(0.42,0.42,0.18),SCORCH,detail=1)
    cyl("camp_flame",(0,-0.55,0.72),0.26,0.03,0.65,AMBER,7,emissive=True,cap=False)
    for i in range(4):
        a=i*math.pi/2+0.4
        cyl("camp_log",(math.cos(a)*0.3,-0.55+math.sin(a)*0.3,0.34),0.08,0.08,0.8,DWOOD,6,
            rot=(math.pi/2,0,-a),detail=1)
    for i,(x,y) in enumerate([(-1.25,-1.25),(1.3,-1.2),(0.15,-1.85)]):
        cyl("sitting_log",(x,y,0.22),0.2,0.2,1.35,WOOD,8,rot=(0,math.pi/2,rng.uniform(-0.3,0.3)),detail=1)
    crate(-3.15,-0.85,0.26,0.52,0.3); barrel(3.2,-0.7)
    # bridge footing stones behind camp
    box("footing",(0,2.05,0.55),(4.6,1.1,1.1),STONE_M)
    box("footing_cap",(0,2.05,1.22),(4.9,1.3,0.26),STONE_L,detail=1)
    rubble(-2.7,1.7,4,0.45,STONE_M); rubble(2.8,1.75,3,0.4,STONE_M)
    lantern(0.95,-1.75,1.55,post=True)
def exodus_bridge():
    box("river",(0,0,0.07),(9.6,4.6,0.14),WATER)
    for sx in (-1,1):  # banks
        box("bank",(sx*4.35,0,0.35),(1.9,4.6,0.7),MOSS)
        box("bank_stone",(sx*3.55,0,0.42),(0.5,4.6,0.85),STONE_M,detail=1)
    for sx in (-1.9,1.9):  # piers
        box("pier",(sx,0,0.85),(0.95,3.1,1.7),STONE_M)
        frustum("pier_cutwater",(sx,0,0.0),0.95,0.95,4.3,3.1,0.9,STONE_D)
    # arched deck: 7 segments rising to centre
    for i in range(7):
        t=-3.6+i*1.2; z=1.78+0.85*(1-(t/4.2)**2)
        slope=math.atan2(-2*0.85*t/17.64,1)
        box("deck_seg",(t,0,z),(1.28,3.3,0.34),STONE_L,rot=(0,slope,0))
        for sy in (-1,1):
            box("parapet",(t,sy*1.52,z+0.5),(1.28,0.3,0.72),STONE_M,rot=(0,slope,0),detail=1)
            box("parapet_cap",(t,sy*1.52,z+0.92),(1.32,0.42,0.14),STONE_L,rot=(0,slope,0),detail=1)
    for sx in (-1,1):  # end posts with lanterns + route marker
        for sy in (-1,1):
            box("bridge_post",(sx*4.15,sy*1.52,1.75),(0.42,0.42,1.5),STONE_L,detail=1)
            sph("bridge_ball",(sx*4.15,sy*1.52,2.62),(0.2,)*3,GOLD,detail=1)
        lantern(sx*4.15,-1.52,2.15)
    box("bridge_marker",(4.55,-2.15,0.65),(0.5,0.18,1.3),MARBLE,detail=1)
    box("marker_band2",(4.55,-2.26,1.05),(0.52,0.04,0.12),GOLD,detail=1)
    for i in range(6):
        cyl("reed",(rng.uniform(-4.4,4.4),rng.choice([-2.0,2.0]),0.45),0.09,0.015,0.7,
            MOSS,6,cap=False,detail=1)
def hollow_choir_arena():
    cyl("arena_floor",(0,0,0.16),6.4,6.7,0.32,STONE_M,24)
    cyl("arena_inner",(0,0,0.36),5.2,5.2,0.1,STONE_L,24)
    torus("arena_ring_gold",(0,0,0.43),4.35,0.09,GOLD,maj_seg=28,detail=1)
    torus("arena_ring_navy",(0,0,0.43),3.35,0.11,NAVY,maj_seg=26,detail=1)
    cyl("arena_centre",(0,0,0.44),1.55,1.55,0.08,MARBLE,20,detail=1)
    for i in range(8):  # purple corruption cracks from centre (arena, not plaza)
        a=i*math.pi/4+0.3
        box("arena_crack",(math.cos(a)*2.15,math.sin(a)*2.15,0.47),(1.25,0.14,0.05),CORR,
            emissive=True,rot=(0,0,-a),detail=1)
        cyl("arena_spike",(math.cos(a)*1.35,math.sin(a)*1.35,0.72),0.13,0.015,0.55,CORR,6,
            emissive=True,rot=(rng.uniform(-0.2,0.2),rng.uniform(-0.2,0.2),0),detail=1)
    # choir stalls: two arc tiers of high-back benches with canopies (back half)
    for tier,(r,z0,n) in enumerate([(5.55,0.32,9),(6.15,1.05,9)]):
        for i in range(n):
            a=math.radians(18+i*18)  # arc across +Y back
            x,y=math.cos(a)*r,math.sin(a)*r
            rz=-a+math.pi/2
            box("stall_seat",(x,y,z0+0.42),(1.05,0.5,0.1),DWOOD,rot=(0,0,rz),detail=1)
            box("stall_back",(x+math.cos(a)*0.32,y+math.sin(a)*0.32,z0+1.05),
                (1.05,0.12,1.45),WOOD,rot=(0,0,rz))
            box("stall_canopy",(x+math.cos(a)*0.18,y+math.sin(a)*0.18,z0+1.92),
                (1.15,0.75,0.09),TERRA,rot=(0.28,0,rz),detail=1)
            box("stall_lectern",(x-math.cos(a)*0.42,y-math.sin(a)*0.42,z0+0.75),
                (0.6,0.3,0.08),WOOD,rot=(-0.5,0,rz),detail=1)
            if tier==0 and i%3==1:
                box("stall_book",(x-math.cos(a)*0.45,y-math.sin(a)*0.45,z0+0.86),
                    (0.42,0.3,0.06),PARCH,rot=(-0.5,0,rz),detail=1)
    for i in range(9):  # raised step under tier-2 stalls (arc segments only)
        a=math.radians(18+i*18)
        box("stall_step",(math.cos(a)*6.15,math.sin(a)*6.15,0.68),(1.35,1.15,0.72),
            STONE_D,rot=(0,0,-a+math.pi/2),detail=1)
    # bell set: timber frame + 3 bells (Ch2 bell language), front-left
    bx,by=-4.6,-3.4
    for sx in (-1,1):
        box("bell_frame_post",(bx+sx*1.35,by,1.9),(0.24,0.24,3.8),DWOOD)
        box("bell_frame_brace",(bx+sx*1.75,by,0.8),(0.14,0.14,1.9),WOOD,rot=(0,sx*0.6,0),detail=1)
    box("bell_frame_beam",(bx,by,3.85),(3.4,0.26,0.3),DWOOD)
    roof(bx,by,4.02,3.7,1.3,0.65,SLATE,rotz=math.pi/2)
    bell(bx-1.05,by,3.05,0.8,special="BELL_L")
    bell(bx,by,2.9,1.1,special="BELL_C")
    bell(bx+1.05,by,3.05,0.8,special="BELL_R")
    for i in range(6):  # perimeter pillars with lanterns (front arc)
        a=math.radians(198+i*28.8)
        x,y=math.cos(a)*6.15,math.sin(a)*6.15
        column(x,y,2.5,0.2,STONE_L,z0=0.32)
        lantern(x*0.92,y*0.92,2.5)
    banner(4.9,-3.9,2.5,0.9,1.7)  # the one banner in the arena set
    box("banner_stand",(4.9,-3.82,1.05),(0.12,0.12,2.1),DWOOD,detail=1)
    rubble(3.8,4.6,4,0.5,STONE_D,z=0.3); rubble(-4.2,4.3,3,0.45,STONE_D,z=0.3)

# (id, chapter, builder, cap, lod1?, col_boxes, note)
MODELS=[
 ("ch3_sanctuary_pool_corrupted","ch3",pool_corrupted,2500,True,[(0,0,0.55,4.6,4.6,1.1)],"state pair 1/2; Severance pool, not Briarford plaza"),
 ("ch3_sanctuary_pool_cleansed","ch3",pool_cleansed,2500,True,[(0,0,0.55,4.6,4.6,1.1)],"state pair 2/2; CRYSTAL special, white crystal sanctuary only"),
 ("ch3_veywatch_scout_tents","ch3",scout_tents,900,False,[(-1.7,0.3,0.8,2.4,2.8,1.6),(1.8,0.55,0.8,2.4,2.8,1.6)],"1 navy banner+red cross"),
 ("ch3_veywatch_register_desk","ch3",register_desk,900,False,[(0,0,0.55,2.1,1.1,1.1)],"ledger prop"),
 ("ch3_veywatch_cordon","ch3",cordon,900,False,[(0,0.1,0.55,5.2,0.7,1.1)],"posts+rope; church gate reuses language Ch9"),
 ("ch3_veywatch_signal_brazier","ch3",signal_brazier,900,False,[(0,0,0.8,1.5,1.5,1.6)],""),
 ("ch3_briarford_edge_field","ch3",edge_field,1500,False,[(0,0.2,0.55,6.2,3.4,1.1)],"climax edge set, no corruption"),
 ("ch3_briarford_bell_post","ch3",bell_post,1500,False,[(0,0,1.5,2.2,1.0,3.0),(1.85,-0.55,0.6,1.3,0.7,1.2)],"BELL special; bell+fire brands"),
 ("ch3_scorched_ground_set","ch3",scorched_set,900,False,[(0,0,0.25,5.6,2.6,0.5)],"decal geometry, edge only never plaza"),
 ("ch3_nia_grave_fresh","ch3",lambda: grave_set(False),900,True,[(0,0.7,0.6,1.6,2.6,1.2),(1.75,-0.55,0.45,1.6,0.8,0.9)],"grave state 1/2, persists to Ch9"),
 ("ch3_poi_broken_plough","ch3",poi_plough,600,False,[(0,0,0.45,3.0,1.3,0.9)],"POI fill new prop 1/3"),
 ("ch3_poi_beehives","ch3",poi_beehives,900,False,[(0,0,0.75,3.6,1.6,1.5)],"POI fill new prop 2/3"),
 ("ch3_poi_boundary_cairn","ch3",poi_cairn,900,False,[(0,0,0.95,1.5,1.5,1.9)],"POI fill new prop 3/3"),
 ("ch9_nia_grave_revisited","ch9",lambda: grave_set(True),900,True,[(0,0.7,0.6,1.6,2.6,1.2),(1.75,-0.55,0.45,1.6,0.8,0.9)],"grave state 2/2"),
 ("ch9_briarford_return_dressing","ch9",village_return,1500,False,[(0,0.4,0.6,7.0,1.2,1.2)],"village change props, West kit reuse"),
 ("ch9_pantheon_church","ch9",pantheon_church,8000,True,[(0,0.7,3.0,7.4,9.6,6.0),(0,-4.15,4.0,3.3,2.4,8.0)],"landmark; 8 empty niches, 1 banner, BELL special"),
 ("ch9_chapter_house","ch9",chapter_house,4000,True,[(0,0.25,2.1,6.2,4.6,4.2)],""),
 ("ch9_records_annex_closed","ch9",lambda: records_annex(False),4000,True,[(0,0.3,2.0,5.0,4.0,4.0)],"records state 1/2"),
 ("ch9_records_annex_opened","ch9",lambda: records_annex(True),4000,True,[(0,0.3,2.0,5.0,4.0,4.0)],"records state 2/2; DOOR_L/R specials"),
 ("ch9_pilgrim_hostel_a","ch9",lambda: hostel(0),4000,True,[(0,0.15,2.3,5.6,4.1,4.6)],"K-CORE re-skin A"),
 ("ch9_pilgrim_hostel_b","ch9",lambda: hostel(1),4000,True,[(0,0.15,2.3,5.6,4.1,4.6)],"K-CORE re-skin B"),
 ("ch9_church_cordon_gate","ch9",church_gate,2500,True,[(-2.15,0,1.7,1.2,1.2,3.4),(2.15,0,1.7,1.2,1.2,3.4),(-4.05,0,0.9,3.0,0.7,1.8),(4.05,0,0.9,3.0,0.7,1.8)],"reuse Veywatch cordon language; 1 banner"),
 ("ch9_register_office_dressing","ch9",register_office,2500,False,[(0,-0.75,0.62,3.6,0.9,1.25),(0,0.85,1.35,4.4,0.6,2.7)],"interior dressing set"),
 ("ch9_exodus_waystation","ch9",waystation,3000,True,[(0,0.2,1.9,7.4,4.0,3.8)],"distinct from ch2 toll waystation"),
 ("ch9_shrine_kitchen","ch9",shrine_kitchen,2500,True,[(0,0,1.4,5.2,3.8,2.8)],"empty niche over hearth"),
 ("ch9_bridge_camp","ch9",bridge_camp,1500,False,[(-1.9,0.65,0.7,2.6,2.2,1.4),(1.95,0.8,0.7,2.6,2.2,1.4),(0,2.05,0.65,4.8,1.3,1.3)],""),
 ("ch9_exodus_bridge","ch9",exodus_bridge,5000,True,[(-2.4,0,2.15,3.6,3.0,0.4),(0,0,2.62,2.6,3.0,0.4),(2.4,0,2.15,3.6,3.0,0.4),(-1.9,0,0.85,1.0,3.2,1.7),(1.9,0,0.85,1.0,3.2,1.7)],"walkable deck COL stepped"),
 ("ch9_hollow_choir_arena","ch9",hollow_choir_arena,12000,True,[(0,0,0.25,13.0,13.0,0.5),(-4.6,-3.4,1.9,3.4,0.8,3.8)],"arena architecture only, boss excluded; BELL_L/C/R"),
 ("ch9_ground_church_plaza_tile","ch9",ground_tile("tex_ch9_ground_church_plaza_256.png"),300,True,[(0,0,0.09,4,4,0.18)],"ground set 1/3"),
 ("ch9_ground_pilgrim_road_tile","ch9",ground_tile("tex_ch9_ground_pilgrim_road_256.png"),300,True,[(0,0,0.09,4,4,0.18)],"ground set 2/3"),
 ("ch9_ground_graveyard_tile","ch9",ground_tile("tex_ch9_ground_graveyard_256.png"),300,True,[(0,0,0.09,4,4,0.18)],"ground set 3/3"),
]

def tri_count(objs):
    dg=bpy.context.evaluated_depsgraph_get(); total=0
    for o in objs:
        me=o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); total+=len(me.loop_triangles)
    return total
def join_objs(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    bpy.ops.object.join()
    o=bpy.context.object; o.name=name; return o
def export_sel(objs,path):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',export_apply=True,
                              export_yup=True,use_selection=True)
def main():
    global MAT,EMAT,CMAT,PARTS
    report=[]; manifest=[]
    for name,chapter,fn,cap,want_lod1,cols,note in MODELS:
        rng.seed(39+len(name)); clear(); PARTS=[]
        MAT,EMAT,CMAT=make_materials(); fn()
        tris0=tri_count([p[0] for p in PARTS])
        lod1=None; tris1=0
        if want_lod1:
            per=[tri_count([p[0]]) for p in PARTS]
            chosen=[i for i,p in enumerate(PARTS) if p[1]==0]
            acc=sum(per[i] for i in chosen)
            detail_idx=sorted((i for i,p in enumerate(PARTS) if p[1]==1),
                               key=lambda i:-max(PARTS[i][0].dimensions))
            for i in detail_idx:
                if acc>=0.5*tris0: break
                chosen.append(i); acc+=per[i]
            copies=[]
            for i in chosen:
                c=PARTS[i][0].copy(); c.data=PARTS[i][0].data.copy()
                bpy.context.collection.objects.link(c); copies.append(c)
            tris1=tri_count(copies); lod1=join_objs(copies,name+"_LOD1")
        specials={}; main_parts=[]
        for obj,detail,special in PARTS:
            if special: specials.setdefault(special,[]).append(obj)
            else: main_parts.append(obj)
        visual=join_objs(main_parts,name)
        special_objs=[join_objs(v,f"{name}_{k}") for k,v in sorted(specials.items())]
        col_objs=[]
        for i,(cx,cy,cz,dx,dy,dz) in enumerate(cols):
            bpy.ops.mesh.primitive_cube_add(location=(cx,cy,cz))
            c=bpy.context.object; c.name=f"COL_{name}" if i==0 else f"COL_{name}_{i}"
            c.dimensions=(dx,dy,dz)
            bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
            c.data.materials.append(CMAT); c["collision_proxy"]=True; col_objs.append(c)
        bb=[]
        for o in [visual]+special_objs: bb+=[o.matrix_world@v.co for v in o.data.vertices]
        dims=[round(max(v[i] for v in bb)-min(v[i] for v in bb),2) for i in range(3)]
        zmin=round(min(v.z for v in bb),3)
        d=os.path.join(OUT,chapter); os.makedirs(d,exist_ok=True)
        glb0=os.path.join(d,name+".glb"); export_sel([visual]+special_objs+col_objs,glb0)
        manifest.append({"id":name,"path":f"{chapter}/{name}.glb","tris":tris0,
                         "status":"candidate","chapter":chapter,"cap":cap,"dims_m":dims,"note":note})
        glb1=None
        if lod1:
            glb1=os.path.join(d,name+"_LOD1.glb"); export_sel([lod1]+col_objs,glb1)
            manifest.append({"id":name+"_LOD1","path":f"{chapter}/{name}_LOD1.glb","tris":tris1,
                             "status":"candidate","chapter":chapter,"cap":cap,"dims_m":dims,
                             "note":"LOD1 of "+name})
        row={"name":name,"chapter":chapter,"tris_lod0":tris0,"tris_lod1":tris1,
             "lod1_ratio":round(tris1/max(tris0,1),2) if lod1 else None,"cap":cap,
             "over_cap":tris0>cap,"dims_m":dims,"z_min":zmin,
             "specials":sorted(specials.keys()),"col_boxes":len(col_objs),"note":note,
             "glb_bytes":os.path.getsize(glb0)}
        report.append(row); print("MODEL",json.dumps(row))
    with open(os.path.join(OUT,"build_report.json"),"w") as f: json.dump(report,f,indent=2)
    with open(os.path.join(OUT,"manifest.json"),"w") as f: json.dump(manifest,f,indent=2)
    print("TOTAL",len(report),"manifest",len(manifest),
          "over_cap",[r["name"] for r in report if r["over_cap"]],
          "arena",[r["tris_lod0"] for r in report if "arena" in r["name"]])
main()
