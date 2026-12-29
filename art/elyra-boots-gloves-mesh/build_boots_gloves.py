import bpy, math, os, time
from mathutils import Vector
t0=time.time()
OUT=os.path.expanduser("~/workspace/Eclipsia/art/elyra-boots-gloves-mesh")
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name,g):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(g,g,g,1); b.inputs["Roughness"].default_value=0.55
    return m
MAIN=mat("grey_main",0.36); DARK=mat("grey_dark",0.18); MID=mat("grey_mid",0.44)
def finish(o,m=MAIN):
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o

def loft(name,profile,ox=0.0,seg=24,m=MAIN,cap_top=True,cap_bot=True):
    # profile: (z, rx, ry, cy)  front=-Y
    vs=[];fs=[]
    for z,rx,ry,cy in profile:
        for i in range(seg):
            a=2*math.pi*i/seg
            vs.append((ox+rx*math.sin(a), cy-ry*math.cos(a), z))
    for r in range(len(profile)-1):
        for i in range(seg):
            j=(i+1)%seg; fs.append((r*seg+i,r*seg+j,(r+1)*seg+j,(r+1)*seg+i))
    if cap_bot:
        z,rx,ry,cy=profile[0]; vs.append((ox,cy,z)); ci=len(vs)-1
        for i in range(seg): fs.append((ci,(i+1)%seg,i))
    if cap_top:
        z,rx,ry,cy=profile[-1]; vs.append((ox,cy,z)); ci=len(vs)-1; base=(len(profile)-1)*seg
        for i in range(seg): fs.append((ci,base+i,base+(i+1)%seg))
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); return finish(o,m)

def ellipsoid(name,scale,loc,m=MAIN,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc,
        rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def cone(name,r1,r2,h,loc,m=MAIN,scale=(1,1,1),rot=(0,0,0),verts=18):
    bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r1,radius2=r2,depth=h,location=loc,
        rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def box(name,size,loc,m=MAIN,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.dimensions=size
    bev=o.modifiers.new("bev","BEVEL"); bev.width=min(size)*0.28; bev.segments=2
    bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier=bev.name)
    return finish(o,m)
def torus(name,major,minor,loc,m=MID,scale=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_segments=32,minor_segments=8,major_radius=major,minor_radius=minor,
        location=loc,rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def tube(name,p1,p2,r1,r2,m=MAIN):
    p1,p2=Vector(p1),Vector(p2); d=p2-p1
    bpy.ops.mesh.primitive_cone_add(vertices=14,radius1=r1,radius2=r2,depth=d.length,location=(p1+p2)/2)
    o=bpy.context.active_object; o.name=name
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return finish(o,m)

# ---------- BOOT (one, mirrored by ox sign; front=-Y, ground z=0) ----------
def boot(side,ox):
    s='l' if side<0 else 'r'
    # thigh shaft: ankle->calf->knee->thigh, slight forward knee
    loft(f"boot_{s}_shaft",[
        (0.10,0.042,0.046,0.010),(0.18,0.046,0.050,0.012),(0.30,0.058,0.062,0.016),
        (0.42,0.056,0.060,0.010),(0.50,0.060,0.062,0.004),(0.62,0.072,0.074,0.006),
        (0.74,0.082,0.084,0.008),(0.82,0.086,0.088,0.010)],ox=ox,seg=28)
    # pointed top front peak (ref: high pointed thigh top)
    cone(f"boot_{s}_peak",0.040,0.002,0.11,(ox,-0.068,0.845),MAIN,scale=(1.2,0.30,1),rot=(-8,0,0))
    # top rim band
    torus(f"boot_{s}_rim",0.084,0.007,(ox,0.010,0.815),MID,scale=(1,1.04,1))
    # knee plate + chevron bands below knee (ref gold chevrons -> grey bands)
    ellipsoid(f"boot_{s}_knee",(0.044,0.018,0.054),(ox,-0.050,0.48),MID)
    for i,z in enumerate([0.405,0.365]):
        torus(f"boot_{s}_chev{i}",0.058,0.006,(ox,0.008,z),MID,scale=(1,1.05,1),rot=(10,0,0))
    cone(f"boot_{s}_chev_tip",0.020,0.002,0.07,(ox,-0.058,0.335),MID,scale=(1,0.4,1),rot=(180,0,0))
    # shin centre ridge
    box(f"boot_{s}_ridge",(0.012,0.010,0.26),(ox,-0.058,0.27),MID)
    # ankle straps (ref crossed straps)
    for i,rz in enumerate([28,-28]):
        torus(f"boot_{s}_strap{i}",0.050,0.006,(ox,0.008,0.145),MID,scale=(1,1.05,1),rot=(rz*0.5,rz*0.35,0))
    torus(f"boot_{s}_ankle_band",0.047,0.007,(ox,0.010,0.105),MID,scale=(1,1.05,1))
    # shoe: vamp sloping to pointed toe, heel, sole
    ellipsoid(f"boot_{s}_vamp",(0.042,0.100,0.030),(ox,-0.045,0.062),MAIN,rot=(14,0,0))
    cone(f"boot_{s}_toe",0.032,0.003,0.11,(ox,-0.160,0.034),MAIN,scale=(1.05,1,0.45),rot=(-96,0,0))
    box(f"boot_{s}_sole",(0.082,0.27,0.016),(ox,-0.055,0.014),DARK,rot=(4,0,0))
    cone(f"boot_{s}_heel",0.010,0.024,0.095,(ox,0.052,0.048),DARK,scale=(1,1.25,1),rot=(6,0,0))
    # heel cup
    ellipsoid(f"boot_{s}_heelcup",(0.044,0.040,0.060),(ox,0.038,0.095),MAIN)

boot(-1,-0.42); boot(1,-0.20)

# ---------- GLOVE (long forearm, pointed cuff, fingers down) ----------
def glove(side,ox,oz=0.42):
    s='l' if side<0 else 'r'
    # forearm gauntlet: wrist bottom -> elbow cuff top
    loft(f"glove_{s}_forearm",[
        (oz+0.16,0.030,0.032,0),(oz+0.24,0.034,0.036,0),(oz+0.34,0.042,0.044,0),
        (oz+0.44,0.050,0.052,0),(oz+0.50,0.056,0.058,0)],ox=ox,seg=24)
    # pointed cuff flare + outer spike (ref)
    loft(f"glove_{s}_cuff",[
        (oz+0.48,0.056,0.058,0),(oz+0.54,0.068,0.070,0),(oz+0.58,0.062,0.064,0)],ox=ox,seg=24,m=MID)
    cone(f"glove_{s}_cuff_spike",0.034,0.002,0.10,(ox+side*0.058,0,oz+0.59),MID,scale=(0.55,0.85,1),rot=(0,side*12,0))
    torus(f"glove_{s}_cuff_rim",0.063,0.006,(ox,0,oz+0.575),MID,scale=(1,1.03,1))
    # wrist band + back-of-hand plate
    torus(f"glove_{s}_wrist",0.032,0.006,(ox,0,oz+0.175),MID,scale=(1,1.05,1))
    ellipsoid(f"glove_{s}_handplate",(0.027,0.010,0.044),(ox,-0.022,oz+0.10),MID)
    # palm
    ellipsoid(f"glove_{s}_palm",(0.038,0.020,0.062),(ox,0,oz+0.095),MAIN)
    # fingers: 4 tapered, slight spread + curl forward
    fingers=[(-0.027,0.085),(-0.009,0.098),(0.009,0.092),(0.026,0.072)]
    for i,(dx,length) in enumerate(fingers):
        x0=ox+dx; z0=oz+0.045
        tube(f"glove_{s}_finger{i}a",(x0,0,z0),(x0+dx*0.35,-0.006,z0-length*0.55),0.0085,0.0072)
        tube(f"glove_{s}_finger{i}b",(x0+dx*0.35,-0.006,z0-length*0.55),(x0+dx*0.55,-0.016,z0-length),0.0072,0.0042)
        ellipsoid(f"glove_{s}_knuckle{i}",(0.009,0.009,0.009),(x0,-0.004,z0-0.004),MID)
    # thumb on inner side
    tx=ox-side*0.036
    tube(f"glove_{s}_thumb_a",(tx,-0.006,oz+0.105),(tx-side*0.020,-0.014,oz+0.055),0.0095,0.008)
    tube(f"glove_{s}_thumb_b",(tx-side*0.020,-0.014,oz+0.055),(tx-side*0.028,-0.020,oz+0.012),0.008,0.0045)

glove(-1,0.20); glove(1,0.42)

objs=[o for o in bpy.data.objects if o.type=='MESH']
verts_n=sum(len(o.data.vertices) for o in objs); polys=sum(len(o.data.polygons) for o in objs)
pts=[o.matrix_world@Vector(c) for o in objs for c in o.bound_box]
mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
print(f"PARTS={len(objs)} VERTS={verts_n} POLYS={polys} SIZE={tuple(round(v,3) for v in (mx-mn))} MIN={tuple(round(v,3) for v in mn)}")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_boots_gloves.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_boots_gloves.glb"),export_format='GLB')

# same renderer: Cycles grey + wire, 3 area lights, ortho
grey=mat("Grey",0.32); dark=mat("Wire",0.08)
for o in list(objs):
    o.data.materials.clear(); o.data.materials.append(grey)
    w=o.copy(); w.data=o.data.copy(); bpy.context.collection.objects.link(w)
    w.data.materials.clear(); w.data.materials.append(dark)
    mod=w.modifiers.new("wire","WIREFRAME"); mod.thickness=0.0006; mod.use_replace=True; mod.use_even_offset=True
center=(mn+mx)/2
world=bpy.data.worlds.new("W"); bpy.context.scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.18,0.18,0.20,1)
world.node_tree.nodes["Background"].inputs[1].default_value=1.0
for name,loc,energy,size_ in [("Key",(0.7,-0.9,1.1),30,0.7),("Fill",(-0.9,-0.5,0.4),15,0.9),("Rim",(0,0.9,0.9),22,0.7)]:
    ld=bpy.data.lights.new(name,'AREA'); ld.energy=energy; ld.shape='DISK'; ld.size=size_
    lo=bpy.data.objects.new(name,ld); bpy.context.collection.objects.link(lo); lo.location=center+Vector(loc)
    lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
cam_data=bpy.data.cameras.new("Cam"); cam_data.type='ORTHO'; cam_data.ortho_scale=1.25; cam_data.clip_end=10
cam=bpy.data.objects.new("Cam",cam_data); bpy.context.collection.objects.link(cam); bpy.context.scene.camera=cam
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.samples=8; scene.cycles.device='CPU'; scene.cycles.use_denoising=True
scene.render.resolution_x=512; scene.render.resolution_y=512
scene.view_settings.view_transform='Standard'; scene.view_settings.look='None'; scene.view_settings.exposure=0
views={"front":Vector((0,-1,0.08)),"back":Vector((0,1,0.08)),"left":Vector((-1,0,0.08)),"right":Vector((1,0,0.08))}
for name,dirv in views.items():
    d=dirv.normalized(); cam.location=center+d*2.2
    cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=os.path.join(OUT,f"boots_gloves_{name}.png")
    bpy.ops.render.render(write_still=True); print("rendered",name)
print(f"BUILD_RENDER_SECONDS={time.time()-t0:.2f}")
