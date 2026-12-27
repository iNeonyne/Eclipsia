#!/usr/bin/env python3
"""Eclipsia asset-production optimizer: registry + dedupe + QC + lossless optimize.

One command replaces per-batch manual checking:
  python3 Tools/asset_pipeline.py all       # registry + QC + optimize + report
  python3 Tools/asset_pipeline.py registry  # scan -> registry JSON only
  python3 Tools/asset_pipeline.py check NEW.png   # duplicate/near-duplicate?
  python3 Tools/asset_pipeline.py qc        # QC report only (no writes to assets)

Rules encoded (256 PPU pure-2D pipeline, palette semantics):
  hard alpha (semi-alpha = 0), no magenta fringe, vivid purple only on
  corruption assets, bright red / vivid navy kept sparse, transparent
  padding waste flagged. Optimization is LOSSLESS: trim transparent border
  (pivot compensation recorded); oxipng opt-in via ASSET_OXIPNG=1. Originals are never modified.
"""
import argparse, hashlib, json, os, subprocess, sys, time
from multiprocessing import Pool
import numpy as np
from pathlib import Path
from PIL import Image

ROOT = Path.home() / "workspace/your_files/city-world-assets"
OUT = Path.home() / "workspace/your_files/city-world-assets-optimized"
REGISTRY = Path.home() / "workspace/Eclipsia/Docs/asset-registry.json"
REPORT = Path.home() / "workspace/Eclipsia/Docs/ASSET-PIPELINE-REPORT.md"
OXIPNG = Path.home() / "workspace/tools/bin/oxipng"
SKIP = ("contact-sheet", "overview", "repeat-3x3")


def dhash(img: Image.Image, size=16) -> int:
    g = img.convert("RGBA")
    bg = Image.new("RGBA", g.size, (0, 0, 0, 255))
    bg.alpha_composite(g)
    small = bg.convert("L").resize((size + 1, size), Image.LANCZOS)
    px = list(small.getdata())
    bits = 0
    for y in range(size):
        for x in range(size):
            bits = (bits << 1) | (1 if px[y * (size + 1) + x] > px[y * (size + 1) + x + 1] else 0)
    return bits


def analyse(path: Path, root: Path) -> dict:
    data = path.read_bytes()
    img = Image.open(path).convert("RGBA")
    w, h = img.size
    alpha = img.getchannel("A")
    bbox = alpha.getbbox() or (0, 0, w, h)
    hist = alpha.histogram()
    semi = sum(hist[1:255])
    opaque = hist[255]
    # palette semantics on opaque pixels (numpy, full-res)
    arr = np.asarray(img).astype(np.int16)
    r, g, b, a = arr[...,0], arr[...,1], arr[...,2], arr[...,3]
    op = a >= 250
    n = int(op.sum())
    purple = int((op & (r>90) & (b>90) & (g<r*0.65) & (g<b*0.65)).sum())
    red = int((op & (r>170) & (g<70) & (b<70) & ((r-g)>110)).sum())  # danger red, not terracotta
    navy = int((op & (b>70) & (b>r*1.5) & (g<b*0.8) & (r<90)).sum())
    magenta = int((op & (r>200) & (b>200) & (g<80)).sum())
    pad = 1 - ((bbox[2] - bbox[0]) * (bbox[3] - bbox[1])) / (w * h)
    rel = str(path.relative_to(root))
    return {
        "id": rel.replace("/", "__").replace(".png", ""),
        "path": rel, "category": rel.split("/")[0],
        "sha256": hashlib.sha256(data).hexdigest()[:16],
        "dhash": f"{dhash(img):064x}",
        "width": w, "height": h, "bytes": len(data),
        "world_w_units": round(w / 256, 3), "world_h_units": round(h / 256, 3),
        "bbox": list(bbox), "padding_ratio": round(pad, 4),
        "semi_alpha_px": semi, "opaque_px": opaque,
        "vivid_purple_ratio": round(purple / max(n, 1), 5),
        "bright_red_ratio": round(red / max(n, 1), 5),
        "vivid_navy_ratio": round(navy / max(n, 1), 5),
        "magenta_px": magenta,
    }


def _scan_one(arg):
    return analyse(Path(arg[0]), Path(arg[1]))

def scan(root: Path):
    files = sorted(p for p in root.rglob("*.png")
                   if not any(s in p.name for s in SKIP))
    with Pool(4) as pool:
        return pool.map(_scan_one, [(str(p), str(root)) for p in files])


def qc(assets):
    fails, warns = [], []
    for a in assets:
        name = a["path"]
        if a["semi_alpha_px"] > 0:
            fails.append(f"{name}: semi-alpha {a['semi_alpha_px']}px (hard alpha required)")
        if a["magenta_px"] > 20:
            fails.append(f"{name}: magenta fringe {a['magenta_px']}px sampled")
        if a["vivid_purple_ratio"] > 0.001 and "corruption" not in name:
            warns.append(f"{name}: vivid purple {a['vivid_purple_ratio']:.2%} (corruption only)")
        if a["bright_red_ratio"] > 0.02:
            warns.append(f"{name}: bright red {a['bright_red_ratio']:.2%} (danger/heraldic only)")
        if a["vivid_navy_ratio"] > 0.10:
            warns.append(f"{name}: vivid navy {a['vivid_navy_ratio']:.2%} (church/route only)")
        if a["padding_ratio"] > 0.25:
            warns.append(f"{name}: transparent padding {a['padding_ratio']:.0%} (trim saves texture)")
        if a["bytes"] > 2_000_000:
            warns.append(f"{name}: {a['bytes']/1e6:.1f} MB source PNG")
    # duplicates
    by_sha, exact = {}, []
    for a in assets:
        by_sha.setdefault(a["sha256"], []).append(a["path"])
    exact = [v for v in by_sha.values() if len(v) > 1]
    near = []
    for i, a in enumerate(assets):
        for b in assets[i + 1:]:
            if a["sha256"] == b["sha256"]:
                continue
            d = bin(int(a["dhash"], 16) ^ int(b["dhash"], 16)).count("1")
            if d <= 24:  # of 256 bits: same drawing, recolour/variant
                near.append((d, a["path"], b["path"]))
    return fails, warns, exact, sorted(near)


USE_OXIPNG = os.environ.get("ASSET_OXIPNG") == "1"
def _opt_one(arg):
    a, root, out = arg[0], Path(arg[1]), Path(arg[2])
    return _optimize_asset(a, root, out)

def optimize(assets, root: Path, out: Path):
    with Pool(4) as pool:
        records = pool.map(_opt_one, [(a, str(root), str(out)) for a in assets])
    return records, sum(a["bytes"] for a in assets), sum(r["optimized_bytes"] for r in records)

def _optimize_asset(a, root: Path, out: Path):
    if True:
        src = root / a["path"]
        dst = out / a["path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        img = Image.open(src).convert("RGBA")
        l, t, r, b = a["bbox"]
        l, t = max(0, l - 2), max(0, t - 2)
        r, b = min(img.width, r + 2), min(img.height, b + 2)
        cropped = img.crop((l, t, r, b))
        cropped.save(dst, optimize=True)
        if USE_OXIPNG and OXIPNG.exists():
            subprocess.run([str(OXIPNG), "-o", "2", "--strip", "safe", "-q", str(dst)],
                           check=False, capture_output=True)
        # verify lossless: optimized pixels == cropped original pixels
        chk = Image.open(dst).convert("RGBA")
        assert chk.size == cropped.size and list(chk.getdata()) == list(cropped.getdata()), \
            f"lossless verify failed: {a['path']}"
        return {**a, "optimized_path": str(dst.relative_to(out)),
                        "optimized_bytes": dst.stat().st_size,
                        "trim": {"left": l, "top": t, "right": img.width - r,
                                 "bottom": img.height - b},
                        # original pivot assumed (0.5, 0); compensated pivot:
                        "pivot_assumption": "original pivot (0.5,0) bottom-centre; tiles may need centre pivot - verify at import",
                        "pivot_xy": [round((0.5 * img.width - l) / cropped.width, 4),
                                     round((img.height - b) / cropped.height, 4)]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["all", "registry", "qc", "check"])
    ap.add_argument("target", nargs="?")
    ap.add_argument("--root", default=str(ROOT))
    args = ap.parse_args()
    root = Path(args.root)
    t0 = time.time()
    if args.cmd == "check" and REGISTRY.exists():
        assets = json.loads(REGISTRY.read_text())["assets"]
    else:
        assets = scan(root)
    fails, warns, exact, near = qc(assets)

    if args.cmd == "check":
        cand = analyse(Path(args.target), Path(args.target).parent)
        hits = [(bin(int(cand["dhash"], 16) ^ int(a["dhash"], 16)).count("1"), a["path"])
                for a in assets]
        hits.sort()
        print(f"exact duplicate: {[a['path'] for a in assets if a['sha256']==cand['sha256']] or 'none'}")
        print("nearest existing:", hits[:5])
        print("verdict:", "DUPLICATE - reuse" if hits and hits[0][0] <= 24 else "new asset, proceed")
        return

    records, total_in, total_out = assets, sum(a["bytes"] for a in assets), 0
    if args.cmd == "all":
        records, total_in, total_out = optimize(assets, root, OUT)
        (OUT / "manifest.json").write_text(json.dumps(
            {"status": "candidate - lossless-optimized copies, originals untouched",
             "ppu": 256, "assets": records}, indent=1))

    if args.cmd != "all" and REGISTRY.exists():
        prev = {a["path"]: a for a in json.loads(REGISTRY.read_text())["assets"]}
        for rec in records:
            old = prev.get(rec["path"], {})
            for k in ("optimized_path", "optimized_bytes", "trim", "pivot_xy"):
                if k in old and k not in rec:
                    rec[k] = old[k]
    REGISTRY.write_text(json.dumps(
        {"generated": time.strftime("%Y-%m-%d %H:%M"), "root": str(root),
         "count": len(assets), "assets": records}, indent=1))

    lines = [f"# Asset pipeline report — {time.strftime('%Y-%m-%d %H:%M')}", "",
             f"- Assets registered: **{len(assets)}** in {len(set(a['category'] for a in assets))} categories",
             f"- Source size: **{total_in/1e6:.1f} MB**" +
             (f" → optimized **{total_out/1e6:.1f} MB** ({100*(1-total_out/total_in):.0f}% smaller, lossless-verified)" if total_out else ""),
             f"- Exact duplicates: **{len(exact)}** groups; near-duplicate/variant pairs: **{len(near)}**",
             f"- QC fails: **{len(fails)}**; warnings: **{len(warns)}**",
             f"- Runtime: {time.time()-t0:.1f}s for scan+QC" + ("+optimize" if total_out else ""), ""]
    if fails: lines += ["## QC fails"] + [f"- {f}" for f in fails] + [""]
    if warns: lines += ["## QC warnings"] + [f"- {w}" for w in warns] + [""]
    if exact: lines += ["## Exact duplicate groups"] + [f"- {', '.join(g)}" for g in exact] + [""]
    if near: lines += ["## Near-duplicate pairs (dhash distance ≤24/256 — variants or accidental remakes)"] + \
                      [f"- {d}: {a} ↔ {b}" for d, a, b in near[:40]] + [""]
    REPORT.write_text("\n".join(lines))
    print("\n".join(lines[:8]))
    print(f"registry: {REGISTRY}\nreport: {REPORT}" + (f"\noptimized: {OUT}" if total_out else ""))


if __name__ == "__main__":
    main()
