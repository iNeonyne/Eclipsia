#!/usr/bin/env python3
"""Elyra true-pixel master, cycle 10 (maker only, QC owed).

Source: user-APPROVED 2026-12-28 direction image (LEDGER D19)
  ~/workspace/imagine_media/media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp
Pipeline: PIL/scipy dark-bg key (border flood + halo-interior pocket),
Unfaker detect/downscale 4.6 (dominant) / quantize 56 (Pixel Snapper
BANNED, not used), PIL cleanup + layer split into 256x384 cell,
feet baseline y=368. Candidate in evidence only; NOT integrated
into shipping game assets. Previous detailed candidate (FAIL by
2 artist reviews) not used.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser(
    "~/workspace/imagine_media/media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp")
UNFAKE = os.path.expanduser("~/workspace/tools/bin/unfake")
TMP = os.path.join(HERE, "_build_tmp")
os.makedirs(TMP, exist_ok=True)
CELL_W, CELL_H, FEET_Y = 256, 384, 368

# --- 1. key dark background -------------------------------------------
im = np.array(Image.open(SRC).convert("RGB")).astype(int)
dist = np.abs(im - np.array([21, 20, 25])).max(axis=2)
like = dist <= 6
lab, n = ndimage.label(like)
border = set(np.unique(np.concatenate(
    [lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
alpha = np.where(np.isin(lab, list(border)), 0, 255).astype(np.uint8)
sizes = ndimage.sum(like, lab, range(1, n + 1))
pockets_removed = []
for i, s in enumerate(sizes, 1):  # halo-interior enclosed bg pocket only;
    if i in border or s < 1000:   # skirt-interior flat black is dress, kept
        continue
    yy, xx = np.where(lab == i)
    if yy.max() < 140:
        alpha[lab == i] = 0
        pockets_removed.append({"px": int(s), "bbox": [int(xx.min()), int(yy.min()),
                                                       int(xx.max()), int(yy.max())]})
keyed = np.dstack([im.astype(np.uint8), alpha])
keyed[alpha == 0, :3] = 0
Image.fromarray(keyed, "RGBA").save(f"{TMP}/keyed.png")

# --- 2. Unfaker downscale + quantize ----------------------------------
detect = subprocess.run([UNFAKE, "detect", f"{TMP}/keyed.png"],
                        capture_output=True, text=True).stdout.strip()
subprocess.run([UNFAKE, "downscale", "--scale", "4.6", "-m", "dominant",
                "-o", f"{TMP}/down46.png", f"{TMP}/keyed.png"], check=True)
subprocess.run([UNFAKE, "quantize", "-c", "56", "-o", f"{TMP}/quant56.png",
                "--manifest", f"{TMP}/quantize-manifest.json",
                f"{TMP}/down46.png"], check=True)

small = Image.open(f"{TMP}/quant56.png").convert("RGBA")
a = np.array(small)
a[a[:, :, 3] < 128] = 0
a[a[:, :, 3] >= 128, 3] = 255
opaque = a[:, :, 3] > 0

# --- 3. component cleanup: speck + 13th crystal -----------------------
lab, n = ndimage.label(opaque, structure=np.ones((3, 3)))
sizes = ndimage.sum(opaque, lab, range(1, n + 1))
order = list(np.argsort(-sizes))
main_id = order[0] + 1
detached = [i + 1 for i in order[1:] if sizes[i] >= 10]
specks = [i + 1 for i in order[1:] if sizes[i] < 10]
for i in specks:
    a[lab == i] = 0
# 13 crystals in source (11 detached + 1 touching scarf + 1 touching
# skirt); remove the smallest detached shard (tiny, right of glove)
# to land exactly 12 (6 left / 6 right). Documented in README.
tiny_id = min(detached, key=lambda i: sizes[i - 1])
yy, xx = np.where(lab == tiny_id)
removed_crystal = {"px": int(sizes[tiny_id - 1]),
                   "bbox_downscale": [int(xx.min()), int(yy.min()),
                                      int(xx.max()), int(yy.max())]}
a[lab == tiny_id] = 0
detached.remove(tiny_id)
opaque = a[:, :, 3] > 0

# --- 4. layer masks (downscale coords) --------------------------------
def whiteish(px):
    r, g, b = px[:, :, 0].astype(int), px[:, :, 1].astype(int), px[:, :, 2].astype(int)
    return opaque & (r > 140) & (g > 135) & (b > 130) & (abs(r - b) < 45)

crystal_mask = np.isin(lab, detached)
# merged crystals touching scarf (box A) and skirt (box B): white clusters
for (x0, y0, x1, y1) in [(232, 112, 262, 142), (224, 206, 244, 236)]:
    box = np.zeros_like(opaque); box[y0:y1, x0:x1] = True
    wlab, wn = ndimage.label(whiteish(a) & box, structure=np.ones((3, 3)))
    if wn:
        ws = ndimage.sum(whiteish(a) & box, wlab, range(1, wn + 1))
        crystal_mask |= wlab == (int(np.argmax(ws)) + 1)
# grow crystal mask 1px into dark outline where it touches main body
grow = ndimage.binary_dilation(crystal_mask) & opaque & ~crystal_mask
near_main = ndimage.binary_dilation(lab == main_id)
crystal_mask |= grow & near_main & (a[:, :, 0] < 90)

# halo: gold/brown/dark component in top band containing topmost pixel
r, g, b = a[:, :, 0].astype(int), a[:, :, 1].astype(int), a[:, :, 2].astype(int)
halo_cand = opaque & ~crystal_mask & (np.indices(opaque.shape)[0] < 42) & \
    (((r > 70) & (r > g + 15) & (g > b)) | ((r < 70) & (g < 70) & (b < 80)))
hlab, hn = ndimage.label(halo_cand, structure=np.ones((3, 3)))
top_y, top_x = np.unravel_index(np.argmax(opaque), opaque.shape)
halo_mask = hlab == hlab[top_y, top_x]
halo_mask |= ndimage.binary_dilation(halo_mask) & opaque & ~crystal_mask & \
    (np.indices(opaque.shape)[0] < 42) & (r < 110)

body_mask = opaque & ~crystal_mask & ~halo_mask
# fill body under extracted merged crystals where crystal overlapped
# garment (interior: >=4 body neighbours in 3x3), else leave transparent
cnt = ndimage.convolve(body_mask.astype(int), np.ones((3, 3), int), mode="constant")
fill = crystal_mask & (cnt >= 5)
body = a.copy(); body[~body_mask] = 0
body[fill] = (20, 19, 25, 255)  # true-black garment under crystal
crystals = a.copy(); crystals[~crystal_mask] = 0
halo = a.copy(); halo[~halo_mask] = 0

# --- 4b. black hems lock (D20): no white/grey lining, hem reads black --
# Hem band = downscale y>=204 (final y>=225, below scarf tail). White/grey
# low-saturation lining -> true-black ramp; bright purple lining there ->
# dark black-violet. Hair/crystals/sternum/scarf (above band) untouched.
Y = np.indices(opaque.shape)[0]
mx = a[:, :, :3].max(axis=2).astype(int); mn = a[:, :, :3].min(axis=2).astype(int)
lining = body_mask & (Y >= 204) & (mx > 95) & (mx - mn < 45) & (r - b < 35)
hem_before = int(lining.sum())
for yy, xx in zip(*np.where(lining)):
    v = mx[yy, xx]
    body[yy, xx] = (min(48, int(v * 0.16)), min(46, int(v * 0.15)),
                    min(54, int(v * 0.19)), 255)
purple_lining = body_mask & (Y >= 204) & (b > 90) & (b > r + 15) & (r > g + 10)
hem_purple_before = int(purple_lining.sum())
for yy, xx in zip(*np.where(purple_lining)):
    pr, pg, pb = body[yy, xx, :3].astype(int)
    body[yy, xx] = (int(pr * 0.32), int(pg * 0.32), int(pb * 0.38), 255)
mx2 = body[:, :, :3].max(axis=2).astype(int); mn2 = body[:, :, :3].min(axis=2).astype(int)
hem_after = int((body_mask & (Y >= 204) & (mx2 > 95) & (mx2 - mn2 < 45) &
                 (body[:, :, 0].astype(int) - body[:, :, 2].astype(int) < 35)).sum())

# --- 5. place into 256x384 cell, feet baseline 368 --------------------
bbox = Image.fromarray(a, "RGBA").getchannel("A").getbbox()
ox = (CELL_W - (bbox[2] - bbox[0])) // 2 - bbox[0]
oy = FEET_Y - bbox[3]
def place(arr):
    canvas = np.zeros((CELL_H, CELL_W, 4), np.uint8)
    h, w = arr.shape[:2]
    ys, ye = max(0, oy), min(CELL_H, oy + h)
    xs, xe = max(0, ox), min(CELL_W, ox + w)
    canvas[ys:ye, xs:xe] = arr[ys - oy:ye - oy, xs - ox:xe - ox]
    return Image.fromarray(canvas, "RGBA")

body_i, halo_i, crys_i = place(body), place(halo), place(crystals)
# crimson eye emphasis: reddish pixels in eye box -> saturated crimson
ba = np.array(body_i)
eye_box = np.zeros((CELL_H, CELL_W), bool); eye_box[64:82, 104:128] = True
eye = eye_box & (ba[:, :, 3] > 0) & (ba[:, :, 0] > 70) & (ba[:, :, 1] < 105) & (ba[:, :, 0].astype(int) > ba[:, :, 1].astype(int) + 35) & (ba[:, :, 0].astype(int) > ba[:, :, 2].astype(int) + 25)
ba[eye] = (192, 20, 48, 255)
body_i = Image.fromarray(ba, "RGBA")
eye_px = int(eye.sum())

master = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
for layer in (body_i, crystals_i := crys_i, halo_i):
    master.alpha_composite(layer)

# --- 6. halo damage states H0-H4 (D17) --------------------------------
ha = np.array(halo_i)
hmask = ha[:, :, 3] > 0
ys, xs = np.where(hmask)
cx, cy = xs.mean(), ys.mean()
ang = np.degrees(np.arctan2(-(np.indices(hmask.shape)[0] - cy),
                            np.indices(hmask.shape)[1] - cx))  # 0=east,90=top
def wedge(lo, hi):
    return hmask & (ang >= lo) & (ang <= hi)
variants = {}
variants["h0"] = ha.copy()
h1 = ha.copy(); h1[wedge(50, 57)] = (26, 18, 8, 255)          # hairline crack, ring complete
variants["h1"] = h1
h2 = h1.copy()
h2[wedge(50, 59)] = 0                                          # crack opens
h2[wedge(126, 132)] = (26, 18, 8, 255)                         # second crack
h2[wedge(-20, -14)] = (26, 18, 8, 255)                         # third crack
h2[wedge(168, 175)] = 0                                        # small gap
variants["h2"] = h2
h3 = h2.copy()
h3[wedge(-62, 8)] = 0                                          # missing segment (right-lower arc)
h3[wedge(8, 12)] = (26, 18, 8, 255)                            # fractured end darkening
h3[wedge(-66, -62)] = (26, 18, 8, 255)
variants["h3"] = h3
variants["h4"] = np.zeros_like(ha)                             # absent

# --- 7. write outputs ---------------------------------------------------
def save(img, name):
    img.save(os.path.join(HERE, name)); print("wrote", name)

save(master, "elyra_pixel_master_256x384.png")
save(body_i, "elyra_body_256x384.png")
save(crys_i, "elyra_crystals12_256x384.png")
for k, v in variants.items():
    save(Image.fromarray(v, "RGBA"), f"elyra_halo_{k}_256x384.png")

DARK = (18, 18, 22, 255)
def on_dark(img, scale=1):
    c = Image.new("RGBA", img.size, DARK); c.alpha_composite(img)
    return c.resize((img.width * scale, img.height * scale), Image.NEAREST).convert("RGB")

save(on_dark(master, 2), "preview_dark_2x.png")
save(on_dark(master, 1), "preview_dark_1x.png")
# layers preview: body / halo h0 / crystals on dark + magenta
sheet = Image.new("RGB", (CELL_W * 3, CELL_H + 22), (30, 30, 34))
d = ImageDraw.Draw(sheet)
for i, (img, label) in enumerate([(body_i, "body"), (halo_i, "halo H0"),
                                  (crys_i, "crystals x12")]):
    sheet.paste(on_dark(img), (i * CELL_W, 22)); d.text((i * CELL_W + 6, 6), label, fill=(255, 255, 255))
save(sheet, "preview_layers_dark.png")
# halo contact sheet H0-H4 composited
sheet = Image.new("RGB", (CELL_W * 5, CELL_H + 22), (30, 30, 34))
d = ImageDraw.Draw(sheet)
labels = ["H0 full", "H1 hairline", "H2 cracked", "H3 fractured", "H4 absent"]
for i, k in enumerate(["h0", "h1", "h2", "h3", "h4"]):
    comp = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    comp.alpha_composite(body_i); comp.alpha_composite(crys_i)
    comp.alpha_composite(Image.fromarray(variants[k], "RGBA"))
    sheet.paste(on_dark(comp), (i * CELL_W, 22))
    d.text((i * CELL_W + 6, 6), labels[i], fill=(255, 255, 255))
save(sheet, "contact_sheet_halo_h0_h4.png")
# checkerboard transparency proof
chk = Image.new("RGBA", (CELL_W, CELL_H))
for y in range(CELL_H):
    for x in range(CELL_W):
        chk.putpixel((x, y), (200, 200, 200, 255) if (x // 16 + y // 16) % 2 else (140, 140, 140, 255))
chk.alpha_composite(master)
save(chk.convert("RGB"), "preview_checkerboard.png")

# --- 8. metrics ---------------------------------------------------------
def metrics(img):
    arr = np.array(img); op = arr[:, :, 3] > 128
    r, g, b = [arr[:, :, i].astype(int) for i in range(3)]
    n = int(op.sum())
    def pct(m): return {"px": int((m & op).sum()),
                        "pct_opaque": round(100 * float((m & op).sum()) / max(1, n), 2)}
    clab, cn = ndimage.label(op, structure=np.ones((3, 3)))
    cs = ndimage.sum(op, clab, range(1, cn + 1)) if cn else []
    return {
        "size": list(img.size), "opaque_px": n,
        "opaque_frac_cell": round(n / (CELL_W * CELL_H), 4),
        "semi_px": int(((arr[:, :, 3] > 0) & (arr[:, :, 3] < 255)).sum()),
        "bbox": list(img.getchannel("A").getbbox() or ()),
        "colors_opaque": len({tuple(p) for p in arr[op].tolist()}),
        "components_ge10px": int(sum(1 for s in cs if s >= 10)),
        "purple_validator_def": pct((r > 50) & (b > r + 10) & (b > g + 30) & (r > g)),
        "purple_broad": pct((b > 60) & (b > r + 15) & (r > g + 10)),
        "white": pct((r > 200) & (g > 200) & (b > 200)),
        "crimson": pct((r > 90) & (r > g + 45) & (r > b + 35) & (g < 90)),
        "gold_broad": pct((r > 110) & (g > 70) & (r > g + 25) & (g > b + 25)),
        "true_black": pct((r < 45) & (g < 45) & (b < 55)),
        "navy": pct((b >= 50) & (b > r + 25) & (b > g + 15) & (r < 100) & (g < 120) & (r <= g + 10)),
        "blue": pct((b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)),
    }

out = {
    "source": SRC, "unfake_detect_scale": detect,
    "unfake_downscale": "scale 4.6 dominant", "unfake_quantize_colors": 56,
    "pixel_snapper": "BANNED, not used",
    "halo_pockets_removed": pockets_removed,
    "removed_13th_crystal": removed_crystal,
    "placement_offset": [int(ox), int(oy)], "feet_baseline_y": FEET_Y,
    "black_hems": {"white_grey_lining_px_before": hem_before,
                   "white_grey_lining_px_after": hem_after,
                   "bright_purple_lining_px_darkened": hem_purple_before,
                   "hem_band": "final y>=225"},
    "crimson_eye_px_emphasised": eye_px,
    "master": metrics(master), "body": metrics(body_i),
    "crystals": metrics(crys_i),
    "halo": {k: metrics(Image.fromarray(v, "RGBA")) for k, v in variants.items()},
}
with open(os.path.join(HERE, "metrics.json"), "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
