#!/usr/bin/env python3
"""Eclipsia HD-2D sprite validator gate (CAST8-07; workflows/121 S9).

PIL-only, no network. Lives under game/tools/ (not tools/studio/,
which is excluded from studio commits) so the gate can ship with the
game tree. It extends the staged tools/studio/sprite_validator.py
per-frame checks with the batch-level checks a cast handoff needs:

  * loose PNG files / directories (filename direction tokens), and
  * Godot SpriteFrames `.tres` sets: every AtlasTexture region (or
    loose ext_resource frame) is cropped and checked as a cell, and
    animation names give state x direction completeness per tier, and
  * shard-form JSON manifests (frame -> list of shard anchors).

Per-frame checks (FAIL blocks handoff, WARN = fix or record waiver):
  1. Cell size exact for tier (Elyra/NPC/enemy 256x384 runtime
     cell default). Master mode (--master, LEDGER D23 cycle13):
     loose authored masters for 256x384 tiers are 512x768,
     authored in the 256x384 cell (2x); geometry thresholds
     scale x2, metrics record master + runtime cell. A 512x768
     file WITHOUT --master still FAILs the runtime cell check,
     and --master rejects .tres/JSON (runtime atlas regions
     stay 256x384; resident 512 masters would cost 4x).
  2. Alpha present; opaque fraction 5-85%; semi-transparent share
     <=3% PASS / >3% WARN / >5% FAIL (Track A edge, 120 M8);
     bbox padding >=2px (FAIL on edge contact); transparent corners.
  3. Feet baseline: bbox bottom vs pivot line y=368 for a 384 cell
     (scaled by cell height; FAIL >12px off, WARN >4px; 121 S1
     design band is 368 +/-4). Feet centre = alpha-weighted centroid
     x of the bottom band (bottom 32px of bbox, scaled), WARN >24px
     from cell centre, FAIL >40px (design target +/-16).
  4. Identity colours (opaque pixels, alpha > 128): blue/navy
     ALLOWED on every tier generally (LEDGER D21, no-blue rule
     removed) -- counts reported as metrics only, never
     FAIL/WARN outside --elyra-final placement checks (blue
     spine core back-only, no chest core; D22/cycle-15). White/purple/red
     counts always reported, WARN if nearly absent for Elyra
     (back view legitimately hides eyes).
  5. Direction completeness per tier (121 S2/S3): every state in a
     .tres set must carry all 8 (or 16) directions, tier-required
     states must exist, frames/dir must be uniform (WARN). Contract
     exceptions: Elyra interact / named talk
     s/se/sw, bare talk/portrait front-only. Death is NOT an
     exception (cycle19): runtime plays death_<dir> for all 8
     sectors (enemy + Elyra), so death needs the full set. Loose PNGs group by
     filename direction token. `--no-directions` is partial-set mode:
     it skips direction + required-state completeness only; all
     per-frame checks still run. A batch handoff must run without it.
  6. Shards: `--expect-shards 12` counts shard/crystal files, or
     validates shard-form JSON manifest frame entries (non-idle:
     exactly that many unique indices; idle: 0, D24 ditched).
     Idle crystal/shard layer files FAIL (0 floating idle
     crystals). Shard-tier frames must
     be white-family dominant (blue/navy allowed per D21, but a
     blue-dominant shard still fails white dominance).

Elyra identity note (2026-12-28, LEDGER D15): fighting outfit
variant C direction (combat gown, high-slit layered skirt, thigh
boots, light armour, less arm armour); black cloth gloves with
gold trim KEPT (replaces skin-hands lock); crystals white, never
purple. This validator checks colours/cell/shards only.
Crystal companion DITCHED/PAUSED (LEDGER D24, Neonyne
2026-12-28, cycle 14): no floating crystals in Elyra idle design
-- idle crystal expectation is 0 (EXPECTED_IDLE_CRYSTALS).
The 6 faceted white variant-B proposal is ditched/paused, not a
lock. Existing candidates with floating idle crystals (incl.
the 12-crystal sets) are NON-CONFORMING for idle, rebuild owed.
Weapon-form implications (Dual/Sword/Scythe shard assembly)
are an OPEN user decision: this validator does not redesign
combat and non-idle shard counts are unchanged pending it.
Android cues (D16 as amended by D22 + cycle-15 lock):
full-health subtle seams, ring irises, short BLUE SPINE core
on the upper back (no chest core); hurt = left chassis damage
reveal; ceramic doll NOT chosen; dress gold minimal; NO ear
units; purple scarf AND purple lining; shared 128-colour
palette; 512x768 master / 256x384 cell; no idle crystals.
--elyra-final (requires --palette with exactly 128 colours;
loose masters only) gates the machine-checkable subset.
Blue incl. navy allowed generally (D21; D14 heraldry stands;
workflows/ sync owed, not edited here). Gloves/outfit/ear-in-
pixels/segment shape/look remain Neonyne's verdict.
Halo arc (LEDGER D17): FULL halo at start, cracks as Elyra
becomes more human, breaks completely at the end (H0-H4);
story-permanent, never heal/rest-repaired, distinct from
the D16 HP chassis reveal; separate layer like shards.
Armoured legs/thigh boots KEPT, soft cloth-leg NOT chosen
(LEDGER D18). This validator does NOT verify halo stage/
crack pattern or legs; that is Neonyne's look verdict.
(Future check, proposal: _h0-_h4 filename token +
per-stage completeness; gold-presence must stay WARN-only
since H4 legitimately has no halo.)
Colour thresholds (opaque pixels):
  navy:  B >= 50 and B > R + 25 and B > G + 15 and G > R and
         R < 100 and G < 120   (G > R = blue hue; R >= G is the
         purple family, hue >=240deg, and must not flag Elyra)
  blue:  B > 100 and B > R + 40 and B > G + 25 and G > R
  white: R,G,B all > 200 ; purple: R > 50, B > R + 10, B > G + 30, R > G
  red:   R > 120 and R > G + 50 and R > B + 50
Navy/blue counts are metrics only (D21) -- no threshold, no FAIL/WARN.

Usage:
  python3 game/tools/sprite_validator.py [--tier TIER] [--master]
      [--directions 8|16 | --no-directions] [--expect-shards 12]
      [--palette FILE] [--max-colours N] [--elyra-final]
      [--size WxH] [--summary] [--json] <png|tres|json|dir>...

Exit 0 = no FAIL, 1 = FAIL present, 2 = usage/IO error.
Validator is code: independent code QC before it gates a batch;
it never overrides Neonyne's look verdict. Maker lane CAST8-07;
QC owed (maker never self-QCs).
"""
import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict

try:
    from PIL import Image, ImageDraw, ImageChops
except ImportError:
    print("FAIL: Pillow not installed", file=sys.stderr)
    sys.exit(2)

TIER_SIZE = {
    "elyra": (256, 384), "named": (256, 384), "npc": (256, 384),
    "background": (256, 384), "enemy": (256, 384), "elite": (256, 384),
    "small": (192, 288), "boss": (384, 512), "shard": (64, 96),
    # Baked 12-shard layer sheet in a body cell (not the contract
    # per-shard 64x96 form): no feet baseline / opaque-fraction gate.
    "elyra-shards": (256, 384),
}
# D23 master size: 512x768 authored in a 256x384 runtime cell.
# Only 256x384 tiers have a D23 master; small/boss/shard do not.
MASTER_SIZE = {t: (2 * w, 2 * h) for t, (w, h) in TIER_SIZE.items()
               if (w, h) == (256, 384)}
# D24: crystal companion ditched/paused; 0 floating idle crystals.
EXPECTED_IDLE_CRYSTALS = 0
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
DIRS16 = ["s", "sse", "se", "ese", "e", "ene", "ne", "nne",
          "n", "nnw", "nw", "wnw", "w", "wsw", "sw", "ssw"]
DIR_RE = re.compile(
    r"_(sse|ese|ene|nne|nnw|wnw|wsw|ssw|se|ne|nw|sw|s|e|n|w)(?:_|$|\.)")

# --- Cycle-15 Elyra production lock (2026-12-28) -------------------
# 512x768 authored master in the 256x384 runtime cell (D23), ONE
# shared 128-colour palette across views/states, NO floating
# crystals in idle (D24), blue SPINE core on the back only (D22;
# no chest core, front/side show no blue core), purple scarf AND
# purple lining (resolves the D22 scarf ambiguity), NO ear units
# (D22). --elyra-final gates the machine-checkable parts: master
# size, palette membership/count, purple presence, direction-
# aware blue-core placement, detached idle components (floating
# crystals; halo layers exempt), ear-token layer files. It does
# NOT verify ear absence in pixels, scarf vs lining placement,
# spine-core segment count/shape, or look -- Neonyne verdict.
ELYRA_RUNTIME_CELL = (256, 384)
ELYRA_MASTER_SIZE = (512, 768)
ELYRA_PALETTE_COLOURS = 128
BACK_DIRS = {"n", "ne", "nw", "nne", "nnw"}
FRONT_SIDE_DIRS = {"s", "se", "sw", "e", "w",
                   "sse", "ssw", "ese", "wsw", "ene", "wnw"}


def load_palette(path):
    """Load an RGB palette: JSON list/dict, .gpl, .hex/.txt, PNG swatch.

    Entries may be "#rrggbb" or [r, g, b]. Raises ValueError/OSError
    on unreadable or malformed input (CLI maps that to exit 2).
    Transparent is not a palette colour and is never counted.
    """
    colours = set()
    if path.lower().endswith(".png"):
        with Image.open(path) as im:
            for px in set(im.convert("RGBA").getdata()):
                if px[3] > 128:
                    colours.add(px[:3])
    elif path.lower().endswith(".json"):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict):
            data = next((data[k] for k in ("colours", "colors", "palette")
                         if k in data), None)
        if not isinstance(data, list):
            raise ValueError(f"{path}: palette JSON is not a colour list")
        for entry in data:
            if isinstance(entry, str):
                entry = entry.lstrip("#")
                colours.add(tuple(int(entry[i:i + 2], 16)
                                  for i in (0, 2, 4)))
            else:
                colours.add(tuple(int(v) for v in entry[:3]))
    else:  # .gpl / .hex / .txt: "#rrggbb" or "r g b" lines
        with open(path, encoding="utf-8", errors="ignore") as fh:
            for line in fh:
                line = line.strip()
                m = re.fullmatch(r"#?([0-9a-fA-F]{6})", line)
                if m:
                    hx = m.group(1)
                    colours.add(tuple(int(hx[i:i + 2], 16)
                                      for i in (0, 2, 4)))
                    continue
                m = re.match(r"(\d{1,3})\s+(\d{1,3})\s+(\d{1,3})\b", line)
                if m:
                    colours.add(tuple(int(v) for v in m.groups()))
    if not colours or any(len(c) != 3 or not all(0 <= v <= 255 for v in c)
                          for c in colours):
        raise ValueError(f"{path}: no valid RGB palette colours found")
    return colours


def has_ear_token(name):
    """True for ear/ear-disc/ear-fin/ear-unit layer filenames.

    Token-based so 'heart'/'learn' do not match. No-ear (D22) is
    only machine-checkable at layer/manifest level, not in pixels.
    """
    tokens = [t for t in re.split(r"[^a-z0-9]+",
                                  os.path.basename(name).lower()) if t]
    if any(t in ("ear", "eardisc", "earfin", "earunit") for t in tokens):
        return True
    return any(a == "ear" and b in ("disc", "fin", "unit")
               for a, b in zip(tokens, tokens[1:]))


def direction_of(name):
    """Direction token from a filename, else front/back/side word."""
    base = os.path.basename(name).lower()
    m = DIR_RE.search(base)
    if m:
        return m.group(1)
    tokens = re.split(r"[^a-z0-9]+", base)
    for word, d in (("back", "n"), ("front", "s"), ("side", "e")):
        if word in tokens:
            return d
    return None


def detached_stats(alpha, w, h):
    """4-connected alpha>128 components: (count, largest_detached_px).

    The largest component is the body; anything else is detached
    (floating crystal / halo / weapon). Halo layers are exempted
    by the caller, never silently here.
    """
    # PIL floodfill (C, 4-connected) per component; seed search
    # and counting are C scans, so masters stay fast.
    mask = Image.frombytes("L", (w, h), bytes(alpha)).point(
        lambda v: 255 if v > 128 else 0)
    sizes = []
    while True:
        idx = mask.tobytes().find(b"\xff")
        if idx < 0:
            break
        before = mask.histogram()[255]
        ImageDraw.floodfill(mask, (idx % w, idx // w), 128)
        sizes.append(before - mask.histogram()[255])
    if not sizes:
        return 0, 0
    sizes.sort(reverse=True)
    return len(sizes), (sizes[1] if len(sizes) > 1 else 0)


def elyra_final_fails(name, direction, state, bbox, w, h, scale,
                      n_opaque, purple, blue, blue_upper_central,
                      detached_max):
    """Cycle-15 lock checks that pixels/filenames can honestly gate."""
    fails = []
    if (w, h) != ELYRA_MASTER_SIZE:
        fails.append(f"elyra-final master {w}x{h} != 512x768 "
                     f"(256x384 runtime cell)")
    purple_min = max(20, round(0.001 * n_opaque))
    if purple < purple_min:
        fails.append(f"purple scarf/lining nearly absent "
                     f"({purple}px < {purple_min}px, cycle-15 lock)")
    if direction in BACK_DIRS:
        spine_min = max(20, round(0.0005 * n_opaque))
        if blue_upper_central < spine_min:
            fails.append(f"blue spine core missing on back view "
                         f"(upper-central blue {blue_upper_central}px "
                         f"< {spine_min}px, D22/cycle-15)")
    elif direction in FRONT_SIDE_DIRS:
        blue_max = max(50, round(0.001 * n_opaque))
        if blue > blue_max:
            fails.append(f"blue core visible on front/side view "
                         f"({blue}px > {blue_max}px; spine core is "
                         f"back-only, no chest core, D22/cycle-15)")
    base = os.path.basename(name).lower()
    if ("idle" in base or state == "idle") and "halo" not in base:
        limit = 50 * scale * scale
        if detached_max >= limit:
            fails.append(f"detached component {detached_max}px in idle "
                         f"(>= {limit:.0f}px; floating crystals are "
                         f"ditched in idle, D24/cycle-15)")
    return fails


# Tier-required states (121 S3). A tuple means any one of the
# alternatives satisfies the requirement; "attack*" means any state
# with that prefix. Frame counts in S3 are proposals, so only state
# presence + direction completeness + uniform frames/dir are gated.
TIER_REQUIRED = {
    "elyra": ["idle", "walk", "run", "attack*", "hurt", "death"],
    "named": ["idle", "walk", "talk"],
    "npc": ["idle", "walk", "talk"],
    "background": ["idle", "walk"],
    "enemy": ["idle", "walk", "attack", "hurt", "death"],
    "elite": ["idle", "walk", "attack", "hurt", "death"],
    "small": ["idle", ("walk", "move"), "attack", "hurt", "death"],
    "boss": ["idle", ("walk", "move"), "attack", "hurt", "death"],
    "shard": [],
    "elyra-shards": ["idle", "walk", "run", "attack*", "hurt", "death"],
}
# States allowed a reduced direction set (121 S3), as exact dir sets.
DIR_EXCEPTIONS = {
    # No death exception (cycle19): death_<dir> x8 at runtime.
    "elyra": {"interact": {"s", "se", "sw"}},
    "named": {"talk": {"s", "se", "sw"}},
    "npc": {"talk": {"s", "se", "sw"}},
}
# Bare (no direction suffix) animations that are front-only by design.
BARE_OK_PREFIXES = ("talk", "portrait", "work")


def _mask_count(mask):
    """Count 255 pixels in an L-mode mask via histogram (C speed)."""
    return mask.histogram()[255]


def _gt(channel, threshold):
    return channel.point(lambda v, t=threshold: 255 if v > t else 0)


def _lt(channel, threshold):
    return channel.point(lambda v, t=threshold: 255 if v < t else 0)


def _diff_gt(a, b, threshold):
    """Mask where a > b + threshold (subtract clips at 0)."""
    return _gt(ImageChops.subtract(a, b), threshold)


def _all(*masks):
    out = masks[0]
    for m in masks[1:]:
        out = ImageChops.darker(out, m)
    return out


def colour_counts(im_rgba):
    """Identity-colour counts over opaque (alpha > 128) pixels."""
    r, g, b, a = im_rgba.split()
    opaque = _gt(a, 128)
    masks = {
        "navy": _all(_gt(b, 49), _diff_gt(b, r, 25), _diff_gt(b, g, 15),
                     _diff_gt(g, r, 0), _lt(r, 100), _lt(g, 120)),
        "blue": _all(_gt(b, 100), _diff_gt(b, r, 40), _diff_gt(b, g, 25),
                     _diff_gt(g, r, 0)),
        "white": _all(_gt(r, 200), _gt(g, 200), _gt(b, 200)),
        "purple": _all(_gt(r, 50), _diff_gt(b, r, 10), _diff_gt(b, g, 30),
                       _diff_gt(r, g, 0)),
        "red": _all(_gt(r, 120), _diff_gt(r, g, 50), _diff_gt(r, b, 50)),
    }
    return {name: _mask_count(_all(mask, opaque))
            for name, mask in masks.items()}


def check_image(im, label, tier, size, state=None, master=False,
                palette=None, max_colours=0, elyra_final=False,
                direction=None):
    """Run every per-frame check on one cell image."""
    r = {"file": label, "status": "PASS", "fails": [], "warns": [],
         "metrics": {}}
    # D23: master geometry thresholds scale with authored size.
    scale = 2.0 if master else 1.0
    r["metrics"].update(master=bool(master),
                        runtime_cell=list(TIER_SIZE.get(tier, size)))
    if im.size != size:
        kind = "master" if master else "cell"
        r["fails"].append(
            f"{kind} {im.size[0]}x{im.size[1]} != "
            f"{size[0]}x{size[1]}"
            + (" (512x768 master in 256x384 cell, D23; "
               "use --master for authored masters)"
               if not master and im.size == (512, 768)
               and TIER_SIZE.get(tier) == (256, 384) else ""))
    palette_source = im.mode == "P" and "transparency" in im.info
    if palette_source:
        im = im.convert("RGBA")  # palette PNG with tRNS carries alpha
    if im.mode not in ("RGBA", "LA", "PA"):
        r["fails"].append(f"no alpha channel (mode {im.mode})")
        r["status"] = "FAIL"
        return r
    im = im.convert("RGBA")
    w, h = im.size
    alpha = im.getchannel("A")
    hist = alpha.histogram()
    n_opaque = sum(hist[129:])          # alpha > 128
    # Semi-transparent share. Alpha 254 is opaque for scissor
    # purposes. Palette/tRNS atlases quantise body alpha across
    # 250-254, so for palette sources alpha >= 250 counts opaque;
    # RGBA sources keep the census definition (semi = 1..253),
    # under which npc_smith_s = 6.6% and guard_captain_s = 9.7%.
    semi = sum(hist[1:250]) if palette_source else sum(hist[1:254])
    semi_share = semi / max(1, n_opaque + semi)
    r["metrics"].update(
        state=state, width=w, height=h, opaque=n_opaque,
        opaque_frac=round(n_opaque / max(1, w * h), 4),
        semi_frac=round(semi_share, 4))
    if not (0.05 <= n_opaque / max(1, w * h) <= 0.85) \
            and state != "death" and tier != "elyra-shards":
        r["fails"].append(
            f"opaque fraction {n_opaque / (w * h):.2%} outside 5-85%")
    if semi_share > 0.05 and state == "death":
        # 121 S3: death is a fade; scaled alpha is authored, not an
        # uncleaned edge. Still reported, as WARN.
        r["warns"].append(
            f"semi-transparent share {semi_share:.1%} >5% "
            f"(death fade, 121 S3)")
    elif semi_share > 0.05:
        r["fails"].append(
            f"semi-transparent share {semi_share:.1%} >5% (120 M8)")
    elif semi_share > 0.03:
        r["warns"].append(
            f"semi-transparent share {semi_share:.1%} >3% (120 M8)")
    # Opaque bbox: faint baked shadow/glow (alpha <= 128) must not
    # define the feet baseline or edge contact.
    bbox = _gt(alpha, 128).getbbox()
    if bbox is None:
        if state == "death":
            r["warns"].append("fully transparent (death fade endpoint)")
            r["status"] = "WARN"
            return r
        r["fails"].append("fully transparent")
        r["status"] = "FAIL"
        return r
    r["metrics"]["bbox"] = list(bbox)
    pad = 2 * scale
    if bbox[0] < pad or bbox[1] < pad or bbox[2] > w - pad \
            or bbox[3] > h - pad:
        r["fails"].append(
            f"edge contact / padding <{pad:.0f}px bbox={bbox}")
    for cx, cy in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if alpha.getpixel((cx, cy)) > 0:
            r["fails"].append("non-transparent corner")
            break
    # Feet baseline: pivot (w/2, h - 16*h/384) = (128, 368) at 256x384.
    pivot_y = h - 16 * h / 384
    r["metrics"]["feet_baseline"] = round(pivot_y, 1)
    r["metrics"]["bbox_bottom"] = bbox[3]
    if tier not in ("shard", "elyra-shards"):
        if abs(bbox[3] - pivot_y) > 12 * scale and state == "death":
            r["warns"].append(
                f"bbox bottom {bbox[3]} vs feet baseline "
                f"{pivot_y:.0f} (death pose/fade)")
        elif abs(bbox[3] - pivot_y) > 12 * scale:
            r["fails"].append(
                f"bbox bottom {bbox[3]} far from feet baseline "
                f"{pivot_y:.0f} (>{12 * scale:.0f}px)")
        elif abs(bbox[3] - pivot_y) > 4 * scale:
            r["warns"].append(
                f"bbox bottom {bbox[3]} vs feet baseline "
                f"{pivot_y:.0f} (>{4 * scale:.0f}px)")
        # Alpha-weighted centroid x of the feet band (bottom of bbox),
        # so cloak/weapon overhang above the feet cannot skew centre.
        band_h = max(4, round(32 * h / 384))
        y0 = max(bbox[1], bbox[3] - band_h)
        band = alpha.crop((bbox[0], y0, bbox[2], bbox[3]))
        bw = band.size[0]
        data = band.tobytes()
        col_sums = [sum(data[x::bw]) for x in range(bw)]
        den = sum(col_sums)
        feet_cx = (sum(s * (bbox[0] + x + 0.5)
                       for x, s in enumerate(col_sums)) / den
                   if den else (bbox[0] + bbox[2]) / 2)
        r["metrics"]["feet_cx"] = round(feet_cx, 1)
        if abs(feet_cx - w / 2) > 40 * scale and state == "death":
            r["warns"].append(
                f"feet centre x {feet_cx:.0f} vs {w / 2:.0f} "
                f"(death pose/fade)")
        elif abs(feet_cx - w / 2) > 40 * scale:
            r["fails"].append(
                f"feet centre x {feet_cx:.0f} vs {w / 2:.0f} "
                f"(>{40 * scale:.0f}px)")
        elif abs(feet_cx - w / 2) > 24 * scale:
            r["warns"].append(
                f"feet centre x {feet_cx:.0f} vs {w / 2:.0f} "
                f"(>{24 * scale:.0f}px)")
    counts = colour_counts(im)
    r["metrics"].update(counts)
    # D21: blue/navy allowed on every tier (incl. Elyra blue chest
    # core) -- navy/blue counts are reported metrics only, never
    # FAIL/WARN. No navy purge is owed.
    if tier == "elyra":
        for name in ("white", "purple", "red"):
            if counts[name] < 20:
                r["warns"].append(
                    f"Elyra identity colour {name} nearly absent "
                    f"({counts[name]}px; ok for back view)")
    if tier == "elyra-shards" and counts["white"] < 20 \
            and state != "death":
        r["warns"].append("shard layer nearly no white pixels")
    if tier == "shard" and counts["white"] < 0.3 * max(1, n_opaque):
        r["fails"].append("shard not white-family dominant")
    # Shared-palette / colour-count gate (cycle-15: 128 shared).
    # Pixel census only when a palette/count/final gate is asked
    # for, so the plain batch gate keeps its histogram speed.
    if palette is not None or max_colours or elyra_final:
        px = list(im.getdata())
        if palette is not None or max_colours:
            used = Counter(p[:3] for p in px if p[3] > 128)
            r["metrics"]["colours_used"] = len(used)
            if max_colours and len(used) > max_colours:
                r["fails"].append(f"colours used {len(used)} > "
                                  f"{max_colours} (shared palette cap)")
            if palette is not None:
                off = {c: n for c, n in used.items() if c not in palette}
                r["metrics"].update(
                    palette_colours=len(palette),
                    off_palette_colours=len(off),
                    off_palette_px=sum(off.values()),
                    off_palette_examples=["#%02x%02x%02x" % c
                                          for c in sorted(off)[:5]])
                if off:
                    r["fails"].append(
                        f"off-palette {sum(off.values())}px in "
                        f"{len(off)} colours (shared 128 palette)")
        if elyra_final:
            direction = direction or direction_of(label)
            x0 = bbox[0] + 0.35 * (bbox[2] - bbox[0])
            x1 = bbox[0] + 0.65 * (bbox[2] - bbox[0])
            y0 = bbox[1] + 0.10 * (bbox[3] - bbox[1])
            y1 = bbox[1] + 0.55 * (bbox[3] - bbox[1])
            blue_uc = sum(
                1 for i, (R, G, B, A) in enumerate(px)
                if A > 128 and B > 100 and B > R + 40 and B > G + 25
                and G > R and x0 <= i % w < x1 and y0 <= i // w < y1)
            comps, detached = detached_stats(
                alpha.tobytes(), w, h)
            r["metrics"].update(direction=direction,
                                blue_upper_central=blue_uc,
                                detached_components=comps,
                                detached_max_px=detached)
            r["fails"] += elyra_final_fails(
                label, direction, state, bbox, w, h, scale, n_opaque,
                counts["purple"], counts["blue"], blue_uc, detached)
    r["status"] = "FAIL" if r["fails"] else ("WARN" if r["warns"] else "PASS")
    return r


def check_file(path, tier, size, state=None, master=False,
               palette=None, max_colours=0, elyra_final=False):
    try:
        with Image.open(path) as im:
            if state is None and "_death_" in os.path.basename(path):
                state = "death"
            if im.format != "PNG":
                r = check_image(im.copy(), path, tier, size,
                                state=state, master=master,
                                palette=palette,
                                max_colours=max_colours,
                                elyra_final=elyra_final)
                r["fails"].insert(0, f"not PNG ({im.format})")
                r["status"] = "FAIL"
                return r
            return check_image(im.copy(), path, tier, size,
                               state=state, master=master,
                               palette=palette,
                               max_colours=max_colours,
                               elyra_final=elyra_final)
    except Exception as e:  # unreadable file is a FAIL, not a crash
        return {"file": path, "status": "FAIL",
                "fails": [f"unreadable: {e}"], "warns": [], "metrics": {}}


# ---------------------------------------------------------------- .tres

EXT_RE = re.compile(r'\[ext_resource[^\]]*path="([^"]+)"[^\]]*id="([^"]+)"\]')
SUB_RE = re.compile(
    r'\[sub_resource type="AtlasTexture" id="([^"]+)"\]\s*'
    r'atlas = ExtResource\("([^"]+)"\)\s*'
    r'region = Rect2\(([-\d.]+),\s*([-\d.]+),\s*([-\d.]+),\s*([-\d.]+)\)')
ANIM_NAME_RE = re.compile(r'"name":\s*&"([^"]+)"')
FRAME_REF_RE = re.compile(r'(?:SubResource|ExtResource)\("([^"]+)"\)')


def _res_to_path(res_path, tres_path):
    """Resolve res:// against the nearest ancestor holding project.godot."""
    rel = res_path[len("res://"):] if res_path.startswith("res://") \
        else res_path
    here = os.path.dirname(os.path.abspath(tres_path))
    probe = here
    while True:
        if os.path.isfile(os.path.join(probe, "project.godot")):
            return os.path.join(probe, rel)
        parent = os.path.dirname(probe)
        if parent == probe:
            return os.path.join(here, rel)
        probe = parent


def parse_tres(path):
    """Return (anims, ext, subs): anims = [(name, [frame_ref, ...])]."""
    with open(path, encoding="utf-8", errors="ignore") as f:
        text = f.read()
    ext = {rid: p for p, rid in EXT_RE.findall(text)}
    subs = {sid: (atlas_id, tuple(int(float(v)) for v in rect))
            for sid, atlas_id, *rect in SUB_RE.findall(text)}
    anims = []
    # Start inside the animations array so AtlasTexture definitions
    # (atlas = ExtResource(...)) are not mistaken for frame refs.
    marker = text.find("animations =")
    prev_end = marker if marker >= 0 else 0
    for m in ANIM_NAME_RE.finditer(text):
        # Frames precede the name in both .tres layouts (one-line and
        # multi-line animations arrays); refs since the last name are
        # this animation's frames.
        segment = text[prev_end:m.start()]
        anims.append((m.group(1), FRAME_REF_RE.findall(segment)))
        prev_end = m.end()
    return anims, ext, subs


def split_state_dir(anim_name):
    """'attack_dual_se' -> ('attack_dual', 'se'); 'talk' -> ('talk', None)."""
    base, _, last = anim_name.rpartition("_")
    if base and last in DIRS16:
        return base, last
    return anim_name, None


def check_tres(path, tier, size, directions, check_completeness,
               palette=None, max_colours=0):
    """Validate one SpriteFrames set. Returns (results, fails, warns, info)."""
    results, fails, warns = [], [], []
    try:
        anims, ext, subs = parse_tres(path)
    except OSError as e:
        return [], [f"{path}: unreadable .tres: {e}"], [], {}
    if not anims:
        return [], [f"{path}: no animations found"], [], {}

    atlas_cache = {}

    def load_atlas(res_path):
        fs_path = _res_to_path(res_path, path)
        if fs_path not in atlas_cache:
            try:
                with Image.open(fs_path) as im:
                    atlas_cache[fs_path] = im.copy()
            except Exception as e:
                atlas_cache[fs_path] = e
        return fs_path, atlas_cache[fs_path]

    # state -> {dir or None: frame count}; frame key -> label (dedupe
    # aliases: dir_s / idle_s sharing one texture is one frame check).
    states = defaultdict(dict)
    frame_labels = {}
    skipped = []
    for anim_name, refs in anims:
        state, direction = split_state_dir(anim_name)
        states[state][direction] = len(refs)
        if state.startswith("portrait"):
            skipped.append(anim_name)  # portrait cell is not the cast cell
            continue
        for idx, ref in enumerate(refs):
            if ref in subs:
                atlas_id, (x, y, w, h) = subs[ref]
                res_path = ext.get(atlas_id)
                if res_path is None:
                    fails.append(f"{path}#{anim_name}[{idx}]: "
                                 f"unknown atlas id {atlas_id}")
                    continue
                fs_path, atlas = load_atlas(res_path)
                key = (fs_path, x, y, w, h)
                if key in frame_labels:
                    continue
                label = f"{path}#{anim_name}[{idx}]"
                frame_labels[key] = label
                if isinstance(atlas, Exception):
                    fails.append(f"{label}: atlas unreadable: {atlas}")
                    continue
                if x < 0 or y < 0 or x + w > atlas.size[0] \
                        or y + h > atlas.size[1]:
                    fails.append(
                        f"{label}: region {(x, y, w, h)} outside atlas "
                        f"{atlas.size}")
                    continue
                results.append(check_image(
                    atlas.crop((x, y, x + w, y + h)), label, tier, size,
                    state=state, palette=palette,
                    max_colours=max_colours, direction=direction))
            elif ref in ext:
                fs_path = _res_to_path(ext[ref], path)
                key = (fs_path, None)
                if key in frame_labels:
                    continue
                label = f"{path}#{anim_name}[{idx}]"
                frame_labels[key] = label
                r = check_file(fs_path, tier, size, state=state,
                               palette=palette,
                               max_colours=max_colours)
                r["file"] = label
                results.append(r)
            else:
                fails.append(f"{path}#{anim_name}[{idx}]: "
                             f"unknown texture ref {ref}")

    if check_completeness and tier != "shard":
        want = set(DIRS8 if directions == 8 else DIRS16)
        exceptions = DIR_EXCEPTIONS.get(tier, {})
        for state in sorted(states):
            if state.startswith("portrait") or state == "dir":
                continue  # portrait separate; dir_* aliases idle frames
            have = {d for d in states[state] if d is not None}
            bare = None in states[state]
            if state in exceptions and have == exceptions[state]:
                pass
            elif have and have != want:
                fails.append(
                    f"{path}: state '{state}' directions missing "
                    f"{sorted(want - have)} extra {sorted(have - want)}")
            elif not have and bare and not state.startswith(BARE_OK_PREFIXES):
                fails.append(
                    f"{path}: state '{state}' has no direction variants "
                    f"(missing {sorted(want)})")
            elif bare and have:
                warns.append(
                    f"{path}: state '{state}' mixes bare + direction "
                    f"animations")
            counts = {c for d, c in states[state].items() if d is not None}
            if len(counts) > 1:
                warns.append(
                    f"{path}: state '{state}' frames/dir not uniform: "
                    f"{sorted(counts)}")
        present = set(states)
        for req in TIER_REQUIRED.get(tier, []):
            if isinstance(req, tuple):
                if not any(alt in present for alt in req):
                    fails.append(
                        f"{path}: tier '{tier}' missing required state "
                        f"{'/'.join(req)}")
            elif req.endswith("*"):
                if not any(s.startswith(req[:-1]) for s in present):
                    fails.append(
                        f"{path}: tier '{tier}' missing required state "
                        f"{req}")
            elif req not in present:
                fails.append(
                    f"{path}: tier '{tier}' missing required state '{req}'")
        if tier == "elite":
            standard = {"idle", "walk", "attack", "hurt", "death", "dir"}
            if not (present - standard
                    - {s for s in present if s.startswith("portrait")}):
                fails.append(
                    f"{path}: elite tier missing modifier tell state "
                    f"(121 S3)")
    info = {"anims": len(anims), "states": sorted(states),
            "skipped_anims": skipped}
    return results, fails, warns, info


# ------------------------------------------------------- shard manifest

def check_shard_manifest(path, expect):
    """JSON dict frame -> [{i, x, y, ...} x N].

    Non-idle frames: N must equal expect (weapon-form count is
    an OPEN user decision, D24 -- unchanged here). Idle frames:
    N must equal EXPECTED_IDLE_CRYSTALS (0, ditched/paused).
    """
    fails = []
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        return [f"{path}: unreadable shard manifest: {e}"], {}
    if not isinstance(data, dict) or not data:
        return [f"{path}: shard manifest is not a non-empty frame dict"], {}
    bad = 0
    for frame, shards in sorted(data.items()):
        want = EXPECTED_IDLE_CRYSTALS if frame.startswith("idle") \
            else expect
        if not isinstance(shards, list) or len(shards) != want:
            fails.append(f"{path}#{frame}: shard count "
                         f"{len(shards) if isinstance(shards, list) else '?'}"
                         f" != {want}"
                         + (" (D24: 0 floating idle crystals)"
                            if want == EXPECTED_IDLE_CRYSTALS
                            and frame.startswith("idle") else ""))
            bad += 1
            continue
        indices = [s.get("i") for s in shards if isinstance(s, dict)]
        if sorted(indices) != list(range(want)):
            fails.append(f"{path}#{frame}: shard indices "
                         f"{sorted(indices)} != 0..{want - 1}")
            bad += 1
    return fails, {"frames": len(data), "bad_frames": bad}


# ------------------------------------------------------------------ main

def summarise(label, results, batch_fails, batch_warns, info):
    fail_frames = [r for r in results if r["fails"]]
    reasons = Counter()
    for r in fail_frames:
        for f in r["fails"]:
            reasons[re.sub(r"[\d.]+", "N", f)] += 1
    semi_max = max((r["metrics"].get("semi_frac", 0) for r in results
                    if r["metrics"].get("state") != "death"), default=0)
    bottoms = [r["metrics"]["bbox_bottom"] for r in results
               if "bbox_bottom" in r["metrics"]]
    totals = {c: sum(r["metrics"].get(c, 0) for r in results)
              for c in ("navy", "blue", "white", "purple", "red")}
    verdict = "FAIL" if (fail_frames or batch_fails) else "PASS"
    return {"set": label, "verdict": verdict, "frames": len(results),
            "fail_frames": len(fail_frames),
            "warn_frames": sum(1 for r in results if r["warns"]),
            "batch_fails": batch_fails, "batch_warns": batch_warns,
            "fail_reasons": dict(reasons.most_common()),
            "semi_max": semi_max,
            "bbox_bottom_range": [min(bottoms), max(bottoms)]
            if bottoms else None,
            "colour_totals": totals, "info": info}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+",
                    help="PNG / .tres / shard-manifest JSON files or dirs")
    ap.add_argument("--tier", choices=sorted(TIER_SIZE), default="elyra")
    ap.add_argument("--size", help="override cell WxH, e.g. 512x640")
    ap.add_argument("--master", action="store_true",
                    help="D23 authored-master mode: loose PNGs for "
                         "256x384 tiers must be 512x768 (authored "
                         "in the 256x384 runtime cell); rejects "
                         ".tres/JSON and --size")
    ap.add_argument("--directions", type=int, choices=(8, 16), default=8)
    ap.add_argument("--no-directions", action="store_true",
                    help="partial-set mode: skip direction + required-"
                         "state completeness; per-frame checks still run")
    ap.add_argument("--expect-shards", type=int, default=0)
    ap.add_argument("--palette", help="shared palette file "
                    "(JSON/.gpl/.hex/PNG swatch); opaque colours "
                    "must be palette members")
    ap.add_argument("--max-colours", type=int, default=0,
                    help="FAIL if distinct opaque colours exceed N")
    ap.add_argument("--elyra-final", action="store_true",
                    help="cycle-15 Elyra lock: --tier elyra "
                         "--master 512x768 (256x384 cell), "
                         "--palette with exactly 128 colours, "
                         "purple scarf/lining, spine-core-back, "
                         "no idle crystals, no ear layers; "
                         "loose PNGs only")
    ap.add_argument("--summary", action="store_true",
                    help="one line per input set instead of per frame")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    palette = None
    if a.palette:
        try:
            palette = load_palette(a.palette)
        except Exception as e:
            print(f"FAIL: palette: {e}", file=sys.stderr)
            return 2
    if a.elyra_final:
        if a.tier != "elyra":
            ap.error("--elyra-final requires --tier elyra")
        if palette is None or len(palette) != ELYRA_PALETTE_COLOURS:
            ap.error("--elyra-final requires --palette with exactly "
                     "128 colours (shared palette lock)")
        if a.max_colours and a.max_colours != ELYRA_PALETTE_COLOURS:
            ap.error("--elyra-final fixes --max-colours 128")
        a.master, a.max_colours = True, ELYRA_PALETTE_COLOURS
    size = TIER_SIZE[a.tier]
    if a.master:
        if a.size:
            ap.error("--master and --size are mutually exclusive")
        if a.tier not in MASTER_SIZE:
            ap.error(f"--master: tier {a.tier} has no D23 "
                     f"512x768 master (256x384 tiers only)")
        size = MASTER_SIZE[a.tier]
    if a.size:
        m = re.fullmatch(r"(\d+)x(\d+)", a.size)
        if not m:
            ap.error("--size must be WxH")
        size = (int(m.group(1)), int(m.group(2)))

    sets = []          # (label, results, batch_fails, batch_warns, info)
    loose = []         # loose PNG paths, grouped for direction tokens
    for p in a.paths:
        if os.path.isdir(p):
            loose += sorted(os.path.join(p, f) for f in os.listdir(p)
                            if f.lower().endswith(".png"))
        elif os.path.isfile(p) and p.lower().endswith(".tres"):
            if a.master:
                ap.error("--master is for loose authored PNGs; "
                         "runtime .tres cells stay 256x384 (D23)")
            results, fails, warns, info = check_tres(
                p, a.tier, size, a.directions, not a.no_directions,
                palette=palette, max_colours=a.max_colours)
            sets.append((p, results, fails, warns, info))
        elif os.path.isfile(p) and p.lower().endswith(".json"):
            if a.master:
                ap.error("--master is for loose authored PNGs; "
                         "shard manifests are runtime contract")
            fails, info = check_shard_manifest(p, a.expect_shards or 12)
            sets.append((p, [], fails, [], info))
        elif os.path.isfile(p):
            loose.append(p)
        else:
            print(f"FAIL: no such path {p}", file=sys.stderr)
            return 2
    if loose:
        results = [check_file(f, a.tier, size, master=a.master,
                              palette=palette,
                              max_colours=a.max_colours,
                              elyra_final=a.elyra_final)
                   for f in loose]
        fails, warns = [], []
        if not a.no_directions and a.tier != "shard":
            groups = defaultdict(set)
            for f in loose:
                base = os.path.basename(f).lower()
                m = DIR_RE.search(base)
                if m:
                    groups[DIR_RE.sub("_DIR_", base, count=1)].add(
                        m.group(1))
            want = set(DIRS8 if a.directions == 8 else DIRS16)
            for g, have in sorted(groups.items()):
                if have and have != want:
                    fails.append(
                        f"direction set {g}: missing "
                        f"{sorted(want - have)} extra {sorted(have - want)}")
        seen = {}
        for f in loose:
            with open(f, "rb") as fh:
                digest = hashlib.sha256(fh.read()).hexdigest()
            if digest in seen:
                warns.append(f"duplicate frame: {f} == {seen[digest]}")
            seen[digest] = f
        for f in loose:
            base = os.path.basename(f).lower()
            if a.tier in ("elyra", "elyra-shards") and has_ear_token(f):
                fails.append(
                    f"ear layer {f}: NO ear units (D22/cycle-15)")
            if "idle" in base and (re.search(r"(shard|crystal)", base)
                                   or a.tier == "elyra-shards"):
                fails.append(
                    f"idle crystal layer {f}: D24 ditched/paused, "
                    f"expected {EXPECTED_IDLE_CRYSTALS} floating "
                    f"idle crystals")
        if a.expect_shards:
            shards = [f for f in loose
                      if re.search(r"(shard|crystal)",
                                   os.path.basename(f), re.I)]
            if len(shards) != a.expect_shards:
                fails.append(
                    f"shard count {len(shards)} != {a.expect_shards}")
        label = loose[0] if len(loose) == 1 else f"{len(loose)} loose PNGs"
        sets.append((label, results, fails, warns, {}))
    if not sets:
        print("FAIL: no inputs found", file=sys.stderr)
        return 2

    summaries = [summarise(*s) for s in sets]
    failed = any(s["verdict"] == "FAIL" for s in summaries)
    if a.json:
        print(json.dumps(
            {"tier": a.tier, "cell": list(size),
             "master": bool(a.master),
             "elyra_final": bool(a.elyra_final),
             "palette_colours": len(palette) if palette else None,
             "max_colours": a.max_colours or None,
             "runtime_cell": list(TIER_SIZE[a.tier]),
             "directions": None if a.no_directions else a.directions,
             "sets": summaries,
             "results": [r for _, rs, _, _, _ in sets for r in rs],
             "verdict": "FAIL" if failed else "PASS"}, indent=2))
    elif a.summary:
        for s in summaries:
            print(f"{s['verdict']:4} {s['set']} frames={s['frames']} "
                  f"fail_frames={s['fail_frames']} "
                  f"warn_frames={s['warn_frames']} "
                  f"semi_max={s['semi_max']:.1%} "
                  f"bottom={s['bbox_bottom_range']} "
                  f"navy={s['colour_totals']['navy']} "
                  f"blue={s['colour_totals']['blue']} "
                  f"white={s['colour_totals']['white']} "
                  f"purple={s['colour_totals']['purple']} "
                  f"red={s['colour_totals']['red']}")
            for reason, n in s["fail_reasons"].items():
                print(f"     FAIL x{n} {reason}")
            for f in s["batch_fails"]:
                print(f"     FAIL batch: {f}")
            for wmsg in s["batch_warns"]:
                print(f"     WARN batch: {wmsg}")
        print("VERDICT", "FAIL" if failed else "PASS",
              f"({len(summaries)} sets, tier={a.tier}, "
              f"cell={size[0]}x{size[1]}"
              f"{' master D23' if a.master else ''})")
    else:
        for _, results, fails, warns, _ in sets:
            for r in results:
                print(f"{r['status']:4} {r['file']}")
                for x in r["fails"]:
                    print(f"     FAIL {x}")
                for x in r["warns"]:
                    print(f"     WARN {x}")
            for f in fails:
                print(f"FAIL batch: {f}")
            for wmsg in warns:
                print(f"WARN batch: {wmsg}")
        total = sum(len(rs) for _, rs, _, _, _ in sets)
        print("VERDICT", "FAIL" if failed else "PASS",
              f"({total} frames, {len(sets)} sets, tier={a.tier}, "
              f"cell={size[0]}x{size[1]}"
              f"{' master D23' if a.master else ''})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
