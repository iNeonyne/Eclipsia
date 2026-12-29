import bpy, math, os, time
from mathutils import Vector
t0=time.time()
OUT=os.path.expanduser("~/workspace/Eclipsia/art/elyra-head-mesh-v2")
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name,g):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(g,g,g,1); b.inputs["Roughness"].default_value=0.55
    return m
FACE=mat("grey_face",0.42); HAIR=mat("grey_hair",0.34); DARK=mat("grey_dark",0.16); MID=mat("grey_mid",0.38)
def finish(o,m):
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def ellipsoid(name,scale,loc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,location=loc,
        rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def cone(name,r_tip,r_top,h,loc,m,scale=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=18,radius1=r_tip,radius2=r_top,depth=h,location=loc,
        rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def box(name,size,loc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.dimensions=size; return finish(o,m)
def cut(obj,scale,loc):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,location=loc)
    c=bpy.context.active_object; c.scale=scale
    bpy.context.view_layer.objects.active=obj
    mod=obj.modifiers.new("cut","BOOLEAN"); mod.operation='DIFFERENCE'; mod.object=c
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(c,do_unlink=True)

# --- Face: ring-profile mesh, front = -Y, adult proportions ---
profile=[ # z, rx, ry, cy
 (0.068,0.018,0.030,-0.012),(0.088,0.046,0.050,-0.008),(0.115,0.068,0.064,-0.002),
 (0.148,0.084,0.074,0.002),(0.186,0.090,0.079,0.006),(0.222,0.092,0.083,0.010),
 (0.262,0.090,0.085,0.014),(0.300,0.080,0.079,0.018),(0.330,0.060,0.062,0.020),
 (0.350,0.030,0.036,0.022)]
SEG=32; verts=[]; faces=[]
for z,rx,ry,cy in profile:
    for i in range(SEG):
        a=2*math.pi*i/SEG
        x=rx*math.sin(a); y=cy-ry*math.cos(a)  # a=0 -> front
        if y<cy-ry*0.55: y=cy-ry*0.55-(cy-ry*0.55-y)*0.82  # flatten face plane
        verts.append((x,y,z))
for r in range(len(profile)-1):
    for i in range(SEG):
        j=(i+1)%SEG
        faces.append((r*SEG+i,r*SEG+j,(r+1)*SEG+j,(r+1)*SEG+i))
verts.append((0,-0.012,0.058)); ci=len(verts)-1
for i in range(SEG): faces.append((ci,(i+1)%SEG,i))
me=bpy.data.meshes.new("face"); me.from_pydata(verts,[],faces); me.update()
face=bpy.data.objects.new("head_face",me); bpy.context.collection.objects.link(face); finish(face,FACE)

# features (grey only)
ellipsoid("eye_l",(0.019,0.003,0.008),(-0.038,-0.065,0.190),DARK,rot=(0,0,4))
ellipsoid("eye_r",(0.019,0.003,0.008),( 0.038,-0.065,0.190),DARK,rot=(0,0,-4))
box("brow_l",(0.040,0.005,0.006),(-0.039,-0.072,0.214),DARK,rot=(0,0,5))
box("brow_r",(0.040,0.005,0.006),( 0.039,-0.072,0.214),DARK,rot=(0,0,-5))
cone("nose",0.001,0.008,0.020,(0,-0.076,0.155),FACE,scale=(0.8,1,1),rot=(-82,0,0))
box("mouth",(0.024,0.005,0.006),(0,-0.060,0.112),MID)
ellipsoid("ear_l",(0.010,0.020,0.030),(-0.085,0.008,0.165),FACE)
ellipsoid("ear_r",(0.010,0.020,0.030),( 0.085,0.008,0.165),FACE)
cone("neck",0.042,0.034,0.090,(0,0.012,0.018),FACE,scale=(1,0.85,1))

# --- Hair: bob shell (ring profile, open front) + clumps ---
hair_profile=[ # z, rx, ry, cy, front gap half-angle deg
 (0.378,0.030,0.036,0.024,0),(0.362,0.068,0.072,0.024,0),(0.338,0.098,0.100,0.024,10),
 (0.305,0.116,0.112,0.024,34),(0.268,0.124,0.118,0.024,56),(0.228,0.126,0.119,0.024,68),
 (0.188,0.124,0.117,0.024,70),(0.148,0.120,0.113,0.024,70),(0.112,0.114,0.108,0.024,68),
 (0.098,0.108,0.103,0.024,66)]
HSEG=48; hv=[]; hf=[]
for z,rx,ry,cy,gap in hair_profile:
    for i in range(HSEG+1):
        a=math.radians(gap+(360-2*gap)*i/HSEG)  # 0=front, excluded sector around it
        hv.append((rx*math.sin(a),cy-ry*math.cos(a),z))
for r in range(len(hair_profile)-1):
    for i in range(HSEG):
        b=r*(HSEG+1)+i; n=(r+1)*(HSEG+1)+i
        hf.append((b,b+1,n+1,n))
hme=bpy.data.meshes.new("hair_bob"); hme.from_pydata(hv,[],hf); hme.update()
hair=bpy.data.objects.new("hair_bob",hme); bpy.context.collection.objects.link(hair); finish(hair,HAIR)
sol=hair.modifiers.new("solid","SOLIDIFY"); sol.thickness=0.006
bpy.context.view_layer.objects.active=hair; bpy.ops.object.modifier_apply(modifier=sol.name)
# fringe clumps along forehead arc, tips just above brows
fringe=[(-0.082,0.085,18),(-0.058,0.100,11),(-0.033,0.112,5),(-0.010,0.104,1),
        (0.013,0.118,-3),(0.037,0.104,-7),(0.061,0.096,-12),(0.084,0.082,-19)]
for i,(x,h,rz) in enumerate(fringe):
    y=-0.080+ (abs(x)/0.09)**2*0.034
    cone(f"fringe_{i}",0.002,0.024,h+0.03,(x,y-0.004,0.348-(h+0.03)/2),HAIR,scale=(1.45,0.34,1),rot=(-13,0,rz))
# side locks: two per side, tips at jaw
for sgn in (-1,1):
    for i,(dy,h,rz) in enumerate([(-0.038,0.175,3),(0.002,0.210,6)]):
        cone(f"lock_{sgn}_{i}",0.002,0.028,h,(sgn*(0.116-i*0.004),dy,0.338-h/2),HAIR,scale=(0.42,0.85,1),rot=(0,0,-sgn*rz))
# back clumps, tips just below bob edge
for i,ang in enumerate([-60,-40,-20,0,20,40,60]):
    a=math.radians(ang); x=0.112*math.sin(a); y=0.024+0.104*math.cos(a)
    h=0.252-abs(ang)*0.0004
    cone(f"back_clump_{i}",0.002,0.029,h,(x,y,0.345-h/2),HAIR,scale=(1.05,0.46,1),rot=(5,0,-ang*0.16))

# --- Broken segmented halo: separate part, flat arc segments with gaps ---
def arc(name,a0,a1,R=0.106,cz=0.432,tilt=math.radians(17),w=0.017,th=0.006):
    steps=10; vs=[]; fs=[]
    for i in range(steps+1):
        a=a0+(a1-a0)*i/steps
        cx,cy=R*math.cos(a),R*math.sin(a)
        # tilt around X: front (-Y) dips down
        for dr,dz in [(-w/2,-th/2),(w/2,-th/2),(w/2,th/2),(-w/2,th/2)]:
            rr=R+dr; px=rr*math.cos(a); py=rr*math.sin(a)
            vs.append((px,py*math.cos(tilt),cz+py*math.sin(tilt)+dz))
    for i in range(steps):
        b=i*4; n=(i+1)*4
        for k in range(4):
            fs.append((b+k,b+(k+1)%4,n+(k+1)%4,n+k))
    fs.append((3,2,1,0)); b=steps*4; fs.append((b,b+1,b+2,b+3))
    m=bpy.data.meshes.new(name); m.from_pydata(vs,[],fs); m.update()
    o=bpy.data.objects.new(name,m); bpy.context.collection.objects.link(o); return finish(o,MID)
# gaps at front-left, right, back-right like ref
for i,(a0,a1) in enumerate([(-160,-95),(-78,-18),(2,62),(80,140),(158,196)]):
    arc(f"halo_seg_{i}",math.radians(a0),math.radians(a1))

objs=[o for o in bpy.data.objects if o.type=='MESH']
verts_n=sum(len(o.data.vertices) for o in objs); polys=sum(len(o.data.polygons) for o in objs)
pts=[o.matrix_world@Vector(c) for o in objs for c in o.bound_box]
mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
print(f"PARTS={len(objs)} VERTS={verts_n} POLYS={polys} SIZE={tuple(round(v,3) for v in (mx-mn))}")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_head.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_head.glb"),export_format='GLB')

# --- Same renderer as apple-to-apple / grey-wire halo: Cycles, grey world, 3 area lights, ortho ---
grey=mat("Grey",(0.32)); dark=mat("Wire",(0.08))
for o in list(objs):
    o.data.materials.clear(); o.data.materials.append(grey)
    w=o.copy(); w.data=o.data.copy(); bpy.context.collection.objects.link(w)
    w.data.materials.clear(); w.data.materials.append(dark)
    mod=w.modifiers.new("wire","WIREFRAME"); mod.thickness=0.00045; mod.use_replace=True; mod.use_even_offset=True
center=(mn+mx)/2
world=bpy.data.worlds.new("W"); bpy.context.scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.18,0.18,0.20,1)
world.node_tree.nodes["Background"].inputs[1].default_value=1.0
for name,loc,energy,size_ in [("Key",(0.4,-0.5,0.6),8,0.4),("Fill",(-0.5,-0.3,0.2),4,0.5),("Rim",(0,0.5,0.5),6,0.4)]:
    ld=bpy.data.lights.new(name,'AREA'); ld.energy=energy; ld.shape='DISK'; ld.size=size_
    lo=bpy.data.objects.new(name,ld); bpy.context.collection.objects.link(lo); lo.location=center+Vector(loc)
    lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
cam_data=bpy.data.cameras.new("Cam"); cam_data.type='ORTHO'; cam_data.ortho_scale=0.62; cam_data.clip_end=10
cam=bpy.data.objects.new("Cam",cam_data); bpy.context.collection.objects.link(cam); bpy.context.scene.camera=cam
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.samples=16; scene.cycles.device='CPU'; scene.cycles.use_denoising=True
scene.render.resolution_x=560; scene.render.resolution_y=560
scene.view_settings.view_transform='Standard'; scene.view_settings.look='None'; scene.view_settings.exposure=0
views={"front":Vector((0,-1,0.10)),"back":Vector((0,1,0.10)),"left":Vector((-1,0,0.10)),"right":Vector((1,0,0.10))}
for name,dirv in views.items():
    d=dirv.normalized(); cam.location=center+d*1.4
    cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=os.path.join(OUT,f"head_{name}.png")
    bpy.ops.render.render(write_still=True); print("rendered",name)
print(f"BUILD_RENDER_SECONDS={time.time()-t0:.2f}")
