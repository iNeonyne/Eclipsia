"""comparison.png: well old vs new, stairs old vs new, labelled. python3 make_comparison.py"""
import os
from PIL import Image, ImageDraw, ImageFont
BASE = os.path.dirname(os.path.abspath(__file__)); YF = os.path.dirname(BASE)
cells = [('WELL v2 (old)', f'{YF}/well-blender-v2/preview_iso.png'),
         ('WELL v3 (new)', f'{BASE}/well_v3_preview_iso.png'),
         ('STAIRS textured (old)', f'{YF}/stone-stairs-3d/preview_iso_textured.png'),
         ('STAIRS v3 (new)', f'{BASE}/stairs_v3_preview_iso.png')]
S, L = 620, 44
out = Image.new('RGB', (S*2, (S+L)*2), (40, 42, 46)); d = ImageDraw.Draw(out)
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
except Exception: font = ImageFont.load_default()
for i, (label, path) in enumerate(cells):
    x, y = (i % 2) * S, (i // 2) * (S + L)
    im = Image.open(path).convert('RGB'); im.thumbnail((S, S))
    out.paste(im, (x + (S - im.width)//2, y + L + (S - im.height)//2))
    d.rectangle([x, y, x+S, y+L], fill=(24, 26, 30))
    d.text((x + 16, y + 8), label, fill=(235, 230, 220), font=font)
out.save(os.path.join(BASE, 'comparison.png')); print('comparison.png', out.size)
