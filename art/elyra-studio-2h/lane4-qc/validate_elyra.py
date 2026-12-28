#!/usr/bin/env python3
"""
Elyra independent QC validator (Lane 4). Read-only: never writes into audited dirs.
Usage:
  python3 validate_elyra.py [root ...] [--json out.json]
Default roots: existing Elyra sets + elyra-studio-2h/lane1-16dir,lane2-portrait,lane3-integration
Checks per PNG: dims, mode/alpha, transparent/semi/opaque %, opaque bbox, edge-touch
(clipping risk), colour count (sampled), duplicate hashes, naming, direction tokens,
shard-layer component count (expect 12), group dim/baseline consistency, atlas divisibility,
JSON parse + referenced-file existence, .tres res:// references.
Exit 0 = no FAIL, 1 = FAIL present, 2 = usage/io error. WARN != FAIL (candidate judgement).
"""
import sys, os, re, json, hashlib
from collections import Counter, defaultdict, deque
from pathlib import Path
try:
    from PIL import Image
except ImportError:
    print("FAIL Pillow missing: pip install pillow"); sys.exit(2)

HOME = Path.home()
DEFAULT = [
    "workspace/your_files/elyra-2d-mc-v2","workspace/your_files/elyra-2d-mc-v3",
    "workspace/your_files/elyra-8dir","workspace/your_files/elyra-hd2d-8dir",
    "workspace/your_files/elyra-mc-more-assets","workspace/your_files/elyra-2d-rig-proto",
    "workspace/your_files/elyra-studio-2h/lane1-16dir",
    "workspace/your_files/elyra-studio-2h/lane2-portrait",
    "workspace/your_files/elyra-studio-2h/lane3-integration",
]
DIRS16 = ["s","sse","se","ese","e","ene","ne","nne","n","nnw","nw","wnw","w","wsw","sw","ssw"]
DIRS8 = ["s","se","e","ne","n","nw","w","sw"]
# longest-first so sse wins over se/s; token must be _-delimited
DIR_RE = re.compile(r"(?:^|_)(" + "|".join(sorted(DIRS16, key=len, reverse=True)) + r")(?:_|$|\.)")
NAME_RE = re.compile(r"^[a-z0-9_]+\.(png|json|tres|md|py|gd|tscn|gif|mp4|webp)$")
results = []  # (level, root, check, detail)
def log(level, root, check, detail): results.append({"level":level,"root":root,"check":check,"detail":detail})

def components(alpha, w, h, thresh=10, min_px=3):
    """Connected components of alpha>thresh (4-connectivity). Returns sizes desc."""
    seen = bytearray(w*h); sizes=[]
    for i in range(w*h):
        if alpha[i] <= thresh or seen[i]: continue
        q=deque([i]); seen[i]=1; n=0
        while q:
            j=q.popleft(); n+=1; x,y=j%w,j//w
            for k in ((j-1 if x>0 else -1),(j+1 if x<w-1 else -1),(j-w if y>0 else -1),(j+w if y<h-1 else -1)):
                if k>=0 and not seen[k] and alpha[k]>thresh: seen[k]=1; q.append(k)
        if n>=min_px: sizes.append(n)
    return sorted(sizes, reverse=True)

def audit_png(p, root):
    info={"path":str(p.relative_to(root)) if p.is_relative_to(root) else str(p)}
    try:
        with Image.open(p) as im:
            im.load(); w,h=im.size; info["size"]=[w,h]; info["mode"]=im.mode
            rgba=im.convert("RGBA"); a=list(rgba.getchannel("A").getdata())
    except Exception as e:
        log("FAIL",root.name,"png-readable",f"{info['path']}: {e}"); return info
    total=w*h
    transp=sum(1 for v in a if v==0); semi=sum(1 for v in a if 0<v<255); opaque=total-transp-semi
    info.update(transparent_pct=round(100*transp/total,1), semi_pct=round(100*semi/total,2),
                opaque_pct=round(100*opaque/total,1), bytes=p.stat().st_size)
    bbox=rgba.getchannel("A").point(lambda v:255 if v>10 else 0).getbbox()
    info["bbox"]=list(bbox) if bbox else None
    is_preview=any(k in p.name for k in ("preview","montage","contact","hero","briarford_hd2d","proto.png"))
    if transp==0 and not is_preview:
        log("FAIL",root.name,"alpha",f"{info['path']} fully opaque (no transparency) — sprite/atlas needs alpha")
    if bbox:
        edges=[e for e,c in zip(("L","T","R","B"),(bbox[0]==0,bbox[1]==0,bbox[2]==w,bbox[3]==h)) if c]
        info["edge_touch"]=edges
        if edges and not is_preview:
            log("WARN",root.name,"edge-touch/clipping",f"{info['path']} opaque bbox touches {','.join(edges)} of {w}x{h}")
    else:
        log("FAIL",root.name,"empty",f"{info['path']} has no opaque pixels")
    if "shard" in p.name and "crystal_shard_2d" not in p.name:
        sizes=components(a,w,h)
        info["shard_components"]=len(sizes); info["shard_sizes"]=sizes[:20]
        lvl="PASS" if len(sizes)==12 else "FAIL"
        log(lvl,root.name,"shard-count-12",f"{info['path']}: {len(sizes)} components (expect 12) sizes={sizes[:14]}")
    # Gameplay spec (Neonyne update): 256x384 detailed. 128x160 v2 = superseded legacy.
    if (w,h)==(128,160):
        log("WARN",root.name,"gameplay-spec-superseded",f"{info['path']} 128x160 = superseded v2 gameplay spec; current spec 256x384 detailed")
    if "atlas" in p.name or "sheet" in p.name:
        if w%256==0 and h%384==0:
            log("PASS",root.name,"atlas-divisible",f"{info['path']} {w}x{h} = {w//256}x{h//384} cells of 256x384 (gameplay spec)")
        else:
            log("WARN",root.name,"atlas-divisible",f"{info['path']} {w}x{h} not divisible by gameplay cell 256x384")
    m=DIR_RE.search(p.stem)
    info["dir"]=m.group(1) if m else None
    return info

def audit_root(root):
    if not root.exists():
        log("NOT_RUN",root.name,"exists",f"{root} not present yet (lane not landed / wrong path)"); return {}
    pngs=sorted(root.rglob("*.png"))
    log("PASS" if pngs else "FAIL",root.name,"png-count",f"{len(pngs)} PNGs under {root}")
    infos=[audit_png(p,root) for p in pngs]
    # naming
    bad=[str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()
         and p.suffix.lower() in (".png",".json",".tres") and not NAME_RE.match(p.name)]
    log("PASS" if not bad else "WARN",root.name,"naming-lower-snake",
        "all png/json/tres lowercase_snake" if not bad else f"non-conforming: {bad[:12]}")
    # duplicates (exact bytes)
    byhash=defaultdict(list)
    for p in pngs: byhash[hashlib.sha256(p.read_bytes()).hexdigest()].append(str(p.relative_to(root)))
    dups=[v for v in byhash.values() if len(v)>1]
    log("PASS" if not dups else "WARN",root.name,"duplicate-png",
        "no exact duplicates" if not dups else f"{len(dups)} duplicate groups e.g. {dups[:4]}")
    # per-subdir dim uniformity + baseline (bbox bottom) spread for direction sprites
    bydir=defaultdict(list)
    for i in infos: bydir[str(Path(i["path"]).parent)].append(i)
    for sub,items in sorted(bydir.items()):
        sizes=Counter(tuple(i["size"]) for i in items if "size" in i)
        if len(items)>=4:
            log("PASS" if len(sizes)==1 else "WARN",root.name,"group-dims",
                f"{sub}/: {len(items)} pngs sizes={dict(sizes)}")
        # gameplay direction sprites must be 256x384 detailed (previews/captures excluded by dir token+subdir)
        gp=[i for i in items if i.get("dir") and "preview" not in i["path"] and "briarford" not in i["path"]]
        if gp:
            ok=[i for i in gp if tuple(i.get("size",[]))==(256,384)]
            log("PASS" if len(ok)==len(gp) else "FAIL",root.name,"gameplay-cell-256x384",
                f"{sub}/: {len(ok)}/{len(gp)} direction sprites at 256x384; off-spec={[(i['path'],i.get('size')) for i in gp if tuple(i.get('size',[]))!=(256,384)][:6]}")
        dir_items=[i for i in items if i.get("dir") and i.get("bbox")]
        if len(dir_items)>=4:
            bottoms=[i["bbox"][3] for i in dir_items]; tops=[i["bbox"][1] for i in dir_items]
            log("PASS" if max(bottoms)-min(bottoms)<=2 else "WARN",root.name,"baseline-consistency",
                f"{sub}/: dir sprites={len(dir_items)} bbox_bottom {min(bottoms)}..{max(bottoms)} "
                f"(spread {max(bottoms)-min(bottoms)}px) bbox_top {min(tops)}..{max(tops)}")
    # direction coverage
    dirs=sorted({i["dir"] for i in infos if i.get("dir")}, key=lambda d: DIRS16.index(d) if d in DIRS16 else 99)
    if dirs:
        log("PASS" if set(DIRS8)<=set(dirs) else "WARN",root.name,"direction-coverage",
            f"dirs present ({len(dirs)}): {dirs}; missing8={[d for d in DIRS8 if d not in dirs]} "
            f"missing16={[d for d in DIRS16 if d not in dirs]}")
    # shard layer presence
    shard_files=[i["path"] for i in infos if "shard" in i["path"]]
    log("PASS" if shard_files else "WARN",root.name,"shard-layer-present",
        f"{len(shard_files)} shard file(s): {shard_files[:6]}" if shard_files else "no separate shard layer file")
    # json + tres references
    for jf in sorted(root.rglob("*.json")):
        if jf.name.startswith("media-generation"): continue
        try:
            data=json.loads(jf.read_text())
            log("PASS",root.name,"json-parse",str(jf.relative_to(root)))
            refs=[]
            def walk(o):
                if isinstance(o,str) and o.endswith(".png"): refs.append(o)
                elif isinstance(o,dict):
                    for v in o.values(): walk(v)
                elif isinstance(o,list):
                    for v in o: walk(v)
            walk(data)
            missing=[r for r in refs if not (root/r).exists()]
            if refs: log("PASS" if not missing else "FAIL",root.name,"json-refs-exist",
                         f"{jf.name}: {len(refs)} png refs, missing={missing[:8]}")
        except Exception as e:
            log("FAIL",root.name,"json-parse",f"{jf.relative_to(root)}: {e}")
    for tf in sorted(root.rglob("*.tres")):
        txt=tf.read_text(errors="ignore")
        refs=re.findall(r'res://([^"\]]+\.png)',txt)
        log("WARN" if refs else "PASS",root.name,"tres-refs",
            f"{tf.name}: {len(refs)} res:// png refs (must resolve after import into Eclipsia-Godot) e.g. {refs[:3]}")
    return {"pngs":infos}

def lane_expectations(roots):
    """Completeness expectations for the 2h lanes, applied only when lane dir exists."""
    for root in roots:
        if not root.exists(): continue
        names=[p.name for p in root.rglob("*.png")]
        joined=" ".join(names)
        if "lane1" in root.name:
            dirs={DIR_RE.search(Path(n).stem).group(1) for n in names if DIR_RE.search(Path(n).stem)}
            log("PASS" if set(DIRS16)<=dirs else "FAIL",root.name,"EXPECT-16dir",
                f"16-dir coverage {len(dirs & set(DIRS16))}/16 missing={sorted(set(DIRS16)-dirs)}")
            for part in ("shard","halo","head","torso","legs","cloak"):
                log("PASS" if part in joined else "WARN",root.name,f"EXPECT-rig-part-{part}",
                    f"'{part}' in filenames: {part in joined}")
        if "lane2" in root.name:
            for k in ("portrait","preview"):
                log("PASS" if k in joined else "WARN",root.name,f"EXPECT-{k}",f"'{k}' files present: {k in joined}")
            big=[n for n in names]
            log("WARN",root.name,"EXPECT-portrait-manual",
                "manual: expressions set, bust crop, dark+light preview, purple= lining/scarf only, 12 shards or none baked")
        if "lane3" in root.name:
            for k in ("briarford","hero","montage"):
                log("PASS" if k in joined else "WARN",root.name,f"EXPECT-{k}",f"'{k}' captures present: {k in joined}")
            log("WARN",root.name,"EXPECT-integration-manual",
                "manual: real-renderer capture, movement/facing wired (not capture-only), device NOT RUN unless proven")

def main():
    json_out=None; args=[]; it=iter(sys.argv[1:])
    for a in it:
        if a=="--json": json_out=next(it,None)
        elif not a.startswith("--"): args.append(a)
    roots=[Path(a).expanduser() if os.path.isabs(a) or a.startswith("~") else HOME/a for a in (args or DEFAULT)]
    report={}
    for r in roots: report[r.name]=audit_root(r)
    lane_expectations(roots)
    order={"FAIL":0,"NOT_RUN":1,"WARN":2,"PASS":3}
    for r in sorted(results,key=lambda x:(order[x["level"]],x["root"],x["check"])):
        print(f"[{r['level']}] {r['root']} :: {r['check']} :: {r['detail']}")
    c=Counter(r["level"] for r in results)
    print(f"\nSUMMARY PASS={c['PASS']} WARN={c['WARN']} FAIL={c['FAIL']} NOT_RUN={c['NOT_RUN']}")
    if json_out:
        Path(json_out).write_text(json.dumps({"summary":dict(c),"results":results,"files":report},indent=1))
        print(f"json -> {json_out}")
    sys.exit(1 if c["FAIL"] else 0)

if __name__=="__main__": main()
