#!/usr/bin/env python3
"""Pure 2D hand-authored pixel tree. No 3D, no AI generation.
Drawn pixel-by-pixel/polygon-by-polygon with PIL at native size."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

random.seed(27)
W, H = 512, 640

# Dark-fantasy limited palette
INK      = (10, 16, 14, 255)     # outline / deepest
G_DEEP   = (9, 26, 18, 255)     # canopy underside
G_DARK   = (16, 44, 29, 255)     # right plane
G_MID    = (25, 66, 38, 255)     # left plane
G_TOP    = (42, 98, 51, 255)    # top plane
G_HI     = (76, 132, 66, 255)    # rim / lit leaves
G_PALE   = (122, 168, 92, 255)  # sparse sparkle leaves
B_DARK   = (38, 26, 20, 255)
B_MID    = (66, 45, 30, 255)
B_LIT    = (104, 72, 44, 255)
B_HI     = (148, 106, 64, 255)
CRY_D    = (168, 186, 196, 255)
CRY_L    = (232, 244, 248, 255)
CORR     = (116, 62, 168, 255)   # corruption purple accent
CORR_D   = (70, 36, 110, 255)
GOLD     = (232, 178, 84, 255)
GOLD_D   = (150, 104, 40, 255)
SHADOW   = (14, 24, 20, 255)

img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

def poly(pts, fill):
    d.polygon(pts, fill=fill)

def ellipse(cx, cy, rx, ry, fill):
    d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=fill)

# ---------- iso ground shadow (2:1 diamond, dappled) ----------
cx, base_y = 256, 604
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.polygon([(cx-190, base_y-42), (cx+30, base_y-96), (cx+210, base_y-38), (cx+10, base_y+14)], fill=SHADOW)
# dapple holes
for _ in range(90):
    x = random.gauss(cx+10, 105); y = random.gauss(base_y-42, 26)
    r = random.randint(3, 9)
    sd.ellipse([x-r, y-r//2, x+r, y+r//2], fill=(0, 0, 0, 0))
img.alpha_composite(shadow)
d = ImageDraw.Draw(img)

# ---------- roots along iso axes ----------
roots = [
    # (tip_x, tip_y, width) left-down, right-down, left, right, front
    (132, 590, 32), (386, 586, 32), (158, 550, 25), (364, 546, 25), (252, 610, 27),
]
for tx, ty, wdt in roots:
    sx, sy = cx, 566
    dx, dy = tx-sx, ty-sy
    L = math.hypot(dx, dy); nx, ny = -dy/L, dx/L
    poly([(sx+nx*wdt, sy+ny*wdt), (tx+nx*4, ty+ny*4), (tx-nx*4, ty-ny*4), (sx-nx*wdt, sy-ny*wdt)], B_DARK)
    # lit top edge (upper side)
    poly([(sx+nx*wdt, sy+ny*wdt), (tx+nx*4, ty+ny*4), (tx, ty), (sx, sy-6)], B_MID)
    ellipse(tx, ty, 12, 6, B_DARK)

# ---------- trunk: tapered, cylindrical shading ----------
# silhouette with slight lean + buttress flare
trunk = [(206, 592), (220, 470), (228, 380), (236, 300), (244, 252),
         (274, 252), (284, 330), (294, 420), (304, 510), (314, 592),
         (288, 582), (232, 582)]
poly(trunk, B_DARK)
poly([(222,470),(206,592),(238,592),(240,500)], B_MID)   # left buttress fin
poly([(296,470),(314,592),(282,592),(280,500)], B_DARK)  # right buttress fin
# vertical bark strips: left lit, centre mid, right dark
def strip(x_top, x_bot, w_top, w_bot, y_top, y_bot, col):
    poly([(x_top-w_top, y_top), (x_top+w_top, y_top), (x_bot+w_bot, y_bot), (x_bot-w_bot, y_bot)], col)
strip(252, 240, 7, 13, 262, 582, B_LIT)
strip(264, 262, 6, 12, 262, 584, B_MID)
strip(276, 284, 5, 10, 270, 582, B_DARK)
strip(244, 226, 4, 8, 300, 578, B_MID)
# bark cracks / knots
for _ in range(46):
    y = random.randint(280, 570)
    t = (y-252)/336
    x = random.uniform(238+ -14*t, 282+18*t)
    ln = random.randint(10, 34)
    d.line([(x, y), (x+random.randint(-3, 3), y+ln)], fill=INK, width=2)
for kx, ky in [(258, 420), (246, 500)]:
    ellipse(kx, ky, 9, 13, B_DARK); ellipse(kx-2, ky-3, 5, 8, B_LIT); ellipse(kx, ky, 3, 5, INK)
# moss patches left side
for _ in range(14):
    y = random.randint(330, 575); x = random.uniform(222, 252)
    r = random.randint(3, 8)
    ellipse(x, y, r, r//2+2, G_MID if random.random() < .6 else G_TOP)

# ---------- branches (tapered tubes into canopy) ----------
def branch(x0, y0, x1, y1, w0, w1, bend=0):
    mx, my = (x0+x1)/2 + bend, (y0+y1)/2
    pts_l, pts_r = [], []
    for i in range(9):
        t = i/8
        x = (1-t)**2*x0 + 2*(1-t)*t*mx + t*t*x1
        y = (1-t)**2*y0 + 2*(1-t)*t*my + t*t*y1
        wdt = w0*(1-t) + w1*t
        pts_l.append((x-wdt, y)); pts_r.append((x+wdt, y))
    poly(pts_l + pts_r[::-1], B_DARK)
    # lit upper-left edge
    d.line([(x-w*0.55, y) for (x, y), w in zip(pts_l, [w0*(1-i/8)+w1*i/8 for i in range(9)])],
           fill=B_LIT, width=3)

branch(252, 300, 130, 210, 15, 5, bend=-24)
branch(266, 290, 392, 196, 15, 5, bend=26)
branch(258, 268, 238, 130, 13, 4, bend=-14)
branch(262, 276, 330, 140, 11, 4, bend=18)
branch(250, 338, 128, 272, 13, 5, bend=-16)   # front-left low branch
branch(272, 344, 396, 282, 13, 5, bend=18)    # front-right low branch

# ---------- canopy: layered lobes, back -> front ----------
# (cx, cy, rx, ry, depth) depth 0=back .. 2=front
lobes = [
    (250, 150, 118, 66, 0),
    (146, 198, 96, 58, 0),
    (368, 192, 100, 60, 0),
    (192, 126, 88, 52, 1),
    (326, 120, 92, 54, 1),
    (106, 264, 84, 50, 1),
    (414, 258, 86, 52, 1),
    (252, 206, 132, 72, 1),
    (164, 290, 92, 52, 2),
    (356, 284, 94, 54, 2),
    (254, 276, 116, 62, 2),
    (240, 92, 74, 42, 2),     # asymmetric peak
]

canopy_mask = Image.new("L", (W, H), 0)
md = ImageDraw.Draw(canopy_mask)

def lobe(cx, cy, rx, ry, depth):
    # irregular blob outline
    pts = []
    n = 26
    for i in range(n):
        a = 2*math.pi*i/n
        wob = 1 + 0.13*math.sin(a*3 + cx*0.05) + 0.08*math.sin(a*5 + cy*0.07)
        pts.append((cx + rx*wob*math.cos(a), cy + ry*wob*math.sin(a)))
    base = [G_DARK, G_DARK, G_MID][depth]
    poly(pts, base)
    md.polygon(pts, fill=255)
    # right plane (darkest) — offset blob clipped by drawing order trick:
    # draw mid plane shifted up-left, then top plane further up-left
    for (ox, oy, s, col) in [(-rx*0.16, -ry*0.22, 0.86, G_MID),
                              (-rx*0.26, -ry*0.42, 0.62, G_TOP)]:
        p2 = [(cx+ox+(x-cx)*s, cy+oy+(y-cy)*s) for x, y in pts]
        poly(p2, col)
    # underside crescent
    p3 = [(cx+(x-cx)*0.92, cy+ry*0.34+(y-cy)*0.55) for x, y in pts]
    # only lower half: redraw base-colour crescent via chord polygon
    lower = [p for p in p3 if p[1] > cy+ry*0.52]
    if len(lower) > 2:
        poly(lower, G_DEEP)
    # re-light top after crescent
    p4 = [(cx-rx*0.26+(x-cx)*0.55, cy-ry*0.46+(y-cy)*0.55) for x, y in pts]
    poly(p4, G_TOP)
    # rim light upper-left arc
    for i in range(n):
        a = 2*math.pi*i/n
        if math.pi*0.95 < a < math.pi*1.85:  # upper-left quadrant-ish
            x, y = pts[i]
            ellipse(x+3, y+3, 5, 3, G_HI)

for L in sorted(lobes, key=lambda z: z[4]):
    lobe(*L)

# ---------- leaf-cluster texture inside canopy ----------
px = canopy_mask.load()
for _ in range(1150):
    x = random.randint(20, W-20); y = random.randint(40, 360)
    if px[x, y] == 0:
        continue
    # value by position: top-left lit, bottom-right dark
    lit = (360-y)/360*0.65 + (W-x)/W*0.35
    r = random.random()
    if r < lit*0.26:
        col = G_HI if random.random() < 0.8 else G_PALE
    elif r > 0.90:
        col = G_DEEP
    elif r > 0.70:
        col = G_DARK
    else:
        continue
    s = random.randint(3, 6)
    d.ellipse([x-s, y-2, x+s, y+2], fill=col)
# hanging vines / moss strands from canopy underside
for vx in [128, 176, 338, 392, 228]:
    ln = random.randint(34, 64)
    for i in range(ln):
        x = vx + int(4*math.sin(i*0.22 + vx))
        y = 356 + i
        if i % 3 == 0:
            ellipse(x, y, 3, 2, G_MID if i % 6 else G_TOP)

# ---------- white crystal cluster at base + corruption tendrils ----------
def crystal(bx, by, hgt, wdt, lean):
    tip = (bx+lean, by-hgt)
    sh = by-hgt//3
    poly([(bx-wdt, by), (bx-wdt+3, sh), tip, (bx, by)], CRY_D)
    poly([(bx, by), tip, (bx+wdt-3, sh), (bx+wdt, by)], (196, 214, 222, 255))
    d.line([tip, (bx, by)], fill=CRY_L, width=2)
crystal(168, 592, 74, 17, -8)
crystal(196, 598, 48, 12, 6)
crystal(146, 598, 38, 10, -12)
crystal(356, 594, 56, 14, 10)
crystal(382, 600, 34, 9, 14)
for bx, by, hh in [(330,596,26),(352,600,18),(408,598,22)]:  # corruption shards
    poly([(bx-7,by),(bx+2,by-hh),(bx+8,by)], CORR_D)
    poly([(bx,by),(bx+2,by-hh),(bx+8,by)], CORR)

# ---------- lantern on front-left branch ----------
lx, ly = 132, 300
d.line([(130, 276), (lx, ly)], fill=INK, width=3)
poly([(lx-13, ly+8), (lx+13, ly+8), (lx+9, ly+38), (lx-9, ly+38)], GOLD_D)
poly([(lx-9, ly+13), (lx+9, ly+13), (lx+6, ly+33), (lx-6, ly+33)], GOLD)
ellipse(lx, ly+23, 4, 6, (255, 226, 150, 255))
d.line([(lx-13, ly+8), (lx+13, ly+8)], fill=INK, width=3)

# ---------- outline: dilate alpha, dark ink behind ----------
alpha = img.split()[3].point(lambda a: 255 if a > 40 else 0)
dil = alpha.filter(ImageFilter.MaxFilter(5))
outline = Image.new("RGBA", (W, H), INK)
outline.putalpha(dil)
out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
out.alpha_composite(outline)
out.alpha_composite(img)
# binary alpha
a = out.split()[3].point(lambda v: 255 if v > 40 else 0)
out.putalpha(a)

out.save("/home/hatch/workspace/your_files/tree-2d/tree_2d_pixel.png")

# previews (nearest-neighbour upscale x2 on dark/light)
for name, bg in [("preview_dark", (18, 22, 30, 255)), ("preview_light", (238, 238, 232, 255))]:
    prev = Image.new("RGBA", (W, H), bg)
    prev.alpha_composite(out)
    prev = prev.resize((W*2, H*2), Image.NEAREST)
    prev.convert("RGB").save(f"/home/hatch/workspace/your_files/tree-2d/{name}.png")

cols = len(set(out.convert("RGBA").getdata()) - {(0, 0, 0, 0)})
print("size", out.size, "colours(incl AA-free blends)", cols)
print("alpha values", sorted(set(a.getdata())))
