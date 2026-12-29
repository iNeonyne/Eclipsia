import bpy, math, os, time
from mathutils import Vector
t0=time.time()
OUT="/home/hatch/workspace/Eclipsia/art/elyra-halo-test/blender-mcp"
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def mat(n,c):
 m=bpy.data.materials.new(n); m.use_nodes=True
 b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=0.65
 return m
GREY=mat("Grey",(0.62,0.62,0.62)); WIRE=mat("Wire",(0.05,0.05,0.05))
# Halo 1:1 from turnaround: thin ring, diameter ~0.92x hair width, front ellipse h/w~0.34 => tilt 20deg from horizontal, tiny spike at top/back point
parts=[]
bpy.ops.mesh.primitive_torus_add(major_segments=96,minor_segments=16,major_radius=0.115,minor_radius=0.004,location=(0,0,0),rotation=(math.radians(20),0,0))
ring=bpy.context.active_object; ring.name="Elyra_Halo"; ring.data.materials.append(GREY); parts.append(ring)
# spike at back/top point of tilted ring: y=+R*cos20, z=+R*sin20
bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=0.007,radius2=0.0,depth=0.022,location=(0,0.115*math.cos(math.radians(20)),0.115*math.sin(math.radians(20))+0.008),rotation=(0,0,math.radians(45)))
spike=bpy.context.active_object; spike.name="Elyra_Halo_Spike"; spike.data.materials.append(GREY); parts.append(spike)
for o in list(parts):
 w=o.copy(); w.data=o.data.copy(); bpy.context.collection.objects.link(w)
 w.data.materials.clear(); w.data.materials.append(WIRE)
 mod=w.modifiers.new("wire","WIREFRAME"); mod.thickness=0.0012
 for p in o.data.polygons: p.use_smooth=True
print("PARTS",len(parts),"verts",sum(len(o.data.vertices) for o in parts),"polys",sum(len(o.data.polygons) for o in parts))
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.device='CPU'
sc.render.resolution_x=512; sc.render.resolution_y=512; sc.render.film_transparent=False
w=bpy.data.worlds.new("W"); sc.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.92,0.92,0.92,1); w.node_tree.nodes["Background"].inputs[1].default_value=1.0
bpy.ops.object.light_add(type='SUN',location=(2,-3,4),rotation=(math.radians(50),0,math.radians(20))); bpy.context.active_object.data.energy=3
bpy.ops.object.camera_add(); cam=bpy.context.active_object; sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=0.34
views={"front":(0,-3,0),"right":(3,0,0),"back":(0,3,0),"3q":(2.1,-2.1,1.2)}
for name,loc in views.items():
 cam.location=loc; cam.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 sc.render.filepath=os.path.join(OUT,f"halo_{name}.png"); bpy.ops.render.render(write_still=True)
# GLB export grey parts only (hide wire copies)
for o in bpy.context.collection.objects:
 if o not in parts: o.hide_render=True; o.hide_set(True)
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_halo_mcp.glb"),export_format='GLB',use_selection=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_halo_mcp.blend"))
print("DONE elapsed",round(time.time()-t0,1))
