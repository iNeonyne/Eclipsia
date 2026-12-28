#!/usr/bin/env python3
"""Eclipsia Ch1 character-scale cycle2 rerun.

Disjoint scope: writes ONLY ~/workspace/your_files/char-scale-256x384/.
Source lanes (elyra-ch1-final, cast-enemy-ch1, npc-detailed-ch1,
cast-elyra-style) are read-only here. Run only after lanes settle:
inputs are hashed before and after the build; if any input changes
mid-build the script exits 2 and outputs must be rerun, not trusted.

Standard: cell 256x384, feet pivot (128,368), max content width 248,
pixel_size 0.0046875 m/px (cell = 1.8 m = 20% of ortho-9 screen).
Uniform scale only in this folder (never stretched here; the cast
lane's own 256 refit used non-uniform sx/sy - recorded per character).
"""
from PIL import Image, ImageDraw, ImageFont
import os, json, glob, hashlib, time, sys

ROOT = os.path.expanduser("~/workspace/your_files/char-scale-256x384")
YF = os.path.expanduser("~/workspace/your_files")
CELL = (256, 384); PIVOT = (128, 368); MAXW = 248
PIXEL_SIZE = 1.8 / 384; ORTHO = 9.0
os.makedirs(f"{ROOT}/normalized", exist_ok=True)
os.makedirs(f"{ROOT}/exception_384x384", exist_ok=True)
# exception_320x384/ holds preserved pre-shrink native copies: never overwrite.

def input_paths():
    ps = [f"{YF}/elyra-ch1-final/atlas/elyra_idle_body.png",
          f"{YF}/cast-enemy-ch1/manifest.json",
          f"{YF}/npc-detailed-ch1/manifest.json"]
    ps += sorted(glob.glob(f"{YF}/cast-enemy-ch1/frames/*/*.png"))
    ps += sorted(glob.glob(f"{YF}/npc-detailed-ch1/sprites_y368/npc_*_s.png"))
    ps += sorted(glob.glob(f"{YF}/npc-detailed-ch1/sprites/npc_*_s.png"))
    ps += sorted(glob.glob(f"{YF}/cast-elyra-style/cut/char_*.png"))
    return [p for p in ps if os.path.exists(p)]

def hash_inputs():
    h = {}
    for p in input_paths():
        h[os.path.relpath(p, YF)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return h

HASH_BEFORE = hash_inputs()
SNAPSHOT_UTC = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())

manifest = {"cycle": 2, "snapshot_utc": SNAPSHOT_UTC, "cell": CELL,
            "pivot_feet": PIVOT, "max_content_w": MAXW,
            "pixel_size_m_per_px": PIXEL_SIZE, "cell_display_m": 1.8,
            "ortho_size_m": ORTHO, "cell_screen_pct": 20.0,
            "characters": {}, "input_hashes_sha256": HASH_BEFORE}
order = []

def bbox(im): return im.getchannel("A").getbbox()
def load(path):
    im = Image.open(path).convert("RGBA"); im.load(); return im
def record(name, src, orig_size, orig_bb, factor, out_bb, note, verdict, extra=None):
    e = {"source": src, "source_size": orig_size, "source_bbox": orig_bb,
         "scale_applied": round(factor, 4), "normalized_bbox": out_bb,
         "body_h_px": 368 - out_bb[1], "note": note, "verdict": verdict}
    if extra: e.update(extra)
    manifest["characters"][name] = e; order.append(name)
def save(name, im):
    assert im.size == CELL, (name, im.size)
    im.save(f"{ROOT}/normalized/{name}.png"); return bbox(im)

# --- Elyra: 8-dir idle frame0 from elyra-ch1-final atlas ---
atlas = load(f"{YF}/elyra-ch1-final/atlas/elyra_idle_body.png")
dirs = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
elyra_dir_h = {}
for r, d in enumerate(dirs):
    cell = atlas.crop((0, r * 384, 256, (r + 1) * 384))
    bb = save(f"elyra_{d}", cell); elyra_dir_h[d] = 368 - bb[1]
    if d == "s":
        save("elyra", cell)
        record("elyra", "elyra-ch1-final/atlas/elyra_idle_body.png cell s/f0",
               (256, 384), bb, 1.0, bb,
               f"Native reference. Content {bb[2]-bb[0]}x{368-bb[1]}, baseline 368, "
               f"top y={bb[1]}. 8 dirs elyra_<dir>.png heights {elyra_dir_h}.",
               "PASS")
ELYRA_H = manifest["characters"]["elyra"]["body_h_px"]

# --- Cast/enemy lane: frames now 256x384 (cycle2 refit), baseline 368 ---
cast_manifest = json.load(open(f"{YF}/cast-enemy-ch1/manifest.json"))
manifest["cast_lane_cell"] = cast_manifest.get("cell")
manifest["cast_lane_refit_note"] = cast_manifest.get("refit_note")
for name, info in cast_manifest["characters"].items():
    frames = sorted(glob.glob(f"{YF}/cast-enemy-ch1/frames/{name}/*.png"))
    maxw = 0; sizes = set()
    for f in frames:
        im = load(f); sizes.add(im.size); bb = bbox(im)
        maxw = max(maxw, bb[2] - bb[0])
    factor = min(1.0, MAXW / maxw)
    src = f"{YF}/cast-enemy-ch1/frames/{name}/{name}_idle_0.png"
    im = load(src); obb = bbox(im); sw, sh = im.size
    im2 = im.resize((round(sw * factor), round(sh * factor)), Image.LANCZOS) if factor < 1.0 else im
    canvas = Image.new("RGBA", CELL, (0, 0, 0, 0))
    # pivot-anchored: source pivot is (sw/2, 368) -> (128, 368)
    canvas.alpha_composite(im2, (round(PIVOT[0] - (sw / 2) * factor),
                                 round(PIVOT[1] - 368 * factor)))
    bb = save(name, canvas)
    body_h = 368 - bb[1]
    refit = info.get("refit_256", {})
    nonuniform = refit.get("sx", 1.0) != refit.get("sy", 1.0)
    if name in ("battlefield_brute", "corrupted_remnant_boss") and body_h < ELYRA_H:
        verdict = "CELL PASS / HIERARCHY FAIL - boss/brute exception decision required"
    elif bb[0] <= 2 or bb[2] >= 254:
        verdict = "MARGINAL - content at/near cell edge (margin <4px)"
    elif factor >= 0.97:
        verdict = "PASS"
    else:
        verdict = "PASS after uniform shrink"
    record(name, f"cast-enemy-ch1/frames/{name}/{name}_idle_0.png (+{len(frames)} frames audited)",
           (sw, sh), obb, factor, bb,
           f"frame sizes {sorted(sizes)}; max content w over all frames={maxw}px; "
           f"body h={body_h}px = {body_h*PIXEL_SIZE:.2f}m = {body_h*PIXEL_SIZE/ORTHO*100:.1f}% ortho-9; "
           f"cast-lane refit sx={refit.get('sx')} sy={refit.get('sy')}"
           f"{' NON-UNIFORM (horizontal squash in lane refit)' if nonuniform else ''}. "
           f"Apply same factor to every frame pivot-anchored to avoid anim popping.",
           verdict,
           {"max_content_w_all_frames": maxw, "frames_audited": len(frames),
            "cast_lane_refit": refit, "cast_lane_body_px": info.get("body_px")})

# --- NPC detailed lane: prefer sprites_y368 (baseline fixed at source) ---
y368 = sorted(glob.glob(f"{YF}/npc-detailed-ch1/sprites_y368/npc_*_s.png"))
npc_src_dir = "sprites_y368" if len(y368) == 6 else "sprites"
for src in sorted(glob.glob(f"{YF}/npc-detailed-ch1/{npc_src_dir}/npc_*_s.png")):
    name = os.path.basename(src)[:-6]
    im = load(src); obb = bbox(im)
    dy = 368 - obb[3]  # 0 for y368 set, -10 for legacy sprites set
    canvas = Image.new("RGBA", CELL, (0, 0, 0, 0))
    canvas.alpha_composite(im, (0, dy))
    bb = save(name, canvas); h = 368 - bb[1]
    adult = "messenger" not in name
    if bb[0] <= 2 or bb[2] >= 254:
        verdict = "MARGINAL - content at/near cell edge (margin <4px)"
    elif not adult:
        verdict = "PASS child scale"
    elif h >= 310:
        verdict = "PASS"
    else:
        verdict = "MARGINAL height (below 310 adult band)"
    record(name, f"npc-detailed-ch1/{npc_src_dir}/{os.path.basename(src)}",
           im.size, obb, 1.0, bb,
           f"Source baseline y={obb[3]}, dy={dy:+d} applied here, no scale. "
           f"Content {bb[2]-bb[0]}x{h}.", verdict)

# --- Townsfolk only in cast-elyra-style cut (512x640, baseline 616) ---
for name, target_h in [("millow_repairer", 325), ("ford_trader", 325),
                       ("villager_woman", 322), ("villager_man", 328),
                       ("villager_child", 215)]:
    src = f"{YF}/cast-elyra-style/cut/char_{name}.png"
    im = load(src); obb = bbox(im); crop = im.crop(obb)
    factor = min(target_h / crop.height, MAXW / crop.width)
    im2 = crop.resize((round(crop.width * factor), round(crop.height * factor)), Image.LANCZOS)
    canvas = Image.new("RGBA", CELL, (0, 0, 0, 0))
    canvas.alpha_composite(im2, (round(PIVOT[0] - im2.width / 2), PIVOT[1] - im2.height))
    bb = save(name, canvas)
    verdict = "PASS" if im2.width <= MAXW and bb[0] > 2 and bb[2] < 254 else "MARGINAL - width/edge"
    record(name, f"cast-elyra-style/cut/char_{name}.png", im.size, obb, factor, bb,
           f"No cast-enemy-lane frame; scaled from 512x640 cut to target h={target_h}px, "
           f"baseline 368. Content {im2.width}x{im2.height}.", verdict)

# --- Atlas ---
cols = 6; rows = (len(order) + cols - 1) // cols
atlas_im = Image.new("RGBA", (cols * 256, rows * 384), (0, 0, 0, 0)); regions = {}
for i, name in enumerate(order):
    x, y = (i % cols) * 256, (i // cols) * 384
    atlas_im.alpha_composite(load(f"{ROOT}/normalized/{name}.png"), (x, y))
    regions[name] = {"x": x, "y": y, "w": 256, "h": 384}
atlas_im.save(f"{ROOT}/atlas_characters_256x384.png")
manifest["atlas"] = {"file": "atlas_characters_256x384.png", "cols": cols,
                     "rows": rows, "regions": regions, "order": order}

# --- Boss/brute exception proofs (decision only, candidate) ---
# Preserved native pre-shrink idle copies (320x384, pivot 160,368):
NATIVE = {}
for name in ("battlefield_brute", "corrupted_remnant_boss"):
    p = f"{ROOT}/exception_320x384/{name}_idle_0_320x384.png"
    im = load(p); bb = bbox(im)
    NATIVE[name] = {"im": im, "bbox": bb, "body_h": 368 - bb[1],
                    "idle_content_w": bb[2] - bb[0],
                    "union_w_before": cast_manifest["characters"][name]
                        .get("refit_256", {}).get("union_w_before")}
# Option C: 384x384 frame, uniform scale from native, same pixel_size/baseline.
# nominal targets; LANCZOS alpha bleed adds ~3px to measured bbox height
TARGET_H = {"corrupted_remnant_boss": 359, "battlefield_brute": 346}
exc = {}
for name, target in TARGET_H.items():
    nat = NATIVE[name]; s = target / nat["body_h"]
    im2 = nat["im"].resize((round(320 * s), round(384 * s)), Image.LANCZOS)
    canvas = Image.new("RGBA", (384, 384), (0, 0, 0, 0))
    canvas.alpha_composite(im2, (round(192 - 160 * s), round(368 - 368 * s)))
    canvas.save(f"{ROOT}/exception_384x384/{name}_idle_0_384x384.png")
    bb = bbox(canvas)
    exc[name] = {"target_body_h": target, "scale_from_native": round(s, 4),
                 "native_body_h": nat["body_h"], "native_idle_content_w": nat["idle_content_w"],
                 "native_union_w_all_frames": nat["union_w_before"],
                 "union_w_at_target": round(nat["union_w_before"] * s) if nat["union_w_before"] else None,
                 "frame": [384, 384], "pivot_feet": [192, 368],
                 "proof_bbox": bb, "proof_body_h": 368 - bb[1]}
manifest["boss_brute_exception"] = {
    "elyra_body_h": ELYRA_H,
    "strict_256_body_h": {n: manifest["characters"][n]["body_h_px"] for n in TARGET_H},
    "option_B_native_320": {n: {"body_h": NATIVE[n]["body_h"],
                                "union_w": NATIVE[n]["union_w_before"],
                                "frame": [320, 384], "pivot_feet": [160, 368]}
                            for n in TARGET_H},
    "option_C_wide_384": exc,
    "recommendation": "Option C (384x384, same pixel_size/baseline) if boss>brute>=Elyra "
                      "hierarchy is required; Option B native 320 leaves union width "
                      "319/320 (no margin) and brute still below Elyra. Strict 256 "
                      "(current lane refit, non-uniform squash) keeps one cell for all "
                      "but boss/brute stand below Elyra. Decision pack: "
                      "BOSS_BRUTE_EXCEPTION.md + preview_boss_brute_decision.png. "
                      "No lane files changed here; implementing B/C is a lane/integrator "
                      "re-export decision (all frames, incl. boss phases + idle8)."}
json.dump(manifest, open(f"{ROOT}/manifest.json", "w"), indent=1)

# --- Previews ---
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    font_s = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
except Exception:
    font = font_s = ImageFont.load_default()

def cell_draw(dr, x, y, w, name, label, colour=(255, 220, 150)):
    dr.rectangle([x, y, x + w - 1, y + 383], outline=(90, 85, 120))
    dr.line([x, y + 368, x + w - 1, y + 368], fill=(255, 60, 60), width=2)
    dr.text((x + 6, y + 386), label, fill=colour, font=font_s)

lineup = ["elyra", "nia", "maren", "alba", "remnant_soldier", "husk_runner",
          "grave_mite", "banner_warden", "pool_acolyte", "standard_remnant",
          "battlefield_brute", "corrupted_remnant_boss"]
labels = {"elyra": "Elyra", "nia": "Nia", "maren": "Maren", "alba": "Alba",
          "remnant_soldier": "Soldier", "husk_runner": "Husk Runner",
          "grave_mite": "Grave Mite", "banner_warden": "Banner Warden",
          "pool_acolyte": "Pool Acolyte", "standard_remnant": "Standard",
          "battlefield_brute": "Brute", "corrupted_remnant_boss": "BOSS"}
W = len(lineup) * 256
prev = Image.new("RGB", (W, 32 + 384 + 64 + 32 + 384 + 64), (24, 22, 34))
dr = ImageDraw.Draw(prev)
dr.text((10, 6), f"CYCLE2 STRICT 256x384 - feet baseline y=368 (red), pivot x=128, ortho 9, "
                 f"pixel_size 0.0046875 (cell=1.8m=20% screen) - snapshot {SNAPSHOT_UTC}",
        fill=(255, 255, 255), font=font)
for i, name in enumerate(lineup):
    x = i * 256; im = load(f"{ROOT}/normalized/{name}.png")
    prev.paste(im, (x, 32), im)
    c = manifest["characters"][name]
    cell_draw(dr, x, 32, 256, name, f"{labels[name]}\nbody {c['body_h_px']}px f={c['scale_applied']}")
y2 = 32 + 384 + 64 + 32
dr.text((10, y2 - 28), "NATIVE 320x384 pre-shrink copies (same pixel_size/baseline, wider frame only) - preserved provenance",
        fill=(160, 230, 255), font=font)
im = load(f"{ROOT}/normalized/elyra.png"); prev.paste(im, (0, y2), im)
cell_draw(dr, 0, y2, 256, "elyra", f"Elyra ref {ELYRA_H}px")
x = 256
for name in ("standard_remnant", "banner_warden", "battlefield_brute", "corrupted_remnant_boss"):
    p = f"{ROOT}/exception_320x384/{name}_idle_0_320x384.png"
    if not os.path.exists(p): continue
    im = load(p)
    if im.size != (320, 384): continue
    prev.paste(im, (x, y2), im)
    cell_draw(dr, x, y2, 320, name, f"{labels[name]} native {368-bbox(im)[1]}px", (160, 230, 255))
    x += 320
prev.save(f"{ROOT}/preview_lineup_256x384.png")

# Decision preview: A strict / B native320 / C wide384, Elyra ref each row
rows_def = [
    ("A STRICT 256x384 (current lane refit, non-uniform squash) - boss/brute BELOW Elyra",
     [("elyra", f"{ROOT}/normalized/elyra.png", 256),
      ("battlefield_brute", f"{ROOT}/normalized/battlefield_brute.png", 256),
      ("corrupted_remnant_boss", f"{ROOT}/normalized/corrupted_remnant_boss.png", 256)]),
    ("B NATIVE 320x384 exception (pre-shrink scale, pivot 160,368) - boss = Elyra, brute still below, union w 319/320 no margin",
     [("elyra", f"{ROOT}/normalized/elyra.png", 256),
      ("battlefield_brute", f"{ROOT}/exception_320x384/battlefield_brute_idle_0_320x384.png", 320),
      ("corrupted_remnant_boss", f"{ROOT}/exception_320x384/corrupted_remnant_boss_idle_0_320x384.png", 320)]),
    ("C WIDE 384x384 exception (uniform scale from native, pivot 192,368, same pixel_size) - boss 361 > Elyra 350, brute 348 = Elyra, margins kept",
     [("elyra", f"{ROOT}/normalized/elyra.png", 256),
      ("battlefield_brute", f"{ROOT}/exception_384x384/battlefield_brute_idle_0_384x384.png", 384),
      ("corrupted_remnant_boss", f"{ROOT}/exception_384x384/corrupted_remnant_boss_idle_0_384x384.png", 384)]),
]
DW = 256 + 384 + 384
dec = Image.new("RGB", (DW, 3 * (48 + 384 + 64)), (24, 22, 34)); dr = ImageDraw.Draw(dec)
for r, (title, cells) in enumerate(rows_def):
    y = r * (48 + 384 + 64)
    # wrap title at ~78 chars
    words, lines, cur = title.split(), [], ""
    for wd in words:
        if len(cur) + len(wd) + 1 > 78: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines.append(cur)
    dr.text((10, y + 4), "\n".join(lines[:2]), fill=(255, 255, 255), font=font_s)
    x = 0
    for name, path, w in cells:
        im = load(path); dec.paste(im, (x, y + 48), im)
        cell_draw(dr, x, y + 48, w, name,
                  f"{labels[name]} body {368-bbox(im)[1]}px\nframe {w}x384",
                  (160, 230, 255) if r else (255, 220, 150))
        x += w
dec.save(f"{ROOT}/preview_boss_brute_decision.png")

# --- Settle verification: inputs must not have changed mid-build ---
HASH_AFTER = hash_inputs()
changed = [p for p in set(HASH_BEFORE) | set(HASH_AFTER)
           if HASH_BEFORE.get(p) != HASH_AFTER.get(p)]
print("snapshot", SNAPSHOT_UTC, "order", order)
for n in order:
    c = manifest["characters"][n]
    print(n, "body", c["body_h_px"], "f", c["scale_applied"], c["normalized_bbox"], c["verdict"])
print("exception", json.dumps(exc))
print("atlas", atlas_im.size, "preview", prev.size, "decision", dec.size)
if changed:
    print("INPUTS CHANGED MID-BUILD, RERUN REQUIRED:", changed); sys.exit(2)
print("INPUTS STABLE DURING BUILD:", len(HASH_AFTER), "files hashed")
