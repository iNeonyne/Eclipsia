#!/usr/bin/env python3
"""Elyra halo H0-H4 layer candidates (cycle13) from A/B/C candidates.

CANDIDATE ONLY. Palette + ear unit + user look verdict PENDING.
No integration, no git. Pixel Snapper not used (no resampling at all:
halo damage is alpha removal / recolour of existing placeholder-ramp
pixels in the extracted halo layers, so colours stay on-ramp).

Crack pattern is defined once in halo-local ellipse angle theta
(degrees, atan2((y-cy)/ry, (x-cx)/rx): -90 top, 0 viewer-right,
+90 bottom/front arc occluded by hair, +/-180 viewer-left) and applied
identically to A/B/C, so the pattern is consistent within a stage
across poses while geometry follows each pose's own ring.

  primary crack   P  theta=-38 (upper right, visible in all poses)
  secondary crack S1 theta=-118 (upper left)
  secondary crack S2 theta=+32  (right-lower arc)
  H0 full ring (source halo layer, unchanged)
  H1 hairline: P recoloured near-black, ring complete, 0 px removed
  H2 cracked:  P opens (alpha gap), S1+S2 hairlines, darkened P edges
  H3 fractured: right-lower segment theta in [-14,+58] removed
                (contains S2), P gap widened, S1 hairline widened,
                fractured ends darkened
  H4 absent:   empty layer
Stages are monotonic: alpha(H0)=alpha(H1) > alpha(H2) > alpha(H3) > 0,
asserted below, as is H0 composite == source candidate exactly.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.dirname(os.path.abspath(__file__))
CELL = (256, 384)
DARK = (21, 20, 25, 255)
CRACK = (5, 5, 8, 255)        # existing placeholder-ramp near-black
EDGE = (74, 54, 28, 255)      # existing placeholder-ramp dark bronze

# pose -> (body, halo, crystals, candidate, ellipse cx, cy, rx, ry)
POSES = {
    "A": ("studio/evidence/elyra-pixel-candidate-cycle10/elyra_idleA_body_256x384.png",
          "studio/evidence/elyra-pixel-candidate-cycle10/elyra_idleA_halo_256x384.png",
          "studio/evidence/elyra-pixel-candidate-cycle10/elyra_idleA_crystals12_256x384.png",
          "studio/evidence/elyra-pixel-candidate-cycle10/elyra_idleA_candidate_256x384.png",
          130.5, 40.0, 27.0, 10.0),
    "B": ("studio/evidence/elyra-pixel-bc-cycle11/elyra_idleB_body_256x384.png",
          "studio/evidence/elyra-pixel-bc-cycle11/elyra_idleB_halo_256x384.png",
          "studio/evidence/elyra-pixel-bc-cycle11/elyra_idleB_crystals12_256x384.png",
          "studio/evidence/elyra-pixel-bc-cycle11/elyra_idleB_candidate_256x384.png",
          122.0, 42.5, 28.0, 11.0),
    "C": ("studio/evidence/elyra-pixel-bc-cycle11/elyra_idleC_body_256x384.png",
          "studio/evidence/elyra-pixel-bc-cycle11/elyra_idleC_halo_256x384.png",
          "studio/evidence/elyra-pixel-bc-cycle11/elyra_idleC_crystals12_256x384.png",
          "studio/evidence/elyra-pixel-bc-cycle11/elyra_idleC_candidate_256x384.png",
          127.5, 41.0, 28.0, 10.0),
}
P, S1, S2 = -38.0, -118.0, 32.0
SEG = (-14.0, 58.0)  # H3 removed segment

def theta(x, y, cx, cy, rx, ry):
    return math.degrees(math.atan2((y - cy) / ry, (x - cx) / rx))

def dth(t, c):
    d = abs(t - c) % 360.0
    return min(d, 360.0 - d)

def halo_stage(src, stage, cx, cy, rx, ry):
    im = src.copy()
    px = im.load()
    stats = {"removed_px": 0, "recoloured_px": 0}
    if stage == 4:
        stats["removed_px"] = sum(1 for p in src.getdata() if p[3] > 0)
        return Image.new("RGBA", CELL, (0, 0, 0, 0)), stats
    for y in range(CELL[1]):
        for x in range(CELL[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            t = theta(x, y, cx, cy, rx, ry)
            remove = recolour = None
            if stage == 1:
                if dth(t, P) <= 3.5:
                    recolour = CRACK
            elif stage == 2:
                if dth(t, P) <= 4.0:
                    remove = True
                elif dth(t, P) <= 9.0:
                    recolour = EDGE
                elif dth(t, S1) <= 3.0 or dth(t, S2) <= 3.0:
                    recolour = CRACK
            elif stage == 3:
                if SEG[0] <= t <= SEG[1] or dth(t, P) <= 4.5:
                    remove = True
                elif dth(t, P) <= 10.0 or (SEG[0] - 7.0 <= t < SEG[0]) \
                        or (SEG[1] < t <= SEG[1] + 7.0):
                    recolour = EDGE
                elif dth(t, S1) <= 4.5:
                    recolour = CRACK
            if remove:
                px[x, y] = (0, 0, 0, 0); stats["removed_px"] += 1
            elif recolour and (r, g, b, a) != recolour:
                px[x, y] = recolour; stats["recoloured_px"] += 1
    return im, stats

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else "")
    return ImageFont.truetype(p, sz)

def on_dark(im, scale=1):
    bg = Image.new("RGBA", im.size, DARK)
    bg.alpha_composite(im)
    if scale != 1:
        bg = bg.resize((im.width * scale, im.height * scale), Image.NEAREST)
    return bg.convert("RGB")

def main():
    metrics = {"status": "CANDIDATES ONLY - palette/ear/look verdict pending; "
                         "not hand-authored final, not integrated",
               "crack_pattern_theta_deg": {"primary_P": P, "secondary_S1": S1,
                   "secondary_S2": S2, "h3_removed_segment": list(SEG),
                   "convention": "-90 top, 0 viewer-right, +90 bottom/front (hair-occluded), +/-180 viewer-left"},
               "poses": {}}
    composites = {}
    for pose, (body_p, halo_p, crys_p, cand_p, cx, cy, rx, ry) in POSES.items():
        body = Image.open(os.path.join(ROOT, body_p)).convert("RGBA")
        halo0 = Image.open(os.path.join(ROOT, halo_p)).convert("RGBA")
        crys = Image.open(os.path.join(ROOT, crys_p)).convert("RGBA")
        cand = Image.open(os.path.join(ROOT, cand_p)).convert("RGBA")
        assert body.size == halo0.size == crys.size == CELL
        pm = {"sources": {"body": body_p, "halo_h0": halo_p, "crystals12": crys_p,
                          "candidate": cand_p},
              "ellipse_fit": {"cx": cx, "cy": cy, "rx": rx, "ry": ry},
              "stages": {}}
        alpha_sets = []
        for stage in range(5):
            halo, st = halo_stage(halo0, stage, cx, cy, rx, ry)
            halo.save(os.path.join(OUT, f"elyra_idle{pose}_halo_h{stage}_256x384.png"))
            comp = Image.new("RGBA", CELL, (0, 0, 0, 0))
            comp.alpha_composite(body); comp.alpha_composite(crys); comp.alpha_composite(halo)
            comp.save(os.path.join(OUT, f"elyra_idle{pose}_candidate_h{stage}_256x384.png"))
            composites[(pose, stage)] = comp
            opaque = [p for p in comp.getdata() if p[3] > 0]
            semi = sum(1 for p in comp.getdata() if 0 < p[3] < 255)
            halo_px = sum(1 for p in halo.getdata() if p[3] > 0)
            alpha_sets.append({i for i, p in enumerate(halo.getdata()) if p[3] > 0})
            pm["stages"][f"H{stage}"] = {
                "halo_px": halo_px, **st,
                "halo_bbox": halo.getchannel("A").getbbox(),
                "composite_opaque_px": len(opaque),
                "composite_opaque_colours": len(set(opaque)),
                "semi_transparent_px": semi}
            assert semi == 0
        # monotonic alpha + H0 reconstruction == source candidate exactly
        assert alpha_sets[0] == alpha_sets[1] > alpha_sets[2] > alpha_sets[3] > alpha_sets[4] == set()
        assert composites[(pose, 0)].tobytes() == cand.tobytes(), pose
        pm["h0_composite_equals_source_candidate"] = True
        pm["alpha_monotonic_h0_eq_h1_gt_h2_gt_h3_gt_h4_empty"] = True
        metrics["poses"][pose] = pm

    # contact sheet: rows A/B/C, cols H0..H4, dark, 1x with labels
    lab = 22
    sheet = Image.new("RGB", (5 * 256, 3 * (384 + lab)), DARK[:3])
    d = ImageDraw.Draw(sheet)
    names = ["H0 full", "H1 hairline", "H2 cracked", "H3 fractured", "H4 absent"]
    for ri, pose in enumerate("ABC"):
        for ci in range(5):
            x, y = ci * 256, ri * (384 + lab)
            d.text((x + 6, y + 4), f"{pose}  {names[ci]}  CANDIDATE", fill=(240, 201, 106), font=font(13, True))
            sheet.paste(on_dark(composites[(pose, ci)]), (x, y + lab))
    sheet.save(os.path.join(OUT, "contact_sheet_halo_ABC_H0-H4_dark_1x.png"))

    # head/halo zoom: crop x70-190 y15-125, 3x nearest, rows A/B/C
    crop_box = (70, 15, 190, 125); cw, ch = 120 * 3, 110 * 3
    zoom = Image.new("RGB", (5 * cw, 3 * (ch + lab)), DARK[:3])
    d = ImageDraw.Draw(zoom)
    for ri, pose in enumerate("ABC"):
        for ci in range(5):
            x, y = ci * cw, ri * (ch + lab)
            d.text((x + 6, y + 4), f"{pose} {names[ci]} (head crop 3x)", fill=(240, 201, 106), font=font(14, True))
            zoom.paste(on_dark(composites[(pose, ci)].crop(crop_box), 3), (x, y + lab))
    zoom.save(os.path.join(OUT, "preview_halo_headcrop_ABC_H0-H4_dark_3x.png"))

    # checkerboard transparency proof: B row H0..H4
    chk = Image.new("RGB", (5 * 256, 384 + lab), (255, 255, 255))
    d = ImageDraw.Draw(chk)
    for yy in range(0, 384, 16):
        for xx in range(0, 5 * 256, 16):
            if (xx // 16 + yy // 16) % 2:
                d.rectangle([xx, yy + lab, xx + 15, yy + lab + 15], fill=(190, 190, 190))
    for ci in range(5):
        d.text((ci * 256 + 6, 4), f"B {names[ci]}", fill=(0, 0, 0), font=font(13, True))
        chk.paste(composites[("B", ci)], (ci * 256, lab), composites[("B", ci)])
    chk.save(os.path.join(OUT, "preview_halo_B_H0-H4_checkerboard.png"))

    build_turnaround_plan(composites[("A", 0)])
    with open(os.path.join(OUT, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2)
    print(json.dumps({p: {s: v["halo_px"] for s, v in m["stages"].items()}
                      for p, m in metrics["poses"].items()}, indent=2))

DIRS = [  # dir, facing arrow (dx,dy screen), visibility notes for plan sheet
    ("s",  (0, 1),  ["face+eyes full", "blue core visible", "scarf front/side"]),
    ("se", (1, 1),  ["face 3/4", "core visible", "scarf trails back-left"]),
    ("e",  (1, 0),  ["profile", "core edge-on/hidden", "scarf trails back"]),
    ("ne", (1, -1), ["back 3/4, no face", "core hidden", "scarf over back"]),
    ("n",  (0, -1), ["back, no face/eyes", "core hidden", "hair+scarf back read"]),
    ("nw", (-1, -1),["back 3/4, no face", "core hidden", "scarf over back"]),
    ("w",  (-1, 0), ["profile (authored,", "not blind mirror)"]),
    ("sw", (-1, 1), ["face 3/4", "core visible", "scarf trails back-right"]),
]

def build_turnaround_plan(a_h0):
    """Honest plan sheet: only S slot shows an existing candidate (A, 3/4
    front, NOT a locked S frame); other slots are labelled OWED with
    facing + visibility notes. No fake rotated/mirrored turnaround art."""
    sw, sh, lab = 256, 384, 46
    sheet = Image.new("RGB", (4 * sw, 2 * (sh + lab) + 175), DARK[:3])
    d = ImageDraw.Draw(sheet)
    for i, (name, (dx, dy), notes) in enumerate(DIRS):
        x, y = (i % 4) * sw, (i // 4) * (sh + lab)
        d.rectangle([x + 2, y + 2, x + sw - 3, y + sh + lab - 3], outline=(110, 82, 38), width=2)
        d.text((x + 8, y + 5), f"{name.upper()}  facing ({dx:+d},{dy:+d})", fill=(240, 201, 106), font=font(15, True))
        # facing arrow
        ax, ay = x + sw - 34, y + 24
        d.line([ax, ay, ax + dx * 16, ay + dy * 16], fill=(53, 182, 255), width=3)
        d.ellipse([ax + dx * 16 - 4, ay + dy * 16 - 4, ax + dx * 16 + 4, ay + dy * 16 + 4], fill=(53, 182, 255))
        if name == "s":
            sheet.paste(on_dark(a_h0), (x, y + lab))
            d.text((x + 8, y + 26), "nearest existing: idle A (3/4 front)", fill=(255, 255, 255), font=font(11))
            d.text((x + 8, y + 38), "NOT a locked S frame", fill=(255, 120, 120), font=font(11, True))
        else:
            # dashed placeholder silhouette box + baseline
            for yy in range(y + lab + 30, y + lab + 368, 12):
                d.line([x + 58, yy, x + 58, yy + 6], fill=(120, 120, 130), width=2)
                d.line([x + 198, yy, x + 198, yy + 6], fill=(120, 120, 130), width=2)
            d.line([x + 20, y + lab + 368, x + sw - 20, y + lab + 368], fill=(53, 182, 255), width=2)
            d.text((x + 66, y + lab + 150), "OWED - not authored", fill=(255, 120, 120), font=font(14, True))
            for j, n in enumerate(notes):
                d.text((x + 66, y + lab + 176 + j * 16), n, fill=(220, 220, 220), font=font(11))
            d.text((x + 66, y + lab + 176 + len(notes) * 16 + 6), "baseline y=368", fill=(160, 160, 170), font=font(11))
    fy = 2 * (sh + lab) + 8
    d.text((8, fy), "8-DIR TURNAROUND CANDIDATE PLAN (cycle13) - spec: 8DIR_TURNAROUND_SPEC.md", fill=(240, 201, 106), font=font(15, True))
    lines = ["Order s se e ne n nw w sw (validator DIRS8). Cell 256x384, feet baseline y=368, centre x=128, halo top >= y=24.",
             "Per dir: body + crystals12 (exactly 12 white, separate) + halo h0-h3 layers (h4 = empty). No blind mirroring:",
             "scarf side, skirt slit, blue core and halo crack azimuth are asymmetric; mirrored blockout must be re-authored.",
             "Palette PENDING, ear unit PENDING (disc/fin/none), look verdict PENDING - candidate plan only, nothing integrated."]
    for j, ln in enumerate(lines):
        d.text((8, fy + 26 + j * 18), ln, fill=(220, 220, 220), font=font(12))
    # halo crack azimuth schematic: ellipse + P/S1/S2 markers rotating per dir
    ex, ey = 8, fy + 26 + len(lines) * 18 + 6
    d.text((ex, ey - 2), "halo crack azimuth per dir (schematic, P=primary):", fill=(160, 160, 170), font=font(11))
    for i, (name, _, _) in enumerate(DIRS):
        cx, cy = ex + 330 + i * 82, ey + 12
        d.ellipse([cx - 30, cy - 11, cx + 30, cy + 11], outline=(217, 168, 74), width=2)
        shift = i * 45.0  # plan convention, lock sign at first se/sw pair (see spec)
        for base, col in ((P, (255, 80, 80)), (S1, (255, 180, 80)), (S2, (255, 180, 80))):
            t = math.radians(base + shift)
            px_, py_ = cx + 30 * math.cos(t), cy + 11 * math.sin(t)
            d.ellipse([px_ - 3, py_ - 3, px_ + 3, py_ + 3], fill=col)
        d.text((cx - 8, cy + 14), name, fill=(220, 220, 220), font=font(11, True))
    sheet.save(os.path.join(OUT, "turnaround_8dir_candidate_plan.png"))

if __name__ == "__main__":
    main()
