"""Pixel-snap renders (front/back 192x288 grid, sprite 160 grid) and build numbered sheets + town fit.
Front/back: 640x960 -> 160x240 -> nearest upscale (4px pixels).
Sprite cells: 512 -> 128 -> nearest upscale. Palette-quantised.
Town fit: pixel SE sprite 210px on M2 town plaza, 1280x720 game size.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

OUT = os.path.dirname(os.path.abspath(__file__))
TOWN = os.path.expanduser(
    "~/workspace/Eclipsia/studio/evidence/m2-ch1-build-2026-12-29/town_plaza.png")
BG = (18, 18, 24, 255)

def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def pixelate(im, small_size, upscale, colors=128):
    small = im.resize(small_size, Image.BOX)
    # quantise RGB, keep alpha hard-edged; slight saturation so
    # crimson eyes / blue cores survive at pixel size
    rgb = ImageEnhance.Color(small.convert("RGB")).enhance(1.18)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.05)
    rgb = rgb.quantize(colors=colors, method=Image.MEDIANCUT).convert("RGB")
    alpha = small.split()[3].point(lambda a: 255 if a > 110 else 0)
    out = rgb.convert("RGBA")
    out.putalpha(alpha)
    return out.resize((small_size[0] * upscale, small_size[1] * upscale),
                      Image.NEAREST), small_size

# front / back
cells = []
for label, src in (("1 FRONT", "elyra_pixel_front_raw.png"),
                   ("2 BACK", "elyra_pixel_back_raw.png")):
    im = Image.open(os.path.join(OUT, src)).convert("RGBA")
    px, small = pixelate(im, (192, 288), 3)
    px.save(os.path.join(OUT, src.replace("_raw", "")))
    cells.append((label, px))
    print(label, "pixel grid", small)
sheet = Image.new("RGBA", (1152, 904), BG)
d = ImageDraw.Draw(sheet)
for i, (label, px) in enumerate(cells):
    sheet.alpha_composite(px, (i * 576, 40))
    d.text((i * 576 + 16, 10), label, font=font(22), fill=(255, 255, 255, 255))
sheet.convert("RGB").save(os.path.join(OUT, "elyra_pixel_front_back_numbered.png"))
print("SHEET front_back", sheet.size)

# 8-direction
dirs = ["1_S", "2_SW", "3_W", "4_NW", "5_N", "6_NE", "7_E", "8_SE"]
px_cells = {}
sheet8 = Image.new("RGBA", (1920, 1024), BG)
d = ImageDraw.Draw(sheet8)
transparent = Image.new("RGBA", (4096, 512), (0, 0, 0, 0))
for i, label in enumerate(dirs):
    im = Image.open(os.path.join(OUT, f"sprite_pixel_dir_{label}_raw.png")).convert("RGBA")
    px, small = pixelate(im, (160, 160), 3)
    px.save(os.path.join(OUT, f"sprite_pixel_dir_{label}.png"))
    px_cells[label] = px
    x, y = (i % 4) * 480, (i // 4) * 512
    sheet8.alpha_composite(px, (x, y + 32))
    d.text((x + 14, y + 6), label.replace("_", " "), font=font(24), fill=(255, 255, 255, 255))
    cell512, _ = pixelate(im, (128, 128), 4)
    transparent.alpha_composite(cell512, (i * 512, 0))
sheet8.convert("RGB").save(os.path.join(OUT, "elyra_pixel_sprite_8dir_numbered.png"))
transparent.save(os.path.join(OUT, "elyra_pixel_sprite_8dir_sheet_transparent.png"))
print("SHEET 8dir", sheet8.size, "transparent", transparent.size)

# town fit game size: SE sprite cropped, 210px tall, nearest resize
town = Image.open(TOWN).convert("RGBA").resize((1280, 720))
sprite = px_cells["8_SE"]
bbox = sprite.split()[3].getbbox()
sprite = sprite.crop(bbox)
h = 210
w = max(1, round(sprite.width * h / sprite.height))
sprite = sprite.resize((w, h), Image.NEAREST)
shadow = Image.new("RGBA", (w, 26), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.ellipse((4, 2, w - 4, 24), fill=(0, 0, 0, 120))
shadow = shadow.filter(ImageFilter.GaussianBlur(4))
x, y = 415 - w // 2, 565 - h  # same plaza spot as previous town-fit test
town.alpha_composite(shadow, (x, y + h - 16))
town.alpha_composite(sprite, (x, y))
town.convert("RGB").save(os.path.join(OUT, "hd2d_pixel_town_fit_gamesize_1280x720.png"))
print("TOWN FIT sprite", sprite.size, "at", x, y)
print("DONE")
