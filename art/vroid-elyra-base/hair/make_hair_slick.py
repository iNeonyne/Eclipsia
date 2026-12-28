import bpy, math, os
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
OUT=os.path.join(BASE,'hair')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v9_textured.blend'))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
for n in ('Hair001',):
    if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)

mat=bpy.data.materials.new('Elyra_Hair_Slick'); mat.use_nodes=True
bsdf=mat.node_tree.nodes['Principled BSDF']
bsdf.inputs['Roughness'].default_value=0.38
if 'Specular IOR Level' in bsdf.inputs: bsdf.inputs['Specular IOR Level'].default_value=0.65
vc=mat.node_tree.nodes.new('ShaderNodeVertexColor')
mat.node_tree.links.new(vc.outputs['Color'],bsdf.inputs['Base Color'])

verts=[];faces=[];colors=[];lock_id=0
def add_lock(ang,root_z,tip_z,width,r_root,r_tip,sweep=0,bow=0.010,layer=0):
    """Flat wide ribbon lock: 6-pt lens section (thin edges, soft centre ridge),
    flare-then-taper width, smooth spine with inward tip curl. Not a tube."""
    global lock_id; lock_id+=1
    secs=8; start=len(verts)
    # broken highlight: only some locks carry the crown band
    hl = 1.0 if lock_id%3!=0 else 0.35
    for i in range(secs):
        t=i/(secs-1)
        a=math.radians(ang+sweep*(t**1.3))
        r=r_root+(r_tip-r_root)*(t**0.8)+bow*math.sin(math.pi*min(t*1.15,1))
        r-=0.016*max(0,t-0.78)/0.22  # tip curls inward under jaw
        z=root_z+(tip_z-root_z)*(t**0.94)
        cx=r*math.sin(a); cy=0.006+r*math.cos(a)
        tx,ty=math.cos(a),-math.sin(a); rx,ry=math.sin(a),math.cos(a)
        # width: narrow root tucked, wide slick sheet mid, sharp point tip
        w=width*(0.50+0.58*math.sin(math.pi*(0.10+0.60*t)))*(1-t)**0.55+0.0012
        th=0.0052*(1-t*0.75)+0.0010  # thin sheet, ~1/2 old tube thickness
        # lens section across width: edge, shoulder, ridge, shoulder, edge, underside
        prof=[(-1.0,-0.20),(-0.55,0.42),(0.0,0.72),(0.55,0.42),(1.0,-0.20),(0.0,-0.70)]
        # colour: lavender-grey root -> off-white; broken pure-white crown band; cool tip
        band=hl*math.exp(-((t-0.34)**2)/0.012)
        base=[0.66+0.30*t+0.10*band,0.68+0.29*t+0.09*band,0.78+0.20*t+0.05*band]
        if t>0.85: base=[c-0.05 for c in base]
        for (u,v) in prof:
            verts.append((cx+tx*w*u+rx*th*v, cy+ty*w*u+ry*th*v, z-0.003*abs(u)))
            f=0.80+0.20*max(v,0) if v>0 else 0.72
            colors.append(tuple(min(1,c*f) for c in base)+(1,))
    for i in range(secs-1):
        a0=start+i*6; b=a0+6
        for j in range(6):
            faces.append((a0+j,a0+(j+1)%6,b+(j+1)%6,b+j))
    faces.append(tuple(start+i for i in (5,4,3,2,1,0)))

# fringe: 5 wide sheets, strong side-sweep, diagonal tips clear red eyes
for ang,tip,w in [(-54,1.682,.062),(-28,1.660,.070),(0,1.672,.072),(28,1.656,.068),(54,1.676,.060)]:
    add_lock(ang,1.766,tip,w,.102,.118,sweep=15,bow=.004)
# crown slick sheets from off-centre parting (iso top read, no helmet dome)
add_lock(-38,1.796,1.716,.062,.048,.112,sweep=9,bow=.003)
add_lock(30,1.796,1.710,.064,.048,.114,sweep=12,bow=.003)
# sides: jaw sheets, her-left longer (asymmetry), outside ear units
add_lock(-60,1.738,1.478,.066,.116,.136,sweep=-4)
add_lock(-96,1.738,1.516,.068,.118,.138,sweep=-2)
add_lock(60,1.738,1.502,.064,.116,.134,sweep=4)
add_lock(96,1.738,1.528,.068,.118,.138,sweep=2)
# back: 7 overlapping sheets, soft uneven points, bell wider at jaw
for ang,tip,w in [(122,1.512,.062),(146,1.478,.068),(168,1.518,.064),(180,1.468,.070),(192,1.518,.064),(214,1.478,.068),(238,1.512,.062)]:
    add_lock(ang,1.748,tip,w,.116,.138,sweep=0,bow=.007)

me=bpy.data.meshes.new('Elyra_Hair_Slick'); me.from_pydata(verts,[],faces); me.update()
ca=me.color_attributes.new(name='Col',type='FLOAT_COLOR',domain='POINT')
for i,c in enumerate(colors): ca.data[i].color=c
hair=bpy.data.objects.new('Elyra_Hair_Slick',me); bpy.context.collection.objects.link(hair)
me.materials.append(mat)
for p in me.polygons: p.use_smooth=True

# tight slick scalp cap (shadow value, no bald gap, flatter crown for halo gap)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,location=(0,-0.050,1.656))
cap=bpy.context.object; cap.name='Elyra_Hair_SlickCap'; cap.scale=(0.132,0.120,0.120)
bpy.ops.object.transform_apply(scale=True)
cap.data.materials.append(mat)
ca2=cap.data.color_attributes.new(name='Col',type='FLOAT_COLOR',domain='POINT')
for i,v in enumerate(cap.data.vertices):
    t=max(0,min(1,(v.co.z-1.53)/0.26)); ca2.data[i].color=(0.68+0.15*t,0.70+0.14*t,0.80+0.09*t,1)
for p in cap.data.polygons: p.use_smooth=True

gold=bpy.data.materials.get('Elyra_Gold')
bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=0.015,radius2=0.0,depth=0.009,location=(0.080,0.096,1.714),rotation=(math.radians(65),0,math.radians(45)))
clip=bpy.context.object; clip.name='Elyra_Hair_StarClip'; clip.scale=(1,1,0.45)
if gold: clip.data.materials.append(gold)
for o in (hair,cap,clip):
    vg=o.vertex_groups.new(name='J_Bip_C_Head')
    vg.add(list(range(len(o.data.vertices))),1.0,'REPLACE')
    mod=o.modifiers.new('Armature','ARMATURE'); mod.object=arm

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'elyra_hair_v8_slick.blend'))
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,'elyra_hair_v8_slick_full.glb'),export_format='GLB')
for o in bpy.data.objects: o.select_set(o.name in ('Elyra_Hair_Slick','Elyra_Hair_SlickCap','Elyra_Hair_StarClip'))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,'elyra_hair_slick_only.glb'),export_format='GLB',use_selection=True)
me.calc_loop_triangles(); cap.data.calc_loop_triangles()
print('SLICK_TRIS',len(me.loop_triangles)+len(cap.data.loop_triangles),'LOCKS',lock_id)

# previews: Cycles, neutral grey, sun+fill
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True
sc.render.resolution_x=640; sc.render.resolution_y=640
world=bpy.data.worlds.new('W'); sc.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(0.62,0.63,0.66,1)
world.node_tree.nodes['Background'].inputs[1].default_value=0.9
for name,loc,energy in [('Sun',(2.5,3,4),3.0),('Fill',(-3,2,2),1.2)]:
    ld=bpy.data.lights.new(name,'SUN'); ld.energy=energy
    lo=bpy.data.objects.new(name,ld); bpy.context.collection.objects.link(lo); lo.location=loc
    lo.rotation_euler=(Vector((0,0,1.2))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
cam_d=bpy.data.cameras.new('Cam'); cam=bpy.data.objects.new('Cam',cam_d)
bpy.context.collection.objects.link(cam); sc.camera=cam
views={'face':((0,0.85,1.68),(0,0,1.60),50),'front':((0,3.4,1.35),(0,0,0.95),50),
       'iso':((2.4,2.4,2.6),(0,0,0.95),50),'back':((0,-3.4,1.5),(0,0,0.95),50)}
for vn,(loc,tgt,lens) in views.items():
    cam.location=loc; cam_d.lens=lens
    cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=os.path.join(OUT,f'elyra_hair_v8_slick_preview_{vn}.png')
    bpy.ops.render.render(write_still=True)
print('RENDERS_DONE')
