#!/usr/bin/env python3
"""Cycle19 verify: placed assets structure + pixel provenance."""
import hashlib, json, os, re, sys
from PIL import Image
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"../../.."))
CAST=os.path.join(ROOT,"game/assets/characters/cast_ch1")
SPLIT=os.path.join(ROOT,"game/assets/characters/split")
MF=os.path.join(ROOT,"studio/evidence/cast-millow-ford-cycle18/candidate")
EF=os.path.join(ROOT,"studio/evidence/cast-fix-cycle18/candidate")
DIRS=["s","se","e","ne","n","nw","w","sw"]; W,H=256,384
fails=[]
def check(cond,msg):
    print(("PASS " if cond else "FAIL ")+msg)
    if not cond: fails.append(msg)
def anims(path):
    txt=open(path).read()
    return re.findall(r'"name": &"([^"]+)"',txt), txt
# NPC whole + split
for sid in ("millow_repairer","ford_trader"):
    for suf in ("cast8dir_atlas.png","cast8dir_spriteframes.tres"):
        a=open(os.path.join(MF,"atlases",f"{sid}_{suf}"),"rb").read()
        b=open(os.path.join(CAST,f"{sid}_{suf}"),"rb").read()
        check(a==b,f"{sid} {suf} byte-identical to candidate")
    names,_=anims(os.path.join(CAST,f"{sid}_cast8dir_spriteframes.tres"))
    check(names==[f"{s}_{d}" for s in ("idle","talk") for d in DIRS],
          f"{sid} cast8dir 16 anims idle/talk x8")
    for state,n in (("idle",4),("talk",6)):
        names,_=anims(os.path.join(SPLIT,f"{sid}_{state}_dirhalf_spriteframes.tres"))
        check(names==[f"{state}_{d}" for d in DIRS],f"{sid} split {state} 8 anims")
        ok=True
        for half in range(2):
            page=Image.open(os.path.join(SPLIT,f"{sid}_{state}_dirhalf{half}.png")).convert("RGBA")
            if page.size!=(n*W,4*H): ok=False
            for row,d in enumerate(DIRS[half*4:(half+1)*4]):
                for f in range(n):
                    src=Image.open(os.path.join(MF,"frames",sid,state+"8",f"{sid}_{state}_{d}_{f}.png")).convert("RGBA")
                    if page.crop((f*W,row*H,(f+1)*W,(row+1)*H)).tobytes()!=src.tobytes(): ok=False
        check(ok,f"{sid} split {state} cells pixel-identical to candidate frames")
# Enemy
for sid in ("pool_acolyte","standard_remnant","battlefield_brute","corrupted_remnant_boss"):
    names,txt=anims(os.path.join(CAST,f"{sid}_core8dir_spriteframes.tres"))
    want=[f"{s}_{d}" for s in ("idle","walk","attack","hurt","death") for d in DIRS]
    check(names==want,f"{sid} core8dir 40 anims 5-state x8")
    atlas=Image.open(os.path.join(CAST,f"{sid}_core8dir_atlas.png"))
    check(atlas.size==(4096,4608),f"{sid} core atlas 4096x4608 {atlas.size}")
    for state,n in (("attack",7),("hurt",2),("death",5)):
        names,_=anims(os.path.join(SPLIT,f"{sid}_{state}_dirhalf_spriteframes.tres"))
        check(names==[f"{state}_{d}" for d in DIRS],f"{sid} split {state} 8 anims (death x8)")
        ok=True
        for half in range(2):
            page=Image.open(os.path.join(SPLIT,f"{sid}_{state}_dirhalf{half}.png")).convert("RGBA")
            if page.size!=(n*W,4*H): ok=False
            for row,d in enumerate(DIRS[half*4:(half+1)*4]):
                for f in range(n):
                    src=Image.open(os.path.join(EF,"frames",sid,state+"8",f"{sid}_{state}_{d}_{f}.png")).convert("RGBA")
                    if page.crop((f*W,row*H,(f+1)*W,(row+1)*H)).tobytes()!=src.tobytes(): ok=False
        check(ok,f"{sid} split {state} cells pixel-identical to fixed frames")
# import uids unique across game tree (new files only checked vs all)
uids={}
dup=[]
for base,_,files in os.walk(os.path.join(ROOT,"game")):
    if ".godot" in base: continue
    for fn in files:
        if fn.endswith(".import"):
            m=re.search(r'uid="(uid://[^"]+)"',open(os.path.join(base,fn),errors="ignore").read())
            if m:
                if m.group(1) in uids: dup.append((m.group(1),fn,uids[m.group(1)]))
                uids[m.group(1)]=fn
check(not dup,f"import uids unique ({len(uids)} scanned, dup={dup[:3]})")
man=json.load(open(os.path.join(CAST,"manifest.json")))
check("millow_repairer" in man["characters"] and "ford_trader" in man["characters"]
      and "cycle19" in man,"manifest cycle19 entries")
print("VERDICT","FAIL" if fails else "PASS",f"({len(fails)} fails)")
sys.exit(1 if fails else 0)
