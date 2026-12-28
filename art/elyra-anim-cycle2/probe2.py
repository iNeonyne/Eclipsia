import bpy
from collections import defaultdict
for name in ['Elyra_Cloak_L','Elyra_Cloak_R','Elyra_ScarfTail_L','Elyra_ScarfTail_R','Elyra_ScarfBackRibbon','Hair001']:
    o=bpy.data.objects[name]; vs=[o.matrix_world@v.co for v in o.data.vertices]
    print(name, "n",len(vs), "x",round(min(v.x for v in vs),3),round(max(v.x for v in vs),3),
          "y",round(min(v.y for v in vs),3),round(max(v.y for v in vs),3),
          "z",round(min(v.z for v in vs),3),round(max(v.z for v in vs),3))
    # weight by z band
    bands=defaultdict(lambda: defaultdict(float)); cnt=defaultdict(int)
    gn={g.index:g.name for g in o.vertex_groups}
    for v,wv in zip(vs,o.data.vertices):
        b=round(v.z*5)/5; cnt[b]+=1
        for g in wv.groups: bands[b][gn[g.group]]+=g.weight
    for b in sorted(bands,reverse=True):
        print("  z~",b,"n",cnt[b],{k:round(v/cnt[b],2) for k,v in bands[b].items() if v/cnt[b]>0.02})
arm=bpy.data.objects['Armature']
hair=[b for b in arm.data.bones if b.name.startswith('HairJoint')]
print("hair bones",len(hair),"roots",sum(1 for b in hair if not b.parent.name.startswith('HairJoint')))
print("sec bones",[b.name for b in arm.data.bones if b.name.startswith('J_Sec')])
# fcurves structure blender5
act=bpy.data.actions['run_loop']
print("action layers",len(act.layers))
for L in act.layers:
    for s in L.strips:
        print(" strip",s.type, dir(s)[:20])
        cb=getattr(s,'channelbag',None) or (s.channelbags[0] if getattr(s,'channelbags',None) else None)
        print("  channelbag",cb, len(cb.fcurves) if cb else None)
        if cb:
            for fc in list(cb.fcurves)[:5]: print("   fc",fc.data_path,fc.array_index,len(fc.keyframe_points),[(round(k.co.x,1),round(k.co.y,3)) for k in fc.keyframe_points])
