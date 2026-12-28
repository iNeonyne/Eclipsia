#!/usr/bin/env python3
"""16-direction contact sheet + parts/shards sheet for Elyra HD-2D candidate."""
import os
from PIL import Image, ImageDraw

ROOT = os.path.expanduser("~/workspace/your_files/hd2d-elyra-8dir")
DIRS16 = ["S", "SSE", "SE", "ESE", "E", "ENE", "NE", "NNE",
          "N", "NNW", "NW", "WNW", "W", "WSW", "SW", "SSW"]
MIRROR = {"SSW": "SSE", "SW": "SE", "WSW": "ESE", "W": "E",
          "WNW": "ENE", "NW": "NE", "NNW": "NNE"}
PARTS = ["cloak", "leg_l", "leg_r", "torso", "arm_l", "arm_r", "scarf", "head", "halo"]

def cell_image(d):
    src = MIRROR.get(d, d)
    im = Image.open(f"{ROOT}/art/elyra_{src}.png").convert("RGBA")
    if d in MIRROR:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im

def main():
    scale = 3
    cw, ch = 128 * scale, 160 * scale + 34
    sheet = Image.new("RGBA", (8 * cw, 2 * ch + 44), (34, 32, 48, 255))
    d = ImageDraw.Draw(sheet)
    d.text((16, 12), "ELYRA HD-2D 16 DIRECTIONS - cell 128x160, 9 authored (S..N) + 7 mirrored",
           fill=(255, 240, 200))
    for i, name in enumerate(DIRS16):
        x, y = (i % 8) * cw, 44 + (i // 8) * ch
        # checker-free dark cell + baseline
        d.rectangle([x + 4, y + 30, x + cw - 4, y + ch - 4], fill=(44, 42, 60, 255))
        d.line([x + 4, y + 30 + 150 * scale, x + cw - 4, y + 30 + 150 * scale],
               fill=(120, 110, 150))
        sheet.alpha_composite(cell_image(name).resize((cw, 160 * scale), Image.NEAREST),
                              (x, y + 30))
        tag = "mirror of " + MIRROR[name] if name in MIRROR else "authored"
        d.text((x + 12, y + 8), f"{name}  ({tag})", fill=(255, 255, 255))
    sheet.convert("RGB").save(f"{ROOT}/proof/contact_sheet_16dir.png")

    # Parts exploded (S) + 12 shards
    pw = 128 * 2
    sheet2 = Image.new("RGBA", (9 * pw, 160 * 2 + 190), (34, 32, 48, 255))
    d2 = ImageDraw.Draw(sheet2)
    d2.text((16, 12), "LAYERED PARTS (S facing, back->front z0..z8, hidden caps included) + 12 WHITE 2D SHARDS",
            fill=(255, 240, 200))
    for i, p in enumerate(PARTS):
        im = Image.open(f"{ROOT}/parts/S/{p}.png").convert("RGBA")
        d2.rectangle([i * pw + 4, 40, (i + 1) * pw - 4, 40 + 320], fill=(44, 42, 60, 255))
        sheet2.alpha_composite(im.resize((pw, 320), Image.NEAREST), (i * pw, 40))
        d2.text((i * pw + 10, 366), f"z{i} {p}", fill=(255, 255, 255))
    for i in range(12):
        im = Image.open(f"{ROOT}/shards/shard_{i:02d}.png").convert("RGBA")
        x = 30 + i * 180
        sheet2.alpha_composite(im.resize((im.width * 4, im.height * 4), Image.NEAREST),
                               (x, 400))
        d2.text((x, 530), f"shard {i}", fill=(200, 220, 255))
    sheet2.convert("RGB").save(f"{ROOT}/proof/parts_and_shards.png")
    print("contact sheets done")

if __name__ == "__main__":
    main()
