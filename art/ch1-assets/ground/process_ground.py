#!/usr/bin/env python3
"""Eclipsia Ch1 ground G1-G20: crop atlas sheets -> seamless 512x256 dimetric
diamond tiles + full-bleed, flips, worn, edge/corner transitions,
normal+emissive, numeric seam check, manifest, contact sheet.
Candidate status only; independent QC promotes to final."""
import json, hashlib, shutil, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ROOT = os.path.expanduser("~/workspace/your_files/ch1-assets/ground")
RAW = os.path.join(ROOT, "raw")
GAME = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/world/west/ground")
W, H = 512, 256
rng = np.random.default_rng(20261227)

SHEETS = {
 "A": "media-generation-high-detail-clustered-pixel-ar-0-b7f92ce4-6b49-480f-b2a9-52de2796619e.webp",
 "B": "media-generation-high-detail-clustered-pixel-ar-0-4846ca57-4dd1-4043-9455-ad670573a52e.webp",
 "C": "media-generation-high-detail-clustered-pixel-ar-0-f256424d-3d7f-437d-ac47-88499bb27a5d.webp",
 "D": "media-generation-high-detail-clustered-pixel-ar-0-d2826ab2-f7cb-4606-9c2e-5207a908c94a.webp",
}
# id: (name, sheet, col, row, kind) kind: field|feature|transition
TILES = [
 ("G1","west_ground_warm_cracked","A",0,0,"field"),
 ("G2","west_ground_cracked_marble","A",1,0,"field"),
 ("G3","west_ground_dirt_light","A",2,0,"field"),
 ("G4","west_ground_dirt_mid","A",0,1,"field"),
 ("G5","west_ground_dirt_dark","A",1,1,"field"),
 ("G8","west_ground_stone_path","A",2,1,"field"),      # centre-strip cell; field=cobble crop, strip kept as feature
 ("G6","west_ground_grass","B",0,0,"field"),
 ("G7","west_ground_grass_edge","B",1,0,"field"),
 ("G9","west_ground_road_worn","B",2,0,"field"),
 ("G10","west_ground_plaza","B",0,1,"field"),
 ("G11","west_ground_sanctuary","B",1,1,"feature"),    # gold rings: apron feature + seamless field derived
 ("G12","west_ground_boss_floor","B",2,1,"feature"),   # radial centre: arena feature + seamless field derived
 ("G13","west_ground_ash","C",0,0,"field"),
 ("G14","west_ground_cliff","C",1,0,"field"),
 ("G15","west_ground_corruption","C",2,0,"field"),
 ("G16","west_ground_corruption_deep","C",0,1,"field"),
 ("G19","west_ground_stream","C",1,1,"field"),
 ("G20","west_ground_ford_gravel","C",2,1,"field"),
 ("G17","west_ground_grass_dirt_edge","D",0,0,"transition"),
 ("G18","west_ground_grass_plaza_edge","D",1,0,"transition"),
 ("G6b","west_ground_grass_dry","D",2,0,"field"),
 ("G10b","west_ground_plaza_mossy","D",0,1,"field"),
 ("G8b","west_ground_stone_path_mossy","D",1,1,"field"),
 ("G15b","west_ground_corruption_rim","D",2,1,"transition"),
]
ORDER = ["G1","G2","G3","G4","G5","G6","G7","G8","G9","G10","G11","G12","G13","G14","G15","G16","G17","G18","G19","G20","G6b","G8b","G10b","G15b"]

def crop_cell(sheet, col, row, inset=8):
    im = Image.open(os.path.join(RAW, SHEETS[sheet])).convert("RGB")
    cw, ch = im.width // 3, im.height // 2
    box = (col*cw+inset, row*ch+inset, (col+1)*cw-inset, (row+1)*ch-inset)
    return im.crop(box).resize((W, H), Image.LANCZOS)

def wrap_blur(a, sigma):
    """Gaussian blur with toroidal wrap via FFT. a: HxWx3 float."""
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.fftfreq(a.shape[1])[None, :]
    k = np.exp(-2*(np.pi**2)*(sigma**2)*(fx**2+fy**2))
    out = np.empty_like(a)
    for c in range(a.shape[2]):
        out[..., c] = np.real(np.fft.ifft2(np.fft.fft2(a[..., c]) * k))
    return out

def flatten_light(im, strength=0.72):
    """Remove per-cell vignette/gradient (would repeat as checker when tiled);
    keep material-level upper-left shading. Original colours kept."""
    a = np.asarray(im).astype(np.float64)
    low = wrap_blur(a, 42)
    mean = a.reshape(-1, 3).mean(0)
    flat = a / np.maximum(low, 1) * mean
    out = a*(1-strength) + flat*strength
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def seamlessify(im, band=44):
    """Roll by half (outer wrap becomes original interior = exact continuity),
    heal the centre cross seam with feathered offset patches."""
    a = np.asarray(im).astype(np.float64)
    r = np.roll(a, (H//2, W//2), axis=(0, 1))
    # vertical seam at x=W/2: patch from +W/4 offset
    patch = np.roll(r, W//4, axis=1)
    xs = np.arange(W); d = np.abs(xs - W/2)
    alpha = np.clip(1 - d/band, 0, 1); alpha = alpha*alpha*(3-2*alpha)
    r = r*(1-alpha[None, :, None]) + patch*alpha[None, :, None]
    # horizontal seam at y=H/2: patch from +H/4 offset
    patch = np.roll(r, H//4, axis=0)
    ys = np.arange(H); d = np.abs(ys - H/2)
    alpha = np.clip(1 - d/(band//2), 0, 1); alpha = alpha*alpha*(3-2*alpha)
    r = r*(1-alpha[:, None, None]) + patch*alpha[:, None, None]
    return Image.fromarray(np.clip(r, 0, 255).astype(np.uint8))

def seam_scores(im):
    a = np.asarray(im.convert("RGB")).astype(np.float64)
    sx = np.abs(a[:, 0] - a[:, -1]).mean(); sy = np.abs(a[0] - a[-1]).mean()
    ix = np.abs(np.diff(a, axis=1)).mean(); iy = np.abs(np.diff(a, axis=0)).mean()
    return dict(seam_x=round(float(sx),2), seam_y=round(float(sy),2),
                interior_x=round(float(ix),2), interior_y=round(float(iy),2),
                ratio_x=round(float(sx/max(ix,0.01)),2), ratio_y=round(float(sy/max(iy,0.01)),2),
                pass_x=bool(sx <= max(14, 2.0*ix)), pass_y=bool(sy <= max(14, 2.0*iy)))

def diamond(im_rgb):
    mask = Image.new("L", (W, H), 0); d = ImageDraw.Draw(mask)
    d.polygon([(W//2, 0), (W-1, H//2), (W//2, H-1), (0, H//2)], fill=255)
    out = im_rgb.convert("RGBA"); out.putalpha(mask); return out

def value_noise(seed, cells_x=8, cells_y=4):
    r = np.random.default_rng(seed)
    small = r.random((cells_y, cells_x))
    # toroidal bilinear upsample
    ys = np.linspace(0, cells_y, H, endpoint=False); xs = np.linspace(0, cells_x, W, endpoint=False)
    y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int)
    fy = ys - y0; fx = xs - x0
    y1 = (y0+1) % cells_y; x1 = (x0+1) % cells_x
    top = small[np.ix_(y0, x0)]*(1-fx) + small[np.ix_(y0, x1)]*fx
    bot = small[np.ix_(y1, x0)]*(1-fx) + small[np.ix_(y1, x1)]*fx
    return top*(1-fy[:, None]) + bot*fy[:, None]

def worn_variant(im, seed, dirt_rgb=(112, 84, 58)):
    a = np.asarray(im).astype(np.float64)
    grey = a.mean(2, keepdims=True)
    a = a*0.78 + grey*0.22                      # desaturate
    n = value_noise(seed, 6, 3)
    m = np.clip((n-0.52)*2.2, 0, 0.55)[..., None]   # worn patches
    a = a*(1-m) + np.array(dirt_rgb, float)*m
    a *= (0.88 + 0.2*value_noise(seed+7, 12, 6))[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def normal_map(im_rgb, strength=2.2, alpha=None):
    a = np.asarray(im_rgb.convert("RGB")).astype(np.float64)
    hgt = a @ np.array([0.299, 0.587, 0.114])
    hgt = wrap_blur(hgt[..., None], 1.2)[..., 0] / 255.0
    gx = (np.roll(hgt, -1, 1) - np.roll(hgt, 1, 1)) * strength
    gy = (np.roll(hgt, -1, 0) - np.roll(hgt, 1, 0)) * strength
    nz = np.ones_like(gx)
    norm = np.sqrt(gx**2 + gy**2 + nz**2)
    n = np.stack([-gx/norm, gy/norm, nz/norm], -1)  # OpenGL-style, y up
    out = Image.fromarray(((n*0.5+0.5)*255).astype(np.uint8), "RGB").convert("RGBA")
    if alpha is not None: out.putalpha(alpha)
    return out

def emissive_map(im_rgb, name, alpha=None):
    """Mostly black. Only genuine glow sources emit: corruption violet,
    sanctuary gold, stream sparkle; elsewhere faint highlight residue."""
    a = np.asarray(im_rgb.convert("RGB")).astype(np.float64)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if "corruption" in name:
        m = np.clip((b - g - 30)/120, 0, 1) * np.clip((b-70)/140, 0, 1)
        e = a * m[..., None] * 0.85
    elif "sanctuary" in name:
        m = np.clip((r - b - 45)/110, 0, 1) * np.clip((r-110)/130, 0, 1)
        e = a * m[..., None] * 0.7
    elif "stream" in name or "ford" in name:
        m = np.clip((b - r - 25)/130, 0, 1) * np.clip((b-90)/150, 0, 1)
        e = a * m[..., None] * 0.28
    else:
        lum = a.mean(2)
        m = np.clip((lum-205)/60, 0, 1)
        e = a * m[..., None] * 0.10
    out = Image.fromarray(np.clip(e, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    if alpha is not None: out.putalpha(alpha)
    return out, round(float(np.clip(e,0,255).mean()), 3)

def save(im, name, rows, meta):
    path = os.path.join(ROOT, name + ".png")
    if not (os.environ.get("SKIP_EXISTING") and os.path.exists(path)):
        im.save(path, compress_level=3)
    rows.append(dict(file=name + ".png", sha256=hashlib.sha256(open(path,'rb').read()).hexdigest()[:16],
                     size=list(im.size), **meta))
    return path

def emit_set(base_rgb, name, kind, rows, extra_meta, worn=True, flip=True):
    """base diamond + full + flip + worn (+full) + normal/emissive for base & worn."""
    sc = seam_scores(base_rgb)
    tileable = sc["pass_x"] and sc["pass_y"]
    status = "candidate" if (tileable or kind in ("feature","transition")) else "demoted_material_sample"
    common = dict(variant="day", key_colour="none_full_bleed", cut_route="none_diamond_mask_seamless_wrap",
                  pivot=[256,128], pivot_norm=[0.5,0.5], kind=kind, status=status, seam=sc,
                  tileable_both_axes=tileable, **extra_meta)
    dia = diamond(base_rgb); alpha = dia.split()[3]
    save(dia, name, rows, dict(common, role="diamond_tile"))
    save(base_rgb.convert("RGBA"), name+"_full", rows, dict(common, role="full_bleed_texture"))
    n = normal_map(base_rgb, alpha=alpha); save(n, name+"_n", rows, dict(common, role="normal"))
    e, emean = emissive_map(base_rgb, name, alpha=alpha)
    save(e, name+"_e", rows, dict(common, role="emissive", emissive_mean=emean))
    if flip and kind == "field":
        f = base_rgb.transpose(Image.FLIP_LEFT_RIGHT)
        save(diamond(f), name+"_flip", rows, dict(common, role="diamond_flip", seam=seam_scores(f)))
    if worn and kind == "field":
        w = worn_variant(base_rgb, seed=abs(hash(name)) % 9999)
        save(diamond(w), name+"_worn", rows, dict(common, role="diamond_worn", seam=seam_scores(w)))
        save(w.convert("RGBA"), name+"_worn_full", rows, dict(common, role="full_worn", seam=seam_scores(w)))
        save(normal_map(w, alpha=alpha), name+"_worn_n", rows, dict(common, role="normal_worn"))
        ew, em = emissive_map(w, name, alpha=alpha)
        save(ew, name+"_worn_e", rows, dict(common, role="emissive_worn", emissive_mean=em))
    return sc, status

def main():
    os.makedirs(ROOT, exist_ok=True); os.makedirs(GAME, exist_ok=True)
    rows = []; bases = {}; summary = {}
    info = {t[0]: t for t in TILES}
    for tid in ORDER:
        _, name, sheet, col, row, kind = info[tid]
        cell = crop_cell(sheet, col, row)
        meta = dict(asset_id=tid, source_sheet=f"raw/{SHEETS[sheet]}", source_cell=[col, row],
                    projection="2:1 dimetric", light="neutral midday upper-left")
        if tid == "G8":
            # field from cobble left crop; full cell kept as centre-strip feature
            feat = flatten_light(cell, 0.45)
            save(diamond(feat), name+"_centre_strip", rows, dict(meta, variant="day", key_colour="none_full_bleed",
                 cut_route="none_diamond_mask", pivot=[256,128], pivot_norm=[0.5,0.5], kind="feature",
                 status="candidate_feature", role="diamond_feature", seam=seam_scores(feat), tileable_both_axes=False))
            crop = cell.crop((0, 0, int(W*0.44), H)).resize((W, H), Image.LANCZOS)
            base = seamlessify(flatten_light(crop))
        elif tid == "G11":
            feat = flatten_light(cell, 0.4)
            sc, st = emit_set(feat, name+"_apron", "feature", rows, meta, worn=False, flip=False)
            # seamless field: remove gold rings (fill with mirrored marble), then seamlessify
            a = np.asarray(cell).astype(np.float64); r, g, b = a[...,0], a[...,1], a[...,2]
            gold = ((r-b) > 55) & (r > 120)
            fill = np.asarray(cell.transpose(Image.FLIP_TOP_BOTTOM)).astype(np.float64)
            a[gold] = fill[gold]
            field = seamlessify(flatten_light(Image.fromarray(a.astype(np.uint8))))
            field = field.filter(ImageFilter.GaussianBlur(0.6))
            base = field; name_out = name
            sc, st = emit_set(base, name_out, "field", rows, dict(meta, derived="gold rings removed for tileable field; rings kept in _apron feature"))
            bases[tid] = base; summary[tid] = (name, sc, st); continue
        elif tid == "G12":
            feat = flatten_light(cell, 0.4)
            emit_set(feat, name+"_arena", "feature", rows, meta, worn=False, flip=False)
            crop = cell.crop((0, int(H*0.45), int(W*0.62), H)).resize((W, H), Image.LANCZOS)
            base = seamlessify(flatten_light(crop))
            sc, st = emit_set(base, name, "field", rows, dict(meta, derived="quiet corner crop for tileable field; radial centre kept in _arena feature"))
            bases[tid] = base; summary[tid] = (name, sc, st); continue
        elif kind == "transition":
            base = flatten_light(cell, 0.5)
            # make top/bottom wrap (tileable along boundary direction) via roll+heal on y only
            a = np.asarray(base).astype(np.float64); a = np.roll(a, H//2, axis=0)
            patch = np.roll(a, H//4, axis=0); ys = np.arange(H); d = np.abs(ys-H//2)
            al = np.clip(1-d/22, 0, 1); al = al*al*(3-2*al)
            a = a*(1-al[:,None,None]) + patch*al[:,None,None]
            base = Image.fromarray(np.clip(a,0,255).astype(np.uint8))
            sc, st = emit_set(base, name, "transition", rows, meta, worn=False, flip=True)
            # flip for transition = boundary reversed, useful
            f = base.transpose(Image.FLIP_LEFT_RIGHT)
            save(diamond(f), name+"_flip", rows, dict(meta, variant="day", key_colour="none_full_bleed",
                 cut_route="none_diamond_mask", pivot=[256,128], pivot_norm=[0.5,0.5], kind="transition",
                 status="candidate", role="diamond_transition_flip", seam=seam_scores(f), tileable_both_axes=False))
            bases[tid] = base; summary[tid] = (name, sc, st); continue
        else:
            src = cell
            if tid in ("G1","G2","G14"):
                # neutralise repeating blue/teal shade patches from cell vignette
                a = np.asarray(src).astype(np.float64)
                excess = np.clip((a[...,2]-a[...,0]-8)/70, 0, 1)[...,None]
                warm = np.stack([a.mean(2)*1.06, a.mean(2)*0.97, a.mean(2)*0.82], -1)
                a = a*(1-excess*0.75) + warm*(excess*0.75)
                src = Image.fromarray(np.clip(a,0,255).astype(np.uint8))
            base = seamlessify(flatten_light(src))
        sc, st = emit_set(base, name, kind, rows, meta)
        bases[tid] = base; summary[tid] = (name, sc, st)

    # ---- edge / corner transitions between key material pairs ----
    pairs = [("G6","G4","grass_dirt"),("G6","G10","grass_plaza"),("G1","G7","stone_grass"),
             ("G8","G4","road_dirt"),("G13","G15","ash_corruption"),("G15","G16","corruption_deep"),
             ("G2","G6","marble_grass"),("G10","G8","plaza_road"),("G19","G20","stream_ford"),
             ("G14","G6","cliff_grass"),("G11","G2","sanctuary_marble"),("G12","G13","boss_ash"),
             ("G6","G19","grass_stream"),("G3","G6","dirt_grass")]
    trans = []
    for i, (ta, tb, label) in enumerate(pairs):
        A = np.asarray(bases[ta]).astype(np.float64)
        B = np.asarray(bases[tb].transpose(Image.FLIP_LEFT_RIGHT)).astype(np.float64)
        B = np.roll(B, (H//3, W//3), axis=(0,1))
        noise = (value_noise(1000+i, 5, 8)-0.5) * 130   # toroidal in y
        xs = np.arange(W)[None, :].astype(np.float64)
        m_edge = 1/(1+np.exp(-(xs + noise - W/2)/10.0))
        edge = Image.fromarray(np.clip(A*(1-m_edge[...,None]) + B*m_edge[...,None],0,255).astype(np.uint8))
        name = f"west_ground_trans_{label}_edge"
        emit_set(edge, name, "transition", rows, dict(asset_id=f"T{i+1}", pair=[ta,tb],
                 projection="2:1 dimetric", light="neutral midday upper-left"), worn=False, flip=False)
        f = edge.transpose(Image.FLIP_LEFT_RIGHT)
        save(diamond(f), name+"_flip", rows, dict(asset_id=f"T{i+1}", pair=[tb,ta], variant="day",
             key_colour="none_full_bleed", cut_route="none_diamond_mask", pivot=[256,128], pivot_norm=[0.5,0.5],
             kind="transition", status="candidate", role="diamond_transition_flip", seam=seam_scores(f), tileable_both_axes=False))
        # corner: B in bottom-right quadrant, wobbly L boundary
        ys = np.arange(H)[:, None].astype(np.float64)
        nx = (value_noise(2000+i, 5, 8)-0.5)*90; ny = (value_noise(3000+i, 8, 5)-0.5)*50
        mx = 1/(1+np.exp(-(xs + nx - W/2)/9.0)); my = 1/(1+np.exp(-(ys + ny - H/2)/9.0))
        m_cor = mx*my
        corner = Image.fromarray(np.clip(A*(1-m_cor[...,None]) + B*m_cor[...,None],0,255).astype(np.uint8))
        cname = f"west_ground_trans_{label}_corner"
        emit_set(corner, cname, "transition", rows, dict(asset_id=f"T{i+1}c", pair=[ta,tb],
                 projection="2:1 dimetric", light="neutral midday upper-left"), worn=False, flip=False)
        trans.append((label, seam_scores(edge), seam_scores(corner)))

    # ---- contact sheet (internal only) + tiled proof ----
    ids = ORDER
    cols, tw, th = 4, 384, 216
    sheet = Image.new("RGB", (cols*tw, ((len(ids)+cols-1)//cols)*th), (24,24,28))
    dr = ImageDraw.Draw(sheet)
    for i, tid in enumerate(ids):
        name = info[tid][1]
        im = Image.open(os.path.join(ROOT, name+".png")).convert("RGBA").resize((tw-8, (tw-8)//2))
        x, y = (i%cols)*tw+4, (i//cols)*th+22
        sheet.paste(im, (x, y), im); dr.text(((i%cols)*tw+8, (i//cols)*th+5), f"{tid} {name}", fill=(255,255,255))
    sheet.save(os.path.join(ROOT, "contact_sheet_ground.png"))
    # 2x2 tiled proof of field fulls
    fids = [t for t in ORDER if info[t][5]=="field"]
    proof = Image.new("RGB", (4*256, ((len(fids)+3)//4)*128), (20,20,20))
    for i, tid in enumerate(fids):
        full = Image.open(os.path.join(ROOT, info[tid][1]+"_full.png")).convert("RGB").resize((128,64))
        tile = Image.new("RGB", (256,128))
        for dx in (0,128):
            for dy in (0,64): tile.paste(full,(dx,dy))
        proof.paste(tile, ((i%4)*256, (i//4)*128))
        ImageDraw.Draw(proof).text(((i%4)*256+4,(i//4)*128+2), tid, fill=(255,255,0))
    print("proof", proof.size, proof.mode, len(fids))
    Image.fromarray(np.asarray(proof).copy()).save(os.path.join(ROOT, "tiled_proof_2x2.png"))

    # ---- copy candidates to game, hash dedupe ----
    existing = {}
    for fn in os.listdir(GAME):
        p = os.path.join(GAME, fn)
        if os.path.isfile(p): existing[hashlib.sha256(open(p,'rb').read()).hexdigest()] = fn
    copied = skipped = 0; seen = {}
    for r in rows:
        src = os.path.join(ROOT, r["file"]); h = hashlib.sha256(open(src,'rb').read()).hexdigest()
        if h in seen or h in existing:
            skipped += 1; r["game_copy"] = f"skipped_duplicate_of:{seen.get(h, existing.get(h))}"; continue
        seen[h] = r["file"]; shutil.copy2(src, os.path.join(GAME, r["file"])); copied += 1
        r["game_copy"] = "assets/world/west/ground/" + r["file"]

    manifest = dict(set="Eclipsia Ch1 ground G1-G20 + variants/transitions", variant="day",
        status="candidate_pending_independent_QC", tile_size=[W,H], projection="2:1 dimetric",
        pivot=[256,128], light="neutral midday upper-left, not sunset",
        colour="original colours, palette guide only, no lock",
        seam_rule="field tile PASS only if both axes seam mean <= max(14, 2x interior adjacent diff); feature/transition demoted from field tiling",
        files=rows, copied_to_game=copied, skipped_duplicates=skipped)
    json.dump(manifest, open(os.path.join(ROOT,"manifest_ground.json"),"w"), indent=1)

    print(f"files={len(rows)} copied={copied} skipped_dup={skipped}")
    for tid in ORDER:
        name, sc, st = summary[tid]
        print(tid, name, st, "seam_x", sc["seam_x"], "ratio_x", sc["ratio_x"], "seam_y", sc["seam_y"], "ratio_y", sc["ratio_y"],
              "PASS" if sc["pass_x"] and sc["pass_y"] else ("TRANSITION/FEATURE" if info[tid][5]!="field" else "FAIL"))
    for label, se, sco in trans:
        print("TRANS", label, "edge seam_y", se["seam_y"], "pass_y", se["pass_y"], "| corner seam", sco["seam_x"], sco["seam_y"])

if __name__ == "__main__":
    main()
