import bpy,os,json,math
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor/assembly")
OUT=os.path.join(D,"face-fringe-fix2");os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"merged-latest/elyra_mc_merged_latest.glb"))
for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
 o.data=o.data.copy();o.data.transform(o.matrix_world.copy());o.matrix_world.identity()
def clamp(v,a,b):return max(a,min(b,v))
def smooth(a,b,x):
 t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t)
# Face: softer/wider jaw, shorter chin, fuller cheeks
base=bpy.data.objects["body__base"]
for v in base.data.vertices:
 x,y,z=v.co
 if z<1.40:continue
 jaw=smooth(1.42,1.475,z)*(1-smooth(1.515,1.565,z))
 cheek=smooth(1.49,1.535,z)*(1-smooth(1.565,1.61,z))
 x*=1+0.055*jaw+0.025*cheek
 lift=0.010*(1-smooth(1.445,1.525,z))*smooth(1.405,1.45,z)
 chin=math.exp(-((z-1.455)/0.030)**2)*math.exp(-(x/0.035)**2)
 if y<-0.045:y+=0.005*chin
 v.co.x,v.co.y,v.co.z=x,y,z+lift
base.data.update()
# Fringe: diagonal sweep, raise tips (more on viewer-right), soften spikes, sweep tips +x
for o in bpy.context.scene.objects:
 if o.type!='MESH':continue
 n=o.name
 if n.startswith(("hair_fringe","hair_fronttop","hair_groovefill")):
  for v in o.data.vertices:
   x,y,z=v.co
   low=1-smooth(1.575,1.665,z)
   diag=smooth(-0.075,0.085,x)  # right side shorter like art
   v.co.z+=low*(0.010+0.030*diag)
   v.co.x+=low*0.010
   v.co.y-=low*0.002
  o.data.update()
 if n.startswith("hair_sidelock"):
  s=-1 if n.endswith("_l") else 1
  for v in o.data.vertices:
   low=1-smooth(1.46,1.60,v.co.z)
   v.co.x-=s*low*0.007; v.co.y-=low*0.004; v.co.z+=low*0.006
  o.data.update()
 if n.startswith("hair_wisp"):
  s=-1 if n.endswith("_l") else 1
  for v in o.data.vertices:
   low=1-smooth(1.44,1.56,v.co.z); v.co.x-=s*low*0.005; v.co.z+=low*0.008
  o.data.update()
# Face parts: almond eyes, brows clear of fringe
for o in bpy.context.scene.objects:
 if o.type!='MESH' or not o.name.startswith("face_"):continue
 vs=[v.co for v in o.data.vertices]; cx=sum(v.x for v in vs)/len(vs); cz=sum(v.z for v in vs)/len(vs)
 for v in o.data.vertices:
  if "eye" in o.name or "iris" in o.name or "pupil" in o.name:
   v.co.x=cx+(v.co.x-cx)*1.08; v.co.z=cz+(v.co.z-cz)*0.74+0.004
  elif "brow" in o.name: v.co.z+=0.007
  elif "lash" in o.name: v.co.z+=0.003
  elif "mouth" in o.name: v.co.z+=0.004; v.co.x*=0.85
  elif "nose" in o.name: v.co.z+=0.002
 o.data.update()
# materials grey wire (same as merged)
def mat(name,rgb):
 m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Roughness"].default_value=.85
 wf=m.node_tree.nodes.new("ShaderNodeWireframe");wf.inputs["Size"].default_value=.0012
 mix=m.node_tree.nodes.new("ShaderNodeMixRGB");mix.inputs[1].default_value=(*rgb,1);mix.inputs[2].default_value=(.05,.05,.06,1)
 m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"]);m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"]);return m
M={"base":mat("g_base",(.46,.46,.48)),"dress":mat("g_dress",(.13,.13,.15)),"scarf":mat("g_scarf",(.22,.22,.26)),"boots":mat("g_boots",(.19,.19,.21)),"halo":mat("g_halo",(.42,.42,.45)),"core":mat("g_core",(.58,.58,.61)),"spine":mat("g_spine",(.34,.34,.37)),"hair":mat("g_hair",(.62,.62,.65)),"eye":mat("g_eye",(.72,.72,.74)),"dark":mat("g_dark",(.08,.08,.09)),"iris":mat("g_iris",(.22,.22,.24))}
for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
 n=o.name
 m=M["hair"] if n.startswith("hair_") else M["eye"] if n.startswith("face_eye") or n=="face_nose" else M["iris"] if n.startswith("face_iris") else M["dark"] if n.startswith("face_") else M["scarf"] if n.startswith("scarf_") else M["core"] if "spine_cores" in n else M["spine"] if "spine" in n else M["halo"] if "__halo" in n or "__details" in n or "__engraving" in n or "__glyphs" in n else M["dress"] if n.startswith(("dress__","dress_detail","dress_hip")) else M["boots"] if n.startswith("boot_") or "__glove_" in n or n.startswith("glove_") else M["base"]
 o.data.materials.clear();o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=True
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
stats={"parts":len(objs),"polys":sum(len(o.data.polygons) for o in objs),"weapons":0}
print("STATS",json.dumps(stats));json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_face_fringe_fix2.glb"),export_format='GLB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_face_fringe_fix2.blend"))
def area(loc,power,target):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.size=2.5
 o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area((2.2,-3,2.5),260,(0,0,.92));area((-2.4,-2.2,1.3),120,(0,0,.92));area((0,2.8,2.7),240,(0,0,.92));area((1.5,3,2),210,(0,0,.92))
w=bpy.data.worlds.new("W");bpy.context.scene.world=w;w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(.16,.16,.18,1);w.node_tree.nodes["Background"].inputs[1].default_value=.30
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=True;s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
def render(name,loc,target,ortho,res):
 cam.location=loc;cam.data.ortho_scale=ortho;cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 s.render.resolution_x,s.render.resolution_y=res;s.render.filepath=os.path.join(OUT,name);bpy.ops.render.render(write_still=True);print("RENDERED",name)
render("view_head_front.png",(0,-6,1.56),(0,0,1.56),.44,(700,700))
render("view_head_34.png",(2.8,-5.2,1.62),(0,0,1.55),.46,(700,700))
render("view_head_side.png",(6,0,1.56),(0,0,1.56),.44,(700,700))
render("view_full_front.png",(0,-6,.92),(0,0,.92),2.0,(560,840))
print("DONE")
