#!/usr/bin/env python3
"""F-09 font delivery: Liberation Sans (body) + Liberation Serif Bold (display/logo).
SIL Open Font License 1.1. Copies TTFs + licence, checks glyph coverage for
game strings, exports a bitmap glyph atlas (regular) as interim atlas; TMP SDF
generation is a wiring-time Unity step (recorded in FONT-README.md)."""
import json, os, shutil
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

OUT = os.path.expanduser("~/workspace/your_files/ch1-ui-production")
FONTDIR = os.path.join(OUT, "font"); os.makedirs(FONTDIR, exist_ok=True)
SRC = "/usr/share/fonts/truetype/liberation"
FILES = ["LiberationSans-Regular.ttf", "LiberationSans-Italic.ttf",
         "LiberationSans-Bold.ttf", "LiberationSans-BoldItalic.ttf",
         "LiberationSerif-Bold.ttf"]
for f in FILES:
    shutil.copy(os.path.join(SRC, f), os.path.join(FONTDIR, f))

# Licence: extract SIL OFL 1.1 text from Debian copyright file (strip ' .' markers)
raw = open("/usr/share/doc/fonts-liberation/copyright").read()
lic = raw.split("License: SIL-OFL-1.1", 1)[1]
lines = []
for ln in lic.splitlines()[1:]:
    if ln.startswith("Files:") or ln.startswith("License:"):
        break
    lines.append("" if ln.strip() == "." else ln[1:] if ln.startswith(" ") else ln)
header = ("Liberation Fonts\n"
          "Digitized data copyright (c) 2010 Google Corporation with Reserved Font Arimo, Tinos and Cousine.\n"
          "Copyright (c) 2012 Red Hat, Inc. with Reserved Font Name Liberation.\n"
          "Source: https://github.com/liberationfonts\n\n")
open(os.path.join(FONTDIR, "LICENSE.txt"), "w").write(header + "\n".join(lines).strip() + "\n")

# Glyph coverage: ASCII printable + game punctuation + speaker names
need = [chr(c) for c in range(32, 127)] + list("—–…'“”‘’·•×✓←→↑↓⚠")
names = "ELYRA NIA MAREN SERAPHINE AEVON Briarford Aldenmere Dawnbrand Cinder Halo"
coverage = {}
for f in FILES:
    cmap = TTFont(os.path.join(FONTDIR, f)).getBestCmap()
    missing = [c for c in need if ord(c) not in cmap]
    coverage[f] = {"glyphs": len(cmap), "missing_from_required_set": missing,
                   "names_ok": all(ord(c) in cmap for c in names)}
    print(f, coverage[f])

# Bitmap atlas (body regular, 64px cells) + metrics JSON
chars = "".join(chr(c) for c in range(32, 127))
cell, cols = 72, 16
rows = (len(chars) + cols - 1) // cols
atlas = Image.new("RGBA", (cols * cell, rows * cell), (0, 0, 0, 0))
d = ImageDraw.Draw(atlas)
font = ImageFont.truetype(os.path.join(FONTDIR, "LiberationSans-Regular.ttf"), 52)
metrics = {}
for i, ch in enumerate(chars):
    x, y = (i % cols) * cell, (i // cols) * cell
    d.text((x + cell / 2, y + cell / 2), ch, font=font, anchor="mm", fill=(255, 255, 255, 255))
    metrics[ch] = {"cell": [i % cols, i // cols], "advance_px_at_52": round(d.textlength(ch, font=font), 1)}
atlas.save(os.path.join(FONTDIR, "font_atlas_liberation_sans_regular.png"))
json.dump({"font": "Liberation Sans Regular", "cell_px": cell, "cols": cols,
           "chars": chars, "metrics": metrics, "coverage": coverage},
          open(os.path.join(FONTDIR, "font_atlas_metrics.json"), "w"), indent=1)
print("font assets done:", sorted(os.listdir(FONTDIR)))
