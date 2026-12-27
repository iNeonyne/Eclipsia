#!/usr/bin/env python3
"""Measured Q-5 VFX sheet validator (maker evidence, not QC).
Checks: hard alpha {0,255}; no empty frames; cell margins > 0;
colour law per sheet (red only in hurt row, purple only in
corruption sheets/rows, friendly sheets 0 red + 0 purple);
peak frame = max opaque px for one-shot rows (hurt peak f0);
combo rows silhouette-distinct (pairwise pixel diff > 15%);
sheet width <= 3072 (Android cap). Exit 1 on any failure."""
import os, sys
from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), "..", "Assets",
                    "Resources", "Production", "VFX")
# file, cellW, cellH, rows, cols, {row: peak or None(loop/static)}
SHEETS = {
 "VFX_Q5DawnbrandArc_Sheet.png": (384,320,1,8,{0:3}),
 "VFX_Q5DualBladeRibbons_Sheet.png": (384,320,4,6,{0:2,1:2,2:2,3:2}),
 "VFX_Q5HitSpark_Sheet.png": (256,256,4,6,{0:1,1:1,2:1,3:0}),
 "VFX_Q5HealRing_Sheet.png": (384,320,2,8,{0:None,1:None}),
 "VFX_Q5SanctuaryCleanse_Sheet.png": (384,320,2,8,{0:0,1:7}),
 "VFX_Q5BossImpact_Sheet.png": (512,320,2,6,{0:1,1:1}),
 "VFX_Q5DashTrail_Sheet.png": (384,192,1,6,{0:0}),
 "VFX_Q5Ambient_Sheet.png": (256,256,3,6,{0:None,1:None,2:None}),
 "VFX_Q5Staging_Sheet.png": (256,256,6,6,
    {0:None,1:0,2:2,3:2,4:None,5:None}),
}
# rows allowed red / purple pixels: (file,row)
RED_OK = {("VFX_Q5HitSpark_Sheet.png",3)}
PUR_OK = {("VFX_Q5BossImpact_Sheet.png",0),
          ("VFX_Q5BossImpact_Sheet.png",1),
          ("VFX_Q5SanctuaryCleanse_Sheet.png",0)}

def is_red(p): return p[3]>0 and p[0]>150 and p[1]<110 and p[2]<110
def is_purple(p): return p[3]>0 and p[2]>120 and p[0]>60 and p[1]<110

fails = []
for name,(cw,ch,rows,cols,peaks) in SHEETS.items():
    im = Image.open(os.path.join(ROOT,name)).convert("RGBA")
    if im.size != (cw*cols, ch*rows):
        fails.append(f"{name}: size {im.size} != {(cw*cols,ch*rows)}")
    if im.width > 3072:
        fails.append(f"{name}: width {im.width} > 3072 Android cap")
    for r in range(rows):
        opaque = []
        for c in range(cols):
            cell = im.crop((c*cw, r*ch, (c+1)*cw, (r+1)*ch))
            px = list(cell.getdata())
            alphas = {p[3] for p in px}
            if not alphas <= {0,255}:
                fails.append(f"{name} r{r}c{c}: alpha {sorted(alphas)}")
            n = sum(1 for p in px if p[3]>0)
            opaque.append(n)
            if n == 0:
                fails.append(f"{name} r{r}c{c}: empty frame")
            bbox = cell.getchannel("A").getbbox()
            if bbox and (bbox[0]<=0 or bbox[1]<=0
                         or bbox[2]>=cw or bbox[3]>=ch):
                fails.append(f"{name} r{r}c{c}: touches cell edge {bbox}")
            if (name,r) not in RED_OK and any(is_red(p) for p in px):
                fails.append(f"{name} r{r}c{c}: red outside danger/hurt")
            if (name,r) not in PUR_OK and any(is_purple(p) for p in px):
                fails.append(f"{name} r{r}c{c}: purple outside corruption")
        peak = peaks.get(r)
        if peak is not None and opaque.index(max(opaque)) != peak:
            fails.append(f"{name} r{r}: measured peak f"
                         f"{opaque.index(max(opaque))} != claimed f{peak}"
                         f" opaque={opaque}")
        print(f"{name} row{r} opaque={opaque}")

# Combo silhouette distinction at peak frame f2.
im = Image.open(os.path.join(
    ROOT,"VFX_Q5DualBladeRibbons_Sheet.png")).convert("RGBA")
cells = [im.crop((2*384, r*320, 3*384, (r+1)*320)) for r in range(4)]
for a in range(4):
    for b in range(a+1,4):
        pa, pb = list(cells[a].getdata()), list(cells[b].getdata())
        diff = sum(1 for x,y in zip(pa,pb) if (x[3]>0)!=(y[3]>0))
        union = sum(1 for x,y in zip(pa,pb) if x[3]>0 or y[3]>0)
        ratio = diff/max(1,union)
        print(f"ribbons row{a} vs row{b}: silhouette diff {ratio:.2%}")
        if ratio < 0.15:
            fails.append(f"ribbons rows {a}/{b} too similar {ratio:.2%}")

if fails:
    print("FAIL"); [print(" ",x) for x in fails]; sys.exit(1)
print("PASS: Q5 sheets measured (maker evidence, QC still owed)")
