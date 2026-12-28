import pathlib,hashlib,sys
H=pathlib.Path.home(); P=H/"workspace/your_files/cycle5-perf-docs"; fails=[]
def chk(name,cond):
 print(("PASS " if cond else "FAIL ")+name)
 if not cond: fails.append(name)
doc=H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md"
mir=H/"workspace/ruinlight-design/roadmap.md"
chk("doc06==mirror bytes",doc.read_bytes()==mir.read_bytes())
chk("doc06 sha in README",hashlib.sha256(doc.read_bytes()).hexdigest() in (P/"README.md").read_text())
chk("licence exit198 logged","exit=198" in (P/"logs/unity-batchmode-probe.exit").read_text())
chk("licence msg in log","No valid Unity Editor license" in (P/"logs/unity-batchmode-probe.log").read_text())
for f,tok in [("q10-gate.log","66/66"),("q12-mutations.log","22/22"),("q14-validator.log","16/16"),("q11-mutations.log","8/8")]:
 chk(f+" "+tok,tok in (P/"logs"/f).read_text())
r=(P/"README.md").read_text()
for tok in ["NOT RUN","Gate 1A 0/2","strictly-final 10","FAIL 4/16","149,160,793","21.9532","12.0547"]:
 chk("README token "+tok,tok in r)
chk("no PASS upgrade Q12","Q-12 Addressables | FAIL" in r)
chk("docs-space failure exact","artifact.restore" in (P/"docs-space/DOCS-SPACE-REFRESH.md").read_text())
print("QC RESULT", "PASS" if not fails else f"FAIL {fails}"); sys.exit(1 if fails else 0)
