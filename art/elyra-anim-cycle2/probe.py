import bpy, re
arm=bpy.data.objects['Armature']
print("ACTIONS", [(a.name, tuple(a.frame_range), dict(a.items())) for a in bpy.data.actions])
print("BONES", len(arm.data.bones))
for b in arm.data.bones:
    print("BONE", b.name, "parent=", b.parent.name if b.parent else None, "head=", tuple(round(x,3) for x in b.head_local), "tail=", tuple(round(x,3) for x in b.tail_local))
print("OBJECTS")
for o in bpy.data.objects:
    print("OBJ", o.name, o.type, "parent=", o.parent.name if o.parent else None, "loc=", tuple(round(x,3) for x in o.location), "mods=", [m.type for m in o.modifiers] if hasattr(o,'modifiers') else [])
    if o.type=='MESH':
        print("  VG", [g.name for g in o.vertex_groups])
        print("  verts", len(o.data.vertices), "mats", [m.name if m else None for m in o.data.materials])
# death min z evaluated
dg=bpy.context.evaluated_depsgraph_get()
for clip,frames in [('idle',[1]),('death',[12,22,30,36]),('sanctuary_kneel',[28,40]),('run_loop',[1,5,9]),('dash',[4,9,15])]:
    act=bpy.data.actions[clip]; arm.animation_data.action=act
    if act.slots: arm.animation_data.action_slot=act.slots[0]
    for f in frames:
        bpy.context.scene.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
        mins=[]
        for o in bpy.data.objects:
            if o.type!='MESH' or o.hide_render: continue
            if 'shard' in o.name.lower() or 'crystal' in o.name.lower(): continue
            eo=o.evaluated_get(dg); me=eo.to_mesh()
            if me.vertices:
                z=min((eo.matrix_world@v.co).z for v in me.vertices)
                mins.append((round(z,4),o.name))
            eo.to_mesh_clear()
        mins.sort(); print("MINZ",clip,f,mins[:6])
