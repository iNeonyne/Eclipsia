#!/usr/bin/env python3
"""Eclipsia upload gate — the check Lefthook runs on pre-commit / pre-push.

Blocks (exit 1, every offender named, secret values never echoed):
  * candidate GLBs and every Git-LFS type (*.glb *.gltf *.blend *.fbx
    *.zip *.tgz *.tar.gz *.pck *.bin) while the LFS budget is exceeded
    (AGENTS-LEAN: candidate GLBs local/gitignored, never plain-git).
    Lift only with --allow-lfs after LFS budget + owner go are recorded.
  * raw purchased/store art: raw-store/, assets-library/,
    AssetStorePackages/, any path containing 'cainos', unity/,
    *.unitypackage, .godot/ caches, the Cainos proof screenshot.
  * secrets: .env*, *.pem/*.key/*.keystore/*.p12/*.pfx, *credentials*,
    *secret*, id_rsa*, plus content patterns (private-key header,
    GitHub/AWS/OpenAI-style tokens) in text files < 1 MiB.
  * .github/workflows/** (upload token lacks workflow scope; mirror
    copy lives at studio/github-workflows/).
  * single files > --max-bytes (default 10 MiB) when present on disk.
  * manifest drift for staged packs that have a generated manifest AND
    their GLBs on disk (fresh clone without local GLBs = WARN NOT RUN,
    not a false FAIL).

This is a guardrail, not a security boundary: --no-verify / LEFTHOOK=0
bypass it locally, so the hourly upload must run it too (see PLAN.md).

Usage:
  upload_gate.py FILE [FILE...]          # lefthook {staged_files}
  upload_gate.py --stdin                 # one path per line (pre-push)
  upload_gate.py --root DIR FILE...      # resolve content checks under DIR
Exit: 0 pass, 1 blocked, 2 usage/IO.
"""
import argparse, os, re, sys

LFS_SUFFIXES = (".glb", ".gltf", ".blend", ".fbx", ".zip", ".tgz",
                ".tar.gz", ".pck", ".bin")
RAW_ART_MARKERS = ("raw-store/", "assets-library/", "assetstorepackages/",
                   "cainos", "unity/", ".godot/",
                   "numbered_briarford_cainos_proof.png")
SECRET_NAME = re.compile(
    r"(^|/)\.env($|\.)|\.(pem|key|keystore|p12|pfx)$|credentials|secret|"
    r"(^|/)id_rsa", re.IGNORECASE)
# Content patterns; assembled so this file does not itself match.
SECRET_CONTENT = [
    ("private-key header", re.compile(r"-----BEGIN [A-Z ]*PRIVATE" + r" KEY-----")),
    ("github token", re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}|github" + r"_pat_[A-Za-z0-9_]{30,}")),
    ("aws access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("openai-style key", re.compile(r"sk-[A-Za-z0-9]{32,}")),
]
SELF_EXEMPT = ("studio/tools/pack_manifest/upload_gate.py",
               "studio/tools/pack_manifest/test_pack_manifest.py")


def check_paths(paths, root=".", max_bytes=10 * 1024 * 1024, allow_lfs=False):
    """Return (blocks, warns): lists of human-readable strings."""
    blocks, warns = [], []
    for raw in paths:
        p = raw.strip().replace("\\", "/")
        while p.startswith("./"):
            p = p[2:]
        if not p:
            continue
        low = p.lower()
        if p.startswith(".github/workflows/"):
            blocks.append(f"{p}: .github/workflows/** never staged "
                          f"(token lacks workflow scope; use studio/github-workflows/)")
        if not allow_lfs and low.endswith(LFS_SUFFIXES):
            blocks.append(f"{p}: LFS-type file blocked while LFS budget exceeded "
                          f"(candidate GLBs stay local; --allow-lfs only after "
                          f"budget restored + owner go)")
        if any(m in low for m in RAW_ART_MARKERS) or low.endswith(".unitypackage"):
            blocks.append(f"{p}: raw store art / Unity / cache — never in public repo")
        if SECRET_NAME.search(p):
            blocks.append(f"{p}: secret-shaped filename — never in public repo")
        disk = os.path.join(root, p) if root else p
        if os.path.isfile(disk):
            size = os.path.getsize(disk)
            if size > max_bytes:
                blocks.append(f"{p}: {size} bytes > {max_bytes} single-file cap")
            if size < 1024 * 1024 and not p.endswith(SELF_EXEMPT):
                try:
                    text = open(disk, encoding="utf-8", errors="strict").read()
                except (UnicodeDecodeError, OSError):
                    text = None
                if text:
                    for label, pat in SECRET_CONTENT:
                        for i, line in enumerate(text.splitlines(), 1):
                            if pat.search(line):
                                blocks.append(f"{p}:{i}: {label} in content "
                                              f"(value not echoed)")
                                break
    return blocks, warns


def check_manifest_drift(paths, root="."):
    """For staged packs with a generated manifest, verify it is current."""
    blocks, warns = [], []
    packs = set()
    for raw in paths:
        p = raw.strip().replace("\\", "/")
        while p.startswith("./"):
            p = p[2:]
        parts = p.split("/")
        # candidates/<maker>/<pack>/<file...> or candidates/<pack>/<file...>
        if len(parts) >= 3 and parts[0] == "candidates":
            packs.add("/".join(parts[:3]) if len(parts) >= 4 else "/".join(parts[:2]))
    if not packs:
        return blocks, warns
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import pack_manifest  # sibling module, stdlib only
    for pack in sorted(packs):
        pack_dir = os.path.join(root, pack)
        gen = os.path.join(pack_dir, pack_manifest.GENERATED_NAME)
        if not os.path.isfile(gen):
            warns.append(f"{pack}: no generated manifest (NOT RUN — "
                         f"run pack_manifest.py {pack})")
            continue
        has_glb = any(fn.lower().endswith(".glb")
                      for _r, _d, fns in os.walk(pack_dir) for fn in fns)
        if not has_glb:
            warns.append(f"{pack}: GLBs not on disk (local-only); "
                         f"manifest drift NOT RUN here")
            continue
        existing = pack_manifest.read_json(gen)
        current = pack_manifest.build_manifest(pack_dir)
        if pack_manifest.strip_volatile(existing or {}) != \
                pack_manifest.strip_volatile(current):
            blocks.append(f"{pack}: generated manifest drift — regenerate with "
                          f"pack_manifest.py {pack} and stage the result")
    return blocks, warns


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--stdin", action="store_true", help="read paths from stdin")
    ap.add_argument("--root", default=".", help="repo root for content checks")
    ap.add_argument("--max-bytes", type=int, default=10 * 1024 * 1024)
    ap.add_argument("--allow-lfs", action="store_true",
                    help="owner-approved only: LFS budget restored")
    ap.add_argument("--no-manifest-check", action="store_true")
    args = ap.parse_args(argv)

    paths = list(args.files)
    if args.stdin:
        paths += [ln.strip() for ln in sys.stdin if ln.strip()]
    if not paths:
        print("upload-gate: no files given — PASS (nothing to check)")
        return 0
    blocks, warns = check_paths(paths, args.root, args.max_bytes, args.allow_lfs)
    if not args.no_manifest_check:
        b2, w2 = check_manifest_drift(paths, args.root)
        blocks += b2
        warns += w2
    for w in warns:
        print(f"WARN {w}")
    if blocks:
        print(f"upload-gate BLOCKED ({len(blocks)}):")
        for b in blocks:
            print(f"  BLOCK {b}")
        return 1
    print(f"upload-gate PASS ({len(paths)} files checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
