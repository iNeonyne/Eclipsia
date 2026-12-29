import bpy,os,json,math
from mathutils import Vector
D=os.path.expanduser("~/workspace/Eclipsia/art/mint-anime-base/marmor")
OUT=os.path.join(D,"assembly/fix-boots-gloves-proportions");os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=os.path.join(D,"assembly/no-weapon/elyra_mc_no_weapon.glb"))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
for o in meshes:
 o.data=o.data.copy();o.data.transform(o.matrix_world.copy());o.matrix_world.identity();o.name=o.name.split('.')[0]

def smooth(a,b,x):
 t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
# 1 proportions: gentle slenderize all but halo (no waist pass)
for o in meshes:
 if any(k in o.name for k in ("__halo","__details","__engraving","__glyphs")):continue
 for v in o.data.vertices:
  v.co.x*=0.94;v.co.y*=0.97
# 2 base legs hidden inside boots -> thigh patches gone; blend at boot top
base=[o for o in meshes if o.name=="body__base"][0]
for v in base.data.vertices:
 if v.co.z<0.94 and abs(v.co.x)>0.025:
  s=1-smooth(0.80,0.94,v.co.z)  # 1 below .80, 0 above .94
  cx=0.089 if v.co.x>0 else -0.089
  f=1-0.13*s
  v.co.x=cx+(v.co.x-cx)*f;v.co.y*= (1-0.10*s)
# 3 boots: lower/narrow top, pointed front, curved plates, shorter toe
for o in meshes:
 if not o.name.startswith("boot_"):continue
 side=1 if "_r_" in o.name else -1;cx=side*0.089
 for v in o.data.vertices:
  if "shaft" in o.name or "top_trim" in o.name:
   t=smooth(0.62,0.86,v.co.z)
   f=1-0.10*t
   v.co.x=cx+(v.co.x-cx)*f;v.co.y*= (1-0.06*t)
   if v.co.z>0.74:
    v.co.z=0.74+(v.co.z-0.74)*0.62  # top ~0.815
    if v.co.y<-0.045:v.co.z+=0.035*smooth(-0.045,-0.085,v.co.y) if False else 0.035*max(0,min(1,(-v.co.y-0.045)/0.04))
  if "knee_armor" in o.name:
   dx=v.co.x-cx;v.co.x=cx+dx*0.58
   v.co.y-=0.018+0.016*max(0,1-abs(dx)/0.035)  # curved bulge forward
   v.co.z=0.475+(v.co.z-0.475)*0.55
  if "shin_armor" in o.name:
   dx=v.co.x-cx;v.co.x=cx+dx*0.34
   v.co.y-=0.048+0.010*max(0,1-abs(dx)/0.02)
   v.co.z=0.26+(v.co.z-0.26)*0.8
  if "chevron" in o.name:
   v.co.x=cx+(v.co.x-cx)*0.85;v.co.y-=0.020
  if "foot" in o.name or "sole" in o.name:
   if v.co.y<-0.10:v.co.y=-0.10+(v.co.y+0.10)*0.72  # toe -0.182->-0.159
   v.co.x=cx+(v.co.x-cx)*0.92
  if "side_chain" in o.name:
   v.co.x-=side*0.008
# 4 gloves: slim forearm, uncurl fist front, add relaxed fingers
for o in meshes:
 if "__glove_" not in o.name or "trim" in o.name:continue
 side=1 if "_r" in o.name else -1
 for v in o.data.vertices:
  if v.co.z>0.90: # forearm radial slim around arm axis approx
   t=(v.co.z-0.90)/0.30;cx=side*(0.296-0.085*t)
   v.co.x=cx+(v.co.x-cx)*0.90;v.co.y=0.02+(v.co.y-0.02)*0.90
  if v.co.z<0.865: # fist -> palm: pull curled fingers back, lengthen down
   if v.co.y<0.0:v.co.y*=0.45
   v.co.z=0.865+(v.co.z-0.865)*1.18
   cx=side*0.305;v.co.x=cx+(v.co.x-cx)*0.92

def tube(name,pts,r0,r1):
 # pts list Vector, rings in x-y plane approx (fingers mostly vertical)
 verts=[];faces=[];N=8
 for i,p in enumerate(pts):
  r=r0+(r1-r0)*i/(len(pts)-1)
  for j in range(N):
   a=2*math.pi*j/N;verts.append((p.x+r*math.cos(a),p.y+r*math.sin(a)*0.85,p.z))
 for i in range(len(pts)-1):
  for j in range(N):
   a=i*N+j;b=i*N+(j+1)%N;c=(i+1)*N+(j+1)%N;d=(i+1)*N+j;faces.append((a,b,c,d))
 # tip cap fan
 top=len(verts);verts.append(tuple(pts[0]+Vector((0,0,0.01))))
 for j in range(N):faces.append(((j+1)%N,j,top))
 tip=len(verts);verts.append(tuple(pts[-1]+Vector((0,0,-0.012))))
 for j in range(N):faces.append(((len(pts)-1)*N+j,(len(pts)-1)*N+(j+1)%N,tip))
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
 ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob);return ob

new=[]
for side,label in ((1,'r'),(-1,'l')):
 # 4 fingers spread across palm width (x), lengths middle longest, slight curl forward (-y) + outward
 for i,(dx,length) in enumerate([(-0.021,0.10),(-0.007,0.12),(0.007,0.112),(0.021,0.092)]):
  x0=side*0.305+dx; y0=0.005
  pts=[Vector((x0,y0,0.83)),Vector((x0+side*0.004,y0-0.004,0.83-length*0.45)),
       Vector((x0+side*0.007,y0-0.012,0.83-length*0.8)),Vector((x0+side*0.009,y0-0.022,0.83-length))]
  new.append(tube(f"glove_{label}_finger{i}",pts,0.0068,0.0042))
 # thumb inner-front angled
 x0=side*0.278
 pts=[Vector((x0,-0.018,0.825)),Vector((x0-side*0.012,-0.030,0.775)),Vector((x0-side*0.018,-0.036,0.725))]
 new.append(tube(f"glove_{label}_thumb",pts,0.0075,0.0048))
meshes+=new
# grey wire mats (same as prior lanes)
def mat(name,rgb):
 m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Roughness"].default_value=0.85
 wf=m.node_tree.nodes.new("ShaderNodeWireframe");wf.inputs["Size"].default_value=0.0012
 mix=m.node_tree.nodes.new("ShaderNodeMixRGB");mix.inputs[1].default_value=(*rgb,1);mix.inputs[2].default_value=(0.05,0.05,0.06,1)
 m.node_tree.links.new(wf.outputs["Fac"],mix.inputs["Fac"]);m.node_tree.links.new(mix.outputs["Color"],b.inputs["Base Color"]);return m
M={"base":mat("g_base",(0.46,0.46,0.48)),"dress":mat("g_dress",(0.13,0.13,0.15)),"scarf":mat("g_scarf",(0.22,0.22,0.26)),
"boots":mat("g_boots",(0.19,0.19,0.21)),"gloves":mat("g_gloves",(0.19,0.19,0.21)),"halo":mat("g_halo",(0.42,0.42,0.45)),
"halo_d":mat("g_halo_d",(0.30,0.30,0.33)),"core":mat("g_core",(0.58,0.58,0.61)),"spine":mat("g_spine",(0.34,0.34,0.37))}
for o in meshes:
 n=o.name
 m=(M["scarf"] if n.startswith("scarf_") else M["core"] if "spine_cores" in n else M["spine"] if "spine" in n else
    M["halo"] if "__halo" in n or "__details" in n else M["halo_d"] if "__engraving" in n or "__glyphs" in n else
    M["dress"] if n.startswith("dress__") else M["boots"] if n.startswith("boot_") else
    M["gloves"] if "__glove_" in n or n.startswith("glove_") else M["base"])
 o.data.materials.clear();o.data.materials.append(m)
def tris(o):return sum(len(p.vertices)-2 for p in o.data.polygons)
pts=[v.co for o in meshes for v in o.data.vertices]
stats={"parts":len(meshes),"tris":sum(tris(o) for o in meshes),
 "bbox_size":[round(max(p[i] for p in pts)-min(p[i] for p in pts),4) for i in range(3)],
 "z_min":round(min(p.z for p in pts),4),"objects":sorted(o.name for o in meshes)}
print("STATS",json.dumps(stats))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
bpy.ops.object.select_all(action='DESELECT')
for o in meshes:o.select_set(True)
bpy.context.view_layer.objects.active=meshes[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_mc_fix_boots_gloves_proportions.glb"),export_format='GLB',use_selection=True,export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_mc_fix_boots_gloves_proportions.blend"))
# renders
center=Vector((0,0,0.92))
def area(loc,power):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.size=2.5
 o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
area((2.2,-3,2.5),260);area((-2.4,-2.2,1.3),120);area((0,2.8,2.7),240);area((1.5,3,2),210)
w=bpy.data.worlds.new("W");bpy.context.scene.world=w;w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.16,0.18,1);w.node_tree.nodes["Background"].inputs[1].default_value=0.30
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=True;s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
views={"1_front":((0,-6,0.92),2.0,(0,0,0.92),(480,720)),"2_back":((0,6,0.92),2.0,(0,0,0.92),(480,720)),
"3_left":((6,0,0.92),2.0,(0,0,0.92),(480,720)),"4_right":((-6,0,0.92),2.0,(0,0,0.92),(480,720)),
"hand":((0.30,-2,0.78),0.42,(0.30,0,0.78),(560,560)),"boots":((0,-2,0.42),0.95,(0,0,0.42),(560,560))}
for name,(loc,scale,tgt,res) in views.items():
 cam.location=loc;cam.data.ortho_scale=scale
 cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 s.render.resolution_x,s.render.resolution_y=res
 s.render.filepath=os.path.join(OUT,f"view_{name}.png");bpy.ops.render.render(write_still=True);print("RENDERED",name)
