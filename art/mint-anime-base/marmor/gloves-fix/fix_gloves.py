import bpy, os, json, math
from mathutils import Vector, Matrix
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT=os.path.join(D,"gloves-fix"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
SOURCES=[("body","elyra_clean_scarf_halo_stomachfix.glb",set()),
 ("dress","dress/elyra_dress.glb",set()),
 ("boots_gloves","boots-gloves/elyra_boots_gloves.glb",{"base","glove_l","glove_r","glove_l_trim","glove_r_trim"}),
 ("daggers_spine","daggers-spine/elyra_daggers_spine.glb",set())]
OBJECT_OFFSETS={"body__halo":(0,0,0.012),"body__details":(0,0,0.012),
 "body__engraving":(0,0,0.012),"body__glyphs":(0,0,0.012),
 "dress__dress_skirt_left":(-0.018,-0.020,0),"dress__dress_lining_left":(-0.018,-0.020,0),
 "dress__dress_skirt_right":(0.018,-0.020,0),"dress__dress_lining_right":(0.018,-0.020,0)}
imported={}
for group,f,skip in SOURCES:
    before=set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(D,f))
    new=[o for o in bpy.context.scene.objects if o not in before and o.type=='MESH']
    keep=[]
    for o in new:
        if o.name.split('.')[0] in skip:
            bpy.data.objects.remove(o,do_unlink=True); continue
        o.name=f"{group}__{o.name}"; o["elyra_group"]=group; keep.append(o)
    imported[group]=keep
# Bake world transforms so offsets/translations act in world axes
# (source GLBs carry rotated parents; raw location offsets shifted daggers inboard).
bpy.ops.object.select_all(action='DESELECT')
for o in bpy.context.scene.objects:
    if o.type=='MESH': o.select_set(True)
bpy.context.view_layer.objects.active=[o for o in bpy.context.scene.objects if o.type=='MESH'][0]
for o in bpy.context.scene.objects:
    if o.type=='MESH': o.data=o.data.copy()
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
for o in meshes:
    if o.name in OBJECT_OFFSETS: o.location+=Vector(OBJECT_OFFSETS[o.name])
def scale_about(objs,center,scale):
    c=Vector(center); m=Matrix.Translation(c)@Matrix.Diagonal((*scale,1))@Matrix.Translation(-c)
    for o in objs: o.matrix_world=m@o.matrix_world
scale_about([o for o in meshes if o.name in ("body__halo","body__details","body__engraving","body__glyphs")],(0,0,1.757),(1.07,1.07,1.07))
scale_about([o for o in meshes if "spine_" in o.name],(0,0.10,1.225),(0.82,0.82,0.88))
for o in meshes:
    if "spine_" in o.name: o.location.y-=0.010
    if "boot_" in o.name: o.location.z+=0.0015
scale_about([o for o in meshes if o.name=="body__scarf"],(0,0,1.40),(0.90,0.90,1.0))
# Daggers: grip centroid into fist centre (reverse grip, blade down-out)
FIST={}
for s,side in ((1,'r'),(-1,'l')):
    grip=[o for o in meshes if o.name==f"daggers_spine__dagger_{side}_grip"][0]
    pts=[grip.matrix_world@v.co for v in grip.data.vertices]
    cen=sum(pts,Vector())/len(pts)
    target=Vector((s*0.315,-0.002,0.820)); FIST[side]=target
    delta=target-cen
    for o in meshes:
        if f"dagger_{side}_" in o.name: o.location+=delta
    print("DAGGER",side,"grip was",[round(v,3) for v in cen],"delta",[round(v,3) for v in delta])
bpy.context.view_layer.update()
# Remove base forearm/hand hidden inside gloves (open base hand poked through fist)
import bmesh
base=[o for o in meshes if o.name=="body__base"][0]
bm=bmesh.new();bm.from_mesh(base.data)
kill=[v for v in bm.verts if abs(v.co.x)>0.19 and 0.68<v.co.z<1.09]
bmesh.ops.delete(bm,geom=kill,context='VERTS');bm.to_mesh(base.data);bm.free()
print("BASE HIDDEN REMOVED",len(kill))

# ---- procedural slim gloves with curled fingers ----
def mesh_obj(name,verts,faces,group="boots_gloves"):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); o["elyra_group"]=group
    for p in me.polygons: p.use_smooth=True
    return o
def tube(name,points,radii,segs=10):
    pts=[Vector(p) for p in points]; verts=[];faces=[]
    for i,p in enumerate(pts):
        tang=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
        ref=Vector((0,0,1)) if abs(tang.z)<0.9 else Vector((1,0,0))
        u=tang.cross(ref).normalized(); v=tang.cross(u).normalized()
        for j in range(segs):
            a=2*math.pi*j/segs
            verts.append(p+radii[i]*(math.cos(a)*u+math.sin(a)*v))
    for i in range(len(pts)-1):
        for j in range(segs):
            a=i*segs+j;b=i*segs+(j+1)%segs;c=(i+1)*segs+(j+1)%segs;d=(i+1)*segs+j
            faces.append((a,b,c,d))
    # end caps (fans to centre points)
    c0=len(verts);verts.append(pts[0]);c1=len(verts);verts.append(pts[-1])
    for j in range(segs):
        faces.append((c0,(j+1)%segs,j))
        base=(len(pts)-1)*segs; faces.append((c1,base+j,base+(j+1)%segs))
    return mesh_obj(name,verts,faces)
def loft(name,rings,segs=16):
    # rings: (centre, radius_x, radius_y) axis roughly vertical/angled; ring plane
    # perpendicular to axis between neighbours
    verts=[];faces=[];centres=[Vector(r[0]) for r in rings]
    for i,(c,rx,ry) in enumerate(rings):
        tang=(centres[min(i+1,len(rings)-1)]-centres[max(i-1,0)]).normalized()
        u=Vector((0,1,0)).cross(tang).normalized()  # ~x
        v=tang.cross(u).normalized()               # ~y
        for j in range(segs):
            a=2*math.pi*j/segs
            verts.append(Vector(c)+rx*math.cos(a)*u+ry*math.sin(a)*v)
    for i in range(len(rings)-1):
        for j in range(segs):
            a=i*segs+j;b=i*segs+(j+1)%segs;c=(i+1)*segs+(j+1)%segs;d=(i+1)*segs+j
            faces.append((a,b,c,d))
    c0=len(verts);verts.append(centres[0]);c1=len(verts);verts.append(centres[-1])
    for j in range(segs):
        faces.append((c0,(j+1)%segs,j)); base=(len(rings)-1)*segs
        faces.append((c1,base+j,base+(j+1)%segs))
    return mesh_obj(name,verts,faces)
def ellipsoid(name,centre,scale,rot_y=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=14,location=centre)
    o=bpy.context.object; o.name=name; o.scale=scale; o.rotation_euler=(0,rot_y,0)
    o["elyra_group"]="boots_gloves"
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    for p in o.data.polygons: p.use_smooth=True
    return o
def join_objs(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    bpy.ops.object.join(); o=bpy.context.object; o.name=name; o["elyra_group"]="boots_gloves"
    return o

new_gloves=[]
for s,side in ((1,'r'),(-1,'l')):
    parts=[]
    # slim forearm: elbow cuff -> wrist (old ~85mm dia, new 52-66mm)
    rings=[((s*0.228,0.052,1.105),0.038,0.036),
           ((s*0.238,0.042,1.055),0.035,0.033),
           ((s*0.256,0.026,0.985),0.031,0.029),
           ((s*0.278,0.010,0.925),0.028,0.0265),
           ((s*0.298,-0.003,0.870),0.0255,0.024),
           ((s*0.310,-0.006,0.838),0.026,0.022)]
    parts.append(loft(f"glove_{side}_forearm",rings))
    # pointed elbow cuff spike (art: pointed gauntlet cuff), flattened cone up-out-back
    spike=tube(f"glove_{side}_cuffspike",
        [(s*0.252,0.038,1.035),(s*0.272,0.048,1.115),(s*0.286,0.056,1.200)],
        [0.024,0.015,0.0015],segs=10)
    for v in spike.data.vertices:  # flatten front-back
        v.co.y=0.048+(v.co.y-0.048)*0.45
    parts.append(spike)
    # palm behind grip
    parts.append(ellipsoid(f"glove_{side}_palm",(s*0.314,0.013,0.815),(0.032,0.017,0.046),rot_y=-s*0.22))
    # fingers curled around grip axis
    axis=Vector((s*0.24,0,-0.97)).normalized()      # blade direction
    u=Vector((0.97,0,s*0.24)).normalized()           # ~outward x (times s below)
    fist=FIST[side]
    for fi,off in enumerate((0.028,0.0095,-0.0095,-0.028)):
        cen=fist-axis*off  # stack along grip, index nearest pommel
        pts=[];rads=[]
        for k in range(13):
            th=math.radians(65-175*k/12)  # outer-back -> front -> inner-back
            R=0.0215
            p=cen+R*(math.sin(th)*s*u-math.cos(th)*Vector((0,1,0)))
            pts.append(tuple(p)); rads.append(0.0090-0.0024*k/12)
        parts.append(tube(f"glove_{side}_finger{fi}",pts,rads,segs=9))
    # thumb diagonal across front-inner of fist
    thumb=[(s*0.296,0.006,0.862),(s*0.300,-0.016,0.838),(s*0.312,-0.023,0.812),(s*0.326,-0.018,0.790)]
    parts.append(tube(f"glove_{side}_thumb",thumb,[0.0085,0.008,0.0072,0.0058],segs=9))
    glove=join_objs(parts,f"boots_gloves__glove_{side}")
    new_gloves.append(glove)
    # trim rings: cuff + wrist, slim
    trims=[]
    for nm,cen,rx,ry in (("cuff",(s*0.236,0.044,1.062),0.037,0.035),
                         ("wrist",(s*0.302,-0.005,0.860),0.0285,0.027)):
        ringpts=[]
        tang=Vector((s*0.35,-0.25,-0.9)).normalized()
        uu=Vector((0,1,0)).cross(tang).normalized(); vv=tang.cross(uu).normalized()
        for j in range(20):
            a=2*math.pi*j/20
            ringpts.append(tuple(Vector(cen)+rx*math.cos(a)*uu+ry*math.sin(a)*vv))
        ringpts.append(ringpts[0])
        trims.append(tube(f"glove_{side}_trim_{nm}",ringpts,[0.0035]*len(ringpts),segs=7))
    seam=[(s*0.272,0.030,1.060),(s*0.288,0.016,0.985),(s*0.306,0.002,0.925),(s*0.322,-0.006,0.868)]
    trims.append(tube(f"glove_{side}_trim_seam",seam,[0.0032]*4,segs=7))
    new_gloves.append(join_objs(trims,f"boots_gloves__glove_{side}_trim"))
imported["boots_gloves"]+=new_gloves
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
def bbox(objs):
    pts=[o.matrix_world@v.co for o in objs for v in o.data.vertices]
    mn=[min(p[i] for p in pts) for i in range(3)];mx=[max(p[i] for p in pts) for i in range(3)]
    return {"min":[round(v,4) for v in mn],"max":[round(v,4) for v in mx],
            "size":[round(mx[i]-mn[i],4) for i in range(3)]}
stats={};total=0
for g,objs in imported.items():
    objs=[o for o in objs if o.name in bpy.context.scene.objects]
    tris=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs);total+=tris
    stats[g]={"parts":len(objs),"tris":tris,"bbox":bbox(objs),
      "objects":{o.name:{"tris":sum(len(p.vertices)-2 for p in o.data.polygons),"bbox":bbox([o])} for o in objs}}
stats["total"]={"parts":len(meshes),"tris":total,"bbox":bbox(meshes)}
print("STATS",json.dumps(stats))
with open(os.path.join(OUT,"assembly_stats.json"),"w") as fh: json.dump(stats,fh,indent=1)
# grey + wire shader, same as assembly
def mat(name,rgb):
    m=bpy.data.materials.new(name);m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"];b.inputs["Roughness"].default_value=0.85
    wf=m.node_tree.nodes.new("ShaderNodeWireframe");wf.inputs["Size"].default_value=0.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value=(*rgb,1);mix.inputs[2].default_value=(0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"])
    m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"]);return m
shades={"body":(0.46,0.46,0.48),"dress":(0.13,0.13,0.15),"boots_gloves":(0.15,0.15,0.17),
        "daggers_spine":(0.34,0.34,0.37)}
mats={k:mat("grey_"+k,v) for k,v in shades.items()}
sub={"scarf":mat("grey_scarf",(0.24,0.24,0.27)),"halo":mat("grey_halo",(0.42,0.42,0.45)),
     "details":mat("grey_halo2",(0.42,0.42,0.45)),"engraving":mat("grey_halo_d",(0.30,0.30,0.33)),
     "glyphs":mat("grey_halo_d2",(0.30,0.30,0.33)),"base":mats["body"]}
trim_mat=mat("grey_trim",(0.42,0.42,0.45))
for o in meshes:
    g=o["elyra_group"];m=mats[g]
    if g=="body": m=sub.get(o.name.split("__",1)[1].split('.')[0],mats[g])
    if "spine_cores" in o.name: m=mat("grey_core",(0.58,0.58,0.61))
    if "dagger" in o.name and "blade" in o.name: m=mat("grey_blade",(0.60,0.60,0.63))
    if "glove" in o.name and "trim" in o.name: m=trim_mat
    o.data.materials.clear();o.data.materials.append(m)
bpy.ops.object.select_all(action='DESELECT')
for o in meshes:o.select_set(True)
bpy.context.view_layer.objects.active=meshes[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_assembly_glovesfix.glb"),
    export_format='GLB',use_selection=True,export_apply=True)
# gloves+daggers only export
bpy.ops.object.select_all(action='DESELECT')
sel=[o for o in meshes if "glove" in o.name or "dagger" in o.name]
for o in sel:o.select_set(True)
bpy.context.view_layer.objects.active=sel[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_gloves_daggers_fix.glb"),
    export_format='GLB',use_selection=True,export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_assembly_glovesfix.blend"))
print("EXPORTED")
# renders
center=Vector((0,0,0.92))
def area(name,loc,power):
    bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object
    o.data.energy=power;o.data.size=2.5
    o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),260);area("fill",(-2.4,-2.2,1.3),120)
area("rim",(0,2.8,2.7),240);area("back",(1.5,3,2),210)
w=bpy.data.worlds.new("W");bpy.context.scene.world=w;w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=True
s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
views={
 "front":((0,-6,0.92),2.0,(0,0,0.92),(560,840)),
 "iso":((3.2,-3.2,2.4),2.1,(0,0,0.88),(700,840)),
 "hand_r_front":((0.315,-3,0.85),0.55,(0.315,0,0.85),(700,700)),
 "hand_r_iso":((1.6,-1.8,1.35),0.55,(0.315,0,0.85),(700,700)),
 "hands_front":((0,-3,0.85),0.95,(0,0,0.85),(900,700)),
}
only=os.environ.get("VIEWS","").split(",") if os.environ.get("VIEWS") else None
for name,(loc,scale,tgt,res) in views.items():
    if only and name not in only: continue
    cam.location=loc;cam.data.ortho_scale=scale
    cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res
    s.render.filepath=os.path.join(OUT,f"view_{name}.png")
    bpy.ops.render.render(write_still=True);print("RENDERED",name)
print("DONE")
