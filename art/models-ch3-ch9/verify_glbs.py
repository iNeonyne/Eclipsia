#!/usr/bin/env python3
"""Parse every manifest GLB: magic, JSON chunk, node/mesh names, tri count
(indices/3, COL_ excluded) vs manifest tris. Exit 1 on any mismatch."""
import json, os, struct, sys
OUT = os.path.dirname(os.path.abspath(__file__))
manifest = json.load(open(os.path.join(OUT, "manifest.json")))
bad = []
for e in manifest:
    path = os.path.join(OUT, e["path"])
    data = open(path, "rb").read()
    magic, ver, length = struct.unpack("<III", data[:12])
    clen, ctype = struct.unpack("<II", data[12:20])
    gltf = json.loads(data[20:20+clen])
    tris = 0; cols = 0
    for node in gltf.get("nodes", []):
        if "mesh" not in node: continue
        name = node.get("name", "")
        for prim in gltf["meshes"][node["mesh"]]["primitives"]:
            n = gltf["accessors"][prim["indices"]]["count"] // 3
            if name.startswith("COL_"): cols += n
            else: tris += n
    ok = magic == 0x46546C67 and length == len(data) and tris == e["tris"] and cols > 0
    print(("PASS" if ok else "FAIL"), e["id"], "glb_tris", tris, "manifest", e["tris"], "col_tris", cols)
    if not ok: bad.append(e["id"])
print("TOTAL", len(manifest), "bad", bad)
sys.exit(1 if bad else 0)
