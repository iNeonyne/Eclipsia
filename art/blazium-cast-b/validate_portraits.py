#!/usr/bin/env python3
"""Validate data/portraits.json vs files on disk. --self-test runs mutations on temp copies."""
import json, hashlib, os, sys, copy, tempfile
ROOT = "/home/hatch/workspace/Eclipsia-Godot"
def check(m, root=ROOT):
    errs = []
    if m.get("status") != "candidate": errs.append("FAIL status-not-candidate")
    for name in ("elyra", "nia", "maren"):
        e = m["portraits"].get(name)
        if not e: errs.append(f"FAIL missing-{name}"); continue
        if e.get("status") != "candidate": errs.append(f"FAIL {name}-status")
        rel = e["default"]["path"].removeprefix("res://")
        p = os.path.join(root, rel)
        if not os.path.isfile(p): errs.append(f"FAIL {name}-file-missing"); continue
        if hashlib.sha256(open(p, "rb").read()).hexdigest() != e["default"]["sha256"]:
            errs.append(f"FAIL {name}-hash")
        from PIL import Image
        im = Image.open(p)
        if (im.width, im.height) != (e["default"]["width"], e["default"]["height"]):
            errs.append(f"FAIL {name}-dims")
        if e["default"]["palette_pct_of_opaque"]["magenta"] != 0:
            errs.append(f"FAIL {name}-magenta")
    el = m["portraits"]["elyra"]["default"]["palette_pct_of_opaque"]
    if el["purple"] > 10: errs.append("FAIL elyra-purple-over-budget")
    if el["red"] > 5: errs.append("FAIL elyra-red-over-budget")
    if el["blue"] > 2: errs.append("FAIL elyra-blue-over-budget")
    for gap in ("alba", "remnant", "stage"):
        if m["portraits"].get(gap) is not None: errs.append(f"FAIL {gap}-must-be-null-gap")
        if gap not in m.get("gaps", {}): errs.append(f"FAIL {gap}-gap-undocumented")
    return errs
def main():
    m = json.load(open(os.path.join(ROOT, "data/portraits.json")))
    errs = check(m)
    print("FAIL", errs) if errs else print("PASS portraits manifest: 3 candidate portraits, gaps null+documented, Elyra palette within budget")
    if "--self-test" in sys.argv:
        muts = {
            "status-final": lambda d: d.__setitem__("status", "final"),
            "elyra-hash": lambda d: d["portraits"]["elyra"]["default"].__setitem__("sha256", "0" * 64),
            "nia-removed": lambda d: d["portraits"].__setitem__("nia", None),
            "elyra-purple": lambda d: d["portraits"]["elyra"]["default"]["palette_pct_of_opaque"].__setitem__("purple", 57.6),
            "remnant-fabricated": lambda d: d["portraits"].__setitem__("remnant", d["portraits"]["elyra"]),
            "alba-gap-undocumented": lambda d: d["gaps"].pop("alba"),
        }
        caught = 0
        for name, fn in muts.items():
            d = copy.deepcopy(m); fn(d)
            e = check(d); ok = bool(e); caught += ok
            print(f"mutation {name}: {'CAUGHT ' + str(e) if ok else 'MISSED'}")
        print(f"self-test {caught}/{len(muts)} mutations caught")
        if caught != len(muts): errs.append("mutation-missed")
    return 1 if errs else 0
if __name__ == "__main__":
    sys.exit(main())
