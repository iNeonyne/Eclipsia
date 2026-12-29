"""Reference (top) vs render (bottom) check sheet + contact sheet. Usage: python3 make_check_basemesh.py v3"""
import os, sys
from PIL import Image, ImageDraw

V = sys.argv[1] if len(sys.argv) > 1 else "v3"
ROOT = os.path.expanduser("~/workspace/Eclipsia/art/elyra-3d-replica")
REF = os.path.expanduser("~/workspace/user/files/1000536375_7_lp0r.jpg")
ref = Image.open(REF).convert("RGB")
# head crops per panel (front, right, left, back) in 1344x756 sheet
CROPS = {"front": (105, 55, 345, 300), "right": (420, 55, 660, 300),
         "left": (760, 55, 1000, 300), "back": (1085, 55, 1325, 300)}
views = ["front", "right", "left", "back"]
W, H = 300, 365
sheet = Image.new("RGB", (W * 4, H * 2 + 28), (24, 26, 30))
d = ImageDraw.Draw(sheet)
d.text((8, 6), f"ELYRA HEAD base-mesh {V}  top=reference  bottom=render", fill=(230, 230, 230))
for i, v in enumerate(views):
    top = ref.crop(CROPS[v]); top.thumbnail((W, H))
    sheet.paste(top, (i * W + (W - top.width) // 2, 28))
    p = os.path.join(ROOT, "renders-basemesh", V, f"head_{v}.png")
    if os.path.exists(p):
        bot = Image.open(p).convert("RGB"); bot.thumbnail((W, H))
        sheet.paste(bot, (i * W + (W - bot.width) // 2, 28 + H))
    d.text((i * W + 8, 28 + H - 16), v.upper(), fill=(255, 210, 120))
os.makedirs(os.path.join(ROOT, "checks-basemesh"), exist_ok=True)
out = os.path.join(ROOT, "checks-basemesh", f"check_{V}.png")
sheet.save(out); print(out)

# contact sheet incl 3/4
imgs = []
for v in views + ["threequarter"]:
    p = os.path.join(ROOT, "renders-basemesh", V, f"head_{v}.png")
    if os.path.exists(p): imgs.append((v, Image.open(p).convert("RGB")))
if imgs:
    w = max(i.width for _, i in imgs); h = max(i.height for _, i in imgs)
    cs = Image.new("RGB", (w * len(imgs), h + 24), (24, 26, 30))
    d = ImageDraw.Draw(cs)
    for i, (v, im) in enumerate(imgs):
        cs.paste(im, (i * w, 24)); d.text((i * w + 8, 6), v.upper(), fill=(230, 230, 230))
    out2 = os.path.join(ROOT, "renders-basemesh", V, "contact_sheet.png")
    cs.save(out2); print(out2)
