import bpy, os, math
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v4.blend'))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
def clamp(v,a=0,b=1): return max(a,min(b,v))
def smooth(a,b,x):
    t=clamp((x-a)/(b-a)); return t*t*(3-2*t)

# ---------- BODY / DRESS SHAPE: fitted corset, slit skirt, slim sleeves/hands/shoes ----------
body=bpy.data.objects['Body']
mat_verts={}
for p in body.data.polygons: mat_verts.setdefault(p.material_index,set()).update(p.vertices)
for i in mat_verts.get(1,[]):  # dress/tops
    v=body.data.vertices[i].co; x,y,z=v.x,v.y,v.z
    if abs(x)>.20 and z>1.08:  # sleeves: slim around arm axis, keep shoulder bare read
        v.y=-.004+(y+.004)*.76; v.z=1.297+(z-1.297)*.76
        if abs(x)>.30: v.x=x*.985
    elif z>1.18: v.x=x*.90; v.y=.01+(y-.01)*.92
    elif z>1.02: v.x=x*.80; v.y=.01+(y-.01)*.88   # narrow waist
    elif z>.92: v.x=x*.86; v.y=.01+(y-.01)*.92    # hips
    else:
        v.x=x*.70; v.y=.01+(y-.01)*.90            # skirt no longer A-line tent
        # slit/pointed hem: centre-front stays long, sides/back rise
        side=clamp(abs(x)/.20); front=clamp((y+.02)/.18)
        if z<.86: v.z=z+.13*side*(.86-z)/.18 + .035*(1-front)*(.86-z)/.18
        # vertical fold ridges in geometry
        ang=math.atan2(y-.01,x); r=math.hypot(x,y-.01)
        if r>.03 and z<1.0:
            amp=.010*(1.0-z)*math.sin(ang*10+1.2)
            v.x+=x/r*amp; v.y+=(y-.01)/r*amp
for i in mat_verts.get(0,[]):  # skin: hands slimmer/longer, jaw narrower
    v=body.data.vertices[i].co
    if abs(v.x)>.50 and 1.18<v.z<1.40:
        v.x*=1.035; v.y=-.004+(v.y+.004)*.72; v.z=1.297+(v.z-1.297)*.82
    if v.z>1.40 and v.z<1.50: v.x*=.94
for i in mat_verts.get(2,[]):  # shoes: pointed toe, narrower
    v=body.data.vertices[i].co
    cx=.075 if v.x>0 else -.075
    v.x=cx+(v.x-cx)*.78
    if v.y>.02: v.y*=1.22; v.z*=.88
body.data.update()

# hair: asymmetric bob, wider jaw bell, one longer side
hair=bpy.data.objects['Hair001']
for v in hair.data.vertices:
    x,y,z=v.co.x,v.co.y,v.co.z
    if z<1.52:
        v.co.x=x*1.045
        if x<-.055: v.co.z=z-.038*smooth(1.52,1.34,z)  # longer left lock mass
        elif x>.055: v.co.z=z+.018*smooth(1.52,1.34,z)
    if y>.075 and z>1.50: v.co.z=z-.012  # fringe lower, eyes still clear
hair.data.update()

# ---------- replace chunky pauldrons with small ceramic shoulder caps ----------
for o in list(bpy.data.objects):
    if o.name.startswith('Elyra_PauldronStud') or o.name.endswith(('_1','_2')) and 'Pauldron' in o.name:
        bpy.data.objects.remove(o,do_unlink=True)
for side in (-1,1):
    o=bpy.data.objects.get(f'Elyra_Pauldron_{side}_0')
    if o:
        o.name=f'Elyra_ShoulderCap_{side}'; o.location=(side*.150,-.004,1.352)
        o.scale=(.052,.058,.026); o.rotation_euler=(0,math.radians(side*14),math.radians(side*-8))
        o.data.materials.clear(); o.data.materials.append(bpy.data.materials['Elyra_BoneCeramic'])

# scarf: lower, looser, flatter wraps; tails wider/longer/asymmetric
for i,o in enumerate([bpy.data.objects.get(f'Elyra_ScarfWrap_{j}') for j in range(3)]):
    if o: o.location.z-=.022+i*.004; o.scale=(.86,.76,.62); o.location.y+=.012
for name,dx,dz,w in [('Elyra_ScarfTail_L',-.018,-.10,1.28),('Elyra_ScarfTail_R',.022,-.045,1.12)]:
    o=bpy.data.objects.get(name)
    if o:
        for v in o.data.vertices:
            t=clamp((1.33-v.co.z)/.62); cx=dx+( -.055 if 'L' in name else .065)
            v.co.x=cx+(v.co.x-cx)*w + .018*math.sin(t*6)*t
            v.co.y+=.025*t+.012*math.sin(v.co.x*55+t*5)
            v.co.z+=dz*t*t
        o.data.update()
# cloak: narrow shoulders, deeper folds, longer tattered asymmetric hem, less tent
for name,side,extra in [('Elyra_Cloak_L',-1,.10),('Elyra_Cloak_R',1,.035),('Elyra_CloakLining_L',-1,.07),('Elyra_CloakLining_R',1,.02)]:
    o=bpy.data.objects.get(name)
    if not o: continue
    for v in o.data.vertices:
        t=clamp((1.42-v.co.z)/1.25); s=clamp(abs(v.co.x)/.46)
        v.co.x*= (.72+.38*t)              # fitted top -> flare only low
        v.co.y+= -.035*t + .035*t*math.sin(s*math.pi*5+side)  # fold depth
        if t>.82: v.co.z-=extra*((t-.82)/.18)*(0.45+0.55*abs(math.sin(s*9+side*2)))
    o.data.update()
# bone panel: fitted, pointed long centre, not rectangle apron
o=bpy.data.objects.get('Elyra_BonePanel')
if o:
    for v in o.data.vertices:
        t=clamp((1.29-v.co.z)/.57); half=.045+.035*t
        rel=clamp(abs(v.co.x)/max(.01,half))
        v.co.x*= (.72+.38*math.sin(t*math.pi))  # narrow chest/waist, flare hip
        if t>.72: v.co.z-= .16*((t-.72)/.28)*(1-rel)**1.5; v.co.z+=.05*((t-.72)/.28)*rel
        v.co.y+=.010*(1-rel*rel)
    o.data.update()
for name in ['Elyra_PanelTrim_-1','Elyra_PanelTrim_1']:
    o=bpy.data.objects.get(name)
    if o:
        for v in o.data.vertices:
            t=clamp((1.29-v.co.z)/.57); v.co.x*=(.72+.38*math.sin(t*math.pi))
            if t>.72: v.co.z+=.04*((t-.72)/.28)
        o.data.update()
for o in list(bpy.data.objects):
    if o.name.startswith('Elyra_PanelBand'): o.scale=(.78,1,.7)
# chest/tassets/belt slimmer
for side in (-1,1):
    o=bpy.data.objects.get(f'Elyra_ChestPlate_{side}')
    if o: o.location=(side*.055,.112,1.242); o.scale=(.044,.026,.060)
    o=bpy.data.objects.get(f'Elyra_Tasset_{side}')
    if o: o.location=(side*.132,.018,.925); o.scale=(.030,.050,.092)
for name in ['Elyra_Belt','Elyra_BeltTrim']:
    o=bpy.data.objects.get(name)
    if o: o.scale=(.84,.68,1)
# arm guards/bands slimmer; boots slimmer, higher thigh, tapered
for side in (-1,1):
    o=bpy.data.objects.get(f'Elyra_ArmGuard_{side}')
    if o:
        for v in o.data.vertices: v.co.y=-.004+(v.co.y+.004)*.80; v.co.z=1.297+(v.co.z-1.297)*.80
        o.data.update()
    for x in (.355,.49):
        o=bpy.data.objects.get(f'Elyra_ArmBand_{side}_{x}')
        if o: o.scale=(.8,.8,.8)
    o=bpy.data.objects.get(f'Elyra_BootShaft_{side}')
    if o:
        for v in o.data.vertices:
            t=clamp((v.co.z-.10)/.54); cx=side*(.052+.028*t)
            v.co.x=cx+(v.co.x-cx)*(.72+.18*t); v.co.y=-.002+(v.co.y+.002)*(.74+.16*t)
            if v.co.z>.60: v.co.z+=.055  # thigh-high
        o.data.update()
    o=bpy.data.objects.get(f'Elyra_BootCuff_{side}')
    if o: o.location=(side*.082,-.002,.705); o.scale=(.82,.74,.8)
    o=bpy.data.objects.get(f'Elyra_KneePlate_{side}')
    if o: o.scale=(.030,.014,.042); o.location.y=.040

# ---------- helpers for added shape geometry ----------
def mat(name): return bpy.data.materials[name]
def weight(obj,bone):
    vg=obj.vertex_groups.new(name=bone); vg.add(list(range(len(obj.data.vertices))),1.0,'REPLACE')
    mod=obj.modifiers.new('Armature','ARMATURE'); mod.object=arm; obj.parent=arm; return obj
def mesh_obj(name,verts,faces,material,smooth=True,solidify=0):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    me.materials.append(material)
    for p in me.polygons: p.use_smooth=smooth
    if solidify:
        s=o.modifiers.new('Solidify','SOLIDIFY'); s.thickness=solidify
    return o
def tube(name,pts,radius,material,seg=10):
    verts=[];faces=[];up=Vector((0,0,1))
    for i,p in enumerate(pts):
        p=Vector(p); d=(Vector(pts[min(i+1,len(pts)-1)])-Vector(pts[max(i-1,0)])).normalized()
        u=up.cross(d)
        if u.length<.1:u=Vector((1,0,0))
        u.normalize();w=d.cross(u).normalized()
        for j in range(seg):
            a=j/seg*2*math.pi;verts.append(tuple(p+radius*(math.cos(a)*u+math.sin(a)*w)))
    for i in range(len(pts)-1):
        for j in range(seg):
            a=i*seg+j;b=i*seg+(j+1)%seg;faces.append((a,b,b+seg,a+seg))
    return mesh_obj(name,verts,faces,material,True,0)
# heel wedges + gold boot top trim
for side in (-1,1):
    bone='J_Bip_L_LowerLeg' if side<0 else 'J_Bip_R_LowerLeg'
    verts=[(side*.075-.030,-.055,.075),(side*.075+.030,-.055,.075),(side*.075+.026,-.015,.075),(side*.075-.026,-.015,.075),
           (side*.075-.020,-.050,0),(side*.075+.020,-.050,0),(side*.075+.018,-.020,0),(side*.075-.018,-.020,0)]
    faces=[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    o=mesh_obj(f'Elyra_Heel_{side}',verts,faces,mat('Elyra_BlackArmor'),False,0);weight(o,bone)
# solid tapered hair locks (shape, not alpha): fringe + side locks
hair_mat=hair.data.materials[0]
lock_specs=[(-.070,.105,1.585,-.085,.115,1.405,.026),(-.035,.118,1.600,-.042,.124,1.455,.024),
            (0,.122,1.605,.004,.128,1.470,.025),(.038,.118,1.600,.046,.122,1.460,.023),
            (.072,.105,1.585,.086,.112,1.425,.025),(-.108,.035,1.565,-.122,.045,1.360,.030),
            (.108,.035,1.565,.120,.042,1.385,.028),(-.095,-.075,1.575,-.112,-.095,1.350,.032),
            (.095,-.075,1.575,.110,-.092,1.375,.030)]
for idx,(x1,y1,z1,x2,y2,z2,r) in enumerate(lock_specs):
    pts=[(x1,y1,z1),((x1+x2)/2,(y1+y2)/2+.012,(z1+z2)/2),(x2,y2,z2)]
    # tapered tube manually via 3 rings radii r,r*.72,r*.12
    verts=[];faces=[];seg=8
    for (cx,cy,cz),rr in zip(pts,[r,r*.72,r*.12]):
        for j in range(seg):
            a=j/seg*2*math.pi;verts.append((cx+rr*math.cos(a),cy+rr*.72*math.sin(a),cz))
    for i in range(2):
        for j in range(seg):
            a=i*seg+j;b=i*seg+(j+1)%seg;faces.append((a,b,b+seg,a+seg))
    o=mesh_obj(f'Elyra_HairLock_{idx:02d}',verts,faces,hair_mat,True,0);weight(o,'J_Bip_C_Head')
# thicker segmented halo with raised segment plates
for o in list(bpy.data.objects):
    if o.name.startswith('Elyra_HaloArc'): bpy.data.objects.remove(o,do_unlink=True)
def halo_arc(a0,a1,name):
    pts=[]
    for i in range(29):
        a=a0+(a1-a0)*i/28;pts.append((.158*math.cos(a),-.01+.145*math.sin(a),1.718+.038*math.sin(a)))
    o=tube(name,pts,.0085,mat('Elyra_Gold'),10);weight(o,'J_Bip_C_Head')
halo_arc(math.radians(18),math.radians(148),'Elyra_HaloArc_Front')
halo_arc(math.radians(178),math.radians(282),'Elyra_HaloArc_Back')
halo_arc(math.radians(308),math.radians(352),'Elyra_HaloArc_Side')
for i,a_deg in enumerate([35,65,95,125,205,245,330]):
    a=math.radians(a_deg);loc=(.158*math.cos(a),-.01+.145*math.sin(a),1.718+.038*math.sin(a))
    bpy.ops.mesh.primitive_cube_add(location=loc);o=bpy.context.object;o.name=f'Elyra_HaloSegment_{i}'
    o.dimensions=(.045,.018,.020);o.rotation_euler=(0,0,a+math.pi/2);o.data.materials.append(mat('Elyra_Gold'));weight(o,'J_Bip_C_Head')
# shards: replace paper octahedra with two-ring faceted crystals, asymmetric orbit clear of head/cloak
for o in list(bpy.data.objects):
    if o.name.startswith('Elyra_Shard_'): bpy.data.objects.remove(o,do_unlink=True)
def crystal(i,loc,scale,rot):
    verts=[(0,0,1.15),(0,0,-1.15)]
    for z,r in [(.38,.34),(-.30,.42)]:
        for j in range(6):
            a=j/6*2*math.pi;verts.append((r*math.cos(a),r*.68*math.sin(a),z))
    faces=[]
    for j in range(6):
        faces.append((0,2+j,2+(j+1)%6));faces.append((1,8+(j+1)%6,8+j))
        faces.append((2+j,8+j,8+(j+1)%6,2+(j+1)%6))
    o=mesh_obj(f'Elyra_Shard_{i+1:02d}',verts,faces,mat('Elyra_WhiteCrystal'),False,0)
    o.location=loc;o.scale=(scale,scale,scale);o.rotation_euler=rot;o.parent=arm
shard_specs=[(-.46,.18,1.02,.105),(-.56,.02,1.20,.135),(-.50,-.18,1.38,.108),(-.40,-.34,1.52,.128),
             (-.22,-.44,1.62,.112),(-.02,-.48,1.66,.096),(.20,-.45,1.60,.122),(.40,-.34,1.50,.104),
             (.53,-.16,1.34,.132),(.57,.04,1.16,.110),(.48,.20,.98,.126),(.34,.30,.82,.092)]
for i,(x,y,z,s) in enumerate(shard_specs):
    crystal(i,(x,y,z),s,(math.radians(18*math.sin(i*1.4)),math.radians(26*math.cos(i*.9)),math.radians(-35+i*6)))
# targeted subdivision to dialogue ~100k: clothing/hair only, not face/shards
for name in ['Body','Hair001','Elyra_Cloak_L','Elyra_Cloak_R','Elyra_CloakLining_L','Elyra_CloakLining_R','Elyra_ScarfTail_L','Elyra_ScarfTail_R']:
    o=bpy.data.objects.get(name)
    if o and not any(m.type=='SUBSURF' for m in o.modifiers):
        m=o.modifiers.new('DialogueDensity','SUBSURF');m.levels=1;m.render_levels=1
# pose idle frame 1
for pb in arm.pose.bones: pb.rotation_mode='XYZ'
arm.animation_data.action=bpy.data.actions['idle'];bpy.context.scene.frame_set(1)
for img in bpy.data.images:
    try:img.pack()
    except Exception:pass
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_v5_shape.blend'))
print('ELYRA_V5_SHAPE_DONE')
