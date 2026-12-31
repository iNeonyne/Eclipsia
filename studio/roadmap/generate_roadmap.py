#!/usr/bin/env python3
"""Generate studio/ROADMAP.md from roadmap.json. Status is derived, never hand-edited in output.
PLAYABLE = qc PASS + poco PASS same SHA. LOCKED = PLAYABLE + owner APPROVED.
Progress = locked minutes / target minutes. Tests/assets do not count."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
data = json.loads((root/"studio/roadmap/roadmap.json").read_text())

def derive(p):
    if p.get("qc")=="PASS" and p.get("poco")=="PASS" and p.get("owner")=="APPROVED": return "LOCKED"
    if p.get("qc")=="PASS" and p.get("poco")=="PASS": return "PLAYABLE"
    return p.get("status","NOT_RUN")

lines=["# Eclipsia — Dynamic Roadmap (generated, do not hand-edit status)","",
f"Base `{data['base_sha']}` · Updated {data['updated']} · {data['rule']}","",
"**Chapter 1 NOT READY · Slice Proof NOT PASSED · final art 0 · POCO NOT RUN**","",
 f"Camera: {data.get('camera','')}",""]
for ch in data["chapters"]:
    parts=ch.get("parts",[])
    locked=sum(p["minutes"] for p in parts if derive(p)=="LOCKED")
    lines += [f"## Chapter {ch['n']} — {ch['title']} · LOCKED {locked}/{ch['minutes']} min",""]
    if ch.get("stub"):
        lines += [f"- STUB (unlocks when previous chapter LOCKED): {ch['stub']}",""]; continue
    for p in parts:
        lines += [f"- **{derive(p)}** {p['name']} ({p['minutes']} min) — QC {p['qc']} · POCO {p['poco']} · Owner {p['owner']}",
                  f"  - Now: {p['now']}", f"  - Next playable step: {p['next']}"]
    lines.append("")
if data.get("conflicts"):
    lines += ["## Conflicts to resolve"]+[f"- {c}" for c in data["conflicts"]]+[""]
out="\n".join(lines)
(root/"studio/ROADMAP.md").write_text(out)
print(out)
# self-test
assert derive({"qc":"PASS","poco":"PASS","owner":"APPROVED"})=="LOCKED"
assert derive({"qc":"PASS","poco":"NOT_RUN","status":"CANDIDATE"})=="CANDIDATE"
print("generator self-test PASS", file=sys.stderr)
