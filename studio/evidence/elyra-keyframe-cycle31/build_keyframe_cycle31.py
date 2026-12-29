#!/usr/bin/env python3
"""Elyra cycle31 KEYFRAME only: one front (south) idle keyframe, hand-finished
from cycle30-A idle s f0 layers. Changes: crimson halo (was gold), scarf
redrawn as true cloth wrap + front flap + S-bend tapering tail, glove fists
redrawn gripping, dual white crystal daggers held reverse-grip (weapon layer),
core layer empty (front: no core; blue segmented spine core is back-only),
effects empty (no floating crystals in idle). Palette-locked to shared 128.
"""
import json, math, os, hashlib
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "elyra-cycle30-a", "idle", "s", "layers")
PAL = [tuple(c) for c in json.load(open(os.path.join(HERE, "palette_cycle21.json")))["colours_rgb"]]

def snap(rgb):
    return min(PAL, key=lambda c: sum((a-b)**2 for a, b in zip(c, rgb)))

def C(rgb):  # palette colour, opaque
    return snap(rgb) + (255,)

# palette-anchored ramps (all snapped to shared 128)
INK    = C((16, 12, 24))
PUR_D  = C((33, 25, 58));  PUR_M = C((61, 30, 107)); PUR_L = C((94, 59, 123))
PUR_H  = C((123, 70, 174)); PUR_X = C((149, 108, 187)); PUR_SH = C((44, 22, 83))
CRIM   = [C((122,10,22)), C((168,18,32)), C((205,30,44)), C((232,62,70))]
GLOVE  = C((28, 26, 38)); GLOVE_L = C((58, 54, 72)); GLOVE_H = C((96, 90, 112))
GOLD   = C((196, 144, 62)); GOLD_H = C((237, 180, 87))
CRYS_W = C((245, 250, 255)); CRYS_M = C((216, 210, 213)); CRYS_D = C((189, 184, 193))
CRYS_E = C((90, 84, 110))

def load_layer(name):
    return Image.open(os.path.join(SRC, f"elyra_idle_s_f0_{name}_512x768.png")).convert("RGBA")

# ---------- body: redraw glove fists gripping ----------
body = load_layer("body")
d = ImageDraw.Draw(body)
FISTS = {"L": (184, 455), "R": (336, 455)}
for side, (cx, cy) in FISTS.items():
    s = -1 if side == "L" else 1
    # fist block over old hand blob
    d.rounded_rectangle([cx-22, cy-30, cx+22, cy+32], radius=16, fill=GLOVE, outline=INK, width=3)
    # gold wrist trim
    d.rectangle([cx-23, cy-30, cx+23, cy-23], fill=GOLD)
    d.line([cx-23, cy-22, cx+23, cy-22], fill=GOLD_H, width=2)
    # three finger wraps (bands) with creases + top highlight each
    for i, fy in enumerate((cy-14, cy+1, cy+16)):
        d.rectangle([cx-18, fy, cx+18, fy+11], fill=GLOVE_L if i % 2 == 0 else GLOVE)
        d.line([cx-18, fy+1, cx+18, fy+1], fill=GLOVE_H, width=2)
        d.line([cx-18, fy+11, cx+18, fy+11], fill=INK, width=2)
        d.line([cx-7, fy+3, cx-7, fy+9], fill=INK, width=2)
    # opposed thumb on inner side
    tx = cx - s*20
    d.polygon([(tx, cy-16), (tx - s*11, cy-2), (tx - s*9, cy+16), (tx, cy+20)],
              fill=GLOVE_L, outline=INK)
    d.line([(tx - s*9, cy-4), (tx - s*8, cy+12)], fill=GLOVE_H, width=2)
    # knuckle sheen outer edge
    d.line([cx + s*20, cy-18, cx + s*20, cy+24], fill=GLOVE_H, width=2)

# ---------- halo: gold -> crimson ----------
halo = load_layer("halo")
px = halo.load()
for y in range(halo.height):
    for x in range(halo.width):
        r, g, b, a = px[x, y]
        if a > 16:
            lum = (r + g + b) / 3
            idx = 0 if lum < 90 else 1 if lum < 150 else 2 if lum < 205 else 3
            px[x, y] = CRIM[idx][:3] + (a,)

# ---------- scarf: true cloth wrap + front flap + tail ----------
scarf = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
d = ImageDraw.Draw(scarf)

def band(pts, base, hi, sh):
    d.polygon(pts, fill=base, outline=INK)
    # top highlight following first edge, bottom shade following last edge
    d.line(pts[:3], fill=hi, width=4)
    d.line(pts[2:], fill=sh, width=5)

# side returns (wrap goes around the neck, darker at sides)
d.polygon([(204,156),(220,148),(218,214),(200,208),(196,182)], fill=PUR_SH, outline=INK)
d.polygon([(320,156),(304,148),(306,214),(324,208),(328,182)], fill=PUR_SH, outline=INK)
# three stacked wrap bands, each offset, V dip on the lowest
band([(216,148),(240,141),(262,139),(286,141),(308,148),(316,164),(290,173),(262,176),(234,173),(208,164)], PUR_SH, PUR_M, PUR_D)
band([(210,164),(238,157),(262,156),(288,157),(314,164),(320,186),(292,195),(262,198),(232,195),(204,186)], PUR_M, PUR_H, PUR_SH)
band([(206,186),(236,179),(262,178),(290,179),(318,186),(314,210),(288,220),(262,230),(236,220),(210,210)], PUR_SH, PUR_M, PUR_D)
# cloth folds on wrap: short curved creases + highlights
for fx, fy in [(226,152),(248,148),(284,148),(302,154),(220,172),(242,168),
               (286,168),(304,174),(230,196),(294,196)]:
    d.line([(fx, fy), (fx-3, fy+13)], fill=PUR_D, width=3)
    d.line([(fx+5, fy+1), (fx+2, fy+12)], fill=PUR_H, width=2)
# diagonal flap over tail root (cloth crossing)
d.polygon([(292,188),(330,200),(326,226),(290,216)], fill=PUR_M, outline=INK)
d.line([(296,194),(326,204)], fill=PUR_H, width=3)
d.line([(294,210),(324,220)], fill=PUR_SH, width=3)

# front hanging flap (short end of the scarf, left of chest)
flap = [(224,216),(258,224),(252,284),(240,302),(228,282),(222,244)]
d.polygon(flap, fill=PUR_SH, outline=INK)
d.line([(233,224),(232,284)], fill=PUR_D, width=3)
d.line([(246,227),(244,286)], fill=PUR_M, width=2)
d.line([(225,256),(252,261)], fill=PUR_D, width=3)
d.polygon([(228,282),(240,302),(234,282)], fill=PUR_D)  # fold shadow at tip

# tail: S-bend centreline, accelerating taper, split pointed tip
centre = [(322,206),(348,250),(362,320),(358,395),(348,462),(344,510)]
widths = [30, 28, 25, 21, 16, 11]
left, right = [], []
for i, ((x, y), w) in enumerate(zip(centre, widths)):
    x0, y0 = centre[max(0, i-1)]; x1, y1 = centre[min(len(centre)-1, i+1)]
    dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy) or 1
    nx, ny = -dy/L, dx/L
    left.append((x + nx*w/2, y + ny*w/2)); right.append((x - nx*w/2, y - ny*w/2))
tip = centre[-1]
tail = left + [(tip[0]-3, tip[1]+26), (tip[0]+4, tip[1]+10), (tip[0]+11, tip[1]+24)] + right[::-1]
d.polygon(tail, fill=PUR_SH, outline=INK)
d.ellipse([306,190,340,224], fill=PUR_SH)
d.arc([306,190,340,224], start=300, end=140, fill=PUR_M, width=3)
# longitudinal fold stripes following the bend
for off, col, wd in [(-0.28, PUR_D, 3), (0.05, PUR_M, 3), (0.32, PUR_D, 3)]:
    pts = []
    for i, ((x, y), w) in enumerate(zip(centre, widths)):
        x0, y0 = centre[max(0, i-1)]; x1, y1 = centre[min(len(centre)-1, i+1)]
        dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy) or 1
        pts.append((x + (-dy/L)*w*off, y + (dx/L)*w*off))
    d.line(pts, fill=col, width=wd)
# diagonal bend creases
for (x, y), w in zip(centre[1:-1], widths[1:-1]):
    d.line([(x-w/2+4, y-6), (x+w/2-4, y+8)], fill=PUR_D, width=2)

# ---------- weapon: dual crystal daggers, reverse grip, held ----------
weapon = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
d = ImageDraw.Draw(weapon)
for side, (cx, cy) in FISTS.items():
    s = -1 if side == "L" else 1
    dirx, diry = s*0.46, 0.89            # blade axis: down-and-out
    perpx, perpy = -diry, dirx
    def P(along, across):
        return (cx + dirx*along + perpx*across, cy + diry*along + perpy*across)
    # pommel crystal + gold collar + visible grip above fist (fist wraps the rest)
    d.polygon([P(-58,0), P(-46,-9), P(-34,0), P(-46,9)], fill=CRYS_W, outline=CRYS_E)
    d.polygon([P(-58,0), P(-46,-9), P(-46,9)], fill=CRYS_M)
    d.polygon([P(-34,-8), P(-27,-8), P(-27,8), P(-34,8)], fill=GOLD, outline=INK)
    d.polygon([P(-27,-7), P(-16,-7), P(-16,7), P(-27,7)], fill=GLOVE, outline=INK)
    d.line([P(-24,-6), P(-19,6)], fill=GLOVE_H, width=2)
    # guard below fist: small gold wings
    d.polygon([P(30,-24), P(38,-6), P(38,6), P(30,24), P(24,10), P(24,-10)],
              fill=GOLD, outline=INK)
    d.line([P(33,-18), P(33,18)], fill=GOLD_H, width=2)
    # crystal blade: faceted, white, pointed
    base, tip_along = 38, 196
    blade = [P(base,-15), P(96,-12), P(150,-7), P(tip_along,0),
             P(150,7), P(96,12), P(base,15)]
    d.polygon(blade, fill=CRYS_M, outline=CRYS_E)
    # bright facet (outer half) + centre ridge + inner facet line
    d.polygon([P(base,-15), P(96,-12), P(150,-7), P(tip_along,0), P(base,0)], fill=CRYS_W)
    d.line([P(base,0), P(tip_along-6,0)], fill=CRYS_W, width=3)
    d.line([P(70,9), P(150,5)], fill=CRYS_D, width=2)
    d.line([P(70,-9), P(150,-5)], fill=CRYS_D, width=2)
    # crystal shoulder notch glints
    d.line([P(52,-13), P(64,-4)], fill=CRYS_W, width=3)
    d.line([P(52,13), P(64,4)], fill=CRYS_D, width=3)

hd = ImageDraw.Draw(halo)
hd.ellipse([203, 23, 322, 64], outline=CRIM[2], width=3)
hd.arc([203, 23, 322, 64], start=180, end=350, fill=CRIM[3], width=3)

core = Image.new("RGBA", (512, 768), (0, 0, 0, 0))     # front: NO core (back-only spine core)
effects = Image.new("RGBA", (512, 768), (0, 0, 0, 0))  # no floating crystals in idle

layers = {"body": body, "core": core, "scarf": scarf,
          "halo": halo, "weapon": weapon, "effects": effects}
ORDER = ["body", "core", "scarf", "halo", "weapon", "effects"]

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
            if a < 110:
                px[x, y] = (0, 0, 0, 0)
            else:
                px[x, y] = snap((r, g, b)) + (255,)
    return small

os.makedirs(os.path.join(HERE, "layers"), exist_ok=True)
comp = composite(layers)
comp.save(os.path.join(HERE, "elyra_idle_s_keyframe_512x768.png"))
cell_layers = {n: to_cell(layers[n]) for n in ORDER}
cell = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
for n in ORDER:
    cell.alpha_composite(cell_layers[n])
cell.save(os.path.join(HERE, "elyra_idle_s_keyframe_256x384.png"))
for n in ORDER:
    layers[n].save(os.path.join(HERE, "layers", f"elyra_idle_s_keyframe_{n}_512x768.png"))
    cell_layers[n].save(os.path.join(HERE, "layers", f"elyra_idle_s_keyframe_{n}_256x384.png"))

# ---------- previews at cell size ----------
def on_bg(sprite, bg):
    out = bg.copy(); out.alpha_composite(sprite); return out
dark = on_bg(cell, Image.new("RGBA", (256, 384), (18, 18, 28, 255)))
light = on_bg(cell, Image.new("RGBA", (256, 384), (233, 230, 224, 255)))
town_src = Image.open(os.path.join(HERE, "..", "..", "..", "art", "briarford_town_plaza.png")).convert("RGBA")
tw, th = town_src.size; scale = max(256/tw, 384/th)
town_bg = town_src.resize((int(tw*scale)+1, int(th*scale)+1), Image.LANCZOS).crop((0, 0, 256, 384))
# ground shadow ellipse so feet sit in the town
sh = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse([78, 356, 178, 374], fill=(0, 0, 0, 110))
town = on_bg(cell, on_bg(sh, town_bg))
dark.save(os.path.join(HERE, "preview_dark_256x384.png"))
light.save(os.path.join(HERE, "preview_light_256x384.png"))
town.save(os.path.join(HERE, "preview_town_256x384.png"))
sheet = Image.new("RGBA", (256*3, 384), (0, 0, 0, 255))
for i, p in enumerate((dark, light, town)):
    sheet.paste(p, (256*i, 0))
sheet.save(os.path.join(HERE, "preview_dark_light_town_cell.png"))
# layers sheet (master, on dark)
ls = Image.new("RGBA", (512*3, 768*2), (18, 18, 28, 255))
for i, n in enumerate(ORDER):
    ls.alpha_composite(layers[n], (512*(i % 3), 768*(i // 3)))
ls.resize((1024, 1024), Image.LANCZOS).save(os.path.join(HERE, "preview_layers_dark.png"))
# before/after vs cycle30 (cell size, dark)
before = Image.open(os.path.join(HERE, "..", "elyra-cycle30-a", "idle", "s",
                                 "elyra_idle_s_f0_256x384.png")).convert("RGBA")
ba = Image.new("RGBA", (512, 384), (18, 18, 28, 255))
ba.alpha_composite(before, (0, 0)); ba.alpha_composite(cell, (256, 0))
ba.save(os.path.join(HERE, "preview_before_cycle30_after_cycle31_dark.png"))

# ---------- checks + manifest ----------
def purple_frac(img):
    px = img.load(); op = pur = 0
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if a > 128:
                op += 1
                if r > 50 and b > r + 10 and b > g + 30 and r > g:
                    pur += 1
    return round(pur / max(1, op), 4), op

checks = {
    "composite_bbox": comp.getchannel("A").getbbox(),
    "purple_frac_master": purple_frac(comp)[0],
    "opaque_px_master": purple_frac(comp)[1],
    "core_px": sum(1 for p in core.getdata() if p[3] > 0),
    "effects_px": sum(1 for p in effects.getdata() if p[3] > 0),
    "weapon_px": sum(1 for p in weapon.getdata() if p[3] > 128),
    "scarf_px": sum(1 for p in scarf.getdata() if p[3] > 128),
    "recomposite_exact_master": composite(layers).tobytes() == comp.tobytes(),
}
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
print(json.dumps(checks, indent=2))
print("files:", len(manifest))
