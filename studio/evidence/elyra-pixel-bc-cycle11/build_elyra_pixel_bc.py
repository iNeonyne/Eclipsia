#!/usr/bin/env python3
"""Elyra Idle B (ready) + Idle C (gentle) 256x384 pixel CANDIDATES cycle11.

Same-costume variants of the cycle10 Idle A candidate
(studio/evidence/elyra-pixel-candidate-cycle10/): identical costume,
blue chest core, reduced dress gold, ear-disc PLACEHOLDER (disc/fin/none
PENDING), placeholder palette ramps (palette choice PENDING). Pose deltas
only, per the B/C spec table in the cycle10 README.

CANDIDATE ONLY - generated-source cleanup, not hand-authored final art.
User (Neonyne) look verdict required before any integration.
Pixel Snapper BANNED / not used. Unfaker allowed / used.
No git, no workflows/, no asset integration.

Sources (same generated series as Idle A, 1312x1632, dark-grey ground):
  B: ~/workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-b-0-a53ea4a8-e1a3-4d21-94f5-d3e113798f71.webp
  C: ~/workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-c-0-7d73165d-8f8d-4d8c-ba05-4c36b6b820f6.webp
Note: studio/evidence/elyra-pixel-master-cycle10/ holds an earlier B from
a different source (no blue core, pre-lock-change); it is NOT used here so
the A/B/C set is one costume/core/gold/ear state. Reconcile/retire that
master B at look verdict - not decided by this lane.
"""
import collections, json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

OUT = Path(__file__).resolve().parent
TMP = OUT / "_build_tmp"
MEDIA = Path.home() / "workspace/imagine_media"
UNFAKE = Path.home() / "workspace/tools/bin/unfake"
CELL = (256, 384)
FEET_BASELINE = 368
SCALE = "4.58"   # same as Idle A: identical character scale across poses
# PLACEHOLDER RAMPS - identical to cycle10 Idle A (palette PENDING).
PLACEHOLDER_PALETTE = [
    "050508","0B0B10","121218","1A1A22","23232E","2E2E3A","3A3A48","484858",
    "FFFFFF","F2F0EC","E2E0DA","CFCBD4","B8B4C2","9894A6",
    "FFE9D6","FBD9BE","F2C4A0","E0A87E","C98A62","A66A48",
    "2A1450","3E1C74","55249C","6E32B8","8A4BD0","A878E8",
    "4A361C","6E5226","94702F","B88434","D9A84A","F0C96A",
    "4A0812","7A0E1E","B01228","E02848",
    "0A2A66","1166CC","35B6FF","BFEFFF","96C8EB",
    "5A5248","7A6E5E","9A8C78",
]
BG = np.array([21, 20, 25])
BG_TOL = 8
CRIMSON_BRIGHT = (200, 16, 46)   # placeholder crimson, eye emphasis only
CRIMSON_DARK = (110, 11, 30)

POSES = {
    "B": {
        "label": "ready stance (combat)",
        "src": MEDIA / "media-generation-elyra-pixel-sprite-idle-pose-b-0-a53ea4a8-e1a3-4d21-94f5-d3e113798f71.webp",
        "core_xy": (123, 106),   # sternum disc centre, downscaled space
        # Two white shards touch the swung scarf tail and merge into the
        # body component (source boxes x0,y0,x1,y1). Bright neutral pixels
        # inside are removed so visible crystals = the 12 detached ones.
        "merged_shard_boxes": [(1000, 435, 1075, 545), (1085, 525, 1175, 645)],
    },
    "C": {
        "label": "gentle human (dialogue)",
        "src": MEDIA / "media-generation-elyra-pixel-sprite-idle-pose-c-0-7d73165d-8f8d-4d8c-ba05-4c36b6b820f6.webp",
        "core_xy": (127, 103),
        "merged_shard_boxes": [],
    },
}


def unfake(*args):
    r = subprocess.run([str(UNFAKE), *args], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    if r.returncode != 0:
        sys.exit(f"unfake failed: {args}\n{r.stderr}")


def build(pose, cfg):
    print(f"\n=== Idle {pose}: {cfg['label']} ===")
    tmp = TMP / pose
    tmp.mkdir(parents=True, exist_ok=True)
    im = np.array(Image.open(cfg["src"]).convert("RGB")).astype(int)
    R, G, B = im[:, :, 0], im[:, :, 1], im[:, :, 2]

    # 1. Background removal: border flood through bg-like pixels.
    like = (np.abs(im - BG) <= BG_TOL).all(axis=2)
    lab, _ = ndimage.label(like)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(border))

    # 2. Components. Detached white components (white frac > 0.4) are
    #    crystals; dark detached fragments >=50px are dress/hem pieces or
    #    enclosed background pockets and stay with the body (same
    #    alpha-filled-concavity debt as Idle A, documented in README).
    flab, fn = ndimage.label(fg, structure=np.ones((3, 3)))
    sizes = sorted(((int((flab == i).sum()), i) for i in range(1, fn + 1)), reverse=True)
    body_id = sizes[0][1]
    crystal_ids, fragment_ids = [], []
    for s, i in sizes[1:]:
        if s < 50:
            continue
        px = im[flab == i]
        if float((px > 170).all(axis=1).mean()) > 0.4:
            crystal_ids.append((s, i))
        else:
            fragment_ids.append((s, i))
    source_crystals = len(crystal_ids)
    dropped = None
    if len(crystal_ids) > 12:      # C: 13 detached -> drop smallest, as A
        dropped = crystal_ids.pop()  # sizes sorted desc, last = smallest
    assert len(crystal_ids) == 12, f"{pose}: {len(crystal_ids)} detached crystals"
    crystal_mask = np.isin(flab, [i for _, i in crystal_ids])
    body_mask = (flab == body_id) | np.isin(flab, [i for _, i in fragment_ids])
    print(f"body px={sizes[0][0]} crystals={source_crystals}->12 "
          f"dropped={dropped[0] if dropped else 0} dark fragments kept={len(fragment_ids)}")

    # 2b. B only: remove the two scarf-merged shards from the body so the
    #     visible crystal count is exactly 12 (all in the crystal layer).
    merged_removed = 0
    for (x0, y0, x1, y1) in cfg["merged_shard_boxes"]:
        box = np.zeros(body_mask.shape, bool); box[y0:y1, x0:x1] = True
        bright_neutral = (im.min(axis=2) > 80) & (im.max(axis=2) - im.min(axis=2) < 45)
        shard = ndimage.binary_dilation(box & bright_neutral & body_mask, iterations=4) & box
        merged_removed += int((shard & body_mask).sum())
        body_mask &= ~shard
    if merged_removed:
        print(f"merged scarf shards removed px={merged_removed}")

    # 3. Enclosed halo-interior bg pocket removal (as Idle A).
    enclosed = like & ~np.isin(lab, list(border))
    elab, _ = ndimage.label(enclosed)
    pocket = np.zeros_like(body_mask)
    for i, sl in enumerate(ndimage.find_objects(elab), 1):
        if sl[0].start < 140 and sl[0].stop <= 160 and int((elab[sl] == i).sum()) > 500:
            pocket |= elab == i
    body_mask &= ~pocket
    print(f"halo-interior pocket removed px={int(pocket.sum())}")

    # 4. Halo mock layer: gold ring above ear units, hair excluded.
    gold = (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15)
    gold[141:, :] = False
    halo_mask = ndimage.binary_dilation(gold, iterations=5) & body_mask
    halo_mask[146:, :] = False
    halo_mask &= ~((R > 170) & (G > 170) & (B > 170))
    body_only = body_mask & ~halo_mask
    print(f"halo source px={int(halo_mask.sum())}")

    def save_rgba(mask, name):
        rgba = np.dstack([im.astype(np.uint8), (mask * 255).astype(np.uint8)])
        Image.fromarray(rgba).save(tmp / name)

    save_rgba(body_mask | crystal_mask, "keyed_composite.png")
    save_rgba(body_only, "keyed_body.png")
    save_rgba(halo_mask, "keyed_halo.png")
    save_rgba(crystal_mask, "keyed_crystals.png")

    # 5. Unfaker downscale (dominant, same scale as A) + quantize to the
    #    identical placeholder ramp palette.
    for name in ["composite", "body", "halo", "crystals"]:
        unfake("downscale", "--scale", SCALE, "-m", "dominant", "--no-elastic",
               "-o", str(tmp / f"down_{name}.png"), str(tmp / f"keyed_{name}.png"))
    unfake("quantize", "--palette", str(OUT / "palette-placeholder-ramps.txt"),
           "-o", str(tmp / "q_composite.png"),
           "--manifest", str(OUT / f"quantize-manifest-{pose}.json"),
           str(tmp / "down_composite.png"))
    comp = np.array(Image.open(tmp / "q_composite.png").convert("RGBA")).astype(int)
    pre = np.array(Image.open(tmp / "down_composite.png").convert("RGBA")).astype(int)

    # 6. Crimson eye emphasis (same eye box as A; heads are aligned).
    eye_box = np.zeros(comp.shape[:2], bool); eye_box[46:57, 116:148] = True
    eye = eye_box & (comp[:, :, 3] > 128) & (pre[:, :, 0] > 90) \
        & (pre[:, :, 0] > pre[:, :, 1] + 70) & (pre[:, :, 0] > pre[:, :, 2] + 50)
    bright = eye & (pre[:, :, 0] >= 150)
    comp[bright, :3] = CRIMSON_BRIGHT
    comp[eye & ~bright, :3] = CRIMSON_DARK
    print(f"crimson eye px restored={int(eye.sum())} (bright={int(bright.sum())})")

    # 7. Lock state identical to Idle A: blue chest core over sternum disc,
    #    dress gold reduced (halo/ear gold untouched; ear disc placeholder).
    R, G, B, A = comp[:, :, 0], comp[:, :, 1], comp[:, :, 2], comp[:, :, 3]
    gold = (A > 128) & (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15) & (G > B + 45)
    dress = np.zeros(comp.shape[:2], bool); dress[89:, :] = True
    dress_gold_before = int((gold & dress).sum())
    dim = gold & dress & (R < 205)
    comp[dim, :3] = (74, 54, 28)            # placeholder dark bronze
    keep_gold = gold & dress & (R >= 205)
    comp[keep_gold, :3] = (176, 132, 52)    # placeholder muted antique gold
    cx, cy = cfg["core_xy"]
    yy, xx = np.mgrid[0:comp.shape[0], 0:comp.shape[1]]
    dist = np.sqrt((xx - cx) ** 2 + ((yy - cy) * 1.25) ** 2)
    core = (A > 128) & (dist <= 5.5)
    comp[core & (dist > 3.5), :3] = (17, 102, 204)
    comp[core & (dist <= 3.5) & (dist > 1.8), :3] = (53, 182, 255)
    comp[core & (dist <= 1.8), :3] = (191, 239, 255)
    glow = (A > 128) & (dist > 5.5) & (dist <= 8.5) & (R > 170) & (G > 170)
    comp[glow, :3] = (150, 200, 235)
    R, G, B = comp[:, :, 0], comp[:, :, 1], comp[:, :, 2]
    gold_after = (A > 128) & (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15) & (G > B + 45)
    dress_gold_after = int((gold_after & dress).sum())
    blue_core_px = int(core.sum() + glow.sum())
    print(f"dress gold {dress_gold_before}->{dress_gold_after}px, blue core+glow {blue_core_px}px")

    # 8. Layer split at final resolution from downscaled layer alphas.
    def alpha(name):
        a = np.array(Image.open(tmp / f"down_{name}.png").convert("RGBA"))[:, :, 3] > 128
        out = np.zeros(comp.shape[:2], bool)
        h, w = min(a.shape[0], out.shape[0]), min(a.shape[1], out.shape[1])
        out[:h, :w] = a[:h, :w]
        return out
    m_halo, m_crys = alpha("halo"), alpha("crystals")
    opaque = comp[:, :, 3] > 128
    m_halo = ndimage.binary_dilation(m_halo, iterations=1) & opaque
    m_crys = ndimage.binary_dilation(m_crys, iterations=2) & opaque & ~m_halo
    m_body = opaque & ~m_halo & ~m_crys

    # 9. Place into 256x384: feet baseline 368, content centred in x.
    ys, xs = np.where(opaque)
    dx = (CELL[0] - (xs.max() - xs.min() + 1)) // 2 - xs.min()
    dy = FEET_BASELINE - ys.max()
    print(f"content bbox x{xs.min()}-{xs.max()} y{ys.min()}-{ys.max()} offset dx={dx} dy={dy}")

    def place(mask, name):
        src = np.zeros_like(comp, np.uint8)
        src[mask] = comp[mask].astype(np.uint8)
        layer_img = Image.new("RGBA", CELL, (0, 0, 0, 0))
        layer_img.paste(Image.fromarray(src), (int(dx), int(dy)))
        layer_img.save(OUT / name)
        return layer_img

    p = f"elyra_idle{pose}"
    composite = place(opaque, f"{p}_candidate_256x384.png")
    body = place(m_body, f"{p}_body_256x384.png")
    halo = place(m_halo, f"{p}_halo_256x384.png")
    crystals = place(m_crys, f"{p}_crystals12_256x384.png")

    # Layer reconstruction must equal composite exactly.
    recon = Image.new("RGBA", CELL, (0, 0, 0, 0))
    for layer in (body, crystals, halo):
        recon.alpha_composite(layer)
    assert np.array_equal(np.array(recon), np.array(composite)), f"{pose} layer recon mismatch"

    # 10. Previews.
    dark = Image.new("RGBA", CELL, (21, 20, 25, 255)); dark.alpha_composite(composite)
    dark.convert("RGB").save(OUT / f"preview_{pose}_dark_1x.png")
    dark.resize((512, 768), Image.NEAREST).convert("RGB").save(OUT / f"preview_{pose}_dark_2x.png")
    chk = Image.new("RGBA", CELL, (255, 255, 255, 255)); d = ImageDraw.Draw(chk)
    for y in range(0, CELL[1], 16):
        for x in range(0, CELL[0], 16):
            if (x // 16 + y // 16) % 2:
                d.rectangle([x, y, x + 15, y + 15], fill=(170, 170, 170, 255))
    chk.alpha_composite(composite); chk.convert("RGB").save(OUT / f"preview_{pose}_checkerboard.png")
    sheet = Image.new("RGB", (CELL[0] * 3, CELL[1]), (21, 20, 25))
    for i, layer in enumerate([body, halo, crystals]):
        tile = Image.new("RGBA", CELL, (21, 20, 25, 255)); tile.alpha_composite(layer)
        sheet.paste(tile.convert("RGB"), (i * CELL[0], 0))
    sheet.save(OUT / f"preview_{pose}_layers_dark.png")

    # 11. Metrics.
    arr = np.array(composite).astype(int)
    op = arr[:, :, 3] > 128
    cols = collections.Counter(map(tuple, arr[op][:, :3].tolist()))
    R, G, B, A = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    def pct(m): return round(100 * float(m.sum()) / float(op.sum()), 2)
    clab, cn = ndimage.label(np.array(crystals)[:, :, 3] > 128, structure=np.ones((3, 3)))
    csizes = sorted((int((clab == i).sum()) for i in range(1, cn + 1)), reverse=True)
    ys, xs = np.where(op)
    # crystal orbit split L/R of cell centre, for spec comparison
    cys, cxs = np.where(np.array(crystals)[:, :, 3] > 128)
    metrics = {
        "candidate": f"{p}_candidate_256x384.png",
        "pose": f"Idle {pose} - {cfg['label']}",
        "status": "CANDIDATE ONLY - generated-source cleanup, not hand-authored final; user look verdict required",
        "palette": "PLACEHOLDER ramps identical to cycle10 Idle A - palette choice pending, not final",
        "ear_unit": "PENDING (disc/fin/none) - source gold disc kept as placeholder only, NOT locked",
        "source": str(cfg["src"]).replace(str(Path.home()), "~"),
        "cell": list(CELL), "bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
        "feet_baseline": int(ys.max()), "opaque_px": int(op.sum()),
        "semi_transparent_px": int(((A > 0) & (A < 255)).sum()),
        "opaque_colours": len(cols),
        "purple_pct_validator_def": pct(op & (R > 50) & (B > R + 10) & (B > G + 30) & (R > G)),
        "white_pct": pct(op & (R > 200) & (G > 200) & (B > 200)),
        "navy_px": int((op & (B >= 50) & (B > R + 25) & (B > G + 15) & (R < 100) & (G < 120) & (R <= G + 10)).sum()),
        "blue_px": int((op & (B > 100) & (B > R + 40) & (B > G + 25) & (R <= G + 10)).sum()),
        "crimson_eye_px": int(eye.sum()),
        "blue_core_plus_glow_px": blue_core_px,
        "dress_gold_px_before": dress_gold_before,
        "dress_gold_px_after": dress_gold_after,
        "layer_px": {"body": int(m_body.sum()), "halo": int(m_halo.sum()),
                     "crystals12": int(m_crys.sum())},
        "layer_reconstruction_equals_composite": True,
        "crystal_components_ge5px": len([s for s in csizes if s >= 5]),
        "crystal_component_sizes": csizes,
        "crystal_px_left_of_centre": int((cxs < CELL[0] // 2).sum()),
        "crystal_px_right_of_centre": int((cxs >= CELL[0] // 2).sum()),
        "source_detached_crystals_found": source_crystals,
        "source_smallest_crystal_dropped_px": int(dropped[0]) if dropped else 0,
        "merged_scarf_shard_px_removed": merged_removed,
        "dark_fragments_kept_with_body": len(fragment_ids),
        "unfaker": {"downscale_scale": float(SCALE), "downscale_method": "dominant",
                    "quantize": "fixed placeholder ramp palette identical to Idle A (44 colours, palette pending)"},
        "pixel_snapper": "BANNED - not used",
        "_colours": cols,
    }
    return composite, metrics


def main():
    TMP.mkdir(exist_ok=True)
    (OUT / "palette-placeholder-ramps.txt").write_text(
        "".join(f"#{c}\n" for c in PLACEHOLDER_PALETTE))
    results = {pose: build(pose, cfg) for pose, cfg in POSES.items()}

    # A|B|C contact sheet at 2x (A read from cycle10, reference only).
    a_path = OUT.parent / "elyra-pixel-candidate-cycle10" / "elyra_idleA_candidate_256x384.png"
    tiles = []
    for label, img in [("A regal (cycle10)", Image.open(a_path).convert("RGBA")),
                       ("B ready (cycle11)", results["B"][0]),
                       ("C gentle (cycle11)", results["C"][0])]:
        tile = Image.new("RGBA", CELL, (21, 20, 25, 255)); tile.alpha_composite(img)
        tile = tile.resize((512, 768), Image.NEAREST).convert("RGB")
        d = ImageDraw.Draw(tile)
        d.rectangle([0, 0, 250, 22], fill=(0, 0, 0))
        d.text((8, 6), label + "  CANDIDATE", fill=(255, 220, 120))
        tiles.append(tile)
    sheet = Image.new("RGB", (512 * 3, 768), (21, 20, 25))
    for i, t in enumerate(tiles):
        sheet.paste(t, (i * 512, 0))
    sheet.save(OUT / "preview_ABC_dark_2x.png")

    # Combined placeholder palette sheet + json (B union C).
    union = collections.Counter()
    for _, m in results.values():
        union.update(m.pop("_colours"))
    sw = Image.new("RGB", (512, 64 + 32 * ((len(union) + 7) // 8)), (30, 30, 34))
    d = ImageDraw.Draw(sw)
    d.text((10, 8), "PLACEHOLDER PALETTE - PENDING USER CHOICE - NOT FINAL", fill=(255, 220, 120))
    d.text((10, 26), f"{len(union)} opaque colours B+C union (<=64)  same ramps as Idle A", fill=(230, 230, 230))
    for i, (c, n) in enumerate(union.most_common()):
        x, y = 10 + (i % 8) * 62, 52 + (i // 8) * 32
        d.rectangle([x, y, x + 24, y + 24], fill=c, outline=(200, 200, 200))
        d.text((x + 27, y + 6), str(n), fill=(220, 220, 220))
    sw.save(OUT / "palette_placeholder_sheet.png")
    (OUT / "palette-placeholder.json").write_text(json.dumps({
        "status": "PLACEHOLDER - palette choice pending with user, NOT final; identical ramps to cycle10 Idle A",
        "union_opaque_colour_count_BC": len(union),
        "colours_by_pixel_count_BC_union": [{"hex": "#%02x%02x%02x" % c, "px": n}
                                            for c, n in union.most_common()],
    }, indent=2))

    metrics = {
        "status": "CANDIDATES ONLY - user look verdict required; palette + ear unit pending",
        "idleA_reference_cycle10": {"bbox": [10, 29, 244, 368], "opaque_px": 24932,
                                    "opaque_colours": 43, "purple_pct": 7.71,
                                    "dress_gold_px_after": 209, "blue_core_plus_glow_px": 134},
        "poses": {pose: m for pose, (_, m) in results.items()},
    }
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))
    shutil.rmtree(TMP)


if __name__ == "__main__":
    main()
