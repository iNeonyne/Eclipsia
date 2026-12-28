#!/usr/bin/env python3
"""Eclipsia Ch1 map v2 — PLANNING DIAGRAM (not a Unity screenshot).

Anchors (zones/POIs) copied from Assets/Data/WestMapLevel.cs + Gate1ALevel.cs
(128x128u, run 5.2u/s). Landform layer (ridge/terraces, watershed stream,
Briarford ford, Millow millrace, coast/plains edge) is v2 design intent /
candidate — proposed, not implemented in game code.
"""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent / "ch1-map-v2.png"
W, H = 3400, 2420
img = Image.new("RGB", (W, H), (18, 20, 28))
d = ImageDraw.Draw(img, "RGBA")

INK = (242, 234, 214); MUT = (186, 192, 208); GOLD = (255, 222, 120)
TEAL = (110, 225, 200); RED = (255, 140, 140); VIOLET = (178, 110, 235)
PANEL = (28, 31, 43); LINE = (190, 160, 90)

def font(sz, bold=False):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf", sz)

def text(x, y, s, sz=28, col=INK, bold=False, anchor="la"):
    d.text((x, y), s, font=font(sz, bold), fill=col, anchor=anchor)

def wrap(x, y, s, width_chars, sz=27, col=(225, 228, 238), bold=False, lh=38):
    import textwrap
    for ln in textwrap.wrap(s, width_chars):
        text(x, y, ln, sz, col, bold); y += lh
    return y

def chip(x, y, s, sz=27, col=INK, edge=(220, 200, 150)):
    f = font(sz, True); bb = d.textbbox((0, 0), s, font=f)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    d.rounded_rectangle([x - 10, y - 6, x + w + 10, y + h + 12], 9,
                        fill=(14, 16, 24, 228), outline=edge, width=2)
    d.text((x, y), s, font=f, fill=col)
    return w + 20

# ---------- header ----------
d.rounded_rectangle([26, 26, W - 26, H - 26], 30, fill=(24, 27, 38), outline=LINE, width=3)
text(64, 48, "ECLIPSIA — Chapter 1 Map Remake v2", 56, INK, True)
text(64, 122, "PLANNING DIAGRAM — design intent only · NOT a Unity screenshot · NOT production art · candidate, awaiting verdict",
     29, GOLD, True)

# ---------- map frame ----------
MX, MY, MS = 64, 190, 1660          # map square; world -64..64 both axes
def X(x): return MX + (x + 64) / 128 * MS
def Y(y): return MY + (64 - y) / 128 * MS
def P(x, y): return (X(x), Y(y))
def R(x, y, w, h): return [X(x), Y(y + h), X(x + w), Y(y)]

# base: plains, darker west wilds, pale east/south plains
d.rectangle([MX, MY, MX + MS, MY + MS], fill=(66, 88, 58))
d.rectangle(R(18, -64, 46, 128), fill=(92, 104, 62, 120))     # east plains
d.rectangle(R(-64, -64, 128, 26), fill=(88, 100, 60, 90))     # south plains
random.seed(11)
for _ in range(700):
    x, y = random.uniform(-63, 63), random.uniform(-63, 63)
    r = random.uniform(5, 20)
    d.ellipse([X(x) - r, Y(y) - r / 2, X(x) + r, Y(y) + r / 2],
              fill=random.choice([(76, 100, 62, 80), (58, 80, 50, 80), (104, 116, 72, 60)]))

# coast edge: far-west band beyond playable rim + shore hatch
d.rectangle(R(-64, -64, 4.5, 128), fill=(52, 84, 104))
for yy in range(-62, 64, 4):
    d.line([P(-59.5, yy), P(-61.5, yy + 2)], fill=(190, 220, 235, 160), width=3)
text(X(-62) + 6, Y(2), "COAST /\nPLAINS\nEDGE", 24, (210, 232, 245), True)
text(X(-62) + 6, Y(-50), "(beyond\nplayable\nrim)", 21, (170, 205, 225))

# corruption front NW: jagged violet-black mass + front line
corr = [(-60, 62), (-26, 62), (-28, 48), (-36, 40), (-30, 32), (-40, 26), (-52, 30), (-60, 38)]
d.polygon([P(x, y) for x, y in corr], fill=(52, 34, 78, 215))
front = [(-26, 62), (-28, 48), (-36, 40), (-30, 32), (-40, 26), (-52, 30)]
d.line([P(x, y) for x, y in front], fill=VIOLET, width=7)
for cx, cy, s in [(-48, 52, 26), (-40, 44, 18), (-52, 38, 15), (-34, 54, 14)]:
    px, py = P(cx, cy)
    d.polygon([(px, py - s), (px + s * .55, py + s * .7), (px - s * .55, py + s * .7)], fill=(196, 130, 255))

# ridge / terraces: contour arcs NW->N->NE + height bands at opening
for k, (rx, ry) in enumerate([(46, 20), (38, 15), (30, 10)]):
    d.arc([X(-6) - rx * 13, Y(30) - ry * 13, X(-6) + rx * 13, Y(30) + ry * 13],
          start=195, end=345, fill=(214, 196, 150, 150 - k * 30), width=4)
for (x1, y1, x2, y2) in [(-24, 52, 30, 58), (-20, 46, 34, 52), (30, 44, 56, 40)]:
    d.line([P(x1, y1), P(x2, y2)], fill=(214, 196, 150, 110), width=4)
# terrace blocks: crater 0 / sanctuary 1 / clearing 2
d.ellipse([X(-9), Y(7), X(9), Y(-9)], fill=(150, 118, 82, 190), outline=(240, 220, 180), width=3)
d.ellipse([X(-5), Y(3), X(5), Y(-5)], fill=(110, 86, 60, 200))
d.rectangle(R(10, 8, 12, 10), fill=(226, 198, 132, 185), outline=(255, 240, 200), width=3)
d.rectangle(R(-8, 22, 16, 12), fill=(176, 150, 112, 185), outline=(255, 240, 200), width=3)
chip(X(19), Y(5.2), "band 1 terrace", 22)
chip(X(-7.5), Y(36.8), "band 2 terrace", 22)

# fields (Millow W, Briarford E) + graves rows
for fx, fy in [(-56, -16), (-50, -16), (-56, -52), (48, -20), (48, -52), (36, -54)]:
    d.rectangle(R(fx, fy, 9, 7), fill=(168, 156, 84, 130), outline=(220, 205, 140, 140), width=2)
    for i in range(1, 4):
        d.line([P(fx, fy + i * 1.75), P(fx + 9, fy + i * 1.75)], fill=(220, 205, 140, 110), width=2)
for gx in range(-4, 18, 3):
    for gy in (-34, -40, -46):
        px, py = P(gx, gy)
        d.rectangle([px - 5, py - 11, px + 5, py + 11], fill=(185, 190, 195))

# watershed stream: NW ridge -> Millow millrace -> south -> Briarford ford -> east plains
stream = [(-34, 38), (-37, 22), (-39, 6), (-40, -12), (-41, -22), (-38, -33),
          (-26, -40), (-8, -43), (12, -43), (30, -42), (42, -40), (54, -43), (63, -46)]
d.line([P(x, y) for x, y in stream], fill=(70, 140, 190), width=15, joint="curve")
d.line([P(x, y) for x, y in stream], fill=(140, 205, 240), width=7, joint="curve")
# millrace: engineered parallel channel at Millow
race = [(-44.5, -20), (-45, -28), (-43.5, -35)]
d.line([P(x, y) for x, y in race], fill=(70, 140, 190), width=9, joint="curve")
d.line([P(x, y) for x, y in race], fill=(170, 225, 250), width=4, joint="curve")
for ax, ay, ang in [(-38.5, 12, 95), (-34, -37, 55), (2, -43, 0), (36, -41, -8)]:
    px, py = P(ax, ay); a = math.radians(ang)
    d.polygon([(px + 16 * math.cos(a), py + 16 * math.sin(a)),
               (px + 12 * math.cos(a + 2.5), py + 12 * math.sin(a + 2.5)),
               (px + 12 * math.cos(a - 2.5), py + 12 * math.sin(a - 2.5))], fill=(210, 240, 255))
chip(X(-30), Y(2), "watershed stream ↓", 24, (200, 235, 255), (110, 180, 220))
chip(X(-58), Y(-27), "millrace", 24, (200, 235, 255), (110, 180, 220))
chip(X(22), Y(-47.5), "Briarford ford (shallow crossing)", 24, (200, 235, 255), (110, 180, 220))

# zone outlines (existing authored zones)
zones = [("banner_road", 22, -20, 30, 44), ("briarford", 32, -44, 22, 22),
         ("millow", -54, -42, 24, 24), ("veywatch", 34, 24, 22, 18),
         ("aldenmere_approach", -16, 38, 50, 24), ("graves", -8, -48, 28, 20),
         ("corruption_front", -58, 26, 32, 32), ("causeway", 0, 14, 10, 4)]
for zid, zx, zy, zw, zh in zones:
    d.rectangle(R(zx, zy, zw, zh), outline=(255, 255, 255, 70), width=2)

# streaming cells 32u
for c in range(-32, 64, 32):
    d.line([X(c), MY, X(c), MY + MS], fill=(255, 255, 255, 42), width=2)
    d.line([MX, Y(c), MX + MS, Y(c)], fill=(255, 255, 255, 42), width=2)
text(MX + 14, MY + MS - 40, "grid = 32u streaming cell (seamless)", 23, (230, 235, 245))

# route hierarchy: regional roads (thick), local (mid), desire line (dotted)
def road(pts, wdt=15, col=(214, 190, 140), core=(238, 224, 182)):
    d.line([P(x, y) for x, y in pts], fill=col, width=wdt, joint="curve")
    d.line([P(x, y) for x, y in pts], fill=core, width=max(3, wdt - 7), joint="curve")
road([(42, -40), (42, 24), (44, 30)])                       # banner road N-S
road([(22, 13), (42, 13)])                                  # sanctuary -> banner road
road([(-8, -6), (-24, -18), (-34, -26), (-42, -30)])       # Millow road
road([(-42, -34), (-30, -38), (-8, -38), (20, -38), (42, -38), (42, -33)])  # south road
road([(-42, -22), (-42, 26), (-44, 40)])                    # north road to corruption
road([(0, 38), (0, 44), (16, 48)])                          # Aldenmere approach
road([(38, 34), (24, 42), (16, 48)], 11)                    # Veywatch -> approach (local)
road([(2, -2), (12, 4), (16, 10)], 11)                      # crater -> sanctuary (local)
road([(12, 14), (6, 16), (2, 20), (0, 25)], 11)             # causeway
def dotted(pts, col, wdt=5, gap=26):
    for (a, b), (c, e) in zip(pts, pts[1:]):
        x1, y1, x2, y2 = X(a), Y(b), X(c), Y(e)
        L = math.hypot(x2 - x1, y2 - y1); n = max(1, int(L // gap))
        for i in range(n + 1):
            t = i / n
            d.ellipse([x1 + (x2 - x1) * t - wdt, y1 + (y2 - y1) * t - wdt,
                       x1 + (x2 - x1) * t + wdt, y1 + (y2 - y1) * t + wdt], fill=col)
dotted([(6, -34), (10, -20), (16, -8), (24, 2)], (200, 215, 190))   # desire line graves->shrine
dotted([(-30, 8), (-18, 2), (-9, -3)], (200, 215, 190))             # desire line spire->crater

def dashed(pts, col, wdt=8):
    for (a, b), (c, e) in zip(pts, pts[1:]):
        x1, y1, x2, y2 = X(a), Y(b), X(c), Y(e)
        L = math.hypot(x2 - x1, y2 - y1); n = max(1, int(L // 30))
        for i in range(n):
            if i % 2 == 0:
                t1, t2 = i / n, min(1, (i + .62) / n)
                d.line([x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1,
                        x1 + (x2 - x1) * t2, y1 + (y2 - y1) * t2], fill=col, width=wdt)
# optional loops (teal) under story spine (gold)
dashed([(-8, -6), (-24, -18), (-42, -30), (-30, -38), (6, -38), (42, -38), (42, -30)], TEAL, 7)
dashed([(42, 13), (42, 30), (24, 42), (16, 48)], TEAL, 7)
dashed([(2, -2), (12, 4), (16, 11), (10, 15), (2, 20), (0, 26)], GOLD, 9)          # 1-2-3-4
dashed([(0, 26), (2, 20), (10, 15), (20, 13), (42, 13), (42, -16), (42, -29)], GOLD, 9)  # 4->5 return
dashed([(0, 33), (0, 42), (14, 47)], RED, 7)                                        # post-boss drop

# quiet combat ground (clear telegraph space, low clutter)
for qx, qy, qw, qh, lab in [(12, 0, 9, 6, "Q"), (30, 2, 10, 7, "Q"),
                            (2, -36, 12, 7, "Q"), (6, 42, 11, 6, "Q"), (-46, 42, 10, 7, "Q")]:
    d.ellipse([X(qx - qw / 2), Y(qy + qh / 2), X(qx + qw / 2), Y(qy - qh / 2)],
              outline=(255, 255, 255, 170), width=3)
    text(X(qx), Y(qy), lab, 26, (255, 255, 255), True, "mm")
# boss arena ring
d.ellipse([X(-6.5), Y(33.5), X(6.5), Y(20.5)], outline=(255, 110, 110), width=5)

# landmark silhouettes (hierarchy by size)
def shrine(x, y, s, col=GOLD):
    px, py = P(x, y)
    d.polygon([(px, py - s), (px + s * .8, py + s * .5), (px - s * .8, py + s * .5)], fill=col)
    d.rectangle([px - s * .45, py + s * .1, px + s * .45, py + s * .85], fill=(40, 36, 30))
def tower(x, y, s, col=(225, 220, 205)):
    px, py = P(x, y)
    d.rectangle([px - s * .35, py - s, px + s * .35, py + s * .8], fill=col)
    d.polygon([(px - s * .55, py - s), (px + s * .55, py - s), (px, py - s * 1.55)], fill=(150, 70, 60))
def houses(cx, cy, n=7, spread=5.5, seed=3):
    random.seed(seed)
    for _ in range(n):
        hx, hy = cx + random.uniform(-spread, spread), cy + random.uniform(-spread * .7, spread * .7)
        px, py = P(hx, hy); s = random.uniform(13, 20)
        d.rectangle([px - s, py - s * .4, px + s, py + s * .8], fill=(196, 150, 105))
        d.polygon([(px - s * 1.15, py - s * .4), (px + s * 1.15, py - s * .4), (px, py - s * 1.25)],
                  fill=(140, 84, 62))
shrine(16, 12, 34)                       # L1 First Sanctuary
shrine(38.15, -6.2, 20)                  # L2 banner road shrine
tower(-30, 8, 30)                        # L2 ruin spire
tower(44, 33, 26)                        # L2 Veywatch tower
tower(13, 52, 34, (205, 200, 190)); tower(19, 52, 42, (225, 220, 205))  # L1 Aldenmere spires (vista)
houses(42, -30, 8, 5, 5); houses(-42, -30, 7, 5, 6); houses(44, 29, 5, 4, 7)
# mill wheel at Millow
px, py = P(-45, -28)
d.ellipse([px - 20, py - 20, px + 20, py + 20], outline=(240, 220, 180), width=6)
d.line([px - 20, py, px + 20, py], fill=(240, 220, 180), width=5)
d.line([px, py - 20, px, py + 20], fill=(240, 220, 180), width=5)
# locked gate hatch at Aldenmere vista
gx, gy = P(16, 49)
for i in range(-3, 4):
    d.line([gx + i * 16 - 22, gy + 26, gx + i * 16 + 22, gy - 26], fill=RED, width=6)


# map labels (chips, placed to avoid routes)
chip(X(-57), Y(58), "CORRUPTION FRONT (NW)", 25, (235, 205, 255), VIOLET)
chip(X(-22), Y(59), "ridge / terrace contours", 24, (245, 230, 195))
chip(X(17), Y(56.5), "ALDENMERE VISTA — locked Ch.2", 25, (255, 205, 205), RED)
chip(X(35), Y(38.5), "VEYWATCH POST", 26)
chip(X(-25), Y(31), "REMNANT CLEARING · boss arena", 25, (255, 215, 215), RED)
chip(X(24), Y(19.5), "FIRST SANCTUARY · Dawnbrand", 25, (255, 240, 200), GOLD)
chip(X(-20), Y(-11), "AWAKENING CRATER", 26)
chip(X(-17), Y(13.5), "causeway · resonance gate", 24)
chip(X(28), Y(-3), "Banner Road Shrine", 24)
chip(X(-44), Y(13), "West Wilds Ruin Spire", 24)
chip(X(35), Y(-18), "BRIARFORD", 27)
chip(X(-57), Y(-20), "MILLOW", 27)
chip(X(-6), Y(-28.5), "BATTLEFIELD GRAVES — secret", 24)
chip(X(44), Y(6), "banner road", 23, MUT)
chip(X(-16), Y(-33.5), "south road", 23, MUT)
# numbered story spine
beats = [(1, 2, -3), (2, 16, 12), (3, 5, 16), (4, 0, 27), (5, 42, -30)]
for n, x, y in beats:
    cx, cy = P(x, y)
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(16, 18, 26), outline=GOLD, width=5)
    text(cx, cy - 2, str(n), 38, (255, 238, 180), True, "mm")
d.rectangle([MX, MY, MX + MS, MY + MS], outline=(232, 222, 192), width=4)

# north arrow + scale bar (inside map, top-right / bottom-right clear areas)
nx, ny = MX + MS - 70, MY + 46
d.polygon([(nx, ny - 34), (nx - 22, ny + 26), (nx + 22, ny + 26)], fill=INK)
text(nx, ny + 34, "N", 34, INK, True, "ma")
sx, sy = X(27), Y(-60)
for i, lab in enumerate(["0", "16u", "32u"]):
    xx = sx + i * (16 / 128 * MS)
    d.line([xx, sy - 12, xx, sy + 12], fill=INK, width=4)
    text(xx, sy + 18, lab, 23, INK, True, "ma")
d.rectangle([sx, sy - 6, sx + 16 / 128 * MS, sy + 6], fill=INK)
d.rectangle([sx + 16 / 128 * MS, sy - 6, sx + 32 / 128 * MS, sy + 6], outline=INK, width=3)

# ---------- right panel ----------
PX = 1780; PW = W - PX - 64
y = 196
def heading(s, yy):
    text(PX, yy, s, 34, INK, True); return yy + 48
def bullet(s, yy, col=(228, 231, 240), sz=26):
    return wrap(PX + 26, yy, "• " + s, 54, sz, col, lh=35)

y = heading("Story spine  1 → 5  (gold dashed)", y)
for s in ["1  Crater wake — teach fight, band 0",
          "2  First Sanctuary — Dawnbrand, band 1 terrace",
          "3  Causeway — resonance gate (only way to boss)",
          "4  Remnant boss — band 2 clearing arena",
          "5  Briarford — first meal, chapter close"]:
    text(PX + 8, y, s, 27, (240, 236, 224)); y += 39
y += 10
y = heading("Optional loops  (teal dashed)", y)
for s in ["Millow loop: crater SW breach → millrace village → south road → graves → Briarford ford (rejoins spine, no dead-end backtrack)",
          "Graves secret off south road; desire line NE to Banner Road Shrine",
          "Veywatch loop: banner road N → post → Aldenmere approach",
          "Aldenmere vista: seen, gated — locked until Ch.2 (post-boss drop is the payoff view, city unreachable in Ch.1)"]:
    y = bullet(s, y) + 4
y += 8
y = heading("Landmark hierarchy", y)
for s in ["L1 (orient anywhere): sanctuary shrine · Aldenmere spires (vista)",
          "L2 (one per sub-area): ruin spire · Veywatch tower · Millow mill wheel · banner-road shrine",
          "L3 (route grain): banner pairs, signposts, ford stones — never compete with L1/L2"]:
    y = bullet(s, y) + 4
y += 8
y = heading("Route hierarchy", y)
for s in ["Regional road (thick): banner road, south road, Millow/north roads — ≥4u corridors, banner pairs",
          "Local road (mid): crater→sanctuary, causeway, Veywatch→approach",
          "Desire line (dotted): graves→shrine, spire→crater — optional shortcut, reward visible at mouth"]:
    y = bullet(s, y) + 4
y += 8
y = heading("Quiet combat ground  (Q rings)", y)
y = bullet("Clear, low-clutter ellipses on approach, banner road, graves, Aldenmere approach, corruption edge — telegraphs and dodge space stay readable; detail lives at edges/landmarks, not under fights.", y) + 12
y = heading("Legend", y)
legend = [("Story spine 1–5", GOLD), ("Optional loop", TEAL), ("Post-boss one-way drop", RED),
          ("Stream / millrace / ford", (120, 195, 240)), ("Corruption front", VIOLET),
          ("Regional road", (230, 212, 168)), ("Settlement / fields", (196, 150, 105)),
          ("Quiet combat ground Q", (255, 255, 255))]
for i, (name, col) in enumerate(legend):
    lx = PX + (i % 2) * 640; ly = y + (i // 2) * 42
    d.rectangle([lx, ly + 4, lx + 44, ly + 30], fill=col)
    text(lx + 60, ly, name, 26, (228, 231, 240))
y += 4 * 42 + 12
y = wrap(PX, y, "Scale / travel: 128×128u · run 5.2u/s · crossing ≈25s · POI pull ≈ every 30s of route travel · 32u seamless cells.", 62, 27, MUT, lh=38)

# ---------- settlement insets (bottom strip) ----------
IY = 1900; IH = 440
text(64, IY - 8, "Settlement district insets — proposed district layout (intent, not built)", 33, INK, True)
insets = [
    ("BRIARFORD  (SE · rest · beat 5)", [
        ("ford + ford stones (S gate)", (120, 195, 240)),
        ("main street N–S: gate → green → ford", (238, 224, 182)),
        ("hearth / meal house on green (Alba)", GOLD),
        ("market stalls + well (node)", (196, 150, 105)),
        ("homes W lane · fields E + S", (168, 156, 84)),
        ("banner gate N to banner road", TEAL)]),
    ("MILLOW  (W/SW · rest · optional)", [
        ("mill + wheel on millrace (W edge)", (120, 195, 240)),
        ("millrace + sluice, bridge E", (170, 225, 250)),
        ("granary + threshing yard by mill", (196, 150, 105)),
        ("well green (node) · Tomas house", GOLD),
        ("field strips N + S, farm loop", (168, 156, 84)),
        ("east gate → Millow / south road", TEAL)]),
    ("VEYWATCH POST  (E/NE · rest · optional)", [
        ("watchtower L2 + palisade ring", (225, 220, 205)),
        ("muster yard (node, kept clear)", (238, 224, 182)),
        ("post hall + chapel (Captain Vey)", GOLD),
        ("barracks row W · stores E", (196, 150, 105)),
        ("south gate → banner road", TEAL),
        ("NW track → Aldenmere approach", (200, 215, 190))]),
]
IW = (W - 128 - 40) // 3
for i, (title, rows) in enumerate(insets):
    ix = 64 + i * (IW + 20)
    d.rounded_rectangle([ix, IY + 44, ix + IW, IY + 44 + IH - 60], 18, fill=PANEL, outline=LINE, width=2)
    text(ix + 26, IY + 64, title, 28, INK, True)
    # mini plan glyphs: street spine + blocks
    gx, gy = ix + 168, IY + 150
    d.line([gx, gy, gx, gy + 210], fill=(238, 224, 182), width=14)
    d.ellipse([gx - 34, gy + 78, gx + 34, gy + 146], outline=GOLD, width=5)
    random.seed(20 + i)
    for _ in range(9):
        bx = gx + random.choice([-1, 1]) * random.randint(52, 102)
        by = gy + random.randint(0, 190)
        d.rectangle([bx - 24, by - 15, bx + 24, by + 15], fill=(150, 118, 88))
        d.polygon([(bx - 28, by - 15), (bx + 28, by - 15), (bx, by - 38)], fill=(120, 76, 58))
    if i == 0:  # ford stream across bottom
        d.line([ix + 30, gy + 232, ix + IW - 30, gy + 232], fill=(120, 195, 240), width=12)
    if i == 1:  # millrace down west side
        d.line([ix + 42, gy - 16, ix + 42, gy + 240], fill=(120, 195, 240), width=12)
        d.ellipse([ix + 22, gy + 86, ix + 62, gy + 126], outline=(240, 220, 180), width=6)
    if i == 2:  # palisade + tower
        d.rounded_rectangle([ix + 30, gy - 22, gx + 118, gy + 238], 26, outline=(190, 170, 140), width=5)
        tower_at = (gx + 82, gy + 30)
        d.rectangle([tower_at[0] - 16, tower_at[1] - 46, tower_at[0] + 16, tower_at[1] + 30], fill=(225, 220, 205))
        d.polygon([(tower_at[0] - 24, tower_at[1] - 46), (tower_at[0] + 24, tower_at[1] - 46),
                   (tower_at[0], tower_at[1] - 76)], fill=(150, 70, 60))
    ry = IY + 126
    for label, col in rows:
        d.rectangle([ix + 300, ry + 5, ix + 332, ry + 29], fill=col)
        ry = wrap(ix + 348, ry, label, 40, 25, (228, 231, 240), lh=32) + 5

img.save(OUT)
print(OUT, img.size)
