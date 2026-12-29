#!/usr/bin/env python3
"""Offline proof 01: small PtDesigns room, 1280x720.

Every PtDesigns piece is cropped from its pack atlas.png using the exact
atlas_rect in that pack's manifest.json (no guessed crops), then verified
pixel-identical to the individual sprite/tile file. Placement uses the
Foundations manifest formula, uniformly scaled by S:
  screen_x = OX + 64*S*(u-v); screen_y = OY + 32*S*(u+v)
  tile image_left = screen_x - 66*S; image_top = screen_y - 130*S
Props anchor on their manifest pivot_pixels (bottom-centre).
Elyra is a read-only scale reference only (not PtDesigns, not final art).
Writes only the proof PNG next to this script.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
BASE = os.path.join(HOME, "workspace/Eclipsia/art/third-party-cc0-2026-12-29/ptdesigns")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(OUT_DIR, "01-ptdesigns-small-room-proof.png")
ELYRA = os.path.join(HOME, "workspace/Eclipsia/art/ch1-assets/cast_enemies_vfx_ui/cast/char_elyra_body_s.png")

PACKS = {
    "foundations": "medieval_village_foundations_tiles_v1.0",
    "tavern": "medieval_village_village_tavern_sprites_v1.0",
    "inn": "medieval_village_village_inn_homes_sprites_v1.0",
}

_cache = {}
used = []


def load_pack(key):
    if key not in _cache:
        pdir = os.path.join(BASE, PACKS[key])
        manifest = json.load(open(os.path.join(pdir, "manifest.json")))
        atlas = Image.open(os.path.join(pdir, "atlas.png")).convert("RGBA")
        by_name = {}
        for a in manifest["assets"]:
            by_name[os.path.splitext(os.path.basename(a["file"]))[0]] = a
            if a.get("name"):
                by_name[a["name"]] = a
        _cache[key] = (pdir, manifest, atlas, by_name)
    return _cache[key]


def crop(key, name):
    """Crop from atlas by manifest rect; verify identical to individual file."""
    pdir, manifest, atlas, by_name = load_pack(key)
    a = by_name[name]
    x, y, w, h = a["atlas_rect"]
    img = atlas.crop((x, y, x + w, y + h))
    indiv = Image.open(os.path.join(pdir, a["file"])).convert("RGBA")
    assert img.size == indiv.size and img.tobytes() == indiv.tobytes(), \
        f"atlas crop mismatch {key}/{name}"
    used.append((key, a["file"], tuple(a["atlas_rect"])))
    return img, a


S = 1.25          # uniform scale of the 128x64 iso grid
OX, OY = 560, 178  # screen position of cell (0,0) origin
U, V = 7, 5        # room size in tiles


def ground(u, v):
    return OX + 64 * S * (u - v), OY + 32 * S * (u + v)


canvas = Image.new("RGBA", (1280, 720), (26, 20, 16, 255))
# subtle vertical backdrop gradient (overlay only, not a sprite)
for yy in range(720):
    t = yy / 719
    canvas.paste((int(34 - 14 * t), int(26 - 11 * t), int(20 - 8 * t), 255), (0, yy, 1280, yy + 1))


def paste_tile(name, u, v):
    img, _ = crop("foundations", name)
    img = img.resize((round(132 * S), round(196 * S)), Image.NEAREST)
    gx, gy = ground(u, v)
    canvas.alpha_composite(img, (round(gx - 66 * S), round(gy - 130 * S)))


# --- floor (back to front), timber with sparse variants ---
variants = {(1, 2): "floor_timber_stained", (4, 1): "floor_timber_aged",
            (2, 4): "floor_timber_cracked", (5, 3): "floor_timber_stained",
            (0, 3): "floor_timber_aged", (6, 0): "floor_timber_stained"}
for s in range(U + V - 1):
    for u in range(U):
        v = s - u
        if 0 <= v < V:
            paste_tile(variants.get((u, v), "floor_timber_clean"), u, v)

# --- foundation front edges ---
for k in range(U):
    paste_tile("foundation_edge_u", k, V)
for k in range(V):
    paste_tile("foundation_edge_v", U, k)

# --- back walls: v-wall (left) and u-wall (right), burgundy accent ---
for v in range(V):
    paste_tile("wall_doorway_v" if v == 4 else "wall_accent_v", 0, v)
for u in range(U):
    paste_tile("wall_window_u" if u == 5 else "wall_accent_u", u, 0)
paste_tile("door_closed_v", 0, 4)
paste_tile("corner_pilaster", 0, 0)

# --- props: (pack, name, u, v, display_width, lift, layer) ---
props = [
    ("tavern", "24_woven_rug",       3.70, 2.60, 270,   0, 0),
    ("inn",    "01_wooden_bed",      1.15, 0.75, 175,   0, 1),
    ("inn",    "07_bedside_table",   2.20, 0.50,  62,   0, 1),
    ("inn",    "02_oak_wardrobe",    3.55, 0.50,  92,   0, 1),
    ("inn",    "04_writing_desk",    5.15, 0.65, 118,   0, 1),
    ("tavern", "05_stone_hearth",    0.55, 1.90, 148,   0, 1),
    ("tavern", "14_wall_lantern",    4.55, 0.15,  48,  92, 1),
    ("inn",    "05_dining_chair",    5.85, 1.30,  62,   0, 1),
    ("inn",    "14_travel_trunk",    6.20, 1.95,  92,   0, 1),
    ("tavern", "23_firewood_basket", 1.20, 2.62,  76,   0, 1),
    ("tavern", "02_wooden_bench",    4.70, 1.70, 132,   0, 1),
    ("inn",    "24_potted_fern",     6.40, 2.85,  72,   0, 1),
    ("tavern", "01_oak_tavern_table", 3.85, 2.35, 190,  0, 1),
    ("tavern", "03_barrel_bar_counter", 1.55, 3.90, 178, 0, 1),
    ("tavern", "06_round_stool",     3.10, 3.30,  66,   0, 1),
    ("tavern", "06_round_stool",     4.55, 3.45,  66,   0, 1),
    ("tavern", "04_keg_rack",        2.80, 4.20, 112,   0, 1),
    ("tavern", "21_storage_barrel",  3.75, 4.40,  64,   0, 1),
    # tabletop / lifted small items (layer 2, drawn after their furniture)
    ("inn",    "12_chamber_candle",  2.20, 0.50,  24,  50, 2),
    ("tavern", "12_roast_platter",   3.85, 2.35,  80, 104, 2),
    ("tavern", "07_ale_tankard",     4.28, 2.58,  34,  98, 2),
    ("tavern", "13_candleholder",    3.42, 2.12,  28, 110, 2),
]
props_sorted = sorted(props, key=lambda p: (p[6], p[2] + p[3]))


def paste_prop(pack, name, u, v, width, lift):
    img, a = crop(pack, name)
    scale = width / img.width
    img = img.resize((width, round(img.height * scale)), Image.NEAREST)
    px, py = a["pivot_pixels"]
    gx, gy = ground(u, v)
    canvas.alpha_composite(img, (round(gx - px * scale), round(gy - lift - py * scale)))


for pack, name, u, v, w, lift, _layer in props_sorted:
    paste_prop(pack, name, u, v, w, lift)

# --- Elyra scale reference: 150 px tall at 720p (locked-style test size) ---
elyra = Image.open(ELYRA).convert("RGBA")
bbox = elyra.getchannel("A").getbbox()
elyra = elyra.crop(bbox)
eh = 150
ew = round(elyra.width * eh / elyra.height)
elyra = elyra.resize((ew, eh), Image.LANCZOS)
gx, gy = ground(5.60, 3.60)
shadow = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
ImageDraw.Draw(shadow).ellipse([gx - 42, gy - 11, gx + 42, gy + 11], fill=(0, 0, 0, 110))
canvas.alpha_composite(shadow)
canvas.alpha_composite(elyra, (round(gx - ew / 2), round(gy - eh)))

# --- number badge + caption (overlay text only) ---
d = ImageDraw.Draw(canvas)
bold = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)
d.rounded_rectangle([18, 16, 74, 72], radius=10, fill=(12, 10, 9), outline=(232, 197, 140), width=2)
d.text((46, 44), "1", font=bold, fill=(245, 230, 200), anchor="mm")
d.rectangle([0, 684, 1280, 720], fill=(12, 10, 9))
d.text((20, 702),
       "1 · PtDesigns small room proof — Foundations tiles + Tavern/Inn props (CC0) · "
       "Elyra 150px scale ref only (candidate, not PtDesigns, not final)",
       font=small, fill=(232, 220, 200), anchor="lm")

canvas.convert("RGB").save(OUT)
print("wrote", OUT, canvas.size)
seen = []
for item in used:
    if item not in seen:
        seen.append(item)
for key, f, rect in seen:
    print(key, f, rect)
print("unique pieces", len(seen), "total pastes", len(used))
