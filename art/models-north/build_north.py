#!/usr/bin/env python3
"""Eclipsia North Ch7 Frozen Archive + Ch8 Inland Sea (MODELS-WHOLE-GAME s6c).
~27 groups + state variants + 7 ground sets. No characters/enemies/bosses/gods/statues.
Blender headless, procedural. Origin ground centre, metres, Z-up, north atlas 512x256
(64px cells ~64px/m), pixel Nearest. LOD1 = buildings/trees/hero/arena only.
COL_ proxy boxes in every GLB. Candidates, not final.
Reuse (registry, re-skinned ~65% kit language): West/Ch2 house+roof+column kit,
Millow herb racks, west pine -> snow pine, K-RUIN -> snow ruin, K-SANCT dressing,
Ch2 arena ring language. No registry duplicates: all ids north_* new."""
import bpy, json, math, os, random
OUT=os.path.dirname(os.path.abspath(__file__))
ATLAS=os.path.join(OUT,"textures","north_atlas_512.png")
(PALE,PALE_AGED,MINT,MINT_DARK,SLATE,PINE_D,PINE,SNOW,ICE,ICE_DEEP,BLACKICE,CORR,
 WOOD,DWOOD,STONE,DSTONE,CREAM,MINT_CLOTH,AMBER,IRON,GOLD,CRYSTAL,SEA,SAND,
 SHINGLE,MUD,HERB,BLOOM,RED,BARK,THATCH,ROPE)=range(32)
rng=random.Random(77); MAT=EMAT=CMAT=None; PARTS=[]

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
    return mat("north_atlas"),mat("north_atlas_emissive",True),col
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
def torus(name,loc,major,minor,cell,rot=(0,0,0),maj=18,**kw):
    bpy.ops.mesh.primitive_torus_add(major_segments=maj,minor_segments=5,major_radius=major,
        minor_radius=minor,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; return finish(o,cell,**kw)
def _mesh(name,loc,verts,faces,cell,rotz=0.0,**kw):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    o.location=loc; o.rotation_euler.z=rotz
    uv=me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for i,li in enumerate(poly.loop_indices): uv.data[li].uv=((i%2),(i//2)%2)
    return finish(o,cell,**kw)
def prism(name,loc,w,d,h,cell,rotz=0.0,**kw):  # w=x extent,d=y extent; rotz=pi/2 ridge along X
    if abs(abs(rotz)-math.pi/2)<0.01: w,d=d,w
    x,y=w/2,d/2
    v=[(-x,-y,0),(x,-y,0),(0,-y,h),(-x,y,0),(x,y,0),(0,y,h)]
    f=[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4),(0,1,4,3)]
    return _mesh(name,loc,v,f,cell,rotz,**kw)
def frustum(name,loc,w1,w2,d1,d2,h,cell,rotz=0.0,**kw):
    a,b,c,e=w1/2,w2/2,d1/2,d2/2
    v=[(-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(-b,-e,h),(b,-e,h),(b,e,h),(-b,e,h)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    return _mesh(name,loc,v,f,cell,rotz,**kw)

# ---------- shared North kit (West/Ch2 kit re-skinned) ----------
def snow_lumps(cx,cy,z,n,spread,s=0.32):
    for i in range(n):
        sph("snow_lump",(cx+rng.uniform(-spread,spread),cy+rng.uniform(-spread*0.6,spread*0.6),z),
            (s*rng.uniform(0.7,1.3),s*0.8,s*0.42),SNOW,seg=6,rings=4,detail=1)
def icicles(x,y,z,n,span,rotz=0.0):
    ca,sa=math.cos(rotz),math.sin(rotz)
    for i in range(n):
        t=-span/2+span*(i+0.5)/n; L=rng.uniform(0.28,0.62)
        cyl("icicle",(x+t*ca,y+t*sa,z-L/2),0.001,0.055,L,ICE,6,detail=1)
def window_glow(x,y,z,w=0.55,h=0.85,rotz=0.0,frame=MINT_DARK):
    box("win_frame",(x,y,z),(w+0.16,0.1,h+0.16),frame,rot=(0,0,rotz),detail=1)
    box("win_glow",(x,y,z),(w,0.13,h),AMBER,rot=(0,0,rotz),emissive=True,detail=1)
    box("win_mull_v",(x,y,z),(0.05,0.15,h),frame,rot=(0,0,rotz),detail=1)
    box("win_mull_h",(x,y,z),(w,0.15,0.05),frame,rot=(0,0,rotz),detail=1)
    box("win_sill_snow",(x,y-0.03,z-h/2-0.1),(w+0.24,0.18,0.09),SNOW,rot=(0,0,rotz),detail=1)
def door(x,y,z,h=1.9,w=0.95,cell=DWOOD,rotz=0.0,special=None):
    box("door_frame",(x,y,z+h/2),(w+0.24,0.14,h+0.18),STONE,rot=(0,0,rotz))
    box("door",(x,y,z+h/2),(w,0.16,h),cell,rot=(0,0,rotz),special=special)
    box("door_band",(x,y-0.02,z+h*0.72),(w,0.18,0.1),IRON,rot=(0,0,rotz),detail=1)
    sph("door_knob",(x+w*0.34,y-0.12,z+h*0.5),(0.06,0.06,0.06),GOLD,seg=6,rings=4,detail=1)
def gable_roof_snow(x,y,z,w,d,h,cell=SLATE,rotz=0.0,snow=True):
    prism("roof",(x,y,z),w,d,h,cell,rotz=rotz)
    if snow:  # snow blanket: slightly smaller prism riding the slopes + ridge cap
        prism("roof_snow",(x,y,z+h*0.34),w*0.72,d*0.98,h*0.68,SNOW,rotz=rotz,detail=1)
        ca,sa=math.cos(rotz),math.sin(rotz)
        box("ridge_snow",(x,y,z+h+0.03),(0.34,d*0.98,0.12),SNOW,rot=(0,0,rotz),detail=1)
    icicles(x,y-d/2-0.02 if rotz==0 else y,z+0.02,7,w*0.8,rotz)
def chimney(x,y,z,h=1.1):
    box("chimney",(x,y,z+h/2),(0.5,0.5,h),STONE)
    box("chimney_cap",(x,y,z+h+0.07),(0.66,0.66,0.14),SNOW,detail=1)
    box("chimney_hole",(x,y,z+h+0.1),(0.3,0.3,0.1),DSTONE,detail=1)
def column(x,y,h,r=0.2,cell=PALE,broken=False):
    box("col_base",(x,y,0.14),(r*3.2,r*3.2,0.28),PALE_AGED)
    cyl("col_shaft",(x,y,0.28+h/2),r,r*0.85,h,cell,10)
    cyl("col_neck",(x,y,0.28+h+0.07),r*1.25,r*1.25,0.14,MINT,10,detail=1)
    if broken: ico("col_break",(x,y,0.28+h+0.12),(r*1.15,r*1.15,r*0.8),PALE_AGED,detail=1)
    else: box("col_cap",(x,y,0.28+h+0.3),(r*3.4,r*3.4,0.32),PALE_AGED)
    sph("col_snow",(x,y,0.28+h+(0.5 if not broken else 0.22)),(r*1.5,r*1.5,r*0.5),SNOW,seg=6,rings=4,detail=1)
def steps(x,y,w,n,rise=0.2,run=0.4,cell=PALE_AGED,diry=-1,snow=True):
    for i in range(n):
        box("step",(x,y+diry*i*run,rise*(n-i)/2),(w,run+0.06,rise*(n-i)),cell)
        if snow: box("step_snow",(x+rng.uniform(-w/4,w/4),y+diry*i*run,rise*(n-i)+0.03),
                     (w*0.55,run*0.8,0.06),SNOW,detail=1)
def rubble(cx,cy,n,spread,cell=STONE,z=0.0,snow=True):
    for i in range(n):
        x=cx+rng.uniform(-spread,spread); y=cy+rng.uniform(-spread*0.7,spread*0.7)
        s=rng.uniform(0.14,0.44)
        ico("rubble",(x,y,z+s*0.45),(s,s*rng.uniform(0.6,1),s*0.65),cell,
            rot=(rng.uniform(0,3),rng.uniform(0,3),rng.uniform(0,3)),detail=1 if s<0.26 else 0)
        if snow and i%2==0: sph("rubble_snow",(x,y,z+s*0.95),(s*0.8,s*0.7,s*0.3),SNOW,seg=6,rings=4,detail=1)
def mint_lamp(x,y,z=0.0,h=2.2):
    cyl("lamp_post",(x,y,z+h/2),0.06,0.045,h,MINT_DARK,7)
    box("lamp_head",(x,y,z+h+0.16),(0.26,0.26,0.34),AMBER,emissive=True,detail=1)
    cyl("lamp_cap",(x,y,z+h+0.42),0.24,0.03,0.18,MINT_DARK,4,detail=1)
    sph("lamp_snow",(x,y,z+h+0.52),(0.16,0.16,0.07),SNOW,seg=6,rings=4,detail=1)
    box("lamp_base",(x,y,z+0.14),(0.34,0.34,0.28),STONE,detail=1)
def mint_banner(x,y,z,h=1.5,w=0.62,rotz=0.0):
    cyl("banner_pole",(x,y,z+h/2+0.3),0.035,0.035,h+0.6,DWOOD,6,detail=1)
    box("banner_cloth",(x,y,z+h/2+0.25),(w,0.05,h),MINT_CLOTH,rot=(0,0,rotz),detail=1)
    box("banner_trim",(x,y-0.01,z+0.32),(w,0.06,0.14),CREAM,rot=(0,0,rotz),detail=1)
    cyl("banner_finial",(x,y,z+h+0.68),0.001,0.07,0.18,GOLD,6,detail=1)
def crate(x,y,z,s,rz=0.0,cell=WOOD,snow=True):
    box("crate",(x,y,z),(s,s,s),cell,rot=(0,0,rz),detail=1)
    box("crate_band",(x,y,z+s/2-0.05),(s+0.04,s+0.04,0.09),DWOOD,rot=(0,0,rz),detail=1)
    if snow: box("crate_snow",(x,y,z+s/2+0.04),(s*0.92,s*0.92,0.08),SNOW,rot=(0,0,rz),detail=1)
def barrel(x,y,cell=WOOD):
    cyl("barrel",(x,y,0.42),0.3,0.27,0.84,cell,9,detail=1)
    cyl("barrel_band",(x,y,0.68),0.315,0.315,0.05,IRON,9,detail=1)
    cyl("barrel_snow",(x,y,0.88),0.27,0.27,0.07,SNOW,9,detail=1)
def pine(x,y,s=1.0,snow_amt=1.0,tiers=5,detail_core=True):
    """Snow-laden pine: tapered trunk, drooping cone tiers, snow shelf on each tier."""
    cyl("pine_trunk",(x,y,0.9*s),0.17*s,0.1*s,1.8*s,BARK,8)
    for i in range(3):
        a=i*2.1+0.5
        cyl("pine_root",(x+math.cos(a)*0.3*s,y+math.sin(a)*0.3*s,0.12*s),0.09*s,0.03*s,0.55*s,BARK,6,
            rot=(math.sin(a)*1.1,-math.cos(a)*1.1,0),detail=1)
    base_z=1.15*s; tier_h=0.95*s
    for i in range(tiers):
        t=i/max(tiers-1,1); r=(1.55-1.05*t)*s; z=base_z+i*tier_h*0.72
        cyl("pine_tier",(x,y,z+tier_h/2),r,r*0.18,tier_h,PINE_D if i%2 else PINE,11,
            detail=0 if (detail_core and i%2==0) else 1)
        if snow_amt>0:
            cyl("pine_snow",(x,y,z+tier_h*0.5),r*(0.68+0.14*((i*37)%3)/2)*snow_amt,r*0.44,tier_h*0.22,SNOW,11,detail=1)
    cyl("pine_tip",(x,y,base_z+tiers*tier_h*0.72+0.35*s),0.3*s,0.01,0.8*s,PINE_D,8)
    sph("pine_tip_snow",(x,y,base_z+tiers*tier_h*0.72+0.55*s),(0.2*s,0.2*s,0.16*s),SNOW,seg=6,rings=4,detail=1)
    snow_lumps(x,y,0.1,3,0.8*s,0.4*s)
def rock(x,y,s,cell=STONE,snow=True):
    ico("rock",(x,y,s*0.5),(s,s*rng.uniform(0.7,1),s*0.75),cell,
        rot=(rng.uniform(0,3),rng.uniform(0,3),rng.uniform(0,3)))
    if snow: sph("rock_snow",(x,y,s*1.08),(s*0.72,s*0.6,s*0.28),SNOW,seg=6,rings=4,detail=1)
def house_shell(w,d,h,wall=PALE,roof=SLATE,trim=MINT,windows=2,chim=True,porch=False):
    box("house_body",(0,0,h/2),(w,d,h),wall)
    box("house_plinth",(0,0,0.28),(w+0.24,d+0.24,0.56),STONE,detail=1)
    box("house_cornice",(0,0,h+0.07),(w+0.3,d+0.3,0.16),trim,detail=1)
    for sx in (-1,1):
        box("corner_trim",(sx*(w/2-0.02),-d/2+0.02,h/2),(0.2,0.2,h),trim,detail=1)
        box("corner_trim_b",(sx*(w/2-0.02),d/2-0.02,h/2),(0.2,0.2,h),trim,detail=1)
    gable_roof_snow(0,0,h+0.14,w+0.7,d+0.7,h*0.52,roof,rotz=math.pi/2)
    door(-w*0.24,-d/2-0.03,0.12)
    steps(-w*0.24,-d/2-0.35,1.3,2,0.09,0.32,STONE)
    for i in range(windows):
        wx=w*0.08+i*(w*0.34)
        window_glow(wx,-d/2-0.03,h*0.58)
        if h>3.4: window_glow(wx-w*0.32,-d/2-0.03,h*0.82,0.45,0.65)
    window_glow(w/2+0.03,0,h*0.58,0.5,0.75,rotz=math.pi/2)
    window_glow(-w/2-0.03,0.4,h*0.58,0.5,0.75,rotz=math.pi/2)
    if chim: chimney(w*0.3,0.3,h+h*0.34,1.15)
    if porch:
        for sx in (-1,1): cyl("porch_post",(sx*1.0,-d/2-0.95,1.05),0.07,0.07,2.1,DWOOD,7)
        prism("porch_roof",(0,-d/2-0.55,2.12),2.5,1.35,0.55,roof,rotz=math.pi/2)
        prism("porch_snow",(0,-d/2-0.55,2.34),1.8,1.3,0.36,SNOW,rotz=math.pi/2,detail=1)
        box("porch_deck",(0,-d/2-0.55,0.14),(2.4,1.3,0.28),WOOD,detail=1)
    mint_banner(w/2-0.35,-d/2-0.28,0.9,1.35,0.55)
    snow_lumps(0,-d/2-0.4,0.12,4,w*0.42,0.42)
def black_ice_shard(x,y,z,h,r=0.22,tilt=0.18):
    cyl("black_shard",(x,y,z+h/2),r,0.01,h,BLACKICE,6,rot=(rng.uniform(-tilt,tilt),rng.uniform(-tilt,tilt),0))
    cyl("black_shard_core",(x,y,z+h*0.32),r*0.45,0.01,h*0.6,CORR,5,emissive=True,detail=1)

# ================= LIRATHEN (6) =================
def n_archive_tower():
    # frozen-lake plinth island
    cyl("lake_plinth",(0,0,0.3),5.6,6.1,0.6,ICE,20)
    cyl("plinth_rim",(0,0,0.66),5.35,5.35,0.14,PALE_AGED,20,detail=1)
    torus("plinth_mint_ring",(0,0,0.72),4.85,0.07,MINT,maj=28,detail=1)
    for i in range(10):  # ice shards around base
        a=i*math.pi/5+0.3; cyl("base_ice",(math.cos(a)*5.9,math.sin(a)*5.9,0.45),
            0.34,0.02,rng.uniform(0.7,1.3),ICE,6,rot=(rng.uniform(-.2,.2),rng.uniform(-.2,.2),0),detail=1)
    steps(0,-5.15,2.4,3,0.22,0.45,PALE_AGED,diry=-1)
    # wings (lower, flanking)
    for sx in (-1,1):
        box("wing_body",(sx*3.55,0.55,2.15),(3.3,3.6,3.1),PALE)
        box("wing_plinth",(sx*3.55,0.55,0.85),(3.55,3.85,0.5),STONE,detail=1)
        box("wing_cornice",(sx*3.55,0.55,3.78),(3.6,3.9,0.18),MINT,detail=1)
        gable_roof_snow(sx*3.55,0.55,3.86,4.0,4.2,1.55,SLATE,rotz=math.pi/2)
        for i in range(3):
            window_glow(sx*3.55-1.05+i*1.05,-1.28,2.5,0.5,1.15)
            window_glow(sx*3.55-1.05+i*1.05,-1.28,1.25,0.42,0.7)
        for cx in (-1.35,1.35): column(sx*3.55+cx,-1.55,2.6,0.15,PALE)
        mint_banner(sx*5.05,-1.5,1.4,1.7,0.6)
        icicles(sx*3.55,-1.42,3.8,8,3.2)
    # central tower: tapered stack
    frustum("tower_base",(0,0.7,0.6),4.4,3.9,4.0,3.6,2.2,PALE_AGED)
    frustum("tower_mid",(0,0.7,2.8),3.9,3.3,3.6,3.1,3.4,PALE)
    frustum("tower_top",(0,0.7,6.2),3.3,2.7,3.1,2.6,2.8,PALE)
    for z,w in ((2.8,4.15),(6.2,3.55),(9.0,2.95)):
        box("tower_band",(0,0.7,z),(w,w-0.35,0.24),MINT,detail=1)
        box("tower_band_snow",(0,0.7,z+0.15),(w*0.94,w*0.86,0.07),SNOW,detail=1)
    # buttresses front corners
    for sx in (-1,1):
        frustum("buttress",(sx*1.95,-0.75,0.6),0.85,0.5,1.15,0.7,4.6,PALE_AGED)
        sph("buttress_snow",(sx*1.95,-0.75,5.3),(0.34,0.4,0.16),SNOW,seg=6,rings=4,detail=1)
        column(sx*1.35,-1.35,3.1,0.17,PALE)
    # grand arched memory window (mint glow, NOT crystal white)
    box("grand_win_frame",(0,-1.02,5.6),(1.5,0.18,3.6),MINT_DARK)
    box("grand_win_glow",(0,-1.06,5.6),(1.24,0.2,3.34),MINT_CLOTH,emissive=True)
    cyl("grand_win_arch",(0,-1.06,7.42),0.62,0.62,0.2,MINT_CLOTH,12,rot=(math.pi/2,0,0),emissive=True)
    for i in range(3): box("grand_win_mull",(-0.42+i*0.42,-1.18,5.6),(0.06,0.06,3.3),MINT_DARK,detail=1)
    box("grand_win_sill",(0,-1.15,3.72),(1.8,0.3,0.16),PALE_AGED,detail=1)
    sph("grand_win_snow",(0,-1.15,3.86),(0.8,0.16,0.09),SNOW,seg=6,rings=4,detail=1)
    for sx in (-1,1):
        for z in (3.9,6.9): window_glow(sx*1.28,-0.98,z,0.44,0.95)
        window_glow(sx*1.62,0.7,7.6,0.44,0.85,rotz=math.pi/2)
    door(0,-1.32,0.62,h=2.3,w=1.25,cell=MINT_DARK,special="DOOR")
    box("door_arch_trim",(0,-1.36,3.12),(1.75,0.16,0.3),GOLD,detail=1)
    steps(0,-1.85,2.2,2,0.16,0.4,PALE_AGED)
    mint_lamp(-2.5,-2.6,0.62,2.0); mint_lamp(2.5,-2.6,0.62,2.0)
    # belfry-less crown: open memory ring + spire (no bell/god imagery)
    for i in range(6):
        a=i*math.pi/3; column(math.cos(a)*1.05,0.7+math.sin(a)*1.05,1.5,0.11,PALE)
        for _k in range(1,6): PARTS[-_k][0].location.z+=9.0
    torus("memory_ring",(0,0.7,10.95),1.18,0.09,GOLD,maj=24)
    torus("memory_ring2",(0,0.7,11.25),0.82,0.06,MINT,maj=20,rot=(0.5,0.3,0),detail=1)
    cyl("spire",(0,0.7,12.05),0.95,0.02,2.1,SLATE,10)
    cyl("spire_snow",(0,0.7,12.55),0.52,0.02,1.15,SNOW,10,detail=1)
    cyl("spire_finial",(0,0.7,13.35),0.001,0.09,0.55,GOLD,6,detail=1)
    icicles(0,-0.75,9.0,7,2.6)
    snow_lumps(0,-3.4,0.78,5,2.6,0.4)
def n_pale_house_a(): house_shell(4.4,3.6,3.3,PALE,SLATE,MINT,2,porch=True); crate(2.7,-1.6,0.3,0.6,0.2); barrel(-2.75,-1.5)
def n_pale_house_b():
    house_shell(3.6,3.2,4.4,PALE_AGED,SLATE,MINT_DARK,2)
    box("annex",(2.35,0.5,1.1),(1.5,2.2,2.2),PALE)
    gable_roof_snow(2.35,0.5,2.2,1.9,2.6,0.8,SLATE,rotz=math.pi/2)
    window_glow(2.35,-0.63,1.35,0.45,0.7)
    for i in range(4): box("firewood",(-2.35,-0.8+i*0.42,0.32),(0.85,0.34,0.3),WOOD,detail=1)
    box("firewood_snow",(-2.35,-0.15,0.56),(0.95,1.7,0.1),SNOW,detail=1)
def n_frozen_plaza():
    cyl("plaza_ice",(0,0,0.14),4.6,4.85,0.28,ICE,22)
    cyl("plaza_inner",(0,0,0.3),3.1,3.1,0.06,ICE_DEEP,22,detail=1)
    torus("plaza_mint_ring",(0,0,0.34),3.85,0.06,MINT,maj=30,detail=1)
    torus("plaza_gold_ring",(0,0,0.34),1.55,0.05,GOLD,maj=24,detail=1)
    for i in range(4):  # ice paths out
        a=i*math.pi/2+math.pi/4
        box("ice_path",(math.cos(a)*5.6,math.sin(a)*5.6,0.1),(2.6,1.25,0.2),ICE,rot=(0,0,a))
        box("path_edge",(math.cos(a)*5.6-math.sin(a)*0.68,math.sin(a)*5.6+math.cos(a)*0.68,0.2),
            (2.6,0.14,0.22),PALE_AGED,rot=(0,0,a),detail=1)
    for i in range(8):  # radial crack inlays (dark ice strips)
        a=i*math.pi/4+0.2
        box("ice_crack",(math.cos(a)*2.5,math.sin(a)*2.5,0.35),(2.2,0.09,0.03),ICE_DEEP,rot=(0,0,a),detail=1)
    # central frozen fountain / memory basin (dry-frozen state)
    cyl("basin",(0,0,0.62),1.25,1.45,0.7,PALE_AGED,14)
    cyl("basin_ice",(0,0,0.99),1.12,1.12,0.08,ICE,14,detail=1)
    cyl("basin_pillar",(0,0,1.55),0.2,0.13,1.15,PALE,9)
    sph("basin_ice_bloom",(0,0,2.3),(0.52,0.52,0.42),ICE,seg=7,rings=5)
    for i in range(6):
        a=i*math.pi/3; cyl("basin_icicle",(math.cos(a)*0.45,math.sin(a)*0.45,1.85),
            0.001,0.07,0.55,ICE,6,detail=1)
    for i in range(4):
        a=i*math.pi/2+0.4; mint_lamp(math.cos(a)*4.15,math.sin(a)*4.15,0.28,2.1)
        box("plaza_bench",(math.cos(a+0.5)*3.6,math.sin(a+0.5)*3.6,0.52),(1.5,0.45,0.14),WOOD,
            rot=(0,0,a+0.5+math.pi/2),detail=1)
        box("bench_snow",(math.cos(a+0.5)*3.6,math.sin(a+0.5)*3.6,0.63),(1.4,0.4,0.07),SNOW,
            rot=(0,0,a+0.5+math.pi/2),detail=1)
    snow_lumps(0,0,0.36,6,4.0,0.45)
def n_memory_hall():
    box("hall_body",(0,0.4,2.0),(7.2,3.8,4.0),PALE)
    box("hall_plinth",(0,0.4,0.3),(7.5,4.1,0.6),STONE,detail=1)
    box("hall_cornice",(0,0.4,4.08),(7.6,4.2,0.2),MINT,detail=1)
    gable_roof_snow(0,0.4,4.16,7.9,4.7,1.9,SLATE,rotz=math.pi/2)
    for i in range(5): column(-3.0+i*1.5,-1.95,3.0,0.17,PALE)
    box("portico_beam",(0,-1.95,3.85),(7.0,0.5,0.35),PALE_AGED)
    prism("pediment",(0,-1.95,4.02),7.0,0.55,0.95,PALE,rotz=math.pi/2)
    sph("pediment_snow",(0,-1.95,4.85),(1.6,0.3,0.16),SNOW,seg=6,rings=4,detail=1)
    door(0,-1.53,0.15,h=2.4,w=1.3,cell=MINT_DARK,special="DOOR")
    for sx in (-1,1):
        window_glow(sx*2.2,-1.53,2.3,0.65,1.5); window_glow(sx*3.15,-1.53,2.3,0.5,1.1)
        mint_banner(sx*3.55,-2.15,0.7,1.9,0.65)
        mint_lamp(sx*1.6,-2.7,0,2.1)
    steps(0,-2.45,3.2,3,0.14,0.42,PALE_AGED)
    chimney(-2.6,0.9,5.1,1.0); chimney(2.6,0.9,5.1,1.0)
    snow_lumps(0,-2.9,0.1,5,3.2,0.45)
def n_black_ice_slabs():
    box("vault_base",(0,0,0.22),(5.6,3.4,0.44),DSTONE)
    box("vault_base_snow",(0,1.45,0.5),(5.4,0.5,0.12),SNOW,detail=1)
    for i,x in enumerate((-1.85,0,1.85)):  # preservation slabs, tilted, contents abstract glow
        box("slab_frame",(x,0,1.55),(1.45,0.5,2.5),STONE,rot=(-0.1,0,0))
        box("black_slab",(x,-0.18,1.58),(1.18,0.34,2.22),BLACKICE,rot=(-0.1,0,0))
        box("slab_glow_seam",(x,-0.37,1.58),(0.1,0.05,1.9),CORR,emissive=True,detail=1)
        box("slab_glow_cross",(x,-0.37,2.05),(0.7,0.05,0.09),CORR,emissive=True,detail=1)
        sph("slab_frost",(x,-0.3,2.62),(0.55,0.22,0.18),ICE,seg=6,rings=4,detail=1)
        icicles(x,-0.42,2.75,5,1.1)
        box("slab_plaque",(x,-0.62,0.62),(0.8,0.08,0.4),PALE_AGED,rot=(-0.35,0,0),detail=1)
    for x in (-2.9,-0.95,0.95,2.9): black_ice_shard(x,-1.35,0.1,rng.uniform(0.7,1.25),0.2)
    box("vault_rail",(0,-1.75,0.85),(5.8,0.07,0.07),IRON,detail=1)
    for x in (-2.8,-1.4,0,1.4,2.8): cyl("rail_post",(x,-1.75,0.45),0.04,0.04,0.9,IRON,6,detail=1)
    snow_lumps(0,-1.2,0.12,4,2.6,0.4)

# ================= PALEWOOD (4) =================
def n_pine_village_shell():
    house_shell(4.8,3.8,3.0,CREAM,THATCH,MINT_DARK,2,porch=True)
    pine(-3.6,1.2,0.85,1.0,5); pine(3.7,1.5,0.7,1.0,5)
    for i in range(5): box("log_pile",(3.1,-1.2,0.22+i*0.0),(1.1,0.3,0.3),BARK,detail=1) if i==0 else None
    for i in range(3):
        cyl("log",(3.15,-1.5+i*0.34,0.2),0.16,0.16,1.15,BARK,7,rot=(0,math.pi/2,0),detail=1)
        cyl("log2",(3.15,-1.33+i*0.34,0.48),0.15,0.15,1.05,WOOD,7,rot=(0,math.pi/2,0),detail=1)
    box("log_snow",(3.15,-1.16,0.7),(1.15,1.0,0.1),SNOW,detail=1)
def n_healer_dressing():
    # dressing set for shell: herb table, mortar, drying bundles, mint cloth, lanterns
    box("table_top",(0,0,0.92),(2.6,1.0,0.12),WOOD)
    for sx in (-1,1):
        for sy in (-1,1): box("table_leg",(sx*1.15,sy*0.4,0.45),(0.11,0.11,0.9),DWOOD,detail=1)
    box("table_cloth",(-0.5,0,1.0),(1.3,0.9,0.05),MINT_CLOTH,detail=1)
    cyl("mortar",(0.75,0.15,1.12),0.24,0.3,0.26,STONE,9,detail=1)
    sph("mortar_herb",(0.75,0.15,1.27),(0.2,0.2,0.08),HERB,seg=6,rings=4,detail=1)
    for i in range(4):
        cyl("jar",(-1.0+i*0.42,-0.28,1.16),0.11,0.13,0.34,MINT if i%2 else CREAM,8,detail=1)
        cyl("jar_lid",(-1.0+i*0.42,-0.28,1.36),0.12,0.12,0.06,DWOOD,8,detail=1)
    for sx in (-1,1):
        box("drying_post",(sx*1.9,0.75,1.05),(0.09,0.09,2.1),DWOOD)
        mint_lamp(sx*2.35,-0.65,0,1.9)
    cyl("drying_rail",(0,0.75,1.95),0.035,0.035,3.9,WOOD,6,rot=(0,math.pi/2,0),detail=1)
    for i in range(6):
        x=-1.55+i*0.62
        cyl("herb_bundle",(x,0.75,1.62),0.14,0.03,0.55,HERB if i%2 else PINE,6,detail=1)
        sph("bundle_snow",(x,0.75,1.93),(0.11,0.11,0.06),SNOW,seg=5,rings=3,detail=1)
    crate(-2.2,0.55,0.3,0.6,0.15); barrel(2.25,0.6)
    box("sign_board",(0,-1.15,1.25),(1.15,0.07,0.55),WOOD,detail=1)
    box("sign_mint_cross_v",(0,-1.2,1.25),(0.14,0.05,0.42),MINT_CLOTH,detail=1)
    box("sign_mint_cross_h",(0,-1.2,1.25),(0.42,0.05,0.14),MINT_CLOTH,detail=1)
    for sx in (-1,1): box("sign_post",(sx*0.48,-1.15,0.6),(0.09,0.09,1.2),DWOOD,detail=1)
    snow_lumps(0,0,0.08,4,2.2,0.38)
def n_herb_drying_snow():  # Millow herb racks re-skinned North
    for rx in (-1.6,0,1.6):
        for sx in (-1,1):
            box("rack_post",(rx+sx*0.68,0,0.9),(0.1,0.1,1.8),DWOOD)
            box("rack_foot",(rx+sx*0.68,0,0.06),(0.15,0.75,0.12),DWOOD,detail=1)
        prism("rack_snow_roof",(rx,0,1.86),1.7,0.85,0.34,SNOW,rotz=math.pi/2,detail=1)
        for z in (0.6,1.12,1.6):
            cyl("rack_rail",(rx,0,z),0.035,0.035,1.45,WOOD,6,rot=(0,math.pi/2,0),detail=1)
            for i in range(4):
                x=rx-0.5+i*0.34
                cyl("herb_bundle",(x,0,z-0.21),0.13,0.03,0.42,HERB if i%2 else MINT_CLOTH,6,detail=1)
        icicles(rx,-0.45,1.9,4,1.3)
    crate(-2.65,0.5,0.28,0.56,0.2); barrel(2.7,0.45)
    snow_lumps(0,-0.6,0.1,5,2.6,0.42)
def n_snow_pine(): pine(0,0,1.25,1.0,6); pine(1.9,0.9,0.62,1.0,5); rock(-1.7,-0.5,0.55)

# ================= EXILE'S REST (3) =================
def n_exile_shelter():
    box("shelter_body",(0,0.3,1.15),(3.4,2.6,2.3),DWOOD)
    for i in range(6): box("plank_patch",(-1.45+i*0.58,-1.02,1.15),(0.5,0.06,2.2),
                           WOOD if i%2 else BARK,detail=1)
    prism("shelter_roof",(0,0.3,2.3),4.1,3.3,1.25,THATCH,rotz=math.pi/2)
    prism("shelter_roof_snow",(0,0.3,2.78),3.0,3.2,0.82,SNOW,rotz=math.pi/2,detail=1)
    box("lean_to",(2.25,0.3,0.95),(1.15,2.4,1.9),WOOD)
    box("lean_roof",(2.35,0.3,2.0),(1.5,2.7,0.12),DWOOD,rot=(0,-0.28,0),detail=1)
    box("lean_snow",(2.42,0.3,2.12),(1.35,2.55,0.09),SNOW,rot=(0,-0.28,0),detail=1)
    door(-0.75,-1.03,0.05,h=1.75,w=0.85,cell=BARK)
    window_glow(0.85,-1.03,1.45,0.45,0.6,frame=DWOOD)
    box("window_boards",(0.85,-1.1,1.45),(0.62,0.05,0.14),DWOOD,rot=(0,0,0.5),detail=1)
    chimney(1.15,0.8,3.15,0.9)
    # fire pit + logs + crate seat (no figures)
    cyl("fire_ring",(-1.9,-1.9,0.14),0.55,0.65,0.28,DSTONE,9)
    cyl("fire_ash",(-1.9,-1.9,0.3),0.42,0.42,0.06,MUD,9,detail=1)
    for i in range(3):
        cyl("fire_log",(-1.9,-1.9,0.38),0.07,0.07,0.75,BARK,6,rot=(math.pi/2,0,i*1.05),detail=1)
    sph("ember",(-1.9,-1.9,0.42),(0.2,0.2,0.12),AMBER,seg=6,rings=4,emissive=True,detail=1)
    crate(-2.85,-1.75,0.27,0.54,0.3); barrel(2.9,-1.3)
    icicles(0,-1.42,2.35,8,3.4); snow_lumps(0,-1.5,0.1,5,2.4,0.45)
def n_palisade_watch():
    for i in range(13):
        x=-3.6+i*0.6; h=2.5+((i*37)%5)*0.14
        cyl("palisade_log",(x,0.9,h/2),0.17,0.13,h,BARK,7)
        cyl("palisade_tip",(x,0.9,h+0.22),0.13,0.01,0.45,DWOOD,7,detail=1)
        sph("palisade_snow",(x,0.9,h+0.08),(0.15,0.15,0.07),SNOW,seg=5,rings=3,detail=1)
    for z in (0.8,1.9):
        cyl("palisade_rail",(0,0.68,z),0.07,0.07,7.4,DWOOD,6,rot=(0,math.pi/2,0),detail=1)
    # watch platform on 4 legs + ladder + roof
    for sx in (-1,1):
        for sy in (-1,1): cyl("watch_leg",(2.6+sx*0.75,-0.9+sy*0.65,1.7),0.11,0.09,3.4,DWOOD,7)
    box("watch_deck",(2.6,-0.9,3.48),(2.0,1.7,0.16),WOOD)
    for sx in (-1,1): box("watch_rail",(2.6+sx*0.92,-0.9,4.0),(0.08,1.7,0.08),DWOOD,detail=1)
    box("watch_rail_f",(2.6,-1.68,4.0),(1.9,0.08,0.08),DWOOD,detail=1)
    for sx in (-1,1):
        for sy in (-1,1): box("watch_post",(2.6+sx*0.85,-0.9+sy*0.7,4.35),(0.1,0.1,1.7),DWOOD,detail=1)
    prism("watch_roof",(2.6,-0.9,5.2),2.4,2.1,0.8,THATCH,rotz=math.pi/2)
    prism("watch_roof_snow",(2.6,-0.9,5.52),1.7,2.0,0.52,SNOW,rotz=math.pi/2,detail=1)
    mint_lamp(2.6,-1.55,3.56,1.1)
    for i in range(7): box("ladder_rung",(1.55,-1.35,0.45+i*0.48),(0.55,0.07,0.07),WOOD,detail=1)
    for sx in (-1,1): box("ladder_rail",(1.55+sx*0.3,-1.35,1.85),(0.07,0.07,3.4),DWOOD,detail=1)
    crate(-2.6,-0.5,0.3,0.6,0.1); crate(-2.55,-0.45,0.9,0.5,-0.15)
    snow_lumps(0,0.2,0.1,6,3.4,0.45)
def n_cordon_dressing():
    # distrust cordon: rope line, red danger flags (danger law), warning boards, spikes
    for i,x in enumerate((-3.0,-1.5,0,1.5,3.0)):
        cyl("cordon_post",(x,0,0.65),0.06,0.05,1.3,DWOOD,6)
        sph("post_snow",(x,0,1.34),(0.1,0.1,0.06),SNOW,seg=5,rings=3,detail=1)
        if i<4:
            cyl("cordon_rope",(x+0.75,0,1.12),0.03,0.03,1.55,ROPE,5,rot=(0,math.pi/2-0.12,0),detail=1)
            box("danger_flag",(x+0.75,0.02,0.88),(0.42,0.04,0.34),RED,detail=1)
            box("danger_flag_tip",(x+0.75,0.02,0.66),(0.2,0.04,0.12),RED,rot=(0,0,0.6),detail=1)
    for x in (-2.25,2.25):
        box("warn_board",(x,-0.55,0.95),(0.95,0.07,0.62),WOOD,rot=(-0.12,0,0))
        box("warn_stripe",(x,-0.6,1.05),(0.8,0.05,0.16),RED,rot=(-0.12,0,0),detail=1)
        box("warn_stripe2",(x,-0.6,0.8),(0.8,0.05,0.12),CREAM,rot=(-0.12,0,0),detail=1)
        for sx in (-1,1): box("warn_leg",(x+sx*0.36,-0.5,0.42),(0.08,0.08,0.9),DWOOD,detail=1)
        box("warn_snow",(x,-0.55,1.32),(0.95,0.14,0.08),SNOW,detail=1)
    for i in range(7):
        x=-2.7+i*0.9
        cyl("cordon_spike",(x,0.75,0.42),0.09,0.01,0.95,DWOOD,6,rot=(0.5,0,0),detail=1)
    crate(3.55,-0.7,0.28,0.56,0.25); barrel(-3.6,-0.65)
    snow_lumps(0,0.3,0.08,6,3.2,0.42)

# ================= TIDEWATCH / INLAND SEA (7+boats) =================
def n_shore_house():
    house_shell(4.2,3.4,3.1,CREAM,SLATE,MINT_DARK,2,porch=True)
    for i in range(3):  # stilts / raised shore footing stones
        rock(-1.8+i*1.8,2.05,0.5,STONE)
    # fishing dressing: net frame, crates, barrels, rope coil
    for sx in (-1,1): box("net_post",(3.15+sx*0.8,-0.9,1.0),(0.09,0.09,2.0),DWOOD,detail=1)
    cyl("net_rail",(3.15,-0.9,1.92),0.035,0.035,1.7,WOOD,6,rot=(0,math.pi/2,0),detail=1)
    box("net_cloth",(3.15,-0.9,1.35),(1.45,0.04,1.05),MINT_CLOTH,detail=1)
    for i in range(4): box("net_line",(2.6+i*0.37,-0.93,1.35),(0.03,0.03,1.05),ROPE,detail=1)
    torus("rope_coil",(-2.85,-1.7,0.14),0.34,0.09,ROPE,maj=12,detail=1)
    crate(-2.9,-0.7,0.3,0.6,0.2); barrel(-2.85,0.15)
def n_dock_jetty():
    # plank deck on piles over water edge, posts, lanterns, crates, mooring bollards
    box("dock_water",(0,1.9,0.04),(7.6,3.4,0.08),SEA)
    for i in range(11):
        box("dock_plank",(-3.3+i*0.66,0,0.78),(0.6,2.5,0.14),WOOD if i%2 else DWOOD)
    box("dock_beam_f",(0,-1.18,0.66),(7.4,0.18,0.2),DWOOD,detail=1)
    box("dock_beam_b",(0,1.18,0.66),(7.4,0.18,0.2),DWOOD,detail=1)
    box("dock_snow_strip",(0,-0.85,0.89),(7.2,0.55,0.07),SNOW,detail=1)
    for x in (-3.3,-1.65,0,1.65,3.3):
        for y in (-1.05,1.05):
            cyl("dock_pile",(x,y,0.35),0.13,0.11,1.5,BARK,7)
            cyl("pile_ice_ring",(x,y,0.16),0.24,0.28,0.14,ICE,8,detail=1)
    for x in (-3.0,-1.0,1.0,3.0):
        cyl("bollard",(x,1.0,1.05),0.11,0.13,0.45,IRON,8,detail=1)
        torus("bollard_rope",(x,1.0,1.16),0.15,0.04,ROPE,maj=10,detail=1)
    mint_lamp(-3.45,-1.0,0.85,1.9); mint_lamp(3.45,-1.0,0.85,1.9)
    crate(-2.2,-0.55,1.16,0.62,0.12,snow=True); crate(-1.5,-0.6,1.12,0.54,-0.1)
    barrel(2.35,-0.6); barrel(2.95,-0.45)
    # gangplank down to shore
    box("gangplank",(-4.15,0,0.42),(1.7,0.85,0.1),WOOD,rot=(0,0.42,0))
    for i in range(4): box("gang_cleat",(-4.7+i*0.38,0,0.28+i*0.16),(0.1,0.8,0.07),DWOOD,detail=1)
def boat(hull_cell=WOOD,sail=True,broken=False):
    # hull: tapered frustum-ish custom mesh
    v=[(-1.9,-0.62,0.55),(-1.9,0.62,0.55),(1.35,-0.72,0.62),(1.35,0.72,0.62),
       (-1.45,-0.34,0.02),(-1.45,0.34,0.02),(0.95,-0.4,0.05),(0.95,0.4,0.05),
       (2.25,0,0.95),(1.9,0,0.3)]
    f=[(0,2,6,4),(1,5,7,3),(4,6,7,5),(0,1,3,2),(2,8,9,6),(3,7,9,8),(0,4,5,1)]
    _mesh("boat_hull",(0,0,0.12),v,f,hull_cell)
    box("boat_gunwale_l",( -0.25,-0.68,0.78),(3.4,0.12,0.12),DWOOD,detail=1)
    box("boat_gunwale_r",(-0.25,0.68,0.78),(3.4,0.12,0.12),DWOOD,detail=1)
    box("boat_deck",(-0.3,0,0.5),(3.1,1.15,0.08),WOOD,detail=1)
    for x in (-1.35,-0.35,0.65): box("boat_bench",(x,0,0.64),(0.34,1.1,0.09),DWOOD,detail=1)
    box("boat_snow",(-1.15,0,0.6),(1.15,1.0,0.09),SNOW,detail=1)
    cyl("boat_mast",(0.35,0,2.05),0.06,0.045,2.9,DWOOD,7)
    cyl("boat_boom",( -0.35,0,1.15),0.04,0.04,1.9,DWOOD,6,rot=(0,math.pi/2,0),detail=1)
    if sail and not broken:
        # furled sail bundle along boom + small mint pennant (no navy)
        cyl("furled_sail",(-0.35,0,1.3),0.13,0.1,1.75,CREAM,7,rot=(0,math.pi/2,0),detail=1)
        box("pennant",(0.62,0,3.38),(0.55,0.04,0.2),MINT_CLOTH,detail=1)
    if broken:
        box("broken_plank",(1.15,-0.75,0.35),(1.3,0.3,0.08),WOOD,rot=(0.3,0.2,0.7),detail=1)
        box("hull_patch",(-0.9,-0.66,0.42),(0.9,0.06,0.5),BARK,rot=(0,0,0.12),detail=1)
        cyl("mast_fallen",(0.2,1.05,0.22),0.05,0.04,2.6,DWOOD,6,rot=(math.pi/2,0,0.35),detail=1)
    torus("boat_rope",(-1.55,0.25,0.8),0.22,0.06,ROPE,maj=10,detail=1)
    crate(1.05,0.32,0.95,0.44,0.2)
    # beached supports + shore snow/sand mound
    for x in (-1.2,0.9): box("boat_prop",(x,-0.72,0.3),(0.12,0.12,0.65),DWOOD,rot=(0.4,0,0),detail=1)
    sph("shore_mound",(0,0,0.02),(2.5,1.25,0.22),SAND,seg=8,rings=4)
    snow_lumps(0,0.9,0.14,4,2.0,0.4)
def n_boat_a(): boat(WOOD,sail=True)
def n_boat_b(): boat(DWOOD,sail=False,broken=True)
def n_beacon():
    rock(-1.5,-1.2,0.8); rock(1.6,-0.9,0.65); rock(1.2,1.4,0.7)
    cyl("beacon_base",(0,0,0.45),1.55,1.8,0.9,STONE,12)
    cyl("beacon_shaft",(0,0,3.15),1.02,0.78,4.5,PALE,12)
    for z in (1.65,3.15,4.65):
        cyl("beacon_band",(0,0,z),1.06-(z-1.65)*0.07,1.06-(z-1.65)*0.07,0.3,MINT_DARK,12,detail=1)
        cyl("beacon_band_snow",(0,0,z+0.19),1.0-(z-1.65)*0.07,1.0-(z-1.65)*0.07,0.08,SNOW,12,detail=1)
    door(0,-1.06,0.75,h=1.7,w=0.8,cell=DWOOD)
    for z in (2.4,3.9): window_glow(0,-0.92,z,0.4,0.65)
    cyl("beacon_gallery",(0,0,5.55),1.3,1.3,0.22,PALE_AGED,12)
    for i in range(10):
        a=i*math.pi/5
        cyl("gallery_rail_post",(math.cos(a)*1.22,math.sin(a)*1.22,5.95),0.035,0.035,0.6,IRON,5,detail=1)
    torus("gallery_rail",(0,0,6.26),1.22,0.04,IRON,maj=20,detail=1)
    # lamp room: amber beacon light (separate special), mint cap, snow
    cyl("lamp_glass",(0,0,6.15),0.62,0.62,0.95,AMBER,10,emissive=True,special="BEACON_LAMP")
    for i in range(6):
        a=i*math.pi/3; box("lamp_mull",(math.cos(a)*0.63,math.sin(a)*0.63,6.15),
                           (0.07,0.07,0.95),IRON,detail=1)
    cyl("beacon_cap",(0,0,7.05),0.92,0.04,0.85,MINT_DARK,10)
    cyl("beacon_cap_snow",(0,0,7.32),0.55,0.04,0.5,SNOW,10,detail=1)
    cyl("beacon_finial",(0,0,7.72),0.001,0.08,0.5,GOLD,6,detail=1)
    icicles(0,-1.28,5.5,7,2.0); snow_lumps(0,-1.8,0.12,4,1.8,0.45)
def n_shore_rocks():
    box("shore_sand",(0,0,0.07),(6.4,3.6,0.14),SAND)
    box("shore_water",(0,2.35,0.05),(6.4,1.5,0.1),SEA)
    for i in range(7):
        x=-2.7+i*0.9+rng.uniform(-0.2,0.2); y=rng.uniform(-0.9,1.1); s=rng.uniform(0.4,0.95)
        rock(x,y,s,STONE if i%2 else DSTONE)
    for i in range(5): ico("shingle_pile",(-2.4+i*1.2,-1.45,0.16),(0.5,0.38,0.2),SHINGLE,detail=1)
    for i in range(4):  # driftwood
        cyl("driftwood",(-2.2+i*1.45,1.55,0.18),0.09,0.05,1.5,BARK,6,
            rot=(math.pi/2,0,rng.uniform(-0.5,0.5)),detail=1)
    snow_lumps(0,-0.6,0.2,5,2.8,0.42)
def n_sea_backdrop():
    # horizon vista shell: sea slab, distant ice floes, far pine headland silhouettes
    box("sea_slab",(0,1.2,0.06),(13,5.2,0.12),SEA)
    for i in range(9):
        x=-5.4+i*1.35+rng.uniform(-0.3,0.3); y=rng.uniform(0.2,3.2)
        cyl("ice_floe",(x,y,0.18),rng.uniform(0.4,0.85),rng.uniform(0.5,0.95),0.16,ICE,7,detail=1)
        sph("floe_snow",(x,y,0.3),(0.42,0.36,0.1),SNOW,seg=6,rings=4,detail=1)
    for sx,sc in ((-1,1.0),(1,0.8)):  # headlands
        ico("headland",(sx*5.6,3.6,0.7*sc),(2.4*sc,1.5*sc,1.15*sc),PINE_D)
        sph("headland_snow",(sx*5.6,3.6,1.62*sc),(1.7*sc,1.05*sc,0.42*sc),SNOW,seg=7,rings=4,detail=1)
        for i in range(4):
            px,py=sx*(4.5+i*0.75),3.15+((i*29)%3)*0.35
            cyl("vista_pine",(px,py,1.15*sc),0.55*sc,0.03,1.9*sc,PINE_D,7,detail=1)
            cyl("vista_pine_snow",(px,py,1.55*sc),0.34*sc,0.02,1.0*sc,SNOW,7,detail=1)
    ico("far_isle",(0.4,4.15,0.45),(1.7,0.9,0.65),DSTONE)
    sph("far_isle_snow",(0.4,4.15,1.02),(1.25,0.65,0.3),SNOW,seg=7,rings=4,detail=1)
    cyl('vista_pine',(0.4,4.15,1.35),0.5,0.03,1.7,PINE_D,7,detail=1)
    box("shore_fore",(0,-1.75,0.09),(13,1.1,0.18),SAND)
    snow_lumps(0,-1.75,0.24,7,5.5,0.5)
def n_eclipse_arena():
    # Eclipse Memory shore arena: ring floor, standing stones, broken arch, black-ice heart
    cyl("arena_floor",(0,0,0.16),5.4,5.7,0.32,STONE,26)
    cyl("arena_inner",(0,0,0.35),4.35,4.35,0.08,PALE_AGED,26,detail=1)
    torus("arena_mint_ring",(0,0,0.42),3.7,0.07,MINT,maj=34,detail=1)
    torus("arena_red_telegraph",(0,0,0.43),2.55,0.06,RED,maj=30,emissive=True,detail=1)
    cyl("arena_black_heart",(0,0,0.44),1.55,1.7,0.14,BLACKICE,18)
    torus("arena_corr_ring",(0,0,0.53),1.15,0.05,CORR,maj=24,emissive=True,detail=1)
    for i in range(8):
        a=i*math.pi/4
        box("arena_spoke",(math.cos(a)*3.05,math.sin(a)*3.05,0.41),(1.7,0.16,0.04),MINT_DARK,rot=(0,0,a),detail=1)
    for i in range(12):  # standing stones, varied height/lean, snow caps, mint rune ticks
        a=i*math.pi/6+0.13; x,y=math.cos(a)*5.05,math.sin(a)*5.05
        h=2.1+((i*41)%5)*0.42; lean=rng.uniform(-0.07,0.07)
        box("standing_stone",(x,y,h/2+0.2),(0.72,0.5,h),DSTONE if i%3==0 else STONE,
            rot=(lean,lean*0.6,-a+math.pi/2))
        box("stone_cap_snow",(x,y,h+0.28),(0.78,0.56,0.14),SNOW,rot=(lean,0,-a+math.pi/2),detail=1)
        box("stone_rune",(x-math.cos(a)*0.3,y-math.sin(a)*0.3,h*0.62),(0.1,0.08,0.55),
            MINT_CLOTH,rot=(0,0,-a),emissive=True,detail=1)
        rubble(x*0.92,y*0.92,2,0.4,STONE,0.3)
    # broken eclipse arch at back (+Y): two piers + half arc + gold ring fragment
    for sx in (-1,1):
        box("arch_pier",(sx*1.9,4.55,1.65),(0.8,0.8,3.3),PALE_AGED)
        box("arch_pier_snow",(sx*1.9,4.55,3.38),(0.9,0.9,0.16),SNOW,detail=1)
        column(sx*1.15,4.35,2.4,0.14,PALE,broken=(sx>0))
    torus("eclipse_ring",(0,4.55,4.35),1.55,0.14,GOLD,maj=26,rot=(0,0,0))
    cyl("eclipse_disc",(0,4.55,4.35),0.78,0.78,0.12,BLACKICE,16,rot=(math.pi/2,0,0))
    torus("eclipse_corr_rim",(0,4.48,4.35),0.82,0.045,CORR,maj=22,emissive=True,detail=1)
    box("arch_lintel_broken",(-1.15,4.55,3.62),(1.9,0.6,0.42),PALE_AGED,rot=(0,0,0.06))
    for x in (-1.2,0,1.2): black_ice_shard(x,-4.9,0.25,rng.uniform(0.8,1.4),0.24)
    mint_lamp(-4.3,-3.4,0.3,2.0); mint_lamp(4.3,-3.4,0.3,2.0)
    snow_lumps(0,0,0.48,7,4.6,0.5)

# ================= WILDERNESS / POI (6 + states) =================
def n_ancient_pines():
    pine(0,0.4,1.55,1.0,7); pine(-2.9,-0.5,1.05,1.0,6); pine(2.95,-0.35,0.9,0.9,6)
    pine(-1.7,1.9,0.7,1.0,5); pine(1.85,1.95,0.62,1.0,5)
    # fallen ancient trunk + stump
    cyl("fallen_trunk",(-0.4,-2.15,0.34),0.34,0.24,3.6,BARK,8,rot=(0,math.pi/2,0.25))
    box("fallen_snow",(-0.4,-2.15,0.68),(3.3,0.5,0.14),SNOW,rot=(0,0,0.25),detail=1)
    cyl("stump",(2.5,-2.0,0.35),0.45,0.52,0.7,BARK,9)
    cyl("stump_snow",(2.5,-2.0,0.75),0.44,0.44,0.1,SNOW,9,detail=1)
    rock(-3.3,1.3,0.6); snow_lumps(0,0,0.1,7,3.4,0.5)
def n_ruin_snow():
    # K-RUIN snow skin: broken walls, columns, fallen arch chunk
    box("ruin_floor",(0,0,0.14),(6.6,4.6,0.28),PALE_AGED)
    box("ruin_floor_snow",(-1.4,0.7,0.32),(3.6,2.6,0.09),SNOW,detail=1)
    box("ruin_wall_back",(0,2.05,1.55),(6.6,0.55,3.1),PALE)
    box("ruin_wall_back_snow",(0,2.05,3.18),(6.7,0.65,0.16),SNOW,detail=1)
    for i in range(3): window_glow(-2.0+i*2.0,1.74,1.9,0.55,1.1,frame=MINT_DARK)
    box("ruin_wall_l",(-3.05,0.2,1.05),(0.55,3.6,2.1),PALE_AGED)
    box("ruin_wall_r",(3.05,0.9,0.7),(0.55,2.2,1.4),PALE_AGED)
    for i in range(4):
        ico("wall_break",(-3.05,-1.2+i*0.95,2.2),(0.34,0.42,rng.uniform(0.18,0.4)),PALE_AGED,detail=1)
        sph("wall_break_snow",(-3.05,-1.2+i*0.95,2.42),(0.3,0.36,0.12),SNOW,seg=5,rings=3,detail=1)
    for i,x in enumerate((-2.4,-0.8,0.8,2.4)):
        column(x,-1.85,2.7 if i in (0,3) else 1.5,0.18,PALE,broken=i in (1,2))
    box("ruin_beam",(0,-1.85,3.55),(5.6,0.45,0.4),PALE_AGED,rot=(0,0,0.015))
    box("ruin_beam_snow",(0,-1.85,3.82),(5.5,0.5,0.13),SNOW,detail=1)
    cyl("fallen_column",(1.3,-0.4,0.32),0.24,0.24,2.3,PALE,9,rot=(0,math.pi/2,0.4))
    box("fallen_col_snow",(1.3,-0.4,0.58),(2.1,0.42,0.1),SNOW,rot=(0,0,0.4),detail=1)
    rubble(-1.8,-0.9,6,0.9,PALE_AGED,0.28); rubble(2.2,0.9,5,0.7,STONE,0.28)
    pine(-4.1,1.6,0.75,1.0,5); icicles(0,1.72,3.1,9,5.6)
def n_frozen_waterfall():
    # cliff face + frozen cascade sheets + icicle fringe + ice pool
    for i,(x,w,h) in enumerate(((-2.2,2.2,4.6),(0,2.6,5.6),(2.2,2.2,4.2))):
        ico("cliff",(x,1.35,h/2),(w/2,1.05,h/2),DSTONE,rot=(0.1*i,0,0.15*i))
        sph("cliff_snow",(x,1.25,h+0.05),(w*0.42,0.85,0.3),SNOW,seg=7,rings=4,detail=1)
    for i,x in enumerate((-0.85,0,0.85)):
        box("fall_sheet",(x,0.55,2.75),(0.78,0.34,4.6-i*0.5),ICE,rot=(0.1,0,0))
        box("fall_sheet_deep",(x,0.38,2.4),(0.4,0.2,3.7-i*0.4),ICE_DEEP,rot=(0.1,0,0),detail=1)
    icicles(0,0.28,4.95,11,2.6); icicles(0,0.18,3.4,9,2.2); icicles(0,0.1,1.9,9,2.4)
    cyl("fall_pool",(0,-1.15,0.14),2.3,2.55,0.28,ICE,16)
    cyl("pool_inner",(0,-1.15,0.3),1.55,1.55,0.06,ICE_DEEP,16,detail=1)
    for i in range(6):
        a=i*math.pi/3+0.4
        cyl("pool_shard",(math.cos(a)*2.15,-1.15+math.sin(a)*1.5,0.45),0.26,0.02,
            rng.uniform(0.6,1.1),ICE,6,rot=(rng.uniform(-.25,.25),0,0),detail=1)
    pine(-3.4,0.6,0.8,1.0,5); pine(3.45,0.5,0.68,1.0,5)
    rock(-2.6,-1.7,0.6); rock(2.7,-1.6,0.5); snow_lumps(0,-2.2,0.1,5,2.8,0.45)
def n_ice_cave():
    # rock mound + dark mouth framed by ice teeth (entrance shell only)
    ico("cave_mound",(0,1.0,1.9),(3.1,1.9,2.15),DSTONE)
    sph("cave_mound_snow",(0,0.95,3.85),(2.5,1.5,0.55),SNOW,seg=8,rings=5,detail=1)
    ico("cave_mound_l",(-2.9,0.7,1.1),(1.5,1.3,1.25),STONE)
    ico("cave_mound_r",(2.95,0.7,1.0),(1.4,1.25,1.15),STONE)
    sph("cave_l_snow",(-2.9,0.7,2.25),(1.15,0.95,0.32),SNOW,seg=7,rings=4,detail=1)
    sph("cave_r_snow",(2.95,0.7,2.05),(1.05,0.9,0.3),SNOW,seg=7,rings=4,detail=1)
    box("cave_mouth",(0,-0.55,1.35),(2.15,0.7,2.7),BLACKICE)  # dark interior read
    cyl("cave_mouth_arch",(0,-0.55,2.7),1.07,1.07,0.7,BLACKICE,12,rot=(math.pi/2,0,0))
    for i in range(7):  # ice teeth top
        x=-1.05+i*0.35; L=0.55+((i*31)%4)*0.22
        cyl("cave_tooth",(x,-0.95,3.35-L/2),0.001,0.13,L,ICE,6,detail=1)
    for sx in (-1,1):
        for i in range(3):
            cyl("cave_stalagmite",(sx*(1.25-i*0.12),-0.95,0.4+i*0.1),0.2,0.01,0.8+i*0.35,ICE,6,detail=1)
        black_ice_shard(sx*2.05,-1.25,0,0.95,0.2)
    box("cave_path_ice",(0,-1.9,0.08),(2.3,1.7,0.16),ICE)
    mint_lamp(-1.95,-1.75,0,1.8); mint_lamp(1.95,-1.75,0,1.8)
    pine(-4.0,1.2,0.72,1.0,5); snow_lumps(0,-1.6,0.12,5,3.0,0.45)
def stream_base(thawed):
    box("stream_bed",(0,0,0.1),(6.8,2.3,0.2),MUD if thawed else SNOW)
    box("stream_water",(0,0,0.24),(6.8,1.25,0.09),SEA if thawed else ICE)
    if not thawed:
        for i in range(5): box("ice_crack_strip",(-2.6+i*1.3,0,0.3),(0.9,0.09,0.03),ICE_DEEP,
                               rot=(0,0,rng.uniform(-0.5,0.5)),detail=1)
        snow_lumps(0,0,0.32,5,3.0,0.4)
    else:
        for i in range(6): box("water_sparkle",(-2.8+i*1.12,rng.uniform(-0.35,0.35),0.3),
                               (0.55,0.1,0.03),ICE,detail=1)
    for sy in (-1,1):
        for i in range(7):
            x=-3.0+i*1.0
            rock(x,sy*1.35,rng.uniform(0.32,0.55),STONE,snow=not thawed)
            if thawed:
                sph("bank_bloom",(x+0.3,sy*1.05,0.28),(0.2,0.18,0.14),BLOOM,seg=6,rings=4,detail=1)
                cyl("bank_reed",(x-0.25,sy*0.85,0.5),0.09,0.01,0.65,HERB,6,detail=1)
    # stepping stones + plank crossing
    for x in (-0.7,0,0.7): cyl("step_stone",(x,0,0.3),0.34,0.4,0.18,STONE,8,detail=1)
    box("plank_bridge",(2.15,0,0.42),(0.85,2.6,0.1),WOOD,detail=1)
    if not thawed: box("plank_snow",(2.15,0,0.51),(0.8,2.5,0.07),SNOW,detail=1)
    pine(-3.6,1.7,0.66,0.4 if thawed else 1.0,5)
def n_stream_frozen(): stream_base(False)
def n_stream_thawed(): stream_base(True)
def n_bloom_scatter():
    box("bloom_ground",(0,0,0.06),(5.6,3.4,0.12),MUD)
    for i in range(19):
        x=rng.uniform(-2.55,2.55); y=rng.uniform(-1.45,1.45)
        cyl("bloom_stem",(x,y,0.24),0.035,0.02,0.3,HERB,5,detail=1)
        sph("bloom_head",(x,y,0.44),(0.13,0.13,0.11),BLOOM if i%3 else CREAM,seg=6,rings=4,detail=1)
        if i%4==0: sph("bloom_mint",(x+0.16,y+0.1,0.36),(0.1,0.1,0.09),MINT_CLOTH,seg=5,rings=3,detail=1)
    for i in range(7):
        sph("grass_clump",(rng.uniform(-2.6,2.6),rng.uniform(-1.5,1.5),0.2),
            (0.3,0.26,0.2),HERB if i%2 else PINE,seg=6,rings=4,detail=1)
    rock(-2.5,1.25,0.5,STONE,snow=False); rock(2.55,-1.2,0.42,STONE,snow=False)
    pine(3.15,1.15,0.6,0.25,5)
def n_snow_scatter():  # frozen counterpart of bloom scatter
    box("snow_ground",(0,0,0.07),(5.6,3.4,0.14),SNOW)
    snow_lumps(0,0,0.22,10,2.6,0.5)
    for i in range(8):
        x=rng.uniform(-2.5,2.5); y=rng.uniform(-1.4,1.4)
        cyl("frost_shard",(x,y,0.32),0.09,0.01,rng.uniform(0.35,0.7),ICE,5,detail=1)
    for i in range(5):
        sph("frost_bush",(rng.uniform(-2.4,2.4),rng.uniform(-1.3,1.3),0.3),
            (0.34,0.3,0.28),PINE_D,seg=6,rings=4,detail=1)
        sph("frost_bush_snow",(rng.uniform(-2.4,2.4),rng.uniform(-1.3,1.3),0.5),
            (0.28,0.24,0.14),SNOW,seg=6,rings=4,detail=1)
    rock(-2.5,1.25,0.5); rock(2.55,-1.2,0.42)

# ================= SANCTUARY DRESSING (1 + frozen state) =================
def sanctuary_base(frozen):
    # dressing ring for K-SANCT shrine+crystal (reused); crystal here is dressing focal
    # ONLY in sanctuary context (colour law) - small, glowing, distinct from snow.
    cyl("sanc_ring",(0,0,0.16),2.3,2.5,0.32,PALE_AGED,18)
    torus("sanc_mint_ring",(0,0,0.36),2.0,0.07,MINT,maj=26,detail=1)
    cyl("sanc_plinth",(0,0.35,0.62),0.85,1.05,0.62,PALE,10)
    box("sanc_plinth_trim",(0,0.35,0.97),(1.5,1.5,0.14),MINT,detail=1)
    if not frozen:
        cyl("sanc_crystal",(0,0.35,1.85),0.34,0.02,1.65,CRYSTAL,6,emissive=True)
        cyl("sanc_crystal_side",(-0.42,0.35,1.45),0.17,0.01,0.9,CRYSTAL,6,rot=(0,0.28,0),emissive=True,detail=1)
        cyl("sanc_crystal_side2",(0.42,0.35,1.4),0.15,0.01,0.8,CRYSTAL,6,rot=(0,-0.3,0),emissive=True,detail=1)
    else:
        cyl("sanc_crystal_frozen",(0,0.35,1.8),0.36,0.02,1.55,BLACKICE,6)
        cyl("sanc_crystal_core",(0,0.35,1.55),0.15,0.01,1.0,CORR,5,emissive=True,detail=1)
        for i in range(5):
            a=i*math.pi*2/5; black_ice_shard(math.cos(a)*1.55,0.35+math.sin(a)*1.55,0.3,
                                              rng.uniform(0.6,1.1),0.17)
        torus("sanc_corr_ring",(0,0.35,0.42),1.35,0.05,CORR,maj=22,emissive=True,detail=1)
    for i in range(6):
        a=i*math.pi/3+0.26; x,y=math.cos(a)*2.0,math.sin(a)*2.0
        box("sanc_post",(x,y,0.95),(0.12,0.12,1.55),DWOOD,detail=1)
        if frozen: icicles(x,y-0.1,1.72,2,0.2)
        else: mint_lamp(x,y,0.3,1.55)
    for sx in (-1,1):
        box("sanc_cloth",(sx*1.25,-1.95,0.85),(0.9,0.05,1.25),MINT_CLOTH if not frozen else CREAM,detail=1)
        box("sanc_cloth_trim",(sx*1.25,-1.98,0.32),(0.9,0.06,0.16),CREAM if not frozen else MINT_CLOTH,detail=1)
    cyl("sanc_cloth_bar",(0,-1.95,1.55),0.04,0.04,3.4,DWOOD,6,rot=(0,math.pi/2,0),detail=1)
    for i in range(4):
        a=i*math.pi/2+0.6
        cyl("offering_bowl",(math.cos(a)*1.5,math.sin(a)*1.5,0.45),0.16,0.3,0.28,STONE,9,detail=1)
        sph("offering",(math.cos(a)*1.5,math.sin(a)*1.5,0.62),(0.19,0.19,0.1),
            BLOOM if not frozen else SNOW,seg=6,rings=4,detail=1)
    snow_lumps(0,-2.5,0.1,5,2.2,0.42)
def n_sanctuary(): sanctuary_base(False)
def n_sanctuary_frozen(): sanctuary_base(True)

def ground_tile(texfile):
    def build():
        img=bpy.data.images.load(os.path.join(OUT,"ground",texfile))
        m=bpy.data.materials.new("ground_"+texfile); m.use_nodes=True
        bsdf=m.node_tree.nodes["Principled BSDF"]
        tex=m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.interpolation='Closest'
        m.node_tree.links.new(tex.outputs["Color"],bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value=0.95
        bpy.ops.mesh.primitive_cube_add(location=(0,0,0.09))
        o=bpy.context.object; o.name="ground_tile"; o.dimensions=(4,4,0.18)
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
        box("tile_edge",(0,-2.02,0.09),(4.04,0.06,0.2),DSTONE,detail=1)
    return build

# (id, builder, cap, lod1?, col_boxes, note)
MODELS=[
 ("north_lirathen_archive_tower",n_archive_tower,8000,True,[(0,0.7,4.8,4.4,4.0,9.6),(-3.55,0.55,2.2,3.4,3.7,3.2),(3.55,0.55,2.2,3.4,3.7,3.2)],"hero, on frozen lake; DOOR separate"),
 ("north_lirathen_pale_house_a",n_pale_house_a,4000,True,[(0,0,1.9,4.5,3.7,3.8)],"pale shell, porch"),
 ("north_lirathen_pale_house_b",n_pale_house_b,4000,True,[(0,0,2.4,3.7,3.3,4.8),(2.35,0.5,1.1,1.6,2.3,2.2)],"tall pale shell + annex"),
 ("north_lirathen_frozen_lake_plaza",n_frozen_plaza,3000,True,[(0,0,0.35,9.4,9.4,0.7),(0,0,1.1,2.9,2.9,2.2)],"ice plaza + paths + frozen basin"),
 ("north_lirathen_memory_keeper_hall",n_memory_hall,6000,True,[(0,0.4,2.2,7.3,3.9,4.4)],"landmark hall; DOOR separate"),
 ("north_lirathen_black_ice_slabs",n_black_ice_slabs,2000,False,[(0,0,1.4,5.7,1.6,2.8)],"preservation vaults, purple seams"),
 ("north_palewood_pine_village_shell",n_pine_village_shell,4000,True,[(0,0,1.7,4.9,3.9,3.4)],"snow-roof shell + pines"),
 ("north_palewood_healer_dressing",n_healer_dressing,1500,False,[(0,0,0.7,4.6,1.8,1.4)],"healer/scholar dressing set"),
 ("north_palewood_herb_drying_snow",n_herb_drying_snow,2000,False,[(0,0,1.0,4.8,0.9,2.0)],"Millow herb racks re-skinned"),
 ("north_palewood_snow_pine",n_snow_pine,1500,True,[(0,0,2.2,0.7,0.7,4.4)],"signature snow pine + sapling"),
 ("north_exile_shelter",n_exile_shelter,2500,True,[(0,0.3,1.6,3.5,2.7,3.2),(2.25,0.3,1.0,1.25,2.5,2.0)],"rough shelter + lean-to + fire pit"),
 ("north_exile_palisade_watch",n_palisade_watch,3000,True,[(0,0.9,1.4,7.6,0.6,2.8),(2.6,-0.9,2.6,2.1,1.8,5.2)],"palisade + watch platform"),
 ("north_exile_cordon_dressing",n_cordon_dressing,2000,False,[(0,0,0.7,6.4,1.6,1.4)],"rope cordon, red danger flags"),
 ("north_tidewatch_shore_house",n_shore_house,4000,True,[(0,0,1.8,4.3,3.5,3.6)],"tide-guide house + net frame"),
 ("north_tidewatch_dock_jetty",n_dock_jetty,2500,True,[(0,0,0.8,7.5,2.6,0.5)],"dock/jetty set, piles+ice rings"),
 ("north_tidewatch_beached_boat_a",n_boat_a,1500,False,[(0,0,0.9,4.4,1.5,1.8)],"beached boat, furled sail"),
 ("north_tidewatch_beached_boat_b",n_boat_b,1500,False,[(0,0,0.9,4.4,1.5,1.8)],"wrecked boat variant"),
 ("north_tidewatch_beacon",n_beacon,4000,True,[(0,0,3.4,2.2,2.2,6.8)],"lighthouse/beacon; BEACON_LAMP separate"),
 ("north_tidewatch_shore_rocks",n_shore_rocks,1200,False,[(0,0,0.5,6.4,3.6,1.0)],"shore rocks/shingle/driftwood"),
 ("north_inland_sea_backdrop",n_sea_backdrop,3000,True,[(0,1.2,0.8,13,5.2,1.6)],"horizon vista shell, floes+headlands"),
 ("north_eclipse_memory_arena",n_eclipse_arena,12000,True,[(0,0,0.4,11,11,0.8),(0,4.55,2.2,4.6,1.0,4.4)],"arena ring set <=12k, red telegraph"),
 ("north_wild_ancient_pines",n_ancient_pines,4500,True,[(0,0.4,3.0,1.0,1.0,6.0),(-2.9,-0.5,2.2,0.8,0.8,4.4),(2.95,-0.35,2.0,0.8,0.8,4.0)],"ancient pine forest set (5)"),
 ("north_wild_ruin_shell_snow",n_ruin_snow,4000,True,[(0,2.05,1.6,6.6,0.7,3.2),(-3.05,0.2,1.1,0.7,3.6,2.2)],"K-RUIN snow skin"),
 ("north_wild_frozen_waterfall",n_frozen_waterfall,3000,True,[(0,1.0,2.6,6.6,2.2,5.2),(0,-1.15,0.3,4.8,3.2,0.6)],"frozen cascade + ice pool"),
 ("north_wild_ice_cave",n_ice_cave,3000,True,[(0,0.6,2.0,6.4,3.2,4.0)],"ice-cave entrance shell"),
 ("north_wild_meltwater_stream_frozen",n_stream_frozen,2500,False,[(0,0,0.25,6.8,2.4,0.5)],"state: frozen"),
 ("north_wild_meltwater_stream_thawed",n_stream_thawed,2500,False,[(0,0,0.25,6.8,2.4,0.5)],"state: thaw (Ch7)"),
 ("north_wild_bloom_scatter",n_bloom_scatter,2500,False,[(0,0,0.3,5.6,3.4,0.6)],"state: post-cleansing bloom"),
 ("north_wild_snow_scatter",n_snow_scatter,1500,False,[(0,0,0.3,5.6,3.4,0.6)],"state: frozen counterpart"),
 ("north_sanctuary_dressing",n_sanctuary,2000,False,[(0,0,0.6,4.8,4.8,1.2)],"pale/mint dressing, crystal sanctuary-only"),
 ("north_sanctuary_dressing_frozen",n_sanctuary_frozen,2000,False,[(0,0,0.6,4.8,4.8,1.2)],"state: frozen/corrupted black ice"),
 ("north_ground_snow_tile",ground_tile("tex_north_ground_snow_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("north_ground_pine_floor_tile",ground_tile("tex_north_ground_pine_floor_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("north_ground_frozen_lake_tile",ground_tile("tex_north_ground_frozen_lake_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("north_ground_black_ice_tile",ground_tile("tex_north_ground_black_ice_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("north_ground_meltwater_mud_tile",ground_tile("tex_north_ground_meltwater_mud_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("north_ground_shore_shingle_tile",ground_tile("tex_north_ground_shore_shingle_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground set"),
 ("north_ground_archive_marble_tile",ground_tile("tex_north_ground_archive_marble_256.png"),300,False,[(0,0,0.09,4,4,0.18)],"ground set"),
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
    bpy.ops.object.join(); o=bpy.context.object; o.name=name; return o
def export_sel(objs,path):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',export_apply=True,
                              export_yup=True,use_selection=True)
def main():
    global MAT,EMAT,CMAT,PARTS
    report=[]
    for name,fn,cap,lod1_wanted,cols,note in MODELS:
        rng.seed(77+len(name)); clear(); PARTS=[]
        MAT,EMAT,CMAT=make_materials(); fn()
        tris0=tri_count([p[0] for p in PARTS]); per=[tri_count([p[0]]) for p in PARTS]
        lod1_copies=[]; tris1=0
        if lod1_wanted:
            chosen=[i for i,p in enumerate(PARTS) if p[1]==0]
            acc=sum(per[i] for i in chosen)
            detail_idx=sorted((i for i,p in enumerate(PARTS) if p[1]==1),
                              key=lambda i:-max(PARTS[i][0].dimensions))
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
            bpy.ops.mesh.primitive_cube_add(location=(cx,cy,cz))
            c=bpy.context.object; c.name=f"COL_{name}" if i==0 else f"COL_{name}_{i}"
            c.dimensions=(dx,dy,dz)
            bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
            c.data.materials.append(CMAT); c["collision_proxy"]=True; col_objs.append(c)
        bb=[]
        for o in [visual]+special_objs: bb+=[o.matrix_world@v.co for v in o.data.vertices]
        dims=[round(max(v[i] for v in bb)-min(v[i] for v in bb),2) for i in range(3)]
        zmin=round(min(v.z for v in bb),3)
        is_ground=name.startswith("north_ground_")
        sub="ground" if is_ground else ""
        d=os.path.join(OUT,sub) if sub else OUT; os.makedirs(d,exist_ok=True)
        glb0=os.path.join(d,name+".glb"); export_sel([visual]+special_objs+col_objs,glb0)
        glb1=os.path.join(d,name+"_LOD1.glb")
        if lod1: export_sel([lod1]+col_objs,glb1)
        row={"id":name,"path":os.path.relpath(glb0,OUT),"tris":tris0,"tris_lod1":tris1 or None,
             "lod1_path":os.path.relpath(glb1,OUT) if lod1 else None,
             "lod1_ratio":round(tris1/tris0,2) if tris1 else None,
             "cap":cap,"over_cap":tris0>cap,"dims_m":dims,"z_min":zmin,
             "specials":sorted(specials.keys()),"col_boxes":len(col_objs),
             "status":"candidate","note":note,"bytes":os.path.getsize(glb0)}
        report.append(row); print("MODEL",json.dumps(row))
    manifest={"batch":"north_ch7_ch8","status":"candidate","source":"MODELS-WHOLE-GAME s6c",
              "atlas":"textures/north_atlas_512.png","models":report,
              "ground_textures":sorted(f for f in os.listdir(os.path.join(OUT,"ground")) if f.endswith(".png"))}
    with open(os.path.join(OUT,"manifest.json"),"w") as f: json.dump(manifest,f,indent=2)
    print("TOTAL",len(report),"over_cap",[r["id"] for r in report if r["over_cap"]],
          "arena_tris",[r["tris"] for r in report if "arena" in r["id"]])
main()
