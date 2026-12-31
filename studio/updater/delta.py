#!/usr/bin/env python3
"""Delta update builder (spec SIGNED-UPDATER.md §7).

A release inventory is [{path, sha256, size}] for every content file.
Diffing the previous release inventory against the new one gives:
  changed+added -> the only files packed into the delta PCK (download)
  deleted       -> tombstone list in the signed manifest (a PCK overlay
                   cannot delete base-APK files; the client records the
                   tombstones and content lookups must honour them)
  unchanged     -> not downloaded again. This is the whole point.

Schema-2 manifest fields added by build_delta_fields():
  delta_from_version_code, files (full target inventory), deleted,
  pck (delta pack), full_pck (optional, for clients skipping versions).
"""
import hashlib
import json
import sys
from pathlib import Path

CONTENT_ROOTS = ["scripts", "scenes", "shaders", "godrays", "assets"]
CONTENT_EXTS = {".gd", ".tscn", ".gdshader", ".gdshaderinc", ".tres",
                ".uid", ".glb", ".png", ".jpg", ".webp", ".ogg", ".wav",
                ".json", ".cfg"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inventory_tree(root: Path, roots=CONTENT_ROOTS, exts=CONTENT_EXTS):
    """Inventory content files under root/<roots>, res://-relative paths."""
    out = []
    for rel_root in roots:
        base = root / rel_root
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            if p.is_file() and p.suffix in exts:
                data = p.read_bytes()
                out.append({"path": p.relative_to(root).as_posix(),
                            "sha256": sha256_bytes(data),
                            "size": len(data)})
    return sorted(out, key=lambda e: e["path"])


def diff_inventories(old: list, new: list) -> dict:
    """old/new: inventory lists. Returns download/delete/unchanged."""
    old_by = {e["path"]: e for e in old}
    new_by = {e["path"]: e for e in new}
    download = [e for p, e in sorted(new_by.items())
                if p not in old_by or old_by[p]["sha256"] != e["sha256"]]
    deleted = sorted(p for p in old_by if p not in new_by)
    unchanged = [p for p in sorted(new_by)
                 if p in old_by and old_by[p]["sha256"] == new_by[p]["sha256"]]
    return {"download": download, "deleted": deleted,
            "unchanged": unchanged,
            "download_bytes": sum(e["size"] for e in download),
            "full_bytes": sum(e["size"] for e in new)}


def build_delta_fields(old: list, new: list, from_version_code: int) -> dict:
    """Manifest fields for schema 2 (pck/full_pck filled by pack builder)."""
    d = diff_inventories(old, new)
    return {"schema": 2,
            "delta_from_version_code": from_version_code,
            "files": new,
            "deleted": d["deleted"],
            "_delta_download_paths": [e["path"] for e in d["download"]]}


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "inventory":
        print(json.dumps(inventory_tree(Path(sys.argv[2])), indent=1))
    elif len(sys.argv) == 4 and sys.argv[1] == "diff":
        old = json.loads(Path(sys.argv[2]).read_text())
        new = json.loads(Path(sys.argv[3]).read_text())
        d = diff_inventories(old, new)
        print(json.dumps({**d, "download": [e["path"] for e in d["download"]]},
                         indent=1))
    else:
        print(__doc__)
        sys.exit(2)
