#!/usr/bin/env python3
"""Cycle6 ground gate-state validator (maker evidence, NOT QC).

Template: game_making_workflow/templates/validator.py — parse source
for expected values (no hardcoded geometry/counts/hashes: file sets,
anchors, pins and stamps are parsed from the packs/docs/live tree),
read-only (all applies happen in a temp rehearsal tree; live tree is
only read / patch --dry-run), mutation self-test via --mutations
(each mutation must make >=1 check FAIL or this validator is blind).

It answers one question: where is the integration sequence
Q0 freeze -> Q2 cliff-mesh -> Q8 geometry -> cycle5 pack, and is the
order still executable? It does NOT pass Q-2/Q-8/Gate 1A.
Usage: validate_cycle6_ground.py [--mutations]
"""
import hashlib, json, pathlib, re, shutil, subprocess, sys, tempfile

HOME = pathlib.Path.home()
LIVE = HOME / "workspace/Eclipsia"
C5 = HOME / "workspace/your_files/cycle5-ground"
CLIFF = LIVE / "Docs/prep-cycle1-ground/q2-cliff-mesh"
Q8 = LIVE / "Docs/prep-cycle1-ground/q8-geometry"
DOC06 = HOME / ("workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff"
                "/docs/06_ROADMAP_AND_ACCEPTANCE.md")
BASELINE = LIVE / "Docs/GATE1A-FROZEN-BASELINE.json"

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def relset(root):
    return sorted(str(p.relative_to(root)) for p in pathlib.Path(root).rglob("*") if p.is_file())
def dry_run(patch, cwd):
    r = subprocess.run(["patch", "-p1", "--dry-run", "-i", str(patch)],
                       cwd=cwd, capture_output=True, text=True)
    return r.returncode == 0

def validate(live, c5, cliff, q8, doc06, baseline):
    """Returns list of (name, ok, detail). All expected values parsed."""
    R = []
    def check(name, ok, detail=""): R.append((name, bool(ok), detail))
    live, c5, cliff, q8 = map(pathlib.Path, (live, c5, cliff, q8))

    # File set parsed from cycle5 copy/ tree, never hardcoded.
    files = relset(c5 / "copy")
    check("cycle5 copy/ file set == patched/ file set",
          files == relset(c5 / "patched") and len(files) > 0, f"{len(files)} files")
    drift = [f for f in files if not (live / f).exists()
             or sha(live / f) != sha(c5 / "copy" / f)]
    integrated_c5 = [f for f in files if (live / f).exists()
                     and sha(live / f) == sha(c5 / "patched" / f)]

    # Anchors parsed from each pack's patched sources.
    cliff_src = "".join(p.read_text(errors="replace")
                        for p in sorted((cliff / "patched").glob("*.cs")))
    cliff_anchor = "UseCliffMeshForCorrupted" if re.search(r"\bUseCliffMeshForCorrupted\b", cliff_src) else ""
    q8_west_patched = (q8 / "patched/Assets/Data/WestMapLevel.cs").read_text(errors="replace")
    crossing = sorted(set(re.findall(r'"(crossing_[a-z0-9_]+)"', q8_west_patched)))
    c5_patched_src = "".join((c5 / "patched" / f).read_text(errors="replace") for f in files)
    c5_anchor = "IsMarshPool" if re.search(r"\bIsMarshPool\b", c5_patched_src) else ""
    check("anchors parse from pack sources (cliff/Q8 crossings/cycle5)",
          bool(cliff_anchor and crossing and c5_anchor),
          f"cliff={cliff_anchor} crossings={len(crossing)} c5={c5_anchor}")

    live_src = "".join((live / f).read_text(errors="replace")
                       for f in files if (live / f).exists())
    live_west = (live / "Assets/Data/WestMapLevel.cs").read_text(errors="replace") \
        if (live / "Assets/Data/WestMapLevel.cs").exists() else ""
    cliff_live = bool(cliff_anchor) and bool(re.search(r"\b"+cliff_anchor+r"\b", live_src))
    q8_live = bool(crossing) and all(c in live_west for c in crossing)
    c5_live = bool(c5_anchor) and bool(re.search(r"\b"+c5_anchor+r"\b", live_src))
    check("pre-integration base intact (copy/ == live) or cycle5 already integrated",
          not drift or c5_live, f"drift={drift}")
    check("integration state is order-consistent (no later step live without earlier)",
          not (c5_live and not (cliff_live and q8_live)) and not (q8_live and not cliff_live),
          f"cliff_live={cliff_live} q8_live={q8_live} cycle5_live={c5_live} "
          f"copy_drift={drift} patched_equal_live={integrated_c5}")

    # Cycle5 validator's Q-8 pin, parsed from its source, vs actual Q8 patched file.
    v5 = (c5 / "validate_cycle5_ground.py").read_text(errors="replace")
    m = re.search(r'"q8":\s*\("([^"]+)",\s*"([0-9a-f]{64})"\)', v5)
    check("cycle5 validator Q-8 pin parses and matches Q8 patched WestMapLevel",
          bool(m) and sha(live / m.group(1)) == m.group(2),
          m.group(2)[:12] if m else "pin not found")

    # Q-0 stamp + board state parsed from docs, not asserted from memory.
    base = json.loads(pathlib.Path(baseline).read_text())
    doc = pathlib.Path(doc06).read_text(errors="replace")
    q0 = re.search(r"Q-0 done \(`([0-9a-f]+)`\)", doc)
    check("Q-0 baseline stamp file parses (stamp/file_count/generated_utc)",
          bool(base.get("stamp") and base.get("file_count") and base.get("generated_utc")),
          f"stamp={base.get('stamp')} files={base.get('file_count')} at={base.get('generated_utc')}")
    check("doc06 board state parses (Q-0 id, Q-1, Gate 1A, strictly-final)",
          bool(q0) and "Q-1 RED" in doc and "Gate 1A 0/2" in doc
          and "strictly-final 10" in doc,
          f"Q0={q0.group(1) if q0 else '?'} Q1_RED={'Q-1 RED' in doc}")

    # Each patch dry-runs against live OR its step is already integrated.
    for name, patch, done in (("cliff-mesh", cliff / "q2-cliff-mesh.patch", cliff_live),
                              ("q8-geometry", q8 / "q8-geometry.patch", q8_live),
                              ("cycle5-ground", c5 / "cycle5-ground.patch", c5_live)):
        check(f"{name} patch dry-run vs live (or already integrated)",
              done or dry_run(patch, live), f"integrated={done}")

    # Full sequence rehearsal in temp: union of files the 3 patches touch,
    # parsed from patch headers; apply in order; anchors must land.
    patches = [cliff / "q2-cliff-mesh.patch", q8 / "q8-geometry.patch",
               c5 / "cycle5-ground.patch"]
    touched = sorted({ln[6:] for p in patches
                      for ln in p.read_text(errors="replace").splitlines()
                      if ln.startswith("+++ b/") or ln.startswith("+++ ")})
    touched = [t[2:] if t.startswith("b/") else t for t in touched]
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        missing = []
        for t in touched:
            if (live / t).exists():
                (td / t).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(live / t, td / t)
            else:
                missing.append(t)
        rcs = []
        for p in patches:
            r = subprocess.run(["patch", "-p1", "--silent", "-i", str(p)],
                               cwd=td, capture_output=True, text=True)
            rcs.append(r.returncode)
        rehearsed = "".join((td / t).read_text(errors="replace")
                            for t in touched if (td / t).exists())
        check("sequence rehearsal cliff->Q8->cycle5 applies in temp tree",
              not missing and rcs == [0, 0, 0], f"rcs={rcs} missing={missing}")
        check("rehearsal result contains all three packs' anchors",
              bool(re.search(r"\b"+cliff_anchor+r"\b", rehearsed)) and bool(re.search(r"\b"+c5_anchor+r"\b", rehearsed))
              and all(c in rehearsed for c in crossing),
              f"crossings={len(crossing)}")
    return R

def snapshot():
    targets = [LIVE / f for f in relset(C5 / "copy")] + [
        LIVE / "Assets/Data/WestMapLevel.cs", BASELINE, DOC06]
    return {str(p): sha(p) for p in targets if p.exists()}

def main():
    if "--mutations" in sys.argv:
        return mutations()
    before = snapshot()
    results = validate(LIVE, C5, CLIFF, Q8, DOC06, BASELINE)
    results.append(("validator read-only over live targets/docs",
                    snapshot() == before, ""))
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'} {name} [{detail}]")
    n = sum(ok for _, ok, _ in results)
    print(f"{n}/{len(results)} PASS")
    print("NOT RUN: Unity compile, in-engine self-tests, QC walk/phone/"
          "grayscale, uncoached probe, device proof")
    return 0 if n == len(results) else 1

def mutations():
    """Copy minimal inputs to temp, mutate one thing, require >=1 FAIL."""
    files = relset(C5 / "copy")
    union = sorted(set(files) | {"Assets/Data/WestMapLevel.cs",
        "Assets/Data/TiledWestMap.cs", "Assets/Data/WestMapSelfTests.cs",
        "Assets/Data/VisualKeySelfTests.cs",
        "Assets/Gameplay/Enemies/WestEncounterPlacement.cs",
        "Assets/Gameplay/Enemies/EnemySelfTests.cs",
        "Assets/Gameplay/Combat/SaveLosSelfTests.cs", "Tools/validate_west_map.py"})
    def build(td):
        live, c5 = td / "live", td / "c5"
        for t in union:
            (live / t).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(LIVE / t, live / t)
        shutil.copytree(C5 / "copy", c5 / "copy")
        shutil.copytree(C5 / "patched", c5 / "patched")
        for f in ("validate_cycle5_ground.py", "cycle5-ground.patch"):
            shutil.copy2(C5 / f, c5 / f)
        cliff, q8 = td / "cliff", td / "q8"
        shutil.copytree(CLIFF / "patched", cliff / "patched")
        shutil.copy2(CLIFF / "q2-cliff-mesh.patch", cliff / "q2-cliff-mesh.patch")
        (q8 / "patched/Assets/Data").mkdir(parents=True)
        shutil.copy2(Q8 / "patched/Assets/Data/WestMapLevel.cs",
                     q8 / "patched/Assets/Data/WestMapLevel.cs")
        shutil.copy2(Q8 / "q8-geometry.patch", q8 / "q8-geometry.patch")
        # pin path in cycle5 validator resolves under live/ in validate()
        pin_dst = live / "Docs/prep-cycle1-ground/q8-geometry/patched/Assets/Data"
        pin_dst.mkdir(parents=True)
        shutil.copy2(Q8 / "patched/Assets/Data/WestMapLevel.cs",
                     pin_dst / "WestMapLevel.cs")
        doc, base = td / "doc06.md", td / "baseline.json"
        shutil.copy2(DOC06, doc); shutil.copy2(BASELINE, base)
        return live, c5, cliff, q8, doc, base
    def edit(p, old, new):
        t = pathlib.Path(p).read_text(); assert old in t, (p, old)
        pathlib.Path(p).write_text(t.replace(old, new, 1))
    muts = [
        ("live GroundField drifted from cycle5 copy/",
         lambda a: edit(a[0] / "Assets/Data/GroundField.cs", "namespace", "namespace /*mut*/")
         if "namespace" in (a[0] / "Assets/Data/GroundField.cs").read_text()
         else edit(a[0] / "Assets/Data/GroundField.cs", "using", "//mut\nusing")),
        ("cycle5 anchor removed from patched source",
         lambda a: [(a[1] / "patched" / f).write_text(
                        (a[1] / "patched" / f).read_text().replace("IsMarshPool", "IsMarshPoolMut"))
                    for f in files if "IsMarshPool" in (a[1] / "patched" / f).read_text()]),
        ("Q8 crossing id renamed in patched WestMapLevel",
         lambda a: edit(a[3] / "patched/Assets/Data/WestMapLevel.cs",
                        "crossing_e1_cordon", "crossing_e1_cordon_mut")),
        ("doc06 Q-1 RED flipped to GREEN",
         lambda a: a[4].write_text(a[4].read_text().replace("Q-1 RED", "Q-1 GREEN"))),
        ("baseline stamp blanked",
         lambda a: edit(a[5], json.loads(a[5].read_text())["stamp"], "")),
        ("cliff patch corrupted",
         lambda a: (a[2] / "q2-cliff-mesh.patch").write_text(
             (a[2] / "q2-cliff-mesh.patch").read_text().replace(
                 "UseCliffMeshForCorrupted", "UseCliffMeshForCorruptedMut"))),
    ]
    caught = 0
    with tempfile.TemporaryDirectory() as td:
        base_args = build(pathlib.Path(td) / "base")
        base = validate(*base_args)
        print(f"baseline {'PASS' if all(ok for _, ok, _ in base) else 'FAIL'} "
              f"{sum(ok for _, ok, _ in base)}/{len(base)}")
        for i, (name, fn) in enumerate(muts):
            args = build(pathlib.Path(td) / f"m{i}")
            fn(args)
            res = validate(*args)
            fails = [n for n, ok, _ in res if not ok]
            ok = bool(fails)
            caught += ok
            print(f"{'CAUGHT' if ok else 'BLIND'} {name} -> {fails[:2]}")
    print(f"MUTATIONS CAUGHT {caught}/{len(muts)}")
    return 0 if caught == len(muts) else 1

if __name__ == "__main__":
    sys.exit(main())
