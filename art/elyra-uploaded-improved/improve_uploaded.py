import bpy, math, os
from mathutils import Vector
BASE="/home/hatch/workspace/your_files/elyra-uploaded-improved"
TEX=os.path.join(BASE,"textures")
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/user/files/elyra-improved-v1_1_unw4.glb")
# cleanup duplicates + degenerate
for o in list(bpy.context.scene.objects):
    if o.name.endswith(".001") or o.name in ("Elyra_Scarf0","Elyra_Scarf1"):
        bpy.data.objects.remove(o, do_unlink=True)
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
# bake transforms into verts
bpy.ops.object.select_all(action='DESELECT')
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active=meshes[0]
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
# ground shift (feet were z=0.1025)
for o in meshes:
    for v in o.data.vertices: v.co.z-=0.1025
for o in bpy.context.scene.objects:
    if o.type=='EMPTY': o.location.z-=0.1025
def bbox_center(o):
    cs=[Vector(c) for c in o.bound_box]
    return sum(cs,Vector())/len(cs)
HEAD_PARTS=("Head","Hair","Bang","Bob","Strand","Brow","Lash","Iris","Pupil","Sclera","Catch","Mouth","Ear")
for o in meshes:
    n=o.name
    if any(k in n for k in ("Coat","Lining","Feathers","CapeEdge","Branch","Tree","Twig","Back")):
        for v in o.data.vertices:
            v.co.x*=0.80
            if v.co.y>0: v.co.y*=0.72
    if any(k in n for k in HEAD_PARTS) and "Halo" not in n:
        c=Vector((0,0,1.45))
        for v in o.data.vertices:
            v.co.x=c.x+(v.co.x-c.x)*1.07; v.co.y=c.y+(v.co.y-c.y)*1.04; v.co.z=c.z+(v.co.z-c.z)*1.07
    if any(k in n for k in ("Iris","Pupil","Sclera","Catch")):
        c=bbox_center(o)
        for v in o.data.vertices:
            v.co.x=c.x+(v.co.x-c.x)*1.12; v.co.z=c.z+(v.co.z-c.z)*1.12; v.co.y-=0.003
    if n=="Elyra_Chest":
        for v in o.data.vertices: v.co.x*=0.94
    if n in ("Elyra_Boots","Elyra_ArmGuards","Elyra_Arms"):
        for v in o.data.vertices:
            ctr=0.09 if n=="Elyra_Boots" else 0.19
            if abs(v.co.x)>0.05:
                s=1 if v.co.x>0 else -1
                v.co.x=s*ctr+(v.co.x-s*ctr)*1.18
    o.data.update()
# ---- textures / materials (reference palette; shards WHITE) ----
MAT_TEX={"M_Cloth":("tex_cloak.png",1.6,0.85,0.0,None,0),
"M_Purple":("tex_lining.png",1.6,0.8,0.0,None,0),
"M_Scarf":("tex_scarf.png",2.0,0.75,0.0,None,0),
"M_Armor":("tex_armor.png",2.2,0.38,0.65,None,0),
"M_Skirt":("tex_ceramic.png",2.0,0.45,0.05,None,0),
"M_Hair":("tex_hair.png",2.6,0.4,0.0,None,0),
"M_HairInner":("tex_hair.png",2.6,0.5,0.0,None,0),
"M_Skin":("tex_skin.png",1.2,0.5,0.0,None,0),
"M_Gold":("tex_gold.png",2.4,0.3,0.85,None,0),
"M_Crystal":("tex_crystal_white.png",1.4,0.15,0.0,(1,1,1),0.5),
"M_Gem":("tex_gem.png",1.6,0.18,0.0,(0.45,0.2,0.9),0.35)}
UV_SCALE={}
for m in bpy.data.materials:
    if m.name not in MAT_TEX: continue
    fn,uvs,rough,metal,emis,estr=MAT_TEX[m.name]; UV_SCALE[m.name]=uvs
    m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    out=nt.nodes.new("ShaderNodeOutputMaterial"); bs=nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex=nt.nodes.new("ShaderNodeTexImage"); tex.image=bpy.data.images.load(os.path.join(TEX,fn))
    bump=nt.nodes.new("ShaderNodeBump"); bump.inputs['Strength'].default_value=0.18; bump.inputs['Distance'].default_value=0.02
    nt.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
    nt.links.new(tex.outputs['Color'],bump.inputs['Height']); nt.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
    nt.links.new(bs.outputs['BSDF'],out.inputs['Surface'])
    bs.inputs['Roughness'].default_value=rough; bs.inputs['Metallic'].default_value=metal
    if emis:
        for key in ('Emission Color','Emission'):
            if key in bs.inputs: bs.inputs[key].default_value=(*emis,1); break
        if 'Emission Strength' in bs.inputs: bs.inputs['Emission Strength'].default_value=estr
# iris red glow
m=bpy.data.materials.get("M_Iris")
if m and m.use_nodes:
    for nd in m.node_tree.nodes:
        if nd.type=='BSDF_PRINCIPLED':
            for key in ('Emission Color','Emission'):
                if key in nd.inputs: nd.inputs[key].default_value=(0.8,0.03,0.04,1); break
            if 'Emission Strength' in nd.inputs: nd.inputs['Emission Strength'].default_value=0.25
for o in meshes:
    if o.name=="Elyra_Arms" and o.data.materials:
        o.data.materials[0]=bpy.data.materials["M_Armor"]
# ---- box-projection UVs (model had none) ----
for o in meshes:
    mat=o.data.materials[0].name if o.data.materials else ""
    s=UV_SCALE.get(mat,1.6)
    uv=o.data.uv_layers.new(name="UVMap")
    for poly in o.data.polygons:
        nrm=poly.normal; ax=max(range(3),key=lambda i:abs(nrm[i]))
        axes=[i for i in range(3) if i!=ax]
        for li in poly.loop_indices:
            co=o.data.vertices[o.data.loops[li].vertex_index].co
            uv.data[li].uv=(co[axes[0]]*s, co[axes[1]]*s)
# ---- weights ----
def weights_for(name,co):
    x,y,z=co; side='L' if x>=0 else 'R'
    if name.startswith("Crystal_"): return {}
    if any(k in name for k in HEAD_PARTS+("Halo",)): return {"head":1}
    if name=="Elyra_Neck": return {"neck":1}
    if "ScarfTail" in name or "ScarfInlay" in name: return {"chest":1} if z>1.0 else {"spine":1}
    if "Scarf" in name: return {"chest":1}
    if any(k in name for k in ("Coat","Lining","Feathers","CapeEdge","Back","Branch","Tree","Twig")):
        return {"chest":1} if z>1.15 else ({"spine":1} if z>0.9 else {"hips":1})
    if "Hand" in name or "Knuckle" in name: return {f"hand.{side}":1}
    if "Wrist" in name: return {f"forearm.{side}":1}
    if "Elbow" in name or "ArmGuard" in name: return {f"forearm.{side}":1} if z<0.95 else {f"upper_arm.{side}":1}
    if name=="Elyra_Arms":
        if abs(x)<0.09: return {"chest":1}
        return {f"upper_arm.{side}":1} if z>0.94 else ({f"forearm.{side}":1} if z>0.70 else {f"hand.{side}":1})
    if "Boot" in name:
        return {f"thigh.{side}":1} if z>0.48 else ({f"shin.{side}":1} if z>0.13 else {f"foot.{side}":1})
    if "Skirt" in name: return {"hips":1}
    if z>1.22: return {"chest":1}
    if z>1.06: return {"spine":1}
    if z>0.92: return {"hips":1}
    if abs(x)>0.03:
        return {f"thigh.{side}":1} if z>0.48 else ({f"shin.{side}":1} if z>0.13 else {f"foot.{side}":1})
    return {"hips":1}
for o in meshes:
    groups={}
    for i,v in enumerate(o.data.vertices):
        for bn,w in weights_for(o.name,v.co).items():
            if bn not in groups: groups[bn]=o.vertex_groups.new(name=bn)
            groups[bn].add([i],w,'REPLACE')
# ---- merge by material (crystals stay separate for shard assembly) ----
from collections import defaultdict
bymat=defaultdict(list)
for o in meshes:
    if o.name.startswith("Crystal_"): continue
    bymat[o.data.materials[0].name if o.data.materials else "none"].append(o)
merged=[]
for mat,objs in bymat.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    j=bpy.context.view_layer.objects.active; j.name="Elyra_"+mat.replace("M_","")
    merged.append(j)
crystals=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.name.startswith("Crystal_")]
for o in list(bpy.context.scene.objects):
    if o.type=='EMPTY': bpy.data.objects.remove(o,do_unlink=True)
# ---- armature ----
arm_data=bpy.data.armatures.new("ElyraArmature"); arm=bpy.data.objects.new("ElyraRig",arm_data)
bpy.context.collection.objects.link(arm); bpy.context.view_layer.objects.active=arm
bpy.ops.object.mode_set(mode='EDIT')
BONES=[("root",None,(0,0,0),(0,0,0.85)),("hips","root",(0,0,0.85),(0,0,0.98)),
("spine","hips",(0,0,0.98),(0,0,1.12)),("chest","spine",(0,0,1.12),(0,0,1.28)),
("neck","chest",(0,0,1.28),(0,0,1.38)),("head","neck",(0,0,1.38),(0,0,1.58))]
for s,sg in (("L",1),("R",-1)):
    BONES+= [(f"upper_arm.{s}","chest",(sg*0.14,0,1.26),(sg*0.20,0,0.94)),
    (f"forearm.{s}",f"upper_arm.{s}",(sg*0.20,0,0.94),(sg*0.19,0,0.70)),
    (f"hand.{s}",f"forearm.{s}",(sg*0.19,0,0.70),(sg*0.19,0,0.58)),
    (f"thigh.{s}","hips",(sg*0.09,0,0.85),(sg*0.09,0,0.48)),
    (f"shin.{s}",f"thigh.{s}",(sg*0.09,0,0.48),(sg*0.09,0,0.12)),
    (f"foot.{s}",f"shin.{s}",(sg*0.09,0,0.12),(sg*0.09,-0.14,0.02))]
for name,parent,head,tail in BONES:
    b=arm_data.edit_bones.new(name); b.head=head; b.tail=tail
    if parent: b.parent=arm_data.edit_bones[parent]
bpy.ops.object.mode_set(mode='OBJECT')
for o in merged:
    o.parent=arm; o.matrix_parent_inverse=arm.matrix_world.inverted()
    mod=o.modifiers.new("Armature",'ARMATURE'); mod.object=arm
for o in crystals:
    o.parent=arm; o.matrix_parent_inverse=arm.matrix_world.inverted()
# ---- animations ----
def make_action(name,frames):
    act=bpy.data.actions.new(name); arm.animation_data_create(); arm.animation_data.action=act
    for pb in arm.pose.bones: pb.rotation_mode='XYZ'; pb.rotation_euler=(0,0,0); pb.location=(0,0,0)
    for fr,pose in frames:
        for bn,(rx,ry,rz) in pose.get('rot',{}).items():
            pb=arm.pose.bones[bn]; pb.rotation_euler=(rx,ry,rz); pb.keyframe_insert('rotation_euler',frame=fr)
        for bn,loc in pose.get('loc',{}).items():
            pb=arm.pose.bones[bn]; pb.location=loc; pb.keyframe_insert('location',frame=fr)
    for pb in arm.pose.bones: pb.rotation_euler=(0,0,0); pb.location=(0,0,0)
    arm.animation_data.action=None
    tr=arm.animation_data.nla_tracks.new(); tr.name=name; tr.strips.new(name,1,act)
    return act
D=math.radians
make_action("idle",[(1,{'loc':{'hips':(0,0,0)},'rot':{'upper_arm.L':(D(2),0,0),'upper_arm.R':(D(-2),0,0)}}),
(30,{'loc':{'hips':(0,0,0.012)},'rot':{'upper_arm.L':(D(-2),0,0),'upper_arm.R':(D(2),0,0),'chest':(D(1.5),0,0)}}),
(60,{'loc':{'hips':(0,0,0)},'rot':{'upper_arm.L':(D(2),0,0),'upper_arm.R':(D(-2),0,0)}})])
make_action("walk",[(1,{'loc':{'hips':(0,0,0)},'rot':{'thigh.L':(D(28),0,0),'thigh.R':(D(-28),0,0),'upper_arm.L':(D(-20),0,0),'upper_arm.R':(D(20),0,0),'shin.R':(D(12),0,0)}}),
(15,{'loc':{'hips':(0,0,0.03)},'rot':{'thigh.L':(0,0,0),'thigh.R':(0,0,0),'shin.L':(D(18),0,0)}}),
(30,{'loc':{'hips':(0,0,0)},'rot':{'thigh.L':(D(-28),0,0),'thigh.R':(D(28),0,0),'upper_arm.L':(D(20),0,0),'upper_arm.R':(D(-20),0,0),'shin.L':(D(12),0,0)}}),
(45,{'loc':{'hips':(0,0,0.03)},'rot':{'thigh.L':(0,0,0),'thigh.R':(0,0,0),'shin.R':(D(18),0,0)}}),
(60,{'loc':{'hips':(0,0,0)},'rot':{'thigh.L':(D(28),0,0),'thigh.R':(D(-28),0,0),'upper_arm.L':(D(-20),0,0),'upper_arm.R':(D(20),0,0),'shin.R':(D(12),0,0)}})])
make_action("dash",[(1,{'rot':{'hips':(D(18),0,0),'spine':(D(14),0,0),'thigh.L':(D(38),0,0),'thigh.R':(D(-34),0,0),'shin.R':(D(30),0,0),'upper_arm.L':(D(-42),0,0),'upper_arm.R':(D(36),0,0)}}),
(12,{'rot':{'hips':(D(22),0,0),'spine':(D(16),0,0),'thigh.L':(D(44),0,0),'thigh.R':(D(-40),0,0),'shin.R':(D(36),0,0),'upper_arm.L':(D(-48),0,0),'upper_arm.R':(D(42),0,0)}}),
(24,{'rot':{'hips':(0,0,0),'spine':(0,0,0),'thigh.L':(0,0,0),'thigh.R':(0,0,0),'shin.R':(0,0,0),'upper_arm.L':(0,0,0),'upper_arm.R':(0,0,0)}})])
for tr in arm.animation_data.nla_tracks: tr.mute=True
bpy.context.view_layer.update()
# ---- render ----
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.samples=24; scene.cycles.device='CPU'
scene.render.resolution_x=640; scene.render.resolution_y=830
world=bpy.data.worlds.new("W"); scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.62,0.63,0.68,1)
world.node_tree.nodes["Background"].inputs[1].default_value=0.85
def light(name,loc,energy):
    ld=bpy.data.lights.new(name,'SUN'); ld.energy=energy
    lo=bpy.data.objects.new(name,ld); bpy.context.collection.objects.link(lo); lo.location=loc
    lo.rotation_euler=(Vector((0,0,0.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light("Key",(2.5,-3,4),3.2); light("Fill",(-3,-1,2),1.1); light("Rim",(0,3.5,3),1.6)
cam_data=bpy.data.cameras.new("Cam"); cam=bpy.data.objects.new("Cam",cam_data)
bpy.context.collection.objects.link(cam); scene.camera=cam; cam_data.type='ORTHO'; cam_data.ortho_scale=2.25
def shot(name,loc,target=(0,0,0.88),scale=2.25):
    cam.location=loc; cam_data.ortho_scale=scale
    cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath=os.path.join(BASE,name); bpy.ops.render.render(write_still=True); print("SHOT",name)
shot("preview_iso.png",(2.7,-2.7,2.35))
shot("preview_front.png",(0,-4.2,0.95))
shot("preview_back.png",(2.4,2.9,2.1))
shot("preview_face.png",(0.55,-1.5,1.62),(0,0,1.45),0.62)
for tr in arm.animation_data.nla_tracks: tr.mute=False
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,"elyra_uploaded_improved_rigged.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,"elyra_uploaded_improved_rigged.glb"),export_format='GLB',export_apply=False,export_animations=True,export_animation_mode='NLA_TRACKS',export_cameras=False,export_lights=False)
print("DONE meshes",len(merged),"crystals",len(crystals))
