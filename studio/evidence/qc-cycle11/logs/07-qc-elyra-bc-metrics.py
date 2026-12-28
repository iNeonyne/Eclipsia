#!/usr/bin/env python3
"""Independent QC cycle11: recompute Elyra B/C metrics from PNGs only.
Definitions copied from validator/build-script docs, not imported."""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path("studio/evidence/elyra-pixel-bc-cycle11")
claim = json.loads((BASE / "metrics.json").read_text())["poses"]
CORE_COLOURS = {(17,102,204),(53,182,255),(191,239,255),(150,200,235)}

def load(name):
    return np.array(Image.open(BASE / name).convert("RGBA"))

all_ok = True
for pose in "BC":
    comp = load(f"elyra_idle{pose}_candidate_256x384.png")
    R,G,B,A = [comp[:,:,i].astype(int) for i in range(4)]
    op = A > 128
    ys,xs = np.where(op)
    cols = {tuple(p) for p in comp[op][:,:3]}
    purple = op & (R>50) & (B>R+10) & (B>G+30) & (R>G)
    white = op & (R>200) & (G>200) & (B>200)
    navy = op & (B>=50) & (B>R+25) & (B>G+15) & (R<100) & (G<120) & (R<=G+10)
    blue = op & (B>100) & (B>R+40) & (B>G+25) & (R<=G+10)
    core = op & np.isin(comp[:,:,:3].view([('',comp.dtype)]*3).squeeze(-1),
                        np.array(list(CORE_COLOURS),dtype=comp.dtype).view([('',comp.dtype)]*3).squeeze(-1))
    cys,cxs = np.where(core)
    gold = op & (R>90) & (G>50) & (B<R-40) & (R>G+15) & (G>B+45)
    dress_gold_after = int(gold[89:,:].sum())
    layers = {}
    masks = {}
    for name in ("body","halo","crystals12"):
        m = load(f"elyra_idle{pose}_{name}_256x384.png")[:,:,3] > 128
        masks[name] = m; layers[name] = int(m.sum())
    union = masks["body"]|masks["halo"]|masks["crystals12"]
    overlaps = int((masks["body"]&masks["halo"]).sum()+(masks["body"]&masks["crystals12"]).sum()+(masks["halo"]&masks["crystals12"]).sum())
    # exact RGBA reconstruction: layers painted body, halo, crystals
    recon = np.zeros_like(comp)
    for name in ("body","halo","crystals12"):
        lay = load(f"elyra_idle{pose}_{name}_256x384.png")
        m = lay[:,:,3] > 128
        recon[m] = lay[m]
    recon_diff = int((np.any(recon != comp, axis=2)).sum())
    for conn,struct in ((4,np.array([[0,1,0],[1,1,1],[0,1,0]])),(8,np.ones((3,3),int))):
        lab,n = ndimage.label(masks["crystals12"], structure=struct)
        sizes = sorted((int((lab==i).sum()) for i in range(1,n+1)), reverse=True)
        print(f"{pose} crystal components conn{conn}: n={n} sizes={sizes}")
    lab,n = ndimage.label(blue, structure=np.ones((3,3),int))
    bsizes = sorted((int((lab==i).sum()) for i in range(1,n+1)), reverse=True)
    got = {
        "cell": [comp.shape[1], comp.shape[0]],
        "bbox": [int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],
        "feet_baseline": int(ys.max()), "opaque_px": int(op.sum()),
        "semi_transparent_px": int(((A>0)&(A<255)).sum()),
        "opaque_colours": len(cols),
        "purple_pct": round(100*purple.sum()/op.sum(),2),
        "white_pct": round(100*white.sum()/op.sum(),2),
        "navy_px": int(navy.sum()), "blue_px": int(blue.sum()),
        "blue_components_8conn": bsizes,
        "blue_core_plus_glow_px": int(core.sum()),
        "core_bbox_incl": [int(cxs.min()),int(cys.min()),int(cxs.max()),int(cys.max())],
        "dress_gold_px_after": dress_gold_after,
        "layer_px": layers, "layer_overlaps_px": overlaps,
        "layer_union_eq_composite_alpha": bool((union==op).all()),
        "layer_rgba_reconstruction_diff_px": recon_diff,
        "crystal_left_px": int(masks["crystals12"][:,:128].sum()),
        "crystal_right_px": int(masks["crystals12"][:,128:].sum()),
    }
    print(f"== {pose} measured ==")
    print(json.dumps(got, indent=1))
    c = claim[pose]
    checks = [
        ("cell",got["cell"],c["cell"]),("bbox",got["bbox"],c["bbox"]),
        ("feet",got["feet_baseline"],c["feet_baseline"]),
        ("opaque_px",got["opaque_px"],c["opaque_px"]),
        ("semi",got["semi_transparent_px"],c["semi_transparent_px"]),
        ("colours",got["opaque_colours"],c["opaque_colours"]),
        ("purple_pct",got["purple_pct"],c["purple_pct_validator_def"]),
        ("white_pct",got["white_pct"],c["white_pct"]),
        ("navy",got["navy_px"],c["navy_px"]),("blue",got["blue_px"],c["blue_px"]),
        ("core+glow",got["blue_core_plus_glow_px"],c["blue_core_plus_glow_px"]),
        ("dress_gold_after",got["dress_gold_px_after"],c["dress_gold_px_after"]),
        ("layer_px",got["layer_px"],c["layer_px"]),
        ("crystal_sizes",sizes,c["crystal_component_sizes"]),
        ("crystal_left",got["crystal_left_px"],c["crystal_px_left_of_centre"]),
        ("crystal_right",got["crystal_right_px"],c["crystal_px_right_of_centre"]),
    ]
    for name,g,w in checks:
        ok = g==w; all_ok &= ok
        print(f"  {'OK ' if ok else 'MISMATCH'} {name}: measured={g} claim={w}")
print("ALL_CLAIM_CHECKS_OK" if all_ok else "MISMATCHES_FOUND")
