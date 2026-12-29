from PIL import Image
import os
D = os.path.dirname(os.path.abspath(__file__))
def load(n, h=840):
    im = Image.open(os.path.join(D, n)).convert("RGB")
    return im.resize((int(im.width*h/im.height), h))
front, right, top, iso = load("view_front.png"), load("view_right.png"), load("view_top.png"), load("view_iso.png")
W = front.width + right.width + top.width + iso.width
quad = Image.new("RGB", (W, 840), (40,40,44))
x = 0
for im in (front, right, top, iso):
    quad.paste(im, (x, 0)); x += im.width
quad.save(os.path.join(D, "elyra_scarf_fix_grey_wire_quad.png"))
back = Image.open(os.path.join(D, "view_back.png")).convert("RGB")
back.save(os.path.join(D, "elyra_scarf_fix_back_grey_wire.png"))
print("quad", quad.size)
