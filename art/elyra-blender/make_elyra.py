import bpy, math, os
from mathutils import Vector
OUT=os.path.expanduser('~/workspace/your_files/elyra-blender')
TEX=os.path.expanduser('~/workspace/your_files/elyra-3d-model-v2/textures')
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
# materials with image textures + principled
def mat(name,color,rough=.5,metal=0,tex=None,emit=None,alpha=1):
 m=bpy.data.materials.new(name);m.use_nodes=True;bs=m.node_tree.nodes['Principled BSDF']
 bs.inputs['Base Color'].default_value=(*color,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 if alpha<1:
  bs.inputs['Alpha'].default_value=alpha
  try:m.surface_render_method='DITHERED'
  except:pass
 if emit:
  bs.inputs['Emission Color'].default_value=(*emit,1);bs.inputs['Emission Strength'].default_value=1.2
 if tex and os.path.exists(os.path.join(TEX,tex)):
  n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(os.path.join(TEX,tex))
  tc=m.node_tree.nodes.new('ShaderNodeTexCoord');mp=m.node_tree.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3,3,3)
  m.node_tree.links.new(tc.outputs['Object'],mp.inputs['Vector']);m.node_tree.links.new(mp.outputs['Vector'],n.inputs['Vector']);m.node_tree.links.new(n.outputs['Color'],bs.inputs['Base Color'])
  bump=m.node_tree.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.25
  m.node_tree.links.new(n.outputs['Color'],bump.inputs['Height']);m.node_tree.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
 return m
SKIN=mat('skin',(.92,.68,.58),.6)
HAIR=mat('hair',(.58,.60,.68),.42)
HAIR2=mat('hair_shadow',(.72,.75,.82),.45,0,'hair_shadow.png')
BLACK=mat('armour',(.008,.008,.014),.32,.55)
MECH=mat('mech',(.03,.03,.04),.22,.85,'mech_dark.png')
CLOAK=mat('cloak',(.006,.006,.012),.82)
PURPLE=mat('purple',(.035,.004,.10),.85)
PURPLE2=mat('purple_dark',(.02,.002,.06),.9)
GOLD=mat('gold',(.75,.48,.15),.25,1,'gold.png')
RED=mat('eyes',(.6,0,0),.15,0,'red_eye.png',emit=(1,0,0))
CRYSTAL=mat('crystal',(.9,.95,1),.08,.1,'crystal.png',emit=(.6,.8,1),alpha=.55)
WHITE=mat('white',(.95,.95,.95),.4)
def finish(o,m=None,smooth=True):
 if m:o.data.materials.append(m)
 if smooth:
  for p in o.data.polygons:p.use_smooth=True
 return o
def ellipsoid(name,loc,scale,m,rot=(0,0,0)):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,location=loc,rotation=rot);o=bpy.context.object;o.name=name;o.scale=scale;bpy.ops.object.transform_apply(scale=True);return finish(o,m)
def box(name,loc,scale,m,rot=(0,0,0),bevel=.01):
 bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot);o=bpy.context.object;o.name=name;o.dimensions=scale;bpy.ops.object.transform_apply(scale=True)
 mod=o.modifiers.new('bev','BEVEL');mod.width=bevel;mod.segments=3;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=mod.name);return finish(o,m)
def cone(name,loc,r1,r2,depth,m,rot=(0,0,0),verts=32):
 bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r1,radius2=r2,depth=depth,location=loc,rotation=rot);o=bpy.context.object;o.name=name;return finish(o,m)
def cyl_between(name,a,b,r,m,r2=None):
 a=Vector(a);b=Vector(b);d=b-a;mid=(a+b)/2
 bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=mid);o=bpy.context.object;o.name=name
 o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((0,0,1)).rotation_difference(d.normalized());return finish(o,m)
def torus(name,loc,major,minor,m,rot=(0,0,0),scale=(1,1,1)):
 bpy.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=16,major_radius=major,minor_radius=minor,location=loc,rotation=rot);o=bpy.context.object;o.name=name;o.scale=scale;bpy.ops.object.transform_apply(scale=True);return finish(o,m)
def mesh_obj(name,verts,faces,m,solid=.008):
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(name,me);scene.collection.objects.link(o)
 if solid:
  mod=o.modifiers.new('solid','SOLIDIFY');mod.thickness=solid;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=mod.name)
 return finish(o,m)
def lathe(name,profile,m,seg=48,scale_y=.72):
 # profile z,r,xoff
 verts=[];faces=[]
 for z,r,xo in profile:
  for i in range(seg):
   a=2*math.pi*i/seg;verts.append((xo+r*math.cos(a),r*scale_y*math.sin(a),z))
 for j in range(len(profile)-1):
  for i in range(seg):
   a=j*seg+i;b=j*seg+(i+1)%seg;c=(j+1)*seg+(i+1)%seg;d=(j+1)*seg+i;faces.append((a,b,c,d))
 return mesh_obj(name,verts,faces,m,0)
def tube_curve(name,pts,r,m):
 cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
 for p,co in zip(sp.bezier_points,pts):p.co=co;p.handle_left_type='AUTO';p.handle_right_type='AUTO'
 o=bpy.data.objects.new(name,cu);scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');o=bpy.context.object;o.data.materials.append(m);return o

# BODY proportions total ~1.75, front is -Y
# legs boots
for s in (-1,1):
 x=.11*s
 # thigh skin/armour
 cyl_between(f'thigh{s}',(x,0,.92),(x*1.05,0,.62),.075,BLACK,.06)
 ellipsoid(f'knee{s}',(x*1.05,-.035,.60),(.065,.06,.075),MECH)
 torus(f'knee_ring{s}',(x*1.05,-.075,.60),.035,.008,GOLD,(math.pi/2,0,0))
 cyl_between(f'shin{s}',(x*1.05,0,.60),(x*1.1,0,.10),.058,BLACK,.04)
 # boot foot pointed + heel
 box(f'boot{s}',(x*1.1,-.04,.08),(.085,.20,.14),MECH,(0,0,0),.025)
 cone(f'toe{s}',(x*1.1,-.19,.05),.042,.006,.13,MECH,(math.pi/2,0,0))
 cyl_between(f'heel{s}',(x*1.1,.055,.11),(x*1.1,.075,0),.018,MECH,.012)
 for i,z in enumerate([.22,.34,.46]):
  torus(f'boot_trim{s}_{i}',(x*1.08,0,z),.062-i*.004,.006,GOLD,(0,0,0),(1,.75,1))
 # hip armour plates
 ellipsoid(f'hip_plate{s}',(x*1.55,0,.94),(.09,.10,.16),BLACK,(0,.25*s,0))
# torso corset lathe
lathe('corset',[(.88,.16,0),(.98,.145,0),(1.08,.115,0),(1.18,.135,0),(1.28,.165,0),(1.36,.14,0),(1.42,.07,0)],BLACK,64,.68)
# bust
for s in (-1,1):ellipsoid(f'bust{s}',(.075*s,-.075,1.31),(.085,.075,.09),BLACK)
# chest skin V
ellipsoid('chest_skin',(0,-.085,1.39),(.09,.045,.07),SKIN)
# gold corset trim curves
for s in (-1,1):
 tube_curve(f'gold_trim{s}',[(.02*s,-.13,1.38),(.10*s,-.12,1.22),(.07*s,-.11,1.05),(.13*s,-.09,.92)],.006,GOLD)
 tube_curve(f'lace{s}',[(.015*s,-.145,1.36),(-.015*s,-.145,1.30),(.015*s,-.14,1.24)],.004,GOLD)
# skirt/dress tattered panels front/side/back
def panel(name,ang,width,top_z,bot_z,m,flare=.28):
 verts=[];faces=[];rows=5;cols=5
 for j in range(rows):
  t=j/(rows-1);z=top_z+(bot_z-top_z)*t;r=.15+flare*t
  for i in range(cols):
   u=(i/(cols-1)-.5)*width*(1+t*.7);a=ang+u
   jag=0
   if j==rows-1:jag=.10*abs(math.sin(i*2.3+ang))
   verts.append((r*math.sin(a),-r*math.cos(a)*.78,z+jag))
 for j in range(rows-1):
  for i in range(cols-1):
   a=j*cols+i;faces.append((a,a+1,a+cols+1,a+cols))
 return mesh_obj(name,verts,faces,m,.006)
for i,ang in enumerate([-1.1,-.65,-.25,0,.25,.65,1.1]):panel(f'dress{i}',ang,.38,.98,.52 if abs(ang)<.3 else .58,BLACK,.20)
for i,ang in enumerate([2.4,2.8,3.14,3.5,3.9]):panel(f'cloak_panel{i}',ang,.55,1.42,.22,CLOAK,.42)
# side cloak wings
for s in (-1,1):
 verts=[(.16*s,0,1.42),(.42*s,.08,1.25),(.58*s,.16,.75),(.48*s,.18,.30),(.34*s,.12,.52),(.25*s,.08,.25),(.18*s,.05,.75)]
 faces=[(0,1,2,6),(6,2,3,4),(6,4,5)]
 mesh_obj(f'cloak_wing{s}',verts,faces,CLOAK,.008)
 # purple lining inner
 verts2=[(x*.92,y+.02,z) for x,y,z in verts];mesh_obj(f'cloak_lining{s}',verts2,faces,PURPLE2,.004)
# arms mech segmented
for s in (-1,1):
 shoulder=(.20*s,0,1.36);elbow=(.28*s,-.01,1.08);wrist=(.30*s,-.03,.82)
 ellipsoid(f'shoulder{s}',shoulder,(.065,.065,.085),BLACK)
 cyl_between(f'upperarm{s}',shoulder,elbow,.038,MECH,.042)
 ellipsoid(f'elbow{s}',elbow,(.055,.055,.06),MECH)
 cyl_between(f'forearm{s}',elbow,wrist,.034,MECH,.035)
 for i in range(4):
  t=i/3;p=tuple(elbow[k]+(wrist[k]-elbow[k])*t for k in range(3));torus(f'arm_ring{s}_{i}',p,.047,.005,GOLD,(0,math.pi/2*s,0))
 # hand fingers
 ellipsoid(f'hand{s}',(.30*s,-.04,.76),(.045,.035,.07),MECH)
 for f in range(4):
  fx=.30*s+(f-1.5)*.022;cyl_between(f'finger{s}_{f}',(fx,-.045,.72),(fx+(f-1.5)*.006,-.055,.60),.009,MECH,.006)
 cyl_between(f'thumb{s}',(.26*s,-.05,.74),(.22*s,-.07,.65),.009,MECH,.006)
# neck/head/face
cyl_between('neck',(0,0,1.40),(0,0,1.52),.045,SKIN)
ellipsoid('head',(0,0,1.63),(.115,.105,.14),SKIN)
ellipsoid('chin',(0,-.035,1.53),(.07,.07,.07),SKIN)
# nose/lips/eyes/brows
cone('nose',(0,-.115,1.615),.012,.004,.035,SKIN,(math.pi/2,0,0))
ellipsoid('lips',(0,-.102,1.565),(.022,.008,.008),mat('lips',(.55,.25,.25),.5))
for s in (-1,1):
 ellipsoid(f'eye{s}',(.045*s,-.098,1.65),(.022,.012,.016),RED)
 ellipsoid(f'eye_white{s}',(.045*s,-.092,1.65),(.027,.008,.020),WHITE)
 ellipsoid(f'pupil{s}',(.045*s,-.108,1.65),(.010,.006,.013),BLACK)
 tube_curve(f'brow{s}',[(.02*s,-.105,1.685),(.05*s,-.11,1.695),(.075*s,-.10,1.685)],.004,HAIR2)
 tube_curve(f'lash{s}',[(.02*s,-.11,1.665),(.05*s,-.115,1.675),(.075*s,-.108,1.66)],.003,BLACK)
# hair bob shell + strands
ellipsoid('hair_shell',(0,.045,1.70),(.14,.125,.165),HAIR)
# cut face illusion: skin face plate front
ellipsoid('face_plate',(0,-.065,1.62),(.088,.065,.12),SKIN)
for s in (-1,1):
 ellipsoid(f'eye2{s}',(.045*s,-.122,1.65),(.020,.008,.015),RED)
 ellipsoid(f'pupil2{s}',(.045*s,-.13,1.65),(.008,.004,.011),BLACK)
# fringe strands pointed
for i in range(13):
 x=-.12+i*.02;length=.16+.05*math.sin(i*1.7)**2
 cone(f'fringe{i}',(x,-.105,1.76-length/2),.018,.002,length,HAIR if i%3 else HAIR2,(.12,0,(i-6)*.03),16)
# side/back hair strands
for i in range(28):
 a=math.radians(-70+i*10)  # around sides/back, front -Y excluded roughly
 x=.14*math.sin(a);y=.12*math.cos(a)
 if y<-.06:continue
 length=.28+.06*math.sin(i*2.1)**2
 cone(f'hair_strand{i}',(x,y,1.72-length/2),.022,.003,length,HAIR if i%4 else HAIR2,(math.cos(a)*.18, -math.sin(a)*.18,0),16)
# ear units gold/black geometric
for s in (-1,1):
 box(f'ear_unit{s}',(.145*s,0,1.63),(.035,.09,.13),GOLD,(0,0,.15*s),.008)
 box(f'ear_core{s}',(.16*s,0,1.63),(.025,.055,.085),MECH,(0,0,.15*s),.006)
 torus(f'ear_ring{s}',(.165*s,0,1.63),.035,.007,GOLD,(0,math.pi/2,0))
 cone(f'ear_drop{s}',(.15*s,0,1.52),.012,.002,.05,GOLD,(math.pi,0,0))
# halo tilted gold
torus('halo',(0,.01,1.94),.16,.008,GOLD,(.18,0,0),(1,.75,1))
for a in [0,2.1,4.2]:
 x=.16*math.cos(a);y=.12*math.sin(a);box(f'halo_gem{a}',(x,y,1.94+math.sin(a)*.02),(.025,.01,.025),GOLD,(0,0,a),.003)
# scarf wraps + tails
for i in range(3):torus(f'scarf_wrap{i}',(0,-.01,1.47-i*.035),.16-i*.012,.035,PURPLE if i%2==0 else PURPLE2,(.15,0,.08),(1,.72,1))
for s in (-1,1):
 tube_curve(f'scarf_tail{s}',[(.07*s,-.11,1.44),(.12*s,-.13,1.15),(.15*s,-.09,.82),(.13*s,-.05,.58)],.030,PURPLE)
 cone(f'scarf_tip{s}',(.13*s,-.05,.50),.030,.004,.16,PURPLE2,(0,0,.1*s))
# crystal shards faceted
def shard(name,loc,scale,rot):
 verts=[(0,0,1),(.35,0,0),(0,.22,0),(-.35,0,0),(0,-.22,0),(0,0,-1)]
 faces=[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)]
 o=mesh_obj(name,verts,faces,CRYSTAL,0);o.location=loc;o.scale=scale;o.rotation_euler=rot
 for p in o.data.polygons:p.use_smooth=False
 return o
shard('shard1',(-.48,-.18,1.55),(.10,.06,.28),(.4,.5,.3))
shard('shard2',(.48,-.12,1.38),(.08,.05,.22),(-.3,-.6,-.4))
shard('shard3',(-.55,.05,.95),(.07,.04,.20),(.2,.8,.5))
shard('shard4',(.55,.08,.78),(.06,.04,.18),(-.5,-.4,.2))
shard('shard5',(-.38,-.22,.42),(.06,.04,.20),(.6,.3,-.2))
shard('shard6',(.40,-.20,.35),(.05,.03,.16),(-.4,-.5,.3))
shard('shard7',(0,.35,1.25),(.07,.04,.20),(.3,0,.6))
# gold embroidery dots/curves on cloak back
for i in range(7):
 tube_curve(f'embroidery{i}',[(-.15+i*.05,.30,1.25),(-.10+i*.04,.34,1.05),(-.16+i*.05,.36,.85)],.004,GOLD)
# ground disc
bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.75,depth=.02,location=(0,0,-.01));g=bpy.context.object;g.name='ground';finish(g,mat('ground',(.88,.87,.84),.9))
# lights/camera/world
world=bpy.data.worlds.new('World');scene.world=world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.92,.91,.88,1);world.node_tree.nodes['Background'].inputs[1].default_value=.35
def light(name,loc,energy,color=(1,1,1),size=3):
 d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.color=color;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,1))-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
light('key',(-2,-3,3),550,(1,.95,.9),3);light('fill',(2.5,-2,2),450,(.85,.9,1),3);light('rim',(0,3,3),700,(.8,.85,1),2)
cam_data=bpy.data.cameras.new('cam');cam=bpy.data.objects.new('cam',cam_data);scene.collection.objects.link(cam);scene.camera=cam;cam_data.lens=55
scene.render.engine='CYCLES';scene.cycles.samples=12;scene.cycles.use_denoising=True;scene.render.resolution_x=750;scene.render.resolution_y=1000;scene.render.film_transparent=False
scene.view_settings.view_transform='Standard'
def render(name,loc,target=(0,0,.95)):
 cam.location=loc;cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 scene.render.filepath=os.path.join(OUT,name);bpy.ops.render.render(write_still=True)
render('preview_front.png',(0,-3.6,1.15))
render('preview_iso.png',(-2.2,-2.9,1.6))
# save/export (exclude ground? keep in blend, export all except ground/lights/camera via selection)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'elyra_blender.blend'))
for o in bpy.data.objects:o.select_set(o.type=='MESH' and o.name!='ground')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,'elyra_blender.glb'),export_format='GLB',use_selection=True,export_apply=True)
print('ELYRA_DONE objects',len(bpy.data.objects))
