#!/usr/bin/env python3
"""Q-10/Q-11 residency + import-compression audit (Cycle 8, read-only).

Parses .import files + image headers + export_presets.cfg exclude_filter
from source (no hardcoded counts). Pixel pages must stay lossless
(compress/mode=0), mipmaps off, nearest (project default filter=0).
Budgets (Q-11 provisional, performance-and-packages.md): resident
textures <=64 MiB target / <=80 MiB hard; all-resident shipped set is
the worst case until Q-12 streaming lands. --mutations proves the
checks can fail. Exit 1 on any FAIL.
"""
import fnmatch, glob, json, pathlib, re, sys
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET_MIB, HARD_MIB = 64.0, 80.0

def excluded(rel, patterns):
    # Export exclude_filter entries are globs like *assets/qa/*;
    # match them as globs, not substrings (substring over-excludes).
    return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch("/" + rel, p)
               for p in patterns)

def collect(mutate=None):
    presets = (ROOT / "export_presets.cfg").read_text()
    m = re.search(r'exclude_filter="([^"]*)"', presets)
    patterns = [p.strip() for p in m.group(1).split(",") if p.strip()] if m else []
    rows = []
    for imp in sorted(glob.glob(str(ROOT / "assets/**/*.import"), recursive=True)):
        rel = str(pathlib.Path(imp).relative_to(ROOT))[:-len(".import")]
        text = pathlib.Path(imp).read_text(errors="ignore")
        mm = re.search(r"compress/mode=(\d+)", text)
        if not mm:
            continue  # non-texture import (audio etc.), out of Q-10 scope
        mode = int(mm.group(1))
        mip_m = re.search(r"mipmaps/generate=(true|false)", text)
        mips = bool(mip_m) and mip_m.group(1) == "true"
        if mutate == "lossy" and not rows:
            mode = 2
        if mutate == "mips" and not rows:
            mips = True
        try:
            with Image.open(ROOT / rel) as img:
                w, h = img.size
        except Exception:
            continue
        rows.append(dict(path=rel, w=w, h=h, mode=mode, mips=mips,
                         rgba_mib=w * h * 4 / 1048576,
                         shipped=not excluded(rel, patterns)))
    return rows

def run(mutate=None):
    rows = collect(mutate)
    shipped = [r for r in rows if r["shipped"]]
    total = sum(r["rgba_mib"] for r in shipped)
    hard = HARD_MIB if mutate != "budget" else 1.0
    checks = []
    def check(name, ok, detail=""):
        checks.append(ok); print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    check("imports_found", len(rows) > 0, f"{len(rows)} textures")
    bad = [r["path"] for r in rows if r["mode"] != 0]
    check("pixel_lossless_mode0", not bad, f"non-lossless={bad[:3]}")
    bad = [r["path"] for r in rows if r["mips"]]
    check("pixel_mipmaps_off", not bad, f"mipmapped={bad[:3]}")
    proj = (ROOT / "project.godot").read_text()
    check("nearest_filter", "default_texture_filter=0" in proj)
    check("etc2_astc_import_enabled",
          "textures/vram_compression/import_etc2_astc=true" in proj)
    big = [r["path"] for r in shipped if max(r["w"], r["h"]) > 2048]
    check("shipped_page_le_2048", not big, f"oversize={big[:3]}")
    check("all_resident_shipped_le_hard", total <= hard,
          f"{total:.2f} MiB RGBA vs hard {hard} (target {TARGET_MIB})")
    # Q-12 streaming bound: the pure core must cap resident cells and
    # bytes at/below the residency target, hysteresis ring included.
    core = (ROOT / "scripts/world/resource_streaming.gd").read_text() \
        if (ROOT / "scripts/world/resource_streaming.gd").exists() else ""
    def const_int(name):
        mm = re.search(rf"const {name} := ([\d_ *]+)", core)
        return eval(mm.group(1).replace("_", "")) if mm else None
    max_res = const_int("DEFAULT_MAX_RESIDENT")
    unload_r = const_int("DEFAULT_UNLOAD_RADIUS")
    budget = const_int("DEFAULT_BYTE_BUDGET")
    ring = (2 * unload_r + 1) ** 2 if unload_r is not None else None
    check("streaming_resident_bounded",
          max_res is not None and ring is not None and max_res <= ring,
          f"max_resident={max_res} unload_ring={ring}")
    check("streaming_byte_budget_le_target",
          budget is not None and budget <= TARGET_MIB * 1048576,
          f"budget_mib={None if budget is None else budget / 1048576}")
    print(json.dumps({"textures": len(rows), "shipped": len(shipped),
                      "all_resident_shipped_mib": round(total, 2),
                      "all_assets_mib": round(sum(r['rgba_mib'] for r in rows), 2),
                      "target_mib": TARGET_MIB, "hard_mib": HARD_MIB,
                      "top_shipped": [(r["path"], round(r["rgba_mib"], 2))
                                      for r in sorted(shipped, key=lambda r: -r["rgba_mib"])[:5]]}))
    print(f"{sum(checks)}/{len(checks)} PASS")
    return 0 if all(checks) else 1

if __name__ == "__main__":
    if "--mutations" in sys.argv:
        ok = True
        for mut in ("lossy", "mips", "budget"):
            print(f"-- mutation {mut} (must FAIL) --")
            ok = run(mut) != 0 and ok
        print("MUTATIONS", "PASS" if ok else "FAIL")
        sys.exit(0 if ok else 1)
    sys.exit(run())
