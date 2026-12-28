#!/usr/bin/env python3
"""Proof boards + measured checks for ground fix round 2 Maker A.
All composites are offline simulations from the candidate tiles
(labelled as such), not Unity captures."""
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUND = pathlib.Path.home() / (
    "workspace/Eclipsia/Assets/Resources/Production256/Ground")
PROD = pathlib.Path.home() / "workspace/Eclipsia/Assets/Resources/Production"
M = {}


def tile(name, folder=GROUND):
    return Image.open(folder / f"{name}.png").convert("RGBA")


def label(draw, x, y, text):
    draw.rectangle([x, y, x + 8 + len(text) * 7, y + 18],
                   fill=(0, 0, 0, 200))
    draw.text((x + 4, y + 3), text, fill=(255, 255, 120, 255))


# ---------------------------------------------------------- iso field
def sample_tile(arr, gx, gy):
    """Sample a 512x256 diamond tile at ground coords gx, gy
    (cell-local, may exceed 0..1; wraps per cell)."""
    fx, fy = gx - np.floor(gx), gy - np.floor(gy)
    dx = (fx - 0.5) - (fy - 0.5)
    dy = ((fx - 0.5) + (fy - 0.5)) / 2
    px = np.clip(((dx + 1) * 256).astype(int), 0, 511)
    py = np.clip(((0.5 - dy) * 256).astype(int), 0, 255)
    return arr[py, px]


def render_field(w_px, h_px, scale, cx, cy, material_fn):
    """Render ground plane: output px -> ground coords.
    render X = x - y, Y = (x + y)/2 (units), Y up."""
    yy, xx = np.mgrid[0:h_px, 0:w_px]
    rx = (xx - w_px / 2) / scale + (cx - cy)
    ry = (h_px / 2 - yy) / scale + (cx + cy) / 2
    gx = rx / 2 + ry
    gy = ry - rx / 2
    return material_fn(gx, gy), gx, gy


def base_field(tile_names):
    arrs = {n: np.asarray(tile(n)).astype(np.float32)
            for n in tile_names}

    def fn(gx, gy):
        # Patch-coherent variant choice (2-cell patches).
        patch = ((np.floor(gx / 2) * 7 + np.floor(gy / 2) * 13)
                 % len(tile_names)).astype(int)
        out = np.zeros(gx.shape + (4,), np.float32)
        for i, n in enumerate(tile_names):
            m = patch == i
            if m.any():
                out[m] = sample_tile(arrs[n], gx[m], gy[m])
        out[:, :, 3] = 255
        return out
    return fn


def composite(base, overlay_rgba):
    a = overlay_rgba[:, :, 3:4] / 255.0
    out = base.copy()
    out[:, :, :3] = overlay_rgba[:, :, :3] * a \
        + base[:, :, :3] * (1 - a)
    out[:, :, 3] = 255
    return out


def pool_proof():
    """Old wash (3 flat diamonds, builder values) vs new decal,
    footprint 4.5x3.5 (pool_corruption_a) on corrupted field,
    plus new decal on grass and cobble. Scale 150 px/unit."""
    W, H, scale = 1500, 760, 150
    fw, fh = 4.5, 3.5
    panels = []
    for bg_name, tiles in (
            ("corrupted", ["ground_corrupted_a", "ground_corrupted_b"]),
            ("grass", ["ground_grass_a", "ground_grass_b"]),
            ("cobble", ["ground_cobble_a", "ground_cobble_b"])):
        base, gx, gy = render_field(W, H, scale, 0, 0,
                                    base_field(tiles))
        # --- old: main inset rect + 2 satellite rects (builder)
        old = base.copy()
        rects = [(-fw / 2 + fw * 0.07, -fh / 2 + fh * 0.07,
                  fw * 0.86, fh * 0.86, 0.42),
                 (-fw / 2 - fw * 0.10, -fh / 2 + fh * 0.28,
                  fw * 0.52, fh * 0.52, 0.26),
                 (-fw / 2 + fw * 0.58, -fh / 2 - fh * 0.08,
                  fw * 0.48, fh * 0.48, 0.26)]
        wash = np.zeros_like(base)
        for x0, y0, rw, rh, alpha in rects:
            m = (gx >= x0) & (gx < x0 + rw) & (gy >= y0) \
                & (gy < y0 + rh)
            wash[m] = [0.30 * 255, 0.12 * 255, 0.42 * 255,
                       alpha * 255]
        old = composite(old, wash)
        # --- new: ground-UV decal sampled in footprint space
        decal = np.asarray(Image.open(
            ROOT / "pool/decal_pool_corruption_a.png")
            .convert("RGBA")).astype(np.float32)
        u = (gx + fw / 2) / fw
        v = (gy + fh / 2) / fh
        inside = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
        ov = np.zeros_like(base)
        px = np.clip((u * 1280).astype(int), 0, 1279)
        py = np.clip(((1 - v) * 1024).astype(int), 0, 1023)
        ov[inside] = decal[py[inside], px[inside]]
        new = composite(base, ov)
        panels.append((bg_name, old, new, inside))
        # Measured: bright-lavender px inside footprint.
        for tag, img in (("old", old), ("new", new)):
            rgb = img[:, :, :3]
            l = rgb @ [0.2126, 0.7152, 0.0722]
            sat = (rgb.max(2) - rgb.min(2)) \
                / np.maximum(rgb.max(2), 1)
            sel = inside
            M[f"pool_on_{bg_name}_{tag}"] = {
                "footprint_mean_lum":
                    round(float(l[sel].mean()), 1),
                "footprint_px_lum_gt_110_pct":
                    round(float((l[sel] > 110).mean()) * 100, 1),
                "footprint_mean_saturation":
                    round(float(sat[sel].mean()), 3),
            }
    # HD thorn sprite on top of both (builder keeps it), old at
    # footprint width, new at 0.78 width + 0.88 tint.
    hd = Image.open(PROD / "corruption_pool_hd.png").convert("RGBA")
    board = Image.new("RGBA", (W, 3 * (H // 2 + 10)), (24, 24, 24, 255))
    d = ImageDraw.Draw(board)
    for i, (bg_name, old, new, _) in enumerate(panels):
        for j, (tag, img, frac, tint) in enumerate(
                (("OLD wash 0.42/0.26", old, 1.0, 1.0),
                 ("NEW decal + HD core 0.78 tint .78", new, 0.78, 0.78))):
            panel = Image.fromarray(
                np.clip(img, 0, 255).astype("uint8"), "RGBA")
            # Sprite width in render px: footprint render width
            # is (fw+fh) units; builder fits sprite to fw units
            # of ground width ~ fw*scale*1.18 render px approx.
            sw = int(fw * scale * 1.18 * frac)
            sprite = hd.resize((sw, int(sw * hd.height / hd.width)))
            if tint != 1.0:
                arr = np.asarray(sprite).astype(np.float32)
                arr[:, :, :3] *= tint
                sprite = Image.fromarray(
                    arr.astype("uint8"), "RGBA")
            panel.alpha_composite(
                sprite, ((W - sw) // 2,
                         (H - sprite.height) // 2 - 10))
            x = j * (W // 2)
            board.alpha_composite(
                panel.resize((W // 2, H // 2)),
                (x, i * (H // 2 + 10)))
            label(d, x + 8, i * (H // 2 + 10) + 8,
                  f"{bg_name} - {tag} (offline sim, 50%)")
    board.convert("RGB").save(ROOT / "proofs/pool-before-after.png")
    # Grayscale of the corrupted pair at 50% (value read).
    grey = board.crop((0, 0, W, H // 2 + 10)).convert("L")
    grey.convert("RGB").save(ROOT / "proofs/pool-grayscale.png")


# ---------------------------------------------------------- frame proof
def frame_proof():
    cases = [
        ("dirt cell, cobble east (S2 frame)",
         "trans_dirt_cobble_edge_e_a", "decal_contact_ao_e_a"),
        ("grass cell, marble east (shelf frame)",
         "trans_grass_marble_edge_e_a", "decal_contact_ao_e_a"),
        ("grass cell, cobble east",
         "trans_grass_cobble_edge_e_a", "decal_contact_ao_e_a"),
        ("packed cell, cobble east",
         "trans_packed_cobble_edge_e_a", "decal_contact_ao_e_a"),
    ]
    board = Image.new("RGBA", (512 * 3, len(cases) * 278),
                      (36, 36, 36, 255))
    d = ImageDraw.Draw(board)
    for i, (title, trans, decal) in enumerate(cases):
        y = i * 278
        for j, (tag, folder) in enumerate(
                (("transition only", None),
                 ("+ OLD contact AO (frame)", GROUND),
                 ("+ NEW contact AO (transformed)",
                  ROOT / "frame/tiles"))):
            panel = tile(trans)
            if folder is not None:
                panel.alpha_composite(tile(decal, folder), (0, 0))
            board.alpha_composite(panel, (j * 512, y + 22))
            label(d, j * 512 + 6, y + 2, f"{title} - {tag}")
    board.convert("RGB").save(ROOT / "proofs/frame-before-after.png")

    # Edge-pixel continuity: alpha step across the tile edge and
    # max alpha, old vs new, for every transformed decal.
    cont = {}
    for path in sorted((ROOT / "frame/tiles").glob("*.png")):
        old = np.asarray(tile(path.stem)).astype(float)
        new = np.asarray(Image.open(path).convert("RGBA")).astype(float)
        cont[path.stem] = {
            "old_alpha_max": float(old[:, :, 3].max()),
            "new_alpha_max": float(new[:, :, 3].max()),
            "old_opaque_px": int((old[:, :, 3] > 200).sum()),
            "new_opaque_px": int((new[:, :, 3] > 200).sum()),
            "size_unchanged": list(new.shape[:2]) == [256, 512],
            "alpha_outside_old_mask_px": int(
                ((new[:, :, 3] > 0) & (old[:, :, 3] == 0)).sum()),
        }
    M["frame_edge_continuity"] = cont
    (ROOT / "proofs/edge-continuity.json").write_text(
        json.dumps(cont, indent=1))


# ----------------------------------------------------- repetition proof
def tiled_board(material, variants, folder, cols=5, rows=4):
    """Diamond tiling, alternating variants (worst-case checker)."""
    tw, th = 512, 256
    board = Image.new("RGBA", ((cols + 1) * tw // 2 + tw // 2,
                               (rows + 1) * th // 2 + th // 2),
                      (30, 30, 30, 255))
    tiles = [tile(f"ground_{material}_{v}", folder)
             for v in variants]
    for gy in range(rows):
        for gx in range(cols):
            t = tiles[(gx + gy) % len(tiles)]
            # render centre: X = gx-gy, Y = (gx+gy)/2 cells
            cx = (gx - gy + rows) * tw // 2
            cy = (gx + gy) * th // 2
            board.alpha_composite(t, (cx, cy))
    return board


def repetition_proof():
    for material, variants in (("dirt", "abc"), ("marble", "abcd"),
                               ("rock", "abc")):
        before = tiled_board(material, variants, GROUND)
        after = tiled_board(material, variants,
                            ROOT / "repetition/tiles")
        board = Image.new("RGBA", (before.width,
                                   before.height * 2 + 24),
                          (24, 24, 24, 255))
        board.alpha_composite(before, (0, 0))
        board.alpha_composite(after, (0, before.height + 24))
        d = ImageDraw.Draw(board)
        label(d, 8, 8, f"{material} alternating variants BEFORE")
        label(d, 8, before.height + 28,
              f"{material} alternating variants AFTER")
        board.convert("RGB").save(
            ROOT / f"proofs/repetition-{material}.png")


# ---------------------------------------------------------- tuft proof
def tuft_proof():
    """Simulate old vs new tuft rule. Old: gated on legacy key
    (shelf marble cells carry tile_grass -> tufts on marble),
    density ~0.52 uniform-ish. New: material gate (grass only
    here), moisture-clumped density, wider scale variance."""
    rng = np.random.default_rng(9)
    tuft = Image.open(PROD / "grass_tuft_hd.png").convert("RGBA")
    W, H, scale = 1400, 640, 130
    panels = []
    counts = {}
    for bg, tiles in (("marble shelf", ["ground_marble_a",
                                        "ground_marble_b"]),
                      ("grass field", ["ground_grass_a",
                                       "ground_grass_b"])):
        base, gx, gy = render_field(W, H, scale, 0, 0,
                                    base_field(tiles))
        for rule in ("old", "new"):
            panel = Image.fromarray(
                np.clip(base, 0, 255).astype("uint8"), "RGBA")
            placed = []
            for cy in range(-4, 5):
                for cx in range(-4, 5):
                    # moisture clump field (new rule)
                    moist = 0.5 + 0.5 * np.sin(cx * 0.55 + 1.7) \
                        * np.cos(cy * 0.48 - 0.6)
                    if rule == "old":
                        density = 0.52  # legacy-grass gate passes
                    else:
                        if bg != "grass field":
                            continue    # material gate: no tufts
                        density = 0.04 + 0.88 * moist ** 2.2
                    if rng.random() > density:
                        continue
                    jx = (rng.random() - 0.5) * (0.55 if rule == "old"
                                                 else 0.8)
                    jy = (rng.random() - 0.5) * (0.55 if rule == "old"
                                                 else 0.8)
                    px, py = cx + 0.5 + jx, cy + 0.5 + jy
                    rx, ry = px - py, (px + py) / 2
                    sx = int(W / 2 + rx * scale)
                    sy = int(H / 2 - ry * scale)
                    if not (0 < sx < W and 0 < sy < H):
                        continue
                    s = 0.78 + rng.random() * 0.5 if rule == "old" \
                        else 0.55 + rng.random() * 0.95
                    tw = int(105 * s)
                    sprite = tuft.resize(
                        (tw, int(tw * tuft.height / tuft.width)))
                    if rng.random() < 0.5:
                        sprite = sprite.transpose(
                            Image.FLIP_LEFT_RIGHT)
                    panel.alpha_composite(
                        sprite, (sx - tw // 2, sy - sprite.height))
                    placed.append((px, py))
            counts[f"{bg}_{rule}"] = len(placed)
            if len(placed) > 2:
                pts = np.array(placed)
                nn = []
                for i in range(len(pts)):
                    dist = np.hypot(*(pts - pts[i]).T)
                    dist[i] = 99
                    nn.append(dist.min())
                counts[f"{bg}_{rule}_nn_spacing_cv"] = round(
                    float(np.std(nn) / np.mean(nn)), 2)
            panels.append((bg, rule, panel))
    M["tuft_simulation_counts"] = counts
    board = Image.new("RGBA", (W, 2 * (H // 2 + 10)), (24, 24, 24, 255))
    d = ImageDraw.Draw(board)
    for i, (bg, rule, panel) in enumerate(panels):
        x = (i % 2) * (W // 2)
        y = (i // 2) * (H // 2 + 10)
        board.alpha_composite(panel.resize((W // 2, H // 2)), (x, y))
        label(d, x + 8, y + 8,
              f"{bg} - {rule} rule (offline sim, 50%)")
    board.convert("RGB").save(ROOT / "proofs/tuft-habitat.png")


if __name__ == "__main__":
    pool_proof()
    frame_proof()
    repetition_proof()
    tuft_proof()
    (ROOT / "metrics-proofs.json").write_text(json.dumps(M, indent=1))
    print(json.dumps(M, indent=1))
