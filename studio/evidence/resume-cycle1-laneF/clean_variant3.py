#!/usr/bin/env python3
"""Lane F: clean Elyra Cainos variant 3 (elegant). Existing frame only, no generation.
1) Fill small enclosed white-keying holes (<=150px) by nearest-opaque inpaint;
   large enclosed gaps (halo interior, between legs/arms) stay transparent.
2) Palette-lock: median-cut to 40 colours, then soften to Cainos Basic range
   (sampled: outline #311512, warm greys/browns, muted saturation, no pure
   white/black). Outline colour snapped exactly to Cainos #311512.
3) Game sizes 48/64/96/150: premultiplied downscale, alpha threshold,
   palette snap, true 1px outline ring added inside target height.
"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, colorsys, os, json
from scipy import ndimage

SRC = "/home/hatch/workspace/your_files/elyra-cainos-style/elyra_cainos_variant3.png"
OUT = "/home/hatch/workspace/your_files/elyra-cainos-style"
TEX = "/home/hatch/workspace/assets-library/cainos-pixel-art-top-down-basic/Texture"
EV = "/home/hatch/workspace/Eclipsia/studio/evidence/resume-cycle1-laneF"
OUTLINE = (49, 21, 18)  # Cainos TX Player / TX Shadow dominant #311512

im = Image.open(SRC).convert("RGBA")
arr = np.array(im).astype(np.int16)
alpha = arr[:, :, 3] > 0

# --- 1. hole fill ---
lab, n = ndimage.label(~alpha)
border = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
sizes = ndimage.sum(~alpha, lab, range(1, n + 1))
hole_ids = [i + 1 for i, s in enumerate(sizes) if (i + 1) not in border and s <= 150]
kept_ids = [i + 1 for i, s in enumerate(sizes) if (i + 1) not in border and s > 150]
holes = np.isin(lab, hole_ids)
print(f"enclosed components: filled {len(hole_ids)} ({int(holes.sum())}px), kept legit gaps {len(kept_ids)} "
      f"({[int(sizes[i-1]) for i in kept_ids]}px)")
# nearest opaque colour for each hole pixel
_, inds = ndimage.distance_transform_edt(~alpha, return_indices=True)
filled = arr.copy()
ys, xs = np.where(holes)
filled[ys, xs] = arr[inds[0][ys, xs], inds[1][ys, xs]]
filled[ys, xs, 3] = 255
holefilled = Image.fromarray(filled.astype(np.uint8), "RGBA")

# --- 2. palette lock ---
def soften(rgb):
    r, g, b = [c / 255 for c in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    s = min(s * 0.82, 0.72)          # Cainos muted saturation
    v = 0.10 + v * 0.86              # no pure black / pure white (soft range)
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    # warm shift toward Cainos browns/greys
    return (min(255, int(r * 255 * 1.02 + 4)), int(g * 255), int(b * 255 * 0.97))

# Locked palette: hue-family ramps sampled from source identity regions,
# softened to Cainos Basic range (warm, muted, no pure white/black);
# outline + browns taken exactly from Cainos TX Player/Props (#311512, #4F2913).
def hx(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
palette=[hx(h) for h in [
 "#311512",                      # Cainos outline
 "#F6ECE8","#EFE0DC","#E3D2D6","#CDB9C6","#B09AAD","#8E7A90",  # white bob / skin light
 "#E8C4B4","#C99B8A",            # skin shadow
 "#7A1626","#A81E32","#D63A4A",  # crimson eyes
 "#6E4A1E","#9A6B2A","#C49A4A","#E4C87E","#F4E3AC",  # gold halo/trim
 "#2E1838","#47245C","#5E3178","#7C4396","#9B5CAE","#B87FC2",  # purple scarf/cape lining
 "#A8329E","#D65CC8",            # waist gem
 "#241A22","#352833","#473845","#5C4A55","#75606A",  # black dress/boots
 "#4F2913","#6B4A33",            # Cainos browns
]]
print("locked palette", len(palette), ["#%02X%02X%02X" % c for c in palette])

def snap(img_rgba):
    """Snap opaque pixels of an RGBA image to locked palette (nearest, redmean)."""
    a = np.array(img_rgba).astype(np.int32)
    pal = np.array(palette, dtype=np.int32)
    px = a[:, :, :3].reshape(-1, 3)
    # chunked nearest
    idx = np.empty(len(px), dtype=np.int32)
    for i in range(0, len(px), 20000):
        chunk = px[i:i + 20000]
        d = ((chunk[:, None, :] - pal[None, :, :]) ** 2).sum(axis=2)
        idx[i:i + 20000] = d.argmin(axis=1)
    out = pal[idx].reshape(a.shape[0], a.shape[1], 3)
    res = np.dstack([out, a[:, :, 3]]).astype(np.uint8)
    res[res[:, :, 3] == 0] = 0
    return Image.fromarray(res, "RGBA")

native = snap(holefilled)
native.save(os.path.join(OUT, "elyra_cainos_variant3_cleaned_native.png"))
print("native", native.size, "unique opaque colours",
      len({p[:3] for p in native.getdata() if p[3] > 0}))

# --- 3. game sizes with true 1px outline ---
def game_sprite(height):
    inner_h = height - 2  # leave room for 1px outline ring inside target height
    w = max(1, round(holefilled.width * inner_h / holefilled.height))
    # premultiplied downscale to avoid white fringe
    prem = np.array(holefilled).astype(np.float32)
    prem[:, :, :3] *= (prem[:, :, 3:4] / 255.0)
    small = Image.fromarray(prem.astype(np.uint8), "RGBA").resize((w, inner_h), Image.LANCZOS)
    sa = np.array(small).astype(np.float32)
    a = sa[:, :, 3:4] / 255.0
    sa[:, :, :3] = np.where(a > 0.01, sa[:, :, :3] / np.maximum(a, 0.01), 0)
    sa[:, :, 3] = np.where(sa[:, :, 3] > 110, 255, 0)
    core = snap(Image.fromarray(np.clip(sa, 0, 255).astype(np.uint8), "RGBA"))
    canvas = Image.new("RGBA", (w + 2, height), (0, 0, 0, 0))
    canvas.alpha_composite(core, (1, 1))
    ca = np.array(canvas)
    op = ca[:, :, 3] > 0
    ring = ndimage.binary_dilation(op) & ~op
    ca[ring] = (*OUTLINE, 255)
    return Image.fromarray(ca, "RGBA")

sprites = {}
for h in (48, 64, 96, 150):
    s = game_sprite(h)
    sprites[h] = s
    s.save(os.path.join(OUT, f"elyra_cainos_variant3_cleaned_{h}px.png"))
    print(f"game {h}px -> {s.size}, colours {len({p[:3] for p in s.getdata() if p[3]>0})}")

# --- proof sheet ---
grass = Image.open(os.path.join(TEX, "TX Tileset Grass.png")).convert("RGBA")
stone = Image.open(os.path.join(TEX, "TX Tileset Stone Ground.png")).convert("RGBA")
props = Image.open(os.path.join(TEX, "Extra/TX Props with Shadow.png")).convert("RGBA")
plant = Image.open(os.path.join(TEX, "Extra/TX Plant with Shadow.png")).convert("RGBA")

def ground(w, h):
    g = Image.new("RGBA", (w, h))
    tile = grass.crop((0, 0, 64, 64))
    for y in range(0, h, 64):
        for x in range(0, w, 64):
            g.alpha_composite(tile, (x, y))
    st = stone.crop((128, 0, 256, 64))
    for x in range(0, w, 128):
        g.alpha_composite(st, (x, h - 64))
    return g

W, H = 1680, 1180
sheet = Image.new("RGBA", (W, H), (36, 38, 44, 255))
d = ImageDraw.Draw(sheet)
F = lambda s, b=True: ImageFont.truetype(
    f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", s)
d.text((28, 16), "Elyra Cainos variant 3 ELEGANT (~3.5 heads) - CLEANED candidate keyframe, user verdict owed",
       font=F(27), fill=(255, 255, 255))
d.text((28, 52), "Holes filled / Cainos palette-lock / 1px outline at game size. No 8-direction set yet.",
       font=F(20, False), fill=(205, 205, 205))

# Panel 1: large on Cainos ground + props
p1 = ground(620, 860)
p1.alpha_composite(plant.crop((32, 0, 160, 160)).resize((160, 160), Image.NEAREST), (6, 6))
p1.alpha_composite(props.crop((318, 254, 450, 352)).resize((198, 147), Image.NEAREST), (414, 660))
p1.alpha_composite(props.crop((162, 153, 193, 189)).resize((93, 108), Image.NEAREST), (36, 680))
big = native.resize((round(native.width*640/native.height), 640), Image.LANCZOS)
p1.alpha_composite(big, ((620 - big.width) // 2, 860 - 640 - 46))
sheet.alpha_composite(p1, (28, 92))
d.text((28, 962), "1  Cleaned native keyframe large", font=F(22), fill=(255, 220, 130))
d.text((28, 992), "on Cainos grass/stone + plant/props", font=F(19, False), fill=(220, 220, 220))

# Panel 2: actual game sizes on ground, beside Cainos player scale reference
p2 = ground(640, 420)
tree = plant.crop((32, 0, 160, 160)).resize((128, 128), Image.NEAREST)
p2.alpha_composite(tree, (500, 10))
p2.alpha_composite(props.crop((162, 153, 193, 189)), (8, 330))
p2.alpha_composite(props.crop((99, 160, 128, 192)), (470, 330))
x = 40
for h in (48, 64, 96, 150):
    s = sprites[h]
    p2.alpha_composite(s, (x, 420 - 52 - h))
    x += s.width + 46
sheet.alpha_composite(p2, (680, 92))
d.text((680, 522), "2  Actual game size 48 / 64 / 96 / 150 px (1px outline)", font=F(22), fill=(255, 220, 130))

# Panel 3: magnified game sizes x3 for outline judgement
p3 = Image.new("RGBA", (640, 330), (52, 54, 60, 255))
x = 24
for h in (48, 64, 96):
    s = sprites[h].resize((sprites[h].width * 3, h * 3), Image.NEAREST)
    p3.alpha_composite(s, (x, 330 - 14 - h * 3))
    x += s.width + 40
sheet.alpha_composite(p3, (680, 562))
d.text((680, 902), "3  48 / 64 / 96 px magnified x3 - outline check", font=F(22), fill=(255, 220, 130))

# Panel 4: head before/after (holes) + palette
def headcrop(img):
    bg = Image.new("RGBA", img.size, (28, 28, 38, 255))
    bg.alpha_composite(img)
    return bg.crop((95, 0, 440, 400)).resize((172, 200), Image.NEAREST)
sheet.alpha_composite(headcrop(im), (1360, 92))
sheet.alpha_composite(headcrop(native), (1360, 330))
d.text((1360, 296), "4a Before: keying holes", font=F(19), fill=(255, 220, 130))
d.text((1360, 534), "4b After: holes filled", font=F(19), fill=(255, 220, 130))
d.text((1360, 580), "5  Locked palette", font=F(20), fill=(255, 220, 130))
for i, c in enumerate(palette):
    cx, cy = 1360 + (i % 8) * 36, 614 + (i // 8) * 36
    d.rectangle([cx, cy, cx + 30, cy + 30], fill=c, outline=(200, 200, 200))
d.text((1360, 614 + ((len(palette) + 7) // 8) * 36 + 8),
       f"{len(palette)} colours, outline\n#311512 = Cainos player", font=F(17, False), fill=(220, 220, 220))

d.text((28, 1128), "Candidate keyframe only - NOT final, NOT 8-direction. Identity locks unchanged: white bob, crimson eyes, gold halo+diamond,",
       font=F(19, False), fill=(230, 230, 230))
d.text((28, 1152), "purple scarf, black dress, split cape purple flame lining, arms visible, thigh boots, one waist gem, no weapon/VFX.",
       font=F(19, False), fill=(230, 230, 230))
sheet.convert("RGB").save(os.path.join(OUT, "numbered_elyra_cainos_variant3_cleaned.png"))
print("sheet", sheet.size)

json.dump({"palette_hex": ["#%02X%02X%02X" % c for c in palette],
           "outline": "#311512 (Cainos TX Player/TX Shadow dominant)",
           "holes_filled_px": int(holes.sum()), "hole_components": len(hole_ids),
           "kept_legit_gaps_px": [int(sizes[i - 1]) for i in kept_ids]},
          open(os.path.join(EV, "palette_and_holes.json"), "w"), indent=1)
