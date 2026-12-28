#!/usr/bin/env python3
"""Eclipsia Center Ch11-12 architecture. Blender headless. 30 groups + 6 ground.
No characters/enemies/bosses/gods/entity/body/statues. Finale = abstract rib/vault.
Reuse ~60%: Ch2 marble/ruin/sanctuary kit language (column/arch/wall/steps/rubble)
re-skinned ash-white+gold+purple; new = rift gate, craters, dead forest, vault, states.
Origin ground centre, metres, Z-up. LOD1 buildings/landmarks, COL_ proxies."""
import bpy, json, math, os, random
OUT=os.path.dirname(os.path.abspath(__file__))
ATLAS=os.path.join(OUT,"textures","center_atlas_512.png")
MARBLE,AGED,DARK,GOLD,SLATE,PATINA,WOOD,DWOOD=range(8)
STONE,ASHD,CREAM,SAGE,IRON,AMBER,MOSS,LEAF=range(8,16)
LEAFD,HERB,WATER,CLAY,STRAW,BRONZE,CORR,RIFT=range(16,24)
DANGER,WFLOW,PLASTER,BARK,DIRT,GRAVEL,CRYSTAL,RUST=range(24,32)
rng=random.Random(1112); MAT=EMAT=CMAT=None; PARTS=[]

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
    return mat("center_atlas"),mat("center_atlas_emissive",True),col
def finish(obj,cell,emissive=False,detail=0,special=None,mat_override=None):
    if mat_override is None:
        cx,cy=cell%8,cell//8
        u0,u1=(cx*64+2)/512,(cx*64+62)/512; v1,v0=1-(cy*64+2)/256,1-(cy*64+62)/256
        uv=obj.data.uv_layers.active
        if uv:
            for poly in obj.data.polygons:
                us=[uv.data[li].uv.x for li in poly.loop_indices]; vs=[uv.data[li].uv.y for li in poly.loop_indices]
                minu,maxu,minv,maxv=min(us),max(us),min(vs),max(vs)
                for li in poly.loop_indices:
                    p=uv.data[li].uv
                    p.x=u0+((p.x-minu)/max(maxu-minu,1e-6))*(u1-u0)
                    p.y=v0+((p.y-minv)/max(maxv-minv,1e-6))*(v1-v0)
        obj.data.materials.append(EMAT if emissive else MAT)
    else: obj.data.materials.append(mat_override)
    PARTS.append((obj,detail,special)); return obj
def box(name,loc,dims,cell,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return finish(o,cell,**kw)
def cyl(name,loc,r1,r2,depth,cell,verts=10,rot=(0,0,0),cap=True,**kw):
    bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r1,radius2=r2,depth=depth,location=loc,rotation=rot,end_fill_type='NGON' if cap else 'NOTHING')
    o=bpy.context.object; o.name=name; return finish(o,cell,**kw)
def sph(name,loc,scale,cell,seg=7,rings=5,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return finish(o,cell,**kw)
def ico(name,loc,scale,cell,rot=(0,0,0),**kw):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=0,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return finish(o,cell,**kw)
def torus(name,loc,major,minor,cell,rot=(0,0,0),maj_seg=16,**kw):
    bpy.ops.mesh.primitive_torus_add(major_segments=maj_seg,minor_segments=5,major_radius=major,minor_radius=minor,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; return finish(o,cell,**kw)
def _mesh(name,loc,verts,faces,cell,rotz=0.0,**kw):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler.z=rotz
    uv=me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for i,li in enumerate(poly.loop_indices): uv.data[li].uv=((i%2),(i//2)%2)
    return finish(o,cell,**kw)
def prism(name,loc,w,d,h,cell,rotz=0.0,**kw):
    x,y=w/2,d/2
    v=[(-x,-y,0),(x,-y,0),(0,-y,h),(-x,y,0),(x,y,0),(0,y,h)]
    f=[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4),(0,1,4,3)]
    return _mesh(name,loc,v,f,cell,rotz,**kw)
def frustum(name,loc,w1,w2,d1,d2,h,cell,**kw):
    a,b,c,e=w1/2,w2/2,d1/2,d2/2
    v=[(-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(-b,-e,h),(b,-e,h),(b,e,h),(-b,e,h)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    return _mesh(name,loc,v,f,cell,0.0,**kw)

# ---- shared kit (Ch2 language, Center skin) ----
def column(x,y,h,r=0.22,cell=MARBLE,broken=False,z0=0.0):
    box("col_base",(x,y,z0+0.14),(r*3.2,r*3.2,0.28),AGED)
    cyl("col_shaft",(x,y,z0+0.28+h/2),r,r*0.85,h,cell,10)
    cyl("col_neck",(x,y,z0+0.28+h+0.07),r*1.25,r*1.25,0.14,GOLD,10,detail=1)
    if broken: ico("col_break",(x,y,z0+0.28+h+0.1),(r*1.1,r*1.1,r*0.7),AGED,detail=1)
    else: box("col_cap",(x,y,z0+0.28+h+0.3),(r*3.4,r*3.4,0.32),AGED)
def steps(x,y,w,n,rise=0.2,run=0.4,cell=AGED,diry=-1,z0=0.0):
    for i in range(n): box("step",(x,y+diry*i*run,z0+rise*(n-i)/2),(w,run+0.06,rise*(n-i)),cell)
def rubble(cx,cy,n,spread,cell=AGED,z=0.0):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.7,spread*0.7); s=rng.uniform(0.15,0.45)
        ico("rubble",(x,y,z+s*0.45),(s,s*rng.uniform(0.6,1),s*0.65),cell,
            rot=(rng.uniform(0,3),rng.uniform(0,3),rng.uniform(0,3)),detail=1 if s<0.25 else 0)
def arch(x,y,z,w,h,cell=MARBLE,thick=0.5,depth=0.7):
    for sx in (-1,1):
        box("arch_pier",(x+sx*(w/2+thick/2),y,z+h/2),(thick,depth,h),cell)
        box("arch_base",(x+sx*(w/2+thick/2),y,z+0.18),(thick+0.24,depth+0.2,0.36),AGED,detail=1)
        box("arch_impost",(x+sx*(w/2+thick/2),y,z+h+0.1),(thick+0.2,depth+0.14,0.2),GOLD,detail=1)
    R=w/2+thick/2; seg=14; verts=[]; faces=[]
    for i in range(seg+1):
        a=math.pi*i/seg; ca,sa=math.cos(a),math.sin(a)*0.85
        for yy in (-depth/2,depth/2):
            verts.append(((R-thick/2)*ca,yy,(R-thick/2)*sa)); verts.append(((R+thick/2)*ca,yy,(R+thick/2)*sa))
    for i in range(seg):
        b=i*4; faces+=[(b,b+4,b+5,b+1),(b+2,b+3,b+7,b+6),(b,b+2,b+6,b+4),(b+1,b+5,b+7,b+3)]
    faces+=[(0,1,3,2),(seg*4,seg*4+2,seg*4+3,seg*4+1)]
    _mesh("arch_arc",(x,y,z+h),verts,faces,cell)
    box("arch_keystone",(x,y,z+h+R*0.85+0.1),(0.36,depth+0.14,0.66),GOLD)
def wall_run(x,y,length,h,cell=MARBLE,thick=0.45,rotz=0.0,windows=0,broken=False,z0=0.0):
    box("wall",(x,y,z0+h/2),(length,thick,h),cell,rot=(0,0,rotz))
    box("wall_cornice",(x,y,z0+h+0.09),(length+0.15,thick+0.18,0.18),AGED,rot=(0,0,rotz),detail=1)
    box("wall_plinth",(x,y,z0+0.22),(length+0.1,thick+0.14,0.44),DARK,rot=(0,0,rotz),detail=1)
    ca,sa=math.cos(rotz),math.sin(rotz)
    for i in range(windows):
        t=-length/2+length*(i+1)/(windows+1); wx,wy=x+t*ca,y+t*sa
        box("window_dark",(wx,wy,z0+h*0.58),(0.62,thick+0.06,1.1),DARK,rot=(0,0,rotz),detail=1)
        box("window_sill",(wx,wy,z0+h*0.58-0.64),(0.82,thick+0.16,0.12),AGED,rot=(0,0,rotz),detail=1)
        cyl("window_arch",(wx,wy,z0+h*0.58+0.55),0.31,0.31,thick+0.06,DARK,8,rot=(math.pi/2,0,rotz),detail=1)
    if broken:
        for i in range(6):
            t=-length/2+length*(i+0.5)/6
            ico("wall_break",(x+t*ca,y+t*sa,z0+h+0.14),(0.45,thick*0.55,rng.uniform(0.16,0.42)),cell,detail=1)
def roof(x,y,z,w,d,h,cell=SLATE,rotz=0.0):
    prism("roof",(x,y,z),w,d,h,cell,rotz=rotz)
    box("ridge",(x,y,z+h+0.05),(0.18,d+0.1,0.12),GOLD,rot=(0,0,rotz),detail=1)
def crate(x,y,z,s,rz=0.0):
    box("crate",(x,y,z),(s,s,s),WOOD,rot=(0,0,rz),detail=1)
    box("crate_band",(x,y,z+s/2-0.05),(s+0.04,s+0.04,0.09),DWOOD,rot=(0,0,rz),detail=1)
def barrel(x,y,z0=0.0):
    cyl("barrel",(x,y,z0+0.42),0.3,0.27,0.84,WOOD,9,detail=1)
    cyl("barrel_band",(x,y,z0+0.68),0.315,0.315,0.05,IRON,9,detail=1)
def lantern(x,y,z):
    box("lantern",(x,y,z),(0.2,0.2,0.28),AMBER,emissive=True,detail=1)
    cyl("lantern_cap",(x,y,z+0.2),0.19,0.04,0.12,IRON,4,detail=1)
def lamp_post(x,y,h=2.6,bent=0.0):
    cyl("lamp_pole",(x,y,h/2),0.07,0.05,h,IRON,7,rot=(bent,0,0))
    cyl("lamp_base",(x,y,0.22),0.26,0.18,0.44,DARK,8,detail=1)
    lantern(x,y-bent*h*0.85,h+0.12)
def flowers(cx,cy,n=8,spread=0.6,z=0.0):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.6,spread*0.6)
        sph("flower",(x,y,z+0.17),(0.11,0.11,0.1),WFLOW if i%2 else GOLD,seg=5,rings=3,detail=1)
        cyl("stem",(x,y,z+0.07),0.035,0.015,0.16,MOSS,5,cap=False,detail=1)
def shoots(cx,cy,n=8,spread=0.7,z=0.0):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.6,spread*0.6)
        cyl("shoot",(x,y,z+0.16),0.09,0.01,0.34,HERB if i%2 else MOSS,5,detail=1)
def rift_shard(x,y,z,h=1.2,r=0.22,tilt=0.25,bright=True):
    cyl("rift_shard",(x,y,z+h/2),r,0.02,h,RIFT if bright else CORR,6,rot=(tilt,rng.uniform(-0.2,0.2),rng.uniform(0,3)),emissive=True)
    cyl("rift_shard_base",(x,y,z+0.1),r*1.5,r*1.1,0.2,CORR,7,emissive=True,detail=1)
def shard_cluster(cx,cy,n=5,scale=1.0,z=0.0):
    cyl("corr_pool",(cx,cy,z+0.05),0.95*scale,1.1*scale,0.1,CORR,12,emissive=True,detail=1)
    for i in range(n):
        a=i*2.4+0.5; d=0.45*scale if i else 0.0
        rift_shard(cx+math.cos(a)*d,cy+math.sin(a)*d,z,(1.7 if i==0 else rng.uniform(0.7,1.25))*scale,0.24*scale,rng.uniform(0.1,0.45))
    rubble(cx+0.9*scale,cy-0.6*scale,4,0.4*scale,ASHD,z)
def crater(cx,cy,R,depth=0.55,corr=True):
    # terraced bowl (readable iso, no backface bowl), rim chunks, ash heart
    cyl("crater_rim_disc",(cx,cy,0.16),R,R*0.94,0.32,ASHD,20)
    cyl("crater_mid",(cx,cy,0.3),R*0.74,R*0.68,0.3,DARK,18)
    cyl("crater_floor",(cx,cy,0.4),R*0.46,R*0.42,0.26,GRAVEL,16)
    cyl("crater_heart",(cx,cy,0.52),R*0.27,R*0.31,0.12,CORR if corr else GRAVEL,12,emissive=corr,detail=1)
    n=max(10,int(R*4))
    for i in range(n):
        a=i*2*math.pi/n+rng.uniform(-0.08,0.08); s=rng.uniform(0.4,0.85)*(R/3+0.5)
        ico("crater_rim_chunk",(cx+math.cos(a)*R*0.97,cy+math.sin(a)*R*0.97,0.3+s*0.3),(s,s*0.8,s*0.62),
            AGED if i%3 else ASHD,rot=(rng.uniform(0,2),rng.uniform(0,2),a),detail=1 if i%2 else 0)
    for i in range(5):  # tilted rim slabs break the plate silhouette
        a=i*2*math.pi/5+0.7
        box("crater_rim_slab",(cx+math.cos(a)*R*0.88,cy+math.sin(a)*R*0.88,0.55),(R*0.34,R*0.22,0.16),
            MARBLE if i%2 else AGED,rot=(rng.uniform(-0.35,0.35),rng.uniform(-0.25,0.25),a),detail=1)
    for i in range(6):  # radial cracks
        a=i*math.pi/3+0.4
        box("crater_crack",(cx+math.cos(a)*R*0.62,cy+math.sin(a)*R*0.62,0.47),(R*0.42,0.13,0.05),
            CORR if corr and i%2 else DARK,rot=(0,0,a),emissive=bool(corr and i%2),detail=1)
def dead_tree(x,y,h=3.6,lean=0.08):
    cyl("dead_trunk",(x,y,h/2),0.4,0.16,h,BARK,8,rot=(lean,lean*0.6,0))
    for i in range(7):
        a=i*2*math.pi/7+rng.uniform(-0.3,0.3); bh=h*rng.uniform(0.55,0.92); bl=rng.uniform(0.9,1.6)
        cyl("dead_branch",(x+math.cos(a)*bl*0.42,y+math.sin(a)*bl*0.42,bh+bl*0.28),0.13,0.03,bl,BARK,6,
            rot=(math.sin(a)*0.95,-math.cos(a)*0.95,0),detail=1)
        cyl("dead_twig",(x+math.cos(a)*bl*0.85,y+math.sin(a)*bl*0.85,bh+bl*0.62),0.04,0.008,bl*0.55,BARK,5,
            rot=(math.sin(a)*0.6,-math.cos(a)*0.6,0),detail=1)
    for i in range(4):
        a=i*math.pi/2+0.5
        cyl("dead_root",(x+math.cos(a)*0.42,y+math.sin(a)*0.42,0.14),0.13,0.03,0.85,BARK,6,
            rot=(math.sin(a)*1.25,-math.cos(a)*1.25,0),detail=1)
def table_set(x,y,length=2.6,cloth=CREAM):
    box("table_top",(x,y,0.78),(length,0.95,0.1),WOOD)
    box("table_cloth",(x,y,0.86),(length*0.92,0.8,0.05),cloth,detail=1)
    for sx in (-1,1):
        box("table_leg",(x+sx*(length/2-0.18),y,0.38),(0.12,0.8,0.76),DWOOD,detail=1)
        box("bench",(x,y+sx*0.85,0.46),(length*0.9,0.34,0.09),WOOD)
        for bx in (-1,1): box("bench_leg",(x+bx*(length/2-0.35),y+sx*0.85,0.22),(0.1,0.3,0.44),DWOOD,detail=1)
    for i in range(4):
        bx=x-length/2+length*(i+0.5)/4
        cyl("bowl",(bx,y+rng.choice([-0.24,0.24]),0.95),0.09,0.15,0.1,CLAY if i%2 else BRONZE,8,detail=1)
def pot_set(x,y,big=1.0):
    for i in range(7):
        a=i*2*math.pi/7; ico("fire_stone",(x+math.cos(a)*0.52*big,y+math.sin(a)*0.52*big,0.13),(0.17,0.15,0.13),ASHD,detail=1)
    sph("coals",(x,y,0.2),(0.32*big,0.32*big,0.16),AMBER,emissive=True,detail=1)
    cyl("big_pot",(x,y,0.66*big),0.42*big,0.3*big,0.52*big,IRON,11)
    torus("pot_rim",(x,y,0.94*big),0.38*big,0.05,BRONZE,maj_seg=14,detail=1)
    for sx in (-1,1): box("tripod",(x+sx*0.42*big,y,0.62*big),(0.06,0.06,1.3*big),IRON,rot=(0,sx*0.38,0),detail=1)


def facade_detail(cx,yf,w,h,win_xs=(),z0=0.0):
    # gold/aged trim bands, corner buttresses, eave brackets, mullions, ash drifts (detail=LOD1-culled)
    for z in (z0+h*0.42,z0+h*0.78):
        box("trim_band",(cx,yf-0.04,z),(w+0.12,0.08,0.16),GOLD,detail=1)
    for sx in (-1,1):
        frustum("buttress",(cx+sx*(w/2+0.12),yf+0.18,z0),0.55,0.38,0.7,0.5,h*0.72,AGED,detail=1)
        sph("ash_drift",(cx+sx*(w/2-0.4),yf-0.55,z0+0.12),(0.85,0.5,0.22),GRAVEL,seg=6,rings=4,detail=1)
    n=max(5,int(w/0.62))
    for i in range(n):
        box("eave_bracket",(cx-w/2+ w*(i+0.5)/n,yf-0.12,z0+h-0.22),(0.14,0.3,0.34),AGED,detail=1)
    for wx in win_xs:
        box("mullion_v",(wx,yf-0.07,z0+h*0.58),(0.06,0.05,1.15),DWOOD,detail=1)
        box("mullion_h",(wx,yf-0.07,z0+h*0.58),(0.72,0.05,0.06),DWOOD,detail=1)
        box("win_frame_top",(wx,yf-0.06,z0+h*0.58+0.68),(0.88,0.07,0.12),GOLD,detail=1)
    for i in range(3):
        box("facade_crack",(cx-w/3+i*w/3,yf-0.05,z0+h*0.3),(0.07,0.04,h*0.42),DARK,rot=(0,0.12*(i-1),0),detail=1)
def roof_tile_rows(cx,cy,z,w,d,h,cell=AGED):
    for i in range(4):
        t=(i+0.5)/4
        for sy in (-1,1):
            box("roof_tile_row",(cx,cy+sy*(d/2)*(1-t)*0.92,z+h*t),(w*0.96,0.34,0.07),cell,rot=(sy*math.atan2(h,d/2),0,0),detail=1)
def battlements(cx,cy,w,d,z,cell=MARBLE):
    n=max(3,int(w/0.62))
    for i in range(n):
        x=cx-w/2+w*(i+0.5)/n
        box("merlon_f",(x,cy-d/2+0.14,z),(0.42,0.28,0.52),cell,detail=1)
        box("merlon_b",(x,cy+d/2-0.14,z),(0.42,0.28,0.52),cell,detail=1)

# ================= THRENOS (9) =================
def shell_human():
    box("body",(0,0.35,1.75),(4.6,3.5,3.5),MARBLE); box("plinth",(0,0.35,0.3),(4.9,3.8,0.6),DARK,detail=1)
    box("cornice",(0,0.35,3.6),(4.95,3.85,0.24),AGED)
    roof(0,0.35,3.72,5.3,4.2,1.55,RUST,rotz=math.pi/2)
    box("chimney",(1.45,1.15,5.0),(0.52,0.52,1.15),STONE,detail=1)
    for sx in (-1,1): column(sx*1.95,-1.8,2.55,r=0.17)
    box("porch_roof",(0,-1.8,3.12),(4.5,1.2,0.18),AGED); steps(0,-2.25,2.3,3,rise=0.18,run=0.36)
    box("door",(0,-1.43,1.3),(1.05,0.12,2.4),DWOOD); cyl("door_arch",(0,-1.43,2.55),0.55,0.55,0.14,GOLD,10,rot=(math.pi/2,0,0),detail=1)
    for wx in (-1.6,1.6):
        box("window",(wx,-1.43,2.05),(0.75,0.1,1.2),AMBER,emissive=True,detail=1)
        box("awning",(wx,-1.72,2.82),(1.05,0.65,0.06),CREAM,rot=(0.5,0,0),detail=1)
        box("sill",(wx,-1.48,1.38),(0.92,0.16,0.12),AGED,detail=1)
    box("tarp_patch",(-1.85,-1.45,2.95),(1.2,0.06,0.9),SAGE,rot=(0.15,0,0.06),detail=1)
    crate(2.65,-1.75,0.28,0.56,0.2); barrel(-2.7,-1.65); lantern(0.8,-1.9,2.25)
    rubble(2.4,-2.5,5,0.55); shoots(-2.2,-2.3,6,0.5)
    facade_detail(0,-1.42,4.6,3.5,(-1.6,1.6)); roof_tile_rows(0,0.35,3.72,5.3,4.2,1.55,AGED)
def shell_elf():
    box("body",(0,0.3,2.6),(3.7,3.3,5.2),MARBLE); box("plinth",(0,0.3,0.32),(4.0,3.6,0.64),DARK,detail=1)
    box("cornice",(0,0.3,5.32),(4.05,3.65,0.26),GOLD,detail=1)
    roof(0,0.3,5.45,4.3,3.9,2.15,PATINA,rotz=math.pi/2)
    cyl("spire",(0,0.3,8.05),0.3,0.03,1.15,PATINA,8); sph("spire_orb",(0,0.3,8.72),(0.14,0.14,0.18),GOLD,detail=1)
    for sx in (-1,1):
        column(sx*1.45,-1.62,3.4,r=0.15)
        box("tall_window",(sx*0.85,-1.38,3.35),(0.58,0.1,2.15),DARK,detail=1)
        cyl("tall_window_arch",(sx*0.85,-1.38,4.45),0.29,0.29,0.1,AMBER,8,rot=(math.pi/2,0,0),emissive=True,detail=1)
        box("window_gold_frame",(sx*0.85,-1.36,2.2),(0.72,0.08,0.14),GOLD,detail=1)
    box("balcony",(0,-1.72,2.55),(2.5,0.75,0.14),AGED)
    for i in range(7): box("baluster",(-1.05+i*0.35,-2.05,2.95),(0.07,0.07,0.68),MARBLE,detail=1)
    box("balcony_rail",(0,-2.05,3.32),(2.5,0.09,0.09),GOLD,detail=1)
    arch(0,-1.45,0,1.0,1.75,MARBLE,thick=0.34,depth=0.4)
    box("door",(0,-1.4,1.02),(0.92,0.1,2.0),DWOOD)
    steps(0,-2.0,1.9,3,rise=0.18,run=0.36); lantern(-1.45,-1.85,3.6); lantern(1.45,-1.85,3.6)
    flowers(1.8,-2.1,6,0.4); rubble(-2.1,-1.9,4,0.45)
    facade_detail(0,-1.37,3.7,5.2,(-0.85,0.85)); roof_tile_rows(0,0.3,5.45,4.3,3.9,2.15,GOLD)
def shell_mixed():
    # beastfolk/dwarf/artificial households: low wide, terrace, round window, forge vent, patches
    box("body",(0,0.35,1.45),(5.5,3.6,2.9),PLASTER); box("plinth",(0,0.35,0.3),(5.8,3.9,0.6),STONE,detail=1)
    box("terrace",(0,0.35,3.02),(5.9,4.0,0.24),AGED)
    for sx in (-1,1):
        box("terrace_rail",(sx*2.85,0.35,3.55),(0.12,3.9,0.85),MARBLE,detail=1)
    box("terrace_rail_front",(0,-1.55,3.55),(5.8,0.12,0.85),MARBLE,detail=1)
    box("upper_room",(-1.35,0.95,3.95),(2.5,2.1,1.65),MARBLE); roof(-1.35,0.95,4.78,2.9,2.5,0.95,SLATE,rotz=math.pi/2)
    cyl("forge_vent",(1.85,1.15,3.95),0.42,0.3,1.65,BRONZE,10)
    torus("vent_rim",(1.85,1.15,4.82),0.34,0.07,IRON,maj_seg=12,detail=1)
    box("door",( -1.55,-1.48,1.15),(1.15,0.12,2.15),DWOOD)
    torus("round_window",(0.75,-1.5,1.95),0.52,0.11,GOLD,rot=(0,0,0),maj_seg=16,detail=1)
    cyl("round_window_glass",(0.75,-1.48,1.95),0.48,0.48,0.08,AMBER,14,rot=(math.pi/2,0,0),emissive=True,detail=1)
    box("square_window",(2.05,-1.48,1.75),(0.8,0.1,1.0),DARK,detail=1)
    for i,(x,z) in enumerate([(-2.35,2.2),(1.55,0.85),(2.45,2.45)]):
        box("metal_patch",(x,-1.5,z),(0.72,0.06,0.62),PATINA if i%2 else IRON,rot=(0,0,0.06*(i-1)),detail=1)
    steps(-1.55,-2.0,1.8,3,rise=0.18,run=0.36)
    for gx in (0.4,1.55,2.6):
        box("garden_box",(gx,-2.05,0.32),(0.95,0.62,0.64),WOOD,detail=1); shoots(gx,-2.05,5,0.32,z=0.64)
    crate(-2.85,-1.8,0.28,0.56,-0.15); barrel(3.05,-1.55); lantern(-0.65,-1.75,2.3)
    facade_detail(0,-1.47,5.5,2.9,(2.05,)); battlements(0,0.35,5.9,4.0,3.72,AGED)
def grand_plaza():
    box("plaza_platform",(0,0,0.28),(10.5,7.4,0.56),AGED)
    box("plaza_inlay",(0,-0.4,0.59),(8.6,5.2,0.06),MARBLE,detail=1)
    torus("plaza_gold_ring",(0,-0.5,0.64),2.15,0.09,GOLD,maj_seg=28,detail=1)
    torus("plaza_dark_ring",(0,-0.5,0.64),3.15,0.1,DARK,maj_seg=32,detail=1)
    steps(0,-4.15,6.5,3,rise=0.19,run=0.42)
    # broken obelisk centre (abstract monument, no figure)
    frustum("obelisk_base",(0,-0.5,0.56),1.7,1.35,1.7,1.35,0.75,MARBLE)
    frustum("obelisk",(0,-0.5,1.31),0.95,0.55,0.95,0.55,2.9,MARBLE)
    cyl("obelisk_tip",(0,-0.5,4.55),0.4,0.02,0.7,GOLD,4,rot=(0,0,math.pi/4))
    ico("obelisk_chunk",(1.55,-1.5,0.85),(0.5,0.42,0.38),AGED,detail=1)
    # names wall along back
    wall_run(0,3.35,10.5,3.1,MARBLE,thick=0.6,z0=0.56)
    for row in range(3):
        for col in range(9):
            x=-4.3+col*1.07; z=1.25+row*0.78
            if (row,col) in ((1,6),(2,2)):
                box("name_socket",(x,3.0,z),(0.8,0.1,0.6),DARK,detail=1)
            else:
                box("name_tablet",(x,2.99,z),(0.8,0.09,0.6),AGED if (row+col)%2 else CREAM,detail=1)
                box("name_line",(x,2.93,z+0.08),(0.55,0.02,0.07),DARK,detail=1)
                box("name_line2",(x,2.93,z-0.1),(0.42,0.02,0.07),DARK,detail=1)
    box("names_gold_band",(0,2.98,3.72),(10.5,0.07,0.18),GOLD,detail=1)
    for sx in (-1,1):
        lamp_post(sx*4.55,-3.1,2.9); column(sx*4.55,1.9,2.5,r=0.22,z0=0.56)
        cyl("offering_bowl",(sx*2.6,2.45,0.85),0.2,0.38,0.42,BRONZE,10,detail=1)
        flowers(sx*3.6,-2.9,7,0.55,z=0.56)
    rubble(-3.8,-1.8,6,0.7,z=0.56); shoots(3.9,0.6,7,0.6,z=0.56)
    for i in range(11):
        box("plaza_baluster",(-4.9+i*0.98,-3.55,0.95),(0.11,0.11,0.78),MARBLE,detail=1)
    box("plaza_rail_l",(-2.95,-3.55,1.38),(4.1,0.12,0.1),GOLD,detail=1)
    box("plaza_rail_r",(2.95,-3.55,1.38),(4.1,0.12,0.1),GOLD,detail=1)
def pantheon_row():
    box("platform",(0,0,0.24),(12.4,3.2,0.48),AGED); steps(0,-2.05,10.5,2,rise=0.17,run=0.4)
    wall_run(0,0.95,12.4,4.1,MARBLE,thick=0.65,z0=0.48)
    box("entablature",(0,0.75,4.85),(12.7,1.05,0.42),AGED)
    box("gold_frieze",(0,0.2,4.85),(12.7,0.07,0.22),GOLD,detail=1)
    prism("pediment",(0,0.8,5.06),7.5,1.15,1.0,MARBLE,rotz=math.pi/2)
    sph("pediment_orb",(0,0.8,6.28),(0.26,0.26,0.3),GOLD,detail=1)
    for i in range(8):
        x=-5.25+i*1.5
        box("niche_dark",(x,0.58,2.25),(1.02,0.2,2.55),DARK)
        box("niche_lintel",(x,0.48,3.62),(1.2,0.3,0.22),GOLD,detail=1)
        box("niche_sill",(x,0.42,0.92),(1.22,0.5,0.18),AGED,detail=1)
        box("niche_plinth",(x,0.55,1.35),(0.46,0.34,0.72),AGED,detail=1)
        k=i%8  # abstract symbols only, no figures
        if k==0: sph("sym_orb",(x,0.55,2.05),(0.24,0.24,0.28),GOLD,detail=1)
        elif k==1: cyl("sym_bowl",(x,0.55,1.92),0.14,0.3,0.26,BRONZE,10,detail=1)
        elif k==2: box("sym_tablet",(x,0.55,2.1),(0.44,0.1,0.7),MARBLE,rot=(-0.12,0,0),detail=1)
        elif k==3: torus("sym_ring",(x,0.5,2.15),0.3,0.07,PATINA,maj_seg=16,detail=1)
        elif k==4: cyl("sym_flame",(x,0.55,2.1),0.2,0.02,0.62,AMBER,8,emissive=True,detail=1)
        elif k==5: sph("sym_leaf",(x,0.55,2.05),(0.26,0.16,0.34),LEAF,detail=1)
        elif k==6: ico("sym_stone",(x,0.55,2.0),(0.3,0.26,0.34),STONE,detail=1)
        else: cyl("sym_crescent",(x,0.55,2.12),0.3,0.3,0.1,GOLD,12,rot=(math.pi/2,0,0),detail=1)
        if i<7: column(x+0.75,0.35,3.35,r=0.16,z0=0.48)
        lantern(x+0.58,-0.55,0.95)
        if i%2==0: flowers(x-0.45,-0.75,4,0.28,z=0.48)
    rubble(5.6,-1.1,5,0.55,z=0.48); roof_tile_rows(0,0.8,5.06,7.5,1.15,1.0,GOLD); battlements(0,0.95,12.4,0.9,4.78,AGED)
def broken_dome():
    cyl("dome_drum",(0,0,0.55),3.15,3.3,1.1,MARBLE,16,cap=False)
    torus("dome_drum_rim",(0,0,1.14),3.18,0.17,AGED,maj_seg=24)
    for i in range(10):
        a=i*2*math.pi/10
        if i in (2,3): continue  # collapsed sector
        box("drum_window",(math.cos(a)*3.22,math.sin(a)*3.22,0.62),(0.55,0.14,0.75),DARK,rot=(0,0,a+math.pi/2),detail=1)
    sph("dome_shell",(-0.35,0.25,1.72),(2.95,2.95,1.58),MARBLE,seg=14,rings=8,rot=(0.1,0.14,0.2))
    cyl("dome_oculus",(-0.15,0.1,3.22),0.52,0.62,0.42,AGED,12,rot=(0.1,0.14,0))
    torus("oculus_gold",(-0.15,0.1,3.44),0.56,0.08,GOLD,rot=(0.1,0.14,0),maj_seg=16,detail=1)
    for i in range(8):
        a=i*math.pi/4+0.3
        box("dome_rib",(math.cos(a)*2.35-0.3,math.sin(a)*2.35+0.2,2.05),(0.18,0.18,1.7),GOLD if i%2 else AGED,
            rot=(math.sin(a)*0.62,-math.cos(a)*0.62,0),detail=1)
    for i in range(4):
        box("dome_crack",(-1.9+i*0.85,-2.35+abs(i-1.5)*0.35,1.95),(0.13,0.18,1.65),DARK,rot=(0.35,0.18*(i-1.5),0),detail=1)
        sph("dome_ash_patch",(-1.6+i*0.95,-1.85,2.55-abs(i-1.5)*0.22),(0.55,0.4,0.2),GRAVEL,seg=6,rings=4,detail=1)
    ico("dome_collapse_chunk",(2.9,-1.7,0.55),(0.85,0.7,0.6),MARBLE)
    ico("dome_chunk2",(-3.2,1.5,0.4),(0.6,0.5,0.45),AGED,detail=1)
    shard_cluster(2.35,1.95,4,0.8)
    rubble(0,-3.7,9,1.1); column(-3.6,-2.2,1.15,r=0.24,broken=True); column(3.7,-2.0,2.2,r=0.24)
def broken_towers():
    # tall tower, broken crown
    box("tower_a",(-2.3,0,3.1),(2.3,2.3,6.2),MARBLE); box("tower_a_plinth",(-2.3,0,0.4),(2.65,2.65,0.8),DARK,detail=1)
    box("tower_a_cap",(-2.3,0,6.32),(2.6,2.6,0.28),AGED)
    for i,(dx,dz) in enumerate([(-0.85,0.5),(0.1,0.95),(0.9,0.35)]):
        ico("tower_crown_break",(-2.3+dx,-0.6,6.45+dz*0.5),(0.48,0.55,dz),MARBLE,detail=1)
    for z in (2.1,3.9,5.4):
        box("tower_slit",(-2.3,-1.17,z),(0.4,0.08,1.05),DARK,detail=1)
        box("tower_slit_gold",(-2.3,-1.18,z+0.62),(0.56,0.05,0.13),GOLD,detail=1)
    box("tower_door",(-2.3,-1.17,1.05),(0.95,0.1,2.0),DWOOD,detail=1)
    # stump tower + fallen top
    box("tower_b",(2.45,0.3,1.55),(2.15,2.15,3.1),AGED); box("tower_b_plinth",(2.45,0.3,0.4),(2.5,2.5,0.8),DARK,detail=1)
    for i in range(5):
        ico("stump_break",(1.75+i*0.36,-0.55,3.28),(0.34,0.4,rng.uniform(0.2,0.55)),AGED,detail=1)
    box("stump_window",(2.45,-0.8,2.15),(0.55,0.09,0.95),DARK,detail=1)
    box("fallen_tower_top",(2.7,-2.35,1.02),(1.9,1.9,1.45),MARBLE,rot=(0.32,0.18,0.5))
    cyl("fallen_roof",(4.15,-1.35,0.55),1.25,0.1,1.15,SLATE,4,rot=(1.25,0.2,0.4))
    # snapped bridge beam between towers
    box("bridge_beam",(-0.55,0,4.35),(3.1,0.55,0.42),AGED,rot=(0,0.16,0))
    box("bridge_beam_fallen",(0.35,-1.85,0.32),(2.5,0.5,0.4),AGED,rot=(0.1,0.06,0.7),detail=1)
    wall_run(0,1.65,7.6,1.7,AGED,thick=0.5,broken=True)
    rubble(0,-2.6,9,1.0); shard_cluster(-4.15,-1.7,4,0.75); lantern(-1.05,-1.35,2.4)
    facade_detail(-2.3,-1.16,2.3,6.0,()); facade_detail(2.45,-0.79,2.15,3.0,(2.45,))
def storm_rift_gate():
    # Ch11 arena hero: twin leaning towers, broken gold ring, purple rift core (special)
    cyl("arena_disc",(0,-1.2,0.15),6.1,6.3,0.3,AGED,24)
    cyl("arena_inner",(0,-1.2,0.32),5.2,5.2,0.06,MARBLE,24)
    torus("arena_ring_dark",(0,-1.2,0.37),4.35,0.13,DARK,maj_seg=36)
    torus("arena_ring_gold",(0,-1.2,0.37),3.05,0.11,GOLD,maj_seg=32)
    for i in range(8):
        a=i*math.pi/4
        box("arena_spoke",(math.cos(a)*3.05,-1.2+math.sin(a)*3.05,0.365),(2.45,0.16,0.05),DARK,rot=(0,0,a),detail=1)
    steps(0,-6.6,5.5,2,rise=0.16,run=0.42)
    for sx in (-1,1):
        box("rift_tower",(sx*3.55,1.55,3.35),(2.05,2.15,6.7),MARBLE,rot=(0,sx*0.045,0))
        box("rift_tower_plinth",(sx*3.55,1.55,0.42),(2.45,2.55,0.84),DARK,detail=1)
        box("rift_tower_cap",(sx*3.72,1.55,6.85),(2.4,2.5,0.36),AGED,rot=(0,sx*0.045,0))
        cyl("rift_tower_roof",(sx*3.85,1.55,7.75),1.42,0.08,1.5,SLATE,4,rot=(0,sx*0.045,math.pi/4))
        sph("rift_finial",(sx*3.92,1.55,8.68),(0.17,0.17,0.25),GOLD,detail=1)
        box("rift_slit",(sx*3.55,0.45,4.6),(0.38,0.09,1.5),RIFT,emissive=True,detail=1)
        box("rift_slit2",(sx*3.55,0.45,2.45),(0.38,0.09,1.05),DARK,detail=1)
        column(sx*2.25,0.35,3.9,r=0.25)
        sph("corr_stain",(sx*4.15,0.55,0.42),(0.62,0.22,0.5),CORR,emissive=True,detail=1)
        shard_cluster(sx*4.9,-0.55,4,0.85)
        # cover slabs in arena
        box("cover_plinth",(sx*3.15,-3.7,0.55),(1.7,0.85,0.5),DARK)
        box("cover_slab",(sx*3.15,-3.62,1.42),(1.55,0.28,1.35),MARBLE,rot=(-0.16,0,sx*0.07))
        box("cover_gold",(sx*3.15,-3.8,2.08),(1.55,0.1,0.14),GOLD,rot=(-0.16,0,sx*0.07),detail=1)
    arch(0,1.35,0.3,3.9,3.7,MARBLE,thick=0.85,depth=1.45)
    box("gate_entablature",(0,1.35,6.28),(5.7,1.65,0.55),AGED)
    box("gate_gold_band",(0,0.5,6.28),(5.7,0.07,0.24),GOLD,detail=1)
    prism("pediment_l",(-1.5,1.35,6.56),2.9,1.65,0.95,MARBLE,rotz=math.pi/2)
    prism("pediment_r",(1.65,1.35,6.44),2.55,1.65,0.78,AGED,rotz=math.pi/2)
    # broken ring around rift (segments, gap at top-right)
    for i in range(15):
        a=i*2*math.pi/15
        if i in (2,3): continue
        x,z=math.cos(a)*2.72,3.55+math.sin(a)*2.72
        if z<0.55: continue
        box("rift_ring_seg",(x,0.72,z),(0.78,0.34,0.5),GOLD if i%2 else MARBLE,rot=(0,-a+math.pi/2,0))
    # rift core special: layered emissive discs + shards, animatable as one mesh
    cyl("rift_disc",(0,0.95,3.55),2.28,2.28,0.16,CORR,20,rot=(math.pi/2,0,0),emissive=True,special="RIFT_CORE")
    cyl("rift_disc_mid",(0,0.82,3.55),1.62,1.62,0.14,RIFT,18,rot=(math.pi/2,0,0),emissive=True,special="RIFT_CORE")
    cyl("rift_disc_heart",(0,0.7,3.55),0.82,0.82,0.14,RIFT,14,rot=(math.pi/2,0,0),emissive=True,special="RIFT_CORE")
    for i in range(7):
        a=i*2*math.pi/7+0.4
        cyl("rift_orbit_shard",(math.cos(a)*2.05,0.55,3.55+math.sin(a)*2.05),0.17,0.02,0.85,RIFT,6,
            rot=(rng.uniform(-0.5,0.5),rng.uniform(-0.5,0.5),a),emissive=True,special="RIFT_CORE")
    for i in range(12):
        a=i*math.pi/6
        cyl("arena_bollard",(math.cos(a)*5.72,-1.2+math.sin(a)*5.72,0.62),0.17,0.13,0.66,MARBLE,8,detail=1)
        sph("bollard_cap",(math.cos(a)*5.72,-1.2+math.sin(a)*5.72,1.02),(0.15,0.15,0.13),GOLD,detail=1)
    for sx in (-1,1):
        battlements(sx*3.55,1.55,2.4,2.5,7.28,AGED)
        frustum("gate_buttress",(sx*4.72,0.75,0),0.7,0.45,0.9,0.6,4.6,AGED,detail=1)
        facade_detail(sx*3.55,0.47,2.05,6.4,())
    rubble(-4.9,-3.4,6,0.65,z=0.3); rubble(5.0,-3.2,5,0.6,z=0.3)
def crater_street():
    box("street_base",(0,0,0.14),(9.5,4.6,0.28),GRAVEL)
    for ix in range(6):
        for iy in range(3):
            x=-3.9+ix*1.56; y=-1.45+iy*1.45
            if (ix,iy) in ((4,0),(5,0),(5,1)): continue  # crater bite
            tilt=rng.uniform(-0.05,0.05) if ix<3 else rng.uniform(-0.14,0.14)
            box("street_slab",(x,y,0.34+rng.uniform(-0.03,0.05)),(1.42,1.32,0.16),
                DARK if (ix*3+iy)%5==0 else (MARBLE if (ix+iy)%2 else AGED),rot=(tilt,rng.uniform(-0.06,0.06),rng.uniform(-0.04,0.04)),detail=1 if ix%2 else 0)
    box("street_gold_line",(-1.2,0,0.45),(6.4,0.16,0.05),GOLD,detail=1)
    crater(4.15,-0.95,1.95,corr=True)
    wall_run(-2.6,2.45,5.6,2.5,MARBLE,thick=0.5,windows=2,broken=True)
    column(1.35,2.3,1.5,r=0.22,broken=True); column(-4.9,2.3,2.5,r=0.22)
    lamp_post(-3.4,-2.15,2.8); lamp_post(0.9,-2.2,2.8,bent=0.16)
    box("sign_post",(2.35,-2.15,0.85),(0.13,0.13,1.7),DWOOD)
    box("sign_board",(2.35,-2.18,1.55),(0.95,0.06,0.5),WOOD,rot=(0,0,-0.09),detail=1)
    box("danger_flag",(2.72,-2.2,1.92),(0.42,0.04,0.28),DANGER,detail=1)
    rubble(2.9,-1.15,7,0.7); shard_cluster(-4.55,-1.65,4,0.7); crate(-1.9,-2.25,0.28,0.56,0.25)

# ================= GARDEN ROWS (3) =================
def garden_farmhouse():
    box("body",(0,0.35,1.6),(4.7,3.4,3.2),PLASTER); box("plinth",(0,0.35,0.28),(5.0,3.7,0.56),STONE,detail=1)
    box("cornice",(0,0.35,3.3),(5.05,3.75,0.22),AGED)
    roof(0,0.35,3.42,5.4,4.1,1.5,SAGE,rotz=math.pi/2)
    box("chimney",(1.5,1.1,4.65),(0.5,0.5,1.05),STONE,detail=1)
    for sx in (-1,1): box("porch_post",(sx*1.95,-1.85,1.35),(0.14,0.14,2.7),DWOOD)
    box("porch_roof",(0,-1.8,2.82),(4.6,1.35,0.12),SAGE,rot=(0.24,0,0))
    box("door",(-0.95,-1.38,1.2),(1.0,0.12,2.25),DWOOD)
    for wx in (0.75,1.7):
        box("window",(wx,-1.38,1.9),(0.68,0.1,1.0),AMBER,emissive=True,detail=1)
        box("window_box",(wx,-1.58,1.3),(0.85,0.3,0.3),WOOD,detail=1); flowers(wx,-1.58,4,0.3,z=1.45)
    steps(-0.95,-2.15,1.9,3,rise=0.17,run=0.36)
    for gx in (-2.15,2.15):
        box("garden_box",(gx,-2.25,0.3),(1.15,0.7,0.6),WOOD,detail=1); shoots(gx,-2.25,7,0.42,z=0.6)
    barrel(2.75,-1.5); crate(-2.8,-1.55,0.28,0.56,0.18); lantern(0.05,-1.95,2.25)
    box("cloth_line",(0,-2.05,2.5),(3.2,0.03,0.03),DWOOD,detail=1)
    for i,x in enumerate((-1.15,-0.4,0.4,1.15)):
        box("laundry",(x,-2.05,2.16),(0.55,0.04,0.62),CREAM if i%2 else SAGE,detail=1)
    facade_detail(0,-1.37,4.7,3.2,(0.75,1.7)); roof_tile_rows(0,0.35,3.42,5.4,4.1,1.5,AGED)
def ration_rows():
    box("field_base",(0,0,0.1),(7.6,4.4,0.2),DIRT)
    for r in range(4):
        y=-1.55+r*1.03
        box("soil_ridge",(0,y,0.3),(6.9,0.72,0.24),DIRT)
        for i in range(9):
            x=-3.05+i*0.76
            if (r,i) in ((1,6),(3,2)):  # ration gaps
                sph("dry_patch",(x,y,0.42),(0.26,0.22,0.08),STRAW,detail=1); continue
            cyl("crop",(x,y,0.62),0.24,0.04,0.52,HERB if (r+i)%2 else MOSS,6,detail=1)
            if (r+i)%4==0: sph("crop_head",(x,y,0.92),(0.13,0.13,0.12),STRAW,detail=1)
    for sx in (-1,1):
        for i in range(5):
            box("fence_post",(sx*3.85,-1.9+i*0.95,0.5),(0.1,0.1,1.0),DWOOD,detail=1)
        box("fence_rail",(sx*3.85,0,0.78),(0.06,4.0,0.1),WOOD,detail=1)
        box("fence_rail2",(sx*3.85,0,0.42),(0.06,4.0,0.1),WOOD,detail=1)
    box("ration_marker",(-3.3,-2.45,0.55),(0.75,0.06,0.55),WOOD,rot=(-0.15,0,0.05))
    box("ration_marker_face",(-3.3,-2.5,0.58),(0.6,0.02,0.4),CREAM,rot=(-0.15,0,0.05),detail=1)
    crate(3.35,-2.4,0.28,0.56,-0.12); barrel(2.65,-2.45)
def communal_pot_irrigation():
    box("channel_bed",(0,1.55,0.14),(6.4,1.05,0.28),DIRT)
    box("channel_water",(0,1.55,0.3),(6.4,0.68,0.06),WATER)
    for sy in (-1,1):
        box("channel_bank",(0,1.55+sy*0.6,0.32),(6.4,0.28,0.4),STONE)
        for i in range(6): box("bank_stone",(-2.7+i*1.08,1.55+sy*0.6,0.56),(0.82,0.32,0.12),AGED,detail=1)
    for x in (-1.9,1.9):
        for sy in (-1,1): box("sluice_post",(x,1.55+sy*0.48,0.68),(0.1,0.1,0.95),DWOOD)
        box("sluice_board",(x,1.55,0.52),(0.08,0.95,0.58),WOOD)
        cyl("sluice_wheel",(x,2.18,1.18),0.22,0.22,0.06,IRON,10,rot=(math.pi/2,0,0),detail=1)
    pot_set(-1.55,-0.85,1.25)
    table_set(1.55,-0.85,2.7,CREAM)
    for i,x in enumerate((-2.85,-0.35,3.15)):
        sph("grain_sack",(x,-2.0,0.3),(0.36,0.32,0.34),STRAW,detail=1)
    crate(-3.25,-0.7,0.28,0.56,0.2); barrel(3.35,0.35); lantern(0.15,-1.95,1.15)
    box("lantern_post",(0.15,-1.95,0.55),(0.09,0.09,1.1),DWOOD,detail=1)

# ================= ASHA'S SANCTUARY (4) =================
def asha_refuge():
    box("body",(0,0.35,1.7),(5.0,3.5,3.4),MARBLE); box("plinth",(0,0.35,0.3),(5.3,3.8,0.6),STONE,detail=1)
    box("cornice",(0,0.35,3.5),(5.35,3.85,0.24),GOLD,detail=1)
    roof(0,0.35,3.62,5.7,4.2,1.6,SAGE,rotz=math.pi/2)
    box("chimney",(-1.6,1.1,4.85),(0.52,0.52,1.1),STONE,detail=1)
    for sx in (-1,1): column(sx*2.1,-1.8,2.6,r=0.18)
    box("porch_roof",(0,-1.8,3.18),(4.9,1.25,0.18),AGED); steps(0,-2.3,2.6,3,rise=0.18,run=0.36)
    box("door",(0,-1.43,1.3),(1.15,0.12,2.45),DWOOD)
    cyl("door_arch",(0,-1.43,2.58),0.6,0.6,0.14,GOLD,10,rot=(math.pi/2,0,0),detail=1)
    for wx in (-1.75,1.75):
        box("window",(wx,-1.43,2.05),(0.78,0.1,1.25),AMBER,emissive=True,detail=1)
        box("shutter",(wx-0.58,-1.46,2.05),(0.32,0.05,1.25),SAGE,detail=1)
        box("shutter2",(wx+0.58,-1.46,2.05),(0.32,0.05,1.25),SAGE,detail=1)
    for i,x in enumerate((-1.5,-0.5,0.5,1.5)):
        box("porch_cloth",(x,-2.32,2.62),(0.72,0.04,0.85),CREAM if i%2 else SAGE,detail=1)
    crate(2.9,-1.8,0.28,0.56,0.15); crate(2.85,-1.75,0.82,0.48,-0.1); barrel(-2.95,-1.7)
    lantern(-0.85,-1.95,2.3); lantern(0.85,-1.95,2.3); flowers(2.4,-2.5,7,0.5); shoots(-2.5,-2.5,7,0.5)
    facade_detail(0,-1.42,5.0,3.4,(-1.75,1.75)); roof_tile_rows(0,0.35,3.62,5.7,4.2,1.6,GOLD)
def asha_wall_gate():
    wall_run(-3.6,0,4.6,3.0,STONE,thick=0.65,windows=0)
    wall_run(3.6,0,4.6,3.0,STONE,thick=0.65,windows=0)
    for sx in (-1,1):
        box("wall_walk",(sx*3.6,0,3.22),(4.7,0.95,0.18),AGED,detail=1)
        for i in range(5):
            box("merlon",(sx*3.6-1.9+i*0.95,-0.32,3.58),(0.55,0.28,0.55),STONE,detail=1)
        box("gate_tower",(sx*1.85,0,2.35),(1.45,1.6,4.7),MARBLE)
        box("gate_tower_cap",(sx*1.85,0,4.85),(1.7,1.85,0.32),AGED)
        cyl("gate_tower_roof",(sx*1.85,0,5.55),1.05,0.06,1.1,SAGE,4,rot=(0,0,math.pi/4))
        box("gate_slit",(sx*1.85,-0.82,3.45),(0.34,0.08,0.95),AMBER,emissive=True,detail=1)
        lantern(sx*1.15,-0.95,2.9)
        for i in range(3):  # defence stakes
            cyl("stake",(sx*(2.9+i*0.85),-1.55,0.55),0.09,0.01,1.25,DWOOD,6,rot=(0.55,0,0),detail=1)
    arch(0,0,0,2.15,2.65,MARBLE,thick=0.55,depth=1.0)
    box("gate_banner_bar",(0,-0.62,4.35),(2.6,0.07,0.09),DWOOD,detail=1)
    box("gate_banner",(0,-0.64,3.78),(1.05,0.05,1.05),SAGE,detail=1)
    box("gate_banner_trim",(0,-0.67,3.32),(1.05,0.03,0.16),GOLD,detail=1)
    # open gate leaves, separate special
    for sx,ang in ((-1,0.85),(1,-0.85)):
        hx=sx*1.05; cx=hx-sx*0.5*math.cos(ang); cy=0.5*math.sin(ang)*sx*-1
        box("gate_leaf",(cx,cy,1.32),(1.0,0.11,2.6),DWOOD,rot=(0,0,ang),special="GATE_DOORS")
        box("gate_leaf_band",(cx,cy-0.08,2.05),(1.0,0.04,0.18),IRON,rot=(0,0,ang),detail=1,special="GATE_DOORS")
        box("gate_leaf_band2",(cx,cy-0.08,0.65),(1.0,0.04,0.18),IRON,rot=(0,0,ang),detail=1,special="GATE_DOORS")
    rubble(-5.2,-1.2,5,0.55); flowers(5.1,-1.25,6,0.5)
def asha_meal_hall():
    box("hall_floor",(0,0,0.14),(8.2,5.2,0.28),AGED)
    box("hall_inlay",(0,0,0.3),(7.0,4.0,0.05),MARBLE,detail=1)
    for sx in (-1,1):
        for sy in (-1,1): column(sx*3.7,sy*2.25,2.9,r=0.2,z0=0.28)
    box("roof_beam_l",(-3.7,0,3.72),(0.32,5.3,0.3),DWOOD); box("roof_beam_r",(3.7,0,3.72),(0.32,5.3,0.3),DWOOD)
    roof(0,0.45,4.18,8.9,4.9,1.45,SAGE,rotz=math.pi/2)
    wall_run(0,2.5,8.2,2.7,MARBLE,thick=0.45,windows=3,z0=0.28)
    table_set(-1.85,-1.55,3.1,CREAM); table_set(1.95,-1.55,3.1,SAGE); table_set(0,0.55,3.6,CREAM)
    pot_set(-3.15,1.55,1.05)
    crate(3.35,1.7,0.56,0.56,0.15); barrel(2.65,1.85,0.28)
    for x in (-2.6,0,2.6): lantern(x,-2.35,2.95)
    box("lantern_string",(0,-2.35,3.18),(5.6,0.03,0.03),DWOOD,detail=1)
    flowers(-3.6,-2.5,6,0.45,z=0.28); flowers(3.6,-2.5,6,0.45,z=0.28)
def asha_sanctuary_grand():
    # K-SANCT grand dressing; ONLY white-crystal model in batch
    cyl("sanct_platform",(0,0,0.24),3.35,3.55,0.48,AGED,20)
    torus("sanct_gold_ring",(0,0,0.5),2.85,0.08,GOLD,maj_seg=28,detail=1)
    steps(0,-3.75,3.2,3,rise=0.16,run=0.4)
    for sx in (-1,1):
        column(sx*1.75,-1.05,3.0,r=0.22,z0=0.48); column(sx*1.75,1.55,3.0,r=0.22,z0=0.48)
    wall_run(0,2.05,4.3,3.5,MARBLE,thick=0.5,z0=0.48)
    box("niche_dark",(0,1.74,2.25),(1.5,0.18,2.5),DARK)
    box("niche_gold",(0,1.62,3.58),(1.7,0.24,0.22),GOLD,detail=1)
    prism("pediment",(0,0.55,4.12),4.7,2.9,1.05,MARBLE,rotz=math.pi/2)
    box("pediment_gold",(0,-1.52,4.18),(4.0,0.08,0.2),GOLD,detail=1)
    frustum("plinth",(0,0.15,0.48),1.55,1.2,1.55,1.2,0.95,MARBLE)
    box("plinth_cap",(0,0.15,1.52),(1.45,1.45,0.18),AGED)
    torus("crystal_ring",(0,0.15,2.72),0.92,0.07,GOLD,rot=(0.35,0,0),maj_seg=20,detail=1)
    # floating white crystal, separate special (sanctuary only)
    ico("sanct_crystal",(0,0.15,2.78),(0.56,0.56,1.12),CRYSTAL,emissive=True,special="CRYSTAL")
    ico("sanct_crystal_shard_l",(-0.72,0.15,2.25),(0.16,0.16,0.34),CRYSTAL,rot=(0,0.4,0),emissive=True,special="CRYSTAL")
    ico("sanct_crystal_shard_r",(0.72,0.15,2.3),(0.15,0.15,0.3),CRYSTAL,rot=(0,-0.4,0),emissive=True,special="CRYSTAL")
    for i in range(6):
        a=i*math.pi/3+0.3; x,y=math.cos(a)*2.65,math.sin(a)*2.65
        box("dress_post",(x,y,1.15),(0.11,0.11,1.35),DWOOD,detail=1); lantern(x,y,1.98)
    for sx in (-1,1):
        cyl("offering_bowl",(sx*1.55,-1.95,0.72),0.18,0.36,0.42,BRONZE,10,detail=1)
        flowers(sx*2.35,-2.15,7,0.5,z=0.48)
    box("cloth_l",(-1.25,-2.75,1.05),(0.9,0.05,1.25),CREAM,detail=1)
    box("cloth_r",(1.25,-2.75,1.05),(0.9,0.05,1.25),SAGE,detail=1)
    cyl("cloth_bar",(0,-2.75,1.72),0.04,0.04,3.3,DWOOD,6,rot=(0,math.pi/2,0),detail=1)

# ================= CRATER MARKET (3) =================
def crater_market_bowl():
    crater(0,0,4.6,corr=False)
    # terraced stall ledges on rim (architecture, stalls separate group)
    for i in range(7):
        a=i*2*math.pi/7+0.35; x,y=math.cos(a)*3.85,math.sin(a)*3.85
        box("market_ledge",(x,y,0.62),(1.65,1.05,0.34),AGED,rot=(0,0,a+math.pi/2),detail=1 if i%2 else 0)
        box("ledge_trim",(x*0.94,y*0.94,0.82),(1.65,0.12,0.1),GOLD,rot=(0,0,a+math.pi/2),detail=1)
    steps(0,-5.15,2.6,3,rise=0.18,run=0.42)
    lamp_post(-3.9,-3.4,2.9); lamp_post(3.9,-3.4,2.9)
    cyl("market_centre_plinth",(0,0,0.78),0.85,0.68,0.65,MARBLE,12)
    sph("market_centre_orb",(0,0,1.42),(0.34,0.34,0.4),GOLD,detail=1)
    crate(2.3,-2.7,0.72,0.56,0.2); barrel(-2.45,-2.55,0.44); rubble(0,4.35,6,0.8)
def crater_market_stalls():
    # dressing cluster; stall frame language reuses west_prop_market_stall registry id
    for idx,(cx,canopy) in enumerate([(-2.85,SAGE),(0,CREAM),(2.85,RUST)]):
        for sx in (-1,1):
            for sy in (-1,1): box("stall_post",(cx+sx*0.95,sy*0.62,1.05),(0.1,0.1,2.1),DWOOD)
        box("stall_counter",(cx,0,0.72),(2.15,1.3,0.14),WOOD)
        box("stall_cloth",(cx,-0.1,0.82),(2.0,1.05,0.06),canopy,detail=1)
        prism("stall_canopy",(cx,0,2.18),2.55,1.85,0.62,canopy,rotz=math.pi/2)
        box("canopy_trim",(cx,-0.94,2.24),(2.55,0.06,0.2),GOLD,detail=1)
        for i in range(4):
            x=cx-0.72+i*0.48
            if (idx+i)%3==0: cyl("goods_vase",(x,rng.choice([-0.3,0.25]),1.08),0.16,0.07,0.46,CLAY if i%2 else PATINA,8,detail=1)
            elif (idx+i)%3==1: ico("goods_relic",(x,0.18,1.0),(0.17,0.13,0.22),MARBLE,rot=(0.3,0,i),detail=1)
            else: sph("goods_sack",(x,-0.28,1.02),(0.2,0.18,0.2),STRAW,detail=1)
        lantern(cx+1.02,-0.72,1.85)
        crate(cx-1.25,0.75,0.28,0.56,0.15*idx)
    barrel(4.35,0.65); box("price_board",(1.55,-1.25,0.62),(0.65,0.06,1.0),DWOOD,rot=(-0.16,0,-0.1))
    box("price_paper",(1.55,-1.3,0.66),(0.52,0.02,0.8),CREAM,rot=(-0.16,0,-0.1),detail=1)
def crater_rift_pocket():
    crater(0,0.35,2.7,corr=True)
    shard_cluster(0,0.35,7,1.25,z=0.45)
    for i,(x,y,rz) in enumerate([(-2.9,-1.5,0.5),(2.95,-1.35,-0.4),(-2.4,2.3,1.1)]):
        box("tilted_slab",(x,y,0.55),(1.55,1.05,0.3),MARBLE if i%2 else AGED,rot=(0.28,0.12,rz))
    for sx in (-1,1):
        box("warning_post",(sx*2.15,-2.35,0.75),(0.11,0.11,1.5),DWOOD)
        box("warning_flag",(sx*2.15+sx*0.28,-2.37,1.32),(0.55,0.04,0.34),DANGER,detail=1)
        lantern(sx*2.15,-2.5,1.72)
    rubble(0,-2.7,7,0.9); ico("pocket_chunk",(3.35,1.45,0.42),(0.6,0.5,0.45),ASHD,detail=1)

# ================= WILDERNESS / FINALE (8) =================
def dead_forest():
    cyl("forest_floor",(0,0,0.1),4.3,4.5,0.2,ASHD,20)
    cyl("forest_floor_mid",(0,0,0.22),3.1,3.25,0.08,GRAVEL,18,detail=1)
    dead_tree(-2.3,0.7,4.4,0.07); dead_tree(0.15,1.55,5.2,-0.05); dead_tree(2.45,0.55,4.0,0.11)
    dead_tree(-1.25,-1.65,3.2,0.14); dead_tree(1.55,-1.8,3.6,-0.1)
    for x,y,s in [(-3.3,-1.2,0.55),(3.35,-0.9,0.7),(0.4,-2.9,0.5),(-0.6,2.95,0.6)]:
        ico("forest_rock",(x,y,0.2+s*0.4),(s,s*0.8,s*0.62),ASHD,rot=(0.4,0.2,x),detail=1)
    cyl("fallen_trunk",(-0.4,-0.35,0.3),0.24,0.17,3.1,BARK,8,rot=(0,math.pi/2,0.45))
    shard_cluster(3.15,2.15,4,0.7)
    shoots(-2.9,2.0,6,0.55,z=0.2); rubble(2.9,-2.6,5,0.6,z=0.2)
def crater_small(): crater(0,0,2.1,corr=True); rubble(2.35,-1.2,5,0.55); dead_tree(-2.65,1.15,2.9,0.12)
def crater_medium():
    crater(0,0,3.6,corr=True); shard_cluster(1.5,1.1,5,0.95,z=0.4)
    box("crater_slab",(-3.1,-2.15,0.42),(1.7,1.15,0.32),MARBLE,rot=(0.22,0.1,0.55))
    column(3.85,-2.3,1.35,r=0.23,broken=True); rubble(-3.7,1.7,7,0.75)
def crater_large():
    crater(0,0,5.4,corr=True); shard_cluster(-1.8,1.35,6,1.2,z=0.42); shard_cluster(2.55,-1.15,4,0.8,z=0.42)
    for i,(x,y,rz) in enumerate([(-4.9,-2.9,0.5),(4.95,-2.6,-0.45),(0.4,5.15,0.15)]):
        box("crater_ruin_slab",(x,y,0.55),(2.0,1.3,0.38),MARBLE if i%2 else AGED,rot=(0.2,0.1,rz))
    column(-5.55,1.9,2.1,r=0.25,broken=True); column(5.6,1.65,1.2,r=0.25,broken=True)
    dead_tree(4.35,3.55,3.4,0.1); rubble(0,-5.35,9,1.15)
def rift_clusters():
    box("rift_ground",(0,0,0.12),(7.8,4.2,0.24),ASHD)
    shard_cluster(-2.55,0.55,6,1.25,z=0.24); shard_cluster(0.15,-0.75,7,1.55,z=0.24); shard_cluster(2.7,0.65,5,1.0,z=0.24)
    for i in range(6):
        x=-3.3+i*1.32
        box("rift_vein",(x,rng.uniform(-1.5,1.5),0.28),(1.05,0.14,0.05),RIFT,rot=(0,0,rng.uniform(-0.5,0.5)),emissive=True,detail=1)
    for x,y in ((-1.45,1.55),(1.55,1.65),(-0.85,-1.7)):
        ico("rift_rock",(x,y,0.5),(0.55,0.45,0.5),DARK,rot=(0.3,0.5,x),detail=1)
    rubble(3.45,-1.55,5,0.55,z=0.24)
def tilted_floating():
    # authored reality-distortion placements: grounded tilted + floating chunks, rift undersides
    box("distort_base",(0,0,0.14),(8.6,5.0,0.28),ASHD)
    box("tilted_wall",(-2.9,0.75,1.75),(3.4,0.55,3.1),MARBLE,rot=(0.1,0.22,0.14))
    for i in range(3):
        box("tilted_window",(-3.85+i*0.95,0.38,2.15),(0.55,0.12,1.0),DARK,rot=(0.1,0.22,0.14),detail=1)
    column(3.15,1.15,2.3,r=0.24,broken=True)
    box("tilted_slab",(2.75,-1.35,0.62),(2.2,1.5,0.36),AGED,rot=(0.3,-0.14,0.45))
    floats=[(-1.15,-0.9,3.15,1.55),(1.35,0.95,4.15,1.25),(3.35,-0.55,2.65,0.95),(-3.55,-1.65,2.35,0.85),(0.15,1.85,5.35,1.05)]
    for i,(x,y,z,s) in enumerate(floats):
        ico("floating_chunk",(x,y,z),(s,s*0.78,s*0.62),MARBLE if i%2 else AGED,rot=(0.35*i,0.25,0.5*i))
        box("floating_slab_cap",(x,y,z+s*0.52),(s*1.25,s*0.95,0.22),AGED,rot=(0.08,0.05,0.4*i),detail=1)
        rift_shard(x,y,z-s*0.95,0.85*s,0.2*s,3.05)  # inverted-ish underside shard
        torus("float_gold_ring",(x,y,z-s*0.15),s*0.82,0.05,GOLD,rot=(0.5,0.2,0),maj_seg=16,detail=1)
    shard_cluster(0.35,-1.85,5,0.95,z=0.28); rubble(-3.8,2.0,6,0.65,z=0.28)
def battlefield_grand():
    box("battle_ground",(0,0,0.13),(9.6,5.6,0.26),ASHD)
    crater(2.85,1.05,2.05,corr=True)
    wall_run(-2.75,2.25,5.2,2.3,AGED,thick=0.55,windows=1,broken=True)
    column(-5.05,0.9,1.6,r=0.24,broken=True); column(0.15,2.15,2.6,r=0.24,broken=True)
    for i,(x,y,rz) in enumerate([(-3.6,-0.75,0.4),(-1.9,-1.65,-0.3),(-0.35,-0.55,0.9),(1.15,-1.95,0.15)]):
        cyl("shield",(x,y,0.48),0.52,0.52,0.1,BRONZE if i%2 else PATINA,12,rot=(1.15,0,rz),detail=1)
        sph("shield_boss",(x,y-0.28,0.62),(0.16,0.12,0.16),GOLD,detail=1)
        cyl("spear_shaft",(x+0.75,y+0.35,0.85),0.035,0.03,1.9,DWOOD,6,rot=(0.55,0.25,rz),detail=1)
        cyl("spear_tip",(x+0.98,y+0.02,1.72),0.07,0.01,0.34,IRON,6,rot=(0.55,0.25,rz),detail=1)
    for sx in (-1,1):
        cyl("banner_pole",(sx*4.35,-1.85,1.85),0.06,0.045,3.7,DWOOD,7,rot=(sx*0.07,0,0))
        box("tattered_banner",(sx*4.35+sx*0.38,-1.9,3.05),(0.72,0.05,1.15),SAGE if sx<0 else CREAM,rot=(0,0,sx*0.1),detail=1)
        box("banner_trim",(sx*4.35+sx*0.38,-1.93,2.55),(0.72,0.03,0.16),GOLD,detail=1)
    box("fallen_beam",(-1.45,0.75,0.4),(3.2,0.42,0.42),AGED,rot=(0.08,0.05,0.65))
    rubble(-4.15,-2.15,8,0.85,z=0.26); rubble(4.45,2.25,6,0.7,z=0.26); shoots(-0.9,-2.55,7,0.7,z=0.26)
def finale_vault():
    # Corpse-of-God depths: ABSTRACT vast rib/vault environment only. No body/figure.
    box("vault_floor",(0,0,0.22),(9.8,13.5,0.44),DARK)
    box("vault_floor_inlay",(0,0,0.47),(6.6,11.5,0.06),MARBLE,detail=1)
    box("vault_gold_path",(0,0,0.52),(1.15,11.5,0.05),GOLD,detail=1)
    for i in range(7):
        box("vault_floor_crack",(rng.uniform(-2.6,2.6),-5.2+i*1.7,0.53),(1.35,0.15,0.04),
            CORR if i%2 else ASHD,rot=(0,0,rng.uniform(-0.6,0.6)),emissive=bool(i%2),detail=1)
    rib_ys=[-5.2,-2.6,0.0,2.6,5.2]; rib_R=[4.35,4.85,5.15,4.85,4.35]
    for ri,(ry,R) in enumerate(zip(rib_ys,rib_R)):
        seg=17
        for i in range(seg):
            a=math.pi*(i+0.5)/seg
            x,z=math.cos(a)*R,0.44+math.sin(a)*R*1.12
            box("vault_rib",(x,ry,z),(1.05,0.52,0.62),MARBLE if (i+ri)%2 else AGED,rot=(0,-a+math.pi/2,0),
                detail=1 if i in (0,seg-1) else 0)
            if i%3==1:
                sph("rib_gold_node",(x,ry-0.32,z),(0.17,0.12,0.17),GOLD,detail=1)
        for sx in (-1,1):
            box("rib_foot",(sx*R,ry,0.75),(0.95,0.85,1.15),DARK)
            rift_shard(sx*(R-0.75),ry+0.55,0.44,1.05,0.19,0.3*sx)
    box("vault_spine",(0,0,6.28),(0.55,12.6,0.5),AGED)
    box("vault_spine_gold",(0,0,5.98),(0.2,12.6,0.14),GOLD,detail=1)
    for y in rib_ys:
        cyl("vault_hanging_shard",(rng.uniform(-0.7,0.7),y,5.35),0.2,0.02,1.15,RIFT,6,rot=(math.pi,0,0),emissive=True,detail=1)
    # end portal: dark arch + purple heart disc (environment, no entity)
    arch(0,6.15,0.44,3.3,3.6,DARK,thick=0.8,depth=0.9)
    cyl("vault_portal_disc",(0,6.35,2.65),1.55,1.55,0.16,CORR,18,rot=(math.pi/2,0,0),emissive=True,special="RIFT_CORE")
    cyl("vault_portal_heart",(0,6.22,2.65),0.8,0.8,0.14,RIFT,14,rot=(math.pi/2,0,0),emissive=True,special="RIFT_CORE")
    for sx in (-1,1):
        for i,y in enumerate((-3.9,-1.3,1.3,3.9)):
            box("vault_side_panel",(sx*4.72,y,1.85),(0.34,2.15,2.5),AGED if i%2 else DARK,detail=1)
            box("vault_panel_gold",(sx*4.5,y,2.9),(0.08,1.7,0.16),GOLD,detail=1)
            lantern(sx*4.35,y,1.55)
    for i in range(9):
        box("vault_floor_slab_line",(0,-5.6+i*1.4,0.54),(6.6,0.12,0.04),DARK,detail=1)
    steps(0,-7.35,4.6,3,rise=0.15,run=0.42)
    rubble(-3.9,-6.1,7,0.8,z=0.44); rubble(3.95,5.9,6,0.7,z=0.44)

# ================= STATES (3) =================
def state_receded():
    box("receded_platform",(0,0,0.26),(8.4,5.6,0.52),AGED)
    box("receded_inlay",(0,0,0.55),(6.8,4.1,0.06),MARBLE,detail=1)
    torus("receded_ring",(0,-0.35,0.6),1.85,0.08,GOLD,maj_seg=26,detail=1)
    wall_run(0,2.45,8.4,2.9,MARBLE,thick=0.55,windows=2,z0=0.52)
    # faded corruption: small grey-violet shards, no emissive heart
    for x,y,h in [(-2.9,-1.55,0.65),(2.95,-1.4,0.5),(-3.35,1.35,0.42)]:
        cyl("faded_shard",(x,y,0.52+h/2),0.2,0.03,h,DARK,6,rot=(0.3,0.1,x),detail=1)
        sph("faded_stain",(x,y,0.58),(0.55,0.42,0.07),MARBLE_DARK if False else DARK,detail=1)
    column(-3.55,-1.9,2.45,r=0.22,z0=0.52); column(3.55,-1.9,2.45,r=0.22,z0=0.52)
    box("receded_beam",(0,-1.9,3.62),(7.6,0.6,0.38),AGED)
    box("receded_beam_gold",(0,-2.22,3.62),(7.6,0.06,0.18),GOLD,detail=1)
    shoots(-1.8,-1.5,11,0.9,z=0.58); shoots(1.9,0.9,10,0.85,z=0.58); flowers(0,-2.25,9,0.95,z=0.52)
    lamp_post(-4.35,-2.55,2.8); lamp_post(4.35,-2.55,2.8); steps(0,-3.35,4.2,2,rise=0.18,run=0.4)
def state_memorial_garden():
    box("garden_base",(0,0,0.16),(8.6,5.8,0.32),MOSS)
    box("tended_path",(0,-0.6,0.35),(1.55,5.9,0.07),GRAVEL)
    box("path_gold_edge_l",(-0.85,-0.6,0.37),(0.1,5.9,0.05),GOLD,detail=1)
    box("path_gold_edge_r",(0.85,-0.6,0.37),(0.1,5.9,0.05),GOLD,detail=1)
    for sx in (-1,1):
        for r in range(3):
            y=-2.05+r*1.75
            box("flower_bed",(sx*2.65,y,0.42),(2.9,1.25,0.28),DIRT)
            box("bed_edge",(sx*2.65,y-0.68,0.48),(3.0,0.12,0.36),AGED,detail=1)
            flowers(sx*2.65,y,8,1.15,z=0.56); shoots(sx*2.65,y,5,1.1,z=0.56)
    # memorial tablets row (blank, tended)
    for i,x in enumerate((-2.7,-0.9,0.9,2.7)):
        frustum("memorial_tablet",(x,2.55,0.32),0.85,0.68,0.42,0.34,1.25,MARBLE)
        box("memorial_gold",(x,2.3,1.28),(0.55,0.05,0.14),GOLD,detail=1)
        flowers(x,1.95,5,0.38,z=0.32)
    # young tree
    cyl("young_trunk",(3.65,2.25,1.25),0.2,0.11,1.9,DWOOD,8)
    for i,(x,y,z,s) in enumerate([(3.65,2.25,2.85,1.05),(2.95,2.0,2.45,0.72),(4.3,2.45,2.5,0.7)]):
        sph("young_canopy",(x,y,z),(s,s*0.88,s*0.68),LEAF if i%2 else LEAFD,seg=8,rings=6,detail=1 if i else 0)
    box("bench_seat",(-3.55,2.15,0.72),(1.7,0.5,0.1),WOOD)
    for sx in (-1,1): box("bench_leg",(-3.55+sx*0.65,2.15,0.48),(0.12,0.45,0.55),DWOOD,detail=1)
    lamp_post(-1.45,-3.15,2.6); lamp_post(1.45,-3.15,2.6)
def state_quiet_meal():
    box("meal_terrace",(0,0,0.2),(7.4,5.0,0.4),AGED)
    box("meal_inlay",(0,0,0.43),(6.0,3.7,0.05),MARBLE,detail=1)
    table_set(-0.55,-0.35,3.4,CREAM)
    pot_set(2.55,1.25,0.95)
    for sx in (-1,1): column(sx*3.25,-1.95,2.55,r=0.2,z0=0.4)
    box("meal_beam",(0,-1.95,3.55),(7.0,0.55,0.34),AGED)
    for x in (-2.2,0,2.2): lantern(x,-2.05,3.05)
    box("cloth_l",(-1.6,-2.28,2.45),(0.95,0.04,1.05),SAGE,detail=1)
    box("cloth_r",(1.6,-2.28,2.45),(0.95,0.04,1.05),CREAM,detail=1)
    cyl("young_trunk",(-3.05,1.75,1.35),0.2,0.11,1.9,DWOOD,8)
    sph("young_canopy",(-3.05,1.75,2.95),(1.1,0.95,0.75),LEAF,seg=8,rings=6)
    sph("young_canopy2",(-2.35,1.45,2.55),(0.72,0.62,0.52),LEAFD,seg=7,rings=5,detail=1)
    flowers(-2.7,-1.85,9,0.7,z=0.4); flowers(2.85,-1.8,8,0.65,z=0.4); shoots(0.4,1.95,9,0.9,z=0.46)
    crate(3.25,-0.85,0.68,0.56,0.15); barrel(-3.35,-0.75,0.4); steps(0,-3.05,3.4,2,rise=0.18,run=0.4)

def ground_tile(texfile):
    def build():
        img=bpy.data.images.load(os.path.join(OUT,"ground",texfile))
        m=bpy.data.materials.new("ground_"+texfile); m.use_nodes=True
        bsdf=m.node_tree.nodes["Principled BSDF"]
        tex=m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.interpolation='Closest'
        m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value=0.95
        bpy.ops.mesh.primitive_cube_add(location=(0,0,0.09)); o=bpy.context.object; o.name="ground_tile"; o.dimensions=(4,4,0.18)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        uv=o.data.uv_layers.active
        for poly in o.data.polygons:
            us=[uv.data[li].uv.x for li in poly.loop_indices]; vs=[uv.data[li].uv.y for li in poly.loop_indices]
            minu,maxu,minv,maxv=min(us),max(us),min(vs),max(vs)
            for li in poly.loop_indices:
                p=uv.data[li].uv; p.x=(p.x-minu)/max(maxu-minu,1e-6); p.y=(p.y-minv)/max(maxv-minv,1e-6)
        finish(o,0,mat_override=m)
        box("tile_edge",(0,-2.02,0.09),(4.04,0.06,0.2),DARK,detail=1)
    return build

# (id, subdir, builder, cap, lod1?, col_boxes, reuse/note)
MODELS=[
 ("center_threnos_shell_human","threnos",shell_human,4000,True,[(0,0.35,1.9,4.7,3.6,3.8)],"Ch2 marble house kit, ash/gold skin + human dressing"),
 ("center_threnos_shell_elf","threnos",shell_elf,5000,True,[(0,0.3,2.7,3.8,3.4,5.4)],"shared shell, elf tall-arch/spire dressing"),
 ("center_threnos_shell_mixed","threnos",shell_mixed,5000,True,[(0,0.35,1.6,5.6,3.7,3.2)],"shared shell, beastfolk/dwarf/artificial dressing"),
 ("center_threnos_grand_plaza","threnos",grand_plaza,6000,True,[(0,0,0.6,10.5,7.4,1.2),(0,3.35,2.1,10.5,0.8,3.2)],"plaza + names wall; Ch2 name-wall kit scaled"),
 ("center_threnos_pantheon_shrine_row","threnos",pantheon_row,6000,True,[(0,0.7,2.6,12.4,1.4,4.8)],"8 niches, abstract symbols, no statues"),
 ("center_threnos_broken_dome","threnos",broken_dome,5000,True,[(0,0,1.4,6.6,6.6,2.8)],"Ch2 fallen dome kit, grand scale"),
 ("center_threnos_broken_towers","threnos",broken_towers,6000,True,[(-2.3,0,3.2,2.4,2.4,6.4),(2.45,0.3,1.7,2.3,2.3,3.4)],"twin towers, snapped bridge"),
 ("center_threnos_storm_rift_gate","threnos",storm_rift_gate,8000,True,[(-3.55,1.55,3.5,2.2,2.3,7.0),(3.55,1.55,3.5,2.2,2.3,7.0),(0,-1.2,0.2,12.2,12.2,0.4)],"HERO arena; RIFT_CORE special; arena set incl floor/cover"),
 ("center_threnos_crater_rim_street","threnos",crater_street,4000,True,[(0,0,0.45,9.5,4.6,0.9)],"tilted slabs + crater bite"),
 ("center_garden_farmhouse","garden-rows",garden_farmhouse,3500,True,[(0,0.35,1.8,4.8,3.5,3.6)],"shell reuse + garden dressing"),
 ("center_garden_ration_rows","garden-rows",ration_rows,2000,False,[(0,0,0.35,7.6,4.4,0.7)],"ration-garden rows with gaps"),
 ("center_garden_communal_pot_irrigation","garden-rows",communal_pot_irrigation,2000,False,[(0,1.55,0.35,6.4,1.5,0.7),(0,-0.85,0.6,6.2,2.2,1.2)],"communal pot + Millow irrigation reuse"),
 ("center_asha_refuge_shell","asha",asha_refuge,4000,True,[(0,0.35,1.9,5.1,3.6,3.8)],"sanctuary-keeper refuge"),
 ("center_asha_defence_wall_gate","asha",asha_wall_gate,5000,True,[(-3.6,0,1.6,4.6,0.8,3.2),(3.6,0,1.6,4.6,0.8,3.2),(-1.85,0,2.5,1.6,1.7,5.0),(1.85,0,2.5,1.6,1.7,5.0)],"GATE_DOORS special, walk-through"),
 ("center_asha_meal_hall","asha",asha_meal_hall,5000,True,[(0,2.5,1.7,8.2,0.7,3.0),(0,0,0.3,8.2,5.2,0.6)],"shared-meal hall dressing, open front"),
 ("center_asha_sanctuary_grand","asha",asha_sanctuary_grand,4500,True,[(0,0.4,1.2,5.2,4.6,2.4)],"K-SANCT grand; CRYSTAL special; only white crystal"),
 ("center_crater_market_bowl","crater-market",crater_market_bowl,3500,True,[(0,0,0.5,9.4,9.4,1.0)],"crater bowl + stall ledges"),
 ("center_crater_market_stalls","crater-market",crater_market_stalls,3000,False,[(0,0,1.1,8.6,1.7,2.2)],"stall frame reuses west_prop_market_stall language"),
 ("center_crater_market_rift_pocket","crater-market",crater_rift_pocket,2500,False,[(0,0.35,0.6,5.6,5.6,1.2)],"dangerous pocket, red warning flags"),
 ("center_dead_forest_set","wilderness",dead_forest,3000,False,[(0,0,0.9,8.6,8.6,1.8)],"signature dead trees x5"),
 ("center_crater_small","wilderness",crater_small,1500,False,[(0,0,0.4,4.4,4.4,0.8)],"crater S"),
 ("center_crater_medium","wilderness",crater_medium,2500,False,[(0,0,0.45,7.4,7.4,0.9)],"crater M"),
 ("center_crater_large","wilderness",crater_large,4000,True,[(0,0,0.5,11.0,11.0,1.0)],"crater L, enormous"),
 ("center_rift_shard_clusters","wilderness",rift_clusters,2500,False,[(0,0,0.7,7.8,4.2,1.4)],"K-CORR grand skin"),
 ("center_tilted_floating_ruins","wilderness",tilted_floating,4000,True,[(-2.9,0.75,1.8,3.6,1.2,3.4),(0,0,0.3,8.6,5.0,0.6)],"reality distortion, authored floats; no COL on floats"),
 ("center_ancient_battlefield_grand","wilderness",battlefield_grand,4000,True,[(0,0,0.5,9.6,5.6,1.0),(-2.75,2.25,1.3,5.2,0.8,2.6)],"K-RUIN scale-up, shields/spears/banners, non-graphic"),
 ("center_finale_vault_architecture","finale",finale_vault,8000,True,[(0,0,0.35,9.8,13.5,0.7),(-4.6,0,2.2,0.9,12.5,4.4),(4.6,0,2.2,0.9,12.5,4.4)],"abstract rib/vault only, NO body; RIFT_CORE portal"),
 ("center_state_corruption_receded","states",state_receded,3500,True,[(0,0,0.55,8.4,5.6,1.1)],"absorption aftermath, faded shards + shoots"),
 ("center_state_epilogue_memorial_garden","states",state_memorial_garden,3600,False,[(0,0,0.45,8.6,5.8,0.9)],"memorial garden, tended paths, not restored empire"),
 ("center_state_epilogue_quiet_meal","states",state_quiet_meal,3000,False,[(0,0,0.5,7.4,5.0,1.0)],"quiet-meal table reuse"),
 ("center_ground_ash_marble_tile","ground",ground_tile("tex_center_ground_ash_marble_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground: ash-white marble"),
 ("center_ground_crater_ash_tile","ground",ground_tile("tex_center_ground_crater_ash_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground: crater ash"),
 ("center_ground_dead_forest_tile","ground",ground_tile("tex_center_ground_dead_forest_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground: dead-forest floor"),
 ("center_ground_rift_scorched_tile","ground",ground_tile("tex_center_ground_rift_scorched_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground: rift-scorched"),
 ("center_ground_garden_soil_tile","ground",ground_tile("tex_center_ground_garden_soil_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground: garden soil"),
 ("center_ground_memorial_grass_tile","ground",ground_tile("tex_center_ground_memorial_grass_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground: memorial grass/flowers"),
]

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
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',export_apply=True,export_yup=True,use_selection=True)

def main():
    global MAT,EMAT,CMAT,PARTS
    manifest=[]
    for name,subdir,fn,cap,do_lod1,cols,note in MODELS:
        rng.seed(1112+len(name)); clear(); PARTS=[]; MAT,EMAT,CMAT=make_materials(); fn()
        tris0=tri_count([p[0] for p in PARTS]); per=[tri_count([p[0]]) for p in PARTS]
        lod1_copies=[]; tris1=None
        if do_lod1:
            chosen=[i for i,p in enumerate(PARTS) if p[1]==0]; acc=sum(per[i] for i in chosen)
            detail_idx=sorted((i for i,p in enumerate(PARTS) if p[1]==1),key=lambda i:-max(PARTS[i][0].dimensions))
            for i in detail_idx:
                if acc>=0.5*tris0: break
                chosen.append(i); acc+=per[i]
            for i in chosen:
                c=PARTS[i][0].copy(); c.data=PARTS[i][0].data.copy()
                bpy.context.collection.objects.link(c); lod1_copies.append(c)
            tris1=tri_count(lod1_copies)
        specials={}; main_parts=[]
        for obj,detail,special in PARTS:
            if special: specials.setdefault(special,[]).append(obj)
            else: main_parts.append(obj)
        visual=join_objs(main_parts,name)
        special_objs=[join_objs(v,f"{name}_{k}") for k,v in sorted(specials.items())]
        lod1=join_objs(lod1_copies,name+"_LOD1") if lod1_copies else None
        col_objs=[]
        for i,(cx,cy,cz,dx,dy,dz) in enumerate(cols):
            bpy.ops.mesh.primitive_cube_add(location=(cx,cy,cz)); c=bpy.context.object
            c.name=f"COL_{name}" if i==0 else f"COL_{name}_{i}"; c.dimensions=(dx,dy,dz)
            bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
            c.data.materials.append(CMAT); c["collision_proxy"]=True; col_objs.append(c)
        bb=[]
        for o in [visual]+special_objs: bb+=[o.matrix_world@v.co for v in o.data.vertices]
        dims=[round(max(v[i] for v in bb)-min(v[i] for v in bb),2) for i in range(3)]
        zmin=round(min(v.z for v in bb),3)
        d=os.path.join(OUT,subdir); os.makedirs(d,exist_ok=True)
        glb0=os.path.join(d,name+".glb"); export_sel([visual]+special_objs+col_objs,glb0)
        glb1=None
        if lod1:
            glb1=os.path.join(d,name+"_LOD1.glb"); export_sel([lod1]+col_objs,glb1)
        row={"id":name,"path":f"{subdir}/{name}.glb","tris":tris0,"status":"candidate","cap":cap,
             "over_cap":tris0>cap,"dims_m":dims,"z_min":zmin,"specials":sorted(specials.keys()),
             "col_boxes":len(col_objs),"note":note,"bytes":os.path.getsize(glb0),
             "lod1_path":f"{subdir}/{name}_LOD1.glb" if glb1 else None,"lod1_tris":tris1,
             "lod1_ratio":round(tris1/tris0,2) if tris1 else None}
        manifest.append(row); print("MODEL",json.dumps(row))
    with open(os.path.join(OUT,"manifest.json"),"w") as f: json.dump(manifest,f,indent=2)
    print("TOTAL",len(manifest),"over_cap",[r["id"] for r in manifest if r["over_cap"]],
          "rift_gate_tris",[r["tris"] for r in manifest if r["id"].endswith("storm_rift_gate")])
main()
