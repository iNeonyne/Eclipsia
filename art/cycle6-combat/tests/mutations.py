#!/usr/bin/env python3
"""Mutation check: each break must turn test_cycle6.py RED."""
import json, os, shutil, subprocess, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,"..","copy"); SPEC=os.path.join(HERE,"..","spec")
MUTS=[
 ("parity-revert","copy","Assets/Core/Combat/TelegraphVolume.cs",
  "((x + (y >> 1)) & 1) == 1","((x + y) & 1) == 1"),
 ("signature-hue-coral","copy","Assets/Core/Combat/TelegraphVolume.cs",
  "SignatureFillG = 0.22f","SignatureFillG = 0.44f"),
 ("signature-view-always-coral","copy","Assets/Presentation/TelegraphView.cs",
  "? SignatureFillColor : FillColor","? FillColor : FillColor"),
 ("signature-selftest-pin-removed","copy",
  "Assets/Core/Combat/TelegraphVolumeSelfTests.cs",
  '"signature fill hue does not separate "','hue: '),
 ("dark-scale-1.0","copy","Assets/Core/Combat/TelegraphVolume.cs",
  "FillDarkCellScale = 0.20f","FillDarkCellScale = 1.0f"),
 ("pool-cs-ult-wing-removed","copy","Assets/Core/Combat/ShardPool.cs",
  '{ "wing_near", R(1, 0, 0) },\n                    { "wing_far", R(1, 0, 0) }',
  '{ "wing_near", R(0, 0, 0) },\n                    { "wing_far", R(0, 0, 0) }'),
 ("pool-json-dual-orbit-extra","spec","shard-pool.json",
  '"orbit":[2,1,1]},"id"','"orbit":[2,1,1]},"id"'),  # replaced below
]
bad=0
for name,kind,rel,old,new in MUTS:
    with tempfile.TemporaryDirectory() as td:
        dst=os.path.join(td,"copy"); shutil.copytree(SRC,dst)
        spc=os.path.join(td,"spec"); shutil.copytree(SPEC,spc)
        if name=="pool-json-dual-orbit-extra":
            p=os.path.join(spc,"shard-pool.json"); d=json.load(open(p))
            for s in d["states"]:
                if s["id"]=="dual_rest": s["roles"]["orbit"]=[3,1,1]
            json.dump(d,open(p,"w"))
        else:
            base=dst if kind=="copy" else spc
            p=os.path.join(base,rel); s=open(p).read()
            assert old in s,(name,old)
            open(p,"w").write(s.replace(old,new,1))
        env=dict(os.environ,ECLIPSIA_ROOT=dst,ECLIPSIA_SPEC=spc)
        r=subprocess.run(["python3",os.path.join(HERE,"test_cycle6.py")],
                         capture_output=True,text=True,env=env)
        fails=[l for l in r.stdout.splitlines() if l.startswith("FAIL")]
        print(name,"exit",r.returncode,"RED" if r.returncode else "GREEN-BAD",fails[:3])
        bad+=0 if r.returncode else 1
raise SystemExit(1 if bad else 0)
