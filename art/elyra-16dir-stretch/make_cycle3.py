#!/usr/bin/env python3
"""Elyra 16-dir stretch cycle 3: procedural walk bob/lean (candidate only).

Disjoint scope: writes ONLY in this folder. Core-8 sprites/shard layers in
../elyra-8dir are read-only inputs, transformed with the same recipe so the
16-dir walk can be judged for continuity; nothing core is overwritten.

Method (honest scope): each idle direction gets an 8-frame, feet-anchored
warp -- two-step vertical bob (stretch from the feet baseline, feet never
sink/float), constant lean into the facing vector's x component, alternating
weight-shift sway, a small cloak-hem swing, and the separate shard layer
composited back with phase-lagged bob/sway (shards trail the body). Shard
pixels are cleared from the body first; on-body shard holes are filled from
the nearest non-shard pixel so no transparent holes show.

This is NOT an authored leg/arm walk cycle: limbs do not step. It is a
bob/lean locomotion candidate to test whether 16-dir movement reads at
phone size before paying for authored intermediate walk sets.

Outputs:
  elyra_walk16_atlas_256x384.png   8 cols (frames) x 16 rows (facing order)
  elyra_walk16_spriteframes.tres   walk_<dir>, 8 frames, 10 fps, loop
  elyra_walk16_preview.gif         S/ESE/E/NNE 2x2 loop on dark bg
  elyra_walk16_strip.png           ESE + S frame strips, dark/light rows
  elyra_walk16_report.json         per-frame params + validation metrics
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

OUT = os.path.dirname(os.path.abspath(__file__))
CORE = os.path.join(os.path.dirname(OUT), "elyra-8dir")
CW, CH, BASE = 256, 384, 368
FRAMES, FPS = 8, 10
FACING_ORDER = ["e", "ese", "se", "sse", "s", "ssw", "sw", "wsw",
                "w", "wnw", "nw", "nnw", "n", "nne", "ne", "ene"]
INTERMEDIATE = {"sse", "ese", "ene", "nne", "nnw", "wnw", "wsw", "ssw"}

# Recipe amplitudes (px at the top of the sprite unless noted).
BOB_PX = 6.0        # upward stretch at passing poses (frames 2 and 6)
LEAN_PX = 8.0       # constant lean into facing x (full at E/W, 0 at N/S)
SWAY_PX = 3.5       # alternating weight shift, one cycle per 8 frames
HEM_PX = 4.0        # cloak-hem swing around y=300, opposite sway phase
SHARD_BOB_PX = 9.0  # shards bob further, phase-lagged
SHARD_LAG_RAD = 0.7
SHARD_SWAY_PX = 5.0


def sprite_path(d):
    if d in INTERMEDIATE:
        return os.path.join(OUT, "directions", f"elyra_{d}.png")
    return os.path.join(CORE, "directions", f"elyra_{d}.png")


def shard_path(d):
    if d in INTERMEDIATE:
        return os.path.join(OUT, "shards", f"elyra_{d}_shards.png")
    return os.path.join(CORE, "rig_layers", f"elyra_{d}_shards.png")


def body_without_shards(sprite, shards):
    """Clear shard pixels; fill on-body holes from nearest body pixel."""
    a = np.asarray(sprite).astype(np.float32)
    smask = np.asarray(shards)[..., 3] > 10
    alpha = a[..., 3] > 10
    # Detached shard islands: just clear. On-body holes: inpaint by nearest.
    lab, n = ndimage.label(alpha)
    sizes = ndimage.sum(alpha, lab, range(1, n + 1))
    main = 1 + int(np.argmax(sizes))
    holes = smask & (lab == main)
    body = a.copy()
    body[smask] = 0
    if holes.any():
        _, idx = ndimage.distance_transform_edt(
            smask | ~alpha, return_indices=True)
        filled = a[tuple(idx)]
        body[holes] = filled[holes]
        body[holes, 3] = 255
    return body, int(holes.sum())


def warp(rgba, dx_of_y, dy_top):
    """Feet-anchored warp. dx_of_y: per-row x offset; dy_top: y offset at
    sprite top, tapering to 0 at the feet baseline. Premultiplied bilinear
    resample so transparent pixels do not bleed dark fringes."""
    h, w = rgba.shape[:2]
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.clip((BASE - ys) / 350.0, 0.0, 1.0)  # 1 at top, 0 at feet
    src_x = xs - dx_of_y[:, None]
    src_y = ys - dy_top * t
    premul = rgba.copy()
    premul[..., :3] *= (rgba[..., 3:4] / 255.0)
    out = np.zeros_like(premul)
    for c in range(4):
        out[..., c] = ndimage.map_coordinates(
            premul[..., c], [src_y, src_x], order=1, mode="constant")
    alpha = np.clip(out[..., 3], 0, 255)
    rgb = np.zeros_like(out[..., :3])
    nz = alpha > 1
    rgb[nz] = np.clip(out[..., :3][nz] / (alpha[nz, None] / 255.0), 0, 255)
    return np.dstack([rgb, alpha]).astype(np.uint8)


def frame_params(idx, frame):
    """Return (body_dx_rows, body_dy_top, shard_dx_rows, shard_dy_top)."""
    ang = idx * math.tau / 16.0
    vx = math.cos(ang)
    p = frame * math.tau / FRAMES
    rows = np.arange(CH, dtype=np.float32)
    t = np.clip((BASE - rows) / 350.0, 0.0, 1.0)
    hem = np.exp(-((rows - 300.0) / 45.0) ** 2)
    bob = -BOB_PX * (0.5 - 0.5 * math.cos(2 * p))     # 0 contact, -6 passing
    sway = SWAY_PX * math.cos(p)
    body_dx = (LEAN_PX * vx * t ** 1.5 + sway * t
               - HEM_PX * math.cos(p) * hem)
    shard_bob = -SHARD_BOB_PX * (0.5 - 0.5 * math.cos(2 * (p - SHARD_LAG_RAD)))
    shard_dx = ((LEAN_PX * vx - 3.0 * vx) * t ** 1.5
                + SHARD_SWAY_PX * math.cos(p - SHARD_LAG_RAD) * t)
    return body_dx, bob, shard_dx, shard_bob


def build():
    atlas = Image.new("RGBA", (CW * FRAMES, CH * 16), (0, 0, 0, 0))
    report = {"candidate_only": True, "qc_gated": True, "integrated": False,
              "method": "feet-anchored procedural bob/lean warp of idle "
                        "sprites; shards phase-lagged; NOT an authored "
                        "leg/arm cycle (limbs do not step)",
              "frames": FRAMES, "fps": FPS, "cell_px": [CW, CH],
              "feet_baseline_y_px": BASE,
              "atlas": {"file": "elyra_walk16_atlas_256x384.png",
                        "size_px": [CW * FRAMES, CH * 16],
                        "cols_frames": FRAMES, "rows_facing_order":
                        FACING_ORDER,
                        "proposed_import_path":
                        "res://assets/characters/elyra/"
                        "elyra_walk16_atlas_256x384.png"},
              "recipe_px": {"bob": BOB_PX, "lean_into_facing_x": LEAN_PX,
                            "sway": SWAY_PX, "hem_swing": HEM_PX,
                            "shard_bob": SHARD_BOB_PX,
                            "shard_lag_rad": SHARD_LAG_RAD,
                            "shard_sway": SHARD_SWAY_PX},
              "directions": {}}
    frames_by_dir = {}
    for idx, d in enumerate(FACING_ORDER):
        sprite = Image.open(sprite_path(d)).convert("RGBA")
        shards = Image.open(shard_path(d)).convert("RGBA")
        body, holes = body_without_shards(sprite, shards)
        shard_rgba = np.asarray(shards).astype(np.float32)
        cells, stats = [], []
        for f in range(FRAMES):
            bdx, bdy, sdx, sdy = frame_params(idx, f)
            cell = Image.fromarray(warp(body, bdx, bdy))
            cell.alpha_composite(Image.fromarray(warp(shard_rgba, sdx, sdy)))
            atlas.paste(cell, (f * CW, idx * CH))
            cells.append(cell)
            a = np.asarray(cell)[..., 3] > 10
            ys, _ = np.where(a)
            stats.append({"frame": f, "bob_dy_top": round(bdy, 2),
                          "alpha_px": int(a.sum()),
                          "bbox_top_y": int(ys.min()),
                          "feet_max_y": int(ys.max())})
        frames_by_dir[d] = cells
        report["directions"][d] = {
            "source": ("intermediate8 (this folder)" if d in INTERMEDIATE
                       else "core8 (../elyra-8dir, read-only)"),
            "animation": f"walk_{d}", "atlas_row": idx,
            "on_body_shard_holes_filled_px": holes, "frames": stats}
        print(d, "holes", holes, "feet", [s["feet_max_y"] for s in stats],
              "top", [s["bbox_top_y"] for s in stats])
    atlas.save(os.path.join(OUT, "elyra_walk16_atlas_256x384.png"))
    with open(os.path.join(OUT, "elyra_walk16_report.json"), "w") as fh:
        json.dump(report, fh, indent=1)
    return frames_by_dir


def write_spriteframes():
    lines = ['[gd_resource type="SpriteFrames" load_steps=129 format=3]', "",
             '[ext_resource type="Texture2D" '
             'path="res://assets/characters/elyra/'
             'elyra_walk16_atlas_256x384.png" id="1"]', ""]
    for idx, d in enumerate(FACING_ORDER):
        for f in range(FRAMES):
            lines += [f'[sub_resource type="AtlasTexture" '
                      f'id="AtlasTexture_{d}_{f}"]',
                      'atlas = ExtResource("1")',
                      f"region = Rect2({f * CW}, {idx * CH}, {CW}, {CH})",
                      ""]
    anims = []
    for d in FACING_ORDER:
        fr = ", ".join('{"duration": 1.0, "texture": SubResource('
                       f'"AtlasTexture_{d}_{f}")' + '}'
                       for f in range(FRAMES))
        anims.append('{"frames": [' + fr + '], "loop": true, '
                     f'"name": &"walk_{d}", "speed": {float(FPS)}' + '}')
    lines += ["[resource]", "animations = [" + ", ".join(anims) + "]", ""]
    with open(os.path.join(OUT, "elyra_walk16_spriteframes.tres"), "w") as fh:
        fh.write("\n".join(lines))


def preview(frames_by_dir):
    # GIF: S / ESE / E / NNE 2x2 on dark, half scale, 10 fps loop.
    dirs = ["s", "ese", "e", "nne"]
    sw, sh = CW // 2, CH // 2
    gif = []
    for f in range(FRAMES):
        img = Image.new("RGB", (sw * 2, sh * 2 + 18), (24, 22, 34))
        dr = ImageDraw.Draw(img)
        for i, d in enumerate(dirs):
            cell = frames_by_dir[d][f].resize((sw, sh), Image.LANCZOS)
            x, y = (i % 2) * sw, (i // 2) * sh
            img.paste(cell, (x, y), cell)
            dr.text((x + 6, y + 6), d.upper() + ("*" if d in INTERMEDIATE
                                                 else ""),
                    fill=(255, 220, 120))
        dr.text((6, sh * 2 + 4),
                "walk bob/lean candidate 10fps  * = intermediate",
                fill=(200, 195, 215))
        gif.append(img)
    gif[0].save(os.path.join(OUT, "elyra_walk16_preview.gif"),
                save_all=True, append_images=gif[1:],
                duration=int(1000 / FPS), loop=0)
    # Strip: ESE and S, 8 frames each, dark row + light row, half scale.
    scale = 0.5
    sw, sh = int(CW * scale), int(CH * scale)
    label_h, title_h = 20, 40
    W = (sw + 8) * FRAMES
    H = title_h + (sh + label_h) * 4
    strip = Image.new("RGB", (W, H), (24, 22, 34))
    dr = ImageDraw.Draw(strip)
    dr.text((10, 8), "Elyra walk bob/lean candidate - 8 frames @10fps, "
                     "feet anchored y=368, shards phase-lagged. "
                     "Procedural warp of idle: limbs do NOT step.",
            fill=(255, 220, 120))
    dr.text((10, 24), "Rows: ESE* dark / ESE* light / S dark / S light. "
                      "Contact f0,f4 (bob 0) - passing f2,f6 (bob -6px). "
                      "Candidate, QC-gated, not integrated.",
            fill=(200, 195, 215))
    row = 0
    for d in ("ese", "s"):
        for light in (False, True):
            y0 = title_h + row * (sh + label_h)
            if light:
                dr.rectangle([0, y0, W, y0 + sh + label_h],
                             fill=(232, 230, 238))
            for f in range(FRAMES):
                x = f * (sw + 8) + 4
                cell = frames_by_dir[d][f].resize((sw, sh), Image.LANCZOS)
                strip.paste(cell, (x, y0), cell)
                fg = (60, 40, 90) if light else (255, 220, 120)
                dr.text((x + 4, y0 + sh + 4),
                        f"{d.upper()} f{f}", fill=fg)
            row += 1
    strip.save(os.path.join(OUT, "elyra_walk16_strip.png"))
    print("gif frames", len(gif), "strip", strip.size)


if __name__ == "__main__":
    frames = build()
    write_spriteframes()
    preview(frames)
    print("done")
