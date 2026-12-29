#!/usr/bin/env python3
"""Elyra 8-direction PixelLab inputs, each direction 1 transparent 128x128 PNG.
Primary source: 16dir whole-sprite standing sheet (authored S/SE/E/NE/N + mirrors),
which matches reference workspace/user/files/1000536793_35_sc5o.png.
PixelLab 8dir fixed set used as canvas/pivot cross-check only (its cape/proportions
were weaker). No PixelLab spend. Halo redrawn complete thin gold + diamond top;
cape purple-flame lining brightened, split panels preserved. Whole sprite, no layers.
"""
import hashlib, json, math, os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "elyra-chibi-16dir-whole-sprite-2026-12-29",
                   "elyra_chibi_standing_16dir_108x166.png")
# (label, pixellab_name, row_in_16dir, provenance, halo_slope)
DIRS = [
    ("S",  "south",      0,  "authored",  0.00),
    ("SE", "south-east", 2,  "authored", -0.08),
    ("E",  "east",       4,  "authored", -0.14),
    ("NE", "north-east", 6,  "authored", -0.08),
    ("N",  "north",      8,  "authored",  0.00),
    ("NW", "north-west", 10, "mirror of NE", 0.08),
    ("W",  "west",       12, "mirror of E",  0.14),
    ("SW", "south-west", 14, "mirror of SE", 0.08),
]
PIVOT = (64, 122)
GOLD = (232, 184, 96, 255); GOLD_D = (166, 116, 44, 255); GOLD_L = (255, 226, 150, 255)
GEM = (138, 44, 220, 255); GEM_L = (196, 120, 255, 255); OUT = (26, 10, 48, 255)

def boost_cape(im):
    px = im.load()
    for y in range(72, im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a and b > 70 and b > r + 25 and b > g + 40:  # purple lining/flame
                px[x, y] = (min(255, int(r * 1.15)), g, min(255, int(b * 1.22)), a)
    return im

def draw_halo(canvas, slope):
    d = ImageDraw.Draw(canvas)
    cx, cy, rx, ry = 64, 13, 18, 5
    for deg in range(0, 360):
        t = math.radians(deg)
        x = cx + rx * math.cos(t); y = cy + ry * math.sin(t) + slope * (x - cx)
        col = GOLD_L if math.sin(t) < -0.4 else (GOLD_D if math.sin(t) > 0.55 else GOLD)
        d.point((round(x), round(y)), fill=col)
    # diamond at top centre: gold border, purple centre (as reference)
    dx, dy = 64, 6
    for yy in range(-3, 4):
        w = 2 - abs(yy) // 2 if abs(yy) < 3 else 0
        for xx in range(-w, w + 1):
            edge = abs(xx) == w or abs(yy) == 3
            d.point((dx + xx, dy + yy), fill=GOLD if edge else (GEM_L if xx < 0 and yy < 0 else GEM))
    d.point((dx, dy - 4), fill=GOLD_L)

def main():
    src = Image.open(SRC).convert("RGBA")
    manifest = []
    proof_cells = []
    for i, (label, name, row, prov, slope) in enumerate(DIRS):
        cell = src.crop((0, row * 166, 108, (row + 1) * 166)).resize((81, 125), Image.BOX)
        cell.putalpha(cell.getchannel("A").point(lambda v: 255 if v > 110 else 0))
        # erase old halo (y<19 in scaled cell; hair starts y=19), keep body untouched
        px = cell.load()
        for y in range(19):
            for x in range(cell.width):
                px[x, y] = (0, 0, 0, 0)
        cell = boost_cape(cell)
        canvas = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
        canvas.alpha_composite(cell, (24, 0))
        # align feet to pivot baseline exactly
        bbox = canvas.getchannel("A").getbbox()
        dy = PIVOT[1] - (bbox[3] - 1)
        if dy:
            shifted = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
            shifted.alpha_composite(canvas, (0, dy)); canvas = shifted
        draw_halo(canvas, slope)
        # binarize alpha, clear RGB in transparent px
        px = canvas.load()
        for y in range(128):
            for x in range(128):
                r, g, b, a = px[x, y]
                px[x, y] = (r, g, b, 255) if a > 110 else (0, 0, 0, 0)
        fn = f"{name}.png"; path = os.path.join(HERE, fn)
        canvas.save(path)
        bbox = canvas.getchannel("A").getbbox()
        manifest.append({"n": i + 1, "label": label, "pixellab_direction": name, "file": fn,
                         "size": [128, 128], "pivot": list(PIVOT), "bbox": list(bbox),
                         "provenance": prov, "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()})
        proof_cells.append((i + 1, label, name, canvas.copy()))
    # numbered proof: dark row + light row (transparency/outline check)
    proof = Image.new("RGBA", (128 * 4, 152 * 2 + 152), (24, 24, 36, 255))
    d = ImageDraw.Draw(proof)
    for idx, (n, label, name, im) in enumerate(proof_cells):
        x = (idx % 4) * 128; y = (idx // 4) * 152
        proof.alpha_composite(im, (x, y + 22)); d.text((x + 6, y + 6), f"{n} {label} {name}", fill="white")
        d.line([(x + PIVOT[0] - 4, y + 22 + PIVOT[1]), (x + PIVOT[0] + 4, y + 22 + PIVOT[1])], fill=(255, 80, 80))
    # light-background strip, S/E/N/W
    d.rectangle([0, 304, 512, 456], fill=(235, 235, 240, 255))
    for j, idx in enumerate([0, 2, 4, 6]):
        n, label, name, im = proof_cells[idx]
        proof.alpha_composite(im, (j * 128, 326)); d.text((j * 128 + 6, 310), f"{n} {label} light bg", fill="black")
    proof.save(os.path.join(HERE, "numbered_proof_8dir.png"))
    json.dump({"canvas": [128, 128], "pivot": list(PIVOT), "directions": manifest},
              open(os.path.join(HERE, "manifest.json"), "w"), indent=2)
    print(json.dumps(manifest, indent=1))

if __name__ == "__main__":
    main()
