#!/usr/bin/env python3
"""Character sprite set audit (cycle2) -- READ ONLY.

Inventory vs 256x384 cell / 8-dir / 12-shard / skin-hands / navy
spec, residency offenders and shipping-set buckets. Reads image
headers and (with --color) pixels; never writes to assets.

Usage: python3 audit_character_sprites.py [--color] [--json]
Run from repo root. Colour proxies are heuristics for maker
conformance only; identity/look verdict is Neonyne's.
"""
import collections
import glob
import json
import math
import os
import re
import sys

from PIL import Image

ROOTS = ["game/assets/characters", "game/assets/npc_detailed_ch1"]
MIB = 1048576.0


def img_size(path):
    try:
        with Image.open(path) as im:
            return im.size
    except Exception:
        return (0, 0)


def bucket(paths):
    rgba = sum(w * h * 4 for w, h in (img_size(p) for p in paths))
    fbytes = sum(os.path.getsize(p) for p in paths)
    return {"files": len(paths), "rgba_mib": round(rgba / MIB, 2),
            "file_mib": round(fbytes / MIB, 2)}


def inventory():
    out = []
    for root in ROOTS:
        for dirpath, _dirs, files in os.walk(root):
            imgs = [f for f in files
                    if f.lower().endswith((".png", ".jpg", ".jpeg"))]
            if not imgs:
                continue
            sizes = collections.Counter()
            oversize = mipmapped = no_import = 0
            paths = []
            for f in imgs:
                p = os.path.join(dirpath, f)
                paths.append(p)
                w, h = img_size(p)
                sizes[f"{w}x{h}"] += 1
                if w > 2048 or h > 2048:
                    oversize += 1
                imp = p + ".import"
                if not os.path.exists(imp):
                    no_import += 1
                elif "mipmaps/generate=true" in open(imp).read():
                    mipmapped += 1
            b = bucket(paths)
            out.append({"dir": dirpath, **b, "oversize_gt2048": oversize,
                        "mipmapped": mipmapped, "no_import": no_import,
                        "top_sizes": sizes.most_common(4)})
    return sorted(out, key=lambda d: -d["rgba_mib"])


def tres_summary():
    out = []
    pats = ["game/assets/characters/cast_ch1/*_spriteframes.tres",
            "game/assets/npc_detailed_ch1/spriteframes_y368/*.tres",
            "game/assets/characters/elyra_ch1/*_spriteframes.tres"]
    for pat in pats:
        for p in sorted(glob.glob(pat)):
            t = open(p).read()
            names = re.findall(r'"name": &"([^"]+)"', t)
            rects = re.findall(
                r"Rect2\(([\d.]+), ([\d.]+), ([\d.]+), ([\d.]+)\)", t)
            sizes = collections.Counter(
                f"{float(w):.0f}x{float(h):.0f}"
                for _x, _y, w, h in rects)
            dirs = sorted({n.rsplit("_", 1)[-1] for n in names
                           if n.rsplit("_", 1)[-1] in
                           ("s", "se", "e", "ne", "n", "nw", "w", "sw")})
            out.append({"tres": os.path.basename(p), "anims": len(names),
                        "region_sizes": dict(sizes), "dirs": dirs})
    return out


def shard_json():
    p = "game/assets/characters/elyra_ch1/elyra_shard_forms.json"
    data = json.load(open(p))
    acts, dirs = collections.Counter(), collections.Counter()
    out_of_cell = 0
    min_pair, worst = 1e9, None
    for key, entry in data.items():
        parts = key.rsplit("_", 2)
        acts["_".join(parts[:-2])] += 1
        dirs[parts[-2]] += 1
        for s in entry:
            if not (0 <= s["x"] < 256 and 0 <= s["y"] < 384):
                out_of_cell += 1
        for a in range(len(entry)):
            for b in range(a + 1, len(entry)):
                d = math.hypot(entry[a]["x"] - entry[b]["x"],
                               entry[a]["y"] - entry[b]["y"])
                if d < min_pair:
                    min_pair, worst = d, key
    return {"entries": len(data), "actions": dict(acts),
            "dirs": dict(dirs),
            "all_12": all(len(v) == 12 for v in data.values()),
            "out_of_cell_centres": out_of_cell,
            "min_pair_px": round(min_pair, 2), "min_pair_key": worst}


def shipping_buckets():
    """Runtime-referenced closure vs co-shipped candidate sets.

    Referenced = named by game/scripts (controller BODY/SHARD
    frames, npc_sprite_layer cast+NPC tres) or by those tres.
    Everything else in the character dirs ships today only
    because export_filter=all_resources with no exclude for it.
    """
    g = glob.glob
    buckets = {
        "runtime_elyra_ch1_body+shards": (
            g("game/assets/characters/elyra_ch1/atlas/*.png")
            + g("game/assets/characters/elyra_ch1/shards/*.png")),
        "unreferenced_elyra_ch1_emissive+shadow+rig+preview": (
            g("game/assets/characters/elyra_ch1/emissive/*.png")
            + g("game/assets/characters/elyra_ch1/shadow/*.png")
            + g("game/assets/characters/elyra_ch1/rig_layers/*.png")
            + g("game/assets/characters/elyra_ch1/*.png")),
        "runtime_cast_alba_maren_nia_atlas": [
            f"game/assets/characters/cast_ch1/{n}_atlas.png"
            for n in ("alba", "maren", "nia")],
        "unreferenced_cast_enemy_atlas_gen": [
            p for p in g("game/assets/characters/cast_ch1/*_atlas.png")
            if not any(k in p for k in
                       ("cast8dir", "core8dir", "idle8dir",
                        "alba_", "maren_", "nia_"))],
        "unreferenced_cast_8dir_gens": (
            g("game/assets/characters/cast_ch1/*cast8dir*.png")
            + g("game/assets/characters/cast_ch1/*core8dir*.png")
            + g("game/assets/characters/cast_ch1/*idle8dir*.png")),
        "runtime_npc_frames+portraits": (
            [p for p in g("game/assets/npc_detailed_ch1/sprites_y368/*.png")
             if "8dir_atlas" not in p]
            + g("game/assets/npc_detailed_ch1/portraits/*.png")),
        "unreferenced_npc_8dir_atlases": g(
            "game/assets/npc_detailed_ch1/sprites_y368/*8dir_atlas*.png"),
        "alternate_elyra_sets": (
            g("game/assets/characters/elyra_hd2d_8dir/**/*.png",
              recursive=True)
            + g("game/assets/characters/elyra_hd2d_16dir/**/*.png",
                recursive=True)
            + g("game/assets/characters/elyra_hd2d_16dir/**/*.jpg",
                recursive=True)
            + g("game/assets/characters/elyra_hd2d_volume/*.png")
            + g("game/assets/characters/elyra_lane3_256/*.png")
            + g("game/assets/characters/elyra/*.png")),
    }
    return {k: bucket(sorted(set(v))) for k, v in buckets.items()}


def color_proxies():
    """Navy = dark blue-leaning mass (b>r+25, g>=r-5, 50<b<190):
    violet shadow/scarf (r>g) and pale crystal (b>=190) excluded
    per Playbook 120 s7.1 'shadows toward violet, never navy'.
    Skin = warm skin-tone cluster; presence only, hands cannot
    be isolated without masks -- visual verdict NOT RUN."""
    import numpy as np

    def audit(paths, label):
        op = navy = violet = skin = white = 0
        for p in paths:
            a = np.asarray(Image.open(p).convert("RGBA")).astype(int)
            al = a[:, :, 3] > 128
            r, gg, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
            op += int(al.sum())
            navy += int((al & (b > 50) & (b < 190) & (b > r + 25)
                         & (gg >= r - 5)).sum())
            violet += int((al & (b > 50) & (b > r + 10)
                           & (r > gg + 10)).sum())
            skin += int((al & (r > 150) & (gg > 85) & (gg < 190)
                         & (b < 160) & (r > gg + 20)
                         & (gg > b + 10)).sum())
            white += int((al & (r > 220) & (gg > 220)
                          & (b > 210)).sum())
        if not op:
            return None
        return {"set": label, "files": len(paths),
                "navy_pct": round(100 * navy / op, 3),
                "violet_pct": round(100 * violet / op, 2),
                "skin_pct": round(100 * skin / op, 2),
                "white_pct": round(100 * white / op, 2)}

    sets = [
        (glob.glob("game/assets/characters/elyra_ch1/atlas/*.png"),
         "elyra_ch1 body (runtime)"),
        (glob.glob("game/assets/characters/elyra_ch1/shards/elyra_*_shards.png"),
         "elyra_ch1 shards (runtime)"),
        ([f"game/assets/characters/elyra_lane3_256/elyra_{d}.png"
          for d in ("s", "se", "e", "ne", "n", "nw", "w", "sw")],
         "elyra_lane3_256 8dir"),
        (glob.glob("game/assets/characters/elyra_hd2d_8dir/*_full.png"),
         "elyra_hd2d_8dir 640 full"),
        (glob.glob("game/assets/characters/elyra_hd2d_volume/*_full.png"),
         "elyra_hd2d_volume full"),
        (glob.glob("game/assets/npc_detailed_ch1/sprites_y368/*8dir_atlas*.png"),
         "npc 8dir atlases (all 6)"),
    ]
    out = [audit(sorted(p), label) for p, label in sets]
    # Per-NPC navy: reserved colour is per-character, not averaged.
    for p in sorted(glob.glob(
            "game/assets/npc_detailed_ch1/sprites_y368/*8dir_atlas*.png")):
        out.append(audit([p], os.path.basename(p)))
    return [o for o in out if o]


def main():
    report = {"inventory": inventory(), "tres": tres_summary(),
              "shard_json": shard_json(),
              "shipping_buckets": shipping_buckets()}
    if "--color" in sys.argv:
        report["color_proxies"] = color_proxies()
    if "--json" in sys.argv:
        print(json.dumps(report, indent=1))
        return
    print("== INVENTORY (RGBA MiB = decoded, audit model) ==")
    for d in report["inventory"]:
        print(f"{d['dir']}: n={d['files']} rgba={d['rgba_mib']}MiB "
              f"file={d['file_mib']}MiB oversize={d['oversize_gt2048']} "
              f"mipmapped={d['mipmapped']} no_import={d['no_import']} "
              f"sizes={d['top_sizes']}")
    print("\n== SHARD JSON ==")
    print(json.dumps(report["shard_json"], indent=1))
    print("\n== SHIPPING BUCKETS ==")
    for k, v in report["shipping_buckets"].items():
        print(f"{k}: n={v['files']} rgba={v['rgba_mib']}MiB "
              f"file={v['file_mib']}MiB")
    print("\n== TRES (anims / regions / dirs) ==")
    for t in report["tres"]:
        print(f"{t['tres']}: anims={t['anims']} "
              f"regions={t['region_sizes']} dirs={t['dirs']}")
    if "color_proxies" in report:
        print("\n== COLOUR PROXIES (% of opaque) ==")
        for c in report["color_proxies"]:
            print(f"{c['set']}: navy={c['navy_pct']}% "
                  f"violet={c['violet_pct']}% skin={c['skin_pct']}% "
                  f"white={c['white_pct']}%")


if __name__ == "__main__":
    main()
