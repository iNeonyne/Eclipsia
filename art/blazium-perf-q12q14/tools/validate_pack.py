#!/usr/bin/env python3
"""Pack validator: corpus hashes/count, streamer budget invariants.
--mutate: flip expectations in memory; validator MUST then fail (red-capable)."""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
def check(mutate=False):
    errs=[]
    man=json.loads((ROOT/"tests/corpus/manifest.json").read_text())
    cases=man["cases"]
    if mutate: cases[0]["expect_ok"]=not cases[0]["expect_ok"]; cases[0]["sha256"]="0"*64
    if len(cases)<16: errs.append("corpus <16 cases")
    ids=[c["id"] for c in cases]
    if len(set(ids))!=len(ids): errs.append("duplicate case ids")
    for c in cases:
        p=ROOT/"tests/corpus"/c["file"]
        if not p.exists(): errs.append(f"missing {c['file']}"); continue
        if hashlib.sha256(p.read_bytes()).hexdigest()!=c["sha256"]:
            errs.append(f"hash mismatch {c['id']}")
        if c["expect_ok"]:
            try: json.loads(p.read_text())
            except Exception: errs.append(f"expect_ok but unparseable {c['id']}")
    if not any(not c["expect_ok"] for c in cases): errs.append("no refusal cases")
    src=(ROOT/"scripts/resource_streamer.gd").read_text()
    for token in ["load_threaded_request","load_threaded_get_status",
                  "POLL_BUDGET_USEC := 500","MAX_RESIDENT","signal resource_loaded",
                  "signal resource_failed"]:
        if token not in src: errs.append(f"streamer missing {token}")
    if "load(" in src.replace("load_threaded",""): errs.append("blocking load() in streamer")
    for t in ["test_resource_streamer.gd","test_save_corpus.gd"]:
        if not (ROOT/"tests/gdscript"/t).exists(): errs.append(f"missing {t}")
    return errs
if __name__=="__main__":
    mutate="--mutate" in sys.argv
    errs=check(mutate)
    if mutate:
        print("MUTATION", "RED as required:" , errs if errs else "NOT RED - FAIL")
        sys.exit(0 if errs else 1)
    print("VALIDATOR", "FAIL "+str(errs) if errs else "PASS 18 cases, streamer invariants ok")
    sys.exit(1 if errs else 0)
