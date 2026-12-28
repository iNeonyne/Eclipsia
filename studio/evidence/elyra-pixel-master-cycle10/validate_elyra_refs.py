#!/usr/bin/env python3
"""Elyra pixel-master cycle10 pipeline proof validator (PIL+numpy+scipy).

Per image: size, fg colour count, purple share of fg (HLS hue .68-.88,
sat>.25, .08<light<.75; lock <15%), white-crystal component count
(near-white low-sat components, largest=hair excluded). Crystal count
on full-body refs is APPROXIMATE (hair/crystals merge, bg dark);
exact count only on separated crystal layer. Dark bg (#151419-ish)
excluded from fg. Honest PASS/FAIL/NOT RUN.
"""
import colorsys, json, os
import numpy as np
from PIL import Image
from scipy import ndimage

IM = "/home/hatch/workspace/imagine_media/"
REFS = {
 "MASTER_4c091db7_no_chest_core": IM+"media-generation-edit-first-image-remove-the-ce-0-4c091db7-f21c-47d8-82a1-5b0e058c58d4.webp",
 "repaint_b36d87e5": IM+"media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp",
 "black_hems_9325e82b": IM+"media-generation-edit-the-first-image-keep-elyr-0-9325e82b-51c1-419f-9c93-0bfa773ffc54.webp",
 "idleA_regal_29f5ac97": IM+"media-generation-elyra-pixel-sprite-idle-pose-a-0-29f5ac97-812c-49ca-813c-b0ca8a9e6ea2.webp",
 "idleB_ready_a53ea4a8": IM+"media-generation-elyra-pixel-sprite-idle-pose-b-0-a53ea4a8-e1a3-4d21-94f5-d3e113798f71.webp",
 "idleC_gentle_7d73165d": IM+"media-generation-elyra-pixel-sprite-idle-pose-c-0-7d73165d-8f8d-4d8c-ba05-4c36b6b820f6.webp",
 "candidate_master_composite": "elyra_pixel_master_256x384.png",
 "candidate_crystals_layer": "elyra_crystals12_256x384.png",
}

def check(path):
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(np.int16)
    h, w = a.shape[:2]
    rgb, alpha = a[..., :3], a[..., 3]
    mx, mn = rgb.max(2), rgb.min(2)
    bg = (mx < 42) & ((mx - mn) < 14)
    fg = (alpha > 128) & ~bg if (alpha > 128).mean() > 0.9 else (alpha > 128)
    colours = len(np.unique(rgb[fg].reshape(-1, 3), axis=0))
    # purple via vectorised HSV-ish test: B>R>G ordering + saturation
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    purple = fg & (b > r) & (r > g) & (sat > 0.25) & (mx > 45) & (mx < 210)
    white = fg & (mn > 205) & ((mx - mn) < 45)
    lab, n = ndimage.label(white)
    sizes = sorted(ndimage.sum(white, lab, range(1, n+1)).astype(int), reverse=True) if n else []
    thresh = max(10, int(0.0002 * fg.sum()))
    crystal_like = [int(s) for s in sizes[1:] if s >= thresh]
    return {"size": [w, h], "fg_px": int(fg.sum()), "colours_fg": int(colours),
            "purple_pct_fg": round(100*float(purple.sum())/max(1, int(fg.sum())), 2),
            "purple_lt15": bool(purple.sum() < 0.15*fg.sum()),
            "white_components_ge_thresh": len([s for s in sizes if s >= thresh]),
            "crystal_like_excl_largest_hair": len(crystal_like),
            "crystal_sizes_top16": crystal_like[:16]}

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    out = {}
    for name, path in REFS.items():
        try:
            out[name] = check(path); r = out[name]
            print(f"{name}: {r['size']} colours={r['colours_fg']} purple={r['purple_pct_fg']}% "
                  f"(<15%:{r['purple_lt15']}) crystal_like={r['crystal_like_excl_largest_hair']}")
        except Exception as e:
            out[name] = {"error": str(e)}; print(f"{name}: NOT RUN ({e})")
    json.dump(out, open("validator-refs-cycle10.json", "w"), indent=1)
    print("wrote validator-refs-cycle10.json")
