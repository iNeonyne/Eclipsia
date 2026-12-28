#!/usr/bin/env python3
"""Check Eclipsia's studio contract, playbook finder targets and workflow pointers."""
import ast
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
W=ROOT/"workflows"
errors=[]
def read(rel):
 p=ROOT/rel
 if not p.is_file(): errors.append(f"missing: {rel}"); return ""
 return p.read_text(encoding="utf-8")
contract=read("studio/OPERATING-CONTRACT.md")
agents=read("AGENTS.md"); router=read("workflows/ROUTER.md"); bounds=read("workflows/BOUNDARIES.md")
for label,body in [("AGENTS.md",agents),("ROUTER.md",router),("BOUNDARIES.md",bounds)]:
 if "OPERATING-CONTRACT.md" not in body: errors.append(f"{label} does not link to operating contract")
for heading in ["Authority and conflict resolution","Standard cycle","Ticket contract","QA and evidence","Human approval gates","completion"]:
 if heading.lower() not in contract.lower(): errors.append(f"contract missing section: {heading}")
f=W/"find_playbook.py"
if f.is_file():
 try:
  tree=ast.parse(f.read_text(encoding="utf-8")); routes=None
  for n in tree.body:
   if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="ROUTES" for t in n.targets):
    routes=ast.literal_eval(n.value); break
  if routes is None: errors.append("could not statically read ROUTES")
  else:
   missing=[]
   for route in routes:
    for group in route[2:5]:
     for target in group:
      if not (W/target).is_file(): missing.append(target)
   if missing: errors.extend("finder target missing: "+x for x in sorted(set(missing)))
   print(f"finder routes: {len(routes)}; missing targets: {len(set(missing))}")
 except Exception as exc: errors.append(f"finder parse failed: {exc}")
else: errors.append("missing workflows/find_playbook.py")
topics=[p for p in W.iterdir() if p.is_file() and re.match(r"^\d+-.*\.md$",p.name)]
roles=[p for p in (W/"roles").iterdir() if p.is_file() and re.match(r"^\d+-.*\.md$",p.name)]
tools=[p for p in (W/"tools").iterdir() if p.is_file() and p.name != "README.md"] if (W/"tools").is_dir() else []
print(f"inventory: {len(topics)} topics, {len(roles)} roles, {len(tools)} tool references")
for e in errors: print("FAIL:",e)
if errors: raise SystemExit(1)
print("PASS: Eclipsia studio workflow integrity")
