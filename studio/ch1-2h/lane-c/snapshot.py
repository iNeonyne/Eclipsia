#!/usr/bin/env python3
"""Tree snapshot: sha256+mtime for game source (excl .godot cache). Usage: snapshot.py out.json | diff a.json b.json"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path.home()/"workspace/Eclipsia-Godot"
DIRS = ["scripts","scenes","data","tests","tools","docs"]
def snap():
    out={}
    for d in DIRS:
        for p in sorted((ROOT/d).rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                out[str(p.relative_to(ROOT))]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest()[:16],"mtime":int(p.stat().st_mtime),"size":p.stat().st_size}
    for f in ["project.godot","export_presets.cfg"]:
        p=ROOT/f
        if p.exists(): out[f]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest()[:16],"mtime":int(p.stat().st_mtime),"size":p.stat().st_size}
    return out
if sys.argv[1]=="diff":
    a=json.loads(pathlib.Path(sys.argv[2]).read_text()); b=json.loads(pathlib.Path(sys.argv[3]).read_text())
    changed=[k for k in a if k in b and a[k]["sha256"]!=b[k]["sha256"]]
    added=[k for k in b if k not in a]; removed=[k for k in a if k not in b]
    print(f"SNAPSHOT files_before={len(a)} files_after={len(b)} changed={len(changed)} added={len(added)} removed={len(removed)}")
    for k in changed: print("CHANGED",k)
    for k in added: print("ADDED",k)
    for k in removed: print("REMOVED",k)
    print("MOVING_TREE", "YES" if (changed or added or removed) else "NO")
else:
    s=snap(); pathlib.Path(sys.argv[1]).write_text(json.dumps(s,indent=1,sort_keys=True))
    tree=hashlib.sha256(json.dumps({k:v["sha256"] for k,v in s.items()},sort_keys=True).encode()).hexdigest()[:16]
    print(f"SNAPSHOT {sys.argv[1]} files={len(s)} tree_hash={tree}")
