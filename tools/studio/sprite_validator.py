#!/usr/bin/env python3
"""Eclipsia HD-2D sprite validator (workflows/121 §9, 120 §9).

PIL-only (NumPy not required; not a BOUNDARIES-listed dependency).
Checks cell size (256x384 runtime cell; --master = D23 authored
512x768 master in the 256x384 cell, loose PNGs only, geometry
thresholds x2; 512x768 without --master still FAILs), alpha,
feet origin, identity colours, direction
completeness from filename tokens (skip with --no-directions for
single-file/partial-set checks), and shard count. Subset states
(121 §3 exception): interact/talk = {s,se,sw} front arc OR the
full direction set (cycle20 contract fix: named-cast runtime
NpcSpriteLayer.anim_for prefers talk_<dir> for all 8 sectors,
detailed NPCs use the plain-talk front arc; a partial talk set
that is neither is still missing dirs),
work/routine = authored subset; every other state needs the full
direction set. Death/down are NOT a subset (cycle19 contract
fix): runtime plays death_<dir> for all 8 sectors (enemy
EnemySpriteLayer.has_state/anim_for, Elyra controller DIRS8
action rows), so a death set must carry the full direction set;
s-only death is missing 7 dirs, not an exception. Feet centre = alpha-weighted centroid x of the
bottom band (bottom 32px of bbox, scaled by cell height);
WARN >16px from cell centre (121 §1 design target), FAIL >40px.
Padding (left/right/top): WARN 2-3px, FAIL <2px (design >=4px).

Colour law (LEDGER D21, 2026-12-28): the no-blue rule is REMOVED
-- blue is allowed on every tier, including navy; residual navy
is not FAIL and no navy purge is owed. This supersedes the
former BOUNDARIES PB-D4 navy/blue violation (workflows/ sync
owed to the Playbook loop; not edited here). D14 heraldry
(warm ink-black/red/gold as applied) stands, not reverted.
Blue is allowed generally (D21), but the cycle-15 Elyra lock
places the blue core on the SPINE (back only, D22): no chest
core, front/side show no blue core. --elyra-final gates that
placement; the general tier does not. Look = Neonyne verdict.
Navy/blue are still counted and reported as metrics only
(inventory, e.g. spine-core size), never FAIL/WARN outside
--elyra-final placement checks. Scan counts
pixels with alpha > 16 (semi-transparent fringe counts;
alpha 1-16 is stray-alpha noise; alpha=0 RGB is dilation
carrier and is not counted as mass).
  navy:  B >= 50 and B > R + 25 and B > G + 15 and R < 100
         and G < 120 and R <= G + 10
  blue:  B > 100 and B > R + 40 and B > G + 25 and R <= G + 10
  (R <= G + 10 keeps violet/purple, where R > G, out of navy/blue.)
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
--elyra-final (requires --palette with exactly 128 colours)
gates the machine-checkable subset; gloves/outfit/ear-in-
pixels/segment shape/look remain Neonyne's verdict.
Halo arc (LEDGER D17): FULL halo at start, cracks as Elyra
becomes more human, breaks completely at the end (H0-H4);
story-permanent, never heal/rest-repaired, distinct from
the D16 HP chassis reveal; separate layer like shards.
Armoured legs/thigh boots KEPT, soft cloth-leg NOT chosen
(LEDGER D18). Halo stage/crack pattern and legs are
Neonyne's look verdict; --layers/--mc-ready below verify
only that the halo is a thin ring with a transparent
interior (MC1), never a filled disc.
MC-ready (121 cycle-21, §5/§9.7): --mc-ready implies
--elyra-final + --layers. Layer files are named with a
layer token (_body_/_scarf_/_skirt_/_halo_/_core_/_weapon_/
_effects_; scarf+skirt = scarf-skirt) on the same canvas
as the composite (no layer token). Each group must carry
all six layers (core/weapon/effects may be fully
transparent where the contract hides them: core front/
side, weapon in idle, effects when no effect is shown;
halo empty only at H4). Layers are checked as layers --
a halo/core/weapon layer is not failed for body opaque
fraction, body height or feet line -- and, when the
composite is supplied in the same invocation, must
recomposite to it exactly (alpha>0 pixels; alpha=0 RGB
dilation carrier ignored; order body>core>scarf-skirt>
halo>weapon>effects, behind-body weapon sublayers are
not distinguished). Without a composite, recomposite is
reported NOT RUN, never PASS. --mc-ready also gates:
transparent frame + no stray alpha 1-16 + semi alpha only
within 2px of the opaque silhouette (effects exempt,
120 M8), halo interior transparent, idle/standing feet
anchor at the design target (sole pivot +-4px cell,
feet centre +-16px cell; other states keep the general
WARN/FAIL bands and report the anchor), purple <15% of
opaque, and palette membership for every alpha>16 pixel
(semi edge RGB included, not just opaque).
Identity-presence colours (opaque pixels, alpha > 128):
  white: R,G,B all > 200 ; purple: R > 50, B > R + 10, B > G + 30, R > G
  red:   R > 120 and R > G + 50 and R > B + 50

Exit 0 = no FAIL, 1 = FAIL present, 2 = usage/IO error.
Validator is code: independent code QC owed (maker never
self-QCs); it never overrides Neonyne's look verdict.
"""
import argparse, hashlib, json, os, re, sys
from collections import defaultdict

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    print("FAIL: Pillow not installed", file=sys.stderr); sys.exit(2)

TIER_SIZE = {"elyra": (256, 384), "npc": (256, 384), "enemy": (256, 384),
             "small": (192, 288), "boss": (384, 512), "shard": (64, 96)}
# D23 master: 512x768 authored in a 256x384 runtime cell.
MASTER_SIZE = {t: (2 * w, 2 * h) for t, (w, h) in TIER_SIZE.items()
               if (w, h) == (256, 384)}
# D24: crystal companion ditched/paused; 0 floating idle crystals.
EXPECTED_IDLE_CRYSTALS = 0
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
DIRS16 = ["s", "sse", "se", "ese", "e", "ene", "ne", "nne",
          "n", "nnw", "nw", "wnw", "w", "wsw", "sw", "ssw"]
DIR_RE = re.compile(r"_(sse|ese|ene|nne|nnw|wnw|wsw|ssw|se|ne|nw|sw|s|e|n|w)(?:_|$|\.)")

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
# 121 §5 true separate layers, back-to-front recomposite order
# (behind-body weapon sublayer not distinguished by filename).
LAYERS = ("body", "core", "scarf-skirt", "halo", "weapon", "effects")
_LAYER_TOKENS = {"body": "body", "scarf": "scarf-skirt",
                 "skirt": "scarf-skirt", "halo": "halo",
                 "core": "core", "weapon": "weapon",
                 "effects": "effects", "effect": "effects"}


def layer_of(name):
    """Layer token in a filename, else None (= composite).

    Token-based: elyra_idle_s_f0_halo_512x768.png -> 'halo';
    _scarf_/_skirt_ both map to the scarf-skirt layer.
    """
    tokens = [t for t in re.split(r"[^a-z0-9]+",
                                  os.path.basename(name).lower()) if t]
    for t in tokens:
        if t in _LAYER_TOKENS:
            return _LAYER_TOKENS[t]
    return None


def layer_group_key(path):
    """(dir, basename with the layer token removed) for grouping
    a composite with its layer files."""
    base = os.path.basename(path).lower()
    tokens = re.split(r"([^a-z0-9]+)", base)
    out = [t for t in tokens
           if t not in _LAYER_TOKENS and t not in ("glow", "trail", "layer")]
    key = re.sub(r"__+", "_", "".join(out)).strip("_")
    folder = os.path.dirname(os.path.abspath(path))
    if os.path.basename(folder) == "layers":
        folder = os.path.dirname(folder)  # composite sits beside layers/
    return (folder, key)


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


def _is_gold(R, G, B):
    return R > 110 and G > 60 and R > B + 45 and G > B + 15


def halo_interior(px, w, bbox):
    """(fill_frac, interior_alpha_frac) for a halo bbox.

    Fill = opaque share of the bbox (thin ring ~0.1-0.3,
    filled ellipse disc ~0.78). Interior = alpha>0 share of
    the central box (bbox shrunk 30% each side): a ring's
    interior is transparent except designed hair overlap on
    a composite; on the halo layer itself it must be ~0.
    """
    x0, y0, x1, y1 = bbox
    area = max(1, (x1 - x0) * (y1 - y0))
    opaque = sum(1 for y in range(y0, y1) for x in range(x0, x1)
                 if px[y * w + x][3] > 128)
    ix0, ix1 = x0 + round(0.30 * (x1 - x0)), x1 - round(0.30 * (x1 - x0))
    iy0, iy1 = y0 + round(0.30 * (y1 - y0)), y1 - round(0.30 * (y1 - y0))
    inner = [(x, y) for y in range(iy0, iy1) for x in range(ix0, ix1)]
    interior = (sum(1 for x, y in inner if px[y * w + x][3] > 0)
                / max(1, len(inner)))
    return opaque / area, interior


def component_stats(px, w, h):
    """4-connected alpha>128 components with bbox/fill/gold share.

    Used to tell a detached halo ring (upper, thin, hollow,
    gold) from a detached floating crystal in idle, and to
    fail a filled gold halo disc. Largest component first.
    """
    mask = bytearray(1 if p[3] > 128 else 0 for p in px)
    comps = []
    for start in range(w * h):
        if not mask[start]:
            continue
        stack, cells = [start], []
        mask[start] = 0
        while stack:
            i = stack.pop()
            cells.append(i)
            x, y = i % w, i // w
            for j, ok in ((i - 1, x > 0), (i + 1, x < w - 1),
                          (i - w, y > 0), (i + w, y < h - 1)):
                if ok and mask[j]:
                    mask[j] = 0
                    stack.append(j)
        xs = [i % w for i in cells]
        ys = [i // w for i in cells]
        bbox = (min(xs), min(ys), max(xs) + 1, max(ys) + 1)
        fill, interior = halo_interior(px, w, bbox) \
            if len(cells) >= 50 else (1.0, 1.0)
        comps.append({
            "size": len(cells), "bbox": bbox, "fill": round(fill, 4),
            "interior_alpha_frac": round(interior, 4),
            "gold_frac": round(sum(1 for i in cells
                                   if _is_gold(*px[i][:3]))
                               / len(cells), 4)})
    return sorted(comps, key=lambda c: -c["size"])


def _halo_like(comp, h):
    """Detached component that reads as the halo ring, not a
    floating crystal: upper region, gold, thin and hollow."""
    return (comp["bbox"][1] < 0.35 * h and comp["gold_frac"] > 0.3
            and comp["fill"] <= 0.45
            and comp["interior_alpha_frac"] <= 0.20)


def elyra_final_fails(name, direction, state, bbox, w, h, scale,
                      n_opaque, purple, blue, blue_upper_central,
                      detached_max, halo_filled=False):
    # detached_max excludes a detached halo ring (thin, hollow,
    # gold, upper -- MC1); halo_filled flags a filled gold disc.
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
    if halo_filled:
        fails.append("halo interior filled (gold disc, not a thin "
                     "ring with transparent interior, MC1/121 §9.7)")
    if ("idle" in base or state == "idle") and "halo" not in base:
        limit = 50 * scale * scale
        if detached_max >= limit:
            fails.append(f"detached component {detached_max}px in idle "
                         f"(>= {limit:.0f}px; floating crystals are "
                         f"ditched in idle, D24/cycle-15)")
    return fails



def check_file(path, tier, size, master=False, palette=None,
               max_colours=0, elyra_final=False, layers=False,
               mc_ready=False):
    if mc_ready:
        elyra_final = layers = True
    layer = layer_of(path) if layers else None
    base = os.path.basename(path).lower()
    r = {"file": path, "status": "PASS", "fails": [], "warns": [], "metrics": {}}
    try:
        im = Image.open(path)
    except Exception as e:
        r["fails"].append(f"unreadable: {e}"); r["status"] = "FAIL"; return r
    if im.format != "PNG":
        r["fails"].append(f"not PNG ({im.format})")
    scale = 2.0 if master else 1.0
    r["metrics"].update(master=bool(master), layer=layer,
                        mc_ready=bool(mc_ready),
                        runtime_cell=list(TIER_SIZE.get(tier, size)))
    if im.size != size:
        kind = "master" if master else "cell"
        r["fails"].append(
            f"{kind} {im.size[0]}x{im.size[1]} != {size[0]}x{size[1]}"
            + (" (512x768 master in 256x384 cell, D23; use --master)"
               if not master and im.size == (512, 768)
               and TIER_SIZE.get(tier) == (256, 384) else ""))
    if im.mode not in ("RGBA", "LA", "PA"):
        r["fails"].append(f"no alpha channel (mode {im.mode})")
        r["status"] = "FAIL"; return r
    im = im.convert("RGBA")
    w, h = im.size
    px = list(im.getdata())
    opaque = [p for p in px if p[3] > 128]
    semi = sum(1 for p in px if 0 < p[3] <= 254)
    stray = sum(1 for p in px if 1 <= p[3] <= 16)
    n_op = len(opaque)
    r["metrics"].update(
        width=w, height=h, opaque=n_op,
        opaque_frac=round(n_op / max(1, w * h), 4),
        transparent_frac=round(
            sum(1 for p in px if p[3] == 0) / max(1, w * h), 4),
        semi_px=semi, stray_alpha_px=stray,
        semi_frac=round(semi / max(1, n_op + semi), 4))
    # Body-mass checks apply to the composite and the body layer
    # only; a halo/core/weapon/effects layer is mostly transparent
    # by design and must not fail them (121 §5).
    if layer in (None, "body"):
        if not (0.05 <= n_op / max(1, w * h) <= 0.85):
            r["fails"].append(
                f"opaque fraction {n_op/(w*h):.2%} outside 5-85%")
    if layer != "effects":
        if semi / max(1, n_op + semi) > 0.05:
            r["fails"].append("semi-transparent share >5% (120 M8)")
        elif semi / max(1, n_op + semi) > 0.03:
            r["warns"].append("semi-transparent share >3% (120 M8)")
    if mc_ready and layer != "effects" and stray:
        r["fails"].append(
            f"stray alpha 1-16 on {stray}px (MC-ready transparent "
            f"background: alpha is 0, controlled edge, or opaque)")
    if mc_ready and layer != "effects" and semi:
        # Controlled edge only: semi within 2px of opaque (120 M8).
        # A semi wash floating in transparent space (filled halo
        # interior, baked glow) is not an edge.
        mask = im.getchannel("A").point(lambda v: 255 if v > 128 else 0)
        near = mask.filter(ImageFilter.MaxFilter(5)).getdata()
        far = sum(1 for p, m in zip(px, near)
                  if 0 < p[3] <= 254 and not m)
        r["metrics"]["semi_far_px"] = far
        if far:
            r["fails"].append(
                f"semi-transparent {far}px >2px from opaque "
                f"silhouette (120 M8 controlled edge / MC1)")
    bbox = im.getchannel("A").getbbox()
    if bbox is None:
        r["metrics"]["empty"] = True
        if layer is None:
            r["fails"].append("fully transparent")
        elif layer in ("body", "scarf-skirt"):
            r["fails"].append(f"{layer} layer fully transparent")
        elif layer == "halo" and not re.search(r"(^|_)h4(_|$|\.)", base):
            r["fails"].append(
                "halo layer fully transparent (empty only at H4, "
                "story end; full thin ring early, MC1)")
        elif layer == "core" and direction_of(path) in BACK_DIRS:
            r["fails"].append(
                "core layer empty on back view (blue spine core "
                "required, back only)")
        elif layer == "weapon" and "attack" in base:
            r["fails"].append("weapon layer empty in attack state")
        # core front/side, weapon idle, effects: empty is correct.
        r["status"] = "FAIL" if r["fails"] else "PASS"
        return r
    r["metrics"]["empty"] = False
    r["metrics"]["bbox"] = bbox
    pad = 2 * scale
    if bbox[0] < pad or bbox[1] < pad or bbox[2] > w - pad or bbox[3] > h - pad:
        r["fails"].append(f"edge contact / padding <{pad:.0f}px bbox={bbox}")
    elif min(bbox[0], bbox[1], w - bbox[2]) < 4 * scale:
        r["warns"].append(
            f"padding {pad:.0f}-{4 * scale - 1:.0f}px "
            f"(design >={4 * scale:.0f}px, 121 §1) bbox={bbox}")
    r["metrics"]["body_h"] = bbox[3] - bbox[1]
    if tier == "elyra" and layer in (None, "body") \
            and not re.search(r"(death|down)", base):
        lo, hi = 300 * scale, 364 * scale
        if not lo <= bbox[3] - bbox[1] <= hi:
            r["warns"].append(
                f"Elyra body height {bbox[3]-bbox[1]}px outside "
                f"{lo:.0f}-{hi:.0f} (121 §1)")
    for cx, cy in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if im.getpixel((cx, cy))[3] > 0:
            r["fails"].append("non-transparent corner"); break
    if mc_ready:
        edge = sum(1 for x in range(w)
                   if px[x][3] or px[(h - 1) * w + x][3]) + \
            sum(1 for y in range(h)
                if px[y * w][3] or px[y * w + w - 1][3])
        r["metrics"]["edge_alpha_px"] = edge
        if edge:
            r["fails"].append(
                f"non-transparent frame edge on {edge}px "
                f"(MC-ready transparent padding, no baked border)")
    # feet origin: pivot (w/2, h - 16*h/384); composite/body only
    pivot_y = h - 16 * h / 384
    if tier != "shard" and layer in (None, "body"):
        if abs(bbox[3] - pivot_y) > 12 * scale:
            r["fails"].append(f"bbox bottom {bbox[3]} far from feet line {pivot_y:.0f}")
        elif abs(bbox[3] - pivot_y) > 4 * scale:
            r["warns"].append(
                f"bbox bottom {bbox[3]} vs feet line {pivot_y:.0f} "
                f"(>{4 * scale:.0f}px)")
        # alpha-weighted centroid of the feet band (bottom of bbox),
        # so cloak/weapon overhang above the feet cannot skew centre
        band = max(4, round(32 * h / 384))
        y0 = max(bbox[1], bbox[3] - band)
        alpha = im.getchannel("A")
        num = den = 0.0
        for y in range(y0, bbox[3]):
            for x in range(bbox[0], bbox[2]):
                a = alpha.getpixel((x, y))
                if a > 0:
                    num += a * (x + 0.5); den += a
        feet_cx = num / den if den else (bbox[0] + bbox[2]) / 2
        # Sole-contact anchor: centroid of the bottommost rows,
        # where the boots actually meet the ground line.
        contact = max(2, round(4 * scale))
        cnum = cden = 0.0
        for y in range(max(bbox[1], bbox[3] - contact), bbox[3]):
            for x in range(bbox[0], bbox[2]):
                a = alpha.getpixel((x, y))
                if a > 128:
                    cnum += x + 0.5; cden += 1
        sole_cx = cnum / cden if cden else feet_cx
        r["metrics"].update(
            feet_cx=round(feet_cx, 1), sole_cx=round(sole_cx, 1),
            feet_anchor=[round(feet_cx, 1), bbox[3]],
            pivot=[w / 2, pivot_y],
            anchor_dx=round(feet_cx - w / 2, 1),
            anchor_dy=round(bbox[3] - pivot_y, 1))
        if abs(feet_cx - w / 2) > 40 * scale:
            r["fails"].append(
                f"feet centre x {feet_cx:.0f} vs {w/2:.0f} "
                f"(>{40 * scale:.0f}px)")
        elif abs(feet_cx - w / 2) > 16 * scale:
            r["warns"].append(
                f"feet centre x {feet_cx:.0f} vs {w/2:.0f} "
                f"(>{16 * scale:.0f}px design target)")
        # MC-ready idle/standing: design target is the gate
        # (sole +-4px cell, centre +-16px cell, 121 §1). Moving
        # states (walk/attack/hurt/death) keep the general bands
        # above; their anchor is reported, not gated here.
        standing = not re.search(
            r"(walk|run|attack|hurt|death|down|dash)", base)
        if mc_ready and standing and (
                abs(bbox[3] - pivot_y) > 4 * scale
                or abs(feet_cx - w / 2) > 16 * scale):
            r["fails"].append(
                f"feet anchor ({feet_cx:.0f},{bbox[3]}) off pivot "
                f"({w/2:.0f},{pivot_y:.0f}) beyond MC-ready design "
                f"target (dx<={16 * scale:.0f}px, "
                f"dy<={4 * scale:.0f}px, 121 §1)")
    # identity colours. Navy/blue scan (metrics only, D21):
    # alpha > 16 (fringe counts, alpha=0 dilation RGB does not).
    # Presence scan: opaque > 128.
    def is_navy(R, G, B):
        return B >= 50 and B > R + 25 and B > G + 15 and R < 100 and G < 120 and R <= G + 10
    def is_blue(R, G, B):
        return B > 100 and B > R + 40 and B > G + 25 and R <= G + 10
    def cnt(pred):
        return sum(1 for R, G, B, A in opaque if pred(R, G, B))
    navy = blue = 0
    bad = set()
    for i, (R, G, B, A) in enumerate(px):
        if A <= 16:
            continue
        if is_navy(R, G, B):
            navy += 1; bad.add((i % w, i // w))
        if is_blue(R, G, B):
            blue += 1; bad.add((i % w, i // w))
    max_comp = 0
    while bad:
        stack = [bad.pop()]; comp = 0
        while stack:
            x, y = stack.pop(); comp += 1
            for q in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if q in bad:
                    bad.remove(q); stack.append(q)
        max_comp = max(max_comp, comp)
    white = cnt(lambda R, G, B: R > 200 and G > 200 and B > 200)
    purple = cnt(lambda R, G, B: R > 50 and B > R + 10 and B > G + 30 and R > G)
    red = cnt(lambda R, G, B: R > 120 and R > G + 50 and R > B + 50)
    r["metrics"].update(navy=navy, blue=blue, navy_blue_max_component=max_comp,
                        white=white, purple=purple, red=red)
    # D21: blue/navy allowed on every tier (incl. Elyra blue chest
    # core) -- navy/blue/max_comp above are reported metrics only,
    # never FAIL/WARN. No navy purge is owed.
    gold = cnt(_is_gold)
    r["metrics"].update(gold=gold,
                        purple_frac=round(purple / max(1, n_op), 4))
    if tier == "elyra" and layer is None:
        for name, c in (("white", white), ("purple", purple), ("red", red)):
            if c < 20:
                r["warns"].append(f"Elyra identity colour {name} nearly absent ({c}px; ok for back view)")
    if mc_ready and layer is None and purple > 0.15 * max(1, n_op):
        r["fails"].append(
            f"purple {purple / max(1, n_op):.1%} of opaque >15% "
            f"(scarf + inside lining only, 121 MC-ready)")
    if layers and layer == "halo":
        fill, interior = halo_interior(px, w, bbox)
        r["metrics"].update(halo_fill_frac=round(fill, 4),
                            halo_interior_alpha_frac=round(interior, 4))
        if fill > 0.45 or interior > 0.20:
            r["fails"].append(
                f"halo interior not transparent (fill {fill:.0%}, "
                f"interior alpha {interior:.0%}; thin ring only, "
                f"MC1/121 §9.7)")
        if mc_ready and gold < 0.3 * max(1, n_op):
            r["fails"].append(
                f"halo layer not gold-dominant ({gold}/{n_op}px, "
                f"full thin gold halo, MC1)")
    if mc_ready and layer == "scarf-skirt" and purple < 20:
        r["fails"].append(
            "scarf-skirt layer carries no purple scarf/lining "
            "(purple scarf + inside lining only)")
    if mc_ready and layer == "weapon" and "idle" in base:
        r["fails"].append(
            "weapon layer non-empty in idle (daggers hidden, "
            "0 floating crystals, D24/D26)")
    if tier == "shard" and white < 0.3 * max(1, n_op):
        r["fails"].append("shard not white-family dominant")
    # Shared-palette / colour-count gate (cycle-15: 128 shared).
    if palette is not None or max_colours:
        # MC-ready: semi edge RGB must be palette colours too
        # (despilled edge, 120 §5); general mode counts opaque.
        alpha_min = 16 if mc_ready else 128
        used = {}
        for R, G, B, A in px:
            if A > alpha_min:
                used[(R, G, B)] = used.get((R, G, B), 0) + 1
        r["metrics"].update(colours_used=len(used),
                            palette_alpha_min=alpha_min)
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
        direction = direction_of(path)
        x0 = bbox[0] + 0.35 * (bbox[2] - bbox[0])
        x1 = bbox[0] + 0.65 * (bbox[2] - bbox[0])
        y0 = bbox[1] + 0.10 * (bbox[3] - bbox[1])
        y1 = bbox[1] + 0.55 * (bbox[3] - bbox[1])
        blue_uc = sum(1 for i, (R, G, B, A) in enumerate(px)
                      if A > 128 and is_blue(R, G, B)
                      and x0 <= i % w < x1 and y0 <= i // w < y1)
        comps = component_stats(px, w, h)
        detached = comps[1]["size"] if len(comps) > 1 else 0
        # A detached halo ring is not a floating crystal; a
        # detached filled gold disc is a halo-interior FAIL.
        non_halo = [c for c in comps[1:] if not _halo_like(c, h)]
        halo_filled = any(
            c["bbox"][1] < 0.35 * h and c["gold_frac"] > 0.3
            and (c["fill"] > 0.45 or c["interior_alpha_frac"] > 0.20)
            for c in comps[1:])
        r["metrics"].update(
            direction=direction, blue_upper_central=blue_uc,
            detached_components=len(comps),
            detached_max_px=detached,
            detached_nonhalo_max_px=max(
                (c["size"] for c in non_halo), default=0))
        if layer is None:
            r["fails"] += elyra_final_fails(
                path, direction, None, bbox, w, h, scale, n_op,
                purple, blue, blue_uc,
                r["metrics"]["detached_nonhalo_max_px"],
                halo_filled=halo_filled)
        elif layer == "body":
            # Spine core / scarf live on their own layers; the
            # body layer alone must still be master-size and
            # carry no detached idle crystal / filled halo.
            if (w, h) != ELYRA_MASTER_SIZE:
                r["fails"].append(
                    f"elyra-final master {w}x{h} != 512x768 "
                    f"(256x384 runtime cell)")
            if halo_filled:
                r["fails"].append(
                    "halo interior filled in body layer (halo is "
                    "its own layer, MC1/MC4)")
            if "idle" in base and \
                    r["metrics"]["detached_nonhalo_max_px"] >= \
                    50 * scale * scale:
                r["fails"].append(
                    f"detached component "
                    f"{r['metrics']['detached_nonhalo_max_px']}px "
                    f"in idle body layer (floating crystal or "
                    f"segmentation tear; hiding other layers must "
                    f"not leave a floating chunk, D24/MC4)")
        elif layer == "core":
            if direction in BACK_DIRS and blue < max(
                    20, round(0.0005 * n_op)):
                r["fails"].append(
                    "core layer carries no blue spine core on "
                    "back view (upper back only)")
            if direction in FRONT_SIDE_DIRS and blue > max(
                    50, round(0.001 * n_op)):
                r["fails"].append(
                    "core layer blue on front/side view (spine "
                    "core is back-only, no chest/side core)")
        # scarf-skirt/halo/weapon/effects layers: size, palette,
        # transparency and layer rules above are their gate;
        # composite identity checks run on the composite.
    r["status"] = "FAIL" if r["fails"] else ("WARN" if r["warns"] else "PASS")
    return r


def _layer_batch(files, batch_warns):
    """Layer-set completeness + exact recomposite (121 §5 MC4).

    Groups share a basename modulo the layer token (same dir).
    Every group with any layer file must carry all six layers;
    a supplied composite must equal the alpha-composite of its
    layers on every alpha>0 pixel. No composite = recomposite
    NOT RUN (warn), never silently PASS.
    """
    fails = []
    groups = defaultdict(dict)   # key -> layer-or-None -> path
    for f in files:
        key, layer = layer_group_key(f), layer_of(f)
        if layer in groups[key]:
            fails.append(
                f"layer set {key[1]}: duplicate "
                f"{layer or 'composite'} file {f}")
        groups[key][layer] = f
    for key, members in sorted(groups.items()):
        if not any(layer is not None for layer in members):
            continue  # composite-only invocation: nothing to toggle
        missing = [layer for layer in LAYERS if layer not in members]
        if missing:
            fails.append(
                f"layer set {key[1]}: missing layers {missing} "
                f"(true separate layers body/scarf-skirt/halo/"
                f"core/weapon/effects, 121 §5)")
            continue
        composite = members.get(None)
        if composite is None:
            batch_warns.append(
                f"layer set {key[1]}: recomposite NOT RUN "
                f"(no composite supplied)")
            continue
        try:
            canvas = None
            for layer in LAYERS:
                with Image.open(members[layer]) as im:
                    rgba = im.convert("RGBA")
                if canvas is None:
                    canvas = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
                if rgba.size != canvas.size:
                    fails.append(
                        f"layer set {key[1]}: {layer} canvas "
                        f"{rgba.size} != {canvas.size}")
                    break
                canvas.alpha_composite(rgba)
            else:
                with Image.open(composite) as im:
                    want = im.convert("RGBA")
                if want.size != canvas.size:
                    fails.append(
                        f"layer set {key[1]}: composite canvas "
                        f"{want.size} != layers {canvas.size}")
                else:
                    diff = sum(1 for got, exp in zip(
                        canvas.getdata(), want.getdata())
                        if (got[3] or exp[3]) and got != exp)
                    if diff:
                        fails.append(
                            f"layer set {key[1]}: recomposite "
                            f"differs from composite on {diff}px "
                            f"(baked copy/hole/ghost, MC4/121 §5)")
        except Exception as e:  # unreadable layer/composite
            fails.append(f"layer set {key[1]}: recomposite error {e}")
    return fails


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+", help="PNG files or directories")
    ap.add_argument("--tier", choices=sorted(TIER_SIZE), default="elyra")
    ap.add_argument("--size", help="override cell WxH, e.g. 512x640")
    ap.add_argument("--master", action="store_true",
                    help="D23 authored-master mode: loose PNGs for "
                         "256x384 tiers must be 512x768 (authored "
                         "in the 256x384 runtime cell); "
                         "mutually exclusive with --size")
    ap.add_argument("--directions", type=int, choices=(8, 16), default=8)
    ap.add_argument("--no-directions", action="store_true",
                    help="skip direction completeness (single-file/"
                         "partial-set mode); per-file checks still run")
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
                         "no idle crystals, no ear layers")
    ap.add_argument("--layers", action="store_true",
                    help="true separate layers (121 §5): layer-token "
                         "files (_body_/_scarf_/_halo_/_core_/"
                         "_weapon_/_effects_) checked as layers, "
                         "all six required per group, recomposite "
                         "exact vs a supplied composite")
    ap.add_argument("--mc-ready", action="store_true",
                    help="MC-ready (121 cycle-21 §9.7): implies "
                         "--elyra-final + --layers, plus transparent "
                         "frame/stray-alpha, halo interior, idle "
                         "feet-anchor design target, purple <15%%, "
                         "palette incl. semi edge RGB")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    palette = None
    if a.palette:
        try:
            palette = load_palette(a.palette)
        except Exception as e:
            print(f"FAIL: palette: {e}", file=sys.stderr); return 2
    if a.mc_ready:
        a.elyra_final = a.layers = True
    if a.layers and a.tier != "elyra":
        ap.error("--layers/--mc-ready require --tier elyra "
                 "(121 Elyra layer stack)")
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
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += sorted(os.path.join(p, f) for f in os.listdir(p)
                            if f.lower().endswith(".png"))
        elif os.path.isfile(p):
            files.append(p)
        else:
            print(f"FAIL: no such path {p}", file=sys.stderr); return 2
    if not files:
        print("FAIL: no PNGs found", file=sys.stderr); return 2
    results = [check_file(f, a.tier, size, master=a.master,
                          palette=palette, max_colours=a.max_colours,
                          elyra_final=a.elyra_final, layers=a.layers,
                          mc_ready=a.mc_ready)
               for f in files]
    batch_fails, batch_warns = [], []
    if a.layers:
        batch_fails += _layer_batch(files, batch_warns)
    # direction completeness, grouped by name with direction token removed.
    # With layers, composites carry the direction set (body layers
    # if no composite supplied); layer files must not invent sets.
    dir_files = files
    if a.layers:
        dir_files = [f for f in files if layer_of(f) is None] or \
            [f for f in files if layer_of(f) == "body"]
    groups = defaultdict(set)
    for f in dir_files:
        base = os.path.basename(f).lower()
        m = DIR_RE.search(base)
        if m:
            groups[DIR_RE.sub("_DIR_", base, count=1)].add(m.group(1))
    want = set(DIRS8 if a.directions == 8 else DIRS16)
    if not a.no_directions and a.tier != "shard" and not groups:
        batch_fails.append("no direction tokens found (use --no-directions only "
                           "for single-file/partial-set checks)")
    for g, have in sorted(groups.items()) if not a.no_directions else []:
        # 121 §3 subset-state exception; all other states full set.
        # Death/down: full set (cycle19; runtime death_<dir> x8).
        # Talk/interact: front-arc subset {s,se,sw} (detailed NPCs)
        # OR full set (cycle20; named-cast runtime talk_<dir> x8).
        if re.search(r"(interact|talk)", g):
            expect = want if have == want else {"s", "se", "sw"}
        elif re.search(r"(work|routine)", g):
            expect = None  # authored subset: any non-empty subset of want
        else:
            expect = want
        if expect is None:
            if not have or have - want:
                batch_fails.append(f"direction set {g}: authored subset has extra {sorted(have-want)}")
        elif have != expect:
            batch_fails.append(f"direction set {g}: missing {sorted(expect-have)} extra {sorted(have-expect)}")
    # duplicate hashes: same bytes serving two directions = a copy
    # pretending to be authored/mirrored (FAIL); same-direction
    # duplicate may be a held pose (WARN, record in manifest)
    seen = {}
    empty = {r["file"] for r in results if r["metrics"].get("empty")}
    for f in files:
        if f in empty:
            continue  # empty core/weapon/effects layers are identical by design
        digest = hashlib.sha256(open(f, "rb").read()).hexdigest()
        m = DIR_RE.search(os.path.basename(f).lower())
        d = m.group(1) if m else None
        if digest in seen:
            prev_f, prev_d = seen[digest]
            if d and prev_d and d != prev_d:
                batch_fails.append(f"duplicate frame across directions ({prev_d}/{d}): {f} == {prev_f}")
            else:
                batch_warns.append(f"duplicate frame: {f} == {prev_f}")
        else:
            seen[digest] = (f, d)
    for f in files:
        base = os.path.basename(f).lower()
        if a.tier == "elyra" and has_ear_token(f):
            batch_fails.append(
                f"ear layer {f}: NO ear units (D22/cycle-15)")
        if "idle" in base and re.search(r"(shard|crystal)", base):
            batch_fails.append(
                f"idle crystal layer {f}: D24 ditched/paused, "
                f"expected {EXPECTED_IDLE_CRYSTALS} floating "
                f"idle crystals")
    if a.expect_shards:
        shards = [f for f in files if re.search(r"(shard|crystal)", os.path.basename(f), re.I)]
        if len(shards) != a.expect_shards:
            batch_fails.append(f"shard count {len(shards)} != {a.expect_shards}")
    failed = batch_fails or any(r["fails"] for r in results)
    if a.json:
        print(json.dumps({"results": results, "batch_fails": batch_fails,
                          "batch_warns": batch_warns,
                          "master": bool(a.master),
                          "elyra_final": bool(a.elyra_final),
                          "layers": bool(a.layers),
                          "mc_ready": bool(a.mc_ready),
                          "palette_colours": (len(palette)
                                              if palette else None),
                          "max_colours": a.max_colours or None,
                          "runtime_cell": list(TIER_SIZE[a.tier]),
                          "verdict": "FAIL" if failed else "PASS"}, indent=2))
    else:
        for r in results:
            print(f"{r['status']:4} {r['file']}")
            for x in r["fails"]:
                print(f"     FAIL {x}")
            for x in r["warns"]:
                print(f"     WARN {x}")
        for x in batch_fails:
            print(f"FAIL batch: {x}")
        for x in batch_warns:
            print(f"WARN batch: {x}")
        print("VERDICT", "FAIL" if failed else "PASS",
              f"({len(files)} files, tier={a.tier}, cell={size[0]}x{size[1]}"
              f"{' master D23' if a.master else ''}"
              f"{' mc-ready' if a.mc_ready else ''}"
              f"{' layers' if a.layers and not a.mc_ready else ''})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
