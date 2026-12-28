#!/usr/bin/env python3
"""EF9 cycle16 true-scale D25 Elyra-in-town composite (maker preview only).

NOT an in-engine capture and NOT integration: the D25 locked-design
cycle-15 runtime cells (256x384, candidate, look NOT RUN) are
composited onto this cycle's fresh in-engine town_plaza_ortho9.png
at production scale, with an EnvFit contact ellipse, so Neonyne can
judge true-scale read + grounding in town. The in-engine Elyra in
the plate itself is still the pre-D25 sprite (12 crystals); she is
left visible, unretouched, for comparison.

Scale math (game/scripts/hd2d/env_fit.gd + controller):
  production ortho size 9.0 m over 720 px  -> 80 screen px / m
  runtime cell display_height_m = 2.07 m   -> cell = 165.6 px tall,
                                              110.4 px wide on screen
  contact ellipse: rx = 0.181 * figure_H_m, screen h/w = 0.33,
                   core alpha 0.38 (EnvFit CONTACT_* constants)
Feet: actual alpha-bbox bottom aligned to the ellipse centre.
(The D25 cells' feet sit at y=375-377 vs the 368 baseline row;
that offset is recorded in metrics, not silently corrected.)
"""
import json
import os

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
LAYERS = os.path.join(HERE, "..", "elyra-final-cycle15", "layers")
PX_PER_M = 720.0 / 9.0          # ortho9
DISPLAY_H_M = 2.07              # runtime cell height, m
CELL_W, CELL_H = 256, 384
CELL_SCREEN_H = DISPLAY_H_M * PX_PER_M          # 165.6
CELL_SCREEN_W = CELL_SCREEN_H * CELL_W / CELL_H  # 110.4

# Ground points (feet centre, screen px) on open plaza tiles,
# clear of the in-engine Elyra / NPCs / props in the plate.
PLACEMENTS = [
    ("front", "elyra_front_cell_256x384.png", (365, 470)),
    ("back", "elyra_back_cell_256x384.png", (475, 435)),
    ("side", "elyra_side_cell_256x384.png", (255, 500)),
]


def contact_ellipse(base, cx, cy, figure_h_m):
    rx = 0.181 * figure_h_m * PX_PER_M
    ry = rx * 0.33
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(shadow)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
              fill=(0, 0, 0, int(255 * 0.38)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(2.0))
    base.alpha_composite(shadow)
    return {"rx_px": round(rx, 1), "ry_px": round(ry, 1),
            "screen_ratio": 0.33, "core_alpha": 0.38}


def main():
    plate = Image.open(os.path.join(
        HERE, "town_plaza_ortho9.png")).convert("RGBA")
    assert plate.size == (1280, 720), plate.size
    metrics = {"plate": "town_plaza_ortho9.png (in-engine, cycle16)",
               "ortho_m": 9.0, "px_per_m": PX_PER_M,
               "display_height_m": DISPLAY_H_M,
               "cell_screen_px": [round(CELL_SCREEN_W, 1),
                                  round(CELL_SCREEN_H, 1)],
               "placements": []}
    for view, fname, (gx, gy) in PLACEMENTS:
        cell = Image.open(os.path.join(LAYERS, fname)).convert("RGBA")
        assert cell.size == (CELL_W, CELL_H), (fname, cell.size)
        bbox = cell.getchannel("A").getbbox()
        figure_px = bbox[3] - bbox[1]
        figure_h_m = figure_px * DISPLAY_H_M / CELL_H
        shadow = contact_ellipse(plate, gx, gy, figure_h_m)
        spr = cell.resize((round(CELL_SCREEN_W), round(CELL_SCREEN_H)),
                          Image.LANCZOS)
        # bbox bottom (feet) -> ground point; bbox centre x -> gx
        feet_y = bbox[3] / CELL_H * CELL_SCREEN_H
        centre_x = (bbox[0] + bbox[2]) / 2 / CELL_W * CELL_SCREEN_W
        plate.alpha_composite(
            spr, (round(gx - centre_x), round(gy - feet_y)))
        metrics["placements"].append({
            "view": view, "source": fname, "ground_px": [gx, gy],
            "cell_alpha_bbox": list(bbox), "figure_px_in_cell": figure_px,
            "figure_h_m": round(figure_h_m, 3),
            "figure_screen_px": round(figure_h_m * PX_PER_M, 1),
            "feet_row_vs_baseline368": bbox[3] - 368,
            "contact": shadow})
    out = os.path.join(HERE, "town_d25_truescale_composite.png")
    plate.convert("RGB").save(out)
    print("COMPOSITE", out, plate.size)

    # 3x nearest crop of the trio + contact ellipses.
    crop = plate.crop((140, 260, 580, 540)).convert("RGB")
    crop = crop.resize((crop.width * 3, crop.height * 3), Image.NEAREST)
    crop.save(os.path.join(HERE, "town_d25_truescale_crop3x.png"))
    print("CROP town_d25_truescale_crop3x.png", crop.size)

    # 3x nearest crop of the IN-ENGINE (pre-D25) Elyra at true scale
    # in the unmodified plate, feet + built-in ContactShadow blob.
    raw = Image.open(os.path.join(
        HERE, "town_plaza_ortho9.png")).convert("RGB")
    icrop = raw.crop((560, 290, 760, 480))
    icrop = icrop.resize((icrop.width * 3, icrop.height * 3),
                         Image.NEAREST)
    icrop.save(os.path.join(HERE, "town_inengine_contact_crop3x.png"))
    print("CROP town_inengine_contact_crop3x.png", icrop.size)

    with open(os.path.join(HERE, "truescale_metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
