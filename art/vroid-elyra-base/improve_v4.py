import bpy, os, math
import numpy as np
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_vroid_base.blend'))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]

# ---------- texture repaint: kill floral, blue lashes, red brows ----------
def recolor(img,fn):
    w,h=img.size; px=np.empty(w*h*4,dtype=np.float32); img.pixels.foreach_get(px)
    a=px.reshape(-1,4); fn(a); img.pixels.foreach_set(px); img.update()
def lum(a): return a[:,:3]@np.array([.299,.587,.114],dtype=np.float32)
for img in bpy.data.images:
    n=img.name
    if 'Onepiece' in n:  # void-black armour dress, luminance shading only, no floral
        def f(a):
            l=lum(a); v=.012+.20*np.clip(l,0,1)**1.4
            a[:,0]=v*.85; a[:,1]=v*.8; a[:,2]=v*1.35+.008
        recolor(img,f)
    elif 'Eyelash' in n or 'Eyeline' in n:
        def f(a):
            l=lum(a); sat=a[:,:3].max(1)-a[:,:3].min(1); m=sat>.05
            a[m,0]=.03+.1*l[m]; a[m,1]=.025+.08*l[m]; a[m,2]=.04+.1*l[m]
        recolor(img,f)
    elif 'FaceBrow' in n:
        def f(a):
            l=lum(a); v=.18+.35*l; a[:,0]=v; a[:,1]=v*.92; a[:,2]=v*.88
        recolor(img,f)
    elif 'Hair' in n:  # whiter bob, lavender-grey shadow
        def f(a):
            l=lum(a); v=.55+.45*np.clip(l*1.5,0,1)
            a[:,0]=v*.97; a[:,1]=v*.96; a[:,2]=np.minimum(1,v*1.02)
        recolor(img,f)
    elif 'Shoes' in n:
        def f(a):
            l=lum(a); v=.015+.22*l; a[:,0]=v; a[:,1]=v*.95; a[:,2]=v*1.25
        recolor(img,f)

# clean blue-tinted face materials (MToon tint survives texture repaint)
for obj in bpy.data.objects:
    if obj.type!='MESH': continue
    for slot in obj.material_slots:
        if slot.material and any(k in slot.material.name for k in ['Eyelash','Eyeline','FaceBrow']):
            old=slot.material; img=None
            if old.node_tree:
                for n in old.node_tree.nodes:
                    if n.type=='TEX_IMAGE' and n.image: img=n.image; break
            m=bpy.data.materials.new('ElyraFaceDark_'+old.name); m.use_nodes=True
            bs=m.node_tree.nodes['Principled BSDF']
            bs.inputs['Base Color'].default_value=(.02,.015,.03,1); bs.inputs['Roughness'].default_value=.6
            if img:
                tex=m.node_tree.nodes.new('ShaderNodeTexImage'); tex.image=img
                m.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha'])
                try: m.surface_render_method='DITHERED'
                except Exception: pass
            slot.material=m
# skirt fold geometry: radial ripple on dress verts below waist
body=bpy.data.objects['Body']
dress=set()
for p in body.data.polygons:
    if p.material_index==1: dress.update(p.vertices)
for i in dress:
    v=body.data.vertices[i].co
    if v.z<1.02:
        v.x*=.84; v.y=.02+(v.y-.02)*.90
    if abs(v.x)>.25 and v.z>1.1:
        v.y*=.85; v.z=1.297+(v.z-1.297)*.85
    if v.z<1.02 and abs(v.x)>.02:
        ang=math.atan2(v.y-.02,v.x); r=math.hypot(v.x,v.y-.02)
        amp=.014*(1.02-v.z)*math.sin(ang*9)
        if r>1e-4:
            v.x+=v.x/r*amp; v.y+=(v.y-.02)/r*amp
body.data.update()

# ---------- remove v1 additions ----------
for o in list(bpy.data.objects):
    if o.name.startswith('Elyra_'): bpy.data.objects.remove(o,do_unlink=True)

def mat(name,color,rough=.55,metal=0,emit=None,estr=0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    bs=m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value=(*color,1); bs.inputs['Roughness'].default_value=rough
    bs.inputs['Metallic'].default_value=metal
    if emit:
        bs.inputs['Emission Color'].default_value=(*emit,1); bs.inputs['Emission Strength'].default_value=estr
    return m
M_BLACK=mat('Elyra_CloakBlack',(.008,.008,.02),.82)
M_PURPLE=mat('Elyra_PurpleLiningScarf',(.10,.02,.30),.72)
M_PURPLE_D=mat('Elyra_PurpleDeep',(.05,.008,.16),.78)
M_GOLD=mat('Elyra_Gold',(.78,.52,.14),.28,.9,(.4,.24,.04),.4)
M_WHITE=mat('Elyra_WhiteCrystal',(.80,.87,.97),.16,.05,(.65,.75,.95),.5)
M_RED=mat('Elyra_RedGem',(.42,.008,.02),.18,.1,(.7,.015,.025),.9)
M_ARMOR=mat('Elyra_BlackArmor',(.018,.018,.04),.34,.65)
M_BONE=mat('Elyra_BoneCeramic',(.66,.64,.58),.42,.05)

def weight(obj,bone):
    vg=obj.vertex_groups.new(name=bone); vg.add(list(range(len(obj.data.vertices))),1.0,'REPLACE')
    mod=obj.modifiers.new('Armature','ARMATURE'); mod.object=arm; obj.parent=arm; return obj
def grad_weight(obj,z_top,z_bot,bone_top='J_Bip_C_UpperChest',bone_bot='J_Bip_C_Hips'):
    v1=obj.vertex_groups.new(name=bone_top); v2=obj.vertex_groups.new(name=bone_bot)
    for i,v in enumerate(obj.data.vertices):
        t=max(0,min(1,(z_top-v.co.z)/max(.01,z_top-z_bot)))
        v1.add([i],1-t,'REPLACE'); v2.add([i],t,'REPLACE')
    mod=obj.modifiers.new('Armature','ARMATURE'); mod.object=arm; obj.parent=arm; return obj
def mesh_obj(name,verts,faces,material,smooth=True,solidify=0):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    if material: me.materials.append(material)
    for p in me.polygons: p.use_smooth=smooth
    if solidify:
        s=o.modifiers.new('Solidify','SOLIDIFY'); s.thickness=solidify
    return o
def grid_panel(name,cols,rows,fn,material,solidify=.012):
    verts=[fn(c/(cols-1),r/(rows-1)) for r in range(rows) for c in range(cols)]
    faces=[(r*cols+c,r*cols+c+1,(r+1)*cols+c+1,(r+1)*cols+c) for r in range(rows-1) for c in range(cols-1)]
    return mesh_obj(name,verts,faces,material,True,solidify)
def tube(name,pts,radius,material,seg=8):
    # tube along polyline, parallel-transport-ish frames
    verts=[]; faces=[]; up=Vector((0,0,1))
    for i,p in enumerate(pts):
        p=Vector(p)
        d=(Vector(pts[min(i+1,len(pts)-1)])-Vector(pts[max(i-1,0)])).normalized()
        u=up.cross(d)
        if u.length<.1: u=Vector((1,0,0))
        u.normalize(); w=d.cross(u).normalized()
        for j in range(seg):
            a=j/seg*2*math.pi; verts.append(tuple(p+radius*(math.cos(a)*u+math.sin(a)*w)))
    for i in range(len(pts)-1):
        for j in range(seg):
            a=i*seg+j; b=i*seg+(j+1)%seg; faces.append((a,b,b+seg,a+seg))
    return mesh_obj(name,verts,faces,material,True,0)
def plate(name,loc,scale,material,bone,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=1,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    for p in o.data.polygons: p.use_smooth=True
    return weight(o,bone)
def torus(name,loc,major,minor,material,bone,rot=(0,0,0),scale=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,major_segments=48,minor_segments=12,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    return weight(o,bone)

# ---------- cloak: two asymmetric folded panels + purple lining + emblem ----------
def cloak_panel(side,length,material,yoff,name,wscale=1.0):
    def fn(s,t):
        # s across panel from centre seam to outer edge
        x=side*(0.015+s*(0.16+0.30*t)*wscale)
        z=1.42-length*t
        if t>0.97: z+=0.16*abs(math.sin(s*11+side))*(t-0.97)/0.03  # tattered spikes
        fold=0.045*t*math.sin(s*math.pi*4+side*1.3)
        y=-0.125-0.24*t+0.16*s*s+fold+yoff
        return (x,y,z)
    o=grid_panel(name,26,30,fn,material,.014)
    return grad_weight(o,1.42,0.55)
cloak_panel(-1,1.24,M_BLACK,0,'Elyra_Cloak_L')
cloak_panel(1,1.10,M_BLACK,0,'Elyra_Cloak_R')
cloak_panel(-1,1.18,M_PURPLE_D,.02,'Elyra_CloakLining_L',.86)
cloak_panel(1,1.04,M_PURPLE_D,.02,'Elyra_CloakLining_R',.86)
# gold eclipse emblem on back
torus('Elyra_BackEmblem',(0,-0.245,1.16),.075,.008,M_GOLD,'J_Bip_C_UpperChest',rot=(math.radians(90),0,0))
plate('Elyra_BackEmblemCore',(0,-0.248,1.16),(.028,.012,.028),M_GOLD,'J_Bip_C_UpperChest')

# ---------- scarf: 3 wraps + long folded tails ----------
for i,(rad,minor,z,tilt) in enumerate([(.110,.029,1.350,4),(.122,.032,1.315,-5),(.106,.026,1.372,9)]):
    torus(f'Elyra_ScarfWrap_{i}',(0,.008,z),rad,minor,M_PURPLE if i<2 else M_PURPLE_D,
          'J_Bip_C_UpperChest',rot=(math.radians(tilt),0,math.radians(tilt*.6)),scale=(1,.84,.8))
def scarf_tail(side,length,name,ybase=.145,xbase=.045):
    def fn(s,t):
        x=side*(xbase+s*.055)+0.02*math.sin(t*5+side)*t
        z=1.33-length*t
        if t>0.96: z+=0.09*abs(math.sin(s*7))*(t-0.96)/0.04
        y=ybase+0.05*t+0.035*math.sin(s*math.pi*3+t*5)
        return (x,y,z)
    o=grid_panel(name,12,28,fn,M_PURPLE,.012)
    return grad_weight(o,1.36,0.8)
scarf_tail(-1,.62,'Elyra_ScarfTail_L')
scarf_tail(1,.50,'Elyra_ScarfTail_R',xbase=.055)
# long purple back ribbon (concept) down left cloak
def back_ribbon(s,t):
    x=-0.05-s*0.05+0.03*math.sin(t*4)
    z=1.38-1.05*t
    if t>0.96: z+=0.12*abs(math.sin(s*6))*(t-0.96)/0.04
    y=-0.20-0.17*t+0.02*math.sin(s*math.pi*2+t*3)
    return (x,y,z)
o=grid_panel('Elyra_ScarfBackRibbon',10,26,back_ribbon,M_PURPLE_D,.012); grad_weight(o,1.38,0.5)

# ---------- pauldrons: layered plates + gold studs (rest T-pose coords) ----------
for side in (-1,1):
    bone='J_Bip_L_Shoulder' if side<0 else 'J_Bip_R_Shoulder'
    for i,(dx,dz,sx,sz) in enumerate([(0,0,.082,.040),(.035,-.040,.072,.033),(.06,-.075,.060,.027)]):
        plate(f'Elyra_Pauldron_{side}_{i}',(side*(.155+dx),-.005,1.345+dz),(sx,.075-i*.008,sz),M_ARMOR,bone)
    for j in range(5):
        a=-.9+j*.45
        plate(f'Elyra_PauldronStud_{side}_{j}',(side*(.155+.08*math.cos(a)),-.005+.07*math.sin(a),1.315+.045*math.cos(a)),
              (.009,.009,.009),M_GOLD,bone)

# ---------- armour dress: bone front panel, gold trim, belt, tassets ----------
FRONT=[(1.30,.128),(1.20,.140),(1.10,.144),(1.00,.150),(0.90,.164),(0.80,.180),(0.72,.198)]
def front_y(z):
    for (z1,y1),(z2,y2) in zip(FRONT,FRONT[1:]):
        if z2<=z<=z1: return y1+(y2-y1)*(z1-z)/(z1-z2)
    return FRONT[-1][1]
def bone_panel(s,t):
    z=1.29-0.57*t; half=.042+.038*t*(1-.3*t)
    x=(s*2-1)*half
    y=front_y(z)+.014-.5*x*x
    return (x,y,z)
o=grid_panel('Elyra_BonePanel',14,24,bone_panel,M_BONE,.010); grad_weight(o,1.29,.85)
for side in (-1,1):
    pts=[]
    for i in range(17):
        t=i/16; z=1.29-.57*t; half=.042+.038*t*(1-.3*t)
        pts.append((side*half,front_y(z)+.016-.5*half*half,z))
    o=tube(f'Elyra_PanelTrim_{side}',pts,.006,M_GOLD,8); grad_weight(o,1.29,.85)
for bz in (1.20,1.05,0.88):
    bt=(1.29-bz)/.57; bh=.042+.038*bt*(1-.3*bt)
    pts=[(x,front_y(bz)+.020-.5*x*x,bz) for x in (-bh,-bh/2,0,bh/2,bh)]
    o=tube(f'Elyra_PanelBand_{bz}',pts,.005,M_GOLD,8); grad_weight(o,1.29,.85)
plate('Elyra_PanelDiamond',(0,front_y(1.12)+.022,1.12),(.018,.008,.030),M_ARMOR,'J_Bip_C_Chest')
torus('Elyra_Belt',(0,.022,1.015),.148,.014,M_ARMOR,'J_Bip_C_Hips',scale=(1,.80,1))
torus('Elyra_BeltTrim',(0,.022,1.038),.148,.005,M_GOLD,'J_Bip_C_Hips',scale=(1,.80,1))
plate('Elyra_BeltGem',(0,.155,1.015),(.011,.007,.017),M_RED,'J_Bip_C_Hips')
for side in (-1,1):
    plate(f'Elyra_Tasset_{side}',(side*.158,.03,.93),(.042,.065,.105),M_ARMOR,'J_Bip_C_Hips',rot=(0,math.radians(side*18),0))
    plate(f'Elyra_ChestPlate_{side}',(side*.062,.118,1.235),(.058,.035,.075),M_ARMOR,'J_Bip_C_UpperChest',rot=(math.radians(-12),math.radians(side*20),0))
plate('Elyra_ChestGem',(0,.152,1.27),(.010,.006,.018),M_RED,'J_Bip_C_UpperChest')

# ---------- arm guards (rest pose: forearms along X) + gold bands ----------
for side in (-1,1):
    bone='J_Bip_L_LowerArm' if side<0 else 'J_Bip_R_LowerArm'
    pts=[(side*x,-.004,1.297) for x in (.345,.42,.50)]
    o=tube(f'Elyra_ArmGuard_{side}',pts,.047,M_ARMOR,14); weight(o,bone)
    for x in (.355,.49):
        torus(f'Elyra_ArmBand_{side}_{x}',(side*x,-.004,1.297),.048,.006,M_GOLD,bone,rot=(0,math.radians(90),0))

# ---------- thigh boots: shaft tube + cuff + knee plate ----------
for side in (-1,1):
    bone='J_Bip_L_LowerLeg' if side<0 else 'J_Bip_R_LowerLeg'
    rings=[(.10,.050,.046),(.25,.045,.042),(.40,.050,.047),(.55,.060,.055),(.64,.067,.061)]
    verts=[]; faces=[]; seg=18
    for z,rx,ry in rings:
        cx=side*(.052+.028*(z-.1)/.54)
        for j in range(seg):
            a=j/seg*2*math.pi
            verts.append((cx+rx*math.cos(a),ry*math.sin(a)-.002,z))
    for i in range(len(rings)-1):
        for j in range(seg):
            a=i*seg+j; b=i*seg+(j+1)%seg; faces.append((a,b,b+seg,a+seg))
    o=mesh_obj(f'Elyra_BootShaft_{side}',verts,faces,M_ARMOR,True,0); weight(o,bone)
    torus(f'Elyra_BootCuff_{side}',(side*.080,-.002,.645),.072,.009,M_GOLD,bone,scale=(1,.9,1))
    plate(f'Elyra_KneePlate_{side}',(side*.068,.048,.52),(.038,.018,.05),M_ARMOR,bone)
    o=tube(f'Elyra_BootSeam_{side}',[(side*(.052+.028*(z-.1)/.54),ry+.004,z) for z,rx,ry in rings],.0025,M_GOLD,6); weight(o,bone)

# ---------- segmented gold halo + ear units ----------
def halo_arc(a0,a1,name):
    pts=[]
    for i in range(25):
        a=a0+(a1-a0)*i/24
        pts.append((.155*math.cos(a),-.01+.155*math.sin(a)*.92,1.715+.035*math.sin(a)))
    o=tube(name,pts,.006,M_GOLD,10); weight(o,'J_Bip_C_Head')
halo_arc(math.radians(15),math.radians(150),'Elyra_HaloArc_Front')
halo_arc(math.radians(175),math.radians(285),'Elyra_HaloArc_Back')
halo_arc(math.radians(305),math.radians(355),'Elyra_HaloArc_Side')
for side in (-1,1):
    plate(f'Elyra_EarUnit_{side}',(side*.108,-.005,1.462),(.010,.018,.026),M_GOLD,'J_Bip_C_Head')
    plate(f'Elyra_EarGem_{side}',(side*.117,-.005,1.462),(.005,.008,.011),M_RED,'J_Bip_C_Head')

# ---------- 12 faceted white crystal shards (elongated octahedra) ----------
def shard(i,loc,scale,rot):
    verts=[(0,0,1),(0,0,-1),(.42,0,.12),(0,.30,.12),(-.42,0,.12),(0,-.30,.12)]
    faces=[(0,2,3),(0,3,4),(0,4,5),(0,5,2),(1,3,2),(1,4,3),(1,5,4),(1,2,5)]
    o=mesh_obj(f'Elyra_Shard_{i+1:02d}',verts,faces,M_WHITE,False,0)
    o.location=loc; o.scale=(scale,scale,scale); o.rotation_euler=rot; o.parent=arm
for i in range(12):
    ang=math.radians(-125+i*22.7); rad=.50+.05*math.sin(i*2.3)
    x=math.sin(ang)*rad; y=-math.cos(ang)*.36-.06
    z=1.00+.52*math.cos((i-5.5)/5.5*math.pi/2)
    shard(i,(x,y,z),.095+.028*math.sin(i*1.7)**2,
          (math.radians(24*math.sin(i*1.3)),math.radians(30*math.cos(i)),ang*.6))


# ---------- recreate actions (v1 save purged walk/dash) ----------
def set_pose(arm_down=1.15,leg_swing=0,lean=0):
    for pb in arm.pose.bones: pb.rotation_mode='XYZ'; pb.rotation_euler=(0,0,0); pb.location=(0,0,0)
    arm.pose.bones['J_Bip_L_UpperArm'].rotation_euler=(0,0,arm_down)
    arm.pose.bones['J_Bip_R_UpperArm'].rotation_euler=(0,0,-arm_down)
    arm.pose.bones['J_Bip_L_LowerArm'].rotation_euler=(0,0,.15)
    arm.pose.bones['J_Bip_R_LowerArm'].rotation_euler=(0,0,-.15)
    arm.pose.bones['J_Bip_L_UpperLeg'].rotation_euler=(leg_swing,0,0)
    arm.pose.bones['J_Bip_R_UpperLeg'].rotation_euler=(-leg_swing,0,0)
    arm.pose.bones['J_Bip_C_Spine'].rotation_euler=(lean,0,0)
def make_action(name,frames):
    old=bpy.data.actions.get(name)
    if old: bpy.data.actions.remove(old)
    act=bpy.data.actions.new(name); act.use_fake_user=True
    arm.animation_data_create(); arm.animation_data.action=act
    for fr,args in frames:
        set_pose(*args)
        for pb in arm.pose.bones: pb.keyframe_insert('rotation_euler',frame=fr)
        arm.pose.bones['J_Bip_C_Hips'].keyframe_insert('location',frame=fr)
    return act
make_action('idle',[(1,(1.15,0,0)),(30,(1.10,0,.02)),(60,(1.15,0,0))])
make_action('walk',[(1,(1.05,.45,0)),(15,(1.20,-.45,0)),(30,(1.05,.45,0))])
make_action('dash',[(1,(.55,-.7,.35)),(12,(1.45,.8,.5)),(24,(1.15,0,.1))])

# ---------- scale to ~1.79m, pose idle, export ----------
arm.scale=(1.085,1.085,1.085)
bpy.context.view_layer.objects.active=arm
arm.animation_data.action=bpy.data.actions['idle']; set_pose(1.15,0,0)
bpy.context.scene.frame_set(1)
for img in bpy.data.images:
    try: img.pack()
    except Exception: pass
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_v4.blend'))
arm.animation_data_create()
for aname in ('idle','walk','dash'):
    if aname in bpy.data.actions:
        tr=arm.animation_data.nla_tracks.new(); tr.name=aname
        tr.strips.new(aname,1,bpy.data.actions[aname])
try:
    bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'elyra_v4.glb'),export_format='GLB',
        export_animations=True,export_animation_mode='NLA_TRACKS',export_skins=True,export_yup=True,export_apply=True)
except TypeError:
    bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'elyra_v4.glb'),export_format='GLB',
        export_animations=True,export_skins=True,export_yup=True,export_apply=True)

# ---------- renders ----------
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'
sc.render.resolution_x=640; sc.render.resolution_y=820
world=bpy.data.worlds.new('W2'); sc.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.72,.76,.84,1)
world.node_tree.nodes['Background'].inputs[1].default_value=1.1
ld=bpy.data.lights.new('sun2','SUN'); ld.energy=3.2
lo=bpy.data.objects.new('sun2',ld); sc.collection.objects.link(lo)
lo.rotation_euler=(math.radians(48),0,math.radians(-35))
for view,loc,scale,tgt in [('front',(0,4.6,.95),2.2,(0,0,.95)),('iso',(3.1,3.1,2.3),2.3,(0,0,.95)),
                           ('back',(0,-4.6,.95),2.2,(0,0,.95)),('face',(.35,1.2,1.62),.62,(0,0,1.58)),
                           ('side',(4.6,0,.95),2.2,(0,0,.95))]:
    cd=bpy.data.cameras.new(view); cd.type='ORTHO'; cd.ortho_scale=scale
    co=bpy.data.objects.new(view,cd); sc.collection.objects.link(co); co.location=loc
    co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=co
    sc.render.filepath=os.path.join(BASE,f'elyra_v4_preview_{view}.png')
    bpy.ops.render.render(write_still=True)
print('ELYRA_V4_DONE objects',len(bpy.data.objects))
