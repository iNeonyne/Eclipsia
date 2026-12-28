#!/usr/bin/env python3
"""Cycle-5 disjoint stretch: combat intermediate (odd-sector) poses +
8-dir RGB-noise compression + preview. No main/controller edits.

Combat intermediates derive from the landed baked set the controller
actually drives (assets/characters/elyra_ch1, 256x384 cells, body +
separate 12-shard layer, rows = 8 dirs). Each odd sector takes its
previous even neighbour's combat frames and applies a turn-parallax
transform about the feet pivot (128,368): body leans/shifts toward the
intermediate facing, shard layer leads further (arc swings ahead of
the body), slight x-foreshorten. Candidate art; painted 16-dir combat
rows replace these 1:1 (same anim names <action>_<odd>).

Outputs (all disjoint from main/controller):
  assets/characters/elyra_hd2d_16dir/combat_cycle5/
    elyra_<action>_<layer>_odd.png  (5 actions x body/shards,
      rows = 8 odd dirs in sector order, cols = frames)
    elyra_combat_odd_body_spriteframes.tres / _shards_ (40 anims each)
    manifest_cycle5.json, preview_cycle5_combat.png/.jpg, preview gif
  scripts/hd2d/combat_pose.gd is hand-written alongside (pose math).

8-dir compression: elyra_hd2d_8dir/*.png in place, atomic rename per
file, zero RGB+alpha where alpha<8 (invisible under alpha_cut DISCARD
0.5; visible pixels alpha>=8 verified byte-identical before replace).
Disjoint-safe: controller/main no longer reference the 8-dir parts
(retargeted to elyra_ch1 cycle2); only capture_elyra_hd2d_8dir.gd and
crystal_field_2d.gd (shard png) read them, and atomic rename means a
parallel reader sees old or new file, never a partial one.
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
CH1 = os.path.join(ROOT, "assets/characters/elyra_ch1")
DIR8 = os.path.join(ROOT, "assets/characters/elyra_hd2d_8dir")
OUT = os.path.join(ROOT, "assets/characters/elyra_hd2d_16dir/combat_cycle5")
CELL = (256, 384)
FEET = (128.0, 368.0)
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
# odd sector -> (sector index, source even neighbour)
ODD = [("sse", 1, "s"), ("ese", 3, "se"), ("ene", 5, "e"), ("nne", 7, "ne"),
       ("nnw", 9, "n"), ("wnw", 11, "nw"), ("wsw", 13, "w"), ("ssw", 15, "sw")]
ACTIONS = {"attack_dual": (4, 14.0), "attack_sword": (4, 11.0),
           "attack_scythe": (4, 9.0), "ultimate": (6, 10.0),
           "hurt": (3, 10.0)}
# layer -> (shift_px per facing-delta unit, lean deg per delta-x, x-scale)
PARALLAX = {"body": (26.0, 8.5, 0.990), "shards": (46.0, 13.0, 1.0)}


def facing_dir(sector):
    a = math.radians(sector * 22.5)
    return (math.sin(a), math.cos(a))  # screen x right, y down; 0 = s


def clean(im):
    arr = np.array(im)
    arr[arr[:, :, 3] < 8] = 0
    return Image.fromarray(arr, "RGBA")


def transform(im, shift, rot_deg_cw, x_scale, pivot=FEET):
    """Rotate (clockwise positive, screen coords) + x-scale about pivot,
    then translate. Same affine as build_16dir_cycle4.py."""
    th = math.radians(rot_deg_cw)
    cos_t, sin_t = math.cos(th), math.sin(th)
    a11, a12 = cos_t * x_scale, -sin_t
    a21, a22 = sin_t * x_scale, cos_t
    det = a11 * a22 - a12 * a21
    i11, i12 = a22 / det, -a12 / det
    i21, i22 = -a21 / det, a11 / det
    tx = pivot[0] + shift[0] - (a11 * pivot[0] + a12 * pivot[1])
    ty = pivot[1] + shift[1] - (a21 * pivot[0] + a22 * pivot[1])
    c1 = -(i11 * tx + i12 * ty)
    c2 = -(i21 * tx + i22 * ty)
    return im.transform(im.size, Image.AFFINE, (i11, i12, c1, i21, i22, c2),
                        resample=Image.BICUBIC)


def build_combat():
    os.makedirs(OUT, exist_ok=True)
    manifest = {"cell": list(CELL), "feet_pivot": list(FEET),
                "odd_dirs": [n for n, _, _ in ODD],
                "source": "elyra_ch1 baked atlases, prev even neighbour",
                "actions": {}}
    cells = {}  # (action, odd) -> [composite frames] for preview
    total = 0
    for action, (frames, fps) in ACTIONS.items():
        manifest["actions"][action] = {"frames": frames, "fps": fps,
                                       "loop": False}
        layer_cells = {}
        for layer, sub in (("body", "atlas"), ("shards", "shards")):
            src = Image.open(os.path.join(
                CH1, sub, f"elyra_{action}_{layer}.png")).convert("RGBA")
            assert src.size == (CELL[0] * frames, CELL[1] * 8), (action, src.size)
            atlas = Image.new("RGBA", (CELL[0] * frames, CELL[1] * 8),
                              (0, 0, 0, 0))
            shift_px, lean_deg, xs = PARALLAX[layer]
            for row, (name, sector, src_name) in enumerate(ODD):
                d = tuple(f - s for f, s in zip(facing_dir(sector),
                                                facing_dir(sector - 1)))
                shift = (d[0] * shift_px, d[1] * shift_px * 0.45)
                src_row = DIRS8.index(src_name)
                for fr in range(frames):
                    cell = src.crop((fr * CELL[0], src_row * CELL[1],
                                     (fr + 1) * CELL[0], (src_row + 1) * CELL[1]))
                    out = clean(transform(cell, shift, d[0] * lean_deg, xs))
                    atlas.paste(out, (fr * CELL[0], row * CELL[1]))
                    layer_cells.setdefault((name, fr), {})[layer] = out
            path = os.path.join(OUT, f"elyra_{action}_{layer}_odd.png")
            if layer == "body" and action in ("attack_sword",
                                              "attack_scythe"):
                print(f"{os.path.basename(path)}: alias of dual body "
                      f"(source identical), not saved", flush=True)
                continue
            atlas.save(path, compress_level=6)
            total += os.path.getsize(path)
            print(f"{os.path.basename(path)} {atlas.size} "
                  f"{os.path.getsize(path)} B")
        for (name, fr), layers in layer_cells.items():
            comp = layers["body"].copy()
            comp.alpha_composite(layers["shards"])
            cells.setdefault((action, name), []).append((fr, comp))
    for key in cells:
        cells[key] = [c for _, c in sorted(cells[key])]
    with open(os.path.join(OUT, "manifest_cycle5.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    return cells, total


def build_tres(layer):
    """SpriteFrames with <action>_<odd> anims, mirroring elyra_ch1 tres."""
    ext, subs, anims = [], [], []
    # Source body atlases for the 3 attacks are byte-identical (shard
    # layer differentiates forms); alias them to one file, no dupes.
    def file_for(action):
        if layer == "body" and action in ("attack_sword", "attack_scythe"):
            action = "attack_dual"
        return f"elyra_{action}_{layer}_odd.png"
    files = []
    for action in ACTIONS:
        if file_for(action) not in files:
            files.append(file_for(action))
    for i, fn in enumerate(files, 1):
        ext.append(f'[ext_resource type="Texture2D" '
                   f'path="res://assets/characters/elyra_hd2d_16dir/'
                   f'combat_cycle5/{fn}" id="{i}"]')
    for action, (frames, fps) in ACTIONS.items():
        i = files.index(file_for(action)) + 1
        for row, (name, _, _) in enumerate(ODD):
            frs = []
            for fr in range(frames):
                sid = f"AT_{action}_{name}_{fr}"
                subs.append(f'[sub_resource type="AtlasTexture" id="{sid}"]\n'
                            f'atlas = ExtResource("{i}")\n'
                            f'region = Rect2({fr * CELL[0]}, {row * CELL[1]}, '
                            f'{CELL[0]}, {CELL[1]})')
                frs.append('{"duration": 1.0, "texture": SubResource("%s")}'
                           % sid)
            anims.append('{"frames": [%s], "loop": false, "name": &"%s_%s", '
                         '"speed": %s}' % (", ".join(frs), action, name, fps))
    steps = len(ext) + len(subs) + 1
    text = (f'[gd_resource type="SpriteFrames" load_steps={steps} format=3]\n\n'
            + "\n\n".join(ext) + "\n\n" + "\n\n".join(subs)
            + "\n\n[resource]\nanimations = [" + ", ".join(anims) + "]\n")
    path = os.path.join(OUT, f"elyra_combat_odd_{layer}_spriteframes.tres")
    with open(path, "w") as f:
        f.write(text)
    return path, len(anims)


def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def build_preview(cells):
    # Active-frame contact sheet: rows = actions, cols = odd dirs.
    active = {"attack_dual": 2, "attack_sword": 2, "attack_scythe": 2,
              "ultimate": 3, "hurt": 0}
    tw, th, label_h = 200, 300, 30
    names = [n for n, _, _ in ODD]
    sheet = Image.new("RGBA", (tw * len(names),
                               (th + label_h) * len(ACTIONS) + 44),
                      (38, 40, 52, 255))
    dr = ImageDraw.Draw(sheet)
    dr.text((12, 8), "Elyra combat intermediates (odd sectors) - cycle5 "
            "active frame, body+12-shard layer (candidate, PIL composite, "
            "not engine capture)", fill=(255, 255, 255), font=font(20))
    for ri, action in enumerate(ACTIONS):
        y0 = 44 + ri * (th + label_h)
        for ci, name in enumerate(names):
            img = cells[(action, name)][active[action]].resize(
                (tw, th), Image.LANCZOS)
            x0 = ci * tw
            dr.rectangle([x0, y0 + label_h, x0 + tw, y0 + label_h + th],
                         fill=(52, 56, 72) if (ri + ci) % 2 else (44, 48, 62))
            sheet.alpha_composite(img, (x0, y0 + label_h))
            feet_y = y0 + label_h + int(th * FEET[1] / CELL[1])
            dr.line([x0 + 8, feet_y, x0 + tw - 8, feet_y],
                    fill=(150, 160, 190), width=2)
            dr.text((x0 + 8, y0 + 5),
                    f"{name} {action}"[:24] if ci == 0 else name,
                    fill=(255, 230, 170), font=font(18))
    pp = os.path.join(OUT, "preview_cycle5_combat.png")
    sheet.convert("RGB").save(pp, optimize=True)
    jp = os.path.join(OUT, "preview_cycle5_combat.jpg")
    sheet.convert("RGB").save(jp, quality=88)
    # GIF: sse dual -> sword -> scythe -> ultimate sequence.
    frames = []
    for action in ("attack_dual", "attack_sword", "attack_scythe",
                   "ultimate"):
        for comp in cells[(action, "sse")]:
            bg = Image.new("RGBA", CELL, (38, 40, 52, 255))
            bg.alpha_composite(comp)
            frames.append(bg.convert("RGB").resize((192, 288), Image.LANCZOS))
    gp = os.path.join(OUT, "preview_cycle5_sse_combat.gif")
    frames[0].save(gp, save_all=True, append_images=frames[1:],
                   duration=110, loop=0, optimize=True)
    return pp, jp, gp


def compress_8dir():
    """Zero transparent RGB in place (atomic), verify visible identity."""
    before = after = changed = 0
    for name in sorted(os.listdir(DIR8)):
        if not name.endswith(".png"):
            continue
        path = os.path.join(DIR8, name)
        orig = np.array(Image.open(path).convert("RGBA"))
        cleaned = orig.copy()
        cleaned[cleaned[:, :, 3] < 8] = 0
        before += os.path.getsize(path)
        if np.array_equal(orig, cleaned):
            after += os.path.getsize(path)
            continue
        tmp = path + ".cycle5.tmp.png"
        Image.fromarray(cleaned, "RGBA").save(tmp, compress_level=6)
        back = np.array(Image.open(tmp).convert("RGBA"))
        vis = orig[:, :, 3] >= 8
        assert back.shape == orig.shape
        assert np.array_equal(orig[vis], back[vis]), name  # visible exact
        assert np.all(back[back[:, :, 3] < 8] == 0), name
        os.replace(tmp, path)  # atomic: parallel readers see old or new
        after += os.path.getsize(path)
        changed += 1
    return before, after, changed


def finish_from_atlases():
    """Regenerate tres + preview from atlases already on disk."""
    cells = {}
    for action, (frames, fps) in ACTIONS.items():
        body = Image.open(os.path.join(
            OUT, f"elyra_{action}_body_odd.png")).convert("RGBA") \
            if os.path.exists(os.path.join(OUT, f"elyra_{action}_body_odd.png")) \
            else Image.open(os.path.join(
                OUT, "elyra_attack_dual_body_odd.png")).convert("RGBA")
        shards = Image.open(os.path.join(
            OUT, f"elyra_{action}_shards_odd.png")).convert("RGBA")
        for row, (name, _, _) in enumerate(ODD):
            comps = []
            for fr in range(frames):
                box = (fr * CELL[0], row * CELL[1],
                       (fr + 1) * CELL[0], (row + 1) * CELL[1])
                comp = body.crop(box)
                comp.alpha_composite(shards.crop(box))
                comps.append(comp)
            cells[(action, name)] = comps
    for layer in ("body", "shards"):
        path, n = build_tres(layer)
        print(f"{os.path.basename(path)}: {n} anims", flush=True)
    pp, jp, gp = build_preview(cells)
    print(f"preview {pp} {os.path.getsize(pp)} B; jpg {os.path.getsize(jp)} B; "
          f"gif {gp} {os.path.getsize(gp)} B", flush=True)


if __name__ == "__main__":
    if "--finish" in sys.argv:
        finish_from_atlases()
        raise SystemExit
    if "--compress-only" in sys.argv:
        b, a, n = compress_8dir()
        print(f"8dir compress: {n} files, {b} -> {a} B "
              f"({100 * (1 - a / b):.1f}% smaller)")
        raise SystemExit
    cells, atlas_b = build_combat()
    for layer in ("body", "shards"):
        path, n = build_tres(layer)
        print(f"{os.path.basename(path)}: {n} anims")
    pp, jp, gp = build_preview(cells)
    print(f"combat atlases total {atlas_b} B")
    print(f"preview {pp} {os.path.getsize(pp)} B; jpg {os.path.getsize(jp)} B; "
          f"gif {gp} {os.path.getsize(gp)} B")
    if "--no-compress" not in sys.argv:
        b, a, n = compress_8dir()
        print(f"8dir compress: {n} files changed, {b} -> {a} B "
              f"({100 * (1 - a / b):.1f}% smaller)")
