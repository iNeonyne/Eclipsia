#!/usr/bin/env python3
"""Validate hd2d-cast pack: cell/foot/alpha/palette/hashes/strips/layers."""
import hashlib, json, os, sys
from PIL import Image
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(open(os.path.join(OUT,"manifest.json")))
pal = {tuple(bytes.fromhex(h[1:])) for h in json.load(open(os.path.join(OUT,"palette.json")))["hex"]}
fails, notes = [], []
hashes = {}
for e in man["entries"]:
    p = os.path.join(OUT, e["file"]); im = Image.open(p).convert("RGBA")
    if list(im.size) != man["cell"]: fails.append(f'{e["id"]} cell {im.size}')
    alphas = set(im.getchannel("A").getdata())
    if not alphas <= {0,255}: fails.append(f'{e["id"]} non-binary alpha {alphas}')
    bb = im.getchannel("A").getbbox()
    if bb[3] != man["foot_y"]: fails.append(f'{e["id"]} foot {bb[3]} != {man["foot_y"]}')
    if list(bb) != e["bbox"]: fails.append(f'{e["id"]} bbox mismatch')
    h = hashlib.sha256(open(p,'rb').read()).hexdigest()
    if h != e["sha256"]: fails.append(f'{e["id"]} sha mismatch')
    if h in hashes: fails.append(f'{e["id"]} duplicate of {hashes[h]}')
    hashes[h] = e["id"]
    if h == e["source_sha256"]: fails.append(f'{e["id"]} identical to source (duplicate)')
    cols = {c[:3] for c in im.getdata() if c[3] > 0}
    if e["kind"] != "townsfolk_variant" and not cols <= pal:
        fails.append(f'{e["id"]} {len(cols-pal)} colours outside shared palette')
    for s in e["strips"]:
        sim = Image.open(os.path.join(OUT,s))
        if sim.size != (1536,512): fails.append(f'{s} size {sim.size}')
    if e["layers"]:
        stack = Image.new("RGBA", im.size, (0,0,0,0))
        for name in ("legs","torso","head"):
            stack.alpha_composite(Image.open(os.path.join(OUT,e["layers"][name])).convert("RGBA"))
        if stack.getchannel("A").getbbox() != bb:
            fails.append(f'{e["id"]} layer stack bbox != sprite bbox')
    if e["emissive"]:
        em = Image.open(os.path.join(OUT,e["emissive"])).convert("RGBA")
        n = sum(1 for a in em.getchannel("A").getdata() if a)
        notes.append(f'{e["id"]} emissive px {n}')
        if n == 0: fails.append(f'{e["id"]} emissive empty')
print(f'entries {len(man["entries"])} palette {len(pal)}')
print("\n".join(notes))
if fails:
    print("FAIL"); [print(" -",f) for f in fails]; sys.exit(1)
print("PASS all checks")
