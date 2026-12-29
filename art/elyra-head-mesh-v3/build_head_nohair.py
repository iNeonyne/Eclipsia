import bpy, math, os, time, sys
from mathutils import Vector
t0=time.time()
OUT=os.path.expanduser("~/workspace/Eclipsia/art/elyra-head-mesh-v3")
LOOP=sys.argv[sys.argv.index("--")+1] if "--" in sys.argv else "loop1"
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name,g):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(g,g,g,1); b.inputs["Roughness"].default_value=0.55
    return m
FACE=mat("grey_face",0.42); DARK=mat("grey_dark",0.16); MID=mat("grey_mid",0.38)
def finish(o,m):
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def ellipsoid(name,scale,loc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc,
        rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def cone(name,r_tip,r_top,h,loc,m,scale=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=18,radius1=r_tip,radius2=r_top,depth=h,location=loc,
        rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def box(name,size,loc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.dimensions=size; return finish(o,m)

# --- Bald head: ring profile, front=-Y. Shorter chin, wider cheeks than v2 ---
# z, rx, ry, cy
profile=[
 (0.072,0.020,0.032,-0.010),(0.092,0.056,0.054,-0.006),(0.118,0.076,0.068,-0.001),
 (0.150,0.088,0.078,0.003),(0.188,0.096,0.084,0.007),(0.220,0.097,0.087,0.011),
 (0.252,0.093,0.082,0.015),(0.284,0.083,0.076,0.019),(0.310,0.066,0.066,0.021),
 (0.330,0.042,0.044,0.022),(0.340,0.016,0.018,0.022)]
SEG=36; verts=[]; faces=[]
for z,rx,ry,cy in profile:
    for i in range(SEG):
        a=2*math.pi*i/SEG
        x=rx*math.sin(a); y=cy-ry*math.cos(a)
        if y<cy-ry*0.45: y=cy-ry*0.45-(cy-ry*0.45-y)*0.72  # flatten face plane
        verts.append((x,y,z))
for r in range(len(profile)-1):
    for i in range(SEG):
        j=(i+1)%SEG
        faces.append((r*SEG+i,r*SEG+j,(r+1)*SEG+j,(r+1)*SEG+i))
verts.append((0,-0.010,0.064)); ci=len(verts)-1
for i in range(SEG): faces.append((ci,(i+1)%SEG,i))
verts.append((0,0.022,0.344)); ti=len(verts)-1; base=(len(profile)-1)*SEG
for i in range(SEG): faces.append((ti,base+i,base+(i+1)%SEG))
me=bpy.data.meshes.new("head"); me.from_pydata(verts,[],faces); me.update()
head=bpy.data.objects.new("head_bald",me); bpy.context.collection.objects.link(head); finish(head,FACE)

# features, grey only: taller almond eyes, small wedge nose
ellipsoid("eye_l",(0.022,0.002,0.010),(-0.040,-0.060,0.194),DARK,rot=(0,0,5))
ellipsoid("eye_r",(0.022,0.002,0.010),( 0.040,-0.060,0.194),DARK,rot=(0,0,-5))
box("brow_l",(0.040,0.004,0.004),(-0.041,-0.061,0.222),DARK,rot=(0,0,6))
box("brow_r",(0.040,0.004,0.004),( 0.041,-0.061,0.222),DARK,rot=(0,0,-6))
cone("nose",0.001,0.007,0.018,(0,-0.070,0.156),FACE,scale=(0.75,1,1),rot=(-78,0,0))
box("mouth",(0.022,0.004,0.005),(0,-0.061,0.118),MID)
ellipsoid("ear_l",(0.006,0.011,0.017),(-0.094,0.010,0.176),FACE)
ellipsoid("ear_r",(0.006,0.011,0.017),( 0.094,0.010,0.176),FACE)
cone("neck",0.034,0.027,0.090,(0,0.014,0.026),FACE,scale=(1,0.86,1))

ellipsoid("shoulders",(0.088,0.046,0.026),(0,0.016,-0.012),FACE)

# --- Broken segmented halo, thicker, tapered ends ---
def arc(name,a0,a1,R=0.108,cz=0.402,tilt=math.radians(17),w=0.021,th=0.008):
    steps=12; vs=[]; fs=[]
    for i in range(steps+1):
        t=i/steps; a=a0+(a1-a0)*t
        taper=0.55+0.45*math.sin(math.pi*min(max(t,0.02),0.98))**0.5
        for dr,dz in [(-w/2,-th/2),(w/2,-th/2),(w/2,th/2),(-w/2,th/2)]:
            rr=R+dr*taper; px=rr*math.cos(a); py=rr*math.sin(a)
            vs.append((px,py*math.cos(tilt),cz+py*math.sin(tilt)+dz*taper))
    for i in range(steps):
        b=i*4; n=(i+1)*4
        for k in range(4): fs.append((b+k,b+(k+1)%4,n+(k+1)%4,n+k))
    fs.append((3,2,1,0)); b=steps*4; fs.append((b,b+1,b+2,b+3))
    m=bpy.data.meshes.new(name); m.from_pydata(vs,[],fs); m.update()
    o=bpy.data.objects.new(name,m); bpy.context.collection.objects.link(o); return finish(o,MID)
for i,(a0,a1) in enumerate([(-160,-95),(-78,-18),(2,62),(80,140),(158,196)]):
    arc(f"halo_seg_{i}",math.radians(a0),math.radians(a1))

objs=[o for o in bpy.data.objects if o.type=='MESH']
verts_n=sum(len(o.data.vertices) for o in objs); polys=sum(len(o.data.polygons) for o in objs)
pts=[o.matrix_world@Vector(c) for o in objs for c in o.bound_box]
mn=Vector((min(p[i] for p in pts) for i in range(3))); mx=Vector((max(p[i] for p in pts) for i in range(3)))
print(f"PARTS={len(objs)} VERTS={verts_n} POLYS={polys} SIZE={tuple(round(v,3) for v in (mx-mn))}")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_head_nohair.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_head_nohair.glb"),export_format='GLB')

# same Cycles grey-wire renderer
grey=mat("Grey",0.32); dark=mat("Wire",0.08)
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
cam_data=bpy.data.cameras.new("Cam"); cam_data.type='ORTHO'; cam_data.ortho_scale=0.60; cam_data.clip_end=10
cam=bpy.data.objects.new("Cam",cam_data); bpy.context.collection.objects.link(cam); bpy.context.scene.camera=cam
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.samples=8; scene.cycles.device='CPU'; scene.cycles.use_denoising=True
scene.render.resolution_x=480; scene.render.resolution_y=480
scene.view_settings.view_transform='Standard'; scene.view_settings.look='None'; scene.view_settings.exposure=0
os.makedirs(os.path.join(OUT,"loops"),exist_ok=True)
for name,dirv in {"front":Vector((0,-1,0.10)),"back":Vector((0,1,0.10)),"left":Vector((-1,0,0.10)),"right":Vector((1,0,0.10))}.items():
    d=dirv.normalized(); cam.location=center+d*1.4
    cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=os.path.join(OUT,"loops",f"{LOOP}_{name}.png")
    bpy.ops.render.render(write_still=True); print("rendered",name)
print(f"BUILD_RENDER_SECONDS={time.time()-t0:.2f}")
