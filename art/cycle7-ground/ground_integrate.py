#!/usr/bin/env python3
"""Cycle7 ground integration prep — executable, fail-closed, maker only.

Modes:
  check      read-only: live stamp vs cycle6 freeze, anchors, dry-runs
  rehearse   temp tree only: cliff -> Q8 -> rebase cycle5 -> apply rebased
             -> anchor/count proof. Never touches live.
  rebase     --root <integrated cliff+Q8 tree> --out <new dir>:
             derive rebased cycle5 pack (copy/=root 5 files,
             patched/=copy+cycle5 patch, REBASE-MANIFEST.json with
             parsed counts/hashes/diff budgets). Refuses existing out / out-inside-root /
             cycle5 already in root. Root read-only.
  apply-live COORDINATOR ONLY. Refuses unless --freeze-file contains
             every cycle6 stamp hash AND --coordinator-ack given.
             Default = ruled Route A apply-all (README B3 ruling);
             --stop-after-q8 = Route B rebase-first alternative.
             This maker did NOT run apply-live (no freeze confirmation).
NOT RUN != PASS: compile/self-tests/walk/phone/device never claimed.
"""
import argparse, difflib, hashlib, json, pathlib, re, shutil, subprocess, sys, tempfile

HOME = pathlib.Path.home()
LIVE = HOME / "workspace/Eclipsia"
C5 = HOME / "workspace/your_files/cycle5-ground"
CLIFF_PATCH = LIVE / "Docs/prep-cycle1-ground/q2-cliff-mesh/q2-cliff-mesh.patch"
Q8_PATCH = LIVE / "Docs/prep-cycle1-ground/q8-geometry/q8-geometry.patch"
C5_PATCH = C5 / "cycle5-ground.patch"
STAMP_FILE = HOME / "workspace/your_files/cycle6-ground/evidence/freeze-sha256.txt"
FILES5 = ["Assets/Data/GroundField.cs", "Assets/Data/GroundFieldSelfTests.cs",
          "Assets/Data/VisualKeyMap.cs", "Assets/Gameplay/GreyboxLevelBuilder.cs",
          "Assets/Gameplay/ProductionArt.cs"]
# union of the three patches' targets (parsed again at runtime, asserted)
def patch_targets(p):
    return sorted(set(re.findall(r"^\+\+\+ b/(.+)$", p.read_text(), re.M)))
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()
def apply_patch(root, patch, dry=False):
    cmd = ["patch", "-p1", "--forward", "--no-backup-if-mismatch"] + (["--dry-run"] if dry else []) + ["-i", str(patch)]
    return run(cmd, root)
def stamp():
    out = {}
    for line in STAMP_FILE.read_text().splitlines():
        h, _, rel = line.partition("  ")
        if len(h) == 64 and rel and not rel.startswith("/"):
            out[rel.strip()] = h
    return out
def anchors(root):
    def has(rel, s):
        f = root / rel
        return f.exists() and s in f.read_text(errors="ignore")
    west = (root / "Assets/Data/WestMapLevel.cs")
    wt = west.read_text(errors="ignore") if west.exists() else ""
    return {
        "cliff": has("Assets/Data/GroundField.cs", "UseCliffMeshForCorrupted"),
        "q8_crossings": sorted(set(re.findall(r'"(crossing_[a-z0-9_]+)"', wt))),
        "q8_generic_edge": len(re.findall(r'"west_edge_[a-z]_\d+"', wt)),
        "cycle5": has("Assets/Gameplay/GreyboxLevelBuilder.cs", "IsMarshPool"),
    }
def parse_west(root):
    src = (root / "Assets/Data/WestMapLevel.cs").read_text()
    src = re.sub(r"//[^\n]*", "", src)  # comment Prop( mentions are not calls
    props = re.findall(r'Prop\(level, "([^"]+)", ([-\d.]+)f, ([-\d.]+)f, '
                       r'([-\d.]+)f, ([-\d.]+)f, (\d+), (true|false), '
                       r'(true|false), ([-\d.]+)f, "([^"]+)"\)', src)
    calls = len(re.findall(r"(?<![A-Za-z])Prop\(level,", src))
    pools = [p for p in props if p[9] == "pool"]
    marsh = lambda i: i.startswith("west_edge_") or "_deep_marsh" in i or i in ("crossing_s1_flood", "pool_briar_marsh")
    clean = lambda i: "_stream_" in i or "millrace" in i or "_marsh" in i
    m = [p for p in pools if marsh(p[0])]
    c = [p for p in pools if not marsh(p[0]) and clean(p[0])]
    k = [p for p in pools if not marsh(p[0]) and not clean(p[0])]
    return {"prop_calls": calls, "prop_parsed": len(props),
            "pool_partition_marsh_clean_corruption_total": [len(m), len(c), len(k), len(pools)],
            "marsh_rect_rows_expected": len([p for p in m if p[0] != "pool_briar_marsh"]),
            "overlap_marsh_clean": [p[0] for p in pools if marsh(p[0]) and clean(p[0])]}

def cmd_check(_):
    st, drift = stamp(), []
    for rel, want in st.items():
        f = LIVE / rel
        if not f.exists() or sha(f) != want: drift.append(rel)
    a = anchors(LIVE)
    dry = {n: apply_patch(LIVE, p, dry=True)[0]
           for n, p in [("cliff", CLIFF_PATCH), ("q8", Q8_PATCH), ("cycle5", C5_PATCH)]}
    ok = not drift and not a["cliff"] and not a["cycle5"] and not a["q8_crossings"] \
        and all(v == 0 for v in dry.values())
    print(json.dumps({"mode": "check", "stamp_files": len(st), "drift": drift,
                      "anchors_live": a, "dry_run_rc": dry,
                      "verdict": "READY-FOR-FREEZE" if ok else "STOP-DRIFT-OR-PARTIAL"},
                     indent=1))
    return 0 if ok else 1

def make_temp_tree(td):
    root = pathlib.Path(td) / "tree"; root.mkdir()
    targets = sorted(set(patch_targets(CLIFF_PATCH) + patch_targets(Q8_PATCH) + patch_targets(C5_PATCH)))
    for rel in targets:
        dst = root / rel; dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(LIVE / rel, dst)
    return root, targets

def do_rebase(root, out):
    root, out = pathlib.Path(root).resolve(), pathlib.Path(out).resolve()
    if str(out).startswith(str(root) + "/"): raise SystemExit("REFUSE: out inside root")
    # root is read-only here; writes go only to out/
    if out.exists(): raise SystemExit(f"REFUSE: out exists {out}")
    a = anchors(root)
    if not a["cliff"] or len(a["q8_crossings"]) < 5:
        raise SystemExit(f"REFUSE: root not cliff+Q8 integrated {a}")
    if a["cycle5"]: raise SystemExit("REFUSE: cycle5 already in root")
    for side in ("copy", "patched"):
        for rel in FILES5:
            dst = out / side / rel; dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / rel, dst)
    rc, log = apply_patch(out / "patched", C5_PATCH)
    if rc != 0: raise SystemExit(f"REFUSE: cycle5 patch on rebased copy rc={rc} {log}")
    # regenerate patch copy->patched (unified, a/ b/ prefixes)
    lines = []
    budgets = {}
    for rel in FILES5:
        old = (out / "copy" / rel).read_text().splitlines(keepends=True)
        new = (out / "patched" / rel).read_text().splitlines(keepends=True)
        d = list(difflib.unified_diff(old, new, f"a/{rel}", f"b/{rel}"))
        lines += d
        budgets[rel] = [sum(1 for x in d if x.startswith("+") and not x.startswith("+++")),
                        sum(1 for x in d if x.startswith("-") and not x.startswith("---"))]
    (out / "cycle5-ground-rebased.patch").write_text("".join(lines))
    gf = (out / "patched/Assets/Data/GroundField.cs").read_text()
    manifest = {
        "derived_from_root": str(root), "anchors_before": a,
        "west_parse": parse_west(root),
        "westmaplevel_sha256": sha(root / "Assets/Data/WestMapLevel.cs"),
        "copy_sha256": {r: sha(out / "copy" / r) for r in FILES5},
        "patched_sha256": {r: sha(out / "patched" / r) for r in FILES5},
        "diff_budget_added_removed": budgets,
        "rect_table_rows": len(re.findall(r"\{ [-\d.]+f, [-\d.]+f, [-\d.]+f, [-\d.]+f \}, // \S+", gf)),
        "expect_count_patched": (out / "patched/Assets/Data/GroundFieldSelfTests.cs").read_text().count("Expect(failures,"),
        "canon_anchors_present": all(s in (out / "patched" / r).read_text() for s, r in [
            ("IsMarshPool", "Assets/Gameplay/GreyboxLevelBuilder.cs"),
            ("UseCliffMeshForCorrupted", "Assets/Data/GroundField.cs"),
            ("prop_marsh_pool", "Assets/Data/VisualKeyMap.cs"),
            ("MarshDecalTexture", "Assets/Gameplay/ProductionArt.cs")]),
        "note": "Counts/hashes DERIVED by parsing integrated root; never edit to go green. Fresh independent QC required before apply."}
    (out / "REBASE-MANIFEST.json").write_text(json.dumps(manifest, indent=1))
    return manifest

def cmd_rebase(args):
    print(json.dumps(do_rebase(args.root, args.out), indent=1)); return 0

def cmd_rehearse(args):
    with tempfile.TemporaryDirectory(prefix="cycle7-ground-") as td:
        root, targets = make_temp_tree(td)
        steps = {}
        for name, patch in [("cliff", CLIFF_PATCH), ("q8", Q8_PATCH)]:
            rc, log = apply_patch(root, patch); steps[name] = rc
            if rc != 0: print(f"FAIL {name} rc={rc}\n{log}"); return 1
        mid = anchors(root)
        # Route B rehearsed: rebase against cliff+Q8 tree, then apply rebased
        out = pathlib.Path(td) / "rebased"
        man = do_rebase(root, out)
        rc, log = apply_patch(root, out / "cycle5-ground-rebased.patch")
        steps["cycle5_rebased"] = rc
        if rc != 0: print(f"FAIL cycle5_rebased rc={rc}\n{log}"); return 1
        final = anchors(root)
        # Route A equivalence: original cycle5 patch on a second cliff+Q8 tree
        root_b = pathlib.Path(td) / "treeB"; root_b.mkdir()
        for rel in targets:
            dst = root_b / rel; dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(LIVE / rel, dst)
        for patch in (CLIFF_PATCH, Q8_PATCH, C5_PATCH):
            rc_b, log_b = apply_patch(root_b, patch)
            if rc_b != 0: print(f"FAIL optionB rc={rc_b}\n{log_b}"); return 1
        route_a_equal = all(sha(root_b / r) == man["patched_sha256"][r] for r in FILES5)
        # rebased patched/ must byte-equal integrated temp tree for FILES5
        eq = all(sha(root / r) == man["patched_sha256"][r] for r in FILES5)
        ok = mid["cliff"] and len(mid["q8_crossings"]) >= 5 and not mid["cycle5"] \
            and final["cliff"] and final["cycle5"] and eq \
            and man["west_parse"]["prop_calls"] == man["west_parse"]["prop_parsed"] \
            and man["rect_table_rows"] == man["west_parse"]["marsh_rect_rows_expected"] \
            and man["canon_anchors_present"] and route_a_equal
        print(json.dumps({"mode": "rehearse-temp-only", "targets_copied": len(targets),
                          "steps_rc": steps, "anchors_after_cliff_q8": mid,
                          "anchors_final": final, "patched_equals_integrated": eq, "route_a_applyall_byte_equal_to_route_b_rebase": route_a_equal,
                          "rebase_manifest": man,
                          "verdict": "PASS-rehearsal" if ok else "FAIL-rehearsal"}, indent=1))
        if args.keep_manifest:
            pathlib.Path(args.keep_manifest).write_text(json.dumps(man, indent=1))
        return 0 if ok else 1

def cmd_apply_live(args):
    if not args.coordinator_ack:
        raise SystemExit("REFUSE: --coordinator-ack required (coordinator/integrator only)")
    if not args.freeze_file or not pathlib.Path(args.freeze_file).exists():
        raise SystemExit("REFUSE: no --freeze-file; no live integration without freeze")
    freeze = pathlib.Path(args.freeze_file).read_text()
    missing = [rel for rel, h in stamp().items() if h not in freeze]
    if missing: raise SystemExit(f"REFUSE: freeze file missing stamp hashes for {missing}")
    if cmd_check(args) != 0: raise SystemExit("REFUSE: check not READY-FOR-FREEZE")
    for name, patch in [("cliff", CLIFF_PATCH), ("q8", Q8_PATCH)]:
        rc, log = apply_patch(LIVE, patch)
        print(name, rc, log)
        if rc != 0: raise SystemExit(f"STOP after {name} failure; rollback per pack INTEGRATION.md")
    print("cliff+Q8 applied. Next per Q8 INTEGRATION.md: validate_west_map, "
          "tiled export/import/validate, q8 validator on live root.")
    if args.stop_after_q8:
        print("ROUTE B STOP: ground_integrate.py rebase --root ~/workspace/Eclipsia "
              "--out <new-pack-dir>, fresh independent QC, then apply rebased patch.")
        return 0
    rc, log = apply_patch(LIVE, C5_PATCH); print("cycle5", rc, log)
    if rc == 0:
        print("APPLIED apply-all (candidate). Post: pin-rebase to integrated hashes "
              "(rebase derivation: Expect 83->92, counts re-parsed), fresh independent QC, "
              "delta-9 annotation, tiled round-trip; compile BLOCKED licence 198.")
    return rc

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="mode", required=True)
    sub.add_parser("check")
    r = sub.add_parser("rehearse"); r.add_argument("--keep-manifest")
    rb = sub.add_parser("rebase"); rb.add_argument("--root", required=True); rb.add_argument("--out", required=True)
    al = sub.add_parser("apply-live")
    al.add_argument("--freeze-file"); al.add_argument("--coordinator-ack", action="store_true")
    al.add_argument("--stop-after-q8", action="store_true")
    args = ap.parse_args()
    sys.exit({"check": cmd_check, "rehearse": cmd_rehearse,
              "rebase": cmd_rebase, "apply-live": cmd_apply_live}[args.mode](args))
