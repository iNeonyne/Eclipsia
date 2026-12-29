"""Assemble labelled quads from panel renders (dark ref-sheet background)."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.expanduser("~/workspace/Eclipsia/art/elyra-halo-blender-cli/rework")
BG = (35, 32, 42)          # dark plum-charcoal like the ref turnaround sheet
FG = (232, 226, 214)
DIM = (170, 162, 150)
F_TITLE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
F_LBL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
VIEWS = ["front", "right", "back", "iso"]
LABELS = {"front": "FRONT", "right": "RIGHT", "back": "BACK", "iso": "ISO 3/4"}

def quad(prefix, title, dest):
    P, HEAD = 512, 56
    img = Image.new("RGB", (P * 2, P * 2 + HEAD), BG)
    d = ImageDraw.Draw(img)
    d.text((18, 12), title, font=F_TITLE, fill=FG)
    sub = "candidate - not final"
    d.text((P * 2 - 18 - d.textlength(sub, font=F_LBL), 18), sub, font=F_LBL, fill=DIM)
    for i, v in enumerate(VIEWS):
        panel = Image.open(os.path.join(OUT, f"{prefix}_{v}.png")).convert("RGBA")
        x, y = (i % 2) * P, HEAD + (i // 2) * P
        img.paste(panel, (x, y), panel)
        d.text((x + 14, y + 10), LABELS[v], font=F_LBL, fill=FG)
    img.save(os.path.join(OUT, dest))
    print(dest, img.size)

quad("panel", "3. Blender CLI - Elyra halo (rework)", "halo_rework_quad.png")
quad("wire", "3. Blender CLI - Elyra halo (grey wire)", "halo_rework_grey_wire_quad.png")
