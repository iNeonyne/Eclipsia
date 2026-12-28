#!/usr/bin/env python3
"""Q-4 prep: split Elyra body + white-shard sheets into <=3072 parts.

Read-only against the live project: sources are opened, never written.
Parts + cloned .meta files land in ./parts/ next to this script, byte-for-
byte what Tools/split_cast256_sheet.py would write into
Assets/Resources/Production256/ (same cell repack, same PIL save settings,
same meta transforms, same deterministic GUID formula keyed on the eventual
Resources path), so the integrator can either copy parts/ verbatim or re-run
the live tool and diff. Registration (manifest_256.json /
asset_naming_manifest.json) is NOT done here -- see PATCH-PLAN.md.

Contract (Docs/CAST256-DENSITY-SPLIT.md): 8 rows x 6 cols of 512x768 cells
(3072x6144 source, Android cap 3072 caps largest dim -> ~128 effective PPU),
repacked row-major (index = row*6 + col, row 0 = S) into parts of
6x4 cells = 3072x3072. Elyra/shards: 48 cells -> 2 full parts, zero padding.
Part 0 = rows S,SE,E,NE; part 1 = rows N,NW,W,SW; local col = col.

Verify: every one of the 96 cells (48 body + 48 shards) byte-compared
(RGBA tobytes) against the source sheet, part canvases <= 3072 both axes,
Android maxTextureSize in each cloned meta >= canvas, meta GUID matches
the live tool's deterministic formula, pivot/PPU/ASTC settings preserved.
Writes verification.json. Exit 1 on any failure.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
RES = pathlib.Path.home() / "workspace/Eclipsia/Assets/Resources/Production256"
PARTS = HERE / "parts"
CELL_W, CELL_H = 512, 768
ROWS, COLS = 8, 6
PART_COLS, PART_ROWS = 6, 4
CELLS_PER_PART = PART_COLS * PART_ROWS
ANDROID_CAP = 3072
SHEETS = ["CHAR_ElyraCHoodOff_Sheet_256", "CRY_ElyraWhiteShards_Sheet_256"]


def part_stem(sheet: str, part: int) -> str:
    assert sheet.endswith("_256"), sheet
    return f"{sheet[:-4]}_P{part}_256"


def part_count() -> int:
    return (ROWS * COLS + CELLS_PER_PART - 1) // CELLS_PER_PART


def part_canvas(part: int) -> tuple[int, int]:
    cells = min(CELLS_PER_PART, ROWS * COLS - part * CELLS_PER_PART)
    rows = (cells + PART_COLS - 1) // PART_COLS
    return (PART_COLS * CELL_W, rows * CELL_H)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def split(sheet: str) -> dict:
    src_path = RES / f"{sheet}.png"
    src_bytes = src_path.read_bytes()
    im = Image.open(src_path).convert("RGBA")
    assert im.size == (COLS * CELL_W, ROWS * CELL_H), (sheet, im.size)
    meta_text = (RES / f"{sheet}.png.meta").read_text()
    info = {
        "sheet": sheet,
        "source_path": f"Assets/Resources/Production256/{sheet}.png",
        "source_canvas_px": list(im.size),
        "source_bytes": len(src_bytes),
        "source_sha256": sha256(src_bytes),
        "cols": COLS,
        "rows": ROWS,
        "cell_px": [CELL_W, CELL_H],
        "parts": [],
    }
    PARTS.mkdir(parents=True, exist_ok=True)
    for part in range(part_count()):
        pw, ph = part_canvas(part)
        assert max(pw, ph) <= ANDROID_CAP, (pw, ph)
        canvas = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        cells = []
        for local in range(CELLS_PER_PART):
            index = part * CELLS_PER_PART + local
            if index >= ROWS * COLS:
                break
            row, col = divmod(index, COLS)
            cell = im.crop((col * CELL_W, row * CELL_H,
                            (col + 1) * CELL_W, (row + 1) * CELL_H))
            lx, ly = local % PART_COLS, local // PART_COLS
            canvas.paste(cell, (lx * CELL_W, ly * CELL_H))
            cells.append({"index": index, "row": row, "col": col,
                          "local": local, "local_col": lx, "local_row": ly})
        stem = part_stem(sheet, part)
        out = PARTS / f"{stem}.png"
        canvas.save(out, optimize=True)
        # Meta clone: identical transforms to Tools/split_cast256_sheet.py,
        # GUID keyed on the eventual live Resources path so a verbatim copy
        # into the project keeps the same GUID the live tool would mint.
        rel = f"Assets/Resources/Production256/{stem}.png"
        guid = hashlib.md5(
            f"eclipsia-cast256-split:{rel}".encode()).hexdigest()
        meta = re.sub(r"^guid: [0-9a-f]+", f"guid: {guid}",
                      meta_text, count=1, flags=re.M)
        meta = meta.replace(f"{sheet}_0", f"{stem}_0")
        meta = re.sub(r"(width: )\d+", rf"\g<1>{pw}", meta, count=1)
        meta = re.sub(r"(height: )\d+", rf"\g<1>{ph}", meta, count=1)
        (PARTS / f"{stem}.png.meta").write_text(meta)
        png_bytes = out.read_bytes()
        info["parts"].append({
            "stem": stem,
            "prep_path": f"parts/{stem}.png",
            "eventual_live_path": rel,
            "canvas_px": [pw, ph],
            "bytes": len(png_bytes),
            "sha256": sha256(png_bytes),
            "meta_guid": guid,
            "cells": cells,
        })
    return info


def verify(sheet: str) -> list[str]:
    """Reassemble parts from ./parts and byte-compare every cell."""
    fails = []
    src = Image.open(RES / f"{sheet}.png").convert("RGBA")
    src_meta = (RES / f"{sheet}.png.meta").read_text()
    for part in range(part_count()):
        stem = part_stem(sheet, part)
        im = Image.open(PARTS / f"{stem}.png").convert("RGBA")
        if im.size != part_canvas(part):
            fails.append(f"{stem}: canvas {im.size} != {part_canvas(part)}")
        if max(im.size) > ANDROID_CAP:
            fails.append(f"{stem}: canvas {im.size} exceeds cap")
        meta = (PARTS / f"{stem}.png.meta").read_text()
        m = re.search(r"buildTarget: Android.*?maxTextureSize:\s*(\d+)",
                      meta, re.S)
        if not m or int(m.group(1)) < max(im.size):
            fails.append(f"{stem}: Android cap below canvas")
        fmt = re.search(r"buildTarget: Android.*?textureFormat:\s*(\d+)",
                        meta, re.S)
        if not fmt or fmt.group(1) != "48":
            fails.append(f"{stem}: Android textureFormat != 48 (ASTC 4x4)")
        rel = f"Assets/Resources/Production256/{stem}.png"
        want_guid = hashlib.md5(
            f"eclipsia-cast256-split:{rel}".encode()).hexdigest()
        got_guid = re.search(r"^guid: ([0-9a-f]+)", meta, re.M)
        if not got_guid or got_guid.group(1) != want_guid:
            fails.append(f"{stem}: meta GUID != deterministic formula")
        for keep in ("spritePixelsToUnits: 256",
                     "spritePivot: {x: 0.5, y: 0.1667}"):
            if keep not in meta or keep not in src_meta:
                fails.append(f"{stem}: meta lost '{keep}'")
        for local in range(CELLS_PER_PART):
            index = part * CELLS_PER_PART + local
            if index >= ROWS * COLS:
                break
            row, col = divmod(index, COLS)
            want = src.crop((col * CELL_W, row * CELL_H,
                             (col + 1) * CELL_W, (row + 1) * CELL_H))
            lx, ly = local % PART_COLS, local // PART_COLS
            got = im.crop((lx * CELL_W, ly * CELL_H,
                           (lx + 1) * CELL_W, (ly + 1) * CELL_H))
            if want.tobytes() != got.tobytes():
                fails.append(f"{stem}: cell row{row} col{col} differs")
    return fails


def main() -> int:
    report = {"ticket": "Q-4", "date": "2026-12-27", "sheets": [],
              "failures": []}
    for sheet in SHEETS:
        report["sheets"].append(split(sheet))
        fails = verify(sheet)
        report["failures"].extend(fails)
        cells = ROWS * COLS
        print(f"{sheet}: {part_count()} parts, {cells} cells, "
              f"{'VERIFY PASS' if not fails else 'VERIFY FAIL'}")
        for f in fails:
            print(" -", f)
    mib = 1048576
    for s in report["sheets"]:
        parts_px = sum(p["canvas_px"][0] * p["canvas_px"][1]
                       for p in s["parts"])
        s["astc4x4_resident_mib_all_parts"] = round(parts_px / mib, 1)
        s["padding_px"] = parts_px - s["source_canvas_px"][0] * \
            s["source_canvas_px"][1]
    report["verdict"] = "PASS" if not report["failures"] else "FAIL"
    (HERE / "verification.json").write_text(
        json.dumps(report, indent=1) + "\n")
    print("wrote parts/ + verification.json:", report["verdict"])
    return 0 if not report["failures"] else 1


if __name__ == "__main__":
    sys.exit(main())
