#!/usr/bin/env python3
"""Offline proof for the Eclipsia unity-updates manifest. No network/publish.

Validates update-manifest.example.json (and out/update-manifest.json if the
editor builder generated one) against the schema's key constraints, and
recomputes sha256/size for any staged files in out/ against the manifest.
Exit 0 = all checks pass.
"""
import hashlib, json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " " + detail))
    if not ok: fails.append(name)

def validate(m, label):
    check(f"{label}:schemaVersion", m.get("schemaVersion") == 1)
    check(f"{label}:channel", m.get("channel") == "unity-updates", str(m.get("channel")))
    check(f"{label}:packageId", m.get("packageId") == "com.studio.eclipsia")
    check(f"{label}:contentSeq", isinstance(m.get("contentSeq"), int) and m["contentSeq"] >= 0)
    files = [m.get("catalog", {})] + list(m.get("bundles", []))
    for f in files:
        check(f"{label}:file:{f.get('fileName')}",
              bool(f.get("fileName")) and re.fullmatch(r"[0-9a-f]{64}", f.get("sha256", "")) is not None
              and isinstance(f.get("sizeBytes"), int) and f["sizeBytes"] >= 0
              and f.get("url", "").startswith("https://github.com/iNeonyne/Eclipsia/releases/download/unity-updates/"))
    check(f"{label}:totalBytes", m.get("totalDownloadBytes") == sum(f["sizeBytes"] for f in files),
          f"{m.get('totalDownloadBytes')} vs {sum(f['sizeBytes'] for f in files)}")
    rb = m.get("rollback", {})
    check(f"{label}:rollback-shape", set(rb) == {"allowed", "previousContentSeq", "previousCatalogUrl", "reason"})
    if rb.get("allowed"):
        check(f"{label}:rollback-target", rb["previousContentSeq"] == m["contentSeq"])

schema = json.loads((HERE / "update-manifest.schema.json").read_text())
check("schema:parses", schema["properties"]["channel"]["const"] == "unity-updates")
example = json.loads((HERE / "update-manifest.example.json").read_text())
validate(example, "example")

out_manifest = HERE / "out" / "update-manifest.json"
if out_manifest.exists():
    m = json.loads(out_manifest.read_text())
    validate(m, "out")
    for f in [m["catalog"]] + m["bundles"]:
        p = HERE / "out" / f["fileName"]
        if not p.exists():
            check(f"out:staged:{f['fileName']}", False, "missing staged file"); continue
        data = p.read_bytes()
        check(f"out:hash:{f['fileName']}",
              hashlib.sha256(data).hexdigest() == f["sha256"] and len(data) == f["sizeBytes"])
    sums = (HERE / "out" / "SHA256SUMS.txt")
    check("out:sha256sums-exists", sums.exists())
else:
    print("NOT RUN out/update-manifest.json (editor builder not run yet)")

print(f"RESULT {'FAIL' if fails else 'PASS'} fails={len(fails)}")
sys.exit(1 if fails else 0)
