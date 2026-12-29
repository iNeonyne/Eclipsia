"""Elyra halo DETAILED, Blender CLI (no MCP). Same spec as Marmor detailed:
ring outer Ø0.240 tube Ø0.013 tilt20, beveled star+3 thorns, 36 beads,
2 engraved grooves + 24 ticks, crimson gem+bezel. Candidate only."""
import bpy, math, time, os
from mathutils import Vector
t0=time.time()
out=os.path.expanduser("~/workspace/Eclipsia/art/elyra-halo-blender-cli/detailed")
os.makedirs(out,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
R,TUBE,TILT=0.1135,0.0065,math.radians(20)
def srgb(c): return tuple(((v+0.055)/1.055)**2.4 if v>0.04045 else v/12.92 for v in c)+(1.0,)
def mat(name,color,metal,rough,emis):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=srgb(color)
    b.inputs["Metallic"].default_value=metal; b.inputs["Roughness"].default_value=rough
    b.inputs["Emission Color"].default_value=srgb(emis); b.inputs["Emission Strength"].default_value=1.0
    return m
gold=mat("halo_gold",(0.85,0.66,0.34),0.65,0.30,(0.25,0.15,0.03))
dark=mat("engraved_dark_gold",(0.52,0.38,0.18),0.70,0.42,(0.06,0.03,0.0))
gemm=mat("crimson_gem",(0.62,0.05,0.10),0.10,0.15,(0.35,0.02,0.04))
groups={"gold":[],"dark":[],"gem":[]}
def add(o,g,smooth=True):
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    groups[g].append(o); return o
def bevel(o,w):
    mod=o.modifiers.new("bev",'BEVEL'); mod.width=w; mod.segments=2
    bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier=mod.name)
# ring
bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=TUBE,major_segments=128,minor_segments=32,rotation=(TILT,0,0))
add(bpy.context.active_object,"gold")
# star extruded outline in XZ, thickness Y, bevel
outline=[(0,0.017),(0.0034,0.0034),(0.0085,0),(0.0034,-0.0034),(0,-0.017),(-0.0034,-0.0034),(-0.0085,0),(-0.0034,0.0034)]
c=Vector((0,0.1067,0.0496)); verts=[]
for y in (-0.0028,0.0028): verts+=[(c.x+x,c.y+y,c.z+z) for x,z in outline]
n=len(outline); faces=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
faces+=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
me=bpy.data.meshes.new("Star"); me.from_pydata(verts,[],faces); me.update()
star=bpy.data.objects.new("Star",me); bpy.context.collection.objects.link(star)
bpy.context.view_layer.objects.active=star; bevel(star,0.0007); add(star,"gold",smooth=False)
# thorns
for loc in [(0,-0.1067,-0.0354),(-0.1135,0,0.0034),(0.1135,0,0.0034)]:
    bpy.ops.mesh.primitive_cone_add(radius1=0.0042,radius2=0.0004,depth=0.014,vertices=12,location=loc)
    o=bpy.context.active_object; bevel(o,0.0004); add(o,"gold")
# 36 beads on tilted outer edge
for i in range(36):
    a=math.radians(i*10); rr=0.1185
    loc=(rr*math.cos(a),rr*math.sin(a)*math.cos(TILT),rr*math.sin(a)*math.sin(TILT))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0029,segments=10,ring_count=8,location=loc)
    add(bpy.context.active_object,"gold")
# grooves
normal=Vector((0,-math.sin(TILT),math.cos(TILT)))
for s in (1,-1):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=0.0011,major_segments=128,minor_segments=10,
        location=tuple(normal*0.0059*s),rotation=(TILT,0,0))
    add(bpy.context.active_object,"dark")
# 24 ticks on top surface
for i in range(24):
    a=math.radians(i*15+7.5)
    p=Vector((R*math.cos(a),R*math.sin(a)*math.cos(TILT),R*math.sin(a)*math.sin(TILT)))+normal*0.0062
    bpy.ops.mesh.primitive_cube_add(size=1,location=tuple(p))
    o=bpy.context.active_object; o.dimensions=(0.0045,0.0012,0.0012)
    o.rotation_euler=(TILT,0,a)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.transform_apply(scale=True)
    add(o,"dark",smooth=False)
# gem + bezel
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0042,segments=8,ring_count=6,location=(0,0.1035,0.0505))
o=bpy.context.active_object; o.scale=(0.75,0.45,1.25); add(o,"gem",smooth=False)
bpy.ops.mesh.primitive_torus_add(major_radius=0.0046,minor_radius=0.0012,major_segments=24,minor_segments=10,
    location=(0,0.1038,0.0505),rotation=(math.radians(90),0,0))
o=bpy.context.active_object; o.scale=(0.8,1.3,1); add(o,"gold")
# join per material = 3 draw calls
mats={"gold":gold,"dark":dark,"gem":gemm}; finals=[]
for g,objs in groups.items():
    for o in objs: o.data.materials.append(mats[g])
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
    bpy.ops.object.join(); o=bpy.context.active_object; o.name="Halo_"+g; finals.append(o)
    print(g,"verts",len(o.data.vertices),"polys",len(o.data.polygons))
# scene/render quad panels F/R/T/ISO, light bg like Marmor
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.device='CPU'
sc.cycles.use_denoising=True; sc.render.resolution_x=512; sc.render.resolution_y=512
sc.view_settings.view_transform='Standard'
w=bpy.data.worlds.new("W"); sc.world=w; w.use_nodes=True
bg=w.node_tree.nodes["Background"]; bg.inputs[0].default_value=(0.92,0.93,0.95,1); bg.inputs[1].default_value=1.0
def aim(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,e in [((0.6,-0.8,0.7),8),((-0.7,-0.4,0.2),4.5),((0,0.8,0.6),7)]:
    bpy.ops.object.light_add(type='AREA',location=loc); li=bpy.context.active_object
    li.data.energy=e; li.data.shape='DISK'; li.data.size=0.6; aim(li,(0,0,0))
bpy.ops.object.camera_add(); cam=bpy.context.active_object; sc.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=0.285
views={"front":(0,-1,0.01),"right":(1,0,0.01),"top":(0,0.001,1),"iso":(0.65,-0.65,0.55)}
for name,loc in views.items():
    cam.location=loc; aim(cam,(0,0,0.01))
    sc.render.filepath=os.path.join(out,f"panel_{name}.png"); bpy.ops.render.render(write_still=True)
bpy.ops.object.select_all(action='DESELECT')
for o in finals: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(out,"halo_detailed.glb"),export_format='GLB',use_selection=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,"halo_detailed.blend"))
print(f"BUILD_RENDER_EXPORT_SECONDS={time.time()-t0:.1f}")
