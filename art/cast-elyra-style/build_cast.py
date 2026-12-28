#!/usr/bin/env python3
"""Restyle rest-of-cast to Elyra (style master) family. Elyra files untouched.
Slice regen sheets by connected components -> pixfix chroma-key -> despill/choke
(binary alpha, fringe 0) -> Elyra grade (contrast/saturation/sharpen + dark
selout edge) -> place at Elyra scale anchor in original canvas -> normal
(spritefusion) + emissive -> sync project + ch1-assets source duplicate.
Candidate, not final; independent QC owed."""
import json, os, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
from scipy import ndimage

ROOT = os.path.expanduser("~/workspace")
OUT = f"{ROOT}/your_files/cast-elyra-style"
GEN = f"{OUT}/gen"
PROJ = f"{ROOT}/Eclipsia-Godot/assets/world/west"
SRC = f"{ROOT}/your_files/ch1-assets/cast_enemies_vfx_ui"
PIXFIX = f"{ROOT}/tools/bin/pixfix"
NORMALS = f"{ROOT}/tools/bin/spritefusion-sprite-normals"
os.makedirs(f"{OUT}/cut", exist_ok=True)
os.makedirs(f"{OUT}/proof", exist_ok=True)

# name -> (sheet, key, target_height, project_subdir, file_stem)
S1 = "media-generation-create-one-sprite-lineup-sheet-0-4081ef96-9fcf-46a4-bce5-1a423eeb28c9.webp"
S2 = "media-generation-create-one-sprite-lineup-sheet-0-8c714cf5-5f94-4fe6-ae8a-ec2a1ec4ceac.webp"
S3 = "media-generation-create-one-sprite-lineup-sheet-0-8aac585d-4e65-4201-86bb-05d35a646ba4.webp"
S4 = "media-generation-create-one-sprite-lineup-sheet-0-dc606bb9-829d-47ab-826f-1ff9e4462d72.webp"
# Elyra master bbox height = 560 in 512x640. Adults ~Elyra, Nia 88%, child 62%.
JOBS = [
    ("nia",            S1, "FF00FF", 495, "cast",    "char_nia"),
    ("maren",          S1, "FF00FF", 575, "cast",    "char_maren"),   # incl staff above head
    ("alba",           S1, "FF00FF", 545, "cast",    "char_alba"),
    ("millow_repairer",S1, "FF00FF", 535, "cast",    "char_millow_repairer"),
    ("ford_trader",    S2, "FF00FF", 545, "cast",    "char_ford_trader"),
    ("villager_woman", S2, "FF00FF", 540, "cast",    "char_villager_woman"),
    ("villager_man",   S2, "FF00FF", 555, "cast",    "char_villager_man"),
    ("villager_child", S2, "FF00FF", 350, "cast",    "char_villager_child"),
    ("bruiser",        S3, "00FF00", 544, "enemies", "enemy_bruiser"),
    ("caster",         S3, "00FF00", 540, "enemies", "enemy_caster"),
    ("remnant_soldier",S3, "00FF00", 560, "enemies", "enemy_remnant_soldier"),
    ("rusher",         S3, "00FF00", 470, "enemies", "enemy_rusher"),
    ("shield_remnant", S4, "00FF00", 560, "enemies", "enemy_shield_remnant"),
    ("swarm_husk",     S4, "00FF00", 380, "enemies", "enemy_swarm_husk"),
    ("boss",           S4, "00FF00", 640, "enemies", "boss_corrupted_remnant"),
]
SHEET_ORDER = {S1: ["nia","maren","alba","millow_repairer"],
               S2: ["ford_trader","villager_woman","villager_man","villager_child"],
               S3: ["bruiser","caster","remnant_soldier","rusher"],
               S4: ["shield_remnant","swarm_husk","boss"]}

def key_mask(rgb, key):
    r, g, b = rgb[:,:,0].astype(int), rgb[:,:,1].astype(int), rgb[:,:,2].astype(int)
    if key == "FF00FF":
        return (r > 170) & (b > 130) & (g < 130)
    return (g > 110) & (r < 130) & (b < 130)

def fringe_count(rgba, key):
    a = rgba[:,:,3] > 0
    r, g, b = rgba[:,:,0].astype(int), rgba[:,:,1].astype(int), rgba[:,:,2].astype(int)
    if key == "FF00FF":
        bad = a & (r > 150) & (b > 150) & (g < 110) & (np.abs(r-b) < 90)
    else:
        bad = a & (g > 140) & (r < 110) & (b < 110)
    return int(bad.sum())

def isolate(sheet_path, key, names):
    """Return {name: RGB image on pure key bg, cropped} via components."""
    im = Image.open(sheet_path).convert("RGB")
    rgb = np.array(im)
    fg = ~key_mask(rgb, key)
    fg = ndimage.binary_opening(fg, structure=np.ones((3,3)))
    lab, n = ndimage.label(fg)
    sizes = ndimage.sum(fg, lab, range(1, n+1))
    # main components: largest len(names) by size, sorted by centroid x
    order = np.argsort(sizes)[::-1]
    mains = []
    for idx in order:
        if sizes[idx] < 3000:
            break
        ys, xs = np.where(lab == idx+1)
        mains.append((idx+1, xs.mean(), sizes[idx]))
        if len(mains) == len(names):
            break
    assert len(mains) == len(names), f"{sheet_path}: mains={mains}"
    mains.sort(key=lambda m: m[1])
    centers = [m[1] for m in mains]
    # assign every component >=60px to nearest main centre (caster shards etc.)
    keep = {name: np.zeros(fg.shape, bool) for name in names}
    for idx in range(1, n+1):
        if sizes[idx-1] < 60:
            continue
        ys, xs = np.where(lab == idx)
        j = int(np.argmin([abs(xs.mean()-c) for c in centers]))
        keep[names[j]] |= (lab == idx)
    key_rgb = (255,0,255) if key == "FF00FF" else (0,255,0)
    out = {}
    for name in names:
        m = keep[name]
        canvas = np.tile(np.array(key_rgb, np.uint8), (rgb.shape[0], rgb.shape[1], 1))
        canvas[m] = rgb[m]
        ys, xs = np.where(m)
        pad = 12
        x0, x1 = max(0,xs.min()-pad), min(rgb.shape[1], xs.max()+pad)
        y0, y1 = max(0,ys.min()-pad), min(rgb.shape[0], ys.max()+pad)
        out[name] = Image.fromarray(canvas[y0:y1, x0:x1])
    return out

def pixfix_cut(img, key, name):
    raw = f"{OUT}/cut/{name}_key.png"; cut = f"{OUT}/cut/{name}_pixfix.png"
    img.save(raw)
    r = subprocess.run([PIXFIX, "--no-config", "process", raw, cut,
                        "--chroma-key", key, "--chroma-tolerance", "0.25",
                        "--no-quantize", "--grid-size", "2", "--overwrite"],
                       capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(cut):
        print(f"pixfix failed {name}: {r.stdout[-500:]} {r.stderr[-500:]}", file=sys.stderr)
        return img.convert("RGBA")
    return Image.open(cut).convert("RGBA")

def despill_choke(im, key):
    """Binary alpha; choke 1px; despill key tint in edge band; fringe -> 0."""
    a = np.array(im).astype(int)
    alpha = a[:,:,3] > 127
    # remove remaining key-coloured pixels entirely (enclosed holes too)
    r, g, b = a[:,:,0], a[:,:,1], a[:,:,2]
    if key == "FF00FF":
        keyish = (r > 140) & (b > 140) & (g < 130)
    else:
        keyish = (g > 130) & (r < 130) & (b < 130)
    alpha &= ~keyish
    # drop specks
    lab, n = ndimage.label(alpha)
    if n:
        sizes = ndimage.sum(alpha, lab, range(1, n+1))
        alpha = np.isin(lab, [i+1 for i, s in enumerate(sizes) if s >= 40])
    # choke: erode 1px only where edge pixel carries key tint
    eroded = ndimage.binary_erosion(alpha)
    edge = alpha & ~eroded
    if key == "FF00FF":
        tint = (r - g > 45) & (b - g > 45)
    else:
        tint = (g - r > 45) & (g - b > 45)
    alpha = alpha & ~(edge & tint)
    # despill remaining edge band (2px): unmix key channel dominance
    band = alpha & ~ndimage.binary_erosion(alpha, iterations=2)
    if key == "FF00FF":
        lim = np.minimum(r, b)
        fix = band & (g < lim - 30)
        a[fix, 0] = np.maximum(g[fix] + 30, 0)
        a[fix, 2] = np.maximum(g[fix] + 30, 0)
    else:
        lim = np.maximum(r, b)
        fix = band & (g > lim + 30)
        a[fix, 1] = lim[fix] + 30
    a[:,:,3] = np.where(alpha, 255, 0)
    a[~alpha, :3] = 0
    return Image.fromarray(a.astype(np.uint8), "RGBA")

def grade(im):
    """Elyra-family grade: contrast/saturation/sharpen + dark selout edge."""
    rgb = im.convert("RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.07)
    rgb = ImageEnhance.Color(rgb).enhance(1.06)
    rgb = ImageEnhance.Sharpness(rgb).enhance(1.35)
    a = np.array(im)[:,:,3]
    out = np.dstack([np.array(rgb), a]).astype(int)
    alpha = a > 0
    edge = alpha & ~ndimage.binary_erosion(alpha, iterations=2)
    out[edge, :3] = (out[edge, :3] * 0.45).astype(int)  # selout toward Elyra dark outline
    out[~alpha, :3] = 0
    return Image.fromarray(out.astype(np.uint8), "RGBA")

def emissive(im, enemy):
    a = np.array(im).astype(int)
    r, g, b = a[:,:,0], a[:,:,1], a[:,:,2]
    violet = (b > 90) & (r > 50) & (g < b - 35) & (b >= r)
    gold = (r > 150) & (g > 95) & (b < 90)
    red = (r > 140) & (g < 80) & (b < 80)
    glow = violet | (gold & enemy) | (red & enemy)
    if not enemy:
        glow = violet & (b > 130)  # cast: only true glow, not cloth
    out = np.zeros_like(a)
    out[glow, :3] = a[glow, :3]
    out[:,:,3] = a[:,:,3]
    return Image.fromarray(out.astype(np.uint8), "RGBA")

def main():
    results = {}
    isolated = {}
    for sheet, names in SHEET_ORDER.items():
        key = "FF00FF" if sheet in (S1, S2) else "00FF00"
        isolated.update(isolate(f"{GEN}/{sheet}", key, names))
    # Nia pointed-ear fix: paint ear zone with hair (identity: human girl)
    nia = isolated["nia"]
    d = ImageDraw.Draw(nia)
    # ear sits right of face; coords relative to crop found by inspection of sheet
    # crop origin approx x=34,y=~230 in sheet; ear sheet (240..308, 325..365)
    # recompute: find skin-coloured pointed region is fragile; use relative box
    w, h = nia.size
    ex0, ey0 = int(w*0.44), int(h*0.115)
    ex1, ey1 = int(w*0.60), int(h*0.175)
    for yy in range(ey0, ey1):
        for xx in range(ex0, ex1):
            px = nia.getpixel((xx, yy))
            if px[0] > 170 and px[1] > 110 and px[2] < 170 and px[0] > px[2] + 40:
                shade = 70 + ((xx*7 + yy*13) % 45)
                nia.putpixel((xx, yy), (shade+35, shade-5, shade-35))
    for name, sheet, key, target_h, sub, stem in JOBS:
        orig_path = f"{PROJ}/{sub}/{stem}.png"
        orig = Image.open(orig_path)
        ob = orig.getchannel("A").getbbox()
        cut = despill_choke(pixfix_cut(isolated[name], key, name), key)
        bbox = cut.getchannel("A").getbbox()
        cut = cut.crop(bbox)
        scale = target_h / cut.height
        # never exceed canvas width-16
        scale = min(scale, (orig.width - 16) / cut.width, (orig.height - 8) / cut.height)
        new = cut.resize((max(1, round(cut.width*scale)), max(1, round(cut.height*scale))),
                         Image.LANCZOS)
        # re-binarize alpha after resize + final fringe kill
        arr = np.array(new)
        arr[:,:,3] = np.where(arr[:,:,3] > 127, 255, 0)
        new = despill_choke(Image.fromarray(arr, "RGBA"), key)
        new = grade(new)
        canvas = Image.new("RGBA", orig.size, (0,0,0,0))
        cx = (ob[0] + ob[2]) // 2
        x = min(max(0, cx - new.width//2), orig.width - new.width)
        y = ob[3] - new.height
        canvas.paste(new, (x, y), new)
        enemy = sub == "enemies"
        em = emissive(canvas, enemy)
        # write project + source duplicate (same stem layout)
        for base in (f"{PROJ}/{sub}", f"{SRC}/{sub}"):
            os.makedirs(base, exist_ok=True)
            canvas.save(f"{base}/{stem}.png")
            em.save(f"{base}/{stem}_emissive.png")
        # normal via spritefusion (writes <stem>_n.png)
        tmp = f"{OUT}/cut/{stem}.png"; canvas.save(tmp)
        r = subprocess.run([NORMALS, tmp, "--output-dir", f"{OUT}/cut", "--force"],
                           capture_output=True, text=True)
        npath = f"{OUT}/cut/{stem}_n.png"
        if r.returncode == 0 and os.path.exists(npath):
            nim = Image.open(npath).convert("RGBA")
            if nim.size != canvas.size:
                nim = nim.resize(canvas.size, Image.NEAREST)
            # mask normal to sprite alpha
            na = np.array(nim); na[:,:,3] = np.array(canvas)[:,:,3]
            nim = Image.fromarray(na, "RGBA")
        else:
            print(f"normals failed {name}: {r.stderr[-300:]}", file=sys.stderr)
            nim = Image.new("RGBA", canvas.size, (128,128,255,0))
        for base in (f"{PROJ}/{sub}", f"{SRC}/{sub}"):
            nim.save(f"{base}/{stem}_normal.png")
        rgba = np.array(canvas)
        results[name] = {
            "file": f"{sub}/{stem}.png", "canvas": list(orig.size),
            "bbox_h": int(new.height), "bbox_w": int(new.width),
            "target_h": target_h, "key": key,
            "fringe_px": fringe_count(rgba, key),
            "semi_alpha_px": int(((rgba[:,:,3] > 0) & (rgba[:,:,3] < 255)).sum()),
            "colors": int(len(np.unique(rgba[rgba[:,:,3]>0].reshape(-1,4), axis=0))),
        }
        print(name, results[name])
    # boss phases: same grade+selout on existing phase art (damage states kept)
    for stem in ("boss_corrupted_remnant_phase33", "boss_corrupted_remnant_phase66"):
        p = f"{PROJ}/enemies/{stem}.png"
        im = grade(despill_choke(Image.open(p).convert("RGBA"), "00FF00"))
        em = emissive(im, True)
        for base in (f"{PROJ}/enemies", f"{SRC}/enemies"):
            if os.path.isdir(base):
                im.save(f"{base}/{stem}.png"); em.save(f"{base}/{stem}_emissive.png")
        tmp = f"{OUT}/cut/{stem}.png"; im.save(tmp)
        subprocess.run([NORMALS, tmp, "--output-dir", f"{OUT}/cut", "--force"],
                       capture_output=True, text=True)
        npath = f"{OUT}/cut/{stem}_n.png"
        if os.path.exists(npath):
            nim = Image.open(npath).convert("RGBA")
            na = np.array(nim); na[:,:,3] = np.array(im)[:,:,3]
            for base in (f"{PROJ}/enemies", f"{SRC}/enemies"):
                if os.path.isdir(base):
                    Image.fromarray(na, "RGBA").save(f"{base}/{stem}_normal.png")
        rgba = np.array(im)
        results[stem] = {"file": f"enemies/{stem}.png", "graded_existing": True,
                         "fringe_px": fringe_count(rgba, "00FF00"),
                         "semi_alpha_px": int(((rgba[:,:,3]>0)&(rgba[:,:,3]<255)).sum())}
        print(stem, results[stem])
    json.dump(results, open(f"{OUT}/manifest.json", "w"), indent=1)
    print("DONE", len(results))

if __name__ == "__main__":
    main()
