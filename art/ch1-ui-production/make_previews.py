#!/usr/bin/env python3
"""Regenerate QC-fix previews (MOCKS, not in-game): Ch.1-correct HUD, dialogue
(name plate anchored, MAREN + stage line, skip/auto/backlog), logo proof
(dark+light), marker proof (labelled, 32px, greyscale). No characters."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

OUT = os.path.expanduser("~/workspace/your_files/ch1-ui-production")
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
INK = (8, 10, 18, 255); GOLD = (217, 164, 65, 255); GOLD_L = (245, 214, 140, 255)
WHT = (255, 255, 255, 255); MUT = (200, 208, 226, 255)
def F(p, s): return ImageFont.truetype(p, s)
def load(n, size=None):
    im = Image.open(os.path.join(OUT, n)).convert("RGBA")
    return im.resize(size, Image.LANCZOS) if size else im
def paste(base, im, cx, cy): base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def label(d, cx, cy, text, size=30, col=WHT, bold=True, anchor="mm"):
    f = F(SANS_B if bold else SANS, size)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([cx - tw / 2 - 14, cy - size * 0.78, cx + tw / 2 + 14, cy + size * 0.78],
                        radius=12, fill=(10, 13, 24, 215), outline=(133, 90, 28, 255), width=2)
    d.text((cx, cy), text, font=f, anchor=anchor, fill=col)
def bg(w=1920, h=1080):
    img = Image.new("RGBA", (w, h), (52, 58, 74, 255)); d = ImageDraw.Draw(img)
    for y in range(h):  # warm stone gradient, abstract battlefield (no characters)
        t = y / h
        d.line([(0, y), (w, y)], fill=(int(88 - 40 * t), int(80 - 34 * t), int(84 - 26 * t), 255))
    for i in range(9):  # cracked-stone slabs
        y = 640 + i * 52
        d.line([(0, y), (w, y - 60)], fill=(60, 56, 62, 160), width=3)
    return img

# ---------------- HUD mock: correct Ch.1 kit ----------------
img = bg(); d = ImageDraw.Draw(img)
# bars top-left (shorter, labels inside/above, safe inset)
def bar(name_fill, name_frame, x, y, w, h, frac, text, tick=False):
    paste(img, load(name_frame, (w, h)), x + w / 2, y + h / 2)
    fill = load(name_fill, (w, h))
    crop = fill.crop((10, 8, 10 + int((w - 20) * frac), h - 8)); img.alpha_composite(crop, (x + 10, y + 8))
    if tick:
        tx = x + int(w * 0.25)
        paste(img, load("bar_repair_cost_tick.png", (26, 64)), tx, y + h / 2)
    tc = WHT if "ULTIMATE" in text else INK
    d.text((x + 54, y + h / 2), text, font=F(SANS_B, 30), anchor="lm", fill=tc)
bar("bar_hp_fill.png", "bar_hp_frame.png", 56, 48, 560, 58, 0.72, "HP  72 / 100")
bar("bar_repair_fill.png", "bar_repair_frame.png", 56, 118, 560, 52, 0.55, "REPAIR 55 · READY", tick=True)
bar("bar_ult_locked_fill.png", "bar_ult_frame.png", 56, 182, 560, 52, 1.0, "ULTIMATE  ·  LOCKED — CH.8")
# objective + sanctuary-safe + pause/map
paste(img, load("objective_line_plate.png", (720, 88)), 416, 292)
d.text((96, 292), "Reach the sanctuary shrine", font=F(SANS_B, 32), anchor="lm", fill=WHT)
d.text((700, 292), "42 m", font=F(SANS_B, 32), anchor="rm", fill=GOLD_L)
paste(img, load("icon_sanctuary_safe.png", (84, 84)), 110, 380)
label(d, 300, 380, "SANCTUARY — SAFE", 28, GOLD_L)
paste(img, load("icon_pause.png", (76, 76)), 1824, 84)
paste(img, load("icon_map.png", (76, 76)), 1728, 84)
# joystick (smaller, left thumb)
paste(img, load("stick_base.png", (300, 300)), 250, 830)
paste(img, load("stick_knob.png", (150, 150)), 282, 800)
label(d, 250, 1024, "MOVE", 26)
# interact prompt (contextual, centre-bottom, clear of centre third action)
paste(img, load("btn_interact.png", (110, 110)), 960, 880)
label(d, 960, 972, "INTERACT — Resonate", 28)
# right-thumb arc: NO form button in Ch.1; Skill2/3 + Ult locked with reasons
buttons = [
    ("btn_ultimate_locked.png", 1770, 330, 150, "ULT LOCKED · CH.8", MUT, None),
    ("btn_repair.png", 1500, 360, 140, "REPAIR · READY", GOLD_L, None),
    ("btn_skill1_dawnbrand.png", 1770, 570, 160, "SKILL 1 Dawnbrand", GOLD_L, None),
    ("btn_skill2_locked.png", 1500, 580, 150, "SKILL 2 · LOCKED", MUT, "Crystal Upgrade"),
    ("btn_skill3_locked.png", 1210, 680, 150, "SKILL 3 · LOCKED", MUT, "Crystal Upgrade"),
    ("btn_basic.png", 1740, 820, 190, "BASIC · Dual Blades", WHT, None),
    ("btn_dash.png", 1490, 890, 160, "DASH", WHT, None),
]
for name, cx, cy, sz, text, col, sub in buttons:
    paste(img, load(name, (sz, sz)), cx, cy)
    label(d, cx, cy + sz / 2 + 32, text, 26, col)
    if sub: label(d, cx, cy + sz / 2 + 78, sub, 22, MUT)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 1919, 34], fill=(10, 13, 24, 235))
d.text((960, 17), "MOCK (not in-game) — Ch.1 HUD kit: Form button hidden · Skill 2/3 locked (Crystal Upgrade) · Ult locked (Ch.8)",
       font=F(SANS_B, 24), anchor="mm", fill=GOLD_L)
img.convert("RGB").save(os.path.join(OUT, "preview_hud_mock_1920x1080.png"))
print("hud mock done")

# ---------------- Dialogue mock ----------------
img = bg(); d = ImageDraw.Draw(img)
d.rectangle([0, 0, 1919, 34], fill=(10, 13, 24, 235))
d.text((960, 17), "MOCK (not in-game) — dialogue: name plate anchored · skip / auto / backlog · placeholder text",
       font=F(SANS_B, 24), anchor="mm", fill=GOLD_L)
# honest sanctuary header (Ch.1: one sanctuary, fast travel single-node locked)
label(d, 960, 92, "Sanctuary — rest / repair / save   ·   Fast travel: single node (locked in Ch.1)", 28, GOLD_L)
# skip/auto/backlog top-right, labelled
for i, (icon, text) in enumerate([("icon_skip.png", "SKIP"), ("icon_auto.png", "AUTO"), ("icon_backlog.png", "BACKLOG")]):
    cx = 1470 + i * 165
    paste(img, load(icon, (84, 84)), cx, 170)
    label(d, cx, 240, text, 24)
def dialogue_box(y, name, lines, italic=False):
    paste(img, load("dialogue_plate.png", (1500, 300)), 960, y + 150)
    if name:  # name plate overlaps top edge; text centred INSIDE plate
        paste(img, load("dialogue_name_plate.png", (380, 80)), 430, y)
        d.text((430, y), name, font=F(SANS_B, 40), anchor="mm", fill=GOLD_L)
    f = F(SANS_I if italic else SANS, 40)
    for i, ln in enumerate(lines):
        d.text((300, y + 92 + i * 56), ln, font=f, anchor="lm",
               fill=MUT if italic else WHT)
    paste(img, load("dialogue_advance_chevron.png", (56, 56)), 1620, y + 238)
dialogue_box(330, "MAREN", ["[Placeholder] You came from the crater, didn't you?",
                            "Nobody walks out of that place. Nobody."])
dialogue_box(700, None, ["[Placeholder stage line — no name plate]",
                          "The shrine light steadies as she approaches."], italic=True)
img.convert("RGB").save(os.path.join(OUT, "preview_dialogue_mock_1920x1080.png"))
print("dialogue mock done")

# ---------------- Logo proof dark + light ----------------
logo = load("logo_eclipsia.png")
proof = Image.new("RGBA", (1600, 1040), WHT); d = ImageDraw.Draw(proof)
d.rectangle([0, 0, 1600, 520], fill=(13, 17, 30, 255))
proof.alpha_composite(logo, (0, 30)); proof.alpha_composite(logo, (0, 550))
d.text((40, 486), "on dark title backdrop", font=F(SANS_B, 28), fill=GOLD_L)
d.text((40, 1006), "on white / light", font=F(SANS_B, 28), fill=INK)
proof.convert("RGB").save(os.path.join(OUT, "preview_logo_proof.png"))
print("logo proof done")

# ---------------- Marker proof: labelled, 32px, greyscale ----------------
markers = [("marker_player.png", "PLAYER\narrow+ring"), ("marker_sanctuary.png", "SANCTUARY\narch"),
           ("marker_objective.png", "OBJECTIVE\ncrystal pin"), ("marker_boss.png", "BOSS\nspiked star"),
           ("marker_settlement.png", "SETTLEMENT\nhouse"), ("marker_fast_travel.png", "FAST TRAVEL\nportal ring"),
           ("marker_secret.png", "SECRET\nkey"), ("marker_enemy_pack.png", "ENEMY PACK\nclaw slashes")]
W, cell = 1600, 200
sheet = Image.new("RGBA", (W, 760), (16, 20, 34, 255)); d = ImageDraw.Draw(sheet)
d.rectangle([0, 380, W, 760], fill=(244, 242, 238, 255))
for i, (name, text) in enumerate(markers):
    cx = i * cell + cell // 2
    paste(sheet, load(name, (150, 150)), cx, 120)          # large, dark
    paste(sheet, load(name, (32, 32)), cx - 44, 268)       # 32px, dark
    grey = ImageEnhance.Color(load(name, (64, 64))).enhance(0)
    paste(sheet, grey, cx + 44, 268)                        # greyscale, dark
    paste(sheet, load(name, (150, 150)), cx, 500)           # large, light
    paste(sheet, load(name, (32, 32)), cx - 44, 648)        # 32px, light
    paste(sheet, grey, cx + 44, 648)
    for j, ln in enumerate(text.split("\n")):
        d.text((cx, 318 + j * 26), ln, font=F(SANS_B, 21), anchor="mm", fill=WHT)
        d.text((cx, 698 + j * 26), ln, font=F(SANS_B, 21), anchor="mm", fill=INK)
sheet.convert("RGB").save(os.path.join(OUT, "preview_markers_proof.png"))
print("marker proof done")
