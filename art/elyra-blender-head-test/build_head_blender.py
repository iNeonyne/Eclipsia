import bpy, math, os, time
from mathutils import Vector
t0=time.time()
OUT=os.path.expanduser("~/workspace/Eclipsia/art/elyra-blender-head-test")
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

def mat(name,grey):
    m=bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; bsdf=nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value=(grey,grey,grey,1)
    bsdf.inputs["Roughness"].default_value=0.85
    # wireframe overlay in shader
    wire=nt.nodes.new("ShaderNodeWireframe"); wire.inputs["Size"].default_value=0.0012
    mix=nt.nodes.new("ShaderNodeMixShader")
    dark=nt.nodes.new("ShaderNodeBsdfDiffuse"); dark.inputs["Color"].default_value=(0.08,0.09,0.11,1)
    out=nt.nodes["Material Output"]
    nt.links.new(wire.outputs["Fac"],mix.inputs["Fac"])
    nt.links.new(bsdf.outputs["BSDF"],mix.inputs[1])
    nt.links.new(dark.outputs["BSDF"],mix.inputs[2])
    nt.links.new(mix.outputs["Shader"],out.inputs["Surface"])
    return m
FACE=mat("grey_face",0.68); HAIR=mat("grey_hair",0.58); DARK=mat("grey_dark",0.45); MID=mat("grey_mid",0.62)

def finish(o,m):
    if m: o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def ellipsoid(name,scale,loc,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,location=loc)
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def cone(name,r1,r2,h,loc,m,scale=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=r1,radius2=r2,depth=h,location=loc,
        rotation=tuple(math.radians(a) for a in rot))
    o=bpy.context.active_object; o.name=name; o.scale=scale; return finish(o,m)
def box(name,size,loc,m):
    bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.active_object; o.name=name
    o.dimensions=size; return finish(o,m)
def cut(obj,scale,loc):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,location=loc)
    c=bpy.context.active_object; c.scale=scale
    bpy.context.view_layer.objects.active=obj
    mod=obj.modifiers.new("cut","BOOLEAN"); mod.operation='DIFFERENCE'; mod.object=c
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(c,do_unlink=True)

# Same proportions/coords as Sculta test. Front = -Y.
ellipsoid("face",(0.102,0.092,0.128),(0,0.004,0.175),FACE)
cone("jaw",0.026,0.082,0.140,(0,0.002,0.092),FACE,scale=(1,0.78,1))
cone("nose",0.009,0.001,0.026,(0,-0.084,0.134),FACE,rot=(-90,0,0))
ellipsoid("eye_l",(0.024,0.008,0.014),(-0.042,-0.080,0.176),DARK)
ellipsoid("eye_r",(0.024,0.008,0.014),(0.042,-0.080,0.176),DARK)
box("mouth",(0.026,0.006,0.007),(0,-0.062,0.082),MID)
ellipsoid("ear_l",(0.018,0.030,0.042),(-0.104,0.004,0.155),FACE)
ellipsoid("ear_r",(0.018,0.030,0.042),(0.104,0.004,0.155),FACE)
cap=ellipsoid("hair_cap",(0.128,0.122,0.142),(0,0.028,0.215),HAIR); cut(cap,(0.104,0.100,0.132),(0,-0.038,0.150))
back=ellipsoid("hair_back",(0.126,0.105,0.165),(0,0.052,0.150),HAIR); cut(back,(0.105,0.100,0.150),(0,-0.045,0.145))
fringe=[("fringe_c",0.027,0.105,(0.004,-0.096,0.262),(-8,0,0)),
("fringe_l1",0.026,0.100,(-0.045,-0.092,0.266),(-8,0,9)),
("fringe_r1",0.026,0.110,(0.052,-0.090,0.258),(-8,0,-10)),
("fringe_l2",0.024,0.095,(-0.086,-0.076,0.262),(-6,0,18)),
("fringe_r2",0.024,0.100,(0.090,-0.074,0.258),(-6,0,-18))]
for n,r,h,loc,rot in fringe: cone(n,0.003,r,h,loc,HAIR,scale=(1.35,0.30,1),rot=rot)
for n,loc,rz in [("lock_l",(-0.122,-0.018,0.145),5),("lock_r",(0.122,-0.018,0.145),-5)]:
    cone(n,0.004,0.032,0.250,loc,HAIR,scale=(0.48,0.85,1),rot=(0,0,rz))
for n,loc,rz in [("lock_l2",(-0.108,-0.052,0.140),9),("lock_r2",(0.108,-0.052,0.140),-9)]:
    cone(n,0.003,0.028,0.220,loc,HAIR,scale=(0.70,0.80,1),rot=(0,0,rz))
for n,loc,h in [("back_s1",(-0.070,0.112,0.125),0.240),("back_s2",(0,0.122,0.120),0.260),("back_s3",(0.070,0.112,0.125),0.240)]:
    cone(n,0.003,0.035,h,loc,HAIR,scale=(1,0.55,1))
# ahoge tube
pts=[(0.010,0.010,0.348),(0.030,0.004,0.392),(0.062,-0.006,0.402),(0.082,-0.014,0.378)]
cu=bpy.data.curves.new("ahoge","CURVE"); cu.dimensions='3D'; cu.bevel_depth=0.007; cu.bevel_resolution=3
sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
for p,co in zip(sp.points,pts): p.co=(*co,1)
ah=bpy.data.objects.new("ahoge",cu); bpy.context.collection.objects.link(ah); cu.materials.append(HAIR)
# halo
bpy.ops.mesh.primitive_torus_add(major_radius=0.104,minor_radius=0.008,major_segments=48,minor_segments=12,
    location=(0,0.010,0.435),rotation=(math.radians(7),0,0))
finish(bpy.context.active_object,MID); bpy.context.active_object.name="halo"
# neck stub
cone("neck",0.035,0.040,0.070,(0,0.01,0.005),FACE)

verts=sum(len(o.data.vertices) for o in bpy.data.objects if o.type=='MESH')
polys=sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH')
print(f"PARTS={len([o for o in bpy.data.objects if o.type in ('MESH','CURVE')])} VERTS={verts} POLYS={polys}")

scene=bpy.context.scene
scene.render.engine='CYCLES'; scene.cycles.samples=16; scene.cycles.device='CPU'
scene.cycles.use_denoising=True
scene.render.resolution_x=640; scene.render.resolution_y=640; scene.render.resolution_percentage=100
scene.world=bpy.data.worlds.new("W"); scene.world.use_nodes=True
scene.world.node_tree.nodes["Background"].inputs[0].default_value=(0.92,0.93,0.95,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value=0.9
# sun
bpy.ops.object.light_add(type='SUN',location=(1,-2,3),rotation=(math.radians(50),0,math.radians(-25)))
bpy.context.active_object.data.energy=2.5
bpy.ops.object.camera_add(); cam=bpy.context.active_object; scene.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=0.62
target=Vector((0,0,0.22))
views={"front":(0,-2,0.22),"right":(2,0,0.22),"top":(0,0.001,2.22),"iso":(1.2,-1.5,0.85)}
for name,loc in views.items():
    cam.location=loc
    cam.rotation_euler=(target-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if name=="iso": cam.data.ortho_scale=0.68
    else: cam.data.ortho_scale=0.62
    scene.render.filepath=os.path.join(OUT,f"head_{name}.png")
    bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_head_blender.blend"))
# export GLB (apply modifiers, grey)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_head_blender.glb"),export_format='GLB')
print(f"BUILD_RENDER_SECONDS={time.time()-t0:.2f}")
