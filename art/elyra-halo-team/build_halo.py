import bpy, os, math, sys, json
from mathutils import Vector
OUT=os.path.expanduser('~/workspace/your_files/elyra-halo-team')
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
mode=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'integrated'

def srgb(hexv):
    c=[int(hexv[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4) for v in c)+(1,)

def make_mat(name,hexv,metal,rough,emis=None,estr=0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    bs=m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value=srgb(hexv)
    bs.inputs['Metallic'].default_value=metal; bs.inputs['Roughness'].default_value=rough
    if emis:
        for k in ('Emission Color','Emission'):
            if k in bs.inputs: bs.inputs[k].default_value=srgb(emis); break
        if 'Emission Strength' in bs.inputs: bs.inputs['Emission Strength'].default_value=estr
    return m

# Halo plane: centre above crown, tilted (back high, front low) + slight roll.
C=Vector((0.0,-0.035,1.698)); RX,RY=0.155,0.140
def halo_point(a,radial=0.0,lift=0.0):
    x=(RX+radial)*math.cos(a); y=(RY+radial)*math.sin(a)
    z=C.z - 0.36*y + 0.19*x + lift   # ~21deg pitch, ~13.5deg roll, screen-right dips
    return Vector((C.x+x,C.y+y,z))

def mesh_obj(name,verts,faces,material,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    me.materials.append(material)
    for p in me.polygons: p.use_smooth=smooth
    # simple UVs: u along vert index order groups not critical (geometry-first, texture pass later)
    uv=me.uv_layers.new(name='UVMap')
    for loop in me.loops: uv.data[loop.index].uv=(0,0)
    return o

def ribbon_arc(name,a0,a1,mat,steps,width=0.030,thick=0.0080):
    """Flat ribbon band with chamfered edges and tapered notched ends.
    Cross-section (radial, lift): 8 points chamfered rectangle."""
    verts=[];faces=[]
    hw=width/2; ht=thick/2; ch=0.0022
    section=[(-hw+ch,ht),(hw-ch,ht),(hw,ht-ch),(hw,-ht+ch),(hw-ch,-ht),(-hw+ch,-ht),(-hw,-ht+ch),(-hw,ht-ch)]
    for i in range(steps+1):
        t=i/steps; a=a0+(a1-a0)*t
        # taper ends to 52% width, slight swell mid-arc
        end=min(t,1-t); taper=0.52+0.48*min(1,end/0.10)
        swell=1+0.06*math.sin(t*math.pi)
        for (r,l) in section:
            verts.append(halo_point(a,r*taper*swell,l))
    S=len(section)
    for i in range(steps):
        for j in range(S):
            a=i*S+j; b=i*S+(j+1)%S; faces.append((a,b,b+S,a+S))
    # end caps (fan)
    faces.append(tuple(reversed(range(S))))
    base=steps*S; faces.append(tuple(base+j for j in range(S)))
    return mesh_obj(name,verts,faces,mat,False)

def glyph(name,a,kind,mat_dark,mat_glow,lift=0.0042,scale=1.0):
    """Recessed-look runic slot: dark inset plate + warm emissive core, sitting in ribbon top.
    kind: diamond / bar / triangle / dot-pair. Flat in halo plane."""
    cen=halo_point(a,0,lift)
    # local axes: tangent + radial (projected, normalised)
    tan=(halo_point(a+0.01)-halo_point(a-0.01)).normalized()
    rad=(halo_point(a,0.01)-halo_point(a,-0.01)).normalized()
    def P(u,v,l=0): return cen+tan*(u*scale)+rad*(v*scale)+Vector((0,0,l))
    shapes={
      'diamond':[(0.011,0),(0,0.0062),(-0.011,0),(0,-0.0062)],
      'bar':[(0.012,0.0038),(0.012,-0.0038),(-0.012,-0.0038),(-0.012,0.0038)],
      'tri':[(0.010,0),(-0.008,0.006),(-0.008,-0.006)],
      'notch':[(0.009,0.005),(0.003,-0.001),(-0.003,0.005),(-0.009,-0.005),(-0.003,0.001),(0.003,-0.005)],
    }
    pts=shapes[kind]; thick=0.0016
    verts=[P(u,v,0) for u,v in pts]+[P(u,v,thick) for u,v in pts]
    n=len(pts); faces=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    for j in range(n):
        k=(j+1)%n; faces.append((j,k,k+n,j+n))
    dark=mesh_obj(name+'_Recess',verts,faces,mat_dark,False)
    # emissive core, smaller, on top
    core=[(u*0.62,v*0.62) for u,v in pts]
    verts2=[P(u,v,thick) for u,v in core]+[P(u,v,thick+0.0012) for u,v in core]
    faces2=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    for j in range(n):
        k=(j+1)%n; faces2.append((j,k,k+n,j+n))
    glow=mesh_obj(name+'_RuneGlow',verts2,faces2,mat_glow,False)
    return [dark,glow]

def build_halo(detail='dialogue'):
    gold=make_mat('Elyra_HaloGold','C9973F',0.75,0.38,'FF9A3C',0.35)
    gold_dark=make_mat('Elyra_HaloGoldDark','6E5220',0.85,0.42)
    recess=make_mat('Elyra_HaloRecess','6B4A1F',0.5,0.55)
    glow=make_mat('Elyra_HaloRuneGlow','FFB84D',0.0,0.4,'FF9A3C',1.6)
    objs=[]
    # 4 main broken arcs + 1 small fragment, gaps like concept (incomplete circle)
    arcs=[(32,148),(160,230),(243,301),(314,372)]  # deg; 372=12
    steps=26 if detail=='dialogue' else 16
    for i,(d0,d1) in enumerate(arcs):
        s=max(10,int(steps*(d1-d0)/116))
        objs.append(ribbon_arc(f'Elyra_HaloArc_{i}',math.radians(d0),math.radians(d1),gold,s))
        # raised edge rails: thin darker-gold lines near both ribbon edges (engraved border read)
        for side,rad in ((('In',-0.0098),('Out',0.0098)) if detail=='dialogue' else ()):
            # thin ribbon strip following arc
            verts=[];faces=[];st=s
            for k in range(st+1):
                t=k/st;a=math.radians(d0+(d1-d0)*t)
                end=min(t,1-t); taper=0.52+0.48*min(1,end/0.10)
                verts.append(halo_point(a,(rad-0.0011)*taper,0.0040)); verts.append(halo_point(a,(rad+0.0011)*taper,0.0040))
            for k in range(st): faces.append((2*k,2*k+1,2*k+3,2*k+2))
            objs.append(mesh_obj(f'Elyra_HaloRail_{i}{side}',verts,faces,gold_dark,False))
    # small floating diamond fragment inside ring (concept detail inset)
    objs+=glyph('Elyra_HaloFragment',math.radians(112),'diamond',gold,gold,lift=-0.004,scale=1.5)
    # runic glyphs along arcs
    kinds=['diamond','bar','tri','notch']
    glyph_angles=[]
    for d0,d1 in arcs:
        n=max(3,int((d1-d0)/16)) if detail=='dialogue' else max(2,int((d1-d0)/28))
        for k in range(n):
            glyph_angles.append(d0+(d1-d0)*(k+0.5)/n)
    for i,deg in enumerate(glyph_angles if detail=='dialogue' else []):
        objs+=glyph(f'Elyra_HaloGlyph_{i:02d}',math.radians(deg),kinds[i%4],recess,glow)
    # merge by material -> 4 draw calls (gold / dark rails / recess / glow)
    merged=[]
    groups={m:[o for o in objs if o.data.materials and o.data.materials[0].name==m] for m in ('Elyra_HaloGold','Elyra_HaloGoldDark','Elyra_HaloRecess','Elyra_HaloRuneGlow')}
    for matname,group in groups.items():
        if not group: continue
        bpy.ops.object.select_all(action='DESELECT')
        for o in group: o.select_set(True)
        bpy.context.view_layer.objects.active=group[0]
        if len(group)>1: bpy.ops.object.join()
        o=bpy.context.view_layer.objects.active; o.name='Elyra_Halo_'+matname.replace('Elyra_Halo','')
        merged.append(o)
    return merged

def tri_count(objs):
    dg=bpy.context.evaluated_depsgraph_get(); t=0
    for o in objs:
        if o.type=='MESH':
            eo=o.evaluated_get(dg); me=eo.to_mesh(); me.calc_loop_triangles(); t+=len(me.loop_triangles); eo.to_mesh_clear()
    return t

if mode=='standalone':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for detail in ('dialogue','gameplay'):
        for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
        objs=build_halo(detail)
        # recentre to origin for reuse as prop
        for o in objs:
            for v in o.data.vertices: v.co-=C
            o.data.update()
        bpy.ops.object.select_all(action='SELECT')
        bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,f'elyra_halo_{detail}.glb'),export_format='GLB',use_selection=True)
        print('HALO_STANDALONE',detail,'objs',len(objs),'tris',tri_count(objs))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'elyra_halo_standalone.blend'))
else:
    bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v5_shape.blend'))
    arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
    removed=[o.name for o in bpy.data.objects if o.name.startswith('Elyra_Halo')]
    for o in list(bpy.data.objects):
        if o.name.startswith('Elyra_Halo'): bpy.data.objects.remove(o,do_unlink=True)
    objs=build_halo('dialogue')
    for o in objs:
        vg=o.vertex_groups.new(name='J_Bip_C_Head'); vg.add(list(range(len(o.data.vertices))),1.0,'REPLACE')
        mod=o.modifiers.new('Armature','ARMATURE'); mod.object=arm; o.parent=arm
    if 'idle' in bpy.data.actions: arm.animation_data.action=bpy.data.actions['idle']
    bpy.context.scene.frame_set(1)
    for img in bpy.data.images:
        try: img.pack()
        except Exception: pass
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'elyra_v5_halo.blend'))
    print('HALO_INTEGRATED removed',removed,'new_objs',len(objs),'halo_tris',tri_count(objs))
print('HALO_BUILD_DONE',mode)
