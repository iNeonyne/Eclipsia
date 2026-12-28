#!/usr/bin/env python3
"""QC cycle15 validator probes: extractor determinism (to /tmp only),
studio/game blue-definition divergence, direction token mapping."""
import hashlib, json, os, pathlib, subprocess, sys
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
REPO = pathlib.Path.home() / "workspace/Eclipsia"
VAL = REPO / "studio/evidence/elyra-final-cycle15/validator"
out = pathlib.Path("/tmp/qc-cycle15-extract")
r = subprocess.run([sys.executable, str(VAL/"extract_shared_palette.py"),
                    "--out-dir", str(out)], capture_output=True, text=True)
print("extractor exit", r.returncode)
names = ["elyra-shared-128.json", "elyra-shared-128.gpl", "elyra-shared-128.hex",
         "elyra-shared-128-swatch.png", "front-shared128.png",
         "back-shared128.png", "side-shared128.png", "metrics.json"]
for n in names:
    a = hashlib.sha256((VAL/n).read_bytes()).hexdigest()
    b = hashlib.sha256((out/n).read_bytes()).hexdigest() if (out/n).exists() else "MISSING"
    print(f"{'PASS' if a == b else 'FAIL'} extractor deterministic byte-identical {n}")

def blue_studio(R, G, B): return B > 100 and B > R + 40 and B > G + 25 and R <= G + 10
def blue_game(R, G, B): return B > 100 and B > R + 40 and B > G + 25 and G > R
probe = (105, 100, 160)
print(f"probe colour {probe}: studio_blue={blue_studio(*probe)} game_blue={blue_game(*probe)}")
pal = [tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
       for h in json.loads((VAL/"elyra-shared-128.json").read_text())["colours"]]
print("palette blue studio", [c for c in pal if blue_studio(*c)],
      "game", [c for c in pal if blue_game(*c)])
from PIL import Image
from collections import Counter
for src in ["front-fixed-512x768-128c.png", "back-fixed-512x768-128c.png",
            "side-nocore-512x768-128c.png"]:
    cnt = Counter(Image.open(pathlib.Path.home()/f"workspace/elyra-res/{src}").convert("RGB").getdata())
    print(src, "blue_px studio", sum(n for c, n in cnt.items() if blue_studio(*c)),
          "game", sum(n for c, n in cnt.items() if blue_game(*c)))
sys.path.insert(0, str(REPO/"tools/studio"))
import sprite_validator as sv
for name in ["elyra_idle_side_00.png", "side-nocore-512x768-128c.png",
             "elyra_idleA_w_f0_512x768.png", "elyra_walk_W_f0_512x768.png",
             "elyra_dual_f00_ready_512x768.png"]:
    print("direction_of", name, "->", sv.direction_of(name))
print("ear tokens", {n: sv.has_ear_token(n) for n in
      ["elyra_ear_disc_s.png", "elyra_heart_s.png", "elyra_earring_s.png"]})
