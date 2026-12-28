#!/usr/bin/env python3
"""Elyra dual pure-crystal dagger weapon layer — cycle15 candidate.

USER LOCK: short dual pure-crystal dagger blades, glowing white cracks,
separate layer. Sword/Scythe paused (later). No floating crystals in idle
(weapon layer is combat-only; idle = layer hidden / 0 crystals, D24).
Body poses: studio/evidence/elyra-final-cycle15/combat/ dual key poses
(placeholder blades erased + inpainted, crystal daggers drawn as a
separate layer aligned to the hands). Identity refs: locked
front-fixed / back-fixed / side-nocore (elyra-res). Candidate only —
look verdict = user. No integration.
"""
import hashlib, json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(ROOT, "../../../.."))
COMBAT = os.path.join(REPO, "studio/evidence/elyra-final-cycle15/combat")
SS = 3                      # supersample for dagger authoring
SCALE = 0.92                # combat 768 canvas -> 512x768 master (uniform)
FEET_Y = 736                # master feet baseline (combat convention)
BLADE_L = 132               # short dagger, combat-canvas px (figure ~680 tall)

# ---------- pure-crystal dagger (local coords: grip origin, blade +x) ----------
def crack_paths(seed, length=BLADE_L):
    rng = random.Random(seed)
    main, x, y = [], 4.0, rng.uniform(-3, 3)
    while x < length - 14:
        main.append((x, y)); x += rng.uniform(11, 20); y += rng.uniform(-6, 6)
        y = max(-8, min(8, y))
    main.append((length - 10, rng.uniform(-3, 1)))
    branches = []
    for i in range(1, len(main) - 1):
        if rng.random() < 0.75:
            bx, by = main[i]; s = rng.choice([-1, 1])
            pts = [(bx, by)]
            for _ in range(rng.randint(2, 3)):
                bx += rng.uniform(3, 9); by += s * rng.uniform(4, 8)
                pts.append((bx, max(-13, min(13, by))))
            branches.append(pts)
    return main, branches

def dagger(glow=1, crack_seed=7, flip=False):
    """Return (RGBA image, grip_origin_xy) at 1x. Pure crystal: no metal/gold."""
    W, H, OX, OY = 210, 110, 62, 55
    im = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    def P(pts): return [((x + OX) * SS, (y + OY) * SS) for x, y in pts]
    L = BLADE_L
    outline = [(-8, -12), (16, -16), (58, -13), (96, -8), (L, -2),
               (98, 6), (60, 11), (18, 15), (-8, 12)]
    # crystal body: translucent pale ice, faceted
    d.polygon(P(outline), fill=(168, 205, 228, 235))
    d.polygon(P([(-8, -12), (16, -16), (58, -13), (96, -8), (L, -2), (60, -1), (8, -2)]),
              fill=(226, 242, 252, 245))                                   # upper facet
    d.polygon(P([(8, -2), (60, -1), (L, -2), (98, 6), (60, 11), (18, 15), (-8, 12)]),
              fill=(112, 152, 190, 240))                                   # lower facet
    d.polygon(P([(16, -16), (44, -14), (34, -2), (8, -2)]), fill=(255, 255, 255, 200))
    d.polygon(P([(58, -13), (84, -10), (72, -1), (44, -2)]), fill=(196, 226, 246, 210))
    d.polygon(P([(34, 3), (66, 2), (60, 11), (30, 13)]), fill=(84, 122, 164, 215))
    d.polygon(P([(84, -10), (108, -6), (96, 2), (72, -1)]), fill=(240, 250, 255, 190))
    # crystal guard spikes (pure crystal, not a metal crossguard)
    d.polygon(P([(-10, -6), (-2, -26), (4, -8)]), fill=(190, 220, 242, 245))
    d.polygon(P([(-10, 6), (-2, 25), (4, 8)]), fill=(130, 170, 205, 245))
    # crystal grip stub + pommel shard (darker crystal, hand wraps it)
    d.polygon(P([(-40, -7), (-8, -9), (-8, 9), (-40, 7)]), fill=(96, 130, 168, 255))
    d.polygon(P([(-40, -7), (-8, -9), (-8, -1), (-40, 0)]), fill=(150, 186, 216, 255))
    for gx in (-34, -26, -18):                                             # grip facets
        d.line(P([(gx, -8), (gx + 3, 8)]), fill=(60, 92, 128, 255), width=2 * SS)
    d.polygon(P([(-40, -8), (-54, 0), (-40, 8), (-45, 0)]), fill=(206, 232, 250, 255))
    # glowing white cracks
    main, branches = crack_paths(crack_seed)
    glow_alpha = [70, 150, 235][glow]; core_w = [2, 3, 4][glow]
    halo = Image.new("RGBA", im.size, (0, 0, 0, 0)); hd = ImageDraw.Draw(halo)
    for pts in [main] + branches:
        hd.line(P(pts), fill=(255, 255, 255, glow_alpha), width=(core_w + 5) * SS, joint="curve")
    im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(3.2 * SS)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in branches:
        d.line(P(pts), fill=(255, 255, 255, 235), width=max(1, core_w - 1) * SS, joint="curve")
    d.line(P(main), fill=(255, 255, 255, 255), width=core_w * SS, joint="curve")
    # bright crystal edges + ridge
    d.line(P(outline + [outline[0]]), fill=(250, 253, 255, 255), width=2 * SS, joint="curve")
    d.line(P([(2, -2), (L - 4, -2)]), fill=(255, 255, 255, 220), width=1 * SS)
    im = im.resize((W, H), Image.LANCZOS)
    im = ImageOps.posterize(im.convert("RGB"), 5).convert("RGBA") \
        if False else im  # keep glow gradients; posterize would kill alpha
    if flip:
        im = im.transpose(Image.FLIP_TOP_BOTTOM)
    return harden(im, 110), (OX, OY)

def place(canvas, img, origin, grip_xy, angle_deg, scale=1.0):
    """Rotate dagger (blade +x) by angle (image coords, y down) around grip."""
    w, h = int(img.width * scale), int(img.height * scale)
    s = img.resize((w, h), Image.LANCZOS)
    ox, oy = origin[0] * scale, origin[1] * scale
    rot = s.rotate(-angle_deg, resample=Image.BICUBIC, center=(ox, oy), expand=False)
    canvas.alpha_composite(rot, (int(round(grip_xy[0] - ox)), int(round(grip_xy[1] - oy))))

# ---------- body pose prep: erase placeholder blades, inpaint, to master ----------
POSES = {  # name: (combat file, erase polylines, grips[(x,y,angle,flip)], trail_grip_idx)
 "ready":   ("elyra_dual_0_ready_768x768.png",
             [[(285,432),(212,492)], [(475,430),(555,490)]],
             [(275,445,150,False), (485,445,48,True)], None),
 "hit1":    ("elyra_dual_1_hit1_slash_768x768.png",
             [[(505,375),(608,492)], [(540,385),(620,335)],
              [(175,480),(260,455)], [(390,445),(475,470)]],
             [(505,372,55,False), (318,342,135,True)], 0),
 "hit2":    ("elyra_dual_2_hit2_backhand_768x768.png",
             [[(440,380),(520,455)], [(185,332),(218,316)]],
             [(222,324,142,False), (450,378,50,True)], 0),
 "hit3":    ("elyra_dual_3_hit3-4_cross_finisher_768x768.png",
             [[(340,475),(460,405)], [(440,395),(600,475)], [(345,468),(525,362)], [(350,320),(455,395)]],
             [(405,420,-55,False), (525,365,145,True)], 1),
 "recover": ("elyra_dual_4_recover_768x768.png",
             [[(282,432),(205,492)], [(478,438),(553,488)]],
             [(273,445,150,False), (487,448,48,True)], None),
}

def clean_body(name):
    fname, erases, grips, _ = POSES[name]
    im = Image.open(os.path.join(COMBAT, fname)).convert("RGBA")
    mask = Image.new("L", im.size, 0); md = ImageDraw.Draw(mask)
    for line in erases:
        md.line(line, fill=255, width=30, joint="curve")
        for x, y in line: md.ellipse([x-20, y-20, x+20, y+20], fill=255)
    for gx, gy, _, _ in grips:  # keep the hands
        md.ellipse([gx-19, gy-19, gx+19, gy+19], fill=0)
    a = np.array(im).astype(np.int16); m = np.array(mask) > 0
    opaque = a[:, :, 3] > 16
    erased = m & opaque
    # inpaint only erased px mostly surrounded by body (not blade-over-bg)
    from PIL import ImageFilter as F
    frac = np.array(Image.fromarray((opaque * 255).astype(np.uint8))
                    .filter(F.BoxBlur(12))).astype(float) / 255.0
    fill = erased & (frac > 0.72)
    known = opaque & ~erased
    col = a.copy(); col[~known] = 0
    todo = fill.copy()
    for _ in range(40):  # nearest-colour dilation into the hole
        if not todo.any(): break
        acc = np.zeros_like(col, dtype=np.float32); cnt = np.zeros(todo.shape, np.float32)
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            sh_k = np.roll(known, (dy, dx), (0, 1)); sh_c = np.roll(col, (dy, dx), (0, 1))
            acc += sh_c * sh_k[:, :, None]; cnt += sh_k
        new = todo & (cnt > 0)
        col[new] = (acc[new] / cnt[new][:, None]).astype(np.int16)
        known |= new; todo &= ~new
    out = a.copy()
    out[erased & ~fill] = 0                       # blade over background -> clear
    out[fill] = col[fill]; out[fill, 3] = 255     # blade over body -> inpaint
    body = Image.fromarray(out.astype(np.uint8), "RGBA")
    # combat 768 canvas -> 512x768 master, anchor cx 384->256, feet 736
    nw, nh = int(768 * SCALE), int(768 * SCALE)
    body = body.resize((nw, nh), Image.LANCZOS)
    master = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
    master.alpha_composite(body, (int(round(256 - 384 * SCALE)),
                                  int(round(FEET_Y - FEET_Y * SCALE))))
    return harden(master)  # pixel-art alpha: no semi-transparent fringe (120 M8)

def to_master_xy(x, y):
    return (256 + (x - 384) * SCALE, FEET_Y + (y - FEET_Y) * SCALE)

def harden(im, thresh=96):
    a=np.array(im); a[:,:,3]=np.where(a[:,:,3]>=thresh,255,0).astype(np.uint8)
    a[a[:,:,3]==0]=0; return Image.fromarray(a,"RGBA")

def trail_layer(grip, angle, sweep=36):
    im = Image.new("RGBA", (512, 768), (0, 0, 0, 0)); d = ImageDraw.Draw(im, "RGBA")
    r0, r1 = 34, BLADE_L * SCALE + 4
    for i in range(28):  # fading white arc behind the blade
        t = i / 28; ang = math.radians(angle - sweep * (1 - t))
        alpha = int(105 * t * t)
        p0 = (grip[0] + r0 * math.cos(ang), grip[1] + r0 * math.sin(ang))
        p1 = (grip[0] + r1 * math.cos(ang), grip[1] + r1 * math.sin(ang))
        d.line([p0, p1], fill=(235, 248, 255, alpha), width=7)
    im = im.filter(ImageFilter.GaussianBlur(3))
    a = np.array(im); a[:, :, :3] = (235, 248, 255)  # blur mixes transparent-black RGB; restore trail colour
    return Image.fromarray(a, "RGBA")

# attack sequence: (label, pose, body_dx, body_dy, angle_off, glow, trail?)
SEQ = [
 ("f00_ready",            "ready",   0, 0,   0, 1, False),
 ("f01_hit1_anticipate",  "hit1",   -7, 2, -20, 1, False),
 ("f02_hit1_slash",       "hit1",    5, 0,   6, 2, True),
 ("f03_hit1_follow",      "hit1",    8, 2,  22, 1, True),
 ("f04_hit2_anticipate",  "hit2",    6, 2,  18, 1, False),
 ("f05_hit2_backhand",    "hit2",   -5, 0,  -6, 2, True),
 ("f06_hit2_follow",      "hit2",   -8, 2, -22, 1, True),
 ("f07_hit3_cross_windup","hit3",    0, 3,  16, 1, False),
 ("f08_hit3_cross",       "hit3",    4, 0,   0, 2, True),
 ("f09_hit4_finisher",    "hit3",    7,-2, -18, 2, True),
 ("f10_recover",          "recover", 0, 0,   0, 1, False),
]

def save(im, rel):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p); return p

def metrics_for(path):
    im = Image.open(path).convert("RGBA"); a = np.array(im)
    alpha = a[:, :, 3]; opaque = alpha > 16
    cols = len(np.unique(a[opaque].reshape(-1, 4), axis=0)) if opaque.any() else 0
    ys, xs = np.where(opaque)
    # connected components (4-conn, iterative label via scipy-free flood on downsampled? use simple BFS on bbox)
    return {"file": os.path.relpath(path, ROOT), "size": list(im.size),
            "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
            "opaque_px": int(opaque.sum()), "colours_rgba": int(cols),
            "bbox": [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
                    if opaque.any() else None,
            "padding_lr_tb": [int(xs.min()), int(im.width - 1 - xs.max()),
                              int(ys.min()), int(im.height - 1 - ys.max())]
                             if opaque.any() else None}

def components(path):
    from scipy import ndimage
    m = np.array(Image.open(path).convert("RGBA"))[:, :, 3] > 16
    lab, n = ndimage.label(m)
    if not n: return []
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    return sorted((int(x) for x in sizes), reverse=True)

def main():
    files = []
    # --- standalone dagger layer sprites: 512 master / 256 cell ---
    variants = [("g0_dim-crack", dict(glow=0)), ("g1_standard", dict(glow=1)),
                ("g2_flare", dict(glow=2)), ("g1_crack-c0", dict(glow=1, crack_seed=3)),
                ("g1_crack-c2", dict(glow=1, crack_seed=19))]
    for label, kw in variants:
        for side, flip in (("right", False), ("left", True)):
            img, org = dagger(flip=flip, **kw)
            master = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
            place(master, img, org, (196, 286), -38, scale=2.05)
            files.append(save(master, f"master512/dagger_{side}_{label}_512x512.png"))
            files.append(save(harden(master.resize((256, 256), Image.LANCZOS)),
                              f"cell256/dagger_{side}_{label}_256x256.png"))
    # pair layer on the Elyra master canvas (ready-pose alignment, no body)
    bodies = {name: clean_body(name) for name in POSES}
    # --- attack frames: composite + separate weapon layer + trail layer ---
    seq_meta = []
    for label, pose, dx, dy, aoff, glow, trail in SEQ:
        _, _, grips, trail_idx = POSES[pose]
        body = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        body.alpha_composite(bodies[pose], (dx, dy))
        weapon = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        for i, (gx, gy, ang, flip) in enumerate(grips):
            img, org = dagger(glow=glow, crack_seed=7 + i * 11, flip=flip)
            mx, my = to_master_xy(gx, gy)
            place(weapon, img, org, (mx + dx, my + dy), ang + aoff, scale=SCALE)
        tr = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        if trail and trail_idx is not None:
            gx, gy, ang, _ = grips[trail_idx]
            mx, my = to_master_xy(gx, gy)
            tr = trail_layer((mx + dx, my + dy), ang + aoff)
        weapon = harden(weapon, 110)
        from scipy import ndimage
        lab, n = ndimage.label(np.array(weapon)[:, :, 3] > 16)
        if n:
            sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
            kill = np.isin(lab, [i + 1 for i, sz in enumerate(sizes) if sz < 8])
            wa = np.array(weapon); wa[kill] = 0; weapon = Image.fromarray(wa, "RGBA")
        comp = body.copy(); comp.alpha_composite(weapon)  # validator composite: body+weapon
        prev = body.copy(); prev.alpha_composite(tr); prev.alpha_composite(weapon)
        files.append(save(prev, f"attack/preview-with-trail/elyra_dual_{label}_512x768.png"))
        files.append(save(comp, f"attack/master512/elyra_dual_{label}_512x768.png"))
        files.append(save(harden(comp.resize((256, 384), Image.LANCZOS)),
                          f"attack/cell256/elyra_dual_{label}_256x384.png"))
        files.append(save(weapon, f"attack/weapon-layer/elyra_dual_{label}_weapon_512x768.png"))
        files.append(save(harden(weapon.resize((256, 384), Image.LANCZOS)),
                          f"attack/weapon-layer/elyra_dual_{label}_weapon_256x384.png"))
        if trail:
            files.append(save(tr, f"attack/trail-layer/elyra_dual_{label}_trail_512x768.png"))
        seq_meta.append({"frame": label, "pose": pose, "body_offset": [dx, dy],
                         "dagger_angle_offset_deg": aoff, "glow": glow, "trail": trail,
                         "grips_master_xy": [[round(to_master_xy(g[0], g[1])[0] + dx, 1),
                                              round(to_master_xy(g[0], g[1])[1] + dy, 1),
                                              g[2] + aoff] for g in grips]})
    # ready pair as standalone layer sprite on master canvas
    files.append(save(Image.open(os.path.join(
        ROOT, "attack/weapon-layer/elyra_dual_f00_ready_weapon_512x768.png")),
        "master512/dagger_pair_ready-layer_512x768.png"))

    # --- contact sheet + GIF preview ---
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    def dark(im): 
        bg = Image.new("RGBA", im.size, (16, 14, 22, 255)); bg.alpha_composite(im); return bg
    sheet = Image.new("RGBA", (1560, 1240), (16, 14, 22, 255)); sd = ImageDraw.Draw(sheet)
    sd.text((24, 16), "ELYRA DUAL — PURE-CRYSTAL DAGGERS, GLOWING WHITE CRACKS, SEPARATE LAYER — CANDIDATE (look verdict: user)",
            font=font, fill=(240, 205, 120, 255))
    sd.text((24, 44), "Short dual crystal blades only. Sword/Scythe paused. No floating crystals in idle (weapon layer hidden).",
            font=small, fill=(200, 200, 215, 255))
    x = 24
    for label, _ in variants:
        im = dark(Image.open(os.path.join(ROOT, f"master512/dagger_right_{label}_512x512.png"))
                  .resize((288, 288), Image.LANCZOS))
        sheet.alpha_composite(im, (x, 78)); sd.text((x, 372), label, font=small, fill=(220,220,230,255)); x += 300
    for row, (title, pat) in enumerate([
            ("ATTACK PREVIEW (body + trail + weapon layer; validator composite = body+weapon)", "attack/preview-with-trail/elyra_dual_{}_512x768.png"),
            ("WEAPON LAYER ONLY (separate, same canvas/anchor)", "attack/weapon-layer/elyra_dual_{}_weapon_512x768.png")]):
        y0 = 410 + row * 300
        sd.text((24, y0), title, font=font, fill=(240, 205, 120, 255))
        for i, (label, *_ ) in enumerate(SEQ):
            im = dark(Image.open(os.path.join(ROOT, pat.format(label)))
                      .resize((128, 192), Image.LANCZOS))
            sheet.alpha_composite(im, (24 + i * 138, y0 + 30))
            sd.text((24 + i * 138, y0 + 228), label[4:], font=small, fill=(220,220,230,255))
    sd.text((24, 1196), "Poses: combat dual key poses, placeholder blades erased/inpainted. Trail = separate layer. 512x768 master / 256x384 cell.",
            font=small, fill=(200,200,215,255))
    files.append(save(sheet.convert("RGB"), "contact_sheet_weapon_dual.png"))
    gif = [dark(Image.open(os.path.join(ROOT, f"attack/preview-with-trail/elyra_dual_{l}_512x768.png"))
                .resize((256, 384), Image.LANCZOS)).convert("RGB") for l, *_ in SEQ]
    gif[0].save(os.path.join(ROOT, "preview_attack_loop.gif"), save_all=True,
                append_images=gif[1:], duration=[420,150,110,140,150,110,140,170,120,220,420], loop=0)
    files.append(os.path.join(ROOT, "preview_attack_loop.gif"))

    # --- validator + metrics ---
    val = {}
    for key, args in {
        "composite_master": ["--tier", "elyra", "--master", "--no-directions",
                             os.path.join(ROOT, "attack/master512")],
        "composite_cell": ["--tier", "elyra", "--no-directions",
                           os.path.join(ROOT, "attack/cell256")]}.items():
        r = subprocess.run([sys.executable, os.path.join(REPO, "tools/studio/sprite_validator.py")]
                           + args, capture_output=True, text=True)
        val[key] = {"exit": r.returncode, "stdout": r.stdout[-6000:], "stderr": r.stderr[-2000:]}
    weapon_checks = {}
    for label, *_ in SEQ:
        p = os.path.join(ROOT, f"attack/weapon-layer/elyra_dual_{label}_weapon_512x768.png")
        a = np.array(Image.open(p).convert("RGBA")); op = a[:, :, 3] > 16
        rgb = a[:, :, :3].astype(int)
        purple = op & (rgb[:,:,2] > 90) & (rgb[:,:,2] > rgb[:,:,1] + 30) & (rgb[:,:,0] > rgb[:,:,1] + 20)
        white = op & (rgb.min(axis=2) > 235)
        gold = op & (rgb[:,:,0] > 150) & (rgb[:,:,1] > 100) & (rgb[:,:,2] < 90)
        weapon_checks[label] = {"components_px": components(p),
                                "purple_px": int(purple.sum()), "gold_metal_px": int(gold.sum()),
                                "bright_white_crack_glow_px": int(white.sum())}
    manifest = {
        "status": "CANDIDATE - not integrated, look verdict = user (NOT RUN)",
        "user_lock": "short dual pure-crystal dagger blades, glowing white cracks, separate layer; "
                     "Sword/Scythe paused for later; no floating crystals in idle",
        "supersedes": "D24 weapon-form OPEN for the Dual form only; Sword/Scythe remain paused/open",
        "refs": ["~/workspace/elyra-res/front-fixed-512x768-128c.png",
                 "~/workspace/elyra-res/back-fixed-512x768-128c.png",
                 "~/workspace/elyra-res/side-nocore-512x768-128c.png",
                 "studio/evidence/elyra-final-cycle15/combat/ dual key poses (placeholder blades erased/inpainted)"],
        "design": {"blade": "faceted translucent white/pale-ice crystal, bright edges, central ridge; "
                            "crystal guard spikes + darker crystal grip/pommel shard; NO metal, NO gold",
                   "cracks": "glowing white branching cracks inside the blade (g0 dim / g1 standard / g2 flare; crack seeds c0/c1/c2)",
                   "length": f"blade {BLADE_L}px on combat canvas (~{round(BLADE_L*SCALE)}px master, figure ~625px) = short dagger",
                   "idle": "weapon layer hidden in idle; 0 floating crystals (D24). Daggers appear ready/attack only."},
        "canvas": {"master": [512, 768], "cell": [256, 384], "anchor_cx_master": 256,
                   "feet_baseline_master": FEET_Y, "combat_scale": SCALE,
                   "note": "uniform 0.92 from 768 combat canvas so wide swings fit the 512 master with padding"},
        "sequence": seq_meta,
        "timing_note": "existing Dual chain 4 hits / 0.92s referenced only; combat not redesigned. "
                       "GIF durations are preview pacing, not a timing lock.",
        "weapon_layer_checks": weapon_checks,
        "validator": val,
        "files": [metrics_for(p) for p in files if p.endswith(".png")],
    }
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    with open(os.path.join(ROOT, "validator-metrics.txt"), "w") as f:
        for k, v in val.items():
            f.write(f"== {k} exit={v['exit']} ==\n{v['stdout']}\n{v['stderr']}\n")
        f.write("\n== weapon layer checks (own metrics; sprite_validator identity tier N/A to a weapon-only layer) ==\n")
        f.write(json.dumps(weapon_checks, indent=1))
    print("files:", len(files))
    for k, v in val.items(): print(k, "exit", v["exit"]); print(v["stdout"][-2500:])
    print(json.dumps(weapon_checks, indent=1))

if __name__ == "__main__":
    main()
