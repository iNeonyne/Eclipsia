#!/usr/bin/env python3
"""Eclipsia asset validator/catalog (Blazium 0.9.149, 3D isometric).

Parses the actual project tree — never hardcodes expected counts.
Rules (docs/ASSET_OPTIMIZATION.md):
  FAIL  duplicate file content (same SHA-256) inside shipped assets/
  FAIL  PNG without sibling .import, or compress/mode != 0 (lossless),
        or mipmaps/generate != false (pixel art, nearest)
  FAIL  PNG dimension > 4096 (Android texture limit risk)
  FAIL  non-snake_case filename in shipped assets (legacy allowlist file
        tools/asset_legacy_allowlist.txt, one name per line)
  WARN  PNG dimension > 2048 (atlas/VRAM budget review)
  WARN  transparent-border waste > 35% of canvas (trim or AtlasTexture region)
  WARN  > 1024 distinct RGBA colours (palette discipline review)
  WARN  WAV > 512 KiB (short SFX -> WAV/QOA; long -> OGG Vorbis)
  WARN  asset not referenced by any scene/script/data/resource text
3D scope: .glb/.gltf are shipped assets (glTF magic/version/JSON
chunk, >=1 mesh, external buffer/image URIs must exist, >8MiB WARN,
hyphenated registry ids allowed); PNGs under assets/models/ are
model textures — dimension limits only, no 2D import/palette/alpha
rules (3D textures use mipmaps; LOD atlas dupes WARN, not FAIL).
Catalog mode writes used/unused + duplicate groups as JSON/Markdown.

Usage:
  asset_validator.py [--root DIR] [--catalog OUT.md] [--json OUT.json]
  asset_validator.py --self-test   # mutation check: bad fixture must FAIL
Exit: 0 = no FAIL, 1 = FAIL present, 2 = usage/io error.
"""
import argparse, hashlib, json, re, struct, sys, tempfile
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("FAIL PIL required (validator/packer)"); sys.exit(2)

ASSET_EXT = {".png", ".jpg", ".jpeg", ".wav", ".ogg", ".svg", ".glb", ".gltf"}
TEXT_EXT = {".tscn", ".tres", ".gd", ".cfg", ".json", ".md", ".godot", ".txt"}
SNAKE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
MODEL_ID = re.compile(r"^(?:[a-z0-9]+|LOD[0-9]+)(?:[_-](?:[a-z0-9]+|LOD[0-9]+))*$")
SKIP_DIRS = {"qa"}  # evidence only, not shipped art


def sha(p: Path) -> str:
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()


def collect(root: Path):
    assets = []
    for p in sorted((root / "assets").rglob("*")):
        if p.is_file() and p.suffix.lower() in ASSET_EXT:
            rel = p.relative_to(root).as_posix()
            if any(part in SKIP_DIRS for part in p.relative_to(root / "assets").parts[:-1]):
                continue
            assets.append((p, rel))
    return assets


def referenced(root: Path):
    blob = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in TEXT_EXT and "assets" not in p.parts:
            try:
                blob.append(p.read_text(errors="ignore"))
            except OSError:
                pass
    text = "\n".join(blob)
    # also export preset / project config at root
    for name in ("project.godot", "export_presets.cfg"):
        f = root / name
        if f.exists():
            text += f.read_text(errors="ignore")
    return text


def is_model_texture(rel: str) -> bool:
    return rel.startswith("assets/models/") and rel.lower().endswith(".png")

def validate_gltf(p: Path, rel: str, fails, warns):
    """Structural GLB/glTF check; returns mesh count or None."""
    data = p.read_bytes()
    if len(data) > 8 * 1024 * 1024:
        warns.append(f"model >8MiB review: {rel} {len(data)//1048576}MiB")
    doc = None
    if p.suffix.lower() == ".glb":
        if len(data) < 20 or data[:4] != b"glTF":
            fails.append(f"glb bad magic: {rel}"); return None
        version, length = struct.unpack("<II", data[4:12])
        if version != 2:
            fails.append(f"glb version !=2: {rel} v{version}")
        if length != len(data):
            fails.append(f"glb length mismatch: {rel} {length}!={len(data)}")
        clen, ctype = struct.unpack("<I4s", data[12:20])
        if ctype != b"JSON" or 20 + clen > len(data):
            fails.append(f"glb bad JSON chunk: {rel}"); return None
        try:
            doc = json.loads(data[20:20 + clen])
        except ValueError:
            fails.append(f"glb JSON unparseable: {rel}"); return None
    else:
        try:
            doc = json.loads(data)
        except ValueError:
            fails.append(f"gltf JSON unparseable: {rel}"); return None
    meshes = len(doc.get("meshes", []))
    if meshes == 0:
        fails.append(f"model has no meshes: {rel}")
    for kind in ("buffers", "images"):
        for item in doc.get(kind, []):
            uri = item.get("uri", "")
            if uri and not uri.startswith("data:") and "://" not in uri:
                if not (p.parent / uri).exists():
                    fails.append(f"model missing {kind[:-1]} uri {uri}: {rel}")
    return meshes


def validate(root: Path):
    fails, warns, catalog = [], [], []
    allow = set()
    af = root / "tools" / "asset_legacy_allowlist.txt"
    if af.exists():
        allow = {l.strip() for l in af.read_text().splitlines() if l.strip() and not l.startswith("#")}
    ref_text = referenced(root)
    by_hash = {}
    for p, rel in collect(root):
        entry = {"path": rel, "bytes": p.stat().st_size, "sha256": sha(p)[:12],
                 "used": (rel in ref_text or p.name in ref_text)}
        by_hash.setdefault(entry["sha256"], []).append(rel)
        model_tex = is_model_texture(rel)
        if p.suffix.lower() in (".glb", ".gltf") or model_tex:
            if not MODEL_ID.match(p.stem) and p.name not in allow:
                fails.append(f"naming not model_id: {rel}")
        elif not SNAKE.match(p.stem) and p.name not in allow:
            fails.append(f"naming not snake_case: {rel}")
        if p.suffix.lower() in (".glb", ".gltf"):
            entry["meshes"] = validate_gltf(p, rel, fails, warns)
        if p.suffix.lower() == ".png" and model_tex:
            with Image.open(p) as im:
                w, h = im.size
                entry["size"] = f"{w}x{h}"
                if max(w, h) > 4096:
                    fails.append(f"dimension >4096: {rel} {w}x{h}")
                elif max(w, h) > 2048:
                    warns.append(f"dimension >2048 review atlas/VRAM: {rel} {w}x{h}")
        elif p.suffix.lower() == ".png":
            imp = Path(str(p) + ".import")
            if not imp.exists():
                fails.append(f"missing .import: {rel}")
            else:
                t = imp.read_text(errors="ignore")
                if "compress/mode=0" not in t:
                    fails.append(f"import not lossless compress/mode=0: {rel}")
                if "mipmaps/generate=false" not in t:
                    fails.append(f"import mipmaps not off: {rel}")
            with Image.open(p) as im:
                w, h = im.size
                entry["size"] = f"{w}x{h}"
                if max(w, h) > 4096:
                    fails.append(f"dimension >4096: {rel} {w}x{h}")
                elif max(w, h) > 2048:
                    warns.append(f"dimension >2048 review atlas/VRAM: {rel} {w}x{h}")
                rgba = im.convert("RGBA")
                bbox = rgba.getchannel("A").getbbox()
                if bbox:
                    used_area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1])
                    waste = 1 - used_area / (w * h)
                    entry["alpha_waste_pct"] = round(waste * 100, 1)
                    if waste > 0.35 and w * h > 16384:
                        warns.append(f"transparent waste {waste:.0%}: {rel} (trim/region)")
                colours = len(set(rgba.getdata()))
                entry["colours"] = colours
                if colours > 1024:
                    warns.append(f"{colours} colours palette review: {rel}")
        if p.suffix.lower() == ".wav" and p.stat().st_size > 512 * 1024:
            warns.append(f"WAV >512KiB, OGG candidate: {rel} {p.stat().st_size//1024}KiB")
        if not entry["used"]:
            warns.append(f"unreferenced (catalog unused): {rel}")
        catalog.append(entry)
    dupes = {k: v for k, v in by_hash.items() if len(v) > 1}
    for k, v in dupes.items():
        if all(is_model_texture(r) for r in v):
            warns.append(f"duplicate model texture {k}: {', '.join(v)}")
        else:
            fails.append(f"duplicate content {k}: {', '.join(v)}")
    return fails, warns, catalog, dupes


# --- Duplicate prevention (Neonyne 2026-12-27: no duplicate packs) ---
# Canonical priority: shipped project assets > your_files (non-cycle first)
# > studio-prep. Before creating/copying any asset, run --hash-check;
# a hash that already exists anywhere in the roots is a FAIL: reference
# the canonical copy instead of creating another pack copy.
DEDUPE_ROOTS = ["workspace/Eclipsia-Godot/assets", "workspace/your_files",
                "workspace/studio-prep"]

def _rank(p: Path) -> tuple:
    s = p.as_posix()
    if "/Eclipsia-Godot/assets/" in s: tier = 0
    elif "/your_files/" in s: tier = 1 if "/cycle" not in s else 2
    else: tier = 3
    return (tier, len(s), s)

def dedupe_groups(roots):
    by = {}
    for r in roots:
        if not r.exists(): continue
        for p in sorted(r.rglob("*")):
            if p.is_file() and p.suffix.lower() in ASSET_EXT:
                by.setdefault(sha(p), []).append(p)
    return {k: sorted(v, key=_rank) for k, v in by.items() if len(v) > 1}

def dedupe(roots, apply=False):
    groups = dedupe_groups(roots)
    extra = [p for v in groups.values() for p in v[1:]]
    freed = sum(p.stat().st_size for p in extra)
    print(f"dedupe: groups {len(groups)} extra copies {len(extra)} "
          f"{freed/1048576:.1f} MiB {'DELETING' if apply else 'dry-run'}")
    for v in groups.values():
        print(f"  keep {v[0]}")
        for p in v[1:]:
            print(f"  {'delete' if apply else 'would delete'} {p}")
            if apply:
                p.unlink()
                imp = Path(str(p) + ".import")
                if imp.exists(): imp.unlink()
    return 1 if extra and not apply else 0

def hash_check(files, roots):
    """Pre-creation gate: FAIL if a new asset's content already exists."""
    existing = {}
    for r in roots:
        if not r.exists(): continue
        for p in r.rglob("*"):
            if p.is_file() and p.suffix.lower() in ASSET_EXT:
                existing.setdefault(sha(p), []).append(p)
    rc = 0
    for f in files:
        f = Path(f).resolve()
        hits = [p for p in existing.get(sha(f), []) if p.resolve() != f]
        if hits:
            rc = 1
            print(f"FAIL duplicate content, use canonical: {f} == {sorted(hits, key=_rank)[0]}")
        else:
            print(f"OK new content: {f}")
    return rc


def self_test() -> int:
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "assets").mkdir(); (root / "tools").mkdir()
        img = Image.new("RGBA", (64, 64), (255, 0, 0, 255))
        img.save(root / "assets" / "Bad Name.png")          # naming FAIL
        img.save(root / "assets" / "dupe_a.png")            # duplicate FAIL
        img.save(root / "assets" / "dupe_b.png")
        for n in ("dupe_a.png", "dupe_b.png"):
            (root / "assets" / (n + ".import")).write_text(
                "compress/mode=2\nmipmaps/generate=true\n")  # import FAIL
        (root / "assets" / "models").mkdir()
        (root / "assets" / "models" / "bad-model.glb").write_bytes(b"NOPE")
        Image.new("RGBA", (32, 32), (0, 255, 0, 255)).save(root / "assets" / "models" / "tex_atlas-512.png")
        fails, warns, _, _ = validate(root)
        kinds = {f.split(":")[0] for f in fails}
        ok = len(fails) >= 4 and any("naming" in k for k in kinds) \
            and any("duplicate" in k for k in kinds) \
            and any("lossless" in k for k in kinds) \
            and any("glb bad magic" in f for f in fails) \
            and not any("tex_atlas" in f for f in fails)
        # duplicate-prevention mutation: hash-check + dedupe must catch copy
        pack = root / "pack"; pack.mkdir()
        img.save(pack / "copy_of_dupe.png")
        ok = ok and hash_check([pack / "copy_of_dupe.png"], [root / "assets"]) == 1
        ok = ok and dedupe([root / "assets", pack], apply=True) == 0 \
            and not (pack / "copy_of_dupe.png").exists() \
            and (root / "assets" / "dupe_a.png").exists()
        print(f"self-test mutation: {'PASS' if ok else 'FAIL'} ({len(fails)} fails caught)")
        for f in fails:
            print("  FAIL", f)
        return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--catalog"); ap.add_argument("--json")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--dedupe", action="store_true",
                    help="report duplicate copies across project+packs (exit 1 if any)")
    ap.add_argument("--apply", action="store_true", help="with --dedupe: delete extras, keep canonical")
    ap.add_argument("--hash-check", nargs="+", metavar="FILE",
                    help="pre-creation gate: FAIL if file content already exists in roots")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    roots = [Path.home() / r for r in DEDUPE_ROOTS]
    if a.hash_check:
        return hash_check(a.hash_check, roots)
    if a.dedupe:
        return dedupe(roots, apply=a.apply)
    root = Path(a.root)
    fails, warns, catalog, dupes = validate(root)
    used = [c for c in catalog if c["used"]]
    print(f"assets {len(catalog)} used {len(used)} unused {len(catalog)-len(used)} "
          f"dupe-groups {len(dupes)} FAIL {len(fails)} WARN {len(warns)}")
    for f in fails: print("FAIL", f)
    for w in warns: print("WARN", w)
    if a.json:
        Path(a.json).write_text(json.dumps(
            {"catalog": catalog, "fails": fails, "warns": warns}, indent=1))
    if a.catalog:
        lines = ["# Asset catalog — used / unused (generated, do not hand-edit)",
                 "", f"Total {len(catalog)} · used {len(used)} · "
                 f"unused {len(catalog)-len(used)} · duplicate groups {len(dupes)}",
                 "", "## Used", ""]
        lines += [f"- `{c['path']}` {c.get('size','')} {c['bytes']}B" for c in used]
        lines += ["", "## Unused (integrate, or delete non-needed after hash/reference check)", ""]
        lines += [f"- `{c['path']}` {c.get('size','')} {c['bytes']}B"
                  for c in catalog if not c["used"]]
        lines += ["", "## Duplicate content groups", ""]
        lines += [f"- {k}: {', '.join(v)}" for k, v in dupes.items()] or ["- none"]
        Path(a.catalog).write_text("\n".join(lines) + "\n")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
