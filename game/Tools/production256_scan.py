#!/usr/bin/env python3
"""Shared, read-only Production256 / cast256 scanner (stdlib only).

Why this exists: the 256-PPU candidate set lives in TWO byte-identical
trees (Assets/Presentation/Production256 = source pair,
Assets/Resources/Production256 = runtime pair) plus a manifest
(manifest_256.json) and runtime wiring in C# (ProductionArt.CharSpec
Sheet/FxSheet, ElyraSprite sheet paths, CityWorld256 keys). The old
validators each saw only one slice of that -- validate_ch1_art256 saw
only manifest entries (Elyra C + white-shard sheets on disk and wired
at runtime were invisible), validate_no_placeholders saw only
``File = "..."`` legacy HD stems (cast256 ``Sheet = "..."`` stems were
never existence/alpha checked), and validate_benchmark scanned only
legacy CastHD ``*_se.png`` suffixes (8-direction Production256 sheets
read as "0 directional"). This module is the one scan all three use.

Truth rules (candidate != final, doc 04 s1):
- Presence/geometry/wiring measured here is CANDIDATE evidence only.
  Nothing in this module promotes an asset to final; final still needs
  independent consistency + measured QC + in-engine playtest (+ device
  where applicable).
- A PNG on disk in either Production256 tree that is not registered
  in manifest_256.json is a registry FAIL, not silently adopted --
  but it is still scanned (geometry/meta/pair) so the report covers
  it. Registering it is the art/integrator owner's edit, not a
  validator edit.
- A runtime-wired sheet (CharSpec Sheet/FxSheet, ElyraSprite paths)
  missing from disk or from the manifest is a FAIL.
- No pixel decoding here: PNG header size + manifest arithmetic +
  meta text + byte-pair hash only, so the benchmark stays a fast
  static gate. Pixel QC (alpha/palette) stays in
  validate_ch1_art256.py.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import struct

PRES_REL = "Assets/Presentation/Production256"
RES_REL = "Assets/Resources/Production256"
MANIFEST_NAME = "manifest_256.json"
EXPECTED_DIRS = ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]
CAST_CELL = (512, 768)          # cast256/Elyra cell at 256 PPU (2x3 u)
TILE_CANVAS = (512, 256)        # 2x1 world-unit ground diamond, 256 PPU
META_NEEDLES = ("spritePixelsToUnits: 256", "filterMode: 0",
                "enableMipMap: 0", "textureCompression: 0",
                "textureType: 8")


def png_size(path):
    """(w, h) from the PNG IHDR header, or None. No pixel decode."""
    p = pathlib.Path(path)
    if not p.exists():
        return None
    head = p.read_bytes()[:24]
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def disk_stems(directory):
    d = pathlib.Path(directory)
    if not d.exists():
        return set()
    return {p.stem for p in d.glob("*.png")}


def load_manifest(pres_dir):
    p = pathlib.Path(pres_dir) / MANIFEST_NAME
    if not p.exists():
        return None
    return json.loads(p.read_text(errors="ignore"))


def sheet_geometry_fails(entry, pres_size, res_size):
    """Pure geometry contract for one manifest/runtime sheet entry.

    entry: dict with name, canvas_px, optional cell_px,
    rows_top_to_bottom, cols_left_to_right, category.
    pres_size/res_size: PNG header sizes (or None if missing).
    Returns a list of fail strings (empty = geometry holds).
    Mutation-tested in test_validators.py: wrong row order, a canvas
    that is not cell*cols x cell*rows, or a non-512x768 cast cell
    must each produce a fail.
    """
    name = entry.get("name", "?")
    fails = []
    canvas = tuple(entry["canvas_px"]) if entry.get("canvas_px") else None
    for label, size in (("Presentation", pres_size), ("Resources", res_size)):
        if size is None:
            fails.append(f"{name}: missing/unreadable PNG in {label} pair")
        elif canvas is not None and tuple(size) != canvas:
            fails.append(f"{name}: {label} size {tuple(size)} != canvas {canvas}")
    if canvas is None:
        return fails
    cell = entry.get("cell_px")
    rows = entry.get("rows_top_to_bottom")
    cols = entry.get("cols_left_to_right")
    if entry.get("category") == "tile" and canvas != TILE_CANVAS:
        fails.append(f"{name}: tile canvas {canvas} != {TILE_CANVAS} (2x1u @256PPU)")
    if cell:
        cell = tuple(cell)
        if entry.get("category", "").startswith("cast256") and cell != CAST_CELL:
            fails.append(f"{name}: cast256 cell {cell} != {CAST_CELL}")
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
    if rows is not None and list(rows) != EXPECTED_DIRS:
        fails.append(f"{name}: rows {list(rows)} != 8-dir {EXPECTED_DIRS}")
    return fails


def parse_runtime_characters(prod_art_text):
    """ProductionArt.CharSpec table -> {key: {sheet, fx_sheet, cols,
    legacy_file}}. Sheet keys are cast256; legacy_file keys are the
    single-pose HD remainder (cast_vey/cast_tomas today)."""
    chars = {}
    for key, sheet, fx, cols in re.findall(
            r'\{\s*"((?:cast|enemy|boss)_[a-z_]+)",\s*new CharSpec\s*'
            r'\{\s*Sheet = "([A-Za-z0-9_]+)"'
            r'(?:,\s*FxSheet = "([A-Za-z0-9_]+)")?'
            r',\s*Cols = (\d+)', prod_art_text):
        chars[key] = {"sheet": sheet, "fx_sheet": fx or None,
                      "cols": int(cols), "legacy_file": None}
    for key, legacy in re.findall(
            r'\{\s*"((?:cast|enemy|boss)_[a-z_]+)",\s*new CharSpec\s*'
            r'\{\s*File = "([a-z0-9_]+)"', prod_art_text):
        chars[key] = {"sheet": None, "fx_sheet": None, "cols": None,
                      "legacy_file": legacy}
    return chars


def parse_elyra_contract(elyra_sprite_text):
    """ElyraSprite.cs sheet contract -> dict or None if unwired."""
    body = re.search(r'PreferredSheetPath = "Production256/([A-Za-z0-9_]+)"',
                     elyra_sprite_text)
    if not body:
        return None
    shard = re.search(r'ShardSheetPath = "Production256/([A-Za-z0-9_]+)"',
                      elyra_sprite_text)
    rows = re.search(r'const int Rows = (\d+)', elyra_sprite_text)
    cols = re.search(r'const int Cols = (\d+)', elyra_sprite_text)
    cell_w = re.search(r'PreferredCellWidth = (\d+)', elyra_sprite_text)
    cell_h = re.search(r'PreferredCellHeight = (\d+)', elyra_sprite_text)
    return {
        "sheet": body.group(1),
        "shard_sheet": shard.group(1) if shard else None,
        "rows": int(rows.group(1)) if rows else None,
        "cols": int(cols.group(1)) if cols else None,
        "cell_px": [int(cell_w.group(1)), int(cell_h.group(1))]
                   if cell_w and cell_h else None,
    }


def runtime_sheet_stems(root):
    """Every Production256 stem runtime code can load, by source.

    Returns (stems, characters, elyra) where stems maps stem ->
    human-readable wiring source. Covers CharSpec Sheet/FxSheet,
    ElyraSprite body+shard paths, and literal "Production256/<stem>"
    keys anywhere in Assets/**/*.cs (CityWorld256 placements etc.).
    """
    root = pathlib.Path(root)
    prod_art = root / "Assets/Gameplay/ProductionArt.cs"
    characters = parse_runtime_characters(
        prod_art.read_text(errors="ignore") if prod_art.exists() else "")
    elyra_path = root / "Assets/Presentation/ElyraSprite.cs"
    elyra = parse_elyra_contract(
        elyra_path.read_text(errors="ignore") if elyra_path.exists() else "")
    stems = {}
    for key, spec in sorted(characters.items()):
        if spec["sheet"]:
            stems[spec["sheet"]] = f"ProductionArt CharSpec {key}"
        if spec["fx_sheet"]:
            stems[spec["fx_sheet"]] = f"ProductionArt CharSpec {key} FxSheet"
    if elyra:
        stems[elyra["sheet"]] = "ElyraSprite PreferredSheetPath (Elyra C hood-off)"
        if elyra["shard_sheet"]:
            stems[elyra["shard_sheet"]] = "ElyraSprite ShardSheetPath (white shards)"
    for cs in sorted((root / "Assets").rglob("*.cs")):
        for stem in re.findall(r'"Production256/([A-Za-z0-9_]+)"',
                               cs.read_text(errors="ignore")):
            stems.setdefault(stem, f"literal key in {cs.relative_to(root)}")
    return stems, characters, elyra


def scan(root):
    """Full Production256 audit. Returns a dict; `fails` is the
    registry/geometry/pair/meta fail list (pixel QC excluded).
    Every disk PNG in both trees is covered, registered or not."""
    root = pathlib.Path(root)
    pres, res = root / PRES_REL, root / RES_REL
    manifest = load_manifest(pres)
    entries = {}
    fails = []
    if manifest is None:
        fails.append(f"{MANIFEST_NAME} missing in {PRES_REL}")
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

    pres_disk, res_disk = disk_stems(pres), disk_stems(res)
    stems, characters, elyra = runtime_sheet_stems(root)
    unregistered = sorted((pres_disk | res_disk) - set(entries))
    for name in unregistered:
        wired = f", runtime-wired ({stems[name]})" if name in stems else ""
        fails.append(f"{name}: on disk in Production256{wired} but NOT "
                     f"registered in {MANIFEST_NAME} "
                     "(registry gap; still scanned)")
    for name in sorted(set(entries) - pres_disk):
        fails.append(f"{name}: manifest entry missing Presentation PNG")
    for name in sorted(set(entries) - res_disk):
        fails.append(f"{name}: manifest entry missing Resources PNG")
    for name in sorted(pres_disk ^ res_disk):
        fails.append(f"{name}: present in only one Production256 pair tree")

    # Synthesise scan entries for unregistered disk sheets so geometry/
    # meta/pair checks cover them too (canvas from the PNG header;
    # cast-shaped sheets get the 512x768 / 8-dir contract). This does
    # NOT register them -- the registry fail above stands.
    scan_entries = dict(entries)
    for name in unregistered:
        size = png_size(pres / (name + ".png")) or png_size(res / (name + ".png"))
        entry = {"name": name, "category": "unregistered",
                 "canvas_px": list(size) if size else None}
        if size and size[1] == CAST_CELL[1] * 8 and size[0] % CAST_CELL[0] == 0:
            entry.update(category="cast256-candidate",
                         cell_px=list(CAST_CELL),
                         rows_top_to_bottom=list(EXPECTED_DIRS),
                         cols_left_to_right=[f"col{i}" for i in
                                             range(size[0] // CAST_CELL[0])])
        scan_entries[name] = entry

    pair_mismatch, meta_fails = [], []
    for name, entry in sorted(scan_entries.items()):
        fails += sheet_geometry_fails(
            entry, png_size(pres / (name + ".png")),
            png_size(res / (name + ".png")))
        pp, rp = pres / (name + ".png"), res / (name + ".png")
        if pp.exists() and rp.exists() and _sha256(pp) != _sha256(rp):
            pair_mismatch.append(name)
            fails.append(f"{name}: Presentation/Resources pair not byte-identical")
        for base in (pres, res):
            meta_path = base / (name + ".png.meta")
            if not meta_path.exists():
                meta_fails.append(f"{name}: missing .meta in {base.name}")
                continue
            meta = meta_path.read_text(errors="ignore")
            for needle in META_NEEDLES:
                if needle not in meta:
                    meta_fails.append(f"{name}: meta missing {needle} ({base.name})")
    fails += meta_fails

    # Optional non-PNG runtime keys: GroundAtlas is a SpriteAtlas
    # asset (ground overhaul, GroundField contract), not a sheet
    # PNG. Absence is the designed pre-art state - the loader
    # falls back to individual tiles, then legacy HD - so it is
    # not a missing-sheet fail. When it lands it is an atlas
    # asset + packed Ground/ tiles, registered by the integrator.
    optional_stems = {"GroundAtlas"}
    for stem, source in sorted(stems.items()):
        if stem in optional_stems:
            continue
        if stem not in pres_disk or stem not in res_disk:
            fails.append(f"{stem}: runtime-wired ({source}) but missing "
                         "from a Production256 pair tree")
        # runtime-wired-but-unregistered is already the registry fail
        # above (one fail per stem, not double-counted).
    # CharSpec Cols must agree with the manifest sheet grid.
    for key, spec in sorted(characters.items()):
        if not spec["sheet"]:
            continue
        for stem in (spec["sheet"], spec["fx_sheet"]):
            if stem and stem in entries and entries[stem].get("cols_left_to_right"):
                declared = len(entries[stem]["cols_left_to_right"])
                if declared != spec["cols"]:
                    fails.append(f"{key}: CharSpec Cols={spec['cols']} != "
                                 f"manifest {stem} cols={declared}")
    if elyra and elyra["cell_px"] and tuple(elyra["cell_px"]) != CAST_CELL:
        fails.append(f"ElyraSprite cell {elyra['cell_px']} != {CAST_CELL}")
    if elyra and elyra["rows"] != 8:
        fails.append(f"ElyraSprite Rows={elyra['rows']} != 8 directions")

    return {
        "manifest": manifest,
        "entries": entries,
        "scan_entries": scan_entries,
        "pres_disk": pres_disk,
        "res_disk": res_disk,
        "unregistered": unregistered,
        "pair_mismatch": pair_mismatch,
        "runtime_stems": stems,
        "characters": characters,
        "elyra": elyra,
        "fails": fails,
    }


def rejected_environment_fails(files):
    """Audit Resources/Production/Environment contents.

    That folder name was the rejected PPU48 set (deleted); the
    Env256 integrator legitimately reused it for 256-PPU candidates
    (ENV_Env256*.png, EnvVfx256.EnvPrefix). A blanket "folder must
    be absent" check is therefore a false FAIL, and a blanket
    "folder may exist" would let the rejected set back in. Truthful
    rule: every PNG there must be an ENV_Env256* candidate whose
    meta declares 256 PPU; anything else is the rejected set
    returning. `files` is {stem: meta_text_or_None}; pure so the
    mutation tests can feed it a PPU48 impostor.
    """
    fails = []
    for stem, meta in sorted(files.items()):
        if not stem.startswith("ENV_Env256"):
            fails.append(f"{stem}: non-Env256 file in "
                         "Resources/Production/Environment "
                         "(rejected PPU48 set must stay deleted)")
        elif meta is None:
            fails.append(f"{stem}: Env256 candidate missing .meta")
        elif "spritePixelsToUnits: 256" not in meta:
            fails.append(f"{stem}: Env256 candidate meta is not 256 PPU "
                         "(rejected-set density)")
    return fails


def scan_rejected_environment(root):
    env = pathlib.Path(root) / "Assets/Resources/Production/Environment"
    files = {}
    if env.exists():
        for png in sorted(env.glob("*.png")):
            meta = png.with_suffix(".png.meta")
            files[png.stem] = (meta.read_text(errors="ignore")
                               if meta.exists() else None)
    return files, rejected_environment_fails(files)
