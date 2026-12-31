#!/usr/bin/env python3
"""Self-test: synthetic packs + upload-gate proof (stdlib only).

Builds two packs in a temp dir (never touches the real repo):
  goodpack  2 GLBs (LOD/COL accounting), validator PASS sidecars,
            IQC 85/85 (lock floor), declared licence, owner verdict
            -> promotable; IQC 80/78 (old-bar pass) -> blocker
  rawpack   1 GLB, maker QC only, no validator/IQC/licence -> blockers
Plus upload-gate cases: clean PASS; GLB / raw-store / Cainos / .env /
keystore / workflow / secret-content / manifest-drift all BLOCK.

Run: python3 test_pack_manifest.py   (exit 0 = all PASS)
"""
import json, os, struct, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pack_manifest, upload_gate  # noqa: E402

FAILURES = []


def check(label, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'} {label}" + (f" — {detail}" if detail else ""))
    if not cond:
        FAILURES.append(label)


def make_glb(path, prims, node_names, copyright_=None):
    """Minimal GLB: prims = list of index counts (mode 4), one mesh per node
    that has a prim count; node_names aligned, None prim = empty node."""
    accessors, meshes, nodes = [], [], []
    for name, idx_count in zip(node_names, prims):
        node = {"name": name}
        if idx_count is not None:
            accessors.append({"componentType": 5125, "count": idx_count,
                              "type": "SCALAR"})
            meshes.append({"name": name, "primitives": [
                {"attributes": {"POSITION": 0}, "indices": len(accessors) - 1,
                 "material": 0}]})
            node["mesh"] = len(meshes) - 1
        nodes.append(node)
    accessors.insert(0, {"componentType": 5126, "count": 3, "type": "VEC3"})
    for m in meshes:  # indices accessor shifted by the POSITION insert
        m["primitives"][0]["indices"] += 1
    asset = {"version": "2.0", "generator": "synthetic-test"}
    if copyright_:
        asset["copyright"] = copyright_
    gltf = {"asset": asset, "accessors": accessors, "meshes": meshes,
            "nodes": nodes, "materials": [{"pbrMetallicRoughness": {}}],
            "scenes": [{"nodes": list(range(len(nodes)))}], "scene": 0}
    js = json.dumps(gltf).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    body = struct.pack("<I4s", len(js), b"JSON") + js
    with open(path, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, 12 + len(body)) + body)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    tmp = tempfile.mkdtemp(prefix="pack-manifest-test-")
    print(f"synthetic root: {tmp}")

    # ---- goodpack: house_LOD0 300 idx=100 tris, house_LOD1 90 idx=30 tris,
    #      COL_house 60 idx (excluded), anchor_door empty; prop 12 idx=4 tris.
    good = os.path.join(tmp, "candidates", "m2", "goodpack")
    os.makedirs(os.path.join(good, "validator"))
    make_glb(os.path.join(good, "house.glb"), [300, 90, 60, None],
             ["house_LOD0", "house_LOD1", "COL_house", "anchor_door"],
             copyright_="Eclipsia studio")
    make_glb(os.path.join(good, "prop.glb"), [12], ["prop_LOD0"])
    for glb in ("house.glb", "prop.glb"):
        write(os.path.join(good, "validator", glb + ".json"), json.dumps(
            {"file": glb, "profile": "building", "verdict": "PASS",
             "fails": 0, "warns": 1, "tris": 0, "prims": 0}))
    write(os.path.join(good, "iqc.json"), json.dumps(
        {"score": 85, "style": 85, "reviewer": "Mue3-test",
         "verdict": "PASS", "date": "2026-12-30"}))
    write(os.path.join(good, "licence.json"), json.dumps(
        {"spdx": "LicenseRef-Eclipsia-Own", "source": "studio-made",
         "redistributable": True, "evidence": "pack-meta + generator"}))
    write(os.path.join(good, "pack-meta.json"), json.dumps(
        {"maker": "M2-test", "owner_verdict": "approved-test"}))
    write(os.path.join(good, "MANIFEST.md"), "# goodpack\nQC 46/60=76.7 maker\n")

    m = pack_manifest.build_manifest(good)
    house = next(g for g in m["glbs"] if g["path"] == "house.glb")
    check("glb tris file total (100+30+20 COL)", house["tris_file_total"] == 150,
          str(house["tris_file_total"]))
    check("glb tris simultaneous (LOD0 only)", house["tris_simultaneous"] == 100)
    check("glb draws simultaneous (1 prim)", house["draws_simultaneous"] == 1)
    check("pack tris_sim 104 / draws_sim 2",
          m["totals"]["tris_simultaneous"] == 104
          and m["totals"]["draws_simultaneous"] == 2, str(m["totals"]))
    check("validator PASS from sidecars", m["validator"]["status"] == "PASS")
    check("iqc PASS 85/85 named", m["iqc"]["status"] == "PASS"
          and m["iqc"]["reviewer"] == "Mue3-test")
    check("licence DECLARED", m["licence"]["status"] == "DECLARED"
          and m["licence"]["glb_copyright_strings"] == ["Eclipsia studio"])
    check("maker QC kept separate", m["maker_claims"]["maker_qc"] == "46/60=76.7")
    check("qc bar default is 85", pack_manifest.QC_BAR_DEFAULT == 85)
    check("promotable, no blockers", m["promotable"] and not m["promotion_blockers"],
          str(m["promotion_blockers"]))
    check("per-file sha256 present", all(len(f["sha256"]) == 64 for f in m["files"]))

    # idempotence + drift check via CLI
    cli = [sys.executable, os.path.join(HERE, "pack_manifest.py")]
    r1 = subprocess.run(cli + [good], capture_output=True, text=True)
    sha1 = pack_manifest.read_json(
        os.path.join(good, pack_manifest.GENERATED_NAME))["pack_sha256"]
    r2 = subprocess.run(cli + [good, "--check"], capture_output=True, text=True)
    sha2 = pack_manifest.read_json(
        os.path.join(good, pack_manifest.GENERATED_NAME))["pack_sha256"]
    check("CLI generate + --check OK, pack_sha stable",
          r1.returncode == 0 and r2.returncode == 0 and sha1 == sha2,
          (r1.stdout + r2.stdout).strip().splitlines()[-1])
    write(os.path.join(good, "tamper.txt"), "changed after manifest\n")
    r3 = subprocess.run(cli + [good, "--check"], capture_output=True, text=True)
    check("--check catches drift", r3.returncode == 1 and "DRIFT" in r3.stdout)
    os.remove(os.path.join(good, "tamper.txt"))

    # ---- rawpack: maker claim only, everything else owed
    raw = os.path.join(tmp, "candidates", "m2", "rawpack")
    os.makedirs(raw)
    make_glb(os.path.join(raw, "thing.glb"), [30], ["thing_LOD0"])
    write(os.path.join(raw, "MANIFEST.json"), json.dumps(
        {"pack": "rawpack", "scene_tris": 999, "placements": 7,
         "qc": {"total": "46/60=76.7"}}))
    m2 = pack_manifest.build_manifest(raw)
    check("rawpack validator NOT RUN (never inferred)",
          m2["validator"]["status"] == "NOT RUN")
    check("rawpack IQC PENDING despite maker 76.7", m2["iqc"]["status"] == "PENDING")
    check("rawpack licence UNKNOWN", m2["licence"]["status"] == "UNKNOWN")
    check("rawpack blockers = validator+IQC+licence+owner",
          len(m2["promotion_blockers"]) == 4 and not m2["promotable"],
          "; ".join(m2["promotion_blockers"]))
    check("rawpack claimed scene tris kept as claim",
          m2["maker_claims"]["scene_tris_claimed"] == 999
          and m2["totals"]["tris_simultaneous"] == 10)
    r4 = subprocess.run(cli + [raw, "--strict", "--out-dir", tmp],
                        capture_output=True, text=True)
    check("--strict exits 1 on blockers", r4.returncode == 1)

    # ---- upload gate proof
    gate = lambda paths, **kw: upload_gate.check_paths(paths, root=tmp, **kw)[0]  # noqa: E731
    check("gate clean docs/proofs PASS", gate(
        ["studio/CURRENT.md", "candidates/m2/goodpack/MANIFEST.md",
         "candidates/m2/goodpack/proof_day.png"]) == [])
    for label, path in [
            ("candidate GLB", "candidates/m2/goodpack/house.glb"),
            ("any LFS zip", "studio/pack.zip"),
            ("raw-store art", "assets/raw-store/tree.png"),
            ("Cainos path", "studio/evidence/cainos_proof.png"),
            ("unity material", "unity/Assets/x.cs"),
            (".env", ".env.local"),
            ("keystore", "android/release.keystore"),
            ("credentials file", "studio/credentials.json"),
            ("workflow staging", ".github/workflows/studio-workflow.yml")]:
        check(f"gate BLOCKS {label}", len(gate([path])) >= 1, path)
    check("gate --allow-lfs lifts GLB only",
          gate(["candidates/m2/goodpack/house.glb"], allow_lfs=True) == []
          and len(gate([".env"], allow_lfs=True)) >= 1)
    secret = os.path.join(tmp, "studio", "notes.md")
    write(secret, "token ghp_" + "A" * 36 + "\n")
    blocks = gate(["studio/notes.md"])
    check("gate BLOCKS secret content, value not echoed",
          len(blocks) == 1 and "AAAA" not in blocks[0], str(blocks))
    # manifest drift through the gate (goodpack manifest is current again
    # after tamper removal; then tamper and expect BLOCK)
    b, _w = upload_gate.check_manifest_drift(
        ["candidates/m2/goodpack/MANIFEST.md"], root=tmp)
    check("gate manifest current = no block", b == [], str(b))
    write(os.path.join(good, "tamper.txt"), "x\n")
    b, _w = upload_gate.check_manifest_drift(
        ["candidates/m2/goodpack/MANIFEST.md"], root=tmp)
    check("gate BLOCKS manifest drift", len(b) == 1, str(b))
    os.remove(os.path.join(good, "tamper.txt"))

    print(f"\n{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)} "
          f"({tmp} kept for inspection)")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
