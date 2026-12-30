#!/usr/bin/env python3
"""Lane8 fix: denser Watabou Briarford layout proof + reproducible grid.
Art is existing image-gen candidates from lane1 tiles / lane2 houses /
lane3 props / lane4 people (read-only). This script only composes proof,
writes grid.json, and grades night. No procedural art assets.
Candidate only: final 0, Gate 0/18, no self-QC.
"""
import json, os, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
ISO = os.path.dirname(ROOT)
W, H = 24, 18
TW, TH = 52, 26          # proof tile (native spec 64x32, scaled to fit 1280x720)
OX, OY = 640, 28
ELEV = 44                # z1 terrace lift in proof px (spec 32 native)

def P(*a): return os.path.join(ISO, *a)
def font(s=17):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default()

# ---------------- grid definition (single source of truth) ----------------
HOUSES = [  # name, x, y, w, h, door cell (walkable, adjacent), elevation
    ("smithy_a",      4, 3, 3, 3, (6, 6), 0),
    ("cottage_a",     8, 3, 3, 3, (9, 6), 0),
    ("two_storey_b", 12, 2, 3, 3, (13, 5), 0),
    ("inn_a",        18, 1, 4, 3, (19, 4), 1),   # Alba's Hearth, terrace z1
    ("cottage_b",     6, 11, 3, 3, (8, 10), 0),
    ("two_storey_a", 13, 12, 3, 3, (14, 11), 0),
    ("banner_shrine", 20, 8, 2, 2, (20, 10), 0),
]
STAIRS = [(15, 6), (16, 6)]          # only elevation-changing cells
BRIDGE = [(0, 8), (1, 8), (2, 8)]
FORD = [(0, 14), (1, 14), (2, 14)]
PATH = set()
def lane(cells):
    for c in cells: PATH.add(c)
lane([(x, 8) for x in range(2, 8)] + [(7, 7), (8, 7), (9, 7)])                    # west entry bent lane
lane([(x, y) for x in range(9, 14) for y in range(6, 9)])                        # Market Green plaza
lane([(11, 5), (11, 4), (12, 4), (13, 4), (13, 5)])                              # north lane
lane([(14, 7), (14, 6), (15, 6), (16, 6), (17, 5), (18, 5), (19, 5), (19, 4)])  # stair lane to Alba
lane([(10, 9), (9, 9), (8, 10), (8, 9)])                                          # SW cottage lane
lane([(12, 9), (12, 10), (13, 10), (14, 10), (15, 10), (16, 10), (17, 10),
      (18, 10), (19, 10), (20, 10), (21, 10), (22, 10), (23, 10)])               # east bent lane
lane([(6, 6), (6, 7), (10, 5), (10, 6), (15, 9), (3, 14), (3, 13), (4, 13)])     # door spurs / ford
BLOCKED_PROPS = {(11, 7), (10, 6), (12, 8), (5, 9), (17, 12), (9, 12), (20, 13)}  # well/stalls/trees

def elevation(x, y):
    return 1 if (x >= 16 and y <= 6) else 0

def terrain(x, y):
    if (x, y) in BRIDGE: return "bridge_deck"
    if (x, y) in FORD: return "ford_stones"
    if x <= 1: return "water"
    if x == 2: return "shore"
    if (x, y) in STAIRS: return "stairs"
    if (x, y) in PATH: return "stone_lane" if 9 <= x <= 13 and 6 <= y <= 8 else "path"
    if (3 <= x <= 6 and 14 <= y <= 16) or (9 <= x <= 11 and 14 <= y <= 16) or (16 <= x <= 17 and 14 <= y <= 16): return "farmland"
    if 18 <= x <= 22 and 13 <= y <= 16: return "orchard"
    if (x >= 17 and y == 6) or (x == 16 and y <= 5): return "stone_lane"  # terrace rim
    if 16 <= x and y <= 6: return "terrace_grass"
    return "grass"

def build_grid():
    cells = []
    house_cells = {}
    for name, hx, hy, hw, hh, door, z in HOUSES:
        for x in range(hx, hx + hw):
            for y in range(hy, hy + hh):
                house_cells[(x, y)] = name
    for y in range(H):
        for x in range(W):
            t = terrain(x, y)
            blocked = (x, y) in house_cells or (x, y) in BLOCKED_PROPS or t == "water"
            cells.append({"x": x, "y": y, "terrain": t, "elevation": elevation(x, y),
                          "blocked": blocked, "house": house_cells.get((x, y))})
    grid = {"seed": 7, "layout": "Watabou seed7 natural roll adapted to Briarford canon",
            "width": W, "height": H, "tile_native": [64, 32], "elevation_step_px": 32,
            "entry": [0, 8], "stairs": [list(s) for s in STAIRS],
            "bridge": [list(b) for b in BRIDGE], "ford": [list(f) for f in FORD],
            "doors": {n: list(d) for n, *_ , d, z in [(h[0], h[5], h[6]) for h in HOUSES]},
            "houses": [{"name": n, "x": hx, "y": hy, "w": hw, "h": hh,
                        "door": list(d), "elevation": z} for n, hx, hy, hw, hh, d, z in HOUSES],
            "anchors": {"market_green": [11, 7], "alba_door": [19, 4],
                        "east_exit": [23, 10], "bridge_entry": [0, 8]},
            "cells": cells}
    with open(os.path.join(ROOT, "grid.json"), "w") as fh:
        json.dump(grid, fh, indent=1)
    return grid

# ---------------- rendering (proof composition only) ----------------
def iso(x, y, z=0):
    return (int(OX + (x - y) * TW / 2), int(OY + (x + y) * TH / 2 - z * ELEV))

def load(path, h=None, w=None):
    im = Image.open(path).convert("RGBA")
    if h: im = im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
    if w: im = im.resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
    return im

TILE = {"grass": ["grass_v1", "grass_v2", "grass_v3", "grass_v4"], "terrace_grass": ["grass_v2", "grass_v3"],
        "path": ["path"], "stone_lane": ["stone_slab"], "water": ["water_shallow_f1", "water_deep_f1"],
        "shore": ["trans_shore"], "farmland": ["farmland"], "orchard": ["grass_v4", "dirt"],
        "bridge_deck": ["wood_floor"], "ford_stones": ["ford_stones"], "stairs": ["stone_slab"]}

def pool(w, alpha=120):
    """Soft 2:1 iso ellipse pool, smooth falloff (no hard disc edge)."""
    h = w // 2; yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a = (np.clip(1 - d, 0, 1) ** 2.2 * alpha).astype(np.uint8)
    out = np.zeros((h, w, 4), np.uint8); out[..., 0], out[..., 1], out[..., 2] = 198, 167, 64
    out[..., 3] = a
    return Image.fromarray(out, "RGBA")

# props/people: (sprite path under ISO, cell, height px) — density pass
PROPS = [
    ("lane3-props/sprites/well_noslab.png", (11, 7), 62),
    ("lane3-props/sprites/stall_noslab.png", (10, 6), 66),
    ("lane3-props/sprites/market_stall_small.png", (12, 8), 62),
    ("lane3-props/sprites/sacks_basket_noslab.png", (10, 8), 34),
    ("lane3-props/sprites/market_pots.png", (12, 6), 36),
    ("lane3-props/sprites/market_hay_cart.png", (8, 8), 44),
    ("lane3-props/sprites/signpost.png", (8, 7), 44),
    ("lane3-props/sprites/lantern.png", (9, 6), 52),
    ("lane3-props/sprites/lantern.png", (13, 8), 52),
    ("lane3-props/sprites/lantern.png", (16, 7), 52),
    ("lane3-props/sprites/lantern.png", (19, 5), 52),
    ("lane3-props/sprites/lantern.png", (3, 7), 52),
    ("lane3-props/sprites/barrels.png", (7, 5), 34), ("lane3-props/sprites/crates.png", (7, 6), 36),
    ("lane3-props/sprites/woodpile.png", (5, 6), 34), ("lane3-props/sprites/sacks_basket_noslab.png", (9, 5), 34),
    ("lane3-props/sprites/barrels.png", (16, 10), 34), ("lane3-props/sprites/crates.png", (17, 9), 36),
    ("lane3-props/sprites/bush_flower_noslab.png", (7, 10), 30), ("lane3-props/sprites/bush_noslab.png", (14, 5), 30),
    ("lane3-props/sprites/bush_flower_noslab.png", (17, 4), 30), ("lane3-props/sprites/bush_noslab.png", (21, 7), 30),
    ("lane3-props/sprites/fence_ne.png", (4, 10), 30), ("lane3-props/sprites/fence_ne.png", (5, 10), 30),
    ("lane3-props/sprites/fence_nw.png", (17, 13), 30), ("lane3-props/sprites/fence_nw.png", (17, 14), 30),
    ("lane3-props/sprites/rocks_mossy.png", (3, 11), 36), ("lane3-props/sprites/rocks_mossy.png", (22, 6), 36),
]
TREES = [(3, 5), (7, 2), (11, 1), (15, 2), (22, 2), (23, 5), (5, 9), (9, 12), (12, 13),
         (17, 12), (19, 14), (21, 15), (20, 13), (4, 16), (8, 15), (15, 15), (18, 16), (22, 12), (6, 15)]
PEOPLE = [  # distinct townsfolk/cast, 48px family sprites from lane4
    ("lane4-people/elyra/idle/elyra_idle_SE.png", (11, 9)),
    ("lane4-people/cast/alba/idle/alba_idle_SE.png", (18, 5)),
    ("lane4-people/townsfolk/smith/idle/smith_idle_SE.png", (6, 7)),
    ("lane4-people/townsfolk/stall/idle/stall_idle_SE.png", (10, 7)),
    ("lane4-people/townsfolk/farmer/idle/farmer_idle_SE.png", (5, 13)),
    ("lane4-people/townsfolk/baker/idle/baker_idle_SE.png", (13, 7)),
    ("lane4-people/townsfolk/fisher/idle/fisher_idle_SE.png", (3, 12)),
    ("lane4-people/townsfolk/elder/idle/elder_idle_SE.png", (12, 9)),
    ("lane4-people/townsfolk/child/idle/child_idle_SE.png", (9, 9)),
    ("lane4-people/townsfolk/keeper/idle/keeper_idle_SE.png", (21, 10)),
    ("lane4-people/cast/nia/idle/nia_idle_SE.png", (14, 8)),
    ("lane4-people/cast/maren/idle/maren_idle_SE.png", (8, 6)),
    ("lane4-people/cast/ford_trader/idle/ford_trader_idle_SE.png", (4, 8)),
]
DECOR = ["grass_tuft", "wildflowers", "leaves", "pebbles", "clover", "bush_tuft", "dirt_stones"]

def render(grid, night=False):
    rng = random.Random(7)
    bg = (16, 22, 44) if night else (52, 66, 44)
    canvas = Image.new("RGBA", (1280, 720), bg + (255,))
    cell = {(c["x"], c["y"]): c for c in grid["cells"]}
    # terrain
    for s in range(W + H):
        for x in range(W):
            y = s - x
            if not (0 <= y < H): continue
            c = cell[(x, y)]; names = TILE[c["terrain"]]
            name = names[(x * 7 + y * 13) % len(names)]
            tile = load(P(f"lane1-tiles/tiles/{name}.png"), w=TW + 2)
            cx, cy = iso(x, y, c["elevation"])
            canvas.alpha_composite(tile, (cx - tile.width // 2, cy - tile.height // 2))
    # terrace retaining faces OVER ground below edge (visible height): south + west edges
    cliff_full = load(P("lane1-tiles/height/cliff_block.png"), w=TW * 2)
    face_im = cliff_full.crop((0, 18, cliff_full.width, cliff_full.height))
    for x in range(17, 24):
        cx, cy = iso(x, 6, 1); canvas.alpha_composite(face_im, (cx - TW, cy - 14))
    for y in range(0, 6):
        cx, cy = iso(16, y, 1); canvas.alpha_composite(face_im, (cx - TW, cy - 14))
    # decals (density, deterministic)
    for i in range(280):
        x, y = rng.randrange(3, W), rng.randrange(0, H)
        if cell[(x, y)]["terrain"] not in ("grass", "terrace_grass", "orchard", "path"): continue
        d = load(P(f"lane1-tiles/decals/{DECOR[i % len(DECOR)]}.png"), w=rng.choice([34, 42, 50]))
        cx, cy = iso(x, y, cell[(x, y)]["elevation"])
        canvas.alpha_composite(d, (cx - d.width // 2 + rng.randint(-12, 12), cy - d.height // 2 + rng.randint(-5, 5)))
    if night:  # soft iso pools on ground, under objects/people
        for (x, y) in [(9, 6), (13, 8), (16, 7), (19, 5), (3, 7), (11, 7), (6, 6), (20, 10)]:
            cx, cy = iso(x, y, elevation(x, y)); p = pool(190, 105)
            canvas.alpha_composite(p, (cx - 95, cy - 30))
    # bridge arch + rails on axis over west river; stairs sprite wide/visible
    arch = load(P("lane1-tiles/height/bridge_arch.png"), w=132)
    bx, by = iso(1, 8); canvas.alpha_composite(arch, (bx - 78, by - 62))
    deck = load(P("lane1-tiles/height/bridge_over_water.png"), w=112)
    canvas.alpha_composite(deck, (bx - 54, by - 54))
    stairs = load(P("lane1-tiles/height/stairs_ne.png"), w=86)
    sx, sy = iso(15, 6); canvas.alpha_composite(stairs, (sx - 30, sy - 56))
    # y-sorted objects: houses (day/night registered lit windows), trees, props, people
    objs = []
    for name, hx, hy, hw, hh, door, z in HOUSES:
        f = f"lane2-houses/sprites/{name}{'_night' if night else ''}.png"
        hgt = 188 if name == "inn_a" else 142 if name == "banner_shrine" else 152
        objs.append((hx + hw + hy + hh, f, (hx + hw / 2 - .5, hy + hh / 2 - .5), hgt, z))
    for i, (x, y) in enumerate(TREES):
        f = "lane3-props/sprites/tree_orchard_noslab.png" if (x, y) in [(19, 14), (21, 15), (20, 13)] \
            else "lane3-props/sprites/tree_large_noslab.png"
        objs.append((x + y, f, (x, y), 86, elevation(x, y)))
    for f, (x, y), hgt in PROPS:
        objs.append((x + y + .1, f, (x, y), hgt, elevation(x, y)))
    for f, (x, y) in PEOPLE:
        objs.append((x + y + .2, f, (x, y), 62, elevation(x, y)))
    for _, f, (fx, fy), hgt, z in sorted(objs, key=lambda o: o[0]):
        im = load(P(f), h=hgt)
        cx, cy = iso(fx, fy, z)
        # contact shadow
        sh = Image.new("RGBA", (44, 14), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([0, 0, 43, 13], fill=(30, 20, 10, 70))
        canvas.alpha_composite(sh, (cx - 22, cy + 2))
        canvas.alpha_composite(im, (cx - im.width // 2, cy + 8 - im.height))
    if night:
        # grade world (terrain/props/people) blue-dark with lift; night houses already
        # carry registered lit windows, pools re-added soft on top of grade, under caption.
        arr = np.array(canvas.convert("RGB")).astype(np.float32)
        lum = arr.mean(axis=2, keepdims=True); arr = lum + (arr - lum) * 0.72
        arr = arr * np.array([0.62, 0.72, 1.05], np.float32) * 0.78
        arr = arr * 0.82 + np.array([16, 22, 48], np.float32) * 0.18 * (1 - arr / 255.0)
        arr = arr + np.array([14, 18, 38], np.float32) * (1 - arr / 255.0)
        canvas = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        for (x, y) in [(9, 6), (13, 8), (16, 7), (19, 5), (3, 7), (11, 7), (6, 6), (20, 10), (11, 9)]:
            cx, cy = iso(x, y, elevation(x, y)); p = pool(210, 130)
            canvas.alpha_composite(p, (cx - 105, cy - 34))
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 688, 1280, 720], fill=(24, 16, 10, 255))
    label = ("LANE8 LAYOUT NIGHT candidate - soft 2:1 iso pools, registered lit windows (lane2 night houses), "
             "terrace z1+stairs, bridge arch/rails - final0 Gate0/18" if night else
             "LANE8 LAYOUT DAY candidate - Watabou bent lanes, 7 distinct houses, 13 townsfolk/cast, "
             "terrace z1+stairs, bridge/ford west - final0 Gate0/18")
    d.text((14, 696), label, font=font(15), fill=(240, 228, 200))
    return canvas.convert("RGB")

if __name__ == "__main__":
    g = build_grid()
    render(g, night=False).save(os.path.join(ROOT, "proof_layout_day_1280x720.png"))
    render(g, night=True).save(os.path.join(ROOT, "proof_layout_night_1280x720.png"))
    print("grid cells", len(g["cells"]), "houses", len(g["houses"]), "people", len(PEOPLE), "props", len(PROPS) + len(TREES))
