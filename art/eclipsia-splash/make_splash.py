from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib
OUT = pathlib.Path(__file__).parent
ICON = Image.open('/home/hatch/workspace/your_files/eclipsia-icon-v2/icon-v2-B-crystal-eclipse-1024.png').convert('RGB')
SERIF = '/home/hatch/workspace/Eclipsia/Assets/Presentation/Production/UI/Font/LiberationSerif-Bold.ttf'
SANS = '/home/hatch/workspace/Eclipsia/Assets/Presentation/Production/UI/Font/LiberationSans-Regular.ttf'

def radial_mask(size, inner=0.62, outer=0.94, blur=0.045):
    m = Image.new('L', (size, size), 0)
    d = ImageDraw.Draw(m)
    d.ellipse([size*(1-outer)/2]*2 + [size*(1+outer)/2]*2, fill=255)
    return m.filter(ImageFilter.GaussianBlur(size*blur))

def letterspaced(draw, center, text, font, fill, spacing):
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + spacing*(len(text)-1)
    x = center[0]-total/2
    for c, w in zip(text, widths):
        draw.text((x, center[1]), c, font=font, fill=fill, anchor='lm')
        x += w + spacing
    return total

def dark_bg(w, h):
    # vertical deep-navy/black gradient matching ProjectSettings splash colour (0.08,0.07,0.10)
    top, bot = (16,13,26), (5,4,10)
    img = Image.new('RGB', (w, h))
    px = img.load()
    for y in range(h):
        t = y/max(h-1,1)
        c = tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3))
        for x in range(0, w, 8):
            for dx in range(8):
                if x+dx < w: px[x+dx, y] = c
    return img

def compose(w, h, dark=True):
    img = dark_bg(w, h) if dark else Image.new('RGB', (w, h), (242,240,236))
    landscape = w > h
    icon_size = int(min(w, h) * (0.70 if landscape else 0.92))
    icon = ICON.resize((icon_size, icon_size), Image.LANCZOS)
    cx, cy = w//2, int(h*(0.40 if landscape else 0.38))
    if dark:
        img.paste(icon, (cx-icon_size//2, cy-icon_size//2), radial_mask(icon_size))
    else:
        # dark medallion on light ground so the icon art is untouched
        med = Image.new('RGBA', (icon_size, icon_size), (0,0,0,0))
        med.paste(icon, (0,0), radial_mask(icon_size, outer=0.965, blur=0.012))
        ring = ImageDraw.Draw(med)
        ring.ellipse([int(icon_size*0.0175)]*2+[int(icon_size*0.9825)]*2, outline=(176,141,62,255), width=max(3, icon_size//180))
        img.paste(med, (cx-icon_size//2, cy-icon_size//2), med)
    d = ImageDraw.Draw(img)
    title_size = int(min(w,h)*(0.072 if landscape else 0.085))
    font = ImageFont.truetype(SERIF, title_size)
    ty = cy + icon_size//2 + int(min(w,h)*0.075)
    fill = (232,224,204) if dark else (38,32,48)
    tw = letterspaced(d, (cx, ty), 'ECLIPSIA', font, fill, title_size*0.32)
    ry = ty + int(title_size*0.85)
    d.line([(cx-tw*0.32, ry), (cx+tw*0.32, ry)], fill=(176,141,62), width=max(2, title_size//28))
    sub = ImageFont.truetype(SANS, int(title_size*0.30))
    letterspaced(d, (cx, ry+int(title_size*0.55)), 'ASHES OF THE WEST', sub,
                 (168,160,150) if dark else (110,102,96), title_size*0.16)
    return img

jobs = [
    ('splash-dark-landscape-2400x1080.png', 2400, 1080, True),
    ('splash-dark-portrait-1080x2400.png', 1080, 2400, True),
    ('splash-light-landscape-2400x1080.png', 2400, 1080, False),
    ('splash-light-portrait-1080x2400.png', 1080, 2400, False),
]
for name, w, h, dark in jobs:
    compose(w, h, dark).save(OUT/name)
    print(name, w, h)

# transparent medallion logo for Unity splash-logo slot
med = Image.new('RGBA', (1024,1024), (0,0,0,0))
med.paste(ICON, (0,0), radial_mask(1024, outer=0.965, blur=0.012))
ImageDraw.Draw(med).ellipse([18,18,1006,1006], outline=(176,141,62,255), width=6)
med.save(OUT/'splash-logo-medallion-1024.png')

# contact sheet: landscape pair at phone-ish width, white top / dark bottom label-free
a = Image.open(OUT/'splash-light-landscape-2400x1080.png').resize((1200,540), Image.LANCZOS)
b = Image.open(OUT/'splash-dark-landscape-2400x1080.png').resize((1200,540), Image.LANCZOS)
sheet = Image.new('RGB', (1200,1080), (255,255,255))
sheet.paste(a,(0,0)); sheet.paste(b,(0,540))
sheet.save(OUT/'splash-contact-sheet.png')
print('done')
