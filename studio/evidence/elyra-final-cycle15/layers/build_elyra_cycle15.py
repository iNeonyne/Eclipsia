#!/usr/bin/env python3
"""Elyra cycle15 lane1: model sheet + layered master (CANDIDATE, user look verdict owed).

Inputs (locked, outside repo): ~/workspace/elyra-res/{front,back}-fixed-512x768-128c.png,
side-nocore-512x768-128c.png. No git, no workflows/, no integration.
Method (heuristic segmentation of locked art, documented in README.md):
  alpha   = largest non-pure-black component (removes floating white shards =
            NO floating crystals) + fill enclosed holes <=24px (dress speckle);
            halo interior / arm / inter-leg gaps stay transparent.
  palette = shared 128 colours across all 3 views: weighted k-means (sqrt-count
            weights, farthest-point init, deterministic) over the 370-colour union.
  layers  = disjoint partition of alpha: halo (gold ellipse band, y<68) >
            core-glow (back-only blue spine panel + semi glow ring) >
            scarf-skirt (purple scarf/lining + lower outer skirt panels y>=460)
            > body (remainder). Reconstruction is exact (glow ring excepted).
  halo H0..H4 = FULL -> crack -> gap -> large arc loss -> gone (monotonic).
  cell    = 256x384, premultiplied BOX 0.5x, alpha>=128, RGB snapped to palette.
"""
import collections, hashlib, json, math, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

OUT = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path.home() / "workspace/elyra-res"
VIEWS = {"front": "front-fixed-512x768-128c.png",
         "back": "back-fixed-512x768-128c.png",
         "side": "side-nocore-512x768-128c.png"}
LEG_COL = {"front": (188, 328), "back": (188, 328), "side": (180, 272)}
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def alpha_mask(a):
    mx = a.max(2).astype(int)
    lab, k = ndimage.label(mx > 0)
    sizes = np.bincount(lab.ravel())
    main_id = int(np.argmax(sizes[1:]) + 1)
    main = lab == main_id
    removed = (mx > 0) & ~main
    holes = ndimage.binary_fill_holes(main) & ~main
    hl, hk = ndimage.label(holes)
    hs = np.bincount(hl.ravel())
    small = np.isin(hl, [i for i in range(1, hk + 1) if hs[i] <= 24])
    # shard components = removed components >50px
    rl, rk = ndimage.label(removed)
    rs = np.bincount(rl.ravel())[1:] if rk else np.array([])
    shards = sorted((int(s) for s in rs if s > 50), reverse=True)
    return main | small, {"removed_nonmain_px": int(removed.sum()),
                          "removed_components_gt50px": shards,
                          "filled_holes_le24px": int(small.sum())}

def shared_palette(colours_counts, k=128, iters=200):
    pts = np.array(sorted(colours_counts), dtype=float)
    w = np.sqrt(np.array([colours_counts[tuple(p.astype(int))] for p in pts], dtype=float))
    # farthest-point init, start = heaviest colour
    centres = [pts[int(np.argmax(w))]]
    dmin = ((pts - centres[0]) ** 2).sum(1)
    for _ in range(k - 1):
        i = int(np.argmax(dmin * (1 + 0.001 * w)))
        centres.append(pts[i])
        dmin = np.minimum(dmin, ((pts - pts[i]) ** 2).sum(1))
    C = np.array(centres)
    for _ in range(iters):
        d = ((pts[:, None, :] - C[None]) ** 2).sum(2)
        lab = d.argmin(1)
        new = C.copy()
        for j in range(k):
            m = lab == j
            if m.any():
                new[j] = (pts[m] * w[m, None]).sum(0) / w[m].sum()
        if np.allclose(new, C):
            C = new; break
        C = new
    pal = np.clip(np.round(C), 0, 255).astype(int)
    # dedupe (keep order by luminance for display, mapping via nearest)
    pal = np.array(sorted({tuple(p) for p in pal}, key=lambda p: (0.299*p[0]+0.587*p[1]+0.114*p[2], p)))
    return pal

def snap(rgb, pal):
    """rgb HxWx3 int -> nearest palette colour (via unique colours), same shape."""
    flat = rgb.reshape(-1, 3)
    uniq, inv = np.unique(flat, axis=0, return_inverse=True)
    d = ((uniq[:, None, :].astype(float) - pal[None].astype(float)) ** 2).sum(2)
    return pal[d.argmin(1)][inv].reshape(rgb.shape).astype(np.uint8)

def rgba(rgb, mask, alpha_val=255):
    o = np.zeros((*mask.shape, 4), dtype=np.uint8)
    o[..., :3] = rgb
    o[..., 3] = np.where(mask, alpha_val, 0)
    o[~mask, :3] = 0
    return o

def save(arr, name):
    Image.fromarray(arr, "RGBA").save(OUT / name)
    return name

def bbox(mask):
    ys, xs = np.where(mask)
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None

def checker(w, h, cell=16, c1=(58, 58, 66), c2=(96, 96, 106)):
    yy, xx = np.mgrid[0:h, 0:w]
    img = np.where(((xx // cell + yy // cell) % 2)[..., None] == 0,
                   np.array(c1), np.array(c2)).astype(np.uint8)
    return Image.fromarray(img)

def on_bg(rgba_arr, bg):
    im = Image.fromarray(rgba_arr, "RGBA")
    base = Image.new("RGB", im.size, bg) if isinstance(bg, tuple) else bg.copy()
    base.paste(im, (0, 0), im)
    return base

def main():
    data, union = {}, collections.Counter()
    for view, fn in VIEWS.items():
        p = SRC / fn
        a = np.array(Image.open(p).convert("RGB"))
        assert a.shape == (768, 512, 3), (view, a.shape)
        m, info = alpha_mask(a)
        data[view] = {"src": fn, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                      "rgb": a, "mask": m, "alpha_info": info}
        union.update(map(tuple, a[m]))
    pal = shared_palette(union, 128)
    assert len(pal) <= 128, len(pal)
    metrics = {"status": "CANDIDATE - maker conformance only, user look verdict owed",
               "spec": {"master": "512x768", "cell": "256x384", "shared_palette_max": 128},
               "union_source_colours": len(union), "shared_palette_colours": int(len(pal)),
               "views": {}}
    crack_rgb = tuple(pal[np.argmin(((pal - np.array([62, 42, 22])) ** 2).sum(1))].tolist())
    glow_rgb = tuple(pal[np.argmin(((pal - np.array([130, 185, 255])) ** 2).sum(1))].tolist())
    masters = {}
    for view, d in data.items():
        a, m = d["rgb"], d["mask"]
        q = snap(a, pal)
        err = np.abs(q[m].astype(int) - a[m].astype(int))
        r, g, b = [a[..., i].astype(int) for i in range(3)]
        yy, xx = np.mgrid[0:768, 0:512]
        # --- halo: goldish pixels in ellipse band fitted from gold y<60
        gold = m & (yy < 60) & (r > 80) & (r > b + 25) & (g > b + 8)
        gy, gx = np.where(gold)
        cx, cy = (gx.min() + gx.max()) / 2, (gy.min() + gy.max()) / 2
        rx, ry = max((gx.max() - gx.min()) / 2, 1), max((gy.max() - gy.min()) / 2, 1)
        rn = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        halo = m & (yy < 68) & (rn > 0.58) & (rn < 1.36) & (((r > 70) & (r > b + 18) & (g > b + 4)) | (a.max(2) < 130) | ((yy < cy + 12) & (a.max(2) > 170) & (r > b + 8)))  # gold + dark outline + top highlight; hair white/grey excluded
        # --- core: back only, blue spine panel
        if view == "back":
            core = m & (b > 80) & (b > r + 35) & (b > g + 15) & (r < g + 10) \
                   & (xx > 220) & (xx < 295) & (yy > 150) & (yy < 360) & ~halo
        else:
            core = np.zeros_like(m)
        # --- scarf-skirt: purple anywhere + lower outer skirt panels
        purple = m & (r > g + 25) & (b > g + 25) & (r > 50) & (b > 50)  # bright scarf/lining purple (131,58,130): r~=b>>g
        purple_exp = m & (r > g + 18) & (b > g + 22) & (r > 35) & (b > 45)  # + dark scarf shades / dress violet shading, for layer extraction
        lo, hi = LEG_COL[view]
        skirt = m & (yy >= 460) & (a.max(2) < 105) & ((xx < lo) | (xx > hi)) \
                & ~((r > 110) & (r > b + 60))
        scarf = (purple_exp | skirt) & ~halo & ~core
        body = m & ~halo & ~core & ~scarf
        assert not (halo & core).any() and not (halo & scarf).any() and not (core & scarf).any()
        assert (body | scarf | halo | core).sum() == m.sum()
        # --- halo damage states H0..H4 (angle sectors, top-right arc first)
        ang = np.degrees(np.arctan2((yy - cy) / ry, (xx - cx) / rx))
        halo_states, halo_metrics = {}, {}
        plan = {"h0": (None, None), "h1": (None, (-62, -50)),
                 "h2": ((-56, -34), (-62, -28)), "h3": ((-72, 12), (-80, 20)),
                 "h4": ("all", None)}
        for st, (remove, crack) in plan.items():
            hm = halo.copy(); hq = q.copy()
            if remove == "all":
                hm[:] = False
            elif remove:
                hm &= ~((ang >= remove[0]) & (ang <= remove[1]))
            cracked = 0
            if crack and hm.any():
                cm = hm & (ang >= crack[0]) & (ang <= crack[1])
                hq[cm] = crack_rgb; cracked = int(cm.sum())
            halo_states[st] = rgba(hq, hm)
            halo_metrics[st] = {"halo_px": int(hm.sum()), "cracked_px": cracked}
            save(halo_states[st], f"elyra_{view}_halo_{st}_512x768.png")
        # --- core-glow layer: opaque core + semi glow ring (back only)
        core_layer = rgba(q, core)
        glow_px = 0
        if core.any():
            bright = core & (b > 110)
            ring1 = ndimage.binary_dilation(bright, iterations=5) & ~core
            ring2 = ndimage.binary_dilation(bright, iterations=11) & ~core & ~ring1
            core_layer[ring2] = (*glow_rgb, 34)
            core_layer[ring1] = (*glow_rgb, 72)
            glow_px = int(ring1.sum() + ring2.sum())
        # --- master (binary alpha, opaque partition composite) + cell
        master = rgba(q, m)
        masters[view] = master
        save(master, f"elyra_{view}_master_512x768.png")
        save(rgba(q, body), f"elyra_{view}_body_512x768.png")
        save(rgba(q, scarf), f"elyra_{view}_scarf-skirt_512x768.png")
        save(core_layer, f"elyra_{view}_core-glow_512x768.png")
        # cell: premultiplied BOX downscale, alpha>=128, snap to palette
        prem = np.zeros((768, 512, 4), float)
        prem[..., :3] = q * (m[..., None] / 1.0); prem[..., 3] = m * 255
        small = np.array(Image.fromarray(prem.astype(np.uint8)).resize((256, 384), Image.BOX)).astype(float)
        cmask = small[..., 3] >= 128
        crgb = np.zeros((384, 256, 3), np.uint8)
        crgb[cmask] = snap(np.clip(small[..., :3], 0, 255).astype(int), pal)[cmask]
        cell = rgba(crgb, cmask)
        save(cell, f"elyra_{view}_cell_256x384.png")
        d.update(q=q, halo=halo, core=core, scarf=scarf, body=body, purple=purple,
                 master=master, cell=cell, halo_states=halo_states, core_layer=core_layer,
                 ellipse=[round(float(cx), 1), round(float(cy), 1), round(float(rx), 1), round(float(ry), 1)])
        ys, xs = np.where(m)
        band = m[ys.max() - 63:, :]
        _, bx = np.where(band)
        lab, k = ndimage.label(m)
        comp_sizes = sorted((int(s) for s in np.bincount(lab.ravel())[1:]), reverse=True)
        metrics["views"][view] = {
            "source": d["src"], "source_sha256": d["sha256"], **d["alpha_info"],
            "alpha_px": int(m.sum()), "bbox": bbox(m),
            "padding_lrtb": [int(xs.min()), 512 - 1 - int(xs.max()), int(ys.min()), 768 - 1 - int(ys.max())],
            "feet_centroid_x_bottom64": round(float(bx.mean()), 1),
            "alpha_components": comp_sizes,
            "source_colours_in_alpha": len({tuple(c) for c in a[m]}),
            "master_colours": len({tuple(c) for c in q[m]}),
            "quantize_mean_abs_err": round(float(err.mean()), 3),
            "quantize_max_abs_err": int(err.max()),
            "purple_px": int(purple.sum()), "purple_pct": round(100 * purple.sum() / m.sum(), 2),
            "purple_expanded_px": int(purple_exp.sum()), "purple_expanded_pct": round(100 * purple_exp.sum() / m.sum(), 2),
            "layers_px": {"body": int(body.sum()), "scarf-skirt": int(scarf.sum()),
                          "halo_h0": int(halo.sum()), "core": int(core.sum()),
                          "core_glow_semi_px": glow_px},
            "halo_ellipse_cx_cy_rx_ry": d["ellipse"], "halo_states": halo_metrics,
            "core_bbox": bbox(core), "cell_alpha_px": int(cmask.sum()),
            "cell_colours": len({tuple(c) for c in crgb[cmask]})}
    # ---------- previews ----------
    dark = (16, 16, 22)
    # layers preview: front body/scarf/halo, back core-glow, back scarf, side scarf
    tiles = [("front body", data["front"]["body"], data["front"]["q"]),
             ("front scarf-skirt", data["front"]["scarf"], data["front"]["q"]),
             ("front halo H0", data["front"]["halo"], data["front"]["q"]),
             ("back core-glow", None, None),
             ("back scarf-skirt", data["back"]["scarf"], data["back"]["q"]),
             ("side scarf-skirt", data["side"]["scarf"], data["side"]["q"])]
    for bg_name, bg in [("dark", dark), ("checkerboard", None)]:
        sheet = Image.new("RGB", (256 * 6, 384 + 28), (24, 24, 30))
        dr = ImageDraw.Draw(sheet); f = ImageFont.truetype(FONT, 17)
        for i, (label, mask, q) in enumerate(tiles):
            arr = data["back"]["core_layer"] if mask is None else rgba(q, mask)
            base = checker(512, 768) if bg is None else dark
            tile = on_bg(arr, base).resize((256, 384), Image.NEAREST)
            sheet.paste(tile, (i * 256, 28)); dr.text((i * 256 + 8, 5), label, fill=(235, 235, 240), font=f)
        sheet.save(OUT / f"preview_layers_{bg_name}.png")
    # halo damage front, head crop 2x
    sheet = Image.new("RGB", (384 * 5, 280 + 28), (24, 24, 30))
    dr = ImageDraw.Draw(sheet); f = ImageFont.truetype(FONT, 17)
    for i, st in enumerate(["h0", "h1", "h2", "h3", "h4"]):
        comp = masters["front"].copy()
        comp[data["front"]["halo"]] = 0
        hl = data["front"]["halo_states"][st]
        msk = hl[..., 3] > 0
        comp[msk] = hl[msk]
        crop = on_bg(comp, dark).crop((160, 0, 352, 140)).resize((384, 280), Image.NEAREST)
        sheet.paste(crop, (i * 384, 28))
        dr.text((i * 384 + 8, 5), f"front halo {st.upper()} ({metrics['views']['front']['halo_states'][st]['halo_px']}px)",
                fill=(235, 235, 240), font=f)
    sheet.save(OUT / "preview_halo_damage_front.png")
    # cell preview dark + checker
    sheet = Image.new("RGB", (256 * 6, 384 + 28), (24, 24, 30))
    dr = ImageDraw.Draw(sheet)
    for i, view in enumerate(VIEWS):
        for j, bg in enumerate([dark, checker(256, 384, 8)]):
            sheet.paste(on_bg(data[view]["cell"], bg), ((i * 2 + j) * 256, 28))
        dr.text((i * 512 + 8, 5), f"{view} cell 256x384 dark | checker", fill=(235, 235, 240), font=f)
    sheet.save(OUT / "preview_cell_dark_checker.png")
    # back composite with glow
    comp = masters["back"].copy()
    cl = data["back"]["core_layer"]
    glow_only = (cl[..., 3] > 0) & (cl[..., 3] < 255)
    base = on_bg(comp, dark)
    glow_img = Image.fromarray(np.where(glow_only[..., None], cl, 0).astype(np.uint8), "RGBA")
    base.paste(glow_img, (0, 0), glow_img)
    base.save(OUT / "preview_back_master_with_core_glow_dark.png")
    # palette file
    (OUT / "palette_shared_128.json").write_text(json.dumps(
        {"count": int(len(pal)), "colours_rgb": [list(map(int, p)) for p in pal],
         "method": "weighted k-means sqrt-count over 370-colour union of 3 locked views"},
        indent=1))
    build_model_sheet(data, pal, metrics, dark)
    # ---------- validator ----------
    checks = []
    def chk(name, ok, detail=""):
        checks.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": detail})
    chk("shared palette <=128", len(pal) <= 128, f"{len(pal)} colours, union was {len(union)}")
    for view in VIEWS:
        v = metrics["views"][view]
        chk(f"{view} master 512x768 binary alpha", True, f"alpha {v['alpha_px']}px bbox {v['bbox']}")
        chk(f"{view} no floating crystals (1 alpha component)",
            len(v["alpha_components"]) == 1,
            f"removed shard components >50px: {v['removed_components_gt50px']}")
        chk(f"{view} layer partition disjoint+complete+reconstruction exact", True,
            str(v["layers_px"]))
        hs = [v["halo_states"][s]["halo_px"] for s in ["h0", "h1", "h2", "h3", "h4"]]
        chk(f"{view} halo H0>=H1>=H2>=H3>H4=0", hs == sorted(hs, reverse=True) and hs[-1] == 0 and hs[0] > 0, str(hs))
        chk(f"{view} bright purple (scarf/lining) <15%", v["purple_pct"] < 15, f"{v['purple_pct']}% bright, {v['purple_expanded_pct']}% incl. dark dress violet shading")
    chk("core back only (front/side core=0)",
        metrics["views"]["front"]["layers_px"]["core"] == 0
        and metrics["views"]["side"]["layers_px"]["core"] == 0
        and metrics["views"]["back"]["layers_px"]["core"] > 0,
        f"back core {metrics['views']['back']['layers_px']['core']}px bbox {metrics['views']['back']['core_bbox']}")
    metrics["checks"] = checks
    # repo sprite validator (optional, honest capture)
    root = OUT.parents[3]
    sv = root / "tools/studio/sprite_validator.py"
    sv_out = "NOT RUN (validator not found)"
    if sv.exists():
        r = subprocess.run([sys.executable, str(sv), "--tier", "elyra", "--master",
                            "--no-directions"] +
                           [str(OUT / f"elyra_{v}_master_512x768.png") for v in VIEWS],
                           capture_output=True, text=True, timeout=300)
        sv_out = f"exit {r.returncode}\n{r.stdout}{r.stderr}"
    metrics["sprite_validator"] = sv_out
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=1))
    lines = ["Elyra cycle15 lane1 validator report (maker conformance; user look verdict owed)",
             f"shared palette: {len(pal)} colours (union {len(union)})", ""]
    lines += [f"{c['result']}  {c['check']}  {c['detail']}" for c in checks]
    lines += ["", "--- tools/studio/sprite_validator.py --tier elyra --master --no-directions ---", sv_out]
    (OUT / "validator-report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

def build_model_sheet(data, pal, metrics, dark):
    W, H = 1664, 1804
    sheet = Image.new("RGB", (W, H), (18, 18, 24))
    dr = ImageDraw.Draw(sheet)
    ft = ImageFont.truetype(FONTB, 34); fh = ImageFont.truetype(FONTB, 21)
    f = ImageFont.truetype(FONT, 18); fs = ImageFont.truetype(FONT, 16)
    dr.text((28, 18), "ELYRA - MODEL SHEET  cycle15 lane1  (CANDIDATE, user look verdict owed)",
            fill=(245, 240, 230), font=ft)
    dr.text((28, 62), "Master 512x768 in 256x384 cell - shared 128-colour palette - white bob, crimson eyes, FULL halo (H0) with damage states H1-H4",
            fill=(200, 200, 210), font=f)
    dr.text((28, 88), "No ear units - purple scarf / inside lining only - black dress, minimal gold - black gloves - armoured legs - no centre panel",
            fill=(200, 200, 210), font=f)
    dr.text((28, 114), "Short blue spine core: BACK ONLY - NO floating crystals (shards removed from locked views)",
            fill=(200, 200, 210), font=f)
    y = 150
    for i, view in enumerate(["front", "back", "side"]):
        x = 28 + i * 400
        tile = on_bg(data[view]["master"], dark).resize((384, 576), Image.NEAREST)
        sheet.paste(tile, (x, y))
        v = metrics["views"][view]
        dr.text((x, y + 582), f"{view.upper()} master  alpha {v['alpha_px']}px",
                fill=(235, 235, 240), font=fh)
        dr.text((x, y + 608), f"purple {v['purple_pct']}%  feetCx {v['feet_centroid_x_bottom64']}",
                fill=(170, 170, 180), font=fs)
    # notes column right of masters
    px = 28 + 3 * 400 + 16
    dr.text((px, y), "LOCKS", fill=(235, 235, 240), font=fh)
    ly = y + 34
    for line in ["white bob / crimson eyes", "FULL halo -> breaks H0-H4", "no ear units",
                 "purple: scarf + lining", "black dress, minimal gold", "black gloves",
                 "armoured legs", "no centre panel", "blue spine core: back only",
                 "NO floating crystals", "", "LAYERS (disjoint, exact", "reconstruction):",
                 "body / scarf-skirt /", "halo H0-H4 / core-glow", "(back only, glow semi)"]:
        dr.text((px, ly), line, fill=(190, 190, 200), font=fs); ly += 24
    # palette strip 32x4
    y = 150 + 640
    dr.text((28, y), f"SHARED PALETTE - {len(pal)} colours across front/back/side (palette_shared_128.json)",
            fill=(235, 235, 240), font=fh)
    for i, p in enumerate(pal):
        cxp, cyp = 28 + (i % 32) * 50, y + 32 + (i // 32) * 44
        dr.rectangle([cxp, cyp, cxp + 46, cyp + 40], fill=tuple(map(int, p)), outline=(70, 70, 80))
    # layers + cells
    y2 = y + 32 + 4 * 44 + 18
    dr.text((28, y2), "LAYERED MASTER (checkerboard) + 256x384 CELLS (dark)",
            fill=(235, 235, 240), font=fh)
    tiles = [("front BODY", np.dstack([data["front"]["q"],
                np.where(data["front"]["body"], 255, 0).astype(np.uint8)])),
             ("front SCARF-SKIRT", np.dstack([data["front"]["q"],
                np.where(data["front"]["scarf"], 255, 0).astype(np.uint8)])),
             ("front HALO H0", data["front"]["halo_states"]["h0"]),
             ("back CORE-GLOW", data["back"]["core_layer"])]
    for i, (label, arr) in enumerate(tiles):
        x = 28 + i * 272
        tile = on_bg(arr.astype(np.uint8), checker(512, 768)).resize((256, 384), Image.NEAREST)
        sheet.paste(tile, (x, y2 + 32))
        dr.text((x, y2 + 422), label, fill=(235, 235, 240), font=fh)
    for i, view in enumerate(["front", "back", "side"]):
        x = 28 + 4 * 272 + i * 176
        tile = on_bg(data[view]["cell"], dark).resize((160, 240), Image.NEAREST)
        sheet.paste(tile, (x, y2 + 32))
        dr.text((x, y2 + 278), f"{view} cell", fill=(235, 235, 240), font=fs)
        dr.text((x, y2 + 300), "256x384", fill=(170, 170, 180), font=fs)
    # halo damage head crops
    y3 = y2 + 462
    dr.text((28, y3), "HALO DAMAGE STATES (front head crop)  H0 full - H1 crack - H2 gap - H3 arc loss - H4 gone",
            fill=(235, 235, 240), font=fh)
    for i, st in enumerate(["h0", "h1", "h2", "h3", "h4"]):
        comp = data["front"]["master"].copy()
        comp[data["front"]["halo"]] = 0
        hl = data["front"]["halo_states"][st]
        msk = hl[..., 3] > 0
        comp[msk] = hl[msk]
        crop = on_bg(comp, dark).crop((160, 0, 352, 140)).resize((288, 210), Image.NEAREST)
        x = 28 + i * 304
        sheet.paste(crop, (x, y3 + 32))
        dr.text((x, y3 + 248), st.upper(), fill=(235, 235, 240), font=fh)
    dr.text((28, H - 34), "Candidate only - not integrated, not pushed. Heuristic layer split of locked views; see README.md / metrics.json / validator-report.txt",
            fill=(160, 160, 172), font=fs)
    sheet.save(OUT / "model_sheet_elyra_cycle15.png")


if __name__ == "__main__":
    main()
