#!/usr/bin/env python3
"""Cycle7 perf/docs validator (template: game_making_workflow/templates/validator.py).
Parse live source for expected values (never hardcode counts), read-only.
Headline-claim hardening: STATUS-CARD denominators are checked as claims.
--mutations: each in-memory mutation must FAIL >=1 check or validator is blind."""
import sys, pathlib, json, re, struct, hashlib, copy, subprocess, collections
ROOT = pathlib.Path(__file__).parent; H = pathlib.Path.home()
def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}"); return ok
def sha(b): return hashlib.sha256(b).hexdigest()
def run(m, man, card, payload):
    r = []
    # --- Docs denominators + manifest vs live sources ---
    den = man['denominators']
    r.append(check("docs denominator sums", den['changedVsSeed28'] + den['matchSeed'] + den['regenerate'] == den['docsInSeed28'] == len(man['docs']),
                   f"{den['changedVsSeed28']}+{den['matchSeed']}+{den['regenerate']}={den['docsInSeed28']}"))
    r.append(check("docs after apply = seed+status", den['docsAfterApply'] == den['docsInSeed28'] + 1 == payload['verification']['slugCountAfter']))
    live_ok = True; changed = 0
    for d in man['docs']:
        if d['slug'] == 'skills-summary': continue
        b = pathlib.Path(d['sourcePath'].replace('~/', str(H) + '/')).read_bytes()
        live_ok = live_ok and sha(b) == d['cycle7Sha256'] and len(b) == d['cycle7Bytes']
        changed += sha(b) != d['seedSha256']
    r.append(check("manifest hashes == live sources (25 file-backed)", live_ok))
    r.append(check("changed count parsed from live vs seed", changed == den['changedVsSeed28'], f"{changed}"))
    skills = sorted((H / "workspace/custom-skills").glob("*/SKILL.md"))
    r.append(check("skills on disk parsed", len(skills) == den['customSkillsOnDisk'] == len(payload['skillsSummaryRegeneration']['inputs']), f"{len(skills)}"))
    r.append(check("status card sha in payload", payload['addDocs'][0]['sha256'] == sha(card.encode())))
    # --- STATUS-CARD headline denominators ---
    for tok in ("0 of 2 sub-gates", "0 of 12", "21.9532 MiB against a 26 MiB cap",
                "12.0547 MiB", "against a 13 MiB cap", "38 sheets recursive",
                "1,098 PNGs", "640.8477 MiB", "208.5143 MiB", "4 of 16 WestCells",
                "149,160,793 B = 142.2508 MiB", "seed version 28", "27 docs after apply",
                "38 pass / 4 FAIL pins / 2 NOT RUN of 44", "NOT RUN ≠ PASS", "BLOCKED"):
        r.append(check(f"card denominator token {tok!r}", tok in card))
    for bad in (r"21\.9532/12\.0547 planned", r"26 docs vs seed 28", r"149\.1 MiB all-resident FAIL",
                r"licence fixed/active\. ", r"Gate 1A passed(?!\s+0 of)", r"Chapter 1 done(?!/shippable)"):
        # context-aware: "Gate 1A passed 0 of 2" and supersedes-quote are honest forms, not stale claims
        r.append(check(f"card forbids stale /{bad}/", not re.search(bad, card)))
    # --- Q-10/Q-11 live parse ---
    root = H / "workspace/Eclipsia/Assets/Resources/Production256"
    pngs = sorted(root.rglob('*.png')); px = 0; fmts = collections.Counter(); risk = 0; char_fmts = set()
    for p in pngs:
        head = p.read_bytes()[:24]; w, h = struct.unpack('>II', head[16:24]); px += w * h
        t = pathlib.Path(str(p) + '.meta').read_text(errors='ignore')
        blk = re.search(r'buildTarget: Android\n(.*?)(?=\n  - buildTarget:|\Z)', t, re.S)
        blk = blk.group(1) if blk else ''
        fmt = re.search(r'textureFormat: (-?\d+)', blk); mts = re.search(r'maxTextureSize: (-?\d+)', blk)
        fmt = int(fmt.group(1)) if fmt else None; fmts[str(fmt)] += 1
        if mts and max(w, h) > int(mts.group(1)): risk += 1
        if p.name.startswith('CHAR_'): char_fmts.add(fmt)
    r.append(check("q10 png_count parsed", m['q10']['pngCount'] == len(pngs), f"{len(pngs)}"))
    r.append(check("q10 total_px parsed", m['q10']['totalPx'] == px, f"{px}"))
    r.append(check("q10 astc4 derived", abs(m['q10']['astc4AllResidentMiB'] - round(px / 1048576, 4)) < 0.001))
    r.append(check("q10 format counts parsed", m['q10']['formatCounts'] == dict(fmts), f"{dict(fmts)}"))
    r.append(check("q10 downscale-risk parsed", m['q10']['downscaleRiskCount'] == risk, f"{risk}"))
    r.append(check("q10 cast not ASTC6 (D3)", char_fmts == {48}, f"{char_fmts}"))
    doc06p = H / "workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md"
    doc06 = doc06p.read_text(errors='ignore')
    bud = re.search(r'textures alone ≤(\d+)/(\d+)', doc06)
    r.append(check("q11 tex_hard parsed doc06", m['q11']['budgetsDoc06']['texHard'] == int(bud.group(1))))
    planned = re.search(r'enemies ([\d.]+)≤(\d+).*?boss\+FX ([\d.]+)≤(\d+)', doc06, re.S)
    r.append(check("q11 planned caps parsed doc06",
                   m['q11']['plannedEnemiesMiB'] == float(planned.group(1)) and m['q11']['plannedEnemiesCapMiB'] == int(planned.group(2))
                   and m['q11']['plannedBossFxMiB'] == float(planned.group(3)) and m['q11']['plannedBossFxCapMiB'] == int(planned.group(4))))
    r.append(check("q11 all-resident FAIL honest (all 3 denominators > tex hard)",
                   all(x > int(bud.group(1)) for x in (149.1, m['q10']['astc4AllResidentMiB'], m['q10']['afterDownscaleMiB']))
                   and m['q11']['allResidentVerdictVsTexHard80'] == 'FAIL'))
    # --- Q-12 live parse ---
    west = (H / "workspace/Eclipsia/Assets/AddressableAssetsData/AssetGroups/WestCells.asset").read_text(errors='ignore')
    r.append(check("q12 westcells entries parsed", m['q12']['westCellsEntries'] == len(re.findall(r'm_Address:', west))))
    r.append(check("q12 bundle modes PackTogether(0)", all(s['m_BundleMode'] == 0 for s in m['q12']['schemas']) and len(m['q12']['schemas']) == 2))
    res = sum(p.stat().st_size for p in (H / "workspace/Eclipsia/Assets/Resources").rglob('*') if p.is_file())
    r.append(check("q12 resources bytes parsed", m['q12']['resourcesBytes'] == res, f"{res}"))
    r.append(check("q12 resources MiB conversion (not 149.1)", abs(m['q12']['resourcesMiB'] - round(res / 1048576, 4)) < 0.001 and m['q12']['resourcesMiB'] != 149.1))
    patch = H / "workspace/studio-prep/cycle3-perf/q12-fix/patch/q12-addressables-westcells-d1d2.patch"
    rc = subprocess.run(['git', 'apply', '--check', str(patch)], cwd=H / "workspace/Eclipsia",
                        capture_output=True).returncode
    r.append(check("q12 fix patch apply-check clean vs live", rc == 0, f"exit {rc}"))
    # --- doc06 truth ---
    r.append(check("doc06 == mirror byte-identical", doc06p.read_bytes() == (H / "workspace/ruinlight-design/roadmap.md").read_bytes()))
    r.append(check("doc06 licence truth integrated", 'headless licence BLOCKED' in doc06 and doc06.count('licence fixed/active') == 1
                   and 'Supersedes earlier' in doc06))
    print(f"{sum(r)}/{len(r)} PASS"); return 0 if all(r) and r else 1
def main():
    m = json.loads((ROOT / "measurements.json").read_text())
    man = json.loads((ROOT / "docs-space/manifest-cycle7.json").read_text())
    card = (ROOT / "docs-space/STATUS-CARD.md").read_text()
    payload = json.loads((ROOT / "docs-space/apply-payload-cycle7.json").read_text())
    if "--mutations" in sys.argv:
        muts = [
            ("denominator sum break", lambda a: a[1]['denominators'].__setitem__('changedVsSeed28', 21)),
            ("card fraction inject", lambda a: a.__setitem__(2, a[2] + "\n21.9532/12.0547 planned\n")),
            ("card cap dropped", lambda a: a.__setitem__(2, a[2].replace("against a 26 MiB cap", ""))),
            ("card 149.1 unlabelled", lambda a: a.__setitem__(2, a[2] + "\n149.1 MiB all-resident FAIL\n")),
            ("manifest hash forged", lambda a: a[1]['docs'][0].__setitem__('cycle7Sha256', '0' * 64)),
            ("skills count lie", lambda a: a[1]['denominators'].__setitem__('customSkillsOnDisk', 4)),
            ("slug count lie", lambda a: a[3]['verification'].__setitem__('slugCountAfter', 26)),
            ("png count lie", lambda a: a[0]['q10'].__setitem__('pngCount', a[0]['q10']['pngCount'] + 1)),
            ("tex hard raised", lambda a: a[0]['q11']['budgetsDoc06'].__setitem__('texHard', 9999)),
            ("planned cap lie", lambda a: a[0]['q11'].__setitem__('plannedEnemiesCapMiB', 99)),
            ("westcells 16 claimed", lambda a: a[0]['q12'].__setitem__('westCellsEntries', 16)),
            ("resources MiB conflated", lambda a: a[0]['q12'].__setitem__('resourcesMiB', 149.1)),
        ]
        ok = True
        for name, fn in muts:
            a = [copy.deepcopy(m), copy.deepcopy(man), card, copy.deepcopy(payload)]; fn(a)
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): rc = run(*a)
            print(f"{'OK' if rc != 0 else 'BLIND'} mutation {name} -> exit {rc} (want !=0)")
            ok = ok and rc != 0
        print("MUTATIONS", "PASS" if ok else "FAIL"); return 0 if ok else 1
    return run(m, man, card, payload)
if __name__ == "__main__": sys.exit(main())
