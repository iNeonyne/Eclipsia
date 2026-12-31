#!/usr/bin/env python3
"""Eclipsia generated pack manifest (stdlib only, no deps).

One generated JSON per candidate pack: per-file SHA-256, GLB tris/draws
(simultaneous render set, COL_* excluded, one LOD level at a time — same
accounting as studio/tools/glb_gate/glb_gate.py), validator verdict,
independent QC (IQC), licence, and promotion blockers.

Honesty rules (AGENTS-LEAN): candidate != done. Maker QC parsed from a
pack's own MANIFEST is reported as maker_qc and NEVER promoted to IQC.
Validator/IQC/licence are PASS/declared only from explicit sidecar
evidence; absent evidence = NOT RUN / PENDING / UNKNOWN, never inferred.

Sidecars read from the pack dir (all optional):
  pack-meta.json   {maker, owner_verdict, licence:{...}, iqc:{...}}
  iqc.json         {score, style, reviewer, verdict, date}
  licence.json     {spdx, source, redistributable, evidence}  (or license.json)
  validator/*.json glb_gate --json output ({file, verdict, tris, prims, ...})
                   also *.validator.json anywhere in the pack, or --validator-dir
  MANIFEST.json / stats.json / MANIFEST.md  maker claims (QC, scene tris)

Usage:
  pack_manifest.py PACK [PACK...] [--in-place | --out-dir DIR]
                   [--validator-dir DIR] [--qc-bar 85] [--strict]
  pack_manifest.py PACK --check     # drift check vs existing generated file

Default output: <pack>/pack-manifest.generated.json (--in-place is the
default when neither flag is given). The generated file is excluded from
its own pack hash, so re-running is idempotent.
Exit: 0 ok, 1 --strict blockers / --check drift, 2 usage/IO.
"""
import argparse, hashlib, json, os, re, struct, sys
from datetime import datetime, timezone

SCHEMA = 1
GENERATED_NAME = "pack-manifest.generated.json"
QC_BAR_DEFAULT = 85


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def lod_level(name):
    if "_LOD" in name:
        s = name.rsplit("_LOD", 1)[1]
        return int(s) if s.isdigit() else None
    if name.startswith("LOD") and "_" in name:
        s = name[3:name.index("_")]
        return int(s) if s.isdigit() else None
    return None


def parse_glb(path):
    """Inventory one GLB from its JSON chunk only (no geometry decode)."""
    out = {"parse": "FAIL", "error": None}
    try:
        with open(path, "rb") as f:
            data = f.read()
        if len(data) < 20 or data[:4] != b"glTF":
            raise ValueError("bad GLB magic")
        version, _length = struct.unpack_from("<II", data, 4)
        if version != 2:
            raise ValueError(f"glTF version {version}, expected 2")
        off, gltf = 12, None
        while off + 8 <= len(data):
            clen, ctype = struct.unpack_from("<I4s", data, off)
            if ctype == b"JSON":
                gltf = json.loads(data[off + 8:off + 8 + clen])
                break
            off += 8 + clen
        if gltf is None:
            raise ValueError("no JSON chunk")
    except Exception as e:  # noqa: BLE001 - recorded, not raised
        out["error"] = str(e)
        return out

    accessors = gltf.get("accessors", [])
    nodes = gltf.get("nodes", [])
    col_names = {n.get("name", "") for n in nodes
                 if n.get("name", "").startswith("COL_")}
    col_meshes, render_meshes, mesh_level = set(), set(), {}
    for n in nodes:
        if "mesh" not in n:
            continue
        name = n.get("name", "")
        (col_meshes if name in col_names else render_meshes).add(n["mesh"])
        if name not in col_names:
            lvl = lod_level(name) or 0
            mesh_level[n["mesh"]] = min(lvl, mesh_level.get(n["mesh"], lvl))
    col_only = col_meshes - render_meshes

    tris_total = prims_total = 0
    level_tris, level_prims = {}, {}
    materials, textures = set(), set()
    for mi, mesh in enumerate(gltf.get("meshes", [])):
        for prim in mesh.get("primitives", []):
            prims_total += 1
            tris = None
            if prim.get("mode", 4) == 4:
                if "indices" in prim:
                    tris = accessors[prim["indices"]]["count"] // 3
                elif "POSITION" in prim.get("attributes", {}):
                    tris = accessors[prim["attributes"]["POSITION"]]["count"] // 3
            tris_total += tris or 0
            if mi not in col_only:
                lvl = mesh_level.get(mi, 0)
                level_prims[lvl] = level_prims.get(lvl, 0) + 1
                level_tris[lvl] = level_tris.get(lvl, 0) + (tris or 0)
                if "material" in prim:
                    materials.add(prim["material"])
                    mat = gltf.get("materials", [])[prim["material"]]
                    tex = mat.get("pbrMetallicRoughness", {}).get("baseColorTexture")
                    if tex:
                        textures.add(tex["index"])
    names = [n.get("name", "") for n in nodes]
    out.update(
        parse="OK", error=None,
        generator=gltf.get("asset", {}).get("generator"),
        copyright=gltf.get("asset", {}).get("copyright"),
        extensions_used=sorted(gltf.get("extensionsUsed", [])),
        tris_file_total=tris_total,
        tris_simultaneous=max(level_tris.values(), default=0),
        draws_simultaneous=max(level_prims.values(), default=0),
        prims_file_total=prims_total,
        per_lod={"tris": {str(k): level_tris[k] for k in sorted(level_tris)},
                 "draws": {str(k): level_prims[k] for k in sorted(level_prims)}},
        render_materials=len(materials), basecolor_textures=len(textures),
        nodes=len(nodes),
        col_nodes=sorted(col_names),
        anchor_nodes=sorted(n for n in names if n.startswith("anchor_")),
        lod_nodes=sorted(n for n in names if lod_level(n) is not None),
        skins=len(gltf.get("skins", [])), animations=len(gltf.get("animations", [])),
    )
    return out


def collect_validator(pack_dir, extra_dir):
    """Map GLB basename -> glb_gate verdict dict, from sidecar JSON only."""
    found = {}
    candidates = []
    for base in (pack_dir, extra_dir):
        if not base or not os.path.isdir(base):
            continue
        for root, _dirs, files in os.walk(base):
            for fn in files:
                if fn.endswith(".json") and fn != GENERATED_NAME:
                    candidates.append(os.path.join(root, fn))
    for path in sorted(candidates):
        doc = read_json(path)
        if not isinstance(doc, dict) or "verdict" not in doc:
            continue
        # glb_gate --json shape: {file, profile, verdict, fails, warns, tris, prims}
        target = doc.get("file") or doc.get("glb") or ""
        key = os.path.basename(target) if target else None
        if key and key.lower().endswith(".glb"):
            found[key] = {"verdict": doc["verdict"], "profile": doc.get("profile"),
                          "fails": doc.get("fails"), "warns": doc.get("warns"),
                          "evidence": os.path.relpath(path, pack_dir)
                          if path.startswith(pack_dir) else path}
    return found


def maker_claims(pack_dir):
    claims = {"maker_qc": None, "scene_tris_claimed": None,
              "placements_claimed": None, "source": None}
    for name in ("MANIFEST.json", "stats.json"):
        doc = read_json(os.path.join(pack_dir, name))
        if isinstance(doc, dict):
            qc = doc.get("qc") or {}
            total = qc.get("total") if isinstance(qc, dict) else None
            if total:
                claims["maker_qc"] = str(total)
            if doc.get("scene_tris") is not None:
                claims["scene_tris_claimed"] = doc["scene_tris"]
            if doc.get("placements") is not None:
                claims["placements_claimed"] = doc["placements"]
            if claims["maker_qc"] or claims["scene_tris_claimed"] is not None:
                claims["source"] = name
                break
    if not claims["maker_qc"]:
        md = os.path.join(pack_dir, "MANIFEST.md")
        if os.path.isfile(md):
            text = open(md, encoding="utf-8", errors="replace").read()
            m = re.search(r"(\d+)\s*/\s*60\s*=\s*([\d.]+)", text)
            if m:
                claims["maker_qc"] = f"{m.group(1)}/60={m.group(2)}"
                claims["source"] = "MANIFEST.md"
    return claims


def iqc_status(pack_dir, meta, qc_bar):
    doc = read_json(os.path.join(pack_dir, "iqc.json")) or meta.get("iqc")
    if not isinstance(doc, dict) or doc.get("score") is None:
        return {"status": "PENDING", "score": None, "style": None,
                "reviewer": None, "verdict": None, "date": None,
                "note": "no iqc.json / pack-meta iqc; maker QC is not IQC"}
    score, style = doc.get("score"), doc.get("style")
    if style is None:
        status = "INCOMPLETE"
    elif score >= qc_bar and style >= qc_bar:
        status = "PASS"
    else:
        status = "FAIL"
    return {"status": status, "score": score, "style": style,
            "reviewer": doc.get("reviewer"), "verdict": doc.get("verdict"),
            "date": doc.get("date"), "qc_bar": qc_bar}


def licence_status(pack_dir, meta, glb_copyrights):
    doc = (read_json(os.path.join(pack_dir, "licence.json"))
           or read_json(os.path.join(pack_dir, "license.json"))
           or meta.get("licence") or meta.get("license"))
    licence_files = sorted(fn for fn in os.listdir(pack_dir)
                           if fn.upper().startswith(("LICENSE", "LICENCE", "COPYING")))
    if not isinstance(doc, dict):
        return {"status": "UNKNOWN", "spdx": None, "source": None,
                "redistributable": None, "evidence": None,
                "licence_files": licence_files,
                "glb_copyright_strings": glb_copyrights,
                "note": "no licence.json / pack-meta licence; do not upload-promote"}
    redistributable = doc.get("redistributable")
    status = "DECLARED" if redistributable is True else (
        "NOT_REDISTRIBUTABLE" if redistributable is False else "DECLARED_UNVERIFIED")
    return {"status": status, "spdx": doc.get("spdx"), "source": doc.get("source"),
            "redistributable": redistributable, "evidence": doc.get("evidence"),
            "licence_files": licence_files,
            "glb_copyright_strings": glb_copyrights}


def build_manifest(pack_dir, validator_dir=None, qc_bar=QC_BAR_DEFAULT):
    pack_dir = os.path.abspath(pack_dir)
    meta = read_json(os.path.join(pack_dir, "pack-meta.json")) or {}
    validator = collect_validator(pack_dir, validator_dir)

    files, glbs = [], []
    for root, dirs, names in os.walk(pack_dir):
        dirs.sort()
        for fn in sorted(names):
            path = os.path.join(root, fn)
            rel = os.path.relpath(path, pack_dir)
            if rel == GENERATED_NAME:
                continue  # excluded from own hash: idempotent re-runs
            entry = {"path": rel, "bytes": os.path.getsize(path),
                     "sha256": sha256_file(path)}
            files.append(entry)
            if fn.lower().endswith(".glb"):
                info = parse_glb(path)
                v = validator.get(fn)
                info.update(path=rel, sha256=entry["sha256"], bytes=entry["bytes"],
                            validator=v["verdict"] if v else "NOT RUN",
                            validator_evidence=v)
                glbs.append(info)
    files.sort(key=lambda e: e["path"])
    glbs.sort(key=lambda e: e["path"])

    pack_hash = hashlib.sha256()
    for e in files:
        pack_hash.update(f"{e['path']}\0{e['sha256']}\n".encode())

    if not glbs:
        validator_status = "NOT RUN (no GLBs in pack)"
    elif any(g["validator"] == "FAIL" for g in glbs):
        validator_status = "FAIL"
    elif all(g["validator"] == "PASS" for g in glbs):
        validator_status = "PASS"
    elif any(g["validator"] == "PASS" for g in glbs):
        validator_status = "PARTIAL"
    else:
        validator_status = "NOT RUN"

    copyrights = sorted({g["copyright"] for g in glbs if g.get("copyright")})
    iqc = iqc_status(pack_dir, meta, qc_bar)
    licence = licence_status(pack_dir, meta, copyrights)
    owner_verdict = meta.get("owner_verdict")

    blockers = []
    if validator_status != "PASS":
        blockers.append(f"validator {validator_status} (need PASS on every GLB)")
    if iqc["status"] != "PASS":
        blockers.append(f"IQC {iqc['status']} (need >={qc_bar} + style >={qc_bar}, named reviewer)")
    if licence["status"] != "DECLARED":
        blockers.append(f"licence {licence['status']} (need declared + redistributable)")
    if not owner_verdict:
        blockers.append("owner verdict PENDING")
    if any(g["parse"] != "OK" for g in glbs):
        blockers.append("unparseable GLB(s) present")

    return {
        "schema_version": SCHEMA,
        "generator": "studio/tools/pack_manifest/pack_manifest.py",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pack": os.path.basename(pack_dir),
        "pack_path": pack_dir,
        "status": "candidate",
        "pack_sha256": pack_hash.hexdigest(),
        "totals": {
            "files": len(files), "bytes": sum(e["bytes"] for e in files),
            "glbs": len(glbs),
            "tris_file_total": sum(g.get("tris_file_total") or 0 for g in glbs),
            "tris_simultaneous": sum(g.get("tris_simultaneous") or 0 for g in glbs),
            "draws_simultaneous": sum(g.get("draws_simultaneous") or 0 for g in glbs),
            "draws_note": "sum of per-GLB simultaneous prims (COL_* excluded, "
                          "one LOD level); placements/instancing NOT multiplied",
        },
        "maker_claims": maker_claims(pack_dir),
        "validator": {"status": validator_status,
                      "per_glb": {g["path"]: g["validator"] for g in glbs}},
        "iqc": iqc,
        "licence": licence,
        "owner_verdict": owner_verdict,
        "promotion_blockers": blockers,
        "promotable": not blockers,
        "glbs": glbs,
        "files": files,
    }


def strip_volatile(doc):
    doc = dict(doc)
    doc.pop("generated_at", None)
    doc.pop("pack_path", None)
    return doc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("packs", nargs="+")
    ap.add_argument("--out-dir", default="",
                    help="write <pack>.pack-manifest.generated.json here "
                         "(default: in-place in each pack)")
    ap.add_argument("--validator-dir", default="",
                    help="extra dir of glb_gate --json outputs")
    ap.add_argument("--qc-bar", type=float, default=QC_BAR_DEFAULT)
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 if any pack has promotion blockers")
    ap.add_argument("--check", action="store_true",
                    help="compare against existing generated manifest; exit 1 on drift")
    args = ap.parse_args(argv)

    rc = 0
    for pack in args.packs:
        if not os.path.isdir(pack):
            print(f"ERROR not a directory: {pack}")
            return 2
        manifest = build_manifest(pack, args.validator_dir or None, args.qc_bar)
        if args.check:
            existing_path = os.path.join(pack, GENERATED_NAME)
            existing = read_json(existing_path)
            if existing is None:
                print(f"DRIFT {manifest['pack']}: no {GENERATED_NAME} (NOT RUN)")
                rc = 1
            elif strip_volatile(existing) == strip_volatile(manifest):
                print(f"OK {manifest['pack']}: manifest current "
                      f"pack_sha256={manifest['pack_sha256'][:12]}")
            else:
                print(f"DRIFT {manifest['pack']}: pack contents changed since "
                      f"manifest was generated; regenerate")
                rc = 1
            continue
        if args.out_dir:
            os.makedirs(args.out_dir, exist_ok=True)
            out = os.path.join(args.out_dir,
                               f"{manifest['pack']}.{GENERATED_NAME}")
        else:
            out = os.path.join(pack, GENERATED_NAME)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2, sort_keys=False)
            f.write("\n")
        t = manifest["totals"]
        print(f"{manifest['pack']}: files={t['files']} glbs={t['glbs']} "
              f"tris_sim={t['tris_simultaneous']} draws_sim={t['draws_simultaneous']} "
              f"validator={manifest['validator']['status']} "
              f"iqc={manifest['iqc']['status']} licence={manifest['licence']['status']} "
              f"promotable={manifest['promotable']} -> {out}")
        if manifest["promotion_blockers"]:
            for b in manifest["promotion_blockers"]:
                print(f"  blocker: {b}")
            if args.strict:
                rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
