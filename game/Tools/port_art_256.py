#!/usr/bin/env python3
"""Eclipsia 256 PPU art-port inventory, manifest and scaffold pilot.

Rules (PIXEL_ART_PRODUCTION_BIBLE.md): 256 PPU is the sole new
world-space tier; 48/128 assets are legacy migration inputs; never
blindly upscale. This tool therefore does NOT overwrite runtime art.
It (1) inventories every PNG + meta PPU + duplicate hash, (2) assigns
each file a port batch / exclusion with exact target dimensions that
preserve world size, and (3) can emit nearest-neighbour *scaffolds*
(128->256 exact 2x) for authoring underlays only. A scaffold is not a
candidate and must never be wired into the game as 256 art.

Usage:
  port_art_256.py inventory [--out MANIFEST.json]
  port_art_256.py scaffold-tiles [--out DIR]
  port_art_256.py validate [--manifest MANIFEST.json]
"""
import argparse, hashlib, json, os, sys
from collections import Counter, defaultdict

ROOT = os.path.expanduser("~/workspace/Eclipsia")
ASSETS = os.path.join(ROOT, "Assets")
WORLD_PPU = 256

# Reachable-set knowledge from the 2026-12-26 audit (runtime loads via
# Resources.Load; Presentation is the byte-identical source copy).
DEAD_RESOURCES_PREFIXES = (
    "Resources/Production/Environment/",          # 40x PPU48, all shadowed by HD
    "Resources/Production/sanctuary_shrine_v3",    # replaced set
)
DEAD_NAMES = {"tile_hd_corruption_b", "fence_gate_ne_hd", "occluder_fade_mask_hd"}


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def meta_ppu(png_path):
    meta = png_path + ".meta"
    if not os.path.exists(meta):
        return None
    with open(meta, errors="ignore") as f:
        for line in f:
            if "spritePixelsToUnits" in line:
                try:
                    return int(float(line.split(":")[1]))
                except (IndexError, ValueError):
                    return None
    return None


def classify(rel):
    """Return (batch, reason). UI/screen-space excluded; dead excluded."""
    name = os.path.splitext(os.path.basename(rel))[0]
    if "/UI/" in rel or rel.startswith("Resources/Production/UI"):
        return "exclude-ui", "screen-space, not governed by world PPU"
    if "Placeholder" in rel:
        return "exclude-dead", "placeholder set, not runtime-loaded"
    if rel.startswith(DEAD_RESOURCES_PREFIXES) or name in DEAD_NAMES:
        return "exclude-dead", "replaced/shadowed, do not port"
    if "Final10" in rel:
        return "exclude-dead", "superseded verdict set"
    if name.startswith("tile_hd_") or name in ("tile_floorboards_hd",):
        return "1-tiles", "256x128@128 -> 512x256@256 standard diamond"
    if "elyra" in name.lower() or "CastHD" in rel or name.endswith("_hd") and any(
            k in name for k in ("nia", "maren", "alba_hd", "vey", "tomas",
                                "enemy", "boss", "form_", "weapon")):
        return "2-characters", "identity anchor; cast side-by-side QC gate"
    if "/VFX/" in rel or name.startswith("vfx_") or "ambient_" in name:
        return "5-vfx", "separate batch; telegraph radius must stay exact"
    if rel.startswith("Resources/Production/Props/"):
        return "3-core-props", "wall/fence variants; create Presentation source"
    if rel.startswith("Resources/Production/"):
        return "3-core-props", "HD prop/shrine/tree/grass/art-sweep candidate"
    return "4-artsweep-source", "Presentation source copy; port once, copy twice"


def target_dims(w, h, source_ppu):
    """Exact target px preserving world size, or None if non-integer."""
    if not source_ppu:
        return None
    tw, th = w * WORLD_PPU, h * WORLD_PPU
    if tw % source_ppu or th % source_ppu:
        return None  # e.g. 48 PPU cell 96x128 -> 512x682.67: canvas decision owed
    return tw // source_ppu, th // source_ppu


def inventory():
    rows, hashes = [], defaultdict(list)
    for dp, _dn, fs in os.walk(ASSETS):
        for fn in sorted(fs):
            if not fn.endswith(".png"):
                continue
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, ASSETS)
            size = png_size(path)
            ppu = meta_ppu(path)
            digest = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
            hashes[digest].append(rel)
            batch, reason = classify(rel)
            tgt = target_dims(size[0], size[1], ppu) if size else None
            rows.append({
                "path": rel, "w": size[0] if size else None,
                "h": size[1] if size else None, "meta_ppu": ppu,
                "sha256_16": digest, "batch": batch, "reason": reason,
                "target_w": tgt[0] if tgt else None,
                "target_h": tgt[1] if tgt else None,
                "canvas_decision_owed": tgt is None and batch.startswith(("1", "2", "3", "4", "5")),
                "status": "legacy",  # nothing is 256 candidate/final yet
            })
    for r in rows:
        r["duplicate_copies"] = len(hashes[r["sha256_16"]])
    return rows


def summary(rows):
    return {
        "total_png": len(rows),
        "by_meta_ppu": dict(Counter(str(r["meta_ppu"]) for r in rows)),
        "by_batch": dict(Counter(r["batch"] for r in rows)),
        "unique_images": len({r["sha256_16"] for r in rows}),
        "at_256_ppu": sum(1 for r in rows if r["meta_ppu"] == 256),
        "canvas_decision_owed": sum(1 for r in rows if r["canvas_decision_owed"]),
    }


def scaffold_tiles(out_dir):
    """Exact 2x NN scaffolds of batch-1 HD tiles. Underlay only."""
    from PIL import Image
    os.makedirs(out_dir, exist_ok=True)
    made = []
    for r in inventory():
        if r["batch"] != "1-tiles" or not r["path"].startswith("Resources/"):
            continue
        src = os.path.join(ASSETS, r["path"])
        with Image.open(src) as im:
            im = im.convert("RGBA")
            big = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
            # fidelity proof: downscaling scaffold must equal source exactly
            assert big.resize(im.size, Image.NEAREST).tobytes() == im.tobytes(), r["path"]
            dst = os.path.join(out_dir, os.path.basename(r["path"]))
            big.save(dst)
            made.append({"source": r["path"], "scaffold": dst,
                         "from": [im.width, im.height], "to": [big.width, big.height],
                         "world_units": [im.width / 128, im.height / 128],
                         "label": "SCAFFOLD ONLY - not candidate, do not wire into game"})
    with open(os.path.join(out_dir, "SCAFFOLD-README.json"), "w") as f:
        json.dump(made, f, indent=1)
    return made


def validate(manifest_path):
    rows = json.load(open(manifest_path))["assets"]
    errors = []
    for r in rows:
        if r["status"] in ("candidate", "final") and r["meta_ppu"] != 256:
            errors.append(f"{r['path']}: claimed {r['status']} but meta PPU {r['meta_ppu']}")
        if r["target_w"] and r["meta_ppu"]:
            # world size preserved exactly
            if r["target_w"] * r["meta_ppu"] != r["w"] * WORLD_PPU:
                errors.append(f"{r['path']}: target width changes world size")
        if r["batch"] == "1-tiles" and r["path"].startswith("Resources/"):
            if (r["w"], r["h"], r["meta_ppu"]) != (256, 128, 128):
                errors.append(f"{r['path']}: batch-1 tile not 256x128@128")
    return errors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["inventory", "scaffold-tiles", "validate"])
    ap.add_argument("--out", default=os.path.join(ROOT, "Docs", "art-256-port-manifest.json"))
    ap.add_argument("--manifest", default=os.path.join(ROOT, "Docs", "art-256-port-manifest.json"))
    a = ap.parse_args()
    if a.cmd == "inventory":
        rows = inventory()
        doc = {"standard": "256 PPU world-space; UI excluded; never blindly upscale",
               "summary": summary(rows), "assets": rows}
        with open(a.out, "w") as f:
            json.dump(doc, f, indent=1)
        print(json.dumps(doc["summary"], indent=1))
        print("manifest:", a.out)
    elif a.cmd == "scaffold-tiles":
        out = a.out if a.out.endswith("scaffold") else os.path.expanduser(
            "~/workspace/your_files/art-256-port/scaffold-tiles")
        made = scaffold_tiles(out)
        print(f"scaffolds: {len(made)} -> {out} (underlay only, not candidate)")
        for m in made:
            print(" ", os.path.basename(m["scaffold"]), m["from"], "->", m["to"])
    else:
        errs = validate(a.manifest)
        print("validate:", "PASS" if not errs else f"FAIL {len(errs)}")
        for e in errs[:20]:
            print(" ", e)
        return 1 if errs else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
