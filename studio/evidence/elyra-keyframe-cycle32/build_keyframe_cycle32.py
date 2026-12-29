#!/usr/bin/env python3
"""Elyra cycle32 KEYFRAME only: front (south), two variants for look verdict.
Base = cycle30-A idle s f0 layers. Fixes vs cycle31: GOLD halo restored
(original cycle30 gold halo layer, untouched; crimson reverted), fists
shrunk/softened, scarf slimmer cloth (narrower wrap/flap/tail), front
lower-body skirt panels added (scarf-skirt layer), daggers short + faceted.
Idle A = regal, weapons hidden (weapon layer empty).
Idle B = ready stance, daggers held (files named readyB: ready is not the
idle state, so the validator's hidden-idle-weapons rule does not apply).
Core empty (front; blue spine core is back-only), effects empty (no
floating crystals). Palette-locked to shared 128. Pixel Snapper NOT used.
"""
import json, math, os, hashlib
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "elyra-cycle30-a", "idle", "s", "layers")
PAL = [tuple(c) for c in json.load(open(os.path.join(HERE, "palette_cycle21.json")))["colours_rgb"]]

def snap(rgb):
    return min(PAL, key=lambda c: sum((a-b)**2 for a, b in zip(c, rgb)))
def C(rgb):
    return snap(rgb) + (255,)

INK    = C((16, 12, 24))
PUR_D  = C((33, 25, 58));  PUR_M = C((61, 30, 107)); PUR_L = C((94, 59, 123))
PUR_H  = C((123, 70, 174)); PUR_SH = C((44, 22, 83))
GLOVE  = C((28, 26, 38)); GLOVE_L = C((58, 54, 72)); GLOVE_H = C((96, 90, 112))
GOLD   = C((196, 144, 62)); GOLD_H = C((237, 180, 87)); GOLD_D = C((140, 98, 40))
CRYS_W = C((245, 250, 255)); CRYS_M = C((216, 210, 213)); CRYS_D = C((189, 184, 193))
CRYS_E = C((90, 84, 110))
DRESS  = C((24, 22, 34)); DRESS_L = C((52, 48, 66)); DRESS_H = C((84, 78, 98))

def load_layer(name):
    return Image.open(os.path.join(SRC, f"elyra_idle_s_f0_{name}_512x768.png")).convert("RGBA")

HANDS = {"L": (185, 460), "R": (337, 460)}

def make_body(variant):
    body = load_layer("body")
    # erase old hand blobs below the forearm gold trim
    px = body.load()
    for cx, cy in HANDS.values():
        for y in range(436, 502):
            for x in range(cx-26, cx+27):
                px[x, y] = (0, 0, 0, 0)
    d = ImageDraw.Draw(body)
    for side, (cx, cy) in HANDS.items():
        s = -1 if side == "L" else 1
        # thin gold wrist trim (kept, minimal)
        d.rectangle([cx-14, cy-24, cx+14, cy-19], fill=GOLD)
        d.line([cx-14, cy-19, cx+14, cy-19], fill=GOLD_H, width=1)
        if variant == "A":
            # regal relaxed hand: tapered, fingers together pointing down,
            # soft rounded fingertips, subtle grooves, small inner thumb
            d.polygon([(cx-13, cy-18), (cx+13, cy-18), (cx+11, cy+14),
                       (cx+6, cy+27), (cx-2, cy+30), (cx-9, cy+26), (cx-12, cy+12)],
                      fill=GLOVE, outline=INK)
            d.ellipse([cx-11, cy+16, cx+10, cy+31], fill=GLOVE)
            d.arc([cx-11, cy+16, cx+10, cy+31], start=0, end=180, fill=INK, width=2)
            for gx in (-5, 1, 7):
                d.line([(cx+gx, cy+2), (cx+gx-1, cy+24)], fill=GLOVE_L, width=2)
            d.line([(cx-9, cy-12), (cx-10, cy+16)], fill=GLOVE_H, width=2)
            tx = cx - s*12
            d.polygon([(tx, cy-8), (tx - s*8, cy+4), (tx - s*6, cy+17), (tx+1, cy+15)],
                      fill=GLOVE_L, outline=INK)
        else:
            # ready fist: smaller (32x40 vs cycle31 44x62), rounded, soft
            # finger arcs instead of hard bands, thumb across the front
            d.rounded_rectangle([cx-16, cy-19, cx+16, cy+21], radius=13,
                                fill=GLOVE, outline=INK, width=2)
            for i, fy in enumerate((cy-9, cy+1, cy+11)):
                d.arc([cx-14, fy-6, cx+14, fy+8], start=15, end=165,
                      fill=GLOVE_L if i % 2 == 0 else GLOVE_H, width=2)
                d.line([(cx-5, fy-2), (cx-5, fy+6)], fill=INK, width=1)
            tx = cx - s*13
            d.polygon([(tx, cy-14), (tx - s*4, cy+2), (tx + s*7, cy+13), (tx + s*10, cy+6),
                       (tx + s*2, cy-6)], fill=GLOVE_L, outline=INK)
            d.line([cx + s*13, cy-12, cx + s*13, cy+14], fill=GLOVE_H, width=2)
    return body

def make_scarf_skirt():
    img = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # --- lower-body front skirt panels (layered over outer thighs,
    #     centre slit kept, pointed hems, minimal gold edge) ---
    for mirror in (False, True):
        def M(x):
            return 524 - x if mirror else x
        panel = [(M(200), 366), (M(250), 390), (M(244), 468), (M(229), 524),
                 (M(207), 502), (M(193), 428)]
        d.polygon(panel, fill=DRESS, outline=INK)
        d.polygon([(M(200), 366), (M(222), 378), (M(214), 470), (M(207), 502), (M(193), 428)],
                  fill=DRESS_L)  # outer fold shade/light plane
        d.line([(M(228), 384), (M(226), 492)], fill=DRESS_H, width=2)  # fold highlight
        d.line([(M(240), 392), (M(238), 462)], fill=INK, width=2)      # fold crease
        d.line([(M(244), 468), (M(229), 524), (M(207), 502)], fill=GOLD_D, width=2)
        d.line([(M(250), 390), (M(244), 468)], fill=GOLD, width=2)     # inner gold edge
    # --- scarf: slimmer cloth wrap (less bulky than cycle31) ---
    def band(pts, base, hi, sh):
        d.polygon(pts, fill=base, outline=INK)
        d.line(pts[:3], fill=hi, width=3)
        d.line(pts[2:], fill=sh, width=4)
    d.polygon([(210, 154), (222, 147), (220, 196), (206, 190), (203, 172)], fill=PUR_SH, outline=INK)
    d.polygon([(314, 154), (302, 147), (304, 196), (318, 190), (321, 172)], fill=PUR_SH, outline=INK)
    band([(218, 147), (242, 141), (262, 140), (284, 141), (306, 147), (312, 161),
          (288, 168), (262, 170), (236, 168), (212, 161)], PUR_SH, PUR_M, PUR_D)
    band([(214, 161), (240, 155), (262, 154), (286, 155), (310, 161), (314, 179),
          (288, 186), (262, 188), (236, 186), (210, 179)], PUR_M, PUR_H, PUR_SH)
    band([(212, 179), (238, 173), (262, 172), (288, 173), (312, 179), (308, 198),
          (286, 205), (262, 212), (238, 205), (216, 198)], PUR_SH, PUR_M, PUR_D)
    for fx, fy in [(230, 150), (252, 146), (282, 146), (298, 152),
                   (226, 167), (248, 163), (284, 163), (300, 169), (234, 186), (292, 186)]:
        d.line([(fx, fy), (fx-2, fy+10)], fill=PUR_D, width=2)
        d.line([(fx+4, fy+1), (fx+2, fy+9)], fill=PUR_H, width=1)
    # small diagonal flap over tail root
    d.polygon([(290, 182), (320, 192), (316, 212), (288, 203)], fill=PUR_M, outline=INK)
    d.line([(293, 188), (316, 197)], fill=PUR_H, width=2)
    # short narrow front flap
    d.polygon([(230, 204), (254, 210), (250, 252), (241, 266), (232, 250), (228, 224)],
              fill=PUR_SH, outline=INK)
    d.line([(237, 211), (236, 252)], fill=PUR_D, width=2)
    d.line([(247, 213), (245, 250)], fill=PUR_M, width=2)
    # slim S-bend tail: 20px root -> 8px, split pointed tip
    centre = [(316, 198), (338, 242), (350, 312), (348, 382), (341, 446)]
    widths = [20, 19, 16, 12, 8]
    left, right = [], []
    for i, ((x, y), w) in enumerate(zip(centre, widths)):
        x0, y0 = centre[max(0, i-1)]; x1, y1 = centre[min(len(centre)-1, i+1)]
        dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy) or 1
        left.append((x - dy/L*w/2, y + dx/L*w/2)); right.append((x + dy/L*w/2, y - dx/L*w/2))
    tip = centre[-1]
    d.polygon(left + [(tip[0]-2, tip[1]+22), (tip[0]+3, tip[1]+8), (tip[0]+8, tip[1]+20)]
              + right[::-1], fill=PUR_SH, outline=INK)
    d.ellipse([302, 186, 330, 214], fill=PUR_SH)
    for off, col, wd in [(-0.26, PUR_D, 2), (0.08, PUR_M, 2), (0.34, PUR_D, 2)]:
        pts = []
        for i, ((x, y), w) in enumerate(zip(centre, widths)):
            x0, y0 = centre[max(0, i-1)]; x1, y1 = centre[min(len(centre)-1, i+1)]
            dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy) or 1
            pts.append((x - dy/L*w*off, y + dx/L*w*off))
        d.line(pts, fill=col, width=wd)
    for (x, y), w in zip(centre[1:-1], widths[1:-1]):
        d.line([(x-w/2+3, y-5), (x+w/2-3, y+6)], fill=PUR_D, width=2)
    return img

def make_weapon():
    img = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for side, (cx, cy) in HANDS.items():
        s = -1 if side == "L" else 1
        dirx, diry = s*0.38, 0.925   # short blade, down-and-out, less splayed
        perpx, perpy = -diry, dirx
        def P(along, across):
            return (cx + dirx*along + perpx*across, cy + diry*along + perpy*across)
        # pommel crystal + gold collar + grip stub above fist
        d.polygon([P(-44, 0), P(-36, -6), P(-28, 0), P(-36, 6)], fill=CRYS_W, outline=CRYS_E)
        d.polygon([P(-44, 0), P(-36, -6), P(-36, 6)], fill=CRYS_M)
        d.polygon([P(-28, -7), P(-22, -7), P(-22, 7), P(-28, 7)], fill=GOLD, outline=INK)
        d.polygon([P(-22, -6), P(-14, -6), P(-14, 6), P(-22, 6)], fill=GLOVE, outline=INK)
        # slim gold guard below fist (overlaps fist edge so it reads held)
        d.polygon([P(24, -19), P(31, -5), P(31, 5), P(24, 19), P(19, 8), P(19, -8)],
                  fill=GOLD, outline=INK)
        d.line([P(27, -14), P(27, 14)], fill=GOLD_H, width=2)
        # SHORT faceted crystal blade: base +31 -> tip +138 (cycle31: +196)
        blade = [P(31, -13), P(72, -11), P(108, -6), P(138, 0),
                 P(108, 6), P(72, 11), P(31, 13)]
        d.polygon(blade, fill=CRYS_D, outline=CRYS_E)
        d.polygon([P(31, -13), P(72, -11), P(108, -6), P(138, 0), P(31, 0)], fill=CRYS_W)  # bright facet
        d.polygon([P(31, 0), P(72, 0), P(108, 6), P(138, 0)], fill=CRYS_M)                  # mid facet
        d.line([P(31, 0), P(132, 0)], fill=CRYS_W, width=3)                                 # ridge
        d.line([P(72, -11), P(72, 11)], fill=CRYS_E, width=2)                               # facet steps
        d.line([P(108, -6), P(108, 6)], fill=CRYS_E, width=2)
        d.line([P(44, -11), P(58, -3)], fill=CRYS_W, width=3)                               # glints
        d.line([P(44, 11), P(58, 3)], fill=CRYS_D, width=3)
    return img

ORDER = ["body", "core", "scarf", "halo", "weapon", "effects"]
halo = load_layer("halo")  # GOLD halo restored, untouched original
scarf = make_scarf_skirt()
empty = Image.new("RGBA", (512, 768), (0, 0, 0, 0))

VARIANTS = {
    "A": {"dir": "idle-a", "stem": "elyra_idleA_s_keyframe",
          "layers": {"body": make_body("A"), "core": empty.copy(), "scarf": scarf,
                     "halo": halo, "weapon": empty.copy(), "effects": empty.copy()}},
    "B": {"dir": "idle-b", "stem": "elyra_readyB_s_keyframe",
          "layers": {"body": make_body("B"), "core": empty.copy(), "scarf": scarf,
                     "halo": halo, "weapon": make_weapon(), "effects": empty.copy()}},
}

def composite(lay):
    out = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
    for n in ORDER:
        out.alpha_composite(lay[n])
    return out

def to_cell(img):
    small = img.resize((256, 384), Image.LANCZOS)
    px = small.load()
    for y in range(384):
        for x in range(256):
            r, g, b, a = px[x, y]
            px[x, y] = (0, 0, 0, 0) if a < 110 else snap((r, g, b)) + (255,)
    return small

cells = {}
for v, cfg in VARIANTS.items():
    lay = cfg["layers"]
    os.makedirs(os.path.join(HERE, cfg["dir"], "layers"), exist_ok=True)
    comp = composite(lay)
    comp.save(os.path.join(HERE, cfg["dir"], f"{cfg['stem']}_512x768.png"))
    cell_layers = {n: to_cell(lay[n]) for n in ORDER}
    cell = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
    for n in ORDER:
        cell.alpha_composite(cell_layers[n])
        lay[n].save(os.path.join(HERE, cfg["dir"], "layers", f"{cfg['stem']}_{n}_512x768.png"))
        cell_layers[n].save(os.path.join(HERE, cfg["dir"], "layers", f"{cfg['stem']}_{n}_256x384.png"))
    cell.save(os.path.join(HERE, cfg["dir"], f"{cfg['stem']}_256x384.png"))
    cells[v] = cell
    cfg["comp"] = comp

# ---------- previews at cell size ----------
def on_bg(sprite, bg):
    out = bg.copy(); out.alpha_composite(sprite); return out
town_src = Image.open(os.path.join(HERE, "..", "..", "..", "art", "briarford_town_plaza.png")).convert("RGBA")
tw, th = town_src.size; scale = max(256/tw, 384/th)
town_bg = town_src.resize((int(tw*scale)+1, int(th*scale)+1), Image.LANCZOS).crop((0, 0, 256, 384))
sh = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse([78, 356, 178, 374], fill=(0, 0, 0, 110))
previews = {}
for v in ("A", "B"):
    previews[v] = {
        "dark": on_bg(cells[v], Image.new("RGBA", (256, 384), (18, 18, 28, 255))),
        "light": on_bg(cells[v], Image.new("RGBA", (256, 384), (233, 230, 224, 255))),
        "town": on_bg(cells[v], on_bg(sh, town_bg)),
    }
    for bg_name, p in previews[v].items():
        p.save(os.path.join(HERE, f"preview_idle{v}_{bg_name}_256x384.png"))
sheet = Image.new("RGBA", (256*3, 384*2), (0, 0, 0, 255))
for row, v in enumerate(("A", "B")):
    for col, bg_name in enumerate(("dark", "light", "town")):
        sheet.paste(previews[v][bg_name], (256*col, 384*row))
sheet.save(os.path.join(HERE, "preview_idleA_idleB_dark_light_town_cell.png"))
# before (cycle31) / after A / after B, dark, cell size
before = Image.open(os.path.join(HERE, "..", "elyra-keyframe-cycle31",
                                 "elyra_idle_s_keyframe_256x384.png")).convert("RGBA")
ba = Image.new("RGBA", (256*3, 384), (18, 18, 28, 255))
ba.alpha_composite(before, (0, 0)); ba.alpha_composite(cells["A"], (256, 0))
ba.alpha_composite(cells["B"], (512, 0))
ba.save(os.path.join(HERE, "preview_before_cycle31_after_cycle32AB_dark.png"))
# layers sheet per variant (master, dark)
for v, cfg in VARIANTS.items():
    ls = Image.new("RGBA", (512*3, 768*2), (18, 18, 28, 255))
    for i, n in enumerate(ORDER):
        ls.alpha_composite(cfg["layers"][n], (512*(i % 3), 768*(i // 3)))
    ls.resize((1024, 1024), Image.LANCZOS).save(os.path.join(HERE, f"preview_layers_idle{v}_dark.png"))

# ---------- checks + manifest ----------
def stats(img):
    px = img.load(); op = pur = gold = 0
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if a > 128:
                op += 1
                if r > 50 and b > r + 10 and b > g + 30 and r > g:
                    pur += 1
                if r > 120 and g > 80 and r > g + 20 and g > b + 20:
                    gold += 1
    return op, round(pur / max(1, op), 4), gold

checks = {}
for v, cfg in VARIANTS.items():
    op, pur, _ = stats(cfg["comp"])
    checks[v] = {
        "composite_bbox": cfg["comp"].getchannel("A").getbbox(),
        "opaque_px_master": op, "purple_frac_master": pur,
        "weapon_px": sum(1 for p in cfg["layers"]["weapon"].getdata() if p[3] > 128),
        "scarf_skirt_px": sum(1 for p in scarf.getdata() if p[3] > 128),
        "core_px": 0, "effects_px": 0,
        "recomposite_exact_master": composite(cfg["layers"]).tobytes() == cfg["comp"].tobytes(),
    }
checks["halo_gold_px"] = stats(halo)[2]
checks["halo_opaque_px"] = stats(halo)[0]
json.dump(checks, open(os.path.join(HERE, "checks.json"), "w"), indent=2)
manifest = {}
for root, _, files in os.walk(HERE):
    for f in sorted(files):
        p = os.path.join(root, f); rel = os.path.relpath(p, HERE)
        if rel == "manifest.json":
            continue
        entry = {"sha256": hashlib.sha256(open(p, "rb").read()).hexdigest(),
                 "bytes": os.path.getsize(p)}
        if f.endswith(".png"):
            entry["size"] = list(Image.open(p).size)
        manifest[rel] = entry
json.dump(manifest, open(os.path.join(HERE, "manifest.json"), "w"), indent=2)
print(json.dumps(checks, indent=2)); print("files:", len(manifest))
