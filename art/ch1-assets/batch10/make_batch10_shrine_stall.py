import json, hashlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

D = "/home/hatch/workspace/your_files/ch1-assets/batch10/"
SRC = {
 "west_sanctuary_shrine": "media-generation-high-quality-detailed-producti-0-7a057029-631f-458c-9c56-d6161fcf3876.webp",
 "west_market_stall": "media-generation-high-quality-detailed-producti-0-c8072be4-22e0-4ef2-8d2a-23bbe2edc543.webp",
}

def despill_choke(rgba, choke_thresh=40):
    a = rgba.copy(); rgb = a[..., :3].astype(np.int16); alpha = a[..., 3] > 0
    m = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
    for _ in range(2):
        edge = alpha & ~ndimage.binary_erosion(alpha)
        alpha = alpha & ~(edge & (m > choke_thresh))
    band = alpha & ~ndimage.binary_erosion(alpha, iterations=2)
    excess = np.clip(m - 10, 0, None)
    for c in (0, 2):
        rgb[..., c] = np.where(band, rgb[..., c] - excess, rgb[..., c])
    return np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), (alpha * 255).astype(np.uint8)])

def trim(rgba):
    ys, xs = np.where(rgba[..., 3] > 0)
    return rgba[ys.min():ys.max()+1, xs.min():xs.max()+1], (int(xs.min()), int(ys.min()))

def emissive(name, rgba):
    rgb = rgba[..., :3].astype(np.int16); R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    alpha = rgba[..., 3] > 0
    h, w = alpha.shape
    yy = np.arange(h)[:, None] * np.ones((1, w))
    if name == "west_sanctuary_shrine":
        # white/lavender crystals: bright, blue/lavender tint (B>=R, B>G) — marble is warmer/greyer
        crystal = alpha & (B > 180) & (B > R + 12) & (B > G + 18) & (R > 130)
        # top star: very bright warm-white in top 22%
        xx = np.arange(w)[None, :] * np.ones((h, 1))
        star = alpha & (yy < h * 0.22) & (xx > w * 0.34) & (xx < w * 0.66) & (R > 225) & (G > 195) & (B > 150)
        # basin sparkle water: saturated blue, central band
        basin = alpha & (B > 120) & (B > R + 60) & (yy > h * 0.5) & (yy < h * 0.78)
        mask = crystal | star | basin
        # keep components >= 40px (drop stray marble flecks), fill holes in kept comps
        lab, n = ndimage.label(mask)
        sizes = ndimage.sum(mask, lab, range(1, n + 1)) if n else []
        keep = np.zeros_like(mask)
        for i, s in enumerate(sizes, 1):
            if s >= 40:
                keep |= lab == i
        filled = ndimage.binary_fill_holes(keep)
        holes = filled & ~keep
        lab2, n2 = ndimage.label(holes)
        small = np.zeros_like(keep)
        for i in range(1, n2 + 1):
            if (lab2 == i).sum() < 1500:
                small |= lab2 == i
        mask = (keep | small) & alpha
        col = np.where(mask[..., None], rgba[..., :3], 0)
    else:
        # lantern glass only: warm mask restricted to the two lantern boxes
        # (left lantern ~101,431 ; right lantern ~717,567 in trimmed coords)
        warm = alpha & (R > 180) & (G > 90) & (B < 145) & ((R - B) > 90)
        box = np.zeros_like(alpha)
        box[350:510, 35:175] = True
        box[485:625, 655:785] = True
        mask = warm & box
        mask = ndimage.binary_closing(mask, iterations=2) & alpha & box
        mask = ndimage.binary_fill_holes(mask) & alpha
        col = np.where(mask[..., None], rgba[..., :3], 0)
    out = np.dstack([col.astype(np.uint8), (mask * 255).astype(np.uint8)])
    return out, int(mask.sum())

entries = []
finals = {}
for name, src in SRC.items():
    pix = np.asarray(Image.open(D + f"raw/{name}_pixfix_raw.png").convert("RGBA"))
    cut, off = trim(despill_choke(pix.copy()))
    Image.fromarray(cut).save(D + name + ".png")
    em, em_px = emissive(name, cut)
    Image.fromarray(em).save(D + name + "_e.png")
    finals[name] = (cut, em)
    alpha = cut[..., 3] > 0
    edge = alpha & ~ndimage.binary_erosion(alpha)
    rgb = cut[..., :3].astype(np.int16)
    m = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
    sha = hashlib.sha256(open(D + "raw/" + src, "rb").read()).hexdigest()
    entries.append({
        "name": name, "variant": "day", "key": "magenta", "key_hex": "FF00FF",
        "file": name + ".png", "normal": name + "_n.png", "emissive": name + "_e.png",
        "source": "raw/" + src, "source_sha256": sha,
        "size": [int(cut.shape[1]), int(cut.shape[0])],
        "pivot": [int(cut.shape[1] // 2), int(cut.shape[0] - 1)],
        "transparent": True, "ground_shadow": False, "light_direction": "upper-left",
        "status": "candidate, not final (independent QC pending)",
        "alpha_values": sorted(np.unique(cut[..., 3]).tolist()),
        "cutout": "combined pixfix chroma-key FF00FF tol 0.25 --no-quantize --grid-size 2 + despill/choke + binary-alpha trim",
        "opaque_px": int(alpha.sum()), "edge_px": int(edge.sum()),
        "magenta_fringe_edge_px": int((edge & (m > 60)).sum()),
        "magenta_opaque_px": int((alpha & (m > 120)).sum()),
        "emissive_px": em_px,
    })
    print(name, entries[-1]["size"], "fringe", entries[-1]["magenta_fringe_edge_px"],
          "interior_mag", entries[-1]["magenta_opaque_px"], "emissive_px", em_px)

json.dump({"variant": "day", "batch": "batch10", "assets": entries},
          open(D + "manifest_shrine_stall.json", "w"), indent=1)

# preview: dark + light rows, albedo + emissive-on-dark
def panel(im, bgc, w=620, h=620):
    p = Image.fromarray(im); p.thumbnail((w - 20, h - 40))
    c = Image.new("RGB", (w, h), bgc)
    c.paste(p, ((w - p.width) // 2, 35), p); return c

for label, bgc, fg in [("dark", (18, 18, 28), (255, 255, 255)), ("light", (240, 240, 240), (0, 0, 0))]:
    sheet = Image.new("RGB", (620 * 2, 620), bgc); d = ImageDraw.Draw(sheet)
    for i, name in enumerate(SRC):
        sheet.paste(panel(finals[name][0], bgc), (i * 620, 0))
        d.text((i * 620 + 10, 10), f"{name} ({label})", fill=fg)
    sheet.save(D + f"preview_shrine_stall_{label}.png")

sheet = Image.new("RGB", (620 * 2, 620), (10, 10, 16)); d = ImageDraw.Draw(sheet)
for i, name in enumerate(SRC):
    # dim albedo + emissive at full
    cut, em = finals[name]
    dim = cut.copy(); dim[..., :3] = (dim[..., :3].astype(float) * 0.25).astype(np.uint8)
    comp = Image.fromarray(dim)
    comp.alpha_composite(Image.fromarray(em))
    sheet.paste(panel(np.asarray(comp), (10, 10, 16)), (i * 620, 0))
    d.text((i * 620 + 10, 10), f"{name} emissive overlay", fill=(255, 255, 255))
sheet.save(D + "preview_shrine_stall_emissive.png")
print("done")
