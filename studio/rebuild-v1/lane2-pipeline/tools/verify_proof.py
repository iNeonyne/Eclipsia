#!/usr/bin/env python3
"""Verify a proof PNG: exact size, non-blank (stddev + unique colours)."""
import sys
from pathlib import Path

def main(path):
    from PIL import Image
    import statistics
    im = Image.open(path).convert("RGB")
    px = list(im.resize((320, 180)).getdata())
    lum = [0.299 * r + 0.587 * g + 0.114 * b for r, g, b in px]
    uniq = len(set(px))
    sd = statistics.pstdev(lum)
    ok = im.size == (1280, 720) and sd > 5.0 and uniq > 50
    print(f"{'PASS' if ok else 'FAIL'} {path} size={im.size} "
          f"luminance_stddev={sd:.2f} unique_colours_320x180={uniq} "
          f"bytes={Path(path).stat().st_size}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
