#!/usr/bin/env python3
"""Icon-set consistency validator (Eclipsia UI/UX stage).

Checks the measurable half of consistency so independent QC only judges
look/read: cell, padding, centre, binary alpha, colour count, shared
master-palette membership, duplicates, 48px coverage. Look, silhouette
meaning and style still need independent QC >=85+85 + owner verdict.
Usage: icon_consistency.py DIR [--spec icon-spec.json] [--pattern 'ai_*.png']
Exit 1 on any FAIL.
"""
import argparse, hashlib, json, pathlib, sys
from PIL import Image

def hexrgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))

def check(path, spec, palette):
    im=Image.open(path).convert("RGBA"); fails=[]
    if im.size!=(spec["cell_px"],spec["cell_px"]): fails.append(f"cell {im.size}!={spec['cell_px']}")
    px=list(im.getdata()); alphas={p[3] for p in px}
    if not alphas<=set(spec["alpha_values"]): fails.append(f"alpha {sorted(alphas)} not binary")
    colours={p[:3] for p in px if p[3]>0}
    if len(colours)>spec["max_colours_per_icon"]: fails.append(f"colours {len(colours)}>{spec['max_colours_per_icon']}")
    off=colours-palette
    if off: fails.append(f"{len(off)} colours off master palette e.g. {sorted(off)[:3]}")
    bbox=im.getbbox()
    if not bbox: fails.append("empty"); return fails
    pad=min(bbox[0],bbox[1],im.width-bbox[2],im.height-bbox[3])
    if pad<spec["padding_min_px"]: fails.append(f"padding {pad}<{spec['padding_min_px']}")
    if max(bbox[2]-bbox[0],bbox[3]-bbox[1])>spec["glyph_max_px"]: fails.append("glyph exceeds max")
    cx,cy=(bbox[0]+bbox[2])/2,(bbox[1]+bbox[3])/2
    if abs(cx-im.width/2)>spec["centre_offset_max_px"] or abs(cy-im.height/2)>spec["centre_offset_max_px"]:
        fails.append(f"off-centre ({cx},{cy})")
    small=im.resize((48,48),Image.LANCZOS)
    cov=sum(1 for p in small.getdata() if p[3]>110)/48/48
    if cov<0.08: fails.append(f"48px coverage {cov:.2f} too faint/small")
    return fails

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--spec",default=str(pathlib.Path(__file__).with_name("icon-spec.json")))
    ap.add_argument("--pattern",default="*.png"); ap.add_argument("--remap",help="write palette-remapped copies to this dir first"); a=ap.parse_args()
    spec=json.loads(pathlib.Path(a.spec).read_text()); palette={hexrgb(h) for h in spec["master_palette"]}
    files=sorted(pathlib.Path(a.dir).glob(a.pattern))
    # skip contact sheets: only cell-sized candidates are icons
    files=[f for f in files if Image.open(f).size==(spec["cell_px"],spec["cell_px"])]
    if not files: print("FAIL no 128px icons found"); return 1
    if a.remap:
        out=pathlib.Path(a.remap); out.mkdir(parents=True,exist_ok=True); pal=sorted(palette)
        for f in files:
            im=Image.open(f).convert("RGBA")
            im.putdata([min(pal,key=lambda c:sum((c[i]-p[i])**2 for i in range(3)))+(p[3],) if p[3] else (0,0,0,0) for p in im.getdata()])
            im.save(out/f.name)
        files=sorted(out.glob(a.pattern)); print(f"remapped to master palette -> {out}")
    hashes={}; bad=0
    for f in files:
        fails=check(f,spec,palette)
        h=hashlib.sha256(f.read_bytes()).hexdigest()
        if h in hashes: fails.append(f"duplicate of {hashes[h]}")
        hashes[h]=f.name
        print(("FAIL " if fails else "PASS ")+f.name+(" :: "+"; ".join(fails) if fails else ""))
        bad+=bool(fails)
    print(f"{'FAIL' if bad else 'PASS'} {len(files)-bad}/{len(files)} icons consistent")
    return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
