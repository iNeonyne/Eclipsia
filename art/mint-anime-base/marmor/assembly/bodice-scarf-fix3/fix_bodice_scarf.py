import bpy, os, math, json
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT=os.path.join(D,"assembly/bodice-scarf-fix3"); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"assembly/merged-latest/elyra_mc_merged_latest.glb"))
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
for o in objs:
    o.data=o.data.copy(); o.data.transform(o.matrix_world.copy()); o.matrix_world.identity(); o.name=o.name.split(".")[0]
def g(x,c,w): return math.exp(-((x-c)/w)**2)
def ss(a,b,x):
    t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)

# Bodice field: hourglass, bust lobes, underbust tuck, diagonal neckline, front cover at waist (no base poke)
def bodice(p):
    x,y,z=p.x,p.y,p.z
    if z<0.86: return p
    cinch=g(z,1.065,0.075)
    x*= (1-0.075*cinch)
    if abs(x)>0.08: x+= (0.012 if x>0 else -0.012)*g(z,1.01,0.06)  # cover waist side patch                      # narrower waist sides
    if y<0: y-=0.007*cinch*g(abs(x),0,0.10)  # front stays covering base
    if y<-0.03:
        y-=0.014*g(abs(x),0.070,0.042)*g(z,1.295,0.065)   # bust lobes
        y+=0.009*g(z,1.195,0.032)*g(abs(x),0,0.11)        # underbust tuck
        y-=0.006*g(z,1.13,0.05)*g(abs(x),0,0.09)          # lower ribs out, cover
    # diagonal neckline: front top edge slopes down toward her left (+x)
    if z>1.33 and y<0: z-=0.045*ss(1.33,1.41,z)*ss(-0.10,0.12,x)
    # princess shaping: slight vertical fold ripple on front
    if y<-0.05 and 0.95<z<1.35: y-=0.0025*math.sin(x*90)*g(z,1.15,0.18)
    return Vector((x,y,z))
for o in objs:
    if o.name.startswith(("dress__dress_bodice","dress__dress_trim","dress_detail","dress__dress_clasp","dress__dress_strap")):
        for v in o.data.vertices:
            if v.co.z>0.86: v.co=bodice(v.co)
        o.data.update()

# Scarf cowl/wraps: fuller layered wrap, stronger diagonal, fold ripple
for o in objs:
    if o.name in ("scarf_cowl","scarf_wrap1","scarf_wrap2"):
        for v in o.data.vertices:
            x,y,z=v.co
            th=math.atan2(y,x+1e-6); r=math.hypot(x,y)+1e-6
            fold=0.006*math.sin(7*th+ (2.0 if o.name=="scarf_wrap1" else 0.0))
            s=1.055+fold/r
            v.co=Vector((x*s, y*s, z + x*0.16 + 0.004*math.sin(5*th)))
        o.data.update()
    if o.name.startswith("scarf_tail"):
        bins={}
        for v in o.data.vertices: bins.setdefault(round(v.co.z*20),[]).append(v.co.copy())
        cent={k:sum(vs,Vector())/len(vs) for k,vs in bins.items()}
        phase={"scarf_tail_front":0.0,"scarf_tail_back_main":2.1,"scarf_tail_back_side":4.0}.get(o.name,1.0)
        for v in o.data.vertices:
            x,y,z=v.co; t=max(0,min(1,(1.41-z)/1.30)); c=cent[round(z*20)]
            lx,ly=x-c.x,y-c.y
            # taper toward shredded tip, twist ribbon as it falls
            w=1+0.18*math.sin(t*3.14)-0.38*(t**3)
            ang=0.55*t*(1 if "front" in o.name else -1)
            rx=(lx*math.cos(ang)-ly*math.sin(ang))*w
            ry=(lx*math.sin(ang)+ly*math.cos(ang))*(1-0.15*t)
            # curled edges + travelling wave + outward flow
            ry+= (lx*lx)*2.2*t
            s=1 if c.x>=0 else -1
            nx=c.x+rx + s*0.045*(t**2) + 0.020*math.sin(z*7+phase)*t
            ny=c.y+ry + 0.030*math.sin(z*6.2+phase+1.3)*t
            if "back" in o.name: ny+=0.045*(t**2); nx+=s*0.02*t  # sweep back/out, spine clear
            else: ny-=0.035*(t**2)
            nz=z - 0.05*(t**3) + 0.018*t*math.sin(lx*140+phase)  # longer, shredded tip line
            v.co=Vector((nx,ny,max(nz,0.03)))
        o.data.update()

# New detail seams: diagonal wrap x2 + neckline V (separate tubes, on bodice front)
bod=[o for o in objs if o.name=="dress__dress_bodice"][0]
def front_y(x,z):
    cand=[v.co for v in bod.data.vertices if abs(v.co.z-z)<0.02 and v.co.y<0]
    if not cand: return -0.10
    rx=max(abs(c.x) for c in cand); ymin=min(c.y for c in cand)
    return ymin*math.sqrt(max(0.0,1-(x/max(rx,1e-4))**2))-0.005
def seam(name,pts,r=0.0032):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=2
    sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
    for p,co in zip(sp.points,pts): p.co=(*co,1)
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.name=name; o.select_set(False)
    return o
new=[]
objs=objs+new

def mat(name,rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.85
    wf=m.node_tree.nodes.new("ShaderNodeWireframe"); wf.inputs["Size"].default_value=0.0012
    mix=m.node_tree.nodes.new("ShaderNodeMixRGB"); mix.inputs[1].default_value=(*rgb,1); mix.inputs[2].default_value=(0.05,0.05,0.06,1)
    m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"]); m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"])
    return m
M={"base":mat("g_base",(0.46,0.46,0.48)),"dress":mat("g_dress",(0.13,0.13,0.15)),"scarf":mat("g_scarf",(0.22,0.22,0.26)),
"boots":mat("g_boots",(0.19,0.19,0.21)),"halo":mat("g_halo",(0.42,0.42,0.45)),"core":mat("g_core",(0.58,0.58,0.61)),
"spine":mat("g_spine",(0.34,0.34,0.37)),"hair":mat("g_hair",(0.62,0.62,0.65)),"detail":mat("g_detail",(0.55,0.55,0.58)),
"eye":mat("g_eye",(0.72,0.72,0.74)),"dark":mat("g_dark",(0.08,0.08,0.09)),"iris":mat("g_iris",(0.22,0.22,0.24))}
for o in objs:
    n=o.name
    m=(M["hair"] if n.startswith("hair_") else M["eye"] if n.startswith("face_eye") or n=="face_nose" else
       M["iris"] if n.startswith("face_iris") else M["dark"] if n.startswith("face_") else
       M["scarf"] if n.startswith("scarf_") else M["detail"] if n.startswith("dress_detail") else
       M["core"] if "spine_cores" in n else M["spine"] if "spine" in n else
       M["halo"] if ("__halo" in n or "__details" in n or "__engraving" in n or "__glyphs" in n) else
       M["dress"] if n.startswith(("dress__","dress_hip")) else
       M["boots"] if (n.startswith("boot_") or "__glove_" in n or n.startswith("glove_")) else M["base"])
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True

xs=[v.co.x for o in objs for v in o.data.vertices]; ys=[v.co.y for o in objs for v in o.data.vertices]; zs=[v.co.z for o in objs for v in o.data.vertices]
stats={"parts":len(objs),"polys":sum(len(o.data.polygons) for o in objs),
 "bbox_m":[round(max(xs)-min(xs),3),round(max(ys)-min(ys),3),round(max(zs)-min(zs),3)],"z_min":round(min(zs),4),"weapons":0}
print("STATS",json.dumps(stats)); json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_bodice_scarf_fix3.glb"),export_format='GLB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_bodice_scarf_fix3.blend"))

def area(loc,power,target=(0,0,0.92)):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.data.energy=power; o.data.size=2.5
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area((2.2,-3,2.5),260); area((-2.4,-2.2,1.3),120); area((0,2.8,2.7),240); area((1.5,3,2),210)
w=bpy.data.worlds.new("W"); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1); w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add(); cam=bpy.context.object; s.camera=cam; cam.data.type='ORTHO'
def render(name,loc,target,ortho,res):
    cam.location=loc; cam.data.ortho_scale=ortho
    cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res; s.render.filepath=os.path.join(OUT,name)
    bpy.ops.render.render(write_still=True); print("RENDERED",name)
for name,loc in {"1_front":(0,-6,0.92),"2_back":(0,6,0.92),"3_left":(6,0,0.92),"4_right":(-6,0,0.92)}.items():
    render(f"view_{name}.png",loc,(0,0,0.92),2.0,(560,840))
render("view_torso_front.png",(0,-6,1.22),(0,0,1.22),0.85,(700,700))
print("DONE")
