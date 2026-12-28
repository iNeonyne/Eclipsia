#!/usr/bin/env python3
"""Eclipsia Ch1 cast+enemy sprite builder (candidate art, cutout-warp animation).
Normalizes existing detailed bases to Elyra's 256x384 gameplay cell (feet y=368),
adds anti-flat volume shading (key light gradient, rim, ground AO/contact shadow),
derives idle/talk (cast) and idle/walk/attack/hurt/death (enemies) via mesh-bend
warps, draws iso ground telegraph shapes, packs per-character atlases and emits
Blazium/Godot SpriteFrames .tres. Windup (telegraph) durations >= 0.45s canon floor.
"""
import json, math, os, random, shutil
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

HOME = os.path.expanduser("~")
SRC_CAST = f"{HOME}/workspace/your_files/ch1-assets/cast_enemies_vfx_ui/cast"
SRC_EN = f"{HOME}/workspace/your_files/ch1-assets/cast_enemies_vfx_ui/enemies"
OUT = f"{HOME}/workspace/your_files/cast-enemy-ch1"
PROJ = f"{HOME}/workspace/Eclipsia-Godot/assets/characters/cast_ch1"
CELL_W, CELL_H, GROUND = 320, 384, 368  # wider than Elyra 256 for weapons/banner; height+ground = matched scale
random.seed(7)

# name, source, target body height px, kind, windup_s, telegraph shape
CAST = [
    ("nia",   f"{SRC_CAST}/char_nia.png",   262),
    ("maren", f"{SRC_CAST}/char_maren.png", 348),  # incl. staff top; body ~330
    ("alba",  f"{SRC_CAST}/char_alba.png",  308),
]
ENEMIES = [
    # key, source, height, windup, shape, label
    ("remnant_soldier",  f"{SRC_EN}/enemy_remnant_soldier.png", 322, 0.55, "sector",      "Remnant Soldier"),
    ("husk_runner",      f"{SRC_EN}/enemy_rusher.png",          218, 0.50, "line",        "Husk Runner"),
    ("grave_mite",       f"{SRC_EN}/enemy_swarm_husk.png",      178, 0.45, "circle_small","Grave Mite (swarm husk)"),
    ("banner_warden",    f"{SRC_EN}/enemy_shield_remnant.png",  336, 0.70, "sector_wide", "Banner Warden (shield)"),
    ("pool_acolyte",     f"{SRC_EN}/enemy_caster.png",          332, 0.80, "circle_target","Pool Acolyte (caster)"),
    ("standard_remnant", f"{SRC_EN}/enemy_remnant_soldier.png", 352, 0.65, "ring_buff",   "Standard Remnant (support, derived)"),
    ("battlefield_brute",f"{SRC_EN}/enemy_bruiser.png",         344, 0.90, "circle_slam", "Battlefield Brute"),
    ("corrupted_remnant_boss", f"{SRC_EN}/boss_corrupted_remnant.png", 356, 0.75, "sector_boss", "Corrupted Remnant (boss)"),
]

def load_trim(path):
    im = Image.open(path).convert("RGBA")
    return im.crop(im.getchannel("A").getbbox())

def volume_shade(im, warm=1.0):
    """Anti-flat pass: top-left warm key, bottom-right cool falloff, rim light, AO base."""
    w, h = im.size
    import numpy as np
    arr = np.asarray(im).astype(np.float32)
    gy = np.linspace(1.10, 0.86, h)[:, None]
    gx = np.linspace(1.05, 0.94, w)[None, :]
    m = gy * gx
    arr[..., 0] *= m * 1.03 * warm
    arr[..., 1] *= m
    arr[..., 2] *= m * 0.97
    # AO near ground contact (bottom 12%)
    ao = np.ones((h, 1), np.float32); ao[int(h*0.88):] = np.linspace(1.0, 0.78, h - int(h*0.88))[:, None]
    arr[..., :3] *= ao[:, :, None] if False else ao[..., None]
    out = Image.fromarray(np.clip(arr, 0, 255).astype("uint8"), "RGBA")
    # rim light: bright warm edge on top-left silhouette
    alpha = out.getchannel("A")
    edge = alpha.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 40 else 0)
    rim = Image.new("RGBA", (w, h), (255, 226, 170, 0))
    rim.putalpha(edge.filter(ImageFilter.GaussianBlur(1)).point(lambda v: int(v * 0.55)))
    rim = rim.transform((w, h), Image.AFFINE, (1, 0, 2, 0, 1, 2))  # shift toward light side
    rim.putalpha(Image.composite(rim.getchannel("A"), Image.new("L", (w, h), 0), alpha))
    out.alpha_composite(rim)
    return out

def make_standard(soldier_trim):
    """Derived support: soldier + tall navy banner behind (silhouette = tall pole)."""
    w, h = soldier_trim.size
    canvas = Image.new("RGBA", (w + 150, h + 130), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    pole_x = 78
    d.rectangle([pole_x - 5, 8, pole_x + 5, h + 118], fill=(74, 52, 34, 255))
    d.rectangle([pole_x - 5, 8, pole_x - 1, h + 118], fill=(120, 88, 54, 255))
    d.polygon([(pole_x, -2), (pole_x + 16, 26), (pole_x, 44), (pole_x - 16, 26)], fill=(196, 158, 74, 255))
    # banner cloth with tattered hem, navy + gold trim + purple sigil
    bx0, bx1, by0, by1 = pole_x + 6, pole_x + 128, 34, 300
    cloth = [(bx0, by0), (bx1, by0 + 14), (bx1 - 8, by1 - 46), (bx1 - 42, by1), (bx0 + 46, by1 - 30), (bx0 + 8, by1 - 70)]
    d.polygon(cloth, fill=(38, 46, 86, 255))
    d.polygon([(bx0 + 10, by0 + 12), (bx1 - 12, by0 + 24), (bx1 - 18, by1 - 60), (bx0 + 52, by1 - 44), (bx0 + 18, by1 - 78)],
              fill=(52, 62, 112, 255))
    d.line(cloth + [cloth[0]], fill=(196, 158, 74, 255), width=6)
    cx, cy = (bx0 + bx1) // 2, 150
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=(168, 92, 255, 255), width=7)
    d.polygon([(cx, cy - 26), (cx + 10, cy), (cx, cy + 26), (cx - 10, cy)], fill=(168, 92, 255, 255))
    canvas.alpha_composite(soldier_trim, (110, 130))
    return canvas.crop(canvas.getchannel("A").getbbox())

def normalize(trim, target_h):
    scale = target_h / trim.height
    nw = max(1, round(trim.width * scale))
    if nw > CELL_W - 16:
        scale = (CELL_W - 16) / trim.width
        nw, target_h = CELL_W - 16, round(trim.height * scale)
    body = trim.resize((nw, target_h), Image.LANCZOS)
    body = ImageEnhance.Color(body).enhance(1.06)
    body = ImageEnhance.Sharpness(body).enhance(1.25)
    return volume_shade(body)

def bend(body, top_dx=0.0, mid_dx=0.0, squash=1.0, stretch_x=1.0):
    """Mesh warp: horizontal offset grows toward top (lean/nod), anchored at feet."""
    w, h = body.size
    cols, rows = 4, 6
    mesh = []
    for r in range(rows):
        y0, y1 = int(h * r / rows), int(h * (r + 1) / rows)
        for c in range(cols):
            x0, x1 = int(w * c / cols), int(w * (c + 1) / cols)
            def off(y):
                t = 1 - y / h
                return top_dx * t * t + mid_dx * math.sin(t * math.pi)
            mesh.append(((x0, y0, x1, y1),
                         (x0 - off(y0), y0, x0 - off(y1), y1, x1 - off(y1), y1, x1 - off(y0), y0)))
    out = body.transform((w, h), Image.MESH, mesh, Image.BICUBIC)
    if squash != 1.0 or stretch_x != 1.0:
        out = out.resize((max(1, round(w * stretch_x)), max(1, round(h * squash))), Image.LANCZOS)
    return out

def flash(body, color, amt):
    sil = Image.new("RGBA", body.size, color + (255,))
    sil.putalpha(body.getchannel("A"))
    return Image.blend(body, sil, amt)

def dissolve(body, frac):
    import numpy as np
    arr = np.asarray(body).copy()
    h = arr.shape[0]
    rng = np.random.default_rng(11)
    thresh = (np.linspace(0, 1, h)[:, None] ** 1.4)  # erode from bottom up
    noise = rng.random(arr.shape[:2]) * 0.55
    kill = (thresh + noise) > (1.25 - frac * 1.15)
    arr[..., 3] = np.where(kill, 0, arr[..., 3])
    out = Image.fromarray(arr, "RGBA")
    d = ImageDraw.Draw(out)
    for _ in range(int(46 * frac)):
        x = random.uniform(0, body.width); y = body.height - random.uniform(0, body.height * frac)
        s = random.uniform(2, 6)
        d.polygon([(x, y - s), (x + s * .6, y), (x, y + s), (x - s * .6, y)],
                  fill=(178, 102, 255, int(220 * (1 - frac * .5))))
    return out

def place(body, dx=0, dy=0, shadow_w=None, alpha=255, marker=False, arc=False, glow=None):
    cell = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    sw = shadow_w or int(body.width * 0.72)
    sh = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([CELL_W//2 - sw // 2, GROUND - 13, CELL_W//2 + sw // 2, GROUND + 9], fill=(10, 8, 18, 105))
    cell.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    b = body
    if glow:
        g = Image.new("RGBA", b.size, glow + (255,)); g.putalpha(b.getchannel("A"))
        g = g.filter(ImageFilter.GaussianBlur(7))
        cell.alpha_composite(g, (CELL_W//2 - b.width // 2 + dx, GROUND - b.height + dy))
    if alpha < 255:
        b = b.copy(); b.putalpha(b.getchannel("A").point(lambda v: int(v * alpha / 255)))
    cell.alpha_composite(b, (CELL_W//2 - b.width // 2 + dx, GROUND - b.height + dy))
    if arc:
        ov = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for i, (rr, al) in enumerate([(118, 150), (102, 110), (86, 70)]):
            d.arc([CELL_W//2 - rr + 26, GROUND - 250, CELL_W//2 + rr + 26, GROUND - 250 + rr * 2],
                  start=-58, end=64, fill=(226, 196, 255, al), width=13 - i * 3)
        cell.alpha_composite(ov.filter(ImageFilter.GaussianBlur(2)))
    if marker:
        d = ImageDraw.Draw(cell); cx, cy = CELL_W//2, max(16, GROUND - body.height - 20)
        d.polygon([(cx, cy - 13), (cx + 10, cy), (cx, cy + 13), (cx - 10, cy)], fill=(255, 64, 64, 255),
                  outline=(255, 230, 200, 255))
    return cell

def cast_frames(body):
    idle = [place(bend(body, top_dx=dx, squash=sq), dy=dy)
            for dx, sq, dy in [(0, 1.0, 0), (2.5, 1.008, -1), (0, 1.014, -2), (-2.5, 1.008, -1)]]
    talk = [place(bend(body, top_dx=dx, mid_dx=md, squash=sq), dy=dy)
            for dx, md, sq, dy in [(0, 0, 1.0, 0), (5, 2, 1.006, -2), (8, 3, 1.0, -1),
                                   (3, 1, 0.994, 1), (-4, -2, 1.006, -2), (-7, -3, 1.0, -1)]]
    return {"idle": (idle, 6.0, [1]*4), "talk": (talk, 8.0, [1]*6)}

def enemy_frames(body, windup):
    idle = [place(bend(body, top_dx=dx, squash=sq), dy=dy)
            for dx, sq, dy in [(0, 1.0, 0), (2, 1.01, -1), (0, 1.016, -2), (-2, 1.01, -1)]]
    walk = []
    for i in range(6):
        ph = i / 6 * math.tau
        walk.append(place(bend(body, top_dx=6 + 3 * math.sin(ph), mid_dx=4 * math.sin(ph),
                               squash=1 + 0.012 * abs(math.sin(ph))),
                          dx=int(3 * math.sin(ph)), dy=-int(4 * abs(math.sin(ph)))))
    # attack: 3 windup (telegraph) + 2 strike + 2 recover; durations at 10fps sum windup
    w_each = windup * 10 / 3
    atk = [
        place(bend(body, top_dx=-7, squash=0.985), glow=(150, 60, 220)),
        place(bend(body, top_dx=-13, squash=0.965, stretch_x=1.02), glow=(190, 70, 240), marker=True),
        place(bend(body, top_dx=-16, squash=0.955, stretch_x=1.03), glow=(230, 80, 255), marker=True),
        place(bend(body, top_dx=20, squash=1.02, stretch_x=1.04), dx=10, arc=True),
        place(bend(body, top_dx=13, squash=1.008), dx=6, arc=True),
        place(bend(body, top_dx=5, squash=0.99), dx=2),
        place(bend(body, top_dx=-2, squash=0.995)),
    ]
    hurt = [place(flash(bend(body, top_dx=-12, squash=0.97), (255, 240, 235), 0.75), dx=-7),
            place(flash(bend(body, top_dx=-6), (255, 90, 80), 0.35), dx=-3)]
    death = [place(bend(body, top_dx=-8, squash=0.97), alpha=235),
             place(dissolve(bend(body, top_dx=-12, squash=0.93), 0.25), alpha=215),
             place(dissolve(bend(body, top_dx=-16, squash=0.86), 0.5), alpha=180),
             place(dissolve(bend(body, top_dx=-20, squash=0.76), 0.75), alpha=135),
             place(dissolve(bend(body, top_dx=-24, squash=0.64), 0.95), alpha=80)]
    return {"idle": (idle, 6.0, [1]*4), "walk": (walk, 9.0, [1]*6),
            "attack": (atk, 10.0, [w_each]*3 + [1.2, 1.6, 2.2, 2.6]),
            "hurt": (hurt, 12.0, [1, 2]), "death": (death, 7.0, [1, 1, 1, 1, 2])}

def telegraph(shape, stage):
    """Iso ground shape 256x128, stage 0..2 = fill progress toward impact."""
    im = Image.new("RGBA", (256, 128), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fill_a = [70, 120, 185][stage]
    red, edge = (255, 52, 64, fill_a), (255, 96, 96, 235)
    if shape == "ring_buff":
        gold = (255, 196, 84, [90, 140, 200][stage])
        for rr in (104, 78):
            for a0 in range(0, 360, 24):
                d.arc([128 - rr, 64 - rr // 2, 128 + rr, 64 + rr // 2], a0, a0 + 14, fill=gold, width=6)
        return im
    if shape.startswith("line"):
        ln = [70, 105, 128][stage]
        d.polygon([(20, 52), (20 + ln * 1.7, 52), (20 + ln * 1.7 + 22, 64), (20 + ln * 1.7, 76), (20, 76)], fill=red)
        d.line([(20, 52), (236, 52), (248, 64), (236, 76), (20, 76), (20, 52)], fill=edge, width=3)
        return im
    radii = {"circle_small": 52, "circle_target": 66, "circle_slam": 112}.get(shape)
    if radii:
        d.ellipse([128 - radii, 64 - radii // 2, 128 + radii, 64 + radii // 2], fill=red, outline=edge, width=3)
        r2 = int(radii * [0.35, 0.65, 1.0][stage])
        d.ellipse([128 - r2, 64 - r2 // 2, 128 + r2, 64 + r2 // 2], outline=(255, 220, 220, 230), width=3)
        return im
    # sectors (soldier / warden wide / boss) opening to the right, iso-squashed
    spread = {"sector": 46, "sector_wide": 72, "sector_boss": 58}[shape]
    R = 118
    pts = [(52, 64)]
    for a in range(-spread, spread + 1, 4):
        rad = math.radians(a)
        pts.append((52 + R * math.cos(rad) * 1.55, 64 + R * math.sin(rad) * 0.52))
    d.polygon(pts, fill=red)
    d.line(pts + [pts[0]], fill=edge, width=3)
    r2 = R * [0.4, 0.7, 1.0][stage]
    arc = [(52 + r2 * math.cos(math.radians(a)) * 1.55, 64 + r2 * math.sin(math.radians(a)) * 0.52)
           for a in range(-spread, spread + 1, 4)]
    d.line(arc, fill=(255, 220, 220, 230), width=3)
    return im

def pack_atlas(anims):
    rows = list(anims.items())
    cols = max(len(v[0]) for _, v in rows)
    atlas = Image.new("RGBA", (cols * CELL_W, len(rows) * CELL_H), (0, 0, 0, 0))
    regions = {}
    for r, (name, (frames, speed, durs)) in enumerate(rows):
        regions[name] = []
        for c, f in enumerate(frames):
            atlas.alpha_composite(f, (c * CELL_W, r * CELL_H))
            regions[name].append((c * CELL_W, r * CELL_H))
    return atlas, regions

def write_tres(path, atlas_res, anims, regions):
    lines = []
    total = 1 + sum(len(v[0]) for v in anims.values())
    lines.append(f'[gd_resource type="SpriteFrames" load_steps={total + 1} format=3]\n')
    lines.append(f'[ext_resource type="Texture2D" path="{atlas_res}" id="1_atlas"]\n')
    ids = {}
    n = 0
    for name, (frames, speed, durs) in anims.items():
        for i, (x, y) in enumerate(regions[name]):
            n += 1; ids[(name, i)] = f"AtlasTexture_{n}"
            lines.append(f'[sub_resource type="AtlasTexture" id="AtlasTexture_{n}"]')
            lines.append('atlas = ExtResource("1_atlas")')
            lines.append(f'region = Rect2({x}, {y}, {CELL_W}, {CELL_H})\n')
    lines.append('[resource]')
    anim_strs = []
    for name, (frames, speed, durs) in anims.items():
        fr = ", ".join(
            f'{{\n"duration": {durs[i]:.3f},\n"texture": SubResource("{ids[(name, i)]}")\n}}'
            for i in range(len(frames)))
        loop = "true" if name in ("idle", "talk", "walk") else "false"
        anim_strs.append(f'{{\n"frames": [{fr}],\n"loop": {loop},\n"name": &"{name}",\n"speed": {speed}\n}}')
    lines.append("animations = [" + ", ".join(anim_strs) + "]")
    open(path, "w").write("\n".join(lines) + "\n")

def main():
    for d in (f"{OUT}/frames", f"{OUT}/atlases", f"{OUT}/telegraphs", PROJ):
        os.makedirs(d, exist_ok=True)
    manifest = {"cell": [CELL_W, CELL_H], "ground_y": GROUND, "elyra_reference_cell": [256, 384],
                "caps": {"max_enemies_alive": 6, "max_major_telegraphs": 3, "telegraph_floor_s": 0.45},
                "characters": {}}
    bodies = {}
    jobs = [(n, s, h, "cast", None, None, n.title()) for n, s, h in CAST] + \
           [(k, s, h, "enemy", w, sh, lbl) for k, s, h, w, sh, lbl in ENEMIES]
    for name, src, height, kind, windup, shape, label in jobs:
        trim = load_trim(src)
        if name == "standard_remnant":
            trim = make_standard(trim)
        body = normalize(trim, height)
        bodies[name] = body
        anims = cast_frames(body) if kind == "cast" else enemy_frames(body, windup)
        os.makedirs(f"{OUT}/frames/{name}", exist_ok=True)
        for aname, (frames, speed, durs) in anims.items():
            for i, f in enumerate(frames):
                f.save(f"{OUT}/frames/{name}/{name}_{aname}_{i}.png")
        atlas, regions = pack_atlas(anims)
        atlas.save(f"{OUT}/atlases/{name}_atlas.png")
        atlas.save(f"{PROJ}/{name}_atlas.png")
        write_tres(f"{PROJ}/{name}_spriteframes.tres",
                   f"res://assets/characters/cast_ch1/{name}_atlas.png", anims, regions)
        shutil.copy(f"{PROJ}/{name}_spriteframes.tres", f"{OUT}/atlases/{name}_spriteframes.tres")
        manifest["characters"][name] = {
            "label": label, "kind": kind, "source": os.path.basename(src),
            "body_px": list(body.size), "windup_telegraph_s": windup, "telegraph_shape": shape,
            "animations": {a: {"frames": len(v[0]), "speed_fps": v[1],
                               "frame_durations": [round(x, 3) for x in v[2]]}
                           for a, v in anims.items()}}
        print(name, body.size, {a: len(v[0]) for a, v in anims.items()})
    # telegraph sheets: one row per enemy, 3 stages
    tg = Image.new("RGBA", (3 * 256, len(ENEMIES) * 128), (0, 0, 0, 0))
    for r, (k, s, h, w, shape, lbl) in enumerate(ENEMIES):
        for stage in range(3):
            t = telegraph(shape, stage)
            t.save(f"{OUT}/telegraphs/telegraph_{k}_{stage}.png")
            tg.alpha_composite(t, (stage * 256, r * 128))
    tg.save(f"{OUT}/telegraphs/telegraphs_atlas.png")
    tg.save(f"{PROJ}/telegraphs_atlas.png")
    json.dump(manifest, open(f"{OUT}/manifest.json", "w"), indent=2)
    shutil.copy(f"{OUT}/manifest.json", f"{PROJ}/manifest.json")
    make_preview(bodies)
    print("done")

def make_preview(bodies):
    from PIL import ImageFont
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)
    elyra = Image.open(f"{HOME}/workspace/Eclipsia-Godot/assets/characters/elyra_lane3_256/elyra_se.png").convert("RGBA")
    W = 8 * 320
    img = Image.new("RGBA", (W, 384 * 3 + 150), (34, 36, 50, 255))
    d = ImageDraw.Draw(img)
    d.text((18, 12), "Eclipsia Ch1 cast + enemies — 320x384 cells (weapon clearance), same px scale/feet y=368 as Elyra 256x384 (left)", font=font, fill=(255, 240, 210))
    # row1 cast idle/talk + elyra, on light strip for contrast check
    d.rectangle([0, 48, W, 48 + 384], fill=(196, 190, 178, 255))
    img.alpha_composite(elyra, (32, 48)); d.text((10, 56), "ELYRA ref", font=small, fill=(40, 40, 40))
    col = 1
    for name in ("nia", "maren", "alba"):
        for anim in ("idle_0", "talk_2"):
            f = Image.open(f"{OUT}/frames/{name}/{name}_{anim}.png")
            img.alpha_composite(f, (col * 320, 48))
            d.text((col * 320 + 10, 56), f"{name} {anim}", font=small, fill=(40, 40, 40)); col += 1
    # row2 enemies idle, row3 windup w/ telegraph under feet
    d.text((18, 48 + 384 + 8), "Enemies idle (dark bg)", font=font, fill=(255, 240, 210))
    d.text((18, 48 + 768 + 8), "Enemies attack windup frame 2 + ground telegraph stage 2 (red = danger, gold dashed = buff ring)", font=font, fill=(255, 240, 210))
    for i, (k, s, h, w, shape, lbl) in enumerate(ENEMIES):
        f = Image.open(f"{OUT}/frames/{k}/{k}_idle_0.png")
        img.alpha_composite(f, (i * 320, 48 + 384 + 42))
        d.text((i * 320 + 8, 48 + 384 + 46), f"{k}\nwindup {w:.2f}s", font=small, fill=(255, 255, 255))
        tg = Image.open(f"{OUT}/telegraphs/telegraph_{k}_2.png")
        img.alpha_composite(tg, (i * 320 + 32, 48 + 768 + 42 + 384 - 118))
        f2 = Image.open(f"{OUT}/frames/{k}/{k}_attack_2.png")
        img.alpha_composite(f2, (i * 320, 48 + 768 + 42))
    img.convert("RGB").save(f"{OUT}/preview_cast_enemy_ch1.png")
    # animated proof: cast talk + soldier attack cycle side by side
    seq = []
    talk = [Image.open(f"{OUT}/frames/nia/nia_talk_{i}.png") for i in range(6)]
    atk = [Image.open(f"{OUT}/frames/remnant_soldier/remnant_soldier_attack_{i}.png") for i in range(7)]
    for i in range(14):
        fr = Image.new("RGBA", (640, 384), (34, 36, 50, 255))
        fr.alpha_composite(talk[i % 6], (0, 0))
        tg = Image.open(f"{OUT}/telegraphs/telegraph_remnant_soldier_{min(2, i % 7)}.png") if i % 7 < 3 else None
        if tg: fr.alpha_composite(tg, (352, 384 - 118))
        fr.alpha_composite(atk[i % 7], (320, 0))
        seq.append(fr.convert("RGB"))
    seq[0].save(f"{OUT}/preview_talk_attack.gif", save_all=True, append_images=seq[1:], duration=140, loop=0)

if __name__ == "__main__":
    main()
