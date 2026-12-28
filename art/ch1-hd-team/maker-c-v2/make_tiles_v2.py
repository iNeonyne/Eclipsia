#!/usr/bin/env python3
"""Eclipsia Ch1 HD tiles v2 (maker-c-v2). Concept-first extraction.
Panels from concepts/*.webp -> edge-matched crops -> periodic-Poisson
seamlessify (detail preserved, no ghosting) -> grade -> warp square UV
texture to 256x128 2:1 diamond. Terrace blocks extracted + masked to
exact 256x240 silhouette. Transitions blended in UV space.
No procedural material fills: all surface detail comes from concepts.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
CON = os.path.join(ROOT, "concepts")
TILES = os.path.join(ROOT, "tiles")
os.makedirs(TILES, exist_ok=True)
rng = np.random.default_rng(20261226)

# ---------- helpers ----------
def grade(im, bright=1.0, sat=1.0, contrast=1.0):
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    return im

def panels(path):
    """Split 2-panel sheet at darkest vertical divider near centre."""
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(float).mean(axis=(0, 2))
    lo, hi = im.width // 2 - 60, im.width // 2 + 60
    div = lo + int(np.argmin(a[lo:hi]))
    left = im.crop((0, 0, div - 4, im.height))
    right = im.crop((div + 5, 0, im.width, im.height))
    return left, right

def edge_score(arr, x, y, s):
    c = arr[y:y+s, x:x+s]
    lr = np.abs(c[:, :3].mean(1) - c[:, -3:].mean(1)).mean()
    tb = np.abs(c[:3].mean(0) - c[-3:].mean(0)).mean()
    return lr + tb

def best_crops(panel, s, n=2):
    arr = np.asarray(panel).astype(float)
    cand = []
    for y in range(0, panel.height - s + 1, 8):
        for x in range(0, panel.width - s + 1, 8):
            cand.append((edge_score(arr, x, y, s), x, y))
    cand.sort()
    picked = [cand[0]]
    for min_dist in (s*0.55, s*0.4, s*0.25, 0):
        for sc, x, y in cand[1:]:
            if len(picked) >= n:
                break
            if all(math.hypot(x-px, y-py) > min_dist for _, px, py in picked):
                picked.append((sc, x, y))
        if len(picked) >= n:
            break
    return [(panel.crop((x, y, x+s, y+s)), (x, y), round(float(sc), 2))
            for sc, x, y in picked]

def seamless_poisson(im):
    """Periodic Poisson: keep image gradients, drop seam gradients,
    solve periodic Laplacian via FFT. Edges match exactly, no ghosting."""
    a = np.asarray(im).astype(np.float64)
    h, w, _ = a.shape
    gx = np.roll(a, -1, axis=1) - a; gx[:, -1] = 0
    gy = np.roll(a, -1, axis=0) - a; gy[-1, :] = 0
    # D^T g  (adjoint of forward difference)
    rhs = (np.roll(gx, 1, axis=1) - gx) + (np.roll(gy, 1, axis=0) - gy)
    fy = np.fft.fftfreq(h)[:, None]; fx = np.fft.fftfreq(w)[None, :]
    lam = (2 - 2*np.cos(2*np.pi*fx)) + (2 - 2*np.cos(2*np.pi*fy))
    out = np.empty_like(a)
    for c in range(3):
        fh = np.fft.fft2(rhs[:, :, c])
        sol = np.zeros_like(fh)
        nz = lam > 1e-12
        sol[nz] = fh[nz] / lam[nz]
        sol[0, 0] = a[:, :, c].mean() * h * w
        out[:, :, c] = np.real(np.fft.ifft2(sol))
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def warp_diamond(tex, W=256, H=128, ss=4):
    """Square UV texture -> 2:1 diamond. Supersampled, hard alpha."""
    tw, th = tex.size
    arr = np.asarray(tex).astype(np.float64)
    ys, xs = np.mgrid[0:H*ss, 0:W*ss]
    x = (xs + 0.5) / ss; y = (ys + 0.5) / ss
    a_ = (x - W/2) / (W/2); b_ = (y - H/2) / (H/2)
    u = (a_ + b_ + 1) / 2; v = (b_ + 1 - a_) / 2
    inside = (u >= -0.004) & (u <= 1.004) & (v >= -0.004) & (v <= 1.004)
    # bilinear sample, toroidal
    sx = (u % 1.0) * tw - 0.5; sy = (v % 1.0) * th - 0.5
    x0 = np.floor(sx).astype(int); y0 = np.floor(sy).astype(int)
    fx = (sx - x0)[..., None]; fy = (sy - y0)[..., None]
    x0 %= tw; y0 %= th; x1 = (x0 + 1) % tw; y1 = (y0 + 1) % th
    img = (arr[y0, x0]*(1-fx)*(1-fy) + arr[y0, x1]*fx*(1-fy)
           + arr[y1, x0]*(1-fx)*fy + arr[y1, x1]*fx*fy)
    rgba = np.zeros((H*ss, W*ss, 4), np.uint8)
    rgba[..., :3] = np.clip(img, 0, 255)
    rgba[..., 3] = inside * 255
    big = Image.fromarray(rgba)
    small = big.resize((W, H), Image.LANCZOS)
    # hard alpha from exact mask at 1x, keep RGB
    ys1, xs1 = np.mgrid[0:H, 0:W]
    a1 = ((xs1 + 0.5) - W/2) / (W/2); b1 = ((ys1 + 0.5) - H/2) / (H/2)
    mask = (np.abs(a1) + np.abs(b1) <= 1.0 + 1.5/W) * 255
    out = np.asarray(small).copy(); out[..., 3] = mask.astype(np.uint8)
    return Image.fromarray(out)

# ---------- materials ----------
gd = panels(os.path.join(CON, "concept_grass_dirt.webp"))
sm = panels(os.path.join(CON, "concept_stone_marble.webp"))
cc = panels(os.path.join(CON, "concept_corruption_cliff.webp"))

MATS = {
    # name: (panel, crop, grade kwargs)
    "grass":      (gd[0], 640, dict(bright=1.42, sat=0.96, contrast=1.02)),
    "dirt":       (gd[1], 640, dict(bright=1.10, sat=0.88, contrast=1.03)),
    "stone_road": (sm[0], 600, dict(bright=0.84, sat=0.76, contrast=1.04)),
    "marble_plaza": (sm[1], 600, dict(bright=0.90, sat=0.82, contrast=1.02)),
    "corruption": (cc[0], 700, dict(bright=1.12, sat=0.95, contrast=1.05)),
}
textures, meta_tiles = {}, []
for name, (panel, s, g) in MATS.items():
    crops = best_crops(panel, s, 2)
    for i, (crop, pos, score) in enumerate(crops):
        var = "ab"[i]
        tex = seamless_poisson(grade(crop, **g).resize((512, 512), Image.LANCZOS))
        if var == "b":
            tex = tex.transpose(Image.ROTATE_90).transpose(Image.FLIP_LEFT_RIGHT)  # still seamless, breaks banding
        textures[f"{name}_{var}"] = tex
        tile = warp_diamond(tex)
        fn = f"tile_{name}_{var}.png"
        tile.save(os.path.join(TILES, fn))
        meta_tiles.append(dict(file=f"tiles/{fn}", material=name, variant=var,
                               size=[256, 128], pivot=[128, 64],
                               concept_crop=[int(v) for v in pos], edge_score=score,
                               walkable=name != "corruption"))
        print(fn, "crop", pos, "edge", score)

# ---------- transitions (UV blend, ragged boundary) ----------
def transition(texA, texB, seed, fringe=(38, 30, 22)):
    n = 512
    small = rng.random((32, 32)).astype(np.float32)
    noise = np.asarray(Image.fromarray((small*255).astype(np.uint8))
                       .resize((n, n), Image.BICUBIC)
                       .filter(ImageFilter.GaussianBlur(6))).astype(float)/255
    yy, xx = np.mgrid[0:n, 0:n]
    boundary = 0.5 + (noise - 0.5) * 0.26
    d = xx/n - boundary                      # <0 A side (NW), >0 B side (SE)
    # speckle breakup near boundary using noise detail
    m = np.clip(0.5 + d/0.022 + (noise-0.5)*0.30, 0, 1)[..., None]
    A = np.asarray(texA).astype(float); B = np.asarray(texB).astype(float)
    out = A*(1-m) + B*m
    fringe_m = np.exp(-(d/0.028)**2)[..., None] * 0.65
    out = out*(1-fringe_m) + np.array(fringe)*fringe_m
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

TRANS = [
    ("grass_stone", "grass_a", "stone_road_a"),
    ("grass_dirt", "grass_b", "dirt_a"),
    ("dirt_corruption", "dirt_b", "corruption_a"),
    ("marble_grass", "marble_plaza_a", "grass_a"),
    ("stone_dirt", "stone_road_b", "dirt_b"),
    ("grass_corruption", "grass_a", "corruption_b"),
]
for name, a, b in TRANS:
    tex = transition(textures[a], textures[b], hash(name) % 9999)
    fn = f"tile_transition_{name}.png"
    warp_diamond(tex).save(os.path.join(TILES, fn))
    meta_tiles.append(dict(file=f"tiles/{fn}", material="transition",
                           variant=name, size=[256, 128], pivot=[128, 64],
                           orientation="first material NW side, second SE side; "
                                       "mirror horizontally for NE/SW boundary; flip H+V for reverse material order",
                           walkable=True))
    print(fn)

# ---------- terrace cliff + stairs (extract concept blocks) ----------
def extract_block(im, x0, x1):
    a = np.asarray(im.convert("RGB")).astype(int)
    mask = a.sum(axis=2) > 36
    sub = mask[:, x0:x1]
    ys, xs = np.where(sub)
    box = (x0+xs.min(), ys.min(), x0+xs.max()+1, ys.max()+1)
    return im.convert("RGB").crop(box), box

terr = Image.open(os.path.join(CON, "concept_terrace_stairs.webp"))
half = terr.width // 2
for name, (x0, x1) in {"terrace_cliff": (0, half),
                       "terrace_stairs": (half, terr.width)}.items():
    block, box = extract_block(terr, x0, x1)
    block = grade(block, bright=1.02, sat=0.94, contrast=1.03)
    block = block.resize((256, 240), Image.LANCZOS)
    # exact silhouette mask, hard alpha
    mask = Image.new("L", (256, 240), 0)
    ImageDraw.Draw(mask).polygon(
        [(128, 0), (256, 64), (256, 176), (128, 240), (0, 176), (0, 64)],
        fill=255)
    # fill silhouette areas the concept block does not cover (side
    # triangles) with cliff-face texture, shaded per side
    cliff_tex = cc[1].crop((180, 120, 692, 632)).resize((256, 240), Image.LANCZOS)
    ba = np.asarray(block).astype(float); ca = np.asarray(cliff_tex).astype(float)
    shade = np.linspace(0.62, 1.0, 256)[None, :, None]
    ca = ca * shade
    ma = np.asarray(mask) > 0
    dark = ba.sum(axis=2) < 42
    for yy in range(240):
        cols = np.where(ma[yy] & ~dark[yy])[0]
        if len(cols) == 0:
            ba[yy, ma[yy]] = ca[yy, ma[yy]]; continue
        lo, hi = cols.min(), cols.max()
        fill = ma[yy] & ((np.arange(256) < lo) | (np.arange(256) > hi))
        ba[yy, fill] = ca[yy, fill]
    block = Image.fromarray(np.clip(ba, 0, 255).astype(np.uint8))
    out = block.convert("RGBA"); out.putalpha(mask)
    fn = f"tile_{name}.png"
    out.save(os.path.join(TILES, fn))
    meta_tiles.append(dict(file=f"tiles/{fn}", material="terrace",
                           variant=name, size=[256, 240], pivot=[128, 64],
                           concept_box=[int(v) for v in box], walkable=True,
                           note="south-corner piece; top diamond centre = pivot; "
                                "cliff drop 112px below top diamond"))
    print(fn, "box", box)

# ---------- previews ----------
def load(fn):
    return Image.open(os.path.join(TILES, fn)).convert("RGBA")

def place(canvas, tile, cx, cy):
    canvas.alpha_composite(tile, (int(cx-tile.width/2), int(cy-tile.height/2)))

def iso_grid(canvas, grid, ox, oy):
    """grid[r][c] tile images; r = SE step, c = NE step."""
    for r, row in enumerate(grid):
        for c, t in enumerate(row):
            if t is None: continue
            cx = ox + (c - r) * 128
            cy = oy + (c + r) * 64
            # terrace pivot is top-diamond centre (128,64): offset up
            if t.height == 240:
                canvas.alpha_composite(t, (int(cx-128), int(cy-64)))
            else:
                place(canvas, t, cx, cy)

MATS5 = ["grass", "stone_road", "marble_plaza", "dirt", "corruption"]
# 3x3 seam test: pure a, then a/b mix, dark + light
for bgname, bg in [("dark", (24, 24, 32, 255)), ("light", (238, 235, 228, 255))]:
    W = 5 * 820 + 40; H = 1180
    cv = Image.new("RGBA", (W, H), bg)
    d = ImageDraw.Draw(cv)
    fg = (240, 235, 220) if bgname == "dark" else (40, 36, 30)
    for i, m in enumerate(MATS5):
        a, b = load(f"tile_{m}_a.png"), load(f"tile_{m}_b.png")
        ox = 40 + i*820 + 410
        d.text((ox-120, 16), f"{m} 3x3 a", fill=fg)
        iso_grid(cv, [[a]*3 for _ in range(3)], ox, 130)
        d.text((ox-120, 560), f"{m} 3x3 a/b mix", fill=fg)
        iso_grid(cv, [[a if (r+c) % 3 else b for c in range(3)]
                      for r in range(3)], ox, 670)
    cv.convert("RGB").save(os.path.join(ROOT, f"preview_repeat_3x3_{bgname}.png"))

# all tiles sheet dark/light
names = sorted(os.listdir(TILES))
for bgname, bg in [("dark", (24, 24, 32, 255)), ("light", (238, 235, 228, 255))]:
    cols, cw, chh = 6, 300, 300
    rows = math.ceil(len(names)/cols)
    cv = Image.new("RGBA", (cols*cw+20, rows*chh+20), bg)
    d = ImageDraw.Draw(cv)
    fg = (240, 235, 220) if bgname == "dark" else (40, 36, 30)
    for i, fn in enumerate(names):
        t = load(fn)
        x, y = 10+(i % cols)*cw, 10+(i//cols)*chh
        cv.alpha_composite(t, (x+(cw-t.width)//2, y+30))
        d.text((x+12, y+8), fn.replace("tile_", "").replace(".png", ""),
               fill=fg)
    cv.convert("RGB").save(os.path.join(ROOT, f"preview_all_{bgname}.png"))

# mixed mini-map with transitions + terrace + approved props for family QC
for bgname, bg in [("dark", (24, 24, 32, 255)), ("light", (238, 235, 228, 255))]:
    g, g2 = load("tile_grass_a.png"), load("tile_grass_b.png")
    s, s2 = load("tile_stone_road_a.png"), load("tile_stone_road_b.png")
    mb, dt, co = (load("tile_marble_plaza_a.png"), load("tile_dirt_a.png"),
                  load("tile_corruption_a.png"))
    t_gs = load("tile_transition_grass_stone.png")
    t_gd = load("tile_transition_grass_dirt.png")
    t_dc = load("tile_transition_dirt_corruption.png")
    t_mg = load("tile_transition_marble_grass.png")
    # rows r (SE), cols c (NE); transition A=NW side means A toward -r
    t_gm = t_mg.transpose(Image.FLIP_LEFT_RIGHT).transpose(Image.FLIP_TOP_BOTTOM)
    grid = [
        [g,  g2, t_gs, s,  s2, s],
        [g2, g,  t_gs, s2, s,  s2],
        [g,  t_gm, mb, mb, t_gs, s],
        [g2, t_gm, mb, g,  t_gd, dt],
        [g,  g2, g,  t_dc, co, load("tile_corruption_b.png")],
    ]
    cv = Image.new("RGBA", (1900, 1250), bg)
    iso_grid(cv, grid, 950, 240)
    # terrace pieces raised at back-left / stairs front-right of map edge
    cliff, stairs = load("tile_terrace_cliff.png"), load("tile_terrace_stairs.png")
    cv.alpha_composite(cliff, (120, 60))
    cv.alpha_composite(stairs, (1620, 60))
    # approved props (family check only, not copied assets)
    try:
        shrine = Image.open(os.path.join(
            ROOT, "..", "..", "ch1-final-10-v2", "01_sanctuary_shrine.png")).convert("RGBA")
        tree = Image.open(os.path.join(
            ROOT, "..", "..", "ch1-final-10-v2", "03_ancient_tree.png")).convert("RGBA")
        sh = shrine.resize((int(shrine.width*0.62), int(shrine.height*0.62)),
                           Image.LANCZOS)
        tr = tree.resize((int(tree.width*0.62), int(tree.height*0.62)),
                         Image.LANCZOS)
        cv.alpha_composite(sh, (760, 300))
        cv.alpha_composite(tr, (1180, 520))
    except Exception as e:
        print("prop overlay skipped", e)
    cv.convert("RGB").save(os.path.join(ROOT, f"preview_mixed_{bgname}.png"))

# ---------- QC metrics ----------
qc = {}
for fn in sorted(os.listdir(TILES)):
    im = load(fn); a = np.asarray(im)
    alpha = a[..., 3]
    rgb = a[alpha > 0][:, :3].astype(float)
    hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(float)
    sat = hsv[..., 1][alpha > 0].mean()/255
    qc[fn] = dict(size=list(im.size),
                  colours=len(np.unique(rgb.astype(np.uint8), axis=0)),
                  semi_alpha=int(((alpha > 0) & (alpha < 255)).sum()),
                  mean_luma=round(float(rgb.mean(axis=0) @ [0.299, 0.587, 0.114]), 1),
                  mean_sat=round(float(sat), 3))
with open(os.path.join(ROOT, "qc.json"), "w") as f:
    json.dump(qc, f, indent=1)

meta = dict(
    set="Eclipsia Ch1 HD iso ground tiles v2 (maker-c-v2)",
    supersedes="maker-c (QC FAIL: flat procedural/neon/checkerboard)",
    method="concept-first: HD concept sheets in concepts/ referenced to approved "
           "shrine/house/tree; edge-matched crops; periodic-Poisson seamlessify; "
           "UV->diamond warp; terrace extracted from iso concept block",
    diamond_px=[256, 128], ratio="2:1 dimetric", pivot="diamond centre (128,64)",
    ppu=128, world_size="diamond = 2.0 x 1.0 u at PPU 128 (HD standard per QC systemic #1)",
    import_note="nearest-neighbour, integer scale only, hard alpha (0 semi-alpha)",
    light="above/front-left",
    canon="muted grass, warm cracked stone, subtle white marble (no gold motif), "
          "dirt, purple corruption organic only (no crystal shapes/glyphs)",
    variant_weights_suggestion=dict(common=0.7, variant=0.3,
                                    selection="deterministic cell hash"),
    tiles=meta_tiles)
with open(os.path.join(ROOT, "metadata.json"), "w") as f:
    json.dump(meta, f, indent=1)
print(json.dumps(qc, indent=1))
print("done", len(meta_tiles), "tiles")
