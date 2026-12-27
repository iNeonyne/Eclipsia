#!/usr/bin/env python3
"""Measured QC for Ch1 256-PPU candidates. Maker-side checks only;
final still requires independent consistency/QC/playtest.
Read-only by default (safe in run_validators --all);
--write-evidence regenerates Docs contact sheets + ch1-256-qc.json.

Coverage (2026-12-27 code-team fix): scans EVERY PNG in both
Production256 pair trees (Presentation + Resources), registered in
manifest_256.json or not, plus every runtime-wired sheet
(ProductionArt CharSpec Sheet/FxSheet, ElyraSprite body/shard).
Previously only manifest entries were scanned, so the Elyra C
hood-off + white-shard sheets (on disk, runtime-wired, unregistered)
were invisible; they are now pixel-QC'd AND reported as a registry
FAIL until the art/integrator owner registers them in the manifest
(that edit is outside validator code). Candidate != final.

Memory: pixel stats are streamed in row chunks with exact integer
predicates. The previous stats() built list(im.getdata()) +
an opaque-tuple list + set(opaque) per sheet; on a 4608x6144
cast256 sheet (28.3M px) that is multiple GB of Python tuples and
the validator was OOM-killed (exit 137) before printing a verdict.
Thresholds/predicates below are unchanged -- same measurements,
bounded memory. Mutation proof: test_validators.py
Production256ScanTests (synthetic semi-alpha/magenta/purple/red
pixels must be counted; empty CHAR cell must fail).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw

import production256_scan as scan256

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRES = os.path.join(ROOT, "Assets/Presentation/Production256")
RES = os.path.join(ROOT, "Assets/Resources/Production256")
DOCS = os.path.join(ROOT, "Docs")

# Unchanged QC thresholds (percent of opaque pixels).
MAGENTA_MAX_PCT = 0.05
VIVID_PURPLE_MAX_PCT = 0.5
BRIGHT_RED_MAX_PCT = 0.5


def _predicates(r, g, b):
    """Exact legacy predicates on int arrays/scalars r,g,b."""
    magenta = (r > 110) & (g < 95) & (b > 80) & (r - g > 65) & (b - g > 35)
    vivid_purple = (b > 120) & (r > 80) & (g < 90) & (b - g > 60)
    bright_red = (r > 200) & (g < 70) & (b < 70)
    return magenta, vivid_purple, bright_red


def stats(im, chunk_rows=256):
    """Exact opaque/semi/magenta/purple/red/colour counts, streamed.

    im: PIL RGBA image (any size). Returns the same dict shape the
    legacy getdata() implementation returned.
    """
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    opaque = semi = magenta = vivid_purple = bright_red = 0
    colours = set()
    try:
        import numpy as np
    except ImportError:
        np = None
    if np is not None:
        arr = np.asarray(im)
        for y0 in range(0, arr.shape[0], chunk_rows):
            chunk = arr[y0:y0 + chunk_rows].astype(np.int16)
            a = chunk[:, :, 3]
            is_opaque = a == 255
            opaque += int(is_opaque.sum())
            semi += int(((a > 0) & (a < 255)).sum())
            if is_opaque.any():
                r = chunk[:, :, 0][is_opaque]
                g = chunk[:, :, 1][is_opaque]
                b = chunk[:, :, 2][is_opaque]
                m, v, br = _predicates(r, g, b)
                magenta += int(m.sum()); vivid_purple += int(v.sum())
                bright_red += int(br.sum())
                packed = ((r.astype(np.uint32) << 16)
                          | (g.astype(np.uint32) << 8)
                          | b.astype(np.uint32))
                colours.update(np.unique(packed).tolist())
    else:  # stdlib/PIL fallback: same predicates, chunk by chunk
        for y0 in range(0, im.height, chunk_rows):
            strip = im.crop((0, y0, im.width, min(im.height, y0 + chunk_rows)))
            for r, g, b, a in strip.getdata():
                if a == 255:
                    opaque += 1
                    colours.add((r, g, b))
                    magenta += (r > 110 and g < 95 and b > 80
                                and r - g > 65 and b - g > 35)
                    vivid_purple += (b > 120 and r > 80 and g < 90
                                     and b - g > 60)
                    bright_red += (r > 200 and g < 70 and b < 70)
                elif a:
                    semi += 1
    n = max(1, opaque)
    return {"opaque_px": opaque, "semi_alpha": semi,
            "magenta_pct": round(100 * magenta / n, 3),
            "vivid_purple_pct": round(100 * vivid_purple / n, 3),
            "bright_red_pct": round(100 * bright_red / n, 3),
            "colours": len(colours)}


def empty_body_cells(im, entry):
    """CHAR_* body sheets: every direction x frame cell must contain
    opaque body pixels. An empty cell is a missing direction/frame,
    however good the rest of the sheet is. VFX/CRY layers are exempt
    (idle FX cells may legitimately be empty). Returns [(row, col)]
    with row names where declared."""
    name = entry.get("name", "")
    cell = entry.get("cell_px")
    if not name.startswith("CHAR_") or not cell:
        return []
    cw, ch = cell
    if im.width % cw or im.height % ch:
        return []  # geometry fail already reported by the scan
    alpha = im.convert("RGBA").getchannel("A") if im.mode != "RGBA" \
        else im.getchannel("A")
    rows = entry.get("rows_top_to_bottom") or list(range(im.height // ch))
    cols = entry.get("cols_left_to_right") or list(range(im.width // cw))
    empty = []
    try:
        import numpy as np
        a = np.asarray(alpha) == 255
        for ri in range(im.height // ch):
            for ci in range(im.width // cw):
                if not a[ri * ch:(ri + 1) * ch, ci * cw:(ci + 1) * cw].any():
                    empty.append((rows[ri], cols[ci]))
    except ImportError:
        for ri in range(im.height // ch):
            for ci in range(im.width // cw):
                cell_im = alpha.crop((ci * cw, ri * ch,
                                      (ci + 1) * cw, (ri + 1) * ch))
                if cell_im.getextrema()[1] != 255:
                    empty.append((rows[ri], cols[ci]))
    return empty


def android_max_texture_size(meta_text):
    """Android platformSettings maxTextureSize, or None if absent."""
    m = re.search(r"buildTarget: Android\b.*?maxTextureSize:\s*(\d+)",
                  meta_text, re.S)
    return int(m.group(1)) if m else None


def canvas_cap_fails(root=ROOT):
    """Canvas vs Android cap (2026-12-27, Agent B): Unity caps the
    LARGEST dimension at the Android maxTextureSize, so a 6144-high
    cast sheet capped at 3072 ships at half density (~128 effective
    PPU, not 256) even though ASTC format checks pass. Fail every
    top-level Production256 sheet (both pair copies; Ground/ is the
    ground-overhaul contract, excluded) whose canvas exceeds its
    Android cap. Fix is a density decision (split sheets / raise cap
    with device proof / accept+document), never silent downscale."""
    fails = []
    for rel in (scan256.PRES_REL, scan256.RES_REL):
        folder = os.path.join(root, rel)
        if not os.path.isdir(folder):
            continue
        for fn in sorted(os.listdir(folder)):
            if not fn.lower().endswith(".png"):
                continue
            path = os.path.join(folder, fn)
            meta = path + ".meta"
            if not os.path.exists(meta):
                fails.append(f"{rel}/{fn}: missing .meta "
                             "(Android cap unverifiable)")
                continue
            with open(meta, errors="ignore") as fh:
                cap = android_max_texture_size(fh.read())
            if cap is None:
                fails.append(f"{rel}/{fn}: no Android maxTextureSize "
                             "in .meta (cap unverifiable)")
                continue
            with Image.open(path) as im:
                w, h = im.size
            if max(w, h) > cap:
                fails.append(
                    f"{rel}/{fn}: canvas {w}x{h} exceeds Android "
                    f"maxTextureSize {cap} (Unity downscales largest "
                    f"dimension; effective density ~"
                    f"{256 * cap // max(w, h)} PPU, not 256)")
    return fails


def audit(root=ROOT):
    """(fails, report, scan) -- registry/geometry/pair/meta from the
    shared scan + pixel QC for every disk sheet in the pair trees."""
    result = scan256.scan(root)
    fails = list(result["fails"]) + canvas_cap_fails(root)
    report = {}
    pres = os.path.join(root, scan256.PRES_REL)
    for name, entry in sorted(result["scan_entries"].items()):
        p = os.path.join(pres, name + ".png")
        if not os.path.exists(p):
            continue  # missing-pair fail already recorded by scan
        with Image.open(p) as im:
            im.load()
            s = stats(im)
            report[name] = s
            if s["semi_alpha"]:
                fails.append(f"{name}: semi-alpha {s['semi_alpha']}")
            if s["magenta_pct"] > MAGENTA_MAX_PCT:
                fails.append(f"{name}: magenta residue {s['magenta_pct']}%")
            if s["vivid_purple_pct"] > VIVID_PURPLE_MAX_PCT:
                fails.append(f"{name}: vivid purple {s['vivid_purple_pct']}%")
            if s["bright_red_pct"] > BRIGHT_RED_MAX_PCT:
                fails.append(f"{name}: bright red {s['bright_red_pct']}%")
            if s["opaque_px"] == 0:
                fails.append(f"{name}: fully transparent")
            for row, col in empty_body_cells(im, entry):
                fails.append(f"{name}: empty body cell row={row} col={col} "
                             "(missing direction/frame)")
    return fails, report, result


def main():
    fails, report, result = audit()
    names = sorted(report)
    print(f"scanned {len(names)} Production256 sheets "
          f"({len(result['entries'])} manifest-registered, "
          f"{len(result['unregistered'])} unregistered "
          f"{result['unregistered']}, "
          f"{len(result['runtime_stems'])} runtime-wired); "
          "candidate != final")
    if "--write-evidence" not in sys.argv:
        if fails:
            print(f"FAIL {len(fails)}")
            for f in fails:
                print(" -", f)
        else:
            print(f"PASS {len(names)} assets, 0 fails")
        return 1 if fails else 0
    # contact sheets: white / dark / marble / battlefield + grayscale
    bgs = {"white": (245, 243, 238), "dark": (32, 28, 40),
           "marble": (226, 222, 214), "battlefield": (104, 92, 70)}
    rows = (len(names) + 3) // 4
    for bg_name, bg in bgs.items():
        sheet = Image.new("RGB", (1600, rows * 400), bg)
        d = ImageDraw.Draw(sheet)
        for i, name in enumerate(names):
            im = Image.open(os.path.join(PRES, name + ".png")).convert("RGBA")
            im.thumbnail((380, 340))
            x, y = (i % 4) * 400 + 10, (i // 4) * 400 + 10
            sheet.paste(im, (x + (380 - im.width) // 2, y), im)
            d.text((x, y + 352), name, fill=(128, 128, 128))
        sheet.save(os.path.join(DOCS, f"ch1-256-contact-{bg_name}.png"))
    # 3x3 tile repeat (iso lattice offsets)
    tiles = [n for n in names if n.startswith("TIL_")]
    tile_rows = (len(tiles) + 1) // 2
    sheet = Image.new("RGB", (1600, tile_rows * 540), (40, 38, 44))
    d = ImageDraw.Draw(sheet)
    for ti, name in enumerate(tiles):
        im = Image.open(os.path.join(PRES, name + ".png")).convert("RGBA")
        small = im.resize((256, 128), Image.NEAREST)
        ox, oy = (ti % 2) * 800 + 60, (ti // 2) * 540 + 40
        for r in range(3):
            for c in range(3):
                sheet.paste(small, (ox + c * 128 + r * 128, oy + r * 64 - c * 64 + 128), small)
        d.text((ox, oy + 470), name + " 3x3", fill=(220, 220, 220))
    sheet.save(os.path.join(DOCS, "ch1-256-tiles-3x3.png"))
    with open(os.path.join(DOCS, "ch1-256-qc.json"), "w") as f:
        json.dump({"fails": fails, "assets": report,
                   "unregistered": result["unregistered"],
                   "status": "candidate"}, f, indent=2)
    for name in names:
        print(name, report[name])
    if fails:
        print(f"FAIL {len(fails)}")
        for f in fails:
            print(" -", f)
    else:
        print(f"PASS {len(names)} assets, 0 fails")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
