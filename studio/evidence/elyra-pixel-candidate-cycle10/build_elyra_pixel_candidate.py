#!/usr/bin/env python3
"""Elyra Idle A 256x384 pixel CANDIDATE cycle10 — generated-source cleanup.

NOT hand-authored final art. Palette is a PLACEHOLDER ramp set extracted by
quantize (palette choice still pending with the user); every colour here is
provisional. Pixel Snapper BANNED / not used. Unfaker allowed / used for
downscale + quantize. No git, no workflows/, no asset integration.

Sources:
  Idle A (primary): ~/workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-a-0-29f5ac97-812c-49ca-813c-b0ca8a9e6ea2.webp (1312x1632, dark-grey bg)
  Master (reference only, costume cross-check):
    ~/workspace/imagine_media/media-generation-edit-first-image-remove-the-ce-0-4c091db7-f21c-47d8-82a1-5b0e058c58d4.webp
"""
import collections, json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

OUT = Path(__file__).resolve().parent
TMP = OUT / "_build_tmp"
IDLE_A = Path.home() / "workspace/imagine_media/media-generation-elyra-pixel-sprite-idle-pose-a-0-29f5ac97-812c-49ca-813c-b0ca8a9e6ea2.webp"
UNFAKE = Path.home() / "workspace/tools/bin/unfake"
CELL = (256, 384)
FEET_BASELINE = 368
SCALE = "4.58"          # unfake detect = 4; 4.58 fits content 235x340 in cell
# PLACEHOLDER RAMPS (palette choice PENDING with user - not final colours).
# Fixed palette quantize: deterministic, keeps skin pale / dress true-black.
# Ramps: black 8, hair-white 6, skin 6, purple 6, gold 6, crimson 4,
# blue-core 5, misc grey-brown 3 = 44; + bronze/muted-gold/crimson post
# tones (some already in ramps) => total <=64.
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
BG = np.array([21, 20, 25])   # Idle A flat dark-grey ground (border median)
BG_TOL = 8
# PLACEHOLDER crimson ramp (palette pending) — eye emphasis only
CRIMSON_BRIGHT = (200, 16, 46)
CRIMSON_DARK = (110, 11, 30)


def unfake(*args):
    r = subprocess.run([str(UNFAKE), *args], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    if r.returncode != 0:
        sys.exit(f"unfake failed: {args}\n{r.stderr}")


def main():
    TMP.mkdir(exist_ok=True)
    im = np.array(Image.open(IDLE_A).convert("RGB")).astype(int)
    R, G, B = im[:, :, 0], im[:, :, 1], im[:, :, 2]

    # 1. Background removal: border flood through bg-like pixels.
    like = (np.abs(im - BG) <= BG_TOL).all(axis=2)
    lab, _ = ndimage.label(like)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(border))

    # 2. Components: body(+halo touching hair) + crystals. Source has 13
    #    detached crystals; drop the smallest -> exactly 12.
    flab, fn = ndimage.label(fg, structure=np.ones((3, 3)))
    sizes = sorted(((int((flab == i).sum()), i) for i in range(1, fn + 1)), reverse=True)
    body_id, crystal_ids = sizes[0][1], [i for _, i in sizes[1:13]]
    dropped = sizes[13]
    crystal_mask = np.isin(flab, crystal_ids)
    body_mask = flab == body_id
    # Enclosed halo-interior bg pocket (not border-connected, so flood kept
    # it): remove the bg-like enclosed component above the hair. Other
    # enclosed dark areas are dress shading at bg-like values and are kept;
    # alpha-filled concavities are documented cleanup debt in README.
    enclosed = like & ~np.isin(lab, list(border))
    elab, _ = ndimage.label(enclosed)
    pocket = np.zeros_like(body_mask)
    for i, sl in enumerate(ndimage.find_objects(elab), 1):
        if sl[0].start < 140 and sl[0].stop <= 160 and int((elab[sl] == i).sum()) > 500:
            pocket |= elab == i
    body_mask &= ~pocket
    print(f"halo-interior pocket removed px={int(pocket.sum())}")
    print(f"body px={sizes[0][0]} crystals kept=12 dropped smallest crystal px={dropped[0]}")

    # 3. Halo mock layer: gold ring pixels above the ear units (y<=140),
    #    dilated to keep its dark outline, white hair excluded.
    gold = (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15)
    gold[141:, :] = False
    halo_mask = ndimage.binary_dilation(gold, iterations=5) & body_mask
    halo_mask[146:, :] = False
    halo_mask &= ~((R > 170) & (G > 170) & (B > 170))   # never steal hair
    body_only = body_mask & ~halo_mask
    print(f"halo source px={halo_mask.sum()}")

    def save_rgba(mask, name):
        rgba = np.dstack([im.astype(np.uint8), (mask * 255).astype(np.uint8)])
        Image.fromarray(rgba).save(TMP / name)

    save_rgba(body_mask | crystal_mask, "keyed_composite.png")
    save_rgba(body_only, "keyed_body.png")
    save_rgba(halo_mask, "keyed_halo.png")
    save_rgba(crystal_mask, "keyed_crystals.png")

    # 4. Unfaker downscale (dominant) composite + layer masks, same scale.
    for name in ["composite", "body", "halo", "crystals"]:
        unfake("downscale", "--scale", SCALE, "-m", "dominant", "--no-elastic",
               "-o", str(TMP / f"down_{name}.png"), str(TMP / f"keyed_{name}.png"))
    # 5. Unfaker quantize composite to PLACEHOLDER ramp palette (<=64 total).
    (OUT / "palette-placeholder-ramps.txt").write_text(
        "".join(f"#{c}\n" for c in PLACEHOLDER_PALETTE))
    unfake("quantize", "--palette", str(OUT / "palette-placeholder-ramps.txt"),
           "-o", str(TMP / "q_composite.png"),
           "--manifest", str(OUT / "quantize-manifest.json"), str(TMP / "down_composite.png"))

    comp = np.array(Image.open(TMP / "q_composite.png").convert("RGBA")).astype(int)
    pre = np.array(Image.open(TMP / "down_composite.png").convert("RGBA")).astype(int)

    # 6. Crimson eye emphasis: quantize merges the tiny crimson eyes into
    #    browns; restore placeholder crimson where pre-quantize pixels in
    #    the eye box were strongly crimson.
    eye_box = np.zeros(comp.shape[:2], bool); eye_box[46:57, 120:146] = True
    eye = eye_box & (comp[:, :, 3] > 128) & (pre[:, :, 0] > 90) \
        & (pre[:, :, 0] > pre[:, :, 1] + 70) & (pre[:, :, 0] > pre[:, :, 2] + 50)
    bright = eye & (pre[:, :, 0] >= 150)
    comp[bright, :3] = CRIMSON_BRIGHT
    comp[eye & ~bright, :3] = CRIMSON_DARK
    print(f"crimson eye px restored={int(eye.sum())} (bright={int(bright.sum())})")

    # 6b. LOCK CHANGE 2026-12-28: no-blue rule REMOVED (blue allowed);
    #     small glowing BLUE chest core approved (supersedes no-chest-core);
    #     dress gold reduced; ear unit (disc/fin/none) PENDING - candidate
    #     keeps source disc as placeholder only, NOT locked. Palette still
    #     pending: core/bronze tones below are placeholder ramp entries.
    #     NOTE: sprite_validator.py still enforces the old no-blue law, so
    #     it will FAIL this candidate on the blue core alone until updated.
    # Coordinates here are downscaled-composite space (286x356); final cell
    # offset dx=-8, dy=+21 is applied at placement (step 8).
    R, G, B, A = comp[:, :, 0], comp[:, :, 1], comp[:, :, 2], comp[:, :, 3]
    gold = (A > 128) & (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15) & (G > B + 45)
    dress = np.zeros(comp.shape[:2], bool); dress[89:, :] = True  # below ear units
    dress_gold_before = int((gold & dress).sum())
    # Reduce dress gold: dimmer gold -> dark antique bronze placeholder;
    # brightest gold kept but muted. Halo + ear-unit gold untouched.
    dim = gold & dress & (R < 205)
    comp[dim, :3] = (74, 54, 28)            # placeholder dark bronze
    keep_gold = gold & dress & (R >= 205)
    comp[keep_gold, :3] = (176, 132, 52)    # placeholder muted antique gold
    # Blue chest core over the sternum gold disc (centre ~x124,y103 here).
    yy, xx = np.mgrid[0:comp.shape[0], 0:comp.shape[1]]
    dist = np.sqrt((xx - 124) ** 2 + ((yy - 103) * 1.25) ** 2)
    core = (A > 128) & (dist <= 5.5)
    comp[core & (dist > 3.5), :3] = (17, 102, 204)     # placeholder core edge
    comp[core & (dist <= 3.5) & (dist > 1.8), :3] = (53, 182, 255)  # core mid
    comp[core & (dist <= 1.8), :3] = (191, 239, 255)   # glowing centre
    glow = (A > 128) & (dist > 5.5) & (dist <= 8.5) & (R > 170) & (G > 170)
    comp[glow, :3] = (150, 200, 235)        # placeholder glow spill on sternum
    R, G, B = comp[:, :, 0], comp[:, :, 1], comp[:, :, 2]
    gold_after = (A > 128) & (R > 90) & (G > 50) & (B < R - 40) & (R > G + 15) & (G > B + 45)
    dress_gold_after = int((gold_after & dress).sum())
    blue_core_px = int(core.sum() + glow.sum())
    print(f"dress gold {dress_gold_before}->{dress_gold_after}px, blue core+glow {blue_core_px}px")

    # 7. Layer split at final resolution from downscaled layer alphas.
    def alpha(name):
        # Unfaker output dims can differ by 1px per layer (grid rounding);
        # origin is top-left in all cases, so pad/crop to composite shape.
        a = np.array(Image.open(TMP / f"down_{name}.png").convert("RGBA"))[:, :, 3] > 128
        out = np.zeros(comp.shape[:2], bool)
        h, w = min(a.shape[0], out.shape[0]), min(a.shape[1], out.shape[1])
        out[:h, :w] = a[:h, :w]
        return out
    m_halo, m_crys = alpha("halo"), alpha("crystals")
    opaque = comp[:, :, 3] > 128
    # Dilate layer masks slightly so downscale edge pixels of the detached
    # crystals/halo are not stranded as specks in the body layer.
    m_halo = ndimage.binary_dilation(m_halo, iterations=1) & opaque
    m_crys = ndimage.binary_dilation(m_crys, iterations=2) & opaque & ~m_halo
    m_body = opaque & ~m_halo & ~m_crys

    # 8. Place into 256x384 cell: feet baseline 368, content centred in x.
    ys, xs = np.where(opaque)
    dx = (CELL[0] - (xs.max() - xs.min() + 1)) // 2 - xs.min()
    dy = FEET_BASELINE - ys.max()
    print(f"content bbox x{xs.min()}-{xs.max()} y{ys.min()}-{ys.max()} offset dx={dx} dy={dy}")

    def place(mask, name):
        layer = np.zeros((CELL[1], CELL[0], 4), np.uint8)
        src = np.zeros_like(comp, np.uint8)
        src[mask] = comp[mask].astype(np.uint8)
        img = Image.fromarray(src)
        layer_img = Image.new("RGBA", CELL, (0, 0, 0, 0))
        layer_img.paste(img, (int(dx), int(dy)))
        layer_img.save(OUT / name)
        return layer_img

    composite = place(opaque, "elyra_idleA_candidate_256x384.png")
    body = place(m_body, "elyra_idleA_body_256x384.png")
    halo = place(m_halo, "elyra_idleA_halo_256x384.png")
    crystals = place(m_crys, "elyra_idleA_crystals12_256x384.png")

    # 9. Previews (dark ground, checkerboard transparency proof, layers).
    dark = Image.new("RGBA", CELL, (21, 20, 25, 255)); dark.alpha_composite(composite)
    dark.convert("RGB").save(OUT / "preview_dark_1x.png")
    dark.resize((512, 768), Image.NEAREST).convert("RGB").save(OUT / "preview_dark_2x.png")
    chk = Image.new("RGBA", CELL, (255, 255, 255, 255)); d = ImageDraw.Draw(chk)
    for y in range(0, CELL[1], 16):
        for x in range(0, CELL[0], 16):
            if (x // 16 + y // 16) % 2:
                d.rectangle([x, y, x + 15, y + 15], fill=(170, 170, 170, 255))
    chk.alpha_composite(composite); chk.convert("RGB").save(OUT / "preview_checkerboard.png")
    sheet = Image.new("RGB", (CELL[0] * 3, CELL[1]), (21, 20, 25))
    for i, layer in enumerate([body, halo, crystals]):
        tile = Image.new("RGBA", CELL, (21, 20, 25, 255)); tile.alpha_composite(layer)
        sheet.paste(tile.convert("RGB"), (i * CELL[0], 0))
    sheet.save(OUT / "preview_layers_dark.png")  # body | halo | crystals12

    # 10. Placeholder palette sheet (labelled — palette choice PENDING).
    arr = np.array(composite).astype(int)
    op = arr[:, :, 3] > 128
    cols = collections.Counter(map(tuple, arr[op][:, :3].tolist()))
    sw = Image.new("RGB", (512, 64 + 32 * ((len(cols) + 7) // 8)), (30, 30, 34))
    d = ImageDraw.Draw(sw)
    d.text((10, 8), "PLACEHOLDER PALETTE - PENDING USER CHOICE - NOT FINAL", fill=(255, 220, 120))
    d.text((10, 26), f"{len(cols)} opaque colours (<=64)  placeholder ramps + core/crimson", fill=(230, 230, 230))
    for i, (c, n) in enumerate(cols.most_common()):
        x, y = 10 + (i % 8) * 62, 52 + (i // 8) * 32
        d.rectangle([x, y, x + 24, y + 24], fill=c, outline=(200, 200, 200))
        d.text((x + 27, y + 6), str(n), fill=(220, 220, 220))
    sw.save(OUT / "palette_placeholder_sheet.png")
    (OUT / "palette-placeholder.json").write_text(json.dumps({
        "status": "PLACEHOLDER - palette choice pending with user, NOT final",
        "opaque_colour_count": len(cols),
        "colours_by_pixel_count": [{"hex": "#%02x%02x%02x" % c, "px": n}
                                   for c, n in cols.most_common()],
    }, indent=2))

    # 11. Metrics.
    R, G, B, A = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    def pct(m): return round(100 * float(m.sum()) / float(op.sum()), 2)
    clab, cn = ndimage.label(np.array(crystals)[:, :, 3] > 128, structure=np.ones((3, 3)))
    csizes = sorted((int((clab == i).sum()) for i in range(1, cn + 1)), reverse=True)
    ys, xs = np.where(op)
    metrics = {
        "candidate": "elyra_idleA_candidate_256x384.png",
        "status": "CANDIDATE ONLY - generated-source cleanup, not hand-authored final; user look verdict required",
        "palette": "PLACEHOLDER ramps (fixed 44-colour ramp palette, palette-placeholder-ramps.txt) - palette choice pending, not final",
        "cell": list(CELL), "bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
        "feet_baseline": int(ys.max()), "opaque_px": int(op.sum()),
        "semi_transparent_px": int(((A > 0) & (A < 255)).sum()),
        "opaque_colours": len(cols),
        "purple_pct_validator_def": pct(op & (R > 50) & (B > R + 10) & (B > G + 30) & (R > G)),
        "white_pct": pct(op & (R > 200) & (G > 200) & (B > 200)),
        "navy_px": int((op & (B >= 50) & (B > R + 25) & (B > G + 15) & (R < 100) & (G < 120) & (R <= G + 10)).sum()),
        "blue_px": int((op & (B > 100) & (B > R + 40) & (B > G + 25) & (R <= G + 10)).sum()),
        "crimson_eye_px": int(eye.sum()),
        "lock_change_2026_12_28": {
            "blue": "ALLOWED - no-blue rule removed by user",
            "chest_core": "small glowing BLUE core approved (supersedes no-chest-core); placeholder blue ramp, palette pending",
            "blue_core_plus_glow_px": blue_core_px,
            "dress_gold_px_before": dress_gold_before,
            "dress_gold_px_after": dress_gold_after,
            "ear_unit": "PENDING (disc/fin/none) - candidate shows source disc as placeholder only, NOT locked",
            "validator_note": "sprite_validator.py still enforces superseded no-blue law; expect FAIL on blue core only until validator updated",
        },
        "layer_px": {"body": int(m_body.sum()), "halo": int(m_halo.sum()),
                     "crystals12": int(m_crys.sum())},
        "crystal_components": len([s for s in csizes if s >= 5]),
        "crystal_component_sizes": csizes,
        "source_crystals_found": 13, "source_smallest_crystal_dropped_px": int(dropped[0]),
        "unfaker": {"detect_scale": 4, "downscale_scale": float(SCALE),
                    "downscale_method": "dominant", "quantize": "fixed placeholder ramp palette (44 colours, palette pending)"},
        "pixel_snapper": "BANNED - not used",
    }
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))
    shutil.rmtree(TMP)


if __name__ == "__main__":
    main()
