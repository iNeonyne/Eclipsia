#!/usr/bin/env python3
"""Lane7 QC fix. New art: image-gen sheets in raw/ (menus 2x2, portraits 3x2).
Scripts only: magenta key, split, palette mute, re-palette, proof composition.
Scene background = lane8 layout proof (lane2 night houses = registered lit
windows in situ). Candidate only: final 0, Gate 0/18, no self-QC.
"""
import json, os, shutil
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
ISO = os.path.dirname(ROOT)
def P(*a): return os.path.join(ROOT, *a)
def font(s=18):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default()

def key_magenta(im):
    im = im.convert("RGBA"); a = np.array(im).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = np.minimum(r, b) - g
    alpha = np.where(d > 90, 0, np.where(d > 35, 255 - (d - 35) * 255 // 55, 255)).astype(np.uint8)
    out = np.array(im); out[..., 3] = alpha
    spill = (d > 20) & (alpha > 0)
    out[..., 0] = np.where(spill, np.minimum(out[..., 0], out[..., 1] + 40), out[..., 0])
    out[..., 2] = np.where(spill, np.minimum(out[..., 2], out[..., 1] + 40), out[..., 2])
    return Image.fromarray(out, "RGBA")

def mute(im, sat=0.88, bright=1.0):
    a = im.split()[3]
    rgb = ImageEnhance.Brightness(ImageEnhance.Color(im.convert("RGB")).enhance(sat)).enhance(bright)
    out = rgb.convert("RGBA"); out.putalpha(a); return out

def split(sheet, cols, rows, names, outdir, size=None):
    """Split by connected components (panels/portraits may cross grid lines)."""
    from scipy import ndimage
    im = key_magenta(Image.open(sheet))
    a = np.array(im)[..., 3] > 10
    lab, n = ndimage.label(a)
    comps = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < 2000: continue
        comps.append((ys.min(), xs.min(), ys.max() + 1, xs.max() + 1, i))
    comps.sort(key=lambda c: (c[0] // 200, c[1]))  # row bands, then left->right
    assert len(comps) >= len(names), (sheet, len(comps))
    for (y0, x0, y1, x1, i), name in zip(comps, names):
        cell = np.array(im); cell[lab != i, 3] = 0
        cell = mute(Image.fromarray(cell).crop((x0, y0, x1, y1)))
        if size:
            canvas = Image.new("RGBA", size, (0, 0, 0, 0))
            inner = cell.copy(); inner.thumbnail((size[0] - 8, size[1] - 8), Image.LANCZOS)
            canvas.alpha_composite(inner, ((size[0] - inner.width) // 2, (size[1] - inner.height) // 2))
            cell = canvas
        cell.save(P(outdir, name)); print("made", outdir, name, cell.size)

raw = sorted(os.listdir(P("raw")))
menus_sheet = P("raw", [f for f in raw if "ui-sprite-sheet-0-d0922ad3" in f][0])
port_sheet = P("raw", [f for f in raw if "portrait-sp-0-9c6ecd9e" in f][0])

# --- menus: real panel assets (was proof-only) ---
split(menus_sheet, 2, 2,
      ["panel_inventory.png", "panel_settings.png", "panel_updater.png", "panel_pause.png"],
      "03-menus", size=(640, 480))
json.dump({
    "panels": {"inventory": "panel_inventory.png", "settings": "panel_settings.png",
               "updater": "panel_updater.png", "pause": "panel_pause.png",
               "dialogue": "keep_hud_dialogue_box.png"},
    "source": "image-gen sheet raw/ (2x2), magenta-key split, palette mute only",
    "nine_slice_px_at_640x480": {"left": 56, "right": 56, "top": 48, "bottom": 48},
    "interior": "deep warm brown, text cream #F0E4C8, headings brass #C6A740, outline #4F2913",
    "status": "candidate, engine 9-slice integration NOT RUN, final 0 Gate 0/18"},
    open(P("03-menus", "panels.json"), "w"), indent=2)

# --- portraits: chunky pixel Cainos family, Elyra NO blue chest gem ---
for n in ["elyra", "alba", "smith", "elder", "maren", "nia"]:
    src = P("05-portraits", f"portrait_{n}.png")
    dst = P("05-portraits", f"variant_painterly_portrait_{n}.png")
    if os.path.exists(src) and not os.path.exists(dst):
        shutil.copy(src, dst)
def split_grid_clean(sheet, cols, rows, names, outdir, size):
    from scipy import ndimage
    im = key_magenta(Image.open(sheet)); W, H = im.size; cw, ch = W // cols, H // rows
    lab, n = ndimage.label(np.array(im)[..., 3] > 10)
    cents = ndimage.center_of_mass(np.array(im)[..., 3] > 10, lab, range(1, n + 1))
    for i, name in enumerate(names):
        c, r = i % cols, i // cols
        keep = [j + 1 for j, (cy, cx) in enumerate(cents)
                if c * cw <= cx < (c + 1) * cw and r * ch <= cy < (r + 1) * ch]
        cell = np.array(im); cell[~np.isin(lab, keep), 3] = 0
        cell = Image.fromarray(cell).crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
        bbox = cell.split()[3].getbbox()
        if bbox: cell = cell.crop(bbox)
        cell = mute(cell)
        canvas = Image.new("RGBA", size, (0, 0, 0, 0))
        inner = cell.copy(); inner.thumbnail((size[0] - 8, size[1] - 8), Image.LANCZOS)
        canvas.alpha_composite(inner, ((size[0] - inner.width) // 2, (size[1] - inner.height) // 2))
        canvas.save(P(outdir, name)); print("made", outdir, name)
split_grid_clean(port_sheet, 3, 2,
      [f"portrait_{n}.png" for n in ["elyra", "alba", "smith", "elder", "maren", "nia"]],
      "05-portraits", size=(256, 256))
# pixel-crunch cleanup: 128 -> 256 nearest keeps chunky clusters at dialogue size
for n in ["elyra", "alba", "smith", "elder", "maren", "nia"]:
    p = P("05-portraits", f"portrait_{n}.png"); im = Image.open(p)
    im.resize((128, 128), Image.LANCZOS).resize((256, 256), Image.NEAREST).save(p)

# --- forge/hearth/crystal muted variants (style-fit fix) ---
for src, dst, sat, br in [("09-forge-hearth/forge_glow.png", "09-forge-hearth/forge_glow_muted.png", 0.55, 0.88),
                          ("09-forge-hearth/hearth_glow.png", "09-forge-hearth/hearth_glow_muted.png", 0.60, 0.90),
                          ("10-crystal-glow/crystal_cluster.png", "10-crystal-glow/crystal_cluster_muted.png", 0.45, 0.82)]:
    mute(Image.open(P(src)).convert("RGBA"), sat, br).save(P(dst)); print("muted", dst)

# --- joystick knob re-palette purple -> warm brass/brown, smaller in proof ---
knob = Image.open(P("04-touch", "keep_hud_joystick_knob.png")).convert("RGBA")
a = np.array(knob).astype(np.float32)
purple = (a[..., 2] > a[..., 1] + 18) & (a[..., 3] > 0)
a[..., 0] = np.where(purple, np.minimum(255, a[..., 0] * 1.25 + 30), a[..., 0])
a[..., 1] = np.where(purple, a[..., 1] * 0.95 + 18, a[..., 1])
a[..., 2] = np.where(purple, a[..., 2] * 0.45, a[..., 2])
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(P("04-touch", "joystick_knob_brass.png"))

# --- lit-window registry: per-house registered windows (lane2 night sprites) ---
anchors = json.load(open(os.path.join(ISO, "lane2-houses", "anchors.json")))
registry = {"rule": "Night proof uses lane2 *_night house sprites whole: lit windows are "
                    "registered to each house plot/wall, never pasted rectangles. "
                    "Window spill pool anchors at door/lantern, ground plane, under RED.",
            "houses": {k: {"day": v["file"], "night": v["night_file"], "windows_uv": v.get("windows"),
                           "door_uv": v.get("door") or v.get("door_forge") or v.get("door_threshold"),
                           "lantern_uv": v.get("lantern"), "elevation": v.get("elevation")}
                       for k, v in anchors.items()},
            "status": "candidate registry; Blazium per-plot swap integration NOT RUN"}
json.dump(registry, open(P("07-lit-windows", "registered_windows.json"), "w"), indent=2)

# --- font spec (no font bundled/claimed) ---
font_spec = {
    "status": "SPEC ONLY - no font file bundled, license check + user pick owed, final 0",
    "role": "dialogue/menus/HUD numerals; must read at 720p on POCO X6 Pro, arm's length",
    "style": "chunky pixel / humanist, warm, Cainos family; not thin, not sci-fi",
    "sizes_px_at_720p": {"dialogue": 28, "menu_item": 26, "menu_heading": 34,
                          "hud_numeral": 24, "small_label_min": 20},
    "line_height": 1.25, "letter_spacing_px": 0,
    "colors": {"text": "#F0E4C8", "heading": "#C6A740", "disabled": "#8A7A63",
               "outline": "#4F2913", "shadow": "2px warm brown, no black"},
    "outline_px": 2, "safe_area": "keep text >=48px from screen edges (notch), touch targets >=64px",
    "coverage_needed": ["Latin", "Arabic (localization check owed)", "digits", "punctuation"],
    "candidate_classes_to_license_check": ["pixel bitmap (e.g. VT323/Silkscreen class)",
                                            "humanist sans fallback for Arabic"],
    "engine": "Blazium LabelSettings + FontVariation; MSDF off for pixel font, nearest filter",
    "proof_note": "proof_menus uses DejaVu Bold as PLACEHOLDER metrics demo only, not the game font"}
json.dump(font_spec, open(P("03-menus", "font_spec.json"), "w"), indent=2)
with open(P("03-menus", "FONT-SPEC.md"), "w") as fh:
    fh.write("# Font spec — candidate, SPEC ONLY (no font bundled)\n\n"
             + "\n".join(f"- **{k}**: {v}" for k, v in font_spec.items()) + "\n")

# --- proofs: day/night scene (registered windows) + HUD + pool UNDER red ---
def pool(w, alpha=130):
    h = w // 2; yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    out = np.zeros((h, w, 4), np.uint8); out[..., 0], out[..., 1], out[..., 2] = 198, 167, 64
    out[..., 3] = (np.clip(1 - d, 0, 1) ** 2.0 * alpha).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def hud(canvas):
    hp = Image.open(P("02-hud", "keep_hud_hp_bar.png")); fill = Image.open(P("02-hud", "keep_hud_hp_fill.png"))
    st = Image.open(P("02-hud", "keep_hud_stamina_bar.png")); sfill = Image.open(P("02-hud", "keep_hud_stamina_fill.png"))
    icon = Image.open(P("01-icons", "icon_elyra.png"))
    canvas.alpha_composite(icon.resize((64, 64)), (16, 12))
    canvas.alpha_composite(hp.resize((300, 56)), (88, 14)); canvas.alpha_composite(fill.resize((262, 23)), (107, 30))
    canvas.alpha_composite(st.resize((262, 38)), (88, 74)); canvas.alpha_composite(sfill.resize((224, 14)), (107, 86))
    mm = Image.open(P("02-hud", "keep_hud_minimap_frame.png")); canvas.alpha_composite(mm.resize((112, 112)), (1152, 12))
    joy = Image.open(P("04-touch", "keep_hud_joystick_base.png"))
    knob2 = Image.open(P("04-touch", "joystick_knob_brass.png"))
    canvas.alpha_composite(joy.resize((124, 124)), (24, 552))          # smaller base
    canvas.alpha_composite(knob2.resize((56, 56)), (58, 586))          # smaller brass knob
    atk = Image.open(P("04-touch", "keep_hud_btn_atk.png")); dash = Image.open(P("04-touch", "keep_hud_btn_dash.png"))
    canvas.alpha_composite(atk.resize((132, 132)), (1124, 552)); canvas.alpha_composite(dash.resize((96, 96)), (1024, 588))
    return canvas

stats = {}
for name in ["day", "night"]:
    scene = Image.open(os.path.join(ISO, "lane8-layout-ledger", f"proof_layout_{name}_1280x720.png")).convert("RGBA")
    canvas = scene.crop((0, 0, 1280, 688)).resize((1280, 720), Image.LANCZOS)
    if name == "night":
        # 1) warm pool on ground FIRST
        canvas.alpha_composite(pool(320, 150), (480, 380))
        # muted crystal grounded at shrine edge, small
        cry = Image.open(P("10-crystal-glow", "crystal_cluster_muted.png"))
        cry = cry.resize((round(cry.width * 72 / cry.height), 72), Image.LANCZOS)
        canvas.alpha_composite(cry, (952, 430))
    # 2) RED telegraph AFTER pool: pool never renders over RED
    red = Image.new("RGBA", (240, 120), (0, 0, 0, 0)); rd = ImageDraw.Draw(red)
    rd.polygon([(120, 4), (236, 60), (120, 116), (4, 60)], fill=(220, 30, 30, 165), outline=(255, 70, 60, 255), width=4)
    canvas.alpha_composite(red, (520, 392))
    canvas = hud(canvas)
    d = ImageDraw.Draw(canvas); d.rectangle([0, 688, 1280, 720], fill=(24, 16, 10, 255))
    d.text((14, 696), f"LANE7 {name.upper()} candidate - registered lit windows in situ, pool UNDER red, "
                      f"brass joystick, muted crystal - final0 Gate0/18", font=font(15), fill=(240, 228, 200))
    canvas.convert("RGB").save(P(f"proof_{name}_1280x720.png"))
    arr = np.array(canvas.convert("RGB"))[:688]
    stats[name] = {"min_px": int(arr.min()), "pure_black_px": int((arr.sum(axis=2) == 0).sum()),
                   "red_telegraph_centre_rgb": arr[452, 640].tolist()}

# Elyra portrait blue-gem check: saturated blue pixels in chest band
el = np.array(Image.open(P("05-portraits", "portrait_elyra.png")).convert("RGBA")).astype(int)
chest = el[150:256, 70:190]
blue = int(((chest[..., 2] > chest[..., 0] + 40) & (chest[..., 2] > 110) & (chest[..., 3] > 0)).sum())
stats["elyra_portrait_chest_saturated_blue_px"] = blue
json.dump(stats, open(P("proof_stats.json"), "w"), indent=2)
print(stats)

# menus proof with placeholder text metrics
canvas = Image.new("RGBA", (1280, 720), (36, 26, 18, 255))
panels = [("panel_inventory.png", "INVENTORY", (30, 30)), ("panel_settings.png", "SETTINGS", (670, 30)),
          ("panel_updater.png", "UPDATE", (30, 380)), ("panel_pause.png", "PAUSE", (670, 380))]
for f, label, (x, y) in panels:
    p = Image.open(P("03-menus", f)).resize((580, 300), Image.LANCZOS)
    canvas.alpha_composite(p, (x, y))
    d = ImageDraw.Draw(canvas); d.text((x + 36, y + 22), label, font=font(28), fill=(240, 228, 200))
d = ImageDraw.Draw(canvas); d.rectangle([0, 688, 1280, 720], fill=(24, 16, 10, 255))
d.text((14, 696), "LANE7 MENUS candidate - image-gen panels, placeholder text only (font spec in 03-menus) - final0 Gate0/18",
       font=font(15), fill=(240, 228, 200))
canvas.convert("RGB").save(P("proof_menus_1280x720.png"))

# UI sheet: pixel portraits + muted props + brass knob
canvas = Image.new("RGBA", (1280, 720), (36, 26, 18, 255)); d = ImageDraw.Draw(canvas)
d.text((24, 14), "LANE7 UI candidate: pixel portraits (no blue gem) | muted forge/hearth/crystal | brass joystick",
       font=font(20), fill=(240, 228, 200))
for i, n in enumerate(["elyra", "alba", "smith", "elder", "maren", "nia"]):
    im = Image.open(P("05-portraits", f"portrait_{n}.png")).resize((190, 190), Image.NEAREST)
    x = 24 + i * 208; canvas.alpha_composite(im, (x, 56)); d.text((x + 8, 252), n, font=font(18), fill=(240, 228, 200))
items = [("09-forge-hearth/forge_glow_muted.png", "forge_muted"), ("09-forge-hearth/hearth_glow_muted.png", "hearth_muted"),
         ("10-crystal-glow/crystal_cluster_muted.png", "crystal_muted"), ("07-lit-windows/window_lit.png", "window_lit"),
         ("08-lantern-pools/lantern_on.png", "lantern_on"), ("04-touch/joystick_knob_brass.png", "knob_brass")]
for i, (f, label) in enumerate(items):
    im = Image.open(P(f)); im.thumbnail((180, 300), Image.LANCZOS)
    x = 24 + i * 208; canvas.alpha_composite(im, (x + (190 - im.width) // 2, 320))
    d.text((x + 8, 640), label, font=font(18), fill=(240, 228, 200))
canvas.convert("RGB").save(P("proof_ui_sheet_1280x720.png"))
print("proofs done")
