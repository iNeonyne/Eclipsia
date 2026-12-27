#!/usr/bin/env python3
"""Integrate the 317-candidate ground-overhaul art pack into Unity.

Source pack (candidate, maker QC 0/0):
  ~/workspace/your_files/ground-overhaul-art/
Destination (GroundField contract, Assets/Data/GroundField.cs):
  Assets/Resources/Production256/Ground/<name>.png (+ .meta)
  Docs/GROUND-OVERHAUL-MANIFEST.json (provenance for every output)

ORIENTATION (pixel-probed 2026-12-27, not guessed):
  Art edge dir = render edge material B occupies (edge_se: B on the
  SE/lower-right render edge; edge_ne: B upper-right; etc.).
  Art convex_<n|e|s|w> = B quarter-patch at top/right/bottom/left
  vertex. Art concave_<v> = B everywhere except an A notch at v.
  Code dirs are GROUND cardinals (x east, y north): neighbour E
  shares the NE render edge, N shares NW, S shares SE, W shares SW
  (IsoMath.GroundToRender). Hence:
    code edge_e <- art edge_ne   edge_n <- edge_nw
         edge_s <- edge_se       edge_w <- edge_sw
    code convex_ne (foreign N+E) <- art convex_n (top vertex)
         convex_es <- convex_e, convex_sw <- convex_s,
         convex_nw <- convex_w
    code concave_<diag> (foreign diagonal only, B notch at the
    vertex beyond it) is served by the same art convex piece via
    GroundField.ContractAliases (no duplicate files).
  Art tiles are half/half Wang pieces. Originally ONLY the pack's
  ordered pairs were integrated (centre = softer material);
  integrating both sides unconditionally double-paints every
  boundary into stripes. FIX ROUND (2026-12-27, independent
  review FAIL): GroundField boundary ownership paints exactly
  one side per boundary segment, so reverse/new-pair pieces are
  now generated here (composited from the pack base textures
  with wavy Wang masks, role derived-transition; copies also
  written to pack/transitions/generated-fix-round/) and render
  as reverse tongues without stripes. Pack concave pieces are
  the handmade reverse-concave quarters and are integrated as
  such. Opposite/peninsula/island pieces are generated for the
  main pairs. Repetition fixes (ash blotch, rock green cracks,
  marble quadrant checker + value, cobble frame line, water
  streaks, variant mean-normalisation) are deterministic
  derived-fix transforms below; the pack itself is unchanged.
  Candidate only, nothing final.

Idempotent: deterministic GUIDs from output path; re-running
rewrites identical bytes. Candidate only, nothing final.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACK = pathlib.Path.home() / "workspace/your_files/ground-overhaul-art"
DEST = ROOT / "Assets/Resources/Production256/Ground"
MANIFEST_OUT = ROOT / "Docs/GROUND-OVERHAUL-MANIFEST.json"
META_TEMPLATE = (ROOT / "Assets/Resources/Production256"
                 / "TIL_Grass_256.png.meta")

# code material -> art material stems, variant order a,b,c,d
BASES = {
    "grass": ["grass_meadow_a", "grass_meadow_b",
              "grass_meadow_c", "grass_meadow_d"],
    "grass_dry": ["grass_dry_a", "grass_dry_b"],
    "dirt": ["dirt_loose_a", "dirt_loose_b", "dirt_loose_c"],
    "packed": ["packed_earth_a", "packed_earth_b", "packed_earth_c"],
    "cobble": ["cobblestone_a", "cobblestone_b",
               "cobblestone_c", "cobblestone_d"],
    # Marble court: a/b only. Stone-paving as c/d read as
    # grey/white checker patches in S1/sanctuary captures
    # (2026-12-27); c/d repeat b/a so variant patches stay
    # quiet. Paving remains the grass->marble transition
    # kerb band and an original-name showcase tile.
    # c/d are flip-derived in the output loop (distinct vein
    # layout, same quiet value) instead of repeating b/a.
    "marble": ["marble_a", "marble_b",
               "marble_a", "marble_b"],
    "marble_cracked": ["marble_cracked_a", "marble_cracked_b",
                       "marble_cracked_c"],
    "ash": ["ash_a", "ash_b", "ash_c"],
    "cleansed": ["cleansed_a", "cleansed_b", "cleansed_c"],
    "corrupted": ["corrupted_a", "corrupted_b", "corrupted_c"],
    "silt": ["silt_b", "silt_wet_c", "sand_a"],
    "mud": ["mud_wet_a", "mud_wet_b", "mud_wet_c"],
    "rock": ["natural_rock_a", "natural_rock_b", "natural_rock_c"],
    "scree": ["gravel_a", "gravel_b", "gravel_c"],
    # No field/graves family in the pack (maker-flagged): lush
    # grass and mossy earth are the quiet proxies; dedicated
    # families remain owed (Docs/GROUND-OVERHAUL.md).
    "field": ["grass_lush_a", "grass_lush_b"],
    "graves": ["moss_ground_a", "moss_ground_b"],
    "water_deep": ["water_deep_a", "water_deep_b", "water_deep_c"],
    "water_shallow": ["water_shallow_a", "water_shallow_b",
                      "water_shallow_c"],
    "marsh_pool": ["marsh_pool_a", "marsh_pool_b"],
    "ford_gravel": ["gravel_a", "gravel_b", "gravel_c"],
    # Road ribbons are wide material fields (regional half-width
    # 2.2u), so the surface is the hierarchy material field, not
    # the 1-tile directional road pieces (those carry grass
    # shoulders and are showcase/placement pieces, kept original).
    "road_regional": ["cobblestone_a", "cobblestone_b",
                      "cobblestone_c", "cobblestone_d"],
    "road_local": ["packed_earth_a", "packed_earth_b",
                   "packed_earth_c"],
    "road_desire": ["grass_worn_a", "grass_worn_b"],
    "road_service": ["mud_wet_a", "mud_wet_b", "mud_wet_c"],
}

# (art pair stem, code centre, code foreign)
TRANSITION_PAIRS = [
    ("grass_dirt", "grass", "dirt"),
    ("dirt_cobble", "dirt", "cobble"),
    ("grass_cobble", "grass", "cobble"),
    ("gravel_dirt", "ford_gravel", "dirt"),
    ("grass_mud", "grass", "mud"),
    ("grass_paving", "grass", "marble"),
    ("grass_packed", "grass", "packed"),
    ("packed_cobble", "packed", "cobble"),
    ("rock_paving", "rock", "marble"),
    # Road verges: grass centre against the hierarchy surfaces
    # (same art as grass->cobble/packed/mud).
    ("grass_cobble", "grass", "road_regional"),
    ("grass_packed", "grass", "road_local"),
    ("grass_mud", "grass", "road_service"),
]
# Water bank chain grass->silt->shallow, integrated as grass
# centre against both water materials (channel cells resolve to
# water_deep in GroundField.MaterialAtCell).
BANK_PAIRS = [("grass", "water_deep"), ("grass", "water_shallow")]

EDGE_ART_TO_CODE = {"ne": "e", "nw": "n", "se": "s", "sw": "w"}
CONVEX_ART_TO_CODE = {"n": "ne", "e": "es", "s": "sw", "w": "nw"}


def pack_path(stem: str) -> pathlib.Path:
    hits = sorted(PACK.rglob(stem + ".png"))
    hits = [h for h in hits if "proofs" not in h.parts]
    if len(hits) != 1:
        raise SystemExit(f"pack stem {stem}: {len(hits)} hits {hits}")
    return hits[0]


def png_size(p: pathlib.Path):
    head = p.read_bytes()[:24]
    return struct.unpack(">II", head[16:24])


def meta_text(stem: str) -> str:
    text = META_TEMPLATE.read_text()
    guid = hashlib.md5(
        f"Production256/Ground/{stem}.png".encode()).hexdigest()
    sprite_id = hashlib.md5(f"sprite:{stem}".encode()).hexdigest()
    internal = int.from_bytes(
        hashlib.md5(f"internal:{stem}".encode()).digest()[:8],
        "little", signed=True)
    lines = []
    for line in text.splitlines():
        if line.startswith("guid:"):
            line = f"guid: {guid}"
        elif "second: TIL_Grass_256_0" in line:
            line = f"    second: {stem}"
        elif line.strip() == "name: TIL_Grass_256_0":
            line = f"      name: {stem}"
        elif "spriteID: 955dd933" in line:
            line = f"      spriteID: {sprite_id}"
        elif "8468612143394968921" in line:
            line = line.replace("8468612143394968921", str(internal))
        lines.append(line)
    return "\n".join(lines) + "\n"


# ================= fix round (2026-12-27) =================
# Generated transition pairs: (centre, foreign, concave?)
# Reverse of pack pairs + new pairs measured missing in the
# rendered field / required by benchmark S2 (marble-cracked,
# corruption-cleansed, water bank chain, T/three-material via
# dominant-foreign ownership). Edge pieces for every pair;
# concave quarters for the pairs where corners are common or
# spec'd (convex aliases to the same Wang quarter in code).
GENERATED_PAIRS = [
    # reverse of pack ordered pairs
    ("dirt", "grass", False), ("cobble", "grass", False),
    ("road_regional", "grass", False),
    ("road_local", "grass", False),
    ("marble", "grass", False), ("mud", "grass", False),
    ("packed", "grass", False), ("cobble", "dirt", False),
    ("cobble", "packed", False),
    ("road_service", "grass", False),
    ("water_deep", "grass", False),
    # new pairs, both directions where the field needs them
    ("grass", "corrupted", True), ("corrupted", "grass", True),
    ("grass", "silt", True), ("silt", "grass", True),
    ("silt", "water_deep", False), ("water_deep", "silt", False),
    ("silt", "water_shallow", True),
    ("water_shallow", "silt", True),
    ("grass", "road_desire", False),
    ("road_desire", "grass", False),
    ("marble", "cobble", False), ("cobble", "marble", False),
    ("marble", "marble_cracked", True),
    ("marble_cracked", "marble", True),
    ("cleansed", "corrupted", True),
    ("corrupted", "cleansed", True),
    ("grass", "ash", True), ("ash", "grass", True),
    ("grass", "field", False), ("field", "grass", False),
    ("grass", "graves", False), ("graves", "grass", False),
    ("dirt", "packed", False), ("packed", "dirt", False),
    ("ash", "dirt", False), ("dirt", "ash", False),
    ("corrupted", "ash", False), ("ash", "corrupted", False),
]
# Opposite/peninsula/island for the main boundary pairs.
GENERATED_SPECIAL_PAIRS = [
    ("grass", "dirt"), ("dirt", "grass"),
    ("grass", "cobble"), ("cobble", "grass"),
    ("grass", "marble"), ("marble", "grass"),
    ("grass", "corrupted"), ("corrupted", "grass"),
    ("dirt", "cobble"), ("cobble", "dirt"),
]
# Pack concave art -> reverse concave contract piece:
# (art pair stem, code centre=hard, code foreign=soft)
REVERSE_CONCAVE = [
    ("grass_dirt", "dirt", "grass"),
    ("dirt_cobble", "cobble", "dirt"),
    ("grass_cobble", "cobble", "grass"),
    ("grass_mud", "mud", "grass"),
    ("grass_packed", "packed", "grass"),
    ("packed_cobble", "cobble", "packed"),
    ("grass_paving", "marble", "grass"),
    ("bank_chain", "water_deep", "grass"),
]
CONCAVE_ART_TO_DIAG = {"n": "ne", "e": "se", "s": "sw", "w": "nw"}


def _noise1d(t, seed):
    """Deterministic smooth 1D value noise in 0..1 (numpy)."""
    import numpy as np
    x = t * 3.0 + seed * 17.31
    i = np.floor(x).astype(int)
    f = x - i
    def lat(k):
        h = (k * 374761393 + seed * 974634211) & 0xffffffff
        h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff
        return ((h ^ (h >> 16)) & 0xffff) / 65535.0
    a = np.array([lat(int(v)) for v in i.ravel()]).reshape(i.shape)
    b = np.array([lat(int(v) + 1) for v in i.ravel()]).reshape(i.shape)
    u = f * f * (3 - 2 * f)
    return a + (b - a) * u


def _ground_coords(shape=(256, 512)):
    """Per-pixel ground offsets gx,gy in [-0.5,0.5] (numpy)."""
    import numpy as np
    h, w = shape
    px = (np.arange(w) + 0.5 - w / 2) / (w / 2)      # render dx
    py = (h / 2 - np.arange(h) - 0.5) / (h / 2) * 0.5  # render dy
    dx, dy = np.meshgrid(px, py)
    return dx / 2 + dy, dy - dx / 2


def compose_transition(centre_img, foreign_img, kind, dirs, seed):
    """Wang piece composited from base textures: foreign mask
    (half / quarter / band / tongue / inset) with a wavy
    boundary, darkened boundary line, centre-side blend strip.
    Edge pixels sample the base textures in place, so the piece
    tessellates against base variant a exactly."""
    import numpy as np
    from PIL import Image
    c = np.asarray(centre_img.convert("RGBA")).astype(np.float32)
    f = np.asarray(foreign_img.convert("RGBA")).astype(np.float32)
    gx, gy = _ground_coords(c.shape[:2])
    # Signed distance-ish field: >0 foreign, <0 centre.
    if kind == "edge":
        if dirs == "e":
            d = gx - (_noise1d(gy + 0.5, seed) - 0.5) * 0.16
        elif dirs == "w":
            d = -gx - (_noise1d(gy + 0.5, seed) - 0.5) * 0.16
        elif dirs == "n":
            d = gy - (_noise1d(gx + 0.5, seed) - 0.5) * 0.16
        else:
            d = -gy - (_noise1d(gx + 0.5, seed) - 0.5) * 0.16
    elif kind in ("concave", "convex"):
        wob = (_noise1d(gx + gy + 1.0, seed) - 0.5) * 0.10
        if dirs in ("ne",):
            d = gx + gy - 0.5 - wob
        elif dirs in ("se", "es"):
            d = gx - gy - 0.5 - wob
        elif dirs in ("sw",):
            d = -gx - gy - 0.5 - wob
        else:  # nw
            d = gy - gx - 0.5 - wob
    elif kind == "opposite":
        if dirs == "ns":
            d = np.abs(gy) - 0.24 - (_noise1d(gx + 0.5, seed) - 0.5) * 0.08
        else:
            d = np.abs(gx) - 0.24 - (_noise1d(gy + 0.5, seed) - 0.5) * 0.08
    elif kind == "peninsula":
        # Centre tongue from the side opposite the middle
        # foreign dir; dirs like "nes" (tongue from west).
        mid = dirs[1] if len(dirs) == 3 else "e"
        if mid == "e":
            along, across = gx, gy
        elif mid == "w":
            along, across = -gx, gy
        elif mid == "n":
            along, across = gy, gx
        else:
            along, across = -gy, gx
        width = 0.34 * (0.62 - along) + (_noise1d(along + 0.5, seed) - 0.5) * 0.05
        d = np.abs(across) - width
        d = np.maximum(d, along - 0.34)
    elif kind == "island":
        # Centre inset is a ground square = render diamond.
        ang = np.arctan2(gy, gx) / 6.2832 + 0.5
        d = (np.maximum(np.abs(gx), np.abs(gy)) - 0.30
             - (_noise1d(ang, seed) - 0.5) * 0.06)
    else:
        raise ValueError(kind)
    out = c.copy()
    foreign_mask = d > 0
    out[foreign_mask] = f[foreign_mask]
    # Centre-side blend strip + boundary line (quiet, not frame).
    strip = (d <= 0) & (d > -0.045)
    out[strip] = out[strip] * 0.78 + f[strip] * 0.22
    line = np.abs(d) < 0.011
    out[line, :3] *= 0.80
    out[:, :, 3] = c[:, :, 3]
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"), "RGBA")


def fix_base_image(stem, im):
    """Deterministic repetition/value fixes per base stem."""
    import numpy as np
    from PIL import Image
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    rgb, alpha = a[:, :, :3], a[:, :, 3]
    opaque = alpha > 128
    lum = rgb @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    if stem.startswith("ground_ash"):
        # Remove the centred black blotch (spot-grid motif):
        # very dark pixels take the mirrored pixel when that is
        # not dark, else the tile median ash tone.
        dark = opaque & (lum < 46)
        # Shifted copy (not mirror: no symmetry motif).
        shifted = np.roll(rgb, shift=(61, 137), axis=(0, 1))
        shifted_lum = np.roll(lum, shift=(61, 137), axis=(0, 1))
        med = np.median(rgb[opaque & (lum >= 46)], axis=0)
        use_shift = dark & (shifted_lum >= 46)
        rgb[use_shift] = shifted[use_shift]
        rgb[dark & ~use_shift] = med
        rgb[opaque] *= 0.84  # quiet scorch value, below dirt
    elif stem.startswith("ground_rock"):
        # Green crack web -> neutral shadow seams.
        green = opaque & (rgb[:, :, 1] > rgb[:, :, 0] + 14) \
            & (rgb[:, :, 1] > rgb[:, :, 2] + 8)
        grey = lum[:, :, None] * np.array([1.02, 1.0, 0.94],
                                          dtype=np.float32)
        rgb[green] = rgb[green] * 0.35 + grey[green] * 0.65
    elif stem.startswith("ground_marble_") and \
            not stem.startswith("ground_marble_cracked"):
        # Quadrant slab checker: pull each quadrant mean toward
        # the tile mean, then darken overall (value hierarchy:
        # marble must sit below actors, review R3/R8).
        h, w = lum.shape
        tile_mean = rgb[opaque].mean(axis=0)
        for ys in (slice(0, h // 2), slice(h // 2, h)):
            for xs in (slice(0, w // 2), slice(w // 2, w)):
                q = np.zeros_like(opaque)
                q[ys, xs] = True
                q &= opaque
                if q.sum() < 100:
                    continue
                shift = (tile_mean - rgb[q].mean(axis=0)) * 0.72
                rgb[q] += shift
        rgb[opaque] *= 0.88
    elif stem.startswith("ground_marsh"):
        # Checkerboard marsh spots: soften extreme dark/light.
        dark = opaque & (lum < 40)
        med = np.median(rgb[opaque], axis=0)
        rgb[dark] = rgb[dark] * 0.4 + med * 0.6
    elif stem.startswith("ground_water"):
        # Break bright flow streaks: near-white -> pale water.
        bright = opaque & (lum > 138)
        rgb[bright] = rgb[bright] * 0.45 + np.array(
            [150.0, 175.0, 180.0], dtype=np.float32) * 0.55
    elif stem.startswith("ground_dirt") or \
            stem.startswith("ground_packed"):
        # Variant checker was internal contrast, not just mean:
        # pull toward tile mean.
        mean = rgb[opaque].mean(axis=0)
        rgb[opaque] = rgb[opaque] * 0.76 + mean * 0.24
    elif stem.startswith("ground_corrupted"):
        # Quieter corruption field (combat read): desaturate.
        grey = lum[:, :, None]
        rgb[opaque] = rgb[opaque] * 0.86 + grey[opaque] * 0.14
    a[:, :, :3] = rgb
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")


def fix_transition_image(stem, im):
    """Soften the near-black picture-frame line on cobble /
    road transition pieces (review R8)."""
    if not any(k in stem for k in ("cobble", "road_regional",
                                   "marble")):
        return im
    import numpy as np
    from PIL import Image
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    rgb, alpha = a[:, :, :3], a[:, :, 3]
    lum = rgb @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    dark = (alpha > 128) & (lum < 72)
    if dark.sum():
        target = np.median(rgb[(alpha > 128) & (lum >= 72)], axis=0)
        rgb[dark] = rgb[dark] * 0.45 + target * 0.55
    a[:, :, :3] = rgb
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")


def neutralize_contact_shadows():
    """HD contact-shadow decals were purple (41,18,35) - the
    purple blob under actors (review R7/R9). Neutral warm
    shadow, alpha preserved; idempotent."""
    from PIL import Image
    import numpy as np
    changed = []
    for name in ("contact_shadow_small_hd",
                 "contact_shadow_large_hd"):
        path = (ROOT / "Assets/Resources/Production"
                / (name + ".png"))
        if not path.exists():
            continue
        im = Image.open(path).convert("RGBA")
        a = np.asarray(im).astype(np.float32)
        opaque = a[:, :, 3] > 10
        if not opaque.any():
            continue
        spread = (a[:, :, :3].max(axis=2)
                  - a[:, :, :3].min(axis=2))[opaque].mean()
        if spread <= 12:
            continue
        lum = (a[:, :, :3]
               @ np.array([0.2126, 0.7152, 0.0722],
                          dtype=np.float32))
        a[:, :, 0] = lum * 1.06
        a[:, :, 1] = lum * 0.99
        a[:, :, 2] = lum * 0.90
        Image.fromarray(np.clip(a, 0, 255).astype("uint8"),
                        "RGBA").save(path)
        changed.append(name)
    return changed


def main_legacy() -> int:
    if not PACK.exists():
        print(f"pack missing: {PACK}", file=sys.stderr)
        return 2
    DEST.mkdir(parents=True, exist_ok=True)
    # Folder meta (deterministic GUID).
    folder_meta = DEST.with_suffix(".meta")
    if not folder_meta.exists():
        guid = hashlib.md5(b"Production256/Ground").hexdigest()
        folder_meta.write_text(
            "fileFormatVersion: 2\n"
            f"guid: {guid}\n"
            "folderAsset: yes\n"
            "DefaultImporter:\n"
            "  externalObjects: {}\n"
            "  userData: \n"
            "  assetBundleName: \n"
            "  assetBundleVariant: \n")

    outputs = []  # (dest stem, source path or ('flipY', path), role)
    represented = set()

    def add(stem, source, role, represent=True):
        outputs.append((stem, source, role))
        if not represent:
            return
        if isinstance(source, tuple):
            if source[0] != "generated":
                represented.add(source[1].stem)
        else:
            represented.add(source.stem)

    # Bases.
    for material, stems in BASES.items():
        for i, art in enumerate(stems):
            add(f"ground_{material}_{'abcd'[i]}",
                pack_path(art), "contract-base")

    # Transitions (edge + convex; concave via ContractAliases).
    for art_pair, centre, foreign in TRANSITION_PAIRS:
        for art_edge, code_dir in EDGE_ART_TO_CODE.items():
            add(f"trans_{centre}_{foreign}_edge_{code_dir}_a",
                pack_path(f"trans_{art_pair}_edge_{art_edge}"),
                "contract-transition")
            b = PACK / "transitions" / f"trans_{art_pair}_edge_{art_edge}_b.png"
            if b.exists():
                add(f"trans_{centre}_{foreign}_edge_{code_dir}_b",
                    b, "contract-transition")
        for art_v, code_dirs in CONVEX_ART_TO_CODE.items():
            add(f"trans_{centre}_{foreign}_convex_{code_dirs}_a",
                pack_path(f"trans_{art_pair}_convex_{art_v}"),
                "contract-transition")
    for centre, foreign in BANK_PAIRS:
        for art_edge, code_dir in EDGE_ART_TO_CODE.items():
            add(f"trans_{centre}_{foreign}_edge_{code_dir}_a",
                pack_path(f"bank_chain_edge_{art_edge}"),
                "contract-transition")
            add(f"trans_{centre}_{foreign}_edge_{code_dir}_b",
                pack_path(f"bank_chain_edge_{art_edge}_b"),
                "contract-transition")
        for art_v, code_dirs in CONVEX_ART_TO_CODE.items():
            add(f"trans_{centre}_{foreign}_convex_{code_dirs}_a",
                pack_path(f"bank_chain_convex_{art_v}"),
                "contract-transition")
    # Shallow->deep straight edges only (no corner pieces in pack).
    for art_edge, code_dir in EDGE_ART_TO_CODE.items():
        add(f"trans_water_shallow_water_deep_edge_{code_dir}_a",
            pack_path(f"trans_shallow_deep_edge_{art_edge}"),
            "contract-transition")

    # Contract decals.
    for art_edge, code_dir in EDGE_ART_TO_CODE.items():
        add(f"decal_foam_edge_{code_dir}_a",
            pack_path(f"foam_edge_{art_edge}"), "contract-decal")
        for cls in ("regional", "local"):
            add(f"decal_road_edge_{cls}_{code_dir}_a",
                pack_path(f"shoulder_fringe_{art_edge}"),
                "contract-decal")
    # Contact AO: wall-shadow strips exist for SE/SW render edges
    # (built neighbour south/west); east/north are vertical flips
    # of those strips (derived, hard alpha preserved).
    add("decal_contact_ao_s_a", pack_path("wall_shadow_se"),
        "contract-decal")
    add("decal_contact_ao_w_a", pack_path("wall_shadow_sw"),
        "contract-decal")
    add("decal_contact_ao_e_a",
        ("flipY", pack_path("wall_shadow_se")), "derived-flip")
    add("decal_contact_ao_n_a",
        ("flipY", pack_path("wall_shadow_sw")), "derived-flip")
    # Corruption front: stressed-grass overlay, same art per dir.
    for code_dir in "nesw":
        for v in "ab":
            add(f"decal_corruption_front_{code_dir}_{v}",
                pack_path(f"stressed_grass_{v}"), "contract-decal")

    # Fix round: reverse concave quarters from pack concave art
    # (handmade), generated reverse/new-pair pieces, and
    # opposite/peninsula/island for the main pairs. Generated
    # pieces composite from the fixed base textures below.
    for art_pair, centre, foreign in REVERSE_CONCAVE:
        for art_v, diag in CONCAVE_ART_TO_DIAG.items():
            stem = (f"bank_chain_concave_{art_v}"
                    if art_pair == "bank_chain"
                    else f"trans_{art_pair}_concave_{art_v}")
            src = pack_path(stem)
            add(f"trans_{centre}_{foreign}_concave_{diag}_a",
                src, "derived-reverse-concave", represent=False)
    for centre, foreign, concave in GENERATED_PAIRS:
        for code_dir in "nesw":
            add(f"trans_{centre}_{foreign}_edge_{code_dir}_a",
                ("generated", centre, foreign, "edge", code_dir),
                "derived-transition")
        if concave:
            for diag in ("ne", "se", "sw", "nw"):
                add(f"trans_{centre}_{foreign}_concave_{diag}_a",
                    ("generated", centre, foreign, "concave", diag),
                    "derived-transition")
    for centre, foreign in GENERATED_SPECIAL_PAIRS:
        for dirs in ("ns", "ew"):
            add(f"trans_{centre}_{foreign}_opposite_{dirs}_a",
                ("generated", centre, foreign, "opposite", dirs),
                "derived-transition")
        # ForeignDirs order is N,E,S,W concatenation.
        for dirs in ("nes", "esw", "nsw", "new"):
            add(f"trans_{centre}_{foreign}_peninsula_{dirs}_a",
                ("generated", centre, foreign, "peninsula", dirs),
                "derived-transition")
        add(f"trans_{centre}_{foreign}_island_a",
            ("generated", centre, foreign, "island", ""),
            "derived-transition")

    # Original-name pieces: every remaining pack asset exactly
    # once (roads, terrain trim, decals, art concave corners,
    # extra materials). Showcase/placement use; not code-reachable
    # through GroundField names. Slope/cliff/steps are full-tile
    # grass-top pieces, so they deliberately do NOT fill the
    # skirt_/trim_ overlay hooks (cliff mesh remains fallback).
    pack_assets = []
    for sub in ("materials", "transitions", "water", "roads",
                "terrain-trim", "decals"):
        pack_assets += sorted((PACK / sub).glob("*.png"))
    for asset in pack_assets:
        if asset.stem not in represented:
            add(asset.stem, asset, "original-showcase")

    seen = {}
    for stem, source, role in outputs:
        if stem in seen:
            raise SystemExit(f"duplicate output stem {stem}")
        seen[stem] = role

    manifest = {
        "status": "candidate",
        "note": ("Ground overhaul integration + fix round "
                 "2026-12-27. Candidate only; independent QC "
                 "decides final. Source pack "
                 "your_files/ground-overhaul-art (317 candidates, "
                 "maker QC 0 fails/0 warns) plus derived-fix / "
                 "derived-transition pieces generated in "
                 "Tools/ground_overhaul_integrate.py (copies in "
                 "pack/transitions/generated-fix-round/). "
                 "Boundary ownership in GroundField paints one "
                 "side per boundary segment."),
        "ppu": 256,
        "tile_px": [512, 256],
        "pack_assets": len(pack_assets),
        "pack_assets_represented": len(represented),
        "integrated_files": len(outputs),
        "assets": [],
    }
    from collections import Counter
    manifest["by_role"] = dict(Counter(r for _, _, r in outputs))

    # Fixed base images first: generated transitions composite
    # from them, and variant means are normalised per material
    # so variant patches differ in detail, not value (the
    # dirt/marble variant checker, review R8).
    from PIL import Image
    import numpy as np
    base_images = {}
    for stem, source, role in outputs:
        if role != "contract-base":
            continue
        im = Image.open(source).convert("RGBA")
        if stem == "ground_marble_c":
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        elif stem == "ground_marble_d":
            im = im.transpose(Image.FLIP_TOP_BOTTOM)
        base_images[stem] = fix_base_image(stem, im)
    by_material = {}
    for stem, im in base_images.items():
        material = stem[len("ground_"):].rsplit("_", 1)[0]
        by_material.setdefault(material, []).append(stem)
    for material, stems in by_material.items():
        if len(stems) < 2:
            continue
        means = []
        for stem in stems:
            a = np.asarray(base_images[stem]).astype(np.float32)
            means.append(a[a[:, :, 3] > 128][:, :3].mean(axis=0))
        target = np.median(np.array(means), axis=0)
        for stem, mean in zip(stems, means):
            a = np.asarray(base_images[stem]).astype(np.float32)
            opaque = a[:, :, 3] > 128
            a[:, :, :3][opaque] += (target - mean)
            base_images[stem] = Image.fromarray(
                np.clip(a, 0, 255).astype("uint8"), "RGBA")
    gen_dir = PACK / "transitions" / "generated-fix-round"
    gen_dir.mkdir(parents=True, exist_ok=True)
    seed_counter = [0]

    for stem, source, role in sorted(outputs):
        dest = DEST / (stem + ".png")
        if role == "contract-base":
            base_images[stem].save(dest)
            src_rel = (str(source.relative_to(PACK))
                       + " (derived-fix: repetition/value pass"
                       + (" + flip" if stem in
                          ("ground_marble_c", "ground_marble_d")
                          else "") + ")")
        elif isinstance(source, tuple) and source[0] == "generated":
            _, centre, foreign, kind, dirs = source
            seed_counter[0] += 1
            im = compose_transition(
                base_images[f"ground_{centre}_a"],
                base_images[f"ground_{foreign}_a"],
                kind, dirs, seed_counter[0])
            im.save(dest)
            im.save(gen_dir / (stem + ".png"))
            src_rel = (f"generated-fix-round/{stem}.png "
                       f"(composited ground_{centre}_a + "
                       f"ground_{foreign}_a, {kind} {dirs})")
        elif isinstance(source, tuple):
            im = Image.open(source[1]).convert("RGBA")
            im.transpose(Image.FLIP_TOP_BOTTOM).save(dest)
            src_rel = str(source[1].relative_to(PACK)) + " (flipY)"
        elif stem.startswith("decal_corruption_front"):
            import numpy as np
            im = Image.open(source).convert("RGBA")
            a = np.asarray(im).astype(np.float32)
            lum = (a[:, :, :3]
                   @ np.array([0.2126, 0.7152, 0.0722],
                              dtype=np.float32))
            # Stressed-grass overlay was a solid brown scallop
            # border: desaturate, darken, halve alpha so it
            # reads as stressed fringe, not dirt diamonds.
            a[:, :, :3] = (a[:, :, :3] * 0.42
                           + lum[:, :, None] * 0.38)
            a[:, :, 3] *= 0.55
            Image.fromarray(np.clip(a, 0, 255).astype("uint8"),
                            "RGBA").save(dest)
            src_rel = (str(source.relative_to(PACK))
                       + " (derived-fix: stressed fringe soften)")
        elif role in ("contract-transition",
                      "derived-reverse-concave"):
            im = Image.open(source).convert("RGBA")
            fix_transition_image(stem, im).save(dest)
            src_rel = str(source.relative_to(PACK))
        else:
            shutil.copyfile(source, dest)
            src_rel = str(source.relative_to(PACK))
        if png_size(dest) != (512, 256):
            raise SystemExit(f"{stem}: size {png_size(dest)} != 512x256")
        pathlib.Path(str(dest) + ".meta").write_text(meta_text(stem))
        manifest["assets"].append({
            "name": stem,
            "path": f"Assets/Resources/Production256/Ground/{stem}.png",
            "source": src_rel,
            "role": role,
            "status": "candidate",
            "resources_key": f"Production256/Ground/{stem}",
            "sha256": hashlib.sha256(dest.read_bytes()).hexdigest()[:16],
        })

    shadow_changed = neutralize_contact_shadows()
    manifest["contact_shadow_neutralized"] = shadow_changed
    MANIFEST_OUT.write_text(json.dumps(manifest, indent=1) + "\n")
    print(f"pack assets {len(pack_assets)}, represented "
          f"{len(represented)}, integrated files {len(outputs)} "
          f"{manifest['by_role']}")
    print(f"manifest -> {MANIFEST_OUT}")
    return 0


# ================= fix round 2 (2026-12-27) =================
# Adjudicated integration: 220 integrate / 129 superseded (label
# only, never deleted) from
# ~/workspace/your_files/ground-fix2-adjudication/REPORT.md +
# adjudication-manifest.json. Default run = fix2 (idempotent,
# deterministic). --legacy re-runs the original pack integration
# and OVERWRITES fix2 bases; always re-run fix2 after it.
FIX2_DIR = pathlib.Path.home() / "workspace/your_files"
FIX2_MANIFEST = (FIX2_DIR / "ground-fix2-adjudication"
                 / "adjudication-manifest.json")
FIX2_MANIFEST_OUT = ROOT / "Docs/GROUND-FIX2-MANIFEST.json"
MATERIALS = ["shrine_ground", "grass_dry", "marble_cracked",
             "water_deep", "water_shallow", "marsh_pool",
             "ford_gravel", "road_regional", "road_local",
             "road_desire", "road_service", "grass", "dirt",
             "packed", "cobble", "marble", "ash", "cleansed",
             "corrupted", "silt", "mud", "rock", "scree",
             "field", "graves"]
# Bases replaced by fix2 whose transition pairs are regenerated
# from the new base_a textures (adjudication integrator owed 3).
REGEN_MATERIALS = {"corrupted", "cleansed", "field", "graves",
                   "ford_gravel", "marsh_pool", "silt",
                   "water_deep", "water_shallow", "shrine_ground"}
# Marble/dirt/rock bases also replaced; their handmade transition
# pieces keep geometry and get the masked value transform below
# (pool-frame repetition_fix port, simplified + idempotent).
VALUE_MATERIALS = {"marble", "dirt", "rock"}
# Pairs that must exist after fix2 (edge x4 + concave x4 each);
# generated only when missing.
REQUIRED_PAIRS = [
    ("grass", "corrupted"), ("corrupted", "grass"),
    ("cleansed", "corrupted"), ("corrupted", "cleansed"),
    ("grass", "silt"), ("silt", "grass"),
    ("silt", "water_deep"), ("water_deep", "silt"),
    ("silt", "water_shallow"), ("water_shallow", "silt"),
    ("water_shallow", "water_deep"), ("water_deep", "water_shallow"),
    ("grass", "water_deep"), ("water_deep", "grass"),
    ("grass", "water_shallow"), ("water_shallow", "grass"),
    ("grass", "marsh_pool"), ("marsh_pool", "grass"),
    ("silt", "marsh_pool"), ("marsh_pool", "silt"),
    ("grass", "field"), ("field", "grass"),
    ("grass", "graves"), ("graves", "grass"),
    ("dirt", "field"), ("field", "dirt"),
    ("ford_gravel", "dirt"), ("dirt", "ford_gravel"),
    ("ford_gravel", "silt"), ("silt", "ford_gravel"),
    ("ford_gravel", "water_shallow"),
    ("water_shallow", "ford_gravel"),
    ("grass", "cleansed"), ("cleansed", "grass"),
    ("marble", "shrine_ground"), ("shrine_ground", "marble"),
    ("grass", "shrine_ground"), ("shrine_ground", "grass"),
    ("graves", "shrine_ground"), ("shrine_ground", "graves"),
]


def meta_text_for(rel_path: str, stem: str, size, pivot) -> str:
    """Deterministic .meta for a fix2 destination. Existing metas
    are preserved by the caller (GUID stability); this is only
    for new files."""
    text = META_TEMPLATE.read_text()
    guid = hashlib.md5(rel_path.encode()).hexdigest()
    sprite_id = hashlib.md5(f"sprite:{stem}".encode()).hexdigest()
    internal = int.from_bytes(
        hashlib.md5(f"internal:{stem}".encode()).digest()[:8],
        "little", signed=True)
    lines = []
    for line in text.splitlines():
        if line.startswith("guid:"):
            line = f"guid: {guid}"
        elif "second: TIL_Grass_256_0" in line:
            line = f"    second: {stem}"
        elif line.strip() == "name: TIL_Grass_256_0":
            line = f"      name: {stem}"
        elif "spriteID: 955dd933" in line:
            line = f"      spriteID: {sprite_id}"
        elif "8468612143394968921" in line:
            line = line.replace("8468612143394968921", str(internal))
        elif line.strip().startswith("spritePivot:"):
            line = ("  spritePivot: {x: %s, y: %s}"
                    % (pivot[0], pivot[1]))
        elif line.strip() == "width: 512":
            line = f"        width: {size[0]}"
        elif line.strip() == "height: 256":
            line = f"        height: {size[1]}"
        lines.append(line)
    return "\n".join(lines) + "\n"


def parse_trans(stem: str):
    if not stem.startswith("trans_"):
        return None
    rest = stem[len("trans_"):]
    for centre in MATERIALS:
        if not rest.startswith(centre + "_"):
            continue
        rest2 = rest[len(centre) + 1:]
        for foreign in MATERIALS:
            if rest2.startswith(foreign + "_"):
                tail = rest2[len(foreign) + 1:]
                parts = tail.rsplit("_", 1)
                if len(parts) != 2 or parts[1] not in ("a", "b"):
                    return None
                kind_dirs = parts[0]
                for kind in ("opposite", "peninsula", "concave",
                             "convex", "island", "edge"):
                    if kind_dirs == kind:
                        return centre, foreign, kind, ""
                    if kind_dirs.startswith(kind + "_"):
                        return (centre, foreign, kind,
                                kind_dirs[len(kind) + 1:])
                return None
    return None


def diamond_clip(im):
    """Cobble frame-breaker condition: alpha 0 outside the
    512x256 diamond (30-45% of opaque px were outside)."""
    import numpy as np
    from PIL import Image
    a = np.asarray(im.convert("RGBA")).copy()
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    outside = (np.abs(xx + 0.5 - w / 2) / (w / 2)
               + np.abs(yy + 0.5 - h / 2) / (h / 2)) > 1.0
    a[outside, 3] = 0
    return Image.fromarray(a, "RGBA")


def value_transform(im):
    """Masked marble-value port: bright low-saturation pixels
    (old marble regions, lum 134-145) scale to the new marble
    band (~123); alpha untouched; idempotent (post-transform
    lum <= ~126 no longer triggers)."""
    import numpy as np
    from PIL import Image
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    rgb, alpha = a[:, :, :3], a[:, :, 3]
    lum = rgb @ np.array([0.2126, 0.7152, 0.0722],
                         dtype=np.float32)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    mask = (alpha > 128) & (lum > 130) & (sat < 42)
    if mask.any():
        scale = np.where(mask, 123.0 / np.maximum(lum, 1.0), 1.0)
        rgb *= scale[:, :, None]
    a[:, :, :3] = rgb
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"),
                           "RGBA")


def main_fix2() -> int:
    from PIL import Image
    import numpy as np
    if not FIX2_MANIFEST.exists():
        print(f"fix2 manifest missing: {FIX2_MANIFEST}",
              file=sys.stderr)
        return 2
    adjudication = json.loads(FIX2_MANIFEST.read_text())
    integrate = adjudication["integrate"]
    superseded = adjudication["superseded"]
    assert len(integrate) == 220 and len(superseded) == 129, \
        (len(integrate), len(superseded))
    records, transforms = [], []
    for entry in integrate:
        src = FIX2_DIR / entry["source"]
        dest = ROOT / entry["destination"]
        if not src.exists():
            print(f"fix2 source missing: {src}", file=sys.stderr)
            return 2
        dest.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(src).convert("RGBA")
        note = ""
        if dest.name.startswith("decal_cobble_frame_breaker"):
            im = diamond_clip(im)
            note = "diamond-clipped at integration (condition)"
            transforms.append(dest.name + ": " + note)
        im.save(dest)
        # Meta: preserve existing (GUID/atlas stability); new
        # files get deterministic meta with contract pivot.
        meta_path = pathlib.Path(str(dest) + ".meta")
        if not meta_path.exists():
            rel = entry["destination"][len("Assets/Resources/"):]
            pivot = (0.5, 0) if im.size == (512, 384) else (0.5, 0.5)
            meta_path.write_text(meta_text_for(
                rel, dest.stem, im.size, pivot))
        records.append({
            "destination": entry["destination"],
            "source": "your_files/" + entry["source"],
            "owner": entry["owner"], "surface": entry["surface"],
            "size": list(im.size), "status": "candidate",
            "transform": note,
            "sha256": hashlib.sha256(
                dest.read_bytes()).hexdigest(),
            "source_sha256": hashlib.sha256(
                src.read_bytes()).hexdigest(),
        })
    # Folder meta for Pieces (new folder).
    pieces = ROOT / "Assets/Resources/Production256/Pieces"
    folder_meta = pieces.with_suffix(".meta")
    if pieces.exists() and not folder_meta.exists():
        guid = hashlib.md5(b"Production256/Pieces").hexdigest()
        folder_meta.write_text(
            "fileFormatVersion: 2\n" f"guid: {guid}\n"
            "folderAsset: yes\nDefaultImporter:\n"
            "  externalObjects: {}\n  userData: \n"
            "  assetBundleName: \n  assetBundleVariant: \n")

    def base_image(material):
        path = DEST / f"ground_{material}_a.png"
        return Image.open(path).convert("RGBA") \
            if path.exists() else None

    # Transition regeneration from new bases + value transform
    # for marble/dirt/rock handmade pieces. The 7 pool-frame
    # sample transitions were just copied above; regenerating
    # only REGEN pairs leaves them (and other handmade pieces)
    # intact apart from the value transform.
    regenerated, value_fixed, generated_new = [], [], []
    sample_stems = {pathlib.Path(e["destination"]).stem
                    for e in integrate
                    if e["destination"].split("/")[-1]
                    .startswith("trans_")}
    for path in sorted(DEST.glob("trans_*.png")):
        parsed = parse_trans(path.stem)
        if parsed is None:
            continue
        centre, foreign, kind, dirs = parsed
        if centre in REGEN_MATERIALS or foreign in REGEN_MATERIALS:
            c_im, f_im = base_image(centre), base_image(foreign)
            if c_im is None or f_im is None:
                continue
            seed = int(hashlib.md5(path.stem.encode())
                       .hexdigest()[:6], 16) % 997
            compose_transition(c_im, f_im, kind, dirs,
                               seed).save(path)
            regenerated.append(path.stem)
        elif (centre in VALUE_MATERIALS
              or foreign in VALUE_MATERIALS) \
                and path.stem not in sample_stems:
            before = path.read_bytes()
            value_transform(Image.open(path)).save(path)
            if path.read_bytes() != before:
                value_fixed.append(path.stem)
    for centre, foreign in REQUIRED_PAIRS:
        c_im, f_im = base_image(centre), base_image(foreign)
        if c_im is None or f_im is None:
            continue
        pieces_wanted = [("edge", d) for d in "nesw"] + \
            [("concave", d) for d in ("ne", "se", "sw", "nw")]
        for kind, dirs in pieces_wanted:
            stem = f"trans_{centre}_{foreign}_{kind}_{dirs}_a"
            path = DEST / (stem + ".png")
            if path.exists():
                continue
            seed = int(hashlib.md5(stem.encode())
                       .hexdigest()[:6], 16) % 997
            compose_transition(c_im, f_im, kind, dirs,
                               seed).save(path)
            meta_path = pathlib.Path(str(path) + ".meta")
            if not meta_path.exists():
                meta_path.write_text(meta_text_for(
                    f"Production256/Ground/{stem}.png", stem,
                    (512, 256), (0.5, 0.5)))
            generated_new.append(stem)
    # Corrupted skirt/trim regenerated from the new corrupted
    # palette: s5 ash skirt/trim alpha masks filled with the
    # ground_corrupted_a texture (s5 corrupted set superseded:
    # bright purple band). Cliff-mesh fallback remains in code.
    skirt_trim = []
    corrupted = base_image("corrupted")
    if corrupted is not None:
        corr = np.asarray(corrupted).astype(np.float32)
        for name in ("skirt_corrupted_s_a", "skirt_corrupted_w_a",
                     "skirt_corrupted_sw_a", "trim_corrupted_e_a",
                     "trim_corrupted_n_a", "trim_corrupted_ne_a"):
            mask_name = name.replace("corrupted", "ash")
            mask_path = DEST / (mask_name + ".png")
            if not mask_path.exists():
                continue
            mask = np.asarray(Image.open(mask_path)
                              .convert("RGBA")).astype(np.float32)
            out = corr.copy()
            out[:, :, 3] = mask[:, :, 3]
            # Darken toward skirt value so it reads as elevation
            # foot/lip, not a second field tile.
            out[:, :, :3] *= 0.82
            dest = DEST / (name + ".png")
            Image.fromarray(np.clip(out, 0, 255).astype("uint8"),
                            "RGBA").save(dest)
            meta_path = pathlib.Path(str(dest) + ".meta")
            if not meta_path.exists():
                meta_path.write_text(meta_text_for(
                    f"Production256/Ground/{name}.png", name,
                    (512, 256), (0.5, 0.5)))
            skirt_trim.append(name)
    # Atlas accounting: contract prefixes pack (BuildAtlas in
    # Assets/Editor/GroundOverhaulScreenshot.cs); original-name
    # showcase pieces are recorded exclusions, pool decals and
    # slope pieces live outside Ground and never pack.
    contract_prefixes = ("ground_", "trans_", "decal_", "skirt_",
                         "trim_", "anim_", "piece_")
    ground_pngs = sorted(p.stem for p in DEST.glob("*.png"))
    packable = [s for s in ground_pngs
                if s.startswith(contract_prefixes)]
    excluded = [s for s in ground_pngs if s not in set(packable)]
    manifest = {
        "status": "candidate, 0 final, Gate 1A not passed",
        "adjudication_manifest_sha256": hashlib.sha256(
            FIX2_MANIFEST.read_bytes()).hexdigest(),
        "integrated_count": len(records),
        "superseded_count_label_only": len(superseded),
        "superseded": superseded,
        "transforms": transforms,
        "transitions_regenerated_from_new_bases": regenerated,
        "transitions_value_transformed": value_fixed,
        "transitions_generated_new_pairs": generated_new,
        "corrupted_skirt_trim_regenerated": skirt_trim,
        "atlas": {
            "packable_contract_sprites": len(packable),
            "excluded_original_name_showcase": excluded,
            "excluded_reason": ("original-name showcase/placement "
                                "pieces, not code-reachable via "
                                "GroundField contract names; "
                                "packed contract set is the "
                                "renderer-budget surface"),
            "excluded_outside_ground": [
                "Production/decal_pool_corruption_{a,b,c} "
                "(1280x1024 ground-rect UV, builder quad)",
                "Production256/Pieces/* (512x384 slope faces, "
                "bottom-centre pivot, sprite nodes)"],
        },
        "assets": records,
    }
    FIX2_MANIFEST_OUT.write_text(json.dumps(manifest, indent=1)
                                + "\n")
    print(f"fix2 integrated {len(records)}, superseded "
          f"{len(superseded)} label-only, transitions regen "
          f"{len(regenerated)}, value-fixed {len(value_fixed)}, "
          f"new pairs {len(generated_new)}, corrupted "
          f"skirt/trim {len(skirt_trim)}, atlas packable "
          f"{len(packable)}, excluded {len(excluded)}")
    print(f"manifest -> {FIX2_MANIFEST_OUT}")
    return 0


if __name__ == "__main__":
    if "--legacy" in sys.argv:
        raise SystemExit(main_legacy())
    raise SystemExit(main_fix2())
