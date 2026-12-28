import json, hashlib, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

D = os.path.dirname(os.path.abspath(__file__)) + "/"
ASSETS = [
    ("west_village_gate", "stone timber village gate, ONE navy banner small red cross, hanging lanterns",
     "media-generation-high-quality-detailed-producti-0-4450573f-2200-4223-82b2-fb808a80e65a.webp",
     [(660,520,775,675),(955,530,1075,685)]),  # lantern boxes in source coords
    ("west_banner_pole", "wooden banner pole, ONE faded navy banner small red cross gold trim",
     "media-generation-high-quality-detailed-producti-0-afd20293-9a31-457b-a5c2-737485431102.webp",
     []),
]

def despill_choke(rgba, choke_thresh=40):
    a = rgba.copy(); rgb = a[...,:3].astype(np.int16); alpha = a[...,3] > 0
    m = np.minimum(rgb[...,0], rgb[...,2]) - rgb[...,1]  # magenta-ness
    for _ in range(2):
        edge = alpha & ~ndimage.binary_erosion(alpha)
        alpha = alpha & ~(edge & (m > choke_thresh))
    band = alpha & ~ndimage.binary_erosion(alpha, iterations=2)
    excess = np.clip(m - 10, 0, None)
    for c in (0,2):
        rgb[...,c] = np.where(band, rgb[...,c] - excess, rgb[...,c])
    return np.dstack([np.clip(rgb,0,255).astype(np.uint8), (alpha*255).astype(np.uint8)])

def clean_components(rgba, min_px=64):
    alpha = rgba[...,3] > 0
    lab, n = ndimage.label(alpha)
    if n <= 1: return rgba, 0
    sizes = ndimage.sum(alpha, lab, range(1, n+1))
    keep = np.zeros(n+1, bool); keep[1:] = sizes >= min_px
    removed = int((alpha & ~keep[lab]).sum())
    out = rgba.copy(); out[~keep[lab]] = 0
    return out, removed

def metrics(rgba):
    alpha = rgba[...,3] > 0
    edge = alpha & ~ndimage.binary_erosion(alpha)
    rgb = rgba[...,:3].astype(np.int16)
    m = np.minimum(rgb[...,0], rgb[...,2]) - rgb[...,1]
    return dict(size=[int(rgba.shape[1]), int(rgba.shape[0])], opaque_px=int(alpha.sum()),
                edge_px=int(edge.sum()), magenta_fringe_edge_px=int((edge & (m > 60)).sum()),
                magenta_opaque_px=int((alpha & (m > 120)).sum()),
                alpha_values=sorted(np.unique(rgba[...,3]).tolist()))

manifest = {"batch": "batch10", "variant": "day", "key_colour": "magenta #FF00FF",
            "cutout": "pixfix chroma-key FF00FF tol 0.25 grid-size 2 no-quantize + despill/choke (2-pass, 2px band) + trim, binary alpha",
            "normal": "spritefusion-sprite-normals defaults (opengl)",
            "assets": []}
finals = {}
for name, desc, src, lantern_boxes in ASSETS:
    pix = np.asarray(Image.open(D+f"raw/{name}_pixfix_raw.png").convert("RGBA"))
    cut, removed = clean_components(despill_choke(pix))
    ys, xs = np.where(cut[...,3] > 0)
    y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    cut = cut[y0:y1, x0:x1]
    Image.fromarray(cut).save(D+f"{name}.png")
    finals[name] = cut
    # emissive: black, lantern glass only (warm bright px inside lantern boxes, shifted to trimmed coords)
    em = np.zeros_like(cut); em[...,3] = cut[...,3]
    lantern_px = 0
    if lantern_boxes:
        rgb = cut[...,:3].astype(np.int16)
        warm = (rgb[...,0] > 170) & (rgb[...,1] > 90) & (rgb[...,1] < 215) & \
               (rgb[...,2] < 130) & ((rgb[...,0]-rgb[...,2]) > 110) & (cut[...,3] > 0)
        mask = np.zeros(cut.shape[:2], bool)
        for (bx0,by0,bx1,by1) in lantern_boxes:
            mask[max(by0-y0,0):by1-y0, max(bx0-x0,0):bx1-x0] = True
        glow = warm & mask
        glow = ndimage.binary_dilation(glow, iterations=1) & (cut[...,3] > 0) & mask
        em[glow,:3] = np.clip(cut[glow,:3].astype(np.int16)*1.15, 0, 255).astype(np.uint8)
        lantern_px = int(glow.sum())
    Image.fromarray(em).save(D+f"{name}_e.png")
    # pivot: centroid x of bottom 8% opaque rows (footprint), y = bottom
    h, w = cut.shape[:2]
    band = cut[int(h*0.92):,:,3] > 0
    cols = np.where(band.any(axis=0))[0]
    pivot = [int((cols.min()+cols.max())//2), int(h-1)] if len(cols) else [w//2, h-1]
    sha = hashlib.sha256(open(D+"raw/"+src,'rb').read()).hexdigest()
    entry = dict(name=name, description=desc, variant="day", key_colour="magenta #FF00FF",
                 file=f"{name}.png", normal_file=f"{name}_n.png", emissive_file=f"{name}_e.png",
                 source=f"raw/{src}", source_sha256=sha, pivot=pivot,
                 transparent=True, ground_shadow=False, light_direction="upper-left",
                 status="candidate, not final (independent QC pending)",
                 stray_px_removed=removed, emissive_lantern_px=lantern_px, **metrics(cut))
    manifest["assets"].append(entry)
    print(name, entry["size"], "pivot", pivot, "fringe", entry["magenta_fringe_edge_px"],
          "interior_mag", entry["magenta_opaque_px"], "lantern_px", lantern_px, "stray", removed)

json.dump(manifest, open(D+"manifest_gate_pole.json","w"), indent=1)

# preview sheet: dark / light / checker-ish magenta-key check, both assets + _n/_e thumbs added later if present
def panel(im_arr, bgc, w=560, h=620):
    p = Image.fromarray(im_arr); p.thumbnail((w-20, h-40))
    c = Image.new("RGB", (w,h), bgc)
    c.paste(p, ((w-p.width)//2, 35), p); return c
rows = []
for label, bgc, fg in [("dark",(18,18,28),(255,255,255)), ("light",(242,242,242),(0,0,0))]:
    sheet = Image.new("RGB", (560*2, 620), bgc); d = ImageDraw.Draw(sheet)
    for i,(name,_,_,_) in enumerate(ASSETS):
        sheet.paste(panel(finals[name], bgc), (i*560,0))
        d.text((i*560+10,8), f"{name} on {label}", fill=fg)
    rows.append(sheet)
prev = Image.new("RGB", (1120, 1240), (0,0,0))
prev.paste(rows[0],(0,0)); prev.paste(rows[1],(0,620))
prev.save(D+"preview_gate_pole.png")
print("preview saved")
