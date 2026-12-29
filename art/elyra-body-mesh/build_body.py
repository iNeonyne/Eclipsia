import bpy, math, os, time
from mathutils import Vector
t0=time.time(); OUT=os.path.expanduser("~/workspace/Eclipsia/art/elyra-body-mesh")
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(n,g):
 m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"]
 b.inputs["Base Color"].default_value=(g,g,g,1);b.inputs["Roughness"].default_value=.55;return m
GREY=mat("grey",.42);DARK=mat("grey_dark",.28);MID=mat("grey_mid",.36)
def finish(o,m=GREY):
 o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=True
 return o
def mesh(name,verts,faces,m=GREY):
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
 o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);return finish(o,m)
def loft(name,profile,seg=28,m=GREY,cap=True):
 # profile z,rx,ry,cy,cx
 vs=[];fs=[]
 for z,rx,ry,cy,cx in profile:
  for i in range(seg):
   a=2*math.pi*i/seg;vs.append((cx+rx*math.sin(a),cy-ry*math.cos(a),z))
 for r in range(len(profile)-1):
  for i in range(seg):
   j=(i+1)%seg;fs.append((r*seg+i,r*seg+j,(r+1)*seg+j,(r+1)*seg+i))
 if cap:
  z,rx,ry,cy,cx=profile[0];vs.append((cx,cy,z-.01));c=len(vs)-1
  for i in range(seg):fs.append((c,(i+1)%seg,i))
  z,rx,ry,cy,cx=profile[-1];vs.append((cx,cy,z+.01));c=len(vs)-1;b=(len(profile)-1)*seg
  for i in range(seg):fs.append((c,b+i,b+(i+1)%seg))
 return mesh(name,vs,fs,m)
def tube(name,pts,radii,seg=18,m=GREY,flat=1.0):
 # pts list Vector, rings perpendicular approx using tangent frames
 vs=[];fs=[]
 for idx,(p,r) in enumerate(zip(pts,radii)):
  if idx==0:t=(pts[1]-pts[0]).normalized()
  elif idx==len(pts)-1:t=(pts[-1]-pts[-2]).normalized()
  else:t=(pts[idx+1]-pts[idx-1]).normalized()
  u=t.cross(Vector((0,1,0)))
  if u.length<.1:u=t.cross(Vector((1,0,0)))
  u.normalize();v=t.cross(u).normalized()
  for i in range(seg):
   a=2*math.pi*i/seg;off=u*(math.cos(a)*r)+v*(math.sin(a)*r*flat);vs.append(tuple(p+off))
 for r_ in range(len(pts)-1):
  for i in range(seg):
   j=(i+1)%seg;fs.append((r_*seg+i,r_*seg+j,(r_+1)*seg+j,(r_+1)*seg+i))
 vs.append(tuple(pts[0]));c=len(vs)-1
 for i in range(seg):fs.append((c,(i+1)%seg,i))
 vs.append(tuple(pts[-1]));c=len(vs)-1;b=(len(pts)-1)*seg
 for i in range(seg):fs.append((c,b+i,b+(i+1)%seg))
 return mesh(name,vs,fs,m)
def ellipsoid(name,scale,loc,m=GREY,rot=(0,0,0)):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc,rotation=tuple(math.radians(a) for a in rot))
 o=bpy.context.active_object;o.name=name;o.scale=scale;return finish(o,m)
def box(name,size,loc,m=GREY,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cube_add(location=loc,rotation=tuple(math.radians(a) for a in rot))
 o=bpy.context.active_object;o.name=name;o.dimensions=size;return finish(o,m)
def cone(name,r1,r2,h,loc,m=GREY,scale=(1,1,1),rot=(0,0,0)):
 bpy.ops.mesh.primitive_cone_add(vertices=18,radius1=r1,radius2=r2,depth=h,location=loc,rotation=tuple(math.radians(a) for a in rot))
 o=bpy.context.active_object;o.name=name;o.scale=scale;return finish(o,m)
V=Vector
# Torso/dress: hips .92 to neck 1.47, front -Y. Waist narrow, chest, open-back implied by spine cores.
loft("torso_dress",[
 (.86,.145,.095,.005,0),(.94,.155,.100,.002,0),(1.02,.128,.082,-.002,0),
 (1.10,.105,.070,-.004,0),(1.18,.112,.074,-.006,0),(1.27,.138,.092,-.010,0),
 (1.34,.145,.095,-.008,0),(1.40,.128,.082,-.002,0),(1.45,.095,.062,.004,0),
 (1.48,.052,.045,.008,0)],seg=32)
# bust shaping subtle
ellipsoid("bust_l",(.058,.045,.065),(-.062,-.072,1.315));ellipsoid("bust_r",(.058,.045,.065),(.062,-.072,1.315))
cone("neck",.040,.033,.09,(0,.010,1.50),scale=(1,.85,1))
# shoulder caps / small armour
for s in (-1,1):
 ellipsoid(f"shoulder_{s}",(.055,.052,.060),(s*.150,0,1.405))
 cone(f"pauldron_{s}",.012,.052,.13,(s*.175,.005,1.335),DARK,scale=(.55,.9,1),rot=(0,s*10,0))
 # arms A-pose: shoulder->elbow->wrist, bare upper, glove forearm
 tube(f"upper_arm_{s}",[V((s*.155,0,1.40)),V((s*.225,-.005,1.27)),V((s*.285,-.008,1.14))],[.046,.040,.034])
 tube(f"glove_forearm_{s}",[V((s*.285,-.008,1.15)),V((s*.340,-.010,1.02)),V((s*.385,-.010,.90))],[.040,.034,.027],m=DARK)
 cone(f"glove_cuff_{s}",.052,.036,.09,(s*.300,-.009,1.105),DARK,rot=(0,s*24,0))
 # hand flattened + fingers
 ellipsoid(f"hand_{s}",(.030,.014,.065),(s*.405,-.010,.825),DARK,rot=(0,s*18,0))
 for f in range(4):
  x=s*(.392+f*.011);tube(f"finger_{s}_{f}",[V((x,-.012,.775)),V((x+s*.004,-.014,.705-(f%2)*.012))],[.0075,.0055],seg=10,m=DARK)
 tube(f"thumb_{s}",[V((s*.382,-.020,.825)),V((s*.365,-.028,.760))],[.008,.006],seg=10,m=DARK)
 # legs: thigh bare, thigh boot from .68 down
 tube(f"thigh_{s}",[V((s*.082,0,.94)),V((s*.088,-.002,.80)),V((s*.090,-.002,.68))],[.072,.064,.054])
 tube(f"boot_leg_{s}",[V((s*.090,-.002,.70)),V((s*.092,0,.52)),V((s*.094,.004,.34)),V((s*.095,.006,.16))],[.058,.050,.042,.036],m=DARK)
 cone(f"boot_top_{s}",.030,.064,.16,(s*.090,-.004,.665),DARK,scale=(1,.92,1))
 ellipsoid(f"knee_{s}",(.045,.040,.055),(s*.092,-.030,.50),DARK)
 # foot + heel
 box(f"boot_foot_{s}",(.075,.210,.055),(s*.095,-.045,.055),DARK,rot=(4,0,0))
 cone(f"boot_toe_{s}",.006,.038,.10,(s*.095,-.165,.045),DARK,scale=(1,1,.65),rot=(-90,0,0))
 cone(f"heel_{s}",.012,.022,.11,(s*.095,.045,.055),DARK)
# skirt side/back panels only (no centre front), curved sheets
def panel(name,a0,a1,top_z,bot_z,r_top,r_bot):
 cols=14;rows=6;vs=[];fs=[]
 for r in range(rows+1):
  t=r/rows;z=top_z+(bot_z-top_z)*t;rad=r_top+(r_bot-r_top)*t
  for c in range(cols+1):
   a=math.radians(a0+(a1-a0)*c/cols)
   jag=math.sin(c*2.7)*.035*t
   vs.append((rad*1.18*math.sin(a),-rad*.92*math.cos(a)+.01,z+jag))
 for r in range(rows):
  for c in range(cols):
   b=r*(cols+1)+c;n=(r+1)*(cols+1)+c;fs.append((b,b+1,n+1,n))
 o=mesh(name,vs,fs,DARK);sol=o.modifiers.new("s","SOLIDIFY");sol.thickness=.006
 bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=sol.name);return o
# angle 0=front; panels cover sides/back, front gap -55..55
panel("skirt_left",55,175,.98,.30,.155,.205)
panel("skirt_right",185,305,.98,.30,.155,.205)
panel("skirt_back",140,220,1.00,.22,.160,.215)
# spine cores: exactly 3, upper back only, grey geometry (colour later)
for i,z in enumerate([1.405,1.345,1.285]):
 ellipsoid(f"spine_core_{i}",(.026,.016,.026),(0,.088,z),MID)
 # bezel ring torus-ish flattened
 bpy.ops.mesh.primitive_torus_add(major_radius=.030,minor_radius=.006,major_segments=20,minor_segments=8,location=(0,.082,z),rotation=(math.radians(90),0,0))
 o=bpy.context.active_object;o.name=f"spine_bezel_{i}";finish(o,DARK)
objs=[o for o in bpy.data.objects if o.type=='MESH']
vn=sum(len(o.data.vertices) for o in objs);pn=sum(len(o.data.polygons) for o in objs)
pts=[o.matrix_world@V(c) for o in objs for c in o.bound_box]
mn=V((min(p[i] for p in pts) for i in range(3)));mx=V((max(p[i] for p in pts) for i in range(3)))
print(f"PARTS={len(objs)} VERTS={vn} POLYS={pn} SIZE={tuple(round(v,3) for v in mx-mn)} MIN={tuple(round(v,3) for v in mn)}")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"elyra_body.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"elyra_body.glb"),export_format='GLB')
# grey wire same Cycles renderer
grey=mat("Grey",.32);dark=mat("Wire",.08)
for o in list(objs):
 o.data.materials.clear();o.data.materials.append(grey)
 w=o.copy();w.data=o.data.copy();bpy.context.collection.objects.link(w)
 w.data.materials.clear();w.data.materials.append(dark)
 mod=w.modifiers.new("wire","WIREFRAME");mod.thickness=.0011;mod.use_replace=True;mod.use_even_offset=True
center=(mn+mx)/2
world=bpy.data.worlds.new("W");bpy.context.scene.world=world;world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(.18,.18,.20,1);world.node_tree.nodes["Background"].inputs[1].default_value=1
for name,loc,e,sz in [("Key",(.8,-1,1.2),30,.8),("Fill",(-1,-.6,.4),15,1),("Rim",(0,1,1),22,.8)]:
 ld=bpy.data.lights.new(name,'AREA');ld.energy=e;ld.shape='DISK';ld.size=sz
 lo=bpy.data.objects.new(name,ld);bpy.context.collection.objects.link(lo);lo.location=center+V(loc)
 lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new("Cam");cd.type='ORTHO';cd.ortho_scale=1.72;cd.clip_end=10
cam=bpy.data.objects.new("Cam",cd);bpy.context.collection.objects.link(cam);bpy.context.scene.camera=cam
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.device='CPU';sc.cycles.use_denoising=True
sc.render.resolution_x=448;sc.render.resolution_y=560;sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
for name,d in {"front":V((0,-1,.03)),"back":V((0,1,.03)),"left":V((-1,0,.03)),"right":V((1,0,.03))}.items():
 cam.location=center+d.normalized()*3;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
 sc.render.filepath=os.path.join(OUT,f"body_{name}.png");bpy.ops.render.render(write_still=True);print("rendered",name)
print(f"SECONDS={time.time()-t0:.1f}")
