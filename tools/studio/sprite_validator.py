#!/usr/bin/env python3
"""Eclipsia HD-2D sprite validator (workflows/121 §9, 120 §9).

PIL-only (NumPy not required; not a BOUNDARIES-listed dependency).
Checks cell size, alpha, feet origin, identity colours, direction
completeness from filename tokens (skip with --no-directions for
single-file/partial-set checks), and shard count. Subset states
(121 §3 exception): death/down = {s}, interact/talk = {s,se,sw},
work/routine = authored subset; every other state needs the full
direction set. Feet centre = alpha-weighted centroid x of the
bottom band (bottom 32px of bbox, scaled by cell height);
WARN >16px from cell centre (121 §1 design target), FAIL >40px.
Padding (left/right/top): WARN 2-3px, FAIL <2px (design >=4px).

Colour law (BOUNDARIES PB-D4, single threshold in 120 §9 M15,
121 §9 and here): navy/blue is a violation on EVERY tier.
Violation scan counts pixels with alpha > 16 (semi-transparent
fringe counts; alpha 1-16 is stray-alpha noise for the 120 sweep;
alpha=0 RGB is dilation carrier and is not counted as mass).
  navy:  B >= 50 and B > R + 25 and B > G + 15 and R < 100
         and G < 120 and R <= G + 10
  blue:  B > 100 and B > R + 40 and B > G + 25 and R <= G + 10
  (R <= G + 10 keeps violet/purple, where R > G, out of navy/blue.)
FAIL when the largest 4-connected navy-or-blue component is
> 5 px; 1-5 connected px = WARN (hand-fix the speck). No tier
is exempt and there is no percentage allowance.
Identity-presence colours (opaque pixels, alpha > 128):
  white: R,G,B all > 200 ; purple: R > 50, B > R + 10, B > G + 30, R > G
  red:   R > 120 and R > G + 50 and R > B + 50

Exit 0 = no FAIL, 1 = FAIL present, 2 = usage/IO error.
"""
import argparse, hashlib, json, os, re, sys
from collections import defaultdict

try:
    from PIL import Image
except ImportError:
    print("FAIL: Pillow not installed", file=sys.stderr); sys.exit(2)

TIER_SIZE = {"elyra": (256, 384), "npc": (256, 384), "enemy": (256, 384),
             "small": (192, 288), "boss": (384, 512), "shard": (64, 96)}
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
DIRS16 = ["s", "sse", "se", "ese", "e", "ene", "ne", "nne",
          "n", "nnw", "nw", "wnw", "w", "wsw", "sw", "ssw"]
DIR_RE = re.compile(r"_(sse|ese|ene|nne|nnw|wnw|wsw|ssw|se|ne|nw|sw|s|e|n|w)(?:_|$|\.)")


def check_file(path, tier, size):
    r = {"file": path, "status": "PASS", "fails": [], "warns": [], "metrics": {}}
    try:
        im = Image.open(path)
    except Exception as e:
        r["fails"].append(f"unreadable: {e}"); r["status"] = "FAIL"; return r
    if im.format != "PNG":
        r["fails"].append(f"not PNG ({im.format})")
    if im.size != size:
        r["fails"].append(f"cell {im.size[0]}x{im.size[1]} != {size[0]}x{size[1]}")
    if im.mode not in ("RGBA", "LA", "PA"):
        r["fails"].append(f"no alpha channel (mode {im.mode})")
        r["status"] = "FAIL"; return r
    im = im.convert("RGBA")
    w, h = im.size
    px = list(im.getdata())
    opaque = [p for p in px if p[3] > 128]
    semi = sum(1 for p in px if 0 < p[3] <= 254)
    n_op = len(opaque)
    r["metrics"].update(width=w, height=h, opaque=n_op,
                        opaque_frac=round(n_op / max(1, w * h), 4),
                        semi_frac=round(semi / max(1, n_op + semi), 4))
    if not (0.05 <= n_op / max(1, w * h) <= 0.85):
        r["fails"].append(f"opaque fraction {n_op/(w*h):.2%} outside 5-85%")
    if semi / max(1, n_op + semi) > 0.05:
        r["fails"].append("semi-transparent share >5% (120 M8)")
    elif semi / max(1, n_op + semi) > 0.03:
        r["warns"].append("semi-transparent share >3% (120 M8)")
    bbox = im.getchannel("A").getbbox()
    if bbox is None:
        r["fails"].append("fully transparent"); r["status"] = "FAIL"; return r
    r["metrics"]["bbox"] = bbox
    if bbox[0] < 2 or bbox[1] < 2 or bbox[2] > w - 2 or bbox[3] > h - 2:
        r["fails"].append(f"edge contact / padding <2px bbox={bbox}")
    elif min(bbox[0], bbox[1], w - bbox[2]) < 4:
        r["warns"].append(f"padding 2-3px (design >=4px, 121 §1) bbox={bbox}")
    r["metrics"]["body_h"] = bbox[3] - bbox[1]
    if tier == "elyra" and not re.search(r"(death|down)", os.path.basename(path), re.I):
        if not 300 <= bbox[3] - bbox[1] <= 364:
            r["warns"].append(f"Elyra body height {bbox[3]-bbox[1]}px outside 300-364 (121 §1)")
    for cx, cy in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if im.getpixel((cx, cy))[3] > 0:
            r["fails"].append("non-transparent corner"); break
    # feet origin: pivot (w/2, h - 16*h/384)
    pivot_y = h - 16 * h / 384
    if tier != "shard":
        if abs(bbox[3] - pivot_y) > 12:
            r["fails"].append(f"bbox bottom {bbox[3]} far from feet line {pivot_y:.0f}")
        elif abs(bbox[3] - pivot_y) > 4:
            r["warns"].append(f"bbox bottom {bbox[3]} vs feet line {pivot_y:.0f} (>4px)")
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
        r["metrics"]["feet_cx"] = round(feet_cx, 1)
        if abs(feet_cx - w / 2) > 40:
            r["fails"].append(f"feet centre x {feet_cx:.0f} vs {w/2:.0f} (>40px)")
        elif abs(feet_cx - w / 2) > 16:
            r["warns"].append(f"feet centre x {feet_cx:.0f} vs {w/2:.0f} (>16px design target)")
    # identity colours. Violation scan: alpha > 16 (fringe counts,
    # alpha=0 dilation RGB does not). Presence scan: opaque > 128.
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
    if max_comp > 5:
        r["fails"].append(f"NAVY/BLUE mass: largest connected component {max_comp}px > 5px "
                           f"(navy={navy} blue={blue}, alpha>16; BOUNDARIES PB-D4, all tiers)")
    elif max_comp >= 1:
        r["warns"].append(f"navy/blue speck {max_comp}px connected (<=5px; hand-fix, PB-D4)")
    if tier == "elyra":
        for name, c in (("white", white), ("purple", purple), ("red", red)):
            if c < 20:
                r["warns"].append(f"Elyra identity colour {name} nearly absent ({c}px; ok for back view)")
    if tier == "shard" and white < 0.3 * max(1, n_op):
        r["fails"].append("shard not white-family dominant")
    r["status"] = "FAIL" if r["fails"] else ("WARN" if r["warns"] else "PASS")
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+", help="PNG files or directories")
    ap.add_argument("--tier", choices=sorted(TIER_SIZE), default="elyra")
    ap.add_argument("--size", help="override cell WxH, e.g. 512x640")
    ap.add_argument("--directions", type=int, choices=(8, 16), default=8)
    ap.add_argument("--no-directions", action="store_true",
                    help="skip direction completeness (single-file/"
                         "partial-set mode); per-file checks still run")
    ap.add_argument("--expect-shards", type=int, default=0)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    size = TIER_SIZE[a.tier]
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
    results = [check_file(f, a.tier, size) for f in files]
    batch_fails, batch_warns = [], []
    # direction completeness, grouped by name with direction token removed
    groups = defaultdict(set)
    for f in files:
        base = os.path.basename(f).lower()
        m = DIR_RE.search(base)
        if m:
            groups[DIR_RE.sub("_DIR_", base, count=1)].add(m.group(1))
    want = set(DIRS8 if a.directions == 8 else DIRS16)
    if not a.no_directions and a.tier != "shard" and not groups:
        batch_fails.append("no direction tokens found (use --no-directions only "
                           "for single-file/partial-set checks)")
    for g, have in sorted(groups.items()) if not a.no_directions else []:
        # 121 §3 subset-state exception; all other states full set
        if re.search(r"(death|down)", g):
            expect = {"s"}
        elif re.search(r"(interact|talk)", g):
            expect = {"s", "se", "sw"}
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
    for f in files:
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
    if a.expect_shards:
        shards = [f for f in files if re.search(r"(shard|crystal)", os.path.basename(f), re.I)]
        if len(shards) != a.expect_shards:
            batch_fails.append(f"shard count {len(shards)} != {a.expect_shards}")
    failed = batch_fails or any(r["fails"] for r in results)
    if a.json:
        print(json.dumps({"results": results, "batch_fails": batch_fails,
                          "batch_warns": batch_warns,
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
              f"({len(files)} files, tier={a.tier}, cell={size[0]}x{size[1]})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
