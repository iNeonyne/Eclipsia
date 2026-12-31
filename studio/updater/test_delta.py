#!/usr/bin/env python3
"""Delta updater tests: inventory/diff/delete, schema-2 sign/verify,
full-pack fallback choice data, rollback inventory kept. Throwaway key."""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from delta import build_delta_fields, diff_inventories, inventory_tree  # noqa: E402
from updater import Reject, sha256_file, sign, verify  # noqa: E402

fails = 0


def check(name, cond):
    global fails
    print(f"{'PASS' if cond else 'FAIL'}  {name}")
    fails += not cond


with tempfile.TemporaryDirectory() as td:
    d = Path(td)
    v1, v2 = d / "v1", d / "v2"
    for root, files in [(v1, {"scripts/a.gd": "a1", "scripts/b.gd": "same",
                              "assets/model.glb": "MODEL-BYTES" * 1000,
                              "scripts/old.gd": "delete me"}),
                        (v2, {"scripts/a.gd": "a2-changed", "scripts/b.gd": "same",
                              "assets/model.glb": "MODEL-BYTES" * 1000,
                              "scripts/new.gd": "added"})]:
        for rel, text in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
    old, new = inventory_tree(v1), inventory_tree(v2)
    diff = diff_inventories(old, new)
    paths = [e["path"] for e in diff["download"]]
    check("only changed+added download", paths == ["scripts/a.gd", "scripts/new.gd"])
    check("unchanged model NOT re-downloaded",
          "assets/model.glb" in diff["unchanged"] and diff["download_bytes"] < diff["full_bytes"] // 10)
    check("deleted listed", diff["deleted"] == ["scripts/old.gd"])

    priv, pub = d / "priv.pem", d / "pub.pem"
    subprocess.run(["openssl", "genrsa", "-out", str(priv), "3072"],
                   check=True, capture_output=True)
    subprocess.run(["openssl", "rsa", "-in", str(priv), "-pubout",
                    "-out", str(pub)], check=True, capture_output=True)
    delta_pck, full_pck = d / "delta.pck", d / "full.pck"
    delta_pck.write_bytes(b"delta-only-changed-files")
    full_pck.write_bytes(b"full-pack-everything" * 100)
    fields = build_delta_fields(old, new, from_version_code=3)
    fields.pop("_delta_download_paths")
    manifest = {**fields, "game": "Eclipsia", "channel": "preview",
                "version": "0.2", "version_code": 4,
                "min_base_version_code": 1, "save_schema": 1,
                "mandatory": False,
                "pck": {"file_name": "delta.pck", "url": "https://x/delta.pck",
                        "size_bytes": delta_pck.stat().st_size,
                        "sha256": sha256_file(delta_pck)},
                "full_pck": {"file_name": "full.pck", "url": "https://x/full.pck",
                             "size_bytes": full_pck.stat().st_size,
                             "sha256": sha256_file(full_pck)}}
    env = sign(manifest, priv, "test-key-1")
    check("schema2 delta verify", verify(env, delta_pck, {"test-key-1": pub}, 1, "preview", 3)["version_code"] == 4)
    check("schema2 full_pck verify", verify(env, full_pck, {"test-key-1": pub}, 1, "preview", 2, pack_key="full_pck")["version_code"] == 4)
    try:
        verify(env, full_pck, {"test-key-1": pub}, 1, "preview", 3)
        check("delta hash rejects full pack bytes", False)
    except Reject:
        check("delta hash rejects full pack bytes", True)
    bad = sign({**manifest, "files": [{"path": "x", "sha256": "short"}]}, priv, "test-key-1")
    try:
        verify(bad, delta_pck, {"test-key-1": pub}, 1, "preview", 3)
        check("invalid inventory rejected", False)
    except Reject:
        check("invalid inventory rejected", True)

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
