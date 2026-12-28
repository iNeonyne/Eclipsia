#!/usr/bin/env python3
"""Cycle7 Q12-Q14 validator (template: game_making_workflow/templates/validator.py).
Parses live source for expected values, read-only.
--mutations: each in-memory mutation must FAIL >=1 check."""
import sys, pathlib, json, re, hashlib, copy, subprocess
ROOT = pathlib.Path(__file__).parent; H = pathlib.Path.home()
def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}"); return ok
def run(m):
    r = []; A = H/"workspace/Eclipsia/Assets"
    west = (A/"AddressableAssetsData/AssetGroups/WestCells.asset").read_text(errors='ignore')
    addrs = sorted(re.findall(r'm_Address:\s*(\S+)', west))
    r.append(check("q12 entries parsed FAIL 4/16",
                   m['q12_addressables']['westcells_entries'] == len(addrs) == 4
                   and m['q12_addressables']['verdict'] == 'FAIL 4/16', f"{addrs}"))
    r.append(check("q12 addresses parsed", m['q12_addressables']['addresses'] == addrs))
    sch = (A/"AddressableAssetsData/AssetGroups/Schemas/WestCells_BundledAssetGroupSchema.asset").read_text(errors='ignore')
    r.append(check("q12 PackTogether parsed",
                   int(re.search(r'm_BundleMode:\s*(\d+)', sch).group(1)) == 0
                   and any(s['m_BundleMode'] == 0 for s in m['q12_addressables']['schemas'])))
    scenes = sorted(p.name for p in (A/"Scenes/WestCells").glob('*.unity'))
    r.append(check("q12 scenes parsed", m['q12_addressables']['scenes_on_disk'] == scenes))
    res = sum(p.stat().st_size for p in (A/"Resources").rglob('*') if p.is_file())
    r.append(check("q12 resources bytes parsed",
                   m['q12_addressables']['resources_bytes'] == res, f"{res}"))
    ev = m['q12_addressables']['resources_eviction_ranked']
    r.append(check("q12 eviction ranked desc + sums",
                   all(ev[i]['bytes'] >= ev[i+1]['bytes'] for i in range(len(ev)-1))
                   and sum(e['bytes'] for e in ev) == res))
    chk = subprocess.run(['git', 'apply', '--check',
                          str(H/"workspace/studio-prep/perf-cycle1/q10q12/patch/q12-addressables-westcells.patch")],
                         cwd=H/"workspace/Eclipsia", capture_output=True)
    r.append(check("q12 patch drift parsed",
                   m['q12_addressables']['q12_patch_applies_clean'] == (chk.returncode == 0)))
    gen = (A/"Editor/AddressablesWestCells.cs").read_text(errors='ignore')
    r.append(check("q12 patch unapplied parsed",
                   m['q12_addressables']['live_has_BatchGenerateAllAndBuild'] == ('BatchGenerateAllAndBuild' in gen)
                   and not m['q12_addressables']['live_has_BatchGenerateAllAndBuild']))
    r.append(check("q12 android content absent",
                   m['q12_addressables']['android_content_dirs'] == []
                   and m['q12_addressables']['device'] == 'NOT RUN'))
    doc06p = H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md"
    doc06 = doc06p.read_text(errors='ignore')
    r.append(check("q13 floor parsed BLOCKED",
                   ('Helio G99' in doc06) == m['q13_lower_tier']['floor_in_doc06']
                   and m['q13_lower_tier']['verdict'] == 'BLOCKED'
                   and m['q13_lower_tier']['device'] == 'NOT RUN'))
    r.append(check("q13 unqualified claims zero",
                   m['q13_lower_tier']['unqualified_claim_lines'] == []))
    corpus_p = H/"workspace/studio-prep/perf-cycle1/q14-merged/manifest.json"
    corpus = json.loads(corpus_p.read_text())
    r.append(check("q14 corpus 44 v2 parsed",
                   m['q14_save']['corpus_caseCount'] == corpus['caseCount'] == 44
                   and m['q14_save']['corpusVersion'] == corpus['corpusVersion'] == 2
                   and m['q14_save']['cases_in_manifest'] == len(corpus['cases'])))
    r.append(check("q14 manifest sha parsed",
                   m['q14_save']['manifest_sha256'] == hashlib.sha256(corpus_p.read_bytes()).hexdigest()))
    r.append(check("q14 seededFrom null parsed",
                   m['q14_save']['seededFrom']['buildId'] is None
                   and corpus['seededFrom']['buildId'] is None))
    banner = sorted({str(p.relative_to(A)) for p in A.rglob('*.cs')
                     if 'sanctuary_banner_road' in p.read_text(errors='ignore')
                     and 'SelfTest' not in p.name})
    r.append(check("q14 banner_road non-test parsed",
                   m['q14_save']['banner_road_non_test_files'] == banner, f"{banner}"))
    millow = sorted({str(p.relative_to(A)) for p in A.rglob('*.cs')
                     if 'millow_shrine' in p.read_text(errors='ignore')
                     and 'SelfTest' not in p.name})
    r.append(check("q14 millow test-only parsed",
                   m['q14_save']['millow_non_test_files'] == millow == []))
    r.append(check("q14 decision13 parsed",
                   m['q14_save']['decision13_in_doc06'] == ('#13 Banner Road' in doc06)
                   and m['q14_save']['decision13_in_doc06']))
    r.append(check("doc06 sha parsed",
                   m['doc06_sha256'] == hashlib.sha256(doc06p.read_bytes()).hexdigest()))
    readme = (ROOT/"README.md").read_text() if (ROOT/"README.md").exists() else ""
    for tok in ("FAIL 4/16", "BLOCKED", "NOT RUN", "corpus 44", "prep-only"):
        r.append(check(f"README token {tok}", tok in readme))
    print(f"{sum(r)}/{len(r)} PASS"); return 0 if all(r) and r else 1
def main():
    m = json.loads((ROOT/"measurements.json").read_text())
    if "--mutations" in sys.argv:
        muts = [("westcells 16 claimed", lambda x: x['q12_addressables'].__setitem__('westcells_entries', 16)),
                ("verdict upgraded", lambda x: x['q12_addressables'].__setitem__('verdict', 'PASS 16/16')),
                ("resources shrunk", lambda x: x['q12_addressables'].__setitem__('resources_bytes', 1)),
                ("eviction unsorted", lambda x: x['q12_addressables']['resources_eviction_ranked'].reverse()),
                ("patch drift lied", lambda x: x['q12_addressables'].__setitem__('q12_patch_applies_clean', False)),
                ("android invented", lambda x: x['q12_addressables'].__setitem__('android_content_dirs', ['Android'])),
                ("q13 unblocked", lambda x: x['q13_lower_tier'].__setitem__('verdict', 'PASS')),
                ("q13 claim hidden", lambda x: x['q13_lower_tier'].__setitem__('unqualified_claim_lines', ['x'])),
                ("caseCount lie", lambda x: x['q14_save'].__setitem__('corpus_caseCount', 45)),
                ("banner hidden", lambda x: x['q14_save'].__setitem__('banner_road_non_test_files', [])),
                ("millow aliased", lambda x: x['q14_save'].__setitem__('millow_non_test_files', ['Data/WestMapLevel.cs'])),
                ("seeded forged", lambda x: x['q14_save']['seededFrom'].__setitem__('buildId', 'fake')),
                ("doc06 sha forged", lambda x: x.__setitem__('doc06_sha256', '0'*64))]
        ok = True
        for name, fn in muts:
            x = copy.deepcopy(m); fn(x)
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): rc = run(x)
            print(f"{'OK' if rc != 0 else 'BLIND'} mutation {name} -> exit {rc} (want !=0)")
            ok = ok and rc != 0
        print("MUTATIONS", "PASS" if ok else "FAIL"); return 0 if ok else 1
    return run(m)
if __name__ == "__main__": sys.exit(main())
