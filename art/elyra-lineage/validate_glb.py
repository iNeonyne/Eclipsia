import json,struct,sys,os
for path in sys.argv[1:]:
    d=open(path,'rb').read(); assert d[:4]==b'glTF'
    ln=struct.unpack('<I',d[12:16])[0]; g=json.loads(d[20:20+ln])
    tris=0; surfaces=0
    for m in g.get('meshes',[]):
        for p in m['primitives']:
            surfaces+=1
            idx=p.get('indices')
            tris+=(g['accessors'][idx]['count']//3) if idx is not None else g['accessors'][p['attributes']['POSITION']]['count']//3
    nodes=g.get('nodes',[])
    shards=[n.get('name') for n in nodes if str(n.get('name','')).startswith('shard_')]
    skins=g.get('skins',[])
    print(os.path.basename(path), 'bytes',len(d),'tris',tris,'meshes',len(g.get('meshes',[])),
          'surfaces',surfaces,'mats',len(g.get('materials',[])),[m.get('name') for m in g.get('materials',[])],
          'images',len(g.get('images',[])),'skins',len(skins),
          'joints',[len(s['joints']) for s in skins],'shards',len(shards),
          'anims',[(a.get('name'),len(a['channels'])) for a in g.get('animations',[])],
          'morph_meshes',sum(1 for m in g.get('meshes',[]) if any('targets' in p for p in m['primitives'])))
