"""Cycle22 lane A: south ready-stance keyframe with dual crystal daggers.
Base layers copied unchanged from elyra-keyframe-south (locks preserved);
weapon layer = cycle21-b dagger design, mirrored outward-down, grips seated
on the black glove fists with gloved finger-wraps painted over each grip.
Effects layer = pale glow pixels flanking the white blade cracks.
Composite order: body, core, scarf, halo, weapon, effects (validator order).
"""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, json, os, math
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
BASE = os.path.join(ROOT, "studio/evidence/elyra-keyframe-south/layers")
REF  = os.path.join(ROOT, "studio/evidence/elyra-cycle21-b/weapon/elyra_dual-dagger_reference_512x384.png")
OUT  = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(OUT, "layers"), exist_ok=True)

layers = {}
for k in ["body", "core", "scarf", "halo"]:
    layers[k] = np.asarray(Image.open(f"{BASE}/elyra_idle_s_f0_{k}_512x768.png").convert("RGBA")).copy()

# --- extract reference daggers, mirror so blades point down-outward ---
ref = Image.open(REF).convert("RGBA")
left_ref  = ref.crop((123, 154, 232, 315))   # grip top-left, blade down-right
right_ref = ref.crop((278, 154, 389, 314))   # grip top-right, blade down-left
SCALE = 0.95
def prep(img):
    img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img.resize((round(img.width*SCALE), round(img.height*SCALE)), Image.NEAREST)
dag_l, dag_r = prep(left_ref), prep(right_ref)   # now blades down-left / down-right

weapon = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
# Grip axis (in mirrored dagger sprite): pommel near top-inner corner,
# guard ~55% across / 38% down. Seat grip centre on each glove fist:
# left fist centre ~(150,398), right fist centre ~(347,398) (measured on base).
# Sprite offsets chosen so grip segment crosses the fist, pommel above fist,
# gold guard just below fist.
POS_L = (78, 366)    # grip crosses glove fist, blade tip ~(80,521)
POS_R = (315, 360)  # asymmetric: right fist sits closer to centre
weapon.alpha_composite(dag_l, POS_L)
weapon.alpha_composite(dag_r, POS_R)

# --- gloved finger wraps over each grip (exact grip contact) ---
# Grip axis endpoints estimated from placed sprites (pommel -> guard centre).
def finger_wraps(draw, p0, p1):
    # three finger bands perpendicular to grip axis, glove tones from base palette
    axis = np.array(p1, float) - np.array(p0, float); L = np.hypot(*axis); u = axis/L
    v = np.array([-u[1], u[0]])
    for t in (0.30, 0.52, 0.74):            # along grip, inside fist span
        c = np.array(p0, float) + axis*t
        for half, col in [(11, (6,4,22,255)), (9, (45,43,52,255))]:
            a, b = c - v*half, c + v*half
            draw.line([tuple(a), tuple(b)], fill=col, width=11 if half==11 else 9)
        a, b = c - v*8 - u*3, c + v*8 - u*3  # top highlight edge of finger
        draw.line([tuple(a), tuple(b)], fill=(98,92,104,255), width=2)
d = ImageDraw.Draw(weapon)
# left grip: pommel ~(POS_L + (86,14)) guard centre ~(POS_L + (52,62))
finger_wraps(d, (POS_L[0]+88, POS_L[1]+12), (POS_L[0]+50, POS_L[1]+64))
finger_wraps(d, (POS_R[0]+dag_r.width-88, POS_R[1]+12), (POS_R[0]+dag_r.width-50, POS_R[1]+64))
layers["weapon"] = np.asarray(weapon).copy()

# --- effects: pale glow flanking white crack pixels on blades only ---
w = layers["weapon"].astype(int)
white = (w[:,:,3]>0) & (w[:,:,0]>240) & (w[:,:,1]>240) & (w[:,:,2]>240)
glow = np.asarray(Image.fromarray((white*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)))>0
effects = np.zeros((768,512,4), np.uint8)
effects[glow & (w[:,:,3]==0)] = (232,240,248,255)   # existing palette pale; behind/around cracks
layers["effects"] = effects

order = ["body","core","scarf","halo","weapon","effects"]
def composite(ls):
    comp = np.zeros((768,512,4), np.uint8) if ls["body"].shape[0]==768 else np.zeros((384,256,4), np.uint8)
    for k in order:
        m = ls[k][:,:,3]>0; comp[m] = ls[k][m]
    return comp
comp = composite(layers)
def cell(arr): return np.asarray(Image.fromarray(arr,"RGBA").resize((256,384), Image.NEAREST))
cell_layers = {k: cell(v) for k,v in layers.items()}
cell_comp = composite(cell_layers)
assert (cell_comp == cell(comp)).all(), "cell recomposite != downscaled master"

def save(arr, path): Image.fromarray(arr,"RGBA").save(path); print(path, int((arr[:,:,3]>0).sum()))
save(comp, f"{OUT}/elyra_ready_s_f0_512x768.png")
save(cell_comp, f"{OUT}/elyra_ready_s_f0_256x384.png")
for k in order:
    save(layers[k], f"{OUT}/layers/elyra_ready_s_f0_{k}_512x768.png")
    save(cell_layers[k], f"{OUT}/layers/elyra_ready_s_f0_{k}_256x384.png")

# palette: all used colours (<=128) padded to exactly 128
cols = {}
for arr in [comp]+[layers[k] for k in order]:
    for c in map(tuple, arr[arr[:,:,3]>0][:,:3]): cols[c] = cols.get(c,0)+1
hexes = ["#%02x%02x%02x"%c for c in sorted(cols, key=cols.get, reverse=True)]
print("used colours", len(hexes)); assert len(hexes) <= 128
i = 0
while len(hexes) < 128:
    c = "#%02x%02x%02x"%(i,i,i+1); i += 1
    if c not in hexes: hexes.append(c)
json.dump({"count":128,"colours":hexes}, open(f"{OUT}/palette_ready.json","w"), indent=1)

# previews
def on_bg(arr, bg):
    base = Image.new("RGBA",(arr.shape[1],arr.shape[0]),bg+(255,))
    base.alpha_composite(Image.fromarray(arr,"RGBA")); return base.convert("RGB")
on_bg(comp,(18,20,28)).save(f"{OUT}/preview_dark.png")
on_bg(comp,(235,235,238)).save(f"{OUT}/preview_light.png")
chk = np.zeros((768,512,3),np.uint8)
yy,xx = np.mgrid[0:768,0:512]; chk[((xx//16)+(yy//16))%2==0]=(200,200,200); chk[((xx//16)+(yy//16))%2==1]=(120,120,120)
base = Image.fromarray(chk,"RGB").convert("RGBA"); base.alpha_composite(Image.fromarray(comp,"RGBA"))
base.convert("RGB").save(f"{OUT}/preview_checker.png")
# grip zooms (both fists) + face zoom, nearest
full = on_bg(comp,(18,20,28))
for name,box in [("preview_grip_left_zoom.png",(40,300,220,540)),
                 ("preview_grip_right_zoom.png",(292,300,472,540)),
                 ("preview_face_zoom.png",(180,0,340,200))]:
    c = full.crop(box); c.resize((c.width*3,c.height*3),Image.NEAREST).save(f"{OUT}/{name}")
# layers sheet
sheet = Image.new("RGB",(512*3,768*2),(24,26,34))
for i,k in enumerate(order):
    sheet.paste(on_bg(layers[k],(24,26,34)),((i%3)*512,(i//3)*768))
sheet.resize((1152,1152),Image.LANCZOS).save(f"{OUT}/preview_layers_dark.png")
print("bbox", Image.fromarray(comp,"RGBA").getchannel("A").getbbox())
print("cell bbox", Image.fromarray(cell_comp,"RGBA").getchannel("A").getbbox())
