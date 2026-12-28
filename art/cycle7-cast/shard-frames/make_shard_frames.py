#!/usr/bin/env python3
"""Eclipsia Cycle7 CAST maker A — shard weapon candidate frames.
Pure 2D, authored 384px cell, upscaled NEAREST x2 -> 768px = 3x3 world units @256 PPU.
12-shard pool 4L/5M/3S in every form. White shards only (purple=scarf, red=eyes, Elyra preview only).
Weapon layer only, transparent, shards separate countable components with transparent gaps.
Status: CANDIDATE, not final, no live integration.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
AUTHOR = 384          # authored cell px
SCALE = 2             # NEAREST upscale
CELL = AUTHOR * SCALE # 768 final px = 3 units @256PPU
PPU = 256

SIZES = {"L": (72, 27), "M": (56, 21), "S": (40, 16)}  # author px (length,width); final x2
# final: L144x54 (0.56u), M112x42, S80x32

PAL = {
    "outline": (30, 38, 51, 255),      # #1E2633 slate, reads on light+dark
    "facet_light": (244, 248, 252, 255), # #F4F8FC white
    "facet_shadow": (199, 213, 230, 255),# #C7D5E6 pale blue-grey shadow, still white crystal
    "ridge": (255, 255, 255, 255),
    "facet_edge": (143, 163, 184, 255),  # #8FA3B8
    "core_glint": (255, 255, 255, 255),
}

def chain(start, angle_deg, sizes, gap=7):
    """Centers for shards end-to-end from start along angle, sizes base->tip."""
    a = math.radians(angle_deg); d = (math.cos(a), math.sin(a))
    out, off = [], 0.0
    for i, s in enumerate(sizes):
        ln = SIZES[s][0]
        off = ln/2 if i == 0 else off + SIZES[sizes[i-1]][0]/2 + gap + ln/2
        out.append((start[0] + d[0]*off, start[1] + d[1]*off))
    return out

def shard(sid, group, size, center, angle):
    return {"id": sid, "group": group, "size": size,
            "center_author": [round(center[0],1), round(center[1],1)], "angle_deg": angle}

def build_specs():
    forms = {}
    # DUAL 4+4+4 orbit. Left L1M2S1, Right L1M2S1, Orbit L2M1S1 => 4L/5M/3S
    dual = []
    for i, (c, s) in enumerate(zip(chain((176,232), -118, ["S","M","M","L"]), ["S","M","M","L"])):
        dual.append(shard(f"D-L{i+1}", "left_blade", s, c, -118))
    for i, (c, s) in enumerate(zip(chain((208,232), -62, ["S","M","M","L"]), ["S","M","M","L"])):
        dual.append(shard(f"D-R{i+1}", "right_blade", s, c, -62))
    for i, (ang, s) in enumerate(zip([-165,-115,-65,-15], ["M","L","L","S"])):
        a = math.radians(ang)
        c = (192 + 145*math.cos(a), 200 + 145*math.sin(a))
        dual.append(shard(f"D-O{i+1}", "orbit", s, c, ang))
    forms["dual"] = {"allocation": {"left_blade":4,"right_blade":4,"orbit":4},
                     "anchor_author":[192,210], "shards": dual}

    # SWORD 7+2+3. Blade L3M3S1 (3 columns), Guard M1S1, Orbit L1M1S1 => 4L/5M/3S
    sword = []
    cols = [  # (x, sizes base->tip, base_y)
        (192, ["M","L","L"], 278),   # centre spine
        (158, ["L","M"], 278),       # left edge column
        (226, ["M","S"], 278),       # right edge column (stepped shard cluster)
    ]
    n = 0
    for x, sizes, base_y in cols:
        y = base_y
        for s in sizes:
            ln = SIZES[s][0]; cy = y - ln/2; n += 1
            sword.append(shard(f"S-B{n}", "blade", s, (x, cy), -90))
            y = cy - ln/2 - 7
    sword.append(shard("S-G1","guard","M",(158,302),145))
    sword.append(shard("S-G2","guard","S",(222,302),35))
    sword.append(shard("S-O1","orbit","L",(76,150),-90))
    sword.append(shard("S-O2","orbit","M",(308,150),-90))
    sword.append(shard("S-O3","orbit","S",(192,34),-90))
    forms["sword"] = {"allocation": {"blade":7,"guard":2,"orbit":3},
                      "anchor_author":[192,285], "shards": sword}

    # SCYTHE 6+4+2. Blade L3M2S1 (crescent, tips radial), Haft L1M2S1, Counter M1S1 => 4L/5M/3S
    scythe = []
    for i, (ang, s) in enumerate(zip([-105,-78,-51,-24,3,30], ["L","L","L","M","M","S"])):
        a = math.radians(ang)
        c = (198 + 104*math.cos(a), 188 + 104*math.sin(a))
        scythe.append(shard(f"C-B{i+1}", "blade", s, c, ang + 38))
    for i, (c, s) in enumerate(zip(chain((88,356), -72, ["S","M","M","L"]), ["S","M","M","L"])):
        scythe.append(shard(f"C-H{i+1}", "haft", s, c, -72))
    scythe.append(shard("C-O1","counter_orbit","M",(52,306),135))
    scythe.append(shard("C-O2","counter_orbit","S",(58,220),180))
    forms["scythe"] = {"allocation": {"blade":6,"haft":4,"counter_orbit":2},
                       "anchor_author":[150,240], "shards": scythe}
    return forms

# Per-frame group transforms: group -> (rotate_deg about pivot, pivot, translate)
# Positive angle = clockwise on screen. Orbit counter-rotates vs weapon sweep.
TRANSFORMS = {
    "dual": {
        "00_freeze": {},
        "01_windup": {"left_blade":(-10,(192,210),(0,6)), "right_blade":(10,(192,210),(0,6)),
                      "orbit":(-24,(192,200),(0,0))},
        "02_strike": {"left_blade":(28,(192,210),(-30,38)), "right_blade":(28,(192,210),(-30,38)),
                      "orbit":(-30,(192,200),(0,0))},
        "03_recover":{"left_blade":(10,(192,210),(-8,16)), "right_blade":(10,(192,210),(-8,16)),
                      "orbit":(-6,(192,200),(0,0))},
    },
    "sword": {
        "00_freeze": {},
        "01_windup": {"blade":(-18,(192,285),(0,0)), "guard":(-18,(192,285),(0,0)),
                      "orbit":(20,(192,200),(0,0))},
        "02_strike": {"blade":(36,(192,285),(-8,0)), "guard":(36,(192,285),(-8,0)),
                      "orbit":(-34,(192,200),(0,0))},
        "03_recover":{"blade":(12,(192,285),(0,4)), "guard":(12,(192,285),(0,4)),
                      "orbit":(-12,(192,200),(0,0))},
    },
    "scythe": {
        "00_freeze": {},
        "01_windup": {"blade":(-16,(150,240),(0,0)), "haft":(-16,(150,240),(0,0)),
                      "counter_orbit":(22,(150,240),(0,0))},
        "02_strike": {"blade":(32,(150,240),(-6,0)), "haft":(32,(150,240),(-6,0)),
                      "counter_orbit":(-28,(150,240),(0,0))},
        "03_recover":{"blade":(10,(150,240),(0,4)), "haft":(10,(150,240),(0,4)),
                      "counter_orbit":(-10,(150,240),(0,0))},
    },
}
FRAMES = ["00_freeze","01_windup","02_strike","03_recover"]

def transform(sh, spec):
    if not spec:
        return tuple(sh["center_author"]), sh["angle_deg"]
    ang, pivot, tr = spec
    a = math.radians(ang)
    dx, dy = sh["center_author"][0]-pivot[0], sh["center_author"][1]-pivot[1]
    x = pivot[0] + dx*math.cos(a) - dy*math.sin(a) + tr[0]
    y = pivot[1] + dx*math.sin(a) + dy*math.cos(a) + tr[1]
    return (x, y), sh["angle_deg"] + ang

def draw_shard(d, center, angle_deg, size):
    ln, wd = SIZES[size]
    a = math.radians(angle_deg)
    dirv = (math.cos(a), math.sin(a)); perp = (-math.sin(a), math.cos(a))
    cx, cy = center
    tip  = (cx + dirv[0]*ln/2, cy + dirv[1]*ln/2)
    base = (cx - dirv[0]*(ln/2 - ln*0.14), cy - dirv[1]*(ln/2 - ln*0.14))  # notched base
    side_c = (cx - dirv[0]*ln*0.08, cy - dirv[1]*ln*0.08)
    sL = (side_c[0] + perp[0]*wd/2, side_c[1] + perp[1]*wd/2)
    sR = (side_c[0] - perp[0]*wd/2, side_c[1] - perp[1]*wd/2)
    d.polygon([tip, sL, base], fill=PAL["facet_light"])
    d.polygon([tip, base, sR], fill=PAL["facet_shadow"])
    # ridge + glint cluster near tip (inside shard, no detached pixels)
    ridge_end = (cx - dirv[0]*ln*0.30, cy - dirv[1]*ln*0.30)
    d.line([tip, ridge_end], fill=PAL["ridge"], width=2)
    g = (cx + dirv[0]*ln*0.28, cy + dirv[1]*ln*0.28)
    d.rectangle([g[0]-1, g[1]-1, g[0]+1, g[1]+1], fill=PAL["core_glint"])
    d.line([tip, sL, base, sR, tip], fill=PAL["outline"], width=1, joint="curve")
    d.line([sL, base], fill=PAL["facet_edge"], width=1)

def render_frame(form, frame_name, specs):
    img = Image.new("RGBA", (AUTHOR, AUTHOR), (0,0,0,0))
    d = ImageDraw.Draw(img)
    placed = []
    for sh in specs["shards"]:
        center, ang = transform(sh, TRANSFORMS[form][frame_name].get(sh["group"]))
        draw_shard(d, center, ang, sh["size"])
        placed.append({**sh, "frame_center_author":[round(center[0],1),round(center[1],1)],
                       "frame_angle_deg": round(ang,1)})
    final = img.resize((CELL, CELL), Image.NEAREST)
    return final, placed

def font(sz, bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def main():
    forms = build_specs()
    manifest = {
        "status": "CANDIDATE — not final, independent QC pending, no live integration",
        "cycle": "Cycle7 CAST maker A shard weapon art frames",
        "ppu": PPU, "cell_final_px": [CELL, CELL], "cell_world_units": [CELL/PPU, CELL/PPU],
        "authored_px": AUTHOR, "upscale": f"NEAREST x{SCALE}",
        "pivot_normalised": [0.5, 0.5],
        "pool": {"total": 12, "L": 4, "M": 5, "S": 3,
                 "size_final_px": {k: [v[0]*SCALE, v[1]*SCALE] for k, v in SIZES.items()}},
        "palette_weapon_only": {k: "#%02X%02X%02X" % v[:3] for k, v in PAL.items()},
        "palette_rule": "shards white only; purple = Elyra scarf/lining only; red = eyes/gems only "
                        "(both appear ONLY in preview/elyra_anchor_preview.png, never in weapon frames)",
        "elyra_context": "C Battlefield Wanderer hood-off; shards are a separate layer, never baked into body frames",
        "forms": {},
    }
    frame_imgs = {}
    for form, specs in forms.items():
        # pool check
        counts = {s: sum(1 for sh in specs["shards"] if sh["size"] == s) for s in "LMS"}
        assert counts == {"L":4,"M":5,"S":3} and len(specs["shards"]) == 12, (form, counts)
        manifest["forms"][form] = {"allocation": specs["allocation"],
                                   "anchor_author": specs["anchor_author"],
                                   "anchor_final_px": [specs["anchor_author"][0]*SCALE,
                                                       specs["anchor_author"][1]*SCALE],
                                   "frames": {}}
        sheet = Image.new("RGBA", (CELL*4, CELL), (0,0,0,0))
        for i, fr in enumerate(FRAMES):
            img, placed = render_frame(form, fr, specs)
            path = os.path.join(OUT, "frames", f"{form}_{fr}.png")
            img.save(path, dpi=(PPU, PPU))
            sheet.paste(img, (i*CELL, 0))
            frame_imgs[(form, fr)] = img
            manifest["forms"][form]["frames"][fr] = {
                "file": f"frames/{form}_{fr}.png", "shards": placed}
        sheet.save(os.path.join(OUT, "sheets", f"{form}_sheet_4frames.png"), dpi=(PPU, PPU))

    # Pool sheet: 12 isolated shards, 4x3 grid, cell 192 final px (0.75u)
    pool = Image.new("RGBA", (AUTHOR, AUTHOR*3//4), (0,0,0,0))  # author 384x288
    d = ImageDraw.Draw(pool)
    order = ["L"]*4 + ["M"]*5 + ["S"]*3
    for i, s in enumerate(order):
        cx = (i % 4)*96 + 48; cy = (i//4)*96 + 48
        draw_shard(d, (cx, cy), -90, s)
    pool.resize((CELL, CELL*3//4), Image.NEAREST).save(
        os.path.join(OUT, "sheets", "pool_12shards_4L5M3S.png"), dpi=(PPU, PPU))
    manifest["pool_sheet"] = "sheets/pool_12shards_4L5M3S.png (rows: LLLL / MMMM / MSSS, cell 192px=0.75u)"

    # ---- Previews (labelled, not production) ----
    for bg_name, bg, fg in [("dark", (24,28,38,255), (240,244,248,255)),
                            ("light", (238,240,243,255), (30,38,51,255))]:
        W, H = 4*384, 3*384 + 44
        prev = Image.new("RGBA", (W, H), bg); d = ImageDraw.Draw(prev)
        d.text((14,10), f"Eclipsia shard weapons CANDIDATE preview ({bg_name} bg) — 12 shards/form, white only, 256 PPU",
               font=font(19), fill=fg)
        for r, form in enumerate(["dual","sword","scythe"]):
            for c, fr in enumerate(FRAMES):
                thumb = frame_imgs[(form, fr)].resize((384,384), Image.NEAREST)
                prev.alpha_composite(thumb, (c*384, 44 + r*384))
                d.text((c*384+10, 44+r*384+8), f"{form} {fr}", font=font(17), fill=fg)
        prev.convert("RGB").save(os.path.join(OUT, "preview", f"contact_{bg_name}.png"))

    # Freeze countable: numbered shard IDs on dark
    W, H = 3*512, 512 + 44
    prev = Image.new("RGBA", (W, H), (24,28,38,255)); d = ImageDraw.Draw(prev)
    d.text((14,10), "FREEZE countable check — numbered 1-12 per form (preview only, numbers not in production frames)",
           font=font(19), fill=(240,244,248,255))
    for c, form in enumerate(["dual","sword","scythe"]):
        thumb = frame_imgs[(form,"00_freeze")].resize((512,512), Image.NEAREST)
        prev.alpha_composite(thumb, (c*512, 44))
        d.text((c*512+10, 52), form.upper(), font=font(20), fill=(255,214,120,255))
        for i, sh in enumerate(manifest["forms"][form]["frames"]["00_freeze"]["shards"]):
            x = c*512 + sh["frame_center_author"][0]/AUTHOR*512
            y = 44 + sh["frame_center_author"][1]/AUTHOR*512
            d.ellipse([x-13,y-13,x+13,y+13], fill=(178,34,52,255), outline=(255,255,255,255), width=2)
            t = str(i+1); tw = d.textlength(t, font=font(16))
            d.text((x-tw/2, y-9), t, font=font(16), fill=(255,255,255,255))
    prev.convert("RGB").save(os.path.join(OUT, "preview", "freeze_countable_numbered.png"))

    # Elyra anchor/palette preview ONLY: simple silhouette, shards stay separate layer in production
    W, H = 3*384, 384 + 44
    prev = Image.new("RGBA", (W, H), (24,28,38,255)); d = ImageDraw.Draw(prev)
    d.text((14,10), "Elyra C hood-off ANCHOR/PALETTE preview only — silhouette is NOT Elyra art; production = weapon layer alone",
           font=font(17), fill=(240,244,248,255))
    for c, form in enumerate(["dual","sword","scythe"]):
        ox, oy = c*384, 44
        cx = ox + 192
        d.ellipse([cx-52, oy+66, cx+52, oy+92], outline=(212,175,55,255), width=4)      # gold halo
        d.polygon([(cx-58,oy+330),(cx-34,oy+168),(cx+34,oy+168),(cx+58,oy+330)], fill=(18,18,24,255))  # black cloak
        d.ellipse([cx-36, oy+84, cx+36, oy+160], fill=(245,246,248,255))                 # white bob
        d.ellipse([cx-24, oy+104, cx+24, oy+156], fill=(232,205,190,255))                # face
        d.ellipse([cx-15, oy+126, cx-7, oy+134], fill=(190,30,45,255))                   # red eyes
        d.ellipse([cx+7, oy+126, cx+15, oy+134], fill=(190,30,45,255))
        d.polygon([(cx-38,oy+156),(cx+38,oy+156),(cx+26,oy+186),(cx-26,oy+186)], fill=(106,62,160,255))  # purple scarf
        thumb = frame_imgs[(form,"00_freeze")].resize((384,384), Image.NEAREST)
        prev.alpha_composite(thumb, (ox, oy))
        d.text((ox+10, oy+8), form.upper(), font=font(18), fill=(255,214,120,255))
    prev.convert("RGB").save(os.path.join(OUT, "preview", "elyra_anchor_preview.png"))

    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print("generated", len(frame_imgs), "frames + 3 sheets + pool + 4 previews")

if __name__ == "__main__":
    main()
