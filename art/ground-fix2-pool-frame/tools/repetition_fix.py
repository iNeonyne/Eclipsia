#!/usr/bin/env python3
"""Masked repetition/value transform for transition + showcase
copies (ground fix round 2, Maker A).

Base tiles in repetition/tiles/ are transformed whole-tile by
tools/build_pack.py. Transition pieces that contain marble /
dirt / rock regions must receive the same treatment or the new
base value (marble lum 145 -> 125) seams against the old
transition half. This script applies the treatment only inside
a per-material colour mask, feathered, on COPIES:

  marble mask: pale warm low-saturation stone
               (lum > 100, sat < 0.24, R >= G - 4, G >= B - 2)
               -> value x0.86, dark grout/vein pulled to local
                  mean (0.74), bright slab pulled (0.38)
  dirt mask:   brown earth (R > G > B, 40 < lum < 125,
               R - B > 22) -> dark spots pulled to local mean
  rock mask:   neutral grey-green stone (sat < 0.20,
               35 < lum < 135, not marble) -> crack seams
               lifted toward local mean, desat 0.18
Grass, water, cobble and corrupted pixels are untouched
(cobble is neutral but brighter/bluer than rock mask bounds;
verify with the seam metric in metrics-transitions.json).

Usage: repetition_fix.py SRC_DIR DST_DIR [stem ...]
Default stems: every trans_*.png containing marble/dirt/rock.
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_pack import lum, masked_blur, save_rgba  # noqa: E402


def feather(mask, radius=3):
    from build_pack import _box_blur
    m = mask.astype(np.float32)[:, :, None]
    for _ in range(2):
        for axis in (0, 1):
            m = _box_blur(m, radius, axis)
    return np.clip(m, 0, 1)


def transform(arr, do_marble=True, do_dirt=True, do_rock=False):
    rgb, alpha = arr[:, :, :3], arr[:, :, 3]
    mask = alpha > 128
    l = lum(rgb)
    sat = (rgb.max(2) - rgb.min(2)) / np.maximum(rgb.max(2), 1)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    marble = mask & (l > 100) & (sat < 0.24) & (r >= g - 4) \
        & (g >= b - 2)
    dirt = mask & (r > g) & (g > b) & (l > 40) & (l < 125) \
        & (r - b > 22)
    rock = mask & (sat < 0.20) & (l > 35) & (l < 135) & ~marble \
        & (g >= r - 6)
    blur = masked_blur(rgb, mask, 18)
    out = rgb.copy()
    stats = {}
    # Marble: value + grout/vein/bright pull.
    if do_marble and marble.sum() > 200:
        treated = rgb * 0.86
        mean_l = float(l[marble].mean()) * 0.86
        tl = lum(treated)
        pull = np.zeros_like(l)
        pull[tl < mean_l - 15] = 0.74
        pull[tl > mean_l + 26] = 0.38
        treated = treated * (1 - pull[:, :, None]) \
            + blur * 0.86 * pull[:, :, None]
        w = feather(marble)
        out = out * (1 - w) + treated * w
        stats["marble_px"] = int(marble.sum())
        stats["marble_mean_lum_before"] = round(float(l[marble].mean()), 1)
        stats["marble_mean_lum_after"] = round(
            float(lum(out)[marble].mean()), 1)
    # Dirt spots.
    if do_dirt and dirt.sum() > 200:
        mean_l = float(l[dirt].mean())
        pull = np.where(l < mean_l - 13, 0.52, 0.0)
        treated = out * (1 - pull[:, :, None]) \
            + blur * pull[:, :, None]
        w = feather(dirt)
        out = out * (1 - w) + treated * w
        stats["dirt_px"] = int(dirt.sum())
    # Rock cracks.
    if do_rock and rock.sum() > 200:
        mean_l = float(l[rock].mean())
        pull = np.where(l < mean_l - 17, 0.70, 0.0)
        treated = out * (1 - pull[:, :, None]) \
            + blur * pull[:, :, None]
        grey = lum(treated)[:, :, None]
        treated = treated * 0.82 + grey * 0.18
        w = feather(rock)
        out = out * (1 - w) + treated * w
        stats["rock_px"] = int(rock.sum())
        stats["rock_dark_pct_before"] = round(
            float((l[rock] < 52).mean()) * 100, 1)
        stats["rock_dark_pct_after"] = round(
            float((lum(out)[rock] < 52).mean()) * 100, 1)
    result = np.dstack([out, alpha])
    result[~mask] = arr[~mask]
    return result, stats


def main(src_dir, dst_dir, stems):
    src, dst = pathlib.Path(src_dir), pathlib.Path(dst_dir)
    dst.mkdir(parents=True, exist_ok=True)
    if not stems:
        stems = sorted(p.stem for p in src.glob("trans_*.png")
                       if any(k in p.stem for k in
                              ("marble", "dirt", "rock")))
    report = {}
    for stem in stems:
        arr = np.asarray(Image.open(src / f"{stem}.png")
                         .convert("RGBA")).astype(np.float32)
        result, stats = transform(arr, do_marble='marble' in stem,
            do_dirt='dirt' in stem, do_rock='rock' in stem)
        save_rgba(result, dst / f"{stem}.png")
        report[stem] = stats
    (dst.parent / "metrics-transitions.json").write_text(
        json.dumps(report, indent=1))
    print(f"transformed {len(report)} transition copies -> {dst}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
