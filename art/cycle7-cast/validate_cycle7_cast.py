#!/usr/bin/env python3
"""Cycle7 validator: re-derives every claim from PNG pixels, cross-checks
manifest + Cycle6 allocations. Read-only. Exit 1 on any FAIL.
Usage: validate_cycle7_cast.py [pack_dir] [--allocations path]"""
import json, math, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree

WHITELIST = {(42,33,53),(255,255,255),(244,242,250),(216,211,230),
             (169,163,192),(232,200,122),(59,46,90)}
SEL, GOLD, INDIGO = (42,33,53), (232,200,122), (59,46,90)
EXPECTED_ROLES = {"dual_idle": (8,4), "dual_assemble": (8,4),
                  "dual_combat": (8,4), "sword_idle": (9,3), "scythe_idle": (10,2)}
ALLOC_STATE = {"dual_idle":"dual_idle","dual_combat":"dual_attack_active",
               "sword_idle":"sword_idle","scythe_idle":"scythe_idle"}
fails, passes = [], []
def check(name, ok, detail=""):
    (passes if ok else fails).append(f"{name} {detail}".strip())
    print(("PASS " if ok else "FAIL ") + name + (f" {detail}" if detail else ""))

def components(alpha):
    lab, n = ndimage.label(alpha, structure=np.ones((3,3), int))
    return lab, n

def classify(area, length, size_px):
    # expected kite area ~0.72*L*W from manifest size table; nearest in log space
    exp = {k: 0.72 * v[0] * v[1] for k, v in size_px.items()}
    by_area = min(exp, key=lambda k: abs(math.log(area / exp[k])))
    by_len = min(size_px, key=lambda k: abs(math.log(length / size_px[k][0])))
    return by_area, by_len

def main():
    pack = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") \
        else os.path.dirname(os.path.abspath(__file__))
    alloc_path = os.path.join(pack, "..", "cycle6-cast", "allocations.json")
    if "--allocations" in sys.argv:
        alloc_path = sys.argv[sys.argv.index("--allocations") + 1]
    man = json.load(open(os.path.join(pack, "manifest.json")))
    check("manifest.status", man.get("status") == "candidate_not_final", str(man.get("status")))
    check("manifest.ppu", man.get("ppu") == 256 and man.get("pure_2d") is True)
    check("manifest.pool", man.get("pool") == {"L":4,"M":5,"S":3})
    alloc = {}
    if os.path.exists(alloc_path):
        alloc = {s["id"]: s for s in json.load(open(alloc_path))["states"]}
    check("allocations.present", bool(alloc), alloc_path)

    for name, fr in sorted(man["frames"].items()):
        img = Image.open(os.path.join(pack, fr["file"])).convert("RGBA")
        a = np.array(img); rgb, alpha = a[..., :3], a[..., 3]
        check(f"{name}.canvas.size", img.size == (640, 896), str(img.size))
        check(f"{name}.alpha.binary", set(np.unique(alpha)) <= {0, 255},
              str(sorted(np.unique(alpha).tolist())))
        op = alpha > 0
        packed = (rgb[...,0].astype(np.int32) << 16) | (rgb[...,1].astype(np.int32) << 8) | rgb[...,2]
        vals, counts = np.unique(packed[op], return_counts=True)
        colmap = {((int(v)>>16)&255, (int(v)>>8)&255, int(v)&255): int(n)
                  for v, n in zip(vals, counts)}
        total = int(op.sum())
        check(f"{name}.palette.whitelist", set(colmap) <= WHITELIST,
              str(sorted(set(colmap) - WHITELIST)[:4]))
        def hue_count(pred):
            return sum(n for c, n in colmap.items() if pred(c))
        check(f"{name}.palette.magenta", hue_count(lambda c: c[0]>180 and c[2]>180 and c[1]<120) == 0)
        check(f"{name}.palette.red", hue_count(lambda c: c[0]>150 and c[1]<90 and c[2]<90) == 0)
        check(f"{name}.palette.purple",
              hue_count(lambda c: c[2]>120 and c[0]>70 and c[1]<110 and c not in WHITELIST) == 0)
        check(f"{name}.palette.orange",
              hue_count(lambda c: c[0]>200 and 80<c[1]<180 and c[2]<90 and c != GOLD) == 0)
        gold_f = colmap.get(GOLD, 0) / total; ind_f = colmap.get(INDIGO, 0) / total
        if fr["form"] == "dual":
            check(f"{name}.palette.gold_frac", 0 < gold_f <= 0.08, f"{gold_f:.3f}")
            check(f"{name}.palette.indigo_frac", ind_f == 0, f"{ind_f:.3f}")
        elif fr["form"] == "scythe":
            check(f"{name}.palette.indigo_frac", 0 < ind_f <= 0.12, f"{ind_f:.3f}")
            check(f"{name}.palette.gold_frac", gold_f == 0, f"{gold_f:.3f}")
        else:
            check(f"{name}.palette.gold_frac", gold_f == 0, f"{gold_f:.3f}")
            check(f"{name}.palette.indigo_frac", ind_f == 0, f"{ind_f:.3f}")
        check(f"{name}.opaque_frac", 0.008 < total / op.size < 0.06, f"{total/op.size:.3f}")
        ys, xs = np.where(op)
        margin = min(xs.min(), ys.min(), 639 - xs.max(), 895 - ys.max())
        check(f"{name}.margin", margin >= 6, f"margin={margin}")
        fx0, fy0, fx1, fy1 = man["face_core_keep_clear"]
        check(f"{name}.face.keep_clear", not op[fy0:fy1, fx0:fx1].any())
        lab, n = components(op)
        check(f"{name}.components.count", n == 12, f"n={n}")
        # per-component geometry
        comp_info = {}
        sizes = []
        for i in range(1, n + 1):
            m = lab == i; area = int(m.sum())
            yy, xx = np.where(m)
            pts = np.column_stack([xx, yy]).astype(float)
            cen = pts.mean(0); cov = np.cov((pts - cen).T)
            evals, evecs = np.linalg.eigh(cov)
            axis = evecs[:, -1]
            proj = (pts - cen) @ axis
            length = float(proj.max() - proj.min())
            ang = math.degrees(math.atan2(axis[1], axis[0])) % 180
            by_area, by_len = classify(area, length, man["size_px"])
            sizes.append(by_area)
            sel_n = int((m & np.all(rgb == SEL, -1)).sum())
            white_n = int((m & (np.all(rgb == (255,255,255), -1) |
                                 np.all(rgb == (244,242,250), -1))).sum())
            bnd = m & ~ndimage.binary_erosion(m)
            byy, bxx = np.where(bnd)
            comp_info[i] = dict(area=area, length=length, cen=cen, ang=ang,
                                size=by_area, agree=(by_area == by_len),
                                sel=sel_n, white=white_n,
                                pts=np.column_stack([bxx, byy]).astype(float))
        check(f"{name}.sizes.count",
              {s: sizes.count(s) for s in "LMS"} == {"L":4,"M":5,"S":3},
              str({s: sizes.count(s) for s in "LMS"}))
        check(f"{name}.sizes.area_length_agree",
              all(c["agree"] for c in comp_info.values()),
              str([(c["area"], round(c["length"])) for c in comp_info.values() if not c["agree"]]))
        check(f"{name}.contrast.selout",
              all(c["sel"] >= 40 for c in comp_info.values()),
              f"min={min((c['sel'] for c in comp_info.values()), default=0)}")
        check(f"{name}.contrast.white_fill",
              all(c["white"] >= 0.25 * c["area"] for c in comp_info.values()))
        # min inter-component gap
        mind = 1e9
        ids = list(comp_info)
        for ii in range(len(ids)):
            tree = cKDTree(comp_info[ids[ii]]["pts"])
            for jj in range(ii + 1, len(ids)):
                d, _ = tree.query(comp_info[ids[jj]]["pts"], k=1)
                mind = min(mind, float(d.min()))
        check(f"{name}.gap.min", mind >= 8, f"min_gap={mind:.1f}px")
        # shrink test 0.25x: still 12 countable
        small = op[:896, :640].reshape(224, 4, 160, 4).any(axis=(1, 3))
        _, ns = components(small)
        check(f"{name}.shrink25.count", ns == 12, f"n={ns}")
        # manifest cross-check
        pl = fr["placements"]
        check(f"{name}.manifest.count", len(pl) == 12, f"n={len(pl)}")
        check(f"{name}.manifest.ids",
              sorted(p["id"] for p in pl) ==
              sorted(["L1","L2","L3","L4","M1","M2","M3","M4","M5","S1","S2","S3"]))
        check(f"{name}.manifest.id_size", all(p["id"][0] == p["size"] for p in pl))
        roles = (sum(p["role"]=="weapon" for p in pl), sum(p["role"]=="orbit" for p in pl))
        check(f"{name}.manifest.roles", roles == EXPECTED_ROLES[name], str(roles))
        if name in ALLOC_STATE and alloc:
            st = alloc[ALLOC_STATE[name]]
            check(f"{name}.alloc.roles", roles == (st["weapon"], st["orbit"]),
                  f"{roles} vs alloc {(st['weapon'], st['orbit'])}")
            for role in ("weapon", "orbit"):
                got = {s: sum(1 for p in pl if p["role"]==role and p["size"]==s) for s in "LMS"}
                want = {s: st["sizes"][role].get(s, 0) for s in "LMS"}
                check(f"{name}.alloc.{role}_sizes", got == want, f"{got} vs {want}")
        check(f"{name}.manifest.angle_step",
              all(abs(p["deg"] / 22.5 - round(p["deg"] / 22.5)) < 1e-6 for p in pl))
        seen, centre_ok, size_ok, ang_ok = set(), True, True, True
        for p in pl:
            cx, cy = int(round(p["cx"])), int(round(p["cy"]))
            if not (0 <= cx < 640 and 0 <= cy < 896) or lab[cy, cx] == 0:
                centre_ok = False; continue
            ci = int(lab[cy, cx])
            if ci in seen: centre_ok = False
            seen.add(ci)
            c = comp_info[ci]
            if np.linalg.norm(c["cen"] - [p["cx"], p["cy"]]) > 20: centre_ok = False
            if c["size"] != p["size"]: size_ok = False
            dang = abs((c["ang"] - p["deg"] % 180 + 90) % 180 - 90)
            if dang > 14: ang_ok = False
        check(f"{name}.manifest.centre_match", centre_ok and len(seen) == 12,
              f"matched={len(seen)}")
        check(f"{name}.manifest.size_match", size_ok)
        check(f"{name}.manifest.angle_match", ang_ok)
    # contact sheet: both backgrounds + labels present
    sheet = np.array(Image.open(os.path.join(pack, "contact-sheet.png")).convert("RGB"))
    check("contact.size", sheet.shape[1] == 1600 and sheet.shape[0] == 964, str(sheet.shape))
    white_px = float((np.all(sheet > 245, -1)).mean())
    dark_px = float((np.all(sheet < 60, -1)).mean())
    check("contact.white_bg", white_px > 0.15, f"{white_px:.2f}")
    check("contact.dark_bg", dark_px > 0.15, f"{dark_px:.2f}")
    print(f"\nRESULT {'PASS' if not fails else 'FAIL'} "
          f"{len(passes)} pass, {len(fails)} fail")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
