#!/usr/bin/env python3
"""Measured QC for Ch1 256-PPU candidates. Maker-side checks only;
final still requires independent consistency/QC/playtest.
Read-only by default (safe in run_validators --all);
--write-evidence regenerates Docs contact sheets + ch1-256-qc.json.

Coverage (ticket A3-1, 2026-12-27): Production256 is Resources-only
(Assets/Resources/Production256 + its manifest_256.json); the old
Assets/Presentation/Production256 pair tree was deleted and must not
come back -- any PNG reappearing there is a named stale-copy FAIL,
never a required pair. Scans EVERY top-level PNG in the Resources
tree, registered in manifest_256.json or not, plus every
runtime-wired sheet (ProductionArt CharSpec Sheet/FxSheet,
ElyraSprite body/shard); unregistered/runtime-missing sheets are
pixel-QC'd where present AND reported as registry FAILs.
production256_scan.py still encodes the stale pair-tree expectation
and is outside this ticket's ownership, so this validator no longer
delegates its audit to scan256.scan(); it reuses only that module's
neutral helpers (PNG header size, disk stems, runtime wiring, meta
needles, cell constants). Candidate != final.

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
# Resources-only convention (A3-1): RES is the sole Production256
# tree. STALE_PRES is checked only to name resurrected pair copies.
RES_REL = "Assets/Resources/Production256"
STALE_PRES_REL = "Assets/Presentation/Production256"
RES = os.path.join(ROOT, RES_REL)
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
            "magenta_px": magenta, "vivid_purple_px": vivid_purple,
            "bright_red_px": bright_red,
            "magenta_pct": round(100 * magenta / n, 3),
            "vivid_purple_pct": round(100 * vivid_purple / n, 3),
            "bright_red_pct": round(100 * bright_red / n, 3),
            "colours": len(colours)}


def empty_body_cells(im, entry):
    """CHAR_* body sheets: every direction x frame cell must contain
    opaque body pixels. An empty cell is a missing direction/frame,
    however good the rest of the sheet is. VFX/CRY layers are exempt
    (idle FX cells may legitimately be empty). Returns [(row, col)]
    with row names where declared.

    Split parts (cast256-split-*, split_of/split_part/split_cols):
    cells are repacked row-major into parts of SPLIT_CELLS_PER_PART
    (loader contract, Tools/split_cast256_sheet.py), so the last
    part's trailing grid cells are padding, not missing frames.
    Only the part's expected occupied cells (row-major indices
    below 8*split_cols - split_part*SPLIT_CELLS_PER_PART) must be
    non-empty; split_padding_cells() separately fails padding that
    is NOT empty."""
    occupied = _cell_occupancy(im, entry)
    if occupied is None:
        return []
    rows = entry.get("rows_top_to_bottom") or list(range(len(occupied)))
    cols = entry.get("cols_left_to_right") or list(range(len(occupied[0])))
    expected = _split_expected_cells(entry)
    empty = []
    for ri, row in enumerate(occupied):
        for ci, has_body in enumerate(row):
            if expected is not None and ri * len(row) + ci >= expected:
                continue  # split padding, checked separately
            if not has_body:
                empty.append((rows[ri], cols[ci]))
    return empty


# Loader split contract (ProductionArt split path): source cells
# repacked row-major, at most 6 cell-cols x 4 cell-rows per part.
SPLIT_PART_COLS = 6
SPLIT_CELLS_PER_PART = 24


def _split_expected_cells(entry):
    """Occupied cell count for a split part, or None if the entry
    is not a split part (or its split fields are unusable, which
    geometry_fails reports)."""
    if not entry.get("split_of"):
        return None
    cols, part = entry.get("split_cols"), entry.get("split_part")
    if not isinstance(cols, int) or not isinstance(part, int) \
            or cols <= 0 or part < 0:
        return None
    return max(0, min(SPLIT_CELLS_PER_PART,
                      8 * cols - part * SPLIT_CELLS_PER_PART))


def _cell_occupancy(im, entry):
    """[[bool]] opaque-body occupancy per cell, or None when the
    sheet is not a CHAR_* cell sheet / geometry already failed."""
    name = entry.get("name", "")
    cell = entry.get("cell_px")
    if not name.startswith("CHAR_") or not cell:
        return None
    cw, ch = cell
    if im.width % cw or im.height % ch:
        return None  # geometry fail already reported by the scan
    alpha = im.convert("RGBA").getchannel("A") if im.mode != "RGBA" \
        else im.getchannel("A")
    try:
        import numpy as np
        a = np.asarray(alpha) == 255
        return [[bool(a[ri * ch:(ri + 1) * ch,
                         ci * cw:(ci + 1) * cw].any())
                 for ci in range(im.width // cw)]
                for ri in range(im.height // ch)]
    except ImportError:
        return [[alpha.crop((ci * cw, ri * ch, (ci + 1) * cw,
                              (ri + 1) * ch)).getextrema()[1] == 255
                 for ci in range(im.width // cw)]
                for ri in range(im.height // ch)]


def split_padding_cells(im, entry):
    """Split-part padding cells that contain opaque pixels (stray
    art where the repack contract says transparent). [(row, col)]"""
    expected = _split_expected_cells(entry)
    if expected is None:
        return []
    occupied = _cell_occupancy(im, entry)
    if occupied is None:
        return []
    return [(ri, ci) for ri, row in enumerate(occupied)
            for ci, has_body in enumerate(row)
            if ri * len(row) + ci >= expected and has_body]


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
    top-level Resources Production256 sheet (Ground/ is the
    ground-overhaul contract, excluded) whose canvas exceeds its
    Android cap -- i.e. every unsplit sheet. Fix is a density
    decision (split sheets / raise cap with device proof /
    accept+document), never silent downscale."""
    fails = []
    folder = os.path.join(root, RES_REL)
    if not os.path.isdir(folder):
        return [f"{RES_REL}: Resources Production256 tree missing"]
    for fn in sorted(os.listdir(folder)):
        if not fn.lower().endswith(".png"):
            continue
        path = os.path.join(folder, fn)
        meta = path + ".meta"
        if not os.path.exists(meta):
            fails.append(f"{RES_REL}/{fn}: missing .meta "
                         "(Android cap unverifiable)")
            continue
        with open(meta, errors="ignore") as fh:
            cap = android_max_texture_size(fh.read())
        if cap is None:
            fails.append(f"{RES_REL}/{fn}: no Android maxTextureSize "
                         "in .meta (cap unverifiable)")
            continue
        with Image.open(path) as im:
            w, h = im.size
        if max(w, h) > cap:
            fails.append(
                f"{RES_REL}/{fn}: canvas {w}x{h} exceeds Android "
                f"maxTextureSize {cap} (unsplit sheet; Unity "
                f"downscales largest dimension; effective density ~"
                f"{256 * cap // max(w, h)} PPU, not 256)")
    return fails


def geometry_fails(entry, size):
    """Single-tree (Resources) geometry contract for one sheet.
    Same checks production256_scan.sheet_geometry_fails made per
    pair copy, minus the deleted Presentation copy."""
    name = entry.get("name", "?")
    fails = []
    canvas = tuple(entry["canvas_px"]) if entry.get("canvas_px") else None
    if size is None:
        fails.append(f"{name}: missing/unreadable PNG in {RES_REL}")
    elif canvas is not None and tuple(size) != canvas:
        fails.append(f"{name}: Resources size {tuple(size)} != canvas {canvas}")
    if canvas is None:
        return fails
    cell = entry.get("cell_px")
    rows = entry.get("rows_top_to_bottom")
    cols = entry.get("cols_left_to_right")
    if entry.get("category") == "tile" and canvas != scan256.TILE_CANVAS:
        fails.append(f"{name}: tile canvas {canvas} != "
                     f"{scan256.TILE_CANVAS} (2x1u @256PPU)")
    if cell:
        cell = tuple(cell)
        if entry.get("category", "").startswith("cast256") \
                and cell != scan256.CAST_CELL:
            fails.append(f"{name}: cast256 cell {cell} != {scan256.CAST_CELL}")
        if canvas[0] % cell[0] or canvas[1] % cell[1]:
            fails.append(f"{name}: canvas {canvas} not divisible by cell {cell}")
        else:
            grid_cols, grid_rows = canvas[0] // cell[0], canvas[1] // cell[1]
            if rows is not None and len(rows) != grid_rows:
                fails.append(f"{name}: {len(rows)} declared rows != "
                             f"{grid_rows} cell rows in canvas")
            if cols is not None and len(cols) != grid_cols:
                fails.append(f"{name}: {len(cols)} declared cols != "
                             f"{grid_cols} cell cols in canvas")
    if rows is not None and list(rows) != scan256.EXPECTED_DIRS:
        fails.append(f"{name}: rows {list(rows)} != 8-dir {scan256.EXPECTED_DIRS}")
    if entry.get("split_of"):
        expected = _split_expected_cells(entry)
        if expected is None or expected == 0:
            fails.append(f"{name}: unusable split fields "
                         f"(split_part={entry.get('split_part')!r}, "
                         f"split_cols={entry.get('split_cols')!r})")
        elif cell:
            part_rows = -(-expected // SPLIT_PART_COLS)
            want = (SPLIT_PART_COLS * cell[0], part_rows * cell[1])
            if canvas != want:
                fails.append(f"{name}: split-part canvas {canvas} != "
                             f"{want} ({expected} cells repacked "
                             f"{SPLIT_PART_COLS} across)")
    return fails


def scan_resources(root=ROOT):
    """Resources-only Production256 audit (registry/geometry/meta/
    runtime wiring; pixel QC excluded). Returns the dict shape
    audit()/main() consume. Every top-level Resources PNG is
    covered, registered or not; a resurrected Presentation pair
    copy is a named stale FAIL, not a requirement."""
    import pathlib
    root_p = pathlib.Path(root)
    res = root_p / RES_REL
    manifest = scan256.load_manifest(res)
    entries, fails = {}, []
    if manifest is None:
        fails.append(f"{scan256.MANIFEST_NAME} missing in {RES_REL}")
        manifest = {"assets": []}
    if manifest.get("ppu") != 256:
        fails.append(f"manifest ppu {manifest.get('ppu')} != 256")
    if manifest.get("status") == "final":
        fails.append("manifest claims status=final; candidate != final "
                     "(independent QC/playtest decides final)")
    for a in manifest.get("assets", []):
        if a["name"] in entries:
            fails.append(f"{a['name']}: duplicate manifest entry")
        entries[a["name"]] = a
        if a.get("status") == "final":
            fails.append(f"{a['name']}: manifest status=final without "
                         "independent-QC evidence in this scan")
        if a.get("resources_key") != f"Production256/{a['name']}":
            fails.append(f"{a['name']}: resources_key "
                         f"{a.get('resources_key')!r} != Production256/{a['name']}")

    res_disk = scan256.disk_stems(res)
    for stem in sorted(scan256.disk_stems(root_p / STALE_PRES_REL)):
        fails.append(f"{stem}: stale Presentation Production256 copy "
                     f"({STALE_PRES_REL}/{stem}.png); Production256 is "
                     "Resources-only, the pair tree must not return")
    stems, characters, elyra = scan256.runtime_sheet_stems(root_p)
    unregistered = sorted(res_disk - set(entries))
    for name in unregistered:
        wired = f", runtime-wired ({stems[name]})" if name in stems else ""
        fails.append(f"{name}: on disk in {RES_REL}{wired} but NOT "
                     f"registered in {scan256.MANIFEST_NAME} "
                     "(registry gap; still scanned)")
    for name in sorted(set(entries) - res_disk):
        fails.append(f"{name}: manifest entry missing Resources PNG "
                     f"({RES_REL}/{name}.png)")

    # Synthesise scan entries for unregistered disk sheets so
    # geometry/meta/pixel checks cover them too. This does NOT
    # register them -- the registry fail above stands.
    scan_entries = dict(entries)
    for name in unregistered:
        size = scan256.png_size(res / (name + ".png"))
        entry = {"name": name, "category": "unregistered",
                 "canvas_px": list(size) if size else None}
        if size and size[1] == scan256.CAST_CELL[1] * 8 \
                and size[0] % scan256.CAST_CELL[0] == 0:
            entry.update(category="cast256-candidate",
                         cell_px=list(scan256.CAST_CELL),
                         rows_top_to_bottom=list(scan256.EXPECTED_DIRS),
                         cols_left_to_right=[f"col{i}" for i in
                                             range(size[0] // scan256.CAST_CELL[0])])
        scan_entries[name] = entry

    for name, entry in sorted(scan_entries.items()):
        fails += geometry_fails(entry, scan256.png_size(res / (name + ".png")))
        meta_path = res / (name + ".png.meta")
        if not meta_path.exists():
            fails.append(f"{name}: missing .meta in {RES_REL}")
        else:
            meta = meta_path.read_text(errors="ignore")
            for needle in scan256.META_NEEDLES:
                if needle not in meta:
                    fails.append(f"{name}: meta missing {needle} (Resources)")

    # GroundAtlas is an optional SpriteAtlas key, not a sheet PNG
    # (see production256_scan.scan); absence is the designed state.
    for stem, source in sorted(stems.items()):
        if stem == "GroundAtlas":
            continue
        if stem not in res_disk:
            fails.append(f"{stem}: runtime-wired ({source}) but missing "
                         f"from {RES_REL}")
    for key, spec in sorted(characters.items()):
        if not spec["sheet"]:
            continue
        for stem in (spec["sheet"], spec["fx_sheet"]):
            if stem and stem in entries and entries[stem].get("cols_left_to_right"):
                declared = len(entries[stem]["cols_left_to_right"])
                if declared != spec["cols"]:
                    fails.append(f"{key}: CharSpec Cols={spec['cols']} != "
                                 f"manifest {stem} cols={declared}")
    if elyra and elyra["cell_px"] and tuple(elyra["cell_px"]) != scan256.CAST_CELL:
        fails.append(f"ElyraSprite cell {elyra['cell_px']} != {scan256.CAST_CELL}")
    if elyra and elyra["rows"] != 8:
        fails.append(f"ElyraSprite Rows={elyra['rows']} != 8 directions")

    return {"manifest": manifest, "entries": entries,
            "scan_entries": scan_entries, "res_disk": res_disk,
            "unregistered": unregistered, "runtime_stems": stems,
            "characters": characters, "elyra": elyra, "fails": fails}


def audit(root=ROOT):
    """(fails, report, scan) -- registry/geometry/meta from the
    Resources-only scan + pixel QC for every disk sheet there."""
    result = scan_resources(root)
    fails = list(result["fails"]) + canvas_cap_fails(root)
    report = {}
    res = os.path.join(root, RES_REL)
    # Palette proportion thresholds are whole-logical-sheet rules
    # (legitimate red/purple allowance over all poses). A split
    # part is a repack fragment of its source sheet, so its parts
    # are aggregated by split_of before the % thresholds apply --
    # per-fragment % would fail a fragment whose poses happen to
    # concentrate eye/gem red, and pass residue diluted across
    # parts. Absolute checks (semi-alpha, transparency, empty /
    # padding cells) still apply per physical sheet.
    palette_groups = {}
    for name, entry in sorted(result["scan_entries"].items()):
        p = os.path.join(res, name + ".png")
        if not os.path.exists(p):
            continue  # missing-Resources fail already recorded
        with Image.open(p) as im:
            im.load()
            s = stats(im)
            report[name] = s
            if s["semi_alpha"]:
                fails.append(f"{name}: semi-alpha {s['semi_alpha']}")
            if s["opaque_px"] == 0:
                fails.append(f"{name}: fully transparent")
            for row, col in empty_body_cells(im, entry):
                fails.append(f"{name}: empty body cell row={row} col={col} "
                             "(missing direction/frame)")
            for row, col in split_padding_cells(im, entry):
                fails.append(f"{name}: split padding cell row={row} "
                             f"col={col} not empty (stray pixels outside "
                             "the repacked cells)")
            # Keyed apart from the source sheet's own group: while
            # the unsplit source is retained it is QC'd as itself,
            # and the parts aggregate to the same logical sheet.
            group = ("split", entry["split_of"]) if entry.get("split_of") \
                else ("sheet", name)
            g = palette_groups.setdefault(
                group, {"parts": [], "opaque_px": 0, "magenta_px": 0,
                        "vivid_purple_px": 0, "bright_red_px": 0})
            g["parts"].append(name)
            for k in ("opaque_px", "magenta_px", "vivid_purple_px",
                      "bright_red_px"):
                g[k] += s[k]
    for (kind, group), g in sorted(palette_groups.items()):
        label = group if kind == "sheet" else \
            f"{group} (split parts {', '.join(g['parts'])} aggregated)"
        n = max(1, g["opaque_px"])
        for key, limit, what in (
                ("magenta_px", MAGENTA_MAX_PCT, "magenta residue"),
                ("vivid_purple_px", VIVID_PURPLE_MAX_PCT, "vivid purple"),
                ("bright_red_px", BRIGHT_RED_MAX_PCT, "bright red")):
            pct = round(100 * g[key] / n, 3)
            if pct > limit:
                fails.append(f"{label}: {what} {pct}%")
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
            im = Image.open(os.path.join(RES, name + ".png")).convert("RGBA")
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
        im = Image.open(os.path.join(RES, name + ".png")).convert("RGBA")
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
