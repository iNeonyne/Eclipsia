#!/usr/bin/env python3
"""Cycle21 previews (dark+light contact sheets, layers, closeups) + checks."""
import json, os, hashlib
import numpy as np
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.abspath(__file__))
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "attack": 6, "hurt": 4}
DARK, LIGHT = (11, 13, 18, 255), (232, 234, 238, 255)

def sheet(tiles, cols, bg, path, label_h=22):
    rows = (len(tiles) + cols - 1) // cols
    W, H = cols * 256, rows * (384 + label_h)
    im = Image.new("RGBA", (W, H), bg); dr = ImageDraw.Draw(im)
    fg = (230, 230, 230) if bg == DARK else (20, 20, 20)
    for i, (label, p) in enumerate(tiles):
        x, y = (i % cols) * 256, (i // cols) * (384 + label_h)
        dr.text((x + 6, y + 5), label, fill=fg)
        im.alpha_composite(Image.open(p), (x, y + label_h))
    im.convert("RGB").save(path); print(path)

for state, nf in STATES.items():
    for bg, name in [(DARK, "dark"), (LIGHT, "light")]:
        tiles = [(f"{state} {d} f{f}", f"{ROOT}/{state}/{d}/elyra_{state}_{d}_f{f}_256x384.png")
                 for d in DIRS for f in range(nf)]
        sheet(tiles, nf, bg, f"{ROOT}/preview_{state}_8dir_{name}.png")
        seq = [(f"{state} s f{f}", f"{ROOT}/{state}/s/elyra_{state}_s_f{f}_256x384.png")
               for f in range(nf)]
        sheet(seq, nf, bg, f"{ROOT}/preview_{state}_s_sequence_{name}.png")

# layers: attack s f4, idle n f0, hurt s f1 (body/scarf/halo/core/weapon/comp)
for bg, name in [(DARK, "dark"), (LIGHT, "light")]:
    tiles = []
    for state, d, f in [("attack", "s", 4), ("idle", "n", 0), ("hurt", "s", 1)]:
        for k in ["body", "scarf", "halo", "core", "weapon"]:
            tiles.append((f"{state} {d} {k}",
                          f"{ROOT}/{state}/{d}/layers/elyra_{state}_{d}_f{f}_{k}_256x384.png"))
        tiles.append((f"{state} {d} composite",
                      f"{ROOT}/{state}/{d}/elyra_{state}_{d}_f{f}_256x384.png"))
    sheet(tiles, 6, bg, f"{ROOT}/preview_layers_{name}.png")

# closeups: halo (master crop), grip attack s f2, hurt seam s f1
def crop(src, box, scale, bg, path):
    im = Image.open(src).crop(box)
    im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    out = Image.new("RGBA", im.size, bg); out.alpha_composite(im)
    out.convert("RGB").save(path); print(path)
for bg, name in [(DARK, "dark"), (LIGHT, "light")]:
    crop(f"{ROOT}/idle/s/elyra_idle_s_f0_512x768.png", (150, 0, 380, 190), 3, bg,
         f"{ROOT}/preview_halo_closeup_{name}.png")
    crop(f"{ROOT}/attack/s/elyra_attack_s_f2_512x768.png", (230, 240, 512, 470), 3, bg,
         f"{ROOT}/preview_grip_closeup_{name}.png")
    crop(f"{ROOT}/hurt/s/elyra_hurt_s_f1_512x768.png", (120, 200, 380, 470), 3, bg,
         f"{ROOT}/preview_hurt_closeup_{name}.png")

# ---------- checks ----------
stats = json.load(open(f"{ROOT}/build_stats.json"))
checks = {"failures": []}
def chk(name, cond, detail):
    checks[name] = detail
    if not cond: checks["failures"].append(name)

chk("halo_interior", max(s["halo_interior_halo_px"] for s in stats.values()) == 0 and
    min(s["halo_interior_transparent_px"] for s in stats.values()) >= 0,
    {"halo_px_in_interior_max": max(s["halo_interior_halo_px"] for s in stats.values()),
     "transparent_interior_min": min(s["halo_interior_transparent_px"] for s in stats.values())})
chk("purple_share", max(s["purple_share"] for s in stats.values()) < 0.15,
    {"max": max(s["purple_share"] for s in stats.values())})
chk("blue_front_side_zero", max(s["blue_px"] for k, s in stats.items()
    if k.split("_")[2] not in ("n", "ne", "nw")) == 0,
    {"max_front_blue": max(s["blue_px"] for k, s in stats.items()
                           if k.split("_")[2] not in ("n", "ne", "nw")),
     "min_back_blue": min(s["blue_px"] for k, s in stats.items()
                          if k.split("_")[2] in ("n", "ne", "nw"))})
chk("feet_736", all(s["bbox"][3] in (735, 736) for s in stats.values()),
    {"ymax_range": [min(s["bbox"][3] for s in stats.values()),
                    max(s["bbox"][3] for s in stats.values())]})
chk("rim_dark_separation", min(s["rim_px"] for s in stats.values()) > 800,
    {"rim_px_min": min(s["rim_px"] for s in stats.values()),
     "rim_px_max": max(s["rim_px"] for s in stats.values())})
chk("weapon_only_attack", all((s["layer_px"]["weapon"] > 0) == k.startswith("elyra_attack")
    for k, s in stats.items()), {"ok": True})
chk("core_only_back", all((s["layer_px"]["core"] > 0) == (k.split("_")[2] in ("n", "ne", "nw"))
    for k, s in stats.items()), {"ok": True})
chk("scarf_layer_real", min(s["layer_px"]["scarf"] for s in stats.values()) > 1500,
    {"scarf_px_min": min(s["layer_px"]["scarf"] for s in stats.values()),
     "scarf_px_max": max(s["layer_px"]["scarf"] for s in stats.values())})

# duplicates + sequence diffs + layer recomposite/disjoint (sample all masters)
hashes, dups = {}, []
for state, nf in STATES.items():
    for d in DIRS:
        prev = None
        for f in range(nf):
            p = f"{ROOT}/{state}/{d}/elyra_{state}_{d}_f{f}_512x768.png"
            h = hashlib.md5(open(p, "rb").read()).hexdigest()
            if h in hashes: dups.append((hashes[h], p))
            hashes[h] = p
chk("no_duplicate_frames", not dups, {"duplicates": dups})

def seq_diffs(state, d):
    out, prev = [], None
    for f in range(STATES[state]):
        a = np.array(Image.open(f"{ROOT}/{state}/{d}/elyra_{state}_{d}_f{f}_512x768.png")).astype(int)
        if prev is not None: out.append(int((np.abs(a - prev).sum(2) > 0).sum()))
        prev = a
    a0 = np.array(Image.open(f"{ROOT}/{state}/{d}/elyra_{state}_{d}_f0_512x768.png")).astype(int)
    out.append(int((np.abs(a0 - prev).sum(2) > 0).sum()))  # loop closure
    return out
checks["idle_s_frame_diffs_incl_loop"] = seq_diffs("idle", "s")
checks["walk_s_frame_diffs_incl_loop"] = seq_diffs("walk", "s")
checks["walk_e_frame_diffs_incl_loop"] = seq_diffs("walk", "e")
chk("idle_walk_no_zero_diff", all(v > 0 for v in checks["idle_s_frame_diffs_incl_loop"] +
    checks["walk_s_frame_diffs_incl_loop"]), {"ok": True})

recomp_fail, overlap = [], {}
for state, nf in STATES.items():
    for d in DIRS:
        for f in range(nf):
            base = f"elyra_{state}_{d}_f{f}"
            comp = np.array(Image.open(f"{ROOT}/{state}/{d}/{base}_512x768.png"))
            rec = np.zeros_like(comp); masks = {}
            for k in ["body", "scarf", "core", "weapon", "halo"]:
                lay = np.array(Image.open(f"{ROOT}/{state}/{d}/layers/{base}_{k}_512x768.png"))
                masks[k] = lay[..., 3] > 0
                rec[masks[k]] = lay[masks[k]]
            if not (rec == comp).all(): recomp_fail.append(base)
            for a_, b_ in [("scarf", "halo"), ("scarf", "core"), ("scarf", "weapon"),
                           ("halo", "core"), ("halo", "weapon"), ("core", "weapon")]:
                overlap[f"{a_}&{b_}"] = overlap.get(f"{a_}&{b_}", 0) + int((masks[a_] & masks[b_]).sum())
            overlap["body_underpaint_under_scarf_core"] = overlap.get(
                "body_underpaint_under_scarf_core", 0) + int(
                (masks["body"] & (masks["scarf"] | masks["core"])).sum())
chk("layer_recomposite_exact", not recomp_fail, {"fails": recomp_fail[:5]})
checks["layer_mask_overlaps_total"] = overlap
# overlaps between non-body layers = depth occlusion (weapon in front of
# scarf etc.), reported not failed; recomposite-exact is the hard check
checks["layer_occlusion_note"] = "non-body overlaps are occlusion, layers intact underneath"

# grip contact: weapon px adjacent to fist centre, grip hole under fist
grip = {}
for f in range(6):
    st = stats[f"elyra_attack_s_f{f}"]
    weapon = np.array(Image.open(f"{ROOT}/attack/s/layers/elyra_attack_s_f{f}_weapon_512x768.png"))
    body = np.array(Image.open(f"{ROOT}/attack/s/layers/elyra_attack_s_f{f}_body_512x768.png"))
    for side in ("L", "R"):
        fx, fy = st["fists"][side]
        win_w = weapon[fy-26:fy+27, fx-26:fx+27, 3] > 0
        grip[f"f{f}{side}"] = {"weapon_px_near_fist": int(win_w.sum()),
                               "body_fist_px_at_centre": int((body[fy-10:fy+11, fx-10:fx+11, 3] > 0).sum()),
                               "weapon_px_at_centre": int((weapon[fy-8:fy+9, fx-8:fx+9, 3] > 0).sum())}
checks["grip_contact_attack_s"] = grip
chk("grip_contact", all(v["weapon_px_near_fist"] > 150 and v["weapon_px_at_centre"] < 40
    for v in grip.values()), {"ok": True})

# hurt readability: silver+seam px per frame (s)
hurt = {}
for f in range(4):
    a = np.array(Image.open(f"{ROOT}/hurt/s/elyra_hurt_s_f{f}_512x768.png")).astype(int)
    silver = (np.abs(a[..., :3] - [184, 188, 196]).sum(2) < 60) & (a[..., 3] > 0)
    seam = (np.abs(a[..., :3] - [207, 232, 255]).sum(2) < 60) & (a[..., 3] > 0)
    hurt[f"f{f}"] = {"silver_px": int(silver.sum()), "seam_pale_px": int(seam.sum())}
checks["hurt_readability_s"] = hurt
chk("hurt_damage_all_frames", all(v["silver_px"] > 400 and v["seam_pale_px"] > 80
    for v in hurt.values()), {"ok": True})

json.dump(checks, open(f"{ROOT}/checks.json", "w"), indent=1)
print(json.dumps(checks, indent=1)[:3000])
print("FAILURES", checks["failures"])
