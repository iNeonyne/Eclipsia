import bpy, math, os, sys
from mathutils import Vector
OUT=os.path.expanduser("~/workspace/Eclipsia/art/elyra-3d-replica")
os.makedirs(f"{OUT}/renders",exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in c)+(1,)
def mat(name,hexs,rough=0.65,emit_strength=0.22,alpha=1.0,metallic=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    bs=m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value=srgb(hexs)
    bs.inputs["Roughness"].default_value=rough
    bs.inputs["Metallic"].default_value=metallic
    bs.inputs["Alpha"].default_value=alpha
    bs.inputs["Emission Color"].default_value=srgb(hexs)
    bs.inputs["Emission Strength"].default_value=emit_strength
    if alpha<1: m.surface_render_method='BLENDED'
    return m
SKIN=mat("Skin","#F4D8C0",0.55,0.30); SKIN_SH=mat("SkinShadow","#E3BFA4",0.6,0.25)
HAIR=mat("HairSilver","#D3CFD4",0.5,0.38); HAIR_SH=mat("HairShadow","#C0BAC2",0.55,0.30)
HAIR_HI=mat("HairHighlight","#E8E5E9",0.45,0.32)
PURPLE=mat("ScarfPurple","#5B386E",0.8,0.20); PURPLE_D=mat("ScarfPurpleDark","#422757",0.85,0.18)
GOLD=mat("HaloGold","#C9A86A",0.3,0.65,metallic=0.3)
RED=mat("EyeRed","#8C2B26",0.25,0.35); DARK=mat("LashDark","#2A2126",0.5,0.12)
WHITE=mat("EyeWhite","#FFFFFF",0.3,0.35); PUPIL=mat("Pupil","#2E0600",0.25,0.2)
BROW=mat("Brow","#8A7A72",0.6,0.2); MOUTH=mat("Mouth","#B06A62",0.6,0.25)
BLUSH=mat("Blush","#F0B8A8",0.8,0.3,alpha=0.35)

def finish(o,material=None,smooth=True):
    if material: o.data.materials.append(material)
    if smooth and hasattr(o.data,'polygons'):
        for p in o.data.polygons: p.use_smooth=True
    return o
def ellipsoid(name,loc,scale,material,rot=(0,0,0),seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(14,seg//2),location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler=rot
    return finish(o,material)
def cone_tip(name,loc,radius,depth,material,rot=(0,0,0),flat_y=0.5):
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=radius,radius2=0.001,depth=depth,location=loc)
    o=bpy.context.object; o.name=name; o.scale=(1,flat_y,1)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler=rot
    return finish(o,material)
def clump(name,center,length,width,depth,material,rotz=0.0,rotx=0.0):
    """Vertical hair clump: ellipsoid body + pointed tip, rotz tilts in front plane."""
    e=ellipsoid(name,center,(width,depth,length/2),material,rot=(rotx,0,rotz))
    # tip direction: down rotated by rotz around Z (and rotx around X)
    d=Vector((math.sin(rotz),0,-math.cos(rotz)))
    if rotx:
        d=Vector((math.sin(rotz),math.sin(rotx)*math.cos(rotz),-math.cos(rotx)*math.cos(rotz)))
    tip_loc=Vector(center)+d*(length/2+0.035)
    cone_tip(name+"_tip",tuple(tip_loc),width*0.75,0.075,material,
             rot=(math.pi+rotx,0,rotz),flat_y=max(0.25,depth/max(width,1e-4)))
    return e
def tube(name,points,radius,material):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'
    cu.bevel_depth=radius; cu.bevel_resolution=4; cu.resolution_u=12
    sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(points)-1)
    for bp,p in zip(sp.bezier_points,points):
        bp.co=p; bp.handle_left_type='AUTO'; bp.handle_right_type='AUTO'
    o=bpy.data.objects.new(name,cu); bpy.context.collection.objects.link(o)
    cu.materials.append(material); return o
def disc(name,loc,radius,material,scale_z=1.0):
    bpy.ops.mesh.primitive_circle_add(vertices=40,radius=radius,fill_type='NGON',
        location=loc,rotation=(math.radians(90),0,0))
    o=bpy.context.object; o.name=name; o.scale=(1,1,scale_z)
    return finish(o,material,smooth=False)

# ---------- HEAD: parametric anime profile ----------
profile=[(0.0,0.010,0.018,-0.030),(0.035,0.058,0.060,-0.034),(0.080,0.105,0.092,-0.030),
(0.135,0.140,0.114,-0.020),(0.200,0.155,0.129,-0.010),(0.270,0.157,0.133,0.0),
(0.350,0.144,0.132,0.010),(0.420,0.116,0.114,0.020),(0.475,0.064,0.072,0.028),(0.500,0.002,0.002,0.032)]
SEG=48; verts=[]; faces=[]
for z,rx,ry,cy in profile:
    for i in range(SEG):
        a=2*math.pi*i/SEG  # a=0 front (-Y)
        x=rx*math.sin(a)
        c=math.cos(a)
        y=cy-ry*(math.copysign(abs(c)**0.8,c))
        verts.append((x,y,z))
for r in range(len(profile)-1):
    for i in range(SEG):
        a=r*SEG+i; b=r*SEG+(i+1)%SEG; c2=(r+1)*SEG+(i+1)%SEG; d=(r+1)*SEG+i
        faces.append((a,b,c2,d))
mesh=bpy.data.meshes.new("HeadMesh"); mesh.from_pydata(verts,[],faces); mesh.update()
head=bpy.data.objects.new("Head",mesh); bpy.context.collection.objects.link(head)
finish(head,SKIN)
sub=head.modifiers.new("Subdiv",'SUBSURF'); sub.levels=1; sub.render_levels=1
bpy.context.view_layer.objects.active=head; bpy.ops.object.modifier_apply(modifier=sub.name)

for s in (-1,1):
    ellipsoid(f"Ear_{s}",(s*0.148,0.0,0.195),(0.020,0.034,0.050),SKIN,seg=24)
bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=0.064,depth=0.20,location=(0,0.01,-0.07))
neck=bpy.context.object; neck.name="Neck"; finish(neck,SKIN_SH)

# ---------- HAIR ----------
# base volume pushed back so face stays clear; sides/back form bob silhouette
ellipsoid("HairBase",(0,0.09,0.285),(0.270,0.200,0.220),HAIR,rot=(math.radians(18),0,0),seg=56)
# bob clumps around sides/back perimeter (angle: 0=+X side, 90=back +Y, 180=-X)
for i in range(15):
    ang=math.radians(-20+i*17.0)  # -38..218, skipping front centre
    x=0.24*math.cos(ang); y=0.12+0.175*math.sin(ang)
    back=max(0.0,math.sin(ang))
    length=0.30+0.06*back+0.025*math.sin(i*2.1)**2
    cz=0.35-length/2+0.08
    clump(f"BobClump_{i}",(x,y,cz),length,0.070,0.052,
          HAIR,rotz=math.radians(-8*math.cos(ang)))
# front side-locks framing face, tips to collarbone
for s in (-1,1):
    clump(f"SideLock_{s}",(s*0.23,0.03,0.17),0.38,0.052,0.042,HAIR,rotz=math.radians(s*6))
    clump(f"SideLockInner_{s}",(s*0.19,0.0,0.20),0.30,0.040,0.034,HAIR_SH,rotz=math.radians(s*-4))
# fringe curtains: two swept masses, centre part, inverted-V forehead
for s in (-1,1):
    ellipsoid(f"FringeCurtain_{s}",(s*0.095,-0.175,0.37),(0.135,0.040,0.12),HAIR,
              rot=(0,0,math.radians(s*26)),seg=40)
    for j,(tx,tz,tl) in enumerate([(0.045,0.30,0.11),(0.115,0.285,0.13),(0.18,0.275,0.14)]):
        cone_tip(f"FringeTip_{s}_{j}",(s*tx,-0.18,tz),0.042,tl,HAIR,
                 rot=(math.pi,0,math.radians(s*18)),flat_y=0.55)
clump("FringeCentre",(0,-0.18,0.40),0.11,0.040,0.028,HAIR,rotz=0)

# ---------- FACE ----------
for s in (-1,1):
    ex=s*0.070
    disc(f"Sclera_{s}",(ex,-0.142,0.195),0.025,WHITE,scale_z=1.15)
    disc(f"Iris_{s}",(ex,-0.146,0.193),0.0195,RED,scale_z=1.22)
    disc(f"Pupil_{s}",(ex,-0.149,0.193),0.008,PUPIL,scale_z=1.3)
    disc(f"EyeHighlight_{s}",(ex-0.007,-0.151,0.206),0.0055,WHITE)
    disc(f"EyeHighlight2_{s}",(ex+0.009,-0.150,0.180),0.003,WHITE)
    tube(f"Lash_{s}",[(ex-s*0.034,-0.143,0.202),(ex-s*0.014,-0.150,0.220),
                      (ex+s*0.014,-0.150,0.220),(ex+s*0.036,-0.141,0.198)],0.006,DARK)
    tube(f"LowerLash_{s}",[(ex-s*0.022,-0.143,0.166),(ex,-0.147,0.160),(ex+s*0.022,-0.143,0.166)],0.0024,BROW)
    tube(f"Brow_{s}",[(ex-s*0.034,-0.143,0.264),(ex,-0.149,0.274),(ex+s*0.036,-0.141,0.266)],0.0036,BROW)
    disc(f"Blush_{s}",(s*0.098,-0.130,0.118),0.026,BLUSH,scale_z=0.55)
tube("Nose",[(0,-0.148,0.128),(0.003,-0.152,0.113),(0,-0.146,0.104)],0.0025,SKIN_SH)
tube("Mouth",[(-0.014,-0.124,0.046),(0,-0.128,0.042),(0.014,-0.124,0.046)],0.003,MOUTH)

# ---------- HALO ----------
bpy.ops.mesh.primitive_torus_add(major_radius=0.24,minor_radius=0.008,
    major_segments=72,minor_segments=12,location=(0,0.015,0.605),
    rotation=(math.radians(16),0,0))
halo=bpy.context.object; halo.name="Halo"; finish(halo,GOLD)

# ---------- SCARF upper cowl ----------
bpy.ops.mesh.primitive_torus_add(major_radius=0.16,minor_radius=0.068,
    major_segments=56,minor_segments=20,location=(0,-0.03,-0.05),
    rotation=(math.radians(5),0,0))
scarf=bpy.context.object; scarf.name="ScarfCowl"; scarf.scale=(1.22,0.94,0.80)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); finish(scarf,PURPLE)
bpy.ops.mesh.primitive_torus_add(major_radius=0.175,minor_radius=0.058,
    major_segments=56,minor_segments=20,location=(0,-0.02,-0.13),
    rotation=(math.radians(-3),0,0))
scarf2=bpy.context.object; scarf2.name="ScarfCowlLower"; scarf2.scale=(1.26,0.96,0.74)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); finish(scarf2,PURPLE_D)
ellipsoid("ScarfFrontDrape",(0,-0.185,-0.09),(0.19,0.06,0.085),PURPLE,seg=40)

for _o in bpy.data.objects:
    if _o.name.startswith(("Head","Ear","Neck","Sclera","Iris","Pupil","Eye","Lash","LowerLash","Brow","Blush","Nose","Mouth")):
        _o.location.y-=0.02
# ---------- RENDER ----------
scene=bpy.context.scene
scene.render.engine='CYCLES'; scene.cycles.samples=28
scene.cycles.use_denoising=True; scene.cycles.device='CPU'
scene.render.resolution_x=720; scene.render.resolution_y=720
scene.render.resolution_percentage=100
scene.view_settings.view_transform='Standard'; scene.view_settings.look='None'
world=bpy.data.worlds.new("World"); scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=srgb("#2C3033")
world.node_tree.nodes["Background"].inputs[1].default_value=0.5
def light(name,loc,energy,size=2.5):
    ld=bpy.data.lights.new(name,'AREA'); ld.energy=energy; ld.shape='DISK'; ld.size=size
    o=bpy.data.objects.new(name,ld); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=((Vector((0,0,0.2))-Vector(loc)).to_track_quat('-Z','Y')).to_euler()
light("Key",(-1.6,-2.2,1.6),55); light("Fill",(1.8,-1.6,0.6),22)
light("Rim",(0.6,2.2,1.8),45,2.0); light("Top",(0,-0.4,3.0),26,2.0)
cam_data=bpy.data.cameras.new("Cam"); cam_data.type='ORTHO'; cam_data.ortho_scale=1.0
cam=bpy.data.objects.new("Cam",cam_data); bpy.context.collection.objects.link(cam); scene.camera=cam
VIEWS={"front":((0,-3,0.20),(math.radians(90),0,0)),
"right":((-3,0,0.20),(math.radians(90),0,math.radians(-90))),
"left":((3,0,0.20),(math.radians(90),0,math.radians(90))),
"back":((0,3,0.20),(math.radians(90),0,math.radians(180))),
"threequarter":((-2.1,-2.1,0.35),(math.radians(82),0,math.radians(-45)))}
only=sys.argv[sys.argv.index("--")+1] if "--" in sys.argv else "all"
for name,(loc,rot) in VIEWS.items():
    if only!="all" and name!=only: continue
    cam.location=loc; cam.rotation_euler=rot
    scene.render.filepath=f"{OUT}/renders/head_{name}.png"
    bpy.ops.render.render(write_still=True); print("RENDERED",name)
bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/elyra_head.blend")
print("SAVED objects:",len(bpy.data.objects))
