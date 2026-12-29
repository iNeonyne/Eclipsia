import bpy, os, json
from mathutils import Vector
BASE=os.path.expanduser("~/workspace/Eclipsia/art/mint-character-bases")
MODELS=[("1_anime_boy","anime-boy-base-mesh.glb"),("2_child","child-base-body-mesh.glb"),("3_teen_boy","teen-boy-base-mesh.glb"),("4_girl","girl-base-body-mesh.glb")]
stats={}
def mat(name,rgb,rough=0.6):
    m=bpy.data.materials.new(name);m.use_nodes=True
    bs=m.node_tree.nodes["Principled BSDF"];bs.inputs["Base Color"].default_value=(*rgb,1);bs.inputs["Roughness"].default_value=rough
    return m
for label,fn in MODELS:
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
    for coll in (bpy.data.meshes,bpy.data.materials,bpy.data.cameras,bpy.data.lights):
        pass
    bpy.ops.import_scene.gltf(filepath=os.path.join(BASE,fn))
    meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
    tris=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in meshes)
    verts=sum(len(o.data.vertices) for o in meshes)
    mins=Vector((1e9,)*3);maxs=Vector((-1e9,)*3)
    for o in meshes:
        for c in o.bound_box:
            w=o.matrix_world@Vector(c)
            for i in range(3): mins[i]=min(mins[i],w[i]);maxs[i]=max(maxs[i],w[i])
    center=(mins+maxs)/2;size=maxs-mins
    stats[label]={"file":fn,"meshes":len(meshes),"verts":verts,"tris":tris,"size_m":[round(float(x),3) for x in size],"min":[round(float(x),3) for x in mins],"max":[round(float(x),3) for x in maxs],"rigged":any(o.type=='ARMATURE' for o in bpy.context.scene.objects)}
    grey=mat("grey",(0.62,0.62,0.64),0.55);wire=mat("wire",(0.10,0.10,0.11),0.7)
    for o in list(meshes):
        o.data.materials.clear();o.data.materials.append(grey)
        dup=o.copy();dup.data=o.data.copy();dup.name=o.name+"_wire";bpy.context.collection.objects.link(dup)
        dup.data.materials.clear();dup.data.materials.append(wire)
        mod=dup.modifiers.new("wire",'WIREFRAME');mod.thickness=0.0012;mod.use_replace=True;mod.use_boundary=True
    def area(name,loc,power,sz):
        bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name
        o.data.energy=power;o.data.shape='DISK';o.data.size=sz
        o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
    area("key",(center.x+2.2,center.y-3.0,center.z+1.6),900,2.5)
    area("fill",(center.x-2.4,center.y-2.2,center.z+0.4),420,2.5)
    area("rim",(center.x,center.y+2.8,center.z+1.8),800,2.0)
    world=bpy.data.worlds.new("W") if not bpy.data.worlds else bpy.data.worlds[0]
    bpy.context.scene.world=world;world.use_nodes=True
    bg=world.node_tree.nodes["Background"];bg.inputs[0].default_value=(0.16,0.16,0.18,1);bg.inputs[1].default_value=0.55
    scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.samples=16;scene.cycles.use_denoising=True;scene.cycles.device='CPU'
    scene.render.resolution_x=512;scene.render.resolution_y=768;scene.render.resolution_percentage=100
    scene.view_settings.view_transform='AgX';scene.render.image_settings.file_format='PNG'
    bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=size.z*1.08
    # front: model faces -Y in Blender import (as Elyra base)
    loc=Vector((center.x,center.y-6,center.z));cam.location=loc
    cam.rotation_euler=(center-loc).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=os.path.join(BASE,f"{label}_front.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED",label,stats[label])
with open(os.path.join(BASE,"stats.json"),"w") as f: json.dump(stats,f,indent=2)
print("DONE",json.dumps(stats))
