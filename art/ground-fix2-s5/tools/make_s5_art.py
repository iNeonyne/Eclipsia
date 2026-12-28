#!/usr/bin/env python3
"""S5 slope/stairs production-candidate art (ground fix round 2, Maker D).

All tiles 512x256, 256 PPU, centre pivot, 2:1 diamond contract
(IsoTileSpec). Palette sampled from integrated Production256/Ground
base tiles 2026-12-27 (means in README). Deterministic seeds.
Candidate only -- 0 final. No project files touched.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.expanduser("~/workspace/your_files/ground-fix2-s5/tiles")
os.makedirs(OUT, exist_ok=True)
W, H = 512, 256
yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
U = (xx - 256) / 256.0          # diamond coords, v down
V = (yy - 128) / 128.0
INSIDE = (np.abs(U) + np.abs(V)) <= 1.0

# ---- palette (sampled means of integrated ground bases) ----
MAT = {  # material -> (dark, mid, light) lip colours
    "grass":          ((48, 74, 38), (72, 102, 55), (104, 138, 72)),
    "dirt":           ((78, 58, 40), (104, 80, 56), (134, 106, 74)),
    "packed":         ((88, 70, 50), (113, 91, 67), (142, 118, 90)),
    "cobble":         ((76, 76, 66), (105, 105, 94), (136, 136, 120)),
    "marble":         ((122, 114, 100), (152, 144, 130), (182, 174, 158)),
    "marble_cracked": ((118, 112, 96), (150, 144, 126), (186, 176, 156)),
    "ash":            ((56, 53, 47), (78, 75, 67), (104, 100, 90)),
    "corrupted":      ((52, 40, 56), (74, 56, 77), (102, 78, 106)),
    "rock":           ((60, 62, 56), (86, 88, 80), (116, 118, 106)),
}
STONE_D = np.array([50, 46, 42.]); STONE_M = np.array([104, 94, 84.])
STONE_L = np.array([140, 130, 116.]); STONE_P = np.array([176, 166, 150.])
VEIN = np.array([202, 192, 170.]); GAP = np.array([40, 34, 30.])
MOSS = np.array([66, 92, 50.]); SHADOW_RGB = (40, 36, 32)

def hash_noise(seed, scale, wrap_x=False, wrap_y=False):
    """Bilinear value noise on a hash grid; optional seamless wrap."""
    rng = np.random.default_rng(seed)
    gw, gh = int(W / scale) + 2, int(H / scale) + 2
    grid = rng.random((gh, gw))
    gx = xx / scale; gy = yy / scale
    x0 = np.floor(gx).astype(int); y0 = np.floor(gy).astype(int)
    if wrap_x:
        px = max(1, round(W / scale)); x0 = x0 % px
        grid = grid[:, :px + 1]; grid[:, -1] = grid[:, 0]
    if wrap_y:
        py = max(1, round(H / scale)); y0 = y0 % py
        grid = grid[:py + 1, :]; grid[-1, :] = grid[0, :]
    fx = gx - x0; fy = gy - y0
    sx = fx * fx * (3 - 2 * fx); sy = fy * fy * (3 - 2 * fy)
    a = grid[y0, x0]; b = grid[y0, x0 + 1]; c = grid[y0 + 1, x0]; d = grid[y0 + 1, x0 + 1]
    return a * (1 - sx) * (1 - sy) + b * sx * (1 - sy) + c * (1 - sx) * sy + d * sx * sy

def fbm(seed, wrap=False):
    n = (0.55 * hash_noise(seed, 64, wrap, wrap) + 0.30 * hash_noise(seed + 7, 32, wrap, wrap)
         + 0.15 * hash_noise(seed + 13, 8, wrap, wrap))
    return n / n.max()

def ramp(t, stops):
    """t in [0,1] -> rgb via colour stops list."""
    out = np.zeros((H, W, 3))
    n = len(stops) - 1
    for i in range(n):
        m = (t >= i / n) & (t <= (i + 1) / n)
        f = np.clip(t * n - i, 0, 1)[..., None]
        out[m] = (np.array(stops[i]) * (1 - f) + np.array(stops[i + 1]) * f)[m]
    out[t > 1] = stops[-1]; out[t < 0] = stops[0]
    return out

def grain(rgb, seed, amt=10, wrap=False):
    g = (hash_noise(seed + 31, 4, wrap, wrap) - 0.5) * 2 * amt
    g += (hash_noise(seed + 37, 2, wrap, wrap) - 0.5) * amt
    return np.clip(rgb + g[..., None], 0, 255)

def save(name, rgba):
    img = Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA")
    img.save(os.path.join(OUT, name + ".png"))
    return name

def blank():
    return np.zeros((H, W, 4))

# ================= cliff strata (seamless repeat texture) =================
def cliff_strata(seed, marble=False):
    n = fbm(seed, wrap=True)
    # horizontal strata bands, wavy boundary, period = full height
    band_phase = (yy / H * 7 + (hash_noise(seed + 3, 64, True, True) - 0.5) * 0.30) % 7
    band_id = np.floor(band_phase)
    band_f = band_phase - band_id
    band_tone = np.choose(band_id.astype(int) % 7, [0.40, 0.62, 0.48, 0.72, 0.54, 0.66, 0.44])
    if marble: band_tone = band_tone * 0.55 + 0.38
    block = np.floor(((xx + band_id * 53) % 512) / 85)
    bt = np.random.default_rng(seed + 43).random((7, 6))
    block_tone = bt[np.abs(band_id).astype(int) % 7, np.abs(block).astype(int) % 6] * 0.22
    t = np.clip(band_tone + (n - 0.5) * 0.62 + block_tone - 0.11, 0, 1)
    stops = [STONE_D, STONE_M, STONE_L, STONE_P] if not marble else \
            [np.array([96, 90, 80.]), np.array([140, 132, 118.]),
             np.array([176, 168, 150.]), VEIN]
    rgb = ramp(t, stops)
    # dark seam at each band boundary + pale lip just below it
    seam = band_f < 0.045
    rgb[seam] = GAP * (0.8 + 0.4 * n[seam])[..., None]
    lip = (band_f >= 0.045) & (band_f < 0.10)
    rgb[lip] = np.clip(rgb[lip] * 1.18, 0, 255)
    # vertical block joints, offset per band, wrapping in x
    joint_period = 85
    jx = (xx + band_id * 53) % joint_period
    joint = (jx < 3) & (band_f > 0.14) & (band_f < 0.88) & (bt[np.abs(band_id).astype(int) % 7, np.abs(block).astype(int) % 6] > 0.34)
    rgb[joint] = rgb[joint] * 0.35 + GAP * 0.65
    joint_hi = (jx >= 3) & (jx < 6) & (band_f > 0.08)
    rgb[joint_hi] = np.clip(rgb[joint_hi] * 1.12, 0, 255)
    # cracks: dark meandering verticals (periodic in x via mod pattern)
    crack_field = hash_noise(seed + 21, 32, True, True)
    crack = (np.abs(crack_field - 0.5) < 0.006) & (fbm(seed + 27, wrap=True) > 0.60)
    rgb[crack] = np.clip(rgb[crack] * 0.55, 0, 255)
    # marble / quartz veins: pale diagonal streaks
    vein_field = np.sin(6.28318 * (xx / W * 3 + yy / H * 2) + fbm(seed + 5, wrap=True) * 6)
    vein = vein_field > (0.982 if marble else 0.992)
    rgb[vein] = rgb[vein] * 0.62 + VEIN * 0.38
    # moss / damp patches low in each band (not purple, not saturated)
    moss = (fbm(seed + 9, wrap=True) > 0.74) & (band_f > 0.55)
    rgb[moss] = rgb[moss] * 0.72 + MOSS * 0.28
    # scree speckle
    sp = hash_noise(seed + 41, 4, True, True)
    rgb[sp > 0.93] = np.clip(rgb[sp > 0.93] * 1.25, 0, 255)
    rgb[sp < 0.06] = np.clip(rgb[sp < 0.06] * 0.6, 0, 255)
    rgba = blank(); rgba[..., :3] = grain(rgb, seed, 7, wrap=True); rgba[..., 3] = 255
    return rgba

# ================= edge geometry =================
def edge_coords(direction):
    """t: 1 at edge, <1 inside diamond; a: -1..1 along edge; dist px inside."""
    if direction == "s":   t, a = U + V, U - V
    elif direction == "w": t, a = -U + V, -U - V
    elif direction == "n": t, a = -U - V, -U + V
    else:                  t, a = U - V, U + V   # e
    dist = (1 - t) * 114.5
    return t, a, dist

def coping_stones(rgba, direction, seed, mat, hang=False):
    """Coping stone row just inside edge + material lip behind it.
    Front edges (s/w, hang=True) also paint upper strata face below edge."""
    t, a, dist = edge_coords(direction)
    n = fbm(seed)
    # --- hanging upper face (front edges only) ---
    if hang:
        taper = np.clip((1.02 - np.abs(a)) / 0.22, 0, 1)
        depth = 54 * taper * (0.82 + 0.30 * hash_noise(seed + 3, 48))
        face = (dist < 0) & (dist > -depth) & (np.abs(a) < 1.02)
        # strata sampled in face-local space: bands by depth
        band = np.floor((-dist + (n - 0.5) * 14) / 17)
        tone = np.choose(np.abs(band).astype(int) % 4, [0.55, 0.78, 0.64, 0.88])
        shade = np.array([0.62, 0.60, 0.57]) if direction == "s" else np.array([0.98, 0.94, 0.88])  # spec retint, was brown 0.58/0.50/0.48 + 0.95/0.86/0.76
        rgb = ramp(np.clip(tone + (n - 0.5) * 0.4, 0, 1),
                   [STONE_D, STONE_M, STONE_L, STONE_P]) * shade
        seam = ((-dist + (n - 0.5) * 14) % 17) < 2.2
        rgb[seam] = GAP * shade
        crack = (np.abs(hash_noise(seed + 21, 28) - 0.5) < 0.007) & (fbm(seed + 29) > 0.62)
        rgb[crack] = rgb[crack] * 0.5
        moss = (fbm(seed + 9) > 0.66) & (dist < -26)
        rgb[moss] = rgb[moss] * 0.6 + MOSS * shade * 0.4
        # under-lip shadow directly below coping
        rgb[(dist < 0) & (dist > -9)] *= 0.55
        alpha = np.clip((depth + dist) / 9.0, 0, 1) * 255
        rgba[face, :3] = grain(rgb, seed, 6)[face]
        rgba[face, 3] = alpha[face]
    # --- coping stones: 4 per edge, joints at a=-1,-.5,0,.5,1 (tileable) ---
    stone_w = 30 + (n - 0.5) * 7          # px inside edge, wavy inner line
    in_stone = (dist >= 0) & (dist < stone_w) & (np.abs(a) <= 1.0)
    seg = np.floor((a + 1) * 2)           # 0..3
    seg_f = (a + 1) * 2 - seg
    joint = (seg_f < 0.035) | (seg_f > 0.965)
    stone_tone = np.choose(np.clip(seg, 0, 3).astype(int),
                           [0.72, 0.60, 0.80, 0.66]) + (seed % 5) * 0.02
    # top face lighter toward edge (nosing highlight), inner side shaded
    prof = 1.12 - (dist / 34.0) * 0.38
    rgb = ramp(np.clip(stone_tone * prof + (n - 0.5) * 0.35, 0, 1),
               [STONE_D, STONE_M, STONE_L, STONE_P])
    if mat in ("marble", "marble_cracked"):
        rgb = rgb * 0.82 + np.array([196, 188, 168.]) * 0.18
    crack = (np.abs(hash_noise(seed + 17, 26) - 0.5) < 0.006) & (fbm(seed + 29) > 0.62)
    rgb[crack] = rgb[crack] * 0.55
    rgb[joint] = GAP
    nosing = dist < 3.5
    rgb[nosing] = np.clip(rgb[nosing] * 1.22, 0, 255)
    rgba[in_stone, :3] = grain(rgb, seed + 1, 6)[in_stone]
    rgba[in_stone, 3] = 255
    # --- material lip behind coping: spill / tufts / slab edge, fading in ---
    dark, mid, light = [np.array(c, float) for c in MAT[mat]]
    lip_w = stone_w + 26 + (fbm(seed + 4) - 0.5) * 22
    lip = (dist >= stone_w - 2) & (dist < lip_w) & (np.abs(a) <= 1.0)
    lip_rgb = ramp(np.clip(0.35 + n * 0.6, 0, 1), [dark, mid, light])
    if mat == "grass":  # blade tufts overhanging coping
        tuft = hash_noise(seed + 23, 5) > 0.62
        lip_rgb[tuft] = light * 1.08
    if mat in ("marble", "marble_cracked"):  # slab joint line behind coping
        lip_rgb[(dist > stone_w + 10) & (dist < stone_w + 13)] = dark
    fade = np.clip((lip_w - dist) / 20.0, 0, 1)
    rgba[lip, :3] = grain(lip_rgb, seed + 2, 7)[lip]
    rgba[lip, 3] = np.maximum(rgba[lip, 3], fade[lip] * 235)
    # AO line where lip meets coping shadow side
    ao = (dist >= stone_w - 2) & (dist < stone_w + 5) & (np.abs(a) <= 1.0)
    rgba[ao, :3] = rgba[ao, :3] * 0.72
    return rgba

def skirt_trim(mat, dirs, variant):
    seed = 1000 + hash((mat, dirs, variant)) % 9000
    rgba = blank()
    for d in dirs:
        hang = d in "sw"
        rgba = coping_stones(rgba, d, seed + ord(d), mat, hang=hang)
    return rgba

# ================= foot AO / slope foot (lower cell) =================
def contact_ao(direction, variant):
    seed = 3000 + ord(direction) * 17 + variant * 131
    t, a, dist = edge_coords(direction)
    rgba = blank(); n = fbm(seed)
    reach = 96 + (fbm(seed + 4) - 0.5) * 44
    zone = (dist >= 0) & (dist < reach) & (np.abs(a) <= 1.0) & INSIDE
    # soft neutral AO, strongest at foot line, never a black hole
    alpha = 148 * np.clip(1 - dist / reach, 0, 1) ** 1.5
    rgba[zone, :3] = SHADOW_RGB
    rgba[zone, 3] = alpha[zone]
    # scree / rubble stones spilled at the foot
    stones = zone & (dist < 40 + (n - 0.5) * 22) & (hash_noise(seed + 8, 6) > 0.68)
    rgb = ramp(np.clip(0.3 + n * 0.65, 0, 1), [STONE_D, STONE_M, STONE_L])
    rgba[stones, :3] = grain(rgb, seed, 8)[stones]
    rgba[stones, 3] = 205
    # dirt spill tongue + moss in damp foot
    spill = zone & (dist >= 30) & (dist < reach * 0.8) & (fbm(seed + 12) > 0.62)
    rgba[spill, :3] = np.array(MAT["dirt"][1], float)
    rgba[spill, 3] = np.maximum(rgba[spill, 3], 95)
    moss = zone & (dist < 58) & (fbm(seed + 15) > 0.70)
    rgba[moss, :3] = rgba[moss, :3] * 0.5 + MOSS * 0.5
    rgba[moss, 3] = np.maximum(rgba[moss, 3], 150)
    return rgba

# ================= stairs =================
def stair_tread(seed, nosing="bottom", marble=False):
    n = fbm(seed)
    # slab field: joints across width, worn centre path
    if nosing == "bottom":
        along, across = xx, yy; depth = H - yy
    else:
        along, across = yy, xx; depth = xx
    joint = (along % 128) < 4
    slab = np.floor(along / 128)
    tone = np.choose((slab % 4).astype(int), [0.62, 0.74, 0.56, 0.68])
    wear = np.exp(-((depth - 74) ** 2) / (2 * 48 ** 2)) * (0.55 + 0.45 * np.exp(-((along - (W if nosing == 'bottom' else H) / 2) ** 2) / (2 * 170 ** 2)))
    t = np.clip(tone + wear * 0.20 + (n - 0.5) * 0.42, 0, 1)
    stops = [STONE_D, STONE_M, STONE_L, STONE_P]
    if marble: stops = [np.array([100, 94, 84.]), np.array([146, 138, 124.]),
                        np.array([180, 172, 154.]), VEIN]
    rgb = ramp(t, stops)
    rgb[joint] = GAP
    rgb[(along % 128) >= 4] = rgb[(along % 128) >= 4]  # noop keep
    hi = ((along % 128) >= 4) & ((along % 128) < 7)
    rgb[hi] = np.clip(rgb[hi] * 1.13, 0, 255)
    # nosing: pale worn arris + dark shadow line behind it
    rgb[depth < 10] = np.clip(rgb[depth < 10] * 1.24, 0, 255)
    rgb[(depth >= 10) & (depth < 16)] *= 0.62
    # chipped nosing notches + cracks + dirt in corners
    chip = (depth < 12) & (hash_noise(seed + 6, 14) > 0.78)
    rgb[chip] *= 0.55
    crack = (np.abs(hash_noise(seed + 19, 30) - 0.5) < 0.006) & (fbm(seed + 29) > 0.62)
    rgb[crack] *= 0.60
    dirt = fbm(seed + 11) > 0.72
    rgb[dirt] = rgb[dirt] * 0.74 + np.array(MAT["dirt"][1], float) * 0.26
    rgba = blank(); rgba[..., :3] = grain(rgb, seed, 7); rgba[..., 3] = 255
    return rgba

def stair_riser(seed):
    n = fbm(seed)
    # two block courses; readable detail also in bottom 16% (current UV v)
    course = np.floor(yy / 128)
    jx = (xx + course * 85) % 170
    tone = np.choose((course % 2).astype(int), [0.44, 0.56])
    rgb = ramp(np.clip(tone + (n - 0.5) * 0.45, 0, 1),
               [STONE_D, STONE_M, STONE_L, STONE_P])
    rgb[(yy % 128) < 5] = GAP
    rgb[jx < 4] = GAP
    rgb[(yy % 128) >= 5] = rgb[(yy % 128) >= 5]
    # shadow under tread overhang at top of each course, dirt at foot
    rgb[(yy % 128) < 26] *= 0.66
    rgb[(yy > H - 44) & (yy < H - 39)] = GAP  # course seam inside current UV strip
    foot = yy > H - 34
    rgb[foot] = rgb[foot] * 0.62 + np.array(MAT["dirt"][0], float) * 0.38
    crack = (np.abs(hash_noise(seed + 19, 30) - 0.5) < 0.006) & (fbm(seed + 29) > 0.62)
    rgb[crack] *= 0.55
    moss = (fbm(seed + 9) > 0.80) & (yy > H * 0.55)
    rgb[moss] = rgb[moss] * 0.72 + MOSS * 0.28
    rgba = blank(); rgba[..., :3] = grain(rgb, seed, 7); rgba[..., 3] = 255
    return rgba

# ================= foundation / threshold / wall-foot =================
def foundation_edge(direction, seed=5000):
    t, a, dist = edge_coords(direction)
    rgba = blank(); n = fbm(seed + ord(direction))
    # footing stone row against wall line (edge), packed wear apron inside
    foot_w = 26 + (n - 0.5) * 6
    foot = (dist >= 0) & (dist < foot_w) & (np.abs(a) <= 1) & INSIDE
    seg = np.floor((a + 1) * 3); seg_f = (a + 1) * 3 - seg
    tone = np.choose(np.clip(seg, 0, 5).astype(int),
                     [0.58, 0.70, 0.52, 0.66, 0.60, 0.74])
    rgb = ramp(np.clip(tone + (n - 0.5) * 0.4, 0, 1),
               [STONE_D, STONE_M, STONE_L, STONE_P])
    rgb[(seg_f < 0.04) | (seg_f > 0.96)] = GAP
    rgb[dist < 4] *= 0.55                      # wall-foot shadow line
    rgba[foot, :3] = grain(rgb, seed, 6)[foot]; rgba[foot, 3] = 255
    apron_w = foot_w + 42 + (fbm(seed + 4) - 0.5) * 24
    apron = (dist >= foot_w - 2) & (dist < apron_w) & (np.abs(a) <= 1) & INSIDE
    dark, mid, light = [np.array(c, float) for c in MAT["packed"]]
    argb = ramp(np.clip(0.3 + n * 0.65, 0, 1), [dark, mid, light])
    # drip-line darkening + worn lighter traffic band
    argb[(dist > foot_w + 8) & (dist < foot_w + 20)] *= 0.78
    argb[(dist > foot_w + 30) & (dist < foot_w + 48)] *= 1.10
    fade = np.clip((apron_w - dist) / 24, 0, 1)
    rgba[apron, :3] = grain(argb, seed + 1, 7)[apron]
    rgba[apron, 3] = np.maximum(rgba[apron, 3], fade[apron] * 225)
    speck = apron & (hash_noise(seed + 9, 7) > 0.84)
    rgba[speck, :3] = STONE_M
    # weeds in footing joints (habitat: undisturbed wall foot)
    weed = foot & (hash_noise(seed + 8, 6) > 0.88)
    rgba[weed, :3] = MOSS * 0.92
    return rgba

def foundation_corner(dirs):
    rgba = blank()
    for d in dirs:
        layer = foundation_edge(d, seed=5100)
        m = layer[..., 3] > rgba[..., 3]
        rgba[m] = layer[m]
    return rgba

def threshold(direction="s", kind="stone"):
    seed = 6000 + (0 if kind == "stone" else 77)
    t, a, dist = edge_coords(direction)
    rgba = foundation_edge(direction, seed=seed)
    n = fbm(seed)
    # worn threshold slab centred on edge, crossing the wall line
    slab = (np.abs(a) < 0.34) & (dist > -16) & (dist < 52) & (np.abs(a) <= 1)
    wear = np.exp(-(a ** 2) / (2 * 0.16 ** 2))
    if kind == "stone":
        rgb = ramp(np.clip(0.58 + wear * 0.30 + (n - 0.5) * 0.35, 0, 1),
                   [STONE_D, STONE_M, STONE_L, STONE_P])
    else:
        dark, mid, light = [np.array(c, float) for c in MAT["packed"]]
        rgb = ramp(np.clip(0.35 + wear * 0.45 + (n - 0.5) * 0.4, 0, 1),
                   [dark, mid, light])
    rgb[(np.abs(a) > 0.315) & (np.abs(a) < 0.34)] = GAP
    rgb[(np.abs(a) < 0.34) & (dist > 16) & (dist < 20)] *= 0.55
    rgb[(dist > 44) & (dist < 52)] *= 0.7      # step shadow at slab foot
    rgb[(dist > -16) & (dist < -8)] *= 1.15    # worn outer arris
    rgba[slab, :3] = grain(rgb, seed, 6)[slab]; rgba[slab, 3] = 255
    # desire-wear tongue leading away from door
    tongue = (np.abs(a) < 0.30 - np.clip(dist - 52, 0, 90) * 0.0016) \
        & (dist >= 52) & (dist < 142) & INSIDE
    dark, mid, light = [np.array(c, float) for c in MAT["packed"]]
    trgb = ramp(np.clip(0.4 + n * 0.5, 0, 1), [dark, mid, light])
    fade = np.clip((142 - dist) / 46, 0, 1) * np.clip((0.30 - np.abs(a)) / 0.12, 0, 1)
    rgba[tongue, :3] = grain(trgb, seed + 2, 7)[tongue]
    rgba[tongue, 3] = np.maximum(rgba[tongue, 3], fade[tongue] * 215)
    return rgba

def wallfoot(direction):
    seed = 7000 + ord(direction)
    t, a, dist = edge_coords(direction)
    rgba = blank(); n = fbm(seed)
    reach = 74 + (fbm(seed + 4) - 0.5) * 34
    zone = (dist >= 0) & (dist < reach) & (np.abs(a) <= 1) & INSIDE
    alpha = 122 * np.clip(1 - dist / reach, 0, 1) ** 1.4
    alpha *= 0.82 + 0.36 * n
    rgba[zone, :3] = SHADOW_RGB
    rgba[zone, 3] = np.clip(alpha[zone], 0, 140)
    return rgba

# ================= contact shadow (foot-anchored) =================
def contact_shadow(rx, ry, max_alpha, cy=132):
    rgba = blank()
    r2 = ((xx - 256) / rx) ** 2 + ((yy - cy) / ry) ** 2
    alpha = max_alpha * np.clip(1 - r2, 0, 1) ** 1.55
    core = 34 * np.exp(-(((xx - 256) / (rx * 0.42)) ** 2
                         + ((yy - cy) / (ry * 0.42)) ** 2))
    rgba[..., :3] = SHADOW_RGB
    rgba[..., 3] = np.clip(alpha + core, 0, 150)
    return rgba

# ================= build set =================
manifest = []
def add(name, rgba, family, hook):
    save(name, rgba)
    manifest.append({"name": name, "family": family, "hook": hook,
                     "size": [W, H], "ppu": 256, "pivot": [0.5, 0.5],
                     "status": "production-candidate"})

add("cliff_strata_west_a", cliff_strata(101), "cliff", "CliffTexture repeat (integrator)")
add("cliff_strata_west_b", cliff_strata(202), "cliff", "CliffTexture repeat variant")
add("cliff_strata_marble_a", cliff_strata(303, marble=True), "cliff", "marble shelf/sanctuary face")

MATS = ["grass", "dirt", "packed", "cobble", "marble", "marble_cracked", "ash", "corrupted"]
for mat in MATS:
    for d in "sw":
        add(f"skirt_{mat}_{d}_a", skirt_trim(mat, d, "a"), "skirt", "GroundField Skirt256")
    add(f"skirt_{mat}_sw_a", skirt_trim(mat, "sw", "a"), "skirt", "GroundField Skirt256 corner")
    for d in "ne":
        add(f"trim_{mat}_{d}_a", skirt_trim(mat, d, "a"), "trim", "GroundField Trim256")
    add(f"trim_{mat}_ne_a", skirt_trim(mat, "ne", "a"), "trim", "GroundField Trim256 corner")
for mat in ["grass", "marble", "marble_cracked", "cobble"]:
    for d in "sw":
        add(f"skirt_{mat}_{d}_b", skirt_trim(mat, d, "b"), "skirt", "GroundField Skirt256 variant b")

for d in "nesw":
    add(f"decal_contact_ao_{d}_a", contact_ao(d, 0), "foot-ao", "GroundField Overlay256 (existing hook)")
    add(f"decal_contact_ao_{d}_b", contact_ao(d, 1), "foot-ao", "GroundField Overlay256 variant b")

add("stair_tread_west_a", stair_tread(801, "bottom"), "stairs", "stair tread texture, along-Y stairs")
add("stair_tread_west_x_a", stair_tread(802, "left"), "stairs", "stair tread texture, along-X stairs")
add("stair_tread_marble_a", stair_tread(803, "bottom", marble=True), "stairs", "sanctuary/shelf tread")
add("stair_riser_west_a", stair_riser(804), "stairs", "stair riser face texture")
add("stair_riser_marble_a", stair_riser(805), "stairs", "marble riser (tint pale in builder)")

for d in "nesw":
    add(f"decal_foundation_edge_{d}_a", foundation_edge(d), "foundation", "prop-side placement (spec)")
add("decal_foundation_corner_sw_a", foundation_corner("sw"), "foundation", "prop-side placement")
add("decal_foundation_corner_ne_a", foundation_corner("ne"), "foundation", "prop-side placement")
add("decal_threshold_stone_s_a", threshold("s", "stone"), "threshold", "prop-side placement, door on S edge")
add("decal_threshold_stone_w_a", threshold("w", "stone"), "threshold", "prop-side placement, door on W edge")
add("decal_threshold_packed_s_a", threshold("s", "packed"), "threshold", "village door wear")
for d in "nesw":
    add(f"decal_wallfoot_{d}_a", wallfoot(d), "wallfoot", "prop-side placement / overlay")

add("decal_contact_shadow_actor_a", contact_shadow(104, 52, 104), "contact-shadow", "actor foot, centre=foot anchor")
add("decal_contact_shadow_small_a", contact_shadow(72, 36, 100), "contact-shadow", "small props/NPC")
add("decal_contact_shadow_large_a", contact_shadow(172, 86, 92), "contact-shadow", "large props/boss")

with open(os.path.expanduser("~/workspace/your_files/ground-fix2-s5/manifest.json"), "w") as f:
    json.dump({"status": "production-candidate", "final": 0,
               "tile_contract": "512x256 px, 256 PPU, centre pivot, 2:1 diamond",
               "tiles": manifest}, f, indent=1)
print(f"{len(manifest)} tiles -> {OUT}")
