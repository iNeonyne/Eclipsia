#!/usr/bin/env python3
"""
Eclipsia depth preview — PIL placeholder greybox illustration.
NOT a Unity screenshot. Isometric terraces / stairs / volumetric props /
cast+contact shadows / parallax ruins+mist / foreground occluders.
Output: eclipsia-depth-preview.png beside this script.
"""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

random.seed(26)
W, H, SS = 1600, 1000, 2
OUT = Path(__file__).with_name("eclipsia-depth-preview.png")

img = Image.new("RGBA", (W * SS, H * SS), (10, 13, 32, 255))
d = ImageDraw.Draw(img, "RGBA")

# ---------- scaled drawing helpers ----------
def sc(p): return (p[0] * SS, p[1] * SS)
def poly(pts, fill, outline=None, width=1, dr=None):
    (dr or d).polygon([sc(p) for p in pts], fill=fill,
                     outline=outline, width=int(width * SS))
def line(pts, fill, width=1, dr=None, joint="curve"):
    (dr or d).line([sc(p) for p in pts], fill=fill, width=int(width * SS), joint=joint)
def ell(box, fill, outline=None, width=1, dr=None):
    (dr or d).ellipse([c * SS for c in box], fill=fill, outline=outline, width=int(width * SS))
def rect(box, fill, outline=None, width=1, dr=None):
    (dr or d).rectangle([c * SS for c in box], fill=fill, outline=outline, width=int(width * SS))
def rrect(box, rad, fill, outline=None, width=1, dr=None):
    (dr or d).rounded_rectangle([c * SS for c in box], radius=rad * SS, fill=fill,
                                outline=outline, width=int(width * SS))
def layer():
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    return lay, ImageDraw.Draw(lay, "RGBA")
def paste(lay, blur=0):
    if blur: lay = lay.filter(ImageFilter.GaussianBlur(blur * SS))
    img.alpha_composite(lay)

def font(size, bold=False, serif=False):
    names = (["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"] if serif else
             ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"])
    return ImageFont.truetype(names[0], int(size * SS))
def text(xy, s, size, fill, bold=False, serif=False, anchor="la", dr=None):
    (dr or d).text(sc(xy), s, font=font(size, bold, serif), fill=fill, anchor=anchor)

# ---------- palette ----------
OUTLINE = (26, 17, 32, 255)
GOLD = (227, 179, 78, 255); GOLD_L = (255, 220, 130, 255)
NAVY = (28, 47, 110, 255); NAVY_D = (17, 29, 74, 255); RED = (192, 39, 58, 255)
GRASS = (78, 154, 61, 255); GRASS_L = (121, 193, 79, 255); GRASS_D = (43, 102, 44, 255)
MARBLE = (232, 221, 200, 255); MARBLE_D = (196, 182, 155, 255)

# ---------- isometric projection (2:1 dimetric) ----------
OX, OY, HW, HH = 800, 235, 62, 31
def iso(gx, gy, z=0):
    return (OX + (gx - gy) * HW, OY + (gx + gy) * HH - z)

# =====================================================================
# BACKGROUND — sky, moon, distant ruins (parallax layer, low contrast)
# =====================================================================
for y in range(H):
    t = y / H
    c = (int(11 + 42 * t), int(16 + 26 * t), int(44 + 38 * (1 - abs(t - .45))))
    d.line([(0, y * SS), (W * SS, y * SS)], fill=c + (255,))
for _ in range(170):  # stars
    x, y, r = random.uniform(0, W), random.uniform(0, 430), random.uniform(.7, 2.1)
    ell((x - r, y - r, x + r, y + r), (220, 228, 255, random.randint(70, 200)))
# moon + halo (upper right, behind ruins)
lay, ld = layer(); ell((1150, 38, 1410, 298), (210, 220, 255, 70), dr=ld); paste(lay, 26)
ell((1212, 82, 1352, 222), (238, 240, 232, 255))
ell((1240, 104, 1272, 136), (214, 216, 208, 160)); ell((1296, 158, 1324, 186), (214, 216, 208, 140))

def ruin_tower(x, base, w, h, col, broken=True):
    pts = [(x, base), (x, base - h), (x + w * .3, base - h - (26 if broken else 0)),
           (x + w * .55, base - h + 14), (x + w * .8, base - h - 12), (x + w, base - h + 22),
           (x + w, base)]
    poly(pts, col)
    for wy in range(int(base - h + 52), int(base - 40), 74):  # narrow slit windows
        lit = random.random() < .22
        rrect((x + w * .44, wy, x + w * .56, wy + 30), 5,
              (255, 196, 96, 170) if lit else (12, 16, 38, 210))
def ruin_arch(x, base, w, h, col):
    poly([(x, base), (x, base - h), (x + w / 2, base - h - 44), (x + w, base - h), (x + w, base),
          (x + w - 34, base), (x + w - 34, base - h + 56), (x + w / 2, base - h + 6),
          (x + 34, base - h + 56), (x + 34, base)], col)

FAR = (52, 60, 96, 255); NEAR_RUIN = (36, 42, 74, 255)
# far ridge
poly([(0, 470), (180, 380), (360, 440), (560, 350), (780, 430), (1010, 340),
      (1240, 425), (1440, 365), (1600, 440), (1600, 1000), (0, 1000)], (30, 34, 66, 255))
ruin_tower(96, 520, 92, 300, FAR); ruin_tower(212, 530, 64, 210, FAR)
ruin_arch(300, 535, 170, 190, FAR)
ruin_tower(1330, 525, 96, 330, FAR); ruin_tower(1452, 535, 66, 225, FAR)
ruin_arch(1148, 540, 165, 175, FAR)
ruin_tower(38, 590, 78, 250, NEAR_RUIN); ruin_tower(1496, 600, 84, 275, NEAR_RUIN)
ruin_arch(1210, 600, 150, 150, NEAR_RUIN); ruin_arch(150, 605, 140, 140, NEAR_RUIN)
# mist bands between background and terraces
lay, ld = layer()
for (cx, cy, rx, ry, a) in [(300, 520, 420, 42, 95), (1250, 505, 460, 48, 95),
                            (800, 565, 620, 40, 70), (180, 640, 340, 36, 80), (1430, 650, 360, 38, 80)]:
    ell((cx - rx, cy - ry, cx + rx, cy + ry), (168, 184, 216, a), dr=ld)
paste(lay, 18)

# =====================================================================
# TERRACES — top + two cliff side faces, tile grid, stone courses
# =====================================================================
def clipped(draw_fn, clip_pts):
    lay, ld = layer(); draw_fn(ld)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).polygon([sc(p) for p in clip_pts], fill=255)
    lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", img.size, 0), mask))
    img.alpha_composite(lay)

def platform(g0, g1, z, drop, top, sw, se, tile):
    N, E, S, Wc = iso(g0, g0, z), iso(g1, g0, z), iso(g1, g1, z), iso(g0, g1, z)
    Sd, Wd, Ed = (S[0], S[1] + drop), (Wc[0], Wc[1] + drop), (E[0], E[1] + drop)
    # cliff faces (SE darker/cooler — light comes from front-left)
    poly([E, S, Sd, Ed], se, OUTLINE, 2.5)
    poly([Wc, S, Sd, Wd], sw, OUTLINE, 2.5)
    def courses(ld):  # stone courses + staggered joints + speckle on cliffs
        for f in (0.25, 0.5, 0.75):
            line([(Wc[0], Wc[1] + drop * f), (S[0], S[1] + drop * f)], (0, 0, 0, 90), 2, dr=ld)
            line([(E[0], E[1] + drop * f), (S[0], S[1] + drop * f)], (0, 0, 0, 110), 2, dr=ld)
        for i in range(1, 9):
            t = i / 9
            for (a, b) in ((Wc, S), (E, S)):
                x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
                line([(x, y + drop * (0.06 if i % 2 else 0.3)),
                      (x, y + drop * (0.44 if i % 2 else 0.68))], (0, 0, 0, 70), 2, dr=ld)
        for _ in range(260):
            x, y = random.uniform(260, 1340), random.uniform(200, 940)
            ell((x, y, x + 3, y + 2), (0, 0, 0, 55), dr=ld)
    clipped(courses, [Wc, S, Sd, Wd]); clipped(courses, [E, S, Sd, Ed])
    # vines spilling over cliff edges
    for _ in range(13):
        t = random.random(); a, b = (Wc, S) if random.random() < .5 else (E, S)
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        ln = random.uniform(12, 32)
        line([(x, y + 2), (x + random.uniform(-5, 5), y + ln)], GRASS_D, 3)
        ell((x - 4, y + ln - 3, x + 4, y + ln + 4), GRASS)
    # top face + iso tile grid + cracks
    poly([N, E, S, Wc], top, OUTLINE, 2.5)
    def tiles(ld):
        g = math.ceil(g0)
        while g < g1:
            line([iso(g, g0, z), iso(g, g1, z)], tile, 2, dr=ld)
            line([iso(g0, g, z), iso(g1, g, z)], tile, 2, dr=ld)
            g += 1
        for _ in range(14):  # cracks
            x, y = random.uniform(340, 1260), random.uniform(180, 760)
            pts = [(x, y)]
            for _ in range(4):
                x += random.uniform(-26, 26); y += random.uniform(4, 16); pts.append((x, y))
            line(pts, (60, 42, 30, 130), 1.6, dr=ld)
        for _ in range(200):
            x, y = random.uniform(300, 1300), random.uniform(160, 780)
            ell((x, y, x + 4, y + 2.5), (255, 240, 210, 60), dr=ld)
    clipped(tiles, [N, E, S, Wc])
    # bright rim on front top edges (reads as height)
    line([Wc, S], (255, 232, 180, 255), 4); line([S, E], (240, 210, 160, 255), 4)
    return N, E, S, Wc

def grass_patch(cx, cy, rx, ry, tufts=14):
    pts = [(cx + rx * math.cos(a), cy + ry * math.sin(a) + random.uniform(-3, 3))
           for a in [i * math.pi / 7 for i in range(14)]]
    poly(pts, GRASS, GRASS_D, 2)
    for _ in range(tufts):
        x = cx + random.uniform(-rx, rx) * .85; y = cy + random.uniform(-ry, ry) * .7
        line([(x, y), (x - 3, y - random.uniform(8, 16))], GRASS_L, 2.4)
        line([(x, y), (x + 3, y - random.uniform(7, 14))], GRASS_L, 2.4)

def contact(x, y, rx, ry=10, a=120):
    lay, ld = layer(); ell((x - rx, y - ry, x + rx, y + ry), (10, 8, 24, a), dr=ld); paste(lay, 4)
def cast_shadow(pts, dx, dy, a=150):
    """Directional cast shadow: footprint swept toward lower-right."""
    lay, ld = layer()
    swept = pts + [(x + dx, y + dy) for x, y in reversed(pts)]
    poly(swept, (14, 12, 34, a), dr=ld); paste(lay, 3)

# ---- base island terrace ----
platform(0, 8, 0, 175, (185, 143, 95, 255), (138, 104, 68, 255), (94, 70, 56, 255),
         (120, 88, 56, 150))
# buttresses + dark arched niches on base cliff faces
for (a, b, shade) in [((304, 483), (800, 731), (112, 84, 54, 255)),
                      ((1296, 483), (800, 731), (76, 56, 46, 255))]:
    for t in (0.20, 0.47, 0.74):
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        sgn = 1 if b[0] > a[0] else -1
        poly([(x, y), (x + 30 * sgn, y + 15), (x + 30 * sgn, y + 158), (x, y + 143)],
             shade, OUTLINE, 2.2)
        line([(x, y), (x + 30 * sgn, y + 15)], (255, 232, 180, 200), 3)
    for t in (0.335, 0.605):
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 44
        poly([(x - 24, y + 78), (x - 24, y + 18), (x, y - 8), (x + 24, y + 18), (x + 24, y + 78)],
             (44, 34, 40, 255), (0, 0, 0, 120), 2)
for (gx, gy) in [(1.2, 6.9), (6.9, 1.3), (2.0, 7.5), (7.4, 6.2), (0.9, 4.6)]:
    x, y = iso(gx, gy); grass_patch(x, y, 58, 24)
# pale path (contrast bed for Elyra) from front toward stairs
poly([iso(4.7, 7.9), iso(6.1, 7.9), iso(5.2, 5.9), iso(4.1, 5.9)], (216, 192, 152, 255),
     (150, 118, 80, 255), 2)

# ---- mid terrace ----
platform(0.9, 5.9, 78, 80, (199, 160, 109, 255), (150, 114, 74, 255), (104, 78, 60, 255),
         (134, 102, 66, 150))
for (gx, gy) in [(1.5, 5.2), (5.3, 1.6), (2.2, 5.6)]:
    x, y = iso(gx, gy, 78); grass_patch(x, y, 50, 20)

# =====================================================================
# STAIRS — every step: tread (top) + riser (front face) + side cheek
# =====================================================================
def stairs(gx0, gx1, edge, z_top, z_bot, steps, direction):
    """direction 'gy': descends toward +gy (SW face). 'gx': toward +gx (SE face)."""
    depth = 0.24
    for i in range(steps):
        f0, f1 = i / steps, (i + 1) / steps
        zt = z_top + (z_bot - z_top) * f0
        if direction == "gy":
            a, b = edge + depth * i, edge + depth * (i + 1)
            c = [iso(gx0, a, zt), iso(gx1, a, zt), iso(gx1, b, zt), iso(gx0, b, zt)]
            riser = [c[3], c[2], (c[2][0], c[2][1] + (z_top - z_bot) / steps),
                     (c[3][0], c[3][1] + (z_top - z_bot) / steps)]
            cheek = [c[1], c[2], riser[2], (c[1][0], c[1][1] + (z_top - z_bot) / steps)]
        else:
            a, b = edge + depth * i, edge + depth * (i + 1)
            c = [iso(a, gx0, zt), iso(b, gx0, zt), iso(b, gx1, zt), iso(a, gx1, zt)]
            riser = [c[1], c[2], (c[2][0], c[2][1] + (z_top - z_bot) / steps),
                     (c[1][0], c[1][1] + (z_top - z_bot) / steps)]
            cheek = [c[3], c[2], riser[2], (c[3][0], c[3][1] + (z_top - z_bot) / steps)]
        poly(cheek, (110, 84, 58, 255), OUTLINE, 2)
        poly(riser, (92, 66, 48, 255), OUTLINE, 2)          # dark riser
        poly(c, (222, 190, 142, 255), OUTLINE, 2)           # bright tread
        line([riser[0], riser[1]], (255, 236, 190, 255), 3)  # nosing highlight

stairs(3.1, 4.3, 5.9, 78, 0, 6, "gy")      # base -> mid, SW face

# ---- high shrine terrace ----
platform(1.5, 4.3, 156, 80, MARBLE, (172, 150, 118, 255), (128, 106, 88, 255),
         (178, 164, 138, 160))
for (gx, gy) in [(1.9, 3.9), (3.9, 1.9)]:
    x, y = iso(gx, gy, 156); grass_patch(x, y, 42, 17, 10)
stairs(2.0, 3.0, 4.3, 156, 78, 6, "gx")    # mid -> high, SE face (zig-zag path)

# =====================================================================
# VOLUMETRIC PROPS — top + two side faces, cast + contact shadows
# =====================================================================
def iso_box(gx, gy, z, w, dep, h, top, sw, se):
    c = [iso(gx, gy, z + h), iso(gx + w, gy, z + h), iso(gx + w, gy + dep, z + h),
         iso(gx, gy + dep, z + h)]
    base = [iso(gx, gy, z), iso(gx + w, gy, z), iso(gx + w, gy + dep, z), iso(gx, gy + dep, z)]
    cast_shadow([base[3], base[2], base[1]], h * .62, h * .30)
    contact((base[0][0] + base[2][0]) / 2, base[2][1] - 4, w * HW * .95, 11)
    poly([c[1], c[2], base[2], base[1]], se, OUTLINE, 2.2)   # SE face
    poly([c[3], c[2], base[2], base[3]], sw, OUTLINE, 2.2)   # SW face
    poly(c, top, OUTLINE, 2.2)                                # top face
    line([c[3], c[2]], (255, 238, 196, 220), 3); line([c[2], c[1]], (255, 238, 196, 160), 3)
    for f in (0.38, 0.72):  # stone panel seams on both side faces
        line([(c[3][0], c[3][1] + h * f), (c[2][0], c[2][1] + h * f)], (0, 0, 0, 80), 2)
        line([(c[2][0], c[2][1] + h * f), (c[1][0], c[1][1] + h * f)], (0, 0, 0, 95), 2)
    line([(c[3][0] + (c[2][0]-c[3][0])*.5, c[3][1] + (c[2][1]-c[3][1])*.5),
          (c[3][0] + (c[2][0]-c[3][0])*.5, c[3][1] + (c[2][1]-c[3][1])*.5 + h)], (0, 0, 0, 70), 2)
    return c

def column(x, y, h, w=34, broken=False, marble=True):
    cast_shadow([(x - w / 2, y), (x + w / 2, y)], h * .55, h * .27)
    contact(x, y + 3, w * .95, 10)
    light, dark = ((238, 228, 206, 255), (178, 164, 140, 255)) if marble else \
                  ((206, 172, 124, 255), (146, 116, 80, 255))
    rect((x - w * .72, y - 16, x + w * .72, y), dark, OUTLINE, 2)          # plinth
    rect((x - w / 2, y - h, x, y - 14), light)                              # lit half
    rect((x, y - h, x + w / 2, y - 14), dark)                               # shaded half
    for fx in (-.28, -.1, .12, .3):
        line([(x + w * fx, y - h + 8), (x + w * fx, y - 20)], (0, 0, 0, 60), 2)
    line([(x - w / 2, y - h), (x - w / 2, y - 14)], OUTLINE, 2.4)
    line([(x + w / 2, y - h), (x + w / 2, y - 14)], OUTLINE, 2.4)
    if broken:
        poly([(x - w / 2, y - h), (x - w * .15, y - h - 18), (x + w * .18, y - h - 4),
              (x + w / 2, y - h - 22), (x + w / 2, y - h)], light, OUTLINE, 2.2)
        grass_patch(x, y - h - 8, w * .55, 8, 6)
    else:
        rect((x - w * .72, y - h - 18, x + w * .72, y - h), light, OUTLINE, 2.2)  # capital
        ell((x - w * .72, y - h - 27, x + w * .72, y - h - 9), (248, 240, 220, 255), OUTLINE, 2)

def banner(x, y, h=190, flip=1):
    cast_shadow([(x - 6, y), (x + 8, y)], h * .5, h * .25)
    contact(x, y + 3, 26, 8)
    line([(x, y), (x, y - h)], (52, 38, 30, 255), 7)
    line([(x - 34 * flip, y - h + 8), (x + 34 * flip, y - h + 8)], (52, 38, 30, 255), 6)
    ell((x - 8, y - h - 14, x + 8, y - h + 2), GOLD, OUTLINE, 2)
    bx = x - 30 * flip
    pts = [(bx, y - h + 12), (bx + 60 * flip, y - h + 12), (bx + 60 * flip, y - h + 108),
           (bx + 30 * flip, y - h + 88), (bx, y - h + 108)]
    poly(pts, NAVY, OUTLINE, 2.4)
    poly([(bx + 30 * flip, y - h + 12), (bx + 60 * flip, y - h + 12),
          (bx + 60 * flip, y - h + 108), (bx + 30 * flip, y - h + 88)], NAVY_D)  # fold shade
    cx = bx + 30 * flip
    rect((cx - 6, y - h + 30, cx + 6, y - h + 78), RED)                    # red cross
    rect((cx - 19, y - h + 44, cx + 19, y - h + 56), RED)
    line(pts + [pts[0]], GOLD, 2)

def brazier(x, y):
    cast_shadow([(x - 20, y), (x + 20, y)], 46, 22)
    contact(x, y + 3, 30, 8)
    line([(x - 14, y), (x - 6, y - 34)], (40, 32, 34, 255), 6)
    line([(x + 14, y), (x + 6, y - 34)], (40, 32, 34, 255), 6)
    poly([(x - 30, y - 52), (x + 30, y - 52), (x + 16, y - 30), (x - 16, y - 30)],
         (70, 52, 44, 255), OUTLINE, 2.2)
    ell((x - 30, y - 60, x + 30, y - 44), (96, 70, 52, 255), OUTLINE, 2)
    lay, ld = layer(); ell((x - 62, y - 118, x + 62, y - 6), (255, 150, 50, 80), dr=ld); paste(lay, 16)
    for (dx, hh, col) in [(-13, 40, (240, 110, 30, 255)), (0, 56, (255, 160, 40, 255)),
                          (13, 38, (240, 110, 30, 255)), (0, 34, (255, 224, 130, 255))]:
        poly([(x + dx - 10, y - 52), (x + dx, y - 52 - hh), (x + dx + 10, y - 52)], col)

def tombstone(x, y, h, tilt=0):
    cast_shadow([(x - 20, y), (x + 20, y)], h * .6, h * .3)
    contact(x, y + 3, 28, 8)
    pts = [(x - 20 + tilt, y), (x - 20, y - h + 18), (x, y - h), (x + 20, y - h + 18),
           (x + 20 + tilt, y)]
    poly(pts, (168, 170, 178, 255), OUTLINE, 2.2)
    poly([(x, y - h), (x + 20, y - h + 18), (x + 20 + tilt, y), (x + tilt, y)],
         (128, 132, 146, 255))
    line([(x - 9, y - h + 26), (x + 9, y - h + 26)], (70, 74, 92, 255), 3)
    line([(x - 7, y - h + 38), (x + 7, y - h + 38)], (70, 74, 92, 255), 3)

# ---- shrine on high terrace: gothic arch + altar + banners + braziers ----
sx, sy = iso(2.9, 2.35, 156)
cast_shadow([(sx - 105, sy), (sx + 105, sy)], 120, 58)
contact(sx, sy + 4, 118, 13)
# arch frame (outer pointed arch, inner dark opening with warm glow)
poly([(sx - 104, sy), (sx - 104, sy - 150), (sx, sy - 232), (sx + 104, sy - 150), (sx + 104, sy)],
     MARBLE, OUTLINE, 3)
poly([(sx, sy - 232), (sx + 104, sy - 150), (sx + 104, sy), (sx, sy)], MARBLE_D)  # shaded half
poly([(sx - 72, sy), (sx - 72, sy - 132), (sx, sy - 196), (sx + 72, sy - 132), (sx + 72, sy)],
     (34, 26, 52, 255), GOLD, 3)
lay, ld = layer(); ell((sx - 66, sy - 180, sx + 66, sy - 4), (255, 190, 90, 95), dr=ld); paste(lay, 18)
# golden shrine relic inside
poly([(sx, sy - 158), (sx + 26, sy - 104), (sx, sy - 58), (sx - 26, sy - 104)], GOLD, OUTLINE, 2.4)
poly([(sx, sy - 158), (sx + 26, sy - 104), (sx, sy - 104)], GOLD_L)
ell((sx - 9, sy - 116, sx + 9, sy - 98), (255, 246, 214, 255))
column(sx - 138, sy + 26, 168, 36); column(sx + 138, sy + 26, 168, 36)
banner(sx - 196, sy + 58, 178, 1); banner(sx + 196, sy + 58, 178, -1)
iso_box(2.45, 3.35, 156, 0.9, 0.55, 42, (240, 230, 208, 255), (196, 180, 150, 255),
        (158, 140, 114, 255))  # altar
brazier(sx - 92, sy + 96); brazier(sx + 92, sy + 96)

# ---- mid-terrace props ----
mx, my = iso(1.7, 4.7, 78); column(mx, my, 128, 38, broken=True)          # broken column L
iso_box(4.55, 4.9, 78, 0.62, 0.62, 46, (214, 182, 132, 255), (160, 126, 86, 255),
        (118, 90, 64, 255))                                                # stone block
iso_box(5.25, 4.55, 78, 0.45, 0.45, 30, (222, 192, 144, 255), (168, 134, 92, 255),
        (126, 96, 68, 255))
mx, my = iso(2.0, 5.45, 78); tombstone(mx, my, 62, -5)

# ---- base props: dead tree, tombstones, blocks ----
tx, ty = iso(7.15, 2.2)
cast_shadow([(tx - 16, ty), (tx + 16, ty)], 150, 72); contact(tx, ty + 3, 34, 9)
poly([(tx - 17, ty), (tx - 6, ty - 128), (tx + 7, ty - 128), (tx + 18, ty)], (44, 34, 38, 255), OUTLINE, 2)
for (ex, ey, wdt) in [(-86, -196, 9), (-40, -228, 8), (28, -240, 8), (88, -200, 9), (64, -158, 7), (-70, -150, 7)]:
    line([(tx, ty - 118), (tx + ex * .55, ty + ey * .72), (tx + ex, ty + ey)], (44, 34, 38, 255), wdt)
for (gx, gy, h, t) in [(1.5, 6.3, 74, -6), (2.15, 6.75, 58, 5), (1.05, 5.7, 50, 0)]:
    x, y = iso(gx, gy); tombstone(x, y, h, t)
iso_box(6.55, 6.35, 0, 0.66, 0.66, 50, (206, 168, 116, 255), (152, 118, 80, 255), (112, 84, 60, 255))
iso_box(7.3, 5.8, 0, 0.48, 0.48, 34, (216, 180, 128, 255), (160, 126, 86, 255), (118, 90, 64, 255))
bx, by = iso(1.35, 7.35); banner(bx, by, 186, 1)

# ---- purple corruption pool (base, right) ----
px, py = iso(6.55, 4.15)
lay, ld = layer(); ell((px - 168, py - 78, px + 168, py + 78), (150, 60, 255, 90), dr=ld); paste(lay, 20)
pool = [(px + 138 * math.cos(a), py + 60 * math.sin(a) + 7 * math.sin(a * 3))
        for a in [i * math.pi / 11 for i in range(22)]]
poly(pool, (61, 20, 112, 255), (224, 170, 255, 255), 3.5)
pool2 = [(px + 104 * math.cos(a), py + 43 * math.sin(a)) for a in [i * math.pi / 9 for i in range(18)]]
poly(pool2, (123, 47, 247, 255))
pool3 = [(px + 58 * math.cos(a), py + 24 * math.sin(a)) for a in [i * math.pi / 8 for i in range(16)]]
poly(pool3, (180, 92, 255, 255))
for _ in range(26):  # sparkles / bubbles
    x, y = px + random.uniform(-115, 115), py + random.uniform(-42, 42)
    r = random.uniform(2, 5); ell((x - r, y - r, x + r, y + r), (240, 214, 255, 220))
for a in (0.4, 2.2, 3.6, 5.4):  # tendrils
    x0, y0 = px + 128 * math.cos(a), py + 54 * math.sin(a)
    line([(x0, y0), (x0 + 34 * math.cos(a), y0 + 15 * math.sin(a) + 6),
          (x0 + 62 * math.cos(a), y0 + 24 * math.sin(a))], (123, 47, 247, 255), 7)
grass_patch(px - 150, py + 52, 46, 18, 10)

# =====================================================================
# ELYRA-like figure — silver twin-tails, black dress, white crystals
# =====================================================================
ex, ey = 698, 664  # feet, on pale path, foreground centre-left
cast_shadow([(ex - 30, ey), (ex + 30, ey)], 92, 44, 125)
contact(ex, ey + 4, 44, 11, 150)
lay, ld = layer(); ell((ex - 92, ey - 168, ex + 92, ey + 16), (255, 255, 255, 52), dr=ld); paste(lay, 20)
SILVER = (226, 230, 240, 255); SILVER_D = (168, 176, 198, 255)
# twin-tails (behind body)
for sgn in (-1, 1):
    poly([(ex + sgn * 14, ey - 126), (ex + sgn * 38, ey - 112), (ex + sgn * 44, ey - 58),
          (ex + sgn * 34, ey - 24), (ex + sgn * 28, ey - 58), (ex + sgn * 22, ey - 100)],
         SILVER if sgn < 0 else SILVER_D, OUTLINE, 2.4)
    line([(ex + sgn * 30, ey - 104), (ex + sgn * 35, ey - 44)], SILVER_D, 2.4)
# legs + boots
rect((ex - 17, ey - 34, ex - 5, ey - 6), (52, 44, 58, 255), OUTLINE, 2)
rect((ex + 6, ey - 34, ex + 18, ey - 6), (40, 34, 48, 255), OUTLINE, 2)
poly([(ex - 20, ey - 8), (ex - 2, ey - 8), (ex - 1, ey), (ex - 22, ey)], (24, 20, 30, 255), OUTLINE, 2)
poly([(ex + 4, ey - 8), (ex + 21, ey - 8), (ex + 24, ey), (ex + 3, ey)], (24, 20, 30, 255), OUTLINE, 2)
# dress: black, flared, dark-red lining
poly([(ex - 21, ey - 104), (ex + 21, ey - 104), (ex + 40, ey - 30), (ex + 18, ey - 22),
      (ex, ey - 32), (ex - 18, ey - 22), (ex - 40, ey - 30)], (26, 22, 34, 255), OUTLINE, 2.6)
poly([(ex, ey - 104), (ex + 21, ey - 104), (ex + 40, ey - 30), (ex + 18, ey - 22), (ex, ey - 32)],
     (40, 34, 52, 255))  # shaded half
poly([(ex - 11, ey - 96), (ex + 11, ey - 96), (ex + 17, ey - 34), (ex, ey - 44), (ex - 17, ey - 34)],
     (110, 22, 34, 255))  # dark-red lining panel
line([(ex - 40, ey - 30), (ex - 18, ey - 22), (ex, ey - 32), (ex + 18, ey - 22), (ex + 40, ey - 30)],
     (150, 158, 190, 255), 2.4)  # rim light on hem
# arms
for sgn in (-1, 1):
    line([(ex + sgn * 19, ey - 100), (ex + sgn * 34, ey - 66)], (26, 22, 34, 255), 13)
    ell((ex + sgn * 34 - 7, ey - 73, ex + sgn * 34 + 7, ey - 59), (242, 234, 226, 255), OUTLINE, 2)
# head: cracked porcelain, silver fringe
ell((ex - 21, ey - 146, ex + 21, ey - 104), (246, 238, 230, 255), OUTLINE, 2.6)
poly([(ex - 23, ey - 132), (ex - 21, ey - 150), (ex, ey - 157), (ex + 21, ey - 150),
      (ex + 23, ey - 132), (ex + 13, ey - 139), (ex + 4, ey - 133), (ex - 5, ey - 140),
      (ex - 14, ey - 134)], SILVER, OUTLINE, 2.4)
ell((ex - 12, ey - 125, ex - 6, ey - 116), (34, 24, 44, 255))
ell((ex + 6, ey - 125, ex + 12, ey - 116), (34, 24, 44, 255))
ell((ex - 10.5, ey - 124, ex - 8, ey - 121), (255, 255, 255, 255))
ell((ex + 7.5, ey - 124, ex + 10, ey - 121), (255, 255, 255, 255))
line([(ex - 4, ey - 109), (ex + 4, ey - 109)], (150, 96, 104, 255), 2.2)
line([(ex + 14, ey - 118), (ex + 18, ey - 110), (ex + 15, ey - 104)], (120, 110, 120, 255), 1.8)  # crack
# white crystal core (never red/purple)
poly([(ex, ey - 102), (ex + 10, ey - 88), (ex, ey - 72), (ex - 10, ey - 88)],
     (255, 255, 255, 255), (150, 168, 205, 255), 2.2)
poly([(ex, ey - 102), (ex + 10, ey - 88), (ex, ey - 88)], (214, 228, 248, 255))
# floating white crystal shards (separate layer, clear of face/core)
for (dx, dy, s) in [(-62, -118, 15), (64, -126, 17), (-76, -72, 11), (80, -66, 12), (52, -162, 10)]:
    cx, cy = ex + dx, ey + dy
    lay, ld = layer(); ell((cx - s * 1.7, cy - s * 1.7, cx + s * 1.7, cy + s * 1.7),
                          (255, 255, 255, 70), dr=ld); paste(lay, 8)
    poly([(cx, cy - s), (cx + s * .62, cy), (cx, cy + s), (cx - s * .62, cy)],
         (255, 255, 255, 255), (150, 168, 205, 255), 2)
    poly([(cx, cy - s), (cx + s * .62, cy), (cx, cy)], (210, 226, 248, 255))

# mist at cliff base
lay, ld = layer()
for (cx, cy, rx, ry, a) in [(420, 884, 430, 46, 110), (1180, 884, 450, 48, 110), (800, 922, 560, 42, 95)]:
    ell((cx - rx, cy - ry, cx + rx, cy + ry), (172, 188, 220, a), dr=ld)
paste(lay, 16)

# =====================================================================
# FOREGROUND OCCLUDERS — sparse, edges only, dark + soft (near camera)
# =====================================================================
lay, ld = layer()
# bottom-left cropped broken column
rect((-30, 628, 118, 1010), (20, 18, 34, 242), dr=ld)
rect((52, 628, 118, 1010), (34, 30, 50, 242), dr=ld)
poly([(-30, 628), (10, 580), (58, 620), (118, 588), (118, 628)], (26, 23, 42, 242), dr=ld)
rect((-30, 692, 118, 718), (44, 38, 62, 242), dr=ld)
for (x, y, r) in [(70, 668, 26), (96, 712, 20), (58, 742, 18)]:  # foliage blobs
    ell((x - r, y - r * .7, x + r, y + r * .7), (24, 52, 36, 235), dr=ld)
# bottom-right cropped rock / arch fragment + foliage
poly([(1600, 1010), (1600, 660), (1536, 612), (1478, 700), (1452, 1010)], (22, 20, 38, 242), dr=ld)
poly([(1600, 1010), (1600, 660), (1568, 640), (1548, 1010)], (36, 32, 54, 242), dr=ld)
for (x, y, r) in [(1488, 726, 30), (1518, 786, 24), (1466, 812, 20)]:
    ell((x - r, y - r * .7, x + r, y + r * .7), (26, 56, 38, 235), dr=ld)
paste(lay, 3)

# vignette
lay, ld = layer()
ell((-420, -300, W + 420, H + 380), (0, 0, 0, 0), outline=(6, 6, 18, 150), width=190, dr=ld)
paste(lay, 60)

# =====================================================================
# LABELS — placeholder greybox, NOT a Unity screenshot
# =====================================================================
rrect((26, 24, 612, 118), 14, (12, 14, 34, 222), GOLD, 2.5)
text((48, 36), "ECLIPSIA — DEPTH PREVIEW", 33, (255, 240, 205, 255), serif=True)
text((48, 80), "PIL placeholder greybox  •  NOT a Unity screenshot", 19, GOLD_L, bold=True)
rrect((72, 936, 1528, 982), 12, (12, 14, 34, 222), (150, 140, 190, 255), 2)
text((800, 959),
     "Terraces + cliff faces  •  stair risers  •  volumetric props  •  cast + contact shadows"
     "  •  parallax ruins / mist  •  foreground occluders",
     17, (236, 238, 250, 255), bold=True, anchor="mm")

img = img.convert("RGB").resize((W, H), Image.LANCZOS)
img.save(OUT)
print(OUT)
