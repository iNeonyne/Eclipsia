#!/usr/bin/env python3
"""Eclipsia FIX cycle C: ground palette grade/cluster + 3x3 tiling proof,
alpha exemption docs, workshop_e (and same-class _e) alpha sync,
vegetation candidate status, output hashes, source-prompt backfill.
Candidate status only; independent QC promotes to final. No publish.
Idempotent: ground grade guarded by manifest fix_cycle_c.grade_applied.
"""
import json, hashlib, os, shutil, glob
import numpy as np
from PIL import Image, ImageDraw

CH1 = os.path.expanduser("~/workspace/your_files/ch1-assets")
GAME = os.path.expanduser("~/workspace/Eclipsia-Godot")
GROUND = os.path.join(CH1, "ground")
GAME_GROUND = os.path.join(GAME, "assets/world/west/ground")
summary = {}

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def load(p):
    return json.load(open(p))

def dump(d, p):
    json.dump(d, open(p, "w"), indent=1)
    open(p, "a").write("\n")

# ---------------- ground grade ----------------
def grade_rgb(rgb):
    """Family-clustered palette grade, pixelwise (seam-safe across
    transitions): hue-family saturation factors (green/cyan/purple cut
    hardest, warm stone mild), soft saturation cap, shadow lift,
    HSV posterize + RGB step. Applied after 2x2 cluster."""
    a = rgb.astype(float) / 255.0
    mx = a.max(2); mn = a.min(2); d = mx - mn
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    hue = np.zeros_like(mx); m = d > 1e-9
    idx = (mx == r) & m; hue[idx] = ((g - b)[idx] / d[idx]) % 6
    idx = (mx == g) & m; hue[idx] = (b - r)[idx] / d[idx] + 2
    idx = (mx == b) & m; hue[idx] = (r - g)[idx] / d[idx] + 4
    hue /= 6.0
    sat = np.where(mx == 0, 0, d / np.maximum(mx, 1e-9))
    def bump(c, w):
        dd = np.minimum(np.abs(hue - c), 1 - np.abs(hue - c))
        return np.exp(-(dd / w) ** 2)
    factor = (0.82 - 0.27 * bump(0.33, 0.09) - 0.22 * bump(0.52, 0.07)
              - 0.20 * bump(0.78, 0.09) - 0.08 * bump(0.08, 0.07))
    sat2 = 0.62 * np.tanh(sat * factor / 0.62)
    val = np.clip(mx * 0.96 + 0.03 * (1 - mx), 0, 1)
    sat2 = np.round(sat2 * 14) / 14
    val = np.round(val * 28) / 28
    h6 = hue * 6; i = np.floor(h6).astype(int) % 6; f = h6 - np.floor(h6)
    p = val * (1 - sat2); q = val * (1 - f * sat2); t = val * (1 - (1 - f) * sat2)
    out = np.zeros_like(a)
    for c, v in zip([i == k for k in range(6)],
                    [(val, t, p), (q, val, p), (p, val, t),
                     (p, q, val), (t, p, val), (val, p, q)]):
        for ch in range(3):
            out[:, :, ch] = np.where(c, v[ch], out[:, :, ch])
    out = np.round(out * 255 / 6) * 6
    return np.clip(out, 0, 255).astype(np.uint8)

def cluster_grade(im_rgb):
    small = im_rgb.resize((im_rgb.width // 2, im_rgb.height // 2), Image.BOX)
    clustered = small.resize(im_rgb.size, Image.NEAREST)  # 2x2 pixel clusters
    return Image.fromarray(grade_rgb(np.asarray(clustered)))

def wrap_blur(a, sigma):
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.fftfreq(a.shape[1])[None, :]
    k = np.exp(-2 * (np.pi ** 2) * (sigma ** 2) * (fx ** 2 + fy ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * k))

def normal_map(im_rgb, alpha, strength=2.2):
    a = np.asarray(im_rgb).astype(np.float64)
    hgt = wrap_blur(a @ np.array([0.299, 0.587, 0.114]), 1.2) / 255.0
    gx = (np.roll(hgt, -1, 1) - np.roll(hgt, 1, 1)) * strength
    gy = (np.roll(hgt, -1, 0) - np.roll(hgt, 1, 0)) * strength
    nz = np.ones_like(gx); norm = np.sqrt(gx ** 2 + gy ** 2 + nz ** 2)
    n = np.stack([-gx / norm, gy / norm, nz / norm], -1)
    out = Image.fromarray(((n * 0.5 + 0.5) * 255).astype(np.uint8), "RGB").convert("RGBA")
    out.putalpha(alpha); return out

def emissive_map(im_rgb, name, alpha):
    a = np.asarray(im_rgb).astype(np.float64)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    if "corruption" in name:
        mm = np.clip((b - g - 18) / 90, 0, 1) * np.clip((b - 55) / 120, 0, 1)
        e = a * mm[:, :, None] * 0.9
    elif "sanctuary" in name:
        mm = np.clip((r - b - 35) / 90, 0, 1) * np.clip((r - 100) / 120, 0, 1)
        e = a * mm[:, :, None] * 0.7
    elif "stream" in name or "ford" in name:
        mm = np.clip((b - r - 18) / 100, 0, 1) * np.clip((b - 75) / 130, 0, 1)
        e = a * mm[:, :, None] * 0.3
    else:
        lum = a.mean(2); mm = np.clip((lum - 205) / 60, 0, 1)
        e = a * mm[:, :, None] * 0.10
    e = np.round(np.clip(e, 0, 255) / 4) * 4
    out = Image.fromarray(np.clip(e, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    out.putalpha(alpha)
    return out, round(float(np.clip(e, 0, 255).mean()), 3)

def wrap_blend(a, axis_x, axis_y, band_x=24, band_y=12):
    a = a.copy()
    if axis_x:
        for i in range(band_x):
            al = 0.5 * (1 - i / band_x)
            left = a[:, i].copy(); right = a[:, -1 - i].copy()
            a[:, i] = (1 - al) * left + al * right
            a[:, -1 - i] = (1 - al) * right + al * left
    if axis_y:
        for i in range(band_y):
            al = 0.5 * (1 - i / band_y)
            top = a[i].copy(); bot = a[-1 - i].copy()
            a[i] = (1 - al) * top + al * bot
            a[-1 - i] = (1 - al) * bot + al * top
    return a

def seam_scores(im_rgb):
    a = np.asarray(im_rgb).astype(np.float64)
    sx = np.abs(a[:, 0] - a[:, -1]).mean(); sy = np.abs(a[0] - a[-1]).mean()
    ix = np.abs(np.diff(a, axis=1)).mean(); iy = np.abs(np.diff(a, axis=0)).mean()
    return dict(seam_x=round(float(sx), 2), seam_y=round(float(sy), 2),
                interior_x=round(float(ix), 2), interior_y=round(float(iy), 2),
                ratio_x=round(float(sx / max(ix, 0.01)), 2),
                ratio_y=round(float(sy / max(iy, 0.01)), 2),
                pass_x=bool(sx <= max(14, 2.0 * ix)),
                pass_y=bool(sy <= max(14, 2.0 * iy)))

def colour_stats(im_rgba):
    a = np.asarray(im_rgba); opaque = a[:, :, 3] > 0
    rgb = a[:, :, :3][opaque].astype(float) / 255
    mx = rgb.max(1); mn = rgb.min(1)
    sat = np.where(mx == 0, 0, (mx - mn) / np.maximum(mx, 1e-9))
    return dict(unique_colours_opaque=int(len(np.unique(
                    a[:, :, :3][opaque].reshape(-1, 3), axis=0))),
                saturation_mean=round(float(sat.mean()), 3),
                saturation_p90=round(float(np.percentile(sat, 90)), 3))

GROUND_PROMPT = ("high-detail clustered pixel-art ground texture atlas sheet "
                 "(3x2 cells), neutral midday upper-left light (not sunset), "
                 "blue-green shade lower-right, original colours (palette "
                 "guide only), seamless material field, no objects/text")

def fix_ground():
    mp = os.path.join(GROUND, "manifest_ground.json")
    man = load(mp)
    already = bool(man.get("fix_cycle_c", {}).get("grade_applied"))
    files = man["files"]
    # diffuse source for normal/emissive regen
    def diffuse_of(fn):
        for suf in ("_worn_n.png", "_worn_e.png"):
            if fn.endswith(suf):
                return fn[:-len(suf)] + "_worn.png"
        for suf in ("_n.png", "_e.png"):
            if fn.endswith(suf):
                return fn[:-len(suf)] + ".png"
        return fn
    graded = {}  # diffuse filename -> graded RGB image
    blend_done = bool(man.get("fix_cycle_c", {}).get("seam_blend_applied"))
    if already and not blend_done:
        # seam heal pass on already-graded diffuse (2x2 cluster halved the
        # interior-diff denominator; wrap-blend edges so seam truly passes)
        for row in files:
            if row["role"] in ("normal", "emissive", "normal_worn", "emissive_worn"):
                continue
            im = Image.open(os.path.join(GROUND, row["file"])).convert("RGBA")
            rgb = np.asarray(im.convert("RGB")).astype(float)
            if row["kind"] == "field":
                rgb = wrap_blend(rgb, axis_x=True, axis_y=True)
            elif row["kind"] == "transition" and "corner" not in row["file"]:
                rgb = wrap_blend(rgb, axis_x=False, axis_y=True)
            g = Image.fromarray(np.clip(np.round(rgb / 6) * 6, 0, 255).astype(np.uint8))
            g = g.resize((256, 128), Image.BOX).resize((512, 256), Image.NEAREST)
            g = Image.fromarray(np.clip(np.round(np.asarray(g).astype(float) / 6) * 6, 0, 255).astype(np.uint8))
            graded[row["file"]] = g
            out = g.convert("RGBA"); out.putalpha(im.split()[3])
            out.save(os.path.join(GROUND, row["file"]), compress_level=6)
        for row in files:
            if row["role"] not in ("normal", "emissive", "normal_worn", "emissive_worn"):
                continue
            src = diffuse_of(row["file"])
            alpha = Image.open(os.path.join(GROUND, row["file"])).convert("RGBA").split()[3]
            if "normal" in row["role"]:
                out = normal_map(graded[src], alpha)
            else:
                out, emean = emissive_map(graded[src], row["file"], alpha)
                row["emissive_mean"] = emean
            out.save(os.path.join(GROUND, row["file"]), compress_level=6)
    if not already:
        for row in files:
            if row["role"] in ("normal", "emissive", "normal_worn", "emissive_worn"):
                continue
            im = Image.open(os.path.join(GROUND, row["file"])).convert("RGBA")
            g = cluster_grade(im.convert("RGB"))
            graded[row["file"]] = g
            out = g.convert("RGBA"); out.putalpha(im.split()[3])
            out.save(os.path.join(GROUND, row["file"]), compress_level=6)
        for row in files:
            if row["role"] not in ("normal", "emissive", "normal_worn", "emissive_worn"):
                continue
            src = diffuse_of(row["file"])
            base_rgb = graded[src]
            alpha = Image.open(os.path.join(GROUND, row["file"])).convert("RGBA").split()[3]
            if "normal" in row["role"]:
                out = normal_map(base_rgb, alpha)
            else:
                out, emean = emissive_map(base_rgb, row["file"], alpha)
                row["emissive_mean"] = emean
            out.save(os.path.join(GROUND, row["file"]), compress_level=6)
    # refresh manifest rows: full hash, seam, colour, status, prompt, game copy
    os.makedirs(GAME_GROUND, exist_ok=True)
    field_pass = field_total = 0
    for row in files:
        p = os.path.join(GROUND, row["file"])
        im = Image.open(p).convert("RGBA")
        row["sha256"] = sha(p)
        row["size"] = list(im.size)
        # seam from the diffuse texture (full RGB under diamond alpha)
        src = diffuse_of(row["file"])
        dim = Image.open(os.path.join(GROUND, src)).convert("RGB")
        row["seam"] = seam_scores(dim)
        if row["kind"] == "feature":
            row["tileable_both_axes"] = False
            row["status"] = "candidate_feature"
            row["tiling_note"] = "feature tile, do not field-tile (arena/apron/centre-strip)"
        elif row["kind"] == "transition":
            row["tileable_both_axes"] = False
            row["status"] = "candidate"
            row["tiling_note"] = ("transition: tiles along boundary axis only "
                                  "(seam_y pass); seam_x crosses materials by design")
        else:
            row["tileable_both_axes"] = bool(row["seam"]["pass_x"] and row["seam"]["pass_y"])
            row["status"] = "candidate" if row["tileable_both_axes"] else "demoted_material_sample"
        if row["role"] in ("diamond_tile", "diamond_worn", "diamond_feature"):
            row["colour"] = colour_stats(im)
            if row["kind"] == "field" and row["role"] == "diamond_tile":
                field_total += 1
                field_pass += int(row["tileable_both_axes"])
        mat = row["file"].replace("west_ground_", "").replace(".png", "")
        row["source_prompt"] = f"{GROUND_PROMPT}; material: {mat} ({row.get('asset_id','transition')})"
        row["source_prompt_provenance"] = ("backfilled_from_REPORT_GROUND.md consistent-prompt "
                                           "summary; verbatim prompt not in raw json")
        shutil.copy2(p, os.path.join(GAME_GROUND, row["file"]))
        row["game_copy"] = "assets/world/west/ground/" + row["file"]
    man["colour"] = ("FIX cycle C family-clustered grade: hue-family saturation "
                     "factors (green x~0.55, cyan x~0.60, purple x~0.62, warm "
                     "x~0.74-0.82), soft sat cap 0.62, HSV posterize, RGB step 6, "
                     "2x2 pixel clusters; original hues preserved")
    man["copied_to_game"] = len(files)
    man["skipped_duplicates"] = 0
    man["fix_cycle_c"] = dict(
        grade_applied=True, seam_blend_applied=True,
        grade="2x2 BOX cluster + family saturation grade + posterize (fix_cycle_c.py)",
        field_tiles_pass=f"{field_pass}/{field_total}",
        tiling_proof=["tiled_proof_3x3.png", "tiled_proof_3x3_edge.png",
                      "tiled_proof_diamond_iso.png"],
        notes="normals/emissive regenerated from graded diffuse; alpha unchanged; "
              "all 339 files copied to game (4 formerly hash-skipped emissives restored)")
    dump(man, mp)
    summary["ground"] = dict(already_graded=already, files=len(files),
                             field_pass=f"{field_pass}/{field_total}")
    make_proofs(man)
    make_contact(man)

def label(draw, xy, text):
    draw.rectangle([xy[0], xy[1], xy[0] + 8 + len(text) * 7, xy[1] + 16], fill=(0, 0, 0))
    draw.text((xy[0] + 4, xy[1] + 3), text, fill=(255, 230, 120))

def make_proofs(man):
    rows = man["files"]
    field = [r for r in rows if r["kind"] == "field" and r["role"] == "diamond_tile"]
    worn = [r for r in rows if r["kind"] == "field" and r["role"] == "diamond_worn"]
    cell_w, cell_h = 768, 384 + 20  # 3x3 of half-scale 256x128
    cols = 3
    groups = field + worn
    nrows = (len(groups) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, nrows * cell_h), (18, 18, 22))
    d = ImageDraw.Draw(sheet)
    for i, r in enumerate(groups):
        full = r["file"].replace(".png", "_full.png") if r["role"] == "diamond_tile" \
            else r["file"].replace(".png", "_full.png")
        im = Image.open(os.path.join(GROUND, full)).convert("RGB").resize((256, 128), Image.NEAREST)
        x0, y0 = (i % cols) * cell_w, (i // cols) * cell_h + 20
        for ty in range(3):
            for tx in range(3):
                sheet.paste(im, (x0 + tx * 256, y0 + ty * 128))
        s = r["seam"]
        label(d, (x0, y0 - 20), f"{r.get('asset_id','')} {r['file']} 3x3 seam_x={s['seam_x']} "
                                f"seam_y={s['seam_y']} pass={r['tileable_both_axes']}")
    sheet.save(os.path.join(GROUND, "tiled_proof_3x3.png"), compress_level=6)
    # edge/feature proof: transitions stacked 3x along boundary (y), features single
    trans = [r for r in rows if r["kind"] == "transition" and r["role"] == "diamond_tile"]
    feat = [r for r in rows if r["kind"] == "feature" and r["role"] in ("diamond_tile", "diamond_feature")]
    items = trans + feat
    cw, ch = 512, 256 * 3 // 2 + 20
    cols2 = 4; nrows2 = (len(items) + cols2 - 1) // cols2
    sheet2 = Image.new("RGB", (cols2 * cw, nrows2 * ch), (18, 18, 22))
    d2 = ImageDraw.Draw(sheet2)
    for i, r in enumerate(items):
        full_name = r["file"].replace(".png", "_full.png")
        src = full_name if os.path.exists(os.path.join(GROUND, full_name)) else r["file"]
        im = Image.open(os.path.join(GROUND, src)).convert("RGB").resize((256, 128), Image.NEAREST)
        x0, y0 = (i % cols2) * cw, (i // cols2) * ch + 20
        reps = 3 if r["kind"] == "transition" else 1
        for ty in range(reps):
            for tx in range(2):
                sheet2.paste(im, (x0 + tx * 256, y0 + ty * 128))
        s = r["seam"]
        label(d2, (x0, y0 - 20), f"{r['file']} {r['kind']} seam_x={s['seam_x']} seam_y={s['seam_y']}")
    sheet2.save(os.path.join(GROUND, "tiled_proof_3x3_edge.png"), compress_level=6)
    # diamond iso proof for cliff/boss/grass_edge/grass/plaza/corruption
    names = ["west_ground_cliff", "west_ground_boss_floor", "west_ground_grass_edge",
             "west_ground_grass", "west_ground_plaza", "west_ground_corruption"]
    W, H = 512, 256
    sheet3 = Image.new("RGB", (3 * (W * 2 + W // 2), 2 * (H * 2 + 20)), (18, 18, 22))
    d3 = ImageDraw.Draw(sheet3)
    for i, n in enumerate(names):
        im = Image.open(os.path.join(GROUND, n + ".png")).convert("RGBA")
        x0, y0 = (i % 3) * (W * 2 + W // 2), (i // 3) * (H * 2 + 20)
        for row_i in range(3):
            for col_i in range(2):
                x = x0 + col_i * W + (W // 2 if row_i % 2 else 0)
                y = y0 + 20 + row_i * (H // 2)
                sheet3.paste(im, (x, y), im)
        label(d3, (x0, y0), n + " diamond iso")
    sheet3.save(os.path.join(GROUND, "tiled_proof_diamond_iso.png"), compress_level=6)

def make_contact(man):
    rows = [r for r in man["files"] if r["role"] == "diamond_tile"]
    cols = 4; cw, ch = 512, 256 + 20
    nrows = (len(rows) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw, nrows * ch), (18, 18, 22))
    d = ImageDraw.Draw(sheet)
    for i, r in enumerate(rows):
        im = Image.open(os.path.join(GROUND, r["file"])).convert("RGBA")
        x0, y0 = (i % cols) * cw, (i // cols) * ch + 20
        sheet.paste(im, (x0, y0), im)
        label(d, (x0, y0 - 20), f"{r.get('asset_id','')} {r['file']} {r['kind']}")
    sheet.save(os.path.join(GROUND, "contact_sheet_ground.png"), compress_level=6)

# ---------------- emissive alpha sync (workshop_e + same class) ----------------
def fix_emissive_alpha():
    fixed = []
    roots = [os.path.join(CH1, "batch10"), os.path.join(CH1, "buildings"),
             os.path.join(CH1, "props"), os.path.join(CH1, "vegetation"),
             os.path.join(GAME, "assets/world/west/buildings"),
             os.path.join(GAME, "assets/world/west/props"),
             os.path.join(GAME, "assets/world/west/vegetation")]
    for root in roots:
        if not os.path.isdir(root):
            continue
        for p in sorted(glob.glob(os.path.join(root, "*_e.png"))):
            base = p[:-6] + ".png"
            if not os.path.exists(base):
                continue
            e = Image.open(p).convert("RGBA"); b = Image.open(base).convert("RGBA")
            if e.size != b.size:
                continue
            ea = np.asarray(e)[:, :, 3]; ba = np.asarray(b)[:, :, 3]
            if (ea != ba).any():
                arr = np.asarray(e).copy()
                arr[:, :, 3] = ba
                arr[ba == 0, :3] = 0  # RGB black where transparent
                Image.fromarray(arr).save(p, compress_level=6)
                fixed.append(os.path.relpath(p, os.path.expanduser("~/workspace")))
    summary["emissive_alpha_fixed"] = fixed

# ---------------- hashes / status / prompts / alpha exemption ----------------
def nonbinary_px(p):
    a = np.asarray(Image.open(p).convert("RGBA"))[:, :, 3]
    return int(((a > 0) & (a < 255)).sum())

def prompt_from(name, description=None, source=None, style=None):
    bits = [description or name.replace("_", " ")]
    if style:
        bits.append(style)
    if source:
        bits.append(f"source: {source}")
    return "; ".join(bits)

PROMPT_PROV = ("backfilled_from_manifest_description/source/style; "
               "verbatim generation prompt not recorded")

def hash_fields(row, folder, file_key="file", normal_keys=("normal", "normal_file"),
                emissive_keys=("emissive", "emissive_file")):
    f = row.get(file_key)
    if f and os.path.exists(os.path.join(folder, f)):
        row["sha256"] = sha(os.path.join(folder, f))
    for k in normal_keys:
        if row.get(k) and os.path.exists(os.path.join(folder, row[k])):
            row["normal_sha256"] = sha(os.path.join(folder, row[k]))
    for k in emissive_keys:
        if row.get(k) and os.path.exists(os.path.join(folder, row[k])):
            row["emissive_sha256"] = sha(os.path.join(folder, row[k]))

def fix_props():
    for folder in [os.path.join(CH1, "props"),
                   os.path.join(GAME, "assets/world/west/props")]:
        mp = os.path.join(folder, "manifest.json")
        if not os.path.exists(mp):
            continue
        man = load(mp)
        for row in man["assets"]:
            hash_fields(row, folder)
            row.setdefault("status", "candidate, not final (independent QC pending)")
            row["source_prompt"] = prompt_from(
                row["name"], row.get("description"), row.get("source"),
                "high-detail clustered pixel art, 2:1 dimetric isometric, neutral "
                "midday upper-left, magenta FF00FF key, no ground shadow")
            row["source_prompt_provenance"] = PROMPT_PROV
        man["fix_cycle_c"] = "output sha256 (diffuse/normal/emissive) + source_prompt backfill"
        dump(man, mp)
    summary["props"] = "hashes+prompts"

def fix_batch10():
    folder = os.path.join(CH1, "batch10")
    style = ("high-quality detailed 2:1 dimetric isometric pixel art, neutral "
             "midday upper-left, magenta FF00FF key, no ground/shadow")
    for mp in sorted(glob.glob(os.path.join(folder, "manifest*.json"))):
        man = load(mp)
        assets = man.get("assets", [])
        if isinstance(assets, dict):
            for name, row in assets.items():
                row.setdefault("name", name)
                row["status"] = "candidate, not final (independent QC pending)"
                outs = {}
                for fn in row.get("files", []):
                    if os.path.exists(os.path.join(folder, fn)):
                        outs[fn] = sha(os.path.join(folder, fn))
                row["output_sha256"] = outs
                if row.get("files"):
                    row["sha256"] = outs.get(row["files"][0])
                row["source_prompt"] = prompt_from(name, row.get("description"),
                                                   row.get("source_magenta"), style)
                row["source_prompt_provenance"] = PROMPT_PROV
        else:
            new_assets = []
            for row in assets:
                if isinstance(row, str):  # tree/well names -> expand from sub-manifest
                    sub = load(os.path.join(folder, "manifest_tree_well.json"))
                    entry = dict(sub["assets"][row]); entry["name"] = row
                    row = entry
                hash_fields(row, folder)
                if row.get("files"):
                    row["output_sha256"] = {fn: sha(os.path.join(folder, fn))
                                            for fn in row["files"]
                                            if os.path.exists(os.path.join(folder, fn))}
                    row["sha256"] = row["output_sha256"].get(row["files"][0])
                row.setdefault("status", "candidate, not final (independent QC pending)")
                row["source_prompt"] = prompt_from(
                    row.get("name", "asset"), row.get("description"),
                    row.get("source") or row.get("source_webp") or row.get("source_magenta"),
                    style)
                row["source_prompt_provenance"] = PROMPT_PROV
                new_assets.append(row)
            man["assets"] = new_assets
        man["fix_cycle_c"] = "output sha256 + candidate status + source_prompt backfill; workshop_e alpha synced to diffuse"
        dump(man, mp)
    summary["batch10"] = "hashes+status+prompts"

def fix_buildings():
    folder = os.path.join(CH1, "buildings")
    mp = os.path.join(folder, "manifest.json"); man = load(mp)
    for row in man["assets"]:
        hash_fields(row, folder)
        row["source_prompt"] = prompt_from(
            row["name"], row.get("description"), row.get("source"),
            "high-detail clustered pixel art, 2:1 dimetric, neutral midday "
            "upper-left, magenta FF00FF key, no ground shadow")
        row["source_prompt_provenance"] = PROMPT_PROV
    man["fix_cycle_c"] = "output sha256 refreshed (workshop/cottage/shrine _e alpha sync) + source_prompt backfill"
    dump(man, mp)

def fix_vegetation():
    for folder in [os.path.join(CH1, "vegetation"),
                   os.path.join(GAME, "assets/world/west/vegetation")]:
        mp = os.path.join(folder, "manifest.json")
        if not os.path.exists(mp):
            continue
        man = load(mp)
        man["status"] = "candidate (independent QC pending, makers do not self-QC)"
        for name, row in man["assets"].items():
            row["status"] = "candidate"
            outs = {}
            for fn in row.get("files", []):
                if os.path.exists(os.path.join(folder, fn)):
                    outs[fn] = sha(os.path.join(folder, fn))
            if outs:
                row["output_sha256"] = outs
                row["sha256"] = outs.get(name + ".png", row.get("sha256"))
            row["source_prompt"] = prompt_from(
                name, None, row.get("source_sheet") or row.get("derived"),
                man.get("style"))
            row["source_prompt_provenance"] = PROMPT_PROV
        man["fix_cycle_c"] = "per-asset status=candidate + output_sha256 + source_prompt backfill"
        dump(man, mp)
    summary["vegetation"] = "status candidate per asset"

ALPHA_EXEMPT_VFX = ("soft_alpha_exempt: glow/telegraph gradient is the effect; "
                    "binarising would create hard halos and break telegraph "
                    "fill opacity (drawn=strike readability). FIX cycle C decision.")
ALPHA_EXEMPT_UI = ("soft_alpha_exempt: UI glow/gradient/anti-aliased sheet; "
                   "binarising would create hard halos. FIX cycle C decision.")

def fix_cast():
    folder = os.path.join(CH1, "cast_enemies_vfx_ui")
    mp = os.path.join(folder, "manifest.json"); rows = load(mp)
    for row in rows:
        p = os.path.join(folder, row["file"])
        if os.path.exists(p):
            row["sha256"] = sha(p)
            nb = nonbinary_px(p)
            row["nonbinary_alpha_px"] = nb
            if nb and row["category"] == "vfx":
                row["alpha_policy"] = ALPHA_EXEMPT_VFX
            elif nb and row["category"] == "ui":
                row["alpha_policy"] = ALPHA_EXEMPT_UI
            else:
                row["alpha_policy"] = "binary_alpha"
            stem = row["file"][:-4]
            for suf, key in (("_normal.png", "normal_sha256"),
                             ("_emissive.png", "emissive_sha256")):
                cp = os.path.join(folder, stem + suf)
                if os.path.exists(cp):
                    row[key] = sha(cp)
        src = row.get("source", "")
        if "procedural" in src:
            row["source_prompt"] = f"procedural (no image-gen prompt): {src}; {row.get('notes','')}"
            row["source_prompt_provenance"] = "known_from_manifest_source"
        else:
            row["source_prompt"] = prompt_from(
                row["name"], row.get("notes"), src,
                "reference-consistent sheet on #00FF00 key, binary alpha, "
                "neutral midday upper-left")
            row["source_prompt_provenance"] = PROMPT_PROV
    dump(rows, mp)
    # game copy manifest mirrors cast rows
    gmp = os.path.join(GAME, "assets/world/west/manifest.json")
    if os.path.exists(gmp):
        dump(rows, gmp)
    summary["cast"] = f"{len(rows)} rows hashes+alpha policy+prompts"

def fix_ui():
    for folder in [os.path.join(CH1, "ui"), os.path.join(GAME, "assets/ui")]:
        mp = os.path.join(folder, "manifest.json")
        if not os.path.exists(mp):
            continue
        rows = load(mp)
        for row in rows:
            p = os.path.join(folder, row["file"])
            if os.path.exists(p):
                row["sha256"] = sha(p)
                nb = nonbinary_px(p)
                row["nonbinary_alpha_px"] = nb
                row["alpha_policy"] = ALPHA_EXEMPT_UI if nb else "binary_alpha"
            row["source_prompt"] = ("procedural (no image-gen prompt): "
                                    "ui/_source/make_ui.py navy/gold kit, "
                                    "magenta FF00FF key + pixfix/despill")
            row["source_prompt_provenance"] = "known_from_ui_README_and_source_script"
        dump(rows, mp)
    summary["ui"] = "hashes+alpha policy+procedural prompt note"

def fix_variations_prompts():
    mp = os.path.join(CH1, "variations/out/manifest_unified.json")
    if not os.path.exists(mp):
        return
    man = load(mp)
    known = {}
    for rel in ["props/manifest.json", "buildings/manifest.json"]:
        for row in load(os.path.join(CH1, rel)).get("assets", []):
            if isinstance(row, dict) and row.get("source_prompt"):
                known[row["name"]] = row["source_prompt"]
    veg = load(os.path.join(CH1, "vegetation/manifest.json"))["assets"]
    for name, row in veg.items():
        if row.get("source_prompt"):
            known[name] = row["source_prompt"]
    for row in load(os.path.join(CH1, "ground/manifest_ground.json"))["files"]:
        known[row["file"][:-4]] = row["source_prompt"]
    for row in load(os.path.join(CH1, "ui/manifest.json")):
        known[row["id"]] = row["source_prompt"]
    for row in load(os.path.join(CH1, "cast_enemies_vfx_ui/manifest.json")):
        known[row["name"]] = row["source_prompt"]
    for row in load(os.path.join(CH1, "batch10/manifest.json"))["assets"]:
        if isinstance(row, dict) and row.get("source_prompt"):
            known[row["name"]] = row["source_prompt"]
    filled = 0
    for entry in man.get("assets", []):
        base = entry["name"].split("__")[0]
        if entry.get("source", {}).get("prompt") is None and base in known:
            entry["source"]["prompt"] = known[base]
            entry["source"]["prompt_provenance"] = PROMPT_PROV
            if "quality" in entry and "missing_fields" in entry["quality"]:
                entry["quality"]["missing_fields"] = [
                    m for m in entry["quality"]["missing_fields"] if m != "source.prompt"]
            filled += 1
    dump(man, mp)
    summary["variations_prompts_filled"] = filled

if __name__ == "__main__":
    fix_ground()
    fix_emissive_alpha()
    fix_props(); fix_batch10(); fix_buildings(); fix_vegetation()
    fix_cast(); fix_ui(); fix_variations_prompts()
    print(json.dumps(summary, indent=1))
