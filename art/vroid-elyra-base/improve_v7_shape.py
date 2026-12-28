import bpy,os,math
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v6_shape.blend'))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
def clamp(v,a=0,b=1):return max(a,min(b,v))
# remove floating caps, tube hair locks, decal oval/bands
for o in list(bpy.data.objects):
    if o.name.startswith(('Elyra_ShoulderCap','Elyra_HairLock','Elyra_PanelBand')) or o.name=='Elyra_PanelDiamond':
        bpy.data.objects.remove(o,do_unlink=True)
# lining only inside folds: narrower + further back
for name in ['Elyra_CloakLining_L','Elyra_CloakLining_R']:
    o=bpy.data.objects.get(name)
    if o:
        for v in o.data.vertices: v.co.x*=.72; v.co.y-=.045
        o.data.update()
# scarf tails: one front narrow, one side/back long (concept asymmetry)
for name,cx,dy,w in [('Elyra_ScarfTail_L',-.085,-.10,.62),('Elyra_ScarfTail_R',.075,.01,.72)]:
    o=bpy.data.objects.get(name)
    if o:
        for v in o.data.vertices:
            t=clamp((1.33-v.co.z)/.7); oldcx=-.09 if 'L' in name else .105
            v.co.x=cx+(v.co.x-oldcx)*w+.015*math.sin(t*7)*t
            v.co.y+=dy*t+.018*math.sin(v.co.x*70+t*6)*t
        o.data.update()
# wraps smaller/lower
for i in range(3):
    o=bpy.data.objects.get(f'Elyra_ScarfWrap_{i}')
    if o:o.scale=(.70,.62,.44);o.location.z-=.012
# boot top lower -> skin thigh gap; cuff follows
for side in (-1,1):
    o=bpy.data.objects.get(f'Elyra_BootShaft_{side}')
    if o:
        for v in o.data.vertices:
            if v.co.z>.60:v.co.z-=.045
        o.data.update()
    o=bpy.data.objects.get(f'Elyra_BootCuff_{side}')
    if o:o.location.z=.662
# halo segments finer
for o in bpy.data.objects:
    if o.name.startswith('Elyra_HaloSegment'):o.dimensions=(.032,.013,.014)
# helpers
def weight(obj,bone):
    vg=obj.vertex_groups.new(name=bone);vg.add(list(range(len(obj.data.vertices))),1,'REPLACE')
    m=obj.modifiers.new('Armature','ARMATURE');m.object=arm;obj.parent=arm;return obj
def tube(name,pts,radii,material,bone,seg=14):
    verts=[];faces=[]
    for (cx,cy,cz),r in zip(pts,radii):
        for j in range(seg):
            a=j/seg*2*math.pi;verts.append((cx,cy+r*math.cos(a),cz+r*math.sin(a)))
    for i in range(len(pts)-1):
        for j in range(seg):
            a=i*seg+j;b=i*seg+(j+1)%seg;faces.append((a,b,b+seg,a+seg))
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(material)
    for p in me.polygons:p.use_smooth=True
    return weight(o,bone)
skin=bpy.data.materials.get('F00_002_02_Body_00_SKIN')
armor=bpy.data.materials['Elyra_BlackArmor'];gold=bpy.data.materials['Elyra_Gold']
for side in (-1,1):
    ub='J_Bip_L_UpperArm' if side<0 else 'J_Bip_R_UpperArm'
    lb='J_Bip_L_LowerArm' if side<0 else 'J_Bip_R_LowerArm'
    # bare shoulder/upper arm skin over dress sleeve
    tube(f'Elyra_UpperArmSkin_{side}',[(side*.175,-.004,1.297),(side*.245,-.004,1.297),(side*.315,-.004,1.297)],[.043,.039,.034],skin,ub)
    # detached shaped sleeve from mid-upper-arm to wrist
    tube(f'Elyra_DetachedSleeve_{side}',[(side*.305,-.004,1.297),(side*.39,-.004,1.297),(side*.485,-.004,1.297)],[.047,.041,.036],armor,lb)
    # small gold shoulder ornament, attached at outer shoulder (not floating disc)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=1,location=(side*.178,-.004,1.330))
    o=bpy.context.object;o.name=f'Elyra_ShoulderOrnament_{side}';o.scale=(.038,.042,.018);o.rotation_euler=(0,math.radians(side*18),0);o.data.materials.append(gold);weight(o,ub)
arm.animation_data.action=bpy.data.actions['idle'];bpy.context.scene.frame_set(1)
for img in bpy.data.images:
    try:img.pack()
    except Exception:pass
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_v7_shape.blend'))
print('ELYRA_V7_SHAPE_DONE')
