#!/usr/bin/env python3
"""Cycle7 shard-weapon art frames (CANDIDATE, not final).
Pure 2D authored polygons, 256 PPU, binary alpha, exact palette, no AA.
Canvas 640x896 shard layer; Elyra 512x768 cell maps at offset (+64,+64),
foot pivot (320,832) layer = (256,768) cell. Face/core keep-clear box
x270-370 y170-330 (layer coords). Pool: 12 shards 4L/5M/3S, same physical
size class in every frame: L 92x32, M 65x26, S 44x20 (ratio 1:.71:.48).
Angles snapped to 22.5-degree steps per Cycle6 spec.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 640, 896
SIZES = {"L": (92, 36), "M": (65, 30), "S": (44, 22)}
SEL = (42, 33, 53, 255)        # #2A2135 selout
WHITE = (255, 255, 255, 255)
HI = (244, 242, 250, 255)      # #F4F2FA
MID = (216, 211, 230, 255)     # #D8D3E6
RIDGE = (169, 163, 192, 255)   # #A9A3C0
GOLD = (232, 200, 122, 255)    # radiance rim, dual only
INDIGO = (59, 46, 90, 255)     # void edge, scythe only

def vec(deg):
    r = math.radians(deg)
    return (math.cos(r), math.sin(r))

def chain(ids_sizes, base, deg, gap=14):
    """Placements root->tip along deg; base = root shard centre."""
    out, x, y = [], base[0], base[1]
    dx, dy = vec(deg)
    prev = None
    for sid, sz in ids_sizes:
        if prev is not None:
            step = (SIZES[prev][0] + SIZES[sz][0]) / 2 + gap
            x += dx * step; y += dy * step
        out.append((sid, sz, x, y, deg))
        prev = sz
    return out

def P(sid, sz, x, y, deg):
    return (sid, sz, float(x), float(y), float(deg))

def dual_idle():
    left = chain([("L1","L"),("M1","M"),("M2","M"),("S1","S")], (270, 570), -135)
    right = chain([("L2","L"),("M3","M"),("M4","M"),("S2","S")], (370, 570), -45)
    orbit = [P("L3","L",150,184,-135), P("L4","L",490,184,-45),
             P("M5","M",320,128,0), P("S3","S",120,700,45)]
    return [("weapon", p) for p in left+right] + [("orbit", p) for p in orbit]

def dual_assemble():
    # Morph assemble phase: blades swung 22.5deg wider + pushed out,
    # orbit ring pulled in -- visibly converging on dual_idle.
    left = chain([("L1","L"),("M1","M"),("M2","M"),("S1","S")], (255, 660), -157.5, gap=12)
    right = chain([("L2","L"),("M3","M"),("M4","M"),("S2","S")], (385, 660), -22.5, gap=12)
    orbit = [P("L3","L",180,300,-112.5), P("L4","L",460,300,-67.5),
             P("M5","M",320,140,0), P("S3","S",320,770,0)]
    return [("weapon", p) for p in left+right] + [("orbit", p) for p in orbit]

def dual_combat():
    left = chain([("L1","L"),("M1","M"),("M2","M"),("S1","S")], (380, 400), -157.5)
    right = chain([("L2","L"),("M3","M"),("M4","M"),("S2","S")], (260, 560), -22.5)
    orbit = [P("L3","L",150,150,-135), P("L4","L",490,150,-45),
             P("M5","M",320,110,0), P("S3","S",500,700,45)]
    return [("weapon", p) for p in left+right] + [("orbit", p) for p in orbit]

def sword_idle():
    blade = chain([("L1","L"),("L2","L"),("L3","L"),("M1","M"),("M2","M"),
                   ("M3","M"),("S1","S")], (210, 700), -90)
    guard = [P("M4","M",118,720,180), P("S2","S",292,720,0)]
    orbit = [P("L4","L",470,214,-45), P("M5","M",510,420,-90),
             P("S3","S",460,620,45)]
    return [("weapon", p) for p in blade+guard] + [("orbit", p) for p in orbit]

def scythe_idle():
    # Crescent: centres on arc r205 about (330,480), tangent-oriented,
    # gapped (deviation from Cycle6 overlap exception: task requires
    # freeze-countable 12 with visible gaps; see README).
    cres, ids = [], [("L1","L"),("L2","L"),("L3","L"),("M1","M"),("M2","M"),("S1","S")]
    for (sid, sz), a in zip(ids, [180, 147, 114, 81, 48, 15]):
        r = math.radians(a)
        x, y = 410 + 190*math.cos(r), 545 - 190*math.sin(r)
        deg = round(math.degrees(math.atan2(math.cos(r), math.sin(r))) / 22.5) * 22.5
        cres.append(P(sid, sz, x, y, deg))
    shaft = chain([("M3","M"),("M4","M"),("S2","S"),("S3","S")], (215, 632), 112.5, gap=12)
    orbit = [P("L4","L",540,770,45), P("M5","M",140,150,-135)]
    return [("weapon", p) for p in cres+shaft] + [("orbit", p) for p in orbit]

FRAMES = {
    "dual_idle":     ("dual",   dual_idle,     "gold"),
    "dual_assemble": ("dual",   dual_assemble, "gold"),
    "dual_combat":   ("dual",   dual_combat,   "gold"),
    "sword_idle":    ("sword",  sword_idle,    None),
    "scythe_idle":   ("scythe", scythe_idle,   "indigo"),
}

def shard_points(sid, sz, cx, cy, deg):
    L, Wd = SIZES[sz]
    # deterministic hand-cut irregularity (+-2px), same per shard id
    j = (sum(ord(c) for c in sid) % 5) - 2
    local = [(L/2, 0), (-L*0.15, -Wd/2 + j), (-L/2, -Wd*0.32),
             (-L/2 + 9, 0), (-L*0.15, Wd/2 - j), (-L/2, Wd*0.32)]
    # order: tip, upper-wide, upper-root, notch, lower-wide... fix ring order
    local = [(L/2, 0), (-L*0.15, -Wd/2 + j), (-L/2, -Wd*0.32),
             (-L/2 + 9, 0), (-L/2, Wd*0.32), (-L*0.15, Wd/2 - j)]
    dx, dy = vec(deg); px, py = -dy, dx
    return [(cx + dx*lx + px*ly, cy + dy*lx + py*ly) for lx, ly in local]

def draw_shard(img, sid, sz, cx, cy, deg, edge):
    d = ImageDraw.Draw(img)
    pts = shard_points(sid, sz, cx, cy, deg)
    tip, uw, ur, notch, lr, lw = pts
    d.polygon(pts, fill=MID)
    d.polygon([tip, uw, ur, notch], fill=WHITE)   # lit facet
    d.polygon([tip, notch, lr, lw], fill=HI)      # shade facet (light)
    d.line([notch, tip], fill=RIDGE, width=2)     # centre ridge
    d.line(pts + [pts[0]], fill=SEL, width=3, joint="curve")  # selout
    if edge == "gold":
        d.line([uw, tip], fill=GOLD, width=2)
    elif edge == "indigo":
        d.line([lw, tip], fill=INDIGO, width=2)

def main():
    manifest = {"status": "candidate_not_final", "ppu": 256, "pure_2d": True,
                "canvas": [W, H], "elyra_cell_offset": [64, 64],
                "foot_pivot_layer": [320, 832],
                "face_core_keep_clear": [270, 170, 370, 330],
                "pool": {"L": 4, "M": 5, "S": 3},
                "size_px": {k: list(v) for k, v in SIZES.items()},
                "frames": {}}
    imgs = {}
    for name, (form, fn, edge) in FRAMES.items():
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        placements = fn()
        for role, (sid, sz, x, y, deg) in placements:
            draw_shard(img, sid, sz, x, y, deg, edge)
        path = os.path.join(HERE, "frames", name + ".png")
        img.save(path)
        imgs[name] = img
        manifest["frames"][name] = {
            "form": form, "file": "frames/" + name + ".png", "edge": edge,
            "placements": [{"id": sid, "size": sz, "role": role,
                            "cx": round(x, 1), "cy": round(y, 1), "deg": deg}
                           for role, (sid, sz, x, y, deg) in placements]}
        print("wrote", path)
    # contact sheet: white row + dark row, labels, keep-clear guide
    names = list(FRAMES)
    scale = 0.5
    cw, ch, lab = int(W*scale), int(H*scale), 34
    sheet = Image.new("RGB", (cw*len(names), (ch+lab)*2), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    except Exception:
        font = ImageFont.load_default()
    for row, bg in enumerate([(255,255,255), (24,20,34)]):
        for i, name in enumerate(names):
            x0, y0 = i*cw, row*(ch+lab)
            d.rectangle([x0, y0, x0+cw-1, y0+ch+lab-1], fill=bg)
            small = imgs[name].resize((cw, ch), Image.NEAREST)
            sheet.paste(small, (x0, y0+lab), small)
            d.rectangle([x0+135, y0+lab+85, x0+185, y0+lab+165],
                        outline=(200, 60, 60), width=2)
            tc = (20,20,20) if row == 0 else (240,240,240)
            d.text((x0+10, y0+6), f"{name}  12 shards", fill=tc, font=font)
    sheet.save(os.path.join(HERE, "contact-sheet.png"))
    print("wrote contact-sheet.png", sheet.size)
    with open(os.path.join(HERE, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)

if __name__ == "__main__":
    main()
