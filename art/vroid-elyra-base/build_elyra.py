import bpy, os, math
import numpy as np
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(BASE,'downloads/Darkness_Shibu.vrm'))
for o in list(bpy.data.objects):
    if o.name=='Icosphere': bpy.data.objects.remove(o,do_unlink=True)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]

def recolor(img,fn):
    w,h=img.size; px=np.empty(w*h*4,dtype=np.float32); img.pixels.foreach_get(px); a=px.reshape(-1,4); fn(a); img.pixels.foreach_set(px); img.update()
def lum(a): return a[:,:3]@np.array([.299,.587,.114],dtype=np.float32)
for img in bpy.data.images:
    n=img.name
    if 'Hair' in n:
        def f(a):
            l=lum(a); v=.62+.38*np.clip(l*1.6,0,1); a[:,0]=v*.96; a[:,1]=v*.97; a[:,2]=v
        recolor(img,f)
    elif 'EyeIris' in n:
        def f(a):
            l=lum(a); sat=a[:,:3].max(1)-a[:,:3].min(1); m=sat>.08
            a[m,0]=.35+.65*np.clip(l[m]*1.8,0,1); a[m,1]=.02+.08*l[m]; a[m,2]=.03+.08*l[m]
        recolor(img,f)
    elif 'FaceBrow' in n:
        def f(a):
            l=lum(a); a[:,0]=a[:,1]=a[:,2]=.45+.4*l
        recolor(img,f)
    elif 'Onepiece' in n:
        def f(a):
            l=lum(a); r,b=a[:,0].copy(),a[:,2].copy()
            a[:,0]=.015+.16*l; a[:,1]=.012+.10*l; a[:,2]=.035+.30*l
            floral=(r>.28)&(r>b*1.25)
            a[floral,0]=.30+.45*l[floral]; a[floral,1]=.10+.25*l[floral]; a[floral,2]=.42+.35*l[floral]
            bright=l>.72
            a[bright,0]=.55; a[bright,1]=.40; a[bright,2]=.14
        recolor(img,f)
    elif 'Body_00' in n:
        def f(a):
            l=lum(a); dark=l<.38; a[dark,0]*=.25; a[dark,1]*=.25; a[dark,2]=a[dark,2]*.35+.02
        recolor(img,f)
    elif 'Shoes' in n:
        def f(a):
            l=lum(a); a[:,0]=.02+.35*l; a[:,1]=.015+.24*l; a[:,2]=.03+.10*l
        recolor(img,f)


# Replace MToon-tinted materials with clean Principled + recolored texture
def clean_materials():
    for obj in bpy.data.objects:
        if obj.type!='MESH': continue
        for i,slot in enumerate(obj.material_slots):
            if not slot.material: continue
            old=slot.material
            if not any(k in old.name for k in ['Hair','Onepiece','Tops','Shoes','EyeIris']): continue
            img=None
            if old.node_tree:
                for n in old.node_tree.nodes:
                    if n.type=='TEX_IMAGE' and n.image: img=n.image; break
            if not img: continue
            m=bpy.data.materials.new('ElyraClean_'+old.name); m.use_nodes=True
            bs=m.node_tree.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.62
            tex=m.node_tree.nodes.new('ShaderNodeTexImage'); tex.image=img; tex.location=(-300,0)
            m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
            if 'Hair' in old.name:
                m.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha'])
                try: m.surface_render_method='DITHERED'
                except Exception: pass
            slot.material=m
clean_materials()

def mat(name,color,rough=.55,metal=0,emit=None,estr=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; bs=m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value=(*color,1); bs.inputs['Roughness'].default_value=rough; bs.inputs['Metallic'].default_value=metal
    if emit:
        try:
            bs.inputs['Emission Color'].default_value=(*emit,1); bs.inputs['Emission Strength'].default_value=estr
        except Exception: pass
    return m
M_BLACK=mat('Elyra_CloakBlack',(.012,.012,.03),.8)
M_PURPLE=mat('Elyra_PurpleLiningScarf',(.07,.015,.18),.75)
M_GOLD=mat('Elyra_Gold',(.72,.48,.13),.3,.85,(.35,.2,.03),.35)
M_WHITE=mat('Elyra_WhiteCrystal',(.92,.96,1),.18,.05,(.75,.85,1),.8)
M_RED=mat('Elyra_RedGem',(.55,.015,.03),.2,.1,(.8,.02,.03),1.2)
M_ARMOR=mat('Elyra_BlackArmor',(.025,.025,.05),.38,.55)

def weight(obj,bone,w=1.0):
    vg=obj.vertex_groups.new(name=bone); vg.add(list(range(len(obj.data.vertices))),w,'REPLACE')
    mod=obj.modifiers.new('Armature','ARMATURE'); mod.object=arm; obj.parent=arm
    return obj
def finish(obj,material,bone=None):
    if material: obj.data.materials.append(material)
    if bone: weight(obj,bone)
    return obj

# Cloak panels (back is -Y, front +Y)
def cloak(name,material,yoff):
    cols,rows=13,9; verts=[]; faces=[]
    for r in range(rows):
        t=r/(rows-1); z=1.40-1.16*t; half=(.17+.24*t)*(0.82 if yoff else 1.0)
        for c in range(cols):
            s=c/(cols-1)*2-1; x=s*half
            y=-.13-.20*t+ .10*(s*s) + yoff
            zz=z + (0.10*abs(math.sin(c*2.7)) if r==rows-1 else 0)
            verts.append((x,y,zz))
    for r in range(rows-1):
        for c in range(cols-1):
            i=r*cols+c; faces.append((i,i+1,i+cols+1,i+cols))
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); o.data.materials.append(material)
    # gradient weights chest->hips
    vg1=o.vertex_groups.new(name='J_Bip_C_UpperChest'); vg2=o.vertex_groups.new(name='J_Bip_C_Hips')
    for i,v in enumerate(verts):
        t=max(0,min(1,(1.40-v[2])/1.16)); vg1.add([i],1-t,'REPLACE'); vg2.add([i],t,'REPLACE')
    mod=o.modifiers.new('Armature','ARMATURE'); mod.object=arm; o.parent=arm
    sol=o.modifiers.new('Solidify','SOLIDIFY'); sol.thickness=.012
    for p in me.polygons: p.use_smooth=True
    return o
cloak('Elyra_CloakOuter',M_BLACK,0)
cloak('Elyra_CloakLining',M_PURPLE,.016)

# Scarf ring + tails
bpy.ops.mesh.primitive_torus_add(major_radius=.105,minor_radius=.034,major_segments=32,minor_segments=12,location=(0,.005,1.365))
finish(bpy.context.object,M_PURPLE,'J_Bip_C_UpperChest'); bpy.context.object.name='Elyra_Scarf'; bpy.context.object.scale=(1,.82,.78)
for side in (-1,1):
    verts=[(side*.025,.14,1.36),(side*.075,.13,1.35),(side*.08,.15,1.16),(side*.038,.155,1.11),(side*.052,.15,1.03)]
    faces=[(0,1,2,3),(3,2,4)]
    me=bpy.data.meshes.new('tail'); me.from_pydata(verts,[],faces); me.update(); o=bpy.data.objects.new(f'Elyra_ScarfTail_{side}',me); bpy.context.collection.objects.link(o); finish(o,M_PURPLE,'J_Bip_C_UpperChest')
    sol=o.modifiers.new('Solidify','SOLIDIFY'); sol.thickness=.01

# Halo + ear units + gem
bpy.ops.mesh.primitive_torus_add(major_radius=.165,minor_radius=.011,major_segments=48,minor_segments=10,location=(0,-.01,1.735),rotation=(math.radians(16),0,math.radians(-6)))
finish(bpy.context.object,M_GOLD,'J_Bip_C_Head'); bpy.context.object.name='Elyra_Halo'
for side in (-1,1):
    bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=.016,radius2=.006,depth=.045,location=(side*.128,-.005,1.465),rotation=(0,math.radians(side*90),0))
    finish(bpy.context.object,M_GOLD,'J_Bip_C_Head'); bpy.context.object.name=f'Elyra_EarUnit_{side}'
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.021,location=(0,.16,1.265))
finish(bpy.context.object,M_RED,'J_Bip_C_UpperChest'); bpy.context.object.name='Elyra_ChestGem'; bpy.context.object.scale=(.75,.45,1.25)

# Pauldrons, belt, boot cuffs
for side in (-1,1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.085,location=(side*.175,-.005,1.345))
    o=bpy.context.object; o.name=f'Elyra_Pauldron_{side}'; o.scale=(1.15,.9,.72); finish(o,M_ARMOR,'J_Bip_L_Shoulder' if side<0 else 'J_Bip_R_Shoulder')
    bpy.ops.mesh.primitive_torus_add(major_radius=.046,minor_radius=.009,major_segments=28,minor_segments=8,location=(side*.092,0,.385))
    o=bpy.context.object; o.name=f'Elyra_BootTrim_{side}'; finish(o,M_GOLD,'J_Bip_L_LowerLeg' if side<0 else 'J_Bip_R_LowerLeg')

# 12 white shards, separate for assembly
for i in range(12):
    ang=math.radians(-115+i*21); rad=.52+.06*math.sin(i*2.1)
    x=math.sin(ang)*rad; y=-math.cos(ang)*.34-.05; z=1.02+.48*math.cos((i-5.5)/5.5*math.pi/2)
    bpy.ops.mesh.primitive_cone_add(vertices=6,radius1=.038,radius2=0,depth=.30,location=(x,y,z),rotation=(math.radians(18*math.sin(i)),math.radians(24*math.cos(i*1.7)),ang))
    o=bpy.context.object; o.name=f'Elyra_Shard_{i+1:02d}'; o.data.materials.append(M_WHITE); o.parent=arm

# Pose + simple actions (arms down from T-pose)
bpy.context.view_layer.objects.active=arm
def set_pose(arm_down=1.15,leg_swing=0,lean=0):
    for pb in arm.pose.bones: pb.rotation_mode='XYZ'; pb.rotation_euler=(0,0,0); pb.location=(0,0,0)
    # rotation around local Y swings T-pose arms in frontal plane; signs mirrored
    arm.pose.bones['J_Bip_L_UpperArm'].rotation_euler=(0,0,arm_down)
    arm.pose.bones['J_Bip_R_UpperArm'].rotation_euler=(0,0,-arm_down)
    arm.pose.bones['J_Bip_L_LowerArm'].rotation_euler=(0,0,.15)
    arm.pose.bones['J_Bip_R_LowerArm'].rotation_euler=(0,0,-.15)
    arm.pose.bones['J_Bip_L_UpperLeg'].rotation_euler=(leg_swing,0,0)
    arm.pose.bones['J_Bip_R_UpperLeg'].rotation_euler=(-leg_swing,0,0)
    arm.pose.bones['J_Bip_C_Spine'].rotation_euler=(lean,0,0)
def key_all(frame):
    for pb in arm.pose.bones:
        pb.keyframe_insert('rotation_euler',frame=frame)
    arm.pose.bones['J_Bip_C_Hips'].keyframe_insert('location',frame=frame)
def make_action(name,frames):
    act=bpy.data.actions.new(name); arm.animation_data_create(); arm.animation_data.action=act
    for fr,args in frames:
        set_pose(*args); key_all(fr)
    return act
idle=make_action('idle',[(1,(1.15,0,0)),(30,(1.10,0,.02)),(60,(1.15,0,0))])
walk=make_action('walk',[(1,(1.05,.45,0)),(15,(1.20,-.45,0)),(30,(1.05,.45,0))])
dash=make_action('dash',[(1,(.55,-.7,.35)),(12,(1.45,.8,.5)),(24,(1.15,0,.1))])
arm.animation_data.action=idle; bpy.context.scene.frame_set(1)

# Pack textures, save blend + GLB
for img in bpy.data.images:
    try: img.pack()
    except Exception: pass
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_vroid_base.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'elyra_vroid_base.glb'),export_format='GLB',export_animations=True,export_skins=True,export_yup=True)

# Renders
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'
sc.render.resolution_x=640; sc.render.resolution_y=820
world=bpy.data.worlds.new('W'); sc.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.72,.76,.84,1); world.node_tree.nodes['Background'].inputs[1].default_value=1.1
ld=bpy.data.lights.new('sun','SUN'); ld.energy=3.2; lo=bpy.data.objects.new('sun',ld); sc.collection.objects.link(lo); lo.rotation_euler=(math.radians(48),0,math.radians(-35))
center=Vector((0,0,.88))
for view,loc,scale in [('front',(0,4.4,.88),2.05),('iso',(2.9,2.9,2.15),2.15),('back',(0,-4.4,.88),2.05),('face',(.35,1.15,1.52),.62)]:
    cd=bpy.data.cameras.new(view); cd.type='ORTHO'; cd.ortho_scale=scale; co=bpy.data.objects.new(view,cd); sc.collection.objects.link(co); co.location=loc
    tgt=Vector((0,0,1.48)) if view=='face' else center
    co.rotation_euler=(tgt-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=co
    sc.render.filepath=os.path.join(BASE,f'elyra_preview_{view}.png'); bpy.ops.render.render(write_still=True)
print('ELYRA_BUILD_DONE objects',len(bpy.data.objects),'bones',len(arm.data.bones))
