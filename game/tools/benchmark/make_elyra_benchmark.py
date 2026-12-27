#!/usr/bin/env python3
"""Elyra character benchmark sprite (CANDIDATE, not final).
Deterministic PIL construction. Canvas 128x160, foot pivot (64,148),
display scale 1.0, visible height ~84px (fits 92px Briarford door),
iso 3/4 south-east gameplay view, light top-left.
Identity LOCKED (art bible s3): short white bob, red eyes/gems only,
thin gold halo + round gold ear units, hood-down tattered black cloak,
purple scarf/lining ONLY, black armour dress, mechanical gloves/boots,
white crystal shards on a SEPARATE layer (never baked), no blue outfit.
Richness target: Neonyne-approved benchmark illustration translated to
gameplay scale with palette discipline (<40 colours, binary alpha).
"""
from PIL import Image, ImageDraw, ImageFilter
import os

W, H = 128, 160
PIVOT = (64, 148)
OUT = os.path.join(os.path.dirname(__file__), "..", "..",
                   "assets", "characters", "benchmark")

def C(h):
    return tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) + (255,)

# Palette: house/tree family outline + warm golds shared; rest Elyra ramps.
P = {
    "out":   C("#241a20"),  # shared outline
    "blk0":  C("#1d1620"), "blk1": C("#2e2430"), "blk2": C("#453a4a"),
    "blk3":  C("#65586b"), "rim":  C("#8a7a8c"),   # black costume value steps
    "pur0":  C("#3d1a5e"), "pur1": C("#5b2a86"), "pur2": C("#7d3fb0"),
    "pur3":  C("#a05fc4"),                          # scarf/lining ONLY
    "gold0": C("#8a5a1d"), "gold1": C("#c98f2e"), "gold2": C("#e8b45a"),
    "gold3": C("#f6d98a"),                          # shared warm light
    "hair0": C("#9aa0bd"), "hair1": C("#c9cde0"), "hair2": C("#eef0f7"),
    "hair3": C("#ffffff"),
    "skin0": C("#d99a7a"), "skin1": C("#f2c9a8"), "skin2": C("#fbe3cc"),
    "red0":  C("#7a0e24"), "red1": C("#d81f3c"), "red2": C("#ff6e5a"),
    "cry0":  C("#aab2cc"), "cry1": C("#d8dce9"), "cry2": C("#ffffff"),
    "cry3":  C("#f6ecd2"),  # warm facet on white crystal
}

class Canvas:
    def __init__(self):
        self.im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
    def poly(self, pts, col):
        self.d.polygon(pts, fill=P[col])
    def ell(self, box, col):
        self.d.ellipse(box, fill=P[col])
    def rect(self, box, col):
        self.d.rectangle(box, fill=P[col])
    def line(self, pts, col, w=1):
        self.d.line(pts, fill=P[col], width=w, joint="curve")
    def px(self, x, y, col):
        if 0 <= x < W and 0 <= y < H:
            self.im.putpixel((x, y), P[col])
    def thick(self, pts, col, w):
        # polyline with round joints via stamped discs (deliberate clusters)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(abs(x1-x0), abs(y1-y0), 1)
            for i in range(n+1):
                x = round(x0 + (x1-x0)*i/n); y = round(y0 + (y1-y0)*i/n)
                r = w//2
                self.d.ellipse([x-r, y-r, x+r, y+r], fill=P[col])
    def outlined(self):
        """1px selective outline (#241a20) around silhouette."""
        alpha = self.im.split()[3]
        grown = alpha.filter(ImageFilter.MaxFilter(3))
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        base.paste(Image.new("RGBA", (W, H), P["out"]), (0, 0), grown)
        base.alpha_composite(self.im)
        self.im = base
        self.d = ImageDraw.Draw(self.im)
        return self.im

def halo(c, dy, front):
    # thin gold ellipse ring, tilted for SE view; back arc / front arc
    cx, cy, rx, ry = 67, 69+dy, 16, 3
    pts = []
    import math
    rng = range(180, 361) if not front else range(0, 181)
    for a in rng:
        t = math.radians(a)
        pts.append((cx + rx*math.cos(t), cy + ry*math.sin(t) - 1*math.cos(t)))
    c.line(pts, "gold0", 2)
    hi = [p for p in pts if p[0] < cx+2]
    if hi:
        c.line(hi, "gold3" if not front else "gold2", 1)

def draw_body(pose):
    bob, sway = pose["bob"], pose["sway"]
    c = Canvas()
    halo(c, bob, front=False)
    s = sway
    # ---- tattered cloak wings (purple lining inside, gold front trim) ----
    cloak_l = [(57,94+bob),(46,98+bob),(35,110+bob),(27,124+bob),(36,125+bob),
               (26+s,138+bob),(38,134+bob),(35+s,145+bob),(45,138+bob),
               (47,143+bob),(53,132+bob),(55,112+bob)]
    cloak_r = [(79,95+bob),(90,99+bob),(99,111+bob),(105,125+bob),(97,126+bob),
               (104+s,139+bob),(93,135+bob),(96+s,144+bob),(87,137+bob),
               (84,142+bob),(79,130+bob),(78,110+bob)]
    c.poly(cloak_l, "blk1"); c.poly(cloak_r, "blk0")
    c.poly([(52,104+bob),(43,114+bob),(37,130+bob),(43,130+bob),(41,140+bob),
            (50,132+bob),(53,116+bob)], "pur1")
    c.poly([(81,106+bob),(89,116+bob),(93,131+bob),(87,131+bob),(89,140+bob),
            (82,131+bob),(80,115+bob)], "pur0")
    c.line([(50,106+bob),(42,118+bob),(40,134+bob)], "pur3", 1)
    c.line([(83,108+bob),(89,120+bob),(90,134+bob)], "pur2", 1)
    c.line([(48,99+bob),(37,111+bob),(30,123+bob)], "rim", 1)
    c.line([(45,104+bob),(39,120+bob),(37,133+bob)], "blk3", 1)
    c.line([(89,101+bob),(97,112+bob),(102,124+bob)], "blk2", 1)
    c.line([(53,110+bob),(51,126+bob)], "blk2", 1)
    c.line([(54,112+bob),(52,128+bob),(49,139+bob)], "gold1", 1)
    c.line([(79,112+bob),(81,128+bob),(84,138+bob)], "gold0", 1)
    # ---- hood down behind left shoulder ----
    c.poly([(45,92+bob),(53,87+bob),(62,90+bob),(63,97+bob),(54,101+bob),
            (46,99+bob)], "blk2")
    c.poly([(49,92+bob),(56,90+bob),(59,94+bob),(54,97+bob),(49,96+bob)], "pur1")
    c.line([(46,93+bob),(53,88+bob),(60,90+bob)], "rim", 1)
    # ---- legs: bare thighs + thigh-high mechanical boots ----
    def leg(hip, knee, ankle, toe, near):
        skin, boot, hi = ("skin1", "blk1", "blk3") if near else ("skin0", "blk0", "blk2")
        c.thick([hip, knee], skin, 7)
        c.line([(hip[0]-3,hip[1]+4),(hip[0]+3,hip[1]+5)], "blk0", 2)  # thigh strap
        c.px(hip[0]+2, hip[1]+5, "red1")
        c.thick([knee, ankle], boot, 7)
        c.line([(knee[0]-3, knee[1]), (ankle[0]-3, ankle[1])], hi, 1)
        c.ell([knee[0]-4, knee[1]-3, knee[0]+4, knee[1]+4], "blk2" if near else "blk1")
        c.px(knee[0], knee[1], "gold2"); c.px(knee[0]-1, knee[1], "gold1")
        for t in (0.3, 0.55, 0.8):
            x = round(knee[0]+(ankle[0]-knee[0])*t); y = round(knee[1]+(ankle[1]-knee[1])*t)
            c.line([(x-4, y), (x, y+2), (x+4, y)], "gold1" if near else "gold0", 1)
        ax, ay = ankle
        c.poly([(ax-4, ay-2), (ax+4, ay-2), (toe[0], toe[1]-3), (toe[0], toe[1]),
                (ax-4, toe[1])], boot)
        c.line([(ax-4, ay+1), (toe[0]-1, toe[1]-4)], "gold1", 1)
        c.px(ax+1, ay, "red1")
        for i in range(3):
            c.px(ax-2+i*4, toe[1], "blk3")
    leg((59,116+bob), pose["legL"][0], pose["legL"][1], pose["legL"][2], near=False)
    leg((75,116+bob), pose["legR"][0], pose["legR"][1], pose["legR"][2], near=True)
    # ---- armour dress ----
    c.poly([(57,97+bob),(79,97+bob),(77,112+bob),(59,112+bob)], "blk1")
    c.poly([(57,97+bob),(66,95+bob),(64,112+bob),(59,112+bob)], "blk2")
    c.ell([61,99+bob,72,108+bob], "blk2")
    c.line([(61,101+bob),(66,99+bob),(72,101+bob)], "rim", 1)
    c.line([(59,108+bob),(68,111+bob),(77,108+bob)], "gold1", 1)
    c.poly([(68,101+bob),(70,104+bob),(68,107+bob),(66,104+bob)], "red1")
    c.px(68, 103+bob, "red2")
    for x in (59, 63, 74, 77):
        c.px(x, 99+bob, "gold2")
    c.rect([58,111+bob,78,114+bob], "blk0")
    c.rect([66,111+bob,71,114+bob], "gold2"); c.px(68,112+bob,"red0")
    c.poly([(55,114+bob),(65,114+bob),(62,122+bob),(54,120+bob)], "blk1")
    c.poly([(71,114+bob),(81,114+bob),(82,121+bob),(73,122+bob)], "blk0")
    c.line([(55,119+bob),(63,121+bob)], "gold1", 1)
    c.line([(72,121+bob),(82,120+bob)], "gold0", 1)
    c.px(59,117+bob,"red1"); c.px(77,117+bob,"red0")
    c.poly([(64,114+bob),(72,114+bob),(70,128+bob),(67,132+bob),(65,126+bob)], "blk1")
    c.line([(65,116+bob),(66,125+bob),(67,130+bob)], "gold2", 1)
    c.line([(71,116+bob),(70,127+bob)], "gold0", 1)
    c.px(68,121+bob,"gold3"); c.px(68,126+bob,"gold1")
    # ---- arms: pauldrons + segmented gauntlets ----
    def arm(sh, el, hand, near):
        base, hi = ("blk1", "blk3") if near else ("blk0", "blk2")
        c.thick([sh, el], base, 6)
        c.thick([el, hand], base, 6)
        c.line([(sh[0]-3, sh[1]), (el[0]-3, el[1]), (hand[0]-2, hand[1])], hi, 1)
        c.ell([sh[0]-5, sh[1]-4, sh[0]+5, sh[1]+4], "blk2" if near else "blk1")
        c.line([(sh[0]-5, sh[1]-1), (sh[0], sh[1]-4), (sh[0]+5, sh[1]-1)], "gold2", 1)
        c.px(sh[0], sh[1], "red1" if near else "red0")
        for t in (0.35, 0.65):
            x = round(el[0]+(hand[0]-el[0])*t); y = round(el[1]+(hand[1]-el[1])*t)
            c.line([(x-3, y), (x+3, y)], "gold1" if near else "gold0", 1)
        hx, hy = hand
        c.ell([hx-3, hy-2, hx+3, hy+3], base)
        for i, dx in enumerate((-3, -1, 1, 3)):
            c.line([(hx+dx, hy+2), (hx+dx, hy+5-(i%2))], base, 1)
            c.px(hx+dx, hy+5-(i%2), "rim")
    arm((55,100+bob), pose["armL"][0], pose["armL"][1], near=False)
    arm((82,101+bob), pose["armR"][0], pose["armR"][1], near=True)
    # ---- purple scarf wrap + long front drape ----
    c.poly([(57,91+bob),(78,90+bob),(80,97+bob),(68,100+bob),(56,97+bob)], "pur2")
    c.line([(58,93+bob),(68,91+bob),(78,93+bob)], "pur3", 1)
    c.line([(59,97+bob),(68,99+bob),(79,96+bob)], "pur0", 1)
    dx_ = 74 + sway
    c.poly([(70,97+bob),(79,96+bob),(dx_+3,122+bob),(dx_,131+bob),
            (dx_-4,124+bob),(69,108+bob)], "pur1")
    c.line([(72,99+bob),(dx_-1,120+bob)], "pur3", 1)
    c.line([(76,99+bob),(dx_+2,118+bob)], "pur0", 1)
    c.line([(70,108+bob),(77,107+bob)], "pur2", 1)
    c.line([(71,117+bob),(77,116+bob)], "pur2", 1)
    # ---- head: white bob, SE face, gold ear units ----
    hy = bob
    c.poly([(54,74+hy),(61,69+hy),(73,69+hy),(82,74+hy),(84,84+hy),(81,94+hy),
            (78,89+hy),(77,95+hy),(72,90+hy),(65,95+hy),(60,90+hy),
            (56,96+hy),(52,89+hy),(52,79+hy)], "hair1")
    c.poly([(54,74+hy),(61,69+hy),(69,69+hy),(63,75+hy),(55,80+hy),(52,86+hy),
            (52,79+hy)], "hair2")
    c.poly([(60,78+hy),(75,77+hy),(79,82+hy),(77,90+hy),(71,94+hy),
            (65,93+hy),(60,87+hy)], "skin1")
    c.poly([(60,78+hy),(66,77+hy),(65,93+hy),(60,87+hy)], "skin2")
    c.poly([(75,82+hy),(79,82+hy),(77,90+hy),(73,92+hy)], "skin0")
    c.poly([(55,77+hy),(62,71+hy),(75,71+hy),(81,77+hy),(78,82+hy),(75,77+hy),
            (72,83+hy),(68,77+hy),(65,84+hy),(61,78+hy),(58,84+hy),(55,80+hy)], "hair2")
    c.line([(58,74+hy),(66,72+hy),(75,73+hy)], "hair3", 1)
    c.poly([(54,79+hy),(58,79+hy),(57,91+hy),(54,95+hy),(52,88+hy)], "hair1")
    c.poly([(78,79+hy),(82,82+hy),(81,92+hy),(78,95+hy),(77,86+hy)], "hair0")
    c.line([(55,82+hy),(55,90+hy)], "hair0", 1)
    c.line([(62,73+hy),(60,78+hy)], "hair0", 1)
    c.line([(71,72+hy),(73,77+hy)], "hair1", 1)
    c.line([(80,84+hy),(80,91+hy)], "hair1", 1)
    for ex, ey, wdt in ((65, 85+hy, 4), (74, 85+hy, 3)):
        c.rect([ex, ey, ex+wdt-1, ey+3], "red1")
        c.line([(ex-1, ey-1), (ex+wdt, ey-1)], "out", 1)
        c.px(ex+1, ey+1, "red2"); c.px(ex+1, ey, "hair3")
        c.line([(ex-1, ey-3), (ex+wdt-1, ey-4)], "hair0", 1)
    c.px(71, 89+hy, "skin0")
    c.line([(68,92+hy),(71,92+hy)], "red0", 1)
    c.px(62, 89+hy, "skin0"); c.px(77, 89+hy, "skin0")
    def ear(cx, cy, r):
        c.ell([cx-r, cy-r, cx+r, cy+r], "gold1")
        c.ell([cx-r+2, cy-r+2, cx+r-2, cy+r-2], "gold2")
        c.ell([cx-2, cy-2, cx+2, cy+2], "gold0")
        c.px(cx, cy, "red1"); c.px(cx-1, cy-1, "gold3")
        c.px(cx, cy-r-1, "gold2")
    ear(53, 84+hy, 5)
    ear(82, 86+hy, 4)
    halo(c, bob, front=True)
    return c.outlined()

def draw_shards():
    """Separate white crystal shard layer, same canvas/pivot. Never baked."""
    c = Canvas()
    shards = [  # (cx, cy, length, width, angle_deg) countable, clear of face/core
        (30, 92, 16, 6, 35), (102, 86, 20, 8, -30), (110, 98, 14, 6, -55),
        (24, 118, 18, 7, 40), (108, 124, 18, 6, -40), (38, 70, 11, 5, 25),
        (96, 64, 12, 5, -20),
    ]
    import math
    for cx, cy, ln, wd, ang in shards:
        t = math.radians(ang)
        dx, dy = math.sin(t), -math.cos(t)      # long axis
        px_, py_ = math.cos(t), math.sin(t)     # short axis
        tip  = (cx + dx*ln//1, cy + dy*ln//1)
        base = (cx - dx*ln*0.55, cy - dy*ln*0.55)
        lft  = (cx + px_*wd, cy + py_*wd)
        rgt  = (cx - px_*wd, cy - py_*wd)
        c.poly([tip, lft, base], "cry2")        # lit facet
        c.poly([tip, base, rgt], "cry1")        # shade facet
        c.poly([(cx, cy), lft, base], "cry3")   # warm facet
        c.line([tip, (cx, cy), base], "cry0", 1)  # facet ridge
        c.px(int(tip[0]), int(tip[1]), "cry2")
    # tiny sparkles
    for x, y in ((44, 82), (92, 108), (34, 104)):
        c.px(x, y, "cry2"); c.px(x-1, y, "cry1"); c.px(x+1, y, "cry1")
        c.px(x, y-1, "cry1"); c.px(x, y+1, "cry1")
    return c.outlined()

POSES = {
    "elyra_benchmark_idle_se": dict(
        bob=0, sway=0,
        legL=((57,126),(55,140),(63,146)), legR=((76,126),(77,140),(86,146)),
        armL=((49,111),(46,122)), armR=((88,112),(90,123))),
    "elyra_benchmark_walk_se_0": dict(
        bob=1, sway=-1,
        legL=((55,125),(52,139),(59,145)), legR=((79,125),(81,139),(90,146)),
        armL=((51,111),(50,122)), armR=((86,111),(84,121))),
    "elyra_benchmark_walk_se_1": dict(
        bob=0, sway=1,
        legL=((58,126),(58,140),(66,146)), legR=((73,125),(71,138),(78,144)),
        armL=((48,111),(45,121)), armR=((89,112),(92,123))),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, pose in POSES.items():
        draw_body(pose).save(os.path.join(OUT, name + ".png"))
        print(name, "saved")
    draw_shards().save(os.path.join(OUT, "elyra_benchmark_shards.png"))
    print("elyra_benchmark_shards saved; pivot", PIVOT)
