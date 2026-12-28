import json,pathlib,re,struct,hashlib,collections,csv
H=pathlib.Path.home(); PACK=H/"workspace/your_files/cycle7-perf-docs"
sha=lambda b:hashlib.sha256(b).hexdigest()
# Docs manifest fresh
c6=json.loads((H/"workspace/your_files/cycle6-perf-docs/docs-space/manifest-cycle6.json").read_text())
docs=[]; changed=[];match=[];drift=[]
for d in c6['docs']:
    e={k:d[k] for k in ('slug','tab','title','sourcePath','sortOrder','seedBytes','seedSha256')}
    if d['slug']=='skills-summary':
        e.update(action='regenerate',cycle7Status='regenerate'); docs.append(e); continue
    p=pathlib.Path(d['sourcePath'].replace('~/',str(H)+'/')); b=p.read_bytes()
    e.update(action='replace-verbatim' if sha(b)!=d['seedSha256'] else 'keep-verbatim-match-seed',
             cycle7Bytes=len(b),cycle7Sha256=sha(b),
             cycle7Status='changed-vs-seed28' if sha(b)!=d['seedSha256'] else 'match-seed',
             driftVsCycle6=sha(b)!=d.get('cycle6Sha256'))
    (changed if e['cycle7Status'].startswith('changed') else match).append(d['slug'])
    if e['driftVsCycle6']: drift.append(d['slug'])
    docs.append(e)
skills=[]
for p in sorted((H/"workspace/custom-skills").glob("*/SKILL.md")):
    b=p.read_bytes(); skills.append({'skill':p.parent.name,'path':f"~/workspace/custom-skills/{p.parent.name}/SKILL.md",'bytes':len(b),'sha256':sha(b),
      'skillYaml':(p.parent/'skill.yaml').exists()})
man={'pack':'cycle7-perf-docs/docs-space','date':'2026-12-27','spaceSlug':'eclipsia-docs',
 'seedVersionInSpace_assumed':28,'proposedSeedVersion':29,
 'seedVersionRule':'VERIFY live seed version at apply; proposed = live+1 (29 only if live is still 28). 28 is a VERSION, not a doc count.',
 'denominators':{'docsInSeed28':len(docs),'fileBacked':len(docs)-1,'regenerate':1,'changedVsSeed28':len(changed),'matchSeed':len(match),
   'check':'changed+match+regenerate must equal docsInSeed28','docsAfterApply':len(docs)+1,'addedStatusSlug':'status-2026-12-27',
   'customSkillsOnDisk':len(skills),'skillsSummarySeedTitleSays':4},
 'changedSlugs':changed,'matchSlugs':match,'driftVsCycle6Slugs':drift,
 'fileBackedByteTotal':sum(d.get('cycle7Bytes',0) for d in docs),
 'skillsSummaryInputs':skills,'docs':docs,
 'removedSlugs':['rework-proposal'],
 'statusCard':{'slug':'status-2026-12-27','tab':'progress','title':'Status — 2026-12-27 (Cycle 7)','sortOrderPerTab':0,
   'sortOrderGlobalFallback':26,'sortRule':'Use 0 ONLY if sortOrder is per-tab (progress docs are 24,25 so 0 is first-in-tab, no tie). If sortOrder is global, 0 collides with readme — use 26 (append) and rely on tab pinning, or shift progress/changelog. Coordinator checks seed sort semantics before apply; record choice in DATA-PLAN.'}}
(PACK/'docs-space/manifest-cycle7.json').write_text(json.dumps(man,indent=1))
print(json.dumps({k:man[k] for k in ('denominators','changedSlugs','matchSlugs','driftVsCycle6Slugs','fileBackedByteTotal')},indent=1))
print('skills',[(s['skill'],s['bytes'],s['skillYaml']) for s in skills])
# Perf live measure (reuse cycle6 method, parsed)
ASSETS=H/"workspace/Eclipsia/Assets"; root=ASSETS/"Resources/Production256"
def dims(p):
    h=p.read_bytes()[:24]; return struct.unpack('>II',h[16:24])
def meta(png):
    mp=pathlib.Path(str(png)+'.meta')
    if not mp.exists(): return {}
    t=mp.read_text(errors='ignore'); m=re.search(r'buildTarget: Android\n(.*?)(?=\n  - buildTarget:|\Z)',t,re.S); blk=m.group(1) if m else ''
    o={}
    for k in ('maxTextureSize','textureFormat'):
        mm=re.search(rf'{k}: (-?\d+)',blk); o[k]=int(mm.group(1)) if mm else None
    return o
BPP={48:1.0,50:16/36,4:4.0}; rows=[]; px=0
for p in sorted(root.rglob('*.png')):
    w,h=dims(p); px+=w*h; am=meta(p); rel=str(p.relative_to(root))
    cls=rel.split('/')[0] if '/' in rel else p.name.split('_')[0]
    fmt=am.get('textureFormat'); bpp=BPP.get(fmt,4.0)
    scale=min(1.0,am['maxTextureSize']/max(w,h)) if am.get('maxTextureSize') else 1.0
    rows.append({'file':rel,'class':cls,'w':w,'h':h,'px':w*h,'androidFormat':fmt,'maxTextureSize':am.get('maxTextureSize'),
      'astc4MiB':round(w*h/1048576,4),'metaFormatMiB':round(w*h*bpp/1048576,4),
      'afterDownscaleMiB':round(w*scale*h*scale*bpp/1048576,4),'downscaleRisk':bool(am.get('maxTextureSize') and max(w,h)>am['maxTextureSize'])})
mib=lambda b:round(b/1048576,4)
doc06=(H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md").read_text(errors='ignore')
bud=re.search(r'textures\+RT\+transient ≤(\d+) MiB hard / (\d+) target \(textures alone ≤(\d+)/(\d+)\)',doc06)
planned=re.search(r'enemies ([\d.]+)≤(\d+).*?boss\+FX ([\d.]+)≤(\d+)',doc06,re.S)
west=(ASSETS/"AddressableAssetsData/AssetGroups/WestCells.asset").read_text(errors='ignore')
schemas=[]
for s in sorted((ASSETS/"AddressableAssetsData/AssetGroups/Schemas").glob('*.asset')):
    mm=re.search(r'm_BundleMode: (\d+)',s.read_text(errors='ignore'))
    if mm: schemas.append({'schema':s.name,'m_BundleMode':int(mm.group(1))})
res_files=[p for p in (ASSETS/"Resources").rglob('*') if p.is_file()]
res_bytes=sum(p.stat().st_size for p in res_files)
# Resources top files + static name-reference count in .cs/.asset/.prefab/.unity (bounded text scan)
texts=[]
for ext in ('*.cs','*.asset','*.prefab','*.unity'):
    for p in ASSETS.rglob(ext):
        try: texts.append(p.read_text(errors='ignore'))
        except: pass
blob='\n'.join(texts)
top_res=sorted(res_files,key=lambda p:-p.stat().st_size)[:25]
evict=[{'file':str(p.relative_to(ASSETS/"Resources")),'bytes':p.stat().st_size,'mib':mib(p.stat().st_size),
        'stemRefsInTextAssets':blob.count(p.stem)} for p in top_res]
byclass={}
for r in rows:
    c=byclass.setdefault(r['class'],{'count':0,'astc4MiB':0,'metaMiB':0,'afterDownscaleMiB':0,'downscaleRisk':0,'formats':collections.Counter()})
    c['count']+=1;c['astc4MiB']+=r['astc4MiB'];c['metaMiB']+=r['metaFormatMiB'];c['afterDownscaleMiB']+=r['afterDownscaleMiB']
    c['downscaleRisk']+=r['downscaleRisk'];c['formats'][str(r['androidFormat'])]+=1
for c in byclass.values():
    for k in ('astc4MiB','metaMiB','afterDownscaleMiB'): c[k]=round(c[k],4)
    c['formats']=dict(c['formats'])
cum=0;fit80=0
for r in sorted(rows,key=lambda x:-x['afterDownscaleMiB']):
    if cum+r['afterDownscaleMiB']<=80: cum+=r['afterDownscaleMiB'];fit80+=1
meas={'date':'2026-12-27','provenance':'live tree parsed PNG IHDR + .meta Android block; device/PSS/Unity-encoder NOT RUN',
 'q10':{'pngCount':len(rows),'totalPx':px,'rgbaMiB':mib(px*4),'astc4AllResidentMiB':mib(px),'astc6AllResidentMiB':mib(px*16/36),
   'metaFormatMiB':round(sum(r['px']*BPP.get(r['androidFormat'],4.0) for r in rows)/1048576,4),'afterDownscaleMiB':round(sum(r['px']*(min(1.0,r['maxTextureSize']/max(r['w'],r['h']))**2 if r['maxTextureSize'] else 1)*BPP.get(r['androidFormat'],4.0) for r in rows)/1048576,4),
   'formatCounts':dict(collections.Counter(str(r['androidFormat']) for r in rows)),
   'downscaleRiskCount':sum(r['downscaleRisk'] for r in rows),'byClass':byclass,
   'top20AfterDownscale':sorted(rows,key=lambda x:-x['afterDownscaleMiB'])[:20]},
 'q11':{'budgetsDoc06':{'totalHard':int(bud.group(1)),'totalTarget':int(bud.group(2)),'texHard':int(bud.group(3)),'texTarget':int(bud.group(4))} if bud else None,
   'plannedEnemiesMiB':float(planned.group(1)) if planned else None,'plannedEnemiesCapMiB':int(planned.group(2)) if planned else None,
   'plannedBossFxMiB':float(planned.group(3)) if planned else None,'plannedBossFxCapMiB':int(planned.group(4)) if planned else None,
   'plannedProvenance':'planned/packed-sim, synthetic, conditional ASTC4+NPOT atlas; POT-forced boss 16.0>13 FAIL (doc06)',
   'historical149_1':'149.1 MiB = Production256 38 sheets recursive effective ASTC (doc06 Q-7/Q-11 S4 denominator), NOT current 1098-PNG tree, NOT Resources bytes',
   'allResidentVerdictVsTexHard80':'FAIL','greedyLargestFirstSheetsFitting80MiB_afterDownscale':fit80,'greedyMiB':round(cum,4),
   'greedyNote':'illustrative bound only (largest-first packing), not a residency plan'},
 'q12':{'westCellsEntries':len(re.findall(r'm_Address:',west)),'westCellsDenominator':16,'schemas':schemas,
   'resourcesBytes':res_bytes,'resourcesMiB':mib(res_bytes),'resourcesFileCount':len(res_files),'top25ResourcesEvictionCandidates':evict},
 'doc06':{'bytes':len(doc06.encode()),'sha256':sha((H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md").read_bytes()),
   'mirrorIdentical':(H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md").read_bytes()==(H/"workspace/ruinlight-design/roadmap.md").read_bytes(),
   'licenceFixedActiveOccurrences':doc06.count('licence fixed/active'),'headlessLicenceBlockedOccurrences':doc06.count('headless licence BLOCKED')}}
(PACK/'measurements.json').write_text(json.dumps(meas,indent=1))
with open(PACK/'perf/q10-registry.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(sorted(rows,key=lambda x:-x['afterDownscaleMiB']))
print(json.dumps({k:meas[k] for k in ('q10','q11','q12','doc06') if k!='q10'},indent=1)[:3000])
print('q10',{k:v for k,v in meas['q10'].items() if k not in ('byClass','top20AfterDownscale')})
print('byClass',json.dumps(byclass,indent=1))
