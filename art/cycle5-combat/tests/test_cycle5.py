#!/usr/bin/env python3
"""Cycle-5 combat acceptance (headless proxy, NOT in-engine/device).

1. Checker parity: simulate Core TelegraphFillPattern as written in the
   copy (formula pinned by source check) - every tier must actually
   contain dark cells (cycle-4 (x+y) parity gave Light/Standard zero).
2. Fill contrast per tier with the tones that tier really draws.
3. Drawn = strike: replicate WriteOutline + Contains (incl. ArcHitTest
   point-blank) and sample point-in-polygon vs Contains for all shapes,
   rotations, wall-clip; mismatch only inside chord-sagitta band.
Fails on the cycle-4 copy (no Core pattern / parity defect)."""
import math, os, re, sys
import numpy as np
ROOT = os.environ.get("ECLIPSIA_ROOT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "copy"))
def read(p): return open(os.path.join(ROOT, p)).read()
vol = read("Assets/Core/Combat/TelegraphVolume.cs")
view = read("Assets/Presentation/TelegraphView.cs")
selft = read("Assets/Core/Combat/TelegraphVolumeSelfTests.cs")
fails = []
def check(name, ok, detail):
    print(("PASS " if ok else "FAIL ") + name + " " + detail)
    if not ok: fails.append(name)

# ---- source pins: pattern single-sourced in Core, parity decorrelated
check("core_pattern_exists", "class TelegraphFillPattern" in vol
      and "IsDarkCell" in vol, "TelegraphFillPattern in Core")
check("parity_decorrelated_formula",
      "((x + (y >> 1)) & 1) == 1" in vol, "(x + (y>>1)) & 1")
check("view_consumes_core_pattern",
      "TelegraphFillPattern.ToneScale" in view
      and "TelegraphFillPattern.Alpha" in view
      and "((x + y) & 1)" not in view
      and "int[,] bayer" not in view, "no view-local bayer/parity")
check("selftest_pins_parity",
      "TelegraphFillPattern.IsDarkCell" in selft
      and '" fill checker dark share out of [1/3, 2/3]: "' in selft
      and "minor * 3 < wOn" in selft
      and "darkCells * 3 < on" in selft,
      "C# self-test pins dark share/windows")
check("bayer_threshold_exact",
      "(Bayer[y & 3, x & 3] + 0.5f) / 16f" in vol
      and "{ 0, 8, 2, 10 }" in vol
      and "{ 15, 7, 13, 5 }" in vol, "Bayer matrix + threshold pinned")

# ---- simulate pattern exactly as Core defines it
BAYER = [[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
def is_on(x, y, cov): return (BAYER[y & 3][x & 3] + 0.5) / 16 < cov
def is_dark_new(x, y): return ((x + (y >> 1)) & 1) == 1
def is_dark_old(x, y): return ((x + y) & 1) == 1
TIERS = [("Light", .17), ("Standard", .33), ("Heavy", .61),
         ("Signature", .78)]
# coverages pinned against Core tier styles
for name, cov in TIERS:
    check(f"coverage_{name}_pinned", f"({cov:.2f}f," in vol
          or f"({cov}f," in vol, f"coverage={cov}")
for name, cov in TIERS:
    on = [(x, y) for y in range(16) for x in range(16) if is_on(x, y, cov)]
    dark = sum(is_dark_new(x, y) for x, y in on)
    old = sum(is_dark_old(x, y) for x, y in on)
    check(f"parity_{name}_dark_share", 1/3 <= dark/len(on) <= 2/3,
          f"dark {dark}/{len(on)}={dark/len(on):.3f} (cycle-4 parity: {old})")
    worst = 1.0
    for oy in range(16):
        for ox in range(16):
            w = [(x, y) for y in range(oy, oy+4) for x in range(ox, ox+4)
                 if is_on(x, y, cov)]
            d = sum(is_dark_new(x, y) for x, y in w)
            worst = min(worst, min(d, len(w)-d)/len(w))
    check(f"parity_{name}_4x4_window_minor>=1/3", worst >= 1/3 - 1e-9,
          f"worst minor share={worst:.3f} every phase offset")

# ---- contrast with tones each tier really draws (progress-0 alpha)
def const(n):
    m = re.search(n + r"\s*=\s*([\d.]+)f", vol); return float(m.group(1))
fill = tuple(const("Fill" + c) for c in "RGB")
scale, cap = const("FillDarkCellScale"), const("FillAlphaCap")
def lin(c):
    c = np.asarray(c, float)
    return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)
def lum(c):
    l = lin(c); return float(.2126*l[0] + .7152*l[1] + .0722*l[2])
def con(a, b):
    x, y = lum(a), lum(b); return (max(x, y)+.05)/(min(x, y)+.05)
def hexc(h): return tuple(int(h[i:i+2], 16)/255 for i in (1, 3, 5))
G = {"marble": hexc("#E8E0CC"), "dark": hexc("#38312A"),
     "grass": hexc("#5A7A3A"), "corruption": hexc("#6B2FA0"),
     "white": (1, 1, 1), "near_black": hexc("#17141A")}
a = cap * 0.80
def comp(c, alpha, g): return tuple(alpha*np.asarray(c)+(1-alpha)*np.asarray(g))
for name, cov in TIERS:
    hue = (0.85, 0.08, 0.35) if name == "Signature" else fill
    on = [(x, y) for y in range(16) for x in range(16) if is_on(x, y, cov)]
    tones = {is_dark_new(x, y) for x, y in on}  # tones actually drawn
    worst = 9
    for g in G.values():
        cells = [comp(tuple((scale if d else 1)*v for v in hue), a, g)
                 for d in tones]
        area = max([con(c, g) for c in cells] +
                   [con(cells[0], cells[1])] if len(cells) == 2 else
                   [con(c, g) for c in cells])
        worst = min(worst, area)
    check(f"fill_area_{name}>=1.4", worst >= 1.4 and len(tones) == 2,
          f"worst={worst:.3f} tones_drawn={len(tones)}")

# ---- drawn = strike sampling (replica of WriteOutline/Contains)
PR, SEG, PB = 0.3, 96, 0.25
def arc(cx, cy, r, start, sweep, seg, include_end):
    steps = seg if include_end else seg - 1
    return [(cx + math.cos(start + sweep*i/seg)*r,
             cy + math.sin(start + sweep*i/seg)*r)
            for i in range(steps + 1)]
def outline(shape, d, reach=0, arc_deg=0, hw=0, inner=0, length=0):
    if shape == "Circle":
        return arc(0, 0, reach+PR, 0, 2*math.pi, SEG, False), None
    if shape == "Ring":
        outer = arc(0, 0, reach+PR, 0, 2*math.pi, SEG, False)
        hole = arc(0, 0, inner-PR, 0, -2*math.pi, SEG, False) \
            if inner-PR > 0.001 else None
        return outer, hole
    if shape == "Line":
        px, py = -d[1], d[0]; h = hw + PR
        back = (-d[0]*PR, -d[1]*PR)
        front = (d[0]*(length+PR), d[1]*(length+PR))
        return [(back[0]-px*h, back[1]-py*h), (front[0]-px*h, front[1]-py*h),
                (front[0]+px*h, front[1]+py*h),
                (back[0]+px*h, back[1]+py*h)], None
    # Cone
    drawn, pblank = reach + PR, PR + PB
    half = math.radians(arc_deg) / 2
    if arc_deg >= 360 or drawn <= pblank:
        return arc(0, 0, max(drawn, pblank), 0, 2*math.pi, SEG, False), None
    facing = math.atan2(d[1], d[0])
    pts = arc(0, 0, drawn, facing-half, 2*half, SEG, True)
    pts += arc(0, 0, pblank, facing+half, 2*math.pi-2*half,
               max(8, SEG//2), True)
    return pts, None
def contains(shape, d, p, reach=0, arc_deg=0, hw=0, inner=0, length=0):
    dist = math.hypot(*p)
    if shape == "Circle": return dist <= reach + PR
    if shape == "Ring": return inner - PR <= dist <= reach + PR
    if shape == "Line":
        along = p[0]*d[0] + p[1]*d[1]
        lat = abs(p[0]*d[1] - p[1]*d[0])
        return -PR <= along <= length + PR and lat <= hw + PR
    if dist <= PR + PB: return True
    if dist - PR > reach: return False
    cos = (d[0]*p[0] + d[1]*p[1]) / dist
    return cos >= math.cos(math.radians(arc_deg)/2) - 1e-6
def in_poly(pts, poly):
    """Vectorised ray-cast: pts (N,2) -> bool (N,)."""
    poly = np.asarray(poly, float)
    x, y = pts[:, 0], pts[:, 1]
    inside = np.zeros(len(pts), bool)
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i+1) % n]
        crosses = (y1 > y) != (y2 > y)
        xint = np.where(crosses, (x2-x1)*(y-y1)/((y2-y1) or 1e-12) + x1, 0)
        inside ^= crosses & (x < xint)
    return inside
CASES = [("Circle", dict(reach=3.4)), ("Circle", dict(reach=1.8)),
         ("Ring", dict(reach=4.2, inner=1.8)),
         ("Ring", dict(reach=2.6, inner=1.2)),
         ("Cone", dict(reach=3.6, arc_deg=130)),
         ("Cone", dict(reach=2.4, arc_deg=120)),
         ("Line", dict(length=3.2, hw=0.7))]
rng = np.random.default_rng(20261227)
for shape, kw in CASES:
    mism = far = 0; worst_band = 0.0; total = 0
    for rot in range(16):
        ang = rot * math.pi / 8
        d = (math.cos(ang), math.sin(ang))
        pts = rng.uniform(-5, 5, (4000, 2))
        outer, hole = outline(shape, d, **kw)
        total += len(pts)
        dr = in_poly(pts, outer)
        if hole: dr &= ~in_poly(pts, hole)
        st = np.array([contains(shape, d, tuple(p), **kw) for p in pts])
        bad = pts[dr != st]
        mism += len(bad)
        if len(bad):
            # distance to nearest outline EDGE (outer + hole): the
            # mismatch band must be chord-sagitta thin, not vertex far
            loops = [outer] + ([hole] if hole else [])
            dv = np.full(len(bad), 1e9)
            for loop in loops:
                a = np.asarray(loop, float)
                b = np.roll(a, -1, axis=0)
                ab = b - a
                t = np.clip(((bad[:, None, :] - a[None]) * ab[None]).sum(-1)
                            / (ab*ab).sum(-1)[None], 0, 1)
                proj = a[None] + t[:, :, None] * ab[None]
                dv = np.minimum(dv, np.sqrt(
                    ((bad[:, None, :] - proj)**2).sum(-1)).min(1))
            worst_band = max(worst_band, float(dv.max()))
            far += int((dv > 0.02).sum())
    check(f"drawn_eq_strike_{shape}_{kw}", far == 0,
          f"samples={total} mismatch={mism} far(>0.02u)={far} "
          f"max_edge_dist={worst_band:.4f}u")
# chord sagitta bound, largest drawn radius (Signature outer 4.5)
sag = 4.5 * (1 - math.cos(math.pi / SEG))
check("chord_sagitta<0.003u", sag < 0.003,
      f"sagitta={sag:.5f}u ({sag*256:.2f}px @256PPU) false-safe band")
print(f"{'ALL PASS' if not fails else 'FAILURES: '+str(fails)}")
sys.exit(1 if fails else 0)
