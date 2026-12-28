#!/usr/bin/env python3
"""Agent 2/16 cast art: Elyra C despill + Tomas/Vey 256 candidate sheets.
Candidate only, not final. Reuses pack_cast256 helpers where safe."""
import json, os, sys, hashlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, os.path.expanduser("~/workspace/your_files/ch1-cast-256"))
from pack_cast256 import normalize, transform, DIRS, CELL_W, CELL_H, FOOT_Y

OUT = os.path.expanduser("~/workspace/your_files/ch1-cast-256-help")
GEN = os.path.join(OUT, "gen/media-generation-create-a-2d-pixel-art-game-spr-0-04258e70-7ece-4d9e-8a1c-2a5dc2e4a785.webp")
ELYRA = [p for p in [
    os.path.expanduser("~/workspace/Eclipsia/Assets/Resources/Production256/CHAR_ElyraCHoodOff_Sheet_256.png"),
    os.path.expanduser("~/workspace/Eclipsia/Assets/Presentation/Production256/CHAR_ElyraCHoodOff_Sheet_256.png"),
    os.path.expanduser("~/workspace/your_files/elyra-c-approved/elyra_C_hood_down_body_8dir_6frame_256ppu_cell512x768.png"),
] if os.path.exists(p)]

def bands(a):
    r, g, b, al = [a[:, :, i].astype(np.int16) for i in range(4)]
    vis = al > 0
    mag = vis & (r > 110) & (g < 95) & (b > 80) & (r - g > 65) & (b - g > 35)
    viv = vis & (b > 120) & (r > 80) & (g < 90) & (b - g > 60)
    return vis, mag, viv

def measure(a):
    vis, mag, viv = bands(a); n = max(int(vis.sum()), 1)
    return dict(opaque_px=int(vis.sum()), semi_alpha_px=int(((a[:, :, 3] > 0) & (a[:, :, 3] < 255)).sum()),
                magenta_px=int(mag.sum()), magenta_pct=round(100 * mag.sum() / n, 4),
                vivid_purple_px=int(viv.sum()), vivid_purple_pct=round(100 * viv.sum() / n, 4))

def despill(a):
    """Desaturate only band pixels toward luminance until they exit both bands."""
    out = a.copy(); vis, mag, viv = bands(out); mask = mag | viv
    rgb = out[:, :, :3].astype(np.float32)
    lum = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2])
    changed = 0
    ys, xs = np.where(mask)
    for y, x in zip(ys, xs):
        px = rgb[y, x].copy()
        for t in np.linspace(0.15, 0.97, 60):
            cand = px * (1 - t) + lum[y, x] * t
            r, g, b = cand
            if not ((r > 110 and g < 95 and b > 80 and r - g > 65 and b - g > 35) or
                    (b > 120 and r > 80 and g < 90 and b - g > 60)):
                out[y, x, :3] = np.clip(np.round(cand), 0, 255).astype(np.uint8); changed += 1; break
        else:
            out[y, x, :3] = int(round(lum[y, x])); changed += 1
    return out, changed

def cutout_blue(cell_rgb):
    a = np.array(cell_rgb).astype(np.int16)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    bg = (b > 150) & (b - r > 60) & (b - g > 40)
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    lab, n = ndimage.label(alpha > 0)
    if n:
        sizes = ndimage.sum(alpha > 0, lab, range(1, n + 1))
        keep = [i + 1 for i, s in enumerate(sizes) if s > 60]
        alpha = np.where(np.isin(lab, keep), 255, 0).astype(np.uint8)
    rgba = np.dstack([np.array(cell_rgb), alpha])
    # blue fringe: opaque edge pixels with extreme blue cast -> pull b toward max(r,g)
    edge = (alpha > 0) & ndimage.binary_dilation(alpha == 0)
    fringe = edge & (b - np.maximum(r, g) > 70) & (b > 140)
    rgba[:, :, 2] = np.where(fringe, np.maximum(r, g) + 30, rgba[:, :, 2]).astype(np.uint8)
    return rgba, int(fringe.sum())

CHARS = {
 "tomas": dict(name="Tomas Reed", target_h=344,
   identity="funny cowardly scavenger trader, olive flat cap, green tunic rolled cream sleeves, brown vest, patched brown trousers, map scroll at belt, wooden staff; act = nervously offering scroll"),
 "vey": dict(name="Captain Vey", target_h=368,
   identity="church scout captain (Ch.3, candidate only, not wired into Ch.1 spine), messy dark hair, navy hooded cloak, muted red cross, grey tunic, sheathed short sword; act = calm halt/order hand"),
}
SALVAGE = {
 ("vey", "NE", "walkB"): ("NE", "walkA", True),   # gen cell held Tomas
 ("vey", "N", "walkB"): ("N", "walkA", True),     # gen cell held Tomas
 ("vey", "NW", "walkB"): ("NW", "walkA", True),   # gen cell held Tomas
 ("vey", "W", "idle"): ("W", "walkB", False),     # gen idle was act pose
 ("tomas", "SW", "idle"): ("SE", "idle", True),   # gen face garbled
 ("tomas", "SW", "walkA"): ("SE", "walkA", True), # gen face garbled
 ("tomas", "SW", "walkB"): ("SE", "walkB", True), # gen cell was back view
}

def main():
    os.makedirs(OUT, exist_ok=True)
    report = {}
    # --- Elyra despill, all copies consistent ---
    src = np.array(Image.open(ELYRA[0]).convert("RGBA"))
    before = measure(src); fixed, changed = despill(src); after = measure(fixed)
    assert (src[:, :, 3] == fixed[:, :, 3]).all(), "alpha changed"
    img = Image.fromarray(fixed)
    for p in ELYRA: img.save(p)
    hashes = [hashlib.md5(open(p, "rb").read()).hexdigest() for p in ELYRA]
    report["elyra_despill"] = dict(before=before, after=after, pixels_changed=changed,
        copies=ELYRA, md5=hashes, copies_identical=len(set(hashes)) == 1,
        size=list(img.size), alpha_unchanged=True)
    print("Elyra", before, "->", after, "changed", changed, hashes)

    # --- Tomas / Vey sheets ---
    gen = Image.open(GEN).convert("RGB"); gw, gh = gen.width // 8, gen.height // 8
    raw = {c: {} for c in CHARS}; fringe = {c: 0 for c in CHARS}
    for half, char in enumerate(CHARS):
        for ri, d in enumerate(DIRS):
            for ci, pose in enumerate(["idle", "walkA", "walkB", "act"]):
                cell = gen.crop(((half * 4 + ci) * gw, ri * gh, (half * 4 + ci + 1) * gw, (ri + 1) * gh))
                rgba, nf = cutout_blue(cell); fringe[char] += nf
                raw[char][(d, pose)] = normalize(rgba, CHARS[char]["target_h"])
    notes = {c: [] for c in CHARS}
    for (char, d, pose), (sd, sp, mir) in SALVAGE.items():
        s = raw[char][(sd, sp)]
        raw[char][(d, pose)] = s.transpose(Image.FLIP_LEFT_RIGHT) if mir else s.copy()
        notes[char].append(f"{d} {pose}: salvaged from {sd} {sp}{' mirrored' if mir else ''}")
    cols = ["idle0", "idle1", "walk0", "walk1", "walk2", "walk3", "act"]
    sheets = {}
    for char, spec in CHARS.items():
        sheet = Image.new("RGBA", (CELL_W * len(cols), CELL_H * 8), (0, 0, 0, 0)); qc = {}
        for ri, d in enumerate(DIRS):
            idle = raw[char][(d, "idle")]
            frames = {"idle0": idle, "idle1": transform(idle, squash=0.985),
                      "walk0": raw[char][(d, "walkA")], "walk1": transform(idle, dy=-7),
                      "walk2": raw[char][(d, "walkB")], "walk3": transform(idle, dy=-7, dx=3),
                      "act": raw[char][(d, "act")]}
            for ci, col in enumerate(cols):
                cell = frames[col]; sheet.paste(cell, (ci * CELL_W, ri * CELL_H), cell)
                bb = cell.getbbox()
                qc[f"{d}_{col}"] = dict(height_px=(bb[3] - bb[1]) if bb else 0,
                                        foot_row=bb[3] if bb else None)
        fname = f"cast256_{char}_8dir_7frame_256ppu_cell512x768.png"
        sheet.save(os.path.join(OUT, fname)); sheets[char] = sheet
        m = measure(np.array(sheet))
        idle_h = [qc[f"{d}_idle0"]["height_px"] for d in DIRS]
        report[char] = dict(name=spec["name"], identity=spec["identity"], status="candidate",
            file=fname, sheet_px=list(sheet.size), cell_px=[CELL_W, CELL_H], foot_row_exclusive=FOOT_Y,
            cols=cols, rows=DIRS, frames=56, target_h=spec["target_h"], idle_heights=idle_h,
            measure=m, blue_fringe_px_fixed=fringe[char], salvage=notes[char], qc=qc)
        print(char, sheet.size, m, "idle_h", idle_h)

    # --- cast side-by-side S idle0, white top / dark bottom ---
    cast = [("Elyra C", ELYRA[0]), ("Nia", "CHAR_Nia_Sheet_256.png"), ("Maren", "CHAR_Maren_Sheet_256.png"),
            ("Alba", "CHAR_Alba_Sheet_256.png")]
    cells = []
    base = os.path.expanduser("~/workspace/Eclipsia/Assets/Resources/Production256")
    for name, p in cast:
        im = Image.open(p if os.path.isabs(p) else os.path.join(base, p)).convert("RGBA")
        cells.append((name, im.crop((0, 0, CELL_W, CELL_H))))
    for char in CHARS: cells.append((CHARS[char]["name"], sheets[char].crop((0, 0, CELL_W, CELL_H))))
    W, H = CELL_W * len(cells), CELL_H * 2
    board = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(board); d.rectangle([0, CELL_H, W, H], fill=(24, 22, 34))
    for i, (name, cell) in enumerate(cells):
        board.paste(cell, (i * CELL_W, 0), cell); board.paste(cell, (i * CELL_W, CELL_H), cell)
        d.text((i * CELL_W + 16, 14), name, fill=(20, 20, 20))
        d.text((i * CELL_W + 16, CELL_H + 14), name, fill=(240, 240, 240))
    board.save(os.path.join(OUT, "cast_side_by_side_S_idle_white_dark.png"))
    report["side_by_side"] = [n for n, _ in cells]
    json.dump(report, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print("done")

if __name__ == "__main__":
    main()
