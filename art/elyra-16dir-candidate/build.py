#!/usr/bin/env python3
"""Elyra 16-dir candidate builder. Reuses liked 8-dir authored art
(~/workspace/your_files/elyra-hd2d-8dir/parts) as the 8 authored facings;
8 intermediate facings are part-parallax derivations (NOT new paintings).
Writes only inside this directory."""
from PIL import Image, ImageDraw, ImageFilter
import json, math, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser("~/workspace/your_files/elyra-hd2d-8dir/parts")
W, H = 640, 1024
PIVOT = (320, 1014)  # feet-centre baseline pivot, every cell

DIRS = [  # name, angle deg clockwise from S (toward E), source, derivation
    ("s",   0.0,   "authored", None),
    ("sse", 22.5,  "derived",  ("s",  dict(fx=0.94, head=14,  torso=7,  cloak=-10))),
    ("se",  45.0,  "authored", None),
    ("ese", 67.5,  "derived",  ("e",  dict(fx=1.08, head=-6,  torso=-3, cloak=8))),
    ("e",   90.0,  "authored", None),
    ("ene", 112.5, "derived",  ("e",  dict(fx=1.06, head=6,   torso=2,  cloak=-12))),
    ("ne",  135.0, "authored", None),
    ("nne", 157.5, "derived",  ("ne", dict(fx=1.05, head=-8,  torso=-4, cloak=6))),
    ("n",   180.0, "authored", None),
    ("nnw", 202.5, "derived",  ("nw", dict(fx=1.05, head=8,   torso=4,  cloak=-6))),
    ("nw",  225.0, "authored", None),
    ("wnw", 247.5, "derived",  ("w",  dict(fx=1.06, head=-6,  torso=-2, cloak=12))),
    ("w",   270.0, "authored", None),
    ("wsw", 292.5, "derived",  ("w",  dict(fx=1.08, head=6,   torso=3,  cloak=-8))),
    ("sw",  315.0, "authored", None),
    ("ssw", 337.5, "derived",  ("s",  dict(fx=0.94, head=-14, torso=-7, cloak=10))),
]
AUTHORED = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]

def load_src(d, p="full"):
    return Image.open(f"{SRC}/elyra_{d}_{p}.png").convert("RGBA")

def squash(im, fx, cx=320):
    w = max(1, int(round(W * fx)))
    r = im.resize((w, H), Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(r, (int(round(cx - w / 2)), 0))
    return out

def shift(im, dx, dy=0):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(im, (int(dx), int(dy)))
    return out

def normalize(im):
    """Align alpha bbox bottom to pivot baseline; keep x as authored."""
    bb = im.getchannel("A").getbbox()
    if bb:
        im = shift(im, 0, PIVOT[1] - bb[3])
    return im

def derive(src_dir, fx, head, torso, cloak):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for part, dx in [("cloak", cloak), ("leg_l", 0), ("leg_r", 0),
                     ("torso", torso), ("head", head)]:
        out.alpha_composite(shift(squash(load_src(src_dir, part), fx), dx))
    return normalize(out)

# ---- rig part masks (feathered, overlapping; no painted-under joints) ----
PART_RECTS = {
    "cloak": [(0, 200, 205, H), (435, 200, W, H), (0, 820, W, H)],
    "leg_l": [(105, 535, 328, H)],
    "leg_r": [(312, 535, 535, H)],
    "arm_l": [(85, 235, 235, 650)],
    "arm_r": [(405, 235, 555, 650)],
    "torso": [(180, 210, 460, 645)],
    "scarf": [(165, 180, 475, 335)],
    "head":  [(145, 0, 495, 290)],
}
PART_ORDER = ["cloak", "leg_l", "leg_r", "arm_l", "arm_r", "torso", "scarf", "head"]
PART_PIVOTS = {  # joint pivots in cell coords, for Skeleton2D/Bone2D setup
    "cloak": [320, 260], "leg_l": [222, 560], "leg_r": [418, 560],
    "arm_l": [205, 300], "arm_r": [435, 300], "torso": [320, 610],
    "scarf": [320, 250], "head": [320, 275],
}
_masks = {}
def part_mask(name):
    if name not in _masks:
        m = Image.new("L", (W, H), 0)
        dr = ImageDraw.Draw(m)
        for r in PART_RECTS[name]:
            dr.rectangle(r, fill=255)
        _masks[name] = m.filter(ImageFilter.GaussianBlur(3))
    return _masks[name]

def slice_parts(full):
    import numpy as np
    a = np.array(full)
    parts = {}
    for name in PART_ORDER:
        m = np.array(part_mask(name))
        p = a.copy()
        p[:, :, 3] = np.minimum(a[:, :, 3], m)
        parts[name] = Image.fromarray(p)
    return parts

def recompose(parts, transforms=None):
    """transforms: part -> (angle_deg, dx, dy) rotated about part pivot."""
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for name in PART_ORDER:
        im = parts[name]
        if transforms and name in transforms:
            ang, dx, dy = transforms[name]
            if ang:
                im = im.rotate(ang, resample=Image.BICUBIC,
                               center=tuple(PART_PIVOTS[name]))
            if dx or dy:
                im = shift(im, dx, dy)
        out.alpha_composite(im)
    return out

# ---- white crystal shards (authored faceted sprites, separate 2D layer) ----
def make_shard(w=128, h=192, variant=0):
    SS = 4
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    cx = w * SS // 2
    tip = (cx + (variant - 1) * 6 * SS, 4 * SS)
    bot = (cx - (variant - 1) * 4 * SS, (h - 4) * SS)
    left = (6 * SS, int(h * 0.42) * SS)
    right = ((w - 6) * SS, int(h * 0.36) * SS)
    mid_l = (int(w * 0.34) * SS, int(h * 0.52) * SS)
    mid_r = (int(w * 0.66) * SS, int(h * 0.46) * SS)
    centre = (cx, int(h * 0.50) * SS)
    facets = [
        ([tip, left, mid_l], (196, 205, 232, 255)),
        ([tip, mid_l, centre], (238, 242, 252, 255)),
        ([tip, centre, mid_r], (255, 255, 255, 255)),
        ([tip, mid_r, right], (214, 222, 242, 255)),
        ([left, bot, mid_l], (168, 178, 212, 255)),
        ([mid_l, bot, centre], (222, 228, 246, 255)),
        ([centre, bot, mid_r], (244, 247, 255, 255)),
        ([mid_r, bot, right], (186, 196, 226, 255)),
    ]
    for poly, col in facets:
        dr.polygon(poly, fill=col)
    outline = [tip, right, bot, left]
    dr.line(outline + [tip], fill=(70, 76, 110, 255), width=3 * SS)
    dr.line([tip, centre, bot], fill=(150, 160, 200, 200), width=2 * SS)
    return im.resize((w, h), Image.LANCZOS)

def place_shard(canvas, shard, cx, cy, scale, angle):
    s = shard.resize((max(4, int(shard.width * scale)),
                      max(4, int(shard.height * scale))), Image.LANCZOS)
    s = s.rotate(angle, resample=Image.BICUBIC, expand=True)
    canvas.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

def main():
    for d in ["poses", "parts", "crystals", "clips", "source"]:
        os.makedirs(f"{ROOT}/{d}", exist_ok=True)
    poses, all_parts, manifest_dirs = {}, {}, []
    for name, angle, kind, deriv in DIRS:
        if kind == "authored":
            full = normalize(load_src(name))
            src_note = f"authored 8-dir sheet facing {name.upper()} (reused, not duplicated in source dir)"
        else:
            src_dir, kw = deriv
            full = derive(src_dir, **kw)
            src_note = (f"derived from authored {src_dir.upper()} by part parallax "
                        f"fx={kw['fx']} head_dx={kw['head']} torso_dx={kw['torso']} cloak_dx={kw['cloak']}")
        poses[name] = full
        full.save(f"{ROOT}/poses/elyra_{name}_full.png")
        parts = slice_parts(full)
        all_parts[name] = parts
        for pname, pim in parts.items():
            pim.save(f"{ROOT}/parts/elyra_{name}_{pname}.png")
        bb = full.getchannel("A").getbbox()
        manifest_dirs.append({
            "dir": name, "angle_deg_from_s_clockwise": angle, "kind": kind,
            "source": src_note, "pose": f"poses/elyra_{name}_full.png",
            "parts": {p: f"parts/elyra_{name}_{p}.png" for p in PART_ORDER},
            "bbox": list(bb), "pivot": list(PIVOT),
        })
        print(name, kind, bb)

    # ---- atlas: 16 poses, 8x2, half-scale cells 320x512, 4px extrude pad ----
    cw, ch, pad = 320, 512, 4
    atlas = Image.new("RGBA", (8 * cw, 2 * ch), (0, 0, 0, 0))
    for i, (name, *_rest) in enumerate(DIRS):
        cell = poses[name].resize((cw, ch), Image.LANCZOS)
        x, y = (i % 8) * cw, (i // 8) * ch
        atlas.alpha_composite(cell, (x, y))
        manifest_dirs[i]["atlas_rect"] = [x, y, cw, ch]
        manifest_dirs[i]["atlas_pivot"] = [x + cw // 2, y + int(PIVOT[1] * ch / H)]
    atlas.save(f"{ROOT}/elyra_16dir_atlas.png")
    # full-res sheet 4x4
    sheet = Image.new("RGBA", (4 * W, 4 * H), (0, 0, 0, 0))
    for i, (name, *_r) in enumerate(DIRS):
        sheet.alpha_composite(poses[name], ((i % 4) * W, (i // 4) * H))
    sheet.save(f"{ROOT}/elyra_16dir_sheet_alpha.png")

    # ---- crystals: 3 shard variants, 12-shard orbit front/back layers ----
    shards = [make_shard(128, 192, v) for v in range(3)]
    for v, s in enumerate(shards):
        s.save(f"{ROOT}/crystals/crystal_shard_white_v{v}.png")
    orbit = []
    back = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    front = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for i in range(12):
        t = i / 12 * 2 * math.pi
        x = 320 + 235 * math.cos(t)
        y = 470 + 330 * math.sin(t)
        depth = math.sin(t)  # +1 front-bottom, -1 back-top
        scale = 0.34 + 0.16 * (depth + 1) / 2
        ang = -math.degrees(t) * 0.35
        layer = front if depth > -0.15 else back
        place_shard(layer, shards[i % 3], x, y, scale, ang)
        orbit.append({"index": i, "x": round(x, 1), "y": round(y, 1),
                      "scale": round(scale, 3), "angle_deg": round(ang, 1),
                      "layer": "front" if layer is front else "back",
                      "variant": i % 3})
    back.save(f"{ROOT}/crystals/crystal_orbit_back_12.png")
    front.save(f"{ROOT}/crystals/crystal_orbit_front_12.png")

    # assembled shard weapon forms (shard-only transparent layers)
    forms = {}
    # sword: 7 shards along a diagonal blade + 2 guard + 3 grip
    sword = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sword_layout = []
    for i in range(7):
        x, y = 430 + i * 26, 575 - i * 52
        place_shard(sword, shards[i % 3], x, y, 0.62 - i * 0.045, -26)
        sword_layout.append([x, y])
    for i, (x, y) in enumerate([(408, 600), (452, 596), (420, 632), (414, 668), (408, 704)]):
        place_shard(sword, shards[i % 3], x, y, 0.34, 64 if i < 2 else 8)
        sword_layout.append([x, y])
    sword.save(f"{ROOT}/crystals/form_sword_shards.png"); forms["sword"] = sword_layout
    # dual blades: 5 shards per hand, angled down-out
    dual = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dual_layout = []
    for side, (hx, hy, sgn) in enumerate([(205, 585, -1), (440, 585, 1)]):
        for i in range(5):
            x, y = hx + sgn * i * 24, hy + 34 + i * 40
            place_shard(dual, shards[(i + side) % 3], x, y, 0.5 - i * 0.04, sgn * 32)
            dual_layout.append([x, y])
        place_shard(dual, shards[side % 3], hx, hy + 6, 0.3, sgn * 80)
        dual_layout.append([hx, hy + 6])
    dual.save(f"{ROOT}/crystals/form_dual_shards.png"); forms["dual"] = dual_layout
    # scythe: grip line of 6 + curved blade arc of 6
    scythe = Image.new("RGBA", (W, H), (0, 0, 0, 0)); scythe_layout = []
    for i in range(6):
        x, y = 452 - i * 13, 700 - i * 62
        place_shard(scythe, shards[i % 3], x, y, 0.36, 12)
        scythe_layout.append([x, y])
    for i in range(6):
        t = i / 5
        x = 387 + 205 * math.sin(t * 1.85)
        y = 392 - 118 * math.sin(t * 1.25) + 60 * t * t
        place_shard(scythe, shards[(i + 1) % 3], x, y, 0.58 - i * 0.05, -58 - i * 17)
        scythe_layout.append([round(x), round(y)])
    scythe.save(f"{ROOT}/crystals/form_scythe_shards.png"); forms["scythe"] = scythe_layout

    # ---- clips: idle 2f + walk 4f strips per dir (half-scale cells) ----
    clip_meta = {}
    for name, angle, kind, _d in DIRS:
        parts = all_parts[name]
        idle_frames = [recompose(parts),
                       recompose(parts, {"head": (0, 0, 3), "torso": (0, 0, 2),
                                         "cloak": (1.2, 0, 0), "scarf": (0, 0, 2)})]
        walk_frames = []
        for f, (swing, bob, sway) in enumerate([(7, 0, -2), (0, -7, 0), (-7, 0, 2), (0, -7, 0)]):
            fr = recompose(parts, {"leg_l": (swing, 0, 0), "leg_r": (-swing, 0, 0),
                                   "cloak": (sway, 0, 0), "head": (-sway * 0.5, 0, bob),
                                   "torso": (0, 0, bob), "scarf": (sway * 0.6, 0, bob)})
            walk_frames.append(shift(fr, 0, bob // 2))
        for label, frames in [("idle", idle_frames), ("walk", walk_frames)]:
            strip = Image.new("RGBA", (len(frames) * cw, ch), (0, 0, 0, 0))
            for i, fr in enumerate(frames):
                strip.alpha_composite(fr.resize((cw, ch), Image.LANCZOS), (i * cw, 0))
            strip.save(f"{ROOT}/clips/elyra_{name}_{label}_strip.png")
        clip_meta[name] = {"idle": "clips/elyra_%s_idle_strip.png" % name,
                           "walk": "clips/elyra_%s_walk_strip.png" % name}
    # dash contact pose per dir: lean toward facing + cloak flare + squash
    dash_meta = {}
    for name, angle, kind, _d in DIRS:
        rad = math.radians(angle)
        lean = 9 * math.sin(rad)          # screen-x lean
        fwd = math.cos(rad)               # +1 toward camera (S), -1 away (N)
        parts = all_parts[name]
        body = recompose(parts, {"cloak": (-lean * 1.4, -lean * 2.2, 6),
                                 "head": (lean * 0.5, lean * 1.6, 4),
                                 "torso": (lean * 0.4, lean * 1.2, 3),
                                 "leg_l": (10, -6, 0), "leg_r": (-12, 6, -14),
                                 "arm_l": (-14, 0, 0), "arm_r": (14, 0, 0)})
        scale = 1.0 + 0.035 * fwd
        body = body.resize((int(W * scale), int(H * 0.965)), Image.LANCZOS)
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        canvas.alpha_composite(body, ((W - body.width) // 2, H - body.height - 10))
        canvas.save(f"{ROOT}/poses/elyra_{name}_dash.png")
        dash_meta[name] = f"poses/elyra_{name}_dash.png"

    # ---- combat contact poses (SE hero iso dir + S), body twist + shard form ----
    combat = {}
    for base_dir in ["se", "s"]:
        parts = all_parts[base_dir]
        for form, twist in [("dual", -6), ("sword", 7), ("scythe", -9)]:
            body = recompose(parts, {"torso": (twist, 0, 0), "head": (-twist * 0.6, 0, 0),
                                     "cloak": (-twist * 1.6, -twist * 2, 4),
                                     "arm_r": (twist * 2.2, 0, 0), "arm_l": (-twist * 1.8, 0, 0),
                                     "leg_l": (6, 0, 0), "leg_r": (-8, 0, -10)})
            form_im = Image.open(f"{ROOT}/crystals/form_{form}_shards.png")
            out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            out.alpha_composite(back.resize((W, H)))  # orbit shards behind (subset read)
            # contact pose: form shards replace orbit; keep only 2-3 loose shards
            out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            loose = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            for i, (x, y) in enumerate([(120, 300), (150, 640), (540, 250)]):
                place_shard(loose, shards[i % 3], x, y, 0.36, -18 + i * 14)
            out.alpha_composite(loose)
            out.alpha_composite(body)
            out.alpha_composite(form_im)
            out.save(f"{ROOT}/poses/elyra_{base_dir}_{form}_contact.png")
            combat[f"{base_dir}_{form}"] = f"poses/elyra_{base_dir}_{form}_contact.png"

    # ---- contact sheets ----
    def contact(items, cols, cell_w=320, cell_h=512, label_h=26, path="contact.png",
                bg=(15, 13, 24), extras=None):
        rows = math.ceil(len(items) / cols)
        sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), bg)
        dr = ImageDraw.Draw(sheet)
        for i, (label, im) in enumerate(items):
            x, y = (i % cols) * cell_w, (i // cols) * (cell_h + label_h)
            dr.text((x + 10, y + 7), label, fill=(255, 222, 160))
            thumb = im.resize((cell_w, cell_h), Image.LANCZOS)
            sheet.paste(thumb, (x, y + label_h), thumb)
        sheet.save(f"{ROOT}/{path}")
        return path
    contact([(f"{n.upper()} {a:g}deg {k}", poses[n]) for n, a, k, _ in DIRS],
            8, path="elyra_16dir_contact_sheet.png")
    hero = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hero.alpha_composite(back); hero.alpha_composite(poses["se"]); hero.alpha_composite(front)
    hero.save(f"{ROOT}/poses/elyra_se_with_12_crystals.png")
    action_items = [("SE + 12 white shards (2D layer)", hero)]
    for form in ["dual", "sword", "scythe"]:
        action_items.append((f"SE {form} contact",
                             Image.open(f"{ROOT}/poses/elyra_se_{form}_contact.png")))
    for dname in ["s", "se", "e", "n"]:
        action_items.append((f"{dname.upper()} dash",
                             Image.open(f"{ROOT}/poses/elyra_{dname}_dash.png")))
    contact(action_items, 4, path="elyra_action_contact_sheet.png")

    manifest = {
        "asset": "elyra_16dir_candidate", "status": "candidate",
        "cell": [W, H], "pivot_feet_centre": list(PIVOT),
        "atlas": "elyra_16dir_atlas.png", "atlas_cell": [cw, ch],
        "sheet_alpha": "elyra_16dir_sheet_alpha.png",
        "part_order_back_to_front": PART_ORDER, "part_pivots": PART_PIVOTS,
        "directions": manifest_dirs, "clips": clip_meta, "dash": dash_meta,
        "combat_contact": combat,
        "crystals": {"count": 12, "colour": "white", "layer": "separate 2D sprites, never baked into body poses",
                     "orbit_layout": orbit,
                     "orbit_back": "crystals/crystal_orbit_back_12.png",
                     "orbit_front": "crystals/crystal_orbit_front_12.png",
                     "shard_variants": [f"crystals/crystal_shard_white_v{v}.png" for v in range(3)],
                     "form_shard_layouts": forms},
        "timing_ms": {"idle_loop": 1600, "walk_cycle_4f": 480, "dash_contact_hold": 90,
                      "dual_contact_hold": 50, "sword_contact_hold": 70, "scythe_contact_hold": 110,
                      "note": "ms timeline per Playbook 05 s16E.4, not flat fps"},
        "asymmetry_log": [
            "Authored facings S/SE/E/NE/N/NW/W/SW are the liked 8-dir paintings; west facings are authored, NOT mirrors, so scarf/cloak-tail asymmetry is preserved there.",
            "Intermediate facings SSE/ESE/ENE/NNE/NNW/WNW/WSW/SSW are part-parallax derivations of the nearest authored facing (see per-dir source); scarf side, hair clip and cloak tails do not flip, but no new side/back detail is painted.",
            "Crystals are a separate white 2D layer; mirroring/turning the body never flips shard count or form layout.",
            "Purple cloak/scarf tails read stronger than lining-only (inherited from 8-dir art); ear units small. Neonyne look verdict pending.",
        ],
    }
    with open(f"{ROOT}/manifest.json", "w") as f:
        json.dump(manifest, f, indent=1)
    print("done", len(manifest_dirs), "dirs")

if __name__ == "__main__":
    main()
