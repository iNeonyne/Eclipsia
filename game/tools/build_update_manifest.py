#!/usr/bin/env python3
"""Build update_manifest.json for a patch PCK (Eclipsia updater).

Usage:
  build_update_manifest.py --pck build/update/patch_v2.pck \
      --patch-version 2 --base-version 0.1.0 \
      --url https://github.com/iNeonyne/Eclipsia/releases/download/updates/patch_v2.pck \
      --out build/update/update_manifest.json [--notes "..."]

The in-game updater (scripts/update/updater.gd) fetches this manifest
from the fixed GitHub Release tag "updates", compares patch_version,
downloads only the pack, and verifies size + SHA-256 before install.
"""
import argparse
import hashlib
import json
import pathlib
import sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pck", required=True)
    ap.add_argument("--patch-version", type=int, required=True)
    ap.add_argument("--base-version", default="0.1.0")
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--notes", default="")
    args = ap.parse_args()

    pck = pathlib.Path(args.pck)
    if not pck.is_file() or pck.suffix != ".pck":
        print(f"error: not a .pck file: {pck}", file=sys.stderr)
        return 2
    if args.patch_version <= 0:
        print("error: --patch-version must be > 0", file=sys.stderr)
        return 2
    if not args.url.startswith("https://"):
        print("error: --url must be https", file=sys.stderr)
        return 2

    digest = hashlib.sha256()
    with pck.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)

    manifest = {
        "schema": 1,
        "base_version": args.base_version,
        "patch_version": args.patch_version,
        "notes": args.notes,
        "pck": {
            "file": pck.name,
            "url": args.url,
            "sha256": digest.hexdigest(),
            "size": pck.stat().st_size,
        },
    }
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"wrote {out}: patch v{args.patch_version}, "
          f"{manifest['pck']['size']} bytes, sha256 {digest.hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
