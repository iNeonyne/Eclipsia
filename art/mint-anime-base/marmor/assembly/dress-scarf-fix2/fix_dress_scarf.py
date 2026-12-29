import bpy, os, math, json
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT=os.path.join(D,"assembly/dress-scarf-fix2"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"assembly/no-weapon/elyra_mc_no_weapon.glb"))
body=[o for o in bpy.context.scene.objects if o.type=='MESH']
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"hair/elyra_hair.glb"))
hair=[o for o in bpy.context.scene.objects if o.type=='MESH' and o not in body]
for o in body+hair:
    o.data=o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity(); o.name=o.name.split(".")[0]

def smooth(a,b,x):
    t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def gauss(x,c,w): return math.exp(-((x-c)/w)**2)

# --- dress displacement field (same for all dress parts incl trim/lining: no detach) ---
def dress_disp(p):
    x,y,z=p.x,p.y,p.z; dx=dy=dz=0.0
    # bodice: corset cinch at waist, bust shaping, front flatten taper to hip point sides
    if z>0.88:
        cinch=gauss(z,1.07,0.09)
        dx-=x*0.04*cinch
        if y<0: dy-=y*0.02*cinch  # pull front in (y negative -> dy positive? -y*.. positive yes)
        # bust lobes: push front out at |x|~0.07, z~1.30
        if y<-0.03:
            lobe=gauss(abs(x),0.072,0.045)*gauss(z,1.30,0.07)
            dy-=0.012*lobe
        # underbust tuck
        if y<0: dy+=0.008*gauss(z,1.20,0.035)*gauss(abs(x),0.0,0.11)
    # skirt flow: flare + back sweep + travelling folds + front-edge curl
    if z<1.02:
        t=max(0,min(1,(1.02-z)/0.85))
        s=1 if x>=0 else -1
        dx+=s*0.055*(t**1.6)
        dy+=0.045*(t**2)                      # sweep back like art
        if y<-0.01: dy-=0.035*t*t             # front edges curl forward/out
        theta=math.atan2(y,x+1e-6)
        fold=0.020*t*math.sin(13*theta+5.0*z+1.2)
        r=math.hypot(x,y)+1e-6
        dx+=fold*x/r; dy+=fold*y/r
        dz+=0.010*t*math.sin(9*theta+2.0)     # hem undulation
    return Vector((x+dx,y+dy,z+dz))

for o in body:
    if o.name.startswith("dress__"):
        for v in o.data.vertices: v.co=dress_disp(v.co)
        o.data.update()

# --- scarf: diagonal wrap tilt + tail flow/widen/wave ---
for o in body:
    if o.name in ("scarf_cowl","scarf_wrap1","scarf_wrap2"):
        for v in o.data.vertices:
            v.co.z+=v.co.x*0.10   # diagonal wrap like art
            # soften: slight inward at bottom of cowl
            if v.co.z<1.36: v.co.x*=0.97; v.co.y*=0.97
        o.data.update()
    if o.name.startswith("scarf_tail"):
        # per-z-bin centroids for widening
        bins={}
        for v in o.data.vertices:
            k=round(v.co.z*10); bins.setdefault(k,[]).append(v.co.copy())
        cent={k:sum(vs,Vector())/len(vs) for k,vs in bins.items()}
        phase={"scarf_tail_front":0.0,"scarf_tail_back_main":2.1,"scarf_tail_back_side":4.0}[o.name]
        for v in o.data.vertices:
            x,y,z=v.co; t=max(0,min(1,(1.41-z)/1.25))
            c=cent[round(z*10)]
            x=c.x+(x-c.x)*(1+0.30*t)          # widen toward tip
            y=c.y+(y-c.y)*(1+0.18*t)
            s=1 if c.x>=0 else -1
            x+=s*0.065*(t**2)                  # flow outward away from body
            y+=0.035*math.sin(z*8.0+phase)*t    # travelling wave
            if "back" in o.name: y+=0.05*(t**2) # back tails sweep back, centre clear
            else: y-=0.03*(t**2)                # front tail forward
            v.co=Vector((x,y,z))
        o.data.update()

# --- bodice detail seams as separate thin tubes on front surface ---
bod=[o for o in body if o.name=="dress__dress_bodice"][0]
# front surface y at (x,z): nearest bodice verts in z band, min y per x bin approx via ellipse fit per z
def front_y(x,z):
    cand=[v.co for v in bod.data.vertices if abs(v.co.z-z)<0.02 and v.co.y<0]
    if not cand: return -0.10
    rx=max(abs(c.x) for c in cand); ymin=min(c.y for c in cand)
    f=max(0.0,1-(x/max(rx,1e-4))**2)
    return ymin*math.sqrt(f)-0.004
def seam(name,pts,r=0.0035):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=2
    sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
    for p,co in zip(sp.points,pts): p.co=(*co,1)
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.name=name; o.select_set(False)
    return o
seams=[]
# underbust seam arc
seams.append(seam("dress_detail_underbust",[(x,front_y(x,1.205-0.02*(1-(x/0.13)**2)),1.205-0.02*(1-(x/0.13)**2)) for x in [i*0.13/8 for i in range(-8,9)]]))
# centre vertical seam waist->underbust->neckline
seams.append(seam("dress_detail_centre",[(0,front_y(0,z),z) for z in [0.98+i*0.04 for i in range(11)]]))
# princess seams
for s,nm in [(1,"r"),(-1,"l")]:
    seams.append(seam(f"dress_detail_princess_{nm}",[(s*(0.055+0.02*math.sin((z-1.0)*4)),front_y(s*0.06,z),z) for z in [0.97+i*0.04 for i in range(11)]]))
# diagonal wrap seam across bodice
seams.append(seam("dress_detail_diagonal",[(x,front_y(x,1.16+x*0.55),1.16+x*0.55) for x in [i*0.12/8 for i in range(-8,9)]]))
# waist band seam
seams.append(seam("dress_detail_waist",[(x,front_y(x,1.045),1.045) for x in [i*0.115/8 for i in range(-8,9)]]))

# materials grey groups
def mat(name,rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.85
    wf=m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value=0.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB"); mix.inputs[1].default_value=(*rgb,1); mix.inputs[2].default_value=(0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"]); m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"])
    return m
M={"base":mat("g_base",(0.46,0.46,0.48)),"dress":mat("g_dress",(0.13,0.13,0.15)),"scarf":mat("g_scarf",(0.22,0.22,0.26)),
"boots":mat("g_boots",(0.19,0.19,0.21)),"halo":mat("g_halo",(0.42,0.42,0.45)),"core":mat("g_core",(0.58,0.58,0.61)),
"spine":mat("g_spine",(0.34,0.34,0.37)),"hair":mat("g_hair",(0.62,0.62,0.65)),"detail":mat("g_detail",(0.55,0.55,0.58))}
for o in body+seams:
    n=o.name
    m=M["scarf"] if n.startswith("scarf_") else M["detail"] if n.startswith("dress_detail") else M["core"] if "spine_cores" in n else M["spine"] if "spine" in n else M["halo"] if ("__halo" in n or "__details" in n or "__engraving" in n or "__glyphs" in n) else M["dress"] if n.startswith("dress__") else M["boots"] if (n.startswith("boot_") or "__glove_" in n) else M["base"]
    o.data.materials.clear(); o.data.materials.append(m)
for o in hair: o.data.materials.clear(); o.data.materials.append(M["hair"])

# export fixed full assembly WITHOUT hair (candidate lane copy) + dress/scarf only
bpy.ops.object.select_all(action='DESELECT')
for o in body+seams: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_dress_scarf_fix2.glb"),use_selection=True,export_apply=True)
bpy.ops.object.select_all(action='DESELECT')
for o in body+seams:
    if o.name.startswith(("dress__","scarf_","dress_detail")): o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_dress_scarf_fix2_parts.glb"),use_selection=True,export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_dress_scarf_fix2.blend"))

stats={"parts":len(body)+len(seams),"tris":sum(len(o.data.polygons) for o in body+seams)}
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w")); print("STATS",stats)

center=Vector((0,0,0.92))
def area(name,loc,power):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.data.energy=power; o.data.size=2.5
    o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
area("key",(2.2,-3,2.5),260); area("fill",(-2.4,-2.2,1.3),120); area("rim",(0,2.8,2.7),240); area("back",(1.5,3,2),210)
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1); w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; s.camera=cam; cam.data.type='ORTHO'
for name,loc in {"1_front":(0,-6,0.92),"2_back":(0,6,0.92),"3_left":(6,0,0.92),"4_right":(-6,0,0.92)}.items():
    cam.location=loc; cam.data.ortho_scale=2.0
    cam.rotation_euler=(Vector((0,0,0.92))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=560,840
    s.render.filepath=os.path.join(OUT,f"view_{name}.png"); bpy.ops.render.render(write_still=True); print("RENDERED",name)
print("DONE")
