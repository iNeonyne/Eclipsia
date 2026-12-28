from PIL import Image, ImageDraw, ImageFont
import os
base = os.path.expanduser("~/workspace/your_files/elyra-2d-v2-town-ab")
a = Image.open(f"{base}/elyra_2d_v2_town_a_ortho12.png").convert("RGB")
b = Image.open(f"{base}/elyra_2d_v2_town_b_ortho9.png").convert("RGB")
print("A", a.size, "B", b.size)
w = 1200
def rs(im): return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
a, b = rs(a), rs(b)
bar = 64
out = Image.new("RGB", (w * 2 + 12, a.height + bar), (18, 16, 28))
out.paste(a, (0, bar)); out.paste(b, (w + 12, bar))
d = ImageDraw.Draw(out)
try:
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
except Exception:
    f = ImageFont.load_default()
d.text((24, 14), "A  ortho 12 m (current)  Elyra ~12% screen height", fill=(240, 235, 220), font=f)
d.text((w + 36, 14), "B  ortho 9 m (bigger)  Elyra ~16% screen height", fill=(240, 235, 220), font=f)
out.save(f"{base}/elyra_2d_v2_town_ab.png")
print("saved", out.size)
