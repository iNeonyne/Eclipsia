import bpy, os, json, math
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT=os.path.join(D,"assembly/boots-feet-fix"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"assembly/merged-latest/elyra_mc_merged_latest.glb"))
for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
    o.data=o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity()
# remove old flat plates + heels (rebuilt detailed)
removed=[]
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and any(k in o.name for k in ("_knee_armor","_shin_armor","_chevron_trim","_heel")):
        removed.append(o.name); bpy.data.objects.remove(o,do_unlink=True)
print("REMOVED",removed)

def mat(name,rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.8
    wf=m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value=.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB"); mix.inputs[1].default_value=(*rgb,1); mix.inputs[2].default_value=(.05,.05,.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"]); m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"]); return m
M={"base":mat("g_base",(.46,.46,.48)),"dress":mat("g_dress",(.13,.13,.15)),"scarf":mat("g_scarf",(.22,.22,.26)),
"boots":mat("g_boots",(.19,.19,.21)),"bootd":mat("g_boot_detail",(.27,.27,.30)),"gloves":mat("g_gloves",(.19,.19,.21)),
"halo":mat("g_halo",(.42,.42,.45)),"core":mat("g_core",(.58,.58,.61)),"spine":mat("g_spine",(.34,.34,.37)),
"hair":mat("g_hair",(.62,.62,.65)),"eye":mat("g_eye",(.72,.72,.74)),"dark":mat("g_dark",(.08,.08,.09)),"iris":mat("g_iris",(.22,.22,.24))}
def assign(o,m):
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
    n=o.name
    m=M["hair"] if n.startswith("hair_") else M["eye"] if n.startswith("face_eye") or n=="face_nose" else M["iris"] if n.startswith("face_iris") else M["dark"] if n.startswith("face_") else M["scarf"] if n.startswith("scarf_") else M["core"] if "spine_cores" in n else M["spine"] if "spine" in n else M["halo"] if "__halo" in n or "__details" in n or "__engraving" in n or "__glyphs" in n else M["dress"] if n.startswith(("dress__","dress_detail","dress_hip")) else M["boots"] if n.startswith("boot_") else M["gloves"] if "__glove_" in n or n.startswith("glove_") else M["base"]
    assign(o,m)

def mesh_obj(name,verts,faces,material):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); assign(o,material); return o

def plate(name,cx,pts,y0,thick=.006,curve=.018):
    # pts (dx,z) outline, front surface y curved around leg, extrude back
    front=[(cx+dx, y0+curve*(dx/.05)**2 if abs(dx)>.001 else y0, z) for dx,z in pts]
    back=[(x,y+thick,z) for x,y,z in front]
    n=len(pts); faces=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    for i in range(n):
        j=(i+1)%n; faces.append((i,j,n+j,n+i))
    return mesh_obj(name,front+back,faces,M["bootd"])

def tube(name,pts,r=.0035,seg=8):
    # loft circles perpendicular approx (use parallel transport-ish frames)
    verts=[]; faces=[]
    for i,p in enumerate(pts):
        p=Vector(p); q=Vector(pts[min(i+1,len(pts)-1)]); q0=Vector(pts[max(i-1,0)]); t=(q-q0).normalized()
        a=Vector((0,0,1)) if abs(t.z)<.9 else Vector((1,0,0)); u=t.cross(a).normalized(); v=t.cross(u).normalized()
        for k in range(seg):
            ang=2*math.pi*k/seg; verts.append(tuple(p+r*(math.cos(ang)*u+math.sin(ang)*v)))
    for i in range(len(pts)-1):
        for k in range(seg):
            j=(k+1)%seg; faces.append((i*seg+k,i*seg+j,(i+1)*seg+j,(i+1)*seg+k))
    faces.append(tuple(range(seg-1,-1,-1))); faces.append(tuple(range((len(pts)-1)*seg,len(pts)*seg)))
    return mesh_obj(name,verts,faces,M["bootd"])

def torus(name,loc,major=.009,minor=.0022,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,major_segments=14,minor_segments=6,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.data.transform(o.matrix_world.copy()); o.matrix_world.identity(); assign(o,M["bootd"]); return o

new=[]
for side,sx in (("l",-1),("r",1)):
    cx=sx*.09
    # layered knee shield: big outer + inner raised + centre gem diamond
    new.append(plate(f"boot_{side}_knee_shield",cx,[(0,.535),(.032,.505),(.038,.46),(.025,.41),(0,.37),(-.025,.41),(-.038,.46),(-.032,.505)],-.072,.007,.02))
    new.append(plate(f"boot_{side}_knee_inner",cx,[(0,.515),(.022,.49),(.025,.455),(.015,.42),(0,.395),(-.015,.42),(-.025,.455),(-.022,.49)],-.080,.006,.012))
    new.append(plate(f"boot_{side}_knee_gem",cx,[(0,.485),(.013,.455),(0,.425),(-.013,.455)],-.088,.005,.004))
    # chevron tubes below knee (art gold V) double
    for i,(zt,zb,w) in enumerate(((.43,.345,.052),(.405,.33,.046))):
        new.append(tube(f"boot_{side}_chevron{i}",[(cx-w,-.058,zt),(cx-w*.55,-.072,(zt+zb)/2+.01),(cx,-.078,zb),(cx+w*.55,-.072,(zt+zb)/2+.01),(cx+w,-.058,zt)],.0032))
    # shin centre ridge plate + side plates
    new.append(plate(f"boot_{side}_shin_ridge",cx,[(0,.35),(.014,.30),(.011,.22),(0,.165),(-.011,.22),(-.014,.30)],-.066,.006,.006))
    for j,dx in enumerate((-.04,.04)):
        new.append(plate(f"boot_{side}_shin_side{j}",cx+dx,[(0,.34),(.016,.29),(.013,.21),(0,.17),(-.013,.21),(-.016,.29)],-.045,.005,.01))
    # front diagonal chain links knee->ankle outer
    for i in range(9):
        t=i/8; x=cx+sx*(.055-.008*t); y=-.02-.01*math.sin(t*math.pi); z=.40-.22*t
        new.append(torus(f"boot_{side}_chain_link{i}",(x,y,z),.007,.0018,(math.radians(90) if i%2 else 0,math.radians(20*sx),0)))
    # ankle crisscross extra + buckles front/outer
    new.append(tube(f"boot_{side}_ankle_cross0",[(cx-.038,-.03,.172),(cx,-.052,.14),(cx+.038,-.03,.11)],.003))
    new.append(tube(f"boot_{side}_ankle_cross1",[(cx+.038,-.03,.172),(cx,-.054,.14),(cx-.038,-.03,.11)],.003))
    new.append(torus(f"boot_{side}_ankle_buckle",(cx,-.056,.14),.011,.0026,(0,0,0)))
    new.append(torus(f"boot_{side}_ankle_buckle_outer",(cx+sx*.052,-.01,.145),.009,.0023,(0,math.radians(90),0)))
    # toe cap plate + seam arc + toe point guard
    new.append(tube(f"boot_{side}_toe_seam",[(cx-.04,-.105,.035),(cx-.02,-.125,.052),(cx,-.132,.056),(cx+.02,-.125,.052),(cx+.04,-.105,.035)],.0026))
    # stiletto heel loft curved, grounded
    pts=[(cx,.102,.0),(cx,.098,.03),(cx,.092,.06),(cx,.084,.09),(cx,.078,.108)]
    radii=[.011,.012,.015,.019,.022]; verts=[];faces=[];seg=10
    for (x,y,z),r in zip(pts,radii):
        for k in range(seg):
            a=2*math.pi*k/seg; verts.append((x+r*math.cos(a),y+r*.8*math.sin(a),z))
    for i in range(len(pts)-1):
        for k in range(seg):
            j=(k+1)%seg; faces.append((i*seg+k,i*seg+j,(i+1)*seg+j,(i+1)*seg+k))
    faces.append(tuple(range(seg-1,-1,-1))); faces.append(tuple(range((len(pts)-1)*seg,len(pts)*seg)))
    new.append(mesh_obj(f"boot_{side}_heel_stiletto",verts,faces,M["boots"]))
    # heel back spine trim
    new.append(tube(f"boot_{side}_heel_trim",[(cx,.108,.005),(cx,.104,.05),(cx,.095,.10)],.0024))

allobj=[o for o in bpy.context.scene.objects if o.type=='MESH']
xs=[v.co.x for o in allobj for v in o.data.vertices]; ys=[v.co.y for o in allobj for v in o.data.vertices]; zs=[v.co.z for o in allobj for v in o.data.vertices]
stats={"parts":len(allobj),"polys":sum(len(o.data.polygons) for o in allobj),"new_parts":len(new),
"bbox_m":[round(max(xs)-min(xs),3),round(max(ys)-min(ys),3),round(max(zs)-min(zs),3)],"z_min":round(min(zs),4),"removed":removed}
print("STATS",json.dumps(stats)); json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_boots_feet_fix.glb"),export_format='GLB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_boots_feet_fix.blend"))

def area(loc,power,target):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.data.energy=power; o.data.size=2.5
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area((2.2,-3,2.5),260,(0,0,.92)); area((-2.4,-2.2,1.3),120,(0,0,.92)); area((0,2.8,2.7),240,(0,0,.92)); area((1.5,3,2),210,(0,0,.92))
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(.16,.16,.18,1); w.node_tree.nodes["Background"].inputs[1].default_value=.30
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; s.camera=cam; cam.data.type='ORTHO'
def render(name,loc,target,ortho,res):
    cam.location=loc; cam.data.ortho_scale=ortho; cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res; s.render.filepath=os.path.join(OUT,name); bpy.ops.render.render(write_still=True); print("RENDERED",name)
render("view_boots_front_close.png",(0,-6,.42),(0,0,.42),1.0,(700,700))
render("view_boots_side_close.png",(6,0,.30),(0,0,.30),.75,(700,700))
render("view_boots_34_close.png",(3,-5,.35),(0,0,.35),.95,(700,700))
render("view_full_front.png",(0,-6,.92),(0,0,.92),2.0,(560,840))
print("DONE")
