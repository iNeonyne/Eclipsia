import bpy, os, json, math
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor/assembly")
OUT=os.path.join(D,"hips-midriff-fix"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"merged-candidate/elyra_mc_merged_candidate.glb"))
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
for o in objs:
    o.data=o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity()

# 1) Midriff: push bodice front (+details/trim in region) out past base.
# Base centre front z1.05-1.18 ~ -0.084..-0.094, bodice was -0.082..-0.088 (behind/equal).
def push(o, amt):
    n=0
    for v in o.data.vertices:
        if v.co.y < -0.035 and abs(v.co.x) < 0.155 and 0.96 < v.co.z < 1.24:
            gz=math.exp(-((v.co.z-1.11)/0.085)**2)
            gx=math.exp(-(v.co.x/0.10)**2)
            gy=min(1.0, (-v.co.y-0.035)/0.05)
            v.co.y -= amt*gz*(0.35+0.65*gx)*gy; n+=1
    o.data.update(); return n
for name,amt in [("dress__dress_bodice",0.020),("dress__dress_trim",0.020),
                 ("dress_detail_centre",0.020),("dress_detail_princess_l",0.020),
                 ("dress_detail_princess_r",0.020),("dress_detail_diagonal",0.020),
                 ("dress_detail_waist",0.020),("dress_detail_underbust",0.014)]:
    o=bpy.context.scene.objects.get(name)
    if o: print("PUSH",name,push(o,amt))

# 2) Front hip panels: extend pointed hip flaps over front hips, centre slit kept.
rows=[ # z, inner_x, outer_x, front_y
 (1.005,0.012,0.152,-0.100),
 (0.960,0.018,0.160,-0.096),
 (0.915,0.026,0.158,-0.088),
 (0.875,0.034,0.158,-0.082),
 (0.838,0.050,0.140,-0.076),
 (0.800,0.076,0.102,-0.070),
]
dress_mat=bpy.context.scene.objects["dress__dress_bodice"].data.materials[0]
for sign,label in [(-1,"l"),(1,"r")]:
    NU=10; verts=[]; faces=[]
    for (z,xi,xo,yf) in rows:
        for i in range(NU+1):
            u=i/NU
            x=sign*(xi+(xo-xi)*u)
            y=yf + 0.060*(u**2.5) + 0.012*((1-u)**2)
            # slight fold ripple
            y -= 0.003*math.sin(u*9.0+ (0 if sign>0 else 1.5))*(1-u)
            verts.append((x,y,z))
    for r in range(len(rows)-1):
        for i in range(NU):
            a=r*(NU+1)+i; b=a+1; c=a+NU+1; d=c+1
            faces.append((a,c,d,b) if sign>0 else (a,b,d,c))
    me=bpy.data.meshes.new(f"dress_hip_front_panel_{label}")
    me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(f"dress_hip_front_panel_{label}",me)
    bpy.context.scene.collection.objects.link(o)
    sol=o.modifiers.new("solid","SOLIDIFY"); sol.thickness=0.006; sol.offset=0.5
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.modifier_apply(modifier=sol.name); o.select_set(False)
    for p in o.data.polygons: p.use_smooth=True
    o.data.materials.append(dress_mat)
    objs.append(o); print("PANEL",o.name,len(o.data.polygons))

allobj=[o for o in bpy.context.scene.objects if o.type=='MESH']
xs=[v.co.x for o in allobj for v in o.data.vertices]
ys=[v.co.y for o in allobj for v in o.data.vertices]
zs=[v.co.z for o in allobj for v in o.data.vertices]

# Reassign grey+wire materials (GLB import loses wireframe node setup)
def mat(name, rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.85
    wf=m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value=0.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value=(*rgb,1); mix.inputs[2].default_value=(0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"])
    return m
M={"base":mat("grey_base",(0.46,0.46,0.48)),"dress":mat("grey_dress",(0.13,0.13,0.15)),
"scarf":mat("grey_scarf",(0.22,0.22,0.26)),"boots":mat("grey_boots",(0.19,0.19,0.21)),
"gloves":mat("grey_gloves",(0.19,0.19,0.21)),"halo":mat("grey_halo",(0.42,0.42,0.45)),
"halo_d":mat("grey_halo_d",(0.30,0.30,0.33)),"core":mat("grey_core",(0.58,0.58,0.61)),
"spine":mat("grey_spine",(0.34,0.34,0.37)),"hair":mat("grey_hair",(0.62,0.62,0.65))}
for o in allobj:
    n=o.name
    if n.startswith("hair_"): m=M["hair"]
    elif n.startswith("scarf_"): m=M["scarf"]
    elif "spine_cores" in n: m=M["core"]
    elif "spine" in n: m=M["spine"]
    elif "__halo" in n or "__details" in n: m=M["halo"]
    elif "__engraving" in n or "__glyphs" in n: m=M["halo_d"]
    elif n.startswith("dress__") or n.startswith("dress_detail") or n.startswith("dress_hip"): m=M["dress"]
    elif n.startswith("boot_"): m=M["boots"]
    elif "__glove_" in n or n.startswith("glove_"): m=M["gloves"]
    else: m=M["base"]
    o.data.materials.clear(); o.data.materials.append(m)

stats={"parts":len(allobj),"polys":sum(len(o.data.polygons) for o in allobj),
 "bbox_m":[round(max(xs)-min(xs),3),round(max(ys)-min(ys),3),round(max(zs)-min(zs),3)],
 "z_min":round(min(zs),4),"z_max":round(max(zs),3),"weapons":0}
print("STATS",json.dumps(stats))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_hips_midriff_fix.glb"),export_format='GLB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_hips_midriff_fix.blend"))

center=Vector((0,0,0.92))
def area(name,loc,power):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object
    o.data.energy=power; o.data.size=2.5
    o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),260); area("fill",(-2.4,-2.2,1.3),120)
area("rim",(0,2.8,2.7),240); area("back",(1.5,3,2),210)
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8
s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; s.camera=cam; cam.data.type='ORTHO'
views={"1_front":(0,-6,0.92),"2_back":(0,6,0.92),"3_left":(6,0,0.92),"4_right":(-6,0,0.92)}
for name,loc in views.items():
    cam.location=loc; cam.data.ortho_scale=2.0
    cam.rotation_euler=(Vector((0,0,0.92))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=560,840
    s.render.filepath=os.path.join(OUT,f"view_{name}.png")
    bpy.ops.render.render(write_still=True); print("RENDERED",name)
# front torso/hip closeup
cam.location=(0,-6,1.0); cam.data.ortho_scale=0.85
cam.rotation_euler=(Vector((0,0,1.0))-Vector((0,-6,1.0))).to_track_quat('-Z','Y').to_euler()
s.render.resolution_x,s.render.resolution_y=700,700
s.render.filepath=os.path.join(OUT,"view_front_close.png")
bpy.ops.render.render(write_still=True); print("RENDERED close")
print("DONE")
