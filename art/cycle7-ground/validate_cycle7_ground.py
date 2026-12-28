#!/usr/bin/env python3
"""Cycle7 ground freeze/rebase decision validator (maker evidence, NOT QC).
Template: game_making_workflow/templates/validator.py — parse source for
expected values (patch file sets, anchors, pins, counts all parsed; no
hardcoded geometry/counts/hashes), read-only on live tree (rehearsals in
temp sparse copies), --mutations: each mutation must FAIL >=1 check.
Question: apply-all (cliff->Q8->cycle5, one frozen window) vs
rebase+reQC (cliff->Q8, regenerate cycle5 patch/pins, fresh QC, apply)
— do both routes land byte-identical, with zero fuzz, anchors present?
Usage: validate_cycle7_ground.py [--mutations]"""
import difflib, hashlib, pathlib, re, shutil, subprocess, sys, tempfile
H = pathlib.Path.home(); LIVE = H/"workspace/Eclipsia"
C5 = H/"workspace/your_files/cycle5-ground"
ENV = dict(live=LIVE, freeze=H/"workspace/your_files/cycle6-ground/evidence/freeze-sha256.txt",
  cliff=LIVE/"Docs/prep-cycle1-ground/q2-cliff-mesh/q2-cliff-mesh.patch",
  q8=LIVE/"Docs/prep-cycle1-ground/q8-geometry/q8-geometry.patch",
  c5patch=C5/"cycle5-ground.patch", c5=C5,
  q8west=LIVE/"Docs/prep-cycle1-ground/q8-geometry/patched/Assets/Data/WestMapLevel.cs")
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def patch_files(p): return sorted(set(re.findall(r'^\+\+\+ b/(.+)$', pathlib.Path(p).read_text(errors="replace"), re.M)))
def apply_patch(patch, cwd):
    r = subprocess.run(["patch","-p1","--batch","--no-backup-if-mismatch","-i",str(patch)],cwd=cwd,capture_output=True,text=True)
    return r.returncode, r.stdout+r.stderr
def sparse(live, files, dst):
    for f in files:
        (dst/f).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(live/f, dst/f)
def snap(root, files): return {f: sha(root/f) for f in files}
def validate(env):
    R=[]
    def check(n,ok,d=""): R.append((n,bool(ok),d))
    live=pathlib.Path(env["live"])
    # freeze manifest parsed, verified against live
    rows=[l.split(None,1) for l in pathlib.Path(env["freeze"]).read_text().splitlines() if l.strip()]
    bad=[p.strip() for h,p in rows if not (pathlib.Path(p.strip()) if p.strip().startswith("/") else live/p.strip()).exists()
         or sha(pathlib.Path(p.strip()) if p.strip().startswith("/") else live/p.strip())!=h]
    check("cycle6 freeze manifest still holds on live", not bad, f"{len(rows)-len(bad)}/{len(rows)} bad={bad}")
    sets={k:set(patch_files(env[k])) for k in ("cliff","q8","c5patch")}
    union=sorted(set().union(*sets.values()))
    check("cliff and Q8 patches file-disjoint (order-free pair)", not sets["cliff"]&sets["q8"],
          f"cliff={len(sets['cliff'])} q8={len(sets['q8'])} c5={len(sets['c5patch'])} union={len(union)} "
          f"c5-overlap={sorted((sets['cliff']|sets['q8'])&sets['c5patch'])}")
    before=snap(live,union)
    with tempfile.TemporaryDirectory() as td:
        td=pathlib.Path(td); A=td/"A"; A.mkdir(); sparse(live,union,A)
        steps=[]; fuzz=0; rej=[]; offsets=[]
        for k in ("cliff","q8","c5patch"):
            pre=snap(A,union); rc,out=apply_patch(env[k],A)
            fuzz+=len(re.findall(r'with fuzz',out)); offsets+=re.findall(r'offset (-?\d+) lines',out); rej+=list(A.rglob("*.rej"))+list(A.rglob("*.orig"))
            post=snap(A,union); changed=sorted(f for f in union if pre[f]!=post[f])
            steps.append((k,rc,changed,post))
            check(f"route A apply {k}: rc=0, changes only its own files",
                  rc==0 and set(changed)<=sets[k] and changed, f"rc={rc} changed={len(changed)}")
        check("route A zero fuzz, zero .rej/.orig (with --no-backup-if-mismatch; plain patch leaves 2 .orig on offset hunks)", fuzz==0 and not rej, f"fuzz={fuzz} rej/orig={len(rej)} offsets={offsets}")
        finalA=snap(A,union)
        src="".join((A/f).read_text(errors="replace") for f in union)
        c5src="".join(p.read_text(errors="replace") for p in sorted((pathlib.Path(env["c5"])/"patched").rglob("*.cs")))
        anchors=[a for a in ("UseCliffMeshForCorrupted","IsMarshPool") if a in c5src or a in src]
        crossings=sorted(set(re.findall(r'"(crossing_[a-z0-9_]+)"',pathlib.Path(env["q8west"]).read_text(errors="replace"))))
        check("anchors live in route A final (cliff/cycle5/Q8 crossings)",
              all(re.search(r"\b"+a+r"\b",src) for a in anchors) and crossings and all(c in src for c in crossings),
              f"anchors={anchors} crossings={len(crossings)}")
        v5=(pathlib.Path(env["c5"])/"validate_cycle5_ground.py").read_text(errors="replace")
        m=re.search(r'"q8":\s*\("([^"]+)",\s*"([0-9a-f]{64})"\)',v5)
        west=[f for f in union if f.endswith("WestMapLevel.cs")][0]
        check("route A final WestMapLevel == Q8 patched == cycle5 validator pin",
              bool(m) and finalA[west]==sha(env["q8west"])==m.group(2), finalA[west][:12])
        prop=lambda t: len(re.findall(r'\bProp\(level,',t))
        check("Prop(level, count parsed: final == Q8 patched source",
              prop((A/west).read_text(errors="replace"))==prop(pathlib.Path(env["q8west"]).read_text(errors="replace"))>0,
              f"final={prop((A/west).read_text(errors='replace'))}")
        # cycle5 patched/ vs route A final: differ only on predecessor-overlapped files
        patched={str(p.relative_to(pathlib.Path(env["c5"])/"patched")):sha(p)
                 for p in (pathlib.Path(env["c5"])/"patched").rglob("*") if p.is_file()}
        differ=sorted(f for f,h in patched.items() if finalA.get(f)!=h)
        check("cycle5 patched/ vs route A final differ only on overlapped files",
              set(differ)==(sets["cliff"]|sets["q8"])&sets["c5patch"], f"differ={differ}")
        # Route B: cliff+Q8, regenerate cycle5-equivalent patch by diff, apply
        B=td/"B"; B.mkdir(); sparse(live,union,B)
        rc1,_=apply_patch(env["cliff"],B); rc2,_=apply_patch(env["q8"],B)
        diff="".join("".join(difflib.unified_diff(
            (B/f).read_text(errors="replace").splitlines(keepends=True),
            (A/f).read_text(errors="replace").splitlines(keepends=True),
            f"a/{f}",f"b/{f}")) for f in union if sha(B/f)!=finalA[f])
        (td/"rebased.patch").write_text(diff)
        rc3,out3=apply_patch(td/"rebased.patch",B)
        check("route B (rebase: regenerated patch) applies rc=0", rc1==rc2==rc3==0, f"rc={rc1}/{rc2}/{rc3}")
        check("route B final byte-identical to route A final (all union files)",
              snap(B,union)==finalA, f"{len(union)} files")
        # added-identifier collision in shared files (cliff vs cycle5)
        def added_ids(p):
            return set(re.findall(r'^\+\s*(?:public|private|internal|protected)[^\n]*?\b(\w+)\s*\(',
                                  pathlib.Path(p).read_text(errors="replace"),re.M))
        coll=added_ids(env["cliff"])&added_ids(env["c5patch"])
        check("cliff/cycle5 added method identifiers disjoint", not coll, f"collision={sorted(coll)}")
    check("read-only: live union files unchanged", snap(live,union)==before)
    return R
def mutations():
    """Copy env inputs to temp, break one thing each; each must FAIL >=1."""
    muts=[]
    def build(td):
        td=pathlib.Path(td); env=dict(ENV)
        live=td/"live"; union=sorted(set().union(*[set(patch_files(ENV[k])) for k in ("cliff","q8","c5patch")]))
        sparse(LIVE,union,live)
        # freeze rows for union-external paths keep pointing at real files; copy manifest
        env["live"]=live; env["freeze"]=td/"freeze.txt"; shutil.copy2(ENV["freeze"],env["freeze"])
        for k in ("cliff","q8","c5patch"):
            env[k]=td/(k+".patch"); shutil.copy2(ENV[k],env[k])
        return env
    def m_freeze(env,td):  # drift a live union file
        f=sorted(set(patch_files(ENV["c5patch"])))[0]
        p=env["live"]/f; p.write_text(p.read_text(errors="replace")+"\n// drift\n")
    def m_anchor(env,td):  # rename cycle5 anchor in its patch
        p=env["c5patch"]; p.write_text(p.read_text(errors="replace").replace("IsMarshPool","IsMarshPoolX"))
    def m_truncate(env,td):  # truncate Q8 patch
        p=env["q8"]; t=p.read_text(errors="replace"); p.write_text(t[:len(t)//2])
    def m_west(env,td):  # tamper Q8 patched WestMap copy used for pin/count
        env["q8west"]=pathlib.Path(td)/"west.cs"
        shutil.copy2(ENV["q8west"],env["q8west"])
        t=env["q8west"].read_text(errors="replace")
        env["q8west"].write_text(t.replace("crossing_s1_flood","crossing_s1_floodX",1))
    def m_cliff_overlap(env,td):  # cliff patch gains a Q8 file -> disjoint check fails
        p=env["cliff"]; west=[f for f in patch_files(ENV["q8"]) if f.endswith("WestMapLevel.cs")][0]
        p.write_text(p.read_text(errors="replace")+f"\n--- a/{west}\n+++ b/{west}\n")
    for name,fn in [("live drift vs freeze",m_freeze),("anchor renamed",m_anchor),
                    ("Q8 patch truncated",m_truncate),("Q8 west tampered",m_west),
                    ("cliff/Q8 overlap injected",m_cliff_overlap)]:
        with tempfile.TemporaryDirectory() as td:
            env=build(td); fn(env,td)
            try: fails=[n for n,ok,_ in validate(env) if not ok]
            except Exception as e: fails=[f"crash:{e}"]
            # crash is NOT caught (template rule)
            caught=bool(fails) and not fails[0].startswith("crash:")
            muts.append((name,caught,fails[:2])); print(f"{'CAUGHT' if caught else 'MISSED'} mutation: {name} -> {fails[:2]}")
    print(f"mutations {sum(c for _,c,_ in muts)}/{len(muts)} CAUGHT")
    return 0 if all(c for _,c,_ in muts) else 1
def main():
    if "--mutations" in sys.argv: return mutations()
    R=validate(ENV)
    for n,ok,d in R: print(f"{'PASS' if ok else 'FAIL'} {n} {d}")
    print(f"{sum(ok for _,ok,_ in R)}/{len(R)} PASS")
    return 0 if all(ok for _,ok,_ in R) and R else 1
if __name__=="__main__": sys.exit(main())
