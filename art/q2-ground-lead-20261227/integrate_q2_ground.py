#!/usr/bin/env python3
"""Q-2 ground integration reconciler — PREP ONLY until Q-0 frozen stamp.

Default mode is read-only --check. --apply refuses unless ALL hold:
  1. --stamp-file PATH exists (Q-0 frozen stamp; coordinator-issued),
  2. --tree-free-confirmed flag (coordinator says Q-0/Q-1 released tree),
  3. every source hash matches q2 integration-manifest-hashed.json,
  4. backup dir is created first (destinations + .meta, with hashes).
It never deletes, never touches superseded files, never edits .meta
(GUID/PPU/pivot preserved by not touching them; missing .meta = abort,
Unity import must be an explicit integrator step, not silent here).

Known delta at prep time (2026-12-27 03:21Z): 217/226 destinations already
match Q-2 hashes (Q-0/Q-1 integrated the 220 adjudication set); 9 differ:
3 decal_cobble_frame_breaker_{a,b,c} (Q-0 diamond-clipped its own way,
Docs manifest transform note) and 6 skirt/trim_corrupted_* (Q-0
regenerated its own, Docs corrupted_skirt_trim_regenerated). Those 9 are
NOT overwritten unless --adopt-q2-repaired is passed after independent
QC/coordinator decision — maker does not silently replace integrator work.
"""
from __future__ import annotations
import argparse, hashlib, json, pathlib, shutil, sys, datetime

WS = pathlib.Path.home() / "workspace"
MANIFEST = WS / "your_files/q2-ground-20261227/integration-manifest-hashed.json"
PROJECT = WS / "Eclipsia"
DELTA9 = {
    "decal_cobble_frame_breaker_a.png", "decal_cobble_frame_breaker_b.png",
    "decal_cobble_frame_breaker_c.png", "skirt_corrupted_s_a.png",
    "skirt_corrupted_sw_a.png", "skirt_corrupted_w_a.png",
    "trim_corrupted_e_a.png", "trim_corrupted_n_a.png",
    "trim_corrupted_ne_a.png",
}

def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def source_path(rel: str) -> pathlib.Path:
    for base in (WS / "your_files", WS / "your_files/q2-ground-20261227"):
        p = base / rel
        if p.exists():
            return p
    return WS / "your_files" / rel

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="read-only (default)")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--stamp-file", type=pathlib.Path)
    ap.add_argument("--tree-free-confirmed", action="store_true")
    ap.add_argument("--adopt-q2-repaired", action="store_true",
                    help="overwrite the 9 delta files with Q-2 repaired versions")
    ap.add_argument("--backup-dir", type=pathlib.Path)
    ap.add_argument("--rollback", type=pathlib.Path, metavar="BACKUP_DIR")
    a = ap.parse_args()

    if a.rollback:
        # Restore only files recorded in backup manifest; never delete extras.
        man = json.loads((a.rollback / "backup-manifest.json").read_text())
        for e in man["files"]:
            if e.get("was_missing"):
                print(f"NOTE {e['destination']} did not exist before; "
                      "removal is a coordinator decision, not done here")
                continue
            src = a.rollback / e["backup_rel"]
            dst = PROJECT / e["destination"]
            if sha(src) != e["sha256"]:
                print(f"ABORT rollback hash mismatch {e['destination']}"); return 2
            shutil.copyfile(src, dst)
            print(f"restored {e['destination']}")
        print("rollback done; re-run validators/gate before claiming anything")
        return 0

    data = json.loads(MANIFEST.read_text())
    entries = data["integrate"]
    assert len(entries) == 226, len(entries)
    assert len(data["superseded"]) == 129
    src_bad, match, diff, missing, meta_missing = [], [], [], [], []
    for e in entries:
        s = source_path(e["source"])
        if not s.exists() or sha(s) != e["sha256"]:
            src_bad.append(e["source"]); continue
        d = PROJECT / e["destination"]
        if not d.exists():
            missing.append(e["destination"])
        elif sha(d) == e["sha256"]:
            match.append(e["destination"])
        else:
            diff.append(e["destination"])
        if d.exists() and not pathlib.Path(str(d) + ".meta").exists():
            meta_missing.append(e["destination"])
    print(f"sources_bad={len(src_bad)} dest_match={len(match)} "
          f"dest_diff={len(diff)} dest_missing={len(missing)} "
          f"meta_missing={len(meta_missing)} superseded_label_only=129")
    for x in diff: print("  DIFF", x)
    for x in missing: print("  MISSING", x)
    for x in src_bad: print("  SRC_BAD", x)
    if src_bad:
        print("FAIL: source hashes do not match manifest"); return 1
    if not a.apply:
        print("CHECK ONLY (read-only). No files written.")
        return 0

    # --- apply gates: fail closed ---
    if not a.stamp_file or not a.stamp_file.exists():
        print("BLOCKED: no Q-0 frozen stamp file; refusing to edit live tree")
        return 3
    if not a.tree_free_confirmed:
        print("BLOCKED: --tree-free-confirmed not given by coordinator")
        return 3
    if meta_missing:
        print("BLOCKED: destinations without .meta:", meta_missing); return 3

    todo = [e for e in entries
            if (PROJECT / e["destination"]) not in [PROJECT / m for m in match]
            and (a.adopt_q2_repaired
                 or pathlib.Path(e["destination"]).name not in DELTA9)]
    skipped = [e["destination"] for e in entries
               if pathlib.Path(e["destination"]).name in DELTA9
               and not a.adopt_q2_repaired
               and e["destination"] in diff]
    print(f"to_write={len(todo)} skipped_delta9={len(skipped)}")
    for x in skipped: print("  SKIP (needs QC decision)", x)
    if not todo:
        print("Nothing to write; tree already reconciled except skipped delta.")
        return 0

    backup = a.backup_dir or (WS / "your_files/q2-ground-lead-20261227"
        / f"backup-{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}")
    backup.mkdir(parents=True, exist_ok=False)
    records = []
    for e in todo:  # backup BEFORE any write
        d = PROJECT / e["destination"]
        if d.exists():
            rel = e["destination"]
            bp = backup / rel; bp.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(d, bp)
            mp = pathlib.Path(str(d) + ".meta")
            if mp.exists():
                shutil.copyfile(mp, pathlib.Path(str(bp) + ".meta"))
            records.append({"destination": rel, "backup_rel": rel,
                            "sha256": sha(d)})
        else:
            records.append({"destination": e["destination"],
                            "backup_rel": None, "sha256": None,
                            "was_missing": True})
    (backup / "backup-manifest.json").write_text(json.dumps(
        {"stamp_file": str(a.stamp_file), "files": records}, indent=1))
    print(f"backup written: {backup} ({len(records)} entries)")

    for e in todo:
        d = PROJECT / e["destination"]
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_path(e["source"]), d)  # .meta untouched
        assert sha(d) == e["sha256"], e["destination"]
        print("wrote", e["destination"])
    print("APPLY done (candidate only, 0 final). Next: transitions regen "
          "plan, atlas repack, compile, validators, gate, proof captures.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
