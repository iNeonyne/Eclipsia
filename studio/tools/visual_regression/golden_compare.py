#!/usr/bin/env python3
"""Seeded visual-regression compare for Eclipsia (Stage B, adopted 2026-12-30).

Provenance: adapted from the existing self-test golden diff
(~/workspace/your_files/selftest/lane1-boot-render/golden_compare.py), which
already computes diff% with per-channel tolerance - it is NOT naive byte
equality. Per workflow-research item 8, that means REUSE, not a new tool:
no pixelmatch/odiff install. This copy lives in the repo so the gate is
self-contained; CLI and semantics are unchanged, plus optional --json.

diff% is regression EVIDENCE only, never a quality score and never art QC.
Baselines are owner-approved only (see studio/VISUAL-REGRESSION.md); this
tool deliberately has no --update-golden flag.

Usage:
  golden_compare.py GOLDEN.png ACTUAL.png [--threshold-pct 1.0]
                    [--channel-tolerance 8] [--diff-out diff.png] [--json OUT]

A pixel counts as "different" if any RGB channel differs by more than
--channel-tolerance (absorbs GPU/driver rounding). PASS (exit 0) if
diff_pct <= threshold, FAIL (exit 1) otherwise, exit 2 on usage/IO/size.
Requires Pillow.
"""
import argparse
import json
import sys

from PIL import Image


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("golden")
    ap.add_argument("actual")
    ap.add_argument("--threshold-pct", type=float, default=1.0,
                    help="max %% differing pixels to PASS (default 1.0)")
    ap.add_argument("--channel-tolerance", type=int, default=8,
                    help="per-channel delta ignored as noise (default 8)")
    ap.add_argument("--diff-out", default="",
                    help="optional path to write a red-highlight diff image")
    ap.add_argument("--json", default="", help="optional JSON evidence output")
    args = ap.parse_args()

    try:
        golden = Image.open(args.golden).convert("RGB")
        actual = Image.open(args.actual).convert("RGB")
    except Exception as e:  # noqa: BLE001
        print(f"ERROR cannot open image: {e}")
        return 2

    if golden.size != actual.size:
        print(f"FAIL size mismatch golden={golden.size} actual={actual.size}")
        return 2

    w, h = golden.size
    gp, apx = golden.load(), actual.load()
    tol = args.channel_tolerance
    diff_pixels = 0
    max_delta = 0
    diff_img = Image.new("RGB", (w, h)) if args.diff_out else None
    dp = diff_img.load() if diff_img else None

    for y in range(h):
        for x in range(w):
            g, a = gp[x, y], apx[x, y]
            d = max(abs(g[0] - a[0]), abs(g[1] - a[1]), abs(g[2] - a[2]))
            if d > max_delta:
                max_delta = d
            if d > tol:
                diff_pixels += 1
                if dp:
                    dp[x, y] = (255, 0, 0)
            elif dp:
                dp[x, y] = (g[0] // 3, g[1] // 3, g[2] // 3)

    total = w * h
    diff_pct = 100.0 * diff_pixels / total
    verdict = "PASS" if diff_pct <= args.threshold_pct else "FAIL"
    print(f"{verdict} diff_pct={diff_pct:.4f}% diff_pixels={diff_pixels}/{total} "
          f"max_channel_delta={max_delta} threshold_pct={args.threshold_pct} "
          f"channel_tolerance={tol} size={w}x{h} "
          f"(regression evidence only; not a quality score)")
    if diff_img:
        diff_img.save(args.diff_out)
        print(f"diff image: {args.diff_out}")
    if args.json:
        json.dump(dict(golden=args.golden, actual=args.actual, verdict=verdict,
                       diff_pct=diff_pct, diff_pixels=diff_pixels, total=total,
                       max_channel_delta=max_delta,
                       threshold_pct=args.threshold_pct,
                       channel_tolerance=tol, size=[w, h]),
                  open(args.json, "w"), indent=1)
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
