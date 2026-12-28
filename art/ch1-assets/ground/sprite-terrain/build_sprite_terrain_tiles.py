#!/usr/bin/env python3
"""SpriteTerrain auto-seamless extension for remaining WestLayout ground mats.

SpriteTerrain v0.4.0 CLI (packages/cli/bin/spriteterrain.mjs) has no
input-texture auto-seamless command (generate/template-guide/from-template
only) and packages/core has no seamless code; README documents the studio
algorithm as "half-shift cosine diamond feathering". This implements that
documented core algorithm separably, X-axis only: sources are 512x256
already Y-wrap-seamless (full height kept in the 256x256 centre crop, same
crop the existing seamless_grass/plaza/road_worn trio used), so feathering Y
would only add ghosting. Band-limited cosine (32px) instead of full-width
to limit double-image ghosting. Original colours kept, no palette lock.
"""
import hashlib, json, os
import numpy as np
from PIL import Image, ImageDraw

SRC = os.path.expanduser("~/workspace/your_files/ch1-assets/ground")
OUT = os.path.join(SRC, "sprite-terrain")
BAND = 32
# WestLayout.Mat -> source material (dirt A/B/C by palette lightness order:
# A mid, B darkest, C lightest; CRACKED -> cracked_marble G2)
MATS = [
    ("WARM_CRACKED", "warm_cracked"), ("CRACKED", "cracked_marble"),
    ("DIRT_A", "dirt_mid"), ("DIRT_B", "dirt_dark"), ("DIRT_C", "dirt_light"),
    ("SANCTUARY", "sanctuary"), ("BOSS_FLOOR", "boss_floor"),
    ("CORRUPTION", "corruption"), ("CLIFF", "cliff"),
    ("CORRUPTION_DEEP", "corruption_deep"), ("ASH", "ash"),
]

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def metrics(a):
    a = a.astype(float)
    wx = float(np.abs(a[:, -1] - a[:, 0]).mean())
    wy = float(np.abs(a[-1, :] - a[0, :]).mean())
    dx = np.abs(np.diff(a, axis=1)).mean(axis=(0, 2))
    dy = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    # 2x2 pixel clusters: half the adjacent diffs are ~0, so the honest
    # baseline is the mean non-trivial boundary step, not the raw mean.
    sx = float(dx[dx > 0.5].mean()); sy = float(dy[dy > 0.5].mean())
    return dict(wrap_x=round(wx, 2), wrap_y=round(wy, 2),
                interior_x=round(float(dx.mean()), 2), interior_y=round(float(dy.mean()), 2),
                step_x=round(sx, 2), step_y=round(sy, 2),
                ratio_step_x=round(wx / sx, 2), ratio_step_y=round(wy / sy, 2),
                pass_both_axes=bool(wx / sx <= 1.5 and wy / sy <= 1.5))

def feather_x(a, band=BAND):
    n = a.shape[1]
    b = np.roll(a, n // 2, axis=1)  # half-shift: wrap edge becomes interior
    x = np.arange(n)
    d = np.minimum(x, n - 1 - x)
    t = np.clip(d / band, 0, 1)
    w = (0.5 - 0.5 * np.cos(np.pi * t)).reshape(1, n, 1)  # cosine feather
    return a * w + b * (1 - w)

def main():
    os.makedirs(OUT, exist_ok=True)
    entries, tiles = [], []
    for mat, name in MATS:
        src_name = f"west_ground_{name}_full.png"
        src_path = os.path.join(SRC, src_name)
        full = Image.open(src_path).convert("RGB")
        # Uniform rule: crop offset (step 32) minimising post-feather
        # wrap/step ratio; centre (128, trio precedent) wins ties.
        best = None
        for off in range(0, 257, 32):
            c = np.asarray(full.crop((off, 0, off + 256, 256))).astype(float)
            o = np.clip(np.round(feather_x(c)), 0, 255).astype(np.uint8)
            r = metrics(o)["ratio_step_x"] + (0.0 if off == 128 else 0.02)
            if best is None or r < best[0]:
                best = (r, off, c, o)
        _, off, a, out = best
        out_name = f"seamless_{name}.png"
        out_path = os.path.join(OUT, out_name)
        Image.fromarray(out).save(out_path)
        tiles.append((mat, name, Image.fromarray(out)))
        entries.append(dict(
            west_layout_mat=mat, material=name, file=out_name,
            source=src_name, source_sha256=sha(src_path),
            sha256=sha(out_path), size=[256, 256], source_size=list(full.size),
            crop=f"256x256 of 512x256 at x offset {off} (uniform offset search step 32 minimising post-feather wrap/step, centre wins ties), full height kept", crop_offset_x=off,
            method=f"SpriteTerrain documented half-shift cosine feather, X-axis only, band {BAND}px (CLI has no auto-seamless input mode)",
            seam_source_full=metrics(np.asarray(full)),
            seam_before_crop=metrics(a), seam_after=metrics(out),
            mean_rgb_before=[round(float(v), 1) for v in a.mean(axis=(0, 1))],
            mean_rgb_after=[round(float(v), 1) for v in out.mean(axis=(0, 1))],
            mad_vs_crop=round(float(np.abs(out.astype(float) - a).mean()), 2),
            status="usable_candidate_maker_checked_no_art_qc"))
        print(mat, name, entries[-1]["seam_before_crop"]["wrap_x"], "->",
              entries[-1]["seam_after"]["wrap_x"],
              "ratio", entries[-1]["seam_after"]["ratio_step_x"],
              entries[-1]["seam_after"]["ratio_step_y"])
    # 3x3 tiled proof contact sheet: each cell = material tiled 3x3
    cell, label = 384, 28
    cols, rows = 3, (len(tiles) + 2) // 3
    sheet = Image.new("RGB", (cols * cell, rows * (cell + label)), (24, 24, 24))
    dr = ImageDraw.Draw(sheet)
    for i, (mat, name, tile) in enumerate(tiles):
        cx, cy = (i % cols) * cell, (i // cols) * (cell + label)
        small = tile.resize((cell // 3, cell // 3), Image.NEAREST)
        for ty in range(3):
            for tx in range(3):
                sheet.paste(small, (cx + tx * cell // 3, cy + label + ty * cell // 3))
        dr.text((cx + 8, cy + 7), f"{mat}  seamless_{name}.png  (3x3 tiled)",
                fill=(255, 255, 255))
    sheet_path = os.path.join(OUT, "tiled_proof_3x3_contact_sheet.png")
    sheet.save(sheet_path)
    manifest = dict(
        set="Eclipsia Ch1 WestLayout remaining ground materials, SpriteTerrain seamless extension",
        tool="SpriteTerrain v0.4.0 (MIT) ~/workspace/tools/sprite-terrain; npm test PASS; CLI help: generate/template-guide/from-template only, no auto-seamless input-texture mode in CLI or packages/core; documented half-shift cosine feather implemented in build_sprite_terrain_tiles.py",
        variant="day", light="neutral daylight (source), original colours, no palette lock",
        seam_rule="PASS both axes if wrap diff / cluster-step baseline <= 1.5 (2x2 clusters halve raw interior mean)",
        already_in_game=["GRASS/GRASS_EDGE seamless_grass.png", "PLAZA/STONE_PATH seamless_plaza.png", "ROAD_WORN seamless_road_worn.png"],
        excluded="stream/ford/grass_dry/mossy/worn/transition/feature materials: not WestLayout.Mat values in current west_layout.gd",
        contact_sheet="tiled_proof_3x3_contact_sheet.png",
        files=entries)
    with open(os.path.join(OUT, "manifest_sprite_terrain.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    print("wrote", len(entries), "tiles +", sheet_path)

if __name__ == "__main__":
    main()
