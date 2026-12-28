#!/usr/bin/env python3
"""Pack Elyra design-C (hood down) generated turnaround grids into the
8x6 production-candidate sheet. PIL/numpy/scipy used only as
slicer/cleaner/packer/validator; artwork comes from image generation
referencing the approved source, shards extracted from approved source."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

OUT = os.path.expanduser("~/workspace/your_files/elyra-c-approved")
GEN = os.path.join(OUT, "gen")
SRC = os.path.expanduser(
    "~/workspace/your_files/elyra-redo-concepts/elyra_C_hood_off_256ppu_cell512x768.png")
CELL_W, CELL_H = 512, 768
TARGET_H = 352          # approved source: halo top y288 -> foot y639
FOOT_Y = 640            # bbox bottom (exclusive) in cell
CENTER_X = 256
DIRS = ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]
COLS = ["idle0", "idle1", "walk0", "walk1", "walk2", "walk3"]
# (file, row_in_file) per direction, in DIRS order
FILES = {
    "S":  ("media-generation-create-a-2d-pixel-art-game-spr-0-7aeabb67-ca97-480a-9f9c-dc7752f410c3.webp", 0),
    "SE": ("media-generation-create-a-2d-pixel-art-game-spr-0-7aeabb67-ca97-480a-9f9c-dc7752f410c3.webp", 1),
    "E":  ("media-generation-create-a-2d-pixel-art-game-spr-0-cde7f389-8896-4721-aade-d026b19a0c7e.webp", 0),
    "NE": ("media-generation-create-a-2d-pixel-art-game-spr-0-cde7f389-8896-4721-aade-d026b19a0c7e.webp", 1),
    "N":  ("media-generation-create-a-2d-pixel-art-game-spr-0-adf9d45e-2a31-417f-a668-63c88dbd2120.webp", 0),
    "NW": ("media-generation-create-a-2d-pixel-art-game-spr-0-adf9d45e-2a31-417f-a668-63c88dbd2120.webp", 1),
    "W":  ("media-generation-create-a-2d-pixel-art-game-spr-0-d042853c-d221-44fe-a069-07dd98abdbd1.webp", 0),
    "SW": ("media-generation-create-a-2d-pixel-art-game-spr-0-d042853c-d221-44fe-a069-07dd98abdbd1.webp", 1),
}

def near_white(a):
    return (a[:, :, 0] > 240) & (a[:, :, 1] > 240) & (a[:, :, 2] > 240)

def cutout(cell_rgb):
    """White bg -> hard alpha via border-connected near-white flood.
    Interior whites (hair highlights) enclosed by outline survive."""
    a = np.array(cell_rgb).astype(np.int16)
    nw = near_white(a)
    lab, _ = ndimage.label(nw)
    border = set(np.unique(np.concatenate(
        [lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    # drop tiny stray specks, keep body + halo (components > 120 px)
    lab2, n = ndimage.label(alpha > 0)
    if n:
        sizes = ndimage.sum(alpha > 0, lab2, range(1, n + 1))
        keep = [i + 1 for i, s in enumerate(sizes) if s > 120]
        alpha = np.where(np.isin(lab2, keep), 255, 0).astype(np.uint8)
    # remove enclosed pure-white gaps below head region (cloak/arm holes
    # the border flood cannot reach); hair highlights sit in top 45%
    ys, xs = np.where(alpha > 0)
    if len(ys):
        head_cut = ys.min() + 0.45 * (ys.max() - ys.min())
        lab3, n3 = ndimage.label(nw & (alpha > 0))
        for i in range(1, n3 + 1):
            yy, xx = np.where(lab3 == i)
            if len(yy) > 30 and yy.mean() > head_cut:
                alpha[lab3 == i] = 0
    rgba = np.dstack([np.array(cell_rgb), alpha])
    return rgba

def clean_blue(rgba):
    """No-blue rule: blue-dominant pixels (not purple: R stays high)
    are desaturated to neutral grey. Returns (rgba, n_fixed)."""
    a = rgba.astype(np.int16)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    blue = (rgba[:, :, 3] > 0) & (b > r + 25) & (b > g + 15)
    n = int(blue.sum())
    if n:
        grey = ((r + g + b) // 3).astype(np.uint8)
        for c in range(3):
            ch = rgba[:, :, c]
            ch[blue] = grey[blue]
            rgba[:, :, c] = ch
    return rgba, n

def palette_counts(rgba):
    a = rgba.astype(np.int16)
    r, g, b, al = a[:, :, 0], a[:, :, 1], a[:, :, 2], a[:, :, 3]
    vis = al > 0
    return {
        "blue_dominant_px": int((vis & (b > r + 25) & (b > g + 15)).sum()),
        "purple_px": int((vis & (b > g + 25) & (r > g + 10) & (b >= r)).sum()),
        "red_dominant_px_incl_skin_gold": int((vis & (r > g + 40) & (r > b + 40)).sum()),
        "semi_alpha_px": int(((al > 0) & (al < 255)).sum()),
        "opaque_px": int(vis.sum()),
    }

def normalize(rgba):
    """Scale (nearest) to TARGET_H, foot row FOOT_Y, bbox centre CENTER_X."""
    ys, xs = np.where(rgba[:, :, 3] > 0)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    crop = Image.fromarray(rgba[y0:y1, x0:x1])
    scale = TARGET_H / crop.height
    new_w = max(1, round(crop.width * scale))
    crop = crop.resize((new_w, TARGET_H), Image.NEAREST)
    # trim any transparent rows nearest-resize introduced, pin foot row
    bbox = crop.getbbox()
    crop = crop.crop(bbox)
    cell = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    cell.paste(crop, (CENTER_X - crop.width // 2, FOOT_Y - crop.height), crop)
    return cell

def main():
    sheet = Image.new("RGBA", (CELL_W * 6, CELL_H * 8), (0, 0, 0, 0))
    qc = {}
    cache = {}
    for ri, d in enumerate(DIRS):
        fname, grow = FILES[d]
        if fname not in cache:
            cache[fname] = Image.open(os.path.join(GEN, fname)).convert("RGB")
        img = cache[fname]
        gw, gh = img.width // 6, img.height // 2
        for ci, col in enumerate(COLS):
            cell_rgb = img.crop((ci * gw, grow * gh, (ci + 1) * gw, (grow + 1) * gh))
            rgba, nblue = clean_blue(cutout(cell_rgb))
            cell = normalize(rgba)
            sheet.paste(cell, (ci * CELL_W, ri * CELL_H), cell)
            arr = np.array(cell)
            ys, xs = np.where(arr[:, :, 3] > 0)
            qc[f"{d}_{col}"] = {
                "bbox_cell": [int(xs.min()), int(ys.min()),
                              int(xs.max()) + 1, int(ys.max()) + 1],
                "foot_row_exclusive": int(ys.max()) + 1,
                "height_px": int(ys.max() - ys.min() + 1),
                "blue_px_fixed_in_clean": nblue,
                **palette_counts(arr),
            }
    sheet_path = os.path.join(OUT, "elyra_C_hood_down_body_8dir_6frame_256ppu_cell512x768.png")
    sheet.save(sheet_path)

    # ---- separate white-crystal shard layer, extracted from approved source
    src = Image.open(SRC).convert("RGB")
    a = np.array(src).astype(np.int16)
    fg = ~near_white(a)
    lab, n = ndimage.label(fg)
    comps = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        comps.append((len(ys), i, xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    comps.sort(reverse=True)
    print("source components (size,id,x0,y0,x1,y1):", comps[:8])
    # largest = body; next three sizable separated comps = shards
    # (shadow is wide/flat at foot; exclude comps wider than 90 or at y>620)
    shards = [c for c in comps[1:] if c[0] > 150 and (c[4] - c[2]) < 90 and c[3] < 620][:3]
    print("shard components:", shards)
    shard_imgs = []
    for size, i, x0, y0, x1, y1 in shards:
        mask = lab[y0:y1, x0:x1] == i
        mask = ndimage.binary_fill_holes(mask)
        rgba = np.dstack([np.array(src)[y0:y1, x0:x1],
                          np.where(mask, 255, 0).astype(np.uint8)])
        rgba, _ = clean_blue(rgba)
        shard_imgs.append((x0, y0, Image.fromarray(rgba)))
    bob = [0, -4, -8, -4, 0, 4]  # per column, phase-shifted per shard
    ssheet = Image.new("RGBA", (CELL_W * 6, CELL_H * 8), (0, 0, 0, 0))
    for ri in range(8):
        for ci in range(6):
            for si, (x0, y0, im) in enumerate(shard_imgs):
                dy = bob[(ci + si * 2) % 6]
                ssheet.paste(im, (ci * CELL_W + x0, ri * CELL_H + y0 + dy), im)
    shard_path = os.path.join(OUT, "elyra_C_white_shards_layer_8dir_6frame_256ppu_cell512x768.png")
    ssheet.save(shard_path)
    shard_qc = palette_counts(np.array(ssheet.crop((0, 0, CELL_W, CELL_H))))

    # ---- identity / preview sheet: idle0 all dirs + S walk, white & dark
    prev_w, prev_h = 8 * 256, 2 * 384 + 40
    prev = Image.new("RGB", (prev_w, prev_h), (255, 255, 255))
    d = ImageDraw.Draw(prev)
    d.rectangle([0, 384 + 20, prev_w, prev_h], fill=(24, 22, 32))
    for ri, name in enumerate(DIRS):
        cell = sheet.crop((0, ri * CELL_H, CELL_W, (ri + 1) * CELL_H))
        cell.alpha_composite(ssheet.crop((0, ri * CELL_H, CELL_W, (ri + 1) * CELL_H)))
        small = cell.resize((256, 384), Image.NEAREST)
        prev.paste(small, (ri * 256, 20), small)
        prev.paste(small, (ri * 256, 384 + 20), small)
        d.text((ri * 256 + 8, 4), f"{name} idle0", fill=(0, 0, 0))
        d.text((ri * 256 + 8, 384 + 24), f"{name} idle0", fill=(255, 255, 255))
    prev_path = os.path.join(OUT, "elyra_C_identity_preview_white_dark.png")
    prev.save(prev_path)

    manifest = {
        "asset": "Elyra design C, hood off/down — production CANDIDATE (not final)",
        "status": "candidate",
        "approved_source": SRC,
        "body_sheet": os.path.basename(sheet_path),
        "shard_sheet": os.path.basename(shard_path),
        "preview": os.path.basename(prev_path),
        "ppu": 256,
        "cell_px": [CELL_W, CELL_H],
        "sheet_px": [CELL_W * 6, CELL_H * 8],
        "sheet_px_note": "6 cols x 512 = 3072 wide, 8 rows x 768 = 6144 tall; brief total 4096x6144 is arithmetically inconsistent with 6 cols (4096 = 8 cols), grid-correct size delivered",
        "rows_top_to_bottom": DIRS,
        "cols_left_to_right": COLS,
        "frame_timing_suggestion_ms": {"idle": 220, "walk": 120},
        "pivot_recommendation": {
            "foot_centre_cell_px_from_top_left": [CENTER_X, FOOT_Y],
            "unity_normalized_from_bottom_left": [CENTER_X / CELL_W,
                                                  1 - FOOT_Y / CELL_H],
            "note": "Slice grid 512x768 in Unity, custom pivot per sprite "
                    "(0.5, 0.1667); import Point filter, no compression, "
                    "256 PPU. Shard sheet uses identical grid/pivot and "
                    "overlays the body sheet cell-for-cell.",
        },
        "character_height_px": TARGET_H,
        "alpha": "hard alpha only (0/255), transparent background",
        "palette_rules": "no blue; purple scarf/lining only; red eyes/gems "
                         "only; white crystals on separate shard layer, "
                         "not baked into body sheet",
        "known_candidate_limits": [
            "AI-generated turnaround: minor identity/detail drift between "
            "directions (cloak tatter shapes, pouch/strap details vary).",
            "SE row reads closer to front/SW than a strong SE three-quarter; "
            "S walk2 cloak flips side vs other S frames.",
            "NE/N walk legs partly hidden by cloak; walk motion is real "
            "leg/cloak movement but cycle timing/poses need playtest QC.",
            "Frames normalized by bbox height/centre in packing; foot row "
            "and height are exact, horizontal body centre may drift a few "
            "px on asymmetric cloak frames.",
            "Shard layer: 3 shards extracted from approved source, bob "
            "offsets only, same orbit for all directions (procedural "
            "orbit in engine preferred long-term).",
        ],
        "qc_per_frame": qc,
        "qc_shard_cell_S_idle0": shard_qc,
        "qc_totals": {
            "semi_alpha_px_body_sheet": int(sum(
                v["semi_alpha_px"] for v in qc.values())),
            "blue_dominant_px_after_clean": int(sum(
                v["blue_dominant_px"] for v in qc.values())),
            "blue_px_fixed_in_clean": int(sum(
                v["blue_px_fixed_in_clean"] for v in qc.values())),
            "foot_rows": sorted(set(v["foot_row_exclusive"]
                                    for v in qc.values())),
            "heights": sorted(set(v["height_px"] for v in qc.values())),
        },
    }
    with open(os.path.join(OUT, "elyra_C_manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print(json.dumps(manifest["qc_totals"], indent=2))
    print("wrote", sheet_path, shard_path, prev_path)

if __name__ == "__main__":
    main()
