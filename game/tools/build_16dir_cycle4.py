#!/usr/bin/env python3
"""Cycle-4 disjoint stretch: 16-dir intermediate (odd) sectors + run/dash
bob/lean preview + compressed atlas. No main/controller edits.

Sources: landed 8-dir parts (elyra_hd2d_8dir, 640x1024, feet pivot).
Each odd sector is derived from its previous even neighbour with a
turn-parallax transform: upper parts shift/rotate toward the intermediate
facing, cloak lags opposite, legs barely move (feet pivot holds).
Pose formulas mirror scripts/hd2d/run_dash_pose.gd (keep in sync).

Outputs:
  assets/characters/elyra_hd2d_16dir/elyra_<odd>_<part>.png  (40, lossless,
      transparent RGB zeroed -- source parts carry RGB noise under alpha=0)
  assets/characters/elyra_hd2d_16dir/atlas_cycle4.png + atlas_cycle4.json
      (trimmed shelf-packed atlas of the 40 parts)
  assets/characters/elyra_hd2d_16dir/preview_cycle4_run_dash.png
  assets/characters/elyra_hd2d_16dir/preview_cycle4_sse.gif
  assets/characters/elyra_hd2d_16dir/README_cycle4.md
Controller auto-picks these rows (elyra_hd2d_controller.gd _apply_row:
16-dir row if all 5 parts exist, else 8-dir fallback). Even sectors stay
on 8-dir art until that lane lands; odd sectors now have real rows.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
SRC = os.path.join(ROOT, "assets/characters/elyra_hd2d_8dir")
OUT = os.path.join(ROOT, "assets/characters/elyra_hd2d_16dir")
PARTS = ["cloak", "leg_l", "leg_r", "torso", "head"]
HIPS = (320.0, 560.0)
# odd sector -> (sector index, source even neighbour)
ODD = {"sse": (1, "s"), "ese": (3, "se"), "ene": (5, "e"), "nne": (7, "ne"),
       "nnw": (9, "n"), "wnw": (11, "nw"), "wsw": (13, "w"), "ssw": (15, "sw")}
# per-part turn parallax: shift px per unit facing-delta, rotation factor,
# x-foreshorten
PARALLAX = {"head": (88.0, 1.20, 0.980), "torso": (54.0, 1.00, 0.985),
            "cloak": (-26.0, 0.55, 1.0), "leg_l": (12.0, 0.25, 1.0),
            "leg_r": (12.0, 0.25, 1.0)}


def facing_dir(sector):
    a = math.radians(sector * 22.5)
    return (math.sin(a), math.cos(a))  # screen x right, y down; 0 = s


def clean(im):
    """Zero RGB under (near-)transparent pixels: kills PNG size, no visual
    change under alpha_cut DISCARD 0.5."""
    import numpy as np
    arr = np.array(im)
    arr[arr[:, :, 3] < 8] = 0
    return Image.fromarray(arr, "RGBA")


def transform(im, shift, rot_deg_cw, x_scale, pivot=HIPS):
    """Rotate (clockwise positive, screen coords) + x-scale about pivot,
    then translate. PIL affine needs the inverse map."""
    th = math.radians(rot_deg_cw)
    cos_t, sin_t = math.cos(th), math.sin(th)
    # forward: p' = R_cw * S * (p - pivot) + pivot + shift
    # R_cw in image coords (y down): [[cos, -sin],[sin, cos]] rotates a
    # point above pivot toward +x for positive angle. Verify: (0,-h) ->
    # (h*sin, -h*cos). Yes.
    a11, a12 = cos_t * x_scale, -sin_t
    a21, a22 = sin_t * x_scale, cos_t
    det = a11 * a22 - a12 * a21
    i11, i12 = a22 / det, -a12 / det
    i21, i22 = -a21 / det, a11 / det
    tx = pivot[0] + shift[0] - (a11 * pivot[0] + a12 * pivot[1])
    ty = pivot[1] + shift[1] - (a21 * pivot[0] + a22 * pivot[1])
    # inverse: p = A^-1 (p' - t)
    c1 = -(i11 * tx + i12 * ty)
    c2 = -(i21 * tx + i22 * ty)
    return im.transform(im.size, Image.AFFINE, (i11, i12, c1, i21, i22, c2),
                        resample=Image.BICUBIC)


def build_intermediates():
    os.makedirs(OUT, exist_ok=True)
    made = {}
    src_bytes = out_bytes = 0
    for name, (sector, src_name) in ODD.items():
        src_sector = sector - 1
        d = tuple(f - s for f, s in zip(facing_dir(sector),
                                        facing_dir(src_sector)))
        lean_deg = d[0] * 10.5  # top toward intermediate facing
        for part in PARTS:
            sp = os.path.join(SRC, f"elyra_{src_name}_{part}.png")
            im = Image.open(sp).convert("RGBA")
            src_bytes += os.path.getsize(sp)
            shift_px, rot_f, xs = PARALLAX[part]
            shift = (d[0] * shift_px, d[1] * shift_px * 0.55)
            out = clean(transform(im, shift, lean_deg * rot_f, xs))
            op = os.path.join(OUT, f"elyra_{name}_{part}.png")
            out.save(op, optimize=True)
            out_bytes += os.path.getsize(op)
            made[(name, part)] = out
    return made, src_bytes, out_bytes


def build_atlas(made):
    """Trim + shelf-pack the 40 parts; manifest keeps trim offset + pivot
    so a loader can reconstruct the 640x1024 canvas exactly."""
    entries, items = {}, []
    for (name, part), im in sorted(made.items()):
        bbox = im.getchannel("A").getbbox()
        crop = im.crop(bbox)
        items.append((f"{name}_{part}", crop, bbox))
    items.sort(key=lambda t: -t[1].height)
    W, pad, x, y, shelf_h = 2048, 2, 0, 0, 0
    placed = []
    for key, crop, bbox in items:
        if x + crop.width + pad > W:
            x, y, shelf_h = 0, y + shelf_h + pad, 0
        placed.append((key, crop, bbox, x, y))
        x += crop.width + pad
        shelf_h = max(shelf_h, crop.height)
    H = y + shelf_h
    atlas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for key, crop, bbox, px_, py_ in placed:
        atlas.paste(crop, (px_, py_))
        entries[key] = {"rect": [px_, py_, crop.width, crop.height],
                        "trim_offset": [bbox[0], bbox[1]],
                        "canvas": [640, 1024],
                        "pivot": [320 - bbox[0], 560 - bbox[1]]}
    ap = os.path.join(OUT, "atlas_cycle4.png")
    atlas.save(ap, optimize=True)
    with open(os.path.join(OUT, "atlas_cycle4.json"), "w") as f:
        json.dump({"atlas": "atlas_cycle4.png", "size": [W, H],
                   "parts": entries}, f, indent=1)
    return ap, os.path.getsize(ap), (W, H)


# --- pose mirror of run_dash_pose.gd -------------------------------------
def run_pose(phase, screen_x, odd=True):
    bob = -abs(math.sin(phase)) * 22.0
    lean = screen_x * 0.21 + math.sin(phase) * 0.02
    if odd:
        lean *= 1.15
        bob *= 0.92
    return {"bob": bob, "lean_deg": math.degrees(lean),
            "leg": math.sin(phase) * 19.0, "cloak": -math.sin(phase - 0.7) * 7.0,
            "squash": 1.0 - abs(math.cos(phase)) * 0.02}


def dash_pose(t, screen_x, odd=True):
    """t 0..1: crouch -> burst -> brake."""
    if t < 0.18:
        k = t / 0.18
        bob, lean, squash = 12.0 * k, -0.05 * k, 1.0 - 0.05 * k
    elif t < 0.70:
        k = (t - 0.18) / 0.52
        s = math.sin(k * math.pi)
        bob, lean, squash = 12.0 - 28.0 * s, screen_x * 0.31 * s, 0.95 - 0.02 * s
    else:
        k = (t - 0.70) / 0.30
        bob, lean, squash = 6.0 * math.sin(k * math.pi), screen_x * 0.10 * (1 - k), 1.0
    if odd:
        lean *= 1.15
    return {"bob": bob, "lean_deg": math.degrees(lean),
            "leg": 14.0, "cloak": -16.0 if 0.18 <= t < 0.70 else -4.0,
            "squash": squash}


def composite(parts, pose, scale=0.5):
    # Half-res composite for preview speed under parallel-agent load;
    # pose px values scale with the canvas.
    W, H = int(640 * scale), int(1024 * scale)
    hips = (HIPS[0] * scale, HIPS[1] * scale)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for part in PARTS:
        im = parts[part].resize((W, H), Image.LANCZOS) if scale != 1.0 else parts[part]
        rot = pose["lean_deg"]
        if part == "leg_l":
            rot += pose["leg"]
        elif part == "leg_r":
            rot -= pose["leg"]
        elif part == "cloak":
            rot += pose["cloak"] - pose["lean_deg"] * 0.55
        elif part == "head":
            rot -= pose["lean_deg"] * 0.4
        # squash about hips with feet compensation (controller formula)
        dy = (pose["bob"] + (1.0 - pose["squash"]) * 464.0) * scale
        moved = transform(im, (0, dy), rot, 1.0, pivot=hips)
        if pose["squash"] != 1.0:
            moved = moved.transform(
                moved.size, Image.AFFINE,
                (1, 0, 0, 0, 1.0 / pose["squash"],
                 hips[1] * (1 - 1.0 / pose["squash"])),
                resample=Image.BICUBIC)
        canvas.alpha_composite(moved)
    return canvas


def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def build_preview(made):
    names = list(ODD)
    rows = [("base (intermediate)", lambda n, sx: {"bob": 0, "lean_deg": 0,
             "leg": 0, "cloak": 0, "squash": 1.0}),
            ("run ph 0", lambda n, sx: run_pose(0.0, sx)),
            ("run ph pi/2 (flight)", lambda n, sx: run_pose(math.pi / 2, sx)),
            ("run ph pi", lambda n, sx: run_pose(math.pi, sx)),
            ("dash crouch t=.12", lambda n, sx: dash_pose(0.12, sx)),
            ("dash burst t=.44", lambda n, sx: dash_pose(0.44, sx)),
            ("dash brake t=.85", lambda n, sx: dash_pose(0.85, sx))]
    tw, th, label_h = 230, 368, 34
    sheet = Image.new("RGBA", (tw * len(names), (th + label_h) * len(rows) + 44),
                      (38, 40, 52, 255))
    dr = ImageDraw.Draw(sheet)
    dr.text((12, 8), "Elyra 16-dir intermediates (odd sectors) - cycle4 run/dash bob+lean preview (candidate, PIL composite of parts, not engine capture)",
            fill=(255, 255, 255), font=font(21))
    for ri, (label, pose_fn) in enumerate(rows):
        y0 = 44 + ri * (th + label_h)
        for ci, name in enumerate(names):
            sector = ODD[name][0]
            sx = facing_dir(sector)[0]
            parts = {p: made[(name, p)] for p in PARTS}
            img = composite(parts, pose_fn(name, sx)).resize((tw, th), Image.LANCZOS)
            # checker-ish ground line at feet
            x0 = ci * tw
            dr.rectangle([x0, y0 + label_h, x0 + tw, y0 + label_h + th],
                         fill=(52, 56, 72) if (ri + ci) % 2 else (44, 48, 62))
            sheet.alpha_composite(img, (x0, y0 + label_h))
            dr.line([x0 + 8, y0 + label_h + th - 12, x0 + tw - 8,
                     y0 + label_h + th - 12], fill=(150, 160, 190), width=2)
            dr.text((x0 + 8, y0 + 6), f"{name} {label}"[:26] if ci == 0 else name,
                    fill=(255, 230, 170), font=font(19))
    pp = os.path.join(OUT, "preview_cycle4_run_dash.png")
    sheet.convert("RGB").save(pp, optimize=True)

    # animated sse: run loop then dash, on dark bg
    parts = {p: made[("sse", p)] for p in PARTS}
    sx = facing_dir(1)[0]
    frames = []
    for i in range(12):
        frames.append(composite(parts, run_pose(i / 12 * math.tau, sx)))
    for i in range(10):
        frames.append(composite(parts, dash_pose(i / 9, sx)))
    small = []
    for fr in frames:
        bg = Image.new("RGBA", fr.size, (38, 40, 52, 255))
        bg.alpha_composite(fr)
        small.append(bg.convert("RGB").resize((256, 410), Image.LANCZOS))
    gp = os.path.join(OUT, "preview_cycle4_sse.gif")
    small[0].save(gp, save_all=True, append_images=small[1:],
                  duration=90, loop=0, optimize=True)
    return pp, gp


if __name__ == "__main__":
    import sys
    if "--preview-only" in sys.argv:
        made = {(n, p): Image.open(os.path.join(OUT, f"elyra_{n}_{p}.png")).convert("RGBA")
                for n in ODD for p in PARTS}
        pp, gp = build_preview(made)
        print(f"preview: {pp} {os.path.getsize(pp)} B; gif {gp} {os.path.getsize(gp)} B")
        raise SystemExit
    made, src_b, out_b = build_intermediates()
    ap, atlas_b, size = build_atlas(made)
    pp, gp = build_preview(made)
    print(f"intermediates: {len(made)} parts, source-equivalent {src_b} B -> {out_b} B "
          f"({100 * (1 - out_b / src_b):.1f}% smaller)")
    print(f"atlas: {ap} {size} {atlas_b} B (vs {out_b} B loose, "
          f"{100 * (1 - atlas_b / out_b):.1f}% smaller)")
    print(f"preview: {pp} {os.path.getsize(pp)} B; gif {gp} {os.path.getsize(gp)} B")
