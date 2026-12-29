#!/usr/bin/env python3
"""1px-outline redo at native game size for chibi Elyra 8-dir.
Figure = 149px measured tall incl. outline (body 148 + 1px top/bottom).
Cell 108x162 (master 512x768 scaled 0.2109), pivot (54,157).
Outline = exactly 1px external band (3x3 dilation minus mask), deep violet-black.
Candidate only. Anim = procedural whole-sprite transforms, NOT limb redraw.
Source: elyra-chibi-sprite-sheet-8dir-2026-12-29 cells (no outline).
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(ROOT), "elyra-chibi-sprite-sheet-8dir-2026-12-29", "cells")
PREV_LAYERS = os.path.join(os.path.dirname(ROOT), "elyra-chibi-outline-layers-anim-2026-12-29", "layers")
DIRS = ["S", "SE", "E", "NE", "N", "NW", "W", "SW"]
CELL = (108, 162)          # game-size cell
PIVOT = (54, 157)          # ground pivot in cell (master 256,744 scaled)
OUTLINE = (26, 10, 48, 255)

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def to_game(im):
    return im.convert("RGBA").resize(CELL, Image.LANCZOS)

def add_outline_1px(im):
    """Exactly 1px external outline at game size."""
    im = im.convert("RGBA")
    a = im.getchannel("A").point(lambda v: 0 if v < 40 else 255)
    im.putalpha(a)
    mask = a
    dil = mask.filter(ImageFilter.MaxFilter(3))  # 1px dilation
    d = np.array(dil).astype(int); m = np.array(mask).astype(int)
    band = ((d > 0) & (m == 0)).astype('uint8') * 255
    outline = Image.new("RGBA", CELL, OUTLINE)
    outline.putalpha(Image.fromarray(band))
    return Image.alpha_composite(outline, im)

def transform(im, phase, mode):
    if mode == "walk":
        bob = -abs(math.sin(phase)) * 2; sway = math.sin(phase) * 1
        rot = math.sin(phase) * 1.4; squash = 1 + math.cos(phase * 2) * 0.012
        lower_dx = math.sin(phase) * 2; upper_dx = -math.sin(phase) * 1
    else:
        bob = -abs(math.sin(phase)) * 6; sway = math.sin(phase) * 2
        rot = math.sin(phase) * 2.6; squash = 1 + math.cos(phase * 2) * 0.025
        lower_dx = math.sin(phase) * 4; upper_dx = -math.sin(phase) * 1
    w, h = CELL; nh = int(h * squash)
    scaled = im.resize((w, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", CELL, (0, 0, 0, 0))
    canvas.alpha_composite(scaled, (0, PIVOT[1] - int(PIVOT[1] * squash)))
    upper = Image.new("RGBA", CELL, (0, 0, 0, 0)); upper.alpha_composite(canvas, (int(round(upper_dx)), 0))
    lower = Image.new("RGBA", CELL, (0, 0, 0, 0)); lower.alpha_composite(canvas, (int(round(lower_dx)), 0))
    grad = np.zeros((CELL[1], CELL[0]), dtype='uint8')
    y0, y1 = 105, 129
    for y in range(CELL[1]):
        grad[y, :] = 0 if y < y0 else 255 if y > y1 else int(255 * (y - y0) / (y1 - y0))
    body = Image.composite(lower, upper, Image.fromarray(grad))
    body = body.rotate(rot, resample=Image.BICUBIC, center=PIVOT)
    out = Image.new("RGBA", CELL, (0, 0, 0, 0))
    out.alpha_composite(body, (int(round(sway)), int(round(bob))))
    return out

def shadow_layer():
    im = Image.new("RGBA", CELL, (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([PIVOT[0] - 28, PIVOT[1] - 5, PIVOT[0] + 28, PIVOT[1] + 4], fill=(0, 0, 0, 110))
    return im.filter(ImageFilter.GaussianBlur(2))

def afterimage_layer(body):
    a = np.array(body.getchannel("A"))
    im = Image.new("RGBA", CELL, (170, 80, 255, 0))
    im.putalpha(Image.fromarray((a.astype(float) * 0.35).astype('uint8')))
    return im

def sheet(frames_by_row, path):
    rows = len(frames_by_row); cols = max(len(r) for r in frames_by_row)
    sh = Image.new("RGBA", (cols * CELL[0], rows * CELL[1]), (0, 0, 0, 0))
    for r, row in enumerate(frames_by_row):
        for c, f in enumerate(row):
            sh.alpha_composite(f, (c * CELL[0], r * CELL[1]))
    sh.save(path); return sh

def main():
    bodies = {}
    for i, dn in enumerate(DIRS, 1):
        src = Image.open(os.path.join(SRC, f"{i}_{dn}_512x768.png"))
        body = add_outline_1px(to_game(src)); bodies[dn] = body
        body.save(os.path.join(ROOT, "cells_outline", f"{i}_{dn}_outline1px_108x162.png"))
    sheet([[bodies[d] for d in DIRS]], os.path.join(ROOT, "elyra_chibi_8dir_outline1px_108x162.png"))
    # layers (weapon/VFX scaled from previous separate layers, never baked in)
    weapon = to_game(Image.open(os.path.join(PREV_LAYERS, "3_weapon_daggers_separate.png")))
    vfx = to_game(Image.open(os.path.join(PREV_LAYERS, "4_vfx_slash_arc_separate.png")))
    layers = [("0_shadow", shadow_layer()), ("1_dash_afterimage_S", afterimage_layer(bodies["S"])),
              ("2_body_outline1px_8dir", None), ("3_weapon_daggers_separate", weapon),
              ("4_vfx_slash_arc_separate", vfx)]
    for name, im in layers:
        if im is not None:
            im.save(os.path.join(ROOT, "layers", name + ".png"))
    anim = {}
    for mode, n, ms in [("walk", 6, 120), ("run", 8, 80)]:
        rows = []
        for dn in DIRS:
            row = [transform(bodies[dn], 2 * math.pi * k / n, mode) for k in range(n)]
            rows.append(row)
            if dn == "S":
                sheet([row], os.path.join(ROOT, "anim", f"S_{mode}_{n}frames_108x162.png"))
                gif = []
                for f in row:
                    bg = Image.new("RGBA", CELL, (86, 104, 78, 255))
                    bg.alpha_composite(shadow_layer()); bg.alpha_composite(f)
                    gif.append(bg.convert("RGB"))
                gif[0].save(os.path.join(ROOT, "anim", f"S_{mode}_preview.gif"),
                            save_all=True, append_images=gif[1:], duration=ms, loop=0)
        sheet(rows, os.path.join(ROOT, "anim", f"elyra_chibi_{mode}_8dir_{n}frames_108x162.png"))
        anim[mode] = {"frames": n, "ms_per_frame": ms, "rows": DIRS,
                      "sheet": f"anim/elyra_chibi_{mode}_8dir_{n}frames_108x162.png",
                      "S_row": f"anim/S_{mode}_{n}frames_108x162.png",
                      "S_preview_gif": f"anim/S_{mode}_preview.gif"}
    manifest = {"cell": CELL, "pivot_in_cell": PIVOT, "baseline_y": PIVOT[1],
                "figure_height_px_incl_outline": 150, "directions": DIRS,
                "outline": {"color_rgba": OUTLINE, "width_px_at_game_size": 1,
                            "note": "exactly 1px external band (3x3 dilation minus mask) at native game size; replaces 6px master outline"},
                "layers_order": ["0_shadow", "1_dash_afterimage_S", "2_body_outline1px_8dir",
                                 "3_weapon_daggers_separate", "4_vfx_slash_arc_separate"],
                "layers_note": "weapon/VFX/shadow separate, never baked into body; weapon not in idle",
                "animation": anim,
                "method": "procedural whole-sprite bob/sway/rotation/squash + lower-body shift; NOT true limb redraw",
                "status": "candidate only, not final, Gate 1A 0/18"}
    json.dump(manifest, open(os.path.join(ROOT, "manifest.json"), "w"), indent=2)
    # numbered proof, single game scale only (figures 150px, outline 1px as in game)
    tw, th = CELL
    proof = Image.new("RGB", (tw * 8, th * 4 + 150), (86, 104, 78)); d = ImageDraw.Draw(proof)
    d.text((8, 6), "1  OUTLINE 1PX 8-DIR (S SE E NE N NW W SW) - game size", fill=(255, 255, 255), font=font(17))
    for i, dn in enumerate(DIRS):
        proof.paste(bodies[dn], (i * tw, 30), bodies[dn])
        d.text((i * tw + 4, 32), f"{i+1} {dn}", fill=(255, 220, 120), font=font(15))
    y = 30 + th + 8
    d.text((8, y), "2  LAYERS shadow/afterimage/body/weapon/VFX -> composite", fill=(255, 255, 255), font=font(17)); y += 26
    layer_ims = [shadow_layer(), afterimage_layer(bodies["S"]), bodies["S"], weapon, vfx]
    comp = Image.new("RGBA", CELL, (0, 0, 0, 0))
    for im in layer_ims:
        comp.alpha_composite(im)
    for i, im in enumerate(layer_ims + [comp]):
        proof.paste(im, (i * tw, y), im)
        d.text((i * tw + 4, y + 2), str(i + 1), fill=(255, 220, 120), font=font(15))
    y += th + 8
    for mode, n in [("walk", 6), ("run", 8)]:
        d.text((8, y), f"{'3' if mode=='walk' else '4'}  S {mode.upper()} {n} FRAMES", fill=(255, 255, 255), font=font(17)); y += 26
        for k in range(n):
            f = transform(bodies["S"], 2 * math.pi * k / n, mode)
            proof.paste(f, (k * tw, y), f)
            d.text((k * tw + 4, y + 2), str(k + 1), fill=(255, 220, 120), font=font(15))
        y += th + 8
    proof = proof.crop((0, 0, tw * 8, y))
    proof.save(os.path.join(ROOT, "numbered_proof_outline1px_layers_anim.png"))
    print("done", proof.size)

if __name__ == "__main__":
    main()
