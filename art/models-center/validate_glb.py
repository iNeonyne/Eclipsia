#!/usr/bin/env python3
"""Parse every GLB in manifest (+LOD1): magic, JSON chunk, nodes/meshes, COL_/specials present."""
import json, os, struct, sys
OUT=os.path.dirname(os.path.abspath(__file__))
manifest=json.load(open(os.path.join(OUT,"manifest.json")))
bad=[]
for r in manifest:
    for key in ("path","lod1_path"):
        if not r.get(key): continue
        p=os.path.join(OUT,r[key]); data=open(p,"rb").read()
        magic,ver,length=struct.unpack("<III",data[:12])
        clen,ctype=struct.unpack("<II",data[12:20])
        gltf=json.loads(data[20:20+clen])
        names=[n.get("name","") for n in gltf.get("nodes",[])]
        ok=(magic==0x46546C67 and ver==2 and length==len(data) and ctype==0x4E4F534A
            and any(n.startswith("COL_") for n in names) and len(gltf.get("meshes",[]))>=2)
        if key=="path":
            for sp in r["specials"]:
                if not any(sp in n for n in names): ok=False
        print(("OK " if ok else "BAD"),r[key],len(data),"nodes",len(names),"meshes",len(gltf.get("meshes",[])))
        if not ok: bad.append(r[key])
print("PARSE",len(manifest),"groups, bad:",bad)
sys.exit(1 if bad else 0)
