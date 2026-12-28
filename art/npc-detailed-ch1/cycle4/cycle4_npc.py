#!/usr/bin/env python3
"""Eclipsia Ch1 detailed NPCs - cycle4 (disjoint folder, no main edits).

1. Compress the 6 y368 8-dir atlases (+ a combined 12-portrait atlas):
   - lossless PNG  : zero RGB under alpha=0, PIL save, oxipng -o3 --strip safe
   - lossless WebP : method 4
   - WebP q92      : lossy colour, alpha_quality=100
   - PNG-256       : 256-colour quantize (alpha kept), oxipng
   Every variant is decoded back and diffed vs source (premultiplied-ish:
   RGB weighted by alpha, so invisible RGB does not count as error).
2. Expression portrait check: neutral vs talk pairs for all 6 NPCs
   (existence, size, alpha bbox/anchor drift, diff amount + diff bbox,
   fringe, duplicate detection) + diff heatmaps.
3. Preview contact sheet.

Originals are read-only inputs. All output stays in cycle4/.
"""
import hashlib, json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # npc-detailed-ch1/
OUT = os.path.join(ROOT, "cycle4")
OXIPNG = os.path.expanduser("~/workspace/tools/bin/oxipng")
NPCS = ["shrine_keeper", "guard_captain", "innkeeper",
        "scout_cartographer", "smith", "messenger_boy"]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(sz, bold=True):
    return ImageFont.truetype(FONT if bold else FONT_R, sz)

def zero_transparent_rgb(im):
    """RGB under alpha=0 -> 0. Visually lossless, compresses far better."""
    a = np.array(im)
    a[a[:, :, 3] == 0, :3] = 0
    return Image.fromarray(a, "RGBA")

def diff_stats(src, dec):
    """Alpha-weighted RGB error + alpha error between two RGBA images."""
    assert src.size == dec.size
    s = np.asarray(src).astype(np.float64); d = np.asarray(dec).astype(np.float64)
    sp = s[:, :, :3] * (s[:, :, 3:4] / 255.0)
    dp = d[:, :, :3] * (d[:, :, 3:4] / 255.0)
    e = np.dstack([np.abs(sp - dp), np.abs(s[:, :, 3] - d[:, :, 3])])
    m = e.max(axis=2); n = m.size
    mse = float((e * e).sum() / (n * 4))
    psnr = 999.0 if mse == 0 else 10 * math.log10(255*255/mse)
    return {"psnr_db": round(psnr, 2),
            "changed_pct": round(100*float((m > 0).sum())/n, 3),
            "changed_gt16_pct": round(100*float((m > 16).sum())/n, 4),
            "max_delta": round(float(m.max()), 1)}

def oxipng(path):
    subprocess.run([OXIPNG, "-o", "3", "--strip", "safe", "-q", path],
                   check=True)

def compress_one(src_path, stem):
    """Write 4 variants of one atlas; return stats dict."""
    src = Image.open(src_path).convert("RGBA")
    clean = zero_transparent_rgb(src.copy())
    variants = {}
    specs = [
        ("png_lossless", "atlases_png_lossless", stem + ".png"),
        ("webp_lossless", "atlases_webp_lossless", stem + ".webp"),
        ("webp_q92", "atlases_webp_q92", stem + ".webp"),
        ("png256", "atlases_png256", stem + ".png"),
    ]
    for kind, sub, fname in specs:
        d = os.path.join(OUT, sub); os.makedirs(d, exist_ok=True)
        p = os.path.join(d, fname)
        if os.path.exists(p) and os.path.getsize(p) > 0:
            try:
                Image.open(p).convert("RGBA").load()  # cache hit, decode ok
                dec = Image.open(p).convert("RGBA")
                variants[kind] = {"file": f"cycle4/{sub}/{fname}",
                                  "bytes": os.path.getsize(p),
                                  **diff_stats(src, dec)}
                continue
            except Exception:
                pass  # truncated from a killed run: re-encode below
        if kind == "png_lossless":
            clean.save(p, optimize=True, compress_level=9); oxipng(p)
        elif kind == "webp_lossless":
            clean.save(p, lossless=True, method=4)
        elif kind == "webp_q92":
            clean.save(p, quality=92, alpha_quality=100, method=4)
        elif kind == "png256":
            q = clean.quantize(colors=256, method=Image.Quantize.FASTOCTREE,
                               dither=Image.Dither.FLOYDSTEINBERG)
            q.save(p, optimize=True); oxipng(p)
        dec = Image.open(p).convert("RGBA")
        variants[kind] = {"file": f"cycle4/{sub}/{fname}",
                          "bytes": os.path.getsize(p),
                          **diff_stats(src, dec)}
    return {"source": os.path.relpath(src_path, ROOT),
            "source_bytes": os.path.getsize(src_path),
            "size": list(src.size), "variants": variants}

def portrait_check():
    rows = {}
    hashes = {}
    heat_dir = os.path.join(OUT, "portrait_diff"); os.makedirs(heat_dir, exist_ok=True)
    for npc in NPCS:
        pair = {}
        for expr, suffix in [("neutral", "_portrait_384.png"),
                             ("talk", "_portrait_talk_384.png")]:
            p = os.path.join(ROOT, "portraits", f"npc_{npc}{suffix}")
            im = Image.open(p).convert("RGBA")
            a = im.getchannel("A")
            arr = np.asarray(im)
            semi_mask = (arr[:, :, 3] > 0) & (arr[:, :, 3] < 250)
            semi = int(semi_mask.sum())
            fringe = int((semi_mask & (arr[:, :, 0] > 200) &
                          (arr[:, :, 1] > 200) & (arr[:, :, 2] > 200)).sum())
            h = hashlib.sha256(im.tobytes()).hexdigest()[:12]
            hashes.setdefault(h, []).append(f"{npc}/{expr}")
            pair[expr] = {"file": f"portraits/npc_{npc}{suffix}",
                          "bytes": os.path.getsize(p), "size": list(im.size),
                          "alpha_bbox": list(a.getbbox()), "sha12": h,
                          "semi_alpha_px": semi, "light_semi_px": fringe}
            pair[expr + "_im"] = im
        n, t = pair.pop("neutral_im"), pair.pop("talk_im")
        # diff amount + where it lives
        na = np.asarray(n).astype(np.int16); ta = np.asarray(t).astype(np.int16)
        dmax = np.abs(na - ta).max(axis=2)
        mask = dmax > 8
        changed = int(mask.sum()); total = int(dmax.sum())
        ys, xs = np.nonzero(mask)
        heat_arr = np.zeros((n.height, n.width, 3), dtype=np.uint8)
        heat_arr[:, :] = (10, 10, 18)
        heat_arr[mask] = np.stack([np.full(changed, 255, np.uint8),
                                   np.minimum(255, dmax[mask]*2).astype(np.uint8),
                                   np.full(changed, 40, np.uint8)], axis=1)
        heat = Image.fromarray(heat_arr, "RGB")
        heat.save(os.path.join(heat_dir, f"npc_{npc}_neutral_vs_talk_diff.png"))
        nb, tb = pair["neutral"]["alpha_bbox"], pair["talk"]["alpha_bbox"]
        pair["diff"] = {
            "changed_gt8_pct": round(100*changed/(n.width*n.height), 2),
            "mean_max_delta": round(total/(n.width*n.height), 2),
            "diff_bbox": [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1] if changed else None,
            "bbox_drift_px": [tb[i]-nb[i] for i in range(4)],
            "identical": pair["neutral"]["sha12"] == pair["talk"]["sha12"],
        }
        rows[npc] = pair
    dupes = [v for v in hashes.values() if len(v) > 1]
    return rows, dupes

def build_portrait_atlas():
    """12 portraits (6 NPC x neutral/talk) in one 4x3 atlas, 384 cells."""
    atlas = Image.new("RGBA", (384*4, 384*3), (0, 0, 0, 0))
    order = []
    for i, npc in enumerate(NPCS):
        for j, suffix in enumerate(["_portrait_384.png", "_portrait_talk_384.png"]):
            im = Image.open(os.path.join(ROOT, "portraits",
                                         f"npc_{npc}{suffix}")).convert("RGBA")
            idx = i*2 + j
            atlas.paste(im, ((idx % 4)*384, (idx//4)*384))
            order.append({"npc": npc, "expr": "neutral" if j == 0 else "talk",
                          "region": [(idx % 4)*384, (idx//4)*384, 384, 384]})
    tmp = os.path.join(OUT, "_portrait_atlas_src.png")
    atlas.save(tmp)
    stats = compress_one(tmp, "npc_portraits_neutral_talk_atlas_384")
    os.remove(tmp)
    stats["source"] = "built in cycle4 from portraits/ (12 x 384, 4 cols x 3 rows)"
    stats["order"] = order
    return stats

def preview(atlases, portrait_atlas, portraits):
    W, H = 1680, 1120
    img = Image.new("RGB", (W, H), (18, 16, 28)); d = ImageDraw.Draw(img)
    d.text((24, 16), "Eclipsia Ch1 detailed NPCs — cycle4: atlas compression + portrait neutral/talk check (candidate, no main edits)",
           font=font(25), fill=(245, 238, 220))
    d.text((24, 52), "Source atlases: sprites_y368 8-dir 1024x768 x6. Variants decoded back and diffed (alpha-weighted). Portraits: 384 neutral vs talk.",
           font=font(18, False), fill=(185, 180, 205))
    # --- compression bars (totals) ---
    kinds = [("source", "source PNG", (150, 150, 165)),
             ("png_lossless", "PNG lossless (oxipng)", (90, 200, 140)),
             ("webp_lossless", "WebP lossless", (90, 170, 230)),
             ("webp_q92", "WebP q92", (240, 190, 80)),
             ("png256", "PNG 256-colour", (235, 110, 110))]
    totals = {"source": sum(a["source_bytes"] for a in atlases.values())}
    for k, _, _ in kinds[1:]:
        totals[k] = sum(a["variants"][k]["bytes"] for a in atlases.values())
    y = 96
    d.text((24, y), "6x 8-dir atlases — total file size", font=font(21), fill=(245, 238, 220)); y += 36
    for k, label, col in kinds:
        mb = totals[k]/1048576
        d.text((24, y), f"{label:26s}", font=font(18, False), fill=(230, 228, 240))
        d.rectangle([330, y+2, 330 + int(760*totals[k]/totals["source"]), y+20], fill=col)
        pct = 100*totals[k]/totals["source"]
        d.text((1110, y), f"{mb:.2f} MB  ({pct:.0f}% of source)", font=font(18, False), fill=(230, 228, 240))
        y += 30
    pa = portrait_atlas
    d.text((24, y+4), f"Portrait atlas 1536x1152 (12 busts): source-equivalent {pa['source_bytes']/1048576:.2f} MB -> "
           f"PNG lossless {pa['variants']['png_lossless']['bytes']/1048576:.2f} MB, "
           f"WebP lossless {pa['variants']['webp_lossless']['bytes']/1048576:.2f} MB, "
           f"WebP q92 {pa['variants']['webp_q92']['bytes']/1048576:.2f} MB, "
           f"PNG256 {pa['variants']['png256']['bytes']/1048576:.2f} MB",
           font=font(17, False), fill=(185, 220, 190))
    y += 52
    # --- portraits neutral / talk / diff ---
    d.text((24, y), "Portraits: neutral | talk | diff>8 heatmap (red) — per NPC", font=font(21), fill=(245, 238, 220)); y += 34
    cell = 170; x0 = 24
    for i, npc in enumerate(NPCS):
        x = x0 + i*(cell+8)
        for j, suffix in enumerate(["_portrait_384.png", "_portrait_talk_384.png"]):
            im = Image.open(os.path.join(ROOT, "portraits", f"npc_{npc}{suffix}")).convert("RGBA")
            bg = Image.new("RGBA", (384, 384), (38, 36, 56, 255)); bg.alpha_composite(im)
            img.paste(bg.convert("RGB").resize((cell, cell)), (x, y + j*(cell+4)))
        heat = Image.open(os.path.join(OUT, "portrait_diff",
                                       f"npc_{npc}_neutral_vs_talk_diff.png"))
        img.paste(heat.resize((cell, cell)), (x, y + 2*(cell+4)))
        df = portraits[npc]["diff"]
        d.text((x, y + 3*(cell+4) + 2), npc.replace("scout_cartographer","scout_cartog.").replace("messenger_boy","messenger"), font=font(15), fill=(245, 238, 220))
        d.text((x, y + 3*(cell+4) + 24), f"diff {df['changed_gt8_pct']}% drift {df['bbox_drift_px'][:2]}",
               font=font(13, False), fill=(185, 180, 205))
    y += 3*(cell+4) + 62
    d.text((24, y), "Read: talk busts are whole-image transform variants (bbox drift -1,-3), not redrawn mouth/expression — see cycle4 report.",
           font=font(18, False), fill=(240, 200, 150)); y += 30
    d.text((24, y), "Candidate only. Neonyne look verdict + Blazium import choice (PNG vs WebP) still pending; device NOT RUN.",
           font=font(18, False), fill=(185, 180, 205))
    p = os.path.join(OUT, "npc_detailed_ch1_cycle4_preview.png")
    img.save(p, optimize=True)
    return p

def main():
    os.makedirs(OUT, exist_ok=True)
    atlases = {}
    for npc in NPCS:
        src = os.path.join(ROOT, "sprites_y368",
                           f"npc_{npc}_8dir_atlas_256x384.png")
        print("atlas", npc, flush=True)
        atlases[npc] = compress_one(src, f"npc_{npc}_8dir_atlas_256x384")
    print("portrait atlas", flush=True)
    portrait_atlas = build_portrait_atlas()
    print("portrait check", flush=True)
    portraits, dupes = portrait_check()
    prev = preview(atlases, portrait_atlas, portraits)
    manifest = {"status": "candidate - QC/Neonyne verdict pending",
                "cycle": 4, "no_main_edits": True,
                "atlases_8dir_y368": atlases,
                "portrait_atlas": portrait_atlas,
                "portraits_neutral_talk": portraits,
                "portrait_duplicates": dupes,
                "preview": "cycle4/npc_detailed_ch1_cycle4_preview.png"}
    with open(os.path.join(OUT, "manifest_cycle4.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    # console summary
    tot_src = sum(a["source_bytes"] for a in atlases.values())
    print(f"\n6 atlases source {tot_src/1048576:.2f} MB")
    for k in ["png_lossless", "webp_lossless", "webp_q92", "png256"]:
        tot = sum(a["variants"][k]["bytes"] for a in atlases.values())
        ps = min(a["variants"][k]["psnr_db"] for a in atlases.values())
        print(f"  {k:14s} {tot/1048576:.2f} MB ({100*tot/tot_src:.1f}%) worst PSNR {ps} dB")
    for npc in NPCS:
        df = portraits[npc]["diff"]
        print(f"  portrait {npc:20s} diff>8 {df['changed_gt8_pct']}% drift {df['bbox_drift_px']} identical={df['identical']}")
    print("dupes", dupes)
    print("preview", prev)

if __name__ == "__main__":
    main()
