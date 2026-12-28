#!/usr/bin/env python3
"""Town/EF9 cycle20 contact sheets + cycle16 diff metrics.
Reads PNGs in this dir, writes sheet_*.png + metrics.json here.
Missing inputs reported, never substituted."""
import hashlib, json, os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
PREV = os.path.join(HERE, "..", "ef9-cycle16")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
DETAILED = ["shrine_keeper", "guard_captain", "innkeeper",
            "scout_cartographer", "smith", "messenger_boy"]
SHEETS = {
    "sheet_elyra_8dir": ([f"elyra_idle_{d}" for d in DIRS]
                         + [f"elyra_walk_{d}" for d in DIRS], 4),
    "sheet_npc_named": ([f"npc_named_{i}" for i in
                         ["alba", "nia", "maren", "millow_repairer",
                          "ford_trader"]], 3),
    "sheet_npc_detailed_routes": (
        [f"npc_detailed_{i}_home" for i in DETAILED]
        + [f"npc_detailed_{i}_route_walk" for i in DETAILED], 4),
    "sheet_town_telegraph_ui": (
        ["town_plaza_ortho9", "town_plaza_wide",
         "town_banner_heraldry_d14_applied", "telegraph_red_circle",
         "telegraph_red_cone_line_ring", "ui_hud_over_town",
         "ui_scrim_pause", "ui_scrim_map", "ui_title"], 3),
}
CELL_W, CELL_H, LABEL_H = 640, 360, 26


def sheet(name, stems, cols):
    rows = (len(stems) + cols - 1) // cols
    out = Image.new("RGB", (cols * CELL_W, rows * (CELL_H + LABEL_H)),
                    (24, 24, 28))
    draw = ImageDraw.Draw(out)
    missing = []
    for i, stem in enumerate(stems):
        x = (i % cols) * CELL_W
        y = (i // cols) * (CELL_H + LABEL_H)
        path = os.path.join(HERE, stem + ".png")
        if os.path.exists(path):
            img = Image.open(path).convert("RGB")
            img.thumbnail((CELL_W, CELL_H))
            out.paste(img, (x + (CELL_W - img.width) // 2, y))
        else:
            missing.append(stem)
            draw.rectangle([x, y, x + CELL_W - 1, y + CELL_H - 1],
                           outline=(200, 60, 60))
            draw.text((x + 12, y + CELL_H // 2), "MISSING / NOT RUN",
                      fill=(255, 120, 120))
        draw.text((x + 8, y + CELL_H + 6), stem + ".png",
                  fill=(235, 235, 235))
    out.save(os.path.join(HERE, name + ".png"))
    print(f"SHEET {name} {out.size} missing={missing}")
    return missing


def metrics():
    rows = {}
    for fn in sorted(os.listdir(HERE)):
        if not fn.endswith(".png") or fn.startswith("sheet_"):
            continue
        p = os.path.join(HERE, fn)
        img = Image.open(p).convert("RGB")
        px = list(img.getdata())
        blue = sum(1 for r, g, b in px if b > r + 15 and b >= g)
        row = {"size": list(img.size),
               "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()[:16],
               "blue_dominant_pct": round(100.0 * blue / len(px), 2)}
        prev = os.path.join(PREV, fn)
        if os.path.exists(prev):
            old = Image.open(prev).convert("RGB")
            if old.size == img.size:
                diff = sum(1 for a, b in zip(px, old.getdata())
                           if abs(a[0]-b[0]) + abs(a[1]-b[1])
                           + abs(a[2]-b[2]) > 24)
                row["changed_vs_cycle16_pct"] = round(
                    100.0 * diff / len(px), 2)
        rows[fn] = row
    json.dump(rows, open(os.path.join(HERE, "metrics.json"), "w"),
              indent=1, sort_keys=True)
    for k, v in rows.items():
        print(k, v)
    return rows


if __name__ == "__main__":
    missing = []
    for n, (stems, cols) in SHEETS.items():
        missing += sheet(n, stems, cols)
    metrics()
    print("MISSING", missing)
    sys.exit(1 if missing else 0)
