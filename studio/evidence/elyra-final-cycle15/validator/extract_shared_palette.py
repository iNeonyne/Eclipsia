#!/usr/bin/env python3
"""Extract Elyra's shared 128-colour palette (cycle-15 lock).

Sources (512x768 masters, RGB on black, each already 128 colours
but with almost no overlap -- union 370, intersection 4):
  ~/workspace/elyra-res/front-fixed-512x768-128c.png
  ~/workspace/elyra-res/back-fixed-512x768-128c.png
  ~/workspace/elyra-res/side-nocore-512x768-128c.png

Method (deterministic, PIL-only): pool every non-black pixel of
the three views (equal view weight; pure black is background,
not character mass), quantize the pool to 127 colours with PIL
MAXCOVERAGE (chosen over MEDIANCUT/FASTOCTREE for lowest worst-
case remap distance on this pool), then reserve #000000 as the
128th colour (true-black cloth/outline). Transparent is NOT a
palette colour. The result is ONE palette all views/states must
share; the source views themselves do NOT yet conform (each has
its own 128) and must be remapped/re-authored onto it.

Outputs (this directory): elyra-shared-128.{json,gpl,hex},
elyra-shared-128-swatch.png, *-shared128.png remap previews
(nearest palette colour, RGB on black -- proof of palette
viability only, NOT final art, no alpha), metrics.json.
Independent code QC owed; palette look verdict is Neonyne's.
"""
import argparse
import hashlib
import json
import math
import os
from collections import Counter

from PIL import Image

SOURCES = {
    "front": "front-fixed-512x768-128c.png",
    "back": "back-fixed-512x768-128c.png",
    "side": "side-nocore-512x768-128c.png",
}
BLACK = (0, 0, 0)


def identity_counts(counter):
    def cnt(pred):
        return sum(n for (r, g, b), n in counter.items() if pred(r, g, b))
    return {
        "purple": cnt(lambda r, g, b: r > 50 and b > r + 10
                      and b > g + 30 and r > g),
        "blue": cnt(lambda r, g, b: b > 100 and b > r + 40
                    and b > g + 25 and r <= g + 10),
        "navy": cnt(lambda r, g, b: b >= 50 and b > r + 25
                    and b > g + 15 and r < 100 and g < 120
                    and r <= g + 10),
        "white": cnt(lambda r, g, b: r > 200 and g > 200 and b > 200),
        "red": cnt(lambda r, g, b: r > 120 and r > g + 50 and r > b + 50),
    }


def colour_bbox(im, pred):
    pts = [(i % im.width, i // im.width)
           for i, px in enumerate(im.getdata()) if pred(*px)]
    if not pts:
        return None
    return [min(x for x, _ in pts), min(y for _, y in pts),
            max(x for x, _ in pts) + 1, max(y for _, y in pts) + 1]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-dir",
                    default=os.path.expanduser("~/workspace/elyra-res"))
    ap.add_argument("--out-dir",
                    default=os.path.dirname(os.path.abspath(__file__)))
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)

    images, counters, metrics = {}, {}, {"sources": {}}
    pool = Counter()
    for view, name in SOURCES.items():
        path = os.path.join(a.source_dir, name)
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        im = Image.open(path).convert("RGB")
        assert im.size == (512, 768), (name, im.size)
        counter = Counter(im.getdata())
        images[view], counters[view] = im, counter
        pool.update({c: n for c, n in counter.items() if c != BLACK})
        metrics["sources"][view] = {
            "file": name, "sha256": digest, "size": list(im.size),
            "colours": len(counter),
            "identity_px": identity_counts(counter),
            "blue_bbox": colour_bbox(
                im, lambda r, g, b: b > 100 and b > r + 40
                and b > g + 25 and r <= g + 10),
            "purple_bbox": colour_bbox(
                im, lambda r, g, b: r > 50 and b > r + 10
                and b > g + 30 and r > g),
        }
    sets = [set(c) for c in counters.values()]
    metrics["union_colours"] = len(set.union(*sets))
    metrics["intersection_colours"] = len(set.intersection(*sets))
    metrics["pooled_nonblack_px"] = sum(pool.values())
    metrics["pooled_nonblack_colours"] = len(pool)

    # Pooled-pixel image for PIL quantize (weight = pixel count).
    px = []
    for colour, n in sorted(pool.items()):
        px.extend([colour] * n)
    width = 1024
    height = (len(px) + width - 1) // width
    # Pad with a real pooled colour, never black: black is the
    # reserved 128th slot and must not consume a quantize slot.
    px.extend([px[0]] * (width * height - len(px)))
    pooled = Image.new("RGB", (width, height))
    pooled.putdata(px)
    quantised = pooled.quantize(colors=127, method=Image.MAXCOVERAGE)
    raw = quantised.getpalette()[:127 * 3]
    used = sorted(set(quantised.getdata()))
    colours = [tuple(raw[i * 3:i * 3 + 3]) for i in used]
    assert len(colours) == 127, len(colours)
    palette = [BLACK] + sorted(
        colours, key=lambda c: (0.2126 * c[0] + 0.7152 * c[1]
                                + 0.0722 * c[2], c))
    assert len(set(palette)) == 128
    hexes = ["#%02x%02x%02x" % c for c in palette]
    metrics["palette"] = {
        "colours": 128, "reserved": "#000000",
        "method": "PIL MAXCOVERAGE on pooled non-black pixels "
                  "(127) + reserved #000000",
        "identity_colours": identity_counts(Counter(palette)),
    }

    with open(os.path.join(a.out_dir, "elyra-shared-128.json"),
              "w") as fh:
        json.dump({
            "name": "elyra-shared-128",
            "lock": "cycle-15: one shared 128-colour palette, "
                    "512x768 master / 256x384 runtime cell; "
                    "transparent is not a palette colour",
            "sources": [SOURCES[v] for v in ("front", "back", "side")],
            "method": metrics["palette"]["method"],
            "colours": hexes,
        }, fh, indent=2)
        fh.write("\n")
    with open(os.path.join(a.out_dir, "elyra-shared-128.gpl"),
              "w") as fh:
        fh.write("GIMP Palette\nName: elyra-shared-128\n"
                 "Columns: 16\n# cycle-15 shared palette\n")
        for (r, g, b), hx in zip(palette, hexes):
            fh.write(f"{r:3d} {g:3d} {b:3d}\t{hx}\n")
    with open(os.path.join(a.out_dir, "elyra-shared-128.hex"),
              "w") as fh:
        fh.write("\n".join(hexes) + "\n")
    swatch = Image.new("RGB", (16 * 32, 8 * 32))
    for i, colour in enumerate(palette):
        swatch.paste(colour, ((i % 16) * 32, (i // 16) * 32,
                              (i % 16 + 1) * 32, (i // 16 + 1) * 32))
    swatch.save(os.path.join(a.out_dir, "elyra-shared-128-swatch.png"))

    # Nearest-colour remap previews + error metrics (proof only).
    nearest = {}
    for colour in set.union(*sets):
        nearest[colour] = min(
            palette,
            key=lambda p: sum((colour[i] - p[i]) ** 2 for i in range(3)))
    for view, im in images.items():
        remapped = Image.new("RGB", im.size)
        remapped.putdata([nearest[px] for px in im.getdata()])
        remapped.save(os.path.join(a.out_dir, f"{view}-shared128.png"))
        dists = [(math.sqrt(sum((c[i] - nearest[c][i]) ** 2
                                 for i in range(3))), n)
                 for c, n in counters[view].items() if c != BLACK]
        total = sum(n for _, n in dists)
        metrics["sources"][view]["remap"] = {
            "colours_used": len(set(remapped.getdata())),
            "mean_rgb_distance_nonblack": round(
                sum(d * n for d, n in dists) / total, 3),
            "max_rgb_distance_nonblack": round(max(d for d, _ in dists), 2),
            "identity_px": identity_counts(Counter(remapped.getdata())),
        }
    with open(os.path.join(a.out_dir, "metrics.json"), "w") as fh:
        json.dump(metrics, fh, indent=2)
        fh.write("\n")
    print(json.dumps(metrics, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
