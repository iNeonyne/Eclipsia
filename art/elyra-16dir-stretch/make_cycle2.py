#!/usr/bin/env python3
"""Elyra 16-dir stretch cycle 2 (candidate only, QC-gated, NOT integrated).

Disjoint scope: this folder only. Core 8 sprites in ../elyra-8dir are read
only. Produces:
  - shards/elyra_<intermediate>_shards.png  (FIXED, overwritten in place)
  - elyra_shards_fix_preview.png            (before/after magenta proof)
  - elyra_shards_fix_report.json            (legacy vs fixed metrics)
  - elyra_idle16_spriteframes.tres          (16 idle_<dir> animations)
  - elyra_facing16.json                     (facing sector map)
  - elyra_16dir_rotation_strip.png          (rotation-order preview strip)
The companion elyra_facing16.gd snippet is hand-written alongside.

Shard-leak fix
--------------
Legacy extraction (make_assets.py) = near-white colour mask minus a fixed
hair box. It leaked white hair (ESE/ENE/WNW/WSW profiles), the white dress
panel (SSE/SSW/WSW) and chest highlights into the shard layer, and missed
grey/pale shard facets (incl. the big shard behind the head in ESE/ENE,
which the hair box cut out).

Fixed extraction, recomputed from directions/ sprites (idempotent):
  1. Detached alpha islands (floating shards are separate alpha components
     from the body): keep the WHOLE island when it is pale/low-saturation
     (mean min-channel >= 150, mean channel spread <= 45, area >= 12).
     This recovers full shard silhouettes incl. grey facets, and rejects
     the gold halo and purple cloak-tail tips by colour.
  2. White components overlapping the body silhouette (shards in front of
     the cloak) are kept only when diamond-like and peripheral:
     area 25..160, centroid y >= 130 (below hair/chest), bbox fill >= 0.38
     (rejects panel strips), and outside the central torso box
     (115 <= cx <= 165 and cy <= 235: dress panel / chest highlights).
Hair/panel/chest are part of the main alpha component and fail rule 2;
floating shards pass rule 1 regardless of position.
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

OUT = os.path.dirname(os.path.abspath(__file__))
CORE = os.path.join(os.path.dirname(OUT), "elyra-8dir", "directions")
CW, CH, BASE = 256, 384, 368

# Atlas layout (existing elyra_16dir_atlas_256x384.png, 4x4, row-major).
ATLAS_ORDER = ["s", "sse", "se", "ese", "e", "ene", "ne", "nne",
               "n", "nnw", "nw", "wnw", "w", "wsw", "sw", "ssw"]
# Facing order: screen space, clockwise from east (y down), matching
# Vector2.angle() and the DIR_NAMES convention already used in elyra.gd.
FACING_ORDER = ["e", "ese", "se", "sse", "s", "ssw", "sw", "wsw",
                "w", "wnw", "nw", "nnw", "n", "nne", "ne", "ene"]
INTERMEDIATE = ["sse", "ese", "ene", "nne", "nnw", "wnw", "wsw", "ssw"]
STEP = 360.0 / 16.0  # 22.5 degrees per sector


def sprite_path(d):
    if d in INTERMEDIATE:
        return os.path.join(OUT, "directions", f"elyra_{d}.png")
    return os.path.join(CORE, f"elyra_{d}.png")


def legacy_shard_mask(a):
    """Exact legacy extraction from make_assets.py (for before metrics)."""
    rgb = a[..., :3].astype(np.int16)
    mx, mn = rgb.max(2), rgb.min(2)
    mask = (a[..., 3] > 10) & (mn > 185) & ((mx - mn) < 45)
    ys, _ = np.where(a[..., 3] > 10)
    top, fh = ys.min(), ys.max() - ys.min()
    mask[:top + int(fh * 0.16), 90:166] = False
    return mask


def fixed_shard_mask(a):
    """Return (mask, stats) with hair/panel/chest leak removed."""
    alpha = a[..., 3] > 10
    alab, an = ndimage.label(alpha)
    sizes = [(alab == i).sum() for i in range(1, an + 1)]
    main = 1 + int(np.argmax(sizes))

    keep = np.zeros(alpha.shape, bool)
    islands_kept = islands_rejected = 0
    for i in range(1, an + 1):
        if i == main:
            continue
        m = alab == i
        if m.sum() < 12:
            islands_rejected += 1
            continue
        mean_rgb = a[..., :3][m].astype(float).mean(0)
        if mean_rgb.min() >= 150 and (mean_rgb.max() - mean_rgb.min()) <= 45:
            keep |= m
            islands_kept += 1
        else:
            islands_rejected += 1

    # White components overlapping the body (shards in front of cloak).
    rgb = a[..., :3].astype(np.int16)
    mx, mn = rgb.max(2), rgb.min(2)
    white = alpha & (mn > 185) & ((mx - mn) < 45)
    lab, n = ndimage.label(white)
    body_kept = body_rejected = 0
    for i in range(1, n + 1):
        m = lab == i
        area = int(m.sum())
        ys, xs = np.where(m)
        cx, cy = float(xs.mean()), float(ys.mean())
        w = xs.max() - xs.min() + 1
        h = ys.max() - ys.min() + 1
        fill = area / (w * h)
        detached_frac = float(keep[m].mean()) if area else 0.0
        if detached_frac > 0.5:
            continue  # already kept whole via rule 1
        if (25 <= area <= 160 and cy >= 130 and fill >= 0.38
                and not (115 <= cx <= 165 and cy <= 235)):
            keep |= m
            body_kept += 1
        else:
            body_rejected += 1
    stats = {"detached_islands_kept": islands_kept,
             "detached_islands_rejected": islands_rejected,
             "on_body_components_kept": body_kept,
             "on_body_components_rejected": body_rejected}
    return keep, stats


def overlay(body_img, mask, tint=(255, 0, 180)):
    dim = body_img.copy()
    dim.putalpha(dim.getchannel("A").point(lambda v: v // 4))
    a = np.zeros((CH, CW, 4), np.uint8)
    a[mask] = (*tint, 255)
    layer = Image.fromarray(a)
    out = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    out.alpha_composite(dim)
    out.alpha_composite(layer)
    return out


def fix_shards():
    report = {"method": "detached-island + diamond/peripheral on-body rules; "
                        "see make_cycle2.py docstring",
              "scope": "8 intermediate directions only; core-8 rig_layers "
                       "shards in ../elyra-8dir untouched (may share leak)",
              "directions": {}}
    before, after = {}, {}
    fixed_masks = {}
    for d in INTERMEDIATE:
        img = Image.open(sprite_path(d)).convert("RGBA")
        a = np.asarray(img)
        legacy = legacy_shard_mask(a)
        fixed, stats = fixed_shard_mask(a)
        if d == "wnw":
            # WNW sprite is an exact mirror of ENE, so its shard layer
            # must be too (the central-torso rule is not mirror-symmetric
            # and would drop one on-cloak shard on the WNW side only).
            fixed = np.fliplr(fixed_masks["ene"])
            stats = {**stats, "mirror_of": "ene"}
        fixed_masks[d] = fixed
        shards = np.zeros_like(a)
        shards[fixed] = a[fixed]
        Image.fromarray(shards).save(
            os.path.join(OUT, "shards", f"elyra_{d}_shards.png"))
        before[d] = overlay(img, legacy)
        after[d] = overlay(img, fixed)
        report["directions"][d] = {
            "legacy_px": int(legacy.sum()),
            "fixed_px": int(fixed.sum()),
            "removed_px": int((legacy & ~fixed).sum()),
            "recovered_px": int((fixed & ~legacy).sum()),
            **stats,
        }
        print(d, report["directions"][d])
    with open(os.path.join(OUT, "elyra_shards_fix_report.json"), "w") as f:
        json.dump(report, f, indent=1)

    # Before/after proof: rows 1-2 legacy, rows 3-4 fixed, magenta = layer.
    sheet = Image.new("RGB", (CW * 4, CH * 4 + 64), (20, 18, 30))
    dr = ImageDraw.Draw(sheet)
    dr.text((10, 8), "SHARD LAYER = MAGENTA over dimmed body   "
                     "TOP: legacy (hair/panel leak)   BOTTOM: fixed",
            fill=(255, 220, 120))
    for r, group in enumerate((before, after)):
        for i, d in enumerate(INTERMEDIATE):
            x = (i % 4) * CW
            y = 32 + (r * 2 + i // 4) * CH
            sheet.paste(group[d], (x, y), group[d])
            tag = d.upper() + (" legacy" if r == 0 else " FIXED")
            dr.text((x + 8, y + 8), tag, fill=(255, 220, 120))
    sheet.save(os.path.join(OUT, "elyra_shards_fix_preview.png"))


def atlas_cell(d):
    i = ATLAS_ORDER.index(d)
    return i % 4, i // 4


def write_spriteframes():
    lines = ['[gd_resource type="SpriteFrames" load_steps=17 format=3]', "",
             '[ext_resource type="Texture2D" '
             'path="res://assets/characters/elyra/'
             'elyra_16dir_atlas_256x384.png" id="1"]', ""]
    for d in FACING_ORDER:
        col, row = atlas_cell(d)
        lines += [f'[sub_resource type="AtlasTexture" id="AtlasTexture_{d}"]',
                  'atlas = ExtResource("1")',
                  f"region = Rect2({col * CW}, {row * CH}, {CW}, {CH})", ""]
    anims = []
    for d in FACING_ORDER:
        anims.append('{"frames": [{"duration": 1.0, "texture": '
                     f'SubResource("AtlasTexture_{d}")' + '}], "loop": true, '
                     f'"name": &"idle_{d}", "speed": 5.0' + '}')
    lines += ["[resource]", "animations = [" + ", ".join(anims) + "]", ""]
    with open(os.path.join(OUT, "elyra_idle16_spriteframes.tres"), "w") as f:
        f.write("\n".join(lines))


def write_facing_json():
    dirs = []
    for idx, d in enumerate(FACING_ORDER):
        center = idx * STEP  # degrees, clockwise from east, y down
        col, row = atlas_cell(d)
        dirs.append({
            "facing_index": idx,
            "name": d,
            "animation": f"idle_{d}",
            "center_deg_cw_from_east": center,
            "sector_deg_cw_from_east": [center - STEP / 2, center + STEP / 2],
            "godot_angle_rad": round(math.radians(
                center if center <= 180 else center - 360), 6),
            "vector": [round(math.cos(math.radians(center)), 4),
                       round(math.sin(math.radians(center)), 4)],
            "atlas_cell": {"col": col, "row": row,
                           "region_px": [col * CW, row * CH, CW, CH]},
            "source": ("intermediate8 (this folder)" if d in INTERMEDIATE
                       else "core8 (../elyra-8dir, read-only)"),
            "sprite": (f"directions/elyra_{d}.png" if d in INTERMEDIATE
                       else f"../elyra-8dir/directions/elyra_{d}.png"),
            "shard_layer": (f"shards/elyra_{d}_shards.png"
                            if d in INTERMEDIATE else
                            f"../elyra-8dir/rig_layers/elyra_{d}_shards.png"),
            "notes": ("WNW = horizontal mirror of ENE" if d == "wnw" else ""),
        })
    data = {
        "candidate_only": True,
        "qc_gated": True,
        "integrated": False,
        "convention": "Screen space, y down. facing_index 0 = east, "
                      "increasing clockwise in 22.5-degree sectors; matches "
                      "Vector2.angle() and DIR_NAMES in scripts/elyra.gd. "
                      "Sector = [center-11.25, center+11.25) degrees; "
                      "nearest-center rounding, ties round up in index.",
        "cell_px": [CW, CH],
        "feet_baseline_y_px": BASE,
        "atlas": {"file": "elyra_16dir_atlas_256x384.png",
                  "size_px": [1024, 1536], "cols": 4, "rows": 4,
                  "order_row_major": ATLAS_ORDER,
                  "proposed_import_path":
                      "res://assets/characters/elyra/"
                      "elyra_16dir_atlas_256x384.png"},
        "spriteframes": "elyra_idle16_spriteframes.tres "
                        "(idle_<name>, 1 frame each, facing order)",
        "gd_snippet": "elyra_facing16.gd (not integrated)",
        "directions": dirs,
    }
    with open(os.path.join(OUT, "elyra_facing16.json"), "w") as f:
        json.dump(data, f, indent=1)


def rotation_strip():
    scale = 0.5
    sw, sh = int(CW * scale), int(CH * scale)
    cell_w, label_h, title_h = sw + 12, 34, 44
    W = cell_w * 16
    H = title_h + (sh + label_h) * 2
    strip = Image.new("RGB", (W, H), (24, 22, 34))
    dr = ImageDraw.Draw(strip)
    dr.text((10, 8), "Elyra idle 16-dir rotation strip - facing_index order, "
                     "clockwise from east (screen, y down), 22.5 deg/step, "
                     "ENE wraps back to E.  * = intermediate (new), "
                     "WNW = ENE mirror. Candidate, QC-gated.",
            fill=(255, 220, 120))
    dr.text((10, 26), "Top row dark bg / bottom row light bg. "
                      "Purple cloak tails stronger than lining-only; "
                      "idle only (no walk/dash/combat intermediates).",
            fill=(200, 195, 215))
    for r in range(2):
        y0 = title_h + r * (sh + label_h)
        if r == 1:
            dr.rectangle([0, y0, W, y0 + sh + label_h], fill=(232, 230, 238))
        for idx, d in enumerate(FACING_ORDER):
            x = idx * cell_w + 6
            img = Image.open(sprite_path(d)).convert("RGBA")
            img = img.resize((sw, sh), Image.LANCZOS)
            strip.paste(img, (x, y0), img)
            tag = f"{idx} {d.upper()}" + ("*" if d in INTERMEDIATE else "")
            deg = f"{idx * STEP:.1f}".rstrip("0").rstrip(".") + "deg"
            fg = (255, 220, 120) if r == 0 else (60, 40, 90)
            dr.text((x + 4, y0 + sh + 4), tag, fill=fg)
            dr.text((x + 4, y0 + sh + 18), deg, fill=fg)
    strip.save(os.path.join(OUT, "elyra_16dir_rotation_strip.png"))
    print("strip", strip.size)


if __name__ == "__main__":
    fix_shards()
    write_spriteframes()
    write_facing_json()
    rotation_strip()
    print("done")
