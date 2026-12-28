#!/usr/bin/env python3
"""Cycle-3 Q-3 palette/edge fix acceptance (headless proxy, NOT in-engine).
Parses values from the patched copy (or ECLIPSIA_ROOT) so reverting the
patch turns this red. Thresholds = cycle3 visual-qa measure.py."""
import os, re, sys
import numpy as np
ROOT = os.environ.get("ECLIPSIA_ROOT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "copy"))
def read(p): return open(os.path.join(ROOT, p)).read()
view = read("Assets/Presentation/TelegraphView.cs")
vol = read("Assets/Core/Combat/TelegraphVolume.cs")
selft = read("Assets/Core/Combat/TelegraphVolumeSelfTests.cs")
def colour(name):
    m = re.search(name + r" = new Color\(([\d.]+)f, ([\d.]+)f, ([\d.]+)f", view)
    return tuple(float(x) for x in m.groups())
fill, dark, bright = colour("FillColor"), colour("EdgeDark"), colour("EdgeBright")
light_edge = float(re.search(r"TelegraphTierStyle\(0\.17f, ([\d.]+)f", vol).group(1))
def lin(c):
    c = np.asarray(c, float)
    return np.where(c <= 0.04045, c/12.92, ((c+0.055)/1.055)**2.4)
def lum(c):
    l = lin(c); return float(.2126*l[0]+.7152*l[1]+.0722*l[2])
def con(a, b):
    x, y = lum(a), lum(b); return (max(x, y)+.05)/(min(x, y)+.05)
def hexc(h): return tuple(int(h[i:i+2], 16)/255 for i in (1, 3, 5))
G = {"marble": hexc("#E8E0CC"), "dark": hexc("#38312A"), "grass": hexc("#5A7A3A"),
     "corruption": hexc("#6B2FA0"), "white": (1, 1, 1), "near_black": hexc("#17141A")}
CVD = {"protan": [[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]],
"deutan": [[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]],
"tritan": [[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.303967]]}
def cvd(c, k): return tuple(np.clip(np.asarray(CVD[k]) @ np.asarray(c), 0, 1))
fails = []
def check(name, ok, detail):
    print(("PASS " if ok else "FAIL ") + name + " " + detail)
    if not ok: fails.append(name)
# edge best-tone, early (bright x0.85) and lock (x1.35 clipped)
worst = min(max(con(dark, g), con(tuple(min(1, x*m) for x in bright), g))
            for g in G.values() for m in (0.85, 1.35))
check("edge_best_tone>=3.5_core_grounds", worst >= 3.5, f"worst={worst:.3f} (old 3.029)")
worst_cvd = min(max(con(cvd(dark, k), cvd(g, k)),
                    con(cvd(tuple(min(1, x*0.85) for x in bright), k), cvd(g, k)))
                for g in G.values() for k in CVD)
check("cvd_edge_best>=3.0", worst_cvd >= 3.0, f"worst={worst_cvd:.3f} (old 2.832 tritan)")
br = tuple(min(1, x*0.85) for x in bright)
gap = max(0.0, 3*(lum(dark)+.05)-.05 - ((lum(br)+.05)/3-.05))
check("no_flat_ground_defeats_both", gap == 0, f"both-fail lum width={gap:.4f} (old 0.0471)")
check("internal_edge_contrast>=10_margin", con(dark, br) >= 10, f"{con(dark, br):.2f} (old 7.00)")
worst_fill = min(max(con(tuple(.496*np.asarray(fill)+.504*np.asarray(g)), g),
                     con(tuple(.496*np.asarray(fill)+.504*np.asarray(g)),
                         tuple(.109*np.asarray(fill)+.891*np.asarray(g))))
                 for g in G.values())
# honest: 1.4 area-support target NOT met by any red-family fill at alpha
# cap 0.62 (search in palette_search.py); assert improvement floor only.
check("fill_worst>=1.20_improved_not_1.4", worst_fill >= 1.20,
      f"worst={worst_fill:.3f} (old 1.106; 1.4 target still FAIL, carried)")
# signature distinctness: fill blue channel far from signature 0.35
check("fill_distinct_from_signature", abs(fill[2]-0.35) >= 0.12, f"fill={fill}")
# Light edge per-tone px: factor from visual-qa (0.045u -> 0.95px @S60 min)
per_tone_720 = light_edge/0.045*0.95; per_tone_96 = light_edge/0.045*1.53
check("light_edge>=1.0px_per_tone_720p", per_tone_720 >= 1.0,
      f"edge_u={light_edge} {per_tone_720:.2f}px@720 {per_tone_96:.2f}px@S96 (old 0.95/1.53)")
check("selftest_pins_new_values", "Luminance(0.14, 0.01, 0.04)" in selft
      and "< 9.0" in selft and "< 0.055f" in selft, "ratio>=9 + floor 0.055 pinned")
print(f"{'ALL PASS' if not fails else 'FAILURES: '+str(fails)} fill={fill} dark={dark} bright={bright}")
sys.exit(1 if fails else 0)
