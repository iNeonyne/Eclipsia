import bpy, math, os
from mathutils import Vector
BASE=os.path.expanduser("~/workspace/Eclipsia/art/elyra-parts-mesh-v1")
HALO_GLB=os.path.expanduser("~/workspace/Eclipsia/art/elyra-halo-test/marmor/broken-segmented/halo_broken_segmented.glb")
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name,color,rough=0.5,metal=0.0,emit=None,estr=0.0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*color,1)
    b.inputs["Roughness"].default_value=rough
    b.inputs["Metallic"].default_value=metal
    if emit:
        try:
            b.inputs["Emission Color"].default_value=(*emit,1)
            b.inputs["Emission Strength"].default_value=estr
        except Exception: pass
    return m
PURPLE=mat("scarf_purple",(0.23,0.05,0.42),0.82)
PURPLE_D=mat("scarf_purple_dark",(0.14,0.03,0.27),0.88)
CRYSTAL=mat("dagger_crystal",(0.72,0.86,1.0),0.16,0.05,(0.35,0.65,1.0),0.55)
CRACK=mat("dagger_crack_glow",(1,1,1),0.3,0,(1,1,1),2.2)
GOLD=mat("dagger_gold",(0.74,0.56,0.30),0.38,0.68,(0.20,0.12,0.02),0.4)
GRIP=mat("dagger_grip",(0.05,0.04,0.07),0.75)

def finish(o,name,material=None,smooth=True):
    o.name=name
    if material:
        o.data.materials.clear();o.data.materials.append(material)
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    return o

# ---------- SCARF ----------
scarf=[]
# 3 wrap loops, flattened tori, slight tilts
for i,(z,maj,minor,tilt,sx) in enumerate([(1.505,0.108,0.043,4,1.18),(1.462,0.120,0.041,-5,1.22),(1.420,0.126,0.036,7,1.25)]):
    bpy.ops.mesh.primitive_torus_add(major_radius=maj,minor_radius=minor,major_segments=40,minor_segments=12,location=(0,0.005,z),rotation=(math.radians(tilt),math.radians(3 if i%2 else -3),0))
    o=bpy.context.object;o.scale=(sx,0.92,0.60)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    scarf.append(finish(o,f"SCARF_wrap_{i+1}",PURPLE if i!=1 else PURPLE_D))
# knot front-left
bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1,location=(-0.105,-0.085,1.452))
o=bpy.context.object;o.scale=(0.055,0.040,0.045);o.rotation_euler=(0.3,0.2,0.6)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
scarf.append(finish(o,"SCARF_knot",PURPLE))

def ribbon(name,path,width0,width1,fold_amp=0.018,thick=0.007,material=PURPLE,notches=(0,0.05,0.015,0.09,0.03,0.065,0)):
    # path: list of Vector centers top->bottom; width across X, folds in Y, manual thickness in Y
    rows=len(path);cols=7;verts=[];faces=[]
    for side in (-thick/2,thick/2):
        for r,c in enumerate(path):
            t=r/(rows-1);w=(width0*(1-t)+width1*t)
            if t>0.86:w*=1-(t-0.86)/0.14*0.35
            for k in range(cols):
                u=k/(cols-1)-0.5
                x=c.x+u*w
                y=c.y+side+math.sin(u*math.pi*3+t*5.0)*fold_amp*(0.4+0.6*t)
                z=c.z
                if r==rows-1:z+=notches[k]  # tattered hem
                verts.append((x,y,z))
    def idx(side,r,k):return side*rows*cols+r*cols+k
    for r in range(rows-1):
        for k in range(cols-1):
            faces.append((idx(0,r,k),idx(0,r,k+1),idx(0,r+1,k+1),idx(0,r+1,k)))
            faces.append((idx(1,r,k+1),idx(1,r,k),idx(1,r+1,k),idx(1,r+1,k+1)))
    for r in range(rows-1):
        faces.append((idx(0,r,0),idx(0,r+1,0),idx(1,r+1,0),idx(1,r,0)))
        faces.append((idx(0,r,cols-1),idx(1,r,cols-1),idx(1,r+1,cols-1),idx(0,r+1,cols-1)))
    for k in range(cols-1):
        faces.append((idx(0,0,k+1),idx(0,0,k),idx(1,0,k),idx(1,0,k+1)))
        faces.append((idx(0,rows-1,k),idx(0,rows-1,k+1),idx(1,rows-1,k+1),idx(1,rows-1,k)))
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    return finish(o,name,material)

def tail_path(x0,x1,y0,y1,z0,z1,n=26,sway=0.03):
    p=[]
    for i in range(n):
        t=i/(n-1);e=t*t*(3-2*t)
        p.append(Vector((x0+(x1-x0)*e+math.sin(t*4.2)*sway*t,
                         y0+(y1-y0)*e+math.sin(t*5.1+1)*0.018*t,
                         z0+(z1-z0)*t)))
    return p
scarf.append(ribbon("SCARF_tail_back_left",tail_path(-0.085,-0.175,0.085,0.150,1.46,0.30),0.135,0.165,0.020))
scarf.append(ribbon("SCARF_tail_back_right",tail_path(0.085,0.180,0.085,0.145,1.46,0.36,sway=-0.026),0.135,0.160,0.020,material=PURPLE_D))
scarf.append(ribbon("SCARF_tail_front_left",tail_path(-0.115,-0.185,-0.075,-0.115,1.44,0.42,sway=0.02),0.110,0.140,0.016))

# ---------- HALO (reuse approved broken-segmented mesh, scaled to art) ----------
before=set(bpy.context.scene.objects)
bpy.ops.import_scene.gltf(filepath=HALO_GLB)
halo=[o for o in bpy.context.scene.objects if o not in before and o.type=='MESH']
for i,o in enumerate(halo):
    o.name=f"HALO_segmented_{i+1}"
    o.scale=(1.38,1.38,1.38);o.location=(0,0.01,1.865)
bpy.ops.object.select_all(action='DESELECT')
for o in halo:o.select_set(True)
bpy.context.view_layer.objects.active=halo[0]
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)

# ---------- DAGGERS ----------
def blade_mesh(name):
    # diamond cross-section, blade +Z, length 0.36 from z=0.055
    secs=[(0.055,0.016,0.007),(0.10,0.026,0.010),(0.20,0.024,0.009),(0.30,0.018,0.007),(0.38,0.010,0.0045)]
    verts=[];faces=[]
    for z,hw,ht in secs:
        verts += [(-hw,0,z),(0,-ht,z),(hw,0,z),(0,ht,z)]
    tip=len(verts);verts.append((0,0,0.435))
    for r in range(len(secs)-1):
        for k in range(4):
            faces.append((r*4+k,r*4+(k+1)%4,(r+1)*4+(k+1)%4,(r+1)*4+k))
    base=(len(secs)-1)*4
    for k in range(4):faces.append((base+k,base+(k+1)%4,tip))
    faces.append((3,2,1,0))
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    return finish(o,name,CRYSTAL,smooth=False)

def make_dagger(prefix):
    parts=[blade_mesh(prefix+"_blade")]
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=0.045,radius2=0.018,depth=0.035,location=(0,0,0.045),rotation=(0,0,math.radians(45)))
    o=bpy.context.object;o.scale=(1.25,0.55,1);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    parts.append(finish(o,prefix+"_guard",GOLD,smooth=False))
    bpy.ops.mesh.primitive_cylinder_add(vertices=14,radius=0.0155,depth=0.105,location=(0,0,-0.025))
    parts.append(finish(bpy.context.object,prefix+"_grip",GRIP))
    for i,z in enumerate((-0.062,-0.032,-0.002,0.026)):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.0165,minor_radius=0.0032,major_segments=18,minor_segments=6,location=(0,0,z))
        parts.append(finish(bpy.context.object,f"{prefix}_wrap_{i+1}",GOLD))
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=0.020,radius2=0.001,depth=0.045,location=(0,0,-0.098),rotation=(math.pi,0,math.radians(45)))
    o=bpy.context.object;o.scale=(1,0.6,1);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    parts.append(finish(o,prefix+"_pommel_crystal",CRYSTAL,smooth=False))
    # glowing crack strips embedded on front ridge
    for i,(x,z,rz,l) in enumerate([(-0.006,0.16,0.35,0.075),(0.007,0.24,-0.3,0.065),(-0.004,0.315,0.28,0.05)]):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,-0.0085,z),rotation=(0,rz,0))
        o=bpy.context.object;o.scale=(0.0016,0.0016,l/2)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        parts.append(finish(o,f"{prefix}_crack_{i+1}",CRACK,smooth=False))
    return parts

dagger_single=make_dagger("DAGGER")

def export(objs,path):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True)
    print("EXPORT",path,len(objs))

export(dagger_single,os.path.join(BASE,"elyra_dagger_single.glb"))
# duplicate -> pair in character space, blade down-forward at hand height
pair=[]
for side,x,tilt in [("L",-0.335,10),("R",0.335,-10)]:
    if side=="L":
        parts=dagger_single
        for o in parts:o.name=o.name.replace("DAGGER_","DAGGER_L_")
    else:
        parts=[]
        for o in dagger_single:
            n=o.copy();n.data=o.data.copy();bpy.context.collection.objects.link(n)
            n.name=o.name.replace("DAGGER_L_","DAGGER_R_");parts.append(n)
    # parent to empty for transform
    bpy.ops.object.empty_add(location=(x,-0.03,0.92))
    emp=bpy.context.object;emp.name=f"DAGGER_{side}_socket"
    emp.rotation_euler=(math.radians(168),math.radians(tilt),math.radians(-tilt*0.7))
    for o in parts:o.parent=emp
    pair+=parts
export(scarf,os.path.join(BASE,"elyra_scarf.glb"))
export(halo,os.path.join(BASE,"elyra_halo.glb"))
export(pair,os.path.join(BASE,"elyra_daggers_pair.glb"))
export(scarf+halo+pair,os.path.join(BASE,"elyra_scarf_halo_daggers.glb"))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,"elyra_scarf_halo_daggers.blend"))

for label,objs in [("scarf",scarf),("halo",halo),("daggers_pair",pair)]:
    v=sum(len(o.data.vertices) for o in objs);p=sum(len(o.data.polygons) for o in objs)
    pts=[]
    for o in objs:
        for c in o.bound_box:pts.append(o.matrix_world@Vector(c))
    mn=[min(q[i] for q in pts) for i in range(3)];mx=[max(q[i] for q in pts) for i in range(3)]
    print(f"STATS {label} parts={len(objs)} verts={v} polys={p} dims={[round(mx[i]-mn[i],3) for i in range(3)]} min={[round(x,3) for x in mn]} max={[round(x,3) for x in mx]}")

# ---------- GREY WIRE RENDER (same Cycles setup) ----------
grey=mat("Grey",(0.32,0.32,0.32),0.5,0.05);dark=mat("Wire",(0.07,0.07,0.07),0.6)
allmesh=scarf+halo+pair
for o in list(allmesh):
    o.data.materials.clear();o.data.materials.append(grey)
    w=o.copy();w.data=o.data.copy();bpy.context.collection.objects.link(w)
    w.data.materials.clear();w.data.materials.append(dark)
    mod=w.modifiers.new("wire","WIREFRAME");mod.thickness=0.0011;mod.use_replace=True;mod.use_even_offset=True
world=bpy.data.worlds.new("W");bpy.context.scene.world=world;world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.18,0.18,0.20,1)
center=Vector((0,0,1.02))
for name,loc,e,s in [("Key",(0.9,-1.2,2.0),30,0.9),("Fill",(-1.1,-0.7,1.2),14,1.1),("Rim",(0,1.2,1.8),20,0.9)]:
    ld=bpy.data.lights.new(name,'AREA');ld.energy=e;ld.shape='DISK';ld.size=s
    lo=bpy.data.objects.new(name,ld);bpy.context.collection.objects.link(lo);lo.location=loc
    lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new("Cam");cd.type='ORTHO';cd.ortho_scale=2.25;cd.clip_end=20
cam=bpy.data.objects.new("Cam",cd);bpy.context.collection.objects.link(cam);bpy.context.scene.camera=cam
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=28;sc.cycles.device='CPU';sc.cycles.use_denoising=True
sc.render.resolution_x=620;sc.render.resolution_y=620
sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=0
for name,d in [("front",Vector((0,-1,0.06))),("back",Vector((0,1,0.06))),("left",Vector((-1,0,0.06))),("iso",Vector((0.72,-0.72,0.42)))]:
    cam.location=center+d.normalized()*4
    cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=os.path.join(BASE,f"grey_wire_{name}.png")
    bpy.ops.render.render(write_still=True);print("RENDER",name)
