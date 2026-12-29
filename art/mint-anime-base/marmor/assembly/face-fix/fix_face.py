import bpy, os, json, math
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor/assembly")
OUT=os.path.join(D,"face-fix"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"hips-midriff-fix/elyra_mc_hips_midriff_fix.glb"))
for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
    o.data=o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity()

def clamp(v,a,b): return max(a,min(b,v))
def smooth(a,b,x):
    t=clamp((x-a)/(b-a),0,1); return t*t*(3-2*t)

# --- Careful small face proportion deform on base head only ---
base=bpy.data.objects["body__base"]; moved=0
for v in base.data.vertices:
    x,y,z=v.co.x,v.co.y,v.co.z
    if z<1.40: continue
    # Shorten lower face: lift chin/jaw, fading to zero at cheek/eye line.
    lift=0.024*(1-smooth(1.44,1.555,z))*smooth(1.40,1.45,z)
    # Narrow jaw slightly, keep cheekbones.
    jaw=(1-smooth(1.50,1.565,z))*smooth(1.42,1.47,z)
    x*= (1-0.080*jaw)
    # Soft chin: pull low centre-front back a little.
    chin=math.exp(-((z-1.455)/0.028)**2)*math.exp(-(x/0.030)**2)
    if y<-0.05: y+=0.006*chin
    # Gentle eye-socket indent on front.
    for sx in (-0.037,0.037):
        sock=math.exp(-(((x-sx)/0.026)**2+((z-1.552)/0.024)**2))
        if y<-0.06: y+=0.0035*sock
    # Flatten muzzle/centre front very slightly (less long/round read).
    muz=math.exp(-((z-1.505)/0.045)**2)*math.exp(-(x/0.045)**2)
    if y<-0.07: y+=0.003*muz
    if abs(lift)>1e-6 or jaw>0.01: moved+=1
    v.co.x,v.co.y,v.co.z=x,y,z+lift
base.data.update(); print("FACE_DEFORM moved",moved)

# --- Materials grey+wire ---
def mat(name,rgb):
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
"spine":mat("grey_spine",(0.34,0.34,0.37)),"hair":mat("grey_hair",(0.62,0.62,0.65)),
"eye":mat("grey_eye",(0.72,0.72,0.74)),"dark":mat("grey_face_dark",(0.08,0.08,0.09)),
"iris":mat("grey_iris",(0.22,0.22,0.24))}
for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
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

def finish(o,material):
    for p in o.data.polygons: p.use_smooth=True
    o.data.materials.clear(); o.data.materials.append(material); return o

def ellipsoid(name,loc,scale,material,almond=False):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if almond:  # taper inner/outer corners
        for v in o.data.vertices:
            t=abs(v.co.x)/scale[0] if scale[0] else 0
            v.co.z*= (1-0.45*t*t)
        o.data.update()
    return finish(o,material)

def tube(name,pts,radius,material):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'
    cu.bevel_depth=radius; cu.bevel_resolution=3; cu.use_fill_caps=True
    sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
    for bp,p in zip(sp.bezier_points,pts):
        bp.co=p; bp.handle_left_type='AUTO'; bp.handle_right_type='AUTO'
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.name=name; o.select_set(False)
    return finish(o,material)

# Separate face parts (mesh only). Front is -Y.
for sign,label in [(-1,"l"),(1,"r")]:
    cx=sign*0.037
    ellipsoid(f"face_eye_{label}",(cx,-0.0880,1.552),(0.0155,0.0050,0.0105),M["eye"],almond=True)
    ellipsoid(f"face_iris_{label}",(cx,-0.0925,1.552),(0.0080,0.0025,0.0095),M["iris"])
    ellipsoid(f"face_pupil_{label}",(cx,-0.0948,1.552),(0.0035,0.0016,0.0050),M["dark"])
    # upper lash arc, thicker at outer corner
    tube(f"face_lash_{label}",
         [(cx-sign*0.016,-0.090,1.558),(cx-sign*0.007,-0.094,1.564),
          (cx+sign*0.006,-0.094,1.563),(cx+sign*0.017,-0.088,1.556)],0.0022,M["dark"])
    # soft brow, slightly straighter / calmer than fringe
    tube(f"face_brow_{label}",
         [(cx-sign*0.017,-0.090,1.574),(cx-sign*0.005,-0.094,1.579),
          (cx+sign*0.009,-0.093,1.577),(cx+sign*0.018,-0.087,1.572)],0.0017,M["dark"])

# Tiny nose ridge + small mouth (subtle geometry, no texture)
ellipsoid("face_nose",(0,-0.095,1.512),(0.004,0.004,0.008),M["eye"])
tube("face_mouth",[(-0.012,-0.092,1.492),(-0.004,-0.095,1.489),(0.004,-0.095,1.489),(0.012,-0.092,1.492)],0.0015,M["dark"])

allobj=[o for o in bpy.context.scene.objects if o.type=='MESH']
xs=[v.co.x for o in allobj for v in o.data.vertices]
ys=[v.co.y for o in allobj for v in o.data.vertices]
zs=[v.co.z for o in allobj for v in o.data.vertices]
stats={"parts":len(allobj),"polys":sum(len(o.data.polygons) for o in allobj),
 "bbox_m":[round(max(xs)-min(xs),3),round(max(ys)-min(ys),3),round(max(zs)-min(zs),3)],
 "z_min":round(min(zs),4),"z_max":round(max(zs),3),"weapons":0,
 "face_parts":[o.name for o in allobj if o.name.startswith("face_")]}
print("STATS",json.dumps(stats)); json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_face_fix.glb"),export_format='GLB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_face_fix.blend"))

def area(name,loc,power,target):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object
    o.data.energy=power; o.data.size=2.5
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),260,(0,0,0.92)); area("fill",(-2.4,-2.2,1.3),120,(0,0,0.92))
area("rim",(0,2.8,2.7),240,(0,0,0.92)); area("back",(1.5,3,2),210,(0,0,0.92))
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1)
w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8
s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; s.camera=cam; cam.data.type='ORTHO'
def render(name,loc,target,ortho,res):
    cam.location=loc; cam.data.ortho_scale=ortho
    cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res
    s.render.filepath=os.path.join(OUT,name)
    bpy.ops.render.render(write_still=True); print("RENDERED",name)
render("view_head_front.png",(0,-6,1.56),(0,0,1.56),0.44,(700,700))
render("view_head_34.png",(2.8,-5.2,1.62),(0,0,1.55),0.46,(700,700))
render("view_head_side.png",(6,0,1.56),(0,0,1.56),0.44,(700,700))
render("view_full_front.png",(0,-6,0.92),(0,0,0.92),2.0,(560,840))
print("DONE")
