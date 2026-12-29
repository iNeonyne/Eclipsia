#!/usr/bin/env python3
"""Lane B2 diagram: Elyra crystal blade timeline (A-114). Diagram proof
only, not an in-engine screenshot. Shard layout mirrors elyra_blade.gd
shard_positions() (smoothstep ring -> blade spine)."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1500, 620
BG = (18, 16, 34)
INK = (235, 232, 245)
MUT = (160, 155, 185)
VIOLET = (184, 115, 255)
CYAN = (115, 217, 255)
GOLD = (255, 209, 89)
RED = (255, 20, 20)
GREY = (120, 120, 135)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")
try:
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    Fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
    Fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)
except OSError:
    F = Fs = Fb = ImageFont.load_default()

d.text((36, 24), "Elyra crystal blade — A-114: shards on attack ONLY", font=F, fill=INK)
d.text((36, 64), "One blade in Ch.1 · no idle floating crystals · Dual/Sword/Scythe later (disabled stubs) · blade VFX never red",
       font=Fs, fill=MUT)


def shards(t):
    e = t * t * (3 - 2 * t)
    pts = []
    for i in range(7):
        frac = i / 6
        a = math.tau * frac + 0.6
        sx, sy = math.cos(a) * 52, math.sin(a) * 52 * 0.45 - 30
        px, py = 28 + frac * 82, -34 + frac * 6
        pts.append((sx + (px - sx) * e, sy + (py - sy) * e))
    return pts


def panel(x, title, sub, mode):
    cx, cy = x + 130, 300
    d.rounded_rectangle([x, 120, x + 260, 470], 14, outline=(70, 65, 100), width=2)
    d.text((x + 16, 134), title, font=Fb, fill=INK)
    d.text((x + 16, 164), sub, font=Fs, fill=MUT)
    # ground ellipse
    d.ellipse([cx - 70, cy + 38, cx + 70, cy + 38 + 63], outline=(80, 75, 110), width=2)
    if mode == "swing":
        # violet arc = hit volume
        pts = [(cx, cy)]
        for i in range(25):
            a = math.radians(-50 + 100 * i / 24)
            pts.append((cx + math.cos(a) * 120, cy + math.sin(a) * 0.45 * 120))
        d.polygon(pts, fill=VIOLET + (70,))
        # blade mid-sweep
        a = math.radians(10)
        bx, by = cx + math.cos(a) * 24, cy - 30 + math.sin(a) * 24
        tx, ty = cx + math.cos(a) * 120, cy - 30 + math.sin(a) * 120
        d.polygon([(bx, by - 7), (tx, ty), (bx, by + 7)], fill=VIOLET)
        d.line([bx, by, tx, ty], fill=CYAN, width=2)
        d.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=GOLD)
    # Elyra placeholder (grey, no weapon base)
    d.ellipse([cx - 26, cy - 60, cx + 26, cy - 8], fill=(90, 88, 105), outline=GREY, width=2)
    d.text((cx - 22, cy - 44), "Elyra", font=Fs, fill=INK)
    if mode in ("assemble", "swing", "recovery"):
        t = {"assemble": 0.55, "swing": 1.0, "recovery": 0.35}[mode]
        alpha = {"assemble": 180, "swing": 255, "recovery": 120}[mode]
        for i, (sx, sy) in enumerate(shards(t)):
            c = (VIOLET if i % 2 == 0 else CYAN) + (alpha,)
            px, py = cx + sx, cy + sy
            d.polygon([(px, py - 11), (px + 6, py), (px, py + 11), (px - 6, py)], fill=c)
    if mode == "idle":
        d.text((cx - 62, cy + 120), "NO shards · NO blade", font=Fb, fill=CYAN)
    if mode == "cooldown":
        d.text((cx - 95, cy + 120), "shards gone · 0.45s", font=Fb, fill=MUT)


panel(36, "1 IDLE / WALK", "full move speed", "idle")
panel(326, "2 ASSEMBLE 0.12s", "7 shards fly in", "assemble")
panel(616, "3 SWING 0.14s", "blade + hitbox LIVE", "swing")
panel(906, "4 RECOVERY 0.18s", "shards disperse", "recovery")
panel(1196, "5 COOLDOWN", "after finisher only", "cooldown")
for x in (300, 590, 880, 1170):
    d.text((x, 285), "›", font=F, fill=MUT)

d.text((36, 500), "Combo: 10 → 12 → 18 dmg (finisher) · buffer ≤0.10s · combo window 0.35s · rooted in assemble/swing",
       font=Fs, fill=INK)
d.text((36, 532), "Enemy RED telegraph stays enemy-only — nothing red here. Touch: Attack r64 added, no overlap with Dodge/Interact (tested).",
       font=Fs, fill=MUT)
d.text((36, 564), "Candidate diagram only — in-engine screenshot, device, user verdict NOT RUN. Independent QC owed.",
       font=Fs, fill=MUT)
img.save("blade-timeline.png")
print("wrote blade-timeline.png")
