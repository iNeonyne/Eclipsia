import bpy, os
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
for f in ["elyra_clean_scarf_halo_stomachfix.glb","daggers-spine/elyra_daggers_spine.glb"]:
    bpy.ops.import_scene.gltf(filepath=os.path.join(D,f))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
print("MESHES",[o.name for o in meshes])
def mat(name,rgb):
    m=bpy.data.materials.new(name);m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(*rgb,1);b.inputs["Roughness"].default_value=0.8
    return m
wire=mat("wire",(0.08,0.08,0.09))
shades={"dagger":(0.62,0.62,0.65),"spine_core":(0.38,0.38,0.41),"spine":(0.22,0.22,0.25),"scarf":(0.3,0.3,0.33),"halo":(0.42,0.42,0.45),"base":(0.52,0.52,0.54)}
mats={k:mat(k,v) for k,v in shades.items()}
for o in list(meshes):
    key=next((k for k in shades if k in o.name.lower()),"base")
    if "grip" in o.name or "guard" in o.name: key="spine"
    o.data.materials.clear();o.data.materials.append(mats[key])
    if o.name in ('details','engraving','glyphs'): continue
    dup=o.copy();dup.data=o.data.copy();bpy.context.collection.objects.link(dup)
    dup.data.materials.clear();dup.data.materials.append(wire)
    mod=dup.modifiers.new("wire",'WIREFRAME');mod.thickness=0.0007;mod.use_replace=True
center=Vector((0,0,0.9))
def area(name,loc,power):
    bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.size=2.5
    o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),900);area("fill",(-2.4,-2.2,1.3),420);area("rim",(0,2.8,2.7),800);area("back",(1.5,3,2),700)
w=bpy.data.worlds.new("W");bpy.context.scene.world=w;w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.55
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=True
s.render.resolution_x=560;s.render.resolution_y=840;s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
views={"front":((0,-6,0.9),1.95),"back":((0,6,0.9),1.95),"right":((6,0,0.9),1.95),"back_close":((0,6,1.22),0.62)}
for name,(loc,scale) in views.items():
    cam.location=loc;cam.data.ortho_scale=scale
    tgt=Vector((0,0,loc[2]))
    cam.rotation_euler=(tgt-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=os.path.join(D,"daggers-spine",f"assembly_{name}.png")
    bpy.ops.render.render(write_still=True);print("RENDERED",name)
