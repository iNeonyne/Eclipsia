#!/usr/bin/env python3
"""Asset SHA-256 manifest tool (workflows/129 §3, stdlib only).

Living registry: ``studio/manifests/assets.jsonl`` — one JSON object
per line with fields, in order: ``path`` (repo-relative, never
absolute), ``bytes``, ``sha256`` (lowercase hex), ``source``,
``status`` (blockout|candidate|production), ``user_verdict``
(PASS|FAIL|NOT RUN), ``licence``, ``recorded``.

Commands:
  add <path> --source S --status S --licence L --verdict V --recorded R
      Hash the file under the repo root and append one JSONL row to
      the manifest (default studio/manifests/assets.jsonl, parent
      dirs created). ``production`` requires licence != unknown and
      verdict PASS (§3.1).
  verify [manifest]
      Recompute bytes/sha256 for every row; print PASS/FAIL per row;
      exit nonzero on any mismatch, missing file, malformed row,
      absolute/escaping path, bad status, or production-guard breach.
  snapshot [manifest]
      Print sorted ``<sha256>  <path>  <bytes>`` lines (the §3.1 push
      snapshot shape), sorted by path then sha256.

Repo root: ``--repo-root`` if given; else inferred from a manifest
path of the form ``.../studio/manifests/<file>``; else the nearest
ancestor of the cwd containing both ``studio/`` and ``tools/``;
else the cwd itself. A manifest argument that is relative is
resolved against the cwd first, then the repo root.

The manifest is text, not an asset (§3.3): recording a row here is
never approval to push the asset itself.
"""
import argparse
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path, PurePosixPath, PureWindowsPath

STATUSES = ("blockout", "candidate", "production")
VERDICTS = ("PASS", "FAIL", "NOT RUN")
DEFAULT_MANIFEST = Path("studio") / "manifests" / "assets.jsonl"
_CHUNK = 1024 * 1024


class ManifestError(Exception):
    """User-facing error: message printed to stderr, exit 1."""


def normalize_verdict(raw):
    verdict = re.sub(r"[\s_-]+", " ", str(raw).strip().upper())
    if verdict not in VERDICTS:
        raise ManifestError(
            f"invalid verdict {raw!r}: expected one of {', '.join(VERDICTS)}")
    return verdict


def check_production_guard(status, licence, verdict):
    """§3.1: production requires known licence and a PASS verdict."""
    if status != "production":
        return
    if not str(licence).strip() or str(licence).strip().lower() == "unknown":
        raise ManifestError(
            "status production requires a known licence (got 'unknown')")
    if verdict != "PASS":
        raise ManifestError(
            f"status production requires verdict PASS (got {verdict!r})")


def validate_repo_relative(raw):
    """Return the normalized POSIX repo-relative path, or raise."""
    text = str(raw).strip()
    if not text:
        raise ManifestError("path must not be empty")
    if Path(text).is_absolute() or PureWindowsPath(text).is_absolute() \
            or re.match(r"^[A-Za-z]:", text):
        raise ManifestError(f"absolute paths are not allowed: {raw!r}")
    parts = []
    for part in PurePosixPath(text.replace("\\", "/")).parts:
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                raise ManifestError(f"path escapes the repo root: {raw!r}")
            parts.pop()
        else:
            parts.append(part)
    if not parts:
        raise ManifestError(f"path must name a file inside the repo: {raw!r}")
    return "/".join(parts)


def hash_file(path):
    """Return (bytes, sha256 hex) streaming the file."""
    digest = hashlib.sha256()
    size = 0
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(_CHUNK)
            if not chunk:
                break
            size += len(chunk)
            digest.update(chunk)
    return size, digest.hexdigest()


def find_repo_root(explicit=None, manifest=None):
    if explicit:
        return Path(explicit).expanduser().resolve()
    if manifest:
        candidate = Path(manifest).expanduser()
        if candidate.is_absolute() and candidate.parent.name == "manifests" \
                and candidate.parent.parent.name == "studio":
            return candidate.parent.parent.parent.resolve()
    cwd = Path.cwd().resolve()
    for ancestor in (cwd, *cwd.parents):
        if (ancestor / "studio").is_dir() and (ancestor / "tools").is_dir():
            return ancestor
    return cwd


def resolve_manifest(manifest_arg, repo_root):
    if not manifest_arg:
        return repo_root / DEFAULT_MANIFEST
    candidate = Path(manifest_arg).expanduser()
    if candidate.is_absolute():
        return candidate
    from_cwd = Path.cwd() / candidate
    if from_cwd.exists():
        return from_cwd.resolve()
    return (repo_root / candidate).resolve()


def read_rows(manifest):
    """Yield (line_number, row_dict_or_None, error_or_None)."""
    if not manifest.is_file():
        raise ManifestError(f"manifest not found: {manifest}")
    with open(manifest, "r", encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                yield lineno, None, f"invalid JSON: {exc.msg}"
                continue
            if not isinstance(row, dict):
                yield lineno, None, "row is not a JSON object"
                continue
            yield lineno, row, None


def cmd_add(args):
    repo_root = find_repo_root(args.repo_root, args.manifest)
    rel_path = validate_repo_relative(args.path)
    if args.status not in STATUSES:
        raise ManifestError(
            f"invalid status {args.status!r}: expected one of {', '.join(STATUSES)}")
    verdict = normalize_verdict(args.verdict)
    for label, value in (("source", args.source), ("licence", args.licence),
                         ("recorded", args.recorded)):
        if not str(value).strip():
            raise ManifestError(f"--{label} must not be empty")
    check_production_guard(args.status, args.licence, verdict)

    target = repo_root / rel_path
    if not target.is_file():
        raise ManifestError(f"asset file not found: {rel_path} (under {repo_root})")
    if repo_root.resolve() not in target.resolve().parents:
        raise ManifestError(f"path resolves outside the repo root: {args.path!r}")
    size, sha256 = hash_file(target)
    row = {
        "path": rel_path,
        "bytes": size,
        "sha256": sha256,
        "source": args.source,
        "status": args.status,
        "user_verdict": verdict,
        "licence": args.licence,
        "recorded": args.recorded,
    }
    manifest = resolve_manifest(args.manifest, repo_root)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    with open(manifest, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(json.dumps(row, ensure_ascii=False))
    return 0


def verify_row(row, repo_root):
    """Return a list of failure reasons for one row (empty = PASS)."""
    reasons = []
    for field in ("path", "bytes", "sha256", "source", "status",
                  "user_verdict", "licence", "recorded"):
        if field not in row:
            reasons.append(f"missing field {field!r}")
    if reasons:
        return reasons
    try:
        rel_path = validate_repo_relative(row["path"])
    except ManifestError as exc:
        return [str(exc)]
    if row["status"] not in STATUSES:
        reasons.append(f"invalid status {row['status']!r}")
    try:
        verdict = normalize_verdict(row["user_verdict"])
    except ManifestError as exc:
        reasons.append(str(exc))
        verdict = None
    if verdict is not None and row["status"] in STATUSES:
        try:
            check_production_guard(row["status"], row["licence"], verdict)
        except ManifestError as exc:
            reasons.append(str(exc))
    target = repo_root / rel_path
    if not target.is_file():
        reasons.append("file missing")
        return reasons
    if repo_root.resolve() not in target.resolve().parents:
        reasons.append("path resolves outside the repo root")
        return reasons
    size, sha256 = hash_file(target)
    if row["bytes"] != size:
        reasons.append(f"bytes mismatch: manifest {row['bytes']!r} != actual {size}")
    if str(row["sha256"]).lower() != sha256:
        reasons.append(f"sha256 mismatch: manifest {row['sha256']!r} != actual {sha256}")
    return reasons


def cmd_verify(args):
    manifest_arg = args.manifest_opt or args.manifest
    repo_root = find_repo_root(args.repo_root, manifest_arg)
    manifest = resolve_manifest(manifest_arg, repo_root)
    failures = rows = 0
    for lineno, row, error in read_rows(manifest):
        rows += 1
        if error is not None:
            print(f"FAIL line {lineno}: {error}")
            failures += 1
            continue
        reasons = verify_row(row, repo_root)
        if reasons:
            print(f"FAIL {row.get('path', f'line {lineno}')}: {'; '.join(reasons)}")
            failures += 1
        else:
            print(f"PASS {row['path']}")
    # An empty manifest is a valid zero-asset registry, but say so:
    # a silent exit 0 must never read as assets verified.
    print(f"{'FAIL' if failures else 'PASS'}: {rows} manifest row(s), "
          f"{failures} failure(s)"
          + (" (empty registry: no assets verified)" if rows == 0 else ""))
    return 1 if failures else 0


def cmd_snapshot(args):
    manifest_arg = args.manifest_opt or args.manifest
    repo_root = find_repo_root(args.repo_root, manifest_arg)
    manifest = resolve_manifest(manifest_arg, repo_root)
    lines = []
    for lineno, row, error in read_rows(manifest):
        if error is not None:
            raise ManifestError(f"{manifest} line {lineno}: {error}")
        for field in ("path", "bytes", "sha256"):
            if field not in row:
                raise ManifestError(
                    f"{manifest} line {lineno}: missing field {field!r}")
        rel_path = validate_repo_relative(row["path"])
        lines.append((rel_path, str(row["sha256"]).lower(), row["bytes"]))
    for rel_path, sha256, size in sorted(lines):
        print(f"{sha256}  {rel_path}  {size}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="asset_manifest.py",
        description="Asset SHA-256 manifest (workflows/129 §3).")
    parser.add_argument("--repo-root", default=None,
                        help="repo root (default: inferred, see module docstring)")
    sub = parser.add_subparsers(dest="command", required=True)

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo-root", default=argparse.SUPPRESS,
                        help="repo root (default: inferred)")

    add = sub.add_parser("add", parents=[common],
                         help="hash a file and append a manifest row")
    add.add_argument("path", help="repo-relative asset path (never absolute)")
    add.add_argument("--source", default="studio-authored",
                     help="provenance (default: studio-authored)")
    add.add_argument("--status", default="candidate", choices=STATUSES,
                     help="blockout|candidate|production (default: candidate)")
    add.add_argument("--licence", default="unknown",
                     help="licence terms; 'unknown' blocks production")
    add.add_argument("--verdict", default="NOT RUN",
                     help="user verdict: PASS|FAIL|NOT RUN (default: NOT RUN)")
    add.add_argument("--recorded", default=date.today().isoformat(),
                     help="date + handoff path (default: today)")
    add.add_argument("--manifest", default=None,
                     help="manifest path (default: studio/manifests/assets.jsonl)")
    add.set_defaults(func=cmd_add)

    for name, func, help_text in (
            ("verify", cmd_verify, "recompute hashes; PASS/FAIL per row"),
            ("snapshot", cmd_snapshot, "print sorted sha256/path/bytes lines")):
        cmd = sub.add_parser(name, parents=[common], help=help_text)
        cmd.add_argument("manifest", nargs="?", default=None,
                         help="manifest path (default: studio/manifests/assets.jsonl)")
        cmd.add_argument("--manifest", dest="manifest_opt", default=None,
                         help="manifest path (alternative to positional)")
        cmd.set_defaults(func=func)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except ManifestError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
