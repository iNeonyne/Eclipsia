#!/usr/bin/env python3
"""Cycle7 PERF maker B Q12-Q14 measurements. Read-only vs live tree.
Parses source (Addressables assets, scenes, Resources, doc06, corpus
manifest, live C#) - no hardcoded counts. Writes measurements.json."""
import json, pathlib, re, hashlib, collections, subprocess
H = pathlib.Path.home(); PACK = pathlib.Path(__file__).parent
ASSETS = H/"workspace/Eclipsia/Assets"
DOC06 = H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md"
mib = lambda b: round(b/1048576, 4)

# ---- Q12 Addressables ----
west = (ASSETS/"AddressableAssetsData/AssetGroups/WestCells.asset").read_text(errors='ignore')
addresses = re.findall(r'm_Address:\s*(\S+)', west)
labels = sorted(set(re.findall(r'm_Label:\s*(\S+)', west))) if 'm_Label' in west else []
schemas = []
for s in sorted((ASSETS/"AddressableAssetsData/AssetGroups/Schemas").glob('*.asset')):
    t = s.read_text(errors='ignore')
    bm = re.search(r'm_BundleMode:\s*(\d+)', t); cp = re.search(r'm_Compression:\s*(\d+)', t)
    if bm: schemas.append({'schema': s.name, 'm_BundleMode': int(bm.group(1)),
                           'm_Compression': int(cp.group(1)) if cp else None})
settings = (ASSETS/"AddressableAssetsData/AddressableAssetSettings.asset").read_text(errors='ignore')
def flag(name):
    m = re.search(rf'{name}:\s*(\d+)', settings); return int(m.group(1)) if m else None
scenes = sorted(p.name for p in (ASSETS/"Scenes/WestCells").glob('*.unity'))
scene_bytes = sum((ASSETS/"Scenes/WestCells"/n).stat().st_size for n in scenes)
pkg = json.loads((H/"workspace/Eclipsia/Packages/manifest.json").read_text())
aa_dirs = sorted(str(p.relative_to(H/"workspace/Eclipsia"))
                 for p in (H/"workspace/Eclipsia/Library/com.unity.addressables").rglob('*')
                 if p.is_dir()) if (H/"workspace/Eclipsia/Library/com.unity.addressables").exists() else []
android_aa = [d for d in aa_dirs if 'Android' in d]
content_state = sorted(str(p.relative_to(ASSETS)) for p in
                       (ASSETS/"AddressableAssetsData").rglob('addressables_content_state.bin'))
# q12-fix patch drift: still applies? features absent live?
patch = H/"workspace/studio-prep/perf-cycle1/q10q12/patch/q12-addressables-westcells.patch"
chk = subprocess.run(['git', 'apply', '--check', str(patch)],
                     cwd=H/"workspace/Eclipsia", capture_output=True, text=True)
gen = (ASSETS/"Editor/AddressablesWestCells.cs").read_text(errors='ignore')
# Resources eviction ranking: bytes by top dir + static reference count per top dir
res_root = ASSETS/"Resources"
res_files = [p for p in res_root.rglob('*') if p.is_file()]
res_bytes = sum(p.stat().st_size for p in res_files)
by_top = collections.Counter(); count_top = collections.Counter()
for p in res_files:
    top = p.relative_to(res_root).parts[0]
    by_top[top] += p.stat().st_size; count_top[top] += 1
cs_text = {}
for p in ASSETS.rglob('*.cs'):
    cs_text[str(p.relative_to(ASSETS))] = p.read_text(errors='ignore')
all_cs = "\n".join(cs_text.values())
eviction = []
for top, b in by_top.most_common():
    eviction.append({'top': top, 'bytes': b, 'mib': mib(b), 'files': count_top[top],
                     'cs_ref_mentions': all_cs.count(top + '/') + all_cs.count('"' + top + '"'),
                     'resources_load_mentions': len(re.findall(
                         r'Resources\.Load[^;]*"' + re.escape(top) + r'/', all_cs))})
q12 = {'westcells_entries': len(addresses), 'addresses': sorted(addresses),
       'expected_cells': 16, 'verdict': f"FAIL {len(addresses)}/16",
       'schemas': schemas, 'scenes_on_disk': scenes, 'scene_bytes_total': scene_bytes,
       'addressables_version': pkg['dependencies'].get('com.unity.addressables'),
       'm_BuildRemoteCatalog': flag('m_BuildRemoteCatalog'),
       'm_BuildAddressablesWithPlayerBuild': flag('m_BuildAddressablesWithPlayerBuild'),
       'android_content_dirs': android_aa, 'content_state_files': content_state,
       'q12_patch_applies_clean': chk.returncode == 0,
       'live_has_BatchGenerateAllAndBuild': 'BatchGenerateAllAndBuild' in gen,
       'live_has_PackSeparately': 'PackSeparately' in gen,
       'live_has_WorldWestShared': 'WorldWestShared' in gen,
       'resources_bytes': res_bytes, 'resources_mib': mib(res_bytes),
       'resources_eviction_ranked': eviction,
       'device': 'NOT RUN'}

# ---- Q13 lower-tier ----
doc06 = DOC06.read_text(errors='ignore')
qual = re.compile(r'BLOCKED|NOT RUN|POCO|UNVERIFIABLE|target|claim|until|never|blocked|does not prove', re.I)
viol = []
for d in sorted((H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff").rglob('*.md')):
    for i, line in enumerate(d.read_text(errors='ignore').splitlines(), 1):
        if 'most mobiles' in line.lower() or 'most-mobiles' in line.lower():
            if not qual.search(line): viol.append(f"{d.name}:{i}: {line.strip()[:160]}")
q13 = {'floor_in_doc06': 'Helio G99' in doc06,
       'floor_decided_line': next((l.strip()[:160] for l in doc06.splitlines()
                                   if 'lower-tier floor = Helio' in l), None),
       'unqualified_claim_lines': viol, 'device': 'NOT RUN', 'verdict': 'BLOCKED'}

# ---- Q14 save corpus + D4 ----
corpus_path = H/"workspace/studio-prep/perf-cycle1/q14-merged/manifest.json"
corpus = json.loads(corpus_path.read_text())
cases = corpus.get('cases', [])
def live_hits(needle):
    out = []
    for rel, t in sorted(cs_text.items()):
        for i, line in enumerate(t.splitlines(), 1):
            if needle in line:
                out.append({'file': rel, 'line': i, 'test': 'SelfTest' in rel,
                            'text': line.strip()[:140]})
    return out
banner = live_hits('sanctuary_banner_road'); millow = live_hits('millow_shrine')
awakening = live_hits('sanctuary_awakening')
case9 = next((c for c in cases if c.get('caseNumber') == 9), {})
q14 = {'corpus_caseCount': corpus.get('caseCount'), 'corpusVersion': corpus.get('corpusVersion'),
       'corpus_status': corpus.get('status'), 'seededFrom': corpus.get('seededFrom'),
       'manifest_sha256': hashlib.sha256(corpus_path.read_bytes()).hexdigest(),
       'cases_in_manifest': len(cases),
       'kinds': dict(collections.Counter(c.get('kind') for c in cases)),
       'expected_statuses': dict(collections.Counter(
           c.get('expected', {}).get('status') for c in cases)),
       'case9_id': case9.get('id'), 'case9_files': case9.get('files'),
       'banner_road_hits': banner,
       'banner_road_non_test_files': sorted({h['file'] for h in banner if not h['test']}),
       'millow_hits': millow,
       'millow_non_test_files': sorted({h['file'] for h in millow if not h['test']}),
       'awakening_non_test_files': sorted({h['file'] for h in awakening if not h['test']}),
       'decision13_in_doc06': '#13 Banner Road' in doc06 and 'demoted to shrine POI' in doc06,
       'device': 'NOT RUN'}

out = {'q12_addressables': q12, 'q13_lower_tier': q13, 'q14_save': q14,
       'doc06_sha256': hashlib.sha256(DOC06.read_bytes()).hexdigest()}
(PACK/'measurements.json').write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
