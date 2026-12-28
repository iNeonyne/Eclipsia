#!/usr/bin/env python3
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image
ROOT=Path.home()/"workspace/your_files/ch1-env-vfx-256"
man=json.loads((ROOT/"manifest.json").read_text())
fails=[]; warns=[]; rows=[]
hashes={}
DIAMOND=(np.abs(np.arange(512)[None,:]-255.5)/256+np.abs(np.arange(256)[:,None]-127.5)/128)<=1.0
for e in man["assets"]:
    p=ROOT/e["path"]; im=Image.open(p).convert("RGBA"); a=np.array(im).astype(int)
    r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    semi=int(((al>0)&(al<255)).sum()); opaque=int((al==255).sum())
    magenta=int(((al>0)&(r>200)&(b>200)&(g<80)).sum())
    purple=int(((al>0)&(r>90)&(b>90)&(g<r*0.65)&(g<b*0.65)).sum())/max(opaque,1)
    red=int(((al>0)&(r>170)&(g<70)&(b<70)&((r-g)>110)).sum())/max(opaque,1)
    navy=int(((al>0)&(b>70)&(b>r*1.5)&(g<b*0.8)&(r<90)).sum())/max(opaque,1)
    colors=len({tuple(x) for x in a[al>0].reshape(-1,4)[::7]})
    h=hashlib.sha256(p.read_bytes()).hexdigest()[:12]
    if h in hashes: fails.append(f"{e['path']}: exact duplicate of {hashes[h]}")
    hashes[h]=e["path"]
    if semi: fails.append(f"{e['path']}: semi-alpha {semi}px")
    if magenta>20: fails.append(f"{e['path']}: magenta {magenta}px")
    if opaque==0: fails.append(f"{e['path']}: empty")
    if e["category"] in("terrain_base","terrain_transition") or "water_clean" in e["path"] or "stream_segment" in e["path"]:
        if im.size!=(512,256): fails.append(f"{e['path']}: tile size {im.size} != 512x256")
        if not np.array_equal(al==255,DIAMOND): fails.append(f"{e['path']}: opaque mask != exact diamond")
    if purple>0.001 and not any(k in e["path"] for k in("corrupt","boss","cleanse")):
        warns.append(f"{e['path']}: vivid purple {purple:.2%} outside corruption role")
    if red>0.02 and not any(k in e["path"] for k in("telegraph","boss","banner")):
        warns.append(f"{e['path']}: bright red {red:.2%} outside danger/heraldic role")
    if navy>0.10 and "banner" not in e["path"] and "night" not in e["path"]:
        warns.append(f"{e['path']}: vivid navy {navy:.2%} outside church/night role")
    rows.append({**e,"semi_alpha_px":semi,"magenta_px":magenta,"opaque_px":opaque,
                 "vivid_purple_ratio":round(purple,5),"bright_red_ratio":round(red,5),
                 "vivid_navy_ratio":round(navy,5),"sampled_colors":colors,"sha256_12":h})
# seam/hole check: 3x3 lattice union must have no transparent holes inside its convex diamond
seams={}
for name in ["grass","dirt","cobble","water","marble","corrupted"]:
    im=Image.open(ROOT/f"terrain/base_{name}_a.png").convert("RGBA")
    canvas=Image.new("RGBA",(1536,768),(0,0,0,0))
    for r in range(3):
        for c in range(3): canvas.alpha_composite(im,((r+c)*256,256+(c-r)*128))
    al=np.array(canvas)[...,3]
    yy,xx=np.mgrid[0:768,0:1536]
    inside=(np.abs(xx-767.5)/768+np.abs(yy-383.5)/384)<=0.98
    seams[f"{name}_3x3_hole_px"]=int((inside&(al==0)).sum())
# loop pop: first vs last frame diff for looping sheets/frames
loops={}
for pat in ["water/water_clean_f01.png","water/stream_segment_f01.png"]:
    last=pat.replace("f01","f08" if "water_clean" in pat else "f06")
    a=np.array(Image.open(ROOT/pat).convert("RGBA")).astype(int)
    b=np.array(Image.open(ROOT/last).convert("RGBA")).astype(int)
    loops[pat]=round(float(np.abs(a-b).mean()),2)
report={"status":"candidate - maker QC only, independent QC decides final",
        "assets":len(rows),"fails":fails,"warns":warns,"seam_mean_abs_diff":seams,
        "loop_first_last_mean_abs_diff":loops,"rows":rows}
(ROOT/"qc-report.json").write_text(json.dumps(report,indent=1))
print(f"assets={len(rows)} fails={len(fails)} warns={len(warns)}")
for f in fails: print("FAIL",f)
for w in warns: print("WARN",w)
print("seams",seams); print("loops",loops)
