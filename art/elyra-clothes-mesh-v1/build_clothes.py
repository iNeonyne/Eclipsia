import bpy, math, os
from mathutils import Vector

OUT=os.path.expanduser("~/workspace/Eclipsia/art/elyra-clothes-mesh-v1")
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
for d in (bpy.data.meshes,bpy.data.curves,bpy.data.cameras,bpy.data.lights):
    pass

grey=bpy.data.materials.new("grey"); grey.use_nodes=True
grey.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.55,0.55,0.57,1)
grey.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=0.65
wire=bpy.data.materials.new("wire"); wire.use_nodes=True
wire.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.05,0.05,0.06,1)

def mesh_obj(name,verts,faces,solidify=0.0):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob)
    ob.data.materials.append(grey)
    if solidify:
        m=ob.modifiers.new("solid","SOLIDIFY"); m.thickness=solidify; m.offset=0
    for p in me.polygons: p.use_smooth=True
    return ob

# --- torso dress shell: elliptical rings, bust front (-Y), open back (+Y) above waist for 3 spine cores
sections=[ # z, rx, ry
 (1.50,0.070,0.055),(1.46,0.120,0.075),(1.40,0.155,0.090),(1.32,0.155,0.098),
 (1.24,0.135,0.088),(1.15,0.112,0.074),(1.06,0.104,0.070),(0.98,0.122,0.080),
 (0.90,0.150,0.095),(0.84,0.160,0.100),(0.78,0.150,0.095)]
N=36; verts=[]; faces=[]
for z,rx,ry in sections:
    for i in range(N):
        a=2*math.pi*i/N; x=rx*math.cos(a); y=ry*math.sin(a)
        # bust: two mounds front
        if y<0:
            for sx in (-0.075,0.075):
                g=math.exp(-((x-sx)**2)/0.0035-((z-1.29)**2)/0.004)
                y-=0.035*g
        verts.append((x,y,z))
for r in range(len(sections)-1):
    z=sections[r][0]
    for i in range(N):
        j=(i+1)%N; a=2*math.pi*(i+0.5)/N
        # open back: skip faces near +Y between shoulders and waist, width tapers
        if z>1.00 and math.sin(a)>0.30 and abs(math.cos(a))<0.75:
            continue
        faces.append((r*N+i,r*N+j,(r+1)*N+j,(r+1)*N+i))
# cap bottom hip ring inward-ish (simple fan to centre, hidden by panels)
c=len(verts); verts.append((0,0,0.80))
base=(len(sections)-1)*N
for i in range(N): faces.append((base+i,base+(i+1)%N,c))
mesh_obj("clothes_dress_torso",verts,faces,0.008)

# --- skirt panels: back wide + 2 side, NO centre front panel (lock), tattered pointed hems, above floor
def panel(name,center_top,width,length,yaw,tilt_out,tatter_seed):
    cols,rows=13,10; verts=[]; faces=[]
    ct=Vector(center_top)
    # local axes: u across, v down+outward
    u=Vector((math.cos(yaw),math.sin(yaw),0))
    out=Vector((-math.sin(yaw),math.cos(yaw),0))  # panel outward normal-ish
    for r in range(rows+1):
        t=r/rows
        for ci in range(cols):
            s=ci/(cols-1)-0.5
            # tattered hem: length varies by column, pointed spikes
            spike=0.82+0.28*abs(math.sin((ci+tatter_seed)*2.3))
            L=length*(spike if r==rows else 1.0)
            w=width*(0.75+0.45*t)
            p=ct+u*(s*w)+out*(tilt_out*t+0.012*math.sin(s*9+t*4))+Vector((0,0,-L*t))
            verts.append(tuple(p))
    for r in range(rows):
        for ci in range(cols-1):
            a=r*cols+ci; faces.append((a,a+1,a+cols+1,a+cols))
    return mesh_obj(name,verts,faces,0.006)

panel("clothes_skirt_back",(0,0.10,0.92),0.34,0.72,0,0.10,1)          # back, hem ~0.20-0.35
panel("clothes_skirt_side_L",(-0.155,0.01,0.92),0.24,0.62,math.pi/2,0.08,3)
panel("clothes_skirt_side_R",(0.155,0.01,0.92),0.24,0.62,math.pi/2,-0.08,5)
# short front hip flaps at sides only
panel("clothes_hip_flap_L",(-0.11,-0.085,0.90),0.11,0.17,0,-0.03,2)
panel("clothes_hip_flap_R",(0.11,-0.085,0.90),0.11,0.17,0,-0.03,4)

# --- tubes helper (gloves, trim)
def tube(name,p1,p2,r1,r2,seg=14):
    p1,p2=Vector(p1),Vector(p2); axis=(p2-p1).normalized()
    helper=Vector((0,0,1)) if abs(axis.z)<0.9 else Vector((1,0,0))
    u=axis.cross(helper).normalized(); v=axis.cross(u).normalized()
    verts=[];faces=[]
    for p,r in ((p1,r1),(p2,r2)):
        for i in range(seg):
            a=2*math.pi*i/seg; verts.append(tuple(p+(u*math.cos(a)+v*math.sin(a))*r))
    for i in range(seg):
        j=(i+1)%seg; faces.append((i,j,seg+j,seg+i))
    c=len(verts); verts.append(tuple(p2+axis*r2*0.6))
    for i in range(seg): faces.append((seg+i,seg+(i+1)%seg,c))
    return mesh_obj(name,verts,faces)

def torus(name,loc,major,minor,scale=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,major_segments=40,minor_segments=10,location=loc,rotation=rot)
    ob=bpy.context.object; ob.name=name; ob.scale=scale; ob.data.materials.append(grey)
    return ob

# collar, waist belt, chest seam
torus("clothes_collar",(0,0,1.495),0.075,0.016,scale=(1,0.82,1))
torus("clothes_belt",(0,0,1.02),0.116,0.016,scale=(1,0.68,0.8))
torus("clothes_hip_trim",(0,0,0.86),0.158,0.011,scale=(1,0.62,0.8))

# A-pose arms: upper-arm bands + long gloves (forearm sleeve + hand + fingers)
for side,s in (("L",-1),("R",1)):
    shoulder=(s*0.185,0,1.40); elbow=(s*0.335,0,1.14); wrist=(s*0.465,-0.01,0.90)
    # band around upper arm
    mid=tuple((Vector(shoulder)+Vector(elbow))/2)
    ang=math.atan2(elbow[0]-shoulder[0],-(elbow[2]-shoulder[2]))
    torus(f"clothes_arm_band_{side}",(s*0.245,0,1.325),0.058,0.016,rot=(0,s*2.62,0))
    tube(f"clothes_glove_sleeve_{side}",elbow,wrist,0.043,0.030)
    tube(f"clothes_glove_cuff_{side}",tuple(Vector(elbow)*0.85+Vector(wrist)*0.15),tuple(Vector(elbow)*0.72+Vector(wrist)*0.28),0.050,0.047)
    # hand: flattened tapered tube + 4 fingers + thumb
    hand_end=(s*0.525,-0.015,0.775)
    tube(f"clothes_glove_hand_{side}",wrist,hand_end,0.034,0.026)
    for f in range(4):
        fx=s*(0.515+f*0.008); fy=-0.028+f*0.016
        tube(f"clothes_glove_finger_{side}{f}",(fx,fy,0.785),(fx+s*0.012,fy,0.705-0.012*abs(f-1.5)),0.0085,0.006,seg=8)
    tube(f"clothes_glove_thumb_{side}",(s*0.50,-0.035,0.845),(s*0.485,-0.065,0.775),0.009,0.0065,seg=8)

# small hip chain beads (detail carrier, grey)
for side,s in (("L",-1),("R",1)):
    for i in range(7):
        t=i/6; loc=(s*(0.16-0.02*t),-0.055-0.02*math.sin(t*3),0.86-0.20*t)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.011,segments=10,ring_count=8,location=loc)
        ob=bpy.context.object; ob.name=f"clothes_hip_chain_{side}{i}"; ob.data.materials.append(grey)

# apply transforms/modifiers for clean export counts
bpy.ops.object.select_all(action='SELECT')
bpy.context.view_layer.objects.active=bpy.context.selected_objects[0]
bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)

clothes=[o for o in bpy.data.objects if o.type=='MESH']
print("PARTS",len(clothes),[o.name for o in clothes])
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_clothes.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_clothes.glb"),export_format='GLB',export_apply=True)

# wire duplicates for render only
for ob in list(clothes):
    dup=ob.copy(); dup.data=ob.data.copy(); dup.name=ob.name+"_wire"
    bpy.context.collection.objects.link(dup)
    dup.data.materials.clear(); dup.data.materials.append(wire)
    m=dup.modifiers.new("wire","WIREFRAME"); m.thickness=0.0016; m.use_replace=True

# scene / cameras / lights (same Cycles approach as head quad)
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.samples=10; scene.cycles.use_denoising=False
scene.cycles.device='CPU'; scene.render.resolution_x=480; scene.render.resolution_y=650
scene.world=bpy.data.worlds.new("w"); scene.world.use_nodes=True
scene.world.node_tree.nodes["Background"].inputs[0].default_value=(0.92,0.92,0.93,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value=0.9
bpy.ops.object.light_add(type='SUN',location=(2,-3,4)); bpy.context.object.data.energy=3
bpy.context.object.rotation_euler=(math.radians(50),0,math.radians(30))
bpy.ops.object.light_add(type='AREA',location=(-2,-2,2)); bpy.context.object.data.energy=250
views={"front":(0,-4,0.95),"back":(0,4,0.95),"left":(-4,0,0.95),"right":(4,0,0.95)}
for name,loc in views.items():
    bpy.ops.object.camera_add(location=loc)
    cam=bpy.context.object; cam.data.type='ORTHO'; cam.data.ortho_scale=1.85
    direction=Vector((0,0,0.92))-Vector(loc)
    cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
    scene.camera=cam
    scene.render.filepath=os.path.join(OUT,f"clothes_{name}.png")
    bpy.ops.render.render(write_still=True)
print("DONE")
