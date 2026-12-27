#!/usr/bin/env python3
"""Fix the 15 asset_pipeline QC warnings in city-world-assets/world-nature.

Diagnosis (2026-12-26): the vivid-purple pixels on 14 non-corruption assets
are magenta-key fringe, not authored shadow -- mean RGB ~(100,30,100),
~96% within 2px of transparency, green channel crushed. Fix: replace
fringe/residue edge pixels with the nearest clean opaque pixel colour
(alpha, silhouette, dimensions untouched).
14_corruption_spikes_variant_b: 13.12% vivid navy (church/route colour)
on a corruption asset. Fix: raise R toward B (R=max(R,0.85*B)) on the
navy-mask pixels only, so the variant reads purple like its base
07_corruption_spikes_cluster (2.19% navy) instead of navy.
07 itself is untouched: purple is correct there.
Single pass only: iterating erodes legitimate dark outlines (tested
2026-12-26, restored from backup). Guarded idempotent: despill is
skipped when vivid purple is already 0, so a second run changes 0px.
"""
import json, shutil
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation, distance_transform_edt

SRC = Path.home() / "workspace/your_files/city-world-assets/world-nature"
BACKUP = Path.home() / "workspace/your_files/city-world-assets-pre-qcfix-2026-12-26/world-nature"
DESPILL = [f"{n:02d}_" for n in (1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 15, 16)]
NAVY_FIX = "14_corruption_spikes_variant_b.png"
INTEGRATED = {  # byte-identical integrated copies of fixed sources
    "01_clean_stream_segment.png": "ENV_CleanStreamSegment_256.png",
    "02_wooden_footbridge.png": "ENV_WoodenFootbridge_256.png",
}
UNITY_DIRS = [Path.home() / "workspace/Eclipsia/Assets/Presentation/CityWorld256",
              Path.home() / "workspace/Eclipsia/Assets/Resources/CityWorld256"]


def despill(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    op = al >= 250
    vivid = op & (r > 90) & (b > 90) & (g < r * 0.65) & (g < b * 0.65)
    if not vivid.any():  # already fixed/clean: never re-erode outlines
        return a, 0
    edge = binary_dilation(~op, iterations=2)
    residue = op & edge & (np.abs(r - b) < 32) & (g < np.minimum(r, b) * 0.72) & (r > 42)
    mask = vivid | residue
    if not mask.any():
        return a, 0
    clean = op & ~mask
    _, idx = distance_transform_edt(~clean, return_indices=True)
    out = a.copy()
    ys, xs = np.where(mask)
    out[ys, xs, :3] = a[idx[0][ys, xs], idx[1][ys, xs], :3]
    return out, int(mask.sum())


def navy_to_purple(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    op = al >= 250
    navy = op & (b > 70) & (b > r * 1.5) & (g < b * 0.8) & (r < 90)
    out = a.copy().astype(int)
    out[..., 0] = np.where(navy, np.maximum(r, np.round(b * 0.85).astype(int)), r)
    return out.astype(np.uint8), int(navy.sum())


def metrics(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    op = al >= 250
    purple = int((op & (r > 90) & (b > 90) & (g < r * 0.65) & (g < b * 0.65)).sum())
    navy = int((op & (b > 70) & (b > r * 1.5) & (g < b * 0.8) & (r < 90)).sum())
    return purple, navy, int(op.sum())


def main():
    BACKUP.mkdir(parents=True, exist_ok=True)
    for p in sorted(SRC.glob("*.png")):
        if "contact" in p.name:
            continue
        if not (BACKUP / p.name).exists():
            shutil.copy2(p, BACKUP / p.name)
    total = 0
    for p in sorted(SRC.glob("*.png")):
        if "contact" in p.name:
            continue
        a = np.asarray(Image.open(p).convert("RGBA"))
        if p.name[:3] in DESPILL:
            out, n = despill(a)
        elif p.name == NAVY_FIX:
            out, n = navy_to_purple(a)
        else:
            continue
        assert out.shape == a.shape and (out[..., 3] == a[..., 3]).all()
        if n:
            Image.fromarray(out).save(p, optimize=True)
        total += n
        print(f"{p.name}: changed {n}px purple/navy/opaque={metrics(out)}")
        if p.name in INTEGRATED and n:
            for d in UNITY_DIRS:
                shutil.copy2(p, d / INTEGRATED[p.name])
                print(f"  integrated copy -> {d.name}/{INTEGRATED[p.name]}")
    # refresh measured fields in the set manifest (status stays candidate)
    mf = SRC / "manifest.json"
    doc = json.loads(mf.read_text())
    for e in doc["assets"]:
        a = np.asarray(Image.open(SRC / e["file"]).convert("RGBA"))
        purple, navy, opaque = metrics(a)
        e["vivid_purple_px"] = purple
        e["vivid_purple_pct_opaque"] = round(100 * purple / max(opaque, 1), 3)
        e["vivid_navy_px"] = navy
        e["vivid_navy_pct_opaque"] = round(100 * navy / max(opaque, 1), 3)
        e["opaque_px"] = opaque
    doc["palette_fix_2026_12_26"] = (
        "magenta-key fringe despilled on 14 non-corruption assets; "
        "14_corruption_spikes_variant_b navy->purple; alpha/dimensions "
        "unchanged; still candidate, not final (independent QC pending)")
    mf.write_text(json.dumps(doc, indent=2))
    print(f"total changed px: {total}; manifest refreshed: {mf}")


if __name__ == "__main__":
    main()
