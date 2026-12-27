#!/usr/bin/env python3
"""Eclipsia architecture benchmark (MAKER A) - modular, palette-exact, deterministic.

Candidate, not final. Authored programmatically with PIL (no generated plate,
no baked ground). House base + roof share canvas 384x356 and pivot (185,258)
with briarford_house.png so they stack exactly at display scale 1.0.
Geometry: 2:1 dimetric, footprint S(205,338) W(25,248) E(345,268) N(165,178),
wall height 104, door opening 92 tall. Light top-left: SW wall lit, SE shaded.
Richness target: art bible section 2 / Neonyne-liked architecture benchmark
(layered tiled roof, dormer, chimney, deep openings, stone foundation,
timber framing, ivy, warm lit glass) translated into the locked palette;
terracotta roof retained (bible 2.6: reference does not authorise navy roof).
"""
import hashlib
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/world/west/benchmark"
PROOF = Path(__file__).resolve().parent / "arch_benchmark_proof.png"

def C(h):
    return tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) + (255,)

# Locked shared palette + disciplined house-only ramps (<48 colours total).
OUTLINE = C("#241a20")
TIMBER = [C(h) for h in ("#4a2f22", "#65402a", "#7d5433", "#96683d")]
FOLIAGE = [C(h) for h in ("#2e4a26", "#3f6130", "#557a38", "#739647", "#93b356", "#c2c46a")]
STONE = [C(h) for h in ("#6b6259", "#8a7f70", "#a89a85", "#c9bba3")]
WARM = [C("#e8b45a"), C("#f6d98a")]
PLASTER = [C(h) for h in ("#b39268", "#c8ab7d", "#d9c39a", "#e8d5ae")]  # dark->light
ROOF = [C(h) for h in ("#5e2d24", "#7a3b2c", "#96482f", "#b25a36", "#c97444")]
DARK_IN = C("#3a2530")          # deep opening interior
PLASTER_SH = C("#8a6f4d")       # shaded plaster weathering
NAVY = [C(h) for h in ("#22304d", "#2e3a5c", "#3d4e73")]
RED = [C(h) for h in ("#7e2a26", "#a8342c", "#c24a3a")]
AMBER = [C("#8a5426"), C("#c47f35")]  # glass deep / mid (warm[] = lit highlights)
IRON = [C("#3a3f4a"), C("#6b7280")]

W, H = 384, 356
PIVOT = (185, 258)
# Footprint / wall geometry (matches BRIARFORD_HOUSE_TREE_SPEC.md)
FW, FS, FE = (25, 248), (205, 338), (345, 268)   # bottom corners W S E
WALL_H = 104
DOOR_BL, DOOR_BR = (242, 320), (272, 305)        # 92px tall opening, SE wall
WIN_SW = [(50, 178), (130, 218)]                 # SW window opening top-lefts
WIN_SE_TL = (292, 204)                           # SE shuttered window top-left

def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

def add(p, q):
    return (p[0] + q[0], p[1] + q[1])

def poly(d, pts, fill, outline=None, width=1):
    d.polygon([(round(x), round(y)) for x, y in pts], fill=fill)
    if outline:
        d.line([(round(x), round(y)) for x, y in pts] + [(round(pts[0][0]), round(pts[0][1]))],
               fill=outline, width=width, joint="curve")

def line(d, pts, fill, width=1):
    d.line([(round(x), round(y)) for x, y in pts], fill=fill, width=width, joint="curve")

def beam(d, a, b, w, fill, hi=None):
    """Thick beam as polygon with a 2px highlight along its upper-left edge."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    px, py = -dy / n * w / 2, dx / n * w / 2
    pts = [(a[0] + px, a[1] + py), (b[0] + px, b[1] + py),
           (b[0] - px, b[1] - py), (a[0] - px, a[1] - py)]
    poly(d, pts, fill)
    if hi:
        # highlight on the side facing top-left light
        s = 1 if (px + py) < 0 else -1
        line(d, [(a[0] + s * px * 0.72, a[1] + s * py * 0.72),
                 (b[0] + s * px * 0.72, b[1] + s * py * 0.72)], hi, 2)
    return pts

def face_pt(face, u, v):
    """Wall-face coords: u along bottom axis 0..1, v px up from ground line."""
    a, b = (FW, FS) if face == "SW" else (FS, FE)
    p = lerp(a, b, u)
    return (p[0], p[1] - v)

def leaf_pad(d, cx, cy, rx, ry, seed, flowers=False):
    """Grouped leaf shelf cluster: dark underside, lit top-left crown."""
    r = random.Random(seed)
    for i in range(7):
        ox, oy = r.uniform(-rx, rx) * 0.72, r.uniform(-ry, ry) * 0.72
        rr = r.uniform(0.42, 0.66)
        col = FOLIAGE[0] if oy > ry * 0.25 else FOLIAGE[1] if oy > -ry * 0.2 else FOLIAGE[2]
        d.ellipse([cx + ox - rx * rr, cy + oy - ry * rr, cx + ox + rx * rr, cy + oy + ry * rr], fill=col)
    for i in range(3):  # lit crown clusters, top-left
        ox, oy = r.uniform(-rx, rx * 0.25), r.uniform(-ry, -ry * 0.25)
        rr = r.uniform(0.20, 0.32)
        col = FOLIAGE[2] if i else FOLIAGE[3] if r.random()<0.4 else FOLIAGE[2]
        d.ellipse([cx + ox - rx * rr, cy + oy - ry * rr, cx + ox + rx * rr, cy + oy + ry * rr], fill=col)
    for i in range(2):  # sparse sun flecks, deliberate clusters not speckle
        x, y = cx + r.uniform(-rx * 0.8, 0), cy + r.uniform(-ry, -ry * 0.4)
        d.rectangle([x, y, x + 3, y + 2], fill=FOLIAGE[4])
    if flowers:
        for i in range(6):
            x, y = cx + r.uniform(-rx, rx), cy + r.uniform(-ry * 0.5, ry * 0.6)
            col = RED[2] if i % 2 else PLASTER[3]
            d.rectangle([x, y, x + 3, y + 3], fill=col)
            d.point((x + 1, y + 1), fill=WARM[1])

def stone_band(d, face, v0, v1, seed, lit=True):
    """Coursed rubble-stone band on a wall face between heights v0..v1."""
    r = random.Random(seed)
    base = [face_pt(face, 0, v0), face_pt(face, 1, v0), face_pt(face, 1, v1), face_pt(face, 0, v1)]
    poly(d, base, STONE[0])  # mortar
    rows = 3
    for row in range(rows):
        va = v0 + (v1 - v0) * row / rows
        vb = v0 + (v1 - v0) * (row + 1) / rows
        u = -0.02 + (0.06 if row % 2 else 0.0)
        while u < 1.0:
            wdt = r.uniform(0.085, 0.15)
            u2 = min(u + wdt, 1.02)
            pts = [face_pt(face, u, va + 1.5), face_pt(face, u2, va + 1.5),
                   face_pt(face, u2, vb - 1.5), face_pt(face, u, vb - 1.5)]
            # inset horizontally a touch for mortar joints
            cx = sum(p[0] for p in pts) / 4
            pts = [(p[0] + (2 if p[0] < cx else -2), p[1]) for p in pts]
            tone = r.choice([1, 1, 2, 2, 3] if lit else [0, 1, 1, 2])
            if row == 0 and r.random() < 0.4:
                tone = max(0, tone - 1)  # damp ground course
            poly(d, pts, STONE[tone])
            line(d, [pts[3], pts[2]], STONE[min(3, tone + 1)], 2)   # top bevel light
            line(d, [pts[0], pts[1]], STONE[max(0, tone - 1)], 2)   # bottom shade
            u = u2 + 0.008
    line(d, [face_pt(face, 0, v1), face_pt(face, 1, v1)], STONE[3] if lit else STONE[2], 3)
    line(d, [face_pt(face, 0, v0 + 1), face_pt(face, 1, v0 + 1)], OUTLINE, 2)

def timber_frame(d, face, lit):
    main = TIMBER[1] if lit else TIMBER[0]
    hi = TIMBER[2] if lit else TIMBER[1]
    # rails: top plate, mid (storey) rail, sill rail above foundation
    for v, wdt in ((WALL_H - 4, 9), (58, 7), (34, 7)):
        beam(d, face_pt(face, 0.005, v), face_pt(face, 0.995, v), wdt, main, hi)
    posts = [0.02, 0.30, 0.56, 0.82, 0.985] if face == "SW" else [0.02, 0.30, 0.60, 0.985]
    for u in posts:
        a, b = face_pt(face, u, 30), face_pt(face, u, WALL_H)
        beam(d, a, b, 9, main, hi)
        # corbel under top plate
        c = face_pt(face, u, WALL_H - 12)
        poly(d, [(c[0] - 6, c[1]), (c[0] + 6, c[1]), (c[0] + 3, c[1] + 9), (c[0] - 3, c[1] + 9)], TIMBER[0])
    # diagonal braces in alternating bays (load-bearing read)
    bays = [(0.05, 0.27, True), (0.33, 0.53, False), (0.59, 0.79, True)] if face == "SW" \
        else [(0.64, 0.96, True)]
    for u0, u1, up in bays:
        a = face_pt(face, u0, 62 if up else 96)
        b = face_pt(face, u1, 96 if up else 62)
        beam(d, a, b, 7, main, hi)
        a = face_pt(face, u0, 38 if up else 54)
        b = face_pt(face, u1, 54 if up else 38)
        beam(d, a, b, 6, main, hi)

def plaster_wall(d, face, lit, seed):
    r = random.Random(seed)
    pts = [face_pt(face, 0, 0), face_pt(face, 1, 0), face_pt(face, 1, WALL_H), face_pt(face, 0, WALL_H)]
    poly(d, pts, PLASTER[2] if lit else PLASTER[1])
    # large deliberate tonal patches (weathering), never speckle
    for i in range(9):
        u, v = r.uniform(0.03, 0.9), r.uniform(38, 96)
        wdt, hgt = r.uniform(0.08, 0.2), r.uniform(9, 20)
        patch = [face_pt(face, u, v), face_pt(face, u + wdt, v + r.uniform(-3, 3)),
                 face_pt(face, u + wdt * 0.9, v + hgt), face_pt(face, u + 0.02, v + hgt * 0.9)]
        col = (PLASTER[3] if i % 3 == 0 else PLASTER[1]) if lit else \
              (PLASTER[2] if i % 3 == 0 else PLASTER[0])
        poly(d, patch, col)
    # damp strip above foundation + hairline cracks
    poly(d, [face_pt(face, 0, 30), face_pt(face, 1, 30), face_pt(face, 1, 40), face_pt(face, 0, 40)],
         PLASTER_SH if not lit else PLASTER[0])
    for i in range(4):
        u, v = r.uniform(0.1, 0.9), r.uniform(70, 100)
        p = face_pt(face, u, v)
        pts2 = [p]
        for k in range(4):
            p = (p[0] + r.uniform(-3, 3), p[1] + r.uniform(4, 8))
            pts2.append(p)
        line(d, pts2, PLASTER_SH, 1)

def opening(d, tl, slope, wdt=32, hgt=48, shuttered=False):
    """Deep-set window opening on a wall plane. slope=+0.5 SW, -0.5 SE."""
    tr = (tl[0] + wdt, tl[1] + slope * wdt)
    br, bl = (tr[0], tr[1] + hgt), (tl[0], tl[1] + hgt)
    # stone/timber surround, proud of wall
    o = 6
    outer = [(tl[0] - o, tl[1] - o + slope * -o * 0), (tr[0] + o, tr[1] - o),
             (br[0] + o, br[1] + 4), (bl[0] - o, bl[1] + 4)]
    poly(d, outer, TIMBER[0], OUTLINE, 2)
    line(d, [outer[0], outer[1]], TIMBER[2], 3)          # lintel light
    # recess: dark interior with lit left jamb (depth)
    poly(d, [tl, tr, br, bl], DARK_IN)
    poly(d, [tl, (tl[0] + 5, tl[1] + slope * 5), (bl[0] + 5, bl[1] + slope * 5), bl], PLASTER_SH)
    poly(d, [tl, tr, (tr[0], tr[1] + 5), (tl[0], tl[1] + 5)], TIMBER[0])  # head shadow
    if shuttered:
        for i in range(4):  # closed plank shutters, SE window
            x0 = tl[0] + 3 + i * (wdt - 6) / 4
            top = (x0, tl[1] + slope * (x0 - tl[0]) + 3)
            bot = (x0, bl[1] + slope * (x0 - tl[0]) - 3)
            line(d, [top, bot], TIMBER[1] if i % 2 else TIMBER[2], 6)
        beam(d, (tl[0] + 2, tl[1] + 16), (tr[0] - 2, tr[1] + 16), 5, IRON[0])
        beam(d, (tl[0] + 2, bl[1] - 14), (tr[0] - 2, br[1] - 14), 5, IRON[0])
    # stone sill with bevel + drip shadow
    sill = [(bl[0] - 8, bl[1] + 3), (br[0] + 8, br[1] + 3), (br[0] + 5, br[1] + 10), (bl[0] - 5, bl[1] + 10)]
    poly(d, sill, STONE[2], OUTLINE, 1)
    line(d, [sill[0], sill[1]], STONE[3], 3)
    return tl, tr, br, bl

def lantern(d, x, y):
    beam(d, (x - 4, y - 16), (x + 10, y - 20), 4, IRON[0])       # bracket
    line(d, [(x + 8, y - 19), (x + 8, y - 12)], IRON[0], 2)
    poly(d, [(x + 1, y - 12), (x + 15, y - 12), (x + 12, y - 18), (x + 4, y - 18)], IRON[0])  # cap
    poly(d, [(x + 2, y - 12), (x + 14, y - 12), (x + 13, y + 4), (x + 3, y + 4)], WARM[0], OUTLINE, 1)
    poly(d, [(x + 5, y - 9), (x + 11, y - 9), (x + 10, y + 1), (x + 6, y + 1)], WARM[1])
    line(d, [(x + 8, y - 12), (x + 8, y + 4)], IRON[0], 2)
    poly(d, [(x + 3, y + 4), (x + 13, y + 4), (x + 10, y + 8), (x + 6, y + 8)], IRON[0])

# ---------------------------------------------------------------- base
def make_base():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # SE gable triangle (plaster + timber) under roof overlay
    peak, sl, el = (275, 116), (205, 234), (345, 164)
    poly(d, [sl, el, peak], PLASTER[1], OUTLINE, 2)
    for i, (u, v) in enumerate([(0.25, 0.3), (0.6, 0.55), (0.45, 0.15)]):
        p = lerp(lerp(sl, el, u), peak, v)
        poly(d, [p, (p[0] + 26, p[1] - 8), (p[0] + 20, p[1] + 12), (p[0] - 4, p[1] + 10)],
             PLASTER[2] if i % 2 else PLASTER[0])
    beam(d, (275, 122), (275, 200), 9, TIMBER[0], TIMBER[1])                    # king post
    beam(d, (222, 226), (268, 152), 7, TIMBER[0], TIMBER[1])                    # struts
    beam(d, (328, 172), (282, 152), 7, TIMBER[0], TIMBER[1])
    beam(d, (238, 182), (312, 146), 7, TIMBER[0], TIMBER[1])                    # collar
    # attic vent: louvred, warm slit
    poly(d, [(264, 134), (286, 134), (286, 156), (264, 156)], DARK_IN, TIMBER[0], 3)
    for i in range(4):
        line(d, [(266, 138 + i * 5), (284, 138 + i * 5)], TIMBER[2], 3)
    line(d, [(266, 153), (284, 153)], WARM[0], 2)

    plaster_wall(d, "SW", True, 11)
    plaster_wall(d, "SE", False, 23)
    stone_band(d, "SW", 0, 30, 31, lit=True)
    stone_band(d, "SE", 0, 30, 47, lit=False)
    timber_frame(d, "SW", True)
    timber_frame(d, "SE", False)

    # corner post (south arris) proud, with quoin stones at base
    beam(d, (205, 234), (205, 338), 13, TIMBER[1], TIMBER[3])
    for i in range(3):
        y = 306 + i * 11
        poly(d, [(193, y), (217, y - 4), (217, y + 6), (193, y + 10)], STONE[2 if i % 2 else 3], OUTLINE, 1)

    # window openings (lit module fits the two SW openings exactly)
    for tl in WIN_SW:
        opening(d, tl, +0.5)
    opening(d, WIN_SE_TL, -0.5, shuttered=True)

    # door opening: stone arch surround + deep recess (door module fills it)
    tl = (DOOR_BL[0], DOOR_BL[1] - 92)
    tr = (DOOR_BR[0], DOOR_BR[1] - 92)
    outer = [(232, 326), (282, 301), (282, 208), (268, 196), (246, 206), (232, 220)]
    poly(d, outer, STONE[1], OUTLINE, 2)
    # arch voussoirs
    for i in range(7):
        t = i / 6
        p = lerp((234, 222), (280, 203), t)
        q = lerp((242, 230), (272, 213), t)
        line(d, [p, q], STONE[3] if i % 2 else STONE[2], 7)
        line(d, [p, q], OUTLINE, 1)
    for i in range(5):  # jamb stones
        y = 240 + i * 17
        poly(d, [(232, y), (242, y - 3), (242, y + 12), (232, y + 15)], STONE[2 if i % 2 else 1], OUTLINE, 1)
        poly(d, [(272, y - 18), (282, y - 21), (282, y - 6), (272, y - 3)], STONE[1 if i % 2 else 2], OUTLINE, 1)
    poly(d, [DOOR_BL, DOOR_BR, tr, tl], DARK_IN)                                # recess
    poly(d, [tl, (tl[0] + 5, tl[1] - 2), (DOOR_BL[0] + 5, DOOR_BL[1] - 2), DOOR_BL], PLASTER_SH)
    # threshold step, worn stone, proud of foundation
    poly(d, [(236, 330), (280, 308), (290, 318), (246, 342)], STONE[2], OUTLINE, 2)
    poly(d, [(246, 342), (290, 318), (290, 326), (246, 350)], STONE[0], OUTLINE, 1)
    line(d, [(238, 329), (279, 308)], STONE[3], 3)

    lantern(d, 216, 252)
    # banner bracket on SE wall (banner module hangs here / past corner)
    beam(d, (330, 176), (356, 162), 5, TIMBER[0], TIMBER[1])
    d.ellipse([352, 157, 360, 165], fill=WARM[0], outline=OUTLINE)

    # ivy: corner vine ground->eave, W corner, SE window shoulder
    r = random.Random(7)
    pts = [(196 + r.uniform(-4, 4), 336 - i * 13) for i in range(8)]
    line(d, pts, TIMBER[0], 3)
    for i, (x, y) in enumerate(pts):
        leaf_pad(d, x - 8, y - 4, 17, 11, 100 + i, flowers=(i in (1, 4)))
        if i % 2 == 0:
            leaf_pad(d, x + 13, y - 9, 13, 9, 200 + i)
    leaf_pad(d, 40, 250, 14, 20, 301)
    leaf_pad(d, 38, 214, 12, 15, 302)
    leaf_pad(d, 336, 262, 15, 12, 303, flowers=True)
    leaf_pad(d, 122, 294, 18, 8, 304)          # foundation planting clump
    leaf_pad(d, 318, 280, 15, 8, 305)
    # moss / grass contact tufts at foundation foot (no baked ground)
    for i, x in enumerate(range(40, 200, 26)):
        y = 248 + (x - 25) * 0.5
        for k in range(3):
            line(d, [(x + k * 4, y + 2), (x + k * 4 - 2 + k * 2, y - 7)], FOLIAGE[2 + (k % 3)], 2)
    # silhouette outline
    line(d, [FW, FS, FE], OUTLINE, 2)
    line(d, [(25, 144), (205, 234), (345, 164)], OUTLINE, 2)
    return img

# ---------------------------------------------------------------- roof
def quad_pt(q, u, v):
    """Bilinear point in quad (tl,tr,br,bl); v=0 top edge, 1 bottom edge."""
    return lerp(lerp(q[0], q[1], u), lerp(q[3], q[2], u), v)

def tiled_plane(d, q, rows, cols, seed, shade=0, moss=0.028):
    r = random.Random(seed)
    poly(d, list(q), ROOF[0])
    for row in range(rows):
        v0, v1 = row / rows, (row + 1) / rows
        off = 0.5 / cols if row % 2 else 0.0
        for col in range(-1, cols + 1):
            u0, u1 = col / cols + off, (col + 1) / cols + off
            if u1 < 0 or u0 > 1:
                continue
            u0c, u1c = max(u0, 0), min(u1, 1)
            pts = [quad_pt(q, u0c, v0), quad_pt(q, u1c, v0),
                   quad_pt(q, u1c, v1), quad_pt(q, u0c, v1)]
            cx = sum(p[0] for p in pts) / 4
            cy = sum(p[1] for p in pts) / 4
            pts = [(cx + (p[0] - cx) * 0.90, cy + (p[1] - cy) * 0.86) for p in pts]
            # light top-left + row shading + deterministic variation
            base = 3 - shade - (1 if v0 > 0.66 else 0) + (1 if (u0 < 0.3 and v0 < 0.35) else 0)
            tone = max(0, min(4, base + r.choice([-1, -1, 0, 0, 0, 1])))
            poly(d, pts, ROOF[tone])
            line(d, [pts[0], pts[1]], ROOF[min(4, tone + 1)], 2)
            line(d, [pts[3], pts[2]], ROOF[0], 3)  # tile lip shadow
            if r.random() < moss:  # moss pad seated on tile, not a green tile
                d.ellipse([cx - 5, cy - 2, cx + 5, cy + 3], fill=FOLIAGE[0])
                d.ellipse([cx - 4, cy - 3, cx + 2, cy + 1], fill=FOLIAGE[1])

def make_roof():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    R1, R2 = (122, 34), (282, 114)          # ridge, slope +0.5
    E1, E2 = (8, 142), (206, 240)           # SW eave
    main_q = (R1, R2, E2, E1)
    tiled_plane(d, main_q, rows=9, cols=12, seed=41, shade=0, moss=0.05)
    # dormer cast shadow on tiles
    poly(d, [(196, 178), (228, 192), (234, 182), (204, 164)], ROOF[0])  # dormer shadow, SE side

    # gable bargeboards (front edge of main slope + SE gable edge)
    beam(d, R2, E2, 10, TIMBER[0], TIMBER[2])
    beam(d, (282, 114), (356, 154), 9, TIMBER[0], TIMBER[1])
    for t in (0.25, 0.5, 0.75):             # barge pegs / finial drops
        p = lerp(R2, E2, t)
        d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=WARM[0], outline=OUTLINE)
    d.ellipse([276, 106, 288, 118], fill=WARM[0], outline=OUTLINE)   # gable finial
    # SE eave return (thin shaded plane under barge to wall top)
    poly(d, [(282, 122), (356, 162), (348, 168), (276, 132)], ROOF[0], OUTLINE, 1)

    # eave fascia, gutter, rafter tails
    beam(d, E1, E2, 9, TIMBER[0], TIMBER[2])
    line(d, [add(E1, (0, 7)), add(E2, (0, 7))], IRON[0], 4)
    line(d, [add(E1, (0, 5)), add(E2, (0, 5))], IRON[1], 1)
    for i in range(8):
        p = lerp(E1, E2, i / 7)
        poly(d, [(p[0] - 4, p[1] + 6), (p[0] + 5, p[1] + 10), (p[0] + 3, p[1] + 19), (p[0] - 5, p[1] + 15)],
             TIMBER[1], OUTLINE, 1)
    # downpipe at south corner
    line(d, [(198, 248), (198, 320)], IRON[0], 5)
    line(d, [(196, 248), (196, 320)], IRON[1], 1)
    poly(d, [(193, 318), (203, 318), (208, 330), (196, 332)], IRON[0])

    # lean-to awning roof over door (SE face), layered tiles + brackets
    awn = ((232, 204), (290, 176), (306, 206), (248, 234))
    tiled_plane(d, awn, rows=3, cols=6, seed=53, shade=1, moss=0.03)
    beam(d, awn[3], awn[2], 8, TIMBER[0], TIMBER[1])                    # fascia
    beam(d, awn[0], awn[1], 6, IRON[0])                                 # flashing
    for p in [(244, 228), (296, 202)]:
        beam(d, (p[0], p[1] + 20), p, 6, TIMBER[0], TIMBER[1])          # brackets

    # dormer: cheeks, front face, lit window, own tiled gable roof
    poly(d, [(196, 135), (224, 124), (224, 166), (196, 178)], PLASTER[0], OUTLINE, 2)  # SE cheek
    beam(d, (210, 130), (210, 172), 6, TIMBER[0])
    poly(d, [(158, 116), (196, 135), (196, 178), (158, 159)], PLASTER[2], OUTLINE, 2)  # front
    poly(d, [(158, 116), (196, 135), (177, 94)], PLASTER[3], OUTLINE, 2)              # gablet
    beam(d, (158, 116), (196, 135), 6, TIMBER[1], TIMBER[2])
    beam(d, (162, 120), (162, 156), 6, TIMBER[1], TIMBER[2])
    beam(d, (192, 134), (192, 174), 6, TIMBER[1], TIMBER[2])
    # dormer window, deep + warm
    poly(d, [(168, 126), (188, 136), (188, 166), (168, 156)], TIMBER[0], OUTLINE, 2)
    poly(d, [(171, 130), (185, 137), (185, 162), (171, 155)], WARM[0])
    poly(d, [(173, 133), (180, 136), (180, 149), (173, 146)], WARM[1])
    line(d, [(178, 133), (178, 159)], TIMBER[0], 3)
    line(d, [(171, 143), (185, 150)], TIMBER[0], 3)
    leaf_pad(d, 178, 172, 16, 7, 401, flowers=True)                     # flower box
    poly(d, [(156, 168), (198, 188), (198, 194), (156, 174)], TIMBER[0])  # box / flashing
    # dormer roof planes
    tiled_plane(d, ((177, 94), (208, 78), (186, 110), (150, 122)), 3, 4, seed=61, shade=1, moss=0.02)
    tiled_plane(d, ((177, 94), (208, 78), (228, 124), (204, 146)), 3, 4, seed=67, shade=1, moss=0.02)
    beam(d, (150, 122), (177, 94), 8, TIMBER[0], TIMBER[2])
    beam(d, (204, 146), (177, 94), 8, TIMBER[0], TIMBER[1])
    beam(d, (177, 94), (208, 78), 8, ROOF[3], ROOF[4])                 # dormer ridge

    # chimney: coursed stone stack astride ridge, cap, twin pots
    poly(d, [(138, 44), (162, 56), (162, 104), (138, 92)], STONE[2], OUTLINE, 2)   # SW face
    poly(d, [(162, 56), (184, 45), (184, 93), (162, 104)], STONE[1], OUTLINE, 2)   # SE face
    r = random.Random(71)
    for row in range(5):
        y = 54 + row * 11
        line(d, [(139, y), (161, y + 11)], STONE[0], 2)
        line(d, [(163, y + 11), (183, y)], STONE[0], 2)
        for k in range(2):
            x = 144 + k * 10 + (5 if row % 2 else 0)
            line(d, [(x, y + (x - 138) * 0.5), (x, y + (x - 138) * 0.5 + 10)], STONE[0], 2)
            x2 = 168 + k * 9 + (4 if row % 2 else 0)
            line(d, [(x2, y + 11 - (x2 - 162) * 0.5), (x2, y + 21 - (x2 - 162) * 0.5)], STONE[0], 2)
    poly(d, [(135, 42), (162, 55), (187, 42), (162, 31)], STONE[2], OUTLINE, 2)    # cap slab
    poly(d, [(135, 42), (162, 55), (162, 61), (135, 48)], STONE[1])
    poly(d, [(162, 55), (187, 42), (187, 48), (162, 61)], STONE[0])
    for cx, cy in ((150, 41), (171, 39)):                                          # pots
        poly(d, [(cx - 8, cy), (cx + 8, cy), (cx + 6, cy - 18), (cx - 6, cy - 18)], ROOF[2], OUTLINE, 1)
        d.ellipse([cx - 7, cy - 22, cx + 7, cy - 14], fill=ROOF[3], outline=OUTLINE)
        d.ellipse([cx - 4, cy - 20, cx + 4, cy - 16], fill=DARK_IN)
        line(d, [(cx - 5, cy - 4), (cx + 5, cy - 4)], ROOF[0], 2)
    beam(d, (136, 92), (162, 104), 5, IRON[0])  # flashing strips
    beam(d, (162, 104), (186, 93), 5, IRON[0])
    leaf_pad(d, 146, 88, 11, 6, 402)                                               # moss at stack

    # ridge caps: stepped half-round segments, lit top
    for i in range(13):
        a, b = lerp(R1, R2, i / 13), lerp(R1, R2, (i + 1) / 13)
        beam(d, (a[0], a[1] - 3), (b[0], b[1] - 3), 11, ROOF[3] if i % 2 else ROOF[2], ROOF[4])
        line(d, [(b[0], b[1] - 8), (b[0], b[1] + 2)], ROOF[0], 2)
    leaf_pad(d, 242, 102, 12, 6, 404)
    leaf_pad(d, 36, 140, 12, 7, 405)            # eave ivy spill
    line(d, [R1, R2], OUTLINE, 1)
    return img

# ---------------------------------------------------------------- modules
def make_door():
    """72x124, pivot (29,110) = bottom-edge midpoint; fits base opening exactly."""
    img = Image.new("RGBA", (72, 124), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    bl, br = (14, 118), (44, 103)
    tl, tr = (14, 30), (44, 15)
    # frame
    poly(d, [(8, 122), (50, 101), (50, 9), (8, 30)], TIMBER[0], OUTLINE, 2)
    line(d, [(8, 30), (50, 9)], TIMBER[2], 4)
    # arched plank door (arch springs inside frame head)
    arch = [bl, br, (44, 34), (40, 20), (30, 16), (19, 22), (14, 36)]
    poly(d, arch, TIMBER[1], OUTLINE, 2)
    r = random.Random(83)
    for i in range(4):  # planks + grain
        x = 15 + i * 7.5
        top_y = 20 + abs(i - 1.5) * 5 - (x - 14) * 0.5
        bot_y = 118 - (x - 14) * 0.5
        line(d, [(x + 7, top_y - 3), (x + 7, bot_y - 3)], TIMBER[0], 2)
        for k in range(3):
            gx = x + r.uniform(2, 5)
            gy = r.uniform(top_y + 14, bot_y - 26)
            line(d, [(gx, gy), (gx, gy + r.uniform(9, 18))], TIMBER[2] if k else TIMBER[0], 1)
    poly(d, [(14, 36), (20, 24), (20, 115), (14, 118)], TIMBER[2])      # lit edge plank
    # iron strap hinges + bands following SE slope
    for v in (26, 58, 88):
        a = (14, 118 - v)
        b = (44, 103 - v)
        beam(d, a, b, 6, IRON[0], IRON[1])
        for t in (0.12, 0.38, 0.64, 0.9):
            p = lerp(a, b, t)
            d.ellipse([p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2], fill=IRON[1], outline=OUTLINE)
    # ring handle + escutcheon
    d.ellipse([33, 56, 43, 66], outline=WARM[0], width=3)
    d.ellipse([36, 52, 41, 57], fill=WARM[0], outline=OUTLINE)
    d.rectangle([36, 68, 40, 76], fill=IRON[0], outline=OUTLINE)
    d.point((38, 71), fill=WARM[1])
    # warm light slit at threshold + kick wear
    line(d, [(15, 117), (43, 102)], WARM[0], 2)
    line(d, [(16, 112), (42, 98)], TIMBER[3], 2)
    return img

def make_window():
    """84x96, pivot (42,68) = frame bottom-edge midpoint; SW plane, fits base openings."""
    img = Image.new("RGBA", (84, 96), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    tl, tr, br, bl = (26, 12), (58, 28), (58, 76), (26, 60)
    # shutters (angled, planked, iron hinges)
    for pts, lit in ([(8, 26), (26, 16), (26, 64), (8, 74)], True), \
                    ([(58, 28), (76, 38), (76, 86), (58, 76)], False):
        poly(d, pts, TIMBER[1] if lit else TIMBER[0], OUTLINE, 2)
        for i in range(1, 3):
            a = lerp(pts[0], pts[1], i / 3)
            b = lerp(pts[3], pts[2], i / 3)
            line(d, [a, b], TIMBER[0], 2)
        for t in (0.25, 0.7):
            a = lerp(pts[0], pts[3], t)
            b = lerp(pts[1], pts[2], t)
            beam(d, a, b, 4, IRON[0])
        leaf_pad(d, (pts[0][0] + pts[2][0]) / 2, pts[3][1] - 4, 9, 6, 500 + int(lit))
    # deep frame
    poly(d, [(21, 9), (63, 25), (63, 80), (21, 64)], TIMBER[0], OUTLINE, 2)
    line(d, [(21, 9), (63, 25)], TIMBER[3], 4)                          # lintel light
    poly(d, [tl, tr, br, bl], AMBER[0])
    # warm glass panes, varied value, curtain silhouette top-right
    panes = [(0, 0, WARM[0]), (1, 0, AMBER[1]), (0, 1, AMBER[1]), (1, 1, WARM[0]),
             (0, 2, AMBER[1]), (1, 2, WARM[0])]
    for cx, cy, col in panes:
        x0 = 29 + cx * 14
        y0 = 17 + cx * 7 + cy * 16
        poly(d, [(x0, y0), (x0 + 11, y0 + 5.5), (x0 + 11, y0 + 19), (x0, y0 + 13.5)], col)
    poly(d, [(45, 23), (56, 28), (56, 43), (49, 36), (45, 41)], RED[0])  # curtain
    poly(d, [(30, 19), (39, 23), (32, 39), (29, 34)], WARM[1])          # glass glint
    # mullions
    beam(d, (42, 20), (42, 68), 5, TIMBER[0], TIMBER[1])
    for v in (16, 32):
        beam(d, (26, 12 + v), (58, 28 + v), 5, TIMBER[0], TIMBER[1])
    # sill + flower box
    poly(d, [(18, 64), (66, 80), (63, 87), (21, 71)], STONE[2], OUTLINE, 1)
    line(d, [(18, 64), (66, 80)], STONE[3], 3)
    poly(d, [(24, 70), (60, 84), (58, 91), (26, 78)], TIMBER[0])
    leaf_pad(d, 35, 72, 14, 7, 601, flowers=True)
    leaf_pad(d, 53, 79, 13, 7, 602, flowers=True)
    return img

def make_banner():
    """76x112, pivot (38,12) = pole centre / hang point. Navy, red cross, gold fringe."""
    img = Image.new("RGBA", (76, 112), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # cloth: top edge follows SE axis slope, swallowtail hem, fold shading
    tl, tr = (14, 24), (62, 12)
    bl, br = (14, 96), (62, 84)
    poly(d, [tl, tr, br, (38, 76), bl], NAVY[1], OUTLINE, 2)
    for i, (x0, col) in enumerate([(14, NAVY[2]), (26, NAVY[1]), (38, NAVY[0]), (50, NAVY[1])]):
        top = (x0, 24 - (x0 - 14) * 0.25)
        bot_y = 96 - (x0 - 14) * 0.25 - (14 if x0 == 38 else 0)
        poly(d, [top, (x0 + 12, top[1] - 3), (x0 + 12, bot_y - 3), (x0, bot_y)], col)
    # gold border + red cross (church banner language, canon reference)
    line(d, [(18, 27), (58, 17)], WARM[0], 3)
    line(d, [(18, 27), (18, 92)], WARM[0], 3)
    line(d, [(58, 17), (58, 80)], WARM[0], 3)
    poly(d, [(34, 30), (42, 28), (42, 66), (34, 68)], RED[1], OUTLINE, 1)
    poly(d, [(24, 42), (52, 36), (52, 44), (24, 50)], RED[1], OUTLINE, 1)
    line(d, [(36, 31), (36, 66)], RED[2], 2)
    d.ellipse([35, 43, 41, 49], fill=WARM[0], outline=OUTLINE)
    # fringe
    for x in range(16, 62, 6):
        y = 95 - (x - 14) * 0.25 - (16 if 32 < x < 44 else 0)
        line(d, [(x, y), (x, y + 7)], WARM[0], 3)
    # pole along SE axis + finials + rings
    beam(d, (4, 26), (72, 9), 6, TIMBER[0], TIMBER[2])
    for p in [(4, 26), (72, 9)]:
        d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=WARM[0], outline=OUTLINE)
        d.point((p[0] - 2, p[1] - 2), fill=WARM[1])
    for x in (18, 38, 58):
        y = 24 - (x - 14) * 0.25
        d.ellipse([x - 3, y - 7, x + 3, y - 1], outline=IRON[1], width=2)
    return img

def barrel(d, cx, base_y, wdt, hgt, seed, planted=False):
    r = random.Random(seed)
    rx, ry = wdt / 2, wdt / 4
    top_y = base_y - hgt
    # body with bulge
    pts = []
    for i in range(9):
        t = i / 8
        bulge = 1 + 0.10 * math.sin(math.pi * t)
        pts.append((cx - rx * bulge, top_y + hgt * t))
    for i in range(8, -1, -1):
        t = i / 8
        bulge = 1 + 0.10 * math.sin(math.pi * t)
        pts.append((cx + rx * bulge, top_y + hgt * t))
    poly(d, pts, TIMBER[1], OUTLINE, 2)
    poly(d, [(cx - rx * 0.55, top_y + 4), (cx - rx * 0.1, top_y + 2),
             (cx - rx * 0.15, base_y - 4), (cx - rx * 0.6, base_y - 6)], TIMBER[2])  # lit staves
    poly(d, [(cx + rx * 0.45, top_y + 3), (cx + rx * 0.95, top_y + 6),
             (cx + rx * 0.9, base_y - 5), (cx + rx * 0.4, base_y - 3)], TIMBER[0])   # shaded side
    for i in range(-2, 3):  # stave seams + grain
        x = cx + i * rx * 0.38
        line(d, [(x, top_y + ry * 0.6), (x + i * 1.5, base_y - 3)], TIMBER[0], 2)
        gy = r.uniform(top_y + 12, base_y - 22)
        line(d, [(x + 3, gy), (x + 3, gy + 10)], TIMBER[3], 1)
    for t in (0.16, 0.5, 0.84):  # iron hoops following bulge
        y = top_y + hgt * t
        bulge = 1 + 0.10 * math.sin(math.pi * t)
        d.arc([cx - rx * bulge, y - ry * 0.55, cx + rx * bulge, y + ry * 0.55],
              15, 165, fill=IRON[0], width=5)
        d.arc([cx - rx * bulge, y - ry * 0.55 - 2, cx + rx * bulge, y + ry * 0.55 - 2],
              30, 110, fill=IRON[1], width=1)
    # iso top: rim + planks
    d.ellipse([cx - rx, top_y - ry, cx + rx, top_y + ry], fill=TIMBER[2], outline=OUTLINE, width=2)
    d.ellipse([cx - rx + 4, top_y - ry + 3, cx + rx - 4, top_y + ry - 3], fill=TIMBER[3])
    for i in range(-1, 2):
        line(d, [(cx + i * rx * 0.45, top_y - ry + 4), (cx + i * rx * 0.45, top_y + ry - 4)], TIMBER[1], 2)
    if planted:
        leaf_pad(d, cx, top_y - 6, rx * 0.95, 11, seed + 9, flowers=True)

def make_barrels():
    """132x92, pivot (66,86) bottom centre. Barrel cluster + crate + logs."""
    img = Image.new("RGBA", (132, 92), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    barrel(d, 100, 76, 38, 58, 701)                 # back right
    barrel(d, 36, 88, 44, 62, 702, planted=True)    # front left, planted
    barrel(d, 82, 90, 40, 54, 703)                  # front right
    # crate front-centre, iso top
    poly(d, [(50, 68), (72, 60), (72, 86), (50, 90)], TIMBER[1], OUTLINE, 2)
    poly(d, [(50, 68), (60, 60), (82, 66), (72, 60)], TIMBER[3], OUTLINE, 1)
    poly(d, [(72, 60), (82, 66), (82, 88), (72, 86)], TIMBER[0], OUTLINE, 1)
    for i in range(3):
        line(d, [(51, 73 + i * 6), (71, 66 + i * 6)], TIMBER[0], 2)
    beam(d, (52, 88), (70, 63), 5, TIMBER[2])
    # log ends peeking right
    for cx, cy in [(118, 84), (125, 75), (110, 73)]:
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=TIMBER[3], outline=OUTLINE, width=2)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], outline=TIMBER[1], width=2)
        d.point((cx, cy), fill=TIMBER[0])
    leaf_pad(d, 20, 86, 14, 7, 704)
    return img

# ---------------------------------------------------------------- output
def import_file(png_name):
    src = f"res://assets/world/west/benchmark/{png_name}"
    digest = hashlib.md5(src.encode()).hexdigest()
    # deterministic unique uid (godot uid alphabet: lowercase alnum)
    h = hashlib.md5(("uid:" + src).encode()).hexdigest()
    uid = "uid://" + "".join("abcdefghijklmnopqrstuvwxyz0123456789"[int(h[i:i+2], 16) % 36]
                             for i in range(0, 26, 2))
    return f"""[remap]

importer="texture"
type="CompressedTexture2D"
uid="{uid}"
path="res://.godot/imported/{png_name}-{digest}.ctex"
metadata={{
"vram_texture": false
}}

[deps]

source_file="{src}"
dest_files=["res://.godot/imported/{png_name}-{digest}.ctex"]

[params]

compress/mode=0
compress/high_quality=false
compress/high_quality_mode=0
compress/lossy_quality=0.7
compress/uastc_level=0
compress/rdo_quality_loss=0.0
compress/hdr_compression=1
compress/normal_map=0
compress/channel_pack=0
mipmaps/generate=false
mipmaps/limit=-1
mipmaps/preserve_alpha_test_coverage=false
mipmaps/alpha_test_threshold=0.5
roughness/mode=0
roughness/src_normal=""
process/channel_remap/red=0
process/channel_remap/green=1
process/channel_remap/blue=2
process/channel_remap/alpha=3
process/fix_alpha_border=true
process/premult_alpha=false
process/normal_map_invert_y=false
process/hdr_as_srgb=false
process/hdr_clamp_exposure=false
process/size_limit=0
detect_3d/compress_to=1
"""

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    assets = {
        "arch_house_base.png": make_base(),
        "arch_house_roof.png": make_roof(),
        "arch_door.png": make_door(),
        "arch_window_lit.png": make_window(),
        "arch_banner.png": make_banner(),
        "arch_barrels.png": make_barrels(),
    }
    for name, img in assets.items():
        img.save(OUT / name)
        (OUT / (name + ".import")).write_text(import_file(name))
        colours = {p for p in img.getdata() if p[3] > 0}
        alphas = sorted({p[3] for p in img.getdata()})
        print(f"{name}: {img.size[0]}x{img.size[1]} bbox={img.getbbox()} "
              f"opaque_colours={len(colours)} alphas={alphas}")
    all_colours = set()
    for img in assets.values():
        all_colours |= {p for p in img.getdata() if p[3] > 0}
    print(f"TOTAL opaque colours across set: {len(all_colours)}")
    for c in sorted(all_colours):
        print("  #%02x%02x%02x" % c[:3])

    # alignment proof composite (tools only, NOT a shipped asset / baked plate)
    proof = Image.new("RGBA", (480, 430), C("#2e4a26"))
    d = ImageDraw.Draw(proof)
    d.polygon([(240, 60), (470, 175), (240, 390), (10, 175)], fill=FOLIAGE[1])   # ground diamond
    d.polygon([(240, 110), (420, 200), (240, 350), (60, 200)], fill=FOLIAGE[2])
    ox, oy = 48, 18
    proof.alpha_composite(assets["arch_house_base.png"], (ox, oy))
    proof.alpha_composite(assets["arch_door.png"], (ox + 228, oy + 202))
    for tl in WIN_SW:  # window pivot (42,71) -> opening bottom midpoint
        mid = (tl[0] + 16, tl[1] + 8 + 48)
        proof.alpha_composite(assets["arch_window_lit.png"], (ox + mid[0] - 42, oy + mid[1] - 68))
    proof.alpha_composite(assets["arch_house_roof.png"], (ox, oy))
    proof.alpha_composite(assets["arch_barrels.png"], (ox + 298, oy + 256))
    proof.alpha_composite(assets["arch_banner.png"], (ox + 318, oy + 150))
    # scale rulers: Elyra visible 75px vs door 92px
    x = ox + 222
    d.line([(x, oy + 320), (x, oy + 320 - 75)], fill=WARM[1], width=3)
    d.text((x - 62, oy + 232), "Elyra 75", fill=WARM[1])
    d.line([(ox + 282, oy + 305), (ox + 282, oy + 213)], fill=RED[2], width=3)
    d.text((ox + 286, oy + 250), "door 92", fill=PLASTER[3])
    d.text((12, 8), "ARCH BENCHMARK COMPOSITE PROOF (candidate, not final)", fill=PLASTER[3])
    proof.save(PROOF)
    print("proof:", PROOF)

if __name__ == "__main__":
    main()
