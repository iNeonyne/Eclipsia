#!/usr/bin/env python3
"""Generate studio/ROADMAP.md from roadmap.json. Status derived, never hand-edited.
PLAYABLE = proof qc>=85+85, poco PASS, same SHA, camera 35/45, evidence paths.
LOCKED = PLAYABLE + owner APPROVED same SHA. Tests/assets do not count.
Usage: generate_roadmap.py [--check]  (--check: exit 1 if ROADMAP.md drifted)"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
ALLOWED = {"NOT_RUN", "CANDIDATE", "FAIL"}

def proof_ok(p):
    pr = p.get("proof") or {}
    qc, poco = pr.get("qc") or {}, pr.get("poco") or {}
    sha = qc.get("sha")
    return bool(sha and sha == poco.get("sha")
        and qc.get("score", 0) >= 85 and qc.get("style", 0) >= 85
        and qc.get("reviewer") and qc.get("reviewer") != pr.get("maker")
        and poco.get("verdict") == "PASS" and poco.get("device")
        and pr.get("camera") == "35/45" and qc.get("evidence") and poco.get("evidence"))

def derive(p):
    pr = p.get("proof") or {}
    if proof_ok(p):
        owner = pr.get("owner") or {}
        if owner.get("verdict") == "APPROVED" and owner.get("sha") == pr["qc"]["sha"]:
            return "LOCKED"
        return "PLAYABLE"
    s = p.get("status", "NOT_RUN")
    return s if s in ALLOWED else "FAIL"  # status bypass -> FAIL, never LOCKED

def validate(data):
    for ch in data["chapters"]:
        parts = ch.get("parts", [])
        if parts and sum(p["minutes"] for p in parts) != ch["minutes"]:
            raise SystemExit(f"FAIL chapter {ch['n']} minutes sum != {ch['minutes']}")
        for p in parts:
            for k in ("id", "name", "minutes", "now", "next"):
                if k not in p: raise SystemExit(f"FAIL {p.get('id')} missing {k}")

def render(data):
    validate(data)
    ch1 = data["chapters"][0]
    locked = sum(p["minutes"] for p in ch1.get("parts", []) if derive(p) == "LOCKED")
    ready = locked == ch1["minutes"]
    lines = ["# Eclipsia — Dynamic Roadmap (generated, do not hand-edit status)", "",
        f"Base `{data['base_sha']}` · Updated {data['updated']} · {data['rule']}", "",
        f"**Chapter 1 {'READY' if ready else 'NOT READY'} · Slice Proof {'PASSED' if ready else 'NOT PASSED'} · LOCKED {locked}/{ch1['minutes']} min**", "",
        f"Camera: {data.get('camera','')}", ""]
    for ch in data["chapters"]:
        parts = ch.get("parts", [])
        lk = sum(p["minutes"] for p in parts if derive(p) == "LOCKED")
        lines += [f"## Chapter {ch['n']} — {ch['title']} · LOCKED {lk}/{ch['minutes']} min", ""]
        if ch.get("stub"):
            lines += [f"- STUB (unlocks when previous chapter LOCKED): {ch['stub']}", ""]; continue
        for p in parts:
            pr = p.get("proof") or {}
            lines += [f"- **{derive(p)}** {p['name']} ({p['minutes']} min) — QC {p.get('qc','NOT_RUN')} · POCO {p.get('poco','NOT_RUN')} · Owner {p.get('owner','NOT_SHOWN')}",
                      f"  - Now: {p['now']}", f"  - Next playable step: {p['next']}"]
            if pr: lines.append(f"  - Proof: sha {pr.get('qc',{}).get('sha')} camera {pr.get('camera')}")
        lines.append("")
    if data.get("conflicts"):
        lines += ["## Conflicts to resolve"] + [f"- {c}" for c in data["conflicts"]] + [""]
    return "\n".join(lines)

def selftest():
    good = {"maker":"a","camera":"35/45","qc":{"score":85,"style":85,"reviewer":"b","sha":"x","evidence":"e"},
            "poco":{"verdict":"PASS","device":"POCO","sha":"x","evidence":"e"},"owner":{"verdict":"APPROVED","sha":"x"}}
    assert derive({"proof":good}) == "LOCKED"
    assert derive({"proof":{**good,"owner":{}}}) == "PLAYABLE"
    assert derive({"status":"LOCKED"}) == "FAIL"          # bypass blocked
    assert derive({"qc":"PASS","poco":"PASS","owner":"APPROVED"}) == "NOT_RUN"  # bare strings no proof
    bad = json.loads(json.dumps(good)); bad["poco"]["sha"] = "y"
    assert derive({"proof":bad,"status":"CANDIDATE"}) == "CANDIDATE"  # same-SHA enforced
    bad2 = json.loads(json.dumps(good)); bad2["qc"]["score"] = 75
    assert derive({"proof":bad2,"status":"CANDIDATE"}) == "CANDIDATE"  # old bar blocked
    print("generator self-test PASS", file=sys.stderr)

if __name__ == "__main__":
    selftest()
    data = json.loads((root/"studio/roadmap/roadmap.json").read_text())
    out = render(data)
    target = root/"studio/ROADMAP.md"
    if "--check" in sys.argv:
        if target.read_text() != out:
            print("FAIL roadmap drift: regenerate", file=sys.stderr); sys.exit(1)
        print("roadmap check PASS")
    else:
        target.write_text(out); print(out)
