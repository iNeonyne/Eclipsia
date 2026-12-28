#!/usr/bin/env python3
"""Independent QC cycle13: recompute halo metrics from PNGs on disk
and compare to maker metrics.json. QC-only; writes nothing."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
HALO = ROOT / "studio/evidence/elyra-halo-cycle13"
metrics = json.loads((HALO / "metrics.json").read_text())
PLACEHOLDERS = {(0x05, 0x05, 0x08, 255), (0x4A, 0x36, 0x1C, 255)}
fails = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


for pose, pm in metrics["poses"].items():
    src = {k: Image.open(ROOT / v).convert("RGBA")
           for k, v in pm["sources"].items()}
    h0 = Image.open(HALO / f"elyra_idle{pose}_halo_h0_256x384.png").convert("RGBA")
    check(h0.size == (256, 384), f"{pose} H0 halo size {h0.size}")
    check(list(h0.getdata()) == list(src["halo_h0"].getdata()),
          f"{pose} H0 halo pixels == source halo layer")
    h0_px = list(h0.getdata())
    h0_colours = {p for p in h0_px if p[3] > 0}
    alpha_sets = []
    for i in range(5):
        stage = f"H{i}"
        halo = Image.open(
            HALO / f"elyra_idle{pose}_halo_h{i}_256x384.png").convert("RGBA")
        comp = Image.open(
            HALO / f"elyra_idle{pose}_candidate_h{i}_256x384.png").convert("RGBA")
        check(halo.size == comp.size == (256, 384),
              f"{pose} {stage} sizes halo={halo.size} comp={comp.size}")
        hp, cp = list(halo.getdata()), list(comp.getdata())
        alpha_sets.append({j for j, p in enumerate(hp) if p[3] > 0})
        removed = sum(1 for a, b in zip(h0_px, hp) if a[3] > 0 and b[3] == 0)
        recol = sum(1 for a, b in zip(h0_px, hp)
                    if a[3] > 0 and b[3] > 0 and a != b)
        added = sum(1 for a, b in zip(h0_px, hp) if a[3] == 0 and b[3] > 0)
        opaque = [p for p in cp if p[3] > 0]
        semi = sum(1 for p in cp if 0 < p[3] < 255)
        bbox = halo.getchannel("A").getbbox()
        got = {"halo_px": sum(1 for p in hp if p[3] > 0),
               "removed_px": removed, "recoloured_px": recol,
               "halo_bbox": list(bbox) if bbox else None,
               "composite_opaque_px": len(opaque),
               "composite_opaque_colours": len(set(opaque)),
               "semi_transparent_px": semi}
        want = pm["stages"][stage]
        check(got == want, f"{pose} {stage} metrics {got} == metrics.json"
              if got == want else
              f"{pose} {stage} metrics got={got} want={want}")
        check(added == 0, f"{pose} {stage} no halo px added vs H0 ({added})")
        new_colours = {p for p in hp if p[3] > 0} - h0_colours
        check(new_colours <= PLACEHOLDERS,
              f"{pose} {stage} new halo colours {sorted(new_colours)} "
              f"subset of placeholders")
        # independent recomposite: body + crystals12 + halo stage
        rec = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
        rec.alpha_composite(src["body"])
        rec.alpha_composite(src["crystals12"])
        rec.alpha_composite(halo)
        check(list(rec.getdata()) == cp,
              f"{pose} {stage} composite == body+crystals12+halo")
        if i == 0:
            check(cp == list(src["candidate"].getdata()),
                  f"{pose} H0 composite == source candidate pixels")
    check(alpha_sets[0] == alpha_sets[1] > alpha_sets[2] > alpha_sets[3]
          > alpha_sets[4] == set(),
          f"{pose} alpha monotonic H0=H1>H2>H3>H4=empty "
          f"{[len(s) for s in alpha_sets]}")

print(f"\n{'FAIL' if fails else 'PASS'} halo metrics QC "
      f"({len(fails)} failures)")
raise SystemExit(1 if fails else 0)
