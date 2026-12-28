import bpy, math, os
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v4.blend'))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
if 'Hair001' in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects['Hair001'],do_unlink=True)
# material vertex-colour off-white, lavender-grey shadow root
mat=bpy.data.materials.new('Elyra_Hair_White');mat.use_nodes=True
bsdf=mat.node_tree.nodes['Principled BSDF'];bsdf.inputs['Roughness'].default_value=.5
vc=mat.node_tree.nodes.new('ShaderNodeVertexColor')
mat.node_tree.links.new(vc.outputs['Color'],bsdf.inputs['Base Color'])
verts=[];faces=[];colors=[]
def add_clump(ang_deg,root_z,tip_z,width,r_root=.118,r_tip=.132,sweep=0,bow=.018):
    # angle 0=front(+Y), positive toward +X ; spine root->tip, 5 sections, diamond cross-section
    secs=5;start=len(verts)
    for i in range(secs):
        t=i/(secs-1);ang=math.radians(ang_deg+sweep*t)
        # ease: volume bulge mid, tip pulls slightly in
        r=r_root+(r_tip-r_root)*t+bow*math.sin(math.pi*t)
        z=root_z+(tip_z-root_z)*(t**0.92)
        cx=r*math.sin(ang);cy=0.008+r*math.cos(ang)
        # tangent (sideways) and radial dirs
        tx,tz=math.cos(ang),-math.sin(ang);rx,ry=math.sin(ang),math.cos(ang)
        w=width*(1-t)**0.65+0.0015;th=0.015*(1-t*0.7)+0.002
        ring=[(cx+rx*th,cy+ry*th,z),(cx+tx*w,cy+tz*w,z-0.004),(cx-rx*th*0.7,cy-ry*th*0.7,z),(cx-tx*w,cy-tz*w,z-0.004)]
        # colour: lavender-grey root -> off-white -> pure-ish highlight tip, outer brighter
        base=(0.62+0.34*t,0.64+0.33*t,0.74+0.24*t)
        for j,p in enumerate(ring):
            verts.append(p);f=1.0 if j==0 else (0.82 if j==2 else 0.93)
            colors.append(tuple(min(1,c*f) for c in base)+(1,))
    for i in range(secs-1):
        a=start+i*4;b=a+4
        for j in range(4):
            faces.append((a+j,a+(j+1)%4,b+(j+1)%4,b+j))
    faces.append(tuple(start+i for i in (3,2,1,0)))
# fringe 5 sharp side-swept, unequal, clears eyes (~1.62)
for ang,tip,w in [(-52,1.668,.052),(-27,1.652,.058),(0,1.665,.060),(27,1.650,.057),(52,1.672,.050)]:
    add_clump(ang,1.760,tip,w,r_root=.108,r_tip=.124,sweep=13,bow=.014)
# sides 2/side jaw-length pointed, outside ear units
for s in (-1,1):
    add_clump(s*58,1.730,1.492,.056,r_root=.118,r_tip=.140,sweep=s*5)
    add_clump(s*95,1.730,1.530,.058,r_root=.120,r_tip=.142,sweep=s*3)
# back 7 layered points, varied terminus
for ang,tip,w in [(122,1.520,.050),(146,1.485,.055),(168,1.525,.052),(180,1.475,.056),(192,1.525,.052),(214,1.485,.055),(238,1.520,.050)]:
    add_clump(ang,1.740,tip,w+0.014,r_root=.118,r_tip=.140,sweep=0)
# crown overlay 4 for soft volume / parting read from iso top
for ang in ():
    add_clump(ang,1.785,1.690,.060,r_root=.045,r_tip=.122,sweep=8 if ang<90 else 0,bow=.008)
me=bpy.data.meshes.new('Elyra_Hair_Bob');me.from_pydata(verts,[],faces);me.update()
ca=me.color_attributes.new(name='Col',type='FLOAT_COLOR',domain='POINT')
for i,c in enumerate(colors): ca.data[i].color=c
hair=bpy.data.objects.new('Elyra_Hair_Bob',me);bpy.context.collection.objects.link(hair)
me.materials.append(mat)
for p in me.polygons: p.use_smooth=True
# scalp cap under locks (ellipsoid, face protrudes front)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,location=(0,-0.048,1.652))
cap=bpy.context.object;cap.name='Elyra_Hair_Cap';cap.scale=(0.136,0.124,0.126)
bpy.ops.object.transform_apply(scale=True)
cap.data.materials.append(mat)
ca2=cap.data.color_attributes.new(name='Col',type='FLOAT_COLOR',domain='POINT')
for i,v in enumerate(cap.data.vertices):
    t=max(0,min(1,(v.co.z-1.52)/0.28));ca2.data[i].color=(0.70+0.16*t,0.72+0.15*t,0.82+0.10*t,1)
for p in cap.data.polygons: p.use_smooth=True
# gold star clip (concept) her left front
gold=bpy.data.materials.get('Elyra_Gold')
bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=0.016,radius2=0.0,depth=0.010,location=(0.078,0.098,1.712),rotation=(math.radians(65),0,math.radians(45)))
clip=bpy.context.object;clip.name='Elyra_Hair_StarClip';clip.scale=(1,1,0.45)
if gold: clip.data.materials.append(gold)
for o in (hair,cap,clip):
    vg=o.vertex_groups.new(name='J_Bip_C_Head')
    vg.add(list(range(len(o.data.vertices))),1.0,'REPLACE')
    mod=o.modifiers.new('Armature','ARMATURE');mod.object=arm
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'hair','elyra_hair_v7.blend'))
# exports: full + hair-only
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'hair','elyra_hair_v7_full.glb'),export_format='GLB')
for o in bpy.data.objects: o.select_set(o.name in ('Elyra_Hair_Bob','Elyra_Hair_Cap','Elyra_Hair_StarClip'))
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'hair','elyra_hair_bob_only.glb'),export_format='GLB',use_selection=True)
me.calc_loop_triangles();cap.data.calc_loop_triangles()
print('HAIR_TRIS',len(me.loop_triangles)+len(cap.data.loop_triangles),'LOCKS',20)
