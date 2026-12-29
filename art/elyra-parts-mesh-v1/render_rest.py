import bpy,os
from mathutils import Vector
BASE=os.path.expanduser("~/workspace/Eclipsia/art/elyra-parts-mesh-v1")
def mat(name,color,rough=0.5,metal=0.0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(*color,1)
    b.inputs["Roughness"].default_value=rough;b.inputs["Metallic"].default_value=metal;return m
grey=mat("Grey",(0.32,0.32,0.32),0.5,0.05);dark=mat("Wire",(0.07,0.07,0.07),0.6)
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
for o in objs:
    print("OBJ",o.name,len(o.data.vertices),len(o.data.polygons))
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
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.device='CPU';sc.cycles.use_denoising=True
sc.render.resolution_x=620;sc.render.resolution_y=620
sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=0
for name,d in [("left",Vector((-1,0,0.06))),("iso",Vector((0.72,-0.72,0.42)))]:
    cam.location=center+d.normalized()*4
    cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=os.path.join(BASE,f"grey_wire_{name}.png")
    bpy.ops.render.render(write_still=True);print("RENDER",name)
