#!/usr/bin/env python3
"""Frame-line removal transform (ground fix round 2, Maker A).

Root cause (measured 2026-12-27): the black inset frame on
cobble/marble is NOT in the base or transition tiles. It is
`decal_contact_ao_<dir>_a.png`: a solid RGB(35,32,28), alpha-255
stipple band along the soft cell's edge next to a built material
(GroundField.OverlayName: IsSoft centre + IsBuilt neighbour).
When the boundary-ownership transition paints the built material
as a tongue INTO that soft cell, the AO band at the cell edge
cuts straight across the tongue -> a straight black rectangle
inset from the material region edge (S1/S2/shelf).

This transform operates on COPIES only:
  contact AO : recolour warm-neutral, alpha capped at 64 at the
               edge and decaying inward (exp falloff), stipple
               thinned with distance. Contact shading remains;
               the hard black line cannot form.
  road edge  : same falloff, alpha capped at 120, colour kept
               (grass verge art), so it cannot frame a tongue.
Alpha outside the original stipple mask stays 0; tile size and
diamond alpha silhouette are unchanged, so edge tessellation is
preserved (see proofs/edge-continuity.json).

Pair with the GroundField suppression rule in
specs/INTEGRATOR-SPEC.md (skip contact AO when the transition
foreign material is built) for full removal.

Usage: frame_fix.py SRC_DIR DST_DIR
"""
import hashlib
import pathlib
import sys

import numpy as np
from PIL import Image

AO_CAP = 64.0
AO_COLOUR = np.array([46.0, 40.0, 34.0])
ROAD_CAP = 120.0
FALLOFF = 0.05  # ground units (1 unit = 1 cell)


def ground_coords(shape=(256, 512)):
    """Per-pixel ground offsets gx, gy in [-0.5, 0.5]."""
    h, w = shape
    px = (np.arange(w) + 0.5 - w / 2) / (w / 2)
    py = (h / 2 - np.arange(h) - 0.5) / (h / 2) * 0.5
    dx, dy = np.meshgrid(px, py)
    return dx / 2 + dy, dy - dx / 2


def edge_distance(direction, gx, gy):
    """Distance inward from the named cell edge, ground units."""
    return {
        "e": 0.5 - gx, "w": gx + 0.5,
        "n": 0.5 - gy, "s": gy + 0.5,
    }[direction]


def hash01(shape, seed):
    h = np.arange(shape[0] * shape[1], dtype=np.uint64).reshape(shape)
    h = (h * np.uint64(2654435761) + np.uint64(seed * 40503)) \
        & np.uint64(0xFFFFFFFF)
    h ^= h >> np.uint64(13)
    h = (h * np.uint64(1274126177)) & np.uint64(0xFFFFFFFF)
    return ((h >> np.uint64(8)) & np.uint64(0xFFFF)) / 65535.0


def transform(im, direction, cap, recolour=None, seed=7):
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    gx, gy = ground_coords(a.shape[:2])
    dist = np.clip(edge_distance(direction, gx, gy), 0.0, None)
    mask = a[:, :, 3] > 10
    # Thin the stipple as it leaves the edge: dense at the wall
    # foot, sparse flecks inward. Deterministic per tile.
    keep = hash01(a.shape[:2], seed) < np.clip(1.05 - dist * 3.2,
                                               0.12, 1.0)
    alpha = cap * np.exp(-dist / FALLOFF)
    alpha = np.where(mask & keep, alpha, 0.0)
    out = a.copy()
    if recolour is not None:
        out[:, :, :3] = recolour
    out[:, :, 3] = alpha
    # Fully transparent pixels: zero RGB too (no colour bleed in
    # atlas filtering).
    out[alpha < 1.0] = 0
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"),
                           "RGBA")


def main(src_dir, dst_dir):
    src, dst = pathlib.Path(src_dir), pathlib.Path(dst_dir)
    dst.mkdir(parents=True, exist_ok=True)
    done = []
    for path in sorted(src.glob("decal_contact_ao_*.png")):
        direction = path.stem.split("_")[-2]
        seed = int(hashlib.md5(path.stem.encode()).hexdigest()[:4],
                   16)
        transform(Image.open(path), direction, AO_CAP,
                  AO_COLOUR, seed).save(dst / path.name)
        done.append(path.name)
    for path in sorted(src.glob("decal_road_edge_*.png")):
        direction = path.stem.split("_")[-2]
        seed = int(hashlib.md5(path.stem.encode()).hexdigest()[:4],
                   16)
        transform(Image.open(path), direction, ROAD_CAP,
                  None, seed).save(dst / path.name)
        done.append(path.name)
    print(f"transformed {len(done)} decals -> {dst}")
    for name in done:
        print(" ", name)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1], sys.argv[2]))
