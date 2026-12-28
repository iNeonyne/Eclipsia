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
import fnmatch, glob, hashlib, json, pathlib, re, sys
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
    # Cycle4: 3D model textures SHOULD mipmap (minification shimmer);
    # 2D pixel pages must not. Split the old blanket check.
    bad = [r["path"] for r in rows if r["mips"]
           and not r["path"].startswith("assets/models/")]
    # Count first: the [:3] sample alone read as "3 files" when the
    # truth rerun (2026-12-28) had 49 mipmapped 2D pages.
    check("pixel_mipmaps_off_2d", not bad,
          f"mipmapped2d_count={len(bad)} mipmapped2d={bad[:3]}")
    model_tex = [r for r in rows
                 if r["path"].startswith("assets/models/")]
    _unmip = [r["path"] for r in model_tex if not r["mips"]]
    check("model_mipmaps_on", all(r["mips"] for r in model_tex)
          if model_tex else False,
          f"model_tex={len(model_tex)} "
          f"unmipmapped={len(_unmip)} {_unmip[:3]}")
    proj = (ROOT / "project.godot").read_text()
    check("nearest_filter", "default_texture_filter=0" in proj)
    check("etc2_astc_import_enabled",
          "textures/vram_compression/import_etc2_astc=true" in proj)
    big = [r["path"] for r in shipped if max(r["w"], r["h"]) > 2048
           and not r["path"].startswith("assets/models/")]
    check("shipped_page_le_2048", not big,
          f"oversize_count={len(big)} oversize={big[:3]}")
    # Preview/capture sheets are never runtime textures; shipping
    # them is pure APK + residency-model waste (74.55 MiB at the
    # 2026-12-28 truth rerun). Fix is an export exclude_filter
    # entry (config, owner approval), not deleting the sheets.
    previews = [r for r in shipped if "preview" in r["path"]
                or "engine_capture" in r["path"]]
    check("no_preview_capture_shipped", not previews,
          f"count={len(previews)} "
          f"rgba_mib={sum(r['rgba_mib'] for r in previews):.2f} "
          f"{[r['path'] for r in previews[:3]]}")
    # Images with no .import are invisible to collect() above, but
    # a cold import/export generates .import for them and they
    # then count as shipped (truth rerun: 63 files, worst resident
    # 1368 -> 2064 MiB, incl. 4x 72 MiB cast core8dir atlases
    # referenced by .tres SpriteFrames). FAIL so the pre-import
    # number can never again read as the shipped truth.
    missing = []
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp"):
        for p in sorted((ROOT / "assets").glob(f"**/{ext}")):
            if not pathlib.Path(str(p) + ".import").exists():
                try:
                    with Image.open(p) as img:
                        w, h = img.size
                except Exception:
                    continue
                missing.append((str(p.relative_to(ROOT)),
                                w * h * 4 / 1048576))
    missing.sort(key=lambda x: -x[1])
    check("no_missing_import_images", not missing,
          f"count={len(missing)} "
          f"rgba_mib={sum(m for _, m in missing):.2f} "
          f"top={[(p, round(m, 2)) for p, m in missing[:3]]}")
    # Cycle5/6 residency truth: registry models stream per region,
    # so all-shipped is APK size, not residency. NOTE (ASSET-01,
    # cycle2): the claimed cycle6/7 dedupe to shared/ uri refs is
    # NOT in the tree -- registry GLBs still embed their atlas
    # (bufferView) and Godot extracts per-GLB sidecar PNGs
    # (embedded_image_handling=1) which the imported scenes
    # reference at runtime; shared/ canonicals exist but nothing
    # references them. Runtime sharing is in-memory only
    # (region_models.share_atlas_textures). Hash check below
    # proves the copies are pixel-identical, so the fix is
    # tools/dedupe_atlas.py --apply (GLB uri rewrite + sidecar
    # deletion), NOT an export exclude (would break textures).
    # Worst resident = always + Briarford registry statics (always
    # in main) + worst streamed region, families deduped.
    import collections as _c
    _screen_ui = ("assets/ui/skilltree/", "assets/ui/settings/",
                  "assets/ui/inventory/", "assets/ui/sanctuary/")
    def _always(path):
        if path.startswith("assets/models/registry/"):
            return False
        if path.startswith(_screen_ui):
            return False
        if path.startswith("assets/ui/ui_"):
            return False
        if "elyra_hq_lod1_tex" in path or path.endswith(
                ("tex_ceramic_7b7935dd.jpg",
                 "tex_cloak_95adbd9f.jpg")):
            return False  # LOD1 swap set, not co-resident with HQ
        return True
    def _family(path):
        parts = pathlib.Path(path).stem.split("_")
        for i, part in enumerate(parts):
            if part == "atlas" and 0 < i < len(parts) - 1 \
                    and parts[i + 1] == "512":
                return parts[i - 1] + "_atlas_512"
        return None
    fam_hashes = _c.defaultdict(set)
    for r in rows:
        fam = _family(r["path"])
        if fam:
            fam_hashes[fam].add(hashlib.sha256(
                (ROOT / r["path"]).read_bytes()).hexdigest())
    bad_fam = [f for f, h in fam_hashes.items() if len(h) > 1]
    check("atlas_families_byte_identical", not bad_fam,
          f"families={sorted(fam_hashes)} multi_hash={bad_fam}")
    _tex = {r["path"]: r["rgba_mib"] for r in rows}
    import struct as _st
    _fam_cache = {}
    def _glb_textures(glb):
        # Cycle7: every GLB image is a uri ref to a canonical shared
        # texture; resolve it relative to the GLB so region residency
        # counts the real shared set once, not per-model sidecars.
        if glb in _fam_cache:
            return _fam_cache[glb]
        tex = []
        try:
            data = (ROOT / glb).read_bytes()
            jlen = _st.unpack("<I", data[12:16])[0]
            js = json.loads(data[20:20 + jlen])
            for im in js.get("images", []):
                uri = im.get("uri", "")
                if uri and not uri.startswith("data:"):
                    tp = str(pathlib.PurePosixPath(glb.parent) / uri)
                    if tp not in tex:
                        tex.append(tp)
        except Exception:
            pass
        _fam_cache[glb] = tex
        return tex
    try:
        _cat = json.loads((ROOT / "data/model_catalog.json")
                          .read_text())["entries"]
    except Exception:
        _cat = []
    def _region_textures(region, registry_only=False):
        out, seen = {}, set()
        for e in _cat:
            if e.get("disposition") not in ("placed", "lod1") \
                    or "path" not in e or e.get("region") != region:
                continue
            glb = pathlib.Path(e["path"].removeprefix("res://"))
            stem = glb.stem.replace("_LOD0", "").replace("_LOD1", "")
            for tp in _glb_textures(glb):
                if tp in _tex and tp not in seen:
                    seen.add(tp); out[tp] = _tex[tp]
            for tp, mib in _tex.items():
                if registry_only and not tp.startswith(
                        "assets/models/registry/"):
                    continue
                if tp.startswith(str(glb.parent) + "/" + stem) \
                        and tp not in seen:
                    seen.add(tp); out[tp] = mib
        return out
    def _dedup_mib(tex_map, seen):
        # seen holds atlas families AND exact paths already counted
        # (west_ch1 catalog stems overlap always-resident models).
        total = 0.0
        for tp, mib in tex_map.items():
            fam = _family(tp)
            if tp in seen or (fam and fam in seen):
                continue
            seen.add(tp)
            if fam:
                seen.add(fam)
            total += mib
        return total
    always_map = {r["path"]: r["rgba_mib"] for r in shipped
                  if _always(r["path"])}
    briar_map = _region_textures("briarford", registry_only=True)
    streamed = {}
    for region in {e.get("region") for e in _cat} - {"briarford", None}:
        fams = set()
        _dedup_mib(always_map, fams)
        _dedup_mib(briar_map, fams)
        streamed[region] = _dedup_mib(_region_textures(region), fams)
    worst_region = max(streamed.items(), key=lambda kv: kv[1],
                       default=("none", 0.0))
    fams = set()
    always = _dedup_mib(always_map, fams)
    briar = _dedup_mib(briar_map, fams)
    worst_resident = always + briar + worst_region[1]
    check("worst_resident_le_hard", worst_resident <= hard,
          f"always={always:.2f} + briarford_registry={briar:.2f} + "
          f"worst_region {worst_region[0]}={worst_region[1]:.2f} = "
          f"{worst_resident:.2f} MiB vs hard {hard} "
          f"(target {TARGET_MIB}); all_shipped={total:.2f} (APK, "
          f"streamed, not resident; atlas families shared once)")
    check("worst_resident_le_target", worst_resident <= TARGET_MIB,
          f"worst={worst_resident:.2f} vs target {TARGET_MIB}")
    # Duplicate diet: byte-identical shipped textures waste APK
    # bytes per path (RGBA MiB here is the if-all-resident bound;
    # file-byte waste is the APK cost). ASSET-01 classification:
    # registry sidecars are runtime-referenced extracted textures
    # (fix = dedupe_atlas.py --apply, ticketed), shared/ are the
    # unreferenced canonicals that fix will point GLBs at, UI
    # dupes are manifest/name-convention referenced. None of the
    # three is safe to export-exclude today.
    _by_hash = _c.defaultdict(list)
    for r in shipped:
        _by_hash[hashlib.sha256(
            (ROOT / r["path"]).read_bytes()).hexdigest()].append(r)
    _dup_groups = [v for v in _by_hash.values() if len(v) > 1]
    _dup_waste = sum(sum(x["rgba_mib"] for x in v[1:])
                     for v in _dup_groups)
    _dup_bytes = sum(sum((ROOT / x["path"]).stat().st_size
                         for x in v[1:]) for v in _dup_groups)
    def _dup_class(p):
        if "/registry/shared/" in p:
            return "shared_canonical"
        if p.startswith("assets/models/registry/"):
            return "registry_sidecar"
        return "ui_convention"
    _dup_classes = _c.Counter(_dup_class(x["path"])
                              for v in _dup_groups for x in v)
    check("duplicate_shipped_waste_le_2mib", _dup_waste <= 2.0,
          f"dup_groups={len(_dup_groups)}"
          f" waste={_dup_waste:.2f}MiB_rgba"
          f" waste_bytes={_dup_bytes / 1048576:.2f}MiB"
          f" classes={dict(sorted(_dup_classes.items()))}")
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
                      "all_shipped_mib": round(total, 2), "always_mib": round(always, 2), "briarford_registry_mib": round(briar, 2), "worst_region": worst_region[0], "worst_region_mib": round(worst_region[1], 2), "worst_resident_mib": round(worst_resident, 2),
                      "all_assets_mib": round(sum(r['rgba_mib'] for r in rows), 2),
                      "target_mib": TARGET_MIB, "hard_mib": HARD_MIB,
                      "top_shipped": [(r["path"], round(r["rgba_mib"], 2))
                                      for r in sorted(shipped, key=lambda r: -r["rgba_mib"])[:5]],
                      "top_always": [(p, round(m, 2)) for p, m in
                                     sorted(always_map.items(),
                                            key=lambda kv: -kv[1])[:5]],
                      "missing_import_count": len(missing),
                      "missing_import_mib": round(
                          sum(m for _, m in missing), 2)}))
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
