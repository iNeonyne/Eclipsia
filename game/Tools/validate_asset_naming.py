"""Asset naming/folder standard validator (standard v2, 2026-12-26).

Current truth (PIXEL_ART_PRODUCTION_BIBLE): 256 PPU is the sole NEW
production tier for world-space art (UI source art also 256, layout
screen-space); existing 48/128 PPU assets are legacy migration inputs,
never blindly upscaled and never a precedent for new production.
Legacy is grandfathered per-file (never mass-renamed -- renames break
GUIDs/Resources paths/scene refs) or, if registered, must carry an
explicit legacyTier=true flag so a new 48/128 registration cannot
sneak in as standard.

    ENV_   environment set pieces/backgrounds   folder Environment  PPU 256
    TIL_   tiles/ground                        folder Tiles        PPU 256
    PROP_  props                               folder Props        PPU 256
    CHAR_  characters/enemies/boss             folder Characters   PPU 256
    VFX_   effects/telegraphs                  folder VFX          PPU 256
    CRY_   crystal shards/forms (white)        folder Crystal      PPU 256
    UI_    HUD/menus/icons/fonts               folder UI           PPU 256
    ANIM_  animation clips/controllers         folder Animation    n/a

Name grammar: PREFIX_Subject[_Token...][_NN][_256].ext -- PascalCase
subject, alphanumeric tokens, direction tokens uppercase
(N NE E SE S SW W NW), frame index exactly two digits, optional
trailing _256 density token (the only 3-digit token allowed), no
spaces/double underscores. Canonical root Assets/Art/<Folder>/;
integration roots Assets/Presentation/Production/ and
Assets/Resources/Production/ are allowed while loading still uses
them, but the category folder segment is still required. 256 sets
are Resources-only (ticket A3-1, 2026-12-27): they live directly
under Assets/Resources/<Name>256/ density roots (Production256,
CityWorld256, Ch1Next256, ...; density root = container, prefix
still checked, _256 suffix + 256 tier required there, no other tier
may use a density root). The Presentation <Name>256 pair trees were
deleted; a manifest entry (or on-disk file) under
Assets/Presentation/<Name>256/ is a stale registration, named in
full by the stale check until the manifest owner prunes it -- it is
never a required pair copy. Paired Presentation/Resources copies
outside density roots share a pairId and must be byte-identical;
unpaired duplicate basenames still fail (Resources.Load ambiguity).
Every registered sprite must declare declaredWorldHeight > 0.

Manifest: asset_naming_manifest.json beside this file. Every in-scope
visual/animation file under Assets/ (png/webp/anim/controller/ttf/otf,
excluding ThirdParty) must be either in legacyGrandfather.paths
(snapshot at adoption) or registered in newAssets with a conforming
name/folder/import meta. Anything else fails: that is the point --
a new asset cannot land unregistered. Audio/scenes/prefabs/code are
out of scope (no prefix was specified for them; audio keeps its
sfx_/amb_/music_ convention).

Usage:
    python3 validate_asset_naming.py              # validate (non-mutating)
    python3 validate_asset_naming.py --self-test  # synthetic good/bad cases
    python3 validate_asset_naming.py --write-grandfather
        # ADOPTION ONLY (integrator): re-snapshot the grandfather list
        # from the current tree. Never run to silence a failure on an
        # asset that should have been registered as new.
    python3 validate_asset_naming.py --prune-stale-grandfather
        # QA/integrator cleanup: drop grandfather entries whose files
        # were deleted/renamed (dead duplicates, replaced sets).
        # Refuses while any on-disk asset is unregistered, so it can
        # never silence a new asset that owes registration; newAssets
        # entries are never pruned (a missing registered asset is a
        # real failure, not stale bookkeeping).
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validator_common import Reporter

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST_PATH = pathlib.Path(__file__).resolve().parent / "asset_naming_manifest.json"

PREFIXES = {
    "ENV": {"folder": "Environment", "extensions": [".png", ".webp"], "ppuTiers": [256]},
    "TIL": {"folder": "Tiles", "extensions": [".png", ".webp"], "ppuTiers": [256]},
    "PROP": {"folder": "Props", "extensions": [".png", ".webp"], "ppuTiers": [256]},
    "CHAR": {"folder": "Characters", "extensions": [".png", ".webp"], "ppuTiers": [256]},
    "VFX": {"folder": "VFX", "extensions": [".png", ".webp"], "ppuTiers": [256]},
    "CRY": {"folder": "Crystal", "extensions": [".png", ".webp"], "ppuTiers": [256]},
    "UI": {"folder": "UI", "extensions": [".png", ".webp", ".ttf", ".otf"], "ppuTiers": [256]},
    "ANIM": {"folder": "Animation", "extensions": [".anim", ".controller"], "ppuTiers": []},
}
ALLOWED_ROOTS = ["Assets/Art", "Assets/Presentation/Production",
                 "Assets/Resources/Production",
                 "Assets/Resources/Production256"]
# Density roots are Resources-only (A3-1). STALE_DENSITY_ROOT_RE
# matches the deleted Presentation pair trees so their leftover
# manifest entries are reported as named stale registrations.
DENSITY_ROOT_RE = re.compile(
    r"^Assets/Resources/[A-Za-z][A-Za-z0-9]*256/")
STALE_DENSITY_ROOT_RE = re.compile(
    r"^Assets/Presentation/[A-Za-z][A-Za-z0-9]*256/")
LEGACY_TIERS = (48, 128)
SCOPE_EXTENSIONS = {".png", ".webp", ".anim", ".controller", ".ttf", ".otf"}
EXCLUDE_PREFIXES = ("Assets/ThirdParty/",)
# Ground-overhaul contract folder (2026-12-27): filenames are the
# GroundField runtime contract (ground_*/trans_*/decal_* lowercase,
# Assets/Data/GroundField.cs) plus original pack names, registered
# in Docs/GROUND-OVERHAUL-MANIFEST.json instead of newAssets (the
# PREFIX grammar cannot express the contract). Files there must be
# in that manifest with a conforming 256 meta; anything else in the
# folder still fails.
GROUND_CONTRACT_PREFIX = "Assets/Resources/Production256/Ground/"
GROUND_MANIFEST_PATH = ROOT / "Docs" / "GROUND-OVERHAUL-MANIFEST.json"
# App-icon exemption (2026-12-27, Agent B): Unity launcher icons are
# not world/UI sprites -- no PREFIX grammar, no PPU tier, fixed
# Assets/AppIcon/ root referenced by ProjectSettings icon slots.
# They register in manifest exemptAssets with a reason instead of
# newAssets; exemption is valid ONLY under this prefix, entries
# must exist on disk, and anything else there still fails.
EXEMPT_PREFIX = "Assets/AppIcon/"
DIRECTIONS = {"N", "NE", "E", "SE", "S", "SW", "W", "NW"}
STATUSES = {"candidate", "production", "final"}
NAME_RE = re.compile(r"^(ENV|TIL|PROP|CHAR|VFX|CRY|UI|ANIM)_"
                     r"[A-Z][A-Za-z0-9]*(_[A-Za-z0-9]+)*$")


def scan_scope(root: pathlib.Path = ROOT) -> list[str]:
    """All in-scope asset paths, repo-relative, sorted."""
    out = []
    assets = root / "Assets"
    for path in assets.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SCOPE_EXTENSIONS:
            continue
        rel = path.relative_to(root).as_posix()
        if rel.startswith(EXCLUDE_PREFIXES):
            continue
        out.append(rel)
    return sorted(out)


def name_errors(filename: str) -> list[str]:
    stem = pathlib.PurePosixPath(filename).stem
    errors = []
    if not NAME_RE.match(stem):
        errors.append(f"name '{filename}' does not match PREFIX_Subject[_Token][_NN]")
        return errors
    for token in stem.split("_")[1:]:
        if token.lower() in {d.lower() for d in DIRECTIONS} and token not in DIRECTIONS:
            errors.append(f"direction token '{token}' must be uppercase {sorted(DIRECTIONS)}")
        if token.isdigit() and len(token) != 2 and token != "256":
            errors.append(f"frame/index token '{token}' must be exactly two digits "
                          "(only trailing density token 256 may be three digits)")
    return errors


def meta_errors(meta_text: str, ppu_tier: int) -> list[str]:
    """Import contract for new sprites (doc 04 section 6): Sprite type,
    declared PPU tier, point filter, compression only as the
    Android ASTC override (ticket B import policy)."""
    errors = []
    m = re.search(r"spritePixelsToUnits:\s*([\d.]+)", meta_text)
    if not m or float(m.group(1)) != ppu_tier:
        errors.append(f"meta spritePixelsToUnits must be {ppu_tier} "
                      f"(found {m.group(1) if m else 'none'})")
    m = re.search(r"filterMode:\s*(\d+)", meta_text)
    if not m or m.group(1) != "0":
        errors.append("meta filterMode must be 0 (point/nearest)")
    if re.search(r"^  textureCompression: [1-9]", meta_text, re.M):
        errors.append("meta top-level textureCompression must be 0")
    for target, fmt, comp in re.findall(
            r"buildTarget: (\w+)\n(?:.*\n)*?\s+textureFormat: (-?\d+)\n"
            r"\s+textureCompression: (\d+)", meta_text):
        if comp != "0" and not (target == "Android"
                                 and fmt in ("48", "50")):
            errors.append(
                "meta textureCompression must be 0 except the "
                "Android ASTC override (format 48/50)")
            break
    m = re.search(r"^\s*textureType:\s*(\d+)", meta_text, re.M)
    if not m or m.group(1) != "8":
        errors.append("meta textureType must be 8 (Sprite 2D/UI)")
    return errors


def is_stale_presentation_256(path: str) -> bool:
    """Leftover registration under a deleted Presentation density
    root (256 sets are Resources-only since A3-1)."""
    return bool(STALE_DENSITY_ROOT_RE.match(path or ""))


def entry_errors(entry: dict, root: pathlib.Path = ROOT,
                 check_files: bool = True) -> list[str]:
    errors = []
    path = entry.get("path", "")
    prefix = entry.get("prefix", "")
    if is_stale_presentation_256(path):
        # One named stale error, not a cascade of root/folder/
        # missing-file errors: the fix is pruning this manifest
        # entry (the Resources copy is canonical), by the manifest
        # owner -- never recreating the Presentation pair copy.
        return [f"stale Presentation density-root registration "
                f"'{path}' (256 sets are Resources-only; prune this "
                "manifest entry, do not recreate the pair copy)"]
    if prefix not in PREFIXES:
        return [f"unknown prefix '{prefix}' (expected one of {sorted(PREFIXES)})"]
    spec = PREFIXES[prefix]
    pure = pathlib.PurePosixPath(path)
    in_256_root = bool(DENSITY_ROOT_RE.match(path))
    if not in_256_root and not any(
            path == r or path.startswith(r + "/") for r in ALLOWED_ROOTS):
        errors.append(f"path '{path}' not under an allowed root {ALLOWED_ROOTS} "
                      "or a <Name>256 density root")
    if spec["folder"] not in pure.parts and not in_256_root:
        errors.append(f"path '{path}' must contain category folder '{spec['folder']}/'")
    if pure.suffix.lower() not in spec["extensions"]:
        errors.append(f"extension '{pure.suffix}' not allowed for {prefix}_ "
                      f"(allowed {spec['extensions']})")
    if not pure.name.startswith(prefix + "_"):
        errors.append(f"filename '{pure.name}' must start with '{prefix}_'")
    errors += name_errors(pure.name)
    tier = entry.get("ppuTier")
    if spec["ppuTiers"]:
        if tier in LEGACY_TIERS:
            if entry.get("legacyTier") is not True:
                errors.append(f"ppuTier {tier} is legacy-only for {prefix}_; new "
                              "production is 256 (register legacy with legacyTier=true)")
        elif tier not in spec["ppuTiers"]:
            errors.append(f"ppuTier {tier} not allowed for {prefix}_ (allowed {spec['ppuTiers']})")
        if entry.get("legacyTier") is True and tier not in LEGACY_TIERS:
            errors.append("legacyTier=true only applies to 48/128 entries")
        if not (isinstance(entry.get("declaredWorldHeight"), (int, float))
                and entry["declaredWorldHeight"] > 0):
            errors.append("sprite entry must declare declaredWorldHeight > 0")
        if in_256_root:
            if tier != 256:
                errors.append("density (<Name>256) root requires ppuTier 256")
            if not pure.stem.endswith("_256"):
                errors.append("density (<Name>256) root requires trailing _256 name token")
    elif tier is not None:
        errors.append(f"{prefix}_ has no PPU tier; ppuTier must be null")
    if entry.get("status") not in STATUSES:
        errors.append(f"status must be one of {sorted(STATUSES)} "
                      "(candidate/production/final; placeholders do not register)")
    if check_files:
        asset = root / path
        if not asset.is_file():
            errors.append(f"registered asset missing on disk: {path}")
        elif pure.suffix.lower() == ".png" and spec["ppuTiers"]:
            meta = pathlib.Path(str(asset) + ".meta")
            if not meta.is_file():
                errors.append(f"missing .meta for {path} (open Unity once to import)")
            else:
                errors += meta_errors(meta.read_text(errors="ignore"), tier)
    return errors


def validate(manifest: dict, root: pathlib.Path = ROOT) -> Reporter:
    r = Reporter("asset naming/folder standard")
    r.check("manifest prefixes match the standard",
            manifest.get("prefixes") == PREFIXES,
            f"manifest={sorted(manifest.get('prefixes', {}))}")
    manifest_roots = manifest.get("allowedRoots")
    r.check("manifest allowed roots match the standard",
            manifest_roots == ALLOWED_ROOTS,
            "" if manifest_roots == ALLOWED_ROOTS else
            f"stale manifest allowedRoots: extra="
            f"{sorted(set(manifest_roots or []) - set(ALLOWED_ROOTS))} "
            f"missing={sorted(set(ALLOWED_ROOTS) - set(manifest_roots or []))} "
            "(256 density roots are Resources-only; manifest owner "
            "updates allowedRoots)")

    grandfather = manifest.get("legacyGrandfather", {}).get("paths", [])
    new_assets = manifest.get("newAssets", [])
    new_paths = [e.get("path", "") for e in new_assets]
    r.check("grandfather list has no duplicates",
            len(grandfather) == len(set(grandfather)), f"{len(grandfather)} paths")
    r.check("newAssets has no duplicate paths",
            len(new_paths) == len(set(new_paths)), f"{len(new_paths)} entries")
    # Stale Presentation density-root registrations are owned by
    # the dedicated stale check below: excluding them here means
    # the canonical Resources copy is a valid singleton, not half
    # of a required pair, and each stale entry fails exactly once.
    stale_256 = [e.get("path", "") for e in new_assets
                 if is_stale_presentation_256(e.get("path", ""))]
    live_assets = [e for e in new_assets
                   if not is_stale_presentation_256(e.get("path", ""))]
    by_basename: dict[str, list[dict]] = {}
    for e in live_assets:
        by_basename.setdefault(pathlib.PurePosixPath(e.get("path", "")).name,
                               []).append(e)
    dup_bad = []
    for name, entries in by_basename.items():
        if len(entries) == 1:
            continue
        pair_ids = {e.get("pairId") for e in entries}
        roots = {e.get("path", "").split("/")[1] if "/" in e.get("path", "") else ""
                 for e in entries}
        if len(entries) != 2 or len(pair_ids) != 1 or None in pair_ids \
                or roots != {"Presentation", "Resources"}:
            dup_bad.append(name)
            continue
        files = [root / e["path"] for e in entries]
        if all(f.is_file() for f in files) \
                and files[0].read_bytes() != files[1].read_bytes():
            dup_bad.append(name + " (paired copies not byte-identical)")
    r.check("duplicate basenames only as byte-identical Presentation/Resources pairs",
            not dup_bad, f"bad={dup_bad[:5]}")
    overlap = sorted(set(grandfather) & set(new_paths))
    r.check("no asset is both grandfathered and new", not overlap, f"overlap={overlap[:5]}")

    exempt = manifest.get("exemptAssets", [])
    exempt_paths = [e.get("path", "") for e in exempt]
    exempt_bad = []
    for e in exempt:
        ep = e.get("path", "")
        if not ep.startswith(EXEMPT_PREFIX):
            exempt_bad.append(f"{ep}: exemption only under {EXEMPT_PREFIX}")
        if not e.get("reason"):
            exempt_bad.append(f"{ep}: exempt entry needs a reason")
        if ep in set(grandfather) or ep in set(new_paths):
            exempt_bad.append(f"{ep}: both exempt and registered/grandfathered")
    if len(exempt_paths) != len(set(exempt_paths)):
        exempt_bad.append("exemptAssets has duplicate paths")
    on_disk = scan_scope(root)
    for ep in exempt_paths:
        if ep not in set(on_disk):
            exempt_bad.append(f"{ep}: exempt but missing on disk")
    r.check("exempt assets (AppIcon) valid + present", not exempt_bad,
            "; ".join(exempt_bad[:10]) or f"{len(exempt_paths)} exempt")
    ground_files = [p for p in on_disk
                    if p.startswith(GROUND_CONTRACT_PREFIX)]
    unregistered = [p for p in on_disk
                    if p not in set(grandfather)
                    and p not in set(new_paths)
                    and p not in set(exempt_paths)
                    and not p.startswith(GROUND_CONTRACT_PREFIX)]
    r.check("every in-scope asset is grandfathered or registered new",
            not unregistered,
            f"onDisk={len(on_disk)} grandfathered={len(grandfather)} "
            f"new={len(new_paths)} "
            f"unregistered({len(unregistered)}, first 10)="
            f"{unregistered[:10]}")
    ground_bad = []
    ground_registered = set()
    if ground_files:
        try:
            gman = json.loads(
                (root / "Docs" / "GROUND-OVERHAUL-MANIFEST.json")
                .read_text(encoding="utf-8"))
            ground_registered = {a.get("path", "")
                                 for a in gman.get("assets", [])}
            if gman.get("status") == "final":
                ground_bad.append("ground manifest claims final")
        except Exception as exc:  # missing/corrupt registry = fail
            ground_bad.append(f"ground manifest unreadable: {exc}")
        for p in ground_files:
            if p not in ground_registered:
                ground_bad.append(f"{p}: not in ground manifest")
                continue
            meta = pathlib.Path(str(root / p) + ".meta")
            if not meta.is_file():
                ground_bad.append(f"{p}: missing .meta")
            else:
                ground_bad += [f"{p}: {e}" for e in
                               meta_errors(meta.read_text(
                                   errors="ignore"), 256)]
        for p in sorted(ground_registered - set(ground_files)):
            ground_bad.append(f"{p}: registered but missing on disk")
    r.check("ground-contract folder registered + 256 metas",
            not ground_bad,
            (f"ground_bad({len(ground_bad)}, first 10): "
             + "; ".join(ground_bad[:10]))
            if ground_bad else f"{len(ground_files)} ground files")
    stale = [p for p in grandfather if p not in set(on_disk)]
    r.check("grandfather list has no stale (deleted/renamed) entries",
            not stale, f"stale({len(stale)})={stale}")
    # Every stale Presentation density-root registration/file is
    # named in full (no truncation): this list is the manifest
    # owner's prune list, and it must be exactly the stale set.
    stale_on_disk = [p for p in on_disk
                     if is_stale_presentation_256(p)
                     and p not in set(stale_256)]
    r.check("no stale Presentation <Name>256 registrations "
            "(256 sets are Resources-only)",
            not stale_256 and not stale_on_disk,
            f"staleRegistrations({len(stale_256)})={stale_256} "
            f"staleOnDisk({len(stale_on_disk)})={stale_on_disk}"
            if stale_256 or stale_on_disk else
            "0 stale Presentation density-root entries")

    bad = []
    for entry in live_assets:
        for err in entry_errors(entry, root):
            bad.append(f"{entry.get('path')}: {err}")
    r.check("every live new asset conforms (name/folder/ext/PPU/import meta)",
            not bad,
            (f"bad({len(bad)}): " + "; ".join(bad)) if bad else
            f"{len(live_assets)} live new assets checked "
            f"({len(stale_256)} stale excluded, named above)")
    return r


def load_manifest() -> dict:
    with MANIFEST_PATH.open(encoding="utf-8") as fh:
        return json.load(fh)


def prune_stale_grandfather(manifest: dict,
                            on_disk: list[str]) -> tuple[dict, list[str], str]:
    """Pure prune: (manifest, removed, error). Removes only
    grandfather paths absent from on_disk. Refuses (error set,
    manifest untouched) if any on-disk asset is neither
    grandfathered nor registered -- that asset owes registration,
    and pruning must not become a way to look away from it."""
    grandfather = manifest.get("legacyGrandfather", {}).get("paths", [])
    new_paths = {e.get("path", "") for e in manifest.get("newAssets", [])}
    unregistered = [p for p in on_disk
                    if p not in set(grandfather) and p not in new_paths
                    and not p.startswith(GROUND_CONTRACT_PREFIX)]
    if unregistered:
        return manifest, [], (
            f"refusing to prune: {len(unregistered)} unregistered "
            f"asset(s) on disk owe registration first: "
            f"{unregistered[:10]}")
    removed = [p for p in grandfather if p not in set(on_disk)]
    if not removed:
        return manifest, [], ""
    kept = [p for p in grandfather if p in set(on_disk)]
    out = json.loads(json.dumps(manifest))  # deep copy, no aliasing
    out["legacyGrandfather"]["paths"] = kept
    out["legacyGrandfather"]["count"] = len(kept)
    out["legacyGrandfather"]["note"] = (
        out["legacyGrandfather"].get("note", "")
        + f" Pruned {len(removed)} stale grandfather entries "
          f"(deleted dead duplicates/replaced sets) "
          f"2026-12-26 via --prune-stale-grandfather; no on-disk "
          f"asset was unregistered at prune time.")
    return out, removed, ""


def run_prune_stale_grandfather() -> int:
    manifest = load_manifest()
    pruned, removed, error = prune_stale_grandfather(
        manifest, scan_scope())
    if error:
        print(f"[FAIL] {error}")
        return 1
    if not removed:
        print("grandfather list already clean: 0 stale entries")
        return 0
    with MANIFEST_PATH.open("w", encoding="utf-8") as fh:
        json.dump(pruned, fh, indent=1)
        fh.write("\n")
    print(f"pruned {len(removed)} stale grandfather entries; "
          f"{pruned['legacyGrandfather']['count']} remain")
    for path in removed:
        print(f"  - {path}")
    return 0


def write_grandfather() -> int:
    manifest = load_manifest()
    new_paths = {e.get("path", "") for e in manifest.get("newAssets", [])}
    paths = [p for p in scan_scope() if p not in new_paths
             and not p.startswith(GROUND_CONTRACT_PREFIX)]
    manifest["legacyGrandfather"] = {
        "note": "Per-file snapshot at adoption (2026-12-26). Legacy assets "
                "keep their names/GUIDs; do not mass-rename. New assets "
                "register in newAssets instead of joining this list. "
                "Re-snapshot only as an explicit integrator adoption act.",
        "count": len(paths),
        "paths": paths,
    }
    with MANIFEST_PATH.open("w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=1)
        fh.write("\n")
    print(f"grandfather snapshot written: {len(paths)} legacy paths")
    return 0


GOOD_META = ("TextureImporter:\n  textureSettings:\n    filterMode: 0\n"
             "  spritePixelsToUnits: {ppu}\n  textureType: 8\n"
             "  platformSettings:\n  - buildTarget: Android\n"
             "    textureCompression: 0\n")


def self_test() -> int:
    r = Reporter("asset naming self-test (synthetic)")
    good = {"path": "Assets/Art/Characters/CHAR_Elyra_Walk_SE_03.png",
            "prefix": "CHAR", "ppuTier": 256, "declaredWorldHeight": 1.5,
            "status": "candidate"}
    r.check("conforming 256 CHAR frame passes",
            entry_errors(good, check_files=False) == [],
            str(entry_errors(good, check_files=False)))
    good_256 = {"path": "Assets/Resources/Production256/ENV_BriarfordHouse_256.png",
                "prefix": "ENV", "ppuTier": 256, "declaredWorldHeight": 3.5,
                "status": "candidate", "pairId": "ENV_BriarfordHouse_256"}
    r.check("Production256 ENV with _256 token passes",
            entry_errors(good_256, check_files=False) == [],
            str(entry_errors(good_256, check_files=False)))
    good_hd = {"path": "Assets/Art/Props/PROP_SanctuaryShrine.png",
               "prefix": "PROP", "ppuTier": 128, "legacyTier": True,
               "declaredWorldHeight": 3.2, "status": "production"}
    r.check("legacy 128 PROP with legacyTier + declared height passes",
            entry_errors(good_hd, check_files=False) == [])
    bad_cases = [
        ("lowercase legacy-style name", {**good, "path": "Assets/Art/Characters/char_elyra_walk_se_03.png"}),
        ("wrong folder", {**good, "path": "Assets/Art/Props/CHAR_Elyra_Walk_SE_03.png"}),
        ("outside allowed roots", {**good, "path": "Assets/Characters/CHAR_Elyra_Walk_SE_03.png"}),
        ("new 128 CHAR without legacyTier", {**good, "ppuTier": 128}),
        ("new 48 ENV without legacyTier",
         {"path": "Assets/Art/Environment/ENV_House.png", "prefix": "ENV",
          "ppuTier": 48, "declaredWorldHeight": 3.0, "status": "candidate"}),
        ("legacyTier flag on 256 entry", {**good, "legacyTier": True}),
        ("128 PROP without declared height", {k: v for k, v in good_hd.items()
                                             if k != "declaredWorldHeight"}),
        ("256 entry without declared height",
         {k: v for k, v in good.items() if k != "declaredWorldHeight"}),
        ("density root at legacy tier", {**good_256, "ppuTier": 128,
                                               "legacyTier": True}),
        ("density root without _256 token",
         {**good_256, "path": "Assets/Resources/Production256/ENV_House.png"}),
        ("stale Presentation Production256 pair registration",
         {**good_256,
          "path": "Assets/Presentation/Production256/ENV_BriarfordHouse_256.png"}),
        ("stale Presentation CityWorld256 pair registration",
         {**good_256,
          "path": "Assets/Presentation/CityWorld256/ENV_BriarfordHouse_256.png"}),
        ("three-digit non-256 token",
         {**good_256, "path": "Assets/Resources/Production256/ENV_House_100.png"}),
        ("one-digit frame index", {**good, "path": "Assets/Art/Characters/CHAR_Elyra_Walk_SE_3.png"}),
        ("placeholder status", {**good, "status": "placeholder"}),
        ("ANIM with PPU tier", {"path": "Assets/Art/Animation/ANIM_Elyra_Walk.anim",
                                "prefix": "ANIM", "ppuTier": 48, "status": "candidate"}),
        ("prefix/filename mismatch", {**good, "prefix": "VFX",
                                      "path": "Assets/Art/VFX/CHAR_Elyra_Walk_SE_03.png"}),
    ]
    for label, entry in bad_cases:
        r.check(f"rejects {label}", entry_errors(entry, check_files=False) != [])
    r.check("good meta passes", meta_errors(GOOD_META.format(ppu=256), 256) == [])
    r.check("rejects PPU 100 default import",
            meta_errors(GOOD_META.format(ppu=100), 256) != [])
    r.check("rejects bilinear filter",
            meta_errors(GOOD_META.format(ppu=256).replace("filterMode: 0", "filterMode: 1"), 256) != [])
    r.check("rejects compression",
            meta_errors(GOOD_META.format(ppu=48).replace(
                "textureCompression: 0", "textureCompression: 1"), 256) != [])
    # Prune mutations: stale-only removal, refusal over unregistered
    # assets, newAssets never pruned, input manifest not mutated.
    synth = {"legacyGrandfather": {"note": "n", "count": 3, "paths": [
                 "Assets/Presentation/Production/Environment/a.png",
                 "Assets/Resources/Production/Environment/a.png",
                 "Assets/Resources/Production/old_sheet.png"]},
             "newAssets": [{"path": "Assets/Resources/Production256/"
                                     "ENV_House_256.png"}]}
    on_disk = ["Assets/Presentation/Production/Environment/a.png",
               "Assets/Resources/Production256/ENV_House_256.png"]
    pruned, removed, error = prune_stale_grandfather(synth, on_disk)
    r.check("prune removes exactly the stale grandfather entries",
            error == "" and len(removed) == 2
            and pruned["legacyGrandfather"]["paths"] == on_disk[:1]
            and pruned["legacyGrandfather"]["count"] == 1,
            f"removed={removed} error={error}")
    r.check("prune does not mutate the input manifest",
            synth["legacyGrandfather"]["count"] == 3
            and len(synth["legacyGrandfather"]["paths"]) == 3)
    _, removed2, error2 = prune_stale_grandfather(
        synth, on_disk + ["Assets/Resources/Production256/"
                          "ENV_Unregistered_256.png"])
    r.check("prune refuses while an asset is unregistered",
            error2 != "" and removed2 == [], error2)
    _, removed3, error3 = prune_stale_grandfather(
        synth, ["Assets/Presentation/Production/Environment/a.png",
                "Assets/Resources/Production/Environment/a.png",
                "Assets/Resources/Production/old_sheet.png"])
    r.check("prune with a missing registered new asset removes "
            "nothing from newAssets (stale check stays a FAIL)",
            error3 == "" and removed3 == [])
    print(r.render())
    return 0 if r.ok else 1


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--self-test" in argv:
        return self_test()
    if "--write-grandfather" in argv:
        return write_grandfather()
    if "--prune-stale-grandfather" in argv:
        return run_prune_stale_grandfather()
    report = validate(load_manifest())
    print(report.render())
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
