#!/usr/bin/env python3
"""Independent QC measurements for Q-3/Q-9 telegraph spec.
Does NOT import maker code: strike truth re-derived from live C# formulas
(EnemyActor.EnemyStrikeVolume, BossRemnant.Overlaps, ArcHitTest.IsInArc,
TelegraphVolume.WriteOutline) as read 2026-12-27. PIL/numpy only."""
import json, math
import numpy as np
from PIL import Image

PR = 0.3
out = {}

# ---- strike truth = live code, origin 0, dir +x ----
def strike(shape, X, Y):
    d = np.hypot(X, Y); k = shape["kind"]
    if k == "circle": return d <= shape["reach"] + PR
    if k == "ring":   return (d >= shape["inner"] - PR) & (d <= shape["reach"] + PR)
    if k == "line":   return (X >= -PR) & (X <= shape["length"] + PR) & (np.abs(Y) <= shape["half"] + PR)
    if k == "cone":   # ArcHitTest: point-blank disc, else centre-angle + dist-pr<=reach
        ang = np.degrees(np.arctan2(np.abs(Y), X))
        return (d <= PR + 0.25) | ((d - PR <= shape["reach"]) & (ang <= shape["arc"] / 2))
    raise ValueError(k)

def outline(shape, seg=96):  # TelegraphVolume.WriteOutline semantics
    k = shape["kind"]
    if k == "circle":
        r = shape["reach"] + PR
        return [[(r*math.cos(2*math.pi*i/seg), r*math.sin(2*math.pi*i/seg)) for i in range(seg)]]
    if k == "ring":
        ro, ri = shape["reach"] + PR, shape["inner"] - PR
        return [[(ro*math.cos(2*math.pi*i/seg), ro*math.sin(2*math.pi*i/seg)) for i in range(seg)],
                [(ri*math.cos(-2*math.pi*i/seg), ri*math.sin(-2*math.pi*i/seg)) for i in range(seg)]]
    if k == "line":
        hw, L = shape["half"] + PR, shape["length"] + PR
        return [[(-PR, -hw), (L, -hw), (L, hw), (-PR, hw)]]
    if k == "cone":
        r, pb, half = shape["reach"] + PR, PR + 0.25, math.radians(shape["arc"] / 2)
        pts = [(r*math.cos(-half + 2*half*i/seg), r*math.sin(-half + 2*half*i/seg)) for i in range(seg + 1)]
        n = max(8, seg // 2)
        pts += [(pb*math.cos(half + (2*math.pi - 2*half)*i/n),
                 pb*math.sin(half + (2*math.pi - 2*half)*i/n)) for i in range(n + 1)]
        return [pts]
    raise ValueError(k)

def in_poly(X, Y, poly):
    inside = np.zeros(X.shape, bool)
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % len(poly)]
        cond = ((y1 > Y) != (y2 > Y)) & (X < (x2 - x1) * (Y - y1) / (y2 - y1) + x1)
        inside ^= cond
    return inside

def drawn(shape, X, Y, shift=(0.0, 0.0)):
    loops = outline(shape)
    Xs, Ys = X - shift[0], Y - shift[1]
    d = in_poly(Xs, Ys, loops[0])
    if len(loops) > 1: d &= ~in_poly(Xs, Ys, loops[1])
    return d

SHAPES = {
 "Swarm circle": dict(kind="circle", reach=1.8),
 "FrontLine cone120": dict(kind="cone", reach=2.2, arc=120),
 "Rusher line": dict(kind="line", length=2.6, half=0.7),
 "Bruiser circle": dict(kind="circle", reach=2.6),
 "Caster circle": dict(kind="circle", reach=6.6),
 "Support ring": dict(kind="ring", inner=1.2, reach=7.1),
 "Boss sweep cone130": dict(kind="cone", reach=3.6, arc=130),
 "Boss slam circle": dict(kind="circle", reach=3.4),
 "Boss pool filled": dict(kind="circle", reach=1.8),
 "Signature ring": dict(kind="ring", inner=1.8, reach=4.2),
}

def grid(shape, step):
    loops = outline(shape)
    xs = [p[0] for l in loops for p in l]; ys = [p[1] for l in loops for p in l]
    x = np.arange(min(xs) - 0.3, max(xs) + 0.3, step)
    y = np.arange(min(ys) - 0.3, max(ys) + 0.3, step)
    return np.meshgrid(x, y)

def metrics(shape, step=0.02, shift=(0.0, 0.0)):
    X, Y = grid(shape, step)
    s = strike(shape, X, Y); d = drawn(shape, X, Y, shift)
    inter = int((s & d).sum()); union = int((s | d).sum())
    fs = int((s & ~d).sum()); fd = int((d & ~s).sum())
    return dict(iou=round(inter / union, 4),
                false_safe_pct=round(100 * fs / max(1, inter + fs), 3),
                false_danger_pct=round(100 * fd / max(1, inter + fd), 3))

out["geometry_step0.02"] = {n: metrics(s) for n, s in SHAPES.items()}
# TelegraphView.Show render offset (0,-0.04) => ground shift (-0.04,-0.04)
out["geometry_with_view_offset_-0.04renderY"] = {
    n: metrics(s, shift=(-0.04, -0.04)) for n, s in SHAPES.items() if n in
    ("Swarm circle", "FrontLine cone120", "Rusher line", "Signature ring")}

# chord sagitta (false-safe strip depth) at 96 seg
out["sagitta_u"] = {str(r): round(r * (1 - math.cos(math.pi / 96)), 5)
                    for r in (2.1, 2.9, 3.7, 4.5, 6.9, 7.4)}

# ---- literal Minkowski reading of SPEC s1 wording (NOT live code) ----
def minkowski_cone(shape, X, Y):
    # distance from centre to authored sector (reach, arc) U pointblank disc 0.25 <= PR
    d = np.hypot(X, Y); ang = np.degrees(np.arctan2(np.abs(Y), X))
    half = shape["arc"] / 2; r = shape["reach"]
    # distance to sector: 0 inside; else min dist to radial edge segment / arc
    inside = (d <= r) & (ang <= half)
    edge_ang = math.radians(half)
    ex, ey = math.cos(edge_ang), math.sin(edge_ang)
    t = np.clip(X * ex + np.abs(Y) * ey, 0, r)
    dist_edge = np.hypot(X - t * ex, np.abs(Y) - t * ey)
    dist_arc = np.where(ang <= half, np.abs(d - r), np.inf)
    dist = np.where(inside, 0.0, np.minimum(dist_edge, dist_arc))
    return (dist <= PR) | (d <= 0.25 + PR)

X, Y = grid(SHAPES["FrontLine cone120"], 0.02)
mk = minkowski_cone(SHAPES["FrontLine cone120"], X, Y)
dr = drawn(SHAPES["FrontLine cone120"], X, Y)
out["cone_vs_literal_minkowski"] = dict(
    false_safe_pct_of_minkowski=round(100 * int((mk & ~dr).sum()) / int(mk.sum()), 2),
    note="live ArcHitTest is centre-angle, so drawn==live; SPEC s1 'strike expanded by pr' wording is the inaccurate part")
X, Y = grid(SHAPES["Rusher line"], 0.01)
# minkowski line: dist to rect [0,L]x[-0.7,0.7] <= PR (rounded corners)
dx = np.maximum(np.maximum(0 - X, X - 2.6), 0); dy = np.maximum(np.abs(Y) - 0.7, 0)
mk = np.hypot(dx, dy) <= PR; dr = drawn(SHAPES["Rusher line"], X, Y)
out["line_vs_literal_minkowski"] = dict(
    false_danger_pct_of_drawn=round(100 * int((dr & ~mk).sum()) / int(dr.sum()), 2),
    false_safe_pct=round(100 * int((mk & ~dr).sum()) / int(mk.sum()), 3))

# ---- rotation: outline rotated 16 dirs, axis error + area stability ----
def shoelace(poly):
    return abs(sum(poly[i][0]*poly[(i+1) % len(poly)][1] - poly[(i+1) % len(poly)][0]*poly[i][1]
                   for i in range(len(poly)))) / 2
base = outline(SHAPES["FrontLine cone120"])[0]
areas, axis_err = [], []
for k in range(16):
    a = math.radians(k * 22.5); ca, sa = math.cos(a), math.sin(a)
    rot = [(x*ca - y*sa, x*sa + y*ca) for x, y in base]
    areas.append(shoelace(rot))
    far = max(rot, key=lambda p: math.hypot(*p))  # arc point, not axis; use centroid dir
    cx = sum(p[0] for p in rot) / len(rot); cy = sum(p[1] for p in rot) / len(rot)
    axis_err.append(abs((math.degrees(math.atan2(cy, cx)) - k * 22.5 + 180) % 360 - 180))
out["cone_rotation16"] = dict(area_min=round(min(areas), 6), area_max=round(max(areas), 6),
                              centroid_axis_err_deg_max=round(max(axis_err), 6))

# ---- contrast: colour, grayscale, pulse-dimmed edge, early alpha ----
def rel_lum(rgb):
    def f(c):
        c = c / 255; return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = [f(c) for c in rgb]; return 0.2126*r + 0.7152*g + 0.0722*b
def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b); hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)
FILL = (255, 82, 71); DARK = (77, 10, 56); BRIGHT = (255, 199, 140)
GROUNDS = {"grass": (86, 122, 62), "dirt": (107, 82, 58),
           "marble": (216, 208, 188), "corruption": (58, 36, 84)}
def blend(fg, bg, a): return tuple(round(fg[i]*a + bg[i]*(1-a)) for i in range(3))
def gray(rgb):
    g = round(0.299*rgb[0] + 0.587*rgb[1] + 0.114*rgb[2]); return (g, g, g)
def scale(rgb, s): return tuple(min(255, round(c*s)) for c in rgb)
out["contrast"] = {}
for name, bg in GROUNDS.items():
    out["contrast"][name] = dict(
        fill_lock=contrast(blend(FILL, bg, 0.62), bg),
        fill_early=contrast(blend(FILL, bg, 0.62*0.80), bg),
        fill_offtexel=contrast(blend(FILL, bg, 0.62*1.0*0.22), bg),
        edge_dark=contrast(DARK, bg), edge_bright=contrast(BRIGHT, bg),
        best_edge=min(contrast(DARK, bg), contrast(BRIGHT, bg)) if False else
                  max(contrast(DARK, bg), contrast(BRIGHT, bg)),
        best_edge_pulse_dim=max(contrast(scale(DARK, 0.85), bg),
                                      contrast(scale(BRIGHT, 0.85), bg)),
        gray_best_edge=max(contrast(gray(DARK), gray(bg)), contrast(gray(BRIGHT), gray(bg))),
        gray_fill_lock=contrast(gray(blend(FILL, bg, 0.62)), gray(bg)),
        gray_values=dict(ground=gray(bg)[0], dark=gray(DARK)[0], bright=gray(BRIGHT)[0],
                         fill_lock=gray(blend(FILL, bg, 0.62))[0]))

# ---- phone px: edge width is anisotropic under iso projection ----
# ground vector v -> render (vx-vy,(vx+vy)/2); |render|/|v| in [0.707,1.414]
out["edge_px_1080p_85px_per_render_unit"] = {
    t: dict(min=round(w*0.7071*85, 1), max=round(w*1.4142*85, 1),
            spec_claim=round(w*1.4142*85, 1), each_tone_half_min=round(w/2*0.7071*85, 2))
    for t, w in dict(Light=0.045, Standard=0.060, Heavy=0.080, Signature=0.105).items()}

# ---- screen-area budget (1920x1080, ellipse semi a=sqrt2*r*85, b=a/2) ----
def screen_pct(r):
    a = math.sqrt(2)*r*85; return round(100*math.pi*a*(a/2)/(1920*1080), 1)
out["screen_area_pct"] = {
    "Caster drawn r6.9": screen_pct(6.9),
    "Support ring annulus 0.9..7.4": round(screen_pct(7.4)-screen_pct(0.9), 1),
    "Signature annulus 1.5..4.5": round(screen_pct(4.5)-screen_pct(1.5), 1),
    "Boss slam r3.7": screen_pct(3.7), "Swarm r2.1": screen_pct(2.1)}

# ---- grayscale files really are L(colour file)? ----
import os
here = os.path.dirname(os.path.abspath(__file__))
maker = os.path.join(os.path.dirname(here), "q3-telegraph-20261227")
out["grayscale_file_check"] = {}
for name in ("telegraph-board", "telegraph-3-overlap"):
    col = Image.open(os.path.join(maker, name + ".png")).convert("RGB")
    gry = Image.open(os.path.join(maker, name + "-grayscale.png")).convert("RGB")
    expect = col.convert("L").convert("RGB")
    diff = np.abs(np.asarray(gry, int) - np.asarray(expect, int))
    out["grayscale_file_check"][name] = dict(
        size=list(col.size), max_abs_pixel_diff=int(diff.max()),
        pct_pixels_diff=int((diff.max(axis=2) > 0).sum()) * 100 // diff.shape[0] // diff.shape[1])

with open(os.path.join(here, "qc-measurements.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
