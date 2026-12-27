#!/usr/bin/env python3
"""Split a cast256 sheet into Android-cap-safe parts (candidate).

Why: cast256 sheets are 8 direction rows x 7/9 action cols of
512x768 cells = 3584/4608 x 6144 px. Their Android importer cap is
maxTextureSize 3072 (ASTC), and Unity caps the LARGEST dimension, so
the whole sheet imports at half size = ~128 effective PPU, not 256
(validate_ch1_art256.canvas_cap_fails). Raising the cap to 6144/8192
was rejected as the default: many Android GPUs cap textures at 4096,
and resident memory doubles per sheet with no device proof.

Contract (loader: ProductionArt.SheetCell split path):
- Cells are repacked row-major (index = row*cols + col, row 0 = S)
  into parts of at most 6 cell-cols x 4 cell-rows = 3072x3072 px,
  i.e. every part canvas <= the 3072 Android cap on BOTH axes, so
  no import downscale occurs and cells stay 512x768 = 256 PPU.
- Part count: NPC 56 cells -> 3 parts (24/24/8), enemy/boss/FX
  72 cells -> 3 parts (24/24/24), Elyra/shards 48 cells -> 2 parts.
- Part stems: <SheetStem without _256>_P<n>_256, written to the
  Resources runtime tree (and byte-identical to the Presentation
  pair tree only while that tree still exists -- a parallel dedupe
  removed it 2026-12-27), .meta cloned
  from the source sheet (same Android ASTC/cap/pivot/PPU) with a
  fresh deterministic GUID.
- Registration: manifest_256.json (both copies) + naming manifest
  pairs. The source sheet is NOT deleted (delete = Neonyne gate);
  it stays as the authoring source until the integrator retires it,
  so canvas_cap_fails keeps flagging the source truthfully while
  the loader reads only the parts.
- Pixel identity: parts are exact cell crops of the source; the
  --verify mode reassembles and byte-compares every cell.

Usage:
  python3 split_cast256_sheet.py CHAR_Nia_Sheet_256 --cols 7
  python3 split_cast256_sheet.py CHAR_Nia_Sheet_256 --cols 7 --verify
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRES = ROOT / "Assets/Presentation/Production256"
RES = ROOT / "Assets/Resources/Production256"
CELL_W, CELL_H = 512, 768
PART_COLS, PART_ROWS = 6, 4          # 3072 x 3072 px max part
CELLS_PER_PART = PART_COLS * PART_ROWS
ANDROID_CAP = 3072


def part_stem(sheet: str, part: int) -> str:
    assert sheet.endswith("_256"), sheet
    return f"{sheet[:-4]}_P{part}_256"


def part_count(cols: int) -> int:
    cells = 8 * cols
    return (cells + CELLS_PER_PART - 1) // CELLS_PER_PART


def part_canvas(cols: int, part: int) -> tuple[int, int]:
    cells = min(CELLS_PER_PART, 8 * cols - part * CELLS_PER_PART)
    rows = (cells + PART_COLS - 1) // PART_COLS
    return (PART_COLS * CELL_W, rows * CELL_H)


def split(sheet: str, cols: int) -> list[str]:
    src = RES / f"{sheet}.png"
    im = Image.open(src).convert("RGBA")
    assert im.size == (cols * CELL_W, 8 * CELL_H), (sheet, im.size)
    meta_text = (RES / f"{sheet}.png.meta").read_text()
    stems = []
    for part in range(part_count(cols)):
        pw, ph = part_canvas(cols, part)
        assert max(pw, ph) <= ANDROID_CAP, (pw, ph)
        canvas = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        for local in range(CELLS_PER_PART):
            index = part * CELLS_PER_PART + local
            if index >= 8 * cols:
                break
            row, col = divmod(index, cols)
            cell = im.crop((col * CELL_W, row * CELL_H,
                            (col + 1) * CELL_W, (row + 1) * CELL_H))
            lx, ly = local % PART_COLS, local // PART_COLS
            canvas.paste(cell, (lx * CELL_W, ly * CELL_H))
        stem = part_stem(sheet, part)
        stems.append(stem)
        folders = [RES] + ([PRES] if (PRES / "manifest_256.json").exists() else [])
        for folder in folders:
            out = folder / f"{stem}.png"
            canvas.save(out, optimize=True)
            guid = hashlib.md5(
                f"eclipsia-cast256-split:{out.relative_to(ROOT)}"
                .encode()).hexdigest()
            meta = re.sub(r"^guid: [0-9a-f]+", f"guid: {guid}",
                          meta_text, count=1, flags=re.M)
            meta = meta.replace(f"{sheet}_0", f"{stem}_0")
            meta = re.sub(r"(width: )\d+", rf"\g<1>{pw}", meta, count=1)
            meta = re.sub(r"(height: )\d+", rf"\g<1>{ph}", meta, count=1)
            (folder / f"{stem}.png.meta").write_text(meta)
    register(sheet, cols, stems)
    return stems


def register(sheet: str, cols: int, stems: list[str]) -> None:
    for folder in [f for f in (PRES, RES)
                   if (f / "manifest_256.json").exists()]:
        path = folder / "manifest_256.json"
        data = json.loads(path.read_text())
        names = {a["name"] for a in data["assets"]}
        for part, stem in enumerate(stems):
            if stem in names:
                continue
            pw, ph = part_canvas(cols, part)
            data["assets"].append({
                "name": stem,
                "category": "cast256-split-candidate",
                "canvas_px": [pw, ph],
                "world_units": [pw / 256, ph / 256],
                "pivot": [0.5, 0.1667],
                "legacy_subject": sheet,
                "status": "candidate",
                "resources_key": f"Production256/{stem}",
                "cell_px": [CELL_W, CELL_H],
                "split_of": sheet,
                "split_part": part,
                "split_cols": cols,
                "note": "Row-major cell repack, <=3072px both axes "
                        "so Android import keeps 256 PPU; loader "
                        "ProductionArt split path. Source sheet "
                        "retained until delete gate.",
            })
        path.write_text(json.dumps(data, indent=1) + "\n")
    naming_path = ROOT / "Tools/asset_naming_manifest.json"
    naming = json.loads(naming_path.read_text())
    have = {e["path"] for e in naming["newAssets"]}
    prefix = sheet.split("_", 1)[0]
    for stem in stems:
        rels = [f"Assets/Resources/Production256/{stem}.png"]
        if (PRES / "manifest_256.json").exists():
            rels.insert(0, f"Assets/Presentation/Production256/{stem}.png")
        for rel in rels:
            if rel in have:
                continue
            naming["newAssets"].append({
                "path": rel, "prefix": prefix, "ppuTier": 256,
                "declaredWorldHeight": 3.0, "status": "candidate",
                "pairId": stem,
            })
    naming_path.write_text(json.dumps(naming, indent=1) + "\n")


def verify(sheet: str, cols: int) -> list[str]:
    """Reassemble parts and byte-compare every cell to the source."""
    fails = []
    src = Image.open(RES / f"{sheet}.png").convert("RGBA")
    for part in range(part_count(cols)):
        stem = part_stem(sheet, part)
        if (PRES / f"{stem}.png").exists():
            if (PRES / f"{stem}.png").read_bytes() != \
                    (RES / f"{stem}.png").read_bytes():
                fails.append(f"{stem}: pair copies differ")
        im = Image.open(RES / f"{stem}.png").convert("RGBA")
        if im.size != part_canvas(cols, part):
            fails.append(f"{stem}: canvas {im.size} != "
                         f"{part_canvas(cols, part)}")
        if max(im.size) > ANDROID_CAP:
            fails.append(f"{stem}: canvas {im.size} exceeds cap")
        meta = (RES / f"{stem}.png.meta").read_text()
        m = re.search(r"buildTarget: Android.*?maxTextureSize:\s*(\d+)",
                      meta, re.S)
        if not m or int(m.group(1)) < max(im.size):
            fails.append(f"{stem}: Android cap below canvas")
        for local in range(CELLS_PER_PART):
            index = part * CELLS_PER_PART + local
            if index >= 8 * cols:
                break
            row, col = divmod(index, cols)
            want = src.crop((col * CELL_W, row * CELL_H,
                             (col + 1) * CELL_W, (row + 1) * CELL_H))
            lx, ly = local % PART_COLS, local // PART_COLS
            got = im.crop((lx * CELL_W, ly * CELL_H,
                           (lx + 1) * CELL_W, (ly + 1) * CELL_H))
            if want.tobytes() != got.tobytes():
                fails.append(f"{stem}: cell row{row} col{col} differs")
    return fails


def memory_report(sheet: str, cols: int) -> str:
    """ASTC 4x4 = 1 byte/px resident estimate, source vs parts."""
    src_px = cols * CELL_W * 8 * CELL_H
    cap = ANDROID_CAP
    scale = min(1.0, cap / max(cols * CELL_W, 8 * CELL_H))
    down_px = int(cols * CELL_W * scale) * int(8 * CELL_H * scale)
    parts_px = sum(part_canvas(cols, p)[0] * part_canvas(cols, p)[1]
                   for p in range(part_count(cols)))
    mib = 1048576
    return (f"{sheet}: source {cols*CELL_W}x{8*CELL_H} "
            f"({src_px/mib:.1f} MiB ASTC4x4 at full density); "
            f"Android-capped import ~{down_px/mib:.1f} MiB at "
            f"~{256*scale:.0f} effective PPU; split parts "
            f"{parts_px/mib:.1f} MiB resident if all parts loaded "
            f"at true 256 PPU "
            f"({part_count(cols)} parts, padding "
            f"{(parts_px-src_px)/mib:.1f} MiB)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("sheet")
    ap.add_argument("--cols", type=int, required=True)
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    if not args.verify:
        stems = split(args.sheet, args.cols)
        print("wrote", ", ".join(stems))
    fails = verify(args.sheet, args.cols)
    print(memory_report(args.sheet, args.cols))
    if fails:
        print("VERIFY FAIL"); [print(" -", f) for f in fails]
        return 1
    print("VERIFY PASS: every cell byte-identical, "
          "all part canvases <= Android cap")
    return 0


if __name__ == "__main__":
    sys.exit(main())
