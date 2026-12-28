#!/usr/bin/env python3
"""Eclipsia Ch1 VFX rework candidate pack. Pure 2D, SDF shapes quantized to
flat palette bands, hard alpha, 256 PPU. Recipe+seed checked in per
vfx-deep-merge procedural rule. Candidate only, not integrated, not final."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
SS = 2  # draw at half res, nearest-upscale -> 2px pixel clusters at 256 PPU
rng = np.random.default_rng(20261227)

def C(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (255,)
WHITE, ICE = C("FFFFFF"), C("EEF0F8")
GOLD_L, GOLD, GOLD_D = C("FFE08A"), C("E8B23E"), C("B0741C")
PLUM, INK = C("3A2642"), C("1E1626")
RED_L, RED, RED_D, RED_X = C("FF5448"), C("CD2028"), C("7A0E1A"), C("460812")
PUR_L, PUR, PUR_D, PUR_X = C("D65CFF"), C("802CC4"), C("3E1468"), C("180A28")
MINT = C("D8E8A8")

class Frame:
    def __init__(self, w, h):
        self.w, self.h = w // SS, h // SS
        self.a = np.zeros((self.h, self.w, 4), np.uint8)
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        self.x, self.y = xx.astype(float), yy.astype(float)
    def paint(self, mask, color):
        self.a[mask] = color
    def band(self, d, edges, colors):
        """d = signed distance-ish field; paint nested bands inside d<edges[0]."""
        for e, col in zip(edges, colors):  # widest/outermost first
            self.paint(d < e, col)
    def diamond(self, cx, cy, r, color, inner=None):
        d = np.abs(self.x - cx) + np.abs(self.y - cy) * 1.6
        self.paint(d < r, color)
        if inner: self.paint(d < r * 0.45, inner)
    def spikes(self, cx, cy, n, length, width, colors, rot=0.0, squash=0.62):
        for i in range(n):
            ang = rot + i * 2 * math.pi / n
            dx, dy = math.cos(ang), math.sin(ang) * squash
            # distance to segment centre->tip, tapered
            px, py = self.x - cx, self.y - cy
            t = np.clip((px * dx + py * dy) / max(length, 1), 0, 1)
            dist = np.hypot(px - dx * length * t, py - dy * length * t)
            wdt = width * (1 - t) + 0.6
            for k, col in enumerate(colors):  # dark wide first, bright core last
                self.paint(dist < wdt * (1 - 0.28 * k), col)
    def img(self):
        return Image.fromarray(self.a).resize((self.w * SS, self.h * SS), Image.NEAREST)

def arc(f, cx, cy, rx, ry, a0, a1, width, colors):
    nx, ny = (f.x - cx) / rx, (f.y - cy) / ry
    r = np.hypot(nx, ny)
    ang = np.arctan2(ny, nx)
    # angular distance to span [a0,a1] (a1>a0, span<2pi)
    rel = (ang - a0) % (2 * math.pi)
    span = a1 - a0
    inside = rel <= span
    taper = np.where(inside, np.sin(np.pi * np.clip(rel / span, 0, 1)) ** 0.6, 0)
    d = np.abs(r - 1.0) * rx - width * taper
    d = np.where(inside, d, 1e9)
    f.band(d, [3.2, 1.6, 0.2, -1.4], colors)

def ellipse_ring(f, cx, cy, rx, ry, width, colors):
    r = np.hypot((f.x - cx) / rx, (f.y - cy) / ry)
    f.band(np.abs(r - 1.0) * rx, [width, width * 0.62, width * 0.3], colors)

def ellipse_fill(f, cx, cy, rx, ry, colors):
    r = np.hypot((f.x - cx) / rx, (f.y - cy) / ry)
    f.band(r, [1.0, 0.82, 0.55], colors)

# ---------- effects ----------
def dawnbrand(i, n=10):
    f = Frame(512, 384); cx, cy = 128, 96; t = i / (n - 1)
    grow = min(1.0, t / 0.45); fade = 1.0 if t < 0.55 else 1 - (t - 0.55) / 0.45
    span = 0.5 + 2.2 * grow
    cols = [PLUM, GOLD_D, GOLD, GOLD_L] if fade > 0.4 else [PLUM, GOLD_D, GOLD, GOLD]
    arc(f, cx, cy, 52 + 38 * grow, 34 + 24 * grow, -0.4 - span / 2, -0.4 + span / 2,
        5.5 * fade + 1, cols)
    arc(f, cx, cy, 40 + 30 * grow, 26 + 19 * grow, math.pi - 0.4 - span / 2,
        math.pi - 0.4 + span / 2, 4.5 * fade + 1, cols)
    if 0.3 < t < 0.85:  # peak rays + white core shards
        f.spikes(cx, cy, 8, 30 + 55 * grow, 3.2, [GOLD_D, GOLD_L, WHITE], rot=0.4, squash=0.9)
        f.diamond(cx, cy, 13 * grow + 3, GOLD, WHITE)
        for k in range(6):
            a = k * math.pi / 3 + t * 2
            f.diamond(cx + math.cos(a) * 78 * grow, cy + math.sin(a) * 48 * grow,
                      6, GOLD_D, WHITE)
    if t >= 0.6:  # dissipating motes
        for k in range(14):
            a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(40, 105)
            f.diamond(cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.62,
                      rng.uniform(2, 4.5) * fade + 1, GOLD, GOLD_L)
    if t < 0.3:
        f.diamond(cx, cy, 5 + 14 * t / 0.3, GOLD_D, WHITE)
    return f

def ribbon(row, i, n=8):
    f = Frame(384, 320); cx, cy = 96, 80; t = i / (n - 1)
    grow = min(1.0, t / 0.4); fade = 1.0 if t < 0.6 else 1 - (t - 0.6) / 0.4
    flip = -1 if row == 1 else 1
    lift = [0, 0, -16, 0][row]
    # crescent: distance to arc, tapered, plus echo arc (second blade)
    span = 0.6 + 2.4 * grow
    base = -0.5 if flip > 0 else math.pi + 0.5
    cols = [PLUM, GOLD_D, GOLD, GOLD_L]
    arc(f, cx, cy + lift * grow, 34 + 46 * grow, 24 + 30 * grow,
        base - span / 2, base + span / 2, 6 * fade + 1, cols)
    arc(f, cx, cy + lift * grow, 26 + 38 * grow, 18 + 25 * grow,
        base - span / 2 + 0.35, base + span / 2 + 0.35, 3.5 * fade + 0.8,
        [PLUM, GOLD_D, ICE, WHITE])
    if row == 3 and t > 0.25:  # finisher spin ring
        ellipse_ring(f, cx, cy, 30 + 52 * grow, 19 + 33 * grow, 4 * fade + 1,
                     [PLUM, GOLD, GOLD_L])
    if 0.3 < t < 0.8:
        f.diamond(cx + flip * 62 * grow, cy + lift * grow - 18 * grow, 7, GOLD, WHITE)
    return f

def heal(i, n=10):
    f = Frame(512, 320); cx, cy = 128, 92; t = i / n
    pulse = 1 + 0.05 * math.sin(t * 2 * math.pi)
    ellipse_ring(f, cx, cy, 104 * pulse, 52 * pulse, 5, [PLUM, GOLD_D, GOLD_L])
    ellipse_ring(f, cx, cy, 84 * pulse, 42 * pulse, 3.4, [GOLD_D, GOLD, ICE])
    for k in range(8):  # rotating rune diamonds on ring
        a = k * math.pi / 4 + t * 2 * math.pi
        f.diamond(cx + math.cos(a) * 104 * pulse, cy + math.sin(a) * 52 * pulse,
                  6.5, GOLD_D, WHITE)
    for k in range(10):  # rising motes
        ph = (t + k / 10) % 1.0
        x = cx + math.sin(k * 2.4) * 70
        f.diamond(x, cy + 26 - ph * 78, 2 + 3 * (1 - ph), GOLD, MINT if k % 3 else WHITE)
    bob = math.sin(t * 2 * math.pi) * 4
    f.diamond(cx, cy - 34 + bob, 11, GOLD_D, WHITE)  # hovering shard
    f.diamond(cx, cy - 34 + bob, 5, WHITE)
    return f

def cleanse(i, n=10):
    f = Frame(640, 384); cx, cy = 160, 104; t = i / (n - 1)
    grow = min(1.0, t / 0.55)
    # corruption pool breaking up early
    if t < 0.75:
        shrink = 1 - t / 0.75
        ellipse_fill(f, cx, cy, 118 * shrink + 8, 56 * shrink + 4,
                     [PUR_X, PUR_D, PUR])
        for k in range(12):  # dull fragments fall (not sparkle)
            a = k * 2.399; rr = (30 + (k * 37) % 80) * shrink
            f.diamond(cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.5 + t * 26,
                      5 * shrink + 1.5, PUR_D, PUR_L if k % 4 == 0 else PUR)
    # expanding cleanse ring + inner gold wash edge
    ellipse_ring(f, cx, cy, 26 + 122 * grow, 13 + 61 * grow, 6,
                 [PLUM, GOLD_D, GOLD_L])
    ellipse_ring(f, cx, cy, 18 + 104 * grow, 9 + 52 * grow, 3.2,
                 [GOLD_D, GOLD, WHITE])
    if 0.25 < t < 0.9:
        f.spikes(cx, cy - 6, 12, 26 + 66 * grow, 3, [GOLD_D, GOLD_L, WHITE], rot=0.26, squash=0.85)
        f.diamond(cx, cy - 30 - 14 * grow, 12, GOLD, WHITE)
    if t > 0.6:  # normality returns: soft mint/gold motes
        for k in range(12):
            a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(30, 130)
            f.diamond(cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.5,
                      rng.uniform(2, 4), GOLD, MINT)
    return f

def hit(row, i, n=8):
    f = Frame(256, 256); cx, cy = 64, 64; t = i / (n - 1)
    grow = min(1.0, t / 0.3); fade = 1.0 if t < 0.5 else 1 - (t - 0.5) / 0.5
    if row == 0:  # directional hit burst
        f.spikes(cx, cy, 7, 14 + 40 * grow, 3.4 * fade + 0.8,
                 [PLUM, GOLD, WHITE], rot=-0.5)
        f.diamond(cx, cy, 8 * grow + 2, GOLD, WHITE)
    elif row == 1:  # crit cross-star + ring
        f.spikes(cx, cy, 4, 16 + 44 * grow, 5 * fade + 1, [PLUM, GOLD_D, GOLD_L, WHITE], rot=0)
        f.spikes(cx, cy, 4, 10 + 28 * grow, 3 * fade + 0.8, [GOLD_D, GOLD_L], rot=math.pi / 4)
        ellipse_ring(f, cx, cy, 12 + 34 * grow, 12 + 34 * grow, 3 * fade + 1,
                     [GOLD_D, GOLD_L, WHITE])
    elif row == 2:  # block fan deflected sideways
        for k in range(5):
            a = -0.9 + k * 0.45
            f.spikes(cx - 18, cy, 1, 20 + 30 * grow, 3 * fade + 0.8,
                     [PLUM, ICE, WHITE], rot=a)
        arc(f, cx - 26, cy, 30, 30, -1.1, 1.1, 4 * fade + 1, [PLUM, GOLD_D, ICE, WHITE])
    else:  # player hurt: inward red shards
        for k in range(8):
            a = k * math.pi / 4 + 0.39
            rr = 52 - 26 * grow
            f.diamond(cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.8,
                      7 * fade + 2, RED_D, RED_L)
        ellipse_ring(f, cx, cy, 30, 24, 3.4 * fade + 1, [RED_X, RED, RED_L])
    return f

def dash(row, i, n=8):
    f = Frame(512, 256); t = i / (n - 1)
    fade = 1.0 if t < 0.45 else 1 - (t - 0.45) / 0.55
    if row == 0:  # ground-hugging streaks
        for k in range(7):
            y = 34 + k * 10 + math.sin(k * 3.1) * 3
            x0 = 26 + (k % 3) * 22; length = (92 + (k * 53) % 56) * (0.4 + 0.6 * min(1, t / 0.35))
            px = f.x - x0
            taper = np.clip(1 - px / max(length, 1), 0, 1)
            d = np.abs(f.y - y) - (2.6 * taper * fade + 0.4)
            m = (px >= 0) & (px <= length)
            f.paint(m & (d < 1.6), PLUM); f.paint(m & (d < 0.4), GOLD)
            f.paint(m & (d < -0.9), ICE if k % 2 else WHITE)
        for k in range(6):
            f.diamond(40 + k * 34 + t * 30, 58 + math.sin(k * 2.2) * 16,
                      5 * fade + 1.5, GOLD_D, WHITE)
    else:  # shard afterimage stamps, quantised fade steps
        for s in range(4):
            cx = 44 + s * 46 + t * 30; cy = 62 - s * 3
            cols = [PLUM, GOLD_D, ICE, WHITE] if s == 3 else [PLUM, GOLD_D, GOLD, GOLD_L]
            sc = (0.45 + 0.18 * s) * fade + 0.15
            f.diamond(cx, cy - 22 * sc, 13 * sc + 2, cols[1], cols[3])
            f.diamond(cx - 15 * sc, cy, 9 * sc + 2, cols[1], cols[2])
            f.diamond(cx + 15 * sc, cy + 4 * sc, 9 * sc + 2, cols[1], cols[2])
            ellipse_ring(f, cx, cy + 20 * sc, 24 * sc + 3, 9 * sc + 2, 2.6, cols[:3])
    return f

def boss(row, i, n=8):
    f = Frame(640, 384); cx, cy = 160, 104
    # cols 0-3 telegraph fill/warn/lock/hold, 4-5 impact, 6-7 dissipate
    def shape_mask(scale=1.0):
        if row == 0:  # sweep sector facing right, iso ellipse
            nx, ny = (f.x - cx + 60) / (150 * scale), (f.y - cy) / (76 * scale)
            r = np.hypot(nx, ny); ang = np.arctan2(ny, nx)
            return (r < 1.0) & (np.abs(ang) < 0.85), r
        nx, ny = (f.x - cx) / (132 * scale), (f.y - cy) / (66 * scale)
        r = np.hypot(nx, ny)
        return r < 1.0, r
    mask, r = shape_mask()
    if i <= 3:
        fill_r = [0.35, 0.65, 0.92, 1.0][i]
        f.paint(mask, RED_X)
        f.paint(mask & (r < fill_r), RED_D)
        f.paint(mask & (r < fill_r * 0.72), RED)
        edge, _ = shape_mask(1.0); inner, _ = shape_mask(0.94)
        f.paint(edge & ~inner, RED_L if i >= 2 else RED)  # lock snap bright edge
        if i == 3:
            f.spikes(cx, cy, 8, 60, 2.6, [RED_D, RED_L], rot=0.2)
    elif i <= 5:
        grow = 1.0 if i == 4 else 0.92
        m2, r2 = shape_mask(grow)
        f.paint(m2, PUR_X); f.paint(m2 & (r2 < 0.8), PUR_D)
        f.paint(m2 & (r2 < 0.52), PUR); f.paint(m2 & (r2 < 0.26), PUR_L)
        f.spikes(cx, cy, 10 if row else 8, 96 if i == 4 else 74, 4.2,
                 [PUR_D, PUR, PUR_L], rot=0.31)
        for k in range(14):  # corruption shards thrown out
            a = k * 2.399; rr = 70 + (k * 41) % 80
            f.diamond(cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.5,
                      6 if i == 4 else 4, PUR_D, PUR_L)
        if i == 4:
            f.diamond(cx, cy, 17, PUR, WHITE if row == 1 else PUR_L)
    else:
        fade = 1.0 if i == 6 else 0.55
        m2, r2 = shape_mask(0.9 * fade + 0.1)
        f.paint(m2 & (r2 > 0.55), PUR_X); f.paint(m2 & (r2 > 0.78), PUR_D)
        for k in range(16):
            a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(24, 128)
            f.diamond(cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.5,
                      rng.uniform(2, 5) * fade + 1, PUR_D, PUR)
    return f

SHEETS = [
    ("vfx_dawnbrand_arc_sheet.png", 512, 384, 1, 10, 16, lambda r, i: dawnbrand(i),
     "one-shot rotate to facing; anticipation f0-2, peak f4, dissipate f6-9"),
    ("vfx_dual_blade_ribbons_sheet.png", 384, 320, 4, 8, 20, ribbon,
     "rows combo1/combo2-mirror/combo3-rising/finisher-spin; peak f3; echo ribbon = second blade"),
    ("vfx_heal_ring_sheet.png", 512, 320, 1, 10, 12, lambda r, i: heal(i),
     "loop; foot-centre pivot; rune ring + rising motes + hovering shard"),
    ("vfx_sanctuary_cleanse_sheet.png", 640, 384, 1, 10, 12, lambda r, i: cleanse(i),
     "one-shot; corruption pool breaks into dull falling fragments, gold ring expands, normality motes"),
    ("vfx_hit_spark_sheet.png", 256, 256, 4, 8, 24, hit,
     "rows hit/crit/block/player-hurt; peak f2; contact pivot centre"),
    ("vfx_dash_trail_sheet.png", 512, 256, 2, 8, 20, dash,
     "rows ground streaks/shard afterimage stamps; play behind Elyra, flip X by facing"),
    ("vfx_boss_sweep_slam_sheet.png", 640, 384, 2, 8, 12, boss,
     "rows sweep sector/slam circle; cols0-3 red telegraph fill/warn/lock/hold, 4-5 purple impact, 6-7 dissipate; drawn==true, scale uniformly"),
]

def main():
    manifest = {"ppu": 256, "alpha": "hard 0/255 only", "status":
        "candidate rework (maker pass; independent QC + in-engine playtest + device VFX/telegraph proof owed; NOT final, NOT integrated)",
        "colour_language": {"white_crystal": "#FFFFFF/#EEF0F8",
            "gold_radiance": "#FFE08A/#E8B23E/#B0741C", "plum_outline": "#3A2642",
            "red_danger_only": "#FF5448/#CD2028/#7A0E1A/#460812",
            "purple_corruption_only": "#D65CFF/#802CC4/#3E1468/#180A28",
            "mint_accent": "#D8E8A8 heal/cleanse motes only"},
        "generator": "make_vfx_rework.py (seed 20261227)", "effects": []}
    qc = {}
    peaks = []
    for name, cw, ch, rows, cols, fps, fn, note in SHEETS:
        sheet = Image.new("RGBA", (cw * cols, ch * rows), (0, 0, 0, 0))
        frames = []
        for r in range(rows):
            for i in range(cols):
                fr = fn(r, i).img()
                sheet.paste(fr, (i * cw, r * ch)); frames.append(fr)
        sheet.save(os.path.join(OUT, name))
        manifest["effects"].append({"file": name, "cell_px": [cw, ch],
            "cell_world_units": [cw / 256, ch / 256], "rows": rows, "cols": cols,
            "fps": fps, "pivot": [0.5, 0.5], "note": note})
        a = np.array(sheet)
        alpha = sorted(np.unique(a[..., 3]).tolist())
        opaque = a[..., 3] == 255
        cols_used = len(np.unique(a[opaque].reshape(-1, 4), axis=0))
        def count(hexs):
            tot = 0
            for h in hexs:
                c = np.array(C(h)[:3])
                tot += int((opaque & np.all(a[..., :3] == c, axis=2)).sum())
            return tot
        per_frame, margins, empty = [], [], 0
        for fr in frames:
            fa = np.array(fr)[..., 3] == 255
            per_frame.append(int(fa.sum()))
            if not fa.any(): empty += 1; margins.append(0); continue
            ys, xs = np.where(fa)
            margins.append(int(min(xs.min(), ys.min(), cw - 1 - xs.max(), ch - 1 - ys.max())))
        qc[name] = {"alpha_values": alpha, "colours": cols_used,
            "red_px": count(["FF5448", "CD2028", "7A0E1A", "460812"]),
            "purple_px": count(["D65CFF", "802CC4", "3E1468", "180A28"]),
            "empty_frames": empty, "min_margin_px": min(margins),
            "opaque_px_per_frame_min": min(per_frame),
            "opaque_px_per_frame_max": max(per_frame)}
        peak_idx = {'vfx_dawnbrand_arc_sheet.png':4,'vfx_dual_blade_ribbons_sheet.png':3,'vfx_heal_ring_sheet.png':2,'vfx_sanctuary_cleanse_sheet.png':5,'vfx_hit_spark_sheet.png':10,'vfx_dash_trail_sheet.png':3,'vfx_boss_sweep_slam_sheet.png':12}[name]
        peaks.append((name, frames[peak_idx]))
        print(name, qc[name])
    json.dump(manifest, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    # contact sheets: peak frame per effect + full strip of dawnbrand/boss
    for bg_name, bg in [("white", (255, 255, 255)), ("dark", (24, 20, 34)),
                        ("grayscale", (128, 128, 128))]:
        W, H = 1280, 1024
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        x = y = 16; row_h = 0
        for name, fr in peaks:
            thumb = fr.copy(); thumb.thumbnail((400, 300), Image.NEAREST)
            if bg_name == "grayscale":
                g = thumb.convert("RGBA"); gray = g.convert("L").convert("RGBA")
                gray.putalpha(g.split()[3]); thumb = gray
            if x + thumb.width > W - 16:
                x = 16; y += row_h + 34; row_h = 0
            img.paste(thumb, (x, y), thumb)
            d.text((x, y + thumb.height + 4), name.replace("vfx_", "").replace("_sheet.png", ""),
                   fill=(0, 0, 0) if bg_name == "white" else (255, 255, 255))
            x += thumb.width + 24; row_h = max(row_h, thumb.height)
        img.save(os.path.join(OUT, f"contact-{bg_name}.png"))
    print("done")

if __name__ == "__main__":
    main()
