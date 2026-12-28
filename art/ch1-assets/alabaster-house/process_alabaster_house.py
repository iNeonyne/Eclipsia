#!/usr/bin/env python3
"""Convert Alabaster-style house concept to game assets.
Route: pixfix chroma-key FFFFFF (source bg is white) + enclosed-hole fill
(whitewash protection) + 1px near-white fringe choke + despill, binary alpha, trim.
Parts are polygon-masked overlay crops from the same cut (offsets in manifest);
behind-part pixels are NOT inpainted, so parts are swap/overlay modules, not
clean recomposable layers. Wall/body = building minus roof polygon.
"""
import hashlib, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_WEBP = "/home/hatch/workspace/imagine_media/media-generation-alabaster-dawn-inspired-detail-0-191ca15a-26b6-44e5-a5c7-7070654d9ca5.webp"
NAME = "west_house_alabaster"

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def save_rgba(arr, path):
    Image.fromarray(arr.astype(np.uint8), "RGBA").save(path, optimize=True)
    return path

def trim(arr):
    """Return trimmed arr, offset (x,y)."""
    alpha = arr[:, :, 3] > 0
    ys, xs = np.where(alpha)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return arr[y0:y1, x0:x1].copy(), (int(x0), int(y0))

def poly_mask(shape, points):
    m = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(m).polygon(points, fill=255)
    return np.array(m) > 0

def rect_mask(shape, box):
    m = np.zeros(shape[:2], bool)
    x0, y0, x1, y1 = box
    m[y0:y1, x0:x1] = True
    return m

source = np.array(Image.open(os.path.join(ROOT, "raw/source.png")).convert("RGB")).astype(np.int16)
pix = np.array(Image.open(os.path.join(ROOT, "raw/pixfix_chroma_white.png")).convert("RGBA"))
H, W = pix.shape[:2]
alpha = pix[:, :, 3] > 0

# --- enclosed-hole fill: transparent components not touching border = whitewash/highlights
lab, n = ndimage.label(~alpha)
border_labels = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
hole = (~alpha) & ~np.isin(lab, list(border_labels))
# only fill holes that look like subject (not huge enclosed bg pockets under eaves > 40000px)
sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)) if n else []
filled = 0
for i, s in enumerate(sizes, start=1):
    if i not in border_labels and s <= 40000:
        m = lab == i
        alpha[m] = True
        pix[m, :3] = source[m]
        filled += int(s)
print(f"enclosed holes filled: {filled}px")

# --- fringe choke: remove edge px that are near-white (key tint), 2 passes max
removed = 0
for _ in range(2):
    eroded = ndimage.binary_erosion(alpha)
    edge = alpha & ~eroded
    near_white = (pix[:, :, 0] > 242) & (pix[:, :, 1] > 242) & (pix[:, :, 2] > 240)
    kill = edge & near_white
    if not kill.any():
        break
    alpha[kill] = False
    removed += int(kill.sum())
print(f"fringe choke removed: {removed}px")

# --- despill: pull near-white edge px slightly down/warm (unmix white key)
eroded = ndimage.binary_erosion(alpha, iterations=2)
band = alpha & ~eroded
rgb = pix[:, :, :3].astype(np.float32)
lum = rgb.mean(axis=2, keepdims=True)
despill = band & (rgb.min(axis=2) > 225)
rgb[despill] = np.clip(rgb[despill] * 0.94, 0, 255)
pix[:, :, :3] = rgb.astype(np.uint8)
print(f"despilled edge px: {int(despill.sum())}")

pix[:, :, 3] = np.where(alpha, 255, 0)
pix[~alpha, :3] = 0
full = pix.copy()  # with grass base, smoke already keyed out by chroma

# --- building-only: cut grass base below foundation polyline + side grass
# boundary y(x): keep y <= boundary
pts = [(150, 900), (235, 990), (320, 1070), (455, 1155), (475, 1215),
       (650, 1245), (730, 1270), (950, 1335), (1035, 1270), (1090, 1195),
       (1300, 1125), (1380, 1065), (1450, 900)]
xs = np.arange(W)
bound = np.interp(xs, [p[0] for p in pts], [p[1] for p in pts])
yy = np.arange(H)[:, None]
building_mask = alpha & (yy <= bound[None, :])
# remove detached side grass: left of x=235 below roof eave, right of x=1385 below eave
building_mask[720:, :235] = False
building_mask[800:, 1385:] = False
# keep only largest component (drops stray grass tufts/stones)
lab, n = ndimage.label(building_mask)
if n > 1:
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    building_mask = lab == (1 + int(np.argmax(sizes)))
building = pix.copy()
building[~building_mask, 3] = 0
building[~building_mask, :3] = 0

# full variant: largest component + grass (drop stray stones), still no smoke
lab, n = ndimage.label(alpha)
sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
full_mask = lab == (1 + int(np.argmax(sizes)))
full[~full_mask, 3] = 0
full[~full_mask, :3] = 0

main_trim, main_off = trim(building)
full_trim, full_off = trim(full)
save_rgba(main_trim, os.path.join(ROOT, f"{NAME}.png"))
save_rgba(full_trim, os.path.join(ROOT, f"{NAME}_with_ground.png"))
print("main", main_trim.shape, main_off, "full", full_trim.shape, full_off)

# --- emissive: warm bright px inside window/lantern boxes, same alpha as main (source coords)
emit_boxes = [(340, 820, 412, 942),    # left window pane
              (532, 822, 588, 882),    # lantern glass
              (552, 652, 622, 742),    # dormer pane
              (758, 988, 848, 1122),   # front pane
              (1138, 958, 1222, 1078), # side pane
              (1168, 672, 1208, 732)]  # gable pane
in_box = np.zeros((H, W), bool)
for b in emit_boxes:
    in_box |= rect_mask((H, W), b)
r, g, bch = [source[:, :, i].astype(np.int16) for i in range(3)]
warm = in_box & building_mask & (r > 155) & (g > 95) & (bch < 150) & (r - bch > 65) & (g - bch > 25)
# clean specks, close small gaps
warm = ndimage.binary_opening(warm, structure=np.ones((2, 2)))
warm = ndimage.binary_closing(warm, structure=np.ones((3, 3))) & in_box & building_mask
emissive = np.zeros((H, W, 4), np.uint8)
emissive[:, :, 3] = np.where(building_mask, 255, 0)
emissive[warm, 0] = np.clip(r[warm] * 1.15, 0, 255)
emissive[warm, 1] = np.clip(g[warm] * 1.05, 0, 255)
emissive[warm, 2] = np.clip(bch[warm] * 0.8, 0, 255)
em_trim, _ = trim(emissive)
assert em_trim.shape == main_trim.shape, (em_trim.shape, main_trim.shape)
save_rgba(em_trim, os.path.join(ROOT, f"{NAME}_e.png"))
print(f"emissive px: {int(warm.sum())}")

# --- modular parts (polygon overlay crops, source coords)
roof_poly = [(180, 670), (285, 370), (425, 172), (560, 205), (800, 340),
             (985, 425), (1150, 475), (1280, 545), (1452, 758), (1362, 772), (1285, 655),
             (1160, 700), (1045, 800), (992, 1008), (885, 945), (765, 885),
             (665, 770), (625, 838), (520, 795), (455, 758), (345, 718), (255, 700)]
parts_def = {
    "roof": ("polygon", roof_poly),
    "chimney": ("polygon", [(995, 300), (1010, 262), (1095, 255), (1155, 292),
                            (1158, 340), (1128, 360), (1122, 592), (1018, 592), (1012, 365), (992, 345)]),
    "wall_body": ("building_minus_roof", None),
    "door": ("polygon", [(528, 960), (545, 912), (600, 898), (640, 925), (652, 980),
                         (650, 1182), (528, 1182)]),
    "window_left": ("rect", (300, 790, 430, 960)),
    "window_front": ("rect", (725, 955, 868, 1148)),
    "window_side": ("rect", (1105, 930, 1295, 1105)),
    "window_dormer": ("rect", (520, 625, 645, 765)),
    "banner": ("polygon", [(845, 1028), (958, 1002), (962, 1032), (938, 1038),
                           (936, 1195), (905, 1232), (876, 1198), (874, 1048), (848, 1052)]),
    "lantern": ("rect", (518, 792, 608, 892)),
    "flower_box_front": ("rect", (678, 1085, 885, 1195)),
    "steps": ("polygon", [(462, 1148), (640, 1178), (660, 1248), (478, 1220)]),
}
os.makedirs(os.path.join(ROOT, "parts"), exist_ok=True)
parts_meta = []
for pname, (kind, spec) in parts_def.items():
    if kind == "polygon":
        m = poly_mask((H, W), spec) & building_mask
    elif kind == "rect":
        m = rect_mask((H, W), spec) & building_mask
    else:  # wall_body
        m = building_mask & ~poly_mask((H, W), roof_poly) & ~poly_mask((H, W), parts_def["chimney"][1])
    if not m.any():
        print("EMPTY part", pname); continue
    arr = pix.copy()
    arr[~m, 3] = 0
    arr[~m, :3] = 0
    t, off = trim(arr)
    fname = f"parts/{NAME}_{pname}.png"
    save_rgba(t, os.path.join(ROOT, fname))
    parts_meta.append({
        "name": pname, "file": fname, "size": [int(t.shape[1]), int(t.shape[0])],
        "offset_in_source": list(off),
        "offset_in_main": [off[0] - main_off[0], off[1] - main_off[1]],
        "opaque_px": int((t[:, :, 3] > 0).sum()),
        "mask": kind, "sha256": sha(os.path.join(ROOT, fname)),
    })
    print(pname, t.shape, off)

# --- validation stats on main
a = main_trim[:, :, 3] > 0
edge = a & ~ndimage.binary_erosion(a)
near_white_edge = int((edge & (main_trim[:, :, 0] > 245) & (main_trim[:, :, 1] > 245)
                       & (main_trim[:, :, 2] > 243)).sum())
stats = {
    "opaque_px": int(a.sum()), "edge_px": int(edge.sum()),
    "near_white_fringe_edge_px": near_white_edge,
    "alpha_values": [int(v) for v in np.unique(main_trim[:, :, 3])],
    "transparent_corners": bool(main_trim[0, 0, 3] == 0 and main_trim[0, -1, 3] == 0
                                and main_trim[-1, 0, 3] == 0 and main_trim[-1, -1, 3] == 0),
    "enclosed_holes_filled_px": filled, "fringe_choke_removed_px": removed,
    "emissive_px": int(warm.sum()),
}
print(stats)

manifest = {
    "name": NAME, "variant": "day", "status": "candidate",
    "style": "Alabaster Dawn-inspired detailed HD pixel, 3/4 top-down front+roof (concept conversion, not copied asset)",
    "source": SRC_WEBP, "source_sha256": sha(SRC_WEBP), "source_size": [W, H],
    "key_colour": "white", "key_color": "#FFFFFF",
    "key_note": "source bg was white (bad key for whitewash); enclosed-hole fill protects walls, smoke keyed out",
    "cut_route": "pixfix --no-config process raw/source.png raw/pixfix_chroma_white.png --chroma-key FFFFFF --chroma-tolerance 0.25 --no-quantize --grid-size 2 --overwrite + enclosed-hole fill + near-white fringe choke (<=2 passes) + despill + trim, binary alpha",
    "file": f"{NAME}.png", "normal_file": f"{NAME}_n.png", "emissive_file": f"{NAME}_e.png",
    "with_ground_file": f"{NAME}_with_ground.png",
    "size": [int(main_trim.shape[1]), int(main_trim.shape[0])],
    "trim_offset_in_source": list(main_off),
    "pivot": [int(main_trim.shape[1] // 2), int(main_trim.shape[0] - 1)],
    "pivot_anchor": "bottom-centre",
    "transparent": True, "ground_shadow": False, "ground_patch": False,
    "ground_note": "main asset has grass base/path and smoke removed; _with_ground keeps grass base for reference only",
    "light_direction": "upper-left", "lighting": "neutral daylight as generated",
    "banner_law": "one navy banner, small red cross (as generated)",
    "parts_note": "parts are polygon/rect overlay crops from the same cut with offsets; behind-part pixels not inpainted, not clean recomposable layers. wall_body = building minus roof polygon.",
    "parts": parts_meta, "validation": stats,
    "sha256": sha(os.path.join(ROOT, f"{NAME}.png")),
    "emissive_sha256": sha(os.path.join(ROOT, f"{NAME}_e.png")),
    "with_ground_sha256": sha(os.path.join(ROOT, f"{NAME}_with_ground.png")),
}
json.dump(manifest, open(os.path.join(ROOT, "manifest.json"), "w"), indent=1)
print("manifest written")
