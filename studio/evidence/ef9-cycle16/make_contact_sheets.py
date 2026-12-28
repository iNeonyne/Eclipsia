#!/usr/bin/env python3
"""EF9 look-pack contact sheets: labelled grids from capture PNGs.
Maker tool only; reads PNGs in this dir, writes sheet_*.png here.
Missing inputs are reported and skipped, never substituted."""
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
DETAILED = ["shrine_keeper", "guard_captain", "innkeeper",
            "scout_cartographer", "smith", "messenger_boy"]

SHEETS = {
    "sheet_elyra_8dir": (
        [f"elyra_idle_{d}" for d in DIRS]
        + [f"elyra_walk_{d}" for d in DIRS], 4),
    "sheet_shards_forms": (
        ["shards_orbit_idle_s", "shards_form_dual", "shards_form_sword",
         "shards_form_scythe", "shards_ultimate"], 3),
    "sheet_npc_named": (
        [f"npc_named_{i}" for i in
         ["alba", "nia", "maren", "millow_repairer", "ford_trader"]], 3),
    "sheet_npc_detailed_routes": (
        [f"npc_detailed_{i}_home" for i in DETAILED]
        + [f"npc_detailed_{i}_route_walk" for i in DETAILED], 4),
    "sheet_enemies": (
        ["enemy_lineup"]
        + [f"enemy_remnant_soldier_{d}" for d in DIRS], 3),
    "sheet_truescale_d25": (
        ["town_plaza_ortho9", "town_d25_truescale_composite",
         "town_d25_truescale_crop3x", "town_inengine_contact_crop3x"], 2),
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
    out_path = os.path.join(HERE, name + ".png")
    out.save(out_path)
    print(f"SHEET {name} {out.size} missing={missing}")
    return missing


def main():
    all_missing = []
    for name, (stems, cols) in SHEETS.items():
        all_missing += sheet(name, stems, cols)
    print("MISSING", all_missing)
    return 1 if all_missing else 0


if __name__ == "__main__":
    sys.exit(main())
