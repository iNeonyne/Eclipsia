#!/usr/bin/env python3
"""D14 heraldry recolour: navy/blue field -> warm ink-black, in place.

Mapping (shading-preserving): a pixel is field if blue-dominant
(B > R+15, B >= G, R <= G+10; covers sprite_validator navy+blue and
near-navy fringe, excludes purple where R>G, red cross, gold trim).
New RGB = (0.45*B, 0.38*B, 0.28*B) i.e. warm ink ramp anchored on
UiKit.INK #262018: panel centre #101E4A -> #211C15, banner mid
#233A6C -> #31291E. Alpha and all non-field pixels unchanged.
Normal (_n) and emissive (_e) maps are NOT recoloured: _n encodes
surface direction in RGB (blue = +Z), _e is black where unlit.
"""
import sys
from PIL import Image


def is_field(r, g, b):
    return b > r + 15 and b >= g and r <= g + 10


def recolour(path):
    im = Image.open(path).convert("RGBA")
    out, changed = [], 0
    for r, g, b, a in im.getdata():
        if is_field(r, g, b):
            out.append((round(b * 0.45), round(b * 0.38), round(b * 0.28), a))
            changed += 1
        else:
            out.append((r, g, b, a))
    im.putdata(out)
    im.save(path)
    print(f"{path}: {changed} field px recoloured, size={im.size}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        recolour(p)
