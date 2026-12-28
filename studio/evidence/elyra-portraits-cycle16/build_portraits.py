#!/usr/bin/env python3
"""Crop Elyra portrait expression + halo sheets (cycle16) into candidates + contact sheet."""
import hashlib, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
RAW_EXPR = ROOT / "raw/media-generation-create-a-clean-4-columns-x-2-r-0-41fa65f1-4b03-4422-bfef-b42d3e3a9f43.webp"
RAW_HALO = ROOT / "raw/media-generation-create-a-clean-5-columns-x-1-r-0-c3493f56-0656-4394-911c-0a64710fb2bd.webp"

EXPRESSIONS = [
    ("01_cold-android", "COLD ANDROID", "H0 full"),
    ("02_curious", "CURIOUS", "H1 hairline"),
    ("03_gentle", "GENTLE", "H2 cracked"),
    ("04_hurt", "HURT", "H2/H3 chip"),
    ("05_determined", "DETERMINED", "H3 segment missing"),
    ("06_wonder", "WONDER", "H3 fractured"),
    ("07_grief", "GRIEF", "H3/H4 half halo"),
    ("08_human-smile", "HUMAN SMILE", "H4 broken/gone"),
]
HALOS = [
    ("h0_full", "H0 FULL"), ("h1_hairline", "H1 HAIRLINE"),
    ("h2_cracked", "H2 CRACKED"), ("h3_fractured", "H3 FRACTURED"),
    ("h4_broken", "H4 BROKEN/GONE"),
]

def split_grid(img, cols, rows):
    w, h = img.size
    cells = []
    for r in range(rows):
        for c in range(cols):
            box = (round(c*w/cols)+2, round(r*h/rows)+2,
                   round((c+1)*w/cols)-2, round((r+1)*h/rows)-2)
            cells.append(img.crop(box))
    return cells

def content_crop(cells, pad=18):
    """Uniform crop to union content bbox (non near-black) across cells."""
    boxes = []
    for cell in cells:
        gray = cell.convert("L").point(lambda v: 255 if v > 48 else 0)
        px = gray.load(); w, h = gray.size
        rows = [y for y in range(h) if sum(1 for x in range(0, w, 4) if px[x, y]) > w // 50]
        cols = [x for x in range(w) if sum(1 for y in range(0, h, 4) if px[x, y]) > h // 100]
        boxes.append((min(cols), min(rows), max(cols) + 1, max(rows) + 1))
    x0 = max(0, min(b[0] for b in boxes) - pad)
    y0 = max(0, min(b[1] for b in boxes) - pad)
    x1 = min(cells[0].width, max(b[2] for b in boxes) + pad)
    y1 = min(cells[0].height, max(b[3] for b in boxes) + pad)
    # cap to bust aspect (halo-anchored): height <= 1.8 x width
    y1 = min(y1, y0 + round(1.8 * (x1 - x0)))
    return [c.crop((x0, y0, x1, y1)) for c in cells], (x0, y0, x1, y1)

def purple_share(img):
    px = img.convert("RGB").resize((128, 128))
    n = purple = 0
    for r, g, b in px.getdata():
        n += 1
        if b > 60 and r > 40 and b > g + 25 and r > g + 10 and b >= r * 0.8:
            purple += 1
    return round(purple / n, 4)

def save_set(cells, specs, subdir, prefix, out_w=512):
    out = ROOT / subdir; out.mkdir(parents=True, exist_ok=True)
    meta = []
    for cell, (slug, label, *rest) in zip(cells, specs):
        h = round(out_w * cell.height / cell.width)
        img = cell.resize((out_w, h), Image.LANCZOS)
        name = f"{prefix}_{slug}.png"
        img.save(out / name)
        meta.append({"file": f"{subdir}/{name}", "label": label,
                     "halo": rest[0] if rest else label, "size": [out_w, h],
                     "purple_share_est": purple_share(img),
                     "sha256": hashlib.sha256((out/name).read_bytes()).hexdigest()})
    return meta

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def main():
    expr = Image.open(RAW_EXPR).convert("RGB")
    halo = Image.open(RAW_HALO).convert("RGB")
    expr_cells, expr_box = content_crop(split_grid(expr, 4, 2))
    halo_cells, halo_box = content_crop(split_grid(halo, 5, 1))
    meta = {"source_expression_sheet": str(RAW_EXPR.relative_to(ROOT)),
            "source_halo_strip": str(RAW_HALO.relative_to(ROOT)),
            "expression_crop_box_in_cell": expr_box, "halo_crop_box_in_cell": halo_box,
            "expressions": save_set(expr_cells, EXPRESSIONS, "portraits", "elyra_portrait"),
            "halo_states": save_set(halo_cells, HALOS, "halo", "elyra_halo")}

    # Contact sheet: title + 4x2 expressions + 5 halo states
    cw, gap, label_h = 380, 14, 58
    def thumb(cell):
        return cell.resize((cw, round(cw*cell.height/cell.width)), Image.LANCZOS)
    et = [thumb(c) for c in expr_cells]
    ht = [thumb(c) for c in halo_cells]
    W = 4*cw + 5*gap
    # halo row: 5 across full width
    hw = (W - 6*gap)//5
    ht = [c.resize((hw, round(hw*c.height/c.width)), Image.LANCZOS) for c in halo_cells]
    title_h, sub_h = 92, 64
    H = title_h + 2*(et[0].height+label_h+gap) + sub_h + ht[0].height + label_h + gap
    sheet = Image.new("RGB", (W, H), (16, 15, 20))
    d = ImageDraw.Draw(sheet)
    d.text((gap, 18), "ELYRA — PORTRAIT EXPRESSIONS  android -> human  (cycle 16 candidate)",
           font=font(34), fill=(240, 235, 225))
    d.text((gap, 58), "Locked design D25  •  halo damage = humanity (D17), monotonic  •  user look verdict NOT RUN",
           font=font(22), fill=(180, 170, 190))
    y = title_h
    for i, (t, (_, label, halo_label)) in enumerate(zip(et, EXPRESSIONS)):
        x = gap + (i % 4)*(cw+gap)
        if i == 4: y += et[0].height + label_h + gap
        sheet.paste(t, (x, y))
        d.text((x+4, y+t.height+6), f"{i+1}. {label}", font=font(24), fill=(245, 240, 230))
        d.text((x+4, y+t.height+32), halo_label, font=font(19), fill=(212, 175, 95))
    y += et[0].height + label_h + gap
    d.text((gap, y+10), "HALO STATES H0-H4  (same neutral face — halo layer reference)",
           font=font(28), fill=(240, 235, 225))
    y += sub_h
    for i, (t, (_, label)) in enumerate(zip(ht, HALOS)):
        x = gap + i*(hw+gap)
        sheet.paste(t, (x, y))
        d.text((x+4, y+t.height+8), label, font=font(21), fill=(212, 175, 95))
    sheet.save(ROOT / "contact_sheet.png")
    meta["contact_sheet"] = {"file": "contact_sheet.png", "size": list(sheet.size)}
    (ROOT / "metrics.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta, indent=2))

if __name__ == "__main__":
    main()
