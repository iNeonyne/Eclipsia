#!/usr/bin/env python3
"""Hand-authored Briarford tree v2, pixel-code construction (NO AI generation).

Redo after Neonyne rejected v1 as frontal/flat/bright/repetitive ellipse pads.
Construction is isometric-volume first, per
Eclipsia_Complete_Art_Production_Pipeline_5_2vp0.md (256 PPU, 2:1 iso):
- Canopy = distinct lobe MASSES in 3 depth rows (back higher/smaller/darker,
  front lower/larger, overlapping trunk top). Every lobe is shaded as a
  3D form: lit top plane, mid front-left face, dark front-right face,
  near-black underside. Front/mid lobes cast an offset shadow crescent onto
  the row behind -> visible depth separation, not one flat disc.
- Leaf detail = authored irregular cluster templates (pointed sprig
  polygons, varied size/rotation/value), never ellipse pads.
- Trunk = cylindrical column shading (lit left rim, core shadow right),
  buttress fins, roots spreading along the 2:1 diamond axes
  (NW/NE back roots rise on screen, SW/SE front roots dive to ground tips).
- Branches: back branches thin/dark into back lobes; front SW/SE branches
  foreshortened toward viewer, occluding the trunk, tips seated under
  front-lobe undersides. Lantern hangs from the SE front branch.
- Contact shadow = separate iso-diamond sprite, offset down-right, dappled.
Canvas 512x640, pivot (256,612) unchanged. Deterministic seed.
Outputs layered .aseprite + layer PNGs + runtime/shadow PNGs + manifest.
"""
import json, math, random, struct, zlib, hashlib, shutil
from pathlib import Path
from PIL import Image, ImageDraw

W, H = 512, 640
PIVOT = (256, 612)
rng = random.Random(20261228)

def C(hexs, a=255):
    h = hexs.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

# Darker, desaturated dark-fantasy West ramps. Warm rim only at 7-8, sparse.
LEAF = [C(x) for x in ("#0a1810", "#12261a", "#1a3624", "#23482e", "#2e5738",
                       "#3c6b42", "#4b7c49", "#67915a", "#95ad68")]
BARK = [C(x) for x in ("#1a110a", "#2a1a0f", "#3d2716", "#53351e", "#6b4727",
                       "#86603a", "#a37c4c")]
MOSS = [C(x) for x in ("#1e3d26", "#2f5633", "#47703e")]
AMBER = [C(x) for x in ("#7a4414", "#c47a20", "#eda63e", "#ffe2a0")]
IRON = C("#1c2026")
STONE = [C(x) for x in ("#26262a", "#3b3a40", "#55545a", "#6e6d72")]

def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

# ---------------------------------------------------------------- canopy lobes
# cx, cy, rx, ry, tone offset, scallop profile (14 authored radius multipliers)
LOBES_BACK = [
    dict(cx=198, cy=118, rx=112, ry=80, tone=-1,
         sc=[1.02, .94, 1.06, .9, 1.0, .88, .96, 1.04, .92, 1.0, .9, .98, 1.05, .95]),
    dict(cx=336, cy=106, rx=84, ry=58, tone=-2,
         sc=[.96, 1.05, .9, 1.0, .92, 1.04, .9, .97, 1.03, .91, .99, .94, 1.02, .9]),
    dict(cx=100, cy=198, rx=62, ry=56, tone=-1,
         sc=[1.0, .9, 1.05, .93, .98, .88, 1.02, .95, .9, 1.04, .92, .99, .94, 1.01]),
    dict(cx=446, cy=196, rx=36, ry=36, tone=-2,
         sc=[.95, 1.04, .9, 1.0, .92, 1.03, .9, .98, 1.02, .93, .99, .95, 1.0, .92]),
]
LOBES_MID = [
    dict(cx=144, cy=240, rx=100, ry=78, tone=-1,
         sc=[1.03, .92, 1.0, .88, 1.05, .94, .9, 1.02, .95, .89, 1.04, .93, .98, 1.06]),
    dict(cx=264, cy=212, rx=112, ry=82, tone=0,
         sc=[.97, 1.05, .91, 1.01, .93, 1.06, .9, .96, 1.03, .92, .99, .9, 1.04, .95]),
    dict(cx=378, cy=244, rx=88, ry=70, tone=-1,
         sc=[1.01, .93, 1.05, .9, .98, .89, 1.03, .94, .91, 1.0, .95, .88, 1.02, .96]),
]
LOBES_FRONT = [
    dict(cx=156, cy=344, rx=104, ry=74, tone=0,
         sc=[1.04, .93, 1.0, .9, 1.06, .92, .88, 1.01, .96, .9, 1.05, .94, .97, 1.02]),
    dict(cx=368, cy=340, rx=88, ry=66, tone=-1,
         sc=[.98, 1.05, .92, 1.0, .9, 1.04, .93, .97, 1.02, .91, .99, .94, 1.03, .9]),
    dict(cx=242, cy=376, rx=52, ry=35, tone=-1,
         sc=[1.02, .92, 1.05, .9, .98, .93, 1.0, .95, .9, 1.03, .94, .99, .92, 1.04]),
]

def lobe_polygon(lobe, scale=1.0, dx=0, dy=0):
    """Authored scalloped silhouette: flattened top plane, dripping underside."""
    pts = []
    n = 42
    for i in range(n):
        th = i / n * 2 * math.pi
        # interpolate authored scallop profile
        f = i / n * len(lobe['sc'])
        i0 = int(f) % len(lobe['sc']); i1 = (i0 + 1) % len(lobe['sc'])
        m = lobe['sc'][i0] + (lobe['sc'][i1] - lobe['sc'][i0]) * (f - int(f))
        co, si = math.cos(th), math.sin(th)
        x = lobe['cx'] + co * lobe['rx'] * m * scale + dx
        y = lobe['cy'] + si * lobe['ry'] * m * scale * (0.84 if si < 0 else 1.0) + dy
        if si > 0.72:  # hanging drip points on underside
            y += (si - 0.72) * 34 * (0.5 + 0.5 * math.sin(th * 5 + lobe['cx']))
        pts.append((x, y))
    return pts

def lobe_value(lobe, u, v):
    """Plane shading: lit top, mid front-left, dark right face, black underside."""
    s = 3.2 - v * 2.6 - u * 1.1 + lobe['tone']
    if v > 0.42:
        s -= (v - 0.42) * 4.6
    if u > 0.38:
        s -= (u - 0.38) * 2.3
    return clamp(int(round(s)), 0, 8)

# Authored leaf-cluster templates (unit polygons, pointed sprig shapes).
TEMPLATES = [
    [(-1, .1), (-.62, -.68), (-.05, -1), (.55, -.78), (1, -.12), (.62, .52), (.08, .92), (-.52, .66)],
    [(-1, -.25), (-.45, -.9), (.25, -1), (.85, -.45), (1, .25), (.4, .8), (-.3, .95), (-.85, .45)],
    [(-.95, .35), (-.7, -.45), (-.15, -.95), (.5, -.7), (.95, -.05), (.55, .6), (-.05, .85), (-.6, .8)],
    [(-1, 0), (-.55, -.55), (-.3, -1), (.2, -.8), (.6, -1), (.95, -.3), (.7, .45), (.15, .9), (-.5, .7)],
    [(-.9, -.4), (-.2, -.95), (.55, -.85), (1, -.2), (.75, .55), (.2, .95), (-.45, .75), (-.95, .3)],
    [(-1, .3), (-.75, -.5), (-.1, -.8), (.45, -1), (.9, -.5), (1, .2), (.45, .7), (-.2, .95), (-.7, .75)],
    [(-.85, -.15), (-.5, -.85), (.1, -.7), (.55, -1), (1, -.35), (.8, .4), (.3, .85), (-.35, .9), (-.8, .5)],
    [(-1, -.1), (-.6, -.8), (.05, -.6), (.5, -.95), (.95, -.45), (.85, .35), (.35, .8), (-.25, .65), (-.75, .7)],
]
# hanging underside sprig (elongated, pointed down)
HANG = [(-.55, -1), (.1, -.85), (.6, -1), (.45, -.2), (.7, .45), (.15, 1), (-.25, .55), (-.65, .7), (-.4, -.1)]

def draw_cluster(d, x, y, size, val, hang=False, warm_ok=False):
    tpl = HANG if hang else rng.choice(TEMPLATES)
    rot = rng.uniform(-0.32, 0.32)
    flip = -1 if rng.random() < 0.5 else 1
    w = size * rng.uniform(0.85, 1.2)
    h = size * (1.15 if hang else rng.uniform(0.55, 0.8))
    def xf(p, s=1.0, ox=0.0, oy=0.0):
        px, py = p[0] * w * flip * s, p[1] * h * s
        return (x + ox + px * math.cos(rot) - py * math.sin(rot),
                y + oy + px * math.sin(rot) + py * math.cos(rot))
    # cast shadow of cluster onto mass below-right
    d.polygon([xf(p, 1.0, 3, 5) for p in tpl], fill=LEAF[max(0, val - 3)])
    # body
    d.polygon([xf(p) for p in tpl], fill=LEAF[val])
    # top face: smaller, different template, offset upper-left, one step up
    if rng.random() < 0.65 and val < 8:
        tpl2 = rng.choice(TEMPLATES)
        d.polygon([xf(p, rng.uniform(0.45, 0.65), -w * 0.14, -h * 0.2) for p in tpl2],
                  fill=LEAF[min(8, val + 1)])
    # leaf sprig strokes: small elongated diamonds drooping outward
    for _ in range(rng.randint(2, 4)):
        lx = x + rng.uniform(-w * 0.55, w * 0.55)
        ly = y + rng.uniform(-h * 0.5, h * 0.55)
        ln = rng.uniform(7, 14); ang = rng.uniform(0.5, 1.15) * (1 if lx >= x else -1)
        ex, ey = lx + math.sin(ang) * ln, ly + math.cos(ang) * ln * 0.7
        mx, my = (lx + ex) / 2, (ly + ey) / 2
        d.polygon([(lx, ly), (mx + 2.5, my), (ex, ey), (mx - 2.5, my)],
                  fill=LEAF[clamp(val + rng.choice([-2, -1, 1]), 0, 8)])
    # sparse warm rim tip, upper-left only
    if warm_ok and rng.random() < 0.16:
        d.polygon([(x - w * 0.75, y - h * 0.35), (x - w * 0.3, y - h * 0.85),
                   (x - w * 0.05, y - h * 0.4)], fill=LEAF[7])

def draw_lobe(img, lobe, cluster_size, composite_below=None, shadow_off=(0, 0)):
    d = ImageDraw.Draw(img)
    poly = lobe_polygon(lobe)
    # cast shadow crescent onto rows behind (clipped to what is already drawn)
    if composite_below is not None and shadow_off != (0, 0):
        smask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(smask).polygon(lobe_polygon(lobe, 1.0, *shadow_off), fill=255)
        below_a = composite_below.split()[3]
        smask = Image.composite(smask, Image.new("L", (W, H), 0),
                                below_a.point(lambda a: 255 if a > 0 else 0))
        sh = Image.new("RGBA", (W, H), (6, 16, 10, 0))
        sh.putalpha(smask.point(lambda a: 135 if a else 0))
        img.alpha_composite(sh)
        d = ImageDraw.Draw(img)
    # base mass: plane-shaded, one step under cluster values (gap shadow)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    base = layer(); bp = base.load(); mp = mask.load()
    x0 = max(0, int(lobe['cx'] - lobe['rx'] - 4)); x1 = min(W, int(lobe['cx'] + lobe['rx'] + 5))
    y0 = max(0, int(lobe['cy'] - lobe['ry'] - 4)); y1 = min(H, int(lobe['cy'] + lobe['ry'] + 22))
    for yy in range(y0, y1):
        v = (yy - lobe['cy']) / lobe['ry']
        for xx in range(x0, x1):
            if mp[xx, yy]:
                u = (xx - lobe['cx']) / lobe['rx']
                bp[xx, yy] = LEAF[max(0, lobe_value(lobe, u, v) - 1)]
    img.alpha_composite(base)
    d = ImageDraw.Draw(img)
    # clusters on jittered grid, painted top/back first so lower overlap
    pts = []
    step = cluster_size * 0.52
    gy = lobe['cy'] - lobe['ry']
    while gy < lobe['cy'] + lobe['ry'] * 1.05:
        gx = lobe['cx'] - lobe['rx']
        while gx < lobe['cx'] + lobe['rx']:
            jx = gx + rng.uniform(-step * 0.45, step * 0.45)
            jy = gy + rng.uniform(-step * 0.45, step * 0.45)
            u = (jx - lobe['cx']) / lobe['rx']; v = (jy - lobe['cy']) / lobe['ry']
            if u * u + v * v < 0.96 and rng.random() > 0.1:
                pts.append((jy, jx, u, v))
            gx += step
        gy += step * 0.82
    pts.sort()
    for jy, jx, u, v in pts:
        val = clamp(lobe_value(lobe, u, v) + rng.choice([-1, 0, 0, 0, 1]), 0, 8)
        if v > 0.45:
            val = min(val, 2)
        size = cluster_size * rng.uniform(0.72, 1.32)
        if v < -0.35:
            size *= 0.85          # top-plane clusters smaller (further/foreshortened)
        if v > 0.3:
            size *= 1.14          # front/underside clusters larger (nearer)
        draw_cluster(d, jx, jy, size, val, hang=(v > 0.62),
                     warm_ok=(v < -0.25 and u < 0.25))

# ---------------------------------------------------------------- trunk/branches
def tube(d, path, w0, w1, base=2, lit=4, shadow=0, dark=False):
    """Tapered branch/trunk tube with cylindrical lit/shadow stripes."""
    # body polygon from perpendicular offsets
    left, right = [], []
    n = len(path)
    for i, (x, y) in enumerate(path):
        t = i / (n - 1)
        wdt = (w0 + (w1 - w0) * t) / 2
        if i == 0:
            dx, dy = path[1][0] - x, path[1][1] - y
        elif i == n - 1:
            dx, dy = x - path[i - 1][0], y - path[i - 1][1]
        else:
            dx, dy = path[i + 1][0] - path[i - 1][0], path[i + 1][1] - path[i - 1][1]
        ln = max(1.0, math.hypot(dx, dy))
        nx, ny = -dy / ln, dx / ln
        left.append((x + nx * wdt, y + ny * wdt))
        right.append((x - nx * wdt, y - ny * wdt))
    d.polygon(left + right[::-1], fill=BARK[base])
    for (x, y), t in zip(path, [i / (n - 1) for i in range(n)]):
        r = (w0 + (w1 - w0) * t) / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=BARK[base])
    # stripes: lit upper-left, core shadow lower-right (offset along path normal avg)
    for off_frac, col, wf in [(-0.42, lit, 0.34), (0.45, shadow, 0.4)]:
        sp = []
        for i, (x, y) in enumerate(path):
            t = i / (n - 1)
            wdt = (w0 + (w1 - w0) * t) / 2
            if i == 0:
                dx, dy = path[1][0] - x, path[1][1] - y
            elif i == n - 1:
                dx, dy = x - path[i - 1][0], y - path[i - 1][1]
            else:
                dx, dy = path[i + 1][0] - path[i - 1][0], path[i + 1][1] - path[i - 1][1]
            ln = max(1.0, math.hypot(dx, dy))
            nx, ny = -dy / ln, dx / ln
            # choose normal side facing upper-left for lit, lower-right for shadow
            sgn = 1 if (nx - ny) >= 0 else -1
            if off_frac > 0:
                sgn = -sgn
            sp.append((x + sgn * nx * wdt * abs(off_frac) * 1.6,
                       y + sgn * ny * wdt * abs(off_frac) * 1.6))
        d.line(sp, fill=BARK[col], width=max(2, int(w0 * wf)), joint="curve")

def build_trunk():
    img = layer(); d = ImageDraw.Draw(img)
    # back roots first (NW/NE along diamond axes, rising on screen, occluded)
    tube(d, [(242, 590), (218, 572), (200, 560)], 26, 6, base=1, lit=2, shadow=0)
    tube(d, [(204, 562), (194, 578)], 8, 3, base=1, lit=2, shadow=0)
    tube(d, [(270, 590), (294, 572), (312, 560)], 26, 6, base=1, lit=2, shadow=0)
    tube(d, [(308, 562), (318, 578)], 8, 3, base=1, lit=2, shadow=0)
    # back branches into back/mid lobes (thin, dark)
    tube(d, [(256, 380), (228, 302), (208, 228), (200, 180)], 24, 7, base=1, lit=3, shadow=0)
    tube(d, [(258, 378), (306, 300), (334, 232), (340, 190)], 22, 7, base=1, lit=2, shadow=0)
    tube(d, [(250, 394), (190, 352), (148, 308)], 20, 8, base=2, lit=4, shadow=0)
    tube(d, [(264, 394), (326, 350), (376, 300)], 20, 8, base=1, lit=3, shadow=0)
    tube(d, [(256, 372), (262, 292), (266, 224)], 20, 8, base=2, lit=3, shadow=0)
    # main trunk column: authored centerline + half-widths, cylindrical shading
    spine = [(612, 256, 34), (560, 250, 29), (500, 257, 25), (445, 249, 22),
             (400, 255, 20), (368, 256, 18)]
    def center_half(y):
        for (y0, c0, h0), (y1, c1, h1) in zip(spine, spine[1:]):
            if y1 <= y <= y0:
                t = (y - y1) / (y0 - y1)
                return c1 + (c0 - c1) * t, h1 + (h0 - h1) * t
        return spine[-1][1], spine[-1][2]
    tp = img.load()
    for y in range(360, 614):
        c, hw = center_half(y)
        for x in range(int(c - hw - 2), int(c + hw + 3)):
            t = (x - c) / hw
            if abs(t) > 1:
                continue
            if t < -0.84: idx = 5
            elif t < -0.45: idx = 3
            elif t < -0.05: idx = 2
            elif t < 0.38: idx = 1
            elif t < 0.78: idx = 1
            else: idx = 0
            # broken vertical furrow rhythm
            fur = math.sin((x - c) * 0.55 + math.sin(y * 0.021) * 2.2)
            if fur > 0.86 and y % 47 > 6:
                idx = max(0, idx - 2)
            elif fur < -0.88 and t < 0.2:
                idx = min(6, idx + 1)
            tp[x, y] = BARK[idx]
    d = ImageDraw.Draw(img)
    # knots
    for kx, ky, kr in [(250, 492, 8), (266, 545, 6)]:
        d.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], fill=BARK[0])
        d.ellipse([kx - kr // 2, ky - kr // 2, kx + kr // 2, ky + kr // 2], fill=BARK[3])
        d.arc([kx - kr, ky - kr, kx + kr, ky + kr], 110, 290, fill=BARK[5], width=3)
    # buttress fins: SW / SE side fins + narrow front ridge fin
    d.polygon([(234, 518), (240, 612), (188, 624)], fill=BARK[2])          # SW fin lit face
    d.polygon([(234, 518), (226, 600), (188, 624)], fill=BARK[3])
    d.line([(234, 518), (188, 624)], fill=BARK[5], width=3)
    d.polygon([(280, 518), (274, 612), (326, 624)], fill=BARK[1])          # SE fin shadow face
    d.polygon([(280, 518), (288, 600), (326, 624)], fill=BARK[0])
    d.line([(280, 518), (326, 624)], fill=BARK[2], width=3)
    d.polygon([(256, 550), (244, 612), (256, 615)], fill=BARK[3])          # front fin left
    d.polygon([(256, 550), (268, 612), (256, 615)], fill=BARK[0])          # front fin right
    d.line([(256, 550), (256, 613)], fill=BARK[5], width=3)
    # front roots SW/SE diving to ground tips + small south root
    tube(d, [(238, 590), (198, 610), (158, 628)], 28, 7, base=2, lit=4, shadow=0)
    tube(d, [(276, 590), (316, 610), (354, 628)], 28, 7, base=1, lit=3, shadow=0)
    tube(d, [(256, 600), (256, 620), (254, 632)], 22, 7, base=2, lit=4, shadow=0)
    # rootlets
    tube(d, [(196, 612), (176, 626)], 9, 4, base=1, lit=3, shadow=0)
    tube(d, [(318, 612), (338, 624)], 9, 4, base=1, lit=2, shadow=0)
    # moss on shaded base / root tops (muted, clustered polygons not ellipses)
    for _ in range(8):
        x = rng.uniform(258, 290); y = rng.uniform(565, 606)
        s = rng.uniform(4, 8)
        tpl = rng.choice(TEMPLATES)
        d.polygon([(x + p[0] * s, y + p[1] * s * 0.5) for p in tpl],
                  fill=rng.choice(MOSS[:2]))
    return img

def build_front_branches():
    img = layer(); d = ImageDraw.Draw(img)
    # SW front branch: toward viewer (down-left), then up under F1; occludes trunk
    tube(d, [(252, 406), (206, 446), (166, 450), (150, 418), (146, 386)], 23, 9,
         base=2, lit=5, shadow=0)
    tube(d, [(190, 444), (164, 464), (140, 466)], 11, 5, base=2, lit=4, shadow=0)
    # SE front branch: toward viewer (down-right), up under F2; carries lantern
    tube(d, [(262, 400), (312, 430), (352, 430), (368, 404), (372, 376)], 20, 9,
         base=1, lit=4, shadow=0)
    tube(d, [(330, 434), (354, 452), (380, 454)], 10, 5, base=1, lit=3, shadow=0)
    return img

def build_shadow():
    img = layer(); d = ImageDraw.Draw(img)
    cx, cy = 284, 580   # offset down-right of pivot (256,612) canopy projection
    def diamond(rx, ry, alpha):
        pts = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
        # scalloped edge: blob circles along edges
        d.polygon(pts, fill=(8, 20, 13, alpha))
        for i in range(4):
            x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % 4]
            for t in (0.22, 0.45, 0.68, 0.88):
                bx = x0 + (x1 - x0) * t + rng.uniform(-7, 7)
                by = min(618, y0 + (y1 - y0) * t + rng.uniform(-4, 4))
                r = rng.uniform(13, 26)
                d.ellipse([bx - r, by - r * 0.5, bx + r, by + r * 0.5],
                          fill=(8, 20, 13, alpha))
    diamond(174, 56, 62)
    diamond(140, 46, 88)
    diamond(102, 34, 112)
    # contact core under trunk/roots
    d.polygon([(262, 566), (356, 602), (262, 636), (168, 602)], fill=(5, 14, 9, 140))
    # dapple holes (light through canopy)
    px = img.load()
    for _ in range(26):
        hx = rng.uniform(150, 430); hy = rng.uniform(548, 626)
        r = rng.uniform(6, 15)
        for yy in range(int(hy - r), int(hy + r)):
            for xx in range(int(hx - r * 1.8), int(hx + r * 1.8)):
                if 0 <= xx < W and 0 <= yy < H and ((xx - hx) / (r * 1.8)) ** 2 + ((yy - hy) / r) ** 2 < 1:
                    r0, g0, b0, a0 = px[xx, yy]
                    px[xx, yy] = (r0, g0, b0, int(a0 * 0.35))
    return img

def build_details(canopy_alpha):
    img = layer(); d = ImageDraw.Draw(img)
    # hanging vine strands from front undersides (sparse, tapered, leaf diamonds)
    for x, y, ln in [(96, 402, 54), (300, 424, 48), (424, 396, 60), (140, 420, 32)]:
        sway = rng.uniform(-7, 7)
        path = [(x + sway * math.sin(i / ln * math.pi), y + i) for i in range(0, ln, 6)]
        d.line(path, fill=MOSS[0], width=3)
        for i in range(8, ln, 17):
            lx = x + sway * math.sin(i / ln * math.pi)
            s = rng.uniform(4, 7)
            d.polygon([(lx, y + i), (lx + s, y + i + s * 0.6), (lx + 2, y + i + s * 1.3),
                       (lx - s * 0.7, y + i + s * 0.5)], fill=rng.choice(MOSS[:2]))
    # selout: dark bottom/right edge, broken warm rim on upper-left edge only
    ap = canopy_alpha.load()
    px = img.load()
    for y in range(2, H - 4):
        for x in range(2, W - 4):
            if ap[x, y] == 0:
                continue
            if ap[x, y + 3] == 0 or ap[x + 3, y] == 0:
                px[x, y] = LEAF[0]
            elif (ap[x - 3, y] == 0 or ap[x, y - 3] == 0) and y < 330:
                seg = ((x // 16) * 7 + (y // 16) * 13) % 5
                if seg in (0, 1):
                    px[x, y] = LEAF[7] if seg == 0 else LEAF[6]
    # nearest branch segments pass IN FRONT of centre lobe (depth sandwich)
    tube(d, [(252, 404), (212, 440), (180, 449)], 22, 13, base=2, lit=5, shadow=0)
    tube(d, [(262, 398), (304, 426), (338, 431)], 19, 12, base=1, lit=4, shadow=0)
    # lantern hanging from SE front branch (foreground depth cue, warm accent)
    lx, ly = 346, 494
    d.line([(334, 431), (lx, ly - 18)], fill=IRON, width=3)
    d.rectangle([lx - 12, ly - 18, lx + 12, ly - 12], fill=IRON)
    d.rectangle([lx - 9, ly - 12, lx + 9, ly + 14], fill=AMBER[1])
    d.rectangle([lx - 5, ly - 8, lx + 5, ly + 10], fill=AMBER[2])
    d.rectangle([lx - 2, ly - 4, lx + 2, ly + 6], fill=AMBER[3])
    d.rectangle([lx - 12, ly + 14, lx + 12, ly + 19], fill=IRON)
    for dx in (-9, 9):
        d.line([lx + dx, ly - 12, lx + dx, ly + 14], fill=IRON, width=3)
    # iso stones at root tips: diamond top plane + two front faces
    for sx, sy, s in [(150, 619, 12), (366, 617, 11), (222, 627, 8)]:
        d.polygon([(sx, sy - s * 0.5), (sx + s, sy), (sx, sy + s * 0.5), (sx - s, sy)],
                  fill=STONE[2])
        d.polygon([(sx - s, sy), (sx, sy + s * 0.5), (sx, sy + s * 0.95), (sx - s, sy + s * 0.45)],
                  fill=STONE[1])
        d.polygon([(sx + s, sy), (sx, sy + s * 0.5), (sx, sy + s * 0.95), (sx + s, sy + s * 0.45)],
                  fill=STONE[0])
    # grass blades at base (dark, sparse)
    for _ in range(30):
        x = rng.choice([rng.uniform(158, 215), rng.uniform(298, 356)]); y = rng.uniform(612, 632)
        ln = rng.uniform(6, 11); lean = rng.uniform(-6, 6)
        d.line([(x, y), (x + lean, y - ln)], fill=rng.choice(MOSS[:2]), width=2)
    return img

# ---------------------------------------------------------------- assemble
shadow = build_shadow()
trunk = build_trunk()

composite = layer()
composite.alpha_composite(trunk)

canopy_back = layer()
# interior dark mass behind lobes so inter-lobe gaps read as depth, not sky
d = ImageDraw.Draw(canopy_back)
for lobe in LOBES_BACK + LOBES_MID:
    d.polygon(lobe_polygon(lobe, 0.97), fill=LEAF[0])
for lobe in LOBES_BACK:
    draw_lobe(canopy_back, lobe, cluster_size=21)
composite.alpha_composite(canopy_back)

canopy_mid = layer()
for lobe in LOBES_MID:
    draw_lobe(canopy_mid, lobe, cluster_size=27,
              composite_below=composite, shadow_off=(8, 12))
composite.alpha_composite(canopy_mid)

front_branches = build_front_branches()
composite.alpha_composite(front_branches)

canopy_front = layer()
for lobe in LOBES_FRONT:
    draw_lobe(canopy_front, lobe, cluster_size=33,
              composite_below=composite, shadow_off=(11, 15))
composite.alpha_composite(canopy_front)

canopy_alpha = layer()
for im in (canopy_back, canopy_mid, canopy_front):
    canopy_alpha.alpha_composite(im)
details = build_details(canopy_alpha.split()[3])
composite.alpha_composite(details)

guides = layer(); gd = ImageDraw.Draw(guides)
cx, cy = PIVOT
gd.polygon([(cx, cy - 64), (cx + 128, cy), (cx, cy + 64), (cx - 128, cy)],
           outline=(255, 0, 255, 255), width=2)
for dx, dy in [(-128, -64), (128, -64), (-128, 64), (128, 64)]:
    gd.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 0, 255, 160), width=1)
gd.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 0, 255, 255))

LAYERS = [("00_GUIDES", guides, False), ("01_SHADOW", shadow, True),
          ("02_TRUNK", trunk, True), ("03_CANOPY_BACK", canopy_back, True),
          ("04_CANOPY_MID", canopy_mid, True), ("05_FRONT_BRANCHES", front_branches, True),
          ("06_CANOPY_FRONT", canopy_front, True), ("07_DETAILS", details, True)]

runtime = composite.copy()
runtime.putalpha(runtime.split()[3].point(lambda v: 255 if v >= 128 else 0))

here = Path(__file__).parent
proj = here.parents[3]
out_png = proj / "assets/world/west/vegetation/west_briarford_tree.png"
out_shadow = proj / "assets/world/west/vegetation/west_briarford_tree_shadow.png"
out_png.parent.mkdir(parents=True, exist_ok=True)
runtime.save(out_png); shadow.save(out_shadow)
for name, img, vis in LAYERS:
    img.save(here / f"layer_{name.lower()}.png")
# remove stale v1 layer files no longer in the layer stack
for stale in ("layer_03_canopy.png", "layer_04_details.png"):
    p = here / stale
    if p.exists():
        p.unlink()

# ---------- layered .aseprite source (format v1, zlib cels) ----------
def chunk(typ, payload):
    return struct.pack("<IH", 6 + len(payload), typ) + payload
def string(s):
    b = s.encode(); return struct.pack("<H", len(b)) + b
chunks = b""
for i, (name, img, vis) in enumerate(LAYERS):
    chunks += chunk(0x2004, struct.pack("<HHHHH", 1 if vis else 0, 0, 0, 255, 0)
                    + b"\x00\x00\x00" + string(name))
for i, (name, img, vis) in enumerate(LAYERS):
    cel = (struct.pack("<HhhBH", i, 0, 0, 255, 2) + b"\x00" * 7
           + struct.pack("<HH", W, H) + zlib.compress(img.tobytes(), 6))
    chunks += chunk(0x2005, cel)
frame = (struct.pack("<IHHH", 16 + len(chunks), 0xF1FA, len(LAYERS) * 2, 100)
         + b"\x00\x00" + struct.pack("<I", len(LAYERS) * 2) + chunks)
header = (struct.pack("<IHHHHHIH", 128 + len(frame), 0xA5E0, 1, W, H, 32, 1, 100)
          + b"\x00" * 8 + bytes([0]) + b"\x00" * 3 + struct.pack("<HH", 0, 0) + b"\x00" * 92)
assert len(header) == 128
ase = here / "west_briarford_tree.aseprite"
ase.write_bytes(header + frame)

colors = len({p for p in runtime.getdata() if p[3] > 0})
manifest = {
    "asset_id": "west_briarford_tree", "status": "candidate",
    "version": 2,
    "method": "hand-authored pixel code (make_tree.py), NO AI image generation; "
              "v2 redo: iso lobe-mass canopy (top/front-left/right/underside planes, "
              "3 depth rows, cast-shadow gaps), authored cluster templates, "
              "diamond-axis roots, foreshortened front branches",
    "pipeline": "Eclipsia_Complete_Art_Production_Pipeline_5_2vp0.md",
    "canvas_px": [W, H], "ppu": 256, "world_units": [W / 256, H / 256],
    "pivot_px": list(PIVOT), "footprint_diamond_px": [256, 128],
    "source": str(ase.relative_to(proj)),
    "runtime_png": str(out_png.relative_to(proj)),
    "shadow_png": str(out_shadow.relative_to(proj)),
    "layers": [n for n, _, _ in LAYERS], "distinct_colours": colors,
    "palette_leaf": ["#%02x%02x%02x" % c[:3] for c in LEAF],
    "palette_bark": ["#%02x%02x%02x" % c[:3] for c in BARK],
    "alpha": "binary (runtime tree); shadow partial-alpha separate sprite",
    "import": "lossless, no mipmaps, nearest",
    "sha256_png": hashlib.sha256(out_png.read_bytes()).hexdigest(),
    "sha256_shadow": hashlib.sha256(out_shadow.read_bytes()).hexdigest(),
    "sha256_source": hashlib.sha256(ase.read_bytes()).hexdigest(),
    "provenance": "original, authored 2026-12-27, no external art",
    "review": "candidate only; independent QC pending (maker does not self-QC)",
}
(here / "manifest.json").write_text(json.dumps(manifest, indent=2))
your = Path.home() / "workspace/your_files/tree-pipeline"
your.mkdir(parents=True, exist_ok=True)
shutil.copyfile(out_png, your / "west_briarford_tree.png")
shutil.copyfile(here / "manifest.json", your / "manifest.json")
print(json.dumps(manifest, indent=2))
