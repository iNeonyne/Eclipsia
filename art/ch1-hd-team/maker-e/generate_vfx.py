#!/usr/bin/env python3
"""Eclipsia Ch1 VFX redo — HD detailed pixel flipbooks (maker E).
Procedural, palette-snapped, hard pixel edges only: no blur, no AA,
alpha quantized to steps. Recipe+seed checked in per vfx-deep-merge.md.
Facing convention: effects authored facing East (+X); rotate in engine
by integer-snapped sprite rotation / directional variants as needed.
PPU 48 game-wide. Pivot stored in metadata, never eyeballed.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20261226)

# ---- palettes (dark saturated edge -> near-white core, ~5-7 colours) ----
RAD = {  # Radiance gold-white; deep rim keeps white readable on light floors
    "rim":   (122, 74, 18, 255),    # deep antique gold-brown edge
    "gold":  (214, 154, 44, 255),
    "pale":  (250, 214, 120, 255),
    "cream": (255, 243, 196, 255),
    "core":  (255, 255, 250, 255),
}
DUAL = {  # basic: whiter, less gold — must not outshine Dawnbrand
    "rim":   (110, 72, 34, 255),
    "gold":  (206, 160, 84, 255),
    "pale":  (240, 228, 196, 255),
    "cream": (252, 248, 232, 255),
    "core":  (255, 255, 255, 255),
}
TELE = {
    "dark":  (96, 8, 18, 255),
    "red":   (214, 32, 44, 255),
    "coral": (255, 96, 84, 255),
    "bright":(255, 196, 160, 255),
}
BOSS = {  # corruption sweep: violet-black body, crimson danger rim
    "void":  (26, 10, 38, 255),
    "violet":(74, 30, 110, 255),
    "magenta":(150, 44, 120, 255),
    "red":   (216, 40, 52, 255),
    "coral": (255, 110, 92, 255),
    "pale":  (240, 200, 220, 255),
}
HEAL = {
    "rim":   (140, 96, 28, 255),
    "gold":  (226, 176, 72, 255),
    "pale":  (252, 228, 160, 255),
    "cream": (255, 248, 220, 255),
    "core":  (255, 255, 252, 255),
}

def canvas(w, h):
    return np.zeros((h, w, 4), dtype=np.uint8)

def put(img, mask, color, alpha=None):
    c = list(color)
    if alpha is not None:
        c[3] = alpha
    img[mask] = c

def grid(w, h, cx, cy):
    y, x = np.mgrid[0:h, 0:w]
    return x - cx, y - cy

def diamond(img, cx, cy, r, color, alpha=None):
    h, w = img.shape[:2]
    dx, dy = grid(w, h, cx, cy)
    put(img, (np.abs(dx) + np.abs(dy)) <= r, color, alpha)

def cross_spark(img, cx, cy, r, color, thick=1):
    h, w = img.shape[:2]
    dx, dy = grid(w, h, cx, cy)
    m = ((np.abs(dx) <= r) & (np.abs(dy) <= thick)) | ((np.abs(dy) <= r) & (np.abs(dx) <= thick))
    # taper: drop far corners of arms
    m &= (np.abs(dx) + np.abs(dy)) <= r + thick
    put(img, m, color)

def streak(img, x0, y0, x1, y1, color, thick=2):
    """Hard stepped line (Bresenham-ish stamps), no AA."""
    steps = max(int(max(abs(x1-x0), abs(y1-y0))), 1)
    h, w = img.shape[:2]
    for i in range(steps + 1):
        x = int(round(x0 + (x1-x0)*i/steps)); y = int(round(y0 + (y1-y0)*i/steps))
        for oy in range(-thick//2, thick//2 + 1):
            for ox in range(-thick//2, thick//2 + 1):
                if 0 <= x+ox < w and 0 <= y+oy < h:
                    img[y+oy, x+ox] = color

def dither_break(img, amount, seed):
    """Remove pixels in a checker/noise pattern (dissipation breakup)."""
    r = np.random.default_rng(seed)
    noise = r.random(img.shape[:2])
    kill = (noise < amount) & (img[:, :, 3] > 0)
    img[kill] = 0

def quantize_alpha(img, steps=(0, 80, 140, 200, 255)):
    a = img[:, :, 3].astype(int)
    out = np.zeros_like(a)
    for s in steps:
        out[np.abs(a - s) <= 30] = s
    img[:, :, 3] = out.astype(np.uint8)
    img[out == 0] = 0
    return img

# ---------------------------------------------------------------- slashes
def crescent(w, h, cx, cy, R, thick, a0, a1, pal, reveal=1.0, alpha=255,
             echo=0, rays=0, seed=0, flip=False, smear=0, from_end=False):
    """Crescent arc band facing +X. a0..a1 degrees (screen coords, +y down).
    reveal: fraction of sweep drawn from a0. Tapered tips, layered ramp."""
    img = canvas(w, h)
    dx, dy = grid(w, h, cx, cy)
    if flip:
        dy = -dy
    r = np.hypot(dx, dy)
    ang = np.degrees(np.arctan2(dy, dx))
    span = a1 - a0
    t = (ang - a0) / span                      # 0..1 along sweep
    taper = np.sin(np.pi * np.clip(t, 0, 1)) ** 0.65
    band = thick * taper
    u = (R - r) / np.maximum(band, 1)          # 0 outer edge, 1 inner edge
    lo, hi = (1.0 - reveal, 1.0) if from_end else (0.0, reveal)
    if smear:  # translucent sweep volume behind crescent (quantized alpha, dithered edge)
        sm = (t >= lo) & (t <= hi) & (r <= R - band * 0.55) & (r >= R - band - smear * taper)
        put(img, sm, pal["pale"], 60)
        sm2 = (t >= lo) & (t <= hi) & (r <= R - band * 0.8) & (r >= R - band - smear * 0.5 * taper)
        put(img, sm2, pal["cream"], 110)
    inside = (t >= lo) & (t <= hi) & (r <= R) & (r >= R - band) & (band > 1.5)
    # ramp by u: outer rim line, bright leading edge, white core, gold inner
    put(img, inside, pal["gold"], alpha)
    put(img, inside & (u > 0.18), pal["pale"], alpha)
    put(img, inside & (u > 0.38) & (u < 0.78), pal["core"], alpha)
    put(img, inside & (u >= 0.78), pal["cream"], alpha)
    put(img, inside & (u >= 0.90), pal["rim"], alpha)      # inner rim line
    put(img, inside & (u <= 0.10), pal["rim"], alpha)      # outer rim line (light-bg read)
    # leading tip flare (brightest at sweep head)
    head = inside & ((t < lo + 0.10) if from_end else (t > hi - 0.10))
    put(img, head & (u > 0.15) & (u < 0.85), pal["core"], alpha)
    # echo arcs inside
    for e in range(echo):
        Re = R - thick - 10 - e * 14
        te = thick * 0.32
        bande = te * taper
        ue = (Re - r) / np.maximum(bande, 1)
        me = (t >= lo + 0.05) & (t <= hi - 0.04) & (r <= Re) & (r >= Re - bande) & (bande > 1)
        put(img, me, pal["pale"], 200 if e == 0 else 140)
        put(img, me & (ue > 0.35) & (ue < 0.8), pal["cream"], 200 if e == 0 else 140)
        put(img, me & ((ue <= 0.12) | (ue >= 0.9)), pal["gold"], 200 if e == 0 else 140)
    # Radiance straight rays outward from arc
    if rays:
        for i in range(rays):
            tt = 0.12 + 0.76 * (i / max(rays - 1, 1))
            if tt < lo or tt > hi:
                continue
            a = math.radians(a0 + span * tt)
            if flip:
                a = -a
            x0, y0 = cx + (R + 3) * math.cos(a), cy + (R + 3) * math.sin(a)
            ln = 14 + 10 * math.sin(math.pi * tt)
            x1, y1 = cx + (R + 3 + ln) * math.cos(a), cy + (R + 3 + ln) * math.sin(a)
            streak(img, x0, y0, x1, y1, pal["pale"], thick=3)
            streak(img, x0, y0, x1, y1, pal["core"], thick=1)
    return img

def shard_bits(img, cx, cy, R, a0, a1, n, pal, seed, spread=26, alpha=255):
    r = np.random.default_rng(seed)
    for i in range(n):
        tt = r.random()
        a = math.radians(a0 + (a1 - a0) * tt)
        rr = R + r.integers(-6, spread)
        x, y = int(cx + rr * math.cos(a)), int(cy + rr * math.sin(a))
        x = min(max(x, 8), img.shape[1] - 9); y = min(max(y, 8), img.shape[0] - 9)
        s = int(r.integers(2, 6))
        diamond(img, x, y, s + 1, pal["rim"], alpha)
        diamond(img, x, y, s, pal["core"] if i % 3 else pal["pale"], alpha)
    return img

def dawnbrand_frames():
    W = H = 256; cx, cy = 100, 128; R = 118
    frames = []
    # f0-1 anticipation: shards gather at start angle, thin pre-arc
    for i, rev in enumerate((0.10, 0.22)):
        img = crescent(W, H, cx, cy, R - 16 + i * 10, 30, -82, 82, RAD, reveal=rev, alpha=220, smear=26)
        shard_bits(img, cx, cy, R - 34, -98, -48, 12, RAD, seed=10 + i, spread=20)
        cross_spark(img, cx + 30, cy - 74 + i * 18, 9, RAD['core'], 2)
        frames.append(img)
    # f2-4 sweep grows, peak f4
    for i, rev in enumerate((0.48, 0.78, 1.0)):
        img = crescent(W, H, cx, cy, R, 46 + i * 8, -82, 82, RAD, reveal=rev,
                       echo=2 if i == 2 else 1, rays=7 if i == 2 else 0, smear=26)
        if i == 2:
            shard_bits(img, cx, cy, R, -70, 70, 12, RAD, seed=21, spread=30)
            cross_spark(img, cx + 92, cy, 12, RAD["core"], 2)
            cross_spark(img, cx + 92, cy, 7, RAD["pale"], 3)
        frames.append(img)
    # f5 peak hold, slightly thinner, halo ring segment behind
    img = crescent(W, H, cx, cy, R, 60, -82, 82, RAD, reveal=1.0, echo=2, rays=7, smear=18)
    dx, dy = grid(W, H, cx, cy); r = np.hypot(dx, dy)
    ang = np.degrees(np.arctan2(dy, dx))
    ring = (np.abs(r - 52) <= 2) & (np.abs(ang) <= 62)
    put(img, ring, RAD["gold"], 200)
    ring2 = (np.abs(r - 52) <= 1) & (np.abs(ang) <= 62)
    put(img, ring2, RAD["cream"], 255)
    shard_bits(img, cx, cy, R, -72, 72, 14, RAD, seed=22, spread=34)
    frames.append(img)
    # f6-9 dissipation: thin, alpha steps down, dither breakup, shards fly out
    for i, (th, al, br) in enumerate(((46, 200, 0.12), (32, 160, 0.30), (20, 120, 0.52), (11, 80, 0.72))):
        img = crescent(W, H, cx, cy, R + 2 + i * 2, th, -75, 75, RAD, reveal=1.0,
                       alpha=al, echo=1 if i < 2 else 0, smear=20 - i * 5)
        dither_break(img, br, seed=30 + i)
        shard_bits(img, cx, cy, R + 10 + i * 12, -75, 75, 10 - i * 2, RAD,
                   seed=40 + i, spread=30, alpha=al)
        frames.append(img)
    return frames, (W, H), (cx / W, 0.5)

def dual_frames():
    W = H = 192; cx, cy = 78, 96; R = 88
    frames = []
    # two crossing crescents: blade A sweeps down (-70..70), blade B up (flip), staggered
    plan = [  # (revA, revB, thick, alpha, break)
        (0.22, 0.00, 22, 220, 0.0),
        (0.58, 0.20, 30, 255, 0.0),
        (1.00, 0.55, 36, 255, 0.0),
        (0.94, 0.92, 34, 255, 0.05),
        (0.82, 1.00, 30, 230, 0.12),
        (0.64, 0.90, 21, 170, 0.32),
        (0.46, 0.68, 13, 120, 0.55),
        (0.30, 0.44, 8, 80, 0.75),
    ]
    for i, (ra, rb, th, al, br) in enumerate(plan):
        img = canvas(W, H)
        if rb > 0:
            b = crescent(W, H, cx, cy, R - 26, th - 8, -68, 68, DUAL, reveal=rb, alpha=al, from_end=True, flip=True, smear=12)
            m = b[:, :, 3] > 0; img[m] = b[m]
        a = crescent(W, H, cx, cy, R, th, -74, 74, DUAL, reveal=ra, alpha=al,
                     echo=1 if i in (2, 3) else 0, smear=18)
        m = a[:, :, 3] > 0; img[m] = a[m]
        if i in (2, 3, 4):
            shard_bits(img, cx, cy, R, -60, 60, 7, DUAL, seed=50 + i, spread=20)
        if br:
            dither_break(img, br, seed=60 + i)
        frames.append(img)
    return frames, (W, H), (cx / W, 0.5)

# ---------------------------------------------------------------- telegraph
def telegraph_frames():
    W, H = 288, 176; cx, cy = 144, 88; RX, RY = 128, 64  # exact drawn radius (iso 2:1)
    frames = []
    dx, dy = grid(W, H, cx, cy)
    e = np.sqrt((dx / RX) ** 2 + (dy / RY) ** 2)   # 1.0 == true hit edge
    for i in range(8):
        img = canvas(W, H)
        lock = (i == 7)
        # fill: alpha-capped so floor/enemies show; stronger near lock
        fill_a = 132 + i * 8 if not lock else 190
        put(img, e < 0.965, TELE["red"], fill_a)
        # hatch pattern (colourblind-safe): diagonal dotted rows inside
        hatch = (e < 0.94) & (((dx + dy * 2) % 18) < 3) & (((dx - dy) % 18) < 9)
        put(img, hatch, TELE["dark"], 120)
        # shrinking inner ellipse = time left (starts at edge, converges)
        shrink = 1.0 - i / 7.0
        if not lock and shrink > 0.06:
            inner = np.abs(e - shrink * 0.94) < 0.022
            put(img, inner, TELE["bright"], 230)
            inner2 = np.abs(e - shrink * 0.94) < 0.010
            put(img, inner2, (255, 255, 255, 255), 255)
        # boundary: >=3px, dark outer line + bright edge pulse (exact radius)
        put(img, (e >= 0.965) & (e <= 1.012), TELE["dark"])
        pulse = TELE["bright"] if i % 2 == 0 else TELE["coral"]
        put(img, (e >= 0.978) & (e <= 1.0), pulse)
        if lock:
            # lock beat: edge snap thickens inward, chevrons point in, centre mark
            put(img, (e >= 0.93) & (e < 0.978), TELE["coral"])
            put(img, (e >= 0.955) & (e <= 1.0), (255, 255, 255, 255))
            for k in range(12):
                a = math.radians(k * 30)
                x1, y1 = cx + 0.86 * RX * math.cos(a), cy + 0.86 * RY * math.sin(a)
                x2, y2 = cx + 0.70 * RX * math.cos(a), cy + 0.70 * RY * math.sin(a)
                streak(img, x1, y1, x2, y2, (255, 255, 255, 255), thick=4)
                streak(img, x1, y1, x2, y2, TELE["red"], thick=2)
            diamond(img, cx, cy, 9, TELE["dark"])
            diamond(img, cx, cy, 8, (255, 255, 255, 255))
        else:
            # inward tick marks on boundary (shape cue, not colour alone)
            for k in range(12):
                a = math.radians(k * 30 + 15)
                x1, y1 = cx + 0.965 * RX * math.cos(a), cy + 0.965 * RY * math.sin(a)
                x2, y2 = cx + 0.90 * RX * math.cos(a), cy + 0.90 * RY * math.sin(a)
                streak(img, x1, y1, x2, y2, TELE["bright"], thick=3)
        frames.append(img)
    return frames, (W, H), (0.5, 0.5)

# ---------------------------------------------------------------- hit spark
def hitspark_frames():
    W = H = 128; cx = cy = 64
    frames = []
    r = np.random.default_rng(777)
    # fixed spark directions biased +X (impact normal), gravity drop over life
    sparks = []
    for i in range(11):
        ang = math.radians(-80 + 160 * (i / 10) + r.normal(0, 6))  # wide fan, biased +X
        spd = r.uniform(30, 58) * (1 - 0.35 * abs(math.sin(ang)))
        sparks.append((ang, spd, int(r.integers(2, 5))))
    for f in range(6):
        img = canvas(W, H)
        t = f / 5.0
        if f == 0:  # contact flash: compact cross-star
            cross_spark(img, cx, cy, 24, RAD["gold"], 4)
            cross_spark(img, cx, cy, 17, RAD["core"], 4)
            diamond(img, cx, cy, 8, (255, 255, 255, 255))
        if f in (1, 2):  # peak burst + ring
            cross_spark(img, cx, cy, 30 - f * 6, RAD["pale"], 3)
            cross_spark(img, cx, cy, 21 - f * 4, RAD["core"], 3)
            dx, dy = grid(W, H, cx, cy); rr = np.hypot(dx, dy)
            ring_r = 26 + f * 16
            ang2 = np.degrees(np.arctan2(dy, dx))
            arc = (np.abs(ang2) < 105) & ((ang2 + 180) % 46 < 34)  # broken ring, gaps
            put(img, (np.abs(rr - ring_r) <= 2) & arc, RAD["gold"], 200)
            put(img, (np.abs(rr - ring_r) <= 1) & arc, RAD["cream"], 255)
        for (ang, spd, s) in sparks:
            dist = spd * (0.36 + 0.70 * t)
            x = int(cx + dist * math.cos(ang))
            y = int(cy + dist * math.sin(ang) + 17 * t * t)   # gravity-lite
            # streak tail back toward contact
            tx = int(cx + max(dist - 18, 2) * math.cos(ang))
            ty = int(cy + max(dist - 12, 2) * math.sin(ang) + 20 * t * t)
            al = 255 if f < 4 else (170 if f == 4 else 110)
            streak(img, tx, ty, x, y, (*RAD["rim"][:3], al), thick=3)
            streak(img, tx, ty, x, y, (*RAD["gold"][:3], al), thick=2)
            streak(img, tx, ty, x, y, (*RAD["cream"][:3], al), thick=1)
            diamond(img, x, y, s, RAD["rim"], al)
            diamond(img, x, y, max(s - 1, 1), RAD["core"], al)
        if f >= 4:
            dither_break(img, 0.25 + 0.2 * (f - 4), seed=70 + f)
        frames.append(img)
    return frames, (W, H), (0.5, 0.5)

# ---------------------------------------------------------------- heal
def heal_frames():
    W, H = 192, 256; cx, foot = 96, 210   # pivot = foot centre
    frames = []
    # periodic motes (loop-safe): each mote phase wraps over 12 frames
    r = np.random.default_rng(4242)
    motes = [(r.uniform(-62, 62), r.random(), int(r.integers(3, 8)), r.uniform(0, 6.28))
             for _ in range(30)]
    for f in range(12):
        img = canvas(W, H)
        ph = f / 12.0
        # ground iso ring (sanctuary slow ring), pulse by phase
        dx, dy = grid(W, H, cx, foot)
        e = np.sqrt((dx / 72) ** 2 + (dy / 36) ** 2)
        ring_w = 0.062 + 0.02 * math.sin(ph * 6.283)
        put(img, np.abs(e - 1.0) < ring_w + 0.03, HEAL["rim"], 200)
        put(img, np.abs(e - 1.0) < ring_w, HEAL["gold"], 255)
        put(img, np.abs(e - 1.0) < ring_w * 0.45, HEAL["cream"], 255)
        put(img, e < 0.96, HEAL["pale"], 46)   # faint warm pool, quantized later
        # rune ticks on ring, rotating slowly (12 ticks, step every 3 frames)
        off = (f // 3) * 7.5
        for k in range(12):
            a = math.radians(k * 30 + off)
            x, y = int(cx + 72 * math.cos(a)), int(foot + 36 * math.sin(a))
            diamond(img, x, y, 4, HEAL["rim"])
            diamond(img, x, y, 3, HEAL["core"])
        # light columns: vertical hard streaks (not a solid grey tower)
        col_rng = np.random.default_rng(31337)
        for c in range(19):
            ox = int(col_rng.integers(-38, 39))
            ln = int(col_rng.integers(70, 165))
            speed = col_rng.uniform(0.6, 1.4)
            top = int(foot - 14 - ((ph * speed + col_rng.random()) % 1.0) * 60)
            y0, y1 = max(top - ln // 3, 40), min(top + ln, foot - 4)
            wdt = 7 if abs(ox) < 10 else (5 if abs(ox) < 22 else 3)
            col = HEAL["core"] if abs(ox) < 10 else (HEAL["cream"] if abs(ox) < 22 else HEAL["gold"])
            al = 255 if abs(ox) < 10 else (200 if abs(ox) < 22 else 150)
            # dashed column (pixel segments with gaps)
            y = y0
            while y < y1:
                seg = int(col_rng.integers(10, 26))
                img[y:min(y + seg, y1), cx + ox - wdt // 2:cx + ox + wdt // 2 + 1] = (*col[:3], al)
                y += seg + int(col_rng.integers(4, 10))
        # halo arc above head height
        dx2, dy2 = grid(W, H, cx, 74)
        rr = np.hypot(dx2, dy2 * 1.9)
        ang = np.degrees(np.arctan2(dy2, dx2))
        halo = (np.abs(rr - 32) <= 3) & (ang < -12) & (ang > -168)
        put(img, halo, HEAL["gold"], 230)
        put(img, (np.abs(rr - 32) <= 1) & (ang < -12) & (ang > -168), HEAL["core"], 255)
        # rising motes (white crystal diamonds + gold crosses), wrap = loop-safe
        for (ox, phase, s, sway) in motes:
            p = (phase + ph) % 1.0
            y = int(foot - 8 - p * 168)
            x = int(cx + ox * (1 - 0.35 * p) + 5 * math.sin(sway + p * 9))
            al = 255 if 0.08 < p < 0.85 else 140
            if s >= 4:
                cross_spark(img, x, y, s + 2, (*HEAL["gold"][:3], al), 1)
            diamond(img, x, y, s, HEAL["rim"], al)
            diamond(img, x, y, max(s - 1, 1), HEAL["core"], al)
        frames.append(quantize_alpha(img))
    return frames, (W, H), (0.5, foot / H)

# ---------------------------------------------------------------- boss sweep
def boss_frames():
    W, H = 320, 320; cx, cy = 76, 160; R = 186
    frames = []
    plan = [  # (reveal, thick, alpha, break) anticipation slow, peak, dissipate
        (0.12, 42, 210, 0.0), (0.28, 56, 235, 0.0), (0.50, 72, 255, 0.0),
        (0.76, 86, 255, 0.0), (1.00, 94, 255, 0.0), (1.00, 86, 255, 0.06),
        (0.96, 68, 210, 0.18), (0.90, 48, 170, 0.36),
        (0.82, 30, 120, 0.55), (0.72, 17, 80, 0.74),
    ]
    pal = {"rim": BOSS["red"], "gold": BOSS["violet"], "pale": BOSS["magenta"],
           "cream": BOSS["coral"], "core": BOSS["void"]}
    for i, (rev, th, al, br) in enumerate(plan):
        img = crescent(W, H, cx, cy, R, th, -52, 52, pal, reveal=rev, alpha=al,
                       echo=0, smear=22)
        # jagged corruption spikes along outer edge (wrong-growth silhouette)
        r = np.random.default_rng(900 + i)
        for k in range(8):
            tt = (k + r.random() * 0.7) / 8
            if tt > rev or tt < 0.07 or tt > 0.93:
                continue
            a = math.radians(-52 + 104 * tt)
            ln = int(r.integers(12, 26)) * (1 if i >= 3 else 0.6)
            x0, y0 = cx + (R - 4) * math.cos(a), cy + (R - 4) * math.sin(a)
            x1, y1 = cx + (R + ln) * math.cos(a), cy + (R + ln) * math.sin(a)
            streak(img, x0, y0, x1, y1, (*BOSS["violet"][:3], al), thick=7)
            streak(img, x0, y0, x1, y1, (*BOSS["red"][:3], al), thick=2)
        # ground scrape streaks + debris at peak/dissipation
        if i >= 3:
            for k in range(9):
                tt = r.random() * rev
                a = math.radians(-58 + 116 * tt)
                rr0 = R - th - int(r.integers(4, 40))
                x0, y0 = cx + rr0 * math.cos(a), cy + rr0 * math.sin(a)
                x1, y1 = cx + (rr0 + 34) * math.cos(a), cy + (rr0 + 34) * math.sin(a)
                streak(img, x0, y0, x1, y1, (*BOSS["coral"][:3], al), thick=2)
            shard_bits(img, cx, cy, R - 10, -60, 60, 12, {"rim": BOSS["void"],
                       "core": BOSS["pale"], "pale": BOSS["magenta"]},
                       seed=950 + i, spread=26, alpha=al)
        if br:
            dither_break(img, br, seed=980 + i)
        frames.append(img)
    return frames, (W, H), (cx / W, 0.5)

# ---------------------------------------------------------------- output
EFFECTS = [
    # id, maker fn, fps, owner, role, element, loop, notes, radius_units
    ("vfx_dawnbrand_arc", dawnbrand_frames, 16, "Elyra", "skill", "Radiance", False,
     "Dawnbrand Arc slash facing East; anticipation 2f, peak f4-5, dissipate 4f. Gold-white, straight rays + halo segment.", 118/48),
    ("vfx_dualblade_basic", dual_frames, 16, "Elyra", "basic", "Radiance(weak)", False,
     "Dual-blade basic: two staggered crossing crescents facing East; whiter/smaller than Dawnbrand.", 88/48),
    ("vfx_enemy_telegraph_circle", telegraph_frames, 10, "enemy", "telegraph", "none", False,
     "Radial AoE telegraph; drawn iso ellipse edge = exact hit radius. Shrinking inner ring = time left; f7 = lock snap. Play stretched to windup band (0.45-1.05s), hold/scale frames, never below 0.45s floor.", 128/48),
    ("vfx_hit_spark", hitspark_frames, 16, "Elyra", "contact", "Radiance", False,
     "Hit spark at contact point, burst biased +X (impact normal); rotate to strike direction. 14 sparks, gravity-lite.", 46/48),
    ("vfx_sanctuary_heal", heal_frames, 12, "world", "status", "sanctuary", True,
     "Sanctuary heal loop: white-crystal motes + gold ring/halo, stepped pillar. Loop-safe (mote phases wrap). Pivot = foot centre.", 72/48),
    ("vfx_boss_sweep", boss_frames, 14, "boss", "skill", "corruption", False,
     "Corrupted remnant boss sweep facing East; violet-black jagged body, crimson danger rim. Pair with telegraph cone before active frames.", 186/48),
]

def sheet(frames, cell):
    w, h = cell
    cols = min(len(frames), 6)
    rows = math.ceil(len(frames) / cols)
    img = Image.new("RGBA", (cols * w, rows * h), (0, 0, 0, 0))
    for i, fr in enumerate(frames):
        img.paste(Image.fromarray(fr), ((i % cols) * w, (i // cols) * h))
    return img, cols, rows

def battlefield(w, h, seed=7):
    """Muted cracked-stone/grass-ish bg for readability preview only."""
    r = np.random.default_rng(seed)
    img = np.zeros((h, w, 4), dtype=np.uint8)
    tile = 48
    for ty in range(0, h, tile):
        for tx in range(0, w, tile):
            base = np.array([104, 96, 82]) + r.integers(-14, 15, 3)
            if r.random() < 0.34:
                base = np.array([86, 104, 62]) + r.integers(-12, 13, 3)
            img[ty:ty+tile, tx:tx+tile, :3] = np.clip(base, 0, 255)
            img[ty:ty+tile, tx:tx+tile, 3] = 255
    noise = r.integers(-10, 11, (h, w, 1))
    img[:, :, :3] = np.clip(img[:, :, :3].astype(int) + noise, 0, 255)
    # cracks + tile seams
    for _ in range(w * h // 26000):
        x, y = int(r.integers(0, w)), int(r.integers(0, h))
        for _ in range(int(r.integers(14, 60))):
            if 0 <= x < w and 0 <= y < h:
                img[y, x, :3] = (58, 52, 44)
            x += int(r.integers(-2, 3)); y += int(r.integers(-1, 2))
    img[::tile, :, :3] = (70, 64, 54); img[:, ::tile, :3] = (70, 64, 54)
    return Image.fromarray(img)

def font(sz=15):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()

def main():
    manifest = {"set": "Eclipsia Ch1 VFX redo — maker E", "label": "FINAL CANDIDATE (awaiting QC verdict)",
                "ppu": 48, "filtering": "point/nearest, no compression, integer scale only",
                "seed": 20261226, "effects": []}
    peak_frames = {}
    for (eid, fn, fps, owner, role, element, loop, notes, radius_u) in EFFECTS:
        frames, cell, pivot = fn()
        frames = [quantize_alpha(f.copy()) for f in frames]
        sh, cols, rows = sheet(frames, cell)
        sh.save(os.path.join(OUT, f"{eid}_sheet.png"))
        # individual frames too (engine slicing convenience)
        fdir = os.path.join(OUT, "frames", eid)
        os.makedirs(fdir, exist_ok=True)
        for i, fr in enumerate(frames):
            Image.fromarray(fr).save(os.path.join(fdir, f"{eid}_{i:02d}.png"))
        # animated preview GIF on dark battlefield-ish bg
        bg = battlefield(cell[0], cell[1], seed=hash(eid) % 999)
        gif = []
        for fr in frames:
            im = bg.copy(); im.alpha_composite(Image.fromarray(fr))
            gif.append(im.convert("RGB"))
        gif[0].save(os.path.join(OUT, f"{eid}_preview.gif"), save_all=True,
                    append_images=gif[1:], duration=int(1000 / fps), loop=0)
        peak = {"vfx_dawnbrand_arc": 4, "vfx_dualblade_basic": 3,
                "vfx_enemy_telegraph_circle": 7, "vfx_hit_spark": 1,
                "vfx_sanctuary_heal": 3, "vfx_boss_sweep": 4}[eid]
        peak_frames[eid] = (frames, peak, cell)
        meta = {
            "id": eid, "owner": owner, "role": role, "element": element,
            "cell_px": list(cell), "frames": len(frames), "cols": cols, "rows": rows,
            "fps": fps, "duration_s": round(len(frames) / fps, 3), "loop": loop,
            "pivot_uv": [round(pivot[0], 4), round(pivot[1], 4)],
            "pivot_px_from_top_left": [round(pivot[0] * cell[0], 1), round(pivot[1] * cell[1], 1)],
            "ppu": 48, "radius_units": round(radius_u, 3),
            "facing": "East (+X); telegraph/heal ground-centred",
            "peak_frame": peak, "notes": notes,
            "reduced_flash_variant": "hold peak alpha at 170 step + drop rays/ring flash (registry note, not separate sheet)",
        }
        with open(os.path.join(OUT, f"{eid}.json"), "w") as fh:
            json.dump(meta, fh, indent=2)
        manifest["effects"].append(meta)
        print(eid, cell, len(frames), "frames @", fps, "fps")
    with open(os.path.join(OUT, "manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=2)

    # ---- master preview: every frame strip on dark / light / battlefield ----
    strip_w = 6 * 184 + 28
    rows_meta = []
    for (eid, fn, fps, *_rest) in EFFECTS:
        frames, peak, cell = peak_frames[eid]
        rows_meta.append((eid, frames, cell, fps))
    for bgname, bgfn in (("dark", lambda w, h: Image.new("RGBA", (w, h), (24, 22, 34, 255))),
                         ("light", lambda w, h: Image.new("RGBA", (w, h), (246, 244, 238, 255))),
                         ("battlefield", lambda w, h: battlefield(w, h, seed=11))):
        H = sum(208 for _ in rows_meta) + 46
        img = bgfn(strip_w, H)
        d = ImageDraw.Draw(img)
        tcol = (20, 18, 26, 255) if bgname == "light" else (245, 240, 225, 255)
        d.text((14, 10), f"Eclipsia Ch1 VFX redo (maker E) — FINAL CANDIDATE — {bgname} bg — frames left-to-right, nearest-neighbour",
               fill=tcol, font=font(17))
        y = 46
        for (eid, frames, cell, fps) in rows_meta:
            d.text((14, y + 2), f"{eid}  {cell[0]}x{cell[1]}  {len(frames)}f @{fps}fps", fill=tcol, font=font(15))
            for i, fr in enumerate(frames[:6]):
                thumb = Image.fromarray(fr)
                thumb.thumbnail((176, 176), Image.NEAREST)
                img.alpha_composite(thumb, (14 + i * 184, y + 24))
            if len(frames) > 6:
                d.text((strip_w - 76, y + 2), f"+{len(frames)-6} more", fill=tcol, font=font(14))
            y += 208
        img.convert("RGB").save(os.path.join(OUT, f"preview_frames_{bgname}.png"))

    # ---- peak-frame + small-size readability preview ----
    W2, H2 = 1500, 980
    img = Image.new("RGBA", (W2, H2), (24, 22, 34, 255))
    d = ImageDraw.Draw(img)
    d.text((16, 12), "Peak frames: dark | light | battlefield   +   50% / 25% small-size read (battlefield)",
           fill=(245, 240, 225, 255), font=font(18))
    y = 52
    for (eid, fn, fps, *_r) in EFFECTS:
        frames, peak, cell = peak_frames[eid]
        fr = Image.fromarray(frames[peak])
        d.text((16, y + 40), eid.replace("vfx_", ""), fill=(245, 240, 225, 255), font=font(15))
        x = 250
        for bgname, bgfn in (("dark", lambda: Image.new("RGBA", (220, 140), (24, 22, 34, 255))),
                             ("light", lambda: Image.new("RGBA", (220, 140), (246, 244, 238, 255))),
                             ("bf", lambda: battlefield(220, 140, seed=5))):
            tile = bgfn()
            t = fr.copy(); t.thumbnail((214, 134), Image.NEAREST)
            tile.alpha_composite(t, ((220 - t.width) // 2, (140 - t.height) // 2))
            img.paste(tile, (x, y)); x += 232
        for scale in (0.5, 0.25):
            tile = battlefield(220, 140, seed=5)
            t = fr.resize((max(int(cell[0] * scale), 8), max(int(cell[1] * scale), 8)), Image.NEAREST)
            tile.alpha_composite(t, ((220 - t.width) // 2, (140 - t.height) // 2))
            img.paste(tile, (x, y)); x += 232
        y += 152
    img.convert("RGB").save(os.path.join(OUT, "preview_peak_and_small.png"))
    print("previews done")

if __name__ == "__main__":
    main()
