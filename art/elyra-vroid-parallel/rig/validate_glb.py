import json,struct,sys,os
p=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'elyra_base_rig_candidate.glb')
d=open(p,'rb').read(); clen=struct.unpack('<I',d[12:16])[0]; g=json.loads(d[20:20+clen])
print(p, len(d))
print("nodes",len(g['nodes']),[n.get('name') for n in g['nodes']])
print("skins",[len(s['joints']) for s in g.get('skins',[])])
print("meshes",[(m.get('name'),len(m['primitives']),[len(pr.get('targets',[])) for pr in m['primitives']],m.get('extras')) for m in g['meshes']])
print("materials",len(g.get('materials',[])),"images",len(g.get('images',[])))
for a in g.get('animations',[]):
    chans=a['channels']; targets={}
    for c in chans: targets[g['nodes'][c['target']['node']].get('name')]=targets.get(g['nodes'][c['target']['node']].get('name'),0)+1
    times=[g['accessors'][s['input']].get('max') for s in a['samplers']]
    print("anim",a.get('name'),"channels",len(chans),"samplers",len(a['samplers']),"maxTime",max(t[0] for t in times if t),"targets",targets)
