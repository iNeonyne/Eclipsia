#!/usr/bin/env python3
"""Cycle7 docs-apply validator. Parses live sources, read-only.
--mutations: each in-memory mutation must FAIL >=1 check.
Note: D-1 checks assert the CURRENT (pre-apply) defect + proposal content;
after coordinator applies D-1, update those two checks to applied-state."""
import sys, pathlib, json, re, hashlib, copy, os
ROOT = pathlib.Path(__file__).parent; H = pathlib.Path.home()
def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}"); return ok
def run(m, status, apply_md, d1):
    r = []
    docs = m['docs']
    r.append(check("counts 22/3/1", (m['counts']['changed-vs-seed28'], m['counts']['match-seed'], m['counts']['regenerate']) == (22, 3, 1)))
    # every file-backed hash matches live source (roadmap may drift only if D-1 applied -> then manifest must be rehashed; strict here)
    bad = []
    for d in docs:
        if '*' in d['sourcePath']: continue
        b = pathlib.Path(os.path.expanduser(d['sourcePath'])).read_bytes()
        if hashlib.sha256(b).hexdigest() != d['cycle7Sha256'] or len(b) != d['cycle7Bytes']: bad.append(d['slug'])
        want = 'match-seed' if d['cycle7Sha256'] == d['seedSha256'] else 'changed-vs-seed28'
        if d['status'] != want: bad.append(d['slug'] + ':status')
    r.append(check("manifest hashes+status vs live", not bad, ",".join(bad)))
    doc06 = H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md"
    mir = H/"workspace/ruinlight-design/roadmap.md"
    r.append(check("doc06=mirror byte-identical", doc06.read_bytes() == mir.read_bytes(),
                   hashlib.sha256(doc06.read_bytes()).hexdigest()[:12]))
    rm = [d for d in docs if d['slug'] == 'roadmap'][0]
    r.append(check("manifest roadmap = live doc06", rm['cycle7Sha256'] == hashlib.sha256(doc06.read_bytes()).hexdigest()))
    r.append(check("drift vs cycle6 = [roadmap] only", m['driftVsCycle6Pack'] == ['roadmap']))
    # denominator fix: caps named, ratio form absent, both all-resident denominators labelled
    r.append(check("status Q11 enemies cap 26", "21.9532 MiB vs cap 26" in status))
    r.append(check("status Q11 boss cap 13", "12.0547 MiB vs cap 13" in status))
    r.append(check("status no ratio denominator", "21.9532/12.0547" not in status))
    r.append(check("status 38-sheet denominator", "38 Production256 sheets" in status and "149.1 MiB" in status))
    r.append(check("status 1098-PNG denominator", "1,098 Production256 PNGs" in status and "640.85 MiB" in status))
    r.append(check("status Q12 4/16 + resources bytes", "4/16" in status and "149,160,793 B" in status))
    r.append(check("status gate 0/2 sub-gates + NOT RUN", "0/2 sub-gates" in status and "NOT RUN ≠ PASS" in status))
    r.append(check("apply NOT APPLIED + blocked", "NOT APPLIED" in apply_md and "artifact.restore" in apply_md))
    # D-1: defect still live (pre-apply) and proposal carries canon ledger
    live = doc06.read_text(errors='ignore')
    r.append(check("D1 defect present pre-apply (ambient exception)", "Ambient exception (D-L2/D-S5)" in live))
    r.append(check("D1 proposal Repairer+Trader 2/2", "Repairer (#1) + ford Trader (#2)" in d1 and "2/2 FULL" in d1))
    r.append(check("D1 proposal deletes C2 repayment", "No C2 repayment owed" in d1))
    canon = (H/"workspace/ruinlight-design/gdd-canon.md").read_text(errors='ignore')
    r.append(check("canon §31/§32 headings present", "# 31." in canon and "# 32." in canon))
    print(f"{sum(r)}/{len(r)} PASS"); return 0 if all(r) and r else 1
def main():
    m = json.loads((ROOT/"manifest-cycle7.json").read_text())
    status = (ROOT/"STATUS-CARD.md").read_text(); apply_md = (ROOT/"APPLY.md").read_text()
    d1 = (ROOT/"SPEAKING-LEDGER-D1-PROPOSAL.md").read_text()
    if "--mutations" in sys.argv:
        muts = [("counts lie", lambda: (dict(m, counts=dict(m['counts'], **{'changed-vs-seed28': 21})), status, apply_md, d1)),
                ("roadmap hash forged", lambda: (dict(m, docs=[dict(d, cycle7Sha256='0'*64) if d['slug']=='roadmap' else d for d in m['docs']]), status, apply_md, d1)),
                ("ratio denominator back", lambda: (m, status.replace("21.9532 MiB vs cap 26", "21.9532/12.0547"), apply_md, d1)),
                ("38-sheet label dropped", lambda: (m, status.replace("38 Production256 sheets", "all sheets"), apply_md, d1)),
                ("applied claimed", lambda: (m, status, apply_md.replace("NOT APPLIED", "APPLIED"), d1)),
                ("D1 ledger gutted", lambda: (m, status, apply_md, d1.replace("Repairer (#1) + ford Trader (#2)", "core cast"))),
                ("drift hidden", lambda: (dict(m, driftVsCycle6Pack=[]), status, apply_md, d1))]
        ok = True
        for name, fn in muts:
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): rc = run(*fn())
            print(f"{'OK' if rc != 0 else 'BLIND'} mutation {name} -> exit {rc} (want !=0)")
            ok = ok and rc != 0
        print("MUTATIONS", "PASS" if ok else "FAIL"); return 0 if ok else 1
    return run(m, status, apply_md, d1)
if __name__ == "__main__": sys.exit(main())
