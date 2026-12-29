import bpy, math, time, os
t0=time.time()
out=os.path.expanduser("~/workspace/Eclipsia/art/elyra-halo-blender-cli")
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
# grey mat
mat=bpy.data.materials.new("Grey"); mat.use_nodes=True
bsdf=mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value=(0.55,0.55,0.55,1)
bsdf.inputs["Roughness"].default_value=0.6
wire=bpy.data.materials.new("Wire"); wire.use_nodes=True
wb=wire.node_tree.nodes["Principled BSDF"]
wb.inputs["Base Color"].default_value=(0.08,0.08,0.08,1)
wb.inputs["Roughness"].default_value=0.8

tilt=math.radians(35)  # front lower, as in ref
R=0.130; tube=0.0085
parts=[]
# torus: default in XY plane, rotate X by tilt
bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=tube, major_segments=96, minor_segments=16, location=(0,0,0), rotation=(tilt,0,0))
halo=bpy.context.active_object; halo.name="Elyra_Halo"; parts.append(halo)
# 4 stars at cardinal ring points, elongated radial, flattened along ring normal
from mathutils import Vector, Quaternion
normal=Vector((0,-math.sin(tilt),math.cos(tilt)))
radials=[Vector((0,math.cos(tilt),math.sin(tilt))),Vector((0,-math.cos(tilt),-math.sin(tilt))),Vector((1,0,0)),Vector((-1,0,0))]
for rad in radials:
    centre=rad*R
    tang=normal.cross(rad).normalized()
    # long spikes radial +/- , small spikes tangential +/-
    for dirv,length,rad_r in [(rad,0.042,0.010),(-rad,0.030,0.010),(tang,0.024,0.006),(-tang,0.024,0.006)]:
        loc=centre+dirv*(length/2-0.004)
        bpy.ops.mesh.primitive_cone_add(radius1=rad_r, radius2=0.0, depth=length, vertices=4, location=tuple(loc))
        o=bpy.context.active_object
        q=Vector((0,0,1)).rotation_difference(dirv)
        o.rotation_mode='QUATERNION'; o.rotation_quaternion=q
        parts.append(o)
for o in parts:
    o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth=True
# apply transforms, join
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active=parts[0]
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.ops.object.join()
halo=bpy.context.active_object; halo.name="Elyra_Halo"
print("verts",len(halo.data.vertices),"polys",len(halo.data.polygons),"dims",tuple(round(d,4) for d in halo.dimensions))
# wire overlay copy
bpy.ops.object.duplicate()
w=bpy.context.active_object; w.name="Elyra_Halo_Wire"
w.data.materials.clear(); w.data.materials.append(wire)
mod=w.modifiers.new("Wire","WIREFRAME"); mod.thickness=0.0007; mod.use_replace=True
# scene
scene=bpy.context.scene
scene.render.engine='CYCLES'; scene.cycles.samples=16; scene.cycles.device='CPU'
scene.render.resolution_x=512; scene.render.resolution_y=512
scene.render.film_transparent=False
world=bpy.data.worlds.new("W"); scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.12,0.12,0.14,1)
world.node_tree.nodes["Background"].inputs[1].default_value=1.0
# sun
bpy.ops.object.light_add(type='SUN', location=(1,-1,2), rotation=(math.radians(50),0,math.radians(-30)))
bpy.context.active_object.data.energy=3.0
bpy.ops.object.camera_add()
cam=bpy.context.active_object; scene.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=0.34
views={
 "front":((0,-1,0.0),(math.pi/2,0,0)),
 "right":((1,0,0.0),(math.pi/2,0,math.pi/2)),
 "top":((0,0,1),(0,0,0)),
 "iso":((0.7,-0.7,0.55),None),
}
from mathutils import Vector
for name,(loc,rot) in views.items():
    cam.location=loc
    if rot: cam.rotation_euler=rot
    else:
        d=Vector((0,0,0))-Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=os.path.join(out,f"halo_{name}.png")
    bpy.ops.render.render(write_still=True)
# export GLB (halo only, hide wire)
w.hide_render=True; w.hide_set(True)
bpy.ops.object.select_all(action='DESELECT'); halo.select_set(True)
bpy.context.view_layer.objects.active=halo
bpy.ops.export_scene.gltf(filepath=os.path.join(out,"elyra_halo_blender.glb"), export_format='GLB', use_selection=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,"elyra_halo_blender.blend"))
print(f"BUILD_RENDER_EXPORT_SECONDS={time.time()-t0:.1f}")
