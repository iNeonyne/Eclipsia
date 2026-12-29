#!/usr/bin/env python3
"""Finalize guards (mirrored in build_elyra_cycle22_a.py build_dir):
frame padding, halo top pad, back-core dilation (scarf cannot hide
spine), composite fragment bridge, death f2 floating-blob removal,
body grounding to feet line. Re-emits affected composites/cells in
exact MC order. Idempotent."""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree
import importlib.util

ROOT = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "b", os.path.join(ROOT, "build_elyra_cycle22_a.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
DIRS = b.DIRS; STATES = b.STATES; MC = b.MC_ORDER
YY, XX = b.YY, b.XX

def load(p):
    return b.load(p)

def save(a, p):
    b.save(b.snap(a), p)

changed = 0
MARKER = os.path.join(ROOT, ".finalize_v7_done")
V2 = not os.path.exists(MARKER)
for state, nf in STATES.items():
    for d in DIRS:
        for f in range(nf):
            base = f"elyra_{state}_{d}_f{f}"
            layers = {k: load(os.path.join(ROOT, state, d, "layers",
                                           f"{base}_{k}_512x768.png"))
                      for k in MC}
            orig = {k: v.copy() for k, v in layers.items()}
            if V2 and state == "death" and f >= 2:
                layers["halo"] = b.shift(layers["halo"],
                                         DIRS.index(d) * 3 - 10, DIRS.index(d) % 3)
            if V2 and state == "walk" and d in b.BACK:
                # scarf parts around spine core (window), spine visible
                core_m = ndimage.binary_dilation(
                    layers["core"][..., 3] > 0, iterations=4)
                win = core_m & (YY > 190) & (YY < 440)
                layers["scarf"][win] = 0
                # spine recentre (hip sway must not push core out of
                # upper-central band)
                cm = layers["core"][..., 3] > 0
                if cm.any():
                    ccx = float(np.where(cm)[1].mean())
                    layers["core"] = b.shift(layers["core"],
                                             int(round(262 - ccx)), 0)
            if V2 and state == "death" and f == 2:
                for k in ("body", "scarf"):
                    layers[k][YY < 235] = 0
            if V2 and state == "death" and f >= 1:
                # grounding extension reads as dark boot/shin, no stripes
                bd = layers["body"].astype(int)
                m = (bd[..., 3] > 0) & (YY > 706)
                bd[m] = (30, 28, 36, 255)
                layers["body"] = b.snap(np.clip(bd, 0, 255).astype(np.uint8))
            # death f2 floating blob above head
            if state == "death" and f == 2:
                for k in ("body", "scarf"):
                    layers[k][YY < 165] = 0
            if V2 and d in b.BACK and (layers["core"][..., 3] > 0).any():
                # undo repeated dilation: spine back to narrow segments
                cm = ndimage.binary_erosion(layers["core"][..., 3] > 0,
                                            iterations=5)
                layers["core"][~cm] = 0
            # back core dilation so scarf lag cannot hide spine
            if d in b.BACK and (layers["core"][..., 3] > 0).any():
                core = layers["core"]
                m = core[..., 3] > 0
                dil = ndimage.binary_dilation(m, iterations=3) & ~m
                # nearest core colour
                _, idx = ndimage.distance_transform_edt(
                    ~m, return_indices=True)
                core[dil] = core[idx[0][dil], idx[1][dil]]
                layers["core"] = b.snap(core)
            # body grounding: extend low columns to feet line
            body = layers["body"]
            op = body[..., 3] > 0
            if op.any():
                bottom = int(np.where(op)[0].max() + 1)
                if bottom < 724:
                    for x in range(body.shape[1]):
                        col = np.where(op[:, x])[0]
                        if len(col) and col.max() > 620:
                            y0 = col.max()
                            body[y0 + 1:734, x] = (34, 32, 40, 255)
                    layers["body"] = b.snap(body)
            # halo top padding
            halo = layers["halo"]; hop = halo[..., 3] > 0
            if hop.any():
                top = int(np.where(hop)[0].min())
                if top < 8:
                    layers["halo"] = b.shift(halo, 0, 8 - top)
            # composite fragment bridge (body ribbon under fragment)
            for _ in range(6):
                comp = b.composite(layers); cop = comp[..., 3] > 0
                lab, n = ndimage.label(cop)
                if n <= 1:
                    break
                sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
                main = int(np.argmax(sizes)) + 1
                halo_m = layers["halo"][..., 3] > 0
                main_pts = np.argwhere(lab == main)
                tree = cKDTree(main_pts[:, ::-1].astype(float))
                drew = False
                im = Image.fromarray(layers["body"]); dr = ImageDraw.Draw(im)
                for i in range(1, n + 1):
                    if i == main or sizes[i - 1] < 200:
                        continue
                    m = lab == i
                    if (m & halo_m).sum() > 0.3 * sizes[i - 1]:
                        continue
                    pts = np.argwhere(m)
                    dist, idx = tree.query(pts[:, ::-1].astype(float))
                    j = int(np.argmin(dist))
                    if dist[j] <= 70:
                        y0, x0 = pts[j]; y1, x1 = main_pts[idx[j]]
                        dr.line([(int(x0), int(y0)), (int(x1), int(y1))],
                                fill=(42, 39, 50, 255), width=5)
                        drew = True
                layers["body"] = b.snap(np.array(im))
                if not drew:
                    break
            # frame padding guard (6px sides/top, bottom feet line kept)
            for k in MC:
                lay = layers[k]
                lay[:6, :] = 0; lay[:, :6] = 0; lay[:, -6:] = 0
                layers[k] = lay
            if any(not np.array_equal(layers[k], orig[k]) for k in MC):
                changed += 1
                for k in MC:
                    save(layers[k], os.path.join(
                        ROOT, state, d, "layers", f"{base}_{k}_512x768.png"))
                    save(b.cell_of(layers[k]), os.path.join(
                        ROOT, state, d, "layers", f"{base}_{k}_256x384.png"))
                save(b.composite(layers),
                     os.path.join(ROOT, state, d, base + "_512x768.png"))
                cell_layers = {k: b.cell_of(layers[k]) for k in MC}
                save(b.composite_cell(cell_layers),
                     os.path.join(ROOT, state, d, base + "_256x384.png"))
open(MARKER, "w").write("v2\n")
print("frames changed", changed)
