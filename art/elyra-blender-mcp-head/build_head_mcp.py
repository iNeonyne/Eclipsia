import bpy, math, os
from mathutils import Vector
OUT="/home/hatch/workspace/Eclipsia/art/elyra-blender-mcp-head"
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def mat(name,c):
    m=bpy.data.materials.new(name); m.use_nodes=True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(*c,1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=0.7
    return m
GREY=mat("Grey",(0.62,0.62,0.62)); DARK=mat("Dark",(0.15,0.15,0.15)); WIRE=mat("Wire",(0.05,0.05,0.05))
parts=[]
def ball(loc,scale,m=GREY):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc)
    o=bpy.context.active_object; o.scale=scale; o.data.materials.append(m); parts.append(o); return o
def cone(loc,r1,r2,depth,m=GREY,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=r1,radius2=r2,depth=depth,location=loc,rotation=rot)
    o=bpy.context.active_object; o.data.materials.append(m); parts.append(o); return o
def tube(p1,p2,r,m=GREY):
    p1,p2=Vector(p1),Vector(p2); d=p2-p1
    bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=r,depth=d.length,location=(p1+p2)/2,rotation=d.to_track_quat('Z','Y').to_euler())
    o=bpy.context.active_object; o.data.materials.append(m); parts.append(o); return o
# face + neck (front = -Y for camera ease: features at y<0)
ball((0,0,0),(0.105,0.115,0.13))                 # head oval
ball((0,0.01,-0.16),(0.04,0.04,0.06))            # neck
cone((0,-0.115,-0.02),0.012,0.002,0.04,rot=(math.radians(-90),0,0))  # nose
for s in (-1,1):
    ball((0.042*s,-0.108,-0.015),(0.022,0.01,0.03),DARK)   # eyes
    tube((0.115*s,-0.02,0.05),(0.13*s,-0.01,-0.22),0.032)  # side locks
    ball((0.13*s,-0.01,-0.24),(0.032,0.032,0.05))
    tube((0.06*s,0.10,0.04),(0.075*s,0.09,-0.20),0.03)     # back strands
# hair cap + fringe cones
ball((0,0.025,0.045),(0.125,0.13,0.135))
for i,x in enumerate((-0.075,-0.038,0,0.038,0.075)):
    cone((x,-0.105,0.045),0.026,0.002,0.09,rot=(math.pi,0,0))  # fringe points down
# halo
bpy.ops.mesh.primitive_torus_add(major_radius=0.115,minor_radius=0.011,location=(0,0,0.24))
o=bpy.context.active_object; o.data.materials.append(GREY); parts.append(o)
# scarf cowl hint
bpy.ops.mesh.primitive_torus_add(major_radius=0.085,minor_radius=0.035,location=(0,0,-0.20))
o=bpy.context.active_object; o.data.materials.append(GREY); parts.append(o)
# wireframe copies
for o in list(parts):
    w=o.copy(); w.data=o.data.copy(); bpy.context.collection.objects.link(w)
    w.data.materials.clear(); w.data.materials.append(WIRE)
    mod=w.modifiers.new("wire","WIREFRAME"); mod.thickness=0.0016
for o in parts:
    for p in o.data.polygons: p.use_smooth=True
print("PARTS",len(parts),"verts",sum(len(o.data.vertices) for o in parts))
# scene/render
sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.device='CPU'
sc.render.resolution_x=512; sc.render.resolution_y=512
sc.render.film_transparent=False
w=bpy.data.worlds.new("W"); sc.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.9,0.9,0.9,1)
w.node_tree.nodes["Background"].inputs[1].default_value=1.0
bpy.ops.object.light_add(type='SUN',location=(2,-3,4),rotation=(math.radians(50),0,math.radians(20)))
bpy.context.active_object.data.energy=3
bpy.ops.object.camera_add()
cam=bpy.context.active_object; sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=0.85
views={"front":(0,-3,0),"right":(3,0,0),"back":(0,3,0),"3q":(2.1,-2.1,0.6)}
for name,loc in views.items():
    cam.location=loc
    cam.rotation_euler=(Vector((0,0,-0.02))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=os.path.join(OUT,f"head_{name}.png")
    bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_head_mcp.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_head_mcp.glb"),export_format='GLB')
print("DONE")
