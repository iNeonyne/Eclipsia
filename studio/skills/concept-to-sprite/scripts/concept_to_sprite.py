#!/usr/bin/env python3
"""Concept art -> 2D sprite candidate ladder (free, local, deterministic).

Automated half only: runs rd_mimic at several native heights/colour counts,
builds a dark-background contact sheet (native + nearest upscale), and writes
a spec/QA JSON. It does NOT redraw: painted concepts still need the manual
simplification stage in ../SKILL.md before this output is a game sprite.
"""
import argparse, json, subprocess, sys
from pathlib import Path
from PIL import Image

MIMIC = Path.home() / "workspace/custom-skills/retro-diffusion-mimic/scripts/rd_mimic.py"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("concept")
    ap.add_argument("--out", required=True)
    ap.add_argument("--name", default="sprite")
    ap.add_argument("--ladder", default="240:32,192:32,160:24,128:24",
                    help="comma list height:colors")
    ap.add_argument("--outline", action="store_true")
    ap.add_argument("--crop", help="relative x,y,w,h in 0-1, for concept sheets: crop one view first")
    a = ap.parse_args()
    if a.crop:
        im = Image.open(a.concept); W, H = im.size
        x, y, w, h = (float(v) for v in a.crop.split(","))
        cropped = Path(a.out) / "_concept_crop.png"
        cropped.parent.mkdir(parents=True, exist_ok=True)
        im.crop((int(x*W), int(y*H), int((x+w)*W), int((y+h)*H))).save(cropped)
        a.concept = str(cropped)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rows = []
    for spec in a.ladder.split(","):
        h, c = (int(x) for x in spec.split(":"))
        dst = out / f"{a.name}_{h}px_{c}col.png"
        cmd = [sys.executable, str(MIMIC), a.concept, str(dst),
               "--height", str(h), "--colors", str(c),
               "--report", str(out / f"qa_{h}px_{c}col.json")]
        if a.outline: cmd.append("--outline")
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode: print(r.stdout, r.stderr); sys.exit(r.returncode)
        qa = json.loads(r.stdout[r.stdout.index("{"):])
        rows.append({"height": h, "colors": c, "file": dst.name, "qa": qa})
        print(f"{h}px/{c}col -> {dst.name} colours={qa.get('colors')} fringe={qa.get('near_white_fringe_px')}")
    # contact sheet: each candidate x3 nearest on dark, labelled by order in JSON
    imgs = [Image.open(out / r["file"]).convert("RGBA") for r in rows]
    scale = 3
    W = sum(i.width * scale + 16 for i in imgs) + 16
    H = max(i.height for i in imgs) * scale + 32
    sheet = Image.new("RGBA", (W, H), (24, 24, 32, 255))
    x = 16
    for im in imgs:
        big = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
        sheet.alpha_composite(big, (x, H - 16 - big.height)); x += big.width + 16
    sheet.convert("RGB").save(out / f"{a.name}_ladder_x3_dark.png")
    (out / "ladder.json").write_text(json.dumps(
        {"concept": a.concept, "candidates": rows,
         "note": "Automated candidates only. Manual simplification/redraw + "
                 "independent QC + owner verdict still owed (see SKILL.md)."},
        indent=2))
    print("contact:", out / f"{a.name}_ladder_x3_dark.png")

if __name__ == "__main__":
    main()
